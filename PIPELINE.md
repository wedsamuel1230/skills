# Pipeline

```text
recover -> discover -> define -> plan -> build -> verify -> learn
```

## Operating principle

One stage, one owner, one gate. A stage may write several artifacts; they live in the repo, so a fresh session resumes without replaying the chat.

## Entry points

The commands live in `.opencode/commands/`: `/pipeline`, `/recover`, `/discover`, `/define`, `/plan`, `/build`, `/verify`, `/converge`, `/learn`.

`/pipeline` chooses single-session or multi-session, then starts at the earliest unfinished stage.

## Stage mapping (old -> new)

Older artifacts use the previous names: Memory load = Recover, Grill = Discover, Spec = Define, Tickets = Plan, Implement = Build, Review = Verify, Memory write-back = Learn.

## Stages

| # | Stage | Lead | Artifact | Gate |
|---|---|---|---|---|
| 0 | Recover | `memory-bank-management` | `activeContext.md` recovery state | Four canonical files read |
| 1 | Discover | `grill-with-docs` | `discovery.md`, findings in `research/`, glossary terms, ADRs | Frontier empty; research questions answered or parked |
| 2 | Define | `to-spec` | Spec, published `ready-for-agent` | Seams confirmed; ambiguity clarified |
| 3 | Plan | `to-tickets` | Vertical slices with blocking edges | Wed approves the graph |
| 4 | Build | `implement` | Integration branch, commits | Frontier empty; suite green |
| 5 | Verify | `code-review` | Findings + acceptance audit against `verification.md` | Findings fixed; criteria proved |
| 6 | Learn | `memory-bank-management` | SESSION, logs, lessons | `Verified` has evidence |

Supporting skills: Discover uses `grilling`, `research`, `domain-modeling`; Define may use `writing-plans`; Build uses `tdd` or `implement-spec`; Learn uses `retro`.

## Stage detail

### 0 Recover

- Fast path: read `activeContext.md` and `SESSION.md`, then resume.
- Full Recover: read `projectbrief.md` -> `activeContext.md` -> `SESSION.md` -> `master-plan.md`.
- If the SESSION index exceeds 20 entries, archive the oldest and keep the latest 10.
- Resume from `activeContext.md`.

### 1 Discover

- Grill first: run the decision frontier in rounds. Facts are the agent's job; decisions are Wed's.
- Then research from primary sources. Do not speculate.
- Write findings to `research/` in the plan folder, one note per question, every claim with a URL; mark guesses `[INFERENCE]`.
- Record unknowns, research questions with owners, alternatives and decisions in `discovery.md`.
- `grill-with-docs` writes glossary terms and ADRs as they settle.
- Do not define until the frontier is empty, research questions are answered or parked with an owner, and Wed confirms shared understanding.

### 2 Define

- Synthesize the conversation and research findings; do not interview again.
- Prefer the highest existing test seam; one seam is ideal.
- Confirm the seams with Wed.
- Publish to the configured tracker with `ready-for-agent`.
- Add `writing-plans` only when an executor needs exact files, signatures and TDD steps.

### 3 Plan

- Cut vertical tracer slices through every layer.
- Each slice is demoable and fits one fresh context.
- Declare blocking edges.
- Publish blockers first.
- Do not triage these tickets; they are already agent-ready.
- Each ticket carries its own acceptance criteria so Build sessions never re-read the chat.

### 4 Build

- Work the frontier: any ticket whose blockers are done.
- One ticket: `implement` with `tdd`, then `code-review`, then commit.
- Whole spec: `implement-spec` on an integration branch, one fresh implementer per ticket.
- Each implementer reads the ticket, not the chat.
- End each session clean: suite green, descriptive commit, progress written to `activeContext.md`.

### 5 Verify

- Two axes. Standards: `code-review` against the diff. Spec: acceptance audit against `verification.md` — every requirement row shows a check and recorded evidence.
- Run `/converge`; require `convergence.md` to say `Status: converged` before calling the work done.
- Run `scripts/verify-feature.sh <feature>`; it executes every `features.json` gate and fails closed.
- Run the full check suite once, at the end.
- Fix findings before claiming done. Flip a status only with recorded command output; never delete a check to make it pass.

### 6 Learn

- Update `activeContext.md` with the next action.
- Append one SESSION entry: objective, actions, `Verified`, decisions, lessons, status.
- Append `logs/YYYY-MM-DD.md` when detail matters.
- Distill 1-3 lessons; run `retro` for environment changes.
- Archive when the SESSION index exceeds 20.

## Context hygiene

- Keep stages 1-3 in one unbroken context until tickets are published.
- Use a fresh context per ticket in stage 4.
- At a phase boundary: continue, `/clear`, `/compact`, subagent or `/handoff`.
- Use `/handoff` only for a new harness, a new directory, a colleague, or a mid-phase fork.
- `pre-compact` is a hard rule: write `activeContext.md` first.

## Concurrency

- `SESSION.md` is append-only. Never rewrite another agent's entry; add a new one.
- `activeContext.md` has one writer at a time. Re-read before writing; if two agents are active, use a worktree.
- One agent owns the bank per session. The other writes a handoff note instead.
- Commit before switching agents, and merge session entries in date order.
- `handoff` is for portability, not continuity. Continuity lives in the bank.

## Artifact map

| Artifact | Path |
|---|---|
| Discovery | `memory-bank/plans/<date>-<feature>/discovery.md` |
| Research note | `memory-bank/plans/<date>-<feature>/research/<topic>-<date>.md` |
| Spec | `memory-bank/plans/<date>-<feature>/spec.md` |
| Tickets | `memory-bank/plans/<date>-<feature>/tickets.md` |
| Plan | `memory-bank/plans/<date>-<feature>/plan.md` |
| Principles | `memory-bank/plans/<date>-<feature>/principles.md` |
| Risks | `memory-bank/plans/<date>-<feature>/risks.md` |
| Verification | `memory-bank/plans/<date>-<feature>/verification.md` |
| Convergence | `memory-bank/plans/<date>-<feature>/convergence.md` |
| Machine gate | `memory-bank/plans/<date>-<feature>/features.json` |
| TDD card | `memory-bank/plans/<date>-<feature>/tdd.md` |
| Session | `memory-bank/SESSION.md` |
| Daily log | `memory-bank/logs/YYYY-MM-DD.md` |

## Anti-patterns

- Discover skipped: the spec invents requirements.
- Research uncited: findings are speculation.
- Plan skipped: Build loses the frontier and repeats work.
- One context for every ticket: context pressure degrades the build.
- Learn skipped: the next session replays the chat.
- Verification without evidence: the score is decoration.
- Rating without evidence: the score is decoration.
