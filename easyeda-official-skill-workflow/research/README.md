# PCB 工作流研究 Swarm — 整合摘要（2026-12-26）

8 路研究（hy4-flash-free 被 OpenCode Go 拒 → 改用 `task` kind = deepseek-v4.1-flash 完成；原始報告見 `raw/01`–`08`）。
每節標明對我們 EasyEDA Pro CLI（`eep`）pipeline 嘅影響。

## 0. 一句總結
- 業界／研究共識：**LLM 負責計劃、選料、網表；確定性引擎負責畫圖、量度、檢查**。DRC clean ≠ 設計正確（DeepPCB：97% 連接且 DRC clean 但只有 31% 達到 107 項工程準則；EDA Bench 最強配置 1.48%）。
- EasyEDA 官方自己就係 CLI-first（v4.1.70+）：session → `invoke` JS → Source API → barriers → save/reload readback；`run-api-gateway` v2 已係次要。
- 我們已有嘅 guardrails 方向正確，要補：**網表意圖 gate（1-pin net fail、expected-nets diff）**、**PCB 幾何 lint（DRC 盲點）**、**去耦／via 數字規則**、**autoroute 只做輔助**、**輸出 readback／diff**、**JLCPCB BOM/CPL 契約**。

## 1. 別人點樣做 agent 式 PCB 工作流（raw/01、02、03）
| 項目 | 觀察 | 對我們 |
|---|---|---|
| Gordian-EDA agent | 只出 netlist + 布局樹 → 編譯 `.kicad_sch` → 確定性 placement + Freerouting + KiCad DRC；7 個工具；finish gate 要 build/ERC/視覺 review ≥8/10 | 跟：輸出網表／意圖，唔好叫 LLM 手算座標 |
| Copperpour / easyeda-copilot / easyeda-mcp(s) | MCP 係常見整合層；Sequence: `SCOPE → SELECT → OPEN → INSPECT → MUTATE → WAIT → VERIFY → DECIDE → STOP` | 我們 `/easyeda` 順序一致；加入 DECIDE/STOP 步驟明列 |
| EasyEDA 官方 AI demo | 提示 → project → sch → 選料 → PCB → import → place/route → DRC 0 → Gerber/BOM/PnP；294 parts / 96.5×49.5 mm / 4 層；ness 手動 review 提示 | 大板要分批 + barriers；最終報告人審 |
| atopile / JITX / SKiDL / tscircuit | 代碼定義硬件；validator（atopile 15 類製造規則 + IPC-2221）；layout 仍然係難點 | 參考其 validator 規則清單 |
| EDA Bench / PCB Gym / DeepPCB | 35 題 KiCad benchmark 最強 1.48%；PCB Gym 32.1% DRC-valid+routed；常見錯誤：電源 rail 當信號線布；pin 映射錯 76/99 | 必須有 pin-level netlist 語意檢查 |

EasyEDA 文檔陷阱（raw/03，community 實測 3.2.x，版本要 pinned 再驗）：
- `ok:true` 只代表 code 行完；`pcb_import_changes` true 但 0 件、`document_load_from_file` 寫得 25/477 wires 等。
- Net ports 大規模合併錯網（149 件 / 109 net 有 5 網錯；用 flags 修）。
- schematic DRC 異步、只 count；geometry Y 向下；唔好自己計 pin 座標。
- PCB state 同規則可能唔同步（layerStatus 0、stackup stub）；via 改 size 被四捨五入。
- Autoroute 部分網會搞差；power 被收窄到 0.091 mm；FreeRouting 會 hang／丟 15 網。
- Export：Gerber 要明示 layer list；BOM/PnP 係 UTF-16LE TSV（有時副檔名 .csv 係 XLSX）；plated drill 會重數 via。

## 2. 必守規則（數字）(raw/04、05、06)
- **IPC-2221（1oz、10°C rise）**：1 A→0.30 mm 外層／0.78 mm 內層；2 A→0.78/2.03；3 A→1.37/3.56；5 A→2.77/7.19。TI AN-1149：≥15 mil (0.381 mm)/A。
- **Via 電流**：0.3 mm hole/25 µm ≈ 0.84 A@10°C；1 A→2 via、3 A→4、5 A→6。唔用單一 via 做電源／地回流。
- **去耦**：TI 要求 cap-to-IC loop 電感 <1.5 nH；唔共享 via；Xilinx 數據：double side vias 0.4 nH vs 長線 4 nH；cap 距離 <15 mm（Altium checklist）。
- **MLCC DC bias**：Samsung CL10A106KP8NNNC (0603 X5R 10V 10µF) 喺 5V 只剩 ~2.8 µF（−72%），worst-case ~2.2 µF。→ 5V rail 用 16V/25V 或 0805/1206。
- **AMS1117**：datasheet 要求輸出電容，**22 µF tantalum** 可蓋所有情況；純 MLCC 低 ESR 可能振盪；tab = VOUT。
- **5V 去耦**：100nF 每電源腳就近 + 10µF 大電容；熱迴圈面積細。
- **地／回流**：2 層板其中一面連續 ground；return path 唔好跨 split；每個 GND pad 獨立 via；唔好共享返去 decouple via（Hartley／Microchip）。

## 3. 常見失誤同 checklist（raw/06）
- DRC 唔會捉：網表漏網（0 unconnected 但 pad 冇連）、跨頁同名網、1-pin net、silkscreen 極性錯、via-in-pad 漏塞、copper pour 未 refill／斷開、crystal 鏡像、TVS 放錯位。
- 規則：**1-pin net fail**；schematic↔PCB↔BOM↔pinmap 網表 parity；refdes 唯一；每個 rail 有 test point；fiducials；pin-1 legible；polarity marker；USB 90Ω 差分、長度匹配；crystal+load caps 貼近並 guard；TVS 放 connector 邊；via-in-pad 未塞唔准。
- Bring-up 設計時就要有：test points、debug header、每 rail current limit。

## 4. Autorouter / auto-place 現實（raw/07）
- 主流唔依賴全板 autorouter：KiCad 咁樣只有 interactive router；Freerouting 2.5：25 塊公開板只有 11 塊全通、2 塊 0 open + 0 DRC。
- EasyEDA JRouter/HRouter 官方自稱 2000 pins 20 分鐘 ≈ ≥90% 完成、≤10 DRC；`ignoreNets` 建議跳過 GND 最後 pour。
- **規則**：手動／程式擺位（電源電路先）→ 先定 net class（power 寬、GND ignore、clock／analog／high-speed 排除）→ 手動布關鍵網 → autoroute 只跑低速 → post-fix（refill、via-in-pad、silk、cleanup）→ 用自己指標（airwires、DRC、via 數、track length）驗收。
- Auto-place：KiCad 嘅只係「排好唔重疊」，唔係電氣上嘅擺位。

## 5. Hardware CI / 驗收 gate（raw/08）
- 門檻次序：ERC → DRC（含 `--refill-zones`）→ fab-rule DRC → 輸出（Gerber/drill/BOM/CPL）→ **readback + diff 上一版** → 人 review → tag →（有實板後）HIL。
- 輸出要重算／再解析：gerber/drill、BOM↔CPL↔schematic coding、IPC-D-356 parity、BOM/CPL position/footprint/value。
- JLCPCB 落單唔好用 silent order-URL API；只 export + 人 click。
- Warnings 唔好照殺：artifact 全留，gate 只 fail errors。

## 6. JLCPCB / LCSC 契約（raw/04）
- 1–2 層 1oz：trace/space 0.10/0.10 mm；4+ 層 0.09/0.09；2oz 2L 0.16/0.16。
- Via：min hole 0.15 mm；recommended diameter 0.25 mm；annular ring rec 0.25 mm／absolute min 0.18 mm（2 層）。
- Copper-to-edge routed ≥0.2 mm；V-cut ≥0.4 mm；assembly body ≥2.5 mm。
- Silkscreen stroke ≥0.15 mm、height ≥1.0 mm、≥0.15 mm from pads。
- BOM/CPL：case-sensitive 唯一 refdes、≤200 refs/line、一個 CPL 包兩面、mm、≥0.2 mm 間距。
- Economic PCBA：單面 2/4/6 層、0.8–1.6 mm、0402 min、0.4 mm pitch；Standard 雙面、01005、0.35 mm、1–32 層。
- 費用：Economic $8.18 setup + $3.07/extended part；Standard $25.56 單面 setup + $1.53 feeder/part。Basic parts 免費 feeder。
- 常見 hold：缺 paste layer、outline 重疊、slot 圖層錯、BOM/CPL refdes 大小寫唔對、缺 MPN/LCSC code、旋轉零點錯。

## 7. 對我們 pipeline 嘅直接改動（已寫入 `docs/pcb-design-guardrails.md`）
1. **網表意圖 gate**（新）：expected-nets diff、fail on any 1-pin net、schematic↔PCB↔BOM↔pinmap parity。
2. **PCB geometry lint**（新）：唔止官方 DRC；要檢查 segmented trace/zero length/T-junction、trace 過 component、return via 距離、copper pour 連續性/neck width、via-in-pad。
3. **數字化電源規則**：每條 power net 要填 current → width（IPC-2221 表）、via 數、去耦電容有效容量、cap-to-pin 距離。
4. **Autorouter 只做工具**：GND ignore + 最後 pour；net class 先定；post-fix 要有自己 airwire/DRC 統計。
5. **輸出 readback + diff**：reload project 讀回 netlist/BOM/PCB，對上一版 diff。
6. **EasyEDA CLI 陷阱**入 runbook：`ok:true` ≠ 成功；大型 net ports 會錯網；DRC 異步 count-only；export encoding/layer list 要 verify。

## 8. 2026-12-27 Keenable 補充搜索
- EasyEDA Pro 有 GUI「Sketch Auto Component Placement」；CLI 有 `pcb_Document.startAutoLayout()` 作業模型（v4.1.79+）同 `autoLayout()` 阻塞版；官方 CLI guide 仍叫用家自己計座標（document-layer APIs）。
- 實測副本：`research/auto-place-test/` — 1 秒完成、8 件搬到新位置、connector 被搬離板邊、舊走線 → DRC false（Clearance Error + Connection Error）。用法：只做 seed，之後人手校正 + 清線 + 重布。
- 外部 placement 方法：Vulcan's Trials（schematic functional cluster + decap binding）、CadMust-Neo（simulated annealing）、fieldratchet（Kuramoto）。
- 合併版 JLCPCB DFM 文件：`docs/pcb-dfm-jlcpcb.md`；數字 JSON：`docs/pcb-numbers.json`；guardrails §16–17。

## 9. 2026-12-27 補充：Keenable + Parallel MCP（placement 規則）同 vision check
- 用 Keenable MCP（`search_web_pages`）+ Parallel MCP（`web_search`）並行搜差分對／SPI／電感／晶振，數字已入 `docs/pcb-numbers.json` → `placement_interface_rules` 同 `guardrails.md` §18–19。
- 重點：USB2 差分 90Ω ±10%、skew ≤0.25 mm（高速）或 ≤1.27 mm（保守）；SPI 50Ω、等長 100 mil、串聯電阻 22–33Ω 距 driver ≤5 mm；buck 輸入電容距 VIN ≤3 mm、SW path ≤4 mm/面積 ≤100 mm²、電感下無銅；晶振走線 ≤5 mm、load caps 貼 crystal、每 mm 0.3–0.5 pF stray、C0G/NP0 ≤2%。
- Vision check：截圖後見舊走線殘留（橫穿 U1）、藍色 airwire、C1/C2/C3 全排 U1 右側（C1 唔貼 5V pin）、H1/H2 被搬離邊、電容被自動轉向、絲印擠。詳見 `auto-place-test/README.md`。

## 10. 樣本資料可靠性備註
- 論文／benchmark 數字（EDA Bench 1.48%、DeepPCB 31%、PCB Gym 32.1%）係 leaderboard snapshot，會過時。
- EasyEDA community traps（daishuge/pcb-skill）係 3.2.x 實測，4.1.128 未全部覆核；已記「版本 pinned 再驗」。
- Keenable MCP 已喺 `~/.zshrc` 有 key 但 `o2ctl` mount 被配置檔 env 替換擋（認證失敗）；本次用內建 `web_search` 完成研究。
