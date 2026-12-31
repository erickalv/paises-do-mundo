package br.erick.paises

import android.content.Context
import org.json.JSONArray
import java.text.Normalizer
import java.util.Locale

/** A country or territory as the game counts it (255 in total). */
class Entity(
    val index: Int,
    val id: String,
    val name: String,
    val aliases: List<String>,
    val c2: String?,
    val region: String,
    val lon: Double,
    val lat: Double,
    val area: Double,
    val dot: Boolean,
    val sr: Double,               // area on the unit sphere (steradians)
    val bounds: DoubleArray?,     // lon0, lat0, lon1, lat1
    val sovereign: String?,       // dependent territories: the country they belong to
) {
    /** Reference to the flag image: "x:<iso2>" for today's flags, "blank" when there is none. */
    val flag: String get() = TODAY_FLAG[id] ?: if (c2 != null) "x:" + c2.lowercase(Locale.ROOT) else "blank"
}

/** Today's flags that differ from flag-icons: Afghanistan under the Taliban (since 2021), Honduras back to navy blue (2026). */
private val TODAY_FLAG = mapOf("AFG" to "h:af21", "HND" to "h:hn26")

/** A political unit of a given year in the History tab, rows of history.json. */
class HistRow(val key: String, val name: String?, val flag: String, val y0: Int, val y1: Int, val members: List<String>, val ll: DoubleArray?, val owner: String?)

class YearUnit(
    val key: String,
    val name: String,
    val flag: String,
    val lon: Double,
    val lat: Double,
    val members: List<String>,
    val historical: Boolean,
    val sr: Double,
    val dot: Boolean,
    val code: Int,
    val owner: String? = null,    // who the unit belongs to (colonies, dependencies, occupied land)
)

/** who a point belonged to from year [y0] on; [openStart]: already there in [y0], the first year of a redrawn stretch, maybe since before */
class Reign(val y0: Int, val name: String, val flag: String, val owner: String?, val openStart: Boolean = false)

/** unitOfPiece: unit code of each piece of today's map (1946–2026).
 *  snap/snapMap: before 1946, which historical map is used and the unit code of each of its units. */
class YearInfo(val unitOfPiece: IntArray, val units: List<YearUnit>, val snap: Int = -1, val snapMap: IntArray? = null)

/** An era of an old map: years [y0]..[y1] drawn with historical map [snap]. Its units are built on demand (GeoData.yearInfo). */
class Era(val y0: Int, val y1: Int, val snap: Int)

/** A unit row of history.json "U", shared by every era that has that unit. */
class URow(val name: String, val flag: String, val lon: Double, val lat: Double, val sr: Double, val owner: String?)

/** Fill shapes of one historical map (hist/f<year>.bin): triangles in lon/lat (1/100 degree), in chunks
 *  that each belong to one unit of the map. Drawn to highlight a tapped unit, and used to find what was tapped. */
class FillMesh(bytes: ByteArray) {
    val nv: Int
    val ni: Int
    val chunkUnit: IntArray
    val chunkVBase: IntArray
    val chunkIBase: IntArray
    val chunkCount: IntArray
    val lonLat: ShortArray
    val idx: ShortArray
    /** minLon, maxLon, minLat, maxLat (1/100 degree) of each chunk */
    private val box: FloatArray

    init {
        val f = Pack.fill(bytes)   // FIL3 (packed) or FIL2
        nv = f.nv; ni = f.ni
        val nc = f.chunks.size / 4
        chunkUnit = IntArray(nc) { f.chunks[it * 4] }; chunkVBase = IntArray(nc) { f.chunks[it * 4 + 1] }
        chunkIBase = IntArray(nc) { f.chunks[it * 4 + 2] }; chunkCount = IntArray(nc) { f.chunks[it * 4 + 3] }
        lonLat = f.lonLat
        idx = f.idx
        // bounds of each chunk, so a lookup skips the chunks far from the point
        box = FloatArray(nc * 4)
        for (c in 0 until nc) {
            var x0 = Float.MAX_VALUE; var x1 = -Float.MAX_VALUE; var y0 = Float.MAX_VALUE; var y1 = -Float.MAX_VALUE
            val vb = chunkVBase[c]
            for (t in chunkIBase[c] until chunkIBase[c] + chunkCount[c]) {
                val v = vb + (idx[t].toInt() and 0xFFFF)
                val x = lonLat[v * 2].toFloat(); val y = lonLat[v * 2 + 1].toFloat()
                if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y
            }
            box[c * 4] = x0; box[c * 4 + 1] = x1; box[c * 4 + 2] = y0; box[c * 4 + 3] = y1
        }
    }

    /** unit of the map at (lon, lat), or -1 */
    fun unitAt(lon: Double, lat: Double): Int {
        val y = (lat * 100).toFloat()
        for (c in chunkUnit.indices) {
            if (y < box[c * 4 + 2] || y > box[c * 4 + 3]) continue
            val x0 = (lon * 100).toFloat()
            if (SHIFTS.none { sh -> x0 + sh >= box[c * 4] && x0 + sh <= box[c * 4 + 1] }) continue
            val vb = chunkVBase[c]
            var t = chunkIBase[c]
            val end = t + chunkCount[c]
            while (t < end) {
                val a = vb + (idx[t].toInt() and 0xFFFF); val b = vb + (idx[t + 1].toInt() and 0xFFFF); val cc = vb + (idx[t + 2].toInt() and 0xFFFF)
                t += 3
                val ay = lonLat[a * 2 + 1].toFloat(); val by = lonLat[b * 2 + 1].toFloat(); val cy = lonLat[cc * 2 + 1].toFloat()
                if (y < minOf(ay, by, cy) || y > maxOf(ay, by, cy)) continue
                val ax = lonLat[a * 2].toFloat(); val bx = lonLat[b * 2].toFloat(); val cx = lonLat[cc * 2].toFloat()
                // longitudes of a triangle may be unwrapped past ±180
                for (sh in SHIFTS) {
                    val x = (lon * 100).toFloat() + sh
                    if (x < minOf(ax, bx, cx) || x > maxOf(ax, bx, cx)) continue
                    val d1 = (bx - ax) * (y - ay) - (by - ay) * (x - ax)
                    val d2 = (cx - bx) * (y - by) - (cy - by) * (x - bx)
                    val d3 = (ax - cx) * (y - cy) - (ay - cy) * (x - cx)
                    if ((d1 >= 0 && d2 >= 0 && d3 >= 0) || (d1 <= 0 && d2 <= 0 && d3 <= 0)) return chunkUnit[c]
                }
            }
        }
        return -1
    }

    private companion object { val SHIFTS = floatArrayOf(0f, 36000f, -36000f) }
}

val REGIONS = listOf(
    "eu" to "Europa", "as" to "Ásia", "af" to "África", "oc" to "Oceania",
    "na" to "América do Norte", "sa" to "América do Sul", "an" to "Antártida", "sm" to "Sete Mares",
)

/** Islands of the open ocean, played as their own region ("Sete Mares") instead of their continent. */
// ---------------------------------------------------------------- levels of the game
/** states that are not UN members: the two UN observers, and three recognised by only part of the members */
private val OTHER_STATES = setOf("VAT", "PSE", "TWN", "UNK", "ESH")
/** places with no permanent population: they only come at the last level */
private val UNINHABITED = setOf("ATA", "ATF", "BVT", "HMD", "SGS", "IOT", "UMI", "CLP", "BJN", "BIR", "SCB")
/** dependencies and territories with people living there; what is in none of these lists is one of the 193 UN members */
private val DEPENDENCIES = setOf(
    "ABW", "AIA", "ALA", "ASM", "BLM", "SHN", "BMU", "BES", "CCK", "COK", "CUW", "CXR", "CYM", "FLK", "FRO", "GGY", "GIB", "GLP",
    "GRL", "GUF", "GUM", "HKG", "IMN", "JEY", "MAC", "MAF", "MNP", "MSR", "MTQ", "MYT", "NCL", "NFK", "NIU", "PCN", "PRI", "PYF",
    "REU", "SJM", "SPM", "SXM", "TCA", "TKL", "VGB", "VIR", "WLF", "AKR",
)

/** a level of the game: it has every place of the levels before it */
class Level(val name: String, val about: String)

val LEVELS = listOf(
    Level("ONU", "Os países membros da ONU"),
    Level("Estados", "Mais Vaticano, Palestina, Taiwan, Kosovo e Saara Ocidental"),
    Level("Habitados", "Mais territórios e dependências com população"),
    Level("Tudo", "Mais lugares sem população permanente"),
)

/** the first level that has this place */
fun levelOf(id: String): Int = when (id) {
    in OTHER_STATES -> 1
    in DEPENDENCIES -> 2
    in UNINHABITED -> 3
    else -> 0
}

private val SEVEN_SEAS = setOf("MDV", "MUS", "BVT", "SGS", "ATF", "SHN", "SYC", "CLP", "HMD", "IOT")

object Names {
    private val marks = Regex("\\p{Mn}+")
    private val nonAlnum = Regex("[^a-z0-9]")
    private val article = Regex("^(as |os |a |o )")
    private val prefix = Regex("^(ilhas? (de |do |da |dos |das )?|republica (de |do |da |dos |das )?|reino (de |do |da )?|estado (de |do |da )?)")
    private fun fold(s: String) = Normalizer.normalize(s, Normalizer.Form.NFD).replace(marks, "").lowercase(Locale.ROOT)
    fun norm(s: String) = fold(s).replace(nonAlnum, "")
    fun strip(s: String) = norm(fold(s).trim().replace(article, "").replace(prefix, ""))
}

fun ownerOf(id: String) = if (id.contains('~')) id.substringBefore('~') else id

class GeoData(ctx: Context) {
    private val appCtx: Context = ctx.applicationContext
    /** capital of each place asked in "Capitais" (assets/capitals.json, tools/gen-capitals.py) */
    val capitals: Map<String, String> by lazy {
        val o = org.json.JSONObject(appCtx.assets.open("capitals.json").bufferedReader().use { it.readText() })
        o.keys().asSequence().associateWith { o.getString(it) }
    }
    val entities: List<Entity>
    val byId: Map<String, Entity>
    val pieceIds: List<String>
    /** entity index of each piece, or -1 for pieces that are not a country (e.g. Dhekelia) */
    val pieceOwner: IntArray
    val hist: List<HistRow>
    /** first year of the History ruler (negative = BC: −500 is 500 BC); before [yearlyFrom] the ruler has one stop per old map */
    val histFrom: Int
    /** first year the ruler shows after the old maps (from here on the map is the one reviewed year by year) */
    val yearlyFrom: Int
    /** stretches of the ruler with a step longer than a year, as [first year, last year, step] (history.json "steps"):
     *  each stop stands for its whole step (e.g. −1100 = 1100–1091 BC) */
    val rulerSteps: List<IntArray>
    val histTo: Int
    val modernFrom: Int
    val snapYears: IntArray
    val eras: List<Era>
    /** rows of history.json "U" */
    private val uRows: Array<URow>
    /** per era: the full row list (first era of a snapshot and every CHECKPOINT eras), else the changes from era [eraPrev] */
    private val eraG: Array<IntArray?>
    private val eraGd: Array<IntArray?>
    private val eraPrev: IntArray
    /** leaders.json: per unit name, as [year0, year1, text] on 31 Dec: the effective leader ("l") and title ("c"), the form of state ("t"),
     *  the system of government ("g") and, where it is a different person, the head of state ("h") and title ("hc") */
    private val yearTexts: Map<String, Map<String, List<Triple<Int, Int, String>>>> by lazy {
        val j = org.json.JSONObject(appCtx.assets.open("leaders.json").bufferedReader().readText())
        fun read(o: org.json.JSONObject): Map<String, List<Triple<Int, Int, String>>> {
            val m = HashMap<String, List<Triple<Int, Int, String>>>()
            for (k in o.keys()) {
                val a = o.getJSONArray(k)
                m[k] = List(a.length()) { i -> a.getJSONArray(i).let { Triple(it.getInt(0), it.getInt(1), it.getString(2)) } }
            }
            return m
        }
        val m = j.keys().asSequence().associateWith { read(j.getJSONObject(it)) }
        val n = map2 ?: return@lazy m
        m.mapValues { (k, v) -> if (k in listOf("t", "l", "c", "lp")) withNew(v, k, n) else v }
    }

    /** impérios e os Estados de dentro deles, uniões e vassalagens, por nome e ano */
    val allGroups: Groups by lazy {
        runCatching { Groups.read(appCtx.assets.open("grupos.json").bufferedReader().use { it.readText() }) }
            .onFailure { android.util.Log.e("Groups", "grupos não lidos", it) }.getOrDefault(Groups.NONE)
    }
    /** Camadas, "Agrupar impérios" switched off: every state by itself (the shapes of the new map are still read with all groups) */
    @Volatile private var separate = false
    val groups: Groups get() = if (separate) Groups.NONE else allGroups
    fun separateStates(on: Boolean) {
        separate = on
    }

    private val grouped = android.util.LruCache<Int, Map<Group, List<YearUnit>>>(8)

    /** os impérios do ano com os territórios deles que o mapa mostra; só os que têm dois ou mais (um sozinho já é um território só) */
    fun empiresOn(y: Int): Map<Group, List<YearUnit>> = if (separate) emptyMap() else allEmpiresOn(y)
    /** [empiresOn] whatever the switch of Camadas says: the "Categorias" sheet classifies the same either way */
    fun allEmpiresOn(y: Int): Map<Group, List<YearUnit>> = grouped.get(y) ?: run {
        val m = LinkedHashMap<Group, ArrayList<YearUnit>>()
        for (u in unitsOn(y)) {
            allGroups.of(u.name, y)?.let { m.getOrPut(it) { ArrayList() } += u }
            for (g in allGroups.partly(u.name, y)) m.getOrPut(g) { ArrayList() } += u
        }
        m.filter { (g, us) -> us.size > 1 && us.any { g.has(it.name, y) } }.also { grouped.put(y, it) }
    }

    // ---------- formato novo ----------
    /** só o mapa atual, para medir a diferença no mesmo app (teste): vale se mudar antes do primeiro uso */
    @Volatile var without2 = false
    /** o mapa no formato novo; null quando o APK não o traz */
    val map2: Map2? by lazy { if (without2) null else runCatching { Shapes2.load(appCtx, allGroups) }.onFailure { android.util.Log.e("Shapes2", "formato novo não lido", it) }.getOrNull() }

    /** [old] mais os textos [key] das fichas do formato novo, só nos anos em que o nome ainda não tem nenhum */
    private fun withNew(old: Map<String, List<Triple<Int, Int, String>>>, key: String, n: Map2): Map<String, List<Triple<Int, Int, String>>> {
        val out = HashMap(old)
        for (c in n.cards.values) for ((a, b, name) in c.names) for ((y0, y1, text) in c.texts[key].orEmpty()) {
            val have = out[name].orEmpty()
            val add = ArrayList<Triple<Int, Int, String>>()
            for (y in maxOf(a, y0)..minOf(b, y1)) {
                if (have.any { y >= it.first && y <= it.second }) continue
                val last = add.lastOrNull()
                if (last != null && last.second == y - 1) add[add.lastIndex] = Triple(last.first, y, text) else add += Triple(y, y, text)
            }
            // trechos seguidos com o mesmo texto viram um só: partido, o cartão mostraria um mandato mais curto
            if (add.isNotEmpty()) out[name] = (have + add).sortedBy { it.first }.fold(ArrayList()) { all, t ->
                val last = all.lastOrNull()
                if (last != null && last.second + 1 == t.first && last.third == t.third) all[all.lastIndex] = Triple(last.first, t.second, t.third) else all += t
                all
            }
        }
        return out
    }

    private val mixed = android.util.LruCache<Int, List<YearUnit>>(8)

    /** Os territórios com nome no ano: os do formato novo e os do mapa atual cujo nome cai onde nenhuma forma nova cobre o chão. */
    fun unitsOn(y: Int): List<YearUnit> {
        val old = yearInfo(y).units.filter { it.name.isNotEmpty() }
        val n = map2?.takeIf { y in it.years } ?: return old
        return mixed.get(y) ?: run {
            // um Estado que está uma parte em cada formato tem o nome só na maior
            val outside = old.mapNotNull { n.visible(it, y) }
            val new = n.units(y).distinctBy { it.name }.associateBy { it.name }
            val big = outside.filter { val u = new[it.name]; u != null && it.sr >= u.sr }.mapTo(HashSet()) { it.name }
            (outside.filter { it.name !in new || it.name in big } + new.values.filter { it.name !in big }).also { mixed.put(y, it) }
        }
    }
    private fun textOf(key: String, name: String, y: Int): String? = yearTexts[key]?.get(name)?.firstOrNull { y >= it.first && y <= it.second }?.third
    fun leaderOf(name: String, y: Int): String? = textOf("l", name, y)
    /** every [year0, year1, leader] of a unit, in order ("l" = effective leader, "h" = head of state when someone else) */
    fun leaderSpans(name: String, key: String = "l"): List<Triple<Int, Int, String>> = yearTexts[key]?.get(name) ?: emptyList()
    /** portrait and article of the effective leader ("lp") or of the head of state ("hp"): "Commons file|en:Title", either part may be empty */
    fun leaderPhoto(key: String, name: String, y: Int): Pair<String?, String?> {
        val t = textOf(key, name, y) ?: return null to null
        val (f, w) = t.split('|', limit = 2).let { it[0] to it.getOrElse(1) { "" } }
        return f.ifEmpty { null } to w.ifEmpty { null }
    }
    fun kindOf(name: String, y: Int): String? = textOf("t", name, y)
    /** sistema de governo (democracia presidencialista, monarquia parlamentarista...) */
    fun systemOf(name: String, y: Int): String? = textOf("g", name, y)
    /** cargo do líder (rei, presidente, primeiro-ministro...) */
    fun titleOf(name: String, y: Int): String? = textOf("c", name, y)
    /** chefe de Estado, quando não é o líder de fato (rei numa monarquia parlamentarista, presidente num regime parlamentarista...) */
    fun headOf(name: String, y: Int): String? = textOf("h", name, y)
    fun headTitleOf(name: String, y: Int): String? = textOf("hc", name, y)
    /** every text that a key of leaders.json takes (all the forms of state, all the systems of government...) */
    fun valuesOf(key: String): Set<String> = yearTexts[key]?.values?.flatMap { l -> l.map { it.third } }?.toSortedSet() ?: emptySet()

    /** religion.json: per unit name, [year0, year1, religion] on 31 Dec: the religion of the state (official, or of the ruler, or of most
     *  of the people where the state has none) and, in colonies and provinces, of most of the people; years not checked are left out */
    private val religion: Map<String, List<Triple<Int, Int, String>>> by lazy {
        try {
            val o = org.json.JSONObject(appCtx.assets.open("religion.json").bufferedReader().readText())
            val m = HashMap<String, List<Triple<Int, Int, String>>>()
            for (k in o.keys()) {
                val a = o.getJSONArray(k)
                m[k] = List(a.length()) { i -> a.getJSONArray(i).let { Triple(it.getInt(0), it.getInt(1), it.getString(2)) } }
            }
            map2?.let { withNew(m, "r", it) } ?: m
        } catch (_: Exception) { emptyMap() }
    }
    fun religionOf(name: String, y: Int): String? = religion[name]?.firstOrNull { y >= it.first && y <= it.second }?.third
    fun religionValues(): Set<String> = religion.values.flatMap { l -> l.map { it.third } }.toSortedSet()

    /** Search list of the History tab: every territory the map ever names, with the years it appears. */
    class Territory(val name: String, val flag: String, val years: List<IntRange>) {
        val norm = normSearch(name)
    }
    val territories: List<Territory> by lazy {
        val yrs = LinkedHashMap<String, ArrayList<IntRange>>()
        val flags = HashMap<String, String>()
        fun add(name: String, flag: String, r: IntRange) {
            if (name.isEmpty() || r.isEmpty()) return
            yrs.getOrPut(name) { ArrayList() } += r
            if (flag != "blank" || name !in flags) flags[name] = flag
        }
        // rows of each era, walking the changes in order (no era is kept in memory)
        val cur = HashMap<Int, IntArray>()
        val stamp = IntArray(uRows.size) { -1 }
        for ((k, e) in eras.withIndex()) {
            val g = eraG[k]?.copyOf() ?: cur.getValue(e.snap).also { a -> val d = eraGd[k]!!; var j = 0; while (j + 1 < d.size) { a[d[j]] = d[j + 1]; j += 2 } }
            cur[e.snap] = g
            val r = maxOf(e.y0, histFrom)..minOf(e.y1, modernFrom - 1, histTo)
            val starts = listOf(r.first) + map2?.cuts.orEmpty().filter { it > r.first && it <= r.last }
            for (row in g) if (stamp[row] != k) {
                stamp[row] = k
                val u = uRows[row]
                // o que as formas novas cobrem não aparece mais no mapa
                val seen = map2?.visibleAt(u.name, u.lon, u.lat)
                for ((i, a) in starts.withIndex()) if (seen?.invoke(a) != false) add(u.name, u.flag, a..(starts.getOrNull(i + 1)?.minus(1) ?: r.last))
            }
        }
        for (h in hist) h.name?.let { add(it, h.flag, maxOf(h.y0, modernFrom)..minOf(h.y1, histTo)) }
        // countries of today's map: present in the modern years unless a historical row covers them
        for (e in entities) add(e.name, e.flag, maxOf(modernFrom, histFrom)..histTo)
        map2?.let { n -> for (c in n.cards.values) for ((a, b, name) in c.names) for (r in c.years) add(name, c.flags.firstOrNull()?.third ?: "blank", maxOf(a, r.first)..minOf(b, r.last)) }
        yrs.map { (n, l) ->
            val m = ArrayList<IntRange>()
            for (r in l.sortedBy { it.first }) {
                val last = m.lastOrNull()
                if (last != null && r.first <= last.last + 1) m[m.size - 1] = last.first..maxOf(last.last, r.last) else m += r
            }
            Territory(n, flags[n] ?: "blank", m)
        }.sortedBy { it.norm }
    }
    /** An empire in the search list: one item that opens to show its states. [years] also has the ones in which the map names it alone. */
    class Empire(val group: Group, val flag: String, val years: List<IntRange>, val states: List<Territory>) { val norm = normSearch(group.name) }
    val empires: List<Empire> by lazy {
        val inside = territories.mapNotNull { t -> allGroups.home(t.name, t.years)?.let { it to t } }.groupBy({ it.first }, { it.second })
        val named = territories.associateBy { it.name }
        inside.filter { (g, l) -> l.any { it.name != g.name } }.map { (g, l) ->
            val own = named[g.name]
            val flag = own?.flag ?: l.firstOrNull { it.name in g.main && it.flag != "blank" }?.flag ?: "blank"
            Empire(g, flag, Group.joined(g.years + own?.years.orEmpty()), l.filter { it.name != g.name })
        }.sortedBy { it.norm }
    }
    /** the empire that has each territory of the list inside it */
    val empireOfTerritory: Map<String, Empire> by lazy { empires.flatMap { e -> e.states.map { it.name to e } }.toMap() }

    /** what the History tab needs to show up: the new map and the names of the last year; call it off the main thread */
    fun warmMap() = warm({ map2 }, { unitsOn(histTo) })
    /** the rest (leaders, forms of government, religion, search list), read after the tab can open; off the main thread too */
    fun warmLists() = warm({ leaderOf("", 0) }, { religionValues() }, { territories }, { empireOfTerritory })
    // each step by itself: one that fails does not leave the others to be read later by the screen
    private fun warm(vararg steps: () -> Unit) {
        for (step in steps) try { step() } catch (e: Exception) { android.util.Log.e("Paises", "dados da História", e) }
    }

    private val lookup = HashMap<String, String>()
    private val lookupStripped = HashMap<String, String>()

    init {
        val ej = JSONArray(ctx.assets.open("entities.json").bufferedReader().readText())
        val list = ArrayList<Entity>()
        for (i in 0 until ej.length()) {
            val o = ej.getJSONObject(i)
            val al = o.getJSONArray("a")
            val ll = o.getJSONArray("ll")
            val b = o.optJSONArray("b")
            list += Entity(
                index = i,
                id = o.getString("id"),
                name = o.getString("n"),
                aliases = List(al.length()) { al.getString(it) },
                c2 = if (o.isNull("c2")) null else o.getString("c2"),
                region = if (o.getString("id") in SEVEN_SEAS) "sm" else o.getString("r"),
                lon = ll.getDouble(0), lat = ll.getDouble(1),
                area = o.optDouble("area", 0.0).let { if (it.isNaN()) 0.0 else it },
                dot = o.optInt("dot", 0) == 1,
                sr = o.optDouble("sr", 0.0),
                bounds = b?.let { DoubleArray(4) { k -> it.getDouble(k) } },
                sovereign = if (o.isNull("o")) null else o.optString("o", "").ifEmpty { null },
            )
        }
        entities = list
        byId = list.associateBy { it.id }
        for (e in list) for (a in listOf(e.name) + e.aliases) {
            val k = Names.norm(a)
            if (k.isNotEmpty()) lookup.putIfAbsent(k, e.id)
            val s = Names.strip(a)
            if (s.length > 2) lookupStripped.putIfAbsent(s, e.id)
        }

        val pj = JSONArray(ctx.assets.open("pieces.json").bufferedReader().readText())
        pieceIds = List(pj.length()) { pj.getJSONArray(it).getString(0) }
        pieceOwner = IntArray(pj.length()) { k ->
            val row = pj.getJSONArray(k)
            if (row.isNull(1)) -1 else byId[row.getString(1)]?.index ?: -1
        }

        val hj = org.json.JSONObject(ctx.assets.open("history.json").bufferedReader().readText())
        histFrom = hj.getInt("from"); yearlyFrom = hj.optInt("open", histFrom); histTo = hj.getInt("to"); modernFrom = hj.getInt("modernFrom")
        rulerSteps = hj.optJSONArray("steps")?.let { a -> List(a.length()) { k -> a.getJSONArray(k).let { intArrayOf(it.getInt(0), it.getInt(1), it.getInt(2)) } } }.orEmpty()
        val sj = hj.getJSONArray("snaps")
        snapYears = IntArray(sj.length()) { sj.getJSONObject(it).getInt("y") }
        // compact eras (tools/hist-compact.mjs): unit rows in the table "U"; each era gives the row of every unit of its
        // snapshot map, in full ("g") or as [index, row, ...] changes ("gd") from the previous era of the same snapshot.
        // Only the changes are kept, with a full copy every CHECKPOINT eras of a snapshot; an era is rebuilt when shown.
        val uTable = hj.getJSONArray("U")
        uRows = Array(uTable.length()) { i ->
            val u = uTable.getJSONArray(i)
            URow(if (u.isNull(0)) "" else u.getString(0), u.getString(1), u.getDouble(2), u.getDouble(3), u.getDouble(4),
                if (u.length() > 5 && !u.isNull(5)) u.getString(5) else null)
        }
        val ej2 = hj.getJSONArray("eras")
        val n = ej2.length()
        eraG = arrayOfNulls(n); eraGd = arrayOfNulls(n); eraPrev = IntArray(n) { -1 }
        val cur = HashMap<Int, IntArray>(); val lastK = HashMap<Int, Int>(); val since = HashMap<Int, Int>()
        val oldM = HashMap<Int, IntArray>()
        eras = List(n) { k ->
            val o = ej2.getJSONObject(k)
            val s = o.getInt("s")
            if (o.has("u")) {
                // older form ("u" = rows of the era's units, "m"/"md" = unit of every map unit), still written by a stale script
                val us = o.getJSONArray("u")
                val m: IntArray = if (o.has("md")) {
                    val md = o.getJSONArray("md"); val x = oldM.getValue(s).copyOf()
                    var j = 0
                    while (j + 1 < md.length()) { x[md.getInt(j)] = md.getInt(j + 1); j += 2 }
                    x
                } else { val mp = o.getJSONArray("m"); IntArray(mp.length()) { mp.getInt(it) } }
                oldM[s] = m
                val g = IntArray(m.size) { us.getInt(m[it]) }
                eraG[k] = g; cur[s] = g.copyOf(); since[s] = 0
            } else if (o.has("g")) {
                val a = o.getJSONArray("g"); val g = IntArray(a.length()) { a.getInt(it) }
                eraG[k] = g; cur[s] = g.copyOf(); since[s] = 0
            } else {
                val a = o.getJSONArray("gd"); val d = IntArray(a.length()) { a.getInt(it) }
                eraGd[k] = d; eraPrev[k] = lastK.getValue(s)
                val g = cur.getValue(s)
                var j = 0
                while (j + 1 < d.size) { g[d[j]] = d[j + 1]; j += 2 }
                val c = since.getValue(s) + 1
                if (c >= CHECKPOINT) { eraG[k] = g.copyOf(); since[s] = 0 } else since[s] = c
            }
            lastK[s] = k
            Era(o.getInt("y0"), o.getInt("y1"), s)
        }
        val units = hj.getJSONArray("units")
        hist = List(units.length()) { k ->
            val u = units.getJSONArray(k)
            val m = u.getJSONArray(5)
            HistRow(
                key = u.getString(0),
                name = if (u.isNull(1)) null else u.getString(1),
                flag = u.getString(2), y0 = u.getInt(3), y1 = u.getInt(4),
                members = List(m.length()) { m.getString(it) },
                ll = if (u.length() > 6) u.getJSONArray(6).let { doubleArrayOf(it.getDouble(0), it.getDouble(1)) } else null,
                owner = if (u.length() > 7 && !u.isNull(7)) u.getString(7) else null,
            )
        }
    }

    fun resolve(text: String): Entity? {
        val k = Names.norm(text)
        if (k.isEmpty()) return null
        lookup[k]?.let { return byId[it] }
        lookupStripped[Names.strip(text)]?.let { return byId[it] }
        return null
    }

    /** first piece index of each entity (used for the colour of its dot) */
    val firstPieceOf: IntArray by lazy {
        val a = IntArray(entities.size) { -1 }
        for (p in pieceOwner.indices) { val o = pieceOwner[p]; if (o >= 0 && a[o] < 0) a[o] = p }
        a
    }

    private val fills = object : android.util.LruCache<Int, FillMesh>(8) {
        override fun create(key: Int): FillMesh = FillMesh(appCtx.assets.open("hist/f${snapYears[key]}.bin").use { it.readBytes() })
    }
    /** fill shapes of historical map number [snap] (loaded on first use) */
    fun fill(snap: Int): FillMesh = synchronized(fills) { fills.get(snap) }

    /** row of "U" of every unit of the snapshot map of era [k] */
    private fun eraRows(k: Int): IntArray {
        eraG[k]?.let { return it }
        val chain = ArrayList<Int>()
        var b = k
        while (eraG[b] == null) { chain += b; b = eraPrev[b] }
        val g = eraG[b]!!.copyOf()
        for (i in chain.indices.reversed()) { val d = eraGd[chain[i]]!!; var j = 0; while (j + 1 < d.size) { g[d[j]] = d[j + 1]; j += 2 } }
        return g
    }

    /** units of era [k], numbered in order of first use on its map */
    private fun eraInfo(k: Int): YearInfo {
        val g = eraRows(k)
        val code = HashMap<Int, Int>()
        val units = ArrayList<YearUnit>()
        val map = IntArray(g.size) { i ->
            val r = g[i]
            code.getOrPut(r) {
                val u = uRows[r]
                units += YearUnit(key = "u$r", name = u.name, flag = u.flag, lon = u.lon, lat = u.lat, members = emptyList(), historical = true,
                    sr = u.sr, dot = false, code = units.size, owner = u.owner)
                units.size - 1
            }
        }
        return YearInfo(IntArray(0), units, eras[k].snap, map)
    }

    /** recent years only: walking the whole ruler must not keep every era in memory */
    private val yearCache = object : android.util.LruCache<Int, YearInfo>(48) {
        override fun create(key: Int): YearInfo = buildYear(key)
    }

    /** era k is cached under −1 − k, the years of today's map under the year */
    fun yearInfo(y: Int): YearInfo = synchronized(yearCache) {
        yearCache.get(if (y < modernFrom) -1 - eras.indexOfFirst { y >= it.y0 && y <= it.y1 }.also { require(it >= 0) { "no era for $y" } } else y)
    }

    private fun buildYear(key: Int): YearInfo {
        if (key < 0) return eraInfo(-1 - key)
        val y = key
        val unitKeyOf = HashMap<String, String>()
        val rows = LinkedHashMap<String, Triple<HistRow?, Entity?, List<String>>>()
        for (h in hist) {
            if (y < h.y0 || y > h.y1) continue
            rows[h.key] = Triple(h, null, h.members)
            for (m in h.members) unitKeyOf[m] = h.key
        }
        for (e in entities) {
            if (unitKeyOf.containsKey(e.id)) continue
            unitKeyOf[e.id] = e.id
            rows[e.id] = Triple(null, e, listOf(e.id))
        }
        val keys = rows.keys.toList()
        val codeOf = HashMap<String, Int>()
        keys.forEachIndexed { i, k -> codeOf[k] = i }
        val units = keys.map { k ->
            val (h, e, members) = rows.getValue(k)
            val ms = members.map { byId.getValue(ownerOf(it)) }
            val big = ms.maxByOrNull { it.area }!!
            YearUnit(
                key = k,
                name = h?.name ?: e?.name ?: byId.getValue(ownerOf(members[0])).name,
                flag = h?.flag ?: e!!.flag,
                lon = h?.ll?.get(0) ?: big.lon,
                lat = h?.ll?.get(1) ?: big.lat,
                members = members,
                historical = h != null,
                sr = ms.sumOf { it.sr },
                dot = ms.size == 1 && ms[0].dot,
                code = codeOf.getValue(k),
                owner = if (h != null) h.owner else e?.sovereign,
            )
        }
        val unitOfPiece = IntArray(pieceIds.size) { p ->
            val id = pieceIds[p]
            val owner = pieceOwner[p]
            when {
                owner < 0 -> 100000 + p
                unitKeyOf.containsKey(id) -> codeOf.getValue(unitKeyOf.getValue(id))
                else -> codeOf.getValue(unitKeyOf.getValue(entities[owner].id))
            }
        }
        return YearInfo(unitOfPiece, units)
    }

    /** "Quem governou aqui": the names a point has had along the whole ruler; consecutive years with one name are one entry.
     *  Walks the eras itself (building the units of every year would be too slow); call it off the main thread. */
    fun timeline(lon: Double, lat: Double, piece: Int): List<Reign> {
        val out = ArrayList<Reign>()
        var last = ""
        // [n2]: unidade do formato novo. Nos anos de hoje a nota entre parênteses é quem governa ("Iêmen (governo houthi de Saná)"): fica
        fun add(y: Int, name: String, flag: String, owner: String?, n2: Boolean = false) {
            val base = if (n2 && y >= modernFrom) name else name.substringBefore(" (").trim()
            if (base != last) {
                if (base.isNotEmpty()) out += Reign(y, base, flag, owner, openStart = n2 && y in map2!!.openStarts)
                // a gap is shown as such, so the name before it does not seem to last until the next one
                else if (out.isNotEmpty()) out += Reign(y, "Sem informação", "blank", null)
            }
            last = base
        }
        val unitAt = HashMap<Int, Int>()
        val cur = HashMap<Int, IntArray>()
        for ((k, e) in eras.withIndex()) {
            val g = eraG[k]?.copyOf() ?: cur.getValue(e.snap).also { a -> val d = eraGd[k]!!; var j = 0; while (j + 1 < d.size) { a[d[j]] = d[j + 1]; j += 2 } }
            cur[e.snap] = g
            val y = maxOf(e.y0, histFrom)
            val end = minOf(e.y1, modernFrom - 1, histTo)
            if (y > end) continue
            val su = unitAt.getOrPut(e.snap) { fill(e.snap).unitAt(lon, lat) }
            val row = g.getOrNull(su)
            val seen = row?.let { uRows[it] }?.let { map2?.visibleAt(it.name, it.lon, it.lat) }
            // no formato novo as formas mudam também dentro do trecho de um mapa atual
            for (yy in listOf(y) + map2?.cuts.orEmpty().filter { it > y && it <= end }) {
                val n = map2
                val covered = n != null && (su < 0 || seen?.invoke(yy) != true)
                val u = n?.unitAt(lon, lat, yy) ?: if (covered) n?.unitNear(lon, lat, yy, if (su < 0) Map2.SEA else Map2.STRIP) else null
                if (u != null) add(yy, u.name, u.flag, u.owner, n2 = true)
                else if (row == null) add(yy, "", "blank", null) else uRows[row].let { add(yy, it.name, it.flag, it.owner) }
            }
        }
        // um toque numa forma nova na beira do mar não tem peça embaixo: os anos de hoje valem do mesmo jeito
        val modern = maxOf(modernFrom, histFrom)..histTo
        if (piece >= 0 || map2?.let { n -> modern.any { n.unitNear(lon, lat, it, Map2.EDGE) != null } } == true) for (y in modern) {
            val info = yearInfo(y)
            val n = map2?.let { it.unitAt(lon, lat, y) ?: it.unitNear(lon, lat, y, Map2.EDGE) }
            val u = n ?: info.units.getOrNull(info.unitOfPiece.getOrElse(piece) { -1 })
            add(y, u?.name.orEmpty(), u?.flag ?: "blank", u?.owner, n2 = n != null)
        }
        return out
    }

    private companion object { const val CHECKPOINT = 24 }
}

/** a year as people write it: −500 → "500 a.C.", −123000 → "123.000 a.C." */
fun yearLabel(y: Int): String {
    val a = if (y == 0) 1 else kotlin.math.abs(y)  // não há ano 0: o fim em "0" (−1 + 1) é o ano 1
    val n = if (a >= 10000) "%,d".format(java.util.Locale("pt", "BR"), a) else "$a"
    return if (y < 0) "$n a.C." else n
}

/** lower case, no accents: "São Tomé" → "sao tome" */
fun normSearch(s: String): String =
    java.text.Normalizer.normalize(s, java.text.Normalizer.Form.NFD).replace(Regex("\\p{Mn}+"), "").lowercase()
