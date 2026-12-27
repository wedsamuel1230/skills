# Slice 7: Autorouter and auto-placement limits

## Key findings

1. **No major EDA ships a trustworthy whole-board autorouter; KiCad has none.** KiCad 9/10 only has an interactive router; full-board routing is done by exporting Specctra `.dsn`, routing externally (Freerouting, ELECTRA, TopoR), and importing `.ses` ([JLCPCB blog](https://jlcpcb.com/blog/pcb-autorouter-production), [EasyEDA docs](https://prodocs.easyeda.com/en/pcb/route-auto-routing/)).

2. **Best published independent benchmark (KiCad 10.0.4 as referee, 8 open boards, 1200 s cap): Freerouting 2.5.0 completes small boards but times out on the four 4-layer boards of 431–997 connections (cm5io, scalenode-cm4, stmp157, imx8mp); it also leaves 86% on rp2040-minimal and 96.5% on rk3328.** Across 25 public boards: only **11/25 fully connected and 2/25 clean (0 open, 0 DRC)** for Freerouting, vs 17/25 and 12/25 for the best tool. tscircuit returns 115–1052 new DRC errors on dense boards. The author explicitly notes: **"Completion and DRC do not score planes: a 4-layer board routed with no ground plane can reach 100% here"**, and "rail sizing, decoupling distance and return paths are not scored yet" ([koppar.ai/benchmarks](https://koppar.ai/benchmarks/), [source data](https://github.com/Koppar-AI/autorouter-bench)).

3. **Freerouting quality is version-sensitive.** Users reported Freerouting 2.x leaving 50 unrouted where 1.9 completed; the maintainer confirmed "architectural changes… impacted the quality of the routing heuristics found in v1.9". A later update in the thread says v2.5.0 "thoroughly resolved" the regression ([discussion #508](https://github.com/freerouting/freerouting/discussions/508)). EasyEDA Pro–specific Freerouting bugs: clearance to through-hole pads ignored (#399), many clearance violations after autoroute (#445) ([#399](https://github.com/freerouting/freerouting/issues/399), [#445](https://github.com/freerouting/freerouting/issues/445)). Star-ground routing is an unimplemented open request ([#383](https://github.com/freerouting/freerouting/issues/383)).

4. **EasyEDA Pro's built-in autorouter is a local/cloud constraint solver with tunable effort, but its own docs claim only ~90%.** "For a PCB with 1000 components and 2000 pins, auto routing can be completed within 20 minutes, with a routing completion rate of no less than 90% and no more than 10 DRC errors." It exposes JRouter (quality) / HRouter (speed), 1–100 iterations, 5–120 s per iteration (default 30 s), via density (Low/Medium/More), net priority ordering, layer restriction, "ignore net" (docs explicitly suggest GND is not autorouted and is poured at the end), and keep-existing-tracks ([EasyEDA docs](https://prodocs.easyeda.com/en/pcb/route-auto-routing/)).

5. **Expert consensus is consistent: autoroute only low-speed/regular nets after manual placement and manual critical routing.** KiCad forum: autorouter "doesn't help with the most time intensive part: component PLACEMENT", "gets in the way" with power planes and width tweaks, results "always ugly" ([KiCad forum](https://forum.kicad.info/t/why-do-people-choose-to-not-use-the-auto-router/25849)). EEVblog practitioners: route power, analog, clocks, high-speed first and exclude them; allow "significant cleanup" and expect 10–20% length/space improvement after inspection ([EEVblog](https://www.eevblog.com/forum/projects/to-autoroute-or-not-to-autoroute-that-is-the-question/)). JLCPCB's own guidance: hand-route switching-regulator loops, analog front-ends, controlled-impedance pairs and return paths; automate fanout, buses, length tuning, low-speed I/O; lock hand-routed copper ([JLCPCB](https://jlcpcb.com/blog/pcb-autorouter-production)).

6. **Auto-placement is heuristic, not electrical.** KiCad's "Pack and Move Footprints" only distributes footprints neatly (by reference); "Place footprint automatically" only spreads them to avoid overlap, it "doesn't place the footprints to any better places" ([KiCad docs](https://github.com/KiCad/kicad-doc/blob/master/src/pcbnew/pcbnew_footprint_placement.adoc), [forum](https://forum.kicad.info/t/place-place-footprint-automatically/23637)). Constraint-based placer (ivarhak/Kicad-Autoplacer) requires the user to supply groups, edge-touching, and fixed parts ([repo](https://github.com/ivarhak/Kicad-Autoplacer)). A recent survey concludes that placement is NP-hard (bin-packing + QAP) and uses placement *refinement* guided by the router rather than from-scratch placement ([drandyhaas discussion #118](https://github.com/drandyhaas/KiCadRoutingTools/discussions/118)).

## Concrete numbers / rules

| Parameter | Fab minimum | Safe rule to set | Source |
|---|---|---|---|
| Track/space, 1 oz | 0.10/0.10 mm (4/4 mil) | 0.15 mm (6 mil) default | [JLCPCB](https://jlcpcb.com/blog/pcb-autorouter-production) |
| Track/space, 2 oz | 0.16/0.16 mm | separate rule set | JLCPCB |
| Via hole/pad | 0.15/0.25 mm | 0.3 mm hole in 0.6 mm pad | JLCPCB |
| Annular ring | 0.20 mm (0.25 rec.) | check ring, not hole | JLCPCB |
| Solder-mask bridge | 0.10 mm 1 oz, 0.20 mm 2 oz | keep tracks 0.2 mm from pads | JLCPCB |
| Silkscreen | 0.15 mm line, 1.0 mm text | re-run silk check after routing | JLCPCB |
| 3 A in 1 oz | — | ~3 mm (118 mil) for ~10 °C rise | JLCPCB |
| 2-layer via (CN fab) | 0.3 mm hole / 0.5 mm pad | — | [JLC CN](https://www.jlc.com/portal/1/serviceGuide) |
| 4/6-layer min width/space (CN) | 0.09/0.09 mm | — | JLC CN |

## Failure modes others hit

- **Uses every legal minimum**: a router given 0.10/0.10 mm uses both because "finishing the net is the only outcome its objective function rewards" (JLCPCB).
- **DRC clean ≠ good design**: no return-path/plane continuity, loop-area, thermal, or impedance checks; autorouted boards "ring, radiate, or sag under load" (JLCPCB, Koppar).
- **Late vias split planes and land on silkscreen/mask**; decorative/assembly collisions require re-check (JLCPCB).
- **Decoupling caps connected by long traces** — connectivity satisfied, function destroyed (JLCPCB; KiCad forum).
- **Via explosion**: uncapped via counts; 3 A power on a minimum-width trace overheats (JLCPCB, Koppar).
- **Pours/users get in the way**: routers move or block reserved tracks/planes; harness settings must be right for one-shot runs (Koppar benchmark notes; KiCad forum).

## Hybrid workflow others use (and we should implement)

1. Constraint-based placement: fixed connectors/power, cluster by netlist connectivity, decap within a few mm of pins, low ratsnest crossings; refine with router-in-the-loop.
2. Define net classes before routing: power/wide, GND (ignore + pour), clocks/analog/high-speed (exclude/lock), default I/O; margins above fab minimum.
3. Manually (or programmatically) route & lock: power rails, switching loops, analog front ends, clocks, diff pairs, critical return paths.
4. Run autorouter only on remaining low-speed nets: EasyEDA JRouter iterations with net-priority ordering, Keep Existing; exclude GND; cap via density.
5. Post-fix: refill pours, check unrouted count via KiCad/DRC referee, via-in-pad, annular ring, silkscreen trim, then manual cleanup.

## Implications for our EasyEDA CLI pipeline

- Treat the autorouter as a **partial finisher**, never the whole flow; target 100% by manual/scripted routing of critical nets and iterating placement.
- **Ignore GND in the router and add/refill a copper pour** afterward; EasyEDA docs endorse this pattern; verify plane continuity separately.
- **Score like the benchmark does**: ratsnest completion + DRC errors + via count + trace length, not self-reported completion. Use the KiCad-referee approach as model.
- Set **per-class rules with margin** (6 mil trace/space, 12/24 mil via) not fab minimums; block layer use per class.
- **Never accept an all-autorouted board**; require a post-pass checklist (decoupling proximity, power width/temperature, plane splits, silkscreen collisions, via-in-pad).

## Gaps / uncertainties

- No public, independent data for EasyEDA Pro's internal JRouter/HRouter quality; only vendor claim.
- No benchmark scores return paths, plane integrity, or SI; Freerouting's DSN export/import behaviour for net classes in EasyEDA is not documented here.
- EasyEDA DSN/SES preserves fewer rules than KiCad's exporter in practice (assumption); verify before relying on it.
- No benchmark of heuristic auto-placement quality vs manual; research consensus is placement refinement only.