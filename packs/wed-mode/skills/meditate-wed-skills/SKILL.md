---
name: meditate-wed-skills
description: "Manual. Weekly audit of skills, memory, contradictions and approval gates; fix on a branch after backup. Do not use for feature planning or one-off cleanup. 廣東話：每週 meditate skills。"
disable-model-invocation: true
---

# Meditate: weekly skills and memory audit

Run the weekly audit of skills, memory, contradictions, expired notes, and
approval gates. Fix only after a backup, only on a branch, and only after Wed
approves the exact changes. This is a manual skill: Wed runs it; do not call
another user-invoked skill.

## Scope

Use when:

- The weekly review is due, or Wed asks for a periodic audit of skills and
  memory.
- There are signs of drift: contradictory rules, stale notes, or weak approval
  gates.

Do not use for:

- feature planning, architecture design, or building a feature.
- one-off cleanup that is not part of the weekly audit; use a normal task or
  `reflect-wed-skills` for a single correction.

## Inputs and config

Read the project config with the wed config tooling:

```bash
python scripts/wed_config.py --validate
```

The config lives at `docs/agents/wed-config.json` (`version`, `tracker`,
`labels`, `docs.adr`, `docs.glossary`, `docs.domain`, `model_roles`,
`dangerous_boundaries`). Use its paths and boundaries as the audit targets;
never hardcode a path that contradicts the config. If the config is missing or
invalid, report it and tell Wed to run `setup-wed-skills`; do not invent config
values.

## Workflow

1. Read-only audit (no edits yet). Check:
   - **Skills vs memory**: what skills and their contracts claim against the
     `memory-bank/` entries and against actual repo behaviour. Record drift with
     evidence.
   - **Contradictions**: conflicting rules between skills, memory, docs, or
     config. State both sides and cite the files/lines.
   - **Expired notes**: time-bound entries past their retention (for example a
     `[P2]` note past its window, stale dates, resolved blockers still listed).
   - **Approval gates**: dangerous operations listed in config
     `dangerous_boundaries` (default install/delete/purchase/login/publish/
     register/order/push/remote_write) must require exact-item Wed
     confirmation. Flag missing or weak gates, auto-approval, or any claim that
     Jev authorizes a dangerous action.
   - **Existing cleanup**: run the repo's documented cleanup and validation
     checks for the audit targets when they exist (for example memory-bank
     validation), and record their output.

2. Early exit.
   - An actionable item is a concrete finding with evidence and a proposed fix
     that is in scope for this audit.
   - If fewer than 3 actionable items exist, stop. Report the count, the
     findings, and `no changes`; do not create a backup, branch, or edits.

3. Prepare a safe workspace before any edit.
   - Back up the audit targets first (copy, never move or delete) to a dated
     backup location, and verify the copies exist. Never edit without a verified
     backup.
   - Create a dated branch from the current branch, for example
     `chore/meditate-YYYY-MM-DD`. Never commit fixes to the base branch.
   - If the working tree has unrelated changes, stop and ask Wed rather than
     sweeping them into the branch.

4. Propose before changing.
   - Present the exact findings and the exact diff/change list to Wed.
   - Require Wed approval before any change. Destructive, register, publish,
     login, purchase, order, push, and remote-write actions need exact-item Wed
     confirmation; never treat a broad "go ahead" as confirmation for those.
   - Never auto-apply skill changes. Skill edits are proposed diffs for Wed to
     approve and are not applied automatically, even under a broad instruction.
     Unapproved changes stay open questions.

5. Apply approved fixes on the branch.
   - Edit only approved items; keep each change small and tied to a finding.
   - Run the relevant existing checks and record command output. Do not claim a
     fix passed without output.
   - Commit on the branch only if Wed asked for commits; never push without
     exact-item confirmation.

6. Report.
   - Findings: item, category, evidence, severity, status
     (fixed / proposed / skipped).
   - Actions taken: backup location, branch, files changed, commits, commands
     and outputs.
   - Open questions and items awaiting Wed approval.
   - Receipt (see `references/receipts.md`): claim, evidence command/output,
     timestamp.

## Red Flags

- Editing before a verified backup, or editing on the base branch.
- Applying "obvious" fixes without Wed approval, or auto-applying skill
  changes.
- Treating a broad "yes" as exact-item approval for a dangerous action.
- Skipping the early exit and forcing edits when fewer than 3 actionable items
  exist.
- Claiming fixes are done or verified without command output.
- Calling another manual skill; name it and tell Wed to run it.

See `references/audit-checklist.md` and `references/anti-rationalization.md`.
