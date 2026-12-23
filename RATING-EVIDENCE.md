# Rating evidence pack

Documentation date: 2026-12-22 (baseline 2026-11-30; updated 2026-12-23). Scores live in `RATING.md`; this file indexes current external-rating evidence and links history. Raw reports, JSONL/gzip, results and review appends remain unedited.

## 2026-12-23 external fresh-context verdict (current: 83.0/B at AB `ca02cf9`)

- **Result:** **83.0 / 100 — Grade B (not A)**, confidence 0.80, on frozen snapshot AB `ca02cf9209097beda0d08ddb42d4dd7b6764f48a` (independent external fresh-context verdict, session `external-rater-11`; independent table written before opening prior rating files; no P0). AB is the rated tree; next external rating follows final frozen commit.
- **Raw report (unedited; preserved in tree/evidence):** `evidence/rater/raw-report-2026-12-23-final-verdict-6.md` (24,419 B; sha256 `209049c55c9dc9eff2d18daa665f8f236b3666e48c73eae7115b51328b354453`); prompt/metadata `evidence/rater/{prompt,metadata}-2026-12-23-final-verdict-6.md`; session `external-rater-11` (new-context `omp` worker, one turn, 144 records, 2026-12-23 16:36–16:48).
- **Criteria:** Workflow 12.5/15, Install 14.5/15, Verification 17.5/20, Skill/provenance 13.5/15, Context economy 7.0/10, Continuity 8.5/10, Docs 7.0/10, Eval realism 2.5/5 → 83.0/100 (B).
- **Findings:** F1 Medium archive evidence named Z while actual archive/sidecar AB (fixed: current docs AB source, Z/W historical); F2 Medium plan lacked `convergence.md` (fixed: added Status: converged; closure/real-project require it); F3 Medium stale `techContext.md` claims (refreshed); F4 Medium `verify.py` monolith and stale docs-trim metrics (metrics refreshed; monolith residual); F5 Medium eval-realism ceiling (open); F6 Low e2e historical W/86 wording (clarified historical); F7 Low AB/Z rating boundary (current explicitly AB); F8 Low repo/rater-loop bloat; F9 Low text-heavy gates; F10 Low runtime/live proofs inspected not re-executed.
- **Rater-11 ran on AB:** `verify.py` **430/0**; docs 146/0; installer 68/0; real-project 23/0; feature 11/11 both plans; static 66/66; outcome 7/0/0; sync OK; bank 156/0; `bash -n` 6/6; `py_compile` OK; temp smokes; archive AB integrity/729-file parity via external sidecar `D:/Github/skills-2026-12-23.zip.sha256`; raw live/table recomputation; Ledgerly 60 tests/10 gates/48/48/7/0/0/bank 31/0, pack 28/28 normalized (24/28 raw-byte; 4 EOL-only).
- **Current-tree fixes (post-AB/current; no separate rating):** F1–F4/F6/F7 docs/closure corrections; F5/F8–F10 limits tracked; no Grade A claim.
- **Parked / not claimed:** remote CI/push, macOS runtime, live Codex/AntiGravity, manual UI/spreadsheet checks, further paid evals and the next external rating after final frozen commit (approval + pinned model); recorded Docker/Bash/online provenance inspected, not re-executed by rater-11; no Grade A claim.

## Additional cross-model external review (outside repo; not committed)

Additional cross-model external review (GLM-5.4, fresh context, AA `22da8d23`) scored **78/C**; raw report preserved outside repo at `D:/Github/skills-2026-12-23-glm-raw-report.md` (not committed; no Grade A claim). Not the current in-tree rater verdict.

## Historical verdicts (87.5/B at Z, 86.0/B at W and earlier)

- **87.5/B at Z `7e3bfa3824eed326d0a90701a65810a46822e161`** — rater-10, 2026-12-23; raw `evidence/rater/raw-report-2026-12-23-final-verdict-5.md` (33,258 B; sha256 `43875817cccc2665d85c117ea50c9d603a1fbd23b67af62fb5e75f0900da81ba`), prompt/metadata `final-verdict-5`; criteria W13.5/I14.0/V17.5/S13.5/C8.0/Cont9.0/Docs8.0/Eval4.0; confidence 0.82; no P0; historical since rater-11.
- **86.0/B at W `8b0644e4c36b2bbd1e4df3b60e2322a7278adbc4`** — rater-9, 2026-12-23; raw `evidence/rater/raw-report-2026-12-23-final-verdict-4.md` (25,711 B; sha256 `d1f5da11efdcaa0b399a791ed811f98d191172bbf3e593161b4c360c1f971d2d`), prompt/metadata `final-verdict-4`; criteria W14.0/I13.5/V17.0/S13.5/C8.0/Cont8.5/Docs8.0/Eval3.5; high confidence ~0.85; no P0; historical.
- **88.5/B at T `00655c0`** — raw `raw-report-2026-12-23-final-verdict-3.md` (20,059 B; sha `5ec4d6aa...`); **87.0/B at R `cd6f05b`** — raw final-verdict-2 (sha `38046bd8...`); **85.0/B at P `aa19cf3`** — raw verdict-final (sha `86e55586...`); **87.0/B at M `45fe1bc`** — raw final-verdict (sha `59ef7cc8...`); **85.5/B at K `ecff964`**; **88.0/B at `eb5e88c`**; **86.5/B at `4253dd7`**; **84.0/B at `f95dfe4`**; plain-agent **85/B at `25a8f63`**; all historical (`docs/rating-history.md`, `docs/evidence-history.md`).

## Post-rating evidence (no rating change; checks/review history)

- **Provenance:** `evidence/provenance-2026-12-23.md` + `evidence/hook-upstream-diff-2026-12-23.md`: **17/17 commits/folder trees verified online** (16 `mattpocock/skills` + private `wedsamuel1230/hook` via authenticated `gh`); **16/17 upstream-identical bodies**; `memory-bank-management` intentional local fork (6 shared content diffs, 17 CRLF/LF-only, local `LICENSE`/`agents/openai.yaml`, upstream 4 `.pyc`, both absent `templates.obsidian/`; `body_sha256` local snapshot; `sync-skills.py --check` offline/local-only).
- **GLM-5.4 real-menu:** `evals/results-live-2026-12-23-realmodel-glm-5.4.md` (sha256 `13d6405a...`; raw gzip `9ec91342...`; report `evidence/live/real-menu-glm-5.4-2026-12-23.md`): 32/32 cases, **95/96 trials**, 0 errors/parse/timeouts, 36 manual-only skipped; one false-positive negative `memory-bank-management-neg-en-train` trial 3 (skill avg 0.92, other 7 1.00); still synthetic 8-skill menu/single prompt.
- **implement-spec:** `evidence/implement-spec-2026-12-23.md` PASS on temp Ledgerly clone, not production Ledgerly (T1→T2 fresh `omp` sessions, 44 tests, 46-46 contract, `check.py` OK; tracker/PR/code-review skipped); preserved artifacts `evidence/implement-spec/` 38 files/678,598 B incl `MANIFEST.md` sha256 `9c2bee77...`.
- **Skill-following A/B #1:** `evidence/live/skill-following-ab-2026-12-23.md` (sha256 `962bc29c...`; 89 files/1,449,381 B): overall null 0/3 vs 0/3 (0.0 lift; rubric not changed; single model/n=3/structural regex; kit `skill://grilling` 3/3 vs bundled control `skill://grill-me` 3/3; no capability claim).
- **Skill-following A/B #2:** `evidence/live/skill-following-ab-2-2026-12-23.md` (sha256 `91bc0fc0...`; 89 files/1,122,448 B): pre-registered primary 0/3 vs 3/3 (+100 pp), full 0/3 vs 2/3 (+66.7 pp); **caveat** bold-numbered control questions not matched by pre-registered regex give post-hoc sensitivity ~2/3 control (~+33 pp), not primary grade; single model/task/n=3; no general/task-outcome lift claim.

## Known gaps

- **Current verdict 83.0/B at AB `ca02cf9`** in `RATING.md`; historical 87.5/B at Z, 86.0/B at W and earlier ratings in `docs/rating-history.md`; no Grade A claim.
- **Eval realism bounded:** real-menu 8 model-invocable skills/32 cases; DeepSeek 96/96, GLM 95/96 one false-positive, Copilot provider-limited 69/96 (27 token-cap failures); 9 manual-only excluded; still synthetic menu/single prompt; A/B 0.0 pp lift/0 skill reads; skill-following #1 null, #2 caveat ~33 pp; no general/task-outcome claim.
- **Workflow exercise:** implement-spec temp-clone PASS (44 tests, 46-46 contract; not production Ledgerly; tracker/PR/code-review skipped).
- **Context economy residual:** trim targets met for README/HANDOVER/RATING/RATING-EVIDENCE/activeContext; plan/verification/SESSION/page remain dense; `verify.py` monolith remains; metrics in `evidence/docs-trim-2026-12-23.md`.
- **Verification/limits:** heuristic stale-claim checks; parked macOS/remote CI/live Codex/AntiGravity/manual UI; provenance 17/17 commits/trees, 16/17 upstream-identical bodies, hook intentional local fork; old `results-live-2026-12-23.md` historical aggregate-only annotated by `evals/results-live-2026-12-23.NOTE.md`.
- **Review chain:** `evidence/kit-review-fresh.md`; archive metadata only in sidecar; next external rating after final frozen commit.

## Revision note

The 2026-11-30 baseline scored the repo before later fixes (`docs/evidence-history.md`); the rubric in `docs/rating-history.md` is a method score; current measurement is external **83.0/B** in `RATING.md` (historical 87.5/B at Z and 86.0/B at W).
