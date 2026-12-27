# 05: live tracer bullet

**What to build:** 用官方 CLI 由零行一次完整 live 路徑：`session open` 開 demo project → `invoke` Source API 畫最少器件＋wire（pin 座標用 `getGeometry()` 回讀）→ `save` → reload → fresh readback → `session close --destroy`。每步 JSON 證據存盤；wait barrier 用啱（`waitForPersistReady` 等），唔用固定 sleep。

**Blocked by:** 01、03

**Status:** done (2026-12-26)

- [x] 每步 envelope 存盤：`evidence/05-*.json`
- [x] readback 對賬一致：`evidence/05-13-reload-readback.json`（5 件、R1 pins (400,620)/(400,580)）
- [x] `saved:true` + save → reload → fresh readback（`05-10` → close → open --path → `05-13`）
- [x] 全部 session 自己開（origin cli, headless），已關
- [x] 用 `--code-file`
- [x] 單位跟手冊
- 備註：發現 board 綁定 schematic 係 `Schematic1_1`（`createSchematic` 嗰個 `Schematic1` 唔入 board），netlist/BOM 要用 board 綁定嗰個；已記入 RUNBOOK。
- 備註：non-headless 期間未用 GUI；headless 全程。
