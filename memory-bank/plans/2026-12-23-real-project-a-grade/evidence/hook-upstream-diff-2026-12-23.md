# Hook upstream vs local snapshot diff (2026-12-23)

Scope: read-only investigation of the `wedsamuel1230/hook` provenance finding for `memory-bank-management`. No kit/Ledgerly files were edited; the clone was created in temp via existing `gh` auth and deleted after analysis. No secrets/tokens were printed.

## Method

```text
gh repo clone wedsamuel1230/hook "<temp Windows path>\repo" -- --depth 1 --quiet
git -C "<temp>\repo" rev-parse HEAD
  -> 7c437cee9a6ece5b0a745d777260439018b87ee9 (matches pinned ref)
```

Compared recursively:
- Upstream: `<temp>\repo\.agents\skills\memory-bank-management`
- Local kit: `D:\Github\skills\memory-bank-management`

All shared files were compared as raw bytes and as LF-normalized bytes. Upstream files use CRLF; local files use LF. Hashes below are SHA-256 (full hex for exact bytes; normalized hash noted where relevant).

## Inventory summary

- Upstream files: **27**
- Local files: **25**
- Shared files: **23**
  - **6 differ in content** after LF normalization
  - **17 differ only in line endings** (CRLF upstream vs LF local; normalized bytes identical)
- Only upstream: **4** committed `scripts/__pycache__/*.pyc` files
- Only local: **2** preserved files (`LICENSE`, `agents/openai.yaml`)

### Only local (added / preserved)

| File | Size | SHA-256 |
|---|---:|---|
| `LICENSE` | 1211 | `b2b883f630ed19d30a903875935d0fbf774404728c55ab2cd90426b2ad625b9b` |
| `agents/openai.yaml` | 133 | `070b353d060db0575d1630030751ea0c99eb092f309d116f8f69c9a4eb6124c3` |

These match `sources.json` `preserve: ["LICENSE", "agents/openai.yaml"]`.

### Only upstream (not copied locally)

| File | Size | SHA-256 |
|---|---:|---|
| `scripts/__pycache__/archive_sessions.cpython-314.pyc` | 6871 | `aa4e107b1420bb0a0aba6c529d6bd9bd9804c3445a1d282e96770a24276d2e86` |
| `scripts/__pycache__/init_memory_bank.cpython-314.pyc` | 7031 | `b7d51d3fd0fedca13fd01189de9cae937ee0c5d390573f6515e31fe8fab16987` |
| `scripts/__pycache__/sync_context.cpython-314.pyc` | 5259 | `01ca99bb865b6ec444903e243fa3b9c34fb5a91a5da9dcd35c712342db660c92` |
| `scripts/__pycache__/validate_memory_bank.cpython-314.pyc` | 6505 | `6b134e9ba779227d6000d1690516c720532ff4e700ceafcdc4e2a55830d43ab3` |

### Differing content (6 files)

| File | Upstream size / SHA-256 | Local size / SHA-256 | Normalized hashes |
|---|---|---|---|
| `SKILL.md` | 3974 / `521003d41b472438c8c9dbd126f1be7c3a494d0ebac5a326efbbf09cce79bc7a` | 4358 / `71b2744dddcfe502b583def18612ed40d86eba64d0e1963f098837d686de6c09` | up `5d116912541c267f2825d65ba9f2094ee0505d0e2a5572232d7849406e163c5f` / loc `71b2744dddcfe502b583def18612ed40d86eba64d0e1963f098837d686de6c09` |
| `references/file-formats.md` | 4677 / `1cec1b324051ceff1f5cd6d27b9af10ddbb2a7a63286455df4c6b10416b216ea` | 4794 / `805b65693ac2929580a8514a6898efb9ae20e575cc329a6c3dbb93c151d8af18` | up `105c7ff07f8f303c941d20b647eb2622058258c35067f75982df46e383f71654` / loc `805b65693ac2929580a8514a6898efb9ae20e575cc329a6c3dbb93c151d8af18` |
| `references/lifecycle-hooks.md` | 3731 / `43b2138620f23c2dbadb21a4ef8e71a2d7b224105b019000598bc52498cdb606` | 3711 / `52caf0e0a084969da85e6217a82cc5fccec65beca317a06bbcf323ccf8795188` | up `795c8765a96f0c84021a9c540904a3a141e1eca4c43dadcc7c5651812d08edf8` / loc `52caf0e0a084969da85e6217a82cc5fccec65beca317a06bbcf323ccf8795188` |
| `scripts/archive_sessions.py` | 5198 / `6176c19771d52cf25462ca7f3aa2f517bf393be1cf197378a2f68e7a957869e1` | 5659 / `0d91645d639cc1e03a0c6771d7bbc49245c166ae83bcdba87f8d2d98e274138a` | up `21e28f88687deee2e387187f91f971d3d189822ba9d450ece8eba047e10f3f30` / loc `0d91645d639cc1e03a0c6771d7bbc49245c166ae83bcdba87f8d2d98e274138a` |
| `scripts/distill_lessons.py` | 4951 / `5327c62671c6b48cd412ded8c42907d85e850f02293c6eecab207e1223b87712` | 5188 / `99bc9a181ed6c8ddd3ef84bef4ab98186ef47b9c1853a0fb064dd2ff40c5148e` | up `3cf7fe577e124fec6c04bb4440982973d4ad92a17ad24d8823e03bc7ba6cefe8` / loc `99bc9a181ed6c8ddd3ef84bef4ab98186ef47b9c1853a0fb064dd2ff40c5148e` |
| `templates/SESSION.md` | 315 / `69b1c2cee833da9c964be2c4cd80fc81ca8bca59d68c33ffb4a30678b9f5b584` | 457 / `9f22843febf6e3da4c0e421be8bcb2d1b5d9f73cd851e888411650ab82068812` | up `266e9febda3f9109587d96dc2e3e2af7e560c60b4cd257242f4315c89b37cb9c` / loc `9f22843febf6e3da4c0e421be8bcb2d1b5d9f73cd851e888411650ab82068812` |

### Line-ending-only differences (17 files; normalized bytes identical)

All are CRLF upstream vs LF local; upstream sizes are 2 bytes larger per line count. Normalized SHA-256:

| File | Up size / Loc size | Normalized SHA-256 |
|---|---|---|
| `memory-bank/README.md` | 877 / 852 | `a735d88c1d5c42f2e44427f61cc206ec2ed67b56dc81c3b2449bb1e024bcf91c` |
| `memory-bank/SESSION.md` | 217 / 205 | `4d08993f36f8939821de4743553dc7cd6a783857f0ecac34aea4599072a4a074` |
| `memory-bank/activeContext.md` | 590 / 571 | `f3be4e14047ed8843c7aeeef6ce6e8560370067ed645f62ec452e68234515b5a` |
| `memory-bank/master-plan.md` | 209 / 196 | `3c31b648c7d80ffd7d716f41ff3e7a5085c158e9260e2967ca3991b871b93466` |
| `memory-bank/projectbrief.md` | 621 / 597 | `97a2c2972bd653a14b153b66514680099e6a515cff3d4fdc065a7bbe80301587` |
| `references/skill-building-lessons.md` | 4841 / 4666 | `7f525903afde1c5c45ad025b4d63a62dbe518b6183550878fb30a05df95f6db3` |
| `references/tag-system.md` | 4076 / 3975 | `cbd5bf3178b6bc48965870f4bb01eeec69f69334ff463d19641eac251608131f` |
| `scripts/__init__.py` | 121 / 117 | `0cef33502892f73f1901ff626dd440f63aea524714225db7ebc5895046868864` |
| `scripts/init_memory_bank.py` | 5964 / 5755 | `5d1879fb73ef16feb3667c84d044197699f35e9eef4ae735bdcee25f3e7ca61f` |
| `scripts/meditate_sessions.py` | 5539 / 5364 | `c26aeafd3d92e30b509459328752a0f27ff6864a7948f95e7c68311b659f045e` |
| `scripts/pyproject.toml` | 649 / 621 | `1a794d7e79e7295db860a17a710c5740a7eeeb28a3aed199aecb2ecec31ae86c` |
| `scripts/sync_context.py` | 3968 / 3832 | `870d7bd6f49e250221bd91d410a693a70175ec01b34716bc118b5af82c743874` |
| `scripts/validate_memory_bank.py` | 4926 / 4781 | `cb4f9f3731335875ef2cb16ed21278d08669c97c9316c995b2eb0e079bfe565b` |
| `templates/activeContext.md` | 590 / 571 | `8576b5e11930440d630f8a9ed7aee10d3d9bc0d3860a9573bed821549408e277` |
| `templates/daily-log.md` | 351 / 331 | `2cc0cfb579d889711ddd5e2cd039ea147cbca9525af87598068ed8af7c63ecaa` |
| `templates/master-plan.md` | 412 / 395 | `dd9a67f43baebe6cce033ab36d20afd626034fcba366fb3ae8f991f592476553` |
| `templates/projectbrief.md` | 690 / 665 | `acbee7da4127e342dd5e772f2ecdbe4e6c7809b3c000ceb4f1d7f2cf93e772e4` |

## Unified diffs (LF-normalized; upstream -> local)

### `SKILL.md`

```diff
@@ -1,6 +1,6 @@
 ---
 name: memory-bank-management
-description: "Use for persistent cross-session knowledge in memory-bank/. Covers read/write order, lifecycle hooks, fail-closed checkpoint support, dedup/archive rules, and uv-run automation."
+description: "Use for persistent cross-session knowledge in memory-bank/: read/write order, lifecycle hooks, fail-closed checkpoints, dedup and archive. Use when recovering state or updating activeContext/SESSION. Do not use for one-off notes, kit setup, or feature planning. \u5ee3\u6771\u8a71\uff1a\u5beb memory bank\u3002"
 ---
 
 # Memory Bank Management
@@ -31,6 +31,8 @@
 
 ## Lifecycle hooks
 
+Canonical file schemas live in `references/file-formats.md`; this section summarises them.
+
 ### on-init
 1. Read files in canonical order.
 2. If `SESSION.md` index has >20 rows, archive old rows and keep latest 10.
@@ -39,7 +41,7 @@
 
 ### on-end
 1. Flush working state to `activeContext.md`.
-2. Append summary row to `SESSION.md`.
+2. Append a heading-block entry to `SESSION.md`: `## YYYY-MM-DD — <title>`; version is an optional `**Version:**` field, never part of the heading. Include Objective, Actions, Verified, Status. Two entries may share a date; order is positional. If today's entry already exists, update it instead of appending a second one. `Verified` names the command and its result, or `Manual: <check>`, or `none`; never self-certify without evidence.
 3. Write `logs/YYYY-MM-DD.md`.
 4. Extract 1-3 lessons for `projectbrief.md` (user confirmation when required).
 5. Update `master-plan.md` if milestones changed.
@@ -92,10 +94,8 @@
 uv run scripts/validate_memory_bank.py /path/to/project --fix
 uv run scripts/archive_sessions.py /path/to/project --threshold 20 --keep 10
 uv run scripts/sync_context.py /path/to/project --task "Current task" --pending "Item 1,Item 2"
-uv run scripts/reduce_sessions.py /path/to/project
-uv run scripts/reflect.py /path/to/project --focus "current milestone"
-uv run scripts/reweave.py /path/to/project --new-insight "Lesson"
-uv run scripts/rethink.py /path/to/project --challenge-area "decision point"
+uv run scripts/distill_lessons.py /path/to/project --output projectbrief.md
+uv run scripts/meditate_sessions.py /path/to/project
 ```
```

### `references/file-formats.md`

```diff
@@ -81,20 +81,26 @@
 ### Index Format
 
+Two or more entries may share a date; order is positional, never keyed by date alone.
+The version is an optional field, never part of the heading.
+
 ```markdown
 # Session Log
 
-## YYYY-MM-DD — vX.Y.Z
+## YYYY-MM-DD — <title>
 **Objective:** [What was the goal]
+**Version:** [optional vX.Y.Z]
 
 **Actions:**
 - [What was done, step by step]
 
+**Verified:** [`<command> → <result>` or `Manual: <check>`; `none` if nothing was run]
+
 **Decisions:**
 - [DEC] [Decision made and rationale]
 
 **Lessons:**
-- [LESSON] [What was learned]
+- [LESSON] [What was learned; add `[P0]`/`[P1]`/`[P2]` to rank it]
 
 **Status:** ✅ Complete | ⏳ In Progress | ❌ Blocked
@@ -184,8 +190,8 @@
 ---
 
-## YYYY-MM-DD — vX.Y.Z
-[Archived session entry...]
+## YYYY-MM-DD — <title>
+[Archived session entry; keeps its original heading]
 ```
```

### `references/lifecycle-hooks.md`

```diff
@@ -32,7 +32,7 @@
 **Actions (in order):**
 1. Flush current state to `activeContext.md` (update all 4 named blocks: Agent Context, Current Task, Pending, Recovery Instructions)
-2. Append summary row to `SESSION.md` index: `| Date | Version | Summary | Log Link |`
+2. Append a heading-block entry to `SESSION.md`: `## YYYY-MM-DD — <title>`; version is the optional `**Version:**` field. Include Objective / Actions / Verified / Status
 3. Write full session detail to `logs/YYYY-MM-DD.md`
 4. **Knowledge distillation:** Extract 1–3 key lessons. Tag each as `[P0][LESSON]` (permanent) or `[P1][LESSON][expires:YYYY-MM-DD]` (90-day). Propose for `projectbrief.md`. User confirms Y/N.
 5. Update `master-plan.md` if milestones changed
```

### `scripts/archive_sessions.py`

```diff
@@ -27,9 +27,9 @@
 app = typer.Typer(help="Archive old SESSION.md entries")
 console = Console()
 
-# Pattern to match session entries in SESSION.md
+# Pattern to match session entries in SESSION.md (version segment optional)
 SESSION_ENTRY_PATTERN = re.compile(
-    r"^##\s+(\d{4}-\d{2}-\d{2})\s+[—-]\s+v[\d.]+",
+    r"^##\s+(\d{4}-\d{2}-\d{2})\s+[—-]\s+\S",
     re.MULTILINE,
 )
 
@@ -38,6 +38,10 @@
     """Parse SESSION.md and return list of (start_pos, date, full_entry)."""
     entries = []
     for match in SESSION_ENTRY_PATTERN.finditer(content):
+        try:
+            datetime.strptime(match.group(1), "%Y-%m-%d")
+        except ValueError:
+            continue
         entries.append((match.start(), match.group(1), match.group(0)))
     return entries
 
@@ -79,6 +83,18 @@
 
     content = session_file.read_text(encoding="utf-8")
     entries = parse_session_entries(content)
+
+    invalid_dates = []
+    for m in re.finditer(r"^##\s+(\d{4}-\d{2}-\d{2})\s+[—-]\s+\S", content, re.MULTILINE):
+        try:
+            datetime.strptime(m.group(1), "%Y-%m-%d")
+        except ValueError:
+            invalid_dates.append(m.group(1))
+    if invalid_dates:
+        console.print(
+            f"[yellow]⚠️[/yellow] skipped {len(invalid_dates)} dated heading(s) "
+            f"with invalid dates: {', '.join(invalid_dates[:5])}"
+        )
 
     if len(entries) <= threshold:
         console.print(
@@ -123,8 +139,8 @@
 
     # Build keep content
     for i, (pos, date, _) in enumerate(entries_to_keep):
-        if i + 1 < len(entries):
-            end_pos = entries[i + 1][0]
+        if i + 1 < len(entries_to_keep):
+            end_pos = entries_to_keep[i + 1][0]
         else:
             end_pos = len(content)
         keep_content.append(content[pos:end_pos].strip())
```

### `scripts/distill_lessons.py`

```diff
@@ -26,9 +26,9 @@
 app = typer.Typer(help="Extract lessons from session logs for knowledge distillation")
 console = Console()
 
-# Pattern to match lessons in logs
+# Pattern to match lessons in logs (priority prefix optional; bare [LESSON] is P2)
 LESSON_PATTERN = re.compile(
-    r"\[(P[012])\]\[LESSON\](?:\[expires:(\d{4}-\d{2}-\d{2})\])?\s*(.+?)(?=\n|$)",
+    r"\[(?:(P[012])\]\[)?LESSON\](?:\[expires:(\d{4}-\d{2}-\d{2})\])?\s*(.+?)(?=\n|$)",
     re.MULTILINE,
 )
 
@@ -74,7 +74,8 @@
     for log_file in log_files:
         content = log_file.read_text(encoding="utf-8")
         for match in LESSON_PATTERN.finditer(content):
-            priority = match.group(1)
+            explicit = match.group(1)
+            priority = explicit or "P2"
             expires = match.group(2)
             description = match.group(3).strip()
             all_lessons.append({
@@ -82,6 +83,7 @@
                 "expires": expires,
                 "description": description,
                 "source": log_file.name,
+                "defaulted": explicit is None,
             })
 
     if not all_lessons:
@@ -104,6 +106,13 @@
         )
 
     console.print(table)
+
+    defaulted = [l for l in all_lessons if l.get("defaulted")]
+    if defaulted:
+        console.print(
+            f"[yellow]⚠️[/yellow] {len(defaulted)} bare [LESSON] entries defaulted to P2; "
+            "tag P0/P1/P2 to rank them."
+        )
 
     # Output to file if specified
     if output:
```

### `templates/SESSION.md`

```diff
@@ -1,16 +1,19 @@
 # Session Log
 
-## YYYY-MM-DD — vX.Y.Z
+## YYYY-MM-DD — <title>
 **Objective:** [What was the goal of this session]
+**Version:** [optional vX.Y.Z]
 
 **Actions:**
 - [What was done, step by step]
+
+**Verified:** [`<command> → <result>` or `Manual: <check>`; `none` if nothing was run]
 
 **Decisions:**
 - [DEC] [Decision made and rationale]
 
 **Lessons:**
-- [LESSON] [What was learned]
+- [LESSON] [What was learned; add `[P0]`/`[P1]`/`[P2]` to rank it]
 
 **Status:** ✅ Complete | ⏳ In Progress | ❌ Blocked
```

## Characterization

- The path matches (`sources.json` and lock both use `.agents/skills/memory-bank-management`); this is not a path mismatch.
- The pinned commit and upstream folder tree match the lock (`f09772565187be7264fd3d8df936a11add35faad`), so upstream identity is confirmed.
- The local snapshot is **not** an untouched upstream copy: it has deliberate-looking edits in 6 files, plus LF normalization of all text files, omission of upstream's committed `__pycache__/*.pyc`, and preserved `LICENSE`/`agents/openai.yaml`.
- The local edits are coherent rather than accidental:
  - Upstream `SKILL.md` references four scripts that do not exist in the upstream tree (`reduce_sessions.py`, `reflect.py`, `reweave.py`, `rethink.py`); local replaces them with the existing `distill_lessons.py` and `meditate_sessions.py`.
  - Session format changes are consistent across `SKILL.md`, `references/file-formats.md`, `references/lifecycle-hooks.md`, and `templates/SESSION.md` (heading with optional Version, explicit `Verified`, priority-tagged lessons).
  - `scripts/archive_sessions.py` fixes the entry pattern (non-version title), validates dates, and fixes an archive slice bug (`entries` vs `entries_to_keep`).
  - `scripts/distill_lessons.py` accepts bare `[LESSON]` entries and defaults them to P2 with a warning.
- Both upstream and local still reference `templates.obsidian/` in `SKILL.md`, but neither tree contains a `templates.obsidian/` folder. This is a shared pre-existing reference gap, not a local-only regression.
- Both upstream and local use `uv run` commands and have identical normalized `scripts/pyproject.toml`; `uv` is installed at `C:\Users\samue\.local\bin\uv.exe`. Local `meditate_sessions.py` has no `[project.scripts]` entry in `pyproject.toml` (upstream has no entry either; direct `uv run scripts/meditate_sessions.py` still resolves the path).

## Lockfile and `sync-skills.py --check` behavior

Hook lock entry:

```json
"wedsamuel1230/hook": {
  "ref": "7c437cee9a6ece5b0a745d777260439018b87ee9",
  "memory-bank-management": {
    "path": ".agents/skills/memory-bank-management",
    "upstream_tree": "f09772565187be7264fd3d8df936a11add35faad",
    "body_sha256": "9c80c1027552af48d9925e03376c7b05c217844998441af042e7f5efda85118d"
  }
}
```

- `upstream_tree` matches the upstream git tree at the pinned commit.
- `body_sha256` matches the **local** `memory-bank-management/SKILL.md` body, not upstream (`cbaa059e...`).
- `run_check()` in `scripts/sync-skills.py` (lines ~540-760) is offline: it validates refs, lock coverage, `upstream_tree` format, and compares each local `SKILL.md` body hash to the lock. It does **not** fetch upstream and does not compare `upstream_tree` to a real tree or upstream body to lock.
- `run_sync()` / `local_lock_entries()` computes `body_sha256` from the local/staging snapshot while recording `upstream_tree` from the pinned upstream tree. Therefore `sync-skills.py --check` passing means **self-consistency with the local snapshot and lockfile**, not upstream body equality.
- `python scripts/sync-skills.py --check` result: `OK: 17 bundled skills, 2 sources, 17 description overrides, 0 pending pin(s); lockfile bodies and descriptions match` (exit 0).

## Fix options

### Option A: restore upstream verbatim and re-lock

If the kit policy requires root skill folders to be verbatim upstream snapshots:
1. Restore `memory-bank-management` from `wedsamuel1230/hook@7c437cee9a6ece5b0a745d777260439018b87ee9` (keeping required `LICENSE` and `agents/openai.yaml` per `preserve`, and excluding upstream `scripts/__pycache__/*.pyc` if caches are not desired).
2. Regenerate `sources.lock.json` with `python scripts/sync-skills.py --update-lock` (or the normal sync path) so `body_sha256` reflects the restored upstream body.
3. Accept that this reverts the local fixes: upstream's four missing-script references, old SESSION heading format, archive slicing bug, and bare-lesson handling would return. The `templates.obsidian/` reference gap would also remain.
4. If the fixes are desired, upstream them to `wedsamuel1230/hook` and re-pin `sources.json`/`sources.lock.json` to the new commit.

### Option B: document an intentional local fork (recommended if fixes are desired)

1. Add a concise provenance note in `NOTICE.md`/`MANIFEST.md`/`README` (wherever provenance is documented) stating that `memory-bank-management` is derived from `wedsamuel1230/hook@7c437cee9a6ece5b0a745d777260439018b87ee9` with intentional local changes.
2. List the six modified files and rationale:
   - `SKILL.md`: replace references to nonexistent upstream scripts with existing `distill_lessons.py` / `meditate_sessions.py`; document SESSION heading-block rules and `Verified`.
   - `references/file-formats.md`, `references/lifecycle-hooks.md`, `templates/SESSION.md`: align session format/`Verified`/priority-lesson rules.
   - `scripts/archive_sessions.py`: support non-version headings, validate dates, fix archive slice.
   - `scripts/distill_lessons.py`: accept bare `[LESSON]` as P2 with warning.
   - Preserve `LICENSE` and `agents/openai.yaml`; omit upstream `scripts/__pycache__/*.pyc`; LF-normalize text files.
3. Clarify terminology: `upstream_tree` identifies the pinned upstream folder tree; `body_sha256` is the local snapshot body hash and does **not** assert upstream body equality. Use "derived from / locally modified fork" rather than "verbatim upstream snapshot".
4. Optionally extend lock schema/tooling with an `upstream_body_sha256` or `local_edits` field (would require `sync-skills.py` changes and a lock format version bump; not done here).

**Recommendation:** Option B if the local fixes are intended (they fix real upstream defects and are internally consistent), paired with upstreaming the changes and re-pinning when possible. Option A only if strict verbatim-snapshot policy is non-negotiable.
