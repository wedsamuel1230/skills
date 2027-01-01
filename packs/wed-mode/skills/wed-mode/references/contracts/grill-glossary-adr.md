# Grill glossary and ADR contract

During any grilling or decision interview for a project (including FYP, STT/TTS
and PCB work), update the project's glossary and ADR trail **inline in the same
session**, not after the task or in a later follow-up.

## Read the project config first

Read `docs/agents/wed-config.json` when present and use:

- `docs.glossary` for the glossary path (default `GLOSSARY.md`);
- `docs.adr` for the ADR directory (default `docs/adr/`);
- `docs.domain` for extra domain notes.

Do not hardcode a different path when config names one. If config is missing,
use the defaults above and note the fallback.

## Glossary updates (inline)

When a term is settled or a synonym is rejected:

- Add or update the term in the configured glossary with 1-2 sentence meaning.
- Record rejected synonyms in an `_Avoid_` note where the project format supports it.
- Keep implementation details out; a glossary is shared vocabulary.
- Never store secrets, credentials or private transcript content.

## ADR updates (inline)

When a decision is hard to reverse, surprising, or a real trade-off:

- Write the ADR in the configured ADR directory using the next number and a
  short title, status, context, decision and consequences.
- If it changes an accepted decision, add a new ADR and mark the old one
  `Superseded by ADR-NNNN`; never delete or rewrite the old ADR.
- Cite the issue, transcript or source with date where relevant.
- Update the ADR index when the project has one.

## Gate

- A grilling round that settles a term or decision but leaves the glossary or
  ADR unwritten is `BLOCKED`, not complete.
- Report the updated paths and the decision/term in the handoff or session log.
