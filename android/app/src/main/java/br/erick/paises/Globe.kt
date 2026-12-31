package br.erick.paises

import android.animation.ValueAnimator
import android.annotation.SuppressLint
import android.content.Context
import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Paint
import android.graphics.Path
import android.graphics.RectF
import android.graphics.Typeface
import android.opengl.GLSurfaceView
import android.util.LruCache
import android.view.Choreographer
import android.view.GestureDetector
import android.view.MotionEvent
import android.view.ViewConfiguration
import android.view.View
import android.widget.FrameLayout
import javax.microedition.khronos.egl.EGL10
import javax.microedition.khronos.egl.EGLConfig
import javax.microedition.khronos.egl.EGLDisplay
import kotlin.math.PI
import kotlin.math.abs
import kotlin.math.acos
import kotlin.math.asin
import kotlin.math.atan2
import kotlin.math.cos
import kotlin.math.exp
import kotlin.math.hypot
import kotlin.math.ln
import kotlin.math.max
import kotlin.math.min
import kotlin.math.pow
import kotlin.math.sin
import kotlin.math.sqrt

const val MAX_ZOOM = 80.0

/** Orthographic camera looking at (lon0, lat0). */
class Camera {
    var lon0 = -40.0
    var lat0 = 10.0
    var zoom = 1.0
    var baseR = 300.0
    var cx = 0.0
    var cy = 0.0
    var w = 1
    var h = 1
    val r get() = baseR * zoom

    private var m = DoubleArray(9)
    fun update() {
        val l = Math.toRadians(lon0); val p = Math.toRadians(lat0)
        val cl = cos(l); val sl = sin(l); val cp = cos(p); val sp = sin(p)
        // rows of the rotation: world (x right, y up, z towards viewer at lon=lat=0) -> view
        m = doubleArrayOf(
            cl, 0.0, -sl,
            -sl * sp, cp, -cl * sp,
            sl * cp, sp, cl * cp,
        )
    }

    /** column-major mat3 for GLSL */
    fun glRot() = floatArrayOf(
        m[0].toFloat(), m[3].toFloat(), m[6].toFloat(),
        m[1].toFloat(), m[4].toFloat(), m[7].toFloat(),
        m[2].toFloat(), m[5].toFloat(), m[8].toFloat(),
    )

    /** out = screen x, screen y, view z (z < 0: far side) */
    fun project(lon: Double, lat: Double, out: DoubleArray) {
        val l = Math.toRadians(lon); val p = Math.toRadians(lat)
        val x = cos(p) * sin(l); val y = sin(p); val z = cos(p) * cos(l)
        val vx = m[0] * x + m[1] * y + m[2] * z
        val vy = m[3] * x + m[4] * y + m[5] * z
        val vz = m[6] * x + m[7] * y + m[8] * z
        out[0] = cx + vx * r; out[1] = cy - vy * r; out[2] = vz
    }

    /** screen point -> world xyz on the unit sphere, or null outside the globe */
    fun unprojectXYZ(sx: Double, sy: Double): DoubleArray? {
        val vx = (sx - cx) / r; val vy = (cy - sy) / r
        val d = vx * vx + vy * vy
        if (d > 1) return null
        val vz = sqrt(1 - d)
        return doubleArrayOf(
            m[0] * vx + m[3] * vy + m[6] * vz,
            m[1] * vx + m[4] * vy + m[7] * vz,
            m[2] * vx + m[5] * vy + m[8] * vz,
        )
    }

    fun unproject(sx: Double, sy: Double): DoubleArray? {
        val w = unprojectXYZ(sx, sy) ?: return null
        return doubleArrayOf(Math.toDegrees(atan2(w[0], w[2])), Math.toDegrees(asin(w[1].coerceIn(-1.0, 1.0))))
    }
}

fun angularDistance(lon1: Double, lat1: Double, lon2: Double, lat2: Double): Double {
    val a = Math.toRadians(lat1); val b = Math.toRadians(lat2); val dl = Math.toRadians(lon2 - lon1)
    val c = sin(a) * sin(b) + cos(a) * cos(b) * cos(dl)
    return acos(c.coerceIn(-1.0, 1.0))
}

/** One label to draw over the globe. */
class LabelItem(
    val key: String, val name: String, val flag: String, val lon: Double, val lat: Double,
    val sr: Double, val dot: Boolean, val top: Boolean, val missed: Boolean,
    val sub: String? = null,      // second line (History: who the place belongs to)
    val info: List<Pair<String, String>>? = null,   // History: rows shown when the label's arrow is opened
    val years: String? = null,    // History: the years the territory has this name ("1822–1889"), under the name
    val span: Int = 0,            // History: −1 = only from afar (an empire as one territory), 1 = only from close by (a state inside it), 0 = always
)

/** A city of the History layer: shown from the year it was founded until [end] (destroyed or abandoned);
 *  [yearText] replaces the plain year when the date is approximate or traditional ("c. 1100"). */
class City(val name: String, val year: Int, val lon: Double, val lat: Double, val end: Int = Int.MAX_VALUE, val yearText: String? = null, val place: Boolean = false)

/** A historical event of the History layer (assets/events.json, years from Wikipedia/Wikidata); [recent] = it happened in the chosen year;
 *  [kind] = its type (EVENT_KINDS); [wiki] = "pt:Título" or "en:Title" of its Wikipedia article; [prio] = how many Wikipedias have it */
class HistEvent(
    val name: String, val year: Int, val lon: Double, val lat: Double, val recent: Boolean = false,
    val kind: String = "", val wiki: String? = null, val place: String? = null, val prio: Int = 0,
    /** day of the year as month * 100 + day (0 = not known) */
    val day: Int = 0,
    /** it is of the very year on the ruler (on a stop of many years every event is [recent], but none of them is this) */
    val chosen: Boolean = false,
    /** summary in Portuguese, written from the article, for one that exists only in English (null = the article's own) */
    val text: String? = null,
) {
    /** how much it weighs on the globe: its reach (Wikipedias), twice in the chosen year when it is of international reach (p >= 25); a national landmark (p 18-24) never gets that boost, so it shows only from Muitos on (or zoomed in), half for a birth or death */
    val score get() = prio * (if (chosen && prio >= NATIONAL_PRIO) 2.0 else 1.0) / (if (kind == "pes") 2 else 1)
    fun at(recent: Boolean, chosen: Boolean = false) = HistEvent(name, year, lon, lat, recent, kind, wiki, place, prio, day, chosen, text)
}

/** below this reach (Wikipedias) an event is national or regional: shown from "Muitos" on, at any zoom (the one that decides the boost of the chosen year and the room for its text too) */
const val NATIONAL_PRIO = 25

/** by level of detail (0 few ... 4 all), at zoom 1: the lowest [HistEvent.score] that shows (low levels only what matters to
 *  the whole world, high ones also what matters to a country or a region) and how many at most, so the map is not crowded.
 *  Zooming in lowers the first and raises the second (by the square of the zoom). "Todos" has neither */
private val EVENT_MIN_SCORE = intArrayOf(60, 42, 25, 14, 0)
private val EVENT_MAX_SHOWN = intArrayOf(6, 10, 18, 35, Int.MAX_VALUE)
val EVENT_DETAIL_NAMES = arrayOf("Poucos", "Alguns", "Médios", "Muitos", "Todos")
/** the same ruler for the cities and the ancient places: the zoom from which they show, by level of detail */
private val CITY_MIN_ZOOM = doubleArrayOf(2.0, 1.4, 0.0, 0.0, 0.0)
private val PLACE_MIN_ZOOM = doubleArrayOf(3.0, 2.4, 1.8, 1.3, 0.0)

/** places an event text tries, in order: side of the point (1 right, -1 left, 0 centred) and rows of 17 dp under (+) or over (-) it */
private val EVENT_SPOTS = listOf(1 to 0, 0 to 1, 0 to -1, -1 to 0, 1 to 1, -1 to 1, 1 to -1, -1 to -1, 0 to 2, 0 to -2)
/** types of events: code to (name, colour) */
val EVENT_KINDS = linkedMapOf(
    "pol" to ("Político" to 0xFF3D8BD4.toInt()),
    "mil" to ("Guerra e batalha" to 0xFFD0574E.toInt()),
    "dip" to ("Tratado e diplomacia" to 0xFF9B72CF.toInt()),
    "soc" to ("Revolução e sociedade" to 0xFFE58A2E.toInt()),
    "dis" to ("Desastre" to 0xFF35A86B.toInt()),
    "pes" to ("Pessoa" to 0xFFC9B037.toInt()),
    "esp" to ("Esporte e Olimpíadas" to 0xFF2FB5B0.toInt()),
    "" to ("Evento histórico" to 0xFFE39A4C.toInt()),
)

/** One person on a ruler card: [photo] = file name of the portrait on Wikimedia Commons (from the person's Wikidata item, matched
 *  to our leader by name and dates), [wiki] = "en:Title" or "pt:Título" of the person's article */
class LeaderPerson(val name: String, val title: String, val years: String, val photo: String?, val wiki: String?,
    /** the territory and post ("h" head of state, "l" leader) and the 31 Decembers of this term, to find who came before and after */
    val unit: String, val key: String, val first: Int, val last: Int)
/** A ruler card of the History layer (like the TimeMap atlas): the head of state and, when it is someone else, the head of government */
class LeaderCard(val people: List<LeaderPerson>, val place: String, val lon: Double, val lat: Double, val sr: Double)

/** small square portrait from Wikimedia Commons (Special:FilePath scales it on the server); null when it cannot be read */
private fun md5hex(t: String): String =
    java.security.MessageDigest.getInstance("MD5").digest(t.toByteArray(Charsets.UTF_8)).joinToString("") { "%02x".format(it.toInt() and 0xFF) }

private fun httpBytes(url0: String): ByteArray? {
    var url = url0
    repeat(4) {
        val c = java.net.URL(url).openConnection() as java.net.HttpURLConnection
        try {
            c.instanceFollowRedirects = false
            c.connectTimeout = 6000; c.readTimeout = 8000
            c.setRequestProperty("User-Agent", "PaisesDoMundo/1.0 (Android; github.com/erickalv/paises-do-mundo)")
            val code = c.responseCode
            if (code in 300..399) { url = c.getHeaderField("Location")?.let { java.net.URL(java.net.URL(url), it).toString() }?.takeIf { it.startsWith("https://") } ?: return null; return@repeat }
            if (code != 200) return null
            return c.inputStream.use { it.readBytes() }
        } finally { c.disconnect() }
    }
    return null
}

/** Portrait from Wikimedia Commons, kept on disk (cacheDir/lp) so it shows at once the next time. The thumbnail is read straight
 *  from upload.wikimedia.org (its path comes from the MD5 of the file name), which saves the redirect of Special:FilePath; that
 *  one is still the fallback. Only the standard thumbnail widths are served (other widths get HTTP 429). */
fun commonsThumb(file: String, px: Int, cacheDir: java.io.File?): Bitmap? {
    val name = file.replace(' ', '_')
    val h = md5hex(name)
    val w = if (px <= 120) 120 else 250
    val disk = cacheDir?.let { java.io.File(it, if (w == 120) "lp/$h" else "lp/$h-$w") }
    if (disk != null && disk.isFile) BitmapFactory.decodeFile(disk.path)?.let { return it }
    val enc = java.net.URLEncoder.encode(name, "UTF-8").replace("+", "%20")
    val ext = name.substringAfterLast('.', "").lowercase()
    val suffix = when (ext) { "svg" -> ".png"; "tif", "tiff" -> ".jpg"; "jpg", "jpeg", "png", "gif", "webp" -> ""; else -> null }
    val direct = suffix?.let { "https://upload.wikimedia.org/wikipedia/commons/thumb/${h[0]}/${h.substring(0, 2)}/$enc/${w}px-$enc$it" }
    var bytes = direct?.let { try { httpBytes(it) } catch (_: Exception) { null } }
    var bmp = bytes?.let { BitmapFactory.decodeByteArray(it, 0, it.size) }
    if (bmp == null) {
        // small originals have no thumbnail of that width; Special:FilePath then gives the original
        bytes = try { httpBytes("https://commons.wikimedia.org/wiki/Special:FilePath/$enc?width=$w") } catch (_: Exception) { null }
        bmp = bytes?.let { BitmapFactory.decodeByteArray(it, 0, it.size) }
    }
    // written aside and renamed: the map and the card may ask for the same portrait at once
    if (bmp != null && bytes != null && disk != null) try {
        disk.parentFile?.mkdirs()
        val tmp = java.io.File.createTempFile("lpt", null, disk.parentFile)
        tmp.writeBytes(bytes)
        if (!tmp.renameTo(disk)) tmp.delete()
    } catch (_: Exception) {}
    return bmp
}

interface GlobeListener {
    fun labels(): List<LabelItem>
    fun cities(): List<City> = emptyList()
    fun events(): List<HistEvent> = emptyList()
    fun eventDetail(): Int = 3
    fun labelMode(): Int                    // 0 game, 1 revealed (practice), 2 history
    /** comparing two years: names of the left side and where the curtain is (fraction of the width), else null */
    fun before(): Pair<List<LabelItem>, Float>? = null
    fun histFlags(): Boolean = false        // History tab: a small flag above each name (option, like an atlas)
    fun onTap(lon: Double, lat: Double, sx: Float, sy: Float)
    fun onInfo(item: LabelItem) {}
    fun onEvent(e: HistEvent) {}
    fun leaders(): List<LeaderCard> = emptyList()
    fun leaderPhotos(): Boolean = true
    fun onLeader(p: LeaderPerson, card: LeaderCard) {}
    /** a voyage on the globe reached its stop number [i] (0 = the start) */
    fun onVoyageStop(i: Int) {}
    /** the model still has a voyage open (else the globe drops its own) */
    fun hasVoyage(): Boolean = false
}

@SuppressLint("ViewConstructor")
class GlobeHost(context: Context, val data: GeoData) : FrameLayout(context) {
    val cam = Camera()
    val renderer = GlobeRenderer(context, data)
    private val gl = GLSurfaceView(context)
    private val labelsView = LabelsView(context, this)
    var listener: GlobeListener? = null
    private val density = resources.displayMetrics.density

    var autoRotate = true
    /** radius of the globe as a share of the screen width (above 0.5 it bleeds past the sides) */
    var widthFill = 0.47
        set(v) { if (v != field) { field = v; relayout(false) } }
    private var autoResumeAt = 0L
    var topInset = 0f
        private set
    /** History: the column of buttons at the side of the globe, in this view's pixels: names keep out from under it */
    var sideButtons = android.graphics.RectF()
        set(v) { if (v != field) { field = v; redraw() } }
    private var bottomInset = 0f
    private var cyTarget = 0.0

    init {
        gl.setEGLContextClientVersion(3)
        gl.setEGLConfigChooser(MsaaChooser())
        gl.preserveEGLContextOnPause = true
        gl.setRenderer(renderer)
        renderer.requestRender = { gl.requestRender() }
        gl.renderMode = GLSurfaceView.RENDERMODE_WHEN_DIRTY
        addView(gl, LayoutParams(LayoutParams.MATCH_PARENT, LayoutParams.MATCH_PARENT))
        addView(labelsView, LayoutParams(LayoutParams.MATCH_PARENT, LayoutParams.MATCH_PARENT))
        cam.update()
    }

    fun onResume() = gl.onResume()
    fun onPause() = gl.onPause()

    override fun onSizeChanged(w: Int, h: Int, oldw: Int, oldh: Int) {
        super.onSizeChanged(w, h, oldw, oldh)
        cam.w = w; cam.h = h
        relayout(true)
    }

    /** Space taken by the UI above and below the globe, in pixels. */
    fun setInsets(top: Float, bottom: Float) {
        if (top == topInset && bottom == bottomInset) return
        topInset = top; bottomInset = bottom
        relayout(false)
    }

    private fun relayout(snap: Boolean) {
        if (cam.w <= 1) return
        val bottom = if (bottomInset > topInset + 160 * density) bottomInset else cam.h.toFloat()
        val avail = max(120f * density, bottom - topInset)
        cam.baseR = min(cam.w * widthFill, avail * 0.49.toDouble())
        cam.cx = cam.w / 2.0
        cyTarget = topInset + avail / 2.0
        if (snap) cam.cy = cyTarget
        kick()
    }

    fun applyStyle(s: Style) {
        renderer.style.set(s)
        redraw()
    }

    fun redraw() {
        cam.update()
        renderer.view.set(View3D(cam.glRot(), cam.r.toFloat(), cam.cx.toFloat(), cam.cy.toFloat(), cam.w, cam.h, density, cam.zoom.toFloat()))
        gl.requestRender()
        labelsView.invalidate()
    }

    // ---------- print for reports ----------
    /**
     * Print of the whole screen: the Compose UI and labels are drawn into a bitmap, and the globe (a separate GL surface,
     * which that drawing leaves black or empty) is copied with PixelCopy and put underneath.
     */
    fun capture(window: android.view.Window, done: (Bitmap?) -> Unit) {
        val main = android.os.Handler(android.os.Looper.getMainLooper())
        val root = window.decorView
        val ui = try {
            if (root.width <= 0 || root.height <= 0) null
            else Bitmap.createBitmap(root.width, root.height, Bitmap.Config.ARGB_8888).also { root.draw(Canvas(it)) }
        } catch (_: Throwable) { null }
        if (gl.width <= 0 || gl.height <= 0) { done(ui?.let { shrink(it) }); return }
        val glb = Bitmap.createBitmap(gl.width, gl.height, Bitmap.Config.ARGB_8888)
        val loc = IntArray(2); gl.getLocationInWindow(loc)
        try {
            android.view.PixelCopy.request(gl, glb, { res ->
                val g = if (res == android.view.PixelCopy.SUCCESS) glb else null
                Thread {
                    val out = try { merge(ui, g, loc[0], loc[1])?.let { shrink(it) } } catch (_: Throwable) { null }
                    main.post { done(out) }
                }.start()
            }, main)
        } catch (_: Throwable) { done(ui?.let { shrink(it) }) }
    }

    private fun merge(ui: Bitmap?, g: Bitmap?, ox: Int, oy: Int): Bitmap? {
        if (ui == null || g == null) return ui ?: g
        val w = ui.width; val h = ui.height
        val up = IntArray(w * h); ui.getPixels(up, 0, w, 0, 0, w, h)
        val gw = g.width; val gh = g.height
        val gp = IntArray(gw * gh); g.getPixels(gp, 0, gw, 0, 0, gw, gh)
        val black = 0xFF000000.toInt()
        for (y in 0 until h) {
            val gy = y - oy
            if (gy < 0 || gy >= gh) continue
            for (x in 0 until w) {
                val gx = x - ox
                if (gx < 0 || gx >= gw) continue
                val i = y * w + x
                val o = up[i]
                val a = o ushr 24
                if (a == 255 && o != black) continue
                val q = gp[gy * gw + gx]
                up[i] = if (a == 0 || o == black) q else {
                    fun ch(sh: Int) = (((o shr sh) and 0xFF) * a + ((q shr sh) and 0xFF) * (255 - a)) / 255
                    black or (ch(16) shl 16) or (ch(8) shl 8) or ch(0)
                }
            }
        }
        ui.setPixels(up, 0, w, 0, 0, w, h)
        return ui
    }

    private fun shrink(b: Bitmap): Bitmap =
        if (b.width <= 1080) b else Bitmap.createScaledBitmap(b, 1080, (b.height * 1080L / b.width).toInt(), true)

    // ---------- animation ----------
    private var fly: Fly? = null
    private var inertiaVx = 0.0
    private var inertiaVy = 0.0
    private var running = false
    private var lastFrame = 0L
    private var touching = false

    private class Fly(val t0: Long, val dur: Long, val lon0: Double, val lat0: Double, val lon1: Double, val lat1: Double, val z0: Double, val z1: Double, val bump: Double)

    private val frameCb = object : Choreographer.FrameCallback {
        override fun doFrame(nanos: Long) {
            val now = nanos / 1_000_000
            val dt = if (lastFrame == 0L) 16.0 else min(64.0, (now - lastFrame).toDouble())
            lastFrame = now
            var anim = false
            if (abs(cam.cy - cyTarget) > 0.5) { cam.cy += (cyTarget - cam.cy) * min(1.0, dt / 120.0); anim = true } else cam.cy = cyTarget
            val f = fly
            if (f != null) {
                val k = min(1.0, (now - f.t0).toDouble() / f.dur)
                val e = if (k < 0.5) 4 * k * k * k else 1 - (-2 * k + 2).pow(3) / 2
                val c = slerp(f.lon0, f.lat0, f.lon1, f.lat1, e)
                cam.lon0 = c[0]; cam.lat0 = c[1]
                cam.zoom = exp(ln(f.z0) + (ln(f.z1) - ln(f.z0)) * e) * (1 - f.bump * sin(PI * e))
                if (k >= 1) fly = null
                anim = true
            } else if (hypot(inertiaVx, inertiaVy) > 0.01 && !touching) {
                rotateBy(inertiaVx * dt, inertiaVy * dt)
                val decay = 0.955.pow(dt / 16)
                inertiaVx *= decay; inertiaVy *= decay
                anim = true
            } else if (autoRotate && voyage == null && ValueAnimator.areAnimatorsEnabled() && !touching && System.currentTimeMillis() > autoResumeAt) {
                cam.lon0 -= dt * 0.006
                anim = true
            }
            if (voyage != null && (listener?.labelMode() != 2 || listener?.hasVoyage() != true)) { voyage = null; voyageStop = -1 }   // left the History tab
            val v = voyage
            if (v != null) {
                val t = voyageNow()
                val st = if (t < v.t0) 0 else v.stop(t)
                if (st != voyageStop) { voyageStop = st; listener?.onVoyageStop(st) }
                if (!v.finished(t)) {
                    anim = true
                    if (f == null && !touching && t >= v.t0) {
                        // the camera glides after the ship
                        val pos = v.position(t)
                        val c = greatCircle(cam.lon0, cam.lat0, pos[0], pos[1], min(1.0, 0.05 * dt / 16))
                        cam.lon0 = c[0]; cam.lat0 = c[1]
                    }
                }
            }
            redraw()
            if (anim || touching) Choreographer.getInstance().postFrameCallback(this) else { running = false; lastFrame = 0 }
        }
    }

    fun kick() {
        if (!running) { running = true; lastFrame = 0; Choreographer.getInstance().postFrameCallback(frameCb) }
    }

    fun pauseAutoRotate(ms: Long) { autoResumeAt = System.currentTimeMillis() + ms }

    // ---------- voyages (History tab): a route drawn stop by stop, the camera following the ship ----------
    var voyage: VoyageRun? = null
        private set
    private var voyageStop = -1
    fun voyageNow() = System.nanoTime() / 1_000_000

    fun startVoyage(route: VoyageRoute) {
        val first = route.pts.first()
        val animate = ValueAnimator.areAnimatorsEnabled()
        // a moment for the camera to arrive at the first stop before the ship leaves
        voyage = VoyageRun(route, voyageNow() + if (animate) 1100 else 0, animate)
        voyageStop = -1
        inertiaVx = 0.0; inertiaVy = 0.0
        flyTo(first.lon, first.lat, 1.6)
        kick(); redraw()
    }

    fun stopVoyage() { voyage = null; voyageStop = -1; redraw() }

    fun flyTo(lon: Double, lat: Double, zoom: Double, durMs: Long? = null) {
        val dist = angularDistance(cam.lon0, cam.lat0, lon, lat)
        val t0 = System.nanoTime() / 1_000_000
        fly = Fly(t0, durMs ?: min(1500.0, 600 + dist * 420).toLong(), cam.lon0, cam.lat0, lon, lat, cam.zoom, zoom, min(0.45, dist / PI * 0.7))
        inertiaVx = 0.0; inertiaVy = 0.0
        pauseAutoRotate(5000)
        kick()
    }

    /** Zoom that frames an entity, like the web version. */
    fun zoomFor(e: Entity): Double {
        val minDim = min(cam.w.toDouble(), cyTarget * 2)
        var theta = 0.03
        e.bounds?.let { b ->
            val dLon = if (b[2] >= b[0]) b[2] - b[0] else b[2] + 360 - b[0]
            val midLat = Math.toRadians((b[1] + b[3]) / 2)
            theta = Math.toRadians(max(dLon * cos(midLat), b[3] - b[1]))
        }
        theta = max(theta, 0.004)
        val z = (0.28 * minDim / theta) / cam.baseR
        // small places get more zoom so islands are visible as shapes
        return z.coerceIn(1.0, if (e.area < 30000) 12.0 else 4.0)
    }

    private fun slerp(lon0: Double, lat0: Double, lon1: Double, lat1: Double, t: Double): DoubleArray {
        fun xyz(lon: Double, lat: Double): DoubleArray {
            val l = Math.toRadians(lon); val p = Math.toRadians(lat)
            return doubleArrayOf(cos(p) * sin(l), sin(p), cos(p) * cos(l))
        }
        val a = xyz(lon0, lat0); val b = xyz(lon1, lat1)
        val d = acos((a[0] * b[0] + a[1] * b[1] + a[2] * b[2]).coerceIn(-1.0, 1.0))
        if (d < 1e-6) return doubleArrayOf(lon1, lat1)
        val s = sin(d)
        val ka = sin((1 - t) * d) / s; val kb = sin(t * d) / s
        val x = a[0] * ka + b[0] * kb; val y = a[1] * ka + b[1] * kb; val z = a[2] * ka + b[2] * kb
        return doubleArrayOf(Math.toDegrees(atan2(x, z)), Math.toDegrees(asin(y.coerceIn(-1.0, 1.0))))
    }

    /** moves the globe with the finger: sideways it turns faster near the poles, so the point stays under it */
    private fun rotateBy(dx: Double, dy: Double) {
        val k = 180 / PI / cam.r
        cam.lon0 -= dx * k / max(0.35, cos(Math.toRadians(cam.lat0)))
        cam.lat0 = (cam.lat0 + dy * k).coerceIn(-89.0, 89.0)
    }

    // ---------- gestures ----------
    private val slop = ViewConfiguration.get(context).scaledTouchSlop.toFloat()
    /** the last two-finger frame: distance and middle point */
    private var span = 0f
    private var midX = 0f
    private var midY = 0f
    /** this touch had two fingers: no drag, fling or tap from what is left of it */
    private var multi = false
    private var twoTapAt = 0L
    private var twoTapTravel = 0f
    /** double tap held and dragged: one-finger zoom */
    private var holdY = 0f
    private var holdZoom = 1.0
    private var holdDragged = false

    /** zooms by [f] keeping the place under (x0, y0) under (x1, y1), so the globe follows the fingers */
    private fun zoomAt(f: Double, x0: Double, y0: Double, x1: Double, y1: Double) {
        cam.update()
        val near = hypot(x0 - cam.cx, y0 - cam.cy) < cam.r * 0.8
        val ll = if (near) cam.unproject(x0, y0) else null
        cam.zoom = (cam.zoom * f).coerceIn(0.8, MAX_ZOOM)
        if (ll == null) { rotateBy(x1 - x0, y1 - y0); return }
        val p = DoubleArray(3)
        repeat(3) {
            cam.update()
            cam.project(ll[0], ll[1], p)
            if (p[2] > 0) rotateBy(x1 - p[0], y1 - p[1])
        }
    }

    private fun zoomStep(x: Float, y: Float, f: Double) {
        val ll = cam.unproject(x.toDouble(), y.toDouble()) ?: doubleArrayOf(cam.lon0, cam.lat0)
        flyTo(ll[0], ll[1], (cam.zoom * f).coerceIn(0.8, MAX_ZOOM), 350)
    }

    private val gestures = GestureDetector(context, object : GestureDetector.SimpleOnGestureListener() {
        override fun onDown(e: MotionEvent): Boolean {
            fly = null; inertiaVx = 0.0; inertiaVy = 0.0
            return true
        }
        override fun onScroll(e1: MotionEvent?, e2: MotionEvent, dx: Float, dy: Float): Boolean {
            if (!multi) rotateBy(-dx.toDouble(), -dy.toDouble())
            return true
        }
        override fun onFling(e1: MotionEvent?, e2: MotionEvent, vx: Float, vy: Float): Boolean {
            if (multi) return false
            val top = 6000.0 * resources.displayMetrics.density / 2.75
            val k = min(1.0, top / max(1.0, hypot(vx.toDouble(), vy.toDouble()))) / 1000.0
            inertiaVx = vx * k; inertiaVy = vy * k
            return true
        }
        override fun onSingleTapConfirmed(e: MotionEvent): Boolean {
            labelsView.infoAt(e.x, e.y)?.let { labelsView.toggle(it); return true }
            labelsView.eventAt(e.x, e.y)?.let { listener?.onEvent(it); return true }
            labelsView.leaderAt(e.x, e.y)?.let { (p, c) -> listener?.onLeader(p, c); return true }
            if (labelsView.inPanel(e.x, e.y)) return true
            val ll = cam.unproject(e.x.toDouble(), e.y.toDouble())
            if (ll != null) listener?.onTap(ll[0], ll[1], e.x, e.y)
            return true
        }
        override fun onDoubleTapEvent(e: MotionEvent): Boolean {
            when (e.actionMasked) {
                MotionEvent.ACTION_DOWN -> { holdY = e.y; holdZoom = cam.zoom; holdDragged = false }
                MotionEvent.ACTION_MOVE -> {
                    if (!holdDragged && abs(e.y - holdY) > slop) holdDragged = true
                    // down zooms in, up zooms out
                    if (holdDragged && !multi) cam.zoom = (holdZoom * exp((e.y - holdY) / (140.0 * resources.displayMetrics.density))).coerceIn(0.8, MAX_ZOOM)
                }
                MotionEvent.ACTION_UP -> if (!holdDragged && !multi) zoomStep(e.x, e.y, 2.0)
            }
            return true
        }
    }).apply { setIsLongpressEnabled(false) }

    /** pinch: our own, since the system one ignores fingers that start close together */
    private fun pinch(ev: MotionEvent) {
        if (ev.actionMasked == MotionEvent.ACTION_DOWN) { multi = false; span = 0f; return }
        if (ev.actionMasked == MotionEvent.ACTION_UP) {
            // a short tap with two fingers zooms out
            if (multi && ev.eventTime - twoTapAt < 250 && twoTapTravel < slop * 2) zoomStep(midX, midY, 0.5)
            return
        }
        // the fingers still down after this event
        val lifted = if (ev.actionMasked == MotionEvent.ACTION_POINTER_UP) ev.actionIndex else -1
        val down = (0 until ev.pointerCount).filter { it != lifted }.take(2)
        if (down.size < 2) { span = 0f; return }
        val (a, b) = down
        val x = (ev.getX(a) + ev.getX(b)) / 2
        val y = (ev.getY(a) + ev.getY(b)) / 2
        val s = hypot(ev.getX(a) - ev.getX(b), ev.getY(a) - ev.getY(b))
        if (!multi) { multi = true; twoTapAt = ev.eventTime; twoTapTravel = 0f; span = 0f; midX = x; midY = y }
        if (ev.actionMasked == MotionEvent.ACTION_MOVE && span > 0f && s > 0f) {
            twoTapTravel += abs(s - span) + hypot(x - midX, y - midY)
            zoomAt((s / span).toDouble(), midX.toDouble(), midY.toDouble(), x.toDouble(), y.toDouble())
        }
        // fingers changing: start measuring again, so nothing jumps
        span = if (ev.actionMasked == MotionEvent.ACTION_MOVE) s else 0f
        if (span == 0f && ev.actionMasked == MotionEvent.ACTION_POINTER_DOWN) span = s
        if (lifted < 0) { midX = x; midY = y }
    }

    @SuppressLint("ClickableViewAccessibility")
    override fun onTouchEvent(ev: MotionEvent): Boolean {
        when (ev.actionMasked) {
            MotionEvent.ACTION_DOWN -> { touching = true; autoResumeAt = Long.MAX_VALUE }
            MotionEvent.ACTION_UP, MotionEvent.ACTION_CANCEL -> { touching = false; autoResumeAt = System.currentTimeMillis() + 4000 }
        }
        pinch(ev)
        gestures.onTouchEvent(ev)
        kick()
        return true
    }

    /** MSAA 4x when available, so borders and coasts look smooth; a stencil buffer keeps highlights on land. */
    private class MsaaChooser : GLSurfaceView.EGLConfigChooser {
        override fun chooseConfig(egl: EGL10, display: EGLDisplay): EGLConfig {
            val EGL_OPENGL_ES3_BIT = 0x40
            fun pick(samples: Int, stencil: Boolean = true): EGLConfig? {
                val attrs = mutableListOf(
                    EGL10.EGL_RED_SIZE, 8, EGL10.EGL_GREEN_SIZE, 8, EGL10.EGL_BLUE_SIZE, 8,
                    EGL10.EGL_RENDERABLE_TYPE, EGL_OPENGL_ES3_BIT,
                )
                if (stencil) attrs += listOf(EGL10.EGL_STENCIL_SIZE, 8)
                if (samples > 0) attrs += listOf(EGL10.EGL_SAMPLE_BUFFERS, 1, EGL10.EGL_SAMPLES, samples)
                attrs += EGL10.EGL_NONE
                val n = IntArray(1)
                val cfgs = arrayOfNulls<EGLConfig>(1)
                return if (egl.eglChooseConfig(display, attrs.toIntArray(), cfgs, 1, n) && n[0] > 0) cfgs[0] else null
            }
            return pick(4) ?: pick(0) ?: pick(4, false) ?: pick(0, false) ?: throw IllegalStateException("No EGL config")
        }
    }
}

/** Draws the country labels (flag + name) on top of the globe. */
@SuppressLint("ViewConstructor")
class LabelsView(context: Context, private val host: GlobeHost) : View(context) {
    private val d = resources.displayMetrics.density
    private val bg = Paint(Paint.ANTI_ALIAS_FLAG).apply { color = Color.parseColor("#EE15181F") }
    private val stroke = Paint(Paint.ANTI_ALIAS_FLAG).apply { style = Paint.Style.STROKE; strokeWidth = d; color = Color.parseColor("#2C313C") }
    private val strokeMissed = Paint(stroke).apply { color = Color.parseColor("#99E58F7E") }
    private val strokeTop = Paint(stroke).apply { color = Color.parseColor("#88E6C66E") }
    private val text = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        color = Color.parseColor("#F2EEE4"); textSize = 13.5f * d; typeface = Typeface.create(Typeface.DEFAULT, Typeface.BOLD)
    }
    private val subText = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        color = Color.parseColor("#C9C2B0"); textSize = 12f * d; typeface = Typeface.DEFAULT
    }
    private val blank = Paint().apply { color = Color.parseColor("#F4F4F2") }
    private val flagBorder = Paint().apply { color = Color.parseColor("#2A2F3A") }
    private val bmpPaint = Paint(Paint.FILTER_BITMAP_FLAG)
    private val cache = LruCache<String, Bitmap>(640)   // every flag of the data fits (72×54 each), so scrubbing the years decodes each one once
    /** text layout of a label (wrapped lines and size), kept between frames: measuring hundreds of labels on each frame made the History tab stutter */
    private class Measured(val names: List<String>, val subs: List<String>, val nameH: Float, val h: Float, val w: Float)
    private val measured = LruCache<String, Measured>(1500)
    private val tmp = DoubleArray(3)
    private val rect = RectF()
    private val arrow = Path()
    private val infoRing = Paint(Paint.ANTI_ALIAS_FLAG).apply { style = Paint.Style.STROKE; strokeWidth = 1.3f * d; color = Color.parseColor("#8F96A6") }
    private val infoText = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        color = Color.parseColor("#AEB4C2"); textSize = 11f * d; textAlign = Paint.Align.CENTER
        typeface = Typeface.create(Typeface.SERIF, Typeface.BOLD_ITALIC)
    }
    /** where the (i) buttons were drawn in the last frame */
    private val infoHits = ArrayList<Pair<RectF, LabelItem>>()

    fun infoAt(x: Float, y: Float): LabelItem? = infoHits.lastOrNull { it.first.contains(x, y) }?.second
    /** where the events were drawn in the last frame (tap one to open its card) */
    private val eventHits = ArrayList<Pair<RectF, HistEvent>>()
    fun eventAt(x: Float, y: Float): HistEvent? = eventHits.firstOrNull { it.first.contains(x, y) }?.second
    /** where each person of the ruler cards was drawn in the last frame (tap one to open the article) */
    private val leaderHits = ArrayList<Triple<RectF, LeaderPerson, LeaderCard>>()
    fun leaderAt(x: Float, y: Float): Pair<LeaderPerson, LeaderCard>? = leaderHits.lastOrNull { it.first.contains(x, y) }?.let { it.second to it.third }
    /** key of the label whose info rows are open (it stays open while the globe turns or the year changes) */
    private var openKey: String? = null
    private val panelHits = ArrayList<RectF>()
    fun toggle(item: LabelItem) { openKey = if (openKey == item.key) null else item.key; invalidate() }
    fun inPanel(x: Float, y: Float) = panelHits.any { it.contains(x, y) }
    private val rowKey = Paint(Paint.ANTI_ALIAS_FLAG).apply { color = Color.parseColor("#8F96A6"); textSize = 11f * d; typeface = Typeface.create(Typeface.DEFAULT, Typeface.BOLD) }
    private val rowVal = Paint(Paint.ANTI_ALIAS_FLAG).apply { color = Color.parseColor("#E2E6EE"); textSize = 13f * d }
    private val sep = Paint().apply { color = Color.parseColor("#2C313C") }
    private val chevron = Paint(Paint.ANTI_ALIAS_FLAG).apply { color = Color.parseColor("#AEB4C2") }
    private val chevPath = Path()
    private val cityText = Paint(Paint.ANTI_ALIAS_FLAG).apply { color = Color.parseColor("#F2EEE4"); textSize = 11.5f * d; typeface = Typeface.create(Typeface.DEFAULT, Typeface.BOLD) }
    private val cityHalo = Paint(cityText).apply { style = Paint.Style.STROKE; strokeWidth = 3f * d; strokeJoin = Paint.Join.ROUND; color = Color.parseColor("#CC0B0F18") }
    private val cityYear = Paint(Paint.ANTI_ALIAS_FLAG).apply { color = Color.parseColor("#C9C2B0"); textSize = 10f * d }
    private val cityYearHalo = Paint(cityYear).apply { style = Paint.Style.STROKE; strokeWidth = 3f * d; strokeJoin = Paint.Join.ROUND; color = Color.parseColor("#CC0B0F18") }
    private val cityDot = Paint(Paint.ANTI_ALIAS_FLAG).apply { color = Color.parseColor("#F4F4F2") }
    private val placeFill = Paint(Paint.ANTI_ALIAS_FLAG).apply { color = Color.parseColor("#E0A94B") }
    private val placeShape = Path()
    private val placeText = Paint(cityText).apply { typeface = Typeface.create(Typeface.DEFAULT, Typeface.ITALIC) }
    private val placeHalo = Paint(placeText).apply { style = Paint.Style.STROKE; strokeWidth = 3f * d; strokeJoin = Paint.Join.ROUND; color = Color.parseColor("#CC0B0F18") }
    private val cityRing = Paint(Paint.ANTI_ALIAS_FLAG).apply { color = Color.parseColor("#15181F") }
    // History: names written inside their territory, without flag or box
    private val nameText = Paint(text).apply { textAlign = Paint.Align.CENTER }
    private val nameHalo = Paint(nameText).apply { style = Paint.Style.STROKE; strokeWidth = 3.2f * d; strokeJoin = Paint.Join.ROUND; color = Color.parseColor("#CC0B0F18") }
    private val nameSub = Paint(subText).apply { textAlign = Paint.Align.CENTER; textSize = 11f * d }
    private var flagsOn = false
    private val nameW = LruCache<String, Float>(1500)   // width of each name, kept between frames
    private val nameSubHalo = Paint(nameSub).apply { style = Paint.Style.STROKE; strokeWidth = 3f * d; strokeJoin = Paint.Join.ROUND; color = Color.parseColor("#CC0B0F18") }
    private val nameSize = nameText.textSize; private val nameSubSize = nameSub.textSize
    private var look: Theme? = null
    /** the colours of names, boxes, cities and events follow the theme */
    private fun useLook(t: Theme) {
        if (t === look) return
        look = t
        nameText.color = t.label; nameSub.color = t.labelSub
        nameHalo.color = t.halo; nameSubHalo.color = t.halo
        bg.color = (t.sheet and 0x00FFFFFF) or (0xEE shl 24); stroke.color = t.line; sep.color = t.line
        text.color = t.text; subText.color = t.muted; rowKey.color = t.muted; rowVal.color = t.ink; chevron.color = t.muted
        cityText.color = t.label; cityYear.color = t.labelSub; cityHalo.color = t.halo; cityYearHalo.color = t.halo; placeText.color = t.label; placeHalo.color = t.halo
        evText.color = t.event; evTextOld.color = (t.event and 0x00FFFFFF) or (0xCC shl 24)
        flagBorder.color = if (t.light) 0x33000000 else Color.parseColor("#2A2F3A")
        strokeTop.color = (t.accent and 0x00FFFFFF) or (0x88 shl 24)
        // ruler cards: the same paper and ink as the rest of the app
        ldBg.color = (t.sheet and 0x00FFFFFF) or (0xF7 shl 24); ldName.color = t.text; ldSmall.color = t.muted
        ldTitle.color = t.accent; ldLine.color = t.line; ldRing.color = t.line2
    }

    private val evFill = Paint(Paint.ANTI_ALIAS_FLAG)
    private val evRing = Paint(Paint.ANTI_ALIAS_FLAG).apply { color = Color.WHITE }
    private val evText = Paint(Paint.ANTI_ALIAS_FLAG).apply { color = Color.parseColor("#F6D9B8"); textSize = 11.5f * d; typeface = Typeface.create(Typeface.DEFAULT, Typeface.BOLD) }
    private val evTextOld = Paint(evText).apply { color = Color.parseColor("#CDBBA6"); typeface = Typeface.DEFAULT }
    private val evPath = Path()

    // voyages: dashed route in the colour of the voyage, a dot and a name on each stop reached, and the ship
    private val vHalo = Paint(Paint.ANTI_ALIAS_FLAG).apply { style = Paint.Style.STROKE; strokeWidth = 6 * d; strokeCap = Paint.Cap.ROUND; strokeJoin = Paint.Join.ROUND }
    private val vLine = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE; strokeWidth = 3 * d; strokeCap = Paint.Cap.ROUND; strokeJoin = Paint.Join.ROUND
        pathEffect = android.graphics.DashPathEffect(floatArrayOf(9 * d, 6 * d), 0f)
    }
    private val vFill = Paint(Paint.ANTI_ALIAS_FLAG)
    private val vRing = Paint(Paint.ANTI_ALIAS_FLAG).apply { color = Color.WHITE }
    private val vText = Paint(Paint.ANTI_ALIAS_FLAG).apply { textSize = 12.5f * d; typeface = Typeface.create(Typeface.DEFAULT, Typeface.BOLD) }
    private val vTextHalo = Paint(vText).apply { style = Paint.Style.STROKE; strokeWidth = 3 * d; strokeJoin = Paint.Join.ROUND }
    private val vPath = Path()
    private fun ease(f: Double) = f * f * (3 - 2 * f)

    private fun drawVoyageLine(canvas: Canvas, run: VoyageRun) {
        val cam = host.cam
        val pr = run.progress(host.voyageNow())
        if (pr <= 0.0) return
        val full = pr.toInt()
        vPath.rewind()
        var pen = false
        for (i in 0 until run.legs) {
            val tEnd = if (i < full) 1.0 else if (i == full) (if (run.animate) ease(pr - i) else 1.0) else break
            if (tEnd <= 0.0) break
            val a = run.route.pts[i]; val b = run.route.pts[i + 1]
            val n = Math.ceil(arcDeg(a.lon, a.lat, b.lon, b.lat) / 2.0).toInt().coerceIn(4, 120)
            val last = Math.ceil(n * tEnd).toInt().coerceAtLeast(1)
            for (k in 0..last) {
                val c = greatCircle(a.lon, a.lat, b.lon, b.lat, min(tEnd, k.toDouble() / n))
                cam.project(c[0], c[1], tmp)
                if (tmp[2] <= 0.0) { pen = false; continue }
                if (!pen) { vPath.moveTo(tmp[0].toFloat(), tmp[1].toFloat()); pen = true } else vPath.lineTo(tmp[0].toFloat(), tmp[1].toFloat())
            }
        }
        vHalo.color = (ui.halo and 0x00FFFFFF) or (0xB0 shl 24)
        vLine.color = run.route.color
        canvas.drawPath(vPath, vHalo)
        canvas.drawPath(vPath, vLine)
    }

    private fun drawVoyageStops(canvas: Canvas, run: VoyageRun, placed: ArrayList<FloatArray>) {
        val cam = host.cam
        val now = host.voyageNow()
        val reached = run.stop(now)
        vText.color = ui.label; vTextHalo.color = ui.halo
        for (i in 0..reached) {
            val p = run.route.pts[i]
            if (p.name.isEmpty()) continue
            cam.project(p.lon, p.lat, tmp)
            if (tmp[2] <= 0.05) continue
            val x = tmp[0].toFloat(); val y = tmp[1].toFloat()
            if (x < 0 || x > width || y < 44 * d || y > height) continue
            val label = if (p.year != null) "${p.name} · ${yearLabel(p.year)}" else p.name
            val tw = vText.measureText(label)
            // the dot of a stop always stays (the whole route is in view at the end); its name goes to the right, or to the left when the right
            // would run off the globe or under the side buttons, and is left out only if neither fits
            canvas.drawCircle(x, y, 5.6f * d, vRing)
            vFill.color = run.route.color
            canvas.drawCircle(x, y, 3.9f * d, vFill)
            val rightFits = onGlobe(x + 11 * d + tw, y) && !(x + 11 * d + tw > width - 76 * d && y < 340 * d)
            val leftFits = x - 11 * d - tw > 0 && onGlobe(x - 11 * d - tw, y)
            val rightBox = floatArrayOf(x - 7 * d, y - 9 * d, x + 11 * d + tw, y + 9 * d)
            val leftBox = floatArrayOf(x - 11 * d - tw, y - 9 * d, x + 7 * d, y + 9 * d)
            fun free(b: FloatArray) = placed.none { p -> b[0] < p[2] && b[2] > p[0] && b[1] < p[3] && b[3] > p[1] }
            val right = rightFits && free(rightBox)
            val left = !right && leftFits && free(leftBox)
            if (!right && !left) { placed += floatArrayOf(x - 6 * d, y - 6 * d, x + 6 * d, y + 6 * d); continue }
            val box = if (right) rightBox else leftBox
            placed += box
            val ty = y - (vText.descent() + vText.ascent()) / 2
            val tx = if (right) x + 10 * d else x - 10 * d - tw
            canvas.drawText(label, tx, ty, vTextHalo)
            canvas.drawText(label, tx, ty, vText)
        }
        // the ship, on top of everything
        if (!run.finished(now) || !run.animate) {
            val pos = if (run.animate) run.position(now) else run.route.pts.last().let { doubleArrayOf(it.lon, it.lat) }
            cam.project(pos[0], pos[1], tmp)
            if (tmp[2] > 0.0) {
                vFill.color = Color.parseColor("#F2B705")
                canvas.drawCircle(tmp[0].toFloat(), tmp[1].toFloat(), 9 * d, vRing)
                canvas.drawCircle(tmp[0].toFloat(), tmp[1].toFloat(), 7 * d, vFill)
                vFill.color = Color.parseColor("#33240F")
                canvas.drawCircle(tmp[0].toFloat(), tmp[1].toFloat(), 2.6f * d, vFill)
            }
        }
    }

    /** events of the History layer: a diamond, the year and the name; events of the chosen year are brighter */
    /** the text written beside a point ends on the screen and (almost) on the globe */
    private fun onGlobe(right: Float, y: Float): Boolean {
        val cam = host.cam
        return right <= width && hypot(right - cam.cx, y - cam.cy) <= cam.r + 12 * d
    }

    /** y below which the side buttons end (capped on short screens, so a landscape view is not emptied) */
    private fun sideButtonsBottom() = min(520f * d, height * 0.7f)
    /** x where the side buttons begin: farther in when they take two columns */
    private fun sideButtonsLeft(min: Float) = host.sideButtons.let { if (it.isEmpty) width - min else kotlin.math.min(width - min, it.left - 4 * d) }

    private fun drawEvents(canvas: Canvas, events: List<HistEvent>, placed: ArrayList<FloatArray>, solid: ArrayList<FloatArray>) {
        val cam = host.cam
        val level = (host.listener?.eventDetail() ?: 3).coerceIn(0, 4)
        val zoom = cam.zoom.coerceAtLeast(1.0)
        val max = (EVENT_MAX_SHOWN[level] * zoom * zoom).coerceAtMost(Int.MAX_VALUE.toDouble()).toInt()
        val minScore = EVENT_MIN_SCORE[level] / zoom
        var shown = 0
        for (e in events) {   // already in order of importance (the chosen year first)
            if (shown >= max) break
            if (e.score < minScore) continue
            if (level <= 2 && e.prio < NATIONAL_PRIO) continue   // up to "Médios" only what matters beyond one country, however close the zoom
            cam.project(e.lon, e.lat, tmp)
            if (tmp[2] <= 0.05) continue
            val x = tmp[0].toFloat(); val y = tmp[1].toFloat()
            if (x < 0 || x > width || y < 44 * d || y > height) continue
            val label = "${yearLabel(e.year)} · ${e.name}"
            val tp = if (e.recent) evText else evTextOld
            val tw = tp.measureText(label)
            // the text goes beside the point; an important event whose place is taken (a territory name, say) also tries under,
            // over and to the left of it, so it is not lost at a far zoom. One of the chosen year keeps its point even over a
            // territory name (not over a card or another event), and if no place is left for the text the point alone stays, to be tapped
            val important = e.chosen || e.prio >= NATIONAL_PRIO || level == 4
            val dot = floatArrayOf(x - 8 * d, y - 8 * d, x + 8 * d, y + 8 * d)
            fun taken(r: FloatArray, by: List<FloatArray> = placed) = by.any { p -> r[0] < p[2] && r[2] > p[0] && r[1] < p[3] && r[3] > p[1] }
            var tx = 0f; var cy = 0f
            var box: FloatArray? = null
            var text = false
            // at "Muitos" the points also go over territory names; at "Todos" they may still half cover one another
            val h = if (level == 4) 3.5f * d else 8 * d
            if (taken(floatArrayOf(x - h, y - h, x + h, y + h), if (e.chosen || level >= 3) solid else placed)) continue
            for (k in 0 until if (important) EVENT_SPOTS.size else 1) {
                val (side, rows) = EVENT_SPOTS[k]
                val cx = when (side) { 1 -> x + 11 * d; -1 -> x - 11 * d - tw; else -> x - tw / 2 }
                val my = y + rows * 17 * d
                val txt = floatArrayOf(cx - 2 * d, my - 9 * d, cx + tw + 2 * d, my + 9 * d)
                val b = floatArrayOf(min(dot[0], txt[0]), min(dot[1], txt[1]), max(dot[2], txt[2]), max(dot[3], txt[3]))
                if (b[0] < 0 || b[1] < 44 * d || b[3] > height || !onGlobe(cx, my) || !onGlobe(cx + tw, my)) continue
                if (b[2] > sideButtonsLeft(76 * d) && b[1] < sideButtonsBottom()) continue   // would slide under the buttons at the side of the globe
                // only the dot and the text themselves count against the others, not the empty corner between them
                if (taken(txt)) continue
                placed += txt; solid += txt
                tx = cx; cy = my; box = txt; text = true
                break
            }
            if (box == null) {
                // with no room for the text the point alone stays: for the chosen year, and for any event from "Médios" up
                if (!(e.chosen || level >= 2) || !onGlobe(dot[2], y) || (dot[2] > sideButtonsLeft(76 * d) && dot[1] < sideButtonsBottom())) continue
                box = dot
            }
            placed += dot; solid += dot
            shown++
            val r = if (text || e.chosen) 6.5f * d else 5f * d   // a point on its own is smaller, so a crowd stays readable
            val col = (EVENT_KINDS[e.kind] ?: EVENT_KINDS.getValue("")).second
            canvas.drawCircle(x, y, r + 1.2f * d, cityRing)
            evRing.alpha = if (e.recent) 255 else 170
            canvas.drawCircle(x, y, r, evRing)
            evFill.color = if (e.recent) col else Color.argb(170, Color.red(col), Color.green(col), Color.blue(col))
            canvas.drawCircle(x, y, r - 1.6f * d, evFill)
            canvas.drawCircle(x, y, 1.8f * d, evRing)
            // the point and the text are tapped apart: the corner between them may hold another event
            eventHits += RectF(x - 14 * d, y - 14 * d, x + 14 * d, y + 14 * d) to e
            if (text) eventHits += RectF(box[0] - 2 * d, box[1] - 5 * d, box[2] + 4 * d, box[3] + 5 * d) to e
            val ty = cy - (tp.descent() + tp.ascent()) / 2
            if (text) { canvas.drawText(label, tx, ty, cityHalo.apply { textSize = tp.textSize; typeface = tp.typeface }); canvas.drawText(label, tx, ty, tp) }
        }
        cityHalo.textSize = cityText.textSize; cityHalo.typeface = cityText.typeface
    }

    /** cities of the History layer: a dot, the name and the year of founding, skipped where a label already is */
    private fun drawCities(canvas: Canvas, cities: List<City>, placed: ArrayList<FloatArray>) {
        val cam = host.cam
        val level = (host.listener?.eventDetail() ?: 3).coerceIn(0, 4)
        for (c in cities) {
            if (cam.zoom < (if (c.place) PLACE_MIN_ZOOM else CITY_MIN_ZOOM)[level]) continue
            cam.project(c.lon, c.lat, tmp)
            if (tmp[2] <= 0.05) continue
            val x = tmp[0].toFloat(); val y = tmp[1].toFloat()
            if (x < 0 || x > width || y < 0 || y > height) continue
            val yr = c.yearText ?: yearLabel(c.year)
            val w = 4 * d + (if (c.place) placeText else cityText).measureText(c.name) + 4 * d + cityYear.measureText(yr)
            val box = floatArrayOf(x - 4 * d, y - 8 * d, x + 6 * d + w, y + 8 * d)
            if (!onGlobe(box[2], y)) continue
            if (placed.any { b -> box[0] < b[2] && box[2] > b[0] && box[1] < b[3] && box[3] > b[1] }) continue
            placed += box
            if (c.place) {
                // ancient place: a gold diamond with an italic name, so it is not taken for a city (round white dot)
                val r = 4.6f * d
                placeShape.rewind(); placeShape.moveTo(x, y - r); placeShape.lineTo(x + r, y); placeShape.lineTo(x, y + r); placeShape.lineTo(x - r, y); placeShape.close()
                canvas.drawPath(placeShape, cityRing); canvas.save(); canvas.scale(0.72f, 0.72f, x, y); canvas.drawPath(placeShape, placeFill); canvas.restore()
            } else {
                canvas.drawCircle(x, y, 3.6f * d, cityRing)
                canvas.drawCircle(x, y, 2.4f * d, cityDot)
            }
            val tx = x + 6 * d; val ty = y - (cityText.descent() + cityText.ascent()) / 2
            val nt = if (c.place) placeText else cityText; val nh = if (c.place) placeHalo else cityHalo
            canvas.drawText(c.name, tx, ty, nh); canvas.drawText(c.name, tx, ty, nt)
            val yx = tx + nt.measureText(c.name) + 4 * d
            canvas.drawText(yr, yx, ty, cityYearHalo); canvas.drawText(yr, yx, ty, cityYear)
        }
    }

    private fun wrap(t: String, p: Paint, maxW: Float): List<String> {
        val out = ArrayList<String>()
        for (para in t.split('\n')) {
            var line = ""
            for (word in para.split(' ')) {
                val tryL = if (line.isEmpty()) word else "$line $word"
                if (line.isNotEmpty() && p.measureText(tryL) > maxW) { out += line; line = word } else line = tryL
            }
            out += line
        }
        return out
    }

    private fun flag(ref: String): Bitmap? {
        if (ref == "blank") return null
        cache.get(ref)?.let { return it }
        val file = if (ref.startsWith("x:")) "flags/x_${ref.substring(2)}.png" else "flags/h_${ref.substring(2)}.png"
        val b = try { context.assets.open(file).use { BitmapFactory.decodeStream(it) } } catch (_: Exception) { null } ?: return null
        cache.put(ref, b)
        return b
    }

    override fun onDraw(canvas: Canvas) {
        val l = host.listener ?: return
        infoHits.clear(); panelHits.clear(); eventHits.clear(); leaderHits.clear()
        val left = l.before()
        if (left == null) { drawMap(canvas, l, l.labels(), l.cities(), l.events(), l.leaders()); return }
        fun keep(from: IntArray, lo: Float, hi: Float) {
            fun <T> cut(list: ArrayList<T>, start: Int, box: (T) -> RectF) {
                val kept = list.drop(start).filter { box(it).centerX() in lo..hi }
                while (list.size > start) list.removeAt(list.size - 1)
                list.addAll(kept)
            }
            cut(infoHits, from[0]) { it.first }; cut(panelHits, from[1]) { it }; cut(eventHits, from[2]) { it.first }; cut(leaderHits, from[3]) { it.first }
        }
        fun marks() = intArrayOf(infoHits.size, panelHits.size, eventHits.size, leaderHits.size)
        // two years side by side: each side only its own names (cities, events and rulers follow the ruler, on the right)
        val x = left.second * width
        canvas.save(); canvas.clipRect(0f, 0f, x, height.toFloat())
        var from = marks()
        drawMap(canvas, l, left.first, emptyList(), emptyList(), emptyList())
        keep(from, 0f, x); from = marks()
        canvas.restore(); canvas.save(); canvas.clipRect(x, 0f, width.toFloat(), height.toFloat())
        drawMap(canvas, l, l.labels(), l.cities(), l.events(), l.leaders())
        keep(from, x, width.toFloat())
        canvas.restore()
    }

    private fun drawMap(canvas: Canvas, l: GlobeListener, items: List<LabelItem>, cities: List<City>, events: List<HistEvent>, leaders: List<LeaderCard>) {
        val cam = host.cam
        val mode = l.labelMode()
        flagsOn = l.histFlags()
        if (mode != 2) openKey = null
        useLook(ui)
        val R = cam.r
        val d2 = d * d
        val placed = ArrayList<FloatArray>()
        ownLabel.clear()
        // History: the status bar and the buttons at the side are taken from the start, so no name is drawn under them
        val side = host.sideButtons
        if (mode == 2) {
            placed += floatArrayOf(0f, 0f, width.toFloat(), host.topInset)
            if (!side.isEmpty) placed += floatArrayOf(side.left, 0f, width.toFloat(), side.bottom)
        }
        if (mode == 2 && l.hasVoyage()) host.voyage?.let { drawVoyageLine(canvas, it) }
        val fw = 24 * d; val fh = 18 * d; val pad = 6 * d; val gap = 7 * d
        val close = GlobeRenderer.closeness(R.toFloat(), d) >= 0.5f
        for (it in items) {
            if (it.span != 0 && close != (it.span > 0)) continue
            cam.project(it.lon, it.lat, tmp)
            if (tmp[2] <= 0.02) continue
            // a territory whose point is off the screen gets no label (it was being pushed to the edges)
            if (tmp[0] < 0 || tmp[0] > width || tmp[1] < 0 || tmp[1] > height) continue
            if (mode == 2 && angularDistance(it.lon, it.lat, cam.lon0, cam.lat0) > 1.2) continue
            val px = it.sr * R * R
            // History: small islands and tiny territories get their name beside the point, once zoomed in a little
            val tiny = mode == 2 && !it.top && (it.dot || sqrt(it.sr / PI) * R < 9 * d)
            if (tiny && cam.zoom <= 2.0) continue
            if (!it.top && !tiny) {
                val min = 120 * d2
                val dotOk = it.dot && cam.zoom > 2.0
                if (px < min && !dotOk && !(mode == 2 && it.missed && px > 25 * d2)) continue
            }
            if (mode == 2 && !it.top) {
                // History: the name inside the territory, without flag (flags are for the game, or the option), and only when
                // it fits; a long name may run a little past the borders or take two lines, and a tiny territory has it beside
                val r0 = sqrt(it.sr / PI) * R
                // an empire seen from afar is a single name: it may run further past the borders, and always shows just before its states do
                val whole = it.span < 0
                val fitW = if (!whole) r0 * 2.4 else if (R > 480 * d) Double.MAX_VALUE else if (r0 >= 14 * d) r0 * 4 else r0 * 2.4
                fun wOf(t: String, p: Paint, k: String) = nameW.get(k + t) ?: p.measureText(t).also { v -> nameW.put(k + t, v) }
                val nw = wOf(it.name, nameText, "")
                val fb = if (flagsOn) flag(it.flag) else null
                val lh = nameText.textSize
                if (tiny) {
                    val fwS = if (fb != null) 18 * d + 4 * d else 0f
                    val x0 = (tmp[0] + 9 * d).toFloat()
                    val cy = tmp[1].toFloat()
                    val box = floatArrayOf(x0 - 2 * d, cy - lh / 2 - 3 * d, x0 + fwS + nw + 3 * d, cy + lh / 2 + 3 * d)
                    if (box[2] > width) continue
                    if (placed.any { b -> box[0] < b[2] && box[2] > b[0] && box[1] < b[3] && box[3] > b[1] }) continue
                    ownLabel[it.lon to it.lat] = placed.size
                    placed += box
                    if (fb != null) {
                        rect.set(x0, cy - 6.5f * d, x0 + 18 * d, cy + 6.5f * d)
                        canvas.drawRect(rect.left - 0.6f * d, rect.top - 0.6f * d, rect.right + 0.6f * d, rect.bottom + 0.6f * d, flagBorder)
                        canvas.drawBitmap(fb, null, rect, bmpPaint)
                    }
                    val tx = x0 + fwS + nw / 2
                    val by = cy - (nameText.descent() + nameText.ascent()) / 2
                    canvas.drawText(it.name, tx, by, nameHalo); canvas.drawText(it.name, tx, by, nameText)
                    continue
                }
                fun fits(l: List<String>, w: Double) = l.all { t -> wOf(t, nameText, "") + 8 * d <= w }
                val names = if (nw + 8 * d <= r0 * 2.4) listOf(it.name) else {
                    // two lines, broken at the space nearest the middle; an empire of three words can take three
                    val sp = it.name.indices.filter { i -> it.name[i] == ' ' }.minByOrNull { i -> abs(i - it.name.length / 2) }
                    val two = if (sp == null) listOf(it.name) else listOf(it.name.substring(0, sp), it.name.substring(sp + 1))
                    val words = it.name.split(' ')
                    if (fits(two, fitW)) two else if (whole && words.size == 3 && fits(words, fitW)) words else continue
                }
                // second and third lines (a note from the name, then its years), each only when it fits
                val lines = listOfNotNull(it.sub, it.years).filter { l -> wOf(l, nameSub, "\u0002") + 8 * d <= r0 * 2.4 }
                val sl = nameSub.textSize + 2 * d
                val nh = lh + (names.size - 1) * (lh + 1 * d)
                val sh = lines.size * sl
                val fH = if (fb != null) 13 * d + 3 * d else 0f   // optional small flag above the name
                var cx = tmp[0].toFloat()
                var top = (tmp[1] - (nh + sh - fH) / 2).toFloat()
                val bw = max(names.maxOf { l -> wOf(l, nameText, "") }, lines.maxOfOrNull { l -> wOf(l, nameSub, "\u0002") } ?: 0f)
                // a name that would fall under the status bar or the side buttons moves clear of them, while it stays in the territory
                if (top - fH - 3 * d < host.topInset) {
                    val down = host.topInset - (top - fH - 3 * d)
                    if (down <= r0) top += down.toFloat()
                }
                if (!side.isEmpty && cx + bw / 2 + 3 * d > side.left && top - fH - 3 * d < side.bottom) {
                    val left = cx + bw / 2 + 3 * d - side.left
                    val down = side.bottom - (top - fH - 3 * d)
                    if (left <= r0 && cx - left - bw / 2 - 3 * d >= 0) cx -= left.toFloat() else if (down <= r0) top += down.toFloat()
                }
                val box = floatArrayOf(cx - bw / 2 - 3 * d, top - fH - 3 * d, cx + bw / 2 + 3 * d, top + nh + sh + 3 * d)
                if (placed.any { b -> box[0] < b[2] && box[2] > b[0] && box[1] < b[3] && box[3] > b[1] }) continue
                ownLabel[it.lon to it.lat] = placed.size
                placed += box
                if (fb != null) {
                    rect.set(cx - 9 * d, top - fH, cx + 9 * d, top - 3 * d)
                    canvas.drawRect(rect.left - 0.6f * d, rect.top - 0.6f * d, rect.right + 0.6f * d, rect.bottom + 0.6f * d, flagBorder)
                    canvas.drawBitmap(fb, null, rect, bmpPaint)
                }
                names.forEachIndexed { k, l ->
                    val by = top + k * (lh + 1 * d) - nameText.ascent()
                    canvas.drawText(l, cx, by, nameHalo); canvas.drawText(l, cx, by, nameText)
                }
                lines.forEachIndexed { k, l ->
                    val sy = top + nh + 2 * d + k * sl - nameSub.ascent()
                    canvas.drawText(l, cx, sy, nameSubHalo); canvas.drawText(l, cx, sy, nameSub)
                }
                continue
            }
            val bmp = flag(it.flag)
            val fwE = if (bmp != null) fw + gap else 0f   // no flag: only the name
            val iw = if (it.info.isNullOrEmpty()) 0f else 22 * d   // room for the (i) button
            val maxW = min(280 * d, width - 24 * d)
            val avail = maxW - pad * 2.4f - fwE
            // long names and second lines wrap, so a label never runs off the screen
            val lineN = text.textSize + 3 * d
            val mKey = "${it.name}\u0001${it.sub}\u0001$fwE\u0001$iw\u0001$maxW"
            val m = measured.get(mKey) ?: run {
                val names = wrap(it.name, text, avail - iw)
                val sub = it.sub
                val subs = if (sub == null) emptyList() else wrap(sub, subText, avail)
                val nameH = fh + (names.size - 1) * lineN
                val h = nameH + 2 * pad + subs.size * (subText.textSize + 3 * d) + if (subs.isEmpty()) 0f else 3 * d
                val nameW = names.maxOf { l -> text.measureText(l) } + iw
                Measured(names, subs, nameH, h, pad + fwE + max(nameW, subs.maxOfOrNull { l -> subText.measureText(l) } ?: 0f) + pad * 1.4f)
                    .also { mm -> measured.put(mKey, mm) }
            }
            val names = m.names; val subs = m.subs; val nameH = m.nameH; val h = m.h
            var w = m.w
            val open = !it.info.isNullOrEmpty() && it.key == openKey
            // open label: the info rows hang below the name, inside the same shape
            val rows = if (!open) emptyList() else it.info!!.map { (k, v) -> wrap(k, rowKey, maxW - 2 * pad) to wrap(v, rowVal, maxW - 2 * pad) }
            if (open) w = max(w, min(maxW, rows.maxOf { (ks, ls) -> max(ks.maxOf { l -> rowKey.measureText(l) }, ls.maxOf { l -> rowVal.measureText(l) }) } + 2 * pad))
            val lineV = rowVal.textSize + 3 * d; val lineK = rowKey.textSize + 4 * d
            val extra = if (!open) 0f else 6 * d + rows.sumOf { (ks, ls) -> (ks.size * lineK + ls.size * lineV + 8 * d).toDouble() }.toFloat()
            val rpx = sqrt(it.sr / PI) * R
            // a label wider than its country sits above it, with a pointer to the right place
            val above = it.dot || rpx * 2.2 < w
            var x = (tmp[0] - w / 2).toFloat()
            x = x.coerceIn(6 * d, max(6 * d, width - w - 6 * d))
            val y = if (above) (tmp[1] - h - max(12.0 * d, if (it.dot) 12.0 * d else rpx * 0.9 + 8 * d)).toFloat() else (tmp[1] - h / 2).toFloat()
            val box = floatArrayOf(x - 3 * d, y - 3 * d, x + w + 3 * d, y + h + extra + 3 * d)
            if (!it.top && placed.any { b -> box[0] < b[2] && box[2] > b[0] && box[1] < b[3] && box[3] > b[1] }) continue
            placed += box
            rect.set(x, y, x + w, y + h + extra)
            canvas.drawRoundRect(rect, 10 * d, 10 * d, bg)
            if (open) panelHits += RectF(rect)
            if (above && !open) {
                val ax = tmp[0].toFloat().coerceIn(x + 14 * d, max(x + 14 * d, x + w - 14 * d))
                arrow.reset()
                arrow.moveTo(ax - 6 * d, y + h - 0.5f)
                arrow.lineTo(ax + 6 * d, y + h - 0.5f)
                arrow.lineTo(ax, y + h + 6 * d)
                arrow.close()
                canvas.drawPath(arrow, bg)
            }
            canvas.drawRoundRect(rect, 10 * d, 10 * d, if (it.missed && mode == 1) strokeMissed else if (it.top && mode != 1) strokeTop else stroke)
            if (bmp != null) {
                rect.set(x + pad, y + pad, x + pad + fw, y + pad + fh)
                canvas.drawBitmap(bmp, null, rect, bmpPaint)
            }
            val tx = x + pad + fwE
            names.forEachIndexed { k, l -> canvas.drawText(l, tx, y + pad + fh / 2 + k * lineN - (text.descent() + text.ascent()) / 2, text) }
            subs.forEachIndexed { k, l -> canvas.drawText(l, tx, y + pad + nameH + 3 * d + k * (subText.textSize + 3 * d) - subText.ascent(), subText) }
            if (iw > 0) {
                // small arrow: pointing left when closed, down when open
                val cx = x + w - pad * 0.9f - 8 * d
                val cy = y + pad + fh / 2
                val a = 4.5f * d
                chevPath.reset()
                if (open) { chevPath.moveTo(cx - a, cy - a * 0.6f); chevPath.lineTo(cx + a, cy - a * 0.6f); chevPath.lineTo(cx, cy + a * 0.7f) }
                else { chevPath.moveTo(cx + a * 0.6f, cy - a); chevPath.lineTo(cx + a * 0.6f, cy + a); chevPath.lineTo(cx - a * 0.7f, cy) }
                chevPath.close()
                canvas.drawPath(chevPath, chevron)
                infoHits += RectF(cx - 20 * d, cy - 20 * d, cx + 20 * d, cy + 20 * d) to it
            }
            if (open) {
                var yy = y + h
                canvas.drawRect(x + pad, yy, x + w - pad, yy + d, sep)
                yy += 6 * d
                for ((ks, ls) in rows) {
                    for (k in ks) { canvas.drawText(k, x + pad, yy - rowKey.ascent(), rowKey); yy += lineK }
                    for (ln in ls) { canvas.drawText(ln, x + pad, yy - rowVal.ascent(), rowVal); yy += lineV }
                    yy += 8 * d
                }
            }
        }
        val territoryNames = placed.size
        if (mode == 2 && l.hasVoyage()) host.voyage?.let { drawVoyageStops(canvas, it, placed) }
        drawLeaders(canvas, leaders, placed, l.leaderPhotos())
        // what no event point may cover: the open info box, the voyage stops, the ruler cards
        val solid = ArrayList<FloatArray>(placed.subList(territoryNames, placed.size))
        for (r in panelHits) solid += floatArrayOf(r.left, r.top, r.right, r.bottom)
        drawEvents(canvas, events, placed, solid)
        drawCities(canvas, cities, placed)
    }

    // ---------- ruler cards, as in the TimeMap atlas: a white card per territory, one row per person (portrait, name, title, years)
    private val ldBg = Paint(Paint.ANTI_ALIAS_FLAG).apply { color = Color.parseColor("#F7FFFFFF") }
    private val ldShadow = Paint(Paint.ANTI_ALIAS_FLAG).apply { color = Color.parseColor("#12000000") }
    private val ldName = Paint(Paint.ANTI_ALIAS_FLAG).apply { color = Color.parseColor("#2A2A2A"); textSize = 13f * d; typeface = android.graphics.Typeface.create("sans-serif-medium", android.graphics.Typeface.BOLD) }
    private val ldTitle = Paint(Paint.ANTI_ALIAS_FLAG).apply { textSize = 10.5f * d; typeface = android.graphics.Typeface.create("sans-serif-medium", android.graphics.Typeface.NORMAL) }
    private val ldSmall = Paint(Paint.ANTI_ALIAS_FLAG).apply { color = Color.parseColor("#7A7A7A"); textSize = 10.5f * d }
    private val ldLine = Paint(Paint.ANTI_ALIAS_FLAG).apply { style = Paint.Style.STROKE; strokeWidth = 1f * d }
    private val ldRing = Paint(Paint.ANTI_ALIAS_FLAG).apply { style = Paint.Style.STROKE; strokeWidth = 1.5f * d }
    private val ldClip = Path()
    private val ldShaders = HashMap<Bitmap, android.graphics.BitmapShader>()
    private val ldMatrix = android.graphics.Matrix()
    private val ldAvatar = Paint(Paint.ANTI_ALIAS_FLAG).apply { color = Color.parseColor("#D9D9D9") }
    private val ldAvatarFg = Paint(Paint.ANTI_ALIAS_FLAG).apply { color = Color.parseColor("#F4F4F4") }
    private val ldPath = Path()
    private val ldRect = RectF()
    private val photoPaint = Paint(Paint.ANTI_ALIAS_FLAG or Paint.FILTER_BITMAP_FLAG)
    // portraits: read on six background threads, kept in memory for the session and on disk between sessions
    // (null = could not be read; tried again after 2 minutes); a portrait fades in when it arrives
    private val photos = HashMap<String, Bitmap?>()
    private val photoFailedAt = HashMap<String, Long>()
    private val photoShownAt = HashMap<String, Long>()
    private val photoLoading = HashSet<String>()
    private val photoExec by lazy { java.util.concurrent.Executors.newFixedThreadPool(6) }
    private fun photo(file: String): Bitmap? {
        synchronized(photos) {
            if (photos.containsKey(file)) {
                val b = photos[file]
                if (b != null || android.os.SystemClock.elapsedRealtime() - (photoFailedAt[file] ?: 0L) < 120_000L) return b
                photos.remove(file)
            }
            if (photos.size > 600) { photos.clear(); photoShownAt.clear(); ldShaders.clear() }
            if (!photoLoading.add(file)) return null
        }
        val px = (34 * d).toInt()
        val dir = context.cacheDir
        photoExec.execute {
            val b = try { commonsThumb(file, px, dir) } catch (_: Exception) { null }
            synchronized(photos) { photos[file] = b; photoLoading.remove(file); if (b == null) photoFailedAt[file] = android.os.SystemClock.elapsedRealtime() }
            if (b != null) post { invalidate() }
        }
        return null
    }

    /** 0..255: a portrait fades in over 250 ms the first time it is drawn */
    private fun photoAlpha(file: String): Int {
        val now = android.os.SystemClock.uptimeMillis()
        val t0 = photoShownAt.getOrPut(file) { now }
        val a = ((now - t0) / 250f).coerceIn(0f, 1f)
        if (a < 1f) postInvalidateOnAnimation()
        return (a * 255).toInt()
    }

    /** no portrait (or not read yet): a silhouette in the theme's greys; while loading it is a shade lighter */
    private fun drawSilhouette(canvas: Canvas, cx: Float, cy: Float, r: Float, loading: Boolean) {
        val t = ui
        ldAvatar.color = if (loading) t.surf else t.surf2
        ldAvatarFg.color = (t.muted and 0x00FFFFFF) or ((if (loading) 0x40 else 0x80) shl 24)
        canvas.drawCircle(cx, cy, r, ldAvatar)
        canvas.drawCircle(cx, cy - r * 0.24f, r * 0.4f, ldAvatarFg)
        ldClip.reset(); ldClip.addCircle(cx, cy, r, Path.Direction.CW)
        canvas.save(); canvas.clipPath(ldClip)
        ldRect.set(cx - r * 0.68f, cy + r * 0.28f, cx + r * 0.68f, cy + r * 1.5f)
        canvas.drawOval(ldRect, ldAvatarFg); canvas.restore()
    }

    /** a portrait in a circle: a square crop from the top of the picture, where the face is */
    private fun drawPortrait(canvas: Canvas, pic: Bitmap, cx: Float, cy: Float, r: Float, alpha: Int) {
        val shader = ldShaders.getOrPut(pic) { android.graphics.BitmapShader(pic, android.graphics.Shader.TileMode.CLAMP, android.graphics.Shader.TileMode.CLAMP) }
        val side = min(pic.width, pic.height)
        val k = 2 * r / side
        ldMatrix.setScale(k, k)
        ldMatrix.postTranslate(cx - r - (pic.width - side) / 2 * k, cy - r)
        shader.setLocalMatrix(ldMatrix)
        photoPaint.shader = shader; photoPaint.alpha = alpha
        canvas.drawCircle(cx, cy, r, photoPaint)
        photoPaint.shader = null
    }

    /** [s] cut with "…" so it is not wider than [max] */
    private fun fit(s: String, p: Paint, max: Float): String =
        if (p.measureText(s) <= max) s else s.take(p.breakText(s, true, max - p.measureText("…"), null)).trimEnd() + "…"

    /** History: index in "placed" of the name drawn inside each territory, by its label point, so the ruler card of that
     *  territory sits just above its own name (and flag) instead of being hidden by it */
    private val ownLabel = HashMap<Pair<Double, Double>, Int>()

    private fun drawLeaders(canvas: Canvas, cards: List<LeaderCard>, placed: ArrayList<FloatArray>, withPhotos: Boolean) {
        val cam = host.cam
        val av = 38 * d; val pad = 7 * d; val rowH = 44 * d; val textMax = 150 * d
        val corner = min(ui.radius, 12) * d
        // ask for every portrait of the year at once (also cards hidden now), so they are ready when the map moves
        if (withPhotos) for (c in cards) for (p in c.people) p.photo?.let { photo(it) }
        // only a few cards on the whole globe, more as the map gets closer
        val maxCards = (4 * cam.zoom * cam.zoom).toInt().coerceAtLeast(4)
        var shown = 0
        for (c in cards) {   // biggest territory first
            if (shown >= maxCards) break
            cam.project(c.lon, c.lat, tmp)
            if (tmp[2] <= 0.1) continue
            val x = tmp[0].toFloat()
            if (x < 0 || x > width || tmp[1] < 0 || tmp[1] > height) continue
            val own = ownLabel[c.lon to c.lat]
            // with its name on the map, the card's pointer touches the top of that name (or flag)
            val y = if (own != null) placed[own][1] + 8 * d else tmp[1].toFloat()
            val names = c.people.map { p -> fit(p.name, ldName, textMax) }
            val titles = c.people.map { p -> fit(p.title, ldTitle, textMax) }
            val tw = c.people.indices.maxOf { i -> maxOf(ldName.measureText(names[i]), ldTitle.measureText(titles[i]), ldSmall.measureText(c.people[i].years)) }
            val w = pad + av + 8 * d + tw + pad + 3 * d
            val h = pad * 2 + rowH * c.people.size
            // the card sits above the label point, with a small pointer down to it
            val top = y - h - 16 * d
            // under the buttons at the side of the globe: a card that high stays to their left
            val rightEdge = if (top < 340 * d) sideButtonsLeft(80 * d) else width - 4 * d
            val left = (x - w / 2).coerceIn(4 * d, max(4 * d, rightEdge - w))
            val box = floatArrayOf(left - 2 * d, top - 2 * d, left + w + 2 * d, y - 8 * d)
            if (top < 0 || placed.withIndex().any { (k, b) -> k != own && box[0] < b[2] && box[2] > b[0] && box[1] < b[3] && box[3] > b[1] }) continue
            placed += box
            shown++
            // a soft shadow in three steps (a blur is not drawn by the hardware canvas on every version)
            for (k in 3 downTo 1) {
                ldRect.set(left - k * d, top + (2 - k) * d, left + w + k * d, top + h + (k + 1) * d)
                canvas.drawRoundRect(ldRect, corner + k * d, corner + k * d, ldShadow)
            }
            ldRect.set(left, top, left + w, top + h)
            canvas.drawRoundRect(ldRect, corner, corner, ldBg)
            canvas.drawRoundRect(ldRect, corner, corner, ldLine)
            val ax = x.coerceIn(left + corner + 7 * d, max(left + corner + 7 * d, left + w - corner - 7 * d))
            ldPath.reset(); ldPath.moveTo(ax - 7 * d, top + h - d); ldPath.lineTo(ax + 7 * d, top + h - d); ldPath.lineTo(ax, top + h + 7 * d); ldPath.close()
            canvas.drawPath(ldPath, ldBg)
            canvas.drawLine(ax - 7 * d, top + h, ax, top + h + 7 * d, ldLine)
            canvas.drawLine(ax + 7 * d, top + h, ax, top + h + 7 * d, ldLine)
            c.people.forEachIndexed { i, p ->
                val ry = top + pad + i * rowH
                if (i > 0) canvas.drawLine(left + pad + av + 8 * d, ry, left + w - pad, ry, ldLine)
                val cx = left + pad + av / 2
                val cy = ry + rowH / 2
                val r = av / 2
                val pic = if (withPhotos) p.photo?.let { photo(it) } else null
                val alpha = if (pic != null) photoAlpha(p.photo!!) else 0
                if (alpha < 255) drawSilhouette(canvas, cx, cy, r, withPhotos && p.photo != null)
                if (pic != null) drawPortrait(canvas, pic, cx, cy, r, alpha)
                canvas.drawCircle(cx, cy, r, ldRing)
                val tx = left + pad + av + 8 * d
                canvas.drawText(names[i], tx, ry + 15.5f * d, ldName)
                canvas.drawText(titles[i], tx, ry + 28 * d, ldTitle)
                canvas.drawText(p.years, tx, ry + 40 * d, ldSmall)
                leaderHits += Triple(RectF(left, if (i == 0) top else ry, left + w, if (i == c.people.lastIndex) top + h else ry + rowH), p, c)
            }
        }
    }
}
