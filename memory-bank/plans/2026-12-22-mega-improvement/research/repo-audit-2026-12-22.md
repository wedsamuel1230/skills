# Repo baseline audit — Muse AI swarm claims (2026-12-22)

Read-only audit at `f0373f8955124d9a959226634dff9cca74a1523d` on branch `main` (clean tree, no tags). Scope: every substantive gap claimed in `D:/Downloads/skills-swarm-research-2026-12-22.zip`.

## Evidence table

| # | Claim | Actual state (evidence) | Status | Severity | Recommended action |
|---|---|---|---|---|---|
| 1 | Snapshot dates stale (2026-11-30 vs 12-21 sync) | `README.md:3`, `MANIFEST.md:3`, `NOTICE.md:22`, `RATING.md:3` all say 2026-11-30; git log shows sync commits 2026-12-07/14/21 (`f0373f8`, `f969e1c`, `073d9a0`) | Confirmed | P1 | Update snapshot/provenance dates and state sync commit in MANIFEST/NOTICE |
| 2 | AGENTS install targets omit Codex/AntiGravity | `AGENTS.md:12` lists `omp|claude|project|all`; `install.sh:35,94` supports `codex` and `antigravity`; `README.md:59-66` lists them | Confirmed | P1 | Add all targets to AGENTS.md install step |
| 3 | PIPELINE omits `/setup` | `PIPELINE.md:13` lists 9 entry commands (no `setup`); `.opencode/commands/setup.md` exists; `README.md:47` lists `/setup` | Confirmed | P1 | Add `/setup` to PIPELINE entry points |
| 4 | MANIFEST vs NOTICE upstream-source mismatch | `MANIFEST.md:12,24-26` says `Upstream per SKILL.md` for research/triage/codebase-design/writing-for-agents; `NOTICE.md:9-10` attributes all four to `mattpocock/skills` | Confirmed | P2 | Make both use one source-of-truth statement |
| 5 | RATING arithmetic/numbering inconsistent | `RATING.md:5` headline 76, but criteria scores `13+11+15+12+8+7+7+2=75` and table `RATING.md:33` says Total 75; table labelled `PlainRateF` at `RATING.md:21`; gaps list `RATING.md:48-52` numbers 1,3,4,5 (skips 2) | Confirmed | P1 | Reconcile 76 vs 75, label agent, renumber gaps |
| 6 | Rating/verification check count stale | `RATING.md:35` claims `verify.sh` 54/54; `activeContext.md:9` says 57/57; `SESSION.md` mentions 47 and 52; static count of `scripts/verify.sh` ok-paths is 65 (27 call sites with 3 loops over 20 required, 11 templates, 10 commands). Not executed (read-only rule) | Confirmed (static count) | P2 | Run verify once and record one authoritative count/date |
| 7 | Missing CHANGELOG/release tag vs plugin version | No `CHANGELOG.md`, `git tag` empty; `.claude-plugin/plugin.json:4` is `0.2.0`; `memory-bank/SESSION.md` entries say `v0.1.0` | Confirmed | P2 | Add CHANGELOG/tag or align version labels |
| 8 | Only `install.sh`; Windows needs native installer | Only `install.sh` exists (bash, arrays, `set -euo pipefail`, lines 1-2,12-31); no `install.ps1`/`install.py` anywhere | Confirmed | P0 | Add single cross-platform installer + thin sh/ps1 wrappers |
| 9 | Missing `.gitattributes` | `ls .gitattributes` -> No such file | Confirmed | P1 | Add LF/CRLF normalization file and renormalize |
| 10 | Unix-only scripts and hardcoded `/tmp`/`python3`/`uv` | `scripts/verify.sh:36` `/tmp/mb-validate.log` + `uv run`; `:17,73,169,192` `python3`; `scripts/verify-feature.sh:19`; `scripts/eval-skills.sh:5,7`; `Makefile:16`; `install.sh:151`; `.github/workflows/sync-skills.yml:26` | Confirmed | P1 | Port logic to Python exit-code wrappers; remove `/tmp`/`uv`/`python3` assumptions |
| 11 | Makefile Unix-only | `Makefile:3-16` all targets invoke bash scripts/`python3`; no PowerShell equivalent | Confirmed | P2 | Document Windows commands or provide cross-platform targets |
| 12 | CI only ubuntu and actions unpinned | `.github/workflows/verify.yml:9` and `sync-skills.yml:17` only `ubuntu-latest`; both use `actions/checkout@v4` and `astral-sh/setup-uv@v5` tags (`verify.yml:11-12`, `sync-skills.yml:19-21`) | Confirmed | P1 | Add OS matrix; pin actions to commit SHAs |
| 13 | `sync-skills.py` symlink risk | `scripts/sync-skills.py:143` `shutil.copytree(src, dest, symlinks=True)` | Confirmed | P2 | Follow symlinks (`symlinks=False`) or fail/report explicitly |
| 14 | `verify-feature.sh` called portable but is bash/python3-only | `README.md:28` calls it portable; `scripts/verify-feature.sh:1,19,29` bash + heredoc `python3` + `shell=True` | Confirmed | P2 | Reimplement in portable Python; document Windows use |
| 15 | `eval-behaviour.sh` skips silently and is not in CI | `evals/eval-behaviour.sh:5-8` exits 0 if `omp` absent; `:10-11` single model/date file; not referenced by `scripts/verify.sh` or workflows | Confirmed | P2 | Record skip explicitly, add opt-in CI job, multiple runs/model pin |
| 16 | Evals cover only 8/18 skills | `evals/cases.json` has 10 cases; distinct skills = `code-review, grill-with-docs, grilling, implement, memory-bank-management, setup-matt-pocock-skills, to-spec, to-tickets`; 10 skills uncovered (`domain-modeling`, `implement-spec`, `tdd`, `retro`, `handoff`, `writing-plans`, `research`, `triage`, `codebase-design`, `writing-for-agents`) | Confirmed | P0 | Build per-skill trigger cases; start with overlapping groups |
| 17 | Static matrix is tautological; no negative/near-miss, Cantonese, outcome, fresh dates | `evals/README.md:3-5` admits static-only; `scripts/eval-skills.sh:27-29` only checks prompt contains its own declared trigger; `evals/cases.json` has no negative cases/Cantonese/outcome assertions; only results files dated `2026-11-30`; `evals/README.md:40` single judge/live run | Confirmed | P0 | Add negative near-miss + Cantonese prompts, 3 trials, outcome/A-B checks and dated results |
| 18 | Descriptions lack negative triggers and Cantonese triggers | `grep -rniE "do not use|not for |don't use" */SKILL.md` = 0 matches; Cantonese terminology = 0 matches; all 18 descriptions English | Confirmed | P1 | Add explicit `Do not use for…` boundaries and Cantonese trigger phrases to high-overlap skills |
| 19 | Manual vs auto invocation split is real (positive finding) | `grep -rl disable-model-invocation */SKILL.md | wc -l` = 9; matches orchestrator/manual set | Fixed/accurate | — | Keep and encode as an explicit rule; verify with trigger evals |
| 20 | `writing-plans` has broken `superpowers:*` dependency | `writing-plans/SKILL.md:14,59,201,204` reference unbundled `superpowers:using-git-worktrees`, `superpowers:subagent-driven-development`, `superpowers:executing-plans`; writes `docs/superpowers/plans/` at `:16,189,198`; `MANIFEST.md:30` admits it | Confirmed | P1 | Bundle deps, rewrite self-contained, or move out of default set |
| 21 | 17/18 skill folders lack LICENSE | Only `memory-bank-management/LICENSE` exists (`*/LICENSE` glob); `NOTICE.md:3,5-12` has repo-level notices but single-folder copy loses them | Confirmed | P1 | Add upstream LICENSE/NOTICE per skill folder (respecting upstream) |
| 22 | `agents/openai.yaml` missing for 2 skills | 16 `*/agents/openai.yaml` files exist; missing for `memory-bank-management` and `writing-plans` | Confirmed | P2 | Add metadata for both after resolving #20 |
| 23 | Root skill folder count/list consistent | 18 `*/SKILL.md` found; root has 18 skill dirs plus non-skill dirs; `README.md:3`, `MANIFEST.md:3`, `install.sh:12-31` all list 18 | Confirmed accurate | — | Keep count checks; no drift now |
| 24 | `sources.json` refs all movable `main`, no SHA/tree lock | `sources.json:4-6,27-28,34-35` all `"ref": "main"`; no commit/tree hash fields; `scripts/sync-skills.py:31-44` computes local tree hash only, does not persist upstream SHA | Confirmed | P0 | Pin commit SHA per source, record upstream tree hash/lockfile and PR review |
| 25 | Weekly sync auto-commits/pushes to main | `.github/workflows/sync-skills.yml:8-9` `contents: write`; `:31-41` auto commit and `git push`; no PR step | Confirmed | P1 | Change to human-reviewed PR; record upstream SHA in commit/PR |
| 26 | Install copy-only claim is implicit | `install.sh:200,243` uses `cp -R` (no npx/install scripts in repo), but `README.md:78-130` has no explicit "copy-only / never run skill install scripts" supply-chain statement | Partially true | P2 | Add explicit copy-only + verification/IOC guidance to README |
| 27 | Playbook-to-todo mechanism absent | Playbooks are prose step lists (`memory-bank/plans/2026-11-30-skill-pipeline/single-session.md:5-33`, `multi-session.md`); no command/skill says to copy steps into todo or record `skip: <reason>` | Confirmed absent | P2 | Add explicit todo recitation/skip-with-reason rule to playbooks/commands |
| 28 | Verification skill generator (`verify-<app>`) absent | No generator/template; only static `scripts/verify-feature.sh` reading `features.json`; `PIPELINE.md:82` and `.opencode/commands/verify.md:7` reference it; no Launch/Doctor/Drive/Evidence/Cleanup structure | Confirmed absent | P1 | Add project-local verification skill generator/template to Verify stage |
| 29 | Correct/reflect-to-code ladder absent | No `reflect-to-code` or architecture→types→lint→test→docs ladder; `retro/SKILL.md:19-24` only suggests automated checks/guardrails; `PIPELINE.md:86-92` Learn stage has no check-upgrade step | Partially true | P2 | Add check-upgrade ladder to Learn/retro; require new check fail on old bug |
| 30 | Memory-bank prune/staleness/decision format missing | Archive/dedup/tag retention exists (`memory-bank-management/SKILL.md:54-66`); no prune command/staleness invalidation rule, no Decision/Rejected/Why entry format (only `[DEC]` tag at `:60` and SESSION examples) | Partially true | P2 | Add prune/staleness policy and decision record format |
| 31 | No `RULES.md` hard-rule layer | `RULES.md` absent; hard rules live in `AGENTS.md:16-39` and `PIPELINE.md:128-136` | Confirmed absent | P2 | Decide whether to add RULES.md or explicitly document AGENTS+PIPELINE as the layer |
| 32 | Verify lacks fresh-context reviewer + exact commit wording | `code-review/SKILL.md:9-11` uses parallel fresh-context subagents; `PIPELINE.md:78-84` Verify gate does not require fresh-context reviewer against an exact commit; `docs/reviews/redesign-2026-11-30.md:4` is a one-off case | Partially true | P2 | Specify fresh-context reviewer + fixed commit in Verify gate |
| 33 | Existing docs/ADRs cover part of proposed mechanisms | `docs/adr/0001` stages, `0002` artifact set, `0003` evidence/single verify sensor exist; no ADR for evals, Windows distribution, supply-chain pinning, pruning, or verification generator | Partially covered | P3 | Write new ADRs for adopted mechanisms; don't duplicate existing 0001-0003 |
| 34 | Current plan frontier / active context pending items | `memory-bank/plans/2026-11-30-skill-pipeline/tickets.md` tickets 01-11 all `Status: done`; `Frontier` text at `:108-110` is stale prose; `activeContext.md:23-25` has 3 unchecked pending items; `master-plan.md:9,13-16` Phase 5 and 4 upcoming items unchecked; new `memory-bank/plans/2026-12-22-mega-improvement/` exists but is empty | Confirmed | P2 | Reset/update activeContext, master-plan and plan frontier for the new effort |

## Prioritized gaps

**P0 — highest leverage / risk**
1. Windows-first distribution missing: bash-only `install.sh`, no `install.ps1`/`install.py`, no `.gitattributes`, no cross-OS CI (`install.sh:1-2,12-31`; `.github/workflows/verify.yml:9`).
2. Eval evidence too weak: 10 static cases cover 8/18 skills, no negative/near-miss, no Cantonese, no outcome/A-B, results only 2026-11-30 (`evals/cases.json`, `evals/README.md:3-5`, `scripts/eval-skills.sh:27-29`).
3. Supply chain not pinned: all `sources.json` refs `main`, no commit/tree lock, weekly workflow auto-commits/pushes (`sources.json:4-6,27-28,34-35`; `.github/workflows/sync-skills.yml:8-9,31-41`).
4. `verify.sh`/`verify-feature.sh`/`eval-skills.sh` hardcode bash + `python3` + `/tmp` + `uv` and are not portable to Windows (`scripts/verify.sh:17,36,73,121,169,192`; `scripts/verify-feature.sh:1,19`; `scripts/eval-skills.sh:5,7`).
5. `verify-feature.sh` is the only executable feature gate; no `verify-<app>` generator or outcome-verification skill (`scripts/verify-feature.sh`, `PIPELINE.md:82`).

**P1 — correctness/trust/config**
- Stale dates and rating arithmetic (`README.md:3`, `MANIFEST.md:3`, `NOTICE.md:22`, `RATING.md:5,21,33,35,48-52`; `activeContext.md:9`).
- `AGENTS.md` target list and `PIPELINE.md` `/setup` omission (`AGENTS.md:12`, `PIPELINE.md:13`).
- `writing-plans` broken `superpowers:*` references (`writing-plans/SKILL.md:14,59,201,204`) and per-skill LICENSE coverage (only 1/18).
- Trigger boundaries: no negative or Cantonese triggers in any SKILL.md description; descriptions all English.
- CI ubuntu-only and actions pinned to tags (`verify.yml:9-12`, `sync-skills.yml:17-21`).

**P2 — structural improvements**
- Playbook-to-todo, correct/reflect-to-code ladder, memory-bank prune/staleness/decision format, `RULES.md`, fresh-context reviewer wording, CI/eval generation; `agents/openai.yaml` missing for 2 skills; `sync-skills.py` symlink copy; CHANGELOG/tag/plugin-version alignment; update activeContext/master-plan for 2026-12-22.

## Unresolved unknowns

- Codex skill install path is unverified (`~/.codex/skills` in `install.sh:115` vs newer `$HOME/.agents/skills`); needs a real Codex `/skills` check.
- AntiGravity Windows path (`~/.gemini/antigravity/skills`, `install.sh:116`) has no first-party confirmation in the repo.
- Actual `verify.sh` pass count (static count 65) was not executed to preserve read-only baseline; `RATING.md:35`, `activeContext.md:9`, and `SESSION.md` already disagree (54 vs 57 vs 47/52).
- No real macOS/Windows execution evidence exists in CI or repo; all cross-platform behavior is inferred.
- New `memory-bank/plans/2026-12-22-mega-improvement/` folder has no artifacts, so its intended frontier is unknown.

## Summary (8 lines)

1. Audit file: `memory-bank/plans/2026-12-22-mega-improvement/research/repo-audit-2026-12-22.md` (read-only inspection; no repo source edits).
2. Inspected: `AGENTS.md`, `README.md`, `MANIFEST.md`, `NOTICE.md`, `RATING.md`, `RATING-EVIDENCE.md`, `PIPELINE.md`, `Makefile`, `sources.json`, `install.sh`, `scripts/*`, `evals/*`, `docs/adr/*`, `memory-bank/*`, `.github/workflows/*`, `.claude-plugin/plugin.json`, all 18 `SKILL.md` frontmatters, and swarm zip `D:/Downloads/skills-swarm-research-2026-12-22.zip`.
3. Confirmed top gap 1: Windows/native distribution is absent — only bash `install.sh`, no `.gitattributes`, scripts hardcode `python3`/`uv`/`/tmp`, CI only ubuntu (`install.sh:1-2,151`; `scripts/verify.sh:17,36`; `.github/workflows/verify.yml:9`).
4. Confirmed top gap 2: eval evidence is thin — 10 static routing cases cover 8/18 skills, no negative/Cantonese/outcome checks, results dated 2026-11-30 (`evals/cases.json`, `evals/README.md:3-5`).
5. Confirmed top gap 3: supply chain is unpinned — `sources.json` uses `main` for all three sources and sync workflow auto-commits/pushes (`sources.json:4-6,27-28,34-35`; `.github/workflows/sync-skills.yml:31-41`).
6. Confirmed top gap 4: `writing-plans` references unbundled `superpowers:*` skills and only 1/18 skill folders ships a LICENSE (`writing-plans/SKILL.md:14,59,201,204`; `*/LICENSE`).
7. Confirmed top gap 5: documentation/config drift — stale 2026-11-30 dates, RATING 76 vs table 75 and gap numbering, AGENTS targets omit codex/antigravity, PIPELINE omits `/setup`, check counts disagree (`RATING.md:5,21,33,48-52`; `AGENTS.md:12`; `PIPELINE.md:13`; `activeContext.md:9`).
8. Next step: implement P0 via a reviewed plan, then rerun one authoritative verify/eval and update activeContext/master-plan; no unresolved blocker prevented this audit.
