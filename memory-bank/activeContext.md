# Active Context

## Agent Context

Portable skills kit (17 pinned upstream snapshots + seven-stage pipeline), not an application. Root skill folders are read-only snapshots; plans/evidence live under `memory-bank/plans/`. Stdlib installer targets omp, Claude Code, Codex, AntiGravity and project-local agents on Windows/macOS/Linux. Packaged skills: 8 model-invocable in this harness; 9 are `disable-model-invocation: true` manual-only commands.

## Current Task

Current recorded rating: independent external fresh-context **85.5/100 (B)** verdict at frozen commit K `ecff964681c5be5cd6f034bd7337085ad0d9b912` (`evidence/rater/raw-report-2026-12-23-verdict.md`, sha256 `dfe44702...`, prompt/metadata verdict alongside; criteria W14, I14, V16.5, S14, C8, Continuity 9, Docs 7.5, Eval 2.5). Historical: 88.0/B at `eb5e88c`, 86.5/B at `4253dd7`, 84.0/B at `f95dfe4`, plain-agent 85/B at `25a8f63`. No Grade A claim.

`memory-bank/plans/2026-12-23-real-project-a-grade/` (Ledgerly at `D:/Github/skills-e2e-project-2026-12-23`) is at Ledgerly HEAD `49c3cc0e887b6f1645d3e624f6ae221c31c6cede` (plan re-review correction): 60 tests, 10/10 gates, evidence pack 24/24 plan files + 3/3 docs + generated skill byte-identical.

- Live evidence: original 68-case synthetic-menu run 204/204 aggregate-only historical; official raw-answer-backed rerun 203/204 trials (implement-pos-en-train 2/3, third `none`; implement avg 0.92, other 16 skills 1.00; 204 raw JSONL records, 0 parse errors, 0 secrets, no cherry-pick); second-model subset 18/24 correct/2 parsed wrong/4 unparseable; harness session `skill://grilling`, counts 286/294 parsed `<skills>` entries out of 362/370 bullet lines; A/B 12 runs null lift 6/6 vs 6/6 with 0 skill reads; Docker Debian 13/bash 5.2.37/Python 3.11.14 and real GNU Bash 3.2.57 proofs; manifest SHA `dfd6e525...` (193 rows + manifest = 194 files).
- Eval realism: earlier 68-case runs are synthetic-menu historical (9/17 skills manual-only `disable-model-invocation: true`; 36/68 cases targeted them and are not auto-trigger claims). Authoritative real-menu run exposed 8 model-invocable skills: **32/32 cases ≥0.5, 96/96 trials**, all 8 avg 1.00, 0 parse errors/secrets; 36 manual-only cases skipped as command-driven (`evals/results-live-2026-12-23-realmodel.md` sha256 `82c1ce32...`, `evidence/live/real-menu-2026-12-23.md`, raw JSONL `f252bc7f...`).
- Round-5 corrections applied after verdict: current rating/pointers to 85.5/B K; manifest hash fixed to `dfd6e525...`; verification 84/deferred/aggregate-only stale wording fixed; Ledgerly current state `49c3cc0` and stale plan-pending note removed; oldest SESSION entries archived to `memory-bank/archive/sessions-2026.md` (latest 10 retained); authoritative real-menu results integrated (32/32 cases, 96/96 trials, 8 model-invocable skills; 36 manual-only skipped). Final release archive is built from this frozen final commit tree (M) with external sidecar `D:/Github/skills-2026-12-23.zip.sha256` outside the archive; K archive (`5d0355567dbeda38513d3c60b165ea5eb45909e694eae7178411bc4b81f527b9`, 3,301,945 bytes, 467 entries/files, 19 `SKILL.md`, 0 parity vs K export) is historical/superseded; no old hash/size/entry numbers claimed current.

Round-5 re-review at L `dabdd975b110b2810d5e2be429416d430ba1bce4` is committed in this frozen tree (commit M); the final release archive is built from this frozen final commit (M) tree; checksum/size/entries/integrity/parity are in external sidecar `D:/Github/skills-2026-12-23.zip.sha256` outside the archive. Next step is a new external fresh-context rating of the corrected tree. Current recorded rating remains **85.5/100 (B)** at K `ecff964`; no push.

## Pending (parked only)

- [ ] Live Codex/AntiGravity runtime — parked.
- [ ] Remote CI matrix and any push — parked; needs Wed's confirmation.
- [ ] Real macOS runtime — parked (Bash 3.2.57 and Docker Linux proofs recorded).
- [ ] Human manual Ledgerly UI/spreadsheet-open checks — parked (`Manual: not performed`).
- [ ] Further paid evaluations/new external rating of corrected tree — require separate approval and pinned model.

## Recovery Instructions

Read `RULES.md`, `PIPELINE.md`, `memory-bank/SESSION.md` (archive index pointer in `memory-bank/archive/sessions-2026.md`), then this plan's `plan.md`, `verification.md`, `risks.md`, `evidence/kit-fixes-2026-12-23.md`, `evidence/kit-review-fresh.md`, `evidence/zip-2026-12-23.md`, and `RATING.md`. Run `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py`. Ledgerly is managed by its own tickets; do not edit without owner coordination. Do not push, claim Grade A, or claim parked items without recorded output.

---
*Last Updated: 2026-12-23*
