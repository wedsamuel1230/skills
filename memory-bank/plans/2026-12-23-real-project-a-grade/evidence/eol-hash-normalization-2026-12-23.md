# EOL/hash normalization — 2026-12-23

**Scope:** `D:/Github/skills` only. No Ledgerly edits, no commit/push. Raw rater reports,
`evidence/kit-review-fresh.md` reviewer appends, and binary `.gz` files were not edited.

## Finding

`.gitattributes` normalizes text to LF (except `*.ps1` CRLF), but the worktree contained
65 text files with CRLF (64 pure CRLF + 2 mixed: `artifacts/sanity-seed-ref.txt` and
`artifacts/task2-reference.diff`). Hashes/sizes in manifests, reports and `scripts/verify.py`
had been recorded from those CRLF worktree bytes, while committed blobs and a fresh
checkout/archive contain LF. Fresh clone/archive therefore failed `verify.py --check docs`.

## Normalization

Converted literal `CRLF` to `LF` in all 65 text files (no binary/NUL files; escaped `\r\n`
inside JSON strings untouched). Kept `install.ps1` CRLF per `.gitattributes` policy. No `.gz`
files changed.

- `evidence/implement-spec/results/`: 8 files.
- `evidence/live/artifacts/`: 33 files (1 `harness/install-p1.log`, 24 run
  `grade_existing.err`/`grade_hidden.err`, 6 kit `install.log`, `sanity-seed-ref.txt`,
  `task2-reference.diff`).
- `evidence/live/skill-following/`: 10 files (`results.json`, 6 `grade.json`, 3 `install.log`).
- `evidence/live/skill-following-2/`: 10 files (same shape).
- `evidence/e2e/`: 4 files (`FEATURE_REQUEST.md`, `tickets.md`, `verification.md`,
  `build-2026-12-23.md`).

## Re-hashed LF artifacts

- `evidence/implement-spec/MANIFEST.md`: 37 rows / 668,375 B (was 668,641 B), sha256
  `9c2bee77d73052d3a1b112b313ce769a9a5738b640fc2223720ef06b76313b2b` (was `d4ca3c9c...`);
  directory 38 files / 678,598 B (was 678,864 B). Report
  `evidence/implement-spec-2026-12-23.md` 14,624 B sha256
  `cc3e790dece20f9a51fe1345eadca8957947178e16f4e596c8bdb3ca43c1d3a2` (was `e68cd747...`).
- `evidence/live/artifacts/MANIFEST.md`: 193 rows with 33 updated sha256/byte rows; 194 files,
  50,043 B, sha256 `8335ea2b606271ad7f440746e695153dd3089ac6375d38d1dbd370f7ac597afb`
  (was `dba1a591...`).
- `evidence/live/skill-following/results.json`: sha256
  `d129aaa40c71cbcae4a2d1c6d856c44fda6790a2e34fec87755e5dd9d52491f1` (was `4222189e...`);
  directory 89 files / 1,449,381 B (was 1,449,941 B). Report `skill-following-ab-2026-12-23.md`
  sha256 `962bc29ccdf465cf41984d4faf1c980fe2643c6910a55cdb50e3b64b441c3897` (was `6c53253c...`).
- `evidence/live/skill-following-2/results.json`: sha256
  `d845920629e18b0e0870fd4fe5026275c90a373b86d09e6fd0bf76625d1d2324` (was `9ef0e8a1...`);
  directory 89 files / 1,122,448 B (was 1,123,209 B). Report
  `skill-following-ab-2-2026-12-23.md` sha256
  `91bc0fc0d73330c1eaeb352c8aa2c95ee6f6da3aa1a557dd2f697d21313d2307` (was `566ecb60...`).

Updated `scripts/verify.py` constants/messages and 25 current docs/evidence references
(README/HANDOVER/RATING*/docs histories/evals README/SESSION/log/plan/tickets/risks/
verification/activeContext/projectbrief/master-plan/pages/evidence notes/kit-fixes). Old
values remain only in unedited raw rater reports and reviewer appends.

## Verification

- `PYTHONDONTWRITEBYTECODE=1 python scripts/verify.py` -> **378 passed, 0 failed**.
- `--check docs` -> **131 passed, 0 failed**; closure **14/0**; context **14/0**;
  mechanisms **41/0**; installer **54/0**; feature F1-F11 **11 PASS**.
- `eval_skills.py --static` -> **66/66**; `--outcome` -> **7 passed, 0 failed, 0 pending**;
  `sync-skills.py --check` -> OK (17 skills/2 sources/17 overrides/0 pending pins);
  `validate_memory_bank.py .` -> **148 passed, 0 failed**; `bash -n` wrappers OK;
  `py_compile` OK; no caches left.

## Fresh-clone / archive simulation

Temp copy of the worktree (excluding `.git`/`__pycache__`) committed with a temp user:

- Temp committed tree `verify.py --check docs` -> **131 passed, 0 failed**.
- Fresh `git clone` -> only 1 CRLF file (`install.ps1`), 0 mixed; `--check docs` ->
  **131/0**; full `verify.py` -> **378/0**.
- `git archive HEAD | tar -x` extract -> `--check docs` -> **131/0**.
- Key hashes/sizes matched across repo, clone and archive
  (`implement-spec/MANIFEST.md` 10,223 B, `artifacts/MANIFEST.md` 50,043 B,
  `skill-following/results.json` 5,730 B, `skill-following-2/results.json` 8,444 B,
  `scripts/verify.py` 201,334 B).

## Limits

- Raw rater reports/reviewer appends retain their historical recorded CRLF-era values by
  design; binary `.gz` files were not modified or recompressed; `install.ps1` remains CRLF
  per policy.
- Simulation used a local temp git repo/clone/archive; no remote push, commit or Ledgerly
  changes were performed.
