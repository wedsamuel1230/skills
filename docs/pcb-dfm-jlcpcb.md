# JLCPCB / LCSC DFM 合併表（fabrication + assembly）

> 2026-12-26/27 整合自 Keenable 搜尋、JLCPCB 官方 capabilities／help（快取 2026-12 版）同研究 swarm raw/04。
> 落單前**一定**重查：https://jlcpcb.com/capabilities/ （分層級，非單一預設）。無版本號 → 當日 quote 為準。

## 1. 製造能力（Fabrication）

| 項目 | 1–2 層 1 oz | 4+ 層 1 oz | 2 oz / 其他 |
|---|---|---|---|
| 最細 trace / space | **0.10 / 0.10 mm**（4/4 mil） | 0.09 / 0.09 mm（3.5 mil；3 mil 只 BGA fan-out） | 2 oz 2L 0.16/0.16 mm；多層 0.15/0.15 mm；更高銅重更闊 |
| 過孔 hole / diameter | min hole 0.15 mm；via diameter ≥ hole+0.1 mm（建議 0.25 mm） | 同 | 0.10 mm hole 需 ≤1 mm 板厚、ENIG/OSP、加費 |
| PTH annular ring | **建議 0.25 mm**；絕對 min 0.18 mm | 建議 0.20 mm；min 0.15 mm | 2 oz ≥0.254 mm；NPTH pad ≥0.45 mm |
| 銅到板邊 | routed ≥ **0.2 mm**；V-cut ≥0.4 mm | 同 | — |
| Solder mask dam | **0.10 mm**（綠/紅/黃/藍/紫）；0.13 mm（黑/白） | 同 | 2 oz ≥0.20 mm；LDI opening 1:1；標準 expansion 0.05 mm/side |
| Silkscreen | stroke ≥ **0.15 mm**、字高 ≥ **1.0 mm**、離 pad ≥0.15 mm；比例 1:6 | 同 | 高精度 0.10 mm / 0.8 mm；CAM 會自動裁走違規 |
| 板尺寸 | min 3×3 mm；2 層 max 670×600 mm；4 層 663×593 mm | 6+ 層 656×586 mm | — |
| 板厚 | FR4 0.4/0.6/0.8/1.0/1.2/1.6/2.0 mm；≥2.5 mm 要 12+ 層 | 同 | — |
| 銅重 | 2 層外層 1/2/2.5/3.5/4.5 oz | 多層外層 1 或 2 oz；內層 0.5/1/2 oz（預設 0.5） | — |
| 細孔 / 細線 | 0.6 mm 孔、0.3 mm 線 — 標準內 | 有額外收費門檻，查當日能力表 | — |

## 2. 組裝能力（PCBA / SMT）

| 項目 | Economic | Standard |
|---|---|---|
| 面數 | **單面** | 雙面 |
| 層數 / 板厚 | 2/4/6 層；0.8–1.6 mm | 1–32 層；0.8–2.0 mm |
| 最小封裝 / pitch | **0402** 起；≥0.4 mm pitch | 01005 起；≥0.35 mm pitch |
| 板尺寸 / 數量 | 10×10–470×500 mm；2–50 pcs | 70×70–460×500 mm；2–80k pcs |
| 元件類型 | 限 JLC 庫存、Basic/Extended | Basic + Extended；Extended 收 feeder 費 |
| 費用 | setup $8.18；extended part $3.07/款 | setup $25.56 單面（$51.12 雙面）；feeder $1.53/part |
| 邊距 | 5 mm edge rail；3–4 粒 Ø1 mm fiducial 距板邊 ≥3.35 mm | 同（Standard 必須；Economic 唔必須） |
| 元件體到板邊 | ≥2.5 mm（assembly T&C；另一文檔寫 0.5 mm，保守用 2.5 mm） | 同 |
| 其他 | 只有單面貼片；有 Standard-only 料就強制上 Standard | 可雙面 |

## 3. BOM / CPL 契約（必須照跟）

- [ ] 每個 refdes **大細寫完全一致**、唯一，BOM 同 CPL 同樣
- [ ] 每行 BOM ≤ **200** 個 refs
- [ ] **一個 CPL** 包晒 Top + Bottom；座標單位 **mm**
- [ ] Designator 彼此相距 > **0.2 mm**；旋轉零點跟 JLC（同 EasyEDA 未必一樣）
- [ ] 每顆有 **MPN** 同 **LCSC C-code `Cxxxxx`**、package 匹配
- [ ] 有 polarity 元件（LED、二極管、電解、IC）絲印有清楚極性標記，唔會被 body 蓋住
- [ ] 無缺貨／短裝；Extended part 費用預先計
- [ ] Placement confirmation（72 小時內）由人睇過先落單

## 4. 常見 CAM / QC hold（要避免）

| 問題 | 後果 | 防止 |
|---|---|---|
| 缺 paste / 層錯 | 最常見 SMT 延誤 | export 後逐層核對；Gerber 明示 layer list |
| Outline 缺／重疊／非閉合 | 尺寸無法確認 | 畫單一閉合 board outline 喺 BoardOutline 層 |
| Slot / 非圓孔 layer 錯 | 開孔消失 | drill 非圓孔用正確層 |
| 線距、pad 距太近 | CAM 報 clearance / 減銅 | 留 ≥ 0.15 mm（> absolute min） |
| Annular ring 太細 | 生產報錯／加費 | ≥ 0.25 mm 建議值 |
| BOM refdes 大小寫唔對、重複、漏 MPN | No Part Selected / 漏貼 | 出 BOM 前 lint |
| 旋轉零點錯 | 所有件轉錯角度 | 用 EasyEDA 封裝 + JLC placement preview 人檢 |
| Via-in-pad 未塞 | 焊錫漏走 | 禁止，或用 POFV（0.20–0.50 mm、AR ≥0.05） |
| 絲印壓 pad | CAM 被裁走 / 極性唔清 | 絲印離 pad ≥0.15 mm、字高 ≥1.0 mm |
| 細長銅絲（sliver）、尖角 | CAM 報 DFM | 加 teardrop／清角；refill 後睇 |

（EasyEDA 官方 extension `eext-jlc-order-dfm-checker` 有 18 項 PCB + 7 項 SMT 檢查，可作參考。）

## 5. 我們 pipeline 嘅 DFM gate

1. `eep` 推完 PCB → `pcb_Drc.check(true,false,false)` = true（0 errors）。
2. 自己用 `docs/pcb-numbers.json` 對每條線／過孔／板邊／絲印對 table。
3. Export Gerber（明示 layer list）、drill、BOM（CSV→驗 UTF-16LE/TSV）、CPL。
4. BOM ↔ CPL ↔ schematic ↔ netlist 交叉對賬（refdes、LCSC code、封裝、數量）。
5. 計 JLCPCB Economic/Standard 可否：層數、板厚、面數、最細封裝、最低 pitch、fiducial、edge rail。
6. 人睇 JLC placement preview（72 小時內）才 approve 落單。

## 5.1 v4 T9 DFM gate（2026-12-27）

- T8 DRC/lint 通過後才跑；**severe = 0** 才可交付；warning 逐項寫「真錯已改」或「誤報理由 + 人工確認」。
- 逐項數字入 `evidence/T9-dfm.json`：component orientation/polarity、silk-on-pad、silk stroke/height、min trace/space、via hole/diameter/annular、pad spacing、courtyard overlap、component height table、board edge/Mark/fiducial、body-to-edge、missing 3D model/height。
- Limits 同步自 `docs/pcb-numbers.json` `workflow_v4.dfm_gate.limits`（JLCPCB 2-layer 1oz：trace/space 0.10 mm、design 0.15 mm；via hole 0.15 mm/dia 0.25 mm、design 0.30/0.60 mm；annular recommended 0.25 mm；silk stroke 0.15 mm、height 1.0 mm、silk-to-pad 0.15 mm；copper-to-edge 0.20 mm; mask dam 0.10 mm; min board 3×3 mm; max 670×600 mm）。
- EasyEDA Pro DFM 分析菜單/API 隨版本變（`[UNVERIFIED]`）：第一次跑截圖記錄實際菜單同報告格式；冇原生 DFM 就用 DRC + 幾何/絲印 audit，方法具名（唔准只因工具冇按鈕就當 PASS）。
- DFM 唔代替極性表：DFM 查封裝方向同絲印一致；S4 極性表查 symbol/net 方向啱唔啱，兩邊都要。

## 5.2 v4.1 package verification（T11）及分工

- 順序：freeze revision → rebuild pours → full DRC/connectivity → export candidate Gerber/drill to **clean revision-specific directory** → verify return values/hashes → independent CAM inspection → DFM on **exact** package → T10b 3D recheck → resolve/release without regenerating → Gate D sign-off.
- `saveFileToFileSystem` 遇到已存在檔案會拒絕覆寫並回 false；要檢查 return 為成功，唔可以只睇 `ok:true`；每次 export 寫新 revision dir，記低 SHA-256 同檔案清單。
- 外部 JLCDFM 對住已 export Gerber/drill 先最準；JLCDFM 報表 severity 名（Danger/Warning/Good）要映射到 severe/warning；只保留前 50 條或 truncated/unrecognized report = `BLOCKED`，唔准當 pass。EasyEDA 內置 DFM 只係補充，不可取代對交付 package 嘅檢查。
- 任何 layout/copper 改動令 T8/T9/T10 證據失效，由 T8 重跑再 generate 新 rev；release 後唔准再 regenerate。
- 本機未能執行 JLCDFM 時，T9/T11 對外部 DFM 項標 `BLOCKED`（可先完成 DRC+幾何/絲印 audit fallback 並如實列未覆蓋項，不可寫「DFM PASS」）。

## 6. 來源
- JLCPCB capabilities: https://jlcpcb.com/capabilities/
- JLCPCB assembly capabilities: https://jlcpcb.com/capabilities/pcb-assembly-capabilities
- BOM/CPL advice: https://jlcpcb.com/help/article/advice-for-bom-and-cpl-files-preparation
- PCBA matching guides: https://jlcpcb.com/help/article/common-bom-and-cpl-matching-issues-and-explanations
- PCB assembly price: https://jlcpcb.com/help/article/pcb-assembly-price
- Solder mask: https://jlcpcb.com/blog/basic-design-of-solder-mask
- Silkscreen: https://jlcpcb.com/blog/character-design-specifications
- Via-in-pad: https://jlcpcb.com/blog/via-in-pad-design-deep-dive
- Ordering instructions: https://jlcpcb.com/help/article/instructions-for-ordering
- 研究 raw/04：`easyeda-official-skill-workflow/research/raw/04-jlcpcb-dfm.md`
