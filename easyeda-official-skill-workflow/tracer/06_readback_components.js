await eda.dmt_Project.waitForReady();
const proj = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const ctx = { projectId: proj, schematicName: 'Schematic1', pageName: 'P1' };
const out = {};
for (const ref of ['R1','R2','C1','R3','D1']) {
  const g = await eda.sch_SourcePrimitiveComponent.get({ ...ctx, designator: ref });
  out[ref] = g.ok ? { x: g.value.x, y: g.value.y, name: g.value.name, pins: (g.value.pins||[]).length } : g.error;
}
const geo = await eda.sch_SourcePrimitiveComponent.get({ ...ctx, designator: 'R1' });
const pinGeo = geo.ok ? await eda.sch_SourcePin.getGeometry({ ...ctx, primitiveId: geo.value.primitiveId }) : null;
return { out, r1pins: pinGeo && pinGeo.ok ? pinGeo.value.map(p => ({n:p.pinNumber,x:p.x,y:p.y})) : pinGeo };
