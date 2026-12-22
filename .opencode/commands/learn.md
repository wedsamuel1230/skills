---
description: Write the session record, decisions and lessons
---

Read `RULES.md`. Update `activeContext.md` with the next action.

Append one SESSION entry: objective, actions, Verified, decisions, lessons, status.

`Verified` names a command and result, `Manual: <check>`, or `none`. When the work is committed, include the commit SHA.

Append `logs/YYYY-MM-DD.md` when detail matters.

Apply the correction ladder: architecture -> types -> lint -> test -> docs. Add the durable check at the layer that catches the bug; every new check must fail on the old bug before the fix lands.

Prune stale notes: mark stale with date and reason or move to `memory-bank/archive/`; keep `activeContext.md` as the single current state.

Record durable decisions as `Decision / Rejected / Why`; update glossary terms and ADRs.

Extract 1-3 lessons. Run `retro` for environment changes.
