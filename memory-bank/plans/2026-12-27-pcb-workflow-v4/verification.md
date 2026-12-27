# PCB workflow v4 — verification

Date: 2026-12-27
Repo: `/Users/wed/Documents/project/ai-related/skills`

## Scope

Add five missing gates from the XL1509 critique / workflow improvement report to the existing v3 workflow without a new process:

1. **Polarity gate (Gate A/S4/T8):** polarized list generated from BOM; S4 netlist pin readback + symbol pin-name/pad map; T8 silk marker check; fix schematic+layout together.
2. **Ratings vs claims (Gate A):** cap/diode reverse voltage ≥ claim max ×1.25; inductor saturation ≥ peak ×1.2; connector covers claimed peak; blank/unknown = unverified → downgrade claim or change part; silk claim only after all rows verified.
3. **Gate B values:** schematic value field and displayed value missing = 0 for all electrical BOM parts.
4. **Courtyard (Gate C):** overlap pairs = 0 before routing; hand-solder body gap ≥2 mm starting value; tall parts must not block low-SMD iron access; merged placement evidence.
5. **T9 DFM + T10 3D:** T9 after T8, severe = 0, warning dispositions and numeric report; T10a after placement (T3/T6/T7), T10b after T8/T9; 7 views, interference = 0, connector/mating/screw/tool/LED access, height, polarity consistency, missing models need alternate verification.

## Files updated

- `docs/easyeda-workflow.md` — v4 hard gates + guardrails + blind-review additions.
- `docs/pcb-design-guardrails.md` — §0.3 v4 rules (0.3.1–0.3.7).
- `docs/pcb-numbers.json` — `workflow_v4` object (ticket model T1–T10, polarity, ratings, values, courtyard, DFM limits, 3D, blind review, unverified).
- `docs/pcb-dfm-jlcpcb.md` — §5.1 T9 DFM gate.
- `easyeda-official-skill-workflow/RUNBOOK.md` — §7 step 3 and §7.3 v4 execution (supersedes v3 ticket pipeline).
- `easyeda-official-skill-workflow/templates/RULES.md` — v4 Gate A template (polarized table, ratings table, DFM/3D inputs).
- `easyeda-official-skill-workflow/templates/tickets.md` — v4 tickets S1–S6/T1–T10 with dependencies.
- `.opencode/commands/easyeda.md` — v4 pipeline T1–T10 and hard gates.
- `evals/eval-pcb-numbers.sh` — v4 machine checks (129 checks).

## Verification

- `./evals/eval-pcb-numbers.sh` → **129 passed, 0 failed**
- `./scripts/verify.sh` → **67 passed, 0 failed**
- Independent review `WorkflowV4Review` (GLM 5.3, read-only):
  - Initial: PASS WITH CAVEATS, 2 blocking plumbing findings: T10a dependency omitted T6/T7; command/RUNBOOK top pipeline still said T1–T8.
  - Fixed: T10a depends T3/T6/T7, T10b T8/T9; command/RUNBOOK pipeline updated to T1–T10 v4 with T9/T10; value key renamed `schematic_value_field_missing_max`; eval regression checks added.
  - Recheck: **PASS**, all fixes verified, eval 129/0.

## v4.1 refinements (after independent workflow review #4 and user notes)

Added `workflow_v4_1` to `docs/pcb-numbers.json` and updated `docs/easyeda-workflow.md`, `docs/pcb-design-guardrails.md`, `docs/pcb-dfm-jlcpcb.md`, `RUNBOOK.md`, `templates/RULES.md`, `templates/tickets.md`, `.opencode/commands/easyeda.md` and `evals/eval-pcb-numbers.sh` with:

- Evidence preconditions (S1–S6 all present before Gate B), four states `PASS|FAIL|BLOCKED|N/A`, structured check records.
- Independent assertions (`design/assertions.json` from PRD before build, deterministic verifier on schematic+PCB, mutation tests).
- Exact BOM identity (manufacturer/full MPN/LCSC/package/footprint revision/ratings/approved substitutions; procurement reconciliation; XL1509-ADJE1 and SS54 package variants called out).
- Complete polarity chain (default all polarized; include TVS/MOSFET/BJT/electrolytic; datasheet→symbol→footprint pad→net→package→silk→assembly; reverse-only silk fails).
- Courtyard correction: overlap 0 hard; 2 mm body gap recommended only for non-critical parts; critical loop/decoupling prioritise electrical distance.
- Worst-case operating envelope (min/nom/max, D1 drop, no-load, transient, MLCC effective C, tantalum ≥2×, inductor peak Iout+ΔI/2, IC/diode power/thermal, cap ripple).
- Switching power-layout review (actual commutation loop, return path, SW copper, FB pickup, cap paths, U1/D2 thermal; numeric/ref loop limit).
- Interface/mating contract (mating-side pin map, voltage/current, backfeed, reverse insertion/keying).
- T9/T10 order + T11 package verification (candidate Gerber/drill, clean revision dir, overwrite refusal/hash, CAM/DFM on exact package, rerun from T8 after any layout/copper change).
- T12 first-article gate (unpowered checks, current-limited low-voltage start, load/temp, EN, ripple/SW overshoot, thermal, integration; polarity fix restarts; TP1 downstream D1; EN active-low).
- Inspection profiles (switching_power mandatory; non-HS 90° advisory; stitching by return-path coverage; trace width inputs; USB conditional).

Verification: `./evals/eval-pcb-numbers.sh` → **149 passed, 0 failed**; `./scripts/verify.sh` → **67 passed, 0 failed**; independent review `WorkflowV41Review` verdict **PASS WITH CAVEATS** (all 8 high-risk v4.1 requirements verified; four P3 doc-consistency nits fixed: DFM T10b order, ticket order T1–T7/T10a, stale PENDING/REWORK wording superseded, section numbering + eval checks).
