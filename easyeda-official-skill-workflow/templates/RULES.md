# Gate A — Rule table template (PCB workflow v4.1)

> Copy to `design/RULES.md` before schematic work. No numeric values = no rule. Mark provisional values `starting_value`; vendor/IPC/datasheet constraints are `H` and not overridable. Gate A is blocked until every required row has a source, method, evidence path, and fail action. v4/v4.1 adds: **ratings vs claims + operating envelope**, **complete polarity chain**, **exact BOM identity**, **value fields non-empty at Gate B**, **courtyard overlap 0 at Gate C**, **DFM gate T9**, **3D gate T10**, **package verification T11**, **first-article T12**, **independent assertions/verifier**.

## 0. Board identity and sources

| Field | Value |
|---|---|
| Board / revision | |
| EDA tool/version | |
| Module/MCU + datasheet revision | |
| Module hardware design guidelines URL/date | |
| Schematic drawing sheet + title-block bbox source | |
| Stackup (layers/copper/thickness) | |
| USB port/speed if present | |
| Target fab/assembly process (vendor capability revision/date) | |
| Board claims (voltage/current/ambient) | |
| PCB draft layout mode (ask after Gate B) | `AWAITING_USER` → `manual_draft_user` or `ai_automatic` (record in `design/user-decisions.json`; no default) |

## 1. Rule table

| ID | Rule / statement | Threshold/limit | Class (H/P/M) | Status (`starting_value`/`verified`) | Source/citation | Measurement method + coordinates/metric | Evidence artifact | Ticket/Gate | Fail action |
|---|---|---|---|---|---|---|---|---|---|
| A-01 | Stackup/net-class widths/spacing | | H/P | | | | | Gate A | |
| A-02 | Power widths/vias | | H/P | | | | | T2 | |
| A-03 | Decoupling cap→pin | | P | | | pad-center→target pin pad-center | | T3 | |
| A-04 | Strapping/polarity table | | H | | datasheet page | netlist diff | | S3/S4/T7 | |
| A-05 | Antenna keepout/clean zone | | H | | datasheet + guidelines | geometry scan/Gerber | | T1 | |
| A-06 | USB pair/speed/impedance/skew/vias | | H/P | | | | | T4 | |
| A-07 | GND pour + stitching metrics | | P | | | nearest-neighbor / counts | | T5 | |
| A-08 | Buttons/edge/gap/finger access | | P/H | | | coordinates + chord test | | T6 | |
| A-09 | Debug/test points | | P | | | coordinates/readback | | T6 | |
| A-10 | Schematic zones/title block/labels | | P | | | geometry/bbox + review | | S1–S5 | |
| A-11 | Ratings vs claims | cap ≥ claim max ×1.25; diode VRRM ≥ claim max ×1.25; inductor saturation ≥ peak ×1.2; connector covers claimed peak; no blank/unknown rating | H/P | starting_value | datasheet/BOM MPN; margin numbers in `pcb-numbers.json` | table row-by-row with source | `evidence/ratings-table.json` | Gate A | downgrade claim or change part |
| A-12 | Complete polarity chain (default all polarized except proven nonpolar) | include diode/LED/electrolytic/tantalum/IC/MOSFET/BJT/TVS/polarized connector; datasheet terminal→symbol pin name/number→footprint pad number→pad net→package orientation→exported silk→assembly placement; reverse-only silk must fail | H | verified | library symbol + footprint + datasheet + exported silk | netlist readback + pin-name map + designator/pad geometry + silk/package mapping | `evidence/polarity-table.json` | S4/T7/T8 | fix schematic+layout+silk together |
| A-13 | Value fields non-empty | schematic value field and displayed value missing = 0 for all electrical BOM parts | P | starting_value | BOM ↔ schematic cross-check | per-part readback | `evidence/values.json` | Gate B | fill values before Gate B |
| A-14 | Courtyard and assembly clearance | overlap pairs = 0 hard (body+pads+datasheet max dimensions+tolerance); 2 mm body gap only recommended for non-critical parts; critical switching loop/decoupling prioritise electrical distance with documented solder order/iron access; connector mating/screw head/tool/model coverage in T10 | P/H | starting_value | `pcb-numbers.json` `courtyard` | footprint pad/body geometry or Gerber scan | `evidence/placement.json` | Gate C/T10 | move parts before routing |
| A-15 | DFM (fab/assembly) | T9 checklist limits: trace/space, via/annular, silk, edge, height, polarity, courtyard | H | verified against vendor page at run | JLCPCB capability page + revision date | report + numeric per item | `evidence/T9-dfm.*` | T9 | severe >0 = stop/rework |
| A-16 | 3D/mechanical | interference pairs = 0; 7 views; connector/mating, screw/tool access, LED/switch access, height, polarity consistency; body envelopes from datasheet max dims + tolerance; model coverage listed | P | starting_value | model/height data; missing model needs alternate method | 3D/STEP or height table + annotated views | `evidence/T10-3d.*` | T10 (Gate C and Gate D) | fix placement or choose alternative |
| A-17 | Exact BOM identity | manufacturer + full MPN + LCSC code + package drawing + footprint revision + ratings + approved substitutions; family shorthand insufficient; substitution requires new Gate; reconcile procurement BOM | H | verified against library/MPN datasheet | library + manufacturer datasheet | BOM/assembly reconciliation | `evidence/bom-identity.json` | Gate A/B/release | stop/replace or new gate |
| A-18 | Operating envelope | min/nom/max matrix: VIN terminal and after drop, VOUT tolerance, load 0–max, ambient, startup, transient, ripple, inductor peak; MLCC effective C @ DC bias; tantalum ≥2×; inductor peak Iout+ΔI/2 incl. tolerance/current limit; IC/diode power/thermal; cap ripple | P/H | starting_value | regulator datasheet + component datasheets | numerical calculation + source table | `evidence/operating-envelope.json` | Gate A/B | stop/downgrade/change part |
| A-19 | Interface/mating contract | mating-side pin map, voltage/current domain, direction, powered/unpowered backfeed, combined pulls, connector interchangeability/reverse insertion; identical connectors require keying/distinct or recorded risk | H | verified | mating-side drawing + PRD | table + pin map | `evidence/interface-contract.json` | Gate A/T4 | change connector or risk control |
| A-20 | Independent assertions/verifier | `design/assertions.json` authored from PRD before build; deterministic verifier on schematic+PCB; test injected defects; unavailable = BLOCKED | H | verified | workflow v4.1 | assertions diff + mutation test results | `evidence/verifier-run.json` | Gate B/D | stop, no release |
| A-21 | Release package/first article | candidate Gerber/drill export to clean revision dir, hash/readback, CAM/DFM on exact package, no-regenerate; T12 first-article current-limited startup and measurement | H | verified | workflow v4.1 | hash manifest + measurements | `evidence/T11-package.json`, `evidence/T12-first-article.json` | T11/T12 | block release/claim |

Add rows as needed. "Near the pin" is not a rule; write mm and the measured points.

## 2. Strapping / configuration table (per-board, derived from datasheet)

| Pin | Default state | External pull required? | Value/direction | Datasheet page | Expected net | Assigned R |
|---|---|---|---|---|---|---|
| | | | | | | |

Do not copy another board's pins as global truth; generate this table from this board's BOM and IC datasheet. Non-MCU boards record configuration pins (FB/EN/UVLO/soft-start) here.

## 3. Polarized component table (generated from BOM)

Generate before schematic; do not omit a category because the previous board lacked it.

| Ref | Category | Symbol pin-name→pad map source | Anode / + / pin1 net | Cathode / − net | Current direction / expected | Silk marker | S4 netlist verdict | T8 silk verdict |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

## 4. Ratings vs claims table

Every claim printed on silk or stated in the PRD must have every relevant part checked. Blank cell = unverified = claim/board fails Gate A.

| Claim | Rail / value | Bound | Required rating | Relevant refs | Actual rating + unit | Source (datasheet/MPN page/date) | Margin ratio | Verdict |
|---|---|---|---|---|---|---|---|---|
| Vin range | min/max | | cap/diode/IC/connector | | | | | |
| Vout | | | cap/IC | | | | | |
| Iout continuous/peak | | | inductor saturation, diode current, connector, IC switch | | | | | |
| Ambient/thermal | | | IC package/copper | | | | | |

## 5. Antenna keepout geometry

- Module variant:
- Module width `W` / antenna depth `A`:
- Base-board clearance offsets (hardware design guidelines figure URL/date):
- Keepout polygon/rectangle in board coordinates (origin + rotation recorded):
- Clean-zone / housing clearance (15 mm outside antenna/housing; all layers):
- Overhang/corner placement or board cutout:
- Unlabelled/open parameters marked explicitly; do not invent numbers:

## 6. Schematic zones and title block

- Zone rectangles/names (recommended five zones: power top-left, module center, strapping top-right, header bottom-right, USB/ESD bottom-left):
- Title-block bbox source (drawing sheet/SVG measured):
- Label-overlap measurement method (measured bbox vs visually unverified):
- Grid/pitch and NC/power-symbol conventions:
- Value-field display readback method:

## 7. USB / differential pair

- Port chosen (USB Serial/JTAG FS vs HS OTG) and pins:
- Speed/max rate / impedance controlled? (2-layer 1.6 mm = uncontrolled; do not claim 90 Ω):
- Pair nets / length target / skew target & waiver:
- Reference plane, corridor rule, transition return vias:
- ESD/series components order:

## 8. DFM and 3D inputs (v4)

- Fab/assembly vendor + capability page + revision/date:
- DFM limits copied into `pcb-numbers.json` `workflow_v4.dfm_gate.limits` (trace/space, via/annular, silk, edge, height): [ ] yes [ ] no
- Component height table source (datasheets/3D model): missing models list:
- 3D check method: native 3D/STEP [ ] / fallback height table + 2D geometry + screenshots [ ]
- Enclosure/stacking height limit and screw/tool access assumptions:
- Hand-solder/assembly method (hand vs reflow) and high-low placement order:

## 9. Open/unverified items and waivers

| Item | Why unverified | Probe/fallback method (e.g., `eep doc api`, Gerber scan, screenshot) | Owner/date |
|---|---|---|---|
| EasyEDA courtyard/body geometry API | | pad/body readback + annotated screenshot | |
| EasyEDA Pro DFM menu/API | | record actual menu + fallback DRC/geometry audit | |
| EasyEDA 3D model/export | | height table + 2D geometry + screenshots | |

Waiver policy: author cannot approve own waiver; record rule ID, location, reason, compensating control, approver, expiry. Waivers do not turn a failed E1 check into PASS. Vendor/datasheet H limits cannot be waived.

## 10. Exact BOM identity and interface contract (v4.1)

| Ref | Manufacturer | Full MPN | LCSC | Package drawing / footprint rev | Electrical ratings | Approved substitutions | Verdict |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

Interface/mating contract (per external connector, from mating-side drawing):

| Connector | Pin | Mating-side signal | Voltage/current domain | Direction | Powered/unpowered/backfeed note | Keying/reverse insertion |
|---|---|---|---|---|---|---|
| | | | | | | |

## 11. Operating envelope (v4.1)

| Condition | Value | Calculation / source | Result/margin | Evidence |
|---|---|---|---|---|
| VIN min/nom/max at terminals | | | | |
| VIN after series drop | | D1 Vf + dropout ≤ regulator min input | | |
| VOUT tolerance / load 0–max | | | | |
| Ambient / thermal | | | | |
| Startup, hot-plug/transient | | | | |
| Ripple / inductor peak | | Iout + ΔI/2 incl. tolerance + IC current limit | | |
| MLCC effective C / tantalum margin / ripple current | | | | |

## 12. Power-layout review (switching power)

- Commutation loop geometry and numeric area limit/reference design:
- Ground return per layer:
- SW copper area and FB pickup/separation:
- Input/output cap current paths:
- U1/D2 thermal spreading:
- Solder order/iron access for critical-loop parts:

## 13. Inspection profile, package and first-article method (v4.1)

- Profile: passive_carrier / digital_module / switching_power / rf_high_speed
- Severity overrides (non-HS 90° advisory etc.):
- DFM/Package method and revision directory:
- 3D/model coverage method:
- First-article test plan / probe method (T12):

## 14. v5 profile / contract / evidence / Gate 0 (2026-12-27)

- Selected additive profiles (required; unknown/empty = FAIL): `passive_carrier` / `digital_module` / `esp32_carrier` / `ldo_power` / `buck_power` / `rf_high_speed` / `enclosure_dependent`
- Gate 0 status: `PASS` / `FAIL` / `BLOCKED`; editor+CLI version:
- Frozen electrical contract: `design/assertions.json` digest:
- Required/forbidden connections, rails, operating modes, interface endpoints, voltage domains:
- Exact part qualification records (MPN + footprint revision) path:
- Evidence schema/revision binding + invalidation graph reference:
- Known limitations / `BLOCKED` items (not a waiver):

## 15. Sign-off

- Rule table complete: [ ] yes [ ] no
- All mandatory fields/sources present: [ ] yes [ ] no
- Ratings vs claims table has zero blank/unknown cells: [ ] yes [ ] no
- Operating envelope and exact BOM identity complete: [ ] yes [ ] no
- Full polarity chain (datasheet→symbol→footprint→silk→assembly) defined: [ ] yes [ ] no
- Interface/mating contract and power-layout review defined: [ ] yes [ ] no
- Independent assertions/verifier and package/first-article method defined: [ ] yes [ ] no
- Tickets generated from this table: [ ] yes [ ] no
