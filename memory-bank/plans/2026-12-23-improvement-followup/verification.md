# Verification (traceability)

**Feature:** 2026-12-23-improvement-followup
**Date:** 2026-12-23
**Status:** in progress (T01 verified; T02–T06 pending)

| Req | Requirement | Ticket | Check / evidence | Status |
|---|---|---|---|---|
| R1 | Post-AD archive/evidence/risk/doc-trim/live-summary claims are current or historical | T01 | `check_docs_claims.py` red pre-fix 1/3 → green 4/0; verify 443/0; docs 157/0; T01 commit `pending` | verified |
| R2 | Context budget is measured; manual-only confirmed; descriptions bounded without eval regression | T02 | `docs/context-budget.md` (17 rows; 8 auto 552/2,000 tokens, 9 manual); `context_budget.py --check` PASS; docs-claims 5/0; verify 444/0; static 66/66; outcome 7/0/0; per-skill description rewrite parked (root parity/upstream snapshot rule) | verified (measurement/manual; trim parked) |
| R3 | Evidence is layered out of release archive; README one-page entry | T03 | `.gitattributes` export-ignore; worktree archive 241 files/0 evidence vs repo 505 evidence files; payload install 17 skills/10 commands + static 48/48 + outcome 7/0/0 + bank 8/0; verify 445/0; docs-claims 5/0 | verified |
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
