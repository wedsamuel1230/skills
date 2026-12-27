# Independent fresh-context evaluation — final verdict (2026-12-23)

Evaluator: independent external AI evaluator (new context; did not build or review these changes).
Date: 2026-12-23.
Scope: frozen kit snapshot at `D:/Github/skills` commit **P** `aa19cf306ef78a8217a2805fe2585d3d33208992`; Ledgerly validation vehicle at `D:/Github/skills-e2e-project-2026-12-23` commit `49c3cc0e887b6f1645d3e624f6ae221c31c6cede`; release archive `D:/Github/skills-2026-12-23.zip` + external sidecar `D:/Github/skills-2026-12-23.zip.sha256`.

Independence statement: this table and all scores were formed from the tree, evidence files and commands run below **before** reading `RATING.md`, `RATING-EVIDENCE.md` or any prior rater report. Some plan/evidence/review files I inspected incidentally mention prior scores (e.g. 87.0/B at M); I ignored those numeric values while scoring. No prior rating was used to set any score. (A post-hoc comparison against `RATING.md`/`RATING-EVIDENCE.md` is appended after this independent section.)

No code, docs, skills, project files or commits were modified. Only this report was written. Temporary installer/payload tests used `D:/Github/_rater_tmp` and were not committed; two test-created ignored `__pycache__` directories in the kit were removed, leaving `git status` clean.

## 1. Rated SHAs and archive identity

| Item | Observed |
|---|---|
| Kit HEAD (`git rev-parse HEAD`) | `aa19cf306ef78a8217a2805fe2585d3d33208992` (matches P) |
| Kit working tree | clean (`git status --porcelain` empty; no tracked `__pycache__`/`.pyc`) |
| Ledgerly HEAD | `49c3cc0e887b6f1645d3e624f6ae221c31c6cede` (matches) |
| Ledgerly working tree | clean |
| Archive path/size | `D:/Github/skills-2026-12-23.zip`, 3,345,140 bytes |
| Archive SHA-256 | `9b3a8bc410c3a73a05bcaa63cf68a517f3b38fbcf2dca84a995eabe368d77a0a` |
| Sidecar check (`sha256sum -c`) | `skills-2026-12-23.zip: OK` (exit 0); sidecar SHA/size/source P match actual |
| `unzip -t` | `No errors detected in compressed data ...` (exit 0) |
| `zipfile.testzip()` | `None` |
| Entries/files | 483 entries, 483 files (no directory entries) |
| `SKILL.md` in archive | 19 = 17 bundled root skills + `optional/writing-plans/SKILL.md` + `memory-bank/.../evidence/e2e/ledgerly-skill/SKILL.md` |
| Byte parity vs `git archive P` export | 0 missing, 0 byte diffs, 0 extra across 483/483 members |
| Archive hygiene | no `.git/`, no `__pycache__`/`.pyc`, no nested `.zip`, no secret-pattern hits; `install.ps1` 80 CRLF / 0 bare LF per `.gitattributes` |

Sidecar metadata (source P, size, entry/file count, 19 SKILL.md, integrity, 0-diff parity, CRLF) is truthful.

## 2. Method / commands run and observed outputs

All commands run read-only unless noted; `PYTHONDONTWRITEBYTECODE=1` used except the explicit `py_compile` check (whose caches were removed).

### Kit gates
| Command | Result |
|---|---|
| `python scripts/verify.py` | **330 passed, 0 failed**, exit 0 (~72 s; includes F1–F11, static/outcome, closure) |
| `python scripts/verify.py --check docs` | **84 passed, 0 failed**, exit 0 |
| `python scripts/verify_feature.py 2026-12-22-mega-improvement` | F1–F11 all **PASS**, exit 0 |
| `python scripts/eval_skills.py --static` | `static: 66/66 checks passed, 0 failed`, exit 0 |
| `python scripts/eval_skills.py --outcome` | `7 passed, 0 failed, 0 pending`, exit 0 |
| `python scripts/sync-skills.py --check` | `OK: 17 bundled skills, 2 sources, 17 description overrides, 0 pending pin(s); lockfile bodies and descriptions match`, exit 0 |
| `python scripts/validate_memory_bank.py .` | **111 passed, 0 failed**, exit 0 |
| `bash -n` on `install.sh`, `scripts/{eval-skills,find_python,verify-feature,verify}.sh` | 5/5 OK |
| `python -m py_compile install.py scripts/*.py` | OK (caches created then removed) |

### Installer / payload smoke (temp, no real home touched)
| Check | Result |
|---|---|
| All user targets (`omp`, `claude`, `codex`, `antigravity`) with temp `--home` | exit 0 each. `omp`/`claude`: 17 skill dirs + 10 commands. `codex`/`antigravity`: 27 skill dirs (17 skills + 10 command-skill wrappers, documented skill-first behavior). |
| Primary `--target project --payload <temp>` | exit 0; 17 skill dirs in `.agents/skills` (no wrappers), 10 raw commands in `.agents/commands` and 10 in `.opencode/commands`; `PIPELINE.md`, `RULES.kit.md`, `AGENTS.kit.md`, templates, payload scripts, evals, bank skeleton present |
| Payload gates | `--static` **48/48**; `--outcome` **7/0/0**; `validate_memory_bank.py .` **8/0** |
| Generated `verify-ledgerly` | `new_verification_skill.py ledgerly` exit 0; `.agents/skills/verify-ledgerly/SKILL.md`; `--static` remains **48/48** (verify-* excluded from bundled count) |
| Paths with spaces | install exit 0 |
| No-clobber / force / dry-run | no-force keeps sentinel file and reports `skip existing`; `--force` overwrites; `--dry-run` writes 0 files |
| Stderr UX notes | `--target project` note names `.agents` destination and 17-skill payload behavior; `--target all` note names the implicit cwd `.agents` write |
| Guard code | `safe_remove` refuses root/home/filesystem-root/outside-root/non-direct-child; `--force` replacement restricted to expected roots (inspected) |

### Live and runtime evidence (recorded artifacts parsed directly; no paid calls)
| Artifact | Independent result |
|---|---|
| `evidence/live/raw-live-2026-12-23.jsonl.gz` (official raw rerun) | 204 records, 68 cases, **203 passed**, 68/68 cases ≥2/3, 0 `parse_ok=false`, 0 errors, all exit 0; `implement-pos-en-train` 2/3 (trial 3 `none`), other skills 12/12; sha256 `13c355b9...` matches claim |
| `raw-live-realmodel-2026-12-23.jsonl.gz` (authoritative real-menu) | 96 records, 32 cases ×3, **96/96 passed**, 0 errors/unparseable, exit 0; sha256 `f252bc7f...`; result table 32/32 rows, **0 mismatches** vs raw; sha256 `82c1ce32...` |
| `raw-live-realmodel-copilot-2026-12-23.jsonl.gz` (second model) | 96 records, 32 cases ×3, **69/96 passed**, **27/32 cases ≥2/3**, 27 unparseable/error trials (exit 1), all 69 completed trials correct; sha256 `30ca64b5...`; result table **0 mismatches**; sha256 `8fc4fd06...`; 0 secret-pattern hits |
| Second-model subset `evals/results-live-copilot-gpt-4o-mini-2026-12-23.md` | 12 cases ×2 = 24: **18 correct, 2 parsed wrong, 4 unparseable**; sha256 `90d1cb99...` matches manifest |
| Original synthetic-menu 68×3 `evals/results-live-2026-12-23.md` | Aggregate-only 68 cases, 3/3 each (204/204); preserved as historical |
| `evidence/live/artifacts/harness/render-{control,kit}.txt.gz` | `<skills>` entries **286 / 294**; total `- ` bullet lines **365 / 373**, i.e. **362 / 370** excluding the 3 preamble rule bullets; matches docs |
| Harness session B (`sessions/harness-session-b.jsonl.gz`) | `skill://grilling` present (24 occurrences); session A had 0 `skill://` |
| A/B artifacts (`evidence/live/artifacts/`) | 194 files incl `MANIFEST.md`; manifest sha256 **`bdb2714f...`** matches claim; **193/193** listed rows match bytes+size, 0 missing/mismatch, 0 unlisted; 12 runs all `grade_hidden.rc=0`; 0 `skill://` reads in 6 kit runs (A/B reports ceiling effect honestly) |
| Provenance `provenance-2026-12-23.md` | 16/17 `mattpocock/skills` tree+body hashes online-verified; `wedsamuel1230/hook` 1/17 blocked (private/404/auth); local 17/17 body hashes match lock (sync `--check` local green) |
| Runtime docs `runtime/bash32/docker-2026-12-23.md` | Recorded Windows PowerShell 5.1/pwsh 7/Git Bash/WSL, real GNU Bash 3.2.57 and Docker Debian 13 proofs; Codex/AntiGravity/macOS parked explicitly |

### Ledgerly validation vehicle
| Command | Result |
|---|---|
| `python scripts/check.py` | `Ran 60 tests ... OK`; CLI `--help` smoke passed; exit 0 |
| `python -m unittest discover -s tests -v` | 60 tests OK, exit 0 |
| `node --check web/app.js` | exit 0 |
| `python scripts/verify_feature.py memory-bank/plans/2026-12-23-csv-export` | **F1–F10 PASS**, exit 0 |
| `python scripts/eval_skills.py --static` | **48/48**, exit 0 |
| `python scripts/eval_skills.py --outcome` | **7/0/0**, exit 0 |
| `python scripts/validate_memory_bank.py .` | **31/0**, exit 0 |
| Evidence pack parity vs Ledgerly `49c3cc0` | 28/28 pairs byte-identical (24 plan files incl. evidence, `docs/FEATURE_REQUEST.md`, 2 ADRs, `verify-ledgerly/SKILL.md`) |
| Code/doc spot-checks | `export_transactions_csv` uses stdlib `csv` with `lineterminator="\n"`; CLI `_write_csv_stdout` writes raw bytes; HTTP route returns `text/csv; charset=utf-8`, fixed attachment, `no-store`; web button `#filter-export` type=button with Visible Filters, Blob download/revoke, `role=alert`; docs describe raw-byte stdout, 60 tests and parked manual UI check; fresh review `960cb5a` blocked F1–F7, remediation + re-review `17f6308` resolved (real Windows CRLF stdout defect found and fixed with red-before-green subprocess test) |

## 3. Independent criterion scores

Weights: 15/15/20/15/10/10/10/5.

| # | Criterion | Weight | Score | Independent evidence and reasoning |
|---|---|---:|---:|---|
| 1 | Workflow architecture and artifact model | 15 | **13.0** | Clear 7-stage pipeline (Recover→Learn) with gate/artifact map, slim `RULES.md` (27 lines), `AGENTS.md` (38), `PIPELINE.md`, two playbooks, 10 commands, 12 templates, artifact paths, fresh-context Verify rule, ticket-slicing, playbook-to-todo, Learn correction ladder, verification-skill generator. Applied end-to-end on Ledgerly (discovery/research/spec/tickets/plan/tdd/verification/convergence/review/handoff/retro). Deductions: 9 of 17 skills are manual-only (`disable-model-invocation: true`), so only 8 are model-routed; `implement-spec` integration-branch flow and several skills were never exercised (recorded as not-applicable); the pipeline is ceremony-heavy and relies on self-discipline; overlapping docs restate the same stages. |
| 2 | Install and distribution | 15 | **14.0** | Stdlib copy-only `install.py` with thin `install.sh`/`install.ps1`; 5 targets + `all`; `--dest/--commands/--payload/--dry-run/--force/--home`; 17 skills + 10 commands correct per target; payload clean (17 skills, 10+10 commands, static 48/48 with generated skill, outcome 7/0/0, bank 8/0); spaces, no-clobber, force, dry-run and stderr UX notes verified; safety guards inspected and refuse out-of-root removal. Runtime proofs on Windows PS 5.1, pwsh 7, Git Bash, WSL, real Bash 3.2.57, Docker Debian 13; CI matrix ubuntu/macos/windows with SHA-pinned actions and tree-parity smoke; archive byte-identical to P with truthful sidecar. Deductions: macOS runtime not executed (workflow only), Codex/AntiGravity live runtime unverified, no uninstall/upgrade path, skill-first targets create 27 dirs (documented but noisy). |
| 3 | Verification and evidence integrity | 20 | **17.0** | Strong, largely behavioral sensor: 330 checks, fail-closed `verify_feature.py` with negative fixtures (pending/missing/blank/failing), 66/66 static + 7/0/0 outcome fixtures, bank validator 111/0, sync provenance check, docs stale-claim detector with negative probes, live runner fail-closed/absent-omp behavior; raw JSONL preserved and independently re-parsed (204/68/203, 96/96, 69/96 with 27 token-limit failures); table-vs-raw 0 mismatches; 193/193 hashed artifacts exact; harness counts reproducible; Ledgerly 60 tests/10 gates/48/48/7/7/31 reproduced; fresh-context review chain shows a real High defect (Windows CLI CRLF) found and fixed with red-before-green; no fabricated output found. Deductions: `verify.py` is a 4,092-line lexical/regex monolith (brittle, hard to maintain), several checks are self-referential doc-text assertions; two current-state docs carry stale sensor counts (below); provenance 1/17 impossible to verify online; live evals are single-vendor and the A/B shows no measurable lift. |
| 4 | Skill quality and provenance | 15 | **13.5** | 17 upstream snapshots pinned to full commit SHAs; `sources.lock.json` records tree + description-independent body hashes; local 17/17 bodies match; per-skill `LICENSE` and `NOTICE.md`; `agents/openai.yaml`; deterministic description overrides with negative boundaries and Cantonese/mixed triggers (4,543 chars < 5,000 budget); bodies not edited in place; 16/17 tree+body hashes independently verified online, 1/17 honestly blocked. Upstream Matt Pocock skills are high quality. Deductions: the 1/17 unverifiable skill (`memory-bank-management`, from a private repo) ships executable scripts and its body instructs `uv run scripts/...` while the kit advertises stdlib-only/no-uv and "never run skill-provided scripts" — an unflagged tension; that skill also references a non-existent `templates.obsidian/`; skill bodies are inherited rather than locally deepened; 7 skills are very small. |
| 5 | Context economy | 10 | **7.5** | Slim always-on layer (`RULES.md` 27 lines, `AGENTS.md` 38 lines), progressive disclosure, description budget enforced, stage-scoped reading, canonical bank order, skill bodies compact (7–122 lines), close-on-trigger instructions present. Deductions: default recover fast-path reads `activeContext.md` (5,113 bytes) plus `SESSION.md` (40,622 bytes, 12 verbose entries — roughly 10–11k tokens before work); README 19.4 KB, `RATING.md`/`RATING-EVIDENCE.md` 17.4/17.1 KB each, explainer page 204 KB; heavy duplication of the same evidence narrative across README/HANDOVER/plan/verification/activeContext/SESSION/logs; `verify.py` 4,092 lines. Real runtime context cost is high for a kit whose premise is context economy. |
| 6 | Continuity and memory bank | 10 | **8.5** | Complete bank (projectbrief, activeContext, SESSION, master-plan, logs, archive, plans); append-only SESSION with `Verified` command/result; 12 current entries (<20) with 11 archived; validator (111/0 kit, 31/0 Ledgerly) checks headers, dates, Verified evidence, traceability; activeContext has recovery instructions and parked list; handoff/retro artifacts; fresh-context recovery and resume demonstrated on Ledgerly; archive threshold behavior covered by outcome/validator fixtures. Deductions: SESSION/logs/activeContext duplicate the same SHA-and-command narratives at length; `activeContext.md` is a dense changelog (lines up to 977 chars) rather than a terse current state; recovering into the kit requires following a long chain of review SHAs; the kit history shows repeated rating/remediation cycles that the bank records verbatim. |
| 7 | Documentation honesty and maintainability | 10 | **8.5** | Unusually transparent: parked items explicit everywhere; no Grade A claim; A/B null result (0.0 pp lift, 0 skill reads) published; second-model failure details (27 token-limit errors) published; provenance 16/17 vs 1/17 disclosed; historical ratings and archives labelled historical/superseded; review chain preserves blocked verdicts and remediation; stale-claim detector with negative fixtures; archive sidecar verified truthful. Deductions: extensive duplication/verbosity across README, HANDOVER, RATING, RATING-EVIDENCE, plan/verification, page; two current-state docs cite stale sensor counts — `plan.md` ("current verify 326/0, docs 80/0") and `verification.md:41` ("326 passed ... docs 80/0") — while the actual P tree is 330/0 and docs 84/0 (the review chain itself records 330/84); maintainability burden of a 4,092-line regex sensor and a 204 KB hand-maintained HTML page; K/L/row label collision existed and was patched. |
| 8 | Eval realism | 5 | **3.0** | Real-menu eval is a genuine improvement (model-visible 8-skill menu, 32 cases×3, 96/96, 9 manual-only skills explicitly skipped) and was repeated on a second provider; harness-level real `skill://grilling` load/follow observed; A/B ran on the real Ledgerly repo with hidden tests and hash-pinned artifacts; limits are stated. But: the authoritative real-menu sample is tiny (4 cases per 8 skills, one strong model, 100% pass = ceiling); 9 skills have no model-routing evidence; second-model run is dominated by provider token-limit errors and a 12-case subset; the 12-run A/B produced 0.0 pp lift with zero `skill://` reads in kit runs, so there is no evidence the skills improve task outcomes; trigger prompts remain synthetic. Honest, but realism is limited. |

### Total, grade, confidence, deciding criterion

| | |
|---|---|
| **Total** | **85.0 / 100** |
| **Grade** | **B** (80–89) |
| **Confidence** | High (~0.85): all core claims independently reproduced from the tree/artifacts; residual uncertainty is whether paid/remote items (macOS, remote CI, human UI) would change sub-scores. |
| **Deciding criterion** | **Verification and evidence integrity (17.0/20)** is the strongest pillar and the main reason the kit is a solid B; the shortfall from A is driven by **Eval realism (3.0/5)** and **Context economy (7.5/10)**, reinforced by residual documentation count drift and the monolithic sensor, not by any integrity failure. |

## 4. Key findings and risks (severity)

| ID | Severity | Finding |
|---|---|---|
| F-01 | **Low** | Stale current sensor counts in frozen docs: `memory-bank/plans/2026-12-23-real-project-a-grade/plan.md` ("current verify 326/0, docs 80/0") and `verification.md:41` ("326 passed ... docs 80/0") vs actual P tree **330 passed / 84 docs** (review chain records 330/84). Understates rather than overstates, but contradicts "current". |
| F-02 | **Low–Medium** | Upstream `memory-bank-management/SKILL.md` instructs `uv run scripts/*.py` and references missing `templates.obsidian/`, conflicting with the kit's stdlib-only/no-uv and "never run skill-provided scripts" posture. This skill is the one whose upstream (1/17) cannot be online-verified. Not flagged in NOTICE/README. |
| F-03 | **Medium** | Eval realism ceiling: authoritative real-menu eval is 8 skills × 4 cases × 3 on one model at 96/96; A/B 12 runs shows 0.0 pp lift and 0 skill reads in kit runs; 9/17 skills have no model-trigger evidence. Honest, but cannot support a strong claim that the skill set improves outcomes. |
| F-04 | **Low–Medium** | Context economy: default recovery reads ~45 KB (`activeContext.md` + `SESSION.md`) before work; README 19 KB, RATING pair 34 KB, page 204 KB, with heavy narrative duplication across docs and bank. |
| F-05 | **Low** | `scripts/verify.py` is a 4,092-line mostly lexical/regex sensor; doc-honesty checks assert wording patterns, which is brittle and partly self-referential. Negative fixtures exist, but maintenance risk is real (acknowledged as R16). |
| F-06 | **Low** | Parked/unverified distribution surfaces: macOS runtime, live Codex/AntiGravity runtime, remote CI matrix, human manual UI/spreadsheet checks, and 1/17 provenance. All are explicitly labelled parked; no false verification claim found. |
| F-07 | **Informational** | Archive, sidecar, evidence hashes, table-vs-raw parity, artifact manifest (193/193, sha `bdb2714f...`) and Ledgerly pack parity (28/28) all verified exactly; no secrets, caches, `.git`, or nested archives in the release zip. |

No P0/P1 integrity defect (no fabricated evidence, no parked item claimed verified, no false archive/hash/file-count claim, no broken gate).

## 5. Parked / unverified items (as recorded, not counted as failures)

- Remote CI matrix and any push (workflow statically inspected; never run/pushed).
- macOS runtime (no macOS host; CI matrix includes it).
- Live Codex and AntiGravity runtimes (Codex temp-home skill load unobserved; AntiGravity CLI absent).
- Human manual Ledgerly visual/mobile inspection and spreadsheet-open check (`Manual: not performed`, parked); scripted Chrome CDP evidence recorded instead.
- Upstream provenance for `wedsamuel1230/hook` (1/17; private/404/anonymous git blocked).
- Further paid/live model evals and a new external rating.

## 6. Next actions (if the owner wants to close the gap to A)

1. Fix the two stale current counts (F-01) to `330 passed / 84 docs` and add a lightweight check that "current" count claims match `verify.py` (or avoid hard-coding counts in prose).
2. Note the `memory-bank-management` `uv run`/missing-template divergence in `NOTICE.md`/README and consider whether to keep its scripts pinned with a "review before use" warning (F-02).
3. Raise eval realism: more real-menu cases per skill, a second strong model without token-limit truncation, and at least one task where the kit arm actually reads `skill://` (or explicitly scope the claim to routing-only) (F-03).
4. Trim context cost: make `SESSION.md`/`activeContext.md` terse indexes (link to logs/evidence), shorten README's rating history, and move duplicated evidence narratives to one canonical location (F-04).
5. Reduce `verify.py` monolith risk by splitting categories into modules without changing behavior (F-05).
6. Optional: exercise `implement-spec` integration-branch flow and a real Codex/AntiGravity load before claiming those targets runtime-verified (F-06).

---

Independent table and total above were written before reading `RATING.md`/`RATING-EVIDENCE.md`. Post-hoc comparison follows only after this point.

## 7. Post-hoc comparison with `RATING.md` / `RATING-EVIDENCE.md`

After writing the independent table above, I read `RATING.md` and `RATING-EVIDENCE.md`.

| Item | Independent (this report) | Recorded in `RATING.md`/`RATING-EVIDENCE.md` |
|---|---|---|
| Current recorded snapshot | P `aa19cf...` evaluated; prior scores ignored while scoring | 87.0/B at M `45fe1bc` (previous snapshot); P explicitly described as "final post-round-6 frozen tree; next step new external fresh-context rating" |
| Total / grade | **85.0 / B** | **87.0 / B** at M |
| Workflow | 13.0 | 13.5 |
| Install | 14.0 | 14.0 |
| Verification | 17.0 | 17.5 |
| Skill quality / provenance | 13.5 | 13.5 |
| Context economy | 7.5 | 8.0 |
| Continuity / bank | 8.5 | 8.5 |
| Docs honesty / maintainability | 8.5 | 8.5 |
| Eval realism | 3.0 | 3.5 |

Same grade band (B); 2.0 points lower overall, driven by my stricter treatment of the stale current counts, the 4,092-line regex sensor, the ~45 KB recovery read, and the ceiling/zero-lift eval evidence. No score was adjusted toward the recorded values.

Claims in `RATING.md`/`RATING-EVIDENCE.md` spot-checked against actual artifacts (all consistent):

- Raw 87.0/B verdict report sha256 `59ef7cc8...` matches `raw-report-2026-12-23-final-verdict.md`; it is a preserved prior report (not edited).
- Manifest hash `bdb2714f...` matches `evidence/live/artifacts/MANIFEST.md` (193 rows + manifest = 194 files; I verified 193/193).
- Real-menu raw `f252bc7f...` and results `82c1ce32...`; copilot raw `30ca64b5...` and results `8fc4fd06...`; subset `90d1cb99...`; rerun raw `13c355b9...` — all match actual files.
- M archive `ee79d925...` / 3,343,790 bytes / 475 entries is labelled **historical/superseded**; the current P archive/sidecar (`9b3a8bc4...`, 3,345,140 bytes, 483 entries) matches the RATING wording ("final release archive built from this final post-round-6 frozen commit tree + external sidecar"). No old hash is claimed current.
- Harness counts `286/294` `<skills>` entries, `362/370` listing bullets (total `365/373`) match my independent recount of the render gz files.
- Provenance limits (16/17 online, 1/17 blocked) and second-model limits (27 token-limit failures, 69/96, 27/32 cases) match the raw JSONL I parsed.

One consistency note (not a false claim, already flagged in the tree's own open items): `RATING.md` headlines `87.0/B` for frozen snapshot **M**, while the evaluated frozen tree is **P**. The document repeatedly states P is the final post-round-6 tree whose new rating is the next step, so this is transparent, but a casual reader may read "current" as P. Recommend prefixing the headline with "current recorded rating (at snapshot M; tree P pending re-rating)".
