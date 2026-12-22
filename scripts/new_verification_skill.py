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
import json
import re
import sys
from pathlib import Path

APP_SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def slugify(app: str) -> str:
    """Return a lowercase hyphenated slug for *app*."""
    return re.sub(r"[^a-z0-9]+", "-", app.strip().lower()).strip("-")


def has_control_chars(value: str) -> bool:
    """Return True when *value* contains control or line-break characters."""
    for char in value:
        code = ord(char)
        if code < 0x20 or 0x7F <= code <= 0x9F or char in "\u2028\u2029":
            return True
    return False


def render_template(text: str, app: str, slug: str, date: str) -> str:
    """Fill template placeholders, safely quoting the YAML description."""
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = text.replace("{{APP_SLUG}}", slug).replace("{{DATE}}", date)

    lines = text.split("\n")
    in_frontmatter = bool(lines) and lines[0] == "---"
    for index, line in enumerate(lines):
        if index == 0 and line == "---":
            continue
        if in_frontmatter and line == "---":
            in_frontmatter = False
            continue
        if in_frontmatter and line.startswith("description:"):
            value = line.split(":", 1)[1].strip()
            if len(value) >= 2 and value.startswith('"') and value.endswith('"'):
                try:
                    description = json.loads(value)
                except json.JSONDecodeError:
                    description = value[1:-1]
            else:
                description = value
            description = description.replace("{{APP}}", app)
            lines[index] = "description: " + json.dumps(description, ensure_ascii=False)
        else:
            lines[index] = line.replace("{{APP}}", app)

    text = "\n".join(lines)
    if not text.endswith("\n"):
        text += "\n"
    return text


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

    if has_control_chars(args.app):
        print(
            f"error: invalid app name {args.app!r}; control characters and newlines "
            "are not allowed.",
            file=sys.stderr,
        )
        return 2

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

    text = render_template(
        template.read_text(encoding="utf-8"),
        app,
        slug,
        _dt.date.today().isoformat(),
    )

    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(text.encode("utf-8"))
    print(target)
    return 0


if __name__ == "__main__":
    sys.exit(main())
