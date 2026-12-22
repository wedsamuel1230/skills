# Verification (traceability)

**Feature:** 2026-12-22 mega-improvement
**Date:** 2026-12-22
**Status:** pending

Every requirement maps to a ticket, a cross-platform check and evidence. Flip `passes` only with recorded output.

## Traceability

| Req | Requirement | Ticket(s) | Check command | Evidence | Status |
|---|---|---|---|---|---|
| R1 | Cross-platform installer, canonical targets, flags, copy-only | T01 | `python scripts/verify.py` (installer smoke, temp `--home`) | pending | pending |
| R2 | Portable verify/feature/bank scripts, fail-closed gates | T02 | `python scripts/verify.py`; `python scripts/verify_feature.py 2026-12-22-mega-improvement` | pending | pending |
| R3 | CI matrix 3 OSes, SHA-pinned actions, smoke + parity | T03 | CI workflow run on ubuntu/macos/windows | pending | pending |
| R4 | Pinned sources/lock, reviewed sync PR, symlink-safe, licenses, openai.yaml, warning | T04 | `python scripts/sync-skills.py --check`; `python scripts/verify.py` | pending | pending |
| R5 | Eval schema all 17 skills, negatives/Cantonese, outcome gates, 3-trial live | T05 | `python scripts/eval_skills.py --static`; `python scripts/eval_skills.py --outcome` | pending | pending |
| R6 | Description overrides, budget <=5,000, bodies unchanged, NOTICE | T06 | `python scripts/eval_skills.py --static` | pending | pending |
| R7 | writing-plans optional, count 17, manifests updated | T07 | `python scripts/verify.py` count/manifest checks | pending | pending |
| R8 | RULES.md, slim AGENTS.md/template, targets, `/setup` | T08 | `python scripts/verify.py` presence checks | pending | pending |
| R9 | Verify generator, Learn ladder, playbook-to-todo, fresh-context review | T08 | `python scripts/verify.py`; generator temp-dir test | pending | pending |
| R10 | Docs/release aligned, dates, counts, rating, CHANGELOG 0.3.0, plugin 0.3.0 | T09 | `python scripts/verify.py` docs checks | pending | pending |
| R11 | Verify/Learn closure, rating, zip integrity | T10 | `python scripts/verify.py --check closure`; `unzip -t` | pending (T10 zip + `unzip -t`) | pending |

## Edge cases

| Edge | Ticket | Check | Evidence | Status |
|---|---|---|---|---|
| Paths with spaces | T01 | temp path containing space | pending | pending |
| `--force` guard | T01 | out-of-root deletion rejected | pending | pending |
| `--home` temp isolation | T01 | real home untouched | pending | pending |
| No clobber without `--force` | T01 | existing file preserved | pending | pending |
| CRLF `.ps1` vs LF scripts | T01/T03 | `.gitattributes` + normalized parity | pending | pending |
| Fail-closed pending gate | T02 | `passes:false` exits non-zero | pending | pending |
| Missing runtime message | T01 | probe failure prints guidance, non-zero | pending | pending |
| Empty/blank artifact rejection | T02 | validator fails blank files | pending | pending |
| Symlink in upstream | T04 | sync safe/report test | pending | pending |

## Acceptance checklist

- [ ] Every R1-R11 row has a check that can fail.
- [ ] Every edge case has recorded evidence.
- [ ] All status flips backed by command output.
- [ ] No check deleted or narrowed to make the table green.
- [ ] Full suite ran once after the last edit.
- [ ] Fresh-context review against exact commit recorded.
- [ ] Parked live questions (1-3, 7-9) remain marked parked.
