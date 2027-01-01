# Two-axis review contract

Review changes on two independent axes, in parallel, in fresh contexts:

1. **Standards** — does the change conform to the repo's documented standards,
   conventions, safety rules and maintainability expectations?
2. **Spec** — does the change faithfully implement the originating request,
   spec, issue or acceptance criteria, with nothing missing or extra?

Neither axis sees the other's findings before reporting so they do not anchor
each other. The aggregator then combines both and applies the Critical gate.

## Parallel execution

- Start two fresh sub-agents/explorers, one per axis, with the same diff
  scope and base point.
- Give each axis only its own prompt, the diff/base point, and the relevant
  references (standards docs for Standards; spec/issue/acceptance for Spec).
- Both run read-only. They report findings; they do not edit code.
- Wait for both results before issuing a verdict. If one axis cannot run, the
  review is `BLOCKED` - do not pass on a single axis.

## Finding format

Each finding:

```text
Axis: Standards | Spec
Severity: Critical | Major | Minor
Location: <path:line or range>
Rule/Source: <standard path/anchor or spec/issue/acceptance id>
Evidence: <quote or observed behavior>
Impact: <what breaks or drifts>
Suggested fix: <smallest correction>
```

Severity guide:

- **Critical**: violates a hard standard/safety rule, breaks required
  behavior, misses a required acceptance criterion, adds unauthorized scope or
  exposes a secret. **Critical blocks.**
- **Major**: real defect or drift that should be fixed before merge but does
  not by itself block the gate if explicitly tracked.
- **Minor**: style/clarity with no behavior impact.

## Critical gate

- Any Critical finding on **either** axis blocks PASS until fixed and
  re-reviewed on that axis.
- Critical findings cannot be waived and cannot be downgraded to Major to
  unblock. They must be fixed and re-reviewed.
- A re-review runs on the new diff with fresh contexts and records fresh
  receipts.
- If a fix touches both axes, re-run both; if it touches one, re-run that axis
  and note why the other is unaffected.

## Axis prompts

Standards reviewer:

```text
Review this change against the repo's documented standards and safety rules.
List findings in the finding format. Do not edit. Cite the standard for each
finding. Return "no findings" only after checking the changed files and their
callers. Mark anything you could not verify as unverified.
```

Spec reviewer:

```text
Review this change against the originating spec/issue/acceptance criteria.
Check both missing requirements and unrequested scope. List findings in the
finding format with the criterion id. Do not edit. Return "no findings" only
after checking every acceptance criterion. Mark anything you could not verify
as unverified.
```

## Output

```text
Base: <commit/branch/range>
Standards: PASS | FAIL | BLOCKED - <counts by severity>
Spec: PASS | FAIL | BLOCKED - <counts by severity>
Critical findings: <list or none>
Verdict: PASS | FAIL | BLOCKED
Receipts: <commands/reads with time>
```

Verdict is `FAIL` if any Critical (or unresolved required Major per repo
policy) remains, `BLOCKED` if either axis could not run, otherwise `PASS`.

## Related contracts

- [Verification receipts](verification-receipts.md)
- [Converge](converge.md)
- [Anti-rationalization](anti-rationalization.md)
