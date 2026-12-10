package br.erick.paises

import java.nio.ByteBuffer
import java.nio.ByteOrder

/**
 * Readers of the packed geometry assets (tools/pack-assets.mjs): coordinates on the unit sphere as 16-bit integers
 * (v * 32767), each stream stored as differences in a plane of low bytes and a plane of high bytes.
 * The older unpacked forms (GLB1, SEG1, FIL2) are still read, so a build made without the packing step works too.
 */
object Pack {
    /** Border segments, 8 shorts each: A xyz, B xyz (unit sphere, x32767), piece a, piece b (unsigned). */
    class Segs(val n: Int, val data: ShortArray)

    class Globe(val nv: Int, val ni: Int, val pos: ShortArray, val piece: ShortArray, val idx: IntArray, val segs: Segs)

    class Fill(val nv: Int, val ni: Int, val chunks: IntArray, val lonLat: ShortArray, val idx: ShortArray)

    private fun magic(b: ByteArray) = String(b, 0, 4, Charsets.ISO_8859_1)
    private fun le(b: ByteArray) = ByteBuffer.wrap(b).order(ByteOrder.LITTLE_ENDIAN)
    fun q16(v: Float): Short = Math.round(v.toDouble() * 32767.0).toInt().coerceIn(-32767, 32767).toShort()

    /** n values from two byte planes at [off] into out[outOff + i * stride]; [delta]: running sum (wrapping at 16 bits) */
    private fun planes16(b: ByteArray, off: Int, n: Int, delta: Boolean, out: ShortArray, outOff: Int = 0, stride: Int = 1) {
        var acc = 0
        for (i in 0 until n) {
            val v = (b[off + i].toInt() and 0xFF) or ((b[off + n + i].toInt() and 0xFF) shl 8)
            acc = if (delta) (acc + v) and 0xFFFF else v
            out[outOff + i * stride] = acc.toShort()
        }
    }

    /** segments of a SEG2 body at [off] */
    private fun segs2(b: ByteArray, off: Int, n: Int): Segs {
        val s = ShortArray(n * 8)
        var o = off
        for (k in 0 until 3) { planes16(b, o, n, true, s, k, 8); o += 2 * n }
        val d = ShortArray(n * 3)
        for (k in 0 until 3) { planes16(b, o, n, false, d, k, 3); o += 2 * n }
        for (i in 0 until n) for (k in 0 until 3) s[i * 8 + 3 + k] = (s[i * 8 + k] + d[i * 3 + k]).toShort()
        planes16(b, o, n, true, s, 6, 8); o += 2 * n
        planes16(b, o, n, true, s, 7, 8)
        return Segs(n, s)
    }

    /** segments of the older form: 6 floats and 2 unsigned shorts each */
    private fun segs1(bb: ByteBuffer, off: Int, n: Int): Segs {
        val s = ShortArray(n * 8)
        for (i in 0 until n) {
            val o = off + i * 28
            for (k in 0 until 6) s[i * 8 + k] = q16(bb.getFloat(o + k * 4))
            s[i * 8 + 6] = bb.getShort(o + 24); s[i * 8 + 7] = bb.getShort(o + 26)
        }
        return Segs(n, s)
    }

    /** triangle indices from "newest vertex so far + 1 − index" codes (32-bit: wraps like the encoder) */
    private inline fun decodeIdx(n: Int, code: (Int) -> Int, put: (Int, Int) -> Unit) {
        var hw = -1
        for (t in 0 until n) { val v = hw + 1 - code(t); put(t, v); if (v > hw) hw = v }
    }
    private inline fun decodeIdx16(n: Int, code: (Int) -> Int, put: (Int, Int) -> Unit) {
        var hw = -1
        for (t in 0 until n) { val v = (hw + 1 - code(t)) and 0xFFFF; put(t, v); if (v > hw) hw = v }
    }

    fun segs(b: ByteArray): Segs {
        val bb = le(b)
        val n = bb.getInt(4)
        return if (magic(b) == "SEG2") segs2(b, 8, n) else segs1(bb, 8, n)
    }

    fun globe(b: ByteArray): Globe {
        val bb = le(b)
        val nv = bb.getInt(4); val ni = bb.getInt(8); val ns = bb.getInt(12)
        val pos = ShortArray(nv * 3); val piece = ShortArray(nv); val idx = IntArray(ni)
        if (magic(b) == "GLB2") {
            var o = 16
            for (k in 0 until 3) { planes16(b, o, nv, true, pos, k, 3); o += 2 * nv }
            planes16(b, o, nv, true, piece); o += 2 * nv
            val p = o
            decodeIdx(ni, { t -> (b[p + t].toInt() and 0xFF) or ((b[p + ni + t].toInt() and 0xFF) shl 8) or
                ((b[p + 2 * ni + t].toInt() and 0xFF) shl 16) or ((b[p + 3 * ni + t].toInt() and 0xFF) shl 24) }) { t, v -> idx[t] = v }
            o += 4 * ni
            return Globe(nv, ni, pos, piece, idx, segs2(b, o, ns))
        }
        var o = 16
        for (i in 0 until nv * 3) { pos[i] = q16(bb.getFloat(o)); o += 4 }
        for (i in 0 until nv) { piece[i] = bb.getShort(o); o += 2 }
        if (nv % 2 == 1) o += 2
        for (i in 0 until ni) { idx[i] = bb.getInt(o); o += 4 }
        return Globe(nv, ni, pos, piece, idx, segs1(bb, o, ns))
    }

    /** fill shapes of an old map; chunks = unit, first vertex, first index, index count of each chunk */
    fun fill(b: ByteArray): Fill {
        val bb = le(b)
        val nv = bb.getInt(4); val ni = bb.getInt(8); val nc = bb.getInt(12)
        val chunks = IntArray(nc * 4) { bb.getInt(16 + it * 4) }
        var o = 16 + nc * 16
        val ll = ShortArray(nv * 2); val idx = ShortArray(ni)
        if (magic(b) == "FIL3") {
            planes16(b, o, nv, true, ll, 0, 2); o += 2 * nv
            planes16(b, o, nv, true, ll, 1, 2); o += 2 * nv
            val codes = ShortArray(ni)
            planes16(b, o, ni, false, codes)
            for (c in 0 until nc) {
                val ib = chunks[c * 4 + 2]; val n = chunks[c * 4 + 3]
                // 16-bit codes: a vertex may be skipped (degenerate triangle dropped), so the step can be negative; mod 2^16
                decodeIdx16(n, { t -> codes[ib + t].toInt() }) { t, v -> idx[ib + t] = v.toShort() }
            }
        } else {
            bb.position(o); bb.asShortBuffer().get(ll); o += nv * 4
            bb.position(o); bb.asShortBuffer().get(idx)
        }
        return Fill(nv, ni, chunks, ll, idx)
    }
}
