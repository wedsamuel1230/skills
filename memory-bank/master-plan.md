# Master Plan

## Milestones

1. [x] **Phase 1: Repo and skill snapshot** — 17 bundled skill folders (16 Matt Pocock + 1 `memory-bank-management` from `wedsamuel1230/hook`), pinned in `sources.json`/`sources.lock.json`; upstream snapshot date 2026-12-22; `writing-plans` moved to `optional/`.
2. [x] **Phase 2: Docs and playbooks** — README, RULES, AGENTS, PIPELINE, GLOSSARY, MANIFEST, NOTICE, `install.py` + `install.sh`/`install.ps1`, single and multi playbooks.
3. [x] **Phase 3: Memory and plan artifacts** — bank initialized; `plans/2026-11-30-skill-pipeline/` preserved and `plans/2026-12-22-mega-improvement/` / `plans/2026-12-23-real-project-a-grade/` populated; ADRs 0001-0008.
4. [x] **Phase 4: Historical rating and handover** — plain-agent headline 76 (agent G; criteria PlainRateF 75), `RATING.md`, evidence pack, page, zip, review.
5. [x] **Phase 5: 2026-12-22 mega-improvement build** — stdlib `install.py` + wrappers, `verify.py`/`verify_feature.py`/`validate_memory_bank.py`, pinned sources/lockfile and reviewed sync PR, 17-skill evals with description overrides, `RULES.md`/`GLOSSARY.md`/ADRs 0004-0008, verification-skill generator and Learn ladder, aligned docs.
6. [x] **Phase 6: Verify and Learn closure (T10)** — convergence and acceptance audit, historical fresh plain-agent rating **85/100 (B)** at `25a8f632ac3a956fc700ca063d3651b5c371be40`, `RATING.md`/evidence/page updated, historical release zip `D:/Github/skills-2026-12-22.zip` integrity-verified, SESSION/logs closed.
7. [x] **Phase 7: 2026-12-23 Ledgerly validation and external ratings** — Ledgerly CSV export validated (60 tests, 10/10 gates) at `49c3cc0`; synthetic-menu/real-menu/second-model/A-B evidence; Bash 3.2.57 and Docker proofs; external ratings 84.0/B → 86.5/B → 88.0/B → 85.5/B at K → 87.0/B at M (historical) → 85.0/B at P (historical) → 87.0/B at R (historical) → **88.5/B current at T `00655c01ae657267f1864c98f11d1e4e5fcc29c0`** (rater-8, 2026-12-23; raw report `evidence/rater/raw-report-2026-12-23-final-verdict-3.md`, 20,059 B sha256 `5ec4d6aa...`); no Grade A claim.
8. [ ] **Phase 8: Remote** — parked awaiting Wed's confirmation; no push performed.
9. [ ] **Phase 9: New external rating** — after this final frozen tree and archive/sidecar; no Grade A claim.

## Upcoming Work (parked only)

- [ ] Remote CI matrix run on ubuntu/macos/windows and any private remote/push require Wed's confirmation (static checks only so far).
- [ ] Live Codex/AntiGravity runtime verification (parked).
- [ ] macOS runtime verification (parked; real GNU Bash 3.2.57 Linux and Docker Linux proofs recorded).
- [ ] Human manual Ledgerly UI visual/mobile and spreadsheet-open checks (parked; `Manual: not performed`).
- [ ] Further paid evaluations and a new external fresh-context rating (require separate approval/pinned model).

**Final state:** current recorded rating is **88.5/100 (B)** at frozen commit T `00655c01ae657267f1864c98f11d1e4e5fcc29c0` (raw report `evidence/rater/raw-report-2026-12-23-final-verdict-3.md`, 20,059 B sha256 `5ec4d6aa...`, prompt/metadata `prompt-2026-12-23-final-verdict-3.md`/`metadata-2026-12-23-final-verdict-3.md`; criteria W14.0/I14.0/V17.5/S13.5/C8.5/Cont9.0/Docs8.5/Eval3.5; high confidence; no P0; no Grade A claim). Historical: 87.0/B at R `cd6f05b`, 85.0/B at P `aa19cf3`, 87.0/B at M `45fe1bc`, 85.5/B at K `ecff964`, 88.0/B at `eb5e88c`, 86.5/B at `4253dd7`, 84.0/B at `f95dfe4`, plain-agent 85/B at `25a8f63`. T is the rated tree; final release archive is built from this final frozen commit tree with external sidecar `D:/Github/skills-2026-12-23.zip.sha256` (exact archive metadata lives only in the external sidecar); earlier archives/ratings are historical/superseded. Round-8 post-R fixes: generic archive wording + stale-archive check, README project-target table correction; round-9 post-T fixes: R8-02 generic gate pointer and R8-03 precise harness bullet wording, docs updated to T/88.5/B. Next step: new external fresh-context rating after final frozen tree.

## Completed

- [x] Memory bank initialized.
- [x] 17-skill snapshot pinned; `optional/writing-plans/` excluded from the bundle.
- [x] Pipeline, playbooks and RULES written.
- [x] Spec, tickets, plan and TDD card written for major features.
- [x] Cross-platform stdlib installer/verifier and compatibility wrappers; README documents standalone `--target project` (`.agents/commands/`, 17 skills + 10 wrappers) vs `--payload` (`.opencode/commands/` + `.agents/commands/`, 17 bundled skills only).
- [x] Pinned provenance, lockfile, reviewed sync workflow and description overrides; 17/17 commits/folder trees verified online (16 Matt + private hook via authenticated `gh`, no credentials recorded); 16/17 upstream-identical bodies; hook intentional local fork documented Option B in NOTICE/MANIFEST/README + `evidence/{provenance,hook-upstream-diff}-2026-12-23.md`; `body_sha256` local snapshot; sync check offline/local-only.
- [x] Trigger/outcome evals for all 17 skills and verification-skill generator.
- [x] ADRs 0004-0008 and aligned release docs.
- [x] Historical ratings 68–88, 87.0/B at R, 85.5/B at K and 85.0/B at P recorded; current external verdict **88.5/B at T `00655c0`** recorded with raw/prompt/metadata; no Grade A claim.
- [x] Bounded live trigger/real-menu evidence recorded: original synthetic-menu 204/204 historical; raw rerun 203/204 with 204 JSONL records; authoritative real-menu 32/32 cases/96 trials with 96 raw records and 0 errors/secrets; GLM-5.4 full real-menu 32/32 cases/**95/96 trials**, one false-positive, 0 errors; harness session `skill://grilling`; A/B null lift; second-model subset; Bash 3.2.57 and Docker Linux proofs.
- [x] F-07/R8-03 harness wording fixed (362/370 total rendered `- ` bullet lines in the full render minus 3 preamble rule bullets, not restricted to `<skills>`; total 365/373; 286/294 parsed `<skills>`); F-08 snapshot date 2026-12-22 vs release/validation 2026-12-23 clarified.
- [x] Round-6/7 evidence and rater-7 verdict integrated in this tree; review chain recorded in `evidence/kit-review-fresh.md`; rater-7 findings F-01..F-07 recorded and round-8 post-R fixes applied (`evidence/kit-fixes-2026-12-23.md`); round-9 rater-8 verdict 88.5/B at T integrated with R8-02/R8-03 fixes; round-10 artifacts integrated: provenance/hook local fork, implement-spec 38 files/678,598 B preserved artifacts, skill-following follow-up 2 (`evidence/live/skill-following-ab-2-2026-12-23.md`) primary 0/3 vs 3/3 (+100 pp), caveat/sensitivity ~+33 pp (no rating change; current 88.5/B at T); next external fresh-context rating follows this final frozen tree.

---
*Last Updated: 2026-12-23*
