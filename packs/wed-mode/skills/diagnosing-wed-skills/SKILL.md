---
name: diagnosing-wed-skills
description: "Manual. Diagnose skill misfires from transcript line evidence and output a regression case. Do not use for generic debugging or code review. 廣東話：用 transcript 診斷 skill。"
disable-model-invocation: true
---

# Diagnose skill misfires from a transcript

Read the transcript as evidence, determine which skill should or should not have
fired, classify the root cause, and output a regression case in the reflect
format. This is a diagnosis step only: do not fix code, tests, skills, or config
here. This is a manual skill: Wed runs it; do not call another user-invoked
skill.

## Scope

Use when:

- A session shows a skill misfire: a skill should have fired and did not, a
  skill fired when its negative scope applied, or the wrong playbook/route was
  chosen.
- A correction needs transcript line evidence before it becomes a regression
  case.

Do not use for:

- generic debugging of application code or a runtime error.
- code review, standards review, or spec review.
- fixing the skill or code; that happens after diagnosis through the approved
  fix path.

## Workflow

1. Locate the transcript and read the relevant span.
   - Accept a transcript file path, a session log, or a history reference
     (`history://<id>`).
   - Cite evidence as `path:line` or the exact history ref. Quote the exact
     lines that show the request, the skill loaded or skipped, and the outcome.
   - Never invent or approximate a line number; if a line cannot be located,
     mark it `unknown`.

2. Build the skill-event timeline.
   - For each relevant event record: evidence ref, user intent, skill(s) present
     in context or invoked, agent action, and observable result.
   - Keep only events that bear on skill selection or invocation boundaries.

3. Compare expected vs actual.
   - Which skill should have fired? Name it and cite the description text or
     contract that covers the situation, plus the transcript line that matches.
   - Which skill fired and should not have? Cite the negative scope it violated
     and the line showing the misfire.
   - Which skills correctly did not fire? Note explicit scope exclusions.

4. Classify the root cause.
   - Pick one primary category:
     - `description/trigger` — the description is ambiguous, over-broad, or
       missing the trigger phrase.
     - `invocation-boundary violation` — a manual skill was auto-invoked, or a
       manual skill invoked another manual skill.
     - `missing contract` — no contract defines the required behaviour,
       output evidence, or boundary.
     - `missing check` — a verification/guard check that would catch it does
       not exist or was skipped.
     - `wrong playbook/route` — the router selected the wrong playbook, level,
       or skill route.
   - Explain why the chosen category fits and why the nearest alternative does
     not. See `references/root-causes.md`.

5. Output a regression case in the reflect format.
   - Required reflect fields: `error`, `category`, `rule`, `catching_test`.
   - Provide the full case shape for `templates/regression-case.json`:
     `id`, `error`, `category`, `rule`, `catching_test`, `check`,
     `fails_on_old_bug`.
   - `category` is this skill's root-cause category.
   - `error`: one sentence describing the misfire, with the evidence ref.
   - `rule`: one testable imperative sentence naming trigger and negative scope.
   - `catching_test`: deterministic trigger example (positive and negative) or
     check that would catch the misfire.
   - Do not claim the catching test has been verified; `reflect-wed-skills`
     proves it by failing on the old bug and passing after the fix.

6. Hand off to `reflect-wed-skills`.
   - Present the case and say: Wed should run `reflect-wed-skills` to record and
     prove the case.
   - Hand off as text; do not invoke another manual skill yourself.
   - In this step do not edit code, tests, skills, or config. Diagnosis output
     only.

## Output

- Evidence table: `path:line` or history ref, quoted line, what it proves.
- Should-fire and should-not-fire verdicts per skill.
- Root cause category with justification.
- Regression case in reflect format ready for `reflect-wed-skills`.
- Receipt (see `references/receipts.md`): `USED`, `IMITATED`, or `UNVERIFIED`
  with claim, evidence, timestamp.

## Red Flags

- Diagnosis without line citations, or invented line numbers.
- Jumping to a fix ("just tweak the description") instead of a case.
- Calling a skill wrong without naming the expected skill and its negative
  scope.
- Using one vague category for every failure without justification.
- Marking the catching test verified before reflect proves it.
- Editing code, tests, skills, or config during diagnosis.
- Calling another manual skill instead of handing off to Wed.

See `references/root-causes.md` and `references/anti-rationalization.md`.
