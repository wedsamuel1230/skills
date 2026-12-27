# Slice 8: Hardware CI and verification gates

## Key findings

1. **Deterministic checks are the reliable CI core.** KiCad’s CLI provides `sch erc` and `pcb drc` with JSON reports, `--severity-all`, `--schematic-parity`, `--refill-zones`, and `--exit-code-violations` (0 clean; 5 violations; other non-zero means execution failure). Pipelines run ERC/DRC first and export only after pass. [KiCad CLI](https://docs.kicad.org/10.0/en/cli/cli.html), [kicad-ci](https://github.com/DillanMcDonald/kicad-ci)

2. **Design release and fab release are distinct policy gates.** OHNope lets ERC/DRC findings publish a design tag but blocks `-fab`; AllSpice adds human Design Review before manufacturing; BoardReadyOps requires clean ERC/DRC plus Gerber, drill, position, BOM and changelog, with owner/expiry-based waivers. [kicad-release](https://github.com/OHNope/kicad-release), [AllSpice](https://allspice.io/post/ci-cds-impact-on-hardware-development-life-cycles), [BoardReadyOps configuration](https://docs.boardreadyops.com/configuration)

3. **Visual diffs are becoming PR-native, but usually advisory.** kicad-review posts before/after renders and object-level changes; default fails only on new errors, while BOM/fab-limit checks are informational. GerbDiff and gerberdiff generate layer diffs; gerberdiff exits 1 on any change. [kicad-review](https://github.com/Cameronrlewis/kicad-review), [GerbDiff](https://www.gerbdiff.com/), [gerberdiff](https://heibench.com/gerberdiff/cli)

4. **Output readback catches stale or wrong artifacts.** pico-quorum reruns generation, compares zips, reparses Gerbers/drills, overlays them to 0.05 mm, checks IPC-D-356 against the schematic, and validates BOM/CPL position, footprint and value. Open-hardware guidance says regenerate every production file and diff it before tagging. [pico-quorum](https://github.com/jmcpheron/pico-quorum/blob/main/tools/jlc/README.md), [Open Hardware](https://open-hardware.org/blog/release-checklist-for-hardware-repos)

5. **Ordering is the riskiest automation edge.** JLCPCB requires exact, case-sensitive refdes matching, no duplicates, ≤200 refs per BOM line, mm coordinates, ≥0.2 mm spacing, and one CPL containing both sides. hatlabs’ CLI reads JLC’s live limits before creating a draft; EasyEDA’s own order-URL APIs skip DRC and auto-confirm. [JLCPCB BOM/CPL](https://jlcpcb.com/help/article/advice-for-bom-and-cpl-files-preparation), [jlcpcb-cli](https://github.com/hatlabs/jlcpcb-cli), [EasyEDA CLI](https://prodocs.easyeda.com/storage/texts/api/guide/cli-for-ai.md)

6. **DFT can be linted; adequacy cannot.** Scripts can report uncovered nets or inaccessible test points. Altium recommends one test pad per net for 100% testability, extra power/ground sites, and via holes ≤0.36 mm; Genesys requires one ground probe per supply plus a sense target. “Enough” remains a residual-risk decision. [Altium](https://resources.altium.com/p/circuit-board-design-circuit-testability), [Genesys](https://genesysind.com/user/pages/06.dft-guidelines/Genesys-DFT-Guidelines-v2_0.pdf), [netlist_tp_parser](https://github.com/Peboli/kicad_netlist_tp_parser)

7. **HIL is a later, separate gate.** Galois builds on hosted runners and runs pytest on self-hosted benches with JUnit, fork-PR isolation and fail-safe shutdown; Golioth requires HIL on PRs/main. HIL only starts once physical boards exist. [Galois](https://www.galoislabs.ai/blog/hardware-tests-in-ci), [Golioth](https://blog.golioth.io/golioth-hil-testing-part1)

8. **Hardware-as-code moves checks left.** atopile enforces constraints/checks on each build; SKiDL performs ERC and emits KiCad netlists/schematics. Generated designs still need independent EDA DRC. [atopile](https://atopile.io/learn/compiler-and-checks), [SKiDL](https://github.com/devbisme/skidl)

## Concrete numbers/rules

| Gate | Concrete rule | Source |
|---|---|---|
| ERC/DRC | Exit 0 clean, **5** violations; other non-zero = execution failure | [KiCad CLI](https://docs.kicad.org/10.0/en/cli/cli.html) |
| JLCPCB 1 oz | Trace/space **0.10/0.10 mm** (1–2 layer), **0.09/0.09 mm** (multilayer); PTH ring rec/min **0.25/0.18 mm** (2-layer), **0.20/0.15 mm** (multilayer); NPTH ring ≥**0.45 mm** | [JLCPCB capabilities](https://jlcpcb.com/capabilities/Capabilities) |
| Mask/via | Mask bridge **0.10 mm** standard, **0.13 mm** black/white, **0.20 mm** at 2 oz; plugged via ≤**0.5 mm** dia, ≥**0.35 mm** from openings | [JLCPCB capabilities](https://jlcpcb.com/capabilities/Capabilities) |
| Silkscreen | Line/text width ≥**0.15 mm**, text height ≥**1 mm** | [JLCPCB ordering](https://jlcpcb.com/help/article/instructions-for-ordering) |
| BOM/CPL | Exact **case-sensitive** refdes; no duplicates; **≤200** refs/line; mm; ≥**0.2 mm** apart; both sides in one CPL | [JLCPCB BOM/CPL](https://jlcpcb.com/help/article/advice-for-bom-and-cpl-files-preparation) |
| Test points | **≥1** test point/net for 100% testability; probe via ≤**0.36 mm**; one ground/supply + sense | [Altium](https://resources.altium.com/p/circuit-board-design-circuit-testability), [Genesys](https://genesysind.com/user/pages/06.dft-guidelines/Genesys-DFT-Guidelines-v2_0.pdf) |
| HIL | Probe timeout **120 s**; cancel grace **7.5 s**, then 2.5 s before kill | [Galois](https://www.galoislabs.ai/blog/hardware-tests-in-ci) |

## Failure modes others hit

- **Warning noise:** `--severity-all` fails on intentional unconnected pins; kicad-ci uses two passes—artifact all findings, gate errors only. [kicad-ci](https://github.com/DillanMcDonald/kicad-ci)
- **False positives on generated/hierarchical designs:** passing child schematics to `sch erc` duplicates findings; `--schematic-parity` produced false positives for SKiDL-generated boards. [konstruct #74](https://github.com/domesticmouse/konstruct-8-modules/issues/74)
- **Container/library noise:** missing global library tables produced ERC errors; one publisher disabled ERC. [kicad_publisher](https://github.com/Blinkinlabs/kicad_publisher)
- **Gerber-only DFM is incomplete:** no connectivity, and pours/apertures may be skipped or connected copper flagged; need netlist readback. [Graber-Checker](https://github.com/hashemelhelo2827/Graber-Checker), [CircuitEdge](https://circuitedgetechnologies.com/gerber-dfm)
- **CPL/vendor mismatches:** bottom-side rotation and package/value mismatches remain error-prone; check JLCPCB preview and part fields. [kicad_jlcimport](https://github.com/jvanderberg/kicad_jlcimport), [JLCPCB matching](https://jlcpcb.com/help/article/common-bom-and-cpl-matching-issues-and-explanations)
- **Stale outputs:** hand-edited or unregenerated files ship old revisions; regenerate and diff. [Open Hardware](https://open-hardware.org/blog/release-checklist-for-hardware-repos)

## What others do

1. Start from a clean checkout and pinned EDA/tool versions. [Open Hardware](https://open-hardware.org/guides/how-to-publish-an-open-hardware-project)
2. Run ERC on root schematics; archive all findings, fail errors only. [kicad-ci](https://github.com/DillanMcDonald/kicad-ci)
3. Run DRC with zone refill/parity; save JSON reports and gate. [kicad-release](https://github.com/OHNope/kicad-release)
4. Generate Gerber, drill, BOM, CPL from the same commit. [kicad-ci](https://github.com/DillanMcDonald/kicad-ci)
5. Reparse outputs, check BOM↔CPL↔schematic and IPC-D-356 parity, and visual-diff against the previous revision. [pico-quorum](https://github.com/jmcpheron/pico-quorum/blob/main/tools/jlc/README.md), [AllSpice](https://allspice.io/post/ci-cds-impact-on-hardware-development-life-cycles)
6. Require human review/waivers with owner, reason and expiry; tag exact artifacts; run HIL after prototypes arrive. [BoardReadyOps](https://docs.boardreadyops.com/), [Galois](https://www.galoislabs.ai/blog/hardware-tests-in-ci)

## Implications for our EasyEDA CLI pipeline

- **Use a self-hosted desktop runner.** EasyEDA Pro CLI is built into the desktop client and requires ≥V4.1.70; a plain hosted container is not a demonstrated path. [easyeda-client-cli](https://github.com/easyeda/easyeda-client-cli)
- **Respect async barriers.** After Source writes, batch, then call `sch_Document.waitForAllDocsConsistent({timeoutMs:60000})` before DRC/netlist, and `sch_SourceDocument.waitForPersistReady(...)` before reading disk. DRC/netlist refresh is asynchronous (~1 s). [EasyEDA getting started](https://prodocs.lceda.cn/public/storage/texts/api/guide/how-to-start-for-ai.html)
- **Never call silent order-URL APIs in unattended jobs.** They skip DRC and generate real order data; export files, gate them, and return the URL for human action. [EasyEDA CLI](https://prodocs.easyeda.com/storage/texts/api/guide/cli-for-ai.md)
- **Add a real output gate:** parse `getGerberFile`, `getBomFile`, `getPickAndPlaceFile`; verify existence, bytes, BOM/CPL reconciliation, DNP consistency and JLC limits. File presence is insufficient. [EasyEDA CLI](https://prodocs.easyeda.com/storage/texts/api/guide/cli-for-ai.md), [JLCPCB](https://jlcpcb.com/capabilities/Capabilities)
- **Re-run DRC after autoroute:** the ultra-fast engine (`optimization: 2`) ignores net selection, corner style, layers and ignoreNets. [EasyEDA CLI](https://prodocs.easyeda.com/storage/texts/api/guide/cli-for-ai.md)

## Gaps and uncertainties

- EasyEDA’s published CLI guide does not specify DRC severity levels, waiver/exclusion handling, or a documented CI exit-code contract; verify these experimentally and wrap them in policy checks. [EasyEDA CLI](https://prodocs.easyeda.com/storage/texts/api/guide/cli-for-ai.md)
- Fab DRC is not electrical safety, isolation/creepage, SI/PI, thermal or mechanical sign-off; those remain simulations and human review. [DevSolder](https://devsolder.com/en/field-notes/pcb-dfm-dft-handoff-checklist)
- No universal DFT percentage or HIL acceptance threshold exists; define risk-based coverage per product. [Indice Electronics](http://www.indicelectronics.com/post/how-much-test-coverage-is-enough-before-a-product-goes-to-field)
- JLCPCB limits and order APIs change; recheck live capabilities before ordering. Kitspace’s original repo is archived, and a third-party comparison reports its site unavailable in December 2026—not a current CI reference. [pico-quorum](https://github.com/jmcpheron/pico-quorum/blob/main/tools/jlc/README.md), [Kitspace archive](https://github.com/kitspace/kitspace), [BoardRepo](https://boardrepo.com/compare/kitspace-ki365-inventhub-alternatives)