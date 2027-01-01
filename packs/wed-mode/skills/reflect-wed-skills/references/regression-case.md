# Regression case reference

Canonical shape: `templates/regression-case.json` (repo path). Stored cases live
in `evals/regressions.json` as `{ "version": 1, "cases": [ ... ] }`.

## Field rules

| Field | Rule |
|---|---|
| `id` | Stable unique id, for example `REG-001`. Never reuse an id for a different bug. |
| `error` | One sentence describing the observable wrong behaviour; include the correction evidence ref. |
| `category` | Exactly one of `description/trigger`, `invocation-boundary violation`, `missing contract`, `missing check`, `wrong playbook/route`, `other`. |
| `rule` | One testable imperative sentence; names the trigger and negative scope. |
| `catching_test` | What the test runs and which behaviour it pins; enough for another agent to reproduce. |
| `check` | Non-empty command list using the `{python}` placeholder; `scripts/eval_regressions.py --run` replaces it with the running interpreter and runs from the repo root. |
| `fails_on_old_bug` | Observed evidence that the check fails on the old bug before the fix; must be non-empty. |

## Example

```json
{
  "id": "REG-001",
  "error": "Agent reported done after a failed check without showing command output.",
  "category": "missing check",
  "rule": "Claim done only with fresh command output as evidence; otherwise report blocked.",
  "catching_test": "Check that a claim without recorded command output is rejected by the receipt validator.",
  "check": ["{python}", "-c", "import json,sys; print('replace with real check')"],
  "fails_on_old_bug": "Before the receipt check existed, a claim with empty evidence passed without error."
}
```

Replace the example `check` with a real deterministic check; a placeholder that
always passes is not a catching test.

## Exclusion test

Exclude a correction as one-off noise when all are true:

- no repeatable trigger exists;
- no rule can make a future agent behave differently;
- no deterministic check can observe the difference.

State `excluded` and the reason instead of lowering the bar for a case.
