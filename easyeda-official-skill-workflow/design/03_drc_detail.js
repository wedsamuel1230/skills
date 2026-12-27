const v = await eda.sch_Drc.check(true, false, true);
return { count: (v||[]).length, items: (v||[]).slice(0, 30).map(x => JSON.stringify(x).slice(0, 300)) };
