# Agent bootstrap

This repo is a portable skill kit, not an application.

## Default on open

Fast path: read `memory-bank/activeContext.md` and `memory-bank/SESSION.md`. Full Recover order is in `PIPELINE.md` (projectbrief -> activeContext -> SESSION -> master-plan). Read `PIPELINE.md` only when a stage gate is unclear. Read plan artifacts only for the active feature.

## Install in three steps

1. Copy the skill folders you need into your skills directory.
   `./install.sh --target omp|claude|project|all`
2. In the target repo, run `/setup-matt-pocock-skills` once.
3. Initialize `memory-bank/` or copy the plan folder from this repo.

## Non-negotiables

- One stage, one owner, one gate. A stage may write several artifacts.
- Stages 1-3 share one context: Discover, Define, Plan.
- Stage 4 (Build) uses one fresh context per ticket.
- Before compaction, write `memory-bank/activeContext.md`.
- End every session with a SESSION entry whose `Verified` field names a command and result.
- No unqualified `done`. Name the check and its output.
- Review a change by its artifact: the command output, the failing-then-passing test names, or a
  before/after capture. "It works now" is not evidence.
- The second time a review comment repeats, it becomes a check (test, script, type) in the same
  change, not another note.

## Route

| Situation | Flow |
|---|---|
| One context, closes today | `single-session.md` |
| Many tickets or sessions | `multi-session.md` |
| Too foggy to scope | `grilling` -> `to-spec` -> main flow; install `wayfinder` separately for a multi-session decision map |
| Incoming bug or request | `triage` -> `implement` |

## Boundaries

- Do not edit skill folders in place; refresh them as a snapshot.
- Do not create a second memory bank for the same repo.
- Do not push to a remote without Wed's confirmation.
- Keep discovery, research, plans, specs, tickets, risks, verification and TDD cards under `memory-bank/plans/`.
