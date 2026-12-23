# External fresh-context verdict prompt — 2026-12-23

Recorded verbatim from the user message in the `external-rater-4` session (`history://external-rater-4`, 1 turn, 2026-12-23 08:26–08:34).

```text
You are an independent external AI evaluator with no prior context on this repository (a completely new context agent; you did not build or review any of these changes). Date: 2026-12-23. Evaluate the frozen snapshot at `D:/Github/skills` commit `ecff964681c5be5cd6f034bd7337085ad0d9b912` (verify `git rev-parse HEAD` matches; report if not) and the real-project validation vehicle at `D:/Github/skills-e2e-project-2026-12-23` (Ledgerly, final local commit `49c3cc0e887b6f1645d3e624f6ae221c31c6cede`). Evaluate release archive `D:/Github/skills-2026-12-23.zip` and external sidecar `D:/Github/skills-2026-12-23.zip.sha256` (archive built from commit K; verify sha256, `unzip -t`, `zipfile.testzip`, entries/files, 19 SKILL.md, byte parity vs commit K `git archive` export, internal docs truthfulness). Do NOT edit any code, docs, skills, or project files; do NOT push; do NOT run paid model calls or `eval_skills.py --live` (inspect recorded live artifacts, including raw JSONL if present). You may write ONLY `D:/Github/skills/memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/raw-report-2026-12-23-verdict.md` (create dir; do not commit). Use temp dirs for installer/payload checks; never write real home or modify Ledgerly/kit.

Independence rule: form and write your own independent scores from the actual tree, evidence, and commands you inspect BEFORE reading `RATING.md`, `RATING-EVIDENCE.md`, or any previously recorded rating/score values. Some plan/evidence files may mention prior ratings; ignore all prior numeric scores/grades until after your independent table is written, then you may compare. Do not assume any target grade or prior result; do not adjust scores to match prior ratings.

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
- Frozen kit: all core docs (`RULES.md`, `AGENTS.md`, `PIPELINE.md`, playbooks, README/payload/HANDOVER/MANIFEST/NOTICE/CHANGELOG), `install.py`, `install.sh`, `install.ps1`, `scripts/*.py`, `scripts/*.sh`, `evals/*` (including original results, rerun results, second-model subset), `overrides/descriptions.json`, `sources.json`, `sources.lock.json`, `templates/*`, `.github/workflows/*`, `memory-bank/plans/2026-12-23-real-project-a-grade/{plan.md,tickets.md,risks.md,verification.md}` + `evidence/**` (all: kit-fixes, runtime, docker, bash32, live-probe, live/{summary,results,harness,ab,artifacts/** with manifest/hidden tests/raw gz, raw-live report/gz}, kit-polish, zip-2026-12-23, rater/raw reports + prompt/metadata, e2e/, kit-review-fresh.md), `memory-bank/activeContext.md`, `SESSION.md`, `logs/2026-12-23.md`. Also inspect final archive/sidecar (sha, integrity, parity, 467 entries, 19 SKILL.md, internal docs truthful).
- Ledgerly: tree/commits and plan/evidence under `memory-bank/plans/2026-12-23-csv-export/*`, `docs/`, `ledgerly/`, `tests/`, `web/`, `.agents/skills/verify-ledgerly/SKILL.md`; run checks read-only/temp.
Commands to run yourself (record exact outputs/exit codes):
- Kit: `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py`; `verify_feature.py 2026-12-22-mega-improvement`; `eval_skills.py --static`; `--outcome`; `sync-skills.py --check`; `validate_memory_bank.py .`; `bash -n` wrappers; `python -m py_compile` scripts.
- Installer/payload smoke in temp: all targets (`omp|claude|codex|antigravity|project|all` temp `--home`); primary `--target project --payload` temp project (17 skills, 10+10 commands, no wrapper pollution, payload static 48/48 with generated verify-ledgerly, outcome 7/0/0, bank validates); no-clobber/force/dry-run/spaces guard; installer stderr UX notes.
- Live artifacts: parse original 68×3 results (204/204), official raw rerun (`evals/results-live-2026-12-23-rerun.md`, `evidence/live/raw-live-2026-12-23.jsonl.gz`: 204 records, 68 cases ×3, 203/204 passed, 0 parse errors; verify raw vs table 0 mismatches, model/harness/date, no secrets); second-model subset 18/24 correct/2 parsed wrong/4 unparseable/11-12 cases≥0.5; harness `<skills>` counts 286/294 parsed vs 362/370 bullet lines and `skill://grilling`; A/B 12 runs 0.0 pp lift + 194 preserved artifacts verifiable; Bash3.2 evidence; Docker proof; docs stale-claim checks and adversarial probes.
- Ledgerly: `check.py` 60 tests, unittest 60, `node --check web/app.js`, `verify_feature.py memory-bank/plans/2026-12-23-csv-export` 10 PASS, `eval_skills.py --static` 48/48, `--outcome` 7/7/0, `validate_memory_bank.py .` 31/0; evidence pack byte parity with Ledgerly new HEAD `49c3cc0`; recorded Chrome UI evidence and manual parking.
- Audit false/stale claims, broken relative links, caches/strays, clean git status, parked items, reviewer/remediation chain.
Write `raw-report-2026-12-23-verdict.md` containing: rated SHAs, method/commands+outputs, independent criterion table with score/evidence, total/grade/confidence/deciding criterion, key findings/risks with severity, parked/unverified items, next actions, and explicit statement that scores were formed before reading prior ratings. Report concise summary with final score/grade and any findings. Do not modify existing files; do not commit.
```
