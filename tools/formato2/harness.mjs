// Harness WebGL2 do piloto: extrai os shaders de GlobeRenderer.kt e desenha eu-merged.json.
import fs from "node:fs";
import earcut from "/home/user/work/node_modules/earcut/src/earcut.js";
import { createRequire } from "node:module";
const require = createRequire(import.meta.url);
const { chromium } = require("playwright");
const [dataPath, kt, outDir, ...years] = process.argv.slice(2);
const src = fs.readFileSync(kt, "utf8");
const grab = n => src.match(new RegExp(`const val ${n} = (?:"#version 300 es\\\\n" \\+ PROJ \\+ )?"""([\\s\\S]*?)"""`))[1];
const PROJ = grab("PROJ");
const head = "#version 300 es\n";
const S = { VF: head + PROJ + grab("VS_FILL"), FF: grab("FS_FILL"), VL: head + PROJ + grab("VS_LINE"), FL: grab("FS_LINE") };
const data = JSON.parse(fs.readFileSync(dataPath));
const t0 = performance.now();
const xyz = ([lo, la]) => { const a = lo / 100 * Math.PI / 180, b = la / 100 * Math.PI / 180; return [Math.cos(b) * Math.sin(a), Math.sin(b), Math.cos(b) * Math.cos(a)]; };
// subdivide triângulos grandes (graus*100) para seguir a esfera
const tri = (a, b, c, out, d = 0) => {
  const L = (u, v) => Math.hypot(u[0] - v[0], u[1] - v[1]); const e = [L(a, b), L(b, c), L(c, a)]; const m = Math.max(...e);
  if (m > 300 && d < 12) { const mid = (u, v) => [(u[0] + v[0]) / 2, (u[1] + v[1]) / 2];
    if (m === e[0]) { const x = mid(a, b); tri(a, x, c, out, d + 1); tri(x, b, c, out, d + 1); }
    else if (m === e[1]) { const x = mid(b, c); tri(a, b, x, out, d + 1); tri(a, x, c, out, d + 1); }
    else { const x = mid(c, a); tri(a, b, x, out, d + 1); tri(x, b, c, out, d + 1); } return; }
  out.push(...a, ...b, ...c);
};
const shapes = data.map(s => {
  const fill = [], line = [];
  for (const poly of s.p) {
    const flat = [], holes = [];
    poly.forEach((r, k) => { if (k) holes.push(flat.length / 2); r.slice(0, -1).forEach(p => flat.push(...p));
      for (let i = 0; i + 1 < r.length; i++) { const A = xyz(r[i]), B = xyz(r[i + 1]);
        for (const [end, side] of [[0, -1], [0, 1], [1, 1], [0, -1], [1, 1], [1, -1]]) line.push(...A, ...B, end, side, 0, 0); } });
    const idx = earcut(flat, holes.length ? holes : null, 2);
    for (let i = 0; i < idx.length; i += 3) tri(...[0, 1, 2].map(j => [flat[idx[i + j] * 2], flat[idx[i + j] * 2 + 1]]), fill);
  }
  return { y0: s.y0, y1: s.y1, c: s.c, n: s.n, fill, line };
});
const prep = performance.now() - t0;
const browser = await chromium.launch({ args: ["--use-gl=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"] });
const page = await browser.newPage({ viewport: { width: 900, height: 800 } });
await page.setContent("<body style='margin:0'><canvas id=c width=900 height=800></canvas></body>");
for (const y of years.map(Number)) {
  const act = shapes.filter(s => s.y0 <= y && y <= s.y1);
  const ms = await page.evaluate(([S, act]) => {
    const gl = document.getElementById("c").getContext("webgl2", { antialias: true, preserveDrawingBuffer: true });
    const prog = (v, f) => { const p = gl.createProgram(); for (const [t, s] of [[gl.VERTEX_SHADER, v], [gl.FRAGMENT_SHADER, f]]) { const sh = gl.createShader(t); gl.shaderSource(sh, s); gl.compileShader(sh); if (!gl.getShaderParameter(sh, gl.COMPILE_STATUS)) throw gl.getShaderInfoLog(sh); gl.attachShader(p, sh); } gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw gl.getProgramInfoLog(p); return p; };
    const fp = prog(S.VF, S.FF), lp = prog(S.VL, S.FL);
    // câmera: centro 15E 52N
    const a = 15 * Math.PI / 180, b = 52 * Math.PI / 180;
    const ry = [Math.cos(a), 0, Math.sin(a), 0, 1, 0, -Math.sin(a), 0, Math.cos(a)];
    const rx = [1, 0, 0, 0, Math.cos(b), Math.sin(b), 0, -Math.sin(b), Math.cos(b)];
    const mul = (A, B) => { const C = new Array(9).fill(0); for (let c = 0; c < 3; c++) for (let r = 0; r < 3; r++) for (let k = 0; k < 3; k++) C[c * 3 + r] += A[k * 3 + r] * B[c * 3 + k]; return C; };
    const rot = new Float32Array(mul(rx, ry));
    const set = p => { gl.useProgram(p); gl.uniformMatrix3fv(gl.getUniformLocation(p, "uRot"), false, rot); gl.uniform1f(gl.getUniformLocation(p, "uR"), 1150); gl.uniform2f(gl.getUniformLocation(p, "uCenter"), 450, 400); gl.uniform2f(gl.getUniformLocation(p, "uViewport"), 900, 800); };
    const t0 = performance.now();
    gl.viewport(0, 0, 900, 800); gl.clearColor(.67, .78, .9, 1); gl.clear(gl.COLOR_BUFFER_BIT);
    gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA);
    const col = (n, c) => { let h = 0; for (const ch of n) h = (h * 31 + ch.charCodeAt(0)) >>> 0; const base = [(h & 255) / 255 * .6 + .3, ((h >> 8) & 255) / 255 * .6 + .3, ((h >> 16) & 255) / 255 * .6 + .3]; return c === 2 ? [...base, 1] : [...base.map(v => v * .5 + .5), 1]; };
    const buf = d => { const x = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, x); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(d), gl.STATIC_DRAW); return x; };
    for (const s of act) {
      set(fp); gl.uniform4fv(gl.getUniformLocation(fp, "uColor"), col(s.n, s.c));
      buf(s.fill); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 8, 0);
      for (let i = 1; i < 5; i++) gl.disableVertexAttribArray(i);
      gl.drawArrays(gl.TRIANGLES, 0, s.fill.length / 2);
      set(lp); buf(s.line);
      const at = [[0, 3, 0], [1, 3, 12], [2, 1, 24], [3, 1, 28], [4, 2, 32]];
      for (const [i, n, o] of at) { gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, n, gl.FLOAT, false, 40, o); }
      gl.uniform4fv(gl.getUniformLocation(lp, "uColor"), s.c === 2 ? [0, 0, 0, .75] : [.25, .25, .25, .8]);
      gl.uniform1f(gl.getUniformLocation(lp, "uWidth"), 1.4);
      gl.uniform1f(gl.getUniformLocation(lp, "uDash"), s.c === 2 ? 0 : 4);
      gl.uniform1i(gl.getUniformLocation(lp, "uAlways"), 1);
      gl.uniform1i(gl.getUniformLocation(lp, "uSoft"), 0);
      gl.drawArrays(gl.TRIANGLES, 0, s.line.length / 10);
    }
    gl.finish();
    return performance.now() - t0;
  }, [S, act]);
  await page.screenshot({ path: `${outDir}/webgl-${y}.png` });
  console.log(y, "formas", act.length, "desenho(ms, swiftshader)", ms.toFixed(0));
}
console.log("preparo (triangulação)", prep.toFixed(0), "ms; formas", shapes.length);
await browser.close();
