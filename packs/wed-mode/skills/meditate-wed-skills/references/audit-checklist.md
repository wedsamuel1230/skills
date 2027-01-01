# Weekly meditation checklist

## Audit targets

Read from `docs/agents/wed-config.json` after
`python scripts/wed_config.py --validate`:

- `tracker`, `labels` — where findings/decisions are recorded.
- `docs.adr`, `docs.glossary`, `docs.domain` — docs checked for contradictions
  and stale claims.
- `model_roles` — configured code / judgment / review roles; flag drift.
- `dangerous_boundaries` — operations that need exact-item Wed confirmation.

If the config is absent or invalid, report it and tell Wed to run
`setup-wed-skills`. Do not invent values or hardcode paths over the config.

## Finding categories

| Category | What to look for | Evidence required |
|---|---|---|
| Skills vs memory | Skill contracts/descriptions disagree with memory-bank entries or actual repo behaviour | File/lines from both sides |
| Contradictions | Conflicting rules across skills, memory, docs, config | Both statements with file/lines |
| Expired notes | Time-bound or low-priority notes past retention; stale dates; resolved blockers | Entry, date/retention, why expired |
| Approval gates | Missing/weak exact-item confirmation for dangerous operations; auto-approval; Jev treated as authorizer | The rule or code path and the gap |
| Existing cleanup | Output of documented cleanup/validation commands already in the repo | Command and output |

## Early exit

Count only concrete, evidenced, in-scope findings with a proposed fix. If the
count is below 3, report findings and `no changes` and stop. Do not pad the
count with nits, and do not edit.

## Backup and branch (before any edit)

1. Copy each audit target to a dated backup location; verify bytes/count of
   copies. Never move or delete originals during backup.
2. Record the backup location in the report.
3. Create a dated branch (`chore/meditate-YYYY-MM-DD`) from the current branch.
4. If unrelated working-tree changes exist, stop and ask Wed.

## Approval

- Present findings and the exact change list before editing.
- Require Wed approval before any change.
- Dangerous operations (install/delete/purchase/login/publish/register/order/
  push/remote_write) need exact-item Wed confirmation; a general approval is
  not enough.
- Never auto-apply skill changes. Propose diffs; apply only after approval.
- Apply nothing destructive; destructive operations are out of this skill unless
  Wed gives exact-item confirmation for the specific action.

## Report template

- Findings: item, category, evidence, severity, status.
- Actions taken: backup, branch, files, commits, commands and outputs.
- Open questions.
- Receipt: status, claim, evidence command/output, timestamp.
