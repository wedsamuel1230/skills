# External fresh-context rating — raw report (2026-12-23)

## Rated snapshots

- **Kit:** `D:/Github/skills`, commit `f95dfe460aecc50ee044761c4c6eebf243f2139c` (`git rev-parse HEAD` verified; working tree clean before and after this review; `f95dfe4 docs: record final kit re-review and freeze for external rating`).
- **Validation vehicle:** `D:/Github/skills-e2e-project-2026-12-23` (Ledgerly), final local commit `43c208c8f0e1a600855480df851127c756bf5d07` (`git rev-parse HEAD` verified; working tree clean; no `__pycache__`/`.pyc` present).
- **Prior-rating isolation:** I did **not** open or read `RATING.md` or `RATING-EVIDENCE.md` (or any prior rating score artifact) until after I had formed and written the independent scores below. The scores in the table below were fixed before any comparison. Any comparison section appears only after this independent record.

## Method

Independent read-only external review. I did not edit kit or Ledgerly code/docs, did not push, did not run paid/live model calls (`eval_skills.py --live` was not run; only the recorded artifact was inspected), and used temp directories for all installer/payload checks. Commands were run from the frozen trees with `PYTHONDONTWRITEBYTECODE=1` where set; temp artifacts I created in the kit (`__pycache__`, a `.agents/` created by a `--target all` probe from the repo root) were removed and `git status` was verified clean.

### Commands actually run and observed results

Kit (`D:/Github/skills`):

| Command | Observed result | Exit |
|---|---|---:|
| `git rev-parse HEAD` | `f95dfe460aecc50ee044761c4c6eebf243f2139c` | 0 |
| `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` | `312 passed, 0 failed` | 0 |
| `PYTHONDONTWRITEBYTECODE=1 python scripts/verify_feature.py 2026-12-22-mega-improvement` | `F1`–`F11` PASS, `feature: 2026-12-22-mega-improvement` | 0 |
| `PYTHONDONTWRITEBYTECODE=1 python scripts/eval_skills.py --static` | `static: 66/66 checks passed, 0 failed` | 0 |
| `PYTHONDONTWRITEBYTECODE=1 python scripts/eval_skills.py --outcome` | `outcome: 7 passed, 0 failed, 0 pending` | 0 |
| `PYTHONDONTWRITEBYTECODE=1 python scripts/sync-skills.py --check` | `OK: 17 bundled skills, 2 sources, 17 description overrides, 0 pending pin(s); lockfile bodies and descriptions match` | 0 |
| `PYTHONDONTWRITEBYTECODE=1 python scripts/validate_memory_bank.py .` | `80 passed, 0 failed` | 0 |
| `bash -n install.sh scripts/*.sh evals/*.sh` | all 6 wrappers OK | 0 |
| `python -m py_compile install.py scripts/*.py` | compile OK (caches removed afterward) | 0 |
| `sha256sum evals/results-live-2026-12-23.md` and evidence copy | both `6db28b4a6bf4d31deaf4c98e9639dda155fec334280cb13c68a4a30be5e13bdb`, byte-identical | 0 |
| Independent parse of live results vs `evals/cases.json` | 68 rows, 68 unique IDs = 68 trigger cases, metadata matches, every row `3/3`, no `?`, 3 choices each, 17 skills, 41 train/27 held-out, 49 trigger/19 not-trigger | 0 |
| Temp `install.py --target omp|claude|codex|antigravity` with `--home` | all exit 0; omp 17 skills, claude 17, codex 27 (17+10 wrappers), antigravity 27 | 0 |
| Temp `install.py --target all --home <tmp>` from temp cwd | exit 0; home skills 88 (17+17+27+27); project cwd 27 skills + 10 commands | 0 |
| Temp `install.py --target project --payload <spaced? path> --dest ...` | exit 0; 17 skills, 0 wrapper dirs, `.opencode/commands` 10, `.agents/commands` 10; payload `--static` `48/48`; `--outcome` `7/0/0`; bank validator `8/0` | 0 |
| Temp dry-run / no-clobber / force | dry-run wrote 0 files; sentinel preserved without `--force`; `--force` replaced skill | 0 |
| `install.ps1` via PowerShell 5.1 and pwsh 7, `install.sh` via Bash (temp `--home`) | all exit 0, 17 skills, 10 commands | 0 |
| Kit docs stale-claim scan (grep + `live_claim_problems` inspection) | current docs record the completed 2026-12-23 bounded live trigger eval; only task-level A/B, Codex/AntiGravity, remote CI/push, external rating/zip parked | 0 |
| Kit evidence pack vs Ledgerly tree (`cmp`) | 24/24 plan files, 3/3 docs, generated `verify-ledgerly/SKILL.md` byte-identical (28 comparisons, 0 diffs) | 0 |
| `git status --porcelain --ignored` | clean at end | 0 |

Ledgerly (`D:/Github/skills-e2e-project-2026-12-23`):

| Command | Observed result | Exit |
|---|---|---:|
| `git rev-parse HEAD` / `git status --porcelain --ignored` | `43c208c8f0e1a600855480df851127c756bf5d07`; clean | 0 |
| `PYTHONDONTWRITEBYTECODE=1 python scripts/check.py` | `Ran 60 tests ... OK`, CLI `--help` smoke passed, `All checks passed.` | 0 |
| `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests` | `Ran 60 tests ... OK` | 0 |
| `node --check web/app.js` | OK | 0 |
| `PYTHONDONTWRITEBYTECODE=1 python scripts/verify_feature.py memory-bank/plans/2026-12-23-csv-export` | `F1`–`F10` PASS | 0 |
| `PYTHONDONTWRITEBYTECODE=1 python scripts/eval_skills.py --static` | `48/48` | 0 |
| `PYTHONDONTWRITEBYTECODE=1 python scripts/eval_skills.py --outcome` | `7 passed, 0 failed, 0 pending` | 0 |
| `PYTHONDONTWRITEBYTECODE=1 python scripts/validate_memory_bank.py .` | `31 passed, 0 failed` | 0 |

### Code/artifact inspection

- Read kit core docs (`RULES.md`, `AGENTS.md`, `PIPELINE.md`, playbooks, READMEs, HANDOVER, MANIFEST, NOTICE, CHANGELOG), `install.py`, `scripts/verify.py` (installer, payload, verification, docs, live-claim checks), `scripts/eval_skills.py` live-runner mechanics via the fixture source, evals, plan artifacts and evidence (`kit-fixes`, `runtime`, `live-probe`, `live/`, `e2e/`, `kit-review-fresh.md`).
- Read Ledgerly plan artifacts (`discovery.md`, `spec.md`, `review-fresh.md`, `convergence.md`, evidence headers, summary), implementation (`ledgerly/cli.py` `_write_csv_stdout`, `ledgerly/server.py` export route, `web/app.js` export flow, `web/index.html` button/hint, `web/styles.css` layout fix), raw-byte subprocess test `tests/test_cli.py`, and generated `.agents/skills/verify-ledgerly/SKILL.md`.
- Verified the fresh kit review chain: review at `e23a5f1` returned blocked with F-01..F-07; remediation commits `f57e8d5`/`f686e4b`; re-review at `f686e4b` blocked on N-01..N-03; remediation `6a8064a`/`cd008aa`; final re-review at `cd008aa` returned `ready for external rating`; reviewer appendices preserved in `evidence/kit-review-fresh.md`. The claims I spot-checked match the current tree (312/0, 66/66, 7/0/0, sync OK, bank 80/0, payload 48/48, 0 wrapper pollution, docs no stale live-eval claims).

## Independent criterion scores

| # | Criterion | Weight | Score | Evidence and reasoning |
|---|---|---:|---:|---|
| 1 | Workflow architecture and artifact model | 15 | **14.0** | Seven stages with owners/artifacts/gates in `PIPELINE.md`, hard rules in `RULES.md`, two playbooks, 10 commands, 12 templates, `features.json` fail-closed gates, fresh-context review loop. Ledgerly executed the whole chain end to end (discovery with cited research and ADRs, spec, 5 vertical tickets, build commits, verification with 10 gates, convergence, fresh review blocked F1–F7, remediation, re-review ready, handoff/retro) and the review loop caught and fixed a real Windows CLI newline bug. Deductions: some procedure duplication across `PIPELINE.md`/playbooks/`RULES.md`; several kit skills were documented not-applicable rather than exercised on Ledgerly; stage gates for Recover/Define are prose-only. |
| 2 | Install and distribution | 15 | **12.5** | Independently verified copy-only installer on all five user/project targets + `all`, PowerShell 5.1/pwsh 7/Bash wrappers, payload in a spaced path (17 skills, 10+10 commands, no wrapper pollution, static 48/48, outcome 7/0/0, bank 8/0), dry-run/no-clobber/force, generated `verify-*` exclusion. WSL Ubuntu evidence is recorded; Windows real. Deductions: no macOS runtime proof; no real Bash 3.2 runtime (static scan only); Docker daemon unavailable; remote CI workflow (`verify.yml`, `sync-skills.yml`) never executed; the release zip `D:/Github/skills-2026-12-22.zip` predates the current tree and was not rebuilt with this plan/evidence. These are honestly parked, not falsely claimed, but they leave distribution/portability evidence incomplete for an A. |
| 3 | Verification and evidence integrity | 20 | **17.0** | Strong sensor: 312/0 kit checks with genuinely behavioral fixtures (static-eval mutation fixtures, missing outcome dependency exit 2, fake-`omp` runner error/threshold/absent-`omp` exit 3 cases, fake runtime probes, validator `plan_header`/`--fix`, fail-closed feature-gate fixtures), 80/0 bank validation, live results sha256 and independent 68-row parse. Ledgerly reproduces independently (60 tests, 10 gates, 48/48, 7/7, 31/0), pack copies byte-identical, fresh-context reviews at exact SHAs with remediation and append-only preservation, docs stale-claim detector with negative probes. Deductions: no task-level A/B or independent live re-run (instructed; parked); live trigger evidence is single-model; `live_claim_problems()` is heuristic and skips sentences containing `recorded/completed/executed/was run/exit 0/passed`, so a future prose mix could evade it; multiple stale-claim defects (F-01, N-01) were only caught by repeated reviews; some sensor checks remain structural/text-presence; `verify.py` is a 3,625-line monolith. |
| 4 | Skill quality and provenance | 15 | **13.0** | 17 upstream snapshots pinned to full SHAs (`mattpocock/skills` ×16, `wedhook` ×1) with `sources.json`, `sources.lock.json` body/tree hashes verified by `sync-skills.py --check` (OK), per-skill LICENSE/NOTICE, deterministic `overrides/descriptions.json` (17 entries, 4,543 chars < 5,000 budget, negative boundaries and Cantonese/mixed triggers), symlink-safe sync and reviewed-PR-only workflow. Evals: 66/66 static schema/coverage/parity, 7/7 deterministic outcome, and recorded 68×3 live trigger (all 17 avg 1.00). Deductions: skill *quality/efficacy* is upstream prose and not behaviorally evaluated; live trigger is one model on a synthetic menu and saturates at 1.00 (limited discriminative signal); cross-harness/Codex/AntiGravity runtime unverified; no task-level lift. |
| 5 | Context economy | 10 | **8.0** | Always-on layer is genuinely slim (`RULES.md` 1.8 KB, `AGENTS.md` 1.8 KB), fast path is two files, skills load on demand, descriptions total 4,543 chars (~1.1K tokens), templates separate. Deductions: root guidance is still heavy (`README.md` 13.4 KB + `HANDOVER.md` 9.2 KB + `PIPELINE.md` 9.2 KB with repeated stage rules); `SESSION.md` is 587 lines with long repeated entries; plan/evidence/rating documents are very large and cross-referenced; much of the procedure is restated in `RULES.md`, `PIPELINE.md`, and both playbooks. |
| 6 | Continuity and memory bank | 10 | **8.5** | Structured bank (`projectbrief`, `activeContext`, `SESSION`, `master-plan`, `logs`, `archive`, plans), append-only SESSION with `Verified` command/result, validator 80/0 kit and 31/0 Ledgerly, archive->20 temp test, fresh-context recover report and resume on Ledgerly, handoff/retro artifacts, stale-note pruning. Kit SESSION has 11 entries (<20). Deductions: SESSION/log/activeContext/plan docs duplicate the same narratives and SHAs at length; activeContext is a verbose changelog rather than a terse single current state; recovery depends on a long chain of review SHAs; archive threshold logic is tested but barely relevant at 11 entries. |
| 7 | Documentation honesty and maintainability | 10 | **8.0** | Honesty is high after remediation: no Grade A/new-score claim, historical 85/B retained, parked items explicit everywhere, stale live-eval/parked wording corrected across root, payload, HTML page, bank and plans; counts and SHAs match commands; relative links resolve (39 links checked by review, plus link resolver in `verify.py`); CHANGELOG/NOTICE accurate; release zip state honestly deferred. Deductions: honesty required two review rounds (F-01 stale live claims, F-01/N-01 residual payload/page claims, F-02 missing fixtures, F-03 parity, N-03 stale status), showing documentation drift is a recurring failure mode; enormous meta-documentation (rating/evidence/plans/SESSION) is costly to keep synchronized; `verify.py` carries many hard-coded counts/dates/claims and heuristic prose checks, which is a maintenance liability. |
| 8 | Eval realism | 5 | **3.0** | Real recorded live trigger eval: 68 cases × 3 trials on pinned `opencode-go/deepseek-v4.1-flash` (`omp/19.8.9`), 204/204 trials, filename/sha256/model/date/limits recorded, deterministic fake-`omp` mechanics fixture, 7 deterministic outcome cases, plus a genuine real-project delivery (Ledgerly CSV FEATURE_REQUEST) with browser/CDP and raw-byte evidence. Deductions: the live eval measures synthetic skill-name selection on a menu with descriptions, saturates at 1.00 and cannot show task-level behavior or lift; no task-level A/B or harness-level session; single model and single harness; outcome cases test kit gates, not skill outcomes. |
| | **Total** | **100** | **84.0** | **Grade B (80–89)** |

## Final result

- **Total: 84.0 / 100 — Grade B (not A).**
- **Confidence:** medium-high. Sensor, installer/payload, Ledgerly checks, evidence-pack identity and live-artifact consistency were re-run or independently parsed; limits are the unrun paid live eval (only artifact inspected), platform runtime claims taken from recorded evidence for WSL, and the absence of task-level A/B.
- **Deciding criterion:** **Install and distribution (12.5/15)** — the honest absence of macOS, real Bash 3.2, remote CI execution, and a rebuilt release zip caps the grade, reinforced by **Eval realism (3/5)** lacking task-level outcome/lift evidence. Verification integrity is the strongest criterion (17/20) but does not compensate for those evidence gaps.
- **P0 integrity defects:** none found. No fabricated evidence, false gate pass, or unrecorded live/remote claim was detected. The parked items are labelled as parked and are not presented as verified.

## Key findings and risks

| Severity | Finding |
|---|---|
| Medium (non-P0, evidence gap) | **Distribution portability and packaging incomplete:** macOS, real Bash 3.2, Docker, and remote CI were not run (parked honestly); `D:/Github/skills-2026-12-22.zip` predates the current evidence and was not rebuilt. |
| Medium (evidence gap) | **Eval realism limited:** bounded live trigger eval is single-model, synthetic-menu, saturated at 1.00; no task-level A/B or harness-level session, so skill efficacy/lift is unmeasured. |
| Low (maintainability) | **`scripts/verify.py` is a 3,625-line monolith** with many hard-coded dates/counts and heuristic prose checks; it is thorough but brittle and expensive to review. |
| Low (verification robustness) | **`live_claim_problems()` heuristic can be evaded:** it skips any sentence segment containing `recorded/completed/executed/was run/exit 0/passed`, or `historical/earlier revision`, and splits only on sentence boundaries; mixed prose could hide a stale claim. |
| Low (documentation weight) | **Documentation volume:** large root docs, 587-line SESSION, long RATING/evidence/plan narratives duplicate state and SHAs; synchronization burden is high (two review rounds were needed to remove stale claims). |
| Low (installer UX) | **`--target all` includes `project`, which installs into the current working directory** (e.g., running from the repo root creates `.agents/`); standalone `--target project` writes 10 command-skill wrappers into `.agents/skills` (payload mode correctly excludes them). Behavior is documented in runtime evidence but easy to hit unintentionally. |
| Info | **Fresh review loop worked:** independent kit reviews found real documentation/evidence defects (F-01..F-07, N-01..N-03); remediation and re-review converge, and current tree checks all pass. |

## Parked / unverified items (as stated by the artifacts; not counted as verified)

- macOS runtime, real Bash 3.2 runtime, Docker Linux container (daemon unavailable) — parked; static Bash scan only.
- Remote CI matrix run and any remote push — parked pending Wed's confirmation; workflows exist but were not executed remotely.
- Task-level outcome A/B on Ledgerly copies — parked; no lift claim.
- Harness-level Ledgerly skill session — deferred/parked.
- Live Codex temp-home skill load (auth 403; Windows resolves OS-profile skill root) and AntiGravity live runtime (CLI absent) — parked.
- Human manual Ledgerly UI visual/mobile inspection and spreadsheet-open checks — explicitly `Manual: not performed (parked; no human operator)`; scripted Chrome CDP evidence is separate.
- Rebuilt release zip with current plan/evidence/fixes — deferred to post-rating T08; existing 2026-12-22 zip unchanged.
- External fresh-context rating (this report) was the next step; the kit is frozen at `f95dfe4`. Further paid/live evaluations require separate approval and a pinned model.

## Next actions (highest value first)

1. Run the CI workflow remotely (or locally in a Linux/macOS environment) to prove ubuntu/macos/windows and real Bash 3.2, and record run IDs/conclusions after the required push confirmation.
2. Build and integrity-verify the final release zip including `memory-bank/plans/2026-12-23-real-project-a-grade/` and evidence; record sha256.
3. Add task-level outcome/A-B or at least a harness-level Ledgerly session with a pinned model (approval required) to move Eval realism above the current 3/5.
4. Either narrow the heuristic live-claim check to avoid skip-word evasion or replace it with explicit current-state assertions; consider splitting `scripts/verify.py` into category modules to reduce maintenance risk.
5. Optionally reduce duplication across `RULES.md`/`PIPELINE.md`/playbooks/SESSION summaries to improve context economy and synchronization.

## Isolation statement

My independent scores above (total 84.0/100, B) were formed and written **before** opening `RATING.md` or `RATING-EVIDENCE.md`. I did not adjust them to match any prior rating. No existing file was modified; only this report was written, and it was not committed.

## Post-score comparison (scores not adjusted)

Only after the independent table above was written did I open `RATING.md`/`RATING-EVIDENCE.md` for comparison:

- Prior recorded headline: **85/100 (B)** on the **2026-12-22 tree at `25a8f63`** (fresh plain-agent rating, review 2026-12-23), with criteria 14/13/16/13/8/9/9/3. The current frozen tree `f95dfe4` adds the Ledgerly E2E validation, kit fixes, behavioral fixtures, and the recorded bounded live trigger eval, and passes 312/0 (vs 255/0 at the prior rating).
- My independent total is **84.0/100 (B)** on the frozen tree. Differences are mainly: verification +1 (17 vs 16, reflecting the added real fixtures, Ledgerly reproduction, and review/remediation chain; still capped by heuristic checks/text-presence and no task-level A/B), install -0.5 (12.5 vs 13, reflecting remaining macOS/Bash 3.2/remote-CI/unrebuilt-zip gaps), continuity -0.5 (8.5 vs 9, doc/SESSION duplication), documentation -1 (8 vs 9, after observing how many stale-claim rounds were needed and the 3,625-line sensor's maintenance burden), other criteria equal. The prior rating and my rating agree in grade and in the decisive gaps (remote CI, cross-platform runtime, task-level A/B/lift, Codex/AntiGravity, text-presence checks).
- No score was changed after this comparison.
