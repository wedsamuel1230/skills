# Tickets — PCB workflow v3

**Feature:** PCB workflow v3
**Date:** 2026-12-27
**Mode:** multi-session, fail-stop, WIP=1 on the shared docs/eval chain
**Gate:** Wed approved scope + implementation on 2026-12-27 via grilling round 1. Graph accepted.
**Execution rule:** one ticket at a time; named evidence file before next ticket; fail stops line; small-board combination rule applies to future boards, not to this workflow change.

Tickets are vertical slices through the rule/gate change. W1–W4 may be verified independently; W5 closes verification + Learn.

| Ticket | Title | Blocked by | Writes | Acceptance | Evidence |
|---|---|---|---|---|---|
| **W1** | Rules, numbers, templates | — | `docs/pcb-numbers.json`, `easyeda-official-skill-workflow/templates/RULES.md`, `templates/tickets.md` | JSON parses and contains `workflow_v3`, `schematic_gates_v3`, `stitching_vias`, `buttons`, `debug_test_points`, `antenna_keepout` and updated USB2 fields; templates define Gate A table and S1–S6/T1–T8 ticket contract | `evidence/w1-*.txt` or eval output |
| **W2** | Workflow + guardrails docs | W1 (number keys) | `docs/easyeda-workflow.md`, `docs/pcb-design-guardrails.md` | v3 gates, S1–S6, stitching/antenna/buttons/USB clarifications, ticket fail-stop, starting-value/unverified/provenance rules present; no contradiction with JSON | `evidence/w2-*.txt` (grep/eval) |
| **W3** | Runbook + `/easyeda` command | W1, W2 | `easyeda-official-skill-workflow/RUNBOOK.md`, `.opencode/commands/easyeda.md` | Runbook §7/§7.1 references S1–S6/T1–T8, named evidence, fail-stop, templates, new numbers; command reminds the sequence and unverified convention | `evidence/w3-*.txt` |
| **W4** | Machine eval | W1–W3 | `evals/eval-pcb-numbers.sh` | remove stale 15 mm expectation; add schema/range/text/template checks; `./evals/eval-pcb-numbers.sh` exits 0 | `evidence/w4-eval.txt` |
| **W5** | Verify, converge, Learn | W1–W4 | `memory-bank/plans/2026-12-27-pcb-workflow-v3/verification.md`, `features.json`, `convergence.md`, `memory-bank/SESSION.md`, `activeContext.md`, `memory-bank/logs/2026-12-27.md` | GLM 5.3 recheck of finished artifacts; `verify-feature.sh` passes; `./scripts/verify.sh` passes; evidence recorded; next action written | `evidence/w5-*.txt`, `memory-bank/logs/2026-12-27.md` |

## W1 implementation notes

- Add status metadata and generic strapping policy; keep ESP32-S31 values only as example.
- Add exact research-backed corrections: antenna keepout source is module datasheet + hardware design guidelines; S31 unlabelled margin open; S3/S31 example only.
- Add templates (Gate A rules table, S/T ticket contract) to make next-board execution repeatable.

## W2 implementation notes

- In guardrails: add §0.2 schematic gates S1–S6; expand §0.1 Gate B/C/D and numeric bullets for stitching, antenna, buttons, debug/test, USB2; add starting-value / unverified / recurrence / fail-stop rules; update §7 evidence checklist.
- In workflow: update gate table + numeric rules, add v3 section; point to templates and research notes.
- Preserve older sections as background where marked; no silent deletion of existing provenance.

## W3 implementation notes

- Runbook §7: ticket-first process, S1–S6 before T1–T8, evidence naming, fail-stop; replace hardcoded S31-only rules with datasheet + example distinction where appropriate.
- §7.1: checklist grouped by Gates A–D with v3 numbers.
- Command file: add ticket/gate reminder and UNVERIFIED convention; keep command concise.

## W4 implementation notes

- Fix stale test (`decoupling cap-to-pin max 15 mm`) and make provisional thresholds presence/range checks.
- Keep exact checks for JLCPCB/IPC/MLCC/USB-spec constants.
- Add schema + text + template checks; make failure messages specific.
- Do not delete a check to make it pass; add reason in commit/session record.

## W5 implementation notes

- Re-run eval and full verify after last edit; record outputs.
- Fresh GLM 5.3 recheck; apply real findings and re-run.
- Write convergence/verification/features; append SESSION and activeContext; append daily log.
- Do not claim completion until all acceptance rows have evidence.
