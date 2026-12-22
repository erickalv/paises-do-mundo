// Harness WebGL2 do piloto: extrai os shaders de GlobeRenderer.kt e desenha o hist2.bin (PDMU, pack-tri.mjs).
// node harness.mjs hist2.bin GlobeRenderer.kt PASTA ANO[@lon,lat,raio] ...   (raio em pixels; D = densidade da tela, 2.75 no Xiaomi)
import fs from "node:fs";
import { createRequire } from "node:module";
const require = createRequire(import.meta.url);
const { chromium } = require("playwright");
const [dataPath, kt, outDir, ...years] = process.argv.slice(2);
const src = fs.readFileSync(kt, "utf8");
const grab = n => src.match(new RegExp(`const val ${n} = (?:"#version 300 es\\\\n" \\+ PROJ \\+ )?"""([\\s\\S]*?)"""`))[1];
const PROJ = grab("PROJ");
const head = "#version 300 es\n";
const S = { VF: head + PROJ + grab("VS_FILL"), FF: grab("FS_FILL"), VL: head + PROJ + grab("VS_LINE"), FL: grab("FS_LINE") };
const t0 = performance.now();
const b = fs.readFileSync(dataPath); let o = 8; if (b.toString("latin1", 0, 4) !== "PDMU") throw new Error("esperava PDMU");
const xyz = (lo, la) => { const a = lo / 100 * Math.PI / 180, c = la / 100 * Math.PI / 180; return [Math.cos(c) * Math.sin(a), Math.sin(c), Math.cos(c) * Math.cos(a)]; };
const u32 = () => { o += 4; return b.readUInt32BE(o - 4); }, i16 = () => { o += 2; return b.readInt16BE(o - 2); }, u8 = () => b[o++];
const shorts = () => Array.from({ length: u32() * 2 }, i16);
const D = +(process.env.D ?? 2);
const quads = (v) => { const out = []; let run = 0; for (let i = 0; i < v.length; i += 4) { if (i && (v[i] !== v[i - 2] || v[i + 1] !== v[i - 1])) run = 0;
  const de = Math.round(run), ate = Math.round(run += Math.hypot((v[i + 2] - v[i]) * Math.cos(v[i + 1] / 100 * Math.PI / 180), v[i + 3] - v[i + 1])); const A = xyz(v[i], v[i + 1]), B = xyz(v[i + 2], v[i + 3]);
  for (const [end, side] of [[0, -1], [0, 1], [1, 1], [0, -1], [1, 1], [1, -1]]) out.push(...A, ...B, end, side, de, ate); } return out; };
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
  const act = shapes.filter(s => s.y0 <= y && y <= s.y1).map(s => ({ rgb: s.rgb, fill: s.f, line: quads(s.a), solta: quads(s.l) }));
  const ms = await page.evaluate(([S, act, clon, clat, raio, D]) => {
    const gl = document.getElementById("c").getContext("webgl2", { antialias: true, preserveDrawingBuffer: true });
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
    gl.viewport(0, 0, 900, 800); gl.clearColor(.67, .78, .9, 1); gl.clear(gl.COLOR_BUFFER_BIT);
    gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA);
    const buf = d => { const x = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, x); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(d), gl.STATIC_DRAW); return x; };
    for (const s of act) {
      set(fp); gl.uniform4fv(gl.getUniformLocation(fp, "uColor"), [...s.rgb, 1]);
      buf(s.fill); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 8, 0);
      for (let i = 1; i < 5; i++) gl.disableVertexAttribArray(i);
      gl.drawArrays(gl.TRIANGLES, 0, s.fill.length / 2);
      for (const [seg, w, modo, traco, cor] of [[s.line, .6 * D, 1, 0], [s.solta, 1.6 * D, 1, 0, s.rgb], [s.solta, .6 * 1.3 * D, 2, 4 * D]]) {
        if (!seg.length) continue;
        set(lp); buf(seg);
        for (const [i, n, o] of [[0, 3, 0], [1, 3, 12], [2, 1, 24], [3, 1, 28], [4, 2, 32]]) { gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, n, gl.FLOAT, false, 40, o); }
        gl.uniform4f(gl.getUniformLocation(lp, "uColor"), ...(cor ? [...cor, 1] : [0, 0, 0, .75]));
        gl.uniform1f(gl.getUniformLocation(lp, "uWidth"), w); gl.uniform1f(gl.getUniformLocation(lp, "uDash"), traco);
        gl.uniform1i(gl.getUniformLocation(lp, "uAlways"), modo); gl.uniform1i(gl.getUniformLocation(lp, "uSoft"), 0);
        gl.drawArrays(gl.TRIANGLES, 0, seg.length / 10);
      }
    }
    gl.finish();
    return performance.now() - t0;
  }, [S, act, clon, clat, raio, D]);
  await page.screenshot({ path: `${outDir}/webgl-${spec.replace(/[^\w.-]+/g, "_")}.png` });
  console.log(spec, "formas", act.length, "desenho(ms, swiftshader)", ms.toFixed(0));
}
console.log("preparo (triangulação)", prep.toFixed(0), "ms; formas", shapes.length);
await browser.close();
