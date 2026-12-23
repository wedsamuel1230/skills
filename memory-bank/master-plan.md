# Master Plan

## Milestones

1. [x] **Phase 1: Repo and skill snapshot** — 17 bundled skill folders (16 Matt Pocock + 1 `memory-bank-management` from `wedsamuel1230/hook`), pinned in `sources.json`/`sources.lock.json`; `writing-plans` moved to `optional/`.
2. [x] **Phase 2: Docs and playbooks** — README, RULES, AGENTS, PIPELINE, GLOSSARY, MANIFEST, `install.py` + `install.sh`/`install.ps1`, single and multi playbooks.
3. [x] **Phase 3: Memory and plan artifacts** — bank initialized; `plans/2026-11-30-skill-pipeline/` preserved and `plans/2026-12-22-mega-improvement/` populated; ADRs 0001-0008.
4. [x] **Phase 4: Historical rating and handover** — plain-agent headline 76 (agent G; criteria PlainRateF 75), `RATING.md`, evidence pack, page, zip, review.
5. [x] **Phase 5: 2026-12-22 mega-improvement build** — stdlib `install.py` + wrappers, `verify.py`/`verify_feature.py`/`validate_memory_bank.py`, pinned sources/lockfile and reviewed sync PR, 17-skill evals with description overrides, `RULES.md`/`GLOSSARY.md`/ADRs 0004-0008, verification-skill generator and Learn ladder, aligned docs.
6. [x] **Phase 6: Verify and Learn closure (T10)** — complete (historical baseline): convergence and acceptance audit, historical fresh plain-agent rating **85/100 (B)** at `25a8f632ac3a956fc700ca063d3651b5c371be40`, `RATING.md`/evidence/page updated, release zip `D:/Github/skills-2026-12-22.zip` rebuilt with `unzip -t`/`zipfile.testzip` integrity evidence, SESSION/logs closed.
7. [x] **Phase 7: 2026-12-23 Ledgerly validation and external final rating** — Ledgerly CSV export validated (60 tests, 10/10 gates); original live trigger eval 68x3 (204/204) and official raw-answer-backed rerun (68/68 cases ≥0.5, 203/204 trials; implement 2/3, implement 0.92, other 16 skills 1.00, raw 204 JSONL records, no cherry-pick), second-model subset, harness `skill://grilling` session (counts corrected to 286/294 parsed `<skills>` entries out of 362/370 total rendered bullet lines), task-level A/B 12 runs with 0.0 pp lift ceiling and preserved artifacts under `evidence/live/artifacts/`, Bash 3.2.57 and Docker Linux proofs recorded; external fresh-context final rating **88.0/100 (B)** at `eb5e88c` recorded (historical 86.5/B at `4253dd7`, 84.0/B at `f95dfe4`; 85/B at `25a8f63` historical). Round-4 corrections after that report (including raw rerun and Docker proof) are applied in this frozen tree.
8. [ ] **Phase 8: Remote** — parked awaiting Wed's confirmation; no push performed.

## Upcoming Work (parked only)

- [ ] Remote CI matrix run on ubuntu/macos/windows and any private remote/push require Wed's confirmation (static checks only so far).
- [ ] Live Codex/AntiGravity runtime verification (parked).
- [ ] macOS runtime verification (parked; real GNU Bash 3.2.57 Linux and Docker Linux proofs are recorded).
- [ ] Human manual Ledgerly UI visual/mobile and spreadsheet-open checks (parked; `Manual: not performed`).
- [ ] Further paid evaluations and a new external fresh-context rating (require separate approval/pinned model).

**Final state:** the 88.0/B external report's archive (`7b681d...`, 3,251,954 bytes, 459 entries/files, 19 `SKILL.md`, 0 parity diffs vs `eb5e88c` export) is historical/superseded after round-4 fixes. The final release archive `D:/Github/skills-2026-12-23.zip` is rebuilt from this frozen final commit after round-4 fixes with SHA-256/size/entries/integrity/parity in external sidecar `D:/Github/skills-2026-12-23.zip.sha256` outside the archive. Next step is a new external fresh-context rating of the corrected final tree.

## Completed

- [x] Memory bank initialized.
- [x] 17-skill snapshot pinned; `optional/writing-plans/` excluded from the bundle.
- [x] Pipeline, playbooks and RULES written.
- [x] Spec, tickets, plan and TDD card written for both features.
- [x] Cross-platform stdlib installer/verifier and compatibility wrappers.
- [x] Pinned provenance, lockfile, reviewed sync workflow and description overrides.
- [x] Trigger/outcome evals for all 17 skills and verification-skill generator.
- [x] ADRs 0004-0008 and aligned release docs.
- [x] Historical fresh plain-agent rating 85/100 (B) recorded and applied; historical release zip `D:/Github/skills-2026-12-22.zip` built and integrity-verified; current recorded rating is external fresh-context **88.0/100 (B)** at `eb5e88c` (historical 86.5/B at `4253dd7` and 84.0/B at `f95dfe4`).
- [x] Bounded live trigger eval recorded 2026-12-23 on pinned `opencode-go/deepseek-v4.1-flash` (`omp/19.8.9`, 3 trials): original 68/68 cases, 204/204 trials, all 17 skills avg 1.00 (`evals/results-live-2026-12-23.md`; single model, synthetic menu; historical aggregate-only); official raw-answer-backed rerun 68/68 cases ≥0.5, 203/204 trials, implement 2/3, implement 0.92, other 16 skills 1.00, 204 raw JSONL records, no cherry-pick (`evals/results-live-2026-12-23-rerun.md`, `evidence/live/raw-live-2026-12-23.jsonl.gz`); second-model subset, harness session, A/B null lift, Bash 3.2.57 Linux proof and Docker Linux proof (`evidence/docker-2026-12-23.md`, Debian 13, bash 5.2.37, Python 3.11.14, installer 53/0, verification 50/0, static 66/66, bash -n 6/6) recorded.

---
*Last Updated: 2026-12-23*
