# Active Context

## Agent Context

Portable skills kit (17 pinned upstream snapshots + seven-stage pipeline), not an application. Root skill folders are read-only snapshots; plans and evidence live under `memory-bank/plans/`. The stdlib installer targets omp, Claude Code, Codex, AntiGravity and project-local agents on Windows, macOS and Linux.

## Current Task

2026-12-22 mega-improvement (T01-T10) is closed: prior fresh plain-agent rating **85/100 (B)** (`25a8f63`) is historical, and release zip `D:/Github/skills-2026-12-22.zip` is built and integrity-verified.

`memory-bank/plans/2026-12-23-real-project-a-grade/` (kit validation on Ledgerly, `D:/Github/skills-e2e-project-2026-12-23`) is complete through T07/T08 evidence:

- Ledgerly CSV export end to end at final commit `43c208c8f0e1a600855480df851127c756bf5d07` (60 tests, 10/10 gates, pack in `evidence/e2e/`).
- Bounded live trigger eval recorded 2026-12-23 on pinned `opencode-go/deepseek-v4.1-flash` (`omp/19.8.9`, 3 trials): 68/68 cases, 204/204 trials, 17 skills avg 1.00 (`evals/results-live-2026-12-23.md`, `evidence/live/`).
- Kit fresh review/re-review chain closed at `cd008aa` (`ready for external rating`); external fresh-context rating recorded **84.0/100 (B)** on frozen `f95dfe4` — raw report `evidence/rater/raw-report-2026-12-23.md` with prompt `evidence/rater/prompt-2026-12-23.md` and metadata `evidence/rater/metadata-2026-12-23.md` (prior 85/B at `25a8f63` historical; no Grade A claim; `RATING.md` carries the current 84.0/B).

Round-2 evidence is committed (commit A): real GNU Bash 3.2.57 Linux runtime (`evidence/bash32-2026-12-23.md`); harness-level omp session observing `skill://grilling` (`evidence/live/harness-2026-12-23.md`); task-level A/B 12 runs, 6/6 vs 6/6, **0.0 pp lift** ceiling (`evidence/live/ab-2026-12-23.md`); gpt-4o-mini subset 11/12 cases ≥0.5, 18/24 correct, 2 parsed wrong, 4 unparseable, one 0/2 (`evidence/live/results-live-copilot-gpt-4o-mini-2026-12-23.md`, copied to `evals/`); kit polish (`evidence/kit-polish-2026-12-23.md`). R2 review fixes R2-01..R2-06 and final R2-07/R2-08 docs are fixed in frozen source commit E `c97f5e50df60ccfb6b782e940ed492eb03c6a584`; release zip `D:/Github/skills-2026-12-23.zip` built from E's committed tree via `git archive` export: 693,546 bytes, 262 entries/files, 19 SKILL.md, sha256 `311242d4a85ad04a6e7b272fa3c154d6fa21533a82c2a84d593d5da58fc97ab5`, `unzip -t`/`testzip` OK, 0 parity diffs vs E export; recorded in `evidence/zip-checksum-2026-12-23.md` added in the immediate post-build commit F (the archive cannot contain its own checksum; see `evidence/zip-2026-12-23.md`).

**Next step:** fresh kit re-review of the final R2 HEAD (commit F), then a new external fresh-context rating; no Grade A/new score claim until recorded. No zip rebuild after commit F; no push.

## Pending (parked only)

- [ ] Fresh kit re-review of final R2 HEAD (commit F) and new external fresh-context re-rating (new score deferred).
- [ ] Live Codex/AntiGravity runtime — parked (Codex exec blocked 403; AntiGravity CLI absent).
- [ ] Remote CI matrix and any push — parked; needs Wed's confirmation.
- [ ] Real macOS and Docker Linux runtime — parked (Bash 3.2.57 Linux is recorded).
- [ ] Human manual Ledgerly UI visual/mobile and spreadsheet-open checks — parked (`Manual: not performed`).
- [ ] Further paid evaluations — require separate approval and a pinned model.

## Recovery Instructions

Read `RULES.md`, `PIPELINE.md` and `memory-bank/SESSION.md`; then this plan's `plan.md`, `verification.md`, `risks.md`, `evidence/kit-review-fresh.md` and `evidence/zip-2026-12-23.md`. Run `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` to confirm the baseline. Ledgerly is managed by its own tickets and is not edited from this repo. Do not push, claim Grade A or claim parked items without recorded output. No zip rebuild after commit F.

---
*Last Updated: 2026-12-23*
