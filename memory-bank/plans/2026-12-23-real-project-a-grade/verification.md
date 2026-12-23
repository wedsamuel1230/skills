# Verification (traceability)

**Feature:** 2026-12-23-real-project-a-grade
**Date:** 2026-12-23
**Project:** Ledgerly `D:/Github/skills-e2e-project-2026-12-23` (baseline `4174309`, 39 tests; final `49c3cc0e887b6f1645d3e624f6ae221c31c6cede`, 60 tests)
**Kit reviewed commits:** review chain/appends `evidence/kit-review-fresh.md`; current recorded **83.0/100 (B)** at AB `ca02cf9209097beda0d08ddb42d4dd7b6764f48a` (rater-11; raw `evidence/rater/raw-report-2026-12-23-final-verdict-6.md`, 24,419 B sha256 `209049c5...`; no P0). Criteria/gaps/historical ratings: `RATING.md`, `RATING-EVIDENCE.md`, `docs/rating-history.md`. AB is rated tree; next external rating follows final frozen commit; no Grade A claim.
**Status:** current recorded external fresh-context **83.0/100 (B)** at AB `ca02cf9209097beda0d08ddb42d4dd7b6764f48a`; `convergence.md` Status: converged; rater-11 F1–F4/F6/F7 fixes current, F5/F8–F10 limits tracked.

## Traceability

| Req ID | Requirement | Ticket | Check / test | Evidence | Status |
|---|---|---|---|---|---|
| R1 | Ledgerly baseline confirmed before adoption | T01 | `git log -1`; `check.py`; test counts | `evidence/e2e/ledgerly-plans/evidence/adoption-2026-12-23.md`; final `check.py` 60 tests OK | verified |
| R2 | Ledgerly CSV feature built and verified | T02/T03 | 60 tests; 10/10 gates; static 48/48; outcome 7/0/0; bank 31/0 | `evidence/e2e/ledgerly-summary.md`; Ledgerly `49c3cc0` clean; pack 28/28 normalized-content parity (24/28 raw-byte; 4 EOL-only) | verified |
| R3 | Kit installed on Ledgerly and exercised | T01 | payload install; `/setup` docs/agents; `/recover` | `evidence/e2e/ledgerly-plans/evidence/{adoption,recover}-2026-12-23.md` | verified |
| R4 | Installer copy-only, cross-platform, flags, payload, first-write guard | T04 | temp smokes all targets; 17 skills/10 commands; explicit `--dest`/`--commands`/`--payload` refuse filesystem roots and configured/actual OS homes before writing; legitimate home subdirs allowed | `evidence/kit-fixes-2026-12-23.md`; `install.py`/`verify.py` | verified |
| R5 | Ledgerly scoped work only in kit repo | T01/T04 | git status/evidence review; Ledgerly clean read-only | `evidence/e2e/ledgerly-summary.md`; no Ledgerly edits | verified |
| R6 | Kit runtime portability proofs | T05 | `bash -n` 5/5; real GNU Bash 3.2.57; Docker Debian 13/bash 5.2.37/Python 3.11.14 | `evidence/{bash32,docker}-2026-12-23.md`; macOS/remote CI parked | verified (recorded proofs); macOS/remote CI parked |
| R7 | Trigger/outcome evals cover all skills | T06/T07 | static 66/66; outcome 7/0/0; coverage/split/parity fixtures | `evals/README.md`; `evals/cases.json`; `evals/outcome_cases.json`; `verify.py` | verified |
| R8 | Live trigger evidence honest and preserved | T06 | rerun 203/204; real-menu DeepSeek 32/32 cases/96 trials; GLM-5.4 32/32 cases/**95/96 trials**, 0 errors, one false-positive negative; copilot provider-limited 27/32 cases/69/96 trials (27 token-limit failures); 36 manual-only skipped; raw gzip parity | `evals/results-live-2026-12-23*.md`; `evidence/live/*`; raw gz | verified |
| R9 | Harness-level skill loading observed | T06 | `omp` session `skill://grilling`; 286/294 parsed `<skills>`; 362/370 total rendered `- ` bullet lines in full render minus 3 preamble bullets (total 365/373) | `evidence/live/harness-2026-12-23.md`; artifacts MANIFEST | verified |
| R10 | Task-level A/B null result preserved | T06 | 12 runs, 6/6 vs 6/6, 0.0 pp lift, no skill reads; 194 artifacts manifest sha `8335ea2b...` | `evidence/live/ab-2026-12-23.md`; `evidence/live/artifacts/MANIFEST.md` | verified |
| R11 | UI checks and workflow exercise honest | T03/T05/T08 | scripted Chrome; manual checks parked `Manual: not performed`; `implement-spec` temp-clone PASS, **not production** (44 tests, 46-46 contract, `check.py` OK; tracker/PR/code-review skipped; 38 files/678,598 B) | `evidence/e2e/ledgerly-summary.md`; `evidence/implement-spec-2026-12-23.md`; `evidence/implement-spec/` | verified by scripted checks/exercise; manual parked |
| R12 | Stale docs/missing refs/outcome IDs/commands/closure caught | T07 | verify.py docs/links/evals/mechanisms/closure/stale-rating/provenance/archive/round-7/skill-following checks + probes; F4-02/F4-03 stale claims fixed + checks | `evidence/kit-fixes-2026-12-23.md`; `evidence/docs-trim-2026-12-23.md`; `verify.py` | verified |
| R13 | Fresh-context review and skill-following evidence honest | T08 | review chain `evidence/kit-review-fresh.md`; AB rated 83.0/B (rater-11); skill-following #1 `skill-following-ab-2026-12-23.md` null 0/3 vs 0/3 (0.0 lift; rubric not changed; single model/n=3/structural regex); #2 `skill-following-ab-2-2026-12-23.md` primary 0/3 vs 3/3, full 0/3 vs 2/3, caveat ~33 pp sensitivity; no general lift claim; convergence Status: converged | `evidence/kit-review-fresh.md`; `evidence/live/skill-following-ab-2026-12-23.md`; `evidence/live/skill-following-ab-2-2026-12-23.md`; `convergence.md` | verified through AB; next rating after final commit |
| R14 | Documentation/source claims current and honest | T07/T08 | current 83.0/B at AB; historical ratings in `docs/rating-history.md`; 17/17 commits/trees verified, 16/17 upstream-identical, hook intentional local fork; F1–F10 tracked; aggregate-only `results-live-2026-12-23.NOTE.md`; GLM/implement-spec/skill-following limits stated; current archive source AD (AB historical) | `README.md`, `HANDOVER.md`, `MANIFEST.md`, `NOTICE.md`, `RATING.md`, `RATING-EVIDENCE.md`, `docs/{rating-history,evidence-history}.md`, `evals/README.md`, page | verified in AB/current; no new rating claim |
| R15 | Release archive/sidecar architecture truthful | T08 | current archive/sidecar built from AD verified; exact metadata only in external sidecar `D:/Github/skills-2026-12-23.zip.sha256`; current docs generic; AB/Z/W archives historical/superseded | `evidence/zip-2026-12-23.md`; `docs/rating-history.md`; external sidecar | verified for AD archive; next rating after final frozen commit |
| R16 | External fresh-context ratings | T08 | current 83.0/B at AB; historical Z/W and earlier in `docs/rating-history.md`; raw reports/prompt/metadata preserved | `evidence/rater/*`; `RATING.md`; `RATING-EVIDENCE.md` | verified current 83.0/B at AB |
| R17 | Remote CI matrix conditional | T08 | workflow statically checked; no push/run confirmation | `.github/workflows/verify.yml`; `plan.md` | parked (excluded from verified scope; no claim) |
| R18 | implement-spec bounded temp-clone exercise | T08 | PASS: branch `exercise/implement-spec`, T1→T2 fresh `omp` sessions, 39 baseline → T1 41 tests/15-15 contract → T2/final 44 tests/46-46 contract + `check.py` OK; 37 + MANIFEST = 38 files/678,598 B | `evidence/implement-spec-2026-12-23.md`; `evidence/implement-spec/` | verified (temp clone only, not production; tracker/PR/code-review skipped) |
| R19 | Provenance/hook local fork documented | T08 | 17/17 commits/folder trees verified online; 16/17 upstream-identical bodies; 6 content diffs, 17 CRLF/LF-only, local LICENSE/openai.yaml, upstream 4 `.pyc`, both absent `templates.obsidian/`; `body_sha256` local; sync check offline/local-only | `evidence/{provenance,hook-upstream-diff}-2026-12-23.md` | verified (16/17 body identity; no full provider-independent claim) |

## Rater-11 and post-verdict evidence check records

- **Current verdict:** 83.0/B at AB `ca02cf9209097beda0d08ddb42d4dd7b6764f48a`; raw `evidence/rater/raw-report-2026-12-23-final-verdict-6.md` (24,419 B sha256 `209049c5...`); prompt/metadata `final-verdict-6`; no P0. Criteria/gaps/historical: `RATING.md`, `RATING-EVIDENCE.md`, `docs/rating-history.md`. Raw reports/review appends preserved unedited; no Grade A claim.
- **Rater-11 fixes current:** archive evidence current source AD (AB historical); `convergence.md` Status: converged required by closure/real-project; `techContext.md` and docs-trim refreshed; e2e historical note clarified; rating boundary AB explicit. F5/F8–F10 limits: eval realism ceiling, repo/rater-loop bloat, text-heavy gates, runtime/live evidence inspected not re-executed.
- **Historical fixes retained:** installer first-write guard (roots + configured/actual OS homes refused before writing; legitimate home subdirs allowed); stale pointer/e2e fixes; aggregate-only `evals/results-live-2026-12-23.md` annotated by `evals/results-live-2026-12-23.NOTE.md` (file untouched).
- **Archive:** exact current AD archive hash/size/entries/integrity/parity only in external sidecar `D:/Github/skills-2026-12-23.zip.sha256`; current docs generic; AB/Z/W historical archives in `docs/rating-history.md`.

## Acceptance checklist

- [x] Traceability rows have non-empty evidence and verified/parked status.
- [x] Latest gate results recorded in `evidence/docs-trim-2026-12-23.md` and latest SESSION `Verified`; no hard-coded current counts in current prose.
- [x] `features.json` F1–F11 map R1–R19 to command-backed gates (`verify_feature.py 2026-12-23-real-project-a-grade`); static/outcome/sync/bank/wrappers/py_compile recorded.
- [x] Parked items explicit and excluded from verified claims.
- [x] No fabricated output, no pushed remote, no Ledgerly edits; raw reports/appends/artifacts preserved.

## Open process items (not verified claims)

- Next step: new external fresh-context rating after final frozen commit + archive/sidecar; historical ratings in `docs/rating-history.md`; no Grade A claim.
- Review chain: `evidence/kit-review-fresh.md`; AB is frozen tree rated 83.0/B by rater-11; convergence `convergence.md` Status: converged.
- Remote CI/macOS/Codex/AntiGravity/manual UI parked; F5 eval realism ceiling, F8 bloat, F9 text-heavy gates, F10 runtime/live inspected-only limits remain open.
