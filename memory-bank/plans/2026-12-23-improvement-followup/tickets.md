# Tickets: improvement follow-up

**Feature:** 2026-12-23-improvement-followup
**Date:** 2026-12-23
**Status:** published; blockers marked

## T01 — Fix rater-12 stale evidence/claims and add docs-claims check

**Blocked by:** none.
**Files:** `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/zip-2026-12-23.md`, `plan.md`/`verification.md` R15, `risks.md` R19, `evidence/docs-trim-2026-12-23.md`, `evidence/live/summary.md`, `evidence/live/harness-2026-12-23.md`, `docs/rating-history.md`, `scripts/verify_docs.py` or new `scripts/check_docs_claims.py`, verify checks/probes.

**Acceptance criteria**
- [x] Archive evidence names current final frozen commit AD as source; AB/Z/W archive claims are historical; external sidecar remains authoritative.
- [x] R19, docs-trim line counts, live summary banner, and harness wording match actual files; no stale "current 88.5/B at T" claim.
- [x] New docs-claims check verifies metrics/archive source/historical wording and fails on the pre-fix stale claims.
- [x] Full suite passes; raw reports/review appends untouched.

## T02 — Context budget table, description slimming, manual-only confirmation

**Blocked by:** T01.
**Files:** `docs/context-budget.md` (or existing docs location), `overrides/descriptions.json` only if trimming is safe, context/verify checks, `README.md` link.

**Acceptance criteria**
- [x] A measurement table reports each bundled skill's L1 description size/tokens, body bytes/lines, auto/manual status, and total listing vs 1% budget.
- [ ] 9 manual-only skills are confirmed (`disable-model-invocation: true`); auto descriptions are bounded to target budget without losing trigger words (static/outcome evals still pass). **Measured:** 8 auto / 9 manual; auto L1 ~552/2,000 heuristic tokens; per-skill 55–74 tokens. Description rewrite is parked because root `SKILL.md` parity is enforced and upstream snapshots are copy-only; no root edits made.
- [x] Check/script keeps table and metadata consistent; no root skill folder edits.

## T03 — Evidence layering, export-ignore, README entry

**Blocked by:** T01.
**Files:** `.gitattributes`, release/archive checks, `README.md`, `MANIFEST.md`/`HANDOVER.md` as needed.

**Acceptance criteria**
- [x] Large historical evidence paths are excluded from `git archive`/release zip via `export-ignore` while remaining in the repo (verified export 241 files/0 evidence vs 505 repo evidence files).
- [x] Archive/sidecar build rules and checks agree with excluded paths; archive remains installable/payload-valid (payload 17 skills/10 commands, static 48/48, outcome 7/0/0, bank 8/0); no historical evidence deleted.
- [x] README gives one authoritative entry for current usage and links evidence/history rather than duplicating it; relative links pass (verify 445/0).

## T04 — Split verify.py by responsibility and add file-length gate

**Blocked by:** T01/T03.
**Files:** `scripts/verify.py` + new modules; `scripts/check_file_lengths.py` or verifier check; docs/checks/metrics.

**Acceptance criteria**
- [ ] `verify.py` is a thin dispatcher; installer/payload, verification, supply-chain, lifecycle/closure checks live in focused modules.
- [ ] All `.py` files compile; full verify count/exit behavior preserved; targeted category checks pass.
- [ ] A file-length check fails when a non-allowlisted Python file exceeds the limit; existing large files are allowlisted to shrink only.

## T05 — 20-task paired A/B eval harness and free-model run/park

**Blocked by:** T02/T04 (stable docs/checks).
**Files:** `evals/tasks/` or `evals/task_ab/`, `scripts/eval_tasks.py`, evidence output, evals README.

**Acceptance criteria**
- [ ] 20 reproducible tasks with executable verifiers (no LLM judge), including failure-history tasks.
- [ ] Paired runner supports with-kit vs without-kit × 3 trials, records model/version/date/prompt hash, pass^3, paired delta, cost/rework fields, raw artifacts.
- [ ] Free model reachability is checked; if a free/local model is available, run and record honest results; if unavailable, park with exact reason and keep harness runnable/tested.
- [ ] Harmful/Ineffective/Golden classification rules documented; no general lift claim from small samples.

## T06 — Fresh-context double review/re-rate and memory update

**Blocked by:** T01–T05.
**Files:** `RATING.md`, `RATING-EVIDENCE.md`, `docs/rating-history.md`, evidence/rater records if available, `activeContext.md`, `SESSION.md`, `logs/2026-12-23.md`, `convergence.md`, release archive/sidecar.

**Acceptance criteria**
- [ ] Fresh-context reviewer audits exact final commit and records findings; fix blockers before final freeze.
- [ ] New independent rating (or honest unavailable/parked state) recorded with boundaries; prior ratings preserved historically; no Grade A claim.
- [ ] Full verify/features/bank/archive checks green; final commit/archive/sidecar consistent; SESSION `Verified` names commands/results.
