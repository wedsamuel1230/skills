# EasyEDA / LCEDA 專業版官方 CLI + Skill 操作 Runbook（agent-facing）

狀態：2026-12-28 實測，本機裝有 **EasyEDA Pro v4.1.140.8cc86230** 同 **嘉立創EDA(專業版) / LCEDA Pro v4.1.140.8cc86230**（macOS）。兩個係獨立 app bundle、獨立 endpoint，但 CLI subcommands 同一套。
證據放 `evidence/`，逐步對應 `issues/01`–`09`。

## 1. CLI 入口（兩個 app 同一套 CLI surface）

| App | Wrapper | Binary | 實測 endpoint | 版本 |
|---|---|---|---|---|
| EasyEDA Pro（國際版） | `eep`（`~/.local/bin/eep`） | `/Applications/EasyEDA-Pro.app/Contents/MacOS/EasyEDA-Pro` | `EasyEDAPro0bfda300` | `EasyEDA Pro 4.1.140.8cc86230` |
| 嘉立創EDA 專業版（LCEDA Pro） | `lceda`（`lceda-pro` 係 symlink）→ `~/.local/bin/lceda` | `/Applications/LCEDA(PRO).app/Contents/MacOS/LCEDA-Pro` | `JLCEDAProef098fbb` | `JLCEDA Pro 4.1.140.8cc86230` |

共同規則：

- **Wrapper 內容**：`exec env -u NODE_OPTIONS <binary> "$@"`（GUI 同 CLI 同一個 binary，唔喺 PATH 直接叫；wrapper 已放 `~/.local/bin`，該目錄在 PATH）。
- **為何 unset NODE_OPTIONS**：omp shell 有 `NODE_OPTIONS=--require .../touch-hook`，Electron 會嘈；unset 後正常。
- **揀邊個 app**：一個 project 只揀一個 app：LCSC/JLCPCB 國內流程用 `lceda`；國際版/EasyEDA 用 `eep`。唔好用兩個 app 同時開同一個 `.eprj3`，避免雙向 sync 互踩。
- **共同 CLI**：兩個 binary 都係 v4.1.140，subcommands 一樣：`doctor/open/session/mode/invoke/doc/format/extension/activate/stop/MCP`。以下用 `<cli>` 代表你揀嘅 wrapper；例子寫 `eep`，改用 `lceda` 即可。
- **模式**：`<cli> mode query` → 本機默認 `HALF_OFFLINE`（headless CLI session 可能係 `ONLINE`，以 query 為準）。

每次回 JSON envelope：先睇頂層 `ok`；`invoke` 仲要睇 `value`（`ok:true` 只代表 code 行完）。

## 2. Session 規則（headless）

`eep` 同 `lceda` 各自有獨立 endpoint 同 session list。**session ID 只對產生佢嗰個 wrapper 有效，唔可以交叉用**；每次開工先用你揀嘅 `<cli>` 行 `doctor` 同 `session list`。

| 動作 | 命令 |
|---|---|
| 連線檢查 | `<cli> doctor`（`connected:false` = 該 app 未開 server，唔等於 CLI 壞；`open` 後會變 true） |
| 睇 | `<cli> session list` |
| 開（無專案） | `<cli> open --headless true` → `value.sessionId` |
| 開（本地 `.eprj3`） | `<cli> open --path "<abs path to .eprj3>" --headless true` |
| 關（自己開嘅） | `<cli> session close --session <id> --destroy true` |

- `headless:true` 唔開 window，bridge 照行；實測兩個 app 都 work，而且可以同時 running。
- 只關自己開（`origin: cli`）嘅 session；用戶自己開（`origin: user`）嘅唔好掂。
- 如果 `session list` 已見同一個 project path 由 `origin:user` 開住，唔好再開第二個 session；用原本 session 或問 Wed。
- `--path` 開完，第一個 `invoke` 有機會攞唔到 `getCurrentProjectInfo()`（`waitForReady` 未夠）；重試一次或先查 `dmt_Project.waitForReady()` 之後再 call。
- 唔好直接改 `.eprj3` 檔案。

## 3. 查 API（永遠唔好估 signature）

```
# 以下寫 eep（EasyEDA Pro）；LCEDA Pro 將 eep 換成 lceda
eep doc api                          # 列 classes（JSON：value.types）
eep doc api --class-name X           # 睇 class methods
eep doc api --class-name X --method-name Y   # 完整 signature / params
eep doc api --search <keyword>
eep doc format --search <keyword>
eep format validate --file <source>  # bundled 驗證器；exit OK 即 ok:true
```

## 4. 寫入流程（實測 pattern）

1. 寫 JS 落檔（`--code-file`，唔受 ~32KB 命令列限制），async function body，`return` 值即 `value`。
2. 檢查版塊：`sch_SourceDocument.waitForPersistReady({projectId, timeoutMs})`（落盤）→ `dmt_EditorControl.openDocument(pageUuid)` + `waitForDocumentReady(tabId)`（開 tab）→ `sch_Document.save()` → `sch_Document.waitForAllDocsConsistent()`（畫布重建）。唔用固定 sleep。
3. 保存證據：`save → reload → fresh readback`；`saved:true` 先算成功。
4. **Board 綁定**：`dmt_Schematic.createSchematic()` + `dmt_Pcb.createPcb()` 會另建一對**未綁 board** 嘅 schematic/PCB（今次 project 出現 `Schematic1` + `Schematic1_1`、`PCB2` + `PCB1`）。netlist/BOM 用 **board 綁定** 嗰個 schematic。正確做法：`dmt_Board.getAllBoardsInfo()` → 取 `boards[0].schematic.name` / page name（或直接擺落嗰個），先至有 netlist/BOM。
5. 實測：5 個器件 + 10 條 wire + net label → `sch_Drc.check` passed，netlist 4 nets，BOM 1 header + 5 rows；reload 後 `SCH_SourcePrimitiveComponent.get({designator})` + `SCH_SourcePin.getGeometry` 回讀一致（`evidence/05-13-reload-readback.json`）。

## 5. 單位同陷阱

- 原理圖單位 = 0.01 inch；PCB = 1 mil（1 mm ≈ 39.37）。混淆係第一錯。
- 唔自己計 pin 座標：用 `SCH_SourcePin.getGeometry()` 回讀。
- `dmt_Board.getAllBoardsInfo()` 係查 board→schematic 綁定嘅入口。
- 用 `Object.keys(eda.sch_SourcePrimitiveComponent)` 睇唔到 method（非 enumerable），唔代表冇；用 `doc api` 查方法名。
- `format validate` CLI 同 `easyeda-format/validate-source.js` 結果一致（實測 06）：`ok:true` / 記錄數一致。
- `--mcp stdio` / `--mcp http [--host 127.0.0.1 --port 3030 --token ...]`：需 Wed 另行批准（見 issues/07）。

## 6. 幾時用邊個（決策表）

| 需求 | 用 |
|---|---|
| 查 API signature / enum / 單位 | `<cli> doc api`；唔夠再翻 `easyeda-api` skill（`~/.omp/agent/skills/easyeda-api`） |
| 開/建 project、畫原理圖/PCB、匯出 netlist/BOM/Gerber/STEP | `<cli>`（`eep` 或 `lceda`；同一個 project 揀定一個 app；session + `invoke` Source API / doc 操作） |
| 離線生成/驗證文件格式 | `easyeda-format` skill；驗證用零依賴 `validate-source.js` 或 `<cli> format validate`（未批 npm ajv） |
| 需求澄清、選型、佈局規則、驗收、盲審 | `easyeda-agent` + `pcb-layout-design` skill（`~/.omp/agent/skills/` 同 `ai-related/skills/`） |
| 舊 run-api-gateway | 唔用 |

## 7. 標準設計流程（grill → PRD → BOM → tickets → sch → PCB → 盲審）

0. **Grill**：需求唔清楚先用 `/grill`（或 `grill-with-docs`），分級 L1／L2／L3。L1 自主取捨但要寫低假設；L2 一輪 grill；L3 全 pipeline。
1. **PRD（人讀）** `design/PRD.md`：用途、接頭腳位、電氣規格、網表、機械、驗收、假設、變更記錄。範例：`design/PRD.md`（3V3 LDO 板）。
2. **BOM（JLCPCB／LCSC 真料號）** `design/BOM.md`：所有零件由 EasyEDA 系統庫揀（`lib_Device.search`），每個料號要實際揀到；BOM 用 `sch_ManufactureData.getBomFile(..., 'csv')` 回讀，欄位開 `LCSC 料號 Cxxxxx`。範例：`design/BOM.md`。
3. **Build tickets** `design/tickets.md`（v4 範本：`easyeda-official-skill-workflow/templates/tickets.md`）：mandatory-adaptive S1–S6（schematic）→ **T1–T10**（layout，v4 新增 T9 DFM、T10 3D；詳見 §7.3）；一次一張（WIP=1）、每張有 named evidence、fail 即停線；細板合併要書面理由。每張票有目標、步驟、量測、依賴、fail 處理；原理圖 chunk 之間 DRC 0 errors。
4. **原理圖**：逐 chunk invoke（`--code-file`）；pin 座標用 `SCH_SourcePin.getGeometry()` 回讀；wire 由 pin 座標出發；net label 對齊；save → reload → readback。**S1–S6 逐票驗收**：五區/對齊、label overlap 0（實測）、title-block intrusion 0（先查）、per-board strapping 表 vs netlist、保護清單、S6 blind review。**網表意圖 gate**：逐個預期 net 同實際 netlist diff；任何 1-pin net 即 fail；schematic/PCB/BOM/pinmap 四者一致（DRC 捉唔到漏網）。
5. **PCB**：擺位同送板前**必須逐條答** `ai-related/skills/docs/pcb-design-guardrails.md`（電源線寬 IPC-2221、去耦距離實測、銅／回流、MLCC DC bias derating、**JLCPCB DFM capabilities 對表**、逐層視覺證據、itemized DRC、PCB 幾何 lint、§18 按元件類別 placement 規則：USB2 port/speed/impedance truth（2層唔聲稱90Ω）/skew 0.25mm project target、SPI 50Ω/等長 100mil、電感 SW path ≤4mm/輸入電容 ≤3mm、晶振走線 ≤5mm）；數字表：`docs/pcb-numbers.json` + `docs/pcb-dfm-jlcpcb.md`。板框（mil）→ `importChanges` → **自動 layout 只做 seed**：`pcb_Document.startAutoLayout()` → `getAutoJobStatus` → 規則擺位校正（connector 貼邊、cap 貼 pin、差分對/SPI/晶振/電感跟 §18）→ **清舊走線**（否則 DRC clearance/connection error）→ 定 net class（GND ignore + 最後 pour；power 寬；clock/high-speed 排除）→ 關鍵網手布 → `startAutoRouting` 只跑餘下低速網 → refill/post-fix → save → `pcb_Drc.check` → readback → **vision check**：`pcb_Document.zoomToBoardOutline()` → `dmt_EditorControl.getCurrentRenderedAreaImage(tabId)` 存 PNG 並逐項睇（殘留走線、airwire、connector 位置、cap 距 pin、極性、重疊；規格見 `guardrails.md` §19）。證據要包 PNG、outline 尺寸、airwire 數、track/via 數、itemized DRC、auto-place/route 範圍同 net class。
### 7.1 v3 hard gates（2026-12-27；supersedes v2）
PCB 階段必修：**Gate A** 開工前數字規則表（`docs/pcb-design-guardrails.md` §0.1；先讀 module datasheet + hardware design guidelines 的 antenna keepout、per-board strapping 表，寫低 5V fuse 或書面無保護）→ **Gate B** 原理圖完整性（strapping 逐粒查，per-board strapping 表逐粒對 netlist（S3）；title-block intrusion 0 / 五區 / label overlap 0（S1–S5）；1-pin net fail；建議跑官方 `easyeda-schematic-review-skill` `--source cli --mode quick` 並存 report（coverage/skipped rules 要報））→ **Gate C** 擺位量測 + `studio-edul/pcb-layout-skill` `placement_check.py` ERROR 0 + vision check（清舊走線；可參考官方 `easyeda-enhanced-pcb-skill` 的 `fanout_gate.py`/layout refs）→ **Gate D** 走線後幾何 lint（45°/135° 開口、acute angle、clay corner、via 預算/近盤換層、電源寬、USB port/speed + skew 目標 ≤0.25 mm（project target，FS waiver ≤1.27 mm）、via 0/2/4 + corridor、pour net、stitching 數量/nearest-neighbor/keepout 0/corridor 0/islands、antenna keepout 再查）。45° 預設常規引擎 `cornerStyle: DEGREE_45`；ultra-fast 必須完整 `engineConfig`，禁止裸 `optimization:2`。**Gate D 工具前提**：先用 `eep doc api` 核實 track/pad/via/pour 回讀方法（improvements §5 未核實清單）；缺 API 就用 Gerber + 幾何掃描。`spice-model-skill` optional/預設 waiver；官方 skills 詳見 `docs/skill-evaluation-2026-12-27.md`。

6. **盲審**：獨立 session 只睇 PRD + 成品 + 證據；Stage A 連接／DRC／BOM，Stage B 佈局規則／release（`issues/09` 為範例）。盲審發現嘅規則缺口 → 寫入 guardrails，下次必查。研究依據（8 路 swarm）：`research/README.md` 同 `research/raw/`；auto-place vision check 報告：`research/auto-place-test/README.md`。
7. **Release gate**：輸出 readback + diff 上一版（Gerber 明示層、BOM/PnP encoding、BOM↔CPL↔schematic 一致、LCSC C-code + stock、JLCPCB 契約表 `docs/pcb-dfm-jlcpcb.md`、`docs/pcb-numbers.json`）；人 sign-off／waiver；唔用 silent order-URL API。
8. 交付標 `source-only` / `offline-verified` / `live-verified`；假設、未覆蓋項、改善項列低。

範本（ticket 09，3V3 LDO，`live-verified`）：`design/PRD.md`、`design/BOM.md`、`design/tickets.md`；流程證據 `evidence/09-*.json`。
註：09 當時係 L1 一次過起稿（冇 grill 回合），PRD/BOM/tickets 係事後補成模板；下次照上面逐 chunk 行。

### 7.2 v3 ticket + evidence execution（2026-12-27）

- **Ticket order:** S1 功能分區 → S2 net label → S3 strapping → S4 電源/USB 保護 → S5 title block/對齊 → S6 blind netlist；T1 板框/module/antenna keepout → T2 電源路徑 → T3 去耦 → T4 USB pair → T5 GND pour + stitching → T6 按鍵/header/debug/test points → T7 strapping 電阻 → T8 DRC/lint/盲審。
- **Fail-stop:** 一張票 fail 即停，唔開下一張；修好重跑該票同受影響 Gate；唔准喺 T8 直接改 layout 唔留記錄。細板合併票只准書面理由。
- **Evidence:** `evidence/S1-*.json`…`S6-*.json`、`T1-*.json`…`T8-*.json`；每張包 target/UUID、輸入 hash、量度 raw values、method、result。**v4.1 supersedes v3 state vocabulary:** use `PASS|FAIL|BLOCKED|N/A`; missing/skip/tool unavailable = `BLOCKED`, never PASS (see §7.4).
- **Gate B hard checks:** `sch_Drc.check(true,false,true)` itemized error 0（warnings 逐個記錄）、`sch_Document.checkComponentOverlaps()` unchecked=0、label overlap/title-block bbox method named（估算 = PENDING）、expected-nets diff 0、1-pin net 0、BOM 真 LCSC、五區 screenshot + blind review。
- **Gate C/D hard checks:** antenna keepout from module datasheet **+ hardware design guidelines**（S31 unlabelled margins 係 open item，module datasheet preliminary）；button same edge + body gap ≥6 mm（target 13）+ edge target ≤5/conditional ≤15 + 一手 chord test + finger circle；GND stitching target ≤5 mm hard >10 mm only waiver，keepout/corridor 0；USB port/speed/impedance truth，skew 0.25 target/1.27 hard，via 0/2/4 symmetry，1.5W corridor；no via-in-pad without POFV.
- **Starting values / API:** thresholds marked `starting_value` 可 Gate A override（書面理由）；`[UNVERIFIED]` APIs 要 fallback（native readback / Gerber scan / measured SVG bbox + visual counts）。Current unverified list: `docs/pcb-numbers.json` `workflow_v3.unverified`.
- **Templates:** `easyeda-official-skill-workflow/templates/RULES.md`（Gate A）及 `templates/tickets.md`（S/T tickets）。Research notes：`memory-bank/plans/2026-12-27-pcb-workflow-v3/research/`。

### 7.3 v4 ticket + evidence execution（2026-12-27；supersedes v3 ticket pipeline）

**New ticket model:** S1–S6 → T1–T10. New gates: **T9 DFM check** (after T8, before delivery) and **T10 3D model check** (T10a after T3/T6/T7 placement/Gate C, T10b after T8/T9). v4 fills five gaps found on XL1509: reversed polarized parts, courtyard overlap, unverified ratings vs silk claims, DFM manufacturability, 3D interference. `workflow_v4` in `docs/pcb-numbers.json` is authoritative for new boards; v3 §7.2 checks remain in force unless superseded.

- **Gate A ratings vs claims:** copy rating table from `templates/RULES.md`; every silk/PRD claim row (voltage max/min, current cont/peak, ambient) gets actual part rating + source/date + margin. Cap ≥ claim max ×1.25; diode reverse ≥ claim max ×1.25; inductor saturation ≥ peak ×1.2; connector covers claimed peak. Blank/unknown = unverified → downgrade claim or change part. Print no unverified claim.
- **Polarity gate (S4/T8):** generate polarized list from BOM (diode, LED, electrolytic/tantalum cap, IC, polarized connector); record symbol pin-name→pad map, anode/cathode/pin1 nets and current direction; S4 verifies by netlist pin-number readback **plus** library pin-name map (not by pin number alone); T8 verifies silk polarity marker for every polarized part. Mismatch stops PCB; reverse schematic+layout together, never rotate only on board.
- **Gate B values:** every electrical BOM part has non-empty schematic value field and displayed value matching BOM; blank L1/R1 etc. = fail.
- **Gate C courtyard:** overlap pairs (body+pads+assembly margin) = 0 before routing; hand-solder body gap ≥2 mm starting value; tall parts must not block iron access to low SMD; merge distance + courtyard pair list into `evidence/placement.json`; run T10a 7-view 3D check.
- **T9 DFM:** run after T8; per-item numeric JSON (`T9-dfm.json`) covering orientation/polarity, silk-on-pad, silk stroke/height, min trace/space, via/annular, pad spacing, courtyard, height table, board edge/fiducial/body-to-edge; severe = 0; warnings individually dispositioned; capture report/screenshot; EasyEDA Pro DFM menu/API location varies (`[UNVERIFIED]`), fallback DRC + geometry audit with named method.
- **T10 3D:** seven views (front/back/left/right/top/bottom/oblique); interference pairs = 0; connector orientation/mating space; M3 screw/head/tool access; LED/switch access; max height vs enclosure; polarity consistency; missing 3D models listed with alternate height/2D verification. T10a after placement, T10b after T8/T9.
- **Blind review (S6/T8) additions:** Stage A: polarity table vs netlist, current path trace, ratings table no blanks. Stage B: courtyard overlap pairs = 0, buck/switching hot-loop trace + area, DFM severe = 0/warnings dispositioned, 3D screenshots complete/interference = 0. No summary “looked OK”.
- **Evidence:** `evidence/polarity-table.json`, `evidence/values.json`, `evidence/placement.json`, `evidence/T9-dfm.json` + report, `evidence/T10a-3d.json`/`T10b-3d.json` + 7 screenshots, `evidence/T8-blind-review.json`. Missing coverage/unverified API = `BLOCKED`, never PASS.
- **Fail-stop:** reversed direction returns to S4+T8; courtyard returns to Gate C; rating/claim conflict returns to Gate A (change part or downgrade claim); DFM severe returns to owning ticket and rerun T9; 3D interference returns to placement and rerun courtyard+T10.

### 7.4 v4.1 independent verification and release refinements（2026-12-27）

- **Evidence gate:** before Gate B require all `evidence/S1..S6` files with board/revision/date/result/source_hash; missing = `BLOCKED`. States: `PASS | FAIL | BLOCKED | N/A`; record structured fields (`check_id, board_revision, source_hash, rule_version, expected, actual, objects_checked, tool_version, evidence_file, status`). Tickets do not authorize release.
- **Independent assertions:** `design/assertions.json` authored from PRD before build, verified deterministically against schematic+PCB (pin-net, distinct nets, exact BOM identity, polarity chain, silk, package artifacts). Author cannot derive expectations from own design. Regression-test known-bad mutations (reverse D1/D2, silk-only reversal, C3/C4 overlap, wrong pour net, XL1509-ADJE1, old Gerber ZIP); unavailable = BLOCKED.
- **Exact BOM identity:** manufacturer + full MPN + LCSC code + package drawing + footprint revision + ratings + approved substitutions; reconcile procurement BOM; family shorthand insufficient; substitution requires new gate.
- **Polarity full chain:** all parts polarized by default except proven nonpolar allowlist; include TVS/MOSFET/BJT/electrolytic; chain datasheet terminal→symbol pin→footprint pad→pad net→physical package→exported silk→assembly placement; silk-only reversal must fail.
- **Courtyard fix:** overlap pairs 0 is hard; 2 mm body gap recommended only for non-critical parts; critical switching loop/decoupling prioritise electrical distance with documented solder order/iron access. Body envelope from datasheet max dimensions+tolerance; T10 covers model coverage, connector mating, screw head/tool, assembly tolerance.
- **Operating envelope & power layout:** min/nom/max matrix (VIN terminal/after drop, VOUT, load 0-max, ambient, startup, transient, ripple, inductor peak); MLCC effective C after DC bias; tantalum ≥2×; inductor peak Iout+ΔI/2 incl. tolerance and IC current limit; IC/diode power/thermal; cap ripple current. Low input check `VIN_min - D1_Vf - dropout >= datasheet min`. Dedicated power-layout review: actual commutation loop, ground return per layer, SW copper, FB pickup/separation, cap paths, U1/D2 thermal; loop area numeric/ref limit.
- **Interface contract:** mating-side drawing pin map, voltage/current domain, direction, backfeed, combined pulls, connector interchangeability/reverse insertion; identical J1/J2 needs keying/distinct connector or recorded risk control.
- **Order/T11/T12:** T8 → T9 DFM on candidate Gerber/drill (clean revision dir, CAM review) → T10b 3D → T11 final package verification/hashes/release without regenerate → Gate D sign-off → T12 first-article. Any layout/copper change reruns from T8. `saveFileToFileSystem` overwrite returns false; verify return/hashes; truncated/unrecognized DFM report or unavailable external JLCDFM = `BLOCKED`. T12: unpowered check, current-limited low-voltage start, no-load VOUT, load/temp, EN, ripple/SW overshoot, thermal, integration; polarity fix restarts step 1; TP1 is after D1; EN active-low.
- **Profiles:** switching_power mandatory polarity/ratings/power-layout/first-article; non-HS 90° advisory; stitching is return-path coverage not uniform grid; trace width needs current/copper/length/layer/temp/voltage drop; USB 90 Ω only when USB present.

### 7.5 v5 authoritative verification（2026-12-27；supersedes conflicting v4.1 rules）

- Precedence `workflow_v5 > workflow_v4_1 > workflow_v4 > workflow_v3`; machine rules in `docs/pcb-numbers.json` → `workflow_v5`; ticket plan `memory-bank/plans/2026-12-27-pcb-workflow-v5/tickets.md`.
- **Gate 0** before real projects: record which CLI (`eep` or `lceda`) + installed editor/CLI/API signatures (`<cli> doc api`), result schemas, read/write, state consistency, save/reload/export; unit/coverage fixtures (100 mil=2.540 mm, 1000 mil=25.400 mm, 10 mil=0.254 mm, 5 mm pads, known via count, deliberate angle/antenna intrusion, rotated/bottom/mirrored/non-circular/arc/polygon/locked/fill). Empty/partial coverage = `BLOCKED`/`FAIL`, never PASS; live qualification remains `BLOCKED` until executed.
- **Asking state before T1:** after Gate B, enter `AWAITING_USER` and ask `manual_draft_user` vs `ai_automatic`; no silent default. Record the choice in `design/user-decisions.json` and pass `scripts/pcb_v5/user_decision.py check` (exit 3 means still `AWAITING_USER`, do not start T1). Manual mode waits for the user's saved layout/hash before AI verifies; AI mode proceeds under the same T1–T11 gates.
- **Gate A profiles** additive (`passive_carrier`, `digital_module`, `esp32_carrier`, `ldo_power`, `buck_power`, `rf_high_speed`, `enclosure_dependent`); unknown/empty = FAIL.
- **Before schematic**: freeze `design/assertions.json` from the PRD/datasheet; generator must not rewrite expectations after design. Deterministic verifier checks exact MPN/package, role-specific polarity, required/forbidden connections, ERC, voltage domains, backfeed, logic thresholds, combined strap pulls, USB endpoint/peripheral, connector keying.
- **Evidence**: `PASS|FAIL|BLOCKED|UNKNOWN|N/A`; each record binds design revision, artifact digest, rule digest, verifier/editor version, raw evidence, coverage; `FAIL/BLOCKED/UNKNOWN` block release; human approves exact package hash. Typed changes invalidate downstream evidence per `workflow_v5.invalidation_graph`.
- **Downgraded contradictions:** non-HS 90° advisory; no universal 2-via signal cap; stitching = return-path coverage; fixed five-zone = example; unexplained single-pin nets only; pour may be trunk if verified; 2 mm gap recommendation only for non-critical parts; USB skew 0.25 mm is project target (FS waiver ≤5 mm); total-via >20% investigation trigger. See workflow doc v5 section and `docs/pcb-design-guardrails.md` §20.
- **Offline commands:** `python3 -m unittest discover -s evals/pcb_v5 -p 'test_*.py' -v`; `./evals/eval-pcb-numbers.sh`. Real EDA/DFM/hardware items remain `BLOCKED` until actual runs.

## 8. 實測狀態

| 項目 | 狀態 | 證據 |
|---|---|---|
| CLI + doctor 連線 | live-verified | `evidence/01-*.json` |
| Headless session 開/關 | live-verified | `evidence/05-*.json` |
| Source API 擺件/連線/DRC/netlist/BOM | live-verified | `evidence/05-02..05-13` |
| save → reload → readback | live-verified | `evidence/05-13-reload-readback.json` |
| 離線格式 validator（零依賴）+ CLI validate | offline-verified | `evidence/06-*.json` |
| MCP stdio | 未批准，未測 | `issues/07` |
| 真實設計首跑 | 見 `issues/09` 同 `evidence/09-*` | |
| 現有 skill 落點 | easyeda-agent v1.27.0、pcb-layout-design（源 repo），copy 入 `ai-related/skills` 再 symlink 回 omp | `evidence/02-locate-skills.md` |

## 9. 專案目錄

- `SPEC.md` 手冊原文；`issues/` tickets；`evidence/` 證據 JSON/MD；`tracer/` tracer JS + 離線 source。
- Skills repo：`/Users/wed/Documents/project/ai-related/skills`（4 個 EasyEDA skill + sources.json/MANIFEST/NOTICE 記錄）；omp symlinks 指向它。
- omp command：`~/.omp/agent/commands/easyeda.md`（`/easyeda`）。
