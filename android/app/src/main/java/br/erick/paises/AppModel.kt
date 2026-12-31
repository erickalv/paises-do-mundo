package br.erick.paises

import androidx.compose.runtime.mutableFloatStateOf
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

/** softer yellow: colonies, dependencies and occupied land of a selected country (History tab) */
private const val UNKNOWN = "Sem informação neste mapa"
/** filter by category (History tab): the territories outside every chosen category */
/** how many categories can be coloured at once (the colours are the theme's: Theme.cats) */
const val MAX_CATS = 8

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
    "Dinamarca" to listOf("Dinamarca-Noruega"), "Noruega" to listOf("Dinamarca-Noruega"), "França" to listOf("Reino da França", "República Francesa", "Império Francês", "França de Vichy"),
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

/** 1260–1294: the four khanates (Yuan, Golden Horde, Ilkhanate, Chagatai) were parts of one Mongol Empire (issue #40, Erick, 14/dez):
 *  they share a colour and "pertence a Império Mongol". Wikipedia: Mongol Empire (after Möngke's death in 1259 it split into four, nominally under the Great Khan). */
private val MONGOL_KHANATES = setOf("Dinastia Yuan", "Horda de Ouro", "Ilcanato", "Canato de Chagatai")
private fun mongolOwner(name: String, year: Int): String? = if (year in 1260..1294 && name in MONGOL_KHANATES) "Império Mongol" else null

private fun rgba(c: Int) = floatArrayOf((c shr 16 and 0xFF) / 255f, (c shr 8 and 0xFF) / 255f, (c and 0xFF) / 255f, (c ushr 24) / 255f)
private fun argb(f: FloatArray): Int = 0xFF shl 24 or ((f[0] * 255 + .5f).toInt() shl 16) or ((f[1] * 255 + .5f).toInt() shl 8) or (f[2] * 255 + .5f).toInt()
private fun terrColor(key: String): Int = ui.land[Math.floorMod(key.hashCode(), ui.land.size)]
/** one of five shades of [c], always the same for a name: the states inside an empire (tools/temas/confere_cores.py knows them) */
private fun tone(c: Int, name: String): Int {
    val k = (Math.floorMod(name.hashCode(), 5) - 2) * 0.09f
    fun mix(shift: Int): Int { val v = c shr shift and 0xFF; return (if (k >= 0) v + (255 - v) * k else v * (1 + k)).toInt() shl shift }
    return (c and (0xFF shl 24)) or mix(16) or mix(8) or mix(0)
}
/** codes of a whole empire, away from the ones of the units */
private const val WHOLE_CODE = 2_000_000
/** the middle of an empire and points around it, up to 3 degrees away: the middle can fall in an enclave or in a gulf */
private val AROUND = listOf(0.0 to 0.0) + (1..3).flatMap { r -> listOf(1 to 0, -1 to 0, 0 to 1, 0 to -1, 1 to 1, -1 to 1, 1 to -1, -1 to -1).map { (a, b) -> a * r.toDouble() to b * r.toDouble() } }
/** globe zoom from which the states of an empire have their own colours and names */
private const val CLOSE_ZOOM = 5.0
private fun groupColor(g: Group): Int = ui.land[Math.floorMod(g.color, ui.land.size)]
private const val MISSED = 0xFFE58F7E.toInt()
/** an event stays on the map for this many years (the year itself included) */
const val EVENT_SPAN = 25
/** at most this many events are offered to the globe at once (the most important; the globe then drops the ones that overlap) */
const val MAX_EVENTS = 400
/** names of peoples and unnamed lands: no years under them */
private val GENERIC = Regex("^(Povos|Caçadores|Terras|Tribos|Clãs|Nômades|Pastores|Agricultores)|[Pp]ovos|indígenas|nativos|tribos")
/** A category of the History filter: a group ("Forma de Estado") and a label ("Reino"); test(data, unit name, year) */
class Category(val group: String, val label: String, val unitTest: ((YearUnit, Int) -> Boolean)? = null,
               /** false in the years when the list of "Classificar" leaves the category out (null: always listed) */
               val present: ((Int) -> Boolean)? = null, val test: (GeoData, String, Int) -> Boolean) {
    val id get() = "$group|$label"
    /** true when [u], a unit of [year], is in this category */
    fun matches(data: GeoData, u: YearUnit, year: Int): Boolean = unitTest?.invoke(u, year) ?: test(data, u.name, year)
}

/** The classification lists are generic (Erick, 9 and 30/dez/2026): as few options as possible, each variant in its base category
 *  ("Canato vassalo" -> "Canato", "Território rebelde" -> "Em disputa ou em guerra") and what empire a state is in is its own group ("Impérios e uniões").
 *  Only the category changes: the panel of a territory keeps its own text. A rule matches the start of the text (before any
 *  bracket); the first one wins, and a text that no rule knows stays as its own option. */
private class Kind(val label: String, val form: Boolean, starts: String) { val re = Regex("^($starts)") }
private val MIXED_HRE = setOf("Estados do Sacro Império", "Terras do Sacro Império", "Territórios do Sacro Império Romano")
private val KINDS: List<Kind> = buildList {
    // dependencies and situations (who rules them: the group "Territórios controlados por")
    fun dep(label: String, starts: String) = add(Kind(label, false, starts))
    fun form(label: String, starts: String) = add(Kind(label, true, starts))
    // exceptions to the broad "Província…" and "Território…" rules below
    dep("Colônia", "Província colonial")
    form("Povos, tribos e chefias", "Território tribal")
    dep("Território ocupado", "Guarnição|Território ocupado|Território autônomo ocupado|Ocupação|Território sob administração|Cidade sob ocupação|Regência sob ocupação")
    dep("Em disputa ou em guerra", "Território (disputado|dividido|partilhado|em )|Terras disputadas|Região disputada|Zona de guerra|País em guerra|Território rebelde|Resistência|Território austracista|Território sitiado")
    dep("Governo rebelde ou rival", "Governo (rebelde|rival|em guerra|de guerra|realista|provincial em revolta)|Regime rival|Rebelião|Revolta|Estado rebelde|Cantão rebelde|Corte imperial|Império rebelde|Reino rebelde")
    dep("Governo de fato ou provisório", "Governo (de |provisório|militar|revolucionário|autônomo|cossaco|próprio|regional|religioso de fato|seljúcida|um )|Governos locais|Conquista|Administração (militar|provisória)|Governo árabe")
    dep("Sem reconhecimento pleno", "Estado (com reconhecimento|parcialmente|sem reconhecimento)")
    dep("Protetorado", "Protetorado")
    dep("Mandato ou administração externa", "Território (sob|administrado|da Liga)|Condomínio")
    dep("Estado vassalo ou fantoche", "Estado (vassalo|tributário|fantoche|satélite|principesco|autônomo sob)|Governo vassalo|Quedivato|Hetmanato|Regência|Território tributário|Chefia tributária|Xanato vassalo")
    dep("Província ou região autônoma", "Província|Região|Eialete|Paxalato|Departamento|Território autônomo|País constituinte|Parte d")
    dep("Colônia", "Colônia|Assentamento|Entreposto|Feitoria|Fortes|Fortaleza|Praça|Praças|Posto|Postos|Base naval|Concessão|Território de companhia|Companhia|Possessão|Vice-reino|Capitania|Governação")
    dep("Território sem governo", "Território (sem soberano|desabitado|neutro|reservado|reivindicado|de bucaneiros)|Terra sem governo|Terra não reivindicada|Terra neutra|Sem governo|Ilha sem|Ilhas|Pesqueiros|Reserva|Zona internacional")
    dep("Território dependente", "Bantustão|Território|Territórios|Dependência|Coletividade|Commonwealth|Municípios|Propriedade|Zona do canal|Área de base|Estado associado|Estado livre associado|Domínio do |Domínios de um vassalo|Domínios do rei|Terras d")
    // forms of state: each variant in its base designation
    form("Povos, tribos e chefias", "Oásis|Povo|Povos|Tribos|Chefia|Chefias|Chefaturas|Nação|Confederação (de chefias|de povos|tribal)|Confederações tribais|Reinos (e chefias|e povos|locais|hauçás|e senhorios)|Comunidades|Aldeias|Terra livre|Principados tribais|Principado tribal|Emirado tribal")
    form("Confederação ou federação", "Confederação|Federação|Liga|Aliança")
    form("Estado religioso", "Principado eclesiástico|Principado-(b|B)ispado|Bispado|Arcebispado|Abadia|Teocracia|Estado (papal|de ordem|dervixe)|Estados da cruzada|Ordem religiosa|Governo religioso|Movimento religioso")
    form("República", "República|Repúblicas|Comunidade")
    form("Cidade-Estado", "Cidade|Cidades|Comuna|Comunas|Altepetl")
    form("Império", "Império|Czarado")
    form("Reino", "Reino|Reinos|Juizado|Dinastia|Conjunto de reinos")
    form("Principado", "Reitorado|Eleitorado|Principado|Principados|Grão-(p|P)rincipado|Despotado|Despotados|Nababado|Banato|Voivodados|Coprincipado")
    form("Ducado", "Ducado|Ducados|Grão-ducado|Conjunto de ducados|Arquiducado")
    form("Condado", "Condado|Condados|Viscondado|Delfinado")
    form("Marquesado", "Marquesado|Marca|Margraviato|Landgraviato|Burgraviato")
    form("Senhorio", "Senhorio|Senhorios|Domínio de fato|Domínio feudal|Domínio imperial|Domínios feudais|Feudos")
    form("Califado", "Califado")
    form("Sultanato", "Sultanato|Sultanatos")
    form("Emirado", "Emirado|Emirados|Xeicados|Xerifado|Atabegado|Beilhique|Taifa")
    form("Imamato", "Imamato")
    form("Canato", "Canato|Canatos")
    form("Monarquia", "Monarquia|Monarquias|Domínio|Domínios|Xogunato")
    form("Estado independente", "Estado|Estados")
}
/** the base category of a form of state [v] (leaders.json "t") */
internal fun kindBase(v: String): String {
    if (v in MIXED_HRE) return ""   // lands of many forms: only their empire says something
    // "Ducado do Sacro Império Romano" is a duchy; the Empire is in the group "Impérios e uniões"
    val x = v.substringBefore(" (").substringBefore(" do Sacro Império").substringBefore(" no Sacro Império").trim()   // "Colônia (entreposto português)" and "Colônia" are one category
    return KINDS.firstOrNull { it.re.containsMatchIn(x) }?.label ?: x
}
internal fun sysBase(v: String) = GENERIC_SYS[v] ?: v
private val GENERIC_SYS: Map<String, String> = buildMap {
    fun m(v: String, vararg ks: String) = ks.forEach { put(it, v) }
    m("Monarquia constitucional", "Monarquia dual", "Monarquia")
    m("Regime personalista", "Ditadura de Antonescu", "Ditadura de Gómez", "Ditadura de Metaxas", "Ditadura de Porfirio Díaz",
        "Ditadura de Primo de Rivera", "Ditadura de Reza Xá", "Ditadura de Trujillo", "Ditadura dos Somoza", "Ditadura franquista",
        "Ditadura do Estado Novo", "Regime autoritário (Sanacja)", "Regime autoritário de Päts", "Regime autoritário de Smetona",
        "Regime autoritário de Ulmanis", "Regência autoritária de Horthy", "Ditadura real", "Ditadura real de Carol II")
    m("Ditadura militar", "Ditadura militar personalista", "Governo civil sob tutela militar")
    m("Ditadura fascista", "Ditadura austrofascista", "Ditadura nazista")
    m("Governo provisório", "Governo provisório militar", "Governo provisório e constitucional de Vargas", "Governo revolucionário")
    m("Partido único", "Partido único do Kuomintang")
    m("Regime de partido dominante", "Regime de partido dominante com militares", "Regime de partido dominante personalista", "Regime de partido e militares")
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

internal const val BIG_GROUP = "Grandes grupos"
internal const val RELIGION_GROUP = "Religião"
internal const val EMPIRES_GROUP = "Impérios e uniões"
internal const val POWERS_GROUP = "Territórios controlados por"

/** the groups of the "Categorias" sheet in the order the app comes with; Opções > Ordem das categorias changes it */
internal val DEFAULT_GROUP_ORDER = listOf(BIG_GROUP, EMPIRES_GROUP, RELIGION_GROUP, "Forma de Estado", "Dependência e situação",
    POWERS_GROUP, "Sistema de governo", "Regime")

/** The categories of the History filter, in groups ("listas de listas"), from every form of state and system of government in the data. */
fun categoryGroups(data: GeoData): List<Pair<String, List<Category>>> {
    fun t(d: GeoData, n: String, y: Int) = d.kindOf(n, y) ?: ""
    fun g(d: GeoData, n: String, y: Int) = d.systemOf(n, y) ?: ""
    val big = BIG_GROUP
    val bigs = listOf(
        Category(big, "Monarquias") { d, n, y -> MON_RE.containsMatchIn(t(d, n, y)) || g(d, n, y).contains("onarquia") },
        Category(big, "Repúblicas") { d, n, y -> t(d, n, y).startsWith("República") },
        Category(big, "Democracias") { d, n, y -> g(d, n, y).let { it.contains("emocracia") || it.contains("parlamentarista") } },
        Category(big, "Ditaduras e regimes autoritários") { d, n, y -> DICT_RE.containsMatchIn(g(d, n, y)) || g(d, n, y).contains("absoluta") },
        Category(big, "Regimes comunistas") { d, n, y -> g(d, n, y).contains("comunista") || t(d, n, y).contains("soviética") },
        Category(big, "Colônias e territórios dependentes") { d, n, y -> DEP_RE.containsMatchIn(t(d, n, y)) },
        Category(big, "Ocupados, em guerra ou disputados") { d, n, y -> WAR_RE.containsMatchIn(t(d, n, y)) },
    )
    fun isForm(b: String) = KINDS.firstOrNull { it.label == b }?.form ?: FORM_RE.containsMatchIn(b)
    val ts = data.valuesOf("t").map { kindBase(it) }.filter { it.isNotEmpty() }.toSortedSet(); val gs = data.valuesOf("g").map { sysBase(it) }.toSortedSet()
    fun byT(grp: String, v: String) = Category(grp, v) { d, n, y -> d.kindOf(n, y)?.let { kindBase(it) } == v }
    fun byG(grp: String, v: String) = Category(grp, v) { d, n, y -> d.systemOf(n, y)?.let { sysBase(it) } == v }
    val ctl = POWERS_GROUP
    val ctls = POWERS.map { (label, names) -> Category(ctl, label, unitTest = { u, _ -> rulersOf(u).any { it in names } }) { _, _, _ -> false } }
    val emp = EMPIRES_GROUP
    val empires = data.allGroups.all.groupBy { it.name }.toSortedMap().map { (name, gs) ->
        // the group counts in a year as on the map and the card: two territories or more
        val shown = java.util.concurrent.ConcurrentHashMap<Int, List<Group>>()
        fun on(y: Int) = shown.getOrPut(y) {
            gs.filter { g -> if (g.link) data.unitsOn(y).count { g.has(it.name, y) } > 1 else g in data.allEmpiresOn(y) }
        }
        Category(emp, name, unitTest = { u, y -> on(y).any { it.has(u.name, y) || it.hasPart(u.name, y) } }, present = { y -> on(y).isNotEmpty() }) { _, _, _ -> false }
    }
    // religion of the state (official, or of the ruler); in colonies and provinces, of most of the people (assets/religion.json)
    val rel = RELIGION_GROUP
    val rs = data.religionValues()
    val rels = buildList {
        for ((fam, pre) in listOf("Cristianismo (todas as igrejas)" to "Cristianismo", "Islã (todos os ramos)" to "Islã"))
            if (rs.count { it.startsWith(pre) } > 1) add(Category(rel, fam) { d, n, y -> d.religionOf(n, y)?.startsWith(pre) == true })
        for (v in rs) add(Category(rel, v) { d, n, y -> d.religionOf(n, y) == v })
    }
    return listOf(
        big to bigs,
        emp to empires,
        rel to rels,
        "Forma de Estado" to ts.filter { isForm(it) }.map { byT("Forma de Estado", it) },
        "Dependência e situação" to ts.filter { !isForm(it) }.map { byT("Dependência e situação", it) },
        ctl to ctls,
        "Sistema de governo" to gs.filter { SYS_RE.containsMatchIn(it) }.map { byG("Sistema de governo", it) },
        "Regime" to gs.filter { !SYS_RE.containsMatchIn(it) }.map { byG("Regime", it) },
    ).filter { it.second.isNotEmpty() }
}

class AppModel(val data: GeoData, private val prefs: SharedPreferences, private val allCities: List<City> = emptyList(), private val allEvents: List<HistEvent> = emptyList()) {
    var mode by mutableStateOf(Mode.START)
    var selected by mutableStateOf(REGIONS.map { it.first }.toSet())
    /** how far the game goes: index in LEVELS */
    var level by mutableStateOf(prefs.getInt("level", 0).coerceIn(0, LEVELS.lastIndex))
        private set
    fun pickLevel(l: Int) { historyPending = false; level = l; prefs.edit().putInt("level", l).apply() }
    /** what the game asks for */
    var quiz by mutableStateOf(Quiz.entries.getOrElse(prefs.getInt("quiz", 0)) { Quiz.NAMES })
        private set
    fun pickQuiz(q: Quiz) { historyPending = false; quiz = q; prefs.edit().putInt("quiz", q.ordinal).apply() }
    /** whether this way of playing has a clue for the place */
    private fun asks(e: Entity) = when (quiz) {
        Quiz.NAMES -> true
        Quiz.FLAGS -> e.flag != "blank" && e.id !in SAME_FLAG
        Quiz.CAPITALS -> e.id in data.capitals
        Quiz.SHAPES -> !e.dot
    }
    /** the places of this game: in a chosen region, within the level and with a clue */
    fun plays(e: Entity) = e.region in selected && levelOf(e.id) <= level && asks(e)
    fun countAt(l: Int) = data.entities.count { levelOf(it.id) <= l && asks(it) }
    /** clue games: the place asked now, and the ones still to come (the first is the one asked) */
    var target by mutableStateOf<String?>(null)
        private set
    private val queue = ArrayDeque<String>()
    /** counts the clues shown */
    var clueNo by mutableIntStateOf(0)
        private set
    private fun ask() { target = queue.firstOrNull(); clueNo++; clearOutline() }   // no outline left from the last clue
    /** the answer for the clue: the small dot under the finger or the land under it, whichever is right */
    fun tapAnswer(dotOrLand: String, sx: Float, sy: Float, host: GlobeHost): String? {
        val asked = target ?: return null
        return listOfNotNull(dotOrLand, landAt(sx, sy, host, data.entities.filter { plays(it) }.map { it.id }.toSet()))
            .firstOrNull { answers(asked, data.byId.getValue(it)) }
    }
    private fun deal(order: List<String> = emptyList()) {
        queue.clear()
        if (quiz != Quiz.NAMES) {
            val left = data.entities.filter { plays(it) && it.id !in foundSet }.map { it.id }.toSet()
            // a saved game keeps its order; what it did not have goes to the end
            queue.addAll(order.filter { it in left })
            queue.addAll((left - queue.toSet()).shuffled())
        }
        ask()
    }
    /** leaves this one for later */
    fun skip() {
        if (queue.size > 1) queue.addLast(queue.removeFirst())
        ask()
        toast = null
        save()
    }
    /** practice: says which place it was and goes to the next */
    fun answer(): Entity? {
        val e = data.byId[target] ?: return null
        skip()
        toast = ToastMsg("Era ${e.name}", ToastKind.WARN)
        pinned = e.id; pinnedUntil = SystemClock.elapsedRealtime() + 3500
        return e
    }
    private fun answers(asked: String, e: Entity) = e.id == asked ||
        (quiz == Quiz.FLAGS && TWIN_FLAGS.any { asked in it && e.id in it }) ||
        (quiz == Quiz.CAPITALS && data.capitals[e.id] == data.capitals[asked])
    val found = mutableStateListOf<String>()
    private val foundSet = HashSet<String>()
    var practice by mutableStateOf(false)
    var revealed by mutableStateOf(false)
    /** History tab: eye open = every name on the map; closed = only the places the user taps */
    var histLabels by mutableStateOf(prefs.getBoolean("histLabels", true))
    fun toggleHistLabels() { histLabels = !histLabels; prefs.edit().putBoolean("histLabels", histLabels).apply() }
    /** History tab: a small flag above each territory's name (an option; flags are otherwise only for the game and the tapped place) */
    var histFlags by mutableStateOf(prefs.getBoolean("histFlags", true))
    fun toggleHistFlags() { histFlags = !histFlags; prefs.edit().putBoolean("histFlags", histFlags).apply() }
    /** History tab: colour of the land (neutral, one colour per territory, or the colour of the power that rules it) */
    init { ui = themeById(prefs.getString("theme", null)) }
    /** History tab: one colour per territory; over the satellite photo the land stays as in the photo */
    private val colorLand get() = ui.photo == null
    fun pickTheme(t: Theme) { ui = t; prefs.edit().putString("theme", t.id).apply(); styleVersion++ }
    // History tab: borders that the source map marks as approximate are always drawn dashed (approxYear)
    /** true when the map of the year has approximate borders in the source: historical-basemaps marks every border of
     *  its maps before 1900 (used here up to 1899) with BORDERPRECISION 1 and every border from 1900 on with 3 */
    fun approxYear(y: Int = year): Boolean { val i = data.yearInfo(y); return i.snap >= 0 && data.snapYears[i.snap] < 1900 }
    /** History tab: layer of cities, each shown from the year it was founded (assets/cities.json, years checked on Wikipedia) */
    var showCities by mutableStateOf(prefs.getBoolean("cities", false))
    fun toggleCities() { showCities = !showCities; prefs.edit().putBoolean("cities", showCities).apply(); cityKey = Int.MIN_VALUE }
    // the layers are asked for on every frame of the globe: the lists are kept while the year stays the same
    private var cityKey = Int.MIN_VALUE
    private var cityCache: List<City> = emptyList()
    /** History tab: ancient places of the Pleiades gazetteer (settlements, ports, forts, temples...), shown for the period they are attested */
    var showPlaces by mutableStateOf(prefs.getBoolean("places", false))
    fun togglePlaces() { showPlaces = !showPlaces; prefs.edit().putBoolean("places", showPlaces).apply(); cityKey = Int.MIN_VALUE }
    fun cities(): List<City> {
        if (mode != Mode.HISTORY || !(showCities || showPlaces)) return emptyList()
        if (cityKey != year) {
            cityKey = year
            // cities first: they win the room when labels overlap
            cityCache = allCities.filter { (if (it.place) showPlaces else showCities) && it.year <= year && year <= it.end }.sortedBy { it.place }
        }
        return cityCache
    }
    /** History tab: layer of historical events of the last [EVENT_SPAN] years up to the chosen one (on an old map's stop, the years of that map) */
    var showEvents by mutableStateOf(prefs.getBoolean("events", false))
    fun toggleEvents() { showEvents = !showEvents; prefs.edit().putBoolean("events", showEvents).apply() }
    /** level of detail (0 few ... 4 all): how many events the globe shows (more the closer the view), and from which zoom cities and places */
    var eventDetail by mutableIntStateOf(prefs.getInt("eventDetail", 3).coerceIn(0, 4))
    fun chooseEventDetail(v: Int) { eventDetail = v.coerceIn(0, 4); prefs.edit().putInt("eventDetail", eventDetail).apply() }
    /** kinds of event the person switched off in the layers sheet */
    var hiddenKinds by mutableStateOf((prefs.getString("evHidden", "pol,mil,dip,soc,dis,pes,esp,_") ?: "").split(',').filter { it.isNotEmpty() }.map { if (it == "_") "" else it }.toSet())
        private set
    fun toggleKind(k: String) {
        hiddenKinds = if (k in hiddenKinds) hiddenKinds - k else hiddenKinds + k
        prefs.edit().putString("evHidden", hiddenKinds.joinToString(",") { it.ifEmpty { "_" } }).apply()
        eventKey = Int.MIN_VALUE
    }
    private var eventKey = Int.MIN_VALUE
    private var eventCache: List<HistEvent> = emptyList()
    /** sorted by importance, the chosen year's counting more, then newest (the order they are drawn in: earlier ones win the room) */
    fun events(): List<HistEvent> {
        if (mode != Mode.HISTORY || !showEvents) return emptyList()
        if (eventKey != year) {
            eventKey = year
            // an old map or a stop of 10 or 100 years stands for many years: it shows the events of all of them, all bright
            val stop = rulerItems[rulerIndex(year)].takeIf { it.last > it.first && year in it }
            val span = stop ?: (year - EVENT_SPAN + 1)..year
            eventCache = allEvents.filter { it.year in span && it.kind !in hiddenKinds }
                .map { it.at(recent = stop != null || it.year == year, chosen = stop == null && it.year == year) }
                // over the cap, none of the chosen year is left out; then by importance (below "Todos" the globe keeps only the first ones)
                .sortedWith(compareByDescending<HistEvent> { it.chosen }.thenByDescending { it.score })
                .take(MAX_EVENTS)
                .sortedWith(compareByDescending<HistEvent> { it.score }.thenByDescending { it.year })
        }
        return eventCache
    }
    /** History tab: ruler cards on the map, as in the TimeMap atlas (head of state and head of government, title, years, portrait) */
    /** Opções: the states of an empire shown as one territory from afar (recommended), or each one by itself */
    var groupEmpires by mutableStateOf(!prefs.getBoolean("separate", false))
        private set
    init { data.separateStates(!groupEmpires) }
    fun toggleGroupEmpires() {
        groupEmpires = !groupEmpires
        prefs.edit().putBoolean("separate", !groupEmpires).apply()
        data.separateStates(!groupEmpires)
        routes.clear(); depRoutes.clear()
        // before the History is read, opening it sets this: reading the map here would stop the screen
        if (historyReady) data.map2?.apart = !groupEmpires
        labelCache.clear()
        leaderKey = Int.MIN_VALUE
        wholeGroup = null
        picksVersion++; styleVersion++
    }
    var showLeaders by mutableStateOf(prefs.getBoolean("leaders", false))
    fun toggleLeaders() { showLeaders = !showLeaders; prefs.edit().putBoolean("leaders", showLeaders).apply() }
    private var leaderKey = Int.MIN_VALUE
    private var leaderCache: List<LeaderCard> = emptyList()
    /** biggest territories first (the order they are drawn in) */
    fun leaders(): List<LeaderCard> {
        if (mode != Mode.HISTORY || !showLeaders || !listsReady) return emptyList()
        if (leaderKey != year) {
            leaderKey = year
            val units = data.unitsOn(year).sortedByDescending { it.sr }
            leaderCache = units.mapNotNull { u ->
                val people = listOfNotNull(person(u.name, "h"), person(u.name, "l"))
                if (people.isEmpty()) null else LeaderCard(people, splitName(u.name).first, u.lon, u.lat, u.sr)
            }.take(80)
        }
        return leaderCache
    }
    /** head of state (when someone else) and effective ruler of a territory in the chosen year, for the card of the place */
    fun rulers(unit: String): List<LeaderPerson> = listOfNotNull(person(unit, "h"), person(unit, "l"))
    /** the ruler whose card is open (portrait, title and years go with the event card of kind "lead") */
    var openPerson: LeaderPerson? = null
        private set
    fun openLeader(p: LeaderPerson, place: String, lon: Double, lat: Double) {
        openPerson = p
        eventCard = HistEvent(p.name, year, lon, lat, true, "lead", p.wiki, place)
    }
    /** the ruler reached by an arrow of the card; [regime] is set when the arrow leaves the regime (another name on the map) */
    class Neighbour(val name: String, val year: Int, val unit: String, val key: String, val regime: String?)

    /** who held the same post just before ([after] false) or just after [p]. Where the regime ends, the ruler of the one that
     *  takes its place; none where the data has a gap or the succession is not one to one */
    fun neighbour(p: LeaderPerson, after: Boolean): Neighbour? {
        val spans = data.leaderSpans(p.unit, p.key)
        var i = spans.indexOfFirst { p.first == it.first && p.last == it.second }
        if (i < 0) return null
        while (true) {
            val here = spans[i]
            val next = spans.getOrNull(if (after) i + 1 else i - 1)
            if (next == null || (if (after) next.first != yearBeside(here.second, true) else next.second != yearBeside(here.first, false)))
                return acrossRegimes(p, after, if (after) here.second else here.first)
            if (next.third != p.name) {
                val y = if (after) next.first else next.second
                return if (next.third.isBlank() || next.third == "-" || y < data.histFrom || y > data.histTo) null
                    else Neighbour(next.third, y, p.unit, p.key, null)
            }
            i += if (after) 1 else -1
        }
    }

    /** the year after or before [y]: there is no year 0 */
    private fun yearBeside(y: Int, after: Boolean): Int = (if (after) y + 1 else y - 1).let { if (it == 0) (if (after) 1 else -1) else it }

    /** The regime next to [p.unit] on the other side of year [edge]. Only a plain change of regime counts: the old name is
     *  gone from the map, the new one was not on it before, and they hold about the same land. A country split, united or
     *  taken by a neighbour has no single successor, so there is none. */
    private fun acrossRegimes(p: LeaderPerson, after: Boolean, edge: Int): Neighbour? {
        val y = yearBeside(edge, after)
        if (y < data.histFrom || y > data.histTo) return null
        // the ones checked one by one come first
        for ((old, new) in SUCCESSIONS) {
            if ((if (after) old else new) != p.unit) continue
            val other = if (after) new else old
            if (data.unitsOn(y).any { it.name == other }) rulerOf(other, p.key, y)?.let { return it }
        }
        val from = data.unitsOn(edge).filter { it.name == p.unit }
        val main = from.maxByOrNull { it.sr } ?: return null
        val there = data.unitsOn(y)
        if (there.any { it.name == p.unit }) return null   // still there: the data just stops
        val name = unitAt(main.lon, main.lat, -1, y)?.takeIf { it.known }?.name ?: return null
        if (data.unitsOn(edge).any { it.name == name }) return null
        val ratio = there.filter { it.name == name }.sumOf { it.sr } / from.sumOf { it.sr }
        if (ratio !in 0.65..1.5) return null
        return rulerOf(name, p.key, y)
    }

    /** who held the post [key] of [unit] in year [y], as the other side of a change of regime */
    private fun rulerOf(unit: String, key: String, y: Int): Neighbour? {
        // a head of state may give way to a regime where the one in power is also that
        for (k in if (key == "h") listOf("h", "l") else listOf(key)) {
            val who = data.leaderSpans(unit, k).firstOrNull { y >= it.first && y <= it.second }?.third ?: continue
            if (who.isNotBlank() && who != "-") return Neighbour(who, y, unit, k, unit.substringBefore(" ("))
        }
        return null
    }

    /** the card of the ruler before or after the open one: the map goes to their year */
    fun openNeighbour(after: Boolean) {
        val p = openPerson ?: return
        val card = eventCard ?: return
        val n = neighbour(p, after) ?: return
        playing = false
        year = n.year; jumpTo = n.year
        person(n.unit, n.key)?.let { openLeader(it, n.regime ?: card.place.orEmpty(), card.lon, card.lat) }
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
        return LeaderPerson(who, title, years, photo, wiki, unit, key, y0, y1)
    }
    /** History tab: the sheet "Hoje na história" (events of today's day and month, any year) */
    var todayOpen by mutableStateOf(false)
    fun todayEvents(d: java.time.LocalDate): List<HistEvent> {
        val key = d.monthValue * 100 + d.dayOfMonth
        return allEvents.filter { it.day == key }.sortedByDescending { it.prio }.take(80).sortedBy { it.year }
    }
    fun openTodayEvent(e: HistEvent, host: GlobeHost) {
        todayOpen = false
        if (e.year != year) { year = e.year; jumpTo = e.year }
        eventCard = e.at(true)
        host.flyTo(e.lon, e.lat, host.cam.zoom)
    }
    /** History tab: the sheet "Viagens" (journeys drawn on the globe) and the one being played */
    var routesOpen by mutableStateOf(false)
    var voyage by mutableStateOf<VoyageRoute?>(null)
    /** the stop of the voyage reached so far (0 = the start) */
    var voyageStop by mutableIntStateOf(0)
    fun startVoyage(r: VoyageRoute, host: GlobeHost) {
        routesOpen = false; playing = false; eventCard = null
        if (year != r.y0) { year = r.y0; jumpTo = r.y0 }
        voyage = r; voyageStop = 0
        host.startVoyage(r)
    }
    fun endVoyage(host: GlobeHost) { voyage = null; voyageStop = 0; host.stopVoyage() }
    /** History tab: the event whose card (Wikipedia summary) is open */
    var eventCard by mutableStateOf<HistEvent?>(null)
    /** History tab: the small panel with the look of the globe and the layers */
    var layersOpen by mutableStateOf(false)
    /** History tab: side panel with the search of every territory and the filter by category */
    var sideOpen by mutableStateOf(false)
    /** tab of the side panel: 0 = search, 1 = colours by category */
    var sideTab by mutableStateOf(1)
    var optionsOpen by mutableStateOf(false)
    /** which of the first-time notices of the History tab is next; [TIPS].size once they were all seen or skipped */
    var tipStep by mutableStateOf(if (prefs.getBoolean("tipsSeen", false)) TIPS.size else 0)
        private set
    val tipsShowing get() = mode == Mode.HISTORY && !optionsOpen && tipStep < TIPS.size
    fun nextTip() { if (tipStep >= TIPS.lastIndex) closeTips() else tipStep++ }
    fun closeTips() { tipStep = TIPS.size; prefs.edit().putBoolean("tipsSeen", true).apply() }
    /** page of Opções shown inside it; null = the main list */
    var optionsPage by mutableStateOf<OptionsPage?>(null)
    /** the years are running on their own */
    var playing by mutableStateOf(false)

    fun showJogar() { historyPending = false; todayOpen = false; routesOpen = false; voyage = null; voyageStop = 0; sideOpen = false; optionsOpen = false; layersOpen = false; playing = false; mode = Mode.START; clearPicks(); styleVersion++ }
    fun showHistory() { optionsOpen = false; if (!historyReady) historyPending = true else openHistory() }
    private fun openHistory() { if (mode != Mode.HISTORY) { data.map2?.apart = !groupEmpires; reopen(); mode = Mode.HISTORY; styleVersion++ } }

    // ---------- the History tab opens where it was left: same year and same view of the globe ----------
    private var reopened = false
    /** Opções: open the History where it was left (on unless switched off) */
    var reopenWhereLeft by mutableStateOf(prefs.getBoolean("reopen", true))
        private set
    fun toggleReopen() { reopenWhereLeft = !reopenWhereLeft; prefs.edit().putBoolean("reopen", reopenWhereLeft).apply() }
    /** longitude, latitude and zoom to turn the globe to, once, after the tab opens */
    private var savedView: DoubleArray? = null
    private fun reopen() {
        if (reopened) return
        reopened = true
        if (!reopenWhereLeft || !prefs.contains("lastYear")) return
        // set before the tab is shown, so the ruler is born at this year
        val y = prefs.getInt("lastYear", year).coerceIn(data.histFrom, data.histTo)
        if (y != year) { year = y; jumpTo = y }
        savedView = doubleArrayOf(prefs.getFloat("lastLon", -40f).toDouble(), prefs.getFloat("lastLat", 10f).toDouble(), prefs.getFloat("lastZoom", 1f).toDouble())
    }
    fun takeSavedView(): DoubleArray? = savedView.also { savedView = null }
    fun saveView(lon: Double, lat: Double, zoom: Double) {
        if (!reopened) return
        prefs.edit().putInt("lastYear", year).putFloat("lastLon", lon.toFloat()).putFloat("lastLat", lat.toFloat()).putFloat("lastZoom", zoom.toFloat()).apply()
    }
    /** the History map is read in the background when the app opens; a tap on the tab before that waits, with a sign on the tab */
    var historyReady = false
        private set
    /** the user is waiting for the History tab */
    var historyPending by mutableStateOf(false)
        private set
    /** leaders, forms of government, religion and the search list: read after the tab can open; nothing asks for them before */
    var listsReady by mutableStateOf(false)
        private set
    fun listsLoaded() {
        listsReady = true
        // the names get their years and the leaders show up
        labelCache.clear()
        leaderKey = Int.MIN_VALUE
    }
    fun historyLoaded() {
        historyReady = true
        // does not close Opções if it was opened meanwhile
        if (historyPending) { historyPending = false; openHistory() }
    }
    fun cancelHistory() { historyPending = false }
    /** the place of the card: the last one tapped */
    fun cardPick(): Pair<DoubleArray, Picked>? = if (mode == Mode.HISTORY) { picksState; picked().lastOrNull() } else null
    fun closeCard() { clearPicks(); styleVersion++ }
    /** every category of the History filter, in groups; built once */
    val categories by lazy { categoryGroups(data) }
    /** the names of the groups in the order the player wants; a group the saved order does not know goes to the end */
    var groupOrder by mutableStateOf(prefs.getString("groupOrder", null)?.split('|').orEmpty().let { saved ->
        saved.filter { it in DEFAULT_GROUP_ORDER }.distinct().let { known -> known + (DEFAULT_GROUP_ORDER - known.toSet()) }
    })
        private set
    val orderedCategories get() = categories.sortedBy { groupOrder.indexOf(it.first) }
    /** moves the group one place up (-1) or down (+1) */
    fun moveGroup(name: String, by: Int) {
        val from = groupOrder.indexOf(name); val to = from + by
        if (from < 0 || to !in groupOrder.indices) return
        groupOrder = groupOrder.toMutableList().apply { removeAt(from); add(to, name) }
        prefs.edit().putString("groupOrder", groupOrder.joinToString("|")).apply()
    }
    fun resetGroupOrder() { groupOrder = DEFAULT_GROUP_ORDER; prefs.edit().remove("groupOrder").apply() }
    /** History tab: the categories whose territories are coloured on the map, in the order chosen (kept while the year changes);
     *  a territory in more than one takes the colour of the first one chosen */
    var filters by mutableStateOf<List<Category>>(emptyList())
    /** colour of each chosen category; it keeps its colour when another one is removed */
    private val catColor = HashMap<String, Int>()
    fun colorOf(c: Category): Int = ui.cats[catColor[c.id] ?: 0]
    fun isOn(c: Category) = filters.any { it.id == c.id }
    fun toggleFilter(c: Category) {
        if (isOn(c)) { filters = filters.filter { it.id != c.id }; catColor.remove(c.id); return }
        if (filters.size >= MAX_CATS) return
        val used = catColor.values.toSet()
        catColor[c.id] = (0 until MAX_CATS).first { it !in used }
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
    /** History tab: the box to type a year, opened by the year above the ruler */
    var yearDialog by mutableStateOf(false)
    /** bumped whenever the globe's colours or borders must be rebuilt */
    var styleVersion by mutableIntStateOf(0)

    /** History tab: the points the user tapped (lon, lat, piece); the units there (in the chosen year) are painted yellow */
    private val picks = ArrayList<DoubleArray>()
    private var picksState by mutableIntStateOf(0)
    private var picksVersion: Int
        get() = picksState
        set(v) { picksState = v }
    fun clearPicks() { picks.clear(); wholeGroup = null; depRoot = null; picksVersion++ }
    /** the country whose dependencies are being gone through with the arrows: it and they stay lit while one of them is picked */
    private var depRoot by mutableStateOf<String?>(null)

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
    fun selectedTotal() = data.entities.count { plays(it) }
    fun countOf(region: String?) = data.entities.count { (region == null || it.region == region) && levelOf(it.id) <= level && asks(it) }
    fun isFound(id: String) = id in foundSet

    // ---------- start / game flow ----------
    val allRegions get() = selected.size == REGIONS.size
    /** from "all", a tap keeps only that region; after that it adds or takes away; with none left, all again */
    fun toggleRegion(r: String) {
        historyPending = false
        val next = when { allRegions -> setOf(r); r in selected -> selected - r; else -> selected + r }
        selected = next.ifEmpty { REGIONS.map { it.first }.toSet() }
    }
    fun pickAllRegions() { historyPending = false; selected = REGIONS.map { it.first }.toSet() }

    fun start(isPractice: Boolean) {
        historyPending = false
        practice = isPractice; revealed = false; finished = false
        found.clear(); foundSet.clear(); pinned = null; outlineId = null; outline = null
        elapsedBase = 0; runStart = SystemClock.elapsedRealtime(); running = !isPractice
        toast = null
        deal()
        mode = Mode.GAME
        styleVersion++
        save()
    }

    fun endGame() {
        running = false; finished = false; practice = false; revealed = false
        found.clear(); foundSet.clear(); pinned = null; outlineId = null; outline = null
        queue.clear(); target = null
        mode = Mode.START
        styleVersion++
        prefs.edit().remove("game").apply()
    }

    /** Returns the entity to fly to, if any. */
    fun submit(text: String): Entity? {
        if (revealed) return null
        val t = text.trim()
        if (t.isEmpty()) return null
        var e = data.resolve(t)
        if (e == null) { toast = ToastMsg("Não encontrei “$t”", ToastKind.ERR); return null }
        if (quiz != Quiz.NAMES) {
            val asked = target ?: return null
            if (!answers(asked, e)) { toast = ToastMsg("Não é ${e.name}", ToastKind.WARN); return null }
            e = data.byId.getValue(asked)
        }
        return take(e)
    }

    /** clue games: the player tapped [id] on the map as the answer; the place asked, when it is right */
    fun guess(id: String): Entity? {
        val asked = target ?: return null
        if (!answers(asked, data.byId.getValue(id))) { toast = ToastMsg("Não é esse", ToastKind.WARN); return null }
        return take(data.byId.getValue(asked))
    }

    /** a right answer (or one already given): marks [e] and goes on */
    private fun take(e: Entity): Entity? {
        if (!plays(e)) { toast = ToastMsg(if (e.region !in selected) "${e.name} não está nas regiões escolhidas" else "${e.name} não entra no nível ${LEVELS[level].name}", ToastKind.WARN); return null }
        if (e.id in foundSet) {
            toast = ToastMsg("Você já encontrou ${e.name}", ToastKind.WARN)
            pinned = e.id; pinnedUntil = SystemClock.elapsedRealtime() + 3500
            return e
        }
        found += e.id; foundSet += e.id
        if (quiz != Quiz.NAMES) { queue.remove(e.id); ask() }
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
            deal()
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
        val cand = data.entities.filter { plays(it) }.map { it.id }.toSet()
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
        return best ?: landAt(sx, sy, host, cand)
    }

    /** the place of [cand] whose land is under the finger */
    private fun landAt(sx: Float, sy: Float, host: GlobeHost, cand: Set<String>): String? {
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


    private val pickCache = HashMap<Pair<Int, Int>, List<Pair<DoubleArray, Picked>>>()

    /** The selected units in year [y], one per unit (first tap point wins), with the point where each was tapped. */
    fun picked(y: Int = year): List<Pair<DoubleArray, Picked>> {
        val key = y to picksVersion
        pickCache[key]?.let { return it }
        val out = ArrayList<Pair<DoubleArray, Picked>>()
        val g = pickedGroup(y)
        if (g != null) picks.lastOrNull()?.let { p -> out += p to pickedWhole(g, y) }
        else for (p in picks) {
            val pk = unitAt(p[0], p[1], p[2].toInt(), y) ?: continue
            if (out.none { it.second.code == pk.code && it.second.name == pk.name }) { pk.period = periodText(p, pk, y); out += p to pk }
        }
        if (pickCache.size >= 4) pickCache.clear()
        pickCache[key] = out
        return out
    }


    // ---------- empires and their states ----------
    /** the empire (or the union, the league) lit up as a whole, by the shortcut in the card or from the search */
    private var wholeGroup by mutableStateOf<Group?>(null)

    /** the empire of which the tapped territory is a part this year; null = none */
    fun empireOf(name: String, y: Int = year): Group? = data.groups.of(name, y)?.takeIf { it in data.empiresOn(y) }
    /** the empires that have only a part of the territory (the lands of the Habsburgs in the Holy Roman Empire; Burgundy was in two) */
    fun partlyIn(name: String, y: Int = year): List<Group> = data.groups.partly(name, y).filter { it in data.empiresOn(y) }
    /** unions, leagues and suzerains of the territory this year: they never were one state, so the map keeps them apart */
    fun linksOf(name: String, y: Int = year): List<Group> = data.groups.links(name, y).filter { g -> data.unitsOn(y).count { g.has(it.name, y) } > 1 }

    /** lights up every territory of [g] (with the lands that depend on them); the card becomes the one of the whole */
    fun selectGroup(g: Group) { wholeGroup = g; depRoot = null; picksVersion++; styleVersion++ }
    /** the group that is lit up as a whole in year [y] */
    fun pickedGroup(y: Int = year): Group? = wholeGroup?.takeIf { g -> picks.isNotEmpty() && data.unitsOn(y).any { g.has(it.name, y) } }

    private fun pickedWhole(g: Group, y: Int): Picked {
        // com ficha própria no mapa, vale ela (governo, líderes, período); sem ela, só o nome
        val u = if (g.link) null else mainOf(g, y)
        val pk = if (u != null) Picked(u.name, u.flag, u.owner, WHOLE_CODE + g.index, emptySet()) else Picked(g.name, "blank", null, WHOLE_CODE + g.index, emptySet())
        if (u != null) doubleArrayOf(u.lon, u.lat, -1.0).let { at -> pk.period = periodText(at, pk, y) }
        return pk
    }
    private fun mainOf(g: Group, y: Int): YearUnit? = data.unitsOn(y).filter { g.isMain(it.name, y) }.maxByOrNull { it.sr }

    /** where the name of an empire goes: the middle of its lands, the nearest place of it, or its largest state; and its whole area */
    private fun placeOf(g: Group, y: Int): DoubleArray {
        val us = data.unitsOn(y).filter { g.has(it.name, y) }
        // the part inside of the lands of Austria and Prussia was half of the Holy Roman Empire
        val sum = data.map2?.partsArea(g, y) ?: DoubleArray(4)
        for (u in us) {
            val a = Math.toRadians(u.lat); val b = Math.toRadians(u.lon)
            sum[0] += u.sr; sum[1] += u.sr * kotlin.math.cos(a) * kotlin.math.cos(b); sum[2] += u.sr * kotlin.math.cos(a) * kotlin.math.sin(b); sum[3] += u.sr * kotlin.math.sin(a)
        }
        val lon = Math.toDegrees(kotlin.math.atan2(sum[2], sum[1])); val lat = Math.toDegrees(kotlin.math.atan2(sum[3], hypot(sum[1], sum[2])))
        for ((dx, dy) in AROUND) {
            val at = unitAt(lon + dx, lat + dy, -1, y)?.name ?: continue
            if (g.has(at, y) || g.hasPart(at, y)) return doubleArrayOf(lon + dx, lat + dy, sum[0])
        }
        val big = us.maxBy { it.sr }
        return doubleArrayOf(big.lon, big.lat, sum[0])
    }

    // ---------- compare two years ----------
    /** the year frozen on the left of the curtain; the ruler moves the right side */
    var compareYear by mutableStateOf<Int?>(null)
    /** where the curtain is, as a fraction of the width */
    var split by mutableFloatStateOf(0.5f)
    fun toggleCompare() { compareYear = if (compareYear == null) year else null; split = 0.5f }

    // ---------- buttons at the side of the globe ----------
    var hiddenButtons by mutableStateOf(SideTool.entries.filter { prefs.getBoolean("hide_${it.name}", false) }.toSet())
        private set
    /** a hidden button takes what it had open or switched on with it: there would be no way to undo it */
    fun showButton(t: SideTool, show: Boolean) {
        hiddenButtons = if (show) hiddenButtons - t else hiddenButtons + t
        prefs.edit().putBoolean("hide_${t.name}", !show).apply()
        if (show) return
        when (t) {
            SideTool.SEARCH -> if (sideTab == 0) sideOpen = false
            SideTool.LAYERS -> layersOpen = false
            SideTool.CATEGORIES -> { if (sideTab == 1) sideOpen = false; clearFilters(); styleVersion++ }
            SideTool.COMPARE -> compareYear = null
            SideTool.TODAY -> todayOpen = false
            SideTool.ROUTES -> routesOpen = false
        }
    }

    // ---------- speed of the passing years ----------
    var speed by mutableIntStateOf(prefs.getInt("speed", 1).coerceIn(0, SPEEDS.lastIndex))
        private set
    fun nextSpeed() { speed = (speed + 1) % SPEEDS.size; prefs.edit().putInt("speed", speed).apply() }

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

    private fun picked2(u: YearUnit, y: Int) = Picked(u.name, u.flag, u.owner ?: mongolOwner(u.name, y), u.code, emptySet())
    private fun unitAt(lon: Double, lat: Double, piece: Int, y: Int): Picked? {
        // onde há uma forma do formato novo, vale ela
        data.map2?.unitAt(lon, lat, y)?.let { return picked2(it, y) }
        val info = data.yearInfo(y)
        if (info.snap >= 0) {
            val su = snapUnitAt(info.snap, lon, lat)
            val code = info.snapMap!!.getOrElse(su) { -1 }
            val u = info.units.getOrNull(code)
            if (su < 0) return data.map2?.unitNear(lon, lat, y, Map2.SEA)?.let { picked2(it, y) }
            // sobra de terra entre a forma nova e a costa: é da forma, a não ser que o território do mapa atual ainda apareça no ano
            val n = data.map2
            if (n != null && (u == null || n.visible(u, y) == null)) n.unitNear(lon, lat, y, Map2.STRIP)?.let { return picked2(it, y) }
            return if (u == null || u.name.isEmpty()) Picked(UNKNOWN, "blank", null, code, emptySet())
            else Picked(u.name, u.flag, u.owner ?: mongolOwner(u.name, y), code, emptySet())
        }
        data.map2?.unitNear(lon, lat, y, Map2.EDGE)?.let { return picked2(it, y) }
        if (piece < 0) return null
        val code = info.unitOfPiece.getOrElse(piece) { -1 }
        val u = info.units.getOrNull(code) ?: return null
        val pieces = info.unitOfPiece.indices.filter { info.unitOfPiece[it] == code }.toSet()
        return Picked(u.name, u.flag, u.owner ?: mongolOwner(u.name, y), code, pieces)
    }

    /** Years of the History ruler grouped in steps that show the same map: one per era before 1946, one per year after. */
    private val steps: List<IntRange> by lazy {
        val out = ArrayList<IntRange>()
        for (e in data.eras) {
            val a = maxOf(e.y0, data.histFrom); val b = minOf(e.y1, data.modernFrom - 1, data.histTo)
            if (a > b) continue
            // o formato novo muda também dentro do trecho de um mapa atual
            val starts = listOf(a) + data.map2?.cuts.orEmpty().filter { it > a && it <= b }
            for ((i, s) in starts.withIndex()) out += s..(starts.getOrNull(i + 1)?.minus(1) ?: b)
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
    /** ruler item [years] away from the current year: there is no year 0, and a jump always leaves the current item */
    fun rulerJump(years: Int): Int {
        var y = year + years
        if (skipsZero && (year < 0) != (y <= 0)) y += if (years > 0) 1 else -1
        val from = rulerIndex(year)
        val to = rulerIndex(y)
        return (if (to == from) from + (if (years > 0) 1 else -1) else to).coerceIn(0, rulerItems.size - 1)
    }
    /** the ruler goes to the stop that holds the typed year [y] (one year, a stretch of 10 or 100, or an old map) */
    fun goToYear(y: Int) {
        val to = rulerYear(rulerIndex(y))
        playing = false; year = to; jumpTo = to
    }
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

    private fun periodText(p: DoubleArray, pk: Picked, year: Int): String? {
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
        // quem já estava no primeiro ano de um trecho refeito pode ter começado antes: o mapa não garante a data
        val open = data.map2?.let { r.first in it.openStarts && it.unitAt(p[0], p[1], r.first) != null } == true
        val openEnd = r.last < data.histTo && data.map2?.openEnds?.contains(r.last) == true
        return when {
            openEnd && r.first == r.last -> "em ${yearLabel(r.first)}"
            openEnd && (open || r.first <= data.histFrom) -> "até pelo menos ${yearLabel(r.last)}"
            openEnd -> "de $from até pelo menos ${yearLabel(r.last)}"
            open && r.last >= data.histTo -> "desde $from ou antes"
            open -> "até ${yearLabel(r.last)}"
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
                // uma forma do mapa novo pode passar da costa de hoje: ali o toque também vale
                val reach = if (data.yearInfo(year).snap >= 0) Map2.SEA else Map2.EDGE
                if (piece >= 0 || data.map2?.unitNear(ll[0], ll[1], year, reach) != null) at = doubleArrayOf(ll[0], ll[1])
            }
        }
        val whole = pickedGroup()
        wholeGroup = null
        depRoot = null
        if (at == null) { picks.clear() }   // tap on the sea: clear every selection
        else {
            val now = unitAt(at[0], at[1], piece)
            // tapping a selected unit again unselects it (every tap that falls on it); otherwise it replaces the selection
            val same = picks.filter { p -> unitAt(p[0], p[1], p[2].toInt(), year).let { it != null && now != null && it.code == now.code && it.name == now.name } }
            if (same.isNotEmpty() && whole == null) picks.removeAll(same.toSet())
            else if (now != null) { picks.clear(); picks += doubleArrayOf(at[0], at[1], piece.toDouble()) }   // one at a time: the card and the highlight follow the last tap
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
            val u = data.unitsOn(y).firstOrNull { it.name == t.name } ?: continue
            // o formato novo não tem peças: vale a do lugar do nome, para a ficha seguir nos outros anos
            val piece = pieceOf(u, info, host)
            if (y != year) { year = y; jumpTo = y }
            clearPicks(); picks += doubleArrayOf(u.lon, u.lat, piece.toDouble())
            picksVersion++; styleVersion++
            // o Estado de um império só tem cor e nome próprios de perto
            val inside = data.empiresOn(y).keys.any { it.has(u.name, y) }
            host.flyTo(u.lon, u.lat, if (inside) maxOf(host.cam.zoom, CLOSE_ZOOM) else host.cam.zoom)
            return
        }
    }

    /** Goes to a whole empire from the search: the nearest year in which the map has it, with all its states lit up. */
    fun goToGroup(g: Group, host: GlobeHost) {
        val y = g.years.map { year.coerceIn(it.first, it.last) }.filter { g in data.empiresOn(it) }.minByOrNull { kotlin.math.abs(it - year) }
            ?: g.years.flatMap { it }.sortedBy { kotlin.math.abs(it - year) }.firstOrNull { g in data.empiresOn(it) }
        // fora dos anos do grupo, o território de mesmo nome (Reino da França depois de 1531), se estiver mais perto do ano da régua
        val alone = data.territories.firstOrNull { it.name == g.name }
        if (y != null && alone != null && alone.years.minOf { kotlin.math.abs(year.coerceIn(it.first, it.last) - year) } < kotlin.math.abs(y - year)) { goToTerritory(alone, host); return }
        // sem dois territórios dele num mesmo ano, vale o próprio território
        if (y == null) { data.territories.firstOrNull { it.name in g.main || it.name in g.members }?.let { goToTerritory(it, host) }; return }
        if (y != year) { year = y; jumpTo = y }
        val at = placeOf(g, y)
        clearPicks(); picks += doubleArrayOf(at[0], at[1], pieceUnder(at[0], at[1], host).toDouble())
        selectGroup(g)
        host.flyTo(at[0], at[1], host.cam.zoom)
    }

    private fun pieceUnder(lon: Double, lat: Double, host: GlobeHost): Int {
        val l = Math.toRadians(lon); val p = Math.toRadians(lat)
        return host.renderer.hit?.pieceAt(kotlin.math.cos(p) * kotlin.math.sin(l), kotlin.math.sin(p), kotlin.math.cos(p) * kotlin.math.cos(l)) { true } ?: -1
    }

    /** the piece of today's map under the name of [u] (what a tap there would give), -1 when there is none */
    private fun pieceOf(u: YearUnit, info: YearInfo, host: GlobeHost): Int {
        if (info.snap < 0 && u.code < Card2.CODE) return info.unitOfPiece.indexOfFirst { it == u.code }
        // o formato novo não tem peças: vale a do lugar do nome, para a ficha seguir nos outros anos
        return pieceUnder(u.lon, u.lat, host)
    }

    // ---------- one territory after another of a chosen category ----------
    /** category id and name of the territory the globe was last taken to */
    private var visited by mutableStateOf<Pair<String, String>?>(null)
    /** the territories of [f] this year in the order of a round trip over the globe: each step goes to one nearby */
    private val routes = HashMap<Pair<String, Int>, List<YearUnit>>()
    private fun members(f: Category): List<YearUnit> = data.unitsOn(year).filter { it.name.isNotEmpty() && f.matches(data, it, year) }
        .sortedByDescending { it.sr }.distinctBy { it.name }
    private fun route(f: Category): List<YearUnit> {
        if (routes.size > 32) routes.clear()
        return routes.getOrPut(f.id to year) {
            val list = members(f).sortedWith(compareBy<YearUnit> { it.lon }.thenBy { it.name })
            roundTrip(list.map { doubleArrayOf(it.lon, it.lat) }).map { list[it] }
        }
    }
    /** "3/12" while going through [f]; only the count before that */
    fun stepText(f: Category): String {
        val name = visited?.takeIf { it.first == f.id }?.second
        val list = if (name == null) members(f) else route(f)
        val i = list.indexOfFirst { it.name == name }
        return if (i < 0) "${list.size}" else "${i + 1}/${list.size}"
    }
    /** [stepText] in words, for the screen reader */
    fun stepSpoken(f: Category): String {
        val name = visited?.takeIf { it.first == f.id }?.second
        val list = if (name == null) members(f) else route(f)
        val i = list.indexOfFirst { it.name == name }
        return if (i < 0) "${list.size} territórios" else "território ${i + 1} de ${list.size}: $name"
    }
    /** selects the next ([step] 1) or the previous (-1) territory of [f] on the way round and turns the globe to it;
     *  the first one is the nearest to the middle of the screen */
    fun goToNext(f: Category, host: GlobeHost, step: Int = 1, durMs: Long? = null) {
        val list = route(f)
        if (list.isEmpty()) return
        val last = visited?.takeIf { it.first == f.id }?.second
        val at = list.indexOfFirst { it.name == last }
        val u = if (at >= 0) list[Math.floorMod(at + step, list.size)]
            else list.minBy { chord(doubleArrayOf(it.lon, it.lat), doubleArrayOf(host.cam.lon0, host.cam.lat0)) }
        visited = f.id to u.name
        playing = false
        clearPicks(); picks += doubleArrayOf(u.lon, u.lat, pieceOf(u, data.yearInfo(year), host).toDouble())
        picksVersion++; styleVersion++
        // a state inside an empire only has its own colour and name from close by
        val inside = data.empiresOn(year).keys.any { it.has(u.name, year) }
        host.flyTo(u.lon, u.lat, maxOf(host.cam.zoom, if (inside) CLOSE_ZOOM else 2.2), durMs)
    }

    // ---------- one dependency after another of the tapped country ----------
    /** [at] = position of the picked dependency on the way round, -1 while the country itself is picked */
    class DepStep(val root: String, val at: Int, val total: Int, val current: String?)
    private fun dependencies(root: String): List<YearUnit> {
        val units = data.unitsOn(year)
        val ruler = units.firstOrNull { it.name == root } ?: return emptyList()
        return units.filter { it.name.isNotEmpty() && it.name != root && rules(ruler, it) }.sortedByDescending { it.sr }.distinctBy { it.name }
    }
    private val depRoutes = HashMap<Pair<String, Int>, List<YearUnit>>()
    private fun depRoute(root: String): List<YearUnit> {
        if (depRoutes.size > 16) depRoutes.clear()
        return depRoutes.getOrPut(root to year) {
            val list = dependencies(root).sortedWith(compareBy<YearUnit> { it.lon }.thenBy { it.name })
            roundTrip(list.map { doubleArrayOf(it.lon, it.lat) }).map { list[it] }
        }
    }
    /** what the arrows of the dependencies show; null when the picked place rules none */
    fun depStep(): DepStep? {
        val card = cardPick()?.second ?: return null
        if (pickedGroup(year) != null) return null
        // the country gone through only while the picked place is still it or one of its dependencies (the year may change)
        val root = familyOf(card.name) ?: card.name.takeIf { card.known } ?: return null
        val list = depRoute(root)
        if (list.isEmpty()) return null
        val at = if (card.name == root) -1 else list.indexOfFirst { it.name == card.name }
        return DepStep(root, at, list.size, card.name.takeIf { at >= 0 })
    }
    private fun familyOf(name: String): String? = depRoot?.takeIf { root -> name == root || depRoute(root).any { it.name == name } }
    /** picks the next ([step] 1) or previous (-1) dependency; the first one is the nearest to the middle of the screen */
    fun goToDependency(host: GlobeHost, step: Int, durMs: Long? = null) {
        val now = depStep() ?: return
        val list = depRoute(now.root)
        val u = if (now.at >= 0) list[Math.floorMod(now.at + step, list.size)]
            else list.minBy { chord(doubleArrayOf(it.lon, it.lat), doubleArrayOf(host.cam.lon0, host.cam.lat0)) }
        pickOfFamily(u, now.root, host, durMs)
    }
    /** back from a dependency to the country that rules it */
    fun backToRuler(host: GlobeHost) {
        val root = depRoot ?: return
        val u = data.unitsOn(year).filter { it.name == root }.maxByOrNull { it.sr } ?: return
        pickOfFamily(u, root, host, null)
    }
    private fun pickOfFamily(u: YearUnit, root: String, host: GlobeHost, durMs: Long?) {
        playing = false
        clearPicks(); depRoot = root
        picks += doubleArrayOf(u.lon, u.lat, pieceOf(u, data.yearInfo(year), host).toDouble())
        picksVersion++; styleVersion++
        host.flyTo(u.lon, u.lat, maxOf(host.cam.zoom, 2.2), durMs)
    }

    /** Goes to a region from the search before it has its own name: the year and the globe turned to it, nothing selected. */
    fun goToRegion(y: Int, lon: Double, lat: Double, host: GlobeHost) {
        val yy = y.coerceIn(data.histFrom, data.histTo)
        if (yy != year) { year = yy; jumpTo = yy }
        eventCard = null
        clearPicks(); styleVersion++
        host.flyTo(lon, lat, maxOf(host.cam.zoom, 3.0))
    }

    /** colour of each unit of the year that is in one of the chosen categories (the first chosen wins) */
    private fun filterColors(info: YearInfo, year: Int): Map<Int, Int> {
        val out = HashMap<Int, Int>()
        for (f in filters) {
            val c = colorOf(f)
            for (i in info.units.indices) if (i !in out && info.units[i].name.isNotEmpty() && f.matches(data, info.units[i], year)) out[i] = c
        }
        return out
    }
    /** how many units of the year are in category [f] */
    fun filterCount(f: Category): Int = if (mode != Mode.HISTORY) 0 else data.unitsOn(year).count { f.matches(data, it, year) }


    /** colour of each named unit of the year for "por território" / "por potência" (colonies take the colour of who rules them) */
    private fun unitColors(info: YearInfo, year: Int): Map<Int, Int> {
        val out = HashMap<Int, Int>()
        val us = info.units
        for ((i, u) in us.withIndex()) {
            if (u.name.isEmpty()) continue
            out[i] = nearColor(u.name, year)
        }
        return out
    }

    /** a state of an empire: the colour of the empire, a little lighter or darker; the others: their own */
    private fun nearColor(name: String, year: Int): Int = data.groups.of(name, year)?.let { if (it.isMain(name, year)) groupColor(it) else tone(groupColor(it), name) } ?: farColor(name, year)
    private fun farColor(name: String, year: Int): Int = (data.groups.of(name, year) ?: data.groups.byName[name])?.let { groupColor(it) } ?: terrColor(name)

    // ---------- globe style ----------
    private fun colorOf(e: Entity): Int = when {
        mode != Mode.GAME -> ui.neutral
        e.id in foundSet -> ui.pick
        !plays(e) -> ui.dim
        revealed -> MISSED
        else -> ui.neutral
    }

    /** colours and borders of the globe; [at] and [main] = false are for the left side of the curtain */
    /** the map is showing some territory in the softer yellow (the legend only explains a colour that is on screen) */
    var mapHasSubs by mutableStateOf(false)
        private set

    fun style(dotEntities: IntArray, at: Int = this.year, main: Boolean = true): Style {
        val n = data.pieceIds.size
        val theme = ui
        val dim = theme.dim; val lo = theme.lo; val land = theme.neutral
        val pal = ByteArray(n * 4)
        val units = ByteArray(n * 4)
        val year = at
        val info = if (mode == Mode.HISTORY) data.yearInfo(year) else null
        val pks = if (mode == Mode.HISTORY) picked(year).map { it.second } else emptyList()
        val pickPieces = HashSet<Int>().also { set -> pks.forEach { set.addAll(it.pieces) } }
        // o mesmo Estado pode estar uma parte no formato novo e outra no atual: as duas acendem juntas
        val new2 = if (info == null) emptyList() else data.map2?.units(year).orEmpty()
        val wholeNames = if (mode != Mode.HISTORY) emptySet() else pickedGroup(year)?.let { g -> data.unitsOn(year).filter { g.has(it.name, year) || g.link && g.hasPart(it.name, year) }.map { it.name }.toSet() }.orEmpty()   // numa liga não há limite traçado dentro do território: acende inteiro
        val pickNames = wholeNames + (if (new2.isEmpty()) emptySet() else pks.filter { it.known }.map { it.name }.toSet()) +
            listOfNotNull(if (mode == Mode.HISTORY) pks.lastOrNull()?.let { familyOf(it.name) } else null)
        val pickCodes0 = pks.map { it.code }.filter { it in 0 until Card2.CODE }.toSet() +
            if (pickNames.isEmpty()) emptySet<Int>() else info!!.units.indices.filter { info.units[it].name in pickNames }.toSet()
        // nos anos de hoje, a parte do mesmo Estado ainda desenhada pelo mapa atual acende pelas peças dela
        if (info != null && info.snap < 0 && pickNames.isNotEmpty()) info.unitOfPiece.indices.forEach { p ->
            if (info.units.getOrNull(info.unitOfPiece[p])?.name in pickNames) pickPieces.add(p)
        }
        val whole = if (mode == Mode.HISTORY) pickedGroup(year) else null
        val rulers = if (info == null) emptyList() else pickCodes0.mapNotNull { info.units.getOrNull(it) } + new2.filter { it.name in pickNames }
        // colonies and occupied land of the selected countries get a softer yellow
        val subCodes = if (info == null || rulers.isEmpty()) emptySet() else {
            info.units.indices.filter { i -> i !in pickCodes0 && info.units[i].name.isNotEmpty() && rulers.any { r -> rules(r, info.units[i]) } }.toSet()
        }
        val subPieces = if (info != null && info.snap < 0 && subCodes.isNotEmpty()) info.unitOfPiece.indices.filter { info.unitOfPiece[it] in subCodes }.toSet() else emptySet()
        if (main) mapHasSubs = subCodes.isNotEmpty() || new2.any { u -> u.name !in pickNames && rulers.any { r -> rules(r, u) } }
        val fcol = if (info != null && filters.isNotEmpty()) filterColors(info, year) else null
        val ucol = if (info != null && fcol == null && colorLand) unitColors(info, year) else null
        val fills2 = HashMap<String, FloatArray>()
        for (u in new2) {
            fills2[u.key.removePrefix("n2:")] = when {
                u.name in pickNames -> rgba(theme.pick)
                rulers.any { r -> rules(r, u) } -> rgba(theme.sub)
                filters.isNotEmpty() -> filters.firstOrNull { it.matches(data, u, year) }?.let { f -> rgba(colorOf(f)).also { it[3] = theme.fillAlpha } } ?: rgba(lo)
                !colorLand -> continue
                // território de dentro de um Estado maior: a cor dele, puxada um pouco para a própria
                u.key.startsWith("n2:m:") && u.owner != null && data.groups.of(u.name, year) == null -> { val a = rgba(terrColor(u.owner)); val b = rgba(terrColor(u.name)); FloatArray(4) { a[it] * 0.72f + b[it] * 0.28f } }
                else -> rgba(nearColor(u.name, year))
            }
        }
        val snapUnits = info?.snapMap?.let { m -> ByteArray(m.size * 4).also { b -> for (i in m.indices) GlobeRenderer.putCode(b, i, m[i]) } }
        // de longe: a cor do império, e só a fronteira de fora dele
        val farFills2 = HashMap<String, FloatArray>()
        for (u in new2) {
            val key = u.key.removePrefix("n2:")
            val mine = fills2[key]
            // tocado, dependente, numa categoria ou sem cores por território: igual de perto e de longe
            val plain = colorLand && filters.isEmpty() && u.name !in pickNames && rulers.none { r -> rules(r, u) }
            data.groups.of(u.name, year)?.let { if (plain) farFills2[key] = rgba(groupColor(it)) }
            for (g in data.groups.partly(u.name, year)) {
                val part = "$key#${g.id}"
                if (g == whole) fills2[part] = rgba(theme.pick)
                else if (plain) fills2[part] = rgba(groupColor(g)).also { farFills2[part] = it }
                else if (mine != null) fills2[part] = mine
            }
        }
        val sectors = if (info?.snapMap == null) emptyMap() else info.units.indices.filter { info.units[it].name.isNotEmpty() }
            .mapNotNull { i -> data.groups.of(info.units[i].name, year)?.let { i to it } }.toMap()
        val farSnapUnits = if (sectors.isEmpty()) null else info!!.snapMap!!.let { m ->
            ByteArray(m.size * 4).also { b -> for (i in m.indices) GlobeRenderer.putCode(b, i, sectors[m[i]]?.let { WHOLE_CODE + it.index } ?: m[i]) }
        }
        for (p in 0 until n) {
            val o = data.pieceOwner[p]
            val unknown = info != null && info.snap < 0 && info.units.getOrNull(info.unitOfPiece.getOrElse(p) { -1 })?.name.isNullOrEmpty()
            val c = if (p in pickPieces) theme.pick else if (p in subPieces) theme.sub else if (unknown) dim
                else if (ucol != null && info!!.snap < 0) ucol[info.unitOfPiece.getOrElse(p) { -1 }] ?: land
                else if (fcol != null && info!!.snap < 0) fcol[info.unitOfPiece.getOrElse(p) { -1 }] ?: lo
                else if (o >= 0) colorOf(data.entities[o]) else land
            pal[p * 4] = ((c shr 16) and 0xFF).toByte(); pal[p * 4 + 1] = ((c shr 8) and 0xFF).toByte()
            pal[p * 4 + 2] = (c and 0xFF).toByte(); pal[p * 4 + 3] = (c ushr 24).toByte()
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
            // o ponto está em cima de uma forma nova: a cor é a dela
            val nu = if (new2.isEmpty()) null else data.map2?.unitAt(e.lon, e.lat, year)
            if (oldMap && nu == null && info!!.units.getOrNull(dc)?.name.isNullOrEmpty()) hidden += ei
            val c = if (nu != null) fills2[nu.key.removePrefix("n2:")]?.let { f -> argb(f) } ?: land
                else if (oldMap) when {
                    dc in pickCodes0 -> theme.pick
                    dc in subCodes -> theme.sub
                    fcol != null -> fcol[dc] ?: lo
                    ucol != null -> ucol[dc] ?: land
                    else -> land
                }
                else if (fp in pickPieces) theme.pick else if (fp in subPieces) theme.sub
                else if (ucol != null && info!!.snap < 0) ucol[info.unitOfPiece.getOrElse(fp) { -1 }] ?: land
                else if (fcol != null && info!!.snap < 0) fcol[info.unitOfPiece.getOrElse(fp) { -1 }] ?: lo
                else colorOf(e)
            dots[k * 4] = ((c shr 16) and 0xFF) / 255f; dots[k * 4 + 1] = ((c shr 8) and 0xFF) / 255f
            dots[k * 4 + 2] = (c and 0xFF) / 255f
            // alpha 0.5 = draw the dot with a strong ring (tapped, not found yet); alpha 0 = not drawn
            dots[k * 4 + 3] = if (ei in hidden) 0f else if (mode == Mode.GAME && e.id == outlineId) 0.5f else 1f
        }
        if (main) hiddenDots = hidden
        val sm = info?.snapMap
        val pickCodes = pickCodes0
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
        val farColorFills = if (sm == null || ucol == null || sectors.isEmpty()) null else sm.indices.filter { it !in unknownUnits && ucol[sm[it]] != null }
            .groupBy { farColor(info!!.units[sm[it]].name, year) }
            .map { (c, l) -> l.toSet() to rgba(c or (0xFF shl 24)).copyOf(3) }
        return Style(pal, units, mode == Mode.HISTORY, dots, info?.snap ?: -1, snapUnits, pickUnits, subUnits, unknownUnits,
            if (mode == Mode.GAME) outline else null, emptySet(), loUnits, mode == Mode.HISTORY && approxYear(year), colorFills, theme,
            if (mode == Mode.HISTORY) year else null, fills2, farFills2, farSnapUnits, farColorFills)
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
    private val yearsByName: Map<String, List<IntRange>> by lazy { data.territories.associate { it.name to it.years } }
    private fun yearsOf(u: YearUnit, year: Int): String? {
        val name = u.name
        if (!listsReady) return null
        if (GENERIC.containsMatchIn(name)) return null
        // nos anos de hoje, "Iêmen (governo houthi de Saná)" tem os anos desse governo, não os do Iêmen
        // o mesmo nas ocupações: "Birmânia (ocupação japonesa)" não continua os anos da Birmânia britânica
        val own = (u.code >= Card2.CODE && year >= data.modernFrom) || "(ocupação " in name
        val r = (if (own) yearsByName[name] else yearsByBase[splitName(name).first])?.firstOrNull { year in it } ?: return null
        val startKnown = r.first > data.yearlyFrom && r.first != data.modernFrom && data.map2?.openStarts?.contains(r.first) != true
        val ongoing = r.last >= data.histTo
        if (!ongoing && data.map2?.openEnds?.contains(r.last) == true) return null
        return when {
            startKnown && ongoing -> "${yearLabel(r.first)}–"
            startKnown && r.first == r.last -> yearLabel(r.first)
            startKnown -> "${yearLabel(r.first)}–${yearLabel(r.last)}"
            !ongoing && r.last >= data.yearlyFrom -> "até ${yearLabel(r.last)}"
            else -> null
        }
    }

    private val labelCache = HashMap<List<Any?>, List<LabelItem>>()

    /** History: the names on the map of year [y] */
    fun historyLabels(y: Int): List<LabelItem> {
        // asked for on every frame of the globe: built again only when the year, the selection or the switch change
        val key = listOf(y, picksVersion, histLabels)
        labelCache[key]?.let { return it }
        val out = ArrayList<LabelItem>()
        val pks = picked(y)
        // a selected unit's title moves to where it was tapped (and comes back when it is unselected)
        pks.forEachIndexed { i, (p, pk) ->
            // the card says the rest: the label on the globe is only the name
            out += LabelItem("pick$i", splitName(pk.name).first, pk.flag, p[0], p[1], 0.0, true, top = true, missed = false)
        }
        val pickedCodes = pks.map { it.second.code }.toSet()
        val pickedNames = if (data.map2 == null) emptySet() else pks.map { it.second.name }.toSet()   // a parte do mesmo Estado no outro formato
        // um império é um nome só de longe; de perto, os nomes dos Estados dele
        val empires = data.empiresOn(y)
        val whole = pickedGroup(y)
        val names = ArrayList<LabelItem>()
        if (histLabels) for (g in empires.keys) if (g != whole) {
            val u = mainOf(g, y)
            if (pks.any { it.second.name == g.name || it.second.name == u?.name }) continue   // o nome já está onde foi tocado
            val at = placeOf(g, y)
            names += LabelItem("g:${g.id}", g.name, u?.flag ?: "blank", at[0], at[1], at[2], false, top = false, missed = true, years = if (u?.name == g.name) yearsOf(u, y) else null, span = -1)
        }
        out += names.sortedByDescending { it.sr }
        fun span(u: YearUnit) = if (data.groups.of(u.name, y)?.let { it in empires } == true) 1 else 0
        if (histLabels) data.unitsOn(y).filter { it.code !in pickedCodes && it.name !in pickedNames }
            // "Povos indígenas" cede o lugar a um Estado vizinho quando os dois nomes não cabem (Brasil em 1836)
            .sortedWith(compareByDescending<YearUnit> { it.historical && (it.code < Card2.CODE || y < data.modernFrom) }
                .thenBy { it.name.startsWith("Povos ") }.thenByDescending { it.sr })
            .forEach { val (base, note) = splitName(it.name); out += LabelItem(it.key, base, it.flag, it.lon, it.lat, it.sr, it.dot, top = false, missed = it.historical, sub = note, years = yearsOf(it, y), span = span(it)) }
        if (labelCache.size >= 4) labelCache.clear()
        labelCache[key] = out
        return out
    }

    fun labels(): List<LabelItem> {
        when (mode) {
            Mode.START -> return emptyList()
            Mode.HISTORY -> return historyLabels(year)
            Mode.GAME -> {
                val now = SystemClock.elapsedRealtime()
                val pin = if (pinned != null && now < pinnedUntil) pinned else null
                val recent = if (!revealed && now < recentUntil) found.lastOrNull() else null
                // while playing only the latest find (for a moment) and tapped countries are labelled
                val pool = if (revealed) data.entities.filter { plays(it) }.map { it.id } else emptyList()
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
            .put("selected", JSONArray(selected.toList())).put("level", level)
            .put("quiz", quiz.name).put("queue", JSONArray(queue.toList()))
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
            // a game saved before the levels had every place
            level = o.optInt("level", LEVELS.lastIndex)
            val f = o.getJSONArray("found")
            found.clear(); foundSet.clear()
            for (i in 0 until f.length()) { val id = f.getString(i); if (data.byId.containsKey(id)) { found += id; foundSet += id } }
            elapsedBase = o.optLong("elapsed", 0)
            finished = o.optBoolean("finished"); practice = o.optBoolean("practice"); revealed = o.optBoolean("revealed")
            quiz = Quiz.entries.firstOrNull { it.name == o.optString("quiz") } ?: Quiz.NAMES
            val q = o.optJSONArray("queue")
            deal(if (q == null) emptyList() else List(q.length()) { q.getString(it) })
            running = !finished && !practice; runStart = SystemClock.elapsedRealtime()
            mode = Mode.GAME
            styleVersion++
        } catch (_: Exception) {
            prefs.edit().remove("game").apply()
        }
    }
}
