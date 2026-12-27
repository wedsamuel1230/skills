# Slice 5 — Power, Ground, Decoupling, and Via Rules (with numbers)

## Key findings

1. **IPC-2221 conductor sizing** uses $I = k\,\Delta T^{0.44} A^{0.725}$ with $k=0.048$ external and $k=0.024$ internal (A in mil²). At 1 oz copper and 10 °C rise, 1 A needs ~0.30 mm outer / 0.78 mm inner; 5 A needs ~2.77 mm / 7.19 mm. IPC-2152 (2009) is newer and less pessimistic for inner layers; use IPC-2221 as conservative default. ([pcbeditor](https://pcbeditor.com/trace-width-for-current), [nordicpcb](https://nordicpcb.com/tools/pcb-trace-width-calculator))

2. **IPC-2221B Table 6-1 clearances** (DC or AC peak) are small at low voltage: for 0–15 V, internal B1 = 0.05 mm, external uncoated B2 = 0.1 mm, external coated B4 = 0.05 mm. At 31–50 V: 0.1 / 0.6 / 0.13 mm. At 301–500 V: 0.25 / 2.5 / 0.8 mm. Above 500 V add 0.0025 mm/V internal, 0.005 mm/V uncoated. ([smpspowersupply](https://smpspowersupply.com/ipc2221pcbclearance.html), [EMA](https://www.ema-eda.com/ema-resources/blog/pcb-clearance-and-creepage-distance-table/))

3. **Via current** is set by plated barrel cross-section, not pad size. For 0.3 mm finished hole with 25 µm plating, ~0.84 A at 10 °C rise (0.73 A at 20 µm); 0.2 mm ≈ 0.61 A; 0.5 mm ≈ 1.25 A. Counts at 25 µm/10 °C: 1 A→2 vias, 3 A→4, 5 A→6. Allowing 20 °C gives ~36% more per via. ([impedora](https://impedora.com/guides/via-current-capacity/))

4. **Why multiple vias for power/GND:** a 0.4 mm via through a 1.5 mm board is ~1.1 nH; even 2 mm of trace adds ~1.2 nH, enough to move a cap's SRF from 1.92 GHz to 314 MHz. Use multiple vias in parallel and place them at the pads. ([TI SLOA069](https://www.ti.com/lit/an/sloa069/sloa069.pdf))

5. **Decoupling placement/loop inductance:** TI recommends total loop inductance from any decoupling cap to the processor **< 1.5 nH**, including ESL, via, mounting and spreading inductance; do not share vias between capacitors, use multiple via pairs, and place caps as close as possible. ([TI SPRABJ7](https://www.ti.com/lit/an/sprabj7/sprabj7.pdf)) Xilinx XAPP623 gives mounting inductance 300 pH–4 nH, via inductance 300–1500 pH on a 60 mil board, and shows a 0402 land with long traces = 4 nH vs end vias 0.8 nH vs side vias 0.6 nH vs double side vias 0.4 nH; placement radius for 0.001 µF is 1.2 in (3 cm), larger values can be farther. ([AMD XAPP623](https://docs.amd.com/api/khub/documents/rqk~alpjrAD0EGuVgnooOw/content))

6. **MLCC DC-bias derating is severe:** Samsung CL10A106KP8NNNC (0603, X5R, 10 V, 10 µF) retains only ~2.8 µF at 5 V (−72%); 0603 25 V retains ~4.7 µF, 0805 25 V ~5.0 µF, 1206 50 V ~7.3 µF. At 12 V, 0805 25 V retains only ~1.9 µF. Worst-case 0603/10 V at 5 V is ~2.2 µF after tolerance and temperature. ([componentpartner](https://componentpartner.com/blog/capacitor-dc-bias), [Samsung](https://product.samsungsem.com/mlcc/CL10A106KP8NNN.do), [HS Electronic](https://hs-electronik.com/products/capacitors/mlccs))

7. **AMS1117-3.3 LDO:** datasheet requires an output capacitor for stability; **22 µF tantalum covers all cases**, with 10 µF input in typical circuits. Original loop expects ~0.3–3 Ω ESR; pure MLCC may oscillate. Tab is VOUT, not GND; for >500 mA, 500–1000 mm² copper heatsink area is commonly recommended. ([AMS1117 datasheet](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/5011/AMS1117.pdf), [LCSC](https://www.lcsc.com/product-detail/Low-Dropout-Regulators-LDO_AMS_AMS1117-3-3_AMS1117-3-3_C6186.html))

8. **2-layer ground/pour guidance:** use one side as continuous ground; high-frequency return current flows directly under the trace. A ground plane reduces switching-loop area and EMI (example: 12 mm² → 7 mm², ~4.65 dBµV/m improvement). Avoid slots in the return path. TI AN-1149 recommends ground planes on both sides and ≥15 mil (0.381 mm) per ampere for power traces. ([TI SLYT499](https://www.ti.com/lit/an/slyt499/slyt499.pdf), [TI AN-2155](https://www.ti.com/lit/an/snva638a/snva638a.pdf), [TI AN-1149](https://www.ti.com/lit/an/snva021c/snva021c.pdf))

9. **Hot loop / return path:** identify high-di/dt loops (buck input cap–MOSFET loop, gate loops), minimize enclosed area, and route power first. EMI from these loops is broadband 50–200 MHz. ([TI SLYT682](https://www.ti.com/lit/an/slyt682/slyt682.pdf), [TI SLYP762](https://www.ti.com/lit/ml/slyp762/slyp762.pdf)) Trace inductance over a plane falls with width and height: 0.25 mm wide at 1.5 mm above plane ≈1.2 nH/cm vs 2.5 mm wide at 0.25 mm ≈0.2 nH/cm. ([TI SLYP762](https://www.ti.com/lit/ml/slyp762/slyp762.pdf))

## Numeric rules table

| Item | Rule | Source |
|---|---|---|
| Trace, 1 oz, 10 °C | 1 A: 0.30 mm outer / 0.78 mm inner; 2 A: 0.78 / 2.03 mm; 3 A: 1.37 / 3.56 mm; 5 A: 2.77 / 7.19 mm | [pcbeditor](https://pcbeditor.com/trace-width-for-current) |
| Clearance ≤15 V | Internal 0.05 mm; external uncoated 0.1 mm; coated 0.05 mm | [smpspowersupply](https://smpspowersupply.com/ipc2221pcbclearance.html) |
| Clearance 31–50 V | 0.1 / 0.6 / 0.13 mm | [smpspowersupply](https://smpspowersupply.com/ipc2221pcbclearance.html) |
| Via, 0.3 mm hole, 25 µm | 0.84 A @10 °C; 1.14 A @20 °C; ~0.34 mΩ for 4 in parallel | [impedora](https://impedora.com/guides/via-current-capacity/) |
| Via count 1/3/5 A | 2 / 4 / 6 (0.3 mm, 25 µm, 10 °C) | [impedora](https://impedora.com/guides/via-current-capacity/) |
| Decap loop target | <1.5 nH cap-to-IC total; no shared vias | [TI SPRABJ7](https://www.ti.com/lit/an/sprabj7/sprabj7.pdf) |
| Cap mounting inductance | 0.4–4 nH; 0402: 4 nH bad, 0.8 nH end vias, 0.6 nH side, 0.4 nH double | [AMD XAPP623](https://docs.amd.com/api/khub/documents/rqk~alpjrAD0EGuVgnooOw/content) |
| LDO caps | Input 10 µF; output 22 µF tantalum; place within ~2 mm of pins | [AMS1117](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/5011/AMS1117.pdf), [HLCPCB](https://hlcpcb.com/ldo-pcb-layout-guide/) |
| Power trace minimum | ≥15 mil (0.381 mm) per A | [TI AN-1149](https://www.ti.com/lit/an/snva021c/snva021c.pdf) |

## Failure modes others hit

- **Shared or distant decoupling vias** add several nH, killing high-frequency decoupling; XAPP623 says sharing vias "should not be used under any circumstances." ([XAPP623](https://docs.amd.com/api/khub/documents/rqk~alpjrAD0EGuVgnooOw/content))
- **Counting nominal MLCC value**: 10 µF 0603 10 V becomes ~2.8 µF at 5 V and ~2.2 µF worst-case, causing LDO instability or excessive ripple. ([componentpartner](https://componentpartner.com/blog/capacitor-dc-bias))
- **AMS1117 ceramic-only output** can oscillate because ESR is too low; tab tied to ground shorts VOUT. ([LCSC](https://www.lcsc.com/product-detail/Low-Dropout-Regulators-LDO_AMS_AMS1117-3-3_AMS1117-3-3_C6186.html))
- **Single via for amps** causes 10–20 °C+ rise and voltage drop; IPC-2221 inner-layer widths are conservative vs IPC-2152. ([impedora](https://impedora.com/guides/via-current-capacity/), [nordicpcb](https://nordicpcb.com/tools/pcb-trace-width-calculator))
- **Ground-plane slots/breaks** force return current around obstacles, increasing loop area and crosstalk. ([TI SLYT499](https://www.ti.com/lit/an/slyt499/slyt499.pdf))
- **Large hot loop** raises EMI/ringing; layout-induced inductance causes overshoot and ground bounce. ([TI SLYT682](https://www.ti.com/lit/an/slyt682/slyt682.pdf))

## What others do (workflow)

1. Define stackup and copper weight; set min trace/clearance rules from IPC-2221 at chosen ΔT (10 °C default).
2. Route power path first with wide traces/polygons; place input caps, inductor, diode tightly; minimize hot-loop area.
3. Place decoupling caps at pins, vias at pads, no shared vias, multiple via pairs for power/GND.
4. Pour continuous ground on at least one layer (both sides for 2-layer), add stitching vias, avoid slots under high-speed/hot loops.
5. Check via counts against current, check MLCC effective capacitance at rail voltage, check LDO ESR/stability.
6. Run DRC/netlist/BOM checks; inspect return-path continuity and thermal copper.

## Implications for our EasyEDA CLI pipeline

- Encode trace-width tables per copper weight/ΔT; treat IPC-2221 as baseline and flag IPC-2152 differences.
- Add DRC rules: low-voltage clearance 0.15–0.2 mm (above IPC minimum), power net min width, via count per amp, no shared decoupling vias, decap-to-pin distance heuristic, ground-pour continuity check.
- For power nets, auto-generate via arrays according to current and flag single-via power pins.
- Validate MLCCs against DC-bias curves for the rail voltage; warn when effective C < regulator minimum.
- Encode LDO rules: AMS1117 needs ≥22 µF tantalum/ESR-compatible output; tab=power net; thermal copper area.
- Add hot-loop placement guideline: input cap close to VIN/GND, minimize loop area, route power before signals.
- Check return path: no signal crossing plane split, ground vias near caps/IC.

## Gaps / uncertainties

- IPC-2221 exact Table 6-1 values differ by revision (B vs C) and altitude >3050 m; confirm against the current IPC-2221C copy.
- Via current assumes no thermal coupling; tightly packed arrays heat as one — spacing guidance is qualitative.
- MLCC curves are typical (25 °C, 1 kHz), not guaranteed worst-case; use vendor bias curves or measurements.
- AMS1117 ESR window is not precisely specified in the datasheet; ceramic stability varies by vendor/layout.
- No quantified universal decap distance exists; loop-inductance budget (<1.5 nH) and mounting geometry drive placement.