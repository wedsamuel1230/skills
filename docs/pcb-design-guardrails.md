# PCB Design Guardrails — AI 必須逐條答（送板前）

> 由 2026-12-26 ticket 09 盲審（B-2/B-3/B-4/B-5/A-4）觸發：呢啲唔係「改善項」，係 AI 設計時必須遵守／必須寫低理由嘅規則，否則會畫錯板甚至要報廢。
> 每條都要有**證據或理由**；答唔到就停低，唔好落單。

## 0. 幾時讀
- 任何 EasyEDA／PCB 設計，喺**擺位前同送板前**各讀一次。
- EasyEDA 流程入口：`easyeda-official-skill-workflow/RUNBOOK.md` §7；`/easyeda` command。

## 0.1 v3 硬規則（2026-12-27，四道 Gate；同後文舊數字衝突時以本節為準）

> 依據：`memory-bank/plans/2026-12-27-pcb-workflow-v3/research/feedback-2026-12-27.md` + 7 篇 v3 research notes；機器可讀版 `docs/pcb-numbers.json`；Gate A 表範本 `easyeda-official-skill-workflow/templates/RULES.md`；S/T 票範本 `.../templates/tickets.md`。Gate D/流程工具：官方 `easyeda-enhanced-pcb-skill` 的 `acute_angles.py`、`fanout_gate.py`、`pair_inventory.py`/`hs_review.py`、`copper_corners.py`/`pour_delta.py`；Gate B 用官方 `easyeda-schematic-review-skill`。`spice-model-skill` optional（預設 waiver：datasheet 曲線 + 規則表；有歧義才用）。

| Gate | 幾時 | 產出 | 過關條件 |
|---|---|---|---|
| **A** | 原理圖之前 | `design/RULES.md`（依 `templates/RULES.md`） | 規則表每行有 class H/P/M、status、來源 URL/datasheet page、方法、證據 path、fail action：疊層/net class、去耦/strapping 距離、via/電流、電源寬、USB port/speed/impedance truth、天線 keepout（module datasheet **+ hardware design guidelines**）、per-board strapping 表、S1 五區 rect + title-block bbox 來源、按鍵/debug 目標。缺 keepout/datasheet/方法 = STOP，唔准估或縮 keepout |
| **B** | PCB 之前 | S1–S6 證據 + `evidence/B-gate.json` + netlist/BOM | S1 五區；S2 label overlap = 0（量到或 PENDING，唔准當 PASS）、一 net 一名、NC/power 慣例；S3 strapping 表對 netlist；S4 保護清單（5V fuse、CC1/CC2 5.1k、ESD 貼 J1、LDO caps 跟 datasheet、EN RC、test points）；S5 title-block intrusion = 0（用實測 bbox，先查）＋對齊例外；S6 expected-nets diff 0、**1-pin net = fail**、schematic↔PCB↔BOM↔pin-map 一致、BOM 真 Cxxxxx、itemized DRC error 0/warning 逐個記錄、`checkComponentOverlaps` unchecked = 0、review coverage/skipped rules 有報、獨立 blind netlist review |
| **C** | 擺位後、走線前 | T1–T3/T6–T7 證據 + placement JSON + checker + render | auto-layout 只做 seed；天線 keepout/clean zone 所有層零入侵（方法具名）；cap/strapping 電阻量 pad→pad；按鍵同邊 + pair/gap/edge/finger-access 測試；header/debug/test-point 位置；清舊走線；placement checker ERROR 0；vision check |
| **D** | 走線後、交付前 | T4/T5/T8 `evidence/*lint*.json` + blind review | 除 itemized DRC/airwire=0 外：90° 轉角 = 0（只准標明 tuning arc）、acute/copper corner、via 總數/每訊號網/預算、電源寬、USB skew/via/corridor/參考平面、GND pour net + stitching 數量/最大 nearest-neighbor/keepout 0/pair-corridor 0/islands、pour refill 後再查 keepout、重複/殘留段、baseline diff；DRC clean 但 lint fail 不准交付 |

### 數字規則（v3；provisional threshold 可在 Gate A 用書面理由 override）

- **45° 走線**：預設常規引擎 + `cornerStyle: DEGREE_45`；ultra-fast（`optimization:2`）必須完整 `engineConfig`（classes/pairClasses/layers/skipNets）；禁止裸 `startAutoRouting({optimization:2})`。證據記錄引擎/參數，並由回讀座標統計相鄰段角度。
- **Via 預算**：訊號每 net ≤2 via；USB pair 2 層預設 **0 preferred**、無理由 ≤2/trace、書面理由 ≤4/trace，D+/D− via 數/型號/位置對稱，layer transition 旁要成對 GND return via。GND stitching/thermal/power-return via 另計（唔計入 signal budget）。全板 via 總數同上一版 diff，升幅 >20% 要解釋。電源/GND via 要跟電流：0.3 mm hole ≈0.84 A@10°C；1 A→2 via、3 A→4 via；唔准單 via 做 power/GND 回流。模組 EPAD via 陣列跟 datasheet，無散熱/RF 理由唔加密。
- **去耦**：100 nF pad→目標 IC 電源 pad **≤3 mm（目標 ≤2 mm）**，同層優先，唔共享 via；10 µF+ **≤5 mm**；LDO 輸入/輸出電容 **≤3 mm**；每粒 cap 標明服務邊個 pin；用 pad 座標量，唔用元件中心。
- **USB D+/D−**：Gate A 要指名實際 port/speed（ESP32-S31 GPIO33/34 USB Serial/JTAG = FS；USB_DP/DM pins 44/45 = HS OTG）同 `impedance_controlled` 真相。USB 2.0 目標 90 Ω ±15%（受控 stackup 設計目標 ±10%）。**2 層 1.6 mm 預設 waiver = 唔控阻抗**：只接受 ≤12 Mbps FS，project 長度目標 ≤25 mm（peripheral FS vendor limit ≤100 mm；超過要 4-layer 控阻抗或 vendor deviation record）、並行、連續 GND reference、底層唔可以橫穿。Skew **0.25 mm 係 project target，唔係 USB spec**；FS 可書面 waiver 至 **≤1.27 mm**，>1.27 mm = fail。Pair corridor：active reference plane 上距 pair 邊 **1.5× trace width** 內唔准有 via/anti-pad void，D+/D− 中間唔准有 via；刻意放喺 layer-transition signal via 旁邊、對稱嘅 GND return via 係要求（唔喺 pair 中間）並可豁免 corridor 檢查；datasheet/vendor 建議嘅 pair 上元件 SMD pad void（如 series R/ESD）亦列明豁免，但 via/anti-pad void 仍要計。唔准喺 uncontrolled 2 層聲稱 90 Ω/HS；HS 要 4+ 層控阻抗。先布 pair，排除出 autorouter。
- **電源線寬**（1 oz、10°C、外層）：0.5 A→≥0.20 mm，1 A→≥0.30 mm，2 A→≥0.78 mm，3 A→≥1.37 mm；內層更寬。ESP32-S31：5V 入口同 3V3 主幹 ≥0.5 mm，分支 ≥0.3 mm；開工前設 net class：`POWER_5V`、`POWER_3V3`、`GND`、`USB_DIFF`、`SIGNAL`。
- **鋪銅 + stitching**：兩層板預設底層連續 GND pour + 頂層訊號/局部電源銅；**禁止全板 3V3 鋪銅**（除非書面理由）；pour 最後做；refill→DRC→**讀 pour net 名**（唔好靠顏色）→查 islands/neck width。雙面 GND pour 必須 stitching：GND stitching via 數量、nearest-neighbor target **≤5 mm**（hard >10 mm 要書面低頻 waiver）、每個 GND pad/去耦 cap GND pad 有 via、天線 keepout/clean zone 0、USB pair corridor 0（datasheet/vendor SMD pad void 豁免見 USB bullet；via/anti-pad void 仍要計）、無 POFV 時 via-in-pad 0。5–10 mm 係 starting grid 唔係標準；RF/clock fence 跟 frequency rule 或 module reference design。Stitching/thermal via 唔計入 signal via budget。
- **Strapping/pull 電阻**：每塊板喺 Gate A 由 MCU datasheet 產生 strapping 表（pin、default、要唔要 pull、值、datasheet page、expected net），唔准照抄另一塊板；≤5 mm pad→target pin；每粒有明確 net，除非 datasheet 准 floating 否則唔准 NC。ESP32-S31 只係例子：GPIO36 10 kΩ→3V3、GPIO37 10 kΩ→GND 或註明狀態、GPIO60/61、EN/BOOT。
- **按鍵人體工學**：SW1/SW2 同一板邊；pair centre ≤30 mm（heuristic）**同** body edge-to-edge gap ≥6 mm（target 13 mm，standard-backed）；edge distance target ≤5 mm，只在板邊有 overhanging connector/module 且 finger/chord tests 過時可有條件放寬至 ≤15 mm；畫 10 mm radius finger-access circle；做一手 BOOT-hold + EN-press chord test 同 mated-header/enclosure 相片；EN/BOOT label 清楚。
- **Debug/test points**：debug header 貼板邊有 probe/cable 位（dual-row 20-pin even pins 向板邊、距 MCU ≤75 mm、shrouded/keyed 優先）；5V/3V3/GND/EN/BOOT/UART0 TX/RX 每項至少一個有標示可觸及 test pad；pad ≥1.0 mm、ICT pitch ≥2.54 mm、ICT 離邊 ≥3.2 mm（pref 3.8 mm）；寫明 probe 方法；唔准入天線 keepout。
- **天線 keepout/RF**：keepout 尺寸由 module datasheet geometry **加** hardware design guidelines clearance figure 讀出（唔可以只寫 datasheet；兩個 URL/revision 都記）；S3 WROOM-1 例 35×7 mm；S31 圖只有 Min 15 opposite feed + 6 mm depth，其餘 margin unlabelled/open（module datasheet preliminary），唔准自己作數；antenna +15 mm clean zone 零銅/線/元件、housing ≥15 mm、唔准 metal shell；antenna overhang/corner 優先，唔 overhang 就 cut 板兩側同下面；唔准居中四面挖空；唔准為 fit 而縮 keepout；IPEX 所有層清空。最後 pour 後再查；方法具名（native readback 或 Gerber/Excellon + hash），screenshot 只輔助。
- **功能分區**：電源群、USB 群、strapping 群、排針群；connector 貼邊開口向外；改擺位後清舊線；逐層視覺檢查含絲印/極性/pin-1/重疊。Schematic 五區見 §0.2。
- **Tickets/fail-stop**：S1–S6（schematic）再 T1–T8（layout）逐張做；WIP=1；每張有 `evidence/<ticket>-*.json`；fail 即停線，修好重跑該票；細板合併票要書面理由。Gate/ticket 對應範本：`easyeda-official-skill-workflow/templates/tickets.md`。
- **Starting value / UNVERIFIED**：`starting_value` 數值可在 Gate A override（記錄理由/證據）；vendor/IPC/datasheet H 約束唔准 override；eval 對 provisional 用 range/schema、對 verified constants 用 exact。API 名未經 `eep doc api` 或 live spike 驗證要標 `[UNVERIFIED]`，並寫明 fallback（Gerber + geometry scan / measured SVG bbox + visual count）；現行清單見 `pcb-numbers.json` `workflow_v3.unverified`。
- **Recurrence**：同一錯誤第二次出现，必須喺同一改動加 machine check，然後才可以刪舊文字提醒。

## 0.2 v3 Schematic gates S1–S6（Gate B；逐票驗收，fail 即停）

> 目標：schematic 唔止「連得通」，仲要審得到、睇得清、可重複檢查。詳細證據：`memory-bank/plans/2026-12-27-pcb-workflow-v3/research/schematic-layout-and-qa.md`；票契約：`easyeda-official-skill-workflow/templates/tickets.md`。

**Gate B 共同證據（缺一 fail/PENDING）：**
- Itemized schematic DRC：`sch_Drc.check(true,false,true)`（或等效）要逐條 rule 記錄；error=0，每個 warning 有處理記錄。布林 `true` 唔算證據。
- Component overlap：`sch_Document.checkComponentOverlaps()` 回讀 `uncheckedComponents` 必須為空；非空即 PENDING，唔準話清。
- Netlist/BOM：expected-nets diff = 0；1-pin net = 0（TP/ANT/單 pin connector allowlist 要事先列）；每粒 BOM line 有真 LCSC Cxxxxx；schematic↔PCB↔BOM↔pin-map 一致。
- 官方 `easyeda-schematic-review-skill` report：列出執行 coverage 同 skipped rules；有 skipped/unverified = PENDING，唔准只貼「pass」。
- 幾何量度要方法具名：label overlap / title-block intrusion 用實測 text/bbox 或官方 page SVG；估算 bbox / 未量度 = PENDING，唔可以當 0。

- **S1 功能分區**：固定五區（左上電源：J1→F1→C1→U2→C2 左至右；中：U1 module；右上：strapping/EN/BOOT R1–R4/R8/C7/SW1/SW2；右下：J2 header；左下或電源旁：USB ESD U3 + CC R5/R6 貼 J1）；每區加文字框/標題；元件唔跨區。Gate A 先聲明 zone rectangles 同允許 membership；vision/盲審 10 秒指出五區係 project heuristic + 確認，唔當標準；可用 declared rect 做 containment。
- **S2 Net label 紀律**：同一 net 只用一個名；`VBUS_IN`/`5V` 前後關係清楚；電源 net 用 power symbol、訊號用 label；label 唔壓 pin/元件框/其他 label；未用 pin 用一致 NC 標記；label overlap count = 0（實測）或 PENDING；netlist 1-pin net = 0。IPC-2612 支持一 net 一名、左至右/上至下、清楚命名；power-symbol-only 係 project convention，唔係 ERC 強制。
- **S3 Strapping 完整性**：Gate A 由 MCU datasheet 列每粒 strapping pin 嘅 default、要唔要外部 pull、值、datasheet page、expected net；逐粒對 netlist；漏一粒 = fail，唔准入 PCB。唔准用別塊板嘅 pin 清單；ESP32-S31 只係例子（GPIO36 10 kΩ→3V3、GPIO37、GPIO60/61、EN/BOOT）。
- **S4 電源/USB 保護**：F1 5V fuse（或書面 absence）、USB-C CC1/CC2 5.1 kΩ sink、ESD U3 貼 J1、LDO 輸入/輸出 caps 跟 datasheet 值/ESR、EN RC、每 rail test point；BOM 真 Cxxxxx。保護清單逐項打勾；`minimal` 唔可以作為缺保護嘅理由。
- **S5 Title block/對齊**：title-block bbox 用圖框定義或官方 page SVG 實測；bbox 內元件/label/線數 = 0；**先查此項，fail 即打回唔使睇其他**；同類元件同行/列對齊，例外逐個記錄；refdes/value 唔壓線；grid/off-grid 用 declared grid 查。對齊/間距係 style heuristic，title-block/off-grid 係可量度項。
- **S6 Netlist 盲審**：獨立 reviewer（fresh session/第二 model 更佳）只睇 requirements + schematic artifacts + evidence；expected-net diff、1-pin net、strapping 回讀、BOM 一致、五區 screenshot、label overlap、title-block intrusion 全部出示；fail 返 S 票重做，重跑 S6；唔准帶未解釋 diff 入 PCB。

## 0.3 v4 硬規則（2026-12-27；補齊極性、courtyard、額定、DFM、3D 五類缺口）

> 來源：XL1509 Buck 深批（D1/D2 方向反、C3/C4 疊位、額定未核）+ PCB workflow improvements。**v4 唔取代 v3 幾何/去耦/stitching 規則，只 добав門票同檢查；新板 ticket model = S1–S6 → T1–T10。** 機器可讀版：`docs/pcb-numbers.json` `workflow_v4`；Gate A 表 `templates/RULES.md`；票表 `templates/tickets.md`。

### 0.3.1 有極性元件 gate（S4 + T8）

- **Gate A 由 BOM 自動列極性清單**：diode、LED、electrolytic/tantalum capacitor、IC、polarized connector；唔准因為上一塊板冇 diode 就漏。每粒寫低：symbol pin-name→pad 對應、anode/cathode（或 +/−、pin 1）接邊個 net、電流方向一句（例：D1 `VIN_RAW→VIN` 防反接；D2 `GND→SW` 續流）。
- **S4 驗收**：由 netlist 讀回每粒極性元件嘅 pin-number net，再對 library symbol pin name/geometry 同 footprint pad map，逐粒打勾；唔准只對 pin number 或靠截圖三角方向。對唔上 = FAIL，唔准入 PCB。
- **T8 驗收**：layout 焊盤極性絲印（`+`、陰極槓、pin 1 點、K）逐粒對極性表；有極性元件絲印無清楚標示或俾 body 蓋住 = FAIL。schematic+layout 要同步改；唔准只焊嗰陣掉轉。
- **原因**：DRC/netlist 只查 pin-number 連通，查唔到 symbol 本身反接；係「全綠但燒板」嘅錯類。

### 0.3.2 額定對宣稱表（Gate A）

- Gate A 加表：板面宣稱（VIN min/max、VOUT、Iout continuous/peak、ambient）逐項對 BOM 相關元件額定：電容耐壓、電感飽和/額定電流、二極管 VRRM/IF、連接器電流、IC VIN max/thermal。
- 裕量起步值（`starting_value`，未真板校準）：**cap ≥ claim max ×1.25；diode VRRM ≥ claim max ×1.25；inductor saturation ≥ peak current ×1.2**；connector current 必須覆蓋 claimed peak（來源要寫）。datasheet 有更嚴要求跟 datasheet。
- 每格要有數字+出處（datasheet/MPN 頁/日期）；**空格 = 未核實 = FAIL**，對唔上就換料或降宣稱，唔准絲印寫大過元件。
- **值欄 Gate B**：schematic value field 同 display value 逐粒查；L1/R1 等空白 = Gate B FAIL，唔准「打樣先揀」。

### 0.3.3 Courtyard / 可焊性（Gate C）

- Courtyard = 本體 + 焊盤 + 裝配/手焊安全距；**任何兩粒元件 courtyard 重疊對數 = 0**（包括 connector、M3 孔/螺絲頭）。手焊 body 間距起步 ≥2 mm；高元件（電解、電感、連接器）唔准擋住細 SMD 嘅烙鐵入口；細 SMD 先焊、高元件後焊，順序寫入 assembly note。
- Gate C 擺位後、走線前查；重疊 >0 即 FAIL，唔准入走線。證據：`evidence/placement.json` 合併去耦距離表 + courtyard overlap pair 清單（座標/本體範圍）。API `[UNVERIFIED]`：用 footprint pad/body readback 或 Gerber 掃描；查唔到先註明方法 + 逐區截圖人眼確認。
- 走線後重跑 T10b；任何 edit 令 overlap 再現，返 Gate C。

### 0.3.4 DFM gate（新票 T9，T8 後、交付前）

- **DRC 先過，DFM 後跑**；順序唔准反。DRC 查電氣幾何，DFM 查工廠做唔做到、貼唔貼到、工人睇唔睇得明。
- 逐項數字入 `evidence/T9-dfm.json`，唔准一句「DFM OK」：器件方向/極性、絲印壓焊盤、絲印線寬/字高、最小線寬/線距、孔徑/槽孔、孔環、pad spacing、courtyard、元件高度表、板邊/Mark/工藝邊、body-to-edge。JLCPCB 2-layer 1 oz 起步 limits 見 `pcb-numbers.json` `workflow_v4.dfm_gate.limits`：trace/space ≥0.10 mm（設計 ≥0.15）、via hole ≥0.15/diameter ≥0.25（設計 0.30/0.60）、annular ≥0.25 recommended、silkscreen stroke ≥0.15 mm、字高 ≥1.0 mm、silk-to-pad ≥0.15 mm、copper-to-edge ≥0.20 mm。
- **severe = 0** 才可交付；warning 逐項寫「真錯已改」或「誤報理由 + 人工確認」，唔准成批 ignore。改完重跑 T9。
- EasyEDA Pro DFM 菜單/API 隨版本變 `[UNVERIFIED]`：第一次跑要截圖記錄實際菜單/報告格式；查唔到就用 DRC + 幾何/絲印 audit fallback，方法具名。

### 0.3.5 3D model check（新票 T10；Gate C T10a + Gate D T10b）

- 2D 查平面、3D 查實體：7 角度（front/back/left/right/top/bottom/oblique）截圖；實體干涉對數 = 0；connector 方向/插頭空間/線纜彎曲位；M3 孔、螺絲頭/螺絲批垂直入口唔俾高元件擋；LED/按鍵操作位；最高點 vs 外殼/疊板限高；3D/絲印極性同極性表一致。
- 每粒要有 3D model 或高度數據；缺 model 逐粒列 `missing_models` + 替代驗證（datasheet 高度 + 2D body + 標註截圖），唔准當唔存在。
- 時機：Gate C 擺位後 T10a（走線前改平）；Gate D T8/T9 後 T10b（防走線/修改後移位）。任何干涉/阻擋 = FAIL，返負責票改，重跑 courtyard+T10。
- 3D/STEP API `[UNVERIFIED]`：查 `eep doc api`/實際 render；fallback = 高度表 + 2D 幾何 + 標註截圖，方法寫入 evidence。

### 0.3.6 盲審增補（S6/T8）

- Stage A 加：極性表逐粒對 netlist（D/LED/電解/IC pin1）、電流路徑口述追一次（入口→保護→主 IC→儲能→輸出）、額定表空格 = 0。
- Stage B 加：courtyard 重疊對數 = 0、高頻環路（buck 輸入環 C-U1-D、輸出環 D-L-C）追線 + 面積、DFM severe = 0/warnings 有處置、3D 七角度齊/干涉 = 0、connector/螺絲入口逐項打勾。逐項打勾，唔准概括「睇過 OK」。

### 0.3.7 v4 ticket/gate 對接

| 位置 | 改動 | 驗收 |
|---|---|---|
| Gate A | 額定對宣稱表 + 由 BOM 生成極性清單 | 空格 = 0；每粒有來源 |
| S4 | 保護 + 極性表 netlist/pin-name 回讀 | 逐粒打勾 |
| S5/Gate B | value field/display 非空 | missing values = 0 |
| Gate C | courtyard 重疊 = 0 + T10a 3D | overlap pairs = 0；干涉 = 0 |
| T8 | 絲印極性逐粒對表 + 盲審增補 | 無極性標示 = 0 |
| T9 | DFM gate | severe = 0；warning 逐項處置 |
| T10 | 3D model check（T10a 擺位後、T10b 交付前） | 7 角度齊；干涉 = 0；缺 model 有替代 |

---

## 0.4 v4.1 補強（2026-12-27；獨立 workflow review + 用戶補充）

### 0.4.1 證據前置與狀態

- **Gate B 開工前** S1–S6 evidence 必須齊全，每份有 `board/revision/date/result/source_hash`；Gate C/D 同樣以 ticket evidence 為前置。缺一份 = `BLOCKED`，唔准口頭補或跳過。
- 狀態只用 `PASS | FAIL | BLOCKED | N/A`；每項 mandatory check 記 `check_id, board_revision, source_hash, rule_version, expected, actual, objects_checked, tool_version, evidence_file, status`。Prose「已檢查」零證據價值。
- **獨立 assertion/verifier**：`design/assertions.json` 由 spec/PRD 喺實作前寫，唔准由成品反推；deterministic verifier 對 schematic netlist + PCB pad-net + package identity + polarity chain + silk。測試 verifier 要注入 known-bad：D1/D2 反、只反 silk、C4 入 C3 envelope、wrong pour net、XL1509-ADJE1 替換、舊 Gerber ZIP；工具不可用 = `BLOCKED`，唔係 PASS。

### 0.4.2 精確 BOM identity（Gate A/B/release）

- 每行：manufacturer、full MPN、LCSC C-code、package drawing、footprint revision、electrical ratings、approved substitution list（空白 = 無批准替換）。
- 只用系列名/簡寫（`SS54`、`XL1509`）不足；SS54 SMA vs SMB 係唔同封裝，XL1509-5.0E1 ≠ XL1509-ADJE1。
- Gate B 同 release 前對照採購/assembly BOM 精確一致；任何替換要重新行受影響 gate，唔准靜默換料。

### 0.4.3 極性完整鏈

- 預設**所有元件有極性**，只有已證明無極性嘅 allowlist（電阻、MLCC、無極性電感、test point）豁免；清單要包括 TVS、MOSFET、BJT、電解/鉭、二極管/LED、IC、極性連接器。
- 每粒 check 整條鏈：datasheet terminal → symbol pin name/number → footprint pad number → pad net → package physical orientation → exported silk marking → assembly placement/rotation。
- 只改反絲印方向都必須 FAIL（JLCPCB assembly 以絲印為準）；S4 netlist-only 唔夠。

### 0.4.4 Courtyard / 操作距離修正

- **硬規則**：courtyard/body envelope 重疊 = 0（body + pads + datasheet max dimensions + tolerance/assembly envelope）。
- 2 mm body gap 只係**非關鍵元件建議值**；高頻環路（輸入電容/U1/D2）同去耦元件以電氣距離優先，但要寫明焊接次序同烙鐵入口；唔准為 2 mm 拉大 hot loop。
- T10 要模型覆蓋 + connector mating + screw head/tool + assembly tolerance，唔係六張靚圖。

### 0.4.5 Worst-case operating envelope（Gate A/B）

- min/nominal/max 矩陣：terminal VIN、D1 後 VIN、VOUT tolerance、load 0→max、ambient、startup、hot-plug/transient、ripple、inductor peak。
- MLCC 用 DC bias 後 effective C；tantalum 電壓裕量 ≥2×（起步值）；inductor peak = `Iout + ΔI/2`，計 tolerance 同 IC current limit；加 IC/diode 功耗/溫升、電容 ripple current。
- 低輸入：`VIN_min_terminal − D1_Vf − dropout ≥ IC datasheet min input`；8 V 輸入要明計。No-load regulation 唔可以由 datasheet 有載範圍推定。

### 0.4.6 Power-layout review（switching power 必做）

- 3 mm cap 規則/有 pour 唔等於過關；要出示實際 commutation loop（local Cin → U1 switch → catch diode → Cin GND return）、每層 GND 回流、SW 銅面積、FB pickup/分隔、input/output cap current path、U1/D2 散熱。
- loop area 要有數值上限或 ≤ reference design；唔准「同上一版比」而無 pass/fail。

### 0.4.7 Interface contract

- 每個對外 connector 由 **mating-side** 圖核 pin map、voltage/current domain、direction、powered/unpowered backfeed、combined pull/state、interchangeability/reverse insertion。
- 相同 J1/J2 header 要有 keying/不同 connector 或書面機械/wiring risk control（24 V 入 J2 會打 FB/VOUT）。

### 0.4.8 製造包與首次上電

- **Sequence**：T8 DRC/lint → T9 DFM（candidate Gerber/drill，clean revision dir）→ T10b 3D → T11 final package verification/release → Gate D sign-off → T12 first article（post-fab）。
- **任何 layout/copper 改動**令 T8/T9/T10 證據失效，由 T8 重跑。T11：`saveFileToFileSystem` 遇已存在檔會回 false，要驗 return + readback hash；核 layers/outline/PTH/NPTH/mask/paste/silk polarity；DFM 對 exact package；truncated/unrecognized report = `BLOCKED`；本機無 JLCDFM = `BLOCKED`（如實記錄，唔准作 pass）。Release 後唔准 regenerate。
- **T12 首次上電**：斷電量 resistance/continuity + diode check → 限流電源由低壓起 → 空載 VOUT → 逐級加載記錄電流/溫度 → EN shutdown/restart → ripple/SW overshoot（具名 probe 法）→ U1/D1/D2/L1 熱 → 實際 integration。任何極性修正由第 1 步重做。TP1 喺 D1 之後，唔好經 TP1 bypass 保護；XL1509 EN active-low。未過 T12 唔准聲稱「板行得」或量產。
- **Profiles/severity**：`passive_carrier` / `digital_module` / `switching_power` / `rf_high_speed`；switching power 強制 polarity chain、ratings envelope、power-layout review、first-article。非高速 90° = advisory；stitching 按回流路徑覆蓋而唔係均勻 grid；trace width 要 current/copper/length/layer/temp/voltage drop 輸入；USB 90 Ω 只喺有 USB 時適用。Gate A 要記 profile/severity。

---

## 1. DFM — JLCPCB（必須對實際 capabilities 查，唔好靠記憶）

用 `jlcpcb` skill（`~/.omp/agent/skills/jlcpcb/SKILL.md`）同其 capabilities 表核對；板廠規則有版本，落單前以 https://jlcpcb.com/capabilities/pcb-capabilities 為準。

| 檢查 | JLCPCB 1–2 層 1oz（常見） | 你要答 |
|---|---|---|
| 線寬／線距 | 0.10 mm（4 mil）最細；建議 ≥ 0.15 mm（6 mil）留 margin | 你嘅設計最細線寬／線距？同板廠值比有幾多 margin？ |
| 過孔 | 板廠 min：hole ≥0.15 mm / dia ≥0.25 mm；建議 ≥0.20 mm；annular 建議 ≥0.20 mm、abs min 0.18 mm。設計安全值：0.3 mm hole / 0.6 mm dia（§16/JSON） | 全部 via 尺寸？係咪 ≥ 設計安全值同板廠 absolute min？ |
| 板邊距 | 銅到大板邊 ≥ 0.2 mm（依版本） | 板邊銅距？ |
| 孔徑 | 最細 0.2 mm | — |
| 板厚 | 0.4–2.4 mm（預設 1.6） | 你嘅層疊？ |

- 用 `kicad` skill 嘅 DFM scoring（如可行）或逐項人手比對；將 capabilitiy 表讀出嚟寫入設計證據。
- 2 oz 銅／多層板 minimum 會升（1oz 4 層 0.09mm；2oz 6.5mil），要另外查。
- **DFM 證據要寫低**：板廠邊個 capability 表、日期、用邊個數對比。

## 2. 電源／地路徑（B-3）

- 電流 → 線寬用 IPC-2221 公式計（外層 1oz，10°C rise 約：1 A→0.30 mm，2 A→0.78 mm，3 A→1.37 mm；內層乘約 2.6）。**唔准用「10 mil 行得通」做默認**，除非有計算寫低。
- 電源路徑優先：短、闊、連續銅／電源平面；檢查 pad entry、necking、via、return path。
- **GND 回流**：唔可以有「單一 via 回流」而無理由；要銅平面或 ≥2 個 via／短回路。若果係 ≤200mA 細板仍要用 10 mil，寫低 current + voltage-drop 理由。
- 大電容／穩壓／功率器件輸入輸出口要近；hot loop 面積要細。
- 落單前：`pcb_Drc.check` itemized 報告（唔止 true/false）、未布線數（airwires=0）、track/via count、每層 fill 後再 DRC。

## 3. 去耦電容（B-4）

- 去耦電容要擺喺**佢服務嗰隻 IC 電源腳隔離**，loop 最短；擺完要量實際腳到 pad 距離（mil/mm）並寫低。
- 唔可以話「大概近」；要實際座標差（例如 C1 距 U1 IN = X mm）。太遠就搬近再出 DRC/readback。
- 主芯片每個電源腳一粒 100nF（0.1 µF）就近；大電容（1–10 µF）可以離少少但要喺同一個 cu plane 上。
- **v2 數字（2026-12-27）**：100 nF pad→目標電源 pad ≤3 mm（目標 ≤2 mm）、同層、唔共享 via；10 µF+ ≤5 mm；LDO 輸入/輸出電容 ≤3 mm；每粒 cap 喺規則表綁定服務 pin；量度必須用 pad 中心座標，唔用元件中心。

## 4. 電容 DC bias derating（A-4）

- MLCC 0603 X5R/X7R 喺額定電壓附近有效電容量會跌好多（10 µF 10 V 喺 5 V 偏壓可能只剩一半或更少）。
- 5V/12V 電源要用更高耐壓（例如 16V/25V）或寫低 derating 數據；或改用較大封裝。
- **寫低**：所選電容喺工作電壓嘅 effective capacitance（來自 datasheet 曲線或容差）。

## 5. 單層／雙層無銅面時（B-5）

- 逐層視覺 review：頂層、底層、絲印；唔好只睇 DRC pass 就當工整。
- 要留下 render/screenshot 或 Gerber 輸出做證據；檢查 45° 走線、兜路、過孔位置、絲印壓焊盤。
- 「布通或零 DRC」≠「工整度通過」。

## 6. EMC／ESD（送板前）

- 跑 `emc` skill 做 pre-compliance 風險分析；晶振近 MCU 並 guard、介面 ESD、高速線參考平面（`pcb-layout-design` references/signal-and-interface.md）。
- 2 層板高速信號：盡量少長走線、有完整回流面。

## 7. 證據紀律（B-2）

每個設計要留：
- [ ] itemized DRC 報告（每條 rule 名同結果，唔止 `pass:true`）
- [ ] 未布線數（airwires）＝0
- [ ] board outline 實際尺寸（mil + mm）
- [ ] 元件數、track count、via count
- [ ] 去耦距離表（腳 → cap pad，mm）
- [ ] 線寬計算（每隻電源網 current + width）
- [ ] DFM 對比表（板廠 capability vs 設計）
- [ ] 逐層視覺證據（render / screenshot）
- [ ] save → reload → readback 證據
- [ ] S1–S6 證據：五區 screenshots、label overlap 量度、title-block bbox/intrusion、component-overlap unchecked=0、strapping 表 vs netlist、保護清單、S6 blind review
- [ ] T1/T5 天線 keepout polygon + 入侵 count（方法具名、Gerber hash 或 native readback；screenshot 輔助）
- [ ] T5 GND stitching：數量、max nearest-neighbor、keepout 0、USB corridor 0、islands、signal/thermal/GND 分開計
- [ ] T4 USB：port/speed、impedance_controlled truth、length/skew、via count/對稱、corridor/參考平面
- [ ] T6 按鍵：P_EN/P_BOOT 座標、pair distance、body gap、edge distance、finger-access circle、一手 chord test、mated-header photo；debug/test-point 座標
- [ ] T7 strapping pad→pin 距離表 + netlist 兩端回讀
- [ ] T8 baseline diff、DRC/lint itemized、airwire=0；每張票 evidence FILE（PASS/REWORK/PENDING/BLOCKED）
- [ ] Threshold calibration log：每個 provisional 值嘅原始量度、n、override 理由、effective false-positive/waiver log

## 8. 用邊個 skill 查邊樣

| 檢查 | Skill |
|---|---|
| 板廠 capabilities／DFM／BOM-CPL | `jlcpcb`（或 `pcbway`）；`kicad`（DFM scoring） |
| 佈局／走線／銅／檢查表 | `pcb-layout-design`（references/*：guidelines、layout-and-mechanics、stackup-return-power、routing-geometry-and-coupling、signal-and-interface、review-checklists、manufacturing-and-kicad） |
| 送板前快速 review | `kicad-pcb-review`（general checklist）；`kicad`（full review） |
| EMC pre-compliance | `emc` |
| BOM／CPL／Gerber | `bom`、`lcsc`、`digikey`、`mouser` |
| 模擬 | `spice` |
| EasyEDA 操作 API | `easyeda-api`、`easyeda-agent`、`easyeda-format` |

## 9. 來源（2026-12-26 核實）

- JLCPCB capabilities：https://jlcpcb.com/capabilities/pcb-capabilities ；銅重與線寬：https://jlcpcb.com/help/article/jlcpcb-copper-weight ；routing rules：https://jlcpcb.com/blog/pcb-routing-rules-best-practices
- JLCPCB DFM 摘要（第三方）：https://3dpcb.space/blog/jlcpcb-dfm-rules ；https://saycircuit.com/guides/jlcpcb-design-rules
- Altium PCB design review checklist：http://resources.altium.com/p/pcb-design-and-review-checklist
- Embedded Consultants checklist：https://embedded-consultants.com/blog/pcb-design-review-checklist
- Microchip PCB Layout Checklist：https://onlinedocs.microchip.com/oxy/GUID-F9D3C532-E5D3-4B0B-A493-339C2C2521E2-en-US-1/GUID-81017B70-4E02-4FFF-B4C9-F3CDAD416A32.html
- IPC-2221 trace width 數據摘要：https://www.electronicsinfoline.com/pcb-design （1oz 外層 10°C rise：1A→0.30mm、2A→0.78mm、3A→1.37mm；0.3mm via ≈1.3A）
- AMD/Xilinx 電容擺位背景：https://docs.amd.com/r/en-US/ug583-ultrascale-pcb-design/Capacitor-Placement-Background

---

# 第二部分：研究 swarm 補充（2026-12-26，見 `easyeda-official-skill-workflow/research/`）

> 8 路研究整合：DRC clean ≠ 正確（DeepPCB 97% DRC-clean 但只 31% 合 107 項工程準則；EDA Bench 最強 1.48%）。以下每條都要答。

## 10. 網表意圖 gate（新，必過）
- [ ] 有 `expected-nets` 對照表：逐個預期 net 嘅 pin 清單（例如 `5V: H1.1 C1.1 U1.3`）
- [ ] 由實際 netlist 解析後 diff；**任何 1-pin net 即 fail**
- [ ] schematic、PCB pad-net、BOM、pin map 四者一致
- [ ] 唔靠 DRC：DRC 只檢查「已有網」嘅幾何連續性，漏網／錯網唔會報（KiCad forum 案例：0 unconnected 但 pad 分開）
- [ ] 駁口用 net label/flag，唔好用大規模 net port 合併（community 實測 149 件 / 109 網會錯 5 網）

## 11. PCB 幾何 lint（新，DRC 之外）
DRC 過都要另檢：segmented／零長度 trace、T-junction、trace 穿過元件、return via 距離、copper pour 連續性＋neck width、via-in-pad 未塞（POFV/IPC-4761 Type VII 才可）、silkscreen 壓焊盤／極性看不清、pin-1 標記、crystal guard/keepout、TVS 位置喺 connector 第一站。
（easyeda-agent 嘅 `pcb check` 正正是補官方 DRC 盲點。）

## 12. 數字化電源／去耦規則（要填數）

> **v2 覆寫（2026-12-27）**：去耦距離用 §0.1 新數字（100 nF ≤3 mm/目標 ≤2 mm、10 µF+ ≤5 mm、LDO cap ≤3 mm）；via 電流用保守 0.84 A@10°C（0.3 mm/25 µm）；USB 對內 skew 目標 ≤0.25 mm。舊表數字保留作背景，衝突以 §0.1 為準。
| 項目 | 規則 / 數字 | 來源 |
|---|---|---|
| Trace 寬度（1oz, 10°C） | 1A→0.30mm 外層（0.78 內層）；2A→0.78（2.03）；3A→1.37（3.56）；5A→2.77（7.19）。TI AN-1149：≥15 mil (0.381mm)/A | IPC-2221；TI |
| Via 電流（0.3mm/25µm） | ~0.84A@10°C；1A→2 via、3A→4、5A→6；唔好用單 via 做 power/GND | impedora |
| 去耦 loop | total <1.5 nH；唔共享 via；mounting inductance double-side vias 0.4 nH vs 長線 4 nH；cap 距 pin <15mm（舊背景；v3 見 §0.1：100 nF ≤3 mm/目標 ≤2 mm，10 µF+ ≤5 mm） | TI SPRABJ7；AMD XAPP623；Altium |
| MLCC DC bias | CL10A106KP8NNNC 0603 10µF 10V：5V→~2.8µF（−72%），worst ~2.2µF；改用 16/25V 或 0805/1206；填 effective C | Samsung；componentpartner |
| AMS1117 | 輸出要電容：22µF tantalum 蓋所有情況；純 MLCC 低 ESR 可能振盪；tab=VOUT；>500mA 要 500–1000mm² 銅散熱 | AMS1117 datasheet；LCSC |
| 去耦擺位 | 每電源腳 100nF；大電容 10µF；每 GND pad 專屬 via（唔共享）；2 層板一面連續 ground；唔好跨 split | Hartley；Microchip |
| 2 層地 | 其中一面 ground plane；return current 貼住 trace 下方；避 slot | TI SLYT499 |

## 13. Autorouter 只做輔助（新）
- [ ] 擺位手動／程式（電源電路、connector 先；電氣擺位唔靠 auto-place）
- [ ] 先定 net class：power（寬）、GND（ignore，最後 pour）、clock/analog/high-speed（排除）、default
- [ ] 關鍵網自己布；autorouter 只跑低速網；EasyEDA JRouter/HRouter 官方自稱 ≥90% 完成、≤10 DRC，要自己驗
- [ ] post-fix：refill pour、via-in-pad、silkscreen、cleanup；計 airwires、DRC itemized、via count、track length
- [ ] 唔接受「autoroute completed」做唯一證據（Freerouting 25 公開板只得 11 塊全通、2 塊 0 DRC）

## 14. 輸出／release gate（新）
- [ ] ERC/DRC 全部存 JSON；warnings 留 artefact，gate 只 fail errors
- [ ] readback：reload project → netlist/BOM/PCB 對上一版／預期 diff
- [ ] Gerber 明示 layer list（唔係只 copper+drill）；BOM/PnP UTF-16LE TSV 驗 encoding；plated drill 防 via 重數
- [ ] JLCPCB/LCSC 契約：case-sensitive 唯一 refdes、≤200 refs/line、一份 CPL 包兩面、mm、≥0.2mm 間距、每顆有 LCSC C-code、stock check
- [ ] 唔用 silent order-URL API；只 export + 人 click
- [ ] 人 sign-off + waiver（owner / 原因 / 到期）先算 release

## 15. 送板前 checklist 一版睇晒（快速）
| # | 題 | 答案／證據 |
|---|---|---|
| 1 | 網表 expected diff + 1-pin net；strapping 逐粒對表（GPIO36 10k→3V3 等） | |
| 2 | DRC itemized（0 errors）+ airwire=0；5V 入口 fuse 或書面說明無保護 | |
| 3 | 每 power net：電流→trace 寬、via 數 | |
| 4 | 每個 cap：距 pin（mm）、effective C@V、有無獨立 GND via | |
| 5 | LDO／IC 穩定電容（AMS1117 要 22µF tantalum 類） | |
| 6 | Copper pour 連續、refill 後再 DRC | |
| 7 | Autoroute 範圍／net class／airwires | |
| 8 | 逐層視覺（silk、極性、pin-1、assembly） | |
| 9 | JLCPCB capabilities 對表（line/space/via/edge/silk/厚度） | |
| 10 | BOM/CPL 契約＋LCSC 料號＋stock | |
| 11 | EMC/晶振/USB/ESD 位置 | |
| 12 | Test points（每 rail）＋debug header | |

## 16. 必守數字總表（mandatory numbers，machine-readable 版：`docs/pcb-numbers.json`）

> 詳細 DFM 分層表見 `docs/pcb-dfm-jlcpcb.md`；JLCPCB 每項都要落單前重查 capabilities。

| 類別 | 必守數字 |
|---|---|
| 線寬 1oz 10°C（外層/內層） | 1A→0.30/0.78 mm；2A→0.78/2.03；3A→1.37/3.56；5A→2.77/7.19（IPC-2221）；≥15 mil/A（0.381 mm/A，TI AN-1149） |
| Via 電流 | 0.3 mm hole / 25 µm ≈ 0.84 A@10°C；1A→2 via、3A→4、5A→6 |
| 低壓 clearance（≤15V） | 內部 0.05 mm；外層無塗層 0.1 mm；有塗層 0.05 mm（IPC-2221 表 6-1；設計建議留 ≥0.15 mm） |
| 去耦 | loop <1.5 nH；cap 距 pin <15 mm（舊背景，已被 §0.1 v3 覆寫：100 nF ≤3 mm/目標 ≤2 mm，10 µF+ ≤5 mm）；唔共享 GND via；mounting: double-side vias 0.4 nH vs 長線 4 nH |
| MLCC DC bias | 0603 10µF 10V X5R：5V 下 ~2.8 µF（worst ~2.2 µF）；5V/12V 用 16/25V 或 0805/1206 |
| **LDO 穩定電容（通用）** | 跟所用 LDO datasheet 的 ESR/容值範圍；**AMS1117** 才用 22 µF tantalum（所有情況）、輸入 10 µF、純 MLCC 低 ESR 可能振盪；**ME6118A33B3G** 用 22 µF 25 V 1206 陶瓷 + 100 nF（ESR<0.5 Ω）、輸入 10 µF 25 V（PRD §5）；其他型號先讀 datasheet | AMS1117 / ME6118 datasheet；LCSC |
| LDO/IC 端 | 每個電源腳 100 nF 就近；大電容 10 µF；GND pad 專屬 via |
| JLCPCB 1–2 層 1 oz | trace/space 0.10/0.10 mm；via hole 0.15 mm / dia 0.25 mm；annular 0.25 mm 建議（min 0.18）；銅到板邊 ≥0.2 mm（V-cut 0.4）；mask dam 0.10 mm；絲印線 ≥0.15 mm、字高 ≥1.0 mm、距 pad ≥0.15 mm |
| JLCPCB 4+ 層 1 oz | trace/space 0.09/0.09 mm（3 mil 僅 BGA fan-out）；annular 0.20 mm 建議（min 0.15） |
| JLCPCB 2 oz | 2L 0.16/0.16 mm；多層 0.15/0.15 mm；mask dam 0.20 mm |
| 板厚／尺寸 | FR4 0.4/0.6/0.8/1.0/1.2/1.6/2.0 mm；≥2.5 mm 需 12+ 層；min 3×3 mm |
| PCBA BOM/CPL | refdes 大細寫一致、唯一；≤200 refs/line；一份 CPL 包兩面；mm；designator 距 ≥0.2 mm；有 MPN + LCSC Cxxxxx |
| PCBA 分級 | Economic：單面 2/4/6 層 0.8–1.6 mm、0402 min、0.4 mm pitch；Standard：雙面 1–32 層、01005、0.35 mm；元件體距板邊 ≥2.5 mm；edge rail 5 mm；fiducial Ø1 mm ×3–4、距邊 ≥3.35 mm |
| Via-in-pad | 禁；要 POFV（hole 0.20–0.50 mm、AR ≥0.05 mm、aspect ≤8:1） |
| USB 2.0 差分 | 90 Ω、長度匹配、參考面連續 |
| 晶振 | crystal + load caps 貼近 IC，XTAL 線唔好長、guard ground |
| ESD | TVS 放 connector 入口第一站，最短低電感回路到 GND |
| Testability | 每 rail/testable net ≥1 test point；via ≤0.36 mm；每 supply 一個 ground probe |
| Autoroute | 唔准全板 autoroute 當完成；GND exclude → 最後銅 pour；手布 power/clock/high-speed；post-fix refill + DRC + via 數 |
| Auto layout | `pcb_Document.startAutoLayout()`（v4.1.79+ GA 作業模型）可作初始 seed；會搬 connector、會令舊線 DRC fail；要路由前用／清舊線後先 forward-fix |

## 17. 自動 placement（2026-12-27 實測）
- **有 API**：`pcb_Document.startAutoLayout()` → `{jobId}`；`getAutoJobStatus(jobId)` 查進度；`cancelAutoJob(jobId)` 取消。另有阻塞版 `autoLayout()`（唔建議 CLI 用）同 `importAutoLayoutJsonFile()` / `pcb_ManufactureData.getAutoLayoutJsonFile()`。
- **實測**（3V3 LDO 副本，`easyeda-official-skill-workflow/research/auto-place-test/`）：1 秒內完成；8 件全部被搬動（C1/C2/C3 排成一行、H1/H2 被搬離板邊）；`startAutoLayout` 唔帶參數、唔識 connector 貼邊／電氣群組約束；因為舊走線仍在 → DRC 報 `Clearance Error (SMD Pad to Track)` + `Connection Error (3V3)`。
- **官方 CLI 指南話**：“Component placement is your job: compute coordinates yourself … via document-layer APIs (`PCB_PrimitiveComponent.create()`/`modify()`.”（`prodocs.easyeda.com/docs/cli-for-ai.md`）
- **建議用法**：auto layout 只做初稿 seed → 手動／規則把 connector 貼邊、去耦電容貼 IC pin（loop <1.5 nH）→ clear old routes → autoroute 只跑低速 net → DRC。
- 參考外部方法：Vulcan's Trials（schematic functional-cluster + decoupling-target binding）、CadMust-Neo（simulated annealing）、fieldratchet（Kuramoto coupled oscillators）。

## 18. 按元件類別嘅 placement 規則（2026-12-27 Keenable + Parallel 搜尋）

| 類別 | 必守數字／做法 | 來源 |
|---|---|---|
| **差分對 D+/D−（USB2）** | 90 Ω ±10%（81–99 Ω）；單端對地 ~45 Ω；**v2 目標 pair 內 skew ≤0.25 mm**（≤1.27 mm 只可作 USB2 保守 waiver，需書面記錄）；TI Jacinto USB2: skew ≤5 ps、≤7000 mil、0 stubs、每線 ≤4 vias；與其他訊號間距 ≥3×DS（TI SLLA414A 用 5W）；參考平面連續；高速不得串聯電容 | TI SLLA414A / Jacinto AM6x / TUSB2514B；pcbplanner |
| **SPI（SCK/MOSI/MISO/CS）** | 50 Ω ±15%；等長 ≤100 mil（2.5 mm）；SCK 距鄰線 ≥2×線寬，唔准上下層平行走線；遠離 clock/inductor/噪聲電源；串聯電阻 22–33 Ω，距 driver ≤5 mm；走線直、短、避免 serpentine；solid GND | Silabs AN1342；Microchip AN3759；pcbsync |
| **電感 / 開關穩壓器** | 輸入電容距 VIN/PGND ≤3 mm；同步 buck VIN+GND 回路 <6 mm（非同步 <10 mm）；SW node 路徑 ≤4 mm、銅面積 ≤100 mm²；電感貼近 SW pin；電感／SW 底下唔准有銅；FB／current sense／analog 遠離 SW 同電感 | ROHM Switching Regulator Check Sheet；TI LM21215A；MPS Switch Node App Note |
| **晶振 / load caps** | XTAL1/XTAL2 到 crystal pad ≤5 mm（200 mil）；load caps 貼近 crystal pad，同 IC 同一面；guard ground；crystal 區域全層禁 signal routing；每 mm 走線 ~0.3–0.5 pF stray；C0G/NP0 ≤2% 容差；遠離 clock／switching／熱源 | TI SDAA503；NXP AN14518；Renesas VersaClock 8 / RA guide |
| **電容去耦** | 見 §12：loop <1.5 nH、cap 貼 pin、專屬 GND via | TI SPRABJ7 |
| **connector** | 板邊、開口向外；唔好被 auto layout 搬入板中央 | 項目規則 + UL/assembly 邊距 |

## 19. 自動 layout 之後嘅 vision check（必須）
- 截圖 API：`dmt_EditorControl.zoomToBoardOutline()`（或 `zoomToAllPrimitives(tabId)`）→ `dmt_EditorControl.getCurrentRenderedAreaImage(tabId)`（Blob PNG）→ base64 存檔。
- 必睇：舊走線有冇殘留／airwire、connector 係唔係板邊、電容有冇貼 IC pin、差分對/SPI/晶振/電感有冇跟 §18、絲印極性、重疊。
- 實測 09 副本：`research/auto-place-test/README.md`。

---

## 20. v5 權威信號與可執行驗證（2026-12-27；衝突時 v5 覆寫 v3/v4/v4.1）

> 來源：`local://paste-2.md` 獨立 review；tickets `memory-bank/plans/2026-12-27-pcb-workflow-v5/tickets.md`；機器版 `docs/pcb-numbers.json` → `workflow_v5`。舊章節保留作歷史，但以下規則若與舊文衝突，以本節為準。

- **規則優先序**：`workflow_v5 > workflow_v4_1 > workflow_v4 > workflow_v3`；舊硬規則在 `workflow_v5.superseded_rules` 逐個列明 downgraded/superseded/refined，唔可以再當 active hard gate。
- **Gate 0**：先驗證 installed editor/CLI version、API signatures（`eep doc api`）、result schemas、read/write、state consistency、save/reload、export；`v4.1.70+` 不足（`waitForPersistReady` 係較新 beta API）。要有 unit/coverage fixtures：100 mil=2.540 mm、1000 mil=25.400 mm、10 mil=0.254 mm、5.000 mm pad separation、known via count、deliberate right-angle、antenna intrusion，及 rotated/bottom/mirrored/non-circular/arc/polygon/locked/filled；empty/partial primitive list 永遠唔可以變 PASS。Live run 未做 = `BLOCKED`，offline fixture 唔等於 live qualified。
- **Asking state（Gate B → T1）**：schematic freeze 後、開始任何 PCB draft 前，workflow 必須停喺 `AWAITING_USER`（alias `ASKING`），問用戶揀 `manual_draft_user`（用戶在 EasyEDA 手動 draft layout，AI 等佢儲存後回讀 revision/hash，再做 T1–T11 驗證/修正）或 `ai_automatic`（AI 用 CLI 自動 draft/route，但同樣要過 T1–T11 gates）；冇 silent default，未答就唔准開 T1。答案寫入 `design/user-decisions.json`（`pcb_draft_layout_mode`）並經 `scripts/pcb_v5/user_decision.py` check（exit 3 = 仲喺 `AWAITING_USER`）；模式一改，layout/routing/package evidence 失效並重新問。
- **Profiles（Gate A 必填）**：`passive_carrier`、`digital_module`、`esp32_carrier`、`ldo_power`、`buck_power`、`rf_high_speed`、`enclosure_dependent`；additive union，unknown/empty = FAIL。唔好把所有板硬套 USB/buck/five-zone 規則。
- **Independent electrical contract**：開 schematic 前由 PRD/datasheet 寫死並 freeze `design/assertions.json`；generator 唔可以設計完才改 expected。覆蓋 role-specific polarity（series diode / catch diode / TVS / LED 唔可以共用同一個籠統規則）、exact MPN/package、required/forbidden connections、ERC、voltage domain、powered-off backfeed、logic threshold `VOH>=VIH`/`VOL<=VIL`、strap 在合併 pull 下嘅實際電壓、USB endpoint/peripheral、connector keying/reverse insertion。Deterministic verifier 對 schematic netlist + PCB pad-net；作者唔可以自己簽自己。Live snapshot adapter 未有 Gate 0/live 驗證 = `BLOCKED`。
- **Part qualification**：每個 exact MPN + footprint rev 要有 manufacturer drawing page/view、pin-number→function、symbol pin、footprint pad number/geometry、EPAD/hole/land pattern、body envelope + tolerance；module 加 dimension/pin-1/underside。Family shorthand、EPAD 缺失、envelope 缺失 = FAIL；真料 data 未取得 = `BLOCKED`。
- **Power/thermal/regulator**：計算 supply chain 每段；LDO dropout/dissipation/Tj；buck D、ΔIL、Ipeak、Isat、IRMS、catch diode stress、input cap RMS ripple、output cap ESR/ripple、current limit、feedback、commutation loop。Tj margin starting policy ≥20°C below rated max；claimed sustained current 不得高過最低 verified electrical/thermal limit；rating 對 actual connected net 計，唔係對絲印 claim 計。
- **Evidence schema/revision binding**：record 要有 `check_id, design_revision, artifact_digest, rule_digest, verifier_version, editor_version, method, measurement{from,to,net,quantity,value,unit}, acceptance{operator,limit}, coverage{expected,measured}, status, raw_evidence, timestamp`；states `PASS|FAIL|BLOCKED|UNKNOWN|N/A`，`FAIL/BLOCKED/UNKNOWN` 阻 release；PASS 要 digest match、raw evidence 存在、`coverage.measured == expected > 0`。Human approval 綁 exact manufacturing package hash。
- **Invalidation**：typed change（component_mpn / schematic_connectivity / component_position / routing / pour / stackup / export_settings / rule_change / verifier_code_change）按 `workflow_v5.invalidation_graph` 令下游 evidence 失效；未變 inputs 的舊 evidence 才可重用。
- **Manufacturing package / T12**：T9/T11 睇 exact exported Gerber/Excellon/package hash；已實作 offline fixture parser/checker 只核 layers、closed outline、PTH/NPTH drill completeness、antenna exclusion、revision id，mask/paste openings、silk content、full CAM/netlist extraction 同真實 DFM 仍 `BLOCKED` 直到實作/執行。T12 要 dated measurement log 並做 value comparison（unpowered/continuity/diode → current-limited low-stress start（measured current ≤ limit）→ cold boot/reset/download counts → both USB orientations → simultaneous-source backfeed → rail envelope min/max → max-load thermal limit → converter corners within VOUT tolerance → ripple/SW overshoot probe method）；任何 polarity fix 由 step 1 重做。真實 export/DFM/量度未做 = `BLOCKED`。
- **分離/權限**：generator 唔可以改 approved contract、qualified part records、rule set、verifier、fixtures、已發 release report；verifier 用 read-only frozen snapshot、分離 process/directory，如實記 `isolation_level`。Reviewer 先獨立重建 critical assertions 才睇 generator compliance table；reviewer 唔係 release authority。
- **矛盾規則裁決（唔再 active hard gate）**：非高速 90° corner = advisory（高速/RF 用 net-class + graph-aware T-junction）；signal via ≤2/net = 由 class-separated critical-path budget 取代；5–10 mm uniform stitching = return-path coverage（有 fence 才量 declared boundary coverage 包括 closing interval）；fixed five-zone = example only；`1-pin net = fail` = unexplained single-pin nets 0（allowlisted NC 要分類）；full-board 3V3 pour ban / “pour never trunk” = superseded（current/return/bottleneck/thermal relief verified 後可用）；2 mm body gap = non-critical recommendation only（courtyard overlap 0 仍 hard）；0.25 mm USB skew = project target not spec（先 peripheral/mapping/impedance；2-layer uncontrolled 只 ≤12 Mbps FS + waiver，FS skew waiver ≤5 mm）；total via >20% = investigation trigger。
- **執行**：V5-01..V5-05 offline controls 在 `scripts/pcb_v5/`、`evals/pcb_v5/`；`python3 -m unittest discover -s evals/pcb_v5 -p 'test_*.py' -v` 要全 PASS，negative fixture 要因正確 mechanism FAIL；未實作/未連 external tool 的票標 `BLOCKED`/next，唔可以當 PASS。
