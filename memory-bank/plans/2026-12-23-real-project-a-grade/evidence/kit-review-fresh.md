# Fresh-context kit review — 2026-12-23 validation

- **Exact SHA reviewed:** `e23a5f1a633fc2e6ae31fc731932cd0fd3765143` (current `HEAD`; matches the assigned SHA; `git status --porcelain` empty before this file was written)
- **Review date:** 2026-12-23
- **Reviewer:** fresh-context Verify reviewer; did not write the kit changes or the Ledgerly project
- **Scope:** read-only review; temp directories only; no real-home writes, no network/push, no paid model calls, no Ledgerly or kit file edited except this review file (uncommitted)
- **Prior commit compared:** `1b9afa186e7f7ee910e0f83092091c328252da6a`

## Commands run and observed outputs

All commands were run from `D:/Github/skills` unless stated; Python commands used `PYTHONDONTWRITEBYTECODE=1` where applicable.

| Command / check | Observed result | Exit |
|---|---|---:|
| `git rev-parse HEAD` | `e23a5f1a633fc2e6ae31fc731932cd0fd3765143` | 0 |
| `git status --porcelain` (before review file) | empty | 0 |
| `git diff --stat 1b9afa1..HEAD` | 50 files, +5098 / -49; no root skill folder bodies changed | 0 |
| `python scripts/verify.py` | **287 passed, 0 failed** (categories: installer 51, verification 38, ci 14, supply-chain 18, bundle 21, context 14, mechanisms 41, docs 63, closure 14; plus static/outcome evals and F1-F11 feature gates) | 0 |
| `python scripts/verify_feature.py 2026-12-22-mega-improvement` | `F1`-`F11` all **PASS** (`feature: 2026-12-22-mega-improvement`) | 0 |
| `python scripts/eval_skills.py --static` | **66/66 checks passed, 0 failed** | 0 |
| `python scripts/eval_skills.py --outcome` | **7 passed, 0 failed, 0 pending** | 0 |
| `python scripts/sync-skills.py --check` | `OK: 17 bundled skills, 2 sources, 17 description overrides, 0 pending pin(s); lockfile bodies and descriptions match` | 0 |
| `python scripts/validate_memory_bank.py .` | **79 passed, 0 failed** (matches SESSION final entry; kit-fixes' 48/0 predates the 31-file e2e pack) | 0 |
| `sha256sum evals/results-live-2026-12-23.md` and evidence copy | both `6db28b4a6bf4d31deaf4c98e9639dda155fec334280cb13c68a4a30be5e13bdb`; byte-identical; 100 lines / 8899 bytes | 0 |
| Independent parse of live results vs `evals/cases.json` | 68 result rows, 68 unique cases, 0 missing/extra/duplicate, every case metadata matches, each 3 trials = 204/204, all 68 rows `3/3`, no `?` choices, 17 per-skill rows all `1.00`; header date `2026-12-23`, model `opencode-go/deepseek-v4.1-flash`, trials 3 | 0 |
| Live re-run | **not run** (per instruction; paused/paid call not made) | n/a |
| Temp-home installer smoke (`omp`, `claude`, `codex`, `antigravity`, `project`, `all`; `--home` in spaced temp path) | omp 17 skills + 10 commands; claude 17 + 10; codex 27 dirs (17 skills + 10 wrappers); antigravity 27 dirs; project 27 dirs + raw commands; all omp 17 / claude 17 | 0 |
| Primary path: `cd <temp payload> && python install.py --target project --payload <temp payload> --home <temp>` | `.agents/skills` = **17** bundled skills, wrapper dirs among 10 command names = **0**; `.opencode/commands` = 10; `.agents/commands` = 10; payload static **48/48**; after `new_verification_skill.py ledgerly` (18 dirs) static still **48/48**; outcome **7/0/0**; payload bank **8/0** | 0 |
| Old-tree red reproduction: `git archive 1b9afa1` + current `scripts/verify.py` | `--check docs`: **59 passed, 4 failed** (stale rating/zip/activeContext/outcome IDs, exactly as claimed); `--check installer`: **44 passed, 7 failed** (3 original + 4 added `verify-*` checks; see F-05) | 1 |
| Verify-* exclusion red/green in temp payload | old `eval_skills.py` + `verify-ledgerly`: **47/50, 3 failed**; current: **48/48** | 1 / 0 |
| Mutation sensitivity in temp copies (current tree) | stale rating phrase → docs fail; broken `single-session.md` relative link → `broken=['single-session.md: definitely-missing.md']`; outcome ID mutation → docs fail; pending verification row + weak `**Verified:** verify` SESSION entry → closure **11 passed, 3 failed**; missing script ref + deleted generator → mechanisms **33 passed, 8 failed** | non-zero |
| Inventory parity mutation (temp copy) | Renamed `grilling` to `bogus-skill` in MANIFEST table; `--check bundle` still **21 passed, 0 failed** (see F-03) | 0 |
| Links scan of all kit Markdown (root, templates, docs, memory-bank) | 39 relative Markdown links checked, **0 broken** | 0 |
| Hygiene | `git ls-files` has no pycache/`.pyc`; no `__pycache__` on disk; `git status --porcelain --ignored` empty before this file | 0 |
| Ledgerly read-only (`D:/Github/skills-e2e-project-2026-12-23`) | HEAD `43c208c8f0e1a600855480df851127c756bf5d07` (matches claim), clean status, no pycache; `scripts/check.py` → **60 tests OK**, exit 0; feature gates → **10 PASS**; payload static **48/48**; outcome **7/0/0**; bank **31/0** | 0 |
| Ledgerly evidence pack comparison | 24/24 `ledgerly-plans` files and 3/3 `ledgerly-docs` files byte-identical to the live Ledgerly tree; `ledgerly-skill/SKILL.md` byte-identical to `.agents/skills/verify-ledgerly/SKILL.md`; pack covers the full 24-file plan directory | 0 |

## Two-axis review

### Axis 1 — Standards (`RULES.md`, `PIPELINE.md`, plan rules)

- **Copy-only install and no upstream edits:** diff contains no changes under the 17 root skill folders; installer changes only route commands/skills. Temp-home and payload runs wrote only temp paths.
- **Fail-closed gates and red-before-green:** Feature gates, verify categories, evals and bank validator all fail closed on mutations I tested; link resolver, stale-rating detector, outcome-ID parity, closure table/`Verified` parser, command/skill reference resolver, renderer execution and payload wrapper checks are real (not tautological). Installer/payload fix is real and covered by a regression check that fails on the old tree.
- **Fresh-context review:** Ledgerly has a credible separate fresh-context review (`review-fresh.md`: blocked at `960cb5a`, remediation `0595a50`, re-review at `17f6308` verdict `ready for kit closure`, N1 fixed at `49435a0`), and the final Ledgerly state reproduces (60 tests, 10 gates, 48/48, 7/7, 31/0). This kit review is itself fresh-context.
- **Parked items:** A/B, harness-level Ledgerly session, Codex temp-home live load, AntiGravity runtime, Bash 3.2/Docker/macOS, remote CI/push, human manual UI checks, and external rating/release-zip rebuild are explicitly parked with no false "run" claim.
- **Violations found:** root/current docs still claim the live trigger eval is parked/unrun and that a paid run still needs approval/pinned model, contradicting the recorded live run (F-01); T07 marks acceptance criteria complete for negative/mutation tests and fake runtime probes that were not delivered, and `verification.md` cites evidence that does not contain them (F-02). Both conflict with "never say done without naming the check and its result" and the plan's honesty requirements.

### Axis 2 — Spec / plan-evidence traceability

- **Plan T01-T05/T07:** acceptance criteria are largely met with strong behavioral evidence; the installer/payload defect and generated `verify-*` defect were fixed and independently reproduced red→green. Exceptions: T07's claimed negative-test suite and full inventory parity are overstated (F-02, F-03), and the docs-honesty fix was incomplete for live-eval status (F-01).
- **T06:** live trigger eval is recorded and internally consistent (68/68 cases, 204/204 trials, sha256 matches, no `?` choices, typical model choices rather than the fake-runner pattern). Codex limits (403/auth, OS-profile skill root), AntiGravity absence, and A/B parking are honestly recorded. Caveat: single model; no raw stdout transcript beyond the runner's results artifact and summary; not independently re-run here (paid).
- **T08:** external rating, rebuilt release zip, and remote CI are correctly left unchecked/parked; no Grade A or new score is claimed. `RATING.md` remains a historical 85/B at `25a8f63`, but was edited in this commit with a now-false live-eval reason (F-01).
- **Ledgerly E2E evidence pack:** not stale — exact copies of the final `43c208c` tree, including the final fresh-review append and generated skill; counts and gates reproduce.
- **`verification.md` R1-R17:** mostly matches evidence, except the unsupported fake-runtime-probe row (F-02) and the claim that the integration SHA is recorded in `SESSION.md` (F-06).

## Findings

| ID | Severity | File:line | Issue | Fix |
|---|---|---|---|---|
| F-01 | **High** | `README.md:210,213`; `HANDOVER.md:116,154`; `RATING.md:9,40,77,86,97`; `RATING-EVIDENCE.md:20,32,37`; `evals/README.md:9,80`; `memory-bank/projectbrief.md:33,38`; `memory-bank/master-plan.md:16`; `memory-bank/techContext.md:48`; `plan.md:131` | Docs at HEAD still say the live 3-trial trigger eval was **not performed / remains parked** and "a paid run still needs approval and a pinned model", contradicting `evals/results-live-2026-12-23.md` (added in the same commit), `evidence/live/`, `plan.md` §15, `tickets.md` T06, `risks.md` R16, `verification.md` R14, `activeContext.md`, `SESSION.md` and the log. `RATING.md:86` was edited in this commit to assert a current false reason; `evals/README.md` omits the 2026-12-23 results file from its Files list and states "No paid live model run was performed". `RATING.md:9` also says live model evals remain unmeasured. No fresh-score overclaim exists (85/B is explicitly historical at `25a8f63`), but these are direct false/stale claims about a P0 evidence item. | Update the docs to state the recorded 2026-12-23 single-model live trigger eval (68/68 cases, 204/204 trials, sha256, limits) and keep only the genuinely unrun items parked (task-level A/B, harness-level Ledgerly session, Codex/AntiGravity, remote CI/push, Bash 3.2/macOS). Add `results-live-2026-12-23.md` to `evals/README.md`; keep RATING's 85/B tied to `25a8f63` and note why no score changed. Remove `plan.md:131`/`:359` current-sounding parking statements or clearly mark them historical. |
| F-02 | **High** | `memory-bank/plans/2026-12-23-real-project-a-grade/tickets.md:149`; `verification.md:55`; `plan.md:174,316,335`; `evals/outcome_cases.json` | T07 is checked complete for "static eval missing coverage/over-budget/duplicate/split/parity; sync tamper; fake runtime probe (old Python, Store path, timeout); fake-`omp` live runner (3 trials, results, threshold, absent exit 3); missing outcome dependency exit 2". `evals/outcome_cases.json` is unchanged since `54d2de1` and still has only the 7 earlier cases (3 `verify_feature`, 4 generator); there are no automated tests/fixtures for static-eval mutations, sync tamper, fake runtime probes, fake-omp mechanics, or missing outcome dependency exit 2 in the repo. `verification.md:55` says "fake old Python/Store/timeout/uv fallback cases pass" citing `kit-fixes-2026-12-23.md` and `runtime-2026-12-23.md`, but neither file records such probes (runtime §6 records manual fake-omp pass/fail/absent probes only; those are real manual evidence). This is a checked acceptance criterion and a "verified" evidence row not supported by the cited artifacts. | Either implement the missing automated tests (outcome cases or `verify.py` fixtures) and record red/green, or correct `tickets.md:149` and `verification.md:55` to claim only the manual fake-omp probes and the mutation checks actually recorded, and explicitly mark the unimplemented checks as not run/parked. Do not cite evidence files for probes they do not contain. |
| F-03 | **Medium** | `scripts/verify.py:2061-2095`; `tickets.md:148` | The ticket claims "17-skill inventory parity across install/MANIFEST/overrides/sources.lock/sources/evals", but `manifest_skill_rows()` only counts `| \`...` rows; it never compares MANIFEST skill names to `SKILL_NAMES`. In a temp copy I renamed `grilling` to `bogus-skill` in MANIFEST and `verify.py --check bundle` still passed 21/0. `sources.lock.json` is also only checked for coverage of `sources.json`, not exact skill-set equality. | Extract MANIFEST table names (first backtick cell) and assert set equality with `SKILL_NAMES`; compare lock skill names and evals coverage to the same set; add a mutation test. |
| F-04 | **Medium** | `scripts/verify.py:2607-2634` | The new stale-claim check is too narrow to guard the honesty rule it advertises: it only flags `rating ... pending/not yet/no new score` in five files and HANDOVER zip-parked text. It passed at HEAD while F-01's live-eval contradictions were present, and it does not scan `evals/README.md`, `RATING-EVIDENCE.md` live claims, or memory-bank state docs. The activeContext check is keyword-presence only. | Generalize status-claim checks: when `evals/results-live-2026-12-23.md` exists, fail "live ... parked/unrun/not performed/needs approval" claims in README/HANDOVER/RATING/RATING-EVIDENCE/evals README/current-state bank docs; add a negative fixture to prove it fails on the current stale text. |
| F-05 | **Low** | `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/kit-fixes-2026-12-23.md:28,83` | The red-before evidence says old tree `1b9afa1` + new `verify.py` gives installer **44 passed, 3 failed**. With the final `verify.py`, the same old tree gives **44 passed, 7 failed** (the four `verify-*` generator checks also fail against the old `eval_skills.py`, as the follow-up section's 49/2 shows). The staging is understandable but the statement is not reproducible as written for the final script. | Label the 44/3 as an intermediate `verify.py` run and record the final old-tree reproduction (44/7), or re-run/record the combined red state clearly. |
| F-06 | **Low** | `memory-bank/plans/2026-12-23-real-project-a-grade/verification.md:6` | Says the integration commit SHA is "recorded in `SESSION.md` and final report", but `SESSION.md` does not contain `e23a5f1` (a commit cannot contain its own SHA); only `git log` holds it. | Phrase it as "recorded in the final review/report", or add the SHA in a follow-up closure commit. |
| F-07 | **Low** (pre-existing) | `scripts/eval_skills.py:824-837,888-897` | Live runner negative cases pass when `choice` is `None`/`?` (harness error/timeout) because `ok = choice != case["skill"]`; `errors` are collected but never affect pass/fail or the results file. The recorded run had no `?` choices and summary says no errors, so recorded results are unaffected, but mechanics can overstate negative-case pass rates on failures. | Treat missing/unparseable choice as failure for all cases (or require no errors for pass) and surface error counts in the results file. |

## Acceptance status

| Area | Status | Basis |
|---|---|---|
| Kit verification sensor / feature gates / evals / sync / bank validator | **PASS** | Commands above, exit 0; category counts match |
| Installer targets + primary `--target project --payload` path | **PASS** | Temp-home smoke; 17 skills, 10+10 commands, 0 wrapper pollution; payload static 48/48 before/after `verify-ledgerly` |
| Red/green reality of new behavioral checks | **PASS with notes** | Independently reproduced docs/link/closure/mechanisms/payload mutations; F-05 evidence staging imprecision |
| Live trigger eval recorded artifact | **PASS (inspected)** | sha256 matches both copies; 68 cases × 3 = 204/204; metadata/rates internally consistent; not re-run |
| Ledgerly final tree + evidence pack | **PASS** | HEAD `43c208c`, clean, 60 tests, 10 gates, 48/48, 7/7, 31/0; 24 plan + 3 docs + skill copies byte-identical |
| Docs/evidence honesty | **FAIL** | F-01 stale/false live-eval claims; F-02 unsupported T07/verification claims; F-03 incomplete inventory parity; F-04 narrow check |
| T08 external rating / rebuilt release zip / remote CI | **Deferred / parked** | Correctly unchecked; no claim made; existing 2026-12-22 zip unchanged |

## Parked items (as of HEAD)

- Remote CI matrix run and any remote push — parked pending Wed's confirmation; no push/run IDs claimed.
- Task-level outcome A/B on Ledgerly copies — parked; no lift claim.
- Harness-level fresh `omp` session on installed Ledgerly skills — parked/deferred; no claim from the trigger-eval synthetic menu.
- Codex temp-home live skill load (auth 403; Windows resolves OS-profile skill root) and AntiGravity CLI runtime (absent; installer layout only) — parked.
- Real Bash 3.2 / Docker Linux container / macOS runtime — parked; WSL Ubuntu 24.04 Bash 5.2, PowerShell 5.1/pwsh 7/Git Bash were actually run.
- Human manual Ledgerly UI visual/mobile and spreadsheet-open checks — explicitly `Manual: not performed (parked; no human operator)`; scripted Chrome evidence is separate.
- Rebuilt final release zip, external fresh-context rating, final RATING/CHANGELOG update — deferred to T08; existing `D:/Github/skills-2026-12-22.zip` untouched.
- **Not parked (stale):** the live 3-trial trigger eval is recorded as completed on 2026-12-23; docs listing it as parked are F-01.

## Verdict

**blocked** for external rating until F-01–F-04 are fixed (F-05–F-07 should also be corrected or explicitly acknowledged). No functional, installer, payload, gate, or Ledgerly regression defect was found: the kit gates pass, the installer/payload path is correct, the red/green checks are real, the recorded live trigger eval is internally consistent, and the Ledgerly evidence pack matches the final tree. The blockers are documentation/evidence-integrity defects: false "live eval parked/unrun" claims at HEAD and checked acceptance/verification claims for tests and probes not present or not supported by the cited evidence. Fix these in a follow-up commit, re-run `scripts/verify.py`, `scripts/validate_memory_bank.py .`, evals and feature gates, then re-freeze for the fresh external rating.

## Re-review after remediation

- **Re-reviewed exact HEAD:** `f686e4bfa3cc0d7d267498b47e35cfd672b2e37d` (`docs: record kit review remediation`), including fix commit `f57e8d5fee77099c9ccc52448760c86a2c819718` (`fix: address fresh kit review findings`) with this review file preserved unedited (`sha256 5bcdf26711c996e99fd599c25428211ba195e22f2151467019b15508add503cc` before append) and docs follow-up `f686e4b`.
- **Date:** 2026-12-23. **Reviewer:** same fresh-context reviewer; read-only except this appended section; no commit/push, no paid calls, no Ledgerly edits.
- **Working tree:** clean before this append (`git status --porcelain --ignored` empty); a reviewer-created ignored `scripts/__pycache__` from directly importing `scripts/verify.py` was removed so the tree/ignore set is clean. Ledgerly HEAD `43c208c8f0e1a600855480df851127c756bf5d07`, clean.

### Commands run and outputs

| Command / check | Observed result | Exit |
|---|---|---:|
| `git rev-parse HEAD` / `git status --porcelain` | `f686e4bfa3cc0d7d267498b47e35cfd672b2e37d`; clean | 0 |
| `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` | **311 passed, 0 failed**; installer 51, verification 50, ci 14, supply-chain 23, bundle 24, context 14, mechanisms 41, docs 67, closure 14; evals + F1-F11 gates | 0 |
| `python scripts/verify_feature.py 2026-12-22-mega-improvement` | `F1`-`F11` **PASS** | 0 |
| `python scripts/eval_skills.py --static` | **66/66** | 0 |
| `python scripts/eval_skills.py --outcome` | **7 passed, 0 failed, 0 pending** | 0 |
| `python scripts/sync-skills.py --check` | **OK** 17 bundled skills, 2 sources, 17 overrides, 0 pending pins | 0 |
| `python scripts/validate_memory_bank.py .` | **80 passed, 0 failed** | 0 |
| Old tree `1b9afa1` + final `scripts/verify.py` | `--check docs`: **59/4 fail** (expected 4); `--check installer`: **44/7 fail** (3 original + 4 `verify-*` checks, exactly as corrected F-05) | 1 |
| Integration tree `e23a5f1` + final `scripts/verify.py` | `--check docs`: **66 passed, 1 failed** (`live trigger eval claims ...`), matching F-01 red claim | 1 |
| Current docs stale-live mutation (temp copy) | Injected "live paid 3-trial trigger eval is parked and was not performed" into README → docs **66/1**, flagged `live trigger eval claims ...` | 1 |
| Inventory mutations (temp copy) | MANIFEST `grilling`→`bogus-skill`: `--check bundle` fails (names check); `sources.lock.json` rename: `--check supply-chain` fails (19/4) and `sync-skills.py --check` fails with `skills mismatch (missing=['grilling'], extra=['bogus-skill'])` | 1 |
| Independent fake-`omp` runner test (temp copy) | missing/unparseable negative choice → exit 1, `Errors recorded: 3`, `Errored trials: 3/6`, row `0/3 | ?, ?, ?`; non-zero exit with valid choice → exit 1, 3 errors; absent `omp` → exit 3 and no results file; passing 2-case/3-trial → exit 0, 0 errors, `3/3` rows | 0/1/3 |
| Live results sha256 / copies | Both `evals/results-live-2026-12-23.md` and evidence copy `6db28b4a6bf4d31deaf4c98e9639dda155fec334280cb13c68a4a30be5e13bdb`, byte-identical; recorded file unchanged by remediation | 0 |
| Ledgerly evidence pack | HEAD `43c208c`, clean; 24/24 `ledgerly-plans`, 3/3 `ledgerly-docs`, generated `verify-ledgerly/SKILL.md` all byte-identical | 0 |
| `live_claim_problems()` on `README.payload.md` | Returns **no hits** despite stale lines (file omitted from check list and regex misses semicolon/"live run" variants) | n/a |

### Per-finding status

| Finding | Previous severity | Status | Evidence / remaining issue |
|---|---|---|---|
| F-01 stale/false live-eval parked/unrun claims | High | **Partially resolved — open** | Root `README`, `HANDOVER`, `RATING`, `RATING-EVIDENCE`, `evals/README`, bank state docs and plan line 131 were fixed and `--check docs` passes for them. Residual stale claims remain in current docs: `README.payload.md:59` ("paid 3-trial run; parked by default") and `:62` ("The live run ... was not performed in this increment"), a file copied into every payload; and `pages/skills-pipeline.html:1050,1185,1189,1352,1432,1436` ("live 3-trial run 仍 parked", "Live eval 與 remote CI 仍 parked", "live eval／task-level A/B 仍 parked"). These contradict the recorded 2026-12-23 run. |
| F-02 missing tests/probes cited as delivered | High | **Resolved** | Automated fixtures now exist in `scripts/verify.py --check verification` and pass: static-eval baseline/mutations, missing outcome dependency exit 2, fake-`omp` mechanics/errors/threshold/absent exit 3, fake runtime probes (old Python/Store/timeout/uv/none), validator `plan_header`/`--fix`; supply-chain sync tamper fixtures; bundle MANIFEST mutation. Independent mutation/fake-runner tests above confirm they are real. `verify.py` total 311/0. |
| F-03 inventory parity incomplete | Medium | **Resolved** | `MANIFEST.md` skill names, `sources.lock.json` skill names and evals trigger skill set are now checked against `SKILL_NAMES`; independent MANIFEST/lock mutations fail. |
| F-04 stale-claim sensor too narrow | Medium | **Partially resolved — open** | New `live_claim_problems()` works for scanned files (e23a5f1 red 66/1; current docs green) and negative fixture passes, but `live_claim_files` omits `README.payload.md` and `pages/skills-pipeline.html`, and the regex does not match `README.payload.md:59` (semicolon before `parked`) or `:62` (`live run ... not performed`). HTML/page text is not checked at all. It therefore missed the residual F-01 claims. |
| F-05 old-tree red count evidence | Low | **Resolved** | Final `verify.py` on `1b9afa1` gives docs 59/4 docs and installer 44/7 exactly as corrected; intermediate 44/3 is labelled. |
| F-06 SHA wording/recording | Low | **Resolved** | `verification.md:6,76` and `SESSION.md` remediation entry record `e23a5f1` and `f57e8d5`; commit-contains-own-hash caveat recorded. (Docs follow-up `f686e4b` is necessarily recorded outside itself; see N-03 for next-review target wording.) |
| F-07 live-runner negative error handling | Low | **Resolved** | Independent temp-copy test confirms any non-zero exit or missing/unparseable choice fails positive and negative cases, results file records `Errors recorded`/`Errored trials`, and absent `omp` exits 3 without writing. Recorded `results-live-2026-12-23.md` was not altered (sha unchanged); new automated fixture covers it. |

### New findings

| ID | Severity | File:line | Issue | Fix |
|---|---|---|---|---|
| N-01 | **Medium-High** (open blocker) | `README.payload.md:59,62`; `pages/skills-pipeline.html:1050,1185,1189,1352,1432,1436` | Residual F-01: current shipped payload README and explainer page still state the live 3-trial eval is parked / not performed / "仍 parked", contradicting the recorded 2026-12-23 run and payload's shipped `evals/results-live-2026-12-23.md`. The payload README is distributed to consumer repos. | Update both docs to record the bounded 2026-12-23 single-model live trigger eval and keep only task-level A/B, Codex/AntiGravity, remote CI/push and further paid approvals parked; regenerate/update the explainer page text. |
| N-02 | **Medium** (open blocker) | `scripts/verify.py` (`live_claim_files` / `LIVE_STALE_CLAIM_RE`, around 1395-1413 and 3350-3395) | Residual F-04: the live-claim check does not include `README.payload.md` or HTML pages, and misses `paid 3-trial run; parked by default` (semicolon) and `live run ... was not performed` (no `eval`/`--live`/`3-trial` token). Direct call returned no hits on `README.payload.md`, so the check passes while stale claims ship. | Add `README.payload.md` and `pages/skills-pipeline.html` (or stripped page text) to the scan; broaden patterns for `live run` and semicolon/colon-separated `parked`/`not performed`; add negative fixtures for those phrasings. |
| N-03 | **Low** | `tickets.md:154` ("no commit yet"); `verification.md:100` ("kit fresh review is the next T08 step"); `risks.md:18,38` ("kit fresh review is next step"/"T08 deferred: fresh kit review of frozen SHA"); `activeContext.md:13,20`, `SESSION.md:179`, `tickets.md:166`, `plan.md:385` (re-review target still `f57e8d5`); `plan.md:359` (§13 still frames paid live eval as needing approval/parked); `kit-fixes-2026-12-23.md:68,127` (pre-commit "untracked/no commit" wording) | Post-commit stale status/next-step wording: fixes are committed (`f57e8d5`, docs `f686e4b`), fresh kit review at `e23a5f1` has occurred, yet several current-state lines say no commit / fresh review is next / re-review `f57e8d5` (HEAD is `f686e4b`). The plan §13 planning block still reads as current for live approval; evidence-note "no commit" wording is historical-as-of-writing. | Update current-state status/next-step lines to cite `f57e8d5` fixes, `f686e4b` docs follow-up and point re-review/freeze at current HEAD (`f686e4b` or later); mark plan §13 historical or note trigger eval approved/run; optionally annotate the evidence note as pre-commit. |

### Acceptance status (re-review)

| Area | Status |
|---|---|
| Full kit sensor, feature gates, static/outcome evals, sync, bank validator | **PASS** (311/0 exit 0; 11/11 gates; 66/66; 7/0/0; OK; 80/0) |
| New automated fixtures/mutations (F-02/F-03/F-04/F-05) | **PASS** except live-claim coverage gap N-02 |
| Fake-`omp` runner error handling (F-07) | **PASS** independent test and recorded results untouched |
| Ledgerly final tree/evidence pack | **PASS** at `43c208c`; pack byte-identical |
| Docs live-eval honesty (F-01 residual) | **FAIL** — `README.payload.md`, `pages/skills-pipeline.html` still claim live eval parked/unperformed |
| Current-state status/next-step accuracy | **FAIL (Low)** — N-03 stale post-commit/review-target wording |
| Parked items (task A/B, harness session, Codex/AntiGravity, Bash 3.2/Docker/macOS, remote CI/push, manual UI, external rating/zip) | **PASS** — still explicitly parked with no run/rating claim; live trigger eval itself is no longer parked (residual docs contradict) |

### Updated verdict

**blocked** for external rating pending F-01/F-04 closure. F-02, F-03, F-05, F-06 and F-07 are resolved and independently verified; the code, installer/payload, verification sensor, fixtures, fake-runner mechanics, live results artifact and Ledgerly E2E pack all pass and show no regression. The remaining blockers are narrow documentation/verification gaps: stale live-eval claims in `README.payload.md` and `pages/skills-pipeline.html` (N-01) and the live-claim check that omits/misses them (N-02). Fix those (and the Low stale status/next-step lines N-03), re-run `scripts/verify.py` and related gates, and the tree should be ready for the fresh external rating; I did not run live/paid calls or the external rating.

## Final re-review after N-01 remediation

- **Re-reviewed exact HEAD:** `cd008aa9b3b0027fefd870d317e8a3f88b96a045` (`docs: record kit review N-01 remediation`), including fix commit `6a8064acf8cd785625d042db8362c7fbc7a8c2f2` (`fix: clear remaining live-eval doc claims`) and docs follow-up `cd008aa`. Prior appended re-review was preserved verbatim (`sha256 b7c1c14a99ec80d154581040678e4d6df7c89bf41fb8ea98fe526d5fb8be23c0` before this append).
- **Date:** 2026-12-23. **Reviewer:** same fresh-context reviewer; read-only except this appended section; no commit/push, no paid calls, no production/docs/Ledgerly edits.
- **Cleanliness:** `git status --porcelain --ignored` empty and no `__pycache__`/`.pyc` on disk before this append. Ledgerly HEAD `43c208c8f0e1a600855480df851127c756bf5d07`, clean, no caches; `evidence/e2e/` untouched by `f686e4b..HEAD`.

### Commands run and outputs

| Command / check | Observed result | Exit |
|---|---|---:|
| `git rev-parse HEAD` / `git status --porcelain --ignored` | `cd008aa9b3b0027fefd870d317e8a3f88b96a045`; clean; diff `f686e4b..HEAD` = 13 files (fix `6a8064a` + docs `cd008aa`) | 0 |
| `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` | **312 passed, 0 failed** (docs +1 new payload/page check; evals + F1-F11 gates) | 0 |
| `python scripts/verify_feature.py 2026-12-22-mega-improvement` | `F1`-`F11` **PASS** | 0 |
| `python scripts/eval_skills.py --static` | **66/66** | 0 |
| `python scripts/eval_skills.py --outcome` | **7 passed, 0 failed, 0 pending** | 0 |
| `python scripts/sync-skills.py --check` | **OK** 17 bundled skills, 2 sources, 17 overrides, 0 pending pins | 0 |
| `python scripts/validate_memory_bank.py .` | **80 passed, 0 failed** | 0 |
| Old re-review tree `f686e4b` + current `scripts/verify.py`, `--check docs` | **67 passed, 1 failed** — `payload README and explainer page live trigger eval claims ...` lists `README.payload.md:59,62` and `pages/skills-pipeline.html:1050,1185,1189,...`; red-before reproduced | 1 |
| Current docs live-claim scan (15 current root/page/bank/plan docs via `live_claim_problems`) | **0 stale hits**; `README.payload.md:59` now "opt-in paid 3-trial runner; bounded 2026-12-23 run recorded"; `:62` records completed 68/68, 204/204, 17 skills 1.00 and leaves only A/B, Codex/AntiGravity, remote CI/push, external rating/zip parked; page rendered lines 1050/1185/1189/1432/1436 and hidden textarea line 1352 all record the completed run and no longer say "仍 parked" for it | 0 |
| Current-state stale wording grep (`no commit yet`, `kit fresh review is next`, `parked by default`, `not performed in this increment`, live eval `仍 parked`) across root/page/evals/README.payload/bank/current-plan docs | **no hits**; plan §13 now notes trigger eval approved/run, task A/B/further paid approval parked; risks R6/R12/R13/R15, tickets T07/T08, verification checklist, activeContext, SESSION, kit-fixes/runtime evidence updated | 0 |
| Review-target/freeze pointers | `activeContext.md:13,20`, `SESSION.md` 6a8064a entry, `tickets.md:166`, `verification.md:6,7,100`, `risks.md:18,38`, `plan.md` status/§15 accurately record review at `e23a5f1`, fixes `f57e8d5`/`f686e4b`, re-review at `f686e4b` blocked N-01..N-03, remediation `6a8064a`; no Grade A, new score or rebuilt-zip claim (RATING 85/B at `25a8f63` remains historical; zip `skills-2026-12-22.zip` unchanged; external rater raw report not yet created) | 0 |

### Per-finding status

| Finding | Status | Evidence |
|---|---|---|
| N-01 residual stale live-eval claims in payload README and explainer page | **Resolved** | `README.payload.md:59,62` and `pages/skills-pipeline.html` rendered + hidden textarea now record the completed 2026-12-23 single-model trigger eval and leave only the genuinely unrun items parked; current docs scan 0 hits; old `f686e4b` tree still flags (red), current passes (green). |
| N-02 detector gap | **Resolved** | `live_claim_problems()` now scans `README.payload.md` and `pages/skills-pipeline.html` (including hidden textarea), splits segments, catches semicolon/live-run/Chinese park phrasings, and four negative probes all flag; old tree+new verifier fails docs 67/1, current docs pass. |
| N-03 stale post-commit/next-step status wording | **Resolved** | `tickets.md:154` no longer "no commit yet"; `verification.md:100`, `risks.md:18,38`, `activeContext.md`, `SESSION.md`, `plan.md` §13/§15 and `kit-fixes`/`runtime` evidence updated to commit SHAs (`f57e8d5`, `f686e4b`, `6a8064a`) and N-01..N-03 status; no stale current-state live/park claims remain. |
| F-01..F-07 prior findings | **Resolved (no regression)** | F-02/F-03/F-05/F-06/F-07 remain verified from prior re-review; full sensor 312/0, gates 11/11, evals 66/66 and 7/0/0, sync OK, bank 80/0. |

### Non-blocking observations (no action required for rating)

- `scripts/verify.py` `live_claim_problems()` intentionally skips segments containing `2026-12-22`, `historical`, `earlier revision`, `recorded`, `completed`, `executed`, `was run`, `exit 0`, or `passed`, and is heuristic. No current stale claim exists, but future prose mixing a stale claim with a skip token could evade it; treat the check as a guard, not proof of prose honesty.
- `verification.md:90` still phrases the frozen SHA as "to be recorded after fresh kit review and final commit"; reviews have occurred and the freeze is pending — harmless wording, can be refreshed on freeze.
- The docs follow-up `cd008aa` records `6a8064a` as the fix SHA; since the final review/appended evidence is uncommitted here, commit this review append (and any freeze note) before snapshotting the external-rater tree. Freeze the resulting clean HEAD (current tree is `cd008aa` plus this appended report), not `6a8064a` alone.

### Updated verdict

**ready for external rating** — no open blockers found at `cd008aa9b3b0027fefd870d317e8a3f88b96a045` (plus this uncommitted final review append to be committed before freeze). N-01, N-02 and N-03 are resolved and independently verified; F-01..F-07 remain resolved; full kit gates/evals/sync/bank pass (312/0, 11/11, 66/66, 7/0/0, OK, 80/0), old-tree red checks reproduce, current docs contain no stale live-eval or false external-rating/zip claims, and no caches/strays exist. Parked items (task-level A/B, harness-level Ledgerly session, live Codex/AntiGravity, Bash 3.2/Docker/macOS, remote CI/push, human manual UI checks, external rating and release-zip rebuild) remain explicitly parked with no claims. No live/paid calls or external rating were run here; the historical 85/100 (B) at `25a8f63` is unchanged and no Grade A or new score is claimed.

## Final re-review after round 2

- **Re-reviewed exact HEAD:** `6c9571ae88b38145d3aa0784dacb80b4df136c77` (`docs: record rebuilt 2026-12-23 release zip`), including commit A `7c1dfc5163d2a3e7f084c81c37a9f4b33990db5b` (`feat: add Bash 3.2, harness/A-B evidence and polish`) and the prior freeze commit `f95dfe460aecc50ee044761c4c6eebf243f2139c`. Review file preserved before append (`sha256 1df5944100d5fe5927ea06ba48d65b9115138863e79b2944d35433a7e4590fcf`).
- **Date:** 2026-12-23. **Reviewer:** fresh-context reviewer; read-only except this append; no commit/push, no paid calls, no production/docs/Ledgerly edits.
- **Cleanliness:** no `__pycache__`/`.pyc`, `git status --porcelain --ignored` empty before this append; diff `--check` clean. Ledgerly `D:/Github/skills-e2e-project-2026-12-23` HEAD `43c208c8f0e1a600855480df851127c756bf5d07`, clean; evidence pack 24/24 plan files, 3/3 docs, and generated skill byte-identical.

### Commands run and outputs

| Command / check | Observed result | Exit |
|---|---|---:|
| `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` | **314 passed, 0 failed** (installer 53, verification 50, docs 68; evals + F1-F11 gates) | 0 |
| `python scripts/verify_feature.py 2026-12-22-mega-improvement` | `F1`-`F11` **PASS** | 0 |
| `python scripts/eval_skills.py --static` | **66/66** | 0 |
| `python scripts/eval_skills.py --outcome` | **7 passed, 0 failed, 0 pending** | 0 |
| `python scripts/sync-skills.py --check` | **OK** 17 bundled, 2 sources, 17 overrides, 0 pending pins | 0 |
| `python scripts/validate_memory_bank.py .` | **87 passed, 0 failed** | 0 |
| `git archive 1b9afa1` + current `verify.py --check docs` | **59 passed, 4 failed** (old stale-rating/zip/activeContext/outcome-ID checks; red check preserved) | 1 |
| Direct `live_claim_problems` probes | all five parked/not-performed/mixed/historical negative probes flagged; current docs scan 0 stale live claims | n/a |
| `unzip -t D:/Github/skills-2026-12-23.zip`; Python `testzip` | `No errors detected in compressed data` (exit 0); `testzip() -> None`; size **673,173**; entries/files **258/258**; **19** `SKILL.md`; sha256 **`ed87be8e9abbf10e04613012809bcc7aa3fd5a6b4ee74e26967d8d265e497fb0`**; no `.git`/caches/pyc/zips. Entry path set equals commit A `7c1dfc5` tree exactly (258 files). **4 content mismatches vs commit A blobs (CRLF vs LF only)** listed under R2-05. Old `skills-2026-12-22.zip` sha `5f2650b3...` unchanged. | 0 |
| Copilot results audit | evidence sha256 `90d1cb99ab420f1cf665f5deb91695236b5d5d494f434cc418a5402fa666f854`, 32 lines, 12 rows = first 12 trigger cases, 11/12 cases ≥0.5, per-skill 0.50/0.88/0.88. Recomputed trials: **18/24 correct, 2 parsed wrong, 4 unparseable (`?`)** — not 20/24. | n/a |
| Bash 3.2 evidence hash check | all six recorded wrapper hashes match current files exactly (`install.sh`, `scripts/find_python.sh`, `verify.sh`, `verify-feature.sh`, `eval-skills.sh`, `evals/eval-behaviour.sh`); recorded counts 53/0, 50/0, 66/66 match current category/eval counts. WSL `/tmp/bash32-install/bin/bash` no longer present, so binary build/runtime was not replayed. | 0 |
| Harness/skill enablement check | 9 skills declare `disable-model-invocation: true`, 8 are model-invocable — matches harness evidence (8 enabled / 9 disabled); transcript excerpt shows `read skill://grilling` and round-1 response. Temp session JSONL/hidden tests are not preserved in repo (limits stated in evidence). | n/a |
| A/B arithmetic audit | 12-run table; medians recomputed control 46s / kit 52s; control 6/6 vs kit 6/6, lift 0.0 pp, hidden 30/30 each, kit skill reads 0/6 per table. Raw logs/hidden test sources not committed (limits stated). | n/a |
| Raw report / rating coherence | 84.0/B criteria sum 84.0, no P0, rated `f95dfe4`; RATING current=84.0/B at `f95dfe4`, prior 85/B at `25a8f63` historical, round-2 awaits new external re-rating; no Grade A/new-score claim found in current docs. Rater model/harness/version/session/prompt path/snapshot hash absent (R2-04). | n/a |

### Findings (real defects; block new external rating until fixed)

| ID | Severity | File:line | Issue | Fix |
|---|---|---|---|---|
| R2-01 | **High** | `results-live-copilot-gpt-4o-mini-2026-12-23.md` rows; `ab-2026-12-23.md:202`; `live-probe-2026-12-23.md:134`; repeated at `README.md:217`, `HANDOVER.md:86`, `RATING.md:29,105`, `RATING-EVIDENCE.md:22`, `evals/README.md:11,72,84`, `activeContext.md:17`, `SESSION.md:241`, `logs/2026-12-23.md:163`, `plan.md:383`, `tickets.md:129,135`, `verification.md:28`, `risks.md:36` | **Second-model arithmetic is wrong and repeated across current docs/evidence:** claimed **20/24 correct**, but the results table contains 4 `?` trials and 2 wrong parsed choices (`domain-modeling-pos-en-extra-train` chose `grill-with-docs` twice) → **18/24 correct (75%)**, 2 wrong parsed, 4 unparseable. Case pass rate 11/12 and per-skill 0.50/0.88/0.88 are correct; the aggregate correctness claim is false and overstates performance by 2 trials. | Correct every occurrence to 18/24 correct (or "18/24 correct, 2 wrong, 4 unparseable"); do not call 24-4 parsed/correct. Re-run docs/evidence checks and update RATING/RATING-EVIDENCE/README/HANDOVER/SESSION/log/plan/tickets/risks consistently. |
| R2-02 | **Medium** | `README.md:217`; `evals/README.md:11,72,84`; absent `evals/results-live-copilot-gpt-4o-mini-2026-12-23.md` | **Broken artifact reference:** README links `evals/results-live-copilot-gpt-4o-mini-2026-12-23.md` and `evals/README.md` lists that basename as a file in `evals/`, but `evals/` contains no such file; the real artifact is only under `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/live/results-live-copilot-gpt-4o-mini-2026-12-23.md` (and is in the zip there). | Either copy the results file into `evals/` (and consider including in a rebuilt zip) or change README/evals README references to `memory-bank/plans/.../evidence/live/results-live-copilot-gpt-4o-mini-2026-12-23.md`; add a check that backticked result filenames in `evals/README.md` resolve. |
| R2-03 | **Medium** | `verification.md:7`; `tickets.md:6`; `RATING-EVIDENCE.md:24` (contradicted by `verification.md:30,69,92,101`, `tickets.md:170`, `RATING-EVIDENCE.md:55`) | **Stale current-state rating/zip claims after commit B:** `verification.md:7` says "external rating and release zip deferred" while the same file records 84.0/B and the built/verified 2026-12-23 zip; `tickets.md:6` says "new external re-rating and **final zip** are the remaining steps" while T08 line 170 checks zip done; `RATING-EVIDENCE.md:24` lists "final release zip until recorded (see `evidence/zip-2026-12-23.md` after build)" as still parked/not claimed, while line 55 and `evidence/zip-2026-12-23.md` record the built zip. | Update these status lines to: external 84.0/B recorded on `f95dfe4`; new external re-rating deferred; 2026-12-23 zip built from commit A, integrity/sha recorded; only the listed runtime/Codex/manual/further-paid items remain parked. |
| R2-04 | **Medium** | `tickets.md:169`; `verification.md:30`; `evidence/rater/` (only `raw-report-2026-12-23.md`) | **Rater auditability metadata missing despite checked acceptance:** T08 line 169 is marked `[x]` for "Record rater model/harness/version/date/session and prompt path", and R16 expects "rater prompt, snapshot hash, raw report"; the raw report records commit/date/scores/commands but **no rater model, harness/version, session ID, prompt path, or snapshot hash**, and `evidence/rater/` contains only the raw report. Independence is asserted rather than auditable. (The score is honestly recorded as 84.0/B, no Grade A claim.) | Add a separate rater metadata record (model/harness/version/session/date/prompt path/snapshot hash; do not edit the raw report) or change the checkbox/status to explicitly mark metadata not recorded; preserve raw report unedited. |
| R2-05 | **Low** | `evidence/zip-2026-12-23.md:4,10`; zip archive vs commit `7c1dfc5` | **Zip is not byte-identical to the claimed commit A tree for four e2e markdown files:** zip entries for `evidence/e2e/ledgerly-docs/FEATURE_REQUEST.md`, `.../ledgerly-plans/evidence/build-2026-12-23.md`, `.../ledgerly-plans/tickets.md`, and `.../ledgerly-plans/verification.md` contain CRLF line endings (e.g., 204/67/117/106 CRLF lines) while commit A blobs are LF; all 258 paths match, integrity/hash/size/SKILL counts are correct, and content is semantically identical. Cause is packaging the working tree rather than exported commit bytes. | Label the archive as built from the clean working tree rather than commit A, or rebuild from `git archive`/normalized LF and re-record sha; not functional but provenance claim should be exact. |
| R2-06 | **Low** | `kit-polish-2026-12-23.md:9-15,27,42`; `verification.md:96` | **Polish metrics/entry count do not match current HEAD:** evidence claims after activeContext 33 lines/2,594 B (actual 35/4,065), HANDOVER 127/8,142 B (actual 127/9,032), README 242/13,926 (actual 244/14,885), verify.py 3,675/136,097 (actual 3,683/136,279), SESSION unchanged at 11 entries/231 lines (actual 13 entries/272 lines/36,495 B); only install.py 21,803 matches. Some values may be a mid-round snapshot before later docs edits, but they are presented as current Round-2 polish metrics. | Re-measure and record final HEAD metrics (and 13 SESSION entries, still <20 so no archive), or label the polish table explicitly as a historical snapshot before subsequent commit-A/B doc edits. |

### Acceptance status (round-2 re-review)

| Area | Status |
|---|---|
| Full kit gates (`verify.py` 314/0, feature gates 11/11, static 66/66, outcome 7/0/0, sync OK, bank 87/0) | **PASS** |
| Old-tree/stale-claim checks (1b9afa1 docs 59/4; mixed stale probes flagged; current docs clean of live-eval stale claims) | **PASS** |
| Installer UX notes (project/all stderr warnings) | **PASS** (two new checks pass) |
| Raw external 84.0/B report, no Grade A/new score claim, current-vs-historical RATING coherence | **PASS on score honesty; auditability metadata missing (R2-04)** |
| Bash 3.2 evidence hashes/commands | **PASS on consistency** (six wrapper hashes exactly match; counts match; WSL binary not present to replay) |
| Harness-level session / A/B null lift / second-model subset limits | **Harness and A/B methodology/arithmetic verified; second-model aggregate arithmetic false (R2-01)** |
| Zip path/size/sha/entries/integrity/new artifacts | **PASS integrity + presence** (673,173 B, 258/258, sha `ed87be8e...`, unzip/testzip OK, 19 SKILL.md); **provenance EOL mismatch (R2-05)** |
| Docs path/status accuracy (broken copilot evals path; stale rating/zip status; stale polish metrics) | **FAIL (R2-02/R2-03/R2-06)** |
| Ledgerly final tree and evidence pack | **PASS** (`43c208c` clean; 24+3+1 copies byte-identical) |

### Updated verdict

**blocked** for a new external rating until R2-01 through R2-04 are fixed (R2-05/R2-06 should also be corrected). The round-2 core is strong: all gates pass (314/0, 11/11, 66/66, 7/0/0, sync OK, 87/0), old-tree/stale checks work, the new installer UX notes are real, Bash 3.2 wrapper hashes/commands and harness/A-B evidence are consistent, the 84.0/B external report is recorded honestly with no Grade A or new-score claim, current-vs-historical rating structure is coherent, the release zip integrity/count/hash match, and Ledgerly/evidence pack remain intact. However, current evidence/docs contain real defects: a repeated false aggregate (`20/24 correct` vs actual `18/24`), a missing referenced `evals/` results file, stale "rating/zip deferred" statuses after commit B, and missing rater model/harness/session/prompt-path/snapshot metadata marked complete in T08. Fix those, re-run `verify.py`/evals/sync/bank (and rebuild or relabel the zip if the evals artifact/packaging is changed), then re-freeze for the new external rating. I did not run live/paid calls, external rating, or edit production/docs/Ledgerly.

## Final re-review after round-2 remediation

- **Re-reviewed exact HEAD:** `8db2cd5e68741509d2c7426499cfd24072fe5a55` (`docs: record committed-tree LF release zip`), including commit C `6ab34305dd757a7e756bb459edea29af6333bd5a` (`fix: address round-2 review metadata and counts`) and commit D `8db2cd5`. Review file preserved before append (`sha256 283b981e49eff0f4ebb0a8cd7992a33eb62f77c6fa17219bc83b4a4383e21a82`).
- **Date:** 2026-12-23. **Reviewer:** fresh-context reviewer; read-only except this append; no commit/push, no paid calls, no production/docs/Ledgerly edits.
- **Cleanliness:** no `__pycache__`/`.pyc`, `git status --porcelain --ignored` empty before this append; `git diff --check 6c9571a..HEAD` clean. Ledgerly `D:/Github/skills-e2e-project-2026-12-23` HEAD `43c208c8f0e1a600855480df851127c756bf5d07`, clean; evidence pack 24/24 plan files, 3/3 docs, and generated skill byte-identical.

### Commands run and outputs

| Command / check | Observed result | Exit |
|---|---|---:|
| `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` | **315 passed, 0 failed** (docs 69, installer 53, verification 50; evals + F1-F11 gates) | 0 |
| `python scripts/verify_feature.py 2026-12-22-mega-improvement` | `F1`-`F11` **PASS** | 0 |
| `python scripts/eval_skills.py --static` | **66/66** | 0 |
| `python scripts/eval_skills.py --outcome` | **7 passed, 0 failed, 0 pending** | 0 |
| `python scripts/sync-skills.py --check` | **OK** 17 bundled, 2 sources, 17 overrides, 0 pending pins | 0 |
| `python scripts/validate_memory_bank.py .` | **89 passed, 0 failed** | 0 |
| Old tree `6c9571a` + current `verify.py --check docs` | **68 passed, 1 failed** (`README and evals/README referenced results files exist`: missing `evals/results-live-copilot-gpt-4o-mini-2026-12-23.md` in that old tree) — new red check reproduced | 1 |
| Old tree `1b9afa1` + current `verify.py --check docs` | **60 passed, 4 failed** (old stale-rating/activeContext/outcome-ID/zip checks preserved) | 1 |
| Corrected second-model count check | **18/24 correct, 2 parsed wrong, 4 unparseable** confirmed from `evals/results-live-copilot-gpt-4o-mini-2026-12-23.md` (sha256 `90d1cb99...`, same as evidence copy); `20/24` remains only in this review and in SESSION's historical description of the defect; current docs updated (README/HANDOVER/RATING/RATING-EVIDENCE/evals README/plan/tickets/verification/risks/activeContext/SESSION/log/ab/live-probe/kit-fixes). | n/a |
| Eval-reference path check | `README.md:217` and `evals/README.md` references now resolve; `evals/results-live-copilot-gpt-4o-mini-2026-12-23.md` exists and is byte-identical to `evidence/live/` copy; new verifier check catches the old-tree absence. | 0 |
| Rater metadata/prompt audit | `evidence/rater/raw-report-2026-12-23.md` sha256 `af6cedfbf09b08b1d4a4d17af7946969dbe3c5d602b9479f962907acbeb04718` matches metadata/RATING-EVIDENCE; `prompt-2026-12-23.md` and `metadata-2026-12-23.md` exist; `history://external-rater` resolves to 1 turn, 106 records, 2026-12-23 04:58–05:03, opening user prompt matches the recorded evaluator brief; metadata records model/harness/session/date/prompt/snapshot. | 0 |
| Stale deferred claims check | No remaining "external rating and release zip deferred", "final zip are the remaining steps", or "final release zip until recorded" in current docs; `verification.md:7`, `tickets.md:6`, `RATING-EVIDENCE` Still-parked line now record 84.0/B and the rebuilt zip. | 0 |
| Zip verification | `unzip -t D:/Github/skills-2026-12-23.zip` → `No errors detected in compressed data` (exit 0); `testzip()` → `None`; size **689,077**; sha256 **`95037753c6fa53fa978b9d6c84f3717c3a96183161ec43edc2dc58ee92ab0590`**; **262/262** entries/files; **19** `SKILL.md`; no `.git`/caches/pyc/zips. Entry paths and bytes match commit C `git archive` export **0 diffs**; CRLF appears only in `install.ps1` (per `.gitattributes` eol=crlf; evidence explicitly excludes `.ps1` from its LF scan). Includes evals copilot results, rater prompt/metadata/raw report, bash32/polish/live/e2e. Old 2026-12-22 zip sha `5f2650b3...` unchanged. **Archive self-description is stale (R2-07).** | 0 |
| Polish metrics actual vs claims | Actual HEAD: activeContext 37 lines/5,023 B; HANDOVER 127/9,296 B; README 244/14,901 B; SESSION 295 lines/40,951 B/**14 entries**; verify.py 3,702/137,007 B; install.py 600/21,803 B. `RATING-EVIDENCE.md:24`, `RATING.md:29`, `verification.md:96` still quote polish-pass 2,594/8,142/11-entry values; `kit-polish` "current actual" table says 4,698/9,048/13-entry values (commit-C state, not commit D HEAD). **R2-06 not fully resolved.** | n/a |

### Per-finding status

| Finding | Status | Evidence |
|---|---|---|
| R2-01 second-model aggregate 20/24 vs 18/24 | **Resolved** | 18/24 correct, 2 parsed wrong, 4 unparseable in results file and all current docs/evidence; only reviewer history and SESSION's correction note contain `20/24`. |
| R2-02 missing `evals/results-live-copilot...` file | **Resolved** | File copied into `evals/` (sha `90d1cb99...` matches evidence), references resolve, new verify check passes current / fails old `6c9571a` tree. |
| R2-03 stale deferred rating/zip statuses | **Resolved** | `verification.md:7`, `tickets.md:6`, `RATING-EVIDENCE` parked/zip line updated; grep finds no old deferred phrases. |
| R2-04 rater metadata/prompt missing | **Resolved** | Prompt/metadata files added; raw report sha matches; `history://external-rater` transcript exists and matches metadata (1 turn, 106 records, timestamps); RATING-EVIDENCE links audit trail. |
| R2-05 zip CRLF/provenance mismatch | **Resolved** | Zip byte-identical to commit C `git archive` export (0/262 diffs); only `install.ps1` CRLF per `.gitattributes`, explicitly documented; all other text LF. |
| R2-06 stale polish metrics | **Open (Low/Medium)** | Current RATING-EVIDENCE:24, RATING:29, verification:96 still quote 7,079→2,594 B / 8,142 B / 11 entries; kit-polish "current actual" table (lines 23-26,41,65) reports 4,698/9,048/13 entries while HEAD has 5,023/9,296/14 entries (commit D changed activeContext/HANDOVER/SESSION after the table was measured). |

### New findings

| ID | Severity | File:line | Issue | Fix |
|---|---|---|---|---|
| R2-07 | **Medium** (blocker) | Archive members (commit C contents inside `D:/Github/skills-2026-12-23.zip`): `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/zip-2026-12-23.md:3-9,23`; `.../verification.md:7,69,101`; `RATING.md:120` | **The rebuilt archive embeds its superseded self-description:** because the zip is built from commit C while commit C's zip-evidence/docs were not yet updated for that rebuild, the archive's `evidence/zip-2026-12-23.md` says it was built from clean working tree at commit A, is **673,173 bytes / 258 files / sha `ed87be8e...`**, and that the LF rebuild is **pending**; `verification.md`/`RATING.md` inside the zip repeat the working-tree-at-A build and pending R2-05 caveat. The actual archive is **689,077 bytes / 262 files / sha `95037753...`**, built from commit C. Commit D fixes docs outside the zip but not inside it, and the final evidence says only "this evidence file/docs closure are recorded in commit D, not inside the zip" without removing the stale false claims in the archived copy. | Rebuild the archive from a committed tree whose included docs accurately describe the archive (at minimum remove the stale A-build/pending-R2-05 text; state commit-tree provenance and point hash/size to post-build evidence outside the archive), or otherwise ensure no superseded zip-evidence file is shipped inside; re-verify 0-diff export, integrity, and record the new sha/size in commit E. |
| R2-08 | **Low** (should fix) | `memory-bank/activeContext.md:21,25` | Current-state next action still says "commit D records the committed-tree LF zip and R2 closure; then fresh kit re-review of final HEAD D ... remain deferred" and pending item says "New external fresh-context re-rating after **commit B** re-review"; at HEAD D the commit-D record is done and the outstanding action is re-review of the final R2 HEAD / new external rating. | Update activeContext next step/pending to reference final R2 HEAD (commit D / current HEAD) and new external re-rating, not commit B or "commit D records". |

### Updated verdict

**blocked** for a new external rating until R2-07 and R2-06 are fixed (R2-08 should also be corrected). R2-01 through R2-05 are resolved and independently verified: the second-model count is corrected to 18/24 correct/2 parsed wrong/4 unparseable everywhere current, the missing `evals/` results file exists with matching sha and a real red/green verifier check, stale deferred rating/zip statuses are gone, rater prompt/metadata/raw-report sha/history are consistent, the rebuilt zip is a 0-diff LF commit-C export (only `.ps1` CRLF per attributes) with matching size/sha/entries/integrity, full gates pass **315/0** (feature 11/11, static 66/66, outcome 7/0/0, sync OK, bank 89/0), old-tree red checks reproduce, and Ledgerly/evidence pack remain clean and byte-identical. The remaining blockers are: (1) the shipped archive contains stale documentation claiming the old 673,173/`ed87be8e` working-tree build and a pending LF rebuild, contradicting the actual 689,077/`95037753` archive; and (2) current rating/verification docs still quote stale polish metrics and the final SESSION count is 14 entries, not 11/13. Fix these, re-run gates/zip verification, and re-freeze. No live/paid calls, external rating, or production/docs/Ledgerly edits were performed here.

## Final re-review after R2 zip/metrics fixes

- **Re-reviewed exact HEAD:** `3f7a399edf1d4004f9c3937d547c1f3ca545a5c4` (`docs: record final release zip checksum`), including commit E `c97f5e50df60ccfb6b782e940ed492eb03c6a584` (`fix: finalize round-2 evidence and release notes`) and commit F `3f7a399`. Review file preserved before append (`sha256 c5a07924b53f7d40b14cc679f8cf1079c13add163e4933a55e1edb09d3d54c6b`).
- **Date:** 2026-12-23. **Reviewer:** fresh-context reviewer; read-only except this append; no commit/push, no paid calls, no production/docs/Ledgerly edits.
- **Cleanliness:** no `__pycache__`/`.pyc`; `git status --porcelain --ignored` empty before append; `git diff --check 8db2cd5..HEAD` clean. Ledgerly `D:/Github/skills-e2e-project-2026-12-23` HEAD `43c208c8f0e1a600855480df851127c756bf5d07`, clean; evidence pack 24/24 plan files, 3/3 docs, generated skill byte-identical.

### Commands run and outputs

| Command / check | Observed result | Exit |
|---|---|---:|
| `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` | **315 passed, 0 failed** (evals + F1-F11 gates) | 0 |
| `python scripts/verify_feature.py 2026-12-22-mega-improvement` | `F1`-`F11` **PASS** | 0 |
| `python scripts/eval_skills.py --static` | **66/66** | 0 |
| `python scripts/eval_skills.py --outcome` | **7 passed, 0 failed, 0 pending** | 0 |
| `python scripts/sync-skills.py --check` | **OK** 17 bundled, 2 sources, 17 overrides, 0 pending pins | 0 |
| `python scripts/validate_memory_bank.py .` | **90 passed, 0 failed** | 0 |
| Current metrics (`wc -lc` + `grep -c '^## '`) | activeContext **35 lines / 3,930 B**; HANDOVER **127 / 9,324 B**; SESSION **16 entries / 332 lines / 46,332 B**; README 244 / 14,901 B; verify.py 3,702 / 137,007 B; install.py 600 / 21,803 B — matches RATING.md:29, RATING-EVIDENCE.md:24, verification.md:97, and kit-polish "Current actual at final HEAD F"; historical polish-pass values (7,079→2,594, 8,142, 11 entries) are explicitly labelled historical; no unlabeled old values remain. | 0 |
| ActiveContext pointer | `activeContext.md:19` next step = fresh kit re-review of final R2 HEAD (commit F), then new external fresh-context rating; pending line matches; no commit-B/D or "commit D records" stale pointer. | 0 |
| Zip verification | `unzip -t D:/Github/skills-2026-12-23.zip` → `No errors detected in compressed data` (exit 0); `testzip()` → `None`; size **693,546**; sha256 **`311242d4a85ad04a6e7b272fa3c154d6fa21533a82c2a84d593d5da58fc97ab5`**; **262/262** entries/files; **19** `SKILL.md`; no `.git`/caches/pyc/zips. Entry paths/bytes match commit E `git archive` export **0 diffs**; CRLF only `install.ps1` per `.gitattributes`; old 2026-12-22 zip sha `5f2650b3...` unchanged. | 0 |
| Archive truthfulness | Archive member `evidence/zip-2026-12-23.md` describes build from frozen source commit E and points checksum metadata to post-build commit F; contains **no** old commit-A 673,173/258-file/`ed87be8e` or pending-LF claims. Archive `RATING-EVIDENCE.md`/`verification.md` "Current at frozen source commit E" values match E tree (activeContext 3,740 B; SESSION 15 entries/315 lines/43,805 B); no false zip claims. `evidence/zip-checksum-2026-12-23.md` is added in F outside the archive (cannot contain own checksum), as documented. | 0 |
| Old/stale values grep | Current docs contain no `95037753`/`689,077`/`ed87be8e`/`673,173`, no old deferred-rating/zip phrases, and no unlabeled stale polish values; `SESSION.md`/logs preserve earlier entries as history and `kit-polish` labels its polish-pass table historical. | 0 |
| Ledgerly pack / tree | `43c208c` clean; 24/24 plan files, 3/3 docs, generated `verify-ledgerly/SKILL.md` byte-identical. | 0 |

### Per-finding status

| Finding | Status | Evidence |
|---|---|---|
| R2-06 stale polish metrics/entry count | **Resolved** | RATING.md:29, RATING-EVIDENCE.md:24, verification.md:96-97 and kit-polish current table now separate labelled polish-pass values from current HEAD F values; all current values match actual `wc`/entry counts (activeContext 3,930 B, HANDOVER 9,324 B, SESSION 16 entries/46,332 B, etc.). |
| R2-07 archive embeds superseded self-description | **Resolved** | Zip rebuilt from frozen source commit E (0 diffs vs E export, matching 693,546 B / `311242d4...` / 262 files / 19 SKILL); archive's zip evidence describes E generically with no old A numbers or pending caveat; checksum metadata added in post-build commit F and referenced as such. |
| R2-08 activeContext stale commit-B/commit-D pointers | **Resolved** | activeContext next step and pending reference final R2 HEAD (commit F) then new external rating; no stale commit B/D wording. |
| R2-01..R2-05 prior findings | **Resolved (no regression)** | Corrected 18/24/2 parsed wrong/4 unparseable throughout, evals copilot artifact present/matching, stale deferred claims gone, rater prompt/metadata/history consistent, zip LF parity (only `.ps1` per attributes). |
| F-01..F-07 / N-01..N-03 / R2-01..R2-08 | **All resolved** | No open findings; current docs/evidence consistent. |

### Updated verdict

**ready for new external rating** — no open blockers at `3f7a399edf1d4004f9c3937d547c1f3ca545a5c4`. Full sensor **315/0**, feature gates **11/11**, static **66/66**, outcome **7/0/0**, sync **OK**, bank **90/0**; R2-06/R2-07/R2-08 are resolved and independently verified; current metrics and historical polish values are coherently separated; archive `D:/Github/skills-2026-12-23.zip` is a truthful 693,546-byte / sha `311242d4...` / 262-file commit-E export with matching checksum/integrity record in post-build commit F (archive's own evidence no longer claims the superseded build or pending LF rebuild); old 2026-12-22 zip unchanged; Ledgerly `43c208c` tree and evidence pack remain clean and byte-identical.

All previously parked items (remote CI/push, macOS/Docker runtime, live Codex/AntiGravity, manual human UI checks, further paid evaluations and new external re-rating) remain explicitly parked; the recorded rating remains **84.0/100 (B)** on `f95dfe4` (prior 85/B historical), with no Grade A or new score claimed. Commit this appended final review (only file changed) before freezing the snapshot for the new external rating. No live/paid calls, external rating, or production/docs/Ledgerly edits were performed here.

## Final re-review after round-3 auditability/honesty fixes

- **Exact HEAD:** `571f56998e03f4fba9d693359db2c0e93331d403` (`feat: preserve live evidence and finalize round-3 honesty fixes`, commit H); working tree clean; no `__pycache__`/`*.pyc`.
- **Scope:** read-only review plus this append. No paid/live model calls, no push, no repo/doc/skill/Ledgerly edits, no zip rebuild.
- **Round-3 target:** external-rater-2 findings (stale current-state docs, A/B auditability, docs detector, 86.5/B recording, final-source-commit zip + external sidecar, pointer lag), `verify.py` **319/0**, 194 preserved A/B/harness artifact files, Ledgerly pack parity.

### Commands and observed results

| Command / check | Observed result | Exit |
|---|---|---:|
| `git rev-parse HEAD`; `git status --porcelain --ignored` | `571f56998e03f4fba9d693359db2c0e93331d403`; clean; no caches | 0 |
| `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` | **319 passed, 0 failed** (includes F1-F11 feature gates) | 0 |
| `python scripts/verify_feature.py 2026-12-22-mega-improvement` | **11/11 PASS** | 0 |
| `python scripts/eval_skills.py --static` | **66/66** passed, 0 failed | 0 |
| `python scripts/eval_skills.py --outcome` | **7 passed, 0 failed, 0 pending** | 0 |
| `python scripts/sync-skills.py --check` | OK: 17 bundled skills, 2 sources, 17 description overrides, 0 pending pin(s) | 0 |
| `python scripts/validate_memory_bank.py .` | **94 passed, 0 failed** | 0 |
| Temp-home installer `--target all --home <tmp>` | exit 0; omp `.omp/agent/skills` 17 + commands 10, claude 17 + commands 10, codex/AntiGravity 27 dirs each; stderr notes project target | 0 |
| Temp `--target project` (no payload) | exit 0; 17 bundled + 10 command-skill wrappers = 27 dirs; 10 raw `.agents/commands`; stderr cwd note | 0 |
| Temp `--target project --payload <tmp>` | exit 0; `.agents/skills` exactly 17 bundled (0 wrappers); 10 `.opencode/commands` + 10 `.agents/commands`; payload `--static` **48/48**, `--outcome` **7/0/0**, bank **8/0** | 0 |
| Payload + generated `verify-ledgerly` (`new_verification_skill.py ledgerly`) | created `.agents/skills/verify-ledgerly/SKILL.md`; payload `--static` stays **48/48**; `--outcome` 7/0/0 | 0 |
| Preserved artifacts (`evidence/live/artifacts/`) | **194 files** incl `MANIFEST.md`; manifest 193/193 entries match byte size + sha256; 16 `.gz` decompress OK; no unlisted/missing files; secret scan clean (only filename mentions of `agent.db`/`config.yml` in manifest/runner, no credential content) | 0 |
| Raw A/B spot-check | all 12 runs `exit_code`/`grade_hidden.rc` = `0`; 0 `skill://` references in any of the 12 run streams; harness session A 0, B 30 `skill://` references / 109 `grilling` | 0 |
| Rater hashes | rerating raw sha256 matches metadata **`ec9f0974cb18e2f6ee06e99d8b4638268f2a3d4ee08cc1ce5b4936da952e9688`**; prior raw **`af6cedfbf09b08b1d4a4d17af7946969dbe3c5d602b9479f962907acbeb04718`**; prompt present; 86.5 arithmetic correct | 0 |
| Detector probes | all 6 new stale A/B/rating/zip/Bash-3.2 negative probes flag `True`; all 4 allowed probes flag `False`; new checks are real (315 -> 319 checks) | 0 |
| Ledgerly final tree/pack | HEAD `43c208c8f0e1a600855480df851127c756bf5d07`, clean/no caches; pack 24/24 plan files byte-identical, 3/3 doc subset byte-identical, generated skill `34cb555b...` identical to `.agents/skills/verify-ledgerly/SKILL.md`; 31/0 bank / 60 tests recorded | 0 |
| Zip/sidecar state | stale in-repo `evidence/zip-checksum-2026-12-23.md` absent; `D:/Github/skills-2026-12-23.zip.sha256` absent (pending I); on-disk zip is earlier E build (`693546` bytes) and docs correctly mark it historical/superseded; no old hash/size claimed current | 0 |

### External-rater-2 finding status

| Finding | Status at HEAD H | Evidence |
|---|---|---|
| Stale current claims in `README.payload.md`, page, projectbrief, master-plan, evidence summaries | **Partially resolved** | Payload/page rating sections/projectbrief/master-plan/summaries updated; but R3-01 stale A/B `summary-only` and "remediation in progress" wording remains in current page/projectbrief/activeContext |
| A/B evidence summary-only / hidden tests + raw outputs missing | **Resolved** | 194 artifacts incl hidden test code, runner, diffs, per-run outputs and lossless gzip JSONL; 193 manifest hashes all match; no secrets; harness sessions preserved |
| Docs detector misses stale claims | **Partially resolved** | New `stale_current_claim_problems` + 6 negative + 4 allowed probes are real and catch old examples, total 319/0; but misses R3-01 and has segment-skip weakness (R3-03) |
| Current 86.5/B rating at `4253dd7` not recorded | **Resolved** | Raw report/prompt/metadata recorded; sha matches; prior 84.0/B and 85/B explicitly historical; arithmetic 86.5; no Grade A claim |
| Zip architecture from E -> final source I + external sidecar | **Resolved as pending design** | Docs consistently state pending review I/final build, stale in-repo checksum removed, old E numbers not current; actual final build/sidecar not yet created (expected) but see R3-02 pending-I wording |
| activeContext/SESSION pointer lag | **Resolved** | activeContext/SESSION/log/master-plan point to commit H and next I; commit H is current; caveat R3-01 line 14 |
| Verify gates / counts | **Resolved** | 319/0, feature 11/11, static 66/66, outcome 7/0/0, sync OK, bank 94/0, installer/payload smoke OK |
| Ledgerly final tree and evidence pack parity | **Resolved** | Clean `43c208c`, clean caches; pack 24/24 + 3/3 + generated skill identical |

### New findings

| ID | Severity | File:line | Issue | Fix |
|---|---|---|---|---|
| R3-01 | **Medium (blocker)** | `pages/skills-pipeline.html:1199` and hidden textarea `:1448`; `memory-bank/projectbrief.md:38`; `memory-bank/activeContext.md:14`; similar residual in `evidence/e2e/ledgerly-summary.md:96` | Current-state docs still say A/B is "summary-only" and (page) "stale current-state docs 正由 round-3 remediation 修正" (being remediated), contradicting the 194 preserved artifacts and commit H integrated fixes; same page line 1195 says artifacts are preserved. This is the exact external-rater-2 stale-current-claims class, so that finding is not fully closed. | Reword current-state lines to "A/B artifacts preserved under `evidence/live/artifacts/`; limits recorded" and "stale current-state docs fixed in commit H"; update the historical summary note similarly if kept as subsequent-result text. |
| R3-02 | **Medium (blocker for final archive truthfulness)** | `RATING.md:11,126`; `RATING-EVIDENCE.md:20`; `memory-bank/activeContext.md:15`; `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/zip-2026-12-23.md:6`; `.../verification.md:7,104,119`; `memory-bank/projectbrief.md:41`; `memory-bank/master-plan.md:22`; `.../plan.md`, `.../risks.md`, `pages/skills-pipeline.html:1195,1444` | If commit I is only this review append (per scope), the final zip built from I will embed docs saying "final build is pending fresh final review at H and review append commit I" / "final zip build is pending review append I". Inside an archive exported from I, its own review append is present, so the archive self-describes as pending its own prerequisite; once built, "will be built" is also stale. This repeats the R2-07 self-description class. | Before exporting final zip from I, update these pending-I/pending-review statements (include the wording update in commit I or reword at H now) to say the archive is built from the frozen final commit with an external sidecar; do not claim old E hash/size. |
| R3-03 | **Low** | `scripts/verify.py:1480-1515` (`CURRENT_HISTORICAL_RE`, `stale_current_claim_problems`) | Detector skips an entire segment if any historical token (including generic `2026-12-22`, `prior`, `old`) appears anywhere in it, and its regex set does not check A/B `summary-only` vs preserved artifacts or "remediation in progress"/pending-review-I wording; hence R3-01 passed docs 69/0. | Tighten historical scope to the claim itself or nearby, add patterns for A/B auditability state and pending-final-review/remediation wording, and add the R3-01/R3-02 strings as negative probes. |

### Round-3 verdict

**blocked** for commit I + final zip + new external rating until R3-01 and R3-02 are fixed (both are small documentation wording fixes; R3-03 is recommended so the detector catches them). After those fixes, the remaining round-3 work is independently verified: full gate **319/0**, feature 11/11, static 66/66, outcome 7/0/0, sync OK, bank 94/0; 194 artifact files manifest/hash-verified with no secrets; 86.5/B raw report/prompt/metadata hash-consistent with historical 84.0/B and 85/B; Ledgerly `43c208c` clean and pack byte-identical; old E zip is not claimed current; final sidecar/zip legitimately pending I. No P0 integrity defect, no fabricated evidence, no parked item claimed verified, and no paid/live calls were made here. Only this appended review section changed; no commit performed.

## Final re-review after round-4 raw-live and Docker fixes

- **Exact HEAD:** `e12f5beba7a49e3b7e48634610d22b484de74aee` (`feat: preserve raw live responses and finalize round-4 evidence`, commit J); clean tree; no caches.
- **Scope:** read-only inspection plus this append. No paid/live calls, no push, no repo/skill/Ledgerly edits, no zip rebuild.
- **Round-4 target:** external-rater-3 findings (raw live responses, harness skill counts, stale-claim adversarial probes, Docker proof, 88.0/B rating record, final-commit zip/sidecar, coherent current docs), `verify.py` 322/0, Ledgerly pack parity.

### Commands and observed results

| Command / check | Observed result | Exit |
|---|---|---:|
| `git rev-parse HEAD`; `git status --porcelain --ignored` | `e12f5beba7a49e3b7e48634610d22b484de74aee`; clean; no caches | 0 |
| `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` | **322 passed, 0 failed** (includes F1-F11) | 0 |
| `verify_feature.py 2026-12-22-mega-improvement` | **11/11 PASS** | 0 |
| `eval_skills.py --static` / `--outcome` | **66/66** / **7 passed, 0 failed, 0 pending** | 0 |
| `sync-skills.py --check` / `validate_memory_bank.py .` | OK (17 skills, 2 sources, 17 overrides, 0 pending); **100 passed, 0 failed** | 0 |
| Temp installer all targets; project; payload; generated `verify-ledgerly` | all exit 0; omp/claude 17 skills + 10 commands, codex/anti 27 dirs; project 17+10 wrappers + 10 raw; payload 17 skills, 10+10 commands, static **48/48**, outcome **7/0/0**, bank **8/0**; generated skill leaves static 48/48 | 0 |
| Raw-live artifact (`evidence/live/raw-live-2026-12-23.jsonl.gz`) | 14,441 B, sha `13c355b91687506e3d365888da02c698ec681b86d5ea32cd63a29d174dbad954`; decompresses to 1,189,482 B sha `02787e...`; **204 records / 68 cases / 3 trials each**; all model `opencode-go/deepseek-v4.1-flash`, `exit_code=0`, `parse_ok=true`, `error=null`; **203 passed, 1 failed** (`implement-pos-en-train` trial 3 choice `none`); 0 secret hits | 0 |
| Rerun result tables | `evals/results-live-2026-12-23-rerun.md` and evidence copy both 8,939 B sha `5acce073...`; 68/68 cases ≥0.5, implement avg **0.92**, other 16 skills 1.00; table choices/rates vs raw JSONL **0 mismatches**; original 204/204 artifact sha `6db28b4a...` preserved unedited | 0 |
| Harness render counts (independent gzip parse) | control: **286** parsed `<skills>` entries out of **362** exact `- ` lines; kit: **294** out of **370** (+8 real skill entries); docs/manifest now state 286/294 out of 362/370 rather than mislabelling total bullets as skills | 0 |
| Artifact manifest re-check | 194 files incl `MANIFEST.md`; 193/193 rows match size + sha256; no missing/unlisted/bad; all 16 `.gz` decompress; manifest sha `dfd6e525...`; no credentials | 0 |
| Rater final record | `raw-report-2026-12-23-final.md` sha `9d79b7e45f3edb96ba641e93655410a4885d7be579bde13f958342da008ce25f` matches metadata; 88.0 arithmetic correct; 86.5/B, 84.0/B and 85/B clearly historical; prompt present; no Grade A/new-J score claim | 0 |
| Adversarial stale probes | exact rater probes now catch: `historical ... but task-level A/B is still parked` → stale True; `remains deferred for future sessions` → True; `parked; multi-model follow-up planned` → True; `The live eval completed; the run never happened` → live True; allowed historical/current probes pass. Close variant `historical note: the live eval was recorded, but it never happened.` → both False (R4-03) | 0 |
| Docker proof (`docker-2026-12-23.md`) | Recorded Docker Desktop 28.4.0, linux/amd64, Debian 13, bash 5.2.37, Python 3.11.14: bash -n 6/6, installer 53/0, verification 50/0, static 66/66, feature help exit 0. Full container `verify.py` failed 2 checks solely because the concurrent rerun result file was missing at that snapshot; disclosed in evidence, not a Docker or current-tree failure. No current doc lists Docker as parked | 0 |
| Ledgerly `43c208c...` | clean; no caches; pack 24/24 plan files + 3/3 docs subset + generated skill byte-identical to final tree; **but stale `plan.md:8` remains** (R4-02) | 0 |
| Zip/sidecar on disk | `D:/Github/skills-2026-12-23.zip` sha **`7b681d0bf9f5757378edb4e2f9da755d5a69d3d1f9fa3df831057138833cbaf8`**, 3,251,954 B; sidecar source **`eb5e88c`** (commit I), timestamps 07:32 (before HEAD J 08:12). Old hash is labelled historical/superseded, **but docs also claim a post-round-4 final archive “is rebuilt” with new sidecar metadata (R4-01)** | 0 |

### External-rater-3 finding status

| Finding | Status at HEAD J | Evidence |
|---|---|---|
| Full live trigger eval had aggregate-only results, no raw responses | **Resolved for rerun** | Official `eval_skills.py --live --raw` support + 204-record raw JSONL, model/harness/choices auditable, 0 parse errors/secrets, table matches raw; original 204/204 aggregate-only preserved historical |
| Harness evidence mislabelled 362/370 bullet lines as skills | **Resolved** | Actual 286/294 parsed `<skills>` entries out of 362/370 exact `- ` lines; docs/manifest/current summaries corrected, +8 kit delta preserved |
| Stale-claim detectors bypassable | **Mostly resolved** | Exact three rater bypass probes plus mixed-live probe now flag; added r3/r4 negative + allowed probes are real; close live variant still bypasses (R4-03 Low) |
| Ledgerly `plan.md` says follow-up re-review pending | **Not resolved** | Ledgerly `plan.md:8` still says “follow-up fresh-context re-review is pending”; pack matches the stale line (R4-02 Low) |
| Docker Linux runtime unproved/parked | **Resolved as recorded** | Docker proof included; parked lists list only macOS/remote CI/live Codex/AntiGravity/manual; disclosed partial container full-verify snapshot limitation |
| Current 88.0/B rating not recorded | **Resolved** | Final raw report/prompt/metadata with matching sha; historical 86.5/B, 84.0/B, 85/B; arithmetic correct; no new rating claimed for J |
| Final-commit zip + sidecar architecture | **Partially resolved / blocker** | Old 7b681d correctly historical and not claimed current; but current docs say final archive “is rebuilt” from the frozen commit after round-4 fixes while disk zip and sidecar are still old `eb5e88c`/`7b681d` (R4-01) |
| Current docs coherent / stale live/A-B/rating/zip claims fixed | **Mostly resolved** | No current A/B summary-only/remediation-in-progress/Docker-parked/old-rating claims remain; residual zip overclaim (R4-01) and Ledgerly stale line (R4-02) |
| Verify/counts/installer/payload | **Resolved** | **322/0**, feature 11/11, static 66/66, outcome 7/0/0, sync OK, bank 100/0, temp installer/payload smoke green |
| Ledgerly final tree/evidence pack clean/matches | **Clean/matches, one Low residual** | HEAD `43c208c`, clean, pack byte-identical; stale plan line R4-02 remains |

### New findings

| ID | Severity | File:line | Issue | Fix |
|---|---|---|---|---|
| R4-01 | **Medium (blocker for ready verdict)** | `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/zip-2026-12-23.md:6`; `RATING.md:145,157`; `memory-bank/activeContext.md:15`; `memory-bank/master-plan.md:22`; `.../verification.md:7,105,121`; `.../risks.md:25,58`; `README`/`HANDOVER` current zip pointers | Docs state the final release archive **is rebuilt** from this frozen final commit after round-4 fixes with exact metadata in the external sidecar. At HEAD J the disk archive and sidecar are still source `eb5e88c` / hash `7b681d...` (timestamps 07:32 vs HEAD J 08:12), so no post-round-4 rebuild/sidecar metadata exists yet. If commit K is the final source, docs in K must describe the K archive truthfully, and sidecar/zip must actually be rebuilt from K. | Either (a) after committing K, rebuild zip from K and update sidecar source/sha/size/entries/parity and ensure the archive's docs match, or (b) reword current docs to say the post-round-4 rebuild is next while avoiding self-refuting pending-K wording in the final archive. Do not claim a rebuilt final archive until the new hash/sidecar exist. |
| R4-02 | **Low** | `D:/Github/skills-e2e-project-2026-12-23/memory-bank/plans/2026-12-23-csv-export/plan.md:8`; copied at `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/e2e/ledgerly-plans/plan.md:8` | Ledgerly plan still says “follow-up fresh-context re-review is pending” although review-fresh/verification/convergence record it completed. This is the external-rater-3 Low finding and is still present; pack parity means both copies match. | Append a correction in Ledgerly plan (or update status) and refresh the e2e pack copy; if Ledgerly stays frozen, record the stale line as a known Low residual in current docs. |
| R4-03 | **Low** | `scripts/verify.py:1444-1557` (`MIXED_STALE_CLAIM_RE`, `stale_current_claim_problems`) | Exact rater adversarial probes now catch correctly, but adjacent phrasing `historical note: the live eval was recorded, but it never happened.` returns False for both `live_claim_problems` and `stale_current_claim_problems`; lexical detector remains bypassable in principle. No current doc is affected. | Add the recorded-but-never variants (`was recorded ... never happened`, `but it never happened`) to live/current negative probes and test them. |

### Round-4 verdict

**blocked** on R4-01 for a clean "ready" verdict: at exact HEAD J the docs claim the post-round-4 final archive is already rebuilt with sidecar metadata, but the archive/sidecar on disk are still `eb5e88c` / `7b681d...`. This is a small finalization/claim reconciliation, not a code or evidence integrity defect: after commit K, rebuild the archive from K, update the external sidecar and any wording that still says otherwise, and verify the archive's 0-diff parity/hash/source commit. R4-02 and R4-03 are Low residuals (Ledgerly stale plan line and one lexical detector bypass). Everything else requested is independently verified: **322/0** verify, feature 11/11, static 66/66, outcome 7/0/0, sync OK, bank 100/0; raw-live rerun **204 records / 68 cases / 203 passed / 0 parse errors / 0 secrets** with table parity and preserved original 204/204; harness counts corrected to **286/294 parsed `<skills>` entries out of 362/370 exact bullet lines**; 194-file artifact manifest 193/193 hash-verified; 88.0/B final report hash/metadata consistent with historical 86.5/84.0/85; Docker proof recorded and no longer parked; Ledgerly tree clean and pack byte-identical. After R4-01 (and optionally R4-02/R4-03), the tree is ready for commit K + final zip + new external rating. No paid/live calls, no push, and no files other than this review append were modified.

## Final re-review after round-5 real-menu/archive fixes

- **Exact HEAD:** `dabdd975b110b2810d5e2be429416d430ba1bce4` (`feat: add real-menu eval and finalize round-5 evidence`, commit L); clean tree; no caches/strays in kit or Ledgerly.
- **Scope:** read-only verification plus this append. No paid/live calls, no push, no repo/skill/Ledgerly edits, no zip rebuild.
- **Round-5 target:** external-rater-4 findings (memory-bank real-menu/manual-only eval gap, manifest hash, stale verification/RATING/harness/Ledgerly plan refs, SESSION archive, 85.5/B verdict record, final archive M/sidecar). The earlier stale explainer page remains a blocker (R5-01).

### Commands and observed results

| Command / check | Observed result | Exit |
|---|---|---:|
| `git rev-parse HEAD`; `git status --porcelain --ignored` | `dabdd975b110b2810d5e2be429416d430ba1bce4`; clean; no caches | 0 |
| `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` | **322 passed, 0 failed** (includes F1-F11) | 0 |
| `verify_feature.py 2026-12-22-mega-improvement` | **11/11 PASS** | 0 |
| `eval_skills.py --static` / `--outcome` | **66/66** / **7 passed, 0 failed, 0 pending** | 0 |
| `sync-skills.py --check` / `validate_memory_bank.py .` | OK (17 skills, 2 sources, 17 overrides, 0 pending pins); **105 passed, 0 failed** | 0 |
| Temp installer/payload smoke | all-target and project-payload installs exit 0; payload 17 skills, 10+10 commands, static **48/48**, outcome **7/0/0**, bank **8/0** | 0 |
| Real-menu raw artifact (`evidence/live/raw-live-realmodel-2026-12-23.jsonl.gz`) | 5,636 B, sha `f252bc7fe592515f25046987c45d2c3ac163bd6cae33e9f3c7388993f31da084`; decompresses to 319,589 B sha `e34c98...`; **96 records / 32 cases / 3 trials each**; all model `opencode-go/deepseek-v4.1-flash`, `exit_code=0`, `parse_ok=true`, `error=null`, `passed=true`; all `menu_mode=real`, `menu_skills` exactly the 8 model-invocable skills; choices only exposed skills/`none`; 0 secret hits | 0 |
| Real-menu results | `evals/results-live-2026-12-23-realmodel.md` and evidence copy 8,970 B sha `82c1ce32...`; 32 evaluated rows + 36 skipped manual-only rows; table choices/rates vs raw JSONL **0 mismatches**; 8 exposed skills = `code-review`, `codebase-design`, `domain-modeling`, `grilling`, `memory-bank-management`, `research`, `tdd`, `writing-for-agents`; 9 manual-only excluded = `grill-with-docs`, `handoff`, `implement`, `implement-spec`, `retro`, `setup-matt-pocock-skills`, `to-spec`, `to-tickets`, `triage` | 0 |
| Manifest re-hash | actual `MANIFEST.md` sha256 **`dfd6e5255c65bb3fd688b6f3519de27ccda82017ed319405bdb63281d2dbe5a6`**; **193** manifest rows + manifest = **194** files; harness/AB docs now cite `dfd6e525...` | 0 |
| Adversarial stale probes | exact/adjacent live contradictions now flag both current+live: `historical note: the live eval was recorded, but it never happened.` → True/True; `The live eval was completed, but it was not run.` → True/True; allowed current 85.5 wording passes; **but current stale 88.0 headline returns False** (R5-02) | 0 |
| SESSION archive | `memory-bank/SESSION.md` = **10 entries** / 32,404 B; `memory-bank/archive/sessions-2026.md` = **11 entries** / 30,182 B; oldest 11 archived, latest 10 kept; validator **105/0** | 0 |
| Rater verdict record | `raw-report-2026-12-23-verdict.md` sha **`dfe44702ef4b7f15cc3a2ccec91d7068a2914c18300e7a3b5bf845a358cadc86`** matches metadata; 85.5 arithmetic correct; 88.0/B, 86.5/B, 84.0/B and 85/B clearly historical; prompt/metadata alongside | 0 |
| Ledgerly `49c3cc0...` | clean, no caches; `check.py` **60 tests OK**; static **48/48**; outcome **7/0/0**; bank **31/0**; pack 24/24 plan files, 3/3 docs subset and generated `verify-ledgerly/SKILL.md` byte-identical; stale plan-pending line fixed with correction appended | 0 |
| Zip/sidecar state | disk zip and sidecar are still source K `ecff964` / sha `5d0355...` (historical/superseded per docs); final archive architecture names review-append **M**; old hash not claimed current, but M archive/sidecar do not exist yet (R5-04 finalization condition) | 0 |
| Explainer page (`pages/skills-pipeline.html`) | **Stale:** title/current sections/hidden textarea still claim **current final rating 88.0/B at `eb5e88c`**, omit real-menu evidence, and cite old results; `stale_current_claim_problems(page)` returns `[]` (R5-01/R5-02) | 0 |

### External-rater-4 finding status

| Finding | Status at HEAD L | Evidence |
|---|---|---|
| 9/17 manual-only skills made synthetic trigger menu unrealistic; real-menu proof needed | **Resolved** | Independent `--real-menu` derives exactly 8 model-invocable/9 manual-only; 32/32 cases ≥0.5, 96/96 trials, 0 parse errors/secrets; raw 96 records/32 cases; results/table parity exact; 36 manual-only skipped; earlier synthetic runs labelled historical |
| Wrong manifest hash `cd62b902...` in harness/AB docs | **Resolved** | Actual sha `dfd6e525...`; 193 rows + manifest = 194 files; harness/AB docs corrected |
| Stale `verification.md` 84.0/deferred and aggregate-only rationale | **Resolved** | Current verification uses 85.5/K verdict and separates historical 84/86.5/88; aggregate-only wording removed from current rationale |
| Stale RATING/harness/Ledgerly plan refs | **Mostly resolved** | RATING points to 85.5/K with prior historical; harness/AB hashes corrected; Ledgerly plan correction at `49c3cc0` and pack parity; **explainer page still stale 88.0 (R5-01)** |
| SESSION threshold/archive compliance | **Resolved** | Oldest 11 archived in `archive/sessions-2026.md`; latest 10 retained; validator 105/0 |
| Current rating 85.5/B at K not recorded | **Resolved in text docs** | Verdict raw/prompt/metadata sha-consistent; RATING/RATING-EVIDENCE/README/HANDOVER/activeContext/bank updated; page still old (R5-01) |
| Final archive from review-append M + external sidecar | **Architecture recorded; final build pending** | Old K `5d0355` clearly historical/not current; docs name M; no M archive/sidecar yet (R5-04) |
| Verify/counts | **Resolved** | 322/0, feature 11/11, static 66/66, outcome 7/0/0, sync OK, bank 105/0, installer/payload smoke green |
| Ledgerly clean/pack parity | **Resolved** | `49c3cc0` clean; 60 tests, static 48/48, outcome 7/0/0, bank 31/0; pack/skill byte-identical; plan stale phrase fixed |

### New findings

| ID | Severity | File:line | Issue | Fix |
|---|---|---|---|---|
| R5-01 | **Medium (blocker)** | `pages/skills-pipeline.html:8`, `:1050`, `:1194-1200`, `:1361-1367`, `:1444-1450` | Shipped explainer page was not updated for the round-5 verdict: it still headlines **current final rating 88.0/B at `eb5e88c`** and old 88 criteria/raw claims in visible HTML, title, table, and hidden textarea. It omits the 85.5/B at `ecff964` current rating and the authoritative 32/32 real-menu eval, contradicting `RATING.md`/`RATING-EVIDENCE.md`/README/activeContext. | Regenerate or update `pages/skills-pipeline.html` from current RATING/evidence: current 85.5/B at `ecff964`; 88.0/B, 86.5/B, 84.0/B, 85/B historical; real-menu 32/32 cases/96/96 trials, 8 exposed/9 manual-only, 36 skipped; current manifest hash `dfd6e525...`; old K zip historical. |
| R5-02 | **Low** | `scripts/verify.py:1518-1528` (`CURRENT_STALE_CLAIM_RE`) | Stale-current-headline detection only recognizes old `84`/`85` values; once 85.5 became current it stops flagging `86.5`/`88.0` current headlines. Probe `Current external final rating headline：88.0／100（B）。` and the actual stale page both return `[]`, so docs passed 76/0 despite R5-01. | Generalize the stale-current-rating probe to any non-current numeric headline/rating (or explicitly include historical 84, 85, 86.5, 88), add the stale page strings/negative probes, and assert explainer page current rating matches `RATING.md`. |
| R5-03 | **Low** | `memory-bank/SESSION.md` final entry (`Status:` line) | Final committed SESSION entry says round-5 was applied in “this uncommitted tree” and “no commit/push”, but HEAD L is a commit containing that entry; status/“no commit” wording is self-contradictory at HEAD. | Append a short correction/status note in the next commit (or have the closure commit state it is committed at L) without rewriting append-only history. |
| R5-04 | **Low (finalization condition)** | `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/zip-2026-12-23.md:6`; `memory-bank/activeContext.md:15`; `RATING.md` zip section; `verification.md:105,121` | Docs describe the final archive as built from review-append commit M with sidecar metadata, while M does not yet exist and the on-disk zip/sidecar are still K (`5d0355...`). Old K is correctly labelled historical and not claimed current, but the final M build must actually occur and update sidecar source/hash/entries/parity before a new rating. | After committing M (including the R5-01 page fix), rebuild zip from M, update external sidecar to source M and new hash/size/entries/parity, verify 0 diffs vs M export, and ensure archive docs describe M accurately; never claim `5d0355...` current. |

### Round-5 verdict

**blocked** for a clean "ready" verdict by **R5-01**: the shipped explainer page still asserts current rating **88.0/B at `eb5e88c`** and omits the 85.5/B at `ecff964` and real-menu evidence. This is a single outdated page regeneration issue, not an evidence-integrity defect. Everything else requested is independently verified: **322/0** verify, feature 11/11, static 66/66, outcome 7/0/0, sync OK, bank 105/0; real-menu raw **96 records / 32 cases / 96 passed / 0 parse errors / 0 secrets** with table parity, 8 exposed vs 9 manual-only, 36 skipped; manifest actual sha **`dfd6e525...`**, 193 rows + manifest = 194 files; SESSION archive 11 old / 10 current and validator 105/0; 85.5/B verdict sha matches metadata with prior 88/86.5/84/85 historical; old K zip `5d0355...` correctly historical and not current; Ledgerly `49c3cc0` clean, 60 tests/48 static/31 bank/pack byte-identical. After updating the page (R5-01), ideally tightening the stale-rating detector/probes (R5-02) and SESSION wording (R5-03), and then committing M, rebuilding zip/sidecar from M (R5-04), the tree is ready for commit M + final zip + new external rating. No paid/live calls, no push, and only this review append changed.

## Final re-review after round-6 provenance/second-model fixes

- **Exact HEAD:** `89c8191babea65f08882502e75081ceeded7f5cc` (commit N; `docs: finalize round-6 evidence and frozen final-tree state`); clean tree; no caches/strays in kit or Ledgerly.
- **Scope:** read-only verification plus this append. No paid/live calls, no push, no repo/skill/Ledgerly edits, no zip rebuild.
- **Round-6 target:** external-rater-5 findings plus post-verdict provenance and second-model real-menu evidence. One blocker found: the round-6 `MANIFEST.md` edit changed the manifest SHA while current docs still cite the old `dfd6e525...` hash (R6-01).

### Commands and observed results

| Command / check | Observed result | Exit |
|---|---|---:|
| `git rev-parse HEAD`; `git status --porcelain --ignored` | `89c8191babea65f08882502e75081ceeded7f5cc`; clean; no caches | 0 |
| `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` | **326 passed, 0 failed** (includes F1-F11) | 0 |
| `verify.py --check docs` / `--check closure` | **80 passed, 0 failed** / **14 passed, 0 failed** | 0 |
| `verify_feature.py 2026-12-22-mega-improvement` | **11/11 PASS** | 0 |
| `eval_skills.py --static` / `--outcome` | **66/66** / **7 passed, 0 failed, 0 pending** | 0 |
| `sync-skills.py --check` / `validate_memory_bank.py .` | OK (17 skills, 2 sources, 17 overrides, 0 pending pins); **111 passed, 0 failed** | 0 |
| Temp installer/payload smoke | all-target and project-payload installs exit 0; payload 17 skills, 10+10 commands, static **48/48**, outcome **7/0/0**, bank **8/0** | 0 |
| Primary real-menu artifacts | `raw-live-realmodel-2026-12-23.jsonl.gz` 5,636 B sha `f252bc7f...`, 96 records / 32 cases / 96 passed, 0 parse errors/secrets, 8 exposed skills; results sha `82c1ce32...` | 0 |
| Second-model real-menu raw (`raw-live-realmodel-copilot-2026-12-23.jsonl.gz`) | 6,540 B sha **`30ca64b5f0d1b7f82f76d65a8d47930f73236eb04c97f410dfa18ca1cf89eb12`**; decompress 324,250 B sha `d0ca420b...`; **96 records / 32 cases / 3 trials each**, model `github-copilot/gpt-4o-mini`, `menu_mode=real`, 8 exposed skills; exit 0/69, exit 1/27; passed 69, failed 27; 0 secret hits; all 27 failures contain `12288` token limit + `model_max_prompt_tokens_exceeded`; no timeouts | 0 |
| Second-model results / parity | `evals/results-live-2026-12-23-realmodel-copilot.md` and evidence copy 8,665 B sha **`8fc4fd06d2d9040ea598a367a6149b9016132a08e431ea297ee09b117475a9ff`**; table choices/rates vs raw **0 mismatches**; 27/32 cases ≥0.5, 69/96 trials, 36 skipped manual-only rows; 5 cases <0.5 ; all 69 completed answers correct | 0 |
| Verdict report + metadata | `raw-report-2026-12-23-final-verdict.md` sha **`59ef7cc8bc36b24e2946874467e650165cd1f1533c14fd30a746380f28acef49`** matches metadata; 87.0/B arithmetic correct; prior 85.5/88.0/86.5/84.0/85 historical; prompt/metadata alongside | 0 |
| Provenance evidence (`provenance-2026-12-23.md`) | Recorded partial independent verification: `mattpocock/skills` pinned commit HTTP 200, 16/16 upstream folder trees + 16/16 SKILL.md bodies match lock online; local 17/17 body hashes match (`sync-skills.py --check` green); `wedsamuel1230/hook` private/404/anonymous-git-auth blocked (1/17 credentialed); no full provenance claim | 0 |
| Harness wording/counts | Docs/manifest now state **286/294** parsed `<skills>` entries, **362/370** rendered `- ` listing bullet lines excluding 3 preamble bullets, total **365/373**; independently re-counted in prior check; current manifest rows still use ambiguous `total 365/373` on both control and kit rows (R6-02) | 0 |
| **Artifact manifest hash** | Actual `MANIFEST.md` sha256 is **`f28a4bf2853f167b6a90263c5bfdb9dc1e1e6bcc108121951426e52cc251f322`** (changed by round-6 F-07 edit); 193/193 listed rows still match size+SHA, 194 files incl manifest, no missing/bad rows; **current docs still cite old `dfd6e525...` (R6-01)** | 0 |
| SESSION archive | `memory-bank/SESSION.md` 12 entries / 40,622 B; `memory-bank/archive/sessions-2026.md` 11 entries / 30,182 B; validator **111/0**; no stale-threshold issue | 0 |
| Stale detector probes | old 88.0/85.5 current headlines and `本輪 ... 88.0/B` now flag True; current 87.0/B and historical rows flag False; page `stale_current_claim_problems(page)` returns `[]` and page now shows 87.0/B at M, real-menu, copilot, 8 exposed/9 manual-only (R5-01/R5-02 resolved) | 0 |
| Ledgerly `49c3cc0...` | clean, no caches; `check.py` **60 tests OK**; static **48/48**; outcome **7/0/0**; bank **31/0**; pack 24/24 plan files + 3/3 docs subset + generated `verify-ledgerly/SKILL.md` byte-identical | 0 |
| Zip/sidecar state | on-disk zip and sidecar are M source `45fe1bc` / sha **`ee79d925...`**, 3,343,790 B, 475 files; M labelled historical/superseded in docs; final post-round-6 archive from O not built yet (R6-04) | 0 |

### External-rater-5 / round-6 finding status

| Finding | Status at HEAD N | Evidence |
|---|---|---|
| Current 87.0/B at M recorded with prior historical | **Resolved** | Final verdict raw report sha matches metadata; RATING/RATING-EVIDENCE/activeContext/page/README/bank agree 87.0/B at M; prior 85.5/88/86.5/84/85 labeled historical |
| F-07 harness count wording | **Mostly resolved** | Counts independently verified: 286/294 `<skills>`, 362/370 listing bullets excluding 3 preamble, total 365/373; residual per-row `365/373` wording (R6-02) and manifest edit caused hash drift (R6-01) |
| F-08 snapshot vs release date | **Resolved** | README/HANDOVER/MANIFEST/NOTICE label upstream snapshot 2026-12-22 vs release/validation 2026-12-23 |
| F-01 final fresh-review state / neutral pointers | **Resolved** | Docs record L blocked R5-01/R5-04, M fixed them, no stale pending-M/commit refs; next step post-round-6 tree + external rating; M is labeled frozen snapshot for 87.0/B |
| Provenance evidence integrated partial/honest | **Partially resolved** | New provenance doc and README/HANDOVER/RATING/RATING-EVIDENCE/verification/bank integrate 16/17 online + 1/17 blocked + local 17/17; **risks.md:22 R15 is stale offline wording (R6-03)** |
| Second-model real-menu artifacts | **Resolved** | Raw 96 records/32 cases, 27/32 cases, 69/96 passed, 27 token-limit failures, all 69 completed correct, 0 secrets, table parity 0; only 5 cases below 0.5; docs honest provider-limited lower bound |
| Primary real-menu / raw rerun / original synthetic preserved | **Resolved** | Primary real-menu 32/32/96/96 and hashes intact; raw rerun 203/204 documented/unchanged; original 204/204 historical preserved |
| Docs/current claims coherent | **Blocker R6-01** | Current docs still cite old manifest hash `dfd6e525...` after manifest changed to `f28a4bf...`; plus risks provenance wording (R6-03), F-10 label ambiguity (R6-05) |
| Verify/counts | **Resolved** | 326/0, docs 80/0, closure 14/0, feature 11/11, static 66/66, outcome 7/0/0, sync OK, bank 111/0, installer/payload smoke green |
| Ledgerly clean/pack parity | **Resolved** | `49c3cc0` clean, 60 tests, static 48/48, outcome 7/0/0, bank 31/0, pack/skill byte-identical |
| Final archive/sidecar architecture | **Conditional** | Old M archive `ee79d925...` historical/not current; final post-round-6 archive must be rebuilt from O and sidecar updated (R6-04) |

### New findings

| ID | Severity | File:line | Issue | Fix |
|---|---|---|---|---|
| R6-01 | **Medium (blocker)** | Actual: `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/live/artifacts/MANIFEST.md` (`f28a4bf...`); stale current citations: `RATING.md:69`, `RATING-EVIDENCE.md:34,65`, `README.payload.md:63`, `HANDOVER.md:113`, `memory-bank/activeContext.md:14`, `.../plan.md:22`, `.../verification.md:22`, `.../evidence/live/harness-2026-12-23.md:189`, `.../ab-2026-12-23.md:233`, `pages/skills-pipeline.html:1210,1462` | Round-6 F-07 wording edit changed `MANIFEST.md` from sha `dfd6e5255c65bb3fd688b6f3519de27ccda82017ed319405bdb63281d2dbe5a6` to **`f28a4bf2853f167b6a90263c5bfdb9dc1e1e6bcc108121951426e52cc251f322`**. All 193 listed rows still verify and 194 files are present (so artifact data is intact), but current docs/evidence/page still present `dfd6e525...` as the current manifest hash, repeating the exact stale-hash class found earlier. Raw reports and old review appends mentioning `dfd6` are historical and should remain untouched. | Update every current citation to `f28a4bf...` (or state `dfd6` was the M-time hash) and add a verifier check hashing `MANIFEST.md` and comparing cited digests. If R6-02 wording is also edited, re-hash after that final edit and update once. |
| R6-02 | **Low** | `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/live/harness-2026-12-23.md:37-44`; `.../evidence/live/artifacts/MANIFEST.md:63-64` | Both control and kit rows say `(total 365/373)`; per-row totals are control 365 and kit 373 (pair 365/373). The F-07 edit also caused the manifest hash drift. | Write `total 365` for control and `total 373` for kit (or explicitly say `pair 365/373`), then re-hash `MANIFEST.md` and update R6-01 citations. |
| R6-03 | **Low** | `memory-bank/plans/2026-12-23-real-project-a-grade/risks.md:22` | Risk R15 still says “Provenance offline/self-referential” and “upstream live provenance unavailable offline”; this is stale after `evidence/provenance-2026-12-23.md` records 16/17 online verification of `mattpocock/skills` (16/16 trees+bodies) with only `wedsamuel1230/hook` 1/17 credential-blocked. | Update R15 to partial independent provenance: 16/17 online-verified, 1/17 private/auth-blocked, local 17/17 body hashes match, no full claim. |
| R6-04 | **Low (finalization condition)** | `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/zip-2026-12-23.md:4-6`; `memory-bank/activeContext.md:15`; `RATING.md:66`; `verification.md:27,37,49` | Docs say final archive is built from the final post-round-6 frozen commit tree with external sidecar, while the on-disk archive/sidecar remain M (`ee79d925...`), which is correctly labelled historical/superseded. Commit O (this review append) does not yet exist and final archive/sidecar must be rebuilt from O. | After committing O (with R6-01/02 fixes), rebuild zip from O, update sidecar source O/hash/size/entries/parity, verify 0 parity diffs vs O export, and ensure no old M hash is claimed current. |
| R6-05 | **Low** | `pages/skills-pipeline.html:1454-1455`; `RATING.md:55-59` | Dual assessment-row/commit lettering still confuses K/L: page table row `K` is `eb5e88c` (88.0) and row `L` is `# 2026-12-23 frozen tree K (ecff964; historical) | 85.5`, while prose says 85.5/B `(K ecff964)`; RATING adds a disclaimer but keeps both row and commit letters overlapping. This is a labeling ambiguity, not a score error. | Use unambiguous row labels (e.g. dates or R1/R2) or always spell “commit K `ecff964`” and “rating row L”; apply consistently in page and RATING. |

### Round-6 verdict

**blocked** on **R6-01** for a clean ready verdict: the round-6 manifest edit changed the actual file hash to **`f28a4bf...`**, but current docs, evidence, page, harness/AB links still claim **`dfd6e525...`** is current. Artifact rows are intact (193/193 verify, 194 files), so this is a hash-reference drift/blocker, not corrupted evidence. Everything else requested is independently verified: verify **326/0**, docs **80/0**, closure **14/0**, feature **11/11**, static **66/66**, outcome **7/0/0**, sync OK, bank **111/0**; second-model real-menu raw **96 records / 32 cases / 27/32 cases / 69/96 trials**, 27 token-limit failures, 69/69 completed correct, 0 secrets, table parity 0; primary real-menu 32/32/96/96 intact; original/raw rerun documented historical; verdict report sha matches metadata, 87.0/B arithmetic correct; 16/17 online provenance documented with hook 1/17 honestly blocked; page updated to 87.0 and stale 88/85.5 probes fixed; SESSION 12 current/11 archived, validator 111/0; Ledgerly `49c3cc0` clean, 60 tests/static 48/48/outcome 7/0/0/bank 31/0, pack byte-identical; old M archive correctly historical/not current. After fixing R6-01 (and ideally R6-02/R6-03/R6-05), committing O, and rebuilding zip/sidecar from O (R6-04), the tree is ready for commit O + final archive + new external rating. No paid/live calls, no push, and only this review append changed.

## Final re-review after round-6 hash/wording fixes

- **Exact HEAD:** `afcdf680601e9c5e11f32848a256b708d4dfe08b` (commit O; `docs: finalize round-6 provenance and evidence fixes`); clean tree; no caches/strays in kit or Ledgerly.
- **Scope:** read-only verification plus this append. No paid/live calls, no push, no repo/skill/Ledgerly edits, no archive rebuild.
- **Round-7 target:** R6-01 manifest hash references, R6-02 harness wording, R6-03 provenance risk, R6-04 neutral final archive architecture, R6-05 label collision, current 87.0/B verdict consistency, and no stale pending/old-hash claims.

### Commands and observed results

| Command / check | Observed result | Exit |
|---|---|---:|
| `git rev-parse HEAD`; `git status --porcelain --ignored` | `afcdf680601e9c5e11f32848a256b708d4dfe08b`; clean; no caches | 0 |
| `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` | **330 passed, 0 failed** (includes F1-F11) | 0 |
| `verify.py --check docs` / `--check closure` / `--check mechanisms` | **84 passed, 0 failed** / **14 passed, 0 failed** / **41 passed, 0 failed** | 0 |
| `verify_feature.py 2026-12-22-mega-improvement` | **11/11 PASS** | 0 |
| `eval_skills.py --static` / `--outcome` | **66/66** / **7 passed, 0 failed, 0 pending** | 0 |
| `sync-skills.py --check` / `validate_memory_bank.py .` | OK (17 skills, 2 sources, 17 overrides, 0 pending pins); **111 passed, 0 failed** | 0 |
| Manifest actual hash/rows | actual `MANIFEST.md` sha256 **`bdb2714ff05217f6b7c085598d661bbe91acec910b9d4850e0d7d225f3da35a9`**; **193/193** listed rows match size+SHA; **194** files incl manifest; no missing/bad rows | 0 |
| Manifest hash references | current docs/evidence/page/harness/AB (`RATING.md:69`, `RATING-EVIDENCE.md:34,65`, `README.payload.md:63`, `HANDOVER.md:113`, `activeContext.md:14`, `plan.md:22`, `verification.md:22`, `harness:189`, `ab:233`, `page:1210,1462`) all cite `bdb2714f...`; old `dfd6e525`/`f28a4bf`/`cd62b902` appear only in historical raw reports/review history, not current docs | 0 |
| Harness wording | Harness doc and manifest rows now distinguish **286/294** parsed `<skills>` entries, **362/370** listing `- ` bullets excluding 3 preamble bullets, control total **365** and kit total **373**; no ambiguous `total 365/373` pair remains | 0 |
| Provenance risk/docs | `risks.md:22` R15 updated to partial independent provenance (16/17 online-verified, hook 1/17 private/auth-blocked, local 17/17 match); provenance doc present; no stale “offline/self-referential” current claim | 0 |
| Labels/page/stale probes | Page table now uses score labels `88.0/B`, `85.5/B`, `87.0/B` with commits/dates; RATING historical table identifies rows by score/date/commit; `stale_current_claim_problems(page)` returns `[]`; old current 85.5/86.5/88.0 probes return True, current 87.0 returns False; live recorded-but-never probes True | 0 |
| Raw/evidence artifacts | Round-6 raw primary (`f252bc7f...`), copilot (`30ca64b5...`), results (`8fc4fd06...`/`82c1ce32...`), and verdict report (`59ef7cc8...`) unchanged from round-6 verification and still match docs; manifest rows cover 193 verified artifacts | 0 |
| Archive state | disk zip/sidecar remain M source `45fe1bc` / sha `ee79d925...` (3,343,790 B, 475 files); M is labelled historical/superseded and old hash is not claimed current; final post-round-6 archive must be built from commit P after this append (R7-02 condition) | 0 |
| Ledgerly `49c3cc0...` | clean, no caches; `check.py` **60 tests OK**; static **48/48**; outcome **7/0/0**; bank **31/0**; pack 24/24 plan files + 3/3 docs subset + generated `verify-ledgerly/SKILL.md` byte-identical | 0 |

### R6 finding closure

| Finding | Status at HEAD O | Evidence |
|---|---|---|
| R6-01 manifest hash drift | **Resolved** | actual hash `bdb2714f...`; 193/193 rows valid, 194 files; all current docs/page/harness/AB refs updated to `bdb2714f...`; old hashes only in historical raw reports/review appends |
| R6-02 `365/373` pair wording | **Resolved** | harness control/kit rows and manifest rows now give control 365 / kit 373 separately (pair 365/373 documented consistently) |
| R6-03 provenance risk stale | **Resolved** | `risks.md:22` R15 now partial independent provenance (16/17 online, 1/17 blocked, local 17/17) |
| R6-04 archive architecture | **Resolved as neutral architecture** | docs name final post-round-6 frozen tree + external sidecar; old M `ee79d925...` and K `5d0355...` labelled historical/superseded; no old hash claimed current; final archive from P is the planned finalization step |
| R6-05 K/L label collision | **Resolved** | page table uses `88.0/B`/`85.5/B`/`87.0/B` score labels; RATING identifies rows by score/date/commit and distinguishes commit letters |
| Current 87.0/B at M / prior historical | **Resolved** | RATING/RATING-EVIDENCE/README/HANDOVER/page/bank agree 87.0/B at M `45fe1bc`; prior 85.5/88.0/86.5/84.0/85 historical; raw report sha matches metadata |
| F-01/F-07/F-08/F-05-second-model from rater-5 | **Resolved/retained** | L blocked/M fixed pointers neutral; F-07/F-08 wording fixed; provenance and second-model artifacts integrated with honest limits; no stale pending-M or old-hash claims in current docs |

### New findings

| ID | Severity | File:line | Issue | Fix |
|---|---|---|---|---|
| R7-01 | **Low (optional guardrail)** | `scripts/verify.py` | Current manifest hash references are all correct and actual rows verify, but the verifier still has no automated check that binds the current `MANIFEST.md` digest to its citations; this exact drift occurred twice (f28a4bf, then bdb2714f). | Add a docs/closure check hashing `evidence/live/artifacts/MANIFEST.md`, asserting current docs cite that digest, while allowing historical raw reports/review appends to cite older hashes; add a mutation probe. |
| R7-02 | **Low (finalization condition)** | `evidence/zip-2026-12-23.md`; `D:/Github/skills-2026-12-23.zip.sha256` | On-disk archive/sidecar are still M `ee79d925...` (labelled historical), and the final post-round-6 archive from commit P does not exist yet. | After committing P (this review append), rebuild archive from P, update external sidecar source P/hash/size/entries/parity, verify 0 diffs vs P export; keep M/K hashes historical only. |

### Round-7 verdict

**ready for commit P + final archive + new external rating** — no blockers remain at exact HEAD `afcdf680601e9c5e11f32848a256b708d4dfe08b`. All R6 blockers and loose ends are resolved: manifest actual/current refs are `bdb2714f...` with 193/193 rows valid and 194 files; R6-02 wording, R6-03 risk, R6-04 neutral archive wording, and R6-05 labels are fixed; current 87.0/B at M is consistently recorded with historical prior ratings; provenance partial (16/17 online, 1/17 blocked) and second-model real-menu artifacts are integrated with honest limits; stale-claim probes reject old 84/85.5/86.5/88 current claims and accept current 87.0; page has no stale hits; full gates are **330/0**, docs **84/0**, closure **14/0**, mechanisms **41/0**, feature **11/11**, static **66/66**, outcome **7/0/0**, sync OK, bank **111/0**; Ledgerly `49c3cc0` is clean with 60 tests/static 48/48/outcome 7/0/0/bank 31/0 and byte-identical pack. Before publishing the new external rating, execute the planned finalization: commit P, rebuild the archive from P with updated external sidecar (M `ee79d925...` remains historical), and optionally add the R7-01 manifest-hash guardrail. No paid/live calls, no push, and only this review append changed.

## Final re-review after round-7 context/GLM/implement-spec fixes

- **Exact HEAD:** `4c2653425c11e014614894f567cda9e38860e4c2` (commit Q; `feat: trim context docs and add GLM/implement-spec evidence`); clean tree; no caches/strays in kit or Ledgerly.
- **Scope:** read-only verification plus this append. No paid/live calls, no push, no repo/skill/Ledgerly edits, no archive rebuild.
- **Round-8 target:** round-7 docs/context trim, rater-6 85.0/B verdict at P, F-01 stale counts, F-02 upstream divergence, GLM-5.4 real-menu, implement-spec evidence, manifest hash, stale/current claims, and final archive state.

### Commands and observed results

| Command / check | Observed result | Exit |
|---|---|---:|
| `git rev-parse HEAD`; `git status --porcelain --ignored` | `4c2653425c11e014614894f567cda9e38860e4c2`; clean; no caches | 0 |
| `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` | **342 passed, 0 failed** (includes F1-F11) | 0 |
| `verify.py --check docs` / `--check closure` / `--check context` | **96 passed, 0 failed** / **14 passed, 0 failed** / **14 passed, 0 failed** | 0 |
| `verify_feature.py 2026-12-22-mega-improvement` | **11/11 PASS** | 0 |
| `eval_skills.py --static` / `--outcome` | **66/66** / **7 passed, 0 failed, 0 pending** | 0 |
| `sync-skills.py --check` / `validate_memory_bank.py .` | OK (17 skills, 2 sources, 17 overrides, 0 pending pins); **118 passed, 0 failed** | 0 |
| Current verdict record | `raw-report-2026-12-23-verdict-final.md` sha256 **`86e5558647903d28f4babacaa84b2920437242e76e01409bfecf8089c39d0d84`** matches metadata; session `external-rater-6`, P `aa19cf3`, 85.0/100 B, criteria arithmetic correct; prior 87.0/85.5/88.0/86.5/84.0/85 historical | 0 |
| Manifest actual/rows | actual `MANIFEST.md` sha256 **`bdb2714ff05217f6b7c085598d661bbe91acec910b9d4850e0d7d225f3da35a9`**; **193/193** rows match size+SHA; **194** files incl manifest; no missing/bad rows | 0 |
| Manifest citations | current docs/evidence/page cite `bdb2714f...`; old `dfd6e525`/`f28a4bf`/`cd62b902` remain only in historical raw reports/review appends, not current docs | 0 |
| GLM-5.4 real-menu raw (`raw-live-realmodel-glm-5.4-2026-12-23.jsonl.gz`) | 5,628 B sha **`9ec913428e115244f8fcc87a77b4f27dfcf47f309e55b818847be7fd45f35ed5`**; raw 317,236 B sha **`d358b677cf574b5927a1df806fd4dcd83e320a65fe269ed37199180f53fa35a2`**; **96 records / 32 cases ×3**, model `opencode-go/glm-5.4`, `menu_mode=real`, 8 exposed skills; exit0 96, parse_ok 96, error null 96, **passed 95**, one failure `memory-bank-management-neg-en-train` trial 3 (choice `memory-bank-management`); 0 secret hits | 0 |
| GLM results/table parity | `evals/results-live-2026-12-23-realmodel-glm-5.4.md` and evidence copy 8,934 B sha **`13d6405a2f72191a6485e0e480f59d40fb14bb74e05d1f36919a63327be9a78b`**; 32 evaluated + 36 skipped rows; table choices/rates vs raw **0 mismatches**; per-skill `memory-bank-management` **0.92**, other 7 **1.00**; docs correctly say 95/96, not 96/96 | 0 |
| Docs/context trim | `activeContext.md` **25 lines / 2,012 B** (text chars 1,998); `SESSION.md` 13 entries / 44,839 B; `archive/sessions-2026.md` 11 entries / 30,182 B; `SESSION-INDEX.md` 6,403 B / 44 lines with 13 current +11 archived; README 10,985 B / 113 lines; RATING 8,019 B / 60 lines; RATING-EVIDENCE 7,845 B / 40; HANDOVER 9,949 B / 121; `docs/{rating-history,evidence-history}.md` present; verify 168,331 B / 4,315 lines. Docs-trim table bytes are stale (R8-01), while functional trim holds | 0 |
| Stale/current probes | current 85.0/B at P passes; old current 87.0/88.0/85.5/86.5/84/85 headline probes flag True; `Historical record: 87.0/B at M` passes; no stale hits in current docs/page; old `current verify 326/0, docs 80/0` and `currently green (326 passed...)` flag via `current_count_claim_problems`; current docs contain no hard-coded current counts | 0 |
| F-02 docs | `NOTICE.md` and `README.md` document `memory-bank-management` `uv run scripts/...` + missing `templates.obsidian/`, verbatim-copy/no-auto-run/stdlib policy, and 16/17 online vs 1/17 hook blocked provenance; docs check passes | 0 |
| Implement-spec evidence | `evidence/implement-spec-2026-12-23.md` present and consistent with temp root `C:/Users/samue/AppData/Local/Temp/implement-spec-exercise-2026-12-23-a`: session JSONL sha256 values match (`914054e6...`, `790bc7e1...`); final unittest **44 tests OK**; contract **46/46**; `final-check.txt` all checks passed; temp repo log `00f5b77` merge chain; explicitly temp-clone/not production and skipped tracker/PR/code-review; temp artifacts exist locally but are not copied into the repo (documented limit) | 0 |
| Ledgerly `49c3cc0...` | clean, no caches; check/static/outcome/bank previously verified and unchanged; pack 24/24 plan files + 3/3 docs subset + generated `verify-ledgerly/SKILL.md` byte-identical (only target has extra docs not in pack) | 0 |
| Archive/sidecar | disk zip/sidecar are P source `aa19cf3`, sha **`9b3a8bc410c3a73a05bcaa63cf68a517f3b38fbcf2dca84a995eabe368d77a0a`**, 3,345,140 B, 483 files, 19 `SKILL.md`, P inspected by rater-6; docs correctly label P as rated/inspected, M/K historical, and give next-archive build rules; final post-round-7 archive from R not yet built (R8-02) | 0 |

### Rater-6 / round-7 finding status

| Finding | Status at HEAD Q | Evidence |
|---|---|---|
| Current 85.0/B at P recorded with prompt/metadata/raw sha and prior historical | **Resolved** | Verdict-final raw sha `86e55586...` matches metadata; RATING/RATING-EVIDENCE/activeContext/page/README/HANDOVER/history agree 85.0/B at P `aa19cf3`; prior 87/85.5/88/86.5/84/85 historical; no A claim |
| F-01 stale current counts replaced/count check | **Resolved** | New `current_count_claim_problems` + negative/allowed probes flag old `current verify 326/0`/`currently green (326 passed...)`; current docs have no hard-coded current counts; plan/verification point to runtime output/history labels; docs 96/0 |
| F-02 upstream memory-bank-management divergence | **Resolved** | NOTICE and README document `uv run scripts/...`, missing `templates.obsidian/`, verbatim copy, never auto-run, stdlib-only, and 16/17 vs 1/17 provenance; checks pass |
| GLM-5.4 real-menu artifacts integrated | **Resolved** | Raw gzip/result hashes match docs; 96 records/32 cases/3 trials, 32/32 cases ≥0.5, 95/96 trials, one false-positive negative, 0 errors/parse/timeouts/secrets, table parity 0; docs/README/active/SESSION-INDEX/bank all cite 95/96 and false-positive; detector flags GLM 96/96 overclaim |
| Implement-spec exercise evidence | **Resolved with documented temp-only limit** | Evidence note present; temp root exists and session hashes/results/contract/check match; 44 tests/46-46 contract; not production Ledgerly; tracker/PR/code-review skipped; artifacts not copied into repo (limit stated) |
| Manifest hash current | **Resolved** | Actual `bdb2714f...`, 193/193 rows valid, 194 files; all current refs cite `bdb`; old hashes only historical |
| Docs/current claims coherent; no stale 87/88/85.5 pending/old zip claims | **Mostly resolved; Low metric table stale (R8-01)** | Stale/count probes pass; page 85.0/P; archive P inspected with next-build rules; docs-trim table metrics stale by a few bytes and says 12 current vs actual 13 |
| Verify counts / Ledgerly pack parity | **Resolved** | 342/0, docs 96/0, closure 14/0, context 14/0, feature 11/11, static 66/66, outcome 7/0/0, sync OK, bank 118/0; Ledgerly `49c3cc0` clean and pack 24/24 + 3/3 + skill byte-identical |

### New findings

| ID | Severity | File:line | Issue | Fix |
|---|---|---|---|---|
| R8-01 | **Low (metrics note stale; non-blocking)** | `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/docs-trim-2026-12-23.md:10,19-26` | The trim metrics table was captured before final round-7 edits: actual committed/worktree sizes are `activeContext.md` **2,012 B** / 25 lines (claimed 1,993 B), `SESSION.md` **44,839 B** (claimed 44,841), `README.md` **10,985 B** (claimed 10,960), `RATING.md` **8,019 B** (claimed 7,990), `RATING-EVIDENCE.md` **7,845 B** (claimed 7,795), `HANDOVER.md` **9,949 B** (claimed 9,915); `verify.py` 168,331 B / 4,315 lines matches. Line 10 says `SESSION-INDEX` has 12 current entries while actual/line 21/validator are **13 current + 11 archived**. ActiveContext is still 25 lines and below 2 KiB (2,012 < 2,048), so the trim goal holds; the exact table is stale. | Update docs-trim table/line 10 (or label the table as a pre-final measurement) to the actual byte sizes and 13 current +11 archived; no functional/code change needed. |
| R8-02 | **Low (finalization condition)** | `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/zip-2026-12-23.md`; `D:/Github/skills-2026-12-23.zip.sha256` | Disk archive/sidecar remain P `aa19cf3` / sha `9b3a8bc4...` (P inspected by rater-6); docs correctly label P as rated/inspected and describe next-archive build rules, while the final post-round-7 archive from commit R does not exist yet. | After committing R (this review append), rebuild archive from R, update external sidecar source R/hash/size/entries/parity, verify 0 diffs vs R export and 19 `SKILL.md`; keep P/M/K/88-rater hashes historical only. |

### Round-8 verdict

**ready for commit R + final archive + new external rating** — no blockers remain at exact HEAD `4c2653425c11e014614894f567cda9e38860e4c2`. All substantive round-7/rater-6 fixes are independently verified: **342/0** verify, docs **96/0**, closure **14/0**, context **14/0**, feature **11/11**, static **66/66**, outcome **7/0/0**, sync OK, bank **118/0**; 85.0/B at P is consistently recorded with matching verdict-final sha and prior historical ratings; page/labels/history/docs are current; manifest actual/citations are `bdb2714f...` with 193/193 rows and 194 files; GLM-5.4 raw/result hashes and **95/96 + one false-positive** table parity are exact; implement-spec temp evidence hashes/results match with production limits stated; F-01/F-02 fixes pass; manifest/context/stale probes pass; Ledgerly `49c3cc0` is clean with byte-identical pack. Only Low R8-01 (docs-trim metric table) remains as an optional accuracy cleanup. Before publishing the new external rating, commit R, rebuild the final archive/sidecar from R (R8-02; P archive remains the rater-6 inspected historical/rated artifact), and optionally correct the docs-trim metrics. No paid/live calls, no push, and only this review append changed.

## Final re-review after round-8 archive/README/skill-following fixes

- **Exact HEAD:** `fd69f3e28a57ed8936d563f09459c722ea4d1ab6` (commit S; `feat: finalize skill-following and rater-7 evidence`); clean tree; no caches/strays in kit or Ledgerly.
- **Scope:** read-only verification plus this append. No paid/live calls, no push, no repo/skill/Ledgerly edits, no archive rebuild.
- **Round-9 target:** rater-7 F-01 archive-doc drift, F-02 README target table, current 87.0/B at R verdict, stale-current rating detection, skill-following A/B artifacts, and final archive state.

### Commands and observed results

| Command / check | Observed result | Exit |
|---|---|---:|
| `git rev-parse HEAD`; `git status --porcelain --ignored` | `fd69f3e28a57ed8936d563f09459c722ea4d1ab6`; clean; no caches | 0 |
| `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` | **356 passed, 0 failed** (includes F1-F11) | 0 |
| `verify.py --check docs` / `--check closure` / `--check context` / `--check mechanisms` | **109/0** / **14/0** / **14/0** / **41/0** | 0 |
| `verify_feature.py 2026-12-22-mega-improvement` | **11/11 PASS** | 0 |
| `eval_skills.py --static` / `--outcome` | **66/66** / **7 passed, 0 failed, 0 pending** | 0 |
| `sync-skills.py --check` / `validate_memory_bank.py .` | OK (17 skills, 2 sources, 17 overrides, 0 pending pins); **130 passed, 0 failed** | 0 |
| Current verdict record | `raw-report-2026-12-23-final-verdict-2.md` sha256 **`38046bd8e51cf4da28d458165b109503505220a03e34765854bd0a8a8b95d59f`** matches metadata; session `external-rater-7`, R `cd6f05b`, 87.0/100 B, criteria arithmetic correct; prior 85.0/P, 87.0/M, 85.5/K, 88.0/86.5/84.0/85 historical | 0 |
| Manifest actual/rows | actual `MANIFEST.md` sha256 **`bdb2714ff05217f6b7c085598d661bbe91acec910b9d4850e0d7d225f3da35a9`**; **193/193** rows match size+SHA; **194** files incl manifest; no missing/bad rows; current docs cite `bdb2714f...` | 0 |
| Stale/current probes | current 87.0/B at R passes; old current 85.0/P, 87.0/M, 85.5/K and 88 sibling headline probes flag True; `Historical record: 87.0/B at M` passes; no stale-current hits in RATING/RATING-EVIDENCE/README/HANDOVER/page/activeContext/plan/verification/risks/history docs | 0 |
| README target fix | README row now separates standalone `--target project` (`.agents/commands/` only) from `--payload` (`.opencode/commands/` + `.agents/commands/`); independent temp smoke: standalone `.agents/commands` **10**, `.opencode/commands` **0**, 27 skill dirs; matches docs and verifier probe | 0 |
| Skill-following artifacts | 89 files / **1,449,941 B** under `evidence/live/skill-following/`; report sha **`6c53253c...`**, prereg `6f228664...`, prompt `11871df7...`, grader `c5090f38...`, runner `39d7b044...`, results `4222189e...`; six session gzip hashes match reported prefixes; all 6 exit 0 and before/after manifests unchanged; results.json overall **0/3 vs 0/3** (null, 0 lift), subchecks kit 3/3 vs control 0/3 on ≥4 questions and recommendation blocks, skill reads kit `grilling` 3/3 vs control `grill-me` 3/3; no secret hits | 0 |
| Docs-trim metrics | Current table sizes match actual committed bytes/lines: activeContext **3,832/27**, SESSION **51,450/312**, SESSION-INDEX **7,465/46**, README **12,399/115**, README.payload 9,113/63, RATING 8,522/60, RATING-EVIDENCE 8,527/42, HANDOVER 11,430/123, projectbrief 7,251/51, master-plan 5,815/41, plan 7,537/34, tickets 8,268/34, risks 7,208/34, verification 14,620/56, zip 1,490/7, verify.py 180,302/4,564, page 205,083/3,624, log 48,873/419, evidence-history 12,550/67, rating-history 5,317/46 | 0 |
| Ledgerly `49c3cc0...` | clean, no caches; pack 24/24 plan files + 3/3 docs subset + generated `verify-ledgerly/SKILL.md` byte-identical (only target has extra docs not in pack) | 0 |
| Archive/sidecar | on-disk zip/sidecar are R source `cd6f05b`, sha **`222a1404ba8dba388ad667b78bcc77b65f3b86160b04c42ab1df84c4a1ddc8ac`**, 3,391,917 B, 495 files, 19 `SKILL.md`, inspected by rater-7; current docs use generic final-frozen-tree + external-sidecar wording and contain no concrete current-archive numbers (only P historical in `docs/rating-history.md`); final archive from commit T is not built yet (R9-02) | 0 |

### Rater-7 / round-8 finding status

| Finding | Status at HEAD S | Evidence |
|---|---|---|
| Current 87.0/B at R recorded with prompt/metadata/raw sha and prior historical | **Resolved** | Verdict-final-2 raw sha `38046bd8...` matches metadata; RATING/RATING-EVIDENCE/activeContext/page/README/HANDOVER/history agree 87.0/B at R `cd6f05b`; prior 85/P, 87/M, 85.5/K etc historical; no Grade A claim |
| F-01 stale internal archive docs vs rebuilt R archive | **Resolved** | Current docs/zip evidence use generic final-tree + external sidecar wording; concrete P archive only historical in `docs/rating-history.md`; verifier stale-archive probes reject P/R current numbers and allow generic wording; R archive matches sidecar |
| F-02 README project-target command table conflation | **Resolved** | README row now distinguishes standalone `.agents/commands/` vs `--payload` `.opencode/commands/`; temp smoke confirms; verifier project-row probe passes |
| F-03 verify.py lexical/regex monolith | **Acknowledged residual** | Remains ~4.3k lines/180 KB; no false claim; verifier itself passes 356/0 |
| F-04 partial provenance (16/17 online, hook blocked) | **Acknowledged honest limit** | Provenance docs/README/NOTICE state 16/17 online, 1/17 blocked; local 17/17 lock body match; no full claim |
| F-05 implement-spec temp-only evidence | **Acknowledged honest limit** | Temp evidence exists and hashes match; repo note states temp-only/not production/skipped steps; no overclaim |
| F-06 eval realism ceiling | **Improved + honestly bounded** | GLM/DeepSeek real-menu 32/32 cases; skill-following A/B 0/3 vs 0/3 overall null with kit subcheck 3/3 vs control 0/3 and kit grilling reads 3/3 vs control bundled grill-me 3/3; single model/task/n=3 limits documented; no positive outcome-lift claim |
| F-07 parked surfaces | **Resolved as honest parked** | macOS, remote CI/push, live Codex/AntiGravity, manual UI, further paid/new rating explicitly parked; no false claim |

### New findings

| ID | Severity | File:line | Issue | Fix |
|---|---|---|---|---|
| R9-01 | **Low (count wording stale; non-blocking)** | `memory-bank/activeContext.md:13`; `memory-bank/plans/2026-12-23-real-project-a-grade/risks.md:19`; `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/docs-trim-2026-12-23.md:43` | Current prose still says **14 current** SESSION entries + 11 archived, while actual `SESSION.md` has **15** headings, `SESSION-INDEX.md` has **15** current rows, docs-trim metrics table says 15, and validator passes 130/0. The verifier's SESSION-INDEX check also asserts `15 current`, so the prose is stale. | Change the three stale `14 current` references to `15 current` (+11 archived); no code/test change needed. |
| R9-02 | **Low (finalization condition)** | `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/zip-2026-12-23.md`; `D:/Github/skills-2026-12-23.zip.sha256` | Disk archive/sidecar remain R `cd6f05b` / sha `222a1404...` (inspected by rater-7); current docs deliberately avoid concrete current-archive numbers and mention final frozen tree, while the post-round-8 archive from commit T does not exist yet. | After committing T (this review append), rebuild archive from T, update external sidecar source T/hash/size/entries/parity, verify 0 diffs vs T export and 19 `SKILL.md`; keep R/P/M/K historical. |

### Round-9 verdict

**ready for commit T + final archive + new external rating** — no blockers remain at exact HEAD `fd69f3e28a57ed8936d563f09459c722ea4d1ab6`. All substantive rater-7/round-8 fixes are independently verified: **356/0** verify, docs **109/0**, closure **14/0**, context **14/0**, mechanisms **41/0**, feature **11/11**, static **66/66**, outcome **7 passed, 0 failed, 0 pending**, sync OK, bank **130/0**; 87.0/B at R is consistently recorded with matching verdict-final-2 sha and prior historical ratings; archive docs are generic with external sidecar authoritative and no concrete current-archive claims; README standalone vs payload command row matches temp smoke; manifest actual/citations are `bdb2714f...` with 193/193 rows and 194 files; skill-following A/B inventory (89 files / 1,449,941 B), hashes, 6 runs, 0/3 vs 0/3 null result, subcheck differences and limits are exact with no secrets; docs-trim table sizes match actual files; stale/current rating probes pass; Ledgerly `49c3cc0` is clean with byte-identical pack. Only Low R9-01 (three `14 current` SESSION references vs actual 15) remains as an optional wording cleanup. Before publishing the new external rating, commit T and rebuild the archive/sidecar from T (R9-02; R archive remains the rater-7 inspected historical/rated artifact), and optionally update the SESSION count wording. No paid/live calls, no push, and only this review append changed.

## Final re-review after round-9/10 provenance/implement-spec/skill-following-2 fixes

**Reviewed exact HEAD:** `8657442f3cd92f92f62f062c0c04651ee8b789d0` (commit U, post-T). No paid/live calls, no push, no source/doc/kit edits except this review append; `git status --porcelain --ignored` was clean and no cache directories were present in the worktree.

### Commands and observed results

| Command / check | Observed result | Exit |
|---|---|---:|
| `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` (worktree) | **378 passed, 0 failed** | 0 |
| `verify.py --check docs` / `closure` / `context` / `mechanisms` (worktree) | **131/0** / **14/0** / **14/0** / **41/0** | 0 |
| `verify_feature.py 2026-12-22-mega-improvement` | **11/11 PASS** | 0 |
| `eval_skills.py --static` / `--outcome` | **66/66** / **7 passed, 0 failed, 0 pending** | 0 |
| `sync-skills.py --check` / `validate_memory_bank.py .` | OK (17 skills, 2 sources, 17 overrides, 0 pending pins); **148/0** | 0 |
| **`git clone --quiet . <tmp>/clone && python scripts/verify.py --check docs`** | **125 passed, 6 failed** (exit 1) | **1** |
| **`git archive HEAD \| tar -x -C <tmp> && python scripts/verify.py --check docs`** | **125 passed, 6 failed** (exit 1) | **1** |
| Ledgerly `D:/Github/skills-e2e-project-2026-12-23` | HEAD `49c3cc0e887b6f1645d3e624f6ae221c31c6cede`; clean; pack parity plan 24/24, docs 3/3, generated skill 1/1; no caches | 0 |
| Archive/sidecar | `D:/Github/skills-2026-12-23.zip` sha256 `44ae741b8670389fc44b5ed05032f9395948a312d994b4d4eeed707e0e627642` matches sidecar; 4,755,688 B, 588 files, 19 `SKILL.md`; `unzip -t` OK; docs contain no concrete current-archive numbers | 0 |
| Current rating/rater-8 | raw report `20,059 B` sha256 `5ec4d6aa897a1908354d36c46a4088494f075d08a37344cec43b9ad315ffbdf1`; prompt `6,960 B` / metadata `4,783 B`; **88.5/B at T `00655c0`**; prior ratings historical | 0 |
| Provenance/hook diff | report `12,611 B` sha `cf6bb94c...`; hook diff `20,403 B` sha `453ec716...`; records 17/17 commits/trees online, 16/17 upstream-identical bodies, intentional local fork documented | 0 |
| Implement-spec / skill-following-2 (worktree) | implement-spec `38 files/678,864 B`, manifest sha `d4ca3c9c...` (37 rows/668,641 B), report sha `e68cd747...`; SF2 report `8,414 B` sha `566ecb60...`, `89 files/1,123,209 B`, primary **0/3 vs 3/3**, full **0/3 vs 2/3**, 6 exit-0/no-edit runs, caveat/post-hoc sensitivity documented; no secret hits | 0 (worktree only) |
| Independent temp mutation probes | Clean-copy baseline **125/6**; stale provenance append -> **124/7**; overclaim append -> **123/8**; stale 87.0/B at R current-rating append -> **124/7** | 1 |

### New findings

| ID | Severity | File:line | Issue | Fix |
|---|---|---|---|---|
| **R10-01** | **High (blocking)** | `.gitattributes:2,8,12`; `scripts/verify.py:3905,3920,3935,4002-4052,4092,4104,4119`; `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/live/skill-following/results.json`; `evidence/live/skill-following-2/results.json`; `evidence/implement-spec/results/*.txt` | Recorded artifact sizes/SHA-256 values match the **dirty CRLF worktree**, not the committed LF blobs or a fresh checkout/archive. `git ls-files --eol` shows `i/lf w/crlf` for those files; e.g. worktree `skill-following/results.json` is 5,963 B sha `4222189e...` while `git show HEAD:` is 5,730 B sha `d129aaa4...`; SF2 is 8,780 B vs 8,444 B; implement-spec directory is 678,864 B vs 678,598 B in a clone/archive, with 8 manifest rows mismatching. A fresh clone and `git archive HEAD` both fail `verify.py --check docs` **125/6**: skill-following hash + size, implement-spec directory size + manifest rows, SF2 hash + size. The T release zip also contains the LF `skill-following/results.json` entry at 5,730 B, so extracting the archive cannot reproduce the recorded CRLF hashes. `git status` clean masks this because git normalizes EOL on comparison. | Normalize/regenerate the evidence artifacts with LF bytes matching committed blobs (or otherwise make their exact bytes repository-stable), regenerate manifests and all recorded sizes/SHA/documentation, and update `scripts/verify.py` constants. Add a fresh-clone/archive `verify.py --check docs` smoke gate. Rebuild the release archive/sidecar after the fix and re-run from a fresh checkout. |
| **R10-02** | **Low (finalization condition)** | `evidence/zip-2026-12-23.md`; `D:/Github/skills-2026-12-23.zip.sha256`; `RATING.md` and archive prose | Archive/sidecar remain the rater-8-inspected T artifact (`44ae741b...`, 4,755,688 B, 588 files) while HEAD U is post-T. Current docs are generic and deliberately avoid concrete current-archive numbers; the final archive from the next frozen commit does not exist yet. | After R10-01 is fixed and the final commit V is frozen, rebuild the archive and external sidecar from V, verify 0-diff parity vs V export, and keep T/P/M/K archives historical. |

### Per-finding status against prior review

| Prior finding | Status at HEAD U | Evidence |
|---|---|---|
| R8-02 stale `kit-fixes` current gate counts | **Resolved in docs/check code (worktree)** | `kit-fixes` Round-8/9 blocks use pointers/current checks; docs checks 131/0 and stale gate probe present; fresh-clone baseline failure is R10-01, not the stale-count check. |
| R8-03 loose harness bullet wording | **Resolved (worktree)** | Harness wording is precise (362/370 rendered `- ` bullets, 286/294 parsed entries; total 365/373); docs check/probe present. |
| R8-04 `verify.py` lexical/regex monolith | **Acknowledged residual** | Still ~4,988 lines/201 KB; checks are heuristic; documented as open gap, no false claim. |
| R8-05 provenance gap / hook local fork | **Resolved in recorded evidence** | Provenance/hook reports and NOTICE/MANIFEST/README/current docs record 17/17 commits/trees online, 16/17 upstream-identical bodies, intentional `memory-bank-management` local fork; sync check passes. Online re-execution was not performed in this review. |
| R8-06 eval realism ceiling | **Acknowledged bounded** | Real-menu/GLM evidence and skill-following follow-up 2 are bounded; primary 0/3 vs 3/3, full 0/3 vs 2/3, caveat control-t1/t3 bold-numbered markers and post-hoc ~2/3 sensitivity are documented; no general/task-outcome lift claim. |
| R8-07 implement-spec artifacts temp-only | **Preserved honestly; fresh-checkout integrity blocked by R10-01** | Worktree artifacts 38/678,864 B and manifest rows verify; report and docs label temp-clone only, not production, skipped tracker/PR/code-review; fresh clone has LF-size mismatch. |
| R8-08 residual doc verbosity | **Acknowledged residual** | Docs-trim current metrics match worktree bytes/lines; documentation remains dense; no false A claim. |
| R8-09 Ledgerly pack parity Info | **Verified** | Ledgerly `49c3cc0` clean; plan 24/24, docs 3/3, generated skill 1/1 byte-identical; no caches. |
| R9-01 stale `14 current` SESSION count | **Resolved** | Actual `SESSION.md` and `SESSION-INDEX.md` have 17 current entries + 11 archived; activeContext/risks/docs-trim state 17; docs-trim table matches actual sizes/lines; validator 148/0. |
| R9-02 final archive from current committed tree | **Open finalization condition (R10-02)** | Archive/sidecar remain T and are explicitly generic in docs; final V archive pending. |

### Verdict

**blocked** — **R10-01 is a blocking evidence/reproducibility defect**: the claimed deterministic docs/evidence gate passes only in the accidental CRLF worktree, while a fresh clone, `git archive`, and the release archive contain LF blobs and fail **6 docs checks**. The provenance, implement-spec, skill-following-2, rater-8, stale-probe, archive-integrity, and Ledgerly-parity facts were verified on the worktree, and the independent stale/overclaim probes are real (they add failures), but the kit is not yet safe for a fresh independent rating or final archive. After normalizing/regenerating artifacts, updating recorded hashes/sizes and `verify.py`, committing V, and rebuilding the archive/sidecar from V, rerun `verify.py` and `verify.py --check docs` from a fresh clone/archive before the new external rating.

## Final re-review after R10-01 EOL/hash normalization

**Reviewed exact HEAD:** `36a6b46cd780a55fea6f8cc281d8cc9f26a59cdd` (commit V, post-U). No paid/live calls, no push; no edits except this review append; worktree clean and no `__pycache__`/caches; Ledgerly `49c3cc0` clean.

### Commands and observed results

| Command / check | Observed result | Exit |
|---|---|---:|
| `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` (worktree) | **378 passed, 0 failed** (F1-F11 PASS) | 0 |
| `verify.py --check docs` / `closure` / `context` / `mechanisms` | **131/0** / **14/0** / **14/0** / **41/0** | 0 |
| `verify_feature.py 2026-12-22-mega-improvement` | **11/11 PASS** | 0 |
| `eval_skills.py --static` / `--outcome` | **66/66** / **7 passed, 0 failed, 0 pending** | 0 |
| `sync-skills.py --check` / `validate_memory_bank.py .` | OK (17 skills, 2 sources, 17 overrides, 0 pending pins); **149 passed, 0 failed** | 0 |
| **Fresh `git clone` -> `verify.py --check docs`** | **131 passed, 0 failed**; only `install.ps1` is CRLF per `.gitattributes`; evidence artifacts are LF | 0 |
| **`git archive HEAD \| tar -x` -> `verify.py --check docs`** | **131 passed, 0 failed** | 0 |
| LF artifact hashes/sizes | implement-spec **38 files/678,598 B**; `MANIFEST.md` 10,223 B sha `9c2bee77...` (37 rows/668,375 B); report 14,624 B sha `cc3e790d...`; artifacts `MANIFEST.md` 50,043 B sha `8335ea2b...`; skill-following **89/1,449,381 B**, report 7,178 B sha `962bc29c...`, results 5,730 B sha `d129aaa4...`; skill-following-2 **89/1,122,448 B**, report 8,414 B sha `91bc0fc0...`, results 8,444 B sha `d8459206...` | 0 |
| Current rating/rater-8 | raw report 20,059 B sha `5ec4d6aa897a1908354d36c46a4088494f075d08a37344cec43b9ad315ffbdf1`; prompt sha `0a1f89f2...`; metadata sha `fe4b8446...`; **88.5/B at T `00655c0`**; prior ratings historical | 0 |
| Archive/sidecar | disk T zip sha `44ae741b...`, 4,755,688 B, 588 files; current docs generic final-tree+external-sidecar wording, no concrete current-archive numbers; final W archive does not exist yet | 0 |
| Ledgerly evidence pack vs `49c3cc0` | **28 common files; 24 raw-byte identical + 4 EOL-only differences; 0 content differences after LF normalization**; differing files: `ledgerly-plans/evidence/build-2026-12-23.md`, `ledgerly-plans/tickets.md`, `ledgerly-plans/verification.md`, `ledgerly-docs/FEATURE_REQUEST.md`; generated `verify-ledgerly/SKILL.md` raw-identical | 0 |

### Findings

| ID | Severity | File:line | Issue | Fix |
|---|---|---|---|---|
| **R11-01** | **Low (count wording; non-blocking)** | `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/eol-hash-normalization-2026-12-23.md:61`; `memory-bank/SESSION.md:349`; `memory-bank/SESSION-INDEX.md:25`; `memory-bank/logs/2026-12-23.md:455` | Current/latest records say `validate_memory_bank.py .` -> **148/0**, while actual at HEAD V is **149 passed, 0 failed** (the new EOL report added a validated item). Earlier `148/0` entries in historical SESSION/kit-fixes sections are historical at their round. | Update the latest current/latest-gate references to **149/0** (or label 148 as before the report addition). |
| **R11-02** | **Low (documentation accuracy; non-blocking, clarify before external rating)** | `docs/evidence-history.md:43`; `memory-bank/plans/2026-12-23-real-project-a-grade/verification.md:14`; `memory-bank/plans/2026-12-23-real-project-a-grade/tickets.md:11`; historical notes `evidence/kit-fixes-2026-12-23.md:442`, `evidence/e2e/ledgerly-summary.md:42` | Current evidence claims still say the Ledgerly evidence pack is **28/28 byte-identical**. Independent comparison shows **28/28 normalized-content parity** but only **24/28 raw-byte parity**: 4 text files differ only LF vs CRLF (normalized kit pack vs Ledgerly CRLF). The verification/traceability claim is therefore inaccurate as raw-byte wording. | Clarify current claims to **28/28 content-identical after LF/EOL normalization (0 content diffs); 24/28 raw-byte identical; 4 files differ only CRLF/LF** and name the four files. Historical records can remain if labelled historical; add a docs check if desired. |
| **R11-03** | **Low (finalization condition)** | `evidence/zip-2026-12-23.md`; `RATING.md`/`RATING-EVIDENCE.md` archive prose | Disk archive/sidecar remain the T artifact (`44ae741b...`, 588 files) while HEAD is V; docs intentionally generic and contain no concrete current-archive numbers. | After freezing final commit W (and any preceding doc clarifications), rebuild archive/sidecar from W, verify 0-diff parity vs W export, and keep T historical. |

### Per-finding status

| Prior finding | Status at HEAD V | Evidence |
|---|---|---|
| **R10-01** CRLF-worktree vs LF committed evidence hashes/sizes | **Resolved** | Fresh clone and `git archive` both pass `verify.py --check docs` **131/0**; worktree full verify **378/0**; only `install.ps1` remains CRLF; LF artifact hashes/sizes match recorded constants and docs; no caches/strays. |
| R10-02 final archive/sidecar freshness | **Open Low condition (R11-03)** | T archive/sidecar unchanged; docs generic; final W rebuild pending. |
| R8-02/R8-03 stale gate/harness wording | **Resolved (LF tree)** | Docs checks 131/0 in worktree, fresh clone, and archive; stale probes present. |
| R8-04 residual monolith | **Acknowledged** | `verify.py` remains lexical/regex heavy; disclosed; no false claim. |
| R8-05 provenance/local fork | **Resolved in recorded evidence** | 17/17 commits/trees, 16/17 upstream-identical bodies, intentional hook local fork documented in NOTICE/MANIFEST/README and evidence; `sync-skills.py --check` OK. Online re-run not performed in this pass. |
| R8-06 eval realism ceiling | **Acknowledged bounded** | Skill-following-2 primary 0/3 vs 3/3, full 0/3 vs 2/3, control-t1/t3 bold-marker caveat and post-hoc ~2/3 sensitivity documented; no general/task-outcome lift claim. |
| R8-07 implement-spec temp-only | **Resolved artifacts; bounded** | LF artifacts 38/678,598 B, MANIFEST 37 rows verified in clone/archive; report and docs state temp-clone only, not production, skipped tracker/PR/code-review. |
| R8-08 residual doc verbosity | **Acknowledged** | Metrics/document density disclosed; no false claim. |
| R8-09 Ledgerly pack parity info | **Content parity verified; raw wording R11-02** | Ledgerly `49c3cc0` clean; 28/28 content parity 0 diffs, 24/28 raw-byte parity; `verification.md`/`docs/evidence-history.md`/`tickets.md` wording needs R11-02 clarification. |
| R9-01 SESSION current count | **Resolved** | 17 current entries + 11 archived; docs-trim metrics match current files; actual bank 149/0. |
| R9-02/R10-02 final archive | **Open Low condition** | Final W archive/sidecar rebuild pending; current docs generic. |

### Verdict

**ready for commit W + final archive + new external rating** — no blocking defects remain at exact HEAD `36a6b46cd780a55fea6f8cc281d8cc9f26a59cdd`. The R10-01 reproducibility blocker is resolved: fresh clone and `git archive` both pass **131/0**, LF artifact hashes/sizes match recorded values, full verify is **378/0**, bank validation is **149/0**, current rating **88.5/B at T** and its rater-8 raw/prompt/metadata are intact, provenance/implement-spec/skill-following-2 evidence is integrated, and archive docs are generic. Two Low documentation clarifications are recommended before the external rating: update the stale **148/0 -> 149/0** references (**R11-01**) and replace **28/28 byte-identical** with the verified **28/28 normalized-content parity (0 diffs), 24/28 raw-byte parity, 4 EOL-only differences** wording (**R11-02**). Then freeze commit W and rebuild/verify the external archive/sidecar from W (**R11-03**).

## Final re-review after round-11 installer guard/docs trim

**Reviewed exact HEAD:** `a655aee3ca954503c1308b0661de702ecb56ea0d` (commit X, post-W). No paid/live calls, no push; no edits except this review append; worktree clean and no caches/strays; Ledgerly `49c3cc0` clean.

### Commands and observed results

| Command / check | Observed result | Exit |
|---|---|---:|
| `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` (worktree) | **384 passed, 0 failed** (F1-F11 PASS) | 0 |
| `verify.py --check docs` / `closure` / `context` / `mechanisms` / `installer` | **135/0** / **14/0** / **14/0** / **41/0** / **56/0** | 0 |
| `verify_feature.py 2026-12-22-mega-improvement` | **11/11 PASS** | 0 |
| `eval_skills.py --static` / `--outcome` | **66/66** / **7 passed, 0 failed, 0 pending** | 0 |
| `sync-skills.py --check` / `validate_memory_bank.py .` | OK (17 skills, 2 sources, 17 overrides, 0 pending pins); **152 passed, 0 failed** | 0 |
| Fresh `git clone` / `git archive HEAD` -> `verify.py --check docs` | both **135 passed, 0 failed**; only `install.ps1` CRLF per `.gitattributes` | 0 |
| Current rating/rater-9 | raw report **25,711 B** sha256 `d1f5da11efdcaa0b399a791ed811f98d191172bbf3e593161b4c360c1f971d2d`; prompt 7,383 B `9845c6a1...`; metadata 6,032 B `8e0a3eaf...`; **86.0/B at W `8b0644e`**; prior 88.5/B at T and earlier ratings historical | 0 |
| Artifact hashes/sizes (LF) | implement-spec 38/678,598 B (`MANIFEST.md` sha `9c2bee77...`); live artifacts manifest 50,043 B sha `8335ea2b...`; skill-following 89/1,449,381 B (`results.json` `d129aaa4...`); skill-following-2 89/1,122,448 B (`results.json` `d8459206...`); rater-9 raw/prompt/metadata present | 0 |
| Provenance / Ledgerly | 17/17 commits/trees online, 16/17 upstream-identical bodies, intentional hook local fork; `sync-skills --check` OK; Ledgerly `49c3cc0` clean; pack **28/28 normalized-content parity, 24/28 raw-byte parity, 0 content diffs** (4 EOL-only files) | 0 |
| Archive/sidecar | `D:/Github/skills-2026-12-23.zip` sha256 `a52c956fb1f623df87c8b60a4ebee4ba37f7ce3f06df6283bae99036f3712ac5` matches sidecar; **5,986,365 B / 721 files**; sidecar source W `8b0644e`; `unzip -t` OK; current docs mostly generic; final Y archive not built | 0 |
| **Guard bypass probe** (temp simulated OS home, `--home <other>`) | `--commands` wrote **10 `.md` files** into simulated OS home; `--payload --force` **overwrote its sentinel `README.md`**; dry-run accepted `--dest ~`, `--commands ~`, `--payload ~` when `--home` differed | **0 (bug)** |

### New findings

| ID | Severity | File:line | Issue | Fix |
|---|---|---|---|---|
| **R12-01** | **High (blocking)** | `install.py:68-89` (`home_base`/`validate_destination`; compare at `install.py:73,84`); `scripts/verify.py:804-811`; `README.md:42`; `HANDOVER.md:23`; `RATING.md:27`; `RATING-EVIDENCE.md:10` | The first-write guard compares destinations only against the **configured** `home_base(home)`, not the actual OS home. If `--home` is any other directory (the normal test/isolation pattern), explicit `--dest ~`, `--commands ~`, or `--payload ~` resolve via `expanduser()` to the actual home and are accepted. In a temp simulation with `--home <other>`, `--commands <simulated home>` wrote 10 files and `--payload <simulated home> --force` overwrote a sentinel `README.md`; no real home was touched. Thus the documented “home directory itself is refused before any write” claim is false for this supported flag combination. | Refuse both `home_base(home).resolve()` and `Path.home().resolve()` (deduplicated) before any write; add regression cases with `--home` distinct from actual home and `~`/literal actual-home destinations for all three flags, asserting zero writes/overwrites; update docs/tests and guard message. |
| **R12-02** | **Low (stale current-state wording)** | `RATING-EVIDENCE.md:8,12`; `docs/evidence-history.md:7,11`; `verification.md:6,35,53`; `plan.md:8`; `evidence/zip-2026-12-23.md:4`; `risks.md:12` | At HEAD X, the rater-9 raw report is tracked/committed and post-W fixes are committed, but current docs still call them **untracked**/or **uncommitted in this working tree** / "final fixes uncommitted". These were true at W/rating time but are stale at exact HEAD X; fresh readers may think the fixes are absent from the tree. | Replace with “tracked/committed at X” or explicitly label those sentences as the state at W/rating time; retain unedited raw report wording. |
| **R12-03** | **Low (archive-doc consistency)** | `docs/evidence-history.md:9`; `verification.md:27` (vs `verification.md:39`; `evidence/zip-2026-12-23.md:5`; `plan.md:14`; `projectbrief.md:32`; `docs/rating-history.md:33`) | Current docs say exact current archive hash/size/entry metadata lives only in the external sidecar and current docs are generic, but two current evidence rows still publish concrete `archive W parity 721/721` counts. The W archive itself is valid (`a52c...`, 5,986,365 B, 721 files), so this is a documentation consistency defect rather than a false archive hash; it violates the stated generic-only policy. | Remove concrete `721/721` parity counts from current docs or label them as historical rater-9 evidence; keep exact metadata in the external sidecar (or define the parity-count exception consistently). |
| **R12-04** | **Low (finalization condition)** | `evidence/zip-2026-12-23.md`; external sidecar; `RATING.md`/`verification.md` next-step rows | Disk archive/sidecar are W (rater-9-inspected); HEAD is X and final Y does not exist yet. Current docs should say W archive verified, final Y rebuild pending. | After fixing R12-01 and any doc wording, freeze Y, rebuild archive/sidecar from Y, verify 0-diff parity/integrity, and keep W archive historical. |

### Per-finding status

| Prior finding | Status at HEAD X | Evidence |
|---|---|---|
| **R10-01** CRLF-worktree vs LF committed hashes/sizes | **Resolved** | Fresh clone and `git archive` both pass docs **135/0**; full worktree **384/0**; all evidence artifact hashes/sizes match LF bytes; only `install.ps1` remains CRLF. |
| **R10-02/R11-03** final archive W/final Y | **Partially advanced; Low condition R12-04** | W archive/sidecar `a52c956f...`, 5,986,365 B, 721 files, integrity OK; final Y archive pending after this review/fix. |
| **R11-01** stale 148/0 bank count | **Resolved** | Actual bank validation **152/0**; latest `SESSION.md`, `SESSION-INDEX.md`, log and docs-trim use **152/0**; old 148/149/130 values are historical entries. |
| **R11-02** Ledgerly pack normalized vs raw parity | **Resolved in current docs** | Current docs state 28/28 normalized-content parity / 24/28 raw-byte / 4 EOL-only; independent check confirms 28 common, 0 content diffs, 4 raw EOL diffs; historical snapshots/raw notes retain old wording under their labels. |
| R10-01 / R10-02 / R11-01 / R11-02 | **As above; no regression** | Fresh-clone/archive docs and full verify green; artifact manifests/hashes intact. |
| R8-02/R8-03 stale gate/harness wording | **Resolved** | Docs checks 135/0; probes still present; current docs use current pointers and precise harness wording. |
| R8-04 `verify.py` monolith | **Acknowledged open** | ~207.6 KB/5,136 lines; lexical/regex sensor still open; no false claim. |
| R8-05 provenance/local fork | **Recorded verified** | 17/17 commits/trees online, 16/17 upstream-identical bodies, intentional hook local fork documented; `sync-skills.py --check` OK; no online re-run in this pass. |
| R8-06 eval realism ceiling | **Acknowledged bounded** | Current evidence caps eval realism 3.5/5; skill-following #1 null, #2 primary + marker/post-hoc caveat documented; no general/task-outcome lift claim. |
| R8-07 implement-spec temp-only | **Preserved/bounded** | LF artifacts 38/678,598 B, manifest 37 rows/668,375 B verified; docs state temp-clone only/not production. |
| R8-08 residual doc verbosity | **Acknowledged / trimmed** | Metrics table matches actual current sizes; context/docs targets met, residual density disclosed. |
| R8-09 Ledgerly pack parity Info | **Content parity verified; raw wording corrected** | `49c3cc0` clean; 28/28 normalized content, 24/28 raw-byte; current docs updated (historical notes unchanged). |
| R9-01 stale SESSION count/pointer | **Resolved** | Actual 18 current + 11 archived; `SESSION-INDEX` latest pointer is W 86.0/B/final-verdict-4; e2e summary current claim updated; no stale pointer found. |
| Rater-9 F4-01 installer guard | **Partially fixed; blocking bypass R12-01** | Root refusal works (dry-run `--dest /` refused), configured-home refusal works, but actual-home refusal bypasses when `--home` differs; 56/0 regression tests do not cover it. |
| Rater-9 F4-02/F4-03 stale pointers/e2e | **Resolved** | `SESSION-INDEX:47` points to W 86.0/B/final-verdict-4; `e2e/ledgerly-summary.md` current claim updated to W/86 and 17/17/16/17 local fork; docs checks pass. |

### Verdict

**blocked** — **R12-01 is a blocking installer safety defect**: explicit `--dest`, `--commands`, or `--payload` destinations resolving to the actual home directory are accepted whenever `--home` points elsewhere, and a forced payload can overwrite files in that home; I demonstrated this in a temp simulated-home probe without touching the real home. The normalization/fresh-clone checks, current rating 86.0/B at W and rater-9 artifacts, artifact hashes, provenance/pack parity, docs trim, and 384/0/152/0 checks otherwise pass. Fix R12-01 (include actual OS home in the guard and add regression coverage), update the stale current-state/archive wording (R12-02/R12-03), then freeze commit Y, rebuild/verify the final archive/sidecar from Y (R12-04), and rerun fresh-clone/archive docs and full verification before the new external rating.

## Final re-review after round-12 actual-home guard/docs fixes

**Reviewed exact HEAD:** `2218b2ce5ced887210b13d59a30e877453d49a95` (commit Y, post-W). No paid/live calls, no push; no edits except this review append; worktree clean and no caches/strays; Ledgerly `49c3cc0` clean.

### Commands and observed results

| Command / check | Observed result | Exit |
|---|---|---:|
| `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` (worktree) | **396 passed, 0 failed** (F1-F11 PASS) | 0 |
| `verify.py --check docs` / `closure` / `context` / `mechanisms` / `installer` | **138/0** / **14/0** / **14/0** / **41/0** / **65/0** | 0 |
| `verify_feature.py 2026-12-22-mega-improvement` | **11/11 PASS** | 0 |
| `eval_skills.py --static` / `--outcome` | **66/66** / **7 passed, 0 failed, 0 pending** | 0 |
| `sync-skills.py --check` / `validate_memory_bank.py .` | OK (17 skills, 2 sources, 17 overrides, 0 pending pins); **152 passed, 0 failed** | 0 |
| Fresh `git clone` / `git archive HEAD` -> `verify.py --check docs` | both **138 passed, 0 failed**; only `install.ps1` CRLF per `.gitattributes` | 0 |
| Updated guard probes | Configured home, actual OS home via temp `HOME`/`USERPROFILE`/`Path.home`, literal `~`, and filesystem roots are refused for `--dest`/`--commands`/`--payload`; normal subdirectory under actual home is allowed; **installer 65/0**; no real home/root touched | 0 |
| Current rating/rater-9 | raw report **25,711 B** sha256 `d1f5da11efdcaa0b399a791ed811f98d191172bbf3e593161b4c360c1f971d2d`; prompt 7,383 B sha `9845c6a1...`; metadata 6,032 B sha `8e0a3eaf...`; **86.0/B at W `8b0644e`**; prior 88.5/B at T and earlier historical | 0 |
| Artifacts / provenance / pack | implement-spec 38/678,598 B (`MANIFEST.md` `9c2bee77...`); live artifacts manifest 50,043 B `8335ea2b...`; skill-following 89/1,449,381 B; skill-following-2 89/1,122,448 B; 17/17 commits/trees, 16/17 upstream-identical bodies, hook local fork; Ledgerly `49c3cc0` clean; pack **28/28 normalized-content parity, 24/28 raw-byte, 0 content diffs** | 0 |
| Archive/sidecar | `D:/Github/skills-2026-12-23.zip` sha256 `a52c956fb1f623df87c8b60a4ebee4ba37f7ce3f06df6283bae99036f3712ac5` matches sidecar; **5,986,365 B / 721 files**; sidecar source W; `unzip -t` OK; current docs generic (no concrete W counts/hashes) | 0 |
| Actual doc bytes at Y | `activeContext.md` **2,112 B/22 lines**; `README.md` **11,318 B/113**; `RATING.md` **8,130 B/55**; `RATING-EVIDENCE.md` **8,383 B/43**; `HANDOVER.md` **8,119 B/82**; docs-trim table matches these actual bytes | 0 |

### Findings

| ID | Severity | File:line | Issue | Fix |
|---|---|---|---|---|
| **R12-05** | **Low (documentation/target-budget claim; non-blocking)** | `RATING.md:33`; `RATING-EVIDENCE.md:37` (compare actual metrics in `evidence/docs-trim-2026-12-23.md:19-40`) | Current rating docs still claim the context targets are restored: `activeContext <=2 KB/25 lines`, `README <=11 KB`, `RATING/RATING-EVIDENCE <=8 KB`. At Y the measured files are **2,112 B** activeContext, **11,318 B** README, and **8,383 B** RATING-EVIDENCE, all above even binary 2/11/8 KiB thresholds (2,048/11,264/8,192); RATING 8,130 B and HANDOVER 8,119 B pass 8 KiB but not a decimal 8 KB threshold. The docs-trim table correctly reports the actual values, so the stale statement is the target-claim text. The user-provided prior-round values (1,921 / 11,213 / 8,017 / 8,169 / 8,014) are no longer the Y measurements. | Trim the three over-budget docs below the claimed thresholds or replace the “targets restored” sentence with measured actuals/over-budget wording in RATING and RATING-EVIDENCE; add a check if the targets are intended as acceptance gates. |
| **R12-06** | **Low (finalization condition)** | `evidence/zip-2026-12-23.md`; `D:/Github/skills-2026-12-23.zip.sha256`; archive/next-step prose | Disk archive/sidecar remain W (`a52c...`, 5,986,365 B, 721 files), while HEAD is Y; final Z archive does not exist yet. Current docs are generic and correctly avoid concrete current archive numbers. | After freezing Z (including any R12-05 wording correction), rebuild archive/sidecar from Z, verify 0-diff parity/integrity, and keep W historical. |

### Per-finding status

| Prior finding | Status at HEAD Y | Evidence |
|---|---|---|
| **R12-01** actual OS home guard | **Resolved** | `install.py:69-116` now collects configured home, `Path.home()`, `HOME`, and `USERPROFILE`, resolves and deduplicates them; actual-home, literal `~`, and root probes refuse for all three flags before writes; normal subdirs allowed; installer **65/0**. |
| **R12-02** stale untracked/uncommitted wording | **Resolved** | Current docs grep finds no current `untracked`/`uncommitted` claims; rater-9 report/evidence and post-W fixes are described as preserved/in tree; docs **138/0**. |
| **R12-03** concrete current archive counts in generic docs | **Resolved** | Current docs grep finds no current `721/721`, W size/hash, or concrete current archive claims; generic final-tree + external-sidecar wording retained; docs **138/0**. |
| **R12-04** final archive W/Z | **Open Low condition (R12-06)** | W archive/sidecar verified (`a52c...`, 5,986,365 B, 721 files); final Z rebuild pending. |
| **R11-01** stale bank count | **Resolved** | Actual bank validation **152/0**; latest SESSION/INDEX/log and docs-trim use 152/0; historical 148/149/130 entries remain historical. |
| **R11-02** Ledgerly pack normalized/raw wording | **Resolved** | Current docs consistently state 28/28 normalized-content parity / 24/28 raw-byte / 4 EOL-only; independent check confirms 28 common, 0 content diffs, 4 raw EOL diffs; historical records retain old labels. |
| **R10-01** CRLF/LF hashes | **Resolved** | Fresh clone and archive docs **138/0**; only `install.ps1` CRLF; LF artifact hashes/sizes match. |
| R8/R9 residuals | **Retained/tracked** | Provenance 17/17/16/17 local fork, implement-spec temp-only, skill-following #1 null/#2 primary + caveat, eval realism ceiling, sensor monolith and residual doc density remain as documented; **19 current + 11 archived** SESSION entries are indexed, `SESSION-INDEX` latest pointer W 86.0/B/final-verdict-4. |
| Rater-9 F4-02/F4-03 stale pointers/e2e | **Resolved** | Pointers and e2e current claim updated to W/86, 17/17/16/17 local fork; docs checks pass. |

### Verdict

**ready for commit Z + final archive + new external rating** — no functional/evidence blockers remain at exact HEAD `2218b2ce5ced887210b13d59a30e877453d49a95`: full verify **396/0**, docs **138/0**, fresh clone/archive **138/0**, installer **65/0**, bank **152/0**, and current rating **86.0/B at W** with rater-9 raw/prompt/metadata intact. One Low documentation correction is recommended in Z before external rating: **R12-05** stale “targets restored” wording (actual Y sizes are 2,112/11,318/8,383 B and exceed the claimed 2/11/8 KiB targets). Then freeze commit Z and rebuild/verify the final archive/sidecar from Z (**R12-06**).
