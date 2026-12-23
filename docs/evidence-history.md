# Evidence history

Historical evidence narratives and review-chain details moved out of `RATING-EVIDENCE.md`. All raw reports, raw JSONL/gzip, JSON results and review appends remain in place unedited under `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/` and `evals/`.

## Prior external verdict — 85.0/B at P (external-rater-6; historical)

- Raw report: `evidence/rater/raw-report-2026-12-23-verdict-final.md` (sha256 `86e5558647903d28f4babacaa84b2920437242e76e01409bfecf8089c39d0d84`); prompt/metadata: `evidence/rater/prompt-2026-12-23-verdict-final.md`, `metadata-2026-12-23-verdict-final.md`; session `external-rater-6`, one turn, 257 records. Historical after rater-7's 87.0/B at R `cd6f05b`.
- Criteria: Workflow 13.0/15, Install 14.0/15, Verification 17.0/20, Skill quality/provenance 13.5/15, Context economy 7.5/10, Continuity 8.5/10, Docs honesty/maintainability 8.5/10, Eval realism 3.0/5 → 85.0/100 (B).
- Findings: F-01 stale current counts in plan/verification; F-02 upstream `memory-bank-management` `uv`/missing-template divergence; F-03 eval realism ceiling; F-04 context economy; F-05 regex sensor monolith; F-06 honestly parked surfaces; F-07 archive/evidence integrity verified.
- Post-P docs/context trim (historical): `evidence/docs-trim-2026-12-23.md`. P was historical after R `cd6f05b`; current rating is 87.0/B at R; no new rating claim from these fixes.

## Prior external verdicts (historical)

- **87.0/B at M `45fe1bc`** — `evidence/rater/raw-report-2026-12-23-final-verdict.md` (sha256 `59ef7cc8...`), prompt/metadata final-verdict alongside; rater ran verify 325/0, docs 79/0, feature 11/11, static 66/66, outcome 7/0/0, bank 105/0; M archive `ee79d925...` (3,343,790 bytes, 475 files, 19 SKILL.md) verified and now historical/superseded.
- **85.5/B at K `ecff964`** — `raw-report-2026-12-23-verdict.md` (sha256 `dfe44702...`), prompt/metadata verdict alongside; findings included wrong manifest hash, stale verification wording, manual-only synthetic gap, stale RATING/page notes; K archive `5d035556...` (3,301,945 bytes, 467 files) historical/superseded.
- **88.0/B at `eb5e88c`** — `raw-report-2026-12-23-final.md` (sha256 `9d79b7e4...`), prompt/metadata final alongside; raw-answer-backed rerun 203/204, Docker proof, round-4 finalization; 88-rater archive `7b681d...` (3,251,954 bytes, 459 files) historical/superseded.
- **86.5/B at `4253dd7`** — `raw-report-2026-12-23-rerating.md` (sha256 `ec9f0974...`), prompt/metadata rerating alongside; round-3 A/B audit artifacts and archive wording fixes.
- **84.0/B at `f95dfe4`** — `raw-report-2026-12-23.md` (sha256 `af6cedfb...`), prompt/metadata base alongside; round-2 remediation.
- **85/B plain-agent at `25a8f63`** — `memory-bank/plans/2026-12-22-mega-improvement/rating-2026-12-22.md`.

## Review and remediation chain (historical)

- Fresh kit review at `e23a5f1` found F-01..F-07; fixed at `f57e8d5`/`f686e4b`. Re-review at `f686e4b` blocked on N-01..N-03; remediated at `6a8064a` with docs follow-up `cd008aa`; final re-review appended at `cd008aa` returned `ready for external rating`.
- Round-2/3/4 fixes recorded Bash 3.2.57 and Docker Linux proofs, harness `skill://grilling` session, A/B null lift and preserved 194 artifact files (`MANIFEST.md` sha256 `bdb2714ff05217f6b7c085598d661bbe91acec910b9d4850e0d7d225f3da35a9`; 193 rows + manifest = 194 files), raw rerun 203/204 with 204 JSONL records, and raw real-menu 96 records/32 cases/96 passed; prior reports/review appends preserved unedited.
- Round-5 re-review at L `dabdd975` appended in `evidence/kit-review-fresh.md` returned `blocked` on R5-01 stale page and R5-04 final-archive build issue; R5-01 page, R5-02 detector and R5-03 SESSION correction were fixed and included in M. M fixed L's blockers and was independently rated 87.0/B.
- Round-6/P integration clarified F-07 harness counts (286/294 parsed `<skills>` entries; 362/370 listing-section `- ` bullet lines excluding 3 preamble bullets; total 365/373), F-08 dates (upstream snapshot 2026-12-22 vs release/validation 2026-12-23), current-rating pointers, provenance and second-model real-menu evidence. P is the frozen tree rated by external-rater-6 (85.0/B); review chain and appends are recorded in `evidence/kit-review-fresh.md`.

## Live/runtime/provenance evidence (historical and current)

- **Provenance:** `evidence/provenance-2026-12-23.md` records `mattpocock/skills` pinned commit `6634aff3...` verified online (HTTP 200; 16/16 folder tree hashes and 16/16 `SKILL.md` body hashes match `sources.lock.json`; local 17/17 body hashes match); `wedsamuel1230/hook` `7c437cee...` private/anonymously blocked (API/raw 404, anonymous git credentials required, token unset), 1/17 remains credentialed/unverified; partial independent provenance, no full claim.
- **Synthetic-menu runs:** original 68×3 aggregate-only 204/204 historical (`evals/results-live-2026-12-23.md`); official raw-answer-backed rerun 68/68 cases ≥0.5, 203/204 trials, 204 raw JSONL records, 0 parse errors/secrets, no cherry-pick (`evals/results-live-2026-12-23-rerun.md`, raw gzip sha `13c355b9...`).
- **Real-menu runs:** authoritative run 8 model-invocable skills, 32/32 cases ≥0.5, 96/96 trials, 8 skills avg 1.00, 36 manual-only cases skipped for 9 `disable-model-invocation: true` skills, 0 errors/secrets (`evals/results-live-2026-12-23-realmodel.md` sha `82c1ce32...`; raw gzip `f252bc7f...`). Second model `github-copilot/gpt-4o-mini`: 32 cases ×3 = 96 trials, 27/32 cases ≥0.5, 69/96 trials passed; 27 provider HTTP 400 token-limit failures (12,288 cap; prompts 23,905–24,902), all 69 completed correct, 36 manual-only skipped, 0 secrets; provider-limited lower bound (`evals/results-live-2026-12-23-realmodel-copilot.md` sha `8fc4fd06...`; raw gzip `30ca64b5...`); second-model subset 11/12 cases ≥0.5, 18/24 correct, 2 parsed wrong, 4 unparseable, one 0/2 (`evals/results-live-copilot-gpt-4o-mini-2026-12-23.md` sha `90d1cb99...`).
- **Round-7 second strong-model real-menu:** `opencode-go/glm-5.4` full real-menu (`evals/results-live-2026-12-23-realmodel-glm-5.4.md` 8934 B sha `13d6405a...`; evidence copy same; raw gzip `evidence/live/raw-live-realmodel-glm-5.4-2026-12-23.jsonl.gz` 5628 B sha `9ec91342...`; report `evidence/live/real-menu-glm-5.4-2026-12-23.md`): 32 cases ×3 = 96 trials, **32/32 cases ≥0.5, 95/96 trials**, 0 errors/parse/`?`/timeouts, 36 manual-only skipped; one false-positive negative `memory-bank-management-neg-en-train` trial 3 chose `memory-bank-management` (case 2/3; skill avg 0.92, other 7 skills 1.00). Two strong models now 32/32 cases; still synthetic 8-skill menu/single prompt.
- **Harness and A/B:** harness session B loaded/followed `skill://grilling`; `<skills>` entries 286/294 parsed, 362/370 listing-section bullets (total 365/373); A/B 12 runs 6/6 vs 6/6, 0.0 pp lift ceiling, 0 `skill://` reads in 6 kit runs, 193/193 artifacts verified; `evidence/live/{harness,ab,summary,artifacts/MANIFEST.md}`.
- **Runtime proofs:** real GNU Bash 3.2.57 Linux proof and Docker Linux proof (Debian 13, bash 5.2.37, Python 3.11.14; bash -n 6/6, install exit 0, installer 53/0, verification 50/0, static 66/66) in `evidence/{bash32,docker}-2026-12-23.md`; Windows PowerShell 5.1/pwsh 7/Git Bash/WSL recorded in `evidence/runtime-2026-12-23.md`; macOS, remote CI, live Codex/AntiGravity, manual UI checks parked.
- **Ledgerly validation:** `D:/Github/skills-e2e-project-2026-12-23` at `49c3cc0e887b6f1645d3e624f6ae221c31c6cede`: 60 tests, 10/10 gates, static 48/48, outcome 7/0/0, bank 31/0, evidence pack 28/28 byte-identical (24 plan files + 3 docs + generated `verify-ledgerly/SKILL.md`); `evidence/e2e/ledgerly-summary.md`.
- **Round-7 implement-spec exercise:** `evidence/implement-spec-2026-12-23.md` PASS on a temp Ledgerly baseline clone (`4174309`), branch `exercise/implement-spec`, T1→T2 vertical graph, two fresh `omp` sessions (`01a2a0ca...` T1 commit `7e7405e`/merge `10a3e1b`; `01a2a0cb...` T2 commit `492424c`/merge `00f5b77`), baseline 39 tests → T1 41 tests/15-15 contract → T2/final 44 tests/46-46 contract + `check.py` OK; not production Ledgerly; tracker/PR/code-review-agent skipped as recorded.
- **Manifest/date/hash fixes:** manifest final hash `bdb2714ff05217f6b7c085598d661bbe91acec910b9d4850e0d7d225f3da35a9`; snapshot date 2026-12-22 vs release/validation 2026-12-23; F-07 wording; stale-claim detectors and probes in `scripts/verify.py`.
- **Parked items:** remote CI matrix/push (owner Wed), macOS runtime, live Codex/AntiGravity, human manual Ledgerly UI/spreadsheet checks (`Manual: not performed`), further paid evals/new external rating (approval + pinned model required); further live/paid run not performed; no Grade A claim.

## Round-8 skill-following A/B evidence (post-R, 2026-12-23; rating unchanged)

- **Report:** `evidence/live/skill-following-ab-2026-12-23.md` (sha256 `6c53253c1031017125f9552f1e26c0092cc076813461f14729bed73f2bbfa314`); **artifact directory:** `evidence/live/skill-following/` (89 files, 1,449,941 bytes): `preregistration.md` sha `6f22866471ba10087c74c4fa09d9c63c0fbc74df6ba326f4211b8b4771368177`, `results.json` sha `4222189e70d57b953ce196863f21544d09469092d08e1ac6ca7cd2440413dd41`, `grader.py` sha `c5090f38e19cd94bd6e05983a083a8afe289e708b4f275022d33da07f4a32082`, `prompt.txt` sha `11871df7598b65fedaf1870184bffd2d391d87063fa42420b0c4cc18dac69a1c`, `runner.sh` sha `39d7b04481da8048cf23dd04ec02144d3f52efefa09501fd4c5540fb53826d1b`; 6 raw `runs/*/session.jsonl.gz` present (control `ccf1f27d...`, `2d018562...`, `376e59f7...`; kit `9af311d3...`, `4d7d6102...`, `f5ed270f...`).
- **Setup:** 2 arms×3 trials on Ledgerly `4174309` (`omp/19.8.9`, `opencode-go/deepseek-v4.1-flash`): control plain copy with temp HOME + 0 installed skills vs kit payload/home 17 skills; all 6 exit 0, no edits.
- **Result (pre-registered rubric fixed before outputs; not changed):** all-5-checks overall **control 0/3 vs kit 0/3 (null, 0.0 lift)** because neither arm emitted literal `Round 1`; subchecks: ≥4 numbered questions/recommendation blocks kit 3/3 vs control 0/3, waits/no Round2 0/3 both, no edits 3/3 both; kit read `skill://grilling` 3/3, control read omp-bundled `skill://grill-me` 3/3 (control not skill-free).
- **Limits:** single model, one task, n=3, structural regex rubric, control has adjacent bundled skill; no general/capability lift claim; current rating remains 87.0/B at R and is not changed by this post-R evidence.

## Sources index

| ID | Path | What it shows |
|---|---|---|
| S1 | `~/.omp/agent/AGENTS.md` | Harness always-on rules |
| S2–S12 | Root skill folders | Pipeline skills and bank workflow |
| S13–S15 | `memory-bank-management/SKILL.md`, references, `setup-matt-pocock-skills/SKILL.md` | Bank read order/lifecycle; setup workflow; upstream divergence noted in NOTICE/README |
| S16 | `ask-matt/SKILL.md` (not bundled) | Harness phase-boundary model |
| S17 | `evidence/rater/raw-report-2026-12-23-final-verdict-2.md` | Current external verdict 87.0/B at R; prompt/metadata final-verdict-2 alongside |
| S17a–S20 | Prior rater reports | Historical 85.0/B at P (`raw-report-2026-12-23-verdict-final.md`), 87.0/B at M, 85.5/B at K, 88.0/B, 86.5/B, 84.0/B |
| S21 | `evidence/{bash32,docker}-2026-12-23.md` | Real Bash 3.2.57 and Docker Linux runtime proofs |
| S22 | `evidence/live/{harness,ab,artifacts/MANIFEST.md}` | Harness session, A/B null lift, preserved artifacts |
| S23 | `evals/results-live-2026-12-23-realmodel.md`, `evidence/live/real-menu-2026-12-23.md` | Authoritative real-menu run |
| S24 | `evals/results-live-2026-12-23-rerun.md`, `evidence/live/raw-live-2026-12-23.jsonl.gz` | Official raw-answer-backed rerun |
| S25 | `evidence/zip-2026-12-23.md` | Archive architecture and historical metadata |
| S26 | `evidence/kit-review-fresh.md` | Fresh/re-view append chain |
| S27 | `evidence/e2e/ledgerly-summary.md` | Ledgerly validation evidence |
| S29 | `evals/results-live-2026-12-23-realmodel-glm-5.4.md`, `evidence/live/results-live-2026-12-23-realmodel-glm-5.4.md`, `evidence/live/real-menu-glm-5.4-2026-12-23.md`, `evidence/live/raw-live-realmodel-glm-5.4-2026-12-23.jsonl.gz` | GLM-5.4 full real-menu 32/32 cases, 95/96 trials, one false-positive negative, 0 errors |
| S30 | `evidence/implement-spec-2026-12-23.md` | implement-spec temp-clone exercise PASS (T1→T2, 44 tests, 46/46 contract, not production Ledgerly) |
| S28 | `memory-bank/plans/2026-12-22-mega-improvement/rating-2026-12-22.md` | Plain-agent 85/B at `25a8f63` (historical) |
