# Rating history

Historical rating records and superseded tables moved out of `RATING.md` (kept current and short). Raw reports, prompts, metadata and evidence artifacts remain in place unedited.

## 2026-12-23 external fresh-context ratings

| Report | Snapshot | Total / grade | Criteria (W / I / V / S / C / Cont / Docs / Eval) | Raw report / sha256 |
|---|---|---:|---|---|
| external-rater-11 (current recorded) | AB `ca02cf9209097beda0d08ddb42d4dd7b6764f48a` | **83.0 / B** | 12.5 / 14.5 / 17.5 / 13.5 / 7.0 / 8.5 / 7.0 / 2.5 | `evidence/rater/raw-report-2026-12-23-final-verdict-6.md` / `209049c5...` |
| external-rater-10 (historical) | Z `7e3bfa3824eed326d0a90701a65810a46822e161` | 87.5 / B | 13.5 / 14.0 / 17.5 / 13.5 / 8.0 / 9.0 / 8.0 / 4.0 | `evidence/rater/raw-report-2026-12-23-final-verdict-5.md` / `43875817...` |
| external-rater-9 (historical) | W `8b0644e4c36b2bbd1e4df3b60e2322a7278adbc4` | 86.0 / B | 14.0 / 13.5 / 17.0 / 13.5 / 8.0 / 8.5 / 8.0 / 3.5 | `evidence/rater/raw-report-2026-12-23-final-verdict-4.md` / `d1f5da11...` |
| external-rater-8 (historical) | T `00655c01ae657267f1864c98f11d1e4e5fcc29c0` | 88.5 / B | 14.0 / 14.0 / 17.5 / 13.5 / 8.5 / 9.0 / 8.5 / 3.5 | `evidence/rater/raw-report-2026-12-23-final-verdict-3.md` / `5ec4d6aa...` |
| external-rater-7 (historical) | R `cd6f05b2af4e756bba2c5ae382244d5e8f006d6f` | 87.0 / B | 13.5 / 14.0 / 17.5 / 13.5 / 8.5 / 8.5 / 8.0 / 3.5 | `evidence/rater/raw-report-2026-12-23-final-verdict-2.md` / `38046bd8...` |
| external-rater-6 (historical) | P `aa19cf306ef78a8217a2805fe2585d3d33208992` | 85.0 / B | 13.0 / 14.0 / 17.0 / 13.5 / 7.5 / 8.5 / 8.5 / 3.0 | `evidence/rater/raw-report-2026-12-23-verdict-final.md` / `86e55586...` |
| external-rater-5 (historical) | M `45fe1bc51ee4d6998d0243859bbc9c95a97c89a8` | 87.0 / B | 13.5 / 14.0 / 17.5 / 13.5 / 8.0 / 8.5 / 8.5 / 3.5 | `evidence/rater/raw-report-2026-12-23-final-verdict.md` / `59ef7cc8...` |
| external-rater-4 (historical) | K `ecff964681c5be5cd6f034bd7337085ad0d9b912` | 85.5 / B | 14.0 / 14.0 / 16.5 / 14.0 / 8.0 / 9.0 / 7.5 / 2.5 | `evidence/rater/raw-report-2026-12-23-verdict.md` / `dfe44702...` |
| external final (historical) | `eb5e88cd62ab65ee832e70de16daff6645282687` | 88.0 / B | 14.0 / 14.0 / 17.0 / 13.5 / 8.5 / 9.0 / 8.5 / 3.5 | `evidence/rater/raw-report-2026-12-23-final.md` / `9d79b7e4...` |
| external re-rating (historical) | `4253dd70d087441b4318253f845d10e26ec9e3c2` | 86.5 / B | 14.0 / 13.5 / 17.0 / 13.5 / 8.5 / 8.5 / 8.0 / 3.5 | `evidence/rater/raw-report-2026-12-23-rerating.md` / `ec9f0974...` |
| external first rating (historical) | `f95dfe460aecc50ee044761c4c6eebf243f2139c` | 84.0 / B | 14.0 / 13.0 / 17.0 / 13.5 / 8.5 / 8.5 / 7.5 / 3.0 | `evidence/rater/raw-report-2026-12-23.md` / `af6cedfb...` |

Prompt and metadata sit beside each raw report as `prompt-<date>-<label>.md` and `metadata-<date>-<label>.md`. Commit labels K/M/P/R/T/W/Z/AB are snapshot labels, not assessment-round labels. Rater-11's AB run scored **83.0/B** (confidence 0.80, no P0); historical Z 87.5/B (rater-10), W 86.0/B (rater-9) and earlier ratings are historical. Rater-11 findings F1–F10 are tracked in current docs; F1–F4/F6/F7 documentation/closure fixes are recorded in the current tree, F5/F8–F10 remain explicit limits; historical aggregate-only file is annotated by `evals/results-live-2026-12-23.NOTE.md` (file untouched); next external fresh-context rating follows the final frozen commit.

Additional cross-model external review (outside repo; not committed): GLM-5.4 fresh-context review at AA `22da8d23` scored **78/C**; raw report is preserved outside the repo at `D:/Github/skills-2026-12-23-glm-raw-report.md` (not committed; no Grade A claim).

## Prior plain-agent rating (historical)

- **85/100 (B, high B, borderline A)** on the 2026-12-22 tree at `25a8f632ac3a956fc700ca063d3651b5c371be40`; `memory-bank/plans/2026-12-22-mega-improvement/rating-2026-12-22.md`.

## 2026-11-30 baseline ratings (historical)

- Agent ratings A–G: A 68, B 70, C 73, D 71, E 72, F 75 (criteria table 75), G 76.
- Structured method rubric: single-session 4,4,4,4,3,3 = 74/B; multi-session 5,4,4,4,3,2 = 76/B. Scores the method, not the shipped kit.
- Earlier records: `memory-bank/plans/2026-11-30-skill-pipeline/research/`.

## Archive history (historical/superseded; current metadata in external sidecar)

Prior archives inspected by earlier raters (P/M/K/round-4 etc) are historical/superseded and not concrete current claims. The final archive for the rated tree is verified against the frozen commit tree with integrity and byte parity; exact current SHA-256, size, entries/files, `SKILL.md` count, integrity and parity live only in the external sidecar `D:/Github/skills-2026-12-23.zip.sha256`. No in-repo checksum file is relied on. Release architecture: `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/zip-2026-12-23.md`.

## Post-rating evidence notes (no new rating; historical post-P/R/T)

- **Provenance (current):** 17/17 commits/folder trees verified online (16 `mattpocock/skills` + private `wedsamuel1230/hook` via existing authenticated `gh`, no credentials recorded); 16/17 upstream-identical bodies; `memory-bank-management` is an intentional local fork (6 shared content diffs, 17 CRLF/LF-only, local preserved `LICENSE`/`agents/openai.yaml`, upstream 4 `.pyc`, both absent `templates.obsidian/`; `body_sha256` local snapshot; `sync-skills.py --check` offline/local-only; Option B in NOTICE/MANIFEST/README). Evidence: `evidence/{provenance,hook-upstream-diff}-2026-12-23.md`.
- **Implement-spec:** `evidence/implement-spec-2026-12-23.md` + `evidence/implement-spec/` — 38 files/678,598 B (37 artifacts + `MANIFEST.md` sha256 `9c2bee77...`); temp Ledgerly clone PASS (T1→T2 fresh sessions, 44 tests, 46-46 contract, `check.py` OK), not production Ledgerly; tracker/PR/code-review skipped.
- **Skill-following #1:** `evidence/live/skill-following-ab-2026-12-23.md` (sha `962bc29c...`; 89 files/1,449,381 B under `evidence/live/skill-following/`): overall null 0/3 vs 0/3 (0.0 lift; rubric not changed; pre-registered; single model/n=3/structural regex; kit `skill://grilling` vs bundled control `skill://grill-me`; no capability claim).
- **Skill-following follow-up 2:** `evidence/live/skill-following-ab-2-2026-12-23.md` (sha `91bc0fc0...`; 89 files/1,122,448 B under `evidence/live/skill-following-2/`): pre-registered primary 0/3 vs 3/3 (+100 pp), full 0/3 vs 2/3 (+66.7 pp); **caveat** bold-numbered control questions not matched by pre-registered regex give post-hoc sensitivity ~2/3 control (~+33 pp), not primary grade; single model/task/n=3; no general/task-outcome lift claim. Rating remained 88.5/B at T then; historical 87.5/B at Z, 86.0/B at W; current recorded rating is 83.0/B at AB.

## Remaining-gap history

Historical gaps/resolutions (uv/network validation, optional `writing-plans`, manifest hash/archive/project-table drift, harness/date wording, GLM real-menu, implement-spec artifacts, skill-following caveats, provenance/hook fork) are detailed in `docs/evidence-history.md`, `RATING.md` and `evidence/kit-fixes-2026-12-23.md`.
