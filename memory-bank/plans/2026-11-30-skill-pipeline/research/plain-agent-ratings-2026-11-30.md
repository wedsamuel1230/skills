# Plain-agent ratings

**Date:** 2026-11-30
**Method:** two fresh agents, no prior context about the project. Each chose its own criteria and score before reading `RATING.md`, `RATING-EVIDENCE.md` or the rating research. They ran the installer and the verifier.

## Results

| Agent | Score | Strongest | Weakest | Highest-leverage change |
|---|---|---|---|---|
| PlainRateA | 68/100 | System shape: stages, gates, four-file bank, commit-linked evidence | Gates are ceremonial: discovery template passed as done; SESSION said Complete while F6 was pending | Make `verification.md` rows executable and fail on placeholders |
| PlainRateB | 70/100 (B-) | Pipeline is operational; continuity mechanics; honest epistemics | Fresh clone verify fails; verification is structural; portability and licence friction | Make CI verify the committed tree as a consumer receives it |

Neither saw the other's score. Both landed within 2 points of each other and below the structured rubric's 74/76.

## Common findings

1. **The architecture is stronger than its sensors.** Stage ownership, two playbooks, a four-file bank, `features.json` and ADRs are sound. The checks mostly prove existence, not behaviour.
2. **The repo failed its own first test.** `git archive HEAD` omitted the empty `memory-bank/archive/`, so a fresh checkout failed validation. Fixed with `.gitkeep`.
3. **Commands were opencode-only.** A Claude Code consumer got skills and no pipeline. Fixed with `install.sh --commands DIR`.
4. **Licence and provenance were incomplete.** `memory-bank-management` had no licence. Fixed with an MIT licence for the owner's snapshot and `NOTICE.md`.
5. **Portability leaked.** Absolute `/Users/wed/...` paths and a named approver. Fixed by relative paths and a roles note.
6. **The rating itself was hard-gated by the verifier.** Measuring marketing, not engineering. Removed from the required list.

## Fixes after the ratings

- `memory-bank/archive/.gitkeep` tracked; fresh archive verify passes.
- `install.sh --commands` copies the nine commands to any harness.
- `scripts/verify.sh` runs the `features.json` checks, a temp-HOME install with commands, a unique-URL count and a template-header scan.
- `memory-bank-management/LICENSE` and `NOTICE.md`.
- Relative repo paths; `Wed` defined as the owner role.
- `verification.md` rows executable through `features.json`; F6 still open until the reviewer re-checks.

## Disagreement with the structured rubric

- The structured pass scored verification 4/5 before testing a fresh checkout. It fails there until the `.gitkeep` fix; that was a P0 miss.
- It scored reuse 4/5 without noticing the commands were opencode-only.
- It treated the self-rating as a differentiator; the plain agents see a self-rating wired into CI as a conflict of interest, not a strength.

## Status

A third fresh agent rates the fixed tree. Its score is the headline; these two are the variance evidence.

## Later plain-agent rounds

| Agent | Tree | Score | Finding |
|---|---|---|---|
| C | payload | 73 | Payload incomplete; pending gate did not fail |
| D | portable verify | 71 | Verify not portable; three artifact homes |
| E | consumer path | 72 | Payload bank broken; blank artifacts passed |
| F | behavioural evidence | 75 | F6/F12 tautological; self-rating stale |
| G | payload safety | 76 | Payload clobbered files; clone lost plans |

The later fixes: portable `verify-feature.sh`, consumer-path gate, payload non-destructive copy, clone-safe `plans/.gitkeep`, live 10/10 trigger eval, plugin manifest, and removal of the tautological machine gates.
