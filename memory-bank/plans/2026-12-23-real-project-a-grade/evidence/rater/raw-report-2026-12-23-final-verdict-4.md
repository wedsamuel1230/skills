# Raw report — final verdict 4 (independent external fresh-context rater)

- **Date:** 2026-12-23
- **Rater:** external fresh-context evaluator (no prior build/review context; model session `external-rater-9`)
- **Frozen kit:** `D:/Github/skills` at commit `8b0644e4c36b2bbd1e4df3b60e2322a7278adbc4` — `git rev-parse HEAD` **matched**. Working tree clean (`git status --porcelain` empty).
- **Validation vehicle:** `D:/Github/skills-e2e-project-2026-12-23` (Ledgerly) at commit `49c3cc0e887b6f1645d3e624f6ae221c31c6cede` — `git rev-parse HEAD` **matched**. Working tree clean.
- **Release archive:** `D:/Github/skills-2026-12-23.zip` with external sidecar `D:/Github/skills-2026-12-23.zip.sha256`.
- **Independence statement:** My criterion scores and total below were formed from the actual tree, evidence files, and commands I ran, **before** reading `RATING.md`, `RATING-EVIDENCE.md`, or prior rater reports. **Disclosure:** prior score values were incidentally visible inside current docs I had to read for honesty/doc evaluation (`README.md`, `HANDOVER.md`, `plan.md`, `verification.md`, `risks.md`, `activeContext.md`, `SESSION-INDEX.md`, `SESSION.md`, `evals/README.md`, `docs-trim`). I did not open `RATING.md`, `RATING-EVIDENCE.md`, `docs/rating-history.md`, `docs/evidence-history.md`, any `evidence/rater/raw-report-*.md`, or rater prompt/metadata until after writing the independent table below. Scores were not adjusted to match any prior rating.

---

## 1. Independent criterion table (written before reading prior ratings)

| # | Criterion | Weight | Score | Evidence (my own inspection/commands) |
|---:|---|---:|---:|---|
| 1 | Workflow architecture and artifact model | 15 | **14.0** | Seven-stage `recover→discover→define→plan→build→verify→learn` documented in `PIPELINE.md`, always-on hard rules in `RULES.md`, slim `AGENTS.md`; 10 stage commands in `.opencode/commands` with resolvable references; 12 blank templates incl. `verification.md` with scripted-vs-manual split and `features.json` fail-closed gates; playbooks single/multi-session; memory-bank artifacts (`activeContext`, `SESSION`, `SESSION-INDEX`, logs, archive, plans); end-to-end demonstration on Ledgerly (discovery/spec/tickets/plan/tdd/build/verification/convergence/review/retro) with real fresh-context review that found a High Windows CRLF bug and whose remediation re-review verified red→green. Deductions: rules/playbooks are unenforced prose; some stages bounded/partial (`implement-spec` temp clone only, tracker/PR skipped, skill-following #1 null); artifact set is heavy for small work. |
| 2 | Install and distribution | 15 | **13.5** | `install.py` is stdlib copy-only (grep: no subprocess/network/npx; only `eval-skills.sh` filename), clear `--help`, targets `omp/claude/codex/antigravity/project/all`, `--payload/--commands/--dest/--home/--dry-run/--force`; temp smokes: all targets 17 skills/10 commands (codex/antigravity/project 27 dirs incl. 10 wrappers), standalone project = 27 skill dirs + 10 `.agents/commands`, no `.opencode/commands`; payload = 17 bundled skills + 10+10 commands, no wrapper pollution, static 48/48, outcome 7/0/0, bank 8/0; no-clobber/force/spaces/dry-run work; clear stderr notes for cwd project/all writes; Bash wrappers `bash -n` OK, real Bash 3.2.57 and Docker Linux proofs recorded; release zip verified independently: sha256 matches sidecar `a52c956f…`, `unzip -t` exit 0, `zipfile.testzip()` None, 721 entries/721 files, 19 `SKILL.md`, 0 missing/extra/byte-diff vs `git archive` of commit W, no caches/strays, `install.ps1` CRLF; pinned `sources.json`/lock + sync check OK; CI matrix SHA-pinned, weekly sync opens PR. Deductions: **fresh install via `--dest C:/` (or home) is not guarded** — only removals call `safe_remove`; a first-time `--force --dest C:/` wrote 27 skill dirs + commands into drive root (no deletion guard triggered; observed and cleaned, see findings); macOS/remote CI/live Codex/AntiGravity remain parked; `--commands` requires DIR though flag list can read as boolean. |
| 3 | Verification and evidence integrity | 20 | **17.0** | Independently reproduced: `verify.py` **378 passed, 0 failed** exit 0 (~116s), `--check docs` **131/0**, `verify_feature 2026-12-22-mega-improvement` **11 PASS/0 fail**, `eval_skills --static` **66/66**, `--outcome` **7/0/0**, `sync-skills --check` OK (17/17 bodies+descriptions match), `validate_memory_bank .` **149/0**, `bash -n` all wrappers, `py_compile` OK. Raw live artifacts audited directly (not just summaries): rerun JSONL 204 records/68 cases/203 passed/0 parse errors (one `implement-pos-en-train` miss); real-menu DeepSeek 96 records/32 cases/96 passed/8-skill menu; GLM-5.4 96 records/95 passed (one false-positive negative `memory-bank-management-neg-en-train`); copilot 96 records/69 passed/27 parse+error (27 HTTP 400 token-cap) with all completed correct — all match tables/modals 0 errors. Harness renders recomputed: control 362 bullets/286 parsed entries, kit 370/294. A/B manifest 194 files, 193 rows re-hashed OK, sha `8335ea2b…` matches; implement-spec 38 files/678,598 B, MANIFEST 37 rows/668,375 B re-verified; skill-following dirs 89 files/1,449,381 B and 89/1,122,448 B, no caches; provenance/hook diff lock local hashes consistent; EOL normalization evidence detailed; review chain in `kit-review-fresh.md` is genuine (real High/Medium findings, red reproductions, independent re-reviews) and Ledgerly fresh review likewise (real High CRLF bug, blocked → fix → re-review → N1 → closure). Ledgerly re-run: `check.py` 60 tests OK, unittest 60 OK, `node --check` OK, feature gates **10 PASS**, static **48/48**, outcome **7/0/0**, bank **31/0**; pack parity independently **24/28 raw-byte, 28/28 normalized** (4 EOL-only). Deductions: `verify.py` is a 201 KB / 4,988-line monolith with many hard-coded point-in-time hashes/counts (slow, brittle); lexical stale-claim detectors missed two stale current statements (below); Docker full `verify.py` run recorded 319/2 fail (disclosed as concurrent missing file, not runtime defect — acceptable but un-reproduced); online provenance claims (17/17 commits/trees, hook via authenticated `gh`) not independently re-verifiable here and upstream body identity is only 16/17. |
| 4 | Skill quality and provenance | 15 | **13.5** | 17 bundled skills exactly match manifest/evals/overrides; `sources.json` pins full 40-hex SHAs; lockfile has tree+description-independent body hashes; `sync-skills --check` passes; each skill ships `LICENSE` + `agents/openai.yaml`; `optional/writing-plans` excluded and documented; 16 Matt bodies upstream-verbatim; `memory-bank-management` declared intentional local fork with detailed byte/normalized diff (6 content files, 17 EOL-only, upstream `.pyc` excluded, local fixes for missing scripts), documented in NOTICE/MANIFEST/README and `hook-upstream-diff`; description overrides 17/17, total 4,543/5,000 chars, explicit `Do not use for…` boundaries + Cantonese triggers, parity enforced by static eval; real-menu results strong for 2 strong models. Deductions: one of 17 skills materially diverges from upstream (documented, but provider-independent identity is 16/17 and fork scripts aren't executed/tested by kit); descriptions and held-out cases were co-developed in the same effort (train/held-out split honest but small); only 8 skills are model-invocable; provenance online verification relies on recorded outputs (private hook repo). |
| 5 | Context economy | 10 | **8.0** | `AGENTS.md` (1.9 KB) and `RULES.md` (1.9 KB) are genuinely slim; fast-path order documented; `activeContext.md` 31 lines; `SESSION-INDEX` compact index; README/HANDOVER/RATING/RATING-EVIDENCE restructured with history moved to `docs/`; recovery avoids reading all plans. Deductions: the same rating/evidence summaries are duplicated across README, HANDOVER, README.payload, activeContext, plan, tickets, risks, verification, docs histories, evals README, and the 208 KB HTML page; `activeContext` regrew from 2,012 B (rater-6 trim) to 6,476 B, README from ~11 KB to 16 KB; plan+tickets+risks+verification ≈ 53 KB; `SESSION.md` 59 KB with large entries; `verify.py` 201 KB; fast path still tens of KB; residual verbosity remains a real (self-acknowledged) gap. |
| 6 | Continuity and memory bank | 10 | **8.5** | Bank has `projectbrief`, `activeContext`, `SESSION` (append-only, 17 current + 11 archived), `SESSION-INDEX` (indexes both files), logs per date, archive, master-plan, plans/evidence tree; templates + `validate_memory_bank.py` **149/0**; Recover/Learn stages, compaction rule, handoff, concurrency rules; actual multi-round continuity demonstrated across 10 work rounds and Ledgerly 31/0 bank with adoption/recover/learn artifacts. Deductions: **stale pointer in `memory-bank/SESSION-INDEX.md:47`** still says “Latest rater verdict (87.0/B at R … final-verdict-2)” while current is 88.5/B at T (contradicts row 16/17); current-vs-historical narrative is dense; SESSION entries are long. |
| 7 | Documentation honesty and maintainability | 10 | **8.0** | Unusually candid documentation: explicit parked lists; no Grade A claim; A/B **0.0 pp lift** and first skill-following **0/3 vs 0/3 null** stated plainly; follow-up 2 primary 0/3 vs 3/3 paired with bold-marker caveat (~2/3 control, ~+33 pp sensitivity) labelled post-hoc/not primary; GLM 95/96 one false positive; copilot provider-limited 27 token-cap failures; implement-spec temp-only not production; manual UI checks `Manual: not performed`; historical snapshots labelled; reviewer findings and fixes preserved; probes added for prior findings; docs links resolve (98 checked; only regex false positives). Deductions: two real stale current-claim defects remain in the frozen tree — `SESSION-INDEX.md` pointer (above) and `evidence/e2e/ledgerly-summary.md` “Not claimed” still says current **87.0/B at M** and **provenance partial 16/17** despite historical-snapshot header; maintenance burden is high (each artifact change touches ~20 docs and hard-coded hashes in `verify.py`), already causing repeated drift fixed across rounds; Monolithic sensor and doc sprawl make future maintenance error-prone. |
| 8 | Eval realism | 5 | **3.5** | Strong for what it is: raw-answer-backed JSONL for rerun and real-menu runs; two strong models complete 32-case/8-menu protocol (DeepSeek 96/96, GLM 95/96 with one false positive), provider-limited third model honestly reported; harness `skill://grilling` observed; 12-run task A/B preserved with 194 files + manifest hashes; skill-following #1 null and #2 pre-registered positive with explicit formatting caveat; implement-spec temp-clone exercise with preserved raw sessions/contract test. Deductions: still a synthetic 8-skill single-prompt trigger menu (9 skills manual-only skipped); descriptions/cases synthesized together; task-level A/B showed **0.0 pp lift**; skill-following result is n=3/single model and largely marker-regex-sensitive; implement-spec not on production Ledgerly; no demonstrated general capability/task-outcome gain. Ceiling honestly acknowledged. |

**Total: 14.0 + 13.5 + 17.0 + 13.5 + 8.0 + 8.5 + 8.0 + 3.5 = 86.0 / 100 → Grade B**

- **Confidence:** high (~0.85). All functional commands reproduced; only online provenance and Docker container run were not re-executed (documented evidence inspected).
- **Deciding criterion:** Verification and evidence integrity (17.0/20) is the strongest pillar, but it is capped by maintainability/brittleness of the monolithic sensor and two stale current-state doc claims; Eval realism (3.5/5) is the weakest and prevents a higher band; context/docs duplication pulls criteria 5 and 7 down.
- **Grade:** B (80–89). Not A: eval realism ceiling with null task A/B lift, residual stale current claims, incomplete fresh-write safety guard, and docs/context duplication/regrowth.

---

## 2. Commands run and observed results (my runs)

Kit (`D:/Github/skills`, `PYTHONDONTWRITEBYTECODE=1`):

| Command | Exit | Observed result |
|---|---:|---|
| `git rev-parse HEAD` / `git status --porcelain` | 0 | `8b0644e4c36b2bbd1e4df3b60e2322a7278adbc4`; clean |
| `python scripts/verify.py` | 0 | **378 passed, 0 failed** (~116 s) |
| `python scripts/verify.py --check docs` | 0 | **131 passed, 0 failed** |
| `python scripts/verify_feature.py 2026-12-22-mega-improvement` | 0 | **11 PASS, 0 fail** (`feature: 2026-12-22-mega-improvement`) |
| `python scripts/eval_skills.py --static` | 0 | **66/66 passed, 0 failed** |
| `python scripts/eval_skills.py --outcome` | 0 | **7 passed, 0 failed, 0 pending** |
| `python scripts/sync-skills.py --check` | 0 | `OK: 17 bundled skills, 2 sources, 17 description overrides, 0 pending pin(s); lockfile bodies and descriptions match` |
| `python scripts/validate_memory_bank.py .` | 0 | **149 passed, 0 failed** |
| `bash -n install.sh scripts/*.sh` | 0 | OK |
| `python -m py_compile scripts/*.py install.py` | 0 | OK (bytecode caches I created were removed afterward) |
| archive checks (Python zipfile + `unzip -t` + `git archive` compare) | 0 | sha256 matches sidecar; testzip None; `unzip -t` no errors; **721 entries / 721 files / 19 SKILL.md**; 0 missing/extra/byte-diff vs commit W; no caches/strays; install.ps1 CRLF |
| temp installer smokes (temp dirs; separated cwd) | 0 | all targets: omp 17+10, claude 17+10, codex/antigravity/project 27 dirs incl. 10 wrappers; standalone project 27 skills dirs + 10 `.agents/commands`, no `.opencode/commands`; payload 17 skills + 10 `.opencode` + 10 `.agents`, static 48/48, outcome 7/0/0, bank 8/0; dry-run writes nothing; spaced paths OK; no-clobber preserves sentinel; `--force` replaces; removal guard rejects `/` (`refusing removal: unsafe expected root \`), exit 1 |
| fresh-write guard probe (`--target project --dest C:/ --force`, temp cwd) | 0 | **wrote 27 kit skill dirs + commands into `C:\` root** (no guard on first write); I verified contents were kit artifacts and removed all of them afterward; `C:\` clean of kit dirs |
| stderr UX | 0 | `--target project` and `--target all` print clear notes naming cwd destination / wrapper behavior |
| relative markdown link scan (98 links) | 0 | 0 broken (2 regex false positives in hook diff) |
| caches/strays | — | `git status` clean; `scripts/__pycache__`/`__pycache__` created by my `py_compile` removed; no stray files left |

Live artifact recomputation (independent Python over raw gzip JSONL, manifests, dirs):

| Artifact | Result |
|---|---|
| `raw-live-2026-12-23.jsonl.gz` | 204 records, 68 cases, 203 passed, 0 parse errors, 0 errors; failed case `implement-pos-en-train` ×1 |
| `raw-live-realmodel-2026-12-23.jsonl.gz` | 96 records, 32 cases, 96 passed, 0 parse, 0 errors, menu size 8, model `opencode-go/deepseek-v4.1-flash` |
| `raw-live-realmodel-glm-5.4-2026-12-23.jsonl.gz` | 96 records, 32 cases, 95 passed, 0 parse, 0 errors; failed `memory-bank-management-neg-en-train` ×1 |
| `raw-live-realmodel-copilot-2026-12-23.jsonl.gz` | 96 records, 32 cases, 69 passed, 27 parse/errors (27 HTTP 400 token-cap); completed trials correct |
| `harness/render-control.txt.gz`, `render-kit.txt.gz` | 362/370 `- ` bullet lines; 286/294 parsed `<skills>` entries |
| `artifacts/MANIFEST.md` | sha256 `8335ea2b606271ad7f440746e695153dd3089ac6375d38d1dbd370f7ac597afb`; 194 files; 193 manifest rows re-hashed 193 OK/0 bad/0 missing |
| `implement-spec/` | 38 files / 678,598 B; MANIFEST md sha256 `9c2bee77…`; 37 rows |
| `skill-following/` and `skill-following-2/` | 89 files / 1,449,381 B and 89 files / 1,122,448 B; no caches |
| `evidence/rater/raw-report-*.md` | sizes/hashes match record (e.g. final-verdict-3 20,059 B sha `5ec4d6aa…`) |

Ledgerly (`D:/Github/skills-e2e-project-2026-12-23`):

| Command | Exit | Observed result |
|---|---:|---|
| `git rev-parse HEAD` / `git status --porcelain` | 0 | `49c3cc0e887b6f1645d3e624f6ae221c31c6cede`; clean |
| `python scripts/check.py` | 0 | `Ran 60 tests ... OK`, CLI smoke passed, `All checks passed.` |
| `python -m unittest discover -s tests -q` | 0 | `Ran 60 tests ... OK` |
| `node --check web/app.js` | 0 | OK |
| `python scripts/verify_feature.py memory-bank/plans/2026-12-23-csv-export` | 0 | **10 PASS** (F1–F10), `feature: 2026-12-23-csv-export` |
| `python scripts/eval_skills.py --static` | 0 | **48/48 passed** |
| `python scripts/eval_skills.py --outcome` | 0 | **7 passed, 0 failed, 0 pending** |
| `python scripts/validate_memory_bank.py .` | 0 | **31 passed, 0 failed** |
| pack parity (28 files) | 0 | **24/28 raw-byte identical; 28/28 LF-normalized identical**; 4 EOL-only (`FEATURE_REQUEST.md`, `build-2026-12-23.md`, `tickets.md`, `verification.md`) |

---

## 3. Key findings and risks (severity)

| ID | Severity | Finding | Evidence / impact |
|---|---|---|---|
| F4-01 | **Low–Medium** | Installer lacks a first-write destination guard: `install.py --target project --dest <filesystem root or home>` copies 17 skills + 10 wrappers + 10 commands into the destination without `safe_remove` checks; guard runs only when replacing existing destinations with `--force`. Observed `--dest C:/` writing kit dirs to `C:\` root (cleaned). | `install.py:280-305` (`out.mkdir`, `copytree` before any guard), `safe_remove` called only if `dst.exists() and force`. `verify.py` guard test covers removal only. Mis-specified `--dest` can pollute root/home; copy-only limits blast radius. |
| F4-02 | **Low** | Stale current-state pointer in `memory-bank/SESSION-INDEX.md:47`: “Latest rater verdict (87.0/B at R … final-verdict-2)” contradicts current 88.5/B at T and rows 16/17. Not caught by `verify.py` docs checks. | Contradicts activeContext/README/RATING; impacts continuity + docs honesty. |
| F4-03 | **Low** | Stale claims inside `evidence/e2e/ledgerly-summary.md` “Not claimed”: calls 87.0/B at M current and provenance partial 16/17, despite a historical-snapshot note at top. | Misleading if read standalone; historical header mitigates; verify checks do not cover this file's stale tokens. |
| F4-04 | **Medium (maintainability)** | `scripts/verify.py` is 201 KB / 4,988 lines with dozens of hard-coded hashes/sizes/counts and lexical stale-claim checks; full run ~116 s. It is the single sensor for everything and missed F4-02/F4-03. | High change-amplification; each evidence/doc edit requires script+20-doc update. Self-acknowledged “sensor monolith” gap. |
| F4-05 | **Low–Medium** | Documentation/context duplication and regrowth: same rating/evidence prose repeated across ≥10 files; activeContext 2.0 KB (after trim) → 6.5 KB, README ~11 KB → 16 KB; plan set ≈ 53 KB; 208 KB HTML page. | Context economy and maintenance burden; trim did not hold. |
| F4-06 | **Low (expected)** | Eval realism ceiling: synthetic 8-skill single-prompt trigger menu; 9 manual-only skills excluded; task A/B 0.0 pp lift; skill-following #2 primary sensitive to marker formatting (~+33 pp sensitivity); implement-spec temp-only; single model n=3 for behavioral tests. | Honest limits recorded; caps criterion 8. |
| F4-07 | **Low** | Online provenance claims (17/17 commits/trees, private hook via authenticated `gh`) and Bash 3.2/Docker container runs are recorded in evidence but not independently re-executed here; upstream-identical body ratio is 16/17 (documented local fork). | Not a false claim; unverified by this rater beyond local lock consistency. |
| F4-08 | **Info** | Rater/test hygiene: my `--dest C:/` probe created kit dirs in `C:\` root (removed), my earlier `--target all` run from repo cwd created gitignored `.agents/` (removed), and `py_compile` created ignored `__pycache__` (removed). Repository tracked files unchanged; `git status` clean. | No repo modification; disclosed for audit. |

Positive findings worth recording: raw live JSONL matches every published aggregate (0 mismatches); artifacts/manifests verified by re-hash; archive has exact 0-diff parity with commit W and honest external sidecar; fresh review chains (kit and Ledgerly) found and genuinely fixed real defects (including a High Windows CRLF CLI bug in Ledgerly with red→green repro); honesty about null A/B and null skill-following #1 is exceptional; parked items are explicit and mostly consistent; live trigger results cover two strong models with raw proofs.

---

## 4. Parked / unverified by me

Explicitly parked (documented, not counted as failures):
- Remote CI matrix execution and any push; macOS runtime; live Codex/AntiGravity runtime; human manual Ledgerly visual/mobile and spreadsheet checks (`Manual: not performed`); further paid evals / fresh rating approval; provider-independent identity of the private hook upstream body.

Not independently re-executed by me (inspected recorded evidence only):
- Bash 3.2.57 build/run and Docker Linux container runs (evidence detailed; host check currently Windows).
- Online GitHub provenance checks (mattpocock/skills + private hook via `gh`).
- Live model calls (prohibited); recorded raw JSONL/artifacts independently parsed instead.
- Ledgerly Chrome CDP rerun (recorded `mobile-390-2026-12-23.json` and verify evidence inspected; no browser run performed).

---

## 5. Next actions

1. Fix installer destination guard for **first writes** as well as removals: reject `--dest` resolving to filesystem root or home (and document/verify with a negative test that fails on current code).
2. Fix stale claims: update `SESSION-INDEX.md:47` pointer to the current verdict block; refresh or clearly supersede `evidence/e2e/ledgerly-summary.md` “Not claimed” text (or mark each stale line historical) and add targeted checks if these files are meant to be current-readable.
3. Reduce maintenance/context drag: split `verify.py` into modules/categories with single-source `CURRENT` state constants; replace hard-coded prose duplication with generated or linked summaries; re-trim activeContext/README (regrowth from rater-6 trim).
4. Strengthen eval realism if claiming capability lift: larger multi-task/multi-model tasks, non-synthetic menus where possible, and a rubric insensitive to formatting (or semantic grading) for skill-following; keep current honest null/caveat language.
5. Optional: exercise implement-spec on a real feature and verify live Codex/AntiGravity if required for a higher grade.

---

## 6. Post-table comparison (written AFTER independent table, for transparency only)

After writing and saving the independent table above (section 1), I read `RATING.md`, `RATING-EVIDENCE.md`, `docs/rating-history.md`, `docs/evidence-history.md`, and the prior rater prompt/metadata (`final-verdict-3`, rater-8 on snapshot T `00655c01…`). Comparison notes (my scores remain **unchanged**; no evidence contradicted them):

| Criterion | My independent score (W `8b0644e`) | Prior recorded rater-8 (T `00655c0`) | Difference / reason |
|---|---:|---:|---|
| Workflow | 14.0 | 14.0 | Same |
| Install & distribution | 13.5 | 14.0 | I additionally probed the first-write `--dest C:/` path and found the missing fresh-write guard (prior rater tested archive/installers but not root `--dest`); macOS/remote CI still parked for both |
| Verification & evidence | 17.0 | 17.5 | I independently confirmed 378/0 and all raw/manifest recomputations, but found two stale current-claim defects (`SESSION-INDEX.md:47`, `evidence/e2e/ledgerly-summary.md`) plus monotonic hardcoded-hash brittleness; prior rater-8's own findings R8-02/R8-03 were fixed post-T, and my checks occurred on W (378/0 vs prior 356/0) |
| Skill & provenance | 13.5 | 13.5 | Same; provenance now 17/17 commits/trees but still 16/17 upstream-identical bodies with documented hook fork |
| Context economy | 8.0 | 8.5 | I measured post-rater-6 regrowth explicitly (activeContext 2,012→6,476 B; README ~11→16 KB) and duplication across ≥10 files; prior rater called it residual verbosity |
| Continuity | 8.5 | 9.0 | I found the stale `SESSION-INDEX` pointer still naming 87.0/B at R as latest |
| Docs honesty & maintainability | 8.0 | 8.5 | Same two stale docs + maintenance burden of updating ~20 files/hard-coded script constants; prior rater's R8-02/R8-03 fixes verified in this tree |
| Eval realism | 3.5 | 3.5 | Same; both note synthetic 8-skill single-prompt menu, A/B 0.0 pp lift, skill-following caveat/sensitivity, temp-only implement-spec |
| **Total** | **86.0 / B** | **88.5 / B** | Both B, high confidence; no prior numbers influenced my table |

Additional integrity notes from post-table reading:
- The rater-8 prompt captured in `prompt-2026-12-23-final-verdict-3.md` is nearly identical to the prompt I received (it includes the same independence rule and does not embed prior numeric scores). Rater-8 metadata records the archive at T as 588 entries / 4,755,688 B sha `44ae741b…`; the frozen archive I evaluated is rebuilt from W with 721 entries / 5,986,365 B sha `a52c956f…`, byte-identical to W `git archive`, and the sidecar correctly records W/721 — consistent with the documented post-T artifact integration round, not a mismatch. `RATING.md` still records T as the rated tree and `README.md` says the next external rating follows the final frozen tree; this report is that next independent verdict on W (`8b0644e`), not on T.
- Prior rater-8 findings R8-02 (stale kit-fixes gate counts) and R8-03 (loose harness wording) are indeed fixed in W (verified by my `verify.py --check docs` 131/0 and text inspection); my new findings F4-01..F4-07 are additional/remaining items, not repeats of unfixed prior findings.
- No discrepancy found between my recomputed live JSONL stats, artifact manifests, archive parity, Ledgerly checks, and the documented current claims beyond the stale items already listed.
