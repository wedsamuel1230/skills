# Skill manifest

Upstream skill snapshot date: 2026-12-22; release/validation date: 2026-12-23; EasyEDA/PCB reference skills added 2026-12-26; wed-mode pack added 2027-01-01. **21 bundled skills** (upstream snapshots): 16 from `mattpocock/skills` at commit `6634aff3416b6cd9cc6ac825ab68349096ff35eb`, 1 (`memory-bank-management`) from `wedsamuel1230/hook` at commit `7c437cee9a6ece5b0a745d777260439018b87ee9` (`.agents/skills/memory-bank-management`; intentional local fork, commit/tree verified — see provenance note below), and 4 EasyEDA/PCB reference skills pinned in `sources.json` and `sources.lock.json` (see EasyEDA/PCB additions below). Plus **7 pack skills** under `packs/wed-mode/` (local MIT, editable copy-first) = **28 total skills**.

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
| `easyeda-api` | Reference | `easyeda/easyeda-api-skill` at `9c1ae6ad` (no upstream LICENSE file; see `easyeda-api/LICENSE`) | EasyEDA Pro extension API reference and knowledge |
| `easyeda-format` | Reference | `easyeda/easyeda-format-skill` at `c0ffeb4b` (`skill_en`), Apache-2.0 | Offline EasyEDA format generation, schemas and validator |
| `easyeda-agent` | Reference | `zhoushoujianwork/easyeda-agent` at `add9e801` (`.agents/skills/easyeda-agent`), MIT | EasyEDA Pro decision layer: requirements, rules, verification |
| `pcb-layout-design` | Reference | `zhbi98/pcb-layout-design` at `f316a680` (no upstream LICENSE file; see `pcb-layout-design/LICENSE`) | PCB placement, routing and review rules |

Old stage names (Memory load, Grill, Spec, Tickets, Implement, Review, Memory write-back) map one-to-one onto the new names; see `PIPELINE.md`.

## wed-mode pack (2027-01-01)

7 pack skills under `packs/wed-mode/skills/` (local MIT; editable copy-first; no auto-update, no telemetry; Jev live shadow 2027-01-01: 20/20 correct, 0 errors, p95 728 ms, avg cost $0.00001927; promotion gate passes; auto mode enabled 2027-01-01 by explicit Wed approval in `docs/agents/wed-config.json` `jev_auto` for playbook pick + L1/L2/L3 only, never dangerous auto-authorization). Manifest and metadata live in `packs/wed-mode/pack.json`, `README.md`, `CHANGELOG.md`, `VERSION`, `SCOPE.md`, `.out-of-scope`, `changeset/` and `sources.lock.json`.

| Skill | Stage | Source | Purpose |
|---|---|---|---|
| `wed-mode` | Cross-stage (user-invoked router) | Local `packs/wed-mode` (MIT) | Read principles index, match one of 7 playbooks, copy steps verbatim, route to existing skills |
| `setup-wed-skills` | Setup (user-invoked) | Local `packs/wed-mode` (MIT) | Write one `docs/agents/wed-config.json`: tracker, labels, docs, model roles, dangerous boundaries |
| `reflect-wed-skills` | Learn (user-invoked) | Local `packs/wed-mode` (MIT) | Correction -> regression case with error, category, rule and catching test |
| `meditate-wed-skills` | Learn (user-invoked) | Local `packs/wed-mode` (MIT) | Weekly audit of skills vs memory, contradictions, expired notes and approval gates on a branch after backup |
| `diagnosing-wed-skills` | Verify (user-invoked) | Local `packs/wed-mode` (MIT) | Transcript line evidence -> which skill should/shouldn't fire -> regression case |
| `explain-wed-skills` | Cross-stage (model-invoked) | Local `packs/wed-mode` (MIT) | `how` architecture explanation and `why` evidence explanation with labeled sources |
| `jev-decision-gate` | Cross-stage (model-invoked) | Local `packs/wed-mode` (MIT) | Typed Jev gate for playbook pick + L1/L2/L3 only; fail-closed dangerous advice; hash-only audit |

## EasyEDA/PCB additions (2026-12-26)

Four reference skills were added for the EasyEDA/PCB workflow; they are bundled but are not pipeline stages.

| Skill | Source repo | Pinned commit | Path | Licence |
|---|---|---|---|---|
| `easyeda-api` | `easyeda/easyeda-api-skill` | `9c1ae6ade398e1b1eafda4ea9d9e2b6931ed7e43` | `.` | No upstream LICENSE file published; snapshot kept for local reference only (`easyeda-api/LICENSE`) |
| `easyeda-format` | `easyeda/easyeda-format-skill` | `c0ffeb4bcc03047bb32d88db9faed24e5ebcad30` | `skill_en` | Apache-2.0 (`easyeda-format/LICENSE`) |
| `easyeda-agent` | `zhoushoujianwork/easyeda-agent` | `add9e801a3351d8d56f85c3bb6a3749bca8f22c3` | `.agents/skills/easyeda-agent` | MIT (`easyeda-agent/LICENSE`) |
| `pcb-layout-design` | `zhbi98/pcb-layout-design` | `f316a68016443b4a43d8813d4ab1062eeff29243` | `.` | No upstream LICENSE file published; snapshot kept for local reference only (`pcb-layout-design/LICENSE`) |

Bodies are upstream snapshots with only the `description:` line overridden via `overrides/descriptions.json`; `agents/openai.yaml` and the local `LICENSE` notes are preserved by `scripts/sync-skills.py`. Their support docs and checks live in `docs/easyeda-workflow.md`, `docs/pcb-design-guardrails.md`, `docs/pcb-dfm-jlcpcb.md`, `docs/pcb-numbers.json`, `evals/eval-pcb-numbers.sh`, `scripts/pcb_v5/` and `evals/pcb_v5/`.

Frontmatter `description` values for root skills are adapted locally through `overrides/descriptions.json` (applied deterministically by `scripts/sync-skills.py`); the 16 Matt skill bodies remain upstream snapshots verbatim, while `memory-bank-management` is an intentional local fork. The 7 wed-mode pack skills have their own `packs/wed-mode/overrides/descriptions.json` and are local MIT skills, not upstream snapshots. `NOTICE.md` documents this adaptation and the fork.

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
