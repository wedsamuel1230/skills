# Agent bootstrap

This repo uses the `skills` pipeline. Read `PIPELINE.md` for the stages.

## Default on open

Fast path: read `memory-bank/activeContext.md` and `memory-bank/SESSION.md`. Full Recover: projectbrief -> activeContext -> SESSION -> master-plan.

Read plan artifacts only for the active feature.

## Commands

If `.opencode/commands/` or `.claude/commands/` exists, use `/pipeline`, `/recover`, `/discover`, `/define`, `/plan`, `/build`, `/verify`, `/converge`, `/learn`.

## Non-negotiables

- One stage, one owner, one gate.
- Stages 1-3 share one context: Discover, Define, Plan.
- Build uses one fresh context per ticket.
- Before compaction, write `memory-bank/activeContext.md`.
- End with a SESSION entry whose `Verified` names a command and result.
- Plans, specs, tickets, risks and verification live in `memory-bank/plans/<feature>/`.
- No push or publication without the owner's confirmation.

## Plan templates

Copy `templates/` into `memory-bank/plans/<feature>/` and fill only the files the work needs.
