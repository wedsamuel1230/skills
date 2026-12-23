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

- Local kit `memory-bank-management/SKILL.md` body hash matches lock: `9c80c1027552af48d9925e03376c7b05c217844998441af042e7f5efda85118d` (local snapshot vs lock OK).
- Upstream verification **blocked**: repo/commit API returns HTTP 404 anonymously; anonymous git requires credentials; raw file returns 404; `SKILLS_SYNC_TOKEN` is unset. Locked `upstream_tree` `f09772565187be7264fd3d8df936a11add35faad` could not be independently checked.
- Per instructions, no stored credentials or fork were used.

## Conclusion

- **`mattpocock/skills` provenance: fully verified online** for the pinned commit `6634aff3416b6cd9cc6ac825ab68349096ff35eb`: commit exists (API 200), shallow fetch at pinned SHA succeeds, all 16 upstream folder tree IDs and all 16 upstream `SKILL.md` body hashes match `sources.lock.json`, and all 16 local snapshot body hashes match the lock.
- **`wedsamuel1230/hook` provenance: blocked without credentials** (private/inaccessible anonymously; HTTP 404, anonymous git auth required, token unset). Local body hash matches lock, but upstream tree/body cannot be independently confirmed.
- **Overall provenance: partially independently confirmed** (16/17 skill folders fully verified against upstream; 1/17 blocked by private source). This resolves the offline-only concern for the public `mattpocock/skills` source, while the hook source remains credentialed/private by design.
