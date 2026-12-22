#!/usr/bin/env python3
"""Generate a project-local verification skill (verify-<app>).

Usage:
    python scripts/new_verification_skill.py <app> [--dest DIR] [--root DIR] [--force]

Writes <root>/.agents/skills/verify-<slug>/SKILL.md by default from
templates/verify-app.md. --dest overrides the output directory for SKILL.md.
Uses only the Python standard library (>=3.9) and never touches the network.
"""
from __future__ import annotations

import argparse
import datetime as _dt
import re
import sys
from pathlib import Path

APP_SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def slugify(app: str) -> str:
    """Return a lowercase hyphenated slug for *app*."""
    return re.sub(r"[^a-z0-9]+", "-", app.strip().lower()).strip("-")


def find_template() -> Path:
    """Locate templates/verify-app.md relative to this script or the cwd."""
    here = Path(__file__).resolve()
    candidates = [
        here.parent.parent / "templates" / "verify-app.md",
        Path.cwd() / "templates" / "verify-app.md",
    ]
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    return candidates[0]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Generate a project-local verify-<app> skill from templates/verify-app.md.",
    )
    parser.add_argument("app", help="Application name (for example demo-app).")
    parser.add_argument(
        "--dest",
        metavar="DIR",
        help="Output directory for SKILL.md (default: <root>/.agents/skills/verify-<slug>).",
    )
    parser.add_argument(
        "--root",
        metavar="DIR",
        help="Project root used for the default destination (default: current directory).",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite an existing SKILL.md.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    app = args.app.strip()
    slug = slugify(app)
    if not app or not slug or not APP_SLUG_RE.fullmatch(slug):
        print(
            f"error: invalid app name {args.app!r}; use letters, digits or hyphens "
            "that produce a non-empty lowercase slug.",
            file=sys.stderr,
        )
        return 2

    template = find_template()
    if not template.is_file():
        print(f"error: template not found: {template}", file=sys.stderr)
        return 1

    if args.dest:
        out_dir = Path(args.dest).expanduser()
    else:
        root = Path(args.root).expanduser() if args.root else Path.cwd()
        out_dir = root / ".agents" / "skills" / f"verify-{slug}"
    target = out_dir / "SKILL.md"

    if target.exists() and not args.force:
        print(
            f"error: {target} already exists; pass --force to overwrite.",
            file=sys.stderr,
        )
        return 1

    text = template.read_text(encoding="utf-8")
    replacements = {
        "{{APP}}": app,
        "{{APP_SLUG}}": slug,
        "{{DATE}}": _dt.date.today().isoformat(),
    }
    for key, value in replacements.items():
        text = text.replace(key, value)

    text = text.replace("\r\n", "\n").replace("\r", "\n")
    if not text.endswith("\n"):
        text += "\n"

    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(text.encode("utf-8"))
    print(target)
    return 0


if __name__ == "__main__":
    sys.exit(main())
