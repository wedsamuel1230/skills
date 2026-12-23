# External final-verdict-6 fresh-context rating prompt — 2026-12-23

Captured verbatim from the user message in the `external-rater-11` session (`history://external-rater-11`, 1 turn, 144 records, 2026-12-23 16:36–16:48).

```text
You are an independent external AI evaluator with no prior context on this repository (a completely new context agent; you did not build or review any of these changes). Date: 2026-12-23. Evaluate the frozen snapshot at `D:/Github/skills` commit `ca02cf9209097beda0d08ddb42d4dd7b6764f48a` (commit AB; verify `git rev-parse HEAD` matches; report if not), Ledgerly at `D:/Github/skills-e2e-project-2026-12-23` commit `49c3cc0e887b6f1645d3e624f6ae221c31c6cede`, and release archive `D:/Github/skills-2026-12-23.zip` + external sidecar `D:/Github/skills-2026-12-23.zip.sha256` (built from AB; verify SHA-256, unzip -t, testzip, entries/files, 19 SKILL.md, byte parity vs AB git archive export, internal docs truthful). Do NOT edit any code, docs, skills, project, or archive files; do NOT push; do NOT run paid/live model calls (`eval_skills.py --live`); inspect recorded live artifacts/raw JSONL. You may write ONLY `D:/Github/skills/memory-bank/plans/2026-12-23-real-project-a-grade/evidence/rater/raw-report-2026-12-23-final-verdict-6.md` (create dir; no commit). Use temp dirs for installer/payload checks; never write real home/root or modify Ledgerly/kit.

Independence rule: form and write your own independent scores from the actual tree, evidence, and commands you inspect BEFORE reading `RATING.md`, `RATING-EVIDENCE.md`, `docs/rating-history.md`, or any previously recorded rating/score values/raw reports. Some plan/evidence files may mention prior ratings; ignore all prior numeric scores/grades until after your independent table is written, then you may compare. Do not assume any target grade; do not adjust scores to match prior ratings.

Rubric (8 weighted criteria):
1. Workflow architecture and artifact model — 15
2. Install and distribution — 15
3. Verification and evidence integrity — 20
4. Skill quality and provenance — 15
5. Context economy — 10
6. Continuity and memory bank — 10
7. Documentation honesty and maintainability — 10
8. Eval realism — 5
Score each criterion 0–weight, total /100. Letter grade: 90–100 A (95+ exceptional/S-level only if unusually strong), 80–89 B, 70–79 C, <70 D. Give confidence and deciding criterion. Be adversarial and honest; do not inflate. Explicit parked/unverified items allowed if honestly labelled; deduct when evidence insufficient for claimed standard or claims false. Findings/risks severity.

Inspect actual files/run commands yourself (record exact results):
- Kit: `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py`; `scripts/verify.py --check docs`; `scripts/verify.py --check installer`; `scripts/verify.py --check real-project`; `scripts/verify_feature.py 2026-12-23-real-project-a-grade`; `scripts/verify_feature.py 2026-12-22-mega-improvement`; `eval_skills.py --static`; `--outcome`; `sync-skills.py --check`; `validate_memory_bank.py .`; `bash -n` wrappers; `py_compile`; fresh clone docs check.
- Kit tree/docs: `RULES.md`, `AGENTS.md`, `PIPELINE.md`, playbooks, README/HANDOVER/MANIFEST/NOTICE/CHANGELOG, RATING/RATING-EVIDENCE/docs history, memory-bank/SESSION-INDEX/activeContext, `install.py` (destination + `--home` root guards), install scripts, `scripts/*`, `evals/*` raw JSONL and results, sources/provenance/lock, overrides, templates, workflows, plan/evidence for `2026-12-23-real-project-a-grade` incl features.json/review chain/archive docs, archive/sidecar.
- Installer/payload temp smokes: all targets (temp `--home`), payload temp project (17 skills, 10+10 commands, payload static 48/48, outcome 7/0/0, bank 8/0), standalone project (27 skill dirs + 10 commands), no-clobber/force/dry-run/spaces, dangerous `--dest/--commands/--payload` root/configured home/actual HOME/USERPROFILE refused before writes, `--home C:/` root refused before writes, valid subdirs allowed, no real home/root touched.
- Live artifacts recount: rerun 204/68 (203/204), DeepSeek real-menu 96/96, GLM-5.4 95/96, copilot 69/96 (27 token-cap failures), table parity, harness counts, A/B 12 runs 0 lift, skill-following #1/#2 with caveats, provenance 17/17 trees 16/17 bodies local fork, implement-spec temp, docs-trim, EOL/hash normalization, raw/table parity; check parked items.
- Ledgerly: 60 tests/check.py, node --check web/app.js, verify_feature memory-bank/plans/2026-12-23-csv-export 10 PASS, static 48/48, outcome 7/7/0, bank 31/0, pack parity 28/28 normalized/24/28 raw, recorded UI/manual parked.
- Audit false/stale claims, broken relative links, caches/strays, clean git status, reviewer/remediation chain. Check whether current plan is machine-gated (`features.json`) and `--home` guard works. Note if repo bloat/rating-loop artifacts/verify.py monolith/eval realism ceiling remain; weigh honestly.
Write raw-report-2026-12-23-final-verdict-6.md with rated SHAs, method/commands+outputs, independent criterion table with score/evidence, total/grade/confidence/deciding criterion, key findings/risks with severity, parked/unverified items, next actions, explicit statement scores formed before reading prior ratings. Report concise summary with final score/grade/findings. Do not modify existing files; do not commit.
```
