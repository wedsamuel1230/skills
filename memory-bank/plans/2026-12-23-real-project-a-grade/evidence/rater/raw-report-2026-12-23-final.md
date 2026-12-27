# Independent external rating — frozen tree and Ledgerly validation (2026-12-23)

## Snapshot rated

| Object | SHA / digest | Verification |
|---|---|---|
| Kit repo `D:/Github/skills` | `eb5e88cd62ab65ee832e70de16daff6645282687` | `git rev-parse HEAD` matched; `git status --short` clean |
| Ledgerly `D:/Github/skills-e2e-project-2026-12-23` | `43c208c8f0e1a600855480df851127c756bf5d07` | `git rev-parse HEAD` matched; clean working tree |
| Release archive `D:/Github/skills-2026-12-23.zip` | SHA-256 `7b681d0bf9f5757378edb4e2f9da755d5a69d3d1f9fa3df831057138833cbaf8` | 3,251,954 bytes; 459 entries/459 files; 19 `SKILL.md`; `unzip -t` no errors; `zipfile.testzip()` `None` |
| Sidecar `D:/Github/skills-2026-12-23.zip.sha256` | Same SHA-256 | Matches archive; metadata claims size/entries/parity verified independently |

Independence statement: **my criterion scores were formed and written in the table below before opening `RATING.md`, `RATING-EVIDENCE.md`, any rater raw report, or any prior score table.** Prior figures were incidentally visible in current docs and evidence read during the inspection (`README.md`, `HANDOVER.md`, `activeContext.md`, `evidence/live/summary.md`, `evidence/e2e/ledgerly-summary.md`); I did not use them as a target or anchor. Post-score comparison to prior ratings is recorded after the independent table.

## Method and commands run

All checks were read-only or ran in temporary directories; no repo files were edited, no push or paid/live model call was made, and no real home was touched.

### Kit

- `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` → **321 passed, 0 failed**, exit 0.
- `python scripts/verify.py --check docs` → **75 passed, 0 failed**, exit 0.
- `python scripts/verify_feature.py 2026-12-22-mega-improvement` → **11 PASS** (F1–F11), exit 0.
- `python scripts/eval_skills.py --static` → **66/66**, exit 0; `--outcome` → **7 passed, 0 failed, 0 pending**, exit 0.
- `python scripts/sync-skills.py --check` → `OK: 17 bundled skills, 2 sources, 17 description overrides, 0 pending pin(s); lockfile bodies and descriptions match`, exit 0.
- `python scripts/validate_memory_bank.py .` → **94 passed, 0 failed**, exit 0.
- `bash -n` on `install.sh`, `scripts/*.sh`, `evals/*.sh` → all exit 0; `python -m py_compile install.py scripts/*.py` → exit 0.
- Installer smoke in temp dirs: `--target all` produced 17 omp, 17 claude, 27 codex (17 skills + 10 wrappers), 27 antigravity, 27 project dirs; stderr emitted cwd warning. `--target project --payload` produced 17 skill dirs/17 `SKILL.md` (no wrapper pollution), 10 `.opencode/commands`, 10 `.agents/commands`; payload `--static` 48/48, `--outcome` 7/0/0, bank validator 8/0; generated `verify-ledgerly` then `--static` still 48/48; no-clobber preserved modified `PIPELINE.md`; `--force` replaced it; paths with spaces passed; `--dry-run` wrote 0 files.
- Archive: SHA-256 matched sidecar; `unzip -t` → `No errors detected`; Python `testzip()` → `None`; 459/459, 19 `SKILL.md`, no `.git`/`__pycache__`/`.pyc`/`.zip` entries; extracted archive vs `git archive eb5e88c` → 459 files each, **0 missing, 0 extra, 0 byte diffs**.
- Preserved A/B artifacts: `MANIFEST.md` has 193 rows plus itself = 194 files; every listed size and SHA-256 matched; manifest SHA-256 `cd62b902c7502a7fd87e6d7aff93dc418e2994019dbe9805e42dbd8118daa29d`. All 12 run dirs: exit 0, existing-suite rc 0, hidden-test rc 0, no `skill://` reads; `session.err` in some runs contains only benign `Still starting ...` startup notes. Hidden tests are substantive and target service/CLI/HTTP behavior. `sessions/harness-session-b.jsonl.gz` contains `skill://grilling`; session A has none.
- Live result tables parsed independently: full run = 68 cases / 204 trials, 68/68 cases ≥0.5, **204/204 correct**; second-model subset = 12 cases / 24 trials, **11/12 cases ≥0.5, 18/24 correct, 2 parsed wrong, 4 unparseable, one 0/2**. Result-file SHA-256s: full `6db28b4a...`, second model `90d1cb99...`; both match evidence copies.
- Adversarial stale-claim probes against `scripts/verify.py`: `historical ... but task-level A/B is still parked`, `remains deferred for future sessions`, and `parked; multi-model follow-up planned` are **not flagged**; `The live eval completed; the run never happened` is **not flagged**. Selected probes still work, but the checks are lexical and bypassable.

### Ledgerly

- `PYTHONDONTWRITEBYTECODE=1 python scripts/check.py` → `Compiled 17 Python files in memory`, **60 tests OK**, CLI smoke passed, `All checks passed`, exit 0.
- `python -m unittest discover -s tests` → **60 tests OK**, exit 0; `node --check web/app.js` → exit 0.
- `python scripts/verify_feature.py memory-bank/plans/2026-12-23-csv-export` → **F1–F10 PASS**, exit 0.
- `python scripts/eval_skills.py --static` → **48/48**, exit 0; `--outcome` → **7/0/0**, exit 0; `validate_memory_bank.py .` → **31/0**, exit 0.
- `git status --short` clean; no `__pycache__` dirs. No broken relative Markdown links found in README/docs/GLOSSARY (10 Markdown files checked).
- Evidence pack byte parity: all 28 compared files (24 plan files + 3 docs/ADRs + generated skill) are byte-identical to Ledgerly final commit; 24/24 plan files present in the pack.
- `docs/FEATURE_REQUEST.md` preserves the original request and records deviations; manual visual/mobile and spreadsheet checks are explicitly `Manual: not performed (parked; no human operator)`; scripted 390x844 Chrome result JSON records a real overflow found before the `.layout` fix and pass after.

## Independent criterion scores (written before opening prior rating files)

| # | Criterion | Weight | Score | Evidence and rationale |
|---|---|---:|---:|---|
| 1 | Workflow architecture and artifact model | 15 | **14.0** | Clear RULES → seven-stage pipeline with artifacts/gates, two playbooks, 10 commands, templates, fail-closed `features.json`, fresh-context Verify requirement, playbook-to-todo skip recording and correction ladder. Ledgerly executes the full chain from discovery through fresh review, remediation, convergence and closure. Deductions: procedure is repeated across RULES/PIPELINE/playbooks/commands and depends partly on prose conventions; over-heavy meta-artifact overhead. |
| 2 | Install and distribution | 15 | **14.0** | Independent temp smoke passed all five targets + `all`, project payload with 17 skills and 10+10 commands, no wrapper pollution, no-clobber/force/dry-run/spaces guards, stdlib/copy-only behavior, Windows PowerShell/Git Bash/WSL and real Bash 3.2.57 evidence, exact archive parity and sidecar. Deductions: real macOS/Docker/remote CI and live Codex/AntiGravity runtime remain unrun (honestly parked); `--target all` writes project `.agents` into cwd by design (warned). |
| 3 | Verification and evidence integrity | 20 | **17.0** | Strong sensor and genuine red/green process: 321 kit checks, mutation fixtures, fail-closed gates, installer/payload tests; Ledgerly 60 tests, 10 gates, byte-identical evidence pack; 193-row artifact manifest fully verified; archive integrity/parity exact. Deductions: full 68×3 and second-model live eval preserve only aggregated result tables, not raw model responses, so parsing cannot be independently audited; harness docs mislabel all bullet lines (362/370) as “skills” when the `<skills>` block has 286/294 entries (the +8 delta is real); stale-claim checks are bypassable lexical heuristics. No P0 integrity defect found. |
| 4 | Skill quality and provenance | 15 | **13.5** | 17 skills pinned to full SHAs, lockfile tree/body hashes checked, deterministic overrides, per-skill LICENSE and metadata, no body edits, compact skills with progressive references, 4,543/5,000 description budget. Deductions: upstream provenance was not network-re-verified in this environment (self-recorded lock hashes); local descriptions are engineered partly for the trigger eval; task-level value of skills is not demonstrated (no skill reads in A/B kit runs). |
| 5 | Context economy | 10 | **8.5** | Slim `activeContext.md` (32 lines/~4 KB), 127-line HANDOVER, staged reading, short skills, separate plan artifacts, <20 SESSION entries so no archive needed. Deductions: `SESSION.md` is 373 lines/53 KB, `verify.py` is a 3,878-line/147 KB monolith, README 244 lines; repeated prose and large evidence/plan surface raise onboarding and maintenance context cost. |
| 6 | Continuity and memory bank | 10 | **9.0** | Complete bank with recovery instructions, dated append-only SESSION, logs, master plan, handoff/retro, verified entries and current next action; Ledgerly continuity survives fresh review/remediation; snapshot/history handling explicit. Deductions: SESSION is large; Ledgerly `plan.md` still carries a stale “follow-up fresh-context re-review is pending” line after the completed re-review (later records supersede it); historical entries retain old statuses. |
| 7 | Documentation honesty and maintainability | 10 | **8.5** | Unusually honest limits, parked items, manual-vs-scripted separation, historical snapshot labels, explicit null lift and no Grade A claim; fresh review caught and fixed real defects. Deductions: docs repeatedly drifted and required several stale-claim cleanup rounds; `scripts/verify.py` bakes in prose phrases/counts and regexes, making it fragile; the harness 362/370 mislabel and stale Ledgerly `plan.md` line show residual drift risk. |
| 8 | Eval realism | 5 | **3.5** | Real paid calls, pinned models, 68×3 trigger eval, second-model subset, real harness session, and task-level A/B with hidden tests and preserved raw data are real evidence. But the main trigger eval is a synthetic 17-choice menu, the second model covers only 12 cases, the A/B shows 0.0 pp lift with ceiling tasks and zero skill reads in kit runs, and there is no multi-model/end-to-end task lift or live Codex/AntiGravity macOS/Docker coverage. Limits are honestly stated. |

**Total: 88.0 / 100 — Grade B** (80–89 band; not A).

**Confidence:** Medium-high. **Deciding criteria:** Verification/evidence integrity (17/20) and eval realism (3.5/5) keep the result below A; the largest concrete defects are missing raw live-trigger transcripts, the 286/294-vs-362/370 harness skill-count mislabel, and the remaining absence of demonstrated task-level skill lift.

## Key findings and risks

| Severity | Finding | Impact / disposition |
|---|---|---|
| P0 | None found | No fabricated archive, broken gate, failing Ledgerly test, dirty tree or false Grade A claim observed. |
| Medium | Live trigger results contain only aggregate tables; raw model stdout/responses are not preserved by `eval_skills.py --live` or stored in evidence. | Parser, error classification and “204/204” cannot be independently re-audited; recorded hashes only prove table identity. A/B and harness raw artifacts partly compensate. |
| Medium-Low | Harness evidence says control render has “362 bundled skills” and kit render “370 entries”; actual `- ` lines are 362/370, but the `<skills>` block has **286/294** skill entries. | The +8 kit skills and `skill://grilling` observation are correct, but absolute counts in `harness-2026-12-23.md`, `MANIFEST.md`, and related summaries are inaccurate. |
| Low-Medium | Stale-claim detectors in `scripts/verify.py` are segment-level regexes with broad skip words (`historical`, `future`, `multi-model`) and can miss contradictory current claims. | Adversarial probes bypass them; documentation honesty still depends on manual review. |
| Low | Ledgerly `memory-bank/plans/2026-12-23-csv-export/plan.md` says follow-up fresh-context re-review is pending although `verification.md`, `convergence.md`, `activeContext.md`, and `review-fresh.md` record it completed. | Local stale status line; final closure records are otherwise coherent. |
| Low | `scripts/verify.py` is a 3,878-line monolith with many phrase/count assertions; docs have large duplicated surface (SESSION 53 KB, evidence/plan volume). | Maintainability and future drift risk; still passes all current checks. |
| Low | Upstream SHA pins and lockfile body hashes were verified only offline; no network re-fetch of upstream repositories was performed. | Provenance is internally consistent and license-complete, but external source availability was not independently confirmed here. |
| Parked (explicit) | macOS, Docker Linux runtime, remote CI/push, live Codex temp-home skill load and AntiGravity CLI, human manual Ledgerly visual/mobile and spreadsheet-open checks, further paid evaluations/new external rating. | Honest parked items; not counted as verified evidence and not treated as defects unless claimed. |
| Limitation | Task A/B: 6/6 vs 6/6 (0.0 pp lift), ceiling effect, zero skill reads in kit arm; single model. | Evidence supports “no harm/regression on these tasks”, not skill lift. |

## Parked / unverified items

- Live Codex/AntiGravity runtime and Codex temp-home skill discovery (recorded as blocked/unobservable).
- macOS runtime, Docker Linux runtime, remote CI matrix and any push.
- Human manual Ledgerly visual/mobile inspection and spreadsheet-open checks (`Manual: not performed`, no human operator).
- Further paid model evaluations and a new external fresh-context rating (separate approval/pinned model; this report is the requested independent rating).
- Live upstream re-fetch of the 17 skill sources.

## Next actions

1. Preserve raw model stdout/tool-call transcripts for live trigger evals (or at least per-case raw responses and parser errors) next time a paid run is approved.
2. Correct the harness render counts to 286/294 skills (or state the 362/370 figure explicitly as total bullet lines) in `harness-2026-12-23.md`, `MANIFEST.md`, and any summaries that repeat it.
3. Fix the stale “re-review pending” sentence in Ledgerly `plan.md` (append a correction rather than rewriting history if append-only practice is preferred).
4. Tighten stale-claim checks to scope historical/skip words to the claim itself, add the adversarial cases above, and reduce phrase-count coupling in `verify.py` where behavioral checks can replace it.
5. Keep the archive sidecar workflow (external checksum, build from frozen committed tree via `git archive`); no rebuild is needed for this report.

## Post-score comparison and rater-audit inspection

*This section is appended only after the independent table above was written; it does not change any score.*

After fixing the independent table (88.0/B), I inspected the recorded files to check the audit trail:

- `RATING.md` / `RATING-EVIDENCE.md` record the current prior re-rating as **86.5/100 (B)** on frozen `4253dd70d087441b4318253f845d10e26ec9e3c2` (criteria 14/13.5/17/13.5/8.5/8.5/8/3.5), with prior external 84.0/B at `f95dfe4` and plain-agent 85/B at `25a8f63` historical. That prior report predates the final frozen tree I rated (`eb5e88c`); it is not the same snapshot.
- `evidence/rater/prompt-2026-12-23-rerating.md` matches the task prompt used for this evaluation. `metadata-2026-12-23-rerating.md` records session `external-rater-2`, `omp/19.8.9`, model `opencode-go/deepseek-v4.1-flash` (high effort), one turn/262 records, the same rated SHAs, and the isolation rule. I independently checked `history://external-rater-2` (1 turn, 262 records, 2026-12-23 06:29–06:39), the raw-report SHA-256 `ec9f0974cb18e2f6ee06e99d8b4638268f2a3d4ee08cc1ce5b4936da952e9688`, and its criteria sum (86.5). The first external metadata similarly records session `external-rater`, 106 records, raw report SHA-256 `af6cedfb...`; both are internally consistent.
- Comparison of independently formed scores: identical on Workflow (14/15), Verification (17/20), Skill quality/provenance (13.5/15), Context economy (8.5/10), and Eval realism (3.5/5); my scores are 0.5 higher on Install/distribution (14 vs 13.5), Continuity (9 vs 8.5), and Documentation honesty/maintainability (8.5 vs 8). These differences reflect my direct verification of final-commit archive parity (0 diffs, matching external sidecar), clean final tree state, and current stale-claim/parked-item handling; they were not tuned to match the prior report. Total **88.0/B** vs prior **86.5/B** on the earlier snapshot.
- The prior report's stale-doc findings at `4253dd7` were real for that snapshot; the final tree I inspected contains the round-3 fixes, the final review append, and the final-commit archive. My remaining findings are the narrower current-tree issues listed above (missing raw live-trigger responses, the 286/294-vs-362/370 harness label error, bypassable lexical stale-claim checks, and the stale Ledgerly `plan.md` re-review line).
- Rater audit trail is adequate: prompt, metadata, session history, raw-report hash and frozen snapshot SHAs are present and consistent. No prior raw report was edited, and my report was created only at the permitted path.
