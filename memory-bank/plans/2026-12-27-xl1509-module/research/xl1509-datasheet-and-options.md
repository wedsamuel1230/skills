# XL1509 2A 150 kHz 40V Buck Converter — Datasheet, Circuit Options, BOM Candidates & Layout Research

- **Date:** 2026-12-27
- **Purpose:** Research input for a future XL1509 step-down DC-DC PCB module (workflow v3).
- **Method:** Keenable MCP (`search_web_pages`, `fetch_page_content`) + Parallel MCP (`web_search`, `web_fetch`); sources listed at end, cited inline as `[n]`.
- **Status:** Research only; no design files touched. Stock figures are point-in-time snapshots (dates cited) and must be re-checked at BOM freeze.

---

## 1. Datasheet identity and family variants

| Item | XLSEMI XL1509 (base) | Notes / sources |
|---|---|---|
| Official English datasheet | **XL1509 Rev 2.6**, xlsemi.com, dated 2023-08-15 | `https://xlsemi.com/datasheet/XL1509-EN.pdf` [1] |
| Official Chinese datasheet | **XL1509 Rev 1.2**, xlsemi.com, dated 2023-08-15 | `https://xlsemi.com/datasheet/XL1509-CN.pdf` [2] |
| Official demo manual | **XL1509 DEMO board manual v1.0**, board `221018A02`, dated 2022-03-02 | `https://www.xlsemi.com/demo/XL1509-DEMO.pdf` [3] |
| Vendor product table row (XL1509) | 恒压/使能; 6 W; 4.5–40 V; 150 kHz; 2 A switch current; ±3%; 85% eff.; ADJ/3.3V/5V/12V; 1.23 V ref; SOP8 | `https://www.xlsemi.com/products_DC_DC_buck_mv.html` [4] |
| Variants/ordering codes | `XL1509-ADJE1`, `XL1509-3.3E1`, `XL1509-5.0E1`, `XL1509-12E1`; SOP8; RoHS & HF; 4000 units/reel | [1] |
| Older revs seen | Rev 2.0, 2.3 (pin/name "ON/OFF", "SOP8L"/SOIC8) | mirrors [1] supersedes; use Rev 2.6 |

Sibling / variant parts (not the base XL1509, but relevant options) [4]:

| Part | Input V | Switch current | Output options | Accuracy / Eff. | Package | Datasheet |
|---|---|---|---|---|---|---|
| **XL1509** | 4.5–40 V | 2 A | ADJ, 3.3 V, 5.0 V, 12 V | ±3%, 85% (vendor table) | SOP8 | Rev 2.6 [1] |
| **XL1509A** | 4.5–50 V operating (title 60 V) | 2 A | ADJ (1.23–48 V), 3.3 V, 5.0 V, 12 V | FB ±1.5%, up to 90% | SOP8 | Rev 1.1 [5] |
| **XL1509S** | 4.5–32 V | 2 A | ADJ, 3.3 V, 5.0 V | ±3%, 85% | SOP8 | Rev 1.1 [6] |
| **XL1509Q** | 4.5–45 V, AEC-Q100 Grade 1 | 2 A | ADJ, 5.0 V | ±1.5%, 85% | SOP8-EP | Rev 1.0 [7] |

Pin-compatible second sources seen on LCSC: UMW XL1509 (SOP-8/ESOP-8, Jun 2025 datasheet, LCSC C2902368 = -5.0; C2681227 = -ADJ) [50], Hanschip HXL1509 (C52748137), Hongjiacheng XL1509 series (C55967595), HGXL1509 (C52160377), GR XL1509-5.0 (C49443607) — specs differ slightly (e.g. UMW −40…+125 °C) [Keenable/Parallel hits cited in Sources].

---

## 2. Spec summary (XL1509 Rev 2.6)

### 2.1 Absolute maximum ratings [1]

| Parameter | Symbol | Value |
|---|---|---|
| Input voltage | VIN | −0.3 to **45 V** |
| Feedback pin voltage (ADJ/3.3/5) | VFB | −0.3 to 7 V |
| Feedback pin voltage (12 V version) | VFB | −0.3 to VIN |
| EN pin voltage | VEN | −0.3 to VIN |
| Output switch pin voltage | VSW | −0.3 to VIN |
| Power dissipation | PD | Internally limited |
| Thermal resistance, SOP8, junction-to-ambient, no heatsink, free air | RθJA | **100 °C/W** |
| Operating junction temperature | TJ | −40 to 125 °C |
| Storage temperature | TSTG | −65 to 150 °C |
| Lead temperature (soldering, 10 s) | TLEAD | 260 °C |
| ESD (HBM) | — | 2000 V |

### 2.2 DC electrical characteristics (DC parameters table) [1]

Test conditions unless noted: VIN = 12 V (24 V for 12 V version), GND = 0 V, 220 µF/50 V on VIN/GND, IOUT = 500 mA, TA = 25 °C.

| Parameter | Symbol | Condition | Min | Typ | Max | Unit |
|---|---|---|---|---|---|---|
| Input operation voltage | VIN | — | 4.5 | — | 40 | V |
| Shutdown supply current | IS | VEN = 5 V | — | 80 | 200 | µA |
| Quiescent supply current | IQ | VEN = 0 V; VFB = 6 V (ADJ/3.3/5), VFB = VIN (12 V) | — | 2 | 10 | mA |
| Oscillator frequency | FOSC | — | 127 | **150** | 173 | kHz |
| Switch current limit | IL | VFB = 0 V | — | **4** | — | A |
| EN threshold (regulator OFF) | VEN_H | High | 1.4 | — | — | V |
| EN threshold (regulator ON) | VEN_L | Low | — | — | 0.8 | V |
| EN leakage current | IH / IL | VEN = 2.5 V (OFF) / 0.5 V (ON) | — | 5 / 0.2 | 15 / 5 | µA |
| Output saturation voltage (internal switch) | VCE | VFB = 0 V, IOUT = 2 A | — | 1.2 | 1.4 | V |
| Max duty cycle | DMAX | VFB = 0 V | — | 100 | — | % |

Note: the Chinese datasheet/feature list and XLSEMI's product table describe a "2 A switch current" / "2 A constant output current" while the English Rev 2.6 DC table lists IL = 4 A typ at VFB = 0 V [1][2][4]. Design for 2 A output (peak ≈ 2.2–2.4 A) and do not rely on the 4 A limit [INFERENCE]. Second current limit reduces FOSC from 150 kHz to 50 kHz [1].

### 2.3 Variant regulation / efficiency at 2 A [1]

| Variant | VOUT test range (VIN, ILOAD = 0.2–2 A) | VOUT min/typ/max | Efficiency typ (condition) |
|---|---|---|---|
| XL1509-3.3 | VIN 4.75–40 V | 3.168 / 3.3 / 3.432 V | 75% (VIN 12 V, VOUT 3.3 V, 2 A) |
| XL1509-5.0 | VIN 7–40 V | 4.8 / 5.0 / 5.2 V | 82% (VIN 12 V, VOUT 5 V, 2 A) |
| XL1509-12 | VIN 15–40 V | 11.52 / 12 / 12.48 V | 90% (VIN 25 V, VOUT 12 V, 2 A) |
| XL1509-ADJ | VIN 4.5–40 V | 1.193 / 1.23 / 1.267 V (FB) | 74% (VIN 12 V, VOUT 3 V, 2 A) |

Other stated features: minimum dropout **1.5 V**, internal frequency compensation, TTL shutdown, EN pin with hysteresis, built-in thermal shutdown and current limit, adjustable output 1.23–37 V, 100% max duty cycle [1].

### 2.4 Package and pinout [1]

- **SOP8 / SOIC-8**, body 4.90 × 3.90 mm, lead span 6.00 mm (E 5.80–6.20), pitch 1.27 mm, height 1.35–1.75 mm; KiCad footprint `Package_SO:SOIC-8_3.9x4.9mm_P1.27mm` [1][48].
- Top-view pinout (identical across ADJ/3.3/5/12): **1 VIN, 2 SW, 3 FB, 4 EN, 5–8 GND** [1][2].
- EN: drive low to turn ON, high to turn OFF; **floating = default low = ON** (internal pull-down) [1][3].
- No exposed thermal pad on standard XL1509 (SOP8-EP only on XL1509Q) [1][7].

---

## 3. Typical application circuits (datasheet Rev 2.6 / CN Rev 1.2) [1][2]

| Variant | VIN cap | C1 (HF bypass) | COUT | Catch diode D1 | Inductor L1 | Divider / CFF |
|---|---|---|---|---|---|---|
| XL1509-3.3 (Fig. 6) | 470 µF/35 V | 1 µF ("105") | 330 µF/35 V | 1N5820 | 47 µH/2 A | FB tied directly to VOUT (internal divider) |
| XL1509-5.0 (Fig. 4/7) | 180 µF/35 V | 1 µF ("105") | 470 µF/35 V | 1N5820 | 68 µH/2 A | FB tied directly to VOUT |
| XL1509-12 (Fig. 8) | 180 µF/25 V | 1 µF ("105") | 470 µF/50 V | 1N5821 | 68 µH/2 A | FB tied directly to VOUT |
| XL1509-ADJ (Fig. 9) | 470 µF/35 V | 1 µF ("105") | 470 µF/50 V | 1N5821 | 47 µH/2 A | R1 = 1 kΩ (FB→GND), R2 = 3.1 kΩ (VOUT→FB), CFF = 3.3 nF (→ ≈5.04 V) |

- Fixed versions: internal divider R1 = 2.5 kΩ, R2 = 4.2 kΩ (3.3 V), 7.6 kΩ (5 V), 21.8 kΩ (12 V); connect FB directly to VOUT [1].
- **Diode voltage caveat:** 1N5820/1N5821 are 3 A parts rated only **20 V / 30 V** reverse (1N5822 = 40 V) [20], while XL1509 VIN max is 40 V. XLSEMI's own demo board uses a **40 V/5 A B540C** and the demo manual recommends **SS34 (40 V/3 A)** instead [3]. Use ≥40 V Schottky for a 40 V input module [INFERENCE].
- **CFF rules (ADJ):** in parallel with R2; `CFF = 1/(31 × 1000 × R2)`; typically 100 pF–33 nF; **required for VOUT > ~10 V** ("additional stability for high output voltage, low input-output voltages, and/or very low ESR output capacitors") [1]. For R2 = 3.1 kΩ the formula gives 10.4 nF, datasheet Fig. 9 uses 3.3 nF, demo uses 33 nF with R2 = 43 kΩ [1][3].
- **Official demo board (221018A02)** is an ADJ part set to 5 V: R1 = 14 kΩ 1%, R2 = 43 kΩ 1%, CFF = 33 nF → VOUT = 1.23 × (1 + 43/14) = 5.01 V; F=150 kHz [3].

### 3.1 ADJ output voltage options (VOUT = 1.23 × (1 + R2/R1)) [1][INFERENCE arithmetic]

| Target VOUT | R1 (FB→GND) | R2 (VOUT→FB) | CFF (datasheet formula for R2) | Notes |
|---|---|---|---|---|
| 3.3 V | 1 kΩ | 1.69 kΩ (E96) | 19.1 nF | [INFERENCE] |
| 5.0 V | 1 kΩ | 3.09 kΩ (E96) / 3.1 kΩ | 10.4 nF (Fig. 9 uses 3.3 nF) | official Fig. 9 [1] |
| 5.0 V (lower bleed) | 14 kΩ | 43 kΩ | 0.75 nF (demo uses 33 nF) | official demo [3] |
| 9.0 V | 1 kΩ | 6.34 kΩ (E96) | 5.1 nF | [INFERENCE] |
| 12 V | 1 kΩ | 8.66 kΩ (E96) | 3.7 nF | CFF required >10 V [1] |
| 24 V | 1 kΩ | 18.2 kΩ (E96) | 1.8 nF | VIN must be ≥ 25.5 V, ≤ 40 V [INFERENCE] |

- Datasheet guidance: "Select R1 to be approximately 1K, use a 1% resistor for best stability." Higher-value dividers (14 k/43 k demo) reduce divider bleed current from ~1.2 mA to ~88 µA (better light-load efficiency) but raise FB impedance/noise sensitivity [1][3][INFERENCE].
- `R2` is the top (VOUT→FB) resistor; `R1` is the bottom (FB→GND) resistor [1][3].

### 3.2 Input voltage window per variant [INFERENCE from datasheet]

Dropout is 1.5 V min (internal switch VCE up to 1.4 V at 2 A) and datasheet VOUT spec begins at VIN = VOUT + ~3.5 V for 5 V / 3.3 V and +3 V for 12 V [1]:

- **5.0 V version:** label **7–40 V** (spec range 7–40 V) [1]; use 7–36 V if derating against 45 V abs max / 40 V catch diode [INFERENCE].
- **3.3 V version:** 4.75–40 V spec; label 4.75–36 V [1][INFERENCE].
- **12 V version:** 15–40 V spec; label 15–36 V [1][INFERENCE].
- **ADJ:** 4.5–40 V input for FB regulation, but VOUT + 1.5 V dropout floor must be met [1].

---

## 4. Efficiency, loss and thermal limits

### 4.1 Datasheet 2 A efficiency points and implied dissipation (= POUT/η − POUT) [1][INFERENCE]

| Case | POUT at 2 A | η typ | PIN | Loss | ΔT with RθJA 100 °C/W [INFERENCE] |
|---|---|---|---|---|---|
| 3.3 V out, 12 V in | 6.6 W | 75% | 8.80 W | 2.20 W | ~220 °C |
| 5 V out, 12 V in | 10.0 W | 82% | 12.20 W | 2.20 W | ~220 °C |
| 12 V out, 25 V in | 24.0 W | 90% | 26.67 W | 2.67 W | ~267 °C |
| ADJ 3 V out, 12 V in | 6.0 W | 74% | 8.11 W | 2.11 W | ~211 °C |

- RθJA = 100 °C/W (SOP8, free air, no heatsink) and TJ max = 125 °C [1]. At TA = 25 °C the steady free-air budget is **1.0 W**; at TA = 40 °C it is **0.85 W**; at TA = 60 °C it is **0.65 W** [INFERENCE].
- Using the 82% figure for 5 V/12 V: 1.0 W loss ⇒ POUT ≈ 4.56 W ⇒ **≈0.91 A at 25 °C**; 0.85 W ⇒ ≈0.77 A at 40 °C — and light-load efficiency is lower than 82%, so real free-air continuous current is slightly lower still [INFERENCE].
- XLSEMI's own demo board is specified for **5 V / 1 A** (input 8–40 V, max efficiency 83%, 35 × 25 mm PCB) [3], consistent with ~1 W dissipation and some copper spreading.
- **Conclusion:** 2 A is an electrical/current-limit rating (datasheet conditions ILOAD 0.2–2 A) [1], **not** a free-air continuous thermal rating in SOP8. A 2-layer module with good GND copper should be specified as **1 A continuous** (with 2 A peak/intermittent), or thermally tested before claiming more. Effective RθJA with copper might be ~60–70 °C/W (≈1.4–1.7 A at 25 °C), but that is unverified [INFERENCE].
- Thermal shutdown is built in, but the threshold temperature is not specified in Rev 2.6 [1].
- Thin per-watt budget at 12 V→5 V 1 A: loss ≈ 5 V × 1 A × (1/0.82 − 1) ≈ 1.1 W at 25 °C, so enclosure/ambient matters; plan copper area on GND pins 5–8 and D1/L1 pads [3][INFERENCE].

### 4.2 Passive selection equations (from XLSEMI demo manual) [3]

- Input RMS current: `I_RMS ≈ I_MAX × √(VOUT(VIN−VOUT))/VIN`; manual says one 4.7 µF low-ESR input cap suffices for most apps, placed as close as possible to the IC, plus 0.1–1 µF ceramic HF decoupling if not using ceramic.
- Output ripple: `ΔVOUT ≈ ΔIL × [ESR + 1/(8 × F × COUT)]`; low-ESR electrolytic + 0.1–1 µF ceramic recommended; ceramic-only has very high-frequency ESR zero (negligible) but large high-voltage ceramics are big/costly.
- Inductor: `ΔIL = 0.3 × ILIM` as a starting point; `L = VOUT/(F × ΔIL) × [1 − VOUT/VIN(MAX)]`; ripple rises with VOUT and VIN.
- Catch diode: Schottky recommended, e.g. SS34 (3 A, 40 V, VF ≈ 0.55 V at 3 A); average `ID(AVG) = IOUT × (VIN − VOUT)/VIN`; peak reverse voltage = VIN.

### 4.3 Worked ripple numbers for common L / VOUT (F = 150 kHz) [INFERENCE from formulas above]

| VOUT | L | ΔIL at VIN = 12 V | ΔIL at VIN = 40 V | Peak inductor current at 2 A out |
|---|---|---|---|---|
| 5 V | 68 µH | 0.29 A | 0.43 A | 2.14–2.21 A |
| 5 V | 47 µH | 0.41 A | 0.62 A | 2.21–2.31 A |
| 3.3 V | 47 µH | 0.34 A | 0.43 A | 2.17–2.21 A |
| 12 V | 68 µH | 0.59 A (VIN 24 V) | 0.82 A | 2.29–2.41 A |

- Catch-diode average current at 2 A: 5 V out → 1.17 A (12 V in) to 1.75 A (40 V in); 12 V out → 1.0–1.4 A; 3.3 V out → 1.45–1.84 A. Peak diode current = inductor peak (~2.1–2.4 A) [INFERENCE].
- Input-cap RMS ripple at 2 A: 5 V out ≈ 0.99 A at 12 V in, 0.66 A at 40 V in (halve at 1 A) [INFERENCE]. A 220–470 µF/50 V electrolytic plus 1 µF/100 nF ceramic is prudent; check capacitor ripple-current rating [INFERENCE].

---

## 5. Layout recommendations (official + demo + practice)

Verbatim from XL1509 Rev 2.6 Layout Guidelines figure [1] and CN Rev 1.2 [2]:

1. **"HEAVY LINES MUST BE KEPT SHORT AND USE GROUND PLANE CONSTRUCTION FOR BEST RESULTS"** — applies to VIN, GND, SW, VOUT power paths.
2. **"C1 and CFF are optional; in order to increase stability and reduce the input power line noise, C1 must be placed near to PIN1 and PIN5~8;"** — input ceramic bypass right at VIN (pin 1) and GND (pins 5–8).
3. **"KEEP FEEDBACK WIRING AWAY FROM INDUCTOR FLUX"**; **"LOCATE THE PROGRAMMING RESISTORS NEAR THE FEEDBACK PIN USING SHORT LEADS"**.
4. GND pins 5–8 note: **"Care must be taken in layout. This pin should be placed outside of the Schottky Diode to output capacitor ground path to prevent switching current spikes from inducing voltage noise into XL1509."** [1]

Demo manual PCB guidelines (CN, translated) [3]:
1. Power traces VIN, GND, SW, VOUT: thick, short, straight.
2. FB trace away from inductor and Schottky switching nodes; surround with ground guard trace.
3. Input capacitor close to the IC's VIN and GND pins.

Practical rules distilled for the module layout [INFERENCE, consistent with [1][3][44]]:

- **Hot loop (highest priority):** input cap `CIN` (electrolytic + 1 µF ceramic) → pin 1 VIN → internal switch → pin 2 SW → catch diode D1 → GND return to CIN negative. Place CIN and D1 tight to pins 1–2 and 5–8; minimal loop area.
- **SW node:** short, wide copper island from pin 2 to D1 cathode and L1 pad — enough copper for 2 A but not oversized (dv/dt EMI source); keep away from FB and EN.
- **Ground:** continuous ground plane under the converter; GND pins 5–8 tied to plane with multiple vias; keep the D1→COUT return path out of the IC's GND sense path (datasheet note above); star/separate input-return and output-return currents where feasible.
- **Feedback (ADJ):** route FB from output capacitor positive terminal, divider (R1/R2/CFF) placed right at pin 3; guard with GND trace; never route under/near L1 body or SW copper. For fixed versions, FB tie to VOUT locally at COUT.
- **Thermals:** maximize GND copper on pins 5–8; keep heat sources (D1, L1, IC) spaced; thermal vias under the IC GND pins if 2-layer [INFERENCE].
- **Layer stack:** demo board is a 2-layer, 35 × 25 mm board [3].

---

## 6. BOM candidate list (LCSC C-codes verified)

> Stock/price snapshots are dated and may change. Package/rating facts as stated on cited LCSC/JLCPCB pages. All four XLSEMI IC pages show EasyEDA symbol/footprint models ("EDA Models EasyEDA" / "EasyEDA Library") [8][9][10][11][14][15][16][17].

### 6.1 Core IC (pick one)

| Role | MPN | LCSC | Package | Key specs | Notes |
|---|---|---|---|---|---|
| **5.0 V fixed (recommended default)** | XLSEMI XL1509-5.0E1 | **C61063** | SOP-8 / SOIC-8 | 4.5–40 V, 5 V, 2 A, 150 kHz | JLCPCB **Basic** part; 708,804 in stock 2026-10-08 [8][12][14] |
| **Adjustable** | XLSEMI XL1509-ADJE1 | **C74192** | SOP-8 / SOIC-8 | 1.23–37 V ADJ, 4.5–40 V, 2 A | JLCPCB Preferred/Extended; 161,874 in stock 2026-10-13 [11][13][17] |
| **3.3 V fixed** | XLSEMI XL1509-3.3E1 | **C74193** | SOP-8 | 4.75–40 V, 3.3 V, 2 A | JLCPCB **Extended** [9][15] |
| **12 V fixed** | XLSEMI XL1509-12E1 | **C62594** | SOIC-8 | 15–40 V, 12 V, 2 A | [10][16] |
| Second source 5 V | UMW XL1509-5.0 | C2902368 | SOIC-8 | 150 kHz, 2 A, −40…+125 °C | UMW Jun 2025 datasheet [50] |
| Second source ADJ | UMW XL1509-ADJ | C2681227 | SOIC-8 | 1.23–37 V, 2 A | [50] |

### 6.2 Catch / flyback Schottky diode

| MPN | LCSC | Package | Rating | Notes |
|---|---|---|---|---|
| MDD **SS34** | **C8678** | SMA (DO-214AC) | 40 V, 3 A, VF 550 mV @ 3 A | Demo manual's recommended diode; matches 40 V VIN max (no voltage margin) [3][18] |
| MDD **SS54** | **C22452** | SMA (DO-214AC) per LCSC | 40 V, 5 A | 1,118,870 in stock; ~$0.044 @10; EasyEDA model [19] |
| MDD **SS54B** | **C32513** | SMB (DO-214AA) | 40 V, 5 A, VF 0.55 V @ 5 A | Better thermal package [19a] |
| MDD **SS54C** | **C16103** | SMC (DO-214AB) | 40 V, 5 A | Closest to demo's B540C (40 V/5 A SMC) [19b] |
| DIODES **B540C** | (no C-code captured) | SMC | 40 V, 5 A | Demo board D1 [3] |

- Reverse-polarity series input diode (optional): SS34 (C8678) or SS54 (C22452), as in the EasyEDA reference block [44].
- 40 V rating equals max VIN; consider a 60 V part (e.g. SS56, not researched) if the module is rated to 40 V [INFERENCE].

### 6.3 Power inductor (68 µH for 5 V/12 V; 47 µH for 3.3 V)

| MPN | LCSC | Package | Rating | Notes |
|---|---|---|---|---|
| SHOU HAN **CYH125-68UH** | **C7431083** | SMD 12.5 × 12.5 mm | 68 µH, 3 A, 64.8 mΩ | Best margin for 2 A peak; used in EasyEDA 12V→5V block [23][44] |
| cjiang **FXL1040-680-M** | **C475920** | SMD 11.5 × 10 mm | 68 µH, 2.5 A, 195 mΩ | Compact 2 A-class option [22] |
| Bourns **SRR1260-680M** | **C2041353** | SMD 12.5 × 12.5 mm | 68 µH, 2.1 A, 110 mΩ | 2.1 A rated — marginal at peak 2.2 A [24a] |
| SHOU HAN **CYH127-47UH** | **C2929503** | SMD 12.3 × 12.3 mm | 47 µH, 2.5 A, 100 mΩ (4.6 A sat per LCSC listing) | Good for 3.3 V or 5 V [24] |
| Shun Xiang Nuo **SMMS0650-680M** | **C2894721** | SMD 7.1 × 6.6 mm | 68 µH, 1.5 A, 442 mΩ | **Not recommended** for 2 A (also ~0.44 W DCR loss at 1 A) [24b] |
| SHOU HAN **CY75-68UH** | **C2929442** | SMD 7.8 × 7 mm | 68 µH, 0.83 A, 234 mΩ | Too small for 2 A [24c] |

- Rule: 68 µH/47 µH parts in 6×6–7×7 mm footprints on LCSC are typically only 0.65–1.5 A; full 2 A rating needs a ~10–12.5 mm part [INFERENCE, from LCSC listings above].

### 6.4 Input / output capacitors

| Role | MPN | LCSC | Package | Rating | Notes |
|---|---|---|---|---|---|
| Input bulk 220 µF/50 V | SAMYOUNG MVK50V220M10*10 | **C165588** | SMD D10 × 10 mm | 220 µF ±20% 50 V | Matches demo's 220 µF/50 V [29] |
| Input bulk 220 µF/35 V | SUNCON 35CE220AX | **C242056** | SMD D8 × 10.2 mm | 220 µF ±20% 35 V | Only for ≤30 V input [30] |
| Output bulk 470 µF/35 V | DMBJ RVT1V471M1010 | **C976030** | SMD D10 × 10.2 mm | 470 µF ±20% 35 V | [32] |
| Output bulk 470 µF/35 V | KNSCHA XT470UF35V90RV0080 | **C2992611** | SMD D10 × 10.5 mm | 470 µF ±20% 35 V, 2000 h @105 °C | [31] |
| Output bulk 470 µF/35 V low-ESR | Nichicon UCX1V471MNS1MS | **C2164560** | SMD D12.5 × 13.5 mm | 470 µF 35 V, **70 mΩ** ESR, 2000 h @135 °C | Better ripple/ESR [33] |
| Output bulk 470 µF/50 V | Nichicon UCX1H471MNQ1MS | **C2164690** | SMD D16 × 16.5 mm | 470 µF 50 V, 70 mΩ ESR | For 12 V output; large footprint [34] |
| Output bulk 470 µF/35 V | SUNCON 35CE470LX+DP | **C179807** | SMD D12.5 × 13.5 mm | 470 µF 35 V, 5000 h @105 °C | [35] |
| Ceramic 1 µF/50 V (C1 = "105") | Samsung CL21B105KBFNNNE | **C28323** | 0805 | 1 µF ±10% 50 V X7R | Place at pin 1 + pins 5–8 [26] |
| Ceramic 100 nF/50 V | Samsung CL10B104KB8NNNC | **C1591** | 0603 | 100 nF ±10% 50 V X7R | 7.795 M in stock; ~$0.0028 @100 [27] |
| Ceramic 33 nF/50 V (CFF) | CCTC TCC0603X7R333M500CT | **C696862** | 0603 | 33 nF 50 V X7R | Matches demo CFF [28] |

- 50 V bulk is the safe choice for a 40 V-max input (35 V caps only if VIN is limited to ≤30 V) [INFERENCE].
- A 470 µF/50 V D10 × 12.5 mm exists in the KNSCHA line (seen on LCSC brand page, C-code not captured) — check before settling on D16 [34a].

### 6.5 Feedback divider, compensation & connectors

| Role | MPN | LCSC | Package | Value | Notes |
|---|---|---|---|---|---|
| R1/R2 1 kΩ 1% | UNI-ROYAL 0603WAF1001T5E | **C21190** | 0603 | 1 kΩ ±1% 100 mW | JLCPCB Basic; 6.77 M in stock [36] |
| R1 (demo) 14 kΩ 1% | UNI-ROYAL 0603WAF1402T5E | **C22803** | 0603 | 14 kΩ ±1% 100 mW | Demo board R1 [3][37] |
| R2 (demo) 43 kΩ 1% | UNI-ROYAL 0603WAF4302T5E | **C23172** | 0603 | 43 kΩ ±1% 100 mW | Demo board R2 [3][38] |
| R2 (Fig. 9) 3.1 kΩ 1% | Vishay MCT06030C3101FP500 | **C3965330** | 0603 | 3.1 kΩ ±1% 0.1 W | [39] |
| R2 alt 3.16 kΩ 1% | UNI-ROYAL 0603WAF3161T5E | **C22993** | 0603 | 3.16 kΩ ±1% 100 mW | Gives 5.12 V with 1 kΩ (E24 value) [40] |
| CFF 33 nF 50 V | CCTC TCC0603X7R333M500CT | **C696862** | 0603 | 33 nF X7R | [28] |
| Input/output terminal 5.0 mm | Cixi Kefa **KF301-5.0-2P** | **C474881** | THT, P = 5.0 mm, 1×2 | 17 A, 250 V, 14–22 AWG, M2.5 | EasyEDA symbol/footprint; ~102–106 k stock [41][48][49][50a] |
| Terminal 5.08 mm (alt) | DORABO DB128L-5.08-2P-GN-S | **C395868** | THT, P = 5.08 mm | 2P | [42] |
| Terminal 5.08 mm (alt) | KANGNEX WJ500V-5.08-2P | **C8465** | THT, P = 5.08 mm | 2P | Note: C8465 is **not** KF301, it is WJ500V [43] |

Not captured (look up if needed): 2.54 mm pin headers, 8.66 kΩ/1.69 kΩ divider resistors, 63 V input bulk caps, 60 V Schottky parts.

---

## 7. Reference module designs

1. **XLSEMI official demo board 221018A02 (XL1509-ADJ, 5 V/1 A)** [3]
   - Input 8–40 V DC, output 5 V/1 A, max efficiency 83%, PCB 35 × 25 mm.
   - BOM: CIN/COUT 220 µF/50 V Rubycon YXJ 10×16 TH; C1/C2 1 µF/50 V X7R 0805 TDK C2012X7R1H105K; CFF 33 nF/50 V 0603 X7R TDK C1608X7R1H333K; D1 B540C 40 V/5 A SMC (DIODES); L1 47 µH/3 A 12×6.5 TH; R1 14 kΩ 1% 0603 Yageo; R2 43 kΩ 1% 0603 Yageo; U1 XL1509 SOP8.
   - Schematic: FB divider R1 = 14 kΩ (to GND), R2 = 43 kΩ (to VOUT), CFF = 33 nF across R2, VOUT = 1.23 × (1 + R2/R1).
2. **EasyEDA agent reference block `xl1509_buck_12v_5v`** [44]
   - 12 V → 5 V/1 A non-synchronous buck using fixed **XL1509-5.0E1 (C61063)**, FB tied directly to output (internal divider, no external resistors).
   - BOM: CIN 470 µF/35 V; COUT 220 µF; D1 SS34; L1 68 µH/3 A SHOU HAN CYH125-68UH (12.5 × 12.5 mm, 64.8 mΩ); C503 1 µF bypass; D502 SS34 series reverse-polarity protection; J1 KF301-5.0-2P.
   - Layout notes: CIN and 1 µF tight to pin 1 and pins 5–8; D1 tight to SW (pin 2) and GND (≤2 mm); keep hot loop short with ground plane; don't over-size SW copper (EMI); FB away from L1 and sampled at COUT; separate IC GND return from D1→COUT return.
3. **OSHWHub open-source "XL1509-5.0E1 5V稳压电源" (minimal system board)** [45]
   - U1 XL1509-5.0E1; CIN/COUT 47 µF SMD D8; D1/D2 SS34 (LCSC C84635 per EasyEDA footprint name); L1 100 µH 5×5 mm — a minimal/cheap reference, not a 2 A thermal reference.
4. **HardLabs open-source aggregation (11 boards use XL1509; 7 KiCad designs analysed)** [46]
   - SW/OUTPUT pin drives inductor in 7/7 designs (68 µH most common, then 47 µH); FB tied to 5 V in 7/7 (fixed 5 V parts); EN/ON-OFF tied to GND in 6/7.
5. **CircuitSnips KiCad snippets**: 5 V/2 A (XL1509-5.0) and 3.3 V (XL1509-3.3) buck blocks [47].
6. XLSEMI also publishes demo manuals for XL1509S and XL1509Q [4].

---

## 8. Unresolved decisions for Wed

1. **IC variant & output configuration:** fixed 5.0 V (C61063, JLCPCB Basic, cheapest/simplest, no divider) vs ADJ (C74192, configurable 3.3/5/9/12 V via R1/R2/CFF) vs fixed 3.3 V/12 V. Decide whether the module is single-voltage or jumper/config-selectable. [8][11][14][17]
2. **Continuous current rating on the label:** 1 A continuous (matches XLSEMI demo rating and ~1 W free-air thermal budget) vs 2 A headline (requires thermal test, copper area, maybe airflow). Recommend 1 A continuous / 2 A peak unless tested otherwise. [1][3][INFERENCE]
3. **Input voltage rating & protection:** label 7–36 V vs 7–40 V (45 V abs max; 40 V catch diode has zero margin at 40 V); include input reverse-polarity diode (drops ~0.4–0.5 V and dissipates 0.4–1 W at 1–2 A) or not; fuse/PTC; TVS for >45 V transients. [1][18][44][INFERENCE]
4. **Catch diode choice:** SS34 3 A/40 V SMA (C8678, demo recommendation) vs SS54 5 A/40 V SMA/SMB/SMC (C22452/C32513/C16103) vs a 60 V-rated Schottky; note datasheet's 1N5820/1N5821 are 20 V/30 V only. [1][3][20][18][19][19a][19b]
5. **Inductor footprint vs current:** 68 µH 3 A 12.5 × 12.5 mm (C7431083) vs 68 µH 2.5 A 11.5 × 10 mm (C475920) vs 47 µH 2.5 A 12.3 × 12.3 mm (C2929503); compact 7×7 parts are ≤1.5 A and rejected for 2 A. [22][23][24][24b]
6. **Output bulk capacitor & size:** 220 µF/50 V D10 (C165588, demo value), 470 µF/35 V D10 (C2992611/C976030), low-ESR Nichicon 470 µF/35 V D12.5 (C2164560), or 470 µF/50 V D16 (C2164690) if 12 V variant; also decide if a second ceramic (1 µF/100 nF) is added at output. [29][31][32][33][34]
7. **ADJ divider impedance & CFF:** 1 kΩ/3.1 kΩ with 3.3 nF (datasheet Fig. 9; ~1.2 mA bleed) vs 14 kΩ/43 kΩ with 33 nF (demo; ~88 µA bleed) vs formula CFF = 1/(31·1000·R2) = 10.4 nF for 3.1 kΩ; higher impedance is more noise-sensitive. [1][3]
8. **EN policy:** hard-tie EN (pin 4) to GND (always on) vs expose an active-low EN pin (low ≤0.8 V ON, high ≥1.4 V OFF, floating = ON) with pull-down. [1][3][44][46]
9. **Connector & mechanical:** KF301-5.0-2P (C474881, 5.0 mm, 17 A/250 V) vs 5.08 mm terminal (C395868/C8465) vs 2.54 mm pin header; board outline target (demo is 35 × 25 mm; a 2-layer module with 12.5 mm inductor and D10 caps likely needs ~30–35 × 20–25 mm). [3][41][42][43][INFERENCE]
10. **Ambient/thermal spec & copper budget:** max rated ambient temperature and copper area on GND pins 5–8/D1/L1; whether to add thermal vias; whether to derate VIN to 32 V or IOUT at high VIN/VOUT. [1][INFERENCE]
11. **Second source for JLC assembly:** XLSEMI C61063 (Basic) vs UMW C2902368/C2681227; also whether to allow XL1509A/Q footprints (XL1509Q has EP under-body pad). [14][50]
12. **Ripple/EMC target:** output ripple spec, input ceramic count, optional second-stage LC/ferrite filter, SW snubber footprint reservation. [3][INFERENCE]

---

## 9. Sources

1. XLSEMI XL1509 English datasheet Rev 2.6 — https://xlsemi.com/datasheet/XL1509-EN.pdf
2. XLSEMI XL1509 Chinese datasheet Rev 1.2 — https://xlsemi.com/datasheet/XL1509-CN.pdf
3. XLSEMI XL1509 DEMO board manual v1.0 — https://www.xlsemi.com/demo/XL1509-DEMO.pdf
4. XLSEMI product table (XL1509 family) — https://www.xlsemi.com/products_DC_DC_buck_mv.html
5. XLSEMI XL1509A English datasheet Rev 1.1 — https://xlsemi.com/datasheet/XL1509A-EN.pdf
6. XLSEMI XL1509S English datasheet Rev 1.1 — https://xlsemi.com/datasheet/XL1509S-EN.pdf
7. XLSEMI XL1509Q English datasheet Rev 1.0 — https://xlsemi.com/datasheet/XL1509Q-EN.pdf
8. LCSC C61063 XL1509-5.0E1 — https://www.lcsc.com/product-detail/C61063.html
9. LCSC C74193 XL1509-3.3E1 — https://www.lcsc.com/product-detail/C74193.html
10. LCSC C62594 XL1509-12E1 — https://www.lcsc.com/product-detail/C62594.html
11. LCSC C74192 XL1509-ADJE1 — https://www.lcsc.com/product-detail/C74192.html
12. Circuited XL1509-5.0E1 C61063 (stock 708,804 on 2026-10-08, Basic) — https://circuited.si/parts/xl1509-5-0e1-c61063
13. Circuited XL1509-ADJE1 C74192 (stock 161,874 on 2026-10-13, Preferred Extended) — https://circuited.si/parts/xl1509-adje1-c74192
14. JLCPCB C61063 (Basic; EasyEDA libraries) — https://jlcpcb.com/partdetail/C61063
15. JLCPCB C74193 (Extended) — https://jlcpcb.com/partdetail/C74193
16. JLCPCB C62594 — https://jlcpcb.com/partdetail/C62594
17. JLCPCB C74192 — https://jlcpcb.com/partdetail/C74192
18. LCSC C8678 MDD SS34 40 V/3 A SMA — https://lcsc.com/product-detail/C8678.html
19. LCSC C22452 MDD SS54 40 V/5 A — https://lcsc.com/product-detail/C22452.html
19a. PCBKit/LSCS note on MDD SS54B SMB C32513 — https://pcbkit.io/parts/doeshare/SS510 (table cites https://www.lcsc.com/product-detail/C32513.html)
19b. JLCPCB part search SS54C C16103 SMC — https://jlcpcb.com/parts/componentSearch?searchTxt=SS54 (part page https://jlcpcb.com/partdetail/MDD_Microdiode_Semiconductor-SS54C/C16103)
20. onsemi 1N5820/5821/5822 datasheet (20/30/40 V, 3 A) — https://onsemi.com/download/data-sheet/pdf/1n5820-d.pdf
21. LCSC 68 µH/47 µH search hits (jlcsearch API, used for C225032 reference) — https://jlcsearch.tscircuit.com/api/search?full=true&limit=40&q=47uH%203A%20Magnetic%20Shielded%20Inductor
22. LCSC C475920 cjiang FXL1040-680-M 68 µH 2.5 A — https://lcsc.com/product-detail/Power-Inductors_cjiang-Changjiang-Microelectronics-Tech-FXL1040-680-M_C475920.html
23. LCSC C7431083 SHOU HAN CYH125-68UH 68 µH 3 A — https://www.lcsc.com/product-detail/C7431083.html
24. LCSC C2929503 SHOU HAN CYH127-47UH 47 µH 2.5 A — https://lcsc.com/product-detail/C2929503.html
24a. LCSC C2041353 Bourns SRR1260-680M 68 µH 2.1 A — https://www.lcsc.com/product-detail/C2041353.html
24b. LCSC C2894721 SMMS0650-680M 68 µH 1.5 A — https://www.lcsc.com/product-detail/C2894721.html
24c. LCSC C2929442 SHOU HAN CY75-68UH 68 µH 0.83 A — https://www.lcsc.com/product-detail/Inductors-SMD_SHOU-HAN-CY75-68UH_C2929442.html
26. LCSC C28323 Samsung CL21B105KBFNNNE 1 µF 50 V X7R 0805 — https://www.lcsc.com/product-detail/C28323.html
27. LCSC C1591 Samsung CL10B104KB8NNNC 100 nF 50 V X7R 0603 — https://www.lcsc.com/product-detail/C1591.html
28. LCSC C696862 CCTC TCC0603X7R333M500CT 33 nF 50 V X7R 0603 — https://lcsc.com/product-detail/Multilayer-Ceramic-Capacitors-MLCC-SMD-SMT_CCTC_C696862.html
29. LCSC C165588 SAMYOUNG MVK50V220M10*10 220 µF 50 V SMD D10 — https://www.lcsc.com/product-detail/C165588.html
30. LCSC C242056 SUNCON 35CE220AX 220 µF 35 V SMD D8 — https://lcsc.com/product-detail/C242056.html
31. LCSC C2992611 KNSCHA XT470UF35V90RV0080 470 µF 35 V SMD D10 — https://www.lcsc.com/product-detail/C2992611.html
32. LCSC C976030 DMBJ RVT1V471M1010 470 µF 35 V SMD D10 — https://lcsc.com/product-detail/C976030.html
33. LCSC C2164560 Nichicon UCX1V471MNS1MS 470 µF 35 V 70 mΩ — https://www.lcsc.com/product-detail/C2164560.html
34. LCSC C2164690 Nichicon UCX1H471MNQ1MS 470 µF 50 V 70 mΩ — https://www.lcsc.com/product-detail/C2164690.html
34a. LCSC KNSCHA brand listing (470 µF 50 V D10×12.5 mm) — https://lcsc.com/brand/1140-12108.html
35. LCSC C179807 SUNCON 35CE470LX+DP 470 µF 35 V — https://www.lcsc.com/product-detail/C179807.html
36. LCSC C21190 UNI-ROYAL 0603WAF1001T5E 1 kΩ 1% 0603 — https://www.lcsc.com/product-detail/C21190.html
37. LCSC C22803 UNI-ROYAL 0603WAF1402T5E 14 kΩ 1% 0603 — https://www.lcsc.com/product-detail/Chip-Resistor-Surface-Mount_UNI-ROYAL-Uniroyal-Elec_C22803.html
38. LCSC C23172 UNI-ROYAL 0603WAF4302T5E 43 kΩ 1% 0603 — https://www.lcsc.com/product-detail/C23172.html
39. LCSC C3965330 Vishay MCT06030C3101FP500 3.1 kΩ 1% 0603 — https://lcsc.com/product-detail/C3965330.html
40. LCSC C22993 UNI-ROYAL 0603WAF3161T5E 3.16 kΩ 1% 0603 — https://lcsc.com/product-detail/C22993.html
41. LCSC C474881 Cixi Kefa KF301-5.0-2P — https://lcsc.com/product-detail/C474881.html (item detail: https://item.szlcsc.com/481499.html)
42. LCSC C395868 DORABO DB128L-5.08-2P-GN-S — https://www.lcsc.com/product-detail/Screw-terminal_DIBO-DB128L-5-08-2P_C395868.html
43. LCSC C8465 KANGNEX WJ500V-5.08-2P — https://lcsc.com/product-detail/Screw-terminal_Ningbo-Kangnex-Elec-WJ500V-5-08-2P_C8465.html
44. EasyEDA agent reference block xl1509_buck_12v_5v — https://raw.githubusercontent.com/zhoushoujianwork/easyeda-agent/main/internal/blocks/data/xl1509_buck_12v_5v.json
45. OSHWHub XL1509-5.0E1 5V稳压电源 — https://oshwhub.com/zhong-jie-_gong-cheng-gong-xiang/xl1509-5-0e1-5v-wen-ya-dian-yuan
46. HardLabs XL1509 open-source board index — https://www.hardlabs.io/boards/part/xl1509
47. CircuitSnips 5V Buck (2A Output) XL1509-5.0 — https://www.circuitsnips.com/circuit/5v-buck-converter-2a-output-s0
48. PCBKit KF301-5.0-2P (EasyEDA symbol/footprint, 102,622 stock @ JLCPCB) — https://pcbkit.io/parts/cixi-kefa-elec/KF301-5.0-2P
49. LCSC product-image C474881 (stock ~106,735 on 2026-12-20) — https://lcsc.com/product-image/C474881.html
50. UMW XL1509 datasheet (Jun 2025) — https://datasheet.lcsc.com/datasheet/pdf/8fc40f471ce8861475100e80d7a27e4e.pdf?productCode=C2902368 (LCSC C2902368 https://www.lcsc.com/product-detail/C2902368.html); UMW XL1509-ADJ C2681227 — https://www.lcsc.com/product-detail/C2681227.html (as cited on https://pcbkit.io/parts/umw/XL1509-ADJ); clones: Hanschip HXL1509 C52748137 — https://datasheet.lcsc.com/datasheet/pdf/12901b430bfdb64ce01c9fd423e3fd37.pdf?productCode=C52748137; Hongjiacheng XL1509 C55967595 — https://datasheet.lcsc.com/datasheet/pdf/5dd3657b80579676475a231817cb492d.pdf?productCode=C55967595; HGXL1509 C52160377 — https://datasheet.lcsc.com/datasheet/pdf/aa41e9547b94fcb2aeddce6f63c8fe5b.pdf?productCode=C52160377; GR XL1509-5.0 C49443607 — https://www.lcsc.com/product-detail/C49443607.html
50a. EasyEDA API C474881 (EasyEDA symbol/footprint data) — https://easyeda.com/api/products/C474881/components?version=6.5.51
51. KiCad symbol/footprint naming for XL1509 (SOIC-8 3.9×4.9 mm P1.27) — https://pcbkit.io/parts/umw/XL1509-ADJ and https://github.com/circuitly/kicad-symbols/blob/main/Regulator_Switching.kicad_symdir/XL1509-5.0.kicad_sym
