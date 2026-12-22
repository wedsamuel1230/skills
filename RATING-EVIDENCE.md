# Rating evidence pack

Date: 2026-11-30 (historical baseline); updated 2026-12-23
Target: the installed engineering skill set plus its operating pipeline.
Context: solo developer, omp harness, local git repo, long-term project work.
Two contexts are rated separately: single-session work and multi-session work.

Scores live in `RATING.md`; this file indexes the evidence behind them and records the current external rating result.

External sources: S1 is the global `~/.omp/agent/AGENTS.md`; S16 `ask-matt` is not bundled. They explain the harness, not the kit; every other source is in this repo.

## 2026-12-23 external fresh-context rating (current)

- **Result:** **84.0 / 100 — Grade B (not A)**, confidence medium-high, on frozen kit commit `f95dfe460aecc50ee044761c4c6eebf243f2139c` (external fresh-context rater; independent score written before opening prior rating files).
- **Raw report (unedited):** `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/raw-report-2026-12-23.md` (sha256 `af6cedfbf09b08b1d4a4d17af7946969dbe3c5d602b9479f962907acbeb04718`).
- **Rater auditability:** prompt `evidence/rater/prompt-2026-12-23.md`; metadata `evidence/rater/metadata-2026-12-23.md`; session `external-rater` (new-context `omp` worker, model `opencode-go/deepseek-v4.1-flash`, high effort, 2026-12-23).
- **Criteria:** Workflow 14/15, Install 12.5/15, Verification 17/20, Skill quality/provenance 13/15, Context economy 8/10, Continuity 8.5/10, Docs honesty 8/10, Eval realism 3/5 → 84.0/100.
- **Decisive gaps:** Install 12.5 (no macOS/Docker/remote CI runtime; release zip predated the tree) and Eval realism 3 (no task-level A/B or harness session at rating time), plus context/continuity/docs deductions; no P0 integrity defect found. Prior **85/100 (B)** at `25a8f63` remains historical.
- **Round-2 remediation evidence (completed after the report; new external re-rating deferred, no score change claimed):**
  - Real GNU Bash 3.2.57 Linux runtime in WSL `/tmp`: syntax 6/6, `install.sh --target omp`/`all` exit 0, `verify.sh --check installer` 53/0, `verify.sh --check verification` 50/0, static 66/66, feature help — `evidence/bash32-2026-12-23.md`.
  - Harness-level `omp` session on Ledgerly baseline `4174309` with kit payload: `skill://grilling` observed loaded and followed (round-based questions); direct "pipeline steps" prompt read no skill; 8 model-invocable kit skills in rendered system, 9 `disable-model-invocation` skills on disk — `evidence/live/harness-2026-12-23.md`.
  - Task-level A/B: 2 tasks × 2 arms × 3 trials = 12 runs, all passed existing + hidden tests (6/6 vs 6/6), **lift 0.0 pp** (ceiling effect; no `skill://` reads in kit task runs; median 46s control vs 52s kit) — `evidence/live/ab-2026-12-23.md`.
  - Second-model subset `github-copilot/gpt-4o-mini`: 24 calls, 11/12 cases ≥0.5, 18/24 correct, 2 parsed wrong, 4 unparseable, one 0/2 (`domain-modeling-pos-en-extra-train`); per-skill 0.50/0.88/0.88; limits recorded — `evidence/live/results-live-copilot-gpt-4o-mini-2026-12-23.md`.
  - Kit polish (historical polish-pass values): `activeContext.md` 7,079→2,594 B, `HANDOVER.md` ~9.2 KB→8,142 B, live-claim heuristic hardened (mixed-claim probes), installer cwd stderr notes; SESSION then 11 entries. Current at frozen source commit E: `activeContext.md` 35 lines/3,740 B, `HANDOVER.md` 127 lines/9,324 B, `SESSION.md` 15 entries/315 lines/43,805 B (<20 threshold, no archive), `README.md` 244 lines/14,901 B, `scripts/verify.py` 3,702 lines/137,007 B, `install.py` 600 lines/21,803 B — `evidence/kit-polish-2026-12-23.md`.
- **Still parked / not claimed:** macOS runtime, Docker Linux container, remote CI/push, live Codex temp-home load and AntiGravity runtime, human manual UI/spreadsheet checks, further paid evaluations, new external re-rating. Release zip `D:/Github/skills-2026-12-23.zip` is built from the committed tree of frozen source commit E via `git archive` export; archive size/SHA-256/counts/integrity/parity are recorded in `evidence/zip-checksum-2026-12-23.md` in post-build commit F (`evidence/zip-2026-12-23.md`; the archive cannot contain its own checksum).

## 2026-12-22/23 fresh rating evidence

The fresh plain-agent re-rating is recorded at `memory-bank/plans/2026-12-22-mega-improvement/rating-2026-12-22.md` (rated commit `25a8f632ac3a956fc700ca063d3651b5c371be40`; 2026-12-22 tree, review 2026-12-23). Supporting closure artifacts: `review.md` (fresh-context review F1-F7 closed), `convergence.md` (`Status: converged`), `verification.md` (R1-R11 traceability), and `evals/results-2026-12-22.md` (static 66/66; outcome 7/0/0; live run parked for that earlier revision).

The fresh rater re-ran on the shipped tree: `python scripts/verify.py` **255 passed, 0 failed**; `python scripts/verify.py --check closure` **11 passed, 0 failed**; `python scripts/verify_feature.py 2026-12-22-mega-improvement` **11/11 PASS**; `python scripts/eval_skills.py --static` **66/66**; `python scripts/eval_skills.py --outcome` **7 passed, 0 failed, 0 pending**; `python scripts/sync-skills.py --check` OK (17 bundled skills, 17 description overrides, 0 pending pins); `python scripts/validate_memory_bank.py .` **42 passed, 0 failed**. `RATING.md` carries the fresh rating headline and the matching criteria table; scoring lives there and in `rating-2026-12-22.md`, not in this pack.

**Learn release completed:** release zip `D:/Github/skills-2026-12-22.zip` (429181 bytes, 273 entries / 212 files) built with `unzip -t` ("No errors detected in compressed data") and Python `zipfile.testzip` (`None`) integrity evidence; sha256 `5f2650b32e163c023ef97fb77478c67359901fcbcf95f292af26dd96c23bea3b` recorded in `memory-bank/SESSION.md` and `memory-bank/plans/2026-12-22-mega-improvement/verification.md`.

**2026-12-23 live trigger eval recorded:** `evals/results-live-2026-12-23.md` and `evidence/live/` record a bounded 3-trial run on pinned `opencode-go/deepseek-v4.1-flash` (`omp/19.8.9`): exit 0, 68/68 cases, every case 3/3 (204/204 trials), all 17 skills average 1.00, 686.89s; single model, synthetic menu, no held-out tuning.

**Still parked / not claimed for that 2026-12-22/23 pass:** task-level outcome A/B, live Codex/AntiGravity runtime checks, remote CI matrix run (subsequently: A/B, harness session, Bash 3.2 and 84.0/B external rating recorded 2026-12-23; see current section above).

Further paid evaluations require separate approval and a pinned model.

## 2026-12-22 mega-improvement artifacts

The following artifacts were added or changed by the 2026-12-22 mega-improvement and are covered by the fresh rating above.

| Area | Artifacts / checks | What is claimed |
|---|---|---|
| Portable verification | `scripts/verify.py` (categories `installer`, `verification`, `ci`, `supply-chain`, `bundle`, `context`, `mechanisms`, `docs`, `closure`; default all + evals + current feature gates), `scripts/verify_feature.py` (fail-closed), `scripts/validate_memory_bank.py` (stdlib, no `uv`/network), `scripts/verify.sh` / `verify-feature.sh` wrappers | One Python-stdlib sensor; no `uv`/network/`/tmp` required |
| Distribution | `install.py` (stdlib Python >= 3.9), thin `install.sh` / `install.ps1`; targets omp, Claude, Codex (`~/.agents/skills`), AntiGravity (`~/.gemini/config/skills`), project, all; flags `--target`, `--dest`, `--commands`, `--payload`, `--dry-run`, `--force`, `--home` | Copy-only install; canonical paths and documented legacy paths |
| Supply chain | `sources.json` full SHAs (Matt `6634aff3416b6cd9cc6ac825ab68349096ff35eb`), `sources.lock.json` tree/body hashes, `scripts/sync-skills.py` `--check`/overrides, weekly workflow opens a reviewed PR, per-skill `LICENSE` files, `agents/openai.yaml` for all 17 | Pinned provenance; no direct push to `main`; bodies upstream |
| Description overrides | `overrides/descriptions.json`; `NOTICE.md` adaptation notice | Local descriptions (negative boundaries + Cantonese/mixed triggers) applied deterministically; bodies unchanged; 5,000-char budget |
| Evals | `evals/cases.json` (all 17 skills, positive/near-miss negative/Cantonese/mixed, train/held-out), `evals/outcome_cases.json`, `scripts/eval_skills.py --static|--outcome|--live` | Static coverage gate + deterministic outcome checks; live 3-trial run recorded 2026-12-23 (single model); task-level A/B parked |
| Mechanisms | `RULES.md`, slim `AGENTS.md` + template, `GLOSSARY.md`, `PIPELINE.md` updates, `templates/verify-app.md` + `scripts/new_verification_skill.py`, Learn ladder and prune/staleness rules | Always-on rules; fresh-context reviewer against exact commit; scripted vs human/hardware evidence |
| Decisions | ADRs 0004-0008 in `docs/adr/` | Cross-platform distribution, supply-chain pinning, trigger evals/overrides, verification generator/Learn ladder, dropping `writing-plans` from default |
| Removal | `optional/writing-plans/`; 17 bundled skills | No hard `superpowers:*` dependency in the default bundle |

**Still parked, not claimed (2026-12-22 artifacts):** remote CI matrix, macOS/Docker runtime, live Codex/AntiGravity runtime, human manual Ledgerly UI checks. Release zip `D:/Github/skills-2026-12-22.zip` is built and integrity-verified (evidence in `memory-bank/SESSION.md` and `verification.md`); the new 2026-12-23 zip source/report is recorded in `evidence/zip-2026-12-23.md`.

## Sources

| ID | Path | What it shows |
|---|---|---|
| S1 | `~/.omp/agent/AGENTS.md` | Always-on rules: short, pointer-based, task decomposition, closure states |
| S2 | `grilling/SKILL.md` | Rounds, decision frontier, facts are the agent's job |
| S3 | `grill-with-docs/SKILL.md` | Runs grilling + domain-modeling, leaves GLOSSARY/ADR trail |
| S4 | `domain-modeling/SKILL.md` | Glossary challenge, ADR criteria, inline writes |
| S5 | `to-spec/SKILL.md` | Synthesizes conversation into spec, publishes with `ready-for-agent` |
| S6 | `to-tickets/SKILL.md` | Vertical tracer tickets with blocking edges, user approval gate |
| S7 | `implement/SKILL.md` | Ticket work, TDD, typecheck, full suite once, code-review, commit |
| S8 | `implement-spec/SKILL.md` | Ticket graph, integration branch, fresh subagent per ticket, frontier |
| S9 | `tdd/SKILL.md` | Red-green-refactor discipline |
| S10 | `code-review/SKILL.md` | Standards + Spec axes, parallel fresh-context subagents |
| S11 | `retro/SKILL.md` | Environment improvements after a session |
| S12 | `handoff/SKILL.md` | Portable markdown handoff, suggested skills, no duplication |
| S13 | `memory-bank-management/SKILL.md` | Canonical read order, on-init/on-end/pre-compact, tags, archive, uv scripts |
| S14 | `memory-bank-management/references/file-formats.md` | SESSION entry requires `Verified` evidence; activeContext has recovery instructions |
| S15 | `setup-matt-pocock-skills/SKILL.md` | Per-repo tracker, triage labels, domain docs |
| S16 | `ask-matt/SKILL.md` (not bundled) | Main flow and context-hygiene rules; source of the phase-boundary model |
| S17 | `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/raw-report-2026-12-23.md` | Raw external fresh-context rating 84.0/B on frozen `f95dfe4` (current recorded rating) |
| S18 | `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/{bash32,live/harness,live/ab,live/results-live-copilot-gpt-4o-mini,kit-polish,zip}-2026-12-23.md` | Round-2 remediation evidence (Bash 3.2.57, harness session, A/B null lift, second-model subset, polish, zip) |

## Claims

### Decision survivability

- D1: Grill decisions become glossary terms and ADRs. S3 delegates to S4; S4 says write `GLOSSARY.md` inline and offer an ADR only for hard-to-reverse, surprising, trade-off decisions.
- D2: The spec is published to the tracker and labelled `ready-for-agent`. S5 step 3.
- D3: Tickets declare blocking edges and are published in dependency order. S6 steps 4-5.
- D4: Sessions record decisions as `[DEC]` and state as `activeContext.md`. S13 lifecycle hooks; S14 SESSION format.
- D5: Handoff exists for a new harness, directory or person. S12.

### Verification strength

- V1: TDD is the build primitive. S9; S7 calls it; S8 requires each implementer to call it.
- V2: Review is a separate two-axis pass with fresh-context subagents. S10.
- V3: The memory bank requires `Verified` to name a command and result, `Manual: <check>`, or `none`. S14.
- V4: `implement` runs typechecking regularly, single test files regularly, and the full suite once at the end. S7.
- V5: No mandatory fresh-context acceptance run against every acceptance criterion after each ticket; review is diff-based. S10.

### Context economy

- C1: Always-on `AGENTS.md` is short and points to guides. S1.
- C2: Skill descriptions are loaded in the system prompt; the observed catalog on 2026-11-30 lists hundreds of skills across many domains.
- C3: Skill bodies and references load only when reached. S1, S13.
- C4: Stages 1-3 deliberately share one context; stage 4 uses fresh contexts per ticket. S16 context hygiene; S8.

### Reuse leverage

- R1: Skills are reusable across repos and tasks. S2-S15.
- R2: `memory-bank/plans/` holds reusable spec, ticket, TDD and plan artifacts. S14 plans format.
- R3: `setup-matt-pocock-skills` makes the set per-repo configurable. S15.
- R4: `handoff` and `retro` are reusable session-boundary tools. S11, S12.

### Evidence and auditability

- E1: SESSION entries are dated and carry objective, actions, verified, decisions, lessons, status. S14.
- E2: Logs are per-day and searchable; archive keeps the index bounded. S13.
- E3: Specs and tickets live in the tracker; commits and review findings are separate records.
- E4: The memory bank does not require a commit SHA on every entry; evidence quality depends on the author.

### Maintenance cost

- M1: Three lifecycle hooks and an archive threshold are defined. S13.
- M2: uv scripts automate init, validate, archive, sync and distill. S13.
- M3: Sessions still need manual SESSION/log/lesson writes; the pipeline adds spec, ticket and plan files.
- M4: Skill copies drift from upstream unless refreshed. This repo is a snapshot.

## Known gaps

- No measured token count for the always-on catalog in this session.
- No independent acceptance run per ticket in the current `implement` skill.
- No automatic link from SESSION entries to commit SHAs.
- External fresh-context rating 84.0/B (2026-12-23, `f95dfe4`) and prior 85/B (`25a8f63`) are recorded in `RATING.md` with raw reports; live trigger eval, harness session, A/B null lift and second-model subset are recorded under `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/`; macOS/Docker/remote CI and live Codex/AntiGravity verification are not claimed.

## Revision after the independent pass

The independent pass scored the repo before these fixes. They are now closed:

- `RATING.md` exists.
- The memory-bank root files are filled, not bracketed templates.
- The bundle carries the dependency skills the pass flagged: `codebase-design`, `writing-for-agents`, `triage`, plus `research`.
- A SESSION entry with `Verified` exists, and `logs/2026-11-30.md` exists.
- `scripts/verify.sh` runs from a fresh `git archive` copy.

The structured rubric below is a method score. The current measurement is the plain-agent rating in `RATING.md`.
