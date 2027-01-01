# Verification receipts contract

A receipt connects one acceptance criterion or claim to evidence. It is not a
summary of confidence. If a criterion cannot be tied to fresh evidence, its
status is `BLOCKED` or `FAIL`, never `PASS`.

## Source-use labels: USED / IMITATED / UNVERIFIED

Use these labels whenever a skill, source, doc or pattern informs the work:

| Label | Meaning | Can it support PASS? |
|---|---|---|
| `USED` | The skill/source/command was actually invoked or read in this task, and the observed result or quoted fact is recorded with locator and date | Yes, for the fact actually observed |
| `IMITATED` | A pattern or approach was copied from memory, example or nearby code without invoking/reading the original in this task | No; it cannot be reported as `USED` or as source-verified |
| `UNVERIFIED` | A claim, assumption or leftover check that was not checked | No; never counts as PASS |

Rules:

- Do not upgrade `IMITATED` to `USED` without actually reading/running the
  source and recording the locator.
- `UNVERIFIED` may be reported as a known unknown; it cannot satisfy a gate.
- Respect the source's invocation type: naming a manual skill for Wed is not
  `USED` by the agent unless Wed ran it and the result was recorded.

## Fresh command evidence

1. Run the check **after** the last change that could affect the criterion.
2. Record the exact command, exit code, concise observed output and timestamp;
   keep full logs at a referenced path when long.
3. `USED` receipts must point to an actual command run, file read or
   measurement from this task - never a fabricated or remembered result.
4. A skipped check is `UNVERIFIED` with the reason; it is not a pass.
5. If the environment cannot run the check, report `BLOCKED` with what was
   tried and what is missing.
6. For code changes, include at least one check that would fail if the bug or
   requirement regressed where the repo supports such a check.

## Receipt template

```text
Criterion: <id + text>
Status: PASS | FAIL | BLOCKED
Label: USED | IMITATED | UNVERIFIED
Evidence: <command/file read/measurement>
Fresh: <YYYY-MM-DD HH:MM timezone; after last change to this behavior>
Observed: <exit code + key output, or locator (path:line / commit / export date)>
Limits: <what this does not prove; missing checks>
```

Example:

```text
Criterion: C2 - invalid request returns exit 2
Status: PASS
Label: USED
Evidence: python skills/setup-wed-skills/scripts/wed_config.py --validate /tmp/bad.json
Fresh: 2027-01-01 14:20 UTC+8, after final edit to wed_config.py
Observed: exit 2; "model_roles.code must be a confirmed non-empty string"
Limits: does not prove valid-config behavior; covered by C3
```

## Aggregation

- Task status is `PASS` only when every required criterion has a `USED` fresh
  receipt proving it.
- Any `FAIL` makes the task `FAIL`. Any missing/unrunnable required check makes
  it `BLOCKED` (or `FAIL` if a check ran and failed).
- Report PASS/FAIL/BLOCKED per criterion and overall; never hide partial
  results behind one green summary.
- Dangerous operations additionally need the exact-item Wed confirmation
  recorded; a passing test never substitutes for approval.

## Related contracts

- [Anti-rationalization](anti-rationalization.md)
- [Skill contract](skill-contract.md)
- [Two-axis review](two-axis-review.md)
- [Converge](converge.md)
