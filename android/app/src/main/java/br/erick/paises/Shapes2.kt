package br.erick.paises

import android.content.Context
import org.json.JSONArray
import org.json.JSONObject
import java.io.DataInputStream
import java.io.FileNotFoundException
import kotlin.math.cos
import kotlin.math.hypot
import kotlin.math.roundToInt

/**
 * Formato novo do mapa da História (teste, "PDMU", ver tools/formato2/pack-tri.mjs): formas próprias com validade
 * em anos, em vez das províncias de hoje. Sem o asset "hist2.bin" o app segue no formato atual.
 */
class Shape2(
    val y0: Int, val y1: Int, val certainty: Int,
    /** cor de reserva (RGBA), quando o tema não dá a dele */
    val color: FloatArray,
    /** ficha da entidade em hist2.json */
    val key: String,
    /** triângulos prontos: pares lon, lat em 1/100 de grau */
    val triangles: ShortArray,
    /** lados do contorno confirmados por outra fonte ou pela costa: dois pontos (lon, lat) cada */
    val firm: ShortArray,
    /** lados incertos, no mesmo formato e na ordem do contorno (o tracejado segue de um para o outro) */
    val loose: ShortArray,
) {
    // caixa da forma, para não olhar os triângulos das que estão longe
    private val lon0: Int; private val lon1: Int; private val lat0: Int; private val lat1: Int

    init {
        var a = Int.MAX_VALUE; var b = Int.MIN_VALUE; var c = Int.MAX_VALUE; var d = Int.MIN_VALUE
        for (i in triangles.indices step 2) {
            val x = triangles[i].toInt(); val y = triangles[i + 1].toInt()
            if (x < a) a = x; if (x > b) b = x; if (y < c) c = y; if (y > d) d = y
        }
        lon0 = a; lon1 = b; lat0 = c; lat1 = d
    }

    /** distância percorrida pela linha solta até as pontas de cada lado (1/100 de grau), para o tracejado seguir de um para o outro */
    val run: ShortArray by lazy {
        val out = ShortArray(loose.size / 2)
        var d = 0.0
        for (i in loose.indices step 4) {
            if (i > 0 && (loose[i] != loose[i - 2] || loose[i + 1] != loose[i - 1])) d = 0.0
            out[i / 2] = d.roundToInt().toShort()
            d += hypot((loose[i + 2] - loose[i]) * cos(Math.toRadians(loose[i + 1] / 100.0)), (loose[i + 3] - loose[i + 1]).toDouble())
            out[i / 2 + 1] = d.roundToInt().toShort()
        }
        out
    }

    fun contains(lon: Double, lat: Double): Boolean {
        val x = lon * 100; val y = lat * 100
        if (x < lon0 || x > lon1 || y < lat0 || y > lat1) return false
        val t = triangles
        fun side(i: Int, j: Int): Double = (t[j] - t[i]) * (y - t[i + 1]) - (t[j + 1] - t[i + 1]) * (x - t[i])
        for (i in t.indices step 6) {
            val a = side(i, i + 2); val b = side(i + 2, i + 4); val c = side(i + 4, i)
            // a soma é o dobro da área: triângulo sem área não contém nada
            if (((a >= 0 && b >= 0 && c >= 0) || (a <= 0 && b <= 0 && c <= 0)) && a + b + c != 0.0) return true
        }
        return false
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
    private const val MAGIC = 0x50444D55 // "PDMU"

    /** null quando os assets não existem (formato atual) */
    fun load(context: Context): Map2? {
        val stream = try {
            context.assets.open(SHAPES)
        } catch (e: FileNotFoundException) {
            return null
        }
        val shapes = DataInputStream(stream.buffered(1 shl 16)).use { read(it) }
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

    private fun shorts(input: DataInputStream, n: Int): ShortArray {
        val b = ByteArray(n * 2)
        input.readFully(b)
        val out = ShortArray(n)
        java.nio.ByteBuffer.wrap(b).asShortBuffer().get(out)
        return out
    }

    private fun read(input: DataInputStream): List<Shape2> {
        require(input.readInt() == MAGIC) { "$SHAPES: cabeçalho inválido" }
        return List(input.readInt()) {
            val y0 = input.readShort().toInt()
            val y1 = input.readShort().toInt()
            val certainty = input.readUnsignedByte()
            val color = FloatArray(4) { if (it < 3) input.readUnsignedByte() / 255f else 1f }
            val key = ByteArray(input.readUnsignedShort()).also { input.readFully(it) }.toString(Charsets.UTF_8)
            val triangles = shorts(input, input.readInt() * 2)
            val firm = shorts(input, input.readInt() * 2)
            val loose = shorts(input, input.readInt() * 2)
            Shape2(y0, y1, certainty, color, key, triangles, firm, loose)
        }
    }
}
