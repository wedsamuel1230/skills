# Rating: engineering skill pipeline

**Tree:** 2026-12-23 validated tree (frozen `f95dfe460aecc50ee044761c4c6eebf243f2139c`); **rating date:** 2026-12-23
**Rated commit:** `f95dfe460aecc50ee044761c4c6eebf243f2139c` (external fresh-context rating of the frozen 2026-12-23 tree; prior plain-agent re-rating 85/B at `25a8f632ac3a956fc700ca063d3651b5c371be40`)
**Primary method:** fresh plain agents / independent external fresh-context rater with no prior context. The external rater fixed and wrote its independent scores before opening prior rating files.
**Current headline:** **84.0 / 100 (B)**, confidence medium-high, from the external fresh-context rating of the 2026-12-23 tree at `f95dfe4`.
**Historical headline:** **85 / 100 (B — high B, borderline A)** from the fresh plain-agent re-rating of the 2026-12-22 tree at `25a8f63`; earlier historical scores were 76/75/73/72/71/70/68 (agent G 76, agent F criteria table 75).

The recorded current rating is the external fresh-context report `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/raw-report-2026-12-23.md` (raw, unedited). The prior 2026-12-22 fresh plain-agent report is `memory-bank/plans/2026-12-22-mega-improvement/rating-2026-12-22.md`. This is a **B**, not an A or S claim. Round-2 remediation evidence (real Bash 3.2.57 Linux runtime, harness-level omp skill session, task-level A/B with null lift, second-model trigger subset, kit polish) was completed after the 84.0/B report; a new external re-rating is deferred and no score change is claimed.

## Latest criteria (external fresh-context rating, 2026-12-23 tree)

| Criterion | Weight | Score |
|---|---|---|
| Workflow architecture and artifact model | 15 | 14 |
| Install and distribution | 15 | 12.5 |
| Verification and evidence integrity | 20 | 17 |
| Skill quality and provenance | 15 | 13 |
| Context economy | 10 | 8 |
| Continuity and memory bank | 10 | 8.5 |
| Documentation honesty and maintainability | 10 | 8 |
| Eval realism | 5 | 3 |
| **Total** | **100** | **84.0** |

Arithmetic check: 14 + 12.5 + 17 + 13 + 8 + 8.5 + 8 + 3 = **84.0**. Grade **B**, confidence medium-high. Deciding gaps: Install 12.5 (macOS/Docker/remote CI unrun; old release zip) and Eval realism 3 (no task-level A/B or harness evidence at rating time), with context/continuity/docs deductions.

What the external rater ran on frozen `f95dfe4`: `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` **312 passed, 0 failed**; `verify_feature.py 2026-12-22-mega-improvement` **11/11 PASS**; `eval_skills.py --static` **66/66**; `eval_skills.py --outcome` **7 passed, 0 failed, 0 pending**; `sync-skills.py --check` OK; `validate_memory_bank.py .` **80 passed, 0 failed**; temp-home installer/payload/PowerShell/Bash checks on Windows; Ledgerly final tree reproduced (60 tests, 10/10 gates, payload 48/48 and 7/0/0, bank 31/0) and evidence pack byte-identical. The raw report's post-score comparison records the prior 85/B at `25a8f63` and explains the 84.0/B differences.

**Round-2 remediation evidence added after the report (new external re-rating deferred):** real GNU Bash 3.2.57 Linux runtime proof (`evidence/bash32-2026-12-23.md`: syntax 6/6, `install.sh --target omp`/`all` exit 0, `verify.sh --check installer` 53/0, `verify.sh --check verification` 50/0, static 66/66); harness-level `omp` session observing `skill://grilling` loaded and followed (`evidence/live/harness-2026-12-23.md`); task-level A/B 12 runs (2 tasks × 2 arms × 3 trials, all passed, **lift 0.0 pp** ceiling effect, no skill reads in kit task runs — `evidence/live/ab-2026-12-23.md`); second-model subset on `github-copilot/gpt-4o-mini` 24 calls (11/12 cases ≥0.5, 18/24 correct, 2 parsed wrong, 4 unparseable, one 0/2 — `evidence/live/results-live-copilot-gpt-4o-mini-2026-12-23.md`); kit polish (historical polish-pass values: `activeContext` 7,079→2,594 B, `HANDOVER` ~9.2 KB→8,142 B; current at frozen source commit E: `activeContext` 35 lines/3,740 B, `HANDOVER` 127 lines/9,324 B, `SESSION` 15 entries/315 lines/43,805 B (<20, no archive), `README` 244 lines/14,901 B, `verify.py` 3,702 lines/137,007 B, `install.py` 600 lines/21,803 B; live-claim heuristic hardened, installer cwd stderr notes — `evidence/kit-polish-2026-12-23.md`).

## Prior criteria (fresh plain-agent rating, 2026-12-22 tree at `25a8f63`)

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

Arithmetic check (historical): 14+13+16+13+8+9+9+3 = **85**. Grade B (high B, borderline A), confidence medium-high. What agent H ran at `25a8f63`: `verify.py` 255/0; closure 11/0; feature 11/11; static 66/66; outcome 7/0/0; sync OK; bank 42/0; temp-home installer/payload/PowerShell checks on Windows.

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
| I (external fresh-context) | 2026-12-23 validated tree (`f95dfe4`) | **84.0** | Ledgerly E2E, live trigger eval and review remediation verified; Install 12.5 (macOS/Docker/remote CI unrun, old zip) and Eval realism 3 (no A/B or harness session at rating time) cap the grade; no P0 integrity defect |

Historical scores A-G came from the 2026-11-30 baseline; agent H's 85 at `25a8f63` and agent I's 84.0 at `f95dfe4` are the two 2026-12-2x ratings. The current headline is agent I's **84.0 (B)** on `f95dfe4`; round-2 remediation evidence is recorded but a new external re-rating is deferred.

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

1. **Remote CI, macOS and Docker runtime unexecuted.** The ubuntu/macos/windows matrix is statically checked but has not run on a real remote; Docker daemon was unavailable and no macOS host exists. Real Bash 3.2.57 Linux runtime proof is now recorded (`evidence/bash32-2026-12-23.md`); macOS/Docker/remote CI remain parked.
2. **Eval realism improved but still limited.** Live trigger eval: 68/68 cases, 204/204 trials on `opencode-go/deepseek-v4.1-flash` (`evals/results-live-2026-12-23.md`); harness-level omp session observed `skill://grilling` load/follow; task-level A/B 12 runs (2 tasks × 2 arms × 3 trials) passed 6/6 vs 6/6 with **0.0 pp lift** (ceiling effect; no skill reads in kit runs); second-model `gpt-4o-mini` subset 11/12 cases ≥0.5, 18/24 correct, 2 parsed wrong, 4 unparseable, one 0/2. Single model for A/B, small tasks, no lift evidence.
3. **Live Codex/AntiGravity parked.** Their runtime behavior and trigger/description handling remain unverified; Codex description omission is acknowledged.
4. **Checks are largely text-presence.** Many `verify.py` checks assert phrases/conventions rather than behavior; playbook adherence and skill efficacy remain hard to measure (polish hardened the live-claim heuristic and trimmed activeContext/HANDOVER).
5. **Round-2 evidence awaits fresh external re-rating.** Bash 3.2, harness session, A/B null lift, second-model subset, polish and rebuilt release zip are recorded after the 84.0/B report; Grade A and any score increase are not claimed for them.

Resolved since the historical baseline: the `uv`/network bank-validation dependency (now stdlib `validate_memory_bank.py`) and the optional `writing-plans` dependency (now explicitly out of the 17-skill bundle).

## Path to A and S

| Priority | Action | Dimension |
|---|---|---|
| P0 | Run the CI matrix green on a real remote (ubuntu/macos/windows) with recorded run IDs; macOS and Docker runtime still need a real host/container (Bash 3.2 Linux proof is recorded) | Verification / Evidence |
| P0 | Extend task-level A/B beyond the ceiling-effect pair (harder tasks or multi-model) and add a second-model full trigger run; current A/B shows 0.0 pp lift on small tasks | Eval realism |
| P1 | Run live Codex/AntiGravity runtime checks and record trigger/limits | Verification |
| P1 | Strengthen behavioral evidence where text-presence checks overclaim; keep closure labels and doc claims aligned | Evidence / Honesty |
| P2 | Done: release zip `D:/Github/skills-2026-12-22.zip` rebuilt and `unzip -t`/`zipfile.testzip` recorded in Learn closure; new 2026-12-23 release zip built from the committed tree of frozen source commit E via `git archive` export, with checksum/integrity/parity recorded in `evidence/zip-checksum-2026-12-23.md` in post-build commit F (`evidence/zip-2026-12-23.md`) | Maintenance |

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

- Current external fresh-context rating (84.0/B, 2026-12-23): `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/raw-report-2026-12-23.md`
- Prior fresh rating report (85/B, 2026-12-22 tree): `memory-bank/plans/2026-12-22-mega-improvement/rating-2026-12-22.md`
- Round-2 evidence: `evidence/bash32-2026-12-23.md`, `evidence/live/{harness,ab}-2026-12-23.md`, `evidence/live/results-live-copilot-gpt-4o-mini-2026-12-23.md`, `evidence/kit-polish-2026-12-23.md`, `evidence/zip-2026-12-23.md`
- Fresh-context review: `memory-bank/plans/2026-12-22-mega-improvement/review.md`
- Convergence and verification: `memory-bank/plans/2026-12-22-mega-improvement/convergence.md`, `verification.md`
- Eval results: `evals/results-2026-12-22.md`
- Evidence pack: `RATING-EVIDENCE.md`
- Historical plain-agent evidence: `memory-bank/plans/2026-11-30-skill-pipeline/research/plain-agent-ratings-2026-11-30.md`
- Historical behavioural eval: `evals/results-live-2026-11-30.md`
- Historical grade path: `memory-bank/plans/2026-11-30-skill-pipeline/research/grade-a-2026-11-30.md`
- Historical open-source comparison: `memory-bank/plans/2026-11-30-skill-pipeline/research/open-source-comparison-2026-11-30.md`
