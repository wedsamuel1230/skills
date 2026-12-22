# Verification (traceability)

**Feature:** <feature>
**Date:** YYYY-MM-DD
**Reviewed commit:** <commit SHA>

"Done" is checkable here: every requirement maps to a ticket, a check and evidence.

## Traceability

| Req ID | Requirement | Ticket | Check / test | Evidence | Status |
|---|---|---|---|---|---|
| F1 | | 01 | | | pending |

## Fresh-context review

- Reviewer (fresh context, e.g. omp `reviewer` subagent):
- Exact commit SHA:
- Findings and resolutions:

Self-review is not sole evidence.

## Acceptance checklist

- [ ] Every requirement row has a check that could fail (machine gate or named manual check).
- [ ] Evidence records command + result, or `Manual: <check>` for human/hardware checks.
- [ ] Scripted and human/hardware evidence are labelled separately; manual evidence is not presented as automated proof.
- [ ] A fresh-context reviewer checked the exact commit SHA and findings are recorded.
- [ ] Every status flip is backed by recorded output.
- [ ] No row was deleted or edited to make the table green.
- [ ] Parked live questions are not marked verified.
- [ ] The full check suite ran once after the last edit.

## `features.json`

Machine-readable form of the rows. Flip only `passes` after verification.
