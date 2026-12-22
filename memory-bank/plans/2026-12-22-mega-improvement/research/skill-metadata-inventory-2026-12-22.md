# Skill metadata inventory — 2026-12-22

Read-only inventory of all 18 root skill folders at `f0373f8` (`main`). Description lengths are the frontmatter `description` scalar: raw YAML scalar chars (excluding outer quotes) / decoded display chars; words are whitespace-separated tokens of the decoded string. `agents/openai.yaml` and folder `LICENSE` checked with filesystem globs. Source repo/path from `sources.json:1-44`.

## Per-skill metadata

| Skill | Source repo / path | Frontmatter keys | Description chars (raw/display) | Words | disable-model-invocation | agents/openai.yaml | LICENSE | Unbundled external skill refs |
|---|---|---:|---:|---:|---|---|---|---|
| `code-review` | `mattpocock/skills` / `skills/engineering/code-review` | `name`, `description` | 419 / 417 | 68 | no | yes | no | none |
| `codebase-design` | `mattpocock/skills` / `skills/engineering/codebase-design` | `name`, `description` | 265 / 265 | 40 | no | yes | no | none |
| `domain-modeling` | `mattpocock/skills` / `skills/engineering/domain-modeling` | `name`, `description` | 151 / 151 | 23 | no | yes | no | none |
| `grill-with-docs` | `mattpocock/skills` / `skills/engineering/grill-with-docs` | `name`, `description`, `disable-model-invocation` | 106 / 106 | 19 | yes | yes | no | none |
| `grilling` | `mattpocock/skills` / `skills/productivity/grilling` | `name`, `description` | 152 / 152 | 25 | no | yes | no | none |
| `handoff` | `mattpocock/skills` / `skills/productivity/handoff` | `name`, `description`, `argument-hint`, `disable-model-invocation` | 86 / 86 | 14 | yes | yes | no | none |
| `implement` | `mattpocock/skills` / `skills/engineering/implement` | `name`, `description`, `disable-model-invocation` | 60 / 60 | 13 | yes | yes | no | none |
| `implement-spec` | `mattpocock/skills` / `skills/engineering/implement-spec` | `name`, `description`, `disable-model-invocation` | 57 / 57 | 9 | yes | yes | no | none |
| `memory-bank-management` | `wedsamuel1230/hook` / `.agents/skills/memory-bank-management` | `name`, `description` | 177 / 177 | 20 | no | no | yes (`LICENSE`) | none |
| `research` | `mattpocock/skills` / `skills/engineering/research` | `name`, `description` | 238 / 238 | 39 | no | yes | no | none |
| `retro` | `mattpocock/skills` / `skills/engineering/retro` | `name`, `description`, `disable-model-invocation` | 44 / 44 | 7 | yes | yes | no | none |
| `setup-matt-pocock-skills` | `mattpocock/skills` / `skills/engineering/setup-matt-pocock-skills` | `name`, `description`, `disable-model-invocation` | 180 / 180 | 29 | yes | yes | no | `/wayfinder`, `/improve-codebase-architecture` (reference docs) |
| `tdd` | `mattpocock/skills` / `skills/engineering/tdd` | `name`, `description` | 149 / 149 | 20 | no | yes | no | none |
| `to-spec` | `mattpocock/skills` / `skills/engineering/to-spec` | `name`, `description`, `disable-model-invocation` | 149 / 149 | 24 | yes | yes | no | none |
| `to-tickets` | `mattpocock/skills` / `skills/engineering/to-tickets` | `name`, `description`, `disable-model-invocation` | 247 / 247 | 41 | yes | yes | no | none |
| `triage` | `mattpocock/skills` / `skills/engineering/triage` | `name`, `description`, `disable-model-invocation` | 136 / 136 | 21 | yes | yes | no | none |
| `writing-for-agents` | `mattpocock/skills` / `skills/productivity/writing-for-agents` | `name`, `description` | 103 / 103 | 15 | no | yes | no | none |
| `writing-plans` | `obra/superpowers` / `skills/writing-plans` | `name`, `description` | 84 / 84 | 15 | no | no | no | `superpowers:using-git-worktrees`, `superpowers:subagent-driven-development`, `superpowers:executing-plans` |

Totals: **2,803 raw description chars (2,801 displayed)**; 9/18 have `disable-model-invocation: true`; 16/18 have `agents/openai.yaml`; 1/18 has a folder `LICENSE`.

### Description excerpts / trigger surface

- `grilling` (`grilling/SKILL.md:3`): “Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases.”
- `grill-with-docs` (`grill-with-docs/SKILL.md:3`): “A relentless interview to sharpen a plan or design, which also creates docs (ADR's and glossary) as we go.”
- `domain-modeling` (`domain-modeling/SKILL.md:3`): “Build and sharpen a project's domain model. Use when discussing codebase terminology, writing or editing a GLOSSARY.md, or recording or editing an ADR.”
- `research` (`research/SKILL.md:3`): “Investigate a question against high-trust primary sources and capture the findings as a Markdown file in the repo. Use when the user wants a topic researched, docs or API facts gathered, or reading legwork delegated to a background agent.”
- `to-spec` (`to-spec/SKILL.md:3`): “Turn the current conversation into a spec and publish it to the project issue tracker: no interview, just synthesis of what you've already discussed.”
- `writing-plans` (`writing-plans/SKILL.md:3`): “Use when you have a spec or requirements for a multi-step task, before touching code”
- `to-tickets` (`to-tickets/SKILL.md:3`): “Break a plan, spec, or the current conversation into a set of tracer-bullet tickets, each declaring its blocking edges, published to the configured tracker …”
- `implement` (`implement/SKILL.md:3`): “Implement a piece of work based on a spec or set of tickets.”
- `implement-spec` (`implement-spec/SKILL.md:3`): “Implement the result of /to-spec and /to-tickets in code.”
- `tdd` (`tdd/SKILL.md:3`): “Test-driven development. Use when the user wants to build features or fix bugs test-first, mentions "red-green-refactor", or wants integration tests.”
- `code-review` (`code-review/SKILL.md:3`): “Review the changes since a fixed point … Use when the user wants to review a branch, a PR, work-in-progress changes, or asks to \"review since X\".”
- `triage` (`triage/SKILL.md:3`): “Move issues and external PRs through a state machine of triage roles, categorise, verify, grill if needed, and write agent-ready briefs.”

## Unbundled external skill references

1. **`writing-plans` — confirmed broken dependency** (not bundled, `MANIFEST.md:14,30`; `NOTICE.md:11`):
   - `writing-plans/SKILL.md:14`: `superpowers:using-git-worktrees`
   - `writing-plans/SKILL.md:59,201`: `superpowers:subagent-driven-development`
   - `writing-plans/SKILL.md:59,204`: `superpowers:executing-plans`
   - Also writes plans to `docs/superpowers/plans/` at `writing-plans/SKILL.md:16,189,198`, conflicting with the kit's `memory-bank/plans/` convention.
2. **`setup-matt-pocock-skills` — references optional unbundled skills in reference docs** (not in MANIFEST):
   - `setup-matt-pocock-skills/domain.md:11`: `/improve-codebase-architecture` (alongside bundled `/domain-modeling`, `/grill-with-docs`)
   - `setup-matt-pocock-skills/issue-tracker-github.md:43,45-46`: `/wayfinder`
   - `setup-matt-pocock-skills/issue-tracker-gitlab.md:39,41-42,44`: `/wayfinder`
   - `setup-matt-pocock-skills/issue-tracker-local.md:23`: `/wayfinder`
3. All other `Skill tool` references point to **bundled** skills and are internally resolvable: `grill-with-docs` → `grilling`/`domain-modeling`; `implement` → `tdd`/`code-review`; `implement-spec` → `tdd`/`code-review`; `tdd` → `codebase-design`; `retro` → `writing-for-agents`; `triage` → `grilling`/`domain-modeling` (`grep -rn "Skill tool" */SKILL.md`).

## Description overlap risks

| Group | Overlapping trigger phrases / likely confusion | Assessment |
|---|---|---|
| `grilling` / `grill-with-docs` / `domain-modeling` / `research` | All four are Discover-stage words: “grill”, “relentless interview”, “plan/design”, “domain/glossary/ADR”, “research/primary sources”. `grilling` says “Use when … 'grill' trigger phrases”; `grill-with-docs` says “relentless interview to sharpen a plan or design” and calls both `grilling` and `domain-modeling`; `domain-modeling` owns `GLOSSARY.md`/ADR that `grill-with-docs` creates; `research` and `grilling` both cover fact-finding (`discover.md` prompt mentions both). | **High overlap.** `grill-with-docs` is manual-only, which filters auto-trigger, but manual routing and LLM choice still collide; no negative triggers. |
| `to-spec` / `writing-plans` | Both consume “spec”/“requirements”/“plan”; `writing-plans` fires automatically on “spec or requirements for a multi-step task, before touching code” (`writing-plans/SKILL.md:3`), `to-spec` fires on conversation → spec (`to-spec/SKILL.md:3`). `to-spec` is manual-only; `writing-plans` is auto and writes `docs/superpowers/plans/` while `/define` expects `memory-bank/plans/<feature>/spec.md`. | **High overlap** plus artifact-path conflict. |
| `to-tickets` | Contains “plan”, “spec”, “current conversation”, “tickets”, “blocking edges”, “tracker”; overlaps `to-spec` (spec), `writing-plans` (plan), and `setup-matt-pocock-skills` (tracker). Manual-only flag mitigates auto-trigger, but description is the longest of the set (247 chars) and has no “do not use for…” boundary. | **Medium-high overlap.** |
| `implement` / `implement-spec` / `tdd` | All are build words: `implement`/`implement-spec` both say “implement … spec/tickets” (`implement/SKILL.md:3`, `implement-spec/SKILL.md:3`); `tdd` auto-triggers on “build features”, “fix bugs”, “test-first”, “integration tests” (`tdd/SKILL.md:3`) and `implement` calls `tdd` (`implement/SKILL.md:11`). `implement-spec` also names `/to-spec` and `/to-tickets` in its description. | **High overlap** between the two manual implement skills; `tdd` may preempt a build request before `implement`. |
| `code-review` | Broad “review the changes … review a branch, a PR, work-in-progress changes … review since X” (`code-review/SKILL.md:3`); `implement`/`implement-spec` also tell the agent to call `code-review`; `/verify` and `/converge` both map to `code-review` in `evals/cases.json`. “review” can also be read as design/doc review rather than diff review. | **Medium-high overlap** at command/skill boundary and with general “review” prompts. |
| `triage` / `grilling` | `triage` description includes “grill if needed” (`triage/SKILL.md:3`) and its body calls `grilling` + `domain-modeling` (`triage/SKILL.md:76`); `grilling` says it triggers on any “grill” phrase (`grilling/SKILL.md:3`). User requests about issues/PRs that say “grill” can be captured by `grilling`; issue/bug wording is shared with triage’s state-machine role. | **Medium-high overlap**; `triage` is manual-only, `grilling` is auto. |

## Eval coverage gap (`evals/cases.json`)

10 cases reference only **8 distinct skills**: `memory-bank-management`, `grill-with-docs`, `to-spec`, `to-tickets`, `implement`, `code-review` (2 cases), `grilling` (only as the `pipeline` route expectation), `setup-matt-pocock-skills`. Note `grilling` is only asserted on the generic `"route this task through the pipeline..."` case, not a direct grilling prompt.

**Missing from `evals/cases.json` (10 of 18):** `domain-modeling`, `implement-spec`, `tdd`, `retro`, `handoff`, `writing-plans`, `research`, `triage`, `codebase-design`, `writing-for-agents`.

## Concise summary table

| Skill | Description chars | Words | Manual-only | `openai.yaml` | `LICENSE` | Eval case? | Unbundled ref? |
|---|---:|---:|---|---|---|---|---|
| code-review | 417 | 68 | no | yes | no | yes | no |
| codebase-design | 265 | 40 | no | yes | no | **no** | no |
| domain-modeling | 151 | 23 | no | yes | no | **no** | no |
| grill-with-docs | 106 | 19 | yes | yes | no | yes | no |
| grilling | 152 | 25 | no | yes | no | yes (route) | no |
| handoff | 86 | 14 | yes | yes | no | **no** | no |
| implement | 60 | 13 | yes | yes | no | yes | no |
| implement-spec | 57 | 9 | yes | yes | no | **no** | no |
| memory-bank-management | 177 | 20 | no | **no** | yes | yes | no |
| research | 238 | 39 | no | yes | no | **no** | no |
| retro | 44 | 7 | yes | yes | no | **no** | no |
| setup-matt-pocock-skills | 180 | 29 | yes | yes | no | yes | **yes** |
| tdd | 149 | 20 | no | yes | no | **no** | no |
| to-spec | 149 | 24 | yes | yes | no | yes | no |
| to-tickets | 247 | 41 | yes | yes | no | yes | no |
| triage | 136 | 21 | yes | yes | no | **no** | no |
| writing-for-agents | 103 | 15 | no | yes | no | **no** | no |
| writing-plans | 84 | 15 | no | **no** | no | **no** | **yes (`superpowers:*`)** |

## Top 6 findings

1. **`writing-plans` is the only hard unbundled dependency:** `superpowers:using-git-worktrees`, `superpowers:subagent-driven-development`, and `superpowers:executing-plans` are required at `writing-plans/SKILL.md:14,59,201,204`; the skill also writes `docs/superpowers/plans/` (`:16,189,198`) rather than `memory-bank/plans/`.
2. **`setup-matt-pocock-skills` has softer unbundled references:** `/wayfinder` and `/improve-codebase-architecture` appear only in reference docs (`issue-tracker-*.md`, `domain.md:11`), not required by the main flow, but both are absent from the bundle.
3. **Metadata gaps:** 2/18 skills lack `agents/openai.yaml` (`memory-bank-management`, `writing-plans`), and 17/18 skill folders lack a folder `LICENSE` (only `memory-bank-management/LICENSE` exists).
4. **Description budget is modest but uneven:** total 2,803 raw chars; longest `code-review` 419 chars/68 words and `to-tickets` 247 chars/41 words, while `retro` is only 44 chars/7 words and `implement-spec` 57 chars/9 words — short descriptions give a weak trigger surface.
5. **Trigger collisions are concentrated in Discover and Build:** `grilling`/`grill-with-docs`/`domain-modeling`/`research` share plan/interview/glossary/primary-source language; `implement`/`implement-spec`/`tdd` share build/spec/test language; `to-spec`/`writing-plans`/`to-tickets` share plan/spec text. No description contains an explicit negative trigger (`do not use for…`).
6. **Eval coverage is 8/18 skills, with 10 missing:** `domain-modeling`, `implement-spec`, `tdd`, `retro`, `handoff`, `writing-plans`, `research`, `triage`, `codebase-design`, `writing-for-agents`; `grilling` is only exercised indirectly through the `/pipeline` case.
