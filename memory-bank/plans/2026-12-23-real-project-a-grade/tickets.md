# Tickets: Ledgerly real-project validation and honest evidence

**Feature:** 2026-12-23-real-project-a-grade
**Date:** 2026-12-23
**Project:** `D:/Github/skills-e2e-project-2026-12-23` (Ledgerly, baseline `4174309`, 39 tests; final `49c3cc0`, 60 tests)
**Status:** T01–T08 executed and evidenced through Z `7e3bfa3824eed326d0a90701a65810a46822e161`; current recorded rating **87.5/100 (B)** at Z (`evidence/rater/raw-report-2026-12-23-final-verdict-5.md`, 33,258 B sha `43875817...`, prompt/metadata `prompt-2026-12-23-final-verdict-5.md`/`metadata-2026-12-23-final-verdict-5.md`; W13.5/I14.0/V17.5/S13.5/C8.0/Cont9.0/Docs8.0/Eval4.0). Z is rated tree; historical 86.0/B at W `8b0644e`, prior 88.5/B at T, 87.0/B at R, 85.0/B at P, 87.0/B at M, 85.5/B at K, 88.0/B, 86.5/B, 84.0/B, plain-agent 85/B (`docs/rating-history.md`); next rating follows final frozen commit; no Grade A claim.

## T01–T08 records

- [x] **T01 Ledgerly baseline/adoption:** baseline `4174309` 39 tests; payload adoption, `/setup` docs/agents, `/recover` recorded; 17 skills + 10 commands both command dirs; `check.py` green; `evidence/e2e/ledgerly-plans/evidence/`.
- [x] **T02 Discover/Define/Plan:** discovery/research/spec/tickets/plan/principles/risks/TDD/verification under `memory-bank/plans/2026-12-23-csv-export`; plan correction at `49c3cc0`; pack parity 28/28 normalized-content (24/28 raw-byte; 4 EOL-only).
- [x] **T03 Build/TDD:** CSV export service/CLI/HTTP/web/tests; 60 tests, 10/10 gates, static 48/48, outcome 7/0/0, bank 31/0; scripted Chrome evidence; manual UI/spreadsheet checks parked.
- [x] **T04 Kit installer/verification fixes:** copy-only stdlib installer, payload 17 skills + 10+10 commands, generated `verify-*` exclusion, wrappers; first-write guard fixed post-W (explicit `--dest`/`--commands`/`--payload` refuse filesystem roots and both configured and actual OS home directories (`HOME`/`USERPROFILE`/`Path.home`) before writing; legitimate subdirectories under home allowed); targeted checks in `scripts/verify.py`.
- [x] **T05 Runtime/platform proofs:** real GNU Bash 3.2.57 Linux and Docker Linux (Debian 13, bash 5.2.37, Python 3.11.14) recorded; `bash -n` 5/5; macOS/remote CI parked.
- [x] **T06 Live/eval evidence:** synthetic rerun 68/68 cases/203/204 trials (204 JSONL); real-menu DeepSeek 32/32 cases/96/96 trials, 36 manual-only skipped, 0 errors; GLM-5.4 32/32 cases, **95/96 trials**, 0 errors, one false-positive negative `memory-bank-management-neg-en-train` trial 3 (case 2/3; skill 0.92, other 7 skills 1.00); copilot provider-limited 27/32 cases/69/96 trials (27 token-limit failures, completed correct); harness `skill://grilling`, counts 286/294 parsed `<skills>` and 362/370 total rendered `- ` bullets in full render minus 3 preamble (total 365/373); task A/B 12 runs 0.0 pp lift/0 skill reads, 194 artifacts; still synthetic 8-skill menu/single prompt.
- [x] **T07 Documentation honesty/checks:** stale-doc/link/outcome-ID/command-render/closure/provenance/archive/round-7/skill-following checks + probes in `scripts/verify.py`; rater-7/8/9 findings fixed; rater-9 F4-01..F4-08 tracked/handled; docs/context re-trim in `evidence/docs-trim-2026-12-23.md`; raw reports/review appends untouched.
- [x] **T08 External ratings/review loop:** ratings 84.0/B → 86.5/B → 88.0/B → 85.5/B (K) → 87.0/B (M) → 85.0/B (P) → 87.0/B (R) → 88.5/B (T) → 86.0/B (W `8b0644e`, historical) → **87.5/B (Z `7e3bfa3`)**; review chain/appends in `evidence/kit-review-fresh.md`; install/plan fixes documented; next rating after final frozen commit; no Grade A claim.

## Post-rating evidence records

- **Provenance:** 17/17 commits/folder trees verified online (16 Matt + private hook via authenticated `gh`); 16/17 upstream-identical bodies; `memory-bank-management` intentional local fork (6 content diffs, 17 CRLF/LF-only, preserved local `LICENSE`/`agents/openai.yaml`, upstream 4 `.pyc`, both absent `templates.obsidian/`; `body_sha256` local; `sync-skills.py --check` offline/local-only; Option B in NOTICE/MANIFEST/README); `evidence/{provenance,hook-upstream-diff}-2026-12-23.md`.
- **Skill-following A/B #1:** `evidence/live/skill-following-ab-2026-12-23.md` (sha `962bc29c...`; 89 files/1,449,381 B): overall null **0/3 vs 0/3 (0.0 lift)**; pre-registered rubric not changed; single model/n=3/structural regex; kit `skill://grilling` 3/3 vs bundled control `skill://grill-me` 3/3; subchecks kit ≥4 numbered questions 3/3 vs control 0/3; no capability claim.
- **Skill-following A/B #2:** `evidence/live/skill-following-ab-2-2026-12-23.md` (sha `91bc0fc0...`; 89 files/1,122,448 B): primary **0/3 vs 3/3 (+100 pp)**, full **0/3 vs 2/3 (+66.7 pp)**; **caveat** bold-numbered control questions not matched by pre-registered regex give sensitivity ~2/3 control (~+33 pp), not primary; no general/task-outcome lift claim.
- **implement-spec:** temp Ledgerly clone PASS, **not production Ledgerly**: T1→T2 fresh `omp` sessions, 44 tests, 46-46 contract, `check.py` OK; tracker/PR/code-review skipped; report `evidence/implement-spec-2026-12-23.md`; 37 artifacts + MANIFEST = 38 files/678,598 B under `evidence/implement-spec/`.
- **Rater-10 Z verdict:** raw report `raw-report-2026-12-23-final-verdict-5.md` (33,258 B sha `43875817...`); rater observed verify 396/0, docs 138/0, bank 152/0; findings I-01..I-09 tracked (monolith, density, eval ceiling, provenance local fork, snapshot history, archive weight, historical aggregate note, sidecar, parked); I-07 historical aggregate-only file annotated separately by `evals/results-live-2026-12-23.NOTE.md` (file untouched). Historical rater-9 W verdict: `raw-report-2026-12-23-final-verdict-4.md` (25,711 B sha `d1f5da11...`).
- **Archive:** exact archive metadata lives only in external sidecar `D:/Github/skills-2026-12-23.zip.sha256`; current docs generic; W/Z older metadata historical.

## Parked / open

- [ ] Remote CI matrix and any push — parked awaiting Wed confirmation; no push performed.
- [ ] Codex temp-home skill load, AntiGravity runtime, macOS runtime — parked.
- [ ] Human manual Ledgerly UI visual/mobile and spreadsheet-open checks — parked (`Manual: not performed`).
- [ ] Further paid evals and new external fresh-context rating after final frozen commit — require approval + pinned model (no Grade A claim).
