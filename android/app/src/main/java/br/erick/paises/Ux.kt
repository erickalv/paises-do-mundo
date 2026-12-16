package br.erick.paises

import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.gestures.detectTapGestures
import androidx.compose.foundation.gestures.snapping.rememberSnapFlingBehavior
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.interaction.collectIsDraggedAsState
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyRow
import androidx.compose.foundation.lazy.rememberLazyListState
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.ScrollState
import androidx.compose.foundation.layout.ColumnScope
import androidx.compose.ui.platform.LocalContext
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.rememberUpdatedState
import androidx.compose.runtime.setValue
import androidx.compose.runtime.snapshotFlow
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.graphics.Shape
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.platform.LocalConfiguration
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext
import kotlin.math.roundToInt

/** the shape of every button: the theme's corner, never rounder than 16 */
internal val ButtonShape get() = RoundedCornerShape(minOf(ui.radius, 16).dp)
/** the sheet colour without its transparency (a shadow would show through it) */
internal val Solid get() = Color(ui.sheet or 0xFF000000.toInt())
/** a floating button: a soft shadow and a solid fill, no outline */
internal fun Modifier.raised(shape: Shape, fill: Color = Solid, height: Dp = 4.dp) = this.shadow(height, shape).clip(shape).background(fill)

private val TopRound get() = RoundedCornerShape(topStart = ui.radius.dp, topEnd = ui.radius.dp)

private fun clock(s: Float) = pathOf(s) { circle(12f, 12f, 9f, it); m(12f, 7f, it); l(12f, 12f, it); l(15.5f, 14f, it) }
private fun sliders(s: Float) = pathOf(s) {
    m(4f, 7f, it); l(13f, 7f, it); circle(16f, 7f, 2.4f, it); m(19f, 7f, it); l(20f, 7f, it)
    m(4f, 17f, it); l(5f, 17f, it); circle(8f, 17f, 2.4f, it); m(11f, 17f, it); l(20f, 17f, it)
}
private fun world(s: Float) = pathOf(s) {
    circle(12f, 12f, 9f, it); m(3f, 12f, it); l(21f, 12f, it)
    m(12f, 3f, it); quadraticBezierTo(20f * it, 12f * it, 12f * it, 21f * it); quadraticBezierTo(4f * it, 12f * it, 12f * it, 3f * it)
}
private fun pause(s: Float) = pathOf(s) { m(8f, 5f, it); l(8f, 19f, it); m(16f, 5f, it); l(16f, 19f, it) }
private fun city(s: Float) = pathOf(s) { m(4f, 21f, it); l(4f, 10f, it); l(11f, 10f, it); l(11f, 21f, it); m(11f, 21f, it); l(11f, 4f, it); l(20f, 4f, it); l(20f, 21f, it); m(2f, 21f, it); l(22f, 21f, it) }
private fun star(s: Float) = pathOf(s) {
    m(12f, 3f, it); l(14.6f, 8.8f, it); l(21f, 9.5f, it); l(16.2f, 13.8f, it); l(17.5f, 20f, it)
    l(12f, 16.8f, it); l(6.5f, 20f, it); l(7.8f, 13.8f, it); l(3f, 9.5f, it); l(9.4f, 8.8f, it); close()
}
private fun person(s: Float) = pathOf(s) { circle(12f, 8f, 4f, it); m(4f, 21f, it); cubicTo(5f * it, 14.5f * it, 19f * it, 14.5f * it, 20f * it, 21f * it) }
private fun pennant(s: Float) = pathOf(s) { m(5f, 21f, it); l(5f, 4f, it); l(18f, 4f, it); l(15f, 8f, it); l(18f, 12f, it); l(5f, 12f, it) }
private fun letters(s: Float) = pathOf(s) { m(5f, 18f, it); l(12f, 5f, it); l(19f, 18f, it); m(8f, 13f, it); l(16f, 13f, it) }

private fun Modifier.swallow() = this.pointerInput(Unit) { detectTapGestures { } }

// ---------------------------------------------------------------- bottom navigation
@Composable
fun NavBar(model: AppModel) {
    Row(Modifier.fillMaxWidth().background(Sheet).swallow().navigationBarsPadding().height(60.dp)) {
        NavItem("Jogar", model.mode == Mode.START && !model.optionsOpen, Modifier.weight(1f), ::world) { model.showJogar() }
        NavItem("História", model.mode == Mode.HISTORY && !model.optionsOpen, Modifier.weight(1f), ::clock) { model.showHistory() }
        NavItem("Opções", model.optionsOpen, Modifier.weight(1f), ::sliders) { model.playing = false; model.optionsPage = null; model.optionsOpen = true }
    }
}

@Composable
private fun NavItem(label: String, on: Boolean, modifier: Modifier, icon: (Float) -> Path, onClick: () -> Unit) {
    Column(
        modifier.height(60.dp).clickable(interactionSource = remember { MutableInteractionSource() }, indication = null, onClick = onClick),
        horizontalAlignment = Alignment.CenterHorizontally, verticalArrangement = Arrangement.Center,
    ) {
        Box(Modifier.size(width = 60.dp, height = 30.dp).clip(CircleShape).background(if (on) Surface2 else Color.Transparent), contentAlignment = Alignment.Center) {
            Ico(20.dp, if (on) Gold else Muted) { icon(it) }
        }
        Text(label, color = if (on) TextC else Muted, fontSize = 12.sp, fontWeight = if (on) FontWeight.Bold else FontWeight.Medium, maxLines = 1)
    }
}

// ---------------------------------------------------------------- floating buttons of the History screen
@Composable
fun SideButtons(model: AppModel, modifier: Modifier) {
    Column(modifier.statusBarsPadding().padding(top = 8.dp, end = 10.dp).raised(ButtonShape).padding(4.dp), verticalArrangement = Arrangement.spacedBy(2.dp)) {
        SideButton("Buscar", false, ::search) { model.layersOpen = false; model.sideTab = 0; model.sideOpen = true }
        SideButton("Camadas", model.layersOpen, ::layers) { model.layersOpen = !model.layersOpen }
        SideButton("Cores", model.filters.isNotEmpty(), ::palette) { model.layersOpen = false; model.sideTab = 1; model.sideOpen = true }
    }
}

@Composable
private fun SideButton(label: String, on: Boolean, icon: (Float) -> Path, onClick: () -> Unit) {
    Column(
        Modifier.size(width = 54.dp, height = 52.dp).clip(ButtonShape).background(if (on) Surface2 else Color.Transparent).clickable(onClick = onClick),
        horizontalAlignment = Alignment.CenterHorizontally, verticalArrangement = Arrangement.Center,
    ) {
        Ico(21.dp, if (on) Gold else Ink) { icon(it) }
        Spacer(Modifier.height(2.dp))
        Text(label, color = if (on) TextC else Muted, fontSize = 10.sp, maxLines = 1)
    }
}

// ---------------------------------------------------------------- the time bar: year and fixed ruler
@Composable
fun TimeBar(model: AppModel, joined: Boolean = false) {
    val n = model.rulerSize
    val nStops = model.rulerStops.size
    val density = LocalDensity.current
    val stopPx = with(density) { (STOP_W - 16.dp).toPx() / 2 }.roundToInt()
    // an old map's stop is wider than a year: scrolled by half the difference, its tick sits under the marker
    fun offsetOf(i: Int) = if (i < nStops) stopPx else 0
    val state = rememberLazyListState(initialFirstVisibleItemIndex = model.rulerIndex(model.year), initialFirstVisibleItemScrollOffset = offsetOf(model.rulerIndex(model.year)))
    val fling = rememberSnapFlingBehavior(lazyListState = state)
    val scope = rememberCoroutineScope()
    val dragged by state.interactionSource.collectIsDraggedAsState()
    LaunchedEffect(dragged) { if (dragged) model.playing = false }

    LaunchedEffect(state) {
        // the item whose centre is nearest the marker (the middle of the ruler)
        snapshotFlow {
            val li = state.layoutInfo
            val c = (li.viewportStartOffset + li.viewportEndOffset) / 2
            li.visibleItemsInfo.minByOrNull { kotlin.math.abs(it.offset + it.size / 2 - c) }?.index
        }.collect { i ->
            if (i == null) return@collect
            val y = model.rulerYear(i.coerceIn(0, n - 1))
            if (y != model.year) model.year = y
        }
    }
    LaunchedEffect(model.jumpTo) { model.jumpTo?.let { val i = model.rulerIndex(it); state.scrollToItem(i, offsetOf(i)); model.jumpTo = null } }
    fun go(i0: Int) = scope.launch { val i = i0.coerceIn(0, n - 1); state.animateScrollToItem(i, offsetOf(i)) }
    LaunchedEffect(model.playing) {
        while (model.playing) {
            val i = model.rulerIndex(model.year)
            if (i >= n - 1) { model.playing = false; break }
            state.scrollToItem(i + 1, offsetOf(i + 1))
            delay(700)
        }
    }

    Column(Modifier.fillMaxWidth().then(if (joined) Modifier else Modifier.clip(TopRound)).background(Sheet).swallow().padding(top = 6.dp)) {
        if (joined) Box(Modifier.fillMaxWidth().padding(start = 16.dp, end = 16.dp, bottom = 6.dp).height(1.dp).background(Line))
        Box(Modifier.fillMaxWidth().padding(horizontal = 10.dp)) {
            Box(
                Modifier.align(Alignment.CenterStart).size(46.dp).raised(CircleShape, Gold)
                    .semantics { contentDescription = if (model.playing) "Parar os anos" else "Passar os anos" }
                    .clickable {
                        // at the last year "play" starts again from the first one
                        if (!model.playing && model.rulerIndex(model.year) >= n - 1) scope.launch { state.scrollToItem(0, offsetOf(0)); model.playing = true }
                        else model.playing = !model.playing
                    },
                contentAlignment = Alignment.Center,
            ) { if (model.playing) Ico(18.dp, OnGold) { pause(it) } else Ico(15.dp, OnGold, fill = true) { play(it) } }
            Row(Modifier.align(Alignment.Center), verticalAlignment = Alignment.CenterVertically) {
                StepButton(right = false) { big -> model.playing = false; go(model.rulerIndex(model.year) - if (big) 10 else 1) }
                val label = yearLabel(model.year)
                Column(Modifier.width(if (label.length > 8) 170.dp else 136.dp), horizontalAlignment = Alignment.CenterHorizontally) {
                    Text(label, color = TextC, fontSize = if (label.length > 8) 26.sp else 34.sp, fontWeight = FontWeight.Bold, maxLines = 1)
                    Text(
                        if (model.year < model.data.modernFrom) "Fronteiras aproximadas" else ageName(model.year),
                        color = Muted, fontSize = 11.sp, maxLines = 1,
                    )
                }
                StepButton(right = true) { big -> model.playing = false; go(model.rulerIndex(model.year) + if (big) 10 else 1) }
            }
        }
        Spacer(Modifier.height(2.dp))
        BoxWithConstraints(Modifier.fillMaxWidth()) {
            val half = maxWidth / 2 - 8.dp
            LazyRow(state = state, flingBehavior = fling, contentPadding = PaddingValues(horizontal = half), modifier = Modifier.fillMaxWidth()) {
                items(n) { i ->
                    val y = model.rulerYear(i)
                    val m = Modifier.clickable(interactionSource = remember { MutableInteractionSource() }, indication = null) { model.playing = false; go(i) }
                    if (i < nStops) StopTick(y, m) else Tick(y, model.rulerStep(y), m)
                }
            }
            Box(Modifier.align(Alignment.TopCenter).width(3.dp).height(26.dp).clip(RoundedCornerShape(2.dp)).background(Gold))
        }
    }
}

/** ‹ or ›: a tap moves one stop; holding keeps moving, then ten stops at a time */
@Composable
private fun StepButton(right: Boolean, step: (big: Boolean) -> Unit) {
    val scope = rememberCoroutineScope()
    val current by rememberUpdatedState(step)
    Box(
        Modifier.size(44.dp).clip(CircleShape).background(Surface)
            .semantics { contentDescription = if (right) "Próximo ano" else "Ano anterior" }
            .pointerInput(right) {
                detectTapGestures(onPress = {
                    current(false)
                    val job = scope.launch {
                        delay(450)
                        var k = 0
                        while (true) { current(k >= 20); k++; delay(if (k < 20) 110 else 220) }
                    }
                    try { tryAwaitRelease() } finally { job.cancel() }
                })
            },
        contentAlignment = Alignment.Center,
    ) { Ico(22.dp, Ink) { chevron(it, right) } }
}

// ---------------------------------------------------------------- layers: a bar of icons
@Composable
fun LayersBar(model: AppModel) {
    Column(Modifier.fillMaxWidth().clip(TopRound).background(Sheet).swallow().padding(start = 12.dp, end = 12.dp, top = 6.dp, bottom = 12.dp)) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            Text("O que mostrar no globo", color = TextC, fontSize = 15.sp, fontWeight = FontWeight.SemiBold, modifier = Modifier.weight(1f))
            Box(Modifier.size(40.dp).clip(CircleShape).clickable { model.layersOpen = false }, contentAlignment = Alignment.Center) { Ico(18.dp, Ink) { close(it) } }
        }
        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
            Layer("Nomes", model.histLabels, ::letters) { model.toggleHistLabels() }
            Layer("Cidades", model.showCities, ::city) { model.toggleCities() }
            Layer("Eventos", model.showEvents, ::star) { model.toggleEvents() }
            Layer("Líderes", model.showLeaders, ::person) { model.toggleLeaders() }
            Layer("Bandeiras", model.histFlags, ::pennant) { model.toggleHistFlags() }
        }
    }
}

@Composable
private fun Layer(label: String, on: Boolean, icon: (Float) -> Path, onClick: () -> Unit) {
    Column(Modifier.width(64.dp).clip(RoundedCornerShape(12.dp)).clickable(onClick = onClick), horizontalAlignment = Alignment.CenterHorizontally) {
        Box(
            Modifier.size(48.dp).clip(CircleShape).background(if (on) Gold else Surface2),
            contentAlignment = Alignment.Center,
        ) { Ico(22.dp, if (on) OnGold else Ink) { icon(it) } }
        Spacer(Modifier.height(4.dp))
        Text(label, color = if (on) TextC else Muted, fontSize = 12.sp, maxLines = 1)
    }
}

// ---------------------------------------------------------------- card of the tapped place
@Composable
fun PlaceCard(model: AppModel) {
    val (point, pk) = model.cardPick() ?: return
    val year = model.year
    val data = model.data
    // never more than about a third of the screen, so the globe stays in sight
    val maxH = (LocalConfiguration.current.screenHeightDp * 0.32f).dp
    var more by remember { mutableStateOf(false) }
    var reigns by remember(point) { mutableStateOf<List<Reign>?>(null) }
    LaunchedEffect(point, more) { if (more && reigns == null) reigns = withContext(Dispatchers.Default) { data.timeline(point[0], point[1], point[2].toInt()) } }

    val owner = pk.owner
    val main = listOfNotNull(
        data.kindOf(pk.name, year)?.let { "Forma de Estado" to it },
        data.systemOf(pk.name, year)?.let { "Sistema de governo" to it },
        owner?.let { if (it.first().isLowerCase()) "Situação" to it.replaceFirstChar { c -> c.uppercaseChar() } else "Pertence a" to it },
    )
    val rest = listOfNotNull(
        data.headOf(pk.name, year)?.let { (data.headTitleOf(pk.name, year) ?: "Chefe de Estado") to it },
        data.leaderOf(pk.name, year)?.let { (data.titleOf(pk.name, year) ?: "Líder") to it },
        data.religionOf(pk.name, year)?.let { "Religião" to it },
        pk.period?.let { "No mapa" to it },
    )
    val rows = if (more) main + rest else main

    Column(Modifier.fillMaxWidth().clip(TopRound).background(Sheet).swallow().heightIn(max = maxH).padding(start = 16.dp, end = 10.dp, top = 6.dp, bottom = 4.dp)) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            val img = flagImage(pk.flag)
            if (img != null) { Image(img, null, Modifier.size(width = 30.dp, height = 21.dp).clip(RoundedCornerShape(3.dp))); Spacer(Modifier.width(10.dp)) }
            Column(Modifier.weight(1f)) {
                val base = pk.name.substringBefore(" (").ifEmpty { "Sem informação neste ano" }
                val note = if (base != pk.name) pk.name.substringAfter(" (").removeSuffix(")").replaceFirstChar { it.uppercaseChar() } else null
                Text(base, color = TextC, fontSize = 18.sp, fontWeight = FontWeight.Bold, maxLines = 2, overflow = TextOverflow.Ellipsis, lineHeight = 21.sp)
                if (note != null) Text(note, color = Muted, fontSize = 12.sp, lineHeight = 15.sp)
            }
            Box(Modifier.height(36.dp).clip(ButtonShape).background(Surface2).clickable { more = !more }.padding(horizontal = 12.dp), contentAlignment = Alignment.Center) {
                Text(if (more) "Menos" else "Mais", color = TextC, fontSize = 13.sp, fontWeight = FontWeight.SemiBold)
            }
            Spacer(Modifier.width(4.dp))
            Box(Modifier.size(44.dp).clip(CircleShape).clickable { model.closeCard() }.semantics { contentDescription = "Fechar" }, contentAlignment = Alignment.Center) {
                Ico(18.dp, Ink) { close(it) }
            }
        }
        // who ruled here stays in sight; the rows above it scroll
        Column(Modifier.weight(1f, fill = false).verticalScroll(rememberScrollState()).padding(end = 6.dp)) {
            for ((k, v) in rows) Row(Modifier.fillMaxWidth().padding(vertical = 3.dp)) {
                Text(k, color = Muted, fontSize = 13.sp, modifier = Modifier.weight(.44f))
                Text(v, color = TextC, fontSize = 13.sp, fontWeight = FontWeight.SemiBold, modifier = Modifier.weight(.56f), textAlign = TextAlign.End)
            }
        }
        if (more) {
            Text("Quem governou aqui", color = TextC, fontSize = 13.sp, fontWeight = FontWeight.Bold, modifier = Modifier.padding(top = 6.dp, bottom = 6.dp))
            val list = reigns
            if (list == null) Text("Procurando…", color = Muted, fontSize = 12.sp, modifier = Modifier.height(48.dp))
            else {
                val now = list.indexOfLast { it.y0 <= year }
                val state = rememberLazyListState()
                LaunchedEffect(now, list) { if (now >= 0) state.scrollToItem((now - 1).coerceAtLeast(0)) }
                LazyRow(state = state, horizontalArrangement = Arrangement.spacedBy(6.dp), modifier = Modifier.height(52.dp)) {
                    items(list.size) { i ->
                        val r = list[i]
                        // the first name of the ruler has no known start
                        val from = if (r.y0 <= data.histFrom) "antes" else yearLabel(r.y0)
                        Column(Modifier.width(104.dp).clickable { model.playing = false; model.year = r.y0; model.jumpTo = r.y0 }) {
                            Box(Modifier.fillMaxWidth().height(3.dp).background(if (i == now) Gold else Line))
                            Text(from, color = if (i == now) Gold else TextC, fontSize = 12.sp, fontWeight = FontWeight.Bold, modifier = Modifier.padding(top = 3.dp))
                            Text(r.name, color = Muted, fontSize = 11.sp, lineHeight = 13.sp, maxLines = 2, overflow = TextOverflow.Ellipsis)
                        }
                    }
                }
            }
        }
    }
}

// ---------------------------------------------------------------- Opções (whole screen), as the settings of a phone
enum class OptionsPage(val title: String) { THEME("Tema"), LAYERS("Camadas do globo"), ABOUT("Sobre") }

@Composable
fun OptionsScreen(model: AppModel, onReport: () -> Unit) {
    val page = model.optionsPage
    Column(Modifier.fillMaxSize().background(Bg).swallow()) {
        Column(Modifier.weight(1f).fillMaxWidth().statusBarsPadding()) {
            if (page != null) Box(
                Modifier.padding(start = 8.dp, top = 8.dp).size(44.dp).clip(CircleShape).clickable { model.optionsPage = null }.semantics { contentDescription = "Voltar" },
                contentAlignment = Alignment.Center,
            ) { Ico(22.dp, TextC) { chevron(it, false) } }
            Text(page?.title ?: "Opções", color = TextC, fontSize = 30.sp, fontWeight = FontWeight.Bold, modifier = Modifier.padding(start = 24.dp, end = 24.dp, top = if (page == null) 36.dp else 4.dp, bottom = 16.dp))
            // each page starts at its top
            val scroll = remember(page) { ScrollState(0) }
            Column(Modifier.weight(1f).fillMaxWidth().verticalScroll(scroll).padding(start = 16.dp, end = 16.dp, bottom = 16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
                when (page) {
                    null -> {
                        Group {
                            SettingRow("Tema", ui.name, ::palette) { model.optionsPage = OptionsPage.THEME }
                            Divider()
                            val on = listOfNotNull(
                                "Nomes".takeIf { model.histLabels }, "Cidades".takeIf { model.showCities }, "Eventos".takeIf { model.showEvents },
                                "Líderes".takeIf { model.showLeaders }, "Bandeiras".takeIf { model.histFlags },
                            )
                            SettingRow("Camadas do globo", if (on.isEmpty()) "Nenhuma ligada" else on.joinToString(", "), ::layers) { model.optionsPage = OptionsPage.LAYERS }
                        }
                        Group {
                            SettingRow("Reportar um problema", "Envia a tela e os dados", ::bubble, arrow = false, onClick = onReport)
                            Divider()
                            SettingRow("Sobre", "Mapas, foto de satélite e versão", ::info) { model.optionsPage = OptionsPage.ABOUT }
                        }
                    }
                    OptionsPage.THEME -> Group { for ((k, t) in THEMES.withIndex()) { if (k > 0) Divider(); ThemeRow(t, ui.id == t.id) { model.pickTheme(t) } } }
                    OptionsPage.LAYERS -> {
                        Group {
                            Column(Modifier.padding(horizontal = 16.dp, vertical = 4.dp)) {
                                ToggleRow("Nomes dos territórios", model.histLabels) { model.toggleHistLabels() }
                                ToggleRow("Cidades", model.showCities) { model.toggleCities() }
                                ToggleRow("Eventos", model.showEvents) { model.toggleEvents() }
                                ToggleRow("Líderes", model.showLeaders) { model.toggleLeaders() }
                                ToggleRow("Bandeiras", model.histFlags) { model.toggleHistFlags() }
                            }
                        }
                        Note("Valem para a tela História.")
                    }
                    OptionsPage.ABOUT -> {
                        val ctx = LocalContext.current
                        val version = remember { try { ctx.packageManager.getPackageInfo(ctx.packageName, 0).versionName } catch (_: Exception) { null } }
                        Note("As fronteiras anteriores a ${model.data.modernFrom} vêm de mapas históricos interpretados e ajustados às províncias de hoje: são aproximadas, principalmente onde o domínio era incerto.")
                        Note("Foto de satélite: Blue Marble, NASA Earth Observatory.")
                        if (version != null) Note("Versão $version")
                    }
                }
            }
        }
        NavBar(model)
    }
}

/** a card holding related rows */
@Composable
private fun Group(content: @Composable ColumnScope.() -> Unit) {
    Column(Modifier.fillMaxWidth().clip(RoundedCornerShape(ui.radius.dp)).background(Sheet), content = content)
}

@Composable
private fun Divider() = Box(Modifier.fillMaxWidth().padding(start = 68.dp).height(1.dp).background(Line.copy(alpha = .6f)))

@Composable
private fun Note(text: String) = Text(text, color = Muted, fontSize = 14.sp, lineHeight = 20.sp, modifier = Modifier.padding(horizontal = 8.dp))

@Composable
private fun SettingRow(title: String, summary: String, icon: (Float) -> Path, arrow: Boolean = true, onClick: () -> Unit) {
    Row(Modifier.fillMaxWidth().heightIn(min = 68.dp).clickable(onClick = onClick).padding(horizontal = 14.dp, vertical = 10.dp), verticalAlignment = Alignment.CenterVertically) {
        Box(Modifier.size(40.dp).clip(CircleShape).background(Surface2), contentAlignment = Alignment.Center) { Ico(21.dp, Gold) { icon(it) } }
        Spacer(Modifier.width(14.dp))
        Column(Modifier.weight(1f)) {
            Text(title, color = TextC, fontSize = 16.sp, fontWeight = FontWeight.Medium)
            Text(summary, color = Muted, fontSize = 13.sp, lineHeight = 17.sp, maxLines = 2, overflow = TextOverflow.Ellipsis)
        }
        if (arrow) Ico(16.dp, Muted) { chevron(it, true) }
    }
}

/** one theme: a small globe in its colours, the name, and a mark on the chosen one */
@Composable
private fun ThemeRow(t: Theme, on: Boolean, onClick: () -> Unit) {
    Row(Modifier.fillMaxWidth().heightIn(min = 64.dp).clickable(onClick = onClick).padding(horizontal = 16.dp, vertical = 10.dp), verticalAlignment = Alignment.CenterVertically) {
        Box(Modifier.size(38.dp).clip(CircleShape).background(Color(t.sea0)), contentAlignment = Alignment.Center) {
            Row { for (k in 0..2) Box(Modifier.size(width = 8.dp, height = (18 - k * 3).dp).background(Color(t.land[k]).copy(alpha = 1f))) }
        }
        Spacer(Modifier.width(14.dp))
        Text(t.name, color = TextC, fontSize = 16.sp, fontWeight = if (on) FontWeight.Bold else FontWeight.Medium, modifier = Modifier.weight(1f))
        if (on) Ico(20.dp, Gold) { check(it) }
    }
}

private fun info(s: Float) = pathOf(s) { circle(12f, 12f, 9f, it); m(12f, 11f, it); l(12f, 16.5f, it); m(12f, 7.6f, it); l(12f, 7.7f, it) }
