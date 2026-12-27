# 3V3 LDO 小板 — PRD（人讀版）

- 版本：v1.0（2026-12-26）
- 分級：L1（假設已記錄）
- 狀態：`live-verified`（2026-12-26）

## 1. 一句講晒
一塊 30 × 20 mm 兩層小板：由 2P 接頭入 5V，經 AMS1117-3.3 出穩定 3V3，帶輸入／輸出電容同一個紅色電源指示燈，再由 2P 接頭出 3V3。原型測試用。

## 2. 用戶故事
- 我有一條 5V（USB 或實驗電源），想插落細板即時攞到乾淨 3V3，唔想拖住成塊開發板。
- 我想一眼睇到 3V3 有冇電（LED 亮）。
- 我想直接買料焊，所以 BOM 要有 LCSC 料號。

## 3. 介面
| 接頭 | 腳 | 意義 |
|---|---|---|
| H1 PH2.0-2P（輸入） | 1 | 5V |
| H1 | 2 | GND |
| H2 PH2.0-2P（輸出） | 1 | 3V3 |
| H2 | 2 | GND |

## 4. 電氣規格
| 項目 | 值 |
|---|---|
| 輸入 | 5V（假設 ≤ 200 mA） |
| 輸出 | 3.3V，最大 200 mA（假設） |
| 穩壓 | AMS1117-3.3（SOT-223，壓差約 1.1V） |
| 輸入電容 | C1 10 µF 0603 |
| 輸出電容 | C2 10 µF 0603 + C3 100 nF 0603 |
| 指示 | 3V3 → R1 1 kΩ → D1 KT-0603R 紅 LED → GND（網名 `LED_A` 喺 R1 同 D1 之間） |

## 5. 網表（成品回讀）
| 網 | 節點 |
|---|---|
| `5V` | H1-1, C1-1, U1-3 (IN) |
| `3V3` | U1-4 (OUT), U1-2 (OUT), C2-1, C3-1, R1-2, H2-1 |
| `GND` | H1-2, C1-2, U1-1 (ADJ/GND), C2-2, C3-2, D1-2 (K), H2-2 |
| `LED_A` | R1-1, D1-1 (A) |

## 6. 機械
- 板尺寸：≤ 30 × 20 mm（實際 1181 × 787 mil = 29.997 × 19.990 mm）
- 層數：2 層（TOP / BOTTOM）
- 元件：8 件，全放 TOP 面；接頭 H1/H2 靠板邊

## 7. 驗收（已做）
- 原理圖 DRC：pass（0 violations）
- Netlist：4 個網同上面一致（18/18 腳都有網）
- BOM：8 件、LCSC 料號齊（見 `BOM.md`）
- PCB：autoroute completed、DRC pass、4 nets、8 件
- reload readback：一致（`evidence/09-10-reload-readback.json`）
- 盲審：Stage A PASS；Stage B PASS on requirements / PARTIAL on layout-reference（見 `issues/09` 同盲審輸出）

## 8. 假設（L1）
- 電流 ≤ 200 mA；無 EMC、散熱、外殼要求；室溫；無塵。
- 連接器用 PH2.0-2P。

## 9. 已知改善項（盲審 B-2…B-7，非阻塞）
- 電源／地走線係 10 mil 幼線、無銅皮、GND 得 1 個 via（≤200mA ok，但唔算 layout-reference 完整）。
- C1 距離 U1 IN 約 11 mm、C3 距離 U1 OUT 約 6 mm（可再收近）。
- 冇逐層視覺／工整度 review 同 Gerber/render 證據。
- 專案殘留一個空 PCB2 同 Panel1。
- 未做：itemized DRC 報告、未布線數統計。

## 10. 變更記錄
- v1.0 2026-12-26：首版（ticket 09 真實設計首跑）。
