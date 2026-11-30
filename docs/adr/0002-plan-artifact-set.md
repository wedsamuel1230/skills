# ADR 0002: Plan artifact set

**Status:** Accepted (2026-11-30)

## Context

The first plan layer held a spec, tickets, a plan and a TDD card. It had no record of research, unknowns, risks or acceptance evidence. Findings lived in chat, and "done" had no requirement-to-check chain.

## Decision

A feature folder under `memory-bank/plans/<date>-<feature>/` carries:

- `discovery.md`: problem, users, constraints, unknowns with owners, research questions, alternatives, decision log.
- `research/<topic>-<date>.md`: cited findings; every claim has a URL or `[INFERENCE]`.
- `spec.md`: problem, solution, user stories, decisions, testing decisions, out of scope.
- `tickets.md`: vertical slices with blocking edges and acceptance criteria.
- `plan.md`: ordered implementation tasks and checks.
- `principles.md`: the constitution every later stage is evaluated against.
- `risks.md`: RAID-lite with detection and owner.
- `verification.md`: requirement, ticket, check, evidence, status.
- `features.json`: machine-readable `passes` flags.
- `tdd.md`: the test-first card.

The always-on memory bank stays four files. These artifacts load on demand.

## Consequences

- Research and risk are first-class, not prose asides.
- "Done" is auditable through `verification.md` and `features.json`.
- The feature folder is larger; it must stay on demand to protect context economy.
- Templates must not be copied blindly; empty sections are removed.

## Links

- `PIPELINE.md`
- `memory-bank/plans/2026-11-30-skill-pipeline/spec.md`
- `memory-bank/plans/2026-11-30-skill-pipeline/verification.md`
- Anthropic long-running agents: <https://www.anthropic.com/research/effective-harnesses-for-long-running-agents>
- ArchDocs design doc guide: <https://archdocs.io/blog/how-to-write-a-software-design-doc>
