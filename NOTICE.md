# Notices and provenance

Upstream skill snapshot date: 2026-12-22; release/validation date: 2026-12-23; EasyEDA/PCB reference skills added 2026-12-26; wed-mode pack added 2027-01-01. This repo bundles 21 upstream/core skill snapshots (17 pipeline skills + 4 EasyEDA/PCB reference skills) plus 7 local MIT wed-mode pack skills under `packs/wed-mode/` (28 total). The root `LICENSE` covers the original documentation and scripts only; each bundled skill keeps its terms.

## Bundled skills

| Skill | Source | Licence |
|---|---|---|
| `grilling`, `grill-with-docs`, `domain-modeling`, `research`, `to-spec`, `to-tickets`, `implement`, `implement-spec`, `tdd`, `code-review`, `retro`, `handoff`, `setup-matt-pocock-skills`, `triage`, `codebase-design`, `writing-for-agents` (16 skills) | https://github.com/mattpocock/skills at `6634aff3416b6cd9cc6ac825ab68349096ff35eb` | MIT |
| `memory-bank-management` (1 skill) | https://github.com/wedsamuel1230/hook at `7c437cee9a6ece5b0a745d777260439018b87ee9` (`.agents/skills/memory-bank-management`); intentional local fork (see below) | MIT; see `memory-bank-management/LICENSE` |
| `easyeda-api` (1 skill) | https://github.com/easyeda/easyeda-api-skill at `9c1ae6ade398e1b1eafda4ea9d9e2b6931ed7e43` | No upstream LICENSE file published; all rights remain with upstream authors; local note at `easyeda-api/LICENSE` |
| `easyeda-format` (1 skill) | https://github.com/easyeda/easyeda-format-skill at `c0ffeb4bcc03047bb32d88db9faed24e5ebcad30` (`skill_en`) | Apache-2.0; see `easyeda-format/LICENSE` |
| `easyeda-agent` (1 skill) | https://github.com/zhoushoujianwork/easyeda-agent at `add9e801a3351d8d56f85c3bb6a3749bca8f22c3` (`.agents/skills/easyeda-agent`) | MIT; see `easyeda-agent/LICENSE` |
| `pcb-layout-design` (1 skill) | https://github.com/zhbi98/pcb-layout-design at `f316a68016443b4a43d8813d4ab1062eeff29243` | No upstream LICENSE file published; all rights remain with upstream authors; local note at `pcb-layout-design/LICENSE` |
| wed-mode pack (7 skills: `wed-mode`, `setup-wed-skills`, `reflect-wed-skills`, `meditate-wed-skills`, `diagnosing-wed-skills`, `explain-wed-skills`, `jev-decision-gate`) | Local `packs/wed-mode/` (principles-only inspiration from MIT poteto/plugins, poteto/brainmaxxing, mattpocock/skills, obra/superpowers, addyosmani/agent-skills; no upstream files copied) | MIT; local `packs/wed-mode/LICENSE` and per-skill `LICENSE` |

Each of the 28 bundled skill folders ships its own `LICENSE` file (`easyeda-api/LICENSE` and `pcb-layout-design/LICENSE` record that upstream publishes no LICENSE file and keep the snapshot for local reference only; the 7 pack skills are local MIT). `memory-bank-management/LICENSE` is listed under `preserve` so sync does not overwrite it.

## Optional / not bundled

| Skill | Source | Licence | Status |
|---|---|---|---|
| `writing-plans` | https://github.com/obra/superpowers | MIT | Moved to `optional/writing-plans/`; not bundled, installed or counted in the 21. It requires external `superpowers:*` skills (`using-git-worktrees`, `subagent-driven-development`, `executing-plans`) and writes plans to `docs/superpowers/plans/`. |

## Upstream licences

- Matt Pocock skills: MIT, https://github.com/mattpocock/skills/blob/main/LICENSE
- Anthropic Agent Skills format and examples: Apache 2.0 (many), https://github.com/anthropics/skills
- Superpowers: MIT, https://github.com/obra/superpowers

## Upstream commits and verification

- `mattpocock/skills`: `6634aff3416b6cd9cc6ac825ab68349096ff35eb` for all 16 bundled Matt skills; verified online (HTTP 200; subtree/body hashes match `sources.lock.json`).
- `wedsamuel1230/hook`: `7c437cee9a6ece5b0a745d777260439018b87ee9` for `memory-bank-management`; commit and root tree `18f8bb6730e701dc0004eb768619cd45e7b2fa3b`/folder tree `f09772565187be7264fd3d8df936a11add35faad` verified via existing authenticated `gh` (private repo; no credentials stored or printed). Upstream tree/body hashes are recorded in `sources.lock.json`; `body_sha256` is the local-snapshot hash, not proof of upstream body identity.

- `easyeda/easyeda-api-skill`: `9c1ae6ade398e1b1eafda4ea9d9e2b6931ed7e43` (tag `v2.0.1`) for `easyeda-api`; no upstream LICENSE file.
- `easyeda/easyeda-format-skill`: `c0ffeb4bcc03047bb32d88db9faed24e5ebcad30` (tag `v2026-12-24`) for `easyeda-format` (`skill_en`).
- `zhoushoujianwork/easyeda-agent`: `add9e801a3351d8d56f85c3bb6a3749bca8f22c3` (tag `v1.27.0`) for `easyeda-agent` (`.agents/skills/easyeda-agent`).
- `zhbi98/pcb-layout-design`: `f316a68016443b4a43d8813d4ab1062eeff29243` (`main` at 2026-12-28) for `pcb-layout-design`; no upstream LICENSE file.

**Current provenance summary (2026-12-23):** **17/17 commits and folder trees verified online** (16 `mattpocock/skills` + 1 `wedsamuel1230/hook` via authenticated `gh`); **16/17 upstream-identical bodies**; `memory-bank-management` is an intentional local fork. Full evidence: `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/provenance-2026-12-23.md` and `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/hook-upstream-diff-2026-12-23.md`.

## Changes and local adaptation

The 16 Matt Pocock skill bodies are copied verbatim from the pinned upstream commit; the 4 EasyEDA/PCB skill bodies are likewise upstream snapshots at their pinned commits; only declared frontmatter `description` values are adapted locally through `overrides/descriptions.json` (negative boundaries and short Cantonese/mixed trigger phrases), applied deterministically by `scripts/sync-skills.py`. `memory-bank-management` is a documented intentional local fork of `wedsamuel1230/hook` at the pinned commit (Option B in the hook diff): commit/folder tree match, but its local body and six shared files are not upstream-identical and it keeps local fixes for upstream missing scripts/broken references. The kit adds its own docs, commands, ADRs, memory bank, scripts and templates.

If you redistribute this repo, keep this file, the root licence, and each skill's `LICENSE` notice with the skills.

## Upstream divergence and intentional local fork in `memory-bank-management` (F-02, Option B)

The upstream `memory-bank-management` snapshot contains instructions referencing `uv run scripts/...` automation commands and a `templates.obsidian/` starter directory that is not present in the snapshot. The kit's 16 Matt upstream bodies remain verbatim snapshots; the kit never auto-runs skill-provided scripts, and its own installer/verify/evals are standard-library Python only (no `uv` or network requirement). Review skill-provided scripts before running them; do not treat upstream `uv` commands as kit requirements or as executed by this repo.

Per `hook-upstream-diff-2026-12-23.md`: upstream has 27 files vs local 25. Shared 23 files: **17 differ only CRLF/LF** (normalized bytes identical) and **6 differ in content** (`SKILL.md`, `references/file-formats.md`, `references/lifecycle-hooks.md`, `scripts/archive_sessions.py`, `scripts/distill_lessons.py`, `templates/SESSION.md`). Local only adds preserved `LICENSE` + `agents/openai.yaml`; upstream only adds 4 committed `scripts/__pycache__/*.pyc` (not copied). Local edits fix upstream missing scripts (`distill_lessons.py`, `meditate_sessions.py` replacing absent `reduce_sessions.py`/`reflect.py`/`reweave.py`/`rethink.py`), standardize the `SESSION.md` heading/Verified rule, and fix archive/lesson behavior; both trees reference absent `templates.obsidian/`. `scripts/sync-skills.py --check` is offline/local consistency only (it validates local snapshot bodies against the lock; it does not fetch upstream). The lock's `body_sha256` for this skill records the **local snapshot**, and the upstream folder tree still matches the lock. No upstream body is silently modified by sync; Option B documents this intentional fork in NOTICE/MANIFEST/README and pairs it with upstreaming/re-pinning when possible. Online provenance is verified for all 17 commits/trees; upstream body identity is 16/17, with this documented local fork the one exception.
