# Active Context

## Agent Context
- Portable 21-skill kit: 17 pipeline skills (16 Matt + `memory-bank-management`) + 4 EasyEDA/PCB reference skills (`easyeda-api`, `easyeda-format`, `easyeda-agent`, `pcb-layout-design`); 12 model-invocable, 9 manual-only (`disable-model-invocation: true`).

## Current Task
- **PCB/EasyEDA (2026-12-27):** PCB workflow **v5** implemented and verified offline from `local://paste-2.md`: tickets + verification under `memory-bank/plans/2026-12-27-pcb-workflow-v5/`; machine rules `docs/pcb-numbers.json` `workflow_v5`; executable controls `scripts/pcb_v5/` and `evals/pcb_v5/`; v3/v4/v4.1 superseded where conflicting. Live EasyEDA Gate 0, real part records, real Gerber/CAM/DFM and physical T12 remain BLOCKED (not faked). **XL1509 5 V buck module** (previous task): design complete under `/Users/wed/Documents/project/general/xl1509-module/`; design-only, not fabrication released.
- **Rating (2026-12-23 kit release; unchanged by the EasyEDA/PCB additions):** recorded **83.0/100 (B)** at AB `ca02cf9209097beda0d08ddb42d4dd7b6764f48a` (rater-11, 2026-12-23; raw `evidence/rater/raw-report-2026-12-23-final-verdict-6.md`, 24,419 B sha `209049c5...`; no P0; criteria/gaps/historical: `RATING.md`, `RATING-EVIDENCE.md`, `docs/rating-history.md`).
- **Plan:** `memory-bank/plans/2026-12-23-real-project-a-grade/`; convergence `Status: converged`; next external rating follows final frozen commit.
- **Evidence:** provenance 17/17 commits/trees online; 16/17 upstream-identical bodies; `memory-bank-management` local fork; GLM-5.4 real-menu 32/32 cases/**95/96 trials**, one false-positive; `implement-spec` temp-only PASS, not production (44 tests/46-46; 38 files/678,598 B); skill-following #1 null 0/3 vs 0/3 (`skill-following-ab-2026-12-23.md`), #2 caveat ~33 pp (`skill-following-ab-2-2026-12-23.md`); archive metadata only in sidecar `D:/Github/skills-2026-12-23.zip.sha256`.

## Pending
- [ ] v5-06/v5-16 live EasyEDA/`eep` Gate 0 qualification; v5-17 real part qualification records; v5-18 real package export/CAM/JLCDFM; v5-19 physical T12 first article (all BLOCKED until executed).
- [ ] Before any XL1509 layout edit: regenerate GND fill polygons (headless pour-fill API workaround) and re-run DRC/lint; before any fab: re-verify D1/D2/D3 symbol pin map and thermal test 1 A continuous (2 A continuous not claimed).
- [ ] Remote CI/push — needs Wed confirmation.
- [ ] macOS; Codex/AntiGravity runtime — parked (Bash 3.2.57/Docker proofs recorded).
- [ ] Manual Ledgerly UI/spreadsheet checks — parked (`Manual: not performed`).
- [ ] Further paid evals/new external rating — approval + pinned model required.

## Recovery Instructions
- Read `RULES.md` -> this file -> `SESSION-INDEX.md` -> latest `SESSION.md` entry -> plan/verification/risks/tickets/convergence; evidence `evidence/{kit-review-fresh,zip,docs-trim}-2026-12-23.md`, `RATING.md`/`RATING-EVIDENCE.md`; history `docs/{rating-history,evidence-history}.md`.
- Run `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py`; counts from output; no push/A claim.
- PCB work: read `memory-bank/plans/2026-12-27-pcb-workflow-v5/verification.md`; next XL1509 grilling uses `memory-bank/plans/2026-12-27-xl1509-module/research/xl1509-datasheet-and-options.md`.

---
*Last Updated: 2026-12-27*
