# Active Context

## Agent Context

Portable skills kit (17 pinned upstream snapshots + seven-stage pipeline), not an application. Root skill folders are read-only snapshots; plans and evidence live under `memory-bank/plans/`. The stdlib installer targets omp, Claude Code, Codex, AntiGravity and project-local agents on Windows, macOS and Linux.

## Current Task

2026-12-22 mega-improvement (T01-T10) is closed. Historical ratings: prior plain-agent **85/100 (B)** at `25a8f63`, historical external **84.0/100 (B)** at `f95dfe4`. Current recorded rating: external fresh-context **86.5/100 (B)** re-rating on frozen `4253dd70d087441b4318253f845d10e26ec9e3c2` (`evidence/rater/raw-report-2026-12-23-rerating.md`, sha256 `ec9f0974...`, prompt/metadata alongside; criteria 14/13.5/17/13.5/8.5/8.5/8/3.5). No Grade A claim.

`memory-bank/plans/2026-12-23-real-project-a-grade/` (Ledgerly validation at `D:/Github/skills-e2e-project-2026-12-23`) is complete through T07/T08 evidence:

- Ledgerly CSV export end to end at final commit `43c208c8f0e1a600855480df851127c756bf5d07`: 60 tests, 10/10 gates, evidence pack in `evidence/e2e/`.
- Bounded live trigger eval 2026-12-23 on pinned `opencode-go/deepseek-v4.1-flash` (`omp/19.8.9`, 68 cases × 3 trials): 68/68 cases, 204/204 trials, 17 skills avg 1.00 (`evals/results-live-2026-12-23.md`). Second-model subset 24 calls: 18/24 correct, 2 parsed wrong, 4 unparseable, one 0/2 (`evals/results-live-copilot-gpt-4o-mini-2026-12-23.md`). Harness session observed `skill://grilling` loaded/followed (`evidence/live/harness-2026-12-23.md`). Task-level A/B 12 runs: 6/6 vs 6/6, **0.0 pp lift** ceiling, no skill reads in kit runs, summary-only artifacts/limits (`evidence/live/ab-2026-12-23.md`). Real GNU Bash 3.2.57 Linux proof recorded (`evidence/bash32-2026-12-23.md`: syntax 6/6, installer 53/0, verification 50/0, static 66/66).
- Current release archive path `D:/Github/skills-2026-12-23.zip`; round-3 final zip will be built from the frozen final commit after fresh final review at H and review append I, and checksum/size/entries/integrity recorded in external sidecar `D:/Github/skills-2026-12-23.zip.sha256` (outside the archive). The archive inspected by the 86.5 rater was an earlier build and is historical/superseded; no old checksum/size is claimed as current.

**Round-3 remediation integrated in commit H (this commit; SHA in git log):** fixed stale current-state docs and marked old evidence snapshots historical; added current-state stale-claim checks in `scripts/verify.py`; updated RATING/RATING-EVIDENCE and rater audit trail; preserved A/B audit artifacts under `evidence/live/artifacts/`; switched zip docs to final-commit build + external sidecar; updated activeContext/SESSION pointers; retired the stale in-repo checksum file. Next step: fresh final kit re-review at H, commit the review append as I, then build the final release zip from I's committed tree with external sidecar `D:/Github/skills-2026-12-23.zip.sha256` and freeze at I; further external fresh-context rating follows; no new score/Grade A claimed until recorded. No push.

## Pending (parked only)

- [ ] Live Codex/AntiGravity runtime — parked (Codex exec blocked 403; AntiGravity CLI absent).
- [ ] Remote CI matrix and any push — parked; needs Wed's confirmation.
- [ ] Real macOS and Docker Linux runtime — parked (Bash 3.2.57 Linux proof is recorded).
- [ ] Human manual Ledgerly UI visual/mobile and spreadsheet-open checks — parked (`Manual: not performed`).
- [ ] Further paid evaluations and a new external fresh-context rating — require separate approval and a pinned model.

## Recovery Instructions

Read `RULES.md`, `PIPELINE.md` and `memory-bank/SESSION.md`; then this plan's `plan.md`, `verification.md`, `risks.md`, `evidence/kit-review-fresh.md` and `evidence/zip-2026-12-23.md`. Run `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` to confirm the baseline. Ledgerly is managed by its own tickets and is not edited from this repo. Do not push, claim Grade A, or claim parked items without recorded output.

---
*Last Updated: 2026-12-23*
