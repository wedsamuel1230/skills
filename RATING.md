# Rating: engineering skill pipeline

**Date:** 2026-11-30 (historical baseline); **2026-12-22 update**
**Primary method:** fresh plain agents with no prior context. Each chose its own criteria, scored the repo, then compared with the written ratings.
**Headline:** **76 / 100 (B)** from the latest plain agent, agent G. The seven plain-agent scores are 68, 70, 71, 72, 73, 75 and 76 as the tree improved. The criteria table below belongs to agent F's **PlainRateF = 75**, not to the 76 headline.

> **2026-12-22 note.** The mega-improvement (T01-T09) has been built: cross-platform stdlib installer/verify scripts, pinned provenance and reviewed sync PRs, 17-skill trigger/outcome evals with description overrides, optional `writing-plans`, `RULES.md`, the verification-skill generator and the Learn ladder. No new score is claimed here. A fresh plain-agent rating is pending, and the live paid eval run remains parked.

## Plain-agent results

| Agent | Tree | Score | Main finding |
|---|---|---|---|
| A | pre-fix | 68 | Gates passed a blank discovery artifact |
| B | pre-fix | 70 | Fresh clone verify failed; structural checks |
| C | post-payload | 73 | Payload incomplete; pending gate did not fail |
| D | portable verify | 71 | Verify not portable; three artifact homes |
| E | consumer path | 72 | Payload bank broken; blank artifacts passed |
| F | behavioural evidence | 75 | F6/F12 were tautological; self-rating stale |
| G | payload safety | 76 | Payload clobbered existing files; clone lost plans; evals routing-only |

The spread is 8 points (76 - 68). The latest plain-agent score, **76 from agent G**, is the headline; earlier scores show which fix moved it.

## Latest criteria (PlainRateF = 75, agent F)

This table is agent F's criteria breakdown. Its scores sum to **75** (13+11+15+12+8+7+7+2), not the 76 headline, which is agent G's overall score without this criteria table.

| Criterion | Weight | Score |
|---|---|---|
| Workflow architecture and artifact model | 15 | 13 |
| Install and distribution | 15 | 11 |
| Verification and evidence integrity | 20 | 15 |
| Skill quality and provenance | 15 | 12 |
| Context economy | 10 | 8 |
| Continuity and memory bank | 10 | 7 |
| Documentation honesty and maintainability | 10 | 7 |
| Eval realism | 5 | 2 |
| **Total (PlainRateF)** | **100** | **75** |

What agent F ran: `verify.sh` 54/54; fresh `git archive` 54/54; blank `discovery.md` -> 52/2 exit 1; delete ADR -> 53/1 exit 1; payload bank, eval and feature gate pass.

## What changed after 75

- Removed the tautological F6/F12 machine gates; review and behavioural evidence are manual rows now.
- Added a rerunnable `evals/eval-behaviour.sh`; the live run scored **10/10** after fixing a biased Discover prompt.
- Payload ships its own README, MANIFEST, LICENSE, NOTICE, local skills and a valid bank.
- `verify.sh` accepts the payload only when the bank validates, the eval passes and a sample feature gate passes.
- Added substantive-artifact gate F11; a blank discovery or verification now fails.
- Added `Makefile` targets and a per-ticket acceptance step in `/build`.

## Remaining gaps to A

1. **Skill efficacy.** The evals prove command routing, not that a skill improves an outcome. No task-level A/B eval exists.
2. **Dependency weight.** Bank validation needs `uv` and network access on a fresh machine.
3. **Skill integration.** `writing-plans` is optional but depends on unbundled `superpowers:*` skills.
4. **Gate realism.** Some principles and risks checks remain prose; only the mechanical ones run.

The 2026-12-22 mega-improvement addresses the mechanisms behind gaps 2 and 3 (stdlib bank validation; `writing-plans` moved to `optional/`) and adds static/outcome evals for all 17 skills, but gap 1's task-level A/B outcome run remains parked and gap 4 still needs review. No score is raised until a fresh plain-agent rating.

## Structured rubric (appendix)

An earlier verifier scored the method with `agent-method-rating` on six dimensions.

| Context | Scores (decision, verification, context, reuse, evidence, maintenance) | Total | Grade |
|---|---|---|---|
| Single-session | 4,4,4,4,3,3 | 74 | B |
| Multi-session | 5,4,4,4,3,2 | 76 | B |

This scores the method, not the shipped deliverable. The plain-agent score is the headline.

## Path to A and S

| Priority | Action | Dimension |
|---|---|---|
| P0 | Add task-level A/B evals: does a skill improve an outcome? | Verification |
| P0 | Run CI on a real remote and keep it green for 30 days | Evidence |
| P1 | Remove `writing-plans` or bundle its Superpowers dependencies | Skill integration |
| P1 | Remove the `uv`/network dependency from bank validation | Continuity |
| P2 | Execute the remaining principles and risks checks | Evidence |
| P2 | Add a pre-commit hook that runs `verify.sh` | Maintenance |

[INFERENCE] Closing P0 and P1 should put the plain-agent score in the mid-80s. It is a projection, not a measurement.

**S grade** is not a higher self-score. It requires: 92+ from a fresh agent; five consecutive sessions with zero skipped verification rows; CI green for 30 days; one-command install verified on two harnesses by another agent; one ticket completed by another agent without help; and the behavioural eval passing on a pinned harness.

## Sources

- Plain-agent evidence: `memory-bank/plans/2026-11-30-skill-pipeline/research/plain-agent-ratings-2026-11-30.md`
- Evidence pack: `RATING-EVIDENCE.md`
- Behavioural eval: `evals/results-live-2026-11-30.md`
- Grade path: `memory-bank/plans/2026-11-30-skill-pipeline/research/grade-a-2026-11-30.md`
- Open-source comparison: `memory-bank/plans/2026-11-30-skill-pipeline/research/open-source-comparison-2026-11-30.md`
- Current improvement: `memory-bank/plans/2026-12-22-mega-improvement/`
