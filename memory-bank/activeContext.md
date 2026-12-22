# Active Context

## Agent Context

Portable skills kit (17 pinned upstream snapshots + seven-stage pipeline), not an application. Root skill folders are read-only snapshots; plans and evidence live under `memory-bank/plans/`. The stdlib installer targets omp, Claude Code, Codex, AntiGravity and project-local agents on Windows, macOS and Linux.

## Current Task

2026-12-22 mega-improvement (T01-T10) is closed: prior fresh plain-agent rating **85/100 (B)** (`25a8f63`) historical, release zip `D:/Github/skills-2026-12-22.zip` built and integrity-verified. Current recorded rating is external fresh-context **84.0/100 (B)** on frozen `f95dfe4` (`RATING.md`, raw report `evidence/rater/raw-report-2026-12-23.md`); round-2 evidence is committed and awaits a new external re-rating (no Grade A/new score claim).

`memory-bank/plans/2026-12-23-real-project-a-grade/` (kit validation on Ledgerly, `D:/Github/skills-e2e-project-2026-12-23`) is complete through T07/T08 evidence:

- Ledgerly CSV export end to end at final commit `43c208c8f0e1a600855480df851127c756bf5d07` (60 tests, 10/10 gates, pack in `evidence/e2e/`).
- Bounded live trigger eval recorded 2026-12-23 on pinned `opencode-go/deepseek-v4.1-flash` (`omp/19.8.9`, 3 trials): 68/68 cases, 204/204 trials, 17 skills avg 1.00 (`evals/results-live-2026-12-23.md`, `evidence/live/`).
- Kit fresh review at `e23a5f1` (F-01..F-07) and re-review at `f686e4b` (N-01..N-03) fixed; final re-review at `cd008aa` returned **ready for external rating** (`evidence/kit-review-fresh.md`). External raw rating report recorded under `evidence/rater/raw-report-2026-12-23.md`: **84.0/100 (B)** on frozen `f95dfe4`; `RATING.md` now carries that current rating and the prior 85/B as historical; no Grade A claim.

External fresh-context rating recorded 2026-12-23: **84.0/100 (B)** on frozen `f95dfe460aecc50ee044761c4c6eebf243f2139c`, raw report `evidence/rater/raw-report-2026-12-23.md` with metadata `evidence/rater/metadata-2026-12-23.md` and prompt `evidence/rater/prompt-2026-12-23.md` (prior 85/B at `25a8f63` is historical; no Grade A claim). Round-2 remediation evidence is complete and committed as commit A `7c1dfc5163d2a3e7f084c81c37a9f4b33990db5b`: real GNU Bash 3.2.57 Linux runtime (`evidence/bash32-2026-12-23.md`); harness-level omp session observing `skill://grilling` (`evidence/live/harness-2026-12-23.md`); task-level A/B 12 runs, 6/6 vs 6/6, **0.0 pp lift** ceiling (`evidence/live/ab-2026-12-23.md`); gpt-4o-mini subset 11/12 cases ≥0.5, 18/24 correct, 2 parsed wrong, 4 unparseable, one 0/2 (`evidence/live/results-live-copilot-gpt-4o-mini-2026-12-23.md`, copied to `evals/`); kit polish (`evidence/kit-polish-2026-12-23.md`). R2 review fixes (R2-01..R2-06) committed at commit C `6ab34305dd757a7e756bb459edea29af6333bd5a`; release zip `D:/Github/skills-2026-12-23.zip` rebuilt from committed tree at commit C: 689,077 bytes, 262 entries/files, 19 SKILL.md, sha256 `95037753c6fa53fa978b9d6c84f3717c3a96183161ec43edc2dc58ee92ab0590`, `unzip -t` OK, `testzip` None, 0 parity diffs vs `git archive` export (`evidence/zip-2026-12-23.md`); docs closure commit D records it.

**Round-2 review remediation (2026-12-23, commit C `6ab34305dd757a7e756bb459edea29af6333bd5a`):** corrected second-model count to 18/24 correct (2 parsed wrong, 4 unparseable, one 0/2) across docs/evidence; copied second-model results into `evals/results-live-copilot-gpt-4o-mini-2026-12-23.md` (sha256 matches); recorded rater prompt/metadata (`evidence/rater/prompt-2026-12-23.md`, `evidence/rater/metadata-2026-12-23.md`); fixed stale rating/zip current-state wording; added eval-reference existence check to `scripts/verify.py`; release zip rebuilt from committed tree at commit C and docs closure commit D records it.

**Next step:** commit D records the committed-tree LF zip and R2 closure; then fresh kit re-review of final HEAD D and a new external fresh-context rating remain deferred; no Grade A/new score claim until recorded. No zip rebuild after D; no push.

## Pending (parked only)

- [ ] New external fresh-context re-rating after commit B re-review (new score deferred).
- [ ] Live Codex/AntiGravity runtime — parked (Codex exec blocked 403; AntiGravity CLI absent).
- [ ] Remote CI matrix and any push — parked; needs Wed's confirmation.
- [ ] Real macOS and Docker Linux runtime — parked (Bash 3.2.57 Linux is recorded).
- [ ] Human manual Ledgerly UI visual/mobile and spreadsheet-open checks — parked (`Manual: not performed`).
- [ ] Further paid evaluations — require separate approval and a pinned model.

## Recovery Instructions

Read `RULES.md`, `PIPELINE.md` and `memory-bank/SESSION.md`; then this plan's `plan.md`, `verification.md`, `risks.md` and `evidence/kit-fixes-2026-12-23.md`. Run `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` to confirm the baseline. Ledgerly is managed by its own tickets and is not edited from this repo. Do not push, claim Grade A or claim parked items without recorded output.

---
*Last Updated: 2026-12-23*
