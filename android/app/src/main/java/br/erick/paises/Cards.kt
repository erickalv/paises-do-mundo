package br.erick.paises

/*
 * The card of the tapped place and the head of the card of a ruler.
 */

import androidx.compose.foundation.Image
import androidx.compose.animation.animateContentSize
import androidx.compose.foundation.gestures.Orientation
import androidx.compose.foundation.gestures.draggable
import androidx.compose.foundation.gestures.rememberDraggableState
import androidx.compose.runtime.mutableFloatStateOf
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyRow
import androidx.compose.foundation.lazy.rememberLazyListState
import androidx.compose.foundation.ScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.produceState
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.ImageBitmap
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalConfiguration
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.semantics.LiveRegionMode
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.liveRegion
import androidx.compose.ui.semantics.selected
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.semantics.stateDescription
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.delay
import kotlinx.coroutines.withContext

// ---------------------------------------------------------------- card of the tapped place
/** Two sizes: a small summary (flag, name, one line), so the map stays in sight, and the whole card (facts, classes,
 *  who is in power and who ruled here before), pulled up or opened with the handle. Pulled down, it is small again. */
@Composable
fun PlaceCard(model: AppModel) {
    val (point, pk) = model.cardPick() ?: return
    val year = model.year
    val data = model.data
    // another place starts small
    var more by remember(point) { mutableStateOf(false) }
    var reigns by remember(point) { mutableStateOf<List<Reign>?>(null) }
    LaunchedEffect(point, more) { if (more && reigns == null) reigns = withContext(Dispatchers.Default) { data.timeline(point[0], point[1], point[2].toInt()) } }
    // open, a bit over a third of the screen at most: with the ruler under it, the globe keeps a useful size;
    // the small size is as tall as its three lines
    val maxH = (LocalConfiguration.current.screenHeightDp * 0.38f).dp
    val pull = with(LocalDensity.current) { 24.dp.toPx() }
    var dragged by remember { mutableFloatStateOf(0f) }

    val owner = pk.owner
    // tapped in the first moments: what is still being read shows up when it arrives
    val lists = model.listsReady
    val facts = listOfNotNull(
        (if (lists) data.kindOf(pk.name, year) else null)?.let { "Forma de Estado" to it },
        (if (lists) data.systemOf(pk.name, year) else null)?.let { "Sistema de governo" to it },
        owner?.let { if (it.first().isLowerCase()) "Situação" to it.replaceFirstChar { c -> c.uppercaseChar() } else "Pertence a" to it },
        (if (lists && more) data.religionOf(pk.name, year) else null)?.let { "Religião" to it },
    )
    val people = remember(pk.name, year, lists, more) { if (lists && more) model.rulers(pk.name) else emptyList() }

    Column(
        // the lists inside scroll first; a drag on anything else moves between the two sizes
        Modifier.sheet().draggable(rememberDraggableState { dragged += it }, Orientation.Vertical,
            onDragStarted = { dragged = 0f }, onDragStopped = { if (dragged < -pull) more = true else if (dragged > pull) more = false })
            .animateContentSize().heightIn(max = maxH).padding(start = Space.l, end = Space.s, bottom = Space.s),
    ) {
        // the handle: a tap does the same as pulling
        Column(
            Modifier.fillMaxWidth().heightIn(min = 28.dp).clip(ButtonShape)
                .clickable(role = Role.Button, onClickLabel = if (more) "diminuir a ficha" else "abrir a ficha inteira") { more = !more }
                .semantics(mergeDescendants = true) { contentDescription = if (more) "Diminuir a ficha" else "Abrir a ficha inteira"; stateDescription = if (more) "aberta" else "resumo" },
            horizontalAlignment = Alignment.CenterHorizontally, verticalArrangement = Arrangement.Center,
        ) {
            Box(Modifier.size(width = 36.dp, height = 4.dp).clip(CircleShape).background(Line2))
        }
        Row(verticalAlignment = Alignment.CenterVertically) {
            val img = flagImage(pk.flag)
            if (img != null) {
                Image(img, null, contentScale = ContentScale.Crop, modifier = Modifier.size(width = 48.dp, height = 34.dp)
                    .clip(RoundedCornerShape(5.dp)).border(1.dp, Line, RoundedCornerShape(5.dp)))
                Spacer(Modifier.width(Space.m))
            }
            Column(Modifier.weight(1f)) {
                val base = pk.name.substringBefore(" (").ifEmpty { "Sem informação neste ano" }
                val note = if (base != pk.name) pk.name.substringAfter(" (").removeSuffix(")").replaceFirstChar { it.uppercaseChar() } else null
                Text(base, color = TextC, fontSize = Type.title, fontWeight = FontWeight.Bold, maxLines = 2, overflow = TextOverflow.Ellipsis, lineHeight = 24.sp,
                    modifier = Modifier.semantics { heading() })
                if (note != null) Text(note, color = Muted, fontSize = Type.caption, lineHeight = 15.sp)
                pk.period?.let { Text(it, color = Muted, fontSize = Type.caption, lineHeight = 15.sp) }
            }
            Spacer(Modifier.width(Space.xs))
            IconAction("Fechar", { model.closeCard() }) { close(it) }
        }
        if (!more) {
            // the empire it is part of (or the whole one that is lit up) also shows in the small size
            val part = if (lists) model.pickedGroup(year)?.let { "Conjunto inteiro: ${it.name}" }
                ?: model.empireOf(pk.name, year)?.takeIf { !it.isMain(pk.name, year) }?.let { "Parte ${it.ofName}" } else null
            val line = if (!lists) "Preparando os dados…" else (listOfNotNull(part) + facts.map { if (it.first == "Pertence a") "Pertence a ${it.second}" else it.second }).joinToString(" · ")
            if (line.isNotEmpty()) Text(line, color = TextC, fontSize = Type.label, maxLines = 2, overflow = TextOverflow.Ellipsis,
                modifier = Modifier.padding(top = Space.s, end = Space.s))
        } else {
            // another place starts at its top
            val scroll = remember(point) { ScrollState(0) }
            Box(Modifier.weight(1f, fill = false)) {
            Column(Modifier.verticalScroll(scroll).padding(end = Space.s)) {
                // who is in power comes first: further down it fell below what the open card shows
                if (people.isNotEmpty()) {
                    Section("No poder em ${yearLabel(year)}")
                    Column(Modifier.fillMaxWidth().clip(ButtonShape).background(Surface)) {
                        val place = pk.name.substringBefore(" (")
                        for (p in people) RulerRow(p) { model.openLeader(p, place, point[0], point[1]) }
                    }
                }
                if (lists) Empires(model, pk.name, year, Int.MAX_VALUE)
                if (facts.isNotEmpty()) Facts(facts, pk.name)
                if (pk.known) ClassChips(model, pk.name, owner, year)
                if (!lists) Text("Preparando os dados…", color = Muted, fontSize = Type.caption, modifier = Modifier.padding(top = Space.s).semantics { liveRegion = LiveRegionMode.Polite })
                // everything scrolls together: a part held in sight below squeezed the rows above it into an empty strip
                Section("Quem governou aqui")
                val list = reigns
                if (list == null) Text("Procurando…", color = Muted, fontSize = Type.caption, modifier = Modifier.heightIn(min = Sizes.touch).semantics { liveRegion = LiveRegionMode.Polite })
                else Reigns(model, list)
            }
            // fades out where there is more below, instead of a row cut dry
            if (scroll.canScrollForward) Box(Modifier.align(Alignment.BottomCenter).fillMaxWidth().height(20.dp).background(Brush.verticalGradient(listOf(Solid.copy(alpha = 0f), Solid))))
            }
        }
    }
}

/** "Parte do Sacro Império Romano" and the unions and leagues of the place: a tap lights up the whole of it on the map */
@Composable
private fun Empires(model: AppModel, name: String, year: Int, max: Int) {
    val whole = model.pickedGroup(year)
    if (whole != null) {
        val what = remember(whole, year) {
            val names = model.data.unitsOn(year).filter { whole.has(it.name, year) || whole.hasPart(it.name, year) }.map { it.name }.distinct()
            // few of them go by name: "2 territórios" hid that one of the two was Dinamarca-Noruega
            val short = names.map { it.substringBefore(" (") }.distinct()
            if (names.size > 4) "${names.size} territórios no mapa" else if (short.size == 1) short[0] else short.dropLast(1).joinToString(", ") + " e " + short.last()
        }
        Text(if (name == whole.name) "Conjunto inteiro: $what" else "${whole.name}, conjunto inteiro: $what", color = TextC, fontSize = Type.label,
            modifier = Modifier.padding(top = Space.s).semantics { liveRegion = LiveRegionMode.Polite })
        return
    }
    val rows = remember(name, year) {
        listOfNotNull(model.empireOf(name, year)?.let { it to if (it.isMain(name, year)) "Ver com todos os territórios" else "Parte ${it.ofName}" }) +
            model.partlyIn(name, year).map { it to "Só uma parte é ${it.ofName}" } +
            model.linksOf(name, year).map { it to "Grupo: ${it.name}" + if (it.hasPart(name, year)) " (só uma parte)" else "" }
    }
    for ((g, text) in rows.take(max)) Row(
        Modifier.fillMaxWidth().heightIn(min = Sizes.touch).clip(ButtonShape).clickable(role = Role.Button, onClickLabel = "mostrar tudo no mapa") { model.selectGroup(g) },
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Text(text, color = Gold, fontSize = Type.label, fontWeight = FontWeight.SemiBold, modifier = Modifier.weight(1f))
        Ico(16.dp, Muted) { chevron(it, true) }
    }
}

/** label and value, one fact per line, in a box; a term with an explanation opens it on a tap */
@Composable
private fun Facts(facts: List<Pair<String, String>>, place: String) {
    Column(Modifier.fillMaxWidth().padding(top = Space.s).clip(ButtonShape).background(Surface).padding(horizontal = Space.m)) {
        for ((i, f) in facts.withIndex()) {
            if (i > 0) Box(Modifier.fillMaxWidth().height(1.dp).background(Line.copy(alpha = .6f)))
            TermRow(f.first, f.second, place)
        }
    }
}

@Composable
private fun Section(title: String) = Text(title, color = TextC, fontSize = Type.label, fontWeight = FontWeight.Bold,
    modifier = Modifier.padding(top = Space.m, bottom = Space.s).semantics { heading() })

/** a person in power: portrait, name, title and years; a tap opens their card */
@Composable
private fun RulerRow(p: LeaderPerson, onClick: () -> Unit) {
    Row(
        Modifier.fillMaxWidth().heightIn(min = 60.dp).clickable(role = Role.Button, onClickLabel = "ver a ficha", onClick = onClick).padding(horizontal = Space.m, vertical = Space.s),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Portrait(portraitOf(p.photo, 120), Modifier.size(44.dp).clip(CircleShape))
        Spacer(Modifier.width(Space.m))
        Column(Modifier.weight(1f)) {
            Text(p.name, color = TextC, fontSize = Type.note, fontWeight = FontWeight.Bold)
            Text(p.title, color = Gold, fontSize = Type.caption)
            Text(p.years, color = Muted, fontSize = Type.caption)
        }
        Ico(16.dp, Muted) { chevron(it, true) }
    }
}

/** the names this place had, in order, as small cards; the one of the chosen year is marked */
@Composable
private fun Reigns(model: AppModel, list: List<Reign>) {
    val year = model.year
    val now = list.indexOfLast { it.y0 <= year }
    val state = rememberLazyListState()
    LaunchedEffect(now, list) { if (now >= 0) state.scrollToItem((now - 1).coerceAtLeast(0)) }
    LazyRow(state = state, horizontalArrangement = Arrangement.spacedBy(Space.s)) {
        items(list.size) { i ->
            val r = list[i]
            // the first name of the ruler has no known start
            val from = if (r.y0 <= model.data.histFrom) "antes" else if (r.openStart) "já em ${yearLabel(r.y0)}" else yearLabel(r.y0)
            Column(
                Modifier.width(116.dp).clip(ButtonShape).background(if (i == now) Surface2 else Surface)
                    .then(if (i == now) Modifier.border(2.dp, Gold, ButtonShape) else Modifier)
                    .clickable(role = Role.Button, onClickLabel = "ir para ${yearLabel(r.y0)}") { model.playing = false; model.year = r.y0; model.jumpTo = r.y0 }
                    .semantics { selected = i == now }.padding(Space.s),
            ) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    flagImage(r.flag)?.let {
                        Image(it, null, contentScale = ContentScale.Crop, modifier = Modifier.size(width = 22.dp, height = 15.dp).clip(RoundedCornerShape(2.dp)))
                        Spacer(Modifier.width(6.dp))
                    }
                    Text(from, color = TextC, fontSize = Type.caption, fontWeight = FontWeight.Bold)
                }
                Text(r.name, color = if (i == now) TextC else Muted, fontSize = Type.micro, lineHeight = 14.sp, minLines = 2, maxLines = 2, overflow = TextOverflow.Ellipsis,
                    modifier = Modifier.padding(top = 3.dp))
            }
        }
    }
}

// ---------------------------------------------------------------- portraits
/** a portrait from Wikimedia Commons (the same files and disk cache as the cards on the map); null until it is read */
@Composable
private fun portraitOf(file: String?, px: Int): ImageBitmap? {
    val dir = LocalContext.current.cacheDir
    val img by produceState<ImageBitmap?>(null, file) {
        value = null
        if (file == null) return@produceState
        fun read() = try { commonsThumb(file, px, dir)?.asImageBitmap() } catch (_: Exception) { null }
        // the first read on a cold connection sometimes fails: one more try
        value = withContext(Dispatchers.IO) { read() } ?: run { delay(1500); withContext(Dispatchers.IO) { read() } }
    }
    return img
}

/** the picture, cropped from the top (where the face is), or a silhouette */
@Composable
private fun Portrait(img: ImageBitmap?, modifier: Modifier) {
    Box(modifier.background(Surface2), contentAlignment = Alignment.Center) {
        if (img == null) Ico(24.dp, Muted) { person(it) }
        else Image(img, null, contentScale = ContentScale.Crop, alignment = Alignment.TopCenter, modifier = Modifier.matchParentSize())
    }
}

/** two quiet links under the head of a ruler: who came before and who came after */
@Composable
internal fun Neighbours(model: AppModel, p: LeaderPerson) {
    val before = remember(p) { model.neighbour(p, false) }
    val after = remember(p) { model.neighbour(p, true) }
    if (before == null && after == null) return
    Row(Modifier.fillMaxWidth().padding(top = Space.xs)) {
        @Composable
        fun link(n: AppModel.Neighbour?, next: Boolean, modifier: Modifier) {
            if (n == null) Spacer(modifier)
            else Row(
                modifier.heightIn(min = Sizes.touch).clip(ButtonShape).clickable(role = Role.Button, onClickLabel = "ver a ficha") { model.openNeighbour(next) }
                    .semantics(mergeDescendants = true) {
                        contentDescription = (if (next) "Depois: " else "Antes: ") + n.name + (n.regime?.let { ", outro regime: $it" } ?: "")
                    },
                horizontalArrangement = if (next) Arrangement.End else Arrangement.Start, verticalAlignment = Alignment.CenterVertically,
            ) {
                if (!next) Ico(14.dp, if (n.regime != null) Gold else Muted) { chevron(it, false) }
                Column(Modifier.weight(1f, fill = false).padding(horizontal = Space.xs), horizontalAlignment = if (next) Alignment.End else Alignment.Start) {
                    Text(n.name, color = Muted, fontSize = Type.caption, maxLines = 1, overflow = TextOverflow.Ellipsis)
                    // the arrow leaves the regime: say to which
                    n.regime?.let { Text(if (next) "Novo regime: $it" else "Regime anterior: $it", color = Gold, fontSize = Type.micro, lineHeight = 13.sp, maxLines = 2, overflow = TextOverflow.Ellipsis) }
                }
                if (next) Ico(14.dp, if (n.regime != null) Gold else Muted) { chevron(it, true) }
            }
        }
        link(before, false, Modifier.weight(1f))
        Spacer(Modifier.width(Space.s))
        link(after, true, Modifier.weight(1f))
    }
}

/** head of the card of a ruler: portrait beside title, name, place and years; [fallback] is the picture of the article */
@Composable
internal fun LeaderHead(p: LeaderPerson, place: String, fallback: ImageBitmap?, onClose: () -> Unit) {
    Row(verticalAlignment = Alignment.Top) {
        // the small one, already read for the map or the row, shows while the large one comes (or if it does not)
        val small = portraitOf(p.photo, 120)
        Portrait(portraitOf(p.photo, 250) ?: small ?: fallback, Modifier.size(width = 104.dp, height = 132.dp).clip(ButtonShape).border(1.dp, Line, ButtonShape))
        Spacer(Modifier.width(14.dp))
        Column(Modifier.weight(1f)) {
            Text(p.title, color = Gold, fontSize = Type.label, fontWeight = FontWeight.Bold)
            Spacer(Modifier.height(Space.xs))
            Text(p.name, color = TextC, fontSize = Type.title, fontWeight = FontWeight.Bold, lineHeight = 24.sp, modifier = Modifier.semantics { heading() })
            Spacer(Modifier.height(6.dp))
            if (place.isNotEmpty()) Text(place, color = TextC, fontSize = Type.note)
            Text(p.years.replaceFirstChar { it.uppercaseChar() }, color = Muted, fontSize = Type.note)
        }
        IconAction("Fechar", onClose) { close(it) }
    }
}
