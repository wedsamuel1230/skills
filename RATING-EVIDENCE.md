# Rating evidence pack

Date: 2026-11-30 (historical baseline); updated 2026-12-23
Target: the installed engineering skill set plus its operating pipeline.
Context: solo developer, omp harness, local git repo, long-term project work.
Two contexts are rated separately: single-session work and multi-session work.

Scores live in `RATING.md`; this file indexes the evidence behind them and records the current external rating result.

External sources: S1 is the global `~/.omp/agent/AGENTS.md`; S16 `ask-matt` is not bundled. They explain the harness, not the kit; every other source is in this repo.

## 2026-12-23 external fresh-context verdict (current: 87.0/B at M `45fe1bc`)

- **Result:** **87.0 / 100 — Grade B (not A)**, confidence medium-high, on frozen package snapshot commit `45fe1bc51ee4d6998d0243859bbc9c95a97c89a8` (commit M; independent external fresh-context verdict; scores formed and written before opening prior rating files; no P0 integrity defect).
- **Raw report (unedited):** `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/raw-report-2026-12-23-final-verdict.md` (sha256 `59ef7cc8bc36b24e2946874467e650165cd1f1533c14fd30a746380f28acef49`).
- **Rater auditability:** prompt `evidence/rater/prompt-2026-12-23-final-verdict.md`; metadata `evidence/rater/metadata-2026-12-23-final-verdict.md`; session `external-rater-5` (new-context `omp` worker, `omp/19.8.9`, model `opencode-go/deepseek-v4.1-flash`, high effort, 2026-12-23; one turn, 148 records).
- **Criteria:** Workflow 13.5/15, Install 14.0/15, Verification 17.5/20, Skill quality/provenance 13.5/15, Context economy 8.0/10, Continuity 8.5/10, Documentation honesty/maintainability 8.5/10, Eval realism 3.5/5 → 87.0/100.
- **Decisive criteria and findings:** Verification 17.5/20, Eval realism 3.5/5 and Context economy 8.0/10 keep the tree below A. F-01 Low–Medium: rater noted no fresh-context re-review of M at rating time (review chain is recorded in `evidence/kit-review-fresh.md`; R5-01/R5-04 fixed in M); F-02 Low–Medium: eval realism bounded (single-model real-menu 32 cases/96 trials, 9 manual-only skills, second-model subset small with 4 unparseable/one 0/2, A/B null lift); F-03–F-06 Low: context weight, `verify.py` monolith, offline/self-referential provenance, honestly parked macOS/remote CI/live Codex/AntiGravity/manual checks; F-07 Info: harness counts need listing-section scope (`362/370` rendered `- ` bullet lines in the skill-listing section excluding 3 preamble rule bullets; total `365/373`; `286/294` parsed `<skills>` entries); F-08 Info: README Snapshot date 2026-12-22 vs Release/validation date 2026-12-23; F-09 Info: archive/sidecar verified true; F-10 Low: RATING/page K/L/SHA naming ambiguity.
- **What the rater ran on M `45fe1bc`:** `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` **325 passed, 0 failed**; `verify_feature.py 2026-12-22-mega-improvement` **11/11 PASS**; `eval_skills.py --static` **66/66**; `--outcome` **7 passed, 0 failed, 0 pending**; `sync-skills.py --check` OK; `validate_memory_bank.py .` **105 passed, 0 failed**; docs 79/0, closure 14/0; `bash -n` 5/5 and `py_compile` OK; installer/payload temp smokes all targets 17 skills/10 commands, payload static 48/48, outcome 7/0/0, bank 8/0; ledgerly `49c3cc0` clean 60 tests, 10/10 gates, static 48/48, outcome 7/0/0, bank 31/0, pack parity.
- **Archive inspected at M:** `D:/Github/skills-2026-12-23.zip` and external sidecar `D:/Github/skills-2026-12-23.zip.sha256`: 3,343,790 bytes, 475 entries/files, 19 `SKILL.md`, SHA-256 `ee79d925cdda2cb5b492b071d42bce25a092ccd04ef3689120c6647a6c0dd327`, `unzip -t` clean, `zipfile.testzip()` `None`, 0 parity diffs vs M `git archive` export. This M archive is historical/superseded.
- **Round-6 documentation integration:** current rating/pointers updated to 87.0/B at M `45fe1bc`; prior 85.5/B at `ecff964`, 88.0/B at `eb5e88c`, 86.5/B at `4253dd7`, 84.0/B at `f95dfe4` and plain-agent 85/B at `25a8f63` retained historical. F-07 harness scope, F-08 snapshot/release date clarification, and final-architecture wording (final frozen post-round-6 commit + external sidecar; no M-as-final claim) applied in this tree. Review chain is recorded in `evidence/kit-review-fresh.md`; final release archive is built from this final post-round-6 frozen commit tree with external sidecar `D:/Github/skills-2026-12-23.zip.sha256`; next step new external fresh-context rating; no Grade A claim.
- **Still parked / not claimed:** macOS runtime, remote CI/push, live Codex temp-home load and AntiGravity runtime, human manual UI/spreadsheet checks, further paid evaluations, and a new external fresh-context rating (requires separate approval and pinned model). Docker Linux and Bash 3.2 proofs are recorded historical evidence and excluded from unproved items.

## Prior external fresh-context verdict (historical: 85.5/B at K `ecff964`)

- **Result (historical):** **85.5/100 — Grade B (not A)** on frozen commit K `ecff964681c5be5cd6f034bd7337085ad0d9b912`; raw report `raw-report-2026-12-23-verdict.md` (sha256 `dfe44702ef4b7f15cc3a2ccec91d7068a2914c18300e7a3b5bf845a358cadc86`), prompt/metadata `prompt-2026-12-23-verdict.md`/`metadata-2026-12-23-verdict.md`; criteria Workflow 14.0/15, Install 14.0/15, Verification 16.5/20, Skill 14.0/15, Context 8.0/10, Continuity 9.0/10, Docs 7.5/10, Eval 2.5/5 → 85.5/100. Findings included wrong manifest hash (later corrected), stale verification wording, manual-only synthetic gap, no post-J fresh review at K, stale RATING/page notes, SESSION weight; round 5 fixed manifest hash drift (final after R6-02 edit `bdb2714ff05217f6b7c085598d661bbe91acec910b9d4850e0d7d225f3da35a9`/194 files), stale verification wording, Ledgerly `49c3cc0`, SESSION archive, real-menu run and stale page (R5-01).
- **Historical external 88.0/B at `eb5e88cd62ab65ee832e70de16daff6645282687`:** raw report `raw-report-2026-12-23-final.md` (sha256 `9d79b7e45f3edb96ba641e93655410a4885d7be579bde13f958342da008ce25f`), prompt/metadata final; criteria 14/14/17/13.5/8.5/9/8.5/3.5.
- **Historical external 86.5/B at `4253dd70d087441b4318253f845d10e26ec9e3c2`:** raw report `raw-report-2026-12-23-rerating.md` (sha256 `ec9f0974cb18e2f6ee06e99d8b4638268f2a3d4ee08cc1ce5b4936da952e9688`), prompt/metadata rerating.
- **Historical external 84.0/B at `f95dfe460aecc50ee044761c4c6eebf243f2139c`:** raw report `raw-report-2026-12-23.md` (sha256 `af6cedfbf09b08b1d4a4d17af7946969dbe3c5d602b9479f962907acbeb04718`), prompt/metadata base; prior plain-agent 85/B at `25a8f63` (2026-12-22 tree).

## Fresh-context review and remediation chain

- Kit fresh review at `e23a5f1` found F-01..F-07; fixed at `f57e8d5`/`f686e4b`. Re-review at `f686e4b` blocked on N-01..N-03; remediated at `6a8064a` with docs follow-up `cd008aa`; final re-review appended at `cd008aa` returned `ready for external rating` (historical).
- Round-2/3/4 fixes recorded Bash 3.2.57 and Docker Linux proofs, harness `skill://grilling` session, A/B null lift and preserved 194 artifact files (`MANIFEST.md` final sha256 `bdb2714ff05217f6b7c085598d661bbe91acec910b9d4850e0d7d225f3da35a9`), raw rerun 203/204 with 204 JSONL records, and raw real-menu 96 records/32 cases/96 passed; prior reports/review appends preserved unedited.
- Round-5 re-review at L `dabdd975` appended in `evidence/kit-review-fresh.md` returned `blocked` on R5-01 stale page and R5-04 final-archive build issue; R5-01 page, R5-02 detector, and R5-03 SESSION correction were fixed and included in M; review chain and appends are recorded in `evidence/kit-review-fresh.md`.
- Round-6 docs integration (this tree): harness F-07 wording (listing-section 362/370 `- ` lines excluding 3 preamble bullets; total 365/373; 286/294 parsed `<skills>` entries), F-08 snapshot-date vs release-date clarification, current rating 87.0/B at M with prior ratings historical, final release archive built from this final post-round-6 frozen commit tree + external sidecar `D:/Github/skills-2026-12-23.zip.sha256` (M archive numbers historical/superseded only), and stale-claim detector updated for new current rating/probes.
- Latest verdict evidence current: raw report `evidence/rater/raw-report-2026-12-23-final-verdict.md` sha256 `59ef7cc8...`; prompt/metadata final-verdict alongside. No Grade A claim; review chain is recorded in `evidence/kit-review-fresh.md`; next step new external fresh-context rating.

## Sources

| ID | Path | What it shows |
|---|---|---|
| S1 | `~/.omp/agent/AGENTS.md` | Always-on rules; harness context only |
| S2 | `grilling/SKILL.md` | Rounds, decision frontier |
| S3 | `grill-with-docs/SKILL.md` | Grilling + domain-modeling |
| S4 | `domain-modeling/SKILL.md` | Glossary challenge, ADR criteria |
| S5 | `to-spec/SKILL.md` | Spec synthesis |
| S6 | `to-tickets/SKILL.md` | Vertical tickets, blockers |
| S7 | `implement/SKILL.md` | Ticket work, TDD, review |
| S8 | `implement-spec/SKILL.md` | Ticket graph, integration branch |
| S9 | `tdd/SKILL.md` | Red-green-refactor discipline |
| S10 | `code-review/SKILL.md` | Two-axis fresh review |
| S11 | `retro/SKILL.md` | Environment improvements |
| S12 | `handoff/SKILL.md` | Portable handoff |
| S13 | `memory-bank-management/SKILL.md` | Bank read order, archive, uv scripts |
| S14 | `memory-bank-management/references/file-formats.md` | SESSION evidence requirements, activeContext recovery |
| S15 | `setup-matt-pocock-skills/SKILL.md` | Per-repo tracker/domain docs |
| S16 | `ask-matt/SKILL.md` (not bundled) | Harness phase-boundary model |
| S17 | `evidence/rater/raw-report-2026-12-23-final-verdict.md` | **Current external fresh-context verdict 87.0/B at M `45fe1bc`**; prompt/metadata final-verdict alongside |
| S17a | `evidence/rater/raw-report-2026-12-23-verdict.md` | Prior external verdict 85.5/B at K `ecff964` (historical); prompt/metadata verdict alongside |
| S18 | `evidence/rater/raw-report-2026-12-23-final.md` | Prior external final 88.0/B at `eb5e88c` (historical); prompt/metadata alongside |
| S19 | `evidence/rater/raw-report-2026-12-23-rerating.md` | Prior external re-rating 86.5/B at `4253dd7` (historical) |
| S20 | `evidence/rater/raw-report-2026-12-23.md` | Prior external rating 84.0/B at `f95dfe4` (historical) |
| S21 | `evidence/bash32-2026-12-23.md`, `evidence/docker-2026-12-23.md` | Real GNU Bash 3.2.57 and Docker Linux runtime proofs |
| S22 | `evidence/live/{harness-2026-12-23.md,ab-2026-12-23.md,artifacts/MANIFEST.md}` | Harness session, task A/B null lift, 194 preserved artifacts manifest final `bdb2714ff05217f6b7c085598d661bbe91acec910b9d4850e0d7d225f3da35a9` |
| S23 | `evals/results-live-2026-12-23-realmodel.md`; `evidence/live/{real-menu-2026-12-23.md,results-live-2026-12-23-realmodel.md,raw-live-realmodel-2026-12-23.jsonl.gz}` | Authoritative real-menu eval 8 model-invocable skills, 32/32 cases/96 trials, 36 manual-only skipped; results sha `82c1ce32...`, raw gzip `f252bc7f...` |
| S24 | `evals/results-live-2026-12-23-rerun.md`; `evidence/live/{raw-live-2026-12-23.md,raw-live-2026-12-23.jsonl.gz}` | Official raw-answer-backed synthetic rerun 68/68 cases, 203/204 trials, 204 records |
| S25 | `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/zip-2026-12-23.md` | Archive M historical/superseded metadata `ee79d925...`/3,343,790 B/475 files; final release archive built from this final post-round-6 frozen commit tree + external sidecar |
| S26 | `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/kit-review-fresh.md` | Fresh/re-view append chain; L blocked; M fixed R5-01/R5-04; review chain recorded, next step new external rating |
| S27 | `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/e2e/ledgerly-summary.md` | Ledgerly `49c3cc0`, 60 tests, 10 gates, pack parity |
| S28 | `memory-bank/plans/2026-12-22-mega-improvement/rating-2026-12-22.md` | Plain-agent 85/B at `25a8f63` (2026-12-22 tree, historical) |

## Claims

- D1: Grill decisions become glossary terms and ADRs; implemented by grilling/domain-modeling workflow.
- D2: Specs publish with ready-for-agent; D3 tickets declare blocking edges.
- D4: `[DEC]` records decision and state in activeContext; SESSION requires Verified evidence.
- V1: TDD is the build primitive; V2 review is two-axis fresh-context; V3 Verified requires command+result or manual marker.
- V4: `implement` typechecks/test full suite; V5 no mandatory fresh acceptance run every ticket (documented gap).
- C1–C4: short always-on rules; skill catalog in system prompt; bodies loaded on use; stages 1–3 share one context.
- E1–E4: SESSION/log/archive provide traceability; commit SHA not mandatory per entry; evidence quality depends on author.
- M1–M4: lifecycle/archive rules; scripts automate validation/archive/sync; manual SESSION/log writes remain; upstream drift unless refreshed.

## Post-verdict evidence recorded after 87.0/B (2026-12-23; not self-scored)

- **Partial independent online provenance:** `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/provenance-2026-12-23.md` — `mattpocock/skills` pinned commit `6634aff3416b6cd9cc6ac825ab68349096ff35eb`: GitHub API HTTP 200, tree `a42d2c183f45655f1d3676714acfff2f5e5ee1df`; 16/16 upstream folder tree hashes and 16/16 upstream `SKILL.md` body hashes match `sources.lock.json`; local 17/17 body hashes match lock. `wedsamuel1230/hook` pinned `7c437cee9a6ece5b0a745d777260439018b87ee9`: private/inaccessible anonymously (API/raw 404; anonymous git requires credentials; `SKILLS_SYNC_TOKEN` unset; lock `upstream_tree` not independently checked); 1/17 source remains credentialed. Overall partial independent provenance; no full claim.
- **Second-model real-menu eval (provider-limited):** `evals/results-live-2026-12-23-realmodel-copilot.md` (sha256 `8fc4fd06d2d9040ea598a367a6149b9016132a08e431ea297ee09b117475a9ff`), `evidence/live/real-menu-copilot-2026-12-23.md`, raw `evidence/live/raw-live-realmodel-copilot-2026-12-23.jsonl.gz` (sha256 `30ca64b5f0d1b7f82f76d65a8d47930f73236eb04c97f410dfa18ca1cf89eb12`): `github-copilot/gpt-4o-mini`, 32 cases ×3 =96 trials, **27/32 cases ≥0.5, 69/96 trials passed**; 27 provider HTTP-400 prompt-token-limit failures (12,288 cap; prompts 23,905–24,902), all 69 completed trials answered correctly, 36 manual-only skipped, 0 secret hits; raw/table parity 0 mismatches. Provider-limited lower bound; real-menu mechanics demonstrated on two models; no clean capability comparison claim. Current recorded rating remains 87.0/B at M `45fe1bc`; F-01 final review/final archive/new rating next.
## Known gaps

- Current external verdict **87.0/B** (2026-12-23 at M `45fe1bc`) is recorded in `RATING.md` with raw report/metadata/prompt; prior 85.5/B at K `ecff964`, 88.0/B at `eb5e88c`, 86.5/B at `4253dd7`, 84.0/B at `f95dfe4` and plain-agent 85/B at `25a8f63` are historical.
- Authoritative real-menu run is single-model 32 cases/96 trials; 9 manual-only skills are command-driven by `disable-model-invocation: true`; second-model subset 11/12 cases ≥0.5, 18/24 correct, 2 parsed wrong, 4 unparseable, one 0/2; A/B 12 runs null lift 6/6 vs 6/6 with 0 skill reads in kit runs; no task-level skill lift demonstrated.
- Harness counts: 286/294 parsed `<skills>` entries; 362/370 rendered `- ` bullet lines in skill-listing section excluding 3 preamble rule bullets (total 365/373). F-07 wording clarified here and in harness/MANIFEST/summaries.
- Review chain: appends and findings are recorded in `evidence/kit-review-fresh.md`; L `blocked` R5-01/R5-04, M fixed them and is the frozen snapshot for the 87.0/B verdict; final release archive is built from this final post-round-6 frozen commit tree with external sidecar; next step new external fresh-context rating.
- F-05: post-verdict online provenance is partial independent: `evidence/provenance-2026-12-23.md` verifies `mattpocock/skills` pinned commit (HTTP 200; 16/16 folder trees and 16/16 `SKILL.md` bodies match lock; local 17/17 body hashes match) but `wedsamuel1230/hook` is private/404/auth-blocked (1/17 remains credentialed/unverified); no full provider-independent claim. Trigger prompts/description tuning were authored by the same effort; second-model real-menu is provider-limited (27/32 cases, 69/96 trials, 27 HTTP-400 token-limit failures, all 69 completed correct).
- Parked: remote CI matrix/push, macOS runtime, live Codex temp-home load, AntiGravity runtime, human manual Ledgerly UI/spreadsheet checks; further paid/new external rating.
- No measured token count for always-on catalog; no independent per-ticket acceptance run in `implement`; no automatic SESSION-to-commit link.

## Revision after the independent pass

The independent pass scored the repo before these fixes; they are now closed: `RATING.md` exists; memory-bank root files are filled; dependency skills bundled; SESSION has Verified and logs exist; `scripts/verify.sh` runs from a fresh `git archive` copy.

The structured rubric below is a method score. The current measurement is the external fresh-context **87.0/B** verdict in `RATING.md` (prior 85.5/B, 88.0/B, 86.5/B, 84.0/B and plain-agent 85/B are historical).
