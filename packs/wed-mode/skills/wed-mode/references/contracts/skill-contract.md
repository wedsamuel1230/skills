# Skill contract

Every skill in the `wed-mode` pack declares the same fields so the router can
decide whether to call it, name it for Wed, or skip it. The skill's own
`SKILL.md` and frontmatter are authoritative when they add specifics.

## Required fields

| Field | Meaning |
|---|---|
| Trigger | When this skill applies, with concrete user-visible cues |
| Negative scope | When not to use it; adjacent tasks it must not absorb |
| Invocation type | `manual` (user-invoked, `disable-model-invocation: true`) or `model-invoked` |
| Prerequisites | Files, config, skills, confirmations or evidence needed before starting |
| Inputs | Required and optional inputs, including relevant config keys |
| Output evidence | What artifact/receipt proves the skill ran (files, commands, reports) |
| PASS / FAIL / BLOCKED | Exit semantics per [verification receipts](verification-receipts.md) |
| Dangerous boundary | Which operations stop for exact-item Wed confirmation, and that Jev never authorizes them |
| Schedule / stage | Where it runs: setup once, router entry, explain on demand, review/verify, converge or reflection |

## Invocation-type rules

- `manual` / user-invoked: `disable-model-invocation: true` in frontmatter. A
  user-invoked skill must **never call another user-invoked skill**. Name the
  skill and tell Wed to run it, including reason and inputs.
- `model-invoked`: no `disable-model-invocation: true`. A router or another
  model-invoked skill may call it when trigger and negative scope match.
- Before routing, check the candidate skill's frontmatter rather than assuming.
- Being named in a todo is not the same as being run; record who ran it.

## Exit semantics

- `PASS`: every required acceptance criterion has a fresh `USED` receipt, and
  no blocking finding or unconfirmed dangerous operation remains.
- `FAIL`: a required check ran and failed, or a rule was violated (for example
  a Critical review finding).
- `BLOCKED`: a required input, confirmation or check cannot be obtained, or
  the skill hit its dangerous boundary without Wed's approval. State exactly
  what is blocking and what was tried.
- A partial result must report the blocking status; never round partial work
  up to PASS.

## Dangerous boundary (all skills)

Install, delete, purchase, login, publish, register, order, push and remote
writes always require exact-item confirmation from Wed. Spawning agents and
running local read-only checks do not. Jev via OpenCode Go is limited to
playbook pick and L1/L2/L3 classification and never authorizes a dangerous
operation. Missing or ambiguous advice defaults to asking Wed.

## Contract template

```text
Skill: <name>
Trigger: <when to use>
Negative scope: <when not to use>
Invocation type: manual | model-invoked
Prerequisites: <config/files/skills/confirmations>
Inputs: <required + optional>
Output evidence: <artifacts/receipts>
Status: PASS | FAIL | BLOCKED (rules)
Dangerous boundary: <exact stops; Jev never authorizes>
Schedule/stage: <setup-once | router-entry | on-demand | verify | converge | reflect>
```

## Pack examples

### wed-mode

- Trigger: Wed starts a task that needs playbook selection, level, routing or
  dangerous-operation gating.
- Negative scope: routing outside the approved Jev playbook/level auto scope,
  replacing the full pipeline or invoking another manual skill on Wed's behalf.
- Invocation type: manual (`disable-model-invocation: true`).
- Prerequisites: principles index read; repo config read if present.
- Inputs: user request, repo files, optional `docs/agents/wed-config.json`.
- Output evidence: selected playbook + verbatim todo steps, level, routing
  decisions, confirmations, receipts, PASS/FAIL/BLOCKED.
- Dangerous boundary: all dangerous operations stop for exact-item Wed
  confirmation; Jev never authorizes.
- Schedule/stage: router entry / task start.

### setup-wed-skills

- Trigger: configure a repo for wed-mode, or update the existing repo config.
- Negative scope: running the pipeline, triage, or writing a second config.
- Invocation type: manual.
- Prerequisites: repo inspection and Wed's confirmation of every value
  including model slugs.
- Inputs: repo state, `templates/wed-config.json`, Wed's answers.
- Output evidence: validated `docs/agents/wed-config.json` and validation
  output.
- Dangerous boundary: no secrets; no install/remote write without exact-item
  confirmation.
- Schedule/stage: setup once per repo, idempotent on re-run.

### explain-wed-skills

- Trigger: a `how` architecture question or a `why` cause/context question.
- Negative scope: unverified guesses, invented evidence, code edits.
- Invocation type: model-invoked.
- Prerequisites: access to repo/git/issues/docs/memory for `why`; read-only
  explorers for `how`.
- Inputs: question, scope/boundaries, optional date range.
- Output evidence: how map or why evidence table with
  `VERIFIED`/`INFERENCE`/`UNKNOWN`, source and date.
- Dangerous boundary: read-only; edits only after the router says edit after
  how -> why.
- Schedule/stage: on-demand before edit or for explanation requests.

## Related contracts

- [Anti-rationalization](anti-rationalization.md)
- [Verification receipts](verification-receipts.md)
- [Two-axis review](two-axis-review.md)
- [Converge](converge.md)
