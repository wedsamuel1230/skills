#!/usr/bin/env python3
"""Validate and run Wed Mode regression cases (evals/regressions.json).

Schema (version 1):

    {
      "version": 1,
      "cases": [
        {
          "id": "unique-case-id",
          "error": "what went wrong before",
          "category": "config|eval|...",
          "rule": "invariant the case protects",
          "catching_test": "test that catches the regression",
          "check": ["{python}", "-c", "..."],
          "fails_on_old_bug": "why the check fails on the old bug"
        }
      ]
    }

``check`` is a non-empty argv list containing the ``{python}`` placeholder;
at run time every token's ``{python}`` becomes ``sys.executable`` and the
command runs with the repository root as cwd. Stdlib only, no network.

Usage:
  python scripts/eval_regressions.py --check [--path PATH]
  python scripts/eval_regressions.py --run   [--path PATH]

Exit codes: 0 valid / all checks pass, 1 invalid schema or a failing check.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CASES_PATH = ROOT / "evals" / "regressions.json"

REQUIRED_STRING_FIELDS = (
    "id",
    "error",
    "category",
    "rule",
    "catching_test",
    "fails_on_old_bug",
)
PYTHON_PLACEHOLDER = "{python}"


def load_cases(path: Any) -> Any:
    """Load regression cases JSON from *path*; raises ValueError on I/O or JSON errors."""
    cases_path = Path(path)
    try:
        text = cases_path.read_text(encoding="utf-8")
    except OSError as error:
        raise ValueError(f"cannot read cases {cases_path}: {error}") from error
    try:
        return json.loads(text)
    except json.JSONDecodeError as error:
        raise ValueError(f"invalid JSON in {cases_path}: {error}") from error


def validate_cases(data: Any) -> List[str]:
    """Return a list of schema errors; empty means valid."""
    problems: List[str] = []
    if not isinstance(data, dict):
        return ["cases file must be a JSON object"]

    version = data.get("version")
    if "version" not in data:
        problems.append("version: missing field")
    elif isinstance(version, bool) or version != 1:
        problems.append("version: must be 1")

    cases = data.get("cases")
    if "cases" not in data:
        return problems + ["cases: missing field"]
    if not isinstance(cases, list):
        return problems + ["cases: must be a list"]
    if not cases:
        return problems + ["cases: must contain at least one case"]

    seen = set()
    for index, case in enumerate(cases, 1):
        label = f"case #{index}"
        if not isinstance(case, dict):
            problems.append(f"{label}: must be a JSON object")
            continue

        case_id = case.get("id")
        if isinstance(case_id, str) and case_id.strip():
            label = f"case {case_id!r}"
            if case_id in seen:
                problems.append(f"{label}: duplicate id")
            seen.add(case_id)

        for field in REQUIRED_STRING_FIELDS:
            value = case.get(field)
            if field not in case:
                problems.append(f"{label}: missing {field}")
            elif not isinstance(value, str) or not value.strip():
                problems.append(f"{label}: {field} must be a non-empty string")

        check = case.get("check")
        if "check" not in case:
            problems.append(f"{label}: missing check")
        elif not isinstance(check, list):
            problems.append(f"{label}: check must be a list of argv strings")
        elif not check:
            problems.append(f"{label}: check must not be empty")
        else:
            has_placeholder = False
            for token_index, token in enumerate(check):
                if not isinstance(token, str):
                    problems.append(
                        f"{label}: check[{token_index}] must be a string"
                    )
                    continue
                if not token.strip():
                    problems.append(
                        f"{label}: check[{token_index}] must not be blank"
                    )
                    continue
                if PYTHON_PLACEHOLDER in token:
                    has_placeholder = True
            if not has_placeholder:
                problems.append(
                    f"{label}: check must use the {PYTHON_PLACEHOLDER} placeholder"
                )
    return problems


def _resolve_path(raw: Optional[str]) -> Path:
    if raw is None:
        return DEFAULT_CASES_PATH
    return Path(raw)


def _run_check(case: Dict[str, Any], cwd: Path, timeout: float = 120.0) -> Dict[str, Any]:
    command = [token.replace(PYTHON_PLACEHOLDER, sys.executable) for token in case["check"]]
    try:
        completed = subprocess.run(
            command,
            cwd=str(cwd),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
        )
        return {
            "id": case["id"],
            "passed": completed.returncode == 0,
            "returncode": completed.returncode,
            "stdout": completed.stdout,
            "stderr": completed.stderr,
        }
    except subprocess.TimeoutExpired:
        return {
            "id": case["id"],
            "passed": False,
            "returncode": None,
            "stdout": "",
            "stderr": f"timed out after {timeout:.0f}s",
        }
    except OSError as error:
        return {
            "id": case["id"],
            "passed": False,
            "returncode": None,
            "stdout": "",
            "stderr": f"could not start check: {error}",
        }


def run_cases(
    data: Dict[str, Any], cwd: Optional[Path] = None, timeout: float = 120.0
) -> List[Dict[str, Any]]:
    workdir = Path(cwd) if cwd is not None else ROOT
    return [_run_check(case, workdir, timeout=timeout) for case in data["cases"]]


def _snippet(text: str, limit: int = 400) -> str:
    compact = text.strip()
    if len(compact) <= limit:
        return compact
    return compact[:limit] + "..."


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate or run Wed Mode regression cases (stdlib only)."
    )
    parser.add_argument(
        "--path",
        default=None,
        metavar="PATH",
        help="cases JSON path (default: evals/regressions.json)",
    )
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--check",
        action="store_true",
        help="validate the schema only (default)",
    )
    mode.add_argument(
        "--run",
        action="store_true",
        help="run every case check with {python} replaced by this interpreter",
    )
    args = parser.parse_args(argv)

    cases_path = _resolve_path(args.path)
    try:
        data = load_cases(cases_path)
    except ValueError as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1

    problems = validate_cases(data)
    if problems:
        for problem in problems:
            print(f"ERROR: {problem}", file=sys.stderr)
        return 1

    if args.check or not args.run:
        print(f"OK: {cases_path} schema valid ({len(data['cases'])} cases)")
        return 0

    results = run_cases(data)
    failed = 0
    for result in results:
        if result["passed"]:
            print(f"PASS {result['id']}")
        else:
            failed += 1
            print(
                f"FAIL {result['id']} (exit {result['returncode']})"
            )
            output = "\n".join(
                part for part in (result["stdout"], result["stderr"]) if part and part.strip()
            )
            if output:
                print("  " + _snippet(output).replace("\n", "\n  "))
    print(f"{len(results) - failed}/{len(results)} regression checks passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
