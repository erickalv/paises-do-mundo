package br.erick.paises

import android.content.Context
import android.os.Bundle
import android.os.Handler
import android.os.Looper
import androidx.activity.ComponentActivity
import androidx.activity.compose.BackHandler
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.Image
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.runtime.mutableStateMapOf
import androidx.compose.ui.graphics.ImageBitmap
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.platform.LocalContext
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.gestures.snapping.rememberSnapFlingBehavior
import androidx.compose.foundation.interaction.MutableInteractionSource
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
import androidx.compose.foundation.layout.imePadding
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.lazy.LazyRow
import androidx.compose.foundation.lazy.rememberLazyListState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.BasicTextField
import androidx.compose.foundation.text.KeyboardActions
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableFloatStateOf
import androidx.compose.runtime.mutableLongStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.runtime.snapshotFlow
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.focus.FocusRequester
import androidx.compose.ui.focus.focusRequester
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.SolidColor
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.StrokeJoin
import androidx.compose.ui.graphics.drawscope.DrawScope
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.layout.boundsInRoot
import androidx.compose.ui.layout.onGloballyPositioned
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.ImeAction
import androidx.compose.ui.text.input.KeyboardCapitalization
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.ui.viewinterop.AndroidView
import androidx.compose.material3.Text
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch
import kotlin.math.roundToInt

private val Bg = Color(0xFF000000)
private val Surface = Color(0xFF121826)
private val Surface2 = Color(0xFF22324F)
private val Sheet = Color(0xFF121A29)
private val Line = Color(0xFF2A3346)
private val Line2 = Color(0xFF4A5E85)
private val TextC = Color(0xFFF2EEE4)
private val Muted = Color(0xFF8D95A8)
private val Gold = Color(0xFFE6C66E)
private val Cta = Color(0xFFE8DFC6)
private val Ok = Color(0xFF7FCB8A)
private val Warn = Color(0xFFE6B35C)
private val Err = Color(0xFFE5736B)
private val LoC = Color(0xFF9C988E)

class MainActivity : ComponentActivity() {
    private lateinit var host: GlobeHost
    private lateinit var model: AppModel
    private lateinit var reporter: Reporter

    /** true once the data is read and the globe exists (the data is read on a background thread when the app opens) */
    private var ready = false
    private var resumed = false

    override fun onCreate(savedInstanceState: Bundle?) {
        Reporter.installCrashHandler(applicationContext)
        enableEdgeToEdge()
        super.onCreate(savedInstanceState)
        // the window shows the background colour at once; the data is read off the main thread so the app never freezes opening
        setContent { Box(Modifier.fillMaxSize().background(Color.Black)) }
        val main = Handler(Looper.getMainLooper())
        Thread {
            val loaded = try { load() } catch (t: Throwable) { main.post { throw t }; return@Thread }
            main.post { if (!isDestroyed) start(loaded.first, loaded.second, loaded.third) }
            // what the first tap in the History tab needs (leaders, search list): read now, still in the background
            try { loaded.first.leaderOf("", 0); loaded.first.territories } catch (_: Exception) {}
        }.start()
    }

    private fun load(): Triple<GeoData, List<City>, List<HistEvent>> {
        val data = GeoData(this)
        val cities = try {
            val a = org.json.JSONArray(assets.open("cities.json").bufferedReader().use { it.readText() })
            List(a.length()) { i -> a.getJSONObject(i).let { City(it.getString("n"), it.getInt("y"), it.getDouble("lon"), it.getDouble("lat"), it.optInt("y1", Int.MAX_VALUE), it.optString("t").ifEmpty { null }) } }
        } catch (_: Exception) { emptyList() }
        val events = try {
            val a = org.json.JSONArray(assets.open("events.json").bufferedReader().use { it.readText() })
            List(a.length()) { i -> a.getJSONObject(i).let { HistEvent(it.getString("n"), it.getInt("y"), it.getDouble("lon"), it.getDouble("lat"),
                kind = it.optString("k"), wiki = it.optString("w").ifEmpty { null }, place = it.optString("pl").ifEmpty { null }, prio = it.optInt("p")) } }
        } catch (_: Exception) { emptyList() }
        return Triple(data, cities, events)
    }

    private fun start(data: GeoData, cities: List<City>, events: List<HistEvent>) {
        model = AppModel(data, getSharedPreferences("paises", Context.MODE_PRIVATE), cities, events)
        model.restore()
        host = GlobeHost(this, data)
        val handler = Handler(Looper.getMainLooper())
        host.listener = object : GlobeListener {
            override fun labels() = model.labels()
            override fun cities() = model.cities()
            override fun events() = model.events()
            override fun labelMode() = model.labelMode()
            override fun atlas() = model.atlasOn()
            override fun timemap() = model.timemapOn()
            override fun histFlags() = model.mode == Mode.HISTORY && model.histFlags
            override fun onInfo(item: LabelItem) { if (model.mode == Mode.HISTORY) model.info = item }
            override fun onEvent(e: HistEvent) { if (model.mode == Mode.HISTORY) model.eventCard = e }
            override fun leaders() = model.leaders()
            override fun leaderPhotos() = model.leaderPhotos
            // a ruler: the same card as the events, with the person's article (kind "lead")
            override fun onLeader(p: LeaderPerson, card: LeaderCard) {
                if (model.mode == Mode.HISTORY) model.eventCard = HistEvent(p.name, model.year, card.lon, card.lat, true, "lead", p.wiki, "${p.title} · ${card.place}")
            }
            override fun onTap(lon: Double, lat: Double, sx: Float, sy: Float) {
                if (model.mode == Mode.HISTORY) { model.historyTap(sx, sy, host); host.redraw(); return }
                val id = model.tapTarget(lon, lat, sx, sy, host)
                if (id == null) { model.clearOutline(); return }
                if (!model.isFound(id) && !model.revealed) { model.outlineOf(id, host.renderer.hit); return }
                model.clearOutline()
                model.pinned = id
                model.pinnedUntil = android.os.SystemClock.elapsedRealtime() + 3500
                host.redraw()
                handler.postDelayed({ host.redraw() }, 3600)
            }
        }
        if (model.mode == Mode.GAME) model.found.lastOrNull()?.let { id ->
            val e = data.byId.getValue(id); host.cam.lon0 = e.lon; host.cam.lat0 = e.lat
        }
        reporter = Reporter(this, getSharedPreferences("paises", Context.MODE_PRIVATE))
        Reporter.liveState = { reportContext(model, host, this) }
        reporter.checkProblems()
        setContent { App(model, host, reporter) }
        ready = true
        if (resumed) { host.onResume(); model.resume(); host.kick() }
    }

    override fun onResume() { super.onResume(); resumed = true; if (ready) { host.onResume(); model.resume(); host.kick() } }
    override fun onPause() { resumed = false; if (ready) { model.pause(); host.onPause() }; super.onPause() }
}

@Composable
fun App(model: AppModel, host: GlobeHost, reporter: Reporter) {
    val ctx = LocalContext.current
    var topY by remember { mutableFloatStateOf(0f) }
    var bottomY by remember { mutableFloatStateOf(0f) }
    val scope = rememberCoroutineScope()

    LaunchedEffect(model.mode, model.year) { model.info = null }
    LaunchedEffect(model.histLabels, model.showCities, model.showEvents, model.histFlags, model.timemap, model.atlas, model.night, model.showLeaders, model.leaderPhotos) { host.redraw() }
    LaunchedEffect(model.styleVersion, model.mode, model.selected, model.revealed, model.year) {
        host.autoRotate = model.mode == Mode.START
        host.applyStyle(model.style(host.renderer.dotEntities))
    }
    LaunchedEffect(topY, bottomY) { host.setInsets(topY, bottomY) }
    // the label of a country just found disappears after a moment
    LaunchedEffect(model.toast?.id) { if (model.toast != null) { delay(2700); host.redraw() } }

    LaunchedEffect(model.filters) { model.styleVersion++ }
    // last state kept on disk: a freeze is only found when the app opens again
    LaunchedEffect(model.mode, model.year, model.info) { delay(1500); try { reporter.saveState(reportContext(model, host, ctx)) } catch (_: Exception) {} }
    BackHandler(enabled = model.mode != Mode.START || model.dialog != null || reporter.draft != null || reporter.problem != null) {
        when {
            reporter.draft != null -> reporter.draft = null
            reporter.problem != null -> reporter.problem = null
            model.dialog != null -> model.dialog = null
            model.sideOpen -> model.sideOpen = false
            model.layersOpen -> model.layersOpen = false
            model.eventCard != null -> model.eventCard = null
            model.info != null -> model.info = null
            model.mode == Mode.GAME -> model.requestQuit()
            else -> model.mode = Mode.START
        }
    }

    Box(Modifier.fillMaxSize().background(Bg)) {
        AndroidView(factory = { host }, modifier = Modifier.fillMaxSize())

        if (model.mode == Mode.START || model.mode == Mode.HISTORY) {
            Column(
                // no title: the bar sits right under the status bar, so the globe gets the most room
                Modifier.fillMaxWidth().statusBarsPadding().padding(horizontal = 20.dp).padding(top = 6.dp)
                    .onGloballyPositioned { topY = it.boundsInRoot().bottom }
            ) {
                Row(Modifier.fillMaxWidth(), verticalAlignment = Alignment.CenterVertically) {
                    Row(
                        Modifier.clip(RoundedCornerShape(22.dp)).background(Surface).border(1.dp, Color(0xFF232B3D), RoundedCornerShape(22.dp)).padding(4.dp),
                        horizontalArrangement = Arrangement.spacedBy(4.dp),
                    ) {
                        TabButton("Jogar", model.mode == Mode.START) { model.mode = Mode.START; model.clearPicks(); model.styleVersion++ }
                        TabButton("História", model.mode == Mode.HISTORY) { model.mode = Mode.HISTORY; model.styleVersion++ }
                    }
                    Spacer(Modifier.weight(1f))
                    ReportButton(reporter) { reporter.start(host, reportContext(model, host, ctx)) }
                    Spacer(Modifier.width(8.dp))
                    if (model.mode == Mode.HISTORY) {
                        // palette: side panel to colour the territories by category (the search of every territory is its second tab)
                        val any = model.filters.isNotEmpty()
                        Box(
                            Modifier.size(44.dp).clip(CircleShape).background(Surface).border(1.dp, if (any) Gold else Color(0xFF232B3D), CircleShape)
                                .clickable { model.sideOpen = true },
                            contentAlignment = Alignment.Center,
                        ) { Ico(22.dp, if (any) Gold else Color(0xFFC9D1E0)) { s -> palette(s) } }
                        Spacer(Modifier.width(8.dp))
                        // layers: look of the globe and what is drawn on it
                        Box(
                            Modifier.size(44.dp).clip(CircleShape).background(Surface).border(1.dp, if (model.layersOpen) Gold else Color(0xFF232B3D), CircleShape)
                                .clickable { model.layersOpen = !model.layersOpen },
                            contentAlignment = Alignment.Center,
                        ) { Ico(22.dp, if (model.layersOpen) Gold else Color(0xFFC9D1E0)) { s -> layers(s) } }
                        Spacer(Modifier.width(8.dp))
                        val on = model.histLabels
                        Box(
                            Modifier.size(44.dp).clip(CircleShape).background(Surface).border(1.dp, if (on) Gold else Color(0xFF232B3D), CircleShape)
                                .clickable { model.toggleHistLabels() },
                            contentAlignment = Alignment.Center,
                        ) { if (on) Ico(22.dp, Gold) { s -> eyeOpen(s) } else Ico(22.dp, Color(0xFFC9D1E0)) { s -> eyeClosed(s) } }
                    }
                }
            }
            Box(Modifier.align(Alignment.BottomCenter).onGloballyPositioned { bottomY = it.boundsInRoot().top }) {
                if (model.mode == Mode.START) StartSheet(model) else HistoryPanel(model)
            }
            if (model.mode == Mode.HISTORY && model.filters.isNotEmpty()) FilterKey(model, with(LocalDensity.current) { topY.toDp() })
            if (model.mode == Mode.HISTORY && model.layersOpen) LayersPanel(model, with(LocalDensity.current) { topY.toDp() })
            if (model.mode == Mode.HISTORY && model.sideOpen) SidePanel(model, host)
            if (model.mode == Mode.HISTORY) model.eventCard?.let { e -> EventCard(e) { model.eventCard = null } }
        } else {
            GameHud(model, Modifier.onGloballyPositioned { topY = it.boundsInRoot().bottom }) {
                ReportButton(reporter) { reporter.start(host, reportContext(model, host, ctx)) }
                Spacer(Modifier.width(10.dp))
            }
            Box(Modifier.align(Alignment.BottomCenter).onGloballyPositioned { bottomY = it.boundsInRoot().top }) {
                SearchArea(model)
            }
        }

        model.dialog?.let { d -> DialogOverlay(model, d) }
        reporter.draft?.let { d -> ReportSheet(reporter, d) }
        reporter.problem?.let { p -> ProblemDialog(reporter, p) }
    }
}

// ---------------------------------------------------------------- History: event card
private class WikiSummary(val title: String, val extract: String, val image: ImageBitmap?, val url: String)

/** summary of a Wikipedia article ("pt:Title" or "en:Title"): text and picture, read from the Wikipedia REST API */
private fun wikiSummary(wiki: String): WikiSummary? {
    val lang = wiki.substringBefore(':', "en")
    val title = wiki.substringAfter(':')
    val enc = java.net.URLEncoder.encode(title.replace(' ', '_'), "UTF-8").replace("+", "%20").replace("%2F", "/")
    fun get(url: String): ByteArray? {
        val c = java.net.URL(url).openConnection() as java.net.HttpURLConnection
        return try {
            c.connectTimeout = 8000; c.readTimeout = 10000
            c.setRequestProperty("User-Agent", "PaisesDoMundo/1.0 (Android; github.com/erickalv/paises-do-mundo)")
            c.setRequestProperty("Accept", "application/json")
            if (c.responseCode != 200) null else c.inputStream.use { it.readBytes() }
        } finally { c.disconnect() }
    }
    val body = get("https://$lang.wikipedia.org/api/rest_v1/page/summary/$enc") ?: return null
    val j = org.json.JSONObject(String(body, Charsets.UTF_8))
    val img = j.optJSONObject("thumbnail")?.optString("source")?.takeIf { it.startsWith("https://") }?.let { src ->
        try { get(src)?.let { b -> android.graphics.BitmapFactory.decodeByteArray(b, 0, b.size)?.asImageBitmap() } } catch (_: Exception) { null }
    }
    val page = j.optJSONObject("content_urls")?.optJSONObject("mobile")?.optString("page")?.takeIf { it.startsWith("https://") }
        ?: "https://$lang.m.wikipedia.org/wiki/$enc"
    return WikiSummary(j.optString("title", title), j.optString("extract"), img, page)
}

/** card of a tapped event: kind, name, place and year, and the summary of its Wikipedia article */
@Composable
private fun EventCard(e: HistEvent, onClose: () -> Unit) {
    val ctx = LocalContext.current
    var sum by remember(e) { mutableStateOf<WikiSummary?>(null) }
    var failed by remember(e) { mutableStateOf(false) }
    LaunchedEffect(e) {
        val w = e.wiki
        if (w == null) { failed = true; return@LaunchedEffect }
        val r = kotlinx.coroutines.withContext(kotlinx.coroutines.Dispatchers.IO) { try { wikiSummary(w) } catch (_: Exception) { null } }
        if (r == null) failed = true else sum = r
    }
    val (kindName, kindColor) = if (e.kind == "lead") "Líder" to 0xFFB0383F.toInt() else EVENT_KINDS[e.kind] ?: EVENT_KINDS.getValue("")
    Box(
        Modifier.fillMaxSize().background(Color(0x66000000)).clickable(interactionSource = remember { MutableInteractionSource() }, indication = null) { onClose() },
        contentAlignment = Alignment.BottomCenter,
    ) {
        Column(
            Modifier.navigationBarsPadding().padding(12.dp).widthIn(max = 480.dp).fillMaxWidth().heightIn(max = 560.dp)
                .clip(RoundedCornerShape(22.dp)).background(Sheet).border(1.dp, Line, RoundedCornerShape(22.dp))
                .clickable(interactionSource = remember { MutableInteractionSource() }, indication = null) {}
                .verticalScroll(rememberScrollState()).padding(18.dp),
        ) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                Box(Modifier.size(10.dp).clip(CircleShape).background(Color(kindColor)))
                Spacer(Modifier.width(8.dp))
                Text(kindName.uppercase(), color = Color(kindColor), fontSize = 12.sp, fontWeight = FontWeight.Bold, modifier = Modifier.weight(1f))
                Box(Modifier.size(32.dp).clip(CircleShape).background(Surface).clickable { onClose() }, contentAlignment = Alignment.Center) {
                    Text("✕", color = Muted, fontSize = 15.sp)
                }
            }
            Spacer(Modifier.height(8.dp))
            Text(e.name, color = TextC, fontSize = 21.sp, fontWeight = FontWeight.Bold)
            Spacer(Modifier.height(4.dp))
            Text(listOfNotNull(e.place, yearLabel(e.year)).joinToString(" · "), color = Muted, fontSize = 14.sp)
            sum?.image?.let { img ->
                Spacer(Modifier.height(14.dp))
                Image(img, contentDescription = null, contentScale = androidx.compose.ui.layout.ContentScale.Crop,
                    alignment = if (e.kind == "lead") Alignment.TopCenter else Alignment.Center,
                    modifier = Modifier.fillMaxWidth().height(if (e.kind == "lead") 230.dp else 170.dp).clip(RoundedCornerShape(14.dp)))
            }
            Spacer(Modifier.height(12.dp))
            when {
                sum != null -> Text(sum!!.extract, color = Color(0xFFD5D9E2), fontSize = 15.sp, lineHeight = 21.sp)
                failed -> Text(if (e.wiki == null) if (e.kind == "lead") "Sem artigo da Wikipedia ligado a esta pessoa." else "Sem artigo da Wikipedia para este evento." else "Não foi possível carregar o resumo da Wikipedia (sem internet?).", color = Muted, fontSize = 14.sp)
                else -> Text("Carregando resumo da Wikipedia…", color = Muted, fontSize = 14.sp)
            }
            val url = sum?.url ?: e.wiki?.let { w -> "https://${w.substringBefore(':', "en")}.m.wikipedia.org/wiki/" + java.net.URLEncoder.encode(w.substringAfter(':').replace(' ', '_'), "UTF-8").replace("+", "%20") }
            if (url != null) {
                Spacer(Modifier.height(16.dp))
                Box(
                    Modifier.fillMaxWidth().clip(RoundedCornerShape(14.dp)).background(Surface2)
                        .clickable { try { ctx.startActivity(android.content.Intent(android.content.Intent.ACTION_VIEW, android.net.Uri.parse(url))) } catch (_: Exception) {} }
                        .padding(vertical = 12.dp),
                    contentAlignment = Alignment.Center,
                ) { Text("Ler na Wikipedia", color = Gold, fontSize = 15.sp, fontWeight = FontWeight.Bold) }
            }
        }
    }
}

// ---------------------------------------------------------------- Reportar
@Composable
private fun ReportButton(reporter: Reporter, onClick: () -> Unit) {
    Box(
        Modifier.size(44.dp).clip(CircleShape).background(Surface).border(1.dp, Color(0xFF232B3D), CircleShape)
            .clickable(enabled = !reporter.busy, onClick = onClick),
        contentAlignment = Alignment.Center,
    ) { Ico(22.dp, if (reporter.busy) Gold else Color(0xFFC9D1E0)) { s -> bubble(s) } }
}

/** the print just taken, the state of the app and a comment; "Enviar" opens the new issue on GitHub */
@Composable
private fun ReportSheet(reporter: Reporter, d: ReportDraft) {
    var text by remember { mutableStateOf("") }
    var showCtx by remember { mutableStateOf(false) }
    val focus = remember { FocusRequester() }
    LaunchedEffect(Unit) { try { focus.requestFocus() } catch (_: Exception) {} }
    val shot = remember(d) { d.shot?.asImageBitmap() }
    Box(
        Modifier.fillMaxSize().background(Color(0xAA000000)).clickable(interactionSource = remember { MutableInteractionSource() }, indication = null) {},
        contentAlignment = Alignment.BottomCenter,
    ) {
        Column(
            Modifier.fillMaxWidth().imePadding().navigationBarsPadding().padding(12.dp).clip(RoundedCornerShape(22.dp)).background(Color(0xFF141B2A))
                .border(1.dp, Line, RoundedCornerShape(22.dp)).padding(18.dp),
        ) {
            Text("Reportar", color = TextC, fontSize = 20.sp, fontWeight = FontWeight.Bold)
            Spacer(Modifier.height(4.dp))
            Text("Vai para o GitHub do app com o print e a situação da tela.",
                color = Muted, fontSize = 13.sp)
            Spacer(Modifier.height(12.dp))
            Row {
                if (shot != null) {
                    Image(shot, null, Modifier.height(150.dp).widthIn(max = 90.dp).clip(RoundedCornerShape(10.dp)).border(1.dp, Line, RoundedCornerShape(10.dp)))
                    Spacer(Modifier.width(12.dp))
                }
                Box(
                    Modifier.weight(1f).height(150.dp).clip(RoundedCornerShape(12.dp)).background(Surface).border(1.dp, Line, RoundedCornerShape(12.dp)).padding(10.dp),
                ) {
                    if (text.isEmpty()) Text("O que está errado? (opcional)", color = Color(0xFF7A8296), fontSize = 15.sp)
                    BasicTextField(
                        value = text, onValueChange = { text = it },
                        textStyle = TextStyle(color = TextC, fontSize = 15.sp),
                        cursorBrush = SolidColor(Gold),
                        keyboardOptions = KeyboardOptions(capitalization = KeyboardCapitalization.Sentences),
                        modifier = Modifier.fillMaxSize().focusRequester(focus),
                    )
                }
            }
            Text(if (showCtx) "Ocultar dados enviados" else "Ver dados enviados", color = Gold, fontSize = 13.sp,
                modifier = Modifier.padding(top = 10.dp).clickable { showCtx = !showCtx })
            if (showCtx) {
                LazyColumn(Modifier.fillMaxWidth().heightIn(max = 160.dp).padding(top = 6.dp)) {
                    item { Text(d.context, color = Color(0xFFB4BBCA), fontSize = 12.sp) }
                }
            }
            Spacer(Modifier.height(14.dp))
            DialogButtons("Cancelar", { reporter.draft = null }, "Enviar") { reporter.send(d, text) }
        }
    }
}

/** offered when the app opens after a crash or a freeze */
@Composable
private fun ProblemDialog(reporter: Reporter, p: ProblemReport) {
    var text by remember { mutableStateOf("") }
    Box(
        Modifier.fillMaxSize().background(Color(0xAA000000)).clickable(interactionSource = remember { MutableInteractionSource() }, indication = null) {},
        contentAlignment = Alignment.Center,
    ) {
        Column(
            Modifier.padding(24.dp).widthIn(max = 360.dp).fillMaxWidth().clip(RoundedCornerShape(22.dp)).background(Color(0xFF141B2A))
                .border(1.dp, Line, RoundedCornerShape(22.dp)).padding(start = 20.dp, end = 20.dp, top = 24.dp, bottom = 18.dp),
            horizontalAlignment = Alignment.CenterHorizontally,
        ) {
            Text(p.kind, color = TextC, fontSize = 20.sp, fontWeight = FontWeight.Bold, textAlign = TextAlign.Center)
            Spacer(Modifier.height(8.dp))
            Text("Enviar o relatório do erro?", color = Color(0xFFB4BBCA), fontSize = 15.sp, textAlign = TextAlign.Center)
            Spacer(Modifier.height(14.dp))
            Box(
                Modifier.fillMaxWidth().height(90.dp).clip(RoundedCornerShape(12.dp)).background(Surface).border(1.dp, Line, RoundedCornerShape(12.dp)).padding(10.dp),
            ) {
                if (text.isEmpty()) Text("O que você estava fazendo? (opcional)", color = Color(0xFF7A8296), fontSize = 15.sp)
                BasicTextField(
                    value = text, onValueChange = { text = it },
                    textStyle = TextStyle(color = TextC, fontSize = 15.sp),
                    cursorBrush = SolidColor(Gold),
                    keyboardOptions = KeyboardOptions(capitalization = KeyboardCapitalization.Sentences),
                    modifier = Modifier.fillMaxSize(),
                )
            }
            Spacer(Modifier.height(16.dp))
            DialogButtons("Agora não", { reporter.problem = null }, "Enviar") { reporter.sendProblem(p, text) }
        }
    }
}

// ---------------------------------------------------------------- History: layers
/** small panel under the header: look of the globe and the layers drawn on it; a tap outside closes it */
@Composable
private fun LayersPanel(model: AppModel, top: Dp) {
    Box(
        Modifier.fillMaxSize().clickable(interactionSource = remember { MutableInteractionSource() }, indication = null) { model.layersOpen = false },
    ) {
        Column(
            Modifier.align(Alignment.TopEnd).padding(top = top + 8.dp, end = 16.dp).widthIn(max = 300.dp).fillMaxWidth(0.85f)
                .clip(RoundedCornerShape(20.dp)).background(Sheet).border(1.dp, Line, RoundedCornerShape(20.dp))
                .clickable(interactionSource = remember { MutableInteractionSource() }, indication = null) {}
                .padding(horizontal = 16.dp, vertical = 12.dp),
        ) {
            Text("Visual", color = Muted, fontSize = 12.sp, fontWeight = FontWeight.SemiBold, letterSpacing = 0.6.sp)
            ToggleRow("Estilo TimeMap (pastel, como o OldMapsOnline)", model.timemap) { model.toggleTimemap() }
            ToggleRow("Estilo atlas (claro)", model.atlas) { model.toggleAtlas() }
            ToggleRow("Modo noturno", model.night) { model.toggleNight() }
            Text("Cores", color = TextC, fontSize = 15.sp, modifier = Modifier.padding(top = 6.dp, bottom = 8.dp))
            Row(
                Modifier.fillMaxWidth().clip(RoundedCornerShape(18.dp)).background(Surface).border(1.dp, Color(0xFF232B3D), RoundedCornerShape(18.dp)).padding(3.dp),
                horizontalArrangement = Arrangement.spacedBy(3.dp),
            ) {
                for (m in ColorMode.entries) {
                    val on = model.colorMode == m
                    Box(
                        Modifier.weight(1f).height(34.dp).clip(RoundedCornerShape(15.dp)).background(if (on) Surface2 else Color.Transparent)
                            .clickable { model.pickColorMode(m) },
                        contentAlignment = Alignment.Center,
                    ) { Text(m.label, color = if (on) TextC else Muted, fontSize = 12.sp, fontWeight = FontWeight.SemiBold, maxLines = 1) }
                }
            }
            if (model.filters.isNotEmpty() && model.colorMode != ColorMode.NEUTRAL)
                Text("A classificação ativa tem prioridade sobre as cores.", color = Muted, fontSize = 11.sp, modifier = Modifier.padding(top = 6.dp))
            Spacer(Modifier.height(4.dp))
            ToggleRow("Fronteiras aproximadas tracejadas", model.approx) { model.toggleApprox() }
            Text("Camadas", color = Muted, fontSize = 12.sp, fontWeight = FontWeight.SemiBold, letterSpacing = 0.6.sp, modifier = Modifier.padding(top = 8.dp))
            ToggleRow("Cidades e ano de fundação", model.showCities) { model.toggleCities() }
            ToggleRow("Eventos históricos (últimos $EVENT_SPAN anos)", model.showEvents) { model.toggleEvents() }
            ToggleRow("Bandeiras sobre os nomes", model.histFlags) { model.toggleHistFlags() }
            ToggleRow("Líderes (cartões com cargo e anos)", model.showLeaders) { model.toggleLeaders() }
            if (model.showLeaders) ToggleRow("Fotos dos líderes", model.leaderPhotos) { model.toggleLeaderPhotos() }
            Spacer(Modifier.height(6.dp))
            Box(Modifier.fillMaxWidth().height(1.dp).background(Line))
            Spacer(Modifier.height(10.dp))
            Text(
                "As fronteiras anteriores a ${model.data.modernFrom} vêm de mapas históricos interpretados e ajustados às províncias de hoje: são aproximadas, principalmente onde o domínio era incerto.",
                color = Muted, fontSize = 12.sp, lineHeight = 16.sp,
            )
        }
    }
}

@Composable
private fun ToggleRow(label: String, on: Boolean, onClick: () -> Unit) {
    Row(Modifier.fillMaxWidth().clip(RoundedCornerShape(10.dp)).clickable(onClick = onClick).padding(vertical = 10.dp), verticalAlignment = Alignment.CenterVertically) {
        Text(label, color = TextC, fontSize = 15.sp, modifier = Modifier.weight(1f))
        Box(Modifier.width(40.dp).height(24.dp).clip(CircleShape).background(if (on) Gold else Surface2).padding(3.dp)) {
            Box(Modifier.size(18.dp).align(if (on) Alignment.CenterEnd else Alignment.CenterStart).clip(CircleShape).background(if (on) Color(0xFF15181F) else TextC))
        }
    }
}

// ---------------------------------------------------------------- History: search and filter
/** the chosen categories, under the header: colour, name, how many territories this year, and a button to take each one off */
@Composable
private fun FilterKey(model: AppModel, top: Dp) {
    Box(Modifier.fillMaxWidth().padding(top = top + 8.dp), contentAlignment = Alignment.TopCenter) {
        Column(
            Modifier.padding(horizontal = 20.dp).clip(RoundedCornerShape(18.dp)).background(Surface).border(1.dp, Color(0xFF232B3D), RoundedCornerShape(18.dp))
                .padding(start = 12.dp, end = 4.dp, top = 4.dp, bottom = 4.dp),
        ) {
            for (f in model.filters) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Box(Modifier.size(12.dp).clip(CircleShape).background(Color(model.colorOf(f))))
                    Spacer(Modifier.width(8.dp))
                    Column(Modifier.widthIn(max = 230.dp)) {
                        Text(f.label, color = TextC, fontSize = 13.sp, fontWeight = FontWeight.SemiBold, maxLines = 1, overflow = TextOverflow.Ellipsis)
                        val n = model.filterCount(f)
                        Text("${f.group} · ${if (n == 0) "nenhum" else n} em ${yearLabel(model.year)}", color = Muted, fontSize = 11.sp, maxLines = 1)
                    }
                    Spacer(Modifier.width(4.dp))
                    Box(Modifier.size(30.dp).clip(CircleShape).clickable { model.toggleFilter(f) }, contentAlignment = Alignment.Center) {
                        Ico(14.dp, Color(0xFFC9D1E0)) { s -> close(s) }
                    }
                }
            }
            if (model.filters.size > 1)
                Text("Limpar tudo", color = Gold, fontSize = 12.sp, fontWeight = FontWeight.SemiBold,
                    modifier = Modifier.clip(RoundedCornerShape(8.dp)).clickable { model.clearFilters() }.padding(horizontal = 4.dp, vertical = 6.dp))
        }
    }
}

@Composable
private fun flagImage(ref: String): ImageBitmap? {
    val ctx = LocalContext.current
    return remember(ref) {
        if (ref == "blank") null else try {
            val file = if (ref.startsWith("x:")) "flags/x_${ref.substring(2)}.png" else "flags/h_${ref.substring(2)}.png"
            ctx.assets.open(file).use { android.graphics.BitmapFactory.decodeStream(it) }?.asImageBitmap()
        } catch (_: Exception) { null }
    }
}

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

/** side panel of the History tab: colour the territories by category (several at once), or search every territory that ever appears on the map */
@Composable
private fun SidePanel(model: AppModel, host: GlobeHost) {
    var tab by remember { mutableStateOf(1) }
    var q by remember { mutableStateOf("") }
    val open = remember { mutableStateMapOf<String, Boolean>() }
    Box(
        Modifier.fillMaxSize().background(Color(0x99000000))
            .clickable(interactionSource = remember { MutableInteractionSource() }, indication = null) { model.sideOpen = false },
    ) {
        Column(
            Modifier.align(Alignment.CenterEnd).fillMaxHeight().widthIn(max = 360.dp).fillMaxWidth(0.88f).background(Sheet)
                .clickable(interactionSource = remember { MutableInteractionSource() }, indication = null) {}
                .statusBarsPadding().navigationBarsPadding().imePadding().padding(start = 16.dp, end = 12.dp, top = 16.dp),
        ) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                Text(if (tab == 1) "Classificar" else "Buscar território", color = TextC, fontSize = 21.sp, fontWeight = FontWeight.SemiBold, modifier = Modifier.weight(1f))
                Box(Modifier.size(40.dp).clip(CircleShape).clickable { model.sideOpen = false }, contentAlignment = Alignment.Center) {
                    Ico(18.dp, Color(0xFFC9D1E0)) { s -> close(s) }
                }
            }
            Spacer(Modifier.height(10.dp))
            Row(
                Modifier.clip(RoundedCornerShape(22.dp)).background(Surface).border(1.dp, Color(0xFF232B3D), RoundedCornerShape(22.dp)).padding(4.dp),
                horizontalArrangement = Arrangement.spacedBy(4.dp),
            ) {
                TabButton("Classificar", tab == 1) { tab = 1 }
                TabButton("Buscar", tab == 0) { tab = 0 }
            }
            Spacer(Modifier.height(12.dp))
            if (tab == 0) {
                Row(
                    Modifier.fillMaxWidth().height(48.dp).clip(CircleShape).background(Surface).border(1.dp, Line, CircleShape).padding(horizontal = 14.dp),
                    verticalAlignment = Alignment.CenterVertically,
                ) {
                    Ico(18.dp, Muted) { s -> search(s) }
                    Spacer(Modifier.width(8.dp))
                    Box(Modifier.weight(1f), contentAlignment = Alignment.CenterStart) {
                        if (q.isEmpty()) Text("Nome do território…", color = Color(0xFF7A8296), fontSize = 16.sp)
                        BasicTextField(
                            value = q, onValueChange = { q = it }, singleLine = true,
                            textStyle = TextStyle(color = TextC, fontSize = 16.sp), cursorBrush = SolidColor(Gold),
                            keyboardOptions = KeyboardOptions(capitalization = KeyboardCapitalization.Words, autoCorrectEnabled = false, imeAction = ImeAction.Search),
                            modifier = Modifier.fillMaxWidth(),
                        )
                    }
                }
                Spacer(Modifier.height(8.dp))
                val all = model.data.territories
                val nq = normSearch(q.trim())
                val list = remember(nq) {
                    if (nq.isEmpty()) all else all.filter { nq in it.norm }.sortedBy { if (it.norm.startsWith(nq)) 0 else 1 }
                }
                Text("${list.size} territórios", color = Muted, fontSize = 12.sp, modifier = Modifier.padding(start = 4.dp, bottom = 4.dp))
                LazyColumn(Modifier.fillMaxWidth().weight(1f)) {
                    items(list, key = { it.name }) { t ->
                        Row(
                            Modifier.fillMaxWidth().clip(RoundedCornerShape(12.dp)).clickable { model.sideOpen = false; model.goToTerritory(t, host) }
                                .padding(horizontal = 6.dp, vertical = 9.dp),
                            verticalAlignment = Alignment.CenterVertically,
                        ) {
                            // no flag: nothing, not an empty frame
                            val img = flagImage(t.flag)
                            Box(Modifier.size(width = 28.dp, height = 20.dp).clip(RoundedCornerShape(3.dp))) {
                                if (img != null) Image(img, null, Modifier.fillMaxSize())
                            }
                            Spacer(Modifier.width(10.dp))
                            Column(Modifier.weight(1f)) {
                                Text(t.name, color = TextC, fontSize = 15.sp, fontWeight = FontWeight.Medium)
                                Text(yearsText(t, model.data.histFrom, model.data.histTo), color = Muted, fontSize = 12.sp)
                            }
                        }
                    }
                }
            } else {
                val groups = remember { categoryGroups(model.data) }
                Text("Toque nas categorias para colorir no mapa os territórios de cada uma (até ${CAT_COLORS.size} ao mesmo tempo, cada uma com sua cor). " +
                    "Um território em mais de uma fica com a cor da primeira escolhida. As cores continuam ao mudar o ano.",
                    color = Muted, fontSize = 12.sp, modifier = Modifier.padding(start = 4.dp, end = 4.dp, bottom = 8.dp))
                LazyColumn(Modifier.fillMaxWidth().weight(1f)) {
                    for ((g, cats) in groups) {
                        item(key = "g:$g") {
                            val isOpen = open[g] ?: (g == groups.first().first || cats.any { model.isOn(it) })
                            Row(
                                Modifier.fillMaxWidth().padding(top = 6.dp).clip(RoundedCornerShape(12.dp)).background(Surface)
                                    .clickable { open[g] = !isOpen }.padding(horizontal = 12.dp, vertical = 12.dp),
                                verticalAlignment = Alignment.CenterVertically,
                            ) {
                                Text(g, color = TextC, fontSize = 15.sp, fontWeight = FontWeight.SemiBold, modifier = Modifier.weight(1f))
                                Text("${cats.size}", color = Muted, fontSize = 13.sp)
                                Spacer(Modifier.width(8.dp))
                                Ico(16.dp, Muted) { s -> chevron(s, !isOpen) }
                            }
                        }
                        val isOpen = open[g] ?: (g == groups.first().first || cats.any { model.isOn(it) })
                        if (isOpen) items(cats, key = { "c:$g:${it.label}" }) { c ->
                            val on = model.isOn(c)
                            val full = !on && model.filters.size >= CAT_COLORS.size
                            val col = if (on) Color(model.colorOf(c)) else LoC
                            Row(
                                Modifier.fillMaxWidth().clip(RoundedCornerShape(10.dp)).clickable(enabled = !full) { model.toggleFilter(c) }
                                    .padding(start = 14.dp, end = 8.dp, top = 10.dp, bottom = 10.dp),
                                verticalAlignment = Alignment.CenterVertically,
                            ) {
                                Box(Modifier.size(14.dp).clip(CircleShape).background(if (on) col else Color.Transparent).border(1.5.dp, col.copy(alpha = if (full) .4f else 1f), CircleShape))
                                Spacer(Modifier.width(10.dp))
                                Text(c.label, color = if (on) TextC else Color(0xFFC9D1E0), fontSize = 14.sp, modifier = Modifier.weight(1f))
                            }
                        }
                    }
                }
            }
        }
    }
}

// ---------------------------------------------------------------- start screen
@Composable
private fun TabButton(label: String, on: Boolean, onClick: () -> Unit) {
    Box(
        Modifier.height(36.dp).clip(RoundedCornerShape(18.dp)).background(if (on) Surface2 else Color.Transparent)
            .clickable(onClick = onClick).padding(horizontal = 14.dp),
        contentAlignment = Alignment.Center,
    ) { Text(label, color = if (on) TextC else Muted, fontWeight = FontWeight.SemiBold, fontSize = 14.sp) }
}

@Composable
private fun StartSheet(model: AppModel) {
    val total = model.selectedTotal()
    Column(
        Modifier.fillMaxWidth().clip(RoundedCornerShape(topStart = 28.dp, topEnd = 28.dp)).background(Sheet)
            .navigationBarsPadding().padding(start = 18.dp, end = 18.dp, top = 22.dp, bottom = 18.dp)
    ) {
        Row(Modifier.fillMaxWidth(), verticalAlignment = Alignment.Bottom) {
            Text("Escolher regiões", color = TextC, fontSize = 19.sp, fontWeight = FontWeight.SemiBold, modifier = Modifier.weight(1f))
            Text(if (total == model.data.entities.size) "$total países e territórios" else "$total selecionados", color = Color(0xFF9AA3B5), fontSize = 14.sp)
        }
        Spacer(Modifier.height(16.dp))
        val chips = REGIONS.map { (r, name) -> Triple(name, model.data.entities.count { it.region == r }, r) } + Triple("Todas", model.data.entities.size, "*")
        for (row in chips.chunked(2)) {
            Row(Modifier.fillMaxWidth().padding(bottom = 10.dp), horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                for ((name, count, r) in row) {
                    val on = if (r == "*") model.selected.size == REGIONS.size else r in model.selected
                    Chip(name, count, on, Modifier.weight(1f)) { if (r == "*") model.toggleAll() else model.toggleRegion(r) }
                }
            }
        }
        Spacer(Modifier.height(8.dp))
        Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
            val enabled = total > 0
            Row(
                Modifier.weight(1f).height(58.dp).clip(CircleShape).border(1.5.dp, Line2, CircleShape)
                    .clickable(enabled = enabled) { model.start(true) },
                horizontalArrangement = Arrangement.Center, verticalAlignment = Alignment.CenterVertically,
            ) {
                Ico(20.dp, Color(0xFFD5DBE7)) { s -> book(s) }
                Spacer(Modifier.width(10.dp))
                Text("Treino", color = Color(0xFFD5DBE7).copy(alpha = if (enabled) 1f else .45f), fontSize = 16.sp, fontWeight = FontWeight.SemiBold)
            }
            Row(
                Modifier.weight(1.35f).height(58.dp).clip(CircleShape).background(Cta.copy(alpha = if (enabled) 1f else .45f))
                    .clickable(enabled = enabled) { model.start(false) },
                horizontalArrangement = Arrangement.Center, verticalAlignment = Alignment.CenterVertically,
            ) {
                Ico(16.dp, Color(0xFF15181F), fill = true) { s -> play(s) }
                Spacer(Modifier.width(12.dp))
                Text("INICIAR", color = Color(0xFF15181F), fontSize = 17.sp, fontWeight = FontWeight.Bold, letterSpacing = 1.4.sp)
            }
        }
    }
}

@Composable
private fun Chip(name: String, count: Int, on: Boolean, modifier: Modifier, onClick: () -> Unit) {
    val shape = RoundedCornerShape(14.dp)
    Row(
        modifier.heightIn(min = 52.dp).clip(shape).background(if (on) Surface2 else Color.Transparent)
            .border(1.5.dp, if (on) Line2 else Line, shape).clickable(onClick = onClick).padding(horizontal = 14.dp, vertical = 6.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Box(Modifier.size(18.dp)) { if (on) Ico(18.dp, Color(0xFFE8ECF4)) { s -> check(s) } }
        Spacer(Modifier.width(10.dp))
        Text(name, color = if (on) Color(0xFFE8ECF4) else Muted, fontSize = 15.sp, fontWeight = FontWeight.Medium, modifier = Modifier.weight(1f), lineHeight = 18.sp)
        Text("$count", color = if (on) Color(0xFFC9D1E0) else Color(0xFF5D6577), fontSize = 15.sp)
    }
}

// ---------------------------------------------------------------- history
@Composable
private fun HistoryPanel(model: AppModel) {
    val n = model.rulerSize
    val nStops = model.rulerStops.size
    val density = LocalDensity.current
    val stopPx = with(density) { (STOP_W - 16.dp).toPx() / 2 }.roundToInt()
    // an old map's stop is wider than a year: scrolled by half the difference, its tick sits under the marker
    fun offsetOf(i: Int) = if (i < nStops) stopPx else 0
    val state = rememberLazyListState(initialFirstVisibleItemIndex = model.rulerIndex(model.year), initialFirstVisibleItemScrollOffset = offsetOf(model.rulerIndex(model.year)))
    val fling = rememberSnapFlingBehavior(lazyListState = state)
    val scope = rememberCoroutineScope()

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
    fun jump(i0: Int) = scope.launch { val i = i0.coerceIn(0, n - 1); state.scrollToItem(i, offsetOf(i)) }   // no animation through 100 years
    /** 100 years back or forward; among the old maps, at least one map */
    fun jumpYears(d: Int) {
        val cur = model.rulerIndex(model.year)
        var i = model.rulerIndex(model.year + d)
        if (i == cur) i += if (d > 0) 1 else -1
        jump(i)
    }

    Column(
        Modifier.fillMaxWidth().clip(RoundedCornerShape(topStart = 28.dp, topEnd = 28.dp)).background(Sheet)
            .navigationBarsPadding().padding(top = 14.dp, bottom = 16.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
    ) {
        Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(10.dp)) {
            // double arrows jump 100 years, single arrows 1 year
            RoundButton(double = true) { jumpYears(-100) }
            RoundButton { go(model.rulerIndex(model.year) - 1) }
            val label = yearLabel(model.year)
            Column(horizontalAlignment = Alignment.CenterHorizontally, modifier = Modifier.widthIn(min = 112.dp)) {
                Text(ageName(model.year).uppercase(), color = Muted, fontSize = 10.sp, letterSpacing = 1.5.sp, maxLines = 1)
                Text(label, color = TextC, fontSize = if (label.length > 8) 26.sp else if (label.length > 5) 32.sp else 40.sp, fontWeight = FontWeight.Bold, textAlign = TextAlign.Center, maxLines = 1)
            }
            RoundButton(right = true) { go(model.rulerIndex(model.year) + 1) }
            RoundButton(right = true, double = true) { jumpYears(100) }
        }
        Spacer(Modifier.height(6.dp))
        BoxWithConstraints(Modifier.fillMaxWidth()) {
            val half = maxWidth / 2 - 8.dp
            LazyRow(state = state, flingBehavior = fling, contentPadding = PaddingValues(horizontal = half), modifier = Modifier.fillMaxWidth()) {
                items(n) { i ->
                    val y = model.rulerYear(i)
                    val m = Modifier.clickable(interactionSource = remember { MutableInteractionSource() }, indication = null) { go(i) }
                    if (i < nStops) StopTick(y, m) else Tick(y, model.rulerStep(y), m)
                }
            }
            Box(Modifier.align(Alignment.TopCenter).width(3.dp).height(32.dp).clip(RoundedCornerShape(2.dp)).background(Gold))
        }
        // old borders come from interpreted historical maps (fixed height, so the sheet does not jump while the year changes)
        Text(
            if (model.year < model.yearByYearFrom) "Datas e fronteiras aproximadas" else if (model.year < model.data.modernFrom) "Fronteiras antigas: interpretação aproximada" else "",
            color = Muted, fontSize = 11.sp, maxLines = 1, textAlign = TextAlign.Center, modifier = Modifier.height(15.dp),
        )
    }
}

@Composable
private fun RoundButton(right: Boolean = false, double: Boolean = false, onClick: () -> Unit) {
    Box(
        Modifier.size(if (double) 40.dp else 46.dp).clip(CircleShape).background(Surface).border(1.dp, Color(0xFF232B3D), CircleShape).clickable(onClick = onClick),
        contentAlignment = Alignment.Center,
    ) { Ico(20.dp, Color(0xFFC9D1E0)) { s -> if (double) chevron2(s, right) else chevron(s, right) } }
}

/** width of an old map's stop on the History ruler */
private val STOP_W = 72.dp

/** an old map on the History ruler: a tall tick and its year */
@Composable
private fun StopTick(y: Int, modifier: Modifier) {
    Box(modifier.width(STOP_W).height(58.dp)) {
        Box(Modifier.align(Alignment.TopCenter).padding(top = 6.dp).width(2.dp).height(24.dp).background(Muted))
        Text(
            yearLabel(y), color = Muted, fontSize = 11.sp, softWrap = false, maxLines = 1,
            modifier = Modifier.align(Alignment.TopCenter).padding(top = 34.dp).width(STOP_W),
            textAlign = TextAlign.Center,
        )
    }
}

/** name of the period of history of a year, shown over the year on the History ruler */
fun ageName(y: Int): String = AGES.last { y >= it.first }.second

/** periods of history (start year, name), named as in the atlas "World Map Through the Ages" (norway-charts), which uses the same old maps */
private val AGES = listOf(
    Int.MIN_VALUE to "Pré-história profunda",
    -3000 to "Mundos antigos",
    -800 to "Mundo clássico",
    500 to "Mundo medieval",
    1500 to "Início da Idade Moderna",
    1800 to "Era dos impérios",
    1945 to "Pós-guerra",
    1991 to "Mundo contemporâneo",
)

@Composable
private fun Tick(y: Int, step: Int, modifier: Modifier) {
    Box(modifier.width(16.dp).height(58.dp)) {
        // one tick per stop: a year, or 10 or 100 years where the ruler goes in bigger steps (a label every 5 stops, a tall tick every 10)
        val big = y % (10 * step) == 0; val mid = y % (5 * step) == 0
        Box(
            Modifier.align(Alignment.TopCenter).padding(top = 6.dp).width(if (big) 2.dp else 1.dp)
                .height(if (big) 24.dp else if (mid) 18.dp else 12.dp)
                .background(if (big) Muted else if (mid) Color(0xFF5D6987) else Color(0xFF3D4863))
        )
        if (mid) Text(
            "$y", color = Muted, fontSize = 12.sp, softWrap = false,
            modifier = Modifier.align(Alignment.TopCenter).padding(top = 34.dp).width(48.dp),
            textAlign = TextAlign.Center,
        )
    }
}

// ---------------------------------------------------------------- game
@Composable
private fun GameHud(model: AppModel, modifier: Modifier, extra: @Composable () -> Unit) {
    var now by remember { mutableLongStateOf(0L) }
    LaunchedEffect(Unit) { while (true) { now = model.elapsed(); delay(250) } }
    LaunchedEffect(model.found.size) { model.save() }
    Row(
        modifier.fillMaxWidth().statusBarsPadding().padding(horizontal = 16.dp).padding(top = 6.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Row(
            Modifier.height(46.dp).clip(CircleShape).background(Surface).border(1.dp, Color(0xFF232B3D), CircleShape).padding(horizontal = 16.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            Box(Modifier.size(8.dp).clip(CircleShape).background(Gold))
            Spacer(Modifier.width(12.dp))
            Text("${model.found.size}", color = TextC, fontWeight = FontWeight.SemiBold, fontSize = 16.sp)
            Text(" / ${model.selectedTotal()}", color = Muted, fontWeight = FontWeight.Medium, fontSize = 16.sp)
            if (model.practice) {
                Text("  · treino", color = Muted, fontSize = 14.sp)
            } else {
                Spacer(Modifier.width(12.dp))
                Box(Modifier.width(1.dp).height(22.dp).background(Color(0xFF2C3447)))
                Spacer(Modifier.width(12.dp))
                Ico(18.dp, Muted) { s -> timer(s) }
                Spacer(Modifier.width(8.dp))
                Text(fmt(now), color = TextC, fontWeight = FontWeight.SemiBold, fontSize = 16.sp)
            }
        }
        Spacer(Modifier.weight(1f))
        extra()
        if (model.practice) {
            Box(
                Modifier.size(46.dp).clip(CircleShape).background(Surface).border(1.dp, if (model.revealed) Gold else Color(0xFF232B3D), CircleShape)
                    .clickable { model.toggleReveal() },
                contentAlignment = Alignment.Center,
            ) { if (model.revealed) Ico(22.dp, Gold) { s -> eyeOpen(s) } else Ico(22.dp, Color(0xFFC9D1E0)) { s -> eyeClosed(s) } }
            Spacer(Modifier.width(10.dp))
        }
        Box(
            Modifier.size(46.dp).clip(CircleShape).background(Surface).border(1.dp, Color(0xFF232B3D), CircleShape).clickable { model.requestQuit() },
            contentAlignment = Alignment.Center,
        ) { Ico(20.dp, Color(0xFFC9D1E0)) { s -> close(s) } }
    }
}

@Composable
private fun SearchArea(model: AppModel) {
    var text by remember { mutableStateOf("") }
    val focus = remember { FocusRequester() }
    val t = model.toast
    LaunchedEffect(t?.id) { if (t != null) { delay(2200); if (model.toast === t) model.toast = null } }
    LaunchedEffect(model.revealed) { if (!model.revealed) try { focus.requestFocus() } catch (_: Exception) {} }

    fun submit() {
        model.submit(text)
        val kind = model.toast?.kind
        if (kind == ToastKind.OK || kind == ToastKind.WARN) text = ""
    }

    Column(Modifier.fillMaxWidth().imePadding().navigationBarsPadding().padding(start = 16.dp, end = 16.dp, bottom = 16.dp), horizontalAlignment = Alignment.CenterHorizontally) {
        if (t != null) {
            val (fg, line) = when (t.kind) {
                ToastKind.OK -> Color(0xFFBDE6C3) to Color(0xFF2E5136)
                ToastKind.WARN -> Color(0xFFF0D49A) to Color(0xFF5A4A2A)
                ToastKind.ERR -> Color(0xFFF2B5B0) to Color(0xFF5A2F33)
            }
            Text(
                t.text, color = fg, fontSize = 14.sp, fontWeight = FontWeight.Medium, textAlign = TextAlign.Center,
                modifier = Modifier.padding(bottom = 10.dp).clip(RoundedCornerShape(12.dp)).background(Color(0xFF1A2133))
                    .border(1.dp, line, RoundedCornerShape(12.dp)).padding(horizontal = 14.dp, vertical = 8.dp),
            )
        }
        val border = when (t?.kind) { ToastKind.OK -> Ok; ToastKind.WARN -> Warn; ToastKind.ERR -> Err; null -> Line }
        Row(
            Modifier.fillMaxWidth().height(60.dp).clip(CircleShape).background(Surface).border(1.5.dp, border, CircleShape).padding(start = 18.dp, end = 8.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            Ico(20.dp, Muted) { s -> search(s) }
            Spacer(Modifier.width(10.dp))
            Box(Modifier.weight(1f), contentAlignment = Alignment.CenterStart) {
                if (text.isEmpty()) Text(if (model.revealed) "Toque no olho para recomeçar" else "Digite um país…", color = Color(0xFF7A8296), fontSize = 17.sp)
                BasicTextField(
                    value = text,
                    onValueChange = { text = it },
                    enabled = !model.revealed,
                    singleLine = true,
                    textStyle = TextStyle(color = TextC, fontSize = 17.sp, fontWeight = FontWeight.Medium),
                    cursorBrush = SolidColor(Gold),
                    keyboardOptions = KeyboardOptions(capitalization = KeyboardCapitalization.Words, autoCorrectEnabled = false, imeAction = ImeAction.Go),
                    keyboardActions = KeyboardActions(onGo = { submit() }, onDone = { submit() }),
                    modifier = Modifier.fillMaxWidth().focusRequester(focus),
                )
            }
            Box(Modifier.size(44.dp).clip(CircleShape).background(Gold).clickable { submit() }, contentAlignment = Alignment.Center) {
                Ico(20.dp, Color(0xFF1A1A1A)) { s -> arrow(s) }
            }
        }
    }
}

@Composable
private fun DialogOverlay(model: AppModel, d: DialogKind) {
    Box(
        Modifier.fillMaxSize().background(Color(0xAA000000)).clickable(interactionSource = remember { MutableInteractionSource() }, indication = null) {},
        contentAlignment = Alignment.Center,
    ) {
        Column(
            Modifier.padding(24.dp).widthIn(max = 360.dp).fillMaxWidth().clip(RoundedCornerShape(22.dp)).background(Color(0xFF141B2A))
                .border(1.dp, Line, RoundedCornerShape(22.dp)).padding(start = 20.dp, end = 20.dp, top = 24.dp, bottom = 18.dp),
            horizontalAlignment = Alignment.CenterHorizontally,
        ) {
            when (d) {
                DialogKind.ConfirmQuit -> {
                    Text("Encerrar partida?", color = TextC, fontSize = 20.sp, fontWeight = FontWeight.Bold)
                    Spacer(Modifier.height(8.dp))
                    Text("Você encontrou ${model.found.size} de ${model.selectedTotal()}. O progresso desta partida será apagado.", color = Color(0xFFB4BBCA), fontSize = 15.sp, textAlign = TextAlign.Center)
                    Spacer(Modifier.height(20.dp))
                    DialogButtons("Continuar", { model.dialog = null }, "Encerrar") { model.dialog = null; model.endGame() }
                }
                is DialogKind.Finished -> {
                    Text("Você encontrou todos!", color = TextC, fontSize = 20.sp, fontWeight = FontWeight.Bold)
                    Spacer(Modifier.height(8.dp))
                    Text("${d.total} países e territórios", color = Color(0xFFB4BBCA), fontSize = 15.sp)
                    d.timeMs?.let { Text(fmt(it), color = Gold, fontSize = 40.sp, fontWeight = FontWeight.Bold, modifier = Modifier.padding(vertical = 6.dp)) }
                    Spacer(Modifier.height(16.dp))
                    DialogButtons("Ver o globo", { model.dialog = null }, "Jogar de novo") { model.dialog = null; model.endGame() }
                }
            }
        }
    }
}

@Composable
private fun DialogButtons(a: String, onA: () -> Unit, b: String, onB: () -> Unit) {
    Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
        Box(Modifier.weight(1f).height(48.dp).clip(CircleShape).border(1.5.dp, Line, CircleShape).clickable(onClick = onA), contentAlignment = Alignment.Center) {
            Text(a, color = TextC, fontSize = 15.sp, fontWeight = FontWeight.SemiBold)
        }
        Box(Modifier.weight(1f).height(48.dp).clip(CircleShape).background(Cta).clickable(onClick = onB), contentAlignment = Alignment.Center) {
            Text(b, color = Color(0xFF15181F), fontSize = 15.sp, fontWeight = FontWeight.SemiBold)
        }
    }
}

private fun fmt(ms: Long): String {
    val s = ms / 1000; val h = s / 3600; val m = (s % 3600) / 60; val x = s % 60
    return if (h > 0) "%d:%02d:%02d".format(h, m, x) else "%02d:%02d".format(m, x)
}

// ---------------------------------------------------------------- tiny icons (drawn, no icon library)
@Composable
private fun Ico(size: Dp, color: Color, fill: Boolean = false, draw: DrawScope.(Float) -> Path) {
    Canvas(Modifier.size(size)) {
        val s = this.size.width / 24f
        val p = draw(s)
        if (fill) drawPath(p, color) else drawPath(p, color, style = Stroke(width = 2.2f * s, cap = StrokeCap.Round, join = StrokeJoin.Round))
    }
}

private fun pathOf(s: Float, block: Path.(Float) -> Unit) = Path().apply { block(s) }
private fun Path.m(x: Float, y: Float, s: Float) = moveTo(x * s, y * s)
private fun Path.l(x: Float, y: Float, s: Float) = lineTo(x * s, y * s)
private fun Path.circle(cx: Float, cy: Float, r: Float, s: Float) =
    addOval(androidx.compose.ui.geometry.Rect(Offset((cx - r) * s, (cy - r) * s), androidx.compose.ui.geometry.Size(2 * r * s, 2 * r * s)))

private fun check(s: Float) = pathOf(s) { m(4.5f, 12.5f, it); l(9.5f, 17.5f, it); l(19.5f, 7f, it) }
private fun close(s: Float) = pathOf(s) { m(6f, 6f, it); l(18f, 18f, it); m(18f, 6f, it); l(6f, 18f, it) }
private fun play(s: Float) = pathOf(s) { m(5f, 3f, it); l(21f, 12f, it); l(5f, 21f, it); close() }
private fun arrow(s: Float) = pathOf(s) { m(5f, 12f, it); l(19f, 12f, it); m(13f, 6f, it); l(19f, 12f, it); l(13f, 18f, it) }
private fun chevron(s: Float, right: Boolean) = pathOf(s) { if (right) { m(9f, 5f, it); l(16f, 12f, it); l(9f, 19f, it) } else { m(15f, 5f, it); l(8f, 12f, it); l(15f, 19f, it) } }
private fun chevron2(s: Float, right: Boolean) = pathOf(s) {
    if (right) { m(5f, 5f, it); l(12f, 12f, it); l(5f, 19f, it); m(12f, 5f, it); l(19f, 12f, it); l(12f, 19f, it) }
    else { m(19f, 5f, it); l(12f, 12f, it); l(19f, 19f, it); m(12f, 5f, it); l(5f, 12f, it); l(12f, 19f, it) }
}
private fun layers(s: Float) = pathOf(s) {
    m(12f, 3.5f, it); l(21f, 8.5f, it); l(12f, 13.5f, it); l(3f, 8.5f, it); close()
    m(3f, 12.5f, it); l(12f, 17.5f, it); l(21f, 12.5f, it)
    m(3f, 16.5f, it); l(12f, 21.5f, it); l(21f, 16.5f, it)
}
/** painter's palette: the classification (colour the territories by category) */
private fun palette(s: Float) = pathOf(s) {
    m(12f, 3f, it)
    cubicTo(6.5f * it, 3f * it, 3f * it, 7f * it, 3f * it, 12f * it)
    cubicTo(3f * it, 17f * it, 7f * it, 21f * it, 12f * it, 21f * it)
    cubicTo(13.4f * it, 21f * it, 14f * it, 20.2f * it, 14f * it, 19.2f * it)
    cubicTo(14f * it, 17.8f * it, 12.8f * it, 17.3f * it, 12.8f * it, 16f * it)
    cubicTo(12.8f * it, 14.9f * it, 13.7f * it, 14.2f * it, 14.8f * it, 14.2f * it)
    l(17f, 14.2f, it)
    cubicTo(19.3f * it, 14.2f * it, 21f * it, 12.6f * it, 21f * it, 10.5f * it)
    cubicTo(21f * it, 6.3f * it, 17f * it, 3f * it, 12f * it, 3f * it)
    close()
    circle(7.6f, 11.2f, 1.1f, it); circle(10f, 7.2f, 1.1f, it); circle(14.6f, 7.2f, 1.1f, it); circle(17.4f, 10.4f, 1.1f, it)
}
/** speech bubble with "!": Reportar */
private fun bubble(s: Float) = pathOf(s) {
    m(5f, 4f, it); l(19f, 4f, it); quadraticBezierTo(21f * it, 4f * it, 21f * it, 6f * it); l(21f, 15f, it)
    quadraticBezierTo(21f * it, 17f * it, 19f * it, 17f * it); l(10f, 17f, it); l(6f, 21f, it); l(6f, 17f, it); l(5f, 17f, it)
    quadraticBezierTo(3f * it, 17f * it, 3f * it, 15f * it); l(3f, 6f, it); quadraticBezierTo(3f * it, 4f * it, 5f * it, 4f * it); close()
    m(12f, 7.5f, it); l(12f, 11.5f, it); m(12f, 14f, it); l(12f, 14.1f, it)
}
private fun search(s: Float) = pathOf(s) { circle(10.5f, 10.5f, 6.5f, it); m(15.5f, 15.5f, it); l(21f, 21f, it) }
private fun timer(s: Float) = pathOf(s) { circle(12f, 13.5f, 7.5f, it); m(12f, 13.5f, it); l(12f, 9f, it); m(9.5f, 2.5f, it); l(14.5f, 2.5f, it) }
private fun book(s: Float) = pathOf(s) { m(4f, 19.5f, it); l(4f, 5f, it); quadraticBezierTo(4f * it, 3.5f * it, 5.5f * it, 3.5f * it); l(19f, 3.5f, it); l(19f, 18.5f, it); l(5.5f, 18.5f, it); quadraticBezierTo(4f * it, 18.5f * it, 4f * it, 20f * it); quadraticBezierTo(4f * it, 21.5f * it, 5.5f * it, 21.5f * it); l(19f, 21.5f, it) }
private fun eyeOpen(s: Float) = pathOf(s) {
    m(2.5f, 12f, it); quadraticBezierTo(12f * it, 1f * it, 21.5f * it, 12f * it); quadraticBezierTo(12f * it, 23f * it, 2.5f * it, 12f * it); close()
    circle(12f, 12f, 3f, it)
}
private fun eyeClosed(s: Float) = pathOf(s) {
    m(3f, 10f, it); quadraticBezierTo(12f * it, 19f * it, 21f * it, 10f * it)
    m(6.2f, 13.2f, it); l(4.5f, 16f, it); m(12f, 14.8f, it); l(12f, 18f, it); m(17.8f, 13.2f, it); l(19.5f, 16f, it)
}
