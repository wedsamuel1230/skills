await eda.dmt_Project.waitForReady();
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
const out = [];
for (const s of schs) {
  const info = await eda.dmt_Schematic.getSchematicInfo(s.uuid);
  out.push({ uuid: s.uuid, name: s.name, pages: (info.page||[]).map(p => ({ uuid: p.uuid, name: p.name })) });
}
const pcbs = await eda.dmt_Pcb.getAllPcbsInfo ? await eda.dmt_Pcb.getAllPcbsInfo() : null;
const boards = await eda.dmt_Board.getAllBoardsInfo();
return { schs: out, pcbs: pcbs ? pcbs.map(p=>({uuid:p.uuid,name:p.name})) : pcbs, boards };
