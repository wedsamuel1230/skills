# Button ergonomics and placement for EN/BOOT (reset/boot) pairs on small embedded boards

Research note for the 2026-12-27 PCB workflow v3. Question: is there evidence for the proposed T6 rules — EN/BOOT (or RESET/BOOT) buttons on the same board edge, pair distance ≤ 30 mm, edge distance ≤ 5 mm, one-handed reach — plus header/module finger clearance and test-point/debug-header placement? Scope is workflow rule quality, not this board's layout.

Both Keenable and Parallel web search/fetch were used; primary standards, vendor documents, open reference-board files and measured reference layouts were preferred over blog/SEO pages. Evidence grades used below: **[STANDARD]**, **[VENDOR]**, **[MEASURED REF]** (official reference-board vector PDF measured here), **[PRINCIPLE]**, **[HEURISTIC]**, **[INFERENCE]**.

## Bottom line

| Proposed rule | Verdict | Basis |
|---|---|---|
| EN/BOOT pair on the same board edge | **Supported as a principle**, not a PCB standard | Controls operated together shall be grouped together and ordered by use ([MIL-STD-1472G §5.1.1.3.1–2](https://mreed.umtri.umich.edu/Anthro/MIL-STD-1472G.pdf)); both Espressif DevKitC boards and the ST Nucleo put their button pair adjacent on one edge ([DevKitC V4 layout](https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_pcb_layout.pdf), [S3-DevKitC-1 layout](https://dl.espressif.com/dl/schematics/PCB_ESP32-S3-DevKitC-1_V1.1_20220429.pdf), [Nucleo UM1724 Fig. 3](https://www.st.com/resource/en/user_manual/um1724-stm32-nucleo64-boards-mb1136-stmicroelectronics.pdf)) |
| Pair distance ≤ 30 mm | **Heuristic**; no standard gives a maximum. Standards give **minimum edge-to-edge spacing** | MIL-STD-1472G Fig. 14, NASA-STD-3001 Table 10.4-4 and DEF STAN 00-25 Fig. 28 give 6 mm minimum / 13 mm preferred edge-to-edge for **different fingers operated simultaneously**; DevKitC V4 = 15.98 mm centres (12.98 mm body gap), S3-DevKitC-1 = 10.38 mm centres (7.38 mm gap) [STANDARD][MEASURED REF] |
| Edge distance ≤ 5 mm | **Heuristic and not universal**; needs a waiver/definition | DevKitC V4 = 3.86 mm centre-to-edge; S3-DevKitC-1 = 13.94 mm centre-to-edge (buttons sit behind edge USB connectors) [MEASURED REF]. No standard specifies a button-centre edge distance |
| One-handed reach | **Must be physically tested**; coordinate proxy only | Standards state spacing values assume one-handed operation ([MIL-STD-1472G Table III note 1](https://mreed.umtri.umich.edu/Anthro/MIL-STD-1472G.pdf)) and buttons should be reachable with flexion, not extension ([ANSI/HFES 100-2007 §6.2.1.8](https://www.xybix.com/hubfs/ANSI_HFES_100-200727E2.pdf)); reach data is phone-scale, not PCB-scale |
| Not blocked by header/module | **Principle + derived keep-out**, no universal number | MIL-STD-1472G §5.1.1.3.8 (a control must not interfere with other controls); ISO/TR 7250-2 finger breadth (P95 male 20–23 mm); Nucleo manual warns shields can press the buttons; Arm/Lauterbach warn to leave probe space and avoid tall parts near debug headers |
| Test point / debug header placement | **Vendor/DFT-backed recommendations**; fixture-dependent | IPC-2221 requires accessible, identified, uncoated test points but gives no spacing/edge numbers; Altium/XJTAG/NXP/Atmosic and Arm/Lauterbach/IAR/iSYSTEM/Corelis give the practical numbers below |

**Key correction to the proposed rules:** standards constrain the *minimum gap* between adjacent buttons, not the pair's maximum distance or edge proximity. The T6 gate should add a **minimum edge-to-edge gap** (`≥ 6 mm`, target `13 mm` for different-finger/sequential operation) while treating `≤ 30 mm` and `≤ 5 mm` as starting heuristics (with an explicit waiver path for the ≥ 5 mm case).

---

## 1. What the ergonomics standards actually say

### 1.1 Grouping and sequence [STANDARD / PRINCIPLE]
- MIL-STD-1472G §5.1.1.3.1: "Controls which are operated in a task-driven sequence or which are operated together shall be grouped together along with their associated displays." §5.1.1.3.2: sequential controls shall be arranged to facilitate operation (left-to-right/top-to-bottom). URL: [MIL-STD-1472G p. 18](https://mreed.umtri.umich.edu/Anthro/MIL-STD-1472G.pdf).
- This directly supports keeping EN/RESET and BOOT adjacent on the same edge: ESP32 download entry requires holding BOOT and pressing/ releasing EN (or RESET), i.e. a deliberate two-control task ([esptool boot mode selection](https://docs.espressif.com/projects/esptool/en/latest/esp32s3/advanced-topics/boot-mode-selection.html); [DevKitC V4 guide](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html); [S3-DevKitC-1 guide](https://github.com/espressif/esp-dev-kits/blob/d929829/docs/en/esp32-s3-devkitc-1/user_guide_v1.1.rst)).
- MIL-STD-1472G §5.1.1.3.8 (control interference): size, shape and location must ensure operation of any one control does not interfere with using other controls. This is the closest standard principle for header/module clearance ([MIL-STD-1472G p. 38](https://mreed.umtri.umich.edu/Anthro/MIL-STD-1472G.pdf)).

### 1.2 Pushbutton dimensions and separation [STANDARD]
MIL-STD-1472G §5.1.4.2.1(a)(5) requires finger/hand pushbuttons (except keyboards) to meet Fig. 14 ([MIL p. 61 & Fig. 14 p. 65](https://mreed.umtri.umich.edu/Anthro/MIL-STD-1472G.pdf)):

- Diameter (bare hand): fingertip **10–25 mm**; thumb **19–25 mm**; palm **40–70 mm**.
- Displacement: fingertip **2.0–6.0 mm**; thumb/palm 3.0–38 mm.
- Resistance: fingertip 2.8–11.0 N; thumb/palm 2.8–23.0 N.
- Edge-to-edge separation **S** (bare hand):

| Use case | Minimum | Preferred |
|---|---|---|
| Single finger, single press | 13 mm | 50 mm |
| Single finger, sequential | 6 mm | 13 mm |
| **Different fingers, actuated at same time** | **6 mm** | **13 mm** |
| Thumb or palm | 25 mm | 150 mm |

- Footnote: "Different fingers — actuated at same time"; mechanical interlocks/barriers may replace spacing. A gloved-hand minimum is higher (e.g. 25 mm single finger/sequential) where gloves apply.
- NASA-STD-3001 Vol. 2 Rev. F §10.4.4.3 and Table 10.4-4 reproduce the same pushbutton numbers and state preferred separations are used unless space does not allow, then the minimum spacing or guards are required ([NASA-STD-3001 Vol. 2 p. 216](https://www.nasa.gov/wp-content/uploads/2025/05/nasa-std-3001-vol-2.pdf?emrc=6b2a08cf5a8ee)).
- DEF STAN 00-25 Part 10 §25.3 Fig. 28 agrees: single button/one finger 13 mm min, 50 mm max; sequence/single finger 6 mm min, 13 mm max; simultaneous/different fingers 6 mm min, 13 mm max (DEF STAN prints "Max" where MIL/NASA say "Preferred") ([DEF STAN 00-25 Pt 10 p. 52](<http://ergodoc.com/docs/DEF%20STAN%2000-25%20Human%20Factors%20for%20Designers%20of%20Equipment%20Pt.%2010%20Controls%20(1992).pdf>)).
- FAA HFDS §6.1.5.8 adopts MIL-STD-1472F pushbutton values and notes interlocks/barriers are an alternative ([FAA HFDS Ch. 6](https://hf.tc.faa.gov/hfds/download-hfds/hfds_pdfs/Ch6_Controls_and_visual_indicators.pdf)). FAA flight-deck guidance cites a minimum edge-to-edge button spacing of 1/4 in (6.35 mm) ([FAA/ROSA flight-deck HF guidance](https://rosap.ntl.bts.gov/view/dot/87936/dot_87936_DS1.pdf)).
- **Caveat:** these are military/space/avionics panel criteria, not consumer/dev-board standards. They use large ≥10 mm buttons; common 3×4 mm SMD tactile switches are below the MIL minimum diameter. Use them as the best available spacing evidence, not as a compliance claim.

### 1.3 One-handed reach and finger dimensions [STANDARD / RESEARCH]
- MIL-STD-1472G Table III notes: "All values are for one-hand operation. All values are for bare-handed operation." ([MIL p. 38](https://mreed.umtri.umich.edu/Anthro/MIL-STD-1472G.pdf)).
- ANSI/HFES 100-2007 §6.2.1.8 (input devices): thumb/finger-operated buttons "should be accessible during normal operation" and "activated with thumb/finger flexion, not extension"; hard-to-reach/awkward buttons cause fatigue and degraded performance ([ANSI/HFES 100-2007 p. 36](https://www.xybix.com/hubfs/ANSI_HFES_100-200727E2.pdf)). §6.2.1.9 recommends for frequent buttons 0.25–1.5 N force, 1.0–6.0 mm displacement, and support of resting finger weight. HFES 100-2026 draft keeps the accessibility/flexion rule, requires one-handed devices to be operable with either hand where reasonable, and requires accommodating hand anthropometry ([HFES 100-2026 draft](https://www.hfes.org/Portals/0/Uploads/BSR%20HFES%20100-2026%20Draft%20%28003%29.pdf)).
- ETSI EG 202 116 §5.2.3.1: for **clearance**, consider the upper range of male finger sizes; for **reach or span**, consider the lower range of female dimensions ([ETSI EG 202 116](https://www.etsi.org/deliver/etsi_eg/202100_202199/202116/01.02.01_60/eg_202116v010201p.pdf)).
- ISO/TR 7250-2:2024 table (P5/P50/P95): index finger breadth **proximal** male 19/21/23 mm, female 17/19/21 mm; **distal** male 17/18/20 mm, female 14/16/18 mm ([ISO/TR 7250-2:2024 sample p. 14](https://cdn.standards.iteh.ai/samples/84822/93588dd31d6a4a59bf35a8d7b005af5d/ISO-TR-7250-2-2024.pdf)). FAA HFDS App. B gives index finger width at the PIP joint: male P95 2.3 cm, female P95 2.1 cm ([FAA HFDS App. B](https://hf.tc.faa.gov/hfds/download-hfds/hfds_pdfs/App_B_Tech_Ops_Anthropometrics.pdf)).
- Thumb-reach research: Otten, Karn & Parsons (2013) produced 2-D thumb reach envelopes for handheld devices and found preferred control locations matched primary thumb reach zones ([PubMed 23516793](https://pubmed.ncbi.nlm.nih.gov/23516793/); [DOI](https://doi.org/10.1177/0018720812470689)). A 2018 study measured mean thumb reach 56.93 mm (SD 5.50) and 80% comfortable touch area 30.0–86.6 mm from bottom and 9.7–51.7 mm from right edge of a phone ([IOP Conf. Ser. 953 012140](https://iopscience.iop.org/article/10.1088/1742-6596/953/1/012140/pdf)).
- **Transfer limit [INFERENCE]:** these reach studies are phone/touchscreen-scale, not a 25×60 mm bare PCB. They show that ~30 mm is well inside one-handed thumb range, not that 30 mm is a required maximum.

---

## 2. Reference-board measurements [MEASURED REF]

Method: official Espressif PCB-layout PDFs were rendered as vectors with PyMuPDF; component body rectangles and board outlines were read from their page geometry and scaled by the stated board dimensions. Values are body/outline measurements, not pad centres. Both PDFs are linked below; method is reproducible from the same files.

| Board (official PDF) | Board size | Button pair & bodies | Centre-to-centre | Body edge-to-edge gap | Actuator centre to nearest edge | Notes |
|---|---|---|---|---|---|---|
| [ESP32-DevKitC V4 PCB layout](https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_pcb_layout.pdf) (page 5, silkscreen) | 27.9 × 48.2 mm | EN/SW2 + Boot/SW1, 3.0 × 4.0 mm bodies, same short USB edge | **15.98 mm** | **12.98 mm** | **3.86 mm** (body edge 1.86 mm from edge; pad extent ~0.37 mm) | Flank Micro-USB J1 on the same edge, 2.74 mm and 2.85 mm body-to-USB gaps |
| [ESP32-S3-DevKitC-1 V1.1 PCB layout](https://dl.espressif.com/dl/schematics/PCB_ESP32-S3-DevKitC-1_V1.1_20220429.pdf) (page 3) | 25.40 × 62.74 mm | BOOT/SW1 + RESET/SW2, 3.0 × 2.2 mm bodies, same short edge with two USB connectors | **10.38 mm** | **7.38 mm** | **13.94 mm** (both 7.5 mm from side edges, 5.0 mm behind USB connector bodies) | Buttons sit behind the edge USB connectors, not at the board edge |
| [Raspberry Pi Pico datasheet](https://pip.raspberrypi.com/documents/RP-008307-DS-pico-datasheet.pdf) | 51 × 21 mm | Single BOOTSEL SW1 near USB; no reset button | n/a | n/a | BOOTSEL inset near USB (App. C); debug is 3-pin SWD header on lower edge | Six test points TP1–TP6 on back incl. BOOTSEL; SWD can reset/flash without button presses (p. 5, 8, 23, 26) |
| [STM32 Nucleo-64 UM1724](https://www.st.com/resource/en/user_manual/um1724-stm32-nucleo64-boards-mb1136-stmicroelectronics.pdf) | Nucleo-64 | B1 USER + B2 RESET adjacent side-by-side (Fig. 3, p. 14) | not measured | not measured | not at outer edge (middle of board) | §7.7 note: plastic button hats are removable when a shield/application board is plugged on top, to avoid pressure and permanent reset |

**Findings from the reference boards ([MEASURED REF]):**
- Same-edge, adjacent pairing is the repeated vendor pattern for reset/boot/user pairs: DevKitC V4 (16.0 mm centres, 13.0 mm gap), S3-DevKitC-1 (10.4 mm centres, 7.4 mm gap), Nucleo B1/B2 adjacent.
- The V4 body gap of 12.98 mm lands exactly on the MIL/NASA/DEF STAN **preferred 13 mm** for different fingers/sequential operation; the S3-DevKitC-1 gap of 7.38 mm is above the 6 mm minimum but below 13 mm preferred.
- A hard **≤ 5 mm centre-to-edge** rule passes DevKitC V4 (3.86 mm) but fails S3-DevKitC-1 (13.94 mm). S3-DevKitC-1 is still an edge-oriented pair: both buttons are on the connector edge, 5 mm behind the USB bodies. Edge distance alone is therefore not a reliable proxy for accessibility.

---

## 3. Criterion-by-criterion findings

### 3.1 Same board edge
- Supported by MIL-STD-1472G §5.1.1.3.1 grouping and §5.1.1.3.2 sequential arrangement ([MIL p. 18](https://mreed.umtri.umich.edu/Anthro/MIL-STD-1472G.pdf)) and demonstrated by DevKitC V4, S3-DevKitC-1 and Nucleo ([layouts above](#2-reference-board-measurements-measured-ref)).
- No standard says "same PCB edge" for development boards. Treat it as a **workflow default**: if not on the same edge, require a written mechanical rationale (e.g. enclosure cutouts) and still pass the one-handed chord test.
- For EN/BOOT specifically, the chord operation (hold BOOT while pressing EN/RESET) makes co-location functional, not cosmetic: "[hold] Boot and then press [EN/Reset]" ([DevKitC V4 guide](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html); [esptool](https://docs.espressif.com/projects/esptool/en/latest/esp32s3/advanced-topics/boot-mode-selection.html)).

### 3.2 Pair distance ≤ 30 mm
- **No maximum pair distance exists in MIL-STD-1472G, NASA-STD-3001, DEF STAN 00-25, FAA HFDS or ANSI/HFES 100.** Those documents give minimum/preferred edge-to-edge spacing: 6 mm min / 13 mm preferred for different fingers actuated simultaneously ([MIL Fig. 14](https://mreed.umtri.umich.edu/Anthro/MIL-STD-1472G.pdf); [NASA Table 10.4-4](https://www.nasa.gov/wp-content/uploads/2025/05/nasa-std-3001-vol-2.pdf?emrc=6b2a08cf5a8ee); [DEF STAN Fig. 28](<http://ergodoc.com/docs/DEF%20STAN%2000-25%20Human%20Factors%20for%20Designers%20of%20Equipment%20Pt.%2010%20Controls%20(1992).pdf>)). Single-finger presses need 13 mm minimum edge-to-edge, so a pair meant for accidental-free single presses needs more gap than a deliberate chord pair.
- The proposed `≤ 30 mm` is a **heuristic** [HEURISTIC]:
  - It is **generous** relative to reference boards (10.4–16.0 mm centres) and inside thumb-reach envelopes (~57 mm mean thumb reach; comfortable phone area tens of mm) [Otten 2013; IOP 2018].
  - It is also **insufficient by itself**: two 3 mm-wide buttons at 7 mm centres are within 30 mm but have only 4 mm gap, below the 6 mm standard minimum. The gate must separately test gap.
- Recommended numeric rule: `centre distance ≤ 30 mm` **AND** `edge-to-edge gap ≥ 6 mm` (target `≥ 13 mm`; for 3 mm-wide switches 13 mm gap means ≥ 16 mm centres). If `gap < 6 mm`, fail unless a guard/barrier or actuator geometry prevents simultaneous/adjacent mis-press ([MIL §5.1.4.2.1(a)(6)](https://mreed.umtri.umich.edu/Anthro/MIL-STD-1472G.pdf); [FAA HFDS §6.1.5.8.1](https://hf.tc.faa.gov/hfds/download-hfds/hfds_pdfs/Ch6_Controls_and_visual_indicators.pdf)).

### 3.3 Edge distance ≤ 5 mm
- **No standard or vendor layout guide found specifies a button-centre-to-edge distance.** It is a **heuristic** [HEURISTIC] aimed at enclosure wall access and edge-accessible finger approach; S3-DevKitC-1 fails it at 13.94 mm while still being a deliberate edge pair ([measured above](#2-reference-board-measurements-measured-ref)).
- Generic board-edge clearance rules point the other way for assembly/test: components and test points are often kept ≥ 3.2 mm (preferably 3.8 mm) from board edges for ICT ([Altium](https://resources.altium.com/p/circuit-board-design-circuit-testability)); a PCB layout class warns MLCCs < 5 mm from an edge can crack under mechanical stress and asks whether there is enough space to press buttons and access test points ([MIT IAP 2024 layout assignment](https://pcb.mit.edu/archive/IAP2024/assignments/assignment_04)). Edge-mounted buttons are an intentional exception, but their pads/body can end up ~0.4–2 mm from the edge (DevKitC V4 pad extent ≈ 0.37 mm, body 1.86 mm).
- Recommended gate: define **edge distance = actuator centre to nearest board-outline segment on the pair's edge**, and report it. Use `≤ 5 mm` as the bare-board target; allow **conditional pass** when the edge is occupied by an overhanging connector/module and `d_edge ≤ 15 mm` plus the one-hand and finger-access tests pass (S3-DevKitC-1 benchmark 13.94 mm). Fail if buttons are on different edges, buried > 15 mm from the edge, or behind a tall header/module. If an enclosure exists, the controlling datum is the enclosure button/cutout alignment, not the 5 mm value.

### 3.4 One-handed reach
- **No PCB-scale numeric standard.** The applicable evidence is qualitative/experimental: MIL-STD-1472G spacing and control-placement criteria assume one-handed operation ([MIL Table III note 1](https://mreed.umtri.umich.edu/Anthro/MIL-STD-1472G.pdf)); ANSI/HFES 100-2007 §6.2.1.8 requires buttons to be accessible in normal operation and activated with flexion, not extension ([ANSI/HFES 100-2007](https://www.xybix.com/hubfs/ANSI_HFES_100-200727E2.pdf)); HFES 2026 draft requires hand anthropometry accommodation and either-hand operation where reasonable ([HFES draft](https://www.hfes.org/Portals/0/Uploads/BSR%20HFES%20100-2026%20Draft%20%28003%29.pdf)).
- Otten et al. (2013) show thumb reach envelopes and preferred locations on handheld devices ([PubMed](https://pubmed.ncbi.nlm.nih.gov/23516793/)); IOP 2018 measured ~57 mm mean thumb reach ([IOP](https://iopscience.iop.org/article/10.1088/1742-6596/953/1/012140/pdf)). That supports a 30 mm pair distance being comfortably within a thumb/finger chord on a small board, but is an **extrapolation [INFERENCE]**.
- Recommended gate: a **physical one-handed test** with the real board (and mated headers/enclosure): hold board in one hand, press-and-hold BOOT, press and release EN/RESET (the ESP download sequence), release BOOT — without a second hand, without re-gripping, and without pressing the other button accidentally. Record photo/video or signed result. Test at least the intended hand and a smaller-hand check (ETSI guidance: reach/span on lower female percentiles; clearance on upper male percentiles).

### 3.5 Header/module finger clearance
- No standard gives a numeric keep-out from a header/module to a button. Applicable evidence:
  - MIL-STD-1472G §5.1.1.3.8: location must not make one control interfere with another ([MIL](https://mreed.umtri.umich.edu/Anthro/MIL-STD-1472G.pdf)).
  - Nucleo UM1724 §7.7: button hats are removable when a shield is plugged on top to avoid pressure and permanent reset; this is a concrete vendor admission that stacked headers/modules interfere with reset/user buttons ([ST UM1724](https://www.st.com/resource/en/user_manual/um1724-stm32-nucleo64-boards-mb1136-stmicroelectronics.pdf)).
  - Finger breadth: ISO/TR 7250-2 P95 male index finger 20 mm distal / 23 mm proximal (female 18/21 mm) ([ISO/TR 7250-2](https://cdn.standards.iteh.ai/samples/84822/93588dd31d6a4a59bf35a8d7b005af5d/ISO-TR-7250-2-2024.pdf)); FAA HFDS App. B male P95 index width 2.3 cm ([FAA](https://hf.tc.faa.gov/hfds/download-hfds/hfds_pdfs/App_B_Tech_Ops_Anthropometrics.pdf)). ETSI EG 202 116 §5.2.3.1 says use upper male finger sizes for clearance ([ETSI](https://www.etsi.org/deliver/etsi_eg/202100_202199/202116/01.02.01_60/eg_202116v010201p.pdf)).
- Derived **heuristic [INFERENCE]:** draw a **10 mm-radius finger-access circle** around each actuator (half of the P95 male distal index breadth 20 mm) on the user/approach side; require no component taller than the switch actuator and no module/header/connector overhang above the actuator or inside the approach corridor. A laterally adjacent low-profile edge connector can be exempted only if 3-D/mated-header photo confirms finger access (DevKitC V4 places buttons only 2.7–2.9 mm from the USB body and still works because they flank it and are not under it; S3-DevKitC-1 has 5.0 mm behind USB bodies).
- Also apply the **mated-header test**: plug in the actual J2 header/Dupont housing and any module/shield; photograph from the user side; fail if a mating housing, cable or shield can press, cover, or shadow either button. This operational check is stronger than any single number.
- Switch actuation quality (not placement, but related): Omron tactile-switch precautions require straight vertical plunger operation and avoidance of off-centre/angled presses ([Omron tactile switch precautions](https://omronfs.omron.com/en_US/ecb/products/pdf/tac_precausions.pdf)).

### 3.6 Test-point and debug-header placement
**Standard baseline [STANDARD]:**
- IPC-2221 §3.5.6.5 and §10.2.3: when required by design, test points for probing shall be part of the conductor pattern, identified on the drawing, have sufficient area for probing without damaging the via/conductor/joint, and be free of nonconductive coating (solder resist/conformal coating) until testing is complete. No spacing or edge distances are given. URL: [IPC-2221](https://tortai-tech.com/wp-content/uploads/2023/09/IPC-2221-Generic-Standard-on-Printed-Board-Design.pdf).

**DFT / fixture guidance [VENDOR]:**
- Altium ICT guidelines: keep components and test points ≥ 3.2 mm from board edges (preferably 3.8 mm); probe sites ≥ 2.5 mm centre-to-centre (0.9 mm pads on 1.8 mm spacing is common); pad diameter ≥ 1.0 mm preferred (0.9 mm acceptable, 0.8 mm with tooling holes); keep test points ≥ 5.0 mm from components taller than 6.4 mm, ≥ 2.0 mm edge-to-edge from components taller than 2.6 mm, and ≥ 1.0 mm from all other bodies; provide 2–10 probe sites for primary power and at least two for each isolated power/ground net ([Altium](https://resources.altium.com/p/circuit-board-design-circuit-testability)).
- XJTAG: put test points on one side of the board where possible; add ground test points adjacent to signal test points and keep each signal test point within 2–3 cm of a ground point; confirm pad diameter/spacing with the fixture provider ([XJTAG](https://insights.xjtag.com/p/dft-and-commissioning-guidelines-for-jtag-test-fixtures)).
- NXP i.MX 8M Mini HDG: place test points on key signals to ease debugging; high-speed-signal test points should be ≤ 20 mil diameter and directly on the trace with no stub ([NXP](https://community.nxp.com/pwmxy87654/attachments/pwmxy87654/imx-processors/218788/1/IMX8MMHDG-NEW.pdf)).
- Atmosic board checklist: place test points for VBATLI/VBAT, VDDIO, PWD, BBOOT, UART0, UART1_TX and GND ([Atmosic](https://atmosic.com/download/8501?tmstv=1782562107)).
- **"Every rail has a test point"** is DFT best practice/vendor guidance (Altium power-site counts, Atmosic rail list, NXP key signals), **not** an IPC-2221 mandate; IPC-2221 requires test points only "when required by the design."

**Debug header placement [VENDOR]:**
- Arm/Lauterbach debug-interface placement recommendations: put the debug connector **at the PCB edge** to facilitate probe insertion; leave adequate space around the connector for probe insertion; prefer connectors with housing; avoid tall components nearby; position the trace connector close to the chip (preferably < 2 in / ~51 mm); for dual-row MIPI-20/CoreSight-20 place **even-numbered pins on the board edge** so the probe flex is not twisted ([Arm Debug & Trace Interface Spec p. 44 & p. 18](https://repo.lauterbach.com/pdfnew/app_arm_target_interface.pdf)).
- IAR: MIPI-20 trace/JTAG header should be no more than 3 in (75 mm) from the MCU and even pins should face the MCU ([IAR general PCB layout guidelines](https://docs.iar.com/probes/en/i-jet-trace/technical-specifications/general-pcb-layout-guidelines.html)).
- iSYSTEM: place the debug/trace connector as close as possible to the SoC and do not place tall components near the debug connector, to ensure probe connection ([iSYSTEM](https://www.isystem.com/downloads/winIDEA/help/pcb-design-guidelines.html)).
- Corelis: shrouded header is recommended to prevent incorrect insertion; keep JTAG cables short ([Corelis](https://www.corelis.com/education/design-testability-tips-guidelines/boundary-scan-chain)).
- Reference boards: Pico places its 3-pin SWD header on the lower board edge ([Pico datasheet §4.8, p. 23](https://pip.raspberrypi.com/documents/RP-008307-DS-pico-datasheet.pdf)); Nucleo places CN4 SWD connector at the board edge ([Nucleo UM1724 Fig. 3](https://www.st.com/resource/en/user_manual/um1724-stm32-nucleo64-boards-mb1136-stmicroelectronics.pdf)). For pin headers generally, edge placement lets I/O route outward and keeps connection access clear ([Cadence](https://resources.pcb.cadence.com/blog/how-to-place-pcb-pin-headers-without-impacting-final-form-factor)).
- ESP32-S3 evidence: Espressif's official hardware guidelines give **no placement rule** for reset/BOOT buttons or test points; they only require short CHIP_PU trace, optional RC on EN (10 kΩ/1 µF), GPIO0 pull-up, UART0 (GPIO43/44) for download/log, and a 499 Ω series resistor on U0TXD ([ESP32-S3 schematic checklist](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/schematic-checklist.html); [PCB layout page](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/pcb-layout-design.html)). Espressif's ESP32 layout guidance also says UART traces, vias, test points and header pins must be kept as far as possible from the antenna ([ESP32 PCB layout](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32/pcb-layout-design.html)). Reference-board placement (DevKitC V4/S3, Pico, Nucleo) is therefore the strongest Espressif-ecosystem evidence for button/debug-header placement, not written guideline text.

---

## 4. Recommended gates (evidence-backed and measurable)

### T6 — Button placement and access (replaces the current single-line T6 acceptance)

**Definitions (write these in Gate A):**
- `P_EN`, `P_BOOT` = tactile-switch actuator centres (component body centre; not pad-centre average if asymmetric).
- `E_pair` = Euclidean centre-to-centre distance between `P_EN` and `P_BOOT`.
- `d_edge` = shortest distance from each actuator centre to the board outline segment on the pair's edge.
- `G_body` = minimum edge-to-edge gap between switch bodies (or actuator buttons) along the line joining centres.
- Finger-access circle = 10 mm radius around each actuator on the user/approach side (derived from P95 male distal index breadth 20 mm; see §3.5).

**Checks and acceptance:**

1. **Same edge [PRINCIPLE]:** both switches on the same board edge (same outline segment; both facing the same connector/edge). Fail if on different edges unless a written mechanical rationale plus one-handed test passes.
2. **Pair distance [HEURISTIC + STANDARD minimum]:** `E_pair ≤ 30 mm` **and** `G_body ≥ 6 mm`; target `G_body ≥ 13 mm` for different-finger/sequential operation (MIL-STD-1472G Fig. 14; NASA-STD-3001 Table 10.4-4; DEF STAN 00-25 Fig. 28). If `G_body < 6 mm`, fail unless a barrier/guard or actuator geometry prevents adjacent accidental press. Record both numbers. Do **not** claim `≤ 30 mm` is standards-mandated.
3. **Edge proximity [HEURISTIC]:** record `d_edge` for both buttons. Pass if `d_edge ≤ 5 mm` (bare-board edge target); **conditional pass** if `5 < d_edge ≤ 15 mm` and the pair's edge is occupied by an overhanging edge connector/module and checks 4–5 pass (S3-DevKitC-1 benchmark 13.94 mm). Fail if `d_edge > 15 mm`, buried behind tall parts, or on different edges. If an enclosure exists, require enclosure cutout/actuator alignment and test with the enclosure.
4. **One-handed operation [STANDARD principle + empirical test]:** with board (and any mated header/shield/enclosure) in one hand, perform BOOT hold → EN/RESET press/release → BOOT release without second hand, re-grip or unintended adjacent press. Record PASS/FAIL + photo or video. Test the intended hand; include a small-hand check (ETSI: reach/span on lower female percentiles).
5. **Finger/header/module clearance [PRINCIPLE + derived heuristic]:** on the assembly drawing, draw the 10 mm-radius finger-access circle around each actuator; require zero components taller than the switch actuator and zero module/header/connector overhangs inside the circle on the approach side. Plug the actual mating header/module; take a user-side photo; fail if any housing/cable/shield covers, shadows or can press either button. Record exceptions (e.g. low-profile edge connector laterally flanking the buttons) with photo.
6. **Silkscreen [Workflow]:** "EN"/"BOOT" (or "RESET"/"BOOT") labels adjacent to the correct buttons, not under parts, not overlapping pads; optional direction arrow for the chord sequence.

**Gate C evidence package:** coordinate table (`P_EN`, `P_BOOT`, `E_pair`, `G_body`, `d_edge`, finger-circle intrusion count, obstacle list), one-handed test result/photo, mated-header 3D render/photo. Fail condition: missing numbers, `E_pair > 30 mm`, `G_body < 6 mm` without barrier waiver, one-handed test fail, or any tall obstruction in the finger-access circle without recorded exception.

### T6b — Debug header and test-point access (new companion gate before Gate C)

1. **Debug header [VENDOR]:** SWD/JTAG/UART debug connector at the board edge with probe insertion and cable exit space; for dual-row Arm 20-pin, even-numbered pins toward the edge; connector within 75 mm of MCU (trace header preferably < 51 mm / 2 in); shrouded/keyed housing preferred, otherwise pin-1 mark visible and unobstructed. Check the manufacturer's mating-plug envelope in 3-D: no tall components inside or adjacent to the plug volume (Arm/Lauterbach p. 44; IAR; iSYSTEM; Corelis). Pico-style 3-pin SWD header on the edge is an acceptable compact alternative if labelled and pin 1 is clear.
2. **UART0 / boot access [VENDOR]:** expose UART0 TX/RX/GND on the debug header or dedicated labelled test pads (ESP32-S3 defaults GPIO43/44; 499 Ω series on U0TXD recommended). Expose EN and BOOT/GPIO0 on test pads or header so boot/reset can be probed ([ESP32-S3 schematic checklist](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/schematic-checklist.html); [Atmosic checklist](https://atmosic.com/download/8501?tmstv=1782562107)).
3. **Test points [STANDARD + DFT]:** at least one labelled test pad each for 5V, 3V3, GND, EN, BOOT/GPIO0, UART0 TX and UART0 RX; add a ground TP within 2–3 cm of signal TPs for scope probing (XJTAG). Pad ≥ 1.0 mm diameter preferred, ≥ 2.54 mm centre-to-centre if standard ICT/fixture probing is planned (down to 1.27 mm only with fine probes/fixture confirmation; Altium/XJTAG). Place all TPs on one side where practical. If ICT is used, keep TPs ≥ 3.2 mm from board edge (preferred 3.8 mm) and respect tall-part clearance (≥ 5 mm from parts > 6.4 mm tall; ≥ 2 mm from parts > 2.6 mm tall; Altium). If manual probing only, edge-accessible labelled pads are acceptable, but state the intended probe method. Keep TPs/header pins out of the antenna keepout and away from RF traces (Espressif).
4. **J2 I/O header:** at board edge, pin 1 visible and clear of connector body/adjacent parts; mating plug envelope (Dupont housing) does not collide with module/USB; pin-1 clear is verified in 3-D/photo.
5. **Gate evidence:** table of debug connector/TP coordinates, distances to MCU and board edge, TP spacing, tall-part clearance, antenna-keepout intrusion count; 3-D render/photo with debug probe or mating plug. Fail if header is not edge-accessible, plug envelope collides, pin 1 is hidden, any rail/UART/EN/BOOT lacks an accessible labelled TP, or TPs violate the chosen fixture spacing/edge rules.

---

## 5. Numbers status summary (do not present heuristics as standards)

| Number / rule | Status | Source / comment |
|---|---|---|
| Grouping of controls operated together; sequential order | **[STANDARD principle]** | MIL-STD-1472G §5.1.1.3.1–2 |
| Pushbutton diameter ≥ 10 mm (finger), displacement 2–6 mm, force 2.8–11 N | **[STANDARD]** (military/space panels) | MIL-STD-1472G Fig. 14; typical 3×4 mm SMD tactiles are below this, so do not claim compliance |
| Edge-to-edge gap ≥ 6 mm min, 13 mm preferred (different fingers simultaneous / single finger sequential) | **[STANDARD]** | MIL-STD-1472G Fig. 14; NASA-STD-3001 Table 10.4-4; DEF STAN 00-25 Fig. 28; FAA HFDS §6.1.5.8 |
| Edge-to-edge gap ≥ 13 mm min (single finger single press) | **[STANDARD]** | Same sources |
| Pair centre distance ≤ 30 mm | **[HEURISTIC]** | No standard maximum; consistent with 10–16 mm reference pairs and thumb reach ~57 mm |
| Button centre to edge ≤ 5 mm | **[HEURISTIC]** | DevKitC V4 3.86 mm; S3-DevKitC-1 13.94 mm; no standard number |
| One-handed BOOT+EN operation | **[TEST REQUIRED]**, principle in ANSI/HFES 100-2007 §6.2.1.8 and MIL Table III note | Do physical chord test |
| 10 mm-radius finger-access circle | **[INFERENCE / HEURISTIC]** | Half of P95 male distal index breadth (20 mm, ISO/TR 7250-2); MIL §5.1.1.3.8 control interference; verify with mated-header photo |
| Test pad ≥ 1.0 mm, ≥ 2.5/2.54 mm pitch, ≥ 3.2/3.8 mm from edge, tall-part clearances | **[VENDOR / DFT HEURISTIC]**, fixture-dependent | Altium ICT guidance; XJTAG; IPC-2221 gives no distances |
| Every rail + EN/BOOT/UART0 test point | **[VENDOR / DFT BEST PRACTICE]** | Altium power-probe counts; Atmosic rail/boot/UART0 list; NXP key-signal TPs; not an IPC mandate |
| Debug header at board edge, even pins toward edge, ≤ 75 mm from MCU, shrouded, no tall parts near | **[VENDOR]** | Arm/Lauterbach p. 44/18; IAR; iSYSTEM; Corelis |
| Antenna keepout excludes UART/test points/header pins | **[VENDOR]** | Espressif ESP32 PCB layout guidance |

## 6. Limitations and open items

- No laboratory user testing was performed. The reference-board measurements are from vector PDFs (conservative ±0.1 mm); component body rectangles, not 3D enclosures.
- MIL-STD-1472G / NASA-STD-3001 / DEF STAN 00-25 are crewed-panel/military/space standards, not consumer electronics standards; their buttons are larger (≥ 10–19 mm) and panel spacing is more generous than a 28×48 mm dev board. Use their spacing numbers as ergonomic evidence, not a certification claim.
- The 30 mm pair-distance and 5 mm edge-distance thresholds have **no direct standard or vendor-document source**. This note recommends keeping 30 mm as a heuristic upper proxy and adding the standards-backed 6/13 mm minimum gap; the 5 mm edge rule should be a target with a documented waiver (≤ 15 mm + connector-occupied edge) rather than a hard fail.
- Thumb-reach research ([Otten 2013](https://pubmed.ncbi.nlm.nih.gov/23516793/); [IOP 2018](https://iopscience.iop.org/article/10.1088/1742-6596/953/1/012140/pdf)) is phone/touchscreen-scale; transfer to a tiny bare PCB is [INFERENCE].
- Some search hits were low-quality/SEO or AI-looking pages with unsupported percentage claims (e.g. electricalflux.com); they were **not** used as evidence. DFM blogs also quote different edge clearances (e.g. ≥ 7 mm for conveyor clamping), so edge rules for buttons and test points must name their intended process/fixture rather than copying a number.
- Exact ESP32-S3-DevKitC-1/S3 hardware guideline PDF failed to download; conclusions rely on verified HTML pages and the official layout PDF.

## 7. Key references

1. MIL-STD-1472G, Human Engineering Design Criteria — [mreed.umtri.umich.edu PDF](https://mreed.umtri.umich.edu/Anthro/MIL-STD-1472G.pdf) (§5.1.1.3.1–8, §5.1.4.2.1(a), Fig. 14 pp. 61/65).
2. NASA-STD-3001 Vol. 2 Rev. F, §10.4.4.3 & Table 10.4-4 — [nasa.gov PDF](https://www.nasa.gov/wp-content/uploads/2025/05/nasa-std-3001-vol-2.pdf?emrc=6b2a08cf5a8ee).
3. DEF STAN 00-25 Part 10, §25.2/25.3, Fig. 28 — [ergodoc PDF](<http://ergodoc.com/docs/DEF%20STAN%2000-25%20Human%20Factors%20for%20Designers%20of%20Equipment%20Pt.%2010%20Controls%20(1992).pdf>).
4. FAA Human Factors Design Standard Ch. 6 §6.1.5.8 — [FAA HFDS Ch. 6 PDF](https://hf.tc.faa.gov/hfds/download-hfds/hfds_pdfs/Ch6_Controls_and_visual_indicators.pdf); FAA HFDS App. B anthropometry — [PDF](https://hf.tc.faa.gov/hfds/download-hfds/hfds_pdfs/App_B_Tech_Ops_Anthropometrics.pdf); FAA/ROSA flight-deck HF guidance — [PDF](https://rosap.ntl.bts.gov/view/dot/87936/dot_87936_DS1.pdf).
5. ANSI/HFES 100-2007 §6.2.1.8–9 — [PDF](https://www.xybix.com/hubfs/ANSI_HFES_100-200727E2.pdf); HFES 100-2026 draft — [PDF](https://www.hfes.org/Portals/0/Uploads/BSR%20HFES%20100-2026%20Draft%20%28003%29.pdf).
6. ISO/TR 7250-2:2024 — [sample PDF](https://cdn.standards.iteh.ai/samples/84822/93588dd31d6a4a59bf35a8d7b005af5d/ISO-TR-7250-2-2024.pdf); ETSI EG 202 116 — [PDF](https://www.etsi.org/deliver/etsi_eg/202100_202199/202116/01.02.01_60/eg_202116v010201p.pdf).
7. Otten et al. 2013 — [PubMed](https://pubmed.ncbi.nlm.nih.gov/23516793/); IOP Conf. Ser. 953 012140 (2018) — [PDF](https://iopscience.iop.org/article/10.1088/1742-6596/953/1/012140/pdf).
8. Espressif ESP32-DevKitC V4 PCB layout — [PDF](https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_pcb_layout.pdf); user guide — [docs.espressif.com](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html).
9. Espressif ESP32-S3-DevKitC-1 V1.1 PCB layout — [PDF](https://dl.espressif.com/dl/schematics/PCB_ESP32-S3-DevKitC-1_V1.1_20220429.pdf); user guide — [GitHub rst](https://github.com/espressif/esp-dev-kits/blob/d929829/docs/en/esp32-s3-devkitc-1/user_guide_v1.1.rst); [ESP32-S3 hardware guidelines](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/schematic-checklist.html); [esptool boot mode](https://docs.espressif.com/projects/esptool/en/latest/esp32s3/advanced-topics/boot-mode-selection.html).
10. Raspberry Pi Pico Datasheet — [PDF](https://pip.raspberrypi.com/documents/RP-008307-DS-pico-datasheet.pdf); STM32 Nucleo-64 UM1724 — [PDF](https://www.st.com/resource/en/user_manual/um1724-stm32-nucleo64-boards-mb1136-stmicroelectronics.pdf).
11. Arm Debug and Trace Interface Specification (Lauterbach) p. 44/18 — [PDF](https://repo.lauterbach.com/pdfnew/app_arm_target_interface.pdf); IAR — [HTML](https://docs.iar.com/probes/en/i-jet-trace/technical-specifications/general-pcb-layout-guidelines.html); iSYSTEM — [HTML](https://www.isystem.com/downloads/winIDEA/help/pcb-design-guidelines.html); Corelis — [HTML](https://www.corelis.com/education/design-testability-tips-guidelines/boundary-scan-chain).
12. IPC-2221 §3.5.6.5/§10.2.3 — [PDF](https://tortai-tech.com/wp-content/uploads/2023/09/IPC-2221-Generic-Standard-on-Printed-Board-Design.pdf); Altium ICT guidance — [HTML](https://resources.altium.com/p/circuit-board-design-circuit-testability); XJTAG — [HTML](https://insights.xjtag.com/p/dft-and-commissioning-guidelines-for-jtag-test-fixtures); NXP i.MX 8M Mini HDG — [PDF](https://community.nxp.com/pwmxy87654/attachments/pwmxy87654/imx-processors/218788/1/IMX8MMHDG-NEW.pdf); Atmosic checklist — [download](https://atmosic.com/download/8501?tmstv=1782562107); Cadence pin-header placement — [HTML](https://resources.pcb.cadence.com/blog/how-to-place-pcb-pin-headers-without-impacting-final-form-factor); MIT IAP 2024 layout assignment — [HTML](https://pcb.mit.edu/archive/IAP2024/assignments/assignment_04).
