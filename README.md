# skills

Portable engineering skill set and operating pipeline. The repo bundles **17 skills**. Upstream skill snapshot date: **2026-12-22**; release/validation date: **2026-12-23**. Owner: Wed (substitute your own name when you adopt the kit).

```text
recover -> discover -> define -> plan -> build -> verify -> learn
```

## Read first (fast path)

Read [RULES.md](RULES.md), [memory-bank/activeContext.md](memory-bank/activeContext.md) and [memory-bank/SESSION-INDEX.md](memory-bank/SESSION-INDEX.md), then only the latest `SESSION.md` entry. Full Recover order is in [PIPELINE.md](PIPELINE.md) (`projectbrief.md` -> `activeContext.md` -> `SESSION-INDEX.md` -> latest `SESSION.md` entry -> `master-plan.md`). Read plan artifacts only for the active feature.

- [HANDOVER.md](HANDOVER.md) — human/agent guide; [AGENTS.md](AGENTS.md) — slim bootstrap; [GLOSSARY.md](GLOSSARY.md) — terms.
- [MANIFEST.md](MANIFEST.md) — 17-skill inventory; [NOTICE.md](NOTICE.md) — upstream notices, adaptation, licensing; [RATING.md](RATING.md) / [RATING-EVIDENCE.md](RATING-EVIDENCE.md) — current verdict/evidence.
- [single-session.md](single-session.md) for a one-context change closing today; [multi-session.md](multi-session.md) for sessions/tickets/parallel work.
- [memory-bank/SESSION.md](memory-bank/SESSION.md) is append-only full history; [memory-bank/archive/sessions-2026.md](memory-bank/archive/sessions-2026.md) holds older entries.

The pipeline maps stages to `grilling`, `grill-with-docs`, `domain-modeling`, `research`, `to-spec`, `to-tickets`, `implement`, `implement-spec`, `tdd`, `code-review`, `retro`, `handoff`, `setup-mattpocock-skills`, `triage`, `codebase-design`, `writing-for-agents` and `memory-bank-management`; new `verify-<app>` skills are generated locally and excluded from the 17-skill count.

## Install

Python >= 3.9 is the only prerequisite. Installation is copy-only; it never runs `npx`, `skills.sh` or skill-provided scripts.

| Target | Flag | Skill location | Commands |
|---|---|---|---|
| omp | `--target omp` | `~/.omp/agent/skills` | `~/.omp/agent/commands/`; `/pipeline` |
| Claude Code | `--target claude` | `~/.claude/skills` | `~/.claude/commands/`; `/pipeline` |
| Codex | `--target codex` | `~/.agents/skills` | `$pipeline` or `/skills` (legacy `~/.codex/skills` deprecated) |
| AntiGravity | `--target antigravity` | `~/.gemini/config/skills` | `/pipeline` (legacy `~/.gemini/antigravity/skills` IDE-only) |
| project | `--target project` | `$PWD/.agents/skills` (17 skills + 10 wrappers) | `.agents/commands/` (standalone; no `.opencode/commands/`); `--payload` writes `.opencode/commands/` + `.agents/commands/` for the 17 bundled skills |
| all | `--target all` | all five targets | per agent; includes project in `$PWD/.agents` |

```bash
./install.sh --target omp                  # ~/.omp/agent/skills + commands
./install.sh --target all                  # all five targets
./install.sh --target omp --dry-run        # preview
python install.py --target omp             # direct
./install.sh --target omp --payload /path/to/repo   # pipeline payload into a project
```

Windows PowerShell: `.\install.ps1 --target omp` (or `python install.py --target omp`); a browser-downloaded ZIP may need `Unblock-File` or `powershell -ExecutionPolicy Bypass -File .\install.ps1`; never change the global policy.

Flags: `--target`, `--dest`, `--commands`, `--payload`, `--dry-run`, `--force`, `--home`. `--target project` writes under `$PWD/.agents` unless `--dest` is given; `--target all` includes `project` in `$PWD/.agents` (run from the intended repo). `--payload` keeps `.agents/skills/` to 17 bundled skills (10 raw commands in `.opencode/commands/` and `.agents/commands/`); standalone installs add 10 wrappers.

Quick start: `./install.sh --target omp --payload /path/to/repo`, then run `/setup` once there. Or copy a blank feature: `mkdir -p memory-bank/plans/<feature> && cp -R templates/. memory-bank/plans/<feature>/`.

Runtime proofs: Bash 3.2.57/Docker Linux and PowerShell/pwsh/Git Bash/WSL recorded in `evidence/{runtime,bash32,docker}-2026-12-23.md`; macOS/remote CI parked; no push.

## Commands and layout

Commands in `.opencode/commands/` (also copied to `.claude/commands/`, `~/.omp/agent/commands/`): `/pipeline`, `/setup`, `/recover`, `/discover`, `/define`, `/plan`, `/build`, `/verify`, `/converge`, `/learn`. `/pipeline` routes to the earliest unfinished stage.

| Path | What it is |
|---|---|
| `install.py`, `install.sh`, `install.ps1` | Cross-platform copy-only installer and thin wrappers |
| `scripts/` | `verify.py` (single stdlib sensor; categories installer, verification, ci, supply-chain, bundle, context, mechanisms, docs, closure), `verify_feature.py`, `validate_memory_bank.py`, `eval_skills.py`, `new_verification_skill.py`, `render-command-skill.py`, `sync-skills.py` |
| `templates/` | Blank discovery, spec, tickets, plan, principles, risks, verification, convergence, features, TDD, AGENTS and `verify-app.md` files |
| `evals/` | 17-skill trigger cases, outcome cases and recorded results |
| `docs/adr/` | Durable decisions (ADRs 0001–0008) |
| `memory-bank/` | Live bank: state, index, plans, logs, archive |
| `pages/skills-pipeline.html` | Rendered pipeline explainer |
| 17 skill folders | Upstream snapshots; list in [MANIFEST.md](MANIFEST.md) |
| [optional/writing-plans/](optional/writing-plans/) | Optional upstream skill; not bundled, installed or counted |

## Verification and evals

```bash
python scripts/verify.py
python scripts/verify.py --check docs   # one category
python scripts/verify_feature.py 2026-12-22-mega-improvement
python scripts/validate_memory_bank.py
python scripts/eval_skills.py --static
python scripts/eval_skills.py --outcome
bash scripts/verify.sh                 # compatibility wrapper where Bash exists
```

On Windows run the same `python` commands. The default run covers all categories plus static/outcome evals and feature gates; counts come from command output/`evidence/docs-trim-2026-12-23.md` and the latest `SESSION` `Verified` entry. `verify_feature.py` fails closed on pending/missing/blank gates.

The opt-in `--live` runner is paid and requires a pinned model. Recorded 2026-12-23 runs: synthetic 68×3 204/204 historical; raw rerun 68/68 cases/203/204 trials; real-menu DeepSeek 32/32 cases/96/96 trials (`evals/results-live-2026-12-23-realmodel.md`); GLM-5.4 32/32 cases/95/96 trials, one false-positive negative, 0 errors (`evals/results-live-2026-12-23-realmodel-glm-5.4.md`); copilot 27/32 cases/69/96 trials (provider-limited, 27 token-limit failures). A 12-run task A/B showed 0.0 pp lift, 0 skill reads in kit runs; no clean capability claim. Further paid runs need separate approval + pinned model.

## Current rating and evidence

Current recorded rating: independent external fresh-context **88.5/100 (B)** at frozen commit T `00655c01ae657267f1864c98f11d1e4e5fcc29c0` (rater-8, 2026-12-23; raw report `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/raw-report-2026-12-23-final-verdict-3.md`, 20,059 B sha256 `5ec4d6aa...`; prompt/metadata `prompt-2026-12-23-final-verdict-3.md`/`metadata-2026-12-23-final-verdict-3.md`; criteria W14.0/I14.0/V17.5/S13.5/C8.5/Cont9.0/Docs8.5/Eval3.5; high confidence ~0.85; no P0; no Grade A claim). T is the rated tree; final release archive is built from this final frozen commit tree with external sidecar `D:/Github/skills-2026-12-23.zip.sha256`; next external fresh-context rating follows this final frozen tree.

- Current breakdown, gaps and next actions: [RATING.md](RATING.md); evidence pack: [RATING-EVIDENCE.md](RATING-EVIDENCE.md).
- Historical ratings (87.0/B at R, 85.0/B at P, 87.0/B at M, 85.5/B at K, 88.0/B, 86.5/B, 84.0/B, plain-agent 85/B, 2026-11-30 baseline): [docs/rating-history.md](docs/rating-history.md); historical evidence/review chain: [docs/evidence-history.md](docs/evidence-history.md).
- Latest docs/context trim and round-9 metrics: `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/docs-trim-2026-12-23.md`; rater-7 F-01/F-02 and rater-8 R8-02/R8-03 fixes (generic gate pointer, precise harness bullet wording): `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/kit-fixes-2026-12-23.md`.
- **Round-7 post-rating evidence (post-P, in this tree; not in P):** GLM-5.4 full real-menu 32/32 cases, **95/96 trials**, 0 errors, one false-positive negative (`memory-bank-management-neg-en-train` trial 3; skill 0.92, other 7 1.00; `evals/results-live-2026-12-23-realmodel-glm-5.4.md` sha256 `13d6405a...`, raw gzip `9ec91342...`, report `evidence/live/real-menu-glm-5.4-2026-12-23.md`). `implement-spec` exercise PASS on temp Ledgerly clone (`evidence/implement-spec-2026-12-23.md`: T1→T2 fresh `omp` sessions, 39→41→44 tests, 15-15→46-46 contract, `check.py` OK; temp clone only, not production Ledgerly; tracker/PR/code-review skipped). Still synthetic 8-skill menu/single prompt; no fresh rating/A claim.
- Ledgerly validation (`D:/Github/skills-e2e-project-2026-12-23`, `49c3cc0`: 60 tests, 10/10 gates, 48/48, 7/0/0, bank 31/0, pack 28/28 normalized-content parity (0 content diffs); 24/28 raw-byte parity; 4 files differ only LF vs CRLF): `evidence/e2e/ledgerly-summary.md`.
- **Provenance verified (2026-12-23; local fork documented):** **17/17 commits/folder trees verified online** (16 `mattpocock/skills` + `wedsamuel1230/hook` private commit/root tree/folder tree via existing authenticated `gh`, no credentials recorded); **16/17 upstream-identical bodies**, with `memory-bank-management` an intentional local fork: 6 shared files differ in content (`SKILL.md`, `references/file-formats.md`, `references/lifecycle-hooks.md`, `scripts/archive_sessions.py`, `scripts/distill_lessons.py`, `templates/SESSION.md`), 17 differ only CRLF/LF, local adds preserved `LICENSE` + `agents/openai.yaml`, upstream has 4 committed `.pyc`, both reference absent `templates.obsidian/`; `body_sha256` is the local snapshot, `sync-skills.py --check` is offline/local-consistency only; Option B documented in `NOTICE.md`/`MANIFEST.md`; evidence `evidence/{provenance,hook-upstream-diff}-2026-12-23.md`.

- **Round-8 skill-following A/B (post-R evidence; not in R; no rating change):** `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/live/skill-following-ab-2026-12-23.md` (sha256 `962bc29c...`; 89 files/1.4 MB under `evidence/live/skill-following/`) — 2 arms×3 trials on Ledgerly `4174309` (`omp/19.8.9`, DeepSeek), control 0-skill home vs kit payload/17 skills; all 6 exit 0 and no edits. Pre-registered rubric (not changed): overall all-5-checks **control 0/3 vs kit 0/3 (null, 0.0 lift)** because neither arm emitted literal `Round 1`; subchecks: ≥4 numbered questions/recommendation blocks kit 3/3 vs control 0/3, waits/no Round2 0/3 both, no edits 3/3 both; kit read `skill://grilling` 3/3, control read omp-bundled `skill://grill-me` 3/3 (control not skill-free). Limits: single model, one task, n=3, structural regex rubric, control has adjacent bundled skill; no general/capability lift claim.
- **Implement-spec artifacts preserved (2026-12-23):** `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/implement-spec/` — 38 files/678,598 B total (37 preserved artifacts + `MANIFEST.md` sha256 `9c2bee77...`): prereg/briefs, contract test, prompts, raw fresh-session JSONLs/change logs, patches, git logs, gate outputs. Temp-clone Ledgerly exercise: T1→T2 fresh `omp` sessions, baseline 39 → 41 → 44 tests, independent contract 46/46, `check.py` OK; temp clone only, **not production Ledgerly**; report `implement-spec-2026-12-23.md` (sha256 `cc3e790d...`); tracker/PR/code-review-agent skipped as recorded.
- **Skill-following follow-up 2 (2026-12-23; corrected pre-registered rubric; no rating change):** `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/live/skill-following-ab-2-2026-12-23.md` (sha256 `91bc0fc0...`; 89 files/1,122,448 B under `evidence/live/skill-following-2/`). Pre-registered primary pass (a+b+c+d): **control 0/3 vs kit 3/3 (+100 pp)**; full pass (a–e): **control 0/3 vs kit 2/3 (+66.7 pp)**; all 6 exit 0, no edits, one round; kit read `skill://grilling` 3/3, control read bundled `skill://grill-me` 3/3 (control not skill-free). **Caveat:** control-t1/t3 wrote 10/9 questions with bold numbered headings not matched by the pre-registered marker regex; a post-hoc descriptive sensitivity recognizing bold-numbered markers puts control at ~2/3 primary (**~+33 pp**), not a change to the primary grade. Limits: single model/task, n=3, structural regex rubric, adjacent control skill; no general or task-outcome lift claim. First A/B remains historical/null under its own old rubric.

## Upstream sync, provenance and supply chain

`sources.json` pins each bundled skill to its repo, path and full commit SHA; `sources.lock.json` records tree/body hashes. The 16 Matt Pocock skills are pinned to `mattpocock/skills` commit `6634aff3416b6cd9cc6ac825ab68349096ff35eb`; `memory-bank-management` comes from `wedsamuel1230/hook` at `7c437cee9a6ece5b0a745d777260439018b87ee9` (intentional local fork). `scripts/sync-skills.py` is symlink-safe, applies `overrides/descriptions.json` deterministically, preserves `preserve` files (including per-skill `LICENSE`) and supports `--check`/`--dry-run`. The 16 Matt skill bodies remain upstream snapshots verbatim; only declared frontmatter descriptions differ. `memory-bank-management` is documented as an intentional local fork (17/17 commits/trees verified online; 16/17 upstream-identical bodies; `body_sha256` local snapshot; 6 shared content diffs in `NOTICE.md`/`evidence/hook-upstream-diff-2026-12-23.md`); `sync-skills.py --check` is offline/local consistency only. The weekly `sync-skills` workflow opens a reviewed pull request and never pushes directly to `main`.

```bash
python scripts/sync-skills.py --check
python scripts/sync-skills.py --dry-run
python scripts/verify.py --check supply-chain
```

Distribution is **copy-only**; files are copied, never installed through `npx` or `skills.sh`, and skill-provided install or bootstrap scripts are never run automatically. Audit pinned SHAs/lock hashes, per-skill `LICENSE`, `NOTICE.md` and sync PR diffs.

**Upstream divergence note (`memory-bank-management`):** its upstream snapshot body references `uv run scripts/...` commands and a `templates.obsidian/` starter directory that is not present in the snapshot. This skill is an intentional local fork from the pinned hook commit: 6 shared files differ in content (local replaces absent-upstream script references with `distill_lessons.py`/`meditate_sessions.py`, standardizes SESSION headings/Verified, fixes archive behavior), 17 differ only CRLF/LF, local adds preserved `LICENSE` + `agents/openai.yaml`, and upstream has 4 committed `.pyc`; both reference absent `templates.obsidian/`. The 16 Matt bodies are copied verbatim; skill bodies are never edited in place by sync, and skill-provided scripts are never auto-run (the kit's installer/verify/evals are stdlib-only with no `uv` requirement). Online provenance verifies 17/17 commits/folder trees but only 16/17 upstream-identical bodies because of this documented fork; `body_sha256` is a local-snapshot hash and `sync-skills.py --check` does not fetch upstream. See `NOTICE.md`, `MANIFEST.md` and `evidence/{provenance,hook-upstream-diff}-2026-12-23.md`; review skill scripts before use.

## Rules and licensing

- Do not edit root skill folders in place; local descriptions go through `overrides/descriptions.json`.
- One repo has one `memory-bank/`; plans and evidence live under `memory-bank/plans/<date>-<feature>/`.
- Do not push this repo to a remote without Wed's confirmation.
- See [RULES.md](RULES.md) for always-on hard rules and [PIPELINE.md](PIPELINE.md) for stage gates.

Root docs and scripts are MIT ([LICENSE](LICENSE)); bundled skills keep upstream terms and each carries its `LICENSE`. See [NOTICE.md](NOTICE.md).
