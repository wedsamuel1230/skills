const Q = ['AMS1117-3.3', 'ME6211C33', 'PH2.0-2P', '2.54mm 2P', '10uF 0603', 'CL10A106KP8NNNC', 'S8050'];
const out = {};
for (const q of Q) {
  try {
    const r = await eda.lib_Device.search(q);
    out[q] = (r || []).slice(0, 5).map(d => ({ name: d.name, fp: d.footprintName }));
  } catch (e) { out[q] = 'ERR ' + String(e); }
}
return out;
