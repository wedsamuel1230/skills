# Anti-rationalization: reflect

Common excuses for skipping the hard part of turning a correction into a
regression case, and why they are invalid.

| Excuse | Reality |
|---|---|
| "The test passes now, so it catches the bug." | Passing after the fix proves nothing. The check must fail on the old bug first. |
| "I'll add the test in a follow-up." | Without a catching test this is a note, not a regression case. Record it as open, not done. |
| "It's obvious, no test needed." | Obvious rules recur. Encode the rule and a deterministic check or exclude it honestly. |
| "It's too small to test." | Small recurring mistakes are the main target. Only true one-off noise is excluded. |
| "I can tell it would have failed." | A predicted fail is not evidence. Run it on the old bug and keep the output. |
| "The check needs the fix to run." | Write the check against observable output or behaviour that exists on the old code; if impossible, report blocked. |
| "I'll skip `--check`, the JSON looks fine." | Run `python scripts/eval_regressions.py --check` and report the output. |
| "It's fine to edit the skill directly." | Reflect records cases. Skill edits go through `meditate-wed-skills` and Wed approval. |
| "The command passed." | Show the command and its output. No output, no claim. |

## Red Flags

- Case has no `catching_test` or empty `check`.
- `fails_on_old_bug` says "would fail" instead of showing observed failure.
- Catching test was only ever run after the fix.
- Category is vague ("bug", "agent error") instead of an allowed category.
- Secret, token, or private transcript content pasted into the case.
- A fix was applied directly to a skill during reflect.
