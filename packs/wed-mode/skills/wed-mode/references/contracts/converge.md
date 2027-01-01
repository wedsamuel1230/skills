# Converge contract

Converge checks that the four artifacts agree: **spec -> plan -> tasks ->
code**. It is a comparison, not a rewrite. Every gap becomes a new task; no
gap is silently absorbed or dropped.

## Inputs

- Spec: request/spec/issue/acceptance criteria (with paths or links).
- Plan: plan or design document for the change.
- Tasks: todo/task list/issue tickets used to execute.
- Code: diff, changed files and current verification receipts.

If an artifact is missing, record `MISSING` for that axis and treat affected
comparisons as gaps or `BLOCKED`; do not invent its content.

## Comparison matrix

Build one matrix with these checks:

| Comparison | Question | Gap example |
|---|---|---|
| Spec -> Plan | Is every spec requirement covered by the plan, and is plan scope within the spec? | Spec item has no plan step; plan adds unrequested feature |
| Plan -> Tasks | Does every plan step map to a task with an owner/check? | Plan step has no task; task lacks acceptance check |
| Tasks -> Code | Is every task implemented, or explicitly deferred/blocked? | Task marked done with no diff; task untouched |
| Code -> Spec | Does the actual code meet each acceptance criterion, with evidence? | Extra behavior not in spec; criterion unverified |
| Spec/Plan -> Tasks (drift) | Did scope change during execution without a record? | New behavior appears in code only |
| Verification | Does each acceptance criterion have a fresh `USED` receipt? | Criterion has only `UNVERIFIED` or stale evidence |

## Gap -> new task rule

Each gap creates a new task, appended to the task list:

```text
Task: <short title>
Gap type: missing | extra | drifted | unverified | unowned
Found by: spec->plan | plan->tasks | tasks->code | code->spec | verification
Evidence: <path/anchor or criterion id>
Action: <what must change or be verified>
Acceptance: <observable pass condition>
Verification: <command/read that proves it>
Status: open
```

Rules:

- Do not edit the spec/plan retroactively to hide a gap; propose the
  correction as a task (or ask Wed if the spec itself should change).
- Gaps are not waived and criteria are not weakened to close them. A gap
  closes only when its acceptance and fresh verification are recorded.
- `extra` gaps (code beyond spec) are either removed or captured as a spec
  change requested through a new task with Wed's explicit decision; default
  is to flag and ask.
- Re-run converge after gap tasks are complete.

## Verdict

- `PASS`: matrix has no open gaps and all criteria have fresh `USED` receipts.
- `FAIL`: any gap is confirmed or a criterion failed verification.
- `BLOCKED`: a required artifact/check/decision is missing.

Report the matrix, open gap tasks and verdict. Never report PASS while a gap
task is open. A gap is not waived; it is fixed or recast as a new task.

## Related contracts

- [Verification receipts](verification-receipts.md)
- [Two-axis review](two-axis-review.md)
- [Anti-rationalization](anti-rationalization.md)
