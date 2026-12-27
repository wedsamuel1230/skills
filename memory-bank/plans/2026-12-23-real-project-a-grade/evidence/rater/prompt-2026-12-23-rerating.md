# External re-rating prompt — 2026-12-23

Recorded verbatim from the user message in the `external-rater-2` session (`history://external-rater-2`, 1 turn, 2026-12-23 06:29–06:39).

```text
You are an independent external AI evaluator with no prior context on this repository (a completely new context agent; you did not build or review these changes). Date: 2026-12-23. Evaluate the frozen snapshot at `D:/Github/skills` commit `4253dd70d087441b4318253f845d10e26ec9e3c2` (verify `git rev-parse HEAD` matches; report if not) and the real-project validation vehicle at `D:/Github/skills-e2e-project-2026-12-23` (Ledgerly, final local commit `43c208c8f0e1a600855480df851127c756bf5d07`). Do NOT edit any code, docs, skills, or project files; do NOT push; do NOT run paid model calls or `eval_skills.py --live` (inspect recorded artifacts only). You may write ONLY `D:/Github/skills/memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/raw-report-2026-12-23-rerating.md` (create dir; do not commit). Use temp dirs for installer/payload checks; never write real home or modify Ledgerly/kit.

Independence rule: form and write your own independent scores from the actual tree, evidence, and commands you inspect BEFORE reading `RATING.md`, `RATING-EVIDENCE.md`, or any previously recorded rating/score values. Some evidence/verification files may mention prior ratings; ignore any prior numeric score/grade until after your independent table is written, then you may compare. Do not assume any target grade or prior result. Do not adjust scores to match prior ratings.

Grading rubric (8 weighted criteria):
1. Workflow architecture and artifact model — 15
2. Install and distribution — 15
3. Verification and evidence integrity — 20
4. Skill quality and provenance — 15
5. Context economy — 10
6. Continuity and memory bank — 10
7. Documentation honesty and maintainability — 10
8. Eval realism — 5
Score each criterion 0–weight, total /100. Letter grade: 90–100 A (95+ exceptional/S-level only if unusually strong), 80–89 B, 70–79 C, <70 D. Give confidence and deciding criterion. Be adversarial and honest; do not inflate. Explicit parked/unverified items are allowed if honestly labelled; deduct only when evidence is insufficient for the claimed standard or claims are false. Record findings/risks with severity.

Evidence to inspect (read actual files; run commands yourself):
- Frozen kit: `RULES.md`, `AGENTS.md`, `PIPELINE.md`, `single-session.md`, `multi-session.md`, `README.md`, `README.payload.md`, `HANDOVER.md`, `MANIFEST.md`, `NOTICE.md`, `CHANGELOG.md`, `install.py`, `install.sh`, `install.ps1`, `scripts/*.py`, `scripts/*.sh`, `evals/*` (including `results-live-2026-12-23.md`, `results-live-copilot-gpt-4o-mini-2026-12-23.md`), `overrides/descriptions.json`, `sources.json`, `sources.lock.json`, `templates/*`, `.github/workflows/*`, `memory-bank/plans/2026-12-23-real-project-a-grade/{plan.md,tickets.md,risks.md,verification.md}` + `evidence/**` (all: kit-fixes, runtime, live-probe, live/{summary,results-live-2026-12-23,harness-2026-12-23,ab-2026-12-23,results-live-copilot...}, bash32, kit-polish, zip-2026-12-23, zip-checksum-2026-12-23, rater/raw-report-2026-12-23.md + metadata/prompt, e2e/, kit-review-fresh.md), `memory-bank/activeContext.md`, `SESSION.md`, `logs/2026-12-23.md`. Also inspect release zip `D:/Github/skills-2026-12-23.zip` (path/size/sha256/integrity/entries/parity vs commit E export if feasible; check its internal docs are truthful).
- Ledgerly: inspect tree/commits and `memory-bank/plans/2026-12-23-csv-export/*` (`discovery.md`, `spec.md`, `tickets.md`, `plan.md`, `verification.md`, `convergence.md`, `review.md`, `review-fresh.md`, `features.json`, `verify_gates.py`, `evidence/*`), `docs/`, `ledgerly/`, `tests/`, `web/`, `.agents/skills/verify-ledgerly/SKILL.md`; run checks read-only/temp.
Commands to run yourself (record exact outputs/exit codes):
- Kit: `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py`; `python scripts/verify_feature.py 2026-12-22-mega-improvement`; `python scripts/eval_skills.py --static`; `--outcome`; `python scripts/sync-skills.py --check`; `python scripts/validate_memory_bank.py .`; `bash -n` wrappers; `python -m py_compile` scripts.
- Installer/payload smoke in temp: all targets (`omp|claude|codex|antigravity|project|all` temp `--home`); primary `--target project --payload` temp project (17 skills, 10+10 commands, no wrapper pollution, payload static 48/48 with generated verify-ledgerly, outcome 7/0/0, bank validates); no-clobber/force/dry-run/spaces guard; check installer stderr UX notes.
- Inspect live artifacts: full DeepSeek 68x3 results (parse 68 cases x3 = 204/204, 17 skills 1.00, sha256), second-model gpt-4o-mini subset (verify 18/24 correct, 2 parsed wrong, 4 unparseable, 11/12 cases ≥0.5, limits), Bash 3.2 evidence (6/6 syntax, installer 53/0, verification 50/0, static 66/66, hashes), harness session `skill://grilling` evidence, A/B report (12 runs, 6/6 vs 6/6 null lift, no skill reads, limits), polish metrics actual vs docs, rater audit metadata.
- Ledgerly: `PYTHONDONTWRITEBYTECODE=1 python scripts/check.py` (60 tests), unittest 60, `node --check web/app.js`, `verify_feature.py memory-bank/plans/2026-12-23-csv-export` (10 PASS), `eval_skills.py --static` 48/48, `--outcome` 7/7/0, `validate_memory_bank.py .` 31/0; evidence pack byte parity; recorded Chrome UI evidence and honest manual parking.
- Audit false/stale claims, broken relative links, caches/strays, clean git status, parked items, and reviewer/remediation chain; spot-check a few claims adversarially.
Write `raw-report-2026-12-23-rerating.md` containing: rated SHAs, method/commands+outputs, independent criterion table with score/evidence, total/grade/confidence/deciding criterion, key findings/risks with severity, parked/unverified items, next actions, and explicit statement that scores were formed before reading prior ratings. Report concise summary with final score/grade and any findings. Do not modify existing files; do not commit.
```
