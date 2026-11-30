# Research note: which files and phase names make a plan layer viable for a long-running agent

**Date:** 2026-11-30
**Author:** GLM-5.3
**Question:** Which files and phase names make the `memory-bank/plans/` layer more viable for a long-running agent working across context windows?

## Method

Fetch each primary source and verify the quotes the brief names. Direct reads succeeded for Anthropic, Spec Kit, BMAD and ArchDocs. The Cline page timed out twice from this environment; a reader mirror of the same page returned the file list, so the six core files are verified from the source text on 2026-11-30.

## Sources

| Source | URL | What it contributes | Verified |
|---|---|---|---|
| Cline Memory Bank | https://docs.cline.bot/best-practices/memory-bank | Six core files: `projectbrief.md`, `productContext.md`, `activeContext.md`, `systemPatterns.md`, `techContext.md`, `progress.md` | Direct via reader mirror; source copy: https://github.com/cline/cline/blob/main/docs/best-practices/memory-bank.mdx |
| Anthropic, Effective harnesses for long-running agents | https://www.anthropic.com/research/effective-harnesses-for-long-running-agents | Initializer agent, `init.sh`, progress file, feature list JSON with `passes`, git log, end-to-end verification | Direct, 2026-11-30 |
| GitHub Spec Kit, Agentic SDD | https://github.github.com/spec-kit/reference/agentic-sdd.html | constitution -> specify -> clarify -> plan -> checklist -> tasks -> analyze -> implement -> converge | Direct, 2026-11-30 |
| BMAD, How BMad Works | https://docs.bmad-method.org/start/how-bmad-works/ | Clarify -> Plan -> Build and verify -> Learn and adjust; story is end-to-end verifiable; ticket is the spec | Direct, 2026-11-30 |
| ArchDocs, design doc guide | https://archdocs.io/blog/how-to-write-a-software-design-doc | Design doc vs RFC vs ADR vs implementation plan; risks need detection; acceptance criteria need checks; work log and evidence separate from the plan | Direct, 2026-11-30 |

## Findings

1. **A small recovery core beats a large one.** Cline's bank is six flat markdown files with `projectbrief.md` as the foundation document; `activeContext.md` carries current focus. Source: Cline docs (URL above). The always-on set should stay four files, with everything else on demand. [Cline]
2. **One session reads state, not chat.** Anthropic's coding agent starts every session with `pwd`, the progress file, `feature_list.json` and `git log -20`, then runs a basic end-to-end test before new work. A durable, structured state file plus git history is the recovery mechanism. [Anthropic]
3. **"Done" must be a mutable, checkable field.** Anthropic marks every feature `"passes": false` and agents may only flip `passes` after verification; "It is unacceptable to remove or edit tests because this could lead to missing or buggy functionality." JSON resists model drift better than Markdown. A `verification.md` traceability table and a `features.json`-style field make done auditable. [Anthropic]
4. **Principles live in a constitution read by later phases.** Spec Kit's `/speckit.constitution` establishes "the guiding principles that every later phase is evaluated against". A repo-level `principles.md` gives every stage one non-negotiables list. [Spec Kit]
5. **Ambiguity gets a gate before planning.** Spec Kit's `/speckit.clarify` asks "up to five targeted questions" and encodes answers back into the spec; `analyze` is a read-only cross-artifact consistency check. A discovery artifact with research questions and owners serves this. [Spec Kit]
6. **The phase names exist already.** BMAD's loop is literally "Clarify -> Plan -> Build and verify -> Learn and adjust" (docs.bmad-method.org). "Build and verify" and "Learn and adjust" are established software-engineering terms, unlike "implement -> review -> memory write-back". [INFERENCE] The mapping is a judgement, not a standard. Renaming to Recover -> Discover -> Define -> Plan -> Build -> Verify -> Learn matches them. [BMAD]
7. **A story must be verifiable end to end.** BMAD defines a story as "one complete capability a person can verify end to end" and the ticket file as "the single source of truth at its level" so sessions never re-read transcripts. Tickets here must stay tracer slices carrying their own acceptance criteria. [BMAD]
8. **Risks need detection; criteria need checks.** ArchDocs: "A risk with no detection plan becomes an incident with no warning" and "If you can't say what would show it's false, nobody can verify it." A `risks.md` with a detection column and `verification.md` with a check per requirement carry this. [ArchDocs]
9. **Plans and records are different documents.** ArchDocs keeps the work log and evidence out of the draft so "nobody mistakes a plan for a record of what happened". The bank already splits plans/ from logs/; keep it that way. [ArchDocs]

## Proposed file set

| File | Role | Carried by |
|---|---|---|
| `discovery.md` | Discover-stage template: unknowns, research questions, decision log | plan folder |
| `principles.md` | Repo constitution; evaluated in every later stage | plan folder |
| `risks.md` | RAID-lite: risk, likelihood, impact, mitigation, detection, owner | plan folder |
| `verification.md` | Requirement -> ticket -> check -> evidence traceability + acceptance checklist | plan folder |
| `research/` | Verified findings from primary sources, one note per question | plan folder |

## Phase rename rationale

| Old | New | Why |
|---|---|---|
| Memory load | Recover | Names the purpose: resume state, not "load memory" [Anthropic, Cline] |
| Grill | Discover | Adds desk research; matches BMAD Clarify's intent [BMAD, Spec Kit clarify] |
| Spec | Define | Established term; "define requirements" [Spec Kit specify] |
| Tickets | Plan | Matches BMAD/Spec Kit "plan" [BMAD, Spec Kit] |
| Implement | Build | Matches BMAD "Build and verify" [BMAD] |
| Review | Verify | Adds acceptance audit, not just code review [Anthropic e2e, ArchDocs criteria] |
| Memory write-back | Learn | Matches BMAD "Learn and adjust" [BMAD] |

## Gaps in the current bank

- No research artifact: findings live only in chat, unverifiable.
- No risk register: risks appear ad hoc in prose.
- No traceability: "done" has no requirement-to-check chain.
- No constitution: non-negotiables are scattered across AGENTS.md, README and PIPELINE.md.
- Phase names are bespoke, so older artifacts and external readers mismatch.

## Recommendations

- **P0** Add `verification.md` with a `passes`-style field; without it, done stays unauditable. [Anthropic]
- **P0** Add `discovery.md` and `research/` so discovery claims cite sources. [Spec Kit]
- **P1** Add `risks.md` with a detection column. [ArchDocs]
- **P1** Rename phases to Recover/Discover/Define/Plan/Build/Verify/Learn with a mapping line. [BMAD]
- **P2** Add `principles.md` as a constitution, linking rather than duplicating AGENTS.md. [Spec Kit]

## Confidence

High on all five. Anthropic, Spec Kit, BMAD and ArchDocs were read directly; the Cline file list came from a reader mirror of the same docs page. The mirror is one step removed from the live page, so treat Cline as high-medium.

## Open questions

- Should `verification.md`'s traceability eventually move to a machine-readable `features.json`? [INFERENCE] JSON resisted model tampering in Anthropic's tests, but the bank is Markdown-first.
- Is a separate initializer "run zero" needed here, or is `install.sh` + `init_memory_bank.py` already that? [INFERENCE] The repo has one; likely already covered.
- Does BMAD-style HITL marking (`hitl`) belong in tickets? Only if non-code work appears in stories.
