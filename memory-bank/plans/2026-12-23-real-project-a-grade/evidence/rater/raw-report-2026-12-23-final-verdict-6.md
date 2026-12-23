# Independent external final verdict — snapshot AB (`ca02cf9`)

**Evaluation date:** 2026-12-23
**Evaluator:** independent external fresh-context rater (no part in building or reviewing the changes)
**Snapshot evaluated:** `D:/Github/skills` at `ca02cf9209097beda0d08ddb42d4dd7b6764f48a` (commit AB; `git rev-parse HEAD` matched; tracked tree clean)
**Ledgerly vehicle:** `D:/Github/skills-e2e-project-2026-12-23` at `49c3cc0e887b6f1645d3e624f6ae221c31c6cede` (HEAD matched; dirty status empty; no caches)
**Release archive:** `D:/Github/skills-2026-12-23.zip` + external sidecar `D:/Github/skills-2026-12-23.zip.sha256`
**Scope/constraints:** read-only inspection; no code/document/skill/Ledgerly/archive edits, no push, no paid/live model calls; temp dirs only for installer/payload/archive comparisons; no real home/root modified. Only this report file was created. (Evaluation-side py_compile/pycache was removed; final tracked/ignored status is clean apart from this report.)

## Independence statement

The independent criterion table and total below were formed from the actual AB tree, evidence files, and commands I ran **before** opening `RATING.md`, `RATING-EVIDENCE.md`, `docs/rating-history.md`, or any prior raw rater report. Exposure note: required plan/evidence inspection (`plan.md`, `tickets.md`, `evidence/docs-trim-2026-12-23.md`, README/HANDOVER excerpts, and `verify.py` output) surfaced prior score/rating text; I ignored those values when scoring. Comparison against prior recorded ratings is appended only after the independent table.

## Commands run and observed results

### Kit gates and verification

- `git rev-parse HEAD` -> `ca02cf9209097beda0d08ddb42d4dd7b6764f48a`; `git status --porcelain` empty.
- `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` -> **430 passed, 0 failed** (exit 0; F1–F11 current-plan gates PASS).
- `python scripts/verify.py --check docs` -> **146 passed, 0 failed** (exit 0).
- `python scripts/verify.py --check installer` -> **68 passed, 0 failed** (exit 0).
- `python scripts/verify.py --check real-project` -> **23 passed, 0 failed** (exit 0).
- `python scripts/verify_feature.py 2026-12-23-real-project-a-grade` -> F1–F11 **11 PASS** (exit 0).
- `python scripts/verify_feature.py 2026-12-22-mega-improvement` -> F1–F11 **11 PASS** (exit 0).
- `python scripts/eval_skills.py --static` -> **66/66 passed, 0 failed** (exit 0).
- `python scripts/eval_skills.py --outcome` -> **7 passed, 0 failed, 0 pending** (exit 0).
- `bash scripts/eval-skills.sh --static` -> 66/66 (exit 0).
- `python scripts/sync-skills.py --check` -> `OK: 17 bundled skills, 2 sources, 17 description overrides, 0 pending pin(s); lockfile bodies and descriptions match` (exit 0).
- `python scripts/validate_memory_bank.py .` -> **156 passed, 0 failed** (exit 0).
- `bash -n` on `install.sh`, `scripts/verify.sh`, `scripts/verify-feature.sh`, `scripts/eval-skills.sh`, `scripts/find_python.sh`, `evals/eval-behaviour.sh`, and the recorded live runner scripts -> all PASS.
- `python -m py_compile` on installer/verification/sync/eval scripts -> PASS (generated caches removed).
- Fresh `git clone` of AB into a temp dir: `scripts/verify.py --check docs` -> **146/0**; `--check real-project` -> **23/0**; clone status clean.

### Archive and sidecar

- `sha256sum /d/Github/skills-2026-12-23.zip` -> `89b014991517cd13ed6bca410feca14877521afcb5b034d70341a5f7434017a3`, matching the external sidecar.
- Sidecar metadata (external): size 6,019,823 B; **729 entries / 729 files**; **19 `SKILL.md`** (17 bundled roots + `optional/writing-plans` + copied `evidence/e2e/ledgerly-skill`); source commit **AB**; parity 0 diffs vs AB git archive; no caches/secrets; old 2026-12-22 zip untouched.
- `unzip -t` -> `No errors detected in compressed data` (exit 0); Python `zipfile.testzip()` -> `None`.
- Archive listing confirmed 729 files and exactly 19 `SKILL.md`; no `__pycache__`, `.pyc`, `.zip`, or `.git` members.
- `git archive ca02cf9 | tar -x` vs `unzip` into temp dirs: `find` 729 vs 729; `diff -qr` **0 diffs**; raw per-file sha256 lists **0 lines of diff** (byte-identical, including `install.ps1` CRLF per `.gitattributes`).

### Installer and payload temp smokes (temp `--home`; no real home/root touched)

- `install.py --target all --home <temp home with spaces>` -> exit 0; omp 17 skill dirs + 10 commands, Claude 17 + 10, `.agents/skills` 27, `.gemini/config/skills` 27.
- Standalone `--target project` in a temp project with spaces -> **27 skill dirs**, **10 command files**, no `.opencode/commands`.
- `--target project --payload <same project>` -> **17 skill dirs** under `.agents/skills`, 10 files in `.opencode/commands`, 10 in `.agents/commands`; payload `eval_skills.py --static` **48/48**, `--outcome` **7/0/0**, `validate_memory_bank.py .` **8/0**.
- Dry-run -> no files written under temp home. No-clobber -> sentinel `SKILL.md` preserved; `--force` -> overwritten.
- Dangerous guards (exit 1 before writing, 0 files written): explicit `--dest`, `--commands`, `--payload` each refused for configured `--home`, simulated actual OS `HOME`/`USERPROFILE`, literal `~`, `/`, and `C:/`; refused configured home and simulated actual OS home. `--home C:/` and `--home /` refused in both dry-run and write modes. Valid subdirectories under home allowed (exit 0).

### Recorded live-evidence recount (inspected, not re-run; no paid calls)

- Raw rerun gzip: **204 records**, passed **203**, 0 bad JSON, 0 `?`, 0 errors; results table 68 rows, **203/204** trials, raw/table parity **68/68, 0 mismatches**.
- DeepSeek real-menu gzip: **96 records**, passed **96**, 0 errors; table **96/96**, parity 0 mismatches; 32 cases, 8 model-visible skills, 9 manual-only excluded, 36 skipped cases.
- GLM-5.4 real-menu gzip: **96 records**, passed **95**, 0 errors; table **95/96**, parity 0 mismatches; one false-positive negative (`memory-bank-management-neg-en-train` trial 3 chose the skill; case 2/3, skill avg 0.92, others 1.00).
- Copilot gpt-4o-mini real-menu gzip: **96 records**, passed **69**, errors 27, errored trials 27/96, table **69/96**, parity 0 mismatches (provider token-limit failures; completed trials correct).
- Harness render gzip: control **286** parsed `<skills>` entries / **362** total `- ` bullets (3 preamble bullets), kit **294** / **370**; matches report/docs wording.
- Task A/B: 12 run directories present; report records 12 runs, 6/6 vs 6/6, **0.0 pp lift**, 0 skill reads in 6 kit runs; artifacts 194 files / 2,725,778 B, `MANIFEST.md` sha256 `8335ea2b...` matches; no caches.
- Skill-following #1: 89 files / 1,449,381 B; report null 0/3 vs 0/3 overall (no literal `Round 1`; rubric unchanged; kit `skill://grilling`, control bundled `skill://grill-me`); #2: 89 files / 1,122,448 B; primary 0/3 vs 3/3, full 0/3 vs 2/3, with documented post-hoc bold-marker sensitivity caveat (~2/3 control) and no general-outcome claim.
- implement-spec: 38 files / 678,598 B, manifest hash matches; report is temp-clone (`not production`), 44 tests / 46-46 contract / `check.py` OK, skipped tracker/PR/code-review actions recorded.

### Ledgerly

- `git rev-parse HEAD` -> `49c3cc0e887b6f1645d3e624f6ae221c31c6cede`; status clean; no caches.
- `PYTHONDONTWRITEBYTECODE=1 python scripts/check.py` -> 60 tests OK, CLI smoke OK, `All checks passed.` (exit 0).
- `node --check web/app.js` -> exit 0.
- `python scripts/verify_feature.py memory-bank/plans/2026-12-23-csv-export` -> **10 PASS** (exit 0).
- `python scripts/eval_skills.py --static` -> 48/48; `--outcome` -> 7/0/0; `validate_memory_bank.py .` -> 31/0.
- Pack parity: 24 plan files + 3 docs + 1 generated skill = **28 common files**; **28/28 LF-normalized content equal**, **24/28 raw-byte equal**, 4 EOL-only. (Observed raw-equal: 21/24 plans + 2/3 docs + 1/1 skill.)
- Manual UI/spreadsheet checks remain explicitly parked (`Manual: not performed`); scripted Chrome/CDP evidence recorded.

### Docs/links/hygiene/staleness audit

- Independent relative-link scan over all repo Markdown (105 links): 5 naive hits; all are inside fenced examples or regex snippets (`domain-modeling/GLOSSARY-FORMAT.md` example map; `hook-upstream-diff` regex), not real broken links.
- Repo status clean; no `__pycache__`/`.pyc`/`.zip`/`node_modules` strays. `.gitignore` still ignores caches, `.agents/`, zips.
- Tracked files = 729 (matches archive), `memory-bank` ~7.3 MB, `.git` ~14 MB, 30 files under `evidence/rater` (10 rendered loops), `scripts/verify.py` **246,699 B / 5,950 lines**, `pages/skills-pipeline.html` **204,709 B / 3,641 lines**.
- Stale/false current-doc findings are listed below (zip evidence says Z while actual archive is AB; `memory-bank/techContext.md` still says `no task-level A/B` and `all 17 skills avg 1.00` based on the superseded aggregate file; `docs-trim` metric table is stale relative AB; current plan has no `convergence.md` and `verify.py` allows that).

## Independent criterion table

| # | Criterion | Weight | Score | Evidence / rationale |
|---:|---|---:|---:|---|
| 1 | Workflow architecture and artifact model | 15 | **12.5** | Clear 7-stage RULES/PIPELINE, stage ownership/gates, 10 commands, playbooks, templates, ADRs, plan/research/evidence artifacts, machine `features.json` F1–F11 current + mega plans, fresh-context review chain. Deduct: current plan lacks `convergence.md` though PIPELINE requires it, and `verify.py` explicitly accepts its absence (rule bypass); current-plan gates are largely token/path/hash assertions; sensor is a 246 KB monolith. |
| 2 | Install and distribution | 15 | **14.5** | All five targets + payload work in temp homes; 17 skills / 10 commands (standalone 27 dirs + 10); payload 17/10+10 and 48/48 static, 7/0/0, bank 8/0; dry-run/no-clobber/force/spaces pass; robust root + configured-home + actual OS-home guards verified for all three destination flags and `--home`; archive integrity/parity/hash verified. Minor residual: archive provenance doc mismatch is counted under criterion 7, not installer function. |
| 3 | Verification and evidence integrity | 20 | **17.5** | 430/0 full verify, docs 146/0, installer 68/0, real-project 23/0, fresh-clone docs 146/0, both feature plans 11/11, static 66/66, outcome 7/0/0, sync/bank pass; archive 729-entry parity and SHA verify; raw JSONL vs results parity 0 mismatches on all four live runs; artifact counts/hashes and Ledgerly 60 tests/10 gates reproduce. Deduct: in-tree archive evidence contradicts the actual AB archive/sidecar; large regex/hardcoded sensor; runtime proofs and live runs are inspected recorded evidence, not re-executed. |
| 4 | Skill quality and provenance | 15 | **13.5** | 17 skills, 16 upstream verbatim bodies + declared description overrides, 17/17 commits/folder trees recorded as verified online, 16/17 upstream-identical bodies, intentional hook local fork documented in detail (6 content diffs, 17 EOL-only, preserve files, upstream pyc); local lock body hashes independently recomputed 17/17; sync check passes; licenses/openai.yaml complete; optional writing-plans not bundled. Deduct: hook body not upstream-identical (honestly documented), online verification is recorded rather than re-run here. |
| 5 | Context economy | 10 | **7.0** | Fast path is genuinely compact (RULES 1.8 KB, AGENTS 1.8 KB, activeContext 1,988 B/22 lines, SESSION-INDEX 6.5 KB) and history is split into docs; good progressive disclosure. Deduct: repo still carries ~7.3 MB memory-bank / 30 rater-loop files / 69 KB SESSION + 60 KB log / 204 KB HTML page / 246 KB 5,950-line `verify.py`; README 11,247 B is nominally over an 11 KB decimal target; docs-trim metric table is stale. |
| 6 | Continuity and memory bank | 10 | **8.5** | Complete bank; validator 156/0; 21 current SESSION entries indexed + 11 archived; latest Verified command/result; logs; activeContext recovery order; plan/evidence closure; Ledgerly bank 31/0; fresh clone retains state. Deduct: some stale current state (`techContext` claim of no A/B; e2e snapshot's W/86 "Not claimed"; stale trim metrics), large SESSION/log volume, missing current-plan convergence artifact. |
| 7 | Documentation honesty and maintainability | 10 | **7.0** | Extensive honesty on limits, parked items, local fork, raw reports, no A-grade claim; clean links; ADRs/CHANGELOG/README/HANDOVER/NOTICE/MANIFEST; fresh-clone docs checks; stale-claim probes. Deduct: concrete stale/false current claims—`evidence/zip-2026-12-23.md` says archive source Z (actual archive AB), `memory-bank/techContext.md` says no task-level A/B and 17-skill 1.00, docs-trim metrics stale, current plan lacks convergence while verify.py blesses it; 246 KB monolith with hardcoded constants is a maintainability burden; current docs' "Z is rated tree" is transparent but leaves the final AB changes unrated. |
| 8 | Eval realism | 5 | **2.5** | Strong deterministic coverage, raw-backed live reruns, two strong models on 32-case real-menu, provider-limited third, explicit limits/raw artifacts. Deduct: still synthetic single-prompt 8-skill menu (9/17 manual-only excluded), n=3/case; task A/B shows 0.0 pp lift and 0 skill reads; skill-following follow-up has n=3 and a post-hoc marker caveat; implement-spec is temp-only; no general/task-outcome lift evidence. |

**Independent total: 83.0 / 100 — Grade B** (90–100 A, 80–89 B, 70–79 C, <70 D)
**Confidence:** 0.80 (high on functional/verifiable counts; moderate on doc/maintainability weighting)
**Deciding criterion:** Verification and evidence integrity (weight 20) is strong enough to keep the snapshot comfortably in B, while **documentation honesty/maintainability** (stale current claims + monolith) and the **eval realism ceiling** cap it; the missing convergence gate is a process-architecture defect.

## Key findings and risks

| ID | Severity | Finding | Evidence / impact |
|---|---|---|---|
| F1 | **Medium** | In-tree archive evidence is stale/false relative to the actual release archive. `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/zip-2026-12-23.md` says final build source is **Z** `7e3bfa3...` ("for the archive verified by rater-10"), and the archive gate requires that Z token, while `D:/Github/skills-2026-12-23.zip` and its external sidecar are built from **AB** `ca02cf9...` (verified 729-entry parity/hash). Current rating docs are at Z; the final AB archive is unrecorded in tree evidence. | Weakens evidence integrity/honesty for the exact artifact in scope; external sidecar is correct. Fix: update evidence to state Z is the rater-10 rated archive and AB is the final frozen archive, or keep a separate final-AB archive note; do not claim the AB zip is Z's. |
| F2 | **Medium** | Current plan bypasses the documented convergence gate. PIPELINE says require `convergence.md` with `Status: converged` before done; `memory-bank/plans/2026-12-23-real-project-a-grade/` has no `convergence.md`, and `verify.py` explicitly passes on "plan/tickets/risks without convergence.md". | Process loophole in the machine gate; the current plan can claim closure without the required convergence artifact. Fix: add a real current-plan `convergence.md` or explicitly narrow PIPELINE; make verify fail closed on the documented requirement. |
| F3 | **Medium** | Stale/false current docs: `memory-bank/techContext.md` states the 2026-12-23 run is recorded in `evals/results-live-2026-12-23.md` with "68/68 cases, 3/3 trials, all 17 skills avg 1.00; no task-level A/B". Actual evidence supersedes that file with raw rerun **203/204** (implement 0.92), real-menu 8-skill 32-case runs, and a recorded 12-run task A/B (0.0 pp lift). | A current context doc contradicts current evidence; docs checks did not catch it. Fix or remove the stale score/A-B claim. |
| F4 | **Medium** | Sensor monolith/maintainability: `scripts/verify.py` is 246,699 B / 5,950 lines with extensive lexical/regex probes and hardcoded artifact constants; `evidence/docs-trim-2026-12-23.md` reports the older 219,962 B / 5,439 lines and stale sizes for activeContext/README/HANDOVER/plan/verification. | High maintenance cost, brittle self-tests, and misleading metrics. Fix: split sensor or bound it; refresh metrics from actual AB output. |
| F5 | **Medium (ceiling)** | Eval realism is bounded: 8 model-visible skills / 9 manual-only excluded, synthetic single-prompt menu, n=3 trials, task A/B null with zero skill reads, skill-following #2 post-hoc caveat, implement-spec temp-only. | Honest but not strong real-world capability evidence; caps criterion 8. |
| F6 | **Low** | e2e `ledgerly-summary.md` "Not claimed" still says current recorded 86.0/B at W and "next external rating follows final frozen commit" while the tree now records Z/87.5; it is labelled a historical snapshot, so this is stale-but-labelled, not hidden. | Could mislead a reader who skips the banner. Update or mark explicitly historical. |
| F7 | **Low** | All current docs point the "current recorded rating" at **Z** while HEAD is **AB**; AB adds `install.py` guards, `features.json` gating, and +691 lines in `verify.py` after Z. Docs say "next external rating follows final frozen commit", so it is disclosed, but the final snapshot's changes are not covered by the recorded rating. | Rating boundary should be stated next to the SHA in README/HANDOVER/activeContext; do not imply AB has a recorded 87.5/B. |
| F8 | **Low** | Repo/rating-loop bloat: 30 files under `evidence/rater` for 10 loops, ~7.3 MB memory-bank, 69 KB SESSION, 60 KB log, 204 KB HTML page; archive 6.0 MB / 729 files. | Context/token and clone cost; preserve for audit but consider an archive sidecar/summary rather than in-tree repetition. |
| F9 | **Low** | Current-plan F1–F11 gates are largely text/hash/count assertions (F1/F3/F5/F6/F8/F9/F10/F11 token checks; F2/F4/F7 call real checks). They reproduce and are not vacuous, but an evidence-text edit could satisfy several without re-executing behavior. | Traceability gate is shallow; keep, but pair with substantive reruns. |
| F10 | **Low** | Runtime proofs (GNU Bash 3.2.57, Docker Debian 13) and live model runs are recorded/inspected, not independently re-executed here; macOS/remote CI/Codex/AntiGravity/manual UI remain parked. | Explicitly parked in docs; not a false claim, but reduces independent re-verification. |

**Positive confirmations:** all functional counts reproduce; archive hash, integrity, 729-entry/byte parity, 19 SKILL.md count, fresh-clone docs, installer guards, no-clobber/force/dry-run, payload 48/48 + 7/0/0 + 8/0, Ledgerly 60 tests/10 gates/31 bank, raw/table parity, artifact counts/hashes, and 17/17 local lock body hashes were independently confirmed. No P0/fabricated-output finding was observed.

## Parked / unverified items

- **Parked (explicitly, not claimed verified):** remote CI/push; macOS runtime; Codex live temp-home skill load; AntiGravity runtime; human manual Ledgerly visual/mobile and spreadsheet-open checks; further paid evals and a new external fresh-context rating of AB/final tree.
- **Not re-executed by this rater (evidence inspected):** live DeepSeek/GLM/copilot model runs; 12-run task A/B; skill-following runs; implement-spec sessions; Bash 3.2/Docker proofs. No paid/live calls were made.

## Next actions

1. Correct the in-tree archive evidence (F1): distinguish the rater-10 Z archive from the final AB archive; make the archive gate and `docs-trim`/README rating boundary reflect the actual source commit; keep the external sidecar authoritative.
2. Add or formally exempt `convergence.md` for the current plan (F2); update PIPELINE/verify.py so the rule and machine gate agree.
3. Refresh `memory-bank/techContext.md` and `docs-trim-2026-12-23.md` metrics (F3/F4); remove the stale "no task-level A/B"/17-skill-1.00 claim and update activeContext/README/HANDOVER/e2e summary state labels (F6/F7).
4. Reduce monolith/maintenance cost (F4): split or bound `verify.py`; keep current-plan gates but add at least one substantive rerun per high-weight criterion.
5. Keep eval-realism limits explicit (F5); if more evidence is funded, prioritize task-level A/B with skill reads and non-synthetic prompts rather than extending the synthetic trigger menu.

---

## Post-independent-rating comparison

After writing the independent table above, I read `RATING.md`, `RATING-EVIDENCE.md`, `docs/rating-history.md`, and `docs/evidence-history.md`.

**Recorded prior verdict (rater-10, snapshot Z `7e3bfa3`):** **87.5/100 (B)**, confidence 0.82, no P0 — W 13.5 / I 14.0 / V 17.5 / S 13.5 / C 8.0 / Cont 9.0 / Docs 8.0 / Eval 4.0. Prior historical: W 86.0/B (rater-9), T 88.5/B, R 87.0/B, P 85.0/B, etc. My independent AB verdict is **83.0/B** (W 12.5 / I 14.5 / V 17.5 / S 13.5 / C 7.0 / Cont 8.5 / Docs 7.0 / Eval 2.5). I did not adjust my scores to match the prior verdict.

**Differences and why:**

- **Scope:** the prior recorded 87.5/B is explicitly for **Z** `7e3bfa3`; AB `ca02cf9` is two commits later and adds `install.py` `--home`/destination guards (+18 lines), `features.json` current-plan gates, and +642/−49 changed lines in `scripts/verify.py` (plus doc/memory updates). The docs disclose "Z is the rated tree; next external rating follows final frozen commit", so this is not a false AB=87.5 claim, but the prior score does not cover the final AB tree I evaluated. AB's added `--home` guard is good and I scored installer 14.5 (vs prior 14.0), while AB's added sensor mass worsens the monolith/economy/doc-metric findings.
- **Workflow (12.5 vs 13.5):** I additionally found that the current plan has no `convergence.md` while PIPELINE requires `Status: converged`, and `scripts/verify.py` explicitly passes "plan/tickets/risks without convergence.md". That is a process-rule loophole not reflected in the prior criteria.
- **Verification (17.5 vs 17.5):** same score independently; my direct archive parity/integrity, fresh-clone docs, raw/table parity, feature gates, and Ledgerly reruns all confirmed the prior count-level claims. The new archive-evidence defect (Z vs AB) is charged under docs/maintainability rather than double-counted here.
- **Skill/provenance (13.5 vs 13.5):** same; local 17/17 lock body hashes independently recomputed and provenance/fork evidence is detailed and honest.
- **Context economy (7.0 vs 8.0):** AB grew `scripts/verify.py` to **246,699 B / 5,950 lines** (prior RATING still says 216 KB/5,357 lines, which was Z-era; docs-trim says 219,962 B/5,439); SESSION is now 72,589 B/441 lines, log 60,827 B; 30 rater files remain. `RATING.md`'s Z-era residual metrics are stale at AB, and the stale metrics table is a correctness issue, not just bloat.
- **Continuity (8.5 vs 9.0):** strong bank/validator/index; docked for stale current context (`techContext` says no A/B and 17-skill 1.00; e2e summary's "Not claimed" still says W/86) and missing current-plan convergence.
- **Documentation honesty/maintainability (7.0 vs 8.0):** prior 8.0 did not catch (or predates) the AB-state contradictions: in-tree `zip-2026-12-23.md` says final build source Z while actual zip/sidecar are AB; `RATING.md` still refers to a Z 724-file archive via the external sidecar, which now records AB/729; `techContext` and `docs-trim` metrics are stale; `verify.py` is now larger than the figure RATING cites.
- **Eval realism (2.5 vs 4.0):** this is my largest disagreement. Prior 4.0 credits the substantial real-harness/raw-backed machinery (two strong models on real-menu, copilot provider-limited, task A/B, preregistered skill-following with caveats). I agree the methodology is unusually thorough and honestly bounded, but for "realism" I weigh the remaining ceiling more heavily: 8/17 skills model-invocable, synthetic single-prompt menu, n=3, task A/B 0.0 pp lift with zero skill reads, skill-following #2 n=3 plus post-hoc bold-marker caveat, and implement-spec only a temp clone. That is honest but still far from representative task/outcome evidence; I kept 2.5/5. Even giving the prior 4.0 here would move my total only to 84.5, still B and still below the prior 87.5.

**Conclusion:** the recorded prior 87.5/B is internally consistent with its Z-era numbers, and my count-level verification agrees closely with the prior rater's work. The difference is mostly scope (AB vs Z), the newly surfaced missing-convergence loophole and stale AB-state docs/metrics, and a deliberately stricter view of eval realism. Final independent verdict remains **83.0/100 (B)**; no Grade A claim.
