# Independent external final verdict — 2026-12-23 (frozen commit M)

- **Evaluator:** independent external AI evaluator, new context; no prior work on this repository and no authoring/review role in any of the changes.
- **Date:** 2026-12-23.
- **Frozen kit snapshot:** `D:/Github/skills` commit `45fe1bc51ee4d6998d0243859bbc9c95a97c89a8` (commit M, `docs: finalize frozen evidence and release archive`). `git rev-parse HEAD` matched; `git status --porcelain=v1` was empty before this report and `git status --porcelain=v1 --ignored` was empty after I removed bytecode caches created by my own `py_compile` call (see Hygiene below). No tracked file was modified; this report is the only file written and is uncommitted.
- **Real-project validation vehicle:** `D:/Github/skills-e2e-project-2026-12-23` (Ledgerly) at local commit `49c3cc0e887b6f1645d3e624f6ae221c31c6cede` (`docs: correct stale plan re-review status`). HEAD matched; working tree clean; no `__pycache__`/stray files.
- **Release archive:** `D:/Github/skills-2026-12-23.zip` (3,343,790 bytes) and external sidecar `D:/Github/skills-2026-12-23.zip.sha256`. Sidecar states source commit M, 475 entries/files, 19 `SKILL.md`, SHA-256 `ee79d925cdda2cb5b492b071d42bce25a092ccd04ef3689120c6647a6c0dd327`.
- **Independence / isolation statement (honest):** my criterion judgments, scores and total below were formed from the tree, recorded evidence and commands I ran myself, not from any target grade or prior rating. I did **not** open `RATING.md`, `RATING-EVIDENCE.md`, any prior raw rater report, or prior score tables before writing this independent table. Two unavoidable incidental exposures occurred while inspecting the tree/evidence: the `README.md` layout table and the rater metadata file state the previously recorded verdict/score (85.5/B on commit K). I did not use those numbers to set, raise or lower any score; my independent findings and totals were derived before this table was written and were not adjusted to match them. I record this because strict "no prior score seen" ordering was not perfectly achievable without skipping required docs. The comparison with prior ratings is in a separate section **after** this table.

---

## 1. Commands run and exact observed results

All kit commands from `D:/Github/skills` with `PYTHONDONTWRITEBYTECODE=1` where applicable; installer/payload and smoke work only in temp directories; no paid/live model calls; `eval_skills.py --live` was **not** run.

### Kit gates

| Command | Observed result | Exit |
|---|---|---:|
| `git rev-parse HEAD` | `45fe1bc51ee4d6998d0243859bbc9c95a97c89a8` | 0 |
| `python scripts/verify.py` | **325 passed, 0 failed** (installer, verification, ci, supply-chain, bundle, context, mechanisms, docs, closure, static/outcome evals, feature gates F1-F11) | 0 |
| `python scripts/verify_feature.py 2026-12-22-mega-improvement` | **11 PASS** (F1-F11) | 0 |
| `python scripts/eval_skills.py --static` | **66/66 checks passed, 0 failed** | 0 |
| `python scripts/eval_skills.py --outcome` | **7 passed, 0 failed, 0 pending** | 0 |
| `python scripts/sync-skills.py --check` | `OK: 17 bundled skills, 2 sources, 17 description overrides, 0 pending pin(s); lockfile bodies and descriptions match` | 0 |
| `python scripts/validate_memory_bank.py .` | **105 passed, 0 failed** | 0 |
| `python scripts/verify.py --check docs` / `--check closure` | **79 passed, 0 failed** / **14 passed, 0 failed** | 0 |
| `bash -n install.sh scripts/*.sh` | 5/5 OK (`install.sh`, `eval-skills.sh`, `find_python.sh`, `verify-feature.sh`, `verify.sh`) | 0 |
| `python -m py_compile install.py scripts/*.py` | OK (compiled 8 files; my call created `__pycache__`/`scripts/__pycache__`, removed afterwards; working tree clean) | 0 |
| Bash-4 construct grep over `install.sh scripts/*.sh evals/*.sh` | `NO_BASH4_CONSTRUCTS` | 0 |

### Installer / payload smoke (temp dirs only)

| Check | Observed result | Exit |
|---|---|---:|
| User targets `omp`, `claude`, `codex`, `antigravity` with temp `--home` | 17 skills each (cumulative 17/34/61/88), 10 commands per target (`omp`/`claude`; codex/antigravity as 10 command-skill wrappers = 27 dirs) | 0 each |
| `--target project` temp cwd | 17 skills + 10 command-skill wrappers = 27 dirs in `.agents/skills`, 10 raw commands in `.agents/commands`; stderr note about cwd/`.agents` and `--dest` printed | 0 |
| Primary path `--target project --payload .` in a spaced path `my proj` | `.agents/skills` = **17** bundled skills (no wrapper pollution), `.agents/commands` = 10, `.opencode/commands` = 10, payload installed; stderr note states payload keeps 17 bundled skills | 0 |
| Payload gates | `eval_skills.py --static` **48/48**, `--outcome` **7/0/0**, `validate_memory_bank.py .` **8/0** | 0 |
| `--target omp --home <tmp> --payload <tmp>/proj --commands <tmp>/proj/.agents/commands` | home 17 skills + 10 commands; project 17 skills + 10 `.agents/commands` + 10 `.opencode/commands`; stderr empty | 0 |
| `--target all --home <tmp> --dry-run` from temp cwd | 0 files under home, 0 files under cwd; stderr note that `all` includes project/cwd | 0 |
| No-clobber sentinel on `tdd/SENTINEL` | preserved (`SENTINEL` still present), exit 0 | 0 |
| `--force` after sentinel | sentinel removed/replaced, exit 0 | 0 |

### Live-evidence checks (recorded artifacts only)

| Check | Observed result |
|---|---|
| Original `evals/results-live-2026-12-23.md` | 68 case rows, all `3/3` (204/204), 17 skill rows, 100 lines; sha256 `6db28b4a6bf4d31deaf4c98e9639dda155fec334280cb13c68a4a30be5e13bdb`, identical to evidence copy |
| Raw rerun `evidence/live/raw-live-2026-12-23.jsonl.gz` | 14,441 B, sha256 `13c355b9...`; 204 records / 68 cases / 3 trials; **203/204 passed**; 0 parse errors; 0 error fields; 0 unparseable; no secret-like strings; model `opencode-go/deepseek-v4.1-flash` |
| Rerun table-vs-raw parity (`evals/results-live-2026-12-23-rerun.md`) | 68 rows, **0 mismatches** (choice sequences, rates, skill/expect/split/lang all match raw); table sha `5acce073...`; `implement-pos-en-train` 2/3 (`implement, implement, none`), implement avg 0.92, other 16 skills 1.00 |
| Raw real-menu `evidence/live/raw-live-realmodel-2026-12-23.jsonl.gz` | 5,636 B, sha `f252bc7f...`; **96 records / 32 cases** × 3; **96/96 passed**; 0 errors/parse errors/unparseable/secrets; `menu_mode=real`; `menu_skills` = the 8 model-invocable skills |
| Real-menu table-vs-raw parity (`evals/results-live-2026-12-23-realmodel.md`) | 32 evaluated rows + 36 skipped manual-only rows; **0 mismatches**; table sha `82c1ce32...`; 8 exposed / 9 manual-only; 0 `?` |
| Second-model subset `evals/results-live-copilot-gpt-4o-mini-2026-12-23.md` | 12 cases × 2; **11/12 ≥0.5**, 18/24 correct, 2 parsed wrong, 4 unparseable (`?`), one 0/2 (`domain-modeling-pos-en-extra-train`); per-skill 0.50/0.88/0.88 — arithmetic matches claims |
| Harness render counts (`artifacts/harness/render-{control,kit}.txt.gz`) | inside `<skills>`: **286** (control) / **294** (kit) entries; total `- ` bullet lines 365/373, i.e. **362/370** excluding the 3 preamble rule bullets (consistent with docs); 8 kit skill delta |
| Harness sessions | Session A: 0 `skill://`; Session B: **24** `skill://grilling` occurrences, no files edited (sessions `.jsonl.gz` present) |
| A/B artifact pack (`evidence/live/artifacts/`) | **193** manifest rows + `MANIFEST.md` = **194** files, 0 missing/extra; 193/193 sizes and sha256 match; manifest sha256 **`dfd6e5255c65bb3fd688b6f3519de27ccda82017ed319405bdb63281d2dbe5a6`**; secret scan 0 hits; hidden tests and 12 run dirs present; 6/6 vs 6/6, 0 skill reads in kit runs per evidence table |
| Rater verdict artifact | `raw-report-2026-12-23-verdict.md` sha256 `dfe44702...` matches metadata; prompt/metadata files present |

### Archive verification

| Check | Observed result | Exit |
|---|---|---:|
| `sha256sum skills-2026-12-23.zip` vs sidecar | `ee79d925cdda2cb5b492b071d42bce25a092ccd04ef3689120c6647a6c0dd327` matches | 0 |
| `unzip -t` | `No errors detected in compressed data` | 0 |
| `zipfile.testzip()` | `None`; **475 entries / 475 files**; **19 `SKILL.md`** (17 root + `optional/writing-plans` + copied evidence `ledgerly-skill`); no `.git/`, no `*.zip` | 0 |
| Byte parity vs `git archive 45fe1bc5...` export | 475 export files vs 475 zip files; **0 diffs, 0 missing, 0 extra** (byte-identical incl. `install.ps1` CRLF/other LF) | 0 |
| Archive content spot check | includes `RATING.md`, `install.py`, `evidence/e2e/ledgerly-summary.md`, `evidence/live/real-menu-2026-12-23.md`, `raw-live-realmodel...gz`, `rater/raw-report-2026-12-23-verdict.md` | 0 |
| Old `D:/Github/skills-2026-12-22.zip` | exists untouched (429,181 B) | — |

### Ledgerly checks (read-only, no writes)

| Command | Observed result | Exit |
|---|---|---:|
| `python scripts/check.py` | Compiled 17 Python files in memory; **Ran 60 tests ... OK**; CLI `--help` smoke passed; `All checks passed.` | 0 |
| `python -m unittest discover -s tests` | **Ran 60 tests OK** (12 models, 6 storage, 17 service, 14 CLI, 11 server) | 0 |
| `node --check web/app.js` | no output | 0 |
| `python scripts/verify_feature.py memory-bank/plans/2026-12-23-csv-export` | **PASS F1-F10** (10/10) | 0 |
| `python scripts/eval_skills.py --static` | **48/48** | 0 |
| `python scripts/eval_skills.py --outcome` | **7 passed, 0 failed, 0 pending** | 0 |
| `python scripts/validate_memory_bank.py .` | **31 passed, 0 failed** | 0 |
| Evidence pack parity vs Ledgerly `49c3cc0` | 24/24 plan files, 3/3 docs subset, `verify-ledgerly/SKILL.md` all **byte-identical**; no Ledgerly plan files missing from pack | 0 |
| Commands / skills layout | `.agents/commands` 10, `.opencode/commands` 10; `.agents/skills` has 17 bundled + generated `verify-ledgerly` | — |
| `git status --porcelain=v1` | empty | — |

---

## 2. Independent criterion table

Scores below are my own, formed from the inspection and commands above. Scale: 0–weight.

| # | Criterion | Weight | My score | Evidence supporting the score | Limits / why not higher |
|---|---|---:|---:|---|---|
| 1 | Workflow architecture and artifact model | 15 | **13.5** | Seven stages with owner/artifact/gate in `PIPELINE.md`; always-on `RULES.md` (27 lines); 10 commands mapping stages; 12 templates; plan artifacts under `memory-bank/plans/<date>-<feature>/`; machine gates (`features.json`, `verify_feature.py` fail-closed); fresh-context review requirement; converge status; memory bank. Ledgerly actually exercised all stages end-to-end (adoption, `/setup` docs/agents, recover, discover/define/plan artifacts with ADRs/research, build across service/CLI/HTTP/web/tests/docs, verify with fresh reviewer at exact SHA, converge, learn), with F1-F10 gates and 60 tests. | Partly prose/harness-compliance-based (playbook-to-todo is instruction + recorded markers, not mechanically enforced); `implement-spec` integration-branch/fresh-implementer-per-ticket flow was not exercised (documented); `writing-for-agents` not applicable; `/setup` recorded through docs/agents and skipped harness steps rather than mechanical proof. Strong, not seamless or fully proven for every flow. |
| 2 | Install and distribution | 15 | **14.0** | Copy-only stdlib installer with 6 targets, flags (`--dest/--commands/--payload/--dry-run/--force/--home`), wrappers (`install.sh`, `install.ps1`), spaces, no-clobber, force-removal guards, payload (17 skills + 10+10 commands, no wrapper pollution), stderr UX notes; my temp smokes match. Runtime evidence: Windows PS 5.1/pwsh 7/Git Bash, WSL Ubuntu Bash 5.2.21, real GNU Bash 3.2.57 built in WSL (recorded syntax 6/6, installer 53/0, verification 50/0, static 66/66), Docker Debian 13 Bash 5.2.37 Python 3.11.14 proof. Archive: sha/size/entries/19 SKILL.md/`unzip -t`/`testzip`/0-diff parity vs M verified by me; sidecar truthful. | macOS runtime and remote CI matrix are unverified (honestly parked); installer itself does not verify upstream hashes at copy time (lockfile is a sync/verify control); Docker container full-verify recorded 2 failures at snapshot (the then-missing rerun file; later green on host, not re-proven in container); `--target omp --payload` installs 17 skills twice (home+project; deduped by harness, documented). |
| 3 | Verification and evidence integrity | 20 | **17.5** | `verify.py` 325/0, feature 11/11, static 66/66, outcome 7/0/0, sync OK, bank 105/0; fail-closed mutation fixtures and red-before-green evidence; fresh kit review chain with real findings/remediation (F-01..F-07, N-01..N-03, R2/R4/R5) and Ledgerly fresh review (blocked -> remediation -> ready at `17f6308`). I independently reproduced raw-vs-table parity (0 mismatches) for 204-record rerun and 96-record real-menu; verified hashes/manifest 193/193 + manifest, 0 secret hits, harness counts and `skill://grilling`, second-model arithmetic, Ledgerly pack byte parity, archive parity. | Last recorded fresh review verdict is **blocked at L `dabdd97`** (R5-01 stale explainer page, R5-04 archive build pending); commit M fixes the page/checks/archive, and I verified the page now shows 85.5 and the archive/sidecar are correct, but **no fresh-context reviewer re-verified M after those fixes**. The original 204/204 live run is aggregate-only (no raw); paid live runs cannot be re-run by me; upstream provenance hashes are checked only against the in-repo lockfile, not against upstream repos; many of the 325 checks are lexical/substring-based (acknowledged residual risk), though newer fixtures are behavioral. |
| 4 | Skill quality and provenance | 15 | **13.5** | 17 bundled skills pinned to full 40-hex upstream SHAs (`sources.json`), lockfile with tree/body hashes (0 pending pins), `sync-skills.py --check` verifies description/body parity offline, deterministic `overrides/descriptions.json` (17 descriptions, 4,543/5,000 chars, explicit boundaries + Cantonese/mixed phrases), per-skill `LICENSE`, `agents/openai.yaml`, symlink-safe sync, reviewed weekly sync PR workflow, SHA-pinned CI actions, NOTICE/MANIFEST inventories match, `optional/writing-plans` excluded and documented. | Upstream hashes could not be verified against live upstream (offline); skill body quality is inherited upstream and not independently audited for engineering correctness; 9/17 skills are manual-only (`disable-model-invocation: true`) so their descriptions are not model-visible/auto-triggered; description tuning against authored prompts risks overfitting (second-model subset shows 18/24 correct, 4 unparseable, one 0/2); bodies are snapshots rather than locally improved skills. |
| 5 | Context economy | 10 | **8.0** | `RULES.md` 1.8 KB, `AGENTS.md` 1.8 KB, `PIPELINE.md` 9.2 KB; explicit default/fast-path read policy (read `activeContext.md` + `SESSION.md`; plan artifacts only for active feature); payload excludes the kit's huge evidence pack; skill descriptions 4,543/5,000; 12 small templates; `AGENTS.md` is genuinely slim and routes to details. | Fast path still opens `memory-bank/activeContext.md` (4.7 KB) + `SESSION.md` (35.7 KB, 10 entries) ≈ ~10k tokens on every open; README 17.8 KB and HANDOVER 11.3 KB are large; repeated procedure wording across `RULES.md`/`PIPELINE.md`/playbooks (documented accepted tradeoff) adds load; kit's activeContext and SESSION carry round-by-round evidence detail. Good, not exceptional. |
| 6 | Continuity and memory bank | 10 | **8.5** | Full bank (`projectbrief`, `activeContext`, `SESSION`, `master-plan`, logs, archive, plans); append-only SESSION; archive rule >20 tested in temp (22 -> 12 archived/10 kept) and applied in kit (11 archived, 10 kept); `activeContext` single current state with recovery instructions; HANDOVER and `handoff.md`; validator 105/0 kit, 31/0 Ledgerly; Ledgerly fresh-context recover/review evidence and harness-level resume context; kit recovery instructions reference current evidence accurately. | `SESSION.md` entries are long (35.7 KB for 10 entries); kit `activeContext` recovery instructions point to many large evidence files; some historical "uncommitted tree" status wording needed later corrections (R5-03); true no-chat resume is demonstrated mainly on Ledgerly and by the fresh reviewers, not by an independent cold resume of the kit's own plan; SESSION archive removed 11 entries from the main file (archived, linked). |
| 7 | Documentation honesty and maintainability | 10 | **8.5** | Extensive, mostly accurate docs; parked items consistently listed as parked (macOS, remote CI/push, live Codex/AntiGravity, manual UI/spreadsheet checks, further paid/new rating); no Grade A or new-commit rating claim (current recorded 85.5/B explicitly at K, M unrated "next step"); version/date/counts (17 skills, 7 stages, 60 Ledgerly tests, 66/66, 325/0, 105/0) match my runs; all relative links resolve (verify docs 79/0); archive/sidecar/old-zip statements are truthful (verified); MANIFEST/NOTICE/CHANGELOG/plugin 0.3.0 align; ADRs 0001-0008. | `scripts/verify.py` is now 3,878 lines with many regex/string checks and growing fixtures — high maintenance surface (acknowledged as residual); README/HANDOVER hardcode rating history that must be edited each cycle and have needed repeated stale-claim repairs; historical evidence files contain superseded numbers across many sections, making it hard to tell current vs snapshot at a glance (several labelled, not all); the frozen tree's own final post-review fix state (M) is not confirmed by the last fresh review; README still says "Snapshot date: 2026-12-22" (upstream snapshot date, but release/plan work is 2026-12-23); plan.md's giant status paragraph is hard to maintain. |
| 8 | Eval realism | 5 | **3.5** | Static contract + deterministic outcome cases + live trigger runner with raw JSONL; authoritative real-menu run derived from actual `disable-model-invocation` frontmatter (8 model-invocable, 9 manual-only; 36 cases skipped): 32/32 cases ≥0.5, 96/96 trials, 0 errors, table/raw parity 0 mismatches; harness session observed `skill://grilling` loaded and behaviorally followed; second-model subset recorded honestly with 4 unparseable and one 0/2; task-level A/B preregistered, 12 runs, null lift 0.0 pp (ceiling effect, 0 skill reads in kit arm), raw artifacts preserved/verifiable. | Single model for the authoritative 32-case/96-trial run and for A/B; real-menu coverage is 32 cases (4/skill); 9 manual-only skills are out of auto-trigger scope by design; second model only 12 cases × 2 with 4 unparseable and a 0/2; no positive task-level lift/outcome evidence; A/B tasks were easy (ceiling) and kit arm never read a skill; harness evidence is one prompt pair; no human or cross-harness (Codex/Claude/AntiGravity) behavior. Honest and improved, but bounded. |

**Total: 13.5 + 14.0 + 17.5 + 13.5 + 8.0 + 8.5 + 8.5 + 3.5 = 87.0 / 100**
**Letter grade: B (80–89).** Not A: I cannot put Workflow/Verification/Skill/Context/Continuity/Docs/Eval-realism all at the A floor established in the rubric context (e.g., 90+ requires nearly all criteria at their maximum bands); the gaps are real but mostly bounded/known rather than integrity failures.
**Confidence:** Medium-high. The code, gates, archive, evidence hashes/parity, and Ledgerly checks were directly re-run/inspected; the main uncertainty is unrun macOS/remote CI, unpaid live re-runs, and subjective context-economy/documentation judgments.
**Deciding criteria:** Verification and evidence integrity (17.5/20 — outstanding evidence depth but the last round-5 fix state was not re-reviewed, and some checks/provenance remain self-referential), Eval realism (3.5/5 — real-menu closes the synthetic-menu gap for 8 skills but is single-model, small, and shows no outcome lift), and Context economy (8/10 — fast path still loads ~40 KB of bank docs). No P0 integrity defect found.

---

## 3. Findings and risks (independent)

| ID | Severity | Finding | Evidence / impact |
|---|---|---|---|
| F-01 | Low–Medium | **Final tree M has no fresh-context re-review after the last fixes.** The last review append is at L `dabdd97` and returns **blocked** (R5-01 stale explainer page; R5-04 archive build pending). Commit M updates the page (now 85.5), verify.py, docs and builds the M archive/sidecar, and I verified those fixes, but the reviewer's recorded last verdict remains "blocked" and no reviewer re-checked M. | `evidence/kit-review-fresh.md` tail; `RATING.md`/`HANDOVER.md` say the review chain closed at `cd008aa` (historical) and the L append is committed in M, without claiming M was re-reviewed. The round-5 fixes are mostly docs/page/checks/archive and were independently verified by me, so this is a process gap rather than a false evidence artifact. |
| F-02 | Low–Medium | **Eval realism remains bounded.** Authoritative real-menu eval is single-model 32 cases/96 trials (8 skills); 9 skills are manual-only; second-model 12-case subset had 4 unparseable and one 0/2; A/B is null (6/6 vs 6/6, 0 skill reads in kit tasks). | My parse of raw/table; evidence `real-menu-2026-12-23.md`, `ab-2026-12-23.md`, `results-live-copilot-gpt-4o-mini...md`. Honest, but does not prove task lift or cross-model/cross-harness auto-trigger. |
| F-03 | Low | **Context economy:** fast path reads `activeContext.md` (4.7 KB) + `SESSION.md` (35.7 KB for 10 entries); README 17.8 KB and HANDOVER 11.3 KB; rule/procedure wording duplicated across RULES/PIPELINE/playbooks. | File sizes; documented accepted tradeoff in `kit-polish-2026-12-23.md`. |
| F-04 | Low | **Maintainability:** `scripts/verify.py` is 3,878 lines / 325 checks with many lexical/regex rules and embedded fixtures; README/HANDOVER hardcode rating history; evidence files mix current and historical numbers across sections. | Code size; multiple earlier rounds of stale-claim fixes; residual text-presence checks acknowledged. |
| F-05 | Low | **Provenance verification is offline/self-referential.** Upstream SHAs and lockfile hashes are pinned and `sync-skills.py --check` passes, but nothing in this environment proves the upstream repos still match those commits (no network fetch). Description overrides and trigger prompts were authored by the same effort, so 1.00 trigger rates on the primary model are not independent evidence of skill quality. | `sources.lock.json`, `sync-skills.py --check`; second-model subset shows brittleness. |
| F-06 | Low | **Unverified platforms and runtimes (honestly parked):** macOS, remote CI matrix, live Codex skill load (403/OS-profile root), AntiGravity CLI, human manual Ledgerly UI/spreadsheet checks; Docker full verify's 2 snapshot failures were the then-missing rerun file (host now green; not re-proven in container). | `runtime-2026-12-23.md`, `docker-2026-12-23.md`, `bash32-2026-12-23.md`, plan parked list. |
| F-07 | Info | **Harness bullet-count wording:** "362/370 total rendered `- ` bullet lines" excludes the 3 preamble rule bullets (total 365/373; inside `<skills>` 286/294). The numbers are reproducible with that scope; wording could say "listing section". | My recount of `render-control/kit.txt.gz`. Not a false claim. |
| F-08 | Info | **Date wording:** `README.md` says "Snapshot date: 2026-12-22" while the tree/release work is 2026-12-23. This matches `MANIFEST`/`NOTICE` upstream skill snapshot date, but a reader may mistake it for the release date. | Docs. |
| F-09 | Info | **Archive/sidecar:** sidecar's 475/475, 19 SKILL.md, sha, testzip/unzip and 0-diff parity claims are all true as I verified; old 2026-12-22 zip untouched. | My commands. |

No fabricated evidence, false pass, or unrecorded live/remote claim was found. Parked items are clearly parked.

---

## 4. Parked / unverified items (as recorded, confirmed honest)

- macOS runtime (no host).
- Remote CI matrix and any push (no push confirmation; workflow exists and is pinned).
- Live Codex skill loading in an isolated temp home (Codex resolved OS-profile skill root; `exec` 403) and AntiGravity CLI runtime (absent; installer layout only).
- Human manual Ledgerly UI visual/mobile inspection and spreadsheet-open check (`Manual: not performed (parked; no human operator)`); scripted headless Chrome CDP evidence is separate.
- Further paid evaluations / a new external rating of the corrected tree (requires separate approval and pinned model).
- Original 204/204 synthetic-menu run is aggregate-only historical; the 68-case and real-menu runs were not re-executed by me (paid).

---

## 5. Next actions

1. Obtain a fresh-context re-review of exact commit M (or the tree after any further change) so the reviewer chain ends on a verdict for the shipped tree, not the earlier L blocker; if further changes are made, re-freeze/re-archive and update the sidecar.
2. When approved, run a multi-model or second-model real-menu check beyond 12 cases and a harder task-level A/B where the kit arm can plausibly read/use skills; keep the honest null-result framing until lift is shown.
3. If a remote push is authorized, run the CI matrix (especially macOS/Bash 3.2) and record run IDs; otherwise keep it parked.
4. Consider trimming the fast-path read cost (`SESSION.md` entry size/activeContext detail) and consolidating the duplicated rule/procedure wording if context economy matters more than redundancy.
5. Optionally add an install-time or release-time verification mode that can fetch/verify upstream provenance when online, while keeping copy-only installs.

---

## 6. Comparison with prior recorded ratings (written after the independent table above)

*(This section was appended only after the independent table above was written; it did not change any score. My table and total 87.0/B were fixed first.)*

After fixing the table above I opened `RATING.md`, `RATING-EVIDENCE.md`, and the prior verdict `evidence/rater/raw-report-2026-12-23-verdict.md`.

**What the recorded files say:** the current recorded verdict is **85.5/100 (B)** on commit K `ecff964681c5be5cd6f034bd7337085ad0d9b912` (`raw-report-2026-12-23-verdict.md`, sha256 `dfe44702...`). Historical: **88.0/B** at `eb5e88cd62ab65ee832e70de16daff6645282687` (`raw-report-2026-12-23-final.md`), **86.5/B** at `4253dd70d087441b4318253f845d10e26ec9e3c2`, **84.0/B** at `f95dfe460aecc50ee044761c4c6eebf243f2139c`, plain-agent **85/B** at `25a8f63`. `RATING.md`/`RATING-EVIDENCE.md` explicitly state no new rating is claimed for the round-5 corrected tree (M); my 87.0/B is an independent rating of M.

| Criterion | Weight | Recorded 85.5 (K `ecff964`) | Recorded 88.0 (`eb5e88c`, historical) | My independent (M `45fe1bc`) |
|---|---:|---:|---:|---:|
| Workflow architecture | 15 | 14.0 | 14 | **13.5** |
| Install and distribution | 15 | 14.0 | 14 | **14.0** |
| Verification and evidence integrity | 20 | 16.5 | 17 | **17.5** |
| Skill quality and provenance | 15 | 14.0 | 13.5 | **13.5** |
| Context economy | 10 | 8.0 | 8.5 | **8.0** |
| Continuity and memory bank | 10 | 9.0 | 9 | **8.5** |
| Documentation honesty and maintainability | 10 | 7.5 | 8.5 | **8.5** |
| Eval realism | 5 | 2.5 | 3.5 | **3.5** |
| **Total** | **100** | **85.5** | **88.0** | **87.0** |
| **Grade** | | B | B | **B** |

**Why my total differs from the recorded K verdict (85.5 → 87.0):** the round-5 tree changes the specific things the K verdict deducted for, and I verified those changes in M:
- Wrong `MANIFEST.md` hash in harness/AB docs is fixed to `dfd6e525...` (193 rows + manifest = 194 files; I re-hashed all 193 rows and the manifest).
- Stale `verification.md` 84.0/deferred and aggregate-only rationale wording is fixed; current `verification.md` states the 85.5 verdict on K and the round-5 corrections.
- The stale explainer page (last review's R5-01, current 88.0/B at `eb5e88c`) is fixed: `pages/skills-pipeline.html` now carries 85.5/B at `ecff964` with historical 88/86.5/84/85 clearly labelled (rendered body and hidden textarea).
- SESSION context weight was reduced: `SESSION.md` 10 entries / ~35.7 KB + `archive/sessions-2026.md` 11 entries (was 20 entries / ~59.6 KB), addressing part of the context/continuity deduction.
- The authoritative real-menu eval was added: 8 model-invocable skills, 32/32 cases ≥0.5, 96/96 trials, 0 parse errors/secrets, raw 96 records, table-vs-raw 0 mismatches (I parsed both). This substantially addresses the K verdict's "9/17 manual-only skills / synthetic menu" realism gap for auto-trigger, though 9 manual-only skills remain out of auto-trigger scope by design and the run is single-model/32 cases.
- Archive M is built from the frozen M tree with truthful external sidecar; I verified sha256 `ee79d925...`, 475/475 entries/files, 19 `SKILL.md`, `unzip -t`, `testzip` `None`, and 0-diff byte parity vs `git archive 45fe1bc`.

**Why I still do not reach A, and where I was slightly stricter than the recorded K verdict:**
- I scored Workflow 13.5 (vs 14), Skill quality 13.5 (vs 14) and Continuity 8.5 (vs 9) because of prose/harness-compliance dependence, the unexercised `implement-spec` fresh-implementer flow, manual-only skill coverage, and the still-large 35.7 KB SESSION fast path.
- **The last fresh review append is at L `dabdd97` with verdict `blocked` (R5-01 stale page, R5-04 final build pending).** M fixes those and I verified them, but no fresh-context reviewer has re-checked M; the recorded review chain ends on a blocker for the preceding commit. That keeps Verification at 17.5/20 rather than 18+ and is my main process finding (F-01).
- Eval realism remains 3.5/5: real-menu closes the synthetic gap for 8 skills, but it is one model on 32 cases/96 trials; the second model subset is 12 cases × 2 with 4/24 unparseable and one 0/2; A/B is null (6/6 vs 6/6, 0 skill reads in kit runs). No positive task-level outcome or multi-model evidence exists.
- Context economy remains 8/10: the fast path still opens ~40 KB (`activeContext.md` 4.7 KB + `SESSION.md` 35.7 KB); README (17.8 KB) and HANDOVER (11.3 KB) are large; RULES/PIPELINE/playbooks repeat procedure (documented tradeoff).
- Skill quality/provenance remains 13.5/15: pinned SHAs/lockfile/overrides/licenses/sync checks are strong, but upstream provenance was not verifiable offline and description tuning is evaluated on authored prompts and mostly one model.

**Status of the K verdict's specific findings at M (my verification):**

| K finding | Status at M | My evidence |
|---|---|---|
| Wrong manifest hash `cd62b902...` in harness/AB docs | **Resolved** | Both docs now cite `dfd6e525...`; actual file hash matches; 193 rows verified. |
| Stale `verification.md` 84.0/deferred and aggregate-only rationale | **Resolved** | Current file states 85.5/B on K and round-5 corrections; no stale current-state sentence found in my grep. |
| 9/17 manual-only skills in synthetic trigger menu | **Substantially improved, partial by design** | Authoritative `--real-menu` run on exactly the 8 model-invocable skills: 32/32 cases, 96/96 trials, 0 errors; 36 manual-only cases explicitly skipped; earlier 68-case runs labelled historical synthetic-menu. 9 skills still have no auto-trigger evidence (manual-only by `disable-model-invocation: true`). |
| No fresh review append at final commit | **Still open at M** | Last append is at L and is `blocked` (R5-01/R5-04); M fixes and builds but is unreviewed by a fresh reviewer. |
| Stale RATING/plan/Ledgerly plan wording | **Mostly resolved; one new minor ambiguity** | Ledgerly `49c3cc0` plan fix is in the pack and current docs; `RATING.md` uses "commit K" for `ecff964` while its ratings table labels `eb5e88c` row "K" and `ecff964` row "L" (F-10 Low). |
| SESSION 20 entries / ~59.6 KB | **Resolved/improved** | 10 current entries / 35.7 KB, 11 archived; validator 105/0. Still large for fast path (F-03). |
| K archive historical/superseded; final archive M | **Resolved** | M archive/sidecar built and independently verified (sha, 475 files, 19 SKILL.md, integrity, parity). |

**Additional finding from the comparison (F-10, Low):** `RATING.md` conflict: `RATING.md:3` and `RATING.md:11` call `ecff964` "commit K", while the "Plain-agent results" table (`RATING.md:115-116`) labels `eb5e88c` as rating row **K** (88.0) and `ecff964` as row **L** (85.5); `pages/skills-pipeline.html` repeats the same dual usage (table row "K | ... (eb5e88c; historical) | 88.0" alongside "frozen tree K (ecff964)"). This is a labelling ambiguity, not a factual score error: both commit SHAs and scores are correct and historical vs current is clear, but readers can confuse "rating K" with "commit K". Recommend renaming rating rows (for example R1..R5 or dates) or consistently spelling "commit K".

**Isolation note for this comparison:** prior numeric values were encountered incidentally before I wrote the independent table (README row, metadata file); I recorded that in the header. The independent table above was written and fixed first, and I did not change any score after reading `RATING.md`/`RATING-EVIDENCE.md`/the prior report. The fact that my total (87.0) lands between the recorded K verdict (85.5) and the historical `eb5e88c` rating (88.0) is a consequence of the round-5 evidence changes (real-menu, manifest-hash/page/SESSION/archive fixes) versus the still-open post-L re-review and bounded eval realism, not an attempt to match any prior score.

---

*Independent criterion table and total (87.0/100, B) written 2026-12-23 before opening `RATING.md`/`RATING-EVIDENCE.md`/prior raw reports; the comparison section was appended afterwards without changing scores. Only this report file was written; no commit was made. My own `py_compile` bytecode caches were removed; kit working tree contains only this untracked report.*
