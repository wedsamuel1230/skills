# 04: format-skill copy 安裝

**What to build:** 同 03 流程：下載 Release zip → audit → copy skill 入 skills 目錄 → 驗證版本。validator 依賴 ajv 未經批准，先 audit 零依賴 `validate-source.js` 並用佢做驗證。

**Blocked by:** 01（先確認環境）。Wed 已於 2026-12-26 批准 copy-only 安裝。

**Status:** done (2026-12-26)

- [x] zip 下載記錄：`evidence/03-04-official-skills-install.md`（v2026-12-24, sha256 1a127686…）
- [x] audit 記錄：`validate-source.js` 只 require("fs")；`validate.js` 靠 ajv（未執行）
- [x] `easyeda-format/` 入 `ai-related/skills` + symlink，SKILL.md v1.5.0
- [x] `validate-source.js` 零依賴確認，已試行（`evidence/06-offline-validate.json`, `06-live-validate.json`）
- [x] 未行 npm install
