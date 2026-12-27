# Active Context

## Agent Context

This repo is a portable snapshot of the core engineering skills plus a pipeline. It is not an application. The skill folders at the root are copies from `~/.omp/agent/skills`; treat them as read-only snapshots. Plans, specs, tickets and TDD cards live under `memory-bank/plans/`. The install script targets omp, Claude Code and project-local agents.

## Current Task

PCB workflow **v5** implemented and verified offline on 2026-12-27 from `local://paste-2.md`: tickets + verification under `memory-bank/plans/2026-12-27-pcb-workflow-v5/`; machine rules `docs/pcb-numbers.json` `workflow_v5`; executable controls `scripts/pcb_v5/` and `evals/pcb_v5/`; v3/v4/v4.1 superseded where conflicting. Verified: unittest 76 passed/0 failed (after fixing independent review F1-F5); `./evals/eval-pcb-numbers.sh` 171/0; `./scripts/verify.sh` 68/0; verify-feature 4/4. Live EasyEDA Gate 0, real part records, real Gerber/CAM/DFM and physical T12 remain BLOCKED (not faked). See `memory-bank/plans/2026-12-27-pcb-workflow-v5/verification.md`.
**XL1509 5 V buck module** (previous task): original project design complete under `/Users/wed/Documents/project/general/xl1509-module/`; Rev B corrected project at `.../XL1509 Buck Module Rev B/XL1509 Buck Module Rev B.eprj3` (D1/D2 SS36 polarity, C4 moved, L1 68 µH 4.5 A), design-only; T9/T11/T12 pending, project identity advisory partially blocked by user GUI sessions. Do not claim working/fab-ready.

## Pending

- [ ] v5-06/v5-16 live EasyEDA/`eep` Gate 0 qualification; v5-17 real part qualification records; v5-18 real package export/CAM/JLCDFM; v5-19 physical T12 first article (all BLOCKED until executed).
- [x] Rev B project identity: created separate closed copy `XL1509 Buck Module Rev B Corrected` with distinct friendlyName/name/description and project UUID `8b09bfe8...`; reopened headless twice and read back 18 PCB components. Original Rev B GUI copy untouched; board/doc UUIDs remain cloned.
- [x] v5 asking state: `AWAITING_USER` (alias `ASKING`) gates T1 after Gate B; user must choose `manual_draft_user` vs `ai_automatic` (no default), recorded in `design/user-decisions.json` via `scripts/pcb_v5/user_decision.py`; docs/templates/eval updated.
- [x] v5 offline implementation and verification (see Current Task).
- [x] Read AGENTS, activeContext, SESSION, PIPELINE gates; recover state.
- [x] GLM 5.3 gap review + grilling decisions from Wed (scope all; extend existing; starting values; mandatory-adaptive tickets; mixed QA; implement now).
- [x] 7 parallel Keenable+Parallel MCP research notes; reconcile findings.
- [x] Spec/tickets/plan; workflow docs + numbers + runbook + command + templates + eval updated.
- [x] Independent GLM 5.3 verification: blocking findings fixed and rechecked clean.
- [x] Eval (`103 passed, 0 failed`) and full verify (`scripts/verify.sh`) recorded; convergence/features/verification written.
- [x] XL1509 module — Gate A RULES/PRD/BOM, schematic S1–S6, PCB T1–T8, independent PCB review, evidence and REVIEW.md complete; fixed-5V XL1509-5.0E1, 8–36 V terminal label, 1 A continuous / 2 A peak, design only.
- [ ] Old kit backlog: fresh plain-agent rating, rebuild zip after rating, ask Wed before private remote.
- [ ] Before any XL1509 layout edit: regenerate GND fill polygons (headless pour-fill API workaround) and re-run DRC/lint; before any fab: re-verify D1/D2/D3 symbol pin map and thermal test 1 A continuous (2 A continuous not claimed).

## Recovery Instructions

Read `PIPELINE.md` only if a gate is unclear. For completed workflow v3, read `memory-bank/plans/2026-12-27-pcb-workflow-v3/verification.md` and `convergence.md`; do not redo it. For the next task, read `memory-bank/plans/2026-12-27-xl1509-module/research/xl1509-datasheet-and-options.md`, then run grilling for the 12 decisions in §8 and create Gate A rules/PRD/BOM before any schematic/PCB work. Keep previous XL1509 research as source; do not fabricate requirements.

---
*Last Updated: 2026-12-27*
