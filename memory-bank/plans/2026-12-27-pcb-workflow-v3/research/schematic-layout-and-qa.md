# Schematic layout rules and automated schematic QA (S1–S6)

Research note, 2026-12-27. Scope: evidence for the S1–S6 schematic gates in
[`feedback-2026-12-27.md`](./feedback-2026-12-27.md), which EDA tools check natively,
which checks require geometry/text measurement, and which rules are conventions or
heuristics. No workflow doc is edited here.

## 0. Bottom line

- **Native ERC/DRC is necessary but structurally incomplete.** KiCad ERC checks
  connectivity, pin conflicts, no-connect flags, dangling/floating labels, duplicate
  refdes, off-grid endpoints, and net-name multiplicity; it does **not** check text
  overlap, title-block intrusion, zone membership, or alignment style
  [S1][S2]. EasyEDA's native schematic DRC has documented off-sheet and off-grid
  rules and exposes rule keys such as `SHOWCOMPONENTOVERLAP`, `SHOWNETLABEL`,
  `CHECKFLOATPIN`, `REPEATREFDES`, and `ONENETNAME`, but the official schematic
  review skill maps only `SHOWDANDLING` deterministically and leaves the others
  unmapped/appendix [S3][S4][S5].
- **All S1–S6 electrical intent is deterministic once turned into a declared rule
  file** (expected pin→net table, strapping table, NC allowlist, zone rectangles,
  title-block bbox, grid). The gap is not tool capability; it is that the numbers
  and mappings must exist as inputs before the gate runs.
- **Geometry checks (S1 containment, S2 label overlap, S5 title-block/alignment)
  are feasible and already implemented in public tools**, but they depend on a
  trustworthy text/bbox source. KiCad's stroke-font text extents can be measured to
  <0.5 mm [S6]; EasyEDA's netflag/label text bbox is not exposed as measured
  geometry and is estimated in the local agent [S7].
- **Strong evidence:** one net name per net, 1-pin-net detection, NC/power-flag
  semantics, left-to-right/top-to-bottom signal flow, orthogonal wires/junctions,
  unique descriptive net names, grid alignment, title-block keepout measurability.
  **Heuristic / unvalidated:** fixed five-zone placement map, "blind reviewer
  identifies all zones in 10 s", "same-type parts in rows/columns", "power nets must
  use power symbols", near-duplicate net-name typo detection, and all
  protection/strapping heuristics whose values come from a specific datasheet.

## 1. Strong external evidence

### 1.1 IPC-2612-2010 (diagram layout and net naming)

Clause text was read from a public full-text preview; the ANSI webstore preview
confirms the clause headings (Layout, Connecting Lines, Junctions, Signal Paths,
Net Naming Conventions) [S8][S9].

- Clause 6: "Schematic diagrams shall be arranged so that they read functionally
  from left to right and/or top to bottom"; external connections/interrupted signal
  paths at outer edges; reference designators assigned left-to-right, top-to-bottom
  [S9].
- Clause 6.1: connecting lines with as few crossovers/direction changes as possible,
  drawn vertically or horizontally where possible; minimum line spacing 5.0 mm at
  1:1 [S9].
- Clause 6.2: junctions shown as single junctions, illustrated with the filled-dot
  method [S9].
- Clause 6.6: signal flow reads left-to-right and top-to-bottom; grouped signals
  enter/exit a bus at the same location [S9].
- Clause 7: net names unique and not duplicated on the same diagram, alphanumeric,
  descriptive; 7.1 net names assigned to signals connecting two or more points,
  placed close to the signal line in a consistent orientation, preferably horizontal;
  7.2.3 signal pairs use `+`/`-` or `P`/`N`; 7.3 no spaces, commas, periods, quotes,
  exclamation marks or math symbols in net names [S9].
- 4.3: schematics should be legible printed at A3 or similar; 4.6: bypass capacitors
  shown with the components they bypass [S9].

### 1.2 Vendor conventions (secondary, consistent with IPC-2612)

- Cadence: inputs left, outputs right, power pins top, ground bottom, keep functional
  groups together [S10].
- Altium: left-to-right signal flow, power ports at top/ground at bottom, power
  ports consistently oriented (positive pointing up, GND down), functional blocks
  [S11][S12]; title block on first sheet lower-right [S11].
- EMA: left-to-right flow, split sheets by functionality, group similar circuits by
  function [S13].
- These support the *direction/grouping principle* of S1, not the specific five-zone
  map.

### 1.3 KiCad 10

- Recommended schematic grid is 50 mil (1.27 mm); KiCad docs warn that off-grid pins
  and wire ends fail connectivity [S2][S14].
- Full ERC check list includes relevant deterministic items: pin not connected
  (error unless NC flag or Unconnected pin type); no-connect flag on a connected pin
  (warning); unconnected NC flag (warning); label not connected (error); label
  connected to only one pin (warning); wires not connected to anything (error);
  unconnected wire endpoint (warning); off-grid pin/wire end (warning); four-way
  junction (ignored by default); label connects more than one wire (warning);
  more than one name on a net (warning); labels/power pins similar by case only
  (warnings); duplicate reference designators (error); power input not driven
  (error); ground pin not on ground net; invalid/duplicate pin-to-pin conflicts
  [S2].
- Power symbols are virtual global-net symbols whose Value is the net name;
  no-connect flags mark intentional opens; `PWR_FLAG` tells ERC a net has a source
  [S2].
- "A net can only have one name. If two different labels are placed on the same net,
  an ERC violation will be generated." [S2]
- The published ERC list has no text-overlap, title-block keepout, wire-through-body,
  or zone-membership item [S2] [INFERENCE: absence in the complete official table].
- CLI evidence: `kicad-cli sch erc --format json --severity-all --exit-code-violations
  <sch>` (exit 5 if any violations); `kicad-cli sch export netlist --format
  kicadsexpr|kicadxml|...` [S15]. `kicad-cli` is the oracle for netlist and ERC;
  external tools also parse `.kicad_sch` directly [S6][S16].

### 1.4 EasyEDA Pro

- Official schematic DRC page: on the Net tab, two Warning-default rules — **Net
  objects need to be inside the sheet boundary** and **Net objects need to align
  with the schematic grid**. Off-sheet scope covers components, pins, reuse blocks,
  wires, net labels, short symbols, net flags, net ports, off-page connectors,
  no-connect flags, junction flags, differential-pair flags, test points; a wire is
  reported only when entirely outside the sheet [S3].
- Single-pin network error is documented as a reminder, not always a defect ("not an
  error that must be corrected") [S4].
- Multiple net labels/net flags on one conductor in V3 Flexible mode are treated as
  short-circuited [S4].
- No Connect flag can only be placed on pin endpoints and sets the pin's `No Connect`
  attribute to yes [S4a]. Built-in Net Flag symbols create power/ground/analog
  ground/protective ground nets [S4b].
- Align/Distribute and Snap-to-Grid are manual layout tools, not checks; tables,
  symbol pins and wires cannot be aligned by the align command [S4c].
- Title block is part of the drawing symbol/drawing template; the API exposes
  `showTitleBlock`/`titleBlockData`, and the A4 drawing symbol example is
  1170×825 (raw) with a title-block position property [S4d][S4e].
- `SCH_Drc.check(strict, userInterface, includeVerboseError)`: with `strict=true`,
  warnings also make the boolean false; pass `includeVerboseError=true` to get
  per-item `{rule,type,primitives}` [S5][S5a]. Documented rule keys/classes include
  `CHECKFLOATPIN`, `REPEATREFDES`, `AUTOREFDES`, `IRRREFDES`, pin-conflict
  `<type>-<type>`, `ATTRMATCHCODE`; API docs also name `ONENETNAME`,
  `SHOWFLOATING`, `SHOWDANDLING` [S5][S5a][S5b]. The official review skill's DRC
  table also lists `SHOWNC`, `SHOWPINNOCONNECT`, `SHOWCOMPONENTOVERLAP`,
  `SHOWNETLABEL` as Emitted rule keys but does not document their semantics [S5c].
- **Official `easyeda-schematic-review-skill`** (netlist-based, read-only): 55
  deterministic rules R001–R060 over a `.enet` netlist (and optional BOM/DRC/pins),
  modes quick/standard/strict; every finding needs a net/pin/component/BOM/DRC
  citation. It parses `.enet` (JLCEDA netlist JSON with `pinInfoMap` per component,
  `props.Designator`, `Value`, supplier part) [S17][S17a][S17b]. Implementing checks
  directly relevant to S2–S4/S6 include R001 single-pin net, R002 unconnected pin,
  R003 duplicate refdes, R005 DRC dangling net, R008 IC decoupling missing, R011
  BOOT pin floating, R014 differential pair incomplete, R016/R017/R019
  value/footprint/part-number missing, R020 near-duplicate net names (Levenshtein
  ≤1 standard, ≤2 strict), R023 power-entry protection missing, R025 key rail test
  point missing, R026 BOM↔netlist consistency, R029 power/ground conflict, R034
  regulator EN floating, R036/R042 regulator output/input cap missing, R048 USB-C
  CC1/CC2 missing Rp/Rd, R054 connector data line ESD/TVS missing; low-confidence
  component categories are skipped and recorded in `coverage.skippedRules`
  [S17a][S17b]. Its rules are netlist/DRC-based; bboxes are used only to crop
  annotated screenshots and `SHOWCOMPONENTOVERLAP` is unmapped [S5c][S17c].
- **Official `easyeda-eprj3-skill`** (offline `.eprj3` file parser): ERC E001
  unconnected pin, E002 single-pin net without power flag, E003 netlist≠intent,
  E004 duplicate refdes, E005/E006 PCB mismatch, E007 auto-named net, E008 output
  conflict (limited to declared pin directions); layout lint L001 symbol overlap,
  L002 part outside block frame, L003 non-orthogonal wire, L004 wire crosses symbol
  body, L005 block frames overlap, L006 free text on part, L007 part outside A4
  drawing frame (fallback 1170×825), L008 coordinate off 10 mil grid, L009 net label
  sits on part, L010 dangling wire endpoint [S18][S18a]. L007 checks only the A4
  frame, not the title-block rectangle [S18a].
- **Local `easyeda-agent` evidence** (implemented on live EasyEDA API): `sch check`
  reports `out-of-sheet` (error), `titleblock-overlap` (wire/object into title-block
  keepout), `titleblock-text-on-line` (visible text crossing title-block table
  strokes, from official full-page SVG export), `partition-overlap`, `text-overlap`,
  `text-frame-crossing`, `wire-through-body`, `pin-exit-direction`,
  `marker-overlap`, `zero-length-wire`, `unconnected-pin`, `peripheral-not-direct`
  [S7][S7a]. Title-block bbox is exact only via `sch sheet-geometry --from-svg` after
  exporting the official full-page SVG; fallback ratios carry provenance/warnings and
  cannot be claimed as measured keepout. Designator bboxes are read from the native
  `Designator` attribute; non-designator attributes are excluded from collision by
  design. Known limits: marker text bbox is estimated, free text over wires is not
  covered, and hidden/missing bboxes mean "unverified" not "zero collisions" [S7][S7b].

### 1.5 Other EDA tools (deterministic checks)

- Altium project validation includes floating net labels, floating power objects,
  duplicate nets, nets with multiple names, nets with no driving source, off-grid
  objects, and a project option **Allow Single Pin Nets** (implying detection when
  disabled) [S19][S19a].
- **kicad-sch-lint** (KiCad 10, Python, real geometry): text-overlap, text-over-body,
  text-over-wire, body-overlap, wire-through-body, wire-overlap, label-floating,
  wire-end-on-pin-line, field-on-own-body, pin-on-wire-middle, missing-junction,
  four-way-junction, dangling-wire, off-grid (1.27 mm), outside-frame or on title
  block, text-too-close, vertical-field, power-symbol-rotated, unneeded-junction;
  text metrics calibrated against `kicad-cli` PDF text layer (<0.5 mm error); limits:
  stroke font only, global label outlines approximate, text inside symbol graphics
  ignored [S6].
- **Copperhead** deterministic legibility rules: off-grid (1.27 mm), symbol-overlap,
  text-collision, wire-through-symbol, out-of-frame or over title block (default KiCad
  title block 110×34 mm bottom-right), ungrouped-symbol, unlabeled-group,
  group-overlap, empty-title-block; advisory: label-orientation, low-utilization
  (<0.5 frame area), crowding (<2.54 mm edge pitch), cross-group-wire (>50.8 mm)
  [S20].
- **kicad-evaltor** (KiCad 10): `sch.erc`, `sch.layout.text_text_overlap`,
  `text_symbol_overlap`, `symbol_symbol_overlap`, `text_off_sheet`, opt-in
  `text_wire_overlap` (KiCad masks wires behind text, so usually benign),
  `symbol_wire_overlap`, `sch.noconnect.floating` [S16].
- **kicad-gen** runs automatic ERC with all severities and text-overlap QA before
  exporting [S21]; **kicad-sch-reader** reports duplicate refdes, missing
  footprint/value, floating pins, single-pin nets, net-name conflicts, decoupling,
  hierarchical-pin completeness, DNP [S22]; **kicad-skip** can be used to parse/modify
  `.kicad_sch` S-expressions [S23]; **copper-kicad-mcp** style checks include power
  symbol direction, 4-way junction, labels-instead-of-wires, label-between-neighbours
  [S24].

## 2. Feasible deterministic checks — tool capability matrix

| Check | KiCad 10 native | EasyEDA Pro native | Third-party / script evidence |
|---|---|---|---|
| Pin/wire floating, unconnected, dangling | ERC pin_not_connected / unconnected wire / label-not-connected [S2] | `SHOWDANDLING`, `CHECKFLOATPIN`, `SHOWNC`, `SHOWFLOATING` [S5][S5c]; FAQ [S4] | R002/R005 [S17a]; E001–E002 [S18]; Altium [S19] |
| 1-pin net / label on one pin | ERC "Label connected to only one pin" warning [S2] | Single-pin network reminder [S4]; R001 with TP/ANT/single-pin-connector exemptions [S17a] | E002 [S18]; Altium Allow Single Pin Nets [S19a] |
| One net name / duplicates | ERC multiple names, similar case-only labels [S2] | `ONENETNAME`; multi-net on one wire = short [S4][S5b] | R020 near-duplicate [S17a]; Altium multiple names [S19] |
| NC flags | NC flag connected / dangling warnings; power pins [S2] | No Connect flag on pin endpoint sets attribute [S4a]; `SHOWPINNOCONNECT` [S5c] | R002 `noConnect` skip [S17a]; E001/E002 [S18] |
| Duplicate/unannotated refdes | ERC error [S2] | `REPEATREFDES`/`AUTOREFDES`/`IRRREFDES` [S5a]; R003 [S17a] | E004 [S18] |
| Off-grid / alignment to grid | ERC off-grid warning; 50 mil grid [S2][S14] | DRC off-grid Warning rule [S3]; Ctrl+Shift+G manual [S4] | L008 [S18]; L003/L004 [S18]; off-grid 1.27 mm [S6][S20]; R001 declared rows/pitch [S18b] |
| Symbol overlap / wire through body | No native ERC item [S2] | `SHOWCOMPONENTOVERLAP` key only [S5c] | L001/L004 [S18]; kicad-sch-lint [S6]; kicad-evaltor [S16]; Copperhead [S20] |
| Text/label overlap with text, symbol, wire | No native ERC item [S2] | No documented rule; `SHOWNETLABEL` semantics undocumented [S5c] | text-overlap etc. [S6]; text-collision [S20]; L006/L009 [S18]; local `text-overlap`/`marker-overlap` [S7] |
| Out-of-sheet / usable frame | No ERC item (frame not ERC) [S2] | Native off-sheet Warning rule [S3] | outside-frame [S6]; out-of-frame [S20]; L002/L007 [S18]; `out-of-sheet` [S7] |
| Title-block intrusion | No native ERC item; drawing sheet defines title block [S2] | No native documented check [S3]; title block from drawing symbol [S4d] | outside-frame/on title block [S6]; out-of-frame 110×34 mm [S20]; `titleblock-overlap` / `titleblock-text-on-line` [S7] |
| Zone membership / zone frames | No native check | No native check | Copperhead ungrouped-symbol/unlabeled-group/group-overlap [S20]; local `partition-overlap`/`text-frame-crossing` [S7] |
| Strapping / expected nets / BOM | Netlist export + custom diff [S15] | `.enet` pinInfoMap + custom diff; R026/R050 [S17a][S17b] | E003 [S18]; kicad-reader [S22] |
| Protection/decoupling heuristics | Not native ERC | Rules R008/R023/R025/R036/R042/R048/R054 [S17a] | labels as heuristic; confidence limits [S17a] |

## 3. S1–S6 evidence rating (strong vs heuristic)

### S1 Functional-zone layout — **mixed: principle strong, five-zone map heuristic**

- **Strong:** read functionally left-to-right and/or top-to-bottom; external
  terminations at outer edges; logical/functional grouping (IPC-2612 6, 6.6
  [S9]; Cadence/Altium/EMA conventions [S10][S11][S13]).
- **Heuristic:** the specific five-zone map (power top-left, U1 center, strapping
  top-right, J2 bottom-right, ESD/CC bottom-left), zone title frames, "components
  must not cross zones", and "blind reviewer identifies all five zones in 10 s".
  No standard or tool source found for this exact map, the title-frame style, or
  the 10 s threshold [INFERENCE: board-specific convention from feedback; only
  general left-to-right/functional grouping has external support].
- **Deterministic if declared:** zone rectangles + symbol membership → containment,
  ungrouped symbols, group overlap, caption present, cross-zone wires are
  implemented in Copperhead [S20] and partly in the local EasyEDA agent
  (`partition-overlap`, `text-frame-crossing`) [S7]. The 10 s readability test
  remains human/vision-only.

### S2 Net-label discipline — **mostly strong; power-symbol rule heuristic**

- **Strong:** one name per net and unique descriptive names (IPC-2612 7 [S9];
  KiCad labels/ERC [S2]; Altium [S19]; EasyEDA `ONENETNAME` and multi-net short
  [S4][S5b]); labels placed close to their line in consistent horizontal orientation
  (IPC-2612 7.1 [S9]); label/wire floating and 1-pin-net checks
  [S2][S4][S17a][S18]; NC marking semantics [S2][S4a]; no spaces/reserved chars in
  net names (IPC-2612 7.3 [S9]).
- **Deterministic geometry (feasible, needs measured text bbox):** label/label,
  label/symbol, label/wire overlap = 0 is implemented by kicad-sch-lint, Copperhead,
  kicad-evaltor, easyeda-eprj3 L009, local EasyEDA `text-overlap`/`marker-overlap`
  [S6][S7][S16][S18][S20]. Evidence is strong that the check is feasible; zero is a
  tool policy, not an IPC numeric limit. EasyEDA's marker/label text extent is
  estimated in the local agent, so measured SVG/PDF text geometry is required before
  claiming zero [S7].
- **Heuristic:** "power nets use power symbols, signals use labels" — KiCad power
  symbols are global virtual symbols [S2], EasyEDA Net Flags are built-in symbols
  [S4b], but neither ERC enforces symbol-vs-label usage; it needs net-class
  classification. Power-symbol orientation is checkable but only as info/advisory
  [S6][S24]. Near-duplicate label detection (Levenshtein) is a heuristic typo guard
  with documented exclusions (short names, complementary pairs) [S17a]. "Consistent
  NC mark" style is a convention; the electrical fact (pin has NC flag) is
  deterministic [S2][S4a].

### S3 Strapping completeness vs datasheet — **mechanism strong; mapping/value board-specific**

- **Strong mechanism:** expected pin→net mapping diff against the netlist is fully
  deterministic (EasyEDA `.enet` `pinInfoMap[pin].net` + component props [S17b];
  KiCad netlist export [S15]; E003 intent-vs-netlist [S18]). Generic rules detect
  floating BOOT/EN and missing reset pull-up (R011, R034, R010 [S17a]).
- **Heuristic/board-specific:** which pins are strapping pins, their required
  default (pull-up/pull-down), and the resistor value must come from the MCU
  datasheet; no generic EDA rule can infer "GPIO36 10 kΩ→3V3". Value checking needs
  `Value`/BOM parsing (raw value may be an expression) [S17b]. Mark the strapping
  table as the source of truth; gate = table exists with datasheet citation and
  netlist diff = 0.

### S4 Power/USB protection complete — **feasible heuristic rules; datasheet items manual**

- **Deterministic (heuristic inputs):** official EasyEDA review rules cover power
  input protection (R023), USB-C CC1/CC2 Rp/Rd (R048), regulator input/output caps
  (R042/R036), IC decoupling (R008), connector data-line ESD/TVS (R054), incomplete
  differential pair (R014), key-rail test points (R025), and BOM consistency
  (R026/R050/R016/R017/R019) [S17a][S17b]. Each rule documents its
  false-positive/false-negative boundary; category confidence below medium is skipped
  and must appear in `coverage.skippedRules` [S17a].
- **Heuristic:** all of these are pin-name/component-category heuristics, not
  standards; "power-entry protection missing" and "ESD missing" are P3/P2 warnings,
  not P0. "Pass" can mean rule skipped, not verified.
- **Manual/datasheet:** LDO stability cap type/value and ESR, fuse rating, real LCSC
  `Cxxxxx`, and placement of protection relative to connector are not provable from
  netlist alone [S17a][S17b].

### S5 Title block clear + alignment — **title-block/frame geometry strong; row alignment heuristic**

- **Strong (measurable):** title-block intrusion can be checked mechanically when
  the title-block rectangle is measured: kicad-sch-lint `outside-frame`/on title
  block [S6], Copperhead `out-of-frame` with default KiCad 110×34 mm title block
  [S20], and local EasyEDA `titleblock-overlap`/`titleblock-text-on-line` using the
  official SVG export [S7]. Native KiCad ERC has no such item [S2]; native EasyEDA
  DRC only checks the sheet boundary, not the title-block keepout [S3]; easyeda-eprj3
  L007 checks only the A4 frame [S18a]. **So native DRC-clean does not mean title
  block clear.**
- **Strong (measurable):** all objects inside usable frame/outside title block
  [S3][S6][S7][S20]; grid alignment of pins/wires/labels to 50 mil/1.27 mm
  [S2][S3][S14][S20]; text/refdes/value not over wires or symbol bodies
  [S6][S16][S20] (note kicad-evaltor treats text-on-wire as opt-in because KiCad
  masks wires behind text [S16]).
- **Heuristic:** "same-type components in rows/columns", "spacing ≥ one grid", and
  "exceptions explained" are style conventions, not in IPC-2612 or native ERC.
  They become deterministic only when declared (e.g., easyeda-eprj3 row review
  requires explicit `rows[]` with tolerance and pitch; undeclared tolerance is
  skipped, not passed [S18b]; Copperhead crowding minPitch 2.54 mm is its own
  default [S20]).
- **Measurement caveat:** title-block bbox from template-ratio estimation is not
  official measurement; local agent requires SVG-derived geometry or records a
  fallback warning [S7].

### S6 Netlist blind review — **deterministic core strong; blind-review process is procedural**

- **Deterministic:** expected-nets diff (custom script over exported netlist)
  [S15][S17b][S18]; 1-pin-net count with explicit allowlist [S2][S4][S17a][S18];
  duplicate/unannotated refdes [S2][S5a]; BOM↔netlist/value/footprint/part-number
  consistency [S17a]; strapping readback (§S3); label-overlap 0 and title-block
  intrusion 0 via geometry (§S2/§S5); itemized ERC/DRC JSON
  [S15][S5][S5a].
- **Procedural (not machine-checkable):** independent blind reviewer seeing only
  requirements + schematic + evidence, sign-off. Rationale is the observed
  generator/checker blind spot [S8: feedback file]; external tools also state ERC
  "cannot make sure the design will work" [S2] and EasyEDA review "is not a
  replacement for manual review" [S17]. Keep it as a process gate, not a simulated
  "automated check".
- **Caveat:** EasyEDA review-skill `quick` mode and low-confidence skipping mean a
  green report must include executed-rule coverage and skipped rules, not just a
  pass flag [S17a].

## 4. Practical gate recommendations (Gate B)

1. **Make Gate A carry schematic inputs:** zone rectangles + allowed symbols per
   zone; expected-nets table (refdes.pin → net, plus component value/LCSC);
   strapping table (pin, default, pull value, datasheet page); NC allowlist
   (TP/ANT/single-pin connector); rail/test-point list; title-block bbox source;
   grid pitch. Rule without declared numbers cannot be gated (consistent with
   feedback root cause [S8]).
2. **Run itemized ERC/DRC, never a boolean:** KiCad
   `kicad-cli sch erc --format json --severity-all --exit-code-violations` [S15];
   EasyEDA `sch_Drc.check(true,false,true)` and filter `type` (`fatalError`/`error`
   vs `warn`) because `strict` makes warnings fail the boolean [S5][S5a]. Gate on
   zero `error`; every `warn` needs a recorded disposition.
3. **Netlist diff gate:** export netlist (EasyEDA `getNetlistFile('design','JLCEDA')`
   `.enet` JSON [S17b]; KiCad `kicad-cli sch export netlist` [S15]), normalize, and
   require: expected-nets diff = 0; 1-pin nets = 0 after allowlist; no net with
   multiple labels/names; no near-duplicate names unless waived; NC pins are
   explicitly flagged (no stand-alone named single-pin nets). Verify EasyEDA
   `.enet` omits pin electrical type/NC status, so NC check must use pins/DRC data
   [S17b].
4. **Geometry lint gate (must measure, not eyeball):**
   - symbol/body overlap = 0; wire through body = 0; non-orthogonal = 0;
     dangling wire ends = 0; zero-length wires = 0;
   - text overlap (label/label, refdes/value/wire/body) = 0; if text extents are
     estimated or missing, mark **unverified/fail-closed**, not pass [S6][S7];
   - off-grid pin/wire/label = 0 at declared grid (KiCad 1.27 mm / EasyEDA current
     grid) [S2][S3][S14];
   - out-of-sheet = 0; title-block intrusion (objects and text) = 0 using measured
     title-block bbox (SVG export or drawing-sheet definition) [S6][S7][S20];
   - zone containment = 0 ungrouped symbols, zone overlap = 0, caption present;
     cross-zone wire count reported against declared allowance [S20][S7].
5. **Strapping/protection/BOM gates:** strapping table vs netlist pin-by-pin = 0
   mismatches (with values); run EasyEDA review rules in `standard`/`strict` (or
   equivalent scripts) as *advisory/heuristic with coverage report*, not as
   sole evidence; require datasheet-based checklist sign-off for S4 items (LDO caps,
   fuse, CC resistors, ESD, real LCSC parts) [S17a].
6. **Keep vision/human checks separate and labeled:** five-zone readability, 10 s
   recognition, signal-flow readability, same-type row/column aesthetics, blind
   review. Capturing zoomed zone screenshots is fine for Gate B evidence but cannot
   replace bbox/netlist checks [S7][S17].
7. **Fail closed:** any geometry item without measured bbox, any skipped rule due to
   low confidence, or any unmeasured sheet boundary must be reported as unverified
   and block, not silently pass [S7][S17a].

## 5. Open questions / unverified

- Exact semantics/severity of EasyEDA `SHOWNETLABEL`, `SHOWCOMPONENTOVERLAP`,
  `SHOWNC`, `SHOWPINNOCONNECT` are not documented in fetched official sources; a
  live probe against `sch_Drc.check(...,true)` is needed before relying on them
  [S5c].
- Whether EasyEDA Pro exposes a measured text bbox for net labels/flags; local agent
  currently estimates marker text bands [S7].
- IPC-2612-2010 exact wording was read from a public full-text preview; ANSI's
  official preview exposes only front matter/TOC [S8][S9]. Verify clause numbers
  against a licensed copy before quoting externally.
- The "10 s" five-zone recognition threshold and the specific five-zone map have no
  external source found [INFERENCE].
- Same-type row/column alignment and spacing ≥ one grid are style conventions; no
  standard or native ERC rule found. Only grid-to-connectivity alignment is
  standards/tool-backed [S2][S9][S14].

## Sources

- [S1] KiCad 10 Schematic Editor — ERC overview, no-connect, power pins/flags, labels, grids: https://docs.kicad.org/10.0/en/eeschema/eeschema.html
- [S2] KiCad 10 ERC full list, labels, power symbols, no-connection flags, grids: https://docs.kicad.org/10.0/en/eeschema/eeschema.html#list-of-erc-checks (same page anchors `#labels`, `#power-symbols`, `#no-connection-symbols`, `#power-pins-and-power-flags`, `#snapping`)
- [S3] EasyEDA Pro — Check for Off-Sheet Objects and Off-Grid Pins: https://prodocs.easyeda.com/en/schematic/design-check-drc
- [S4] EasyEDA Pro — Schematic FAQ (single-pin network, multi-net on one wire, grid align): https://prodocs.easyeda.com/en/faq/schematic
- [S4a] EasyEDA Pro — No Connect: https://prodocs.easyeda.com/en/schematic/place-no-connect
- [S4b] EasyEDA Pro — Net Flag: https://prodocs.easyeda.com/en/schematic/place-net-flag
- [S4c] EasyEDA Pro — Align: https://prodocs.easyeda.com/en/schematic/layout-align
- [S4d] EasyEDA Pro — Project Drawing Settings: https://prodocs.easyeda.com/en/schematic/design-project-drawing-setting
- [S4e] EasyEDA Pro — TMDevice A4 drawing symbol example: https://prodocs.easyeda.com/en/format/examples/device/tm-device
- [S5] Local `easyeda-api/references/classes/SCH_Drc.md` and `easyeda-api/references/classes/SCH_PrimitiveWire.md`
- [S5a] Local `easyeda-api/references/interfaces/ISCH_DrcError.md`, `easyeda-api/references/classes/SCH_Drc.md`
- [S5b] Local `easyeda-api/references/classes/SCH_PrimitiveWire.md`; `easyeda-api/guide/cli.md` §VII
- [S5c] Official easyeda-schematic-review-skill DRC rule mapping: https://github.com/easyeda/easyeda-schematic-review-skill/blob/main/references/drc-rules.md
- [S6] kicad-sch-lint: https://github.com/rashuky/kicad-sch-lint
- [S7] Local `easyeda-agent/references/schematic.md` (`sch check` findings, out-of-sheet, titleblock rules, limits); `easyeda-agent/references/schematic-data.md`
- [S7a] Local `easyeda-agent/references/schematic-data.md` and `easyeda-agent/references/schematic-placement.md`
- [S7b] Local `easyeda-agent/references/schematic-layout-conventions.md` §11 (sheet/title-block keep-out via SVG; fallback provenance)
- [S8] Local feedback: `memory-bank/plans/2026-12-27-pcb-workflow-v3/research/feedback-2026-12-27.md`
- [S9] IPC-2612-2010 full-text preview clauses 4, 6, 6.1, 6.2, 6.6, 7: https://avadocuments2026.com/preview/ipc-2612-2010.pdf (official ANSI webstore preview, TOC/scope only: https://webstore.ansi.org/preview-pages/IPC/preview_IPC+2612-2010.pdf)
- [S10] Cadence — What is a PCB Schematic: https://cadence.com/en_US/home/explore/what-is-schematic.html
- [S11] Altium — Getting Started: The Schematic: https://resources.altium.com/p/getting-started-altium-designer-schematic
- [S12] Altium — Easy Schematics Creation for Elegance and Readability: https://resources.altium.com/p/creating-elegant-and-readable-schematics
- [S13] EMA — Rules to Make Schematics Clear and Easy to Understand: https://ema-eda.com/ema-resources/blog/rules-to-make-schematics-clear-and-easy-to-understand
- [S14] KiCad Python — Schematic API (50 mil/1.27 mm grid): https://docs.kicad.org/kicad-python/schematic.html
- [S15] KiCad CLI — `sch erc` and `sch export netlist`: https://docs.kicad.org/master/en/cli/cli.html
- [S16] kicad-evaltor: https://github.com/attahiruj/kicad-evaltor
- [S17] EasyEDA Schematic Review Skill README: https://github.com/easyeda/easyeda-schematic-review-skill/blob/main/README.md
- [S17a] EasyEDA Schematic Review Skill rule catalog: https://github.com/easyeda/easyeda-schematic-review-skill/blob/main/references/rule-catalog.md (checklist: `references/review-checklist.md`)
- [S17b] EasyEDA Schematic Review Skill netlist format: https://github.com/easyeda/easyeda-schematic-review-skill/blob/main/references/netlist-format.md
- [S17c] EasyEDA Schematic Review Skill screenshot/bbox usage: https://github.com/easyeda/easyeda-schematic-review-skill/blob/main/scripts/capture-screenshots.mjs
- [S18] EasyEDA Pro eprj3-skill checks: https://github.com/easyeda/easyeda-eprj3-skill/blob/main/docs/checks.md
- [S18a] EasyEDA Pro eprj3-skill layout lint implementation (L007 A4 frame): https://github.com/easyeda/easyeda-eprj3-skill/blob/main/scripts/lib/lint.js
- [S18b] EasyEDA Pro eprj3-skill layout review declarations (rows/tolerance/pitch): https://github.com/easyeda/easyeda-eprj3-skill/blob/main/docs/layout-review.md
- [S19] Altium — Violations Associated with Nets: https://www.altium.com/documentation/altium-designer/violations-associated-with-nets?version=21
- [S19a] Altium — Project Options / Allow Single Pin Nets: https://www.altium.com/documentation/altium-designer/accessing-defining-managing-project-options
- [S20] Copperhead — Schematic legibility rules: https://docs.copperhead.sh/reference/schematic-legibility/
- [S21] matialegre/kicad-gen (ERC + text-overlap QA): https://github.com/matialegre/kicad-gen
- [S22] alwaysmy/kicad-sch-reader: https://github.com/alwaysmy/kicad-sch-reader
- [S23] psychogenic/kicad-skip: https://github.com/psychogenic/kicad-skip
- [S24] copper-kicad-mcp SCHEMATIC_STYLE: https://github.com/claynicholson/copper-kicad-mcp/blob/main/docs/SCHEMATIC_STYLE.md
