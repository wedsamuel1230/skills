# Root-cause categories

Pick exactly one primary category and justify it against the nearest
alternative.

| Category | Definition | Typical signals | Not this category when |
|---|---|---|---|
| `description/trigger` | The skill description does not match the user's wording or is over-broad, so the model does not select it or selects it wrongly | Positive example missing from description; negative scope missing; overlapping descriptions | The description is clear but a manual skill was invoked automatically, or the router picked the wrong playbook |
| `invocation-boundary violation` | The invocation axis was broken: a manual (`disable-model-invocation: true`) skill was auto-invoked, or a manual skill called another manual skill | Transcript shows a manual skill firing without Wed invoking it; manual skill body invokes another manual skill | The skill fired automatically as intended but was the wrong skill for the task |
| `missing contract` | No contract defines trigger, negative scope, invocation type, inputs, output evidence, verdict, or dangerous boundary for the skill | The skill has no written boundary and the agent improvised behaviour outside scope | A contract exists and was followed, but a check failed to catch the violation |
| `missing check` | A deterministic or verification check that would catch the mistake is absent, unwired, or skipped | Claim made without command output; eval/regression case absent; validator does not cover the rule | The right check ran but the rule itself is undefined (missing contract) |
| `wrong playbook/route` | The router chose the wrong playbook, level (L1/L2/L3), or skill route | Wrong playbook steps copied; L3 treated as L1; route skipped how -> why -> edit | The correct playbook was chosen but a skill within it misfired |

## Evidence rules

- Every claim cites `path:line` from the transcript, or an exact history ref.
- Quote the minimum lines that prove the event; do not paraphrase as evidence.
- If a line is not found, write `unknown` and say what is missing; never guess
  a line number.
- Distinguish what the transcript shows from what you infer; label inference.

## Reflect-format case

```json
{
  "id": "REG-000",
  "error": "One sentence describing the misfire with the evidence ref.",
  "category": "invocation-boundary violation",
  "rule": "One testable imperative sentence naming trigger and negative scope.",
  "catching_test": "Positive and negative trigger example or deterministic check that catches the misfire.",
  "check": ["{python}", "-c", "deterministic check here"],
  "fails_on_old_bug": "Observed or expected failure before the fix; reflect proves it."
}
```

The `fails_on_old_bug` note is a handoff placeholder until
`reflect-wed-skills` runs the check against the old behaviour and records the
actual failing output.

## Handoff to reflect

Output the case and the instruction: "Wed runs `reflect-wed-skills` to record
and prove this case." Do not edit files or invoke another manual skill.
