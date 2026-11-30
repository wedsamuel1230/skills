# Live trigger eval

**Model:** `opencode-go/deepseek-v4.1-flash:low`

| # | Prompt | Expected | Chosen | Result |
|---|---|---|---|---|
| 1 | recover the state from the memory bank and tell me the next  | `/recover` | `/recover` | pass |
| 2 | grill me on this idea and research primary sources; keep it  | `/discover` | `/discover` | pass |
| 3 | turn the discovery notes into a spec with test seams | `/define` | `/define` | pass |
| 4 | split the spec into tracer tickets with blocking edges | `/plan` | `/plan` | pass |
| 5 | build one ticket with TDD in a fresh context | `/build` | `/build` | pass |
| 6 | audit the acceptance rows and review the diff | `/verify` | `/verify` | pass |
| 7 | converge the code against the spec and append any gaps | `/converge` | `/converge` | pass |
| 8 | write the session record, verified evidence and lessons | `/learn` | `/learn` | pass |
| 9 | route this task through the pipeline and start at the earlie | `/pipeline` | `/pipeline` | pass |
| 10 | set up the issue tracker, triage labels and domain docs for  | `/setup` | `/setup` | pass |

**Result:** 10/10 matched.

