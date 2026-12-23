# Rating: engineering skill pipeline

**Tree:** independent external fresh-context rating on frozen snapshot commit M `45fe1bc51ee4d6998d0243859bbc9c95a97c89a8`; **rating date:** 2026-12-23
**Rated commit:** `45fe1bc51ee4d6998d0243859bbc9c95a97c89a8` (current independent external verdict; prior 85.5/B on commit K `ecff964681c5be5cd6f034bd7337085ad0d9b912`, 88.0/B on `eb5e88cd62ab65ee832e70de16daff6645282687`, 86.5/B on `4253dd70d087441b4318253f845d10e26ec9e3c2`, 84.0/B on `f95dfe460aecc50ee044761c4c6eebf243f2139c` and plain-agent 85/B on `25a8f632ac3a956fc700ca063d3651b5c371be40` are historical)
**Primary method:** independent external fresh-context evaluation of the frozen snapshot; scores were formed and written before opening prior rating files.
**Current headline:** **87.0 / 100 (B)**, confidence medium-high, from the external fresh-context verdict on frozen snapshot M `45fe1bc`.
**Historical headlines:** **85.5 / 100 (B)** on commit K `ecff964`; **88.0 / 100 (B)** on `eb5e88c`; **86.5 / 100 (B)** on `4253dd7`; **84.0 / 100 (B)** on `f95dfe4`; **85 / 100 (B — high B, borderline A)** on the 2026-12-22 tree at `25a8f63` (fresh plain-agent re-rating); earlier scores were 76/75/73/72/71/70/68 (agent G 76, agent F criteria table 75).

The recorded current rating is the independent external fresh-context verdict `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/raw-report-2026-12-23-final-verdict.md` (raw, unedited; sha256 `59ef7cc8bc36b24e2946874467e650165cd1f1533c14fd30a746380f28acef49`), with prompt `evidence/rater/prompt-2026-12-23-final-verdict.md` and metadata `evidence/rater/metadata-2026-12-23-final-verdict.md` (session `external-rater-5`, `omp/19.8.9`, `opencode-go/deepseek-v4.1-flash`, high effort, 2026-12-23; one turn, 148 records). Prior report: `evidence/rater/raw-report-2026-12-23-verdict.md` (85.5/B, commit K `ecff964`, sha256 `dfe44702...`); earlier reports `raw-report-2026-12-23-final.md` (88.0/B, `eb5e88c`), `raw-report-2026-12-23-rerating.md` (86.5/B, `4253dd7`), `raw-report-2026-12-23.md` (84.0/B, `f95dfe4`) and `memory-bank/plans/2026-12-22-mega-improvement/rating-2026-12-22.md` (85/B, `25a8f63`) are historical. No Grade A claim.

**Round-6 documentation integration after the 87.0/B verdict:** current rating/pointers updated to 87.0/B at M `45fe1bc`; prior 85.5/B at K and earlier ratings retained as historical; F-07 harness wording clarified as `362/370` rendered `- ` bullet lines in the skill-listing section excluding 3 preamble rule bullets (total `365/373`), with `286/294` parsed `<skills>` entries; F-08 date clarified as upstream snapshot date 2026-12-22 vs release/validation date 2026-12-23; review chain and appends are recorded in `evidence/kit-review-fresh.md`; M archive metadata `ee79d925...`, 3,343,790 bytes, 475 entries/files is historical/superseded. Final release archive is built from this final post-round-6 frozen commit tree with external sidecar `D:/Github/skills-2026-12-23.zip.sha256`; next step new external fresh-context rating; no Grade A claim.

## Latest criteria (external fresh-context verdict, 2026-12-23 frozen snapshot M `45fe1bc`)

| Criterion | Weight | Score |
|---|---|---|
| Workflow architecture and artifact model | 15 | 13.5 |
| Install and distribution | 15 | 14.0 |
| Verification and evidence integrity | 20 | 17.5 |
| Skill quality and provenance | 15 | 13.5 |
| Context economy | 10 | 8.0 |
| Continuity and memory bank | 10 | 8.5 |
| Documentation honesty and maintainability | 10 | 8.5 |
| Eval realism | 5 | 3.5 |
| **Total** | **100** | **87.0** |

Arithmetic check: 13.5 + 14.0 + 17.5 + 13.5 + 8.0 + 8.5 + 8.5 + 3.5 = **87.0**. Grade **B**, confidence medium-high. Deciding criteria at M: Verification/evidence integrity 17.5 (outstanding evidence depth and verified M archive/raw real-menu parity, but no fresh-context re-review of M after the L `blocked` append; offline/self-referential provenance); Eval realism 3.5 (authoritative real-menu closes the synthetic gap for the 8 model-invocable skills but remains single-model, 32 cases/96 trials, 9 manual-only skills excluded by design, second-model subset small with 4 unparseable and one 0/2, A/B null lift); reinforced by Context economy 8.0 (fast path still reads ~40 KB of bank docs). No P0 integrity defect.

What the external rater ran on frozen M `45fe1bc`: `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` **325 passed, 0 failed**; `verify_feature.py 2026-12-22-mega-improvement` **11/11 PASS**; `eval_skills.py --static` **66/66**; `--outcome` **7 passed, 0 failed, 0 pending**; `sync-skills.py --check` OK; `validate_memory_bank.py .` **105 passed, 0 failed**; `verify.py --check docs` 79/0, `--check closure` 14/0; `bash -n` wrappers 5/5 and `py_compile` OK; temp installer/payload smokes all targets 17 skills/10 commands, payload static 48/48, outcome 7/0/0, bank 8/0; archive M sidecar sha256 `ee79d925cdda2cb5b492b071d42bce25a092ccd04ef3689120c6647a6c0dd327`, 3,343,790 bytes, 475 entries/files, 19 `SKILL.md`, `unzip -t`/`zipfile.testzip` clean, 0 parity diffs vs M export; raw rerun 204 records/68 cases/203 passed; real-menu raw 96 records/32 cases/96 passed/0 parse errors/secrets, table parity 0 mismatches; harness counts 286/294 parsed `<skills>` vs 362/370 listing bullet lines (control 365 / kit 373); A/B 12 runs 0.0 pp lift, 194 artifacts manifest sha256 now final `bdb2714ff05217f6b7c085598d661bbe91acec910b9d4850e0d7d225f3da35a9` (M rater historical); Ledgerly `49c3cc0` clean, 60 tests, 10/10 gates, pack parity.

## Prior criteria (external fresh-context verdict, 2026-12-23 frozen snapshot commit K `ecff964`)

| Criterion | Weight | Score |
|---|---|---|
| Workflow architecture and artifact model | 15 | 14.0 |
| Install and distribution | 15 | 14.0 |
| Verification and evidence integrity | 20 | 16.5 |
| Skill quality and provenance | 15 | 14.0 |
| Context economy | 10 | 8.0 |
| Continuity and memory bank | 10 | 9.0 |
| Documentation honesty and maintainability | 10 | 7.5 |
| Eval realism | 5 | 2.5 |
| **Total** | **100** | **85.5** |

Historical arithmetic: 14.0 + 14.0 + 16.5 + 14.0 + 8.0 + 9.0 + 7.5 + 2.5 = **85.5**. Grade B at that snapshot; K archive `5d0355...`, 3,301,945 bytes, 467 entries/files is historical/superseded. Findings fixed in rounds 5/6 included manifest hash, stale verification rationale, real-menu realism, stale page and review-chain wording.

## Historical external ratings (all prior to M)

| Label / snapshot | Commit | Score | Key historical findings |
|---|---|---:|---|
| 88.0/B final snapshot | `eb5e88c` | 88.0 | Aggregate-only full live outputs, null A/B lift; harness-count wording; round-4 archive later superseded |
| 86.5/B re-rating | `4253dd7` | 86.5 | Install/Docker/remote CI gaps; stale docs; A/B auditability limited |
| 84.0/B first external | `f95dfe4` | 84.0 | No macOS/Docker/remote CI runtime; no task-level A/B or harness session at rating time |
| 85/B plain-agent | `25a8f63` | 85 | 2026-12-22 tree; playbooks/closure evidence fixed; live work and many checks pending |
| 85.5/B verdict | `ecff964` | 85.5 | Wrong manifest hash, stale verification wording, manual-only synthetic gap, no fresh review at K, stale RATING/page notes |
| **87.0/B current verdict** | **`45fe1bc`** | **87.0** | **Verified M archive/raw real-menu; review chain in `evidence/kit-review-fresh.md`; eval realism bounded; context weight; F-07/F-08 wording; no P0** |

Historical scores A-G came from the 2026-11-30 baseline: A 68, B 70, C 73, D 71, E 72, F 75 (criteria table 75), G 76. Later rating rows in the table above are identified by score, date and commit (`f95dfe4` 84.0, `4253dd7` 86.5, `eb5e88c` 88.0, commit K `ecff964` 85.5, commit M `45fe1bc` 87.0 current); commit letters K/M are not assessment-round labels.

## Remaining gaps to A

1. **Remote CI and macOS runtime unexecuted; Docker/Bash 3.2 proofs recorded as historical runtime evidence.** The ubuntu/macos/windows matrix is statically checked but has not run on a real remote; no macOS host exists. Real GNU Bash 3.2.57 and Docker Linux proofs are recorded; macOS and remote CI remain parked.
2. **Eval realism remains bounded.** Original 204/204 aggregate-only and raw rerun 203/204 remain synthetic-menu/historical. Authoritative real-menu run (`evals/results-live-2026-12-23-realmodel.md`, `evidence/live/real-menu-2026-12-23.md`): 8 model-invocable skills, 32/32 cases ≥0.5, 96/96 trials, 8 skills avg 1.00, 0 parse errors/secrets, 36 manual-only cases skipped for 9 `disable-model-invocation: true` command-driven skills; results sha256 `82c1ce32...`, raw gzip `f252bc7f...`. Post-verdict second-model real-menu on `github-copilot/gpt-4o-mini` (`evals/results-live-2026-12-23-realmodel-copilot.md` sha256 `8fc4fd06...`; `evidence/live/real-menu-copilot-2026-12-23.md`; raw gzip sha256 `30ca64b5...`): 32 cases ×3 = 96 trials, **27/32 cases ≥0.5, 69/96 trials passed**, 27 provider HTTP 400 prompt-token-limit failures (12,288 cap), all 69 completed trials correct, 36 manual-only skipped — provider-limited lower bound; mechanics demonstrated on two models, no clean multi-model capability claim. Earlier small subset (gpt-4o-mini, 24 calls) 11/12 cases ≥0.5, 18/24 correct, 2 parsed wrong, 4 unparseable, one 0/2; A/B 12 runs 6/6 vs 6/6, 0.0 pp lift. No positive task-level lift demonstrated.
3. **Context economy.** Fast path still opens `memory-bank/activeContext.md` plus `memory-bank/SESSION.md` (12 entries; archive holds 11 older); README/HANDOVER are large and retain historical/current layers; duplicate procedure wording remains across RULES/PIPELINE/playbooks.
4. **Verification is a growing monolith with lexical checks.** `scripts/verify.py` is ~3.9k lines with many text/regex checks and fixtures; stale-claim checks are lexical heuristics despite adversarial probes.
5. **Review chain and next step.** Historical review findings and appends are recorded in `evidence/kit-review-fresh.md`; commit L `dabdd97` was blocked on R5-01/R5-04 and commit M fixed those. Final release archive is built from this final post-round-6 frozen commit tree with external sidecar `D:/Github/skills-2026-12-23.zip.sha256`; next step is a new external fresh-context rating of the corrected tree.
6. **Provenance is partially independently verified.** Post-87.0 online check (`evidence/provenance-2026-12-23.md`): `mattpocock/skills` pinned commit `6634aff3...` verified online (HTTP 200; 16/16 upstream folder trees and 16/16 `SKILL.md` bodies match lock; local 17/17 body hashes match); `wedsamuel1230/hook` `7c437cee...` private/anonymously blocked (API/raw 404, anonymous git credentials required, token unset) leaves 1/17 credentialed/unverified — no full provider-independent provenance claim. Description/trigger prompts were authored by the same effort; skill quality is inherited upstream.

Resolved since the historical baseline: the `uv`/network bank-validation dependency (now stdlib `validate_memory_bank.py`) and the optional `writing-plans` dependency (now explicitly out of the 17-skill bundle). Round-5/6 fixes corrected manifest hash to final `bdb2714ff05217f6b7c085598d661bbe91acec910b9d4850e0d7d225f3da35a9` (193 rows + manifest = 194 files; R6-02 per-row harness edit applied first), stale verification wording, Ledgerly `49c3cc0` plan correction, real-menu evidence, page/current rating 87.0/B at M, harness 362/370 listing + 365/373 total wording, snapshot/release date wording, and session archive (11 archived, 10 current, validator 111/0). M archive (`ee79d925...`, 3,343,790 bytes, 475 entries/files, 19 `SKILL.md`) is verified for M and historical/superseded; final release archive is built from this final post-round-6 frozen commit tree with external sidecar `D:/Github/skills-2026-12-23.zip.sha256`; review chain is recorded in `evidence/kit-review-fresh.md`. No Grade A claim.

## Path to A and S

| Priority | Action | Dimension |
|---|---|---|
| P0 | Run a new external fresh-context rating of this final post-round-6 frozen tree + archive/sidecar; no Grade A claim | Verification / Evidence |
| P0 | Run the CI matrix green on a real remote (ubuntu/macos/windows) with recorded run IDs; macOS runtime still needs a real host | Verification / Evidence |
| P0 | Extend task-level A/B beyond the ceiling-effect pair (harder tasks or multi-model); preserve hidden tests/raw outputs; add a full second-model real-menu run | Eval realism |
| P1 | Run live Codex/AntiGravity runtime checks and record trigger/limits | Verification |
| P1 | Keep stale-claim detection current and strengthen behavioral evidence where text-presence checks overclaim | Evidence / Honesty |
| P2 | Final release archive from this final frozen commit tree; external sidecar checksum/size/entries/integrity/parity at `D:/Github/skills-2026-12-23.zip.sha256`; M archive historical/superseded | Maintenance |

[INFERENCE] Closing the P0 items should move the tree toward A; that is a projection, not a measurement. No A or S grade is claimed.

**S grade** is not a higher self-score. It requires: 92+ from a fresh agent; five consecutive sessions with zero skipped verification rows; CI green for 30 days; one-command install verified on two harnesses by another agent; one ticket completed by another agent without help; and the behavioural eval passing on a pinned harness.

## Structured rubric (appendix)

An earlier verifier scored the method with `agent-method-rating` on six dimensions.

| Context | Scores (decision, verification, context, reuse, evidence, maintenance) | Total | Grade |
|---|---|---|---|
| Single-session | 4,4,4,4,3,3 | 74 | B |
| Multi-session | 5,4,4,4,3,2 | 76 | B |

This scores the method, not the shipped deliverable. The external verdict is the headline.

**Post-verdict evidence recorded after the 87.0/B report (not self-scored; current recorded rating remains 87.0/B at frozen snapshot M `45fe1bc`):** `evidence/provenance-2026-12-23.md` records partial independent online provenance: `mattpocock/skills` pinned `6634aff3416b6cd9cc6ac825ab68349096ff35eb` exists HTTP 200, tree `a42d2c183f45655f1d3676714acfff2f5e5ee1df`, 16/16 upstream folder trees and 16/16 SKILL.md bodies match `sources.lock.json`; local 17/17 body hashes match lock; `wedsamuel1230/hook` `7c437cee9a6ece5b0a745d777260439018b87ee9` is private/inaccessible anonymously (API 404, raw 404, anonymous git requires credentials, `SKILLS_SYNC_TOKEN` unset), so 1/17 source remains credentialed; no full independent provenance claim. `evals/results-live-2026-12-23-realmodel-copilot.md` (sha256 `8fc4fd06...`), `evidence/live/real-menu-copilot-2026-12-23.md`, raw `evidence/live/raw-live-realmodel-copilot-2026-12-23.jsonl.gz` (sha256 `30ca64b5...`) record second-model real-menu on `github-copilot/gpt-4o-mini`: 32 cases ×3 =96 trials, 27/32 cases ≥0.5, 69/96 trials passed, 27 provider HTTP 400 prompt-token-limit failures (12,288 cap), all 69 completed trials correct, 36 manual-only skipped; provider-limited lower bound, real-menu mechanics demonstrated on two models, no clean capability claim. Review chain is recorded in `evidence/kit-review-fresh.md`; final release archive is built from this final post-round-6 frozen commit tree with external sidecar; next step new external fresh-context rating.
## Sources

- Current external fresh-context verdict (87.0/B, 2026-12-23 at M `45fe1bc`): `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/raw-report-2026-12-23-final-verdict.md` (prompt/metadata `prompt-2026-12-23-final-verdict.md`/`metadata-2026-12-23-final-verdict.md`; sha256 `59ef7cc8...`)
- Prior external fresh-context verdict (85.5/B on commit K `ecff964`): `evidence/rater/raw-report-2026-12-23-verdict.md` (prompt/metadata verdict alongside; sha256 `dfe44702...`)
- Prior external final rating (88.0/B at `eb5e88c`): `evidence/rater/raw-report-2026-12-23-final.md` (prompt/metadata alongside)
- Prior external re-rating (86.5/B at `4253dd7`): `evidence/rater/raw-report-2026-12-23-rerating.md` (prompt/metadata alongside)
- Prior external rating (84.0/B at `f95dfe4`): `evidence/rater/raw-report-2026-12-23.md`
- Prior plain-agent re-rating (85/B, 2026-12-22 tree at `25a8f63`): `memory-bank/plans/2026-12-22-mega-improvement/rating-2026-12-22.md`
- Live/e2e evidence: `evidence/live/{real-menu-2026-12-23.md,results-live-2026-12-23-realmodel.md,raw-live-realmodel-2026-12-23.jsonl.gz,harness-2026-12-23.md,ab-2026-12-23.md,summary.md}`, `evals/results-live-2026-12-23-realmodel.md`, `evals/results-live-2026-12-23-rerun.md`, `evidence/provenance-2026-12-23.md`, `evals/results-live-2026-12-23-realmodel-copilot.md`, `evidence/live/{real-menu-copilot-2026-12-23.md,raw-live-realmodel-copilot-2026-12-23.jsonl.gz}`, `evidence/e2e/ledgerly-summary.md`, `evidence/zip-2026-12-23.md`
- Historical evidence: `evidence/{bash32,docker,kit-polish,kit-fixes,kit-review-fresh}-2026-12-23.md`, `memory-bank/archive/sessions-2026.md`, `evals/results-live-2026-12-23.md`, `evals/results-2026-12-22.md`
- Fresh-context review: `memory-bank/plans/2026-12-22-mega-improvement/review.md`
- Convergence/verification: `memory-bank/plans/2026-12-22-mega-improvement/{convergence.md,verification.md}`
- Historical plain-agent evidence: `memory-bank/plans/2026-11-30-skill-pipeline/research/plain-agent-ratings-2026-11-30.md`
- Historical grade path/upstream comparison: `memory-bank/plans/2026-11-30-skill-pipeline/research/{grade-a-2026-11-30.md,open-source-comparison-2026-11-30.md}`
