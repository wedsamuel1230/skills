# 08: 操作 runbook 整合

**What to build:** 一份 agent-facing runbook 放 project 內：幾時用邊個（手冊 §3 決策表）、標準流程（§5）、環境差異、每步驗證命令同證據位置；取代手冊成為執行層文件，並記錄邊條已實測、邊條未實測。

**Blocked by:** 02、05、06

**Status:** done (2026-12-26)

- [x] `RUNBOOK.md` §6 決策表覆蓋四個場景
- [x] 每步有命令＋證據路徑（`evidence/` 索引，`RUNBOOK.md` §8）
- [x] §8 實測狀態表（live-verified / offline-verified / 未批）
- [x] `eep` wrapper、omp `/easyeda` command（`~/.omp/agent/commands/easyeda.md`）、repo doc `ai-related/skills/docs/easyeda-workflow.md`
