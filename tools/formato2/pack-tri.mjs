// Empacota a saída de monta.py para o app de teste (formato "PDMU", big-endian): formas com triângulos prontos,
// lados firmes e traços da linha solta já cortados (o tracejado por textura quase não aparecia no celular).
// Uso: node pack-tri.mjs FORMAS.json NOMES.json SAIDA.bin   (earcut: pasta node_modules de tools/ ou NODE_PATH)
import fs from "node:fs";
const { default: earcut, deviation } = await import(process.env.EARCUT ?? "earcut");
const [inp, nomes, out] = process.argv.slice(2);
const data = JSON.parse(fs.readFileSync(inp)), ent = JSON.parse(fs.readFileSync(nomes));
const TRACO = 28, VAO = 20; // 1/100 de grau
const parts = [];
const num = (kind, v) => { const b = Buffer.alloc(kind === "u32" ? 4 : kind === "u8" ? 1 : 2); if (kind === "u32") b.writeUInt32BE(v); else if (kind === "u8") b.writeUInt8(v); else if (kind === "i16") b.writeInt16BE(v); else b.writeUInt16BE(v); parts.push(b); };
const shorts = (a) => { const b = Buffer.alloc(a.length * 2); a.forEach((v, i) => b.writeInt16BE(Math.round(v), i * 2)); parts.push(b); };
/** divide triângulos grandes para acompanhar a esfera */
const tri = (a, b, c, o, d = 0) => {
  const L = (u, v) => Math.hypot(u[0] - v[0], u[1] - v[1]), e = [L(a, b), L(b, c), L(c, a)], m = Math.max(...e);
  if (m > 300 && d < 12) {
    const mid = (u, v) => [Math.round((u[0] + v[0]) / 2), Math.round((u[1] + v[1]) / 2)];
    if (m === e[0]) { const x = mid(a, b); tri(a, x, c, o, d + 1); tri(x, b, c, o, d + 1); }
    else if (m === e[1]) { const x = mid(b, c); tri(a, b, x, o, d + 1); tri(a, x, c, o, d + 1); }
    else { const x = mid(c, a); tri(a, b, x, o, d + 1); tri(x, b, c, o, d + 1); }
    return;
  }
  o.push(...a, ...b, ...c);
};
const cor = (n, c) => { let h = 7; for (const ch of n) h = (h * 131 + ch.charCodeAt(0)) >>> 0; const base = [h, h >>> 8, h >>> 16].map((x) => ((x & 255) / 255) * 0.55 + 0.35); return (c === 2 ? base : base.map((v) => v * 0.5 + 0.5)).map((v) => Math.round(v * 255)); };
/** separa o anel em lados firmes e traços da linha solta; k = índices em que a linha troca */
export function lados(r, k, firme, solta) {
  const troca = new Set(k); let s = false, acc = 0;
  for (let i = 0; i + 1 < r.length; i++) {
    if (troca.has(i)) { s = !s; acc = 0; }
    const [a, b] = [r[i], r[i + 1]];
    if (!s) { firme.push(...a, ...b); continue; }
    const cl = Math.cos((a[1] / 100) * Math.PI / 180), L = Math.hypot((b[0] - a[0]) * cl, b[1] - a[1]); let t = 0;
    while (t < L - 1e-6) {
      const fase = acc % (TRACO + VAO), on = fase < TRACO, n = Math.max(Math.min(L - t, on ? TRACO - fase : TRACO + VAO - fase), 1e-3);
      if (on) solta.push(a[0] + (b[0] - a[0]) * t / L, a[1] + (b[1] - a[1]) * t / L, a[0] + (b[0] - a[0]) * (t + n) / L, a[1] + (b[1] - a[1]) * (t + n) / L);
      t += n; acc += n;
    }
  }
}
parts.push(Buffer.from("PDMU")); num("u32", data.length);
let ruim = 0;
for (const s of data) {
  num("i16", s.y0); num("i16", s.y1); num("u8", s.c); cor(s.e, s.c).forEach((v) => num("u8", v));
  const ano = Math.floor((s.y0 + s.y1) / 2), nome = ent[s.e].nomes.find(([a, b]) => a <= ano && ano <= b)?.[2] ?? ent[s.e].pt;
  const nb = Buffer.from(nome, "utf8"); num("u16", nb.length); parts.push(nb);
  const tris = [], firme = [], solta = [];
  s.p.forEach((poly, j) => {
    const flat = [], holes = [];
    poly.forEach((r, k) => { if (k) holes.push(flat.length / 2); r.slice(0, -1).forEach((p) => flat.push(...p)); lados(r, s.k[j][k], firme, solta); });
    const idx = earcut(flat, holes.length ? holes : null, 2), dev = deviation(flat, holes.length ? holes : null, 2, idx);
    if (dev > 0.01) { ruim++; if (dev > 0.05 && ruim < 15) console.log("triangulação ruim", s.e, s.y0, (dev * 100).toFixed(1) + "%", "pontos", flat.length / 2, "em", poly[0][0]); }
    for (let i = 0; i < idx.length; i += 3) tri(...[0, 1, 2].map((q) => [flat[idx[i + q] * 2], flat[idx[i + q] * 2 + 1]]), tris);
  });
  num("u32", tris.length / 2); shorts(tris); num("u32", firme.length / 2); shorts(firme); num("u32", solta.length / 2); shorts(solta);
}
const buf = Buffer.concat(parts); fs.writeFileSync(out, buf);
console.log(data.length, "formas", buf.length, "bytes; polígonos com desvio de triangulação > 1%:", ruim);
