#!/usr/bin/env python3
"""Documentation and prose-lint checks for the skills-kit verifier.

Standard library only, Python >= 3.9, offline.
"""
from __future__ import annotations

import hashlib
import re
from pathlib import Path
from typing import List, Optional, Set, Tuple

if __package__:
    from .verify_core import (
        EXPECTED_DATE,
        MARKDOWN_LINK_RE,
        PLANS,
        ROOT,
        TARGET_TERMS,
        TEMPLATE_NAMES,
        Checker,
        _UV,
        load_json,
        nonblank,
        read_file,
        stale_archive_claim_problems,
        strip_code_blocks,
    )
    from .check_docs_claims import evaluate as docs_claims_evaluate
else:
    from verify_core import (
        EXPECTED_DATE,
        MARKDOWN_LINK_RE,
        PLANS,
        ROOT,
        TARGET_TERMS,
        TEMPLATE_NAMES,
        Checker,
        _UV,
        load_json,
        nonblank,
        read_file,
        stale_archive_claim_problems,
        strip_code_blocks,
    )
    from check_docs_claims import evaluate as docs_claims_evaluate

RESEARCH_FEATURE = PLANS / "2026-12-22-mega-improvement"
OLD_FEATURE = PLANS / "2026-11-30-skill-pipeline"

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

def check_docs(c: Checker) -> None:
    for claim_name, detail in docs_claims_evaluate():
        c.check(not detail, f"docs-claims: {claim_name}", detail)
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
        "RATING and history docs retain historical 87.5/B at Z 7e3bfa3 with rater-10 raw report sha prefix 43875817",
        f"missing={historical_rater10_problems}",
    )
    historical_rater9_docs = (
        "RATING.md",
        "RATING-EVIDENCE.md",
        "docs/rating-history.md",
        "docs/evidence-history.md",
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
        "RATING and history docs retain historical 86.0/B at W 8b0644e4 with rater-9 raw report sha prefix d1f5da11",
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
        and "10 current" in session_index
        and "23 archived" in session_index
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
