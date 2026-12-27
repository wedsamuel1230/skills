# Verification (traceability)

**Feature:** 2026-12-22 mega-improvement
**Date:** 2026-12-22
**Reviewed commit:** `808584204b8bc660d87f5ee1ff654fb31cc8dc02`
**Learn/Release commit:** `25a8f632ac3a956fc700ca063d3651b5c371be40` plus final Learn commit

"Done" is checkable here: every requirement maps to a ticket, a check and evidence.

## Traceability

| Req | Requirement | Ticket | Check / test | Evidence | Status |
|---|---|---|---|---|---|
| R1 | Cross-platform installer, canonical targets, flags, copy-only | T01 | `python scripts/verify.py --check installer`; temp `--home`; spaces smoke; wrappers | **42 passed, 0 failed** (exit 0). Includes installer smoke in temp home, 17 skills/commands per target, paths with spaces, `--commands` no-clobber and `--force`, force-removal guard, payload inclusion of `scripts/find_python.sh`, payload bank/feature/static/wrapper execution, `--payload --dry-run` no write. Temp-home `--target all --home ".../home dir"` exit 0; payload into spaced dir exit 0 with `find_python.sh` present; `bash -n` OK for all wrappers; `bash install.sh --target omp --dry-run` exit 0; `bash install.sh --target omp` exit 0 (17 skills, 10 commands); pwsh smoke exit 0; `py_compile` OK. Remote all-OS CI run parked (static-only). | pass (local/static) |
| R2 | Portable verification, fail-closed gates, `.sh` wrappers | T02 | `python scripts/verify.py --check verification`; `python scripts/verify_feature.py 2026-12-22-mega-improvement` | **38 passed, 0 failed** (exit 0): stdlib-only imports, no network, no fixed temp paths, validator accept/reject cases, `verify_feature` list/legacy/fail-closed (passes=false/missing/blank/malformed/non-zero) cases, shared probe helper and Bash-3.2-safe wrappers, wrapper exit-code parity. `bash -n` OK for `install.sh`, `scripts/find_python.sh`, `scripts/verify.sh`, `scripts/verify-feature.sh`, `scripts/eval-skills.sh`, `evals/eval-behaviour.sh`. `verify_feature.py` passes 11/11 after feature flips. | pass |
| R3 | CI matrix ubuntu/macos/windows, SHA-pinned actions, smoke + parity | T03 | `python scripts/verify.py --check ci` | **14 passed, 0 failed** (exit 0): ubuntu/macos/windows matrix, full-SHA pins for checkout `3d3c42e5aac5ba805825da76410c181273ba90b1` and setup-uv `36300bab3f61b84e19f32b6bd26b7897f3c7e951`, installer smoke + normalized tree-parity steps, push/PR triggers, sync workflow reviewed-PR only. | pass (static; remote CI run parked) |
| R4 | Pinned sources/lock, reviewed sync PR, symlink-safe, licenses, openai.yaml, copy-only warning | T04 | `python scripts/verify.py --check supply-chain`; `python scripts/sync-skills.py --check` | **18 passed, 0 failed** (exit 0). `sync-skills.py --check` exit 0: `OK: 17 bundled skills, 2 sources, 17 description overrides, 0 unresolved pin(s); lockfile bodies and descriptions match`. Review inspection: 40-hex SHAs (Matt `6634aff3416b6cd9cc6ac825ab68349096ff35eb`, hook `7c437cee9a6ece5b0a745d777260439018b87ee9`), 17 LICENSE + `agents/openai.yaml`, symlink/junction rejection, branch-only PR workflow. Remote sync execution parked. | pass (static) |
| R5 | Eval schema all 17 skills, negatives/Cantonese, outcome gates, 3-trial live | T05 | `python scripts/eval_skills.py --static`; `python scripts/eval_skills.py --outcome` | `--static`: **66/66 checks passed, 0 failed** (exit 0; coverage 17/17, yue/mixed prompts, 60/40 train/held-out split 47/31). `--outcome`: **7 passed, 0 failed, 0 undecided** (exit 0; includes fail-closed gate, passing list check, missing gate, generator sections/missing-app/quoted-app/newline-app). `bash scripts/eval-skills.sh --static` exit 0, 66/66. `bash evals/eval-behaviour.sh` exit 3 parked (`omp` absent). Live paid 3-trial run parked in `evals/results-2026-12-22.md`. | pass (live parked) |
| R6 | Description overrides, budget <=5,000, bodies unchanged, NOTICE | T06 | `python scripts/eval_skills.py --static` | `--static` **66/66** (exit 0): overrides cover exactly 17 skills, description contract + SKILL.md parity 17/17, total **4543 <= 5000**. Review diff confirmed only frontmatter `description:` lines changed; bodies unchanged; NOTICE documents adaptation. | pass |
| R7 | writing-plans optional, count 17, manifests updated | T07 | `python scripts/verify.py --check bundle`; `--static` | `bundle` **21 passed, 0 failed** (exit 0); `static` 66/66. `optional/writing-plans/SKILL.md` identical move, no root `writing-plans/`, 17 bundled skills across manifests/installer/evals/docs, no default `superpowers:*` reference. | pass |
| R8 | RULES.md, slim AGENTS.md/template, targets, `/setup` | T08 | `python scripts/verify.py --check context` | **10 passed, 0 failed** (exit 0): RULES pointer, slim AGENTS template (fast path/commands/boundaries/done), all targets documented, `/setup` in PIPELINE. Stale `projectbrief.md`/`master-plan.md` refreshed (review F4). | pass |
| R9 | Verify generator, Learn ladder, playbook-to-todo, fresh-context review | T08 | `python scripts/verify.py --check mechanisms`; `--outcome` | `mechanisms` **25 passed, 0 failed** (exit 0): Launch/Doctor/Drive/Evidence/Cleanup generator sections, scripted vs human/hardware evidence split, Learn ladder, prune/staleness, Decision/Rejected/Why, playbook-to-todo skip format, fresh-context reviewer against exact commit. `--outcome` 7/0/0 covers generator quoted/newline names (review F6). | pass |
| R10 | Docs/release aligned, dates 2026-12-22, counts 17, rating arithmetic, CHANGELOG 0.3.0, plugin 0.3.0 | T09 | `python scripts/verify.py --check docs` | **58 passed, 0 failed** (exit 0): dates/counts aligned across README, MANIFEST, NOTICE, RATING, RATING-EVIDENCE, HANDOVER, techContext, ADR index, page, payload README; CHANGELOG 0.3.0 and plugin 0.3.0; RATING spread corrected to 8 points (review F5); zero broken relative markdown links (review check). | pass |
| R11 | Verify/Learn closure artifacts and Learn completion: convergence, acceptance audit, SESSION/log, fresh rating file, final rating applied, release zip integrity | T10 | `python scripts/verify.py --check closure`; `python scripts/verify_feature.py 2026-12-22-mega-improvement`; full `python scripts/verify.py`; `unzip -t` and Python `zipfile.testzip` on `D:/Github/skills-2026-12-22.zip` | Standards review + acceptance audit recorded in `review.md` at `8085842` (F1-F7 closed). Fresh plain-agent re-rating at `25a8f632ac3a956fc700ca063d3651b5c371be40` recorded in `rating-2026-12-22.md` = **85/100 (B)**, and applied to `RATING.md`, `RATING-EVIDENCE.md`, `README.md` and the explainer page. `closure` **11 passed, 0 failed** (exit 0), including fresh rating file existence. `verify_feature.py` **11 passed, 0 failed, 0 undecided** (exit 0). Full `python scripts/verify.py` **255 passed, 0 failed** (exit 0); `eval_skills.py --static` 66/66; `--outcome` 7 passed, 0 failed, 0 undecided; `sync-skills.py --check` OK; `validate_memory_bank.py .` **42 passed, 0 failed** (exit 0). Release zip built at `D:/Github/skills-2026-12-22.zip` (273 entries / 212 files, 18 `SKILL.md` incl. optional `writing-plans`; no `.git`, caches or zips): `unzip -t` -> No errors detected in compressed data; `zipfile.testzip()` -> None (OK); sha256 `5f2650b32e163c023ef97fb77478c67359901fcbcf95f292af26dd96c23bea3b` (429181 bytes); integrity evidence recorded here and in `SESSION.md`. Remote CI/push and live model evals remain parked. | pass (Learn complete) |

## Edge cases

| Edge | Ticket | Check | Evidence | Status |
|---|---|---|---|---|
| Paths with spaces | T01 | temp path containing space | `verify.py --check installer`: "installer handles paths with spaces for --dest and project commands", "installer --commands copies 10 commands to a spaced directory", "install.py --payload succeeds in a spaced path"; direct temp-home `--home ".../home dir"` and payload `".../payload dir"` exit 0. | pass |
| `--force` guard | T01 | out-of-root deletion rejected | installer check "install.py --force removal guard rejects outside/root/home targets" PASS (42/0); review direct test refused outside dir, root, home; legitimate child removed. | pass |
| `--home` temp isolation | T01 | real home untouched | installer temp-home checks use `tempfile`; review and T10 runs used temp dirs only; real home not written. | pass |
| No clobber without `--force` | T01 | existing file preserved | installer checks "install.py --commands preserves existing files without --force", "install.py --commands --force replaces existing files", "install.py preserves existing destinations without --force", "install.py --force replaces existing skill and command", "payload preserves existing consumer files and bank entries without --force" all PASS (42/0; review F1). | pass |
| CRLF `.ps1` vs LF scripts | T01/T03 | `.gitattributes` + normalized parity | `.gitattributes` sets LF for scripts/docs and `*.ps1 text eol=crlf`; ci checks include normalized tree parity; line-ending normalization run before commit. | pass |
| Fail-closed gates | T02 | `passes:false` exits non-zero | verification checks "verify_feature fails closed on passes=false" and missing/blank/malformed/non-zero cases PASS (38/0); `bash scripts/verify-feature.sh 2026-12-22-mega-improvement` exited 1 pre-flip with a fail-closed F1 result. | pass |
| Missing runtime message | T01 | probe failure prints guidance, non-zero | `scripts/find_python.sh` exits with actionable guidance when no runtime found (shared by wrappers); verification checks helper Store skip/env guards/timeout/uv fallback PASS; `eval-behaviour.sh` exits 3 parked message when `omp` absent. | pass |
| Empty/blank artifact rejection | T02 | validator fails blank files | verification checks "validator rejects a blank required file", "validator rejects a blank plan artifact", "validator rejects template placeholders", missing file/dir PASS (38/0); `validate_memory_bank.py .` 41/0. | pass |
| Symlink in upstream | T04 | sync safe/report test | supply-chain 18/0 includes symlink/junction rejection (`is_link_like`, `follow_symlinks=False`, explicit `SyncError`); review inspection confirmed. | pass |

## Fresh-context review

- Reviewer: fresh-context Verify reviewer (no authoring context), recorded in `review.md`.
- Exact commit SHA: `808584204b8bc660d87f5ee1ff654fb31cc8dc02` (F7 verification; F1-F6 at `54d2de1`, original at `4ba6979`).
- Findings and resolutions: F1-F7 all **closed** with evidence above; no open defects. Verdict: "ready for T10 closure".

## Acceptance checklist

- [x] Every R1-R11 row has a check that can fail.
- [x] Every edge case has recorded evidence.
- [x] All status flips backed by command output (F1-F11 flipped only after each gate passed).
- [x] No check deleted or narrowed to make the table green.
- [x] Full suite ran once after the last edit (`python scripts/verify.py`, `verify_feature.py`, evals, sync, bank — recorded in SESSION/log).
- [x] Fresh-context review against exact commit recorded (`review.md` at `8085842`).
- [x] Learn completion recorded: fresh plain-agent rating 85/100 (B) applied, release zip rebuilt with `unzip -t`/`zipfile.testzip` integrity and sha256 evidence; parked live questions (1-3, 7-9), remote CI/push and live Codex/AntiGravity remain parked, not verified.

## `features.json`

Machine-readable form of the rows. Flip only `passes` after verification. All F1-F11 are `true` with the gate outputs above; re-running `python scripts/verify_feature.py 2026-12-22-mega-improvement` executes each gate and prints PASS.
