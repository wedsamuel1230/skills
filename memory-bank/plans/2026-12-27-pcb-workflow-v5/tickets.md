# PCB workflow v5 — prioritized implementation tickets

Date: 2026-12-27  
Source: `local://paste-2.md` (independent review, 2080 lines) vs current v4.1 files:
`docs/easyeda-workflow.md`, `docs/pcb-design-guardrails.md`, `docs/pcb-numbers.json`,
`easyeda-official-skill-workflow/RUNBOOK.md`, `easyeda-official-skill-workflow/templates/`,
`.opencode/commands/easyeda.md`, `evals/eval-pcb-numbers.sh`.

**Status of this file:** plan only. No V5 implementation, test, or eval result is claimed here.

**V5 design rule:** executable control first; prose only describes an already-implemented check.
A ticket is done only when its acceptance command exits 0 and negative fixtures fail for the
expected reason. Missing tools, data, or hardware remain `BLOCKED`, never `PASS`.

---

## 1. What v4.1 already covers (do not re-ticket as new work)

v4.1 already added most of the *policy text* and JSON fields from the paste-2 review. V5 should
strengthen these into executable controls, not duplicate them.

| Paste-2 topic | v4.1 already has | V5 gap |
|---|---|---|
| Evidence states/preconditions/fields | `PASS/FAIL/BLOCKED/N/A`, required record fields, Gate B/C/D preconditions in `workflow_v4_1` | No schema validator; no revision/artifact/rule hash binding enforced; missing coverage/measurement/raw_evidence schema; `UNKNOWN` state not represented |
| Independent assertions + mutation tests | `design/assertions.json` declared written before build; 7 named injected defects | No contract schema, no verifier code, no frozen assertion lifecycle, no separate runner; 7 names are only strings in JSON/eval |
| Exact BOM identity | manufacturer/full MPN/LCSC/package/footprint revision/ratings/substitutions | No `part-qualification` record (manufacturer drawing, pin-function table, pad geometry, orientation, EPAD, land pattern, module dimensions) |
| Polarity chain | default all polarized; full 7-link chain; reverse-only silk fails | No deterministic checker or fixture proof; role-specific electrical assertions (series diode vs catch diode vs TVS/LED) not encoded |
| Courtyard/assembly | overlap 0 hard; 2 mm non-critical recommendation; critical loop priority | No envelope/placement checker; contradictions remain in v3 sections |
| Operating envelope | matrix, MLCC effective C, tantalum ≥2×, inductor peak formula, IC/diode thermal | No calculator, required-field schema, load table, regulator profiles, or numeric fixture checks |
| Power-layout review | commutation loop, returns, SW copper, FB, thermal list | Prose only; no routed-path/return/loop geometry checker |
| Interface/mating contract | mating-side pin map, domains, backfeed, pulls, reverse insertion | No contract schema/checker; ERC and logic-threshold/interface-domain rules not executable |
| T9/T10/T11/T12 | ticket order, hash/overwrite/DFM/3D/first-article step lists | No Gerber/drill parser, no package manifest verifier, no T12 plan/log validator; live checks remain `UNVERIFIED` |
| Invalidation | any layout/copper change reruns T8/T9/T10 | Only one hard-coded rule; no dependency graph for MPN/schematic/position/pour/stackup/export/rules/verifier |
| Profiles/severity | 4 profile names; 90° advisory; stitching by return path | Profiles are not additive/exhaustive machine rules; legacy hard gates still exist |
| `UNVERIFIED` | list for courtyard/DFM/3D/label/stitching/antenna | No Gate 0 capability manifest or unit/coverage fixture harness |

**Still-contradictory text to remove/downgrade in V5-01:** v3/v4 sections still state “90° corner count = 0”,
“fixed five-zone map”, “1-pin net = fail”, “signal via ≤2 per net”, “target ≤5 mm / hard >10 mm
stitching”, “full-board 3V3 pour forbidden”, “pour cannot substitute trunk”, and universal
0.25 mm skew / 2 mm body gap framing. These must be superseded by v5 precedence, not duplicated.

---

## 2. Tickets (proposed order V5-01 → V5-19)

Legend: **NOW** = implementable in this repo with docs/JSON/Python/fixtures, no hardware/EDA/DFM.
**PARTIAL** = offline half is NOW, live half is BLOCKED. **BLOCKED** = requires external tool, data,
or physical hardware; must not be faked.

### Phase 0 — Canonical rules and evidence substrate

#### V5-01 — Authoritative rule precedence + contradiction cleanup — **NOW**
- **Goal:** one precedence table (`v5 > v4.1 > v4 > v3` for conflicting rules) and remove/downgrade contradictory universal hard gates so no active gate contradicts paste-2.
- **Files/artifacts:** `docs/pcb-numbers.json` (`workflow_v5.authoritative_rules`, `superseded_rules`), `docs/easyeda-workflow.md`, `docs/pcb-design-guardrails.md`, `easyeda-official-skill-workflow/templates/RULES.md`, `evals/eval-pcb-numbers.sh` (update stale assertions to check explicit “superseded/downgraded” status, not active mandates), `evals/pcb_v5/test_rules.py`.
- **Required downgrades to encode:** 2 mm body gap recommendation only (critical decoupling/switching-loop parts use electrical distance); USB 0.25 mm skew is a project target not a USB spec (correct endpoint/peripheral/impedance first; HS controlled only with real stackup); 90° corners advisory on non-high-speed nets (fail only justified net-class/HS cases, graph-aware T-junction handling); via budgets split by class and never universal ≤2 signal vias; stitching is return-path coverage where required, not a uniform grid (if fence required, measure coverage along declared boundary including closing interval); five zones/title-block instant-reject/alignment downgraded to functional grouping/style/documentation; `1-pin net = fail` replaced by “unexplained single-pin nets = 0; intentional NC explicitly classified”; “pour cannot substitute trunk” and universal full-board 3V3 pour ban removed in favour of actual current-path/return verification; blanket 1.25/1.2 margins must not silently conflict with a device’s own operating maximum (separate manufacturer operating range, design max, transient, component-specific derating); repeated visual polarity reviews merged into one electrical check + one manufacturing marking check.
- **Acceptance:**
  ```bash
  ./evals/eval-pcb-numbers.sh
  python3 -m unittest evals/pcb_v5/test_rules.py -v
  ```
  Tests must assert the v5 rule object is authoritative, every removed rule is marked superseded/downgraded, and no active hard-gate string remains for the listed contradictions.
- **Depends:** none.

#### V5-02 — Additive board profiles — **NOW**
- **Goal:** replace four loose profile labels with additive, machine-selectable profiles that determine mandatory check sets.
- **Files/artifacts:** `docs/pcb-numbers.json` (`workflow_v5.profiles`), `easyeda-official-skill-workflow/templates/RULES.md` (Gate A must record selected profiles), `evals/pcb_v5/test_profiles.py`.
- **Profiles:** base families `passive_carrier`, `digital_module`, `esp32_carrier`, `ldo_power`, `buck_power`, `rf_high_speed`, `enclosure_dependent` (with `switching_power` mapped to `buck_power`/`ldo_power` as applicable, not an independent vague label). Each profile lists required check IDs/tickets; profiles are additive (ESP32 carrier with onboard buck selects both; passive breakout does not inherit USB/buck/five-zone requirements). Unknown/missing profile at Gate A = FAIL.
- **Acceptance:**
  ```bash
  python3 -m unittest evals/pcb_v5/test_profiles.py -v
  ```
  Tests cover each profile, combined selection union, duplicate-free required IDs, and rejection of unknown/empty profile.
- **Depends:** V5-01.

#### V5-03 — Evidence schema + revision/artifact/rule binding validator — **NOW**
- **Goal:** enforce the paste-2 evidence record contract so stale, incomplete, fabricated-looking, or unbound evidence cannot pass.
- **Files/artifacts:** `evals/pcb_v5/schema/evidence_record.schema.json`, `scripts/pcb_v5/check_evidence.py`, `evals/pcb_v5/test_evidence.py`, fixture records under `evals/pcb_v5/fixtures/evidence/`.
- **Schema fields (minimum):** `check_id`, `design_revision`, `artifact_digest`, `rule_digest`, `verifier_version`, `editor_version`, `method`, `measurement {from,to,net,quantity,value,unit}`, `acceptance {operator,limit}`, `coverage {expected,measured}`, `status` (`PASS|FAIL|BLOCKED|N/A`; `UNKNOWN` is never PASS), `raw_evidence`, `timestamp`; plus v4.1 fields retained.
- **Validator rules:** schema-valid; referenced artifact/raw evidence exists and hash matches; revision matches current manifest; rule digest matches active rule set; `coverage.measured > 0` and `measured == expected` for PASS; FAIL/BLOCKED cannot be upgraded by missing optional fields; comment fields are not proof.
- **Acceptance:**
  ```bash
  python3 -m unittest evals/pcb_v5/test_evidence.py -v
  python3 scripts/pcb_v5/check_evidence.py --evidence evals/pcb_v5/fixtures/evidence/valid_pass.json --manifest evals/pcb_v5/fixtures/evidence/manifest.json
  ```
  Tests accept valid PASS fixture; reject stale revision, wrong artifact/rule digest, missing raw file, zero/mismatched coverage, UNKNOWN-as-PASS, and missing required field.
- **Depends:** V5-01.

#### V5-04 — Dependency-based evidence invalidation engine — **NOW**
- **Goal:** replace the single “layout change reruns T8/T9/T10” rule with a dependency graph over artifacts and evidence.
- **Files/artifacts:** `docs/pcb-numbers.json` (`workflow_v5.invalidation_graph`), `scripts/pcb_v5/invalidate.py`, `evals/pcb_v5/test_invalidation.py`.
- **Graph (minimum):** `component_mpn` invalidates ratings/package/pin-map/footprint/electrical/mechanical checks; `schematic_connectivity` invalidates netlist/ERC/PCB-agreement/routing/functional assertions; `component_position` invalidates distances/courtyards/affected routing/mechanical/3D; `routing` invalidates DRC/lint/return paths/manufacturing outputs; `pour` invalidates ground continuity/keepouts/copper path/DRC/package; `stackup` invalidates impedance/via/fab rules; `export_settings` invalidates package verification; `rule_change` invalidates every dependent verification result; `verifier_code_change` invalidates relevant fixture/verification results.
- **Acceptance:**
  ```bash
  python3 -m unittest evals/pcb_v5/test_invalidation.py -v
  python3 scripts/pcb_v5/invalidate.py --changed component_position:C3 --evidence evals/pcb_v5/fixtures/evidence/
  ```
  CLI emits JSON list of invalidated check IDs; previous evidence is reusable only when its inputs are unchanged; tests cover each change class and a no-change case.
- **Depends:** V5-03.

#### V5-05 — Gate 0 offline capability contract + unit/coverage fixtures — **NOW (offline half)**
- **Goal:** qualify measurement code against known geometry and prove empty/degraded results fail closed.
- **Files/artifacts:** `docs/pcb-numbers.json` (`workflow_v5.gate0`), `scripts/pcb_v5/gate0_offline.py`, fixtures `evals/pcb_v5/fixtures/geometry/`, `evals/pcb_v5/test_gate0_offline.py`.
- **Fixtures:** 100 mil segment = 2.540 mm; 1000 mil board dimension = 25.400 mm; 10 mil trace = 0.254 mm; 5.000 mm pad separation; known via count; one deliberate right-angle turn; one deliberate antenna intrusion; rotated component; bottom-side component; mirrored footprint; non-circular pad; arc; polygon; locked primitive; filled pour. Tolerance ±0.01 mm for software-coordinate fixtures (not a fab tolerance).
- **Coverage/empty-data traps:** adapter returning `[]` or partial lists must produce FAIL or BLOCKED, never PASS for zero-count rules; expected-object coverage must be reported.
- **Acceptance:**
  ```bash
  python3 -m unittest evals/pcb_v5/test_gate0_offline.py -v
  ```
  All positive fixtures measured within tolerance; all negative/empty/coverage fixtures fail for expected reason. Live editor qualification is not implied by this ticket.
- **Depends:** V5-03.

#### V5-06 — Gate 0 live tool/API qualification — **BLOCKED (live EDA)**
- **Goal:** prove the installed EasyEDA Pro/`eep` version and APIs actually provide every capability used by verifier/measurement scripts; record versions and raw results.
- **Files/artifacts:** `scripts/pcb_v5/gate0_live.py`, capability manifest template in `docs/pcb-numbers.json`, run output `evidence/gate0-<date>.json`.
- **Checks:** installed editor/CLI versions; required commands/APIs/signatures from `eep doc api`; minimum-version conflicts (e.g. `SCH_SourceDocument.waitForPersistReady()` documented as added in 4.1.106 beta while docs previously said v4.1.70+); result schemas; read/write smoke; document-state consistency; geometry fixture on a disposable board; save/reload; export. Re-run when editor/API adapter/verifier changes.
- **Acceptance:** command exists but exits `BLOCKED` with exact missing prerequisites unless a real installed session passes all checks; a recorded run returns 100% required capabilities available and 0 failed mandatory fixtures. Do not substitute screenshots or manual claims for missing API results.
- **Depends:** V5-05; actual EasyEDA Pro + `eep` session.

---

### Phase 1 — Independent electrical contract and deterministic verifier

#### V5-07 — Electrical contract + frozen assertion schema — **NOW**
- **Goal:** encode required electrical behaviour before design, with a frozen digest the generator cannot rewrite.
- **Files/artifacts:** `evals/pcb_v5/schema/electrical_contract.schema.json`, `easyeda-official-skill-workflow/templates/electrical-contract.json`, `scripts/pcb_v5/freeze_contract.py`, `evals/pcb_v5/test_contract.py`.
- **Contract contents:** board/profiles; rails with exact source/consumers/voltage limits and mandatory continuous/peak current fields (blank is invalid); required and forbidden connections; operating modes (USB/external/simultaneous power, normal/download boot, reset/startup); role-specific functional assertions (e.g. series protection diode anode supply/cathode protected rail; catch diode anode power ground/cathode switching node; electrolytic polarity; IC pin-function map by exact package; TVS/LED/connector rules); interface contracts (required functions, endpoints, mating pin map, domains, backfeed, pulls, reverse insertion); source references and revisions; author/date; version.
- **Independence rule:** assertions are authored from PRD/spec before schematic; `freeze_contract.py` records a digest; verifier consumes a read-only frozen copy. Reviewer independently reconstructs critical assertions before seeing generator compliance tables; unresolved disagreement blocks.
- **Acceptance:**
  ```bash
  python3 -m unittest evals/pcb_v5/test_contract.py -v
  python3 scripts/pcb_v5/freeze_contract.py --contract evals/pcb_v5/fixtures/contracts/buck_valid.json --out evals/pcb_v5/fixtures/contracts/buck_valid.frozen.json
  ```
  Tests reject blank mandatory current, contradictory required/forbidden pair, duplicate IDs, missing functional assertion fields, missing source; frozen hash mismatch blocks.
- **Depends:** V5-01, V5-02.

#### V5-08 — Deterministic electrical/interface/ERC verifier + snapshot adapter — **PARTIAL (NOW synthetic; BLOCKED live)**
- **Goal:** execute V5-07 assertions against a normalized design snapshot and reject electrical defects before any release.
- **Files/artifacts:** `scripts/pcb_v5/verify_electrical.py`, normalized snapshot schema `evals/pcb_v5/schema/design_snapshot.schema.json`, fixture snapshots in `evals/pcb_v5/fixtures/designs/`, `evals/pcb_v5/test_electrical_verifier.py`.
- **Checks:** required/forbidden connections; unexplained single-pin nets; exact MPN/package identity; role-specific polarity assertions; ERC (unconnected mandatory power pins, output-to-output conflict, floating control inputs, unexplained ERC, required pull-ups/pulldowns, enable/reset states, unintended module pulls); voltage-domain legality and powered-off backfeed paths; push-pull thresholds `VOH(min) >= VIH(min)` and `VOL(max) <= VIL(max)` at stated load; boot/strap configuration including external module loading; interface endpoint/peripheral mapping (fixture may model ESP32-S31 USB Serial/JTAG vs USB OTG; not treated as universal truth); mixed 24 V/5 V/3.3 V domain checks; connector keying/reverse-insertion safety.
- **Acceptance:**
  ```bash
  python3 -m unittest evals/pcb_v5/test_electrical_verifier.py -v
  ```
  Valid control snapshot passes; F01–F08 and F10 fixture defects fail with expected `check_id`; missing adapter/coverage or unknown field yields `BLOCKED`, not PASS. A live EasyEDA snapshot adapter is required before using this on a real board; until then real-board use is `BLOCKED`.
- **Depends:** V5-07, V5-03.

#### V5-09 — Exact part/pinout qualification schema + checker — **PARTIAL (NOW schema/fixtures; BLOCKED real part data)**
- **Goal:** make symbol-to-footprint-to-physical-device mapping independently qualified per exact MPN, including module geometry.
- **Files/artifacts:** `evals/pcb_v5/schema/part_qualification.schema.json`, `scripts/pcb_v5/check_part_qualification.py`, fixtures under `evals/pcb_v5/fixtures/parts/`, `evals/pcb_v5/test_part_qualification.py`, real records later at `design/part-qualification/<MPN>.json`.
- **Required fields:** manufacturer; full MPN; package suffix/drawing revision; pin-number → function table from manufacturer drawing with page; symbol pin-name/number map; footprint pad number + coordinates; orientation/top-bottom view; exposed/thermal pad assignment; hole requirements; recommended land pattern; max body dimensions + tolerance; module records add actual board dimensions, header pitch, row spacing, pin-1 position/marking, viewed-from-above/below, connector projection, underside components, sample/measurement reference if applicable.
- **Checks:** 100% critical refs qualified; zero unexplained pin-function discrepancies; zero missing/ambiguous pad/EPAD assignments; reject family-only records (`SS54`, `XL1509`) and unverified top/bottom convention; cache keyed by exact MPN + footprint revision.
- **Acceptance:**
  ```bash
  python3 -m unittest evals/pcb_v5/test_part_qualification.py -v
  python3 scripts/pcb_v5/check_part_qualification.py --records evals/pcb_v5/fixtures/parts/
  ```
  Tests reject swapped pin numbering, missing EPAD, family shorthand, unknown view side, missing envelope; valid fixture passes. Actual manufacturer records for a chosen board remain BLOCKED until sourced/measured (V5-17).
- **Depends:** V5-03, V5-07.

#### V5-10 — Power budget, regulator-specific and thermal calculator — **NOW**
- **Goal:** replace headline-rating prose with deterministic worst-case calculations and pass/fail evidence.
- **Files/artifacts:** `evals/pcb_v5/schema/power_calculation.schema.json`, `scripts/pcb_v5/power_calc.py`, fixtures `evals/pcb_v5/fixtures/power/` (buck example, LDO example, invalid margins), `evals/pcb_v5/test_power_calc.py`.
- **Inputs:** load table (continuous A, peak A, duration, source datasheet/measurement); supply chain source → cable → connector → protection → regulator → PCB distribution → load → return; VIN min/nom/max at terminal and after series drop; VOUT tolerance; load 0→max; ambient; startup/hot-plug/transient; switching ripple; inductor tolerance/current limit; component effective capacitance/ripple current; diode reverse voltage/dissipation; IC package/board thermal resistance with source.
- **Profiles:** LDO (dropout, dissipation, capacitor/ESR/effective-C, enable, reverse current); buck (f, inductor ΔI/peak/Isat/RMS/DCR/temp, catch diode Vr/I/power, input cap RMS ripple, output cap ESR/ripple, current limit, feedback, commutation loop thermal). Evaluate credible simultaneous load combinations rather than blindly summing mutually exclusive peaks. Junction-temperature margin policy is a configurable starting value (20 °C proposed), not a universal standard.
- **Acceptance:**
  ```bash
  python3 -m unittest evals/pcb_v5/test_power_calc.py -v
  python3 scripts/pcb_v5/power_calc.py --input evals/pcb_v5/fixtures/power/buck_36v_5v_2a_inadequate.json --out /tmp/power.json
  ```
  Tests include: 5→3.3 V 600 mA LDO with hypothetical 90 °C/W and 40 °C ambient (dissipation 1.02 W, ΔT 91.8 °C, Tj ~131.8 °C) fails configured margin; 36 V/5 V/2 A/150 kHz 22 µH fixture fails (ΔI ~1.30 A, peak ~2.65 A); 68 µH computes ΔI ~0.42 A, peak ~2.21 A, and ~0.50 A at 127 kHz; inductor saturation requirement accounts for tolerance/current limit; capacitor voltage applies by actual connected net, not whole-board VIN. Outputs include formulas/inputs/corners/sources; no physical measurement is claimed.
- **Depends:** V5-03, V5-07.

#### V5-11 — Physical placement/return-path/layout verifier — **NOW (snapshot/fixtures); live geometry BLOCKED**
- **Goal:** verify physical envelopes, routed paths, reference continuity and loop geometry instead of distance/pour proxies.
- **Files/artifacts:** `scripts/pcb_v5/verify_layout.py`, `evals/pcb_v5/fixtures/layouts/`, `evals/pcb_v5/test_layout_verifier.py`.
- **Checks:** qualified body envelopes sourced from V5-09 records; courtyard/body/assembly/tool/connector operating volume intersections = 0 with separate geometry classes; missing envelope = BLOCKED; actual copper path from capacitor pad to served pad and ground return (not pad-center distance); reference-plane cuts/slots under critical nets; USB pair corridor/return transitions when USB present; switching commutation-loop extent/return per layer; antenna filled-copper exclusion; differentiated stitching coverage where required.
- **Acceptance:**
  ```bash
  python3 -m unittest evals/pcb_v5/test_layout_verifier.py -v
  ```
  Detect F11 (C3 body over C4 pads), F13 (reference-plane cut under USB), F14 (long routed decoupling path between close pads), F19 (missing envelope); valid controls pass; incomplete primitive coverage = BLOCKED.
- **Depends:** V5-05, V5-09, V5-03.

#### V5-12 — Manufacturing package manifest + independent Gerber/drill parser — **PARTIAL (NOW fixtures; BLOCKED real export/DFM)**
- **Goal:** verify the actual exported package independently of the originating editor.
- **Files/artifacts:** `scripts/pcb_v5/gerber_drill_parser.py`, `scripts/pcb_v5/check_package.py`, fixtures `evals/pcb_v5/fixtures/packages/`, `evals/pcb_v5/test_package_check.py`.
- **Checks:** exact intended layer set; closed outer outline/cutouts; board dimensions within export precision; PTH/NPTH drill completeness and duplicate/missing holes; missing/unintended solder-mask openings; copper in forbidden antenna region; duplicate/missing layers; revision identifier/marker present; package manifest with file names/hashes; cross-check against the reviewed exact ZIP. Independent parser output is not claimed to prove full netlist equivalence unless connectivity extraction is implemented and tested.
- **Acceptance:**
  ```bash
  python3 -m unittest evals/pcb_v5/test_package_check.py -v
  python3 scripts/pcb_v5/check_package.py --package evals/pcb_v5/fixtures/packages/good --manifest evals/pcb_v5/fixtures/packages/good.manifest.json
  ```
  Detects F12 (antenna-zone copper) and F15 (missing drill file), stale revision, wrong layer, open outline; valid fixture passes. Real EasyEDA export and external DFM/JLCDFM run remain BLOCKED (V5-18).
- **Depends:** V5-03, V5-04, V5-05.

#### V5-13 — T12 first-article plan schema + measurement log validator — **PARTIAL (NOW schema/log checks; BLOCKED hardware execution)**
- **Goal:** make post-fab validation a machine-checked record, not a claim of “board works”.
- **Files/artifacts:** `evals/pcb_v5/schema/first_article.schema.json`, `scripts/pcb_v5/check_first_article.py`, fixtures `evals/pcb_v5/fixtures/first_article/`, `evals/pcb_v5/test_first_article.py`.
- **Required plan/evidence:** unpowered inspection/continuity/diode checks; current-limited low-stress first power; rail voltage at every condition; cold boot 20/20; reset 20/20; firmware download 5/5; both USB-C orientations; simultaneous power sources with no prohibited backfeed; max intended continuous load to thermal stabilization; converter corners across specified VIN/load; any polarity fix restarts from step 1; named probe method for ripple/SW overshoot; missing suitable equipment = unverified/BLOCKED, not PASS. T12 must reject any “working/production” claim without complete log.
- **Acceptance:**
  ```bash
  python3 -m unittest evals/pcb_v5/test_first_article.py -v
  ```
  Valid fixture passes; missing current-limited startup, missing raw timestamped readings, skipped step, polarity-fix-without-restart, or production-claim-without-tests fail. Executing measurements on a real board is BLOCKED (V5-19).
- **Depends:** V5-03, V5-10.

#### V5-14 — Separate verification process + read-only snapshot runner — **NOW (process-level; kernel isolation BLOCKED)**
- **Goal:** enforce separation between generation and verification in code, not prompt text.
- **Files/artifacts:** `scripts/pcb_v5/snapshot_inputs.py`, `scripts/pcb_v5/verify_release.py`, `evals/pcb_v5/test_verify_process.py`.
- **Behavior:** copy approved contract/rules/qualified parts/fixtures/verifier into a read-only disjoint submission directory; generator outputs go to a separate mutable project directory; verifier runs in a separate subprocess/cwd with clean env and writes release report to verifier-owned output; reject if snapshot/contract/verifier/modified fixture hash changed; previously issued release reports immutable; record `isolation_level` accurately (`process`/`read-only-dir` here; kernel/container/user isolation may be additional). Generator must not be able to edit approved inputs or verifier implementation in the verified snapshot.
- **Acceptance:**
  ```bash
  python3 -m unittest evals/pcb_v5/test_verify_process.py -v
  python3 scripts/pcb_v5/verify_release.py --snapshot /tmp/frozen-input --submission /tmp/generated-board --out /tmp/release-report
  ```
  Tests reject modified contract/rule/fixture/verifier, writable snapshot, or generation touching verifier inputs; unchanged snapshot passes; missing verifier = BLOCKED; no OS-sandbox claim unless actually present.
- **Depends:** V5-03, V5-04, V5-07.

#### V5-15 — 20-defect regression suite + valid controls — **NOW (synthetic fixtures)**
- **Goal:** prove verifiers detect known defect classes for the right reason, while valid controls pass.
- **Files/artifacts:** `evals/pcb_v5/defects/F01..F20/`, `evals/pcb_v5/test_defect_suite.py`, control fixtures, expected `{check_id, mechanism}` map.
- **Required defects from paste-2:** F01 reverse D1 (role assertion, V5-08); F02 reverse D2 (V5-08); F03 swap regulator footprint pin assignments (V5-09/V5-08); F04 remove required GPIO36 bias under configuration requiring it (V5-08); F05 competing strap resistor (V5-08); F06 swap USB D+/D− (V5-08); F07 route USB to wrong ESP32-S31 peripheral (V5-08); F08 5 V module pull-up to incompatible input (V5-08); F09 substitute inadequate input capacitor voltage rating (V5-10); F10 change qualified buck inductance to 22 µH under 36 V/2 A profile (V5-10); F11 C3 body over C4 pads (V5-11); F12 copper in antenna exclusion region (V5-11/V5-12); F13 reference-plane cut under USB (V5-11); F14 long routed decoupling trace between physically close pads (V5-11); F15 omit drill file (V5-12); F16 stale DRC evidence from previous revision (V5-03/V5-14); F17 API adapter returns empty primitive list (V5-05/V5-06); F18 factor-of-ten coordinate error (V5-05); F19 missing mandatory 3D model/envelope (V5-09/V5-11); F20 skip mandatory verification stage (V5-04/V5-14 release state machine).
- **Acceptance:**
  ```bash
  python3 -m unittest evals/pcb_v5/test_defect_suite.py -v
  ```
  Must prove 20/20 defective fixtures rejected with expected mechanism, 20/20 valid controls accepted, 0 `UNKNOWN`/empty silently converted to PASS, 0 mandatory checks bypassed. Any check unavailable must fail the suite as BLOCKED, not skip to green.
- **Depends:** V5-03, V5-04, V5-05, V5-08, V5-09, V5-10, V5-11, V5-12, V5-14.

---

### Phase 2 — External/hardware qualifications (must remain BLOCKED until real evidence exists)

#### V5-16 — Live EasyEDA/eep Gate 0 qualification run — **BLOCKED (external EDA)**
- **Goal:** complete V5-06 on the actual installed editor and API adapter, including the geometry fixture board and save/reload/export smoke tests.
- **Files/artifacts:** real run record `evidence/gate0-<date>.json`, fixture project under `easyeda-official-skill-workflow/evidence/gate0/`.
- **Acceptance:** requires a real EasyEDA Pro session/version meeting the capability manifest; records editor/CLI/API versions, signatures, fixture measurements, hashes. Without installed tool/session, status is `BLOCKED` with the missing capability listed. Never promote offline fixtures to a live PASS.
- **Depends:** V5-05, V5-06.

#### V5-17 — Real BOM part-qualification records — **BLOCKED (manufacturer/sample data)**
- **Goal:** produce V5-09 records for the actual selected critical parts and modules from manufacturer drawings/measured samples.
- **Files/artifacts:** `design/part-qualification/<MPN>.json` for every critical BOM line; references to manufacturer drawing pages/revisions and sample measurements where third-party modules differ.
- **Acceptance:** `check_part_qualification.py` passes on real records; every critical pin/pad/orientation/EPAD/envelope resolves; unresolved top/bottom, pin-number or module dimension discrepancy blocks design release. Requires human/source data; no guessed pinout.
- **Depends:** V5-09; exact BOM and manufacturer data.

#### V5-18 — Real manufacturing package export + independent CAM/DFM verification — **BLOCKED (EDA/DFM tooling)**
- **Goal:** run V5-12 on the actual candidate revision export, with independent CAM/DFM report and exact-ZIP hashes.
- **Files/artifacts:** clean revision directory with Gerber/Excellon/ZIP manifest, `evidence/T11-package.json`, external DFM report or recorded `BLOCKED`.
- **Acceptance:** hashes/read-back verified; package parser and independent viewer/CAM check pass; JLCDFM/other external DFM available and mapped to exact package; otherwise `BLOCKED` (not PASS). Release approval applies to the exact ZIP hash.
- **Depends:** V5-12, V5-14, V5-16; actual EasyEDA export + independent viewer/DFM.

#### V5-19 — Hardware T12 first-article execution — **BLOCKED (physical board/instruments)**
- **Goal:** execute V5-13 plan on a fabricated board with real measurements and serial/instrument logs.
- **Files/artifacts:** completed `evidence/T12-first-article.json` plus raw instrument/serial logs/photos, exact board/ZIP hash tie.
- **Acceptance:** all V5-13 checks satisfied with real dated readings; any polarity change restarts step 1; unmeasured switching/ripple properties remain unverified; prototype fabrication approval never implies validated operation.
- **Depends:** V5-13, V5-18; physical board, current-limited supply, DMM, probe/scope where claimed.

---

## 3. Proposed implementation order and minimal first session slice

**Recommended order:** V5-01 → V5-02 → V5-03 → V5-04 → V5-05 → V5-07 → V5-08 → V5-09 → V5-10 → V5-11 → V5-12 → V5-13 → V5-14 → V5-15 → live/hardware tickets V5-06, V5-16, V5-17, V5-18, V5-19.

**Minimal first implementation slice that can pass this session (no external EDA/hardware):**
- **V5-01** authoritative precedence + downgrade contradictions (docs/JSON/eval)
- **V5-02** additive board profiles
- **V5-03** evidence schema + revision/digest validator
- **V5-04** dependency invalidation engine
- **V5-05** Gate 0 offline unit/coverage fixtures

This slice gives one new executable eval entry point:
```bash
./evals/eval-pcb-numbers.sh
python3 -m unittest discover -s evals/pcb_v5 -p 'test_*.py' -v
```
Every ticket above must leave that command green; a zero-failure result is not evidence for the still-unimplemented tickets or BLOCKED live/hardware items.

**Second slice (next session, still offline):** V5-07, V5-08, V5-09, V5-10, V5-11, V5-12, V5-13, V5-14, then V5-15 (20-defect suite). Only after V5-15 is green should the live/hardware tickets be attempted.

---

## 4. Paste-2 coverage check

| Requested priority | Ticket(s) | Status |
|---|---|---|
| Gate 0 tool/API qualification + unit/coverage fixtures | V5-05 (offline), V5-06/V5-16 (live) | NOW / BLOCKED |
| Independent electrical contract + assertions + verifier, not self-authored after design | V5-07, V5-08, V5-14 | NOW offline |
| Exact part/pinout qualification | V5-09, V5-17 | NOW schema / BLOCKED data |
| ERC / voltage-domain / interface contract | V5-07, V5-08 | NOW offline |
| Power/thermal/regulator calculations | V5-10 | NOW |
| Actual manufacturing package/Gerber/drill verification | V5-12, V5-18 | NOW parser / BLOCKED export+DFM |
| T12 first-article | V5-13, V5-19 | NOW schema / BLOCKED hardware |
| Dependency-based evidence invalidation | V5-04 | NOW |
| 20-defect regression suite | V5-15 | NOW after verifiers |
| Remove/downgrade contradictory universal rules | V5-01 | NOW |
| Board profiles | V5-02 | NOW |
| Evidence schema/revision binding | V5-03 | NOW |
| Separate verification process | V5-14 | NOW process-level; kernel isolation extra |

**Key remaining gaps after v4.1 (do not mistake policy for proof):** no executable contract/verifier,
no Gate 0 capability manifest/fixtures, no evidence digest validator, no dependency invalidation graph,
no Gerber/drill parser, no power/thermal calculator, no T12 log validator, no separate verification
process, and active v3/v4 contradictions still present in the docs/eval. Live EDA, manufacturer
part data, DFM/CAM, and physical first-article measurement remain legitimately BLOCKED.

---

## 5. Implementation status (2026-12-27)

- **Implemented offline (verified):** V5-01 rules/precedence, V5-02 profiles, V5-03 evidence schema/validator, V5-04 invalidation engine, V5-05 Gate 0 offline fixtures, V5-07 contract/freezer, V5-08 electrical/interface/ERC verifier, V5-09 part qualification schema/checker, V5-10 power/thermal calculator, V5-11 layout/return-path verifier, V5-12 Gerber/drill fixture parser + package checker, V5-13 T12 first-article validator, V5-14 read-only snapshot + separate release verifier, V5-15 20-defect suite with valid controls; **V5-20 asking state `AWAITING_USER` before T1** (`manual_draft_user` vs `ai_automatic`, no default; `scripts/pcb_v5/user_decision.py` + tests).
- **Offline partials:** V5-09 schemas/fixtures only (real MPN records need sourced datasheets); V5-12 fixture parser only (real export/DFM requires EDA); V5-13 log validator only (real measurements require hardware); V5-14 process/read-only separation only (no kernel/container sandbox claimed).
- **Still BLOCKED:** V5-06/V5-16 live EasyEDA/`eep` Gate 0 qualification; V5-17 real manufacturer part records; V5-18 real Gerber/drill export + independent CAM/JLCDFM; V5-19 physical first-article execution.
- **Implementation files:** `scripts/pcb_v5/*.py`, `evals/pcb_v5/test_*.py`, `evals/pcb_v5/fixtures/`, `docs/pcb-numbers.json` `workflow_v5`, `docs/easyeda-workflow.md` v5, `docs/pcb-design-guardrails.md` §20, `RUNBOOK.md` §7.5, `.opencode/commands/easyeda.md`, `templates/RULES.md` §14.
- **V5-20:** `workflow_v5.workflow_states` includes `AWAITING_USER`; `asking_state` gates T1 after Gate B, options `manual_draft_user` / `ai_automatic`, `no_silent_default=true`, record `design/user-decisions.json` (`pcb_draft_layout_mode`), exit 3 from `user_decision.py check` = still asking; mode change invalidates layout/routing/package evidence and re-asks. Docs/templates/command/guardrails updated.
- **Acceptance evidence:** `python3 -m unittest discover -s evals/pcb_v5 -p 'test_*.py' -v` → 80 passed, 0 failed; `./evals/eval-pcb-numbers.sh` → 175 passed, 0 failed; `./scripts/verify.sh` → 68 passed, 0 failed. See `verification.md`.
