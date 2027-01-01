# Convergence

**Feature:** 2027-01-01-wed-mode-system
**Date:** 2027-01-01
**Status:** in progress

Not converged. The integrator finalizes this file after comparing spec, plan, tickets, verification and the actual code/pack on the branch; gaps must be appended as tasks, not waived.

## Compared

- `spec.md` — deliverables M0-M4, invocation axis, config, Jev shadow, discipline, how/why, packaging.
- `plan.md` — milestones M0-M4, gates and kill-test links.
- `tickets.md` — M0-01..M4-05 with blockers and acceptance criteria.
- `verification.md` — R1-R18 traceability, planned checks, pending statuses.
- `principles.md` / `risks.md` / `features.json` — non-negotiables, K1-K14 kill tests, offline gates.
- Code/pack on `feat/wed-mode-system` — packs/wed-mode skills, scripts/wed_*.py, templates, evals, integration changes (to be inspected by the integrator).

## Gaps to compare (open until integrator closes them)

| ID | Severity | Gap / comparison question | Appended ticket / action | Status |
|---|---|---|---|---|
| G1 | major | Spec vs code: all 7 pack skills exist with exact descriptions, required manual flags, LICENSE + `agents/openai.yaml`, and self-contained references; no user-invoked -> user-invoked call edge | M1-01, M1-02, M1-03, M3-01, M3-02, M4-01; audit required | open (not yet compared) |
| G2 | major | Spec vs code: `scripts/wed_config.py`, `scripts/wed_bootstrap.py`, `scripts/eval_regressions.py`, `scripts/eval_jev_shadow.py` behave as specified (stdlib, cross-platform, no network, fail-closed); templates valid | M1-02, M1-03, M3-01, M2-01; run checks and review | open (not yet compared) |
| G3 | major | Jev shadow evidence: 20 labelled cases valid offline; live measurement recorded only from a real run; without key/approval it stays PENDING and auto stays disabled; `authorizes: false` and L3 non-downgrade proven | M2-01, M2-02, M2-03 | open (live parked PENDING; offline to be run) |
| G4 | major | Integration completeness: installer/verifier/evals support pack skills; all counts/parity/description budget/docs metrics consistent; root README index/wed-mode/Jev status/validator usage; root skill folders untouched | M4-04 | open (pending integration) |
| G5 | major | Final verification: `python scripts/verify.py` and `python scripts/verify_feature.py 2027-01-01-wed-mode-system` run with recorded output; Windows Bash path regression fixed (M0-01) and stale counts refreshed (M0-02); no green claim before output | M0-01, M0-02, M4-05 | open (pending runs) |
| G6 | major | Packaging completeness: `pack.json`, README, CHANGELOG, VERSION, SCOPE.md, `.out-of-scope`, LICENSE, changeset, `sources.lock.json` content hashes filled (no fabricated upstream SHAs); copy-only/no telemetry/no auto-overwrite verified | M4-03, M4-04 | open (content hashes pending integrator) |
| G7 | minor | Process gates: fresh-context two-axis review on exact commit; converge comparison itself; memory bank/SESSION updated honestly; parked items excluded | M4-05 | open (pending finalization) |
| G8 | minor | Documentation consistency: `PIPELINE.md`/`README.payload.md`/`HANDOVER.md`/`memory-bank/projectbrief.md`/`.omp/skills/verify-skills-kit/SKILL.md` counts, ADR immutability conflict note, bootstrap pointer | M0-02, M4-02, M4-04 | open (pending updates) |

## Result

- [ ] Every spec deliverable (M0-M4) maps to a ticket, a check and recorded evidence.
- [ ] No implementation gap remains; every gap found by the integrator is appended to `tickets.md` (new task), not deleted or waived.
- [ ] Every requirement in `verification.md` has a check/evidence entry and an honest status (verified only with recorded output; pending/parked otherwise).
- [ ] Kill tests K1-K14 run and results recorded; failures handled, not hidden.
- [ ] Parked items (live Jev shadow, remote CI/push, publish/register/delete, paid calls) excluded from verified claims.
- [ ] Fresh-context review completed on the exact commit; Critical findings resolved.
- [ ] No green or CI-passed claim without recorded command output.

A pass is `Status: converged` and is set only by the integrator after the code/spec/plan/tasks comparison and final verification evidence exist. Until then this stays `in progress`.
