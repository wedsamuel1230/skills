# Active Context

## Agent Context

Portable skills kit (17 pinned upstream snapshots + seven-stage pipeline), not an application. Root skill folders are read-only snapshots; plans and evidence live under `memory-bank/plans/`. The stdlib installer targets omp, Claude Code, Codex, AntiGravity and project-local agents on Windows, macOS and Linux.

## Current Task

2026-12-22 mega-improvement (T01-T10) is closed. Historical ratings: prior plain-agent **85/100 (B)** at `25a8f63`, historical external **84.0/100 (B)** at `f95dfe4`, prior external re-rating **86.5/100 (B)** at `4253dd7`. Current recorded rating: independent external fresh-context **88.0/100 (B)** final rating on frozen `eb5e88cd62ab65ee832e70de16daff6645282687` (`evidence/rater/raw-report-2026-12-23-final.md`, sha256 `9d79b7e4...`, prompt/metadata final alongside; criteria 14/14/17/13.5/8.5/9/8.5/3.5). No Grade A claim.

`memory-bank/plans/2026-12-23-real-project-a-grade/` (Ledgerly validation at `D:/Github/skills-e2e-project-2026-12-23`) is complete through T07/T08 evidence:

- Ledgerly CSV export end to end at final commit `49c3cc0e887b6f1645d3e624f6ae221c31c6cede`: 60 tests, 10/10 gates, evidence pack in `evidence/e2e/` (all 24 plan files, 3 docs subset and generated skill byte-identical to the new Ledgerly HEAD).
- Bounded live trigger eval 2026-12-23 on pinned `opencode-go/deepseek-v4.1-flash` (`omp/19.8.9`, 68 cases × 3 trials): original run 68/68 cases, 204/204 trials, 17 skills avg 1.00 (`evals/results-live-2026-12-23.md`; aggregate result tables only, preserved historical). Official raw-answer-backed rerun (`--raw`): 68/68 cases ≥0.5, **203/204 trials**; `implement-pos-en-train` 2/3 (third trial chose `none`), implement avg 0.92, other 16 skills 1.00; 204 raw JSONL records, 0 parse errors, 0 secrets, no cherry-pick (`evals/results-live-2026-12-23-rerun.md`, `evidence/live/raw-live-2026-12-23.jsonl.gz` sha256 `13c355b9...`, `evidence/live/raw-live-2026-12-23.md`). Second-model subset 24 calls: 18/24 correct, 2 parsed wrong, 4 unparseable, one 0/2 (`evals/results-live-copilot-gpt-4o-mini-2026-12-23.md`). Harness session observed `skill://grilling` loaded/followed (`evidence/live/harness-2026-12-23.md`; counts corrected to 286/294 parsed `<skills>` entries out of 362/370 total rendered bullet lines). Task-level A/B 12 runs: 6/6 vs 6/6, **0.0 pp lift** ceiling, no skill reads in kit runs; hidden test code, raw per-run outputs and harness JSONL are preserved under `evidence/live/artifacts/` (194 files, `MANIFEST.md` with sha256, secret scan clean; limits: single model, small ceiling tasks, no positive lift). Real GNU Bash 3.2.57 Linux proof recorded (`evidence/bash32-2026-12-23.md`: syntax 6/6, installer 53/0, verification 50/0, static 66/66); Docker Linux container proof recorded (`evidence/docker-2026-12-23.md`: Docker Desktop 28.4.0, Debian 13, bash 5.2.37, Python 3.11.14; bash -n 6/6, installer 53/0, verification 50/0, static 66/66, feature help).
- Release archive: the archive inspected by the 88.0 rater (`D:/Github/skills-2026-12-23.zip`, SHA-256 `7b681d0bf9f5757378edb4e2f9da755d5a69d3d1f9fa3df831057138833cbaf8`, 3,251,954 bytes, 459 entries/files, 19 `SKILL.md`, 0 parity diffs vs `eb5e88c` export) is historical/superseded after round-4 fixes. The final release archive `D:/Github/skills-2026-12-23.zip` is rebuilt from this frozen final commit after round-4 fixes. Exact SHA-256, size, entries, integrity and parity are recorded in external sidecar `D:/Github/skills-2026-12-23.zip.sha256` outside the archive; no old hash/size is claimed current. No in-repo checksum file is relied on.

**Round-4 corrections applied after the 88.0/B report are in this frozen tree:** current rating/pointers updated; harness doc and artifact manifest counts corrected to 286/294 parsed `<skills>` entries out of 362/370 total rendered bullet lines; stale-claim checks/probes extended for historical/future-wrapped, planned-follow-up, mixed live-completion and Docker contradictions; raw report preserved unchanged; official raw-answer-backed rerun (203/204 trials; implement 2/3, implement 0.92, other 16 skills 1.00; raw JSONL preserved, no cherry-pick) and Docker Linux proof integrated; docs checks green. Next step is a new external fresh-context rating of the corrected final tree. No new score or Grade A is claimed; no push.

## Pending (parked only)

- [ ] Live Codex/AntiGravity runtime — parked (Codex exec blocked 403; AntiGravity CLI absent).
- [ ] Remote CI matrix and any push — parked; needs Wed's confirmation.
- [ ] Real macOS runtime — parked (Bash 3.2.57 Linux and Docker Linux proofs are recorded).
- [ ] Human manual Ledgerly UI visual/mobile and spreadsheet-open checks — parked (`Manual: not performed`).
- [ ] Further paid evaluations and a new external fresh-context rating of the corrected final tree — require separate approval and a pinned model.

## Recovery Instructions

Read `RULES.md`, `PIPELINE.md` and `memory-bank/SESSION.md`; then this plan's `plan.md`, `verification.md`, `risks.md`, `evidence/kit-review-fresh.md` and `evidence/zip-2026-12-23.md`. Run `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` to confirm the baseline. Ledgerly is managed by its own tickets and is not edited from this repo. Do not push, claim Grade A, or claim parked items without recorded output.

---
*Last Updated: 2026-12-23*
