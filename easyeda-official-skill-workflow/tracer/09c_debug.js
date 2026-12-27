const r = await eda.dmt_Project.waitForReady();
const p = await eda.dmt_Project.getCurrentProjectInfo();
const boards = await eda.dmt_Board.getAllBoardsInfo();
const schs = await eda.dmt_Schematic.getAllSchematicsInfo();
return { wait: r, p: p || null, boards: boards || null, schs: schs || null };
