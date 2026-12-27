# Session Log

## 2026-11-30 — v0.1.0
**Objective:** Initialize memory bank

**Actions:**
- Created memory-bank directory structure
- Initialized core files from templates

**Verified:** none (initialization only)

**Status:** ✅ Complete

---

## 2026-11-30 — Portable skills kit v0.1
**Objective:** Ship a portable skills repo with a seven-stage pipeline, memory bank, ratings, commands and zip.
**Version:** v0.1.0

**Actions:**
- Bundled 18 core and dependency skills with an installer for omp, Claude Code and project-local agents.
- Added the Recover -> Discover -> Define -> Plan -> Build -> Verify -> Learn pipeline.
- Added discovery, research, principles, risks, verification and `features.json` artifacts.
- Added `/pipeline` plus eight stage commands, three ADRs, `scripts/verify.sh` and CI.
- Ran a structured rating and an independent verifier pass; commissioned a plain-agent rating.

**Verified:** `./scripts/verify.sh` -> 47 passed, 0 failed; fresh `git archive` copy -> 47 passed, 0 failed; `bash -n install.sh` -> SYNTAX_OK; temp-HOME install -> 18 `SKILL.md` + 9 commands; `uv run memory-bank-management/scripts/validate_memory_bank.py .` -> valid; `unzip -t skills-2026-11-30.zip` -> no errors; commit `68d0edddf7b7ac4b7589fa518b27c9ef90c23e6c`.

**Decisions:**
- [DEC] Seven stage names replace the bespoke names; old names keep a mapping line.
- [DEC] Plan artifacts are on demand under `memory-bank/plans/`; the always-on set stays four files.
- [DEC] Evidence links a commit and a command result; `verify.sh` is the computational sensor.
- [DEC] The headline rating comes from a fresh plain agent, not the author.

**Lessons:**
- [LESSON] A format validator can pass a bank whose SESSION entry has no evidence; the reviewer catches it.
- [LESSON] A rating is only credible when the artifact chain is committed and reproducible.

**Artifact:** `../skills-2026-11-30.zip` (238 KB, 18 skills, 11 templates, 10 commands, page).

**Status:** ✅ Complete

---

## 2026-11-30 — A-grade hardening
**Objective:** Close the gaps the plain agents named: payload install, converge gate, trigger evals, optional context.

**Actions:**
- Added `install.sh --payload` for `PIPELINE.md`, 11 templates, `AGENTS.kit.md`, 2 scripts, evals, a bank skeleton and 10 commands.
- Made `/converge` write `convergence.md`; Verify requires `Status: converged`.
- Added `evals/cases.json` and `scripts/eval-skills.sh` as a static trigger matrix.
- Added `systemPatterns.md` and `techContext.md` as optional context.
- Added F9 convergence and F10 eval gates; `verify.sh` now runs 52 checks.

**Verified:** `./scripts/verify.sh` -> 57 passed, 0 failed; consumer payload -> bank + eval + feature gate; `./scripts/eval-skills.sh` -> 10/10 cases; behavioural judge -> 10/10 routes; hardening commit `9fe6f14256b5cdd2e53b0742dd4ceed1031c525d`.

**Status:** ⏳ In Progress (fresh plain-agent rating pending)

---

## 2026-11-30 — Private remote
**Objective:** Publish the repo to a private GitHub remote and run CI.

**Actions:**
- Created `wedsamuel1230/skills` as a private repository.
- Pushed `main`; the `verify` workflow ran on GitHub Actions.

**Verified:** `gh repo view` -> PRIVATE; run `46361200047` -> success in 10s; remote `https://github.com/wedsamuel1230/skills`.

**Status:** ✅ Complete

---

## 2026-12-05 — Adoption of the verify skill and the enforcement rule
**Objective:** Act on the pstack research: R1 (executable per-repo verify skill), R2 (mistake class -> gate), R3 (review by artifact)

**Actions:**
- Added `.omp/skills/verify-skills-kit/SKILL.md`: Launch (temp-HOME install, 18 skills + 10 commands), Doctor (`./scripts/verify.sh`), Drive (`omp -p` in a throwaway HOME, credential `agent.db` symlinked), Evidence, Cleanup, Helpers. Kept out of `install.sh` so it never ships to consumers; `find -maxdepth 2` does not see it, so the 18-skill counts stay truthful
- Executed it: Launch 18/10, Doctor `65 passed, 0 failed`, Drive named `grilling` and `grill-with-docs`. The first Drive attempt failed at `/login`, which is why the recipe now symlinks `agent.db`
- Added `docs/adr/0004-enforcement-pairs.md` and indexed it: each observed mistake class paired with its gate, plus the rule that a new gate must be proven on the real past mistake. Swept all 18 commits for each class
- Rejected one gate: a `NOTICE` backtick-path check was written, tested against `d803df2^`, passed there, and was removed unshipped
- `AGENTS.md` Non-negotiables: review by artifact; a repeat review comment becomes a check in the same change

**Verified:** `./scripts/verify.sh` -> 65 passed, 0 failed; `git worktree` at `d803df2^` -> 37 passed, 1 failed (`memory bank validation`), which is the proof that class already has a gate; Drive probe -> `grilling`, `grill-with-docs`.

**Status:** ✅ Complete
**Next:** the two new files need a commit Wed approves; `scripts/verify.sh` itself is unchanged.

---

## 2026-12-27 — PCB workflow v3 (gate-enforced EasyEDA workflow)
**Objective:** Fix the systematic v2 workflow gaps from the ESP32-S31 remake feedback (schematic layout, stitching, antenna keepout, buttons, USB2, ticket fail-stop, starting-value/unverified governance); not board redesign.
**Mode:** multi-session artifacts (W1–W5 sequential); 7 Keenable + Parallel MCP research agents; GLM 5.3 gap review + verification recheck.

**Actions:**
- Grilled Wed: all failure classes, extend existing artifacts, starting values with Gate A override, mandatory-adaptive S1–S6/T1–T8 fail-stop, mixed deterministic/vision QA, implement now; ego(lite) unnecessary for public sources.
- Wrote seven cited research notes + discovery/spec/tickets/plan/verification/convergence/features under `memory-bank/plans/2026-12-27-pcb-workflow-v3/`.
- Updated `docs/easyeda-workflow.md`, `docs/pcb-design-guardrails.md`, `docs/pcb-numbers.json`, `easyeda-official-skill-workflow/RUNBOOK.md`, `.opencode/commands/easyeda.md`; added `templates/RULES.md` and `templates/tickets.md`.
- Rewrote `evals/eval-pcb-numbers.sh`: fixed stale 15 mm expectation; schema/range checks for provisional thresholds; template/text/schema gates (103 checks).
- Applied GLM verification findings: SMD pad-void exemption in USB corridor rule (JSON/docs), W2/W3 evidence, legacy decoupling row annotations, vendor-limit wording; recheck clean.

**Verified:** `./evals/eval-pcb-numbers.sh` -> **103 passed, 0 failed**; `./scripts/verify-feature.sh memory-bank/plans/2026-12-27-pcb-workflow-v3` -> passed; `./scripts/verify.sh` -> **67 passed, 0 failed**; GLM `WorkflowGlmVerify` recheck -> all findings resolved, no blocking issues; `jq empty docs/pcb-numbers.json` -> exit 0.

**Decisions:**
- [DEC] Starting thresholds are provisional and overridable at Gate A with recorded reason; vendor/IPC/datasheet H constraints are exact.
- [DEC] S1–S6/T1–T8 are mandatory-adaptive (combine only with recorded rationale); WIP=1 fail-stop.
- [DEC] GND stitching target ≤5 mm (hard >10 mm only with low-speed waiver); USB corridor allows datasheet SMD pad voids, not via/anti-pad voids; GND/thermal vias separate from signal budget.
- [DEC] Gate B uses itemized DRC + component overlap unchecked 0 + measured label/title-block geometry or PENDING; blind review independent.
- [DEC] Antenna keepout requires module datasheet + hardware design guidelines; S31 unlabelled margins stay open; never shrink.

**Lessons:**
- [LESSON] Every rule needs an artifact + measurement + fail condition; a checklist that can be satisfied by narrative is not a gate.
- [LESSON] Starting values need range/schema eval and a calibration ledger; exact-pinning provisional numbers blocks learning and hides stale tests (the old 15 mm eval failure).
- [LESSON] Evidence files and ticket closeout are part of the gate; the generator's own PASS claim is not evidence.

**Artifact:** pointers in `memory-bank/plans/2026-12-27-pcb-workflow-v3/verification.md`, `features.json`, `convergence.md`; research notes under `research/`; next request XL1509 module research note at `memory-bank/plans/2026-12-27-xl1509-module/research/xl1509-datasheet-and-options.md`.

**Status:** ✅ Complete (workflow v3); next: XL1509 module requires requirements grilling.

---

## 2026-12-27 — XL1509 5 V buck converter module (design-only)

**Objective:** Build a new EasyEDA Pro XL1509-5.0E1 fixed-5 V buck module using workflow v3 (no fabrication order).
**Artifacts:** `/Users/wed/Documents/project/general/xl1509-module/` (`design/RULES.md`, `PRD.md`, `BOM.md`, `tickets.md`, `REVIEW.md`, `evidence/`), project `/Users/wed/Documents/EasyEDA-Pro/projects/XL1509 Buck Module/XL1509 Buck Module.eprj3`.

**Key decisions:**
- Fixed 5 V XL1509-5.0E1 (C61063), FB tied directly to VOUT; EN 100 kΩ pulldown + TP5; D1 reverse SS54 (input label 8–36 V), D2 catch SS54, D3 green LED + 1 kΩ; 2.54 mm 1×2 headers; 4× M3 NPTH; 65×45 mm 2-layer board (measured footprint change from 40×28 mm).
- No input fuse (written absence); 1 A continuous / 2 A peak; 2 A continuous not claimed (no thermal test).
- Test points changed from C17463929 to C238130 (Keystone 5017, single 135×70.1 mil pad) after vendor footprint internal 4.4 mil DRC errors; netlist unchanged.

**Verified:**
- Schematic S1–S6: 18 components, 7 nets, netlist diff 0, BOM 11 rows/18 pieces real LCSC, DRC errors 0 (L1 ATTRMATCHCODE warning accepted), independent schematic review PASS.
- PCB: 18 components / 41 pads / 67 tracks / 105 GND vias / 4 GND fill polygons; itemized DRC **0 errors** (connection/netlist/clearance/free-fill); free90=0, land90=3, acute=0, junction_acute=0; via-in-pad 0; GND NN max 4.57 mm; L1 keepout 0.0000 mm²; M3 hole-edge copper clearance 69 mil ≥59 mil; top/bottom 2-layer renders saved.
- Independent GLM 5.3 PCB review (`Xl1509PcbReview`): PASS WITH CAVEATS; 2 blocking evidence gaps fixed (genuine bottom render hash differs; T8-blind-review.json written + tickets updated); nonblocking GND-stub waiver and static-fill caveat documented.

**Lessons:**
- [LESSON] Headless EasyEDA 4.1.128 `pcb_PrimitivePour.rebuildAllCopperRegions` returns empty after pour creation without a seeded POURED; fallback `pcb_PrimitiveFill` (net GND) with exact Shapely-clearance/keepout polygons + DRC/netlist verification works but is static (must regenerate after edits).
- [LESSON] Vendor footprints can hide internal DRC errors (test point pad-to-slot region 4.4 mil); replace with clean single-pad footprint rather than exempting.
- [LESSON] Separate top/bottom renders must verify `setLayerInvisible`, not `setLayerVisible` (API second arg is `setOtherLayerInvisible`, not a boolean visible flag); check SHA-256 differs.

**Status:** ✅ Complete (design-only); not fabrication released.

---

## 2026-12-27 — PCB workflow v5 (paste-2 executable verification controls)

**Objective:** Act on `local://paste-2.md` independent engineering review: spawn a review agent to turn it into tickets, then implement the offline verification layer (not just more prose rules).

**Artifacts:** `memory-bank/plans/2026-12-27-pcb-workflow-v5/tickets.md` + `verification.md` + `features.json`; `docs/pcb-numbers.json` `workflow_v5`; `scripts/pcb_v5/`; `evals/pcb_v5/`; updated docs/RUNBOOK/command/templates/install payload; `evals/eval-pcb-numbers.sh` v5 checks; `scripts/verify.sh` v5 suite check.

**Actions:**
- Spawned review agent `ReviewPaste2Tickets`; it produced 19 tickets (V5-01..V5-19) separating v4.1-covered policy from executable gaps.
- Implemented offline tickets V5-01..V5-05 and V5-07..V5-15: authoritative precedence/superseded contradictions, additive profiles, evidence schema/revision/digest validator, invalidation engine, Gate 0 offline fixtures, frozen electrical contract, deterministic electrical/interface/ERC verifier, part qualification checker, buck/LDO power/thermal calculator, layout/return-path/keepout verifier, Gerber/Excellon fixture parser/package checker, T12 first-article validator, read-only snapshot + separate release verifier, 20-defect suite with valid controls.
- Downgraded universal contradictions: non-HS 90° advisory; no universal 2-via signal cap; stitching by return-path coverage; five-zone example only; unexplained single-pin nets; verified copper trunk allowed; 2 mm gap non-critical recommendation only; USB 0.25 mm skew project target (FS waiver ≤5 mm); total-via >20% investigation trigger.
- V5-06/V5-16 live EasyEDA Gate 0, V5-17 real part records, V5-18 real export/CAM/JLCDFM, V5-19 physical T12 remain **BLOCKED** (not faked).
- Rev B identity advisory: headless metadata APIs returned `false` for folder projects; created a separate closed copy `XL1509 Buck Module Rev B Corrected` (friendlyName/name/description distinct; project UUID `8b09bfe8cc0ff057df41f2af7c4f6d4d26872797f7eb20075e4fb4bf4abe27a5`), reopened headless twice and read back 18 PCB components. Original user GUI Rev B sessions untouched; cloned board/doc UUIDs remain the same design IDs.
- Added v5 asking state `AWAITING_USER` (alias `ASKING`) before T1: after Gate B ask user `manual_draft_user` vs `ai_automatic`, no silent default; gate via `scripts/pcb_v5/user_decision.py check` (exit 3 = awaiting), record `design/user-decisions.json` (`pcb_draft_layout_mode`); mode change invalidates layout/routing/package evidence. Verified: 80 unit tests OK, eval 175/0, verify.sh 68/0.

**Verified:** `python3 -m unittest discover -s evals/pcb_v5 -p 'test_*.py' -v` -> **80 passed, 0 failed**; `./evals/eval-pcb-numbers.sh` -> **175 passed, 0 failed**; `./scripts/verify.sh` -> **68 passed, 0 failed**; `./scripts/verify-feature.sh memory-bank/plans/2026-12-27-pcb-workflow-v5` -> 4/4 PASS. Independent reviewer `ReviewV5Implementation` found F1-F5; all fixed and re-verified (see `verification.md`).

**Status:** ✅ Complete offline slice; live/hardware tickets BLOCKED; no fab release.
