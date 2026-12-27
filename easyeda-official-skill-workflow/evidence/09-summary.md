# 09 — 真實設計首跑（3V3 LDO 小板）證據摘要

狀態：`live-verified`（2026-12-26）　分級：L1 假設（待 Wed 確認）

## 成品
- 設計文件：`design/requirements.md`、`design/PRD.md`、`design/BOM.md`、`design/tickets.md`
- EasyEDA 專案：`/Users/wed/Documents/EasyEDA-Pro/projects/3V3 LDO 2626/3V3 LDO 2626.eprj3`
- 原理圖：`sch/Schematic1_1/P1.esch2`；PCB：`pcb/PCB1.epcb2`

## 流程證據（`evidence/09-*.json`）
| 步驟 | 檔 | 結果 |
|---|---|---|
| open headless | `09-00-open.json` | session ok |
| 搜庫零件 | `09-01-search-parts.json` | AMS1117-3.3、PH2.0-2P、CL10A106KP8NNNC 等全部揾到 |
| 建 project + 擺 8 件 + pin 幾何 | `09-02-create-place.json` | 8 件；18 pins 座標 |
| 首次連線 + DRC | `09-03-wire-drc.json`、`09-04-drc-detail.json` | netlist 4 網；DRC false — 3 × OBJECTOUTSIDESHEET（H2 超頁界 x>1170） |
| 清除重擺 | `09-05-cleanup.json`、`09-06-compact-wire-drc.json` | 8 件重擺 x=100…960；DRC **true**、0 violations；netlist 4 網；BOM 8 件（LCSC 料號） |
| PCB | `09-07-pcb.json` | outline 1181×787 mil（29.997×19.990 mm）；imported true；8 件擺位；autoroute completed；pcb DRC **true**；nets 4 |
| reload readback | `09-08-close.json` → `09-09-open-reload.json` → `09-10-reload-readback.json` → `09-11-close2.json` | 原理圖 DRC true、netlist 4、BOM；PCB DRC true、8 件位置一致、4 nets |
| 盲審 | 獨立 verifier agent（BlindReview09，4m46s） | Stage A **PASS**；Stage B **PASS on requirements / PARTIAL on layout-reference** |

## Netlist 對賬（需求 vs 成品）
- `5V`: H1-1, C1-1, U1-3 (IN)
- `3V3`: U1-4, U1-2 (OUT), C2-1, C3-1, R1-2, H2-1
- `GND`: H1-2, C1-2, U1-1 (ADJ/GND), C2-2, C3-2, D1-2 (K), H2-2
- `LED_A`: R1-1, D1-1 (A)
- 18/18 pin 有網，冇多餘網。

## 盲審要點（非阻塞）
- A-4：C1/C2 係 10V X5R 0603 10uF，5V 偏壓下有效容量會跌（未做 derating 記錄）。
- B-2：證據冇 itemized DRC 報告／未布線數／outline 尺寸欄（要靠讀 `.epcb2` 佐證）。
- B-3：5V/3V3/GND 全部 10 mil 線、冇銅皮；GND 得 1 個 0.305 mm via（≤200mA 可接受，但唔符 layout-reference 嘅電源／回流建議）。
- B-4：C1 距 U1 IN 約 11 mm、C3 距 U1 OUT 約 6 mm，可再收近。
- B-5：冇逐層視覺／工整度 review 同 Gerber/render 證據。
- B-6：專案殘留空 PCB2 + Panel1。
- B-7：GND 回流靠單一 via。

## 待辦
- placement checker：easyeda-agent 嘅 Go CLI（`easyeda`）未裝，機器檢查未做；已用盲審 Stage B 對 pcb-layout-design 規則做人手對照。
- Wed 確認 L1 分級同假設（`design/requirements.md`）。
