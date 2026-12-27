# Spec — PCB workflow v3

**Feature:** PCB workflow v3 — gate-enforced EasyEDA workflow
**Date:** 2026-12-27
**Owner:** Wed
**Represents:** `discovery.md`, seven research notes in `research/`, GLM 5.3 gap review
**Mode:** multi-session artifacts; tickets W1–W5, sequential, fail-stop

## Problem

The v2 workflow reduced named point fixes but missed systematic rules: schematic readability, title-block collision, keepout proof, stitching vias, button ergonomics and ticket-level fail-stop. The machine eval also contradicts v2 (a stale 15 mm decoupling check fails; exact-match tests pin provisional thresholds). Goal: make every rule measurable inside a gate before the next board/model uses the workflow.

## Decisions fixed by Wed (2026-12-27)

| Topic | Decision |
|---|---|
| Scope | All four: layout-systematic rules, schematic S1–S6, ticket/gate enforcement, automation hooks |
| Architecture | Extend existing docs + JSON + eval + runbook + command + templates; no parallel source of truth |
| Thresholds | Starting values; Gate A per-board override with recorded reason; eval validates schema/range for starting values and exact only for vendor/IPC/datasheet constants |
| Tickets | Mandatory adaptive S1–S6/T1–T8: one at a time, named evidence, fail-stop; small boards may combine only with recorded rationale |
| Visual QA | Deterministic where API/script is verified; otherwise explicit screenshot/vision counts + independent blind review |
| Delivery | Implement after research, verify, write Learn |

## Evidence corrections from research (must be reflected)

1. **Schematic:** five-zone map and 10 s test are project heuristics; functional left-to-right grouping is standards-backed (IPC-2612). Native ERC does not check text overlap or title-block intrusion; Gate B needs measured bbox/SVG geometry or fail-closed unverified. EasyEDA `SCH_Document.checkComponentOverlaps` returns `uncheckedComponents`; non-empty means not clean.
2. **Stitching vias:** 5–10 mm is a starting grid, not a standard. Gate target ≤5 mm nearest-neighbor; hard >10 mm only with documented low-speed waiver; exclude keepout from spacing metric and require keepout intrusion 0. GND stitching/thermal vias do not count against the signal ≤2 via budget. No primary source says literally "0 stitching vias under pair"; the defensible rule is no via/anti-pad within 1.5×trace width of pair edges and no via between D+/D−; deliberate symmetric GND return vias beside signal transition vias are required, not forbidden.
3. **Antenna keepout:** exact base-board keepout is in Espressif Hardware Design Guidelines, not the module datasheet alone. S3 WROOM-1 figure: Min 15 opposite feed, Max 2 feed side, Max 1 past antenna end, depth 6 → 35×7 mm. S31 figure labels Min 15 opposite feed + depth 6; other margins unlabelled; S31 module datasheets preliminary v0.5/v0.7. Do not invent unlabelled numbers. Never shrink keepout to fit.
4. **Buttons:** same-edge grouping is supported by MIL-STD-1472G grouping principle; standard-backed spacing is minimum edge-to-edge gap ≥6 mm, preferred 13 mm. ≤30 mm pair centre distance and ≤5 mm edge distance are heuristics. Edge target ≤5 mm, conditional pass to ≤15 mm when edge is connector-occupied; add 10 mm finger-access circle and one-handed/mated-header tests.
5. **USB2:** 0.25 mm skew is a project target, not USB spec; hard fail >1.27 mm. 2-layer uncontrolled impedance can work for 12 Mbps FS only; never claim 90 Ω and fail fast if the board needs USB HS (e.g. ESP32-S31 USB_DP/DM pins 44/45) on 2-layer. Default via count on 2-layer: 0 preferred, ≤2 without justification, ≤4 with written justification and symmetry; GND return vias beside layer transitions. USB pair corridor: 1.5× trace width from reference-plane void/anti-pad, no via between pair, exemptions only for deliberate transition return vias beside signal vias and datasheet SMD pad voids.
6. **Process:** rules without gates fail (compliance data, 2026 agent-gate evidence); independent blind review adds value; starting thresholds need measured calibration, not exact pinning; repeated mistakes must become machine checks before removing reminders.

## Requirements and acceptance

| ID | Requirement | Ticket | Acceptance (must fail without the change) |
|---|---|---|---|
| R1 | Mandatory-adaptive ticket model S1–S6/T1–T8, fail-stop, named evidence, one at a time | W1, W2, W3 | Templates + docs contain ticket contract; eval checks ticket terms; RUNBOOK/command reference it |
| R2 | Schematic gates S1–S6 and Gate B with title-block first, label overlap 0, 1-pin nets 0, strapping vs netlist, protection, blind review, coverage report | W1, W2, W3 | `schematic_gates_v3` in JSON; docs have §0.2; eval text/schema checks pass |
| R3 | GND pour + stitching via metrics, exceptions, GND count separate from signal budget, unverified API marker | W1, W2, W4 | `stitching_vias` JSON; eval validates 0/keepout/corridor/target/hard max; guardrail text includes band |
| R4 | Antenna keepout from module datasheet + hardware design guidelines, stop if missing, geometry all layers, S31/S3 examples marked | W1, W2 | `antenna_keepout` JSON + guardrail rule + eval checks |
| R5 | Button/edge/gap/one-handed/finger-access rules + debug/test point rules | W1, W2 | `buttons` and `debug_test_points` JSON + docs + eval |
| R6 | USB2 v3 clarifications: port speed, impedance claim, skew source, via 0/2/4, corridor, HS 2-layer fail | W1, W2 | Updated `placement_interface_rules.differential_pairs` and docs; eval checks |
| R7 | Threshold governance: starting values overridable at Gate A; eval ranges not exact for provisional; unverified list; recurrence rule; generic strapping table | W1, W2, W4 | `workflow_v3` metadata; eval checks schema/range and fails stale 15 mm test is gone |
| R8 | Integrate into existing docs/runbook/command/templates; no parallel source of truth | W2, W3 | Diff touches existing artifacts; no duplicate workflow file; linked templates exist |
| R9 | Machine eval fixed and all checks pass; full `scripts/verify.sh` passes | W4, W5 | `./evals/eval-pcb-numbers.sh` passes, `./scripts/verify.sh` passes; outputs recorded |
| R10 | Research notes and Learn record complete | W5 | Seven v3 notes + feedback cited; SESSION/activeContext/logs updated; convergence says converged |

## Out of scope

- Redesigning the ESP32-S31 board or its easyeda CLI scripts.
- Installing/running ego(lite) (not installed; only useful for login-only sources; research used Keenable + Parallel MCP).
- Building new live EasyEDA API checker scripts where API names remain unverified; v3 records the unverified list and fallback methods.
- Eliminating all future mistakes; v3 makes each known class fail closed and records a calibration path.

## Verification seam

- Highest seam: `evals/eval-pcb-numbers.sh` + `scripts/verify-feature.sh memory-bank/plans/2026-12-27-pcb-workflow-v3`.
- Secondary: `./scripts/verify.sh` full repo check.
- Independent review: fresh `reviewer` (GLM 5.3) reviews the finished diff/artifacts after Build, before Learn.
- Acceptance trace: `verification.md` rows map R1–R10 to commands/evidence; no status flips without output.

## Open questions / parked

- Live EasyEDA label/title-block geometry check and suture-via API behavior remain unverified spikes for a future board; documented as unverified with Gerber/geometry fallback.
- Threshold calibration data needs multiple future boards; v3 records policy and ledger placeholders, not new measured values.
