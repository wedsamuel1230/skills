await eda.dmt_Project.waitForReady();
const proj = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const boards = await eda.dmt_Board.getAllBoardsInfo();
const b = boards[0];
const schName = b.schematic.name, pageName = b.schematic.page[0].name;
const ctx = { projectId: proj, schematicName: schName, pageName };
const LIB = await eda.lib_LibrariesList.getSystemLibraryUuid();
const INST = [
  ['R1', '0603WAF1001T5E', 400, 600, 90],
  ['R2', '0603WAF1002T5E', 400, 480, 90],
  ['C1', 'CL10B104KB8NNNC', 520, 480, 90],
  ['R3', '0603WAF1001T5E', 250, 600, 90],
  ['D1', 'KT-0603R', 250, 480, 0]
];
const placed = [];
for (const [ref, dev, x, y, rot] of INST) {
  const r = await eda.sch_SourcePrimitiveComponent.add({ ...ctx, libraryUuid: LIB, name: dev, x, y, designator: ref, rotation: rot, mirror: false });
  if (!r.ok) return { fail: ref, err: r.error, ctx };
  placed.push({ ref, id: r.value.primitiveId });
}
const WIRES = [
  [400, 620, 400, 630, 'VCC'], [400, 580, 400, 570, 'MID'], [400, 500, 400, 510, 'MID'],
  [400, 460, 400, 450, 'GND'], [520, 500, 520, 510, 'MID'], [520, 460, 520, 450, 'GND'],
  [250, 620, 250, 630, 'VCC'], [250, 580, 250, 570, 'LED_A'], [270, 480, 280, 480, 'LED_A'],
  [230, 480, 220, 480, 'GND']
];
const wires = [];
for (const [x1, y1, x2, y2, net] of WIRES) {
  const w = await eda.sch_SourcePrimitiveWire.add({ ...ctx, line: [x1, y1, x2, y2], net });
  if (!w.ok) { wires.push({ net, err: w.error }); continue; }
  const l = await eda.sch_SourcePrimitiveAttribute.addNetLabel({ ...ctx, net, x: x2, y: y2, rotation: x2 < x1 ? 180 : 0, mirror: false });
  wires.push({ net, wire: w.ok, label: l.ok });
}
const ready = await eda.sch_SourceDocument.waitForPersistReady({ projectId: proj, timeoutMs: 60000 });
const page = (await eda.dmt_Schematic.getSchematicInfo(b.schematic.uuid)).page[0];
const tabId = await eda.dmt_EditorControl.openDocument(page.uuid);
await eda.dmt_EditorControl.waitForDocumentReady(tabId);
const saved = await eda.sch_Document.save();
const cons = await eda.sch_Document.waitForAllDocsConsistent();
const drc = await eda.sch_Drc.check(true, false, false);
const net = await eda.sch_ManufactureData.getNetlistFile('TRACER_BOARD_NET', 'Protel2');
const netText = await net.text();
const bom = await eda.sch_ManufactureData.getBomFile('TRACER_BOARD_BOM', 'csv');
const bomText = await bom.text();
return { schName, pageName, placed, wires, persist: ready.ok, saved, consistent: cons && cons.ok, drcPassed: drc,
  netlistNets: (netText.match(/^\(/gm) || []).length, netlistTail: netText.split('\n').slice(-25).join('\n'),
  bomLines: bomText.split('\n').length, bom: bomText.slice(0, 400) };
