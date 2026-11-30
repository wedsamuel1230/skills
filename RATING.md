# Rating: engineering skill pipeline

**Date:** 2026-11-30
**Primary method:** fresh plain agents with no prior context. Each chose its own criteria, scored the repo, then compared with the written ratings.
**Headline:** **76 / 100 (B)** from the latest plain agent. The seven plain-agent scores are 68, 70, 71, 72, 73, 75 and 76 as the tree improved.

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

The spread is 7 points. The latest score is the headline; earlier scores show which fix moved it.

## Latest criteria (PlainRateF)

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
| **Total** | **100** | **75** |

What it ran: `verify.sh` 54/54; fresh `git archive` 54/54; blank `discovery.md` -> 52/2 exit 1; delete ADR -> 53/1 exit 1; payload bank, eval and feature gate pass.

## What changed after 75

- Removed the tautological F6/F12 machine gates; review and behavioural evidence are manual rows now.
- Added a rerunnable `evals/eval-behaviour.sh`; the live run scored **10/10** after fixing a biased Discover prompt.
- Payload ships its own README, MANIFEST, LICENSE, NOTICE, local skills and a valid bank.
- `verify.sh` accepts the payload only when the bank validates, the eval passes and a sample feature gate passes.
- Added substantive-artifact gate F11; a blank discovery or verification now fails.
- Added `Makefile` targets and a per-ticket acceptance step in `/build`.

## Remaining gaps to A

1. **Skill efficacy.** The evals prove command routing, not that a skill improves an outcome. No task-level A/B eval exists.
2. **CI execution.** The workflow exists but has not run on a remote; local `verify.sh` is the evidence.
3. **Dependency weight.** Bank validation needs `uv` and network access on a fresh machine.
4. **Skill integration.** `writing-plans` is optional but depends on unbundled `superpowers:*` skills.
5. **Gate realism.** Some principles and risks checks remain prose; only the mechanical ones run.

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
