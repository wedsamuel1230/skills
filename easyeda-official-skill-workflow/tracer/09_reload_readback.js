await eda.dmt_Project.waitForReady();
const proj = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const boards = await eda.dmt_Board.getAllBoardsInfo();
const b = boards[0];
const schName = b.schematic.name, pageName = b.schematic.page[0].name;
const ctx = { projectId: proj, schematicName: schName, pageName };
const comps = {};
for (const ref of ['R1','R2','C1','R3','D1']) {
  const g = await eda.sch_SourcePrimitiveComponent.get({ ...ctx, designator: ref });
  comps[ref] = g.ok ? { x: g.value.x, y: g.value.y, name: g.value.name, pins: (g.value.pins||[]).length } : g.error;
}
const r1 = await eda.sch_SourcePrimitiveComponent.get({ ...ctx, designator: 'R1' });
const pinGeo = r1.ok ? await eda.sch_SourcePin.getGeometry({ ...ctx, primitiveId: r1.value.primitiveId }) : null;
const page = (await eda.dmt_Schematic.getSchematicInfo(b.schematic.uuid)).page[0];
const tabId = await eda.dmt_EditorControl.openDocument(page.uuid);
await eda.dmt_EditorControl.waitForDocumentReady(tabId);
const drc = await eda.sch_Drc.check(true, false, false);
const net = await eda.sch_ManufactureData.getNetlistFile('TRACER_R_NET', 'Protel2');
const netText = await net.text();
const bom = await eda.sch_ManufactureData.getBomFile('TRACER_R_BOM', 'csv');
const bomText = await bom.text();
return { proj, schName, pageName, comps,
  r1pins: pinGeo && pinGeo.ok ? pinGeo.value.map(p => ({n:p.pinNumber,x:p.x,y:p.y})) : pinGeo,
  drcPassed: drc, netlistNets: (netText.match(/^\(/gm) || []).length, netText,
  bomLines: bomText.split('\n').length, bom: bomText };
