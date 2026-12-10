// Packs the geometry assets for the APK (last step of build-android-assets.mjs; also runs alone: node pack-assets.mjs PASTA).
// Same data, smaller files: coordinates on the unit sphere as 16-bit integers (v * 32767, ~200 m), every stream given as
// differences from the previous value and split in a plane of low bytes and a plane of high bytes, which deflate (the APK's
// zip) packs far better. Readers: Pack.kt in the app. Files already packed are left as they are.
//   globe.bin   GLB1 -> GLB2     hist/s*.bin  SEG1 -> SEG2     hist/f*.bin  FIL2 -> FIL3
import fs from "fs";

const q16 = (v) => Math.max(-32767, Math.min(32767, Math.round(v * 32767)));
/** int16 stream of differences (wrapping at 16 bits), as low bytes then high bytes */
function planes16(vals) {
  const n = vals.length, b = Buffer.alloc(n * 2);
  let prev = 0;
  for (let i = 0; i < n; i++) { const d = (vals[i] - prev) & 0xffff; prev = vals[i]; b[i] = d & 0xff; b[n + i] = d >> 8; }
  return b;
}
/** same, values given already as the numbers to store (no difference taken) */
function planesRaw16(vals) {
  const n = vals.length, b = Buffer.alloc(n * 2);
  for (let i = 0; i < n; i++) { const d = vals[i] & 0xffff; b[i] = d & 0xff; b[n + i] = d >> 8; }
  return b;
}
function planesRaw32(vals) {
  const n = vals.length, b = Buffer.alloc(n * 4);
  for (let i = 0; i < n; i++) { const d = vals[i] >>> 0; b[i] = d & 0xff; b[n + i] = (d >>> 8) & 0xff; b[2 * n + i] = (d >>> 16) & 0xff; b[3 * n + i] = d >>> 24; }
  return b;
}
/** triangle indices as "steps back from the newest vertex so far + 1": 0 = a new vertex, small numbers = one just used */
function idxCodes(idx, from, to, out) {
  let hw = -1;
  for (let t = from; t < to; t++) { const v = idx[t]; out.push(hw + 1 - v); if (v > hw) hw = v; }
}
/** segments (ax ay az bx by bz as floats on the unit sphere, then piece a, piece b) -> 8 planes */
function packSegs(buf, off, ns) {
  const ax = [], ay = [], az = [], dx = [], dy = [], dz = [], pa = [], pb = [];
  for (let s = 0; s < ns; s++) {
    const o = off + s * 28;
    const a = [0, 1, 2].map((k) => q16(buf.readFloatLE(o + k * 4))), b = [0, 1, 2].map((k) => q16(buf.readFloatLE(o + 12 + k * 4)));
    ax.push(a[0]); ay.push(a[1]); az.push(a[2]); dx.push(b[0] - a[0]); dy.push(b[1] - a[1]); dz.push(b[2] - a[2]);
    pa.push(buf.readUInt16LE(o + 24)); pb.push(buf.readUInt16LE(o + 26));
  }
  return Buffer.concat([planes16(ax), planes16(ay), planes16(az), planesRaw16(dx), planesRaw16(dy), planesRaw16(dz), planes16(pa), planes16(pb)]);
}
const head = (magic, ...n) => { const h = Buffer.alloc(4 + 4 * n.length); h.write(magic, 0); n.forEach((v, i) => h.writeUInt32LE(v, 4 + 4 * i)); return h; };

export function packGlobe(file) {
  const b = fs.readFileSync(file);
  if (b.toString("latin1", 0, 4) !== "GLB1") return false;
  const nv = b.readUInt32LE(4), ni = b.readUInt32LE(8), ns = b.readUInt32LE(12);
  let o = 16;
  const x = [], y = [], z = [], pid = [], idx = [];
  for (let i = 0; i < nv; i++) { x.push(q16(b.readFloatLE(o))); y.push(q16(b.readFloatLE(o + 4))); z.push(q16(b.readFloatLE(o + 8))); o += 12; }
  for (let i = 0; i < nv; i++) { pid.push(b.readUInt16LE(o)); o += 2; }
  if (nv % 2) o += 2;
  for (let i = 0; i < ni; i++) { idx.push(b.readUInt32LE(o)); o += 4; }
  const codes = []; idxCodes(idx, 0, ni, codes);
  fs.writeFileSync(file, Buffer.concat([head("GLB2", nv, ni, ns), planes16(x), planes16(y), planes16(z), planes16(pid), planesRaw32(codes), packSegs(b, o, ns)]));
  return true;
}

export function packSegFile(file) {
  const b = fs.readFileSync(file);
  if (b.toString("latin1", 0, 4) !== "SEG1") return false;
  const ns = b.readUInt32LE(4);
  fs.writeFileSync(file, Buffer.concat([head("SEG2", ns), packSegs(b, 8, ns)]));
  return true;
}

export function packFill(file) {
  const b = fs.readFileSync(file);
  if (b.toString("latin1", 0, 4) !== "FIL2") return false;
  const nv = b.readUInt32LE(4), ni = b.readUInt32LE(8), nc = b.readUInt32LE(12);
  const table = b.subarray(16, 16 + nc * 16);
  let o = 16 + nc * 16;
  const lon = [], lat = [], idx = [];
  for (let i = 0; i < nv; i++) { lon.push(b.readInt16LE(o)); lat.push(b.readInt16LE(o + 2)); o += 4; }
  for (let i = 0; i < ni; i++) { idx.push(b.readUInt16LE(o)); o += 2; }
  // indices start again at 0 in each chunk (chunks are in order and cover every index)
  const codes = [];
  let t = 0;
  for (let c = 0; c < nc; c++) {
    const ib = table.readUInt32LE(c * 16 + 8), n = table.readUInt32LE(c * 16 + 12);
    if (ib !== t) throw new Error(file + ": chunks out of order");
    idxCodes(idx, ib, ib + n, codes); t = ib + n;
  }
  if (t !== ni) throw new Error(file + ": chunks do not cover the indices");
  fs.writeFileSync(file, Buffer.concat([head("FIL3", nv, ni, nc), table, planes16(lon), planes16(lat), planesRaw16(codes)]));
  return true;
}

export function packAll(out) {
  let n = 0;
  if (fs.existsSync(`${out}/globe.bin`) && packGlobe(`${out}/globe.bin`)) n++;
  for (const f of fs.readdirSync(`${out}/hist`)) {
    if (/^s.*\.bin$/.test(f) && packSegFile(`${out}/hist/${f}`)) n++;
    if (/^f.*\.bin$/.test(f) && packFill(`${out}/hist/${f}`)) n++;
  }
  console.log("pack-assets:", n, "files packed");
}

if (process.argv[1] && process.argv[1].endsWith("pack-assets.mjs")) packAll(process.argv[2] || "../android/app/src/main/assets");
