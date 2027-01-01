#!/usr/bin/env python3
"""Targeted real-project evidence gates for the skills-kit verifier.

Standard library only, Python >= 3.9, offline.
"""
from __future__ import annotations

import hashlib
import re
import sys
from pathlib import Path
from typing import List, Optional, Sequence, Tuple

if __package__:
    from .verify_core import (
        CURRENT_FEATURE,
        REAL_PROJECT_GATES,
        ROOT,
        SCRIPTS,
        Checker,
        detail_of,
        nonblank,
        read_file,
        run,
        stale_archive_claim_problems,
    )
else:
    from verify_core import (
        CURRENT_FEATURE,
        REAL_PROJECT_GATES,
        ROOT,
        SCRIPTS,
        Checker,
        detail_of,
        nonblank,
        read_file,
        run,
        stale_archive_claim_problems,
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
            static.returncode == 0
            and bool(re.search(r"\b(\d+)/\1 checks passed, 0 failed\b", static.stdout)),
            "R7 eval_skills.py --static passes all checks",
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
            and "209049c5" in plan_text
            and "docs/rating-history.md" in plan_text
            and "no grade a claim" in (plan_text + verification_text).lower()
            and "next external" in (plan_text + verification_text).lower(),
            "R13/R16 plan/verification state current 83.0/B at AB, point to docs/rating-history.md and next-rating boundary without claiming A",
        )

    if "archive" in gates:
        zip_evidence = evidence / "zip-2026-12-23.md"
        sidecar_path = ROOT.parent / "skills-2026-12-23.zip.sha256"
        source_match = re.search(
            r"Source commit:\s*([0-9a-f]{40})", read_file(sidecar_path)
        )
        source_sha = source_match.group(1) if source_match else "94bc3f228b8a3f55f116b18c52cc214f34f8cd1d"
        zip_text = read_file(zip_evidence)
        ok_zip, detail_zip = _evidence_tokens_ok(
            zip_evidence,
            (
                "D:/Github/skills-2026-12-23.zip.sha256",
                "external sidecar",
                source_sha,
                "historical",
            ),
        )
        c.check(
            nonblank(zip_evidence) and ok_zip and "AB/Z/W" in zip_text,
            "R15 archive evidence records external sidecar, current sidecar source and historical archive boundaries",
            detail_zip,
        )
        gitattributes = read_file(ROOT / ".gitattributes")
        c.check(
            "memory-bank/plans/*/evidence" in gitattributes
            and "export-ignore" in gitattributes
            and "Evidence layering" in zip_text,
            "R15 historical evidence is layered out of release archives via export-ignore and documented",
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
