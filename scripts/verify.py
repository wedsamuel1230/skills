#!/usr/bin/env python3
"""Single portable verification sensor for the skills kit.

Standard library only, Python >= 3.9, offline. Temp directories use tempfile.

Usage:
  python scripts/verify.py                     # all categories + evals + current feature gates
  python scripts/verify.py --check installer   # one category, no feature gates
  python scripts/verify.py --check real-project --gate ledgerly  # targeted evidence gate
  python scripts/verify.py --no-features       # skip current feature gates

Categories: installer, verification, ci, supply-chain, bundle, context,
mechanisms, docs, closure, real-project (targeted --gate ledgerly/runtime/
evals/harness_ab/implement_spec_ui/review_ratings/archive/remote_ci).

Category runs never execute the current plan's features.json gates, so the
default run can execute feature gates through verify_feature.py without
recursion.
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"
PLANS = ROOT / "memory-bank" / "plans"
RESEARCH_FEATURE = PLANS / "2026-12-22-mega-improvement"
CURRENT_FEATURE = PLANS / "2026-12-23-real-project-a-grade"
OLD_FEATURE = PLANS / "2026-11-30-skill-pipeline"
EXPECTED_DATE = "2026-12-22"

SKILL_NAMES: Tuple[str, ...] = (
    "grilling",
    "grill-with-docs",
    "domain-modeling",
    "to-spec",
    "to-tickets",
    "implement",
    "implement-spec",
    "tdd",
    "code-review",
    "retro",
    "handoff",
    "memory-bank-management",
    "setup-matt-pocock-skills",
    "research",
    "triage",
    "codebase-design",
    "writing-for-agents",
)

COMMAND_NAMES: Tuple[str, ...] = (
    "pipeline",
    "setup",
    "recover",
    "discover",
    "define",
    "plan",
    "build",
    "verify",
    "converge",
    "learn",
)

CATEGORIES: Tuple[str, ...] = (
    "installer",
    "verification",
    "ci",
    "supply-chain",
    "bundle",
    "context",
    "mechanisms",
    "docs",
    "closure",
    "real-project",
)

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

ADR_NAMES = (
    "0001-seven-stage-pipeline.md",
    "0002-plan-artifact-set.md",
    "0003-evidence-and-fitness-checks.md",
    "0004-cross-platform-distribution.md",
    "0005-supply-chain-pinning.md",
    "0006-trigger-evals-and-description-overrides.md",
    "0007-verification-generator-and-learn-ladder.md",
    "0008-drop-writing-plans-from-default.md",
)

RESEARCH_NAMES = (
    "open-questions-2026-12-22.md",
    "primary-sources-2026-12-22.md",
    "repo-audit-2026-12-22.md",
    "skill-metadata-inventory-2026-12-22.md",
    "upstream-competitors-2026-12-22.md",
)

DOC_DATE_FILES = (
    "README.md",
    "MANIFEST.md",
    "NOTICE.md",
    "RATING.md",
    "RATING-EVIDENCE.md",
    "HANDOVER.md",
    "memory-bank/techContext.md",
    "docs/adr/README.md",
    "pages/skills-pipeline.html",
)

OLD_REQUIRED = (
    "discovery.md",
    "principles.md",
    "risks.md",
    "verification.md",
    "convergence.md",
    "features.json",
    "research/agent-viability-2026-11-30.md",
    "research/grade-a-2026-11-30.md",
    "research/open-source-comparison-2026-11-30.md",
)

CURRENT_IDS = tuple(f"F{i}" for i in range(1, 12))

PY_FILES = (
    "install.py",
    "scripts/verify.py",
    "scripts/verify_feature.py",
    "scripts/validate_memory_bank.py",
)

FORBIDDEN_INSTALL_RE = re.compile(r"\bnpx\b|(?<![-\w])skills\.sh")

_UV = "u" + "v"
UV_RE = re.compile(
    r"""["']"""
    + _UV
    + r"""["']|\b"""
    + _UV
    + r"""\s+run\b"""
)
TEMP_RE = re.compile("/" + "tmp" + r"\b")
TEMPLATE_HEADER_RE = re.compile(
    r"^\*\*Feature:\*\*\s*<(?:name|feature)>|^\*\*Date:\*\*\s*YYYY-MM-DD",
    re.MULTILINE,
)
BASH4_CASEMOD_RE = re.compile(r"\$\{[^}]*[,^][,^]?\}")
LADDER_RE = re.compile(
    r"architecture\s*(?:->|\u2192|to|,)\s*types\s*(?:->|\u2192|to|,)\s*"
    r"lint\s*(?:->|\u2192|to|,)\s*test\s*(?:->|\u2192|to|,)\s*docs",
    re.IGNORECASE,
)

FULL_SHA_RE = re.compile(r"^[0-9a-f]{40}$")
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")

STDLIB_NAMES: Set[str] = set(
    getattr(
        sys,
        "stdlib_module_names",
        (
            "__future__",
            "argparse",
            "ast",
            "collections",
            "dataclasses",
            "datetime",
            "enum",
            "errno",
            "functools",
            "glob",
            "hashlib",
            "importlib",
            "io",
            "itertools",
            "json",
            "math",
            "os",
            "pathlib",
            "re",
            "shlex",
            "shutil",
            "stat",
            "subprocess",
            "sys",
            "tempfile",
            "textwrap",
            "time",
            "traceback",
            "typing",
        ),
    )
)

NETWORK_MODULES = {
    "urllib",
    "http",
    "socket",
    "ssl",
    "ftplib",
    "smtplib",
    "telnetlib",
    "requests",
    "httpx",
    "aiohttp",
}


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
PLACEHOLDER_TOKEN_RE = re.compile(r"[<>*{}]|YYYY|X{2,}")
KIT_REF_DIRS = ("scripts", "templates", "evals", "overrides")
TEMPLATE_TOKENS = set(TEMPLATE_NAMES) | {"verify-app.md"}
COMMAND_RESULT_RE = re.compile(
    r"->|\u2192|\bpassed\b|\bfailed\b|\bexit\s*0\b|\bexit\s*[1-9]\b|"
    r"\bno errors detected\b|\bPASS\b|\bOK\b|sha256|:\s*None\b|\d+\s*/\s*\d+",
    re.IGNORECASE,
)
COMMAND_RUN_RE = re.compile(
    r"`[^`\n]*(?:python|bash|pwsh|powershell|unzip|git|npm|node|py_compile|"
    r"verify\.py|verify_feature|validate_memory_bank|eval_skills|install\.py|sync-skills|find_python)[^`\n]*`"
    r"|\b(?:python|python3|bash|pwsh|powershell|unzip|git)\s+[A-Za-z0-9_.\-/\\]+",
    re.IGNORECASE,
)
PLACEHOLDER_EVIDENCE_RE = re.compile(
    r"^(?:to record|to be recorded|tbd|todo|pending|not[- ]run)\b", re.IGNORECASE
)
BAD_STATUS_RE = re.compile(
    r"\b(?:pending|unchecked|not[- ]run|todo|tbd|in progress|blocked|fail|failed)\b",
    re.IGNORECASE,
)
GOOD_STATUS_RE = re.compile(
    r"\b(?:pass|passed|verified|done|complete|closed)\b", re.IGNORECASE
)


def strip_code_blocks(text: str) -> str:
    text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
    text = re.sub(r"~~~.*?~~~", "", text, flags=re.DOTALL)
    return re.sub(r"`[^`\n]*`", "", text)


def split_frontmatter(text: str) -> Tuple[Optional[str], str]:
    if not text.startswith("---"):
        return None, text
    end = text.find("\n---", 3)
    if end == -1:
        return None, text
    return text[3:end], text[end + 4 :].lstrip("\n")


def markdown_docs_for_links() -> List[Path]:
    files: Set[Path] = set()
    for pattern in ("*.md", "templates/**/*.md", "docs/**/*.md"):
        for path in ROOT.glob(pattern):
            if path.is_file():
                files.add(path)
    return sorted(files)


def relative_link_problems(path: Path) -> List[str]:
    text = strip_code_blocks(read_file(path))
    problems: List[str] = []
    for match in MARKDOWN_LINK_RE.finditer(text):
        raw = match.group(1).strip()
        if raw.startswith(("http://", "https://", "mailto:", "#", "data:")):
            continue
        if raw.startswith("/"):
            continue
        target = raw.split("#", 1)[0].split("?", 1)[0].strip("<>")
        if not target:
            continue
        target = target.replace("%20", " ")
        if not (path.parent / target).exists():
            problems.append(f"{path.relative_to(ROOT).as_posix()}: {raw}")
    return problems


def resolve_kit_ref(token: str, base: Optional[Path] = None) -> Optional[bool]:
    token = token.strip().strip(".,;:")
    if not token or " " in token or PLACEHOLDER_TOKEN_RE.search(token):
        return None
    if token.startswith("/"):
        name = token.lstrip("/")
        if name in SKILL_NAMES:
            return (ROOT / name / "SKILL.md").is_file()
        return None
    if token in SKILL_NAMES:
        return (ROOT / token / "SKILL.md").is_file()
    if token in TEMPLATE_TOKENS:
        return (ROOT / "templates" / token).is_file()
    if token.endswith("/"):
        return None
    if "/" not in token and not re.search(r"\.(?:md|json|py|sh|html)$", token):
        return None
    candidates = [
        ROOT / token,
        ROOT / "templates" / token,
        ROOT / "memory-bank" / token,
        ROOT / "docs" / token,
    ]
    if base is not None:
        candidates.insert(0, base / token)
        candidates.insert(1, base.parent / token)
    return any(candidate.exists() for candidate in candidates)


def kit_ref_problems_in_text(
    text: str, base: Optional[Path] = None, allow_bare: bool = True
) -> List[str]:
    problems: List[str] = []
    tokens = re.findall(r"`([^`\n]+)`", text)
    for token in tokens:
        subtokens = [token]
        if " " in token:
            subtokens = re.findall(
                r"(?:" + "|".join(KIT_REF_DIRS) + r")/[A-Za-z0-9_.\-/]+", token
            )
        if not allow_bare:
            subtokens = [
                sub
                for sub in subtokens
                if sub.startswith(tuple(d + "/" for d in KIT_REF_DIRS))
            ]
        for sub in subtokens:
            result = resolve_kit_ref(sub, base)
            if result is False:
                problems.append(sub)
    for token in re.findall(
        r"(?:" + "|".join(KIT_REF_DIRS) + r")/[A-Za-z0-9_.\-/]+", text
    ):
        cleaned = token.rstrip(".,;:)`")
        result = resolve_kit_ref(cleaned, base)
        if result is False:
            problems.append(cleaned)
    return sorted(set(problems))


def session_entries(text: str) -> List[Tuple[str, str]]:
    matches = list(re.finditer(r"(?m)^##\s+(.*)$", text))
    entries: List[Tuple[str, str]] = []
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        entries.append((match.group(1).strip(), text[match.end() : end]))
    return entries


def session_verified_field(segment: str) -> Optional[str]:
    lines = segment.splitlines()
    for index, line in enumerate(lines):
        match = re.match(r"^\s*\*\*Verified:\*\*\s*(.*)$", line)
        if not match:
            continue
        parts = [match.group(1)]
        cursor = index + 1
        while cursor < len(lines):
            candidate = lines[cursor]
            if not candidate.strip():
                break
            if re.match(r"^\s*\*\*[^*]+:\*\*", candidate):
                break
            parts.append(candidate.strip())
            cursor += 1
        return "\n".join(parts).strip()
    return None


def verified_has_command_and_result(value: Optional[str]) -> bool:
    if not value:
        return False
    if value.lower().startswith("none"):
        return False
    return bool(COMMAND_RUN_RE.search(value) and COMMAND_RESULT_RE.search(value))


def verification_table_problems(text: str) -> List[str]:
    problems: List[str] = []
    lines = text.splitlines()
    index = 0
    while index < len(lines):
        if not lines[index].strip().startswith("|"):
            index += 1
            continue
        table: List[str] = []
        while index < len(lines) and lines[index].strip().startswith("|"):
            table.append(lines[index].strip())
            index += 1
        if len(table) < 3:
            continue
        header = [cell.strip().lower() for cell in table[0].strip("|").split("|")]
        if "evidence" not in header or "status" not in header:
            continue
        evidence_idx = header.index("evidence")
        status_idx = header.index("status")
        for row in table[2:]:
            cells = [cell.strip() for cell in row.strip("|").split("|")]
            if not cells or all(set(cell) <= set("-: ") for cell in cells):
                continue
            label = cells[0][:40] if cells else "row"
            if len(cells) <= max(evidence_idx, status_idx):
                problems.append(f"malformed row: {label}")
                continue
            evidence = cells[evidence_idx]
            status = cells[status_idx]
            if (
                not evidence
                or evidence in {"-", "—", "–"}
                or PLACEHOLDER_EVIDENCE_RE.search(evidence)
            ):
                problems.append(f"missing/placeholder evidence: {label}")
            if (
                not status
                or BAD_STATUS_RE.search(status)
                or not GOOD_STATUS_RE.search(status)
            ):
                problems.append(f"pending/unchecked status: {label} ({status})")
    return problems


def stale_rating_segment_problems(text: str) -> List[str]:
    pattern = re.compile(
        r"\brating\b[^.;\n]{0,80}\b(?:is\s+)?(?:still\s+)?pending\b|"
        r"\b(?:fresh\s+plain-agent|plain-agent)\s+rating\b[^.;\n]{0,60}\bpending\b|"
        r"\bno new score\b",
        re.IGNORECASE,
    )
    hits: List[str] = []
    for line in text.splitlines():
        for segment in re.split(r"(?<=\.)\s+", line):
            if not pattern.search(segment):
                continue
            if re.search(
                r"\b(?:historical|historically|prior|previously)\b",
                segment,
                re.IGNORECASE,
            ):
                continue
            hits.append(segment.strip()[:100])
    return hits


def stale_kit_fixes_gate_problems(text: str) -> List[str]:
    problems: List[str] = []
    if re.search(r"Final\s+gates\s*\(current\s+working\s+tree\)", text, re.IGNORECASE):
        problems.append("stale Final gates (current working tree) heading")
    for match in re.finditer(r"\b350\s+passed\b|\b350/0\b|\b103/0\b", text):
        problems.append(match.group(0))
    return problems


def stale_worktree_claim_problems(text: str) -> List[str]:
    hits: List[str] = []
    pattern = re.compile(
        r"\b(?:untracked|uncommitted)\b|pending the next frozen commit|"
        r"not committed in this tree|working-tree fixes are uncommitted",
        re.IGNORECASE,
    )
    for line in text.splitlines():
        for segment in re.split(r"(?<=。)|(?<=\.)\s+", line):
            if pattern.search(segment):
                hits.append(segment.strip()[:140])
    return hits


def installer_guard_doc_problems(text: str) -> List[str]:
    required = (
        "filesystem roots",
        "configured",
        "actual OS home",
        "HOME",
        "USERPROFILE",
        "Path.home",
        "--dest",
        "--commands",
        "--payload",
        "refused before writing",
        "legitimate subdirectories under home are allowed",
        "`--home` resolving to a filesystem root",
    )
    return [token for token in required if token not in text]


def stale_provenance_problems(text: str) -> List[str]:
    hits: List[str] = []
    pattern = re.compile(
        r"\b16/17\s+(?:sources\s+)?(?:online[- ]?verified|verified online)\b"
        r"|\b1/17\s+(?:remains\s+|is\s+)?(?:credentialed|blocked|unverified)\b"
        r"|\bhook\b[^.;\n]{0,60}\b(?:pin\s+blocked|private source blocked|anonymously blocked|credentialed/unverified)\b"
        r"|\bprovenance\s+partial\s+independent\b",
        re.IGNORECASE,
    )
    for line in text.splitlines():
        for segment in re.split(r"(?<=。)|(?<=\.)\s+", line):
            if pattern.search(segment):
                hits.append(segment.strip()[:140])
    return hits


def stale_session_index_pointer_problems(text: str) -> List[str]:
    hits: List[str] = []
    for line in text.splitlines():
        if "Latest rater verdict" in line and not ("83.0/B" in line and "final-verdict-6" in line):
            hits.append(line.strip()[:160])
    return hits


def skill_following_2_overclaim_problems(text: str) -> List[str]:
    hits: List[str] = []
    pattern = re.compile(
        r"\b(?:proves?|proven|guarantees?|demonstrates?)\b[^.;\n]{0,100}"
        r"\b(?:general|task[- ]outcome|capability)\b[^.;\n]{0,60}\b(?:lift|improvement|gain)\b"
        r"|\b(?:positive|large|strong|general|task[- ]outcome|capability)\s+lift\b",
        re.IGNORECASE,
    )
    for line in text.splitlines():
        for segment in re.split(r"(?<=。)|(?<=\.)\s+", line):
            if not pattern.search(segment):
                continue
            if re.search(r"\b(?:no|not|without|never)\b[^.;\n]{0,40}\b(?:claim|general|task[- ]outcome|capability|lift)", segment, re.IGNORECASE):
                continue
            hits.append(segment.strip()[:140])
    return hits


def stale_harness_wording_problems(text: str) -> List[str]:
    problems: List[str] = []
    pattern = re.compile(
        r"(?:362/370|370\s+vs\s+362)[^\n]{0,120}"
        r"(?:skill-listing section|listing-section)"
        r"|(?:skill-listing section|listing-section)[^\n]{0,120}"
        r"(?:362/370|370\s+vs\s+362|362\s+rendered|370\s+rendered)",
        re.IGNORECASE,
    )
    for match in pattern.finditer(text):
        problems.append(match.group(0)[:160])
    return problems


def handover_zip_parked_problems(handover: str, zip_evidenced: bool) -> List[str]:
    if not zip_evidenced:
        return []
    parked_lines: List[str] = []
    in_parked = False
    for line in handover.splitlines():
        if re.match(r"^\s*(?:#+\s*)?(?:\*\*)?Parked\b", line, re.IGNORECASE):
            in_parked = True
            parked_lines.append(line)
            continue
        if in_parked:
            if re.match(r"^\s*#", line):
                in_parked = False
            else:
                parked_lines.append(line)
    parked_block = "\n".join(parked_lines)
    problems: List[str] = []
    if re.search(r"\bzip\b", parked_block, re.IGNORECASE):
        problems.append("HANDOVER parked block still lists the zip")
    if re.search(r"(?im)^\s*-\s*Rebuilt release zip\b", handover):
        problems.append("HANDOVER still lists the rebuilt release zip as parked")
    return problems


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


def docs_trim_metric_problems(text: str) -> List[str]:
    problems: List[str] = []
    row_re = re.compile(r"^\|\s*`([^`]+)`\s*\|\s*([\d,]+)\s*/\s*([\d,]+)")
    found = 0
    for line in text.splitlines():
        match = row_re.match(line.strip())
        if not match:
            continue
        found += 1
        rel, size_text, lines_text = match.groups()
        declared_size = int(size_text.replace(",", ""))
        declared_lines = int(lines_text.replace(",", ""))
        path = ROOT / rel
        if not path.is_file():
            problems.append(f"{rel}: missing")
            continue
        actual_size = path.stat().st_size
        actual_lines = len(path.read_text(encoding="utf-8", errors="replace").splitlines())
        if declared_size != actual_size or declared_lines != actual_lines:
            problems.append(
                f"{rel}: declared {declared_size}/{declared_lines}, actual {actual_size}/{actual_lines}"
            )
    if not found:
        problems.append("no metric rows found")
    return problems


def tech_context_problems(text: str) -> List[str]:
    low = text.lower()
    problems: List[str] = []
    for phrase in ("no task-level a/b", "all 17 skills avg 1.00"):
        if phrase in low:
            problems.append(f"stale claim: {phrase}")
    for token in (
        "results-live-2026-12-23.note.md",
        "203/204",
        "96/96",
        "0.0 pp",
        "skill-following",
        "caveat",
        "33",
        "not production",
    ):
        if token not in low:
            problems.append(f"missing: {token}")
    return problems


def readme_project_row_problems(text: str) -> List[str]:
    for line in text.splitlines():
        if not re.match(r"^\|\s*project\s*\|", line, re.IGNORECASE):
            continue
        problems: List[str] = []
        if ".agents/commands/" not in line:
            problems.append("missing .agents/commands/")
        if ".opencode/commands/" in line and not (
            "--payload" in line
            and re.search(r"no\s+`?\.opencode/commands/?`?", line, re.IGNORECASE)
        ):
            problems.append("conflates standalone project target with --payload .opencode/commands/")
        return problems
    return ["missing project target row"]


SKILL_FOLLOWING_OVERCLAIM_RE = re.compile(
    r"(?:skill-following|grill-me\s+A/B)[^\n]{0,180}"
    r"\b(?:proves|demonstrates|shows|yields?|achieves?)\b[^\n]{0,80}"
    r"\b(?:positive\s+)?(?:lift|improvement|gain)\b",
    re.IGNORECASE,
)


def skill_following_overclaim_problems(text: str) -> List[str]:
    hits: List[str] = []
    for line_no, line in enumerate(text.splitlines(), 1):
        for segment in re.split(r"(?<=。)|(?<=\.)\s+|</(?:p|li|td|h\d|div)>", line):
            if SKILL_FOLLOWING_OVERCLAIM_RE.search(segment) and not re.search(
                r"\b(?:null|no|not|zero|0\.0|0/3|none)\b", segment, re.IGNORECASE
            ):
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


def bundled_skills() -> List[str]:
    names: List[str] = []
    for child in sorted(ROOT.iterdir()):
        if (
            child.is_dir()
            and not child.name.startswith(".")
            and child.name != "optional"
            and (child / "SKILL.md").is_file()
        ):
            names.append(child.name)
    return names


def skill_count(directory: Path) -> int:
    if not directory.is_dir():
        return 0
    return sum(1 for path in directory.glob("*/SKILL.md") if path.is_file())


def md_count(directory: Path) -> int:
    if not directory.is_dir():
        return 0
    return sum(1 for path in directory.glob("*.md") if path.is_file())


def bash_visible_path(bash: str, path: Path) -> str:
    """Return a path string that the discovered bash can see on any platform."""
    if sys.platform != "win32":
        return str(path)
    drive = path.drive[:1].lower()
    rest = path.as_posix()[2:] if path.drive else path.as_posix()
    probe = run([bash, "-c", "uname -s"])
    kernel = probe.stdout.strip().lower()
    if "linux" in kernel:
        return f"/mnt/{drive}{rest}"
    if "mingw" in kernel or "msys" in kernel or "cygwin" in kernel:
        return path.as_posix()
    return path.as_posix()


def compiles(path: Path) -> Tuple[bool, str]:
    try:
        source = path.read_text(encoding="utf-8")
        compile(source, str(path), "exec")
        return True, ""
    except Exception as exc:
        return False, str(exc)


def imports_of(path: Path) -> List[str]:
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"))
    except (OSError, SyntaxError):
        return []
    modules: List[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                modules.append(alias.name.split(".")[0])
        elif isinstance(node, ast.ImportFrom):
            if node.level == 0 and node.module:
                modules.append(node.module.split(".")[0])
    return modules


def load_json(path: Path) -> Tuple[Optional[Any], Optional[str]]:
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        return None, str(exc)
    try:
        return json.loads(text), None
    except json.JSONDecodeError as exc:
        return None, str(exc)


# --------------------------------------------------------------------------
# installer
# --------------------------------------------------------------------------

GUARD_CODE = r'''
import importlib.util, pathlib, sys
install_path, root_s, home_s, outside_s = sys.argv[1:5]
spec = importlib.util.spec_from_file_location("install_guard_mod", install_path)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
root = pathlib.Path(root_s)
home = pathlib.Path(home_s)
outside = pathlib.Path(outside_s)
root.mkdir(parents=True, exist_ok=True)
for target in (outside, root, home):
    try:
        mod.safe_remove(target, root, home)
    except mod.InstallError:
        pass
    else:
        raise SystemExit("unsafe removal allowed: %s" % target)
if not (outside / "sentinel.txt").exists():
    raise SystemExit("outside sentinel disappeared")
child = root / "demo"
child.mkdir()
(child / "x.txt").write_text("x", encoding="utf-8")
mod.safe_remove(child, root, home)
if child.exists():
    raise SystemExit("safe child was not removed")
'''

REFUSE_CODE = r'''
import contextlib, importlib.util, io, pathlib, shutil, sys
install_path, root_s, configured_s, actual_s, mode = sys.argv[1:6]
spec = importlib.util.spec_from_file_location("install_refuse_mod", install_path)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

def attempted(*args, **kwargs):
    raise SystemExit("write attempted before destination refusal")

for name in (
    "install_target",
    "install_commands",
    "install_payload",
    "write_payload_bank",
    "copy_payload_file",
    "copy_payload_tree",
    "copy_command_file",
    "render_command_skill",
):
    setattr(mod, name, attempted)
pathlib.Path.mkdir = attempted
pathlib.Path.write_bytes = attempted
shutil.copy2 = attempted
shutil.copytree = attempted

root = pathlib.Path(root_s)
configured = pathlib.Path(configured_s)
actual = pathlib.Path(actual_s)
base_cases = (
    ("--dest", "filesystem root", ["--target", "project", "--dest", str(root)]),
    ("--commands", "filesystem root", ["--target", "omp", "--commands", str(root)]),
    ("--payload", "filesystem root", ["--target", "omp", "--payload", str(root)]),
    ("--dest", "home directory", ["--target", "project", "--dest", str(configured)]),
    ("--commands", "home directory", ["--target", "omp", "--commands", str(configured)]),
    ("--payload", "home directory", ["--target", "omp", "--payload", str(configured)]),
)
actual_cases = (
    ("--dest", "home directory", ["--target", "project", "--dest", str(actual)]),
    ("--commands", "home directory", ["--target", "omp", "--commands", str(actual)]),
    ("--payload", "home directory", ["--target", "omp", "--payload", str(actual), "--force"]),
)
tilde_cases = (
    ("--dest", "home directory", ["--target", "project", "--dest", "~"]),
    ("--commands", "home directory", ["--target", "omp", "--commands", "~"]),
    ("--payload", "home directory", ["--target", "omp", "--payload", "~", "--force"]),
)
home_cases = (
    ("home", "filesystem root", ["--target", "omp", "--dry-run", "--home", str(root)]),
    ("home", "filesystem root", ["--target", "omp", "--home", str(root)]),
    (
        "home",
        "filesystem root",
        ["--target", "project", "--dest", str(configured), "--home", str(root)],
    ),
)
modes = {
    "base": base_cases,
    "actual-dest": actual_cases[:1],
    "actual-commands": actual_cases[1:2],
    "actual-payload": actual_cases[2:],
    "tilde-dest": tilde_cases[:1],
    "tilde-commands": tilde_cases[1:2],
    "tilde-payload": tilde_cases[2:],
    "home-root": home_cases,
}
cases = modes.get(mode)
if cases is None:
    raise SystemExit("unknown mode: %s" % mode)
for option, expected, argv in cases:
    out = io.StringIO()
    err = io.StringIO()
    run_argv = list(argv)
    if mode != "home-root":
        run_argv += ["--home", str(configured)]
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        rc = mod.main(run_argv)
    stderr = err.getvalue()
    if rc == 0:
        raise SystemExit("%s %s: expected refusal, got exit 0" % (option, expected))
    if "refusing " + option not in stderr or expected not in stderr:
        raise SystemExit("%s %s: unclear error: %r" % (option, expected, stderr))
'''


def check_installer(c: Checker) -> None:
    install_py = ROOT / "install.py"
    install_sh = ROOT / "install.sh"
    install_ps1 = ROOT / "install.ps1"

    c.check(nonblank(install_py), "install.py exists and is non-blank")
    c.check(nonblank(install_sh), "install.sh exists and is non-blank")
    c.check(nonblank(install_ps1), "install.ps1 exists and is non-blank")

    bash = shutil.which("bash")
    if bash:
        result = run([bash, "-n", "install.sh"])
        c.check(result.returncode == 0, "install.sh passes bash -n", detail_of(result))
    else:
        c.bad("install.sh passes bash -n", "bash not available")

    ok, error = compiles(install_py)
    c.check(ok, "install.py compiles", error)

    result = run([sys.executable, install_py, "--help"])
    help_text = result.stdout + result.stderr
    flags = ("--target", "--dest", "--commands", "--payload", "--dry-run", "--force", "--home")
    c.check(
        result.returncode == 0 and all(flag in help_text for flag in flags),
        "install.py exposes required flags",
        detail_of(result),
    )

    sh_text = read_file(install_sh)
    helper_text = read_file(SCRIPTS / "find_python.sh")
    probe_text = sh_text + helper_text
    sh_ok = (
        "find_python.sh" in sh_text
        and "find_python" in sh_text
        and "install.py" in sh_text
        and "exec" in sh_text
        and all(
            token in probe_text.lower()
            for token in (
                "pylauncher_allow_install=0",
                "pip_no_input=1",
                "version_info",
                "windowsapps",
            )
        )
        and all(token in helper_text for token in ("python3", "python", "py", _UV))
    )
    c.check(
        sh_ok,
        "install.sh sources the shared runtime probe, skips Store aliases and delegates to install.py",
    )

    ps_text = read_file(install_ps1)
    ps_ok = all(
        token in ps_text
        for token in (
            "$PSScriptRoot",
            "install.py",
            "PYLAUNCHER_ALLOW_INSTALL",
            "version_info",
            "WindowsApps",
            "$args",
        )
    )
    c.check(
        ps_ok,
        "install.ps1 probes runtime by execution and delegates to install.py",
    )

    combined = read_file(install_py) + sh_text + ps_text
    c.check(
        not FORBIDDEN_INSTALL_RE.search(combined)
        and "subprocess" not in read_file(install_py),
        "installer is copy-only (no external installer or skill script execution)",
    )

    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td) / "dry home"
        result = run(
            [sys.executable, install_py, "--target", "omp", "--dry-run", "--home", tmp],
            cwd=Path(td),
        )
        lines = result.stdout.splitlines()
        listed = [line.strip() for line in lines if line.startswith("  ")]
        dry_ok = (
            result.returncode == 0
            and any(line.startswith("target: omp ->") for line in lines)
            and len(listed) == 17
            and set(listed) == set(SKILL_NAMES)
        )
        c.check(dry_ok, "install.py dry-run lists 17 skills", detail_of(result))
        c.check(not tmp.exists(), "install.py dry-run writes nothing")

    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        home = base / "home dir"
        project = base / "project dir"
        project.mkdir()
        result = run(
            [sys.executable, install_py, "--target", "all", "--home", home],
            cwd=project,
        )
        c.check(result.returncode == 0, "install.py --target all succeeds in a temp home", detail_of(result))
        output = result.stdout
        tokens = (
            "target: omp ->",
            "target: claude ->",
            "target: codex ->",
            "target: antigravity ->",
            "target: project ->",
            "installed grilling",
            "installed command pipeline.md",
        )
        c.check(
            all(token in output for token in tokens),
            "install.py preserves target:/installed output tokens",
        )
        c.check(
            skill_count(home / ".omp" / "agent" / "skills") == 17
            and md_count(home / ".omp" / "agent" / "commands") == 10,
            "omp target installs 17 skills and 10 commands",
        )
        c.check(
            skill_count(home / ".claude" / "skills") == 17
            and md_count(home / ".claude" / "commands") == 10,
            "claude target installs 17 skills and 10 commands",
        )
        c.check(
            skill_count(home / ".agents" / "skills") == 27,
            "codex target installs 17 skills plus 10 command wrappers",
        )
        c.check(
            skill_count(home / ".gemini" / "config" / "skills") == 27,
            "antigravity target installs 17 skills plus 10 command wrappers",
        )
        c.check(
            skill_count(project / ".agents" / "skills") == 27
            and md_count(project / ".agents" / "commands") == 10,
            "project target installs 17 skills, 10 wrappers and 10 raw commands",
        )
        c.check(
            not (project / ".opencode" / "commands").exists(),
            "standalone project target does not create .opencode/commands",
        )
        c.check(
            "--target all includes the project target" in result.stderr
            and str(project / ".agents") in result.stderr,
            "install.py --target all warns on stderr that project writes under cwd",
            detail_of(result),
        )

    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        work = base / "work dir"
        work.mkdir()
        result = run(
            [sys.executable, install_py, "--target", "project", "--home", base / "home"],
            cwd=work,
        )
        c.check(
            result.returncode == 0
            and "--target project writes under" in result.stderr
            and str(work / ".agents") in result.stderr
            and "wrappers" in result.stderr,
            "install.py --target project notes cwd destination and command wrappers on stderr",
            detail_of(result),
        )

    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        work = base / "work dir"
        work.mkdir()
        dest = work / ".agents" / "skills"
        extra = base / "extra commands"
        result = run(
            [
                sys.executable,
                install_py,
                "--target",
                "project",
                "--dest",
                dest,
                "--commands",
                extra,
            ],
            cwd=base,
        )
        c.check(
            result.returncode == 0
            and skill_count(dest) == 27
            and md_count(work / ".agents" / "commands") == 10,
            "installer handles paths with spaces for --dest and project commands",
            detail_of(result),
        )
        c.check(
            md_count(extra) == 10,
            "installer --commands copies 10 commands to a spaced directory",
            detail_of(result),
        )

    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        cmd_dir = base / "existing commands"
        cmd_dir.mkdir()
        sentinel = cmd_dir / "pipeline.md"
        sentinel.write_bytes(b"CUSTOM COMMAND\n")
        home = base / "home"
        result = run(
            [sys.executable, install_py, "--target", "omp", "--home", home, "--commands", cmd_dir]
        )
        preserved = (
            result.returncode == 0
            and sentinel.read_text(encoding="utf-8").strip() == "CUSTOM COMMAND"
            and "skip existing" in result.stdout
        )
        c.check(
            preserved,
            "install.py --commands preserves existing files without --force",
            detail_of(result),
        )
        result = run(
            [
                sys.executable,
                install_py,
                "--target",
                "omp",
                "--home",
                home,
                "--commands",
                cmd_dir,
                "--force",
            ]
        )
        source_cmd = read_file(ROOT / ".opencode" / "commands" / "pipeline.md")
        c.check(
            result.returncode == 0
            and sentinel.read_text(encoding="utf-8") == source_cmd,
            "install.py --commands --force replaces existing files",
            detail_of(result),
        )

    with tempfile.TemporaryDirectory() as td:
        home = Path(td) / "home dir"
        skill_file = home / ".omp" / "agent" / "skills" / "grilling" / "SKILL.md"
        skill_file.parent.mkdir(parents=True)
        skill_file.write_bytes(b"CUSTOM SENTINEL\n")
        command_file = home / ".omp" / "agent" / "commands" / "pipeline.md"
        command_file.parent.mkdir(parents=True)
        command_file.write_bytes(b"CUSTOM COMMAND\n")

        result = run(
            [sys.executable, install_py, "--target", "omp", "--home", home]
        )
        preserved = (
            result.returncode == 0
            and skill_file.read_text(encoding="utf-8").strip() == "CUSTOM SENTINEL"
            and command_file.read_text(encoding="utf-8").strip() == "CUSTOM COMMAND"
            and "skip existing" in result.stdout
        )
        c.check(
            preserved,
            "install.py preserves existing destinations without --force",
            detail_of(result),
        )

        result = run(
            [sys.executable, install_py, "--target", "omp", "--home", home, "--force"]
        )
        source_skill = read_file(ROOT / "grilling" / "SKILL.md")
        source_command = read_file(ROOT / ".opencode" / "commands" / "pipeline.md")
        replaced = (
            result.returncode == 0
            and skill_file.read_text(encoding="utf-8") == source_skill
            and command_file.read_text(encoding="utf-8") == source_command
            and "installed grilling" in result.stdout
        )
        c.check(
            replaced,
            "install.py --force replaces existing skill and command",
            detail_of(result),
        )

    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        home = base / "home"
        root = home / "skills"
        outside = base / "outside"
        root.mkdir(parents=True)
        outside.mkdir()
        (outside / "sentinel.txt").write_bytes(b"KEEP\n")
        result = run(
            [
                sys.executable,
                "-B",
                "-c",
                GUARD_CODE,
                install_py,
                root,
                home,
                outside,
            ]
        )
        c.check(
            result.returncode == 0,
            "install.py --force removal guard rejects outside/root/home targets",
            detail_of(result),
        )

    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        root = Path(Path.cwd().anchor)
        configured = base / "configured-home"
        configured.mkdir()
        actual = base / "actual-home"
        actual.mkdir()
        sentinel = actual / "README.md"
        sentinel.write_bytes(b"KEEP ACTUAL HOME\n")
        env = os.environ.copy()
        env["HOME"] = str(actual)
        env["USERPROFILE"] = str(actual)

        result = run(
            [
                sys.executable,
                "-B",
                "-c",
                REFUSE_CODE,
                install_py,
                root,
                configured,
                actual,
                "base",
            ],
            cwd=base,
            env=env,
        )
        c.check(
            result.returncode == 0
            and not list(configured.iterdir())
            and sorted(path.name for path in actual.iterdir()) == ["README.md"],
            "install.py refuses filesystem root and configured-home destinations for --dest/--commands/--payload before writing",
            detail_of(result),
        )

        for mode, option in (
            ("actual-dest", "--dest"),
            ("actual-commands", "--commands"),
            ("actual-payload", "--payload"),
        ):
            result = run(
                [
                    sys.executable,
                    "-B",
                    "-c",
                    REFUSE_CODE,
                    install_py,
                    root,
                    configured,
                    actual,
                    mode,
                ],
                cwd=base,
                env=env,
            )
            c.check(
                result.returncode == 0
                and sentinel.read_text(encoding="utf-8").strip() == "KEEP ACTUAL HOME"
                and sorted(path.name for path in actual.iterdir()) == ["README.md"],
                f"install.py refuses actual OS home {option} with custom --home before writing",
                detail_of(result),
            )

        for mode, option in (
            ("tilde-dest", "--dest"),
            ("tilde-commands", "--commands"),
            ("tilde-payload", "--payload"),
        ):
            result = run(
                [
                    sys.executable,
                    "-B",
                    "-c",
                    REFUSE_CODE,
                    install_py,
                    root,
                    configured,
                    actual,
                    mode,
                ],
                cwd=base,
                env=env,
            )
            c.check(
                result.returncode == 0
                and sentinel.read_text(encoding="utf-8").strip() == "KEEP ACTUAL HOME"
                and sorted(path.name for path in actual.iterdir()) == ["README.md"],
                f"install.py refuses literal ~ {option} with custom --home before writing",
                detail_of(result),
            )

    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        root = Path(Path.cwd().anchor)
        configured = base / "configured-home"
        configured.mkdir()
        actual = base / "actual-home"
        actual.mkdir()
        env = os.environ.copy()
        env["HOME"] = str(actual)
        env["USERPROFILE"] = str(actual)
        result = run(
            [
                sys.executable,
                "-B",
                "-c",
                REFUSE_CODE,
                install_py,
                root,
                configured,
                actual,
                "home-root",
            ],
            cwd=base,
            env=env,
        )
        c.check(
            result.returncode == 0
            and not list(configured.iterdir())
            and not list(actual.iterdir()),
            "install.py refuses filesystem-root --home before writing in dry-run and write modes",
            detail_of(result),
        )
        root_arg = root.as_posix()
        result = run(
            [
                sys.executable,
                install_py,
                "--home",
                root_arg,
                "--target",
                "omp",
                "--dry-run",
            ],
            cwd=base,
            env=env,
        )
        c.check(
            result.returncode != 0
            and "refusing home" in result.stderr
            and "filesystem root" in result.stderr
            and "target:" not in result.stdout
            and not list(configured.iterdir())
            and not list(actual.iterdir()),
            "install.py --home filesystem root fails closed on dry-run with clear error",
            detail_of(result),
        )

    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        home = base / "configured home"
        result = run(
            [sys.executable, install_py, "--target", "omp", "--home", home],
            cwd=base,
        )
        c.check(
            result.returncode == 0
            and skill_count(home / ".omp" / "agent" / "skills") == 17
            and md_count(home / ".omp" / "agent" / "commands") == 10,
            "install.py accepts valid temp --home with subdirectories",
            detail_of(result),
        )

    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        home = base / "home"
        home.mkdir()
        dest = base / "out" / "skills"
        commands = base / "commands"
        result = run(
            [
                sys.executable,
                install_py,
                "--target",
                "project",
                "--dest",
                dest,
                "--commands",
                commands,
                "--home",
                home,
            ],
            cwd=base,
        )
        c.check(
            result.returncode == 0
            and skill_count(dest) == 27
            and md_count(commands) == 10
            and not list(home.iterdir()),
            "install.py allows normal temp --dest and --commands destinations",
            detail_of(result),
        )

    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        actual = base / "actual-home"
        actual.mkdir()
        configured = base / "configured-home"
        configured.mkdir()
        env = os.environ.copy()
        env["HOME"] = str(actual)
        env["USERPROFILE"] = str(actual)
        dest = actual / ".agents" / "skills"
        commands = actual / "commands-subdir"
        result = run(
            [
                sys.executable,
                install_py,
                "--target",
                "project",
                "--dest",
                dest,
                "--commands",
                commands,
                "--home",
                configured,
            ],
            cwd=base,
            env=env,
        )
        c.check(
            result.returncode == 0 and skill_count(dest) == 27,
            "install.py allows --dest subdirectory under actual OS home",
            detail_of(result),
        )
        c.check(
            result.returncode == 0 and md_count(commands) == 10,
            "install.py allows --commands subdirectory under actual OS home",
            detail_of(result),
        )
        c.check(
            not list(configured.iterdir()),
            "install.py leaves unused configured home untouched for project subdirs",
            detail_of(result),
        )

    check_payload(c, install_py)


def check_payload(c: Checker, install_py: Path) -> None:
    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        payload = base / "payload dir"
        home = base / "home dir"
        result = run(
            [
                sys.executable,
                install_py,
                "--target",
                "omp",
                "--payload",
                payload,
                "--home",
                home,
            ],
            cwd=base,
        )
        c.check(result.returncode == 0, "install.py --payload succeeds in a spaced path", detail_of(result))

        core_files = [
            "README.md",
            "LICENSE",
            "NOTICE.md",
            "MANIFEST.md",
            "PIPELINE.md",
            "AGENTS.kit.md",
            "single-session.md",
            "multi-session.md",
        ]
        if (ROOT / "RULES.md").is_file():
            core_files.append("RULES.kit.md")
        c.check(
            all(nonblank(payload / name) for name in core_files),
            "payload includes core docs, pipeline, playbooks and kit bootstrap files",
        )
        c.check(
            nonblank(payload / "single-session.md")
            and nonblank(payload / "multi-session.md"),
            "payload includes single-session.md and multi-session.md playbooks",
        )

        template_files = [
            path.relative_to(ROOT / "templates").as_posix()
            for path in (ROOT / "templates").rglob("*")
            if path.is_file()
        ]
        command_src = sorted(path.name for path in (ROOT / ".opencode" / "commands").glob("*.md"))
        commands_out = sorted(path.name for path in (payload / ".opencode" / "commands").glob("*.md"))
        c.check(
            bool(template_files)
            and all((payload / "templates" / rel).is_file() for rel in template_files)
            and len(command_src) == 10
            and commands_out == command_src,
            "payload includes all templates and 10 commands",
        )
        agents_commands_out = sorted(
            path.name for path in (payload / ".agents" / "commands").glob("*.md")
        )
        c.check(
            agents_commands_out == command_src and len(agents_commands_out) == 10,
            "payload includes 10 commands in .opencode/commands and .agents/commands",
            f"agents_commands={agents_commands_out}",
        )

        required_scripts = (
            "verify_feature.py",
            "verify-feature.sh",
            "find_python.sh",
            "validate_memory_bank.py",
        )
        optional_scripts = ("eval_skills.py", "eval-skills.sh", "new_verification_skill.py")
        scripts_ok = all((payload / "scripts" / name).is_file() for name in required_scripts)
        for name in optional_scripts:
            if (ROOT / "scripts" / name).is_file() and not (payload / "scripts" / name).is_file():
                scripts_ok = False
        c.check(
            scripts_ok,
            "payload includes portable verification and optional kit scripts",
            "missing from payload scripts",
        )
        c.check(
            nonblank(payload / "scripts" / "find_python.sh"),
            "payload includes the shared scripts/find_python.sh helper",
        )
        wrapper_sources = ["verify-feature.sh", "eval-skills.sh"]
        if (ROOT / "evals" / "eval-behaviour.sh").is_file():
            wrapper_sources.append("eval-behaviour.sh")
        missing_wrappers = [
            name for name in wrapper_sources if not nonblank(payload / "scripts" / name)
        ]
        c.check(
            not missing_wrappers,
            "payload includes verify-feature.sh, eval-skills.sh and eval-behaviour.sh wrappers",
            ", ".join(missing_wrappers),
        )
        c.check(
            (payload / "scripts" / "eval_skills.py").is_file()
            and (payload / "scripts" / "eval-skills.sh").is_file(),
            "payload includes eval_skills.py and eval-skills.sh",
        )
        payload_readme = read_file(payload / "README.md")
        c.check(
            "verify-feature.sh" in payload_readme and "eval-skills.sh" in payload_readme,
            "payload README documents the wrapper scripts",
        )

        eval_files = [path.name for path in (ROOT / "evals").iterdir() if path.is_file()]
        c.check(
            bool(eval_files) and all((payload / "evals" / name).is_file() for name in eval_files),
            "payload includes eval cases and results files",
        )

        payload_skills = [
            path.parent.name for path in (payload / ".agents" / "skills").glob("*/SKILL.md")
        ]
        c.check(
            len(payload_skills) == 17 and set(payload_skills) == set(SKILL_NAMES),
            "payload includes 17 bundled skill folders",
            f"found {len(payload_skills)}",
        )

        validator = payload / "scripts" / "validate_memory_bank.py"
        if validator.is_file():
            result = run([sys.executable, validator, payload], cwd=payload)
            c.check(result.returncode == 0, "payload bank validates with portable validator", detail_of(result))
        else:
            c.bad("payload bank validates with portable validator", "validator missing")

        demo = payload / "memory-bank" / "plans" / "demo"
        demo.mkdir(parents=True)
        feature_data = {
            "items": [
                {
                    "id": "D1",
                    "description": "demo gate",
                    "check": [
                        "{python}",
                        "-c",
                        "import pathlib,sys; sys.exit(0 if pathlib.Path('PIPELINE.md').is_file() else 1)",
                    ],
                    "passes": True,
                }
            ]
        }
        (demo / "features.json").write_text(json.dumps(feature_data), encoding="utf-8")
        runner = payload / "scripts" / "verify_feature.py"
        if runner.is_file():
            result = run([sys.executable, runner, demo], cwd=payload)
            c.check(result.returncode == 0, "payload sample feature gate passes", detail_of(result))
        else:
            c.bad("payload sample feature gate passes", "verify_feature.py missing")

        eval_py = payload / "scripts" / "eval_skills.py"
        if eval_py.is_file():
            result = run([sys.executable, eval_py, "--static"], cwd=payload, timeout=180)
            c.check(result.returncode == 0, "payload eval_skills.py --static passes", detail_of(result))
        else:
            c.bad("payload eval_skills.py --static passes", "eval_skills.py missing from payload")

        bash = shutil.which("bash")
        if bash:
            wrapper_runner = payload / "scripts" / "verify-feature.sh"
            if wrapper_runner.is_file():
                result = run(
                    [bash, "scripts/verify-feature.sh", "memory-bank/plans/demo"],
                    cwd=payload,
                    timeout=120,
                )
                c.check(
                    result.returncode == 0,
                    "payload verify-feature.sh wrapper runs the sample gate in the consumer dir",
                    detail_of(result),
                )
            else:
                c.bad(
                    "payload verify-feature.sh wrapper runs the sample gate in the consumer dir",
                    "verify-feature.sh missing",
                )
            eval_wrapper = payload / "scripts" / "eval-skills.sh"
            if eval_wrapper.is_file():
                result = run(
                    [bash, "scripts/eval-skills.sh", "--static"],
                    cwd=payload,
                    timeout=180,
                )
                c.check(
                    result.returncode == 0,
                    "payload eval-skills.sh --static wrapper runs in the consumer dir",
                    detail_of(result),
                )
            else:
                c.bad(
                    "payload eval-skills.sh --static wrapper runs in the consumer dir",
                    "eval-skills.sh missing",
                )

    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        payload = base / "project payload"
        home = base / "home"
        payload.mkdir()
        result = run(
            [
                sys.executable,
                install_py,
                "--target",
                "project",
                "--payload",
                payload,
                "--home",
                home,
            ],
            cwd=payload,
        )
        payload_skill_dirs = sorted(
            path.parent.name
            for path in (payload / ".agents" / "skills").glob("*/SKILL.md")
        )
        source_commands = sorted(
            path.name for path in (ROOT / ".opencode" / "commands").glob("*.md")
        )
        opencode_commands = sorted(
            path.name for path in (payload / ".opencode" / "commands").glob("*.md")
        )
        agents_commands = sorted(
            path.name for path in (payload / ".agents" / "commands").glob("*.md")
        )
        c.check(
            result.returncode == 0
            and payload_skill_dirs == sorted(SKILL_NAMES),
            "install.py --target project --payload keeps .agents/skills to the 17 bundled skills",
            f"exit={result.returncode} skills={len(payload_skill_dirs)} {payload_skill_dirs}",
        )
        c.check(
            len(source_commands) == 10
            and opencode_commands == source_commands
            and agents_commands == source_commands,
            "project payload contains 10 commands in .opencode/commands and .agents/commands",
            f"opencode={opencode_commands} agents={agents_commands}",
        )
        payload_eval = payload / "scripts" / "eval_skills.py"
        payload_generator = payload / "scripts" / "new_verification_skill.py"
        if payload_eval.is_file() and payload_generator.is_file():
            result = run(
                [sys.executable, payload_eval, "--static"],
                cwd=payload,
                timeout=180,
            )
            c.check(
                result.returncode == 0
                and "48/48 checks passed, 0 failed" in result.stdout,
                "project payload eval_skills.py --static passes with 48/48",
                detail_of(result),
            )

            generated = run(
                [sys.executable, payload_generator, "ledgerly"],
                cwd=payload,
            )
            ledgerly_skill = (
                payload / ".agents" / "skills" / "verify-ledgerly" / "SKILL.md"
            )
            c.check(
                generated.returncode == 0
                and nonblank(ledgerly_skill)
                and skill_count(payload / ".agents" / "skills") == 18,
                "payload generator writes verify-ledgerly local skill",
                detail_of(generated),
            )
            result = run(
                [sys.executable, payload_eval, "--static"],
                cwd=payload,
                timeout=180,
            )
            c.check(
                result.returncode == 0
                and "48/48 checks passed, 0 failed" in result.stdout,
                "payload eval_skills.py --static excludes generated verify-ledgerly skill",
                detail_of(result),
            )

            generated_multi = run(
                [sys.executable, payload_generator, "My Multi App"],
                cwd=payload,
            )
            multi_skill = (
                payload
                / ".agents"
                / "skills"
                / "verify-my-multi-app"
                / "SKILL.md"
            )
            c.check(
                generated_multi.returncode == 0
                and nonblank(multi_skill)
                and skill_count(payload / ".agents" / "skills") == 19,
                "payload generator writes multi-hyphen verify-my-multi-app local skill",
                detail_of(generated_multi),
            )
            result = run(
                [sys.executable, payload_eval, "--static"],
                cwd=payload,
                timeout=180,
            )
            c.check(
                result.returncode == 0
                and "48/48 checks passed, 0 failed" in result.stdout,
                "payload eval_skills.py --static excludes multi-hyphen verify-* skills",
                detail_of(result),
            )
        else:
            c.bad(
                "project payload eval_skills.py --static passes with 48/48",
                "eval_skills.py or new_verification_skill.py missing from payload",
            )

    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        payload = base / "populated"
        home = base / "home"
        payload.mkdir()
        (payload / "README.md").write_bytes(b"CUSTOM README\n")
        (payload / "LICENSE").write_bytes(b"CUSTOM LICENSE\n")
        (payload / "PIPELINE.md").write_bytes(b"CUSTOM PIPELINE\n")
        (payload / "single-session.md").write_bytes(b"CUSTOM SINGLE\n")
        bank = payload / "memory-bank"
        bank.mkdir()
        (bank / "projectbrief.md").write_bytes(b"CUSTOM BRIEF\n")
        (bank / "plans").mkdir()
        (bank / "plans" / "notes.md").write_bytes(b"CUSTOM NOTE\n")
        result = run(
            [
                sys.executable,
                install_py,
                "--target",
                "omp",
                "--payload",
                payload,
                "--home",
                home,
            ],
            cwd=base,
        )
        preserved = (
            result.returncode == 0
            and (payload / "README.md").read_text(encoding="utf-8").strip() == "CUSTOM README"
            and (payload / "LICENSE").read_text(encoding="utf-8").strip() == "CUSTOM LICENSE"
            and (payload / "PIPELINE.md").read_text(encoding="utf-8").strip() == "CUSTOM PIPELINE"
            and (payload / "single-session.md").read_text(encoding="utf-8").strip() == "CUSTOM SINGLE"
            and (bank / "projectbrief.md").read_text(encoding="utf-8").strip() == "CUSTOM BRIEF"
            and (bank / "plans" / "notes.md").read_text(encoding="utf-8").strip() == "CUSTOM NOTE"
            and nonblank(payload / "MANIFEST.md")
            and nonblank(bank / "activeContext.md")
            and skill_count(payload / ".agents" / "skills") == 17
        )
        c.check(
            preserved,
            "payload preserves existing consumer files and bank entries without --force",
            detail_of(result),
        )

    with tempfile.TemporaryDirectory() as td:
        payload = Path(td) / "dry payload"
        result = run(
            [sys.executable, install_py, "--payload", payload, "--dry-run"]
        )
        c.check(
            result.returncode == 0
            and "payload ->" in result.stdout
            and not payload.exists(),
            "install.py --payload --dry-run does not write",
            detail_of(result),
        )


# --------------------------------------------------------------------------
# verification
# --------------------------------------------------------------------------

BANK_TEXTS = {
    "projectbrief.md": (
        "# Project Brief\n\n## Goal\nShip a portable verification path.\n\n"
        "## Constraints\n- Platform: cross-platform.\n"
    ),
    "activeContext.md": (
        "# Active Context\n\n## Agent Context\nA test fixture bank.\n\n"
        "## Current Task\nValidate the bank.\n\n## Pending\n- [ ] Nothing.\n\n"
        "## Recovery Instructions\nRead the bank files in order.\n"
    ),
    "SESSION.md": (
        "# Session Log\n\n## 2026-12-22 - Fixture\n"
        "**Objective:** Test validation.\n**Verified:** echo ok -> 0\n"
    ),
    "master-plan.md": "# Master Plan\n\n## Milestones\n1. [ ] Fixture milestone.\n",
    "README.md": "# Memory Bank\n\nFixture bank for validator tests.\n",
}


def make_bank(root: Path, variant: str = "valid") -> None:
    bank = root / "memory-bank"
    for dir_name in ("logs", "archive", "plans"):
        (bank / dir_name).mkdir(parents=True, exist_ok=True)
    texts = dict(BANK_TEXTS)
    if variant == "missing_file":
        texts.pop("projectbrief.md")
    if variant == "blank":
        texts["projectbrief.md"] = "   \n"
    if variant == "placeholder":
        texts["projectbrief.md"] = (
            "# Project Brief\n\n## Goal\n[What is the primary objective of this project?]\n\n"
            "## Constraints\n- Platform: [e.g., example]\n"
        )
    for name, content in texts.items():
        (bank / name).write_bytes(content.encode("utf-8"))
    if variant == "missing_dir":
        (bank / "archive").rmdir()
    if variant == "blank_plan":
        demo = bank / "plans" / "demo"
        demo.mkdir(parents=True)
        (demo / "discovery.md").write_bytes(b"  \n")
    elif variant == "plan_header":
        demo = bank / "plans" / "demo"
        demo.mkdir(parents=True)
        (demo / "plan.md").write_bytes(
            b"# Plan\n\n**Feature:** <name>\n**Date:** YYYY-MM-DD\n"
        )
    else:
        demo = bank / "plans" / "demo"
        demo.mkdir(parents=True)
        (demo / "plan.md").write_bytes(b"# Plan\n\nDeliver the fixture outcome.\n")


def write_feature_fixture(root: Path, name: str, payload: Any) -> Path:
    feature = root / name
    feature.mkdir(parents=True)
    path = feature / "features.json"
    if isinstance(payload, str):
        path.write_bytes(payload.encode("utf-8"))
    else:
        path.write_text(json.dumps(payload), encoding="utf-8")
    return feature


def fixture_child_env() -> Dict[str, str]:
    env = dict(os.environ)
    env["SKILLS_VERIFY_FIXTURE_CHILD"] = "1"
    return env


def copy_kit_tree(dest: Path) -> None:
    shutil.copytree(
        ROOT,
        dest,
        ignore=shutil.ignore_patterns(
            ".git", "memory-bank", "__pycache__", "*.pyc", ".agents", "*.zip"
        ),
    )


def make_eval_fixture(dest: Path, layout: str = "repo") -> None:
    dest.mkdir(parents=True, exist_ok=True)
    overrides_data, _ = load_json(ROOT / "overrides" / "descriptions.json")
    overrides = overrides_data if isinstance(overrides_data, dict) else {}
    if layout == "payload":
        skills_dir = dest / ".agents" / "skills"
    else:
        skills_dir = dest
        shutil.copytree(ROOT / "overrides", dest / "overrides")
    for name in SKILL_NAMES:
        skill_dir = skills_dir / name
        skill_dir.mkdir(parents=True, exist_ok=True)
        description = overrides.get(
            name, "Do not use for unknown work. 廣東話：測試"
        )
        scalar = json.dumps(description, ensure_ascii=False)
        (skill_dir / "SKILL.md").write_text(
            f"---\nname: {name}\ndescription: {scalar}\n---\n\nBody for {name}.\n",
            encoding="utf-8",
        )
    scripts_dir = dest / "scripts"
    scripts_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(SCRIPTS / "eval_skills.py", scripts_dir / "eval_skills.py")
    evals_dir = dest / "evals"
    evals_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(ROOT / "evals" / "cases.json", evals_dir / "cases.json")
    shutil.copy2(
        ROOT / "evals" / "outcome_cases.json", evals_dir / "outcome_cases.json"
    )
    commands_dir = dest / ".opencode" / "commands"
    commands_dir.mkdir(parents=True, exist_ok=True)
    for command in (ROOT / ".opencode" / "commands").glob("*.md"):
        shutil.copy2(command, commands_dir / command.name)


LIVE_STALE_CLAIM_RE = re.compile(
    r"(?:\blive\b[^.;\n]{0,40}?"
    r"(?:trigger\s+eval(?:uation)?|trigger\s+results?|eval(?:uation)?s?|"
    r"3-trial\s+(?:run|runner|eval))"
    r"|\bpaid\b[^.;\n]{0,40}?"
    r"(?:3-trial\s+(?:run|runner|eval)|live\s+(?:3-trial\s+)?(?:run|eval)|"
    r"trigger\s+eval|eval(?:uation)?s?)"
    r"|\blive\s+run\b|\bpaid\s+run\b|--live\b|\blive\s+trigger\s+results?\b)"
    r"[^.;\n]{0,100}?\b(?:parked|unrun|not performed|not run|needs approval|"
    r"requires approval|needs paid approval|requires paid approval)\b"
    r"|(?:\b(?:live|paid)\b[^.;\n]{0,40}?"
    r"(?:3-trial\s+(?:run|runner)|run|eval(?:uation)?s?))"
    r"[^.;\n]{0,40}?[;,:]\s*\b(?:parked|unrun|not performed|not run)\b"
    r"|\bstill parked\b[^.;\n]{0,60}?(?:live|paid)[^.;\n]{0,30}?"
    r"(?:\beval\b|\brun\b|3-trial)",
    re.IGNORECASE,
)


LIVE_RECORDED_RE = re.compile(
    r"\b(?:recorded|completed|executed|was run|exit 0|passed)\b", re.IGNORECASE
)
LIVE_HISTORICAL_RE = re.compile(
    r"2026-12-22|historical|earlier revision", re.IGNORECASE
)
# A live-eval subject plus a completion verb must not hide a current parked /
# not-performed claim about that same subject (e.g. "was recorded; it remains
# parked"). Singular "remains/is/was" without a pronoun avoids flagging
# unrelated plural subjects such as "task-level A/B ... remain parked".
MIXED_STALE_CLAIM_RE = re.compile(
    r"(?:\blive\b|\bpaid\b)[^.;\n]{0,40}?\b(?:eval(?:uation)?s?|run|3-trial)\b"
    r"[^.;\n]{0,80}?"
    r"(?:"
    r"(?:[;,]|\band\b|\bbut\b)\s+(?:still\s+|yet\s+)?"
    r"(?:remains|is|was|stays)\s+"
    r"(?:parked|unrun|not\s+(?:performed|run|executed))\b"
    r"|"
    r"(?:[;,]|\band\b|\bbut\b)\s+"
    r"(?:it|this|that|which|the\s+(?:eval(?:uation)?|run))\b\s+"
    r"(?:still\s+|yet\s+)?(?:remains?|is|was|were|stays?)\s+"
    r"(?:parked|unrun|not\s+(?:performed|run|executed))\b"
    r"|"
    r"(?:[;,]|\band\b|\bbut\b)\s+"
    r"(?:it|this|that|which|the\s+(?:eval(?:uation)?|run))\b\s+"
    r"(?:never\s+(?:happened|ran|executed|occurred)"
    r"|did\s+not\s+(?:happen|run|execute|occur)"
    r"|didn't\s+(?:happen|run|execute|occur))\b"
    r")",
    re.IGNORECASE,
)
# Contradictory live-eval completion claims must not hide behind a historical
# prefix or a narrower pronoun form ("recorded, but it was never run"; "completed,
# but not performed"). The completion verb and explicit negative must occur in the
# same sentence/segment and refer to the same live/paid eval/run.
LIVE_CONTRADICTION_RE = re.compile(
    r"(?:\blive\b|\bpaid\b)[^.;\n]{0,50}?\b(?:eval(?:uation)?s?|run|3-trial)\b"
    r"[^.;\n]{0,120}?\b(?:recorded|completed|executed|was\s+run|passed|exit\s*0)\b"
    r"[^.;\n]{0,100}?(?:[;,]|\band\b|\bbut\b|\byet\b|\bhowever\b|\balthough\b)"
    r"[^.;\n]{0,80}?"
    r"(?:(?:it|this|that|which|the\s+(?:eval(?:uation)?|run))\b\s+)?"
    r"(?:(?:was|were|is|are|has\s+been|had\s+been)\s+)?"
    r"(?:never\s+(?:happened|ran|run|executed|occurred|performed)"
    r"|did\s+not\s+(?:happen|run|execute|occur|perform)"
    r"|didn't\s+(?:happen|run|execute|occur|perform)"
    r"|not\s+(?:run|executed|performed))\b",
    re.IGNORECASE,
)


def live_claim_problems(text: str) -> List[str]:
    problems: List[str] = []
    for line_no, line in enumerate(text.splitlines(), 1):
        segments = re.split(r"(?<=。)|(?<=\.)\s+|(?<=[!?])\s+", line)
        for segment in segments:
            if not segment.strip():
                continue
            if LIVE_CONTRADICTION_RE.search(segment):
                problems.append(f"{line_no}: {segment.strip()[:140]}")
                continue
            if MIXED_STALE_CLAIM_RE.search(segment):
                problems.append(f"{line_no}: {segment.strip()[:140]}")
                continue
            if LIVE_HISTORICAL_RE.search(segment):
                continue
            if LIVE_RECORDED_RE.search(segment):
                continue
            if LIVE_STALE_CLAIM_RE.search(segment):
                problems.append(f"{line_no}: {segment.strip()[:140]}")
    return problems


CURRENT_HISTORICAL_RE = re.compile(
    r"\b(?:historical|history|previously|earlier|prior|previous|formerly|superseded)\b"
    r"|歷史|先前"
    r"|\b(?:at|in)\s+(?:this|that|the)\s+(?:snapshot|time)\b",
    re.IGNORECASE,
)
CURRENT_STALE_CLAIM_RE = re.compile(
    r"(?:task[- ]level(?:\s+outcome)?\s+A/B|\bA/B\b)[^.;\n]{0,220}"
    r"\b(?:parked|deferred|pending)\b"
    r"|(?:rebuild\s+of\s+(?:the\s+)?release\s+zip|release\s+zip\s+rebuild)"
    r"[^.;\n]{0,200}\b(?:parked|deferred|pending|remain\w*)\b"
    r"|(?<!new )external\s+(?:fresh(?:-context)?\s+)?(?:re-?)?rating"
    r"[^.;\n]{0,160}\b(?:parked|deferred|pending)\b"
    r"|Bash\s+3\.2(?:\.\d+)?[^\n]{0,220}"
    r"\b(?:parked|deferred|blocked|unavailable|not\s+run)\b"
    r"|(?:fresh(?:\s+plain-agent)?\s+(?:headline|rating)|current\s+(?:headline|recorded\s+rating))"
    r"[^.;\n]{0,100}\b(?:84(?:\.0)?|85(?:\.0|\.5)?|86(?:\.0|\.5)?|87(?:\.0|\.5)?|88(?:\.0|\.5)?)(?!\.\d)\b"
    r"|\bDocker(?:\s+(?:Linux|Desktop)(?:\s+(?:runtime|container|daemon))?)?\b"
    r"[^.;\n]{0,120}\b(?:parked|deferred|unavailable|blocked|unrun|not\s+run)\b",
    re.IGNORECASE,
)
EXPLICIT_STALE_CURRENT_RE = re.compile(
    r"(?:Current\s+(?:recorded\s+)?(?:external\s+)?(?:fresh-context\s+)?"
    r"(?:rating|verdict|headline|criteria)(?:\s+(?:is|remains))?\s*[：:]?\s*(?:\*\*)?"
    r"|本輪\s*current\s+external\s+fresh-context\s+verdict\s*為\s*)"
    r"(?:\*\*)?\s*(?<![\d.])(?:84(?:\.0)?|85(?:\.0|\.5)?|86(?:\.0|\.5)?|87(?:\.0|\.5)?|88(?:\.0|\.5)?)(?!\.\d)",
    re.IGNORECASE,
)
STALE_CURRENT_RATING_RE = re.compile(
    r"\bcurrent\b(?=[^.;\n]{0,260}\b(?:rating|headline|criteria|verdict)\b)"
    r"[^.;\n]{0,260}(?<![\d.])(?:84(?:\.0)?|85(?:\.0|\.5)?|86(?:\.0|\.5)?|87(?:\.0|\.5)?|88(?:\.0|\.5)?)(?!\.\d)"
    r"|本輪[^.;\n]{0,220}(?<![\d.])(?:84(?:\.0)?|85(?:\.0|\.5)?|86(?:\.0|\.5)?|87(?:\.0|\.5)?|88(?:\.0|\.5)?)(?!\.\d)"
    r"|External\s+(?:fresh-context\s+)?final\s+rating\s*[：:]\s*"
    r"(?<![\d.])(?:84(?:\.0)?|85(?:\.0|\.5)?|86(?:\.0|\.5)?|87(?:\.0|\.5)?|88(?:\.0|\.5)?)(?!\.\d)",
    re.IGNORECASE,
)
# Current score 83.0 is valid only at AB; old 87.5/Z, 86.0/W and earlier current claims remain stale.
STALE_CURRENT_87_RE = re.compile(
    r"(?:\bcurrent\b[^.;\n]{0,220}\b(?:rating|headline|criteria|verdict)\b"
    r"|本輪[^.;\n]{0,100}|External\s+(?:fresh-context\s+)?final\s+rating\s*[：:])"
    r"[^.;\n]{0,300}(?<![\d.])87(?:\.0|\.5)?(?!\.\d)[^.;\n]{0,140}\b(?:M|P|R|Z|45fe1bc|aa19cf3|cd6f05b|7e3bfa3)\b",
    re.IGNORECASE,
)
CURRENT_SELF_REFUTING_RE = re.compile(
    r"\bsummary[- ]only\b"
    r"|\b(?:round-3|remediation|stale\s+current-state\s+docs|current-state\s+docs)\b"
    r"[^\n]{0,120}\b(?:in\s+progress|ongoing|being\s+(?:fixed|corrected|completed|remediated))\b"
    r"|\b(?:in\s+progress|ongoing|being\s+(?:fixed|corrected|completed|remediated))\b"
    r"[^\n]{0,120}\b(?:round-3|remediation|stale\s+current-state\s+docs)\b"
    r"|\bround-3\b[^\n]{0,120}(?:修正|進行中|修正中)"
    r"|\b(?:pending|awaiting|after|before)\b[^\n]{0,120}"
    r"\b(?:fresh\s+final|new\s+final|final)\s+(?:kit\s+)?(?:re-?review|review)\b"
    r"|\b(?:fresh\s+final|new\s+final)\s+(?:kit\s+)?(?:re-?review|review)\b"
    r"|\b(?:pending|awaiting|after|before)\b[^\n]{0,120}\b(?:review\s+append|commit\s+I)\b"
    r"|\b(?:review\s+append|commit)\s+I\b|\bpending\s+I\b"
    r"|\b(?:after|before)\s+commit\s+H\b|\bcommit\s+H\s+re-?review\b"
    r"|\b(?:pending|awaiting|will\s+be\s+built|not\s+yet\s+built|not\s+built)\b"
    r"[^\n]{0,120}\b(?:final\s+)?(?:release\s+)?zip\b"
    r"|\b(?:final\s+)?(?:release\s+)?zip\b[^\n]{0,120}"
    r"\b(?:pending|awaiting|will\s+be\s+built|not\s+yet\s+built|not\s+built)\b"
    r"|\bsidecar\b[^\n]{0,60}\babsent\b"
    r"|\b(?:final\s+review\s+append|review\s+append)\b[^\n]{0,60}"
    r"\b(?:is\s+)?(?:pending|not\s+committed)\b",
    re.IGNORECASE,
)
CURRENT_ALLOWED_SCOPE_RE = re.compile(
    r"\b(?:multi-model|further|future|additional|beyond)\b",
    re.IGNORECASE,
)
# Present-tense or contrastive stale claims that must not hide behind a
# historical/future word elsewhere in the same segment (e.g. "historical ...
# but task-level A/B is still parked", "remains deferred for future sessions",
# "parked; multi-model follow-up planned").
CURRENT_PRESENT_STALE_RE = re.compile(
    r"(?:task[- ]level(?:\s+outcome)?\s+A/B|\bA/B\b|external\s+(?:fresh(?:-context)?\s+)?(?:re-?)?rating|release\s+(?:zip|archive))"
    r"[^.;\n]{0,160}\b(?:is|are|remains?|stays?)\s+(?:still|currently)\s+(?:parked|deferred)\b"
    r"|\b(?:remains?|is|are|stays?)\s+(?:still\s+)?deferred\b[^.;\n]{0,60}\b(?:for\s+)?future(?:\s+sessions?)?\b"
    r"|\b(?:parked|deferred)\b[^.\n]{0,80}\b(?:multi-model|follow-?up|future\s+sessions?)\b[^.\n]{0,40}\b(?:planned|promised|scheduled|coming)\b"
    r"|\bbut\b[^.;\n]{0,60}(?:task[- ]level(?:\s+outcome)?\s+A/B|\bA/B\b|external\s+(?:fresh(?:-context)?\s+)?(?:re-?)?rating|release\s+(?:zip|archive))"
    r"[^.;\n]{0,80}\b(?:is|are|remains?|stays?)\s+(?:still\s+|currently\s+)?(?:parked|deferred)\b",
    re.IGNORECASE,
)


def stale_current_claim_problems(text: str) -> List[str]:
    problems: List[str] = []
    for line_no, line in enumerate(text.splitlines(), 1):
        segments = re.split(r"(?<=。)|(?<=\.)\s+|</(?:p|li|td|h\d|div)>", line)
        for segment in segments:
            if not segment.strip():
                continue
            if LIVE_CONTRADICTION_RE.search(segment):
                problems.append(f"{line_no}: {segment.strip()[:140]}")
                continue
            if CURRENT_PRESENT_STALE_RE.search(segment):
                problems.append(f"{line_no}: {segment.strip()[:140]}")
                continue
            if EXPLICIT_STALE_CURRENT_RE.search(segment):
                problems.append(f"{line_no}: {segment.strip()[:140]}")
                continue
            if CURRENT_HISTORICAL_RE.search(segment):
                continue
            if STALE_CURRENT_RATING_RE.search(segment):
                problems.append(f"{line_no}: {segment.strip()[:140]}")
                continue
            if STALE_CURRENT_87_RE.search(segment):
                problems.append(f"{line_no}: {segment.strip()[:140]}")
                continue
            if CURRENT_SELF_REFUTING_RE.search(segment):
                problems.append(f"{line_no}: {segment.strip()[:140]}")
                continue
            if CURRENT_ALLOWED_SCOPE_RE.search(segment):
                continue
            if CURRENT_STALE_CLAIM_RE.search(segment):
                if re.search(r"Bash\s+3\.2", segment, re.IGNORECASE) and re.search(
                    r"\b(?:recorded|resolved|proof)\b", segment, re.IGNORECASE
                ):
                    continue
                problems.append(f"{line_no}: {segment.strip()[:140]}")
    return problems


CURRENT_COUNT_CLAIM_RE = re.compile(
    r"\bcurrent(?:ly)?\s+(?:verify(?:\.py)?|sensor|docs|bank|validator|installer|green)\b"
    r"[^.;\n]{0,60}\b\d{2,}\s*(?:passed|/\s*\d+)"
    r"|\bcurrently\s+green\b[^.;\n]{0,40}\b\d+\s+passed\b"
    r"|\bcurrent\s+verify\s+\d+\s*/\s*\d+\b",
    re.IGNORECASE,
)


def current_count_claim_problems(text: str) -> List[str]:
    hits: List[str] = []
    for line_no, line in enumerate(text.splitlines(), 1):
        for segment in re.split(r"(?<=。)|(?<=\.)\s+|</(?:p|li|td|h\d|div)>", line):
            if CURRENT_COUNT_CLAIM_RE.search(segment):
                hits.append(f"{line_no}: {segment.strip()[:140]}")
    return hits


def live_results_problems(text: str) -> List[str]:
    problems: List[str] = []
    if "- Date: 2026-12-23" not in text:
        problems.append("missing 2026-12-23 date")
    if "- Trials per case: 3" not in text:
        problems.append("missing 3 trials per case")
    if "- Cases: 68" not in text:
        problems.append("missing 68 cases")
    if "- Model:" not in text:
        problems.append("missing model")
    rows: List[str] = []
    in_table = False
    for line in text.splitlines():
        if line.strip() == "| Case | Skill | Expect | Split | Lang | Pass rate | Choices |":
            in_table = True
            continue
        if not in_table:
            continue
        if not line.startswith("|"):
            break
        if set(line.replace("|", "").strip()) <= set("-: "):
            continue
        rows.append(line)
    if len(rows) != 68:
        problems.append(f"expected 68 result rows, found {len(rows)}")
    for row in rows:
        cells = [cell.strip() for cell in row.strip("|").split("|")]
        if len(cells) < 7:
            problems.append(f"malformed result row: {row[:80]}")
            continue
        if cells[5] != "3/3":
            problems.append(f"case {cells[0]} pass rate {cells[5]} != 3/3")
        if "?" in cells[6]:
            problems.append(f"case {cells[0]} has ? choice")
    return problems


LIVE_RUNNER_TEST_SOURCE = r'''
import datetime as dt
import importlib.util
import sys
import types
from pathlib import Path

root = Path(sys.argv[1])
spec = importlib.util.spec_from_file_location(
    "eval_skills_live_test", root / "scripts" / "eval_skills.py"
)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
out = root / "evals" / f"results-live-{dt.date.today().isoformat()}.md"
failures = []


def reset():
    if out.exists():
        out.unlink()


def rc_simple(returncode, stdout):
    return types.SimpleNamespace(returncode=returncode, stdout=stdout, stderr="")


def set_runner(handler, which_path="fake-omp"):
    mod.shutil.which = lambda name: which_path if name == "omp" else None
    mod.subprocess.run = handler


def check(label, condition, detail=""):
    if not condition:
        failures.append(f"{label}: {detail}")


reset()
calls = {"n": 0}


def pass_run(cmd, **kwargs):
    calls["n"] += 1
    return rc_simple(0, "grilling" if calls["n"] <= 3 else "research")


set_runner(pass_run)
rc = mod.live_checks(root, "fake", 3, 2)
check("pass exit", rc == 0, f"rc={rc}")
text = out.read_text(encoding="utf-8") if out.exists() else ""
check("pass errors count", "Errors recorded: 0" in text, text[:200])
check("pass trials", "| 3/3 |" in text, text[:200])

reset()
calls["n"] = 0


def missing_neg_run(cmd, **kwargs):
    calls["n"] += 1
    return rc_simple(0, "grilling" if calls["n"] <= 3 else "???")


set_runner(missing_neg_run)
rc = mod.live_checks(root, "fake", 3, 2)
check("missing negative fails", rc == 1, f"rc={rc}")
text = out.read_text(encoding="utf-8") if out.exists() else ""
check("missing errors recorded", "Errors recorded: 3" in text, text[:300])
check("missing errored trials", "Errored trials: 3/6" in text, text[:300])
check("missing negative rate zero", "| 0/3 | ?, ?, ? |" in text, text[:400])

reset()


def nonzero_run(cmd, **kwargs):
    return rc_simple(1, "grilling")


set_runner(nonzero_run)
rc = mod.live_checks(root, "fake", 3, 1)
check("nonzero exit fails", rc == 1, f"rc={rc}")
text = out.read_text(encoding="utf-8") if out.exists() else ""
check("nonzero errors recorded", "Errors recorded: 3" in text, text[:300])

reset()


def wrong_run(cmd, **kwargs):
    return rc_simple(0, "research")


set_runner(wrong_run)
rc = mod.live_checks(root, "fake", 3, 1)
check("wrong positive fails", rc == 1, f"rc={rc}")

reset()
mod.shutil.which = lambda name: None
rc = mod.live_checks(root, "fake", 3, 1)
check("absent omp exit 3", rc == 3, f"rc={rc}")
check("absent writes no results", not out.exists(), "file was written")

if failures:
    print("FAILURES:")
    for failure in failures:
        print(failure)
    raise SystemExit(1)
print("fake-omp live runner mechanics OK")
'''


def fake_runtime_probe_problems(bash: str) -> List[str]:
    with tempfile.TemporaryDirectory() as td:
        base = Path(td)

        def write_probe(name: str, files: Dict[str, str]) -> Path:
            directory = base / name
            directory.mkdir()
            for rel, body in files.items():
                path = directory / rel
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(
                    "#!/usr/bin/env bash\n" + body + "\n",
                    encoding="utf-8",
                    newline="\n",
                )
                path.chmod(0o755)
            return directory

        old = write_probe(
            "old-python", {"python3": "exit 1", "python": "exit 0"}
        )
        store = write_probe(
            "store-python",
            {"WindowsApps/python3": "exit 0", "python": "exit 0"},
        )
        timeout = write_probe(
            "timeout-python",
            {"python3": "exec sleep 5", "python": "exit 0"},
        )
        uv = write_probe(
            "uv-fallback",
            {
                "python3": "exit 1",
                "python": "exit 1",
                "py": "exit 1",
                _UV: "exit 0",
            },
        )
        missing = write_probe(
            "missing-runtime",
            {
                "python3": "exit 1",
                "python": "exit 1",
                "py": "exit 1",
                _UV: "exit 1",
            },
        )

        def visible(path: Path) -> str:
            return bash_visible_path(bash, path)

        helper = visible(SCRIPTS / "find_python.sh")
        script = base / "probe.sh"
        script.write_text(
            "#!/usr/bin/env bash\n"
            f'. "{helper}"\n'
            "run_probe() {\n"
            '  local label="$1"\n'
            '  local path="$2"\n'
            '  local limit="$3"\n'
            '  export PATH="$path:/usr/bin:/bin"\n'
            '  export PYTHON_PROBE_TIMEOUT="$limit"\n'
            "  PYTHON_CMD=()\n"
            "  find_python\n"
            "  local rc=$?\n"
            '  echo "${label}_RC=$rc"\n'
            '  echo "${label}_VAL=${PYTHON_CMD[*]}"\n'
            "}\n"
            f'run_probe old "{visible(old)}" 5\n'
            f'run_probe store "{visible(store)}/WindowsApps:{visible(store)}" 5\n'
            f'run_probe timeout "{visible(timeout)}" 1\n'
            f'run_probe uv "{visible(uv)}" 5\n'
            f'run_probe none "{visible(missing)}" 5\n',
            encoding="utf-8",
            newline="\n",
        )
        result = run([bash, visible(script)], timeout=30)
        if result.returncode != 0:
            return [detail_of(result)]
        values: Dict[str, str] = {}
        for line in result.stdout.splitlines():
            if "=" in line:
                key, value = line.split("=", 1)
                values[key] = value
        expected = {
            "old_RC": "0",
            "old_VAL": "python",
            "store_RC": "0",
            "store_VAL": "python",
            "timeout_RC": "0",
            "timeout_VAL": "python",
            "uv_RC": "0",
            "uv_VAL": f"{_UV} run --no-project python",
            "none_RC": "1",
            "none_VAL": "",
        }
        problems = []
        for key, value in expected.items():
            if values.get(key) != value:
                problems.append(f"{key}={values.get(key)!r} expected {value!r}")
        return problems


def check_verification(c: Checker) -> None:
    scripts = [
        SCRIPTS / "verify.py",
        SCRIPTS / "verify_feature.py",
        SCRIPTS / "validate_memory_bank.py",
    ]
    c.check(nonblank(scripts[0]), "scripts/verify.py exists and is non-blank")
    c.check(nonblank(scripts[1]), "scripts/verify_feature.py exists and is non-blank")
    c.check(nonblank(scripts[2]), "scripts/validate_memory_bank.py exists and is non-blank")

    compile_ok = True
    compile_detail = ""
    for rel in PY_FILES:
        path = ROOT / rel
        ok, error = compiles(path)
        if not ok:
            compile_ok = False
            compile_detail = f"{rel}: {error}"
            break
    c.check(compile_ok, "installer and verification Python files compile", compile_detail)

    stdlib_ok = True
    stdlib_detail = ""
    network_ok = True
    network_detail = ""
    for rel in PY_FILES:
        path = ROOT / rel
        modules = imports_of(path)
        for module in modules:
            if module in NETWORK_MODULES:
                network_ok = False
                network_detail = f"{rel} imports {module}"
            if module not in STDLIB_NAMES and module not in NETWORK_MODULES:
                stdlib_ok = False
                stdlib_detail = f"{rel} imports non-stdlib {module}"
    c.check(stdlib_ok, "installer and verification scripts import only the standard library", stdlib_detail)
    c.check(network_ok, "verification path performs no network imports", network_detail)

    assumption_ok = True
    assumption_detail = ""
    for rel in PY_FILES:
        source = read_file(ROOT / rel)
        if UV_RE.search(source):
            assumption_ok = False
            assumption_detail = f"{rel} references an external runner command"
        if TEMP_RE.search(source):
            assumption_ok = False
            assumption_detail = f"{rel} uses a fixed temp path"
    c.check(
        assumption_ok,
        "verification path has no external runtime or fixed temp-path assumptions",
        assumption_detail,
    )

    validator = SCRIPTS / "validate_memory_bank.py"
    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        variants = (
            ("valid", True),
            ("missing_file", False),
            ("missing_dir", False),
            ("blank", False),
            ("placeholder", False),
            ("blank_plan", False),
            ("plan_header", False),
        )
        for variant, should_pass in variants:
            root = base / variant
            root.mkdir()
            make_bank(root, variant)
            result = run([sys.executable, validator, root])
            ok = (result.returncode == 0) if should_pass else (result.returncode != 0)
            if variant == "valid":
                name = "validator accepts a valid temp bank"
            elif variant == "missing_file":
                name = "validator rejects a missing required file"
            elif variant == "missing_dir":
                name = "validator rejects a missing required directory"
            elif variant == "blank":
                name = "validator rejects a blank required file"
            elif variant == "placeholder":
                name = "validator rejects template placeholders"
            elif variant == "plan_header":
                name = "validator rejects a plan template header"
            else:
                name = "validator rejects a blank plan artifact"
            c.check(ok, name, detail_of(result))

        fix_root = base / "fixable"
        fix_root.mkdir()
        result = run([sys.executable, validator, "--fix", fix_root])
        fixed_files = [
            fix_root / "memory-bank" / name
            for name in ("projectbrief.md", "activeContext.md", "SESSION.md", "master-plan.md", "README.md")
        ]
        rerun = run([sys.executable, validator, fix_root]) if result.returncode == 0 else None
        c.check(
            result.returncode == 0
            and all(path.is_file() and nonblank(path) for path in fixed_files)
            and rerun is not None
            and rerun.returncode == 0,
            "validator --fix creates a valid bank and rerun passes",
            detail_of(result),
        )

    result = run([sys.executable, validator, ROOT])
    c.check(result.returncode == 0, "validator accepts the repository memory bank", detail_of(result))

    runner = SCRIPTS / "verify_feature.py"
    with tempfile.TemporaryDirectory() as td:
        base = Path(td)

        passing = write_feature_fixture(
            base,
            "passing",
            {
                "items": [
                    {
                        "id": "T1",
                        "description": "python placeholder gate",
                        "check": ["{python}", "-c", "print('ok')"],
                        "passes": True,
                    }
                ]
            },
        )
        result = run([sys.executable, runner, passing])
        c.check(
            result.returncode == 0 and "PASS" in result.stdout,
            "verify_feature runs list checks with {python} replacement and prints PASS",
            detail_of(result),
        )

        pending = write_feature_fixture(
            base,
            "pending",
            {
                "items": [
                    {
                        "id": "T2",
                        "description": "pending gate",
                        "check": ["{python}", "-c", "print('ok')"],
                        "passes": False,
                    }
                ]
            },
        )
        result = run([sys.executable, runner, pending])
        c.check(
            result.returncode != 0
            and "FAIL" in result.stdout
            and "pending" in result.stdout.lower(),
            "verify_feature fails closed on pending passes=false and prints pending",
            detail_of(result),
        )

        missing = base / "missing"
        missing.mkdir()
        result = run([sys.executable, runner, missing])
        c.check(result.returncode != 0, "verify_feature fails closed on a missing features file", detail_of(result))

        blank = write_feature_fixture(base, "blank", "   \n")
        result = run([sys.executable, runner, blank])
        c.check(result.returncode != 0, "verify_feature fails closed on a blank features file", detail_of(result))

        malformed = write_feature_fixture(base, "malformed", "{not valid json")
        result = run([sys.executable, runner, malformed])
        c.check(result.returncode != 0, "verify_feature fails closed on malformed JSON", detail_of(result))

        missing_passes = write_feature_fixture(
            base,
            "missing_passes",
            {"items": [{"id": "T3", "description": "no passes", "check": ["{python}", "-c", "pass"]}]},
        )
        result = run([sys.executable, runner, missing_passes])
        c.check(result.returncode != 0, "verify_feature fails closed when passes is missing", detail_of(result))

        missing_check = write_feature_fixture(
            base,
            "missing_check",
            {"items": [{"id": "T4", "description": "no check", "passes": True}]},
        )
        result = run([sys.executable, runner, missing_check])
        c.check(result.returncode != 0, "verify_feature fails closed when check is missing", detail_of(result))

        blank_check = write_feature_fixture(
            base,
            "blank_check",
            {"items": [{"id": "T5", "description": "blank check", "check": ["  "], "passes": True}]},
        )
        result = run([sys.executable, runner, blank_check])
        c.check(result.returncode != 0, "verify_feature fails closed on a blank check", detail_of(result))

        legacy = write_feature_fixture(
            base,
            "legacy",
            {"items": [{"id": "T6", "description": "legacy string", "check": "echo ok", "passes": True}]},
        )
        result = run([sys.executable, runner, legacy])
        c.check(
            result.returncode == 0 and "PASS" in result.stdout,
            "verify_feature still accepts a legacy string check",
            detail_of(result),
        )

        nonzero = write_feature_fixture(
            base,
            "nonzero",
            {
                "items": [
                    {
                        "id": "T7",
                        "description": "nonzero gate",
                        "check": ["{python}", "-c", "import sys; sys.exit(3)"],
                        "passes": True,
                    }
                ]
            },
        )
        result = run([sys.executable, runner, nonzero])
        c.check(result.returncode != 0, "verify_feature fails when a check exits non-zero", detail_of(result))

    bash = shutil.which("bash")
    verify_sh = SCRIPTS / "verify.sh"
    verify_feature_sh = SCRIPTS / "verify-feature.sh"
    helper_sh = SCRIPTS / "find_python.sh"
    helper_text = read_file(helper_sh)
    c.check(nonblank(verify_sh) and "verify.py" in read_file(verify_sh), "scripts/verify.sh exists and delegates to verify.py")
    c.check(
        nonblank(verify_feature_sh) and "verify_feature.py" in read_file(verify_feature_sh),
        "scripts/verify-feature.sh exists and delegates to verify_feature.py",
    )

    c.check(nonblank(helper_sh), "scripts/find_python.sh exists and is non-blank")
    helper_tokens = (
        "find_python",
        "PYLAUNCHER_ALLOW_INSTALL=0",
        "PIP_NO_INPUT=1",
        "version_info",
        "windowsapps",
        "tr '[:upper:]' '[:lower:]'",
        "kill",
        "sleep",
        "wait",
        _UV + " run --no-project python",
    )
    order_tokens = (
        "_probe_python_candidate python3",
        "_probe_python_candidate python",
        "_probe_python_candidate py -3",
        "_probe_python_candidate " + _UV + " run --no-project python",
    )
    positions = [helper_text.find(token) for token in order_tokens]
    helper_ok = (
        all(token in helper_text for token in helper_tokens)
        and all(position >= 0 for position in positions)
        and positions == sorted(positions)
    )
    c.check(
        helper_ok,
        "shared Python probe executes version checks with Store skip, env guards, bounded timeout and uv fallback",
        f"missing={[token for token in helper_tokens if token not in helper_text]} positions={positions}",
    )

    install_sh_text = read_file(ROOT / "install.sh")
    verify_sh_text = read_file(verify_sh)
    verify_feature_sh_text = read_file(verify_feature_sh)
    sourcing_ok = (
        "find_python.sh" in install_sh_text
        and "find_python" in install_sh_text
        and "print_python_guidance" in install_sh_text
        and "find_python.sh" in verify_sh_text
        and "find_python" in verify_sh_text
        and 'dirname "$0"' in verify_sh_text
        and "print_python_guidance" in verify_sh_text
        and "find_python.sh" in verify_feature_sh_text
        and "find_python" in verify_feature_sh_text
        and 'dirname "$0"' in verify_feature_sh_text
        and "print_python_guidance" in verify_feature_sh_text
    )
    c.check(
        sourcing_ok,
        "install.sh and wrappers source the shared find_python.sh helper",
    )

    casemod_files = (
        "install.sh",
        "scripts/verify.sh",
        "scripts/verify-feature.sh",
        "scripts/find_python.sh",
    )
    casemod_bad = [
        rel for rel in casemod_files if BASH4_CASEMOD_RE.search(read_file(ROOT / rel))
    ]
    c.check(
        not casemod_bad,
        "Bash wrappers avoid Bash 4-only case-modification expansions",
        ", ".join(casemod_bad),
    )
    if bash:
        result = run([bash, "-n", "scripts/verify.sh"])
        c.check(result.returncode == 0, "scripts/verify.sh passes bash -n", detail_of(result))
        result = run([bash, "-n", "scripts/verify-feature.sh"])
        c.check(result.returncode == 0, "scripts/verify-feature.sh passes bash -n", detail_of(result))

        result = run([bash, "scripts/verify.sh", "--help"])
        c.check(
            result.returncode == 0 and "usage" in (result.stdout + result.stderr).lower(),
            "scripts/verify.sh delegates arguments and exit 0 for --help",
            detail_of(result),
        )
        result = run([bash, "scripts/verify.sh", "--check", "__invalid_category__"])
        c.check(
            result.returncode == 2,
            "scripts/verify.sh preserves non-zero exit code for invalid arguments",
            detail_of(result),
        )

        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            passing = write_feature_fixture(
                base,
                "passing",
                {
                    "items": [
                        {
                            "id": "W1",
                            "description": "wrapper pass",
                            "check": ["{python}", "-c", "print('ok')"],
                            "passes": True,
                        }
                    ]
                },
            )
            pending = write_feature_fixture(
                base,
                "pending",
                {
                    "items": [
                        {
                            "id": "W2",
                            "description": "wrapper pending",
                            "check": ["{python}", "-c", "print('ok')"],
                            "passes": False,
                        }
                    ]
                },
            )
            result = run([bash, "scripts/verify-feature.sh", bash_visible_path(bash, passing)])
            c.check(result.returncode == 0, "scripts/verify-feature.sh preserves exit 0 for a passing gate", detail_of(result))
            result = run([bash, "scripts/verify-feature.sh", bash_visible_path(bash, pending)])
            c.check(result.returncode != 0, "scripts/verify-feature.sh preserves non-zero exit for a pending gate", detail_of(result))
    else:
        c.bad("scripts/verify.sh passes bash -n", "bash not available")
        c.bad("scripts/verify-feature.sh passes bash -n", "bash not available")
        c.bad("scripts/verify.sh delegates arguments and exit 0 for --help", "bash not available")
        c.bad("scripts/verify.sh preserves non-zero exit code for invalid arguments", "bash not available")
        c.bad("scripts/verify-feature.sh preserves exit 0 for a passing gate", "bash not available")
        c.bad("scripts/verify-feature.sh preserves non-zero exit for a pending gate", "bash not available")

    features_path = CURRENT_FEATURE / "features.json"
    data, error = load_json(features_path)
    if not isinstance(data, dict) or not isinstance(data.get("items"), list):
        c.bad("current features.json has F1-F11 items", error or "invalid structure")
        c.bad("current features.json uses cross-platform list checks with {python}", "invalid structure")
    else:
        items = data["items"]
        ids = [item.get("id") for item in items if isinstance(item, dict)]
        c.check(
            tuple(ids) == CURRENT_IDS,
            "current features.json has F1-F11 items",
            f"ids={ids}",
        )
        schema_ok = True
        schema_detail = ""
        for item in items:
            if not isinstance(item, dict):
                schema_ok = False
                schema_detail = "item is not an object"
                break
            check = item.get("check")
            if (
                not isinstance(check, list)
                or not check
                or not all(isinstance(part, str) for part in check)
                or not any("{python}" in part for part in check)
            ):
                schema_ok = False
                schema_detail = f"{item.get('id')} check is not a {{python}} argument list"
                break
            if not isinstance(item.get("description"), str) or not item["description"].strip():
                schema_ok = False
                schema_detail = f"{item.get('id')} description is blank"
                break
        c.check(
            schema_ok,
            "current features.json uses cross-platform list checks with {python}",
            schema_detail,
        )

    evals_data, evals_error = load_json(ROOT / "evals" / "cases.json")
    evals_skills: Set[str] = set()
    if isinstance(evals_data, dict) and isinstance(
        evals_data.get("trigger_cases"), list
    ):
        evals_skills = {
            case.get("skill")
            for case in evals_data["trigger_cases"]
            if isinstance(case, dict) and isinstance(case.get("skill"), str)
        }
    c.check(
        evals_skills == set(SKILL_NAMES),
        "evals/cases.json trigger skill set matches the 17 bundled skills",
        evals_error or f"found={sorted(evals_skills)}",
    )

    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        baseline = base / "static-baseline"
        make_eval_fixture(baseline, "repo")
        result = run(
            [sys.executable, baseline / "scripts" / "eval_skills.py", "--static"],
            cwd=baseline,
            timeout=120,
        )
        c.check(
            result.returncode == 0
            and "66/66 checks passed, 0 failed" in result.stdout,
            "static eval fixture baseline passes 66/66",
            detail_of(result),
        )

        def mutate_static(name: str, mutate: Any) -> subprocess.CompletedProcess:
            case_dir = base / name
            shutil.copytree(baseline, case_dir)
            mutate(case_dir)
            return run(
                [sys.executable, case_dir / "scripts" / "eval_skills.py", "--static"],
                cwd=case_dir,
                timeout=120,
            )

        def set_description(skill_dir: Path, description: str) -> None:
            skill_path = skill_dir / "SKILL.md"
            scalar = json.dumps(description, ensure_ascii=False)
            skill_path.write_text(
                f"---\nname: {skill_dir.name}\ndescription: {scalar}\n---\n\nBody.\n",
                encoding="utf-8",
            )

        def drop_coverage(case_dir: Path) -> None:
            path = case_dir / "evals" / "cases.json"
            data = json.loads(path.read_text(encoding="utf-8"))
            data["trigger_cases"] = [
                case
                for case in data["trigger_cases"]
                if case.get("skill") != "grilling"
            ]
            path.write_text(json.dumps(data), encoding="utf-8")

        def over_budget(case_dir: Path) -> None:
            desc = (
                "grilling description " + ("x" * 850)
                + " Do not use for unknown tasks. 廣東話：測試"
            )
            set_description(case_dir / "grilling", desc)
            overrides_path = case_dir / "overrides" / "descriptions.json"
            overrides = json.loads(overrides_path.read_text(encoding="utf-8"))
            overrides["grilling"] = desc
            overrides_path.write_text(json.dumps(overrides), encoding="utf-8")

        def duplicate_id(case_dir: Path) -> None:
            path = case_dir / "evals" / "cases.json"
            data = json.loads(path.read_text(encoding="utf-8"))
            copy = dict(data["trigger_cases"][0])
            copy["prompt"] = str(copy.get("prompt", "")) + " duplicate prompt"
            data["trigger_cases"].append(copy)
            path.write_text(json.dumps(data), encoding="utf-8")

        def bad_split(case_dir: Path) -> None:
            path = case_dir / "evals" / "cases.json"
            data = json.loads(path.read_text(encoding="utf-8"))
            for case in data["trigger_cases"]:
                case["split"] = "train"
            path.write_text(json.dumps(data), encoding="utf-8")

        def parity_drift(case_dir: Path) -> None:
            overrides_path = case_dir / "overrides" / "descriptions.json"
            overrides = json.loads(overrides_path.read_text(encoding="utf-8"))
            desc = overrides["grilling"] + " extra"
            set_description(case_dir / "grilling", desc)

        mutations = (
            (
                "missing coverage",
                drop_coverage,
                "trigger coverage for grilling",
            ),
            (
                "over-budget description",
                over_budget,
                "total description chars",
            ),
            ("duplicate id", duplicate_id, "duplicate id"),
            ("bad split ratio", bad_split, "trigger split ratio"),
            (
                "parity drift",
                parity_drift,
                "differs from overrides/descriptions.json",
            ),
        )
        for label, mutate, expected_text in mutations:
            result = mutate_static(label.replace(" ", "-"), mutate)
            c.check(
                result.returncode != 0 and expected_text in result.stdout,
                f"static eval rejects mutated fixture: {label}",
                f"expected={expected_text!r} {detail_of(result)}",
            )

    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        (base / "scripts").mkdir()
        (base / "evals").mkdir()
        shutil.copy2(SCRIPTS / "eval_skills.py", base / "scripts" / "eval_skills.py")
        shutil.copy2(
            ROOT / "evals" / "outcome_cases.json",
            base / "evals" / "outcome_cases.json",
        )
        result = run(
            [sys.executable, base / "scripts" / "eval_skills.py", "--outcome"],
            cwd=base,
            timeout=60,
        )
        c.check(
            result.returncode == 2 and "PENDING" in result.stdout,
            "outcome eval exits 2 pending when dependencies are missing",
            detail_of(result),
        )

    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        make_eval_fixture(base, "repo")
        test_script = base / "test_live_runner.py"
        test_script.write_text(LIVE_RUNNER_TEST_SOURCE, encoding="utf-8")
        result = run(
            [sys.executable, str(test_script), str(base)],
            cwd=base,
            timeout=120,
        )
        c.check(
            result.returncode == 0,
            "fake-omp live runner handles choices, errors, thresholds and absent omp exit 3",
            (result.stdout + result.stderr)[-300:],
        )

    if bash:
        probe_problems = fake_runtime_probe_problems(bash)
        c.check(
            not probe_problems,
            "fake runtime probes reject old Python, Store alias and slow probe; use python/uv fallback",
            f"problems={probe_problems[:6]}",
        )
    else:
        c.bad(
            "fake runtime probes reject old Python, Store alias and slow probe; use python/uv fallback",
            "bash not available",
        )


# --------------------------------------------------------------------------
# ci
# --------------------------------------------------------------------------

def sync_workflow_safe(text: str) -> Tuple[bool, str]:
    pr = re.search(
        r"gh\s+pr\s+create|create-pull-request|peter-evans|pull\s+request",
        text,
        re.IGNORECASE,
    )
    direct = False
    pushes: List[str] = []
    for line in text.splitlines():
        stripped = line.strip()
        if not re.search(r"\bgit\s+push\b", stripped):
            continue
        pushes.append(stripped)
        if re.search(r"git\s+push\s*(?:--?[^\s]+\s*)*$", stripped):
            direct = True
        if re.search(r"git\s+push\s*(?:--?[^\s]+\s*)*(?:origin\s+)?(?:main|master)\b", stripped):
            direct = True
        if "--force" in stripped or " -f" in stripped:
            direct = True
    if not pr:
        return False, "no reviewed PR creation step"
    if direct:
        return False, "direct push to main or force push"
    return True, ""


def check_ci(c: Checker) -> None:
    workflows = ROOT / ".github" / "workflows"
    verify_wf = workflows / "verify.yml"
    sync_wf = workflows / "sync-skills.yml"

    c.check(nonblank(verify_wf), "CI verify.yml exists and is non-blank")
    vtext = read_file(verify_wf)

    c.check("ubuntu-latest" in vtext, "CI matrix includes ubuntu-latest")
    c.check("macos-latest" in vtext, "CI matrix includes macos-latest")
    c.check("windows-latest" in vtext, "CI matrix includes windows-latest")
    c.check("matrix" in vtext and "strategy" in vtext, "CI verify workflow declares a strategy matrix")

    workflow_files = sorted(workflows.glob("*.yml")) + sorted(workflows.glob("*.yaml"))
    all_text = "\n".join(read_file(path) for path in workflow_files)
    c.check(
        "actions/checkout@" in all_text and "3d3c42e5aac5ba805825da76410c181273ba90b1" in all_text,
        "workflows pin actions/checkout to the required full SHA",
    )
    c.check(
        "astral-sh/setup-uv@" in all_text and "36300bab3f61b84e19f32b6bd26b7897f3c7e951" in all_text,
        "workflows pin astral-sh/setup-uv to the required full SHA",
    )
    refs = re.findall(r"(?m)^\s*-?\s*uses:\s*([^\s#]+)", all_text)
    unpinned: List[str] = []
    for ref in refs:
        if ref.startswith("./") or ref.startswith("docker://"):
            continue
        if "@" not in ref:
            unpinned.append(ref)
            continue
        _, sha = ref.rsplit("@", 1)
        if not FULL_SHA_RE.match(sha):
            unpinned.append(ref)
    c.check(
        bool(refs) and not unpinned,
        "all workflow action references are pinned to full commit SHAs",
        ", ".join(unpinned[:3]),
    )

    c.check(
        bool(re.search(r"verify\.py|verify\.sh", vtext)),
        "verify workflow runs the single verification sensor",
    )
    c.check(
        bool(re.search(r"install\.(?:py|sh|ps1)", vtext)),
        "verify workflow runs an installer smoke check",
    )
    c.check(
        bool(re.search(r"parity|eol|crlf|autocrlf|line[- ]ending", vtext, re.IGNORECASE)),
        "verify workflow runs a normalized tree-parity or line-ending check",
    )
    c.check(
        "push" in vtext and "pull_request" in vtext,
        "verify workflow triggers on push and pull_request",
    )

    c.check(nonblank(sync_wf), "sync workflow exists and is non-blank")
    safe, reason = sync_workflow_safe(read_file(sync_wf))
    c.check(
        safe,
        "sync workflow opens a reviewed PR and never pushes directly to main",
        reason,
    )


# --------------------------------------------------------------------------
# supply-chain
# --------------------------------------------------------------------------

def check_supply_chain(c: Checker) -> None:
    sources_path = ROOT / "sources.json"
    sources, error = load_json(sources_path)
    c.check(
        isinstance(sources, dict) and bool(sources.get("sources")),
        "sources.json parses and lists sources",
        error or "",
    )
    source_list = sources.get("sources") if isinstance(sources, dict) and isinstance(sources.get("sources"), list) else []
    source_index: Dict[str, Dict[str, Any]] = {}
    refs_ok = bool(source_list)
    mapped: Set[str] = set()
    repos: Set[str] = set()
    for source in source_list:
        if not isinstance(source, dict):
            refs_ok = False
            continue
        repo = source.get("repo")
        ref = source.get("ref")
        skills = source.get("skills")
        if isinstance(repo, str):
            repos.add(repo)
        if not isinstance(repo, str) or not isinstance(ref, str) or not FULL_SHA_RE.match(ref):
            refs_ok = False
        if isinstance(repo, str) and isinstance(ref, str) and isinstance(skills, dict):
            source_index[repo] = source
            mapped.update(skills.keys())
    c.check(refs_ok, "sources.json pins every ref to a full 40-hex commit SHA")
    c.check(
        any(
            source.get("repo") == "mattpocock/skills"
            and source.get("ref") == "6634aff3416b6cd9cc6ac825ab68349096ff35eb"
            for source in source_list
            if isinstance(source, dict)
        ),
        "sources.json pins mattpocock/skills to the required commit",
    )
    c.check(
        mapped == set(SKILL_NAMES) and "obra/superpowers" not in repos,
        "sources.json covers exactly the 17 bundled skills and excludes superpowers",
        f"mapped={len(mapped)} repos={sorted(repos)}",
    )

    lock_path = ROOT / "sources.lock.json"
    lock_data, lock_error = load_json(lock_path)
    lock_valid = isinstance(lock_data, dict) and bool(lock_data)
    c.check(lock_valid, "sources.lock.json exists and parses", lock_error or "")

    lock_sources = (
        lock_data.get("sources")
        if isinstance(lock_data, dict) and isinstance(lock_data.get("sources"), list)
        else []
    )
    lock_by_repo: Dict[str, Dict[str, Any]] = {}
    for entry in lock_sources:
        if isinstance(entry, dict) and isinstance(entry.get("repo"), str):
            lock_by_repo[entry["repo"]] = entry
    locked_skill_names: Set[str] = set()
    for entry in lock_by_repo.values():
        skills_map = entry.get("skills")
        if isinstance(skills_map, dict):
            locked_skill_names.update(
                name for name in skills_map if isinstance(name, str)
            )
    c.check(
        locked_skill_names == set(SKILL_NAMES),
        "sources.lock.json skill names match the 17 bundled skills",
        f"found={sorted(locked_skill_names)}",
    )

    pending_present = (
        isinstance(lock_data, dict)
        and "pending_pins" in lock_data
        and isinstance(lock_data.get("pending_pins"), list)
    )
    c.check(pending_present, "sources.lock.json has a pending_pins list")
    pending_repos: Set[str] = set()
    pending_reasons_ok = pending_present
    if pending_present:
        for entry in lock_data.get("pending_pins", []):
            if not isinstance(entry, dict):
                pending_reasons_ok = False
                continue
            repo = entry.get("repo")
            reason = entry.get("reason")
            if isinstance(repo, str) and repo.strip():
                pending_repos.add(repo)
            else:
                pending_reasons_ok = False
            if not isinstance(reason, str) or not reason.strip():
                pending_reasons_ok = False
    c.check(
        pending_reasons_ok,
        "sources.lock.json pending_pins entries document repo and non-blank reason",
    )

    coverage_ok = bool(source_index) and set(source_index) <= set(lock_by_repo)
    coverage_detail: List[str] = []
    for repo, source in source_index.items():
        entry = lock_by_repo.get(repo)
        if not isinstance(entry, dict):
            coverage_ok = False
            coverage_detail.append(f"{repo}: missing lock entry")
            continue
        if entry.get("ref") != source.get("ref"):
            coverage_ok = False
            coverage_detail.append(f"{repo}: ref mismatch")
        locked_skills = entry.get("skills")
        if not isinstance(locked_skills, dict):
            coverage_ok = False
            coverage_detail.append(f"{repo}: missing skills map")
            continue
        for name in source.get("skills", {}):
            item = locked_skills.get(name)
            if not isinstance(item, dict):
                coverage_ok = False
                coverage_detail.append(f"{repo}:{name}: missing")
                continue
            body = item.get("body_sha256")
            if not (isinstance(body, str) and SHA256_RE.match(body)):
                coverage_ok = False
                coverage_detail.append(f"{repo}:{name}: bad body_sha256")
            tree = item.get("upstream_tree")
            if repo in pending_repos:
                if tree is not None and not (isinstance(tree, str) and FULL_SHA_RE.match(tree)):
                    coverage_ok = False
                    coverage_detail.append(f"{repo}:{name}: bad upstream_tree")
            elif not (isinstance(tree, str) and FULL_SHA_RE.match(tree)):
                coverage_ok = False
                coverage_detail.append(f"{repo}:{name}: missing upstream_tree")
    c.check(
        coverage_ok,
        "sources.lock.json records lock entries, tree hashes and body hashes for every source",
        "; ".join(coverage_detail[:3]),
    )

    sync_py = SCRIPTS / "sync-skills.py"
    c.check(nonblank(sync_py), "scripts/sync-skills.py exists and is non-blank")
    if sync_py.is_file():
        result = run([sys.executable, sync_py, "--check"], timeout=90)
        c.check(result.returncode == 0, "sync-skills.py --check passes", detail_of(result))
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            baseline = base / "sync-baseline"
            copy_kit_tree(baseline)
            result = run(
                [sys.executable, baseline / "scripts" / "sync-skills.py", "--check"],
                cwd=baseline,
                timeout=120,
            )
            c.check(
                result.returncode == 0,
                "sync check temp fixture baseline passes",
                detail_of(result),
            )

            tampered = base / "sync-lock-tamper"
            shutil.copytree(baseline, tampered)
            lock_path = tampered / "sources.lock.json"
            lock_data = json.loads(lock_path.read_text(encoding="utf-8"))
            first_skills = lock_data["sources"][0]["skills"]
            first_name = next(iter(first_skills))
            first_skills[first_name]["body_sha256"] = "0" * 64
            lock_path.write_text(json.dumps(lock_data), encoding="utf-8")
            result = run(
                [sys.executable, tampered / "scripts" / "sync-skills.py", "--check"],
                cwd=tampered,
                timeout=120,
            )
            c.check(
                result.returncode != 0
                and "does not match sources.lock.json" in (result.stdout + result.stderr),
                "sync-skills.py --check rejects tampered lock body hash",
                detail_of(result),
            )

            wrong_name = base / "sync-lock-name-tamper"
            shutil.copytree(baseline, wrong_name)
            lock_path = wrong_name / "sources.lock.json"
            lock_data = json.loads(lock_path.read_text(encoding="utf-8"))
            first_skills = lock_data["sources"][0]["skills"]
            first_name = next(iter(first_skills))
            first_skills["bogus-skill"] = first_skills.pop(first_name)
            lock_path.write_text(json.dumps(lock_data), encoding="utf-8")
            if not os.environ.get("SKILLS_VERIFY_FIXTURE_CHILD"):
                result = run(
                    [
                        sys.executable,
                        wrong_name / "scripts" / "verify.py",
                        "--check",
                        "supply-chain",
                    ],
                    cwd=wrong_name,
                    timeout=120,
                    env=fixture_child_env(),
                )
                c.check(
                    result.returncode != 0
                    and "sources.lock.json skill names match the 17 bundled skills"
                    in result.stdout,
                    "supply-chain check rejects wrong skill name in sources.lock.json",
                    detail_of(result),
                )

            override_tamper = base / "sync-override-tamper"
            shutil.copytree(baseline, override_tamper)
            overrides_path = override_tamper / "overrides" / "descriptions.json"
            overrides = json.loads(overrides_path.read_text(encoding="utf-8"))
            first_override = next(iter(overrides))
            overrides[first_override] = overrides[first_override] + " extra"
            overrides_path.write_text(json.dumps(overrides), encoding="utf-8")
            result = run(
                [sys.executable, override_tamper / "scripts" / "sync-skills.py", "--check"],
                cwd=override_tamper,
                timeout=120,
            )
            c.check(
                result.returncode != 0
                and "differs from overrides/descriptions.json" in (result.stdout + result.stderr),
                "sync-skills.py --check rejects mismatched description override",
                detail_of(result),
            )
    else:
        c.bad("sync-skills.py --check passes", "missing script")

    sync_text = read_file(sync_py)
    c.check(
        ("followlinks=False" in sync_text or "is_symlink" in sync_text)
        and "symlink" in sync_text.lower(),
        "sync-skills.py handles symlinks safely",
    )
    c.check(
        "overrides/descriptions.json" in sync_text
        and "apply_description_override" in sync_text,
        "sync-skills.py applies overrides/descriptions.json deterministically",
    )

    overrides, override_error = load_json(ROOT / "overrides" / "descriptions.json")
    override_keys: Set[str] = set()
    overrides_ok = isinstance(overrides, dict)
    if overrides_ok:
        for key, value in overrides.items():
            if isinstance(key, str) and key.startswith(("_", "$")):
                continue
            if not isinstance(key, str) or not isinstance(value, str) or not value.strip():
                overrides_ok = False
                continue
            override_keys.add(key)
    c.check(
        overrides_ok and override_keys == set(SKILL_NAMES),
        "overrides/descriptions.json covers all 17 bundled skills",
        override_error or f"keys={len(override_keys)}",
    )

    missing_license = [
        name
        for name in SKILL_NAMES
        if not nonblank(ROOT / name / "LICENSE")
    ]
    c.check(
        not missing_license,
        "per-skill LICENSE exists for all 17 bundled skills",
        ", ".join(missing_license[:4]),
    )
    missing_openai = [
        name
        for name in SKILL_NAMES
        if not nonblank(ROOT / name / "agents" / "openai.yaml")
    ]
    c.check(
        not missing_openai,
        "agents/openai.yaml exists for all 17 bundled skills",
        ", ".join(missing_openai[:4]),
    )

    changelog = read_file(ROOT / "CHANGELOG.md")
    c.check(
        bool(re.search(r"(?m)^#+\s*.*0\.3\.0", changelog)),
        "CHANGELOG.md records version 0.3.0",
    )

    plugin, plugin_error = load_json(ROOT / ".claude-plugin" / "plugin.json")
    c.check(
        isinstance(plugin, dict) and plugin.get("version") == "0.3.0",
        "Claude plugin manifest version is 0.3.0",
        plugin_error or f"version={plugin.get('version') if isinstance(plugin, dict) else None}",
    )

    sync_safe, sync_reason = sync_workflow_safe(read_file(ROOT / ".github" / "workflows" / "sync-skills.yml"))
    c.check(
        sync_safe,
        "sync workflow opens a reviewed PR and never pushes directly to main",
        sync_reason,
    )


# --------------------------------------------------------------------------
# bundle
# --------------------------------------------------------------------------

def description_budget() -> int:
    total = 0
    for name in SKILL_NAMES:
        path = ROOT / name / "SKILL.md"
        if not path.is_file():
            continue
        text = read_file(path)
        parts = text.split("---", 2)
        if len(parts) >= 3 and text.startswith("---"):
            frontmatter = parts[1]
        else:
            frontmatter = text[:1000]
        lines = frontmatter.splitlines()
        for index, line in enumerate(lines):
            if not line.startswith("description:"):
                continue
            raw = line[len("description:") :].strip()
            if raw.startswith('"'):
                try:
                    value = json.loads(raw)
                except json.JSONDecodeError:
                    value = raw
            elif raw.startswith("'") and raw.endswith("'") and len(raw) >= 2:
                value = raw[1:-1]
            elif raw in ("|", ">", "|-", ">-", "|+", ">+"):
                parts_block: List[str] = []
                for follow in lines[index + 1 :]:
                    if follow and not follow.startswith((" ", "\t")) and ":" in follow:
                        break
                    if follow.strip():
                        parts_block.append(follow.strip())
                value = " ".join(parts_block)
            else:
                value = raw
            total += len(value if isinstance(value, str) else raw)
            break
    return total


def manifest_skill_rows(text: str) -> int:
    count = 0
    for line in text.splitlines():
        if line.startswith("Old stage names"):
            break
        if line.startswith("| `"):
            count += 1
    return count


def manifest_skill_names(text: str) -> List[str]:
    names: List[str] = []
    for line in text.splitlines():
        if line.startswith("Old stage names"):
            break
        if not line.startswith("| `"):
            continue
        first_cell = line.strip().strip("|").split("|")[0]
        match = re.search(r"`([^`]+)`", first_cell)
        if match:
            names.append(match.group(1))
    return names


def check_bundle(c: Checker) -> None:
    names = bundled_skills()
    c.check(
        len(names) == 17 and set(names) == set(SKILL_NAMES),
        "bundled skill folders are exactly the 17 expected SKILL.md files",
        f"found {len(names)}: extra={sorted(set(names) - set(SKILL_NAMES))} missing={sorted(set(SKILL_NAMES) - set(names))}",
    )
    c.check(not (ROOT / "writing-plans").exists(), "no root writing-plans folder")
    c.check(
        nonblank(ROOT / "optional" / "writing-plans" / "SKILL.md"),
        "optional/writing-plans/SKILL.md exists",
    )

    for command in COMMAND_NAMES:
        path = ROOT / ".opencode" / "commands" / f"{command}.md"
        c.check(nonblank(path), f"/{command} command exists")

    manifest = read_file(ROOT / "MANIFEST.md")
    rows = manifest_skill_rows(manifest)
    manifest_names = manifest_skill_names(manifest)
    c.check(
        rows == 17 and rows == len(names),
        "MANIFEST.md lists 17 skill rows",
        f"rows={rows} bundled={len(names)}",
    )
    c.check(
        sorted(manifest_names) == sorted(SKILL_NAMES),
        "MANIFEST.md skill names match the 17 bundled skills",
        f"found={manifest_names}",
    )
    if not os.environ.get("SKILLS_VERIFY_FIXTURE_CHILD"):
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            baseline = base / "bundle-baseline"
            copy_kit_tree(baseline)
            result = run(
                [sys.executable, baseline / "scripts" / "verify.py", "--check", "bundle"],
                cwd=baseline,
                timeout=120,
                env=fixture_child_env(),
            )
            c.check(
                result.returncode == 0,
                "bundle check temp fixture baseline passes",
                detail_of(result),
            )
            mutated = base / "bundle-mutated"
            shutil.copytree(baseline, mutated)
            manifest_path = mutated / "MANIFEST.md"
            manifest_text = read_file(manifest_path).replace(
                "| `grilling`", "| `bogus-skill`", 1
            )
            manifest_path.write_text(manifest_text, encoding="utf-8")
            result = run(
                [sys.executable, mutated / "scripts" / "verify.py", "--check", "bundle"],
                cwd=mutated,
                timeout=120,
                env=fixture_child_env(),
            )
            c.check(
                result.returncode != 0
                and "MANIFEST.md skill names match the 17 bundled skills" in result.stdout,
                "bundle check rejects renamed MANIFEST skill in temp copy",
                detail_of(result),
            )
    c.check(
        bool(re.search(r"17\s+(?:bundled\s+)?skills", manifest)),
        "MANIFEST.md names the 17-skill count",
    )
    c.check(
        "optional/writing-plans" in manifest or "writing-plans" in manifest,
        "MANIFEST.md marks writing-plans as optional or not bundled",
    )
    c.check(
        "optional/writing-plans" in manifest,
        "MANIFEST.md points writing-plans to optional/",
    )

    install_py = ROOT / "install.py"
    with tempfile.TemporaryDirectory() as td:
        result = run(
            [sys.executable, install_py, "--target", "omp", "--dry-run", "--home", Path(td) / "home"]
        )
        listed = [
            line.strip() for line in result.stdout.splitlines() if line.startswith("  ")
        ]
        c.check(
            result.returncode == 0
            and len(listed) == 17
            and set(listed) == set(SKILL_NAMES)
            and "writing-plans" not in listed,
            "installer dry-run lists the 17 bundled skills only",
            detail_of(result),
        )

    budget = description_budget()
    c.check(
        budget <= 5000,
        f"skill description budget is {budget}/5000 chars",
    )

    pipeline = read_file(ROOT / "PIPELINE.md")
    c.check(
        bool(re.search(r"Recover.*Discover.*Define.*Plan.*Build.*Verify.*Learn", pipeline)),
        "PIPELINE.md uses the seven stage names",
    )
    readme = read_file(ROOT / "README.md")
    c.check(
        bool(re.search(r"17\s+skills", readme)),
        "README.md names the 17-skill count",
    )


# --------------------------------------------------------------------------
# context
# --------------------------------------------------------------------------

def check_context(c: Checker) -> None:
    rules = read_file(ROOT / "RULES.md")
    c.check(nonblank(ROOT / "RULES.md"), "RULES.md exists and is non-blank")
    c.check(
        bool(re.search(r"hard rule|non-negotiable|MUST|Never", rules, re.IGNORECASE)),
        "RULES.md defines always-on hard rules",
    )

    agents = read_file(ROOT / "AGENTS.md")
    c.check("RULES.md" in agents, "AGENTS.md points to RULES.md")
    c.check(
        "activeContext.md" in agents
        and "SESSION.md" in agents
        and ("/pipeline" in agents or "/verify" in agents),
        "AGENTS.md covers the fast path and commands",
    )
    c.check(
        bool(re.search(r"boundar|never|do not", agents, re.IGNORECASE))
        and bool(re.search(r"Verified|done", agents, re.IGNORECASE)),
        "AGENTS.md covers boundaries and done criteria",
    )
    c.check(
        all(term in agents.lower() for term in TARGET_TERMS),
        "AGENTS.md names all install targets",
        f"missing={[term for term in TARGET_TERMS if term not in agents.lower()]}",
    )

    template = read_file(ROOT / "templates" / "AGENTS.md")
    c.check(nonblank(ROOT / "templates" / "AGENTS.md"), "templates/AGENTS.md exists and is non-blank")
    c.check(
        "RULES" in template
        and "activeContext.md" in template
        and "SESSION.md" in template
        and "/pipeline" in template
        and "PIPELINE" in template
        and "commands" in template.lower(),
        "templates/AGENTS.md references RULES, PIPELINE, fast path and commands",
    )
    c.check(
        bool(re.search(r"boundar|never|do not|minimal rules", template, re.IGNORECASE))
        and bool(re.search(r"Verified|done|failed", template, re.IGNORECASE)),
        "templates/AGENTS.md covers boundaries and done criteria",
    )

    c.check(
        nonblank(ROOT / "single-session.md"),
        "root single-session.md playbook exists and is non-blank",
    )
    c.check(
        nonblank(ROOT / "multi-session.md"),
        "root multi-session.md playbook exists and is non-blank",
    )
    c.check(
        "single-session.md" in agents and "multi-session.md" in agents,
        "AGENTS.md references both playbooks",
    )
    pipeline = read_file(ROOT / "PIPELINE.md")
    c.check(
        "single-session.md" in pipeline and "multi-session.md" in pipeline,
        "PIPELINE.md references both playbooks",
    )
    c.check("/setup" in pipeline, "PIPELINE.md includes the /setup entry point")


# --------------------------------------------------------------------------
# mechanisms
# --------------------------------------------------------------------------

def check_mechanisms(c: Checker) -> None:
    template_path = ROOT / "templates" / "verify-app.md"
    template = read_file(template_path)
    c.check(nonblank(template_path), "templates/verify-app.md exists and is non-blank")
    for section in ("Launch", "Doctor", "Drive", "Evidence", "Cleanup"):
        c.check(
            bool(re.search(r"(?m)^#+\s*" + section + r"\b", template)),
            f"verify-app template has a {section} section",
        )
    c.check(
        bool(re.search(r"scripted", template, re.IGNORECASE))
        and bool(re.search(r"human|hardware", template, re.IGNORECASE)),
        "verify-app template separates scripted from human/hardware evidence",
    )

    generator = SCRIPTS / "new_verification_skill.py"
    c.check(nonblank(generator), "scripts/new_verification_skill.py exists and is non-blank")
    compile_ok, compile_error = compiles(generator)
    c.check(compile_ok, "scripts/new_verification_skill.py compiles", compile_error)

    if generator.is_file():
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            result = run([sys.executable, generator], cwd=base)
            c.check(
                result.returncode != 0,
                "verification generator fails when the app name is missing",
                detail_of(result),
            )

            result = run([sys.executable, generator, "demo-app"], cwd=base)
            output = base / ".agents" / "skills" / "verify-demo-app" / "SKILL.md"
            generated = read_file(output) if output.is_file() else ""
            sections_ok = all(
                bool(re.search(r"(?m)^#+\s*" + section + r"\b", generated))
                for section in ("Launch", "Doctor", "Drive", "Evidence", "Cleanup")
            )
            c.check(
                result.returncode == 0 and output.is_file() and sections_ok,
                "verification generator writes verify-<app>/SKILL.md with Launch/Doctor/Drive/Evidence/Cleanup",
                detail_of(result),
            )
            c.check(
                bool(re.search(r"scripted", generated, re.IGNORECASE))
                and bool(re.search(r"human|hardware", generated, re.IGNORECASE)),
                "generated verification skill separates scripted and human/hardware evidence",
            )

            output.write_bytes(b"CUSTOM SENTINEL\n")
            result = run([sys.executable, generator, "demo-app"], cwd=base)
            c.check(
                result.returncode != 0
                and output.read_text(encoding="utf-8").strip() == "CUSTOM SENTINEL",
                "verification generator refuses to overwrite an existing skill without --force",
                detail_of(result),
            )
            result = run([sys.executable, generator, "demo-app", "--force"], cwd=base)
            replaced = read_file(output)
            c.check(
                result.returncode == 0
                and "Launch" in replaced
                and "CUSTOM SENTINEL" not in replaced,
                "verification generator --force overwrites an existing skill",
                detail_of(result),
            )
    else:
        for name in (
            "verification generator fails when the app name is missing",
            "verification generator writes verify-<app>/SKILL.md with Launch/Doctor/Drive/Evidence/Cleanup",
            "generated verification skill separates scripted and human/hardware evidence",
            "verification generator refuses to overwrite an existing skill without --force",
            "verification generator --force overwrites an existing skill",
        ):
            c.bad(name, "scripts/new_verification_skill.py missing")

    pipeline = read_file(ROOT / "PIPELINE.md")
    c.check(
        bool(re.search(r"playbook.{0,40}todo|todo.{0,40}playbook", pipeline, re.IGNORECASE | re.DOTALL)),
        "PIPELINE.md documents playbook-to-todo",
    )
    c.check(
        "Skipped in" in pipeline and "<harness>" in pipeline,
        "PIPELINE.md records skipped steps as Skipped in <harness>: <step>. <reason>.",
    )
    c.check(
        bool(re.search(r"fresh[- ]context", pipeline, re.IGNORECASE))
        and bool(re.search(r"exact commit", pipeline, re.IGNORECASE)),
        "PIPELINE.md requires a fresh-context reviewer against the exact commit",
    )
    c.check(
        bool(LADDER_RE.search(pipeline)),
        "PIPELINE.md documents the Learn ladder architecture -> types -> lint -> test -> docs",
    )
    c.check(
        all(token in pipeline for token in ("Decision", "Rejected", "Why")),
        "PIPELINE.md documents Decision / Rejected / Why",
    )
    c.check(
        bool(re.search(r"prune|stale", pipeline, re.IGNORECASE)),
        "PIPELINE.md documents prune and staleness rules",
    )
    c.check(
        bool(re.search(r"fail.*old (?:bug|code)|old bug", pipeline, re.IGNORECASE)),
        "PIPELINE.md requires a new check to fail on the old bug",
    )

    command_files = sorted((ROOT / ".opencode" / "commands").glob("*.md"))
    commands_text = "\n".join(read_file(path) for path in command_files)
    c.check(
        "Skipped in" in commands_text
        and bool(re.search(r"playbook", commands_text, re.IGNORECASE)),
        "commands document playbook-to-todo and Skipped in",
    )
    c.check(
        bool(re.search(r"fresh[- ]context", commands_text, re.IGNORECASE))
        and bool(re.search(r"exact commit|commit SHA", commands_text, re.IGNORECASE)),
        "commands require a fresh-context reviewer against the exact commit",
    )
    c.check(
        bool(LADDER_RE.search(commands_text)),
        "commands document the Learn correction ladder",
    )
    c.check(
        all(token in commands_text for token in ("Decision", "Rejected", "Why")),
        "commands document Decision / Rejected / Why",
    )

    command_paths = sorted((ROOT / ".opencode" / "commands").glob("*.md"))
    c.check(
        [path.stem for path in command_paths] == sorted(COMMAND_NAMES),
        "all 10 command files exist in .opencode/commands",
        f"found={[path.stem for path in command_paths]}",
    )

    command_ref_problems: List[str] = []
    command_frontmatter_problems: List[str] = []
    for command_path in command_paths:
        command_text = read_file(command_path)
        frontmatter, body = split_frontmatter(command_text)
        if (
            frontmatter is None
            or not re.search(r"(?m)^description:\s*\S", frontmatter)
            or not body.strip()
        ):
            command_frontmatter_problems.append(command_path.name)
        for problem in kit_ref_problems_in_text(body):
            command_ref_problems.append(f"{command_path.name}: {problem}")
    c.check(
        not command_frontmatter_problems,
        "all 10 commands have frontmatter description and non-empty body",
        f"bad={command_frontmatter_problems}",
    )
    c.check(
        not command_ref_problems,
        "all command template/script/skill references resolve",
        f"missing={command_ref_problems}",
    )

    skill_ref_problems: List[str] = []
    skill_link_problems: List[str] = []
    for skill_name in SKILL_NAMES:
        skill_path = ROOT / skill_name / "SKILL.md"
        skill_text = read_file(skill_path)
        frontmatter, body = split_frontmatter(skill_text)
        if frontmatter is None or not body.strip():
            skill_ref_problems.append(f"{skill_name}: missing frontmatter/body")
        for token in re.findall(r"`([^`\n]+)`", body):
            if token in SKILL_NAMES or (
                token.startswith("/") and token.lstrip("/") in SKILL_NAMES
            ):
                if resolve_kit_ref(token) is False:
                    skill_ref_problems.append(f"{skill_name}: {token}")
        for problem in kit_ref_problems_in_text(
            body, skill_path.parent, allow_bare=False
        ):
            skill_ref_problems.append(f"{skill_name}: {problem}")
        link_text = strip_code_blocks(body)
        for match in MARKDOWN_LINK_RE.finditer(link_text):
            raw = match.group(1).strip()
            if raw.startswith(("http://", "https://", "mailto:", "#", "data:")):
                continue
            if raw.startswith("/"):
                continue
            target = raw.split("#", 1)[0].split("?", 1)[0].strip("<>")
            if target and not (skill_path.parent / target).exists():
                skill_link_problems.append(f"{skill_name}: {raw}")
    c.check(
        not skill_ref_problems,
        "all 17 SKILL.md kit template/script/skill references resolve",
        f"missing={skill_ref_problems[:10]}",
    )
    c.check(
        not skill_link_problems,
        "all relative Markdown links in 17 SKILL.md files resolve",
        f"missing={skill_link_problems[:10]}",
    )

    renderer = SCRIPTS / "render-command-skill.py"
    c.check(nonblank(renderer), "scripts/render-command-skill.py exists and is non-blank")
    if renderer.is_file() and command_paths:
        with tempfile.TemporaryDirectory() as td:
            render_dir = Path(td) / "rendered skills"
            for command_path in command_paths:
                result = run(
                    [sys.executable, renderer, str(command_path), str(render_dir)],
                    cwd=Path(td),
                )
                rendered_path = render_dir / command_path.stem / "SKILL.md"
                rendered = read_file(rendered_path)
                rendered_fm, rendered_body = split_frontmatter(rendered)
                source_fm, source_body = split_frontmatter(read_file(command_path))
                name_ok = bool(
                    rendered_fm
                    and re.search(
                        r"(?m)^name:\s*" + re.escape(command_path.stem) + r"\s*$",
                        rendered_fm,
                    )
                )
                description_ok = bool(
                    rendered_fm and re.search(r"(?m)^description:\s*\S", rendered_fm)
                )
                c.check(
                    result.returncode == 0
                    and rendered_path.is_file()
                    and name_ok
                    and description_ok
                    and bool(rendered_body.strip())
                    and rendered_body.strip() == source_body.strip(),
                    f"render-command-skill.py renders {command_path.stem} with valid frontmatter and body",
                    detail_of(result),
                )


# --------------------------------------------------------------------------
# docs
# --------------------------------------------------------------------------

def check_docs(c: Checker) -> None:
    for name in TEMPLATE_NAMES:
        c.check(
            nonblank(ROOT / "templates" / name),
            f"template {name} exists and is non-blank",
        )

    for name in ADR_NAMES:
        c.check(
            nonblank(ROOT / "docs" / "adr" / name),
            f"ADR {name[:4]} exists and is non-blank",
        )

    research_dir = RESEARCH_FEATURE / "research"
    for name in RESEARCH_NAMES:
        c.check(
            nonblank(research_dir / name),
            f"new research note {name} exists and is non-blank",
        )

    urls: Set[str] = set()
    if research_dir.is_dir():
        for path in sorted(research_dir.glob("*.md")):
            for url in re.findall(r"https?://[^\s)|>]+", read_file(path)):
                urls.add(url.rstrip(".,;:").rstrip(")"))
    c.check(
        len(urls) >= 20,
        f"new research cites at least 20 unique URLs (found {len(urls)})",
    )

    for rel in OLD_REQUIRED:
        c.check(
            nonblank(OLD_FEATURE / rel),
            f"historical plan artifact {rel} exists and is non-blank",
        )
    for rel in ("evals/results-2026-11-30.md", "evals/results-live-2026-11-30.md"):
        c.check(nonblank(ROOT / rel), f"historical eval artifact {rel} exists and is non-blank")
    c.check(
        nonblank(ROOT / "pages" / "skills-pipeline.html"),
        "pages/skills-pipeline.html exists and is non-blank",
    )

    for rel in DOC_DATE_FILES:
        c.check(
            EXPECTED_DATE in read_file(ROOT / rel),
            f"documentation date {EXPECTED_DATE} recorded in {rel}",
        )

    readme = read_file(ROOT / "README.md")
    c.check(
        all(term in readme.lower() for term in TARGET_TERMS),
        "README.md documents all install targets",
        f"missing={[term for term in TARGET_TERMS if term not in readme.lower()]}",
    )
    c.check("RULES.md" in readme, "README.md names RULES.md")
    c.check("/setup" in readme, "README.md documents /setup")
    c.check(
        bool(re.search(r"copy[- ]only", readme, re.IGNORECASE))
        and bool(re.search(r"npx|skills\.sh|never run", readme, re.IGNORECASE)),
        "README.md carries the copy-only supply-chain warning",
    )
    c.check(
        bool(re.search(r"17\s+skills", readme)),
        "README.md names the 17-skill count",
    )

    notice = read_file(ROOT / "NOTICE.md")
    c.check(
        ("overrides/descriptions.json" in notice or "description" in notice.lower())
        and ("adapt" in notice.lower() or "override" in notice.lower()),
        "NOTICE.md documents description overrides and local adaptation",
    )

    rating = read_file(ROOT / "RATING.md")
    criteria_section = ""
    match = re.search(r"## Latest criteria.*?(?=\n## |\Z)", rating, re.DOTALL)
    if match:
        criteria_section = match.group(0)
    criteria: List[Tuple[float, float]] = []
    total_row: Optional[Tuple[float, float]] = None
    for line in criteria_section.splitlines():
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        if len(cells) < 3:
            continue
        if set(cells[0]) <= set("-: "):
            continue
        numbers: List[float] = []
        for cell in cells[1:3]:
            cleaned = cell.replace("*", "").strip()
            try:
                numbers.append(float(cleaned))
            except ValueError:
                pass
        if len(numbers) == 2:
            if "total" in cells[0].lower():
                total_row = (numbers[0], numbers[1])
            else:
                criteria.append((numbers[0], numbers[1]))
    arithmetic_ok = (
        len(criteria) >= 4
        and abs(sum(weight for weight, _ in criteria) - 100) < 1e-9
        and (
            total_row is None
            or (
                abs(total_row[0] - sum(w for w, _ in criteria)) < 1e-9
                and abs(total_row[1] - sum(s for _, s in criteria)) < 1e-9
            )
        )
    )
    c.check(
        arithmetic_ok,
        "RATING.md criteria weights sum to 100 and scores match the stated total",
        f"rows={len(criteria)} total={total_row}",
    )

    gaps_section = ""
    match = re.search(r"## Remaining gaps.*?(?=\n## |\Z)", rating, re.DOTALL)
    if match:
        gaps_section = match.group(0)
    gap_numbers: List[int] = []
    for line in gaps_section.splitlines():
        found = re.match(r"^\s*(\d+)\.\s+", line)
        if found:
            gap_numbers.append(int(found.group(1)))
    c.check(
        bool(gap_numbers) and gap_numbers == list(range(1, len(gap_numbers) + 1)),
        "RATING.md remaining-gap numbering is consecutive",
        f"gaps={gap_numbers}",
    )

    tech = read_file(ROOT / "memory-bank" / "techContext.md")
    c.check(
        "install.py" in tech and "verify.py" in tech and "Python" in tech,
        "memory-bank/techContext.md aligns with the portable installer and verification",
    )
    c.check(
        not tech_context_problems(tech),
        "memory-bank/techContext.md records current-format real-menu/task-A/B/skill-following limits without superseded claims",
        f"problems={tech_context_problems(tech)}",
    )
    tech_neg = (
        "The bounded 2026-12-23 run is recorded in evals/results-live-2026-12-23.md "
        "(one pinned model, 68/68 cases, 3/3 trials, all 17 skills avg 1.00; no task-level A/B)."
    )
    tech_ok = (
        "Original results-live-2026-12-23.md is historical aggregate-only (results-live-2026-12-23.NOTE.md); "
        "raw rerun 203/204; real-menu 8 skills 96/96; task A/B 0.0 pp; skill-following #1 null; "
        "#2 caveat 33 pp; implement-spec temp-only not production."
    )
    c.check(
        bool(tech_context_problems(tech_neg)) and not tech_context_problems(tech_ok),
        "techContext probe flags superseded 17-skill/no-A/B claims and allows current bounded evidence",
        f"neg={tech_context_problems(tech_neg)} ok={tech_context_problems(tech_ok)}",
    )
    c.check(
        "verify.py" in read_file(ROOT / "memory-bank" / "systemPatterns.md")
        and "RULES.md" in read_file(ROOT / "memory-bank" / "systemPatterns.md"),
        "memory-bank/systemPatterns.md aligns with RULES and portable verification",
    )
    c.check(
        "0008" in read_file(ROOT / "docs" / "adr" / "README.md"),
        "docs/adr/README.md lists ADR 0008",
    )
    payload_readme = read_file(ROOT / "README.payload.md")
    c.check(
        all(token in payload_readme for token in ("verify_feature.py", "eval_skills.py", "RULES.kit.md")),
        "README.payload.md documents the payload scripts and RULES.kit.md",
    )

    link_failures: List[str] = []
    for doc_path in markdown_docs_for_links():
        link_failures.extend(relative_link_problems(doc_path))
    c.check(
        not link_failures,
        "all relative Markdown links/images in root docs, templates and docs/ resolve",
        f"broken={link_failures[:10]}",
    )

    rating_report = PLANS / "2026-12-22-mega-improvement" / "rating-2026-12-22.md"
    stale_rating_hits: List[str] = []
    if rating_report.is_file():
        for rel in (
            "HANDOVER.md",
            "RATING.md",
            "RATING-EVIDENCE.md",
            "README.md",
            "memory-bank/activeContext.md",
        ):
            for line_no, line in enumerate(read_file(ROOT / rel).splitlines(), 1):
                for hit in stale_rating_segment_problems(line):
                    stale_rating_hits.append(f"{rel}:{line_no}: {hit}")
    c.check(
        not stale_rating_hits,
        "docs do not claim the fresh rating is pending when the rating report exists",
        f"stale={stale_rating_hits}",
    )
    rating_pending_negative_probes = (
        "Fresh plain-agent rating is pending.",
        "Fresh plain-agent rating is pending; no new score recorded.",
        "The external rating is still pending after the report.",
    )
    rating_pending_allowed_probes = (
        "Historical note: prior fresh plain-agent rating was pending at that snapshot.",
        "Next step is a new external fresh-context rating of the corrected tree.",
    )
    c.check(
        all(stale_rating_segment_problems(probe) for probe in rating_pending_negative_probes),
        "fresh-rating pending probes flag stale pending claims despite new-score wording",
        f"probes={[bool(stale_rating_segment_problems(p)) for p in rating_pending_negative_probes]}",
    )
    c.check(
        not any(stale_rating_segment_problems(probe) for probe in rating_pending_allowed_probes),
        "historical and next-step rating wording is not flagged as pending",
        f"allowed={[bool(stale_rating_segment_problems(p)) for p in rating_pending_allowed_probes]}",
    )

    session_for_zip = read_file(ROOT / "memory-bank" / "SESSION.md")
    zip_evidenced = bool(
        re.search(r"skills-2026-12-22\.zip", session_for_zip)
        and ("unzip -t" in session_for_zip or "testzip" in session_for_zip)
    )
    handover = read_file(ROOT / "HANDOVER.md")
    zip_stale = handover_zip_parked_problems(handover, zip_evidenced)
    c.check(
        not zip_stale,
        "HANDOVER does not list the release zip as parked when unzip/testzip evidence exists",
        f"stale={zip_stale}",
    )
    zip_parked_negative_probes = (
        "Parked — not claimed as done:\n\n- Live Codex runtime — parked.\n- Rebuilt release zip.\n",
        "Parked or pending:\n- Rebuilt release zip\n",
        "Parked:\n\n- Rebuilt release zip\n",
    )
    zip_parked_allowed_probes = (
        "Parked — not claimed as done:\n\n- Live Codex runtime — parked.\n",
        "Historical snapshot: the rebuilt release zip was parked at that earlier date.",
    )
    c.check(
        all(handover_zip_parked_problems(probe, True) for probe in zip_parked_negative_probes),
        "zip-parked probes flag current and legacy parked headings containing the zip",
        f"probes={[bool(handover_zip_parked_problems(p, True)) for p in zip_parked_negative_probes]}",
    )
    c.check(
        not any(handover_zip_parked_problems(probe, True) for probe in zip_parked_allowed_probes),
        "zip-parked probes allow parked lists without the zip and historical records",
        f"allowed={[bool(handover_zip_parked_problems(p, True)) for p in zip_parked_allowed_probes]}",
    )

    active = read_file(ROOT / "memory-bank" / "activeContext.md")
    active_problems: List[str] = []
    if re.search(
        r"omp[`'\"]?\s*(?:is\s+)?(?:absent|missing|unavailable|not\s+(?:on|in)\s+PATH)",
        active,
        re.IGNORECASE,
    ):
        active_problems.append("still claims omp is absent")
    if not re.search(r"(?:paid|approval|pinned model|model pin)", active, re.IGNORECASE):
        active_problems.append("missing paid-approval/model parking reason")
    if "2026-12-23-real-project-a-grade" not in active:
        active_problems.append("missing active 2026-12-23 validation plan reference")
    c.check(
        not active_problems,
        "activeContext.md records current parked reasons and the active validation plan",
        f"problems={active_problems}",
    )

    feature_cmd = "verify_feature.py 2026-12-23-real-project-a-grade"
    c.check(
        feature_cmd in readme
        and feature_cmd in read_file(ROOT / "HANDOVER.md"),
        "README and HANDOVER feature-gate examples point to the current plan 2026-12-23-real-project-a-grade",
    )
    gate_doc_problems = [
        rel
        for rel in (
            "memory-bank/plans/2026-12-23-real-project-a-grade/plan.md",
            "memory-bank/plans/2026-12-23-real-project-a-grade/verification.md",
        )
        if "features.json" not in read_file(ROOT / rel)
    ]
    c.check(
        not gate_doc_problems,
        "current plan and verification reference features.json gates",
        f"missing={gate_doc_problems}",
    )

    outcome_data, outcome_error = load_json(ROOT / "evals" / "outcome_cases.json")
    outcome_ids = (
        [
            case.get("id")
            for case in outcome_data.get("cases", [])
            if isinstance(case, dict)
        ]
        if isinstance(outcome_data, dict)
        else []
    )
    evals_readme = read_file(ROOT / "evals" / "README.md")
    outcome_section = re.search(
        r"(?ms)^## Deterministic outcome gate.*?(?=^## |\Z)", evals_readme
    )
    listed_outcome_ids = (
        re.findall(
            r"(?m)^-\s+`([^`]+)`:\s", outcome_section.group(0)
        )
        if outcome_section
        else []
    )
    c.check(
        bool(outcome_ids) and listed_outcome_ids == outcome_ids,
        "evals/README.md outcome case IDs match evals/outcome_cases.json",
        f"json={outcome_ids} readme={listed_outcome_ids} error={outcome_error}",
    )

    missing_eval_refs: List[str] = []
    for rel in ("README.md", "evals/README.md"):
        for token in re.findall(r"`([^`\n]+\.md)`", read_file(ROOT / rel)):
            if "<" in token or ">" in token:
                continue
            if token.startswith("evals/results-"):
                candidate = ROOT / token
            elif token.startswith("results-"):
                candidate = ROOT / "evals" / token
            else:
                continue
            if not candidate.is_file():
                missing_eval_refs.append(f"{rel}: {token}")
    c.check(
        not missing_eval_refs,
        "README and evals/README referenced results files exist",
        f"missing={missing_eval_refs[:10]}",
    )
    round6_artifacts = (
        "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/raw-report-2026-12-23-final-verdict.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/prompt-2026-12-23-final-verdict.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/metadata-2026-12-23-final-verdict.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/provenance-2026-12-23.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/live/real-menu-copilot-2026-12-23.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/live/results-live-2026-12-23-realmodel-copilot.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/live/raw-live-realmodel-copilot-2026-12-23.jsonl.gz",
        "evals/results-live-2026-12-23-realmodel-copilot.md",
    )
    missing_round6 = [rel for rel in round6_artifacts if not (ROOT / rel).is_file()]
    c.check(
        not missing_round6,
        "round-6 rater/provenance/second-model real-menu artifacts exist",
        f"missing={missing_round6}",
    )

    installer_guard_docs = ("README.md", "HANDOVER.md")
    installer_guard_problems = [
        f"{rel}: missing {', '.join(installer_guard_doc_problems(read_file(ROOT / rel)))}"
        for rel in installer_guard_docs
        if installer_guard_doc_problems(read_file(ROOT / rel))
    ]
    c.check(
        not installer_guard_problems,
        "README/HANDOVER document installer refusal of filesystem roots and configured/actual OS homes before writing while allowing legitimate home subdirs",
        f"missing={installer_guard_problems}",
    )
    guard_neg = "Guard: explicit --dest refuses a filesystem root or home directory itself before write."
    guard_ok = (
        "Guard: explicit --dest/--commands/--payload paths resolving to filesystem roots "
        "or both configured and actual OS home directories (HOME, USERPROFILE, Path.home) "
        "are refused before writing; legitimate subdirectories under home are allowed; "
        "an explicit `--home` resolving to a filesystem root is refused."
    )
    c.check(
        bool(installer_guard_doc_problems(guard_neg))
        and not installer_guard_doc_problems(guard_ok),
        "installer guard docs probe flags incomplete root/configured-home wording and allows full actual-home/subdir wording",
        f"neg={installer_guard_doc_problems(guard_neg)} ok={installer_guard_doc_problems(guard_ok)}",
    )
    guard_home_neg = (
        "Guard: explicit --dest/--commands/--payload paths resolving to filesystem roots "
        "or both configured and actual OS home directories (HOME, USERPROFILE, Path.home) "
        "are refused before writing; legitimate subdirectories under home are allowed."
    )
    guard_home_ok = (
        guard_home_neg
        + " An explicit `--home` resolving to a filesystem root is also refused."
    )
    c.check(
        bool(installer_guard_doc_problems(guard_home_neg))
        and not installer_guard_doc_problems(guard_home_ok),
        "installer guard docs probe flags missing --home filesystem-root refusal and allows full --home wording",
        f"neg={installer_guard_doc_problems(guard_home_neg)} ok={installer_guard_doc_problems(guard_home_ok)}",
    )

    worktree_current_docs = (
        "README.md",
        "HANDOVER.md",
        "RATING.md",
        "RATING-EVIDENCE.md",
        "docs/evidence-history.md",
        "memory-bank/activeContext.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/plan.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/risks.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/verification.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/zip-2026-12-23.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/docs-trim-2026-12-23.md",
    )
    worktree_hits: List[str] = []
    for rel in worktree_current_docs:
        for problem in stale_worktree_claim_problems(read_file(ROOT / rel)):
            worktree_hits.append(f"{rel}: {problem}")
    c.check(
        not worktree_hits,
        "current docs do not describe rater-9 raw report or post-W fixes as untracked/uncommitted",
        f"stale={worktree_hits[:10]}",
    )
    worktree_neg = "Raw report (unedited, untracked); Post-W fixes (uncommitted, not in W); pending the next frozen commit."
    worktree_ok = "Raw report preserved in tree/evidence; final post-W fixes are in the current frozen tree; next external rating follows the final frozen commit."
    c.check(
        bool(stale_worktree_claim_problems(worktree_neg))
        and not stale_worktree_claim_problems(worktree_ok),
        "stale worktree wording probe flags untracked/uncommitted current claims and allows neutral frozen-tree wording",
        f"neg={stale_worktree_claim_problems(worktree_neg)} ok={stale_worktree_claim_problems(worktree_ok)}",
    )

    rater6_artifacts = (
        "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/raw-report-2026-12-23-verdict-final.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/prompt-2026-12-23-verdict-final.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/metadata-2026-12-23-verdict-final.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/docs-trim-2026-12-23.md",
        "docs/rating-history.md",
        "docs/evidence-history.md",
        "memory-bank/SESSION-INDEX.md",
    )
    missing_rater6 = [rel for rel in rater6_artifacts if not (ROOT / rel).is_file()]
    c.check(
        not missing_rater6,
        "rater-6 verdict, docs-trim evidence, history docs and SESSION-INDEX exist",
        f"missing={missing_rater6}",
    )

    rater7_raw = "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/raw-report-2026-12-23-final-verdict-2.md"
    rater7_prompt = "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/prompt-2026-12-23-final-verdict-2.md"
    rater7_metadata = "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/metadata-2026-12-23-final-verdict-2.md"
    missing_rater7 = [rel for rel in (rater7_raw, rater7_prompt, rater7_metadata) if not (ROOT / rel).is_file()]
    c.check(
        not missing_rater7,
        "rater-7 raw report, prompt and metadata exist",
        f"missing={missing_rater7}",
    )
    rater7_hash_ok = (
        (ROOT / rater7_raw).is_file()
        and hashlib.sha256((ROOT / rater7_raw).read_bytes()).hexdigest()
        == "38046bd8e51cf4da28d458165b109503505220a03e34765854bd0a8a8b95d59f"
    )
    c.check(
        rater7_hash_ok,
        "rater-7 raw report sha256 matches recorded 38046bd8...",
        f"ok={rater7_hash_ok}",
    )

    rater8_raw = "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/raw-report-2026-12-23-final-verdict-3.md"
    rater8_prompt = "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/prompt-2026-12-23-final-verdict-3.md"
    rater8_metadata = "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/metadata-2026-12-23-final-verdict-3.md"
    missing_rater8 = [rel for rel in (rater8_raw, rater8_prompt, rater8_metadata) if not (ROOT / rel).is_file()]
    c.check(
        not missing_rater8,
        "rater-8 raw report, prompt and metadata exist",
        f"missing={missing_rater8}",
    )
    rater8_hash_ok = (
        (ROOT / rater8_raw).is_file()
        and (ROOT / rater8_raw).stat().st_size == 20059
        and hashlib.sha256((ROOT / rater8_raw).read_bytes()).hexdigest()
        == "5ec4d6aa897a1908354d36c46a4088494f075d08a37344cec43b9ad315ffbdf1"
    )
    c.check(
        rater8_hash_ok,
        "rater-8 raw report is 20,059 B with sha256 matching recorded 5ec4d6aa...",
        f"ok={rater8_hash_ok}",
    )
    rater9_raw = "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/raw-report-2026-12-23-final-verdict-4.md"
    rater9_prompt = "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/prompt-2026-12-23-final-verdict-4.md"
    rater9_metadata = "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/metadata-2026-12-23-final-verdict-4.md"
    missing_rater9 = [rel for rel in (rater9_raw, rater9_prompt, rater9_metadata) if not (ROOT / rel).is_file()]
    c.check(
        not missing_rater9,
        "rater-9 raw report, prompt and metadata exist",
        f"missing={missing_rater9}",
    )
    rater9_hash_ok = (
        (ROOT / rater9_raw).is_file()
        and (ROOT / rater9_raw).stat().st_size == 25711
        and hashlib.sha256((ROOT / rater9_raw).read_bytes()).hexdigest()
        == "d1f5da11efdcaa0b399a791ed811f98d191172bbf3e593161b4c360c1f971d2d"
    )
    c.check(
        rater9_hash_ok,
        "rater-9 raw report is 25,711 B with sha256 matching recorded d1f5da11...",
        f"ok={rater9_hash_ok}",
    )
    rater10_raw = "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/raw-report-2026-12-23-final-verdict-5.md"
    rater10_prompt = "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/prompt-2026-12-23-final-verdict-5.md"
    rater10_metadata = "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/metadata-2026-12-23-final-verdict-5.md"
    missing_rater10 = [rel for rel in (rater10_raw, rater10_prompt, rater10_metadata) if not (ROOT / rel).is_file()]
    c.check(
        not missing_rater10,
        "historical rater-10 raw report, prompt and metadata exist",
        f"missing={missing_rater10}",
    )
    rater10_hash_ok = (
        (ROOT / rater10_raw).is_file()
        and (ROOT / rater10_raw).stat().st_size == 33258
        and hashlib.sha256((ROOT / rater10_raw).read_bytes()).hexdigest()
        == "43875817cccc2665d85c117ea50c9d603a1fbd23b67af62fb5e75f0900da81ba"
    )
    c.check(
        rater10_hash_ok,
        "historical rater-10 raw report is 33,258 B with sha256 matching recorded 43875817...",
        f"ok={rater10_hash_ok}",
    )
    rater11_raw = "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/raw-report-2026-12-23-final-verdict-6.md"
    rater11_prompt = "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/prompt-2026-12-23-final-verdict-6.md"
    rater11_metadata = "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/metadata-2026-12-23-final-verdict-6.md"
    missing_rater11 = [rel for rel in (rater11_raw, rater11_prompt, rater11_metadata) if not (ROOT / rel).is_file()]
    c.check(
        not missing_rater11,
        "rater-11 raw report, prompt and metadata exist",
        f"missing={missing_rater11}",
    )
    rater11_hash_ok = (
        (ROOT / rater11_raw).is_file()
        and (ROOT / rater11_raw).stat().st_size == 24419
        and hashlib.sha256((ROOT / rater11_raw).read_bytes()).hexdigest()
        == "209049c55c9dc9eff2d18daa665f8f236b3666e48c73eae7115b51328b354453"
    )
    c.check(
        rater11_hash_ok,
        "rater-11 raw report is 24,419 B with sha256 matching recorded 209049c5...",
        f"ok={rater11_hash_ok}",
    )
    rater11_docs = (
        "README.md",
        "HANDOVER.md",
        "RATING.md",
        "RATING-EVIDENCE.md",
        "evals/README.md",
        "pages/skills-pipeline.html",
        "docs/rating-history.md",
        "docs/evidence-history.md",
        "memory-bank/activeContext.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/plan.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/verification.md",
    )
    rater11_doc_problems = [
        rel
        for rel in rater11_docs
        if "83.0" not in read_file(ROOT / rel)
        or "ca02cf9" not in read_file(ROOT / rel)
        or "209049c5" not in read_file(ROOT / rel)
    ]
    c.check(
        not rater11_doc_problems,
        "current docs record 83.0/B at AB ca02cf9 and rater-11 raw report sha prefix 209049c5",
        f"missing={rater11_doc_problems}",
    )
    historical_rater10_docs = (
        "RATING.md",
        "RATING-EVIDENCE.md",
        "docs/rating-history.md",
        "docs/evidence-history.md",
        "evals/README.md",
        "memory-bank/SESSION-INDEX.md",
        "pages/skills-pipeline.html",
    )
    historical_rater10_problems = [
        rel
        for rel in historical_rater10_docs
        if "87.5" not in read_file(ROOT / rel)
        or "7e3bfa" not in read_file(ROOT / rel)
        or "43875817" not in read_file(ROOT / rel)
    ]
    c.check(
        not historical_rater10_problems,
        "current docs retain historical 87.5/B at Z 7e3bfa3 with rater-10 raw report sha prefix 43875817",
        f"missing={historical_rater10_problems}",
    )
    historical_rater9_docs = (
        "RATING.md",
        "RATING-EVIDENCE.md",
        "docs/rating-history.md",
        "docs/evidence-history.md",
        "evals/README.md",
        "memory-bank/SESSION-INDEX.md",
        "pages/skills-pipeline.html",
    )
    historical_rater9_problems = [
        rel
        for rel in historical_rater9_docs
        if "86.0" not in read_file(ROOT / rel)
        or "8b0644e4" not in read_file(ROOT / rel)
        or "d1f5da11" not in read_file(ROOT / rel)
    ]
    c.check(
        not historical_rater9_problems,
        "current docs retain historical 86.0/B at W 8b0644e4 with rater-9 raw report sha prefix d1f5da11",
        f"missing={historical_rater9_problems}",
    )
    docs_trim_path = PLANS / "2026-12-23-real-project-a-grade" / "evidence" / "docs-trim-2026-12-23.md"
    docs_trim_text = read_file(docs_trim_path)
    docs_trim_problems = docs_trim_metric_problems(docs_trim_text)
    c.check(
        docs_trim_path.is_file() and not docs_trim_problems,
        "docs-trim metric rows match current file byte/line sizes",
        f"problems={docs_trim_problems[:10]}",
    )
    docs_trim_neg = "| `README.md` | 1 / 1 |"
    docs_trim_ok = f"| `README.md` | {read_file(ROOT / 'README.md') and (ROOT / 'README.md').stat().st_size:,} / {len(read_file(ROOT / 'README.md').splitlines()):,} |"
    c.check(
        bool(docs_trim_metric_problems(docs_trim_neg))
        and not docs_trim_metric_problems(docs_trim_ok),
        "docs-trim metric probe flags stale row and allows an actual measured row",
        f"neg={docs_trim_metric_problems(docs_trim_neg)} ok={docs_trim_metric_problems(docs_trim_ok)}",
    )
    result_live_file = ROOT / "evals" / "results-live-2026-12-23.md"
    result_live_note = ROOT / "evals" / "results-live-2026-12-23.NOTE.md"
    historical_live_ok = (
        result_live_file.is_file()
        and result_live_file.stat().st_size == 8899
        and hashlib.sha256(result_live_file.read_bytes()).hexdigest()
        == "6db28b4a6bf4d31deaf4c98e9639dda155fec334280cb13c68a4a30be5e13bdb"
    )
    c.check(
        historical_live_ok,
        "historical aggregate-only results-live-2026-12-23.md stays unedited/hash-matched",
        f"ok={historical_live_ok}",
    )
    live_note_text = read_file(result_live_note) if result_live_note.is_file() else ""
    live_note_problems = [
        token
        for token in (
            "historical aggregate-only",
            "superseded",
            "results-live-2026-12-23-rerun.md",
            "results-live-2026-12-23-realmodel.md",
            "results-live-2026-12-23-realmodel-glm-5.4.md",
            "results-live-2026-12-23-realmodel-copilot.md",
            "6db28b4a",
        )
        if token not in live_note_text
    ]
    live_note_refs = [
        rel
        for rel in ("evals/README.md", "docs/evidence-history.md", "README.md")
        if "results-live-2026-12-23.NOTE.md" not in read_file(ROOT / rel)
    ]
    c.check(
        result_live_note.is_file()
        and not live_note_problems
        and not live_note_refs,
        "historical aggregate-only results note exists, points to rerun/real-menu evidence, and is referenced by docs",
        f"missing={live_note_problems} refs={live_note_refs}",
    )

    sf_report = "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/live/skill-following-ab-2026-12-23.md"
    sf_dir = "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/live/skill-following"
    sf_hashes = {
        sf_report: "962bc29ccdf465cf41984d4faf1c980fe2643c6910a55cdb50e3b64b441c3897",
        f"{sf_dir}/preregistration.md": "6f22866471ba10087c74c4fa09d9c63c0fbc74df6ba326f4211b8b4771368177",
        f"{sf_dir}/results.json": "d129aaa40c71cbcae4a2d1c6d856c44fda6790a2e34fec87755e5dd9d52491f1",
        f"{sf_dir}/grader.py": "c5090f38e19cd94bd6e05983a083a8afe289e708b4f275022d33da07f4a32082",
        f"{sf_dir}/prompt.txt": "11871df7598b65fedaf1870184bffd2d391d87063fa42420b0c4cc18dac69a1c",
        f"{sf_dir}/runner.sh": "39d7b04481da8048cf23dd04ec02144d3f52efefa09501fd4c5540fb53826d1b",
        f"{sf_dir}/runs/control-t1/session.jsonl.gz": "ccf1f27dc7db8fb5563d0db271a6ba1765a1638440748011875393fc4300b03c",
        f"{sf_dir}/runs/control-t2/session.jsonl.gz": "2d018562db473d5cbc3b18f9386de1932bdfa3af90c0b7f7431b1d235e13181c",
        f"{sf_dir}/runs/control-t3/session.jsonl.gz": "376e59f7d40332975a776139ba9d1c7db545858d1b9f98bdc04c2e8a8ae57bf2",
        f"{sf_dir}/runs/kit-t1/session.jsonl.gz": "9af311d3b07ab44ce4eb54e2280be0cbdae124da3964233ef298bc562b5bfc13",
        f"{sf_dir}/runs/kit-t2/session.jsonl.gz": "4d7d6102afba8eaa681e6df43fef04cde5fa129559f41674130077c1dbdad27b",
        f"{sf_dir}/runs/kit-t3/session.jsonl.gz": "f5ed270faa7449be8fdf8457150726c8550b7e97d80c05c38c4ead05b05094ea",
    }
    sf_hash_problems = [
        rel
        for rel, expected in sf_hashes.items()
        if not (ROOT / rel).is_file()
        or hashlib.sha256((ROOT / rel).read_bytes()).hexdigest() != expected
    ]
    c.check(
        not sf_hash_problems,
        "skill-following A/B report/core artifacts/raw session gz match recorded SHA-256",
        f"mismatch={sf_hash_problems}",
    )
    sf_files = [p for p in (ROOT / sf_dir).rglob("*") if p.is_file()]
    sf_bytes = sum(p.stat().st_size for p in sf_files)
    sf_strays = [
        p.relative_to(ROOT).as_posix()
        for p in sf_files
        if p.name == "__pycache__" or p.suffix in {".pyc", ".pyo"}
    ]
    c.check(
        len(sf_files) == 89 and sf_bytes == 1449381 and not sf_strays,
        "skill-following artifact contains 89 files/1,449,381 bytes with no caches",
        f"files={len(sf_files)} bytes={sf_bytes} strays={sf_strays[:5]}",
    )
    sf_docs = (
        "README.md",
        "HANDOVER.md",
        "evals/README.md",
        "RATING-EVIDENCE.md",
        "memory-bank/activeContext.md",
        "memory-bank/SESSION-INDEX.md",
        "memory-bank/SESSION.md",
        "memory-bank/logs/2026-12-23.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/plan.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/tickets.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/risks.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/verification.md",
        "docs/evidence-history.md",
        "docs/rating-history.md",
    )
    missing_sf_refs = [
        rel for rel in sf_docs if "skill-following-ab-2026-12-23.md" not in read_file(ROOT / rel)
    ]
    c.check(
        not missing_sf_refs,
        "required docs reference the skill-following A/B report",
        f"missing={missing_sf_refs}",
    )
    sf_combined = "\n".join(read_file(ROOT / rel) for rel in sf_docs)
    sf_summary_ok = (
        "0/3" in sf_combined
        and "0.0" in sf_combined
        and "null" in sf_combined.lower()
        and "skill://grill-me" in sf_combined
        and "skill://grilling" in sf_combined
        and "pre-registered" in sf_combined.lower()
        and "single model" in sf_combined.lower()
        and "n=3" in sf_combined.lower()
        and "structural regex" in sf_combined.lower()
        and "not changed" in sf_combined.lower()
    )
    c.check(
        sf_summary_ok,
        "skill-following docs state null 0/3 lift, rubric unchanged, bundled control skill and limits",
        "summary-facts-incomplete",
    )
    sf_overclaim_docs = [
        rel
        for rel in sf_docs
        if skill_following_overclaim_problems(read_file(ROOT / rel))
    ]
    c.check(
        not sf_overclaim_docs,
        "skill-following docs do not overclaim positive lift",
        f"overclaim={sf_overclaim_docs}",
    )
    sf_overclaim_neg = "Skill-following A/B proves positive lift over control."
    sf_overclaim_ok = "Skill-following A/B overall is null (0/3 vs 0/3, 0.0 lift); no general capability claim."
    c.check(
        bool(skill_following_overclaim_problems(sf_overclaim_neg))
        and not skill_following_overclaim_problems(sf_overclaim_ok),
        "skill-following overclaim probe flags positive-lift claim and allows null-lift wording",
        f"neg={skill_following_overclaim_problems(sf_overclaim_neg)} "
        f"allowed={skill_following_overclaim_problems(sf_overclaim_ok)}",
    )

    # implement-spec preserved artifacts (round 10)
    impl_dir = ROOT / "memory-bank" / "plans" / "2026-12-23-real-project-a-grade" / "evidence" / "implement-spec"
    impl_manifest = impl_dir / "MANIFEST.md"
    impl_report = ROOT / "memory-bank" / "plans" / "2026-12-23-real-project-a-grade" / "evidence" / "implement-spec-2026-12-23.md"
    impl_files = [p for p in impl_dir.rglob("*") if p.is_file()] if impl_dir.is_dir() else []
    impl_bytes = sum(p.stat().st_size for p in impl_files)
    impl_strays = [
        p.relative_to(ROOT).as_posix()
        for p in impl_files
        if p.name == "__pycache__" or p.suffix in {".pyc", ".pyo"}
    ]
    impl_manifest_ok = (
        impl_manifest.is_file()
        and impl_report.is_file()
        and hashlib.sha256(impl_manifest.read_bytes()).hexdigest()
        == "9c2bee77d73052d3a1b112b313ce769a9a5738b640fc2223720ef06b76313b2b"
        and impl_report.stat().st_size == 14624
        and hashlib.sha256(impl_report.read_bytes()).hexdigest()
        == "cc3e790dece20f9a51fe1345eadca8957947178e16f4e596c8bdb3ca43c1d3a2"
    )
    c.check(
        impl_manifest_ok,
        "implement-spec report and MANIFEST exist with recorded sha256/size",
        f"manifest_ok={impl_manifest.is_file()} report_ok={impl_report.is_file()}",
    )
    c.check(
        len(impl_files) == 38 and impl_bytes == 678598 and not impl_strays,
        "implement-spec directory contains 38 files/678,598 B with no caches",
        f"files={len(impl_files)} bytes={impl_bytes} strays={impl_strays[:5]}",
    )
    impl_rows: List[Tuple[str, int, str]] = []
    if impl_manifest.is_file():
        for line in read_file(impl_manifest).splitlines():
            if not line.startswith("| `"):
                continue
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
            if len(cells) >= 3 and re.fullmatch(r"[\d,]+", cells[1]):
                impl_rows.append((cells[0].strip("`"), int(cells[1].replace(",", "")), cells[2].strip("`")))
    impl_row_bad: List[str] = []
    for rel, size, expected_sha in impl_rows:
        path = impl_dir / rel
        if (
            not path.is_file()
            or path.stat().st_size != size
            or hashlib.sha256(path.read_bytes()).hexdigest() != expected_sha
        ):
            impl_row_bad.append(rel)
    c.check(
        len(impl_rows) == 37
        and sum(size for _, size, _ in impl_rows) == 668375
        and not impl_row_bad,
        "implement-spec MANIFEST rows (37, 668,375 B) match files, sizes and sha256",
        f"rows={len(impl_rows)} bad={impl_row_bad[:10]}",
    )
    impl_docs = (
        "README.md",
        "README.payload.md",
        "HANDOVER.md",
        "RATING.md",
        "RATING-EVIDENCE.md",
        "evals/README.md",
        "memory-bank/activeContext.md",
        "memory-bank/projectbrief.md",
        "memory-bank/master-plan.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/plan.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/tickets.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/risks.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/verification.md",
        "docs/evidence-history.md",
    )
    impl_doc_problems = [
        rel
        for rel in impl_docs
        if "implement-spec" not in read_file(ROOT / rel)
        or ("678,598" not in read_file(ROOT / rel) and "678598" not in read_file(ROOT / rel) and rel not in ("evals/README.md", "memory-bank/plans/2026-12-23-real-project-a-grade/verification.md"))
    ]
    c.check(
        not impl_doc_problems,
        "current docs reference implement-spec report and preserved artifacts (38 files/678,598 B)",
        f"missing={impl_doc_problems}",
    )

    # skill-following follow-up 2 artifacts (round 10)
    sf2_report = "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/live/skill-following-ab-2-2026-12-23.md"
    sf2_dir = "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/live/skill-following-2"
    sf2_hashes = {
        sf2_report: "91bc0fc0d73330c1eaeb352c8aa2c95ee6f6da3aa1a557dd2f697d21313d2307",
        f"{sf2_dir}/preregistration2.md": "e7e782e3582f67fd4553cb41c5505d1d03b45da5de69d355b62c27fa1ea09ab3",
        f"{sf2_dir}/prompt.txt": "5a0830d665de9f384d240da6540aee64a41ddb315e30c2ade4a3932166119b7e",
        f"{sf2_dir}/grader.py": "457da7e92e051644c6c25cbccd4675162ca1378a79494c2c50f94acc0e4dc97f",
        f"{sf2_dir}/runner.sh": "1a26cb952f6bc7de88a2dd4cd0775f8686d4feaba21c1f15ee99d5b8d4de6370",
        f"{sf2_dir}/results.json": "d845920629e18b0e0870fd4fe5026275c90a373b86d09e6fd0bf76625d1d2324",
        f"{sf2_dir}/runs/control-t1/session.jsonl.gz": "58152023fe8ad1c8d74163b483185e54352e88d693d974abc255262ec976e9dc",
        f"{sf2_dir}/runs/control-t2/session.jsonl.gz": "ef919fd709e2ec9c1c04256ae9e4d6d648cb5c275cf69b66ccecfd72be4621a4",
        f"{sf2_dir}/runs/control-t3/session.jsonl.gz": "4bf37f07d94ab67dfb07e21b7caccaf75a92c1af2714c3bb0194b2ff17bd9e76",
        f"{sf2_dir}/runs/kit-t1/session.jsonl.gz": "e42098eff8ba82b988856b5f7caab9b1015bf78a3a03072c02151109f4420829",
        f"{sf2_dir}/runs/kit-t2/session.jsonl.gz": "bb61fac65b4c5f72b50544dfca1f09cfeaa27250aca1350b5fec4a154db3317c",
        f"{sf2_dir}/runs/kit-t3/session.jsonl.gz": "f551d714dfbde9bf62cd3b091ee1ed5c63f0f9c1b9d21ad841ebf334afc8e6a1",
    }
    sf2_hash_bad = [
        rel
        for rel, expected in sf2_hashes.items()
        if not (ROOT / rel).is_file()
        or hashlib.sha256((ROOT / rel).read_bytes()).hexdigest() != expected
    ]
    c.check(
        not sf2_hash_bad,
        "skill-following-2 report/core artifacts/raw session gz match recorded SHA-256",
        f"mismatch={sf2_hash_bad}",
    )
    sf2_files = [p for p in (ROOT / sf2_dir).rglob("*") if p.is_file()]
    sf2_bytes = sum(p.stat().st_size for p in sf2_files)
    sf2_strays = [
        p.relative_to(ROOT).as_posix()
        for p in sf2_files
        if p.name == "__pycache__" or p.suffix in {".pyc", ".pyo"}
    ]
    c.check(
        len(sf2_files) == 89 and sf2_bytes == 1122448 and not sf2_strays,
        "skill-following-2 directory contains 89 files/1,122,448 B with no caches",
        f"files={len(sf2_files)} bytes={sf2_bytes} strays={sf2_strays[:5]}",
    )
    sf2_results, sf2_error = load_json(ROOT / sf2_dir / "results.json")
    sf2_agg_ok = (
        isinstance(sf2_results, dict)
        and sf2_results.get("arms", {}).get("control", {}).get("primary_pass_count") == 0
        and sf2_results.get("arms", {}).get("control", {}).get("full_pass_count") == 0
        and sf2_results.get("arms", {}).get("kit", {}).get("primary_pass_count") == 3
        and sf2_results.get("arms", {}).get("kit", {}).get("full_pass_count") == 2
        and abs(float(sf2_results.get("primary_lift", 0)) - 1.0) < 1e-9
        and abs(float(sf2_results.get("full_lift", 0)) - (2 / 3)) < 1e-6
        and len(sf2_results.get("runs", [])) == 6
        and all(
            r.get("files_unchanged") and r.get("edit_tool_calls") == 0
            for r in sf2_results.get("runs", [])
        )
    )
    c.check(
        sf2_agg_ok and sf2_error is None,
        "skill-following-2 results show primary 0/3 vs 3/3 (+100 pp), full 0/3 vs 2/3 (+66.7 pp), 6 clean runs",
        f"ok={sf2_agg_ok} error={sf2_error}",
    )
    sf2_text = read_file(ROOT / sf2_report)
    c.check(
        "pre-registered" in sf2_text.lower()
        and "caveat" in sf2_text.lower()
        and "sensitivity" in sf2_text.lower()
        and "33 pp" in sf2_text
        and "2/3" in sf2_text
        and ("no general" in sf2_text.lower() or "no claim of general" in sf2_text.lower()),
        "skill-following-2 report states primary result and caveat/post-hoc sensitivity without overclaim",
    )
    sf2_docs = (
        "README.md",
        "README.payload.md",
        "HANDOVER.md",
        "RATING.md",
        "RATING-EVIDENCE.md",
        "evals/README.md",
        "memory-bank/activeContext.md",
        "memory-bank/projectbrief.md",
        "memory-bank/master-plan.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/plan.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/tickets.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/risks.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/verification.md",
        "docs/evidence-history.md",
        "docs/rating-history.md",
    )
    sf2_doc_problems = [
        rel
        for rel in sf2_docs
        if "skill-following-ab-2-2026-12-23.md" not in read_file(ROOT / rel)
        or "caveat" not in read_file(ROOT / rel).lower()
        or "33" not in read_file(ROOT / rel)
    ]
    c.check(
        not sf2_doc_problems,
        "current docs reference skill-following-2 report and state the caveat/sensitivity",
        f"missing={sf2_doc_problems}",
    )
    sf2_overclaim_docs = [
        rel
        for rel in sf2_docs
        if skill_following_2_overclaim_problems(read_file(ROOT / rel))
    ]
    c.check(
        not sf2_overclaim_docs,
        "skill-following-2 docs do not overclaim general/task-outcome lift",
        f"overclaim={sf2_overclaim_docs}",
    )
    sf2_overclaim_neg = "Skill-following follow-up 2 proves a general capability lift; ignore the caveat."
    sf2_overclaim_ok = "Skill-following follow-up 2 pre-registered primary 0/3 vs 3/3 (+100 pp), full 0/3 vs 2/3 (+66.7 pp); caveat: bold-numbered control questions not matched, descriptive sensitivity ~+33 pp; no general/task-outcome lift claim."
    c.check(
        bool(skill_following_2_overclaim_problems(sf2_overclaim_neg))
        and not skill_following_2_overclaim_problems(sf2_overclaim_ok),
        "skill-following-2 overclaim probe flags positive general/capability lift and allows caveated wording",
        f"neg={skill_following_2_overclaim_problems(sf2_overclaim_neg)} ok={skill_following_2_overclaim_problems(sf2_overclaim_ok)}",
    )

    session_index = read_file(ROOT / "memory-bank" / "SESSION-INDEX.md")
    c.check(
        nonblank(ROOT / "memory-bank" / "SESSION-INDEX.md")
        and "SESSION.md" in session_index
        and "archive/sessions-2026.md" in session_index
        and "22 current" in session_index
        and "11 older" in session_index
        and ("83.0/B" in session_index or "83.0/100" in session_index)
        and "final-verdict-6" in session_index
        and not stale_session_index_pointer_problems(session_index),
        "SESSION-INDEX.md indexes current and archived entries and links both files",
    )
    index_pointer_neg = "Latest rater verdict (87.5/B at Z `7e3bfa3`): rater-10 `raw-report-2026-12-23-final-verdict-5.md`."
    index_pointer_ok = "Latest rater verdict (83.0/B at AB `ca02cf9`): rater-11 `raw-report-2026-12-23-final-verdict-6.md`."
    c.check(
        bool(stale_session_index_pointer_problems(index_pointer_neg))
        and not stale_session_index_pointer_problems(index_pointer_ok),
        "SESSION-INDEX latest-rater pointer must stay on rater-11 83.0/B at AB, not older verdicts",
        f"neg={stale_session_index_pointer_problems(index_pointer_neg)} ok={stale_session_index_pointer_problems(index_pointer_ok)}",
    )

    count_prose_files = (
        "README.md",
        "HANDOVER.md",
        "RATING.md",
        "RATING-EVIDENCE.md",
        "docs/evidence-history.md",
        "memory-bank/activeContext.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/plan.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/verification.md",
    )
    count_hits: List[str] = []
    for rel in count_prose_files:
        for problem in current_count_claim_problems(read_file(ROOT / rel)):
            count_hits.append(f"{rel}:{problem}")
    c.check(
        not count_hits,
        "current docs do not hard-code stale current verify/docs counts",
        f"stale={count_hits[:10]}",
    )
    count_negative_probes = (
        "current verify 393/0, docs 136/0, installer 65/0, bank 150/0.",
        "currently green (393 passed, 0 failed; docs 136/0; installer 65/0; bank 150/0).",
    )
    count_allowed_probes = (
        "Run `python scripts/verify.py` for current counts; see the latest SESSION Verified entry; no current counts are hard-coded.",
        "Rater-9 recorded 378/0 and docs 131/0 on W (historical run).",
    )
    c.check(
        all(bool(current_count_claim_problems(probe)) for probe in count_negative_probes),
        "stale current-count fixtures flag hard-coded current verify/docs counts",
        f"probes={[bool(current_count_claim_problems(p)) for p in count_negative_probes]}",
    )
    c.check(
        not any(bool(current_count_claim_problems(probe)) for probe in count_allowed_probes),
        "pointer/historical-count wording is not flagged as a current count claim",
        f"allowed={[bool(current_count_claim_problems(p)) for p in count_allowed_probes]}",
    )

    divergence_docs = {
        "README.md": read_file(ROOT / "README.md"),
        "NOTICE.md": read_file(ROOT / "NOTICE.md"),
    }
    uv_run = _UV + " run"
    divergence_problems: List[str] = []
    for rel, text in divergence_docs.items():
        low = text.lower()
        if "memory-bank-management" not in text:
            divergence_problems.append(f"{rel}: missing memory-bank-management")
        if uv_run not in low:
            divergence_problems.append(f"{rel}: missing {uv_run}")
        if "templates.obsidian" not in text:
            divergence_problems.append(f"{rel}: missing templates.obsidian")
        if "verbatim" not in low:
            divergence_problems.append(f"{rel}: missing verbatim-copy note")
        if not re.search(r"never\s+auto[- ]?runs?", text, re.IGNORECASE):
            divergence_problems.append(f"{rel}: missing never-auto-run note")
        if not re.search(r"stdlib|standard[- ]library", low):
            divergence_problems.append(f"{rel}: missing stdlib note")
        for token in ("17/17", "16/17", "local fork", "body_sha256", "hook-upstream-diff-2026-12-23.md"):
            if token not in text:
                divergence_problems.append(f"{rel}: missing {token}")
    c.check(
        not divergence_problems,
        "README and NOTICE document memory-bank-management uv/missing-template divergence and local fork honestly",
        f"problems={divergence_problems}",
    )
    notice = read_file(ROOT / "NOTICE.md")
    c.check(
        "17/17" in notice
        and "16/17" in notice
        and "wedsamuel1230/hook" in notice
        and "intentional local fork" in notice
        and "body_sha256" in notice
        and "hook-upstream-diff-2026-12-23.md" in notice,
        "NOTICE records current provenance (17/17 commits/trees verified; 16/17 upstream-identical bodies; hook local fork)",
    )
    provenance_docs = (
        "NOTICE.md",
        "MANIFEST.md",
        "README.md",
        "README.payload.md",
        "HANDOVER.md",
        "RATING.md",
        "RATING-EVIDENCE.md",
        "memory-bank/activeContext.md",
        "memory-bank/projectbrief.md",
        "memory-bank/master-plan.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/plan.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/tickets.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/risks.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/verification.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/e2e/ledgerly-summary.md",
        "docs/evidence-history.md",
        "docs/rating-history.md",
    )
    provenance_doc_problems: List[str] = []
    for rel in provenance_docs:
        text = read_file(ROOT / rel)
        if "17/17" not in text or "16/17" not in text or "local fork" not in text.lower():
            provenance_doc_problems.append(rel)
        for hit in stale_provenance_problems(text):
            provenance_doc_problems.append(f"{rel}: stale: {hit}")
    c.check(
        not provenance_doc_problems,
        "current docs record 17/17 commits/trees, 16/17 upstream-identical bodies and hook local fork without stale claims",
        f"missing={provenance_doc_problems}",
    )
    prov_neg = "Provenance partial independent: 16/17 online verified; wedsamuel1230/hook 1/17 remains credentialed/unverified; hook pin blocked."
    prov_ok = "17/17 commits/folder trees verified online; 16/17 upstream-identical bodies; memory-bank-management is an intentional local fork documented Option B."
    c.check(
        bool(stale_provenance_problems(prov_neg))
        and not stale_provenance_problems(prov_ok),
        "stale provenance probe flags old 16/17 online/1/17 blocked claims and allows current 17/17+16/17+local-fork wording",
        f"neg={stale_provenance_problems(prov_neg)} ok={stale_provenance_problems(prov_ok)}",
    )
    provenance_report = "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/provenance-2026-12-23.md"
    hook_diff_report = "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/hook-upstream-diff-2026-12-23.md"
    provenance_expected = {
        provenance_report: (12611, "cf6bb94cc65d79383bdc095a3c340445008ad5b0db1f4de669244c26142238f1"),
        hook_diff_report: (20403, "453ec716b22fe86cabdeb729bb5fcfd9854a808612e34a80377e994ffb69cb1f"),
    }
    provenance_bad = [
        rel
        for rel, (size, expected_sha) in provenance_expected.items()
        if not (ROOT / rel).is_file()
        or (ROOT / rel).stat().st_size != size
        or hashlib.sha256((ROOT / rel).read_bytes()).hexdigest() != expected_sha
    ]
    c.check(
        not provenance_bad,
        "provenance and hook-upstream-diff artifacts match recorded sizes and sha256",
        f"mismatch={provenance_bad}",
    )
    provenance_text = read_file(ROOT / provenance_report)
    c.check(
        "17/17" in provenance_text and "16/17" in provenance_text and "gh auth" in provenance_text,
        "provenance report records 17/17 commits/trees, 16/17 upstream-identical bodies and gh auth for hook",
    )

    archive_current_docs = (
        "README.md",
        "README.payload.md",
        "HANDOVER.md",
        "RATING.md",
        "RATING-EVIDENCE.md",
        "docs/evidence-history.md",
        "pages/skills-pipeline.html",
        "evals/README.md",
        "memory-bank/activeContext.md",
        "memory-bank/projectbrief.md",
        "memory-bank/master-plan.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/plan.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/tickets.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/risks.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/verification.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/zip-2026-12-23.md",
    )
    archive_hits: List[str] = []
    for rel in archive_current_docs:
        for problem in stale_archive_claim_problems(read_file(ROOT / rel)):
            archive_hits.append(f"{rel}:{problem}")
    c.check(
        not archive_hits,
        "current docs do not claim concrete current-archive hashes/sizes/entry counts",
        f"stale={archive_hits[:10]}",
    )
    archive_negative_probes = (
        "P archive inspected by rater-6: 9b3a8bc4... 483 entries/files.",
        "R archive current sha256 222a1404... 495 files.",
        "Current archive is 3,391,917 bytes with 495 files.",
        "W archive parity 721/721 with 5,986,365 bytes and sha a52c956f...",
        "Archive has 721 entries/files and 721/721 parity.",
    )
    archive_allowed_probes = (
        "Final release archive is built from this final frozen commit tree; exact SHA-256/size/entries/integrity/parity are in external sidecar D:/Github/skills-2026-12-23.zip.sha256.",
        "Earlier archives are historical/superseded in docs/rating-history.md.",
        "Exact final archive metadata is recorded in external sidecar D:/Github/skills-2026-12-23.zip.sha256; old archive numbers are historical only.",
        "Final release archive is built from final frozen commit tree AB ca02cf9209097beda0d08ddb42d4dd7b6764f48a; Z and earlier archive metadata are historical; exact metadata lives in external sidecar D:/Github/skills-2026-12-23.zip.sha256.",
    )
    c.check(
        all(stale_archive_claim_problems(probe) for probe in archive_negative_probes),
        "stale-archive probes flag concrete P/R/W archive hashes, sizes or entry counts",
        f"probes={[bool(stale_archive_claim_problems(p)) for p in archive_negative_probes]}",
    )
    c.check(
        not any(stale_archive_claim_problems(probe) for probe in archive_allowed_probes),
        "generic final-frozen-tree + external-sidecar archive wording is not flagged",
        f"allowed={[bool(stale_archive_claim_problems(p)) for p in archive_allowed_probes]}",
    )
    project_row_problems = readme_project_row_problems(readme)
    c.check(
        not project_row_problems,
        "README project target row distinguishes standalone .agents/commands from --payload .opencode commands",
        f"problems={project_row_problems}",
    )
    project_negative_probe = "| project | `--target project` | `.agents/skills` | `.agents/commands/` + `.opencode/commands/` |"
    project_allowed_probe = "| project | `--target project` | `.agents/skills` | `.agents/commands/` (standalone; no `.opencode/commands/`); `--payload` writes `.opencode/commands/` + `.agents/commands/` |"
    c.check(
        bool(readme_project_row_problems(project_negative_probe))
        and not readme_project_row_problems(project_allowed_probe),
        "README project-row probe flags standalone/.payload command conflation and allows the corrected row",
        f"neg={readme_project_row_problems(project_negative_probe)} "
        f"allowed={readme_project_row_problems(project_allowed_probe)}",
    )

    kit_fixes_rel = "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/kit-fixes-2026-12-23.md"
    kit_fixes_text = read_file(ROOT / kit_fixes_rel)
    kit_fixes_problems = stale_kit_fixes_gate_problems(kit_fixes_text)
    c.check(
        not kit_fixes_problems,
        "kit-fixes does not present stale current gate counts (R8-02)",
        f"problems={kit_fixes_problems[:5]}",
    )
    kit_fixes_neg = "### Final gates (current working tree)\n- verify 350 passed, 0 failed; docs 103/0."
    kit_fixes_ok = "### Gate results (pointer; no current counts pinned here)\n- Run scripts/verify.py; latest counts in SESSION."
    c.check(
        bool(stale_kit_fixes_gate_problems(kit_fixes_neg))
        and not stale_kit_fixes_gate_problems(kit_fixes_ok),
        "R8-02 probe flags stale current gate block and allows generic pointer",
        f"neg={stale_kit_fixes_gate_problems(kit_fixes_neg)} ok={stale_kit_fixes_gate_problems(kit_fixes_ok)}",
    )

    harness_wording_files = (
        "evals/README.md",
        "pages/skills-pipeline.html",
        "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/kit-fixes-2026-12-23.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/live/harness-2026-12-23.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/live/artifacts/MANIFEST.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/live/summary.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/runtime-2026-12-23.md",
    )
    harness_wording_hits: List[str] = []
    for rel in harness_wording_files:
        for problem in stale_harness_wording_problems(read_file(ROOT / rel)):
            harness_wording_hits.append(f"{rel}:{problem}")
    c.check(
        not harness_wording_hits,
        "harness/evidence/README use precise 362/370 full-render bullet wording (R8-03)",
        f"stale={harness_wording_hits[:10]}",
    )
    harness_neg = "Harness counts: 362/370 rendered `- ` bullet lines in the skill-listing section excluding 3 preamble bullets."
    harness_ok = "Harness counts: 362/370 total rendered `- ` bullet lines in the full render minus 3 preamble rule bullets (not restricted to `<skills>`); 286/294 parsed `<skills>`."
    c.check(
        bool(stale_harness_wording_problems(harness_neg))
        and not stale_harness_wording_problems(harness_ok),
        "R8-03 probe flags loose listing-section wording and allows precise full-render wording",
        f"neg={stale_harness_wording_problems(harness_neg)} ok={stale_harness_wording_problems(harness_ok)}",
    )

    round7_artifacts = {
        "evals/results-live-2026-12-23-realmodel-glm-5.4.md": 8934,
        "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/live/results-live-2026-12-23-realmodel-glm-5.4.md": 8934,
        "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/live/raw-live-realmodel-glm-5.4-2026-12-23.jsonl.gz": 5628,
        "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/live/real-menu-glm-5.4-2026-12-23.md": None,
        "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/implement-spec-2026-12-23.md": None,
    }
    missing_round7 = [rel for rel in round7_artifacts if not (ROOT / rel).is_file()]
    c.check(
        not missing_round7,
        "round-7 GLM real-menu and implement-spec artifacts exist",
        f"missing={missing_round7}",
    )
    round7_size_problems = [
        f"{rel}: expected {size} found {(ROOT / rel).stat().st_size}"
        for rel, size in round7_artifacts.items()
        if size is not None
        and (ROOT / rel).is_file()
        and (ROOT / rel).stat().st_size != size
    ]
    c.check(
        not round7_size_problems,
        "round-7 results (8934 B) and raw gzip (5628 B) match recorded sizes",
        f"problems={round7_size_problems}",
    )
    round7_hashes = (
        (
            "evals/results-live-2026-12-23-realmodel-glm-5.4.md",
            "13d6405a2f72191a6485e0e480f59d40fb14bb74e05d1f36919a63327be9a78b",
        ),
        (
            "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/live/raw-live-realmodel-glm-5.4-2026-12-23.jsonl.gz",
            "9ec913428e115244f8fcc87a77b4f27dfcf47f309e55b818847be7fd45f35ed5",
        ),
    )
    round7_hash_problems = [
        rel
        for rel, expected in round7_hashes
        if not (ROOT / rel).is_file()
        or hashlib.sha256((ROOT / rel).read_bytes()).hexdigest() != expected
    ]
    c.check(
        not round7_hash_problems,
        "round-7 GLM results and raw gzip match recorded SHA-256",
        f"mismatch={round7_hash_problems}",
    )

    def round7_overclaim_problems(text: str) -> List[str]:
        hits: List[str] = []
        for line_no, line in enumerate(text.splitlines(), 1):
            if re.search(r"glm-5\.4[^.;\n]{0,120}\b96/96\b", line, re.IGNORECASE):
                hits.append(f"{line_no}: {line.strip()[:140]}")
        return hits

    round7_docs = (
        "README.md",
        "HANDOVER.md",
        "evals/README.md",
        "RATING-EVIDENCE.md",
        "memory-bank/activeContext.md",
        "memory-bank/SESSION-INDEX.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/plan.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/tickets.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/risks.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/verification.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/docs-trim-2026-12-23.md",
    )
    round7_doc_problems: List[str] = []
    for rel in round7_docs:
        text = read_file(ROOT / rel)
        low = text.lower()
        if "glm-5.4" not in low:
            round7_doc_problems.append(f"{rel}: missing glm-5.4")
        if "95/96" not in text:
            round7_doc_problems.append(f"{rel}: missing 95/96")
        if "implement-spec" not in text:
            round7_doc_problems.append(f"{rel}: missing implement-spec")
        if not re.search(r"\btemp\b", low):
            round7_doc_problems.append(f"{rel}: missing temp-scope note")
        if "not production" not in low:
            round7_doc_problems.append(f"{rel}: missing not-production note")
        if "44" not in text or not re.search(r"46[-/]46", text):
            round7_doc_problems.append(f"{rel}: missing 44/46-46 exercise counts")
        if not re.search(r"false[- ]positive", low):
            round7_doc_problems.append(f"{rel}: missing false-positive note")
        if round7_overclaim_problems(text):
            round7_doc_problems.append(f"{rel}: overclaims GLM 96/96")
    c.check(
        not round7_doc_problems,
        "current docs reference GLM-5.4/95-96/false-positive and temp-clone implement-spec with limits",
        f"problems={round7_doc_problems[:12]}",
    )
    overclaim_negative_probe = "GLM-5.4 full real-menu recorded 96/96 trials."
    overclaim_allowed_probe = (
        "GLM-5.4 full real-menu recorded 95/96 trials; DeepSeek 96/96."
    )
    c.check(
        bool(round7_overclaim_problems(overclaim_negative_probe))
        and not round7_overclaim_problems(overclaim_allowed_probe),
        "round-7 overclaim probe flags GLM 96/96 and allows honest 95/96 wording",
        f"neg={round7_overclaim_problems(overclaim_negative_probe)} "
        f"allowed={round7_overclaim_problems(overclaim_allowed_probe)}",
    )

    live_results_path = ROOT / "evals" / "results-live-2026-12-23.md"
    if live_results_path.is_file():
        live_text = read_file(live_results_path)
        c.check(
            nonblank(live_results_path),
            "evals/results-live-2026-12-23.md exists and is non-blank",
        )
        live_result_problems = live_results_problems(live_text)
        c.check(
            not live_result_problems,
            "evals/results-live-2026-12-23.md records model/date and 68 cases at 3/3",
            f"problems={live_result_problems[:6]}",
        )
        stale_live_hits: List[str] = []
        live_claim_files = (
            "README.md",
            "HANDOVER.md",
            "RATING.md",
            "RATING-EVIDENCE.md",
            "evals/README.md",
            "memory-bank/projectbrief.md",
            "memory-bank/master-plan.md",
            "memory-bank/techContext.md",
            "memory-bank/activeContext.md",
            "memory-bank/plans/2026-12-23-real-project-a-grade/plan.md",
        )
        for rel in live_claim_files:
            for problem in live_claim_problems(read_file(ROOT / rel)):
                stale_live_hits.append(f"{rel}:{problem}")
        c.check(
            not stale_live_hits,
            "live trigger eval claims match recorded results-live-2026-12-23.md",
            f"stale={stale_live_hits[:10]}",
        )
        payload_page_hits: List[str] = []
        for rel in ("README.payload.md", "pages/skills-pipeline.html"):
            for problem in live_claim_problems(read_file(ROOT / rel)):
                payload_page_hits.append(f"{rel}:{problem}")
    c.check(
        not payload_page_hits,
        "payload README and explainer page live trigger eval claims match results-live-2026-12-23.md (including hidden textarea)",
        f"stale={payload_page_hits[:10]}",
    )
    current_state_docs = (
        "README.md",
        "README.payload.md",
        "HANDOVER.md",
        "RATING.md",
        "RATING-EVIDENCE.md",
        "pages/skills-pipeline.html",
        "evals/README.md",
        "memory-bank/projectbrief.md",
        "memory-bank/master-plan.md",
        "memory-bank/techContext.md",
        "memory-bank/activeContext.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/plan.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/tickets.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/risks.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/verification.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/zip-2026-12-23.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/live/summary.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/e2e/ledgerly-summary.md",
    )
    current_stale_hits: List[str] = []
    for rel in current_state_docs:
        for problem in stale_current_claim_problems(read_file(ROOT / rel)):
            current_stale_hits.append(f"{rel}:{problem}")
    c.check(
        not current_stale_hits,
        "current-state docs do not claim recorded A/B, external rating, release zip or Bash 3.2 work is parked/deferred",
        f"stale={current_stale_hits[:20]}",
    )
    rating_current_match = re.search(
        r"\*\*Current headline:\*\*\s*\*\*([0-9.]+)\s*/\s*100\s*\(([A-Z])\)",
        rating,
    )
    rated_commit_match = re.search(
        r"\*\*Rated commit:\*\*\s*`([0-9a-f]{40})`", rating
    )
    explainer = read_file(ROOT / "pages" / "skills-pipeline.html")
    page_rating_ok = bool(
        rating_current_match
        and rated_commit_match
        and f"{rating_current_match.group(1)}／100（{rating_current_match.group(2)}"
        in explainer
        and rated_commit_match.group(1) in explainer
        and "real-menu" in explainer
        and "32／32" in explainer
        and "49c3cc0" in explainer
        and "final frozen commit tree" in explainer
        and "D:/Github/skills-2026-12-23.zip.sha256" in explainer
        and "disable-model-invocation: true" in explainer
        and not stale_current_claim_problems(explainer)
    )
    c.check(
        page_rating_ok,
        "explainer page current rating and round-5 evidence match RATING.md",
        f"rating={bool(rating_current_match)} commit={bool(rated_commit_match)} page_ok={page_rating_ok}",
    )
    snapshot_files = (
        "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/live/summary.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/runtime-2026-12-23.md",
        "memory-bank/plans/2026-12-23-real-project-a-grade/evidence/e2e/ledgerly-summary.md",
    )
    unmarked_snapshots = []
    for rel in snapshot_files:
        head = "\n".join(read_file(ROOT / rel).splitlines()[:12])
        if not re.search(r"historical\s+snapshot", head, re.IGNORECASE):
            unmarked_snapshots.append(rel)
    c.check(
        not unmarked_snapshots,
        "older evidence summaries are marked as historical snapshots with current-evidence links",
        f"unmarked={unmarked_snapshots}",
    )
    current_stale_probes = (
        "Task-level A/B, live Codex/AntiGravity, remote CI/push, external fresh rating and rebuild of the release zip remain parked/deferred.",
        "Fresh Headline：85／100（B，high B，borderline A；信心 medium-high）。 評 2026-12-22 tree（commit 25a8f63）；task-level A/B 仍 parked。",
        "Task-level outcome A/B on Ledgerly copies and live Codex/AntiGravity runtime checks (parked, owner Wed; no A/B lift claim).",
        "- [ ] Task-level outcome A/B on Ledgerly copies (parked, owner Wed; live trigger eval recorded 2026-12-23; no lift claim).",
        "The rebuild of the release zip remains pending.",
        "Real Bash 3.2 | No Bash 3.2 runtime; Docker daemon unavailable | Static scan only | PARKED (runtime blocked)",
        "Docker Linux container remains parked and unavailable; no Docker runtime proof recorded.",
        "The external fresh rating remains deferred.",
    )
    allowed_current_probes = (
        "Historical snapshot: task-level A/B remains parked at this earlier date.",
        "New external fresh-context rating remains deferred.",
        "Round-3 final release zip build from the frozen final commit with sidecar checksum is kit-closure-owned.",
        "Bash 3.2.57 and Docker Linux proofs are recorded; macOS and remote CI parked.",
        "Historical snapshot: Docker daemon was unavailable before Docker Linux proof was recorded.",
    )
    c.check(
        all(bool(stale_current_claim_problems(probe)) for probe in current_stale_probes),
        "stale-claim fixtures flag parked/deferred A/B, rating, zip and Bash 3.2 claims",
        f"probes={[bool(stale_current_claim_problems(probe)) for probe in current_stale_probes]}",
    )
    c.check(
        not any(bool(stale_current_claim_problems(probe)) for probe in allowed_current_probes),
        "allowed historical, new-rating and round-3/sidecar wording is not flagged",
        f"allowed={[bool(stale_current_claim_problems(probe)) for probe in allowed_current_probes]}",
    )
    r3_negative_probes = (
        "A/B 為 summary-only／0.0 pp lift ceiling，stale current-state docs 正由 round-3 remediation 修正。",
        "**Round-3 remediation is in progress** after the 86.5/B report.",
        "A/B/harness artifacts remain summary-only at the current state.",
        "The final build is pending fresh final review at H and review append commit I.",
        "The final release zip will be built after fresh final review at H and review append I.",
        "Fresh final re-review is pending; sidecar absent.",
        "Final review append is pending after commit H.",
        "The final zip is pending review append I.",
        "Pending I: build the final archive.",
        "Commit H re-review completed.",
    )
    r3_allowed_probes = (
        "A/B/harness raw artifacts are preserved under evidence/live/artifacts/ (194 files, manifest/sha256, secret scan; limits recorded).",
        "Stale current-state docs were corrected in the current tree; the final review append is committed.",
        "The final release archive is built from this frozen commit tree; checksum/size/integrity/parity are in external sidecar D:/Github/skills-2026-12-23.zip.sha256; next step is a new external fresh-context rating.",
        "Historical record: round-3 remediation was in progress and A/B artifacts were summary-only at that earlier snapshot.",
        "Round-3 fixes are integrated and stale current-state docs are corrected in this frozen tree.",
    )
    c.check(
        all(bool(stale_current_claim_problems(probe)) for probe in r3_negative_probes),
        "stale-claim fixtures flag summary-only and pending final-review/commit-I wording",
        f"probes={[bool(stale_current_claim_problems(probe)) for probe in r3_negative_probes]}",
    )
    c.check(
        not any(bool(stale_current_claim_problems(probe)) for probe in r3_allowed_probes),
        "current preserved-artifacts/frozen-archive wording is not flagged",
        f"allowed={[bool(stale_current_claim_problems(probe)) for probe in r3_allowed_probes]}",
    )
    r4_negative_probes = (
        "historical note: the eval was recorded, but task-level A/B is still parked.",
        "The item remains deferred for future sessions.",
        "parked; multi-model follow-up planned.",
        "historical note: the live eval was recorded, but it never happened.",
        "historical note: the live eval was recorded, but it was never run.",
    )
    c.check(
        all(bool(stale_current_claim_problems(probe)) for probe in r4_negative_probes),
        "stale-claim fixtures flag historical/future-wrapped and planned-follow-up A/B claims",
        f"probes={[bool(stale_current_claim_problems(probe)) for probe in r4_negative_probes]}",
    )
    r5_negative_probes = (
        "Current external final rating headline：88.0／100（B）。",
        "Current final rating criteria：Workflow 14/15 → 86.5/100。",
        "Current recorded rating is 84.0/B.",
        "本輪 external final rating 已記錄 88.0/B。",
        "External fresh-context final rating：85／100（B）。",
        "Current external fresh-context verdict：85.5／100（B）at frozen tree K `ecff964`.",
        "Current recorded rating is 85.5/B.",
        "Current external fresh-context verdict：87.0／100（B）at frozen snapshot M `45fe1bc`.",
        "Current recorded rating remains 87.0/B at M `45fe1bc`.",
        "Current recorded rating is 85.0/B at P `aa19cf3`.",
        "Current external fresh-context verdict：87.0／100（B）at frozen commit R `cd6f05b`.",
        "Current recorded rating is 87.0/B at R `cd6f05b`.",
        "Current external fresh-context verdict：88.5／100（B）at frozen commit T `00655c0`.",
        "Current recorded rating is 88.5/B at T `00655c0`.",
        "Current external fresh-context verdict：86.0／100（B）at frozen commit W `8b0644e`.",
        "Current recorded rating is 86.0/B at W `8b0644e`.",
        "Current external fresh-context verdict：87.5／100（B）at frozen commit Z `7e3bfa3`.",
        "Current recorded rating is 87.5/B at Z `7e3bfa3`.",
    )
    r5_allowed_probes = (
        "Historical headlines: **88.0 / 100 (B)** on `eb5e88c`; prior ratings are historical.",
        "| K | 2026-12-23 final tree (eb5e88c; historical) | 88.0 |",
        "Current external fresh-context verdict：83.0／100（B）at frozen commit AB `ca02cf9`.",
        "Historical record: 88.5/B at T `00655c0`, 85.5/B at `ecff964` and 86.5/B at `4253dd7`.",
        "Prior external 87.5/B at Z `7e3bfa3`, 87.0/B at `45fe1bc` and 86.0/B at W `8b0644e` are historical.",
        "Current recorded rating is 83.0/B at AB `ca02cf9`.",
        "Recorded 87.0/B at R `cd6f05b` is historical.",
    )
    c.check(
        all(bool(stale_current_claim_problems(probe)) for probe in r5_negative_probes),
        "stale-rating fixtures flag old 84/85/85.5/86/86.5/87.5/88/88.5 and old K/M/P/R/T/W/Z current claims",
        f"probes={[bool(stale_current_claim_problems(probe)) for probe in r5_negative_probes]}",
    )
    c.check(
        not any(bool(stale_current_claim_problems(probe)) for probe in r5_allowed_probes),
        "historical rating sections and reports are not flagged as stale current claims",
        f"allowed={[bool(stale_current_claim_problems(probe)) for probe in r5_allowed_probes]}",
    )
    negative_probes = (
        "The live paid 3-trial eval is parked and was not performed.",
        "python scripts/eval_skills.py --live   # opt-in paid 3-trial run; parked by default",
        "The live run is not part of this payload's verification and was not performed in this increment.",
        "Live eval 與 remote CI 仍 parked，未宣稱 A／S。",
        "The live eval was recorded; it remains parked.",
        "The live paid 3-trial eval completed and remains parked.",
        "Historical note: the live eval was recorded; it was not performed.",
        "The live eval completed; the run never happened.",
        "historical note: the live eval was recorded, but it never happened.",
        "historical note: the live eval was recorded, but it never occurred.",
        "historical note: the live eval was recorded, but it was never run.",
        "historical note: the live eval was completed, but it was not run.",
    )
    c.check(
        all(bool(live_claim_problems(probe)) for probe in negative_probes),
        "stale-claim fixtures flag parked/not-performed live eval phrasings including mixed recorded prose",
        f"probes={[bool(live_claim_problems(probe)) for probe in negative_probes]}",
    )


# --------------------------------------------------------------------------
# real-project evidence (targeted 2026-12-23 validation gates)
# --------------------------------------------------------------------------

def _evidence_tokens_ok(path: Path, tokens: Sequence[str]) -> Tuple[bool, str]:
    if not path.is_file():
        return False, "missing file"
    text = read_file(path)
    missing = [token for token in tokens if token not in text]
    return not missing, f"missing={missing}"


def check_real_project(c: Checker, gate: Optional[str] = None) -> None:
    evidence = CURRENT_FEATURE / "evidence"
    live = evidence / "live"
    gates = REAL_PROJECT_GATES if gate is None else (gate,)

    convergence_path = CURRENT_FEATURE / "convergence.md"
    convergence = read_file(convergence_path)
    c.check(
        nonblank(convergence_path)
        and bool(
            re.search(
                r"(?m)^\s*\*{0,2}Status\*{0,2}\s*:\s*\*{0,2}\s*converged\b",
                convergence,
                re.IGNORECASE,
            )
        ),
        "R13 current plan convergence.md exists and records Status: converged",
        f"exists={convergence_path.is_file()}",
    )

    if "ledgerly" in gates:
        summary = evidence / "e2e" / "ledgerly-summary.md"
        ok, detail = _evidence_tokens_ok(
            summary,
            (
                "D:/Github/skills-e2e-project-2026-12-23",
                "4174309",
                "49c3cc0",
                "60 tests",
                "10 PASS",
                "48/48",
                "7 passed",
                "31 passed",
                "Manual: not performed",
            ),
        )
        c.check(
            nonblank(summary) and ok,
            "R1-R3/R5/R11 Ledgerly summary records baseline/final commits, 60 tests, 10 gates, static/outcome/bank counts and parked manual checks",
            detail,
        )
        evidence_files = (
            evidence / "e2e" / "ledgerly-plans" / "evidence" / "adoption-2026-12-23.md",
            evidence / "e2e" / "ledgerly-plans" / "evidence" / "recover-2026-12-23.md",
            evidence / "e2e" / "ledgerly-plans" / "evidence" / "verify-2026-12-23.md",
        )
        missing = [path.relative_to(ROOT).as_posix() for path in evidence_files if not nonblank(path)]
        c.check(
            not missing,
            "R1/R3/R5 Ledgerly adoption/recover/verify evidence files exist and are non-blank",
            f"missing={missing}",
        )
        plan_text = read_file(CURRENT_FEATURE / "plan.md")
        verification_text = read_file(CURRENT_FEATURE / "verification.md")
        c.check(
            "28/28 normalized-content parity" in plan_text
            and "pack 28/28" in verification_text
            and "no Ledgerly edits" in plan_text
            and "no Ledgerly edits" in verification_text,
            "R2/R5 plan and verification record pack parity and read-only Ledgerly scope",
        )

    if "runtime" in gates:
        bash32 = evidence / "bash32-2026-12-23.md"
        docker = evidence / "docker-2026-12-23.md"
        runtime = evidence / "runtime-2026-12-23.md"
        ok, detail = _evidence_tokens_ok(
            bash32,
            (
                "GNU bash, version 3.2.57",
                "COMBINED_N_OK exit=0",
                "53 passed, 0 failed",
                "50 passed, 0 failed",
                "66/66 checks passed, 0 failed",
            ),
        )
        c.check(
            nonblank(bash32) and ok,
            "R6 Bash 3.2.57 proof records syntax exit 0, installer 53/0, verification 50/0 and static 66/66",
            detail,
        )
        ok, detail = _evidence_tokens_ok(
            docker,
            (
                "Debian GNU/Linux 13",
                "5.2.37",
                "Python: 3.11.14",
                "6/6 OK",
                "50 passed, 0 failed",
            ),
        )
        c.check(
            nonblank(docker) and ok,
            "R6 Docker Linux proof records Debian 13/bash 5.2.37/Python 3.11.14, bash -n 6/6 and verification 50/0",
            detail,
        )
        c.check(
            nonblank(runtime) and "parked" in read_file(runtime).lower(),
            "R6 runtime evidence records macOS/remote CI/Codex/AntiGravity parked statuses",
        )

    if "evals" in gates:
        eval_py = SCRIPTS / "eval_skills.py"
        static = run([sys.executable, eval_py, "--static"], timeout=180)
        c.check(
            static.returncode == 0 and "66/66 checks passed, 0 failed" in static.stdout,
            "R7 eval_skills.py --static passes 66/66",
            detail_of(static),
        )
        outcome = run([sys.executable, eval_py, "--outcome"], timeout=180)
        c.check(
            outcome.returncode == 0 and "7 passed, 0 failed, 0 pending" in outcome.stdout,
            "R7 eval_skills.py --outcome passes 7/0/0",
            detail_of(outcome),
        )
        rerun = live / "results-live-2026-12-23-rerun.md"
        menu = live / "results-live-2026-12-23-realmodel.md"
        glm = live / "results-live-2026-12-23-realmodel-glm-5.4.md"
        glm_menu = live / "real-menu-glm-5.4-2026-12-23.md"
        ok_rerun, detail_rerun = _evidence_tokens_ok(
            rerun, ("deepseek-v4.1-flash", "Cases: 68", "0/204")
        )
        ok_menu, detail_menu = _evidence_tokens_ok(
            menu, ("deepseek-v4.1-flash", "Cases: 32", "0/96")
        )
        ok_glm, detail_glm = _evidence_tokens_ok(
            glm,
            (
                "opencode-go/glm-5.4",
                "Cases: 32",
                "0/96",
                "2/3 | none, none, memory-bank-management",
            ),
        )
        ok_glm_menu, detail_glm_menu = _evidence_tokens_ok(
            glm_menu, ("32/32 cases", "96/96 trials", "opencode-go/glm-5.4")
        )
        c.check(
            ok_rerun and ok_menu and ok_glm and ok_glm_menu,
            "R8 recorded live rerun 68 cases/204 trials, real-menu 32/32, GLM 32/32 with one false-positive and raw parity",
            f"{detail_rerun} {detail_menu} {detail_glm} {detail_glm_menu}",
        )
        raw_files = (
            live / "raw-live-2026-12-23.jsonl.gz",
            live / "raw-live-realmodel-2026-12-23.jsonl.gz",
            live / "raw-live-realmodel-glm-5.4-2026-12-23.jsonl.gz",
        )
        missing_raw = [path.name for path in raw_files if not nonblank(path)]
        c.check(
            not missing_raw,
            "R8 raw live JSONL gzip artifacts exist for rerun/DeepSeek/GLM runs",
            f"missing={missing_raw}",
        )

    if "harness_ab" in gates:
        harness = live / "harness-2026-12-23.md"
        ab = live / "ab-2026-12-23.md"
        artifacts = live / "artifacts"
        manifest = artifacts / "MANIFEST.md"
        ok_harness, detail_harness = _evidence_tokens_ok(
            harness,
            ("286", "294", "362", "370", "skill://grilling"),
        )
        c.check(
            nonblank(harness) and ok_harness,
            "R9 harness evidence records 286/294 parsed <skills>, 362/370 rendered bullets and skill://grilling",
            detail_harness,
        )
        ok_ab, detail_ab = _evidence_tokens_ok(
            ab, ("12 model runs total", "6/6", "0.0 pp", "194 files")
        )
        c.check(
            nonblank(ab) and ok_ab,
            "R10 task A/B evidence records 12 runs, 6/6 vs 6/6, 0.0 pp lift and 194 artifacts",
            detail_ab,
        )
        artifact_files = [path for path in artifacts.rglob("*") if path.is_file()] if artifacts.is_dir() else []
        artifact_strays = [
            path.name for path in artifact_files if path.name == "__pycache__" or path.suffix in {".pyc", ".pyo"}
        ]
        manifest_ok = (
            manifest.is_file()
            and hashlib.sha256(manifest.read_bytes()).hexdigest()
            == "8335ea2b606271ad7f440746e695153dd3089ac6375d38d1dbd370f7ac597afb"
        )
        c.check(
            len(artifact_files) == 194 and manifest_ok and not artifact_strays,
            "R9/R10 preserved live artifacts contain 194 files with recorded MANIFEST sha256 and no caches",
            f"files={len(artifact_files)} manifest_ok={manifest_ok} strays={artifact_strays[:5]}",
        )

    if "implement_spec_ui" in gates:
        report = evidence / "implement-spec-2026-12-23.md"
        impl_dir = evidence / "implement-spec"
        impl_manifest = impl_dir / "MANIFEST.md"
        ok_report, detail_report = _evidence_tokens_ok(
            report, ("44 tests", "46/46 checks passed", "no remote/push", "skipped")
        )
        c.check(
            nonblank(report) and ok_report,
            "R18 implement-spec report records 44 tests, 46/46 contract, skipped actions and no push",
            detail_report,
        )
        impl_files = [path for path in impl_dir.rglob("*") if path.is_file()] if impl_dir.is_dir() else []
        impl_bytes = sum(path.stat().st_size for path in impl_files)
        verification_text = read_file(CURRENT_FEATURE / "verification.md")
        c.check(
            len(impl_files) == 38
            and impl_bytes == 678598
            and impl_manifest.is_file()
            and hashlib.sha256(impl_manifest.read_bytes()).hexdigest()
            == "9c2bee77d73052d3a1b112b313ce769a9a5738b640fc2223720ef06b76313b2b"
            and "not production" in verification_text
            and "Manual: not performed" in verification_text,
            "R11/R18 implement-spec artifacts are 38 files/678,598 B; verification marks temp-only not production and manual UI parked",
            f"files={len(impl_files)} bytes={impl_bytes}",
        )

    if "review_ratings" in gates:
        review_chain = evidence / "kit-review-fresh.md"
        rater11 = evidence / "rater" / "raw-report-2026-12-23-final-verdict-6.md"
        rater10 = evidence / "rater" / "raw-report-2026-12-23-final-verdict-5.md"
        rater9 = evidence / "rater" / "raw-report-2026-12-23-final-verdict-4.md"
        review_text = read_file(review_chain)
        c.check(
            nonblank(review_chain)
            and "Two-axis review" in review_text
            and "Findings" in review_text
            and "Verdict" in review_text,
            "R13 review chain preserves two-axis review, findings and verdict appends",
        )
        rater_ok = (
            rater11.is_file()
            and rater11.stat().st_size == 24419
            and hashlib.sha256(rater11.read_bytes()).hexdigest()
            == "209049c55c9dc9eff2d18daa665f8f236b3666e48c73eae7115b51328b354453"
            and rater10.is_file()
            and rater10.stat().st_size == 33258
            and hashlib.sha256(rater10.read_bytes()).hexdigest()
            == "43875817cccc2665d85c117ea50c9d603a1fbd23b67af62fb5e75f0900da81ba"
            and rater9.is_file()
            and rater9.stat().st_size == 25711
            and hashlib.sha256(rater9.read_bytes()).hexdigest()
            == "d1f5da11efdcaa0b399a791ed811f98d191172bbf3e593161b4c360c1f971d2d"
        )
        rater_meta = (
            evidence / "rater" / "prompt-2026-12-23-final-verdict-6.md",
            evidence / "rater" / "metadata-2026-12-23-final-verdict-6.md",
            evidence / "rater" / "prompt-2026-12-23-final-verdict-5.md",
            evidence / "rater" / "metadata-2026-12-23-final-verdict-5.md",
            evidence / "rater" / "prompt-2026-12-23-final-verdict-4.md",
            evidence / "rater" / "metadata-2026-12-23-final-verdict-4.md",
        )
        c.check(
            rater_ok and all(nonblank(path) for path in rater_meta),
            "R13/R16 rater-11 and historical rater-10/rater-9 raw/prompt/metadata artifacts match recorded sizes and SHA-256",
        )
        rating_text = read_file(ROOT / "RATING.md")
        rating_low = rating_text.lower()
        c.check(
            all(
                token in rating_text
                for token in (
                    "83.0",
                    "ca02cf9",
                    "209049c5",
                    "87.5",
                    "7e3bfa",
                    "43875817",
                    "86.0",
                    "8b0644e4",
                    "d1f5da11",
                )
            )
            and "no grade a claim" in rating_low,
            "R16 RATING records current 83.0/B at AB, historical 87.5/B at Z and 86.0/B at W, and no Grade A claim",
        )
        plan_text = read_file(CURRENT_FEATURE / "plan.md")
        verification_text = read_file(CURRENT_FEATURE / "verification.md")
        c.check(
            "83.0" in plan_text
            and "ca02cf9" in plan_text
            and "87.5" in plan_text
            and "7e3bfa" in plan_text
            and "no grade a claim" in (plan_text + verification_text).lower()
            and "next external" in (plan_text + verification_text).lower(),
            "R13/R16 plan/verification state current 83.0/B at AB, historical 87.5/B at Z and next-rating boundary without claiming A",
        )

    if "archive" in gates:
        zip_evidence = evidence / "zip-2026-12-23.md"
        ok_zip, detail_zip = _evidence_tokens_ok(
            zip_evidence,
            (
                "D:/Github/skills-2026-12-23.zip.sha256",
                "external sidecar",
                "ca02cf9209097beda0d08ddb42d4dd7b6764f48a",
                "old archive numbers are historical only",
            ),
        )
        c.check(
            nonblank(zip_evidence) and ok_zip,
            "R15 archive evidence records external sidecar, AB source and historical-only old archive numbers",
            detail_zip,
        )
        archive_docs = (
            "HANDOVER.md",
            "RATING-EVIDENCE.md",
            "memory-bank/activeContext.md",
            "memory-bank/plans/2026-12-23-real-project-a-grade/plan.md",
            "memory-bank/plans/2026-12-23-real-project-a-grade/verification.md",
            "memory-bank/plans/2026-12-23-real-project-a-grade/risks.md",
        )
        archive_problems: List[str] = []
        for rel in archive_docs:
            text = read_file(ROOT / rel)
            if "D:/Github/skills-2026-12-23.zip.sha256" not in text:
                archive_problems.append(f"{rel}: missing sidecar")
            if stale_archive_claim_problems(text):
                archive_problems.append(f"{rel}: concrete archive metadata")
        c.check(
            not archive_problems,
            "R15 current docs point to external sidecar and avoid concrete current archive hashes/sizes/counts",
            f"problems={archive_problems}",
        )

    if "remote_ci" in gates:
        workflow = read_file(ROOT / ".github" / "workflows" / "verify.yml")
        c.check(
            all(
                token in workflow
                for token in ("ubuntu-latest", "macos-latest", "windows-latest", "verify.py")
            ),
            "R17 CI workflow declares ubuntu/macos/windows matrix and verify.py",
        )
        plan_text = read_file(CURRENT_FEATURE / "plan.md")
        verification_text = read_file(CURRENT_FEATURE / "verification.md")
        c.check(
            "remote ci" in plan_text.lower()
            and "parked" in plan_text.lower()
            and "| R17 |" in verification_text
            and "parked" in verification_text.lower()
            and "no push" in plan_text.lower(),
            "R17 remote CI/push remains explicitly parked with no push claim",
        )


# --------------------------------------------------------------------------
# closure
# --------------------------------------------------------------------------

def _feature_date(feature: Path) -> str:
    match = re.match(r"^(\d{4}-\d{2}-\d{2})-", feature.name)
    return match.group(1) if match else EXPECTED_DATE


def check_closure(c: Checker) -> None:
    feature_date = _feature_date(CURRENT_FEATURE)
    convergence_path = CURRENT_FEATURE / "convergence.md"
    convergence = read_file(convergence_path)
    if convergence_path.is_file():
        c.check(nonblank(convergence_path), "current plan convergence.md exists and is non-blank")
        c.check(
            bool(
                re.search(
                    r"(?m)^\s*\*{0,2}Status\*{0,2}\s*:\s*\*{0,2}\s*converged\b",
                    convergence,
                    re.IGNORECASE,
                )
            ),
            "convergence.md records Status: converged",
        )
    else:
        c.check(
            False,
            "current plan convergence.md exists and records Status: converged",
            "missing convergence.md",
        )
    plan_text = read_file(CURRENT_FEATURE / "plan.md")
    c.check(
        f"**Feature:** {CURRENT_FEATURE.name}" in plan_text
        and f"**Date:** {feature_date}" in plan_text,
        "current plan plan.md records feature and date",
    )

    verification_path = CURRENT_FEATURE / "verification.md"
    verification = read_file(verification_path)
    c.check(nonblank(verification_path), "current plan verification.md exists and is non-blank")
    c.check(
        "Traceability" in verification and "| R1 |" in verification,
        "verification.md contains the traceability table",
    )
    c.check(
        not re.search(r"(?m)^\s*-\s*\[\s\]", verification),
        "verification.md has no unchecked acceptance items",
    )
    pending_lines = [
        line
        for line in verification.splitlines()
        if "|" in line and re.search(r"\bpending\b", line, re.IGNORECASE)
    ]
    status_pending = bool(
        re.search(r"Status:\s*pending|pending\s*\(", verification, re.IGNORECASE)
    )
    c.check(
        not pending_lines and not status_pending,
        "verification.md has no pending requirement rows or status",
        f"pending rows={len(pending_lines)}",
    )
    c.check(
        not TEMPLATE_HEADER_RE.search(verification),
        "verification.md has no template header placeholders",
    )
    table_problems = verification_table_problems(verification)
    c.check(
        not table_problems,
        "verification.md rows have non-empty evidence and no pending/unchecked status",
        f"problems={table_problems[:10]}",
    )

    session = read_file(ROOT / "memory-bank" / "SESSION.md")
    entries = session_entries(session)
    archive_session = read_file(
        ROOT / "memory-bank" / "archive" / "sessions-2026.md"
    )
    historical_entries = entries + session_entries(archive_session)
    entry_found = False
    verified_found = False
    for heading, segment in historical_entries:
        if feature_date not in heading:
            continue
        entry_found = True
        if verified_has_command_and_result(session_verified_field(segment)):
            verified_found = True
    c.check(
        entry_found,
        f"SESSION or archive has a {feature_date} entry",
    )
    c.check(
        verified_found,
        f"SESSION {feature_date} entry has a Verified command and result",
    )
    latest_heading, latest_segment = entries[-1] if entries else ("", "")
    latest_verified = session_verified_field(latest_segment)
    c.check(
        bool(re.search(r"\d{4}-\d{2}-\d{2}", latest_heading)),
        "SESSION.md latest entry heading is dated",
        f"heading={latest_heading}",
    )
    c.check(
        verified_has_command_and_result(latest_verified),
        "SESSION.md latest entry Verified includes a command and result",
        f"latest={latest_heading}; verified={(latest_verified or '')[:120]}",
    )
    c.check(
        nonblank(ROOT / "memory-bank" / "logs" / f"{feature_date}.md"),
        f"memory-bank/logs/{feature_date}.md exists and is non-blank",
    )
    rating_path = CURRENT_FEATURE / f"rating-{feature_date}.md"
    rater_reports = (
        sorted((CURRENT_FEATURE / "evidence" / "rater").glob("raw-report-*.md"))
        if (CURRENT_FEATURE / "evidence" / "rater").is_dir()
        else []
    )
    c.check(
        nonblank(rating_path) or any(nonblank(path) for path in rater_reports),
        f"current plan has recorded rating evidence (rating-{feature_date}.md or raw rater report)",
    )


# --------------------------------------------------------------------------
# default: evals + current feature gates
# --------------------------------------------------------------------------

CATEGORY_FUNCS = {
    "installer": check_installer,
    "verification": check_verification,
    "ci": check_ci,
    "supply-chain": check_supply_chain,
    "bundle": check_bundle,
    "context": check_context,
    "mechanisms": check_mechanisms,
    "docs": check_docs,
    "closure": check_closure,
    "real-project": check_real_project,
}


def run_category(name: str, c: Checker, gate: Optional[str] = None) -> None:
    try:
        if name == "real-project":
            check_real_project(c, gate)
        else:
            CATEGORY_FUNCS[name](c)
    except Exception as exc:
        c.bad(f"{name} category crashed", repr(exc))


def check_evals(c: Checker) -> None:
    eval_py = SCRIPTS / "eval_skills.py"
    if not eval_py.is_file():
        c.bad("eval_skills.py --static", "scripts/eval_skills.py missing")
        c.bad("eval_skills.py --outcome", "scripts/eval_skills.py missing")
        return
    result = run([sys.executable, eval_py, "--static"], timeout=180)
    c.check(result.returncode == 0, "eval_skills.py --static", detail_of(result))
    result = run([sys.executable, eval_py, "--outcome"], timeout=180)
    c.check(result.returncode == 0, "eval_skills.py --outcome", detail_of(result))


def check_current_feature_gates(c: Checker) -> None:
    runner = SCRIPTS / "verify_feature.py"
    features_path = CURRENT_FEATURE / "features.json"
    if not runner.is_file():
        c.bad("current feature gates", "scripts/verify_feature.py missing")
        return
    if not features_path.is_file():
        c.bad("current feature gates", f"missing {features_path}")
        return
    result = run([sys.executable, runner, CURRENT_FEATURE], timeout=600)
    lines = [
        line
        for line in result.stdout.splitlines()
        if line.startswith("PASS  ") or line.startswith("FAIL  ")
    ]
    if not lines:
        c.bad("current feature gates", detail_of(result))
        return
    for line in lines:
        tokens = line.split()
        status = tokens[0]
        rest = " ".join(tokens[1:])
        if status == "PASS":
            c.ok(f"feature gate {rest}")
        else:
            c.bad(f"feature gate {rest}")
    if result.returncode != 0 and not any(line.startswith("FAIL") for line in lines):
        c.bad("current feature gates exit non-zero", detail_of(result))


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Portable verification sensor for the skills kit (standard library only)."
    )
    parser.add_argument(
        "--check",
        choices=CATEGORIES,
        default=None,
        help="Run one category without evals or current feature gates.",
    )
    parser.add_argument(
        "--gate",
        choices=REAL_PROJECT_GATES,
        default=None,
        help="With --check real-project, run one targeted evidence gate.",
    )
    parser.add_argument(
        "--no-features",
        action="store_true",
        help="Skip the current plan's features.json gates in the default run.",
    )
    args = parser.parse_args(argv)
    if args.gate and args.check != "real-project":
        parser.error("--gate requires --check real-project")

    c = Checker()
    if args.check:
        run_category(args.check, c, args.gate)
    else:
        for name in CATEGORIES:
            run_category(name, c)
        check_evals(c)
        if not args.no_features:
            check_current_feature_gates(c)

    print(f"\n{c.passed} passed, {c.failed} failed")
    return 0 if c.failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
