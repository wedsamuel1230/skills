# External re-rater metadata — 2026-12-23

- **Rater session identity:** `external-rater-2` — completely new-context worker session with no prior context/authoring history; one turn, 262 records, 2026-12-23 06:29–06:39 (`history://external-rater-2`).
- **Harness / model:** `omp` worker (`omp/19.8.9`) / `opencode-go/deepseek-v4.1-flash` (high effort).
- **Date:** 2026-12-23.
- **Frozen snapshot rated:** `D:/Github/skills` at commit `4253dd70d087441b4318253f845d10e26ec9e3c2` (rater verified `git rev-parse HEAD` matched and tree was clean).
- **Real-project vehicle:** `D:/Github/skills-e2e-project-2026-12-23` (Ledgerly) at final local commit `43c208c8f0e1a600855480df851127c756bf5d07` (rater verified clean).
- **Isolation rule:** independent scores formed and written before opening `RATING.md`, `RATING-EVIDENCE.md`, or prior raw ratings; prior numeric values appearing incidentally were ignored until after the independent table; no code/docs/skills/Ledgerly edits; no push; no paid live calls (`eval_skills.py --live` not run); installer/payload checks in temp dirs only.
- **Prompt path:** `evidence/rater/prompt-2026-12-23-rerating.md` (captured verbatim from `history://external-rater-2`).
- **Raw report path:** `evidence/rater/raw-report-2026-12-23-rerating.md` (preserved unedited; sha256 `ec9f0974cb18e2f6ee06e99d8b4638268f2a3d4ee08cc1ce5b4936da952e9688`).
- **Recorded result:** **86.5/100 — Grade B (not A)**, confidence medium-high; no P0 integrity defect. Criteria: Workflow 14/15, Install 13.5/15, Verification 17/20, Skill quality/provenance 13.5/15, Context 8.5/10, Continuity 8.5/10, Docs honesty 8/10, Eval realism 3.5/5 → 86.5/100.
- **Historical ratings:** prior external **84.0/100 (B)** on `f95dfe4` (`evidence/rater/raw-report-2026-12-23.md`, sha256 `af6cedfbf09b08b1d4a4d17af7946969dbe3c5d602b9479f962907acbeb04718`); prior plain-agent **85/100 (B)** at `25a8f63` remains historical.
- **Remediation status:** round-3 fixes and the final review append are committed in this frozen tree: stale current-state docs corrected, A/B/harness raw artifacts preserved under `evidence/live/artifacts/` (194 files, manifest/sha256, secret scan clean; limits recorded), final release archive built from this frozen commit tree with external sidecar `D:/Github/skills-2026-12-23.zip.sha256`, activeContext/SESSION pointers and stale-claim checks updated. Next step is a new external fresh-context rating; no A claim is made.
