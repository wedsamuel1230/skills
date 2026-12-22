#!/usr/bin/env python3
"""Validate memory bank structure and content.

Standard library only, Python >= 3.9. No network access and no external
runtime is required.

Usage:
  python scripts/validate_memory_bank.py [PATH] [--fix]

PATH is the project root that contains memory-bank/ (default: current
directory). Exits 0 when the bank is valid and 1 when any check fails.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

REQUIRED_FILES: Dict[str, List[str]] = {
    "projectbrief.md": ["# Project Brief", "## Goal", "## Constraints"],
    "activeContext.md": [
        "# Active Context",
        "## Agent Context",
        "## Current Task",
        "## Pending",
        "## Recovery Instructions",
    ],
    "SESSION.md": ["# Session Log"],
    "master-plan.md": ["# Master Plan", "## Milestones"],
    "README.md": ["# Memory Bank"],
}

REQUIRED_DIRS = ["logs", "archive", "plans"]

PLACEHOLDER_RE = re.compile(
    r"\[(?:What|Who|Criterion|Each|Next|Following|Future|Description|Name|"
    r"Checklist|Key libraries|e\.g\.|optional)|TASK-XXX|YYYY-MM-DD"
)

PLAN_HEADER_RE = re.compile(
    r"^\*\*Feature:\*\*\s*<(?:name|feature)>|^\*\*Date:\*\*\s*YYYY-MM-DD",
    re.MULTILINE,
)

FIX_CONTENT: Dict[str, str] = {
    "projectbrief.md": (
        "# Project Brief\n\n## Goal\nDescribe the project goal.\n\n"
        "## Constraints\n- Platform: record the target platforms.\n"
    ),
    "activeContext.md": (
        "# Active Context\n\n## Agent Context\nRecord the agent context.\n\n"
        "## Current Task\nRecord the current task.\n\n## Pending\n- [ ] Record pending work.\n\n"
        "## Recovery Instructions\nRead the bank files in order and resume.\n"
    ),
    "SESSION.md": (
        "# Session Log\n\n## Session - Initialized\n"
        "**Objective:** Initialize the bank.\n\n"
        "**Verified:** none (initialization only)\n"
    ),
    "master-plan.md": (
        "# Master Plan\n\n## Milestones\n1. [ ] Phase 1: Record the first milestone.\n"
    ),
    "README.md": "# Memory Bank\n\nPersistent context files for AI-assisted sessions.\n",
}


def substantive(text: str) -> bool:
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith("#"):
            continue
        if stripped.startswith("<!--"):
            continue
        if stripped in ("---", "***"):
            continue
        return True
    return False


def read_text(path: Path) -> Tuple[Optional[str], Optional[str]]:
    try:
        return path.read_text(encoding="utf-8"), None
    except (OSError, UnicodeDecodeError) as exc:
        return None, str(exc)


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate a project memory bank (Python standard library only)."
    )
    parser.add_argument(
        "path",
        nargs="?",
        default=".",
        help="Project root that contains memory-bank/ (default: current directory).",
    )
    parser.add_argument(
        "--fix",
        action="store_true",
        help="Create missing directories and missing required files where possible.",
    )
    args = parser.parse_args(argv)

    target = Path(args.path).expanduser().resolve()
    memory_bank = target / "memory-bank"
    if (
        not memory_bank.exists()
        and target.is_dir()
        and target.name == "memory-bank"
    ):
        memory_bank = target
        target = target.parent

    failures: List[str] = []
    passes: List[str] = []

    if not memory_bank.exists():
        if args.fix:
            memory_bank.mkdir(parents=True, exist_ok=True)
        else:
            print(f"FAIL  memory-bank/ missing at {memory_bank}")
            return 1

    for dir_name in REQUIRED_DIRS:
        dir_path = memory_bank / dir_name
        if dir_path.is_dir():
            passes.append(f"memory-bank/{dir_name}/")
        elif args.fix:
            dir_path.mkdir(parents=True, exist_ok=True)
            passes.append(f"memory-bank/{dir_name}/")
        else:
            failures.append(f"memory-bank/{dir_name}/ missing directory")

    for filename, headings in REQUIRED_FILES.items():
        file_path = memory_bank / filename
        if not file_path.exists():
            if args.fix:
                file_path.write_bytes(FIX_CONTENT[filename].encode("utf-8"))
            else:
                failures.append(f"{filename}: missing file")
                continue
        if not file_path.is_file():
            failures.append(f"{filename}: not a regular file")
            continue
        text, error = read_text(file_path)
        if text is None:
            failures.append(f"{filename}: cannot read ({error})")
            continue
        if not text.strip():
            failures.append(f"{filename}: blank file")
            continue
        missing = [heading for heading in headings if heading not in text]
        if missing:
            failures.append(
                f"{filename}: missing required heading(s): {', '.join(missing)}"
            )
            continue
        if not substantive(text):
            failures.append(f"{filename}: no substantive content beyond headings")
            continue
        match = PLACEHOLDER_RE.search(text)
        if match:
            failures.append(
                f"{filename}: template placeholder remains ({match.group(0)})"
            )
            continue
        passes.append(filename)

    plans = memory_bank / "plans"
    if plans.is_dir():
        for path in sorted(plans.rglob("*")):
            if path.is_dir():
                continue
            if path.name.startswith("."):
                continue
            if path.suffix.lower() not in (".md", ".json"):
                continue
            rel = path.relative_to(memory_bank).as_posix()
            text, error = read_text(path)
            if text is None:
                failures.append(f"{rel}: cannot read ({error})")
                continue
            if not text.strip():
                failures.append(f"{rel}: blank plan artifact")
                continue
            if path.suffix.lower() == ".md":
                match = PLAN_HEADER_RE.search(text)
                if match:
                    failures.append(
                        f"{rel}: template header remains ({match.group(0)})"
                    )
                    continue
            passes.append(rel)

    for name in passes:
        print(f"PASS  {name}")
    for failure in failures:
        print(f"FAIL  {failure}")

    passed = len(passes)
    failed = len(failures)
    print(f"\n{passed} passed, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
