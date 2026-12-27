const proj = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const ctx = { projectId: proj, schematicName: 'Schematic1', pageName: 'P1' };
const WIRES = [
  [400, 620, 400, 630, 'VCC'],
  [400, 580, 400, 570, 'MID'],
  [400, 500, 400, 510, 'MID'],
  [400, 460, 400, 450, 'GND'],
  [520, 500, 520, 510, 'MID'],
  [520, 460, 520, 450, 'GND'],
  [250, 620, 250, 630, 'VCC'],
  [250, 580, 250, 570, 'LED_A'],
  [270, 480, 280, 480, 'LED_A'],
  [230, 480, 220, 480, 'GND']
];
const res = [];
for (const [x1, y1, x2, y2, net] of WIRES) {
  const w = await eda.sch_SourcePrimitiveWire.add({ ...ctx, line: [x1, y1, x2, y2], net });
  if (!w.ok) { res.push({ net, err: w.error }); continue; }
  const l = await eda.sch_SourcePrimitiveAttribute.addNetLabel({ ...ctx, net, x: x2, y: y2, rotation: x2 < x1 ? 180 : 0, mirror: false });
  res.push({ net, wire: w.ok, label: l.ok });
}
const ready = await eda.sch_SourceDocument.waitForPersistReady({ projectId: proj, timeoutMs: 60000 });
const page = (await eda.dmt_Schematic.getSchematicInfo((await eda.dmt_Schematic.getAllSchematicsInfo())[0].uuid)).page[0];
const tabId = await eda.dmt_EditorControl.openDocument(page.uuid);
await eda.dmt_EditorControl.waitForDocumentReady(tabId);
const saved = await eda.sch_Document.save();
const cons = await eda.sch_Document.waitForAllDocsConsistent();
const verbose = await eda.sch_Drc.check(true, false, true);
const passed = await eda.sch_Drc.check(true, false, false);
const net = await eda.sch_ManufactureData.getNetlistFile('TRACER_NET', 'Protel2');
const netText = await net.text();
const bom = await eda.sch_ManufactureData.getBomFile('TRACER_BOM', 'csv');
const bomText = await bom.text();
return {
  wires: res, persist: ready.ok, saved, consistent: cons && cons.ok,
  drc: { passed, count: (verbose || []).length, rules: (verbose || []).map(v => v.rule + '(' + v.type + ')') },
  netlistNets: (netText.match(/^\(/gm) || []).length,
  netlistTail: netText.split('\n').slice(-20).join('\n'),
  bom: bomText, page: page.uuid
};
