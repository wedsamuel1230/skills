# Slice 1: AI / LLM Agent PCB Design Workflows

## Key findings

1. **Dominant architecture is "LLM plans, deterministic engine draws."** Gordian's agent never emits coordinates or copper; it produces a netlist + flexbox-like layout tree, compiled to `.kicad_sch`, then deterministic placement + Freerouting + KiCad DRC. Seven tools only: `search_symbols`, `symbol_info`, `build`, `erc`, `render`, `review`, `finish`; `finish` gates on clean build + ERC + visual review ≥8/10. https://github.com/Gordian-EDA/agent
2. **MCP servers are the common integration layer.** Copperpour (KiCad 10/11, single Rust binary, 327 tools/33 on-demand toolsets, ~4,600-token starter kit, `kicad-cli` for ERC/DRC, Specctra/Freerouting, JLCPCB catalog ~800k parts): https://github.com/Copperpour/Copperpour. EasyEDA has both an official CLI with built-in MCP (`easyeda-pro --mcp stdio|http`): https://prodocs.easyeda.com/docs/cli-for-ai.md and a community MCP (easyeda-copilot, 240★): https://github.com/biosshot/easyeda-copilot.
3. **Official EasyEDA Pro AI demo validates the CLI workflow end-to-end.** Prompt → project → schematic → part selection → PCB → import changes → placement/routing → DRC 0 → Gerber/BOM/pick-and-place; reference board 294 parts, 4-layer 96.5×49.5 mm, ~24 min-class long run; agent must check `ok`, files on disk, use readiness barriers (`waitForPersistReady`, `waitForAllDocsConsistent`). https://github.com/easyeda/easyeda-cli-mcp-feature-demo and https://prodocs.easyeda.com/docs/cli-for-ai.md
4. **Code-as-hardware is a second school.** atopile (4,296★, MIT compiler, `.ato` DSL, built-in agent placing/routing, validator with 15 manufacturing rule types + shorts/opens/3D collision/IPC-2221 clearance; full agent run ~24 min): https://github.com/atopile/atopile and https://atopile.io/blog/atopile-0-16-15. JITX uses Python + user's AI assistant + Ansys HFSS loop: https://docs.jitx.com/en/latest/ and https://atopile.io/compare/jitx
5. **Benchmarks show severe functional gap despite parseable output.** EDA Bench (35 KiCad tasks): every harness builds parseable projects (Codex GPT-5.5 medium 35/35) yet revised weighted score 0.0014–0.0148; fresh sweep 2.18%; none of 6 traced agents ran KiCad ERC/DRC before stopping. https://github.com/EDA-bench/eda-bench
6. **PCB Gym:** frontier LLMs produce DRC-valid, fully routed boards on **32.1%** of attempts; frequent mistake: routing power rails like ordinary signals. https://neurips.cc/virtual/2026/loc/paris/161602
7. **PCB-Bench (ICLR 2026):** ~3,700 text QA, ~500 multimodal, 170+ complete projects; substantial gaps in spatial placement reasoning and design-rule compliance. https://proceedings.iclr.cc/paper_files/paper/2026/hash/051f3997af1dd65da8e14397b6a72f8e-Abstract-Conference.html
8. **Structured verification beats free-form generation.** PCBSchemaGen uses a deterministic 5-layer verifier with pin-level error localization + bandit refinement; Gemma-4-31B passes 81.3% on PCBBench. https://arxiv.org/abs/2602.00510. PCBWorld: engine-grounded KiCad routing with DRC feedback; LLM agents beat open-loop; RL policy lagged Freerouting on large boards. https://arxiv.org/abs/2607.05915
9. **Verification-gated reviews are emerging:** `pcb-inspector` multi-layer review pipeline https://github.com/takzen/pcb-inspector; "the agent proposes; the tools measure… 'nothing checked' can never pass as 'all clear'" https://github.com/berenrusatci/kicad-pcb-agent; ERC/DRC "from kicad-cli, never from the model" https://github.com/Yuchan-00/EDA_Engineer_Skill.

## Concrete numbers / rules

| Item | Value | Source |
|---|---|---|
| EDA Bench tasks / max human ref score | 35 / 1.0 | https://github.com/EDA-bench/eda-bench |
| Codex GPT-5.5 builds / revised score | 35/35 / 0.92% (medium); 1.48% (xhigh) | same |
| Traced agents running ERC/DRC | 0 of 6 | same |
| PCB Gym DRC-valid + fully routed | 32.1% attempts | https://neurips.cc/virtual/2026/loc/paris/161602 |
| PCBSchemaGen pass rate (31B) | 81.3% over 227 tasks | https://arxiv.org/abs/2602.00510 |
| EasyEDA reference board | 294 parts, 96.5×49.5 mm, 4-layer, DRC 0 | https://github.com/easyeda/easyeda-cli-mcp-feature-demo |
| atopile validator rules | 15 mfg rule types + shorts/opens/3D/IPC-2221 | https://atopile.io/blog/atopile-0-16-15 |
| Response refresh latency (EasyEDA Source API) | ~1 s (async netlist/DRC) | https://prodocs.easyeda.com/docs/cli-for-ai.md |

## Failure modes reported

- Wrong external pin mapping 76/99 projects; isolated/split nets 73/99; shorts 70/99; missing required circuits 70/99; unpowered active devices 18/99; high-speed routing failures 12/99. https://github.com/EDA-bench/eda-bench
- EasyEDA demo: "AI-generated schematics need manual review… netlist and BOM can differ between runs"; no SPICE/EM/thermal via CLI; non-deterministic placement/tracks. https://github.com/easyeda/easyeda-cli-mcp-feature-demo
- EasyEDA pitfalls: never compute pin coordinates yourself (read `SCH_SourcePin.getGeometry()`); don't edit `.eprj3` while editor is open (two-way sync); `invoke ok:true` ≠ business success; only top-level `ok` check breaks for `invoke`/`format validate`. https://prodocs.easyeda.com/docs/cli-for-ai.md
- Routing power rails like signals (PCB Gym); over-reliance on visual plausibility; grader false negatives/representation sensitivity (EDA Bench: 24/295 faults unchanged, route-width change dropped score). https://github.com/EDA-bench/eda-bench

## What others do (workflow)

1. Discover parts (LCSC/JLCPCB stock) → search symbols + pin tables.
2. Emit netlist/structured design (never raw coordinates) → deterministic schematic compile.
3. ERC + render/visual critic (+ VLM rubric); patch with stable IDs on failure.
4. Import/sync → placement plan (functional groups, edge connectors, courtyard density) → routing (Freerouting/Specctra or AI-assisted staged).
5. DRC gate + connectivity/copper-fill verification + decoupling/power-rail audits.
6. Exports + manual/checkpoint approval at risky sync steps; `easyeda-copilot` sequence: `SCOPE → SELECT → OPEN → INSPECT → MUTATE → WAIT → VERIFY → DECIDE → STOP`. https://github.com/biosshot/easyeda-copilot/blob/main/mcp/docs/workflow.md

## Implications for our EasyEDA CLI pipeline

- Encode fail-closed gates: DRC 0, netlist connectivity/unrouted count, BOM in-stock, build/compile ok all checked from tool output, never model claims (EDA Bench + Gordian pattern).
- Use structured artifacts (netlist/plan JSON) and deterministic geometry; read pin geometry via `getGeometry()`, batch 20–25 components, use readiness barriers instead of sleeps. https://prodocs.easyeda.com/docs/cli-for-ai.md
- Separate schematic acceptance from PCB stage; checkpoint before irreversible import/apply (easyeda-copilot's explicit stop before dialog apply). https://github.com/biosshot/easyeda-copilot/blob/main/mcp/docs/workflow.md
- Add pin-level/netlist semantic lint + power-rail/decoupling checks, since DRC alone missed most EDA Bench faults.
- Log every step's JSON, cap time/builds, and run a final reviewer pass (VLM or rule engine).

## Gaps / uncertainties

- No public EasyEDA-specific benchmark results exist; numbers come from KiCad-centered benchmarks.
- Star counts and release activity are volatile; several repos are days-old and low-star (Gordian 3★, kicad-agent 2★), so maturity is unproven.
- EDA Bench's own grader has known blind spots (19 unchanged faults; representation sensitivity).
- No easyeda-agent/easyeda-mcp paper-grade evaluation found; evidence is repo/docs only. No SPICE/EM automation in EasyEDA CLI limits electrical verification to netlist/DRC.