# ADR 0006: Trigger evals and description overrides

**Status:** Accepted (2026-12-22)

## Context

`evals/cases.json` held 10 static command-routing cases covering 8 of 18 skills. It had no negative or near-miss prompts, no Cantonese/mixed-language prompts, no outcome checks and results dated only 2026-11-30. The static matrix only verified that a prompt contains its own declared trigger. All 18 descriptions were English with zero explicit negative boundaries, while Discover and Build skills overlap heavily. Agentskills.io guidance calls for positives plus near-miss negatives, varied phrasing, 3 trials, ~60/40 train/held-out split and held-out validation. Codex CLI omits descriptions by default (names/locations only), so skill names must also be self-describing. Because root skill folders are upstream snapshots, local trigger wording cannot be edited in place.

## Decision

- Upgrade `evals/` to per-skill trigger cases covering all bundled skills with positive, near-miss negative, and Cantonese/mixed-language cases, marked train or held-out, with 3-trial live runner support. A live paid run may remain parked until budget approval.
- Add deterministic outcome evals for kit gates (artifact state, fail-closed `features.json`, installer output).
- Add `overrides/descriptions.json` as the single source of truth for local frontmatter description overrides, applied deterministically by sync; skill bodies remain upstream snapshots.
- Add negative boundaries (`Do not use for...`) and short Cantonese trigger phrases within the 5,000-character total description budget. (Budget note: raised to 7,000 characters with the local wed-mode pack; see ADR 0010.)
- Document local description adaptation in `NOTICE.md`.
- Keep explicit manual-only policy paired across formats: `disable-model-invocation: true` and `agents/openai.yaml` `policy.allow_implicit_invocation: false`.
- No new Matt/Pocock or pstack skills enter until outcome evals justify them.

## Consequences

- Trigger claims become measurable per skill, including cross-lingual behavior.
- Upstream sync stays byte-exact for skill bodies; only declared descriptions differ, visibly documented.
- Held-out cases must not be used to tune descriptions, or the evidence is contaminated.
- Codex remains name-first; explicit `$skill` usage is documented.
- Eval results must record model, harness, date and trial count; single-run pass rates are not accepted as lift evidence.

## Links

- `memory-bank/plans/2026-12-22-mega-improvement/research/skill-metadata-inventory-2026-12-22.md`
- `memory-bank/plans/2026-12-22-mega-improvement/research/primary-sources-2026-12-22.md` (findings 1-9)
- Agentskills description optimization: <https://agentskills.io/skill-creation/optimizing-descriptions>
- Anthropic eval methodology: <https://www.anthropic.com/research/demystifying-evals-for-ai-agents>
