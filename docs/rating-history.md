# Rating history

Historical rating records and superseded tables moved out of `RATING.md` (kept current and short). Raw reports, prompts, metadata and evidence artifacts remain in place unedited.

## 2026-12-23 external fresh-context ratings

| Report | Snapshot | Total / grade | Criteria (W / I / V / S / C / Cont / Docs / Eval) | Raw report / sha256 |
|---|---|---:|---|---|
| external-rater-8 (current recorded) | T `00655c01ae657267f1864c98f11d1e4e5fcc29c0` | **88.5 / B** | 14.0 / 14.0 / 17.5 / 13.5 / 8.5 / 9.0 / 8.5 / 3.5 | `evidence/rater/raw-report-2026-12-23-final-verdict-3.md` / `5ec4d6aa...` |
| external-rater-7 (historical) | R `cd6f05b2af4e756bba2c5ae382244d5e8f006d6f` | 87.0 / B | 13.5 / 14.0 / 17.5 / 13.5 / 8.5 / 8.5 / 8.0 / 3.5 | `evidence/rater/raw-report-2026-12-23-final-verdict-2.md` / `38046bd8...` |
| external-rater-6 (historical) | P `aa19cf306ef78a8217a2805fe2585d3d33208992` | 85.0 / B | 13.0 / 14.0 / 17.0 / 13.5 / 7.5 / 8.5 / 8.5 / 3.0 | `evidence/rater/raw-report-2026-12-23-verdict-final.md` / `86e55586...` |
| external-rater-5 (historical) | M `45fe1bc51ee4d6998d0243859bbc9c95a97c89a8` | 87.0 / B | 13.5 / 14.0 / 17.5 / 13.5 / 8.0 / 8.5 / 8.5 / 3.5 | `evidence/rater/raw-report-2026-12-23-final-verdict.md` / `59ef7cc8...` |
| external-rater-4 (historical) | K `ecff964681c5be5cd6f034bd7337085ad0d9b912` | 85.5 / B | 14.0 / 14.0 / 16.5 / 14.0 / 8.0 / 9.0 / 7.5 / 2.5 | `evidence/rater/raw-report-2026-12-23-verdict.md` / `dfe44702...` |
| external final (historical) | `eb5e88cd62ab65ee832e70de16daff6645282687` | 88.0 / B | 14.0 / 14.0 / 17.0 / 13.5 / 8.5 / 9.0 / 8.5 / 3.5 | `evidence/rater/raw-report-2026-12-23-final.md` / `9d79b7e4...` |
| external re-rating (historical) | `4253dd70d087441b4318253f845d10e26ec9e3c2` | 86.5 / B | 14.0 / 13.5 / 17.0 / 13.5 / 8.5 / 8.5 / 8.0 / 3.5 | `evidence/rater/raw-report-2026-12-23-rerating.md` / `ec9f0974...` |
| external first rating (historical) | `f95dfe460aecc50ee044761c4c6eebf243f2139c` | 84.0 / B | 14.0 / 13.0 / 17.0 / 13.5 / 8.5 / 8.5 / 7.5 / 3.0 | `evidence/rater/raw-report-2026-12-23.md` / `af6cedfb...` |

Prompt and metadata files sit beside each raw report as `prompt-<date>-<label>.md` and `metadata-<date>-<label>.md`. Snapshot labels K/M/P/R/T are commit labels, not assessment-round labels. Rater-8's T run scored current **88.5/B** (no P0, high confidence ~0.85); rater-8 findings R8-02/R8-03 are fixed post-T round-9 without changing the score (`evidence/kit-fixes-2026-12-23.md`); next external fresh-context rating follows this final frozen tree.

## Prior plain-agent rating (historical)

- **85/100 (B, high B, borderline A)** on the 2026-12-22 tree at `25a8f632ac3a956fc700ca063d3651b5c371be40`; recorded in `memory-bank/plans/2026-12-22-mega-improvement/rating-2026-12-22.md`.

## 2026-11-30 baseline ratings (historical)

- Agent ratings A-G: A 68, B 70, C 73, D 71, E 72, F 75 (criteria table 75), G 76.
- Structured method rubric: single-session 4,4,4,4,3,3 = 74/B; multi-session 5,4,4,4,3,2 = 76/B. This scores the method, not the delivered kit.
- Earlier records: `memory-bank/plans/2026-11-30-skill-pipeline/research/plain-agent-ratings-2026-11-30.md`, `grade-a-2026-11-30.md`, `open-source-comparison-2026-11-30.md`.

## Archive history (all entries historical/superseded; current metadata only in external sidecar)

| Archive inspected | Source snapshot | Bytes | Entries/files | SHA-256 | Status |
|---|---|---:|---:|---|---|
| `D:/Github/skills-2026-12-23.zip` | P `aa19cf306ef78a8217a2805fe2585d3d33208992` | 3,345,140 | 483 | `9b3a8bc410c3a73a05bcaa63cf68a517f3b38fbcf2dca84a995eabe368d77a0a` | Historical/superseded; inspected by external-rater-6 |
| `D:/Github/skills-2026-12-23.zip` | M `45fe1bc51ee4d6998d0243859bbc9c95a97c89a8` | 3,343,790 | 475 | `ee79d925cdda2cb5b492b071d42bce25a092ccd04ef3689120c6647a6c0dd327` | Historical/superseded |
| `D:/Github/skills-2026-12-23.zip` | K `ecff964681c5be5cd6f034bd7337085ad0d9b912` | 3,301,945 | 467 | `5d0355567dbeda38513d3c60b165ea5eb45909e694eae7178411bc4b81f527b9` | Historical/superseded |
| `D:/Github/skills-2026-12-23.zip` | `eb5e88c` (round 4) | 3,251,954 | 459 | `7b681d...` | Historical/superseded |

The external sidecar `D:/Github/skills-2026-12-23.zip.sha256` is authoritative for the final archive built from this final frozen commit tree (rater-8 verified the T archive/sidecar, integrity and 0-diff parity); current docs deliberately do not reproduce concrete current-archive hash/size/entry-count claims. No in-repo checksum file is relied on. Release architecture: `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/zip-2026-12-23.md`.

## Post-T artifact follow-up note (no rating change; current rating 88.5/B at T)

- **Provenance current:** 17/17 commits/folder trees verified online (16 `mattpocock/skills` + private `wedsamuel1230/hook` via authenticated `gh`); **16/17 upstream-identical bodies**; `memory-bank-management` intentional local fork (6 shared content diffs, 17 CRLF/LF-only, preserved `LICENSE`/`agents/openai.yaml`, upstream 4 `.pyc`, both absent `templates.obsidian/`; Option B in NOTICE/MANIFEST/README; `body_sha256` local snapshot; `sync-skills.py --check` offline/local-only). Evidence: `evidence/{provenance,hook-upstream-diff}-2026-12-23.md`.
- **Implement-spec artifacts:** `evidence/implement-spec/` 38 files/678,598 B (37 preserved artifacts + `MANIFEST.md` sha256 `9c2bee77...`); report `implement-spec-2026-12-23.md` sha256 `cc3e790d...`; temp Ledgerly clone exercise only, 44 tests/46-46 contract/`check.py` OK, not production.
- **Skill-following follow-up 2:** `evidence/live/skill-following-ab-2-2026-12-23.md` sha256 `91bc0fc0...`; 89 files/1,122,448 B under `evidence/live/skill-following-2/`: pre-registered primary (a+b+c+d) control 0/3 vs kit 3/3 (+100 pp), full (a–e) control 0/3 vs kit 2/3 (+66.7 pp); all 6 exit 0/no edits/one round; kit `skill://grilling` 3/3, control bundled `skill://grill-me` 3/3; caveat control-t1/t3 bold-numbered questions not matched by pre-registered regex; post-hoc descriptive sensitivity ~2/3 control primary (~+33 pp), not primary grade; single model/task/n=3; no general/task-outcome lift claim. Rating remains **88.5/B at T**; first A/B below remains historical/null under its own old rubric.

## Post-R round-8 artifact note (no rating change)

- `evidence/live/skill-following-ab-2026-12-23.md` (sha256 `962bc29c...`; 89 files/1.4 MB under `evidence/live/skill-following/`) records a bounded 2 arms×3 trials skill-following A/B on Ledgerly `4174309`: pre-registered rubric (not changed) overall **control 0/3 vs kit 0/3 (null, 0.0 lift)** because neither arm emitted literal `Round 1`; subchecks ≥4 numbered questions/recommendation blocks kit 3/3 vs control 0/3, waits/no Round2 0/3 both, no edits 3/3 both; kit read `skill://grilling` 3/3, control read omp-bundled `skill://grill-me` 3/3 (control not skill-free). Limits: single model, one task, n=3, structural regex rubric, control adjacent bundled skill; no general/capability lift claim. Rating remains **88.5/B at T**; this artifact is historical post-R evidence included in T (no rating change).

## Remaining-gap history

Historical gaps and resolved items (uv/network bank validation, optional `writing-plans`, manifest hash correction, verification wording, Ledgerly plan correction, real-menu evidence, harness/date wording, archive architecture, archive doc drift and project-table conflation) are summarized in `RATING.md` and detailed in `docs/evidence-history.md` and `evidence/kit-fixes-2026-12-23.md`.
