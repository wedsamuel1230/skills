# 06: 離線格式 tracer

**What to build:** 唔經編輯器，用 format-skill 生成一份細原理圖 source，用零依賴 `validate-source.js` 驗證通過，再同 live 匯出（05）對賬：同一電路兩條路出嘅格式是否一致，差異要有解釋。

**Blocked by:** 04、05

**Status:** done (2026-12-26)

- [x] 離線 source `tracer/offline_min_sch.esch2`：validate-source.js `ok:true`（3 records / 1 SCH_PAGE doc），CLI `format validate` 亦 ok（`evidence/06-*.json`）
- [x] 對賬：live `P1.esch2` 501 records / 15 docs（SYMBOL、FOOTPRINT、DEVICE、BLOB、SCH_PAGE）同樣 ok；差異記錄喺 `evidence/06-compare.json`（live 有一個 COMPANION_MISSING warning）
- [x] 狀態：`offline-verified`
