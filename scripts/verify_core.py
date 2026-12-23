#!/usr/bin/env python3
"""Shared constants and helpers for the skills-kit verifier modules.

Standard library only, Python >= 3.9, offline.
"""
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"
PLANS = ROOT / "memory-bank" / "plans"
CURRENT_FEATURE = PLANS / "2026-12-23-real-project-a-grade"
EXPECTED_DATE = "2026-12-23"

REAL_PROJECT_GATES: Tuple[str, ...] = (
    "ledgerly",
    "runtime",
    "evals",
    "harness_ab",
    "implement_spec_ui",
    "review_ratings",
    "archive",
    "remote_ci",
)

TARGET_TERMS = ("omp", "claude", "codex", "antigravity", "project")

TEMPLATE_NAMES = (
    "discovery.md",
    "spec.md",
    "tickets.md",
    "plan.md",
    "principles.md",
    "risks.md",
    "verification.md",
    "convergence.md",
    "features.json",
    "tdd.md",
    "AGENTS.md",
)

_UV = "u" + "v"


class Checker:
    def __init__(self) -> None:
        self.passed = 0
        self.failed = 0

    def ok(self, name: str) -> None:
        print(f"PASS  {name}")
        self.passed += 1

    def bad(self, name: str, detail: str = "") -> None:
        suffix = f" :: {detail}" if detail else ""
        print(f"FAIL  {name}{suffix}")
        self.failed += 1

    def check(self, condition: bool, name: str, detail: str = "") -> None:
        if condition:
            self.ok(name)
        else:
            self.bad(name, detail)


def read_file(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


def nonblank(path: Path) -> bool:
    return path.is_file() and bool(read_file(path).strip())


MARKDOWN_LINK_RE = re.compile(
    r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+[\"'][^\"']*[\"'])?\)"
)


def strip_code_blocks(text: str) -> str:
    text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
    text = re.sub(r"~~~.*?~~~", "", text, flags=re.DOTALL)
    return re.sub(r"`[^`\n]*`", "", text)


ARCHIVE_CONCRETE_RE = re.compile(
    r"(?:9b3a8bc4|222a1404|ee79d925|5d0355|7b681d|a52c956f)"
    r"|\b(?:3,?345,?140|3,?391,?917|3,?343,?790|3,?301,?945|3,?251,?954|5,?986,?365)\b"
    r"|\b(?:483|495|475|467|459)\s+(?:entries/files|entries|files)\b"
    r"|\b721/721\b|\b721\s+(?:entries/files|entries|files|members)\b",
    re.IGNORECASE,
)


def stale_archive_claim_problems(text: str) -> List[str]:
    hits: List[str] = []
    for line_no, line in enumerate(text.splitlines(), 1):
        for segment in re.split(r"(?<=。)|(?<=\.)\s+|</(?:p|li|td|h\d|div)>", line):
            if ARCHIVE_CONCRETE_RE.search(segment):
                hits.append(f"{line_no}: {segment.strip()[:140]}")
    return hits


def detail_of(result: subprocess.CompletedProcess) -> str:
    text = (result.stderr or result.stdout or "").strip()
    if not text:
        return f"exit {result.returncode}"
    line = text.splitlines()[-1].strip()
    if len(line) > 200:
        line = line[:197] + "..."
    return f"exit {result.returncode}: {line}"


def run(
    command: Sequence[Any],
    cwd: Path = ROOT,
    timeout: int = 120,
    env: Optional[Dict[str, str]] = None,
) -> subprocess.CompletedProcess:
    args = [str(part) for part in command]
    try:
        return subprocess.run(
            args,
            cwd=str(cwd),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            env=env,
        )
    except Exception as exc:
        return subprocess.CompletedProcess(args, 127, "", str(exc))


def load_json(path: Path) -> Tuple[Optional[Any], Optional[str]]:
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        return None, str(exc)
    try:
        return json.loads(text), None
    except json.JSONDecodeError as exc:
        return None, str(exc)
