# Verification (traceability)

**Feature:** 2026-12-23-real-project-a-grade
**Date:** 2026-12-23
**Project:** Ledgerly `D:/Github/skills-e2e-project-2026-12-23` (baseline `4174309`, 39 tests; final `49c3cc0e887b6f1645d3e624f6ae221c31c6cede`, 60 tests)
**Kit reviewed commits:** review chain/appends in `evidence/kit-review-fresh.md` (F-01..F-07, N-01..N-03, R5/R6/R8/R9 fixes; W `8b0644e4c36b2bbd1e4df3b60e2322a7278adbc4` rated **86.0/B** by external-rater-9). Rater-9 final docs/context/rating fixes and installer guard are uncommitted in this working tree (`evidence/docs-trim-2026-12-23.md`); next external rating follows the final frozen commit; no Grade A claim.
**Status:** current recorded external fresh-context verdict **86.0/100 (B)** at W `8b0644e4c36b2bbd1e4df3b60e2322a7278adbc4` (`evidence/rater/raw-report-2026-12-23-final-verdict-4.md`, 25,711 B sha256 `d1f5da11...`, prompt/metadata `prompt-2026-12-23-final-verdict-4.md`/`metadata-2026-12-23-final-verdict-4.md`; W14.0/I13.5/V17.0/S13.5/C8.0/Cont8.5/Docs8.0/Eval3.5; high confidence ~0.85; no P0). Historical prior ratings (88.5/B at T, 87.0/B at R, 85.0/B at P, 87.0/B at M, 85.5/B at K, 88.0/B, 86.5/B, 84.0/B, plain-agent 85/B) are historical (`docs/rating-history.md`).

## Traceability

| Req ID | Requirement | Ticket | Check / test | Evidence | Status |
|---|---|---|---|---|---|
| R1 | Ledgerly baseline confirmed before adoption | T01 | `git log -1`; `check.py`; test counts | `evidence/e2e/ledgerly-plans/evidence/adoption-2026-12-23.md`; final `check.py` 60 tests OK | verified |
| R2 | Ledgerly CSV feature built and verified | T02/T03 | 60 tests; 10/10 gates; static 48/48; outcome 7/0/0; bank 31/0 | `evidence/e2e/ledgerly-summary.md`; Ledgerly `49c3cc0` clean; pack 28/28 normalized-content parity (24/28 raw-byte; 4 EOL-only) | verified |
| R3 | Kit installed on Ledgerly and exercised | T01 | payload install; `/setup` docs/agents; `/recover` | `evidence/e2e/ledgerly-plans/evidence/{adoption,recover}-2026-12-23.md` | verified |
| R4 | Installer copy-only, cross-platform, flags, payload, first-write guard | T04 | temp smokes all targets; 17 skills/10 commands; payload static 48/48, outcome 7/0/0, bank 8/0; no-clobber/force/dry-run/spaces; explicit `--dest`/`--commands`/`--payload` refuse filesystem roots and home directory itself before write (normal subdirs/home unchanged) | `evidence/kit-fixes-2026-12-23.md`; `install.py`/`verify.py` checks | verified |
| R5 | Ledgerly scoped work only in kit repo | T01/T04 | git status/evidence review; Ledgerly clean read-only | `evidence/e2e/ledgerly-summary.md`; no Ledgerly edits | verified |
| R6 | Kit runtime portability proofs | T05 | `bash -n` 5/5; real GNU Bash 3.2.57; Docker Linux Debian 13/bash 5.2.37/Python 3.11.14 | `evidence/{bash32,docker}-2026-12-23.md`; macOS/remote CI parked | verified (recorded proofs); macOS/remote CI parked |
| R7 | Trigger/outcome evals cover all skills | T06/T07 | static 66/66; outcome 7/0/0; coverage/split/parity fixtures | `evals/README.md`; `evals/cases.json`; `evals/outcome_cases.json`; `verify.py` | verified |
| R8 | Live trigger evidence honest and preserved | T06 | synthetic rerun 203/204; real-menu DeepSeek 32/32 cases/96 trials; GLM-5.4 32/32 cases/**95/96 trials**, 0 errors, one false-positive negative; copilot provider-limited 27/32 cases/69/96 trials (27 token-limit failures); 36 manual-only skipped; raw gzip parity | `evals/results-live-2026-12-23*.md`; `evidence/live/*`; raw gz; table-vs-raw parity 0 mismatches | verified |
| R9 | Harness-level skill loading observed | T06 | `omp` session `skill://grilling`; 286/294 parsed `<skills>`; 362/370 total rendered `- ` bullet lines in full render minus 3 preamble bullets (total 365/373) | `evidence/live/harness-2026-12-23.md`; `evidence/live/artifacts/harness/render-{control,kit}.txt.gz`; artifact MANIFEST | verified |
| R10 | Task-level A/B null result preserved | T06 | 12 runs, 6/6 vs 6/6, 0.0 pp lift, no skill reads in kit runs; 194 artifacts manifest sha `8335ea2b...` | `evidence/live/ab-2026-12-23.md`; `evidence/live/artifacts/MANIFEST.md` | verified |
| R11 | UI checks and workflow exercise honest | T03/T05/T08 | scripted Chrome evidence; manual checks parked `Manual: not performed`; `implement-spec` exercise PASS on temp Ledgerly clone (T1→T2 fresh sessions, 44 tests, 46-46 contract, `check.py` OK; **not production**, tracker/PR/code-review skipped; 38 files/678,598 B artifacts) | `evidence/e2e/ledgerly-summary.md`; `evidence/implement-spec-2026-12-23.md`; `evidence/implement-spec/` | validated by scripted checks/exercise; manual parked |
| R12 | Stale docs/missing refs/outcome IDs/commands/closure caught | T07 | verify.py docs/links/evals/mechanisms/closure/stale-rating/provenance/archive/round-7/skill-following checks + probes; F4-02/F4-03 stale claims fixed + checks | `evidence/kit-fixes-2026-12-23.md`; `evidence/docs-trim-2026-12-23.md`; `verify.py` | verified |
| R13 | Fresh-context review and skill-following evidence honest | T08 | review chain in `evidence/kit-review-fresh.md`; W rated 86.0/B by rater-9; skill-following #1 null 0/3 vs 0/3 (0.0 lift; rubric not changed; single model/n=3/structural regex; kit `skill://grilling`, control bundled `skill://grill-me`); #2 primary 0/3 vs 3/3, full 0/3 vs 2/3, caveat ~33 pp sensitivity; no general lift claim | `evidence/kit-review-fresh.md`; `evidence/live/skill-following-ab-2026-12-23.md`; `evidence/live/skill-following-ab-2-2026-12-23.md` | verified through W; next rating after final commit |
| R14 | Documentation/source claims current and honest | T07/T08 | current 86.0/B at W; historical prior ratings; 17/17 commits/trees verified, 16/17 upstream-identical bodies, hook intentional local fork; F4-02/F4-03 fixed; GLM/implement-spec/skill-following limits stated; no concrete archive numbers current | `README.md`, `HANDOVER.md`, `MANIFEST.md`, `NOTICE.md`, `RATING.md`, `RATING-EVIDENCE.md`, `docs/{rating-history,evidence-history}.md`, `evals/README.md`, page | verified (uncommitted tree); no new rating claim |
| R15 | Release archive/sidecar architecture truthful | T08 | W archive/sidecar verified by rater-9 (parity 721/721); exact metadata only in external sidecar `D:/Github/skills-2026-12-23.zip.sha256`; old archives historical/superseded | `evidence/zip-2026-12-23.md`; `docs/rating-history.md`; external sidecar | verified for W; next rebuild after final frozen commit |
| R16 | External fresh-context ratings | T08 | 84.0/B → 86.5/B → 88.0/B → 85.5/B (K) → 87.0/B (M) → 85.0/B (P) → 87.0/B (R) → 88.5/B (T) → **86.0/B (W `8b0644e`)**; raw reports/prompt/metadata preserved | `evidence/rater/*`; `RATING.md`; `docs/rating-history.md` | verified current 86.0/B at W |
| R17 | Remote CI matrix conditional | T08 | workflow statically checked; no push/run confirmation | `.github/workflows/verify.yml`; `plan.md` | parked (excluded from verified scope; no claim) |
| R18 | implement-spec bounded temp-clone exercise | T08 | PASS: branch `exercise/implement-spec`, T1→T2 fresh `omp` sessions, 39 baseline → T1 41 tests/15-15 contract → T2/final 44 tests/46-46 contract + `check.py` OK; artifacts 37 + MANIFEST = 38 files/678,598 B | `evidence/implement-spec-2026-12-23.md`; `evidence/implement-spec/` | verified (temp clone only, not production; tracker/PR/code-review skipped) |
| R19 | Provenance/hook local fork documented | T08 | 17/17 commits/folder trees verified online; 16/17 upstream-identical bodies; 6 content diffs, 17 CRLF/LF-only, local preserved LICENSE/openai.yaml, upstream 4 `.pyc`, both absent `templates.obsidian/`; `body_sha256` local; sync check offline/local-only | `evidence/{provenance,hook-upstream-diff}-2026-12-23.md` | verified (16/17 body identity documented; no full provider-independent body claim) |

## Rater-9 and post-verdict evidence check records

- **86.0/B external verdict at W `8b0644e`:** raw report `evidence/rater/raw-report-2026-12-23-final-verdict-4.md` 25,711 B sha256 `d1f5da11...` (preserved unedited/untracked); prompt/metadata `prompt-2026-12-23-final-verdict-4.md`/`metadata-2026-12-23-final-verdict-4.md`; criteria W14.0/I13.5/V17.0/S13.5/C8.0/Cont8.5/Docs8.0/Eval3.5; high confidence ~0.85; no P0. Rater-9 reproduced on W: verify 378/0, docs 131/0, feature 11/11, static 66/66, outcome 7/0/0, sync OK, bank 149/0, bash -n 5/5, py_compile OK, installer/payload smokes, archive W 721/721 parity, raw/table and Ledgerly checks.
- **F4-01 installer first-write guard:** post-W fix in `install.py` + `verify.py`: explicit `--dest`/`--commands`/`--payload` resolving to a filesystem root or home directory itself refused before writing; normal subdirs/home targets unchanged; README/HANDOVER/installer docs updated.
- **F4-02/F4-03 stale current docs:** `SESSION-INDEX` pointer updated to W 86.0/B/final-verdict-4; `e2e/ledgerly-summary.md` current claim updated to W 86.0/B, provenance 17/17 commits/trees verified, 16/17 upstream-identical bodies, hook intentional local fork; checks/probes cover stale pointers/provenance.
- **F4-04/F4-05/F4-06/F4-07 open/limits:** ~200 KB sensor monolith, residual context/duplication/page density, eval realism ceiling (synthetic single-prompt menu/A-B 0.0 lift; skill-following caveats), online/Docker/Bash evidence inspected not re-executed by rater remain tracked gaps; docs re-trimmed to targets (`evidence/docs-trim-2026-12-23.md`).
- **Archive:** exact W archive hash/size/entries/integrity/parity only in external sidecar `D:/Github/skills-2026-12-23.zip.sha256`; current docs generic; historical archives in `docs/rating-history.md`.
- **Review chain:** appends/findings in `evidence/kit-review-fresh.md`; W rated 86.0/B by rater-9; next external fresh-context rating after final frozen commit; no Grade A claim.

## Acceptance checklist

- [x] Traceability rows have non-empty evidence and verified/parked status.
- [x] Latest gate results recorded in `evidence/docs-trim-2026-12-23.md` and latest SESSION `Verified`; no hard-coded current counts in current prose.
- [x] Feature gates F1–F11 pass; static/outcome/sync/bank/wrappers/py_compile recorded.
- [x] Parked items explicit and excluded from verified claims.
- [x] No fabricated output, no pushed remote, no Ledgerly edits; raw reports/appends/artifacts preserved.

## Open process items (not verified claims)

- Next step: new external fresh-context rating after final frozen commit + archive/sidecar (no Grade A claim).
- Review chain: `evidence/kit-review-fresh.md`; W is frozen tree rated 86.0/B by rater-9; final fixes uncommitted (`evidence/docs-trim-2026-12-23.md`).
- Remote CI/macOS/Codex/AntiGravity/manual UI parked; F4-04 sensor monolith, F4-05 residual context density, F4-06 eval realism remain open.
