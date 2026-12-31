package br.erick.paises

/*
 * The classes of a territory (the same as the "Classificar" list): chips on its card, and the article of each class.
 */

import android.content.Context
import android.content.Intent
import android.net.Uri
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.ScrollState
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.ExperimentalLayoutApi
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.selection.toggleable
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp

/** article of pt.wikipedia about each class; only where there is a right one (titles checked on Wikidata, 30/dez/2026) */
private val CLASS_ARTICLE: Map<String, String> = mapOf(
    "Monarquias" to "Monarquia", "Repúblicas" to "República", "Democracias" to "Democracia", "Ditaduras e regimes autoritários" to "Ditadura",
    "Regimes comunistas" to "Estado comunista", "Colônias e territórios dependentes" to "Território dependente",
    "Califado" to "Califado", "Canato" to "Canato", "Cidade-Estado" to "Cidade-estado", "Condado" to "Conde", "Confederação ou federação" to "Confederação",
    "Ducado" to "Ducado", "Emirado" to "Emirado", "Estado independente" to "Estado independente", "Estado religioso" to "Teocracia",
    "Imamato" to "Imame", "Império" to "Império", "Marquesado" to "Marquês", "Monarquia" to "Monarquia",
    "Povos, tribos e chefias" to "Chefatura", "Principado" to "Principado", "República" to "República", "Senhorio" to "Feudo", "Sultanato" to "Sultanato",
    "Colônia" to "Colónia", "Estado vassalo ou fantoche" to "Estado vassalo", "Governo de fato ou provisório" to "Governo provisório",
    "Governo rebelde ou rival" to "Insurgência", "Protetorado" to "Protetorado", "Província ou região autônoma" to "Região autônoma",
    "Sem reconhecimento pleno" to "Lista de Estados com reconhecimento limitado", "Território dependente" to "Território dependente",
    "Território sem governo" to "Terra nullius",
    "Democracia direta e diretorial" to "Democracia direta", "Democracia parlamentarista" to "Parlamentarismo", "Democracia presidencialista" to "Presidencialismo",
    "Ditadura fascista" to "Fascismo", "Ditadura militar" to "Ditadura militar", "Governo provisório" to "Governo provisório", "Monarquia absoluta" to "Monarquia absoluta",
    "Monarquia constitucional" to "Monarquia constitucional", "Monarquia parlamentarista" to "Parlamentarismo", "Oligarquia" to "Oligarquia",
    "Partido único" to "Unipartidarismo", "Partido único comunista" to "Estado comunista", "Regime de partido dominante" to "Sistema de partido dominante",
    "Regime personalista" to "Autocracia",
    "Cristianismo (todas as igrejas)" to "Cristianismo", "Islã (todos os ramos)" to "Islamismo", "Ateísmo de Estado" to "Ateísmo de Estado",
    "Budismo" to "Budismo", "Confucionismo" to "Confucionismo", "Cristianismo (vários ramos)" to "Cristianismo", "Cristianismo católico" to "Igreja Católica",
    "Cristianismo ortodoxo" to "Igreja Ortodoxa", "Cristianismo protestante" to "Protestantismo", "Hinduísmo" to "Hinduísmo", "Islã ibadita" to "Ibadismo",
    "Islã sunita" to "Sunismo", "Islã xiita" to "Xiismo", "Judaísmo" to "Judaísmo", "Religiões chinesas (confucionismo, taoismo e budismo)" to "Religião na China",
    "Religiões tradicionais" to "Religião étnica", "Sikhismo" to "Siquismo",
    // empires and unions (names of assets/grupos.json)
    "Império Angevino" to "Império Angevino",
    "Império Latino e vassalos" to "Império Latino",
    "Reino de Arles (suserania do Sacro Império)" to "Reino de Arles",
    "Império Russo, vassalos e uniões" to "Império Russo",
    "Canato Zungar e vassalos" to "Canato da Zungária",
    "Sultanato Mameluco e vassalos" to "Sultanato Mameluco do Cairo",
    "Wadai e tributários" to "Império de Uadai",
    "Califado Abássida" to "Califado Abássida",
    "Califado Omíada" to "Califado Omíada",
    "Califado Ortodoxo" to "Califado Ortodoxo",
    "Confederação Germânica" to "Confederação Germânica",
    "Confederação da Livônia" to "Confederação da Livônia",
    "Confederação do Reno" to "Confederação do Reno",
    "Dinastia Sui" to "Dinastia Sui",
    "Dinastia Tang" to "Dinastia Tang",
    "Dinastia Xin" to "Dinastia Xin",
    "Estados Papais" to "Estados Papais",
    "Estados cruzados" to "Estados cruzados",
    "Frância Ocidental" to "Frância Ocidental",
    "Frância Oriental" to "Frância Oriental",
    "Império Aiúbida" to "Império Aiúbida",
    "Império Bizantino" to "Império Bizantino",
    "Império Mogol" to "Império Mogol",
    "Império Mongol" to "Império Mongol",
    "Império Otomano" to "Império Otomano",
    "Império Samânida" to "Império Samânida",
    "Império Sassânida" to "Império Sassânida",
    "Império Seljúcida" to "Império Seljúcida",
    "Primeiro Canato Turco" to "Primeiro Canato Turco",
    "Reino da Borgonha" to "Reino da Borgonha",
    "Reino da França" to "Reino da França",
    "Reino da Germânia" to "Reino da Germânia",
    "Reino de Leão" to "Reino de Leão",
    "Rus de Kiev" to "Rus de Kiev",
    "União Ibérica" to "União Ibérica",
    "União de Kalmar" to "União de Kalmar",
    "Wu Oriental" to "Wu Oriental",
    "Yuan do Norte" to "Yuan do Norte",
    "Sultanatos do Decão" to "Sultanatos do Decão",
    "Sacro Império Romano" to "Sacro Império Romano-Germânico",
    "Dinastia Zhou" to "Dinastia Chou",
    "Três Reinos da China" to "Três Reinos",
    "Cinco Dinastias e Dez Reinos" to "Período das Cinco Dinastias e dos Dez Reinos",
    "Reinos Combatentes" to "Período dos Estados Combatentes",
    "Reinos de taifas de Al-Andalus" to "Taifa",
    "Reino da Itália" to "Reino Itálico",
    "Confederação Suíça e associados" to "Antiga Confederação Helvética",
    "Império Búlgaro" to "Primeiro Império Búlgaro",
    "Dinastia Han Ocidental" to "Dinastia Han",
    "Dinastia Han Oriental" to "Dinastia Han",
    "Império Romano (Ocidente e Oriente)" to "Império Romano",
    "União das Coroas (Inglaterra, Escócia e Irlanda)" to "União das Coroas",
)

/** true when the class has an article to open */
internal fun hasArticle(c: Category): Boolean = c.group != POWERS_GROUP && c.label in CLASS_ARTICLE

internal fun openArticle(ctx: Context, c: Category) {
    val title = CLASS_ARTICLE[c.label] ?: return
    try { ctx.startActivity(Intent(Intent.ACTION_VIEW, Uri.parse("https://pt.m.wikipedia.org/wiki/" + Uri.encode(title.replace(' ', '_'))))) } catch (_: Exception) {}
}

/** how the two families of religions end ("Islã (todos os ramos)") */
private val FAMILY = Regex("\\((todas as igrejas|todos os ramos)\\)$")

private fun chipText(c: Category) = if (c.group == POWERS_GROUP) "Sob controle: ${c.label}" else c.label

/** every class of the territory [name] (of [owner]) in [year]; a tap colours on the map all that share the class.
 *  [oneLine] (the closed card): a single line that scrolls sideways, so no row of chips is ever cut in half;
 *  the empires and unions are left out of it, as the card names them in rows of their own */
@OptIn(ExperimentalLayoutApi::class)
@Composable
fun ClassChips(model: AppModel, name: String, owner: String?, year: Int, oneLine: Boolean = false) {
    if (!model.listsReady) return
    val unit = remember(name, owner) { YearUnit("", name, "blank", 0.0, 0.0, emptyList(), true, 0.0, false, 0, owner) }
    val all = remember(unit, year) { model.categories.flatMap { it.second }.filter { it.matches(model.data, unit, year) } }
    // the card says each idea once: the broad groups ("Repúblicas", "Cristianismo (todas as igrejas)") stay in the list of
    // "Classificar", and show here only while one of them is colouring the map
    val oneReligion = all.count { it.group == RELIGION_GROUP } > 1
    val mine = all.filter { c -> model.isOn(c) || c.group != BIG_GROUP && !(oneReligion && FAMILY.containsMatchIn(c.label)) }
    val ctx = LocalContext.current
    if (oneLine) {
        val empires = remember(model.categories) { model.categories.filter { it.first == EMPIRES_GROUP }.flatMap { it.second }.map { it.id }.toSet() }
        val line = mine.filter { it.id !in empires }
        if (line.isEmpty()) return
        Row(Modifier.fillMaxWidth().padding(top = Space.s).horizontalScroll(remember(name, owner, year) { ScrollState(0) }), horizontalArrangement = Arrangement.spacedBy(Space.s)) {
            for (c in line) {
                ClassChip(model, c)
                if (model.isOn(c) && hasArticle(c)) SmallButton("Wikipédia") { openArticle(ctx, c) }
            }
        }
        return
    }
    if (mine.isEmpty()) return
    Text("Classificações (toque para colorir o mapa)", color = TextC, fontSize = Type.label, fontWeight = FontWeight.Bold,
        modifier = Modifier.padding(top = Space.m, bottom = Space.s).semantics { heading() })
    FlowRow(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(Space.s), verticalArrangement = Arrangement.spacedBy(Space.s)) {
        for (c in mine) ClassChip(model, c)
    }
    for (c in mine) if (model.isOn(c) && hasArticle(c)) {
        SmallButton("Wikipédia: ${c.label}", Modifier.padding(top = Space.s)) { openArticle(ctx, c) }
    }
}

@Composable
private fun ClassChip(model: AppModel, c: Category) {
    val on = model.isOn(c)
    Row(
        Modifier.heightIn(min = Sizes.touch).clip(ButtonShape).background(if (on) Surface2 else Surface)
            .border(if (on) 2.dp else 1.dp, if (on) Gold else Line, ButtonShape)
            .toggleable(value = on, enabled = on || model.filters.size < MAX_CATS, role = Role.Checkbox) { model.toggleFilter(c) }
            .padding(horizontal = Space.m),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        if (on) {
            Box(Modifier.size(18.dp).clip(CircleShape).background(opaque(model.colorOf(c))), contentAlignment = Alignment.Center) { Ico(11.dp, Color.White) { check(it) } }
            Spacer(Modifier.width(Space.s))
        }
        Text(chipText(c), color = TextC, fontSize = Type.label, fontWeight = if (on) FontWeight.Bold else FontWeight.Normal)
    }
}
