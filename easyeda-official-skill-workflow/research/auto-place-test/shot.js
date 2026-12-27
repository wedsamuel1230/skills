await eda.dmt_Project.waitForReady();
let b, p;
for (let i = 0; i < 30; i++) {
  try { p = await eda.dmt_Project.getCurrentProjectInfo(); const bs = await eda.dmt_Board.getAllBoardsInfo(); b = bs && bs[0];
    if (p && p.uuid && b && b.pcb && b.pcb.uuid) break; } catch (e) {}
  await new Promise(r => eda.sys_Timer.setTimeoutTimer('w' + i, 300, r));
}
const tabId = await eda.dmt_EditorControl.openDocument(b.pcb.uuid);
await eda.dmt_EditorControl.waitForDocumentReady(tabId);
const z1 = await eda.pcb_Document.zoomToBoardOutline();
await new Promise(r => eda.sys_Timer.setTimeoutTimer('z', 600, r));
const z2 = await eda.dmt_EditorControl.zoomToAllPrimitives(tabId);
await new Promise(r => eda.sys_Timer.setTimeoutTimer('z2', 600, r));
const blob = await eda.dmt_EditorControl.getCurrentRenderedAreaImage(tabId);
if (!blob) return { ok: false, reason: 'no blob', z1, z2 };
const buf = new Uint8Array(await blob.arrayBuffer());
function b64(u8) { let s = ''; const CH = 0x8000; for (let i = 0; i < u8.length; i += CH) s += String.fromCharCode.apply(null, u8.subarray(i, i + CH)); return btoa(s); }
const comps = (await eda.pcb_PrimitiveComponent.getAll()).map(c => ({ d: c.getState_Designator ? c.getState_Designator() : null, x: c.getState_X ? c.getState_X() : null, y: c.getState_Y ? c.getState_Y() : null }));
return { ok: true, size: buf.length, type: blob.type, z1, z2, comps, b64: b64(buf) };
