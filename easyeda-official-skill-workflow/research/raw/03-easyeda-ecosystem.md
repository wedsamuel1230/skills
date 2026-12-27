# Slice 3 — EasyEDA Pro CLI / API / MCP ecosystem

## Key findings

1. **Official automation is now CLI-first.** EasyEDA Pro desktop ships `easyeda-pro` (international) / `lceda-pro` (mainland), v4.1.70+, with no separate install: sessions (`open`, `session list`), `invoke` JS against `eda.*`, `doctor`, `doc api|format`, JSON envelopes, MCP-server mode. Browser/online editions do not support sessions or the bridge. ([CLI docs](https://prodocs.easyeda.com/en/api/guide/cli.html), [easyeda-client-cli](https://github.com/easyeda/easyeda-client-cli))
2. **The extension API is the shared substrate.** `easyeda-api-skill` documents 182 classes, 121 enums, 326 interfaces, 42 type aliases; `eda.*` runs async JS. Source APIs (schematic public; PCB alpha) are faster and page-independent; document-layer APIs handle canvas behaviour. ([easyeda-api-skill](https://github.com/easyeda/easyeda-api-skill), [AI guide](https://prodocs.easyeda.com/storage/texts/api/guide/how-to-start-for-ai.md))
3. **Official `run-api-gateway` v2 is an MCP/HTTP bridge, now secondary to the CLI.** It exposes `eda_context`, `_project`, `_api`, `_library`, `_pcb`, `_schematic`, `_check`, `_export`, `_view`, `_order`, `_task`, `_call`, `_script`; supports HTTP/stdio MCP, browser WebSocket fallback, and multi-window `window` targeting. v2 uses ports 49800–49809; old 49620–49629 is retired. The maintainer recommends the built-in CLI over it. ([README](https://github.com/easyeda/eext-run-api-gateway), [releases](https://github.com/easyeda/eext-run-api-gateway/releases))
4. **`zhoushoujianwork/easyeda-agent` is the most complete agent wrapper.** CLI/daemon + `.eext` connector + skill; daemon port 60832; 40+ schematic and 50+ PCB subcommands; 15 MCP tools (arbitrary JS deliberately hidden). Covers LCSC search, wiring, placement, 2–32-layer stackup, routing, pours, DRC, silkscreen, Gerber/BOM/PnP, and save/reload verification. ([repo](https://github.com/zhoushoujianwork/easyeda-agent), [MCP README](https://github.com/zhoushoujianwork/easyeda-agent/blob/main/mcp/README.md), [CLI README](https://github.com/zhoushoujianwork/easyeda-agent/blob/main/docs/cli/README.md))
5. **Community MCPs solve the same quirks differently.** `zzvllvzz/easyeda-mcp` batches draws with netlist/DRC guards, rollback and `trial`; `SrijanCherupally/EasyEDA-MCP` has 41 tools, hub on :18765, live JLCPCB stock, data-rendered snapshots; `oaslananka/easyeda-mcp-pro` is profile-gated (89 core → 145 experimental) with local and experimental cloud paths. `easyeda-api-skill` is now docs-only; `easyeda-format-skill` generates and validates V3/V4 source. ([zzvllvzz](https://github.com/zzvllvzz/easyeda-mcp), [Srijan](https://github.com/SrijanCherupally/EasyEDA-MCP), [mcp-pro](https://github.com/oaslananka/easyeda-mcp-pro), [format](https://github.com/easyeda/easyeda-format-skill))
6. **Usual workflow:** choose LCSC parts → draw schematic with wires/flags → assert netlist → sync/place/route PCB → repeat DRC → export Gerber/BOM/PnP → save, reopen, read back. JLCPCB’s tutorial drives headless half-offline `.eprj3` with one JSON log per command; a reference 32×8 LED badge reached DRC 0, with autoroute taking 144 s. ([tutorial](https://jlcpcb.com/blog/easyeda-pro-cli-tutorial), [CLI post](https://jlcpcb.com/blog/easyeda-pro-cli-ai-pcb-design))

## Concrete numbers / rules

| Item | Rule | Source |
|---|---|---|
| CLI / Source-API floor | CLI v4.1.70+; Source v4.1.83+; persist wait v4.1.106+; canvas wait v4.1.118+ | [CLI skill](https://github.com/easyeda/easyeda-cli-skill) |
| Agent host | easyeda-agent: EasyEDA Pro V4.1.60+ recommended; ports 60832–60841; 15 MCP tools | [agent README](https://github.com/zhoushoujianwork/easyeda-agent) |
| Gateway / MCP ports | Gateway v2: 49800–49809; old 49620–49629 retired; MCP hub: 18765 | [gateway](https://github.com/easyeda/eext-run-api-gateway), [Srijan](https://github.com/SrijanCherupally/EasyEDA-MCP) |
| Units | PCB = mil; schematic = 0.01 in; DRC positions = 0.01 in; pour paths = 10 mil; 1 mm ≈ 39.37 PCB / 3.937 schematic units | [API skill](https://github.com/easyeda/easyeda-api-skill), [traps](https://github.com/daishuge/pcb-skill/blob/main/skills/pcb/references/05-easyeda-mcp.md) |
| Exports | Gerber without explicit `layers` writes only copper+drill, 9 vs 17 files; BOM/PnP are UTF-16LE TSV (sometimes `.csv` is XLSX); plated drill double-counts vias (1057 vs 540) | [traps T24/T26/T28](https://github.com/daishuge/pcb-skill/blob/main/skills/pcb/references/05-easyeda-mcp.md) |
| Limits | No undo; schematic DRC only boolean/count; stackup 2–32 layers; no Er/dielectric/copper-weight readback | [agent README](https://github.com/zhoushoujianwork/easyeda-agent), [survey](https://github.com/zhoushoujianwork/easyeda-agent/blob/main/docs/ecosystem-survey.md) |

## Failure modes others hit

- **Success returns wrong state:** `pcb_import_changes` returned true but placed 0 parts; `document_load_from_file` returned true after writing 25/477 wires and 142/149 designators; `pcb_rebuild_pours` reported 5 rebuilt/0 empty while pads stayed unconnected. ([traps T13/T14/T18](https://github.com/daishuge/pcb-skill/blob/main/skills/pcb/references/05-easyeda-mcp.md))
- **Net ports merge nets at scale:** 149 components / 109 nets / 256 ports passed DRC, yet 5 nets resolved wrongly; threshold observed around 180–263 terminators. Flags fixed it. ([T1](https://github.com/daishuge/pcb-skill/blob/main/skills/pcb/references/05-easyeda-mcp.md))
- **Schematic DRC is async and count-only;** stale results varied “3 warnings” vs “1 error + 21 warnings”; library pin geometry is Y-down and mirrors parts if used directly; unique-ID collisions let netlist reads rename parts. ([T2–T4](https://github.com/daishuge/pcb-skill/blob/main/skills/pcb/references/05-easyeda-mcp.md))
- **PCB state disagrees with rules:** 4-layer rules/stackup showed `layerStatus:0`; physical stackup API is a stub reverting on restart; pad-number dicts collapse multi-land pads (402 vs 935); via modify rounds dimensions; drills use outline clearance. ([T5–T12](https://github.com/daishuge/pcb-skill/blob/main/skills/pcb/references/05-easyeda-mcp.md))
- **Autoroute hazards:** partial-net runs worsened boards; vias dropped into pads; power nets narrowed to 0.091 mm; FreeRouting hung on disjoint protected nets and dropped 15 nets including 3.3 V. ([traps §autorouter](https://github.com/daishuge/pcb-skill/blob/main/skills/pcb/references/05-easyeda-mcp.md))
- **Runtime traps:** modal dialogs block MCP calls; minimising drops WebSocket and slows timers; no programmable undo; global DRC-rule write deadlocked in v2.2.47.x; standalone project creation/import fails. ([zzvllvzz](https://github.com/zzvllvzz/easyeda-mcp), [cheewee2000](https://github.com/cheewee2000/easyeda-mcp), [T20–T21](https://github.com/daishuge/pcb-skill/blob/main/skills/pcb/references/05-easyeda-mcp.md))

## What others do

- **Layered gates:** schematic `layout-lint → check → bridge-check → DRC`; PCB `layout-lint → check → native DRC`; save → reload → readback. ([easyeda-agent](https://github.com/zhoushoujianwork/easyeda-agent))
- **Transactional edits:** batch operations; netlist/DRC before-and-after guards; rollback or `trial:true`; refuse deleting parts on trial. ([zzvllvzz](https://github.com/zzvllvzz/easyeda-mcp))
- **Assert exported netlist, not DRC:** 203 must-connect, 37 must-not-connect, 18 must-be-open checks; cold restart/reopen before final DRC. ([T1/recipe](https://github.com/daishuge/pcb-skill/blob/main/skills/pcb/references/05-easyeda-mcp.md))
- **Separate read/write/export permissions** with explicit confirmation; treat DRC/BOM/exports as evidence, not certification. ([mcp-pro](https://github.com/oaslananka/easyeda-mcp-pro))
- **Never hand-edit `.eprj3`; use half-offline local projects, headless sessions and JSON logs.** ([JLCPCB](https://jlcpcb.com/blog/easyeda-pro-cli-tutorial))

## Implications for our EasyEDA CLI pipeline

- Use the built-in CLI as primary (`easyeda-pro`, not `eep`), with version/feature gates and `run-api-gateway`/`easyeda-agent` fallback for older or browser hosts.
- Wrap raw JS in typed, auditable actions; require project/doc/window targeting, as `easyeda-agent` does, rather than bypassing `doc`/`project` guards.
- Prefer Source APIs + both barriers (`waitForPersistReady`, `waitForAllDocsConsistent`); verify PCB Source APIs on the exact build (alpha).
- Treat `ok` as transport success only: compare record counts, designator sets, pin→net maps and pad nets; rerun DRC until stable; save, restart, reopen.
- Generate Gerbers with an explicit layer list and verify file count; sniff BOM/PnP encoding and format; keep backups/cold project exports.
- Scope limitations honestly: no smart push/interactive routing, teardrop creation, SPICE, EM/thermal, or controlled-impedance fields; local bridges lack per-action approval.

## Gaps / uncertainties

- No upstream binary named `eep` was found; confirm whether it is our internal alias.
- Official docs lag the client; PCB Source APIs are alpha without published signatures.
- Most traps were measured on EasyEDA 3.2.148–3.2.209; 4.1.70+ CLI/gateway v2.1.0 behaviour is newer and less independently audited.
- EasyEDA-agent showcase boards were not fabricated; community evidence is mostly single-project, single-author reports. Test version-pinned; do not assume parity across OSes or web/desktop.