# Wed Mode Principles

Read this index before running any playbook. It is the shared basis for the
router, the playbooks and the contracts.

## Read order

1. This index.
2. The one selected playbook from [../playbooks/](../playbooks/).
3. Only the contracts needed by the task, from
   [../contracts/](../contracts/).
4. Repo config at `docs/agents/wed-config.json`, if the repo has one.
5. [../bootstrap.md](../bootstrap.md) only for session-start/compaction
   injection or host-hook notes.

## Core principles

- **User intent first.** Solve the real ask end to end. Do not narrow scope or
  substitute a symptom fix without Wed's explicit agreement.
- **Boring, correct, minimal.** Reuse existing skills and repo patterns before
  inventing a new procedure. Prefer the smallest change that satisfies the
  verification surface.
- **Evidence over confidence.** A claim is only `VERIFIED` when a fresh
  command, file read or measurement supports it. Guesswork is labeled
  `INFERENCE`; missing facts are `UNKNOWN`. Never invent evidence, sources,
  dates or commit IDs.
- **Verify before claiming done.** Fresh command output beats memory. A
  skipped or stale check cannot support PASS; see
  [../contracts/verification-receipts.md](../contracts/verification-receipts.md).
- **Ask Wed at the dangerous edge.** Install, delete, purchase, login,
  publish, register, order, push and remote writes need exact-item
  confirmation. Jev never authorizes them.
- **Low confidence is a stop sign.** When routing, level or playbook choice is
  ambiguous, ask Wed instead of guessing.
- **Small, reviewable batches.** Work in steps that have a clear verification
  surface; keep skipped steps and blockers explicit.
- **Two axes for review.** Check Standards and Spec independently; a Critical
  finding blocks completion; see
  [../contracts/two-axis-review.md](../contracts/two-axis-review.md).
- **Close drift with tasks.** When spec, plan, tasks and code diverge, record
  each gap as a new task; see [../contracts/converge.md](../contracts/converge.md).
- **Anti-rationalization.** The excuse table is not optional reading when you
  are about to wave a rule through; see
  [../contracts/anti-rationalization.md](../contracts/anti-rationalization.md).
- **Lightweight by default.** `wed-mode` is manual and helpful, not a
  mandatory full pipeline. Use the level the task needs; never downgrade L3.

## Levels (L1/L2/L3)

| Level | Flow | Gate |
|---|---|---|
| L1 | build + verify | Fresh verification evidence before done |
| L2 | grill -> plan -> build -> verify | Decisions and plan recorded before edits |
| L3 | full pipeline + plan gate | Plan gate must pass before building; L3 is never downgraded |

Jev via OpenCode Go may be used for level classification and playbook pick
only. Auto mode applies accepted choices only when `docs/agents/wed-config.json`
`jev_auto` is enabled with recorded live promotion + explicit Wed approval
(this repo: enabled 2027-01-01 for those two decisions); low confidence or
unavailable Jev goes to Wed. Jev never authorizes dangerous operations and
never promotes itself from shadow mode.

## Router rule

**how -> why -> edit**

- `how`: explain the current architecture with parallel read-only explorers.
- `why`: explain the cause/context with labeled sources and dates.
- `edit`: only after how and why are recorded. If the task is only a question,
  stop after the explanation.

## Playbooks

| Playbook | File |
|---|---|
| PCB review | [../playbooks/pcb-review.md](../playbooks/pcb-review.md) |
| FYP debug | [../playbooks/fyp-debug.md](../playbooks/fyp-debug.md) |
| STT/TTS | [../playbooks/stt-tts.md](../playbooks/stt-tts.md) |
| Competition | [../playbooks/competition.md](../playbooks/competition.md) |
| Repo cleanup | [../playbooks/repo-cleanup.md](../playbooks/repo-cleanup.md) |
| IG audit | [../playbooks/ig-audit.md](../playbooks/ig-audit.md) |
| Generic | [../playbooks/generic.md](../playbooks/generic.md) |

Pick exactly one. Copy its steps verbatim into the todo list; every skipped
step keeps an explicit skip reason.

## Contracts

- [Anti-rationalization](../contracts/anti-rationalization.md)
- [Verification receipts](../contracts/verification-receipts.md)
- [Skill contract](../contracts/skill-contract.md)
- [Two-axis review](../contracts/two-axis-review.md)
- [Converge](../contracts/converge.md)
- [Grill glossary and ADR](../contracts/grill-glossary-adr.md)

## Attribution

This index is original local writing inspired by principles from MIT-licensed
projects; no upstream files or text are copied:

- https://github.com/poteto/plugins
- https://github.com/poteto/brainmaxxing
- https://github.com/mattpocock/skills
- https://github.com/obra/superpowers
- https://github.com/addyosmani/agent-skills

The pack and each skill folder carry their own MIT `LICENSE`.
