# Discovery

**Feature:** skills-kit
**Date:** 2026-11-30
**Owner:** Wed

Gate: frontier empty, research questions answered or parked.

## Problem

Wed's engineering workflow was spread across skills, memory-bank rules and past sessions. Another AI could not tell which skills to install, which stage to run, where plans live, or how single-session work differs from multi-session work.

## Users

- Wed: owner and operator.
- Another AI or machine: installs the kit and runs one ticket.

## Constraints

- Must work on omp, Claude Code and project-local agents.
- Skills are snapshots; no upstream edits.
- The always-on context stays four files.
- A private remote needs a second confirmation.

## Current state

The repo has 18 skill folders, one pipeline, two playbooks, an install script, slash commands, a memory bank and plan artifacts. The first commit is `1c7fbd6`.

## Unknowns and research questions

| # | Question | Owner | Status |
|---|---|---|---|
| 1 | Which files make a plan layer viable across sessions? | Wed | answered: `research/agent-viability-2026-11-30.md` |
| 2 | What should the stages be called? | Wed | answered: ADR 0001 |
| 3 | How does this compare with open-source skill repos? | Wed | answered: `research/open-source-comparison-2026-11-30.md` |
| 4 | What raises the rating from B to A? | Wed | answered: `research/grade-a-2026-11-30.md` |

## Desk-research plan

Read primary sources only: official docs, specs and repo READMEs. Write one note per question under `research/`, with a URL per claim. Mark guesses `[INFERENCE]`.

## Alternatives considered

- Adopt Spec Kit or BMAD wholesale. Rejected: it replaces the process and adds ceremony a solo developer will not run.
- Keep the ad hoc prompt set. Rejected: decisions die with the session and no artifact survives compaction.
- Adopt the small kit. Chosen: composable skills, a four-file bank, and a thin pipeline with one deterministic sensor.

## Decision log

| Date | Decision | Reason | Where recorded |
|---|---|---|---|
| 2026-11-30 | Seven stages: Recover, Discover, Define, Plan, Build, Verify, Learn | Matches established method vocabulary and adds research | ADR 0001 |
| 2026-11-30 | Plan artifacts live under `memory-bank/plans/` | Keeps the always-on set small | ADR 0002 |
| 2026-11-30 | Evidence links a commit and a command | A dated claim without output is decoration | ADR 0003 |
| 2026-11-30 | 18 bundled skills | Covers the flow plus its dependencies | `MANIFEST.md` |

## Exit checklist

- [x] Every unknown is answered or parked with an owner.
- [x] Findings cite primary sources in `research/`.
- [x] Decisions are written down, not chat-only.
- [x] Wed confirms shared understanding.
