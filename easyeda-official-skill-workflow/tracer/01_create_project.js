const uuid = await eda.dmt_Project.createProject(
  'Skill Tracer 2626', 'skill-tracer-2626', undefined, undefined,
  'Minimal tracer for official CLI + skill workflow ticket 05.', undefined, EDMT_ProjectFileFormat.EPRJ3
);
if (!uuid) return { ok: false, reason: 'createProject returned undefined' };
await eda.dmt_Project.openProject(uuid);
await eda.dmt_Project.waitForReady();
const schUuid = await eda.dmt_Schematic.createSchematic();
const pcbUuid = await eda.dmt_Pcb.createPcb();
await eda.dmt_Project.waitForReady();
const boards = await eda.dmt_Board.getAllBoardsInfo();
return { uuid, schUuid, pcbUuid, boardCount: boards.length };
