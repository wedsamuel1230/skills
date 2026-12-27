# 01: 環境核實＋CLI doctor

**What to build:** 搵到官方 CLI 喺本機嘅正式入口（binary 內路徑或別名），行 `doctor` 並將 JSON envelope 存盤做證據；記錄本機 Mac 同手冊所述 VM 環境（DISPLAY=:99、Xvfb）嘅差異，確認半離線 `.eprj3` 模式可行。

**Blocked by:** None（可即做）

**Status:** done (2026-12-26)

- [x] `easyeda-pro doctor` 輸出 JSON 存盤，頂層 `ok` 有記錄（`evidence/01-doctor-connected.json`：connected:true, bridgeVersion 4.1.128.eafc08c8, versionMatch:true）
- [x] CLI 入口命令寫低：`/Applications/EasyEDA-Pro.app/Contents/MacOS/EasyEDA-Pro`，包成 `eep`（`env -u NODE_OPTIONS`）；見 `RUNBOOK.md`
- [x] Mac／VM 環境差異記錄：本機 macOS，唔使 DISPLAY/Xvfb；`NODE_OPTIONS` 要 unset；mode HALF_OFFLINE（`evidence/01-mode-query.json`）
- [x] 版本覆核 ≥ 4.1.70：4.1.128
- [x] `--help`/subcommand 唔會開 GUI（實測 headless session 正常）
