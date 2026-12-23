# Plan: improvement follow-up

**Feature:** 2026-12-23-improvement-followup
**Date:** 2026-12-23
**Flow:** multi-session (Discover → Define → Plan → Build tickets → Verify → Learn)

## Execution order

1. **T01** stale evidence/claims + docs-claims check.
2. **T02** context-budget measurement + description budget/manual confirmation.
3. **T03** evidence export-ignore + README one-page entry (depends on T01 docs facts).
4. **T04** verifier responsibility split + file-length gate (depends on T01/T03 check updates).
5. **T05** paired A/B eval harness/tasks + free-model run or honest park (after docs/checks stabilize).
6. **T06** fresh-context review/re-rate + memory/rating/archive finalization (depends on T01–T05).

## Working rules

- One ticket at a time; run targeted check, then full `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py`; keep changes scoped.
- Add a failing check/probe for each defect before fixing where the repo's tests support it.
- Do not modify raw reports or historical raw data.
- Commit ticket-by-ticket only when checks are green; no push.
- Record exact counts and parked items; update `activeContext.md` before compaction and `SESSION.md` at Learn.

## Ticket artifacts

All tickets, acceptance criteria, and dependencies live in `tickets.md`.
