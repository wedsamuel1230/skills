# Master Plan

## Milestones

1. [x] **Phase 1: Repo and skill snapshot** — 17 bundled skill folders (16 Matt Pocock + 1 `memory-bank-management`), pinned in `sources.json`/`sources.lock.json`; snapshot date 2026-12-22; `writing-plans` optional at `optional/writing-plans/`.
2. [x] **Phase 2: Docs and playbooks** — README/RULES/AGENTS/PIPELINE/GLOSSARY/MANIFEST/NOTICE, `install.py` + wrappers, single/multi playbooks.
3. [x] **Phase 3: Memory and plan artifacts** — bank initialized; plans `2026-11-30-skill-pipeline`/`2026-12-22-mega-improvement`/`2026-12-23-real-project-a-grade`; ADRs 0001–0008.
4. [x] **Phase 4: Historical baseline and handover** — plain-agent ratings 76/75, RATING, evidence pack, page, zip, review.
5. [x] **Phase 5: 2026-12-22 mega-improvement build** — stdlib installer/verifier, pinned sources/lockfile + reviewed sync PR, 17-skill evals/overrides, rules/glossary/ADRs, verification-skill generator and Learn ladder.
6. [x] **Phase 6: Verify/Learn closure (T10)** — convergence/acceptance audit, plain-agent 85/B at `25a8f63` historical, release 2026-12-22 zip integrity-verified.
7. [x] **Phase 7: 2026-12-23 Ledgerly validation and external ratings** — Ledgerly validated (60 tests, 10/10 gates, 48/48, 7/0/0, bank 31/0, pack 28/28 normalized-content parity); live/real-menu/GLM/A-B/skill-following evidence; Bash 3.2/Docker proofs; ratings 84.0/B → 86.5/B → 88.0/B → 85.5/B (K) → 87.0/B (M) → 85.0/B (P) → 87.0/B (R) → 88.5/B (T, historical) → 86.0/B (W, historical) → 87.5/B (Z, historical) → **83.0/B current at AB `ca02cf9209097beda0d08ddb42d4dd7b6764f48a`** (rater-11; raw `evidence/rater/raw-report-2026-12-23-final-verdict-6.md`, 24,419 B sha `209049c5...`; W12.5/I14.5/V17.5/S13.5/C7.0/Cont8.5/Docs7.0/Eval2.5); no Grade A claim.
8. [ ] **Phase 8: Remote** — parked awaiting Wed confirmation; no push performed.
9. [ ] **Phase 9: New external rating** — next external fresh-context rating after final frozen commit/fixes; AB is rated tree; historical 87.5/B at Z and 86.0/B at W; no Grade A claim.

## Upcoming Work (parked only)

- [ ] Remote CI matrix (ubuntu/macos/windows) and any push require Wed confirmation (static checks only).
- [ ] Codex/AntiGravity live runtime, macOS runtime (Bash 3.2.57/Docker proofs recorded).
- [ ] Human manual Ledgerly UI visual/mobile and spreadsheet-open checks (`Manual: not performed`).
- [ ] Further paid evals and a new external fresh-context rating (approval + pinned model).

**Final state (current):** recorded external rating **83.0/100 (B)** at frozen commit AB `ca02cf9209097beda0d08ddb42d4dd7b6764f48a` (rater-11, 2026-12-23; raw report above; criteria W12.5/I14.5/V17.5/S13.5/C7.0/Cont8.5/Docs7.0/Eval2.5; confidence 0.80; no P0). AB is the rated tree; historical 87.5/B at Z, 86.0/B at W and prior 88.5/B at T and earlier ratings are historical (`docs/rating-history.md`). Current provenance: **17/17 commits/folder trees verified online** (16 Matt + private hook via authenticated `gh`), **16/17 upstream-identical bodies**, `memory-bank-management` intentional local fork (6 shared content diffs, 17 CRLF/LF-only, local `LICENSE`/`agents/openai.yaml`, upstream 4 `.pyc`, both absent `templates.obsidian/`; `body_sha256` local snapshot; `sync-skills.py --check` offline/local-only; `evidence/{provenance,hook-upstream-diff}-2026-12-23.md`). Archive exact metadata only in external sidecar `D:/Github/skills-2026-12-23.zip.sha256`; current docs generic; next external rating follows final frozen commit.

## Completed

- [x] Memory bank initialized; 17-skill snapshot pinned; pipeline/playbooks/RULES/AGENTS.
- [x] Cross-platform stdlib installer/verifier; first-write guard refuses explicit `--dest`/`--commands`/`--payload` resolving to filesystem roots or both configured and actual OS home directories (`HOME`/`USERPROFILE`/`Path.home`) before writing; legitimate subdirectories under home allowed.
- [x] Provenance/lockfile/sync workflow/overrides; 17/17 commits/trees verified; 16/17 upstream-identical bodies; hook local fork documented.
- [x] Trigger/outcome evals + verification generator; static 66/66, outcome 7/0/0; real-menu DeepSeek 96/96, GLM-5.4 **95/96** (32/32 cases, one false-positive, 0 errors), copilot provider-limited 69/96; raw rerun 203/204; task A/B 0.0 pp lift.
- [x] GLM real-menu, implement-spec artifacts (38 files/678,598 B; **not production** Ledgerly; 44 tests/46-46 contract), skill-following #1 `skill-following-ab-2026-12-23.md` (null 0/3 vs 0/3, 0.0 lift; rubric not changed; single model/n=3/structural regex; kit `skill://grilling`, control bundled `skill://grill-me`) and #2 `skill-following-ab-2-2026-12-23.md` (primary 0/3 vs 3/3, full 0/3 vs 2/3; **caveat** sensitivity ~+33 pp; no general lift claim).
- [x] Rater-9 W findings F4-01..F4-08 handled/tracked; docs/context re-trim and stale pointers/provenance fixed (`evidence/docs-trim-2026-12-23.md`); raw reports/appends preserved.

---
*Last Updated: 2026-12-23*
