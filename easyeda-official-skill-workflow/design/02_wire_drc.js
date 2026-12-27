const proj = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const boards = await eda.dmt_Board.getAllBoardsInfo();
const b = boards[0];
const ctx = { projectId: proj, schematicName: b.schematic.name, pageName: b.schematic.page[0].name };
// [x, y, side, net] from pin geometry readback (ticket 09 placement)
const PINS = [
  [180, 205, 'left', '5V'], [180, 195, 'left', 'GND'],          // H1
  [330, 200, 'left', '5V'], [370, 200, 'right', 'GND'],         // C1
  [450, 200, 'left', '5V'], [500, 150, 'bottom', 'GND'],
  [550, 200, 'right', '3V3'], [550, 190, 'right', '3V3'],       // U1
  [630, 200, 'left', '3V3'], [670, 200, 'right', 'GND'],        // C2
  [780, 200, 'left', '3V3'], [820, 200, 'right', 'GND'],        // C3
  [970, 200, 'right', '3V3'], [930, 200, 'left', 'LED_A'],      // R1
  [1080, 200, 'left', 'GND'], [1120, 200, 'right', 'LED_A'],    // D1 (K, A)
  [1230, 205, 'left', '3V3'], [1230, 195, 'left', 'GND']        // H2
];
const L = 20;
const res = [];
for (const [x, y, side, net] of PINS) {
  const dx = side === 'left' ? -L : side === 'right' ? L : 0;
  const dy = side === 'bottom' ? -L : side === 'top' ? L : 0;
  const x2 = x + dx, y2 = y + dy;
  const w = await eda.sch_SourcePrimitiveWire.add({ ...ctx, line: [x, y, x2, y2], net });
  if (!w.ok) { res.push({ net, x, y, err: w.error }); continue; }
  const l = await eda.sch_SourcePrimitiveAttribute.addNetLabel({ ...ctx, net, x: x2, y: y2, rotation: 0, mirror: false });
  res.push({ net, wire: w.ok, label: l.ok });
}
const ready = await eda.sch_SourceDocument.waitForPersistReady({ projectId: proj, timeoutMs: 60000 });
const page = (await eda.dmt_Schematic.getSchematicInfo(b.schematic.uuid)).page[0];
const tabId = await eda.dmt_EditorControl.openDocument(page.uuid);
await eda.dmt_EditorControl.waitForDocumentReady(tabId);
const saved = await eda.sch_Document.save();
const cons = await eda.sch_Document.waitForAllDocsConsistent();
const drc = await eda.sch_Drc.check(true, false, false);
const net = await eda.sch_ManufactureData.getNetlistFile('LDO_NET', 'Protel2');
const netText = await net.text();
const bom = await eda.sch_ManufactureData.getBomFile('LDO_BOM', 'csv');
const bomText = await bom.text();
return { wires: res, persist: ready.ok, saved, consistent: cons && cons.ok, drcPassed: drc,
  netlistNets: (netText.match(/^\(/gm) || []).length, netlist: netText, bom: bomText };
