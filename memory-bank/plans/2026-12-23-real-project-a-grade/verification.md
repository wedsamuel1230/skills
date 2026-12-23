# Verification (traceability)

**Feature:** 2026-12-23-real-project-a-grade
**Date:** 2026-12-23
**Project:** Ledgerly `D:/Github/skills-e2e-project-2026-12-23` (baseline `4174309`, 39 tests; final `49c3cc0e887b6f1645d3e624f6ae221c31c6cede`, 60 tests)
**Kit reviewed commits:** review chain and append history are recorded in `evidence/kit-review-fresh.md` (F-01..F-07 fixed at `f57e8d5`/`f686e4b`, N-01..N-03 fixed at `6a8064a`/`cd008aa`; L `dabdd975` append blocked R5-01/R5-04; M `45fe1bc51ee4d6998d0243859bbc9c95a97c89a8` fixed R5-01/R5-04 and is the frozen snapshot for the current external 87.0/B verdict). Final release archive is built from this final post-round-6 frozen commit tree with external sidecar `D:/Github/skills-2026-12-23.zip.sha256`; next step new external fresh-context rating.
**Status:** current recorded external fresh-context verdict **87.0/100 (B)** at M `45fe1bc` (`evidence/rater/raw-report-2026-12-23-final-verdict.md`, sha256 `59ef7cc8...`, prompt/metadata `prompt-2026-12-23-final-verdict.md`/`metadata-2026-12-23-final-verdict.md`; criteria W13.5/I14/V17.5/S13.5/C8/Cont8.5/Docs8.5/Eval3.5). Prior 85.5/B at K `ecff964`, 88.0/B at `eb5e88c`, 86.5/B at `4253dd7`, 84.0/B at `f95dfe4`, plain-agent 85/B at `25a8f63` are historical. No Grade A claim. Final release archive is built from this final post-round-6 frozen commit tree with external sidecar `D:/Github/skills-2026-12-23.zip.sha256`; M archive is historical/superseded.

## Traceability

| Req ID | Requirement | Ticket | Check / test | Evidence | Status |
|---|---|---|---|---|---|
| R1 | Ledgerly baseline confirmed before adoption | T01 | `git log -1`; `check.py`; test counts | `evidence/e2e/ledgerly-plans/evidence/adoption-2026-12-23.md`; final `check.py` 60 tests OK | verified |
| R2 | Ledgerly CSV feature built and verified | T02/T03 | Ledgerly `check.py` 60 tests; 10/10 gates; static 48/48; outcome 7/0/0; bank 31/0 | `evidence/e2e/ledgerly-summary.md`; Ledgerly at `49c3cc0` clean; pack parity 24/24 + 3/3 + generated skill byte-identical | verified |
| R3 | Kit installed on Ledgerly and exercised | T01 | payload install; `/setup` docs/agents; `/recover` | `evidence/e2e/ledgerly-plans/evidence/{adoption,recover}-2026-12-23.md` | verified |
| R4 | Installer copy-only, cross-platform, flags, payload layout | T04 | `verify.py` installer/payload temp smokes; all targets 17 skills/10 commands; payload 17+10+10; static 48/48; outcome 7/0/0; bank 8/0; no-clobber/force/dry-run; spaced paths | `evidence/kit-fixes-2026-12-23.md`; `verify.py` checks | verified |
| R5 | Ledgerly scoped work only in kit repo | T01/T04 | git status/evidence review; Ledgerly clean read-only | `evidence/e2e/ledgerly-summary.md`; no Ledgerly edits by kit fixes | verified |
| R6 | Kit runtime portability proofs | T05 | Bash `bash -n` 5/5; real GNU Bash 3.2.57; Docker Linux Debian 13/bash 5.2.37/Python 3.11.14 | `evidence/{bash32,docker}-2026-12-23.md`; macOS/remote CI parked | verified (recorded proofs); macOS/remote CI parked |
| R7 | Trigger/outcome evals cover all skills | T06/T07 | static 66/66; outcome 7/0/0; coverage/split/parity fixtures | `evals/README.md`; `evals/cases.json`; `evals/outcome_cases.json`; `verify.py` | verified |
| R8 | Live trigger evidence honest and preserved | T06 | original synthetic 68×3 204/204 historical aggregate-only; raw rerun 203/204 with 204 JSONL; real-menu 8 model-invocable 32/32 cases/96 trials, 36 manual-only skipped, raw 96 records 0 errors/secrets; second-model subset 11/12 cases ≥0.5, 18/24 correct, 2 wrong, 4 unparseable, one 0/2 | `evals/results-live-2026-12-23*.md`; `evidence/live/*`; raw gz; table-vs-raw parity 0 mismatches | verified |
| R9 | Harness-level skill loading observed | T06 | `omp` session `skill://grilling` loaded/followed; counts 286/294 parsed `<skills>`, 362/370 listing-section `- ` lines excluding 3 preamble bullets (total 365/373) | `evidence/live/harness-2026-12-23.md`; `evidence/live/artifacts/harness/render-{control,kit}.txt.gz`; artifact MANIFEST | verified |
| R10 | Task-level A/B null result preserved | T06 | 12 runs, 6/6 vs 6/6, 0.0 pp lift ceiling, no skill reads in kit runs; 194 artifacts manifest sha256 `bdb2714ff05217f6b7c085598d661bbe91acec910b9d4850e0d7d225f3da35a9` | `evidence/live/ab-2026-12-23.md`; `evidence/live/artifacts/MANIFEST.md` | verified |
| R11 | Real-project manual/UI checks honest | T03/T05/T08 | scripted Chrome evidence; manual checks parked as `Manual: not performed` | `e2e/ledgerly-summary.md`; Ledgerly evidence | validated by scripted checks; manual parked |
| R12 | Stale docs/missing refs/outcome IDs/commands/closure caught | T07 | `verify.py` docs/links/evals/mechanisms/closure checks + mutation probes | `evidence/kit-fixes-2026-12-23.md`; `verify.py` checks | verified |
| R13 | Fresh-context review loop honest | T08 | review chain/appends recorded in `evidence/kit-review-fresh.md` (`cd008aa` historical; L `dabdd97` blocked R5-01/R5-04; M fixed R5-01/R5-04) | `evidence/kit-review-fresh.md`; `evidence/rater/raw-report-2026-12-23-final-verdict.md` | verified through M; new external rating next |
| R14 | Documentation/source claims current and honest | T07/T08 | current rating 87.0/B at M; historical prior ratings; F-07/F-08 clarified; date lines; no old numbers current | `README.md`, `HANDOVER.md`, `MANIFEST.md`, `NOTICE.md`, `RATING.md`, `RATING-EVIDENCE.md`, page | verified |
| R15 | Release archive/sidecar architecture truthful | T08 | M archive verified `ee79d925...`/3,343,790 bytes/475 entries/19 SKILL.md/hash parity; M archive historical/superseded; final release archive built from this final post-round-6 frozen commit tree + external sidecar | `evidence/zip-2026-12-23.md`; external sidecar | verified for M; final archive/sidecar from this frozen tree |
| R16 | External fresh-context ratings | T08 | 84.0/B → 86.5/B → 88.0/B → 85.5/B (K) → 87.0/B (M); raw reports/prompt/metadata preserved | `evidence/rater/*` | verified current 87.0/B at M |
| R17 | Remote CI matrix conditional | T08 | workflow statically checked; no push/run confirmation | `.github/workflows/verify.yml`; `plan.md` | parked (excluded from verified scope; no claim) |

## Round-6 post-verdict evidence check records

- **87.0/B external verdict at M `45fe1bc`:** raw report `evidence/rater/raw-report-2026-12-23-final-verdict.md` sha256 `59ef7cc8...`; prompt/metadata `prompt-2026-12-23-final-verdict.md`/`metadata-2026-12-23-final-verdict.md`; criteria W13.5/I14/V17.5/S13.5/C8/Cont8.5/Docs8.5/Eval3.5; prior 85.5/B at K `ecff964`, 88.0/B at `eb5e88c`, 86.5/B at `4253dd7`, 84.0/B at `f95dfe4`, 85/B at `25a8f63` historical; no Grade A claim.
- **F-07/F-08 wording:** harness counts 286/294 parsed `<skills>` entries; 362/370 rendered `- ` bullet lines in skill-listing section excluding 3 preamble rule bullets (total 365/373), verified from render gz artifacts; snapshot date 2026-12-22 vs release/validation 2026-12-23 clarified.
- **Provenance partial independent:** `evidence/provenance-2026-12-23.md` — `mattpocock/skills` pinned `6634aff3...` verified online (HTTP 200; 16/16 folder trees + 16/16 SKILL.md bodies match lock; local 17/17 bodies match); `wedsamuel1230/hook` `7c437cee...` private/404/auth-blocked (1/17 credentialed); no full claim.
- **Second-model real-menu:** `evals/results-live-2026-12-23-realmodel-copilot.md` sha256 `8fc4fd06...`; `evidence/live/real-menu-copilot-2026-12-23.md`; raw gzip sha256 `30ca64b5...`; `github-copilot/gpt-4o-mini` 32 cases ×3=96 trials, 27/32 cases ≥0.5, 69/96 trials passed, 27 provider HTTP 400 prompt-token-limit failures (12,288 cap), all 69 completed trials correct, 36 manual-only skipped; provider-limited lower bound; real-menu mechanics demonstrated on two models.
- **Review chain:** appends and findings are recorded in `evidence/kit-review-fresh.md` (L `dabdd97` blocked R5-01/R5-04; M fixed them and is the frozen snapshot for the 87.0/B verdict); final release archive is built from this final post-round-6 frozen commit tree with external sidecar; next step new external fresh-context rating; no Grade A claim.
## Acceptance checklist

- [x] Traceability rows have non-empty evidence and verified status.
- [x] `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` currently green (326 passed, 0 failed; docs 80/0; closure 14/0; bank 111/0; feature 11 PASS; static 66/66; outcome 7/0/0).
- [x] Feature gates F1-F11 pass; static/outcome/sync/bank/wrappers/py_compile recorded.
- [x] Parked items explicit and excluded from verified claims.
- [x] No fabricated output, no pushed remote, no Ledgerly edits.

## Open process items (not verified claims)

- Next step: new external fresh-context rating of this final post-round-6 frozen tree + archive/sidecar (no Grade A claim).
- Review chain: `evidence/kit-review-fresh.md`; M fixed L's R5-01/R5-04 and is the frozen snapshot for the 87.0/B verdict; final release archive is built from this final post-round-6 frozen commit tree with external sidecar; next step new external fresh-context rating.
- Remote CI/macOS/live Codex/AntiGravity/manual UI checks parked.
