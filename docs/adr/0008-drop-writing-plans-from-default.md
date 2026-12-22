# ADR 0008: Drop writing-plans from the default bundle

**Status:** Accepted (2026-12-22)

## Context

`writing-plans` (from `obra/superpowers`) requires three unbundled skills: `superpowers:using-git-worktrees`, `superpowers:subagent-driven-development` and `superpowers:executing-plans`. It also writes plans to `docs/superpowers/plans/`, conflicting with this kit's authoritative `memory-bank/plans/` convention. The local copy matched upstream HEAD, so the broken references are upstream, not a sync error. The skill is automatic (not `disable-model-invocation`) and overlaps `to-spec`/`to-tickets` trigger language; it also lacks `agents/openai.yaml`. Only its optional Define use was documented, and `/plan` already writes the authoritative plan.

## Decision

- Remove `writing-plans` from the default bundle and move it to `optional/writing-plans/`.
- Do not install it, list it as bundled, or count it in the bundled skill count; bundled count becomes 17.
- Update `MANIFEST.md`, `NOTICE.md`, installer lists, eval coverage and verification counts to the 17-skill set.
- Do not bundle its `superpowers:*` dependencies or rewrite its body in this increment.

## Consequences

- The default kit has no hard references to unbundled skills.
- Plan authoring has one authoritative home: `memory-bank/plans/`.
- Users who still want the upstream plan format can install it explicitly from `optional/`, accepting the external dependency.
- Trigger collisions and the missing `agents/openai.yaml` move out of the default surface.
- Counts, manifests and tests must be updated together so no check pins 18.

## Links

- `memory-bank/plans/2026-12-22-mega-improvement/research/skill-metadata-inventory-2026-12-22.md`
- `memory-bank/plans/2026-12-22-mega-improvement/research/primary-sources-2026-12-22.md` (finding 19)
- `MANIFEST.md`
- `NOTICE.md`
