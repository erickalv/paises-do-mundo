package br.erick.paises

import android.content.Context
import org.json.JSONArray
import org.json.JSONObject
import java.io.FileNotFoundException
import java.io.InputStream
import kotlin.math.ceil
import kotlin.math.cos
import kotlin.math.floor
import kotlin.math.hypot
import kotlin.math.roundToInt

/**
 * Formato novo do mapa da História ("PDM4", ver tools/formato2/pecas.py, linhas.py e pack-linhas.mjs): formas próprias com
 * validade em anos, em vez das províncias de hoje. Sem o asset "hist2.bin" o app segue no formato atual.
 *
 * As formas são cortadas numa grade fixa e cada pedaço fica guardado uma vez só: o que não muda de um ano para o outro, ou de um
 * dono para o outro, é a mesma peça.
 */
class Pieces2(
    /** lado da célula e deslocamento da grade, em 1/100 de grau */
    val cell: Int, val shift: Int,
    val col: ShortArray, val row: ShortArray,
    /** vértices a partir do canto da célula (0..200, sem sinal) */
    val vx: ByteArray, val vy: ByteArray,
    /** triângulos: vértices contados a partir do primeiro da peça (sem sinal) */
    val tri: ShortArray,
    /** primeiro vértice e primeiro índice de cada peça, com uma entrada a mais no fim */
    val vFrom: IntArray, val tFrom: IntArray,
) {
    val size get() = col.size
    fun corners(p: Int) = tFrom[p + 1] - tFrom[p]
    fun lon0(p: Int) = col[p] * cell + shift
    fun lat0(p: Int) = row[p] * cell + shift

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

    /** soma em [out] a área da peça na esfera de raio 1 e o centro dela vezes a área: [área, x, y, z] */
    fun addArea(p: Int, out: DoubleArray) {
        val b = vFrom[p]
        for (i in tFrom[p] until tFrom[p + 1] step 3) {
            val u = b + (tri[i].toInt() and 0xFFFF); val v = b + (tri[i + 1].toInt() and 0xFFFF); val w = b + (tri[i + 2].toInt() and 0xFFFF)
            val wx = (vx[w].toInt() and 0xFF).toDouble(); val wy = (vy[w].toInt() and 0xFF).toDouble()
            val lon = Math.toRadians((lon0(p) + ((vx[u].toInt() and 0xFF) + (vx[v].toInt() and 0xFF) + wx) / 3) / 100)
            val lat = Math.toRadians((lat0(p) + ((vy[u].toInt() and 0xFF) + (vy[v].toInt() and 0xFF) + wy) / 3) / 100)
            val rad = Math.toRadians(0.01)
            val a = kotlin.math.abs(side(u, v, wx, wy)) / 2 * rad * rad * cos(lat)
            out[0] += a; out[1] += a * cos(lat) * cos(lon); out[2] += a * cos(lat) * kotlin.math.sin(lon); out[3] += a * kotlin.math.sin(lat)
        }
    }

    private fun side(i: Int, j: Int, x: Double, y: Double): Double {
        val ix = vx[i].toInt() and 0xFF; val iy = vy[i].toInt() and 0xFF
        return ((vx[j].toInt() and 0xFF) - ix) * (y - iy) - ((vy[j].toInt() and 0xFF) - iy) * (x - ix)
    }
}

/**
 * As fronteiras, separadas das formas: a que divide dois territórios é uma linha só, e o que passaria por baixo de outra forma não
 * existe. Cada linha vale em certos trechos de anos.
 */
class Lines2(
    private val cell: Int, private val shift: Int, val col: ShortArray, val row: ShortArray,
    /** linha incerta: vai tracejada */
    private val loose: BooleanArray,
    /** primeiro ponto e primeiro trecho de anos de cada linha, com uma entrada a mais no fim */
    private val from: IntArray, private val spanFrom: IntArray,
    /** pontos a partir do canto da célula (0..200, sem sinal); [far]: um bit por ponto, os que bastam com o globo inteiro na tela */
    private val x: ByteArray, private val y: ByteArray, private val far: ByteArray,
    private val y0: ShortArray, private val y1: ShortArray,
) {
    val size get() = col.size
    fun isLoose(l: Int) = loose[l]

    /** dois pontos, um de cada lado do trecho mais longo da linha (1/100 de grau), dentro da célula dela: [lon, lat, lon, lat] */
    fun sidesOf(l: Int, out: DoubleArray) {
        var best = -1.0
        for (i in from[l] until from[l + 1] - 1) {
            val dx = (lon(l, i + 1) - lon(l, i)).toDouble(); val dy = (lat(l, i + 1) - lat(l, i)).toDouble()
            val d = hypot(dx, dy)
            if (d <= best) continue
            best = d
            val mx = (lon(l, i + 1) + lon(l, i)) / 2.0; val my = (lat(l, i + 1) + lat(l, i)) / 2.0
            val nx = -dy / d * ASIDE; val ny = dx / d * ASIDE
            out[0] = mx + nx; out[1] = my + ny; out[2] = mx - nx; out[3] = my - ny
        }
    }
    fun inYear(l: Int, year: Int): Boolean {
        for (s in spanFrom[l] until spanFrom[l + 1]) if (year >= y0[s] && year <= y1[s]) return true
        return false
    }
    private fun lon(l: Int, i: Int) = col[l] * cell + shift + (x[i].toInt() and 0xFF)
    private fun lat(l: Int, i: Int) = row[l] * cell + shift + (y[i].toInt() and 0xFF)
    private fun isFar(i: Int) = far[i shr 3].toInt() shr (i and 7) and 1

    /**
     * Escreve em [out], a partir de [at], os lados da linha do desenho de perto ou do de longe ([onlyFar]): longitude e latitude das duas
     * pontas (1/100 de grau), a distância percorrida em cada uma, o tipo (0 firme, 1 incerta) e se ela separa dois Estados do mesmo
     * império ([inner]). [dash]: ver [dashStarts].
     */
    fun put(l: Int, onlyFar: Boolean, dash: Pair<Float, Boolean>?, inner: Boolean, out: ShortArray, at: Int) {
        var o = at
        var d = 0f
        var a = -1
        var dA = 0f
        val back = dash?.second == true
        val start = (dash?.first ?: 0f) + if (back) length(l) else 0f
        for (i in from[l] until from[l + 1]) {
            if (dash != null && i > from[l]) d += step(l, i)
            if (onlyFar && isFar(i) == 0) continue
            if (a >= 0) {
                // a distância cresce sempre da primeira para a segunda ponta
                val p = if (back) i else a
                val q = if (back) a else i
                out[o] = lon(l, p).toShort(); out[o + 1] = lat(l, p).toShort(); out[o + 2] = lon(l, q).toShort(); out[o + 3] = lat(l, q).toShort()
                out[o + 4] = (if (back) start - d else start + dA).roundToInt().toShort()
                out[o + 5] = (if (back) start - dA else start + d).roundToInt().toShort()
                out[o + 6] = if (dash != null) 1 else 0
                out[o + 7] = if (inner) 1 else 0
                o += SIDE
            }
            a = i; dA = d
        }
    }

    private fun length(l: Int): Float { var d = 0f; for (i in from[l] + 1 until from[l + 1]) d += step(l, i); return d }

    /** quantos lados a linha tem no desenho de perto ou no de longe */
    fun sides(l: Int, onlyFar: Boolean): Int {
        if (!onlyFar) return from[l + 1] - from[l] - 1
        var n = -1
        for (i in from[l] until from[l + 1]) n += isFar(i)
        return maxOf(n, 0)
    }

    private fun step(l: Int, i: Int): Float =
        hypot((lon(l, i) - lon(l, i - 1)) * cos(Math.toRadians(lat(l, i) / 100.0)), (lat(l, i) - lat(l, i - 1)).toDouble()).toFloat()

    /**
     * Para cada linha incerta de [some], onde ela começa na contagem dos traços: a linha cortada pela grade continua na célula vizinha,
     * para o tracejado não recomeçar a cada corte. Devolve o começo e se ela é percorrida de trás para a frente.
     */
    fun dashStarts(some: List<Int>): Map<Int, Pair<Float, Boolean>> {
        fun end(l: Int, last: Boolean): Int { val i = if (last) from[l + 1] - 1 else from[l]; return (lon(l, i) shl 16) or (lat(l, i) and 0xFFFF) }
        val at = HashMap<Int, ArrayList<Int>>(some.size * 2)
        for (l in some) { at.getOrPut(end(l, false)) { ArrayList(2) } += l; at.getOrPut(end(l, true)) { ArrayList(2) } += l }
        val out = HashMap<Int, Pair<Float, Boolean>>(some.size * 2)
        fun walk(first: Int, back: Boolean) {
            var l = first
            var reversed = back
            var d = 0f
            while (l !in out) {
                if (d > 30_000f) d = 0f   // cabe em 16 bits
                out[l] = d to reversed
                d += length(l)
                val p = end(l, !reversed)
                val next = at.getValue(p).takeIf { it.size == 2 }?.firstOrNull { it != l } ?: return
                l = next
                reversed = end(l, false) != p
            }
        }
        // primeiro as pontas de verdade; o que sobra são voltas fechadas, que começam em qualquer lugar
        for (l in some) for (last in listOf(false, true)) if (l !in out && at.getValue(end(l, last)).size != 2) walk(l, last)
        for (l in some) if (l !in out) walk(l, false)
        return out
    }

    companion object {
        /** números por lado em [put] */
        const val SIDE = 8
        /** distância dos pontos de [sidesOf] até a linha */
        private const val ASIDE = 1.5
    }
}

class Shape2(
    val y0: Int, val y1: Int, val certainty: Int,
    /** cor de reserva (RGBA), quando o tema não dá a dele */
    val color: FloatArray,
    /** ficha da entidade em hist2.json */
    val key: String,
    /** a parte de um território que fica dentro de um império (tools/grupos/corta.py): o código do grupo */
    val part: String?,
    val pool: Pieces2,
    /** as peças de [pool] que formam o território */
    val pieces: IntArray,
)

/** Valores de uma entidade por trecho de anos: [ano inicial, ano final, valor]. */
typealias Spans = List<Triple<Int, Int, String>>

fun Spans.at(y: Int): String? = firstOrNull { y >= it.first && y <= it.second }?.third

/** Ficha de uma entidade do formato novo (tools/formato2/rotulos.py): onde escrever o nome em cada ano, nomes e atributos conferidos. */
class Card2(val key: String, val index: Int, private val places: List<Place>, val names: Spans, val flags: Spans, val owners: Spans, val texts: Map<String, Spans>) {
    class Place(val y0: Int, val y1: Int, val lon: Double, val lat: Double, val sr: Double)

    /** se [unit] tem o que dar no ano (sem criar a unidade) */
    fun shows(y: Int) = places.any { y >= it.y0 && y <= it.y1 } && names.any { y >= it.first && y <= it.second }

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

/** [from] k a [from] k+1 = o que [put] deu para a chave k, na ordem em que deu (é chamado duas vezes: uma conta, outra guarda). */
private class Lists(keys: Int, fill: ((key: Int, value: Int) -> Unit) -> Unit) {
    val from = IntArray(keys + 1)
    val values: IntArray
    init {
        fill { k, _ -> from[k + 1]++ }
        for (k in 0 until keys) from[k + 1] += from[k]
        values = IntArray(from[keys])
        val at = from.copyOf()
        fill { k, v -> values[at[k]++] = v }
    }
}

/**
 * Quem está sob um ponto, sem olhar todas as formas: só as peças da célula da grade em que ele cai e, de cada peça que o contém, as
 * formas que a usam. Sem isso, montar a lista de territórios levava segundos no celular e a tela travava.
 */
private class PieceIndex(private val shapes: List<Shape2>) {
    private val pool: Pieces2? = shapes.firstOrNull()?.pool
    private val col0: Int = pool?.col?.minOrNull()?.toInt() ?: 0
    private val row0: Int = pool?.row?.minOrNull()?.toInt() ?: 0
    private val cols: Int = pool?.let { (it.col.maxOrNull() ?: 0) - col0 + 1 } ?: 0
    private val rows: Int = pool?.let { (it.row.maxOrNull() ?: 0) - row0 + 1 } ?: 0
    private val inCell = Lists(cols * rows) { put -> pool?.let { p -> for (i in 0 until p.size) put((p.row[i] - row0) * cols + (p.col[i] - col0), i) } }
    private val usedBy = Lists(pool?.size ?: 0) { put -> for (s in shapes.indices) for (p in shapes[s].pieces) put(p, s) }

    /** as formas que contêm o ponto (graus), na ordem de [shapes] */
    fun shapesUnder(lon: Double, lat: Double): List<Shape2> {
        val p = pool ?: return emptyList()
        val x = lon * 100; val y = lat * 100
        var found = IntArray(64)
        var n = 0
        // um ponto em cima de uma linha da grade está nas células dos dois lados
        val cx = (x - p.shift) / p.cell; val cy = (y - p.shift) / p.cell
        for (r in ceil(cy).toInt() - 1..floor(cy).toInt()) for (c in ceil(cx).toInt() - 1..floor(cx).toInt()) {
            if (c - col0 !in 0 until cols || r - row0 !in 0 until rows) continue
            val k = (r - row0) * cols + (c - col0)
            for (i in inCell.from[k] until inCell.from[k + 1]) {
                val piece = inCell.values[i]
                if (!p.contains(piece, x, y)) continue
                for (u in usedBy.from[piece] until usedBy.from[piece + 1]) {
                    if (n == found.size) found = found.copyOf(n * 2)
                    found[n++] = usedBy.values[u]
                }
            }
        }
        found.sort(0, n)
        val out = ArrayList<Shape2>()
        for (i in 0 until n) if (i == 0 || found[i] != found[i - 1]) out += shapes[found[i]]
        return out
    }
}

/** O mapa no formato novo: vale nos anos [years] e onde alguma forma cobre o chão; no resto vale o mapa atual. */
class Map2(
    val shapes: List<Shape2>, val lines: Lines2, val cards: Map<String, Card2>, val years: IntRange,
    /** nomes do mapa atual cujo lugar uma forma nova cobriu, mas que têm bastante chão à vista em outra parte: o lugar novo */
    private val moved: Map<String, List<Card2.Place>>,
    /** trechos de anos já refeitos: quem está no primeiro ano de um deles pode ter começado antes, e no último pode ter durado mais */
    windows: List<IntRange>,
    private val groups: Groups = Groups.NONE,
) {
    val openStarts: Set<Int> = windows.map { it.first }.toSet()
    // o ano anterior a um trecho também: o nome que só o mapa de sempre usa para ali porque o mapa muda, não porque acabou
    val openEnds: Set<Int> = windows.flatMap { listOf(it.first - 1, it.last) }.toSet()

    /** [u], do mapa atual, com o nome onde ainda se vê o chão dele; null quando as formas novas cobrem tudo (ou quase) */
    fun visible(u: YearUnit, y: Int): YearUnit? {
        if (unitAt(u.lon, u.lat, y) == null) return u
        val p = moved[u.name]?.firstOrNull { y >= it.y0 && y <= it.y1 } ?: return null
        return YearUnit(u.key, u.name, u.flag, p.lon, p.lat, u.members, u.historical, p.sr, u.dot, u.code, u.owner)
    }
    /**
     * O mesmo para um nome e um lugar, em muitos anos seguidos (a lista de territórios pergunta isso milhões de vezes): o que está
     * sob o ponto e onde o nome se mudou são achados uma vez só.
     */
    fun visibleAt(name: String, lon: Double, lat: Double): (Int) -> Boolean {
        val here = under.get(lon to lat)
        val away = moved[name]
        return { y ->
            y !in years || here.none { y >= it.y0 && y <= it.y1 && cards[it.key]?.shows(y) == true } ||
                away?.any { y >= it.y0 && y <= it.y1 } == true
        }
    }

    /** anos em que alguma coisa muda nestas formas, com o primeiro ano depois do fim */
    val cuts: List<Int> = (shapes.flatMap { listOf(it.y0, it.y1 + 1) } + cards.values.flatMap { c -> c.names.flatMap { listOf(it.first, it.second + 1) } } + years.first + (years.last + 1))
        .filter { it in years.first..years.last + 1 }.distinct().sorted()

    // as formas sob um ponto são as mesmas para todos os anos: andar pela régua não procura de novo nos triângulos
    private val index = PieceIndex(shapes)
    private val under = object : android.util.LruCache<Pair<Double, Double>, List<Shape2>>(4096) {
        override fun create(key: Pair<Double, Double>): List<Shape2> = index.shapesUnder(key.first, key.second)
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
        override fun create(key: Int): List<Shape2> = if (key !in years) emptyList() else shapes.filter { key in it.y0..it.y1 }
    }

    // entrar num império, ou sair dele, muda quais linhas são de dentro, mesmo com as formas iguais
    private val starts = (shapes.flatMap { listOf(it.y0, it.y1 + 1) } + cards.values.flatMap { c -> moves(c) }).distinct().sorted().toIntArray()

    private fun moves(c: Card2): List<Int> {
        val at = c.names.flatMap { n -> groups.changes(n.third).filter { it in n.first..n.second } + n.first }.distinct().sorted()
        return at.filter { y -> groupOf(c, null, y - 1) != groupOf(c, null, y) }
    }

    private fun groupOf(c: Card2, part: String?, y: Int): Int =
        (if (part != null) groups.byId[part] else c.names.at(y)?.let { groups.of(it, y) })?.index ?: -1

    /** o império de que a forma [s] é parte no ano, pelo número dele em [Groups.all]; -1 = nenhum */
    fun groupOf(s: Shape2, y: Int): Int = cards[s.key]?.let { groupOf(it, s.part, y) } ?: -1

    /** every state by itself (Camadas): the only "inside" lines are those between the parts of one state */
    @Volatile var apart = false
    /** [groupOf] for the lines: with [apart], a state cut in parts is a group of its own */
    fun lineGroups(shapes: List<Shape2>, year: Int, apart: Boolean): IntArray {
        if (!apart) return IntArray(shapes.size) { groupOf(shapes[it], year) }
        val cut = shapes.filter { it.part != null }.map { it.key }.distinct()
        return IntArray(shapes.size) { cut.indexOf(shapes[it].key) }
    }
    /** the key of the meshes of year [y]: the lines also depend on [apart] */
    fun meshKey(y: Int): Int = stretch(y) * 2 + if (apart) 1 else 0

    /** o mesmo número para os anos vizinhos em que as formas são as mesmas */
    fun stretch(y: Int): Int = starts.binarySearch(y).let { if (it >= 0) it else -it - 2 }

    /** até [n] anos dos próximos trechos de formas depois do de [y], para frente ([dir] > 0) ou para trás */
    fun nextStretches(y: Int, dir: Int, n: Int): List<Int> {
        val i = stretch(y)
        return (1..n).mapNotNull { k -> if (dir > 0) starts.getOrNull(i + k) else starts.getOrNull(i - k + 1)?.minus(1) }.filter { it in years }
    }

    /** o que fica dentro do império [group] nos territórios que ele tem só em parte: ver [Pieces2.addArea] */
    fun partsArea(group: Group, y: Int): DoubleArray {
        val out = DoubleArray(4)
        for (s in shapesAt(y)) if (s.part == group.id && cards[s.key]?.names?.at(y)?.let { group.hasPart(it, y) } == true) for (p in s.pieces) s.pool.addArea(p, out)
        return out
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
    private const val MAGIC = "PDM4"
    /** tipo de linha no arquivo: 1 = firme, 2 = incerta */
    private const val LOOSE = 2

    /** null quando os assets não existem (formato atual) */
    fun load(context: Context, groups: Groups): Map2? {
        val stream = try {
            context.assets.open(SHAPES)
        } catch (e: FileNotFoundException) {
            return null
        }
        val (shapes, lines) = stream.use { read(it) }
        val o = JSONObject(context.assets.open(CARDS).bufferedReader().use { it.readText() })
        val u = o.getJSONObject("u")
        // só o último trecho é mapa refeito do mundo inteiro; o que vem antes dele é o piloto, que não vale aqui:
        // nesses anos o app mostra o mapa de sempre
        val w = o.getJSONArray("trechos")
        val done = w.getJSONArray(w.length() - 1).let { it.getInt(0)..it.getInt(1) }
        val cards = LinkedHashMap<String, Card2>()
        for (k in u.keys()) cards[k] = card(k, cards.size, u.getJSONObject(k), done.first)
        val v = o.getJSONObject("v")
        return Map2(shapes.filter { it.y1 >= done.first }, lines, cards, done, v.keys().asSequence().associateWith { places(v.getJSONArray(it)) }, listOf(done), groups)
    }

    private fun spans(a: JSONArray?): Spans = if (a == null) emptyList() else List(a.length()) { i -> a.getJSONArray(i).let { Triple(it.getInt(0), it.getInt(1), it.getString(2)) } }

    private fun places(a: JSONArray) = List(a.length()) { i ->
        a.getJSONArray(i).let { Card2.Place(it.getInt(0), it.getInt(1), it.getInt(2) / 100.0, it.getInt(3) / 100.0, it.getDouble(4)) }
    }

    /** a ficha sem o que é anterior a [first] */
    private fun card(key: String, index: Int, o: JSONObject, first: Int): Card2 {
        fun cut(a: JSONArray?) = spans(a).filter { it.second >= first }.map { Triple(maxOf(it.first, first), it.second, it.third) }
        val at = places(o.getJSONArray("p")).filter { it.y1 >= first }.map { Card2.Place(maxOf(it.y0, first), it.y1, it.lon, it.lat, it.sr) }
        return Card2(key, index, at, cut(o.getJSONArray("n")), cut(o.optJSONArray("f")), cut(o.optJSONArray("o")),
            listOf("r", "t", "l", "c", "lp").associateWith { cut(o.optJSONArray(it)) })
    }

    /**
     * Os campos vêm em blocos: todos os bytes baixos de um campo, depois todos os altos (assim o APK comprime bem). Lidos um a um
     * direto do asset: o arquivo inteiro (dezenas de MB) nunca fica na memória ao lado do que sai dele.
     */
    private class Planes(private val s: InputStream) {
        fun bytes(n: Int): ByteArray {
            val a = ByteArray(n)
            var at = 0
            while (at < n) {
                val got = s.read(a, at, n - at)
                require(got > 0) { "$SHAPES: arquivo cortado" }
                at += got
            }
            return a
        }
        fun atEnd() = s.read() < 0
        fun shorts(n: Int): ShortArray {
            val lo = bytes(n); val hi = bytes(n)
            return ShortArray(n) { ((lo[it].toInt() and 0xFF) or (hi[it].toInt() shl 8)).toShort() }
        }
        fun u16(n: Int): IntArray = shorts(n).let { s -> IntArray(n) { s[it].toInt() and 0xFFFF } }
        fun u32(n: Int): IntArray { val lo = u16(n); val hi = u16(n); return IntArray(n) { lo[it] or (hi[it] shl 16) } }
        fun word(): Int = java.nio.ByteBuffer.wrap(bytes(4)).order(java.nio.ByteOrder.LITTLE_ENDIAN).int
        /** diferenças de um vértice para o seguinte, em um byte que dá a volta */
        fun steps(n: Int): ByteArray { val a = bytes(n); for (i in 1 until n) a[i] = (a[i] + a[i - 1]).toByte(); return a }
        fun text(): String { val h = bytes(2); return String(bytes((h[0].toInt() and 0xFF) or ((h[1].toInt() and 0xFF) shl 8)), Charsets.UTF_8) }
    }

    private fun starts(counts: IntArray, each: Int): IntArray {
        val out = IntArray(counts.size + 1)
        for (i in counts.indices) out[i + 1] = out[i] + counts[i] * each
        return out
    }

    private fun read(s: InputStream): Pair<List<Shape2>, Lines2> {
        val r = Planes(s)
        require(String(r.bytes(4), Charsets.ISO_8859_1) == MAGIC) { "$SHAPES: cabeçalho inválido" }
        val cell = r.word(); val shift = r.word()
        val nPieces = r.word(); val nVerts = r.word(); val nIdx = r.word(); val nKeys = r.word(); val nShapes = r.word(); val nRefs = r.word()
        val nLines = r.word(); val nPoints = r.word(); val nSpans = r.word()
        val col = r.shorts(nPieces); val row = r.shorts(nPieces)
        val vFrom = starts(r.u16(nPieces), 1); val tFrom = starts(r.u16(nPieces), 3)
        val x = r.steps(nVerts); val y = r.steps(nVerts)
        val pool = Pieces2(cell, shift, col, row, x, y, r.shorts(nIdx), vFrom, tFrom)
        val keys = List(nKeys) { r.text() }
        val y0 = r.shorts(nShapes); val y1 = r.shorts(nShapes); val certainty = r.bytes(nShapes)
        val rgb = List(3) { r.bytes(nShapes) }
        val key = r.u16(nShapes); val from = starts(r.u16(nShapes), 1)
        val refs = r.u32(nRefs)
        var last = 0
        for (i in refs.indices) { last += (refs[i] ushr 1) xor -(refs[i] and 1); refs[i] = last }
        val lCol = r.shorts(nLines); val lRow = r.shorts(nLines); val lKind = r.bytes(nLines)
        val pFrom = starts(r.u16(nLines), 1); val sFrom = starts(IntArray(nLines).also { a -> r.bytes(nLines).forEachIndexed { i, n -> a[i] = n.toInt() and 0xFF } }, 1)
        val lines = Lines2(cell, shift, lCol, lRow, BooleanArray(nLines) { lKind[it].toInt() == LOOSE }, pFrom, sFrom,
            r.steps(nPoints), r.steps(nPoints), r.bytes((nPoints + 7) / 8), r.shorts(nSpans), r.shorts(nSpans))
        require(r.atEnd() && pFrom.last() == nPoints && sFrom.last() == nSpans && from.last() == nRefs && vFrom.last() == nVerts && tFrom.last() == nIdx) { "$SHAPES: tamanho inesperado" }
        // "ficha#grupo": a parte do território que fica dentro do império
        val card = keys.map { it.substringBefore('#') }; val part = keys.map { it.substringAfter('#', "").ifEmpty { null } }
        val shapes = List(nShapes) { i ->
            val color = FloatArray(4) { c -> if (c < 3) (rgb[c][i].toInt() and 0xFF) / 255f else 1f }
            Shape2(y0[i].toInt(), y1[i].toInt(), certainty[i].toInt(), color, card[key[i]], part[key[i]], pool, refs.copyOfRange(from[i], from[i + 1]))
        }
        return shapes to lines
    }
}
