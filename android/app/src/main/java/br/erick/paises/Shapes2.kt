package br.erick.paises

import android.content.Context
import org.json.JSONArray
import org.json.JSONObject
import java.io.FileNotFoundException
import kotlin.math.cos
import kotlin.math.hypot
import kotlin.math.roundToInt

/**
 * Formato novo do mapa da História (teste, "PDM3", ver tools/formato2/pecas.py e pack-pecas.mjs): formas próprias com validade
 * em anos, em vez das províncias de hoje. Sem o asset "hist2.bin" o app segue no formato atual.
 *
 * As formas são cortadas numa grade fixa e cada pedaço fica guardado uma vez só: o que não muda de um ano para o outro, ou de um
 * dono para o outro, é a mesma peça.
 */
class Pieces2(
    /** lado da célula e deslocamento da grade, em 1/100 de grau */
    val cell: Int, val shift: Int,
    val col: ShortArray, val row: ShortArray,
    /** vértices a partir do canto da célula (0..200, sem sinal) e o lado que sai de cada um: [KIND] e [LAST] */
    val vx: ByteArray, val vy: ByteArray, val kind: ByteArray,
    /** triângulos: vértices contados a partir do primeiro da peça (sem sinal) */
    val tri: ShortArray,
    /** primeiro vértice e primeiro índice de cada peça, com uma entrada a mais no fim */
    val vFrom: IntArray, val tFrom: IntArray,
) {
    private val firm = IntArray(col.size) { p -> (vFrom[p] until vFrom[p + 1]).count { kind[it].toInt() and KIND == FIRM } }
    private val loose = IntArray(col.size) { p -> (vFrom[p] until vFrom[p + 1]).count { kind[it].toInt() and KIND == LOOSE } }

    fun corners(p: Int) = tFrom[p + 1] - tFrom[p]
    fun firmSides(p: Int) = firm[p]
    fun looseSides(p: Int) = loose[p]
    fun lon0(p: Int) = col[p] * cell + shift
    fun lat0(p: Int) = row[p] * cell + shift

    /** os cantos dos triângulos da peça, em 1/100 de grau */
    inline fun eachCorner(p: Int, f: (lon: Int, lat: Int) -> Unit) {
        val x = lon0(p); val y = lat0(p)
        for (i in tFrom[p] until tFrom[p + 1]) {
            val v = vFrom[p] + (tri[i].toInt() and 0xFFFF)
            f(x + (vx[v].toInt() and 0xFF), y + (vy[v].toInt() and 0xFF))
        }
    }

    /** os lados do tipo [want] ([FIRM] ou [LOOSE]), em 1/100 de grau e na ordem do contorno */
    inline fun eachSide(p: Int, want: Int, f: (lonA: Int, latA: Int, lonB: Int, latB: Int) -> Unit) {
        val x = lon0(p); val y = lat0(p)
        var first = vFrom[p]
        for (v in vFrom[p] until vFrom[p + 1]) {
            val k = kind[v].toInt()
            val last = k and LAST != 0
            if (k and KIND == want) {
                val w = if (last) first else v + 1
                f(x + (vx[v].toInt() and 0xFF), y + (vy[v].toInt() and 0xFF), x + (vx[w].toInt() and 0xFF), y + (vy[w].toInt() and 0xFF))
            }
            if (last) first = v + 1
        }
    }

    /** [lon], [lat] em 1/100 de grau */
    fun contains(p: Int, lon: Double, lat: Double): Boolean {
        val x = lon - lon0(p); val y = lat - lat0(p)
        if (x < 0 || y < 0 || x > cell || y > cell) return false
        val b = vFrom[p]
        for (i in tFrom[p] until tFrom[p + 1] step 3) {
            val u = b + (tri[i].toInt() and 0xFFFF); val v = b + (tri[i + 1].toInt() and 0xFFFF); val w = b + (tri[i + 2].toInt() and 0xFFFF)
            val r = side(u, v, x, y); val s = side(v, w, x, y); val t = side(w, u, x, y)
            // a soma é o dobro da área: triângulo sem área não contém nada
            if (((r >= 0 && s >= 0 && t >= 0) || (r <= 0 && s <= 0 && t <= 0)) && r + s + t != 0.0) return true
        }
        return false
    }

    private fun side(i: Int, j: Int, x: Double, y: Double): Double {
        val ix = vx[i].toInt() and 0xFF; val iy = vy[i].toInt() and 0xFF
        return ((vx[j].toInt() and 0xFF) - ix) * (y - iy) - ((vy[j].toInt() and 0xFF) - iy) * (x - ix)
    }

    companion object {
        /** tipo do lado: 0 = corte da grade (sem linha); firme = confirmado por outra fonte ou pela costa; solto = incerto (tracejado) */
        const val KIND = 3
        const val FIRM = 1
        const val LOOSE = 2
        /** o lado volta ao começo do anel */
        const val LAST = 4
    }
}

class Shape2(
    val y0: Int, val y1: Int, val certainty: Int,
    /** cor de reserva (RGBA), quando o tema não dá a dele */
    val color: FloatArray,
    /** ficha da entidade em hist2.json */
    val key: String,
    val pool: Pieces2,
    /** as peças de [pool] que formam o território */
    val pieces: IntArray,
) {
    fun contains(lon: Double, lat: Double): Boolean = pieces.any { pool.contains(it, lon * 100, lat * 100) }

    /**
     * Distância percorrida pela linha solta até as duas pontas de cada lado (1/100 de grau), na ordem de [Pieces2.eachSide].
     * A linha cortada pela grade continua na peça vizinha, para o tracejado não recomeçar a cada corte.
     */
    fun looseRuns(): ShortArray {
        val n = pieces.sumOf { pool.looseSides(it) }
        val a = IntArray(n); val b = IntArray(n); val len = DoubleArray(n)   // pontas (lon e lat em 16 bits cada) e comprimento
        var i = 0
        for (p in pieces) pool.eachSide(p, Pieces2.LOOSE) { ax, ay, bx, by ->
            a[i] = (ax shl 16) or (ay and 0xFFFF)
            b[i] = (bx shl 16) or (by and 0xFFFF)
            len[i++] = hypot((bx - ax) * cos(Math.toRadians(ay / 100.0)), (by - ay).toDouble())
        }
        // trechos seguidos: o que começa onde outro acaba é a continuação dele
        val heads = (0 until n).filter { it == 0 || a[it] != b[it - 1] }
        val startingAt = HashMap<Int, Int>(heads.size * 2)
        for (h in heads) startingAt.putIfAbsent(a[h], h)
        val continued = BooleanArray(n)
        for (j in 0 until n) if (j == n - 1 || a[j + 1] != b[j]) startingAt[b[j]]?.let { continued[it] = true }
        val out = ShortArray(n * 2)
        val done = BooleanArray(n)
        // primeiro as pontas de verdade; o que sobra são voltas fechadas, que começam em qualquer lugar
        for (h in heads.filter { !continued[it] } + heads) {
            var j = h
            var d = 0.0
            while (!done[j]) {
                done[j] = true
                out[2 * j] = d.roundToInt().toShort()
                d += len[j]
                out[2 * j + 1] = d.roundToInt().toShort()
                j = if (j + 1 < n && a[j + 1] == b[j]) j + 1 else startingAt[b[j]] ?: break
            }
        }
        return out
    }
}

/** Valores de uma entidade por trecho de anos: [ano inicial, ano final, valor]. */
typealias Spans = List<Triple<Int, Int, String>>

fun Spans.at(y: Int): String? = firstOrNull { y >= it.first && y <= it.second }?.third

/** Ficha de uma entidade do formato novo (tools/formato2/rotulos.py): onde escrever o nome em cada ano, nomes e atributos conferidos. */
class Card2(val key: String, val index: Int, private val places: List<Place>, val names: Spans, val flags: Spans, val owners: Spans, val texts: Map<String, Spans>) {
    class Place(val y0: Int, val y1: Int, val lon: Double, val lat: Double, val sr: Double)

    fun unit(y: Int): YearUnit? {
        val p = places.firstOrNull { y >= it.y0 && y <= it.y1 } ?: return null
        return YearUnit(key = "n2:$key", name = names.at(y) ?: return null, flag = flags.at(y) ?: "blank", lon = p.lon, lat = p.lat, members = emptyList(),
            historical = true, sr = p.sr, dot = false, code = CODE + index, owner = owners.at(y))
    }

    /** trechos de anos seguidos em que a entidade está no mapa */
    val years: List<IntRange> = ArrayList<IntRange>().also { out ->
        for (p in places) {
            val last = out.lastOrNull()
            if (last != null && last.last == p.y0 - 1) out[out.lastIndex] = last.first..p.y1 else out += p.y0..p.y1
        }
    }

    companion object {
        /** os códigos das unidades do formato novo começam aqui, longe dos do mapa atual */
        const val CODE = 1_000_000
    }
}

/** O mapa no formato novo: vale nos anos [years] e onde alguma forma cobre o chão; no resto vale o mapa atual. */
class Map2(
    val shapes: List<Shape2>, val cards: Map<String, Card2>, val years: IntRange,
    /** nomes do mapa atual cujo lugar uma forma nova cobriu, mas que têm bastante chão à vista em outra parte: o lugar novo */
    private val moved: Map<String, List<Card2.Place>>,
    /** trechos de anos já refeitos: quem está no primeiro ano de um deles pode ter começado antes, e no último pode ter durado mais */
    windows: List<IntRange>,
) {
    val openStarts: Set<Int> = windows.map { it.first }.toSet()
    val openEnds: Set<Int> = windows.map { it.last }.toSet()

    /** [u], do mapa atual, com o nome onde ainda se vê o chão dele; null quando as formas novas cobrem tudo (ou quase) */
    fun visible(u: YearUnit, y: Int): YearUnit? {
        if (unitAt(u.lon, u.lat, y) == null) return u
        val p = moved[u.name]?.firstOrNull { y >= it.y0 && y <= it.y1 } ?: return null
        return YearUnit(u.key, u.name, u.flag, p.lon, p.lat, u.members, u.historical, p.sr, u.dot, u.code, u.owner)
    }
    fun visible(name: String, lon: Double, lat: Double, y: Int) = unitAt(lon, lat, y) == null || moved[name]?.any { y >= it.y0 && y <= it.y1 } == true

    /** anos em que alguma coisa muda nestas formas, com o primeiro ano depois do fim */
    val cuts: List<Int> = (shapes.flatMap { listOf(it.y0, it.y1 + 1) } + cards.values.flatMap { c -> c.names.flatMap { listOf(it.first, it.second + 1) } } + years.first + (years.last + 1))
        .filter { it in years.first..years.last + 1 }.distinct().sorted()

    // as formas sob um ponto são as mesmas para todos os anos: andar pela régua não procura de novo nos triângulos
    private val under = object : android.util.LruCache<Pair<Double, Double>, List<Shape2>>(4096) {
        override fun create(key: Pair<Double, Double>): List<Shape2> = shapes.filter { it.contains(key.first, key.second) }
    }

    /** quem está por cima neste ponto; null = ali vale o mapa atual */
    fun unitAt(lon: Double, lat: Double, y: Int): YearUnit? {
        if (y !in years) return null
        return under.get(lon to lat).asReversed().firstNotNullOfOrNull { s -> if (y in s.y0..s.y1) cards[s.key]?.unit(y) else null }
    }

    /** o mesmo, com folga de até [reach] graus, do mais perto para o mais longe: para um toque na beira, que as formas não cobrem */
    fun unitNear(lon: Double, lat: Double, y: Int, reach: Double): YearUnit? =
        NEAR.firstNotNullOfOrNull { (r, dx, dy) -> if (r > reach) null else unitAt(lon + dx, lat + dy, y) }

    // a cada quadro: a mesma lista enquanto o ano não muda (dois anos lado a lado usam duas)
    private val shapeCache = object : android.util.LruCache<Int, List<Shape2>>(4) {
        override fun create(key: Int): List<Shape2> = shapes.filter { key in it.y0..it.y1 }
    }

    /** formas do ano, das de baixo para as de cima */
    fun shapesAt(y: Int): List<Shape2> = shapeCache.get(y)

    private val unitCache = android.util.LruCache<Int, List<YearUnit>>(8)

    /** entidades à vista no ano, das maiores para as menores */
    fun units(y: Int): List<YearUnit> {
        if (y !in years) return emptyList()
        return unitCache.get(y) ?: cards.values.mapNotNull { it.unit(y) }.sortedByDescending { it.sr }.also { unitCache.put(y, it) }
    }

    companion object {
        /** folga de um toque: no mar do mapa atual; na sobra de terra de um território já coberto; na beira de um país de hoje */
        const val SEA = 0.16
        const val STRIP = 0.08
        const val EDGE = 0.02
        private val NEAR = listOf(EDGE, 0.04, STRIP, SEA).flatMap { r ->
            val d = r * 0.7071
            listOf(r to 0.0, -r to 0.0, 0.0 to r, 0.0 to -r, d to d, d to -d, -d to d, -d to -d).map { Triple(r, it.first, it.second) }
        }
    }
}

object Shapes2 {
    private const val SHAPES = "hist2.bin"
    private const val CARDS = "hist2.json"
    private const val MAGIC = "PDM3"

    /** null quando os assets não existem (formato atual) */
    fun load(context: Context): Map2? {
        val stream = try {
            context.assets.open(SHAPES)
        } catch (e: FileNotFoundException) {
            return null
        }
        val shapes = read(stream.use { it.readBytes() })
        val o = JSONObject(context.assets.open(CARDS).bufferedReader().use { it.readText() })
        val u = o.getJSONObject("u")
        val cards = LinkedHashMap<String, Card2>()
        for (k in u.keys()) cards[k] = card(k, cards.size, u.getJSONObject(k))
        val years = o.getJSONArray("anos")
        val w = o.getJSONArray("trechos")
        val v = o.getJSONObject("v")
        return Map2(shapes, cards, years.getInt(0)..years.getInt(1), v.keys().asSequence().associateWith { places(v.getJSONArray(it)) },
            List(w.length()) { i -> w.getJSONArray(i).let { it.getInt(0)..it.getInt(1) } })
    }

    private fun spans(a: JSONArray?): Spans = if (a == null) emptyList() else List(a.length()) { i -> a.getJSONArray(i).let { Triple(it.getInt(0), it.getInt(1), it.getString(2)) } }

    private fun places(a: JSONArray) = List(a.length()) { i ->
        a.getJSONArray(i).let { Card2.Place(it.getInt(0), it.getInt(1), it.getInt(2) / 100.0, it.getInt(3) / 100.0, it.getDouble(4)) }
    }

    private fun card(key: String, index: Int, o: JSONObject): Card2 {
        return Card2(key, index, places(o.getJSONArray("p")), spans(o.getJSONArray("n")), spans(o.optJSONArray("f")), spans(o.optJSONArray("o")),
            listOf("r", "t", "l", "c", "lp").associateWith { spans(o.optJSONArray(it)) })
    }

    /** Os campos vêm em blocos: todos os bytes baixos de um campo, depois todos os altos (assim o APK comprime bem). */
    private class Planes(val b: ByteArray) {
        var at = 0
        fun bytes(n: Int): ByteArray = b.copyOfRange(at, at + n).also { at += n }
        fun shorts(n: Int): ShortArray {
            val o = at
            at += 2 * n
            return ShortArray(n) { ((b[o + it].toInt() and 0xFF) or (b[o + n + it].toInt() shl 8)).toShort() }
        }
        fun u16(n: Int): IntArray = shorts(n).let { s -> IntArray(n) { s[it].toInt() and 0xFFFF } }
        fun u32(n: Int): IntArray { val lo = u16(n); val hi = u16(n); return IntArray(n) { lo[it] or (hi[it] shl 16) } }
        fun word(): Int = java.nio.ByteBuffer.wrap(b, at, 4).order(java.nio.ByteOrder.LITTLE_ENDIAN).int.also { at += 4 }
        /** diferenças de um vértice para o seguinte, em um byte que dá a volta */
        fun steps(n: Int): ByteArray { val a = bytes(n); for (i in 1 until n) a[i] = (a[i] + a[i - 1]).toByte(); return a }
        fun text(): String { val n = (b[at].toInt() and 0xFF) or ((b[at + 1].toInt() and 0xFF) shl 8); return String(b, at + 2, n, Charsets.UTF_8).also { at += 2 + n } }
    }

    private fun starts(counts: IntArray, each: Int): IntArray {
        val out = IntArray(counts.size + 1)
        for (i in counts.indices) out[i + 1] = out[i] + counts[i] * each
        return out
    }

    private fun read(b: ByteArray): List<Shape2> {
        require(b.size > 36 && String(b, 0, 4, Charsets.ISO_8859_1) == MAGIC) { "$SHAPES: cabeçalho inválido" }
        val r = Planes(b).apply { at = 4 }
        val cell = r.word(); val shift = r.word()
        val nPieces = r.word(); val nVerts = r.word(); val nIdx = r.word(); val nKeys = r.word(); val nShapes = r.word(); val nRefs = r.word()
        val col = r.shorts(nPieces); val row = r.shorts(nPieces)
        val vFrom = starts(r.u16(nPieces), 1); val tFrom = starts(r.u16(nPieces), 3)
        val x = r.steps(nVerts); val y = r.steps(nVerts); val kind = r.bytes(nVerts)
        val pool = Pieces2(cell, shift, col, row, x, y, kind, r.shorts(nIdx), vFrom, tFrom)
        val keys = List(nKeys) { r.text() }
        val y0 = r.shorts(nShapes); val y1 = r.shorts(nShapes); val certainty = r.bytes(nShapes)
        val rgb = List(3) { r.bytes(nShapes) }
        val key = r.u16(nShapes); val from = starts(r.u16(nShapes), 1)
        val refs = r.u32(nRefs)
        var last = 0
        for (i in refs.indices) { last += (refs[i] ushr 1) xor -(refs[i] and 1); refs[i] = last }
        require(r.at == b.size && from.last() == nRefs && vFrom.last() == nVerts && tFrom.last() == nIdx) { "$SHAPES: tamanho inesperado" }
        return List(nShapes) { i ->
            val color = FloatArray(4) { c -> if (c < 3) (rgb[c][i].toInt() and 0xFF) / 255f else 1f }
            Shape2(y0[i].toInt(), y1[i].toInt(), certainty[i].toInt(), color, keys[key[i]], pool, refs.copyOfRange(from[i], from[i + 1]))
        }
    }
}
