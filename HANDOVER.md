# Start here: AI agent skills handover

Upstream snapshot **2026-12-22**; release/validation **2026-12-23**; wed-mode pack added **2027-01-01**. A working example of an AI-agent setup: 28 portable skills (21 core + 7 wed-mode pack), a seven-stage pipeline, a cross-session memory bank and an evidence-gated decision layer. Adapt it; do not memorise it.

## 1. Read these first

1. `README.md`; `RULES.md`.
2. `memory-bank/activeContext.md`; `memory-bank/SESSION-INDEX.md`; latest `SESSION.md` entry only unless older detail is needed.
3. `PIPELINE.md`; `single-session.md`/`multi-session.md`; `AGENTS.md`/`MANIFEST.md`/`GLOSSARY.md`.
4. `RATING.md`/`RATING-EVIDENCE.md` (current verdict/evidence).

Read one skill only when its stage is active. Do not read all 28 at once. Light bootstrap reads only the wed-mode index + L1/L2/L3 on session start and after compaction.

## 2. Install for your agent

Python >= 3.9 is the only prerequisite. Installation is copy-only; it never runs `npx`, `skills.sh` or skill scripts.

```bash
./install.sh --target omp|claude|codex|antigravity|project|all
./install.sh --target omp --payload /path/to/repo
```

Windows: `.\install.ps1 --target omp` (see `README.md` fallbacks). Every target gets twelve commands; OMP, Claude Code, opencode, AntiGravity use `/pipeline`; Codex uses `$pipeline` or `/skills`. `--target project` writes `$PWD/.agents` (`--dest PATH` elsewhere); `--target all` includes `project`; `--payload PATH` installs the 28 bundled skills and 12 commands (recorded eval result documents stay in the kit repo), plus pack metadata under `packs/wed-mode/`, then run `/setup` and `setup-wed-skills` there. **Guard:** explicit `--dest`, `--commands` or `--payload` paths resolving to filesystem roots or both configured and actual OS home directories (`HOME`, `USERPROFILE`, `Path.home`) are refused before writing; legitimate subdirectories under home are allowed. An explicit `--home` resolving to a filesystem root is also refused. Normal subdirectories and home targets are unchanged.

## 3. Learning path

Run one small feature through all seven stages; do not skip a gate: `/recover` (memory-bank-management) -> `/discover` (grilling/research/domain-modeling) -> `/define` -> `/plan` -> `/build` -> `/verify` -> `/learn`; `/pipeline` routes to the earliest unfinished stage, `/setup` configures tracker/labels/domain docs. Use `single-session.md` or `multi-session.md`; `optional/writing-plans/` is not bundled or installed.

## 4. First exercise

Pick a small repo/feature; run `/setup`, `/discover` (one decision frontier; spec with three acceptance rows), `/plan` (tickets with blocking edges), `/build` (one ticket with TDD; run narrow tests), `/verify` (no done row without command output), `/learn` (one lesson; pass `python scripts/verify_feature.py <feature>`).

## 5. Check the kit

```bash
python scripts/verify.py
python scripts/verify.py --check docs   # installer|verification|ci|supply-chain|bundle|context|mechanisms|docs|closure|real-project
python scripts/verify_feature.py 2026-12-23-real-project-a-grade
python scripts/validate_memory_bank.py
python scripts/eval_skills.py --static
python scripts/eval_skills.py --outcome
```

On Windows use the same `python` commands; `./scripts/verify.sh` and `./scripts/verify-feature.sh` remain compatibility wrappers. The verifier uses only the Python standard library (no `uv`/network). Counts come from command output / latest `SESSION` `Verified` entry; see `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/docs-trim-2026-12-23.md`.

The opt-in `--live` paid runner requires a pinned model. Recorded 2026-12-23: synthetic 68×3 204/204 historical; raw rerun 203/204 trials; real-menu DeepSeek 32/32 cases/96/96 trials; GLM-5.4 32/32 cases/95/96 trials, one false-positive negative, 0 errors; copilot provider-limited 27/32 cases/69/96 trials; task A/B 12 runs 0.0 pp lift. Further paid runs need separate approval + pinned model.

## 6. How updates work

`sources.json` pins every skill to repo/path/commit SHA; `sources.lock.json` records tree/body hashes. `scripts/sync-skills.py` is symlink-safe, applies `overrides/descriptions.json` deterministically and supports `--check`. The 16 Matt bodies remain upstream verbatim; only declared frontmatter descriptions differ. The weekly `sync-skills` workflow opens a reviewed pull request and never pushes directly to `main`.

```bash
python scripts/sync-skills.py --check
python scripts/sync-skills.py --dry-run
python scripts/verify.py --check supply-chain
```

**Upstream divergence (`memory-bank-management`):** its body references `uv run scripts/...` and a missing `templates.obsidian/`; it is an intentional local fork (6 shared content diffs, 17 CRLF/LF-only; local `LICENSE`/`agents/openai.yaml`; upstream 4 `.pyc`; `body_sha256` local snapshot). The kit never auto-runs skill scripts; its own scripts are stdlib-only with no `uv` requirement. Review skill scripts before use; see `NOTICE.md` and `evidence/hook-upstream-diff-2026-12-23.md`.

## 7. Rules that keep the setup honest

- Read `RULES.md`; skills are snapshots (local descriptions via `overrides/descriptions.json`; hook local fork is documented Option B). One repo has one `memory-bank/`; plans/evidence live under `memory-bank/plans/<date>-<feature>/`.
- Every stage writes an artifact; every gate has a command; no done claim without output. Keep skills short; copy-only distribution (no `npx`, `skills.sh` or auto-running skill scripts).

## 8. Current state (2026-12-23)

- **Current recorded rating:** **83.0/100 (B)** at AB `ca02cf9209097beda0d08ddb42d4dd7b6764f48a` (rater-11, 2026-12-23; raw report `evidence/rater/raw-report-2026-12-23-final-verdict-6.md`, 24,419 B sha256 `209049c5...`; prompt/metadata `final-verdict-6`; no P0; no Grade A claim). Criteria, gaps, historical ratings and full evidence: `RATING.md`, `RATING-EVIDENCE.md`, `docs/rating-history.md`, `docs/evidence-history.md`; next external rating follows the final frozen commit.
- **Provenance:** 17/17 commits/folder trees verified online; 16/17 upstream-identical bodies; `memory-bank-management` intentional local fork (`body_sha256` local snapshot; `sync-skills.py --check` offline/local-only); `evidence/{provenance,hook-upstream-diff}-2026-12-23.md`.
- **Evidence pointers (no rating change):** GLM-5.4 real-menu 32/32 cases/95/96 trials, one false-positive (`evals/results-live-2026-12-23-realmodel-glm-5.4.md`); `implement-spec` temp-only PASS, not production (44 tests/46-46 contract, `check.py` OK; 38 files/678,598 B under `evidence/implement-spec/`); skill-following #1 `evidence/live/skill-following-ab-2026-12-23.md` null 0/3 vs 0/3, #2 `evidence/live/skill-following-ab-2-2026-12-23.md` primary 0/3 vs 3/3 with **caveat** ~33 pp; Ledgerly/trim `evidence/e2e/ledgerly-summary.md`, `evidence/docs-trim-2026-12-23.md`; archive metadata only in external sidecar `D:/Github/skills-2026-12-23.zip.sha256`.

Parked — not claimed as done:
- Remote CI matrix and any remote push — parked; requires Wed's confirmation.
- macOS runtime — parked (real GNU Bash 3.2.57 and Docker Linux proofs recorded).
- Codex/AntiGravity runtime — parked.
- Human manual Ledgerly UI visual/mobile and spreadsheet-open checks — parked (`Manual: not performed`).
- Further paid evaluations and a new external fresh-context rating — require separate approval and a pinned model.

## 9. Where to go next

- Ratings/evidence: `RATING.md`, `RATING-EVIDENCE.md`, `docs/rating-history.md`, `docs/evidence-history.md`; `docs/adr/` 0001–0008; `evals/` cases/results; `memory-bank/plans/*/research/`.
- Then change one thing. Run `python scripts/verify.py`. Keep what survives.
