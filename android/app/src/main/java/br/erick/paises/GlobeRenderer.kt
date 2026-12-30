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
    val dashed: Boolean = false,        // History tab: borders of this map are approximate in the source and drawn dashed
    val colorFills: List<Pair<Set<Int>, FloatArray>> = emptyList(), // before 1946: units of the historical map filled with a colour (colour by territory / power)
    val theme: Theme = THEMES[0],         // colours of sea, borders and fills
    val year2: Int? = null,               // History year, for the shapes of the new map format (test)
    val fills2: Map<String, FloatArray> = emptyMap(), // colour (RGBA) of each entity of the new format; without one it is not filled
    // the same three for the whole globe on the screen, where an empire is one territory: the group's colour and only its outer border
    val farFills2: Map<String, FloatArray> = emptyMap(), // only the ones that change
    val farSnapUnits: ByteArray? = null,
    val farColorFills: List<Pair<Set<Int>, FloatArray>>? = null,
)

class GlobeRenderer(private val ctx: Context, private val data: GeoData) : GLSurfaceView.Renderer {
    val view = AtomicReference<View3D?>(null)
    val style = AtomicReference<Style?>(null)
    private var styleUploaded: Style? = null
    /** comparing two years: the map left of [split] (a fraction of the width); [style] is drawn on the right */
    val before = AtomicReference<Style?>(null)
    @Volatile var split = 0.5f

    private var progBg = 0; private var progLand = 0; private var progLine = 0; private var progDot = 0; private var progFill = 0
    private var progFill2 = 0; private var progLine2 = 0   // new map format
    // per historical map: vao and buffers of its fills; the last few stay loaded (two years side by side use two)
    private val fillVaos = vaoCache()
    // all the colour fills of a historical map in one draw: absolute indices and the unit of each vertex, colour from a texture
    private var progFillU = 0; private val allVaos = vaoCache()
    private var texFillPal = 0; private var fillPalSrc: List<Pair<Set<Int>, FloatArray>>? = null; private var fillPalSnap = -1
    private var texPhoto = 0
    private var photoName: String? = null
    private var photoTexels = 1f   // texels of the photo per radian of longitude
    /** high resolution piece of the photo, when downloaded and zoomed in */
    var requestRender: () -> Unit = {}
    private val detail = DetailLoader(ctx) { requestRender() }
    private var texDetail = 0
    private var detailAt: Detail? = null
    private var vaoLand = 0; private var landCount = 0
    private var vaoBorder = 0; private var borderCount = 0
    private var vaoGrat = 0; private var gratCount = 0
    private var vaoDot = 0; private var dotCount = 0
    private var vaoQuad = 0
    private var texPal = 0; private var texUnit = 0; private var texOwner = 0; private var texSnap = 0; private var texSnapFar = 0
    // snap index -> (vao, segment count, buffer); only the last few maps stay on the GPU
    private val snapVaos = object : LinkedHashMap<Int, IntArray>(8, 0.75f, true) {
        override fun removeEldestEntry(e: MutableMap.MutableEntry<Int, IntArray>?): Boolean {
            if (size <= 4 || e == null) return false
            glDeleteVertexArrays(1, intArrayOf(e.value[0]), 0); glDeleteBuffers(1, intArrayOf(e.value[2]), 0)
            return true
        }
    }
    /** snap index -> [vao, count, buffers...] */
    private fun vaoCache() = object : LinkedHashMap<Int, IntArray>(8, 0.75f, true) {
        override fun removeEldestEntry(e: MutableMap.MutableEntry<Int, IntArray>?): Boolean {
            if (size <= 3 || e == null) return false
            glDeleteVertexArrays(1, intArrayOf(e.value[0]), 0); glDeleteBuffers(e.value.size - 2, e.value, 2)
            return true
        }
    }
    private var cornerBuf = 0   // the 4 corners of every border quad (end 0/1, side −1/1), shared by all the instanced lines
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
        progFill2 = program(VS_FILL2, FS_FILL2)
        progLine2 = program(VS_LINE2, FS_LINE2)
        fillPalSrc = null; fillPalSnap = -1
        fillVaos.clear(); allVaos.clear()
        meshes2.clear(); shown.fill(null); builder.dropLate(0); builder.dropLate(1); pieceBuf = 0; hasStencil = IntArray(1).also { glGetIntegerv(GL_STENCIL_BITS, it, 0) }[0] > 0; uniforms.clear()
        snapVaos.clear()
        cornerBuf = vbo(floatBuf(floatArrayOf(0f, -1f, 0f, 1f, 1f, -1f, 1f, 1f)), 32)
        loadGlobe()
        buildGraticule()
        buildDots()
        buildQuad()
        texPal = makeTex(); texUnit = makeTex(); texOwner = makeTex(); texSnap = makeTex(); texSnapFar = makeTex(); texFillPal = makeTex()
        texPhoto = 0; photoName = null; texDetail = 0; detailAt = null; detail.reset()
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
        val bg = (style.get()?.theme ?: ui).bg
        glClearColor((bg shr 16 and 0xFF) / 255f, (bg shr 8 and 0xFF) / 255f, (bg and 0xFF) / 255f, 1f)
        glClearStencil(0)
        glClear(GL_COLOR_BUFFER_BIT or GL_STENCIL_BUFFER_BIT)
        val v = view.get() ?: return
        val st = style.get() ?: return
        val left = before.get()
        // fora da História (ou sem comparar) o último ano desenhado não serve para a próxima vez
        if (st.year2 == null) forget(0)
        if (st.year2 == null || left == null) forget(1)
        if (left == null) { drawScene(v, st); return }
        val x = (split * v.w).toInt()
        glEnable(GL_SCISSOR_TEST)
        glScissor(0, 0, x, v.h); drawScene(v, left, 1)
        glScissor(x, 0, v.w - x, v.h); drawScene(v, st)
        glDisable(GL_SCISSOR_TEST)
    }

    private fun drawScene(v: View3D, st: Style, side: Int = 0) {
        if (st !== styleUploaded) {
            uploadTex(texPal, st.palette)
            uploadTex(texUnit, st.units)
            st.snapUnits?.let { uploadTex(texSnap, it) }
            st.farSnapUnits?.let { uploadTex(texSnapFar, it) }
            glBindBuffer(GL_ARRAY_BUFFER, dotColorBuf)
            glBufferSubData(GL_ARRAY_BUFFER, 0, st.dotColors.size * 4, floatBuf(st.dotColors))
            styleUploaded = st
        }

        val th = st.theme
        usePhoto(th.photo)
        useDetail(v, th.photo != null && SatHd.installed(ctx))
        // ocean + atmosphere (with the satellite photo of the whole Earth, when the theme has it)
        drawQuad(v, 0, th)
        // graticule
        if (th.grid ushr 24 != 0) lines(v, vaoGrat, gratCount, texOwner, 1, rgba(th.grid), 1f)
        // land
        glUseProgram(progLand)
        common(progLand, v)
        glActiveTexture(GL_TEXTURE0); glBindTexture(GL_TEXTURE_2D, texPal)
        glUniform1i(loc(progLand, "uPal"), 0)
        glBindVertexArray(vaoLand)
        // land marks the stencil, so the yellow fill of a tapped historical unit stays on land
        glEnable(GL_STENCIL_TEST)
        glStencilFunc(GL_ALWAYS, 1, 0xFF); glStencilOp(GL_KEEP, GL_KEEP, GL_REPLACE)
        glDrawElements(GL_TRIANGLES, landCount, GL_UNSIGNED_INT, 0)
        // where the new format has a shape, neither the fills nor the borders of the current map are drawn
        // só a História pede o mapa novo: nas outras telas o desenho não espera por ele
        val map = st.year2?.let { y -> data.map2?.takeIf { m -> m.shapesAt(y).isNotEmpty() } }
        if (map == null && st.year2 != null) forget(side)   // ano sem formas novas: o que sobrou é de longe na régua
        val new = map?.let { mesh2(it, st.year2!!, side, v.r < FAR_R) }
        val near = closeness(v.r, v.density)
        if (map != null && new != null && hasStencil) fills2(v, st, map, new, near)
        if (st.snap >= 0 && (st.colorFills.isNotEmpty() || st.pickUnits.isNotEmpty() || st.subUnits.isNotEmpty() || st.unknownUnits.isNotEmpty() || st.hiUnits.isNotEmpty() || st.loUnits.isNotEmpty())) {
            glStencilFunc(GL_EQUAL, 1, 0xFF); glStencilOp(GL_KEEP, GL_KEEP, GL_KEEP)
            if (st.colorFills.isNotEmpty()) drawColorFills(v, st.snap, st.farColorFills?.takeIf { near < 0.5f } ?: st.colorFills, th.fillAlpha)
            if (st.loUnits.isNotEmpty()) drawFill(v, st.snap, st.loUnits, rgba(th.lo))
            if (st.hiUnits.isNotEmpty()) drawFill(v, st.snap, st.hiUnits, HI_RGB)
            if (st.unknownUnits.isNotEmpty()) drawFill(v, st.snap, st.unknownUnits, rgba(th.dim))
            if (st.subUnits.isNotEmpty()) drawFill(v, st.snap, st.subUnits, rgba(th.sub))
            if (st.pickUnits.isNotEmpty()) drawFill(v, st.snap, st.pickUnits, rgba(th.pick))
        }
        if (map != null && new != null && !hasStencil) fills2(v, st, map, new, near)
        if (new == null) glDisable(GL_STENCIL_TEST) else { glStencilFunc(GL_EQUAL, 0, NEW); glStencilOp(GL_KEEP, GL_KEEP, GL_KEEP) }
        // borders
        // zoomed out (whole globe) the borders are thinner and lighter, so small states don't turn into dark clutter
        val tz = ((v.r / v.density - 200f) / 500f).coerceIn(0f, 1f)
        val bc = rgba(th.border).also { it[3] *= 0.65f + 0.35f * tz }
        val bw = (0.45f + 0.3f * tz) * v.density
        if (st.faintToday) lines(v, vaoBorder, borderCount, texOwner, 0, floatArrayOf(bc[0], bc[1], bc[2], bc[3] * 0.3f), 0.5f * v.density)
        if (st.snap >= 0 && st.snapUnits != null) {
            val sv = snapLines(st.snap)
            val w = if (st.dashed) 0.8f * v.density else bw
            val dash = if (st.dashed) 4f * v.density else 0f
            if (st.farSnapUnits == null) lines(v, sv[0], sv[1], texSnap, 0, bc, w, dash)
            else {
                // the borders inside an empire, thin and only from close by; then the ones around it
                if (near > 0.02f) lines(v, sv[0], sv[1], texSnap, 0, floatArrayOf(bc[0], bc[1], bc[2], bc[3] * INNER_ALPHA * near), w * INNER_WIDTH, dash)
                lines(v, sv[0], sv[1], texSnapFar, 0, bc, w, dash)
            }
        } else {
            lines(v, vaoBorder, borderCount, texUnit, 0, bc, bw)
        }
        glDisable(GL_STENCIL_TEST)
        if (map != null && new != null) lines2(v, map, new, bc, bw, near)
        // strong outline of the tapped country (game)
        val ol = st.outline
        if (ol !== outlineSrc) {
            if (outlineVao != 0) { glDeleteVertexArrays(1, intArrayOf(outlineVao), 0); glDeleteBuffers(1, outlineBufs, 0); outlineVao = 0; outlineCount = 0 }
            if (ol != null && ol.isNotEmpty()) {
                val q = segsOf(ol)
                outlineVao = lineVao(q, outlineBufs)
                outlineCount = q.n
            }
            outlineSrc = ol
        }
        if (outlineCount > 0) lines(v, outlineVao, outlineCount, texOwner, 1, rgba(th.label), 1.8f * v.density)
        // dots for tiny places
        glUseProgram(progDot)
        common(progDot, v)
        glUniform1f(loc(progDot, "uSize"), (2f * (3.2f + minOf(3f, v.zoom * 0.12f)) + 2f) * v.density)
        glUniform1f(loc(progDot, "uHide"), 600f * v.density * v.density)
        glUniform4fv(loc(progDot, "uRing"), 1, rgba(th.border), 0)
        glBindVertexArray(vaoDot)
        glDrawArrays(GL_POINTS, 0, dotCount)
        // shading and rim
        drawQuad(v, 1, th)
        glBindVertexArray(0)
    }

    /** Colour fills of a historical map (by territory, by power, categories) in a single draw call: each vertex knows its unit and
     *  the colour comes from a small texture (alpha 0 = not filled). Drawing chunk by chunk and colour by colour cost thousands of
     *  draw calls per frame. */
    private fun drawColorFills(v: View3D, snap: Int, fills: List<Pair<Set<Int>, FloatArray>>, alpha: Float) {
        val m = data.fill(snap)
        val all = allVaos[snap] ?: run {
            val allBufs = IntArray(3)
            val unitOf = FloatArray(m.lonLat.size / 2)
            val abs = IntArray(m.idx.size)
            for (c in m.chunkUnit.indices) {
                val vb = m.chunkVBase[c]
                for (t in m.chunkIBase[c] until m.chunkIBase[c] + m.chunkCount[c]) {
                    val vi = vb + (m.idx[t].toInt() and 0xFFFF)
                    abs[t] = vi; unitOf[vi] = m.chunkUnit[c].toFloat()
                }
            }
            val allVao = genVao()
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
            glBindVertexArray(0)
            intArrayOf(allVao, abs.size, allBufs[0], allBufs[1], allBufs[2]).also { allVaos[snap] = it }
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
        glUniform1i(loc(progFillU, "uFillPal"), 0)
        glUniform1f(loc(progFillU, "uAlpha"), alpha)
        glBindVertexArray(all[0])
        glDrawElements(GL_TRIANGLES, all[1], GL_UNSIGNED_INT, 0)
    }

    // ---------- formato novo ----------
    // Cores num desenho e linhas em outro, sem profundidade: as formas vão da mais alta para a mais baixa e o estêncil deixa cada
    // ponto ser pintado uma vez só; as linhas já vêm sem o que ficaria escondido (tools/formato2/linhas.py). Só é desenhado o que
    // está na tela, por ladrilhos de GRID_TILE células.

    /** um ano na GPU; [data] é o que foi preparado em Mesh2.kt */
    private class Mesh2(val key: Int, val data: Mesh2Data, val fills: Tiled, val colors: Int) {
        val near = arrayOfNulls<Tiled>(2)
        var style: Style? = null
        var colorData = ByteArray(0)
    }
    /** o que desenhar em cada ladrilho k: de [from] k a [from] k+1 */
    private class Tiled(val vao: Int, val buf: Int, val from: IntArray)

    private val meshes2 = object : LinkedHashMap<Int, Mesh2>(8, 0.75f, true) {
        override fun removeEldestEntry(e: MutableMap.MutableEntry<Int, Mesh2>?): Boolean {
            if (size <= 3 || e == null) return false
            for (t in listOf(e.value.fills) + e.value.near.filterNotNull()) { glDeleteVertexArrays(1, intArrayOf(t.vao), 0); glDeleteBuffers(1, intArrayOf(t.buf), 0) }
            glDeleteTextures(1, intArrayOf(e.value.colors), 0)
            for (i in shown.indices) if (shown[i] === e.value) shown[i] = null
            return true
        }
    }
    /** sem estêncil (configuração de reserva em Globe.kt) as formas vão da mais baixa para a mais alta, depois do mapa atual */
    @Volatile private var hasStencil = true
    private var pieceBuf = 0   // os vértices de todas as peças, de todos os anos

    // cada lado da tela (0 = o normal, 1 = o "antes" da comparação): o que desenhou por último, o ano pedido e para onde a régua anda
    private val shown = arrayOfNulls<Mesh2>(2)
    private val askedYear = IntArray(2)
    private val heading = IntArray(2)
    private val builder = Mesh2Builder({ job -> buildMesh2(data.map2!!, job.year, job.far, hasStencil, job.key and 1 == 1) }) { requestRender() }

    private fun forget(side: Int) {
        shown[side] = null; askedYear[side] = 0; heading[side] = 0
        builder.request(side, emptyList()); builder.dropLate(side)
    }

    /**
     * O ano na GPU. Trocar de ano não para o desenho: enquanto o novo é preparado em outra thread, fica o último (com as cores que
     * tinha), e os próximos trechos na direção em que a régua anda já vão sendo feitos. Só o primeiro é feito na hora.
     */
    private fun mesh2(map: Map2, year: Int, side: Int, far: Boolean): Mesh2 {
        val key = map.meshKey(year)
        var m = meshes2[key] ?: builder.take(key)?.let { upload(map, key, it) }
        if (m == null && (shown[side] == null || builder.broken)) m = upload(map, key, buildMesh2(map, year, far, hasStencil, key and 1 == 1))
        if (m != null) builder.dropLate(side)
        else builder.takeLate(side)?.let { (k, d) -> shown[side] = meshes2[k] ?: upload(map, k, d) }
        if (askedYear[side] != year) {
            if (askedYear[side] != 0) heading[side] = if (year > askedYear[side]) 1 else -1
            askedYear[side] = year
        }
        if (!builder.broken) {
            val dir = heading[side]
            val soon = if (dir == 0) map.nextStretches(year, 1, 1) + map.nextStretches(year, -1, 1) else map.nextStretches(year, dir, 2)
            val jobs = ArrayList<Mesh2Job>(3)
            if (m == null) jobs += Mesh2Job(key, year, far, current = true)
            for (y in soon) map.meshKey(y).let { k -> if (k !in meshes2.keys) jobs += Mesh2Job(k, y, far) }
            builder.request(side, jobs)
        }
        if (m != null) { shown[side] = m; return m }
        return shown[side]!!.also { meshes2[it.key] }   // em uso: o último a sair da GPU
    }

    private fun upload(map: Map2, key: Int, d: Mesh2Data): Mesh2 {
        val pool = map.shapes[0].pool
        if (pieceBuf == 0) {
            val nv = pool.vFrom.last()
            val b = ByteBuffer.allocateDirect(nv * 8).order(ByteOrder.nativeOrder()).asShortBuffer()
            val a = ShortArray(4096 * 4)
            var o = 0
            for (p in 0 until pool.size) {
                val x = pool.lon0(p); val y = pool.lat0(p)
                for (v in pool.vFrom[p] until pool.vFrom[p + 1]) {
                    a[o] = (x + (pool.vx[v].toInt() and 0xFF)).toShort(); a[o + 1] = (y + (pool.vy[v].toInt() and 0xFF)).toShort()
                    a[o + 2] = p.toShort(); a[o + 3] = (p shr 16).toShort(); o += 4
                    if (o == a.size) { b.put(a); o = 0 }
                }
            }
            b.put(a, 0, o); b.position(0)
            glBindVertexArray(0)
            pieceBuf = vbo(b, nv * 8)
        }
        val vao = genVao()
        glBindVertexArray(vao)
        glBindBuffer(GL_ARRAY_BUFFER, pieceBuf)
        glEnableVertexAttribArray(0); glVertexAttribPointer(0, 2, GL_SHORT, false, 8, 0)
        glEnableVertexAttribArray(1); glVertexAttribPointer(1, 2, GL_UNSIGNED_SHORT, false, 8, 4)
        val buf = ebo(d.idx!!, d.idxSize * 4)
        d.idx = null
        glBindVertexArray(0)
        return Mesh2(key, d, Tiled(vao, buf, d.from), makeTex()).also { meshes2[key] = it }
    }

    /** as linhas do ano no nível pedido; o outro nível, ao aproximar ou afastar, é feito na hora */
    private fun linesOf(map: Map2, m: Mesh2, far: Boolean): Tiled = m.near[if (far) 1 else 0] ?: run {
        val i = if (far) 1 else 0
        val d = m.data.near[i] ?: linesData(map, m.data, far)
        m.data.near[i] = null
        val vao = genVao()
        glBindVertexArray(vao)
        glBindBuffer(GL_ARRAY_BUFFER, cornerBuf)
        attrib(2, 1, 8, 0); attrib(3, 1, 8, 4)
        val buf = vbo(d.buf, d.size * 2)
        for (k in 0..1) { glEnableVertexAttribArray(k); glVertexAttribPointer(k, 4, GL_SHORT, false, SIDE_BYTES, k * 8); glVertexAttribDivisor(k, 1) }
        glBindVertexArray(0)
        Tiled(vao, buf, d.from).also { m.near[i] = it }
    }

    /** a cor de cada peça do ano: a do tema ou da escolha, ou a de reserva; sobre a foto, sem cor de reserva */
    private fun colors2(m: Mesh2, st: Style, all: Int) {
        if (st === m.style) return
        val rows = (all + 1023) / 1024
        // duas vezes as mesmas linhas: as cores de perto e, abaixo, as de longe
        val half = 1024 * rows * 4
        if (m.colorData.size != half * 2) m.colorData = ByteArray(half * 2)
        val px = m.colorData
        fun of(m: Map<String, FloatArray>, s: Shape2) = s.part?.let { m[s.key + "#" + it] } ?: m[s.key]
        val c = Array(m.data.shapes.size) { k -> val s = m.data.shapes[k]; of(st.fills2, s) ?: if (st.theme.photo != null) NO_COLOR else s.color }
        val far = Array(c.size) { k -> of(st.farFills2, m.data.shapes[k]) ?: c[k] }
        for (j in m.data.pieces.indices) {
            val f = c[m.data.owner[j]]; val g = far[m.data.owner[j]]; val o = m.data.pieces[j] * 4
            for (i in 0 until 4) { px[o + i] = (f[i] * 255f + 0.5f).toInt().toByte(); px[half + o + i] = (g[i] * 255f + 0.5f).toInt().toByte() }
        }
        uploadTex(m.colors, px, 1024)
        m.style = st
    }

    // centro (na esfera) e raio, em radianos, de cada ladrilho
    private val tileBall: Array<FloatArray> = Array(TILES) { t ->
        fun at(x: Int, y: Int): FloatArray {   // x, y: 0..2, dos cantos ao meio
            val lon = Math.toRadians((((t % TILES_X) * GRID_TILE - COL0 + x * GRID_TILE / 2.0) * CELL + SHIFT) / 100.0)
            val lat = Math.toRadians(((((t / TILES_X) * GRID_TILE - ROW0 + y * GRID_TILE / 2.0) * CELL + SHIFT) / 100.0).coerceIn(-90.0, 90.0))
            return floatArrayOf((cos(lat) * sin(lon)).toFloat(), sin(lat).toFloat(), (cos(lat) * cos(lon)).toFloat())
        }
        val c = at(1, 1)
        var far = 1f
        for (x in 0..2) for (y in 0..2) { val p = at(x, y); far = minOf(far, c[0] * p[0] + c[1] * p[1] + c[2] * p[2]) }
        floatArrayOf(c[0], c[1], c[2], kotlin.math.acos(far) + 0.02f)
    }

    private fun onScreen(v: View3D, t: Int): Boolean {
        val b = tileBall[t]; val m = v.rot; val rad = b[3]
        if (m[2] * b[0] + m[5] * b[1] + m[8] * b[2] < -sin(rad)) return false   // do outro lado do globo
        val x = v.cx + (m[0] * b[0] + m[3] * b[1] + m[6] * b[2]) * v.r
        val y = v.cy - (m[1] * b[0] + m[4] * b[1] + m[7] * b[2]) * v.r
        val r = rad * v.r + 8f * v.density
        return x + r >= 0 && x - r <= v.w && y + r >= 0 && y - r <= v.h
    }

    /** [draw] (primeiro, quantos) para os ladrilhos de [t] que estão na tela, juntando os vizinhos no buffer */
    private inline fun eachRun(v: View3D, t: Tiled, draw: (first: Int, count: Int) -> Unit) {
        var first = 0
        var end = 0
        for (k in 0 until TILES) {
            if (t.from[k] == t.from[k + 1] || !onScreen(v, k)) continue
            if (t.from[k] != end) { if (end > first) draw(first, end - first); first = t.from[k] }
            end = t.from[k + 1]
        }
        if (end > first) draw(first, end - first)
    }

    /** As formas do ano, por cima da terra e antes do mapa atual: pinta cada ponto com a mais alta e marca no estêncil onde há forma. */
    private fun fills2(v: View3D, st: Style, map: Map2, m: Mesh2, near: Float) {
        glActiveTexture(GL_TEXTURE0)
        // o ano anterior, ainda na tela enquanto o novo é feito, fica com as cores dele
        if (m.key == map.stretch(st.year2!!) || m.style == null) colors2(m, st, map.shapes[0].pool.size)
        glUseProgram(progFill2); common(progFill2, v)
        glBindTexture(GL_TEXTURE_2D, m.colors)
        glUniform1i(loc(progFill2, "uFills"), 0)
        glUniform1i(loc(progFill2, "uRows"), (map.shapes[0].pool.size + 1023) / 1024)
        glUniform1f(loc(progFill2, "uNear"), near)
        glStencilMask(NEW); glStencilFunc(GL_NOTEQUAL, NEW, NEW); glStencilOp(GL_KEEP, GL_KEEP, GL_REPLACE)
        glBindVertexArray(m.fills.vao)
        eachRun(v, m.fills) { first, count -> glDrawElements(GL_TRIANGLES, count, GL_UNSIGNED_INT, first * 4) }
        glStencilMask(0xFF)
    }

    /** as fronteiras do ano, por cima de tudo */
    private fun lines2(v: View3D, map: Map2, m: Mesh2, border: FloatArray, width: Float, near: Float) {
        val t = linesOf(map, m, v.r < FAR_R)
        glUseProgram(progLine2); common(progLine2, v)
        glUniform4fv(loc(progLine2, "uColor"), 1, border, 0)
        glUniform2f(loc(progLine2, "uWidths"), maxOf(1f, width), maxOf(1f, width * 1.3f))
        glUniform1f(loc(progLine2, "uDash"), 4f * v.density)
        glUniform2f(loc(progLine2, "uInner"), INNER_ALPHA * near, INNER_WIDTH)
        glBindVertexArray(t.vao)
        glBindBuffer(GL_ARRAY_BUFFER, t.buf)
        eachRun(v, t) { first, count ->
            for (k in 0..1) glVertexAttribPointer(k, 4, GL_SHORT, false, SIDE_BYTES, first * SIDE_BYTES + k * 8)
            glDrawArraysInstanced(GL_TRIANGLE_STRIP, 0, 4, count)
        }
        glBindVertexArray(0)
    }

    private fun useDetail(v: View3D, on: Boolean) {
        if (!on) {
            if (texDetail != 0) { glDeleteTextures(1, intArrayOf(texDetail), 0); texDetail = 0; detailAt = null; detail.reset() }
            return
        }
        val d = detail.update(v) ?: return
        if (texDetail == 0) { val a = IntArray(1); glGenTextures(1, a, 0); texDetail = a[0] }
        glBindTexture(GL_TEXTURE_2D, texDetail)
        android.opengl.GLUtils.texImage2D(GL_TEXTURE_2D, 0, d.bmp, 0)
        glGenerateMipmap(GL_TEXTURE_2D)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_LINEAR_MIPMAP_LINEAR)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_LINEAR)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_CLAMP_TO_EDGE)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_CLAMP_TO_EDGE)
        detailAt = d
        detailTexels = d.bmp.width / (d.du * 6.2831853f)
        d.bmp.recycle()
    }
    private var detailTexels = 1f

    /** satellite photo (equirectangular), read only while a theme that uses it is shown */
    private fun usePhoto(name: String?) {
        if (name == photoName) return
        photoName = name
        if (texPhoto != 0) { glDeleteTextures(1, intArrayOf(texPhoto), 0); texPhoto = 0 }
        if (name == null) return
        val max = IntArray(1); glGetIntegerv(GL_MAX_TEXTURE_SIZE, max, 0)
        val bmp = try {
            ctx.assets.open(name).use { android.graphics.BitmapFactory.decodeStream(it, null, android.graphics.BitmapFactory.Options().apply {
                inPreferredConfig = android.graphics.Bitmap.Config.RGB_565; inScaled = false
                inSampleSize = if (max[0] < 5400) 2 else 1
            }) }
        } catch (_: Exception) { null } ?: return
        val a = IntArray(1); glGenTextures(1, a, 0)
        glBindTexture(GL_TEXTURE_2D, a[0])
        android.opengl.GLUtils.texImage2D(GL_TEXTURE_2D, 0, bmp, 0)
        photoTexels = bmp.width / 6.2831853f
        bmp.recycle()
        glGenerateMipmap(GL_TEXTURE_2D)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_LINEAR_MIPMAP_LINEAR)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_LINEAR)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_REPEAT)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_CLAMP_TO_EDGE)
        texPhoto = a[0]
    }

    /** Yellow fill of the tapped unit of a historical map: only the chunks of that unit are drawn. */
    private fun drawFill(v: View3D, snap: Int, units: Set<Int>, rgb: FloatArray) {
        val m = data.fill(snap)
        val fill = fillVaos[snap] ?: run {
            val fillBufs = IntArray(2)
            val fillVao = genVao()
            glBindVertexArray(fillVao)
            val vb = ByteBuffer.allocateDirect(m.lonLat.size * 2).order(ByteOrder.nativeOrder())
            vb.asShortBuffer().put(m.lonLat); vb.position(0)
            fillBufs[0] = vbo(vb, m.lonLat.size * 2)
            glEnableVertexAttribArray(0)
            val ib = ByteBuffer.allocateDirect(m.idx.size * 2).order(ByteOrder.nativeOrder())
            ib.asShortBuffer().put(m.idx); ib.position(0)
            val a = IntArray(1); glGenBuffers(1, a, 0); fillBufs[1] = a[0]
            glBindBuffer(GL_ELEMENT_ARRAY_BUFFER, a[0]); glBufferData(GL_ELEMENT_ARRAY_BUFFER, m.idx.size * 2, ib, GL_STATIC_DRAW)
            intArrayOf(fillVao, 0, fillBufs[0], fillBufs[1]).also { fillVaos[snap] = it }
        }
        glUseProgram(progFill)
        common(progFill, v)
        glUniform4f(loc(progFill, "uColor"), rgb[0], rgb[1], rgb[2], if (rgb.size > 3) rgb[3] else 1f)
        glBindVertexArray(fill[0])
        glBindBuffer(GL_ARRAY_BUFFER, fill[2])
        for (c in m.chunkUnit.indices) {
            if (m.chunkUnit[c] !in units) continue
            glVertexAttribPointer(0, 2, GL_SHORT, false, 4, m.chunkVBase[c] * 4)
            glDrawElements(GL_TRIANGLES, m.chunkCount[c], GL_UNSIGNED_SHORT, m.chunkIBase[c] * 2)
        }
    }

    /** program -> uniform name -> location: asking the driver again on every draw cost more than the drawing itself */
    private val uniforms = HashMap<Int, HashMap<String, Int>>()

    private fun loc(p: Int, name: String): Int = uniforms.getOrPut(p) { HashMap() }.getOrPut(name) { glGetUniformLocation(p, name) }

    private fun common(p: Int, v: View3D) {
        glUniformMatrix3fv(loc(p, "uRot"), 1, false, v.rot, 0)
        glUniform1f(loc(p, "uR"), v.r)
        glUniform2f(loc(p, "uCenter"), v.cx, v.cy)
        glUniform2f(loc(p, "uViewport"), v.w.toFloat(), v.h.toFloat())
    }

    private fun lines(v: View3D, vao: Int, count: Int, unitTex: Int, always: Int, color: FloatArray, widthPx: Float, dashPx: Float = 0f, soft: Boolean = false) {
        glUseProgram(progLine)
        common(progLine, v)
        glUniform1f(loc(progLine, "uWidth"), maxOf(1f, widthPx))
        glUniform1i(loc(progLine, "uAlways"), always)
        glUniform1f(loc(progLine, "uDash"), dashPx)
        glUniform1i(loc(progLine, "uSoft"), if (soft) 1 else 0)
        glUniform4fv(loc(progLine, "uColor"), 1, color, 0)
        glActiveTexture(GL_TEXTURE1); glBindTexture(GL_TEXTURE_2D, unitTex)
        glUniform1i(loc(progLine, "uUnit"), 1)
        glBindVertexArray(vao)
        glDrawArraysInstanced(GL_TRIANGLE_STRIP, 0, 4, count)   // count = segments: one quad each
    }

    private fun rgba(c: Int) = floatArrayOf((c shr 16 and 0xFF) / 255f, (c shr 8 and 0xFF) / 255f, (c and 0xFF) / 255f, (c ushr 24) / 255f)

    private fun drawQuad(v: View3D, mode: Int, th: Theme) {
        glUseProgram(progBg)
        glUniform1f(loc(progBg, "uR"), v.r)
        glUniform2f(loc(progBg, "uCenter"), v.cx, v.cy)
        glUniform2f(loc(progBg, "uViewport"), v.w.toFloat(), v.h.toFloat())
        glUniform1i(loc(progBg, "uMode"), mode)
        glUniform1f(loc(progBg, "uPx"), v.density)
        glUniformMatrix3fv(loc(progBg, "uRot"), 1, false, v.rot, 0)
        glUniform3fv(loc(progBg, "uSea0"), 1, rgba(th.sea0), 0)
        glUniform3fv(loc(progBg, "uSea1"), 1, rgba(th.sea1), 0)
        glUniform3fv(loc(progBg, "uGlow"), 1, rgba(th.glow), 0)
        glUniform3fv(loc(progBg, "uRim"), 1, rgba(th.rim), 0)
        glUniform1f(loc(progBg, "uShade"), th.shade)
        glActiveTexture(GL_TEXTURE2); glBindTexture(GL_TEXTURE_2D, texPhoto)
        glUniform1i(loc(progBg, "uPhoto"), 2)
        glUniform1i(loc(progBg, "uHasPhoto"), if (texPhoto != 0) 1 else 0)
        glUniform1f(loc(progBg, "uTexels"), photoTexels)
        val d = detailAt
        glActiveTexture(GL_TEXTURE3); glBindTexture(GL_TEXTURE_2D, texDetail)
        glUniform1i(loc(progBg, "uDetail"), 3)
        glUniform1i(loc(progBg, "uHasDetail"), if (d != null && texDetail != 0 && detail.visible) 1 else 0)
        if (d != null) glUniform4f(loc(progBg, "uWin"), d.u, d.v, d.du, d.dv)
        glUniform1f(loc(progBg, "uDetTexels"), detailTexels)
        glBindVertexArray(vaoQuad)
        glDrawArrays(GL_TRIANGLE_STRIP, 0, 4)
    }

    // ---------- geometry ----------
    private fun loadGlobe() {
        val g = Pack.globe(ctx.assets.open("globe.bin").use { it.readBytes() })
        val pidF = FloatArray(g.nv) { (g.piece[it].toInt() and 0xFFFF).toFloat() }
        hit = HitData(FloatArray(g.nv * 3) { g.pos[it] / 32767f }, g.idx, pidF)

        vaoLand = genVao()
        glBindVertexArray(vaoLand)
        vbo(shortBuf(g.pos), g.nv * 6)
        glEnableVertexAttribArray(0); glVertexAttribPointer(0, 3, GL_SHORT, true, 6, 0)
        vbo(floatBuf(pidF), g.nv * 4); attrib(1, 1, 4, 0)
        ebo(intBuf(g.idx), g.ni * 4)
        landCount = g.ni

        vaoBorder = lineVao(g.segs)
        borderCount = g.segs.n
    }

    /** Border segments of a historical map, loaded the first time that map is shown (the 4 most recent stay loaded). */
    private fun snapLines(si: Int): IntArray = snapVaos[si] ?: run {
        val sg = Pack.segs(ctx.assets.open("hist/s${data.snapYears[si]}.bin").use { it.readBytes() })
        val bufs = IntArray(1)
        val vao = lineVao(sg, bufs)
        intArrayOf(vao, sg.n, bufs[0]).also { snapVaos[si] = it }
    }

    /** Segments given as floats (ax ay az bx by bz ...) on the unit sphere, drawn without the unit check. */
    private fun segsOf(f: FloatArray): Pack.Segs {
        val n = f.size / 6
        val s = ShortArray(n * 8)
        for (i in 0 until n) for (k in 0 until 6) s[i * 8 + k] = Pack.q16(f[i * 6 + k])
        return Pack.Segs(n, s)
    }

    private fun buildGraticule() {
        val segs = ArrayList<FloatArray>()
        fun xyz(lon: Double, lat: Double): FloatArray {
            val l = Math.toRadians(lon); val p = Math.toRadians(lat)
            return floatArrayOf((cos(p) * sin(l)).toFloat(), sin(p).toFloat(), (cos(p) * cos(l)).toFloat())
        }
        for (lon in -180 until 180 step 10) for (lat in -80 until 80 step 2) segs += xyz(lon.toDouble(), lat.toDouble()) + xyz(lon.toDouble(), lat + 2.0)
        for (lat in -80..80 step 10) for (lon in -180 until 180 step 2) segs += xyz(lon.toDouble(), lat.toDouble()) + xyz(lon + 2.0, lat.toDouble())
        val sg = segsOf(FloatArray(segs.size * 6).also { f -> segs.forEachIndexed { i, a -> System.arraycopy(a, 0, f, i * 6, 6) } })
        vaoGrat = lineVao(sg)
        gratCount = sg.n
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

    /** Instanced border lines: one instance per segment (A, B as normalized shorts, the two pieces as unsigned shorts),
     *  widened on screen into a quad by the line shader from the shared corners. [bufs], if given, receives the buffer name. */
    private fun lineVao(sg: Pack.Segs, bufs: IntArray? = null): Int {
        val vao = genVao()
        glBindVertexArray(vao)
        glBindBuffer(GL_ARRAY_BUFFER, cornerBuf)
        attrib(2, 1, 8, 0); attrib(3, 1, 8, 4)
        val vb = vbo(shortBuf(sg.data), sg.data.size * 2)
        glEnableVertexAttribArray(0); glVertexAttribPointer(0, 3, GL_SHORT, true, 16, 0); glVertexAttribDivisor(0, 1)
        glEnableVertexAttribArray(1); glVertexAttribPointer(1, 3, GL_SHORT, true, 16, 6); glVertexAttribDivisor(1, 1)
        glEnableVertexAttribArray(4); glVertexAttribPointer(4, 2, GL_UNSIGNED_SHORT, false, 16, 12); glVertexAttribDivisor(4, 1)
        glBindVertexArray(0)
        bufs?.let { it[0] = vb }
        return vao
    }

    // ---------- CPU copy for hit testing (tap on a country) ----------
    class HitData(private val pos: FloatArray, private val idx: IntArray, val piece: FloatArray) {
        private val ni = idx.size
        fun pieceAt(x: Double, y: Double, z: Double, allowed: (Int) -> Boolean): Int {
            var t = 0
            while (t < ni) {
                val a = idx[t]; val b = idx[t + 1]; val c = idx[t + 2]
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
            fun vkey(i: Int): Long {
                val x = Math.round(v(i, 0) * 1e6) + 1048576; val y = Math.round(v(i, 1) * 1e6) + 1048576; val z = Math.round(v(i, 2) * 1e6) + 1048576
                return (x shl 42) or (y shl 21) or z
            }
            val pairs = HashMap<Pair<Long, Long>, IntArray>()   // edge -> (uses, vertex a, vertex b)
            var t = 0
            while (t < ni) {
                val p = piece[idx[t]].toInt()
                if (allowed(p)) {
                    for (k in 0 until 3) {
                        val a = idx[t + k]; val b = idx[t + (k + 1) % 3]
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
        private fun v(i: Int, k: Int) = pos[i * 3 + k].toDouble()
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
    private fun floatBuf(a: FloatArray): FloatBuffer {
        val b = ByteBuffer.allocateDirect(a.size * 4).order(ByteOrder.nativeOrder()).asFloatBuffer()
        b.put(a); b.position(0); return b
    }
    private fun shortBuf(a: ShortArray): java.nio.ShortBuffer {
        val b = ByteBuffer.allocateDirect(a.size * 2).order(ByteOrder.nativeOrder()).asShortBuffer()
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
    private fun uploadTex(tex: Int, rgba: ByteArray, width: Int = rgba.size / 4) {
        glBindTexture(GL_TEXTURE_2D, tex)
        glPixelStorei(GL_UNPACK_ALIGNMENT, 1)
        val b = ByteBuffer.allocateDirect(rgba.size).order(ByteOrder.nativeOrder()); b.put(rgba); b.position(0)
        glTexImage2D(GL_TEXTURE_2D, 0, GL_RGBA8, width, rgba.size / 4 / width, 0, GL_RGBA, GL_UNSIGNED_BYTE, b)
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
        // stencil bits: 1 = land, NEW = covered by the new format
        private const val NEW = 0x80
        private const val SIDE_BYTES = Lines2.SIDE * 2
        /** com o globo menor que isto (raio em pixels), os pontos de longe bastam: o erro fica em meio pixel */
        /** as fronteiras de dentro de um império, contra as de fora: mais claras e mais finas */
        private const val INNER_ALPHA = 0.6f
        private const val INNER_WIDTH = 0.7f
        /** 0 = de longe, cada império um território só; 1 = de perto, os Estados dele. [r]: raio do globo em pixels */
        fun closeness(r: Float, density: Float): Float = ((r / density - 480f) / 340f).coerceIn(0f, 1f).let { it * it * (3 - 2 * it) }
        private const val FAR_R = 1000f
        private val NO_COLOR = FloatArray(4)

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
uniform vec4 uColor;
void main() { if (vZ < 0.0) discard; o = uColor; }"""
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
uniform float uAlpha;
void main() { if (vZ < 0.0) discard; o = vec4(vColor.rgb, uAlpha); }"""

        // Formato novo: cada vértice sabe a peça dele, e a cor dela vem de uma textura com 1024 peças por linha.
        private const val LONLAT = """
vec3 onSphere(vec2 ll) {   // lon/lat in 1/100 degree
    vec2 a = radians(ll * 0.01);
    return uRot * vec3(cos(a.y) * sin(a.x), sin(a.y), cos(a.y) * cos(a.x));
}
"""
        const val VS_FILL2 = "#version 300 es\n" + PROJ + LONLAT + """
layout(location = 0) in vec2 aLL;
layout(location = 1) in vec2 aPiece;   // low and high 16 bits
uniform mediump sampler2D uFills; uniform int uRows; uniform float uNear;
out float vZ; flat out vec4 vColor;
void main() {
    vec3 p = onSphere(aLL);
    vZ = p.z;
    int k = int(aPiece.x + 0.5) + int(aPiece.y + 0.5) * 65536;
    vColor = mix(texelFetch(uFills, ivec2(k % 1024, k / 1024 + uRows), 0), texelFetch(uFills, ivec2(k % 1024, k / 1024), 0), uNear);
    gl_Position = toClip(toScreen(p));
}"""
        const val FS_FILL2 = """#version 300 es
precision mediump float;
in float vZ; flat in vec4 vColor; out vec4 o;
void main() { if (vZ < 0.0) discard; o = vColor; }"""
        const val VS_LINE2 = "#version 300 es\n" + PROJ + LONLAT + """
layout(location = 0) in vec4 aEnds;   // lon, lat of A and of B
layout(location = 1) in vec4 aInfo;   // distance along the line at A and at B (1/100 degree), kind (0 firm, 1 dashed), 1 = inside an empire
layout(location = 2) in float aEnd;
layout(location = 3) in float aSide;
uniform vec2 uWidths; uniform highp float uDash; uniform vec2 uInner;   // opacity and width of the borders inside an empire
out float vZ; out float vT; flat out float vAlpha;
void main() {
    bool dashed = aInfo.z > 0.5;
    float w = dashed ? uWidths.y : uWidths.x;
    bool inner = aInfo.w > 0.5;
    vAlpha = inner ? uInner.x : 1.0;
    if (inner) w = max(1.0, w * uInner.y);
    vec3 A = onSphere(aEnds.xy); vec3 B = onSphere(aEnds.zw);
    vZ = min(A.z, B.z); vT = -1.0;
    if (vZ < 0.0 || vAlpha < 0.02) { gl_Position = vec4(3.0, 3.0, 0.0, 1.0); return; }
    vec2 sa = toScreen(A); vec2 sb = toScreen(B);
    vec2 d = sb - sa; float len = length(d);
    vec2 dir = len > 0.0001 ? d / len : vec2(1.0, 0.0);
    vec2 n = vec2(-dir.y, dir.x);
    vec2 p = mix(sa, sb, aEnd) + n * aSide * w * 0.5 + dir * (aEnd * 2.0 - 1.0) * w * 0.5;
    if (dashed) {   // the dashes run on across short segments
        float k = uR * radians(0.01);
        vT = mod(aInfo.x * k, uDash * 2.0) + aEnd * (aInfo.y - aInfo.x) * k;
    }
    gl_Position = toClip(p);
}"""
        const val FS_LINE2 = """#version 300 es
precision mediump float;
uniform vec4 uColor; uniform highp float uDash; in float vZ; in highp float vT; flat in float vAlpha; out vec4 o;
void main() {
    if (vZ < 0.0 || (vT >= 0.0 && mod(vT, uDash * 2.0) > uDash)) discard;
    o = vec4(uColor.rgb, uColor.a * vAlpha);
}"""
        val HI_RGB = floatArrayOf(0x5F / 255f, 0xA8 / 255f, 0xA0 / 255f)  // same as HI in AppModel: territory in the chosen filter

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
uniform vec4 uRing;
void main() {
    float r = length(gl_PointCoord - vec2(0.5)) * 2.0;
    if (r > 1.0) discard;
    if (vColor.a < 0.99) o = r > 0.55 ? vec4(0.96, 0.96, 0.98, 1.0) : vec4(vColor.rgb, 1.0);   // tapped: strong ring
    else o = r > 0.74 ? uRing : vec4(vColor.rgb, 1.0);
}"""

        const val VS_QUAD = """#version 300 es
layout(location = 0) in vec2 aPos;
void main() { gl_Position = vec4(aPos, 0.0, 1.0); }"""
        const val FS_BG = """#version 300 es
precision highp float;
uniform float uR; uniform vec2 uCenter; uniform vec2 uViewport; uniform int uMode; uniform float uPx;
uniform mat3 uRot; uniform sampler2D uPhoto; uniform int uHasPhoto; uniform float uTexels;
uniform sampler2D uDetail; uniform int uHasDetail; uniform vec4 uWin; uniform float uDetTexels;
uniform vec3 uSea0; uniform vec3 uSea1; uniform vec3 uGlow; uniform vec3 uRim; uniform float uShade;
out vec4 o;
void main() {
    vec2 p = vec2(gl_FragCoord.x, uViewport.y - gl_FragCoord.y);
    vec2 q = (p - uCenter) / uR;
    float d = length(q);
    if (uMode == 0) {
        if (d < 1.0) {
            float t = clamp(length(q - vec2(-0.16, -0.2)) / 1.05, 0.0, 1.0);
            vec3 c = mix(uSea0, uSea1, t);
            if (uHasPhoto == 1) {
                vec3 w = transpose(uRot) * vec3(q.x, -q.y, sqrt(max(0.0, 1.0 - d * d)));
                vec2 uv = vec2(atan(w.x, w.z) / 6.2831853 + 0.5, 0.5 - asin(clamp(w.y, -1.0, 1.0)) / 3.1415927);
                // mip level from the zoom: the automatic one breaks where the longitude wraps around
                c = textureLod(uPhoto, uv, max(0.0, log2(uTexels / max(uR, 1.0)))).rgb;
                if (uHasDetail == 1) {
                    // longitude wraps around: measure from the left edge of the window
                    vec2 t = vec2(fract(uv.x - uWin.x) / uWin.z, (uv.y - uWin.y) / uWin.w);
                    if (t.x <= 1.0 && t.y >= 0.0 && t.y <= 1.0) c = textureLod(uDetail, t, max(0.0, log2(uDetTexels / max(uR, 1.0)))).rgb;
                }
            }
            o = vec4(c, 1.0);
        } else if (d < 1.1) {
            o = vec4(uGlow, 0.35 * pow(1.0 - (d - 1.0) / 0.1, 2.0));
        } else discard;
    } else {
        float edge = uPx * 1.2 / uR;
        if (d < 1.0 - edge) {
            float t = clamp(length(q - vec2(-0.24, -0.3)) / 1.0, 0.0, 1.0);
            vec4 c;
            if (t < 0.5) c = vec4(1.0, 1.0, 1.0, 0.10 * (1.0 - t / 0.5));
            else if (t < 0.85) c = vec4(0.0, 0.0, 0.0, 0.22 * (t - 0.5) / 0.35);
            else c = vec4(0.0, 0.0, 0.0, 0.22 + 0.28 * (t - 0.85) / 0.15);
            c.a *= uShade;
            o = c;
        } else if (d < 1.0 + edge) {
            o = vec4(uRim, 0.45);
        } else discard;
    }
}"""
    }
}
