# Single-session playbook

Use when the change fits one context window, has no parallel work, and can close today. Do not run the full spec/ticket chain for a one-context change.

Read `RULES.md` first. Read `memory-bank/activeContext.md` and `memory-bank/SESSION-INDEX.md` on open, then only the latest `SESSION.md` entry.

## Flow

0. **Recover** (if the repo has a memory bank)
   - Fast path: read `activeContext.md` and `SESSION-INDEX.md`, then the latest `SESSION.md` entry. Full order is in `PIPELINE.md`.
   - Resume from the recovery instructions in `activeContext.md`.

1. **Discover** (optional, 3-5 questions)
   - Use `grilling` only when the request hides a decision.
   - Write artifacts to `memory-bank/plans/<date>-<feature>/` only when a decision or research needs them. Research from primary sources; every claim carries a URL or `[INFERENCE]`.
   - Write a glossary term or ADR only when the decision is hard to reverse and surprising.
   - Park unresolved live questions with an owner; never claim them verified.

2. **Build**
   - Copy playbook steps verbatim into the todo tool; record any omitted step as `Skipped in <harness>: <step>. <reason>.`
   - Use `tdd` at the highest seam: red, green, refactor.
   - Run the narrow test after each edit; run `python scripts/verify.py` (or the repo's full suite) once at the end.
   - Keep the diff to the requested scope.

3. **Verify**
   - Run `code-review` against the base commit when the change is non-trivial.
   - Require a fresh-context reviewer (for example the omp `reviewer` subagent) against the exact commit SHA; record findings. Self-review is not sole evidence.
   - For multi-step work with `verification.md`, audit acceptance rows. Run `python scripts/verify_feature.py <feature>` when the plan has `features.json`; gates fail closed.
   - For an app with a runtime surface, generate or refresh `verify-<app>` with `python scripts/new_verification_skill.py <app>`. Keep scripted evidence separate from manual human/hardware evidence; label manual checks.
   - Fix findings before claiming done. Do not flip a status without recorded output; parked live questions are not verified evidence.

4. **Learn**
   - Update `activeContext.md` with the next action.
   - Append one SESSION entry: objective, actions, `Verified`, decisions, lessons, status. `Verified` names a command and result, `Manual: <check>`, or `none`; include the commit SHA when committed.
   - Apply the correction ladder `architecture -> types -> lint -> test -> docs`; every new check must fail on the old bug before the fix lands.
   - Prune stale notes: mark stale with date and reason or move to `memory-bank/archive/`; `activeContext.md` stays the single current state.
   - Record durable decisions as `Decision / Rejected / Why`; run `retro` for environment changes.
   - Append `logs/YYYY-MM-DD.md` when detail matters.

## Artifacts

| Artifact | Required? | Path |
|---|---|---|
| SESSION entry | yes | `memory-bank/SESSION.md` |
| Active context | yes | `memory-bank/activeContext.md` |
| Plan | only for multi-step work | `memory-bank/plans/<date>-<feature>/plan.md` |
| Discovery | only if a decision or research hides in the request | `memory-bank/plans/<date>-<feature>/discovery.md` |
| Spec | no | skip |
| Tickets | no | skip |
| Risks / verification | only for multi-step work | `memory-bank/plans/<date>-<feature>/risks.md`, `verification.md` |
| TDD card | when behaviour changes | `memory-bank/plans/<date>-<feature>/tdd.md` |

## Exit checklist

- [ ] The requested behaviour works.
- [ ] The narrow test or command ran after the last edit.
- [ ] The full check suite ran once, if the repo has one.
- [ ] Fresh-context review findings are fixed or recorded.
- [ ] SESSION entry has `Verified` evidence.
- [ ] `activeContext.md` names the next action.

## Stop conditions

Stop and switch to the [multi-session playbook](multi-session.md) when any is true:

- more than one ticket or more than one layer;
- work will not close today;
- a second agent or worktree is needed;
- the context approaches the smart zone before Build starts.
