# Antenna keepout and RF layout — ESP32-S3 and ESP32-S31 modules

Research note, 2026-12-27. Scope: evidence for antenna-keepout, placement, copper/housing/metal constraints, RF layout rules, and geometric verification in the PCB workflow. Covers ESP32-S3-WROOM-1/-1U, ESP32-S3-MINI-1/-1U, ESP32-S31-WROOM-1/-1U, and ESP32-S31-WROOM-3/-3U. No workflow docs are edited here.

## 0. Bottom line

1. **The base-board antenna keepout numbers are not in the module datasheets.** The ESP32-S3 and ESP32-S31 module datasheets give the module outline and an "Antenna Area" depth, then point the reader to *Hardware Design Guidelines → General Principles of PCB Layout for Modules* for the base-board keepout. Gate A must cite both the module datasheet (geometry) and the hardware design guideline (clearance rule) [S5][S6][S11][S12][S1][S7].
2. **ESP32-S3 base-board clearance figure (antenna feed point on the right):** antenna depth **6 mm** for WROOM-1 (and drawn generically for S3 modules); clearance area extends **Min 15 mm** on the side opposite the feed point, **Max 2 mm** past the feed-point-side module edge, and **Max 1 mm** past the antenna end [S3]. WROOM-1 module width 18 mm → derived 35 × 7 mm clearance rectangle [S3][S5][INFERENCE]. MINI-1 antenna depth is **5.05 mm**, width 15.4 mm; applying the same offsets gives 32.4 × 6.05 mm [S6][S3][INFERENCE].
3. **ESP32-S31 base-board clearance figure (antenna feed point on the left):** **Min 15 mm** on the side opposite the feed point; antenna depth **6 mm**; other clearance-area margins are drawn but not numerically labelled [S9]. Module widths are 18 mm (WROOM-1) and 22 mm (WROOM-3) → explicit minimum regions 33 × 6 mm and 37 × 6 mm [S11][S12][S9][INFERENCE].
4. **Placement:** put the module's on-board PCB antenna **outside the base board** and the antenna feed point closest to the board edge; preferred examples are **board-corner positions** (✓). If the antenna cannot extend beyond the edge, cut off the base board on both sides of the antenna and below it; do **not** centre the module on the board with a hollowed-out clearance on all four sides. Place sufficient ground copper and dense ground vias near the antenna [S1][S4][S7][S10].
5. **Clean volume / enclosure:** the antenna area and the area 15 mm outside it should be kept clean — no copper, routing, or components; the module must not be covered by any metal shell [S13]. Inside the end-product housing, keep at least **15 mm clearance in all directions** around the PCB antenna [S2][S8]. The final end product should be tested for throughput and communication range [S2][S8].
6. **ESP32-S31-specific data exists but is preliminary.** S31 module datasheets are marked PRELIMINARY (v0.5 WROOM-1, v0.7 WROOM-3) [S11][S12]; the S31 hardware design guideline mirrors the S3 wording but its keepout figure labels only "Min 15", not Max 2/Max 1 [S7][S9].
7. **RF-trace rules are for chip-down/custom-antenna designs and external-antenna (U) variants, not the integrated module antenna path.** IPEX connectors require all layers clear underneath; chip-down RF traces require 50 Ω, no layer changes, 135°/arc bends, continuous adjacent ground, and a nearby matching network [S2][S8].

## 1. Module geometry and antenna area (primary sources)

All dimensions in mm. Module sizes are nominal (with tolerances in the datasheet); antenna area is the section at the module end that contains the PCB antenna.

| Module | Module outline (mm) | Antenna area (mm) | Variant keepout status | Source |
|---|---:|---:|---|---|
| ESP32-S3-WROOM-1 | 18.0 × 25.5 × 3.1 (±0.2, ±0.2, ±0.15) | 18 × 6 | PCB antenna; keepout zone shown at antenna end | [S5] §10.1, §3.1, §11.1 |
| ESP32-S3-WROOM-1U | 18.0 × 19.2 × 3.2 | none | External antenna connector; datasheet: "has no antenna keepout zone" | [S5] §1, §3, §10.1 |
| ESP32-S3-MINI-1 | 15.4 × 20.5 × 2.4 | 15.4 × 5.05 | PCB antenna; keepout zone shown at antenna end | [S6] §10.1, §3.1, §11.1 |
| ESP32-S3-MINI-1U | 15.4 × 15.4 × 2.4 | none | External antenna connector; no antenna keepout zone | [S6] §1, §3, §10.1 |
| ESP32-S31-WROOM-1 | 18.0 × 25.5 × 3.1 | 18 × 6 | PCB antenna; keepout zone shown at antenna end | [S11] §10.1, §3.1, §11.1 |
| ESP32-S31-WROOM-1U | 18.0 × 20.5 × 3.2 | none | External antenna connector/pin; no antenna keepout zone | [S11] §1, §3, §10.1 |
| ESP32-S31-WROOM-3 | 22.0 × 30.0 × 3.5 (±0.2, ±0.2, ±0.15) | 22 × 6 | PCB antenna; keepout zone shown at antenna end | [S12] §10.1, §3.1, §11.1 |
| ESP32-S31-WROOM-3U | 22.0 × 24.0 × 3.5 | none | External antenna connector/pin; no antenna keepout zone | [S12] §1, §3, §10.1 |

Notes:
- The "Keepout Zone" in the pin-layout figure is the antenna clearance on the module; the same note in both S3 and S31 datasheets redirects base-board keepout dimensions to the hardware design guidelines [S5][S6][S11][S12].
- S31 datasheets explicitly note: *"If RF function is enabled, make sure an antenna is connected to avoid unstable behavior or potential damage to the RF circuit"* [S11][S12]. A U-variant still needs an external antenna and a validated connector/IPEX keepout.
- The S31 module datasheets are labelled **PRELIMINARY** (v0.5 and v0.7); re-check against the released version before fabrication [S11][S12].

## 2. Base-board keepout geometry

### 2.1 Official rules

**Placement and clearance (common wording for S3 and S31):**
- "It is suggested to place the module's on-board PCB antenna outside the base board, and the feed point of the antenna close to the edge of the base board." In the placement examples, ✓ positions are strongly recommended and unmarked positions are not [S1][S7].
- If the antenna cannot extend beyond the board edge: *"the feed point should still be placed as close to the board edge as possible. Then cut off the base board on both sides of the antenna and below it … Note that the module should not be placed in the center of the board with clearance created by hollowing out on all four sides."* [S1][S7]
- *"Please note that sufficient ground copper and dense ground vias should be placed on the base board near the antenna."* [S1][S7]
- The ESP-FAQ adds: *"The antenna area of the module and the area 15 mm outside the antenna should be kept clean (namely no copper, routing, components on it)."* and *"Please make sure that the module is not covered by any metal shell."* [S13]

### 2.2 Keepout figures — what the numbers mean

**ESP32-S3 keepout figure** [S3]:
- Module is drawn with the antenna feed point on the **right**.
- Labelled dimensions: **Min 15** (left side of module, opposite feed point), **Max 2** (right side, feed-point side), **Max 1** (above the antenna end), and **6** (antenna depth) [S3].
- The dashed clearance area defines where base-board material is removed / kept clear. Interpreting the arrows as extensions of that clearance rectangle beyond the module outline (not as minimum copper clearances on those sides) is **[INFERENCE]** from the figure geometry.
- Therefore the full S3 WROOM-1 rectangle in module-local coordinates is **35 × 7 mm** with feed side right; the S3 MINI-1 rectangle is **32.4 × 6.05 mm** when the same offsets are applied to its 15.4 × 5.05 mm antenna area **[INFERENCE]**; no per-MINI figure is published [S3][S5][S6].

**ESP32-S31 keepout figure** [S9]:
- Module is drawn with the antenna feed point on the **left**.
- Labelled dimension: **Min 15** from the module right edge to the clearance boundary, plus antenna depth **6** [S9].
- The figure also draws the red clearance area slightly beyond the module's left/top edges, but **no numeric Max margin is labelled**. Do not invent Max 2/Max 1 for S31.
- Explicit minimum regions: WROOM-1 18 mm wide → **33 × 6 mm**; WROOM-3 22 mm wide → **37 × 6 mm** **[INFERENCE]** from the generic S31 figure plus module widths [S9][S11][S12].

**Coordinate convention for a gate calculation** (top view, origin at antenna end / module width endpoints; x to the right, y inward):
- S3 family (feed point right): clearance rectangle `x ∈ [−15, W + 2]`, `y ∈ [−1, A]`, where `W` is module width and `A` is antenna depth (6 mm WROOM-1, 5.05 mm MINI-1) **[INFERENCE from S3 figure]** [S3][S5][S6].
- S31 family (feed point left): explicit required region `x ∈ [0, W + 15]`, `y ∈ [0, A]` with `A = 6 mm`; the red figure area extends beyond the feeding end without a published number [S9][S11][S12]. Treat the unlabelled margin as an open spec item, not as a made-up dimension.

**S3 "Max 2 / Max 1" caveat:** the S3 guideline labels these as maximum extensions of the clearance area. They should not be converted into minimum copper clearances; they also imply that board/ground should not be cut away more than necessary near the feed side and antenna end **[INFERENCE]**. If a board cutout exceeds these limits, flag it for RF review rather than silently accepting it.

**FAQ versus figures:** the ESP-FAQ's blanket "antenna area + 15 mm outside" is generic across Espressif modules [S13]. The S3/S31 hardware design guideline figures are more specific for these families [S3][S9]. For S3, using 15 mm uniformly on the feed-point side would exceed the figure's Max 2 and remove ground near the feed point; the gate should encode the family figure, record the source, and use the FAQ 15 mm statement as a general clean-zone check/reviewer flag rather than silently replacing the figure [S1][S3][S13].

### 2.3 Orientation and placement

- **Recommended:** antenna overhanging the base board edge, feed point nearest the board edge, module at a board **corner** where two board edges meet. The S3 placement figure marks the two right-corner positions ✓; the S31 placement figure marks its two left-corner positions ✓ [S4][S10].
- **Not recommended:** antenna overhanging the middle of an edge with the module away from a corner; modules placed in the centre of the board even if copper is hollowed out on all four sides [S1][S4][S7][S10].
- The module should be positioned so that the antenna feed point is closest to the edge; interposing the base board between antenna and free space should be minimised [S13].
- Low-power/general guidance in the older ESP-WROOM-02 placement guide reaches the same conclusion: edge placements with the antenna outside the host board perform best; placing the antenna on the host board with no copper beneath it costs some RF performance [S14]. This is supporting older evidence, not an S3/S31 rule.

### 2.4 Copper, ground, components, metal, and housing

| Item | Official requirement | Source |
|---|---|---|
| Base board under antenna | Cut off the base board on both sides of the antenna **and below it** if the antenna cannot overhang; Figure shows suggested clearance area | [S1][S7] |
| Clean area | Antenna area + 15 mm outside the antenna kept clean: **no copper, routing, or components** | [S13] |
| Module placement | Do not centre on board with clearance hollowed on all four sides | [S1][S7] |
| Ground near antenna | Sufficient ground copper and dense ground vias on the base board near the antenna | [S1][S7] |
| Metal | Module must not be covered by any metal shell | [S13] |
| Housing | At least **15 mm** clearance in all directions around the PCB antenna inside the housing; final product tested for throughput and range | [S2][S8] |
| IPEX / external-antenna variants | Keep **all layers clear under the IPEX antenna connector** | [S1][S2][S7][S8] |
| UART/high-speed | USB port, USB-to-serial chip, UART traces/vias/test points/header pins as far from antenna as possible; UART guarded by ground copper/vias | [S2][S8] |
| High-frequency parts | Antenna away from crystals, DDR SDRAM, high-frequency clocks, etc.; no high-frequency traces close to RF trace | [S1][S7] |

Unverified/unspecified:
- The FAQ does not explicitly say "all layers"; "no copper" plus "cut off the base board ... below it" makes clearing **every copper layer** and cutting the substrate the faithful interpretation **[INFERENCE]**. On a 2-layer board "both sides" is unambiguous; on a 4+ layer board checking only top and bottom is insufficient **[INFERENCE]**.
- No official numeric distance for specific metal parts other than the housing 15 mm and "no metal shell" was found for S3/S31. No official battery or cable distance number was found in the S3/S31 guidelines; placing batteries/metal cables outside the antenna zone and outside the 15 mm housing clearance is a conservative application of the clean-area rule **[INFERENCE]**.
- "Dense ground vias" has no numeric spacing in the S3/S31 guideline [S1][S7]; record a via inventory and obtain reviewer sign-off rather than claiming an official threshold.

## 3. RF layout guidance (chip-down, custom antenna, and connector paths)

These rules appear in the S3/S31 hardware design guidelines' RF section. They apply to chip-down/custom antenna layouts and external-antenna paths; a PCB-antenna module has its antenna and matching integrated, so the host board does not route a 50 Ω feed [S1][S2][S7][S8][INFERENCE].

| Requirement | ESP32-S3 | ESP32-S31 | Source |
|---|---|---|---|
| RF trace impedance | 50 Ω; reference plane is layer adjacent to chip | 50 Ω; reference plane is third layer for the shown stack-up; use adjacent layer if stack-up does not have the wide-trace/pad transition issue | [S2] §1.4.4; [S8] §1.4.4 |
| Matching network | CLC required for chip tuning; 0201 components close to pin, zigzag | CLCCL matching circuit required for chip tuning; 0201 components close to pin, zigzag | [S2]; [S8] |
| Second-harmonic stub | Stub on ground pad of grounding capacitor near chip; length **15 mil**; impedance **100 Ω ±10 %** depending on stack-up; clear layer 2 under stub because reference is layer 3; not needed for 0402+ packages | Same 15 mil / 100 Ω ±10 % stub rule; third-layer reference, layer-2 clearance under trace | [S2]; [S8] |
| IPEX connector | Keep all layers clear under connector | Keep all layers clear under connector | [S2]; [S8] |
| Custom PCB antenna | Validate by simulation and real-world testing on a development board; consider additional CLC matching near antenna | Same | [S2]; [S8] |
| RF trace routing | Consistent width, no branches, short, dense ground vias around; outer layer, no vias/layer changes; 135° or arcs; complete adjacent ground; no traces under RF trace where possible | Same | [S2]; [S8] |
| Isolation | No high-frequency traces nearby; keep crystals, DDR, high-frequency clocks, USB, USB-serial, UART away from antenna; guard UART with ground/vias | Same, plus explicit list of USB port, USB-to-serial, UART traces/vias/test points/header pins | [S2]; [S8] |
| End product | Test final end product for throughput and communication range | Same | [S2]; [S8] |

## 4. Geometric verification — gate-ready method

### 4.1 Tool reality (EasyEDA Pro)

- EasyEDA Pro has a **Prohibited Region** primitive with options for Component, Fill region, Track, Copper, and Plane Zone. For Fill region the option is only for DRC checking and does *not* cut the fill like the Copper option; Copper cuts the copper skin for the prohibited region and Plane Zone cuts the plane copper [S15].
- The file-format documentation describes `REGION` as a primitive carrying region constraints, including prohibit types for component, via, routing, fill, copper, and inner plane; the region is read by automatic placement/routing tools, not just drawn [S16].
- EasyEDA board outline and cutout/hole primitives can define physical board cutouts [S17]. A copper keepout alone does not remove base-board material; the cutout must also be represented in the board outline/cutout geometry where the guideline says cut off the base board [S1][S17][INFERENCE].

**Implication:** a Prohibited Region drawn on one layer is not proof that all copper layers, the board outline, and 3D/mechanical metal are clear. Gate evidence should read back the actual board primitives (or export Gerber/Excellon) and test geometry. Screenshots are auxiliary only [S13][INFERENCE].

### 4.2 Deterministic check

Given the chosen module and footprint placement (anchor position + rotation; mirror coordinates if placed on the bottom side):

1. **Resolve the rule inputs from sources** (not from memory):
   - module variant, `W` (width), `A` (antenna depth), feed-point side;
   - family clearance figure: S3 `Min15 / Max2 / Max1` [S3]; S31 `Min15` + antenna band and unlabelled margins [S9];
   - U-variant: no PCB antenna keepout, but IPEX all-layers-clear rule [S1][S7];
   - housing clearance 15 mm all directions [S2][S8].
2. **Build `K_req`** in board coordinates from the module-local rectangle defined in §2.2. Record its polygon and source URLs. For S31, record the unlabelled margin as an open assumption if the copied figure clearance is used.
3. **Collect geometry from the actual board:** board outline polygon; every copper object on every copper layer (tracks, arcs, pads, vias, copper regions, plane zones/pours); drill holes; component footprint courtyards/3D bodies; connector/shield/battery/metal mechanical bodies. If native readback cannot enumerate something, export Gerber/Excellon and parse/check those files; name the method in evidence.
4. **Fail conditions (Gate C and re-run at Gate D after pour refill/routing):**
   - `intersection(K_req, board_material_area) != 0` → **FAIL** (unless the antenna is overhanging and the board material is genuinely outside the module antenna/clearance region; verify no board/copper under the antenna) [S1][S7].
   - `intersection(K_req, copper_on_any_layer) != 0` → **FAIL**.
   - `intersection(K_req, track/via/pad/drill/component_body) != 0` → **FAIL**.
   - module is centred with a hole all around the antenna → **FAIL** [S1][S7].
   - module antenna is not at the preferred corner/edge orientation and feed point is not nearest the board edge → **FAIL or documented RF owner waiver** [S4][S10].
   - for S3, cutout/clearance extends beyond Max 2 on the feed-point side or Max 1 past the antenna end → **REVIEW/FAIL unless RF owner signs off** [S3][INFERENCE].
   - no base-board cutout when the antenna does not overhang → **FAIL** [S1][S7].
   - any component, metal part, battery, or cable inside the antenna clean area or the 15 mm housing clearance → **FAIL** [S13][S2][S8].
   - module covered by a metal shell → **FAIL** [S13].
   - external-antenna U variant: any copper on any layer under the IPEX connector → **FAIL** [S2][S8].
5. **Review-only / no official numeric threshold:**
   - ground copper and dense ground vias near the antenna — record via count and nearest-via distances around the module ground edge and obtain reviewer sign-off; do not present an invented spacing as Espressif official [S1][S7][INFERENCE].
   - S31 unlabelled clearance margins and any copied-figure overlay — record as an assumption/open item [S9].
6. **Gate A must stop if the rule cannot be found.** Write the exact module + guideline source + numeric rectangle into `design/RULES.md` before placement. "From datasheet" is incomplete because the module datasheet only supplies the antenna-area depth and module width, not the base-board offsets [S5][S6][S11][S12].

### 4.3 Evidence format (suggested)

Store as JSON under the existing evidence directory, e.g.:

```json
{
  "module": "ESP32-S31-WROOM-1",
  "source_urls": [
    "https://documentation.espressif.com/esp32-s31-wroom-1_wroom-1u_datasheet_en.pdf",
    "https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s31/pcb-layout-design.html",
    "https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s31/_images/esp32s31-module-clearance.png"
  ],
  "module_width_mm": 18.0,
  "antenna_depth_mm": 6.0,
  "feed_side": "left",
  "keepout_rect_mm": {"x_min": 0.0, "x_max": 33.0, "y_min": 0.0, "y_max": 6.0},
  "keepout_note": "x origin at module left edge; S31 explicit Min15 extends from module right edge (x=18) to x=33; unlabelled margin at feed end/top is an open item",
  "placement": {"anchor_mm": [0, 0], "rotation_deg": 90, "side": "top"},
  "method": "gerber_copper_scan | native_pcb_readback",
  "intrusions": {"board_outline": 0, "copper_layers": 0, "drills": 0, "components": 0, "metal_mechanical": 0},
  "housing_clearance_mm": 15.0,
  "ipx_all_layers_clear": true,
  "ground_via_inventory_near_antenna": {"count": 0, "min_spacing_mm": null},
  "result": "PASS | FAIL | STOP",
  "evidence_files": []
}
```

The rectangle example above is illustrative for a left-feed-point S31 module with the coordinate convention of §2.2; the actual anchor/rotation must come from the placed footprint. Expand `K_req` by a stated allowance if desired for module dimensional tolerance (±0.2 mm in the datasheets) — that is an engineering choice, not an Espressif requirement **[INFERENCE]** [S5][S6][S12].

## 5. Workflow gate recommendations

| Gate | Additions required by this evidence |
|---|---|
| **Gate A (before schematic / placement)** | Required numeric fields: module variant; `W`; `A`; feed-point side; clearance offsets with family figure URL; derived `K_req`; U-variant IPEX all-layers-clear flag; housing clearance 15 mm all directions; metal-shell prohibition; RF/antenna test requirement. Record S31 unlabelled margins as an open item; do not let "datasheet says" substitute for the hardware design guideline. |
| **Gate C (after placement, before routing)** | Module anchor/rotation/feed-side recorded; antenna at preferred corner/edge and not centred with 4-side hollow; zero board/copper/track/via/component intrusion in `K_req`; S3 cutout within Max 2 / Max 1 unless waived; no metal shell/part/battery/cable in antenna clean area or 15 mm housing zone; ground-via inventory near antenna recorded. Evidence = readback/Gerber geometry report + optional screenshot. |
| **Gate D (after routing, before delivery)** | Re-run `K_req` check after pour refill and any routing; no copper/wire/via/component intrusion; all-layer check on 4+ layer boards; IPEX all-layer clear on U variants; final product throughput/range test recorded as an RF release item. Any keepout intrusion = fail regardless of DRC/airwires. |

**Verification method acceptance:** Gate C/D evidence must name the source (`native_pcb_readback` vs `gerber_copper_scan`) and the board/Gerber file hash. A screenshot showing an empty antenna area is not enough; the geometric report is the primary artifact, with a visual check as auxiliary [S13][S15][S16].

## 6. Unverified items and limitations

- **No S3/S31-specific empirical keepout study** was found: Espressif gives geometry and end-product test instructions, not measured sensitivity curves for offset distances [S1][S7].
- **ESP32-S31 module datasheets are PRELIMINARY**, and the S31 guideline uses the same generic module-placement wording [S11][S12][S7].
- **S31 keepout figure only labels Min 15 and antenna depth 6**; the other dashed-clearance margins are unlabelled [S9].
- **S3 MINI-1 has no separate base-board keepout figure**; applying S3's Min15/Max2/Max1 offsets to the 15.4 × 5.05 mm MINI-1 antenna area is an inference [S3][S6].
- **"No copper on all layers"** is not written verbatim in the ESP-FAQ; it follows from "no copper, routing, components" plus "cut off the base board ... below it" and the explicit all-layers IPEX rule [S13][S1][S7][INFERENCE].
- **The S3 Max 2 / Max 1 values** are read from arrow dimensions on the figure; the text does not separately explain them. Treat their interpretation as [INFERENCE] and keep the linked figure in evidence [S3].
- **No numeric via-density, battery, cable, or non-housing metal spacing** was found in the S3/S31 documents [S1][S2][S7][S8].
- **Native EasyEDA API readback methods** for all copper objects are not validated in this note; use native readback only after checking current API docs, otherwise use Gerber geometry [S15][S16][S17].

## 7. Sources (all URLs checked 2026-12-27)

[S1] Espressif, *ESP32-S3 Hardware Design Guidelines — PCB Layout Design* (HTML; latest):  
https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/pcb-layout-design.html

[S2] Espressif, *ESP32-S3 Hardware Design Guidelines* (PDF, Release master; relevant sections 1.4.3–1.4.7):  
https://documentation.espressif.com/esp-hardware-design-guidelines/en/latest/esp32s3/esp-hardware-design-guidelines-en-master-esp32s3.pdf

[S3] Espressif, *Keepout Zone for ESP32-S3 Module's Antenna (Antenna feed point on the right)* figure:  
https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/_images/esp32s3-module-clearance.png

[S4] Espressif, *Placement of ESP32-S3 Modules on Base Board (antenna feed point on the right)* figure:  
https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/_images/esp32s3-module-place-on-base-board-right.png

[S5] Espressif, *ESP32-S3-WROOM-1 & ESP32-S3-WROOM-1U Datasheet*, v1.8 (pin layout p.10; physical dimensions p.42; land pattern p.45):  
https://documentation.espressif.com/esp32-s3_wroom-1_wroom-1u_datasheet_en.pdf

[S6] Espressif, *ESP32-S3-MINI-1 & ESP32-S3-MINI-1U Datasheet*, v1.7 (pin layout p.10; physical dimensions p.42; land pattern p.45):  
https://documentation.espressif.com/esp32-s3-mini-1_mini-1u_datasheet_en.pdf

[S7] Espressif, *ESP32-S31 Hardware Design Guidelines — PCB Layout Design* (HTML; latest):  
https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s31/pcb-layout-design.html

[S8] Espressif, *ESP32-S31 Hardware Design Guidelines* (PDF, Release master; relevant sections 1.4.4 and 1.4.7):  
https://documentation.espressif.com/esp-hardware-design-guidelines/en/latest/esp32s31/esp-hardware-design-guidelines-en-master-esp32s31.pdf

[S9] Espressif, *Keepout Zone for ESP32-S31 Module's Antenna (Antenna feed point on the left)* figure:  
https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s31/_images/esp32s31-module-clearance.png

[S10] Espressif, *Placement of ESP32-S31 Modules on Base Board (antenna feed point on the left)* figure:  
https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s31/_images/esp32s31-module-place-on-base-board-left.png

[S11] Espressif, *ESP32-S31-WROOM-1 & ESP32-S31-WROOM-1U Datasheet*, v0.5 PRELIMINARY (pin layout p.12; physical dimensions p.64; land pattern p.67):  
https://documentation.espressif.com/esp32-s31-wroom-1_wroom-1u_datasheet_en.pdf

[S12] Espressif, *ESP32-S31-WROOM-3 & ESP32-S31-WROOM-3U Datasheet*, v0.7 PRELIMINARY (pin layout p.12; physical dimensions p.64; land pattern p.67):  
https://documentation.espressif.com/esp32-s31-wroom-3_wroom-3u_datasheet_en.pdf

[S13] Espressif, *ESP-FAQ — Hardware Design*, section on modules with PCB antennas:  
https://docs.espressif.com/projects/esp-faq/en/latest/hardware-related/hardware-design.html  
(also PDF: https://documentation.espressif.com/esp-faq/en/latest/esp-faq-en-master.pdf)

[S14] Espressif, *ESP-WROOM-02 PCB Design and Module Placement Guide* (supporting older placement evidence):  
https://documentation.espressif.com/esp-wroom-02_pcb_design_and_module_placement_guide_0.pdf

[S15] EasyEDA, *Prohibited Region | EasyEDA Pro User Guide*:  
https://prodocs.easyeda.com/en/pcb/place-prohibited-region

[S16] EasyEDA, *TPcbRegion | EasyEDA Pro User Guide / file format*:  
https://prodocs.easyeda.com/en/format/primitives/pcb/region  
(and footprint region: https://prodocs.easyeda.com/en/format/primitives/footprint/region)

[S17] EasyEDA, *Board Outline | EasyEDA Pro User Guide*:  
http://prodocs.easyeda.com/en/pcb/place-board-outline  
and *Board Outline (Std) — board cutout/hole behavior*:  
https://docs.easyeda.com/en/PCB/Board-Outline

Supporting background only (not S3/S31-specific): Espressif *ESP32 Audio Design Guidelines* (antenna area + 15 mm clean) https://documentation.espressif.com/esp32_audio_design_guidelines__en.html ; Espressif *ESP32-C3 Wireless Adventure*, “Guidelines for RF Design” https://espressif.github.io/esp32-c3-book-en/chapter_5/5.3/5.3.4.html .
