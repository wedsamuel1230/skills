# Rating: engineering skill pipeline

**Tree:** 2026-12-23 re-rating tree (frozen `4253dd70d087441b4318253f845d10e26ec9e3c2`); **rating date:** 2026-12-23
**Rated commit:** `4253dd70d087441b4318253f845d10e26ec9e3c2` (external fresh-context re-rating; prior external 84.0/B on `f95dfe460aecc50ee044761c4c6eebf243f2139c` and prior plain-agent 85/B on `25a8f632ac3a956fc700ca063d3651b5c371be40` are historical)
**Primary method:** independent external fresh-context re-rating of the frozen tree; scores were formed and written before opening prior rating files.
**Current headline:** **86.5 / 100 (B)**, confidence medium-high, from the external fresh-context re-rating of the 2026-12-23 tree at `4253dd7`.
**Historical headlines:** **84.0 / 100 (B)** on `f95dfe4` (first external fresh-context rating); **85 / 100 (B — high B, borderline A)** on the 2026-12-22 tree at `25a8f63` (fresh plain-agent re-rating); earlier scores were 76/75/73/72/71/70/68 (agent G 76, agent F criteria table 75).

The recorded current rating is the external fresh-context re-rating report `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/raw-report-2026-12-23-rerating.md` (raw, unedited; sha256 `ec9f0974cb18e2f6ee06e99d8b4638268f2a3d4ee08cc1ce5b4936da952e9688`), with prompt `evidence/rater/prompt-2026-12-23-rerating.md` and metadata `evidence/rater/metadata-2026-12-23-rerating.md`. Prior reports: `evidence/rater/raw-report-2026-12-23.md` (84.0/B, `f95dfe4`, sha256 `af6cedfbf09b08b1d4a4d17af7946969dbe3c5d602b9479f962907acbeb04718`) and `memory-bank/plans/2026-12-22-mega-improvement/rating-2026-12-22.md` (85/B, `25a8f63`). This is a **B**, not an A or S claim.

**Round-3 fixes and the final review append are committed in this frozen tree** after the 86.5/B report: fixed stale current-state docs and historical snapshot labels, preserved A/B/harness raw artifacts under `evidence/live/artifacts/` (194 files, `MANIFEST.md` with sha256, secret scan clean; limits recorded), extended current-state stale-claim checks, updated activeContext/SESSION pointers, and documented the final release archive built from this frozen commit tree with SHA-256/size/entries/integrity/parity in external sidecar `D:/Github/skills-2026-12-23.zip.sha256` (outside the archive). Next step is a new external fresh-context rating; no new score or Grade A is claimed.

## Latest criteria (external fresh-context re-rating, 2026-12-23 tree at `4253dd7`)

| Criterion | Weight | Score |
|---|---|---|
| Workflow architecture and artifact model | 15 | 14 |
| Install and distribution | 15 | 13.5 |
| Verification and evidence integrity | 20 | 17 |
| Skill quality and provenance | 15 | 13.5 |
| Context economy | 10 | 8.5 |
| Continuity and memory bank | 10 | 8.5 |
| Documentation honesty and maintainability | 10 | 8 |
| Eval realism | 5 | 3.5 |
| **Total** | **100** | **86.5** |

Arithmetic check: 14 + 13.5 + 17 + 13.5 + 8.5 + 8.5 + 8 + 3.5 = **86.5**. Grade **B**, confidence medium-high. Deciding criteria: Install/distribution 13.5 (macOS, Docker, remote CI unrun; archive built from commit E rather than final HEAD at rating time) and Verification/evidence integrity 17 (A/B auditability limited at re-rating; hidden tests/raw outputs/harness JSONL now preserved under `evidence/live/artifacts/` — 194 files, manifest/sha256, secret scan clean; limits recorded), reinforced by stale current-state docs at rating time and no demonstrated skill outcome lift; no P0 integrity defect.

What the external re-rater ran on frozen `4253dd7`: `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` **315 passed, 0 failed**; `verify.py --check installer` 53/0, `--check verification` 50/0, `--check docs` 69/0; `verify_feature.py 2026-12-22-mega-improvement` **11/11 PASS**; `eval_skills.py --static` **66/66**; `eval_skills.py --outcome` **7 passed, 0 failed, 0 pending**; `sync-skills.py --check` OK; `validate_memory_bank.py .` **90 passed, 0 failed**; wrappers `bash -n` and `py_compile` OK; temp installer/payload checks including all targets, spaced paths, dry-run/no-clobber/force, and generated `verify-*` exclusion; live artifacts parsed to 204/204 and 18/24 correct/2 parsed wrong/4 unparseable for the copilot subset; Ledgerly 60 tests, 10/10 gates, 48/48 static, 7/0/0 outcome, 31/0 bank and byte-identical evidence pack.

**Round-2 evidence recorded before this re-rating:** real GNU Bash 3.2.57 Linux runtime (`evidence/bash32-2026-12-23.md`: syntax 6/6, `install.sh --target omp`/`all` exit 0, installer 53/0, verification 50/0, static 66/66); harness-level `omp` session observing `skill://grilling` loaded and followed (`evidence/live/harness-2026-12-23.md`); task-level A/B 12 runs (2 tasks × 2 arms × 3 trials, 6/6 vs 6/6, **0.0 pp lift** ceiling, no skill reads in kit runs — `evidence/live/ab-2026-12-23.md`); second-model subset on `github-copilot/gpt-4o-mini` 24 calls (11/12 cases ≥0.5, 18/24 correct, 2 parsed wrong, 4 unparseable, one 0/2 — `evidence/live/results-live-copilot-gpt-4o-mini-2026-12-23.md`); kit polish and audit trail. Limits remain: single-model A/B, small/ceiling tasks, no positive lift, synthetic-menu trigger eval; A/B/harness raw artifacts are preserved under `evidence/live/artifacts/` (194 files, manifest/sha256, secret scan clean).

## Prior criteria (external fresh-context rating, 2026-12-23 tree at `f95dfe4`)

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

Arithmetic check (historical): 14 + 12.5 + 17 + 13 + 8 + 8.5 + 8 + 3 = **84.0**. At that rating, Install 12.5 (macOS/Docker/remote CI unrun; old release zip) and Eval realism 3 (no task-level A/B or harness evidence at rating time) were decisive gaps. Raw report: `evidence/rater/raw-report-2026-12-23.md`.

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

Arithmetic check (historical): 14+13+16+13+8+9+9+3 = **85**. Grade B (high B, borderline A), confidence medium-high.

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
| H (fresh re-rating) | 2026-12-22 mega-improvement (`25a8f63`) | **85** | Playbooks and closure evidence fixed; remote CI, live Codex/AntiGravity and task-level A/B were not yet recorded; live trigger eval later recorded 2026-12-23; many checks are text-presence |
| I (external fresh-context) | 2026-12-23 validated tree (`f95dfe4`) | **84.0** | Ledgerly E2E, live trigger eval and review remediation verified; Install 12.5 and Eval realism 3 cap the grade; no P0 integrity defect |
| J (external fresh-context re-rating) | 2026-12-23 re-rating tree (`4253dd7`) | **86.5** | Bash 3.2.57 Linux, harness session, A/B null lift, second-model subset and zip parity verified; Install 13.5 and Verification 17 cap the grade; stale current-state docs, A/B auditability and archive-from-E findings; no P0 integrity defect |

Historical scores A-G came from the 2026-11-30 baseline; H (85, `25a8f63`), I (84.0, `f95dfe4`) and J (86.5, `4253dd7`) are the 2026-12-2x ratings. The current headline is J's **86.5 (B)** on `4253dd7`; prior ratings are historical and round-3 fixes plus the final review append are committed in this frozen tree.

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

## Remaining gaps to A

1. **Remote CI, macOS and Docker runtime unexecuted.** The ubuntu/macos/windows matrix is statically checked but has not run on a real remote; Docker daemon was unavailable and no macOS host exists. Real Bash 3.2.57 Linux proof is recorded (`evidence/bash32-2026-12-23.md`); macOS/Docker/remote CI remain parked.
2. **Eval realism improved but still limited.** Live trigger eval: 68/68 cases, 204/204 trials on `opencode-go/deepseek-v4.1-flash` (`evals/results-live-2026-12-23.md`); harness-level omp session observed `skill://grilling` load/follow; task-level A/B 12 runs (2 tasks × 2 arms × 3 trials) passed 6/6 vs 6/6 with **0.0 pp lift** (ceiling effect; no skill reads in kit runs); second-model `gpt-4o-mini` subset 11/12 cases ≥0.5, 18/24 correct, 2 parsed wrong, 4 unparseable, one 0/2. A/B hides raw per-run outputs/hidden-test code and uses a single model on small tasks; no positive lift evidence.
3. **Live Codex/AntiGravity parked.** Their runtime behavior and trigger/description handling remain unverified; Codex description omission is acknowledged.
4. **Checks are largely text-presence and monolith.** `scripts/verify.py` is ~3.7k lines of mostly text/convention checks with heuristics; playbook adherence and skill efficacy remain hard to measure and stale claims previously escaped the detector.
5. **Stale docs and pointer lag fixed in round 3.** Shipped/current docs and old evidence snapshots carried stale parked/85-B/84-B claims; `activeContext`/SESSION lagged final HEAD; those docs and pointers are corrected in this frozen tree, and current-state stale-claim checks cover outdated A/B-auditability and future-review wording.
6. **Final release archive/freeze architecture updated in round 3.** The archive inspected by the 86.5 rater had been built from earlier source commit E while final HEAD was G and is historical/superseded. The final review append is committed in this frozen tree; the final release archive is built from this frozen commit tree with SHA-256/size/entries/integrity/parity in external sidecar `D:/Github/skills-2026-12-23.zip.sha256` (outside the archive). Next step is a new external fresh-context rating; no Grade A/new score is claimed.

Resolved since the historical baseline: the `uv`/network bank-validation dependency (now stdlib `validate_memory_bank.py`) and the optional `writing-plans` dependency (now explicitly out of the 17-skill bundle).

## Path to A and S

| Priority | Action | Dimension |
|---|---|---|
| P0 | Run the CI matrix green on a real remote (ubuntu/macos/windows) with recorded run IDs; macOS and Docker runtime still need a real host/container (Bash 3.2 Linux proof is recorded) | Verification / Evidence |
| P0 | Extend task-level A/B beyond the ceiling-effect pair (harder tasks or multi-model); preserve hidden-test code and raw per-run outputs/transcripts for auditability; add a second-model full trigger run | Eval realism |
| P1 | Run live Codex/AntiGravity runtime checks and record trigger/limits | Verification |
| P1 | Keep stale-claim detection current and strengthen behavioral evidence where text-presence checks overclaim | Evidence / Honesty |
| P2 | Final 2026-12-23 release archive built from this frozen commit tree; external sidecar checksum/size/entries/integrity/parity at `D:/Github/skills-2026-12-23.zip.sha256`; next step new external fresh-context rating | Maintenance |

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

- Current external fresh-context re-rating (86.5/B, 2026-12-23 at `4253dd7`): `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/raw-report-2026-12-23-rerating.md` (prompt/metadata alongside)
- Prior external fresh-context rating (84.0/B, 2026-12-23 at `f95dfe4`): `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/raw-report-2026-12-23.md`
- Prior plain-agent re-rating report (85/B, 2026-12-22 tree at `25a8f63`): `memory-bank/plans/2026-12-22-mega-improvement/rating-2026-12-22.md`
- Round-2 evidence: `evidence/bash32-2026-12-23.md`, `evidence/live/{harness,ab}-2026-12-23.md`, `evidence/live/results-live-copilot-gpt-4o-mini-2026-12-23.md`, `evidence/kit-polish-2026-12-23.md`, `evidence/zip-2026-12-23.md`
- Fresh-context review: `memory-bank/plans/2026-12-22-mega-improvement/review.md`
- Convergence and verification: `memory-bank/plans/2026-12-22-mega-improvement/convergence.md`, `verification.md`
- Eval results: `evals/results-2026-12-22.md`
- Evidence pack: `RATING-EVIDENCE.md`
- Historical plain-agent evidence: `memory-bank/plans/2026-11-30-skill-pipeline/research/plain-agent-ratings-2026-11-30.md`
- Historical behavioural eval: `evals/results-live-2026-11-30.md`
- Historical grade path: `memory-bank/plans/2026-11-30-skill-pipeline/research/grade-a-2026-11-30.md`
- Historical open-source comparison: `memory-bank/plans/2026-11-30-skill-pipeline/research/open-source-comparison-2026-11-30.md`
