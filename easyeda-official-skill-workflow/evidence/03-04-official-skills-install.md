# 03 / 04 — 官方 skill copy 安裝（證據）

日期：2026-12-26。Wed 已於規劃頁批准 copy-only（「兩個都批」）。

## 03 easyeda-api-skill

- 來源：`https://github.com/easyeda/easyeda-api-skill/releases/latest/download/easyeda-api-skill.zip`（latest tag `v2.0.1`）
- zip sha256 `7ff4194a0640b4ba45980faecbafc79ebee5b248a0d74e8dd0daf9078a94a391`（1238118 bytes）
- audit：zip 內只有文件同 `package.json`（`type: module`，無 dependencies），無可執行 script；只有 `package.json` 被列為 script-like，未執行任何嘢。
- 安裝：`easyeda-api/` → `ai-related/skills/easyeda-api`；`~/.omp/agent/skills/easyeda-api` symlink 指向它。
- 驗證：`SKILL.md` frontmatter `name: easyeda-api`、`version: "2.0.1"`。
- 無 npm 步驟。

## 04 easyeda-format-skill

- 來源：`https://github.com/easyeda/easyeda-format-skill/releases/latest/download/easyeda-format-skill.zip`（latest tag `v2026-12-24`）
- zip sha256 `1a1276864a715161a68753761e53a89bfa84613a6db7dc3991619e0bf2799484`（1069362 bytes）
- audit：
  - `validate-source.js`：bundled 單檔，只 `require("fs")`（零外部依賴），已用 node 直接跑（06 驗證）。
  - `validate.js` / `package.json`：依賴 `ajv`、`ajv-formats` —— **未執行、未 npm install**（未獲批准）。
- 安裝：`easyeda-format/` → `ai-related/skills/easyeda-format`；`~/.omp/agent/skills/easyeda-format` symlink。
- 驗證：`SKILL.md` metadata `version: 1.5.0`。

## Skills repo 整合

- 4 個 skill 已 copy 入 `/Users/wed/Documents/project/ai-related/skills/`：easyeda-api、easyeda-format、easyeda-agent、pcb-layout-design。
- 更新：`sources.json`（4 個新 source）、`MANIFEST.md`（4 行 + 22 skills）、`NOTICE.md`（來源/授權）、`install.sh` SKILLS array、README 計數、`features.json` F4（18→22）、`verification.md` F4 行。
- `./scripts/verify.sh` → **65 passed, 0 failed**。
- `python3 scripts/sync-skills.py --dry-run` → exit 0（可同步；會列 would update，因上游漂移/版本差異）。
