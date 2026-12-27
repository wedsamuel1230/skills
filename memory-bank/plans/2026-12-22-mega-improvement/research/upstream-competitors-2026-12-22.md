# Upstream and competitor research — 2026-12-22

Research only; no code or skill folder was edited. Upstream commits verified 2026-12-22 via `git ls-remote`, shallow clones, and raw/API files. Source evidence and access timestamps are in `primary-sources-2026-12-22.md` (finding numbers cited below).

## 1. Verified upstream snapshots and releases

| Repo | HEAD commit (commit date) | Release / version | Verified inventory | Consequence for this repo |
|---|---|---|---|---|
| [mattpocock/skills](https://github.com/mattpocock/skills) | `6634aff3416b6cd9cc6ac825ab68349096ff35eb` (2026-12-19; API `pushed_at` 2026-12-21) | Plugin `1.3.2`; latest tag `v1.3.2` (annotated commit `d1478fcb140db0b93c0c8df17bcfd311844749d0`) | 39 `SKILL.md`: 20 engineering, 7 productivity, 9 in-progress, 3 misc; 27 listed in `plugin.json`; 52 changeset `.md` files | 16 bundled Matt skills are byte-identical to HEAD. Unbundled promoted set (11): `ask-matt`, `wayfinder`, `diagnosing-bugs`, `improve-codebase-architecture`, `prototype`, `pr`, `wizard`, `grill-me`, `teach`, `to-questionnaire`, `wait-what`. `MANIFEST.md` explicitly excludes `ask-matt` and `wayfinder`. |
| [obra/superpowers](https://github.com/obra/superpowers) | `522986dabe61efd8bee711a6ffe30df679cf6195` (2026-12-11; API `pushed_at` 2026-12-18) | Tag `v7.1.0` points at `522986d`; package `7.1.0` | 15 `SKILL.md`; 80 files under `tests/`; 0 `.ps1`; harness plugin dirs include Claude, Codex, Cursor, Antigravity, Devin, Hermes, Kimi, Muse, OpenCode, Pi | Upstream `writing-plans` still requires `superpowers:using-git-worktrees`, `subagent-driven-development`, `executing-plans`; this repo bundles only `writing-plans`. Local copy equals upstream modulo CRLF. |
| [anthropics/skills](https://github.com/anthropics/skills) | `c82f95bc9d46711013adb11f692bcd915f559ce0` (2026-12-04; API `pushed_at` 2026-12-17) | No tags resolved | 20 `SKILL.md`; `spec/` only redirects to agentskills.io; `template/SKILL.md`; `skills/skill-creator` includes 60/40 description optimizer | Use agentskills.io as normative spec. `skill-creator` is a useful reference, but its optimizer requires the `claude` CLI and was not run here. |
| [backnotprop/pstack](https://github.com/backnotprop/pstack) (mirror of [cursor/plugins/pstack](https://github.com/cursor/plugins/tree/main/pstack)) | `8dc8b6a4d148e04599f0f09ea5043e7a8f87a343` (2026-12-21) | Plugin `0.15.51` (confirmed from `cursor/plugins` raw `pstack/plugin.json`) | **60** `SKILL.md`: 36 non-principle (incl. router) + 24 `principle-*`; 22 playbooks; 2 agent files; **59/60** `disable-model-invocation: true` (exception: `setup-pstack`) | Borrow verification generator, verbatim playbook-to-todo discipline, and correct ladder; reject wholesale 60-skill import and “planning is unnecessary” stance. |
| [openai/skills](https://github.com/openai/skills) | `49f948faa9258a0c61caceaf225e179651397431` (2026-06-23; API `pushed_at` 2026-10-28) | Deprecated | 44 `SKILL.md`; 1 `.ps1` | **Not** the current official Codex catalog; README points to `openai/plugins`. |
| [openai/plugins](https://github.com/openai/plugins) | `84267b5457bcc380c35113b68caf6599099c31b5` (2026-12-21) | Active | 571 `SKILL.md`; 3 `.ps1`; `plugins/<name>/.codex-plugin/plugin.json` | Current OpenAI example/plugin source. Watch for patterns, not as a dependency of this repo. |
| Local `wedsamuel1230/skills` checkout | `f0373f8955124d9a959226634dff9cca74a1523d` (checked 2026-12-22) | — | 18 skills; 10 routed eval cases covering 8/18 skills; workflows only on `ubuntu-latest` and unpinned actions | Working tree has CRLF on Windows (`core.autocrlf=true`); `bash -n install.sh` fails; no `.gitattributes`; Antigravity and Codex install targets are stale/legacy (findings 10, 15). |

Notes:
- `API pushed_at` differs from HEAD commit date because of other refs/updates; both are recorded.
- Upstream facts in the Muse archive that were stale/incorrect: `openai/skills` is deprecated; pstack has 60 skills, 59 with `disable-model-invocation: true`; superpowers `tests/` holds 80 files; Antigravity global path is `~/.gemini/config/skills`; repo is not all-LF in a Windows working tree. Full evidence table is in `primary-sources-2026-12-22.md` §E.

## 2. Cross-platform installer recommendation

**Recommendation: single Python 3 standard-library installer (`install.py`) plus thin `install.sh` and `install.ps1` wrappers.** This is the only simple option that keeps one implementation for macOS/Linux/Windows while supporting omp, Claude Code, Codex, Antigravity, and project installs.

Why this is the right fit:
- Current `install.sh` is bash-only; all `.sh` scripts are CRLF in the Windows working tree and `bash -n install.sh` fails (finding 15). A PowerShell path is not optional for the primary Windows user.
- Python docs show Windows Python entry points are unreliable (`python`/`py` Store aliases, deprecated legacy launcher, new install-manager auto-install behavior) and macOS `/usr/bin/python3` is an Apple dev-tools build, so a wrapper with **real runtime probing** is needed regardless of language (finding 13).
- Official omp itself ships `install` (sh) and `install.ps1`, but maintaining two full installers doubles implementation and parity risk; a thin wrapper around one stdlib script avoids that drift.
- `openai/skills`/`openai/plugins` are plugin-first; `mattpocock/skills` and `anthropics/skills` are marketplace/plugin-first; `obra/superpowers` relies on plugin marketplaces per harness; none of the inspected competitors offers a complete Windows-native cross-harness installer. A working Windows path is a differentiator, not catch-up.

Design requirements and pitfalls to encode:
1. **Targets (corrected):**
   - omp: `~/.omp/agent/skills` (correct; omp does not read `~/.claude/skills` or `~/.codex/skills`) (finding 11).
   - Claude Code: `~/.claude/skills`; commands `~/.claude/commands` (finding 9).
   - Codex: canonical user target `~/.agents/skills`; `~/.codex/skills` is deprecated-but-still-loaded (finding 8). Install canonical only to avoid double-loading; document legacy path.
   - Antigravity: canonical global target `~/.gemini/config/skills` (App/CLI/IDE; takes precedence over `~/.agents/skills`); legacy `~/.gemini/antigravity/skills` is IDE-only (finding 10). Consider offering `~/.agents/skills` as a cross-tool alternative if the user wants one shared global location, but do not default to legacy.
   - Project: `.agents/skills`; commands as currently rendered to skill wrappers for Codex/Antigravity, copied for omp/Claude.
2. **Runtime detection in wrappers:** try `uv run --no-project python` when `uv` is present; on Windows try `pymanager`/`py -3` (not raw `python` alias), then `python3`/`python`; on macOS skip `/usr/bin/python3` unless CLT is present. Each candidate must be verified by actually executing a quick `-c "import sys; print(sys.version_info)"` with a timeout and non-interactive environment — never rely on `where`/`command -v` existence alone. Set env to avoid on-demand installs; on failure print exact `winget`/`brew`/`uv` guidance and exit non-zero (finding 13).
3. **PowerShell wrapper:** anchor to `$PSScriptRoot` (not cwd); pass arguments through; document `Unblock-File .\install.ps1` for browser-downloaded ZIPs or a one-shot `powershell -ExecutionPolicy Bypass -File .\install.ps1`; never tell users to change global execution policy (finding 14).
4. **Installer internals:** use `pathlib.Path.home()` and relative segments; add `--home` override for tests (do not rely on mutating `USERPROFILE`); accept both slash styles in `--dest`/`--payload`; preserve existing output semantics (`target:`, `installed`, `skip existing`); guard `--force` deletion to expected skill roots; use `shutil.copytree(symlinks=False)` or explicitly detect and report symlinks (`scripts/sync-skills.py` currently uses `symlinks=True` on Windows) (findings 13–15).
5. **Line endings:** add `.gitattributes` (`* text=auto eol=lf`, `*.sh text eol=lf`, `*.py text eol=lf`, `*.md text eol=lf`, explicit `*.ps1` policy, binary entries) and run `git add --renormalize .`; verify with a fresh Windows clone and `bash -n`/`pwsh -NoProfile -File` (finding 15).
6. **CI:** matrix `ubuntu-latest`, `macos-latest`, `windows-latest`; run verify and installer smoke with a temp `$RUNNER_TEMP` home on all three; calculate file-tree SHA-256 parity after normalizing EOL; use explicit `shell: pwsh` for the Windows PowerShell wrapper and `shell: bash` only where intended (finding 16). Pin full commit SHAs: `actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1` (v7.0.1) and `astral-sh/setup-uv@36300bab3f61b84e19f32b6bd26b7897f3c7e951` (v10.4.2); scope `contents: write` to the sync job and prefer reviewed sync PRs (finding 16).
7. **Test on clean environments:** Windows PowerShell with no `py` (observed locally), Windows Store stub scenario, macOS without CLT, and paths containing spaces (finding 13). These tests were **not** run here because no installer exists yet.

Alternatives considered:
- Two full installers (Bash + PowerShell): lowest runtime dependency but doubles maintenance and parity drift; reject as primary design.
- Node installer: adds an unnecessary runtime assumption for an omp/embedded audience.
- Plugin marketplace only: does not cover omp and Windows copy workflows.
- Telling Windows users to use Git Bash/WSL: pushes cost to users and splits home directories; reject.

## 3. Adopt / Adapt / Reject

Effort: S = small, M = medium, L = large. Risk is implementation/behavioral risk.

### Adopt now

| Recommendation | Effort | Risk | Evidence | Notes |
|---|---|---|---|---|
| Add `.gitattributes` + renormalize | S | Low | Finding 15: `i/lf w/crlf`, `bash -n install.sh` fails line 33 | Highest-urgency fix; include fresh Windows clone test. |
| Correct install targets (Antigravity `~/.gemini/config/skills`; Codex `~/.agents/skills`) and document legacy paths | S | Low–Medium | Findings 8, 10, 11 | Antigravity legacy path will not load in App/CLI; Codex canonical path is documented by OpenAI. |
| Pin workflow actions to full SHAs; add OS matrix and Windows smoke test | S–M | Low | Finding 16; action SHAs `3d3c42e…`, `36300ba…` | Current `@v4`/`@v5` are floating major tags and Linux-only. |
| Single Python stdlib installer + thin `install.sh`/`install.ps1` wrappers | M | Medium | Findings 13–16; current bash-only installation is broken on Windows checkout | See §2; biggest cross-platform win. |
| Fix `writing-plans` dead dependency | S | Low | Finding 19; local MANIFEST already calls it optional | Choose one: remove from default/payload, bundle `executing-plans`/`subagent-driven-development`/`using-git-worktrees`, or rewrite refs to local skills; update NOTICE/MANIFEST. |
| Add missing `agents/openai.yaml` for `memory-bank-management` and `writing-plans` | S | Low | Finding 8; local audit 16/18 have YAML, 9/9 manual skills already policy-false | Both missing skills are non-manual; add `interface.display_name`/`short_description` at minimum. |
| Add negative-trigger and trigger-phrase wording within 1024 chars for adjacent skills | S | Low | Findings 1–2, 10; local audit 0 negative phrases, all English | Use `agentskills.io`/Antigravity guidance; verify on target harnesses; keep Codex name-first behavior in mind. |
| Supply-chain hardening: pin `sources.json` commits + tree hashes, human-reviewed sync PRs, copy-only install, no `npx skills` | M | Low | Finding 17 (JFrog); local `sources.json` refs all `main`; sync workflow auto-commits | Caps are moving/attack ongoing; record upstream SHAs per sync and diff before commit. |

### Adapt (mechanism useful, needs repo-specific work)

| Recommendation | Effort | Risk | Evidence | Adaptation |
|---|---|---|---|---|
| Trigger eval upgrade: per-skill ~20 prompts (positives + near-miss negatives), 3 trials, 60/40 split, held-out Cantonese/mixed probes | M | Low–Medium | Findings 2–6, 9–10; current 10 cases / 8 skills / no negatives | Start with adjacent clusters; don't try to prove all 18 at once; record trigger rates by model/harness; held-out fresh queries at end. |
| Outcome A/B evaluation (with skill vs without/old version; deterministic outcome checks; blind comparison for judgment) | L | Medium | Findings 4, 5; Anthropic/agentskills evals | Needs paid model runs and pinned model/date; current `eval-behaviour.sh` is a 10/10 single-model routing smoke, not lift evidence. Keep transcript review as diagnosis. |
| pstack `create-verification-skill` generator, adapted for embedded/HIL | M–L | Medium | Finding 21; pstack generator is app/UI-oriented | Add explicit split between script-graded evidence and human-measured hardware evidence; do not market it as automatic proof. |
| pstack `correct` ladder and “encode lessons in structure” into Learn/retro | S–M | Low | Finding 21; `correct` source; local memory-bank has no prune/expiry mechanism | Adopt architecture→types→lint→test→docs order and “check must fail on past mistake”; add pruning/staleness rule for memory-bank notes. |
| Playbook steps copied verbatim into todo (and explicit skip line) in pipeline commands | S | Low | Finding 21: `poteto-mode` requires verbatim copy; adapters use `Skipped in <Harness>: <step>. <reason>.` | No literal `skip:` rule in current pstack source; use adapter wording if adding a gate. |
| omp baseline config: explicit `tools.approvalMode: write`, optional `modelRoles` example | S–M | Low–Medium | Finding 12; omp default is yolo; local host `uv`/Python installs vary | Do not claim `write` is default; document deliberate hardening. Roles list changed (11+). |
| Self-describing skill names and explicit invocation guidance for Codex | S–M | Medium | Findings 7–8; current skill names largely verb-object, but renaming breaks muscle memory/upstream sync | Do not mass-rename upstream snapshots; improve docs/aliases and add `$skill`/`/skills` usage; keep descriptions for omp/Claude/Antigravity. |

### Reject

| Recommendation | Effort if tried | Risk | Evidence | Reason |
|---|---|---|---|---|
| `skills.sh` / `npx skills` distribution or auto-running skill scripts | — | High | Finding 17; JFrog LeaderboardCoup | Active malicious campaign (~10k skills floor, Windows infostealer); use direct copy-only installs. |
| Treat `openai/skills` as the active Codex catalog | — | Low | Finding 22 | README declares repository deprecated; use `openai/plugins` for current examples. |
| Wholesale import of Matt's 11 promoted or pstack's 60 skills | M | High | Findings 18, 21; local manifest decisions | Trigger collisions and maintenance grow faster than value; current 18-skill pipeline is curated. Decide per-skill after evals. |
| Copy superpowers' full methodology/bootstrap hook | M | Medium | Finding 19; superpowers README/hooks | Overlaps this repo's pipeline; no evidence it improves outcomes here; risk of mandatory ceremony. |
| Rely on `disable-model-invocation: true` alone for Codex manual skills | — | Medium | Finding 8 | Codex ignores that frontmatter key; pair with `agents/openai.yaml` `policy.allow_implicit_invocation: false` (repo already does for 9/9 manual skills). |
| Unattended auto-merge sync/factory changes without human review | — | High | Finding 17; local sync workflow auto-commit | Supply-chain and hardware-verification risk; keep human approval for plan/sync/merge. |
