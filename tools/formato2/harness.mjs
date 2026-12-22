// Harness WebGL2 do piloto: extrai os shaders de GlobeRenderer.kt e desenha o hist2.bin (PDM4, pack-linhas.mjs).
// node harness.mjs hist2.bin GlobeRenderer.kt PASTA ANO[@lon,lat,raio] ...   (raio em pixels; D = densidade da tela, 2.75 no Xiaomi)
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
const lados = (y, soLonge) => {
  const L = lc.map((_, l) => l).filter(l => { for (let s = aDe[l]; s < aDe[l + 1]; s++) if (y >= a0[s] && y <= a1[s]) return true; return false; });
  const T = comecos(L.filter(l => lt[l] === 2)), out = [];
  for (const l of L) { const t = T.get(l), tras = t?.[1], ini = t ? t[0] + (tras ? comprimento(l) : 0) : 0; let d = 0, a = -1, dA = 0;
    for (let i = lDe[l]; i < lDe[l + 1]; i++) { if (t && i > lDe[l]) d += passo(l, i);
      if (soLonge && !(longe[i >> 3] >> (i & 7) & 1)) continue;
      if (a >= 0) { const [p, q] = tras ? [i, a] : [a, i]; out.push(X(l, p), Y(l, p), X(l, q), Y(l, q), Math.round(tras ? ini - d : ini + dA), Math.round(tras ? ini - dA : ini + d), t ? 1 : 0, 0); }
      a = i; dA = d; } }
  return out; };
const prep = performance.now() - t0;
const browser = await chromium.launch({ args: ["--use-gl=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"] });
const page = await browser.newPage({ viewport: { width: 900, height: 800 } });
await page.setContent("<body style='margin:0'><canvas id=c width=900 height=800></canvas></body>");
for (const spec of years) {
  const [ys, cam] = spec.split("@"), y = +ys, [clon, clat, raio] = cam ? cam.split(",").map(Number) : [15, 52, 1150];
  const act = shapes.filter(s => s.y0 <= y && y <= s.y1);
  const malha = { n: act.length, cor: act.flatMap(s => [...s.rgb.map(c => Math.round(c * 255)), 255]), tri: cantos(pecas(act)), lados: lados(y, raio < 1000) };
  const ms = await page.evaluate(([S, M, clon, clat, raio, D]) => {
    const gl = document.getElementById("c").getContext("webgl2", { antialias: true, stencil: true, preserveDrawingBuffer: true });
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
    gl.viewport(0, 0, 900, 800); gl.clearColor(.67, .78, .9, 1); gl.clear(gl.COLOR_BUFFER_BIT | gl.STENCIL_BUFFER_BIT);
    gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA);
    const buf = (d, T) => { const x = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, x); gl.bufferData(gl.ARRAY_BUFFER, new T(d), gl.STATIC_DRAW); };
    const at = (i, n, tipo, passo, desl, div) => { gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, n, tipo, false, passo, desl); gl.vertexAttribDivisor(i, div); };
    gl.bindTexture(gl.TEXTURE_2D, gl.createTexture());
    for (const f of [gl.TEXTURE_MIN_FILTER, gl.TEXTURE_MAG_FILTER]) gl.texParameteri(gl.TEXTURE_2D, f, gl.NEAREST);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA8, M.n, 1, 0, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array(M.cor));
    // os mesmos dois desenhos do app: cores (o estêncil deixa pintar cada ponto uma vez) e linhas
    gl.enable(gl.STENCIL_TEST); gl.stencilFunc(gl.NOTEQUAL, 128, 128); gl.stencilOp(gl.KEEP, gl.KEEP, gl.REPLACE);
    set(fp); buf(M.tri, Int16Array); at(0, 2, gl.SHORT, 8, 0, 0); at(1, 2, gl.UNSIGNED_SHORT, 8, 4, 0); gl.drawArrays(gl.TRIANGLES, 0, M.tri.length / 4);
    gl.disable(gl.STENCIL_TEST);
    set(lp); gl.uniform4f(gl.getUniformLocation(lp, "uColor"), 0, 0, 0, .75); gl.uniform2f(gl.getUniformLocation(lp, "uWidths"), .6 * D, .6 * 1.3 * D); gl.uniform1f(gl.getUniformLocation(lp, "uDash"), 4 * D);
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
