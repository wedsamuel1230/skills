#!/usr/bin/env python3
"""Render an opencode command as a SKILL.md wrapper for Codex and AntiGravity.

Usage: render-command-skill.py <command.md> <skills_dir> [--force]

Writes <skills_dir>/<name>/SKILL.md. The body is copied unchanged; the
frontmatter keeps only name and description, which both agents require.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path


def parse_command(text: str) -> tuple[dict[str, str], str]:
    """Return (frontmatter, body) for a Markdown command file."""
    if not text.startswith("---"):
        return {}, text

    end = text.find("\n---", 3)
    if end == -1:
        return {}, text

    raw = text[3:end].strip("\n")
    body = text[end + 4 :].lstrip("\n")
    data: dict[str, str] = {}

    lines = raw.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if ":" not in line or line.startswith((" ", "\t", "-")):
            i += 1
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()
        if value in {">", ">-", "|", "|-"}:
            block: list[str] = []
            i += 1
            while i < len(lines) and (lines[i].startswith((" ", "\t")) or not lines[i].strip()):
                block.append(lines[i].strip())
                i += 1
            value = " ".join(part for part in block if part)
        else:
            i += 1
        data[key] = value
    return data, body


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("source")
    parser.add_argument("skills_dir")
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()

    source = Path(args.source)
    text = source.read_text(encoding="utf-8")
    frontmatter, body = parse_command(text)
    name = frontmatter.get("name") or source.stem
    description = frontmatter.get("description") or f"Run the {name} pipeline stage."
    description = " ".join(description.split())

    dest = Path(args.skills_dir) / name / "SKILL.md"
    if dest.exists() and not args.force:
        print(f"  skip existing {dest}")
        return 0

    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(
        f"---\nname: {name}\ndescription: {description}\n---\n\n{body.rstrip()}\n",
        encoding="utf-8",
    )
    print(f"  installed command skill {name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
