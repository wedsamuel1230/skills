# Verify review — 2026-12-22 mega-improvement

**Reviewed commit:** `4ba6979b2356168f28edeb144f0bfadad831767a` (HEAD)
**Parent:** `f0373f8955124d9a959226634dff9cca74a1523d`
**Reviewer:** fresh-context Verify reviewer (no authoring context; no source files modified)
**Date:** 2026-12-22

**Verdict:** **blocked** — real defects found (F1–F6 below), plus the expected T10 closure artifacts are still pending.

## Method and commands run

All commands ran on Windows 10/11 (x64), Python 3.13.3, GNU bash 5.3.0, pwsh 7, repo working tree at `D:/Github/skills`. All installer/payload tests used `tempfile` directories; no real home target was written.

### Required gates

| Command | Result |
|---|---|
| `python scripts/verify.py --check installer` | **35 passed, 0 failed** (exit 0) |
| `python scripts/verify.py --check verification` | **34 passed, 0 failed** (exit 0) |
| `python scripts/verify.py --check ci` | **14 passed, 0 failed** (exit 0) |
| `python scripts/verify.py --check supply-chain` | **18 passed, 0 failed** (exit 0) |
| `python scripts/verify.py --check bundle` | **21 passed, 0 failed** (exit 0) |
| `python scripts/verify.py --check context` | **10 passed, 0 failed** (exit 0) |
| `python scripts/verify.py --check mechanisms` | **25 passed, 0 failed** (exit 0) |
| `python scripts/verify.py --check docs` | **58 passed, 0 failed** (exit 0) |
| `python scripts/verify.py --check closure` | **3 passed, 7 failed** (exit 1; expected pre-T10 closure state — see T10 pending) |
| `python scripts/verify.py` (default) | **220 passed, 18 failed** (exit 1; 7 closure failures + 11 pending feature gates) |
| `python scripts/eval_skills.py --static` | **66/66 checks passed, 0 failed** (exit 0) |
| `python scripts/eval_skills.py --outcome` | **5 passed, 0 failed, 0 pending** (exit 0) |
| `python scripts/sync-skills.py --check` | exit 0: `OK: 17 bundled skills, 2 sources, 17 description overrides, 0 pending pin(s); lockfile bodies and descriptions match` |
| `python scripts/validate_memory_bank.py .` | **39 passed, 0 failed** (exit 0) |
| `python scripts/verify_feature.py 2026-12-22-mega-improvement` | **11 FAIL pending (fail-closed)**, exit 1 — T10 expected |

### Edge-case and wrapper checks

- Temp-home `install.py --target all --home ".../home dir"` (cwd `.../project dir`): exit 0.
  - omp: 17 skills / 10 commands; claude: 17 / 10; codex: 27 skill folders; antigravity: 27; project: 27 / 10 raw commands; `writing-plans` not installed.
- `install.py --target all --dry-run`: exit 0, destination not created, 90 stdout lines (with spaces in path).
- Paths with spaces: `--dest`, `--commands`, `--payload`, `--home` all succeeded.
- No-clobber without `--force`:
  - Target skill/command sentinel preserved; 27 `skip existing` lines.
  - **Top-level `--commands DIR` did not preserve an existing `pipeline.md` sentinel (`preserved False`) — F1.**
- `--force` guard direct test: refused removal of outside dir, root itself, and home; removed legitimate direct child; outside sentinel intact.
- Payload consumer into temp path with spaces: install exit 0; `validate_memory_bank.py` **8 passed, 0 failed**; payload `eval_skills.py --static` **48/48 passed**; payload `--outcome` **5 passed, 0 failed, 0 pending**; sample `features.json` gate `PASS D1 demo`.
- PowerShell wrapper smoke (`pwsh -NoProfile -File install.ps1 --target omp --home <temp with space>`): exit 0, 17 skills, 10 commands.
- Bash wrappers:
  - `bash -n` OK for `install.sh`, `scripts/verify.sh`, `scripts/verify-feature.sh`, `scripts/eval-skills.sh`, `evals/eval-behaviour.sh`.
  - `bash install.sh --target omp --dry-run`: exit 0, 18 lines, no write.
  - `bash install.sh --target omp`: exit 0, 17 skills, 10 commands.
  - `bash scripts/verify.sh --check docs`: exit 0, 58 passed, 0 failed.
  - `bash scripts/verify-feature.sh 2026-12-22-mega-improvement`: exit 1, first line `FAIL F1 pending (fail-closed)`.
  - `bash scripts/eval-skills.sh --static`: exit 0, 66/66.
  - `bash evals/eval-behaviour.sh`: exit 3 parked (`omp` absent), as documented.
- `python -m py_compile install.py scripts/verify.py scripts/verify_feature.py scripts/validate_memory_bank.py scripts/eval_skills.py scripts/sync-skills.py scripts/new_verification_skill.py`: exit 0.
- AST import scan of `install.py` and all `scripts/*.py`: **no non-stdlib imports**.
- `git diff f0373f8..HEAD -- '*/SKILL.md'`: only frontmatter `description:` lines changed for the 17 bundled skills; `optional/writing-plans/SKILL.md` is a 100% move (identical). No bundled skill body references `superpowers:`.
- Supply chain / workflow inspection:
  - `sources.json`: both sources pinned to 40-hex SHAs (Matt `6634aff3416b6cd9cc6ac825ab68349096ff35eb`; hook `7c437cee9a6ece5b0a745d777260439018b87ee9`), no `obra/superpowers`.
  - `sources.lock.json`: 17 skill entries, tree/body hashes present, 0 pending pins; `sync-skills.py --check` passes.
  - `sync-skills.py` rejects symlinks/junctions (`is_link_like`, `follow_symlinks=False`, explicit `SyncError`).
  - `sync-skills.yml` opens a PR via `gh pr create` and pushes only a branch; no direct `main` push; permissions scoped.
  - Per-skill `LICENSE` present for all 17; `agents/openai.yaml` present for all 17 (including new `memory-bank-management/agents/openai.yaml`).
  - No `npx`/`skills.sh`/network skill-script execution found in installer or scripts; only documentation/compliance patterns mention them.
- Markdown relative-link check over primary docs: **0 broken relative markdown links**.
- `RATING.md` verifier checks pass for criteria table sum/score and gap numbering, but manual arithmetic found F5 below.

## Two-axis review

### Axis 1 — Standards

Confirmed strengths:

- New Python scripts use only the standard library (AST-verified); `tempfile` is used for temp dirs and no `/tmp` assumptions are present in `install.py` or `scripts/`.
- Snapshot body preservation is clean: only frontmatter `description:` lines differ, driven by `overrides/descriptions.json`; optional `writing-plans` is an unmodified move.
- Fail-closed behavior is real: `verify_feature.py` fails on pending, missing, blank, malformed, missing fields and non-zero checks; `verify.py` categories fail loudly; the pending features gate exits 1.
- Supply-chain controls are present and coherent: full SHA pins, lockfile hashes, symlink/junction rejection, reviewed-PR sync workflow, per-skill licences, copy-only installer, no skill-provided script execution.
- Pipeline mechanisms requested by ADR 0007 are present in `RULES.md`, `AGENTS.md`, `templates/AGENTS.md`, `PIPELINE.md`, commands, `templates/verify-app.md` and `new_verification_skill.py`; the Learn ladder, prune/staleness, playbook-to-todo skip format and fresh-context/exact-commit Verify requirement are all documented and mechanically checked.
- Docs update is broadly aligned: README, MANIFEST, NOTICE, HANDOVER, RATING-EVIDENCE, techContext, systemPatterns, ADR index and `pages/skills-pipeline.html` carry the 2026-12-22 date and 17-skill count; `README.payload.md` accurately describes the payload limitation (no repo-wide sensor).

Standards findings:

- **F1 (P1) `--commands` clobbers consumer files without `--force`.** `install.py:544-552` copies commands with unconditional `shutil.copy2` when `--commands DIR` is supplied. This directly violates the spec edge case “Existing files not clobbered without `--force`” and the installer's own no-clobber token contract. The target-skill/command and payload paths do preserve files; only top-level `--commands` is inconsistent.
- **F2 (P1) Shell wrappers require Bash 4 syntax and fail on stock macOS Bash 3.2.** `install.sh:22`, `scripts/verify.sh:16` and `scripts/verify-feature.sh:16` use `${path,,}` lowercase expansion, which is Bash 4+ only. Stock macOS `/bin/bash` is 3.2 (`#!/usr/bin/env bash` resolves there unless a newer Bash is installed), producing `bad substitution` and breaking the claimed macOS installer/wrapper path. The macOS CI smoke step runs `./install.sh`, so this is material to R1/R2/R3.
- **F3 (P2) Runtime-probe contract is not consistently implemented.** `scripts/eval-skills.sh:9-16` probes with `command -v` then executes candidates without the WindowsApps Store-alias rejection, without `PYLAUNCHER_ALLOW_INSTALL=0`, and without a timeout; `scripts/verify.sh:10-25` and `scripts/verify-feature.sh:10-25` set the env guard and skip WindowsApps but also have no timeout and do not try the documented `uv` fallback despite telling the user “or use uv”. ADR 0004 requires execution probes with timeout, Store-alias avoidance and the documented runtime order. `install.sh` already demonstrates the missing guard; reuse a shared probe implementation across wrappers.
- **F4 (P2) Stale core memory-bank state contradicts the shipped kit.** `memory-bank/projectbrief.md:9-11,24` still says the platform is only omp/Claude/project, “one bash install script”, `uv` dependency for memory-bank scripts, and “18 core and dependency skill folders”; `memory-bank/master-plan.md:5,8,13-16` still records 18 skills, old 47/47/73 rating state and old upcoming work. These are `[ALWAYS]` files, not historical plan artifacts, and they contradict the 17-skill/stdlib/cross-platform state. The docs checks do not cover these files.
- **F5 (P3) RATING arithmetic still has an error.** `RATING.md:21` says “The spread is 7 points” for scores `68, 70, 71, 72, 73, 75, 76`; max−min = **8**, not 7. The verifier checks the criteria table arithmetic and gap numbering, so this line escapes the gate. R10 claimed rating arithmetic alignment.
- **F6 (P2) Verification-skill generator can emit malformed YAML without failing.** `scripts/new_verification_skill.py:96-103` substitutes the raw `app` argument into the template's double-quoted YAML `description:`. `demo "quoted` exits 0 and writes a nested-quote description line; `A\nB` exits 0 and splits the frontmatter line. The generated `SKILL.md` is not valid frontmatter for valid-but-unusual app names. Escape/JSON-quote the display text or restrict/validate app characters before substitution, and add an outcome case.

### Axis 2 — Spec acceptance audit

| Requirement | Status | Evidence / notes |
|---|---|---|
| R1 Cross-platform installer | **fail** | Local temp-home all-target test passes; flags, spaces, dry-run, no-clobber for targets/payload, force guard, payload, PowerShell and bash smoke pass. F1 `--commands` clobber, F2 macOS Bash 3.2 wrapper break, F3 probe inconsistency. AWS-style remote all-OS CI run not available locally. |
| R2 Portable verification | **fail** | `verify.py` categories, `verify_feature.py` fail-closed behavior, `validate_memory_bank.py` stdlib checks and payload validation pass (34/0, 39/0, 5/0). F2/F3 affect the `.sh` wrappers on stock macOS/Windows Store environments; remote all-OS execution not run. |
| R3 CI matrix and pinning | **blocked** | Static checks pass (14/0): ubuntu/macos/windows matrix, checkout/setup-uv full SHAs, all action refs pinned, installer smoke + normalized parity steps, push/PR triggers. Actual remote CI run on all 3 OSes is not performed (and would expose F2 on macOS Bash 3.2). |
| R4 Supply chain | **pass (static)** | Pinned sources/lock (17 entries, 0 pending), `sync-skills.py --check` OK, symlink/junction rejection, reviewed PR workflow with branch-only push, 17 LICENSE + 17 `agents/openai.yaml`, copy-only warning. Remote sync/PR execution not performed. |
| R5 Evals | **pass** | Static 66/66 and outcome 5/0/0; cases cover all 17 skills with English positive, near-miss negative, Cantonese/mixed, train and held-out splits; 60/40 ratios; results file records static/outcome runs and parks live 3-trial run. |
| R6 Description overrides | **pass** | JSON covers exactly 17; static parity 17/17; total 4543 ≤ 5000; all 17 SKILL.md descriptions match overrides; git diff verifies bodies unchanged; NOTICE documents adaptation. |
| R7 Drop writing-plans | **pass** | `optional/writing-plans/SKILL.md` identical move, no root folder, count 17 everywhere checked, no bundled `superpowers:` reference, manifests/installer/evals aligned. |
| R8 Context layer | **pass** | `RULES.md`, slim `AGENTS.md`, `templates/AGENTS.md`, all targets + `/setup` documented; context checks 10/0. F4 stale `projectbrief`/`master-plan` remains under R10/closure quality. |
| R9 Mechanisms | **pass (with F6 edge defect)** | Mechanisms checks 25/0; generator/template create Launch/Doctor/Drive/Evidence/Cleanup and scripted vs human/hardware sections; Learn ladder, prune/staleness, Decision/Rejected/Why, playbook-to-todo and fresh-context exact-commit review are documented and tested. Generator fails to safely escape unusual app names (F6). |
| R10 Release/docs | **fail** | Docs checks 58/0 pass, dates/counts/CHANGELOG 0.3.0/plugin 0.3.0 aligned; however F4 stale `[ALWAYS]` bank docs still state 18 skills/bash/uv and F5 RATING spread arithmetic is wrong (7 vs 8). |
| R11 Verify/Learn closure | **blocked-on-T10** | Expected pre-T10: verification.md pending, convergence.md absent, features F1–F11 passes=false (11 fail-closed pending), SESSION/logs missing, fresh plain-agent rating pending, release zip/`unzip -t` not built. Not counted as defects beyond T10 pending. |

### Parked / non-goal items (not defects)

- Live paid 3-trial trigger eval was not run and is marked parked in `results-2026-12-22.md`; permitted by spec non-goals.
- Live Codex/AntiGravity runtime behavior is not claimed and remains parked.
- No remote push or remote CI execution was performed; Wed confirmation is required.
- No new plain-agent rating is claimed; `RATING.md` note is honest.

## T10 pending — expected closure artifacts (not findings)

1. `memory-bank/plans/2026-12-22-mega-improvement/convergence.md` missing / no `Status: converged`.
2. `verification.md` still `Status: pending`, has pending rows and unchecked acceptance checkboxes; no recorded command evidence per R1–R11.
3. `features.json` F1–F11 all `passes: false`; `verify_feature.py` correctly fails closed (11 pending).
4. `memory-bank/SESSION.md` has no 2026-12-22 entry with a `Verified` command/result; `memory-bank/logs/2026-12-22.md` missing.
5. `memory-bank/activeContext.md` is stale (describes the prior A-grade hardening, 57/57 checks and only omp/Claude/project targets); update as part of T10.
6. No fresh plain-agent rating updated in `RATING.md` / `RATING-EVIDENCE.md` (explicitly pending, not falsely claimed).
7. Release zip not rebuilt in parent directory and no `unzip -t` integrity evidence recorded.
8. Remote CI matrix green run and any remote push/PR confirmation are pending; `sync-skills.yml` and `verify.yml` are statically verified only.

## Findings summary

| ID | Severity | File:line | Issue | Fix |
|---|---|---|---|---|
| F1 | P1 | `install.py:544-552` | Top-level `--commands DIR` unconditionally overwrites existing command files; no `--force` guard or `skip existing`. Reproduced: existing `pipeline.md` sentinel preserved = False after exit 0. | Route `--commands` through a force-aware copy helper that prints `skip existing` and preserves files without `--force`; add regression check in `verify.py --check installer`. |
| F2 | P1 | `install.sh:22`, `scripts/verify.sh:16`, `scripts/verify-feature.sh:16` | `${path,,}` is Bash 4+ only; stock macOS Bash 3.2 fails with bad substitution, breaking macOS installer/wrapper support (macOS CI smoke runs `./install.sh`). | Replace with Bash-3.2/POSIX-safe lowercase matching (e.g. `tr` or explicit case patterns) and test under Bash 3.2; keep LF `.gitattributes` policy. |
| F3 | P2 | `scripts/eval-skills.sh:9-16`, `scripts/verify.sh:10-25`, `scripts/verify-feature.sh:10-25` | Wrapper runtime probes diverge from ADR 0004: `eval-skills.sh` lacks WindowsApps Store skip, `PYLAUNCHER_ALLOW_INSTALL=0` and timeout; verify wrappers lack timeout and `uv` fallback despite error guidance. | Factor one cross-platform probe helper with Store skip, non-interactive env, bounded timeout and consistent documented runtime order; use it in all wrappers. |
| F4 | P2 | `memory-bank/projectbrief.md:9-11,24`, `memory-bank/master-plan.md:5,8,13-16` | Always-on bank files still state 18 skills, bash-only install, `uv` dependency and old targets/milestones, contradicting shipped 17-skill stdlib/cross-platform state. | Refresh current-state text to 17 skills/stdlib/cross-platform and current milestones, or mark old baseline explicitly stale/historical; include these core files in docs review. |
| F5 | P3 | `RATING.md:21` | “The spread is 7 points” for scores 68–76; actual max−min is 8. Verifier checks criteria arithmetic/gaps but not this sentence. | Change to 8 points, or state the intended metric explicitly; add a check if this arithmetic is part of R10. |
| F6 | P2 | `scripts/new_verification_skill.py:96-103` | Raw `app` substituted into double-quoted YAML `description:`; `demo "quoted` and `A\nB` exit 0 and write malformed frontmatter. | Validate/reject control characters and escape app for YAML (JSON-encode the description or use a safe display string); add an outcome case for quoting/newlines. |

## Final verdict

**blocked** — fix F1–F6 (at minimum F1/F2 P1 defects before claiming cross-platform/no-clobber correctness), then complete the T10 closure artifacts (convergence, verification evidence, SESSION/logs, activeContext, fresh rating, release zip + `unzip -t`) and rerun the gates.

## Re-review after fixes

**Re-reviewed commit:** `54d2de159b827f96804e5b838ed46602cf5e3736` (parent `4ba6979b2356168f28edeb144f0bfadad831767a`)
**Date:** 2026-12-23
**Scope:** F1–F6 resolution plus regression checks. No code edited by reviewer.

### Commands run and outputs

| Command | Result |
|---|---|
| `python scripts/verify.py --check installer` | **37 passed, 0 failed** (exit 0; includes new `--commands` no-clobber/force checks) |
| `python scripts/verify.py --check verification` | **38 passed, 0 failed** (exit 0; includes shared helper and Bash-4 syntax checks) |
| `python scripts/verify.py --check ci` | **14 passed, 0 failed** (exit 0) |
| `python scripts/verify.py --check supply-chain` | **18 passed, 0 failed** (exit 0) |
| `python scripts/verify.py --check bundle` | **21 passed, 0 failed** (exit 0) |
| `python scripts/verify.py --check context` | **10 passed, 0 failed** (exit 0) |
| `python scripts/verify.py --check mechanisms` | **25 passed, 0 failed** (exit 0) |
| `python scripts/verify.py --check docs` | **58 passed, 0 failed** (exit 0) |
| `python scripts/verify.py --check closure` | **3 passed, 7 failed** (exit 1; expected pre-T10 closure state) |
| `python scripts/verify.py` (default) | **226 passed, 18 failed** (exit 1; 7 closure + 11 pending feature gates, expected pre-T10) |
| `python scripts/eval_skills.py --static` | **66/66 checks passed, 0 failed** (exit 0) |
| `python scripts/eval_skills.py --outcome` | **7 passed, 0 failed, 0 pending** (exit 0) |
| `python scripts/sync-skills.py --check` | exit 0: `OK: 17 bundled skills, 2 sources, 17 description overrides, 0 pending pin(s); lockfile bodies and descriptions match` |
| `python scripts/validate_memory_bank.py .` | **40 passed, 0 failed** (exit 0; includes `review.md`) |
| `python scripts/verify_feature.py 2026-12-22-mega-improvement` | 11 pending, fail-closed, exit 1 (T10 expected) |
| `bash -n` on `install.sh`, `scripts/find_python.sh`, `scripts/verify.sh`, `scripts/verify-feature.sh`, `scripts/eval-skills.sh`, `evals/eval-behaviour.sh` | all **OK** |
| `python -m py_compile` on `install.py`, `scripts/verify.py`, `scripts/verify_feature.py`, `scripts/validate_memory_bank.py`, `scripts/eval_skills.py`, `scripts/sync-skills.py`, `scripts/new_verification_skill.py` | **OK** (exit 0) |
| Bash-4 case-modification scan (`${x,,}`, `mapfile`, `readarray`, `declare -A`, `local -A`) over wrappers/helper | **none found** |
| Helper introspection: source `scripts/find_python.sh`; `find_python` | succeeded, `PYTHON_CMD=(python3)`, exit 0 |

### Quick per-finding tests

- **F1:** explicit `install.py --commands ...` test: without `--force` return 0, existing `pipeline.md` preserved, `skip existing` count 1; with `--force` return 0, file replaced with repository command content. Full no-clobber/force regression pair is now in `verify.py` (installer 37/0).
- **F2:** wrapper smoke: `bash install.sh --target omp --dry-run` exit 0; `bash scripts/verify.sh --check docs` exit 0 (`58 passed`); `bash scripts/verify-feature.sh 2026-12-22-mega-improvement` exit 1 (`F1 pending` fail-closed); `bash scripts/eval-skills.sh --static` exit 0 (`66/66`). No Bash 4-only expansions remain; actual Bash 3.2 runtime was not available on this host, so this is syntax/inspection verified plus bash -n.
- **F3:** shared `scripts/find_python.sh` is sourced by `install.sh`, `scripts/verify.sh`, `scripts/verify-feature.sh` and `scripts/eval-skills.sh`; it contains WindowsApps Store-alias skip, `PYLAUNCHER_ALLOW_INSTALL=0`, `PIP_NO_INPUT=1`, bounded timeout loop (`kill`/`wait`/`sleep`), and `uv run --no-project python` fallback. Verification checks pass (38/0).
- **F4:** `memory-bank/projectbrief.md` and `master-plan.md` now reflect 17 bundled skills, Windows/macOS/Linux, stdlib Python >=3.9, copy-only/no `uv` requirement, and current T10 pending state; stale `18 skills` / bash-only / `uv` dependency statements are gone.
- **F5:** `RATING.md:21` now reads `The spread is 8 points (76 - 68).`; arithmetic matches 68–76.
- **F6:** direct generator test: `demo "quoted` exits 0; description is a JSON double-quoted scalar (escaped quote, decodes to value containing `demo "quoted`). `A\nB` exits 2 with control-character error and creates no `SKILL.md` in a fresh temp root. `--outcome` now has 7 cases including `new-verification-skill-quoted-app` and `new-verification-skill-newline-app` (7/0/0); results file updated to 7.

### Per-finding status

| ID | Status | Evidence |
|---|---|---|
| F1 | **closed** | `install.py` now uses `copy_command_file` for `--commands`; preserves existing files without `--force` and replaces with `--force`; installer checks pass 37/0. |
| F2 | **closed** | Bash-4 `${path,,}` removed; wrappers source Bash-3.2-safe `scripts/find_python.sh`; bash -n and wrapper smoke pass. Actual Bash 3.2 not installed locally, but no Bash-4-only constructs remain in wrappers/helper. |
| F3 | **closed** | Shared helper implements Store skip, env guards, timeout, and `uv` fallback; all four wrappers source it; verification 38/0. |
| F4 | **closed** | `projectbrief.md` / `master-plan.md` refreshed to current 17-skill stdlib cross-platform state and T10 pending list. |
| F5 | **closed** | `RATING.md` spread corrected to `8 points (76 - 68)`. |
| F6 | **closed** | Generator JSON-encodes YAML description and rejects control/newline app names; outcome coverage expanded to 7 cases and passes 7/0/0; direct tests confirm. |

### New finding from regression testing

**F7 (P1) — Payload omits shared `scripts/find_python.sh`, breaking payload compatibility wrappers.**
- **Files/lines:** `install.py:47-54` (`PAYLOAD_SCRIPTS` excludes `find_python.sh`), `scripts/verify-feature.sh:6-8` and `scripts/eval-skills.sh:5-6` (source `find_python.sh`), `scripts/verify.py:727-735` (payload check does not require the helper or execute payload wrappers).
- **Reproduction:** fresh `install.py --target omp --payload <temp>/consumer payload --home <temp>/home` exits 0, copies `eval-skills.sh`, `verify-feature.sh`, etc., but no `scripts/find_python.sh` (`finder present? False`). Running payload `scripts/verify-feature.sh 2026-12-22-mega-improvement` exits 1 with `error: missing .../scripts/find_python.sh`; payload `scripts/eval-skills.sh` exits 127 with `line 6: .../scripts/find_python.sh: No such file or directory`. `evals/eval-behaviour.sh` also delegates to `eval-skills.sh` and is affected.
- **Fix:** add `"find_python.sh"` to `PAYLOAD_SCRIPTS`, require it in `verify.py` payload checks, and execute at least one payload wrapper in the payload-consumer regression test (or copy helper from a shared list).

### Updated verdict

**blocked** — F1–F6 are closed and verified, but new regression **F7 (P1)** breaks shipped payload wrapper scripts; fix F7 and add payload-wrapper regression coverage before claiming closure. T10 closure artifacts (convergence, verification evidence, SESSION/logs, activeContext, fresh rating, release zip + `unzip -t`, remote CI/push confirmation) remain expected pending work.

## F7 fix verification

**Reviewed commit:** `808584204b8bc660d87f5ee1ff654fb31cc8dc02` (parent `54d2de159b827f96804e5b838ed46602cf5e3736`)
**Date:** 2026-12-23
**Scope:** F7 payload helper fix and regression checks. No code edited by reviewer.

### Change inspected

- `install.py`: `PAYLOAD_SCRIPTS` now includes `"find_python.sh"`.
- `scripts/verify.py`: payload checks now require `scripts/find_python.sh` and all wrappers, check payload README wrapper documentation, and execute payload `verify-feature.sh` and `eval-skills.sh --static` in the consumer directory.
- Other code changes: none beyond the reviewed payload/verification checks.

### Commands and outputs

| Command | Result |
|---|---|
| `python scripts/verify.py --check installer` | **42 passed, 0 failed** (exit 0; includes payload helper and wrapper smoke checks) |
| `python scripts/verify.py --check verification` | **38 passed, 0 failed** (exit 0) |
| `python scripts/eval_skills.py --static` | **66/66 passed, 0 failed** (exit 0) |
| `python scripts/eval_skills.py --outcome` | **7 passed, 0 failed, 0 pending** (exit 0) |
| `python scripts/sync-skills.py --check` | exit 0: `OK: 17 bundled skills, 2 sources, 17 description overrides, 0 pending pin(s); lockfile bodies and descriptions match` |
| `python scripts/validate_memory_bank.py .` | **40 passed, 0 failed** (exit 0) |
| `python scripts/verify.py` (default) | **231 passed, 18 failed** (exit 1; 7 closure + 11 pending feature gates, expected pre-T10) |
| `bash -n` on `install.sh`, `scripts/find_python.sh`, `scripts/verify.sh`, `scripts/verify-feature.sh`, `scripts/eval-skills.sh`, `evals/eval-behaviour.sh` | all **OK** |
| `python -m py_compile` on all changed/related Python scripts | **OK** |
| Explicit payload smoke (`install.py --target omp --payload <temp> --home <temp>`) | install rc 0; `finder present True`; payload scripts include `find_python.sh`; payload `verify-feature.sh` rc 0 (`feature: demo`); payload `eval-skills.sh --static` rc 0 (`48/48 checks passed`); payload `eval-behaviour.sh` rc 3 parked (`omp` absent, expected) |

### Status

- **F7:** **closed** — payload now ships `scripts/find_python.sh`; both affected payload wrappers run successfully in a fresh consumer directory; regression checks cover helper presence and wrapper execution.
- **F1–F6:** remain **closed** (no regression observed; installer 42/0, verification 38/0, eval/outcome 7/0/0).
- **New findings:** none.

### Verdict

**ready for T10 closure** — all F1–F7 findings are closed with no open defects. T10 closure artifacts (convergence, verification evidence/status flips, SESSION/logs, activeContext, fresh plain-agent rating, rebuilt release zip + `unzip -t`, remote CI/push confirmation) remain expected pending work and are not findings.
