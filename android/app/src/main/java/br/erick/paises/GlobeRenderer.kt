package br.erick.paises

import android.content.Context
import android.opengl.GLES30.*
import android.opengl.GLSurfaceView
import java.nio.ByteBuffer
import java.nio.ByteOrder
import java.nio.FloatBuffer
import java.nio.IntBuffer
import java.util.concurrent.atomic.AtomicReference
import javax.microedition.khronos.egl.EGLConfig
import javax.microedition.khronos.opengles.GL10
import kotlin.math.abs
import kotlin.math.cos
import kotlin.math.sin

/** What the renderer needs to know about the camera for one frame. */
class View3D(
    val rot: FloatArray, val r: Float, val cx: Float, val cy: Float,
    val w: Int, val h: Int, val density: Float, val zoom: Float,
)

/** Colours and border rules, rebuilt by the UI whenever the game state changes. */
class Style(
    val palette: ByteArray,        // RGBA per piece
    val units: ByteArray,          // RGBA-encoded unit code per piece (borders are drawn between different units)
    val faintToday: Boolean,       // History tab: draw today's borders faintly underneath
    val dotColors: FloatArray,     // RGBA per dot
    val snap: Int = -1,            // before 1946: index of the historical map whose borders are drawn
    val snapUnits: ByteArray? = null, // RGBA-encoded unit code per unit of that map
    val pickUnits: Set<Int> = emptySet(), // before 1946: units of the historical map painted yellow (the tapped one)
    val subUnits: Set<Int> = emptySet(),  // before 1946: units painted a softer yellow (colonies and occupied land of the tapped one)
    val unknownUnits: Set<Int> = emptySet(), // before 1946: units with no information on that map, painted dark
    val outline: FloatArray? = null, // game: segments (ax ay az bx by bz) of the outline drawn strong
    val hiUnits: Set<Int> = emptySet(), // before 1946: units in the chosen filter category
    val loUnits: Set<Int> = emptySet(), // before 1946: units outside it
    val night: Boolean = false,         // History tab: dark globe (dark land, black sea, light borders)
    val dashed: Boolean = false,        // History tab: borders of this map are approximate in the source and drawn dashed
    val colorFills: List<Pair<Set<Int>, FloatArray>> = emptyList(), // before 1946: units of the historical map filled with a colour (colour by territory / power)
    val atlas: Boolean = false,         // History tab: light atlas style (light background, teal sea, thin white borders)
    val timemap: Boolean = false,       // History tab: TimeMap style (pale land, light blue sea shaded along the coast, thin soft borders)
)

class GlobeRenderer(private val ctx: Context, private val data: GeoData) : GLSurfaceView.Renderer {
    val view = AtomicReference<View3D?>(null)
    val style = AtomicReference<Style?>(null)
    private var styleUploaded: Style? = null

    private var progBg = 0; private var progLand = 0; private var progLine = 0; private var progDot = 0; private var progFill = 0
    private var fillSnap = -1; private var fillVao = 0; private var fillCount = 0; private val fillBufs = IntArray(2)
    // all the colour fills of a historical map in one draw: absolute indices and the unit of each vertex, colour from a texture
    private var progFillU = 0; private var allSnap = -1; private var allVao = 0; private var allCount = 0; private val allBufs = IntArray(3)
    private var texFillPal = 0; private var fillPalSrc: List<Pair<Set<Int>, FloatArray>>? = null; private var fillPalSnap = -1
    private var texCoast = 0
    private var vaoLand = 0; private var landCount = 0
    private var vaoBorder = 0; private var borderCount = 0
    private var vaoGrat = 0; private var gratCount = 0
    private var vaoDot = 0; private var dotCount = 0
    private var vaoQuad = 0
    private var texPal = 0; private var texUnit = 0; private var texOwner = 0; private var texSnap = 0
    private val snapVaos = HashMap<Int, IntArray>()   // snap index -> (vao, index count)
    private var dotColorBuf = 0
    private var outlineSrc: FloatArray? = null; private var outlineVao = 0; private var outlineCount = 0
    private val outlineBufs = IntArray(2)
    private val nPieces = data.pieceIds.size

    /** dot index -> entity index */
    val dotEntities: IntArray = data.entities.filter { it.dot }.map { it.index }.toIntArray()

    override fun onSurfaceCreated(gl: GL10?, config: EGLConfig?) {
        progBg = program(VS_QUAD, FS_BG)
        progLand = program(VS_LAND, FS_LAND)
        progLine = program(VS_LINE, FS_LINE)
        progDot = program(VS_DOT, FS_DOT)
        progFill = program(VS_FILL, FS_FILL)
        progFillU = program(VS_FILLU, FS_FILLU)
        allSnap = -1; allVao = 0; fillPalSrc = null; fillPalSnap = -1
        fillSnap = -1; fillVao = 0
        loadGlobe()
        buildGraticule()
        buildDots()
        buildQuad()
        texPal = makeTex(); texUnit = makeTex(); texOwner = makeTex(); texSnap = makeTex(); texFillPal = makeTex()
        texCoast = loadCoastTex()
        snapVaos.clear()
        outlineSrc = null; outlineVao = 0; outlineCount = 0
        // static owner mapping (today's borders)
        val own = ByteArray(nPieces * 4)
        for (p in 0 until nPieces) putCode(own, p, if (data.pieceOwner[p] >= 0) data.pieceOwner[p] else 100000 + p)
        uploadTex(texOwner, own)
        styleUploaded = null
        glEnable(GL_BLEND)
        glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
        glDisable(GL_DEPTH_TEST)
        glDisable(GL_CULL_FACE)
    }

    override fun onSurfaceChanged(gl: GL10?, width: Int, height: Int) {
        glViewport(0, 0, width, height)
    }

    // ---------- frame timing, for reports ----------
    private val frameMs = FloatArray(240)
    @Volatile private var frameN = 0

    /** average, 95th percentile and worst time of the last frames drawn, in ms */
    fun frameStats(): String {
        val n = minOf(frameN, frameMs.size)
        if (n == 0) return "nenhum quadro medido"
        val a = frameMs.copyOf(n).sortedArray()
        return "últimos $n quadros: média %.1f ms, p95 %.1f ms, pior %.1f ms, lentos (>33 ms) %d".format(
            java.util.Locale.US, a.average(), a[((n - 1) * 0.95).toInt()], a[n - 1], a.count { it > 33f })
    }

    override fun onDrawFrame(gl: GL10?) {
        val t0 = System.nanoTime()
        drawFrame()
        frameMs[frameN % frameMs.size] = (System.nanoTime() - t0) / 1e6f
        frameN++
    }

    private fun drawFrame() {
        val s0 = style.get()
        if (s0?.timemap == true) glClearColor(0xE6 / 255f, 0xE2 / 255f, 0xDA / 255f, 1f)
        else if (s0?.atlas == true) glClearColor(0xE2 / 255f, 0xE4 / 255f, 0xE7 / 255f, 1f) else glClearColor(0f, 0f, 0f, 1f)
        glClearStencil(0)
        glClear(GL_COLOR_BUFFER_BIT or GL_STENCIL_BUFFER_BIT)
        val v = view.get() ?: return
        val st = style.get()
        if (st != null && st !== styleUploaded) {
            uploadTex(texPal, st.palette)
            uploadTex(texUnit, st.units)
            st.snapUnits?.let { uploadTex(texSnap, it) }
            glBindBuffer(GL_ARRAY_BUFFER, dotColorBuf)
            glBufferSubData(GL_ARRAY_BUFFER, 0, st.dotColors.size * 4, floatBuf(st.dotColors))
            styleUploaded = st
        }
        if (st == null) return

        val look = if (st.night) 1 else if (st.timemap) 3 else if (st.atlas) 2 else 0
        // ocean + atmosphere
        drawQuad(v, 0, look)
        if (!st.timemap) {
            // graticule
            lines(v, vaoGrat, gratCount, texOwner, 1, floatArrayOf(1f, 1f, 1f, 0.05f), 1f)
        }
        // land
        glUseProgram(progLand)
        common(progLand, v)
        glActiveTexture(GL_TEXTURE0); glBindTexture(GL_TEXTURE_2D, texPal)
        glUniform1i(glGetUniformLocation(progLand, "uPal"), 0)
        glBindVertexArray(vaoLand)
        // land marks the stencil, so the yellow fill of a tapped historical unit stays on land
        glEnable(GL_STENCIL_TEST)
        glStencilFunc(GL_ALWAYS, 1, 0xFF); glStencilOp(GL_KEEP, GL_KEEP, GL_REPLACE)
        glDrawElements(GL_TRIANGLES, landCount, GL_UNSIGNED_INT, 0)
        if (st.snap >= 0 && (st.colorFills.isNotEmpty() || st.pickUnits.isNotEmpty() || st.subUnits.isNotEmpty() || st.unknownUnits.isNotEmpty() || st.hiUnits.isNotEmpty() || st.loUnits.isNotEmpty())) {
            glStencilFunc(GL_EQUAL, 1, 0xFF); glStencilOp(GL_KEEP, GL_KEEP, GL_KEEP)
            if (st.colorFills.isNotEmpty()) drawColorFills(v, st.snap, st.colorFills)
            if (st.loUnits.isNotEmpty()) drawFill(v, st.snap, st.loUnits, if (st.night) N_LO_RGB else LO_RGB)
            if (st.hiUnits.isNotEmpty()) drawFill(v, st.snap, st.hiUnits, HI_RGB)
            if (st.unknownUnits.isNotEmpty()) drawFill(v, st.snap, st.unknownUnits, if (st.night) N_DIM_RGB else if (st.timemap) T_DIM_RGB else if (st.atlas) A_DIM_RGB else DIM_RGB)
            if (st.subUnits.isNotEmpty()) drawFill(v, st.snap, st.subUnits, SUB_RGB)
            if (st.pickUnits.isNotEmpty()) drawFill(v, st.snap, st.pickUnits, PICK_RGB)
        }
        glDisable(GL_STENCIL_TEST)
        // borders
        // TimeMap: zoomed out (whole globe) the borders get thinner and lighter, so small states don't turn into dark clutter
        val tz = ((v.r / v.density - 200f) / 500f).coerceIn(0f, 1f)
        // TimeMap: a see-through warm grey, so each border reads as a darker tone of the land on both sides
        val bc = if (st.night) floatArrayOf(168 / 255f, 176 / 255f, 194 / 255f, 0.75f)
            else if (st.timemap) floatArrayOf(80 / 255f, 66 / 255f, 52 / 255f, 0.14f + 0.16f * tz)
            else if (st.atlas) floatArrayOf(1f, 1f, 1f, 0.95f) else floatArrayOf(98 / 255f, 94 / 255f, 84 / 255f, 0.8f)
        if (st.faintToday && (!st.timemap || tz > 0.05f)) lines(v, vaoBorder, borderCount, texOwner, 0, floatArrayOf(bc[0], bc[1], bc[2], if (st.night) 0.2f else if (st.timemap) 0.12f * tz else if (st.atlas) 0.45f else 0.25f), 0.5f * v.density)
        if (st.snap >= 0 && st.snapUnits != null) {
            val sv = snapLines(st.snap)
            lines(v, sv[0], sv[1], texSnap, 0, bc, (if (st.dashed) 1.1f else if (st.timemap) 0.45f + 0.3f * tz else if (st.atlas) 0.7f else 0.75f) * v.density, if (st.dashed) 4f * v.density else 0f)
        } else {
            lines(v, vaoBorder, borderCount, texUnit, 0, bc, (if (st.timemap) 0.45f + 0.3f * tz else 0.75f) * v.density)
        }
        // strong outline of the tapped country (game)
        val ol = st.outline
        if (ol !== outlineSrc) {
            if (outlineVao != 0) { glDeleteVertexArrays(1, intArrayOf(outlineVao), 0); glDeleteBuffers(2, outlineBufs, 0); outlineVao = 0; outlineCount = 0 }
            if (ol != null && ol.isNotEmpty()) {
                val q = quadsOf(ol)
                outlineVao = lineVao(q.first, q.second, outlineBufs)
                outlineCount = q.second.size
            }
            outlineSrc = ol
        }
        if (outlineCount > 0) lines(v, outlineVao, outlineCount, texOwner, 1, floatArrayOf(28 / 255f, 24 / 255f, 20 / 255f, 1f), 2.4f * v.density)
        // dots for tiny places
        glUseProgram(progDot)
        common(progDot, v)
        glUniform1f(glGetUniformLocation(progDot, "uSize"), (2f * (3.2f + minOf(3f, v.zoom * 0.12f)) + 2f) * v.density)
        glUniform1f(glGetUniformLocation(progDot, "uHide"), 600f * v.density * v.density)
        glBindVertexArray(vaoDot)
        glDrawArrays(GL_POINTS, 0, dotCount)
        // shading and rim
        drawQuad(v, 1, look)
        glBindVertexArray(0)
    }

    /** Colour fills of a historical map (by territory, by power, categories) in a single draw call: each vertex knows its unit and
     *  the colour comes from a small texture (alpha 0 = not filled). Drawing chunk by chunk and colour by colour cost thousands of
     *  draw calls per frame. */
    private fun drawColorFills(v: View3D, snap: Int, fills: List<Pair<Set<Int>, FloatArray>>) {
        val m = data.fill(snap)
        if (allSnap != snap) {
            if (allVao != 0) { glDeleteVertexArrays(1, intArrayOf(allVao), 0); glDeleteBuffers(3, allBufs, 0); allVao = 0 }
            val unitOf = FloatArray(m.lonLat.size / 2)
            val abs = IntArray(m.idx.size)
            for (c in m.chunkUnit.indices) {
                val vb = m.chunkVBase[c]
                for (t in m.chunkIBase[c] until m.chunkIBase[c] + m.chunkCount[c]) {
                    val vi = vb + (m.idx[t].toInt() and 0xFFFF)
                    abs[t] = vi; unitOf[vi] = m.chunkUnit[c].toFloat()
                }
            }
            allVao = genVao()
            glBindVertexArray(allVao)
            val vb = ByteBuffer.allocateDirect(m.lonLat.size * 2).order(ByteOrder.nativeOrder())
            vb.asShortBuffer().put(m.lonLat); vb.position(0)
            allBufs[0] = vbo(vb, m.lonLat.size * 2)
            glEnableVertexAttribArray(0); glVertexAttribPointer(0, 2, GL_SHORT, false, 4, 0)
            allBufs[1] = vbo(floatBuf(unitOf), unitOf.size * 4)
            glEnableVertexAttribArray(1); glVertexAttribPointer(1, 1, GL_FLOAT, false, 4, 0)
            val ib = ByteBuffer.allocateDirect(abs.size * 4).order(ByteOrder.nativeOrder())
            ib.asIntBuffer().put(abs); ib.position(0)
            val a = IntArray(1); glGenBuffers(1, a, 0); allBufs[2] = a[0]
            glBindBuffer(GL_ELEMENT_ARRAY_BUFFER, a[0]); glBufferData(GL_ELEMENT_ARRAY_BUFFER, abs.size * 4, ib, GL_STATIC_DRAW)
            allCount = abs.size
            allSnap = snap
            glBindVertexArray(0)
        }
        if (fills !== fillPalSrc || fillPalSnap != snap) {
            // colour per unit, in rows of 1024 units
            val n = (m.chunkUnit.maxOrNull() ?: 0) + 1
            val rows = (n + 1023) / 1024
            val px = ByteArray(1024 * rows * 4)
            for ((us, rgb) in fills) for (u in us) if (u < n) {
                px[u * 4] = (rgb[0] * 255f + 0.5f).toInt().toByte(); px[u * 4 + 1] = (rgb[1] * 255f + 0.5f).toInt().toByte()
                px[u * 4 + 2] = (rgb[2] * 255f + 0.5f).toInt().toByte(); px[u * 4 + 3] = 0xFF.toByte()
            }
            glBindTexture(GL_TEXTURE_2D, texFillPal)
            glPixelStorei(GL_UNPACK_ALIGNMENT, 1)
            val b = ByteBuffer.allocateDirect(px.size).order(ByteOrder.nativeOrder()); b.put(px); b.position(0)
            glTexImage2D(GL_TEXTURE_2D, 0, GL_RGBA8, 1024, rows, 0, GL_RGBA, GL_UNSIGNED_BYTE, b)
            fillPalSrc = fills; fillPalSnap = snap
        }
        glUseProgram(progFillU)
        common(progFillU, v)
        glActiveTexture(GL_TEXTURE0); glBindTexture(GL_TEXTURE_2D, texFillPal)
        glUniform1i(glGetUniformLocation(progFillU, "uFillPal"), 0)
        glBindVertexArray(allVao)
        glDrawElements(GL_TRIANGLES, allCount, GL_UNSIGNED_INT, 0)
    }

    /** coast.png: R = closeness of the coast at sea, G = closeness of the coast on land (baked by tools/bake-coast.py) */
    private fun loadCoastTex(): Int {
        val bmp = try { ctx.assets.open("coast.png").use { android.graphics.BitmapFactory.decodeStream(it, null, android.graphics.BitmapFactory.Options().apply { inPreferredConfig = android.graphics.Bitmap.Config.ARGB_8888; inScaled = false }) } } catch (_: Exception) { null } ?: return 0
        val a = IntArray(1); glGenTextures(1, a, 0)
        glBindTexture(GL_TEXTURE_2D, a[0])
        android.opengl.GLUtils.texImage2D(GL_TEXTURE_2D, 0, bmp, 0)
        bmp.recycle()
        glGenerateMipmap(GL_TEXTURE_2D)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_LINEAR_MIPMAP_LINEAR)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_LINEAR)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_REPEAT)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_CLAMP_TO_EDGE)
        return a[0]
    }

    /** Yellow fill of the tapped unit of a historical map: only the chunks of that unit are drawn. */
    private fun drawFill(v: View3D, snap: Int, units: Set<Int>, rgb: FloatArray) {
        val m = data.fill(snap)
        if (fillSnap != snap) {
            if (fillVao != 0) { glDeleteVertexArrays(1, intArrayOf(fillVao), 0); glDeleteBuffers(2, fillBufs, 0); fillVao = 0 }
            fillVao = genVao()
            glBindVertexArray(fillVao)
            val vb = ByteBuffer.allocateDirect(m.lonLat.size * 2).order(ByteOrder.nativeOrder())
            vb.asShortBuffer().put(m.lonLat); vb.position(0)
            fillBufs[0] = vbo(vb, m.lonLat.size * 2)
            glEnableVertexAttribArray(0)
            val ib = ByteBuffer.allocateDirect(m.idx.size * 2).order(ByteOrder.nativeOrder())
            ib.asShortBuffer().put(m.idx); ib.position(0)
            val a = IntArray(1); glGenBuffers(1, a, 0); fillBufs[1] = a[0]
            glBindBuffer(GL_ELEMENT_ARRAY_BUFFER, a[0]); glBufferData(GL_ELEMENT_ARRAY_BUFFER, m.idx.size * 2, ib, GL_STATIC_DRAW)
            fillSnap = snap
        }
        glUseProgram(progFill)
        common(progFill, v)
        glUniform3fv(glGetUniformLocation(progFill, "uColor"), 1, rgb, 0)
        glBindVertexArray(fillVao)
        glBindBuffer(GL_ARRAY_BUFFER, fillBufs[0])
        for (c in m.chunkUnit.indices) {
            if (m.chunkUnit[c] !in units) continue
            glVertexAttribPointer(0, 2, GL_SHORT, false, 4, m.chunkVBase[c] * 4)
            glDrawElements(GL_TRIANGLES, m.chunkCount[c], GL_UNSIGNED_SHORT, m.chunkIBase[c] * 2)
        }
    }

    private fun common(p: Int, v: View3D) {
        glUniformMatrix3fv(glGetUniformLocation(p, "uRot"), 1, false, v.rot, 0)
        glUniform1f(glGetUniformLocation(p, "uR"), v.r)
        glUniform2f(glGetUniformLocation(p, "uCenter"), v.cx, v.cy)
        glUniform2f(glGetUniformLocation(p, "uViewport"), v.w.toFloat(), v.h.toFloat())
    }

    private fun lines(v: View3D, vao: Int, count: Int, unitTex: Int, always: Int, color: FloatArray, widthPx: Float, dashPx: Float = 0f, soft: Boolean = false) {
        glUseProgram(progLine)
        common(progLine, v)
        glUniform1f(glGetUniformLocation(progLine, "uWidth"), maxOf(1f, widthPx))
        glUniform1i(glGetUniformLocation(progLine, "uAlways"), always)
        glUniform1f(glGetUniformLocation(progLine, "uDash"), dashPx)
        glUniform1i(glGetUniformLocation(progLine, "uSoft"), if (soft) 1 else 0)
        glUniform4fv(glGetUniformLocation(progLine, "uColor"), 1, color, 0)
        glActiveTexture(GL_TEXTURE1); glBindTexture(GL_TEXTURE_2D, unitTex)
        glUniform1i(glGetUniformLocation(progLine, "uUnit"), 1)
        glBindVertexArray(vao)
        glDrawElements(GL_TRIANGLES, count, GL_UNSIGNED_INT, 0)
    }

    /** look: 0 default, 1 night, 2 atlas, 3 TimeMap */
    private fun drawQuad(v: View3D, mode: Int, look: Int) {
        glUseProgram(progBg)
        glUniform1f(glGetUniformLocation(progBg, "uR"), v.r)
        glUniform2f(glGetUniformLocation(progBg, "uCenter"), v.cx, v.cy)
        glUniform2f(glGetUniformLocation(progBg, "uViewport"), v.w.toFloat(), v.h.toFloat())
        glUniform1i(glGetUniformLocation(progBg, "uMode"), mode)
        glUniform1i(glGetUniformLocation(progBg, "uNight"), look)
        glUniform1f(glGetUniformLocation(progBg, "uPx"), v.density)
        glUniformMatrix3fv(glGetUniformLocation(progBg, "uRot"), 1, false, v.rot, 0)
        glActiveTexture(GL_TEXTURE2); glBindTexture(GL_TEXTURE_2D, texCoast)
        glUniform1i(glGetUniformLocation(progBg, "uCoast"), 2)
        glUniform1i(glGetUniformLocation(progBg, "uHasCoast"), if (texCoast != 0) 1 else 0)
        glBindVertexArray(vaoQuad)
        glDrawArrays(GL_TRIANGLE_STRIP, 0, 4)
    }

    // ---------- geometry ----------
    private fun loadGlobe() {
        val bytes = ctx.assets.open("globe.bin").use { it.readBytes() }
        val bb = ByteBuffer.wrap(bytes).order(ByteOrder.LITTLE_ENDIAN)
        bb.position(4)
        val nv = bb.int; val ni = bb.int; val ns = bb.int
        var off = 16
        val posBuf = slice(bytes, off, nv * 12); off += nv * 12
        val pidBytes = ByteArray(nv * 2); System.arraycopy(bytes, off, pidBytes, 0, nv * 2); off += nv * 2
        if (nv % 2 == 1) off += 2
        val idxBuf = slice(bytes, off, ni * 4); off += ni * 4
        // piece ids -> floats
        val pid = ByteBuffer.wrap(pidBytes).order(ByteOrder.LITTLE_ENDIAN).asShortBuffer()
        val pidF = FloatArray(nv) { (pid.get(it).toInt() and 0xFFFF).toFloat() }
        hit = HitData(bytes, 16, nv, off - ni * 4, ni, pidF)

        vaoLand = genVao()
        glBindVertexArray(vaoLand)
        vbo(posBuf, nv * 12); attrib(0, 3, 12, 0)
        vbo(floatBuf(pidF), nv * 4); attrib(1, 1, 4, 0)
        ebo(idxBuf, ni * 4)
        landCount = ni

        val q = segmentQuads(ByteBuffer.wrap(bytes, off, ns * 28).order(ByteOrder.LITTLE_ENDIAN), ns)
        vaoBorder = lineVao(q.first, q.second)
        borderCount = q.second.size
    }

    /** Border segments of a historical map, loaded the first time that map is shown. */
    private fun snapLines(si: Int): IntArray = snapVaos.getOrPut(si) {
        val bytes = ctx.assets.open("hist/s${data.snapYears[si]}.bin").use { it.readBytes() }
        val bb = ByteBuffer.wrap(bytes).order(ByteOrder.LITTLE_ENDIAN)
        bb.position(4)
        val ns = bb.int
        val q = segmentQuads(ByteBuffer.wrap(bytes, 8, ns * 28).order(ByteOrder.LITTLE_ENDIAN), ns)
        intArrayOf(lineVao(q.first, q.second), q.second.size)
    }

    /** Each segment becomes a quad (4 vertices) widened on screen by the line shader. */
    private fun segmentQuads(segs: ByteBuffer, ns: Int): Pair<FloatArray, IntArray> {
        val verts = FloatArray(ns * 4 * 10)
        val idx = IntArray(ns * 6)
        for (s in 0 until ns) {
            val ax = segs.float; val ay = segs.float; val az = segs.float
            val bx = segs.float; val by = segs.float; val bz = segs.float
            val pa = (segs.short.toInt() and 0xFFFF).toFloat(); val pb = (segs.short.toInt() and 0xFFFF).toFloat()
            for (k in 0 until 4) {
                val o = (s * 4 + k) * 10
                verts[o] = ax; verts[o + 1] = ay; verts[o + 2] = az
                verts[o + 3] = bx; verts[o + 4] = by; verts[o + 5] = bz
                verts[o + 6] = if (k < 2) 0f else 1f
                verts[o + 7] = if (k % 2 == 0) -1f else 1f
                verts[o + 8] = pa; verts[o + 9] = pb
            }
            val b = s * 4; val i = s * 6
            idx[i] = b; idx[i + 1] = b + 1; idx[i + 2] = b + 2; idx[i + 3] = b + 1; idx[i + 4] = b + 3; idx[i + 5] = b + 2
        }
        return verts to idx
    }

    /** Quads for plain segments (6 floats each), drawn without the unit check. */
    private fun quadsOf(segs: FloatArray): Pair<FloatArray, IntArray> {
        val ns = segs.size / 6
        val verts = FloatArray(ns * 40)
        val idx = IntArray(ns * 6)
        for (s in 0 until ns) {
            for (k in 0 until 4) {
                val o = (s * 4 + k) * 10
                System.arraycopy(segs, s * 6, verts, o, 6)
                verts[o + 6] = if (k < 2) 0f else 1f
                verts[o + 7] = if (k % 2 == 0) -1f else 1f
            }
            val b = s * 4; val i = s * 6
            idx[i] = b; idx[i + 1] = b + 1; idx[i + 2] = b + 2; idx[i + 3] = b + 1; idx[i + 4] = b + 3; idx[i + 5] = b + 2
        }
        return verts to idx
    }

    private fun buildGraticule() {
        val segs = ArrayList<FloatArray>()
        fun xyz(lon: Double, lat: Double): FloatArray {
            val l = Math.toRadians(lon); val p = Math.toRadians(lat)
            return floatArrayOf((cos(p) * sin(l)).toFloat(), sin(p).toFloat(), (cos(p) * cos(l)).toFloat())
        }
        for (lon in -180 until 180 step 10) for (lat in -80 until 80 step 2) segs += xyz(lon.toDouble(), lat.toDouble()) + xyz(lon.toDouble(), lat + 2.0)
        for (lat in -80..80 step 10) for (lon in -180 until 180 step 2) segs += xyz(lon.toDouble(), lat.toDouble()) + xyz(lon + 2.0, lat.toDouble())
        val verts = FloatArray(segs.size * 40)
        val idx = IntArray(segs.size * 6)
        segs.forEachIndexed { s, a ->
            for (k in 0 until 4) {
                val o = (s * 4 + k) * 10
                System.arraycopy(a, 0, verts, o, 6)
                verts[o + 6] = if (k < 2) 0f else 1f
                verts[o + 7] = if (k % 2 == 0) -1f else 1f
            }
            val b = s * 4; val i = s * 6
            idx[i] = b; idx[i + 1] = b + 1; idx[i + 2] = b + 2; idx[i + 3] = b + 1; idx[i + 4] = b + 3; idx[i + 5] = b + 2
        }
        vaoGrat = lineVao(verts, idx)
        gratCount = idx.size
    }

    private fun buildDots() {
        val n = dotEntities.size
        val pos = FloatArray(n * 4)
        for ((k, ei) in dotEntities.withIndex()) {
            val e = data.entities[ei]
            val l = Math.toRadians(e.lon); val p = Math.toRadians(e.lat)
            pos[k * 4] = (cos(p) * sin(l)).toFloat(); pos[k * 4 + 1] = sin(p).toFloat(); pos[k * 4 + 2] = (cos(p) * cos(l)).toFloat()
            pos[k * 4 + 3] = e.sr.toFloat()
        }
        vaoDot = genVao()
        glBindVertexArray(vaoDot)
        vbo(floatBuf(pos), pos.size * 4); attrib(0, 3, 16, 0); attrib(1, 1, 16, 12)
        dotColorBuf = vbo(floatBuf(FloatArray(n * 4)), n * 16, GL_DYNAMIC_DRAW); attrib(2, 4, 16, 0)
        dotCount = n
    }

    private fun buildQuad() {
        vaoQuad = genVao()
        glBindVertexArray(vaoQuad)
        vbo(floatBuf(floatArrayOf(-1f, -1f, 1f, -1f, -1f, 1f, 1f, 1f)), 32); attrib(0, 2, 8, 0)
    }

    /** bufs, if given, receives the two buffer names so they can be deleted later. */
    private fun lineVao(verts: FloatArray, idx: IntArray, bufs: IntArray? = null): Int {
        val vao = genVao()
        glBindVertexArray(vao)
        val vb = vbo(floatBuf(verts), verts.size * 4)
        attrib(0, 3, 40, 0); attrib(1, 3, 40, 12); attrib(2, 1, 40, 24); attrib(3, 1, 40, 28); attrib(4, 2, 40, 32)
        val eb = ebo(intBuf(idx), idx.size * 4)
        glBindVertexArray(0)
        bufs?.let { it[0] = vb; it[1] = eb }
        return vao
    }

    // ---------- CPU copy for hit testing (tap on a country) ----------
    class HitData(val bytes: ByteArray, val posOff: Int, val nv: Int, val idxOff: Int, val ni: Int, val piece: FloatArray) {
        private val pos = ByteBuffer.wrap(bytes).order(ByteOrder.LITTLE_ENDIAN)
        fun pieceAt(x: Double, y: Double, z: Double, allowed: (Int) -> Boolean): Int {
            val ib = ByteBuffer.wrap(bytes).order(ByteOrder.LITTLE_ENDIAN)
            var t = 0
            while (t < ni) {
                val a = ib.getInt(idxOff + t * 4); val b = ib.getInt(idxOff + t * 4 + 4); val c = ib.getInt(idxOff + t * 4 + 8)
                t += 3
                val p = piece[a].toInt()
                if (!allowed(p)) continue
                if (inside(a, b, c, x, y, z)) return p
            }
            return -1
        }
        /**
         * Outline (coast and land borders) of the pieces allowed: the triangle edges used only once among them.
         * Vertices are matched by position so the line between two pieces of the same country cancels out.
         * Returns segments as ax ay az bx by bz.
         */
        fun outline(allowed: (Int) -> Boolean): FloatArray {
            val ib = ByteBuffer.wrap(bytes).order(ByteOrder.LITTLE_ENDIAN)
            fun vkey(i: Int): Long {
                val x = Math.round(v(i, 0) * 1e6) + 1048576; val y = Math.round(v(i, 1) * 1e6) + 1048576; val z = Math.round(v(i, 2) * 1e6) + 1048576
                return (x shl 42) or (y shl 21) or z
            }
            val pairs = HashMap<Pair<Long, Long>, IntArray>()   // edge -> (uses, vertex a, vertex b)
            var t = 0
            while (t < ni) {
                val p = piece[ib.getInt(idxOff + t * 4)].toInt()
                if (allowed(p)) {
                    for (k in 0 until 3) {
                        val a = ib.getInt(idxOff + (t + k) * 4); val b = ib.getInt(idxOff + (t + (k + 1) % 3) * 4)
                        val ka = vkey(a); val kb = vkey(b)
                        val key = if (ka < kb) Pair(ka, kb) else Pair(kb, ka)
                        val e = pairs[key]
                        if (e == null) pairs[key] = intArrayOf(1, a, b) else e[0]++
                    }
                }
                t += 3
            }
            val out = ArrayList<Float>()
            for (e in pairs.values) {
                if (e[0] != 1) continue
                val a = e[1]; val b = e[2]
                // cuts made by the source data along the 180° meridian and through the pole are not real edges
                if (abs(v(a, 0)) < 1e-5 && abs(v(b, 0)) < 1e-5 && v(a, 2) < 0 && v(b, 2) < 0) continue
                if (abs(v(a, 1)) > 0.99999 || abs(v(b, 1)) > 0.99999) continue
                for (k in 0 until 3) out += v(a, k).toFloat()
                for (k in 0 until 3) out += v(b, k).toFloat()
            }
            return out.toFloatArray()
        }
        private fun v(i: Int, k: Int) = pos.getFloat(posOff + i * 12 + k * 4).toDouble()
        private fun inside(a: Int, b: Int, c: Int, x: Double, y: Double, z: Double): Boolean {
            val ax = v(a, 0); val ay = v(a, 1); val az = v(a, 2)
            val bx = v(b, 0); val by = v(b, 1); val bz = v(b, 2)
            val cx = v(c, 0); val cy = v(c, 1); val cz = v(c, 2)
            if (ax * x + ay * y + az * z < 0.9) return false
            fun side(px: Double, py: Double, pz: Double, qx: Double, qy: Double, qz: Double): Double {
                // sign of (p × q) · point
                val nx = py * qz - pz * qy; val ny = pz * qx - px * qz; val nz = px * qy - py * qx
                return nx * x + ny * y + nz * z
            }
            val s1 = side(ax, ay, az, bx, by, bz); val s2 = side(bx, by, bz, cx, cy, cz); val s3 = side(cx, cy, cz, ax, ay, az)
            return (s1 >= 0 && s2 >= 0 && s3 >= 0) || (s1 <= 0 && s2 <= 0 && s3 <= 0)
        }
    }
    @Volatile var hit: HitData? = null

    // ---------- GL helpers ----------
    private fun slice(bytes: ByteArray, off: Int, len: Int): ByteBuffer {
        val b = ByteBuffer.allocateDirect(len).order(ByteOrder.nativeOrder())
        // data is little endian; Android devices are little endian too
        b.put(bytes, off, len); b.position(0); return b
    }
    private fun floatBuf(a: FloatArray): FloatBuffer {
        val b = ByteBuffer.allocateDirect(a.size * 4).order(ByteOrder.nativeOrder()).asFloatBuffer()
        b.put(a); b.position(0); return b
    }
    private fun intBuf(a: IntArray): IntBuffer {
        val b = ByteBuffer.allocateDirect(a.size * 4).order(ByteOrder.nativeOrder()).asIntBuffer()
        b.put(a); b.position(0); return b
    }
    private fun genVao(): Int { val a = IntArray(1); glGenVertexArrays(1, a, 0); return a[0] }
    private fun vbo(buf: java.nio.Buffer, bytes: Int, usage: Int = GL_STATIC_DRAW): Int {
        val a = IntArray(1); glGenBuffers(1, a, 0)
        glBindBuffer(GL_ARRAY_BUFFER, a[0]); glBufferData(GL_ARRAY_BUFFER, bytes, buf, usage)
        return a[0]
    }
    private fun ebo(buf: java.nio.Buffer, bytes: Int): Int {
        val a = IntArray(1); glGenBuffers(1, a, 0)
        glBindBuffer(GL_ELEMENT_ARRAY_BUFFER, a[0]); glBufferData(GL_ELEMENT_ARRAY_BUFFER, bytes, buf, GL_STATIC_DRAW)
        return a[0]
    }
    private fun attrib(loc: Int, size: Int, stride: Int, offset: Int) {
        glEnableVertexAttribArray(loc)
        glVertexAttribPointer(loc, size, GL_FLOAT, false, stride, offset)
    }
    private fun makeTex(): Int {
        val a = IntArray(1); glGenTextures(1, a, 0)
        glBindTexture(GL_TEXTURE_2D, a[0])
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_NEAREST)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_NEAREST)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_CLAMP_TO_EDGE)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_CLAMP_TO_EDGE)
        return a[0]
    }
    private fun uploadTex(tex: Int, rgba: ByteArray) {
        glBindTexture(GL_TEXTURE_2D, tex)
        glPixelStorei(GL_UNPACK_ALIGNMENT, 1)
        val b = ByteBuffer.allocateDirect(rgba.size).order(ByteOrder.nativeOrder()); b.put(rgba); b.position(0)
        glTexImage2D(GL_TEXTURE_2D, 0, GL_RGBA8, rgba.size / 4, 1, 0, GL_RGBA, GL_UNSIGNED_BYTE, b)
    }
    private fun program(vs: String, fs: String): Int {
        fun shader(type: Int, src: String): Int {
            val s = glCreateShader(type); glShaderSource(s, src); glCompileShader(s)
            val ok = IntArray(1); glGetShaderiv(s, GL_COMPILE_STATUS, ok, 0)
            if (ok[0] == 0) throw RuntimeException("shader: " + glGetShaderInfoLog(s))
            return s
        }
        val p = glCreateProgram()
        glAttachShader(p, shader(GL_VERTEX_SHADER, vs)); glAttachShader(p, shader(GL_FRAGMENT_SHADER, fs))
        glLinkProgram(p)
        val ok = IntArray(1); glGetProgramiv(p, GL_LINK_STATUS, ok, 0)
        if (ok[0] == 0) throw RuntimeException("link: " + glGetProgramInfoLog(p))
        return p
    }

    companion object {
        /** Encodes an integer code into 3 bytes of an RGBA texel. */
        fun putCode(a: ByteArray, p: Int, code: Int) {
            a[p * 4] = (code and 0xFF).toByte(); a[p * 4 + 1] = ((code shr 8) and 0xFF).toByte()
            a[p * 4 + 2] = ((code shr 16) and 0xFF).toByte(); a[p * 4 + 3] = 0xFF.toByte()
        }

        private const val PROJ = """
uniform mat3 uRot; uniform float uR; uniform vec2 uCenter; uniform vec2 uViewport;
vec2 toScreen(vec3 p) { return vec2(uCenter.x + p.x * uR, uCenter.y - p.y * uR); }
vec4 toClip(vec2 s) { return vec4(s.x / uViewport.x * 2.0 - 1.0, 1.0 - s.y / uViewport.y * 2.0, 0.0, 1.0); }
"""
        const val VS_LAND = "#version 300 es\n" + PROJ + """
layout(location = 0) in vec3 aPos;
layout(location = 1) in float aPiece;
uniform sampler2D uPal;
out vec4 vColor; out float vZ;
void main() {
    vec3 p = uRot * aPos;
    vZ = p.z;
    vColor = texelFetch(uPal, ivec2(int(aPiece + 0.5), 0), 0);
    gl_Position = toClip(toScreen(p));
}"""
        const val FS_LAND = """#version 300 es
precision mediump float;
in vec4 vColor; in float vZ; out vec4 o;
void main() { if (vZ < 0.0) discard; o = vColor; }"""

        const val VS_LINE = "#version 300 es\n" + PROJ + """
layout(location = 0) in vec3 aA;
layout(location = 1) in vec3 aB;
layout(location = 2) in float aEnd;
layout(location = 3) in float aSide;
layout(location = 4) in vec2 aPieces;
uniform sampler2D uUnit; uniform float uWidth; uniform int uAlways;
out float vZ; out float vT; out float vS;
void main() {
    vec3 A = uRot * aA; vec3 B = uRot * aB;
    vZ = min(A.z, B.z); vT = 0.0; vS = aSide;
    if (uAlways == 0) {
        vec4 ua = texelFetch(uUnit, ivec2(int(aPieces.x + 0.5), 0), 0);
        vec4 ub = texelFetch(uUnit, ivec2(int(aPieces.y + 0.5), 0), 0);
        if (all(lessThan(abs(ua - ub), vec4(0.001)))) { gl_Position = vec4(3.0, 3.0, 0.0, 1.0); return; }
    }
    vec2 sa = toScreen(A); vec2 sb = toScreen(B);
    vec2 d = sb - sa; float len = length(d);
    vec2 dir = len > 0.0001 ? d / len : vec2(1.0, 0.0);
    vec2 n = vec2(-dir.y, dir.x);
    vec2 p = mix(sa, sb, aEnd) + n * aSide * uWidth * 0.5 + dir * (aEnd * 2.0 - 1.0) * uWidth * 0.5;
    vT = aEnd * len;   // distance along the segment, in pixels (for dashes)
    gl_Position = toClip(p);
}"""
        const val FS_LINE = """#version 300 es
precision mediump float;
uniform vec4 uColor; uniform float uDash; uniform int uSoft; in float vZ; in float vT; in float vS; out vec4 o;
void main() {
    if (vZ < 0.0 || (uDash > 0.0 && mod(vT, uDash * 2.0) > uDash)) discard;
    o = uColor;
    if (uSoft == 1) { float f = 1.0 - abs(vS); o.a *= f * f; }   // soft band: fades out from the middle of the line
}"""

        const val VS_FILL = "#version 300 es\n" + PROJ + """
layout(location = 0) in vec2 aLL;   // lon/lat in 1/100 degree
out float vZ;
void main() {
    float lon = radians(aLL.x * 0.01); float lat = radians(aLL.y * 0.01);
    vec3 p = uRot * vec3(cos(lat) * sin(lon), sin(lat), cos(lat) * cos(lon));
    vZ = p.z;
    gl_Position = toClip(toScreen(p));
}"""
        const val FS_FILL = """#version 300 es
precision mediump float;
in float vZ; out vec4 o;
uniform vec3 uColor;
void main() { if (vZ < 0.0) discard; o = vec4(uColor, 1.0); }"""
        const val VS_FILLU = "#version 300 es\n" + PROJ + """
layout(location = 0) in vec2 aLL;   // lon/lat in 1/100 degree
layout(location = 1) in float aUnit;
uniform sampler2D uFillPal;
out float vZ; out vec4 vColor;
void main() {
    float lon = radians(aLL.x * 0.01); float lat = radians(aLL.y * 0.01);
    vec3 p = uRot * vec3(cos(lat) * sin(lon), sin(lat), cos(lat) * cos(lon));
    vZ = p.z;
    int u = int(aUnit + 0.5);
    vColor = texelFetch(uFillPal, ivec2(u % 1024, u / 1024), 0);
    gl_Position = vColor.a < 0.5 ? vec4(3.0, 3.0, 0.0, 1.0) : toClip(toScreen(p));
}"""
        const val FS_FILLU = """#version 300 es
precision mediump float;
in float vZ; in vec4 vColor; out vec4 o;
void main() { if (vZ < 0.0) discard; o = vec4(vColor.rgb, 1.0); }"""
        val PICK_RGB = floatArrayOf(230 / 255f, 198 / 255f, 110 / 255f)  // same yellow as FOUND in AppModel
        val SUB_RGB = floatArrayOf(232 / 255f, 216 / 255f, 166 / 255f)  // same as SUB in AppModel
        val HI_RGB = floatArrayOf(0x5F / 255f, 0xA8 / 255f, 0xA0 / 255f)  // same as HI in AppModel: territory in the chosen filter
        val LO_RGB = floatArrayOf(0x9C / 255f, 0x98 / 255f, 0x8E / 255f)  // same as LO in AppModel: territory outside it
        val DIM_RGB = floatArrayOf(110 / 255f, 108 / 255f, 102 / 255f)  // same as DIM in AppModel: land with no information
        val N_DIM_RGB = floatArrayOf(0x1C / 255f, 0x20 / 255f, 0x28 / 255f)  // night: same as N_DIM in AppModel
        val N_LO_RGB = floatArrayOf(0x2E / 255f, 0x33 / 255f, 0x3D / 255f)   // night: same as N_LO in AppModel
        val A_DIM_RGB = floatArrayOf(0xD2 / 255f, 0xCE / 255f, 0xC6 / 255f)  // atlas: same as A_DIM in AppModel
        val T_DIM_RGB = floatArrayOf(0xE9 / 255f, 0xE6 / 255f, 0xDF / 255f)  // TimeMap: same as T_DIM in AppModel

        const val VS_DOT = "#version 300 es\n" + PROJ + """
layout(location = 0) in vec3 aPos;
layout(location = 1) in float aSr;
layout(location = 2) in vec4 aColor;
uniform float uSize; uniform float uHide;
out vec4 vColor;
void main() {
    vec3 p = uRot * aPos;
    vColor = aColor;
    if (p.z < 0.02 || aSr * uR * uR > uHide || aColor.a == 0.0) { gl_Position = vec4(3.0, 3.0, 0.0, 1.0); gl_PointSize = 1.0; return; }
    gl_Position = toClip(toScreen(p));
    gl_PointSize = uSize;
}"""
        const val FS_DOT = """#version 300 es
precision mediump float;
in vec4 vColor; out vec4 o;
void main() {
    float r = length(gl_PointCoord - vec2(0.5)) * 2.0;
    if (r > 1.0) discard;
    if (vColor.a < 0.99) o = r > 0.55 ? vec4(0.96, 0.96, 0.98, 1.0) : vec4(vColor.rgb, 1.0);   // tapped: strong ring
    else o = r > 0.72 ? vec4(0.043, 0.063, 0.125, 1.0) : vec4(vColor.rgb, 1.0);
}"""

        const val VS_QUAD = """#version 300 es
layout(location = 0) in vec2 aPos;
void main() { gl_Position = vec4(aPos, 0.0, 1.0); }"""
        const val FS_BG = """#version 300 es
precision highp float;
uniform float uR; uniform vec2 uCenter; uniform vec2 uViewport; uniform int uMode; uniform float uPx; uniform int uNight;
uniform mat3 uRot; uniform sampler2D uCoast; uniform int uHasCoast;
out vec4 o;
vec3 hex(float r, float g, float b) { return vec3(r, g, b) / 255.0; }
void main() {
    vec2 p = vec2(gl_FragCoord.x, uViewport.y - gl_FragCoord.y);
    vec2 q = (p - uCenter) / uR;
    float d = length(q);
    if (uMode == 0) {
        if (d < 1.0) {
            float t = clamp(length(q - vec2(-0.16, -0.2)) / 1.05, 0.0, 1.0);
            vec3 c = uNight == 1
                ? (t < 0.55 ? mix(hex(20.0, 24.0, 33.0), hex(10.0, 13.0, 19.0), t / 0.55) : mix(hex(10.0, 13.0, 19.0), hex(3.0, 4.0, 7.0), (t - 0.55) / 0.45))
                : uNight == 2
                ? mix(hex(137.0, 190.0, 197.0), hex(92.0, 150.0, 162.0), t)
                : uNight == 3
                ? mix(hex(222.0, 236.0, 242.0), hex(208.0, 227.0, 236.0), t)
                : (t < 0.55 ? mix(hex(38.0, 50.0, 76.0), hex(18.0, 27.0, 46.0), t / 0.55) : mix(hex(18.0, 27.0, 46.0), hex(6.0, 10.0, 20.0), (t - 0.55) / 0.45));
            if (uNight == 3 && uHasCoast == 1) {
                // TimeMap: the sea is a little deeper blue near the coast, fading out over a few degrees (baked in coast.png)
                vec3 w = transpose(uRot) * vec3(q.x, -q.y, sqrt(max(0.0, 1.0 - d * d)));
                vec2 uv = vec2(atan(w.x, w.z) / 6.2831853 + 0.5, 0.5 - asin(clamp(w.y, -1.0, 1.0)) / 3.1415927);
                float lod = max(0.0, log2(326.0 / max(uR, 1.0)));   // 2048 texels around = 326 per radian; uR pixels per radian
                float f = textureLod(uCoast, uv, lod).r;
                c = mix(c, hex(170.0, 204.0, 222.0), 0.55 * f);
            }
            o = vec4(c, 1.0);
        } else if (d < 1.1) {
            float a = (uNight == 1 ? 0.18 : uNight == 2 ? 0.25 : uNight == 3 ? 0.22 : 0.38) * pow(1.0 - (d - 1.0) / 0.1, 2.0);
            o = uNight == 2 ? vec4(92.0 / 255.0, 150.0 / 255.0, 162.0 / 255.0, a) : uNight == 3 ? vec4(150.0 / 255.0, 190.0 / 255.0, 208.0 / 255.0, a) : vec4(80.0 / 255.0, 120.0 / 255.0, 1.0, a);
        } else discard;
    } else {
        float edge = uPx * 1.2 / uR;
        if (d < 1.0 - edge) {
            float t = clamp(length(q - vec2(-0.24, -0.3)) / 1.0, 0.0, 1.0);
            vec4 c;
            if (t < 0.5) c = vec4(1.0, 1.0, 1.0, 0.10 * (1.0 - t / 0.5));
            else if (t < 0.85) c = vec4(0.0, 0.0, 0.0, 0.22 * (t - 0.5) / 0.35);
            else c = vec4(0.0, 0.0, 0.0, 0.22 + 0.28 * (t - 0.85) / 0.15);
            if (uNight == 2) c.a *= 0.45;   // atlas: flatter, like a printed map
            if (uNight == 3) c.a *= 0.15;   // TimeMap: almost flat
            if (uNight == 2 || uNight == 3) {
                // light styles: the whole globe a little darker (reported as too light); black veil k under the shading
                float k = 0.08;
                float a = c.a + k * (1.0 - c.a);
                c = vec4(c.rgb * c.a / max(a, 0.0001), a);
            }
            o = c;
        } else if (d < 1.0 + edge) {
            float s = clamp(((q.x) - (q.y)) / 2.8 + 0.5, 0.0, 1.0);
            vec3 c = s < 0.6 ? mix(hex(91.0, 140.0, 255.0), hex(58.0, 79.0, 184.0), s / 0.6)
                             : mix(hex(58.0, 79.0, 184.0), hex(200.0, 65.0, 79.0), (s - 0.6) / 0.4);
            o = uNight == 2 ? vec4(hex(70.0, 120.0, 132.0), 0.8) : uNight == 3 ? vec4(hex(150.0, 178.0, 192.0), 0.6) : vec4(c, 0.9);
        } else discard;
    }
}"""
    }
}
