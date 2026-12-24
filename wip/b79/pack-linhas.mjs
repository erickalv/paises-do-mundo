// Empacota a saída de linhas.py para o app (formato "PDM4", little-endian, cada campo em bloco próprio para o APK comprimir bem).
// Uso: node pack-pecas.mjs PECAS.json SAIDA.bin   (earcut: pasta node_modules de tools/ ou EARCUT=caminho)
// Cabeçalho: "PDM4", versão da grade (G, O), e as contagens: peças, vértices, índices, chaves, formas, referências, linhas, pontos de linha, trechos de anos.
// Vértice: lon e lat em 1/100 de grau a partir do canto da célula (0..200).
// Linha: célula, tipo (1 firme, 2 incerta), pontos (com um bit: serve também para o desenho de longe) e os trechos de anos em que aparece.
import fs from "node:fs";
const { default: earcut, deviation } = await import(process.env.EARCUT ?? "earcut");
const [inp, out] = process.argv.slice(2);
if (!out?.endsWith(".bin")) throw new Error("uso: node pack-pecas.mjs PECAS.json SAIDA.bin");
const G = 200, O = 37, { pecas, formas, linhas } = JSON.parse(fs.readFileSync(inp));
const X = [], Y = [], T = [], col = [], lin = [], nv = [], nt = [];
let ruim = 0;
for (const [i, j, polys] of pecas) {
  const v0 = X.length, t0 = T.length;
  for (const rings of polys) {
    const flat = [], holes = [], base = X.length - v0;
    rings.forEach((r, n) => { if (n) holes.push(flat.length / 2); r.forEach(([x, y]) => { flat.push(x, y); X.push(x); Y.push(y); }); });
    const idx = earcut(flat, holes.length ? holes : null, 2);
    if (deviation(flat, holes.length ? holes : null, 2, idx) > 0.02) ruim++;
    for (const k of idx) T.push(base + k);
  }
  if (X.length - v0 > 65535) throw new Error("peça grande demais");
  col.push(i); lin.push(j); nv.push(X.length - v0); nt.push((T.length - t0) / 3);
}
const cor = (n, c) => { let h = 7; for (const ch of n) h = (h * 131 + ch.charCodeAt(0)) >>> 0; const base = [h, h >>> 8, h >>> 16].map((x) => ((x & 255) / 255) * 0.55 + 0.35); return (c === 2 ? base : base.map((v) => v * 0.5 + 0.5)).map((v) => Math.round(v * 255)); };
/** membro de um Estado maior: a cor do Estado, só um pouco puxada para a própria */
const tinta = (s) => s.d ? cor(s.d, 2).map((v, i) => Math.round(v * 0.72 + cor(s.m, 2)[i] * 0.28)) : cor(s.e, s.c);
const chaves = new Map(), R = [], sy0 = [], sy1 = [], sc = [], sk = [], sq = [], rgb = [[], [], []];
for (const s of formas) {
  const k = s.m ? "m:" + s.m : s.e; if (!chaves.has(k)) chaves.set(k, chaves.size);   // chave da ficha em hist2.json
  sy0.push(s.y0); sy1.push(s.y1); sc.push(s.c); sk.push(chaves.get(k)); sq.push(s.q.length); tinta(s).forEach((v, i) => rgb[i].push(v)); R.push(...s.q);
}
const LX = [], LY = [], LF = [], lc = [], ll = [], lt = [], ln = [], la = [], a0 = [], a1 = [];
for (const [i, j, t, pts, anos] of linhas) {
  if (pts.length > 65535 || anos.length > 255) throw new Error("linha grande demais");
  lc.push(i); ll.push(j); lt.push(t); ln.push(pts.length); la.push(anos.length);
  for (const [x, y, f] of pts) { LX.push(x); LY.push(y); LF.push(f); }
  for (const [a, b] of anos) { a0.push(a); a1.push(b); }
}
const bits = (a) => Array.from({ length: Math.ceil(a.length / 8) }, (_, i) => a.slice(i * 8, i * 8 + 8).reduce((s, v, k) => s | v << k, 0));
const B = [], u8 = (a) => B.push(Buffer.from(a.map((v) => v & 255)));
const u16 = (a) => { u8(a); u8(a.map((v) => v >> 8)); }, u32 = (a) => { u16(a.map((v) => v & 65535)); u16(a.map((v) => v >>> 16)); };
const dif = (a) => a.map((v, i) => v - (i ? a[i - 1] : 0)), zz = (a) => a.map((v) => (v < 0 ? -v * 2 - 1 : v * 2));
const cab = Buffer.alloc(4 + 11 * 4); cab.write("PDM4", 0, "latin1"); [G, O, pecas.length, X.length, T.length, chaves.size, formas.length, R.length, linhas.length, LX.length, a0.length].forEach((v, i) => cab.writeUInt32LE(v, 4 + i * 4)); B.push(cab);
u16(col); u16(lin); u16(nv); u16(nt); u8(dif(X)); u8(dif(Y)); u16(T);
for (const k of chaves.keys()) { const b = Buffer.from(k, "utf8"); B.push(Buffer.from([b.length & 255, b.length >> 8]), b); }
u16(sy0); u16(sy1); u8(sc); rgb.forEach(u8); u16(sk); u16(sq); u32(zz(dif(R)));
u16(lc); u16(ll); u8(lt); u16(ln); u8(la); u8(dif(LX)); u8(dif(LY)); u8(bits(LF)); u16(a0); u16(a1);
const buf = Buffer.concat(B); fs.writeFileSync(out, buf);
console.log(formas.length, "formas", pecas.length, "peças", X.length, "vértices", T.length / 3, "triângulos", buf.length, "bytes; polígonos com desvio de triangulação > 2%:", ruim);
