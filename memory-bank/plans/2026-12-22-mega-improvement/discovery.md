# Discovery: 2026-12-22 mega-improvement

**Date:** 2026-12-22
**Stage:** 1 Discover
**Approval basis:** Wed's 2026-12-22 instruction to execute the full pipeline.

## Problem

The kit has a sound seven-stage pipeline and a current upstream snapshot, but its evidence, distribution and durability lag the claims in its own docs. The repo audit found Windows installation broken (bash-only, CRLF scripts), eval coverage at 8/18 skills with only static routing checks, movable `main` refs with auto-push sync, and docs/config drift (stale dates, target list, `/setup` omission, rating arithmetic). The kit also lacks mechanisms it references: a `verify-<app>` generator, a Learn correction ladder, playbook-to-todo discipline, and fresh-context review against an exact commit.

## Users

- **Wed** (owner): installs on Windows, macOS and Linux; runs the pipeline across omp, Claude Code, Codex, AntiGravity and projects.
- **Fresh agents**: recover from `memory-bank/`, follow `AGENTS.md`/`RULES.md`, and need rules and gates that do not depend on chat history.
- **Adopters**: copy the repo or payload and expect portable install, honest provenance and verifiable claims.

## Constraints

- Root skill folders are upstream snapshots; do not edit them in place. Local description changes must be deterministic overrides.
- Python 3 standard library only (>=3.9) for the installer and verification scripts; no `npx`, no `skills.sh`, no network required for local checks.
- One stage, one owner, one gate; artifacts under `memory-bank/plans/<date>-<feature>/`.
- Human review for plans, sync diffs and merges; copy-only supply chain.
- Existing compatibility entry points (`scripts/verify.sh`, `scripts/verify-feature.sh`, installer flags) stay.

## Evidence summary

- Repo baseline and gap table: `research/repo-audit-2026-12-22.md`
- Skill metadata, trigger overlaps, eval coverage: `research/skill-metadata-inventory-2026-12-22.md`
- Primary sources (agentskills.io, harness paths, CI, supply-chain incident): `research/primary-sources-2026-12-22.md`
- Upstream snapshots and adopt/adapt/reject: `research/upstream-competitors-2026-12-22.md`
- Parked live-run questions: `research/open-questions-2026-12-22.md`
- Raw lane reports (Muse archive): `D:/Downloads/skills-swarm-research-2026-12-22.zip`

Key findings: 16/18 Matt skills match upstream HEAD; `writing-plans` has broken `superpowers:*` deps; Antigravity/Codex canonical paths moved; Windows working tree is CRLF with no `.gitattributes`; JFrog reports a ~10k-skill malicious campaign behind auto-running install scripts.

## Decision frontier (all accepted)

| ID | Decision | Status | Rationale / consequence |
|---|---|---|---|
| D1 | Single Python 3 stdlib `install.py` (>=3.9) + thin `install.sh`/`install.ps1`; keep flags, add `--home`; corrected targets (omp `~/.omp/agent/skills`, Claude `~/.claude/skills`+commands, Codex `~/.agents/skills` with legacy documented, AntiGravity `~/.gemini/config/skills` with legacy documented, project `.agents/skills`+commands); copy-only; wrappers probe runtimes by execution; `$PSScriptRoot` + `Unblock-File`/bypass docs | Accepted | One implementation, Windows-native, no dual-installer drift. ADR 0004 |
| D2 | Port bash logic to stdlib Python (`scripts/verify.py`, `scripts/verify_feature.py`) with thin `.sh`/optional `.ps1`; stdlib repo validator removes `uv`/network; `tempfile`; `features.json` fail-closed; keep compatibility entry points | Accepted | Portable, fast, deterministic sensor. ADR 0004/0003 |
| D3 | CI matrix ubuntu/macos/windows, actions pinned to full SHAs, installer smoke + tree parity; `sources.json` full SHAs + `sources.lock.json` tree hashes; weekly sync opens reviewed PR; per-skill LICENSE; add missing `agents/openai.yaml`; copy-only warning in README | Accepted | Pins provenance, blocks supply-chain regression. ADR 0005 |
| D4 | Per-skill trigger cases (positive, near-miss negative, Cantonese/mixed, train/held-out) with 3-trial live runner; deterministic outcome evals for kit gates; `overrides/descriptions.json` source of truth applied by sync; negative boundaries + Cantonese phrases within 5,000-char budget; NOTICE documents adaptation | Accepted | Makes trigger evidence real without editing upstream bodies. ADR 0006 |
| D5 | Remove `writing-plans` from default bundle to `optional/writing-plans/`; bundled count becomes 17 | Accepted | Removes broken deps and `docs/superpowers/plans/` conflict. ADR 0008 |
| D6 | Root `RULES.md` hard-rule layer (omp loads for subagents); slim `AGENTS.md` + template; add `/setup` to PIPELINE entry points; document all install targets | Accepted | Rules survive context resets and subagent spawns. ADR 0004 |
| D7 | Add `verify-<app>` generator (`templates/verify-app.md` + stdlib `scripts/new_verification_skill.py`; Launch/Doctor/Drive/Evidence/Cleanup; scriptable vs human/hardware evidence); Learn correction ladder architecture->types->lint->test->docs + prune/staleness + Decision/Rejected/Why; playbook-to-todo with `Skipped in <harness>: <step>. <reason>.`; fresh-context reviewer against exact commit in Verify | Accepted | Closes referenced-but-missing mechanisms. ADR 0007 |
| D8 | No new Matt/Pocock or pstack skills this increment; reject skills.sh/npx, wholesale imports, forced bootstrap hooks, vector memory, unattended auto-merge | Accepted | Wait for outcome evals; avoid trigger collisions and supply-chain risk. ADR 0005/0006 |
| D9 | Release: CHANGELOG 0.3.0, plugin version alignment, rebuilt zip, fresh plain-agent rating after verification | Accepted | Makes release and score auditable. ADR 0005 |

## Alternatives rejected

- Two full installers (bash + PowerShell): doubled maintenance and parity drift.
- `skills.sh`/`npx` distribution or auto-running skill scripts: active malicious campaign (JFrog LeaderboardCoup).
- Wholesale import of Matt's 11 promoted or pstack's 60 skills: trigger collisions and maintenance exceed value.
- Editing root `SKILL.md` bodies for local triggers: violates snapshot rule; use description overrides.
- Bundling `superpowers:*` deps or rewriting `writing-plans`: more surface than the optional value justifies.
- Vector memory or forced bootstrap hooks: no evidence of gain; conflicts with git-backed bank.
- Unattended auto-merge sync: supply-chain and verification risk.

## Parked questions

All remain parked with owner **Wed**; none blocks the Discover gate. Live-harness questions 1-3 and 7-9 remain evidence gates before claiming S grade.

| # | Question | What resolves it |
|---|---|---|
| 1 | Real Cantonese/mixed trigger rates per skill across harnesses | Held-out query set on installed harness/model (live run) |
| 2 | Live Codex `~/.agents/skills`, description omission, implicit policy | Clean-profile Codex run (`$skill`/`/skills`) |
| 3 | Antigravity App/CLI/IDE loading and slash conversion | Clean-machine test of each surface |
| 4 | Installer on clean OS/PowerShell/uv/Store/no-CLT/spaces | CI OS matrix + clean-machine smoke after implementation |
| 5 | `writing-plans` disposition (now decided by D5; verify install) | Confirm optional install path post-implementation |
| 6 | Whether any promoted/pstack skills enter later | Baseline trigger/outcome evals first |
| 7 | Outcome A/B model set, trials, rubric, budget | Budget approval + pinned model/date |
| 8 | Universal `~/.agents/skills` vs harness-specific globals | Architecture/UX decision from live precedence tests |
| 9 | PowerShell unblock/bypass vs signing; other machines' policy | Test target machines + browser-downloaded ZIP |

## Exit checklist

- [x] Decision frontier empty (D1-D9 accepted by director)
- [x] Research questions answered or parked with owner (open-questions 1-9, owner Wed)
- [x] Shared understanding confirmed (Wed's 2026-12-22 full-pipeline instruction is the approval basis)
- [x] Evidence linked; glossary terms and ADRs 0004-0008 written
