package br.erick.paises

/*
 * The satellite photo in high resolution: NASA's Blue Marble at 21600 x 10800, downloaded once (only if asked, in
 * Opções > Tema) and cut into tiles on the phone. When zoomed in, the part of the Earth on screen is put together
 * from those tiles and drawn over the small photo that comes with the app.
 */

import android.content.Context
import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.graphics.BitmapRegionDecoder
import android.graphics.Canvas
import android.graphics.Paint
import android.graphics.Rect
import android.os.Handler
import android.os.Looper
import android.util.LruCache
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import java.io.File
import java.net.HttpURLConnection
import java.net.URL
import java.util.concurrent.Executors
import java.util.concurrent.atomic.AtomicReference
import kotlin.math.PI
import kotlin.math.asin
import kotlin.math.atan2
import kotlin.math.ceil
import kotlin.math.floor
import kotlin.math.hypot
import kotlin.math.max
import kotlin.math.min
import kotlin.math.sqrt

private const val URL_HD = "https://assets.science.nasa.gov/content/dam/science/esd/eo/images/bmng/bmng-topography-bathymetry/december/world.topo.bathy.200412.3x21600x10800.jpg"
const val HD_MB = 30
private const val W = 21600
private const val H = 10800
private const val TILE = 1350
private const val COLS = W / TILE
private const val ROWS = H / TILE

sealed class HdState {
    object Absent : HdState()
    class Downloading(val percent: Int) : HdState()
    class Preparing(val percent: Int) : HdState()
    object Ready : HdState()
    class Failed(val why: String) : HdState()
}

object SatHd {
    var state by mutableStateOf<HdState>(HdState.Absent)
        private set
    private val main = Handler(Looper.getMainLooper())
    private fun set(s: HdState) { main.post { state = s } }
    private fun dir(ctx: Context) = File(ctx.noBackupFilesDir, "satelite-hd")
    private fun tmpDir(ctx: Context) = File(ctx.noBackupFilesDir, "satelite-hd.tmp")
    private fun part(ctx: Context) = File(ctx.cacheDir, "earth-hd.part")
    fun tile(ctx: Context, c: Int, r: Int) = File(dir(ctx), "${c}_$r.jpg")
    fun installed(ctx: Context) = File(dir(ctx), "ok").exists()

    fun init(ctx: Context) {
        if (state is HdState.Downloading || state is HdState.Preparing) return
        part(ctx).delete(); tmpDir(ctx).deleteRecursively()   // left by a download cut short
        if (installed(ctx)) state = HdState.Ready else if (state !is HdState.Failed) state = HdState.Absent
    }

    fun remove(ctx: Context) { dir(ctx).deleteRecursively(); state = HdState.Absent }

    fun download(context: Context) {
        if (state is HdState.Downloading || state is HdState.Preparing) return
        val ctx = context.applicationContext
        state = HdState.Downloading(0)
        Thread {
            val file = part(ctx)
            val tmp = tmpDir(ctx)
            try {
                fetch(file)
                cut(file, tmp)
                dir(ctx).deleteRecursively()
                if (!tmp.renameTo(dir(ctx))) throw IllegalStateException("não foi possível salvar")
                set(HdState.Ready)
            } catch (e: java.io.IOException) {
                set(HdState.Failed("Sem conexão ou sem espaço. Tente de novo."))
            } catch (e: Throwable) {
                set(HdState.Failed("Não foi possível preparar o mapa. Tente de novo."))
            } finally {
                file.delete(); tmp.deleteRecursively()
            }
        }.start()
    }

    private fun fetch(file: File) {
        val c = URL(URL_HD).openConnection() as HttpURLConnection
        c.connectTimeout = 20_000; c.readTimeout = 30_000
        try {
            if (c.responseCode != 200) throw java.io.IOException("HTTP ${c.responseCode}")
            val total = c.contentLengthLong
            var got = 0L; var last = -1
            c.inputStream.use { input ->
                file.outputStream().use { out ->
                    val buf = ByteArray(64 * 1024)
                    while (true) {
                        val n = input.read(buf); if (n < 0) break
                        out.write(buf, 0, n); got += n
                        val p = if (total > 0) (got * 100 / total).toInt() else 0
                        if (p != last) { last = p; set(HdState.Downloading(p)) }
                    }
                }
            }
            if (total > 0 && got != total) throw java.io.IOException("incompleto")
        } finally { c.disconnect() }
    }

    /** one band of the whole width at a time, so the whole picture is never in memory */
    private fun cut(file: File, out: File) {
        out.deleteRecursively(); out.mkdirs()
        set(HdState.Preparing(0))
        @Suppress("DEPRECATION")
        val dec = BitmapRegionDecoder.newInstance(file.path, false) ?: throw IllegalStateException("imagem")
        try {
            require(dec.width == W && dec.height == H)
            val opts = BitmapFactory.Options().apply { inPreferredConfig = Bitmap.Config.RGB_565 }
            for (r in 0 until ROWS) {
                val band = dec.decodeRegion(Rect(0, r * TILE, W, (r + 1) * TILE), opts) ?: throw IllegalStateException("imagem")
                for (c in 0 until COLS) {
                    val t = Bitmap.createBitmap(band, c * TILE, 0, TILE, TILE)
                    File(out, "${c}_$r.jpg").outputStream().use { if (!t.compress(Bitmap.CompressFormat.JPEG, 90, it)) throw java.io.IOException("gravação") }
                    if (t !== band) t.recycle()
                    set(HdState.Preparing((r * COLS + c + 1) * 100 / (ROWS * COLS)))
                }
                band.recycle()
            }
            File(out, "ok").writeText("1")
        } finally { dec.recycle() }
    }
}

/** a piece of the Earth ready to draw: the picture and where it goes (u, v of its corner and its size, 0..1) */
class Detail(val bmp: Bitmap, val u: Float, val v: Float, val du: Float, val dv: Float)

/** puts together, off the drawing thread, the part of the high resolution photo that is on screen */
class DetailLoader(private val ctx: Context, private val ready: () -> Unit) {
    /** window in source pixels (x may be negative or pass the edge), taken every [step] pixels */
    private data class Win(val x: Int, val y: Int, val w: Int, val h: Int, val step: Int)

    private val worker = Executors.newSingleThreadExecutor()
    private val cache = object : LruCache<String, Bitmap>(64 * 1024) { override fun sizeOf(key: String, value: Bitmap) = value.byteCount / 1024 }
    private val wanted = AtomicReference<Win?>(null)
    private val done = AtomicReference<Pair<Win, Detail>?>(null)
    private var asked: Win? = null
    private var shown: Win? = null

    /** forget what was on screen (new GL context, or another theme) */
    fun reset() {
        shown = null; asked = null; visible = false; wanted.set(null); done.set(null)
        worker.execute { cache.evictAll() }
    }

    /** whether the big piece should be drawn over the small photo in the last view asked */
    var visible = false
        private set

    /** called when drawing: asks for the piece for this view if what is shown no longer serves; returns a new one to upload */
    fun update(v: View3D): Detail? {
        val fresh = done.getAndSet(null)
        if (fresh != null) shown = fresh.first
        visible = request(v)
        return fresh?.second
    }

    /** the part of the Earth on screen, as longitudes and latitudes: west, east, south, north */
    private fun area(v: View3D): DoubleArray {
        val m = v.rot
        var lonC = 0.0; var west = 0.0; var east = 0.0; var south = 90.0; var north = -90.0
        fun sample(px: Double, py: Double, centre: Boolean) {
            var x = (px - v.cx) / v.r; var y = -(py - v.cy) / v.r
            val d = hypot(x, y)
            if (d > 1) { x /= d; y /= d }   // off the globe: its edge
            val z = sqrt(max(0.0, 1 - x * x - y * y))
            val wx = m[0] * x + m[1] * y + m[2] * z
            val wy = m[3] * x + m[4] * y + m[5] * z
            val wz = m[6] * x + m[7] * y + m[8] * z
            val lon = Math.toDegrees(atan2(wx, wz)); val lat = Math.toDegrees(asin(wy.coerceIn(-1.0, 1.0)))
            if (centre) lonC = lon
            val dl = Math.floorMod((lon - lonC + 540).toLong(), 360L) - 180 + (lon - lonC - floor(lon - lonC))
            west = min(west, dl); east = max(east, dl); south = min(south, lat); north = max(north, lat)
        }
        sample(v.cx.toDouble(), v.cy.toDouble(), true)
        for (i in 0..8) for (j in 0..16) sample(v.w * i / 8.0, v.h * j / 16.0, false)
        // a pole on screen: every longitude is there
        for (s in intArrayOf(1, -1)) {
            val px = v.cx + v.r * m[3] * s; val py = v.cy - v.r * m[4] * s
            if (m[5] * s > 0 && px >= 0 && px <= v.w && py >= 0 && py <= v.h) {
                west = -180.0; east = 180.0
                if (s > 0) north = 90.0 else south = -90.0
            }
        }
        return doubleArrayOf(lonC + west, lonC + east, south, north)
    }

    private fun request(v: View3D): Boolean {
        val perDeg = v.r * PI / 180
        // below this the small photo is as sharp
        if (perDeg <= 18) return false
        val tight = area(v)
        val scale = W / 360.0
        // room around it, so small moves need no new piece
        val mx = (tight[1] - tight[0]) * 0.1; val my = (tight[3] - tight[2]) * 0.1
        val x = floor((tight[0] - mx + 180) * scale).toInt()
        val y = floor((90 - min(90.0, tight[3] + my)) * scale).toInt().coerceIn(0, H - 1)
        val w = min(W, ceil((tight[1] - tight[0] + 2 * mx) * scale).toInt()).coerceAtLeast(1)
        val h = min(H - y, ceil((min(90.0, tight[3] + my) - max(-90.0, tight[2] - my)) * scale).toInt()).coerceAtLeast(1)
        var step = if (perDeg <= scale / 2) 2 else 1
        while (max(w, h) / step > 4096) step *= 2
        // too much of the Earth on screen: the piece would be no sharper than the small photo
        if (step > 2) return false
        val cur = shown
        if (cur != null) {
            // still good: everything on screen is inside it and its resolution is about right
            val x0 = (tight[0] + 180) * scale; val x1 = (tight[1] + 180) * scale
            val y0 = (90 - tight[3]) * scale; val y1 = (90 - tight[2]) * scale
            val cx = cur.x - Math.round((cur.x - x0) / W) * W
            val inside = (cur.w >= W || (x0 >= cx - 2 && x1 <= cx + cur.w + 2)) && y0 >= cur.y - 2 && y1 <= cur.y + cur.h + 2
            if (inside && cur.step <= step) return true
        }
        val win = Win(x, y, w, h, step)
        if (win != asked) {
            asked = win
            wanted.set(win)
            worker.execute(::work)
        }
        // until it arrives, what there is stays on screen
        return true
    }

    /** makes the latest window asked for; the ones it replaced are skipped */
    private fun work() {
        val win = wanted.getAndSet(null) ?: return
        try {
            val d = compose(win) ?: return
            done.set(win to d)
            ready()
        } catch (t: Throwable) {
            // without the big piece the small photo stays
            android.util.Log.w("SatHd", "window $win", t)
        }
    }

    private fun compose(win: Win): Detail? {
        val bw = max(1, win.w / win.step); val bh = max(1, win.h / win.step)
        val out = Bitmap.createBitmap(bw, bh, Bitmap.Config.RGB_565)
        val canvas = Canvas(out)
        val paint = Paint(Paint.FILTER_BITMAP_FLAG)
        val k = 1f / win.step
        for (r in win.y / TILE..min(ROWS - 1, (win.y + win.h - 1) / TILE)) {
            for (c in Math.floorDiv(win.x, TILE)..Math.floorDiv(win.x + win.w - 1, TILE)) {
                val col = Math.floorMod(c, COLS)
                val key = "${col}_${r}_${win.step}"
                val tile = cache.get(key) ?: BitmapFactory.decodeFile(SatHd.tile(ctx, col, r).path, BitmapFactory.Options().apply {
                    inPreferredConfig = Bitmap.Config.RGB_565; inSampleSize = win.step
                })?.also { cache.put(key, it) } ?: return null
                val left = (c * TILE - win.x) * k; val top = (r * TILE - win.y) * k
                canvas.drawBitmap(tile, null, android.graphics.RectF(left, top, left + TILE * k, top + TILE * k), paint)
            }
        }
        return Detail(out, win.x.toFloat() / W, win.y.toFloat() / H, (bw * win.step).toFloat() / W, (bh * win.step).toFloat() / H)
    }
}
