package br.erick.paises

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
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.ImeAction
import androidx.compose.ui.text.input.KeyboardCapitalization
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

private fun opaque(c: Int) = Color(c or 0xFF000000.toInt())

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

/** every territory that ever appears on the map */
@Composable
fun SearchScreen(model: AppModel, host: GlobeHost) {
    var q by remember { mutableStateOf("") }
    val all = model.data.territories
    val nq = normSearch(q.trim())
    val list = remember(nq) {
        if (nq.isEmpty()) all else all.filter { nq in it.norm }.sortedBy { if (it.norm.startsWith(nq)) 0 else 1 }
    }
    Column(Modifier.fillMaxSize().background(Bg).swallow().statusBarsPadding().navigationBarsPadding().imePadding()) {
        Box(
            Modifier.padding(start = 8.dp, top = 8.dp).size(44.dp).clip(CircleShape).clickable { model.sideOpen = false }.semantics { contentDescription = "Voltar" },
            contentAlignment = Alignment.Center,
        ) { Ico(22.dp, TextC) { chevron(it, false) } }
        Text("Buscar", color = TextC, fontSize = 30.sp, fontWeight = FontWeight.Bold, modifier = Modifier.padding(start = 24.dp, top = 4.dp, bottom = 14.dp))
        Row(
            Modifier.padding(horizontal = 16.dp).fillMaxWidth().height(52.dp).raised(ButtonShape).padding(start = 16.dp, end = 6.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            Ico(20.dp, Gold) { search(it) }
            Spacer(Modifier.width(12.dp))
            Box(Modifier.weight(1f), contentAlignment = Alignment.CenterStart) {
                if (q.isEmpty()) Text("Nome do território", color = Muted, fontSize = 16.sp)
                BasicTextField(
                    value = q, onValueChange = { q = it }, singleLine = true,
                    textStyle = TextStyle(color = TextC, fontSize = 16.sp), cursorBrush = SolidColor(Gold),
                    keyboardOptions = KeyboardOptions(capitalization = KeyboardCapitalization.Words, autoCorrectEnabled = false, imeAction = ImeAction.Search),
                    modifier = Modifier.fillMaxWidth(),
                )
            }
            if (q.isNotEmpty()) Box(Modifier.size(40.dp).clip(CircleShape).clickable { q = "" }.semantics { contentDescription = "Apagar" }, contentAlignment = Alignment.Center) {
                Ico(16.dp, Muted) { close(it) }
            }
        }
        Text(
            if (list.isEmpty()) "Nenhum território com esse nome" else "${list.size} territórios",
            color = Muted, fontSize = 13.sp, modifier = Modifier.padding(start = 24.dp, top = 12.dp, bottom = 8.dp),
        )
        LazyColumn(Modifier.fillMaxWidth().weight(1f).padding(horizontal = 16.dp)) {
            itemsIndexed(list, key = { _, t -> t.name }) { i, t ->
                Column(Modifier.fillMaxWidth().clip(cardShape(i, list.size)).background(Sheet)) {
                    Row(
                        Modifier.fillMaxWidth().heightIn(min = 64.dp).clickable { model.sideOpen = false; model.goToTerritory(t, host) }.padding(horizontal = 14.dp, vertical = 10.dp),
                        verticalAlignment = Alignment.CenterVertically,
                    ) {
                        Box(Modifier.size(40.dp).clip(CircleShape).background(Surface2), contentAlignment = Alignment.Center) {
                            val img = flagImage(t.flag)
                            if (img != null) Image(img, null, Modifier.size(width = 28.dp, height = 20.dp).clip(RoundedCornerShape(3.dp)))
                            else Text(t.name.take(1), color = Gold, fontSize = 16.sp, fontWeight = FontWeight.Bold)
                        }
                        Spacer(Modifier.width(14.dp))
                        Column(Modifier.weight(1f)) {
                            Text(t.name, color = TextC, fontSize = 16.sp, fontWeight = FontWeight.Medium, lineHeight = 20.sp)
                            Text(yearsText(t, model.data.histFrom, model.data.histTo), color = Muted, fontSize = 13.sp, lineHeight = 17.sp)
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
    val groups = remember { categoryGroups(model.data) }
    var group by rememberSaveable { mutableStateOf(groups.first().first) }
    val cats = groups.firstOrNull { it.first == group }?.second ?: groups.first().second
    val maxH = (LocalConfiguration.current.screenHeightDp * 0.46f).dp
    Column(
        Modifier.fillMaxWidth().clip(RoundedCornerShape(topStart = ui.radius.dp, topEnd = ui.radius.dp)).background(Sheet).swallow()
            .heightIn(max = maxH).padding(top = 6.dp),
    ) {
        Row(Modifier.padding(start = 16.dp, end = 10.dp), verticalAlignment = Alignment.CenterVertically) {
            Text("Cores por categoria", color = TextC, fontSize = 17.sp, fontWeight = FontWeight.Bold, modifier = Modifier.weight(1f))
            if (model.filters.isNotEmpty()) Box(Modifier.height(36.dp).clip(ButtonShape).background(Surface2).clickable { model.clearFilters() }.padding(horizontal = 12.dp), contentAlignment = Alignment.Center) {
                Text("Limpar", color = TextC, fontSize = 13.sp, fontWeight = FontWeight.SemiBold)
            }
            Spacer(Modifier.width(4.dp))
            Box(Modifier.size(44.dp).clip(CircleShape).clickable { model.sideOpen = false }.semantics { contentDescription = "Fechar" }, contentAlignment = Alignment.Center) {
                Ico(18.dp, Ink) { close(it) }
            }
        }
        Row(Modifier.horizontalScroll(rememberScrollState()).padding(horizontal = 16.dp, vertical = 6.dp), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            for ((g, list) in groups) {
                val on = g == group
                // a dot on a group that has something chosen in it
                val used = list.any { model.isOn(it) }
                Row(
                    Modifier.height(36.dp).clip(ButtonShape).background(if (on) Gold else Surface2).clickable { group = g }.padding(horizontal = 14.dp),
                    verticalAlignment = Alignment.CenterVertically,
                ) {
                    Text(g, color = if (on) OnGold else TextC, fontSize = 13.sp, fontWeight = FontWeight.SemiBold, maxLines = 1)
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
                    Modifier.fillMaxWidth().heightIn(min = 48.dp).clickable(enabled = !full) { model.toggleFilter(c) }.padding(horizontal = 16.dp, vertical = 6.dp),
                    verticalAlignment = Alignment.CenterVertically,
                ) {
                    Box(
                        Modifier.size(24.dp).clip(CircleShape).background(if (on) opaque(model.colorOf(c)) else Surface2),
                        contentAlignment = Alignment.Center,
                    ) { if (on) Ico(14.dp, Color.White) { check(it) } }
                    Spacer(Modifier.width(14.dp))
                    Text(c.label, color = if (full) Muted else TextC, fontSize = 15.sp, fontWeight = if (on) FontWeight.Bold else FontWeight.Normal, modifier = Modifier.weight(1f))
                    if (on) model.filterCount(c).let { n -> Text(if (n == 0) "nenhum" else "$n", color = Muted, fontSize = 13.sp) }
                }
            }
        }
    }
}

/** the chosen categories over the globe: colour, name, how many territories this year, and a button to take each one off */
@Composable
fun FilterKey(model: AppModel, top: Dp) {
    Column(Modifier.padding(top = top + 8.dp, start = 10.dp).widthIn(max = 260.dp), verticalArrangement = Arrangement.spacedBy(6.dp)) {
        for (f in model.filters) {
            Row(Modifier.height(36.dp).raised(ButtonShape).padding(start = 12.dp, end = 2.dp), verticalAlignment = Alignment.CenterVertically) {
                Box(Modifier.size(12.dp).clip(CircleShape).background(opaque(model.colorOf(f))))
                Spacer(Modifier.width(8.dp))
                Text(f.label, color = TextC, fontSize = 13.sp, fontWeight = FontWeight.SemiBold, maxLines = 1, overflow = TextOverflow.Ellipsis, modifier = Modifier.weight(1f, fill = false))
                Spacer(Modifier.width(6.dp))
                Text("${model.filterCount(f)}", color = Muted, fontSize = 12.sp, maxLines = 1)
                Box(Modifier.size(32.dp).clip(CircleShape).clickable { model.toggleFilter(f) }.semantics { contentDescription = "Tirar ${f.label}" }, contentAlignment = Alignment.Center) {
                    Ico(12.dp, Muted) { close(it) }
                }
            }
        }
    }
}
