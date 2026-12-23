# Master Plan

## Milestones

1. [x] **Phase 1: Repo and skill snapshot** — 17 bundled skill folders (16 Matt Pocock + 1 `memory-bank-management` from `wedsamuel1230/hook`), pinned in `sources.json`/`sources.lock.json`; `writing-plans` moved to `optional/`.
2. [x] **Phase 2: Docs and playbooks** — README, RULES, AGENTS, PIPELINE, GLOSSARY, MANIFEST, `install.py` + `install.sh`/`install.ps1`, single and multi playbooks.
3. [x] **Phase 3: Memory and plan artifacts** — bank initialized; `plans/2026-11-30-skill-pipeline/` preserved and `plans/2026-12-22-mega-improvement/` populated; ADRs 0001-0008.
4. [x] **Phase 4: Historical rating and handover** — plain-agent headline 76 (agent G; criteria PlainRateF 75), `RATING.md`, evidence pack, page, zip, review.
5. [x] **Phase 5: 2026-12-22 mega-improvement build** — stdlib `install.py` + wrappers, `verify.py`/`verify_feature.py`/`validate_memory_bank.py`, pinned sources/lockfile and reviewed sync PR, 17-skill evals with description overrides, `RULES.md`/`GLOSSARY.md`/ADRs 0004-0008, verification-skill generator and Learn ladder, aligned docs.
6. [x] **Phase 6: Verify and Learn closure (T10)** — complete (historical baseline): convergence and acceptance audit, historical fresh plain-agent rating **85/100 (B)** at `25a8f632ac3a956fc700ca063d3651b5c371be40`, `RATING.md`/evidence/page updated, release zip `D:/Github/skills-2026-12-22.zip` rebuilt with `unzip -t`/`zipfile.testzip` integrity evidence, SESSION/logs closed.
7. [x] **Phase 7: 2026-12-23 Ledgerly validation and external verdict** — Ledgerly CSV export validated (60 tests, 10/10 gates) at current HEAD `49c3cc0` (plan correction); original live trigger eval 68x3 (204/204 historical aggregate-only) and official raw-answer-backed rerun (68/68 cases ≥0.5, 203/204 trials; implement 2/3, implement 0.92, other 16 skills 1.00, raw 204 JSONL records, no cherry-pick), second-model subset, harness `skill://grilling` session (286/294 parsed `<skills>` entries out of 362/370 bullet lines), task-level A/B 12 runs with 0.0 pp lift ceiling and preserved artifacts, Bash 3.2.57 and Docker Linux proofs recorded; manual-only realism limit: 9/17 skills `disable-model-invocation`, 36/68 trigger cases synthetic-menu, real harness exposes 8 model-invocable skills. External fresh-context verdict **85.5/100 (B)** at commit K `ecff964` recorded (historical 88.0/B at `eb5e88c`, 86.5/B at `4253dd7`, 84.0/B at `f95dfe4`, 85/B at `25a8f63`). Round-5 corrections after the verdict (manifest hash, stale verification wording, Ledgerly plan state, SESSION archive, archive-M architecture) are applied in this tree.
8. [ ] **Phase 8: Remote** — parked awaiting Wed's confirmation; no push performed.

## Upcoming Work (parked only)

- [ ] Remote CI matrix run on ubuntu/macos/windows and any private remote/push require Wed's confirmation (static checks only so far).
- [ ] Live Codex/AntiGravity runtime verification (parked).
- [ ] macOS runtime verification (parked; real GNU Bash 3.2.57 Linux and Docker Linux proofs are recorded).
- [ ] Human manual Ledgerly UI visual/mobile and spreadsheet-open checks (parked; `Manual: not performed`).
- [ ] Further paid evaluations and a new external fresh-context rating (require separate approval/pinned model).

**Final state:** the archive inspected by the 85.5/B verdict rater at K (`5d0355567dbeda38513d3c60b165ea5eb45909e694eae7178411bc4b81f527b9`, 3,301,945 bytes, 467 entries/files, 19 `SKILL.md`, 0 parity diffs vs K export) is historical/superseded after round-5 fixes; no old hash/size/entry count is claimed current. Final release archive: built from this frozen final commit (M) tree with external sidecar `D:/Github/skills-2026-12-23.zip.sha256` outside the archive. The round-5 final review append at L `dabdd975b110b2810d5e2be429416d430ba1bce4` is committed in this frozen tree (commit M); next step is a new external fresh-context rating of the corrected tree.

## Completed

- [x] Memory bank initialized.
- [x] 17-skill snapshot pinned; `optional/writing-plans/` excluded from the bundle.
- [x] Pipeline, playbooks and RULES written.
- [x] Spec, tickets, plan and TDD card written for both features.
- [x] Cross-platform stdlib installer/verifier and compatibility wrappers.
- [x] Pinned provenance, lockfile, reviewed sync workflow and description overrides.
- [x] Trigger/outcome evals for all 17 skills and verification-skill generator.
- [x] ADRs 0004-0008 and aligned release docs.
- [x] Historical fresh plain-agent rating 85/100 (B) recorded and applied; historical release zip `D:/Github/skills-2026-12-22.zip` built and integrity-verified; current recorded rating is external fresh-context verdict **85.5/100 (B)** at commit K `ecff964` (historical 88.0/B at `eb5e88c`, 86.5/B at `4253dd7`, 84.0/B at `f95dfe4`).
- [x] Bounded live trigger eval recorded 2026-12-23 on pinned `opencode-go/deepseek-v4.1-flash` (`omp/19.8.9`, 3 trials): original 68/68 cases, 204/204 trials, all 17 skills avg 1.00 (`evals/results-live-2026-12-23.md`; single model, synthetic menu; historical aggregate-only); official raw-answer-backed rerun 68/68 cases ≥0.5, 203/204 trials, implement 2/3, implement 0.92, other 16 skills 1.00, 204 raw JSONL records, no cherry-pick (`evals/results-live-2026-12-23-rerun.md`, `evidence/live/raw-live-2026-12-23.jsonl.gz`); those 68-case runs are synthetic-menu historical (9/17 skills manual-only, 36/68 cases targeted them). Authoritative real-menu run exposed 8 model-invocable skills and recorded **32/32 cases ≥0.5, 96/96 trials**, 8 skills avg 1.00, 0 parse errors/secrets, 36 manual-only cases skipped (`evals/results-live-2026-12-23-realmodel.md`, sha256 `82c1ce32...`; `evidence/live/real-menu-2026-12-23.md`; raw gzip sha256 `f252bc7f...`); manual-only skills are command-driven and not auto-triggered. Second-model subset, harness session, A/B null lift, Bash 3.2.57 Linux proof and Docker Linux proof (`evidence/docker-2026-12-23.md`, Debian 13, bash 5.2.37, Python 3.11.14, installer 53/0, verification 50/0, static 66/66, bash -n 6/6) recorded.

---
*Last Updated: 2026-12-23*
