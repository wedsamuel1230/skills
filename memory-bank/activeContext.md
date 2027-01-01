# Active Context

## Agent Context
- Portable 28-skill kit: 21 upstream/core skills (16 Matt + `memory-bank-management` local fork + 4 EasyEDA/PCB reference) + 7 local MIT wed-mode pack skills under `packs/wed-mode/`; 14 model-invocable, 14 manual-only (`disable-model-invocation: true`); 12 commands including `/wed`.
- Invocation axis: user-invoked skills never call another user-invoked skill; Jev only advises playbook pick + L1/L2/L3; dangerous operations need exact-item Wed confirmation; L3 never downgraded.

## Current Task
- **wed-mode system (2027-01-01, `main`):** PR #2 merged at `71708fceb5c247063b9fa4849f355f0805c92572`; M0-M4 implemented per approved L3 plan `memory-bank/plans/2027-01-01-wed-mode-system/`: additive `packs/wed-mode/`, `/wed` router, 7 verbatim playbooks, `docs/agents/wed-config.json` + `scripts/wed_config.py`, light bootstrap, discipline/contracts/receipts/two-axis/converge/how-why/grill glossary+ADR, Jev gate, pack-aware integration; branch pushed, issue #1 updated, merge/auto approved by Wed.
- **Windows CI fix (2027-01-01, branch `fix/windows-ci`, pending push):** `bash_visible_path` returns MSYS `/<drive>/...` for Git Bash/Cygwin (Git Bash 5.2.37 cannot resolve `C:/...` PATH entries), and PCB eval/v5 scripts/tests read/write UTF-8 explicitly; targets the 3 pre-existing Windows CI failures (`fake runtime probes`, `PCB numbers eval`, `PCB v5 unit suite`). Local non-UTF-8 verification (52/0), PCB eval 175/0, PCB v5 80 tests OK, regressions 3/3.
- **Jev auto status:** live run 2027-01-01 (OpenCode Go, `jev-1.16`): **20/20 correct, 0 errors, p50 610 ms, p95 728 ms, avg cost $0.00001927**; summary `evals/results-jev-shadow-2027-01-01.json` recorded `promotion_pass:true`, `auto_enabled:false`, `requires_human_approval:true` at measurement time. **Auto mode enabled 2027-01-01 by explicit Wed approval** in `docs/agents/wed-config.json` `jev_auto` (`enabled:true`, scope `playbook_pick` + `level_classify`, `approved_by` Wed, `approved_at` 2027-01-01, evidence above); ADR 0011. Low confidence escalates; L3 never downgraded; dangerous operations never auto-authorized; Jev never authorizes dangerous ops; audit hash-only; secrets never in state/commits.
- **PCB/EasyEDA (2026-12-27):** workflow v5 offline controls verified; live EasyEDA Gate 0, real part records, Gerber/CAM/DFM, physical T12 remain BLOCKED; XL1509 5 V buck module design-only, not fabrication released.
- **Rating (2026-12-23 kit release; unchanged):** recorded **83.0/100 (B)** at AB `ca02cf9209097beda0d08ddb42d4dd7b6764f48a` (rater-11, 2026-12-23; raw `evidence/rater/raw-report-2026-12-23-final-verdict-6.md`, 24,419 B sha `209049c5...`; no P0; criteria/gaps/historical: `RATING.md`, `RATING-EVIDENCE.md`, `docs/rating-history.md`).
- **Plan:** `memory-bank/plans/2026-12-23-real-project-a-grade/` convergence `Status: converged`; new `memory-bank/plans/2027-01-01-wed-mode-system/`; next external rating follows final frozen commit.
- **Evidence:** provenance 17/17 commits/trees online; 16/17 upstream-identical bodies; `memory-bank-management` local fork; GLM-5.4 real-menu 32/32 cases/**95/96 trials**, one false-positive; `implement-spec` temp-only PASS, not production (44 tests/46-46; 38 files/678,598 B); skill-following #1 null 0/3 vs 0/3 (`skill-following-ab-2026-12-23.md`), #2 caveat ~33 pp (`skill-following-ab-2-2026-12-23.md`); archive metadata only in sidecar `D:/Github/skills-2026-12-23.zip.sha256`.

## Pending
- [x] Jev auto mode enablement — enabled 2027-01-01 by explicit Wed approval in `docs/agents/wed-config.json` `jev_auto` (scope playbook pick + L1/L2/L3 only; dangerous operations never auto-authorized).
- [ ] Branch `fix/windows-ci` push/PR/merge — Windows CI fixes implemented and verified locally; exact push/PR approval pending.
- [x] PR #2 merged (`71708fc`); machine install target omp completed (28 skills + 12 commands).
- [ ] v5-06/v5-16 live EasyEDA/`eep` Gate 0; v5-17 real part records; v5-18 package export/CAM/JLCDFM; v5-19 physical T12 (all BLOCKED).
- [ ] Before XL1509 layout edit: regenerate GND fill polygons and re-run DRC/lint; before fab: re-verify D1/D2/D3 pin map + thermal test 1 A continuous (2 A not claimed).
- [ ] macOS; Codex/AntiGravity runtime — parked (Bash 3.2.57/Docker proofs recorded).
- [ ] Manual Ledgerly UI/spreadsheet checks — parked (`Manual: not performed`).
- [ ] Further paid evals/new external rating — approval + pinned model required.

## Recovery Instructions
- Read `RULES.md` -> this file -> `SESSION-INDEX.md` -> latest `SESSION.md` entry -> active plan `verification.md`/`risks.md`/`tickets.md`/`convergence.md`; evaluation evidence `docs/evidence-history.md`, `RATING.md`/`RATING-EVIDENCE.md`; history `docs/{rating-history,evidence-history}.md`.
- Run `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py`; wedge checks `scripts/wed_config.py`, `scripts/wed_bootstrap.py`, `scripts/eval_regressions.py`, `scripts/eval_jev_shadow.py --check`, unit suites under `evals/wed_mode` and `evals/jev_gate`; live Jev summary `evals/results-jev-shadow-2027-01-01.json`; counts from output; no unrecorded green/A claim.
- wed-mode: `packs/wed-mode/README.md`; config `docs/agents/wed-config.json`; plan `memory-bank/plans/2027-01-01-wed-mode-system/`.
- PCB work: read `memory-bank/plans/2026-12-27-pcb-workflow-v5/verification.md`; next XL1509 grilling uses `memory-bank/plans/2026-12-27-xl1509-module/research/xl1509-datasheet-and-options.md`.

---
*Last Updated: 2027-01-01*
