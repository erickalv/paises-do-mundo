package br.erick.paises

import org.json.JSONArray
import org.json.JSONObject

/**
 * Impérios e reinos feitos de Estados com nome próprio (assets/grupos.json, escrito por tools/grupos/gera.py a partir de regras.txt;
 * os motivos estão em docs/decisoes/2026-12-30-imperios-agrupados.md). O mapa mostra o grupo como um território só de longe e os
 * Estados dele de perto. Um [link] é outra coisa: união de coroas, liga ou vassalagem; cada membro segue com a cor e o nome dele.
 */
class Group(
    val id: String, val name: String, val link: Boolean, val index: Int,
    /** a cor do império inteiro, pelo lugar dela em [Theme.land]: a que menos se repete nos vizinhos (tools/grupos/cores.py) */
    val color: Int,
    /** nomes que são o próprio império; Estados de dentro; territórios com só uma parte dentro. Cada um com os seus anos */
    val main: Map<String, List<IntRange>>, val members: Map<String, List<IntRange>>, val partial: Map<String, List<IntRange>>,
) {
    fun isMain(n: String, y: Int) = main[n].on(y)
    /** [n] inteiro no grupo: o próprio império ou um Estado dele */
    fun has(n: String, y: Int) = isMain(n, y) || members[n].on(y)
    fun hasPart(n: String, y: Int) = partial[n].on(y)

    /** "do Sacro Império Romano", "da Dinastia Tang": para dizer de que um território é parte */
    val ofName: String = when (name.substringBefore(' ')) {
        "Dinastia", "Rus", "Confederação", "União", "Frância", "Polônia", "Itália", "Horda", "Birmânia", "Etiópia", "Alemanha", "Áustria" -> "da "
        "Yuan", "Wu", "Tang", "Kara", "Três", "Cinco" -> "de "
        "Estados", "Reinos", "Feudos", "Canatos", "Vassalos", "Principados", "Beilhiques", "Sultanatos", "Zhuzes", "Juizados" -> "dos "
        "Províncias" -> "das "
        else -> "do "
    } + name

    /** os anos em que o mapa tem alguém do grupo */
    val years: List<IntRange> by lazy { joined(main.values.flatten() + members.values.flatten()) }

    companion object {
        private fun List<IntRange>?.on(y: Int) = this != null && any { y in it }

        /** trechos em ordem, com os que se tocam num só */
        fun joined(l: List<IntRange>): List<IntRange> {
            val out = ArrayList<IntRange>()
            for (r in l.sortedBy { it.first }) {
                val last = out.lastOrNull()
                if (last != null && r.first <= last.last + 1) out[out.lastIndex] = last.first..maxOf(last.last, r.last) else out += r
            }
            return out
        }
    }
}

class Groups(val all: List<Group>) {
    val byId: Map<String, Group> = all.associateBy { it.id }
    /** o nome do império fora dos anos do grupo (Reino da França depois de 1531): a cor continua a mesma */
    val byName: Map<String, Group> = all.filter { !it.link }.associateBy { it.name }
    private val named = HashMap<String, ArrayList<Group>>()
    private val parted = HashMap<String, ArrayList<Group>>()

    init {
        for (g in all) {
            for (n in g.main.keys + g.members.keys) named.getOrPut(n) { ArrayList(1) } += g
            for (n in g.partial.keys) parted.getOrPut(n) { ArrayList(1) } += g
        }
    }

    /** o império de que o território [n] é parte (ou que ele próprio é) no ano; null = nenhum */
    fun of(n: String, y: Int): Group? = named[n]?.firstOrNull { !it.link && it.has(n, y) }

    /** os impérios em que só uma parte de [n] fica (Monarquia de Habsburgo: a Áustria sim, a Hungria não) */
    fun partly(n: String, y: Int): List<Group> = parted[n]?.filter { !it.link && it.hasPart(n, y) } ?: emptyList()

    /** as uniões, ligas e suseranias de [n] no ano, também as em que ele entrou só com uma parte */
    fun links(n: String, y: Int): List<Group> =
        ((named[n]?.filter { it.link && it.has(n, y) } ?: emptyList()) + (parted[n]?.filter { it.link && it.hasPart(n, y) } ?: emptyList())).distinct()

    /** o império em que [n] ficou na maior parte de [years]; null quando passou mais tempo fora de qualquer um */
    fun home(n: String, years: List<IntRange>): Group? {
        val total = years.sumOf { it.last - it.first + 1 }
        val (g, k) = named[n]?.filter { !it.link }?.map { g -> g to ((g.main[n] ?: emptyList()) + (g.members[n] ?: emptyList())).sumOf { it.last - it.first + 1 } }
            ?.maxByOrNull { it.second } ?: return null
        return g.takeIf { k * 2 > total }
    }

    /** anos em que [n] entra num grupo do mapa ou sai dele */
    fun changes(n: String): List<Int> =
        ((named[n] ?: emptyList<Group>()) + (parted[n] ?: emptyList())).filter { !it.link }
            .flatMap { g -> Group.joined((g.main[n] ?: emptyList()) + (g.members[n] ?: emptyList()) + (g.partial[n] ?: emptyList())) }
            .flatMap { listOf(it.first, it.last + 1) }

    companion object {
        val NONE = Groups(emptyList())

        fun read(text: String): Groups {
            val a = JSONArray(text)
            fun spans(o: JSONObject?): Map<String, List<IntRange>> = o?.keys()?.asSequence()?.associateWith { k ->
                val s = o.getJSONArray(k)
                List(s.length()) { i -> s.getJSONArray(i).let { it.getInt(0)..it.getInt(1) } }
            } ?: emptyMap()
            return Groups(List(a.length()) { i ->
                val o = a.getJSONObject(i)
                Group(o.getString("id"), o.getString("n"), o.optString("t") == "vinculo", i, o.optInt("k"), spans(o.optJSONObject("p")), spans(o.optJSONObject("m")), spans(o.optJSONObject("c")))
            })
        }
    }
}
