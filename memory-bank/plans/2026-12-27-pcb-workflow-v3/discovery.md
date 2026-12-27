# Discovery

**Feature:** PCB workflow v3 — gate-enforced EasyEDA workflow
**Date:** 2026-12-27
**Owner:** Wed
**Status:** Discover complete — spec/tickets/plan written; implementation verified under W1–W5

Gate: decision frontier empty, every research question answered or parked, Wed confirms shared understanding.

## Problem

The v2 workflow already encodes layout numbers and several gates, but the 2026-12-27 ESP32-S31 remake showed that **a principle without a measurable gate is not followed**:

- Rules with a named component/value/pin (GPIO36 R8, F1 fuse, USB pair routing, decoupling near module) were fixed.
- Systematic rules without a pre-work rule table + delivery measurement (schematic layout, label collision, title-block clearance, board antenna keepout verification, stitching vias, button ergonomics, strapping distance proof) were missed.
- Whole-board single-pass work had no ticket fail-stop; generator and checker were the same context; visual review was mistaken for data readback (e.g. reading pour net by colour).
- Current `evals/eval-pcb-numbers.sh` still asserts an obsolete 15 mm decoupling limit and fails (29 passed, 1 failed), so the old machine gate does not even match v2.

Goal: change the workflow itself so the next board and next model fail closed on these classes before fabrication — not just add notes.

## Users

- Wed: owner/operator, decides priority and waiver policy.
- Any agent (EasyEDA CLI workflow) implementing a schematic or PCB from the workflow docs and templates.
- Independent blind reviewer who sees requirements + artifacts + evidence, never the generator's rationale.

## Constraints

- Do not edit curated skill snapshots in place; update workflow docs, numbers, runbook, command and evals. Templates are new artifacts only where they reduce ambiguity.
- Every rule must have an artifact, a measurable method, and a fail condition.
- API names are only mandated after `eep doc api` verification; otherwise mark `[UNVERIFIED]` and name a fallback method (Gerber export + geometric scan / screenshot).
- Board-specific data (ESP32-S31 strapping pin numbers, antenna keepout dimensions) must be derived from the module datasheet at Gate A, not hardcoded as global rules; the S31 values stay as an example.
- The workflow's numeric thresholds are starting values pending first real measurement; vendor/IPC constants keep exact checks.
- No publication, deployment, push or commit to a remote without Wed's confirmation.
- ego(lite) is an authenticated browser, not a search engine; it is not installed. Use it only if a key source is login-only; for this public-source research use Keenable + Parallel MCP.

## Current state

- `docs/easyeda-workflow.md` (untracked, v2): Gates A–D, numeric rules, official skill evaluation; no schematic layout gates S1–S6, no stitching-via/button numbers, no ticket fail-stop, no starting-value/unverified convention.
- `docs/pcb-design-guardrails.md` (untracked, v2): §0.1 gates + numeric rules; §7 evidence checklist; old sections retained as background. No §0.2 schematic gates; no stitching/button rules; no recurrence→machine-check rule.
- `docs/pcb-numbers.json` (untracked, v2): includes decoupling, strapping, USB, pour and routing thresholds; no `schematic_gates_v3`, `stitching_vias`, `buttons`, status metadata or `unverified` list; hardcoded S31 strapping list.
- `easyeda-official-skill-workflow/RUNBOOK.md` §7.1: Gate A–D summary; no S1–S6/T1–T8 one-at-a-time ticket model.
- `.opencode/commands/easyeda.md`: points to workflow docs but no ticket/gate reminder.
- `evals/eval-pcb-numbers.sh`: baseline 29 passed, 1 failed (`decoupling cap-to-pin max 15 mm` stale after v2 changed max to 5 mm); mostly exact-match tests of starting thresholds, which blocks required recalibration.
- `easyeda-official-skill-workflow/design/tickets.md`: filled example for old 3V3 LDO board, not a generic S/T ticket template.
- GLM 5.3 review (`agent://WorkflowGlmReview`, glm-5.3 low, 46 s) verdict: layout/numeric side largely covered; schematic layout, stitching, buttons, ticket fail-stop and starting-value/unverified disciplines missing or ambiguous; `eval` enforces the opposite of the starting-values rule.

## Settled decisions (grilling round 1, 2026-12-27)

| Decision | Wed's answer |
|---|---|
| Scope | **All four**: systematic layout rules, schematic readability/zones, ticket + gate enforcement, automation hooks |
| Architecture | **Extend existing** workflow docs + `pcb-numbers.json` + eval + runbook + command + templates; no parallel source of truth |
| Threshold governance | **Starting values**: Gate A per-board override allowed with recorded reason; eval validates schema/range; exact only for vendor/IPC constants |
| Ticket model | **Mandatory adaptive**: S1–S6 / T1–T8, one at a time, named evidence, fail-stop; small boards may combine only with recorded rationale |
| Visual QA | **Mixed**: deterministic check where API/script verified; otherwise explicit screenshot/vision counts + independent blind review |
| Delivery | **Implement now** after research, verify, write Learn record |
| ego(lite) | Use only for login-only sources; not needed for public research now |

## Unknowns and research questions

| # | Question | Owner | Status |
|---|---|---|---|
| 1 | What schematic layout/QA rules and deterministic checks are evidence-backed? | agent `ResearchSchematicQA` | answered: `research/schematic-layout-and-qa.md` |
| 2 | What are sound stitching-via rules and does "no via under USB pair" hold? | agent `ResearchStitchingVias` | answered: `research/stitching-vias-and-return-path.md` |
| 3 | What exact antenna keepout/RF layout rules exist for ESP32-S3/S31? | agent `ResearchAntennaKeepout` | answered: `research/antenna-keepout-and-rf-layout.md` |
| 4 | Are button same-edge/≤30 mm/≤5 mm rules evidence-backed or heuristics? | agent `ResearchButtonErgonomics` | answered: `research/button-ergonomics-and-placement.md` |
| 5 | What are authoritative USB2 FS/2-layer skew, via and impedance rules? | agent `ResearchUsb2DiffPairs` | answered: `research/usb2-differential-pairs-2layer.md` |
| 6 | Which EDA/API checks and ticket automation are feasible today? | agent `ResearchGateAutomation` | answered: `research/gate-automation-and-easyeda-apis.md` |
| 7 | What evidence supports checklist/gate/fail-stop enforcement? | agent `ResearchWorkflowGates` | answered: `research/workflow-gates-and-process.md` |

## Desk-research plan

Seven parallel research agents use Keenable MCP (`mcp__keenable_search_web_pages`, `fetch_page_content`) and Parallel MCP (`mcp__parallel_web_search`, `web_fetch`), prefer primary sources, and write one cited note per question under `research/`. Findings that conflict with the feedback are reported to Wed before adopting; facts are researched, decisions stay with Wed.

## Artifacts to update after research

- `docs/easyeda-workflow.md`: v3 schematic S1–S6 gates, expanded Gate B/C/D, ticket model, starting-value/unverified conventions.
- `docs/pcb-design-guardrails.md`: §0.2 schematic gates, stitching/button/keepout rules, evidence additions, recurrence rule.
- `docs/pcb-numbers.json`: `schematic_gates_v3`, `stitching_vias`, `buttons`, `workflow_v3`/status metadata, `unverified`, generic strapping example.
- `easyeda-official-skill-workflow/RUNBOOK.md`: S1–S6/T1–T8 ticket execution + fail-stop + gate checklist.
- `.opencode/commands/easyeda.md`: command reminder for ticket/gate sequence.
- `easyeda-official-skill-workflow/templates/`: generic S/T ticket template (and rules/evidence template where needed).
- `evals/eval-pcb-numbers.sh`: fix stale 15 mm check; schema/range checks for new sections; text checks for gate conventions.
- This plan: `spec.md`, `tickets.md`, `verification.md`, `features.json`, `convergence.md`.
