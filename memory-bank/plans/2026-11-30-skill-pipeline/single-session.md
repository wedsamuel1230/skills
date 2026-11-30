# Single-session playbook

Use when the change fits one context window, has no parallel work, and can close today. Do not run the full spec/ticket chain for a one-context change.

## Flow

0. **Recover** (if the repo has a memory bank)
   - Fast path: read `activeContext.md` and `SESSION.md`. Full order is in `PIPELINE.md`.
   - Resume from `activeContext.md` recovery instructions.

1. **Discover** (optional, 3-5 questions)
   - Use `grilling` only when the request hides a decision.
   - Use `discovery.md` only when the request hides a decision or needs desk research; then write findings to `research/` with a URL per claim.
   - Write a glossary term or ADR only when the decision is hard to reverse and surprising.

2. **Build**
   - Use `tdd` at the highest seam.
   - Run the narrow test, then the full suite once at the end.
   - Keep the diff to the requested scope.

3. **Verify**
   - Run `code-review` against the base commit when the change is non-trivial.
   - For multi-step work with a `verification.md`, audit acceptance rows before claiming done.
   - Fix findings before claiming done.

4. **Learn**
   - Update `activeContext.md` with the next action.
   - Append one SESSION entry: objective, actions, `Verified`, decisions, lessons, status.
   - Append `logs/YYYY-MM-DD.md` when the detail matters.

## Artifacts

| Artifact | Required? | Path |
|---|---|---|
| SESSION entry | yes | `memory-bank/SESSION.md` |
| Active context | yes | `memory-bank/activeContext.md` |
| Plan | only for multi-step work | `memory-bank/plans/YYYY-MM-DD-<feature>/plan.md` |
| Discovery | only if a decision or research hides in the request | `memory-bank/plans/.../discovery.md` |
| Spec | no | skip |
| Tickets | no | skip |
| Risks / verification | only for multi-step work | `memory-bank/plans/.../risks.md`, `verification.md` |
| TDD card | when behaviour changes | `memory-bank/plans/.../tdd.md` |

## Exit checklist

- [ ] The requested behaviour works.
- [ ] The narrow test or command ran after the last edit.
- [ ] The full suite ran once, if the repo has one.
- [ ] Verify findings are fixed or recorded.
- [ ] SESSION entry has `Verified` evidence.
- [ ] `activeContext.md` names the next action.

## Stop conditions

Stop and switch to the multi-session playbook when any is true:

- more than one ticket or more than one layer;
- work will not close today;
- a second agent or worktree is needed;
- the context approaches the smart zone before Build starts.
