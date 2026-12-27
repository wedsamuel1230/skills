# Slice 2 — Code-defined hardware / programmatic schematic & PCB

## Key findings

1. **All code-first tools stop at netlist/board generation; layout remains the hard part.** SKiDL (Python) emits netlists/ERC, XML BOM, DOT and KiCad 6–10 schematics, supporting KiCad 5–10 ([repo](https://github.com/devbisme/skidl), [docs](https://devbisme.github.io/skidl/)). Atopile compiles declarative `.ato` modules/interfaces/units/tolerances/assertions into a KiCad-updated board, BOM and fab data, with KiCad recommended for layout ([README](https://github.com/atopile/atopile)). JITX is a Python circuit graph with pin-assignment providers, stackup, pours and a topological autorouter; it is on-prem commercial software ([docs](https://docs.jitx.com/en/latest/essentials/design/index.html), [plans](https://www.jitx.com/plans)). tscircuit maps TSX/React to `circuit-json`, then schematics, PCBs, 3D and gerbers via `tsci export` ([docs](https://docs.tscircuit.com/command-line/tsci-export)).
2. **KiCad automation splits across two surfaces.** `kicad-cli` runs ERC/DRC, netlist/BOM/PDF/SVG, Gerbers/drill/pos/IPC-2581 and jobsets, returning 0 clean / 5 on violations with `--exit-code-violations` ([KiCad 10 CLI](https://docs.kicad.org/10.0/en/cli/cli.html)). `pcbnew` Python adds geometry, placement, tracks, zones and DSN export/import, but is deprecated since KiCad 9 and removed in KiCad 11 ([KiCad dev docs](https://dev-docs.kicad.org/en/apis-and-binding/pcbnew/)); its successor needs a running editor, or KiCad 11's headless `api-server` ([Simurq](https://simurqlabs.com/learn/kicad-python-docker)).
3. **kicad-cli cannot place, route or export Specctra DSN** ([Simurq](https://simurqlabs.com/learn/kicad-python-docker)); KiCad 10's `pcb drc` does add `--refill-zones`/`--save-board` ([docs](https://docs.kicad.org/10.0/en/cli/cli.html)).
4. **Routing is the bottleneck, not connectivity.** On one 42-part, 4-layer RP2040 board, four routers all left defects with identical placement ([PUNKFAB](https://punkfab.com/blog/route-evals/)).
5. **DRC-passing ≠ correct.** DeepPCB found 97% of 672 AI layouts connected and DRC-clean, but only 31% met all 107 engineering criteria (decoupling distance, length matching, thermal vias) ([arXiv](https://arxiv.org/abs/2612.22897)). EDA-bench's strongest config scored 1.48% overall ([benchmark](https://eda-bench.github.io/)).
6. **Panelization/fabrication helpers are mature.** KiKit does irregular panels, mouse-bites/V-cuts, multi-board projects, `kikit fab jlcpcb`, and DRC-safe panels ([KiKit](https://yaqwsx.github.io/KiKit/latest/)). HierPlace only pre-arranges parts by hierarchy groups ([repo](https://github.com/devbisme/HierPlace)).
7. **Legacy UI automation still exists for jobs the Python API cannot do** (ERC/DRC/PDF/SVG via Xvfb+xdotool), but is brittle and largely superseded by kicad-cli ([productize](https://github.com/productize/kicad-automation-scripts), [KiAuto](https://github.com/INTI-CMNB/KiAuto), [KiBot](https://github.com/INTI-CMNB/KiAuto)).
8. **EasyEDA Pro's CLI is the same pattern, built in:** JSON envelope, Source APIs, async barriers, `startAutoRouting()`, `PCB_Drc.checkDetailed()`, exponential headless sessions, MCP mode ([official guide](https://prodocs.easyeda.com/docs/cli-for-ai.md), [JLCPCB walkthrough](https://jlcpcb.com/blog/easyeda-pro-cli-ai-pcb-design)).

## Concrete numbers / rules

| Item | Number | Source |
|---|---|---|
| kicad-cli ERC/DRC exit code | 0 clean, 5 violations | [KiCad CLI](https://docs.kicad.org/10.0/en/cli/cli.html) |
| DeepPCB builds DRC+connected | 652/672 (97%) | [arXiv](https://arxiv.org/abs/2612.22897) |
| DeepPCB all engineering criteria met | 206/672 (31%); best model 44% | [arXiv](https://arxiv.org/abs/2612.22897) |
| EDA-bench strongest config | 1.48% overall; 21/35 parseable | [EDA-bench](https://eda-bench.github.io/) |
| PUNKFAB router results (shorts/open/clearance/vias/time) | tscircuit outer 0/0/32/88/35s; Freerouting 0/2/0/32/31s; tscircuit all-layers 3/0/15/70/29s; `auto_local` 0/0/276/113/24s plus 339 size violations | [PUNKFAB](https://punkfab.com/blog/route-evals/) |
| JLCPCB via limits used | std 0.3 mm drill/0.15 mm ring; adv 0.2/0.1 | [forge](https://github.com/eshelton328/forge) |
| Atopile built-in checks | 15 manufacturing rule types, IPC-2221 clearance | [Atopile blog](https://atopile.io/blog/atopile-0-16-15) |
| EasyEDA CLI limits | 60 s default, max 24 h; ~32 KB Windows cmdline; async refresh ~1 s | [AI guide](https://prodocs.easyeda.com/docs/cli-for-ai.md) |

## Failure modes others hit

- **Silent router success:** Freerouting reported success while leaving 2 nets open, one missing entirely ([PUNKFAB](https://punkfab.com/blog/route-evals/)).
- **Board settings not propagated to router:** tscircuit's export path used 0.2 mm vias below JLCPCB's 0.3 mm, producing 339 size violations ([PUNKFAB](https://punkfab.com/blog/route-evals/)).
- **Nominal vs real pad copper:** connector pads routed through caused all 3 shorts ([PUNKFAB](https://punkfab.com/blog/route-evals/)).
- **Stale zones after routing:** pre-filled planes lacked clearance holes; DRC read shorts until refilled ([PUNKFAB](https://punkfab.com/blog/route-evals/)).
- **Schematic/format incompatibility:** SKiDL KiCad 8 rejecting generated 9-grammar schematic ([issue #322](https://github.com/devbisme/skidl/issues/322)); no back-annotation ([caveats](https://skidl.readthedocs.io/en/latest/caveats.html)).
- **Atopile regression/version churn:** KiCad 10 board re-read failure ([#1822](https://github.com/atopile/atopile/issues/1822)), via type silently converted ([#1840](https://github.com/atopile/atopile/issues/1840)).
- **tscircuit Specctra DSN export unusable** ([#3301](https://github.com/tscircuit/tscircuit/issues/3301)).
- **EasyEDA CLI traps:** `ok:true` means only "code ran"; timeouts don't stop execution; leftover GUI windows break single-instance; imports land off-board; export helpers don't create folders ([JLCPCB](https://jlcpcb.com/blog/easyeda-pro-cli-ai-pcb-design)).

## What others do (workflow)

1. Put KiCad sources in `hardware/<board>/` (`*.kicad_pro/_sch/_pcb`), board metadata in `board.yml`, custom libs as submodule; commit reports (`erc.json`, `drc.json`, `netlist.xml`, `bom.csv`, PDFs), ignore build artifacts ([forge](https://github.com/eshelton328/forge), [git-for-hardware](https://github.com/piyushbag/awesome-pcb-workflow/blob/main/docs/git-for-hardware.md)).
2. Run ERC → DRC (`--schematic-parity`) → fab-specific DRC by swapping `.kicad_dru` rule files per fab; fail CI on any violation ([forge](https://github.com/eshelton328/forge), [M17](https://github.com/M17-Project/M17_kicad_library)).
3. Use pinned `kicad/kicad:10.0` containers in GitHub Actions; KiBot or actions-for-kicad for outputs ([kicad-actions](https://github.com/actions-for-kicad/kicad-actions), [Simurq](https://simurqlabs.com/learn/kicad-python-docker)).
4. Autoroute via DSN→Freerouting→SES or tscircuit router as a *starting point*, then independently check shorts/opens/fab rules/zone refill ([PUNKFAB](https://punkfab.com/blog/route-evals/)).
5. Tag releases per fab order; publish Gerbers/BOM/PnP only at release ([git-for-hardware](https://github.com/piyushbag/awesome-pcb-workflow/blob/main/docs/git-for-hardware.md)).

## Implications for EasyEDA `eep` pipeline

- Treat each `invoke`/call as a job: verify `ok`, then `value`/artifacts; persist JSON logs (auditable) ([guide](https://prodocs.easyeda.com/docs/cli-for-ai.md)).
- Pin the client version (≥4.1.70), close stale windows, use `--code-file`, set explicit timeouts; on timeout inspect state before retry.
- Prefer Source APIs for speed, but read pin geometry from `SCH_SourcePin.getGeometry()`; batch 20–25 components; use netlist export as cross-check.
- Resolve LCSC part numbers online; verify BOM/MPN, outline dimensions and Gerber read-back ([JLCPCB](https://jlcpcb.com/blog/easyeda-pro-cli-ai-pcb-design)).
- Gate on more than DRC: expected-net connectivity diff, open-net/short scan, fab-rule DRC, zone refill, mechanical fit; DRC alone missed 69% of engineering failures in DeepPCB.
- Keep autoroute as an assist; check completed job status and re-run independent checks.

## Gaps / uncertainties

- No exact `kicad-hardware-template` repo appeared in searches; the closest are KiBot-based templates (`FLRHW/KiCad_starter`, `krsche/kicad-template`) and `actions-for-kicad/kicad-actions`.
- JITX pricing/exports could not be fully verified (commercial, runtime-gated).
- EDA-bench/DeepPCB numbers are leaderboard snapshots; EasyEDA CLI docs explicitly warn they may lag the installed client.