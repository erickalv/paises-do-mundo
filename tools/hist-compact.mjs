// Compact form of the old-map eras in history.json (written by build-android-assets.mjs; read by Data.kt and histjson.py).
// "U": every distinct unit row once. Each era gives, for every unit of its snapshot map, the index of its row in U:
// "g" = the full list (first era of a snapshot), or "gd" = [index, row, ...] changes from the previous era of the same
// snapshot. Rows keep their index across eras, so a year only lists what really changes (the old "u"/"m"/"md" form
// renumbered every unit in each era: 20 MB and ~200 MB of memory in the app).
// Two units of one era with identical rows stay apart: the 2nd one gets its own row (marked by its place, see key below).
export function compactEras(eras) {
  const U = [], uIdx = new Map(), last = new Map();
  const out = eras.map((e) => {
    const seen = new Map();
    const rowOf = e.u.map((u) => {
      const j = JSON.stringify(u);
      const n = seen.get(j) || 0; seen.set(j, n + 1);
      const k = n ? j + "#" + n : j;
      if (!uIdx.has(k)) { uIdx.set(k, U.length); U.push(u); }
      return uIdx.get(k);
    });
    const g = e.m.map((c) => rowOf[c]);
    const o = { y0: e.y0, y1: e.y1, s: e.s };
    const p = last.get(e.s);
    if (p && p.length === g.length) { o.gd = []; g.forEach((v, i) => { if (v !== p[i]) o.gd.push(i, v); }); } else o.g = g;
    last.set(e.s, g);
    return o;
  });
  return { U, eras: out };
}

// Full form of the eras: "u" = unit rows in order of first use, "m" = unit index of every unit of the snapshot map.
export function expandEras(U, eras) {
  const last = new Map();
  return eras.map((e) => {
    let g;
    if (e.g) g = e.g; else { g = last.get(e.s).slice(); for (let i = 0; i + 1 < e.gd.length; i += 2) g[e.gd[i]] = e.gd[i + 1]; }
    last.set(e.s, g);
    const code = new Map(), u = [];
    const m = g.map((r) => { if (!code.has(r)) { code.set(r, u.length); u.push(U[r]); } return code.get(r); });
    return { y0: e.y0, y1: e.y1, s: e.s, u, m };
  });
}
