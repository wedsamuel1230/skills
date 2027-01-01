# PCB review playbook

Use for schematic/PCB review, pre-fab checks, layout review or DFM findings.
Do not use for mechanical-only or firmware-only tasks.

## Gates

| Gate | PASS condition | Blocks on |
|---|---|---|
| G0 Scope and revision | Board/project files, revision and requested outputs are identified | Unknown board, revision or unclear scope |
| G1 Schematic integrity | ERC completed; every error/warning fixed or explicitly waived with reason | Unexplained ERC failure or missing schematic evidence |
| G2 Layout and rules | DRC completed; placement, critical nets, decoupling, thermal/mechanical constraints reviewed | Unexplained DRC violation or unreviewed critical net |
| G3 Manufacturing/DFM | Fab rules/stackup applied; BOM, CPL and outputs match the reviewed revision | Output/revision mismatch or unresolved DFM blocker |
| G4 Release/order | Exact upload/order/purchase item confirmed by Wed | No exact-item Wed confirmation |

## Owner

- **Wed**: scope, design trade-off decisions, waivers, fab/order/upload/purchase
  confirmation.
- **Agent**: evidence gathering, ERC/DRC runs, review findings, fix proposals
  and fresh re-verification.

## Steps (copy verbatim into todo)

1. Identify the board/project, files, revision and requested scope; if unknown, stop and ask Wed.
2. Read project specs, schematics notes, layer stackup, component constraints and applicable fab rules.
3. Run ERC with the native EDA tool and record the raw result (counts plus errors/warnings).
4. Review schematic against requirements: power rails, connectors, protection, pull-ups, unused pins and notes.
5. Check layout evidence: footprint/pin mapping, placement, critical nets, decoupling, return paths, thermal and mechanical constraints.
6. Run DRC and check board rules/fab capability constraints; record every violation and its disposition.
7. Verify BOM, CPL, gerbers/drill or requested outputs match the reviewed revision.
8. List findings with severity, evidence location and proposed fix; keep circuit changes explicit.
9. Apply only in-scope fixes or present proposals; never silently change circuit behavior for routing convenience.
10. Require exact-item Wed confirmation before any upload, order, purchase, login or publish action.
11. Re-run affected checks after changes and report PASS/FAIL/BLOCKED with fresh receipts.

## Verification surface

- Native EDA ERC and DRC reports for the reviewed revision.
- Schematic-to-board consistency (netlist/connectivity), footprint and pin map.
- BOM/CPL against placement; manufacturing outputs against board revision.
- Applicable fab/DFM constraints and project guardrails (for example
  `docs/pcb-design-guardrails.md`, `docs/pcb-dfm-jlcpcb.md`,
  `docs/pcb-numbers.json` when present).
- Fresh result after any edit; stale reports never prove the current state.

## What must be logged

- Board/project, revision, requested scope and input files.
- ERC/DRC commands and raw results, plus any waived item and its reason.
- Findings: severity, location, evidence, disposition (fixed/waived/open).
- Files/layout changed and the exact diff or tool operation.
- Fresh re-verification receipts (command, result, time).
- Exact-item Wed confirmations for upload/order/purchase/login, or the
  blocker if not confirmed.

## Routing hints

Check invocation type in each skill's contract before calling. Likely existing
skills: `pcb-layout-design`, `easyeda-agent`, `easyeda-api`, `easyeda-format`,
`easyeda-official-skill-workflow`. If a skill is manual, name it for Wed to
run instead of calling it. Use
[../contracts/verification-receipts.md](../contracts/verification-receipts.md)
for receipt format.
