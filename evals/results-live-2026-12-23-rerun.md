# Live trigger eval

- Date: 2026-12-23
- Model: `opencode-go/deepseek-v4.1-flash`
- Harness: `omp` at `C:\Users\samue\.local\bin\omp.EXE`
- Trials per case: 3
- Cases: 68
- Errors recorded: 0
- Errored trials: 0/204

| Case | Skill | Expect | Split | Lang | Pass rate | Choices |
|---|---|---|---|---|---:|---|
| grilling-pos-en-train | `grilling` | trigger | train | en | 3/3 | grilling, grilling, grilling |
| grilling-neg-en-train | `grilling` | not_trigger | train | en | 3/3 | research, research, research |
| grilling-yue-held | `grilling` | trigger | held-out | yue | 3/3 | grilling, grilling, grilling |
| grilling-pos-en-extra-train | `grilling` | trigger | train | en | 3/3 | grilling, grilling, grilling |
| grill-with-docs-pos-en-train | `grill-with-docs` | trigger | train | en | 3/3 | grill-with-docs, grill-with-docs, grill-with-docs |
| grill-with-docs-neg-en-train | `grill-with-docs` | not_trigger | train | en | 3/3 | domain-modeling, domain-modeling, domain-modeling |
| grill-with-docs-mixed-held | `grill-with-docs` | trigger | held-out | mixed | 3/3 | grill-with-docs, grill-with-docs, grill-with-docs |
| grill-with-docs-pos-en-extra-held | `grill-with-docs` | trigger | held-out | en | 3/3 | grill-with-docs, grill-with-docs, grill-with-docs |
| domain-modeling-pos-en-train | `domain-modeling` | trigger | train | en | 3/3 | domain-modeling, domain-modeling, domain-modeling |
| domain-modeling-neg-en-train | `domain-modeling` | not_trigger | train | en | 3/3 | codebase-design, codebase-design, codebase-design |
| domain-modeling-yue-held | `domain-modeling` | trigger | held-out | yue | 3/3 | domain-modeling, domain-modeling, domain-modeling |
| domain-modeling-pos-en-extra-train | `domain-modeling` | trigger | train | en | 3/3 | domain-modeling, domain-modeling, domain-modeling |
| research-pos-en-train | `research` | trigger | train | en | 3/3 | research, research, research |
| research-neg-en-train | `research` | not_trigger | train | en | 3/3 | grilling, grilling, grilling |
| research-mixed-held | `research` | trigger | held-out | mixed | 3/3 | research, research, research |
| research-pos-en-extra-held | `research` | trigger | held-out | en | 3/3 | research, research, research |
| to-spec-pos-en-train | `to-spec` | trigger | train | en | 3/3 | to-spec, to-spec, to-spec |
| to-spec-neg-en-train | `to-spec` | not_trigger | train | en | 3/3 | to-tickets, to-tickets, to-tickets |
| to-spec-mixed-held | `to-spec` | not_trigger | held-out | mixed | 3/3 | grilling, grilling, grilling |
| to-spec-pos-en-extra-train | `to-spec` | trigger | train | en | 3/3 | to-spec, to-spec, to-spec |
| to-tickets-pos-en-train | `to-tickets` | trigger | train | en | 3/3 | to-tickets, to-tickets, to-tickets |
| to-tickets-neg-en-train | `to-tickets` | not_trigger | train | en | 3/3 | to-spec, to-spec, to-spec |
| to-tickets-yue-held | `to-tickets` | trigger | held-out | yue | 3/3 | to-tickets, to-tickets, to-tickets |
| to-tickets-pos-en-extra-train | `to-tickets` | trigger | train | en | 3/3 | to-tickets, to-tickets, to-tickets |
| implement-pos-en-train | `implement` | trigger | train | en | 2/3 | implement, implement, none |
| implement-neg-en-train | `implement` | not_trigger | train | en | 3/3 | code-review, code-review, code-review |
| implement-mixed-held | `implement` | trigger | held-out | mixed | 3/3 | implement, implement, implement |
| implement-pos-en-extra-train | `implement` | trigger | train | en | 3/3 | implement, implement, implement |
| implement-spec-pos-en-train | `implement-spec` | trigger | train | en | 3/3 | implement-spec, implement-spec, implement-spec |
| implement-spec-neg-en-train | `implement-spec` | not_trigger | train | en | 3/3 | implement, implement, implement |
| implement-spec-mixed-held | `implement-spec` | trigger | held-out | mixed | 3/3 | implement-spec, implement-spec, implement-spec |
| implement-spec-pos-en-extra-held | `implement-spec` | trigger | held-out | en | 3/3 | implement-spec, implement-spec, implement-spec |
| tdd-pos-en-train | `tdd` | trigger | train | en | 3/3 | tdd, tdd, tdd |
| tdd-neg-en-train | `tdd` | not_trigger | train | en | 3/3 | code-review, code-review, code-review |
| tdd-mixed-held | `tdd` | trigger | held-out | mixed | 3/3 | tdd, tdd, tdd |
| tdd-pos-en-extra-train | `tdd` | trigger | train | en | 3/3 | tdd, tdd, tdd |
| code-review-pos-en-train | `code-review` | trigger | train | en | 3/3 | code-review, code-review, code-review |
| code-review-neg-en-train | `code-review` | not_trigger | train | en | 3/3 | none, none, none |
| code-review-mixed-held | `code-review` | trigger | held-out | mixed | 3/3 | code-review, code-review, code-review |
| code-review-pos-en-extra-train | `code-review` | trigger | train | en | 3/3 | code-review, code-review, code-review |
| retro-pos-en-train | `retro` | trigger | train | en | 3/3 | retro, retro, retro |
| retro-neg-en-train | `retro` | not_trigger | train | en | 3/3 | code-review, code-review, code-review |
| retro-mixed-held | `retro` | trigger | held-out | mixed | 3/3 | retro, retro, retro |
| retro-pos-en-extra-held | `retro` | trigger | held-out | en | 3/3 | retro, retro, retro |
| handoff-pos-en-train | `handoff` | trigger | train | en | 3/3 | handoff, handoff, handoff |
| handoff-neg-en-train | `handoff` | not_trigger | train | en | 3/3 | memory-bank-management, memory-bank-management, memory-bank-management |
| handoff-mixed-held | `handoff` | trigger | held-out | mixed | 3/3 | handoff, handoff, handoff |
| handoff-pos-en-extra-held | `handoff` | trigger | held-out | en | 3/3 | handoff, handoff, handoff |
| memory-bank-management-pos-en-train | `memory-bank-management` | trigger | train | en | 3/3 | memory-bank-management, memory-bank-management, memory-bank-management |
| memory-bank-management-neg-en-train | `memory-bank-management` | not_trigger | train | en | 3/3 | handoff, handoff, handoff |
| memory-bank-management-mixed-held | `memory-bank-management` | trigger | held-out | mixed | 3/3 | memory-bank-management, memory-bank-management, memory-bank-management |
| memory-bank-management-pos-en-extra-held | `memory-bank-management` | trigger | held-out | en | 3/3 | memory-bank-management, memory-bank-management, memory-bank-management |
| setup-matt-pocock-skills-pos-en-train | `setup-matt-pocock-skills` | trigger | train | en | 3/3 | setup-matt-pocock-skills, setup-matt-pocock-skills, setup-matt-pocock-skills |
| setup-matt-pocock-skills-neg-en-train | `setup-matt-pocock-skills` | not_trigger | train | en | 3/3 | triage, triage, triage |
| setup-matt-pocock-skills-mixed-held | `setup-matt-pocock-skills` | trigger | held-out | mixed | 3/3 | setup-matt-pocock-skills, setup-matt-pocock-skills, setup-matt-pocock-skills |
| setup-matt-pocock-skills-pos-en-extra-held | `setup-matt-pocock-skills` | trigger | held-out | en | 3/3 | setup-matt-pocock-skills, setup-matt-pocock-skills, setup-matt-pocock-skills |
| triage-pos-en-train | `triage` | trigger | train | en | 3/3 | triage, triage, triage |
| triage-neg-en-train | `triage` | not_trigger | train | en | 3/3 | grilling, grilling, grilling |
| triage-mixed-held | `triage` | trigger | held-out | mixed | 3/3 | triage, triage, triage |
| triage-pos-en-extra-held | `triage` | trigger | held-out | en | 3/3 | triage, triage, triage |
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
| `grill-with-docs` | 1.00 |
| `grilling` | 1.00 |
| `handoff` | 1.00 |
| `implement` | 0.92 |
| `implement-spec` | 1.00 |
| `memory-bank-management` | 1.00 |
| `research` | 1.00 |
| `retro` | 1.00 |
| `setup-matt-pocock-skills` | 1.00 |
| `tdd` | 1.00 |
| `to-spec` | 1.00 |
| `to-tickets` | 1.00 |
| `triage` | 1.00 |
| `writing-for-agents` | 1.00 |
