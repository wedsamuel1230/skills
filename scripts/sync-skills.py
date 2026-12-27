#!/usr/bin/env python3
"""Sync bundled skill snapshots from pinned upstream repositories.

Reads sources.json, fetches each source at its pinned full commit SHA into a
temporary directory, and replaces the local skill folder only when the rendered
tree differs. Every skill preserves LICENSE (plus any source-specific
`preserve` entries), and local frontmatter descriptions are applied from
overrides/descriptions.json in a deterministic format.

Symlinks inside upstream or existing local skill folders are rejected: nothing
is followed and no dangling link is ever copied.

Usage:
  scripts/sync-skills.py                 # sync snapshots + refresh lockfile
  scripts/sync-skills.py --dry-run       # report changes without writing
  scripts/sync-skills.py --check         # offline provenance/override check
  scripts/sync-skills.py --update-lock   # refresh sources.lock.json only

Environment:
  SKILLS_SYNC_TOKEN  Token with read access to private sources
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES = ROOT / "sources.json"
LOCKFILE = ROOT / "sources.lock.json"
OVERRIDES = ROOT / "overrides" / "descriptions.json"

EXPECTED_BUNDLED_SKILLS = 21
FULL_SHA = re.compile(r"^[0-9a-f]{40}$")
SHA256_HEX = re.compile(r"^[0-9a-f]{64}$")

LOCK_FORMAT = {
    "body_sha256": (
        "sha256 hex (UTF-8, LF-normalized) of local SKILL.md with only the "
        "frontmatter 'description:' line removed; all other frontmatter and "
        "body bytes are preserved, so description overrides do not change it"
    ),
    "upstream_tree": (
        "git tree object id of the skill folder at the pinned commit "
        "(git rev-parse <ref>:<path>); null while a pin is pending"
    ),
    "pending_pins": (
        "documented {repo, reason} entries for sources whose ref is not yet a "
        "40-hex commit SHA; sync skips those sources"
    ),
}


class SyncError(Exception):
    """A fail-closed sync or check error with a human-readable message."""


def normalize_text(text: str) -> str:
    return text.replace("\r\n", "\n").replace("\r", "\n")


def normalize_bytes(data: bytes) -> bytes:
    if b"\x00" in data:
        return data
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        return data
    return normalize_text(text).encode("utf-8")


def read_text(path: Path, label: str | None = None) -> str:
    label = label or str(path)
    try:
        data = path.read_bytes()
    except OSError as error:
        raise SyncError(f"{label}: cannot read ({error})") from error
    try:
        return normalize_text(data.decode("utf-8"))
    except UnicodeDecodeError as error:
        raise SyncError(f"{label}: not valid UTF-8 ({error})") from error


def write_text_lf(path: Path, text: str) -> None:
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def frontmatter_bounds(lines: list[str], label: str) -> tuple[int, int]:
    if not lines or lines[0].strip() != "---":
        raise SyncError(f"{label}: missing YAML frontmatter opener '---'")
    for index in range(1, len(lines)):
        if lines[index].strip() == "---":
            return 1, index
    raise SyncError(f"{label}: missing YAML frontmatter closer '---'")


def description_index(lines: list[str], start: int, end: int, label: str) -> int:
    found = [i for i in range(start, end) if lines[i].startswith("description:")]
    if not found:
        raise SyncError(f"{label}: missing 'description:' line in frontmatter")
    if len(found) > 1:
        raise SyncError(f"{label}: multiple 'description:' lines in frontmatter")
    return found[0]


def body_sha256(text: str, label: str) -> str:
    lines = normalize_text(text).split("\n")
    start, end = frontmatter_bounds(lines, label)
    index = description_index(lines, start, end, label)
    body = "\n".join(lines[:index] + lines[index + 1:])
    return hashlib.sha256(body.encode("utf-8")).hexdigest()


def parse_description(text: str, label: str) -> str:
    lines = normalize_text(text).split("\n")
    start, end = frontmatter_bounds(lines, label)
    index = description_index(lines, start, end, label)
    raw = lines[index][len("description:"):].strip()
    if raw.startswith('"'):
        try:
            value = json.loads(raw)
        except json.JSONDecodeError as error:
            raise SyncError(
                f"{label}: description is not a valid double-quoted scalar ({error})"
            ) from error
        if not isinstance(value, str):
            raise SyncError(f"{label}: description must decode to a string")
        return value
    if raw.startswith("'") and len(raw) >= 2 and raw.endswith("'"):
        return raw[1:-1].replace("''", "'")
    if raw in ("", "|", ">", "|-", ">-", "|+", ">+"):
        raise SyncError(f"{label}: multi-line description is not supported")
    return raw


def description_line(value: str) -> str:
    # Default ensure_ascii keeps the line pure ASCII; the value is still the
    # exact JSON scalar decoded by json.loads / YAML double-quoted parsers.
    return "description: " + json.dumps(value)


def apply_description_override(skill_dir: Path, value: str) -> bool:
    """Rewrite the frontmatter description line in place; return True if changed."""
    path = skill_dir / "SKILL.md"
    label = f"{skill_dir.name}/SKILL.md"
    if not path.is_file():
        raise SyncError(f"{label}: file not found; cannot apply description override")
    lines = read_text(path, label).split("\n")
    start, end = frontmatter_bounds(lines, label)
    index = description_index(lines, start, end, label)
    new_line = description_line(value)
    if lines[index] == new_line:
        return False
    lines[index] = new_line
    # Drop continuation lines of a multi-line block scalar description.
    while index + 1 < len(lines) and lines[index + 1].startswith((" ", "\t")):
        del lines[index + 1]
    write_text_lf(path, "\n".join(lines))
    return True


def skill_config(value: object, label: str) -> tuple[str, list[str]]:
    if isinstance(value, str):
        path, preserve = value, []
    elif isinstance(value, dict):
        path = value.get("path")
        preserve = value.get("preserve", [])
    else:
        raise SyncError(f"invalid skill config for {label}")
    if not isinstance(path, str) or not path.strip():
        raise SyncError(f"{label}: missing skill path")
    if path.startswith("/") or "\\" in path or ".." in Path(path).parts:
        raise SyncError(f"{label}: unsafe skill path {path!r}")
    if not isinstance(preserve, list):
        raise SyncError(f"{label}: preserve must be a list of relative paths")
    cleaned: list[str] = []
    for item in preserve:
        if not isinstance(item, str) or not item.strip():
            raise SyncError(f"{label}: preserve entries must be non-empty strings")
        candidate = Path(item)
        if candidate.is_absolute() or ".." in candidate.parts:
            raise SyncError(f"{label}: unsafe preserve path {item!r}")
        cleaned.append(candidate.as_posix())
    return path, cleaned


def load_sources() -> dict:
    if not SOURCES.is_file():
        raise SyncError("missing sources.json")
    try:
        config = json.loads(SOURCES.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise SyncError(f"cannot read sources.json: {error}") from error
    if not isinstance(config, dict) or not isinstance(config.get("sources"), list):
        raise SyncError("sources.json must be an object with a 'sources' list")
    for source in config["sources"]:
        if not isinstance(source, dict):
            raise SyncError("sources.json: each source must be an object")
        repo = source.get("repo")
        ref = source.get("ref", "main")
        skills = source.get("skills")
        if not isinstance(repo, str) or "/" not in repo:
            raise SyncError(f"sources.json: invalid repo {repo!r}")
        if not isinstance(ref, str) or not ref.strip():
            raise SyncError(f"sources.json: invalid ref for {repo}")
        if not isinstance(skills, dict) or not skills:
            raise SyncError(f"sources.json: {repo} has no skills")
        for name, value in skills.items():
            skill_config(value, f"sources.json: {repo}: {name}")
    return config


def load_overrides(required: bool) -> dict[str, str] | None:
    if not OVERRIDES.is_file():
        if required:
            raise SyncError("missing overrides/descriptions.json (required for --check)")
        print(
            "warning: overrides/descriptions.json not found; leaving upstream descriptions",
            file=sys.stderr,
        )
        return None
    try:
        data = json.loads(OVERRIDES.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise SyncError(f"cannot read overrides/descriptions.json: {error}") from error
    if not isinstance(data, dict):
        raise SyncError(
            "overrides/descriptions.json must be a JSON object mapping skill name to description"
        )
    overrides: dict[str, str] = {}
    for name, value in data.items():
        if isinstance(name, str) and (name.startswith("_") or name.startswith("$")):
            continue
        if not isinstance(name, str) or not isinstance(value, str) or not value.strip():
            raise SyncError(
                f"overrides/descriptions.json: entry {name!r} must map a skill name to a non-empty string"
            )
        overrides[name] = value
    return overrides


def bundled_skills() -> list[str]:
    names = []
    for child in sorted(ROOT.iterdir()):
        if not child.is_dir() or child.name.startswith(".") or child.name == "optional":
            continue
        if (child / "SKILL.md").is_file():
            names.append(child.name)
    return names


def is_link_like(path: Path) -> bool:
    """True for symlinks and Windows junctions/reparse points (never followed)."""
    if path.is_symlink():
        return True
    checker = getattr(path, "is_junction", None)
    if checker is not None:
        try:
            return bool(checker())
        except OSError:
            return False
    if os.name == "nt":
        try:
            attrs = getattr(os.lstat(path), "st_file_attributes", 0)
        except OSError:
            return False
        return bool(attrs & 0x400)  # FILE_ATTRIBUTE_REPARSE_POINT
    return False


def readlink_safe(path: Path) -> str:
    try:
        return os.readlink(path)
    except OSError:
        return "?"


def skill_files(root: Path, label: str) -> list[Path]:
    if is_link_like(root):
        raise SyncError(f"symlink at {label} folder: {root}")
    files: list[Path] = []

    def visit(directory: Path) -> None:
        try:
            entries = sorted(os.scandir(directory), key=lambda entry: entry.name)
        except OSError as error:
            raise SyncError(f"cannot read {label} tree entry {directory}: {error}") from error
        for entry in entries:
            candidate = Path(entry.path)
            rel = candidate.relative_to(root).as_posix()
            if is_link_like(candidate):
                raise SyncError(f"symlink in {label} tree: {rel} -> {readlink_safe(candidate)}")
            if entry.is_dir(follow_symlinks=False):
                if entry.name != ".git":
                    visit(candidate)
            elif entry.is_file(follow_symlinks=False):
                files.append(candidate)
            else:
                raise SyncError(f"unsupported entry in {label} tree: {rel}")

    visit(root)
    return sorted(files, key=lambda path: path.relative_to(root).as_posix())


def tree_hash(root: Path, label: str) -> str:
    digest = hashlib.sha256()
    for path in skill_files(root, label):
        rel = path.relative_to(root).as_posix()
        digest.update(f"F {rel}\n".encode("utf-8"))
        digest.update(normalize_bytes(path.read_bytes()))
        digest.update(b"\n")
    return digest.hexdigest()


def stage_skill(
    src: Path,
    upstream_files: list[Path],
    dest: Path,
    staging: Path,
    preserve: list[str],
    override: str | None,
    name: str,
) -> None:
    if is_link_like(dest):
        raise SyncError(f"symlink at local skill folder {name}")
    staging.mkdir(parents=True, exist_ok=False)
    rels = {path.relative_to(src).as_posix() for path in upstream_files}
    if "SKILL.md" not in rels:
        raise SyncError(f"{name}: upstream skill has no SKILL.md")
    for path in upstream_files:
        rel = path.relative_to(src).as_posix()
        target = staging / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(normalize_bytes(path.read_bytes()))
    for rel in preserve:
        local = dest / rel
        if is_link_like(local):
            raise SyncError(f"symlink in local {name} tree: {rel}")
        if local.is_file():
            target = staging / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(normalize_bytes(local.read_bytes()))
    if override is not None:
        apply_description_override(staging, override)


def remove_path(path: Path) -> None:
    if is_link_like(path):
        try:
            path.unlink()
        except OSError:
            os.rmdir(path)
    elif path.is_dir():
        shutil.rmtree(path)
    elif path.exists():
        path.unlink()


def replace_tree(staging: Path, dest: Path, name: str) -> None:
    if is_link_like(dest):
        raise SyncError(f"symlink at local skill folder {name}")
    skill_files(staging, f"staging {name}")
    if dest.exists():
        skill_files(dest, f"local {name}")
    tmp = dest.parent / f".{dest.name}.sync-tmp"
    if tmp.exists() or is_link_like(tmp):
        remove_path(tmp)
    try:
        shutil.copytree(staging, tmp, symlinks=True)
        if dest.exists():
            shutil.rmtree(dest)
        os.replace(tmp, dest)
    finally:
        if tmp.exists() or is_link_like(tmp):
            remove_path(tmp)


def git_env(token: str | None) -> dict[str, str]:
    env = os.environ.copy()
    env["GIT_TERMINAL_PROMPT"] = "0"
    if token:
        credentials = base64.b64encode(f"x-access-token:{token}".encode()).decode()
        env["GIT_CONFIG_COUNT"] = "1"
        env["GIT_CONFIG_KEY_0"] = "http.https://github.com/.extraheader"
        env["GIT_CONFIG_VALUE_0"] = f"Authorization: Basic {credentials}"
    return env


def run_git(args: list[str], env: dict[str, str]) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["git", *args],
        check=False,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )


def clone_pinned(repo: str, ref: str, token: str | None, dest: Path) -> Path:
    env = git_env(token)
    dest.mkdir(parents=True, exist_ok=False)
    steps = [
        ["init", "-q", str(dest)],
        ["-C", str(dest), "remote", "add", "origin", f"https://github.com/{repo}.git"],
        ["-C", str(dest), "fetch", "--quiet", "--depth", "1", "origin", ref],
        ["-C", str(dest), "checkout", "--quiet", "FETCH_HEAD"],
    ]
    for args in steps:
        result = run_git(args, env)
        if result.returncode != 0:
            detail = result.stderr.decode("utf-8", "replace").strip()
            raise SyncError(detail.splitlines()[-1] if detail else f"git {' '.join(args)} exited {result.returncode}")
    head = run_git(["-C", str(dest), "rev-parse", "HEAD"], env).stdout.decode().strip()
    if head != ref:
        raise SyncError(f"fetched commit {head} does not match pinned ref {ref}")
    return dest


def upstream_tree(checkout: Path, ref: str, path: str) -> str:
    env = os.environ.copy()
    env["GIT_TERMINAL_PROMPT"] = "0"
    spec = f"{ref}^{{tree}}" if path == "." else f"{ref}:{path}"
    result = run_git(["-C", str(checkout), "rev-parse", "--verify", spec], env)
    if result.returncode != 0:
        detail = result.stderr.decode("utf-8", "replace").strip()
        raise SyncError(detail.splitlines()[-1] if detail else f"cannot resolve {ref}:{path}")
    tree = result.stdout.decode().strip()
    kind = run_git(["-C", str(checkout), "cat-file", "-t", tree], env).stdout.decode().strip()
    if kind != "tree":
        raise SyncError(f"{ref}:{path} is not a directory (git object type {kind})")
    if not FULL_SHA.match(tree):
        raise SyncError(f"unexpected tree id {tree!r} for {ref}:{path}")
    return tree


def local_lock_entries(
    skills: dict,
    existing_source: dict | None,
    repo: str,
    ref: str,
    keep_tree: bool,
) -> dict[str, dict]:
    old_skills = {}
    if isinstance(existing_source, dict) and isinstance(existing_source.get("skills"), dict):
        old_skills = existing_source["skills"]
    entries: dict[str, dict] = {}
    for name, value in skills.items():
        path, _ = skill_config(value, f"{repo}: {name}")
        old = old_skills.get(name) if isinstance(old_skills.get(name), dict) else {}
        tree = None
        if keep_tree and isinstance(existing_source, dict) and existing_source.get("ref") == ref:
            candidate = old.get("upstream_tree")
            if isinstance(candidate, str) and FULL_SHA.match(candidate):
                tree = candidate
        md = ROOT / name / "SKILL.md"
        body = None
        if md.is_file():
            try:
                body = body_sha256(read_text(md, f"{name}/SKILL.md"), f"{name}/SKILL.md")
            except SyncError:
                body = None
        if body is None and isinstance(old.get("body_sha256"), str):
            body = old["body_sha256"]
        entries[name] = {"path": path, "upstream_tree": tree, "body_sha256": body}
    return entries


def build_lockfile(
    sources: list[dict], entries_by_repo: dict[str, dict], pending_pins: list[dict]
) -> dict:
    lock_sources = []
    for source in sources:
        repo = source["repo"]
        entries = entries_by_repo.get(repo)
        if entries is None:
            raise SyncError(f"{repo}: no lock entries collected")
        ordered: dict[str, dict] = {}
        for name in source["skills"]:
            entry = entries.get(name)
            if not isinstance(entry, dict):
                raise SyncError(f"{repo}: missing lock entry for {name}")
            body = entry.get("body_sha256")
            if not (isinstance(body, str) and SHA256_HEX.match(body)):
                raise SyncError(f"{repo}: {name}: missing body_sha256")
            tree = entry.get("upstream_tree")
            if not (tree is None or (isinstance(tree, str) and FULL_SHA.match(tree))):
                raise SyncError(f"{repo}: {name}: invalid upstream_tree {tree!r}")
            ordered[name] = {
                "path": entry["path"],
                "upstream_tree": tree,
                "body_sha256": body,
            }
        lock_sources.append({"repo": repo, "ref": source["ref"], "skills": ordered})
    return {
        "version": 1,
        "generated": date.today().isoformat(),
        "format": LOCK_FORMAT,
        "pending_pins": pending_pins,
        "sources": lock_sources,
    }


def read_existing_lock() -> dict:
    if not LOCKFILE.is_file():
        return {}
    try:
        data = json.loads(LOCKFILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}
    return data if isinstance(data, dict) else {}


def lockfile_differs(lock: dict) -> bool:
    existing = read_existing_lock()
    if not existing:
        return True
    return not (
        existing.get("version") == lock["version"]
        and existing.get("format") == lock["format"]
        and existing.get("pending_pins") == lock["pending_pins"]
        and existing.get("sources") == lock["sources"]
        and isinstance(existing.get("generated"), str)
        and existing["generated"]
    )


def write_lockfile(lock: dict) -> bool:
    if not lockfile_differs(lock):
        return False
    write_text_lf(LOCKFILE, json.dumps(lock, indent=2, ensure_ascii=False) + "\n")
    return True


def run_check() -> int:
    failures: list[str] = []
    notes: list[str] = []

    try:
        config = load_sources()
    except SyncError as error:
        print(f"FAIL: {error}")
        print("check failed: 1 problem(s)")
        return 1
    sources = config["sources"]

    repo_map: dict[str, dict] = {}
    skill_map: dict[str, tuple[str, str]] = {}
    for source in sources:
        repo = source["repo"]
        if repo in repo_map:
            failures.append(f"sources.json: duplicate source repo {repo}")
        repo_map[repo] = source
        if repo == "obra/superpowers":
            failures.append("sources.json: obra/superpowers must not be listed (writing-plans is optional, not synced)")
        for name, value in source["skills"].items():
            if name in skill_map:
                failures.append(f"sources.json: duplicate skill {name}")
                continue
            try:
                path, _ = skill_config(value, f"sources.json: {repo}: {name}")
            except SyncError as error:
                failures.append(str(error))
                continue
            skill_map[name] = (repo, path)

    if "writing-plans" in skill_map:
        failures.append("sources.json: writing-plans must not be a synced/bundled skill")
    if (ROOT / "writing-plans").exists() or is_link_like(ROOT / "writing-plans"):
        failures.append("root writing-plans/ must not exist; it lives in optional/writing-plans/")
    if not (ROOT / "optional" / "writing-plans" / "SKILL.md").is_file():
        notes.append("optional/writing-plans/SKILL.md not found")

    bundled = bundled_skills()
    if len(bundled) != EXPECTED_BUNDLED_SKILLS:
        failures.append(
            f"expected {EXPECTED_BUNDLED_SKILLS} bundled skills, found {len(bundled)}"
        )
    missing_dirs = sorted(set(skill_map) - set(bundled))
    extra_dirs = sorted(set(bundled) - set(skill_map))
    if missing_dirs:
        failures.append(f"bundled skill folders missing for sources.json entries: {missing_dirs}")
    if extra_dirs:
        failures.append(f"bundled skill folders not mapped in sources.json: {extra_dirs}")

    lock = read_existing_lock()
    lock_entries: dict[str, dict] = {}
    pending_by_repo: dict[str, dict] = {}
    if not lock:
        failures.append("missing or unreadable sources.lock.json")
    else:
        if lock.get("version") != 1:
            failures.append(f"sources.lock.json: unsupported version {lock.get('version')!r}")
        if not isinstance(lock.get("generated"), str) or not lock["generated"]:
            failures.append("sources.lock.json: missing generated date")
        pending = lock.get("pending_pins")
        if not isinstance(pending, list):
            failures.append("sources.lock.json: pending_pins must be a list")
            pending = []
        for entry in pending:
            if (
                not isinstance(entry, dict)
                or not isinstance(entry.get("repo"), str)
                or not entry["repo"].strip()
                or not isinstance(entry.get("reason"), str)
                or not entry["reason"].strip()
            ):
                failures.append(
                    "sources.lock.json: pending_pins entries need non-empty repo and reason"
                )
                continue
            pending_by_repo[entry["repo"]] = entry

        lock_sources_list = lock.get("sources")
        if not isinstance(lock_sources_list, list):
            failures.append("sources.lock.json: sources must be a list")
            lock_sources_list = []
        lock_sources: dict[str, dict] = {}
        for entry in lock_sources_list:
            if not isinstance(entry, dict) or not isinstance(entry.get("repo"), str):
                failures.append("sources.lock.json: invalid source entry")
                continue
            if entry["repo"] in lock_sources:
                failures.append(f"sources.lock.json: duplicate source {entry['repo']}")
            lock_sources[entry["repo"]] = entry
            if entry["repo"] == "obra/superpowers":
                failures.append("sources.lock.json: obra/superpowers must not be listed")
        if set(lock_sources) != set(repo_map):
            failures.append(
                "sources.lock.json: source repos do not match sources.json "
                f"(lock={sorted(lock_sources)}, sources={sorted(repo_map)})"
            )
        for repo, source in repo_map.items():
            entry = lock_sources.get(repo)
            if not entry:
                continue
            if entry.get("ref") != source["ref"]:
                failures.append(
                    f"sources.lock.json: {repo} ref {entry.get('ref')!r} != sources.json ref {source['ref']!r}"
                )
            lskills = entry.get("skills")
            if not isinstance(lskills, dict):
                failures.append(f"sources.lock.json: {repo} skills must be an object")
                continue
            expected = set(source["skills"])
            actual = set(lskills)
            if actual != expected:
                failures.append(
                    f"sources.lock.json: {repo} skills mismatch "
                    f"(missing={sorted(expected - actual)}, extra={sorted(actual - expected)})"
                )
            for name in sorted(expected & actual):
                skill_entry = lskills[name]
                if not isinstance(skill_entry, dict):
                    failures.append(f"sources.lock.json: {name} entry must be an object")
                    continue
                expected_path = skill_map.get(name, ("", ""))[1]
                if skill_entry.get("path") != expected_path:
                    failures.append(
                        f"sources.lock.json: {name} path {skill_entry.get('path')!r} != {expected_path!r}"
                    )
                tree = skill_entry.get("upstream_tree")
                if FULL_SHA.match(source["ref"]):
                    if not (isinstance(tree, str) and FULL_SHA.match(tree)):
                        failures.append(
                            f"sources.lock.json: {name} needs a 40-hex upstream_tree for pinned source {repo}"
                        )
                else:
                    if not (tree is None or (isinstance(tree, str) and FULL_SHA.match(tree))):
                        failures.append(f"sources.lock.json: {name} invalid upstream_tree {tree!r}")
                body = skill_entry.get("body_sha256")
                if not (isinstance(body, str) and SHA256_HEX.match(body)):
                    failures.append(f"sources.lock.json: {name} has invalid body_sha256")
                else:
                    lock_entries[name] = skill_entry

    for repo, source in repo_map.items():
        ref = source["ref"]
        if FULL_SHA.match(ref):
            if repo in pending_by_repo:
                failures.append(
                    f"sources.lock.json: stale pending_pins entry for {repo}; ref is pinned to {ref}"
                )
        else:
            if repo not in pending_by_repo:
                failures.append(
                    f"sources.json: {repo} ref {ref!r} is not a 40-hex commit SHA and has no documented pending_pins entry"
                )
            else:
                notes.append(f"{repo}: pending pin ({ref}): {pending_by_repo[repo]['reason']}")

    for repo in pending_by_repo:
        if repo not in repo_map:
            failures.append(f"sources.lock.json: pending_pins references unknown source {repo}")

    for name in bundled:
        md = ROOT / name / "SKILL.md"
        label = f"{name}/SKILL.md"
        try:
            text = read_text(md, label)
        except SyncError as error:
            failures.append(str(error))
            continue
        try:
            computed = body_sha256(text, label)
        except SyncError as error:
            failures.append(str(error))
            continue
        entry = lock_entries.get(name)
        if entry is not None and entry.get("body_sha256") != computed:
            failures.append(
                f"{name}: SKILL.md body hash {computed} does not match sources.lock.json {entry.get('body_sha256')}"
            )

    overrides = None
    try:
        overrides = load_overrides(required=True)
    except SyncError as error:
        failures.append(str(error))

    if overrides is not None:
        names = set(overrides)
        if names != set(bundled):
            failures.append(
                "overrides/descriptions.json keys mismatch: "
                f"missing={sorted(set(bundled) - names)}, extra={sorted(names - set(bundled))}"
            )
        for name in sorted(names & set(bundled)):
            md = ROOT / name / "SKILL.md"
            label = f"{name}/SKILL.md"
            try:
                current = parse_description(read_text(md, label), label)
            except SyncError as error:
                failures.append(f"{name}: {error}")
                continue
            if current != overrides[name]:
                failures.append(f"{name}: description differs from overrides/descriptions.json")

    if failures:
        for failure in failures:
            print(f"FAIL: {failure}")
        print(
            f"check failed: {len(failures)} problem(s); "
            f"{len(bundled)} bundled skills, {len(sources)} sources"
        )
        return 1

    override_count = len(overrides) if overrides is not None else 0
    print(
        f"OK: {len(bundled)} bundled skills, {len(sources)} sources, "
        f"{override_count} description overrides, {len(pending_by_repo)} pending pin(s); "
        "lockfile bodies and descriptions match"
    )
    for note in notes:
        print(f"note: {note}")
    return 0


def run_sync(dry_run: bool, update_lock_only: bool) -> int:
    try:
        config = load_sources()
    except SyncError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    sources = config["sources"]

    try:
        overrides = load_overrides(required=False)
    except SyncError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    if overrides is not None:
        known = {name for source in sources for name in source["skills"]}
        for extra in sorted(set(overrides) - known):
            print(
                f"warning: overrides/descriptions.json has unknown skill {extra}",
                file=sys.stderr,
            )

    existing_lock = read_existing_lock()
    old_sources = {
        entry["repo"]: entry
        for entry in existing_lock.get("sources", [])
        if isinstance(entry, dict) and isinstance(entry.get("repo"), str)
    } if isinstance(existing_lock.get("sources"), list) else {}
    pending_pins = existing_lock.get("pending_pins") if isinstance(existing_lock.get("pending_pins"), list) else []
    pending_by_repo = {
        entry["repo"]: entry
        for entry in pending_pins
        if isinstance(entry, dict)
        and isinstance(entry.get("repo"), str)
        and isinstance(entry.get("reason"), str)
        and entry["reason"].strip()
    }

    entries_by_repo: dict[str, dict] = {}
    updated: list[str] = []
    same: list[str] = []
    skipped: list[str] = []

    with tempfile.TemporaryDirectory(prefix="skills-sync-") as tmp:
        tmp_root = Path(tmp)
        for index, source in enumerate(sources):
            repo = source["repo"]
            ref = source["ref"]
            auth_env = source.get("auth")
            token = os.environ.get(auth_env) if auth_env else None
            skills = source["skills"]

            if not FULL_SHA.match(ref):
                if repo not in pending_by_repo:
                    print(
                        f"error {repo}: ref {ref!r} is not a 40-hex commit SHA and has no documented pending_pins entry",
                        file=sys.stderr,
                    )
                    return 1
                print(f"skip {repo}: pending pin ({ref}): {pending_by_repo[repo]['reason']}")
                skipped.extend(skills)
                entries_by_repo[repo] = local_lock_entries(
                    skills, old_sources.get(repo), repo, ref, keep_tree=False
                )
                continue

            checkout = tmp_root / f"source-{index}"
            try:
                clone_pinned(repo, ref, token, checkout)
            except SyncError as error:
                if auth_env and not token:
                    print(f"skip {repo}: set {auth_env} to sync this source ({error})")
                    skipped.extend(skills)
                    entries_by_repo[repo] = local_lock_entries(
                        skills, old_sources.get(repo), repo, ref, keep_tree=True
                    )
                    continue
                print(f"error {repo}: {error}", file=sys.stderr)
                return 1

            repo_entries: dict[str, dict] = {}
            for name, value in skills.items():
                path, preserve = skill_config(value, f"{repo}: {name}")
                src = checkout / path
                if not src.is_dir() or is_link_like(src):
                    print(f"error {repo}: missing {path}/SKILL.md", file=sys.stderr)
                    return 1
                try:
                    files = skill_files(src, f"upstream {repo}:{path}")
                    tree = upstream_tree(checkout, ref, path)
                except SyncError as error:
                    print(f"error {repo}: {error}", file=sys.stderr)
                    return 1
                if not any(p.relative_to(src).as_posix() == "SKILL.md" for p in files):
                    print(f"error {repo}: missing {path}/SKILL.md", file=sys.stderr)
                    return 1

                if update_lock_only:
                    md = ROOT / name / "SKILL.md"
                    label = f"{name}/SKILL.md"
                    try:
                        body = body_sha256(read_text(md, label), label)
                    except SyncError as error:
                        print(f"error {repo}: {error}", file=sys.stderr)
                        return 1
                    repo_entries[name] = {"path": path, "upstream_tree": tree, "body_sha256": body}
                    continue

                override = overrides.get(name) if overrides is not None else None
                if overrides is not None and name not in overrides:
                    print(
                        f"warning: overrides/descriptions.json has no entry for {name}",
                        file=sys.stderr,
                    )
                dest = ROOT / name
                staging = tmp_root / f"stage-{index}-{name}"
                preserve_all = sorted(set(preserve) | {"LICENSE"})
                try:
                    stage_skill(src, files, dest, staging, preserve_all, override, name)
                except SyncError as error:
                    print(f"error {repo}: {error}", file=sys.stderr)
                    return 1
                try:
                    staging_hash = tree_hash(staging, f"staging {name}")
                    dest_hash = tree_hash(dest, f"local {name}") if dest.exists() else None
                except SyncError as error:
                    print(f"error {repo}: {error}", file=sys.stderr)
                    return 1
                if dest_hash != staging_hash:
                    if dry_run:
                        updated.append(name)
                        print(f"would update {name}")
                    else:
                        try:
                            replace_tree(staging, dest, name)
                        except SyncError as error:
                            print(f"error {repo}: {error}", file=sys.stderr)
                            return 1
                        updated.append(name)
                        print(f"updated {name}")
                else:
                    same.append(name)
                md = staging / "SKILL.md"
                label = f"{name}/SKILL.md"
                try:
                    body = body_sha256(read_text(md, label), label)
                except SyncError as error:
                    print(f"error {repo}: {error}", file=sys.stderr)
                    return 1
                repo_entries[name] = {"path": path, "upstream_tree": tree, "body_sha256": body}

            entries_by_repo[repo] = repo_entries

    try:
        lock = build_lockfile(sources, entries_by_repo, pending_pins)
    except SyncError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1

    if update_lock_only:
        if dry_run:
            print("would update sources.lock.json" if lockfile_differs(lock) else "sources.lock.json unchanged")
            return 0
        if write_lockfile(lock):
            print("updated sources.lock.json")
        else:
            print("sources.lock.json unchanged")
        if skipped:
            print(f"skipped {len(skipped)} skill(s): {', '.join(sorted(skipped))}")
        return 0

    if dry_run:
        if lockfile_differs(lock):
            print("would update sources.lock.json")
        print(f"{len(same)} unchanged, {len(updated)} would update")
    else:
        if write_lockfile(lock):
            print("updated sources.lock.json")
        print(f"{len(same)} unchanged, {len(updated)} updated")

    if skipped:
        print(f"skipped {len(skipped)} skill(s): {', '.join(sorted(skipped))}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Sync bundled skill snapshots from pinned upstream commits."
    )
    parser.add_argument("--dry-run", action="store_true", help="report changes without writing")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--check",
        action="store_true",
        help="offline check: pinned refs, lockfile coverage/body hashes, description overrides",
    )
    mode.add_argument(
        "--update-lock",
        action="store_true",
        help="refresh sources.lock.json from pinned upstream commits without copying skills",
    )
    args = parser.parse_args()
    if args.check and args.dry_run:
        parser.error("--check cannot be combined with --dry-run")

    if args.check:
        return run_check()
    return run_sync(dry_run=args.dry_run, update_lock_only=args.update_lock)


if __name__ == "__main__":
    sys.exit(main())
