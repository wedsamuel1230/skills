# Skill manifest

Upstream skill snapshot date: 2026-12-22; release/validation date: 2026-12-23. **17 bundled skills**: 16 from `mattpocock/skills` at commit `6634aff3416b6cd9cc6ac825ab68349096ff35eb`, and 1 (`memory-bank-management`) from `wedsamuel1230/hook` at commit `7c437cee9a6ece5b0a745d777260439018b87ee9` (`.agents/skills/memory-bank-management`; intentional local fork, commit/tree verified — see provenance note below).

Stages: 0 Recover, 1 Discover, 2 Define, 3 Plan, 4 Build, 5 Verify, 6 Learn. Cross-stage roles: Setup, Intake, Boundary, Cross-stage.

| Skill | Stage | Source | Purpose |
|---|---|---|---|
| `grilling` | 1 Discover | Matt Pocock, MIT (`mattpocock/skills`) | Relentless decision-frontier interview |
| `grill-with-docs` | 1 Discover | Matt Pocock, MIT (`mattpocock/skills`) | Grilling plus glossary and ADR trail |
| `domain-modeling` | 1 Discover | Matt Pocock, MIT (`mattpocock/skills`) | Sharpen terms, write GLOSSARY and ADRs |
| `research` | 1 Discover | Matt Pocock, MIT (`mattpocock/skills`) | Desk research from primary sources, cited findings |
| `to-spec` | 2 Define | Matt Pocock, MIT (`mattpocock/skills`) | Synthesize the conversation into a spec |
| `to-tickets` | 3 Plan | Matt Pocock, MIT (`mattpocock/skills`) | Vertical slices with blocking edges |
| `implement` | 4 Build | Matt Pocock, MIT (`mattpocock/skills`) | One ticket, TDD, review, commit |
| `implement-spec` | 4 Build | Matt Pocock, MIT (`mattpocock/skills`) | Whole ticket graph on an integration branch |
| `tdd` | 4 Build | Matt Pocock, MIT (`mattpocock/skills`) | Red-green-refactor at a seam |
| `code-review` | 5 Verify | Matt Pocock, MIT (`mattpocock/skills`) | Standards + Spec, parallel subagents |
| `retro` | 6 Learn | Matt Pocock, MIT (`mattpocock/skills`) | Improve the agent environment |
| `handoff` | Boundary | Matt Pocock, MIT (`mattpocock/skills`) | Portable handoff to a fresh agent |
| `memory-bank-management` | 0 and 6 | `wedsamuel1230/hook` at `7c437cee9a6ece5b0a745d777260439018b87ee9` (intentional local fork; 6 shared content diffs) | Cross-session memory bank |
| `setup-matt-pocock-skills` | Setup | Matt Pocock, MIT (`mattpocock/skills`) | Per-repo tracker, labels, domain docs |
| `triage` | Intake | Matt Pocock, MIT (`mattpocock/skills`) | Categorize incoming bugs and requests into agent-ready briefs |
| `codebase-design` | Cross-stage | Matt Pocock, MIT (`mattpocock/skills`) | Module interfaces, seams, deep modules |
| `writing-for-agents` | Cross-stage | Matt Pocock, MIT (`mattpocock/skills`) | Write skills and agent instructions that hold up |

Old stage names (Memory load, Grill, Spec, Tickets, Implement, Review, Memory write-back) map one-to-one onto the new names; see `PIPELINE.md`.

Frontmatter `description` values are adapted locally through `overrides/descriptions.json` (applied deterministically by `scripts/sync-skills.py`); the 16 Matt skill bodies remain upstream snapshots verbatim, while `memory-bank-management` is an intentional local fork. `NOTICE.md` documents this adaptation and the fork.

## Provenance note (2026-12-23)

**17/17 commits and folder trees verified online** (16 `mattpocock/skills`; `wedsamuel1230/hook` private commit/root tree/folder tree verified via existing authenticated `gh`, no credentials recorded). **16/17 upstream-identical bodies**: `memory-bank-management` local snapshot is an intentional fork (6 shared files differ in content, 17 differ only CRLF/LF; local adds preserved `LICENSE` + `agents/openai.yaml`; upstream has 4 committed `.pyc`; both reference absent `templates.obsidian/`). `sources.lock.json` `body_sha256` for this skill records the local snapshot; `scripts/sync-skills.py --check` is offline/local consistency only. Details: `memory-bank/plans/2026-12-23-real-project-a-grade/evidence/provenance-2026-12-23.md` and `hook-upstream-diff-2026-12-23.md`; option B documented in `NOTICE.md`.

## Optional / not bundled

| Skill | Path / source | Why not bundled |
|---|---|---|
| `writing-plans` | `optional/writing-plans/` (`obra/superpowers`, MIT) | Moved out of the default bundle: requires unbundled `superpowers:*` skills (`using-git-worktrees`, `subagent-driven-development`, `executing-plans`) and writes to `docs/superpowers/plans/`, conflicting with `memory-bank/plans/`. |
| `answer-me-with-html` | Not included | Presentation layer, not part of the engineering chain |
| `ask-matt` | Not included | Router; useful as a reference, but the pipeline is fixed here |
| `wayfinder` | Not included | The foggy-effort router; install it separately when one session cannot hold the map |

## Refresh

Run:

```bash
python scripts/sync-skills.py --check
python scripts/sync-skills.py
python scripts/verify.py
```

The weekly `sync-skills` workflow opens a reviewed pull request when the tree changed and never pushes directly to `main`. Do not edit a bundled skill in place; update `sources.json` when a skill moves upstream. Local description changes belong in `overrides/descriptions.json`.
