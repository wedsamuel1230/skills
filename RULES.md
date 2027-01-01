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
- Root skill folders are upstream snapshots; never edit them in place. Local descriptions change only through `overrides/descriptions.json`. The wed-mode pack is local editable copy-first under `packs/wed-mode/`; no auto-update overwrites local changes and no telemetry.
- Do not push to a remote without Wed's confirmation.

## wed-mode decision layer
- Light bootstrap only: read the wed-mode index plus L1/L2/L3 on session start and re-inject after compaction; the full workflow is not mandatory for every task.
- Invocation axis: a user-invoked skill must never call another user-invoked skill; name it and tell Wed to run it. Model-invoked skills may be called by the agent.
- Levels: L1 = build + verify; L2 = grill -> plan -> build + verify; L3 = full pipeline with plan gate. L3 is never downgraded.
- Jev may only advise playbook pick and L1/L2/L3; thresholds are fixed in `packs/wed-mode/skills/jev-decision-gate/` (`noul` 0.7/0.3, `choice` 0.75, `score` confidence 0.65). Low confidence goes to Wed.
- Jev never authorizes install/delete/purchase/login/publish/register/order/push/remote writes; dangerous operations need exact-item Wed confirmation. Secrets never go in Jev state or commits; audit is hash-only.
- Promotion before auto: 20 labelled cases must be measured live (accuracy >= 0.90, p95 <= 2500 ms, avg cost <= $0.0005, no errors) and explicitly approved by Wed, recorded in `docs/agents/wed-config.json` `jev_auto` with `approved_by`, `approved_at` and `evidence`. Missing key is `PENDING`, never mocked. Auto mode is enabled here 2027-01-01 (evidence `evals/results-jev-shadow-2027-01-01.json`) for `playbook_pick` + `level_classify` only: accepted choices may be applied automatically and reported in one line; low confidence still escalates to Wed; L3 is never downgraded; Jev never authorizes dangerous operations; when config is missing/disabled, stay shadow-only.
- Verification claims need fresh command output/evidence; no evidence = BLOCKED/UNVERIFIED. Receipts use USED / IMITATED / UNVERIFIED.
- Two-axis review runs Standards and Spec in parallel; any Critical finding blocks progress. Converge compares spec/plan/tasks/code and gaps become new tasks.

## Learn and memory
- Correction ladder: architecture -> types -> lint -> test -> docs. Add the durable check at the layer that catches the bug.
- Every new check must fail on the old bug before the fix lands. Reflect corrections into regression cases with error, category, rule and catching test (`reflect-wed-skills`).
- Prune stale notes: mark stale with date and reason or move to `memory-bank/archive/`; `activeContext.md` is the single current state. Run weekly `meditate-wed-skills` cleanup on a branch after backup.
- Record durable decisions as `Decision / Rejected / Why`. Run `retro` for environment changes.
