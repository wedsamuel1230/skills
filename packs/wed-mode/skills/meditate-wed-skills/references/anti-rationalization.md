# Anti-rationalization: meditate

Common excuses for skipping the safeguards of the weekly audit, and why they are
invalid.

| Excuse | Reality |
|---|---|
| "I'll back up after editing." | Backup precedes edits. No verified backup means no edits. |
| "I'll just fix it on the base branch." | Fixes go on a dated branch; the base branch stays clean. |
| "The fix is obvious, no need to ask Wed." | Every change needs approval. Skill changes are never auto-applied. |
| "Wed said go ahead, that covers deleting/pushing." | Dangerous actions need exact-item confirmation, not general approval. |
| "Only one finding, I'll fix it anyway." | Fewer than 3 actionable items means early exit with no edits. |
| "I can skip the existing cleanup command." | Run the repo's documented cleanup/validation when present and record output. |
| "The command passed." | Show the command and output; no output, no claim. |
| "I'll call setup/reflect for the fix." | Manual skills do not call other manual skills; hand off and tell Wed. |
| "Jev said it was safe." | Jev never authorizes dangerous operations. Exact-item Wed confirmation still applies. |

## Red Flags

- Edits or commits on the base branch.
- Branch created but no backup, or backup not verified.
- Broad approval recorded as exact-item approval for a dangerous action.
- Padding the audit to pass the 3-item threshold, or editing at 2 real items.
- Skill file changed without an approved diff.
- Findings listed without file/line evidence or command output.
- Report claims changes are verified without evidence.
