# Live trigger eval

- Date: 2026-12-23
- Model: `github-copilot/gpt-4o-mini`
- Harness: `omp` at `C:\Users\samue\.local\bin\omp.EXE`
- Trials per case: 2
- Cases: 12
- Errors recorded: 8
- Errored trials: 4/24

| Case | Skill | Expect | Split | Lang | Pass rate | Choices |
|---|---|---|---|---|---:|---|
| grilling-pos-en-train | `grilling` | trigger | train | en | 2/2 | grilling, grilling |
| grilling-neg-en-train | `grilling` | not_trigger | train | en | 1/2 | research, ? |
| grilling-yue-held | `grilling` | trigger | held-out | yue | 2/2 | grilling, grilling |
| grilling-pos-en-extra-train | `grilling` | trigger | train | en | 2/2 | grilling, grilling |
| grill-with-docs-pos-en-train | `grill-with-docs` | trigger | train | en | 2/2 | grill-with-docs, grill-with-docs |
| grill-with-docs-neg-en-train | `grill-with-docs` | not_trigger | train | en | 2/2 | domain-modeling, domain-modeling |
| grill-with-docs-mixed-held | `grill-with-docs` | trigger | held-out | mixed | 2/2 | grill-with-docs, grill-with-docs |
| grill-with-docs-pos-en-extra-held | `grill-with-docs` | trigger | held-out | en | 1/2 | ?, grill-with-docs |
| domain-modeling-pos-en-train | `domain-modeling` | trigger | train | en | 1/2 | domain-modeling, ? |
| domain-modeling-neg-en-train | `domain-modeling` | not_trigger | train | en | 1/2 | codebase-design, ? |
| domain-modeling-yue-held | `domain-modeling` | trigger | held-out | yue | 2/2 | domain-modeling, domain-modeling |
| domain-modeling-pos-en-extra-train | `domain-modeling` | trigger | train | en | 0/2 | grill-with-docs, grill-with-docs |

## Per-skill trigger pass rate

| Skill | Avg pass rate |
|---|---:|
| `domain-modeling` | 0.50 |
| `grill-with-docs` | 0.88 |
| `grilling` | 0.88 |
