const name = '3V3 LDO 2626', slug = 'ldo-3v3-2626';
let uuid = null;
const boards0 = await eda.dmt_Board.getAllBoardsInfo().catch(() => []);
if (!(await eda.dmt_Project.getCurrentProjectInfo().catch(() => null))) {
  uuid = await eda.dmt_Project.createProject(name, slug, undefined, undefined,
    '5V->3V3 AMS1117 LDO board with power LED; real-design first run ticket 09.', undefined, EDMT_ProjectFileFormat.EPRJ3);
  if (!uuid) return { ok: false, reason: 'createProject returned undefined' };
  await eda.dmt_Project.openProject(uuid);
  await eda.dmt_Project.waitForReady();
}
let boards = await eda.dmt_Board.getAllBoardsInfo();
if (!boards || !boards.length) {
  await eda.dmt_Schematic.createSchematic();
  await eda.dmt_Pcb.createPcb();
  await eda.dmt_Project.waitForReady();
  boards = await eda.dmt_Board.getAllBoardsInfo();
}
const b = boards[0];
const schName = b.schematic.name, pageName = b.schematic.page[0].name;
const ctx = { projectId: (await eda.dmt_Project.getCurrentProjectInfo()).uuid, schematicName: schName, pageName };
const LIB = await eda.lib_LibrariesList.getSystemLibraryUuid();
const PARTS = [
  ['H1', 'PH2.0-2P', 200, 200],
  ['C1', 'CL10A106KP8NNNC', 350, 200],
  ['U1', 'AMS1117-3.3', 500, 200],
  ['C2', 'CL10A106KP8NNNC', 650, 200],
  ['C3', 'CL10B104KB8NNNC', 800, 200],
  ['R1', '0603WAF1001T5E', 950, 200],
  ['D1', 'KT-0603R', 1100, 200],
  ['H2', 'PH2.0-2P', 1250, 200]
];
const placed = [];
for (const [ref, dev, x, y] of PARTS) {
  const r = await eda.sch_SourcePrimitiveComponent.add({ ...ctx, libraryUuid: LIB, name: dev, x, y, designator: ref, rotation: 0, mirror: false });
  if (!r.ok) return { fail: ref, err: r.error, schName, pageName };
  let g = await eda.sch_SourcePin.getGeometry({ ...ctx, primitiveId: r.value.primitiveId });
  if (g.ok && g.value.some(p => p.x == null)) g = await eda.sch_SourcePin.getGeometry({ ...ctx, primitiveId: r.value.primitiveId });
  placed.push({ ref, dev, x, y, id: r.value.primitiveId,
    pins: g.ok ? g.value.map(p => ({ n: p.pinNumber, name: p.pinName, x: p.x, y: p.y, side: p.side, dir: p.direction, len: p.length })) : g.error });
}
await eda.dmt_Project.waitForReady();
return { uuid, schName, pageName, board: b.name, placed };
