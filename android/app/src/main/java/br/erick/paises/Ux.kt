package br.erick.paises

import androidx.compose.ui.draw.rotate
import androidx.compose.runtime.key
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.SwitchDefaults
import androidx.compose.material3.Switch
import androidx.compose.foundation.focusable
import androidx.compose.ui.input.key.Key
import androidx.compose.ui.input.key.KeyEventType
import androidx.compose.ui.input.key.key
import androidx.compose.ui.input.key.onKeyEvent
import androidx.compose.ui.input.key.type
import androidx.compose.foundation.gestures.Orientation
import androidx.compose.foundation.gestures.draggable
import androidx.compose.foundation.gestures.rememberDraggableState
import androidx.compose.foundation.layout.offset
import androidx.compose.ui.semantics.clearAndSetSemantics
import androidx.compose.ui.semantics.ProgressBarRangeInfo
import androidx.compose.ui.semantics.progressBarRangeInfo
import androidx.compose.ui.semantics.setProgress
import androidx.compose.ui.semantics.stateDescription
import androidx.compose.ui.semantics.liveRegion
import androidx.compose.ui.semantics.LiveRegionMode
import androidx.compose.ui.semantics.onClick
import androidx.compose.ui.semantics.role
import androidx.compose.foundation.selection.selectable
import androidx.compose.foundation.selection.toggleable
import androidx.compose.ui.semantics.Role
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
import androidx.compose.foundation.layout.ExperimentalLayoutApi
import androidx.compose.foundation.layout.FlowColumn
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
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.lazy.rememberLazyListState
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.ScrollState
import androidx.compose.foundation.layout.ColumnScope
import androidx.compose.ui.platform.LocalContext
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Text
import androidx.compose.material3.Slider
import androidx.compose.material3.SliderDefaults
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.rememberUpdatedState
import androidx.compose.runtime.setValue
import androidx.compose.runtime.snapshotFlow
import androidx.compose.foundation.selection.selectableGroup
import androidx.compose.foundation.text.BasicTextField
import androidx.compose.foundation.text.KeyboardActions
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.foundation.layout.imePadding
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.ui.focus.FocusRequester
import androidx.compose.ui.focus.focusRequester
import androidx.compose.ui.platform.LocalSoftwareKeyboardController
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.input.ImeAction
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.graphics.SolidColor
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
import androidx.compose.ui.semantics.heading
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

private fun clock(s: Float) = pathOf(s) { circle(12f, 12f, 9f, it); m(12f, 7f, it); l(12f, 12f, it); l(15.5f, 14f, it) }
private fun sliders(s: Float) = pathOf(s) {
    m(4f, 7f, it); l(13f, 7f, it); circle(16f, 7f, 2.4f, it); m(19f, 7f, it); l(20f, 7f, it)
    m(4f, 17f, it); l(5f, 17f, it); circle(8f, 17f, 2.4f, it); m(11f, 17f, it); l(20f, 17f, it)
}
private fun world(s: Float) = pathOf(s) {
    circle(12f, 12f, 9f, it); m(3f, 12f, it); l(21f, 12f, it)
    m(12f, 3f, it); quadraticBezierTo(20f * it, 12f * it, 12f * it, 21f * it); quadraticBezierTo(4f * it, 12f * it, 12f * it, 3f * it)
}
private fun curtain(s: Float) = pathOf(s) { m(3f, 5f, it); l(21f, 5f, it); l(21f, 19f, it); l(3f, 19f, it); close(); m(12f, 3f, it); l(12f, 21f, it) }
internal val SPEEDS = listOf(0.5f, 1f, 2f, 4f)
private fun speedText(v: Float) = (if (v < 1f) "0,5" else "${v.toInt()}") + "×"

/** the line between the two years, dragged by its handle, with the year of each side on top */
@Composable
fun Curtain(model: AppModel, top: Float, bottom: Float) {
    val old = model.compareYear ?: return
    BoxWithConstraints(Modifier.fillMaxSize()) {
        val w = constraints.maxWidth.toFloat()
        val density = LocalDensity.current
        val x = model.split * w
        val dp = with(density) { x.toDp() }
        val end = with(density) { bottom.toDp() }
        Box(Modifier.offset(x = dp - 1.dp).width(2.dp).height(end).background(Gold))
        fun move(to: Float) { model.split = to.coerceIn(0.25f, 0.75f) }
        Box(
            Modifier.offset(x = dp - 24.dp, y = with(density) { ((top + bottom) / 2).toDp() } - 24.dp).size(48.dp).raised(CircleShape, Gold)
                .semantics {
                    contentDescription = "Divisão entre os dois anos"
                    progressBarRangeInfo = ProgressBarRangeInfo(model.split, 0.25f..0.75f)
                    stateDescription = "${(model.split * 100).roundToInt()}% da tela: ${yearLabel(old)} à esquerda, ${yearLabel(model.year)} à direita"
                    setProgress { move(it); true }
                }
                .onKeyEvent { e ->
                    val step = when (e.key) { Key.DirectionLeft -> -0.05f; Key.DirectionRight -> 0.05f; else -> return@onKeyEvent false }
                    if (e.type == KeyEventType.KeyDown) move(model.split + step)
                    true
                }
                .focusable()
                .draggable(rememberDraggableState { d -> move(model.split + d / w) }, Orientation.Horizontal),
            contentAlignment = Alignment.Center,
        ) { Row { Ico(16.dp, OnGold) { chevron(it, false) }; Ico(16.dp, OnGold) { chevron(it, true) } } }
        @Composable
        fun chip(y: Int, side: String, m: Modifier) = Text(
            yearLabel(y), color = TextC, fontSize = Type.note, fontWeight = FontWeight.Bold, maxLines = 1,
            modifier = m.raised(CircleShape, Sheet).padding(horizontal = 12.dp, vertical = 6.dp).semantics { contentDescription = "$side: ${yearLabel(y)}" },
        )
        val low = end - 44.dp
        Box(Modifier.offset(y = low).width(dp - 6.dp), contentAlignment = Alignment.TopEnd) { chip(old, "Lado esquerdo", Modifier) }
        chip(model.year, "Lado direito", Modifier.offset(x = dp + 6.dp, y = low))
    }
}

private fun pause(s: Float) = pathOf(s) { m(8f, 5f, it); l(8f, 19f, it); m(16f, 5f, it); l(16f, 19f, it) }
private fun city(s: Float) = pathOf(s) { m(4f, 21f, it); l(4f, 10f, it); l(11f, 10f, it); l(11f, 21f, it); m(11f, 21f, it); l(11f, 4f, it); l(20f, 4f, it); l(20f, 21f, it); m(2f, 21f, it); l(22f, 21f, it) }
/** ancient places: a temple (pediment on columns), unlike the city skyline */
private fun temple(s: Float) = pathOf(s) { m(3f, 10f, it); l(12f, 3f, it); l(21f, 10f, it); l(3f, 10f, it); m(6f, 10f, it); l(6f, 19f, it); m(10f, 10f, it); l(10f, 19f, it); m(14f, 10f, it); l(14f, 19f, it); m(18f, 10f, it); l(18f, 19f, it); m(3f, 21f, it); l(21f, 21f, it) }
private fun route(s: Float) = pathOf(s) { m(5f, 19f, it); cubicTo(5f * it, 8f * it, 19f * it, 16f * it, 19f * it, 5f * it); circle(5f, 19f, 2f, it); circle(19f, 5f, 2f, it) }
private fun star(s: Float) = pathOf(s) {
    m(12f, 3f, it); l(14.6f, 8.8f, it); l(21f, 9.5f, it); l(16.2f, 13.8f, it); l(17.5f, 20f, it)
    l(12f, 16.8f, it); l(6.5f, 20f, it); l(7.8f, 13.8f, it); l(3f, 9.5f, it); l(9.4f, 8.8f, it); close()
}
internal fun person(s: Float) = pathOf(s) { circle(12f, 8f, 4f, it); m(4f, 21f, it); cubicTo(5f * it, 14.5f * it, 19f * it, 14.5f * it, 20f * it, 21f * it) }
private fun pennant(s: Float) = pathOf(s) { m(5f, 21f, it); l(5f, 4f, it); l(18f, 4f, it); l(15f, 8f, it); l(18f, 12f, it); l(5f, 12f, it) }
private fun letters(s: Float) = pathOf(s) { m(5f, 18f, it); l(12f, 5f, it); l(19f, 18f, it); m(8f, 13f, it); l(16f, 13f, it) }

// ---------------------------------------------------------------- bottom navigation
@Composable
fun NavBar(model: AppModel) {
    Row(Modifier.fillMaxWidth().background(Sheet).swallow().navigationBarsPadding().height(60.dp)) {
        NavItem("Jogar", model.mode == Mode.START && !model.historyPending && !model.optionsOpen, Modifier.weight(1f), ::world) { model.showJogar() }
        NavItem("História", (model.mode == Mode.HISTORY || model.historyPending) && !model.optionsOpen, Modifier.weight(1f), ::clock, busy = model.historyPending) { model.showHistory() }
        NavItem("Opções", model.optionsOpen, Modifier.weight(1f), ::sliders) { model.playing = false; model.optionsPage = null; model.optionsOpen = true }
    }
}

@Composable
private fun NavItem(label: String, on: Boolean, modifier: Modifier, icon: (Float) -> Path, busy: Boolean = false, onClick: () -> Unit) {
    Column(
        modifier.height(60.dp).selectable(selected = on, interactionSource = remember { MutableInteractionSource() }, indication = null, role = Role.Tab, onClick = onClick)
            .semantics { if (busy) stateDescription = "abrindo"; if (busy) liveRegion = LiveRegionMode.Polite },
        horizontalAlignment = Alignment.CenterHorizontally, verticalArrangement = Arrangement.Center,
    ) {
        Box(Modifier.size(width = 60.dp, height = 30.dp).clip(CircleShape).background(if (on) Surface2 else Color.Transparent), contentAlignment = Alignment.Center) {
            // still being read: a small turning ring in place of the icon
            if (busy) CircularProgressIndicator(Modifier.size(18.dp).clearAndSetSemantics {}, color = Gold, strokeWidth = 2.dp)
            else Ico(20.dp, if (on) Gold else Muted) { icon(it) }
        }
        Text(label, color = if (on) TextC else Muted, fontSize = Type.caption, fontWeight = if (on) FontWeight.Bold else FontWeight.Medium, maxLines = 1)
    }
}

// ---------------------------------------------------------------- floating buttons of the History screen
/** the buttons that do not fit in the height the caller gives (card open, small screen, large print) go to a second column */
@OptIn(ExperimentalLayoutApi::class)
@Composable
fun SideButtons(model: AppModel, modifier: Modifier) {
    FlowColumn(modifier.statusBarsPadding().padding(top = Space.s, end = 10.dp), verticalArrangement = Arrangement.spacedBy(10.dp), horizontalArrangement = Arrangement.spacedBy(10.dp)) {
        fun shown(t: SideTool) = t !in model.hiddenButtons
        if (shown(SideTool.SEARCH)) SideButton(SideTool.SEARCH.label, null, ::search) { model.todayOpen = false; model.routesOpen = false; model.layersOpen = false; model.sideTab = 0; model.sideOpen = true }
        if (shown(SideTool.LAYERS)) SideButton(SideTool.LAYERS.label, model.layersOpen, ::layers) { model.todayOpen = false; model.routesOpen = false; model.sideOpen = false; model.layersOpen = !model.layersOpen }
        if (shown(SideTool.CATEGORIES)) SideButton(SideTool.CATEGORIES.label, (model.sideOpen && model.sideTab == 1) || model.filters.isNotEmpty(), ::palette) { model.todayOpen = false; model.routesOpen = false; model.layersOpen = false; model.sideOpen = !(model.sideOpen && model.sideTab == 1); model.sideTab = 1 }
        if (shown(SideTool.COMPARE)) SideButton(SideTool.COMPARE.label, model.compareYear != null, ::curtain) { model.todayOpen = false; model.routesOpen = false; model.sideOpen = false; model.layersOpen = false; model.toggleCompare() }
        if (shown(SideTool.TODAY)) SideButton(SideTool.TODAY.label, model.todayOpen, ::star, desc = "Hoje na história") { model.sideOpen = false; model.layersOpen = false; model.routesOpen = false; model.todayOpen = !model.todayOpen }
        if (shown(SideTool.ROUTES)) SideButton(SideTool.ROUTES.label, model.routesOpen || model.voyage != null, ::route) { model.sideOpen = false; model.layersOpen = false; model.todayOpen = false; model.routesOpen = !model.routesOpen }
    }
}

@Composable
private fun SideButton(label: String, on: Boolean?, icon: (Float) -> Path, desc: String = label, onClick: () -> Unit) {
    // wider and taller with a large print, so the name is not cut
    val width = 62.dp * LocalDensity.current.fontScale.coerceIn(1f, 1.4f)
    Column(
        // each one is its own button, with its own shadow
        Modifier.width(width).heightIn(min = 56.dp).raised(ButtonShape, if (on == true) Surface2 else Solid)
            .then(if (on == null) Modifier.clickable(role = Role.Button, onClick = onClick) else Modifier.selectable(selected = on, onClick = onClick))
            .then(if (desc != label) Modifier.semantics { contentDescription = desc } else Modifier),
        horizontalAlignment = Alignment.CenterHorizontally, verticalArrangement = Arrangement.Center,
    ) {
        Ico(21.dp, if (on == true) Gold else Ink) { icon(it) }
        Spacer(Modifier.height(2.dp))
        Text(label, color = if (on == true) TextC else Muted, fontSize = Type.micro, maxLines = 1)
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
            delay((700 / SPEEDS[model.speed]).toLong())
        }
    }

    Column(Modifier.fillMaxWidth().then(if (joined) Modifier else Modifier.clip(SheetShape)).background(Sheet).swallow().padding(top = 6.dp)) {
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
            if (model.playing) {
                val speed = speedText(SPEEDS[model.speed])
                Box(
                    Modifier.align(Alignment.CenterEnd).size(46.dp).raised(CircleShape, Surface)
                        .semantics { contentDescription = "Velocidade dos anos"; stateDescription = speed }
                        .clickable(role = Role.Button, onClickLabel = "mudar a velocidade") { model.nextSpeed() },
                    contentAlignment = Alignment.Center,
                ) { Text(speed, color = TextC, fontSize = Type.note, fontWeight = FontWeight.Bold, modifier = Modifier.clearAndSetSemantics {}) }
            }
            Row(Modifier.align(Alignment.Center), verticalAlignment = Alignment.CenterVertically) {
                StepButton(right = false) { big -> model.playing = false; go(model.rulerIndex(model.year) - if (big) 10 else 1) }
                val label = yearLabel(model.year)
                // a tap (or holding) on the year: type the year to go to
                Column(
                    Modifier.width(if (label.length > 8) 170.dp else 136.dp).clip(ButtonShape)
                        .clickable(role = Role.Button, onClickLabel = "digitar o ano") { model.playing = false; model.yearDialog = true },
                    horizontalAlignment = Alignment.CenterHorizontally,
                ) {
                    Text(label, color = TextC, fontSize = if (label.length > 8) Type.yearLong else Type.year, fontWeight = FontWeight.Bold, maxLines = 1)
                    Text(
                        if (model.year < model.data.modernFrom) "Fronteiras aproximadas" else ageName(model.year),
                        color = Muted, fontSize = Type.micro, maxLines = 1,
                    )
                }
                StepButton(right = true) { big -> model.playing = false; go(model.rulerIndex(model.year) + if (big) 10 else 1) }
            }
        }
        Spacer(Modifier.height(2.dp))
        // no animation through 100 years
        fun jump(years: Int) { model.playing = false; scope.launch { val i = model.rulerJump(years); state.scrollToItem(i, offsetOf(i)) } }
        Row(Modifier.fillMaxWidth(), verticalAlignment = Alignment.CenterVertically) {
        JumpButton(right = false, enabled = model.rulerIndex(model.year) > 0, year = yearLabel(model.year)) { jump(-100) }
        BoxWithConstraints(Modifier.weight(1f)) {
            val half = maxWidth / 2 - 8.dp
            LazyRow(state = state, flingBehavior = fling, contentPadding = PaddingValues(horizontal = half), modifier = Modifier.fillMaxWidth()) {
                items(n) { i ->
                    val y = model.rulerYear(i)
                    val m = Modifier.clickable(interactionSource = remember { MutableInteractionSource() }, indication = null) { model.playing = false; go(i) }
                    // a year cut by the end of the ruler reads as another one (510 a.C. as "10 a.C."): only whole ones are drawn
                    val fits = { width: Float ->
                        val view = state.layoutInfo
                        view.visibleItemsInfo.firstOrNull { it.index == i }?.let {
                            val x = it.offset - view.viewportStartOffset + it.size / 2f
                            x - width / 2 >= 0f && x + width / 2 <= view.viewportSize.width
                        } == true
                    }
                    if (i < nStops) StopTick(y, m, fits) else Tick(y, model.rulerStep(y), m, fits)
                }
            }
            Box(Modifier.align(Alignment.TopCenter).width(3.dp).height(26.dp).clip(RoundedCornerShape(2.dp)).background(Gold))
        }
        JumpButton(right = true, enabled = model.rulerIndex(model.year) < n - 1, year = yearLabel(model.year)) { jump(100) }
        }
    }
}

/** a year typed by hand, with "a.C." or "d.C." when the ruler goes before Christ */
@Composable
internal fun YearDialog(model: AppModel) {
    val from = model.data.histFrom
    val to = model.data.histTo
    var text by rememberSaveable { mutableStateOf("") }
    var bc by rememberSaveable { mutableStateOf(model.year < 0) }
    var wrong by rememberSaveable { mutableStateOf(false) }
    val focus = remember { FocusRequester() }
    val keyboard = LocalSoftwareKeyboardController.current
    LaunchedEffect(Unit) { try { focus.requestFocus(); keyboard?.show() } catch (_: Exception) {} }
    fun close() { keyboard?.hide(); model.yearDialog = false }
    fun submit() {
        // there is no year 0
        val y = text.toIntOrNull()?.let { if (bc) -it else it }?.takeIf { it != 0 && it in from..to }
        if (y == null) { wrong = true; return }
        close(); model.goToYear(y)
    }
    Modal(Alignment.Center, onOutside = ::close, modifier = Modifier.imePadding().padding(Space.xl)) {
        Column(Modifier.fillMaxWidth().verticalScroll(rememberScrollState()).padding(start = 20.dp, end = 20.dp, top = 20.dp, bottom = 18.dp), horizontalAlignment = Alignment.CenterHorizontally) {
            Text("Ir para o ano", color = TextC, fontSize = Type.title, fontWeight = FontWeight.Bold, modifier = Modifier.semantics { heading() })
            Spacer(Modifier.height(Space.m))
            Box(Modifier.fillMaxWidth().height(Sizes.buttonBig).clip(ButtonShape).background(Surface), contentAlignment = Alignment.Center) {
                BasicTextField(
                    value = text,
                    onValueChange = { v -> text = v.filter { it in '0'..'9' }.take(6); wrong = false },
                    singleLine = true,
                    textStyle = TextStyle(color = TextC, fontSize = Type.display, fontWeight = FontWeight.Bold, textAlign = TextAlign.Center),
                    // empty, the cursor would cross the hint
                    cursorBrush = SolidColor(if (text.isEmpty()) Color.Transparent else Gold),
                    keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Number, imeAction = ImeAction.Go),
                    keyboardActions = KeyboardActions(onGo = { submit() }, onDone = { submit() }),
                    modifier = Modifier.fillMaxWidth().focusRequester(focus),
                    decorationBox = { input ->
                        Box(Modifier.fillMaxWidth(), contentAlignment = Alignment.Center) {
                            if (text.isEmpty()) Text("Ano", color = Muted, fontSize = Type.heading)
                            input()
                        }
                    },
                )
            }
            if (from < 0) {
                Spacer(Modifier.height(Space.s))
                Row(Modifier.fillMaxWidth().selectableGroup(), horizontalArrangement = Arrangement.spacedBy(Space.s)) {
                    for ((name, before) in listOf("a.C." to true, "d.C." to false)) {
                        val on = bc == before
                        Box(
                            Modifier.weight(1f).height(Sizes.button).clip(ButtonShape).background(if (on) Surface2 else Color.Transparent)
                                .selectable(selected = on, role = Role.RadioButton) { bc = before; wrong = false },
                            contentAlignment = Alignment.Center,
                        ) { Text(name, color = if (on) TextC else Muted, fontSize = Type.row, fontWeight = if (on) FontWeight.Bold else FontWeight.Medium) }
                    }
                }
            }
            if (wrong) Text(
                "Digite um ano de ${yearLabel(from)} a ${yearLabel(to)}.", color = Err, fontSize = Type.label, textAlign = TextAlign.Center,
                modifier = Modifier.padding(top = Space.s).semantics { liveRegion = LiveRegionMode.Polite },
            )
            Spacer(Modifier.height(Space.l))
            DialogButtons("Cancelar", ::close, "Ir") { submit() }
        }
    }
}

/** « or » at the ends of the ruler: jumps 100 years, again and again while held. Quiet on purpose: no background, so the screen does not get fuller */
@Composable
private fun JumpButton(right: Boolean, enabled: Boolean, year: String, onClick: () -> Unit) {
    Column(
        Modifier.size(48.dp).clip(CircleShape)
            .holdRepeat(enabled) { onClick() }
            // the year as state: a screen reader says where the jump landed
            .semantics { contentDescription = if (right) "Avançar 100 anos" else "Voltar 100 anos"; stateDescription = year },
        horizontalAlignment = Alignment.CenterHorizontally, verticalArrangement = Arrangement.Center,
    ) {
        val tint = if (enabled) Muted else Muted.copy(alpha = 0.35f)
        Ico(18.dp, tint) { doubleChevron(it, right) }
        Text("100", color = tint, fontSize = Type.micro, maxLines = 1, modifier = Modifier.clearAndSetSemantics {})
    }
}

private fun doubleChevron(s: Float, right: Boolean) = pathOf(s) {
    if (right) { m(5f, 5f, it); l(12f, 12f, it); l(5f, 19f, it); m(12f, 5f, it); l(19f, 12f, it); l(12f, 19f, it) }
    else { m(19f, 5f, it); l(12f, 12f, it); l(19f, 19f, it); m(12f, 5f, it); l(5f, 12f, it); l(12f, 19f, it) }
}

/** ‹ or ›: a tap moves one stop; holding keeps moving, then ten stops at a time */
@Composable
private fun StepButton(right: Boolean, step: (big: Boolean) -> Unit) {
    val scope = rememberCoroutineScope()
    val current by rememberUpdatedState(step)
    Box(
        Modifier.size(44.dp).clip(CircleShape).background(Surface)
            .semantics { contentDescription = if (right) "Próximo ano" else "Ano anterior"; role = Role.Button; onClick { current(false); true } }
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

// ---------------------------------------------------------------- "Hoje na história": events of today's day and month
private val MONTHS = arrayOf("janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro")

@Composable
fun TodayPanel(model: AppModel, host: GlobeHost) {
    val d = remember { java.time.LocalDate.now() }
    val list = remember(d) { model.todayEvents(d) }
    Column(Modifier.sheet().padding(start = 12.dp, end = 8.dp, top = 6.dp, bottom = 12.dp)) {
        SheetHeader("Hoje na história · ${d.dayOfMonth} de ${MONTHS[d.monthValue - 1]}", { model.todayOpen = false })
        if (list.isEmpty()) {
            Text("Ainda não há eventos com esta data.", color = Muted, fontSize = Type.caption, modifier = Modifier.padding(vertical = 8.dp))
        } else {
            LazyColumn(Modifier.fillMaxWidth().heightIn(max = 300.dp)) {
                items(list) { e ->
                    Row(
                        Modifier.fillMaxWidth().heightIn(min = 48.dp).clickable(role = Role.Button) { model.openTodayEvent(e, host) }.padding(vertical = 6.dp),
                        verticalAlignment = Alignment.CenterVertically,
                    ) {
                        Text(yearLabel(e.year), color = Gold, fontSize = Type.caption, fontWeight = FontWeight.Bold, modifier = Modifier.width(84.dp))
                        Text(e.name, color = TextC, fontSize = Type.caption, modifier = Modifier.weight(1f))
                    }
                }
            }
        }
    }
}

// ---------------------------------------------------------------- layers: a bar of icons
@Composable
fun LayersBar(model: AppModel) {
    Column(Modifier.sheet().padding(start = 12.dp, end = 8.dp, top = 6.dp, bottom = 12.dp)) {
        SheetHeader("O que mostrar no globo", { model.layersOpen = false })
        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
            Layer("Nomes", model.histLabels, ::letters) { model.toggleHistLabels() }
            Layer("Cidades", model.showCities, ::city) { model.toggleCities() }
            Layer("Lugares", model.showPlaces, ::temple) { model.togglePlaces() }
            Layer("Eventos", model.showEvents, ::star) { model.toggleEvents() }
            Layer("Líderes", model.showLeaders, ::person) { model.toggleLeaders() }
            Layer("Bandeiras", model.histFlags, ::pennant) { model.toggleHistFlags() }
        }
        if (model.showEvents || model.showCities || model.showPlaces) {
            Spacer(Modifier.height(10.dp))
            Row(Modifier.fillMaxWidth().padding(end = 4.dp), verticalAlignment = Alignment.CenterVertically) {
                Text("Detalhe: ${EVENT_DETAIL_NAMES[model.eventDetail]}", color = TextC, fontSize = Type.caption, modifier = Modifier.width(110.dp))
                Slider(
                    value = model.eventDetail.toFloat(), onValueChange = { model.chooseEventDetail(Math.round(it)) },
                    valueRange = 0f..4f, steps = 3, modifier = Modifier.weight(1f).semantics { contentDescription = "Nível de detalhe de eventos, cidades e lugares"; stateDescription = EVENT_DETAIL_NAMES[model.eventDetail] },
                    colors = SliderDefaults.colors(thumbColor = Gold, activeTrackColor = Gold),
                )
            }
        }
        if (model.showEvents) {
            Spacer(Modifier.height(4.dp))
            // which kinds of event show: one chip per kind
            LazyRow(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                items(EVENT_KINDS.entries.toList()) { (k, v) ->
                    val on = k !in model.hiddenKinds
                    Row(
                        Modifier.heightIn(min = 44.dp).clip(RoundedCornerShape(22.dp)).background(if (on) Gold else Surface2)
                            .toggleable(value = on, role = Role.Switch) { model.toggleKind(k) }.padding(horizontal = 14.dp),
                        verticalAlignment = Alignment.CenterVertically,
                    ) { Text(v.first, color = if (on) OnGold else Muted, fontSize = Type.caption, maxLines = 1) }
                }
            }
        }
    }
}

@Composable
private fun Layer(label: String, on: Boolean, icon: (Float) -> Path, onClick: () -> Unit) {
    Column(Modifier.width(56.dp).clip(ButtonShape).toggleable(value = on, role = Role.Switch) { onClick() }, horizontalAlignment = Alignment.CenterHorizontally) {
        Box(
            Modifier.size(48.dp).clip(CircleShape).background(if (on) Gold else Surface2),
            contentAlignment = Alignment.Center,
        ) { Ico(22.dp, if (on) OnGold else Ink) { icon(it) } }
        Spacer(Modifier.height(4.dp))
        Text(label, color = if (on) TextC else Muted, fontSize = Type.caption, maxLines = 1)
    }
}

// ---------------------------------------------------------------- Opções (whole screen), as the settings of a phone
enum class OptionsPage(val title: String) { THEME("Tema"), BUTTONS("Botões laterais"), ORDER("Ordem das categorias"), ABOUT("Sobre") }

/** the buttons at the side of the History globe, which the player may hide */
enum class SideTool(val label: String, val note: String) {
    SEARCH("Buscar", "Achar um território"),
    LAYERS("Camadas", "Nomes, cidades, eventos e líderes"),
    CATEGORIES("Categorias", "Colorir por forma de Estado e outras"),
    COMPARE("Comparar", "Dois anos lado a lado"),
    TODAY("Hoje", "O que aconteceu neste dia, em qualquer ano"),
    ROUTES("Viagens", "Rotas animadas de grandes viagens, de Alexandre a Amundsen"),
}

@Composable
fun OptionsScreen(model: AppModel, onReport: () -> Unit) {
    val page = model.optionsPage
    Column(Modifier.fillMaxSize().background(Bg).swallow()) {
        Column(Modifier.weight(1f).fillMaxWidth().statusBarsPadding()) {
            PageHeader(page?.title ?: "Opções", if (page != null) ({ model.optionsPage = null }) else null)
            // each page starts at its top
            val scroll = remember(page) { ScrollState(0) }
            Column(Modifier.weight(1f).fillMaxWidth().verticalScroll(scroll).padding(start = 16.dp, end = 16.dp, bottom = 16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
                when (page) {
                    null -> {
                        Group {
                            SettingRow("Tema", ui.name, ::palette) { model.optionsPage = OptionsPage.THEME }
                            RowDivider()
                            val on = SideTool.entries.filter { it !in model.hiddenButtons }
                            SettingRow("Botões laterais", if (on.isEmpty()) "Nenhum" else on.joinToString { it.label }, ::layers) { model.optionsPage = OptionsPage.BUTTONS }
                            RowDivider()
                            SettingRow("Ordem das categorias", if (model.groupOrder == DEFAULT_GROUP_ORDER) "Padrão" else "Do seu jeito", ::layers) { model.optionsPage = OptionsPage.ORDER }
                            RowDivider()
                            SwitchRow("Reabrir onde parei", "A História volta no mesmo ano e lugar", model.reopenWhereLeft) { model.toggleReopen() }
                            RowDivider()
                            SwitchRow("Agrupar impérios", "Recomendado. Desligado, cada Estado de um império ganha cor própria no mapa", model.groupEmpires) { model.toggleGroupEmpires() }
                        }
                        Group {
                            SettingRow("Reportar um problema", "Envia a tela e os dados", ::bubble, arrow = false, onClick = onReport)
                            RowDivider()
                            SettingRow("Sobre", "Mapas, foto de satélite e versão", ::info) { model.optionsPage = OptionsPage.ABOUT }
                        }
                    }
                    OptionsPage.THEME -> Group {
                        for ((k, t) in THEMES.withIndex()) {
                            if (k > 0) RowDivider()
                            ThemeRow(t, ui.id == t.id) { model.pickTheme(t) }
                            if (t.photo != null) HdRow()
                        }
                    }
                    OptionsPage.BUTTONS -> {
                        Note("Botões que aparecem ao lado do globo, na História.")
                        Group {
                            for ((k, t) in SideTool.entries.withIndex()) {
                                if (k > 0) RowDivider()
                                SwitchRow(t.label, t.note, t !in model.hiddenButtons) { model.showButton(t, it) }
                            }
                        }
                    }
                    OptionsPage.ORDER -> GroupOrder(model)
                    OptionsPage.ABOUT -> {
                        val ctx = LocalContext.current
                        val version = remember { try { ctx.packageManager.getPackageInfo(ctx.packageName, 0).versionName } catch (_: Exception) { null } }
                        // o primeiro ano do mapa novo só é lido se os dados já estiverem prontos: esta tela não espera por eles
                        val from = if (model.historyReady) model.data.map2?.years?.first else null
                        Note("${if (from != null) "De $from em diante" else "Nos séculos mais recentes"}, o mapa da História é traçado a partir de Natural Earth, OpenHistoricalMap (CC0), Cliopatria (CC BY 4.0), historical-basemaps e cidades do GeoNames (CC BY 4.0). ${if (from != null) "Antes de $from" else "Nos anos mais antigos"}, as fronteiras vêm de mapas históricos ajustados às províncias de hoje. São aproximadas onde o domínio era incerto.")
                        Note("Foto de satélite: Blue Marble, NASA Earth Observatory.")
                        Note("Lugares antigos: Pleiades (pleiades.stoa.org), AWMC e ISAW, licença CC BY 3.0. Mostrados só pelo período em que o lugar é atestado, não pelo ano de fundação.")
                        Note("Licença: app gratuito e de código aberto, sob a GNU GPL-3.0. Código-fonte e texto da licença em github.com/erickalv/paises-do-mundo. Os mapas históricos derivam do historical-basemaps (GPL-3.0).")
                        if (version != null) Note("Versão $version")
                    }
                }
            }
        }
        NavBar(model)
    }
}

/** the order of the groups of "Categorias", changed with two buttons on each row (works with a screen reader, no dragging) */
@Composable
private fun GroupOrder(model: AppModel) {
    // said aloud after a move
    var moved by remember { mutableStateOf("") }
    Note("Vale para o painel Categorias e para as classificações da ficha do território.")
    Group {
        val order = model.groupOrder
        for ((k, name) in order.withIndex()) key(name) {
            if (k > 0) RowDivider()
            Row(Modifier.fillMaxWidth().heightIn(min = 56.dp).padding(start = 16.dp, end = 6.dp), verticalAlignment = Alignment.CenterVertically) {
                Text("${k + 1}. $name", color = TextC, fontSize = Type.row, fontWeight = FontWeight.Medium, modifier = Modifier.weight(1f))
                for (by in intArrayOf(-1, 1)) {
                    val can = k + by in order.indices
                    val label = (if (by < 0) "Subir " else "Descer ") + name
                    Box(
                        Modifier.size(Sizes.touch).clip(CircleShape)
                            .clickable(enabled = can, role = Role.Button) { model.moveGroup(name, by); moved = "$name agora é o ${k + by + 1}º de ${order.size}" }
                            .semantics { contentDescription = label },
                        contentAlignment = Alignment.Center,
                    ) { Box(Modifier.rotate(-90f * by)) { Ico(18.dp, if (can) Ink else Line) { chevron(it, false) } } }
                }
            }
        }
    }
    if (model.groupOrder != DEFAULT_GROUP_ORDER) SmallButton("Voltar à ordem padrão") { model.resetGroupOrder(); moved = "Ordem padrão" }
    Text(moved, color = Muted, fontSize = Type.caption, modifier = Modifier.padding(horizontal = 8.dp).semantics { liveRegion = LiveRegionMode.Polite })
}

@Composable
private fun Note(text: String) = Text(text, color = Muted, fontSize = Type.note, lineHeight = 20.sp, modifier = Modifier.padding(horizontal = 8.dp))

@Composable
private fun SettingRow(title: String, summary: String, icon: (Float) -> Path, arrow: Boolean = true, onClick: () -> Unit) {
    Row(Modifier.fillMaxWidth().heightIn(min = 68.dp).clickable(role = Role.Button, onClick = onClick).padding(horizontal = 14.dp, vertical = 10.dp), verticalAlignment = Alignment.CenterVertically) {
        Box(Modifier.size(40.dp).clip(CircleShape).background(Surface2), contentAlignment = Alignment.Center) { Ico(21.dp, Gold) { icon(it) } }
        Spacer(Modifier.width(14.dp))
        Column(Modifier.weight(1f)) {
            Text(title, color = TextC, fontSize = Type.row, fontWeight = FontWeight.Medium)
            Text(summary, color = Muted, fontSize = Type.label, lineHeight = 17.sp, maxLines = 2, overflow = TextOverflow.Ellipsis)
        }
        if (arrow) Ico(16.dp, Muted) { chevron(it, true) }
    }
}

/** an option that is on or off; the whole row switches it */
@Composable
private fun SwitchRow(title: String, summary: String, on: Boolean, set: (Boolean) -> Unit) {
    Row(Modifier.fillMaxWidth().heightIn(min = 68.dp).toggleable(value = on, role = Role.Switch, onValueChange = set).padding(horizontal = 16.dp, vertical = 10.dp), verticalAlignment = Alignment.CenterVertically) {
        Column(Modifier.weight(1f).padding(end = Space.m)) {
            Text(title, color = TextC, fontSize = Type.row, fontWeight = FontWeight.Medium)
            Text(summary, color = Muted, fontSize = Type.label, lineHeight = 17.sp)
        }
        Switch(checked = on, onCheckedChange = null, colors = SwitchDefaults.colors(
            checkedTrackColor = Gold, checkedThumbColor = OnGold, uncheckedTrackColor = Surface2, uncheckedThumbColor = Muted, uncheckedBorderColor = Muted))
    }
}

/** one theme: a small globe in its colours, the name, and a mark on the chosen one */
@Composable
private fun ThemeRow(t: Theme, on: Boolean, onClick: () -> Unit) {
    Row(Modifier.fillMaxWidth().heightIn(min = 64.dp).selectable(selected = on, role = Role.RadioButton, onClick = onClick).padding(horizontal = 16.dp, vertical = 10.dp), verticalAlignment = Alignment.CenterVertically) {
        Box(Modifier.size(38.dp).clip(CircleShape).background(Color(t.sea0)), contentAlignment = Alignment.Center) {
            Row { for (k in 0..2) Box(Modifier.size(width = 8.dp, height = (18 - k * 3).dp).background(Color(t.land[k]).copy(alpha = 1f))) }
        }
        Spacer(Modifier.width(14.dp))
        Text(t.name, color = TextC, fontSize = Type.row, fontWeight = if (on) FontWeight.Bold else FontWeight.Medium, modifier = Modifier.weight(1f))
        if (on) Ico(20.dp, Gold) { check(it) }
    }
}

/** under the satellite theme: get (or remove) the photo in high resolution */
@Composable
private fun HdRow() {
    val ctx = LocalContext.current
    LaunchedEffect(Unit) { SatHd.init(ctx) }
    val st = SatHd.state
    val (note, action) = when (st) {
        is HdState.Absent -> "Mais nítido ao aproximar; baixa $HD_MB MB uma vez" to "Baixar"
        is HdState.Downloading -> "Baixando… ${st.percent}%" to null
        is HdState.Preparing -> "Preparando… ${st.percent}%" to null
        is HdState.Ready -> "Instalada; funciona sem internet" to "Apagar"
        is HdState.Failed -> st.why to "Baixar"
    }
    Row(Modifier.fillMaxWidth().padding(start = 68.dp, end = Space.m, bottom = 10.dp), verticalAlignment = Alignment.CenterVertically) {
        Column(Modifier.weight(1f).padding(end = Space.s)) {
            Text("Foto em alta resolução", color = TextC, fontSize = Type.note, fontWeight = FontWeight.Medium)
            // TalkBack says when it finishes or fails, not every per cent
            Text(note, color = if (st is HdState.Failed) Err else Muted, fontSize = Type.caption, lineHeight = 16.sp,
                modifier = if (st is HdState.Ready || st is HdState.Failed) Modifier.semantics { liveRegion = LiveRegionMode.Polite } else Modifier)
        }
        val spoken = if (action == "Apagar") "Apagar a foto em alta resolução" else "Baixar a foto em alta resolução, $HD_MB megabytes"
        if (action != null) SmallButton(action, Modifier.semantics { contentDescription = spoken }) { if (st is HdState.Ready) SatHd.remove(ctx) else SatHd.download(ctx) }
    }
}

private fun info(s: Float) = pathOf(s) { circle(12f, 12f, 9f, it); m(12f, 11f, it); l(12f, 16.5f, it); m(12f, 7.6f, it); l(12f, 7.7f, it) }

// ---------------------------------------------------------------- "Viagens": journeys drawn on the globe, stop by stop
@Composable
fun RoutesPanel(model: AppModel, host: GlobeHost) {
    Column(Modifier.sheet().padding(start = 12.dp, end = 8.dp, top = 6.dp, bottom = 12.dp)) {
        SheetHeader("Viagens na história", { model.routesOpen = false })
        if (VOYAGES.isEmpty()) {
            Text("Não foi possível ler as viagens.", color = Muted, fontSize = Type.note, modifier = Modifier.padding(vertical = 8.dp))
        } else {
            LazyColumn(Modifier.fillMaxWidth().heightIn(max = 300.dp)) {
                items(VOYAGES) { r ->
                    Row(
                        Modifier.fillMaxWidth().heightIn(min = 56.dp).clickable(role = Role.Button, onClickLabel = "Ver a viagem") { model.startVoyage(r, host) }
                            .semantics(mergeDescendants = true) { contentDescription = "${r.name}, ${r.span}" }.padding(vertical = 6.dp),
                        verticalAlignment = Alignment.CenterVertically,
                    ) {
                        Box(Modifier.size(14.dp).clip(CircleShape).background(Color(r.color)))
                        Spacer(Modifier.width(12.dp))
                        Column(Modifier.weight(1f)) {
                            Text(r.name, color = TextC, fontSize = Type.body, fontWeight = FontWeight.SemiBold)
                            Text("${r.span} · ${r.stops.size} paradas", color = Muted, fontSize = Type.label)
                        }
                    }
                }
            }
        }
    }
}

/** the voyage being played: where it is, replay, the Wikipedia article and close */
@Composable
fun VoyageBar(model: AppModel, host: GlobeHost) {
    val r = model.voyage ?: return
    val at = model.voyageStop.coerceIn(0, r.pts.lastIndex)
    val stop = (r.pts.take(at + 1).count { it.name.isNotEmpty() } - 1).coerceAtLeast(0)
    val p = r.stops[stop]
    val done = at >= r.pts.lastIndex
    val where = (if (done) "Fim: " else "") + p.name + (p.year?.let { " · ${yearLabel(it)}" } ?: "")
    Column(Modifier.fillMaxWidth().clip(SheetShape).background(Sheet).swallow().padding(start = 16.dp, end = 10.dp, top = 8.dp, bottom = 8.dp)) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            Box(Modifier.size(14.dp).clip(CircleShape).background(Color(r.color)))
            Spacer(Modifier.width(10.dp))
            Column(Modifier.weight(1f)) {
                Text(r.name, color = TextC, fontSize = Type.heading, fontWeight = FontWeight.Bold)
                Text(r.span, color = Muted, fontSize = Type.label)
            }
            IconAction("Fechar a viagem", { model.endVoyage(host) }) { close(it) }
        }
        // a screen reader hears the end of the voyage (every stop would talk over it); the stops stay readable on the line below
        Text(
            "Parada ${stop + 1} de ${r.stops.size}: $where", color = TextC, fontSize = Type.body,
            modifier = Modifier.padding(top = 4.dp, bottom = 2.dp).semantics { if (done) liveRegion = LiveRegionMode.Polite },
        )
        Text("Linhas retas entre as paradas: o percurso exato não é mostrado.", color = Muted, fontSize = Type.label)
        if (r.stops.any { "provável" in it.name }) Text("Locais prováveis: os estudiosos não têm certeza de onde ficavam.", color = Muted, fontSize = Type.label)
        Row(Modifier.padding(top = 6.dp), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            SmallButton("Rever") { model.startVoyage(r, host) }
            r.wiki?.let { w -> SmallButton("Ler na Wikipedia") { model.eventCard = HistEvent(r.name, r.y0, p.lon, p.lat, true, "", w, r.span, text = r.text) } }
        }
    }
}
