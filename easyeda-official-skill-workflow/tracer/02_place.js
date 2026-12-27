const LIB = await eda.lib_LibrariesList.getSystemLibraryUuid();
const proj = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const ctx = { projectId: proj, schematicName: 'Schematic1', pageName: 'P1' };
const INST = [
  ['R1', '0603WAF1001T5E', 400, 600, 90],
  ['R2', '0603WAF1002T5E', 400, 480, 90],
  ['C1', 'CL10B104KB8NNNC', 520, 480, 90],
  ['R3', '0603WAF1001T5E', 250, 600, 90],
  ['D1', 'KT-0603R', 250, 480, 0]
];
const made = [];
for (const [ref, dev, x, y, rot] of INST) {
  const r = await eda.sch_SourcePrimitiveComponent.add({ ...ctx, libraryUuid: LIB, name: dev, x, y, designator: ref, rotation: rot, mirror: false });
  if (!r.ok) return { fail: ref, err: r.error };
  const g = await eda.sch_SourcePin.getGeometry({ ...ctx, primitiveId: r.value.primitiveId });
  made.push({ ref, id: r.value.primitiveId, pins: g.ok ? g.value.map(q => ({ n: q.pinNumber, name: q.pinName, x: q.x, y: q.y })) : g.error });
  if (!g.ok) return { fail: ref, geom: g.error, made };
}
await eda.dmt_Project.waitForReady();
return { proj, made };
