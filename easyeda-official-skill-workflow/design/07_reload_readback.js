await eda.dmt_Project.waitForReady();
let p, b;
for (let i = 0; i < 30; i++) {
  try {
    p = await eda.dmt_Project.getCurrentProjectInfo();
    const bs = await eda.dmt_Board.getAllBoardsInfo();
    b = bs && bs[0];
    if (p && p.uuid && b && b.schematic && b.schematic.page && b.schematic.page.length) break;
  } catch (e) {}
  await new Promise(r => eda.sys_Timer.setTimeoutTimer('wait-' + i, 300, r));
}
if (!b || !b.schematic || !b.schematic.page || !b.schematic.page.length) return { waitFail: true, p: p || null, b: b || null };
const ctx = { projectId: p.uuid, schematicName: b.schematic.name, pageName: b.schematic.page[0].name };
const comps = {};
for (const ref of ['H1','C1','U1','C2','C3','R1','D1','H2']) {
  const g = await eda.sch_SourcePrimitiveComponent.get({ ...ctx, designator: ref });
  comps[ref] = g.ok ? { x: g.value.x, y: g.value.y, name: g.value.name } : g.error;
}
const page = (await eda.dmt_Schematic.getSchematicInfo(b.schematic.uuid)).page[0];
const tabId = await eda.dmt_EditorControl.openDocument(page.uuid);
await eda.dmt_EditorControl.waitForDocumentReady(tabId);
const schDrc = await eda.sch_Drc.check(true, false, false);
const net = await eda.sch_ManufactureData.getNetlistFile('LDO_R_NET', 'Protel2');
const netText = await net.text();
const bom = await eda.sch_ManufactureData.getBomFile('LDO_R_BOM', 'csv');
const bomText = await bom.text();
const pcbTab = await eda.dmt_EditorControl.openDocument(b.pcb.uuid);
await eda.dmt_EditorControl.waitForDocumentReady(pcbTab);
const pc = await eda.pcb_PrimitiveComponent.getAll();
const pcbComps = pc.map(c => ({ d: c.getState_Designator ? c.getState_Designator() : (c.designator || null),
  x: c.getState_X ? c.getState_X() : null, y: c.getState_Y ? c.getState_Y() : null }));
const pcbDrc = await eda.pcb_Drc.check(true, false, false);
const pcbNets = await eda.pcb_Net.getAllNetsName();
return { schName: ctx.schematicName, pageName: ctx.pageName, comps, schDrc, netlistNets: (netText.match(/^\(/gm) || []).length,
  netlistTail: netText.split('\n').slice(-30).join('\n'), bomLines: bomText.split('\n').length, bom: bomText,
  pcbComps, pcbDrc, pcbNets };
