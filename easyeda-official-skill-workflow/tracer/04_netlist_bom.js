const proj = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const ready = await eda.sch_SourceDocument.waitForPersistReady({ projectId: proj, timeoutMs: 60000 });
await eda.sch_Document.save();
const cons = await eda.sch_Document.waitForAllDocsConsistent();
const net = await eda.sch_ManufactureData.getNetlistFile('TRACER_NET2', 'Protel2');
const netText = await net.text();
const bom = await eda.sch_ManufactureData.getBomFile('TRACER_BOM2', 'csv');
const bomText = await bom.text();
const passed = await eda.sch_Drc.check(true, false, false);
return { persist: ready.ok, consistent: cons && cons.ok, drcPassed: passed,
  netlistNets: (netText.match(/^\(/gm) || []).length, netlist: netText, bom: bomText };
