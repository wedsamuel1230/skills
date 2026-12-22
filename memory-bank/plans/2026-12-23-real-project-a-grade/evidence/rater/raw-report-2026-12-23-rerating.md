# Independent re-rating — external fresh-context AI evaluator (2026-12-23)

## Rated snapshots

- **Kit:** `D:/Github/skills` at commit `4253dd70d087441b4318253f845d10e26ec9e3c2` (`git rev-parse HEAD` verified matching; working tree clean before review).
- **Validation vehicle:** `D:/Github/skills-e2e-project-2026-12-23` (Ledgerly) at final local commit `43c208c8f0e1a600855480df851127c756bf5d07` (`git rev-parse HEAD` verified matching; clean tree, no caches or untracked files).
- **Release archive:** `D:/Github/skills-2026-12-23.zip` — 693,546 bytes, 262 entries/files, 19 `SKILL.md`, SHA-256 `311242d4a85ad04a6e7b272fa3c154d6fa21533a82c2a84d593d5da58fc97ab5`. Built from frozen source commit E `c97f5e50df60ccfb6b782e940ed492eb03c6a584`; current HEAD `4253dd7` adds only two post-build documentation commits (F checksum record, G final review append).

Independence statement: these scores were formed from the actual tree, artifacts and commands I ran, and fixed before opening `RATING.md`, `RATING-EVIDENCE.md` or the prior raw report. Prior numeric values appeared incidentally in plan/verification metadata while inspecting the tree; I did not use them to set scores and did not adjust any score after the comparison. No code, docs, skills or Ledgerly files were edited; no push; no paid/live model calls; installer/payload checks used temporary directories. Only this report was written.

## Method and commands actually run

### Kit (`D:/Github/skills`)

| Command / check | Observed result | Exit |
|---|---|---:|
| `git rev-parse HEAD` / `git status --porcelain=v1` | `4253dd70d087441b4318253f845d10e26ec9e3c2`; clean | 0 |
| `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` | `315 passed, 0 failed` (includes static/outcome and F1–F11) | 0 |
| `python scripts/verify.py --check installer` | `53 passed, 0 failed` | 0 |
| `python scripts/verify.py --check verification` | `50 passed, 0 failed` | 0 |
| `python scripts/verify.py --check docs` | `69 passed, 0 failed` | 0 |
| `PYTHONDONTWRITEBYTECODE=1 python scripts/verify_feature.py 2026-12-22-mega-improvement` | F1–F11 `PASS`, `feature: 2026-12-22-mega-improvement` | 0 |
| `python scripts/eval_skills.py --static` | `static: 66/66 checks passed, 0 failed` | 0 |
| `python scripts/eval_skills.py --outcome` | `outcome: 7 passed, 0 failed, 0 pending` | 0 |
| `python scripts/sync-skills.py --check` | `OK: 17 bundled skills, 2 sources, 17 description overrides, 0 pending pin(s); lockfile bodies and descriptions match` | 0 |
| `python scripts/validate_memory_bank.py .` | `90 passed, 0 failed` | 0 |
| `bash -n install.sh scripts/*.sh` | all 5 OK (`install.sh`, `find_python.sh`, `verify.sh`, `verify-feature.sh`, `eval-skills.sh`); evidence also records `evals/eval-behaviour.sh` 6/6 | 0 |
| `python -m py_compile install.py scripts/*.py` | OK; generated `__pycache__` removed; final status clean | 0 |
| All-Markdown relative link scan (my own resolver) | 0 missing local links/images | 0 |
| Cache/stray scan | no `__pycache__`, `*.pyc`, `.DS_Store` or temp files | 0 |

### Installer/payload smoke in temporary directories

- `--target all --home <tmp>` from temp cwd: exit 0; omp 17 skills + 10 commands, claude 17 + 10, codex 27 dirs (17 + 10 wrappers), antigravity 27, project 27 + 10 raw commands. Stderr note warns that `project` writes under cwd.
- Standalone `--target project`: exit 0; stderr note documents cwd destination, 17 skills + 10 wrappers + 10 raw commands.
- `--dry-run`: exit 0; 0 files written.
- No-clobber: sentinel `CUSTOM.txt` preserved; exits 0 with `skip existing`. `--force`: exit 0; replaces skill folder and removes sentinel.
- Spaced paths: `--target project` and `--target project --payload "<spaced dir>"` both exit 0; 17 skills, 10 `.opencode/commands`, 10 `.agents/commands`.
- Primary `--target project --payload <tmp project>`: exit 0; `.agents/skills` = exactly the 17 bundled skills (0 wrapper dirs), 10 `.opencode/commands` + 10 `.agents/commands`, 12 templates, payload scripts/evals/bank. Payload `eval_skills.py --static` = `48/48`; `--outcome` = `7/0/0`; bank validator = `8/0`. After generating `verify-ledgerly`, static remains `48/48` (generated `verify-*` excluded from bundled membership).

### Live/evidence artifacts inspected (not re-run)

- DeepSeek full result: independently parsed `evals/results-live-2026-12-23.md` — 68 rows = 68 trigger case IDs, all `3/3`, 3 valid choices per case, no `?`, 17 skills average 1.00, 0 semantic mismatches. 204/204 trials. SHA-256 `6db28b4a6bf4d31deaf4c98e9639dda155fec334280cb13c68a4a30be5e13bdb`; evidence copy byte-identical.
- gpt-4o-mini subset: independently parsed 12 cases × 2 trials = 24 trials: 18 correct, 2 parsed wrong, 4 unparseable (`?`), 11/12 cases ≥0.5, one 0/2 (`domain-modeling-pos-en-extra-train`). SHA-256 `90d1cb99ab420f1cf665f5deb91695236b5d5d494f434cc418a5402fa666f854`; evidence copy byte-identical.
- Bash 3.2 evidence: all six recorded wrapper hashes match current files; recorded counts (syntax 6/6, installer 53/0, verification 50/0, static 66/66) match current categories; binary was not replayed (built in ephemeral WSL `/tmp`).
- Zip: `unzip -t` → `No errors detected in compressed data`; `zipfile.testzip()` → `None`; `diff -r` against `git archive c97f5e5` export → exit 0 (0 diffs). Old 2026-12-22 zip untouched (not modified by this review).
- Rater audit trail: raw report SHA-256 `af6cedfbf09b08b1d4a4d17af7946969dbe3c5d602b9479f962907acbeb04718` matches metadata; prompt/metadata present; all referenced review/remediation SHAs exist in local history.

### Ledgerly (`D:/Github/skills-e2e-project-2026-12-23`)

| Command / check | Observed result | Exit |
|---|---|---:|
| `git rev-parse HEAD` / status / cache scan | `43c208c8f0e1a600855480df851127c756bf5d07`; clean; no caches | 0 |
| `PYTHONDONTWRITEBYTECODE=1 python scripts/check.py` | `Compiled 17 Python files in memory.`; `Ran 60 tests ... OK`; CLI help smoke passed; `All checks passed.` | 0 |
| `python -m unittest discover -s tests -v` | `Ran 60 tests ... OK` | 0 |
| `node --check web/app.js` | no output | 0 |
| `python scripts/verify_feature.py memory-bank/plans/2026-12-23-csv-export` | F1–F10 `PASS`, `feature: 2026-12-23-csv-export` | 0 |
| `python scripts/eval_skills.py --static` | `static: 48/48 checks passed, 0 failed` | 0 |
| `python scripts/eval_skills.py --outcome` | `outcome: 7 passed, 0 failed, 0 pending` | 0 |
| `python scripts/validate_memory_bank.py .` | `31 passed, 0 failed` | 0 |
| Evidence-pack parity | `diff -qr` on 24/24 plan files = 0 diffs; 3/3 docs and generated `verify-ledgerly/SKILL.md` byte-identical; Link scan 0 missing | 0 |

Gate helper inspection: `verify_gates.py` F1–F7/F10 are behavioral (CSV parsing, raw subprocess bytes, live HTTP headers/status/error mapping, file bytes); F8 is source-wiring plus recorded Chrome CDP evidence, F9 is docs consistency. The fresh review/re-review chain and remediation commits exist and are reflected in current files. Manual visual/mobile and spreadsheet-open checks are explicitly `Manual: not performed (parked; no human operator)`.

## Independent criterion scores

| # | Criterion | Weight | Score | Evidence and reasoning |
|---|---|---:|---:|---|
| 1 | Workflow architecture and artifact model | 15 | **14.0** | `RULES.md` (27 lines), `PIPELINE.md` (7 stages with owners/artifacts/gates), 10 commands, 12 templates, both playbooks. Ledgerly exercised the full chain: discovery with cited research/ADRs, spec, 5 vertical tickets, TDD build, 10 gates, convergence, fresh review (F1–F7), remediation, re-review, handoff/retro, generated verification skill. Deductions: `implement-spec` integration-branch flow and per-ticket code-review were not exercised (honestly recorded as skipped); `/pipeline` autoload and interactive owner approval unavailable in harness; manual UI parked; some procedure duplication. |
| 2 | Install and distribution | 15 | **13.5** | Independently verified all targets, payload, 17 skills/no wrapper pollution, 10+10 commands, dry-run/no-clobber/force/spaces, generated `verify-*` exclusion; PowerShell 5.1/pwsh 7/Git Bash/WSL evidence; real GNU Bash 3.2.57 Linux proof; zip integrity and 0-diff parity vs E. Deductions: macOS runtime, Docker Linux, and remote CI matrix remain unexecuted; zip is from E (final G adds only documented post-build checksum/review text; disclosed); `evidence/runtime-2026-12-23.md` still says Bash 3.2 parked. |
| 3 | Verification and evidence integrity | 20 | **17.0** | Strong sensor: 315/0 including behavioral mutation/fail-closed/fake-`omp`/fake-runtime fixtures; Ledgerly 60 tests, 48/48, 7/0/0, 31/0 and pack byte parity independently reproduced; fresh review/re-review with remediation and red-before-green claims; hashes and zip parity verified. Deductions: A/B is summary-only (hidden test code and raw per-run outputs not preserved), harness JSONL is ephemeral (only excerpts kept), 204 live calls are verified only as recorded Markdown consistency; several checks remain text-presence; stale claims escaped the docs detector. |
| 4 | Skill quality and provenance | 15 | **13.5** | 17 skill bodies pinned to full upstream SHAs; `sources.lock.json` body/tree hashes pass `sync-skills.py --check`; deterministic description overrides with negative boundaries and Cantonese/mixed triggers; 4,543/5,000 char budget; per-skill LICENSE and `openai.yaml`; symlink-safe sync and reviewed PR-only workflow; trigger evals and documented limits. Deductions: skill efficacy is upstream prose and not outcome-evaluated; 1.00 trigger rate is a single-model synthetic menu; second model immediately exposes errors (18/24, one 0/2); upstream commits were not re-fetched independently (no network). |
| 5 | Context economy | 10 | **8.5** | Slim always-on layer (`RULES.md` 27 lines/1.8 KB, `AGENTS.md` 38 lines, `PIPELINE.md` 161 lines), payload README 62 lines, activeContext 35 lines/3.9 KB, description budget ~1.1K tokens. Deductions: fast path includes 46.3 KB/332-line SESSION; root README 14.9 KB; large evidence/plan/rating surface; repeated stage rules across RULES/PIPELINE/playbooks. |
| 6 | Continuity and memory bank | 10 | **8.5** | Ledgerly bank validates 31/0; fresh recover/resume evidence, handoff, retro, archive >20 test, append-only SESSION, 90/0 kit bank; activeContext/plan/review chain. Deductions: kit `projectbrief.md` and `master-plan.md` still carry stale parked A/B and 85/B current-state wording; `evidence/live/summary.md` and e2e/runtime summaries stale; activeContext still points to “re-review of commit F” after the review was committed in G; SESSION size/dedup concerns. |
| 7 | Documentation honesty and maintainability | 10 | **8.0** | Main docs/parked lists are mostly accurate; no Grade A/new-score claim; prior rating historical; no fabricated evidence/false gate pass found; zip limitations disclosed. Deductions: shipped `README.payload.md:62` (also inside the release zip) falsely says task-level A/B, external fresh rating and rebuild of the release zip remain parked/deferred; `pages/skills-pipeline.html` still headlines 85/B and says A/B/rating/zip parked; bank projectbrief/master-plan and older evidence summaries repeat stale A/B/Bash-3.2/rating/zip states; 3,702-line `verify.py` monolith with heuristic/text checks and a stale-claim detector that misses these claims. |
| 8 | Eval realism | 5 | **3.5** | Real bounded 68×3 trigger eval on pinned `deepseek-v4.1-flash` (validated 204/204, 17 skills 1.00), second-model 12×2 subset with honest failures/limits, harness-level omp session where `skill://grilling` was loaded and followed, and task-level A/B 12 runs with honest 0.0 pp lift. Deductions: A/B cannot isolate skill effect because 0/6 kit runs read any skill; small ceiling tasks; single model/harness; synthetic menu saturates; hidden tests/raw transcripts not preserved; no positive outcome-lift evidence. |
| | **Total** | **100** | **86.5** | **Grade B (80–89)** |

**Total: 86.5 / 100 — Grade B. Confidence: medium-high. Deciding criteria:** **Install and distribution (13.5/15)** and **Verification and evidence integrity (17/20)** — remaining distribution/runtime gaps (macOS/Docker/remote CI) and limited auditability of A/B/live artifacts cap the grade, reinforced by stale current-state claims in shipped/secondary docs and no demonstrated skill outcome lift. No P0 integrity defect found (no fabricated evidence, false pass, or unrecorded live/remote claim).

## Key findings and risks

| Severity | Finding |
|---|---|
| Medium (honesty/docs) | **Stale false parked/current claims remain in shipped and current-state docs.** `README.payload.md:62` (also inside `D:/Github/skills-2026-12-23.zip`) says “Task-level A/B, live Codex/AntiGravity, remote CI/push, external fresh rating and rebuild of the release zip remain parked/deferred”; A/B/null-lift, the 84.0/B rating and the 2026-12-23 zip all exist. `pages/skills-pipeline.html` (lines 1183–84, 1185, 1189, 1352, 1432, 1436) still headlines 85/B and calls A/B/rating/zip parked. `memory-bank/projectbrief.md:31,36,38` and `master-plan.md:16` carry stale A/B/85-B states; `evidence/live/summary.md:21`, `runtime-2026-12-23.md:19`, and `e2e/ledgerly-summary.md:92-94` are stale snapshots not marked historical. The docs stale-claim detector only covers live-eval claims and missed these. |
| Medium (evidence gap) | **A/B evidence is summary-only.** The report records methodology, prompts, injection diff, hidden-test descriptions and aggregate table, but hidden test code and raw per-run transcripts/outputs are not in the tree; harness JSONL was ephemeral (only excerpts preserved); live 204 results are self-reported Markdown. Claims are internally consistent and hashes match, but independent re-derivation of the A/B outcomes is not possible. |
| Medium (distribution gap) | **macOS, Docker Linux and remote CI remain unexecuted.** Bash 3.2.57 Linux and Windows/WSL paths are now well evidenced; the CI workflows are static only and no run IDs exist. The new zip is built from commit E, while final HEAD G adds checksum and final-review docs (disclosed two-commit freeze; zip cannot contain its own checksum, but is not a full HEAD export). |
| Low (continuity) | **Final state pointer lags HEAD by one commit.** Actual HEAD is `4253dd7` (G), but `activeContext.md` still says next step is fresh re-review of commit F and SESSION/log end at commit F; G commits the appended final review (`kit-review-fresh.md`) without updating the bank. The zip also therefore lacks the final review append. |
| Low (maintainability) | **`scripts/verify.py` is 3,702 lines/137 KB**, with hard-coded counts/dates, text-presence checks, and a heuristic stale-claim detector. It is thorough but costly to review and missed stale A/B/rating/zip claims; splitting it by category and broadening current-state assertions would reduce drift. |
| Low (context) | Documentation volume and duplication: 46 KB SESSION, 15 KB README, repeated procedure text; context economy is good in the always-on files but heavy across fast-path/evidence docs. |
| Info (strong points) | Independent installer/payload smoke, 315/0 sensor, 60 Ledgerly tests, 10 gates, 48/48 static, 7/0/0 outcome, 31/0 bank, evidence-pack byte parity, zip integrity/parity, live-artifact arithmetic and wrapper hashes all verified. Fresh review/re-review found and closed real defects (Windows CLI CRLF/newline mutation, wrapper pollution, generated verify-* count, stale live claims). |

## Parked / unverified items (not counted as verified)

- macOS runtime; Docker Linux runtime; remote CI/push (needs owner confirmation) — parked/unexecuted.
- Live Codex temp-home skill load (auth/403; OS-profile skill root resolved) and AntiGravity runtime (CLI absent) — parked.
- Human manual Ledgerly UI visual/mobile and spreadsheet-open checks — `Manual: not performed (parked; no human operator)`.
- New external re-rating (beyond this report), further paid model calls, multi-model task A/B — deferred/require approval; not run here.
- Real Bash 3.2 binary was not replayed (ephemeral WSL build); evidence consistency checked via hashes and current counts only.
- Live 204 trials were not re-run (instructed not to run paid calls); only artifact consistency was checked.

## Next actions

1. Correct stale current-state claims in `README.payload.md`, `pages/skills-pipeline.html`, `memory-bank/projectbrief.md`, `master-plan.md` and mark old evidence summaries (`live/summary.md`, `runtime-2026-12-23.md`, `e2e/ledgerly-summary.md`) as historical snapshots; extend the docs check to guard A/B/rating/zip status, not only live-eval phrasing.
2. Update `activeContext.md`, SESSION/log and final-state pointers to commit G (or rebuild a final release from the new HEAD if a full-HEAD archive is desired, recording zip checksum outside the archive).
3. Preserve A/B hidden tests and raw per-run outputs/transcripts (or a reproducible script) so the A/B and harness evidence can be independently audited.
4. Run the remote CI matrix and macOS/Docker checks when push/host access is approved; record run IDs and conclusions.
5. Continue outcome/realism work with harder, non-ceiling tasks that actually trigger skill reads, plus a second-model full trigger run; retain the current honest null-lift reporting.
6. Consider splitting `verify.py` into category modules and replacing remaining heuristic text checks with behavioral/current-state assertions.

## Comparison with previously recorded ratings

After the independent table was fixed, I opened `RATING.md`, `RATING-EVIDENCE.md` and the prior raw report. The prior recorded rating was **84.0/100 (B)** on frozen `f95dfe4` (criteria 14 / 12.5 / 17 / 13 / 8 / 8.5 / 8 / 3). My independent total on the current tree is **86.5/100 (B)**. The increase reflects round-2 evidence: Install +1.0 (real Bash 3.2 Linux, rebuilt/integrity-verified zip), Skill +0.5 (second-model evidence/limits), Context +0.5 (trimmed activeContext/HANDOVER, though SESSION remains large), Eval +0.5 (harness session, A/B null lift, second-model subset). Verification, Continuity, Docs and Workflow remain at 17, 8.5, 8 and 14 respectively because of the remaining auditability gaps and the stale current-state claims documented above. No score was changed to match the prior report; the grade remains B, with no P0 integrity defect found.

*Report written 2026-12-23. No existing files were modified; this file is uncommitted.*
