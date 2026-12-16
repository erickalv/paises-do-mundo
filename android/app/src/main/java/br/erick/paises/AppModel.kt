package br.erick.paises

import android.content.SharedPreferences
import android.os.SystemClock
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateListOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import org.json.JSONArray
import org.json.JSONObject
import kotlin.math.hypot

enum class Mode { START, GAME, HISTORY }
enum class ToastKind { OK, WARN, ERR }
class ToastMsg(val text: String, val kind: ToastKind, val id: Long = SystemClock.elapsedRealtime())
sealed class DialogKind {
    data object ConfirmQuit : DialogKind()
    data class Finished(val total: Int, val timeMs: Long?) : DialogKind()
}

private const val LAND = 0xFFE4DED0.toInt()
private const val DIM = 0xFF6E6C66.toInt()
private const val FOUND = 0xFFE6C66E.toInt()
/** softer yellow: colonies, dependencies and occupied land of a selected country (History tab) */
private const val SUB = 0xFFE8D8A6.toInt()
private const val UNKNOWN = "Sem informação neste mapa"
/** filter by category (History tab): the territories outside every chosen category */
private const val LO = 0xFF9C988E.toInt()
/** colours of the chosen categories (several at once), no yellow, which marks the tapped territory; same as CAT_COLORS in MainActivity */
val CAT_COLORS = intArrayOf(
    0xFF5FA8A0.toInt(), 0xFFD9765F.toInt(), 0xFF5B8FD6.toInt(), 0xFF9B7BD1.toInt(),
    0xFF7FB069.toInt(), 0xFFC96BA8.toInt(), 0xFF4FC3D9.toInt(), 0xFFA0704B.toInt(),
)

/** Who rules a unit, read from its owner text and name: "Reino Unido", "protetorado britânico", "(ocupação alemã)"... */
private val RULER_ADJ = mapOf(
    "alemã" to listOf("Alemanha", "Império Alemão"), "alemão" to listOf("Alemanha", "Império Alemão"),
    "britânica" to listOf("Reino Unido"), "britânico" to listOf("Reino Unido"), "britânicos" to listOf("Reino Unido"), "britânicas" to listOf("Reino Unido"),
    "francesa" to listOf("França"), "francês" to listOf("França"), "japonesa" to listOf("Japão"), "japonês" to listOf("Japão"),
    "italiana" to listOf("Itália"), "italiano" to listOf("Itália"), "americana" to listOf("Estados Unidos"), "americano" to listOf("Estados Unidos"),
    "soviética" to listOf("União Soviética"), "soviético" to listOf("União Soviética"), "belga" to listOf("Bélgica"),
    "sul-africana" to listOf("União Sul-Africana", "África do Sul"), "neozelandesa" to listOf("Nova Zelândia"), "australiana" to listOf("Austrália"),
    "búlgara" to listOf("Bulgária"), "grega" to listOf("Grécia"), "húngara" to listOf("Hungria"), "austro-húngara" to listOf("Áustria-Hungria"),
    "polonesa" to listOf("Polônia"), "romena" to listOf("Romênia"), "chinesa" to listOf("China"), "portuguesa" to listOf("Portugal"),
    "espanhola" to listOf("Espanha"), "holandesa" to listOf("Países Baixos"), "israelense" to listOf("Israel"), "turca" to listOf("Turquia"),
    "marroquina" to listOf("Marrocos"), "indonésia" to listOf("Indonésia"), "tailandesa" to listOf("Tailândia"), "egípcia" to listOf("Egito"),
    "jordaniana" to listOf("Jordânia"), "dinamarquesa" to listOf("Dinamarca"), "russa" to listOf("Rússia", "Império Russo"), "iraquiana" to listOf("Iraque"),
    "vietnamita" to listOf("Vietnã"), "indiana" to listOf("Índia"), "etíope" to listOf("Etiópia"),
    "sueca" to listOf("Suécia"), "sueco" to listOf("Suécia"), "inglesa" to listOf("Inglaterra"), "inglês" to listOf("Inglaterra"),
    "otomana" to listOf("Império Otomano"), "otomano" to listOf("Império Otomano"), "otomanos" to listOf("Império Otomano"),
    "mogol" to listOf("Império Mogol"), "imperial" to listOf("Monarquia de Habsburgo"), "austríaca" to listOf("Monarquia de Habsburgo", "Império Austríaco", "Áustria"),
    "austríaco" to listOf("Monarquia de Habsburgo", "Império Austríaco", "Áustria"), "prussiana" to listOf("Reino da Prússia", "Prússia"),
    "zungar" to listOf("Canato Zungar"), "brandemburguesa" to listOf("Brandemburgo-Prússia"), "napolitana" to listOf("Reino de Nápoles"),
)
/** the same country under another name in older years: an owner "Dinamarca" is ruled by "Dinamarca-Noruega" */
private val RULER_ALIAS = mapOf(
    "Dinamarca" to listOf("Dinamarca-Noruega"), "França" to listOf("Reino da França", "República Francesa", "Império Francês", "França de Vichy"),
    "Reino Unido" to listOf("Reino da Grã-Bretanha"), "Grã-Bretanha" to listOf("Reino da Grã-Bretanha"),
    "Holanda" to listOf("República das Sete Províncias Unidas", "República Batava", "Reino da Holanda", "Principado Soberano dos Países Baixos Unidos"),
    "Países Baixos" to listOf("República das Sete Províncias Unidas", "República Batava", "Reino da Holanda", "Principado Soberano dos Países Baixos Unidos"),
    "Rússia" to listOf("Czarado da Rússia"), "Império Russo" to listOf("Czarado da Rússia"),
    "Inglaterra" to listOf("Commonwealth da Inglaterra"), "Reino da Inglaterra" to listOf("Commonwealth da Inglaterra", "Inglaterra"),
    "Polônia-Lituânia" to listOf("República das Duas Nações"), "Portugal" to listOf("Reino Unido de Portugal, Brasil e Algarves"),
    "China" to listOf("República da China"), "África do Sul" to listOf("União Sul-Africana"),
    "EUA" to listOf("Estados Unidos"), "Alemanha" to listOf("Império Alemão"), "Đại Nam" to listOf("Vietnã"),
)
private val RULE_WORDS = Regex("""(ocupação|ocupada|ocupado|protetorado|mandato|administração|condomínio)( [a-zà-ú-]+)?( pel[ao]s?)? ([^),;]+)""")
private val PAREN_ABBR = mapOf("EUA" to "Estados Unidos")

/** names of the countries that rule [u] (empty when it is sovereign) */
private fun rulersOf(u: YearUnit): List<String> {
    val out = ArrayList<String>()
    val o = u.owner
    if (o != null && o.isNotEmpty() && !o.first().isLowerCase()) out += o
    val text = u.name + " " + (o ?: "")
    for (m in RULE_WORDS.findAll(text)) {
        for (w in m.groupValues[4].split(" e ", ", ")) {
            val adj = w.trim().split(" ").firstOrNull() ?: continue
            RULER_ADJ[adj]?.let { out += it }
            if (w.trim().firstOrNull()?.isUpperCase() == true) out += w.trim()   // "ocupada pela Alemanha"
        }
    }
    // "Havaí (EUA)", "Coreia (Japão)": a country in brackets
    Regex("""\(([^()]+)\)$""").find(u.name)?.groupValues?.get(1)?.let { p -> if (p.first().isUpperCase() && " " !in p.trim() || p in PAREN_ABBR) out += PAREN_ABBR[p] ?: p }
    return out
}

/** true when the sovereign country named [ruler] (a unit of the same year) rules [u]; [rl] = rulersOf(u), when already known */
private fun rules(ruler: YearUnit, u: YearUnit, rl: List<String> = rulersOf(u)): Boolean {
    if (ruler === u || ruler.owner != null || ruler.name.isEmpty()) return false   // an occupied country still rules its colonies
    val n = ruler.name
    fun same(t: String) = n == t || n.endsWith(" $t") || n.startsWith("$t (")
    return rl.any { t -> same(t) || RULER_ALIAS[t]?.any { a -> same(a) || n.startsWith("$a,") } == true }
}

/** History tab: how the land is coloured */
enum class ColorMode(val label: String) { NEUTRAL("Neutras"), TERRITORY("Por território"), POWER("Por potência") }

/** soft colours for "colour by territory / by power"; no yellow, which marks the tapped territory */
private val TERR_COLORS = intArrayOf(
    0xFFC9B79C.toInt(), 0xFFA8C3A0.toInt(), 0xFF9FB8C8.toInt(), 0xFFD3A8A0.toInt(), 0xFFB7A8C9.toInt(), 0xFF8FBFB5.toInt(),
    0xFFA9B58A.toInt(), 0xFFC79FB4.toInt(), 0xFF9DA9D1.toInt(), 0xFFCFA98F.toInt(), 0xFFB5C9D6.toInt(), 0xFFBFA6A0.toInt(),
)
/** atlas style of the History tab: lighter pastels, as in printed atlases (no yellow either) */
private val ATLAS_COLORS = intArrayOf(
    0xFFF3C6C1.toInt(), 0xFFC9E4C5.toInt(), 0xFFD3C8E8.toInt(), 0xFFFAD4B8.toInt(), 0xFFBFDDF0.toInt(), 0xFFF2C4DA.toInt(),
    0xFFDCE8C4.toInt(), 0xFFE5CBE8.toInt(), 0xFFC6CDEB.toInt(), 0xFFF6D9C6.toInt(), 0xFFC1E3DD.toInt(), 0xFFE3D3CB.toInt(),
)
/** TimeMap style (OldMapsOnline): very pale cream, pink, lilac, green and blue, as in its world history atlas */
private val TM_COLORS = intArrayOf(
    0xFFF7E7CC.toInt(), 0xFFEFE0EE.toInt(), 0xFFE4EDD8.toInt(), 0xFFF5DDD6.toInt(), 0xFFDFE8F1.toInt(), 0xFFF4EDCD.toInt(),
    0xFFE8E1F1.toInt(), 0xFFF6E3CF.toInt(), 0xFFDCEDE6.toInt(), 0xFFF1DDE2.toInt(), 0xFFEBEED6.toInt(), 0xFFE6DFD8.toInt(),
)
private fun terrColor(key: String, night: Boolean, atlas: Boolean = false, tm: Boolean = false): Int {
    if (tm) return TM_COLORS[Math.floorMod(key.hashCode(), TM_COLORS.size)]
    if (atlas) return ATLAS_COLORS[Math.floorMod(key.hashCode(), ATLAS_COLORS.size)]
    val c = TERR_COLORS[Math.floorMod(key.hashCode(), TERR_COLORS.size)]
    if (!night) return c
    fun ch(sh: Int) = (((c shr sh) and 0xFF) * 0.74f).toInt()
    return (0xFF shl 24) or (ch(16) shl 16) or (ch(8) shl 8) or ch(0)
}
private const val MISSED = 0xFFE58F7E.toInt()
/** an event stays on the map for this many years (the year itself included) */
const val EVENT_SPAN = 25
/** at most this many events are offered to the globe at once (the most important; the globe then drops the ones that overlap) */
const val MAX_EVENTS = 160
/** names of peoples and unnamed lands: no years under them */
private val GENERIC = Regex("^(Povos|Caçadores|Terras|Tribos|Clãs|Nômades|Pastores|Agricultores)|[Pp]ovos|indígenas|nativos|tribos")
/** night mode of the History tab: dark land (same values as N_* in GlobeRenderer) */
private const val N_LAND = 0xFF3A4150.toInt()
private const val N_DIM = 0xFF1C2028.toInt()
private const val N_LO = 0xFF2E333D.toInt()
/** atlas style of the History tab: light land and light grey for land with no information (same values as A_* in GlobeRenderer) */
private const val A_LAND = 0xFFEDE8DE.toInt()
private const val A_DIM = 0xFFD2CEC6.toInt()
/** TimeMap style: land with no information (same value as T_DIM in GlobeRenderer) */
private const val T_LAND = 0xFFF2EEE6.toInt()
private const val T_DIM = 0xFFE9E6DF.toInt()

/** A category of the History filter: a group ("Forma de Estado") and a label ("Reino"); test(data, unit name, year) */
class Category(val group: String, val label: String, val unitTest: ((YearUnit) -> Boolean)? = null, val test: (GeoData, String, Int) -> Boolean) {
    val id get() = "$group|$label"
    /** true when [u], a unit of [year], is in this category */
    fun matches(data: GeoData, u: YearUnit, year: Int): Boolean = unitTest?.invoke(u) ?: test(data, u.name, year)
}

/** The classification lists are generic (Erick, 9/dez/2026): variants go into their base category ("Canatos mongóis" -> "Canato",
 *  "Ditadura de Metaxas" -> "Regime personalista"). Only the category changes: the panel of a territory keeps its own text. */
private val GENERIC_KIND: Map<String, String> = buildMap {
    fun m(v: String, vararg ks: String) = ks.forEach { put(it, v) }
    // forms of state
    m("Canato", "Canato e confederação tribal", "Canatos mongóis")
    m("Condado", "Condado da Dinamarca", "Condados governados pelo rei da Dinamarca")
    m("Ducado", "Ducado governado pelo rei da Dinamarca", "Ducado sob domínio francês", "Ducado vassalo")
    m("Principado", "Coprincipado", "Principado sob domínio francês", "Principados", "Ducados e principados")
    m("Grão-ducado", "Grão-ducado autônomo")
    m("Emirado", "Emirado Islâmico", "Xeicados")
    m("Federação", "Federação Indochinesa", "Federação Malaia")
    m("Império", "Império rebelde")
    m("Reino", "Reino rebelde")
    m("Reinos e chefias locais", "Reinos locais")
    m("Monarquia", "Domínios dos Habsburgo", "Monarquia federal eletiva", "Monarquia parlamentar eletiva")
    m("Monarquia da Commonwealth", "Monarquia federal da Commonwealth")
    m("República", "República Islâmica", "República sob suserania britânica")
    m("Sultanato", "Sultanatos locais", "Sultanatos locais e colônia holandesa", "Sultanatos vassalos")
    m("Estado independente", "Cidade-estado", "Estado", "Estado espanhol", "Estado islâmico", "Estado pessoal do rei Leopoldo II")
    // dependencies and situations (who rules them: the group "Territórios controlados por")
    m("Colônia", "Assentamento colonial", "Colônia autogovernada", "Colônia autônoma", "Colônia em guerra civil", "Província colonial", "Governação")
    m("Tribos e chefias locais", "Chefias locais", "Chefias afegãs", "Chefias griquas", "Território tribal", "Tribos mongóis", "Tribos quirguizes")
    m("Coletividade ultramarina", "Coletividade sui generis", "Coletividade territorial")
    m("Território ultramarino", "Território britânico ultramarino", "Territórios insulares", "Território não incorporado", "Commonwealth",
        "Municípios especiais", "Propriedade do Estado francês", "Zona do canal", "Área de base soberana")
    m("Território dependente", "Dependência", "Dependência da Coroa britânica", "Território dependente britânico", "Território", "Território externo",
        "Território anexado", "Território anexado à Colônia do Cabo", "Território arrendado", "Possessão britânica", "Possessão dos Habsburgo espanhóis",
        "Possessão francesa", "Possessão italiana", "Possessão sueca no Sacro Império", "Possessão veneziana", "Praça-forte espanhola",
        "Parte do Grão-Ducado da Finlândia", "Parte do Reino da Sicília", "Parte do Sultanato de Bijapur", "Território de Sher Shah Suri", "Território mogol")
    m("Província", "Províncias", "Província autônoma", "Província autônoma de fato", "Região administrativa especial", "Região autônoma")
    m("Estado vassalo", "Estado autônomo sob suserania otomana", "Quedivato", "Hetmanato", "Regência")
    m("Eialete", "Paxalato")
    m("Condomínio", "Condomínio anglo-egípcio", "Condomínio franco-britânico")
    m("Estado associado", "Estado livre associado")
    m("Território de companhia comercial", "Território da Companhia Britânica da África do Sul")
    m("Território administrado", "Governo árabe", "Território sob administração militar britânica")
    m("Território em guerra", "Território austracista", "Território sitiado", "Resistência inca")
    m("Território em revolta", "Território rebelde")
    m("Território dividido", "Estados do Sacro Império")
    m("Território sem soberano definido", "Território de bucaneiros", "Pesqueiros sazonais", "Terra não reivindicada", "Ilhas desabitadas")
    m("Território reivindicado", "Reserva indígena")
}
private val GENERIC_SYS: Map<String, String> = buildMap {
    fun m(v: String, vararg ks: String) = ks.forEach { put(it, v) }
    m("Monarquia constitucional", "Monarquia dual", "Monarquia")
    m("Regime personalista", "Ditadura de Antonescu", "Ditadura de Gómez", "Ditadura de Metaxas", "Ditadura de Porfirio Díaz",
        "Ditadura de Primo de Rivera", "Ditadura de Reza Xá", "Ditadura de Trujillo", "Ditadura dos Somoza", "Ditadura franquista",
        "Ditadura do Estado Novo", "Regime autoritário (Sanacja)", "Regime autoritário de Päts", "Regime autoritário de Smetona",
        "Regime autoritário de Ulmanis", "Regência autoritária de Horthy")
    m("Ditadura fascista", "Ditadura austrofascista", "Ditadura nazista")
    m("Ditadura real", "Ditadura real de Carol II")
    m("Governo provisório", "Governo provisório e constitucional de Vargas", "Governo revolucionário")
    m("Partido único", "Partido único do Kuomintang")
}

/** "Territórios controlados por": the powers, each with the names it has as a ruler in the data (owner text, "(ocupação britânica)"...) */
private val POWERS: List<Pair<String, Set<String>>> = listOf(
    "Reino Unido e Inglaterra" to setOf("Reino Unido", "Reino da Grã-Bretanha", "Grã-Bretanha", "Reino da Inglaterra", "Inglaterra",
        "Commonwealth da Inglaterra", "Commonwealth da Inglaterra, Escócia e Irlanda"),
    "Espanha" to setOf("Espanha"),
    "França" to setOf("França", "Reino da França", "República Francesa", "Império Francês", "França de Vichy"),
    "Portugal" to setOf("Portugal", "Reino Unido de Portugal, Brasil e Algarves"),
    "Países Baixos" to setOf("Países Baixos", "Holanda", "República das Sete Províncias Unidas", "República Batava", "Reino da Holanda",
        "Reino Unido dos Países Baixos"),
    "Dinamarca" to setOf("Dinamarca", "Dinamarca-Noruega"),
    "Suécia" to setOf("Suécia"),
    "Império Otomano" to setOf("Império Otomano"),
    "Rússia e União Soviética" to setOf("Rússia", "Império Russo", "Czarado da Rússia", "União Soviética"),
    "Alemanha" to setOf("Alemanha", "Império Alemão"),
    "Monarquia de Habsburgo e Áustria" to setOf("Monarquia de Habsburgo", "Império Austríaco", "Áustria", "Áustria-Hungria"),
    "Itália" to setOf("Itália"),
    "Estados Unidos" to setOf("Estados Unidos", "EUA"),
    "Japão" to setOf("Japão", "Império do Japão"),
    "Bélgica" to setOf("Bélgica"),
    "Polônia-Lituânia" to setOf("República das Duas Nações", "Polônia-Lituânia", "Reino da Polônia", "Grão-Ducado da Lituânia"),
    "Estados Papais" to setOf("Estados Papais"),
    "República de Veneza" to setOf("República de Veneza"),
    "Pérsia" to setOf("Pérsia"),
    "Egito" to setOf("Egito", "Egito (eialete otomano)", "Quedivato do Egito"),
    "China" to setOf("China", "República da China", "Dinastia Ming"),
    "Império Bizantino" to setOf("Império Bizantino"),
    "Império Romano" to setOf("Império Romano"),
    "Austrália" to setOf("Austrália"),
    "Nova Zelândia" to setOf("Nova Zelândia"),
    "África do Sul" to setOf("União Sul-Africana", "África do Sul", "Colônia do Cabo"),
)

private val FORM_RE = Regex("^(República|Reino|Império|Sultanato|Emirado|Canato|Principado|Grão-|Ducado|Condado|Eleitorado|Landgraviato|Margraviato|" +
    "Senhorio|Xerifado|Califado|Imamato|Nababado|Xogunato|Confederação|Federação|Monarquia|Czarado|Despotado|Estado papal|Estado de ordem|" +
    "Principado eclesiástico|Cidade livre|Coprincipado|Teocracia|Estado independente|Governo provisório|Xeicados|Povos indígenas|Reinos e chefias|Domínio)")
private val MON_RE = Regex("^(Reino|Império|Sultanato|Emirado|Canato|Principado|Grão-|Ducado|Monarquia|Czarado|Xogunato|Califado|Imamato|Nababado|" +
    "Eleitorado|Landgraviato|Margraviato|Condado|Senhorio|Xerifado|Despotado|Coprincipado|Domínio)")
private val SYS_RE = Regex("democracia|parlamentarista|presidencialista|^monarquia (absoluta|constitucional|dual)|direta", RegexOption.IGNORE_CASE)
private val DICT_RE = Regex("ditadura|regime|partido único|militar|autoritári|personalista|junta|fascista|nazista|tutela|ditador", RegexOption.IGNORE_CASE)
private val DEP_RE = Regex("Colônia|Protetorado|mandato|tutela|dependente|vassalo|Eialete|Vice-reino|Capitania|Governação|Província|companhia|" +
    "Fortes|Condomínio|associado|Beilhique|Quedivato|Regência|administrado|Território sob|união pessoal|União pessoal", RegexOption.IGNORE_CASE)
private val WAR_RE = Regex("ocupado|fantoche|guerra|revolta|disputado|dividido|em conquista|reivindicado", RegexOption.IGNORE_CASE)

/** The categories of the History filter, in groups ("listas de listas"), from every form of state and system of government in the data. */
fun categoryGroups(data: GeoData): List<Pair<String, List<Category>>> {
    fun t(d: GeoData, n: String, y: Int) = d.kindOf(n, y) ?: ""
    fun g(d: GeoData, n: String, y: Int) = d.systemOf(n, y) ?: ""
    val big = "Grandes grupos"
    val bigs = listOf(
        Category(big, "Monarquias") { d, n, y -> MON_RE.containsMatchIn(t(d, n, y)) || g(d, n, y).contains("onarquia") },
        Category(big, "Repúblicas") { d, n, y -> t(d, n, y).startsWith("República") },
        Category(big, "Democracias") { d, n, y -> g(d, n, y).let { it.contains("emocracia") || it.contains("parlamentarista") } },
        Category(big, "Ditaduras e regimes autoritários") { d, n, y -> DICT_RE.containsMatchIn(g(d, n, y)) || g(d, n, y).contains("absoluta") },
        Category(big, "Regimes comunistas") { d, n, y -> g(d, n, y).contains("comunista") || t(d, n, y).contains("soviética") },
        Category(big, "Colônias e territórios dependentes") { d, n, y -> DEP_RE.containsMatchIn(t(d, n, y)) },
        Category(big, "Ocupados, em guerra ou disputados") { d, n, y -> WAR_RE.containsMatchIn(t(d, n, y)) },
    )
    // "Colônia (entreposto português)" and "Colônia" are one category
    fun base(v: String) = v.substringBefore(" (").trim().let { GENERIC_KIND[it] ?: it }
    fun sys(v: String) = GENERIC_SYS[v] ?: v
    val ts = data.valuesOf("t").map { base(it) }.toSortedSet(); val gs = data.valuesOf("g").map { sys(it) }.toSortedSet()
    fun byT(grp: String, v: String) = Category(grp, v) { d, n, y -> d.kindOf(n, y)?.let { base(it) } == v }
    fun byG(grp: String, v: String) = Category(grp, v) { d, n, y -> d.systemOf(n, y)?.let { sys(it) } == v }
    val ctl = "Territórios controlados por"
    val ctls = POWERS.map { (label, names) -> Category(ctl, label, unitTest = { u -> rulersOf(u).any { it in names } }) { _, _, _ -> false } }
    // religion of the state (official, or of the ruler); in colonies and provinces, of most of the people (assets/religion.json)
    val rel = "Religião"
    val rs = data.religionValues()
    val rels = buildList {
        for ((fam, pre) in listOf("Cristianismo (todas as igrejas)" to "Cristianismo", "Islã (todos os ramos)" to "Islã"))
            if (rs.count { it.startsWith(pre) } > 1) add(Category(rel, fam) { d, n, y -> d.religionOf(n, y)?.startsWith(pre) == true })
        for (v in rs) add(Category(rel, v) { d, n, y -> d.religionOf(n, y) == v })
    }
    return listOf(
        big to bigs,
        rel to rels,
        "Forma de Estado" to ts.filter { FORM_RE.containsMatchIn(it) }.map { byT("Forma de Estado", it) },
        "Dependência e situação" to ts.filter { !FORM_RE.containsMatchIn(it) }.map { byT("Dependência e situação", it) },
        ctl to ctls,
        "Sistema de governo" to gs.filter { SYS_RE.containsMatchIn(it) }.map { byG("Sistema de governo", it) },
        "Regime" to gs.filter { !SYS_RE.containsMatchIn(it) }.map { byG("Regime", it) },
    ).filter { it.second.isNotEmpty() }
}

class AppModel(val data: GeoData, private val prefs: SharedPreferences, private val allCities: List<City> = emptyList(), private val allEvents: List<HistEvent> = emptyList()) {
    var mode by mutableStateOf(Mode.START)
    var selected by mutableStateOf(REGIONS.map { it.first }.toSet())
    val found = mutableStateListOf<String>()
    private val foundSet = HashSet<String>()
    var practice by mutableStateOf(false)
    var revealed by mutableStateOf(false)
    /** History tab: eye open = every name on the map; closed = only the places the user taps */
    var histLabels by mutableStateOf(prefs.getBoolean("histLabels", true))
    fun toggleHistLabels() { histLabels = !histLabels; prefs.edit().putBoolean("histLabels", histLabels).apply() }
    /** History tab: dark globe */
    var night by mutableStateOf(prefs.getBoolean("night", false))
    fun toggleNight() { night = !night; prefs.edit().remove("nightBack").apply(); if (night && atlas) { atlas = false; prefs.edit().putBoolean("atlas", false).apply() }; if (night && timemap) { timemap = false; prefs.edit().putBoolean("timemap", false).apply() }; prefs.edit().putBoolean("night", night).apply(); styleVersion++ }
    /** History tab: light atlas style (pastel colour per territory, teal sea, thin white borders); off with the night mode */
    var atlas by mutableStateOf(prefs.getBoolean("atlas", false))
    fun toggleAtlas() { atlas = !atlas; if (atlas) leaveNight() else restoreNight(); if (atlas && timemap) { timemap = false; prefs.edit().putBoolean("timemap", false).apply() }; prefs.edit().putBoolean("atlas", atlas).apply(); styleVersion++ }
    /** History tab: the look of the TimeMap world history atlas (OldMapsOnline): very pale land coloured by power, light blue sea
     *  shaded along the coast, thin borders, dark names with the years and the flag above; off with the night mode and the atlas style */
    var timemap by mutableStateOf(prefs.getBoolean("timemap", false))
    fun toggleTimemap() {
        timemap = !timemap
        val e = prefs.edit().putBoolean("timemap", timemap)
        if (timemap) { leaveNight(); atlas = false; histFlags = true; e.putBoolean("atlas", false).putBoolean("histFlags", true) }
        e.apply()
        if (!timemap) restoreNight()
        styleVersion++
    }
    /** a light style turns the night mode off, and leaving the light styles turns it back on */
    private fun leaveNight() { if (night) { night = false; prefs.edit().putBoolean("night", false).putBoolean("nightBack", true).apply() } }
    private fun restoreNight() { if (prefs.getBoolean("nightBack", false)) { night = true; prefs.edit().putBoolean("night", true).remove("nightBack").apply() } }
    fun timemapOn() = mode == Mode.HISTORY && timemap && !night
    /** atlas style is on and shown (History tab only) */
    /** History tab: a small flag above each territory's name (an option; flags are otherwise only for the game and the tapped place) */
    var histFlags by mutableStateOf(prefs.getBoolean("histFlags", false))
    fun toggleHistFlags() { histFlags = !histFlags; prefs.edit().putBoolean("histFlags", histFlags).apply() }
    fun atlasOn() = mode == Mode.HISTORY && atlas && !night
    /** History tab: colour of the land (neutral, one colour per territory, or the colour of the power that rules it) */
    var colorMode by mutableStateOf(ColorMode.entries.getOrNull(prefs.getInt("colorMode", 0)) ?: ColorMode.NEUTRAL)
    fun pickColorMode(m: ColorMode) { colorMode = m; prefs.edit().putInt("colorMode", m.ordinal).apply(); styleVersion++ }
    // History tab: borders that the source map marks as approximate are always drawn dashed (approxYear)
    /** true when the map of the year has approximate borders in the source: historical-basemaps marks every border of
     *  its maps before 1900 (used here up to 1899) with BORDERPRECISION 1 and every border from 1900 on with 3 */
    fun approxYear(y: Int = year): Boolean { val i = data.yearInfo(y); return i.snap >= 0 && data.snapYears[i.snap] < 1900 }
    /** History tab: layer of cities, each shown from the year it was founded (assets/cities.json, years checked on Wikipedia) */
    var showCities by mutableStateOf(prefs.getBoolean("cities", false))
    fun toggleCities() { showCities = !showCities; prefs.edit().putBoolean("cities", showCities).apply() }
    // the layers are asked for on every frame of the globe: the lists are kept while the year stays the same
    private var cityKey = Int.MIN_VALUE
    private var cityCache: List<City> = emptyList()
    fun cities(): List<City> {
        if (mode != Mode.HISTORY || !showCities) return emptyList()
        if (cityKey != year) { cityKey = year; cityCache = allCities.filter { it.year <= year && year <= it.end } }
        return cityCache
    }
    /** History tab: layer of historical events of the last [EVENT_SPAN] years up to the chosen one (on an old map's stop, the years of that map) */
    var showEvents by mutableStateOf(prefs.getBoolean("events", false))
    fun toggleEvents() { showEvents = !showEvents; prefs.edit().putBoolean("events", showEvents).apply() }
    private var eventKey = Int.MIN_VALUE
    private var eventCache: List<HistEvent> = emptyList()
    /** sorted this year's first, then by importance, then newest (the order they are drawn in: earlier ones win the room) */
    fun events(): List<HistEvent> {
        if (mode != Mode.HISTORY || !showEvents) return emptyList()
        if (eventKey != year) {
            eventKey = year
            // an old map or a stop of 10 or 100 years stands for many years: it shows the events of all of them, all bright
            val stop = rulerItems[rulerIndex(year)].takeIf { it.last > it.first && year in it }
            val span = stop ?: (year - EVENT_SPAN + 1)..year
            eventCache = allEvents.filter { it.year in span }
                .map { it.at(if (stop != null) true else it.year == year) }
                .sortedWith(compareByDescending<HistEvent> { it.recent }.thenByDescending { it.prio }.thenByDescending { it.year })
                .take(MAX_EVENTS)
        }
        return eventCache
    }
    /** History tab: ruler cards on the map, as in the TimeMap atlas (head of state and head of government, title, years, portrait) */
    var showLeaders by mutableStateOf(prefs.getBoolean("leaders", false))
    fun toggleLeaders() { showLeaders = !showLeaders; prefs.edit().putBoolean("leaders", showLeaders).apply() }
    private var leaderKey = Int.MIN_VALUE
    private var leaderCache: List<LeaderCard> = emptyList()
    /** biggest territories first (the order they are drawn in) */
    fun leaders(): List<LeaderCard> {
        if (mode != Mode.HISTORY || !showLeaders) return emptyList()
        if (leaderKey != year) {
            leaderKey = year
            val units = data.yearInfo(year).units.filter { it.name.isNotEmpty() }.sortedByDescending { it.sr }
            leaderCache = units.mapNotNull { u ->
                val people = listOfNotNull(person(u.name, "h"), person(u.name, "l"))
                if (people.isEmpty()) null else LeaderCard(people, splitName(u.name).first, u.lon, u.lat, u.sr)
            }.take(80)
        }
        return leaderCache
    }
    /** who held the post on 31 Dec of the chosen year, with the years of the term where the data shows them */
    private fun person(unit: String, key: String): LeaderPerson? {
        val spans = data.leaderSpans(unit, key)
        val i = spans.indexOfFirst { year >= it.first && year <= it.second }
        if (i < 0) return null
        val (y0, y1, who) = spans[i]
        if (who.isBlank() || who == "-") return null
        // spans are the 31 Dec of each year in office: the term began in y0 when the year before had someone else (or no such
        // territory); it ended in y1 + 1 when someone else follows then. Otherwise that end of the term is not known.
        val startKnown = (i > 0 && spans[i - 1].second == y0 - 1) || yearsByBase[splitName(unit).first]?.none { (y0 - 1) in it } == true
        val endKnown = i + 1 < spans.size && spans[i + 1].first == y1 + 1
        val years = when {
            y1 >= data.histTo -> if (startKnown) "desde ${yearLabel(y0)}" else "no cargo em ${yearLabel(year)}"
            startKnown && endKnown -> "${yearLabel(y0)}–${yearLabel(y1 + 1)}"
            startKnown -> "desde ${yearLabel(y0)}"
            endKnown -> "até ${yearLabel(y1 + 1)}"
            else -> "no cargo em ${yearLabel(year)}"
        }
        val title = (if (key == "h") data.headTitleOf(unit, year) else data.titleOf(unit, year)) ?: if (key == "h") "Chefe de Estado" else "Líder"
        val (photo, wiki) = data.leaderPhoto(if (key == "h") "hp" else "lp", unit, year)
        return LeaderPerson(who, title, years, photo, wiki)
    }
    /** History tab: the event whose card (Wikipedia summary) is open */
    var eventCard by mutableStateOf<HistEvent?>(null)
    /** History tab: the small panel with the look of the globe and the layers */
    var layersOpen by mutableStateOf(false)
    /** History tab: side panel with the search of every territory and the filter by category */
    var sideOpen by mutableStateOf(false)
    /** tab of the side panel: 0 = search, 1 = colours by category */
    var sideTab by mutableStateOf(1)
    var optionsOpen by mutableStateOf(false)
    /** the years are running on their own */
    var playing by mutableStateOf(false)

    fun showJogar() { optionsOpen = false; layersOpen = false; playing = false; mode = Mode.START; clearPicks(); styleVersion++ }
    fun showHistory() { optionsOpen = false; if (mode != Mode.HISTORY) { mode = Mode.HISTORY; styleVersion++ } }
    /** the place of the card: the last one tapped */
    fun cardPick(): Pair<DoubleArray, Picked>? = if (mode == Mode.HISTORY) { picksState; picked().lastOrNull() } else null
    fun closeCard() { picks.clear(); picksVersion++; styleVersion++ }
    /** History tab: the categories whose territories are coloured on the map, in the order chosen (kept while the year changes);
     *  a territory in more than one takes the colour of the first one chosen */
    var filters by mutableStateOf<List<Category>>(emptyList())
    /** colour of each chosen category; it keeps its colour when another one is removed */
    private val catColor = HashMap<String, Int>()
    fun colorOf(c: Category): Int = catColor[c.id] ?: CAT_COLORS[0]
    fun isOn(c: Category) = filters.any { it.id == c.id }
    fun toggleFilter(c: Category) {
        if (isOn(c)) { filters = filters.filter { it.id != c.id }; catColor.remove(c.id); return }
        if (filters.size >= CAT_COLORS.size) return
        val used = catColor.values.toSet()
        catColor[c.id] = CAT_COLORS.first { it !in used }
        filters = filters + c
    }
    fun clearFilters() { filters = emptyList(); catColor.clear() }
    /** History tab: a year the ruler must scroll to (set by the search) */
    var jumpTo by mutableStateOf<Int?>(null)
    /** History tab: the info list open for a tapped place */
    var info by mutableStateOf<LabelItem?>(null)
    var finished by mutableStateOf(false)
    var year by mutableIntStateOf(data.histTo)
    var toast by mutableStateOf<ToastMsg?>(null)
    var dialog by mutableStateOf<DialogKind?>(null)
    /** bumped whenever the globe's colours or borders must be rebuilt */
    var styleVersion by mutableIntStateOf(0)

    /** History tab: the points the user tapped (lon, lat, piece); the units there (in the chosen year) are painted yellow */
    private val picks = ArrayList<DoubleArray>()
    private var picksState by mutableIntStateOf(0)
    private var picksVersion: Int
        get() = picksState
        set(v) { picksState = v }
    fun clearPicks() { picks.clear(); picksVersion++ }

    /** Game: a country not found yet that the user tapped; its outline is drawn strong */
    var outlineId: String? = null
    private var outline: FloatArray? = null

    var pinned: String? = null
    var pinnedUntil = 0L
    /** the label of a country just found shows only for a moment */
    private var recentUntil = 0L

    private var elapsedBase = 0L
    private var runStart = 0L
    private var running = false

    fun elapsed(): Long = elapsedBase + if (running) SystemClock.elapsedRealtime() - runStart else 0L
    fun selectedTotal() = data.entities.count { it.region in selected }
    fun isFound(id: String) = id in foundSet

    // ---------- start / game flow ----------
    fun toggleRegion(r: String) { selected = if (r in selected) selected - r else selected + r }
    fun toggleAll() { selected = if (selected.size == REGIONS.size) emptySet() else REGIONS.map { it.first }.toSet() }

    fun start(isPractice: Boolean) {
        practice = isPractice; revealed = false; finished = false
        found.clear(); foundSet.clear(); pinned = null; outlineId = null; outline = null
        elapsedBase = 0; runStart = SystemClock.elapsedRealtime(); running = !isPractice
        mode = Mode.GAME
        styleVersion++
        save()
    }

    fun endGame() {
        running = false; finished = false; practice = false; revealed = false
        found.clear(); foundSet.clear(); pinned = null; outlineId = null; outline = null
        mode = Mode.START
        styleVersion++
        prefs.edit().remove("game").apply()
    }

    /** Returns the entity to fly to, if any. */
    fun submit(text: String): Entity? {
        if (revealed) return null
        val t = text.trim()
        if (t.isEmpty()) return null
        val e = data.resolve(t)
        if (e == null) { toast = ToastMsg("Não encontrei “$t”", ToastKind.ERR); return null }
        if (e.region !in selected) { toast = ToastMsg("${e.name} não está nas regiões escolhidas", ToastKind.WARN); return null }
        if (e.id in foundSet) {
            toast = ToastMsg("Você já encontrou ${e.name}", ToastKind.WARN)
            pinned = e.id; pinnedUntil = SystemClock.elapsedRealtime() + 3500
            return e
        }
        found += e.id; foundSet += e.id
        if (outlineId == e.id) { outlineId = null; outline = null }
        recentUntil = SystemClock.elapsedRealtime() + 2500
        toast = ToastMsg(e.name, ToastKind.OK)
        styleVersion++
        if (found.size == selectedTotal()) {
            elapsedBase = elapsed(); running = false; finished = true
            dialog = DialogKind.Finished(found.size, if (practice) null else elapsedBase)
        }
        save()
        return e
    }

    fun toggleReveal() {
        if (!revealed) {
            revealed = true; pinned = null; outlineId = null; outline = null
            val miss = selectedTotal() - found.size
            toast = if (miss > 0) ToastMsg("Faltaram $miss", ToastKind.WARN) else ToastMsg("Você acertou todos!", ToastKind.OK)
        } else {
            revealed = false; found.clear(); foundSet.clear(); finished = false; pinned = null
            toast = null
        }
        styleVersion++
        save()
    }

    fun requestQuit() {
        if (finished || found.isEmpty()) endGame() else dialog = DialogKind.ConfirmQuit
    }

    fun pause() { if (running) { elapsedBase = elapsed(); running = false; save() } }
    fun resume() { if (mode == Mode.GAME && !finished && !practice && !running) { runStart = SystemClock.elapsedRealtime(); running = true } }

    fun outlineOf(id: String, hit: GlobeRenderer.HitData?) {
        if (id == outlineId) return
        val e = data.byId.getValue(id)
        outlineId = id
        outline = hit?.outline { p -> data.pieceOwner.getOrElse(p) { -1 } == e.index }
        styleVersion++
    }

    fun clearOutline() {
        if (outlineId == null) return
        outlineId = null; outline = null
        styleVersion++
    }

    // ---------- tap on the globe ----------
    fun tapTarget(lon: Double, lat: Double, sx: Float, sy: Float, host: GlobeHost): String? {
        if (mode != Mode.GAME) return null
        // any country of the chosen regions: a found one shows its name, one not found yet gets its outline drawn
        val cand = data.entities.filter { it.region in selected }.map { it.id }.toSet()
        if (cand.isEmpty()) return null
        val d = host.resources.displayMetrics.density
        val tmp = DoubleArray(3)
        var best: String? = null
        var bd = 22.0 * d
        for (id in cand) {
            val e = data.byId.getValue(id)
            if (!e.dot) continue
            host.cam.project(e.lon, e.lat, tmp)
            if (tmp[2] <= 0) continue
            val dist = hypot(tmp[0] - sx, tmp[1] - sy)
            if (dist < bd) { bd = dist; best = id }
        }
        if (best != null) return best
        val xyz = host.cam.unprojectXYZ(sx.toDouble(), sy.toDouble()) ?: return null
        val hit = host.renderer.hit ?: return null
        val p = hit.pieceAt(xyz[0], xyz[1], xyz[2]) { piece ->
            val o = data.pieceOwner.getOrElse(piece) { -1 }
            o >= 0 && data.entities[o].id in cand
        }
        return if (p >= 0) data.entities[data.pieceOwner[p]].id else null
    }

    // ---------- tap in the History tab ----------
    /** What the History map shows at a point in the current year. */
    class Picked(val name: String, val flag: String, val owner: String?, val code: Int, val pieces: Set<Int>) {
        val known get() = name.isNotEmpty() && name != UNKNOWN
        /** second line of the title: the period of the name, or when an unknown place first shows up */
        var period: String? = null
    }

    private var pickCacheKey: Pair<Int, Int>? = null
    private var pickCache: List<Pair<DoubleArray, Picked>> = emptyList()

    /** The selected units in the current year, one per unit (first tap point wins), with the point where each was tapped. */
    fun picked(): List<Pair<DoubleArray, Picked>> {
        val key = year to picksVersion
        if (key == pickCacheKey) return pickCache
        pickCacheKey = key
        val out = ArrayList<Pair<DoubleArray, Picked>>()
        for (p in picks) {
            val pk = unitAt(p[0], p[1], p[2].toInt()) ?: continue
            if (out.none { it.second.code == pk.code && it.second.name == pk.name }) { pk.period = periodText(p, pk); out += p to pk }
        }
        pickCache = out
        return out
    }

    private fun unitAt(lon: Double, lat: Double, piece: Int): Picked? = unitAt(lon, lat, piece, year)

    /** unit of old map [snap] under a point: the same in every year of that map, so walking the ruler (periodText) does not
     *  search the triangles again for each year (that froze the app on a tap in the long eras of the 1900 map) */
    private val snapUnitCache = HashMap<Triple<Int, Double, Double>, Int>()
    private fun snapUnitAt(snap: Int, lon: Double, lat: Double): Int {
        if (snapUnitCache.size > 20000) snapUnitCache.clear()
        return snapUnitCache.getOrPut(Triple(snap, lon, lat)) { data.fill(snap).unitAt(lon, lat) }
    }

    /** small places drawn as dots that the current old map knows nothing about: hidden, and not tappable */
    private var hiddenDots: Set<Int> = emptySet()

    private fun unitAt(lon: Double, lat: Double, piece: Int, y: Int): Picked? {
        val info = data.yearInfo(y)
        if (info.snap >= 0) {
            val su = snapUnitAt(info.snap, lon, lat)
            if (su < 0) return null
            val code = info.snapMap!!.getOrElse(su) { -1 }
            val u = info.units.getOrNull(code)
            return if (u == null || u.name.isEmpty()) Picked(UNKNOWN, "blank", null, code, emptySet())
            else Picked(u.name, u.flag, u.owner, code, emptySet())
        }
        if (piece < 0) return null
        val code = info.unitOfPiece.getOrElse(piece) { -1 }
        val u = info.units.getOrNull(code) ?: return null
        val pieces = info.unitOfPiece.indices.filter { info.unitOfPiece[it] == code }.toSet()
        return Picked(u.name, u.flag, u.owner, code, pieces)
    }

    /** Years of the History ruler grouped in steps that show the same map: one per era before 1946, one per year after. */
    private val steps: List<IntRange> by lazy {
        val out = ArrayList<IntRange>()
        for (e in data.eras) {
            val a = maxOf(e.y0, data.histFrom); val b = minOf(e.y1, data.modernFrom - 1, data.histTo)
            if (a <= b) out += a..b
        }
        for (y in maxOf(data.modernFrom, data.histFrom)..data.histTo) out += y..y
        out
    }
    /** index of the step holding year [y] */
    private fun a2i(y: Int): Int = steps.indexOfFirst { y in it }.coerceAtLeast(0)

    /** History ruler: one stop per old map before the yearly years, then one item per year */
    val rulerStops: List<IntRange> by lazy { steps.filter { it.first < data.yearlyFrom } }
    /** there is no year 0: when the yearly years start before Christ, the ruler goes from 1 BC (−1) straight to AD 1 */
    private val skipsZero: Boolean get() = data.yearlyFrom < 0 && data.histTo > 0
    /** every item of the ruler and the years it stands for: the old maps, then the stops of 10 or 100 years (data.rulerSteps), then one per year */
    val rulerItems: List<IntRange> by lazy {
        val out = ArrayList<IntRange>(rulerStops)
        var y = data.yearlyFrom
        while (y <= data.histTo) {
            val st = data.rulerSteps.firstOrNull { y >= it[0] && y <= it[1] }
            val end = if (st == null) y else minOf(y - Math.floorMod(y - st[0], st[2]) + st[2] - 1, st[1])
            if (!(skipsZero && y == 0)) out += y..end
            y = end + 1
        }
        out
    }
    /** step of the ruler item that holds year [y]: 1 for one year, 10 or 100 in the stretches of data.rulerSteps */
    fun rulerStep(y: Int): Int = data.rulerSteps.firstOrNull { y >= it[0] && y <= it[1] }?.get(2) ?: 1
    /** first year that the ruler shows one by one (after the stops of 10 or 100 years) */
    val yearByYearFrom: Int get() = maxOf(data.yearlyFrom, (data.rulerSteps.maxOfOrNull { it[1] } ?: Int.MIN_VALUE) + 1)
    val rulerSize: Int get() = rulerItems.size
    fun rulerYear(i: Int): Int = rulerItems[i.coerceIn(0, rulerItems.size - 1)].first
    fun rulerIndex(y: Int): Int {
        val yy = minOf(y, data.histTo).let { if (skipsZero && it == 0) 1 else it }
        if (yy < data.histFrom) return 0
        // last item that starts at or before the year
        var lo = 0; var hi = rulerItems.size - 1
        while (lo < hi) { val mid = (lo + hi + 1) / 2; if (rulerItems[mid].first <= yy) lo = mid else hi = mid - 1 }
        return lo
    }

    /** name at a point → the years it keeps that name, so moving the ruler does not search again */
    private val periodCache = HashMap<String, IntRange>()

    private fun nameAt(p: DoubleArray, y: Int): String = unitAt(p[0], p[1], p[2].toInt(), y)?.takeIf { it.known }?.name ?: ""

    private fun periodText(p: DoubleArray, pk: Picked): String? {
        val i0 = steps.indexOfFirst { year in it }
        if (i0 < 0) return null
        if (!pk.known) {
            // an unknown place: the first later year in which the map shows something there
            for (i in i0 + 1 until steps.size) if (nameAt(p, steps[i].first).isNotEmpty()) return "Aparece no mapa em ${yearLabel(steps[i].first)}"
            return null
        }
        val key = "${p[0]},${p[1]}|${pk.name}"
        val r = periodCache[key]?.takeIf { year in it } ?: run {
            var a = i0; var b = i0
            while (a > 0 && nameAt(p, steps[a - 1].first) == pk.name) a--
            while (b < steps.size - 1 && nameAt(p, steps[b + 1].first) == pk.name) b++
            (steps[a].first..steps[b].last).also { periodCache[key] = it }
        }
        val oldMaps = r.first < data.yearlyFrom
        if (oldMaps) {
            // old maps: one per stop, so name the maps, not years
            val a = yearLabel(r.first)
            return when {
                r.last < data.yearlyFrom && steps[a2i(r.first)] == steps[a2i(r.last)] -> "Só no mapa de $a"
                r.last < data.yearlyFrom -> "Nos mapas de $a a ${yearLabel(steps[a2i(r.last)].first)}"
                r.last >= data.histTo -> "Desde o mapa de $a"
                else -> "Do mapa de $a até ${yearLabel(r.last)}"
            }
        }
        val from = if (r.first <= data.histFrom) "antes de ${yearLabel(data.histFrom)}" else yearLabel(r.first)
        return when {
            r.last >= data.histTo -> "desde $from"
            r.first == r.last -> "só em ${yearLabel(r.first)}"
            else -> "de $from a ${yearLabel(r.last)}"
        }.replaceFirstChar { it.uppercaseChar() }
    }

    /** Tap in the History tab: select the land under the finger (or the closest small island), tap again to clear. */
    fun historyTap(sx: Float, sy: Float, host: GlobeHost) {
        val d = host.resources.displayMetrics.density
        val tmp = DoubleArray(3)
        var piece = -1
        var at: DoubleArray? = null
        // small places drawn as dots
        var bd = 22.0 * d
        for (e in data.entities) {
            if (!e.dot || e.index in hiddenDots) continue
            host.cam.project(e.lon, e.lat, tmp)
            if (tmp[2] <= 0) continue
            val dist = hypot(tmp[0] - sx, tmp[1] - sy)
            if (dist < bd) { bd = dist; piece = data.firstPieceOf[e.index]; at = doubleArrayOf(e.lon, e.lat) }
        }
        if (at == null) {
            val ll = host.cam.unproject(sx.toDouble(), sy.toDouble())
            val xyz = host.cam.unprojectXYZ(sx.toDouble(), sy.toDouble())
            val hit = host.renderer.hit
            if (ll != null && xyz != null && hit != null) {
                piece = hit.pieceAt(xyz[0], xyz[1], xyz[2]) { true }
                if (piece >= 0) at = doubleArrayOf(ll[0], ll[1])
            }
        }
        if (at == null) { picks.clear() }   // tap on the sea: clear every selection
        else {
            val now = unitAt(at[0], at[1], piece)
            // tapping a selected unit again unselects it (every tap that falls on it); otherwise it is added
            val same = picks.filter { p -> unitAt(p[0], p[1], p[2].toInt()).let { it != null && now != null && it.code == now.code && it.name == now.name } }
            if (same.isNotEmpty()) picks.removeAll(same.toSet())
            else picks += doubleArrayOf(at[0], at[1], piece.toDouble())
        }
        picksVersion++
        styleVersion++
    }

    // ---------- search of every territory ----------
    /** Goes to a territory from the search: the nearest year in which it exists, the globe turned to it and the territory selected. */
    fun goToTerritory(t: GeoData.Territory, host: GlobeHost) {
        // the years of each period nearest to the current one (an old map's period can span thousands of years)
        val cand = ArrayList<Int>()
        for (r in t.years) {
            val c = year.coerceIn(r.first, r.last)
            for (d in 0 until 400) {
                if (c - d < r.first && c + d > r.last) break
                if (c - d >= r.first) cand += c - d
                if (d > 0 && c + d <= r.last) cand += c + d
            }
        }
        val years = cand.sortedBy { kotlin.math.abs(it - year) }
        for (y in years.take(400)) {
            val info = data.yearInfo(y)
            val u = info.units.firstOrNull { it.name == t.name } ?: continue
            val piece = if (info.snap >= 0) {
                val l = Math.toRadians(u.lon); val p = Math.toRadians(u.lat)
                host.renderer.hit?.pieceAt(kotlin.math.cos(p) * kotlin.math.sin(l), kotlin.math.sin(p), kotlin.math.cos(p) * kotlin.math.cos(l)) { true } ?: -1
            } else info.unitOfPiece.indexOfFirst { it == u.code }
            if (y != year) { year = y; jumpTo = y }
            picks.clear(); picks += doubleArrayOf(u.lon, u.lat, piece.toDouble())
            picksVersion++; styleVersion++
            host.flyTo(u.lon, u.lat, host.cam.zoom)
            return
        }
    }

    /** colour of each unit of the year that is in one of the chosen categories (the first chosen wins) */
    private fun filterColors(info: YearInfo): Map<Int, Int> {
        val out = HashMap<Int, Int>()
        for (f in filters) {
            val c = colorOf(f)
            for (i in info.units.indices) if (i !in out && info.units[i].name.isNotEmpty() && f.matches(data, info.units[i], year)) out[i] = c
        }
        return out
    }
    /** how many units of the year are in category [f] */
    fun filterCount(f: Category): Int = if (mode != Mode.HISTORY) 0 else data.yearInfo(year).units.count { it.name.isNotEmpty() && f.matches(data, it, year) }

    private val powerKey = java.util.IdentityHashMap<YearUnit, String>()

    /** colour of each named unit of the year for "por território" / "por potência" (colonies take the colour of who rules them) */
    private fun unitColors(info: YearInfo, night: Boolean, atlas: Boolean, tm: Boolean = false): Map<Int, Int> {
        val out = HashMap<Int, Int>()
        val us = info.units
        val sovereign = us.filter { it.name.isNotEmpty() && it.owner == null }
        for ((i, u) in us.withIndex()) {
            if (u.name.isEmpty()) continue
            var key = u.name
            if (colorMode == ColorMode.POWER) {
                // who rules a unit only depends on the units of its own year, so it is worked out once per unit
                key = powerKey.getOrPut(u) {
                    val rl = rulersOf(u)
                    if (rl.isNotEmpty()) sovereign.firstOrNull { rules(it, u, rl) }?.name ?: rl.first() else u.name
                }
            }
            out[i] = terrColor(key, night, atlas, tm)
        }
        return out
    }

    // ---------- globe style ----------
    private fun colorOf(e: Entity): Int = when {
        mode == Mode.HISTORY && night -> N_LAND
        timemapOn() -> T_LAND
        atlasOn() -> A_LAND
        mode != Mode.GAME -> LAND
        e.id in foundSet -> FOUND
        e.region !in selected -> DIM
        revealed -> MISSED
        else -> LAND
    }

    fun style(dotEntities: IntArray): Style {
        val n = data.pieceIds.size
        val nt = mode == Mode.HISTORY && night
        val tm = timemapOn()
        val at = atlasOn()
        val dim = if (nt) N_DIM else if (tm) T_DIM else if (at) A_DIM else DIM; val lo = if (nt) N_LO else LO; val land = if (nt) N_LAND else if (tm) T_LAND else if (at) A_LAND else LAND
        // the atlas style always colours by territory (or by power when that is chosen); TimeMap colours by power, as that atlas does
        val cm = if (tm && colorMode == ColorMode.NEUTRAL) ColorMode.POWER else if (at && colorMode == ColorMode.NEUTRAL) ColorMode.TERRITORY else colorMode
        val pal = ByteArray(n * 4)
        val units = ByteArray(n * 4)
        val info = if (mode == Mode.HISTORY) data.yearInfo(year) else null
        val pks = if (mode == Mode.HISTORY) picked().map { it.second } else emptyList()
        val pickPieces = HashSet<Int>().also { set -> pks.forEach { set.addAll(it.pieces) } }
        // colonies and occupied land of the selected countries get a softer yellow
        val pickCodes0 = pks.map { it.code }.filter { it >= 0 }.toSet()
        val subCodes = if (info == null || pickCodes0.isEmpty()) emptySet() else {
            val rulers = pickCodes0.mapNotNull { info.units.getOrNull(it) }
            info.units.indices.filter { i -> i !in pickCodes0 && info.units[i].name.isNotEmpty() && rulers.any { r -> rules(r, info.units[i]) } }.toSet()
        }
        val subPieces = if (info != null && info.snap < 0 && subCodes.isNotEmpty()) info.unitOfPiece.indices.filter { info.unitOfPiece[it] in subCodes }.toSet() else emptySet()
        val fcol = if (info != null && filters.isNotEmpty()) filterColors(info) else null
        val ucol = if (info != null && fcol == null && cm != ColorMode.NEUTRAL) unitColors(info, nt, at, tm) else null
        val snapUnits = info?.snapMap?.let { m -> ByteArray(m.size * 4).also { b -> for (i in m.indices) GlobeRenderer.putCode(b, i, m[i]) } }
        for (p in 0 until n) {
            val o = data.pieceOwner[p]
            val unknown = info != null && info.snap < 0 && info.units.getOrNull(info.unitOfPiece.getOrElse(p) { -1 })?.name.isNullOrEmpty()
            val c = if (p in pickPieces) FOUND else if (p in subPieces) SUB else if (unknown) dim
                else if (ucol != null && info!!.snap < 0) ucol[info.unitOfPiece.getOrElse(p) { -1 }] ?: land
                else if (fcol != null && info!!.snap < 0) fcol[info.unitOfPiece.getOrElse(p) { -1 }] ?: lo
                else if (o >= 0) colorOf(data.entities[o]) else land
            pal[p * 4] = ((c shr 16) and 0xFF).toByte(); pal[p * 4 + 1] = ((c shr 8) and 0xFF).toByte()
            pal[p * 4 + 2] = (c and 0xFF).toByte(); pal[p * 4 + 3] = 0xFF.toByte()
            val code = info?.unitOfPiece?.getOrNull(p) ?: if (o >= 0) o else 100000 + p
            GlobeRenderer.putCode(units, p, code)
        }
        val dots = FloatArray(dotEntities.size * 4)
        // old maps: the unit of the map under each dot; a dot the map knows nothing about (an island not yet reached) is hidden
        val oldMap = info != null && info.snap >= 0
        val hidden = HashSet<Int>()
        for ((k, ei) in dotEntities.withIndex()) {
            val fp = data.firstPieceOf[ei]
            val e = data.entities[ei]
            val dc = if (oldMap) info!!.snapMap!!.getOrElse(snapUnitAt(info.snap, e.lon, e.lat)) { -1 } else -1
            if (oldMap && info!!.units.getOrNull(dc)?.name.isNullOrEmpty()) hidden += ei
            val c = if (oldMap) when {
                    dc in pickCodes0 -> FOUND
                    dc in subCodes -> SUB
                    fcol != null -> fcol[dc] ?: lo
                    ucol != null -> ucol[dc] ?: land
                    else -> land
                }
                else if (fp in pickPieces) FOUND else if (fp in subPieces) SUB
                else if (ucol != null && info!!.snap < 0) ucol[info.unitOfPiece.getOrElse(fp) { -1 }] ?: land
                else if (fcol != null && info!!.snap < 0) fcol[info.unitOfPiece.getOrElse(fp) { -1 }] ?: lo
                else colorOf(e)
            dots[k * 4] = ((c shr 16) and 0xFF) / 255f; dots[k * 4 + 1] = ((c shr 8) and 0xFF) / 255f
            dots[k * 4 + 2] = (c and 0xFF) / 255f
            // alpha 0.5 = draw the dot with a strong ring (tapped, not found yet); alpha 0 = not drawn
            dots[k * 4 + 3] = if (ei in hidden) 0f else if (mode == Mode.GAME && e.id == outlineId) 0.5f else 1f
        }
        hiddenDots = hidden
        val sm = info?.snapMap
        val pickCodes = pks.map { it.code }.filter { it >= 0 }.toSet()
        val pickUnits = if (sm != null && pickCodes.isNotEmpty()) sm.indices.filter { sm[it] in pickCodes }.toSet() else emptySet()
        val subUnits = if (sm != null && subCodes.isNotEmpty()) sm.indices.filter { sm[it] in subCodes }.toSet() else emptySet()
        // land with no information on the historical map is drawn dark
        val unknownUnits = if (sm != null && info != null) sm.indices.filter { info.units.getOrNull(sm[it])?.name.isNullOrEmpty() }.toSet() else emptySet()
        val loUnits = if (sm != null && fcol != null) sm.indices.filter { sm[it] !in fcol && it !in unknownUnits }.toSet() else emptySet()
        // before 1946 the colours are fills of the historical map, one draw per colour (chosen categories, or by territory / power)
        val cmap = fcol ?: ucol
        val colorFills = if (sm != null && cmap != null) sm.indices.filter { it !in unknownUnits && cmap[sm[it]] != null }
            .groupBy { cmap.getValue(sm[it]) }
            .map { (c, l) -> l.toSet() to floatArrayOf(((c shr 16) and 0xFF) / 255f, ((c shr 8) and 0xFF) / 255f, (c and 0xFF) / 255f) }
            else emptyList()
        return Style(pal, units, mode == Mode.HISTORY, dots, info?.snap ?: -1, snapUnits, pickUnits, subUnits, unknownUnits,
            if (mode == Mode.GAME) outline else null, emptySet(), loUnits, nt, mode == Mode.HISTORY && approxYear(), colorFills, at, tm)
    }

    // ---------- labels ----------
    fun labelMode() = when {
        mode == Mode.HISTORY -> 2
        mode == Mode.GAME && revealed -> 1
        else -> 0
    }

    // "Inglaterra (disputada; guerra civil)" shows as "Inglaterra" with "Disputada; guerra civil" on a line below
    private fun splitName(n: String): Pair<String, String?> {
        val i = n.indexOf(" (")
        if (i <= 0 || !n.endsWith(")")) return n to null
        return n.substring(0, i) to n.substring(i + 2, n.length - 1).replaceFirstChar { it.uppercaseChar() }
    }

    /** History label: the years the map gives this name around the chosen year, like an atlas ("1822–1889", "1949–", "até 1806").
     *  A start the map cannot vouch for (the old maps, the first year of the ruler, the first year of today's map) is left out;
     *  generic names (peoples, "Povos indígenas") get no years. The years follow the name without its note in brackets. */
    private val yearsByBase: Map<String, List<IntRange>> by lazy {
        val m = HashMap<String, ArrayList<IntRange>>()
        for (t in data.territories) m.getOrPut(splitName(t.name).first) { ArrayList() } += t.years
        m.mapValues { (_, l) ->
            val out = ArrayList<IntRange>()
            for (r in l.sortedBy { it.first }) {
                val last = out.lastOrNull()
                if (last != null && r.first <= last.last + 1) out[out.size - 1] = last.first..maxOf(last.last, r.last) else out += r
            }
            out
        }
    }
    private fun yearsOf(name: String): String? {
        if (GENERIC.containsMatchIn(name)) return null
        val r = yearsByBase[splitName(name).first]?.firstOrNull { year in it } ?: return null
        val startKnown = r.first > data.yearlyFrom && r.first != data.modernFrom
        val ongoing = r.last >= data.histTo
        return when {
            startKnown && ongoing -> "${yearLabel(r.first)}–"
            startKnown && r.first == r.last -> yearLabel(r.first)
            startKnown -> "${yearLabel(r.first)}–${yearLabel(r.last)}"
            !ongoing && r.last >= data.yearlyFrom -> "até ${yearLabel(r.last)}"
            else -> null
        }
    }

    private var labelKey: Triple<Int, Int, Boolean>? = null
    private var labelCache: List<LabelItem> = emptyList()

    fun labels(): List<LabelItem> {
        when (mode) {
            Mode.START -> return emptyList()
            Mode.HISTORY -> {
                // asked for on every frame of the globe: built again only when the year, the selection or the switch change
                val key = Triple(year, picksVersion, histLabels)
                if (key == labelKey) return labelCache
                val info = data.yearInfo(year)
                val out = ArrayList<LabelItem>()
                val pks = picked()
                // a selected unit's title moves to where it was tapped (and comes back when it is unselected)
                pks.forEachIndexed { i, (p, pk) ->
                    // the card says the rest: the label on the globe is only the name
                    out += LabelItem("pick$i", splitName(pk.name).first, pk.flag, p[0], p[1], 0.0, true, top = true, missed = false)
                }
                val pickedCodes = pks.map { it.second.code }.toSet()
                if (histLabels) info.units.filterIndexed { i, u -> u.name.isNotEmpty() && i !in pickedCodes }
                    .sortedWith(compareByDescending<YearUnit> { it.historical }.thenByDescending { it.sr })
                    .forEach { val (base, note) = splitName(it.name); out += LabelItem(it.key, base, it.flag, it.lon, it.lat, it.sr, it.dot, top = false, missed = it.historical, sub = note, years = yearsOf(it.name)) }
                labelKey = key; labelCache = out
                return out
            }
            Mode.GAME -> {
                val now = SystemClock.elapsedRealtime()
                val pin = if (pinned != null && now < pinnedUntil) pinned else null
                val recent = if (!revealed && now < recentUntil) found.lastOrNull() else null
                // while playing only the latest find (for a moment) and tapped countries are labelled
                val pool = if (revealed) data.entities.filter { it.region in selected }.map { it.id } else emptyList()
                val out = ArrayList<LabelItem>()
                fun add(id: String, top: Boolean) {
                    val e = data.byId.getValue(id)
                    out += LabelItem(e.id, e.name, e.flag, e.lon, e.lat, e.sr, e.dot, top, missed = revealed && id !in foundSet)
                }
                if (pin != null) add(pin, true)
                if (recent != null && recent != pin) add(recent, true)
                pool.filter { it != pin && it != recent }
                    .sortedByDescending { data.byId.getValue(it).area }
                    .forEach { add(it, false) }
                return out
            }
        }
    }

    // ---------- persistence ----------
    fun save() {
        if (mode != Mode.GAME) return
        val o = JSONObject()
            .put("selected", JSONArray(selected.toList()))
            .put("found", JSONArray(found.toList()))
            .put("elapsed", elapsed())
            .put("finished", finished).put("practice", practice).put("revealed", revealed)
        prefs.edit().putString("game", o.toString()).apply()
    }

    fun restore() {
        val s = prefs.getString("game", null) ?: return
        try {
            val o = JSONObject(s)
            val sel = o.getJSONArray("selected")
            selected = List(sel.length()) { sel.getString(it) }.toSet()
            val f = o.getJSONArray("found")
            found.clear(); foundSet.clear()
            for (i in 0 until f.length()) { val id = f.getString(i); if (data.byId.containsKey(id)) { found += id; foundSet += id } }
            elapsedBase = o.optLong("elapsed", 0)
            finished = o.optBoolean("finished"); practice = o.optBoolean("practice"); revealed = o.optBoolean("revealed")
            running = !finished && !practice; runStart = SystemClock.elapsedRealtime()
            mode = Mode.GAME
            styleVersion++
        } catch (_: Exception) {
            prefs.edit().remove("game").apply()
        }
    }
}
