# Start here: AI agent skills handover

Upstream skill snapshot date: **2026-12-22**; release/validation date: **2026-12-23**.

A working example of an AI-agent engineering setup: 17 portable skills, a seven-stage pipeline and a memory bank that keeps state across sessions. Adapt it; do not memorise it.

## 1. Read these first

| Order | File | Why |
|---|---|---|
| 1 | `README.md` | Contents, install, commands |
| 2 | `RULES.md` | Always-on hard rules |
| 3 | `memory-bank/activeContext.md` | Terse current state, parked list, recovery |
| 4 | `memory-bank/SESSION-INDEX.md` | Compact index of current + archived entries |
| 5 | `memory-bank/SESSION.md` | Append-only history; read the latest entry only unless needed |
| 6 | `PIPELINE.md` | Stages, artifacts and gates (when a gate is unclear) |
| 7 | `single-session.md`, `multi-session.md` | Playbooks by scope |
| 8 | `AGENTS.md`, `MANIFEST.md`, `GLOSSARY.md` | Bootstrap, 17-skill inventory, terms |
| 9 | `RATING.md`, `RATING-EVIDENCE.md` | Current external verdict and evidence |

Read one skill only when its stage is active. Do not read all 17 at once.

## 2. Install for your agent

Python >= 3.9 is the only prerequisite. Installation is copy-only; it never runs `npx`, `skills.sh` or skill scripts.

```bash
./install.sh --target omp          # ~/.omp/agent/skills + commands
./install.sh --target claude       # ~/.claude/skills + commands
./install.sh --target codex        # ~/.agents/skills (legacy ~/.codex/skills deprecated)
./install.sh --target antigravity  # ~/.gemini/config/skills
./install.sh --target project      # $PWD/.agents/skills + .agents/commands
./install.sh --target all          # all five targets
./install.sh --target omp --payload /path/to/repo
```

Windows: `.\install.ps1 --target omp` (see `README.md` for browser-download `Unblock-File` and `ExecutionPolicy Bypass` fallbacks). Every target gets the ten commands; invocation differs — OMP, Claude Code, opencode and AntiGravity use `/pipeline`; Codex uses `$pipeline` or the `/skills` menu.

Notes: standalone `--target project` writes to `$PWD/.agents` (17 skills + 10 wrappers in `.agents/skills/`, 10 raw commands in `.agents/commands/`, no `.opencode/commands/`; `--dest PATH` for another repo). `--target all` includes `project`, so run it from the intended repo. `--payload PATH` installs the pipeline into a project and keeps `.agents/skills/` to the 17 bundled skills (no wrappers) while writing 10 commands in `.opencode/commands/` and 10 in `.agents/commands/`; then open that repo and run `/setup`.

## 3. Learning path

Run one small feature through all seven stages; do not skip a gate.

| Stage | Command | Skill to read | Artifact |
|---|---|---|---|
| 0 Recover | `/recover` | `memory-bank-management` | `memory-bank/activeContext.md` |
| 1 Discover | `/discover` | `grilling`, `research`, `domain-modeling` | `discovery.md`, research notes |
| 2 Define | `/define` | `to-spec` | `spec.md` |
| 3 Plan | `/plan` | `to-tickets` | `tickets.md`, `plan.md` |
| 4 Build | `/build` | `implement`, `tdd` | code + tests |
| 5 Verify | `/verify` | `code-review` | `verification.md` |
| 6 Learn | `/learn` | `retro`, `handoff` | `SESSION.md`, lessons |

`/pipeline` routes to the earliest unfinished stage; `/setup` configures tracker, labels and domain docs. Use `single-session.md` when the change fits one context and closes today; `multi-session.md` when work spans sessions, tickets or parallel implementers. `optional/writing-plans/` is not bundled or installed.

## 4. First exercise

1. Pick a small repository or toy feature; run `/setup`.
2. Run `/discover`, grill one decision frontier, write a spec with three acceptance rows.
3. Cut tickets with blocking edges; build one with TDD and run the narrow test after each edit.
4. Run `/verify`; do not mark a row done without command output.
5. Run `/learn` and write one lesson. Complete when `python scripts/verify_feature.py <feature>` passes and every acceptance row has evidence.

## 5. Check the kit

```bash
python scripts/verify.py
python scripts/verify.py --check docs   # installer|verification|ci|supply-chain|bundle|context|mechanisms|docs|closure
python scripts/verify_feature.py 2026-12-22-mega-improvement
python scripts/validate_memory_bank.py
python scripts/eval_skills.py --static
python scripts/eval_skills.py --outcome
```

On Windows use the same `python` commands; `./scripts/verify.sh` and `./scripts/verify-feature.sh` remain compatibility wrappers. The verifier uses only the Python standard library (no `uv`/network) and checks skills, installer, manifest, bank, commands, sources, templates, supply chain, mechanisms, docs and feature gates. Counts come from command output / the latest `SESSION` `Verified` entry; see `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/docs-trim-2026-12-23.md` for the latest recorded run.

The opt-in `--live` paid runner requires a pinned model. Recorded 2026-12-23 runs: synthetic 68×3 204/204 historical; raw rerun 203/204 trials; real-menu `opencode-go/deepseek-v4.1-flash` 8 skills/32/32 cases/96/96 trials/36 manual-only skipped; `opencode-go/glm-5.4` 32/32 cases/**95/96 trials**, 0 errors, one false-positive negative (`memory-bank-management-neg-en-train` trial 3; memory-bank-management 0.92, other 7 skills 1.00); copilot gpt-4o-mini provider-limited 27/32 cases/69/96 trials/27 token-limit failures; A/B 12 runs 0.0 pp lift. Further paid runs require separate approval and a pinned model.

## 6. How updates work

`sources.json` pins every bundled skill to its upstream repo, path and commit SHA; `sources.lock.json` records tree/body hashes. `scripts/sync-skills.py` is symlink-safe, applies `overrides/descriptions.json` deterministically and supports `--check`. Skill bodies remain upstream snapshots; only declared frontmatter descriptions differ. The weekly `sync-skills` GitHub Actions workflow opens a reviewed pull request and never pushes directly to `main`.

```bash
python scripts/sync-skills.py --check
python scripts/sync-skills.py --dry-run
python scripts/verify.py --check supply-chain
```

**Upstream divergence (`memory-bank-management`):** its snapshot body references `uv run scripts/...` and a missing `templates.obsidian/`; the kit copies upstream bodies verbatim, never auto-runs skill scripts, and its own scripts are stdlib-only with no `uv` requirement. Review skill scripts before use; see `NOTICE.md`.

## 7. Rules that keep the setup honest

- Read `RULES.md`; hard rules are always-on.
- A skill is a snapshot, not a fork: refresh upstream; local description changes go in `overrides/descriptions.json`.
- One repository has one `memory-bank/`; plans, specs, tickets and evidence live under `memory-bank/plans/<date>-<feature>/`.
- Every stage writes an artifact; every gate has a command; never mark a task done without output.
- Keep each skill short; push detail into `references/`. Delete skills you do not use.
- Distribution is copy-only: no `npx`, no `skills.sh`, no auto-running skill scripts.

## 8. Current state (2026-12-23)

- **Current recorded rating:** independent external fresh-context **88.5/100 (B)** at frozen commit T `00655c01ae657267f1864c98f11d1e4e5fcc29c0` (rater-8; raw report `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/raw-report-2026-12-23-final-verdict-3.md`, 20,059 B sha256 `5ec4d6aa...`; prompt/metadata `prompt-2026-12-23-final-verdict-3.md`/`metadata-2026-12-23-final-verdict-3.md`; criteria W14.0/I14.0/V17.5/S13.5/C8.5/Cont9.0/Docs8.5/Eval3.5; high confidence ~0.85; no P0). T is the rated tree; final release archive is built from this final frozen commit tree with external sidecar `D:/Github/skills-2026-12-23.zip.sha256`; next external fresh-context rating follows this final frozen tree; no Grade A claim. Prior 87.0/B at R, 85.0/B at P, 87.0/B at M and earlier ratings are historical; see `docs/rating-history.md`.
- **Ledgerly validation:** `memory-bank/plans/2026-12-23-real-project-a-grade/` validated on Ledgerly (`D:/Github/skills-e2e-project-2026-12-23`, `49c3cc0`, 60 tests, 10/10 gates, static 48/48, outcome 7/0/0, bank 31/0, pack 28/28 normalized-content parity (0 content diffs); 24/28 raw-byte parity; 4 files differ only LF vs CRLF); review chain/appends in `evidence/kit-review-fresh.md`.
- **Latest docs/context trim and round-9 metrics:** `evidence/docs-trim-2026-12-23.md` — terse activeContext + SESSION-INDEX, trimmed README/RATING with history in `docs/`; rater-7 F-01/F-02 and rater-8 R8-02/R8-03 fixes (generic gate pointer, precise harness bullet wording) with red/green in `evidence/kit-fixes-2026-12-23.md`. Archive metadata is generic here; exact archive SHA/size/entries/integrity/parity live in external sidecar `D:/Github/skills-2026-12-23.zip.sha256`.
- **Round-7 post-rating evidence (historical post-P; included in this post-R tree; not in P):** GLM-5.4 full real-menu 32/32 cases/95/96 trials, one false-positive negative, 0 errors (`evals/results-live-2026-12-23-realmodel-glm-5.4.md` sha256 `13d6405a...`; evidence copy same; raw gzip `evidence/live/raw-live-realmodel-glm-5.4-2026-12-23.jsonl.gz` sha256 `9ec91342...`; report `evidence/live/real-menu-glm-5.4-2026-12-23.md`); two strong models now 32/32 cases. `implement-spec` exercise PASS on temp Ledgerly baseline clone (`evidence/implement-spec-2026-12-23.md`): branch `exercise/implement-spec`, T1→T2 vertical graph, fresh `omp` sessions `01a2a0ca...` (T1 commit `7e7405e`, merge `10a3e1b`) and `01a2a0cb...` (T2 commit `492424c`, merge `00f5b77`), baseline 39 tests → T1 41 tests/15-15 contract → T2/final 44 tests/46-46 contract + `check.py` OK; temp clone only, not production Ledgerly; no tracker/PR/code-review-agent run. Current recorded rating is 88.5/B at T `00655c0`; no A claim.

Parked — not claimed as done:
- Remote CI matrix and any remote push — parked; requires Wed's confirmation.
- macOS runtime — parked (real GNU Bash 3.2.57 and Docker Linux proofs recorded).
- Live Codex/AntiGravity runtime — parked.
- Human manual Ledgerly UI visual/mobile and spreadsheet-open checks — parked (`Manual: not performed`).
- Further paid evaluations and a new external fresh-context rating — require separate approval and a pinned model.

- **Round-8 skill-following A/B (post-R, in T; no rating change):** `evidence/live/skill-following-ab-2026-12-23.md` (sha256 `962bc29c...`; 89 files/1,449,381 bytes under `evidence/live/skill-following/`) — 2 arms×3 trials on Ledgerly `4174309` (`omp/19.8.9`, DeepSeek), control 0-skill home vs kit payload/17 skills; all 6 exit 0, no edits. Pre-registered rubric (not changed) overall **control 0/3 vs kit 0/3 (null, 0.0 lift)** because neither emitted literal `Round 1`; subchecks ≥4 numbered questions/recommendation blocks kit 3/3 vs control 0/3, waits/no Round2 0/3 both, no edits 3/3 both; kit read `skill://grilling` 3/3, control read omp-bundled `skill://grill-me` 3/3 (control not skill-free). Limits: single model, one task, n=3, structural regex rubric, control adjacent bundled skill; no general/capability lift claim.
- **Round-9 post-T fixes (in this tree, not in T; no new rating):** rater-8 findings R8-02 (stale `kit-fixes` gate counts) and R8-03 (harness bullet wording) fixed; rating/evidence/docs updated to 88.5/B at T; raw reports/review appends untouched.
- **Post-T artifact integration (2026-12-23; current rating stays 88.5/B at T; no new external rating):**
  - **Provenance/local fork:** `evidence/provenance-2026-12-23.md` + `evidence/hook-upstream-diff-2026-12-23.md` — **17/17 commits/folder trees verified online** (16 `mattpocock/skills` + private `wedsamuel1230/hook` via existing authenticated `gh`, no credentials recorded); **16/17 upstream-identical bodies**; `memory-bank-management` is an intentional local fork (6 shared content diffs, 17 CRLF/LF-only, local preserved `LICENSE`/`agents/openai.yaml`, upstream 4 committed `.pyc`, both absent `templates.obsidian/`); `body_sha256` local-snapshot hash; `sync-skills.py --check` offline/local-only; Option B documented in `NOTICE.md`/`MANIFEST.md`/`README.md`.
  - **Implement-spec artifacts:** `evidence/implement-spec/` 38 files/678,598 B (37 preserved artifacts + `MANIFEST.md` sha256 `9c2bee77...`): raw session JSONLs/change logs, prompts, prereg/briefs, contract test, patches, git logs, gate outputs; report `evidence/implement-spec-2026-12-23.md`; temp-clone exercise 44 tests/46-46 contract/`check.py` OK, **not production Ledgerly**; tracker/PR/code-review skipped.
  - **Skill-following follow-up 2:** `evidence/live/skill-following-ab-2-2026-12-23.md` (sha256 `91bc0fc0...`; 89 files/1,122,448 B under `evidence/live/skill-following-2/`) — pre-registered primary (a+b+c+d) **control 0/3 vs kit 3/3 (+100 pp)**, full (a–e) **control 0/3 vs kit 2/3 (+66.7 pp)**; all 6 exit 0/no edits/one round; kit `skill://grilling` 3/3, control bundled `skill://grill-me` 3/3; **caveat** control-t1/t3 wrote 10/9 bold-numbered questions not matched by the pre-registered marker regex; post-hoc descriptive sensitivity ~2/3 control primary (~+33 pp), not primary grade; no general/task-outcome lift claim. First A/B remains historical/null under old rubric.

## 9. Where to go next

- `RATING.md`, `RATING-EVIDENCE.md`, `docs/rating-history.md`, `docs/evidence-history.md`.
- `docs/adr/` for decisions 0001–0008; `evals/` for trigger/outcome cases and recorded results.
- `memory-bank/plans/2026-11-30-skill-pipeline/research/` and `memory-bank/plans/2026-12-22-mega-improvement/research/` for historical research.

Then change one thing. Run `python scripts/verify.py`. Keep what survives.
