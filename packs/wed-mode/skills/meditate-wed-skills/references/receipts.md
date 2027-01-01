# Receipts: evidence before claims

A receipt separates what was actually run from what was merely claimed. Schema:
`templates/receipt.json` (`status`, `claim`, `evidence.command`,
`evidence.output`, `timestamp`).

## Status values

| Status | Meaning |
|---|---|
| `USED` | The skill was followed and produced evidence: audit commands ran, backup verified, changes applied only after approval. |
| `IMITATED` | The output resembles the skill's shape but the process or evidence is incomplete. Do not present it as passed. |
| `UNVERIFIED` | No valid evidence exists yet: command not run, output missing/stale, or only predicted. |

## Rules

- A claim of done/pass needs a fresh command and its actual output. Stale
  output from before the change does not count.
- Early exit with fewer than 3 actionable items is still a real result; report
  it honestly with the audit command output.
- Backup and branch actions belong in the report only if they were actually
  created.
- Include the command exactly as run and the relevant output lines.
- Never write secrets or tokens into a receipt or report.
