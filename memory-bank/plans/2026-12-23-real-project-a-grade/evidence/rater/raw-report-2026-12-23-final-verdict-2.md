# Independent external evaluation — final verdict 2 (2026-12-23)

- **Evaluator:** external fresh-context AI evaluator (`external-rater-7`); no prior context on this repository; did not build, review, or edit any of the kit or Ledgerly changes.
- **Evaluation date:** 2026-12-23.
- **Frozen kit snapshot:** `D:/Github/skills` at commit `cd6f05b2af4e756bba2c5ae382244d5e8f006d6f` (verified: `git rev-parse HEAD` = `cd6f05b2af4e756bba2c5ae382244d5e8f006d6f`; working tree clean at start and end).
- **Validation vehicle:** `D:/Github/skills-e2e-project-2026-12-23` (Ledgerly) at commit `49c3cc0e887b6f1645d3e624f6ae221c31c6cede` (verified: `git rev-parse HEAD` matches; working tree clean at start and end).
- **Release archive:** `D:/Github/skills-2026-12-23.zip` (3,391,917 bytes) + external sidecar `D:/Github/skills-2026-12-23.zip.sha256`.
- **Scope / constraints:** read-only inspection; temp directories only for installer/payload/archive checks; no real-home writes; no kit/Ledgerly edits; no commit/push; no paid model calls; no `eval_skills.py --live`; recorded live artifacts (including raw JSONL) inspected instead. This report is the only file written (uncommitted).

**Independence statement.** The criterion table below was formed and written from my own inspection of the tree, evidence, and commands I ran, **before** opening `RATING.md`, `RATING-EVIDENCE.md`, or any prior raw rating report. Prior rating numbers that appear incidentally in plan/evidence/HANDOVER/README text were observed but ignored and did not influence these scores. A comparison against prior records is appended only after the independent table.

---

## 1. Method and commands run (observed outputs / exit codes)

All commands run from `D:/Github/skills` unless noted. Python commands used `PYTHONDONTWRITEBYTECODE=1` where applicable; `py_compile` caches created during inspection were removed (`git status --porcelain --ignored` clean at end).

| Area | Command | Observed result | Exit |
|---|---|---|---:|
| Snapshots | `git -C D:/Github/skills rev-parse HEAD`; `git status --porcelain` | `cd6f05b2af4e756bba2c5ae382244d5e8f006d6f`; clean | 0 |
| Snapshots | `git -C D:/Github/skills-e2e-project-2026-12-23 rev-parse HEAD`; `git status --porcelain` | `49c3cc0e887b6f1645d3e624f6ae221c31c6cede`; clean | 0 |
| Archive | `sha256sum skills-2026-12-23.zip`; compare sidecar | `222a1404ba8dba388ad667b78bcc77b65f3b86160b04c42ab1df84c4a1ddc8ac` (matches sidecar); size 3,391,917 B | 0 |
| Archive | `unzip -t D:/Github/skills-2026-12-23.zip` | `No errors detected in compressed data`; 495 files extracted | 0 |
| Archive | Python `zipfile`: `testzip()`, entries, `SKILL.md` count | `testzip() -> None`; **495 entries, 495 files**; **19 `SKILL.md`** (17 root + optional/writing-plans + evidence/e2e/ledgerly-skill) | 0 |
| Archive | Byte parity vs `git archive cd6f05b` export | 495/495 members, **0 missing, 0 extra, 0 byte diffs**; `install.ps1` CRLF in both per `.gitattributes` | 0 |
| Kit verify | `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` | **342 passed, 0 failed** (includes installer/payload smokes, static 66/66, outcome 7/0/0, feature gates F1–F11; categories docs 96, closure 14, etc.) | 0 |
| Kit docs check | `python scripts/verify.py --check docs` | **96 passed, 0 failed** | 0 |
| Kit feature gate | `python scripts/verify_feature.py 2026-12-22-mega-improvement` | **F1–F11 all PASS** | 0 |
| Kit static eval | `python scripts/eval_skills.py --static` | **66/66 checks passed, 0 failed** (17 skills, 4543/5000 description budget) | 0 |
| Kit outcome eval | `python scripts/eval_skills.py --outcome` | **7 passed, 0 failed, 0 pending** | 0 |
| Kit sync | `python scripts/sync-skills.py --check` | `OK: 17 bundled skills, 2 sources, 17 description overrides, 0 pending pin(s); lockfile bodies and descriptions match` | 0 |
| Kit bank | `python scripts/validate_memory_bank.py .` | **118 passed, 0 failed** | 0 |
| Shell syntax | `bash -n install.sh scripts/*.sh` (5 files) | all OK | 0 |
| Python compile | `python -m py_compile install.py scripts/*.py` | OK (caches removed afterwards) | 0 |
| Installer targets | temp `--home`, targets `omp|claude|codex|antigravity|project|all` | `omp` 17 skills + 10 commands; `claude` 17 + 10; `codex` 27 dirs (17+10 wrappers); `antigravity` 27 dirs; standalone `project` 27 dirs + 10 `.agents/commands` (**no `.opencode/commands`**); `all` exit 0 with stderr warning that project writes under cwd | 0 |
| Payload | temp `--target project --payload` with spaced path | **17** skills in `.agents/skills` (0 wrapper pollution), **10** `.opencode/commands`, **10** `.agents/commands`; payload static **48/48**; outcome **7/0/0**; bank **8/0**; after `new_verification_skill.py ledgerly` 18 skill dirs and static still **48/48** | 0 |
| Guards/UX | dry-run / no-clobber / force / stderr notes | dry-run wrote 0 files; no-clobber preserved sentinel; `--force` replaced it; `--target project` and `--target all` stderr notes printed | 0 |
| Live raw — rerun | Python parse of `evidence/live/raw-live-2026-12-23.jsonl.gz` vs `evals/results-live-2026-12-23-rerun.md` | **204 records / 68 cases / 3 trials each**; 1 model; 0 errors, 0 parse failures; **203 passed**; 0 `?`; 0 secret hits; table-vs-raw **0 mismatches** | 0 |
| Live raw — real-menu DeepSeek | Parse `raw-live-realmodel-2026-12-23.jsonl.gz` vs result | **96 records / 32 cases ×3**; 0 errors/parse fails; **96/96 passed**; 0 `?`; 0 secrets; parity 0 mismatches | 0 |
| Live raw — GLM-5.4 | Parse `raw-live-realmodel-glm-5.4-2026-12-23.jsonl.gz` vs result | **96 records / 32 cases ×3**; 0 errors/parse fails; **95/96 passed**; one `memory-bank-management-neg-en-train` trial 3 false positive (`memory-bank-management`); 0 `?`; 0 secrets; parity 0 mismatches; result sha `13d6405a…` matches both copies; raw gzip sha `9ec91342…` matches | 0 |
| Live raw — copilot | Parse `raw-live-realmodel-copilot-2026-12-23.jsonl.gz` vs result | **96 records / 32 cases ×3**; **27 errors** (HTTP 400 token-limit), 27 unparseable, **69 passed**; all 69 completed trials correct; exit codes 69×0 / 27×1; 0 secrets; parity 0 mismatches | 0 |
| Historical original | Parse `evals/results-live-2026-12-23.md` | 68 rows, all **3/3 (204/204)**, 0 `?` | 0 |
| Harness artifacts | A/B manifest verification | 193 listed rows + `MANIFEST.md` = **194 files**; 193/193 size+SHA match; 0 missing/bad; 194 files on disk | 0 |
| Kit docs metrics | actual `wc -c/-l` | activeContext **2,012 B/25**; SESSION 44,839/269 (13 entries); archive 11 entries; SESSION-INDEX 6,403/44; README 10,985/113; RATING 8,019/60; RATING-EVIDENCE 7,845/40; HANDOVER 9,949/121; verify.py 168,331/4,315 — matches docs-trim table | 0 |
| Provenance online | `curl -H Accept: application/vnd.github+json` commit endpoints | `mattpocock/skills` pinned commit **HTTP 200**; `wedsamuel1230/hook` pinned commit **HTTP 404** (consistent with evidence's 16/17 online, 1/17 blocked) | 0 |
| Ledgerly check | `python scripts/check.py` | **Ran 60 tests ... OK**, CLI `--help` smoke passed, `All checks passed.` | 0 |
| Ledgerly tests | `python -m unittest discover -s tests` | **60 tests OK** | 0 |
| Ledgerly JS | `node --check web/app.js` | OK | 0 |
| Ledgerly gates | `python scripts/verify_feature.py memory-bank/plans/2026-12-23-csv-export` | **F1–F10 PASS** | 0 |
| Ledgerly evals | `--static`; `--outcome` | **48/48**; **7 passed, 0 failed, 0 pending** | 0 |
| Ledgerly bank | `python scripts/validate_memory_bank.py .` | **31 passed, 0 failed** | 0 |
| Ledgerly pack parity | `cmp` evidence pack vs live tree | 24/24 plan files, 3/3 docs subset, generated `verify-ledgerly/SKILL.md` byte-identical; 24 files in plan dir; 0 diffs | 0 |
| Hygiene | `find` caches/strays; `git status --porcelain --ignored` | none in kit or Ledgerly after cleanup; kit 495 tracked files | 0 |

---

## 2. Independent criterion table (written before reading RATING.md / RATING-EVIDENCE.md / prior ratings)

| # | Criterion | Weight | Score | Evidence (positive / negative) |
|---|---|---:|---:|---|
| 1 | Workflow architecture and artifact model | 15 | **13.5** | **+** `RULES.md` always-on layer; slim `AGENTS.md`; `PIPELINE.md` stages 0–6 with per-stage artifacts/gates; single/multi-session playbooks; 10 command files; templates (`discovery/spec/tickets/plan/verification/features/tdd/verify-app`); fresh-context review + acceptance audit + feature gates; `implement-spec` temp exercise; playbook-to-todo and `Skipped in <harness>` rules; verification-skill generator. **−** Heavy procedure duplication across RULES/PIPELINE/playbooks/commands (acknowledged tradeoff); owner name "Wed" hard-coded; 17 skills vs 10 commands with 9 manual-only; very large evidence artifact tree. |
| 2 | Install and distribution | 15 | **14.0** | **+** Copy-only stdlib installer (no network/npx/skill scripts); all 5 targets + all smoke pass; payload 17 skills + 10+10 commands; static 48/48, outcome 7/0/0, bank 8/0, generated `verify-*` excluded; no-clobber/force/dry-run/spaces guards; Bash/pwsh/PowerShell wrappers; real Bash 3.2.57 + Docker Linux + WSL proofs recorded; workflow matrix ubuntu/macos/windows with SHA-pinned actions; archive 495/495 parity, sha sidecar verified, `unzip -t`/`testzip` clean, 19 `SKILL.md`. **−** README install table claims `.agents/commands/ + .opencode/commands/` for standalone `--target project`, but standalone creates only `.agents/commands/` (`.opencode/commands/` appears only with `--payload`) — confirmed in temp smoke; macOS/remote CI/live Codex/AntiGravity load parked. |
| 3 | Verification and evidence integrity | 20 | **17.5** | **+** `verify.py` 342/0; docs 96/0; feature 11/11; static 66/66; outcome 7/0/0; sync OK; bank 118/0; mutation/red-green probes for docs/link/closure/mechanisms/payload; raw JSONL independent parse with 0 table mismatches, 0 secrets, 0 parse errors; A/B manifest 193/193 hashes + 194 files; archive parity; provenance 16/17 online (independently confirmed 200/404); Ledgerly 60 tests/10 gates/48/48/7/0/0/31/0 + pack parity; no caches/strays. **−** `verify.py` is a 4,315-line lexical/regex monolith that pins its own doc prose (brittle, high maintenance, partly self-referential); automated checks did not catch the final archive doc drift; `MANIFEST.md` hash drift happened twice before (guard not added); implement-spec raw session files remain only in temp (not committed; documented limit, not re-verifiable from the repo alone). |
| 4 | Skill quality and provenance | 15 | **13.5** | **+** 17 upstream snapshots pinned to full SHAs; `mattpocock/skills` 16/16 tree and body hashes verified online; local 17/17 body hashes match lock; per-skill `LICENSE` + `agents/openai.yaml`; descriptions adapted only via `overrides/descriptions.json` with negative boundaries + Cantonese; bodies verbatim; `sync-skills.py --check` green; optional `writing-plans` explicitly excluded with reason; NOTICE documents `memory-bank-management` upstream `uv`/missing-`templates.obsidian` divergence honestly. **−** 1/17 (`memory-bank-management`) provenance blocked privately (404/auth; no online verification); skill bodies are upstream quality (variable: 7–122 lines, one 11 KB); no per-skill task-level behavioral evaluation beyond trigger routing; 9 of 17 are manual-only. |
| 5 | Context economy | 10 | **8.5** | **+** `activeContext.md` 2,012 B/25 lines; `SESSION-INDEX.md` 6.4 KB with one line per entry; fast-path read order propagated to AGENTS/RULES/PIPELINE/playbooks/commands/templates; README 19.4→11.0 KB, RATING 17.4→8.0 KB, RATING-EVIDENCE 17.1→7.8 KB, HANDOVER 11.6→9.9 KB; history moved to `docs/{rating-history,evidence-history}.md`; RULES 1.9 KB, AGENTS 1.9 KB. **−** `SESSION.md` still 44.8 KB (append-only; index mitigates); PIPELINE (9.4 KB) + playbooks (5.4 + 4.1 KB) + RULES overlap; 269 evidence files; `pages/skills-pipeline.html` ~204 KB; verify.py 168 KB. |
| 6 | Continuity and memory bank | 10 | **8.5** | **+** activeContext current state + recovery instructions; SESSION append-only 13 entries + 11 archived in index; logs 2026-11-30/12-22/12-23; plan artifacts and verification traceability; handoff skill; pre-compact rule; concurrency rules; validator 118/0; archive threshold documented (13<20); Ledgerly bank 31/0 and plan reuse. **−** SESSION entries are verbose work logs (44.8 KB) rather than terse pointers; evidence directory bloats the bank and the validator walks every evidence file; archive already holds 11 older entries while threshold wording is "when index exceeds 20" (no contradiction, but the bank is large for a kit repo). |
| 7 | Documentation honesty and maintainability | 10 | **8.0** | **+** Explicit limits throughout: GLM-5.4 **95/96** with one false-positive negative (never 96/96); copilot provider-limited 27/32 cases; A/B 0.0 pp lift and 0 skill reads; implement-spec temp-clone only (skipped tracker/PR/code-review); 16/17 provenance; parked macOS/remote CI/live Codex/AntiGravity/manual UI; raw reports preserved unedited; historical vs current separated; docs-trim metrics match actual bytes/lines; NOTICE/F-02 divergence; licenses. **−** Internal archive docs remain stale vs the rebuilt archive: `evidence/zip-2026-12-23.md` calls the "current inspected archive" P (`aa19cf3`, 483 files, sha `9b3a8bc4…`), and RATING-EVIDENCE/plan.md/verification R15/risks R11,R13/tickets/projectbrief repeat the P archive as current, while the file at `D:/Github/skills-2026-12-23.zip` is now the R archive (495 files, sha `222a1404…`) per the updated external sidecar; no internal doc records the R rebuild. README project-target command table is inaccurate for standalone install (see criterion 2). Review chain appends end at Q with "final archive from R not yet built"; no closing append records the rebuild. |
| 8 | Eval realism | 5 | **3.5** | **+** Raw-answer-backed JSONL (204/68 rerun; 96 real-menu DeepSeek; 96 GLM-5.4; 96 copilot) with 0 parse errors and 0 table mismatches; real model-visible menu derived from `disable-model-invocation` (8 skills; 9 manual-only / 36 cases skipped, shown in table); two strong models both 32/32 cases (96/96 vs 95/96); copilot token-limit failure honestly analyzed (all 69 completed correct); A/B 12 runs with hidden tests + preserved 194-file manifest; harness session observed `skill://grilling` loaded and followed; implement-spec two fresh sessions; Ledgerly real-project validation. **−** Still single-prompt synthetic 8-skill menu, not multi-turn/task-level skill-use eval; A/B is at ceiling (0.0 pp lift, 0 skill reads in kit arm) so no capability claim; copilot run provider-blocked; no human/UI manual verification (parked). Realism ceiling is the main reason this is a B, not an A. |

**Total: 13.5 + 14.0 + 17.5 + 13.5 + 8.5 + 8.5 + 8.0 + 3.5 = 87.0 / 100**

**Letter grade: B (80–89).** Not A: the core architecture/install/verification are strong, but eval realism remains a ceiling (null A/B, single-prompt synthetic menu, 9 manual-only skills skipped), provenance is 16/17, several runtime surfaces are parked, and there are current documentation inaccuracies (final archive record stale; README project-target table wrong).

**Confidence: high (~0.85).** All deterministic checks and raw artifacts were independently reproduced; remaining uncertainty is in the un-rerun paid model calls (inspected from preserved raw JSONL), the temp-only implement-spec artifacts, and future/remote surfaces that are explicitly parked.

**Deciding criterion:** **Eval realism (3.5/5)**, reinforced by **partial provenance (13.5/15)** and the **documentation drift (8.0/10)**. If eval realism were stronger (task-level skill-use evidence with lift and multi-turn coverage) and the archive docs were aligned, this tree would plausibly reach low-A territory.

---

## 3. Key findings and risks

| ID | Severity | Finding | Evidence |
|---|---|---|---|
| F-01 | **Medium** | Current internal archive documentation is stale after the archive was rebuilt from commit R: the external sidecar truthfully records source R `cd6f05b`, 495 entries/files, 3,391,917 B, sha `222a1404…` (verified), but `evidence/zip-2026-12-23.md` still labels the "current inspected archive" as P `aa19cf3` / 483 files / `9b3a8bc4…`, and RATING-EVIDENCE.md:15, plan.md:14, verification.md R15, risks.md R11/R13, tickets.md:23, projectbrief.md:37 repeat P as current; no internal doc records the R rebuild and the final review append stops at Q ("archive from R not yet built"). The archive/checksum itself is correct and parity-verified; this is a stale-claim/documentation issue. | `ls -la`, `sha256sum`, sidecar, `zip-2026-12-23.md:4`, grep of archive hashes |
| F-02 | **Low** | README install table says `--target project` writes commands to `.agents/commands/ + .opencode/commands/`, but standalone `--target project` (no `--payload`) creates only `.agents/commands/`; `.opencode/commands/` is created only by `--payload` (10 raw commands there). Confirmed by temp smoke (`opencode=0` standalone vs `opencode=10` payload). HANDOVER and the prose flags paragraph are accurate; the table row is not. | temp installer smoke; `install.py:253-277, 414-445`; README table |
| F-03 | **Low** | `scripts/verify.py` is a 4,315-line, 168 KB lexical/regex monolith that asserts exact doc phrases and counts, including its own documentation. It is real and mutation-tested, but brittle and expensive to maintain; it also did not catch F-01. | `wc -l/-c`; structure of read checks |
| F-04 | **Low** | 1/17 skill provenance (`memory-bank-management`) cannot be independently verified online (GitHub 404/auth-blocked); local 17/17 body hashes match lock and the limitation is documented honestly. | `curl` 200/404; provenance evidence; `sync-skills.py --check` |
| F-05 | **Low** | `implement-spec` exercise raw sessions/results live only in temp (`implement-spec-exercise-2026-12-23-a`); the repo contains the evidence note with hashes but not the session JSONL, so full independent re-verification is not possible from the repo alone. Explicitly labelled temp-only. | `evidence/implement-spec-2026-12-23.md` |
| F-06 | **Low** | Eval realism remains bounded: single-prompt synthetic menu, 8 model-visible skills, 36 manual-only cases skipped, A/B null (0.0 pp lift, 0 skill reads in kit arm), copilot provider-limited. No overclaim is made; recorded as the main grade ceiling. | live raw parses; ab/harness docs |
| F-07 | **Informational** | Parked items are explicit and not claimed: macOS runtime, remote CI/push, live Codex/AntiGravity runtime, human manual Ledgerly UI/spreadsheet checks, and further paid evals/new rating. | README/HANDOVER/activeContext/verification |

---

## 4. Parked / unverified items (as labelled by the tree; no claim treated as verified)

- Remote CI matrix/push — parked (requires Wed confirmation). Workflows are statically checked only.
- macOS runtime — parked; real GNU Bash 3.2.57 Linux and Docker Linux proofs are recorded, plus PowerShell/Git Bash/WSL.
- Live Codex/AntiGravity runtime — parked; installer layout verified, Codex temp-home skill discovery was not observed (OS-profile root; `exec` 403), AntiGravity CLI absent.
- Human manual Ledgerly UI visual/mobile and spreadsheet-open checks — parked (`Manual: not performed`).
- Further paid/live model evals and a new external fresh-context rating — need separate approval and pinned model; `--live` not run by this evaluator.
- `implement-spec` temp-clone exercise — verified from evidence note only; skipped tracker/PR/code-review-agent steps; not production Ledgerly.
- `wedsamuel1230/hook` upstream provenance — blocked (private/404), 1/17 credentialed.

---

## 5. Next actions

1. Update `zip-2026-12-23.md`, RATING/RATING-EVIDENCE, plan/verification/risks/tickets/projectbrief and the review chain to record the **R** archive (495 files, sha `222a1404…`, sidecar) as current, keeping P/M/K/88-rater hashes explicitly historical; add a verifier check binding the sidecar/archive digest to current docs.
2. Fix the README project-target command table to distinguish standalone (`.agents/commands/`) from `--payload` (`.opencode/commands/` + `.agents/commands/`).
3. Consider simplifying `scripts/verify.py` into smaller checks or reducing doc-prose pinning so the sensor is less brittle and less self-referential.
4. If Grade A is sought: raise eval realism (multi-turn/task-level skill-use eval with a non-ceiling task, broader model-visible coverage or explicit manual-only evaluation, independent multi-turn harness runs) and resolve or explicitly scope the parked runtime/provenance surfaces.
5. Preserve raw artifacts and the honest limits; no claim changes without matching evidence.

---

## 6. Comparison with recorded prior ratings (read only after the independent table above was written)

After writing §2, I opened `RATING.md`, `RATING-EVIDENCE.md`, and the prior raw verdict (`evidence/rater/raw-report-2026-12-23-verdict-final.md`). No scores in §2 were changed.

| Criterion | Independent (this report, R `cd6f05b`) | Recorded current (rater-6, P `aa19cf3`) | Delta |
|---|---:|---:|---:|
| Workflow architecture | 13.5 | 13.0 | +0.5 (`implement-spec` exercise now closed on temp clone; still 9 manual-only, ceremony/duplication) |
| Install and distribution | 14.0 | 14.0 | 0 |
| Verification and evidence integrity | 17.5 | 17.0 | +0.5 (round-7 GLM raw/parity + implement-spec artifact + archive parity; monolith/stale-archive-check caveats remain) |
| Skill quality and provenance | 13.5 | 13.5 | 0 |
| Context economy | 8.5 | 7.5 | +1.0 (activeContext 2 KB, SESSION-INDEX, README/RATING trims measured; history moved to `docs/`) |
| Continuity and memory bank | 8.5 | 8.5 | 0 |
| Documentation honesty and maintainability | 8.0 | 8.5 | −0.5 (new final-archive doc drift vs rebuilt R archive; README project-target table; some prior stale-count issues fixed) |
| Eval realism | 3.5 | 3.0 | +0.5 (second strong model GLM 95/96 with one false positive; GLM 32/32 cases; limits unchanged: synthetic single-prompt menu, null A/B, 9 manual-only) |
| **Total** | **87.0 / B** | **85.0 / B** | **+2.0** |

**Comparison notes.** The independent total (87.0/B) is consistent in direction with the tree's post-P improvements (docs/context trim, second strong-model real-menu 95/96, implement-spec temp exercise, archive rebuilt from R with truthful sidecar/parity), while remaining in B because the decisive gaps are unchanged: eval realism ceiling (A/B 0.0 pp lift, 0 skill reads, synthetic single-prompt 8-skill menu, 36 manual-only cases skipped), partial provenance (16/17 online), parked macOS/remote CI/live Codex/AntiGravity/manual UI, and the lexical/regex verification monolith. My documentation score is slightly lower than the recorded 8.5 because the final R archive rebuild is not reflected in the internal current-state docs (they still describe the P archive) and the README project-target command table is inaccurate, though the external sidecar/archive themselves are truthful and parity-verified. No prior score was used to derive the independent table; the closeness of totals is convergent, not copied.

**On the recorded current rating:** `RATING.md` correctly frames **85.0/B at P** as the last external rating and explicitly says the next external rating follows the final frozen tree; it does not claim an A. That framing is honest. This report is an independent final verdict on commit R; it does not modify `RATING.md` (per scope) and should be treated as an uncommitted raw evaluator output until the maintainer records it.

---

## 7. Final summary

- **Rated kit:** `D:/Github/skills` @ `cd6f05b2af4e756bba2c5ae382244d5e8f006d6f` (verified).
- **Rated vehicle:** Ledgerly @ `49c3cc0e887b6f1645d3e624f6ae221c31c6cede` (verified).
- **Archive:** `D:/Github/skills-2026-12-23.zip` sha256 `222a1404ba8dba388ad667b78bcc77b65f3b86160b04c42ab1df84c4a1ddc8ac`, 495/495 entries/files, 19 `SKILL.md`, 0 parity diffs vs R export, sidecar truthful.
- **Independent total:** **87.0 / 100 — Grade B**, confidence high (~0.85).
- **Deciding criterion:** Eval realism (3.5/5), reinforced by partial provenance (13.5/15) and documentation drift (8.0/10).
- **Blocking defects for an A claim:** none found in integrity or install; the grade is held back by eval realism ceiling, parked runtime/provenance surfaces, and stale final-archive doc references.
- **No edits made** to kit/Ledgerly code/docs/skills; only this uncommitted report was written; no commit/push.
