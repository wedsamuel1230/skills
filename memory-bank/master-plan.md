# Master Plan

## Milestones

1. [x] **Phase 1: Repo and skill snapshot** — 17 bundled skill folders (16 Matt Pocock + 1 `memory-bank-management` from `wedsamuel1230/hook`), pinned in `sources.json`/`sources.lock.json`; upstream snapshot date 2026-12-22; `writing-plans` moved to `optional/`.
2. [x] **Phase 2: Docs and playbooks** — README, RULES, AGENTS, PIPELINE, GLOSSARY, MANIFEST, NOTICE, `install.py` + `install.sh`/`install.ps1`, single and multi playbooks.
3. [x] **Phase 3: Memory and plan artifacts** — bank initialized; `plans/2026-11-30-skill-pipeline/` preserved and `plans/2026-12-22-mega-improvement/` / `plans/2026-12-23-real-project-a-grade/` populated; ADRs 0001-0008.
4. [x] **Phase 4: Historical rating and handover** — plain-agent headline 76 (agent G; criteria PlainRateF 75), `RATING.md`, evidence pack, page, zip, review.
5. [x] **Phase 5: 2026-12-22 mega-improvement build** — stdlib `install.py` + wrappers, `verify.py`/`verify_feature.py`/`validate_memory_bank.py`, pinned sources/lockfile and reviewed sync PR, 17-skill evals with description overrides, `RULES.md`/`GLOSSARY.md`/ADRs 0004-0008, verification-skill generator and Learn ladder, aligned docs.
6. [x] **Phase 6: Verify and Learn closure (T10)** — convergence and acceptance audit, historical fresh plain-agent rating **85/100 (B)** at `25a8f632ac3a956fc700ca063d3651b5c371be40`, `RATING.md`/evidence/page updated, historical release zip `D:/Github/skills-2026-12-22.zip` integrity-verified, SESSION/logs closed.
7. [x] **Phase 7: 2026-12-23 Ledgerly validation and external ratings** — Ledgerly CSV export validated (60 tests, 10/10 gates) at current HEAD `49c3cc0`; original 68x3 synthetic-menu 204/204 aggregate-only historical and raw-answer-backed rerun 203/204 preserved; authoritative real-menu eval 8 model-invocable skills, 32/32 cases ≥0.5, 96/96 trials, 36 manual-only skipped; harness `<skills>` counts 286/294 parsed out of 362/370 listing-section `- ` bullets (excluding 3 preamble rule bullets; total 365/373); A/B null lift 0.0 pp; Bash 3.2.57 and Docker proofs; external ratings 84.0/B → 86.5/B → 88.0/B → 85.5/B at K → **87.0/B current at M `45fe1bc` (2026-12-23)**; no Grade A claim.
8. [ ] **Phase 8: Remote** — parked awaiting Wed's confirmation; no push performed.
9. [ ] **Phase 9: New external rating** — review chain is recorded in `evidence/kit-review-fresh.md`; final release archive is built from this final post-round-6 frozen commit tree with external sidecar; next step new external fresh-context rating (no Grade A claim).

## Upcoming Work (parked only)

- [ ] Remote CI matrix run on ubuntu/macos/windows and any private remote/push require Wed's confirmation (static checks only so far).
- [ ] Live Codex/AntiGravity runtime verification (parked).
- [ ] macOS runtime verification (parked; real GNU Bash 3.2.57 Linux and Docker Linux proofs are recorded).
- [ ] Human manual Ledgerly UI visual/mobile and spreadsheet-open checks (parked; `Manual: not performed`).
- [ ] Further paid evaluations and a new external fresh-context rating (require separate approval/pinned model).

**Final state:** current recorded rating is **87.0/100 (B)** at frozen snapshot M `45fe1bc51ee4d6998d0243859bbc9c95a97c89a8` (raw report `evidence/rater/raw-report-2026-12-23-final-verdict.md`, sha256 `59ef7cc8...`; historical 85.5/B at K `ecff964`, 88.0/B at `eb5e88c`, 86.5/B at `4253dd7`, 84.0/B at `f95dfe4`, plain-agent 85/B at `25a8f63`). K archive (`5d0355...`, 3,301,945 bytes, 467 entries) and M archive (`ee79d925...`, 3,343,790 bytes, 475 entries, 19 `SKILL.md`) are historical/superseded; no old hash/size/entry count is claimed current. Final release archive is built from this final post-round-6 frozen commit tree with external sidecar `D:/Github/skills-2026-12-23.zip.sha256` outside the archive. Review chain is recorded in `evidence/kit-review-fresh.md`; next step new external fresh-context rating of this corrected final tree; no Grade A claim.

## Completed

- [x] Memory bank initialized.
- [x] 17-skill snapshot pinned; `optional/writing-plans/` excluded from the bundle.
- [x] Pipeline, playbooks and RULES written.
- [x] Spec, tickets, plan and TDD card written for major features.
- [x] Cross-platform stdlib installer/verifier and compatibility wrappers.
- [x] Pinned provenance, lockfile, reviewed sync workflow and description overrides.
- [x] Trigger/outcome evals for all 17 skills and verification-skill generator.
- [x] ADRs 0004-0008 and aligned release docs.
- [x] Historical ratings 68–88 and 85.5/B at K recorded; current external verdict **87.0/B at M `45fe1bc`** recorded with raw/prompt/metadata; no Grade A claim.
- [x] Bounded live trigger/real-menu evidence recorded: original synthetic-menu 204/204 historical; raw rerun 203/204 with 204 JSONL records; authoritative real-menu 32/32 cases/96 trials with 96 raw records and 0 errors/secrets; harness session `skill://grilling`; A/B null lift; second-model subset; Bash 3.2.57 and Docker Linux proofs.
- [x] F-07 harness wording fixed (362/370 listing-section `- ` bullets excluding 3 preamble bullets; total 365/373; 286/294 parsed `<skills>`); F-08 snapshot date 2026-12-22 vs release/validation 2026-12-23 clarified.
- [x] Round-6 docs integration applied; review chain recorded in `evidence/kit-review-fresh.md`; final release archive built from this final post-round-6 frozen commit tree with external sidecar; next step new external rating.

---
*Last Updated: 2026-12-23*
