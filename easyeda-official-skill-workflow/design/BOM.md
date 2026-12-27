# 3V3 LDO 小板 — BOM（LCSC / JLCPCB 真料號）

來源：工程內 `sch_ManufactureData.getBomFile(..., 'csv')`（系統庫供應商欄位），2026-12-26 回讀。全部零件來自 EasyEDA 系統庫（LCSC 料號）。

| # | 位號 | 數量 | 規格 / Value | 型號 (MPN) | LCSC 料號 | 封裝 | 備註 |
|---|---|---|---|---|---|---|---|
| 1 | C1, C2 | 2 | 10 µF | CL10A106KP8NNNC | **C19702** | C0603 | SAMSUNG，X5R 10V ±10%（見盲審 A-4：5V 偏壓下有效容量會跌） |
| 2 | C3 | 1 | 100 nF | CL10B104KB8NNNC | **C1591** | C0603 | SAMSUNG |
| 3 | D1 | 1 | LED 紅 | KT-0603R | **C2286** | LED-SMD_L1.6-W0.8-R-RD | KENTO |
| 4 | H1, H2 | 2 | PH2.0-2P 2P 連接器 | PH2.0-2P | **C9900095162** | CONN-TH_2P-P2.00_BOSSIE_BX-PH2.0-2PZZ | 直插 |
| 5 | R1 | 1 | 1 kΩ | 0603WAF1001T5E | **C21190** | R0603 | UNI-ROYAL 厚聲 |
| 6 | U1 | 1 | AMS1117-3.3 | AMS1117-3.3 | **C2992570** | SOT-223-3_L6.4-W3.5-P2.30-LS7.0-BR | 國芯佳品 |

合計 6 個料號、8 件。

原始 CSV：`evidence/09-06-compact-wire-drc.json`（`bom`）／`evidence/09-10-reload-readback.json`。
