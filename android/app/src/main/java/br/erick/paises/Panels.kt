package br.erick.paises

import androidx.compose.foundation.selection.selectable
import androidx.compose.foundation.selection.toggleable
import androidx.compose.ui.semantics.Role
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.imePadding
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.lazy.itemsIndexed
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.BasicTextField
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.material3.Text
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.semantics.role
import androidx.compose.ui.text.style.TextDecoration
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.rotate
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.SolidColor
import androidx.compose.ui.platform.LocalConfiguration
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.semantics.stateDescription
import androidx.compose.ui.semantics.clearAndSetSemantics
import androidx.compose.ui.semantics.liveRegion
import androidx.compose.ui.semantics.LiveRegionMode
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.ImeAction
import androidx.compose.ui.text.input.KeyboardCapitalization
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

internal fun opaque(c: Int) = Color(c or 0xFF000000.toInt())

/** a list drawn as one card: only its first and last rows have round corners */
private fun cardShape(i: Int, n: Int) = RoundedCornerShape(
    topStart = if (i == 0) ui.radius.dp else 0.dp, topEnd = if (i == 0) ui.radius.dp else 0.dp,
    bottomStart = if (i == n - 1) ui.radius.dp else 0.dp, bottomEnd = if (i == n - 1) ui.radius.dp else 0.dp,
)

// ---------------------------------------------------------------- Buscar: a whole page, like Opções
private fun yearsText(years: List<IntRange>, from: Int, to: Int): String {
    fun one(r: IntRange) = when {
        r.first <= from && r.last >= to -> "todo o período"
        r.last >= to -> "desde ${if (r.first <= from) "antes de ${yearLabel(from)}" else yearLabel(r.first)}"
        r.first == r.last -> yearLabel(r.first)
        else -> "${if (r.first <= from) "antes de ${yearLabel(from)}" else yearLabel(r.first)}–${yearLabel(r.last)}"
    }
    val l = years.take(3).joinToString(", ") { one(it) }
    return if (years.size > 3) "$l…" else l
}

/** a region the search takes to before it has its own name: the map shows its peoples there until the first foundation (so no anachronistic name is put on the map) */
private class RegionAlias(val name: String, val hint: String, val year: Int, val lon: Double, val lat: Double) {
    val norm = normSearch(name)
}
private val REGION_ALIASES = listOf(
    RegionAlias("Loreto", "Região hoje peruana: no mapa, povos indígenas até 1633 (Loreto desde 1634)", 1600, -75.0, -4.5),
    RegionAlias("Napo", "Região hoje equatoriana: no mapa, povos indígenas até 1558 (Napo desde 1559)", 1550, -77.0, -1.0),
    RegionAlias("Beni", "Região hoje boliviana: no mapa, povos indígenas até 1681 (Beni desde 1682)", 1650, -65.5, -14.0),
)

/** how well [norm] answers [q], best first: the same name, a name that opens with it as a word, a word inside, a name or a word that starts with it, the rest */
internal fun searchRank(norm: String, q: String): Int {
    if (norm == q) return 0
    var best = 5
    var i = norm.indexOf(q)
    while (i >= 0) {
        val starts = i == 0 || !norm[i - 1].isLetterOrDigit()
        val ends = i + q.length == norm.length || !norm[i + q.length].isLetterOrDigit()
        if (starts) best = minOf(best, if (ends) (if (i == 0) 1 else 2) else (if (i == 0) 3 else 4))
        i = norm.indexOf(q, i + 1)
    }
    return best
}

/** a panel opened in the first moments, before its list is read */
@Composable
private fun Preparing() {
    Text("Preparando a lista…", color = Muted, fontSize = Type.note, modifier = Modifier.padding(24.dp).semantics { liveRegion = LiveRegionMode.Polite })
}

/** a row of the search: a territory, or an empire ([empire]) that opens to show its states ([inside] = one of them, under it) */
private class SearchRow(val name: String, val flag: String, val years: List<IntRange>, val territory: GeoData.Territory?, val empire: GeoData.Empire?, val inside: Boolean = false) {
    val key get() = if (empire != null && !inside) "g:" + empire.group.id else if (inside) empire!!.group.id + "/" + name else name
}

/** every territory that ever appears on the map */
@Composable
fun SearchScreen(model: AppModel, host: GlobeHost) {
    var q by remember { mutableStateOf("") }
    if (!model.listsReady) {
        Column(Modifier.fillMaxSize().background(Bg).swallow().statusBarsPadding()) {
            PageHeader("Buscar") { model.sideOpen = false }
            Preparing()
        }
        return
    }
    val all = model.data.territories
    val nq = normSearch(q.trim())
    // every word typed, in any order: "marrocos espanhol" finds "Marrocos (protetorado espanhol)"
    val words = nq.split(Regex("\\s+"))
    // among equally good answers, the ones that exist in the year of the ruler come first
    val year = model.year
    // with "Agrupar impérios" off the list is flat: an empire could not be shown as a whole on the map
    val empires = if (model.groupEmpires) model.data.empires else emptyList()
    val within = if (model.groupEmpires) model.data.empireOfTerritory else emptyMap()
    // the empires open in the list, by the id of the group
    var opened by rememberSaveable(stateSaver = androidx.compose.runtime.saveable.listSaver<Set<String>, String>({ it.toList() }, { it.toSet() })) { mutableStateOf(emptySet<String>()) }
    val top = remember(nq, year, model.groupEmpires) {
        fun of(t: GeoData.Territory) = SearchRow(t.name, t.flag, t.years, t, null)
        fun of(e: GeoData.Empire) = SearchRow(e.group.name, e.flag, e.years, null, e)
        val own = empires.mapTo(HashSet()) { it.group.name }   // the empire's own name is the item itself
        // whole list: a state of an empire is only inside its empire; a search finds it by itself too
        if (nq.isEmpty()) (all.filter { it.name !in within && it.name !in own }.map { it.norm to of(it) } + empires.map { it.norm to of(it) }).sortedBy { it.first }.map { it.second }
        else (empires.filter { e -> words.all { it in e.norm } }.map { it.norm to of(it) } + all.filter { t -> t.name !in own && words.all { it in t.norm } }.map { it.norm to of(it) })
            .sortedWith(compareBy<Pair<String, SearchRow>>({ searchRank(it.first, nq) }, { p -> if (p.second.years.any { year in it }) 0 else 1 })).map { it.second }
    }
    val list = remember(top, opened) {
        if (opened.isEmpty()) top
        else top.flatMap { r ->
            // the states that exist in the year of the ruler come first
            if (r.empire == null || r.empire.group.id !in opened) listOf(r)
            else listOf(r) + r.empire.states.sortedBy { t -> if (t.years.any { year in it }) 0 else 1 }.map { SearchRow(it.name, it.flag, it.years, it, r.empire, inside = true) }
        }
    }
    val regs = remember(nq) { if (nq.isEmpty()) emptyList() else REGION_ALIASES.filter { r -> words.all { it in r.norm } } }
    Column(Modifier.fillMaxSize().background(Bg).swallow().statusBarsPadding().navigationBarsPadding().imePadding()) {
        PageHeader("Buscar") { model.sideOpen = false }
        Row(
            Modifier.padding(horizontal = 16.dp).fillMaxWidth().height(52.dp).raised(ButtonShape).padding(start = 16.dp, end = 6.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            Ico(20.dp, Gold) { search(it) }
            Spacer(Modifier.width(12.dp))
            Box(Modifier.weight(1f), contentAlignment = Alignment.CenterStart) {
                if (q.isEmpty()) Text("Nome do território", color = Muted, fontSize = Type.row)
                BasicTextField(
                    value = q, onValueChange = { q = it }, singleLine = true,
                    textStyle = TextStyle(color = TextC, fontSize = Type.row), cursorBrush = SolidColor(Gold),
                    keyboardOptions = KeyboardOptions(capitalization = KeyboardCapitalization.Words, autoCorrectEnabled = false, imeAction = ImeAction.Search),
                    modifier = Modifier.fillMaxWidth(),
                )
            }
            if (q.isNotEmpty()) Box(Modifier.size(Sizes.touch).clip(CircleShape).clickable { q = "" }.semantics { contentDescription = "Apagar" }, contentAlignment = Alignment.Center) {
                Ico(16.dp, Muted) { close(it) }
            }
        }
        Text(
            if (top.isEmpty() && regs.isEmpty()) "Nenhum território com esse nome" else "${top.size + regs.size} resultados",
            color = Muted, fontSize = Type.label, modifier = Modifier.padding(start = 24.dp, top = 12.dp, bottom = 8.dp),
        )
        // each new query starts at its best answer (the list would stay on the row that was on top)
        val state = remember(nq) { androidx.compose.foundation.lazy.LazyListState() }
        LazyColumn(Modifier.fillMaxWidth().weight(1f).padding(horizontal = 16.dp), state = state) {
            if (regs.isNotEmpty()) items(regs, key = { "r:" + it.name }) { r ->
                Row(
                    Modifier.fillMaxWidth().clip(RoundedCornerShape(12.dp)).background(Sheet).heightIn(min = 64.dp)
                        .clickable(role = Role.Button, onClickLabel = "Ir para a região ${r.name}") { model.sideOpen = false; model.goToRegion(r.year, r.lon, r.lat, host) }.padding(horizontal = 14.dp, vertical = 10.dp),
                    verticalAlignment = Alignment.CenterVertically,
                ) {
                    Box(Modifier.size(40.dp).clip(CircleShape).background(Surface2), contentAlignment = Alignment.Center) {
                        Text(r.name.take(1), color = Gold, fontSize = Type.row, fontWeight = FontWeight.Bold)
                    }
                    Spacer(Modifier.width(14.dp))
                    Column(Modifier.weight(1f)) {
                        Text(r.name + " (região)", color = TextC, fontSize = Type.row, fontWeight = FontWeight.Medium, lineHeight = 20.sp)
                        Text(r.hint, color = Muted, fontSize = Type.label, lineHeight = 17.sp)
                    }
                }
                Spacer(Modifier.height(8.dp))
            }
            itemsIndexed(list, key = { _, r -> r.key }) { i, r ->
                val e = r.empire?.takeIf { !r.inside }
                Column(Modifier.fillMaxWidth().clip(cardShape(i, list.size)).background(if (r.inside) Surface2 else Sheet)) {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Row(
                            Modifier.weight(1f).heightIn(min = 64.dp).clickable(role = Role.Button, onClickLabel = "Ver no mapa") {
                                model.sideOpen = false
                                if (e != null) model.goToGroup(e.group, host) else model.goToTerritory(r.territory!!, host)
                            }.padding(start = if (r.inside) 30.dp else 14.dp, end = 14.dp, top = 10.dp, bottom = 10.dp),
                            verticalAlignment = Alignment.CenterVertically,
                        ) {
                            Box(Modifier.size(40.dp).clip(CircleShape).background(if (r.inside) Sheet else Surface2), contentAlignment = Alignment.Center) {
                                val img = flagImage(r.flag)
                                if (img != null) Image(img, null, Modifier.size(width = 28.dp, height = 20.dp).clip(RoundedCornerShape(3.dp)))
                                else Text(r.name.take(1), color = Gold, fontSize = Type.row, fontWeight = FontWeight.Bold)
                            }
                            Spacer(Modifier.width(14.dp))
                            Column(Modifier.weight(1f)) {
                                Text(r.name, color = TextC, fontSize = Type.row, fontWeight = FontWeight.Medium, lineHeight = 20.sp)
                                // found by its own name, it says what it was part of
                                if (r.territory != null && !r.inside) within[r.name]?.let { Text("Parte " + it.group.ofName, color = TextC, fontSize = Type.label, lineHeight = 17.sp) }
                                Text(yearsText(r.years, model.data.histFrom, model.data.histTo), color = Muted, fontSize = Type.label, lineHeight = 17.sp)
                            }
                        }
                        if (e != null) {
                            val open = e.group.id in opened
                            Row(
                                Modifier.heightIn(min = 64.dp).widthIn(min = Sizes.touch).clickable(role = Role.Button) { opened = if (open) opened - e.group.id else opened + e.group.id }
                                    .semantics { contentDescription = "${e.states.size} territórios ${e.group.ofName}"; stateDescription = if (open) "aberto" else "fechado" }
                                    .padding(horizontal = 14.dp),
                                verticalAlignment = Alignment.CenterVertically,
                            ) {
                                Text("${e.states.size}", color = Muted, fontSize = Type.label)
                                Spacer(Modifier.width(6.dp))
                                Box(Modifier.rotate(if (open) -90f else 90f)) { Ico(16.dp, Gold) { chevron(it, true) } }
                            }
                        }
                    }
                    if (i < list.size - 1) Box(Modifier.fillMaxWidth().padding(start = 68.dp).height(1.dp).background(Line.copy(alpha = .6f)))
                }
            }
        }
    }
}

// ---------------------------------------------------------------- Cores: a bottom sheet, so the globe is coloured in sight
@Composable
fun ColorsSheet(model: AppModel) {
    if (!model.listsReady) {
        Column(Modifier.sheet().padding(top = 6.dp)) {
            Box(Modifier.padding(start = 16.dp, end = 8.dp)) { SheetHeader("Categorias", { model.sideOpen = false }) {} }
            Preparing()
        }
        return
    }
    val groups = model.orderedCategories
    var group by rememberSaveable { mutableStateOf(groups.first().first) }
    // empires and unions: only those of the year on the globe (and the ones already chosen)
    val year = model.year
    val cats = (groups.firstOrNull { it.first == group }?.second ?: groups.first().second).filter { c -> c.present?.invoke(year) != false || model.isOn(c) }
    val maxH = (LocalConfiguration.current.screenHeightDp * 0.46f).dp
    Column(
        Modifier.sheet()
            .heightIn(max = maxH).padding(top = 6.dp),
    ) {
        Box(Modifier.padding(start = 16.dp, end = 8.dp)) {
            SheetHeader("Categorias", { model.sideOpen = false }) {
                if (model.filters.isNotEmpty()) SmallButton("Limpar") { model.clearFilters() }
            }
        }
        Row(Modifier.horizontalScroll(rememberScrollState()).padding(horizontal = 16.dp, vertical = 6.dp), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            for ((g, list) in groups) {
                val on = g == group
                // a dot on a group that has something chosen in it
                val used = list.any { model.isOn(it) }
                Row(
                    Modifier.height(Sizes.touch).clip(ButtonShape).background(if (on) Gold else Surface2).selectable(selected = on) { group = g }.padding(horizontal = 14.dp),
                    verticalAlignment = Alignment.CenterVertically,
                ) {
                    Text(g, color = if (on) OnGold else TextC, fontSize = Type.label, fontWeight = FontWeight.SemiBold, maxLines = 1)
                    if (used) { Spacer(Modifier.width(6.dp)); Box(Modifier.size(7.dp).clip(CircleShape).background(if (on) OnGold else Gold)) }
                }
            }
        }
        // each group starts at its top
        val state = remember(group) { androidx.compose.foundation.lazy.LazyListState() }
        if (cats.isEmpty()) Text("Nenhum em ${yearLabel(year)}.", color = Muted, fontSize = Type.label, modifier = Modifier.padding(16.dp))
        LazyColumn(Modifier.fillMaxWidth().weight(1f, fill = false), state = state) {
            itemsIndexed(cats, key = { _, c -> c.id }) { _, c ->
                val on = model.isOn(c)
                val full = !on && model.filters.size >= MAX_CATS
                Row(
                    Modifier.fillMaxWidth().heightIn(min = 48.dp).toggleable(value = on, enabled = !full, role = Role.Checkbox) { model.toggleFilter(c) }.padding(horizontal = 16.dp, vertical = 6.dp),
                    verticalAlignment = Alignment.CenterVertically,
                ) {
                    Box(
                        Modifier.size(24.dp).clip(CircleShape).background(if (on) opaque(model.colorOf(c)) else Surface2),
                        contentAlignment = Alignment.Center,
                    ) { if (on) Ico(14.dp, Color.White) { check(it) } }
                    Spacer(Modifier.width(14.dp))
                    Text(c.label, color = if (full) Muted else TextC, fontSize = Type.body, fontWeight = if (on) FontWeight.Bold else FontWeight.Normal, modifier = Modifier.weight(1f))
                    if (on) model.filterCount(c).let { n -> Text(if (n == 0) "nenhum" else "$n", color = Muted, fontSize = Type.label) }
                }
            }
        }
    }
}

/** the colours over the globe: what the yellows of a tapped territory mean, then the chosen categories (colour, name,
 *  how many territories this year, and a button to take each one off) */
@Composable
fun FilterKey(model: AppModel, host: GlobeHost, top: Dp) {
    Column(Modifier.padding(top = top + 8.dp, start = 10.dp).widthIn(max = 312.dp), verticalArrangement = Arrangement.spacedBy(6.dp)) {
        for (f in model.filters) {
            Row(Modifier.heightIn(min = Sizes.touch).raised(ButtonShape).padding(start = 12.dp, end = 2.dp), verticalAlignment = Alignment.CenterVertically) {
                Box(Modifier.size(12.dp).clip(CircleShape).background(opaque(model.colorOf(f))))
                Spacer(Modifier.width(8.dp))
                // a name with an article is underlined and opens it; one without is plain text
                val article = hasArticle(f)
                val open = if (!article) Modifier else Modifier.clickable(role = Role.Button, onClickLabel = "ler sobre o assunto") { openArticle(model, f) }
                Box(Modifier.weight(1f, fill = false).heightIn(min = Sizes.touch).then(open), contentAlignment = Alignment.CenterStart) {
                    Text(f.label, color = TextC, fontSize = Type.label, lineHeight = 16.sp, fontWeight = FontWeight.SemiBold, maxLines = 2, overflow = TextOverflow.Ellipsis,
                        textDecoration = if (article) TextDecoration.Underline else null)
                }
                // one territory of the category after another, back and forth round the globe
                StepArrow(false, "${f.label}: território anterior") { model.goToNext(f, host, -1, it) }
                val step = model.stepText(f)
                Text(step, color = Muted, fontSize = Type.caption, maxLines = 1, textAlign = TextAlign.Center,
                    modifier = Modifier.widthIn(min = 40.dp).semantics { contentDescription = "${f.label}: ${model.stepSpoken(f)}"; if ('/' in step) liveRegion = LiveRegionMode.Polite })
                StepArrow(true, "${f.label}: próximo território") { model.goToNext(f, host, 1, it) }
                Box(Modifier.size(Sizes.touch).clip(CircleShape).clickable { model.toggleFilter(f) }.semantics { contentDescription = "Tirar ${f.label}" }, contentAlignment = Alignment.Center) {
                    Ico(12.dp, Muted) { close(it) }
                }
            }
        }
        // under the categories: showing up at the first step, it does not push their arrows from under the finger
        val dep = model.depStep()
        if (model.cardPick() != null) Row(
            Modifier.background(Sheet, ButtonShape).padding(horizontal = 8.dp, vertical = 3.dp).semantics(mergeDescendants = true) {},
            verticalAlignment = Alignment.CenterVertically,
        ) {
            KeyDot(ui.pick, "Selecionado")
            if (model.mapHasSubs && dep == null) { Spacer(Modifier.width(8.dp)); KeyDot(ui.sub, "Dependentes") }
        }
        // with dependencies, their entry of the legend gets the arrows; from one of them, the name of the ruler leads back
        if (dep != null) Row(Modifier.heightIn(min = Sizes.touch).raised(ButtonShape).padding(start = 12.dp, end = 2.dp), verticalAlignment = Alignment.CenterVertically) {
            if (dep.current == null) Row(verticalAlignment = Alignment.CenterVertically) { KeyDot(ui.sub, "Dependentes") }
            else Box(Modifier.weight(1f, fill = false).heightIn(min = Sizes.touch).clickable(role = Role.Button, onClickLabel = "voltar") { model.backToRuler(host) }
                .semantics { contentDescription = "Voltar a ${dep.root}" }, contentAlignment = Alignment.CenterStart) {
                Text("\u21a9 ${dep.root.substringBefore(" (")}", color = TextC, fontSize = Type.label, maxLines = 1, overflow = TextOverflow.Ellipsis)
            }
            StepArrow(false, "Dependente anterior") { model.goToDependency(host, -1, it) }
            val count = if (dep.current == null) "${dep.total}" else "${dep.at + 1}/${dep.total}"
            Text(count, color = Muted, fontSize = Type.caption, maxLines = 1, textAlign = TextAlign.Center, modifier = Modifier.widthIn(min = 40.dp).semantics {
                contentDescription = if (dep.current == null) "${dep.total} dependentes" else "dependente ${dep.at + 1} de ${dep.total}: ${dep.current}"
                liveRegion = LiveRegionMode.Polite
            })
            StepArrow(true, "Próximo dependente") { model.goToDependency(host, 1, it) }
        }
    }
}

@Composable
private fun StepArrow(next: Boolean, label: String, step: (durMs: Long?) -> Unit) {
    Box(Modifier.size(width = 40.dp, height = Sizes.touch).clip(ButtonShape).holdRepeat(step = step).semantics { contentDescription = label },
        contentAlignment = Alignment.Center) { Ico(14.dp, Gold) { chevron(it, next) } }
}

/** one colour of the legend; the text says it, so the colour is never the only clue */
@Composable
private fun KeyDot(color: Int, text: String) {
    Box(Modifier.size(8.dp).clip(CircleShape).background(opaque(color)))
    Spacer(Modifier.width(4.dp))
    Text(text, color = TextC, fontSize = Type.micro)
}
