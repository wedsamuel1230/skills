# USB 2.0 full-speed / low-speed differential pairs on 2-layer 1.6 mm boards

Research note for PCB workflow v3 (2026-12-27). Scope: evidence review for feedback gate T4 (USB differential pair), its interaction with T5 (stitching vias / pour) and T8 (geometry lint), and the numeric thresholds in `feedback-2026-12-27.md` / `docs/pcb-numbers.json`. No workflow docs edited here.

**Bottom line:** The feedback thresholds are directionally correct, with two adjustments: (a) `skew ≤ 0.25 mm` is a project target, not a USB standard limit — the tightest widely cited vendor board limit is 1.27 mm (50 mil), so keep 0.25 mm as default target and fail hard above 1.27 mm; (b) `≤ 2 vias` is a project budget — Renesas prefers **0 vias** on USB full-speed traces and TI allows up to 4 per trace, so make "0 vias on 2-layer, symmetric counts, GND return via at any transition" the actual gate condition. "No 90 Ω claim without controlled stackup" is strongly confirmed: JLCPCB only offers controlled impedance on **4+ layers**, and a 90 Ω pair on 2-layer 1.6 mm FR4 is ~0.8–1.2 mm wide (or needs a stitched coplanar pour), which cannot be held through USB-C/ESD breakouts. "No stitching via under pair" follows from reference-plane void rules (no primary source names this exact geometry), and should be widened to "no via or bottom-layer trace inside the pair corridor".

---

## 1. What the USB 2.0 specification actually requires

Sources: USB-IF USB 2.0 specification package, [usb.org document library](https://www.usb.org/document-library/usb-20-specification) / [usb_20_20250603.zip](https://www.usb.org/sites/default/files/usb_20_20250603.zip); exact board-trace paragraph quoted in TI TPS65950 Layout Guide, [SWCU055](https://ti.com/lit/pdf/swcu055).

| Item | Requirement | Source |
|---|---|---|
| Cable impedance, full-speed | 90 Ω ±15 % differential (Zcm 30 Ω ±30 %), max one-way delay 26 ns | USB 2.0 §7.1.1.1 |
| Cable impedance, high-speed | 90 Ω ±15 % differential | USB 2.0 §7.1.1.3 |
| Board traces | "The D+ and D– circuit board traces which run between a transceiver and its associated connector should also have a nominal differential impedance of 90 Ω, and together they may add an additional 4 ns of delay between the transceivers." | USB 2.0 (quoted in [TI SWCU055](https://ti.com/lit/pdf/swcu055); Microchip cites §7.1.1.3 in [AN13.10](https://ww1.microchip.com/downloads/en/Appnotes/AN13.10-Application-Note-DS00002972A.pdf)) |
| Board traces, low/full-speed capacitance clause | "The transmission line between the receptacle and Rs must be 90 Ω ±15 %." | USB 2.0 (quoted in [TI SWCU055](https://ti.com/lit/pdf/swcu055)) |
| Full-speed driver edges | Rise/fall 4–20 ns (10–90 %), 12 Mb/s | USB 2.0 Table 7-9 via [AN0046](https://www.silabs.com/documents/public/application-notes/an0046-efm32-usb-hardware-design-guidelines.pdf); [Cadence](https://resources.academic.cadence.com/pcb-layout/2025-usb-design-guidelines) |
| Cable skew | Cable skew (D+ vs D−) < 100 ps; **the spec sets no board-level intra-pair skew limit** | USB 2.0 §7.1.3; [pcbplanner summary](https://pcbplanner.com/interface-rules/usb-2) |
| Board delay budget | Host/hub side 3 ns (≤ 300 mm), peripheral side 1 ns (≤ 100 mm) | [Renesas RA Family](https://www.renesas.com/en/document/apn/ra-family-guidelines-usb-20-board-design), [Renesas RZ/A1](https://renesas.com/en/document/apn/rza1-guidelines-high-speed-usb20-board-design-0) Table 2.1 |

So: 90 Ω ±15 % is a spec target for the board pair (with 4 ns total board delay), while board-level skew limits and via budgets are vendor layout rules, not spec numbers. State this distinction in Gate A so no evidence claims a vendor number is "USB spec".

---

## 2. Vendor guidance (primary sources)

### 2.1 Impedance and edge-rate context

- **TI SLLA414A** (2026): USB 2.0 "Trace Impedance 90 Ω ±15 % differential, 45 Ω ±15 % single ended"; route outer layer adjacent to GND, solid GND reference, no plane splits/voids, ESD/EMI protection as close as possible to connector, high-speed diff pairs ≥ 90 mils from reference-plane edge. [ti.com/lit/an/slla414a/slla414a.pdf](https://www.ti.com/lit/an/slla414a/slla414a.pdf)
- **TI SPRAAR7A** ("USB 2.0 Board Design and Layout Guidelines"): in layout DP/DM should each be 45 Ω ±10 %; "DP/DM traces should always be matched lengths and must be no more than 4 inches in length"; route DP/DM "within two mils in length of each other (start the measurement at the chip package boundary)"; minimum vias/corners, continuous planes, no anti-etch crossings; external ESD components on DP/DM "may affect signal quality and are not recommended". [PDF](https://e2echina.ti.com/cfs-file/__key/telligent-evolution-components-attachments/13-106-00-00-00-00-33-10/USB-2.0-Board-Design-and-Layout-Guidelines.pdf)
- **Espressif** (ESP32-S3/C3/C5/H2/P4/S31): "Maintain a differential pair impedance of 90 Ω with a tolerance of ±10 %"; parallel equal lengths; "minimize via transitions as much as possible … If vias are necessary, add a pair of ground return vias at each transition point"; "Ensure there is a continuous reference layer (a ground layer is recommended) beneath the USB traces"; "Surround the USB traces with ground copper." [ESP32-S3 PCB layout](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/pcb-layout-design.html), [ESP32-C3](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32c3/pcb-layout-design.html)
- **Renesas RA Family / Full-Speed USB 2.0 / RZ/A1**: required differential impedance 90 Ω ±15 %; "High-Speed: Impedance control is **required**… Full-Speed, Low-Speed: Impedance control is **recommended**" ([RA](https://www.renesas.com/en/document/apn/ra-family-guidelines-usb-20-board-design)). The full-speed guide repeats 90 Ω ±15 % and the rules below ([Full-Speed guide](https://www.renesas.com/en/document/apn/full-speed-usb-guidelines-full-speed-usb20-board-design-rev100?r=469296)).
- **Microchip USB3300 PHY** (HS): 90 Ω nominal, 14 mil wide / 7 mil gap on 13 mil dielectric; continuous ground directly beneath, extending ≥ 5× spacing width each side; symmetry. [AN13.10](https://ww1.microchip.com/downloads/en/Appnotes/AN13.10-Application-Note-DS00002972A.pdf)
- **Intel High Speed USB Platform Design Guidelines rev 1.0** (2001, 4-layer stackup): route D+/D− as 90 Ω differential pair; "7.5-mil traces with 7.5-mil spacing results in approximately 90 ohms" for that stackup; use an impedance calculator for the actual stackup; total trace ≤ 18 inches (motherboard/back panel), length mismatch ≤ 150 mils; minimum vias and corners; 45° bends; 20-mil spacing to other signals, 50 mils to clocks; solid planes, no anti-etch crossing, ≥ 25 mils from anti-etch, ≥ 20×h from plane edge. [mirror PDF](https://wiki.rusefi.com/PDFs/Hs_usb_pdg_r1_0_zjnjtx.pdf)
- **Silicon Labs AN0046** (EFM32 full/low-speed): 90 Ω nominal pair; skew < 1/10 fastest edge = 400 ps (~60 mm) for full-speed; after 100 ps cable budget, "maximum of 300 ps (45 mm) of skew to be distributed amongst the host and device"; route D+/D− on top layer (outer-layer routing avoids vias that "cause discontinuities in the return current path"); solid reference plane, no routing over gaps, "more than 3×H away from the edge of the reference plane"; "if PCB traces are shorter than 170 mm, it can be argued that the characteristic impedance of a track is not important. However, good design practice is to route USB signals as an impedance matched differential pair." [PDF](https://silabs.com/documents/public/application-notes/an0046-efm32-usb-hardware-design-guidelines.pdf)

### 2.2 Skew / length matching

| Source | Board intra-pair limit | Context |
|---|---|---|
| USB 2.0 spec | none for board (cable only < 100 ps) | [pcbplanner summary](https://pcbplanner.com/interface-rules/usb-2) |
| TI SPRAAR7A | "within two mils" (0.05 mm) | USB 2.0 PHY layout guide |
| TI TUSB8040A1 / SLLA341A | "USB 2.0 differential pairs should not exceed 50 mils" (1.27 mm) | [SLLA341A](https://www.ti.com/lit/an/slla341a/slla341a.pdf) |
| TI SPRACJ7 (Jacinto 7) | USB 2.0 diff skew 5 ps (~0.8 mm), 0 stubs, 4 vias per trace | [SPRACP4A](https://www.ti.com/lit/an/spracp4a/spracp4a.pdf) |
| TI SPRABJ8D | "length-matched to within 0.150 in (3.81 mm)" | [TI guide](https://www.ti.com/document-viewer/lit/html/SPRABJ8D/GUID-5D814333-ED36-467E-9554-F4C8A744C10F) |
| Intel HS USB PDG | ≤ 150 mils (3.81 mm) | [PDF](https://wiki.rusefi.com/PDFs/Hs_usb_pdg_r1_0_zjnjtx.pdf) |
| Renesas RA / FS / RZ/A1 | D+/D− length difference ≤ 2.5 mm | [RA](https://www.renesas.com/en/document/apn/ra-family-guidelines-usb-20-board-design) |
| Silicon Labs AN0046 | < 400 ps (~60 mm) full-speed; 45 mm board share | [PDF](https://silabs.com/documents/public/application-notes/an0046-efm32-usb-hardware-design-guidelines.pdf) |
| TI SPRAAR7A | ≤ 4 inches (101.6 mm) total trace length | [PDF](https://e2echina.ti.com/cfs-file/__key/telligent-evolution-components-attachments/13-106-00-00-00-00-33-10/USB-2.0-Board-Design-and-Layout-Guidelines.pdf) |
| Renesas FS / RA / RZ/A1 | Host ≤ 300 mm; peripheral ≤ 100 mm; same layer without vias | [Full-Speed guide](https://www.renesas.com/en/document/apn/full-speed-usb-guidelines-full-speed-usb20-board-design-rev100?r=469296) |

### 2.3 Vias and layer transitions

- **Renesas**: "USB transmission lines should be allocated on the same layer without passing through a hole. In addition, wiring should not be divaricated" (no branches/stubs). [Full-Speed guide](https://www.renesas.com/en/document/apn/full-speed-usb-guidelines-full-speed-usb20-board-design-rev100?r=469296), [RA](https://www.renesas.com/en/document/apn/ra-family-guidelines-usb-20-board-design)
- **TI SLLA414A**: "verify that the via count on each member of the differential pair is equal, and that the vias are as equally spaced as possible." [PDF](https://www.ti.com/lit/an/slla414a/slla414a.pdf)
- **TI TUSB2514B / TUSB8040A1**: "same via type and placement are used for both signals in a pair", as close to the device as possible; minimize vias; TUSB8040A1: vias "must match in number on each differential pair and be collocated whenever possible". [TUSB2514B](https://www.ti.com/document-viewer/lit/html/SLVSL35/GUID-8A24FBDA-1545-45AE-8961-7DC1E1FD5C42), [SLLA341A](https://www.ti.com/lit/an/slla341a/slla341a.pdf)
- **Espressif**: minimize via transitions; "If vias are necessary, add a pair of ground return vias at each transition point." [ESP32-S3 PCB layout](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/pcb-layout-design.html)
- **NXP AN12864**: at layer changes, ground stitching vias close to signal vias; "minimum of 1 to 3 stitching vias per pair of signals". [PDF](https://www.nxp.com/docs/en/application-note/AN12864.pdf)
- **NVIDIA Jetson Thor design guide**: GND vias placed symmetrically to data-pair vias; "at least one GND via associated with one signal via of a differential pair", less than 1× diff-pair via pitch; max 4 layer transitions. [PDF](https://developer.nvidia.com/downloads/jetson/thor/docs/jetson-thor-series-modules-designguide-dg12084001.pdf)
- **Broadcom BCM56980 HDG**: minimize vias; "vias must always match in number on each differential pair and be collocated whenever possible". [PDF](https://docs.broadcom.com/doc/56980-DG)
- **TI SPRACP4A** permits up to 4 vias on each USB 2.0 trace; **Intel** says minimum vias/corners.

### 2.4 Continuous reference plane / keepouts

- **Renesas full-speed**: "The lower layer of the USB transmission lines must be a ground plane. The ground plane must be at least 2 mm wider than the USB transmission lines." Same-layer ground guard ring 1 mm from the pair; "USB transmission lines and other lines must not cross"; keep away from oscillators, power supply, other I/O connectors. [Full-Speed guide](https://www.renesas.com/en/document/apn/full-speed-usb-guidelines-full-speed-usb20-board-design-rev100?r=469296)
- **Espressif**: continuous reference layer beneath, ground copper surrounding the pair. [ESP32-S3 PCB layout](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/pcb-layout-design.html)
- **TI SLLA414A**: solid GND reference from origination to termination; avoid plane splits, voids, or different reference planes; pair ≥ 90 mils from reference-plane edge. [PDF](https://www.ti.com/lit/an/slla414a/slla414a.pdf)
- **Broadcom BCM56980**: "Solid GND reference plane is required… Splits or voids in the GND plane area under/above the signal trace are not allowed. The edge of a split/void in the reference plane must be at least 3× signal trace width from the signal trace." [PDF](https://docs.broadcom.com/doc/56980-DG)
- **Intel HS PDG**: continuous planes; avoid crossing anti-etch; ≥ 25 mils from anti-etch; keep ≥ 20×h from reference-plane edge; ≥ 20-mil spacing to other signals. [PDF](https://wiki.rusefi.com/PDFs/Hs_usb_pdg_r1_0_zjnjtx.pdf)
- **TI TUSB2514B**: route on same layer adjacent to solid ground plane; do not route over any plane split; pair separation ≥ 5× trace width. [datasheet](https://www.ti.com/document-viewer/lit/html/SLVSL35/GUID-8A24FBDA-1545-45AE-8961-7DC1E1FD5C42)
- **TI SPRACJ7**: 3× differential spacing to any other trace; 0 stubs.

### 2.5 ESD placement and series components

- **TI TUSB121x / SWCA124**: "USB design requires symmetrical termination and symmetrical component placement along the DP and DM paths"; "All discrete components should be placed as close as possible to the USB receptacle"; "Place the low-capacitance ESD protections as close as possible to the USB receptacle, with no other external devices in between"; common-mode choke only if necessary and after the ESD devices. [SWCA124](https://www.ti.com/lit/an/swca124/swca124.pdf), [TUSB1210](https://www.ti.com/lit/ds/symlink/tusb1210.pdf)
- **TI TIDA-00845**: "ESD connection points must be placed in-line with the high-speed signal traces to reduce reflections caused by routing discontinuities"; minimize vias/90° corners; solid GND, no cuts/splits. [PDF](https://www.ti.com/lit/ug/tidubg7a/tidubg7a.pdf)
- **TI SPRABJ8D**: "Avoid stubs when adding components to D+ and D– signals. Devices such as ESD suppressors must be located directly on the signal traces"; maintain symmetry; avoid vias if possible. [guide](https://www.ti.com/document-viewer/lit/html/SPRABJ8D/GUID-5D814333-ED36-467E-9554-F4C8A744C10F)
- **Silicon Labs AN0046**: ESD protection near the USB receptacle/where cable connects; keeps ESD voltages from propagating into board. [PDF](https://silabs.com/documents/public/application-notes/an0046-efm32-usb-hardware-design-guidelines.pdf)
- **Microchip AN26.2**: place ESD devices near the USB connectors. [PDF](https://ww1.microchip.com/downloads/aemDocuments/documents/UNG/ApplicationNotes/ApplicationNotes/AN26.2-Application-Note-DS00001876.pdf)
- **Renesas**: ESD/EMI workaround components (coils, diodes) near the USB lines, wiring as short as possible. [RA](https://www.renesas.com/en/document/apn/ra-family-guidelines-usb-20-board-design)
- **Espressif**: "reserve series resistors (initial value can be 22/33 Ω) and capacitors to ground on the traces (initially can be unpopulated), and place them close to the chip." Applies to ESP32-S3 GPIO19/20 and to ESP32-S31's USB Serial/JTAG pins GPIO33/34. [ESP32-S3 schematic checklist](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/schematic-checklist.html), [ESP32-S31 checklist source](https://github.com/espressif/esp-hardware-design-guidelines/blob/master/docs/en/schematic-checklist.rst)
- *Caveat:* TI SPRAAR7A recommends against external ESD components on DP/DM because they can degrade signal quality (HS PHY context). For a full-speed minimal board, use a low-capacitance ESD array at the connector (project S4/T2 requirement) and follow the silicon vendor's guidance; verify the part's capacitance/layout. [INFERENCE: keep ESD, reject high-capacitance parts]

### 2.6 ESP32-S31-specific trap (important for this repo)

The ESP32-S31 exposes **two** USB functions ([Espressif schematic checklist](https://github.com/espressif/esp-hardware-design-guidelines/blob/master/docs/en/schematic-checklist.rst)):

- USB 2.0 **High-Speed** OTG with dedicated pins 44 `USB_DP` / 45 `USB_DM` — 480 Mb/s capable.
- USB Serial/JTAG controller on GPIO33/34 (D−/D+) — full-speed only.

A 2-layer 1.6 mm uncontrolled pair is only acceptable for the full-speed (12 Mb/s) path. Gate A must record which USB interface/pins the schematic wires and the maximum speed required. If the board routes USB_DP/USB_DM (pins 44/45) and claims/uses high-speed, Gate A must fail the 2-layer waiver and require a 4+ layer controlled-impedance stackup (see §3). [INFERENCE from pin/function split + 2-layer geometry evidence]

---

## 3. 2-layer 1.6 mm board reality

### 3.1 Fabricator capability: no controlled impedance on 2-layer

- JLCPCB capabilities: "Controlled Impedance: 4/6/8/10/12/14/16/18/20/.../32 layers"; "Impedance Tolerance ±10 %". 2-layer is not in the supported list. [JLCPCB PCB capabilities](https://jlcpcb.com/capabilities/pcb-capabilities), [JLCPCB impedance page](https://jlcpcb.com/impedance)
- Therefore, for a 2-layer 1.6 mm JLCPCB order there is **no controlled stackup, no controlled W/S geometry, and no impedance test**; the board cannot claim 90 Ω compliance. Record `impedance_controlled = false`.

### 3.2 Geometry required to hit 90 Ω on 2-layer 1.6 mm

| Construction / assumption | 90 Ω diff pair geometry | Source |
|---|---|---|
| Standard 2-layer, 50 Ω single-ended reference | trace ≈ 110 mil (**2.8 mm**) wide at Dk 4.8 | [Altium](https://resources.altium.com/p/routing-requirements-usb-20-2-layer-pcb); [JLCPCB blog](https://jlcpcb.com/blog/pcb-characteristic-impedance) ("a 50 Ω microstrip is close to 2.8 mm (110 mil) wide") |
| 2-layer 1.6 mm, H ≈ 1.4 mm, plain microstrip | **0.81 mm** trace, **0.2 mm** gap | [Impedora](https://impedora.com/guides/usb-2-layer-pcb-90-ohm/) |
| 2-layer 1.6 mm (1.48 mm FR4), 35 µm copper, 0.15 mm gap | **1.12 mm** trace | [IBEX](https://ibex.tech/resources/geek-area/electronics/pcb-design/general-pcb-design/pcb-track-impedance) |
| 2-layer 1.6 mm illustrative (H = 1.53 mm, εr 4.2, 0.15 mm gap) | **1.17 mm** trace | [pcbimpedance](https://pcbimpedance.com/en/guides/pcb-stackups) |
| Altium 2-layer example (thickness not stated) | 16 mil trace / 5 mil gap; coplanar: 9.5 mil trace / 5 mil gap / 5 mil to ground | [Altium](https://resources.altium.com/p/routing-requirements-usb-20-2-layer-pcb) |
| 2-layer 1.6 mm + stitched ground pour 0.15 mm each side | **0.35 mm** trace / 0.15 mm gap | [Impedora](https://impedora.com/guides/usb-2-layer-pcb-90-ohm/) |

[INFERENCE] On a 1.6 mm 2-layer board a plain 90 Ω pair is ~0.8–1.2 mm wide per trace with a 0.15–0.2 mm gap (orders of magnitude wider than 0.5 mm-pitch USB-C connector pads and ESD array footprints). Adding a stitched coplanar ground pour reduces width to ~0.35 mm, but requires continuous copper pour tightly gap-controlled along the pair and stitched regularly to the bottom plane — a geometry that still has no fab stackup control and is fragile at pads, connector, and ESD breakouts. Altium's 16-mil example shows how strongly this depends on an unstated dielectric height; a number computed for one stackup is not transferable. Conclusion: on 2-layer 1.6 mm, mark impedance **uncontrolled**; never publish a 90 Ω claim or a "90 Ω width/gap" from a calculator as if it were achieved.

### 3.3 Why full-speed (12 Mb/s) still works uncontrolled

- Renesas: impedance control is **required** for high-speed but only **recommended** for full-/low-speed ([RA](https://www.renesas.com/en/document/apn/ra-family-guidelines-usb-20-board-design)).
- Full-speed edges are 4–20 ns (10–90 %); at 4 ns edge and ~6 ps/mm propagation, the electrical length is ~0.6 m, and Silicon Labs states traces shorter than 170 mm make characteristic impedance arguably unimportant, while still recommending a matched pair ([AN0046](https://silabs.com/documents/public/application-notes/an0046-efm32-usb-hardware-design-guidelines.pdf)).
- Renesas full-speed rules (same layer, no vias, solid GND plane ≥2 mm wider, ≤ 100 mm peripheral / ≤ 300 mm host, ≤ 2.5 mm length delta) are sufficient without controlled impedance ([Full-Speed guide](https://www.renesas.com/en/document/apn/full-speed-usb-guidelines-full-speed-usb20-board-design-rev100?r=469296)).
- The repo's existing waiver in `docs/pcb-numbers.json` — "Impedance not controlled; acceptable for ≤12 Mbps full-speed if short (<25 mm), parallel, continuous ground reference, skew ≤1.27 mm" — is consistent with these sources. Make the waiver explicitly conditional on the full-speed interface selection (§2.6).

---

## 4. Assessment of the four feedback thresholds

### 4.1 Intra-pair skew ≤ 0.25 mm — **Keep as project target, not as a spec claim; waiver cap 1.27 mm**

- The USB 2.0 spec sets only a cable skew limit (< 100 ps) and a 4 ns total board delay budget; it sets no board intra-pair skew limit ([pcbplanner](https://pcbplanner.com/interface-rules/usb-2), USB 2.0 §7.1.3).
- Vendor board limits range from TI SPRAAR7A's extreme 2 mils (0.05 mm) to TI TUSB8040A1 / SPRACJ7 50 mils (1.27 mm), Intel/SPRABJ8D 150 mils (3.81 mm), Renesas 2.5 mm, and Silicon Labs 400 ps / ~60 mm for full-speed (45 mm board share). See table in §2.2.
- 0.25 mm ≈ 0.25 mm × 6 ps/mm ≈ 1.5 ps, i.e. ~0.04 % of a 4 ns full-speed edge. It is achievable on a point-to-point 2-layer pair, stricter than the most common vendor rule (1.27 mm), and looser than TI's most aggressive 2-mil statement — a sensible project target.
- Recommendation: Gate A rule = **target ≤ 0.25 mm; fail > 1.27 mm** (matches the existing `usb_skew_full_speed_waiver_mm: 1.27` and TI's USB 2.0 50-mil table); record 0.25–1.27 mm as pass-with-note. Measure D+ and D− from the same component-pad boundary (connector pin to MCU pin, optional series R pads included symmetrically), not center-to-center package pins (TI SPRAAR7A). Do not label 0.25 mm as "USB spec".

### 4.2 ≤ 2 vias default — **Keep as project budget; tighten to 0 preferred / symmetric counts / return vias**

- No primary source states "≤ 2 vias" for full-speed USB. What sources say: Renesas — same layer with **no vias** (`without passing through a hole`), TI/Intel/Espressif — minimize vias, TI SPRACJ7 allows up to **4 vias** per USB 2.0 trace, TI TUSB8040A1 / Broadcom — **equal count, same via type/placement, collocated**, TI SLLA414A — equally spaced, Espressif — ground return via pair at each transition, NXP — 1–3 stitching vias per pair at layer changes, NVIDIA — ≥1 GND via per signal via.
- Recommendation: default on 2-layer = **0 layer transitions** (pair stays on top layer over bottom GND; Renesas/Silicon Labs). If a transition is unavoidable: via count on D+ = via count on D−, same via type/placement, each transition has ground return via(s) beside the signal vias (not under the pair), max 2 per trace without justification, max 4 with written justification (TI SPRACJ7). Fail if D+/D− via counts differ or vias are asymmetric. This is stricter than TI's 4-via allowance and matches the repo's existing `usb_pair_vias_per_trace_max_with_justification: 4`.

### 4.3 No 90 Ω claim without controlled stackup — **Confirmed; add explicit status token and HS fail**

- JLCPCB controlled impedance only on 4+ layers, ±10 % tolerance ([capabilities](https://jlcpcb.com/capabilities/pcb-capabilities)); 2-layer 1.6 mm 90 Ω geometry is 0.8–1.2 mm wide (§3.2) and cannot be held through connector/ESD pads; no 2-layer stackup control. Renesas: impedance control only *recommended* for FS/LS; Silicon Labs: < 170 mm makes impedance arguably unimportant.
- Recommendation: Gate A must record a stackup/speed/waiver block. For 2-layer 1.6 mm: `impedance_controlled: false`, `usb_speed: full-speed (12 Mbps)`, pair length, waiver reference. Forbid "90 Ω" as an achieved value anywhere in the rule table or evidence (only "target 90 Ω, uncontrolled" is allowed). For 4+ layers with controlled impedance: record JLC stackup name, W/S from the JLC calculator, and tolerance. If the design claims USB High-Speed (480 Mbps), fail Gate A for 2-layer and require 4+ layer controlled stackup (§2.6).

### 4.4 No stitching via under pair — **Confirmed [INFERENCE from void/plane rules]; widen to a pair corridor rule**

- No primary source says "no stitching via directly under the pair" verbatim, but the rule follows from the reference-plane requirements: solid GND reference, no splits/voids under the trace (TI SLLA414A, TUSB2514B, Espressif, NXP, Broadcom); Broadcom: void edge must be ≥ 3× signal trace width from the trace; Intel: keep traces ≥ 25 mils from anti-etch and ≥ 20×h from plane edge; Renesas full-speed: ground plane must be at least 2 mm wider than the USB traces and no crossing lines. A through-hole stitching via has a clearance (anti-pad) in the bottom GND pour and therefore removes reference copper at its location; placing it under the pair creates a local void and return-current discontinuity directly beneath the pair. [INFERENCE]
- Recommendation: gate = **0 vias (stitching or signal) whose pad/clearance lies inside the pair corridor**, where corridor = D+ and D− trace outer edges expanded by 3× trace width each side (Broadcom void rule; ≥ 1.0 mm at 0.3 mm trace) — and bottom GND pour continuous under the pair extending ≥ 2 mm beyond the pair (Renesas). Also zero bottom-layer traces crossing/under the pair (reference break). Stitching vias outside the corridor are allowed and encouraged (T5 5–10 mm grid). Exceptions: GND return vias placed adjacent to (not under) an intentional symmetric layer-transition via pair, per Espressif/NXP/NVIDIA — but on 2-layer there should be no layer transitions at all.

---

## 5. Recommended gate wording for the workflow

### Gate A — add to numeric rule table (before any layout)

1. **USB interface & speed**: record pins and function (ESP32-S31: GPIO33/34 USB Serial/JTAG = full-speed only; pins 44/45 USB_DP/USB_DM = HS OTG). Record `usb_max_speed`; 2-layer waiver only if full-speed (12 Mbps).
2. **Stackup / impedance status**: 2-layer 1.6 mm → `impedance_controlled: false`, waiver `full-speed, uncontrolled`, pair length limit. 4+ layer controlled → JLC stackup name, W/S, tolerance (JLC ±10 %, USB target 90 Ω ±15 %).
3. **Rules**: pair on top layer (same layer, no layer transitions on 2-layer); length delta target ≤ 0.25 mm (fail > 1.27 mm); via budget 0 preferred, ≤ 2 per trace with symmetry + adjacent GND return via, ≤ 4 with written justification; pair length ≤ 25 mm project target, hard ≤ 100 mm peripheral (Renesas); bottom GND continuous with ≥ 2 mm margin; guard pour around pair; no crossing lines; no vias/traces in pair corridor; ESD array at J1 on D+/D− in-line, no stub, low-capacitance; series R footprint (22/33 Ω, unpopulated allowed) close to module on both lines if the MCU vendor recommends (Espressif for ESP32-S3/S31); no other components between connector and ESD; spacing to other signals ≥ 3× trace width, away from clocks/oscillators.

### Gate C/D — measurable evidence

| Check | Method | Fail condition |
|---|---|---|
| D+ vs D− length delta | Net/pad-to-pad length readback (start at connector pad, end at MCU pad; include symmetric series R pads) | > 1.27 mm hard fail; 0.25–1.27 mm pass-with-note; > 0.25 mm without note = incomplete evidence |
| Pair length | Same length readback | > 100 mm (peripheral FS) or > 25 mm without note; HS claimed on 2-layer |
| Via count / symmetry | Per-net via count and coordinates (or Gerber export) | D+ count ≠ D− count; asymmetric placement/type; > 2 per trace without justification (max 4); layer transition without GND return via adjacent |
| Reference plane | Bottom GND zone extent vs pair bbox; any bottom-layer traces or vias inside corridor; Gerber + screenshot | Any crossing trace/void/via in corridor; GND margin < 2 mm; pair not over bottom GND |
| Stitching under pair | Count vias in pair corridor (T5 overlap check) | > 0 |
| ESD / series R order | Net order / coordinates: J1 pad → ESD → series R → MCU; no stub | ESD not at connector; other device between connector and ESD; T-branch/stub |
| Impedance claim | Search evidence text for "90 Ω" | Any achieved-90 Ω claim while `impedance_controlled=false` |
| HS on 2-layer | `usb_max_speed` field | HS (480 Mbps) required with 2-layer 1.6 mm |

*Method caveat (per feedback):* track/via/pour geometry query API names are not verified here; use readback or Gerber + screenshot and state the method in evidence.

---

## 6. Unresolved / items for Main

- Which ESP32-S31 USB interface the current schematic actually wires (USB Serial/JTAG GPIO33/34 vs HS OTG pins 44/45) — not in the feedback file; this determines whether the 2-layer waiver is even applicable. Gate A must force the answer.
- USB 2.0 spec text was verified via the official USB-IF package index and verbatim quotations in TI/Microchip documents; the spec's §7.1.6.1 wording should be cited as "USB 2.0 §7.1.6.1 (board trace impedance)" with the TI SWCU055 quotation if direct page citation is needed.
- Exact Renesas wording "ground plane must be at least 2 mm wider than the USB transmission lines" is ambiguous (total vs per side); the gate above uses ≥ 2 mm each side, which exceeds either reading. [INFERENCE]
- 2-layer 90 Ω numbers are from secondary calculators/articles (Impedora, IBEX, pcbimpedance, Altium, JLCPCB blog), not a fab stackup sheet, because JLCPCB publishes no 2-layer controlled stackup; treat them as evidence that uncontrolled 2-layer cannot claim 90 Ω, not as a build recipe.
