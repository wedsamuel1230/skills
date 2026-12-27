# 02 — 定位現有決策層 skill（證據）

日期：2026-12-26。手冊所述 `~/workspace/custom-skills/{easyeda-agent,pcb-layout-design}` 本機唔存在（`ls` 失敗）。

## 搜尋結果

- `mdfind -name`、`find /Users/wed -maxdepth 6`：除 spec/本專案外無同名目錄。
- `.omp/agent/skills`、`.skills-manager`、`.cc-switch`、`.codex`：無 easyeda-agent / pcb-layout-design。
- 發現一個 dangling symlink：`~/.codex/skills/easyeda-api -> ~/Documents/easyeda/easyeda-api-skill`（`~/Documents/easyeda` 已唔存在）。

## 來源核實（GitHub）

| Skill | Repo | 版本 | 備註 |
|---|---|---|---|
| easyeda-agent | https://github.com/zhoushoujianwork/easyeda-agent（`.agents/skills/easyeda-agent`） | SKILL.md `1.27.0`（手冊寫 1.25.2，上游已更新） | MIT |
| pcb-layout-design | https://github.com/zhbi98/pcb-layout-design（repo 根） | 無版本欄，main | `SKILL.md` + `references/` |

## 下載／audit

- zip：github `archive/refs/heads/main.tar.gz`
  - easyeda-agent tar.gz sha256 `683588e80ca9bcac70f8f1ded0ecf5e53fac6ef7f47d148c2f9fc9cec95d6a02`（20292221 bytes）
  - pcb-layout-design tar.gz sha256 `6e510f91ffa9ecfe07ebaec51a4c744e2aa31ac6f091e0f4d1132a92217a792a`（1021531 bytes）
- easyeda-agent skill 目錄 192 files / 3.1MB，含 17 個輔助 script（`scripts/*.py`、`*.js`、`lint.sh`）——**全部只係複製，無執行**。
- pcb-layout-design：14 files / 1.4MB，無 script。

## 安裝結果

- copy 入 `/Users/wed/Documents/project/ai-related/skills/`（easyeda-agent、pcb-layout-design）
- `~/.omp/agent/skills/{easyeda-agent,pcb-layout-design}` 為指向該 repo 嘅 symlink
- 驗證：`SKILL.md` frontmatter name 正確、easyeda-agent `version: "1.27.0"`
