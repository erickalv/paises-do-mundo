package br.erick.paises

/*
 * The other ways of playing: the app gives a clue (flag, capital or shape) and the player types the place.
 */

import androidx.compose.foundation.Canvas
import androidx.compose.foundation.Image
import androidx.compose.foundation.layout.*
import androidx.compose.material3.Text
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.semantics.LiveRegionMode
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.liveRegion
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.delay
import kotlinx.coroutines.withContext
import kotlin.math.cos
import kotlin.math.max
import kotlin.math.min
import kotlin.math.sin

enum class Quiz(val label: String) { NAMES("Nomes"), FLAGS("Bandeiras"), CAPITALS("Capitais"), SHAPES("Contornos") }

/** places that fly the flag of another one: they are not asked in "Bandeiras" */
val SAME_FLAG = setOf("AKR", "BES", "BLM", "BVT", "CLP", "GLP", "GUF", "HMD", "MAF", "MYT", "REU", "SHN", "SJM", "SPM", "UMI", "WLF")
/** flags told apart only by shade or proportion: either answer counts */
val TWIN_FLAGS = listOf(setOf("TCD", "ROU"), setOf("IDN", "MCO"))

/** the clue of the place to guess, with the buttons to pass */
@Composable
internal fun ClueCard(model: AppModel, host: GlobeHost) {
    val id = model.target ?: return
    val e = model.data.byId.getValue(id)
    Row(
        Modifier.fillMaxWidth().padding(bottom = 10.dp).raised(CardShape).padding(Space.m),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Box(Modifier.weight(1f).heightIn(min = 96.dp), contentAlignment = Alignment.Center) {
            // TalkBack says that there is a new clue, without saying the place
            val clue = "Pista ${model.clueNo}"
            Box(Modifier.size(1.dp).semantics { contentDescription = clue; liveRegion = LiveRegionMode.Polite })
            when (model.quiz) {
                Quiz.FLAGS -> flagImage(e.flag, big = true)?.let {
                    Image(it, "Bandeira do lugar a adivinhar", Modifier.height(96.dp).fillMaxWidth(), contentScale = ContentScale.Fit)
                }
                Quiz.CAPITALS -> Column(Modifier.fillMaxWidth().semantics(mergeDescendants = true) {}) {
                    Text("De qual país ou território é a capital", color = Muted, fontSize = Type.caption)
                    Text(model.data.capitals[id].orEmpty(), color = TextC, fontSize = Type.title, fontWeight = FontWeight.Bold)
                }
                Quiz.SHAPES -> Shape(model.data, e, host)
                Quiz.NAMES -> {}
            }
        }
        Spacer(Modifier.width(Space.m))
        Column(verticalArrangement = Arrangement.spacedBy(Space.s), horizontalAlignment = Alignment.End) {
            if (model.selectedTotal() - model.found.size > 1) SmallButton("Pular") { model.skip() }
            if (model.practice) SmallButton("Resposta") {
                model.answer()?.let { host.flyTo(it.lon, it.lat, host.cam.zoom) }
                host.postDelayed({ host.redraw() }, 3600)   // its name leaves the globe
            }
        }
    }
}

/** the outline of a place, flat, without the globe around it */
@Composable
private fun Shape(data: GeoData, e: Entity, host: GlobeHost) {
    var segs by remember(e.id) { mutableStateOf<FloatArray?>(null) }
    LaunchedEffect(e.id) {
        // the globe's triangles may still be loading right after the app opens
        var hit = host.renderer.hit
        while (hit == null) { delay(100); hit = host.renderer.hit }
        val h = hit
        segs = withContext(Dispatchers.Default) { flatten(h.outline { p -> data.pieceOwner.getOrElse(p) { -1 } == e.index }, e) }
    }
    val line = Gold
    Canvas(Modifier.fillMaxWidth().height(130.dp).semantics { contentDescription = "Contorno do lugar a adivinhar" }) {
        val s = segs ?: return@Canvas
        if (s.isEmpty()) return@Canvas
        var x0 = s[0]; var x1 = s[0]; var y0 = s[1]; var y1 = s[1]
        for (i in s.indices step 2) { x0 = min(x0, s[i]); x1 = max(x1, s[i]); y0 = min(y0, s[i + 1]); y1 = max(y1, s[i + 1]) }
        val k = min(size.width / max(x1 - x0, 1e-6f), size.height / max(y1 - y0, 1e-6f)) * 0.96f
        val ox = size.width / 2 - (x0 + x1) / 2 * k; val oy = size.height / 2 + (y0 + y1) / 2 * k
        for (i in s.indices step 4) drawLine(line, Offset(ox + s[i] * k, oy - s[i + 1] * k), Offset(ox + s[i + 2] * k, oy - s[i + 3] * k), 1.6.dp.toPx(), StrokeCap.Round)
    }
}

/**
 * Segments on the sphere (ax ay az bx by bz) to the plane that touches it at the place (ax ay bx by). Far-off islands
 * (Easter Island, the Azores, Hawaii) are left out: with them the main land would be too small to recognise.
 */
private fun flatten(seg: FloatArray, e: Entity): FloatArray {
    val l = Math.toRadians(e.lon).toFloat(); val p = Math.toRadians(e.lat).toFloat()
    val sl = sin(l); val cl = cos(l); val sp = sin(p); val cp = cos(p)
    val n = seg.size / 6
    val flat = FloatArray(n * 4)
    val part = IntArray(n) { it }
    fun root(i: Int): Int { var r = i; while (part[r] != r) { part[r] = part[part[r]]; r = part[r] }; return r }
    val ends = HashMap<Long, Int>()
    for (i in 0 until n) for (end in 0..1) {
        val x = seg[i * 6 + end * 3]; val y = seg[i * 6 + end * 3 + 1]; val z = seg[i * 6 + end * 3 + 2]
        flat[i * 4 + end * 2] = x * cl - z * sl
        flat[i * 4 + end * 2 + 1] = -x * sp * sl + y * cp - z * sp * cl
        // segments that share a point belong to the same island
        val key = (Math.round(x * 1e5f).toLong() shl 42) xor (Math.round(y * 1e5f).toLong() shl 21) xor Math.round(z * 1e5f).toLong()
        ends.put(key, i)?.let { part[root(i)] = root(it) }
    }
    class Box(var x0: Float = 9f, var y0: Float = 9f, var x1: Float = -9f, var y1: Float = -9f) {
        val segs = ArrayList<Int>()
        val size get() = max(x1 - x0, y1 - y0)
        fun add(x: Float, y: Float) { x0 = min(x0, x); x1 = max(x1, x); y0 = min(y0, y); y1 = max(y1, y) }
    }
    val islands = HashMap<Int, Box>()
    for (i in 0 until n) islands.getOrPut(root(i)) { Box() }.apply { segs += i; add(flat[i * 4], flat[i * 4 + 1]); add(flat[i * 4 + 2], flat[i * 4 + 3]) }
    val rest = islands.values.sortedByDescending { it.size }.toMutableList()
    if (rest.isEmpty()) return FloatArray(0)
    val main = rest.removeAt(0)
    // the floor keeps together archipelagos of tiny islands (Maldives, Cape Verde)
    val reach = max(main.size * 0.35f, 0.03f)
    val kept = arrayListOf(main)
    // neighbours of what is already in, and then theirs (a chain of islands comes whole)
    var i = 0
    while (i < kept.size) {
        val a = kept[i++]
        val near = rest.filter { b -> max(0f, max(b.x0 - a.x1, a.x0 - b.x1)) <= reach && max(0f, max(b.y0 - a.y1, a.y0 - b.y1)) <= reach }
        kept += near; rest.removeAll(near.toSet())
    }
    val out = FloatArray(kept.sumOf { it.segs.size } * 4)
    var k = 0
    for (b in kept) for (s in b.segs) { flat.copyInto(out, k, s * 4, s * 4 + 4); k += 4 }
    return out
}
