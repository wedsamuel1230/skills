# Receipts: evidence before claims

A receipt separates what was actually read or run from what was merely claimed.
Schema: `templates/receipt.json` (`status`, `claim`, `evidence.command`,
`evidence.output`, `timestamp`).

## Status values

| Status | Meaning |
|---|---|
| `USED` | The transcript was actually read with cited lines and the diagnosis output is complete. |
| `IMITATED` | The output resembles the diagnosis shape but evidence refs are missing or unverified. Do not present it as passed. |
| `UNVERIFIED` | No valid evidence exists yet: transcript not read, lines not located, or only guessed. |

## Rules

- Cite transcript evidence as `path:line` or the exact history ref.
- A claim about what the transcript shows needs a quoted line, not a summary.
- A catching test is unverified until `reflect-wed-skills` runs it against the
  old bug and the fix.
- Never include secrets, tokens, or private content in the receipt.
- Timestamp the receipt; do not reuse an old timestamp.
