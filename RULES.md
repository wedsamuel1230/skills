# Rules (always-on hard rules)

These rules load in every session and subagent context. `PIPELINE.md` holds stage procedure; `.opencode/commands/` holds stage commands.

## Stages and gates
- One stage, one owner, one gate. A stage may write several artifacts.
- Artifacts live under `memory-bank/plans/<date>-<feature>/`. Stages 1-3 (Discover, Define, Plan) share one context.
- Read `memory-bank/activeContext.md` and `memory-bank/SESSION-INDEX.md` on open, then only the latest `SESSION.md` entry. Write `activeContext.md` before compaction.
- Build uses one fresh context per ticket.
- Verify requires a fresh-context reviewer against an exact commit SHA plus an acceptance audit. Never use self-review as sole evidence.
- Gates fail closed. Never flip a status or delete/edit a check to make it pass. Never say done without naming the check and its result.
- Parked live questions stay parked; never claim them verified.

## Playbooks and context
- Before following a playbook, copy its steps verbatim into the todo tool.
- Record every omitted step as `Skipped in <harness>: <step>. <reason>.`

## Install and supply chain
- Installs are copy-only. Never use `npx`/`skills.sh` or run skill-provided install or bootstrap scripts.
- Root skill folders are upstream snapshots; never edit them in place. Local descriptions change only through `overrides/descriptions.json`.
- Do not push to a remote without Wed's confirmation.

## Learn and memory
- Correction ladder: architecture -> types -> lint -> test -> docs. Add the durable check at the layer that catches the bug.
- Every new check must fail on the old bug before the fix lands.
- Prune stale notes: mark stale with date and reason or move to `memory-bank/archive/`; `activeContext.md` is the single current state.
- Record durable decisions as `Decision / Rejected / Why`. Run `retro` for environment changes.
