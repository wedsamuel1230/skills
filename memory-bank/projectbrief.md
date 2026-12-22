# Project Brief

## Goal

Ship a portable `skills` repo that lets another AI install the core engineering skill set (17 bundled skills as of 2026-12-22) and run one fixed pipeline: recover -> discover -> define -> plan -> build -> verify -> learn.

## Constraints

- Platform: Windows, macOS and Linux; targets omp, Claude Code, Codex, AntiGravity and project-local agents.
- Languages: Markdown docs plus Python >= 3.9 standard library (`install.py` and scripts); `install.sh` and `install.ps1` are thin wrappers.
- Dependencies: no `uv`, network or `/tmp` requirement for local checks; no runtime service. Distribution is copy-only (no `npx`, no `skills.sh`, no auto-running skill scripts).
- Repo is local first. A private remote needs a second confirmation; no push has been performed.
- Skill bodies are upstream snapshots pinned in `sources.json`/`sources.lock.json`. Local frontmatter descriptions live in `overrides/descriptions.json`; do not edit skill bodies in place.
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
- [x] Spec, tickets, plan, principles, risks, verification, discovery, research and TDD card live under `memory-bank/plans/2026-12-22-mega-improvement/`; older plan artifacts remain untouched.
- [x] Memory bank validates and has a SESSION entry with `Verified` evidence.
- [x] `RATING.md` carries the current external fresh-context re-rating **86.5/100 (B)** at `4253dd70d087441b4318253f845d10e26ec9e3c2`; historical 84.0/100 (B) at `f95dfe4`, historical plain-agent 85/100 (B) at `25a8f632ac3a956fc700ca063d3651b5c371be40`, earlier ratings, and the structured pass as an appendix, plus the evidence pack.
- [x] Provenance: full SHAs in `sources.json`, tree/body hashes in `sources.lock.json`, description overrides applied by sync, per-skill `LICENSE` files, `agents/openai.yaml` for all 17, reviewed sync PR workflow.
- [x] Evals cover all 17 skills with positive, near-miss negative and Cantonese/mixed train/held-out cases; `--static` and `--outcome` run locally; the bounded `--live` trigger eval was recorded on 2026-12-23 on one pinned model (`evals/results-live-2026-12-23.md`; 68/68 cases, 204/204 trials, 17 skills avg 1.00; no task-level A/B lift claim).
- [x] Mechanisms shipped: `RULES.md`, `GLOSSARY.md`, ADRs 0004-0008, `templates/verify-app.md` + `scripts/new_verification_skill.py`, Learn ladder and prune/staleness rules.
- [x] Docs, `MANIFEST.md`, `NOTICE.md`, `HANDOVER.md`, payload README and the explainer page aligned to 2026-12-22 / 17 skills.
- [x] Historical fresh plain-agent rating after the 2026-12-22 mega-improvement recorded: **85/100 (B)** in `memory-bank/plans/2026-12-22-mega-improvement/rating-2026-12-22.md`; superseded by the external fresh-context re-rating **86.5/100 (B)** at `4253dd7` (84.0/100 B at `f95dfe4` historical).
- [x] Rebuilt release zip `D:/Github/skills-2026-12-22.zip` with `unzip -t` and Python `zipfile.testzip` integrity evidence (recorded in `memory-bank/SESSION.md`, `memory-bank/plans/2026-12-22-mega-improvement/verification.md`; sha256 in SESSION/verification).
- [x] Task-level outcome A/B on Ledgerly copies recorded: 12 runs (2 tasks × 2 arms × 3 trials), 6/6 vs 6/6, **0.0 pp lift** ceiling, no skill reads in kit runs; hidden test code and raw per-run outputs are preserved under `evidence/live/artifacts/` (194 files, `MANIFEST.md` with sha256, secret scan clean; limits recorded) (`evidence/live/ab-2026-12-23.md`).
- [ ] Live Codex/AntiGravity runtime checks (parked, owner Wed; Codex/AntiGravity live runtime unverified).
- [x] Round-2 evidence recorded: real GNU Bash 3.2.57 Linux proof, harness-level `skill://grilling` session, second-model subset, kit polish.
- [x] Final review append is committed in this frozen tree; the final release archive `D:/Github/skills-2026-12-23.zip` is built from this frozen commit tree with external sidecar `D:/Github/skills-2026-12-23.zip.sha256` (outside archive; SHA-256/size/entries/integrity/parity); no old archive hash/size claimed current. Next step is a new external fresh-context rating.
- [ ] Remote CI matrix run and private remote/push only after Wed's confirmation (parked; not performed).

---
## Lessons Learned
<!-- Append lessons here with format: [P0][LESSON] Description -->

---
*Created: 2026-11-30 | Last Updated: 2026-12-23*
