// Harness WebGL2 do piloto: extrai os shaders de GlobeRenderer.kt e desenha o hist2.bin (PDMU, pack-tri.mjs).
// node harness.mjs hist2.bin GlobeRenderer.kt PASTA ANO[@lon,lat,raio] ...   (raio em pixels; D = densidade da tela, 2.75 no Xiaomi)
import fs from "node:fs";
import { createRequire } from "node:module";
const require = createRequire(import.meta.url);
const { chromium } = require("playwright");
const [dataPath, kt, outDir, ...years] = process.argv.slice(2);
const src = fs.readFileSync(kt, "utf8");
const grab = n => src.match(new RegExp(`const val ${n} = (?:"#version 300 es\\\\n" \\+ PROJ \\+ (?:SHAPE2 \\+ )?)?"""([\\s\\S]*?)"""`))[1];
const PROJ = grab("PROJ");
const head = "#version 300 es\n";
const SH = grab("SHAPE2"), S = { VF: head + PROJ + SH + grab("VS_FILL2"), FF: grab("FS_FILL2"), VL: head + PROJ + SH + grab("VS_LINE2"), FL: grab("FS_LINE2") };
const t0 = performance.now();
const b = fs.readFileSync(dataPath); let o = 8; if (b.toString("latin1", 0, 4) !== "PDMU") throw new Error("esperava PDMU");
const u32 = () => { o += 4; return b.readUInt32BE(o - 4); }, i16 = () => { o += 2; return b.readInt16BE(o - 2); }, u8 = () => b[o++];
const shorts = () => Array.from({ length: u32() * 2 }, i16);
const D = +(process.env.D ?? 2);
// lados: pontas, distância percorrida (só no tracejado), forma e tipo, como em buildMesh2
const lados = (v, k, tipo) => { const out = []; let run = 0; for (let i = 0; i < v.length; i += 4) { if (i && (v[i] !== v[i - 2] || v[i + 1] !== v[i - 1])) run = 0;
  const de = Math.round(run), ate = Math.round(run += Math.hypot((v[i + 2] - v[i]) * Math.cos(v[i + 1] / 100 * Math.PI / 180), v[i + 3] - v[i + 1]));
  out.push(v[i], v[i + 1], v[i + 2], v[i + 3], tipo === 2 ? de : 0, tipo === 2 ? ate : 0, k, tipo); } return out; };
const shapes = Array.from({ length: b.readUInt32BE(4) }, () => {
  const y0 = i16(), y1 = i16(), c = u8(), rgb = [u8() / 255, u8() / 255, u8() / 255], ln = b.readUInt16BE(o); o += 2; const n = b.toString("utf8", o, o + ln); o += ln;
  const f = shorts(), a = shorts(), l = shorts(); return { y0, y1, c, rgb, n, f, a, l };
});
if (o !== b.length) throw new Error("sobraram bytes");
const prep = performance.now() - t0;
const browser = await chromium.launch({ args: ["--use-gl=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"] });
const page = await browser.newPage({ viewport: { width: 900, height: 800 } });
await page.setContent("<body style='margin:0'><canvas id=c width=900 height=800></canvas></body>");
for (const spec of years) {
  const [ys, cam] = spec.split("@"), y = +ys, [clon, clat, raio] = cam ? cam.split(",").map(Number) : [15, 52, 1150];
  const act = shapes.filter(s => s.y0 <= y && y <= s.y1);
  const malha = { n: act.length, cor: act.flatMap(s => [...s.rgb.map(c => Math.round(c * 255)), 255]), tri: act.flatMap((s, k) => { const t = []; for (let i = 0; i < s.f.length; i += 2) t.push(s.f[i], s.f[i + 1], k, 0); return t; }),
    lados: act.flatMap((s, k) => [...lados(s.a, k, 0), ...lados(s.l, k, 1), ...lados(s.l, k, 2)]) };
  const ms = await page.evaluate(([S, M, clon, clat, raio, D]) => {
    const gl = document.getElementById("c").getContext("webgl2", { antialias: true, depth: true, preserveDrawingBuffer: true });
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
    gl.depthMask(true); gl.viewport(0, 0, 900, 800); gl.clearColor(.67, .78, .9, 1); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA);
    const buf = (d, T) => { const x = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, x); gl.bufferData(gl.ARRAY_BUFFER, new T(d), gl.STATIC_DRAW); };
    const at = (i, n, tipo, passo, desl, div) => { gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, n, tipo, false, passo, desl); gl.vertexAttribDivisor(i, div); };
    gl.bindTexture(gl.TEXTURE_2D, gl.createTexture());
    for (const f of [gl.TEXTURE_MIN_FILTER, gl.TEXTURE_MAG_FILTER]) gl.texParameteri(gl.TEXTURE_2D, f, gl.NEAREST);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA8, M.n, 1, 0, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array(M.cor));
    gl.enable(gl.DEPTH_TEST);
    // os mesmos três desenhos do app: profundidade, cores, linhas
    set(fp); gl.uniform1f(gl.getUniformLocation(fp, "uCount"), M.n);
    buf(M.tri, Int16Array); at(0, 2, gl.SHORT, 8, 0, 0); at(1, 1, gl.SHORT, 8, 4, 0);
    gl.uniform1f(gl.getUniformLocation(fp, "uStep"), 0); gl.colorMask(false, false, false, false); gl.depthFunc(gl.LESS); gl.drawArrays(gl.TRIANGLES, 0, M.tri.length / 4);
    gl.colorMask(true, true, true, true); gl.uniform1f(gl.getUniformLocation(fp, "uStep"), .5); gl.drawArrays(gl.TRIANGLES, 0, M.tri.length / 4);
    gl.depthMask(false); gl.depthFunc(gl.LEQUAL);
    set(lp); gl.uniform1f(gl.getUniformLocation(lp, "uCount"), M.n);
    gl.uniform4f(gl.getUniformLocation(lp, "uColor"), 0, 0, 0, .75); gl.uniform3f(gl.getUniformLocation(lp, "uWidths"), .6 * D, 1.6 * D, .6 * 1.3 * D); gl.uniform1f(gl.getUniformLocation(lp, "uDash"), 4 * D);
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
