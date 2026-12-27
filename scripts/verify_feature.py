#!/usr/bin/env python3
"""Execute a feature's features.json gates, failing closed.

Standard library only, Python >= 3.9.

Usage:
  python scripts/verify_feature.py [FEATURE]

FEATURE is a plan name under memory-bank/plans/ (for example
2026-12-22-mega-improvement) or a path to a plan directory or features.json
file. With no argument, the latest plan directory under memory-bank/plans/ is
used.

Each item check is either:
  - a list of arguments, run without a shell. Every "{python}" token is
    replaced with the current Python interpreter path; or
  - a legacy string, run through the shell for backwards compatibility.

Exits 0 only when every item has passes=true and its check exits 0. Missing,
blank or malformed files, missing passes/check fields, pending passes=false
items and non-zero checks all fail closed.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

ROOT = Path(__file__).resolve().parent.parent
PLANS_DIR = ROOT / "memory-bank" / "plans"


def resolve_feature(arg: Optional[str]) -> Optional[Tuple[Path, Path]]:
    if not arg:
        if not PLANS_DIR.is_dir():
            return None
        candidates = sorted(
            path for path in PLANS_DIR.iterdir() if path.is_dir()
        )
        if not candidates:
            return None
        feature_dir = candidates[-1]
        return feature_dir, feature_dir / "features.json"

    raw = Path(arg).expanduser()
    checks: List[Path] = []
    if raw.is_absolute():
        checks.append(raw)
    else:
        checks.append(Path.cwd() / raw)
        checks.append(ROOT / raw)
        if not str(arg).replace("\\", "/").rstrip("/").endswith("features.json"):
            checks.append(PLANS_DIR / raw)
        else:
            checks.append(PLANS_DIR / raw.parent)

    for candidate in checks:
        if candidate.is_dir():
            return candidate, candidate / "features.json"
        if candidate.is_file() and candidate.name == "features.json":
            return candidate.parent, candidate
    return None


def fail(message: str) -> int:
    print(f"FAIL  {message}")
    return 1


def run_check(
    check: Any, cwd: Path
) -> Tuple[bool, str, Optional[subprocess.CompletedProcess]]:
    if isinstance(check, list):
        if not check:
            return False, "check list is empty", None
        if not all(isinstance(part, str) for part in check):
            return False, "check list must contain only strings", None
        if not any(part.strip() for part in check):
            return False, "check list is blank", None
        command: Sequence[str] = [
            part.replace("{python}", sys.executable) for part in check
        ]
        try:
            result = subprocess.run(
                list(command),
                cwd=str(cwd),
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
            )
        except OSError as exc:
            return False, f"could not run check ({exc})", None
        return result.returncode == 0, "", result
    if isinstance(check, str):
        if not check.strip():
            return False, "check string is blank", None
        try:
            result = subprocess.run(
                check,
                shell=True,
                cwd=str(cwd),
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
            )
        except OSError as exc:
            return False, f"could not run check ({exc})", None
        return result.returncode == 0, "", result
    return False, "check must be a list of arguments or a string", None


def print_output(result: Optional[subprocess.CompletedProcess]) -> None:
    if result is None:
        return
    combined = []
    if result.stdout and result.stdout.strip():
        combined.append(result.stdout.rstrip())
    if result.stderr and result.stderr.strip():
        combined.append(result.stderr.rstrip())
    for block in combined:
        for line in block.splitlines():
            print(f"    {line}")


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Execute a feature's features.json gates (fail-closed)."
    )
    parser.add_argument(
        "feature",
        nargs="?",
        default=None,
        help="Plan name under memory-bank/plans/ or a path to the plan directory.",
    )
    args = parser.parse_args(argv)

    resolved = resolve_feature(args.feature)
    if resolved is None:
        if args.feature:
            print(f"FAIL  feature not found: {args.feature}")
        else:
            parser.print_usage(sys.stderr)
        return 2

    feature_dir, features_path = resolved
    if not features_path.exists():
        return fail(f"missing {features_path}")
    if not features_path.is_file():
        return fail(f"not a regular file: {features_path}")
    try:
        raw = features_path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        return fail(f"cannot read {features_path}: {exc}")
    if not raw.strip():
        return fail(f"blank features file: {features_path}")

    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        return fail(f"malformed JSON in {features_path}: {exc}")
    if not isinstance(data, dict):
        return fail(f"features.json must be a JSON object: {features_path}")
    items = data.get("items")
    if not isinstance(items, list) or not items:
        return fail(f"features.json has no items list: {features_path}")

    failed = False
    for index, item in enumerate(items, 1):
        if not isinstance(item, dict):
            print(f"FAIL  item #{index} malformed (not an object)")
            failed = True
            continue
        item_id = item.get("id")
        if not isinstance(item_id, str) or not item_id.strip():
            item_id = f"item-{index}"
        description = item.get("description")
        if not isinstance(description, str):
            description = ""
        description = description.strip()

        if "passes" not in item:
            print(f"FAIL  {item_id} malformed (missing passes): {description}")
            failed = True
            continue
        passes = item.get("passes")
        if not isinstance(passes, bool):
            print(f"FAIL  {item_id} malformed (passes must be true or false): {description}")
            failed = True
            continue
        if "check" not in item:
            print(f"FAIL  {item_id} malformed (missing check): {description}")
            failed = True
            continue

        if not passes:
            print(f"FAIL  {item_id} pending (fail-closed): {description}")
            failed = True
            continue

        ok, reason, result = run_check(item.get("check"), ROOT)
        if ok:
            print(f"PASS  {item_id} {description}".rstrip())
        else:
            detail = reason or "check exited non-zero"
            print(f"FAIL  {item_id} {description} :: {detail}".rstrip())
            print_output(result)
            failed = True

    print(f"\nfeature: {feature_dir.name}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
