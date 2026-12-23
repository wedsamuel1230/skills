# Rating evidence pack

Documentation date: 2026-12-22 (baseline 2026-11-30; updated 2026-12-23). Scores live in `RATING.md`; this file indexes current external-rating evidence and links history. Raw reports, JSONL/gzip, results and review appends remain unedited.

## 2026-12-23 external fresh-context verdict (current: 86.0/B at W `8b0644e`)

- **Result:** **86.0 / 100 — Grade B (not A)**, confidence high (~0.85), on frozen snapshot W `8b0644e4c36b2bbd1e4df3b60e2322a7278adbc4` (independent external fresh-context verdict, session `external-rater-9`; scores formed/written before opening prior rating files; no P0). W is the rated tree; next external rating follows the final frozen commit.
- **Raw report (unedited; preserved in tree/evidence):** `evidence/rater/raw-report-2026-12-23-final-verdict-4.md` (25,711 B; sha256 `d1f5da11efdcaa0b399a791ed811f98d191172bbf3e593161b4c360c1f971d2d`); prompt/metadata `evidence/rater/{prompt,metadata}-2026-12-23-final-verdict-4.md`; session `external-rater-9` (new-context `omp` worker, `omp/19.8.9`, `opencode-go/deepseek-v4.1-flash`, high effort, 2026-12-23; one turn, 145 records).
- **Criteria:** Workflow 14.0/15, Install 13.5/15, Verification 17.0/20, Skill/provenance 13.5/15, Context economy 8.0/10, Continuity 8.5/10, Docs 8.0/10, Eval realism 3.5/5 → 86.0/100 (B).
- **Findings:** F4-01 Low–Medium first-write installer guard (fixed post-W: explicit `--dest`/`--commands`/`--payload` resolving to filesystem roots or both configured and actual OS home directories (`HOME`/`USERPROFILE`/`Path.home`) refused before writing; legitimate subdirectories under home allowed); F4-02 Low stale `SESSION-INDEX.md:47` 87/R pointer (fixed to W 86.0/B/final-verdict-4); F4-03 Low stale `e2e/ledgerly-summary.md` old current 87/M and old 16/17 partial provenance wording (fixed to W 86.0/B and 17/17 commits/trees verified, 16/17 upstream-identical bodies, hook intentional local fork); F4-04 Medium `verify.py` ~200 KB/5k-line monolith; F4-05 Low–Medium docs/context regrowth (re-trimmed; residual duplication); F4-06 Low eval realism ceiling; F4-07 Low online/Docker/Bash evidence inspected but not re-executed; F4-08 Info rater hygiene.
- **Rater-9 ran on W:** `verify.py` **378/0**; docs 131/0; feature 11/11; static 66/66; outcome 7/0/0; sync OK; bank 149/0; `bash -n` 5/5; `py_compile` OK; temp installer/payload smokes; archive W parity verified via external sidecar `D:/Github/skills-2026-12-23.zip.sha256`; raw live/table re-parsing; Ledgerly 60 tests, 10 gates, 48/48, 7/0/0, bank 31/0, pack 28/28 normalized-content parity (24/28 raw-byte; 4 EOL-only).
- **Post-W fixes (in this tree after W, not in W; no new rating/self-score):** installer guard + stale-pointer/e2e/provenance fixes; context/docs trimmed with history in `docs/`; final post-W fixes are in the current frozen tree, and the next external rating follows the final frozen commit. Details/metrics: `evidence/docs-trim-2026-12-23.md`. No Grade A claim.
- **Parked / not claimed:** macOS runtime, remote CI/push, live Codex/AntiGravity, manual UI/spreadsheet checks, further paid evals and a new external fresh-context rating after the final frozen commit (approval + pinned model). Docker/Bash proofs and online provenance are recorded; no full provider-independent body claim (16/17 upstream-identical, hook intentional local fork).

## Post-rating evidence (no rating change; post-P/R/T)

- **Provenance (current):** `evidence/provenance-2026-12-23.md` + `evidence/hook-upstream-diff-2026-12-23.md`: **17/17 commits/folder trees verified online** (16 `mattpocock/skills` + private `wedsamuel1230/hook` via authenticated `gh`); **16/17 upstream-identical bodies**; `memory-bank-management` intentional local fork (6 shared content diffs, 17 CRLF/LF-only, local `LICENSE`/`agents/openai.yaml`, upstream 4 `.pyc`, both absent `templates.obsidian/`; `body_sha256` local snapshot; `sync-skills.py --check` offline/local-only).
- **GLM-5.4 real-menu:** `evals/results-live-2026-12-23-realmodel-glm-5.4.md` (sha256 `13d6405a...`; raw gzip `9ec91342...`; report `evidence/live/real-menu-glm-5.4-2026-12-23.md`): 32/32 cases, **95/96 trials**, 0 errors/parse/timeouts, 36 manual-only skipped; one false-positive negative `memory-bank-management-neg-en-train` trial 3 (skill avg 0.92, other 7 1.00); two strong models 32/32 cases; still synthetic 8-skill menu/single prompt.
- **implement-spec exercise:** `evidence/implement-spec-2026-12-23.md` PASS on temp Ledgerly clone, not production Ledgerly (T1→T2 fresh `omp` sessions, 44 tests, 46-46 contract, `check.py` OK; tracker/PR/code-review skipped); preserved artifacts `evidence/implement-spec/` 38 files/678,598 B incl `MANIFEST.md` sha256 `9c2bee77...`.
- **Skill-following A/B #1:** `evidence/live/skill-following-ab-2026-12-23.md` (sha256 `962bc29c...`; 89 files/1,449,381 B under `evidence/live/skill-following/`): overall null 0/3 vs 0/3 (0.0 lift; rubric not changed; pre-registered; single model/n=3/structural regex; kit `skill://grilling` 3/3 vs bundled control `skill://grill-me` 3/3; no capability claim).
- **Skill-following A/B #2:** `evidence/live/skill-following-ab-2-2026-12-23.md` (sha256 `91bc0fc0...`; 89 files/1,122,448 B under `evidence/live/skill-following-2/`): pre-registered primary 0/3 vs 3/3 (+100 pp), full 0/3 vs 2/3 (+66.7 pp); **caveat** bold-numbered control questions not matched by pre-registered regex give post-hoc sensitivity ~2/3 control (~+33 pp), not primary grade; single model/task/n=3; no general/task-outcome lift claim.

## Historical evidence and prior verdicts

Prior external verdicts (historical) — 88.5/B at T `00655c0`, 87.0/B at R `cd6f05b`, 85.0/B at P `aa19cf3`, 87.0/B at M `45fe1bc`, 85.5/B at K `ecff964`, 88.0/B, 86.5/B, 84.0/B, plain-agent 85/B — review/remediation chain, provenance, evals, runtime proofs and Ledgerly validation are in `docs/evidence-history.md`; rating table/archive history in `docs/rating-history.md`; raw reports/prompts/metadata under `evidence/rater/`.

## Sources

- Current verdict: `evidence/rater/raw-report-2026-12-23-final-verdict-4.md` + prompt/metadata `prompt-2026-12-23-final-verdict-4.md`/`metadata-2026-12-23-final-verdict-4.md`; prior reports historical.
- Evidence/history: `evidence/{provenance,hook-upstream-diff,bash32,docker,zip,kit-fixes,kit-review-fresh}-2026-12-23.md`; `evidence/live/{harness,ab,real-menu-2026-12-23,real-menu-glm-5.4-2026-12-23,skill-following-ab-2026-12-23.md,skill-following-ab-2-2026-12-23.md,artifacts/MANIFEST.md}`; `evidence/live/skill-following-2/`; `evidence/implement-spec/`; `evals/results-live-2026-12-23*.md`; `evidence/e2e/ledgerly-summary.md`; `evidence/docs-trim-2026-12-23.md`; `docs/{rating-history,evidence-history}.md`.

## Known gaps

- Current verdict **86.0/B** at W `8b0644e` in `RATING.md`; W is rated tree; historical ratings in `docs/rating-history.md`; no Grade A claim.
- **Eval realism bounded:** real-menu 8 model-invocable skills/32 cases; two strong models 32/32 cases (DeepSeek 96/96; GLM 95/96 one false-positive); 9 manual-only skills command-driven; copilot provider-limited (27/32, 69/96); still synthetic menu/single prompt; A/B 0.0 pp lift/0 skill reads; skill-following #1 null 0/3 vs 0/3, #2 primary 0/3 vs 3/3 with caveat/sensitivity ~33 pp, full 0/3 vs 2/3; no general/task-outcome claim.
- **Workflow exercise:** `implement-spec` temp-clone PASS (T1→T2 fresh sessions, 44 tests, 46-46 contract, `check.py` OK); not production Ledgerly; tracker/PR/code-review skipped; 37 artifacts + MANIFEST (678,598 B total) preserved.
- **Context economy residual:** targets restored (activeContext <=2 KB, README <=11 KB, HANDOVER <=8 KB, RATING/RATING-EVIDENCE <=8 KB); plan/verification/SESSION/page remain dense; no fresh-context re-measurement after trim.
- **Verification/limits:** monolith/heuristic stale-claim checks; parked macOS/remote CI/live Codex/AntiGravity/manual UI; provenance 17/17 commits/trees verified, 16/17 upstream-identical bodies, hook intentional local fork.
- **Review chain:** `evidence/kit-review-fresh.md`; archive metadata only in sidecar; next external rating after final frozen commit.

## Revision note

The 2026-11-30 baseline scored the repo before later fixes (`docs/evidence-history.md`); the rubric in `docs/rating-history.md` is a method score; current measurement is the external **86.0/B** in `RATING.md`.
