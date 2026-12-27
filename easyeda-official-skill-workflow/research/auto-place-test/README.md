# Auto-placement 測試 + Vision check（3V3 LDO 副本）

日期：2026-12-26/27　對象：`3V3 LDO 2626 autolayout-test`（09 專案副本）

## 測試步驟
1. 複製 `3V3 LDO 2626` → `3V3 LDO 2626 autolayout-test`。
2. `eep open --path … --headless true`，開 PCB tab。
3. `eda.pcb_Document.startAutoLayout()` → `getAutoJobStatus(jobId)` 輪詢 → completed。
4. `eda.pcb_Document.save()`；`pcb_Drc.check()`。
5. 截圖：`pcb_Document.zoomToBoardOutline()` → `dmt_EditorControl.getCurrentRenderedAreaImage(tabId)` → PNG。

## 結果數字（`02-autolayout.json`、`03-drc-after.json`）
| 項目 | 值 |
|---|---|
| job | `autoroute-1`，state `completed`，progress 100 |
| 時間 | 約 1–2 秒（t=0 running 50 → t=1 completed 100） |
| 搬動件數 | 8/8 |
| 原位置 | C1(300,-400) C2(880,-400) C3(880,-600) D1(400,-600) H1(150,-150) H2(1030,-150) R1(590,-600) U1(590,-400) |
| 新位置 | C1(775,-443) C2(860.6,-443) C3(946.2,-443) D1(402,-431) H1(818,-646) H2(316,-646) R1(406,-291) U1(588,-375) |
| 之後 DRC | `false`（Clearance Error: SMD Pad to Track；Connection Error: 3V3） |

## Vision check（`04-pcb-autoplaced.png`、裁圖 `04b/04c`）
| 觀察 | 判斷 |
|---|---|
| 粗紅舊走線仍留住，橫穿 U1 body／焊盤同其他位置 | ✗ 殘留舊線 → 短路／clearance 風險（DRC fail 主因） |
| 藍色 airwire 仍跨板連接焊盤 | ✗ 未布線 |
| C1/C2/C3 排成一行喺 U1 右側（x 775–946；距 U1 約 190–360 mil ≈ 4.8–9.1 mm），C1 輸入電容唔係貼 U1 5V 腳（pin 3 喺下排） | ✗ 去耦唔貼 pin |
| 電容被轉成垂直方向（原本水平） | ! 方向由 auto layout 決定，唔識電氣群組 |
| H1/H2 都被搬去底部（y=-646，離底邊約 141 mil ≈ 3.6 mm），唔係按 connector 貼邊意圖 | ✗ connector 要人手放返板邊 |
| R1/D1 喺 U1 左側上下排（x≈402–406） | ~ OK 但要重連線 |
| U1 焊盤：4=3V3 (tab)、1=GND、2=3V3、3=5V | ✓ 邏輯與網表一致 |
| 絲印：C1/C2/C3 字樣較擠，部分近焊盤 | ! 要重新整理 |

**結論**：`startAutoLayout()` 可做自動 placement seed，但唔可以當成品。流程：auto layout → 規則擺位（connector 貼邊、cap 貼 pin、差分對/SPI/晶振/電感跟 §18）→ 清舊走線 → autoroute 低速 net → save → DRC → **vision check 再截圖** → 人審。

## 建議之後做
- 寫一個 rule-based placement script（讀 netlist：connector→edge；每粒 cap→最近 IC 電源 pin；晶振/crystal→IC pin 5mm 內；電感→SW pin 4mm 內；差分對→並行走線）。
- 每次 auto place 後截圖存檔做 vision check 證據。
