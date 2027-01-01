# Receipts: evidence before claims

A receipt separates what was actually run from what was merely claimed. Schema:
`templates/receipt.json` (`status`, `claim`, `evidence.command`,
`evidence.output`, `timestamp`).

## Status values

| Status | Meaning |
|---|---|
| `USED` | The skill was actually followed and produced evidence: commands ran, outputs exist, and the artifact was written. |
| `IMITATED` | The output resembles the skill's shape but the process or evidence is missing or incomplete. Do not present it as passed. |
| `UNVERIFIED` | No valid evidence exists yet: command not run, output missing/stale, or only predicted. |

## Rules

- A claim of done/pass needs a fresh command and its actual output. Stale
  output from before the change does not count.
- A command that could not run is `UNVERIFIED` or blocked, never passed.
- Include the command exactly as run and the relevant output lines.
- Timestamp the receipt; do not backdate or reuse an old timestamp.
- Keep secrets out of evidence; redact before writing.

## Example

```json
{
  "status": "USED",
  "claim": "Regression case REG-001 added and schema-checked.",
  "evidence": {
    "command": "python scripts/eval_regressions.py --check",
    "output": "evals/regressions.json: 2 cases valid"
  },
  "timestamp": "2027-01-01T20:30:00Z"
}
```
