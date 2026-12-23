# Project Brief

## Goal

Ship a portable `skills` repo that lets another AI install the core engineering skill set (17 bundled skills as of the 2026-12-22 upstream snapshot) and run one fixed pipeline: recover -> discover -> define -> plan -> build -> verify -> learn.

## Constraints

- Platform: Windows, macOS and Linux; targets omp, Claude Code, Codex, AntiGravity and project-local agents.
- Languages: Markdown docs plus Python >= 3.9 standard library (`install.py` and scripts); `install.sh` and `install.ps1` are thin wrappers.
- Dependencies: no `uv`, network or `/tmp` requirement for local checks; no runtime service. Distribution is copy-only (no `npx`, no `skills.sh`, no auto-running skill scripts).
- Repo is local first. A private remote needs a second confirmation; no push has been performed.
- Skill bodies are upstream snapshots pinned in `sources.json`/`sources.lock.json` (snapshot date 2026-12-22; release/validation date 2026-12-23). Local frontmatter descriptions live in `overrides/descriptions.json`; do not edit skill bodies in place.
- `writing-plans` is optional at `optional/writing-plans/`, not bundled or counted in the 17.

## Stakeholders

- Wed: owner and operator.
- Another AI or machine: consumer of the kit.

Optional context: `systemPatterns.md` and `techContext.md`. Read them when changing the pipeline or tooling.

## Definition of Done

- [x] 17 bundled skill folders are present, each with `SKILL.md` (16 from `mattpocock/skills` at the pinned SHA + `memory-bank-management` from `wedsamuel1230/hook`); `optional/writing-plans/` is outside the bundle.
- [x] `install.py` works for omp, Claude Code, Codex, AntiGravity, project and all targets, including `--payload`, with `install.sh` and `install.ps1` wrappers and flags `--target`, `--dest`, `--commands`, `--payload`, `--dry-run`, `--force`, `--home`.
- [x] `verify.py` is the single stdlib sensor; `verify_feature.py` fails closed; `validate_memory_bank.py` validates without `uv` or network.
- [x] `PIPELINE.md`, `RULES.md`, slim `AGENTS.md` and both playbooks describe the full flow, including `/setup`, playbook-to-todo, fresh-context review against an exact commit, and the Learn ladder.
- [x] Spec, tickets, plan, principles, risks, verification, discovery, research and TDD card live under `memory-bank/plans/2026-12-22-mega-improvement/` and `memory-bank/plans/2026-12-23-real-project-a-grade/`; historical artifacts remain.
- [x] Memory bank validates and has SESSION entries with `Verified` evidence.
- [x] `RATING.md` carries the current independent external fresh-context verdict **87.0/100 (B)** at frozen snapshot M `45fe1bc51ee4d6998d0243859bbc9c95a97c89a8`; historical external 85.5/100 (B) at K `ecff964`, 88.0/100 (B) at `eb5e88c`, 86.5/100 (B) at `4253dd7`, 84.0/100 (B) at `f95dfe4`, historical plain-agent 85/100 (B) at `25a8f632ac3a956fc700ca063d3651b5c371be40`, earlier ratings, and the evidence pack.
- [x] Provenance: full SHAs in `sources.json`, tree/body hashes in `sources.lock.json`, description overrides applied by sync, per-skill `LICENSE` files, `agents/openai.yaml` for all 17, reviewed sync PR workflow.
- [x] Evals cover all 17 skills with positive, near-miss negative and Cantonese/mixed train/held-out cases; `--static` and `--outcome` run locally; bounded original 68-case synthetic-menu run 204/204 and official raw-answer-backed rerun 203/204 preserved historical; authoritative real-menu run 8 model-invocable skills, 32/32 cases ≥0.5, 96/96 trials, 36 manual-only cases skipped for 9 `disable-model-invocation: true` command-driven skills (`evals/results-live-2026-12-23-realmodel.md`, evidence/live real-menu files).
- [x] Mechanisms shipped: `RULES.md`, `GLOSSARY.md`, ADRs 0004-0008, `templates/verify-app.md` + `scripts/new_verification_skill.py`, Learn ladder and prune/staleness rules.
- [x] Docs, `MANIFEST.md`, `NOTICE.md`, `HANDOVER.md`, payload README and the explainer page aligned to snapshot date 2026-12-22 / release validation 2026-12-23, 17 skills, current rating 87.0/B at M, and historical ratings.
- [x] Historical fresh plain-agent rating after the 2026-12-22 mega-improvement recorded: **85/100 (B)** in `memory-bank/plans/2026-12-22-mega-improvement/rating-2026-12-22.md`; superseded by external verdicts **87.0/100 (B)** at M `45fe1bc`, 85.5/B at K `ecff964`, 88.0/B at `eb5e88c`, 86.5/B at `4253dd7`, 84.0/B at `f95dfe4`.
- [x] Release zips historical: `D:/Github/skills-2026-12-22.zip` integrity evidence; M archive `ee79d925...` 3,343,790 bytes / 475 entries / 19 `SKILL.md` verified for M and historical/superseded; final release archive is built from this final post-round-6 frozen commit tree with external sidecar `D:/Github/skills-2026-12-23.zip.sha256`.
- [x] Task-level outcome A/B on Ledgerly copies recorded: 12 runs (2 tasks × 2 arms × 3 trials), 6/6 vs 6/6, **0.0 pp lift** ceiling, no skill reads in kit runs; hidden test code and raw per-run outputs preserved under `evidence/live/artifacts/` (194 files, `MANIFEST.md` sha256, secret scan clean; limits recorded).
- [ ] Live Codex/AntiGravity runtime checks (parked, owner Wed; live runtime unverified).
- [x] Round-2/4/5/6 evidence recorded: real GNU Bash 3.2.57 Linux proof, harness-level `skill://grilling` session (362/370 listing-section `- ` bullets excluding 3 preamble bullets; total 365/373; 286/294 parsed `<skills>`), Docker Linux proof, second-model subset 18/24 correct/2 parsed wrong/4 unparseable/one 0/2, kit polish, real-menu eval, F-07/F-08 wording, current 87.0/B rating at M.
- [ ] Remote CI matrix run and private remote/push only after Wed's confirmation (parked; not performed).
- [ ] New external fresh-context rating of this final post-round-6 frozen tree + archive/sidecar (next step; no Grade A claim).

---
## Lessons Learned
<!-- Append lessons here with format: [P0][LESSON] Description -->

---
*Created: 2026-11-30 | Last Updated: 2026-12-23*
