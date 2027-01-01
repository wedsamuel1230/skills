# Skill Contract: <skill-name>

Fill every section before invoking the skill. Keep the contract with the
receipt so a later reader can check what was promised against what happened.

## Trigger

<Exact user request, flag or schedule that activates this skill.>

## Negative scope

<What this skill must NOT do or answer; near-miss requests that belong to
another skill or to a human.>

## Invocation type

<Manual (user-invoked, `disable-model-invocation: true`) or model-invoked.
Manual skills are named by the user and never called by another
user-invoked skill.>

## Prerequisites

<Files, tools, config entries (for example `docs/agents/wed-config.json`)
or state that must exist before the first step.>

## Inputs

<Concrete inputs: paths, issue/ticket ids, commands, pasted logs, target
branch. Mark anything that must be supplied by the user.>

## Output evidence

<What proves the work happened: command + output, file paths, test names,
diffs, screenshots, receipt with status USED/IMITATED/UNVERIFIED. Evidence
must be observed, not inferred.>

## Verdict

One of:

- `PASS` — every required output evidence item is present and verified.
- `FAIL` — the work ran and violated a rule or left a failing check.
- `BLOCKED` — missing prerequisite, ambiguous scope, or a dangerous boundary
  needs exact-item confirmation.

<Verdict: PASS | FAIL | BLOCKED — one sentence why.>

## Dangerous boundary

<List which actions from `wed-config.json` `dangerous_boundaries`
(install/delete/purchase/login/publish/register/order/push/remote_write...)
this skill touches, or "none". Any listed action requires exact-item human
confirmation before running; an automated gate never authorizes it.>

## Schedule / stage

<When it runs: on demand, before/after a pipeline stage (discover, define,
plan, build, verify, review, ship), or a recurring cadence. Name the stage
this skill hands off to.>
