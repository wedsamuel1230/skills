# Project Brief

## Goal

Ship a portable `skills` repo that lets another AI install the core engineering skill set (17 bundled skills as of the 2026-12-22 upstream snapshot) and run one fixed pipeline: recover -> discover -> define -> plan -> build -> verify -> learn.

## Constraints

- Platform: Windows, macOS and Linux; targets omp, Claude Code, Codex, AntiGravity and project-local agents.
- Markdown docs plus Python >= 3.9 standard library (`install.py`/scripts); `install.sh`/`install.ps1` wrappers.
- No `uv`, network or `/tmp` requirement for local checks; copy-only distribution (no `npx`, no `skills.sh`, no auto-running skill scripts).
- Local-first repo; private remote/push only after Wed's confirmation; no push performed.
- Skill bodies are upstream snapshots pinned in `sources.json`/`sources.lock.json` (snapshot 2026-12-22; release/validation 2026-12-23); local descriptions in `overrides/descriptions.json`; `writing-plans` optional at `optional/writing-plans/`, not bundled or counted.

## Stakeholders

- Wed: owner/operator. Another AI or machine: consumer of the kit.
- Optional context: `systemPatterns.md`, `techContext.md` when changing pipeline/tooling.

## Definition of Done

- [x] 17 bundled skill folders (16 Matt Pocock + 1 `memory-bank-management`) with `SKILL.md`, `LICENSE`, `agents/openai.yaml`.
- [x] `install.py` targets omp/Claude/Codex/AntiGravity/project/all with `--payload`/`--dest`/`--commands`/`--dry-run`/`--force`/`--home`; first-write guard refuses explicit `--dest`/`--commands`/`--payload` resolving to filesystem roots or both configured and actual OS home directories (`HOME`/`USERPROFILE`/`Path.home`) before writing; legitimate subdirectories under home allowed.
- [x] `verify.py` stdlib sensor; `verify_feature.py` fail-closed gates; `validate_memory_bank.py` no `uv`/network.
- [x] `PIPELINE.md`, `RULES.md`, `AGENTS.md`, playbooks cover fast-path recovery (`activeContext.md` + `SESSION-INDEX.md` + latest SESSION entry), playbook-to-todo, fresh-context review, Learn ladder.
- [x] Plans/evidence under `memory-bank/plans/`; `SESSION-INDEX.md` indexes 22 current + 11 archived entries; bank validates.
- [x] Current recorded external fresh-context verdict **83.0/100 (B)** at frozen commit AB `ca02cf9209097beda0d08ddb42d4dd7b6764f48a` (rater-11; raw `evidence/rater/raw-report-2026-12-23-final-verdict-6.md`, 24,419 B sha256 `209049c5...`; prompt/metadata final-verdict-6; criteria W12.5/I14.5/V17.5/S13.5/C7.0/Cont8.5/Docs7.0/Eval2.5; confidence 0.80; no P0). AB is rated tree; historical 87.5/B at Z, 86.0/B at W, prior 88.5/B at T, 87.0/B at R, 85.0/B at P, 87.0/B at M, 85.5/B at K, 88.0/B, 86.5/B, 84.0/B, plain-agent 85/B; next rating after final frozen commit; no Grade A claim.
- [x] Provenance: **17/17 commits/folder trees verified online** (16 Matt + private hook via authenticated `gh`); **16/17 upstream-identical bodies**; `memory-bank-management` intentional local fork (6 shared content diffs, 17 CRLF/LF-only, local preserved `LICENSE`/`agents/openai.yaml`, upstream 4 `.pyc`, both absent `templates.obsidian/`; `body_sha256` local snapshot; `sync-skills.py --check` offline/local-only; Option B in NOTICE/MANIFEST/README); `evidence/{provenance,hook-upstream-diff}-2026-12-23.md`.
- [x] Evals: static 66/66, outcome 7/0/0; raw rerun 203/204; real-menu DeepSeek 32/32 cases/96/96 trials; GLM-5.4 32/32 cases/**95/96 trials**, one false-positive negative, 0 errors; copilot provider-limited 27/32 cases/69/96 trials; 9 manual-only skills excluded; still synthetic menu/single prompt; task A/B 0.0 pp lift.
- [x] Skill-following A/B #1 `evidence/live/skill-following-ab-2026-12-23.md` overall null 0/3 vs 0/3 (0.0 lift; rubric not changed; single model/n=3/structural regex; kit `skill://grilling`, control bundled `skill://grill-me`; no capability claim); follow-up 2 `evidence/live/skill-following-ab-2-2026-12-23.md` primary 0/3 vs 3/3, full 0/3 vs 2/3, **caveat** sensitivity ~+33 pp post-hoc; no general/task-outcome lift claim.
- [x] `implement-spec` temp-clone exercise PASS (`evidence/implement-spec-2026-12-23.md`; **not production** Ledgerly; 44 tests/46-46 contract/`check.py` OK; tracker/PR/code-review skipped); artifacts `evidence/implement-spec/` 38 files/678,598 B incl MANIFEST.
- [x] Archive exact metadata only in external sidecar `D:/Github/skills-2026-12-23.zip.sha256`; current docs generic; old archives historical/superseded.
- [ ] Remote CI matrix/push (parked; Wed confirmation), macOS runtime, Codex/AntiGravity runtime, human manual Ledgerly UI/spreadsheet checks (`Manual: not performed`), and new external rating after final commit (approval + pinned model) remain parked/not claimed; further paid runs require separate approval + pinned model.

---
*Created: 2026-11-30 | Last Updated: 2026-12-23*
