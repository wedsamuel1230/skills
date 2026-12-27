# 09: 真實設計首跑

**What to build:** 揀一個細而真嘅設計（可用 `../easyeda/design/board-spec.md` 或 Wed 新指定），行齊手冊 §5 全流程：需求對齊 gate → 庫同接口 → 規則 → 原理圖（分批 invoke，20–25 器件/批）→ PCB → DRC／BOM／readback → 盲審（生成同檢查分開 session）。成品同證據齊交，狀態如實標。

**Blocked by:** 02、08

**Status:** done（2026-12-26，`live-verified`；Wed 確認 L1 分級）

- [x] 需求對齊 gate 有 Wed 記錄：L1（Wed 2026-12-26 確認「當 L1 對齊」）— 假設見 `design/requirements.md`／`design/PRD.md`
- [ ] placement checker ERROR 0 先入座標 — easyeda-agent 嘅 Go CLI 未裝，機器 checker 未行；改用盲審 Stage B 對 pcb-layout-design 規則人手對照（盲審失敗項已轉成必查 guardrails：`ai-related/skills/docs/pcb-design-guardrails.md`）
- [x] DRC `passed:false` 即失敗（首輪 false → 修完 true）；BOM 核對一致（8 件、LCSC 料號齊，`design/BOM.md`）
- [x] 盲審分開 session（BlindReview09）：Stage A PASS；Stage B PASS on requirements / PARTIAL on layout-reference
- [x] 交付標 `live-verified`；PRD/BOM/build tickets 模板：`design/PRD.md`、`design/BOM.md`、`design/tickets.md`
- 證據：`evidence/09-summary.md`、`evidence/09-*.json`
