# Live trigger eval

- Date: 2026-12-23
- Model: `opencode-go/deepseek-v4.1-flash`
- Harness: `omp` at `C:\Users\samue\.local\bin\omp.EXE`
- Trials per case: 3
- Cases: 32
- Menu: real model-visible (8 skills); 9 manual-only excluded
- Model-visible skills: `code-review`, `codebase-design`, `domain-modeling`, `grilling`, `memory-bank-management`, `research`, `tdd`, `writing-for-agents`
- Manual-only skills excluded: `grill-with-docs`, `handoff`, `implement`, `implement-spec`, `retro`, `setup-matt-pocock-skills`, `to-spec`, `to-tickets`, `triage`
- Skipped manual-only cases: 36
- Errors recorded: 0
- Errored trials: 0/96

| Case | Skill | Expect | Split | Lang | Pass rate | Choices |
|---|---|---|---|---|---:|---|
| grilling-pos-en-train | `grilling` | trigger | train | en | 3/3 | grilling, grilling, grilling |
| grilling-neg-en-train | `grilling` | not_trigger | train | en | 3/3 | research, research, research |
| grilling-yue-held | `grilling` | trigger | held-out | yue | 3/3 | grilling, grilling, grilling |
| grilling-pos-en-extra-train | `grilling` | trigger | train | en | 3/3 | grilling, grilling, grilling |
| domain-modeling-pos-en-train | `domain-modeling` | trigger | train | en | 3/3 | domain-modeling, domain-modeling, domain-modeling |
| domain-modeling-neg-en-train | `domain-modeling` | not_trigger | train | en | 3/3 | codebase-design, codebase-design, codebase-design |
| domain-modeling-yue-held | `domain-modeling` | trigger | held-out | yue | 3/3 | domain-modeling, domain-modeling, domain-modeling |
| domain-modeling-pos-en-extra-train | `domain-modeling` | trigger | train | en | 3/3 | domain-modeling, domain-modeling, domain-modeling |
| research-pos-en-train | `research` | trigger | train | en | 3/3 | research, research, research |
| research-neg-en-train | `research` | not_trigger | train | en | 3/3 | grilling, grilling, grilling |
| research-mixed-held | `research` | trigger | held-out | mixed | 3/3 | research, research, research |
| research-pos-en-extra-held | `research` | trigger | held-out | en | 3/3 | research, research, research |
| tdd-pos-en-train | `tdd` | trigger | train | en | 3/3 | tdd, tdd, tdd |
| tdd-neg-en-train | `tdd` | not_trigger | train | en | 3/3 | code-review, code-review, code-review |
| tdd-mixed-held | `tdd` | trigger | held-out | mixed | 3/3 | tdd, tdd, tdd |
| tdd-pos-en-extra-train | `tdd` | trigger | train | en | 3/3 | tdd, tdd, tdd |
| code-review-pos-en-train | `code-review` | trigger | train | en | 3/3 | code-review, code-review, code-review |
| code-review-neg-en-train | `code-review` | not_trigger | train | en | 3/3 | none, none, none |
| code-review-mixed-held | `code-review` | trigger | held-out | mixed | 3/3 | code-review, code-review, code-review |
| code-review-pos-en-extra-train | `code-review` | trigger | train | en | 3/3 | code-review, code-review, code-review |
| memory-bank-management-pos-en-train | `memory-bank-management` | trigger | train | en | 3/3 | memory-bank-management, memory-bank-management, memory-bank-management |
| memory-bank-management-neg-en-train | `memory-bank-management` | not_trigger | train | en | 3/3 | writing-for-agents, writing-for-agents, writing-for-agents |
| memory-bank-management-mixed-held | `memory-bank-management` | trigger | held-out | mixed | 3/3 | memory-bank-management, memory-bank-management, memory-bank-management |
| memory-bank-management-pos-en-extra-held | `memory-bank-management` | trigger | held-out | en | 3/3 | memory-bank-management, memory-bank-management, memory-bank-management |
| codebase-design-pos-en-train | `codebase-design` | trigger | train | en | 3/3 | codebase-design, codebase-design, codebase-design |
| codebase-design-neg-en-train | `codebase-design` | not_trigger | train | en | 3/3 | domain-modeling, domain-modeling, domain-modeling |
| codebase-design-yue-held | `codebase-design` | not_trigger | held-out | yue | 3/3 | domain-modeling, domain-modeling, domain-modeling |
| codebase-design-pos-en-extra-held | `codebase-design` | trigger | held-out | en | 3/3 | codebase-design, codebase-design, codebase-design |
| writing-for-agents-pos-en-train | `writing-for-agents` | trigger | train | en | 3/3 | writing-for-agents, writing-for-agents, writing-for-agents |
| writing-for-agents-neg-en-train | `writing-for-agents` | not_trigger | train | en | 3/3 | none, none, none |
| writing-for-agents-mixed-held | `writing-for-agents` | trigger | held-out | mixed | 3/3 | writing-for-agents, writing-for-agents, writing-for-agents |
| writing-for-agents-pos-en-extra-held | `writing-for-agents` | trigger | held-out | en | 3/3 | writing-for-agents, writing-for-agents, writing-for-agents |

## Per-skill trigger pass rate

| Skill | Avg pass rate |
|---|---:|
| `code-review` | 1.00 |
| `codebase-design` | 1.00 |
| `domain-modeling` | 1.00 |
| `grilling` | 1.00 |
| `memory-bank-management` | 1.00 |
| `research` | 1.00 |
| `tdd` | 1.00 |
| `writing-for-agents` | 1.00 |

## Skipped manual-only cases

Excluded because `disable-model-invocation: true` (36 cases across 9 skills).

| Case | Skill | Expect | Split | Lang | Reason |
|---|---|---|---|---|---|
| grill-with-docs-pos-en-train | `grill-with-docs` | trigger | train | en | `disable-model-invocation: true` |
| grill-with-docs-neg-en-train | `grill-with-docs` | not_trigger | train | en | `disable-model-invocation: true` |
| grill-with-docs-mixed-held | `grill-with-docs` | trigger | held-out | mixed | `disable-model-invocation: true` |
| grill-with-docs-pos-en-extra-held | `grill-with-docs` | trigger | held-out | en | `disable-model-invocation: true` |
| to-spec-pos-en-train | `to-spec` | trigger | train | en | `disable-model-invocation: true` |
| to-spec-neg-en-train | `to-spec` | not_trigger | train | en | `disable-model-invocation: true` |
| to-spec-mixed-held | `to-spec` | not_trigger | held-out | mixed | `disable-model-invocation: true` |
| to-spec-pos-en-extra-train | `to-spec` | trigger | train | en | `disable-model-invocation: true` |
| to-tickets-pos-en-train | `to-tickets` | trigger | train | en | `disable-model-invocation: true` |
| to-tickets-neg-en-train | `to-tickets` | not_trigger | train | en | `disable-model-invocation: true` |
| to-tickets-yue-held | `to-tickets` | trigger | held-out | yue | `disable-model-invocation: true` |
| to-tickets-pos-en-extra-train | `to-tickets` | trigger | train | en | `disable-model-invocation: true` |
| implement-pos-en-train | `implement` | trigger | train | en | `disable-model-invocation: true` |
| implement-neg-en-train | `implement` | not_trigger | train | en | `disable-model-invocation: true` |
| implement-mixed-held | `implement` | trigger | held-out | mixed | `disable-model-invocation: true` |
| implement-pos-en-extra-train | `implement` | trigger | train | en | `disable-model-invocation: true` |
| implement-spec-pos-en-train | `implement-spec` | trigger | train | en | `disable-model-invocation: true` |
| implement-spec-neg-en-train | `implement-spec` | not_trigger | train | en | `disable-model-invocation: true` |
| implement-spec-mixed-held | `implement-spec` | trigger | held-out | mixed | `disable-model-invocation: true` |
| implement-spec-pos-en-extra-held | `implement-spec` | trigger | held-out | en | `disable-model-invocation: true` |
| retro-pos-en-train | `retro` | trigger | train | en | `disable-model-invocation: true` |
| retro-neg-en-train | `retro` | not_trigger | train | en | `disable-model-invocation: true` |
| retro-mixed-held | `retro` | trigger | held-out | mixed | `disable-model-invocation: true` |
| retro-pos-en-extra-held | `retro` | trigger | held-out | en | `disable-model-invocation: true` |
| handoff-pos-en-train | `handoff` | trigger | train | en | `disable-model-invocation: true` |
| handoff-neg-en-train | `handoff` | not_trigger | train | en | `disable-model-invocation: true` |
| handoff-mixed-held | `handoff` | trigger | held-out | mixed | `disable-model-invocation: true` |
| handoff-pos-en-extra-held | `handoff` | trigger | held-out | en | `disable-model-invocation: true` |
| setup-matt-pocock-skills-pos-en-train | `setup-matt-pocock-skills` | trigger | train | en | `disable-model-invocation: true` |
| setup-matt-pocock-skills-neg-en-train | `setup-matt-pocock-skills` | not_trigger | train | en | `disable-model-invocation: true` |
| setup-matt-pocock-skills-mixed-held | `setup-matt-pocock-skills` | trigger | held-out | mixed | `disable-model-invocation: true` |
| setup-matt-pocock-skills-pos-en-extra-held | `setup-matt-pocock-skills` | trigger | held-out | en | `disable-model-invocation: true` |
| triage-pos-en-train | `triage` | trigger | train | en | `disable-model-invocation: true` |
| triage-neg-en-train | `triage` | not_trigger | train | en | `disable-model-invocation: true` |
| triage-mixed-held | `triage` | trigger | held-out | mixed | `disable-model-invocation: true` |
| triage-pos-en-extra-held | `triage` | trigger | held-out | en | `disable-model-invocation: true` |
