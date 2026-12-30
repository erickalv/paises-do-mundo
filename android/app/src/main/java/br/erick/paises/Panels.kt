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
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.SolidColor
import androidx.compose.ui.platform.LocalConfiguration
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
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
private fun yearsText(t: GeoData.Territory, from: Int, to: Int): String {
    fun one(r: IntRange) = when {
        r.first <= from && r.last >= to -> "todo o período"
        r.last >= to -> "desde ${if (r.first <= from) "antes de ${yearLabel(from)}" else yearLabel(r.first)}"
        r.first == r.last -> yearLabel(r.first)
        else -> "${if (r.first <= from) "antes de ${yearLabel(from)}" else yearLabel(r.first)}–${yearLabel(r.last)}"
    }
    val l = t.years.take(3).joinToString(", ") { one(it) }
    return if (t.years.size > 3) "$l…" else l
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
    val list = remember(nq, year) {
        if (nq.isEmpty()) all else all.filter { t -> words.all { it in t.norm } }.sortedWith(compareBy({ it: GeoData.Territory -> searchRank(it.norm, nq) }, { t: GeoData.Territory -> if (t.years.any { year in it }) 0 else 1 }))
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
            if (list.isEmpty() && regs.isEmpty()) "Nenhum território com esse nome" else "${list.size + regs.size} resultados",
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
            itemsIndexed(list, key = { _, t -> t.name }) { i, t ->
                Column(Modifier.fillMaxWidth().clip(cardShape(i, list.size)).background(Sheet)) {
                    Row(
                        Modifier.fillMaxWidth().heightIn(min = 64.dp).clickable { model.sideOpen = false; model.goToTerritory(t, host) }.padding(horizontal = 14.dp, vertical = 10.dp),
                        verticalAlignment = Alignment.CenterVertically,
                    ) {
                        Box(Modifier.size(40.dp).clip(CircleShape).background(Surface2), contentAlignment = Alignment.Center) {
                            val img = flagImage(t.flag)
                            if (img != null) Image(img, null, Modifier.size(width = 28.dp, height = 20.dp).clip(RoundedCornerShape(3.dp)))
                            else Text(t.name.take(1), color = Gold, fontSize = Type.row, fontWeight = FontWeight.Bold)
                        }
                        Spacer(Modifier.width(14.dp))
                        Column(Modifier.weight(1f)) {
                            Text(t.name, color = TextC, fontSize = Type.row, fontWeight = FontWeight.Medium, lineHeight = 20.sp)
                            Text(yearsText(t, model.data.histFrom, model.data.histTo), color = Muted, fontSize = Type.label, lineHeight = 17.sp)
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
    val groups = model.categories
    var group by rememberSaveable { mutableStateOf(groups.first().first) }
    val cats = groups.firstOrNull { it.first == group }?.second ?: groups.first().second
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
    val ctx = androidx.compose.ui.platform.LocalContext.current
    Column(Modifier.padding(top = top + 8.dp, start = 10.dp).widthIn(max = 300.dp), verticalArrangement = Arrangement.spacedBy(6.dp)) {
        if (model.cardPick() != null) Row(
            Modifier.heightIn(min = 32.dp).raised(ButtonShape).padding(horizontal = 12.dp, vertical = 6.dp).semantics(mergeDescendants = true) {},
            verticalAlignment = Alignment.CenterVertically,
        ) {
            KeyDot(ui.pick, "Selecionado")
            if (model.mapHasSubs) { Spacer(Modifier.width(12.dp)); KeyDot(ui.sub, "Dependentes e ocupados") }
        }
        for (f in model.filters) {
            Row(Modifier.height(Sizes.touch).raised(ButtonShape).padding(start = 12.dp, end = 2.dp), verticalAlignment = Alignment.CenterVertically) {
                Box(Modifier.size(12.dp).clip(CircleShape).background(opaque(model.colorOf(f))))
                Spacer(Modifier.width(8.dp))
                Text(f.label, color = TextC, fontSize = Type.label, fontWeight = FontWeight.SemiBold, maxLines = 1, overflow = TextOverflow.Ellipsis, modifier = Modifier.weight(1f, fill = false))
                // the count, with a small arrow, takes the globe to one territory of the category after another
                Row(
                    Modifier.height(Sizes.touch).widthIn(min = Sizes.touch).clip(ButtonShape)
                        .clickable(role = Role.Button, onClickLabel = "ir para o próximo") { model.goToNext(f, host) }
                        .semantics(mergeDescendants = true) { contentDescription = "${f.label}: ${model.stepText(f)}" },
                    horizontalArrangement = Arrangement.Center, verticalAlignment = Alignment.CenterVertically,
                ) {
                    Text(model.stepText(f), color = Muted, fontSize = Type.caption, maxLines = 1, modifier = Modifier.padding(start = 6.dp))
                    Ico(12.dp, Gold) { chevron(it, true) }
                }
                if (hasArticle(f)) Box(Modifier.size(Sizes.touch).clip(CircleShape).clickable(role = Role.Button) { openArticle(ctx, f) }.semantics { contentDescription = "Abrir ${f.label} na Wikipédia" }, contentAlignment = Alignment.Center) {
                    Text("W", color = Gold, fontSize = Type.label, fontWeight = FontWeight.Bold, modifier = Modifier.clearAndSetSemantics {})
                }
                Box(Modifier.size(Sizes.touch).clip(CircleShape).clickable { model.toggleFilter(f) }.semantics { contentDescription = "Tirar ${f.label}" }, contentAlignment = Alignment.Center) {
                    Ico(12.dp, Muted) { close(it) }
                }
            }
        }
    }
}

/** one colour of the legend; the text says it, so the colour is never the only clue */
@Composable
private fun KeyDot(color: Int, text: String) {
    Box(Modifier.size(12.dp).clip(CircleShape).background(opaque(color)))
    Spacer(Modifier.width(6.dp))
    Text(text, color = TextC, fontSize = Type.caption, fontWeight = FontWeight.SemiBold)
}
