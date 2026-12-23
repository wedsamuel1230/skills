# Plan: Ledgerly real-project validation and honest evidence

**Feature:** 2026-12-23-real-project-a-grade
**Date:** 2026-12-23
**Owner:** Main / Wed (decision owner); execution workers per ticket
**Status:** current recorded external fresh-context verdict is **87.0/100 (B)** on frozen snapshot M `45fe1bc51ee4d6998d0243859bbc9c95a97c89a8` (`evidence/rater/raw-report-2026-12-23-final-verdict.md`, sha256 `59ef7cc8...`, prompt/metadata `prompt-2026-12-23-final-verdict.md`/`metadata-2026-12-23-final-verdict.md`; criteria W13.5/I14/V17.5/S13.5/C8/Cont8.5/Docs8.5/Eval3.5). Prior ratings 85.5/B at K `ecff964`, 88.0/B at `eb5e88c`, 86.5/B at `4253dd7`, 84.0/B at `f95dfe4`, plain-agent 85/B at `25a8f63` are historical. No Grade A claim.

Baseline and final vehicle: Ledgerly `D:/Github/skills-e2e-project-2026-12-23` at `49c3cc0e887b6f1645d3e624f6ae221c31c6cede` (60 tests, 10/10 gates, plan re-review correction, evidence-pack parity). Kit snapshots: historical `cd008aa`, K `ecff964`, L `dabdd97`, M `45fe1bc`. Review chain and appended historical reviews are recorded in `evidence/kit-review-fresh.md`; L `dabdd97` returned blocked on R5-01/R5-04 and M fixed those. Final release archive is built from this final post-round-6 frozen commit tree with external sidecar `D:/Github/skills-2026-12-23.zip.sha256`; next step new external fresh-context rating; no Grade A claim.

## Scope and constraints

- Work only in `D:/Github/skills` for kit docs/checks; Ledgerly is read-only validation vehicle; no push without Wed confirmation; no paid calls without separate approval and pinned model.
- Raw reports, reviewer appends, raw JSONL/evidence artifacts remain unedited; historical ratings remain historical.
- Final archive architecture: this final post-round-6 frozen commit tree + external sidecar `D:/Github/skills-2026-12-23.zip.sha256`; no M-as-final or old archive hash/size/entry claim current. M archive (`ee79d925...`, 3,343,790 bytes, 475 entries/files, 19 `SKILL.md`) is historical/superseded.

## Evidence and current state

- **Live trigger/runtime:** original synthetic-menu 68×3 204/204 aggregate-only historical; official raw-answer-backed rerun 203/204 trials (204 raw JSONL records, 0 parse errors/secrets, no cherry-pick); authoritative real-menu eval 8 model-invocable skills, 32/32 cases ≥0.5, 96/96 trials, 8 skills avg 1.00, 0 errors/secrets, 36 manual-only cases skipped for 9 `disable-model-invocation: true` command-driven skills (`evals/results-live-2026-12-23-realmodel.md`, `evidence/live/real-menu-2026-12-23.md`, raw gzip `f252bc7f...`); second-model subset (gpt-4o-mini) 11/12 cases ≥0.5, 18/24 correct, 2 parsed wrong, 4 unparseable, one 0/2; task-level A/B 12 runs 6/6 vs 6/6, **0.0 pp lift** ceiling, 0 skill reads in kit runs, preserved under `evidence/live/artifacts/` (194 files, manifest sha256 `bdb2714ff05217f6b7c085598d661bbe91acec910b9d4850e0d7d225f3da35a9`).
- **Harness F-07 wording:** **286/294** parsed `<skills>` entries; **362/370** rendered `- ` bullet lines in the skill-listing section excluding 3 preamble rule bullets (total **365/373**), verified from `evidence/live/artifacts/harness/render-{control,kit}.txt.gz`.
- **Post-87.0/B evidence:** provenance partial independent (`evidence/provenance-2026-12-23.md`): `mattpocock/skills` pinned commit HTTP 200, 16/16 folder trees and 16/16 SKILL.md bodies match lock, local 17/17 body hashes match; `wedsamuel1230/hook` private/anonymously blocked (1/17 credentialed; no full provenance claim). Second-model real-menu `github-copilot/gpt-4o-mini` (`evals/results-live-2026-12-23-realmodel-copilot.md`, sha256 `8fc4fd06...`; `evidence/live/real-menu-copilot-2026-12-23.md`; raw gzip sha `30ca64b5...`): 32 cases ×3 =96 trials, 27/32 cases ≥0.5, 69/96 trials passed, 27 provider HTTP 400 prompt-token-limit failures (12,288 cap), all 69 completed trials correct, 36 manual-only skipped; provider-limited lower bound; mechanics demonstrated on two models.
- **Runtime proofs:** real GNU Bash 3.2.57 and Docker Linux (Debian 13, bash 5.2.37, Python 3.11.14) recorded; macOS/remote CI/live Codex/AntiGravity/manual UI checks parked.
- **Rating/docs:** current 87.0/B at M; prior 85.5/K, 88, 86.5, 84, 85 historical; F-08 snapshot date 2026-12-22 vs release/validation 2026-12-23 clarified; final manifest hash `bdb2714ff05217f6b7c085598d661bbe91acec910b9d4850e0d7d225f3da35a9` (193 rows + manifest = 194 files; R6-02 edit final); Ledgerly `49c3cc0`; SESSION 12 current entries (<20; archive holds 11 older); validator 111/0; current verify 326/0, docs 80/0, closure 14/0.
- **Review chain:** findings and appends are recorded in `evidence/kit-review-fresh.md` (historical closure through `cd008aa`; L append blocked on R5-01/R5-04; M fixed them and is the frozen snapshot for 87.0/B). Final release archive is built from this final post-round-6 frozen commit tree with external sidecar; next step new external fresh-context rating. No A/S claim.

## Acceptance

All requirements map to tickets/evidence in `tickets.md` and `verification.md`; checks are rerunnable via `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py`. Parked items are explicit and excluded from verified claims. No fabricated results, no remote push, no Ledgerly edits.

## Historical notes

Round-2/3/4/5 evidence and raw reports remain under `evidence/` and `evidence/rater/`; old K/M archives are historical/superseded only. See `memory-bank/activeContext.md`, `RATING.md`, `RATING-EVIDENCE.md`, and `evidence/kit-fixes-2026-12-23.md` for detail.
