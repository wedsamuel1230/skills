# Rating: engineering skill pipeline

**Date:** 2026-11-30
**Primary method:** fresh plain agents with no prior context. Each chose its own criteria, scored the repo, then compared with the written ratings.
**Headline:** **73 / 100 (B)** after fixes. Two earlier plain agents scored 68 and 70 on the pre-fix tree.

## Plain-agent results

| Agent | Tree | Score | Strongest | Weakest |
|---|---|---|---|---|
| PlainRateA | pre-fix | 68 | System shape: stages, gates, four-file bank | Gates passed a blank discovery artifact; SESSION said Complete with F6 open |
| PlainRateB | pre-fix | 70 | Operational pipeline and continuity mechanics | Fresh clone verify failed; structural checks; portability and licence friction |
| PlainRateC | post-fix | 73 | Authentic snapshot; real mutation-sensitive sensor; low ceremony | Install payload incomplete; pending gate did not fail the build; stale evidence |

The spread is 5 points. That is the honest uncertainty of a judgement-based score.

## PlainRateC criteria

| Criterion | Weight | Score |
|---|---|---|
| Workflow coherence | 15 | 12 |
| Distribution and installability | 20 | 13 |
| Skill quality and provenance | 15 | 12 |
| Verification and evidence integrity | 20 | 14 |
| Context economy | 10 | 8 |
| Continuity and memory bank | 10 | 7 |
| Documentation honesty and maintainability | 10 | 7 |
| **Total** | **100** | **73** |

What it ran: `./scripts/verify.sh` -> 38/0; a fresh `git archive` copy -> 38/0; a mutation (delete ADR 0003) -> 37/1 with exit 1; temp-HOME install -> 18 skills + 9 commands; a diff against `~/.omp/agent/skills` -> 17/18 byte-identical.

## What the plain agents changed

- Tracked `memory-bank/archive/.gitkeep`, so a fresh checkout validates.
- Added `install.sh --commands`, so Claude Code and project-local agents get the pipeline commands too.
- Added `LICENSE`, `NOTICE.md` and `memory-bank-management/LICENSE`.
- Made `features.json` gates executable and fail-closed.
- Added a temp-HOME install check, unique-URL count and template-header scan.
- Added blank `templates/`; README no longer tells a consumer to copy this repo's completed plan.
- Replaced absolute paths with relative paths and defined `Wed` as the owner role.

## Remaining gaps after 73

1. **Install payload.** The skills and commands install, but `PIPELINE.md`, the playbooks and `templates/` need a copy step. A `--payload` flag would close it.
2. **Pending gates.** `verify.sh` now fails on `passes:false`; the repo must keep F6/F8 green or the build is red.
3. **Behavioural evaluation.** `verify.sh` checks structure. No eval proves each stage skill triggers on the right prompt.
4. **Converge as a gate.** `/converge` exists; Verify does not require it yet.
5. **Distribution.** Zip and git only; no plugin manifest or marketplace.

## Structured rubric (appendix)

An earlier verifier scored the method with `agent-method-rating` on a six-dimension rubric.

| Context | Scores (decision, verification, context, reuse, evidence, maintenance) | Total | Grade |
|---|---|---|---|
| Single-session | 4,4,4,4,3,3 | 74 | B |
| Multi-session | 5,4,4,4,3,2 | 76 | B |

This scores the **method**, not the shipped repo. It predates the plain-agent fixes. The plain-agent score is the headline because it measures the deliverable a consumer receives.

## Path to A and S

| Priority | Action | Dimension |
|---|---|---|
| P0 | Add `install.sh --payload` for `PIPELINE.md`, playbooks and `templates/` | Distribution, reuse |
| P0 | Keep every `features.json` gate green in CI; no pending pass | Evidence |
| P1 | Add skill-behaviour evals: does each stage skill trigger on a matching prompt? | Verification |
| P1 | Make `/converge` a required Verify step | Verification |
| P2 | Add a plugin manifest and one-line install | Reuse, adoption |
| P2 | Add optional `systemPatterns.md` and `techContext.md` | Continuity |

[INFERENCE] With P0 and P1, the plain-agent score should reach the high 70s or low 80s. That is a projection, not a measurement.

**S grade** is not a higher self-score. It requires: 92+ from a fresh agent; five consecutive sessions with zero skipped verification rows; CI green for 30 days; one-command install verified on two harnesses by another agent; one ticket completed by another agent without help; and skill-behaviour evals passing.

## Sources

- Plain-agent transcripts: `memory-bank/plans/2026-11-30-skill-pipeline/research/plain-agent-ratings-2026-11-30.md`
- Evidence pack: `RATING-EVIDENCE.md`
- Grade path: `memory-bank/plans/2026-11-30-skill-pipeline/research/grade-a-2026-11-30.md`
- Open-source comparison: `memory-bank/plans/2026-11-30-skill-pipeline/research/open-source-comparison-2026-11-30.md`
