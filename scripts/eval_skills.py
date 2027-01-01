#!/usr/bin/env python3
"""Skill trigger and outcome evals for this kit.

Modes:
  --static            deterministic schema, coverage, parity and budget gate (default)
  --outcome           deterministic kit-gate outcome checks in temp directories
  --live --model M    opt-in trigger eval with 3 trials per case (requires omp)

Exit codes:
  0  all selected checks passed
  1  one or more checks failed
  2  outcome dependencies are missing (pending, not faked as pass)
  3  live eval parked because omp is unavailable
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

EXPECTED_BUNDLED = 28
EXPECTED_COMMANDS = (
    "pipeline", "setup", "recover", "discover", "define",
    "plan", "build", "verify", "converge", "learn", "easyeda", "wed",
)
PACK_SKILL_NAMES = (
    "wed-mode",
    "setup-wed-skills",
    "reflect-wed-skills",
    "meditate-wed-skills",
    "diagnosing-wed-skills",
    "explain-wed-skills",
    "jev-decision-gate",
)
TOTAL_DESCRIPTION_LIMIT = 7000
SUPPORTED_FIXTURES = {
    "verify_feature_pending",
    "verify_feature_passing_list",
    "verify_feature_missing_gate",
    "generate_verification_skill",
    "generate_verification_skill_missing_app",
    "generate_verification_skill_quoted_app",
    "generate_verification_skill_newline_app",
}
BOUNDARY_RE = re.compile(r"\bdo not use for\b", re.IGNORECASE)
CANTONESE_RE = re.compile(r"(\u5ee3\u6771\u8a71|Cantonese)\s*[:\uff1a]")
CJK_RE = re.compile(r"[\u3400-\u9fff]")


def skills_in_dir(
    directory: Path, exclude_generated_verification: bool = False
) -> list[str]:
    if not directory.is_dir():
        return []
    names: list[str] = []
    for path in directory.iterdir():
        if not path.is_dir() or path.name.startswith("."):
            continue
        if not (path / "SKILL.md").is_file():
            continue
        if exclude_generated_verification and path.name.startswith("verify-"):
            continue
        names.append(path.name)
    return sorted(names)


def pack_skills_in(root: Path) -> list[str]:
    return skills_in_dir(root / "packs" / "wed-mode" / "skills")


def skill_md_path(root: Path, layout: str, skills_dir: Path, name: str) -> Path:
    if layout == "payload":
        return skills_dir / name / "SKILL.md"
    pack_path = root / "packs" / "wed-mode" / "skills" / name / "SKILL.md"
    if name in PACK_SKILL_NAMES and pack_path.is_file():
        return pack_path
    return root / name / "SKILL.md"


def resolve_skills(root: Path = ROOT) -> tuple[str, Path, list[str]]:
    """Resolve repo root + pack SKILL.md or payload .agents/skills/*/SKILL.md.

    Payload layouts exclude generated project-local verify-* skills from the
    bundled bundle membership; repo layouts remain strict and include every
    root and pack skill folder.
    """
    root_skills = skills_in_dir(root)
    if root_skills:
        return "repo", root, root_skills + pack_skills_in(root)
    payload_dir = root / ".agents" / "skills"
    all_payload_skills = skills_in_dir(payload_dir)
    payload_skills = skills_in_dir(
        payload_dir, exclude_generated_verification=True
    )
    if payload_skills:
        return "payload", payload_dir, payload_skills
    if all_payload_skills:
        return "payload", payload_dir, []
    return "repo", root, []


def bundled_skills(root: Path = ROOT) -> list[str]:
    return resolve_skills(root)[2]


def find_command(root: Path, command: str) -> Path | None:
    for base in (root / ".opencode" / "commands", root / "commands"):
        candidate = base / f"{command}.md"
        if candidate.is_file():
            return candidate
    return None


def frontmatter_lines(path: Path) -> list[str]:
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("missing YAML frontmatter")
    body = []
    for line in lines[1:]:
        if line.strip() == "---":
            return body
        body.append(line)
    raise ValueError("unterminated YAML frontmatter")


def has_disable_model_invocation(path: Path) -> bool:
    return any(
        line.strip() == "disable-model-invocation: true"
        for line in frontmatter_lines(path)
    )


def read_skill_description(path: Path) -> tuple[str, bool]:
    """Return (decoded description, is_double_quoted_json_scalar)."""
    for line in frontmatter_lines(path):
        if line.startswith("description:"):
            raw = line[len("description:"):].strip()
            if not raw:
                raise ValueError("empty description")
            if raw.startswith('"'):
                return json.loads(raw), True
            if raw.startswith("'"):
                if not raw.endswith("'"):
                    raise ValueError("unterminated single-quoted description")
                return raw[1:-1].replace("''", "'"), False
            return raw, False
    raise ValueError("missing description line")


class Report:
    def __init__(self) -> None:
        self.passed = 0
        self.failed = 0

    def check(self, ok: bool, name: str, details: list[str] | None = None) -> None:
        if ok:
            self.passed += 1
            print(f"PASS  {name}")
        else:
            self.failed += 1
            print(f"FAIL  {name}")
            for detail in details or []:
                print(f"      - {detail}")


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def load_overrides(root: Path, layout: str) -> tuple[dict | None, bool]:
    """Return combined overrides and whether the layout validates them."""
    if layout == "payload" and not (root / "overrides" / "descriptions.json").exists():
        return None, False
    loaded = load_json(root / "overrides" / "descriptions.json")
    if not isinstance(loaded, dict):
        raise ValueError("top level must be a JSON object")
    pack_path = root / "packs" / "wed-mode" / "overrides" / "descriptions.json"
    if layout == "repo" and pack_path.is_file():
        pack_loaded = load_json(pack_path)
        if not isinstance(pack_loaded, dict):
            raise ValueError("pack overrides must be a JSON object")
        merged = dict(loaded)
        merged.update(pack_loaded)
        return merged, True
    return loaded, True


def static_checks(root: Path = ROOT) -> int:
    report = Report()
    layout, skills_dir, bundled = resolve_skills(root)

    report.check(
        len(bundled) == EXPECTED_BUNDLED,
        f"bundled skills count is {EXPECTED_BUNDLED} (found {len(bundled)}, layout {layout})",
        [f"found: {', '.join(bundled)}"] if len(bundled) != EXPECTED_BUNDLED else [],
    )

    overrides: dict | None = None
    overrides_path = root / "overrides" / "descriptions.json"
    payload_without_overrides = layout == "payload" and not overrides_path.exists()
    if payload_without_overrides:
        report.check(
            True,
            "payload layout: overrides/descriptions.json absent; validating SKILL.md descriptions directly",
        )
    else:
        try:
            overrides, _ = load_overrides(root, layout)
            report.check(True, "overrides/descriptions.json is a JSON object")
        except Exception as exc:  # noqa: BLE001 - report any load error as FAIL
            report.check(False, "overrides/descriptions.json is a JSON object", [str(exc)])

    description_values: dict | None = None
    direct_errors: dict[str, str] = {}
    if overrides is not None:
        missing = sorted(set(bundled) - set(overrides))
        extra = sorted(set(overrides) - set(bundled))
        details = []
        if missing:
            details.append(f"missing overrides: {', '.join(missing)}")
        if extra:
            details.append(f"unexpected overrides: {', '.join(extra)}")
        report.check(not details, "overrides cover exactly the bundled skills", details)
        description_values = overrides
    elif payload_without_overrides:
        description_values = {}
        for skill in bundled:
            skill_path = skill_md_path(root, layout, skills_dir, skill)
            try:
                value, _ = read_skill_description(skill_path)
                description_values[skill] = value
            except Exception as exc:  # noqa: BLE001
                direct_errors[skill] = str(exc)

    if description_values is not None:
        total_chars = 0
        for skill in bundled:
            problems: list[str] = []
            if skill in direct_errors:
                problems.append(f"cannot read SKILL.md description: {direct_errors[skill]}")
            desc = description_values.get(skill)
            if not isinstance(desc, str) or not desc.strip():
                problems.append("missing or empty description string")
            else:
                total_chars += len(desc)
                if len(desc) > 1024:
                    problems.append(f"description is {len(desc)} chars (>1024)")
                if not BOUNDARY_RE.search(desc):
                    problems.append("missing explicit 'Do not use for' boundary")
                if not CANTONESE_RE.search(desc):
                    problems.append("missing Cantonese/mixed trigger phrase")
                skill_path = skill_md_path(root, layout, skills_dir, skill)
                if skill_path.is_file() and has_disable_model_invocation(skill_path):
                    if "manual" not in desc.lower():
                        problems.append("manual-only skill description must say manual")
            report.check(not problems, f"description contract for {skill}", problems)

        report.check(
            total_chars <= TOTAL_DESCRIPTION_LIMIT,
            f"total description chars {total_chars} <= {TOTAL_DESCRIPTION_LIMIT}",
            [f"total is {total_chars}"] if total_chars > TOTAL_DESCRIPTION_LIMIT else [],
        )

        if overrides is not None:
            for skill in bundled:
                problems = []
                skill_path = skill_md_path(root, layout, skills_dir, skill)
                try:
                    value, is_json_scalar = read_skill_description(skill_path)
                    if not is_json_scalar:
                        problems.append("SKILL.md description must be a double-quoted JSON scalar")
                    if skill not in overrides:
                        problems.append("no override entry")
                    elif value != overrides[skill]:
                        problems.append("SKILL.md description differs from overrides/descriptions.json")
                except Exception as exc:  # noqa: BLE001
                    problems.append(str(exc))
                report.check(not problems, f"SKILL.md description parity for {skill}", problems)

    cases_data = None
    cases_path = root / "evals" / "cases.json"
    try:
        loaded = load_json(cases_path)
        cases_data = loaded if isinstance(loaded, dict) else None
    except Exception as exc:  # noqa: BLE001
        cases_data = None
        report.check(False, "evals/cases.json loads as a JSON object", [str(exc)])
        cases_data = None
    else:
        ok = (
            isinstance(loaded, dict)
            and loaded.get("version") == 2
            and isinstance(loaded.get("routing_cases"), list)
            and isinstance(loaded.get("trigger_cases"), list)
        )
        report.check(
            ok,
            "evals/cases.json is schema v2 with routing_cases and trigger_cases",
        )
        if not ok:
            cases_data = None

    routing_cases = cases_data.get("routing_cases", []) if isinstance(cases_data, dict) else []
    trigger_cases = cases_data.get("trigger_cases", []) if isinstance(cases_data, dict) else []

    if cases_data is not None:
        routing_commands = [
            c.get("command") for c in routing_cases if isinstance(c, dict)
        ]
        missing_commands = sorted(set(EXPECTED_COMMANDS) - set(routing_commands))
        report.check(
            not missing_commands,
            f"routing cases cover all {len(EXPECTED_COMMANDS)} commands",
            [f"missing: {', '.join(missing_commands)}"] if missing_commands else [],
        )

        routing_problems: list[str] = []
        routing_ids: set[str] = set()
        for index, case in enumerate(routing_cases, 1):
            label = f"routing case #{index}"
            if not isinstance(case, dict):
                routing_problems.append(f"{label}: not an object")
                continue
            case_id = case.get("id")
            label = case_id or label
            if not isinstance(case_id, str) or not case_id:
                routing_problems.append(f"{label}: missing id")
            elif case_id in routing_ids:
                routing_problems.append(f"{label}: duplicate id")
            else:
                routing_ids.add(case_id)
            command = case.get("command")
            if not isinstance(command, str) or not command:
                routing_problems.append(f"{label}: missing command")
            elif find_command(root, command) is None:
                routing_problems.append(
                    f"{label}: missing command file .opencode/commands/{command}.md or commands/{command}.md"
                )
            skill = case.get("skill")
            if skill not in bundled:
                routing_problems.append(f"{label}: unknown skill {skill!r}")
            prompt = case.get("prompt")
            triggers = case.get("triggers")
            if not isinstance(prompt, str) or not prompt.strip():
                routing_problems.append(f"{label}: missing prompt")
            elif not isinstance(triggers, list) or not triggers or not all(
                isinstance(t, str) and t for t in triggers
            ):
                routing_problems.append(f"{label}: missing triggers list")
            elif not any(t.lower() in prompt.lower() for t in triggers):
                routing_problems.append(f"{label}: prompt contains no declared trigger")
            if case.get("split") not in {"train", "held-out"}:
                routing_problems.append(f"{label}: split must be train or held-out")
            if "language" in case and case.get("language") not in {"en", "yue", "mixed"}:
                routing_problems.append(f"{label}: invalid language")
        report.check(not routing_problems, "routing case schema and artifacts", routing_problems)

        trigger_problems: list[str] = []
        trigger_ids: set[str] = set()
        prompts: set[str] = set()
        negative_trigger_labelled: list[str] = []
        for index, case in enumerate(trigger_cases, 1):
            label = f"trigger case #{index}"
            if not isinstance(case, dict):
                trigger_problems.append(f"{label}: not an object")
                continue
            case_id = case.get("id")
            label = case_id or label
            for req in ("id", "skill", "prompt", "expect", "split", "language", "kind"):
                if req not in case:
                    trigger_problems.append(f"{label}: missing {req}")
            if not isinstance(case_id, str) or not case_id:
                trigger_problems.append(f"{label}: id must be a non-empty string")
            elif case_id in trigger_ids:
                trigger_problems.append(f"{label}: duplicate id")
            else:
                trigger_ids.add(case_id)
            skill = case.get("skill")
            if skill not in bundled:
                trigger_problems.append(f"{label}: unknown skill {skill!r}")
            prompt = case.get("prompt")
            if not isinstance(prompt, str) or not prompt.strip():
                trigger_problems.append(f"{label}: prompt must be non-empty")
            else:
                if prompt in prompts:
                    trigger_problems.append(f"{label}: duplicate prompt")
                prompts.add(prompt)
            expect = case.get("expect")
            if expect not in {"trigger", "not_trigger"}:
                trigger_problems.append(f"{label}: expect must be trigger or not_trigger")
            split = case.get("split")
            if split not in {"train", "held-out"}:
                trigger_problems.append(f"{label}: split must be train or held-out")
            language = case.get("language")
            if language not in {"en", "yue", "mixed"}:
                trigger_problems.append(f"{label}: language must be en, yue or mixed")
            kind = case.get("kind")
            if kind not in {"positive", "near_miss_negative"}:
                trigger_problems.append(f"{label}: kind must be positive or near_miss_negative")
            if kind == "positive" and expect != "trigger":
                trigger_problems.append(f"{label}: positive case must expect trigger")
            if kind == "near_miss_negative" and expect != "not_trigger":
                trigger_problems.append(f"{label}: near-miss negative must expect not_trigger")
                if expect == "trigger":
                    negative_trigger_labelled.append(str(case_id))
            if (
                language in {"yue", "mixed"}
                and isinstance(prompt, str)
                and not CJK_RE.search(prompt)
            ):
                trigger_problems.append(f"{label}: yue/mixed prompt has no CJK text")
        report.check(not trigger_problems, "trigger case schema is valid", trigger_problems)
        report.check(
            not negative_trigger_labelled,
            "negative cases are not labelled trigger",
            [f"labelled trigger: {', '.join(negative_trigger_labelled)}"] if negative_trigger_labelled else [],
        )

        for skill in bundled:
            mine = [c for c in trigger_cases if isinstance(c, dict) and c.get("skill") == skill]
            pos_en = any(
                c.get("kind") == "positive"
                and c.get("expect") == "trigger"
                and c.get("language") == "en"
                for c in mine
            )
            neg = any(
                c.get("kind") == "near_miss_negative"
                and c.get("expect") == "not_trigger"
                for c in mine
            )
            yue_mixed = any(c.get("language") in {"yue", "mixed"} for c in mine)
            splits = {c.get("split") for c in mine}
            problems = []
            if not pos_en:
                problems.append("missing English positive should-trigger case")
            if not neg:
                problems.append("missing near-miss negative should-not-trigger case")
            if not yue_mixed:
                problems.append("missing Cantonese/mixed-language case")
            if "train" not in splits:
                problems.append("missing train split case")
            if "held-out" not in splits:
                problems.append("missing held-out split case")
            report.check(not problems, f"trigger coverage for {skill}", problems)

        languages = {c.get("language") for c in trigger_cases if isinstance(c, dict)}
        report.check(
            {"yue", "mixed"} <= languages,
            "trigger cases include both yue and mixed language prompts",
            [f"found languages: {sorted(str(x) for x in languages)}"]
            if not {"yue", "mixed"} <= languages
            else [],
        )

        def split_counts(cases: list) -> tuple[int, int]:
            train = sum(1 for c in cases if isinstance(c, dict) and c.get("split") == "train")
            held = sum(1 for c in cases if isinstance(c, dict) and c.get("split") == "held-out")
            return train, held

        for label, subset in (
            ("trigger", trigger_cases),
            ("overall", routing_cases + trigger_cases),
        ):
            train_n, held_n = split_counts(subset)
            total_n = train_n + held_n
            ratio = train_n / total_n if total_n else 0.0
            ok = total_n > 0 and 0.55 <= ratio <= 0.65
            report.check(
                ok,
                f"{label} split ratio ~60/40 train/held-out "
                f"(train {train_n}, held-out {held_n}, {ratio:.0%})",
            )

    outcome_path = root / "evals" / "outcome_cases.json"
    outcome_data = None
    try:
        loaded = load_json(outcome_path)
        if not isinstance(loaded, dict):
            raise ValueError("top level must be a JSON object")
        outcome_data = loaded
        report.check(True, "evals/outcome_cases.json loads as a JSON object")
    except Exception as exc:  # noqa: BLE001
        report.check(False, "evals/outcome_cases.json loads as a JSON object", [str(exc)])

    if outcome_data is not None:
        ocases = outcome_data.get("cases")
        ok = isinstance(ocases, list)
        report.check(ok, "outcome cases list exists")
        if ok:
            problems: list[str] = []
            ids: set[str] = set()
            if len(ocases) < 3:
                problems.append(f"need at least 3 outcome cases, found {len(ocases)}")
            for index, case in enumerate(ocases, 1):
                label = f"outcome case #{index}"
                if not isinstance(case, dict):
                    problems.append(f"{label}: not an object")
                    continue
                case_id = case.get("id")
                label = case_id or label
                if not isinstance(case_id, str) or not case_id:
                    problems.append(f"{label}: missing id")
                elif case_id in ids:
                    problems.append(f"{label}: duplicate id")
                else:
                    ids.add(case_id)
                if not isinstance(case.get("description"), str) or not case.get("description"):
                    problems.append(f"{label}: missing description")
                fixture = case.get("fixture")
                if fixture not in SUPPORTED_FIXTURES:
                    problems.append(f"{label}: unsupported fixture {fixture!r}")
                expected = case.get("expected")
                if not isinstance(expected, dict):
                    problems.append(f"{label}: missing expected object")
                else:
                    if expected.get("exit") not in {"zero", "nonzero"}:
                        problems.append(f"{label}: expected.exit must be zero or nonzero")
                    for text_key in ("artifact", "description_contains"):
                        if text_key in expected and not isinstance(expected[text_key], str):
                            problems.append(f"{label}: expected.{text_key} must be a string")
                    for list_key in ("sections", "patterns"):
                        if list_key in expected and (
                            not isinstance(expected[list_key], list)
                            or not all(isinstance(v, str) and v for v in expected[list_key])
                        ):
                            problems.append(f"{label}: expected.{list_key} must be a list of strings")
                    if "no_skill_files" in expected and not isinstance(expected["no_skill_files"], bool):
                        problems.append(f"{label}: expected.no_skill_files must be a boolean")
                requires = case.get("requires", [])
                if requires is not None and (
                    not isinstance(requires, list)
                    or not all(isinstance(r, str) and r for r in requires)
                ):
                    problems.append(f"{label}: requires must be a list of paths")
            report.check(not problems, "outcome cases schema is valid", problems)

    total = report.passed + report.failed
    print(f"\nstatic: {report.passed}/{total} checks passed, {report.failed} failed")
    return 0 if report.failed == 0 else 1


def copy_scripts(sandbox: Path, root: Path) -> None:
    src = root / "scripts"
    dst = sandbox / "scripts"
    shutil.copytree(
        src,
        dst,
        ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
    )
    if (root / "templates").is_dir():
        shutil.copytree(root / "templates", sandbox / "templates")


def write_features(sandbox: Path, feature: str, items: list[dict]) -> Path:
    plan_dir = sandbox / "memory-bank" / "plans" / feature
    plan_dir.mkdir(parents=True, exist_ok=True)
    (plan_dir / "features.json").write_text(
        json.dumps(
            {
                "feature": feature,
                "updated": "2026-12-22",
                "rule": "Outcome eval fixture.",
                "items": items,
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    return plan_dir


def run_command(args: list[str], cwd: Path, timeout: int = 60) -> subprocess.CompletedProcess:
    return subprocess.run(
        args,
        cwd=str(cwd),
        capture_output=True,
        text=True,
        timeout=timeout,
    )


def output_tail(proc: subprocess.CompletedProcess) -> str:
    text = ((proc.stdout or "") + (proc.stderr or "")).strip()
    if len(text) > 500:
        text = text[-500:]
    return text


def find_artifact(sandbox: Path, artifact: str) -> Path | None:
    rel = Path(artifact)
    direct = sandbox / rel
    if direct.is_file():
        return direct
    name = rel.name
    parent = rel.parent.name
    for candidate in sandbox.rglob(name):
        if candidate.is_file() and candidate.parent.name == parent:
            return candidate
    return None


def execute_outcome_case(case: dict, root: Path, tmp_root: Path) -> tuple[str, list[str]]:
    """Return (status, details); status is pass, fail or pending."""
    requires = case.get("requires", [])
    missing = [r for r in requires if not (root / r).is_file()]
    if missing:
        return "pending", [f"missing dependency: {', '.join(missing)}"]

    fixture = case["fixture"]
    expected = case["expected"]
    sandbox = tmp_root / case["id"]
    sandbox.mkdir(parents=True, exist_ok=True)
    if fixture.startswith("verify_feature_"):
        copy_scripts(sandbox, root)
        script = sandbox / "scripts" / "verify_feature.py"
        feature = "eval-fixture"
        if fixture == "verify_feature_pending":
            write_features(
                sandbox,
                feature,
                [{
                    "id": "G1",
                    "description": "pending gate",
                    "check": ["{python}", "-c", "print('ok')"],
                    "passes": False,
                }],
            )
        elif fixture == "verify_feature_passing_list":
            marker = sandbox / "marker.txt"
            code = (
                "from pathlib import Path; "
                f"Path({str(marker)!r}).write_text('ran', encoding='utf-8')"
            )
            write_features(
                sandbox,
                feature,
                [{
                    "id": "G1",
                    "description": "passing list gate",
                    "check": ["{python}", "-c", code],
                    "passes": True,
                }],
            )
        elif fixture == "verify_feature_missing_gate":
            write_features(
                sandbox,
                feature,
                [{
                    "id": "G1",
                    "description": "gate with no check",
                    "passes": True,
                }],
            )
        else:
            return "fail", [f"unhandled fixture {fixture}"]

        try:
            proc = run_command([sys.executable, str(script), feature], sandbox)
        except Exception as exc:  # noqa: BLE001
            return "fail", [f"runner error: {exc}"]

        problems = []
        want_zero = expected["exit"] == "zero"
        if want_zero and proc.returncode != 0:
            problems.append(f"expected exit 0, got {proc.returncode}")
        if not want_zero and proc.returncode == 0:
            problems.append("expected non-zero exit, got 0")
        if fixture == "verify_feature_passing_list" and proc.returncode == 0:
            marker = sandbox / "marker.txt"
            if not marker.is_file() or marker.read_text(encoding="utf-8") != "ran":
                problems.append("{python} list check did not execute marker command")
        if problems:
            tail = output_tail(proc)
            if tail:
                problems.append(f"output: {tail}")
            return "fail", problems
        return "pass", []

    if fixture == "generate_verification_skill":
        copy_scripts(sandbox, root)
        script = sandbox / "scripts" / "new_verification_skill.py"
        app = "demo"
        try:
            proc = run_command([sys.executable, str(script), app], sandbox)
        except Exception as exc:  # noqa: BLE001
            return "fail", [f"runner error: {exc}"]
        problems = []
        if expected["exit"] == "zero" and proc.returncode != 0:
            problems.append(f"expected exit 0, got {proc.returncode}")
        if expected["exit"] == "nonzero" and proc.returncode == 0:
            problems.append("expected non-zero exit, got 0")
        artifact_name = expected.get("artifact", f"verify-{app}/SKILL.md")
        artifact = find_artifact(sandbox, artifact_name)
        if expected["exit"] == "zero":
            if artifact is None:
                problems.append(f"missing artifact {artifact_name}")
            else:
                text = artifact.read_text(encoding="utf-8")
                for section in expected.get("sections", []):
                    if not re.search(rf"\b{re.escape(section)}\b", text, re.IGNORECASE):
                        problems.append(f"artifact missing section {section!r}")
                for pattern in expected.get("patterns", []):
                    if not re.search(pattern, text, re.IGNORECASE):
                        problems.append(f"artifact missing pattern {pattern!r}")
        if problems:
            tail = output_tail(proc)
            if tail:
                problems.append(f"output: {tail}")
            return "fail", problems
        return "pass", []

    if fixture == "generate_verification_skill_missing_app":
        copy_scripts(sandbox, root)
        script = sandbox / "scripts" / "new_verification_skill.py"
        try:
            proc = run_command([sys.executable, str(script)], sandbox, timeout=30)
        except Exception as exc:  # noqa: BLE001
            return "fail", [f"runner error: {exc}"]
        problems = []
        if expected["exit"] == "nonzero" and proc.returncode == 0:
            problems.append("expected non-zero exit for missing app name, got 0")
        if expected["exit"] == "zero" and proc.returncode != 0:
            problems.append(f"expected exit 0, got {proc.returncode}")
        if problems:
            tail = output_tail(proc)
            if tail:
                problems.append(f"output: {tail}")
            return "fail", problems
        return "pass", []

    if fixture == "generate_verification_skill_quoted_app":
        copy_scripts(sandbox, root)
        script = sandbox / "scripts" / "new_verification_skill.py"
        app = 'demo "quoted'
        try:
            proc = run_command([sys.executable, str(script), app], sandbox)
        except Exception as exc:  # noqa: BLE001
            return "fail", [f"runner error: {exc}"]
        problems = []
        if expected["exit"] == "zero" and proc.returncode != 0:
            problems.append(f"expected exit 0, got {proc.returncode}")
        if expected["exit"] == "nonzero" and proc.returncode == 0:
            problems.append("expected non-zero exit, got 0")
        if expected["exit"] == "zero":
            artifact_name = expected.get(
                "artifact", ".agents/skills/verify-demo-quoted/SKILL.md"
            )
            artifact = find_artifact(sandbox, artifact_name)
            if artifact is None:
                problems.append(f"missing artifact {artifact_name}")
            else:
                try:
                    desc_lines = [
                        line
                        for line in frontmatter_lines(artifact)
                        if line.startswith("description:")
                    ]
                    if not desc_lines:
                        raise ValueError("missing description line")
                    raw = desc_lines[0][len("description:"):].strip()
                    if not re.fullmatch(r'"(?:[^"\\]|\\.)*"', raw):
                        raise ValueError(
                            "description is not a single double-quoted YAML scalar"
                        )
                    decoded = json.loads(raw)
                    needle = expected.get("description_contains", app)
                    if not isinstance(decoded, str) or needle not in decoded:
                        raise ValueError(
                            f"description does not contain {needle!r}"
                        )
                except Exception as exc:  # noqa: BLE001
                    problems.append(f"invalid generated description: {exc}")
        if problems:
            tail = output_tail(proc)
            if tail:
                problems.append(f"output: {tail}")
            return "fail", problems
        return "pass", []

    if fixture == "generate_verification_skill_newline_app":
        copy_scripts(sandbox, root)
        script = sandbox / "scripts" / "new_verification_skill.py"
        app = "A\nB"
        try:
            proc = run_command([sys.executable, str(script), app], sandbox, timeout=30)
        except Exception as exc:  # noqa: BLE001
            return "fail", [f"runner error: {exc}"]
        problems = []
        if expected["exit"] == "nonzero" and proc.returncode == 0:
            problems.append("expected non-zero exit for newline app name, got 0")
        if expected["exit"] == "zero" and proc.returncode != 0:
            problems.append(f"expected exit 0, got {proc.returncode}")
        if expected.get("no_skill_files"):
            created = sorted(
                path.relative_to(sandbox).as_posix()
                for path in sandbox.rglob("SKILL.md")
            )
            if created:
                problems.append(f"unexpected SKILL.md created: {', '.join(created)}")
        if problems:
            tail = output_tail(proc)
            if tail:
                problems.append(f"output: {tail}")
            return "fail", problems
        return "pass", []

    return "fail", [f"unhandled fixture {fixture}"]


def outcome_checks(root: Path = ROOT) -> int:
    path = root / "evals" / "outcome_cases.json"
    try:
        data = load_json(path)
        cases = data["cases"]
        if not isinstance(cases, list):
            raise ValueError("cases must be a list")
    except Exception as exc:  # noqa: BLE001
        print(f"FAIL  outcome cases load: {exc}")
        print("\noutcome: 0 passed, 1 failed, 0 pending")
        return 1

    passed = failed = pending = 0
    with tempfile.TemporaryDirectory(prefix="eval-outcome-") as tmp:
        tmp_root = Path(tmp)
        for case in cases:
            case_id = case.get("id", "<unnamed>")
            try:
                status, details = execute_outcome_case(case, root, tmp_root)
            except Exception as exc:  # noqa: BLE001
                status, details = "fail", [f"unexpected error: {exc}"]
            if status == "pass":
                passed += 1
                print(f"PASS  {case_id}")
            elif status == "pending":
                pending += 1
                print(f"PENDING  {case_id}: {'; '.join(details)}")
            else:
                failed += 1
                print(f"FAIL  {case_id}")
                for detail in details:
                    print(f"      - {detail}")

    print(f"\noutcome: {passed} passed, {failed} failed, {pending} pending")
    if failed:
        return 1
    if pending:
        print("PENDING: outcome dependencies are not present yet; not reported as pass.")
        return 2
    return 0


def parse_choice(output: str, names: list[str]) -> str | None:
    low = output.lower()
    candidates: list[tuple[int, int, str]] = []
    for name in names:
        match = re.search(rf"(?<![a-z-]){re.escape(name.lower())}(?![a-z-])", low)
        if match:
            candidates.append((match.start(), -len(name), name))
    none_match = re.search(r"(?<![a-z-])none(?![a-z-])", low)
    if none_match:
        candidates.append((none_match.start(), -4, "none"))
    if not candidates:
        return None
    candidates.sort()
    return candidates[0][2]


def live_checks(
    root: Path,
    model: str,
    trials: int,
    limit: int | None,
    raw_path: str | None = None,
    real_menu: bool = False,
) -> int:
    if trials < 1:
        print("FAIL  --trials must be at least 1")
        return 1
    omp = shutil.which("omp")
    if not omp:
        print(
            "PARKED: live trigger eval requires the 'omp' executable on PATH; not run.",
            file=sys.stderr,
        )
        return 3

    try:
        layout, skills_dir, all_names = resolve_skills(root)
        overrides, _ = load_overrides(root, layout)
        if overrides is None:
            overrides = {
                name: read_skill_description(
                    skill_md_path(root, layout, skills_dir, name)
                )[0]
                for name in all_names
            }
        cases = load_json(root / "evals" / "cases.json")["trigger_cases"]
    except Exception as exc:  # noqa: BLE001
        print(f"FAIL  could not load eval inputs: {exc}")
        return 1

    if real_menu:
        manual_names = [
            name
            for name in all_names
            if has_disable_model_invocation(
                skill_md_path(root, layout, skills_dir, name)
            )
        ]
        names = [name for name in all_names if name not in manual_names]
        skipped_cases = [case for case in cases if case["skill"] in manual_names]
        cases = [case for case in cases if case["skill"] in names]
    else:
        names = bundled_skills(root)
        manual_names = []
        skipped_cases = []
    if limit is not None:
        if limit < 1:
            print("FAIL  --limit must be at least 1")
            return 1
        cases = cases[:limit]

    menu = "\n".join(f"- {name}: {overrides.get(name, '')}" for name in names)
    raw_handle = None
    if raw_path:
        raw_file = Path(raw_path)
        raw_file.parent.mkdir(parents=True, exist_ok=True)
        raw_handle = raw_file.open("w", encoding="utf-8", newline="\n")
    results: list[dict] = []
    for case in cases:
        success = 0
        choices: list[str] = []
        errors: list[str] = []
        prompt = (
            "Choose whether one skill applies to the user's request. Reply with exactly one "
            "skill name from the list or `none`, and nothing else.\n\n"
            f"Skills:\n{menu}\n\n"
            f"Request: {case['prompt']}"
        )
        expected_trigger = case["expect"] == "trigger"
        argv = [omp, "--model", model, "-p", prompt]
        for trial_index in range(1, trials + 1):
            choice = None
            returncode = 0
            stdout_text = ""
            stderr_text = ""
            trial_errors: list[str] = []
            try:
                proc = subprocess.run(
                    argv,
                    capture_output=True,
                    text=True,
                    timeout=120,
                )
                returncode = proc.returncode
                stdout_text = proc.stdout or ""
                stderr_text = proc.stderr or ""
                choice = parse_choice(stdout_text + "\n" + stderr_text, names)
                if returncode != 0:
                    trial_errors.append(f"exit {returncode}")
                if choice is None:
                    trial_errors.append("unparseable/missing choice")
            except Exception as exc:  # noqa: BLE001
                returncode = -1
                trial_errors.append(str(exc))
            errors.extend(trial_errors)
            choices.append(choice or "?")
            if returncode != 0 or choice is None:
                ok = False
            elif expected_trigger:
                ok = choice == case["skill"]
            else:
                ok = choice != case["skill"]
            if ok:
                success += 1
            if raw_handle is not None:
                raw_record = {
                    "case": case["id"],
                    "skill": case["skill"],
                    "expect": case["expect"],
                    "split": case["split"],
                    "lang": case["language"],
                    "trial": trial_index,
                    "model": model,
                    "argv": argv,
                    "exit_code": returncode,
                    "stdout": stdout_text,
                    "stderr": stderr_text,
                    "choice": choice or "?",
                    "parse_ok": choice is not None,
                    "error": "; ".join(trial_errors) if trial_errors else None,
                    "passed": ok,
                }
                if real_menu:
                    raw_record["menu_mode"] = "real"
                    raw_record["menu_skills"] = names
                raw_handle.write(json.dumps(raw_record, ensure_ascii=False) + "\n")
                raw_handle.flush()
        rate = success / trials
        results.append({
            "case": case,
            "success": success,
            "rate": rate,
            "choices": choices,
            "errors": errors,
        })
    if raw_handle is not None:
        raw_handle.close()

    by_skill: dict[str, list[float]] = {}
    for result in results:
        by_skill.setdefault(result["case"]["skill"], []).append(result["rate"])

    today = dt.date.today().isoformat()
    out_suffix = "-realmodel" if real_menu else ""
    out_path = root / "evals" / f"results-live-{today}{out_suffix}.md"
    total_errors = sum(len(result["errors"]) for result in results)
    errored_trials = sum(
        1
        for result in results
        for choice in result["choices"]
        if choice == "?"
    )
    lines = [
        "# Live trigger eval",
        "",
        f"- Date: {today}",
        f"- Model: `{model}`",
        f"- Harness: `omp` at `{omp}`",
        f"- Trials per case: {trials}",
        f"- Cases: {len(cases)}",
    ]
    if real_menu:
        lines += [
            f"- Menu: real model-visible ({len(names)} skills); "
            f"{len(manual_names)} manual-only excluded",
            "- Model-visible skills: " + ", ".join(f"`{name}`" for name in names),
            "- Manual-only skills excluded: "
            + ", ".join(f"`{name}`" for name in manual_names),
            f"- Skipped manual-only cases: {len(skipped_cases)}",
        ]
    lines += [
        f"- Errors recorded: {total_errors}",
        f"- Errored trials: {errored_trials}/{len(results) * trials}",
        "",
        "| Case | Skill | Expect | Split | Lang | Pass rate | Choices |",
        "|---|---|---|---|---|---:|---|",
    ]
    for result in results:
        case = result["case"]
        lines.append(
            f"| {case['id']} | `{case['skill']}` | {case['expect']} | {case['split']} "
            f"| {case['language']} | {result['success']}/{trials} | "
            f"{', '.join(result['choices'])} |"
        )
    lines += ["", "## Per-skill trigger pass rate", "", "| Skill | Avg pass rate |", "|---|---:|"]
    for skill in sorted(by_skill):
        avg = sum(by_skill[skill]) / len(by_skill[skill])
        lines.append(f"| `{skill}` | {avg:.2f} |")
    lines.append("")
    if real_menu and skipped_cases:
        lines += [
            "## Skipped manual-only cases",
            "",
            f"Excluded because `disable-model-invocation: true` "
            f"({len(skipped_cases)} cases across {len(manual_names)} skills).",
            "",
            "| Case | Skill | Expect | Split | Lang | Reason |",
            "|---|---|---|---|---|---|",
        ]
        for case in skipped_cases:
            lines.append(
                f"| {case['id']} | `{case['skill']}` | {case['expect']} "
                f"| {case['split']} | {case['language']} "
                "| `disable-model-invocation: true` |"
            )
        lines.append("")
    with out_path.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write("\n".join(lines))

    failed_cases = [r for r in results if r["rate"] < 0.5]
    print(
        f"live: {len(results) - len(failed_cases)}/{len(results)} cases at >=0.5 pass rate "
        f"({trials} trials/case, {total_errors} errors); wrote {out_path.relative_to(root).as_posix()}"
    )
    if real_menu:
        print(
            f"real-menu: {len(names)} model-invocable skills; skipped {len(skipped_cases)} "
            f"manual-only cases ({len(manual_names)} skills: disable-model-invocation: true)"
        )
    for result in failed_cases:
        case = result["case"]
        print(f"FAIL  {case['id']}: pass rate {result['success']}/{trials} choices={result['choices']}")
    return 0 if not failed_cases else 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Skill trigger and outcome evals")
    parser.add_argument("--static", action="store_true", help="run deterministic static checks")
    parser.add_argument("--outcome", action="store_true", help="run deterministic outcome checks")
    parser.add_argument("--live", action="store_true", help="run opt-in live trigger eval")
    parser.add_argument("--model", help="model identifier for --live")
    parser.add_argument("--trials", type=int, default=3, help="trials per case for --live (default 3)")
    parser.add_argument("--limit", type=int, default=None, help="limit trigger cases for --live")
    parser.add_argument(
        "--raw",
        help="for --live, write one JSONL record per trial (raw stdout/stderr, choice, pass) to PATH",
    )
    parser.add_argument(
        "--real-menu",
        action="store_true",
        help="for --live, use only SKILL.md model-invocable skills (exclude disable-model-invocation: true) and skip their cases",
    )
    args = parser.parse_args()

    selected = sum(bool(flag) for flag in (args.static, args.outcome, args.live))
    if selected > 1:
        parser.error("choose only one of --static, --outcome, --live")
    if selected == 0:
        args.static = True

    if args.static:
        return static_checks(ROOT)
    if args.outcome:
        return outcome_checks(ROOT)
    if not args.model:
        parser.error("--live requires --model <model>")
    return live_checks(ROOT, args.model, args.trials, args.limit, args.raw, args.real_menu)


if __name__ == "__main__":
    sys.exit(main())
