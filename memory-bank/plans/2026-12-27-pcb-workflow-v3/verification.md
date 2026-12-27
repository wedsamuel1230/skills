# Verification (traceability)

**Feature:** PCB workflow v3
**Date:** 2026-12-27
**Mode:** multi-session artifacts; W1–W5 sequential
**Evidence root:** `memory-bank/plans/2026-12-27-pcb-workflow-v3/evidence/`

## Traceability

| Req ID | Requirement | Ticket | Check / test | Evidence | Status |
|---|---|---|---|---|---|
| R1 | Mandatory-adaptive S1–S6/T1–T8 ticket model, one at a time, named evidence, fail-stop | W1, W2, W3 | Templates exist; workflow/guardrails/runbook/command text checks; eval F1, F3, F4 | `templates/tickets.md`, `templates/RULES.md`, `evidence/w2-docs.txt`, `evidence/w3-runbook-command.txt` | ok |
| R2 | Schematic S1–S6 + Gate B: zones, label overlap 0, title-block first, 1-pin net 0, strapping vs netlist, protection, blind review/coverage | W1, W2, W3 | `schematic_gates_v3` schema/status/zeros/method; guardrail §0.2; eval F1/F3 | `evidence/w4-eval.txt` (103 passed), guardrails §0.2 | ok |
| R3 | GND pour + stitching via metrics, GND budget separated, corridor exceptions, API unverified marked | W1, W2, W4 | `stitching_vias` target/hard/keepout/corridor/SMD exemption/UNVERIFIED; eval F1 | `docs/pcb-numbers.json`, `evidence/w4-eval.txt` | ok |
| R4 | Antenna keepout from module datasheet + hardware design guidelines; stop if missing; S31 open margins; all layers | W1, W2 | `antenna_keepout` schema/zeros/source/fail-if-missing; eval F1/F3 | `docs/pcb-numbers.json`, `evidence/w4-eval.txt` | ok |
| R5 | Button same-edge/gap/edge/finger/chord/mated rules + debug/test points | W1, W2 | `buttons` + `debug_test_points` schema/ranges; docs rules; eval F1 | `docs/pcb-numbers.json`, `evidence/w4-eval.txt` | ok |
| R6 | USB2 port/speed/impedance truth, skew project target/hard, 0/2/4 vias, corridor + SMD pad-void exemption, HS 2-layer fail | W1, W2 | `differential_pairs` and `routing_v2` fields; docs bullets; eval F1 | `docs/pcb-numbers.json`, `evidence/w4-eval.txt`, GLM recheck | ok |
| R7 | Starting values overridable at Gate A, eval ranges, unverified list, recurrence rule, generic per-board strapping | W1, W2, W4 | `workflow_v3` metadata; eval range/absence/schema checks; `starting_value`/`UNVERIFIED` text | `evidence/w4-eval.txt`, `evidence/w5-glm-recheck.md` | ok |
| R8 | Integrate existing docs/runbook/command/templates; no parallel source of truth | W2, W3 | Diff touches existing files only; w2/w3 evidence; templates linked | `evidence/w2-docs.txt`, `evidence/w3-runbook-command.txt` | ok |
| R9 | Eval fixed (stale 15 mm test removed), full `scripts/verify.sh` passes | W4, W5 | `./evals/eval-pcb-numbers.sh` → 103 passed, 0 failed; `./scripts/verify.sh` → passed | `evidence/w4-eval.txt`, `evidence/w5-verify.txt`, `evidence/w5-verify-feature.txt` | ok |
| R10 | Research + Learn complete; independent GLM recheck fixed | W5 | 7 research notes; GLM review/recheck; SESSION/activeContext/logs; convergence converged | `evidence/w5-glm-recheck.md`, `memory-bank/SESSION.md`, `memory-bank/logs/2026-12-27.md` | ok |

## Acceptance checklist

- [x] Every requirement row has a check that could fail.
- [x] Every status flip is backed by recorded output.
- [x] No row was deleted to make the table green.
- [x] The full check suite ran once after the last edit.
- [x] Independent GLM 5.3 review findings fixed and rechecked.

## Machine-readable form

`features.json` mirrors these rows; flip only after verification. Evidence captured in plan `evidence/`.
