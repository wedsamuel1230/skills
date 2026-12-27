# Plan — PCB workflow v3

**Feature:** PCB workflow v3
**Date:** 2026-12-27

## Route

- Mode: multi-session artifacts (multiple tickets/layers), executed with WIP=1 over shared docs/eval; research already ran in seven fresh agents, GLM review in a separate agent.
- Stage 0 Recover: done (AGENTS, activeContext, SESSION, PIPELINE read).
- Stage 1 Discover: done after seven research notes + grilling; `discovery.md` records frontier.
- Stage 2 Define: `spec.md` written; seams confirmed: eval + `scripts/verify.sh` + GLM recheck.
- Stage 3 Plan: this `tickets.md` graph accepted by Wed's "implement now" answer.
- Stage 4 Build: W1 -> W2 -> W3 -> W4 sequential; W5 verification/Learn.
- Stage 5 Verify: eval, full verify, GLM fresh-context recheck; fix findings.
- Stage 6 Learn: SESSION/activeContext/logs/lessons; plans folder retained as evidence.

## Ticket order and checkpoint

1. W1 JSON + templates — run `jq empty docs/pcb-numbers.json`, template existence.
2. W2 workflow + guardrails docs — grep/reread key sections for contradictions with research.
3. W3 runbook + command — verify links/paths and ticket sequence.
4. W4 eval — run `./evals/eval-pcb-numbers.sh`; must be green; then full suite.
5. W5 verification/Learn — `verify-feature.sh`, `scripts/verify.sh`, GLM recheck, write SESSION/activeContext/logs/convergence.

## Risks and mitigations

| Risk | Mitigation |
|---|---|
| Rule explosion duplicates prose and drifts | Machine values in `pcb-numbers.json`; docs reference numbers; eval checks both; one set of gates |
| Starting values become false absolutes | `workflow_v3` policy; `status` fields; eval ranges; Gate A override with reason |
| Unverified API becomes a false gate | `[UNVERIFIED]` convention; fallbacks named; do not hardcode unverified API as required command |
| Prior uncommitted docs conflict | Read files first; edit only targeted sections; preserve provenance; run full verify |
| Memory bank validation fails after new plan/SESSION | Run validator; include today's SESSION entry and required sections |
| Research claims overreach | Cite URLs in notes; mark inference; use exact standards vs heuristics in docs |
| Existing eval failure / regression | Fix stale check; keep verified constants exact; record why test changed |

## Context hygiene

No compaction between Discover and published tickets; activeContext will be updated at end with next action. WIP=1 per shared artifact chain; no parallel edits to same docs.
