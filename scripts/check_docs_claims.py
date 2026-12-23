#!/usr/bin/env python3
"""Deterministic docs-claims checks for the skills-kit verifier.

Verifies that current docs/evidence claims which can be measured stay truthful:
- docs-trim metric table rows match actual file bytes/lines;
- archive evidence names the same source commit as the external sidecar;
- risks R19 reports the actual verify.py size/line count;
- historical live summary/harness wording does not present stale current claims.

Standard library only, Python >= 3.9, offline.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import List, Tuple

try:
    from .context_budget import problems as context_budget_problems
except ImportError:
    from context_budget import problems as context_budget_problems

ROOT = Path(__file__).resolve().parent.parent
PLAN = ROOT / "memory-bank" / "plans" / "2026-12-23-real-project-a-grade"
DOCS_TRIM = PLAN / "evidence" / "docs-trim-2026-12-23.md"
ZIP_EVIDENCE = PLAN / "evidence" / "zip-2026-12-23.md"
RISKS = PLAN / "risks.md"
LIVE_SUMMARY = PLAN / "evidence" / "live" / "summary.md"
HARNESS = PLAN / "evidence" / "live" / "harness-2026-12-23.md"
VERIFY_PY = ROOT / "scripts" / "verify.py"
SIDECAR = ROOT.parent / "skills-2026-12-23.zip.sha256"
METRIC_ROW_RE = re.compile(r"^\|\s*`([^`]+)`\s*\|\s*([\d,]+)\s*/\s*([\d,]+)\s*\|\s*$")
SHA_RE = re.compile(r"\b[0-9a-f]{40}\b")


def _read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


def _measure(path: Path) -> Tuple[int, int]:
    data = path.read_bytes()
    return len(data), data.count(b"\n")


def _metric_problems() -> List[str]:
    text = _read(DOCS_TRIM)
    if not text:
        return [f"missing {DOCS_TRIM}"]
    rows = 0
    problems: List[str] = []
    in_metrics = False
    seen_verify = False
    for line in text.splitlines():
        if line.startswith("## Metrics"):
            in_metrics = True
            continue
        if in_metrics and line.startswith("## "):
            break
        if not in_metrics:
            continue
        match = METRIC_ROW_RE.match(line.strip())
        if not match:
            continue
        rows += 1
        rel, claimed_bytes, claimed_lines = match.groups()
        path = ROOT / rel
        if not path.is_file():
            problems.append(f"{rel}: missing")
            continue
        actual_bytes, actual_lines = _measure(path)
        if actual_bytes != int(claimed_bytes.replace(",", "")) or actual_lines != int(claimed_lines.replace(",", "")):
            problems.append(
                f"{rel}: table {claimed_bytes}/{claimed_lines}, actual {actual_bytes:,}/{actual_lines:,}"
            )
        if rel == "scripts/verify.py":
            seen_verify = True
    if rows < 10:
        problems.append(f"too few metric rows: {rows}")
    if not seen_verify:
        problems.append("scripts/verify.py row missing")
    return problems


def _archive_source_problems() -> List[str]:
    text = _read(ZIP_EVIDENCE)
    if not text:
        return [f"missing {ZIP_EVIDENCE}"]
    problems: List[str] = []
    source_line = next((line for line in text.splitlines() if "Final build source" in line), "")
    if not source_line:
        return ["archive evidence has no Final build source line"]
    shas = SHA_RE.findall(source_line)
    if not shas:
        return ["archive evidence Final build source has no 40-hex commit"]
    if not SIDECAR.is_file():
        return []
    sidecar = _read(SIDECAR)
    match = re.search(r"Source commit:\s*([0-9a-f]{40})", sidecar)
    if not match:
        return ["external sidecar has no Source commit"]
    sidecar_sha = match.group(1)
    if sidecar_sha not in shas:
        problems.append(f"archive evidence source {shas} != sidecar {sidecar_sha}")
    if sidecar_sha not in text:
        problems.append(f"archive evidence omits sidecar source {sidecar_sha}")
    return problems


def _risk_problems() -> List[str]:
    text = _read(RISKS)
    if not text:
        return [f"missing {RISKS}"]
    row = next((line for line in text.splitlines() if line.startswith("| R19 |")), "")
    if not row:
        return ["R19 row missing"]
    actual_bytes, actual_lines = _measure(VERIFY_PY)
    problems: List[str] = []
    if f"{actual_bytes:,}" not in row:
        problems.append(f"R19 missing actual verify.py bytes {actual_bytes:,}")
    if f"{actual_lines:,}" not in row:
        problems.append(f"R19 missing actual verify.py lines {actual_lines:,}")
    if "~200 KB/~5k" in row or "splitting without behavior change remains open" in row:
        problems.append("R19 still has stale monolith wording")
    return problems


def _historical_live_problems() -> List[str]:
    summary = _read(LIVE_SUMMARY)
    harness = _read(HARNESS)
    problems: List[str] = []
    if not summary:
        problems.append(f"missing {LIVE_SUMMARY}")
    else:
        head = "\n".join(summary.splitlines()[:8])
        if "Historical snapshot" not in head:
            problems.append("live summary first lines lack Historical snapshot banner")
        if "Current kit state" in head:
            problems.append("live summary historical banner still says Current kit state")
    if not harness:
        problems.append(f"missing {HARNESS}")
    else:
        if not all(token in harness for token in ("286", "294", "362", "370")):
            problems.append("harness evidence missing 286/294/362/370 counts")
        if "365 control; 373 kit" in harness or "373 kit; 365 control" in harness:
            problems.append("harness evidence still has duplicate/garbled count wording")
    return problems


def evaluate() -> List[Tuple[str, str]]:
    """Return (claim name, problem detail); empty detail means pass."""
    return [
        ("docs-trim metric rows match actual file bytes/lines", "; ".join(_metric_problems())),
        ("archive evidence source matches external sidecar", "; ".join(_archive_source_problems())),
        ("risks R19 reports actual verify.py size/line count", "; ".join(_risk_problems())),
        ("historical live summary/harness wording is clean", "; ".join(_historical_live_problems())),
        ("context-budget table matches measured skill metadata", "; ".join(context_budget_problems())),
    ]


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check docs claims against measured files.")
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args(argv)
    failed = 0
    for name, detail in evaluate():
        if detail:
            failed += 1
            print(f"FAIL  {name} :: {detail}")
        elif not args.quiet:
            print(f"PASS  {name}")
    print(f"{len(evaluate()) - failed} passed, {failed} failed")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
