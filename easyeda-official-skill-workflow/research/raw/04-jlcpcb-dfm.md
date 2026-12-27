# Slice 4 — JLCPCB fabrication/DFM and LCSC PCBA rules
*Accessed 2026-12-26. The capabilities page shows no revision/version; linked help pages are dated Sep 9–Dec 19, 2026 and the assembly price page Oct 22, 2026. Re-check live quote before ordering.*

**Key findings**
1. Limits are tiered by layer count, copper weight and mask colour—not one global preset. ([JLCPCB rigid capabilities](https://jlcpcb.com/capabilities/))
2. CAM editing is automatic: sub-minimum solder-mask dams become one gang opening, and silkscreen within 0.15 mm of pads/openings or over exposed copper is deleted. ([solder mask](https://jlcpcb.com/blog/basic-design-of-solder-mask), [silkscreen](https://jlcpcb.com/blog/character-design-specifications))
3. Economic PCBA is single-sided, 2/4/6-layer, 0.8–1.6 mm, 0402 min, 0.4 mm pitch, 10×10–470×500 mm single, 2–50 pcs; Standard is double-sided, 1–32-layer, 01005, 0.35 mm, 70×70–460×500 mm, 2–80k pcs. ([PCBA capabilities](https://jlcpcb.com/capabilities/pcb-assembly-capabilities))
4. BOM/CPL is a strict contract: exact unique refdes in both, ≤200 refs per BOM line, mm coordinates, Top/Bottom in one CPL, >0.2 mm between designators. ([advice](https://jlcpcb.com/help/article/advice-for-bom-and-cpl-files-preparation))
5. Only selected, matched rows are assembled; unmatched, shortfall or unselected lines default to unpopulated. ([matching](https://jlcpcb.com/help/article/component-matching-guidelines-for-pcba-orders))
6. Fees: Economic $8.18 setup and $3.07 per extended part; Standard $25.56 single-side/$51.12 double-side setup and $1.53 feeder fee per basic/extended part. 1,586 “Basic & Promotional Extended” parts currently qualify for $0 Economic feeder fee. ([price](https://jlcpcb.com/help/article/pcb-assembly-price), [parts](https://jlcpcb.com/parts/basic_parts/))
7. Rotation/polarity is a dominant PCBA failure: zero angles differ, silkscreen overrides CPL, and unclear polarity triggers email and hold. ([placement](https://jlcpcb.com/help/article/how-to-check-and-confirm-parts-placement-before-assembly), [jlcplace](https://github.com/tyevco/jlcplace))

**Concrete limits**
Sources: [C] capabilities, [M] mask, [S] silk, [T] assembly terms, [B] outline, [PC] PCBA. All accessed 2026-12-26.

| Item | 1–2 layer, 1 oz | 4+ layer, 1 oz | 2 oz / other |
|---|---|---|---|
| Trace / space | 0.10/0.10 mm (4/4 mil) [C] | 0.09/0.09 mm (3.5/3.5 mil); 3 mil only BGA fan-out [C] | 2 oz: 2L 0.16/0.16 mm; multi 0.15/0.15 mm. 2L 2.5/3.5/4.5 oz: 0.20/0.25/0.30 mm [C] |
| Via / drill | 0.15 mm hole / 0.25 mm diameter; via diameter ≥ hole+0.1 mm (0.15 preferred); preferred hole 0.2 mm [C] | same [C] | 0.10/0.20 mm only ≤1 mm board thickness, ENIG/OSP, extra cost; via-to-via 0.2 mm; PTH pad hole-to-hole 0.45 mm [C] |
| PTH annular ring | Recommended 0.25 mm; absolute min 0.18 mm [C] | Recommended 0.20 mm; absolute min 0.15 mm [C] | 2 oz ≥0.254 mm; NPTH pad ≥0.45 mm [C] |
| Copper-to-edge | Routed ≥0.2 mm; V-cut ≥0.4 mm [C] | same [C] | PCBA component body ≥2.5 mm from board edge [T] |
| Solder-mask dam | 0.10 mm green/red/yellow/blue/purple; 0.13 mm black/white [M] | same [M] | 2 oz ≥0.20 mm any colour; opening-to-trace ≥0.09 mm; LDI openings 1:1 since June 2025; 1/2L standard expansion 0.05 mm/side [C][M] |
| Silkscreen | Stroke ≥0.15 mm, height ≥1.0 mm, ≥0.15 mm from pads; 1:6 width:height [S] | same [S] | High-precision 0.10 mm/0.8 mm; CAM clips violations [S] |
| Board size / thickness | 2L max 670×600 mm; 4L 663×593 mm; min 3×3 mm; castellation min 10×10 mm [C] | 6+ max 656×586 mm; FR4 0.4/0.6/0.8/1.0/1.2/1.6/2.0 mm; 2.5 mm+ only 12+ layers [C] | Thinner than 0.8 mm: max 599×497 mm [C] |
| Copper weight | 2L outer: 1/2/2.5/3.5/4.5 oz [C] | Multi outer: 1 or 2 oz only [C] | Inner: 0.5/1/2 oz, default 0.5 oz [C] |
| Assembly | Standard: 5 mm edge rails; 3–4 fiducials Ø1 mm, ≥3.35 mm from edge [PC] | Standard required; Economic not required [PC] | Economic single-sided only; Standard-only parts force Standard [PC] |

**Failure modes / QC holds**
- **Files:** Missing paste layers is the most frequent SMT halt; open/overlapping outlines confuse dimensions; slots on wrong layer disappear; copper text shorts. ([files](https://jlcpcb.com/blog/files-needed-for-pcb-assembly), [outline](https://jlcpcb.com/blog/pcb-board-outline), [Altium mistakes](https://jlcpcb.com/help/article/common-mistakes-when-using-altium-designer))
- **BOM/CPL:** Missing MPN/LCSC code, refdes case mismatch, duplicates, package mismatch, shortfall/out-of-stock, or Standard-only parts on Economic yield “No Part Selected,” warnings or unpopulated pads. ([matching issues](https://jlcpcb.com/help/article/common-bom-and-cpl-matching-issues-and-explanations))
- **Orientation:** origin/unit mismatch shifts all rows; JLC zero differs from EDA zero; bottom reading and pin-order swaps misplace or reverse parts. ([jlcplace](https://github.com/tyevco/jlcplace))
- **Fabrication:** copper slivers, acid traps, thin dams, drills too near edges and tight annular rings are JLCDFM/hold triggers; one JLC source cites 3–5 days added by an engineering hold. Terms promise >95% joint yield only for standards-compliant designs and state no functional test. ([DRC](https://jlcpcb.com/blog/design-rule-check), [T&C](https://jlcpcb.com/help/article/terms-and-conditions-of-jlcpcb-assembly-service))

**What others do**
- EasyEDA-org extension `eext-jlc-order-dfm-checker`: 18 PCB + 7 SMT checks against JLC rules, auto-selecting tiers by material/layer/copper, click-to-locate and `.txt` export. ([repo](https://github.com/easyeda/eext-jlc-order-dfm-checker))
- `jlc-lint` audits Economic cost traps, stock and Standard-only parts, and suggests Basic/Preferred swaps; `jlcplace` overlays JLC’s EasyEDA footprint on CPL+Gerbers and checks pad/net landing.
- Workflow: choose tier → select in-stock LCSC parts → generate BOM/CPL → CAD DRC → JLCDFM → placement preview → pay $0.45 Confirm Parts Placement and review within 72 h. ([placement](https://jlcpcb.com/help/article/how-to-check-and-confirm-parts-placement-before-assembly))

**Implications for EasyEDA Pro `eep` pipeline**
- Build rule profiles from order options, not constants; enforce recommended margins above absolute limits and regenerate after any option change.
- Make BOM/CPL one generated contract: exact refdes, unique, ≤200/line, one CPL, mm, polarity marks on silk.
- Gate on LCSC C-code, assembly stock, life/package and Economic eligibility; budget extended-part and Standard upgrade fees.
- Do not trust generic rotation tables: use EasyEDA/LCSC footprints, simulate placement, and require human confirmation for polarized parts.

**Gaps / uncertainty**
- Conflicting guidance: assembly T&C says body-to-edge ≥2.5 mm, outline blog says 0.5 mm min; hole-to-edge 0.6 mm appears only in an older Q&A.
- `jlc-lint`’s 300-line Economic cap and duplicate-LCSC “untick bug” were not found in official JLC docs.
- LCSC stock ≠ JLC assembly stock: JLC sources LCSC from two warehouses and can show 0 despite LCSC availability. ([FAQ2](https://jlcpcb.com/help/article/pcb-assembly-faqs-part-2))