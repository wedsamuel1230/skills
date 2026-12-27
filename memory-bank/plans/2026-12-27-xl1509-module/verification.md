# XL1509 Buck Module — verification summary

Date: 2026-12-27
Workspace: `/Users/wed/Documents/project/general/xl1509-module/`
Project: `/Users/wed/Documents/EasyEDA-Pro/projects/XL1509 Buck Module/XL1509 Buck Module.eprj3` (saved and closed)

## Gate results

- **Gate A:** `design/RULES.md`, `design/PRD.md`, `design/BOM.md`; board outline revised to 65×45 mm from measured imported footprints.
- **Gate B (S1–S6):** PASS. 18 components, 7 nets, netlist diff 0, BOM 11 rows/18 LCSC parts; schematic DRC 0 errors (L1 ATTRMATCHCODE warning accepted); independent review PASS.
- **Gate C/D (T1–T8):** PASS. 18 components / 41 pads / 67 tracks / 105 GND vias / 4 GND fill polygons; itemized DRC 0 errors; free 90°=0, land-entry 90°=3, acute=0, junction_acute=0; via-in-pad=0; GND fill net GND; L1 keepout 0.0000 mm²; M3 hole-edge copper clearance 69 mil (≥59 mil); GND stitching NN max 4.57 mm; genuine top and bottom renders saved.

## Primary evidence

- `evidence/T8-metrics.json`, `evidence/T8-lint.json`
- `evidence/T8-copper-final.json`
- `evidence/T8-blind-review.json`, `design/REVIEW.md`
- `evidence/T8-final-top.png` (SHA-256 `46edab0c…`), `evidence/T8-final-bottom.png` (SHA-256 `bbe6146c…`)
- `evidence/T5-gnd.json`, `evidence/T5-fill-polygons.json`
- `evidence/T1-outline.json`, `evidence/T2-power.json`, `evidence/T3-decoupling.json`, `evidence/T4-fb.json`, `evidence/T6-buttons-debug.json`, `evidence/T7-silk-clean.json`
- Schematic evidence: `evidence/S1…S6*`, `evidence/S7-netlist-recheck.json`, `evidence/S7-tp-replace.json`, `evidence/BOM-readback.tsv`

## Deviations / limitations

- EasyEDA 4.1.128 headless pour fill API returned empty after creation; GND copper built as static `pcb_PrimitiveFill` net-GND polygons (Shapely geometry); regenerate fills after any edit.
- C1 bulk 19.92 mm to U1.1 (C2 1.91 mm); C2 GND 1.54 mm via/7.51 mm pins; SW 4.68 mm to L1 pad edge; FB ~38.5 mm around L1 keepout; GND pad-via stubs 0.6 mm.
- 1 A continuous not thermally tested; 2 A continuous not claimed. No input fuse. Design-only: no fabrication release.
