# Generic playbook

Fallback when no specific playbook fits. Do not use generic to avoid a
specific playbook or to bypass L3's plan gate.

## Gates

| Gate | PASS condition | Blocks on |
|---|---|---|
| G0 Scope and acceptance | Request, acceptance criteria and non-goals are written | No testable acceptance criterion |
| G1 How and why | Current state and reasons captured via how -> why with sources | Editing before how and why are recorded |
| G2 Plan | Steps, risks, level and dangerous items identified | Unclear level or unowned dangerous step |
| G3 Execute | Small batches, existing skills reused, confirmations respected | Unauthorized dangerous operation |
| G4 Verify | Fresh receipts against every acceptance criterion | Missing/stale evidence or self-certification |
| G5 Converge and report | Spec/plan/tasks/code gaps become tasks; status reported | Hidden gap or unsupported PASS |

## Owner

- **Wed**: scope, acceptance, priority, dangerous-operation confirmation and
  any scope change.
- **Agent**: how/why explanation, plan, execution, fresh verification and
  reporting.

## Steps (copy verbatim into todo)

1. Restate the request, acceptance criteria and non-goals; ask Wed if acceptance is untestable.
2. Run the router rule how -> why before any edit: explain current architecture and evidenced reasons.
3. Classify the level (L1 build+verify, L2 grill->plan->build->verify, L3 full pipeline + plan gate); never downgrade L3.
4. Write a short plan: steps, affected files/surfaces, checks, risks and any dangerous operations.
5. Reuse existing skills by invocation type; name manual skills for Wed to run.
6. Execute in small batches and stop for exact-item Wed confirmation before install, delete, purchase, login, publish, register, order, push or remote write.
7. Verify each acceptance criterion with fresh command evidence and record receipts.
8. If review is needed, run Standards and Spec axes in parallel and block on Critical findings.
9. Compare spec/plan/tasks/code with converge; turn each gap into a new task instead of silently broadening or shrinking scope.
10. Report PASS/FAIL/BLOCKED with evidence, skipped steps/reasons, open risks and required next tasks.

## Verification surface

- One declared check per acceptance criterion: command output, test, file
  readback, measurement or rendered artifact.
- Fresh run after the last change; stale receipts do not count.
- Diff/readback limited to the agreed scope.
- Risk-boundary evidence for any dangerous operation (exact-item confirmation
  and result).

## What must be logged

- Request, acceptance criteria and non-goals.
- How/why findings with sources and dates; labeled unknowns.
- Level and why it applies (including any L3 plan-gate evidence).
- Steps executed/skipped with skip reasons.
- Fresh verification receipts and status per criterion.
- Dangerous-operation confirmations or blockers.
- Converge gaps and new tasks.

## Routing hints

Check skill invocation type from the skill contract. Use
[../contracts/verification-receipts.md](../contracts/verification-receipts.md),
[../contracts/two-axis-review.md](../contracts/two-axis-review.md),
[../contracts/converge.md](../contracts/converge.md) and
[../contracts/anti-rationalization.md](../contracts/anti-rationalization.md)
when their triggers apply.
