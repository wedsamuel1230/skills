#!/usr/bin/env python3
"""Sync bundled skill snapshots from their upstream repositories.

Reads sources.json, sparse-clones each source, and replaces the local skill
folder only when the upstream tree differs. Preserved files (for example a
license added by this repo) are restored after the copy.

Usage: scripts/sync-skills.py [--dry-run]

Environment:
  SKILLS_SYNC_TOKEN  Token with read access to private sources
  GH_TOKEN           Fallback token for public sources
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES = ROOT / "sources.json"


def tree_hash(path: Path) -> str:
    digest = hashlib.sha256()
    for item in sorted(path.rglob("*")):
        if ".git" in item.parts:
            continue
        rel = item.relative_to(path).as_posix()
        if item.is_symlink():
            digest.update(f"L {rel} {os.readlink(item)}\n".encode())
        elif item.is_file():
            digest.update(f"F {rel}\n".encode())
            digest.update(item.read_bytes())
        elif item.is_dir():
            digest.update(f"D {rel}\n".encode())
    return digest.hexdigest()


def clone(repo: str, ref: str, token: str | None, dest: Path, paths: list[str]) -> None:
    url = f"https://github.com/{repo}.git"
    env = os.environ.copy()
    env["GIT_TERMINAL_PROMPT"] = "0"
    if token:
        credentials = base64.b64encode(f"x-access-token:{token}".encode()).decode()
        env["GIT_CONFIG_COUNT"] = "1"
        env["GIT_CONFIG_KEY_0"] = "http.https://github.com/.extraheader"
        env["GIT_CONFIG_VALUE_0"] = f"Authorization: Basic {credentials}"
    subprocess.run(
        [
            "git",
            "clone",
            "--depth",
            "1",
            "--filter=blob:none",
            "--sparse",
            "--branch",
            ref,
            url,
            str(dest),
        ],
        check=True,
        env=env,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.PIPE,
    )
    subprocess.run(
        ["git", "-C", str(dest), "sparse-checkout", "set", *paths],
        check=True,
        env=env,
        stdout=subprocess.DEVNULL,
    )


def skill_config(value: str | dict) -> tuple[str, list[str]]:
    if isinstance(value, str):
        return value, []
    return value["path"], value.get("preserve", [])


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    config = json.loads(SOURCES.read_text())
    updated: list[str] = []
    same: list[str] = []
    skipped: list[str] = []

    with tempfile.TemporaryDirectory(prefix="skills-sync-") as tmp:
        tmp_root = Path(tmp)
        for index, source in enumerate(config["sources"]):
            repo = source["repo"]
            ref = source.get("ref", "main")
            auth_env = source.get("auth")
            token = os.environ.get(auth_env) if auth_env else None
            skills = source["skills"]
            paths = [skill_config(value)[0] for value in skills.values()]
            checkout = tmp_root / f"source-{index}"

            try:
                clone(repo, ref, token, checkout, paths)
            except subprocess.CalledProcessError as error:
                detail = (error.stderr or b"").decode(errors="replace").strip().splitlines()
                reason = detail[-1] if detail else f"exit {error.returncode}"
                if auth_env and not os.environ.get(auth_env):
                    print(f"skip {repo}: set {auth_env} to sync this private source")
                    skipped.extend(skills)
                    continue
                print(f"error {repo}: {reason}", file=sys.stderr)
                return 1

            for name, value in skills.items():
                path, preserve = skill_config(value)
                src = checkout / path
                dest = ROOT / name
                if not (src / "SKILL.md").is_file():
                    print(f"error {repo}: missing {path}/SKILL.md", file=sys.stderr)
                    return 1
                if dest.is_dir() and tree_hash(src) == tree_hash(dest):
                    same.append(name)
                    continue
                if args.dry_run:
                    updated.append(name)
                    print(f"would update {name}")
                    continue

                kept: dict[str, bytes] = {}
                for filename in preserve:
                    source_file = dest / filename
                    if source_file.is_file():
                        kept[filename] = source_file.read_bytes()

                shutil.rmtree(dest, ignore_errors=True)
                shutil.copytree(src, dest, symlinks=True)

                for filename, content in kept.items():
                    target = dest / filename
                    if not target.exists():
                        target.write_bytes(content)

                updated.append(name)
                print(f"updated {name}")

    if skipped:
        print(f"skipped {len(skipped)} skill(s): {', '.join(sorted(skipped))}")
    if not args.dry_run:
        print(f"{len(same)} unchanged, {len(updated)} updated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
