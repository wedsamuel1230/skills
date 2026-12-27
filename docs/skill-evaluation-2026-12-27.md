# PCB / EasyEDA skill evaluation — 2026-12-27

Trigger: user asked whether better PCB workflow skills exist, after reading `pcb-workflow-improvements-2026-12-27.md`.
Evaluated public GitHub skills at these commits (shallow clones, read-only):

| Candidate | Commit | What it is good at | Gaps for our workflow | Verdict |
|---|---|---|---|---|
| **studio-edul/pcb-layout-skill** | `6292162` | Deterministic self-check gates: `placement_check.py` (overlap/edge/keepout/near-apart with PNG), `pcbcalc.py` (trace width, via current, impedance, LDO heat), `gerber_check.py` (Gerber vs IPC-D-356), `audit_release.py`, `baseline_diff.py`; EDA-agnostic + EasyEDA placement importer; MIT | Placement importer estimates courtyard from pads (large bodies need manual enlargement); it does not write back to EasyEDA; some checks need numpy/scipy/Pillow/matplotlib | **Best companion gate found.** Adopt its scripts as Gate C/D checkers; keep our live `eep` writer. |
| **Mouren-Lee/jlceda-board-design** | `8d4603c` | Very complete JLCEDA Pro rule set (`hardware-rules.md`, `pcb-rules.md`, `emc-dfm-rules.md`, `release-checklist.md`), workflow SOP, geometry checker (`check_pcb_geom.py`), offline DRC, Gerber dead-copper scanner, `pcb_multilayer_router.py`, API pitfalls | Targets `lceda-pro` / `.eprj2` and its own `easyeda-cli` conventions; not drop-in for `eep` `.eprj3` live sessions; some scripts depend on project-specific conventions | **Strong rule reference.** Borrow checklists and geometry/DFM gates into our guardrails; do not replace primary workflow. |
| **Aki-Autumn/jlc-easyeda-pro-skill** | `c1f37cf` | P0–P7 placement priority, JLCPCB PCB/SMT/BOM specs, `jlcpcb-rules.json`, `check_dfm_rules.py`, 555 example with real outputs, Basic/Extended parts, Mark/edge-rail rules | Mostly `lceda-pro` CLI + reference docs; less deterministic layout/gerber verification than studio-edul; rule numbers need re-verification against current JLC capabilities | **Useful secondary rules.** Useful for P0–P7 checklist and DFM JSON; keep studio-edul as checker. |
| **easyeda/easyeda-eprj3-skill** | `594be6e` | Official EasyEDA Pro `.eprj3` project model; explicit geometry authoring (`design.json` -> build/plan/report); local audits (netlist, clearance, overlap, 3D collision, drc) | Requires designing in its `design.json` format and its own build flow; does not fit an existing live project without migration; official project but workflow is a different authoring path | **Keep as reference / future greenfield path.** Not used to redo this existing live board. |
| **Thap678/ai-pcb-workflow-easyeda** | `main` (read) | Stage router (requirements -> schematic -> placement -> routing -> release), collaboration stop-points, restart safety, backup rules | Chinese doc set; no deterministic geometry/lint tools; less mature than the above | **Reference only.** Some stop-point guidance is useful. |

## Decision

- Primary workflow remains our own `easyeda-agent` + `pcb-layout-design` + `docs/easyeda-workflow.md` live `eep` pipeline.
- Add **studio-edul/pcb-layout-skill** deterministic checks as required Gate C/D companion tools:
  - Gate C: `placement_check.py` -> ERROR 0 before coordinates reach EDA.
  - Gate D: `pcbcalc.py` / `gerber_check.py` / `audit_release.py` where applicable.
- Borrow from Mouren-Lee and Aki-Autumn: explicit P0–P7 placement priority, stricter DFM/release checklist, Gerber dead-copper and via-in-pad checks.
- Do not wholesale install a conflicting `pcb-layout-design` skill name; use studio-edul scripts by path or install under a distinct name if Wed approves.

## Official EasyEDA skills (user-supplied, evaluated 2026-12-27)

Cloned/read official repos under `/tmp/official-easyeda-skills`:

| Official skill | Commit | Strength / what to adopt | Fit decision |
|---|---|---|---|
| **easyeda-enhanced-pcb-skill** | `e1bf594` | Best layout/routing/QA reference found: placement/channel planning, acute-angle semantics (45° turn = 135° opening), acute_angles/copper_corners/pour_delta/power_partition/fanout_gate/pair_inventory/hs_review/silk_check scripts, multlayer/high-speed QA matrix, per-layer visual acceptance | **Adopt as primary layout/review reference + script source for Gate C/D.** Its Python scripts require numpy/scipy/shapely/Pillow; use applicable checks, not blindly all. |
| **easyeda-schematic-review-skill** | `e025efc` | Deterministic netlist review (`.enet`), rules + report.html, `--source cli` opens local `.eprj3` headless and closes its own session; read-only | **Adopt as Gate B netlist checker** (`--source cli --mode quick`); run before PCB changes, store report in evidence. |
| **spice-model-skill** | `44b55c5` | Evidence-based native ngspice model build/audit/validation from datasheets; strong for LDO/power/decoupling verification when a model is needed | **Optional / waived by default** for this minimal board: use only if ME6118 stability or a circuit behavior is ambiguous; otherwise use datasheet curves + rules table. |
| **easyeda-cli-skill** | `0bbcd31` | Official `eep/lceda-pro` CLI detection, Source APIs, async barriers, projects/netlist/BOM/Gerber/STEP; warns to query installed `--help`/`doc` | Keep as official CLI reference; our `eep` wrapper already follows this pattern. |
| **easyeda-api-skill** | `9c1ae6a` | Official editor API/guide reference | Keep as API lookup reference (existing installed copy already present). |
| **easyeda-format-skill** | `c0ffeb4` | Official format validators/types for `.eprj3` data | Keep as format reference (existing installed copy already present). |
| **easyeda-enhanced-schematic-skill** | `0c4b9a0` | Schematic placement/fanout workflow (module boxes, net flags/ports) | Secondary reference for schematic cleanup; not used for layout redo. |
| **extension-dev-skill** | `d9148cb` | Extension/plugin development recipes | Not relevant to layout redo. |

**Updated decision:** `easyeda-enhanced-pcb-skill` + `easyeda-schematic-review-skill` are now first-class workflow references (above community skills). `studio-edul/pcb-layout-skill` remains the deterministic placement/gerber checker companion. `spice-model-skill` is available for simulation where a model/datasheet ambiguity justifies it, but is not a mandatory gate for this minimal board.

## What changed in our workflow
- `docs/easyeda-workflow.md`: added v2 hard gates (A–D), numeric rules, USB FS 2-layer waiver, pair via exception, official-skill adoption and skill evaluation pointer.
- `docs/pcb-design-guardrails.md`: added §0.1 v2 gates + numbers; updated decoupling, USB skew, LDO-generic/ME6118 rules and via fab numbers; precedence over older sections.
- `docs/pcb-numbers.json`: added v2 routing/power/assembly/datasheet rules, USB waiver, via exception, fuse and ME6118 entries.
- `easyeda-official-skill-workflow/RUNBOOK.md`: added §7.1 gate checklist, official skill checkers, engine/45° rule and Gate D API prerequisites.
- GLM 5.3 review (`GLM53WorkflowReview`) flagged the above contradictions; all items applied before board redo.
