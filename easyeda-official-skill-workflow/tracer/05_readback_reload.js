await eda.dmt_Project.waitForReady();
const proj = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const page = (await eda.dmt_Schematic.getSchematicInfo(schs[0].uuid)).page[0];
const tabId = await eda.dmt_EditorControl.openDocument(page.uuid);
await eda.dmt_EditorControl.waitForDocumentReady(tabId);
const passed = await eda.sch_Drc.check(true, false, false);
const net = await eda.sch_ManufactureData.getNetlistFile('TRACER_NET_R', 'Protel2');
const netText = await net.text();
const bom = await eda.sch_ManufactureData.getBomFile('TRACER_BOM_R', 'csv');
const bomText = await bom.text();
const apiKeys = {
  comp: Object.keys(eda.sch_SourcePrimitiveComponent || {}),
  pin: Object.keys(eda.sch_SourcePin || {}),
  wire: Object.keys(eda.sch_SourcePrimitiveWire || {}),
  doc: Object.keys(eda.sch_SourceDocument || {})
};
return { proj, page: page.uuid, drcPassed: passed,
  netCount: (netText.match(/^\(/gm) || []).length, netText, bomText, apiKeys };
