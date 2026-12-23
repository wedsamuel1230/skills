# Rating evidence pack

Date: 2026-11-30 (historical baseline); updated 2026-12-23
Target: the installed engineering skill set plus its operating pipeline.
Context: solo developer, omp harness, local git repo, long-term project work.
Scores live in `RATING.md`; this file indexes current external-rating evidence and links history. Raw reports, JSONL/gzip, results and review appends remain unedited.

## 2026-12-23 external fresh-context verdict (current: 85.0/B at P `aa19cf3`)

- **Result:** **85.0 / 100 — Grade B (not A)**, confidence high (~0.85), on frozen snapshot P `aa19cf306ef78a8217a2805fe2585d3d33208992` (independent external fresh-context verdict, `external-rater-6`; scores formed/written before opening prior rating files; no P0). P is the rated tree; next external fresh-context rating follows this final frozen tree.
- **Raw report (unedited):** `evidence/rater/raw-report-2026-12-23-verdict-final.md` (sha256 `86e5558647903d28f4babacaa84b2920437242e76e01409bfecf8089c39d0d84`); prompt/metadata `prompt-2026-12-23-verdict-final.md`/`metadata-2026-12-23-verdict-final.md`; session `external-rater-6` (new-context `omp` worker, `omp/19.8.9`, `opencode-go/deepseek-v4.1-flash`, high effort; one turn, 257 records).
- **Criteria:** Workflow 13.0/15, Install 14.0/15, Verification 17.0/20, Skill/provenance 13.5/15, Context economy 7.5/10, Continuity 8.5/10, Docs 8.5/10, Eval realism 3.0/5 → 85.0/100 (B).
- **Findings:** F-01 Low stale current counts in plan/verification (`326/0`, docs `80/0`) vs P (`330/0`, docs `84/0`); F-02 Low–Medium upstream `memory-bank-management` `uv run scripts/...` + missing `templates.obsidian/`; F-03 Medium eval realism ceiling (real-menu 96/96, A/B 0.0 pp lift, 0 skill reads in kit runs, 9/17 manual-only); F-04 Low–Medium context economy (~45 KB recovery, README 19.4 KB, RATING pair 34 KB, page 204 KB); F-05 Low 4,092-line lexical/regex sensor monolith; F-06 Low parked surfaces honest; F-07 Info archive/sidecar/evidence/hash/parity verified exactly.
- **Rater-6 ran on P:** `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` **330/0**; docs 84/0; feature 11/11; static 66/66; outcome 7/0/0; sync OK; bank 111/0; `bash -n` 5/5; `py_compile` OK; temp installer/payload smokes (17 skills/10 commands; payload static 48/48, outcome 7/0/0, bank 8/0); Ledgerly 60 tests, 10 gates, 48/48, 7/0/0, bank 31/0, pack 28/28.
- **Archive inspected at P:** `D:/Github/skills-2026-12-23.zip` + external sidecar `D:/Github/skills-2026-12-23.zip.sha256`: 3,345,140 B, 483 entries/files, 19 `SKILL.md`, SHA-256 `9b3a8bc410c3a73a05bcaa63cf68a517f3b38fbcf2dca84a995eabe368d77a0a`, `sha256sum -c` OK, `unzip -t`/`testzip` clean, 483/483 parity vs P export, no caches/secrets/nested archives. M `ee79d925...`/3,343,790 B/475 files, K `5d0355...`/3,301,945 B/467 and 88-rater `7b681d...`/3,251,954 B/459 are superseded (`docs/rating-history.md`).
- **Post-verdict docs/context trim (post-P, in this tree):** F-01 counts -> pointers/check; F-02 divergence in `NOTICE.md`/`README.md`; F-04 activeContext <=2 KB + `SESSION-INDEX.md` + trimmed docs/history in `docs/`; F-03/F-05/F-06 remain gaps. Details/metrics: `evidence/docs-trim-2026-12-23.md`. No new rating/Grade A claim.
- **Round-7 post-rating evidence (post-P, in this tree; not in P; current rating stays 85.0/B at P):** `opencode-go/glm-5.4` full real-menu (`evals/results-live-2026-12-23-realmodel-glm-5.4.md` 8934 B sha256 `13d6405a2f72191a6485e0e480f59d40fb14bb74e05d1f36919a63327be9a78b`; evidence copy same; raw gzip `evidence/live/raw-live-realmodel-glm-5.4-2026-12-23.jsonl.gz` 5628 B sha256 `9ec913428e115244f8fcc87a77b4f27dfcf47f309e55b818847be7fd45f35ed5`; report `evidence/live/real-menu-glm-5.4-2026-12-23.md`): 32×3=96 trials, **32/32 cases ≥0.5, 95/96 trials**, 0 errors/parse/timeouts, 36 manual-only skipped; one false-positive negative `memory-bank-management-neg-en-train` trial 3 chose `memory-bank-management` (case 2/3; skill avg 0.92, other 7 skills 1.00). Two strong models now 32/32 cases (DeepSeek 96/96; GLM 95/96); still synthetic 8-skill menu/single prompt. **`implement-spec` exercise PASS on temp Ledgerly clone** (`evidence/implement-spec-2026-12-23.md`): branch `exercise/implement-spec`, T1→T2 fresh `omp` sessions (`01a2a0ca...` T1 commit `7e7405e`/merge `10a3e1b`; `01a2a0cb...` T2 commit `492424c`/merge `00f5b77`), baseline 39 tests → T1 41 tests/15-15 contract → T2/final 44 tests/46-46 contract + `check.py` OK; closes exercise gap on temp clone, not production Ledgerly; tracker/PR/code-review-agent skipped as recorded.
- **Parked / not claimed:** macOS runtime, remote CI/push, live Codex/AntiGravity, human manual UI/spreadsheet checks, further paid evals and a new external fresh-context rating after this final frozen tree (separate approval + pinned model required). Docker Linux and Bash 3.2 proofs are recorded historical evidence.

## Historical evidence and prior verdicts

Prior external verdicts (historical) — 87.0/B at M `45fe1bc`, 85.5/B at K `ecff964`, 88.0/B at `eb5e88c`, 86.5/B at `4253dd7`, 84.0/B at `f95dfe4`, plain-agent 85/B at `25a8f63` — plus review/remediation chain, provenance, live/synthetic/real-menu runs, harness/A-B artifacts, runtime proofs and Ledgerly validation are in `docs/evidence-history.md`. Raw reports/prompts/metadata remain under `evidence/rater/`; historical rating table is in `docs/rating-history.md`.

## Sources

- Current verdict: `evidence/rater/raw-report-2026-12-23-{verdict-final,verdict,final,rerating,}.md` + prompt/metadata alongside; current 85.0/B at P `aa19cf3`, prior verdicts historical.
- Evidence/history: `evidence/{bash32,docker,provenance,zip,kit-fixes,kit-review-fresh}-2026-12-23.md`; `evidence/live/{harness,ab,real-menu-2026-12-23,real-menu-glm-5.4-2026-12-23,artifacts/MANIFEST.md}` (artifacts 194 files, manifest sha `bdb2714f...`); `evals/results-live-2026-12-23*.md`; `evidence/e2e/ledgerly-summary.md`; `evidence/implement-spec-2026-12-23.md`; `docs/{rating-history,evidence-history}.md`; `memory-bank/plans/2026-11-30-skill-pipeline/research/`; `memory-bank/plans/2026-12-22-mega-improvement/rating-2026-12-22.md`.

## Known gaps

- Current verdict **85.0/B** (2026-12-23 at P `aa19cf3`) in `RATING.md` with raw report/metadata/prompt; P is rated tree; historical ratings in `docs/rating-history.md`; no Grade A claim.
- Eval realism bounded: real-menu 8 model-invocable skills/32 cases; two strong models 32/32 cases (DeepSeek 96/96; GLM 95/96, one false-positive negative); 9 manual-only skills command-driven; gpt-4o-mini provider-limited (27/32 cases, 69/96); still synthetic 8-skill menu/single prompt; A/B 0.0 pp lift/0 skill reads in kit runs; no fresh rating.
- Workflow exercise: `implement-spec` temp-clone PASS (T1→T2 fresh sessions, 44 tests, 46/46 contract, `check.py` OK); not production Ledgerly; no tracker/PR/code-review-agent run recorded.
- Context economy residual: rater-6 measured ~45 KB recovery and 204 KB page before trim; no re-measurement; page remains large.
- Verification monolith/heuristic stale-claim checks; parked macOS/remote CI/live Codex/AntiGravity/manual UI; provenance partial independent (16/17 online verified; `wedsamuel1230/hook` 1/17 blocked); no full provider-independent claim.
- Review chain in `evidence/kit-review-fresh.md`; P is frozen rated tree; P archive/sidecar inspected by rater-6; next external fresh-context rating after this final frozen tree.

## Revision note

The 2026-11-30 baseline pass scored the repo before later fixes (RATING file, filled bank, bundled dependency skills, SESSION Verified/logs, fresh-archive verify); those are closed; details in `docs/evidence-history.md`. The structured rubric in `docs/rating-history.md` is a method score; current measurement is the external **85.0/B** verdict in `RATING.md`, prior ratings historical.
