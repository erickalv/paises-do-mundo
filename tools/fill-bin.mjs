// Fill shapes of an old map as the app reads them (hist/f<year>.bin, FIL2; pack-assets.mjs packs it to FIL3).
// Vertices are lon/lat in 1/100 degree (int16); triangles come in chunks of one unit with 16-bit indices.
import { triangulate, polysOf } from "./tri.mjs";

/** fill: the FeatureCollection of fill_overlay.py (properties.u = unit index). Returns {buf, nv, ni, nc}. */
export function fillBin(fill) {
  const V = [], I = [], chunks = [];
  for (const f of fill.features) {
    let ch = null, vm = null;
    const open = () => { ch = { u: f.properties.u, vb: V.length / 2, ib: I.length, n: 0, nv: 0 }; chunks.push(ch); vm = new Map(); };
    open();
    const v = (p) => {
      const x = Math.round(p[0] * 100), y = Math.round(p[1] * 100), k = x * 100000 + y;
      let i = vm.get(k);
      if (i === undefined) { i = ch.nv++; V.push(x, y); vm.set(k, i); }
      return i;
    };
    triangulate(polysOf(f.geometry), (a, b, c) => {
      if (ch.nv > 65000) open();
      const t = [v(a), v(b), v(c)];
      if (t[0] === t[1] || t[1] === t[2] || t[0] === t[2]) return;
      I.push(...t); ch.n += 3;
    }, 8);
  }
  const nv = V.length / 2, ni = I.length, nc = chunks.length;
  for (const x of V) if (Math.abs(x) > 32767) throw new Error("fill coordinate out of range");
  const fb = Buffer.alloc(16 + nc * 16 + nv * 4 + ni * 2);
  fb.write("FIL2", 0); fb.writeUInt32LE(nv, 4); fb.writeUInt32LE(ni, 8); fb.writeUInt32LE(nc, 12);
  let q = 16;
  for (const c of chunks) { fb.writeUInt32LE(c.u, q); fb.writeUInt32LE(c.vb, q + 4); fb.writeUInt32LE(c.ib, q + 8); fb.writeUInt32LE(c.n, q + 12); q += 16; }
  for (const x of V) { fb.writeInt16LE(x, q); q += 2; }
  for (const x of I) { fb.writeUInt16LE(x, q); q += 2; }
  return { buf: fb, nv, ni, nc };
}
