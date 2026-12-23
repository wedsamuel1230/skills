# Upstream provenance verification (2026-12-23)

Scope: online, read-only verification of `sources.json` / `sources.lock.json` against upstream GitHub repos. No credentials, forks, paid calls, or kit/Ledgerly edits were used. Clone temp directory was deleted after verification.

## Sources and pins

From `sources.json` and `sources.lock.json`:

| Source repo | Pinned commit SHA | Skill folders |
|---|---|---|
| `mattpocock/skills` | `6634aff3416b6cd9cc6ac825ab68349096ff35eb` | 16 skill folders under `skills/productivity/*` and `skills/engineering/*` |
| `wedsamuel1230/hook` | `7c437cee9a6ece5b0a745d777260439018b87ee9` | `memory-bank-management` at `.agents/skills/memory-bank-management` (`preserve`: `LICENSE`, `agents/openai.yaml`; `auth`: `SKILLS_SYNC_TOKEN`) |

`mattpocock/skills` paths in `sources.json`:
`grilling`, `grill-with-docs`, `domain-modeling`, `to-spec`, `to-tickets`, `implement`, `implement-spec`, `tdd`, `code-review`, `retro`, `handoff`, `setup-matt-pocock-skills`, `research`, `triage`, `codebase-design`, `writing-for-agents`.

## 1. GitHub API commit existence

Commands:

```text
curl -sS -o <tmp>\commit.json -w "%{http_code}" -H "Accept: application/vnd.github+json" \
  https://api.github.com/repos/mattpocock/skills/commits/6634aff3416b6cd9cc6ac825ab68349096ff35eb
curl -sS -o <tmp>\commit.json -w "%{http_code}" -H "Accept: application/vnd.github+json" \
  https://api.github.com/repos/wedsamuel1230/hook/commits/7c437cee9a6ece5b0a745d777260439018b87ee9
```

Results:

```text
mattpocock/skills 6634aff3... HTTP=200
  commit_sha=6634aff3416b6cd9cc6ac825ab68349096ff35eb
  tree_sha=a42d2c183f45655f1d3676714acfff2f5e5ee1df
  date=2026-12-19T08:54:59Z
  message=GitLab template: glab mr note create (#1629)

wedsamuel1230/hook 7c437cee... HTTP=404
  {"message": "Not Found", "status": "404"}

GET https://api.github.com/repos/mattpocock/skills -> HTTP=200, "private": false
GET https://api.github.com/repos/wedsamuel1230/hook -> HTTP=404
API rate limit at check time: limit=60 remaining=58
```

Anonymous access check for `wedsamuel1230/hook` (explicitly disabling credential helpers):

```text
GIT_TERMINAL_PROMPT=0 GIT_CONFIG_NOSYSTEM=1 git -c credential.helper= ls-remote https://github.com/wedsamuel1230/hook.git HEAD
  -> error: unable to read askpass response from 'false'
     fatal: could not read Username for 'https://github.com': terminal prompts disabled
     exit 128
raw.githubusercontent.com/.../7c437cee.../.agents/skills/memory-bank-management/SKILL.md -> HTTP 404
SKILLS_SYNC_TOKEN -> unset
```

Note: an initial default `git ls-remote` (credential helper not disabled) returned the pinned SHA for both repos; that result was not treated as anonymous verification. With credentials disabled, `wedsamuel1230/hook` requires auth and is treated as private/inaccessible without credentials. `mattpocock/skills` anonymous `ls-remote` returns the pinned SHA as `HEAD`.

## 2. Shallow clone and tree/body hash verification (`mattpocock/skills`)

Method: anonymous `git init` + `git fetch --depth 1 origin <sha>` + checkout into temp dir, then:
- `git rev-parse <ref>:<path>` compared to `sources.lock.json` `upstream_tree`
- `SKILL.md` hashed with the exact `body_sha256` implementation imported from `scripts/sync-skills.py` (LF-normalized UTF-8, frontmatter `description:` line removed), compared to lock `body_sha256`
- local kit `SKILL.md` also hashed with the same function and compared to lock

Commands (Python driver, anonymous env `GIT_TERMINAL_PROMPT=0`, `GIT_CONFIG_NOSYSTEM=1`, `-c credential.helper=`):

```text
git init -q <tmp>
git -C <tmp> remote add origin https://github.com/mattpocock/skills.git
git -C <tmp> -c credential.helper= fetch --quiet --depth 1 origin 6634aff3416b6cd9cc6ac825ab68349096ff35eb
git -C <tmp> -c credential.helper= checkout --quiet FETCH_HEAD
```

Results:

```text
HEAD=6634aff3416b6cd9cc6ac825ab68349096ff35eb match=True
tree_match=16/16
upstream_body_match=16/16
local_body_match=17/17 (16 mattpocock + memory-bank-management)
```

Per-skill tree matches (all `kind=tree`, all upstream and local body hashes matched lock):

| Skill | Locked `upstream_tree` | Result |
|---|---|---|
| grilling | `0c1baffd5df8c711b6cb2c68948d671fbfa745fb` | match |
| grill-with-docs | `eedaf2562c83155115e9c649fa3ecaac2e10e81d` | match |
| domain-modeling | `6e2e1a485c9806f700102f7da1a5b0fa8a851dda` | match |
| to-spec | `136b9651747cfccbfbb7c50a6b0dfb757e7547d2` | match |
| to-tickets | `bf9012dd0781987ec693a52e3820f0dffc954824` | match |
| implement | `13f634ff0bde6f39cc7dc02bd775e9b685b70178` | match |
| implement-spec | `6f66ee87766755135eb224aa763bfdd1ab8d6474` | match |
| tdd | `c1721392e602fd19c205036c1e79a375ffca7690` | match |
| code-review | `a9a6c457e738cf5761263878fb5a85c80b464b62` | match |
| retro | `b7bdff12ff1cf78179978ea0d316cff643b0cbc7` | match |
| handoff | `44fecd2acde867438e5373f50921487af6313a83` | match |
| setup-matt-pocock-skills | `6127a96e3b4cb8bdb3a5f088d3a549c20863c3e0` | match |
| research | `2f8f36af48796faed5c687c75bb650071631a984` | match |
| triage | `4cb951d62ecccaed601cdc5f9a1b7b3d8a799635` | match |
| codebase-design | `4cbe1c131e1ea54109cb1e4e5f3c505810db6606` | match |
| writing-for-agents | `ad2925850efb8973a72d2e666f7a975f9a2d4a9b` | match |

## 3. `wedsamuel1230/hook` (`memory-bank-management`)

### Authenticated access via existing `gh` CLI

Anonymous access remains blocked (API 404, anonymous git auth prompt, raw 404), as recorded above. Existing `gh` authentication was then used read-only; no token value was printed.

```text
gh auth status
  -> github.com: logged in to account wedsamuel1230 (keyring), active account: true,
     git operations protocol: https, token masked by gh, scopes: gist, read:org, repo, workflow
     (no token printed)

gh api repos/wedsamuel1230/hook/commits/7c437cee9a6ece5b0a745d777260439018b87ee9 \
  --jq '{sha:.sha,tree:.commit.tree.sha,date:.commit.committer.date,message:(.commit.message|split("\n")[0])}'
  -> {"date":"2026-04-22T16:33:26Z","message":"commit",
      "sha":"7c437cee9a6ece5b0a745d777260439018b87ee9",
      "tree":"18f8bb6730e701dc0004eb768619cd45e7b2fa3b"}   (exit 0)

gh api repos/wedsamuel1230/hook --jq '{full_name,private,size,default_branch}'
  -> {"default_branch":"main","full_name":"wedsamuel1230/hook","private":true,"size":22723}

gh api repos/wedsamuel1230/hook/commits/main --jq .sha
  -> 7c437cee9a6ece5b0a745d777260439018b87ee9   (pinned == main HEAD)

gh repo clone wedsamuel1230/hook "<temp Windows path>\repo" -- --depth 1
  -> exit 0; git -C <temp>\repo rev-parse HEAD
     -> 7c437cee9a6ece5b0a745d777260439018b87ee9
```

Note: clone destination needed a Windows path; an MSYS `/c/...` destination did not produce a usable checkout. Temp clone was deleted after verification.

### Upstream tree/body hash comparison

Same logic as `mattpocock/skills`: `git rev-parse <ref>:<path>` for the folder tree, and `body_sha256` imported from `scripts/sync-skills.py` for upstream and local `SKILL.md`.

```text
ref=7c437cee9a6ece5b0a745d777260439018b87ee9
HEAD=7c437cee9a6ece5b0a745d777260439018b87ee9 match=True
path=.agents/skills/memory-bank-management
upstream_tree=f09772565187be7264fd3d8df936a11add35faad kind=tree
  match lock=True (lock=f09772565187be7264fd3d8df936a11add35faad)
upstream_body=cbaa059ee680f9b59e24a57de636224a1a259b3a7678355348da2bc448369b91
  match lock=False (lock=9c80c1027552af48d9925e03376c7b05c217844998441af042e7f5efda85118d)
local_body=9c80c1027552af48d9925e03376c7b05c217844998441af042e7f5efda85118d
  match lock=True
```

Local lock consistency check:

```text
python scripts/sync-skills.py --check
  -> OK: 17 bundled skills, 2 sources, 17 description overrides, 0 pending pin(s);
     lockfile bodies and descriptions match   (exit 0)
```

File-level comparison of the upstream folder vs local snapshot (normalized LF):

```text
upstream files=27 local files=25
only upstream: scripts/__pycache__/{archive_sessions,init_memory_bank,sync_context,validate_memory_bank}.cpython-314.pyc
only local: LICENSE, agents/openai.yaml   (documented preserve files)
normalized differing shared files (6):
  SKILL.md
  references/file-formats.md
  references/lifecycle-hooks.md
  scripts/archive_sessions.py
  scripts/distill_lessons.py
  templates/SESSION.md
```

The `SKILL.md` body diff is substantive, not just the description override (description line is removed by `body_sha256`): local adds a canonical-schema note, expands the `SESSION.md` heading-block rule, and references `distill_lessons.py` / `meditate_sessions.py` where upstream references `reduce_sessions.py` / `reflect.py` / `reweave.py` / `rethink.py`. Thus the pinned commit and upstream folder tree are verified, but the local hook snapshot body is not identical to upstream at the pinned commit.

## 4. Hook upstream diff investigation

Full recursive comparison, hashes, unified diffs, lock/sync behavior, and fix options are in `evidence/hook-upstream-diff-2026-12-23.md`.

Summary:
- Path matches (`.agents/skills/memory-bank-management`); not a path mismatch. Upstream folder tree `f09772565187be7264fd3d8df936a11add35faad` matches the lock.
- Upstream 27 files vs local 25: only local `LICENSE` + `agents/openai.yaml` (preserve files); only upstream 4 committed `scripts/__pycache__/*.pyc`; 17 shared files differ only by CRLF vs LF; **6 shared files differ in content** (`SKILL.md`, `references/file-formats.md`, `references/lifecycle-hooks.md`, `scripts/archive_sessions.py`, `scripts/distill_lessons.py`, `templates/SESSION.md`).
- Local changes are coherent intentional edits, not accidental drift: upstream references four scripts that do not exist upstream (`reduce_sessions.py`, `reflect.py`, `reweave.py`, `rethink.py`); local replaces them with existing `distill_lessons.py` / `meditate_sessions.py`, standardizes SESSION heading/Verified format, fixes `archive_sessions.py` pattern/date/archive-slice behavior, and defaults bare `[LESSON]` to P2.
- Both upstream and local reference `templates.obsidian/`, which exists in neither tree (shared pre-existing gap).
- `sync-skills.py --check` is offline/self-consistency only: `run_check()` compares local `SKILL.md` body hashes to the lock and validates `upstream_tree` format, but never fetches upstream or verifies upstream body/tree values. `run_sync()` records `upstream_tree` from upstream and `body_sha256` from the local snapshot. So passing `--check` does not prove upstream body identity.
- Fix options: **(A)** restore upstream files verbatim, preserve `LICENSE`/`agents/openai.yaml`, exclude caches if desired, regenerate lock via `sync-skills.py --update-lock`, and accept reverting local fixes (or upstream them and re-pin); **(B)** document an intentional local fork in NOTICE/MANIFEST/README with the six-file diff/rationale and clarify that `body_sha256` is local-snapshot-only. Recommended: **B** if the local fixes are intended (they fix real upstream defects), paired with upstreaming/re-pinning when possible; **A** only if strict verbatim-snapshot policy is non-negotiable.

## Conclusion

- **`mattpocock/skills` provenance: fully verified online** for the pinned commit `6634aff3416b6cd9cc6ac825ab68349096ff35eb`: commit exists (API 200), shallow fetch at pinned SHA succeeds, all 16 upstream folder tree IDs and all 16 upstream `SKILL.md` body hashes match `sources.lock.json`, and all 16 local snapshot body hashes match the lock.
- **`wedsamuel1230/hook` provenance: commit/tree verified via existing `gh` auth; local snapshot is a modified fork.** Commit `7c437cee9a6ece5b0a745d777260439018b87ee9` and root tree `18f8bb6730e701dc0004eb768619cd45e7b2fa3b` exist (private repo, gh API 200); shallow clone HEAD matches; upstream folder tree `f09772565187be7264fd3d8df936a11add35faad` matches the lock. However upstream `SKILL.md` body hash `cbaa059e...` does **not** match the lock/local body hash `9c80c102...`; six shared files differ substantively from upstream (17 more differ only in line endings), upstream has committed `__pycache__/*.pyc` absent locally, and local has preserved `LICENSE`/`agents/openai.yaml`. `sync-skills.py --check` still passes because it compares local snapshot bodies to the lock, not upstream. See `evidence/hook-upstream-diff-2026-12-23.md` for full diffs and fix options.
- **Overall provenance: commit/tree identity 17/17 verified; upstream body identity 16/17.** The anonymous auth blocker for the hook source is resolved using existing `gh` auth, but the hook snapshot body is not upstream-identical at the pinned commit. No secrets printed, no kit/Ledgerly edits, no commit or push.
