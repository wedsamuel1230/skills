# Plan: wed-mode system

**Feature:** wed-mode system
**Date:** 2027-01-01
**Flow:** multi-session L3 (Discover -> Define -> Plan -> Build M0-M4 -> Verify -> Learn)
**Branch:** `feat/wed-mode-system` from `main` (`c47c2ab`), local commits only; no push/PR/remote CI without exact Wed confirmation.
**Status:** implementation in progress; plan artifacts written; evidence pending integration. No gate below is claimed green.

## Goal

Deliver the approved wed-mode system as an additive pack plus supporting scripts/templates/evals: a manual playbook router, setup-once config, explicit invocation axis, Jev decision layer limited to playbook pick + L1/L2/L3 shadow-only and never authorizing, reflect/meditate/diagnose discipline loop, how/why evidence mode, and complete pack metadata — with honest verification.

## Milestones

### M0 — Readiness
- Fix pre-existing Windows Bash path failure in the verifier's PCB eval check with a regression check that fails on the old bug.
- Refresh stale doc counts without deleting files.
- Create dated plan artifacts + `features.json`.
- **Exit gate:** M0-01 (regression proves old failure fixed), M0-02 (stale counts corrected), M0-03 (plan artifacts exist and are traceable).

### M1 — Foundation
- Additive pack layout `packs/wed-mode/` + metadata skeleton.
- `wed-mode` router skill (manual) with principles index, 7 playbooks, bootstrap reference, contract references.
- `setup-wed-skills` (manual) + `scripts/wed_config.py` + `templates/wed-config.json`.
- Invocation audit for all 21 existing + 7 new skills; `scripts/wed_bootstrap.py` light block (<= 1600 chars).
- **Exit gate:** M1-01, M1-02, M1-03 acceptance criteria; K1, K2, K3, K7 pass; config template validates; bootstrap `--check` passes.

### M2 — Jev via OpenCode Go
- Move `jev-decision-gate` into the pack; keep Go endpoint, Console fallback, env-only key, redaction, hash-only audit, fail-closed dangerous decision with `authorizes: false`.
- Narrow decision surface to playbook pick + L1/L2/L3; thresholds fixed; L3 never downgraded; low confidence -> Wed; dangerous ops exact-item Wed confirmation.
- 20 labelled shadow cases (8 playbook-pick + 12 level classify, >= 3 clear L3); `scripts/eval_jev_shadow.py` offline `--check` and opt-in `--live` (exit 2 PENDING without key; never enables auto); unit tests for script and safety/secrets.
- Live measurement is parked until `OPENCODE_API_KEY` and Wed approval; auto mode stays disabled.
- **Exit gate:** M2-01, M2-03; K4 offline portion, K5, K6; live run recorded only if actually executed, otherwise PENDING.

### M3 — Discipline loop
- `reflect-wed-skills` + `templates/regression-case.json` + `scripts/eval_regressions.py` + `evals/regressions.json`; catching test fails on old bug and passes after.
- `meditate-wed-skills` weekly audit (backup, branch, approval gates, report, early exit < 3 items).
- `diagnosing-wed-skills` transcript line evidence -> regression case, no code fix.
- Skill contract + receipts templates, anti-rationalization + Red Flags, two-axis review, converge; eval positive/negative trigger examples for new skills; `evals/wed_mode/test_wed_scripts.py`.
- **Exit gate:** M3-01, M3-02, M3-03; K8, K9, K10; `eval_regressions.py --check` passes; tests pass once run by integrator.

### M4 — Knowledge, glossary/ADR, packaging, integration
- `explain-wed-skills` (how/why) with parallel explorers and labeled sources.
- Grill contract updates GLOSSARY + ADR inline per project config; resolve repo ADR immutability vs ADR-FORMAT conflict.
- Pack metadata complete: `pack.json`, README, CHANGELOG, VERSION 0.1.0, SCOPE.md, `.out-of-scope`, LICENSE, changeset, `sources.lock.json` local content SHA-256 (filled by integrator, no fabricated upstream SHAs); editable copy-only, no telemetry.
- Integration: installer/verifier/evals support pack skills; counts/parity/docs metrics updated consistently; root README index/wed-mode/Jev status/validator usage; bootstrap pointer.
- **Exit gate:** M4-01..M4-05 acceptance; K11, K12, K13; deterministic verification run and recorded; fresh-context review; convergence compares spec/plan/tasks/code.

## Gates

| Gate | When | Pass condition | Kill tests |
|---|---|---|---|
| Plan gate | before edits (approved 2027-01-01) | Wed approved branch `feat/wed-mode-system`, additive pack layout, keep Jev drafts, live Jev key/approval rule | — |
| M0 gate | before M1 | Windows Bash path regression fixed; stale counts corrected; plan artifacts present | K13, K14 |
| M1 gate | before M2/M3 | Invocation graph clean; config validation + bootstrap check pass; router playbook samples route correctly with skip reasons | K1, K2, K3, K7 |
| M2 gate | before counting Jev done | Offline shadow cases valid; safety/secrets tests pass; live result recorded or PENDING; auto disabled | K4, K5, K6 |
| M3 gate | before M4 integration | Contract/receipts/two-axis/converge present; regression harness checks/runs; diagnosing outputs regression case | K8, K9, K10 |
| M4 gate | before final verification | Pack metadata complete; copy-only no telemetry; integration counts/parity consistent; root README updated | K11, K12 |
| Final gate | before convergence | Deterministic gates run with recorded outputs; fresh-context review done; gaps appended; parked items excluded | K13 |

## Working rules

- Work only on `feat/wed-mode-system`; no push, PR, remote CI, publish, delete, or register without exact-item Wed confirmation.
- Do not edit root skill folders or upstream snapshots; local descriptions only through `overrides/descriptions.json`; root manifests/verifier/installer/docs metrics are integration-owned.
- Additive pack at `packs/wed-mode/`; all new local skills MIT with root `LICENSE` copied into pack root and every skill folder.
- Manual skills include `disable-model-invocation: true`; descriptions are exact double-quoted JSON scalars.
- Verify each gate with real command output; never claim green from unrun or stale output. Parked live/remote items stay explicit.
- Evidence maps requirements to tickets/checks in `verification.md`; `features.json` gates flip only on recorded evidence.
- `convergence.md` remains `Status: in progress` until the integrator compares spec/plan/tasks/code and appends gaps.

## Ticket artifacts

All tickets, blockers and acceptance criteria live in `tickets.md`. Requirement traceability lives in `verification.md`. Kill tests and risks live in `risks.md`. Non-negotiables live in `principles.md`.
