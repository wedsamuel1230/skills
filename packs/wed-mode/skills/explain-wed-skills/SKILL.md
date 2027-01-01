---
name: explain-wed-skills
description: "Explain how or why with parallel evidence and labeled sources. Do not use for unverified guesses or code edits. 廣東話：解釋 how 同 why。"
---

# Explain wed-skills

Model-invoked explanation skill for two modes:

- **how** — explain the current architecture or flow using parallel read-only
  explorers and the [references/how.md](references/how.md) template.
- **why** — explain why something exists or changed using evidence from git,
  issues, docs and memory, labeling each claim `VERIFIED`, `INFERENCE` or
  `UNKNOWN`, citing source and date, and using the
  [references/why.md](references/why.md) template.

This skill is model-invoked, so `wed-mode` (or another model-invoked skill)
may call it directly when its negative scope fits. It is read-only: **do not
edit code, docs or config unless the router explicitly says edit after
how -> why** (the router rule is `how -> why -> edit`).

## Negative scope

- Do not answer with guesses or unverified claims. If evidence is missing,
  label `UNKNOWN` and say what would resolve it.
- Do not invent sources, citations, commit IDs, issue numbers, dates or
  command output.
- Do not use this skill as a substitute for implementing a change or running
  verification; explaining is not editing.
- Do not skip the how/why sequence when the router requires both before an
  edit.

## Mode `how`

1. Restate the `how` question and boundary (repo, component, entry point).
2. Split independent areas across **parallel read-only explorers** (fresh
   contexts) so each traces a subsystem without polluting the others.
3. Each explorer returns: entry points, call/data flow, key files with
   `path:line`, invariants and unknowns. Explorers never edit.
4. Synthesize into the template in [references/how.md](references/how.md):
   overview map, flow, key decisions, evidence table, gaps.
5. Mark unsupported inferences as `INFERENCE` and missing facts as `UNKNOWN`.
6. If the router asked for why after how, hand the flow map to the `why` mode
   (or continue with why using it as scope). Otherwise stop: no edits.

## Mode `why`

1. Restate the `why` question/claim and the scope (file, feature, decision,
   time range if relevant).
2. Gather evidence from the strongest available sources:
   - **git**: `git log`, `git blame`, commit diffs/messages, tags/branches;
   - **issues**: issue/PR text, discussion, linked specs (cite URL/id + date);
   - **docs**: ADRs, README, specs, glossary, design notes (cite path + date);
   - **memory**: memory-bank or session notes, with path + date;
   - **code**: read the relevant code only as supporting evidence.
3. Record each finding with source, locator (path:line, commit hash, issue
   URL), date and label:
   - `VERIFIED` — observed directly in the source/command;
   - `INFERENCE` — reasoned from verified facts; state the basis;
   - `UNKNOWN` — not found or cannot be established; state what would resolve it.
4. Note conflicts between sources explicitly; do not merge them silently.
5. Write the evidence table using [references/why.md](references/why.md).
6. Stop after the explanation unless the router explicitly says edit after
   how -> why. Even then, explaining itself does not edit.

## Required output

Use the matching template:

- [references/how.md](references/how.md) — architecture explanation template.
- [references/why.md](references/why.md) — evidence/decision explanation
  template.

Include a sources list with locators and dates, and separate verified facts
from inference and unknown. End with the unresolved gaps and, when asked,
whether the router may proceed to edit.

## Hard rules

- No invented evidence, citations, dates or commit IDs.
- Every `why` claim carries `VERIFIED`, `INFERENCE` or `UNKNOWN`, with source
  and date.
- `how` uses parallel read-only explorers for independent areas.
- Read-only by default; edits only after the router says edit after how -> why.
- If a source conflicts or is missing, report it; never paper over it.
- If a tool cannot reach the source, say what was tried and label the gap
  `UNKNOWN`.
