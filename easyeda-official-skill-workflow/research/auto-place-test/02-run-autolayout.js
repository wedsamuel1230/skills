await eda.dmt_Project.waitForReady();
let b, p;
for (let i = 0; i < 30; i++) {
  try { p = await eda.dmt_Project.getCurrentProjectInfo(); const bs = await eda.dmt_Board.getAllBoardsInfo(); b = bs && bs[0];
    if (p && p.uuid && b && b.pcb && b.pcb.uuid) break; } catch (e) {}
  await new Promise(r => eda.sys_Timer.setTimeoutTimer('w' + i, 300, r));
}
const pcbUuid = b.pcb.uuid;
const tabId = await eda.dmt_EditorControl.openDocument(pcbUuid);
await eda.dmt_EditorControl.waitForDocumentReady(tabId);
const before = (await eda.pcb_PrimitiveComponent.getAll()).map(c => ({ d: c.getState_Designator ? c.getState_Designator() : null, x: c.getState_X ? c.getState_X() : null, y: c.getState_Y ? c.getState_Y() : null }));
const h = await eda.pcb_Document.startAutoLayout();
const jobId = h && h.jobId ? h.jobId : h;
const states = [];
let last = null;
for (let i = 0; i < 90; i++) {
  await new Promise(r => eda.sys_Timer.setTimeoutTimer('p' + i, 1000, r));
  const st = await eda.pcb_Document.getAutoJobStatus(jobId);
  last = st;
  states.push({ t: i, state: st && st.state, progress: st && st.progress });
  if (st && st.state && ['completed', 'failed', 'canceled'].includes(st.state)) break;
}
const after = (await eda.pcb_PrimitiveComponent.getAll()).map(c => ({ d: c.getState_Designator ? c.getState_Designator() : null, x: c.getState_X ? c.getState_X() : null, y: c.getState_Y ? c.getState_Y() : null }));
const saved = await eda.pcb_Document.save();
const drc = await eda.pcb_Drc.check(true, false, false);
return { jobId, last, states: states.slice(-5), before, after, saved, drc };
