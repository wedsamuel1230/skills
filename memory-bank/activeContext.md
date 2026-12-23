# Active Context

## Agent Context

Portable skills kit (17 pinned upstream snapshots + seven-stage pipeline), not an application. Root skill folders are read-only snapshots; plans/evidence live under `memory-bank/plans/`. Stdlib installer targets omp, Claude Code, Codex, AntiGravity and project-local agents on Windows/macOS/Linux. Packaged skills: 8 model-invocable in this harness; 9 are `disable-model-invocation: true` manual-only commands.

## Current Task

Current recorded rating: independent external fresh-context **87.0/100 (B)** verdict at frozen snapshot M `45fe1bc51ee4d6998d0243859bbc9c95a97c89a8` (`evidence/rater/raw-report-2026-12-23-final-verdict.md`, raw sha256 `59ef7cc8...`; prompt/metadata `prompt-2026-12-23-final-verdict.md`/`metadata-2026-12-23-final-verdict.md`; criteria W13.5, I14, V17.5, S13.5, C8, Continuity 8.5, Docs 8.5, Eval 3.5). Historical: 85.5/B at K `ecff964`, 88.0/B at `eb5e88c`, 86.5/B at `4253dd7`, 84.0/B at `f95dfe4`, plain-agent 85/B at `25a8f63`. No Grade A claim.

`memory-bank/plans/2026-12-23-real-project-a-grade/` (Ledgerly at `D:/Github/skills-e2e-project-2026-12-23`) is at Ledgerly HEAD `49c3cc0e887b6f1645d3e624f6ae221c31c6cede`: 60 tests, 10/10 gates, evidence pack 24/24 plan files + 3/3 docs + generated skill byte-identical.

- Live evidence: original 68-case synthetic-menu 204/204 aggregate-only historical; official raw-answer-backed rerun 203/204 trials (implement-pos-en-train 2/3, third `none`; implement avg 0.92, other 16 skills 1.00; 204 raw JSONL records, 0 parse errors/secrets); authoritative real-menu run 8 model-invocable skills, **32/32 cases ≥0.5, 96/96 trials**, 8 skills avg 1.00, 0 parse errors/secrets, 36 manual-only cases skipped for 9 `disable-model-invocation: true` command-driven skills (`evals/results-live-2026-12-23-realmodel.md` sha256 `82c1ce32...`, `evidence/live/real-menu-2026-12-23.md`, raw JSONL `f252bc7f...`); second-model subset 11/12 cases ≥0.5, 18/24 correct, 2 parsed wrong, 4 unparseable, one 0/2; A/B 12 runs null lift 6/6 vs 6/6 with 0 skill reads; Docker Debian 13/bash 5.2.37/Python 3.11.14 and real GNU Bash 3.2.57 proofs.
- Harness counts (F-07 wording fixed): **362/370** rendered `- ` bullet lines in the skill-listing section excluding 3 preamble rule bullets (control 365 / kit 373), **286/294** parsed `<skills>` entries; manifest SHA `bdb2714ff05217f6b7c085598d661bbe91acec910b9d4850e0d7d225f3da35a9` (193 rows + manifest = 194 files).
- Round-6 docs state: F-07/F-08 wording clarified (upstream snapshot date 2026-12-22 vs release/validation date 2026-12-23); M archive `ee79d925...` (3,343,790 bytes, 475 entries/files, 19 `SKILL.md`) is historical/superseded. Final release archive is built from this final post-round-6 frozen commit tree with external sidecar `D:/Github/skills-2026-12-23.zip.sha256`; no M-as-final claim and no old numbers claimed current.
- Review chain and appended historical reviews are recorded in `evidence/kit-review-fresh.md`; L `dabdd97` returned blocked and M fixed R5-01/R5-04. Next step: new external fresh-context rating of this final post-round-6 frozen tree; no Grade A claim.

- Post-87.0/B evidence: provenance partial independent — `mattpocock/skills` pinned commit HTTP 200, 16/16 folder trees and SKILL.md bodies match lock, local 17/17 body hashes match; `wedsamuel1230/hook` private/404/auth-blocked (1/17 credentialed; no full provenance claim) — `evidence/provenance-2026-12-23.md`. Second-model real-menu copilot/gpt-4o-mini: 32 cases ×3=96 trials, 27/32 cases ≥0.5, 69/96 trials passed; 27 provider HTTP 400 token-limit failures (12,288 cap), all 69 completed correct, 36 manual-only skipped — provider-limited lower bound; `evals/results-live-2026-12-23-realmodel-copilot.md` sha256 `8fc4fd06...`, `evidence/live/real-menu-copilot-2026-12-23.md`, raw gzip sha256 `30ca64b5...`. Current recorded rating remains 87.0/B at frozen snapshot M `45fe1bc`; review chain in `evidence/kit-review-fresh.md`; final release archive is built from this final post-round-6 frozen commit tree with external sidecar; next step new external fresh-context rating.
## Pending (parked only)

- [ ] Live Codex/AntiGravity runtime — parked.
- [ ] Remote CI matrix and any push — parked; needs Wed's confirmation.
- [ ] Real macOS runtime — parked (Bash 3.2.57 and Docker Linux proofs recorded).
- [ ] Human manual Ledgerly UI/spreadsheet-open checks — parked (`Manual: not performed`).
- [ ] Further paid evaluations/new external rating — require separate approval and pinned model.

## Recovery Instructions

Read `RULES.md`, `PIPELINE.md`, `memory-bank/SESSION.md` (archive pointer in `memory-bank/archive/sessions-2026.md`), then this plan's `plan.md`, `verification.md`, `risks.md`, `evidence/kit-fixes-2026-12-23.md`, `evidence/kit-review-fresh.md`, `evidence/zip-2026-12-23.md`, and `RATING.md`. Run `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py`. Ledgerly is managed by its own tickets; do not edit without owner coordination. Do not push, claim Grade A, or claim parked items without recorded output.

---
*Last Updated: 2026-12-23*
