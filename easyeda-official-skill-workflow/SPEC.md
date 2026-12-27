# EasyEDA / LCEDA 官方 CLI + Skill 操作手冊（俾 AI agent 跟住做）

> 狀態：2026-12-28 更新：本機已裝 **EasyEDA Pro** 同 **嘉立創EDA 專業版（LCEDA Pro）**，兩者都係 v4.1.140.8cc86230；`eep`（EasyEDA）同 `lceda` / `lceda-pro`（LCEDA）wrapper 已放 `~/.local/bin`，`doctor` 已 live 實測。
> 主線係官方 CLI（桌面版內置，免插件免 bridge）；`easyeda-api-skill` 做 API reference 輔助；
> `run-api-gateway` 係舊路線，新工作唔好用。
> 本文件唔取代 Wed 批准：任何安裝、落單、改現有 skill 之前，停低問 Wed。

## 0. 一句講晒

- **操作 EasyEDA Pro（國際版）** → `eep`；**操作 嘉立創EDA 專業版（LCEDA Pro / 國內版）** → `lceda`（或 `lceda-pro`）——兩個係獨立 app bundle / endpoint，CLI subcommands 同一套（官方桌面版 v4.1.70+ 內置）
- **查 API signature** → CLI 內置 `doc api`（最權威，跟已裝版本）＋官方 api-skill reference 輔助
- **直接生成/改文件格式** → `easyeda-format-skill`（離線，唔經編輯器）
- **設計判斷、流程 gate、驗收** → Wed 現有 `easyeda-agent` + `pcb-layout-design` skill

## 1. 官方三件套（2026-12-26 核實）

### 1.1 官方 CLI — 主線

- Repo（文件）：https://github.com/easyeda/easyeda-client-cli
- 官方 AI 指南（已核實存在，3260 行）：https://prodocs.easyeda.com/storage/texts/api/guide/cli-for-ai.md
- 桌面版 **v4.1.70+** 內置，GUI 同 CLI 同一 binary（EasyEDA 用 `EasyEDA-Pro`；LCEDA 用 `LCEDA-Pro`），免插件、免 bridge server；本機 wrapper 分別係 `~/.local/bin/eep` 同 `~/.local/bin/lceda`
- 兩個 app 係獨立 endpoint（例：`EasyEDAPro0bfda300` vs `JLCEDAProef098fbb`），session list / session ID 唔互通；一個 project 只揀一個 app 開，唔好兩個同時開同一個 `.eprj3`
- 網頁/在線版**唔支援** session/bridge；要用半離線模式 + 本地 `.eprj3` project（官方建議）
- 核心命令（以已裝 client `--help` 為準，文件會落後；`eep` 同 `lceda` 通用）：
  - `<cli> doctor` — 查 endpoint/連接狀態（JSON envelope，睇頂層 `ok`）
  - `<cli> session list` — 列出該 app 嘅 session（包括 `origin: cli` / `origin: user`）
  - `<cli> open --headless true [--path <project.eprj3>]` — 開 project，拎 session ID（一個編輯器窗口 = 一個 session）
  - `<cli> invoke --session <id> --code-file <js>` — 喺編輯器入面行 JavaScript，存取成個 `eda.*` extension API；大 code 用 `--code-file`（~32KB 命令列上限）
  - `<cli> doc api` / `doc format` — 查內置 API / 文件格式 reference（唔使開編輯器）
  - `<cli> format validate --file <source>` — 驗證格式（唔使開編輯器）
  - `--mcp stdio` / `--mcp http` — 做 MCP server 俾 AI agent 直接 call；http 超出 localhost 必須加 token
- 官方指南要點：
  - 建設計優先用 **Source API**（`SCH_Source*`）：快、幾何精確、唔 snap；wire endpoint 要完全對齊
  - **永遠唔好自己計 pin 座標**，用 `SCH_SourcePin.getGeometry()` 回讀
  - Source 寫入後 netlist/DRC 非同步刷新（約 1 秒）；即時驗證用 Source `get`，或用啱嘅 wait barrier（`waitForPersistReady` 落盤 / `waitForAllDocsConsistent` 畫布重建 / `DMT_Project.waitForReady` 工程樹 / `waitForDocumentReady` tab），唔好用固定 sleep 代替
  - 唔好直接讀寫 `.eprj3` 檔案（編輯器雙向同步，會 race 爛 project）
  - 只寫入 project 目錄入面；路徑用 forward slash
  - 大批量器件分批 invoke（20–25 個一批）
  - 每步 JSON 證據存盤；用完 `session close --destroy`，但唔好 close 用戶自己開嘅 session

### 1.2 easyeda-api-skill — API reference 輔助

- Repo：https://github.com/easyeda/easyeda-api-skill （MIT，v2.x developer line，SKILL.md version 2.0.1，2026-12-26 查）
- 定位：**extension 開發者**用嘅 API 知識包，唔係操作工具。v2.x 已移除 bridge server；live 操作交俾 CLI（或舊 run-api-gateway extension）
- 內容：完整 API reference（**182 classes、121 enums、326 interfaces、42 type aliases**）、extension 開發指南（結構、runtime 限制、i18n、打包）、在線文件 https://easyeda.github.io/easyeda-api-skill/ （已核實）
- 安裝方式（官方推薦）：GitHub Releases 下載 zip，解壓將 `easyeda-api/` 放入 skills 目錄，**無 runtime dependencies、唔使 npm install**
  - https://github.com/easyeda/easyeda-api-skill/releases/latest/download/easyeda-api-skill.zip
- v1.x 係舊線（內置 bridge server + 舊啟動流程），只喺需要舊 setup 先用
- 關鍵知識（寫 `eda.*` code 前必讀）：
  - `eda.<instance>.<method>`；instance 名 = class 名第一個 underscore 前綴轉小寫（`PCB_PrimitiveLine` → `eda.pcb_PrimitiveLine`）
  - 幾乎所有方法回 `Promise`，必須 `await`
  - enum 參數用 enum member（`EPCB_LayerId.TOP`），唔好傳 raw number
  - **單位**：PCB = 1mil（1mm ≈ 39.37）；原理圖 = 0.01inch（1mm ≈ 3.937）；Panel = canvas px。混淆單位係 AI 第一大錯
  - 操作前驗證：project 已開、當前 document 類型啱（PCB API 要 PCB document）
  - `IPCB_*`/`ISCH_*` 係圖元物件 class，唔喺 `eda` 上，由操作 class 建立/查詢

### 1.3 easyeda-format-skill — 離線格式生成

- Repo：https://github.com/easyeda/easyeda-format-skill （Apache-2.0，已核實）
- 定位：唔經 API、直接生成/分析 EasyEDA 文件格式（原理圖/PCB/符號/封裝 source），附 JSON Schema + validator
- 安裝：Release zip 解壓放 skills 目錄；validator 依賴要 `npm install ajv ajv-formats`（**Wed 規則下要另行批准先可以行**）；`validate-source.js` 零依賴
  - https://github.com/easyeda/easyeda-format-skill/releases/latest/download/easyeda-format-skill.zip （舊 URL，指向英文版）
- api-skill 入面 `format/README.md` 只係 pointer，格式詳情唔喺 api-skill 包入面

### 1.4 run-api-gateway — 舊路線，唔好用喺新工作

- 舊流程：api-skill v1.x bridge server（Node，port 49620–49629）+ `run-api-gateway.eext` extension + 開「Allow External Interaction」
- 官方已將 live 操作收歸 CLI；api-skill v2.x 明確講唔再需要同 extension 配合
- 只喺 CLI 唔可用（舊 client、網頁版）且 Wed 明確批准先考慮；extension 下載頁今次未能核實，唔好估 URL

## 2. 對比：官方 vs Wed 現有

現有：`~/workspace/custom-skills/easyeda-agent/`（v1.25.2，**skill files only，Go CLI+daemon 未裝**）、
`~/workspace/custom-skills/pcb-layout-design/`（v1.2.0）。

| 能力 | 官方 CLI + api-skill | Wed 現有 |
|---|---|---|
| Live 操作編輯器 | CLI 內置，免插件（v4.1.70+） | easyeda-agent 設計咗用第三方 Go CLI+daemon+連接器，**未安裝**，而家行唔到 live |
| API reference | 182 classes 全量 + `doc api` 跟版本 | 無全量 reference，靠 CLI help/actions 契約 |
| 文件格式離線生成 | format-skill + validator | document-source 探針（只讀/同源回寫，唔接受任意新 source） |
| MCP | CLI `--mcp stdio\|http` | 無 |
| 需求對齊 / pipeline gate | 無（官方指南只有開工前確認清單） | 有：L1/L2/L3 分級、grill、Plan gate |
| 設計規則（佈局數字、near/apart、電源路徑評級） | 無 | pcb-layout-design 全套 + placement checker（ERROR 0 先俾座標） |
| 驗收紀律 | 官方有 wait barrier、證據存盤 | 有：回讀對賬、`save → reload → readback`、`saved:true` 先算、DRC/BOM/Gerber netcheck、盲審 |
| 寫入授權邊界 | CLI 預設全權限（可讀寫本地檔） | 有：批量/破壞性操作要授權、唔落單 |

結論：**官方補「手」（live 操作 + API 知識），Wed 現有補「腦」（流程、規則、驗收）**。
唔好用官方取代現有 skill；用 CLI 做執行層，現有 skill 做決策層。

## 3. 幾時用邊個

- 查 API signature / enum / 單位 → 先 CLI `doc api`，唔夠先翻 api-skill reference；**永遠唔估 signature**，查唔到就停低講
- 開 project、畫原理圖/PCB、export netlist/BOM/Gerber/STEP/截圖 → 官方 CLI（session + invoke Source API）
- 離線生成/改 source 檔案、格式驗證 → format-skill（validator 依賴未批准前只用零依賴 `validate-source.js`，且要先 audit script）
- 需求澄清、選型、佈局規則、走線審查、release 檢查 → easyeda-agent + pcb-layout-design（placement checker ERROR 0 先俾座標入 EDA）
- 舊 run-api-gateway → 唔用，除非 Wed 明確講

## 4. 安裝步驟（全部要 Wed 批准先做，copy only）

Wed 規則：第三方 skill 只 copy 檔案、唔行 install script/npm/pip、永遠唔用 `npx skills`、官方 GitHub copy + script audit。

1. **CLI**：唔使裝 skill；本機已備兩個 wrapper：`eep`（`/Applications/EasyEDA-Pro.app/Contents/MacOS/EasyEDA-Pro`）同 `lceda` / `lceda-pro`（`/Applications/LCEDA(PRO).app/Contents/MacOS/LCEDA-Pro`）。用 `<cli> --help` 第一行核版本（≥ v4.1.70）同 `<cli> doctor` 查連接；`connected:false` 只代表該 app 未開 server，開 session 後會變 true。升級 client 要 Wed 批准，AI 唔好自己下載安裝。
2. **api-skill**（批准後）：下載 Release zip → 解壓到暫存 → audit 內容（有冇 script、script 做乜，唔執行）→ copy `easyeda-api/` 入 `~/workspace/custom-skills/`。無 npm 步驟。
3. **format-skill**（批准後）：同上 copy；`npm install ajv ajv-formats` 係額外批准事項，未批之前 validator 只用零依賴嗰個。
4. **MCP 模式**（批准後）：`--mcp stdio` 本地用；`--mcp http` 只綁 127.0.0.1 + token，唔好暴露去網絡。
5. 裝完要驗證先講得「裝咗」：skill 目錄結構、SKILL.md 版本、CLI `doctor` 輸出。未驗證唔好聲稱可用。

## 5. 標準流程（需求對齊 → 盲審）

1. **需求對齊**（Wed gate）：供電、接口、機械/安裝、板尺寸、module-to-module 定 bare-IC（預設 module-to-module）；影響目標嘅缺失先問，其餘自主取捨並記錄假設。L2 一輪 grill、L3 全 pipeline。
2. **先建庫、定接口**：元件庫/封裝齊全先開畫；接口（連接器、pin 定義、電源樹）先定死；相近型號核對 pin 同封裝先復用，唔默認揀第一個變體。
3. **先寫規則**：佈局/走線規則（線寬、間距、禁布區、near/apart）寫低，placement checker ERROR 0 + PNG 睇過先俾座標。
4. **原理圖**（CLI Source API）：分批 invoke（20–25 器件/批）；pin 座標用 `getGeometry()` 回讀，唔自己計；wire endpoint 精確對齊；NC 明確標記，未知唔當 NC。
5. **PCB**：單位 mil 記清楚；佈局跟 pcb-layout-design 數字規則；改圖元用 async pattern（`toAsync()` → `setState_*` → `done()`）。
6. **檢查**：wait barrier 用啱（落盤 vs 畫布重建分開）；DRC（`passed:false` 即失敗）、BOM 核對、連接/幾何回讀對賬；`save → reload → fresh readback`，`saved:true` 先算保存成功。
7. **盲審**：生成同檢查分開 agent/session，檢查者只睇需求 + 成品 + 證據，唔知生成理由；stage A 查連接/DRC/BOM，stage B 查佈局規則/release 檔案（Gerber vs netlist）。
8. **交付**：結果 + 證據（JSON、DRC 報告、回讀）+ 未覆蓋項；狀態標 `source-only` / `offline-verified` / `live-verified`，唔好誇大。

## 6. Runtime 注意（Wed 環境）

- VM 上 EasyEDA runtime 需要 `DISPLAY=:99` + `ELECTRON_DISABLE_SANDBOX=1`；restart Xvfb、fresh session、**doctor first** 先做嘢
- CLI 係桌面版功能；網頁版唔支援 session/bridge
- 半離線 + 本地 `.eprj3` 係官方建議模式；唔好直接改 `.eprj3` 檔案
- 雙 app 隔離：`eep` 同 `lceda` 各自有 endpoint/session list；session ID 唔可以交叉用，`origin:user` session 唔好掂；同一個 project 唔好用兩個 app 同時開
- wrapper 必須用 `env -u NODE_OPTIONS` 包住 binary，否則 omp shell 嘅 `NODE_OPTIONS` 會令 Electron 嘈
- CLI invoke 預設全權限（可讀寫本地檔、存取系統介面）——當佢係高權限工具，只寫 project 目錄，唔好亂行來歷不明 code
- 命令列 ~32KB 上限，大 code 用 `--code-file`
- 每個命令回 JSON envelope，先睇頂層 `ok`；invoke 仲要睇 `value`（`ok` 只代表 code 行完）
- Timeout 唔等於失敗：先查 session 狀態同檔案，先至決定重試，唔好盲目重跑寫入

## 7. 禁止事項

- **唔落單**（PCB/PCBA 訂單、付款）——Wed 明確批准命名 exact item 先可以，自動 L3
- **唔用 `npx skills`**；唔行 install script / npm / pip，除非 Wed 另行批准嗰一步
- **唔估 API signature**：查 `doc api` / api-skill reference，查唔到停低講，唔好作
- 唔用 GUI 兜底繞過缺失接口；接口缺失標 `unsupported/incomplete`，先修工具驗證
- 唔改原始觀測/回讀嚟掩蓋差異；改源數據後重新生成
- 唔 close/abort 用戶自己開嘅 session；唔刪檔、唔覆蓋未保存工程（`openProject` 可能丟棄未保存修改）
- 唔聲稱已安裝/已測試 live 連接，除非有驗證證據（doctor 輸出、回讀、保存證據）
- 唔將官方 demo「全自動畫板」當複雜板保證；維持 module-to-module + 人手確認 gate

## 8. 連結（2026-12-26 逐條核實）

- 官方 CLI repo：https://github.com/easyeda/easyeda-client-cli ✅
- 官方 AI 指南：https://prodocs.easyeda.com/storage/texts/api/guide/cli-for-ai.md ✅（3260 行，已讀頭段）
- api-skill repo：https://github.com/easyeda/easyeda-api-skill ✅（README/SKILL.md 已讀，v2.0.1）
- api-skill Release zip：https://github.com/easyeda/easyeda-api-skill/releases/latest/download/easyeda-api-skill.zip （README 官方連結，未下載驗證）
- api-skill 在線文件：https://easyeda.github.io/easyeda-api-skill/ ✅
- format-skill repo：https://github.com/easyeda/easyeda-format-skill ✅（Apache-2.0）
- format-skill Release zip：https://github.com/easyeda/easyeda-format-skill/releases/latest/download/easyeda-format-skill.zip （README 官方連結，未下載驗證）
- run-api-gateway extension 頁：今次未能核實，唔列 URL，唔好估
