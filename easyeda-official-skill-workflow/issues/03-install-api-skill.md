# 03: api-skill copy 安裝

**What to build:** 下載官方 Release zip 到暫存 → 解壓 → audit 內容（有冇 script、script 做乜，只讀唔執行）→ copy `easyeda-api/` 入 skills 目錄 → 驗證目錄結構同 SKILL.md 版本 2.0.1。

**Blocked by:** 01（先確認環境）。Wed 已於 2026-12-26 批准 copy-only 安裝。

**Status:** done (2026-12-26)

- [x] zip 下載記錄：`evidence/03-04-official-skills-install.md`（v2.0.1, sha256 7ff4194a…）
- [x] audit 記錄：只有 package.json，無 script，零執行
- [x] `easyeda-api/` 入 `ai-related/skills` + symlink `~/.omp/agent/skills/easyeda-api`，SKILL.md version 2.0.1
- [x] 無 npm install、無執行 bundled script
