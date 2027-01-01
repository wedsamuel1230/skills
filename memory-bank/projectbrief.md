# Project Brief

## Goal

Ship a portable `skills` repo that lets another AI install the engineering skill set (21 upstream/core skills as of the 2026-12-22 snapshot plus 7 local wed-mode pack skills = 28 total) and run one fixed pipeline: recover -> discover -> define -> plan -> build -> verify -> learn, with wed-mode routing and evidence-gated decisions.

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

- [x] 28 bundled skill folders: 21 upstream/core (16 Matt Pocock + 1 `memory-bank-management` + 4 EasyEDA/PCB) plus 7 local wed-mode pack skills under `packs/wed-mode/`, each with `SKILL.md`, `LICENSE`, `agents/openai.yaml`; current recorded rating **83.0/100 (B)** at AB `ca02cf9209097beda0d08ddb42d4dd7b6764f48a` (details: `RATING.md`, `RATING-EVIDENCE.md`; historical: `docs/rating-history.md`).
- [x] `install.py` targets omp/Claude/Codex/AntiGravity/project/all with `--payload`/`--dest`/`--commands`/`--dry-run`/`--force`/`--home`; first-write guard refuses explicit `--dest`/`--commands`/`--payload` resolving to filesystem roots or both configured and actual OS home directories (`HOME`/`USERPROFILE`/`Path.home`) before writing; legitimate subdirectories under home allowed.
- [x] `verify.py` stdlib sensor; `verify_feature.py` fail-closed gates; `validate_memory_bank.py` no `uv`/network; plans/evidence under `memory-bank/plans/`; `SESSION-INDEX.md` indexes current and archived entries; bank validates.
- [x] Provenance: 17/17 commits/folder trees verified online (16 Matt + private hook via authenticated `gh`); 16/17 upstream-identical bodies; `memory-bank-management` intentional local fork (`evidence/{provenance,hook-upstream-diff}-2026-12-23.md`).
- [x] Evals/evidence pointers: static 99/99, outcome 7/0/0, wed-mode/Jev unit suites pass, regressions 2/2, Jev shadow offline 20 valid (live PENDING, no key); GLM-5.4 real-menu 95/96 trials (one false-positive); `implement-spec` temp-only PASS, not production (44 tests/46-46; 38 files/678,598 B); skill-following #2 caveat ~33 pp (`skill-following-ab-2-2026-12-23.md`); no general/task-outcome lift claim; raw reports/review appends/Ledgerly untouched.
- [ ] Remote CI matrix/push (parked; Wed confirmation), macOS runtime, Codex/AntiGravity runtime, human manual Ledgerly UI/spreadsheet checks (`Manual: not performed`), and new external rating after final commit (approval + pinned model) remain parked/not claimed.

---
*Created: 2026-11-30 | Last Updated: 2027-01-01*
