# Pipeline

```text
recover -> discover -> define -> plan -> build -> verify -> learn
```

`RULES.md` is the always-on hard-rule layer. This file is the stage procedure.

## Operating principle

One stage, one owner, one gate. A stage may write several artifacts; they live in the repo, so a fresh session resumes without replaying the chat.

## Playbook-to-todo

The two repo-root playbooks are [single-session.md](single-session.md) and [multi-session.md](multi-session.md).

When a playbook or skill lists steps, copy them verbatim into the todo tool before starting. Never retype or reorder them from memory. If a step is omitted or unsupported, record it verbatim in the todo as:

```text
Skipped in <harness>: <step>. <reason>.
```

## Entry points

The twelve commands live in `.opencode/commands/`: `/pipeline`, `/recover`, `/discover`, `/define`, `/plan`, `/build`, `/verify`, `/converge`, `/learn`, `/setup`, `/easyeda`, `/wed`.

`/setup` configures the repo (tracker, triage labels, domain docs) before the pipeline runs; `setup-wed-skills` writes the single `docs/agents/wed-config.json` used by the wed-mode pack. `/wed` routes through `wed-mode` (principles index, one of 7 verbatim playbooks, L1/L2/L3 classify). `/pipeline` chooses single-session ([single-session.md](single-session.md)) or multi-session ([multi-session.md](multi-session.md)), copies the selected playbook's steps into the todo verbatim, then starts at the earliest unfinished stage.

Light bootstrap injects only the wed-mode index and L1/L2/L3 at session start and after compaction; the full playbook loads only when needed. User-invoked skills never call another user-invoked skill. Jev only advises playbook pick and L1/L2/L3 (shadow pending, auto off), never authorizes dangerous operations, and L3 is never downgraded. Dangerous operations need exact-item Wed confirmation. Verification claims need fresh command output; two-axis Standards/Spec review runs in parallel and Critical blocks; converge gaps become new tasks.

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
| 5 | Verify | `code-review` | Findings, fresh-context review, acceptance audit against `verification.md` | Findings fixed; criteria proved |
| 6 | Learn | `memory-bank-management` | SESSION, logs, lessons, decisions | `Verified` has evidence |

Supporting skills: Discover uses `grilling`, `research`, `domain-modeling`; Define may use `writing-plans`; Build uses `tdd` or `implement-spec`; Learn uses `retro`.

## Stage detail

### 0 Recover

- Fast path: read `activeContext.md` and `SESSION-INDEX.md`, then only the latest `SESSION.md` entry, then resume.
- Full Recover: read `projectbrief.md` -> `activeContext.md` -> `SESSION-INDEX.md` -> latest `SESSION.md` entry -> `master-plan.md`.
- If the SESSION index exceeds 20 entries, archive the oldest and keep the latest 10; keep `SESSION-INDEX.md` current.
- Resume from `activeContext.md`.

### 1 Discover

- Grill first: run the decision frontier in rounds. Facts are the agent's job; decisions are Wed's.
- Then research from primary sources. Do not speculate.
- Write findings to `research/` in the plan folder, one note per question, every claim with a URL; mark guesses `[INFERENCE]`.
- Record unknowns, research questions with owners, alternatives and decisions in `discovery.md`.
- `grill-with-docs` writes glossary terms and ADRs as they settle.
- Do not define until the frontier is empty, research questions are answered or parked with an owner, and Wed confirms shared understanding.
- Parked live questions stay parked with their owner; never claim them verified.

### 2 Define

- Synthesize the conversation and research findings; do not interview again.
- Prefer the highest existing test seam; one seam is ideal.
- Confirm the seams with Wed.
- Publish to the configured tracker with `ready-for-agent`.
- Add `writing-plans` (optional install) only when an executor needs exact files, signatures and TDD steps.

### 3 Plan

- Cut vertical tracer slices through every layer.
- Each slice is demoable and fits one fresh context.
- Declare blocking edges.
- Publish blockers first.
- Do not triage these tickets; they are already agent-ready.
- Each ticket carries its own acceptance criteria so Build sessions never re-read the chat.

### 4 Build

- Work the frontier: any ticket whose blockers are done.
- One ticket: one fresh context, `tdd` first (red, green, refactor), then `code-review`, then commit.
- Whole spec: `implement-spec` on an integration branch, one fresh implementer per ticket.
- Each implementer reads the ticket, not the chat.
- End each session clean: suite green, descriptive commit, progress written to `activeContext.md`.

### 5 Verify

- Two axes. Standards: `code-review` against the diff. Spec: acceptance audit against `verification.md` — every requirement row shows a check and recorded evidence.
- Require a fresh-context reviewer (for example the omp `reviewer` subagent) against an exact commit SHA, and record its findings. Do not use self-review as sole evidence.
- Run `/converge`; require `convergence.md` to say `Status: converged` before calling the work done.
- Run the feature gates cross-platform: `python scripts/verify_feature.py <feature>` (the `scripts/verify-feature.sh` wrapper delegates with the same exit code). It executes every `features.json` gate and fails closed on pending, missing or blank items.
- For projects with a runtime surface, generate or refresh the project-local verification skill with `python scripts/new_verification_skill.py <app>` (`verify-<app>` with Launch, Doctor, Drive, Evidence, Cleanup). Evidence splits scripted checks from human/hardware checks; manual measurements, HIL, oscilloscope and visual checks must be labelled manual and never presented as automated proof.
- Run the full check suite once, at the end.
- Fix findings before claiming done. Flip a status only with recorded command output; never delete or edit a check to make it pass. Parked live questions are not verified evidence.

### 6 Learn

- Update `activeContext.md` with the next action.
- Append one SESSION entry: objective, actions, `Verified`, decisions, lessons, status.
- Append `logs/YYYY-MM-DD.md` when detail matters.
- Apply the correction ladder: architecture -> types -> lint -> test -> docs. Add the durable check at the layer that catches the bug; every new check must fail on the old bug before the fix lands.
- Prune and mark staleness: mark stale notes with date and reason or move them to `memory-bank/archive/`; `activeContext.md` stays the single current state.
- Record durable decisions as `Decision / Rejected / Why`; update glossary terms and ADRs where they live.
- Distill 1-3 lessons; run `retro` for environment changes.
- Archive when the SESSION index exceeds 20.

## Context hygiene

- Copy playbook steps verbatim into the todo; record omitted steps as `Skipped in <harness>: <step>. <reason>.`
- Keep stages 1-3 in one unbroken context until tickets are published.
- Use a fresh context per ticket in stage 4.
- At a phase boundary: continue, `/clear`, `/compact`, subagent or `/handoff`.
- Use `/handoff` only for a new harness, a new directory, a colleague, or a mid-phase fork.
- `pre-compact` is a hard rule: write `activeContext.md` first.
- Read `RULES.md` on open so rules survive resets and subagent spawns.

## Concurrency

- `SESSION.md` is append-only. Never rewrite another agent's entry; add a new one.
- `activeContext.md` has one writer at a time. Re-read before writing; if two agents are active, use a worktree.
- One agent owns the bank per session. The other writes a handoff note instead.
- Commit before switching agents, and merge session entries in date order.
- `handoff` is for portability, not continuity. Continuity lives in the bank.

## Artifact map

| Artifact | Path |
|---|---|
| Hard rules | `RULES.md` |
| Single-session playbook | `single-session.md` |
| Multi-session playbook | `multi-session.md` |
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
| Session index | `memory-bank/SESSION-INDEX.md` |
| Daily log | `memory-bank/logs/YYYY-MM-DD.md` |

## Anti-patterns

- Discover skipped: the spec invents requirements.
- Research uncited: findings are speculation.
- Plan skipped: Build loses the frontier and repeats work.
- One context for every ticket: context pressure degrades the build.
- Playbook steps retyped or omitted silently: steps drift and skips are invisible.
- Learn skipped: the next session replays the chat.
- Verification without evidence: the score is decoration.
- Self-review only: findings inherit the author's blind spots.
- Rating without evidence: the score is decoration.
