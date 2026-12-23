# Rating evidence pack

Documentation date: 2026-12-22 (baseline 2026-11-30; updated 2026-12-23). Scores live in `RATING.md`; this file indexes current external-rating evidence and links history. Raw reports, JSONL/gzip, results and review appends remain unedited.

## 2026-12-23 external fresh-context verdict (current: 87.5/B at Z `7e3bfa3`)

- **Result:** **87.5 / 100 — Grade B (not A)**, confidence 0.82 (high-moderate), on frozen snapshot Z `7e3bfa3824eed326d0a90701a65810a46822e161` (independent external fresh-context verdict, session `external-rater-10`; independent table written before opening prior rating files; no P0). Z is the rated tree; next external rating follows the final frozen commit.
- **Raw report (unedited; preserved in tree/evidence):** `evidence/rater/raw-report-2026-12-23-final-verdict-5.md` (33,258 B; sha256 `43875817cccc2665d85c117ea50c9d603a1fbd23b67af62fb5e75f0900da81ba`); prompt/metadata `evidence/rater/{prompt,metadata}-2026-12-23-final-verdict-5.md`; session `external-rater-10` (new-context `omp` worker, one turn, 202 records, 2026-12-23 15:13–15:27).
- **Criteria:** Workflow 13.5/15, Install 14.0/15, Verification 17.5/20, Skill/provenance 13.5/15, Context economy 8.0/10, Continuity 9.0/10, Docs 8.0/10, Eval realism 4.0/5 → 87.5/100 (B).
- **Findings:** I-01 Low `verify.py` monolith/brittle process-coupled checks; I-02 Low residual doc/context duplication/density; I-03 Low eval realism ceiling (synthetic 8-skill menu, 9 manual-only excluded, A/B 0.0 pp, n=3 skill-following caveat, temp-only implement-spec); I-04 Low provenance 16/17 upstream-identical bodies + `memory-bank-management` intentional local fork; I-05 Low final tree snapshot distinction (rater-10 recorded Z; prior current was W 86.0/B, now historical); I-06 Low archive carries evaluation/session history (no caches/VCS/secrets); I-07 Low aggregate-only historical `evals/results-live-2026-12-23.md` lacked inline superseded note (separate `evals/results-live-2026-12-23.NOTE.md` added; historical file untouched); I-08 Info archive metadata external sidecar only; I-09 Info parked/unverified items.
- **Rater-10 ran on Z:** `verify.py` **396/0**; docs 138/0; feature 11/11 PASS; static 66/66; outcome 7/0/0; sync OK; bank 152/0; `bash -n` 6/6; `py_compile` OK; temp smokes; archive Z parity via external sidecar `D:/Github/skills-2026-12-23.zip.sha256`; raw live/table recomputation; Ledgerly 60 tests/10 gates/48/48/7/0/0/bank 31/0, pack 28/28 normalized-content parity (24/28 raw-byte; 4 EOL-only).
- **Post-W fixes (historical now; in Z; no separate rating):** installer guard, stale-pointer/e2e/provenance fixes, doc/context trim, aggregate-only note, and docs refresh to current 87.5/B at Z; metrics `evidence/docs-trim-2026-12-23.md`; no Grade A claim.
- **Parked / not claimed:** remote CI/push, macOS runtime, live Codex/AntiGravity, manual UI/spreadsheet checks, further paid evals and the next external rating after the final frozen commit (approval + pinned model); recorded Docker/Bash and online provenance inspected, not re-executed by rater-10; no Grade A claim.

## Historical verdicts (86.0/B at W and earlier)

- **86.0/B at W `8b0644e4c36b2bbd1e4df3b60e2322a7278adbc4`** — rater-9, 2026-12-23; raw `evidence/rater/raw-report-2026-12-23-final-verdict-4.md` (25,711 B; sha256 `d1f5da11efdcaa0b399a791ed811f98d191172bbf3e593161b4c360c1f971d2d`), prompt/metadata `final-verdict-4`; criteria W14.0/I13.5/V17.0/S13.5/C8.0/Cont8.5/Docs8.0/Eval3.5; high confidence ~0.85; no P0. Historical since rater-10; W remains a prior rated tree.
- **88.5/B at T `00655c0`** — raw `raw-report-2026-12-23-final-verdict-3.md` (20,059 B; sha `5ec4d6aa...`), prompt/metadata `final-verdict-3`; historical.
- **87.0/B at R `cd6f05b`** — raw `raw-report-2026-12-23-final-verdict-2.md` (sha `38046bd8...`); historical.
- **85.0/B at P `aa19cf3`** — raw `raw-report-2026-12-23-verdict-final.md` (sha `86e55586...`); historical.
- **87.0/B at M `45fe1bc`** — raw `raw-report-2026-12-23-final-verdict.md` (sha `59ef7cc8...`); **85.5/B at K `ecff964`**; **88.0/B at `eb5e88c`**; **86.5/B at `4253dd7`**; **84.0/B at `f95dfe4`**; plain-agent **85/B at `25a8f63`**; all historical (`docs/rating-history.md`, `docs/evidence-history.md`).

## Post-rating evidence (no rating change; checks/review history)

- **Provenance (current):** `evidence/provenance-2026-12-23.md` + `evidence/hook-upstream-diff-2026-12-23.md`: **17/17 commits/folder trees verified online** (16 `mattpocock/skills` + private `wedsamuel1230/hook` via authenticated `gh`); **16/17 upstream-identical bodies**; `memory-bank-management` intentional local fork (6 shared content diffs, 17 CRLF/LF-only, local `LICENSE`/`agents/openai.yaml`, upstream 4 `.pyc`, both absent `templates.obsidian/`; `body_sha256` local snapshot; `sync-skills.py --check` offline/local-only).
- **GLM-5.4 real-menu:** `evals/results-live-2026-12-23-realmodel-glm-5.4.md` (sha256 `13d6405a...`; raw gzip `9ec91342...`; report `evidence/live/real-menu-glm-5.4-2026-12-23.md`): 32/32 cases, **95/96 trials**, 0 errors/parse/timeouts, 36 manual-only skipped; one false-positive negative `memory-bank-management-neg-en-train` trial 3 (skill avg 0.92, other 7 1.00); still synthetic 8-skill menu/single prompt.
- **implement-spec exercise:** `evidence/implement-spec-2026-12-23.md` PASS on temp Ledgerly clone, not production Ledgerly (T1→T2 fresh `omp` sessions, 44 tests, 46-46 contract, `check.py` OK; tracker/PR/code-review skipped); preserved artifacts `evidence/implement-spec/` 38 files/678,598 B incl `MANIFEST.md` sha256 `9c2bee77...`.
- **Skill-following A/B #1:** `evidence/live/skill-following-ab-2026-12-23.md` (sha256 `962bc29c...`; 89 files/1,449,381 B under `evidence/live/skill-following/`): overall null 0/3 vs 0/3 (0.0 lift; rubric not changed; pre-registered; single model/n=3/structural regex; kit `skill://grilling` 3/3 vs bundled control `skill://grill-me` 3/3; no capability claim).
- **Skill-following A/B #2:** `evidence/live/skill-following-ab-2-2026-12-23.md` (sha256 `91bc0fc0...`; 89 files/1,122,448 B under `evidence/live/skill-following-2/`): pre-registered primary 0/3 vs 3/3 (+100 pp), full 0/3 vs 2/3 (+66.7 pp); **caveat** bold-numbered control questions not matched by pre-registered regex give post-hoc sensitivity ~2/3 control (~+33 pp), not primary grade; single model/task/n=3; no general/task-outcome lift claim.

## Known gaps

- **Current verdict 87.5/B at Z `7e3bfa3`** in `RATING.md`; historical 86.0/B at W and earlier ratings in `docs/rating-history.md`; no Grade A claim.
- **Eval realism bounded:** real-menu 8 model-invocable skills/32 cases; DeepSeek 96/96, GLM 95/96 one false-positive, Copilot provider-limited 69/96 (27 token-cap failures); 9 manual-only skills excluded; still synthetic menu/single prompt; A/B 0.0 pp lift/0 skill reads; skill-following #1 null, #2 caveat ~33 pp; no general/task-outcome claim.
- **Workflow exercise:** implement-spec temp-clone PASS (44 tests, 46-46 contract; not production Ledgerly; tracker/PR/code-review skipped).
- **Context economy residual:** trim targets met for README/HANDOVER/RATING/RATING-EVIDENCE/activeContext; plan/verification/SESSION/page remain dense; `verify.py` monolith remains.
- **Verification/limits:** heuristic stale-claim checks; parked macOS/remote CI/live Codex/AntiGravity/manual UI; provenance 17/17 commits/trees, 16/17 upstream-identical bodies, hook intentional local fork; old `results-live-2026-12-23.md` is historical aggregate-only and annotated by `evals/results-live-2026-12-23.NOTE.md`.
- **Review chain:** `evidence/kit-review-fresh.md`; archive metadata only in sidecar; next external rating after final frozen commit.

## Revision note

The 2026-11-30 baseline scored the repo before later fixes (`docs/evidence-history.md`); the rubric in `docs/rating-history.md` is a method score; current measurement is the external **87.5/B** in `RATING.md` (historical 86.0/B at W).
