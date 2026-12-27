# Slice 6: Common PCB failures and review checklists

## Key findings

1. **A clean DRC is not a design review.** Altium states plainly that many electrically/functionally wrong designs still pass DRC ([resources.altium.com](https://resources.altium.com/p/how-to-navigate-the-perils-of-pcb-design-review)). Their checklist gates before fabrication on: unrouted nets, re-pour all polygons, schematic↔PCB sync, single-pin-net design rule, pin-1 marker visible, designators legible/one orientation, and board outline on a mechanical layer ([checklist](https://resources.altium.com/p/pcb-design-and-review-checklist)).
2. **Netlist errors are the classic DRC blind spot.** A programmatically generated board passed KiCad DRC with “0 unconnected” but had unconnected pads; the cause was the input netlist never placing those pads on a shared net — DRC checks geometric continuity of *existing* nets, not whether nets match intent ([KiCad forum](https://forum.kicad.info/t/drc-showed-0-unconnected-but-i-had-a-few-issues-on-my-board/51645)). Review check: diff generated netlist against an expected-nets file and **fail on any 1-pin net** (Altium checklist explicitly adds this rule; OhmAI diffs against `expected_nets.csv` and enforces parity across schematic/PCB/`pinmap.yaml`/BOM — [ohmai](https://github.com/ohmai-pcb/ohmai)).
3. **Grounding is the #1 EMC error.** Rick Hartley: isolated/split grounds are the top layout mistake; current-return conductors differ from ground; decoupling caps must not share ground vias; millivolt ground differences can fail radiated emissions; right-angle corners and via fences at the board edge don’t matter ([AltiumLive 2022](https://resources.altium.com/p/keynote-common-pcb-layout-mistakes-cause-emc-compliance-failures-altiumlive-2022)). Altium adds: every ground pin gets a via to the plane; continuous ground within one signal layer of any trace; separate voting for 2-layer boards whether ground loops exist ([checklist](https://resources.altium.com/p/pcb-design-and-review-checklist)). Microchip requires a **dedicated GND via adjacent to each decoupling pad; never shared** ([Microchip 5.2](https://onlinedocs.microchip.com/oxy/GUID-F9D3C532-E5D3-4B0B-A493-339C2C2521E2-en-US-1/GUID-81017B70-4E02-4FFF-B4C9-F3CDAD416A32.html)).
4. **Silkscreen/polarity and part orientation errors survive all electrical checks.** OpenDFX pre-release rules: make pin 1 impossible to miss (DFA-034) and mark diode/LED polarity so it can’t be misread (DFA-035) ([opendfx.org](https://opendfx.org/09-appendices/01-checklist/)). Reverse-polarity circuits commonly fail from PMOS drain/source orientation or gate reference, not the schematic ([EE StackExchange](https://electronics.stackexchange.com/questions/771801/reverse-polarity-protection-circuit-design)); azonenberg’s checklist requires reverse-voltage protection and fusing at the power inlet ([github](https://github.com/azonenberg/pcb-checklist/blob/master/schematic-checklist.md)).
5. **Via-in-pad wicks solder unless filled/capped (POFV / IPC-4761 Type VII).** An open via inside a pad siphons paste during reflow → insufficient solder/voids ([JLCPCB](https://jlcpcb.com/blog/via-in-pad-design-deep-dive)). Also solder escape/wick to adjacent copper can starve the pad ([Eurocircuits](https://www.eurocircuits.com/technical-guidelines/pcb-assembly-guidelines/solder-escape-wick/)). Review: no uncapped vias in SMT pads; QFN paste segmented; thermal reliefs on plane connections unless heatsinking ([azonenberg layout](https://github.com/azonenberg/pcb-checklist/blob/master/layout-checklist.md)).
6. **ESD protection is placed by topology, not checked by DRC.** TVS/ESD device must sit at the connector so surge passes through its pad before any sensitive IC, with shortest low-inductance path to chassis/reference ground; every externally exposed pin needs protection ([Altium checklist](https://resources.altium.com/p/pcb-design-and-review-checklist), [TI SLVA680A](https://www.ti.com/lit/an/slva680a/slva680a.pdf), [embedded-consultants](https://embedded-consultants.com/blog/pcb-design-review-checklist/)).
7. **Crystal/clock layout is geometry-sensitive.** Place crystal and load caps tight to IC pins, guard XTALIN/XTALOUT with GND on the same layer, keep load-cap ground return short ([Infineon EZ-USB](https://www.infineon.com/assets/row/public/documents/30/42/infineon-ez-usb-hx2g3-hardware-design-guidelines-and-schematic-checklist-applicationnote-en.pdf), [Microchip LAN9500 AN 18.0](http://ww1.microchip.com/downloads/en/AppNotes/en562744.pdf), [NextPCB](https://www.nextpcb.com/blog/crystal-oscillator-pcb-layout-load-capacitor-routing)). Bring-up gotcha: a passive probe can stop a 24 MHz oscillator from starting ([1997circuits](https://1997circuits.com/blog/board-bring-up-failures-debug/)).
8. **USB/high-speed rules are specific.** Route D+/D− as 90 Ω differential, matched length, short ([FTDI AN_146](https://www.ftdichip.com/Documents/AppNotes/AN_146_USB_Hardware_Design_Guidelines_for_FTDI_ICs.pdf)). Keep continuous reference plane; add stitching vias near layer transitions ([embedded-consultants](https://embedded-consultants.com/blog/pcb-design-review-checklist/)).
9. **Copper pours can fail silently.** A pour connected at one point becomes resonant; a pour not re-poured leaves stale/isolated copper ([AtlasPCB](https://www.atlaspcb.com/blog/pcb-copper-pour-ground-plane-design/); Altium “repour all polygons”). Review: verify pour continuity, neck-down widths, and repour before DRC/export. OhmAI runs `pour continuity` and `copper pour neck width` checks ([ohmai](https://github.com/ohmai-pcb/ohmai)).
10. **Bring-up failures cluster predictably:** current-limit trip = short/rotated part/solder bridge; missing rail = enable/feedback joint; no activity = reset/clock; wrong boot = strap pulled by another device; PCIe detect = missing AC cap; Polling = TX/RX swap ([1997circuits](https://1997circuits.com/blog/board-bring-up-failures-debug/)). Review buys: test points on every rail/clock/reset, 0 Ω straps, debug header, current-limited first power, ESD-safe handling ([lanpdt](https://lanpdt.com/board-bring-up/)).

## Concrete numbers/rules

| Rule | Value | Source |
|---|---|---|
| Bypass cap distance to IC pin | < 15 mm | Altium checklist |
| Decoupling GND via | one dedicated per cap, never shared | Microchip 5.2 |
| Via-in-pad (POFV) hole | 0.25–0.35 mm recommended; 0.20–0.50 mm limits | JLCPCB |
| POFV aspect ratio | ≤ 8:1 recommended, 10:1 max | JLCPCB |
| POFV annular ring | ≥ 0.05 mm | JLCPCB |
| USB diff impedance | 90 Ω, length matched | FTDI |
| Current-carrying trace | calculate above 100 mA; better internal layer if enclosed | Altium checklist |
| Current sizing basis | IPC-2152 | embedded-consultants |
| Netlist sanity | no 1-pin nets; schematic↔PCB parity | Altium checklist; KiCad forum |
| MLCC derating | 10 µF 0603 @5 V may be < half nominal | embedded-consultants |

## Failure modes others hit

- Programmatic netlist omission → pads exist on separate 1-pad nets, DRC reports 0 unconnected (KiCad forum).
- Open via-in-pad → solder siphoning, insufficient joint (JLCPCB).
- Split/isolated ground or missing plane slot → EMC compliance failure, not functional failure (Hartley).
- Shared decoupling ground via / long cap loop → poor PI (Hartley, Microchip).
- Crystal load caps far from crystal or unguarded XTAL → clock startup/timing failure (Infineon; bring-up).
- TVS placed after the IC pin or long ESD return → ESD energy reaches IC (TI).
- Rotated part, reversed diode/electrolytic, unreadable pin 1 → bring-up death/current limit (NXP via 1997circuits; OpenDFX).
- Missing milled slots/creepage, fiducials, paste apertures → fab/assembly delays (azonenberg; embedded-consultants).

## What others do (workflow)

1. **Staged gates:** schematic correctness → placement → routing/stack-up → EMC → DFM/DFT → release package; designer is not sole reviewer; findings need owners ([embedded-consultants](https://embedded-consultants.com/blog/pcb-design-review-checklist/)).
2. **Two checklists:** separate schematic checklist (pins/polarity/power/straps/debug) and layout checklist (DRC, decoupling, DFM, impedance, thermal, silkscreen) ([azonenberg](https://github.com/azonenberg/pcb-checklist)).
3. **Agent harnesses:** OhmAI runs 12 gated phases, deterministic CLI checks, human sign-off, datasheet citations, netlist diff, pour/BOM/3D checks ([ohmai](https://github.com/ohmai-pcb/ohmai)). `easyeda-agent` writes then reads back, and adds `pcb check` explicitly for issues official DRC ignores — fragmented segments, long diagonals, T-junctions, traces crossing components, return-ground vias too far away ([easyeda-agent](https://github.com/zhoushoujianwork/easyeda-agent)).
4. **Bring-up plan created during design review:** test points, debug header, isolation options, per-board log, document every bodge into next rev ([lanpdt](https://lanpdt.com/board-bring-up/)).

## Implications for our EasyEDA CLI pipeline

- Add a **netlist intent gate** independent of DRC: expected-nets diff, fail on 1-pin nets, symbol↔footprint pin map, BOM↔LCSC C-number, schematic↔PCB parity. DRC alone cannot catch wrong-netlist/omitted-net.
- Run **custom geometry lint** after DRC, like easyeda-agent’s `pcb check`: segmented/zero-length traces, T-junctions, acute/overspray, traces through components, return-via distance, pour continuity/neck width, teardrop/annular-ring checks, via-in-pad uncapped detection, missing paste apertures.
- Encode checklist rules as explicit **rule metadata**: every ground pin has via within N mm; decoupling cap has its own GND via; cap within 15 mm of pin; crystal guard/keepout; 90 Ω USB diff pair and length match; TVS first in path; no stubs on test points; pin-1 and polarity markers present and not under body; no silkscreen over pads/outline; each rail has a test point; fiducials present.
- Treat DRC as one gate among several; require **read-back verification** after every write (pins, nets, geometry) and fail-closed on partial success, matching easyeda-agent/ohmai.
- For JLCPCB output, verify DFM against published limits: hole sizes, annular ring, aspect ratio, minimum trace/space, via-in-pad POFV, panel/fiducial requirements before export.

## Gaps/uncertainties

- No primary source found that quantifies single-via ground-return inductance vs. package/pin; general guidance only (Hartley/Altium).
- Teardrop value is mostly vendor heuristic; no authoritative IPC rule found beyond annular ring/breakout (proactivepcb DFM checklist).
- EasyEDA Pro’s built-in DRC rule set and exact blind spots were not verified here; the easyeda-agent `pcb check` list is a community claim
- Also [proactivepcb DFM checklist](https://proactivepcb.com/articles/pcb-design-dfm/dfm-checklist-for-pcb-design/) for annular ring/breakout, [Sierra Circuits DFM/DFA mistakes](https://www.protoexpress.com/kb/dfm-and-dfa-mistakes-that-delay-pcb-production/) for via and fab issues.
[done]