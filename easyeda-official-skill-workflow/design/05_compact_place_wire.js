const proj = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const b = (await eda.dmt_Board.getAllBoardsInfo())[0];
const ctx = { projectId: proj, schematicName: b.schematic.name, pageName: b.schematic.page[0].name };
const LIB = await eda.lib_LibrariesList.getSystemLibraryUuid();
const PARTS = [
  ['H1', 'PH2.0-2P', 100], ['C1', 'CL10A106KP8NNNC', 220], ['U1', 'AMS1117-3.3', 340],
  ['C2', 'CL10A106KP8NNNC', 470], ['C3', 'CL10B104KB8NNNC', 590], ['R1', '0603WAF1001T5E', 720],
  ['D1', 'KT-0603R', 840], ['H2', 'PH2.0-2P', 960]
];
const NETMAP = {
  H1: { '1': '5V', '2': 'GND' },
  C1: { '1': '5V', '2': 'GND' },
  U1: { '3': '5V', '1': 'GND', '4': '3V3', '2': '3V3' },
  C2: { '1': '3V3', '2': 'GND' },
  C3: { '1': '3V3', '2': 'GND' },
  R1: { '1': 'LED_A', '2': '3V3' },
  D1: { '1': 'LED_A', '2': 'GND' },
  H2: { '1': '3V3', '2': 'GND' }
};
const placed = [], wires = [];
for (const [ref, dev, x] of PARTS) {
  const r = await eda.sch_SourcePrimitiveComponent.add({ ...ctx, libraryUuid: LIB, name: dev, x, y: 200, designator: ref, rotation: 0, mirror: false });
  if (!r.ok) return { fail: ref, err: r.error };
  const g = await eda.sch_SourcePin.getGeometry({ ...ctx, primitiveId: r.value.primitiveId });
  if (!g.ok) return { fail: ref, geom: g.error };
  const pins = g.value.map(p => ({ n: p.pinNumber, name: p.pinName, x: p.x, y: p.y, side: p.side }));
  placed.push({ ref, dev, x, pins });
  for (const p of pins) {
    const net = NETMAP[ref][p.n];
    if (!net) return { fail: ref, pin: p.n, reason: 'no net map' };
    const L = 20;
    const dx = p.side === 'left' ? -L : p.side === 'right' ? L : 0;
    const dy = p.side === 'bottom' ? -L : p.side === 'top' ? L : 0;
    const w = await eda.sch_SourcePrimitiveWire.add({ ...ctx, line: [p.x, p.y, p.x + dx, p.y + dy], net });
    if (!w.ok) { wires.push({ ref, n: p.n, net, err: w.error }); continue; }
    const l = await eda.sch_SourcePrimitiveAttribute.addNetLabel({ ...ctx, net, x: p.x + dx, y: p.y + dy, rotation: 0, mirror: false });
    wires.push({ ref, n: p.n, net, wire: w.ok, label: l.ok });
  }
}
const ready = await eda.sch_SourceDocument.waitForPersistReady({ projectId: proj, timeoutMs: 60000 });
const page = (await eda.dmt_Schematic.getSchematicInfo(b.schematic.uuid)).page[0];
const tabId = await eda.dmt_EditorControl.openDocument(page.uuid);
await eda.dmt_EditorControl.waitForDocumentReady(tabId);
const saved = await eda.sch_Document.save();
const cons = await eda.sch_Document.waitForAllDocsConsistent();
const drcV = await eda.sch_Drc.check(true, false, true);
const drc = await eda.sch_Drc.check(true, false, false);
const net = await eda.sch_ManufactureData.getNetlistFile('LDO_NET2', 'Protel2');
const netText = await net.text();
const bom = await eda.sch_ManufactureData.getBomFile('LDO_BOM2', 'csv');
const bomText = await bom.text();
const netNames = [...netText.matchAll(/^\(?\r?\n?([A-Za-z_][A-Za-z0-9_]*)\s*$/gm)].map(m => m[1]);
function parseNets(t) {
  const out = {}; let cur = null;
  for (const ln of t.split(/\r?\n/)) {
    const s = ln.trim(); if (!s) continue;
    if (s === '(') { cur = null; continue; }
    if (s === ')' || s === ']') { cur = null; continue; }
    if (s === '[' || s === '*') continue;
    if (s.startsWith('(')) continue;
    const f = s.split(/\s+/)[0];
    if (!cur) { cur = f; out[cur] = []; continue; }
    out[cur].push(f);
  }
  return out;
}
return { placed, wires, persist: ready.ok, saved, consistent: cons && cons.ok, drcPassed: drc,
  drcCount: (drcV||[]).length, drcDetail: (drcV||[]).slice(0,10).map(x=>JSON.stringify(x).slice(0,220)),
  netlistNets: (netText.match(/^\(/gm) || []).length, netlist: netText, bom: bomText };
