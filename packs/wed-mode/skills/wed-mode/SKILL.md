---
name: wed-mode
description: "Manual. Route Wed's tasks through playbooks, levels and existing skills. Do not use for routing outside the approved Jev playbook/level scope or replacing the full pipeline. 廣東話：用 wed-mode 揀 playbook。"
disable-model-invocation: true
---

# Wed Mode

Wed's manual router. It turns a request into one playbook, one level and a
short routing plan that reuses existing skills. It is not a mandatory full
workflow: use as much of the pipeline as the task needs and no more.

## Read first

1. Read [references/principles/index.md](references/principles/index.md).
2. Read the selected playbook only; do not preload all seven.
3. Read the contracts linked from the playbook or task (see
   [Contract map](#contract-map)).

## Invocation contract

- This is a manual (user-invoked) skill. **Never call another user-invoked
  skill from this skill.** Name the skill and tell Wed to run it, with the
  reason and the inputs it needs.
- This skill **may call model-invoked skills** whose frontmatter does not set
  `disable-model-invocation: true` (for example `explain-wed-skills` and
  `jev-decision-gate`).
- When routing, inspect each candidate skill's invocation type from its
  frontmatter before deciding direct call vs. name-for-Wed.
- Record the routing decision and the skill contract fields in
  [references/contracts/skill-contract.md](references/contracts/skill-contract.md).

## Bootstrap and compaction

At session start, inject only the lightweight block: the principles index
pointer plus the L1/L2/L3 ladder. Re-inject it after context compaction.
The portable block and optional host-hook notes are in
[references/bootstrap.md](references/bootstrap.md). Do not claim a universal
host hook; if the host cannot inject automatically, paste the block at session
start and again after compaction.

## Route a task

### 1. Load repo config

Read `docs/agents/wed-config.json` if it exists. It supplies tracker, labels,
docs paths, model roles and dangerous boundaries. If it is missing and the
task needs it, name `setup-wed-skills` for Wed to run; do not write a second
config from this skill.

### 2. Pick exactly one playbook

Read the principles index, then match the request to exactly one of the seven
playbooks. If no specific playbook fits, use `generic`. If two specific
playbooks both seem to fit, that is low confidence: ask Wed to choose.

| Playbook | Use for | File |
|---|---|---|
| PCB review | Schematic/PCB review, DFM, layout or fab-readiness checks | [references/playbooks/pcb-review.md](references/playbooks/pcb-review.md) |
| FYP debug | Final-year-project bugs, hardware/software faults, reproducible failures | [references/playbooks/fyp-debug.md](references/playbooks/fyp-debug.md) |
| STT/TTS | Speech-to-text or text-to-speech build, evaluation, latency or integration | [references/playbooks/stt-tts.md](references/playbooks/stt-tts.md) |
| Competition | Hackathon/competition scope, demo and submission work | [references/playbooks/competition.md](references/playbooks/competition.md) |
| Repo cleanup | Repository tidy-up, dead code, docs/structure cleanup | [references/playbooks/repo-cleanup.md](references/playbooks/repo-cleanup.md) |
| IG audit | Instagram profile/content/performance audit and action plan | [references/playbooks/ig-audit.md](references/playbooks/ig-audit.md) |
| Generic | Anything that does not match a specific playbook | [references/playbooks/generic.md](references/playbooks/generic.md) |

Jev via OpenCode Go may be used for **playbook pick** only if its output is
available and report the choice and probability in one line. Follow the
`docs/agents/wed-config.json` `jev_auto` policy: when enabled with recorded
approval/evidence, an accepted `choice` (p >= 0.75) may be applied
automatically with the report line; when disabled/missing, it is advice only.
Low confidence (escalate, unavailable or below threshold) goes to Wed. Jev
never selects a dangerous action.

### 3. Copy the playbook into the todo list

Copy the selected playbook's steps **verbatim** into the working todo list.
Do not paraphrase, reorder or silently drop steps. If a step does not apply:
keep it in the todo list, mark it skipped and write the explicit skip reason
(for example `skipped: no PCB files in this repo`). The playbook's gates,
owner, verification surface and required log still apply.

### 4. Classify the level

Classify L1, L2 or L3 using the ladder below. Jev via OpenCode Go may assist
with **L1/L2/L3 classification**; under `jev_auto.enabled` an accepted
`choice` may be applied automatically and reported, while disabled/missing
config is advice only. Low confidence goes to Wed. L3 may be confirmed or
raised by anyone, but **L3 is never downgraded** unless Wed explicitly
changes the scope.

| Level | Flow | Use when |
|---|---|---|
| L1 | build + verify | Small, local, low-risk change with a clear acceptance surface |
| L2 | grill -> plan -> build -> verify | Multi-step or ambiguous work needing decisions and a plan before edits |
| L3 | full pipeline + plan gate | Broad, risky, cross-cutting or high-impact work; the plan gate must pass before building |

At L3, follow the full pipeline's stages and do not skip the plan gate. At L2,
grill first, then write the plan, then build and verify. At L1, build and
verify with fresh command evidence. Any level may stop and ask Wed.

### 5. Route to existing skills

Prefer existing skills over restating their procedures. Always check the
skill contract and invocation type:

- **Model-invoked skill**: may be called directly when its negative scope and
  prerequisites fit.
- **User-invoked skill** (manual, or `disable-model-invocation: true`): never
  call it from this skill. Tell Wed: `Run /<skill> because ...; inputs: ...`.

Keep routing minimal and explainable. Do not invent skills that are not
installed; if a needed skill is absent, say so and proceed with the playbook
steps or ask Wed.

### 6. Router rule: how -> why -> edit

For any task that changes code, docs or configuration:

1. **how** — understand the current architecture and flow, using
   `explain-wed-skills` in `how` mode with parallel read-only explorers.
2. **why** — establish why the current state exists and why the change is
   warranted, using `explain-wed-skills` in `why` mode with
   `VERIFIED` / `INFERENCE` / `UNKNOWN` labels.
3. **edit** — only after how and why are recorded, route to edit/build.

If the user only asks how or why, stop after the explanation. If evidence is
missing, report the gap; do not edit on a guess.

### 7. Gate dangerous operations

These operations always need **exact-item confirmation from Wed** before they
run: install, delete, purchase, login, publish, register, order, push, remote
writes. "Exact item" means naming the package/file/account/URL/order/branch
and the command or action. General permission from earlier does not cover a
new item.

- Jev (via OpenCode Go) is used only for playbook pick and L1/L2/L3. It
  **never authorizes dangerous operations**; `advise_allow` is still only
  advice, and missing advice defaults to asking Wed.
- Record each confirmation (what was approved, by whom, when) and each refusal
  or blocker in the task log.
- If a step would trigger a dangerous operation, stop before the operation
  and present the exact item to Wed.

### 8. Verify and report

Run fresh verification for the level and playbook, record receipts per
[references/contracts/verification-receipts.md](references/contracts/verification-receipts.md),
and report PASS / FAIL / BLOCKED with evidence. Use the playbook's
verification surface; do not substitute self-certification. For review tasks,
use [references/contracts/two-axis-review.md](references/contracts/two-axis-review.md);
for spec/plan/code drift, use
[references/contracts/converge.md](references/contracts/converge.md).

## Contract map

- [Anti-rationalization](references/contracts/anti-rationalization.md) —
  excuse-to-reality table and red flags.
- [Verification receipts](references/contracts/verification-receipts.md) —
  `USED` / `IMITATED` / `UNVERIFIED`, fresh command evidence.
- [Skill contract](references/contracts/skill-contract.md) — trigger, negative
  scope, invocation type, PASS/FAIL/BLOCKED, dangerous boundary.
- [Two-axis review](references/contracts/two-axis-review.md) — Standards and
  Spec in parallel; Critical findings block.
- [Converge](references/contracts/converge.md) — compare spec, plan, tasks
  and code; gaps become new tasks.
- [Grill glossary and ADR](references/contracts/grill-glossary-adr.md) — a
  grilling round updates the project's `GLOSSARY.md` and ADR inline (FYP, STT,
  PCB); never defer them.

## Hard rules

- One playbook per task; no silent mixing.
- Playbook steps copied verbatim; skipped steps carry an explicit reason.
- No user-invoked skill is called by this skill; name it for Wed instead.
- Low confidence goes to Wed, not to a guess.
- L3 is never downgraded silently.
- Dangerous operations require exact-item Wed confirmation; Jev never
  authorizes them.
- No claim is marked verified without fresh evidence; see
  [references/contracts/verification-receipts.md](references/contracts/verification-receipts.md).
