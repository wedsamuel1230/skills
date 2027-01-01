# Anti-rationalization: diagnosing

Common excuses for skipping transcript evidence or drifting into a fix, and why
they are invalid.

| Excuse | Reality |
|---|---|
| "The line was around here." | Never approximate. Cite `path:line` or the exact history ref; mark `unknown` if not found. |
| "I'll fix the description while I'm here." | Diagnosis does not edit code, skills, or config. Output the case and hand off. |
| "The skill is just wrong." | Name the expected skill, its scope, and the lines proving the misfire. |
| "Category doesn't matter much." | Exactly one root-cause category with justification drives the rule and test. |
| "The test will obviously catch it, mark verified." | Reflect proves the test by failing on the old bug first; diagnosis only drafts it. |
| "I'll call reflect-wed-skills directly." | Manual skills do not call other manual skills; hand off as text for Wed to run it. |
| "No transcript needed, I remember the session." | Memory is not evidence; read the transcript and cite lines. |
| "This is a generic code bug." | Generic debugging and code review are out of scope for this skill. |

## Red Flags

- Evidence table missing line refs or history refs.
- Invented line numbers or quotes not found in the transcript.
- No expected skill named for a should-have-fired finding.
- No negative scope named for a should-not-have-fired finding.
- Category chosen without explaining why the nearest alternative is weaker.
- Edits made during diagnosis, or another manual skill invoked.
- Catching test marked verified without a run.
