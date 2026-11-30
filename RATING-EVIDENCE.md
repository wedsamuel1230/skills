# Rating evidence pack

Date: 2026-11-30
Target: the installed engineering skill set plus its operating pipeline.
Context: solo developer, omp harness, local git repo, long-term project work.
Two contexts are rated separately: single-session work and multi-session work.

No scores appear in this file. Score from the artifacts below.

External sources: S1 is the global `~/.omp/agent/AGENTS.md`; S16 `ask-matt` is not bundled. They explain the harness, not the kit; every other source is in this repo.

## Sources

| ID | Path | What it shows |
|---|---|---|
| S1 | `~/.omp/agent/AGENTS.md` | Always-on rules: short, pointer-based, task decomposition, closure states |
| S2 | `grilling/SKILL.md` | Rounds, decision frontier, facts are the agent's job |
| S3 | `grill-with-docs/SKILL.md` | Runs grilling + domain-modeling, leaves GLOSSARY/ADR trail |
| S4 | `domain-modeling/SKILL.md` | Glossary challenge, ADR criteria, inline writes |
| S5 | `to-spec/SKILL.md` | Synthesizes conversation into spec, publishes with `ready-for-agent` |
| S6 | `to-tickets/SKILL.md` | Vertical tracer tickets with blocking edges, user approval gate |
| S7 | `implement/SKILL.md` | Ticket work, TDD, typecheck, full suite once, code-review, commit |
| S8 | `implement-spec/SKILL.md` | Ticket graph, integration branch, fresh subagent per ticket, frontier |
| S9 | `tdd/SKILL.md` | Red-green-refactor discipline |
| S10 | `code-review/SKILL.md` | Standards + Spec axes, parallel fresh-context subagents |
| S11 | `retro/SKILL.md` | Environment improvements after a session |
| S12 | `handoff/SKILL.md` | Portable markdown handoff, suggested skills, no duplication |
| S13 | `memory-bank-management/SKILL.md` | Canonical read order, on-init/on-end/pre-compact, tags, archive, uv scripts |
| S14 | `memory-bank-management/references/file-formats.md` | SESSION entry requires `Verified` evidence; activeContext has recovery instructions |
| S15 | `setup-matt-pocock-skills/SKILL.md` | Per-repo tracker, triage labels, domain docs |
| S16 | `ask-matt/SKILL.md` (not bundled) | Main flow and context-hygiene rules; source of the phase-boundary model |

## Claims

### Decision survivability

- D1: Grill decisions become glossary terms and ADRs. S3 delegates to S4; S4 says write `GLOSSARY.md` inline and offer an ADR only for hard-to-reverse, surprising, trade-off decisions.
- D2: The spec is published to the tracker and labelled `ready-for-agent`. S5 step 3.
- D3: Tickets declare blocking edges and are published in dependency order. S6 steps 4-5.
- D4: Sessions record decisions as `[DEC]` and state as `activeContext.md`. S13 lifecycle hooks; S14 SESSION format.
- D5: Handoff exists for a new harness, directory or person. S12.

### Verification strength

- V1: TDD is the build primitive. S9; S7 calls it; S8 requires each implementer to call it.
- V2: Review is a separate two-axis pass with fresh-context subagents. S10.
- V3: The memory bank requires `Verified` to name a command and result, `Manual: <check>`, or `none`. S14.
- V4: `implement` runs typechecking regularly, single test files regularly, and the full suite once at the end. S7.
- V5: No mandatory fresh-context acceptance run against every acceptance criterion after each ticket; review is diff-based. S10.

### Context economy

- C1: Always-on `AGENTS.md` is short and points to guides. S1.
- C2: Skill descriptions are loaded in the system prompt; the observed catalog on 2026-11-30 lists hundreds of skills across many domains.
- C3: Skill bodies and references load only when reached. S1, S13.
- C4: Stages 1-3 deliberately share one context; stage 4 uses fresh contexts per ticket. S16 context hygiene; S8.

### Reuse leverage

- R1: Skills are reusable across repos and tasks. S2-S15.
- R2: `memory-bank/plans/` holds reusable spec, ticket, TDD and plan artifacts. S14 plans format.
- R3: `setup-matt-pocock-skills` makes the set per-repo configurable. S15.
- R4: `handoff` and `retro` are reusable session-boundary tools. S11, S12.

### Evidence and auditability

- E1: SESSION entries are dated and carry objective, actions, verified, decisions, lessons, status. S14.
- E2: Logs are per-day and searchable; archive keeps the index bounded. S13.
- E3: Specs and tickets live in the tracker; commits and review findings are separate records.
- E4: The memory bank does not require a commit SHA on every entry; evidence quality depends on the author.

### Maintenance cost

- M1: Three lifecycle hooks and an archive threshold are defined. S13.
- M2: uv scripts automate init, validate, archive, sync and distill. S13.
- M3: Sessions still need manual SESSION/log/lesson writes; the pipeline adds spec, ticket and plan files.
- M4: Skill copies drift from upstream unless refreshed. This repo is a snapshot.

## Known gaps

- No measured token count for the always-on catalog in this session.
- No independent acceptance run per ticket in the current `implement` skill.
- No automatic link from SESSION entries to commit SHAs.

## Revision after the independent pass

The independent pass scored the repo before these fixes. They are now closed:

- `RATING.md` exists.
- The memory-bank root files are filled, not bracketed templates.
- The bundle carries the dependency skills the pass flagged: `codebase-design`, `writing-for-agents`, `triage`, plus `research`.
- A SESSION entry with `Verified` exists, and `logs/2026-11-30.md` exists.
- `scripts/verify.sh` runs from a fresh `git archive` copy.

The structured rubric below is a method score. The current measurement is the plain-agent rating in `RATING.md`.
