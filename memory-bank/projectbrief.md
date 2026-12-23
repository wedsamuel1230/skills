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

- [x] 17 bundled skill folders are present, each with `SKILL.md` (16 from `mattpocock/skills` at the pinned SHA + 1 `memory-bank-management` from `wedsamuel1230/hook`); `optional/writing-plans/` is outside the bundle.
- [x] `install.py` works for omp, Claude Code, Codex, AntiGravity, project and all targets, including `--payload`, with `install.sh` and `install.ps1` wrappers and flags `--target`, `--dest`, `--commands`, `--payload`, `--dry-run`, `--force`, `--home`. Standalone `--target project` writes 17 skills + 10 command-skill wrappers under `.agents/skills/` and 10 raw commands under `.agents/commands/` (no `.opencode/commands/`); `--target project --payload` writes 17 bundled skills, 10 commands in `.opencode/commands/` and 10 in `.agents/commands/`.
- [x] `verify.py` is the single stdlib sensor; `verify_feature.py` fails closed; `validate_memory_bank.py` validates without `uv` or network.
- [x] `PIPELINE.md`, `RULES.md`, slim `AGENTS.md` and both playbooks describe the full flow, including `/setup`, playbook-to-todo, fresh-context review against an exact commit, and the Learn ladder; fast-path recovery reads `activeContext.md` + `SESSION-INDEX.md` + latest `SESSION.md` entry.
- [x] Spec, tickets, plan, principles, risks, verification, discovery, research and TDD card live under `memory-bank/plans/2026-12-22-mega-improvement/` and `memory-bank/plans/2026-12-23-real-project-a-grade/`; historical artifacts remain.
- [x] Memory bank validates and has SESSION entries with `Verified` evidence; `SESSION-INDEX.md` indexes 17 current + 11 archived entries.
- [x] `RATING.md` carries the current independent external fresh-context verdict **88.5/100 (B)** at frozen commit T `00655c01ae657267f1864c98f11d1e4e5fcc29c0` (rater-8; raw report `evidence/rater/raw-report-2026-12-23-final-verdict-3.md`, 20,059 B sha256 `5ec4d6aa...`); historical external 87.0/B at R `cd6f05b`, 85.0/B at P `aa19cf3`, 87.0/B at M `45fe1bc`, 85.5/B at K `ecff964`, 88.0/B at `eb5e88c`, 86.5/B at `4253dd7`, 84.0/B at `f95dfe4`, plain-agent 85/B at `25a8f63`, earlier ratings and evidence pack are historical (`docs/rating-history.md`).
- [x] Provenance: full SHAs in `sources.json`, tree/body hashes in `sources.lock.json`, description overrides applied by sync, per-skill `LICENSE` files, `agents/openai.yaml` for all 17, reviewed sync PR workflow; **17/17 commits/folder trees verified online** (16 `mattpocock/skills` + private `wedsamuel1230/hook` via authenticated `gh`, no credentials recorded), **16/17 upstream-identical bodies**; hook `memory-bank-management` intentional local fork (Option B) documented in NOTICE/MANIFEST/README + `evidence/{provenance,hook-upstream-diff}-2026-12-23.md` (`body_sha256` local snapshot; `sync --check` offline/local-only); `uv`/missing `templates.obsidian/` divergence documented.
- [x] Evals cover all 17 skills with positive, near-miss negative and Cantonese/mixed train/held-out cases; `--static` and `--outcome` run locally; original 68-case synthetic-menu 204/204 and official raw-answer-backed rerun 203/204 preserved historical; authoritative real-menu run 8 model-invocable skills, 32/32 cases ≥0.5, 96/96 trials, 36 manual-only cases skipped for 9 `disable-model-invocation: true` skills; second strong model GLM-5.4 full real-menu 32/32 cases, **95/96 trials**, 0 errors, one false-positive negative; copilot provider-limited (27/32 cases, 69/96 trials, 27 HTTP-400 token-limit failures); A/B 12 runs 0.0 pp lift.
- [x] Mechanisms shipped: `RULES.md`, `GLOSSARY.md`, ADRs 0004-0008, `templates/verify-app.md` + `scripts/new_verification_skill.py`, Learn ladder and prune/staleness rules.
- [x] Docs, `MANIFEST.md`, `NOTICE.md`, `HANDOVER.md`, payload README and the explainer page aligned to snapshot date 2026-12-22 / release validation 2026-12-23, 17 skills, current 88.5/B at T, and historical ratings; project-target table distinguishes standalone from `--payload`.
- [x] Historical fresh plain-agent rating after the 2026-12-22 mega-improvement recorded: **85/100 (B)** in `memory-bank/plans/2026-12-22-mega-improvement/rating-2026-12-22.md`; superseded by external verdicts (85.0/B at P, 87.0/B at M and R, 85.5/B at K, 88.0/B, 86.5/B, 84.0/B).
- [x] Release archive architecture: final release archive built from this final frozen commit tree with external sidecar `D:/Github/skills-2026-12-23.zip.sha256` (outside the archive); exact SHA-256, size, entries/files, integrity and parity live only in the sidecar, not in current docs. Earlier archives/ratings are historical/superseded in `docs/rating-history.md`; no old hash/size/entry count is claimed current.
- [x] Task-level outcome A/B on Ledgerly copies recorded: 12 runs (2 tasks × 2 arms × 3 trials), 6/6 vs 6/6, **0.0 pp lift** ceiling, no skill reads in kit runs; hidden test code and raw per-run outputs preserved under `evidence/live/artifacts/` (194 files, `MANIFEST.md` sha256, secret scan clean; limits recorded).
- [ ] Live Codex/AntiGravity runtime checks (parked, owner Wed; live runtime unverified).
- [x] Round-2/4/5/6/7 evidence recorded: real GNU Bash 3.2.57 Linux proof, harness-level `skill://grilling` session (362/370 total rendered `- ` bullet lines in the full render minus 3 preamble rule bullets, not restricted to `<skills>`; total 365/373; 286/294 parsed `<skills>`), Docker Linux proof, second-model runs, kit polish, F-07/F-08 wording, rater-7 prompt/metadata/raw report for R 87.0/B.
- [x] Round-7 `implement-spec` exercise PASS on a temp Ledgerly clone (T1→T2 fresh sessions, 39→41→44 tests, 15-15→46-46 contract, `check.py` OK); temp only, not production Ledgerly; tracker/PR/code-review-agent skipped; no overclaim.
- [x] Round-8 post-R fixes in this tree: generic archive wording + stale-archive check, README project-target correction, docs-trim metrics updated; `evidence/kit-fixes-2026-12-23.md` records red/green.
- [x] Round-9 post-T fixes in this tree: rater-8 prompt/metadata/raw report recorded; R8-02 generic gate pointer (no stale current-gate claim), R8-03 precise harness bullet wording, current rating 88.5/B at T, docs-trim metrics refreshed; red/green in `evidence/kit-fixes-2026-12-23.md`.
- [x] Round-10 post-T artifact integration in this tree (no rating change; current 88.5/B at T): provenance/hook diff (17/17 trees verified; 16/17 upstream-identical bodies; local fork Option B documented); implement-spec artifacts preserved (`evidence/implement-spec/` 38 files/678,598 B incl 37 artifacts + MANIFEST); skill-following follow-up 2 report/artifacts (`evidence/live/skill-following-ab-2-2026-12-23.md`, 89 files/1,122,448 B; pre-reg primary 0/3 vs 3/3 +100 pp, full 0/3 vs 2/3 +66.7 pp; caveat/sensitivity ~+33 pp recorded); docs/checks updated.
- [ ] Remote CI matrix run and private remote/push only after Wed's confirmation (parked; not performed).
- [ ] New external fresh-context rating after this final frozen tree + archive/sidecar (next step; no Grade A claim).

---
## Lessons Learned
<!-- Append lessons here with format: [P0][LESSON] Description -->

---
*Created: 2026-11-30 | Last Updated: 2026-12-23*
