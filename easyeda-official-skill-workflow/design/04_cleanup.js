const proj = (await eda.dmt_Project.getCurrentProjectInfo()).uuid;
const b = (await eda.dmt_Board.getAllBoardsInfo())[0];
const ctx = { projectId: proj, schematicName: b.schematic.name, pageName: b.schematic.page[0].name };
const out = [];
for (const ref of ['H1','C1','U1','C2','C3','R1','D1','H2']) {
  const g = await eda.sch_SourcePrimitiveComponent.get({ ...ctx, designator: ref });
  if (!g.ok) { out.push({ ref, get: g.error }); continue; }
  const r = await eda.sch_SourcePrimitiveComponent.remove({ ...ctx, primitiveId: g.value.primitiveId, withWires: true });
  out.push({ ref, removed: r.ok, err: r.ok ? undefined : r.error });
}
await eda.sch_SourceDocument.waitForPersistReady({ projectId: proj, timeoutMs: 60000 });
const drc = await eda.sch_Drc.check(true, false, true);
return { out, drcCount: (drc||[]).length, drc: (drc||[]).slice(0,10).map(x=>JSON.stringify(x).slice(0,200)) };
