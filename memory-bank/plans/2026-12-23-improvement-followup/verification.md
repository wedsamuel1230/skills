# Verification (traceability)

**Feature:** 2026-12-23-improvement-followup
**Date:** 2026-12-23
**Status:** in progress (T01 verified; T02–T06 pending)

| Req | Requirement | Ticket | Check / evidence | Status |
|---|---|---|---|---|
| R1 | Post-AD archive/evidence/risk/doc-trim/live-summary claims are current or historical | T01 | `check_docs_claims.py` red pre-fix 1/3 → green 4/0; verify 443/0; docs 157/0; T01 commit `pending` | verified |
| R2 | Context budget is measured; manual-only confirmed; descriptions bounded without eval regression | T02 | `docs/context-budget.md` + static 66/66 + outcome 7/0/0 | pending |
| R3 | Evidence is layered out of release archive; README one-page entry | T03 | `.gitattributes` export-ignore test, archive parity, link checks | pending |
| R4 | Verifier split is behavior-preserving and file-length gated | T04 | full verify + `verify_feature.py` + file-length probe | pending |
| R5 | 20-task paired A/B harness works; free-model run recorded or parked honestly | T05 | task verifiers, paired runner tests, raw output/evidence or parked reason | pending |
| R6 | Fresh review/re-rate recorded honestly; no Grade A claim | T06 | reviewer report, RATING/memory updates, archive/sidecar | pending |

## Acceptance checklist

- [ ] All ticket acceptance criteria verified with recorded commands.
- [ ] Full `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py`, feature gates, bank, static/outcome evals, compile/shell checks pass.
- [ ] Fresh-context reviewer against final commit; findings fixed or recorded.
- [ ] Raw reports/history/Ledgerly untouched; no push.

## Parked / not verified

- Remote CI/macOS/Codex/AntiGravity/manual UI remain parked unless separately authorized.
- Paid/live model calls are not run; free-model availability may park T05.
