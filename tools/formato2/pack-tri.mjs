// Empacota eu-named.json para o app de teste (formato "PDMT", big-endian): formas com triângulos prontos e anéis.
// Uso: node pack-tri.mjs ENTRADA.json SAIDA.bin
import fs from "node:fs";
import earcut from "/home/user/work/node_modules/earcut/src/earcut.js";
const [inp, out] = process.argv.slice(2);
const data = JSON.parse(fs.readFileSync(inp));
const parts = [];
const num = (kind, v) => { const b = Buffer.alloc(kind === "u32" ? 4 : kind === "u8" ? 1 : 2); if (kind === "u32") b.writeUInt32BE(v); else if (kind === "u8") b.writeUInt8(v); else if (kind === "i16") b.writeInt16BE(v); else b.writeUInt16BE(v); parts.push(b); };
const shorts = a => { const b = Buffer.alloc(a.length * 2); a.forEach((v, i) => b.writeInt16BE(Math.round(v), i * 2)); parts.push(b); };
// divide triângulos grandes (1/100 de grau) para acompanhar a esfera
const tri = (a, b, c, o, d = 0) => {
  const L = (u, v) => Math.hypot(u[0] - v[0], u[1] - v[1]); const e = [L(a, b), L(b, c), L(c, a)]; const m = Math.max(...e);
  if (m > 300 && d < 12) { const mid = (u, v) => [(u[0] + v[0]) / 2, (u[1] + v[1]) / 2];
    if (m === e[0]) { const x = mid(a, b); tri(a, x, c, o, d + 1); tri(x, b, c, o, d + 1); }
    else if (m === e[1]) { const x = mid(b, c); tri(a, b, x, o, d + 1); tri(a, x, c, o, d + 1); }
    else { const x = mid(c, a); tri(a, b, x, o, d + 1); tri(x, b, c, o, d + 1); } return; }
  o.push(...a, ...b, ...c);
};
const color = (n, c) => { let h = 0; for (const ch of n) h = (h * 31 + ch.charCodeAt(0)) >>> 0; const base = [(h & 255) / 255 * .6 + .3, ((h >> 8) & 255) / 255 * .6 + .3, ((h >> 16) & 255) / 255 * .6 + .3]; return (c === 2 ? base : base.map(v => v * .5 + .5)).map(v => Math.round(v * 255)); };
parts.push(Buffer.from("PDMT")); num("u32", data.length);
for (const s of data) {
  num("i16", s.y0); num("i16", s.y1); num("u8", s.c);
  const name = s.pt ?? s.n; color(s.n, s.c).forEach(v => num("u8", v));
  const nb = Buffer.from(name, "utf8"); num("u16", nb.length); parts.push(nb);
  const tris = [];
  for (const poly of s.p) {
    const flat = [], holes = [];
    poly.forEach((r, k) => { if (k) holes.push(flat.length / 2); r.slice(0, -1).forEach(p => flat.push(...p)); });
    const idx = earcut(flat, holes.length ? holes : null, 2);
    for (let i = 0; i < idx.length; i += 3) tri(...[0, 1, 2].map(j => [flat[idx[i + j] * 2], flat[idx[i + j] * 2 + 1]]), tris);
  }
  num("u32", tris.length / 2); shorts(tris);
  num("u32", s.p.reduce((n, p) => n + p.length, 0));
  for (const poly of s.p) for (const r of poly) { num("u32", r.length); shorts(r.flat()); }
}
const buf = Buffer.concat(parts);
fs.writeFileSync(out, buf);
console.log(data.length, "formas", buf.length, "bytes");
