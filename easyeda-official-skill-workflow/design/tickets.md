# 3V3 LDO 小板 — Build tickets（chunk by chunk）

流程：PRD → BOM → 以下 chunk（逐個 invoke + 驗證）→ PCB layout。
今次 ticket 09 係 L1 一次過起稿；下面係標準 chunk 切法同每個 chunk 嘅可驗證完成條件。下次照跟（原理圖 chunk 之間都要 DRC 0 error）。

| # | Chunk | 內容 | 完成條件（可驗證） |
|---|---|---|---|
| S1 | 電源輸入 | H1 PH2.0-2P + C1 10uF，網 `5V` / `GND` | 回讀 H1/C1 位置同 pin 幾何；網表出現 5V: H1-1, C1-1 |
| S2 | 穩壓核心 | U1 AMS1117-3.3 + C2 10uF + C3 100nF；網 `5V`/`3V3`/`GND` | U1 四腳（IN/ADJ-GND/OUT/OUT）全部有網；網表 5V: +U1-3；3V3: U1-2,4, C2-1, C3-1 |
| S3 | 指示燈 | R1 1k + D1 KT-0603R；網 `3V3`/`LED_A`/`GND` | R1-1↔D1-1 同網 LED_A；D1-2(K) 接 GND |
| S4 | 輸出接頭 | H2 PH2.0-2P；網 `3V3`/`GND` | H2-1=3V3、H2-2=GND |
| S5 | 原理圖收尾 | 全部件擺位喺 A4 頁界內（x ≤ 1170） | `sch_Drc.check` → true、0 violations；netlist 4 網；BOM 8 件；save → reload → readback |
| P1 | PCB | 板框 30×20 mm（1181×787 mil）、importChanges、擺位、autoroute、save | pcb_Drc true；nets 4；8 件位置回讀齊；reload readback |
| V1 | 盲審 | 獨立 session 只睇 PRD + 成品 + 證據 | Stage A PASS；Stage B 列 gaps（見 `issues/09`） |

最後一步 V1 嘅 blind review 結果：Stage A PASS；Stage B PASS on requirements / PARTIAL on layout-reference（非阻塞改善項見 PRD §9）。
