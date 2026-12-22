# Release zip checksum and integrity record — 2026-12-23

- **Path:** `D:/Github/skills-2026-12-23.zip`
- **Source commit:** frozen source commit E `c97f5e50df60ccfb6b782e940ed492eb03c6a584` (`fix: finalize round-2 evidence and release notes`).
- **Build method:** `git archive --format=tar c97f5e50df60ccfb6b782e940ed492eb03c6a584` exported to a temp tree, then zipped with `zip -X`; `.git`, caches, and zips are absent from the export (0 cache/zip/.git entries).
- **Size:** 693,546 bytes.
- **Entries / files:** 262 entries, 262 files.
- **SKILL.md count:** 19 (17 bundled root skills + `optional/writing-plans/SKILL.md` + copied `evidence/e2e/ledgerly-skill/SKILL.md`).
- **SHA-256:** `311242d4a85ad04a6e7b272fa3c154d6fa21533a82c2a84d593d5da58fc97ab5`
- **Integrity:** `unzip -t` -> `No errors detected in compressed data of D:/Github/skills-2026-12-23.zip.` (exit 0); Python `zipfile.testzip()` -> `None`.
- **Parity:** every zip member compared with the commit-E `git archive` export -> **0 diffs** (byte-identical; no missing/extra files). Text EOL follows `.gitattributes`: `install.ps1` is CRLF per attributes; other tracked text files have no CRLF.
- **Own-checksum note:** the archive cannot contain its own checksum; this record is added in the immediate post-build commit F (`docs: record final release zip checksum`). The zip was not rebuilt after commit F.
- **Old release zip:** `D:/Github/skills-2026-12-22.zip` is untouched.
- **Checks at commit E before build:** `verify.py` 315 passed/0 failed; `verify_feature.py 2026-12-22-mega-improvement` 11 PASS; static 66/66; outcome 7 passed/0 failed/0 pending; sync OK (17 skills/2 sources/17 overrides); bank validator 89 passed/0 failed; `bash -n` wrappers OK; `py_compile` OK; caches removed.
