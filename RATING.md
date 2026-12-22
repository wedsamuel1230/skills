# Rating: engineering skill pipeline

**Tree:** 2026-12-22 mega-improvement; **fresh rating date:** 2026-12-22/23 (review 2026-12-23)
**Rated commit:** `25a8f632ac3a956fc700ca063d3651b5c371be40` (fresh plain-agent re-rating after the playbook and closure-evidence fixes; initial review at `4ba6979`, fixes through `8085842`)
**Primary method:** fresh plain agents with no prior context. Each chose its own criteria, scored the repo, then compared with the written ratings.
**Current headline:** **85 / 100 (B — high B, borderline A)**, confidence medium-high, from the fresh plain-agent re-rating of the 2026-12-22 tree.
**Historical headline:** **76 / 100 (B)** from agent G on the 2026-11-30 baseline tree. Historical scores were 68, 70, 71, 72, 73, 75 and 76; agent F's criteria table is **PlainRateF = 75**, not the 76 headline.

The recorded fresh rating is in `memory-bank/plans/2026-12-22-mega-improvement/rating-2026-12-22.md`. This is a **B**, not an A or S claim: remote CI and task-level outcome lift remain unmeasured; the bounded live trigger eval was recorded later on 2026-12-23 (single model, see `evals/results-live-2026-12-23.md`).

## Latest criteria (fresh plain-agent rating, 2026-12-22 tree)

| Criterion | Weight | Score |
|---|---|---|
| Workflow architecture and artifact model | 15 | 14 |
| Install and distribution | 15 | 13 |
| Verification and evidence integrity | 20 | 16 |
| Skill quality and provenance | 15 | 13 |
| Context economy | 10 | 8 |
| Continuity and memory bank | 10 | 9 |
| Documentation honesty and maintainability | 10 | 9 |
| Eval realism | 5 | 3 |
| **Total** | **100** | **85** |

Arithmetic check: 14+13+16+13+8+9+9+3 = **85**. Grade **B (high B, borderline A)**, confidence medium-high.

What the fresh rater ran on the shipped tree: `python scripts/verify.py` **255 passed, 0 failed**; `verify.py --check closure` **11 passed, 0 failed**; `verify_feature.py 2026-12-22-mega-improvement` **11/11 PASS**; `eval_skills.py --static` **66/66**; `eval_skills.py --outcome` **7 passed, 0 failed, 0 pending**; `sync-skills.py --check` OK (17 skills, 17 overrides, 0 pending pins); `validate_memory_bank.py .` **42 passed, 0 failed**; temp-home installer/payload/PowerShell checks on Windows.

## Plain-agent results

| Agent | Tree | Score | Main finding |
|---|---|---|---|
| A | pre-fix | 68 | Gates passed a blank discovery artifact |
| B | pre-fix | 70 | Fresh clone verify failed; structural checks |
| C | post-payload | 73 | Payload incomplete; pending gate did not fail |
| D | portable verify | 71 | Verify not portable; three artifact homes |
| E | consumer path | 72 | Payload bank broken; blank artifacts passed |
| F | behavioural evidence | 75 | F6/F12 were tautological; self-rating stale |
| G | payload safety | 76 | Payload clobbered existing files; clone lost plans; evals routing-only |
| H (fresh re-rating) | 2026-12-22 mega-improvement (`25a8f63`) | **85** | Playbooks and closure evidence fixed; remote CI, task-level A/B, and live Codex/AntiGravity remain parked; live trigger eval later recorded 2026-12-23; many checks are text-presence |

Historical scores A-G came from the 2026-11-30 baseline; the historical spread among those seven scores is 8 points (76 - 68). The current headline is agent H's **85**.

## Historical context (2026-11-30 baseline)

### What changed after 75

- Removed the tautological F6/F12 machine gates; review and behavioural evidence are manual rows now.
- Added a rerunnable `evals/eval-behaviour.sh`; the live run scored **10/10** after fixing a biased Discover prompt.
- Payload ships its own README, MANIFEST, LICENSE, NOTICE, local skills and a valid bank.
- `verify.sh` accepts the payload only when the bank validates, the eval passes and a sample feature gate passes.
- Added substantive-artifact gate F11; a blank discovery or verification now fails.
- Added `Makefile` targets and a per-ticket acceptance step in `/build`.

### Historical criteria (PlainRateF = 75, agent F)

This table is agent F's 2026-11-30 baseline breakdown. Its scores sum to **75** (13+11+15+12+8+7+7+2), not the 76 historical headline, which was agent G's overall score without this criteria table.

| Criterion | Weight | Score |
|---|---|---|
| Workflow architecture and artifact model | 15 | 13 |
| Install and distribution | 15 | 11 |
| Verification and evidence integrity | 20 | 15 |
| Skill quality and provenance | 15 | 12 |
| Context economy | 10 | 8 |
| Continuity and memory bank | 10 | 7 |
| Documentation honesty and maintainability | 10 | 7 |
| Eval realism | 5 | 2 |
| **Total (PlainRateF)** | **100** | **75** |

## What changed in the 2026-12-22 mega-improvement

- Cross-platform stdlib `install.py` (Python >= 3.9) with thin `install.sh`/`install.ps1`; targets omp, Claude Code, Codex, AntiGravity, project and all; copy-only.
- Stdlib `scripts/verify.py` single sensor, fail-closed `scripts/verify_feature.py`, and `scripts/validate_memory_bank.py` (no `uv` or network).
- Pinned `sources.json` SHAs and `sources.lock.json` hashes; reviewed sync PR workflow; per-skill `LICENSE` files and `agents/openai.yaml` for all 17; deterministic description overrides in `overrides/descriptions.json`.
- `writing-plans` moved to `optional/writing-plans/` and removed from the default 17-skill bundle.
- Evals cover all 17 skills with positive, near-miss negative and Cantonese/mixed train/held-out cases; deterministic outcome checks added; live 3-trial trigger eval later recorded 2026-12-23 on one pinned model (`evals/results-live-2026-12-23.md`).
- `RULES.md`, slim `AGENTS.md`, `GLOSSARY.md`, ADRs 0004-0008, the `verify-<app>` generator/template, Learn ladder and prune/staleness rules.
- Root `single-session.md`/`multi-session.md` playbooks shipped in root and payload; fresh-context review closed F1-F7.

The fresh rating raised Workflow from 13 to 14 and Documentation honesty from 8 to 9 after the playbook distribution and F11/R11 closure-label fixes. Other criteria did not change because no new live execution evidence was added.

## Remaining gaps to A

1. **Remote CI not executed.** The ubuntu/macos/windows matrix is statically checked but has not run on a real remote; execution happened on one Windows host, and stock macOS Bash 3.2 is unverified at runtime.
2. **Task-level outcome A/B parked; live trigger eval recorded.** The bounded paid 3-trial trigger eval was run on 2026-12-23 on pinned `opencode-go/deepseek-v4.1-flash` (`omp/19.8.9`): exit 0, 68/68 cases, 204/204 trials, all 17 skills avg 1.00 (`evals/results-live-2026-12-23.md`). It is a single-model synthetic-menu result, and no task-level A/B measures whether a skill improves an outcome.
3. **Live Codex/AntiGravity parked.** Their runtime behavior and trigger/description handling remain unverified; Codex description omission is acknowledged.
4. **Checks are largely text-presence.** Many `verify.py` checks assert phrases/conventions rather than behavior; playbook adherence and skill efficacy are unmeasured.

Resolved since the historical baseline: the `uv`/network bank-validation dependency (now stdlib `validate_memory_bank.py`) and the optional `writing-plans` dependency (now explicitly out of the 17-skill bundle).

## Path to A and S

| Priority | Action | Dimension |
|---|---|---|
| P0 | Run the CI matrix green on a real remote (ubuntu/macos/windows) with recorded run IDs and a Bash 3.2 check | Verification / Evidence |
| P0 | Add a small task-level A/B outcome eval with pinned model/date/trials (the bounded live trigger eval was run 2026-12-23, single model; see `evals/results-live-2026-12-23.md`) | Eval realism |
| P1 | Run live Codex/AntiGravity runtime checks and record trigger/limits | Verification |
| P1 | Strengthen behavioral evidence where text-presence checks overclaim; keep closure labels and doc claims aligned | Evidence / Honesty |
| P2 | Done: release zip `D:/Github/skills-2026-12-22.zip` rebuilt and `unzip -t`/`zipfile.testzip` recorded in Learn closure | Maintenance |

[INFERENCE] Closing the P0 items should move the tree toward A; that is a projection, not a measurement. No A or S grade is claimed.

**S grade** is not a higher self-score. It requires: 92+ from a fresh agent; five consecutive sessions with zero skipped verification rows; CI green for 30 days; one-command install verified on two harnesses by another agent; one ticket completed by another agent without help; and the behavioural eval passing on a pinned harness.

## Structured rubric (appendix)

An earlier verifier scored the method with `agent-method-rating` on six dimensions.

| Context | Scores (decision, verification, context, reuse, evidence, maintenance) | Total | Grade |
|---|---|---|---|
| Single-session | 4,4,4,4,3,3 | 74 | B |
| Multi-session | 5,4,4,4,3,2 | 76 | B |

This scores the method, not the shipped deliverable. The plain-agent score is the headline.

## Sources

- Fresh rating report: `memory-bank/plans/2026-12-22-mega-improvement/rating-2026-12-22.md`
- Fresh-context review: `memory-bank/plans/2026-12-22-mega-improvement/review.md`
- Convergence and verification: `memory-bank/plans/2026-12-22-mega-improvement/convergence.md`, `verification.md`
- Eval results: `evals/results-2026-12-22.md`
- Evidence pack: `RATING-EVIDENCE.md`
- Historical plain-agent evidence: `memory-bank/plans/2026-11-30-skill-pipeline/research/plain-agent-ratings-2026-11-30.md`
- Historical behavioural eval: `evals/results-live-2026-11-30.md`
- Historical grade path: `memory-bank/plans/2026-11-30-skill-pipeline/research/grade-a-2026-11-30.md`
- Historical open-source comparison: `memory-bank/plans/2026-11-30-skill-pipeline/research/open-source-comparison-2026-11-30.md`
