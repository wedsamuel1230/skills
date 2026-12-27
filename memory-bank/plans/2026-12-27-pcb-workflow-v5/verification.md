# PCB workflow v5 — verification

Date: 2026-12-27
Repo: `/Users/wed/Documents/project/ai-related/skills`
Source: `local://paste-2.md` independent engineering review; tickets `tickets.md`.

## Implemented offline slice

- `workflow_v5` authoritative rules, precedence (`workflow_v5 > workflow_v4_1 > workflow_v4 > workflow_v3`), explicit superseded/downgraded rules, additive profiles, evidence schema (with `UNKNOWN` release-blocking), invalidation graph and Gate 0 fixture manifest in `docs/pcb-numbers.json`.
- Docs updated: `docs/easyeda-workflow.md` v5 section, `docs/pcb-design-guardrails.md` §20, `easyeda-official-skill-workflow/RUNBOOK.md` §7.5, `.opencode/commands/easyeda.md`, `templates/RULES.md` §14.
- Offline executable controls in `scripts/pcb_v5/`: contract validation/freeze, deterministic electrical/interface/ERC verifier, part/pinout qualification, buck/LDO power/thermal calculator, layout/return-path/keepout verifier, simple Gerber/Excellon fixture parser + package checker, T12 first-article log validator, read-only snapshot + separate release verifier, evidence validator, invalidation engine, Gate 0 offline fixtures, profile resolver.
- Tests/fixtures in `evals/pcb_v5/` including 20-defect suite F01–F20 with paired valid controls.

## Verification commands

| Command | Result |
|---|---|
| `python3 -m unittest discover -s evals/pcb_v5 -p 'test_*.py' -v` | **76 passed, 0 failed** |
| `./evals/eval-pcb-numbers.sh` | **171 passed, 0 failed** |
| `./scripts/verify.sh` | **68 passed, 0 failed** |

Key fixture results:
- Valid buck contract/snapshot PASS; F01 reverse D1, F02 reverse D2, F04 missing GPIO36 bias, F05 competing strap, F06 swapped USB D+/D−, F07 wrong USB peripheral, F08 5 V pull-up on 3.3 V-only input all FAIL for expected check IDs.
- F03 swapped footprint pin functions fails part qualification; F09 35 V input cap vs 45 V required fails; F10 22 µH/2.5 A inductor fails saturation/ripple; F11 C3/C4 overlap, F12 antenna copper, F13 reference cut under USB, F14 long decoupling path fail layout; F15 missing PTH drill fails package; F16 stale revision fails evidence; F17 empty geometry not PASS; F18 10x unit error fails expected-value fixture; F19 missing envelope BLOCKED; F20 missing required release stage not PASS.
- Valid controls pass for each paired fixture; DERIVED buck numbers match review estimates (68 µH at 150 kHz: ΔI≈0.422 A, peak≈2.211 A, input RMS≈0.692 A; at 127 kHz ΔI≈0.499 A; LDO 5→3.3 V/0.6 A with 90 °C/W at 40 °C: P≈1.02 W, Tj≈131.8 °C fails 20 °C margin).

## Independent review and fixes

`ReviewV5Implementation` (GLM 5.3 read-only) verdict: **REVISE** with 2 high/medium findings, 3 minor; all fixed and re-verified:
- **F1 release gate accepted bare PASS stubs:** `verify_release.py` now runs `check_evidence.validate_evidence` on each required record against the frozen snapshot manifest (revision, artifact/rule digests, coverage, raw evidence); test `test_bare_pass_stub_rejected` proves a `{check_id,status}` stub fails.
- **F2 Gerber keepout false negative:** parser now uses Liang-Barsky crossing (`segment_intersects_rect`) and parses D03 flashes; package checker rejects crossing tracks and pad flashes inside antenna keepout.
- **F3 first-article presence-only:** validator now compares measured current ≤ limit, rails within approved min/max, max temperature ≤ limit, converter corners within nominal VOUT tolerance, and rejects missing limits.
- **F4 doc overclaim:** workflow doc now limits the implemented parser claim to layers/outline/PTH/NPTH/antenna/revision and marks mask/paste/silk/full CAM as BLOCKED; guardrails §20 aligned.
- **F5 unenforced invalidation vocabulary:** evidence records validate optional `scope` against a closed vocabulary; unknown tags fail; schematic_connectivity now also invalidates `pin_map` and `electrical`.

## Asking state (AWAITING_USER) addition

- `workflow_v5.asking_state` + `workflow_states` add `AWAITING_USER` (alias `ASKING`) before T1: user chooses `manual_draft_user` or `ai_automatic`, no silent default; unanswered/invalid/mismatched revision re-asks; record `design/user-decisions.json`, gate via `scripts/pcb_v5/user_decision.py check` (exit 3 = still asking).
- Docs updated: `docs/easyeda-workflow.md`, `docs/pcb-design-guardrails.md` §20, `RUNBOOK.md` §7.5, `templates/tickets.md`, `templates/RULES.md`, `.opencode/commands/easyeda.md`.
- Verified: `python3 -m unittest discover -s evals/pcb_v5 -p 'test_*.py' -v` → **80 passed, 0 failed**; `./evals/eval-pcb-numbers.sh` → **175 passed, 0 failed**; `./scripts/verify.sh` → **68 passed, 0 failed**.

## Honest limits / still BLOCKED

- Live EasyEDA/`eep` Gate 0 run (V5-06/V5-16): **BLOCKED** — no live capability/fixture run in this change; offline fixtures are not live qualification.
- Real manufacturer part records (V5-17): **BLOCKED** — fixture SOP-8 record only; actual MPN drawings/measurements still required.
- Real Gerber/Excellon export + independent CAM/JLCDFM (V5-18): **BLOCKED** — parser/checker tested on a documented simple fixture only; not a full CAM replacement; exact package hashes/DFM report not executed.
- Physical T12 first-article execution (V5-19): **BLOCKED** — validator/log fixtures only; no hardware measurements performed.
- Kernel/container sandbox: not claimed; `isolation_level` is `process_readonly_dir` only.
- V5-09/V5-12/V5-13/V5-14 live/real halves remain partial; do not treat offline green as fabrication or “working board” authorization.

## Rev B project identity resolution

`dmt_Project.modifyProjectFriendlyName` / `modifyProjectDescription` returned `false` for this folder-mode project even on a disposable `/tmp` copy (HALF_OFFLINE limitation), and the user GUI sessions still hold the original Rev B copy open. Created a separate closed copy at `/Users/wed/Documents/EasyEDA-Pro/projects/XL1509 Buck Module Rev B Corrected/XL1509 Buck Module Rev B Corrected.eprj3` with distinct internal metadata and reopened it headless twice:
- friendlyName `XL1509 Buck Module Rev B Corrected`; name `/XL1509 Buck Module Rev B Corrected`; distinct description identifying Rev-B corrections and pending T9/T12.
- project UUID `8b09bfe8cc0ff057df41f2af7c4f6d4d26872797f7eb20075e4fb4bf4abe27a5` (distinct from GUI Rev B `661d2b5464f0a9163eb5e2e482a49367c4bfeca2edacd831d44fabb120333f1f` and original `2c7d7d481667b8704c58ee657b193a932f734d66a6f43096a80dd8786721261b`).
- board count 1; PCB components readback 18; PCB save returned `true` (data unchanged); no CLI session left open.
- cloned board/doc UUIDs (`2635cf276353af04`, `54eb24a41eb4ea79`, `b10a46efaebd9fe8`) remain the same design clone; a brand-new board UUID requires GUI Save As/duplicate or re-keying all files. User GUI copies were not touched.
