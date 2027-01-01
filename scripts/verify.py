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

if __package__:
    from .verify_core import (
        CURRENT_FEATURE,
        EXPECTED_DATE,
        MARKDOWN_LINK_RE,
        REAL_PROJECT_GATES,
        ROOT,
        SCRIPTS,
        TARGET_TERMS,
        TEMPLATE_NAMES,
        Checker,
        _UV,
        detail_of,
        load_json,
        nonblank,
        read_file,
        run,
        strip_code_blocks,
    )
    from .verify_docs import check_docs
    from .verify_real_project import check_real_project
else:
    from verify_core import (
        CURRENT_FEATURE,
        EXPECTED_DATE,
        MARKDOWN_LINK_RE,
        REAL_PROJECT_GATES,
        ROOT,
        SCRIPTS,
        TARGET_TERMS,
        TEMPLATE_NAMES,
        Checker,
        _UV,
        detail_of,
        load_json,
        nonblank,
        read_file,
        run,
        strip_code_blocks,
    )
    from verify_docs import check_docs
    from verify_real_project import check_real_project

ROOT_SKILL_NAMES: Tuple[str, ...] = (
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
    "easyeda-api",
    "easyeda-format",
    "easyeda-agent",
    "pcb-layout-design",
)

PACK_SKILL_NAMES: Tuple[str, ...] = (
    "wed-mode",
    "setup-wed-skills",
    "reflect-wed-skills",
    "meditate-wed-skills",
    "diagnosing-wed-skills",
    "explain-wed-skills",
    "jev-decision-gate",
)

PACK_DIR = ROOT / "packs" / "wed-mode"
PACK_SKILLS_DIR = PACK_DIR / "skills"
PACK_OVERRIDES = PACK_DIR / "overrides" / "descriptions.json"
SKILL_NAMES: Tuple[str, ...] = ROOT_SKILL_NAMES + PACK_SKILL_NAMES
ROOT_SKILL_COUNT = len(ROOT_SKILL_NAMES)
PACK_SKILL_COUNT = len(PACK_SKILL_NAMES)
TOTAL_SKILL_COUNT = len(SKILL_NAMES)
COMMAND_COUNT = 12
TOTAL_DESCRIPTION_LIMIT = 7000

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
    "easyeda",
    "wed",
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

CURRENT_IDS = tuple(f"F{i}" for i in range(1, 12))

PY_FILES = (
    "install.py",
    "scripts/verify.py",
    "scripts/verify_core.py",
    "scripts/verify_docs.py",
    "scripts/verify_real_project.py",
    "scripts/check_docs_claims.py",
    "scripts/context_budget.py",
    "scripts/verify_feature.py",
    "scripts/validate_memory_bank.py",
    "scripts/eval_jev_shadow.py",
    "scripts/eval_regressions.py",
    "scripts/wed_config.py",
    "scripts/wed_bootstrap.py",
)

FORBIDDEN_INSTALL_RE = re.compile(r"\bnpx\b|(?<![-\w])skills\.sh")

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

INTERNAL_MODULES = {"verify_core", "verify_docs", "verify_real_project", "check_docs_claims", "context_budget"}


PLACEHOLDER_TOKEN_RE = re.compile(r"[<>*{}]|YYYY|X{2,}")
KIT_REF_DIRS = ("scripts", "templates", "evals", "overrides")
# Upstream snapshot references that point at the upstream repository root, not the
# bundled skill folder (documented exception; the snapshot must stay verbatim).
UPSTREAM_REF_ALLOWLIST = {
    ("easyeda-agent", "scripts/pack-skill.py"),
}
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


def split_frontmatter(text: str) -> Tuple[Optional[str], str]:
    if not text.startswith("---"):
        return None, text
    end = text.find("\n---", 3)
    if end == -1:
        return None, text
    return text[3:end], text[end + 4 :].lstrip("\n")


def resolve_kit_ref(token: str, base: Optional[Path] = None) -> Optional[bool]:
    token = token.strip().strip(".,;:")
    if not token or " " in token or PLACEHOLDER_TOKEN_RE.search(token):
        return None
    if token.startswith("/"):
        name = token.lstrip("/")
        if name in SKILL_NAMES:
            return skill_md(name).is_file()
        return None
    if token in SKILL_NAMES:
        return skill_md(token).is_file()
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
        r"(?<![A-Za-z0-9_/-])(?:" + "|".join(KIT_REF_DIRS) + r")/[A-Za-z0-9_.\-/]+", text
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


def pack_skills() -> List[str]:
    if not PACK_SKILLS_DIR.is_dir():
        return []
    return sorted(
        path.parent.name
        for path in PACK_SKILLS_DIR.glob("*/SKILL.md")
        if path.is_file()
    )


def all_skills() -> List[str]:
    return bundled_skills() + pack_skills()


def skill_dir(name: str) -> Path:
    if name in PACK_SKILL_NAMES:
        return PACK_SKILLS_DIR / name
    return ROOT / name


def skill_md(name: str) -> Path:
    return skill_dir(name) / "SKILL.md"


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
        if path.drive:
            return f"/{drive}{rest}"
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
            and len(listed) == TOTAL_SKILL_COUNT
            and set(listed) == set(SKILL_NAMES)
        )
        c.check(
            dry_ok,
            f"install.py dry-run lists {TOTAL_SKILL_COUNT} skills",
            detail_of(result),
        )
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
            skill_count(home / ".omp" / "agent" / "skills") == TOTAL_SKILL_COUNT
            and md_count(home / ".omp" / "agent" / "commands") == COMMAND_COUNT,
            f"omp target installs {TOTAL_SKILL_COUNT} skills and {COMMAND_COUNT} commands",
        )
        c.check(
            skill_count(home / ".claude" / "skills") == TOTAL_SKILL_COUNT
            and md_count(home / ".claude" / "commands") == COMMAND_COUNT,
            f"claude target installs {TOTAL_SKILL_COUNT} skills and {COMMAND_COUNT} commands",
        )
        c.check(
            skill_count(home / ".agents" / "skills")
            == TOTAL_SKILL_COUNT + COMMAND_COUNT,
            f"codex target installs {TOTAL_SKILL_COUNT} skills plus {COMMAND_COUNT} command wrappers",
        )
        c.check(
            skill_count(home / ".gemini" / "config" / "skills")
            == TOTAL_SKILL_COUNT + COMMAND_COUNT,
            f"antigravity target installs {TOTAL_SKILL_COUNT} skills plus {COMMAND_COUNT} command wrappers",
        )
        c.check(
            skill_count(project / ".agents" / "skills")
            == TOTAL_SKILL_COUNT + COMMAND_COUNT
            and md_count(project / ".agents" / "commands") == COMMAND_COUNT,
            f"project target installs {TOTAL_SKILL_COUNT} skills, {COMMAND_COUNT} wrappers and {COMMAND_COUNT} raw commands",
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
            and skill_count(dest) == TOTAL_SKILL_COUNT + COMMAND_COUNT
            and md_count(work / ".agents" / "commands") == COMMAND_COUNT,
            "installer handles paths with spaces for --dest and project commands",
            detail_of(result),
        )
        c.check(
            md_count(extra) == COMMAND_COUNT,
            f"installer --commands copies {COMMAND_COUNT} commands to a spaced directory",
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
            and skill_count(home / ".omp" / "agent" / "skills") == TOTAL_SKILL_COUNT
            and md_count(home / ".omp" / "agent" / "commands") == COMMAND_COUNT,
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
            and skill_count(dest) == TOTAL_SKILL_COUNT + COMMAND_COUNT
            and md_count(commands) == COMMAND_COUNT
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
            result.returncode == 0
            and skill_count(dest) == TOTAL_SKILL_COUNT + COMMAND_COUNT,
            "install.py allows --dest subdirectory under actual OS home",
            detail_of(result),
        )
        c.check(
            result.returncode == 0 and md_count(commands) == COMMAND_COUNT,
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
            and len(command_src) == COMMAND_COUNT
            and commands_out == command_src,
            f"payload includes all templates and {COMMAND_COUNT} commands",
        )
        agents_commands_out = sorted(
            path.name for path in (payload / ".agents" / "commands").glob("*.md")
        )
        c.check(
            agents_commands_out == command_src
            and len(agents_commands_out) == COMMAND_COUNT,
            f"payload includes {COMMAND_COUNT} commands in .opencode/commands and .agents/commands",
            f"agents_commands={agents_commands_out}",
        )

        required_scripts = (
            "verify_feature.py",
            "verify-feature.sh",
            "find_python.sh",
            "validate_memory_bank.py",
        )
        optional_scripts = (
            "eval_skills.py",
            "eval-skills.sh",
            "new_verification_skill.py",
            "eval_jev_shadow.py",
            "eval_regressions.py",
            "wed_bootstrap.py",
            "wed_config.py",
        )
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

        eval_data_files = [
            path.name
            for path in (ROOT / "evals").iterdir()
            if path.is_file() and not path.name.startswith("results-")
        ]
        eval_result_docs = [
            path.name
            for path in (ROOT / "evals").iterdir()
            if path.is_file() and path.name.startswith("results-")
        ]
        c.check(
            bool(eval_data_files)
            and all((payload / "evals" / name).is_file() for name in eval_data_files)
            and not any((payload / "evals" / name).exists() for name in eval_result_docs),
            "payload includes eval cases/outcome data and excludes recorded result documents",
            f"missing={[n for n in eval_data_files if not (payload / 'evals' / n).is_file()]} "
            f"leaked={[n for n in eval_result_docs if (payload / 'evals' / n).exists()]}",
        )

        payload_skills = [
            path.parent.name for path in (payload / ".agents" / "skills").glob("*/SKILL.md")
        ]
        c.check(
            len(payload_skills) == TOTAL_SKILL_COUNT
            and set(payload_skills) == set(SKILL_NAMES),
            f"payload includes {TOTAL_SKILL_COUNT} bundled skill folders",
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
            f"install.py --target project --payload keeps .agents/skills to the {TOTAL_SKILL_COUNT} bundled skills",
            f"exit={result.returncode} skills={len(payload_skill_dirs)} {payload_skill_dirs}",
        )
        c.check(
            len(source_commands) == COMMAND_COUNT
            and opencode_commands == source_commands
            and agents_commands == source_commands,
            f"project payload contains {COMMAND_COUNT} commands in .opencode/commands and .agents/commands",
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
                and bool(re.search(r"\b(\d+)/\1 checks passed, 0 failed\b", result.stdout)),
                "project payload eval_skills.py --static passes all checks",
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
                and skill_count(payload / ".agents" / "skills") == TOTAL_SKILL_COUNT + 1,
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
                and bool(re.search(r"\b(\d+)/\1 checks passed, 0 failed\b", result.stdout)),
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
                and skill_count(payload / ".agents" / "skills") == TOTAL_SKILL_COUNT + 2,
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
                and bool(re.search(r"\b(\d+)/\1 checks passed, 0 failed\b", result.stdout)),
                "payload eval_skills.py --static excludes multi-hyphen verify-* skills",
                detail_of(result),
            )
        else:
            c.bad(
                "project payload eval_skills.py --static passes all checks",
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
            and skill_count(payload / ".agents" / "skills") == TOTAL_SKILL_COUNT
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
        pack_overrides = {}
    else:
        skills_dir = dest
        shutil.copytree(ROOT / "overrides", dest / "overrides")
        pack_data, _ = load_json(PACK_OVERRIDES)
        pack_overrides = pack_data if isinstance(pack_data, dict) else {}
        pack_root = dest / "packs" / "wed-mode"
        pack_root.mkdir(parents=True, exist_ok=True)
        shutil.copy2(
            ROOT / "packs" / "wed-mode" / "pack.json",
            pack_root / "pack.json",
        )
        (pack_root / "overrides").mkdir(parents=True, exist_ok=True)
        (pack_root / "overrides" / "descriptions.json").write_text(
            json.dumps(pack_overrides, ensure_ascii=False), encoding="utf-8"
        )
    for name in SKILL_NAMES:
        target_root = skills_dir
        if layout == "repo" and name in PACK_SKILL_NAMES:
            target_root = dest / "packs" / "wed-mode" / "skills"
        target = target_root / name
        target.mkdir(parents=True, exist_ok=True)
        description = (
            pack_overrides.get(name)
            if layout == "repo" and name in PACK_SKILL_NAMES
            else overrides.get(name)
        ) or "Do not use for unknown work. 廣東話：測試"
        scalar = json.dumps(description, ensure_ascii=False)
        (target / "SKILL.md").write_text(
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
            if module in INTERNAL_MODULES:
                continue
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
        "evals/cases.json trigger skill set matches the 28 bundled skills",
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
            and bool(re.search(r"\b(\d+)/\1 checks passed, 0 failed\b", result.stdout)),
            "static eval fixture baseline passes all checks",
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
                "fixture description " + ("x" * 900)
                + " Do not use for unknown tasks. 廣東話：測試"
            )
            overrides_path = case_dir / "overrides" / "descriptions.json"
            overrides = json.loads(overrides_path.read_text(encoding="utf-8"))
            for skill in ("grilling", "tdd", "domain-modeling"):
                set_description(case_dir / skill, desc)
                overrides[skill] = desc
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

    pcb_eval = ROOT / "evals" / "eval-pcb-numbers.sh"
    bash = shutil.which("bash")
    if bash:
        env = os.environ.copy()
        env["PYTHON"] = sys.executable
        result = run(
            [bash, bash_visible_path(bash, pcb_eval)],
            timeout=120,
            env=env,
        )
        c.check(
            result.returncode == 0 and "0 failed" in result.stdout,
            "PCB numbers and placement eval passes",
            detail_of(result),
        )
    else:
        c.bad("PCB numbers and placement eval passes", "bash not available")
    result = run(
        [sys.executable, "-m", "unittest", "discover", "-s", "evals/pcb_v5", "-p", "test_*.py"],
        timeout=120,
    )
    c.check(result.returncode == 0, "PCB v5 offline unit suite passes", detail_of(result))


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
        mapped == set(ROOT_SKILL_NAMES) and "obra/superpowers" not in repos,
        "sources.json covers exactly the 21 upstream skills and excludes superpowers",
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
        locked_skill_names == set(ROOT_SKILL_NAMES),
        "sources.lock.json skill names match the 21 upstream skills",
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
                    and "sources.lock.json skill names match the 21 upstream skills"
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
        overrides_ok and override_keys == set(ROOT_SKILL_NAMES),
        "overrides/descriptions.json covers all 21 upstream skills",
        override_error or f"keys={len(override_keys)}",
    )

    pack_overrides, pack_override_error = load_json(PACK_OVERRIDES)
    pack_override_keys: Set[str] = set()
    pack_overrides_ok = isinstance(pack_overrides, dict)
    if pack_overrides_ok:
        for key, value in pack_overrides.items():
            if isinstance(key, str) and key.startswith(("_", "$")):
                continue
            if not isinstance(key, str) or not isinstance(value, str) or not value.strip():
                pack_overrides_ok = False
                continue
            pack_override_keys.add(key)
    c.check(
        pack_overrides_ok and pack_override_keys == set(PACK_SKILL_NAMES),
        "pack overrides/descriptions.json covers all 7 wed-mode pack skills",
        pack_override_error or f"keys={len(pack_override_keys)}",
    )

    missing_license = [
        name
        for name in SKILL_NAMES
        if not nonblank(skill_dir(name) / "LICENSE")
    ]
    c.check(
        not missing_license,
        "per-skill LICENSE exists for all 28 bundled skills",
        ", ".join(missing_license[:4]),
    )
    missing_openai = [
        name
        for name in SKILL_NAMES
        if not nonblank(skill_dir(name) / "agents" / "openai.yaml")
    ]
    c.check(
        not missing_openai,
        "agents/openai.yaml exists for all 28 bundled skills",
        ", ".join(missing_openai[:4]),
    )

    changelog = read_file(ROOT / "CHANGELOG.md")
    c.check(
        bool(re.search(r"(?m)^#+\s*.*0\.5\.0", changelog)),
        "CHANGELOG.md records version 0.5.0",
    )

    plugin, plugin_error = load_json(ROOT / ".claude-plugin" / "plugin.json")
    c.check(
        isinstance(plugin, dict) and plugin.get("version") == "0.5.0",
        "Claude plugin manifest version is 0.5.0",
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
        path = skill_md(name)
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


def manifest_pack_names(text: str) -> List[str]:
    names: List[str] = []
    in_pack = False
    for line in text.splitlines():
        if line.startswith("## wed-mode pack"):
            in_pack = True
            continue
        if in_pack and line.startswith("## "):
            break
        if not in_pack or not line.startswith("| `"):
            continue
        first_cell = line.strip().strip("|").split("|")[0]
        match = re.search(r"`([^`]+)`", first_cell)
        if match:
            names.append(match.group(1))
    return names


def check_bundle(c: Checker) -> None:
    names = bundled_skills()
    pack_names = pack_skills()
    c.check(
        len(names) == ROOT_SKILL_COUNT and set(names) == set(ROOT_SKILL_NAMES),
        "root bundled skill folders are exactly the 21 expected SKILL.md files",
        f"found {len(names)}: extra={sorted(set(names) - set(ROOT_SKILL_NAMES))} missing={sorted(set(ROOT_SKILL_NAMES) - set(names))}",
    )
    c.check(
        len(pack_names) == PACK_SKILL_COUNT
        and set(pack_names) == set(PACK_SKILL_NAMES),
        "wed-mode pack has exactly the 7 expected SKILL.md files",
        f"found {len(pack_names)}: extra={sorted(set(pack_names) - set(PACK_SKILL_NAMES))} missing={sorted(set(PACK_SKILL_NAMES) - set(pack_names))}",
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
    pack_rows = manifest_pack_names(manifest)
    c.check(
        rows == ROOT_SKILL_COUNT and rows == len(names),
        "MANIFEST.md lists 21 upstream skill rows",
        f"rows={rows} bundled={len(names)}",
    )
    c.check(
        sorted(manifest_names) == sorted(ROOT_SKILL_NAMES),
        "MANIFEST.md skill names match the 21 upstream skills",
        f"found={manifest_names}",
    )
    c.check(
        sorted(pack_rows) == sorted(PACK_SKILL_NAMES),
        "MANIFEST.md wed-mode pack table lists the 7 pack skills",
        f"found={pack_rows}",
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
                and "MANIFEST.md skill names match the 21 upstream skills" in result.stdout,
                "bundle check rejects renamed MANIFEST skill in temp copy",
                detail_of(result),
            )
    c.check(
        bool(re.search(r"21\s+(?:bundled\s+)?skills", manifest))
        and bool(re.search(r"28\s+(?:total\s+)?skills|7\s+pack\s+skills", manifest)),
        "MANIFEST.md names the 21 upstream and 28 total / 7 pack skill counts",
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
            and len(listed) == TOTAL_SKILL_COUNT
            and set(listed) == set(SKILL_NAMES)
            and "writing-plans" not in listed,
            f"installer dry-run lists the {TOTAL_SKILL_COUNT} bundled skills only",
            detail_of(result),
        )

    budget = description_budget()
    c.check(
        budget <= TOTAL_DESCRIPTION_LIMIT,
        f"skill description budget is {budget}/{TOTAL_DESCRIPTION_LIMIT} chars",
    )

    pipeline = read_file(ROOT / "PIPELINE.md")
    c.check(
        bool(re.search(r"Recover.*Discover.*Define.*Plan.*Build.*Verify.*Learn", pipeline)),
        "PIPELINE.md uses the seven stage names",
    )
    readme = read_file(ROOT / "README.md")
    c.check(
        bool(re.search(r"28\s+skills", readme)),
        "README.md names the 28-skill count",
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
        "all 12 command files exist in .opencode/commands",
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
        "all 12 commands have frontmatter description and non-empty body",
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
        skill_path = skill_md(skill_name)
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
            if (skill_name, problem) in UPSTREAM_REF_ALLOWLIST:
                continue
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
        "all 28 SKILL.md kit template/script/skill references resolve",
        f"missing={skill_ref_problems[:10]}",
    )
    c.check(
        not skill_link_problems,
        "all relative Markdown links in 28 SKILL.md files resolve",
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

    check_wed_mode(c)


def check_wed_mode(c: Checker) -> None:
    pack_manifest, pack_error = load_json(PACK_DIR / "pack.json")
    c.check(
        isinstance(pack_manifest, dict)
        and pack_manifest.get("name") == "wed-mode"
        and pack_manifest.get("source_kind") == "local"
        and pack_manifest.get("license") == "MIT"
        and pack_manifest.get("entry_skill") == "wed-mode"
        and sorted(pack_manifest.get("skills", [])) == sorted(PACK_SKILL_NAMES),
        "wed-mode pack.json records local MIT manifest, entry skill and 7 skills",
        pack_error or f"manifest={pack_manifest}",
    )
    required_pack_files = (
        "README.md",
        "CHANGELOG.md",
        "LICENSE",
        "VERSION",
        ".out-of-scope",
        "SCOPE.md",
        "sources.lock.json",
        "overrides/descriptions.json",
    )
    missing_pack = [rel for rel in required_pack_files if not nonblank(PACK_DIR / rel)]
    c.check(
        not missing_pack,
        "wed-mode pack has README/CHANGELOG/LICENSE/VERSION/SCOPE/.out-of-scope/lockfile/overrides",
        ", ".join(missing_pack),
    )
    c.check(
        any((PACK_DIR / "changeset").glob("*.md"))
        if (PACK_DIR / "changeset").is_dir()
        else False,
        "wed-mode pack has a changeset entry",
    )
    version = read_file(PACK_DIR / "VERSION").strip()
    c.check(
        bool(version)
        and isinstance(pack_manifest, dict)
        and pack_manifest.get("version") == version,
        "wed-mode VERSION matches pack.json version",
        f"VERSION={version!r} manifest={pack_manifest.get('version') if isinstance(pack_manifest, dict) else None!r}",
    )
    pack_lock, pack_lock_error = load_json(PACK_DIR / "sources.lock.json")
    lock_skill_entries: Dict[str, str] = {}
    if isinstance(pack_lock, dict) and isinstance(pack_lock.get("skills"), list):
        for entry in pack_lock["skills"]:
            if isinstance(entry, dict) and isinstance(entry.get("name"), str):
                lock_skill_entries[entry["name"]] = str(entry.get("content_sha256"))
    computed_hashes: Dict[str, str] = {}
    for name in PACK_SKILL_NAMES:
        digest = hashlib.sha256()
        folder = PACK_SKILLS_DIR / name
        files = sorted(
            (path for path in folder.rglob("*") if path.is_file()),
            key=lambda path: path.relative_to(folder).as_posix(),
        )
        for file in files:
            rel = file.relative_to(folder).as_posix()
            digest.update(rel.encode("utf-8"))
            digest.update(b"\x00")
            digest.update(hashlib.sha256(file.read_bytes()).hexdigest().encode("ascii"))
            digest.update(b"\n")
        computed_hashes[name] = digest.hexdigest()
    c.check(
        isinstance(pack_lock, dict)
        and pack_lock.get("schema_version") == 1
        and pack_lock.get("source_kind") == "local"
        and isinstance(pack_lock.get("upstream_pins"), list)
        and pack_lock.get("upstream_pins") == []
        and set(lock_skill_entries) == set(PACK_SKILL_NAMES)
        and all(
            re.match(r"^[0-9a-f]{64}$", lock_skill_entries.get(name, ""))
            and lock_skill_entries.get(name) == computed_hashes[name]
            for name in PACK_SKILL_NAMES
        ),
        "wed-mode sources.lock.json records local content hashes with no fabricated upstream pins",
        pack_lock_error
        or f"mismatch={[name for name in PACK_SKILL_NAMES if lock_skill_entries.get(name) != computed_hashes.get(name)]}",
    )
    pack_readme = read_file(PACK_DIR / "README.md")
    c.check(
        all(
            token in pack_readme.lower()
            for token in ("editable", "copy-first", "telemetry", "pending")
        ),
        "wed-mode pack README documents editable copy-first, no telemetry and Jev shadow PENDING",
    )
    playbooks = (
        "pcb-review",
        "fyp-debug",
        "stt-tts",
        "competition",
        "repo-cleanup",
        "ig-audit",
        "generic",
    )
    missing_playbooks = [
        name
        for name in playbooks
        if not nonblank(
            PACK_SKILLS_DIR
            / "wed-mode"
            / "references"
            / "playbooks"
            / f"{name}.md"
        )
    ]
    c.check(
        not missing_playbooks,
        "wed-mode pack has all 7 verbatim playbook files",
        ", ".join(missing_playbooks),
    )
    contract_checks = (
        (
            "wed-mode/references/contracts/anti-rationalization.md",
            ("excuse", "reality", "red flags"),
        ),
        (
            "wed-mode/references/contracts/verification-receipts.md",
            ("used", "imitated", "unverified", "blocked"),
        ),
        (
            "wed-mode/references/contracts/skill-contract.md",
            ("trigger", "negative scope", "invocation type", "pass", "fail", "blocked"),
        ),
        (
            "wed-mode/references/contracts/two-axis-review.md",
            ("standards", "spec", "parallel", "critical"),
        ),
        (
            "wed-mode/references/contracts/converge.md",
            ("spec", "plan", "tasks", "code", "gap"),
        ),
        (
            "wed-mode/references/contracts/grill-glossary-adr.md",
            ("glossary", "adr", "inline", "fyp", "stt", "pcb"),
        ),
        ("explain-wed-skills/references/how.md", ("parallel", "explorer")),
        (
            "explain-wed-skills/references/why.md",
            ("verified", "inference", "unknown", "source", "date"),
        ),
        (
            "reflect-wed-skills/references/regression-case.md",
            ("error", "category", "rule", "catching"),
        ),
    )
    contract_problems: List[str] = []
    for rel, tokens in contract_checks:
        text = read_file(PACK_SKILLS_DIR / rel).lower()
        if not text or not all(token in text for token in tokens):
            contract_problems.append(rel)
    c.check(
        not contract_problems,
        "wed-mode pack contracts cover receipts, two-axis review, converge, anti-rationalization, how/why and grill glossary/ADR",
        f"missing/token-gap={contract_problems}",
    )
    template_checks = (
        ("templates/skill-contract.md", ("trigger", "negative scope", "invocation type", "pass", "fail", "blocked")),
        ("templates/receipt.json", ("status", "evidence", "timestamp", "unverified")),
        ("templates/regression-case.json", ("error", "category", "rule", "catching_test")),
    )
    template_problems = [
        rel
        for rel, tokens in template_checks
        if not all(token in read_file(ROOT / rel).lower() for token in tokens)
    ]
    c.check(
        not template_problems,
        "skill contract, receipt and regression templates cover required fields/statuses",
        ", ".join(template_problems),
    )
    samples, samples_error = load_json(ROOT / "evals" / "wed_mode" / "router_samples.json")
    sample_list = (
        samples.get("samples", []) if isinstance(samples, dict) else []
    )
    covered_playbooks = {
        item.get("expected_playbook")
        for item in sample_list
        if isinstance(item, dict)
    }
    covered_levels = {
        item.get("expected_level")
        for item in sample_list
        if isinstance(item, dict)
    }
    c.check(
        isinstance(samples, dict)
        and len(sample_list) >= 10
        and set(playbooks) <= covered_playbooks
        and {"L1", "L2", "L3"} <= covered_levels
        and any(
            isinstance(item, dict) and item.get("expected_level") == "L3"
            for item in sample_list
        ),
        "router samples cover all 7 playbooks and L1/L2/L3 including an explicit L3",
        samples_error or f"playbooks={sorted(str(x) for x in covered_playbooks)} levels={sorted(str(x) for x in covered_levels)}",
    )

    manual: Set[str] = set()
    auto: Set[str] = set()
    frontmatter_problems: List[str] = []
    for name in SKILL_NAMES:
        text = read_file(skill_md(name))
        frontmatter, body = split_frontmatter(text)
        if frontmatter is None or not body.strip():
            frontmatter_problems.append(f"{name}: missing frontmatter/body")
            continue
        if re.search(r"(?m)^disable-model-invocation:\s*true\s*$", frontmatter):
            manual.add(name)
        else:
            auto.add(name)
    c.check(
        not frontmatter_problems
        and len(manual) == 14
        and len(auto) == 14,
        "all 28 skills classify into 14 user-invoked and 14 model-invoked",
        f"problems={frontmatter_problems} manual={len(manual)} auto={len(auto)}",
    )
    expected_manual = {
        "grill-with-docs",
        "to-spec",
        "to-tickets",
        "implement",
        "implement-spec",
        "retro",
        "handoff",
        "setup-matt-pocock-skills",
        "triage",
        "wed-mode",
        "setup-wed-skills",
        "reflect-wed-skills",
        "meditate-wed-skills",
        "diagnosing-wed-skills",
    }
    c.check(
        manual == expected_manual,
        "user-invoked skill set matches the 14 manual-only skills",
        f"extra={sorted(manual - expected_manual)} missing={sorted(expected_manual - manual)}",
    )
    call_violations: List[str] = []
    call_re = re.compile(
        r"(?:call|invoke)(?:s|ing)?\s+(?:the\s+)?(?:Skill tool\s+(?:with|for)\s+)?`?([a-z][a-z0-9-]+)`?",
        re.IGNORECASE,
    )
    skill_tool_re = re.compile(
        r"Skill tool\s+(?:with|for)\s+`?([a-z][a-z0-9-]+)`?",
        re.IGNORECASE,
    )
    for name in sorted(manual):
        _, body = split_frontmatter(read_file(skill_md(name)))
        for pattern in (call_re, skill_tool_re):
            for match in pattern.finditer(body):
                target = match.group(1)
                if target in manual and target != name:
                    call_violations.append(f"{name} -> {target}")
    c.check(
        not call_violations,
        "no user-invoked skill calls another user-invoked skill",
        ", ".join(sorted(set(call_violations))),
    )
    c.check(
        "no user-invoked" in read_file(PACK_SKILLS_DIR / "wed-mode" / "SKILL.md").lower()
        or "never call" in read_file(PACK_SKILLS_DIR / "wed-mode" / "SKILL.md").lower(),
        "wed-mode skill states the user-invoked cannot call user-invoked rule",
    )

    config_path = ROOT / "docs" / "agents" / "wed-config.json"
    c.check(nonblank(config_path), "docs/agents/wed-config.json exists for the kit repo")
    for label, command in (
        (
            "wed_config.py validates kit and template config",
            [
                sys.executable,
                SCRIPTS / "wed_config.py",
                "--validate",
                config_path,
            ],
        ),
        (
            "wed_config.py validates template config",
            [
                sys.executable,
                SCRIPTS / "wed_config.py",
                "--validate",
                ROOT / "templates" / "wed-config.json",
            ],
        ),
        (
            "wed_bootstrap.py --check keeps bootstrap light",
            [sys.executable, SCRIPTS / "wed_bootstrap.py", "--check"],
        ),
        (
            "eval_regressions.py --check validates regression cases",
            [sys.executable, SCRIPTS / "eval_regressions.py", "--check"],
        ),
        (
            "eval_regressions.py --run executes catching tests",
            [sys.executable, SCRIPTS / "eval_regressions.py", "--run"],
        ),
        (
            "eval_jev_shadow.py --check validates 20 labelled cases offline",
            [sys.executable, SCRIPTS / "eval_jev_shadow.py", "--check"],
        ),
        (
            "wed-mode unit suite passes",
            [
                sys.executable,
                "-m",
                "unittest",
                "discover",
                "-s",
                "evals/wed_mode",
                "-p",
                "test_*.py",
            ],
        ),
        (
            "Jev gate unit suite passes",
            [
                sys.executable,
                "-m",
                "unittest",
                "discover",
                "-s",
                "evals/jev_gate",
                "-p",
                "test_*.py",
            ],
        ),
    ):
        if any(not Path(part).exists() for part in command if isinstance(part, Path)):
            c.bad(label, "missing script or file")
            continue
        result = run(command, timeout=120)
        c.check(result.returncode == 0, label, detail_of(result))


# --------------------------------------------------------------------------
# docs
# --------------------------------------------------------------------------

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
