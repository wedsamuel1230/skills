# Notices and provenance

Upstream skill snapshot date: 2026-12-22; release/validation date: 2026-12-23. This repo bundles 17 skill snapshots. The root `LICENSE` covers the original documentation and scripts only; each bundled skill keeps its upstream terms.

## Bundled skills

| Skill | Source | Licence |
|---|---|---|
| `grilling`, `grill-with-docs`, `domain-modeling`, `research`, `to-spec`, `to-tickets`, `implement`, `implement-spec`, `tdd`, `code-review`, `retro`, `handoff`, `setup-matt-pocock-skills`, `triage`, `codebase-design`, `writing-for-agents` (16 skills) | https://github.com/mattpocock/skills at `6634aff3416b6cd9cc6ac825ab68349096ff35eb` | MIT |
| `memory-bank-management` (1 skill) | https://github.com/wedsamuel1230/hook at `7c437cee9a6ece5b0a745d777260439018b87ee9` (`.agents/skills/memory-bank-management`) | MIT; see `memory-bank-management/LICENSE` |

Each of the 17 bundled skill folders ships its own `LICENSE` file matching upstream terms. `memory-bank-management/LICENSE` is listed under `preserve` so sync does not overwrite it.

## Optional / not bundled

| Skill | Source | Licence | Status |
|---|---|---|---|
| `writing-plans` | https://github.com/obra/superpowers | MIT | Moved to `optional/writing-plans/`; not bundled, installed or counted in the 17. It requires external `superpowers:*` skills (`using-git-worktrees`, `subagent-driven-development`, `executing-plans`) and writes plans to `docs/superpowers/plans/`. |

## Upstream licences

- Matt Pocock skills: MIT, https://github.com/mattpocock/skills/blob/main/LICENSE
- Anthropic Agent Skills format and examples: Apache 2.0 (many), https://github.com/anthropics/skills
- Superpowers: MIT, https://github.com/obra/superpowers

## Upstream commits

- `mattpocock/skills`: `6634aff3416b6cd9cc6ac825ab68349096ff35eb` for all 16 bundled Matt skills.
- `wedsamuel1230/hook`: `7c437cee9a6ece5b0a745d777260439018b87ee9` for `memory-bank-management`; upstream tree/body hashes are recorded in `sources.lock.json`.

## Changes and local adaptation

The 17 snapshots are copied from the pinned upstream commits. **No upstream skill body was edited.** Frontmatter `description` values are adapted locally through `overrides/descriptions.json` (negative boundaries and short Cantonese/mixed trigger phrases), applied deterministically by `scripts/sync-skills.py`; the bodies remain upstream snapshots. The kit adds its own docs, commands, ADRs, memory bank, scripts and templates.

If you redistribute this repo, keep this file, the root licence, and each skill's `LICENSE` notice with the skills.

## Upstream divergence in `memory-bank-management` (F-02)

The `memory-bank-management` upstream snapshot contains instructions referencing `uv run scripts/...` automation commands and a `templates.obsidian/` starter directory that is not present in the snapshot. The kit keeps upstream bodies verbatim (no in-place body edits), never auto-runs skill-provided scripts, and its own installer/verify/evals are standard-library Python only (no `uv` or network requirement). Review skill-provided scripts before running them; do not treat the upstream `uv` commands as kit requirements or as executed by this repo. This skill is also the one whose upstream source is private/anonymously blocked: online provenance is verified for 16/17 bundled skills (`mattpocock/skills` locked tree/body hashes); the `wedsamuel1230/hook` pin remains credentialed/unverified (1/17). No full provider-independent provenance claim is made.
