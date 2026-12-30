// Harness WebGL2 do piloto: extrai os shaders de GlobeRenderer.kt e desenha o hist2.bin (PDM4, pack-linhas.mjs).
// node harness.mjs hist2.bin GlobeRenderer.kt PASTA ANO[@lon,lat,raio] ...   (raio em pixels; D = densidade da tela, 2.75 no Xiaomi)
// com TEMA=atlas (ou oceano, marinho, pergaminho) usa as cores do app, com os impérios agrupados (hist2.json e grupos.json ao lado do
// hist2.bin, Themes.kt ao lado do GlobeRenderer.kt); TOCA="nome;nome" pinta esses como tocados
import fs from "node:fs";
import { createRequire } from "node:module";
const require = createRequire(import.meta.url);
const { chromium } = require("playwright");
const [dataPath, kt, outDir, ...years] = process.argv.slice(2);
const src = fs.readFileSync(kt, "utf8");
const grab = n => src.match(new RegExp(`const val ${n} = (?:"#version 300 es\\\\n" \\+ PROJ \\+ (?:LONLAT \\+ )?)?"""([\\s\\S]*?)"""`))[1];
const PROJ = grab("PROJ");
const head = "#version 300 es\n";
const SH = grab("LONLAT"), S = { VF: head + PROJ + SH + grab("VS_FILL2"), FF: grab("FS_FILL2"), VL: head + PROJ + SH + grab("VS_LINE2"), FL: grab("FS_LINE2") };
const t0 = performance.now();
const b = fs.readFileSync(dataPath); if (b.toString("latin1", 0, 4) !== "PDM4") throw new Error("esperava PDM4");
let o = 48; const [G, O, NP, NV, NI, NK, NF, NR, NL, NQ, NA] = Array.from({ length: 11 }, (_, i) => b.readUInt32LE(4 + i * 4));
const u8 = n => { o += n; return b.subarray(o - n, o); }, u16 = n => { const l = u8(n), h = u8(n); return Array.from({ length: n }, (_, i) => l[i] | h[i] << 8); }, i16 = n => u16(n).map(v => v << 16 >> 16);
const u32 = n => { const l = u16(n), h = u16(n); return l.map((v, i) => (v | h[i] << 16) >>> 0); }, passos = n => { const a = Uint8Array.from(u8(n)); for (let i = 1; i < n; i++) a[i] += a[i - 1]; return a; };
const de = (a, c) => { const r = [0]; for (const v of a) r.push(r[r.length - 1] + v * c); return r; };
const D = +(process.env.D ?? 2);
const col = i16(NP), lin = i16(NP), vDe = de(u16(NP), 1), tDe = de(u16(NP), 3), vx = passos(NV), vy = passos(NV), tri = u16(NI);
const chaves = Array.from({ length: NK }, () => { const n = b.readUInt16LE(o); o += 2 + n; return b.toString("utf8", o - n, o); });
const fy0 = i16(NF), fy1 = i16(NF), fc = u8(NF), rgb = [u8(NF), u8(NF), u8(NF)], fk = u16(NF), rDe = de(u16(NF), 1), refs = u32(NR);
let ult = 0; for (let i = 0; i < NR; i++) refs[i] = ult += refs[i] & 1 ? -((refs[i] + 1) / 2) : refs[i] / 2;
const lc = i16(NL), ll = i16(NL), lt = u8(NL), lDe = de(u16(NL), 1), aDe = de([...u8(NL)], 1), lx = passos(NQ), ly = passos(NQ), longe = u8(Math.ceil(NQ / 8)), a0 = i16(NA), a1 = i16(NA);
if (o !== b.length) throw new Error("sobraram bytes");
const shapes = fy0.map((y0, i) => ({ y0, y1: fy1[i], c: fc[i], n: chaves[fk[i]], rgb: rgb.map(c => c[i] / 255), q: refs.slice(rDe[i], rDe[i + 1]) }));
// como em GlobeRenderer.buildMesh2: a forma mais alta primeiro, e uma peça que duas formas têm fica com a de cima
const pecas = act => { const visto = new Set(), out = []; for (let k = act.length - 1; k >= 0; k--) for (const p of act[k].q) if (!visto.has(p)) { visto.add(p); out.push([p, k]); } return out; };
const cantos = P => P.flatMap(([p, k]) => { const X = col[p] * G + O, Y = lin[p] * G + O, t = []; for (let i = tDe[p]; i < tDe[p + 1]; i++) { const v = vDe[p] + tri[i]; t.push(X + vx[v], Y + vy[v], k, 0); } return t; });
// como em Lines2 (Shapes2.kt)
const X = (l, i) => lc[l] * G + O + lx[i], Y = (l, i) => ll[l] * G + O + ly[i];
const passo = (l, i) => Math.hypot((lx[i] - lx[i - 1]) * Math.cos(Y(l, i) / 100 * Math.PI / 180), ly[i] - ly[i - 1]);
const comprimento = l => { let d = 0; for (let i = lDe[l] + 1; i < lDe[l + 1]; i++) d += passo(l, i); return d; };
const comecos = L => { // dashStarts: o tracejado continua na célula vizinha
  const ponta = (l, fim) => { const i = fim ? lDe[l + 1] - 1 : lDe[l]; return X(l, i) + "," + Y(l, i); }, em = {}, out = new Map();
  for (const l of L) { (em[ponta(l, false)] ??= []).push(l); (em[ponta(l, true)] ??= []).push(l); }
  const anda = (l, tras) => { let d = 0; while (!out.has(l)) { out.set(l, [d, tras]); d += comprimento(l); const p = ponta(l, !tras), n = em[p].length === 2 ? em[p].find(k => k !== l) : undefined; if (n === undefined) return; l = n; tras = ponta(l, false) !== p; } };
  for (const l of L) for (const fim of [false, true]) if (!out.has(l) && em[ponta(l, fim)].length !== 2) anda(l, fim);
  for (const l of L) if (!out.has(l)) anda(l, false);
  return out; };
const lados = (y, soLonge, dentro) => {
  const L = lc.map((_, l) => l).filter(l => { for (let s = aDe[l]; s < aDe[l + 1]; s++) if (y >= a0[s] && y <= a1[s]) return true; return false; });
  const T = comecos(L.filter(l => lt[l] === 2)), out = [];
  for (const l of L) { const w = dentro(l), t = T.get(l), tras = t?.[1], ini = t ? t[0] + (tras ? comprimento(l) : 0) : 0; let d = 0, a = -1, dA = 0;
    for (let i = lDe[l]; i < lDe[l + 1]; i++) { if (t && i > lDe[l]) d += passo(l, i);
      if (soLonge && !(longe[i >> 3] >> (i & 7) & 1)) continue;
      if (a >= 0) { const [p, q] = tras ? [i, a] : [a, i]; out.push(X(l, p), Y(l, p), X(l, q), Y(l, q), Math.round(tras ? ini - d : ini + dA), Math.round(tras ? ini - dA : ini + d), t ? 1 : 0, w); }
      a = i; dA = d; } }
  return out; };
// cores e grupos, como em AppModel.style, Groups.kt e innerLines (Mesh2.kt)
const tema = process.env.TEMA, pasta = dataPath.replace(/[^/]*$/, ""), ktDir = kt.replace(/[^/]*$/, "");
const J = tema ? JSON.parse(fs.readFileSync(pasta + "hist2.json")).u : {}, GR = tema ? JSON.parse(fs.readFileSync(pasta + "grupos.json")) : [];
const T = tema ? fs.readFileSync(ktDir + "Themes.kt", "utf8").split("\n    Theme(\n").find(t => t.includes(`"${tema}"`)) : "";
const LAND = [...(T.match(/land = cs\(([^)]*)\)/)?.[1] ?? "").matchAll(/0x..(\w{6})/g)].map(m => [0, 2, 4].map(i => parseInt(m[1].slice(i, i + 2), 16)));
const cor1 = n => { const m = T.match(new RegExp(`\\b${n} = c\\(0x(..)(\\w{6})\\)`)); return m ? [0, 2, 4].map(i => parseInt(m[2].slice(i, i + 2), 16)).concat(parseInt(m[1], 16)) : [0, 0, 0, 190]; };
const jhash = t => { let h = 0; for (let i = 0; i < t.length; i++) h = Math.imul(h, 31) + t.charCodeAt(i) | 0; return h; }, mod = (a, n) => (a % n + n) % n;
const terra = n => LAND[mod(jhash(n), LAND.length)], tom = (c, n) => { const k = (mod(jhash(n), 5) - 2) * .09; return c.map(v => Math.trunc(k >= 0 ? v + (255 - v) * k : v * (1 + k))); };
const em = (l, y) => !!l && l.some(([a, z]) => y >= a && y <= z), TOCA = (process.env.TOCA ?? "").split(";").filter(Boolean);
const nome = (s, y) => J[s.n.split("#")[0]]?.n.find(([a, z]) => y >= a && y <= z)?.[2];
const grupo = (s, y) => { const g = s.n.split("#")[1], n = nome(s, y); return g ? GR.findIndex(x => x.id === g) : GR.findIndex(x => x.t !== "vinculo" && n && (em(x.p[n], y) || em(x.m[n], y))); };
const cores = (act, y) => { const perto = [], longe2 = []; for (const s of act) { if (!tema) { const c = s.rgb.map(c => Math.round(c * 255)); perto.push(...c, 255); longe2.push(...c, 255); continue; }
  const n = nome(s, y) ?? s.n, i = grupo(s, y), g = GR[i]; const e = g ?? GR.find(x => x.t !== "vinculo" && x.n === n); let a = e ? LAND[e.k] : terra(n), l = a;
  if (g && !s.n.includes("#") && !em(g.p[n], y)) a = tom(a, n);
  if (TOCA.includes(n) || g && TOCA.includes(g.n)) a = l = cor1("pick");
  perto.push(...a.slice(0, 3), 255); longe2.push(...l.slice(0, 3), 255); } return [...perto, ...longe2]; };
const contem = (p, x, y) => { x -= col[p] * G + O; y -= lin[p] * G + O; if (x < 0 || y < 0 || x > G || y > G) return false; const v = vDe[p], s = (i, j) => (vx[j] - vx[i]) * (y - vy[i]) - (vy[j] - vy[i]) * (x - vx[i]);
  for (let i = tDe[p]; i < tDe[p + 1]; i += 3) { const [a, b, c] = [v + tri[i], v + tri[i + 1], v + tri[i + 2]], q = [s(a, b), s(b, c), s(c, a)]; if ((q.every(k => k >= 0) || q.every(k => k <= 0)) && q[0] + q[1] + q[2] !== 0) return true; } return false; };
const deDentro = (act, P, y) => { if (!tema) return () => 0; const g = act.map(s => grupo(s, y)), cel = {}; for (const [p, k] of P) (cel[col[p] + "," + lin[p]] ??= []).push([p, g[k]]);
  return l => { const C = cel[lc[l] + "," + ll[l]] ?? []; let m = -1, q; for (let i = lDe[l]; i < lDe[l + 1] - 1; i++) { const dx = X(l, i + 1) - X(l, i), dy = Y(l, i + 1) - Y(l, i), d = Math.hypot(dx, dy); if (d > m) { m = d; const a = (X(l, i) + X(l, i + 1)) / 2, b = (Y(l, i) + Y(l, i + 1)) / 2, u = -dy / d * 1.5, v = dx / d * 1.5; q = [a + u, b + v, a - u, b - v]; } }
    const at = (x, y) => C.find(([p]) => contem(p, x, y))?.[1] ?? -1, a = at(q[0], q[1]); return a >= 0 && a === at(q[2], q[3]) ? 1 : 0; }; };
const perto = r => { const t = Math.min(1, Math.max(0, (r / D - 480) / 340)); return t * t * (3 - 2 * t); };   // GlobeRenderer.closeness
const prep = performance.now() - t0;
const browser = await chromium.launch({ args: ["--use-gl=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"] });
const page = await browser.newPage({ viewport: { width: 900, height: 800 } });
await page.setContent("<body style='margin:0'><canvas id=c width=900 height=800></canvas></body>");
for (const spec of years) {
  const [ys, cam] = spec.split("@"), y = +ys, [clon, clat, raio] = cam ? cam.split(",").map(Number) : [15, 52, 1150];
  const act = shapes.filter(s => s.y0 <= y && y <= s.y1);
  const P = pecas(act), malha = { n: act.length, cor: cores(act, y), tri: cantos(P), lados: lados(y, raio < 1000, deDentro(act, P, y)), perto: tema ? perto(raio) : 1, linha: tema ? cor1("border").map(c => c / 255) : [0, 0, 0, .75], mar: tema ? cor1("sea0").map(c => c / 255) : [.67, .78, .9, 1] };
  const ms = await page.evaluate(([S, M, clon, clat, raio, D]) => {
    const gl = document.getElementById("c").getContext("webgl2", { alpha: false, antialias: true, stencil: true, preserveDrawingBuffer: true });
    const prog = (v, f) => { const p = gl.createProgram(); for (const [t, s] of [[gl.VERTEX_SHADER, v], [gl.FRAGMENT_SHADER, f]]) { const sh = gl.createShader(t); gl.shaderSource(sh, s); gl.compileShader(sh); if (!gl.getShaderParameter(sh, gl.COMPILE_STATUS)) throw gl.getShaderInfoLog(sh); gl.attachShader(p, sh); } gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw gl.getProgramInfoLog(p); return p; };
    const fp = prog(S.VF, S.FF), lp = prog(S.VL, S.FL);
    // câmera: centro 15E 52N
    const a = clon * Math.PI / 180, b = clat * Math.PI / 180;
    const ry = [Math.cos(a), 0, Math.sin(a), 0, 1, 0, -Math.sin(a), 0, Math.cos(a)];
    const rx = [1, 0, 0, 0, Math.cos(b), Math.sin(b), 0, -Math.sin(b), Math.cos(b)];
    const mul = (A, B) => { const C = new Array(9).fill(0); for (let c = 0; c < 3; c++) for (let r = 0; r < 3; r++) for (let k = 0; k < 3; k++) C[c * 3 + r] += A[k * 3 + r] * B[c * 3 + k]; return C; };
    const rot = new Float32Array(mul(rx, ry));
    const set = p => { gl.useProgram(p); gl.uniformMatrix3fv(gl.getUniformLocation(p, "uRot"), false, rot); gl.uniform1f(gl.getUniformLocation(p, "uR"), raio); gl.uniform2f(gl.getUniformLocation(p, "uCenter"), 450, 400); gl.uniform2f(gl.getUniformLocation(p, "uViewport"), 900, 800); };
    const t0 = performance.now();
    gl.viewport(0, 0, 900, 800); gl.clearColor(...M.mar); gl.clear(gl.COLOR_BUFFER_BIT | gl.STENCIL_BUFFER_BIT);
    gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA);
    const buf = (d, T) => { const x = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, x); gl.bufferData(gl.ARRAY_BUFFER, new T(d), gl.STATIC_DRAW); };
    const at = (i, n, tipo, passo, desl, div) => { gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, n, tipo, false, passo, desl); gl.vertexAttribDivisor(i, div); };
    gl.bindTexture(gl.TEXTURE_2D, gl.createTexture());
    for (const f of [gl.TEXTURE_MIN_FILTER, gl.TEXTURE_MAG_FILTER]) gl.texParameteri(gl.TEXTURE_2D, f, gl.NEAREST);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA8, M.n, 2, 0, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array(M.cor));
    // os mesmos dois desenhos do app: cores (o estêncil deixa pintar cada ponto uma vez) e linhas
    gl.enable(gl.STENCIL_TEST); gl.stencilFunc(gl.NOTEQUAL, 128, 128); gl.stencilOp(gl.KEEP, gl.KEEP, gl.REPLACE);
    set(fp); gl.uniform1i(gl.getUniformLocation(fp, "uRows"), 1); gl.uniform1f(gl.getUniformLocation(fp, "uNear"), M.perto); buf(M.tri, Int16Array); at(0, 2, gl.SHORT, 8, 0, 0); at(1, 2, gl.UNSIGNED_SHORT, 8, 4, 0); gl.drawArrays(gl.TRIANGLES, 0, M.tri.length / 4);
    gl.disable(gl.STENCIL_TEST);
    set(lp); gl.uniform4f(gl.getUniformLocation(lp, "uColor"), ...M.linha); gl.uniform2f(gl.getUniformLocation(lp, "uInner"), .6 * M.perto, .7); gl.uniform2f(gl.getUniformLocation(lp, "uWidths"), .6 * D, .6 * 1.3 * D); gl.uniform1f(gl.getUniformLocation(lp, "uDash"), 4 * D);
    buf([0, -1, 0, 1, 1, -1, 1, 1], Float32Array); at(2, 1, gl.FLOAT, 8, 0, 0); at(3, 1, gl.FLOAT, 8, 4, 0);
    buf(M.lados, Int16Array); at(0, 4, gl.SHORT, 16, 0, 1); at(1, 4, gl.SHORT, 16, 8, 1);
    gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, 4, M.lados.length / 8);
    gl.finish();
    return performance.now() - t0;
  }, [S, malha, clon, clat, raio, D]);
  await page.screenshot({ path: `${outDir}/webgl-${spec.replace(/[^\w.-]+/g, "_")}.png` });
  console.log(spec, "formas", act.length, "desenho(ms, swiftshader)", ms.toFixed(0));
}
console.log("preparo (triangulação)", prep.toFixed(0), "ms; formas", shapes.length);
await browser.close();
