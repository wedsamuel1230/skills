---
name: reflect-wed-skills
description: "Manual. Turn a correction into a regression case with rule and catching test. Do not use for brainstorm notes or one-off retros without a catching test. 廣東話：將 correction 變 regression case。"
disable-model-invocation: true
---

# Reflect: correction to regression case

Turn a correction into a durable regression case. This is a manual skill: Wed
runs it; do not call another user-invoked skill. The only output that counts is
a recorded regression case whose catching test was observed to fail on the old
bug and pass after the fix.

## Scope

Use when:

- Wed corrected the agent's behaviour, rule, or output and the mistake can recur.
- A transcript diagnosis or review produced an error worth catching.

Do not use for:

- brainstorm notes, stylistic preferences, or one-off retro remarks without a
  testable rule.
- one-off noise: a transient environment failure, a typo fixed in place, or an
  issue with no observable repetition trigger.
- generic debugging; use `diagnosing-wed-skills` first when a skill misfire
  needs transcript diagnosis.

If the correction has no testable catching test, stop and report `excluded`
with the reason. Never invent a test that only passes.

## Workflow

1. Capture the correction.
   - Record what happened, what should have happened, and the evidence reference
     (`path:line`, a transcript `history://` ref, or command output).
   - State the observable error in one sentence.

2. Classify the error.
   - Pick one primary category: `description/trigger`,
     `invocation-boundary violation`, `missing contract`, `missing check`,
     `wrong playbook/route`, or `other` with justification.
   - If the correction is one-off noise, exclude it here.

3. Write the rule.
   - One testable imperative sentence another agent can follow.
   - Name the trigger and the negative scope; avoid vague advice.

4. Design the catching test.
   - Use the schema from `templates/regression-case.json`.
   - Required fields: `id`, `error`, `category`, `rule`, `catching_test`,
     `check`, `fails_on_old_bug`.
   - `catching_test` names the deterministic check and the behaviour it pins.
   - `check` is a command list using `{python}` (for example
     `["{python}", "-c", "..."]`) so `scripts/eval_regressions.py` runs it.
   - `fails_on_old_bug` records the observed failing behaviour on the old code:
     the command output, assertion, or line evidence.

5. Prove the test catches the bug.
   - Run the catching test against the old bug (or the current broken state)
     before the fix: it MUST fail. Keep the failing output as evidence.
   - Apply the fix (or have it applied), then rerun the exact same check: it
     MUST pass.
   - A test that passes on the old bug is not a regression case. A test that
     exists only after the fix without a failing run is unverified; mark it
     `UNVERIFIED` and do not record it as a proven case.

6. Record the case.
   - Append to `evals/regressions.json` (`version` 1, `cases` list). Do not
     duplicate an existing `id`; update the equivalent case instead.
   - Copy the case shape from `templates/regression-case.json`.
   - Never put secrets, tokens, or private transcript content in a case.

7. Validate and run.
   - Validate schema: `python scripts/eval_regressions.py --check`.
   - Run runnable checks: `python scripts/eval_regressions.py --run`
     (or `--path evals/regressions.json` when checking a copy).
   - Report the exact command and its output. If a check cannot run in this
     environment, report it as blocked, not passed.

## Output

- Case `id`, `error`, `category`, `rule`, `catching_test`.
- Failing-on-old-bug evidence and passing-after-fix evidence (command and
  output).
- The entry added to `evals/regressions.json`, or `excluded` with a reason.
- Receipt (see `references/receipts.md`): `USED`, `IMITATED`, or `UNVERIFIED`
  with claim, evidence command/output, and timestamp.

## Red Flags

Stop and redo when:

- "The test passes now, so it catches the bug." Passing after the fix proves
  nothing without a failing run on the old bug.
- "I'll write the test later." A correction without a catching test is not a
  regression case; record it as open, not done.
- "It's too small for a test." Small recurring rule violations are exactly what
  catching tests catch; only exclude true one-off noise.
- "I'll just edit the skill directly." Reflect records cases; skill changes
  need Wed approval through `meditate-wed-skills`.
- "The command passed." Show the command and its output; no output, no claim.

See `references/anti-rationalization.md` for the excuse table and
`references/regression-case.md` for field rules and examples.
