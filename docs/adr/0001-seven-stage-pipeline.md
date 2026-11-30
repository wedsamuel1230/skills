# ADR 0001: Seven-stage pipeline

**Status:** Accepted (2026-11-30)

## Context

The first pipeline used bespoke names: memory load, grill, spec, tickets, implement, review, memory write-back. Those names do not match established software-engineering phases, so readers had to learn a private vocabulary. Discovery also stopped at the interview: no stage owned desk research.

## Decision

Use seven stages: Recover, Discover, Define, Plan, Build, Verify, Learn.

- **Recover**: read the memory bank and resume.
- **Discover**: grill the decision frontier, then research primary sources; write `discovery.md` and `research/`.
- **Define**: synthesize the spec and confirm test seams.
- **Plan**: cut tracer tickets with blocking edges.
- **Build**: implement one ticket per fresh context with TDD.
- **Verify**: two-axis review plus an acceptance audit against `verification.md`.
- **Learn**: write SESSION, logs and lessons.

Older artifacts keep a mapping line in `PIPELINE.md`.

## Consequences

- Readers can map the flow to BMAD and Spec Kit vocabulary.
- Discover now owns research and citation, not just the interview.
- Verify now owns acceptance evidence, not just code review.
- Every old artifact needs a one-line mapping; no silent rename.

## Links

- `PIPELINE.md`
- `memory-bank/plans/2026-11-30-skill-pipeline/research/agent-viability-2026-11-30.md`
- BMAD: <https://docs.bmad-method.org/start/how-bmad-works/>
- Spec Kit: <https://github.github.com/spec-kit/reference/agentic-sdd.html>
