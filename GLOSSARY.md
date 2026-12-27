# Glossary

Repo-specific terms used across the pipeline, plans and ADRs.

- **Skill snapshot** — A root skill folder copied verbatim from upstream; refreshed by sync, never edited in place.
- **Overlay / description override** — A local frontmatter description stored in `overrides/descriptions.json` and applied deterministically by sync; the skill body stays upstream.
- **Stage** — One of the seven pipeline phases: Recover, Discover, Define, Plan, Build, Verify, Learn.
- **Gate** — The explicit exit condition a stage must satisfy before the next stage starts.
- **Frontier** — The set of open decisions and unblocked tickets; empty means the stage or build can close.
- **Artifact** — A versioned file under `memory-bank/plans/<date>-<feature>/` that carries state between sessions.
- **Verification skill** — A project-local `verify-<app>/SKILL.md` generated from a template with Launch, Doctor, Drive, Evidence and Cleanup sections.
- **Evidence** — Recorded command output, artifact state or named manual check backing a `passes` flag or SESSION `Verified` field.
- **Held-out case** — An eval query kept out of description edits and used only to score trigger generalization.
- **Trigger case** — A labelled prompt (positive, near-miss negative, or mixed-language) that should or should not invoke a skill.
- **Near-miss negative** — A should-not-trigger prompt sharing keywords with a skill to test its boundary.
- **Outcome eval** — A deterministic check of the final artifact/state produced with a skill, not of the transcript path.
- **Payload** — The installable kit content (PIPELINE, templates, scripts, evals, bank skeleton, commands) copied into a target repo.
- **Copy-only** — Installation copies files and never executes skill-provided scripts or package managers.
- **Decision frontier round** — A Discover interview round that resolves facts by agent and decisions by Wed.
