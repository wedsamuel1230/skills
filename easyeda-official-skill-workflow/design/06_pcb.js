const boards = await eda.dmt_Board.getAllBoardsInfo();
const b = boards[0];
const pcbUuid = b.pcb.uuid;
const tabId = await eda.dmt_EditorControl.openDocument(pcbUuid);
await eda.dmt_EditorControl.waitForDocumentReady(tabId);
// 30 x 20 mm at 39.37 mil/mm = 1181 x 787 mil, origin bottom-left
const W = 1181, H = 787;
const poly = eda.pcb_MathPolygon.createPolygon([0, 0, 'L', W, 0, W, -H, 0, -H, 0, 0]);
const outline = await eda.pcb_PrimitivePolyline.create('', 11, poly, 10, false);
const imported = await eda.pcb_Document.importChanges(undefined, true);
const PLACE = { H1: [150, -150], C1: [300, -400], U1: [590, -400], C2: [880, -400], C3: [880, -600], R1: [590, -600], D1: [400, -600], H2: [1030, -150] };
const comps = await eda.pcb_PrimitiveComponent.getAll();
const moved = [];
for (const c of comps) {
  const d = c.getState_Designator ? c.getState_Designator() : (c.designator || null);
  const xy = PLACE[d];
  const id = c.getState_PrimitiveId ? c.getState_PrimitiveId() : c.primitiveId;
  if (!xy) { moved.push({ d, skipped: true }); continue; }
  const r = await eda.pcb_PrimitiveComponent.modify(id, { layer: 1, x: xy[0], y: xy[1], rotation: 0 });
  moved.push({ d, ok: r && r.ok !== false, xy });
}
await eda.pcb_Document.save();
async function runJob(start) {
  const { jobId } = await start();
  for (;;) {
    const st = await eda.pcb_Document.getAutoJobStatus(jobId);
    if (!st) return { jobId, state: 'lost' };
    if (['completed', 'failed', 'canceled'].includes(st.state)) return { jobId, state: st.state, progress: st.progress, error: st.error };
    await new Promise(res => eda.sys_Timer.setTimeoutTimer('poll-' + jobId, 1000, res));
  }
}
const route = await runJob(() => eda.pcb_Document.startAutoRouting({ optimization: 2 }));
await eda.pcb_Document.save();
const drcPass = await eda.pcb_Drc.check(true, false, false);
let drcDetail = null;
if (!drcPass) drcDetail = await eda.pcb_Drc.checkDetailed();
const nets = await eda.pcb_Net.getAllNetsName();
return { outline: outline && outline.getState_PrimitiveId ? outline.getState_PrimitiveId() : outline,
  imported, compCount: comps.length, moved, route, drcPass, drcDetail: drcDetail && drcDetail.slice(0, 10), nets };
