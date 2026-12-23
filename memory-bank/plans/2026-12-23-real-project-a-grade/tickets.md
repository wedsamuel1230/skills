# Tickets: Ledgerly real-project validation and honest evidence

**Feature:** 2026-12-23-real-project-a-grade
**Date:** 2026-12-23
**Project:** `D:/Github/skills-e2e-project-2026-12-23` (Ledgerly, baseline `4174309`, 39 tests; final `49c3cc0`, 60 tests)
**Status:** T01-T08 executed and evidenced through the 87.0/B external verdict at frozen snapshot M `45fe1bc`; current recorded rating **87.0/100 (B)** at M `45fe1bc51ee4d6998d0243859bbc9c95a97c89a8` (`evidence/rater/raw-report-2026-12-23-final-verdict.md`, sha256 `59ef7cc8...`, prompt/metadata final-verdict alongside); prior **85.5/B** at K `ecff964`, 88.0/B at `eb5e88c`, 86.5/B at `4253dd7`, 84.0/B at `f95dfe4`, plain-agent 85/B at `25a8f63` are historical. No Grade A claim. Review chain is recorded in `evidence/kit-review-fresh.md`; final release archive is built from this final post-round-6 frozen commit tree with external sidecar `D:/Github/skills-2026-12-23.zip.sha256`; next step new external fresh-context rating.

## T01-T08 records

- [x] **T01 Ledgerly baseline and adoption:** baseline commit `4174309` 39 tests; payload adoption, `/setup` docs/agents, `/recover` recorded; 17 bundled skills + 10 commands in both command dirs; `check.py` green; evidence in `evidence/e2e/ledgerly-plans/evidence/`.
- [x] **T02 Discover/Define/Plan:** Ledgerly research/discovery/spec/tickets/plan/risks/TDD/verification artifacts under `memory-bank/plans/2026-12-23-csv-export`; plan re-review correction at `49c3cc0`; byte-identical pack 24/24 plan files + 3/3 docs subset + generated `verify-ledgerly/SKILL.md`.
- [x] **T03 Build/TDD:** Ledgerly CSV export implementation across service/CLI/HTTP/web/tests; final 60 tests, 10/10 gates, static 48/48, outcome 7/0/0, bank 31/0; recorded Chrome UI evidence.
- [x] **T04 Kit/verification/installer defect fixes:** copy-only stdlib installer, payload 17 skills + 10+10 commands, generated `verify-*` exclusion, wrapper/Git Bash support; targeted checks in `scripts/verify.py`.
- [x] **T05 Runtime/platform proofs:** real GNU Bash 3.2.57 Linux and Docker Linux (Debian 13, bash 5.2.37, Python 3.11.14) recorded; `bash -n` wrappers 5/5; macOS and remote CI parked.
- [x] **T06 Live/eval evidence:** original 68×3 synthetic-menu 204/204 aggregate-only historical; raw-answer-backed rerun 68/68 cases ≥0.5, 203/204 trials, 204 raw JSONL records; authoritative real-menu eval 8 model-invocable skills, 32/32 cases ≥0.5, 96/96 trials, 36 manual-only cases skipped; raw JSONL 96 records, 0 parse errors/secrets; second-model subset 11/12 cases ≥0.5, 18/24 correct, 2 parsed wrong, 4 unparseable, one 0/2; harness session `skill://grilling` and counts **286/294** parsed `<skills>` entries with **362/370** rendered `- ` bullet lines in skill-listing section excluding 3 preamble bullets (total 365/373); task-level A/B 12 runs 0.0 pp lift, 194 preserved artifact files manifest sha256 `dfd6e525...`; no positive skill outcome lift claim.
- [x] **T07 Documentation honesty and checks:** stale-doc/link/outcome-ID/command-render/closure checks in `scripts/verify.py`; red-before/green-after preserved in `evidence/kit-fixes-2026-12-23.md`; F-07/F-08 wording clarified; `verify.py` **325/0**, docs **79/0**, feature **11/11**, static **66/66**, outcome **7/0/0**, sync OK, bank **105/0**.
- [x] **T08 External ratings and review loop:** external ratings recorded 84.0/B (`f95dfe4`) → 86.5/B (`4253dd7`) → 88.0/B (`eb5e88c`) → 85.5/B (K `ecff964`) → **87.0/B (M `45fe1bc`)**. Fresh review chain F-01..F-07 fixed at `f57e8d5`/`f686e4b`; N-01..N-03 fixed at `6a8064a`/`cd008aa`; L `dabdd97` append blocked on R5-01/R5-04; M fixed R5-01/R5-04 and passed independent verification. Review chain and appends are recorded in `evidence/kit-review-fresh.md`; final release archive is built from this final post-round-6 frozen commit tree with external sidecar; next step new external fresh-context rating. No M-as-final or old archive numbers current.

## Post-87.0/B evidence records

- **Provenance (partial independent):** `evidence/provenance-2026-12-23.md` records `mattpocock/skills` pinned commit online HTTP 200, 16/16 folder tree hashes and 16/16 SKILL.md body hashes match lock, local 17/17 body hashes match; `wedsamuel1230/hook` private/anonymously blocked (API/raw 404, anonymous git credentials required, token unset), 1/17 remains credentialed; no full provenance claim.
- **Second-model real-menu:** `evals/results-live-2026-12-23-realmodel-copilot.md` (sha256 `8fc4fd06...`), `evidence/live/real-menu-copilot-2026-12-23.md`, raw `evidence/live/raw-live-realmodel-copilot-2026-12-23.jsonl.gz` (sha256 `30ca64b5...`): `github-copilot/gpt-4o-mini` 32 cases ×3=96 trials, 27/32 cases ≥0.5, 69/96 trials passed, 27 provider HTTP 400 prompt-token-limit failures (12,288 cap), all 69 completed trials correct, 36 manual-only skipped; provider-limited lower bound, real-menu mechanics demonstrated on two models. Current recorded rating remains 87.0/B at M `45fe1bc`; review chain in `evidence/kit-review-fresh.md`; final release archive built from this final post-round-6 frozen commit tree with external sidecar; next step new external fresh-context rating.
## Parked / open

- [ ] Remote CI matrix and any push — parked awaiting Wed confirmation; no push performed.
- [ ] Live Codex temp-home skill load, AntiGravity runtime, macOS runtime — parked.
- [ ] Human manual Ledgerly UI visual/mobile and spreadsheet-open checks — parked (`Manual: not performed`).
- [ ] New external fresh-context rating of this final post-round-6 frozen tree + archive/sidecar — next step (no Grade A claim).
