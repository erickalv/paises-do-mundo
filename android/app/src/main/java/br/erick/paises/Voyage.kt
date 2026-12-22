package br.erick.paises

import android.content.Context
import android.graphics.Color
import kotlin.math.acos
import kotlin.math.asin
import kotlin.math.atan2
import kotlin.math.cos
import kotlin.math.sin

/** One stop of a historical voyage: the article of the place on the en.wikipedia gave the coordinates (tools/gen-routes.py). */
class VoyagePoint(val name: String, val year: Int?, val lon: Double, val lat: Double, val wiki: String?)

/** A famous journey drawn on the globe, stop by stop (assets/routes.json). */
class VoyageRoute(
    val id: String, val name: String, val y0: Int, val y1: Int, val wiki: String?, val color: Int, val source: String,
    val pts: List<VoyagePoint>,
    /** summary in Portuguese when [wiki] exists only in English */
    val text: String? = null,
) {
    /** the named places; a point without a name only bends the line so it does not cross a continent */
    val stops: List<VoyagePoint> = pts.filter { it.name.isNotEmpty() }
    val span: String get() = if (y0 == y1) yearLabel(y0) else "${yearLabel(y0)}–${yearLabel(y1)}"
}

/** read by the globe and the panels; set once, in the background, before the first screen */
@Volatile var VOYAGES: List<VoyageRoute> = emptyList()

fun loadVoyages(ctx: Context): List<VoyageRoute> = try {
    val a = org.json.JSONArray(ctx.assets.open("routes.json").bufferedReader().use { it.readText() })
    List(a.length()) { i ->
        val o = a.getJSONObject(i)
        val p = o.getJSONArray("p")
        VoyageRoute(
            o.getString("id"), o.getString("name"), o.getInt("y0"), o.getInt("y1"), o.optString("w").ifEmpty { null },
            try { Color.parseColor(o.optString("c", "#B3412E")) } catch (_: Exception) { Color.parseColor("#B3412E") },
            o.optString("src"),
            List(p.length()) { k -> p.getJSONObject(k).let { q -> VoyagePoint(q.getString("n"), if (q.has("y")) q.getInt("y") else null, q.getDouble("lon"), q.getDouble("lat"), q.optString("w").ifEmpty { null }) } },
            o.optString("t").ifEmpty { null },
        )
    }
} catch (_: Exception) { emptyList() }

/** point on the great circle between two places, [t] from 0 to 1 */
fun greatCircle(lon0: Double, lat0: Double, lon1: Double, lat1: Double, t: Double): DoubleArray {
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

/** angle in degrees between two places */
fun arcDeg(lon0: Double, lat0: Double, lon1: Double, lat1: Double): Double {
    val p0 = Math.toRadians(lat0); val p1 = Math.toRadians(lat1); val dl = Math.toRadians(lon1 - lon0)
    return Math.toDegrees(acos((sin(p0) * sin(p1) + cos(p0) * cos(p1) * cos(dl)).coerceIn(-1.0, 1.0)))
}

/** a voyage being played: each leg takes [LEG_MS]; with animations off (or [animate] false) the whole route shows at once */
class VoyageRun(val route: VoyageRoute, startAt: Long, val animate: Boolean) {
    val t0 = startAt
    val legs get() = route.pts.size - 1

    /** progress in legs: 0 .. [legs] (the integer part is the leg being sailed) */
    fun progress(now: Long): Double = if (!animate) legs.toDouble() else ((now - t0).toDouble() / LEG_MS).coerceIn(0.0, legs.toDouble())
    fun finished(now: Long) = progress(now) >= legs
    /** the stop last reached (0 = start) */
    fun stop(now: Long): Int = progress(now).toInt().coerceAtMost(legs)

    /** where the ship is: a smooth glide inside each leg */
    fun position(now: Long): DoubleArray {
        val p = progress(now)
        val i = p.toInt().coerceAtMost(legs - 1)
        val f = p - i
        val e = f * f * (3 - 2 * f)
        val a = route.pts[i]; val b = route.pts[i + 1]
        return greatCircle(a.lon, a.lat, b.lon, b.lat, if (animate) e else 1.0)
    }

    companion object { const val LEG_MS = 1500L }
}
