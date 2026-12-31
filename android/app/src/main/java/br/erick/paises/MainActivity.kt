package br.erick.paises

import androidx.compose.ui.draw.drawWithContent
import androidx.compose.foundation.selection.toggleable
import androidx.compose.foundation.selection.selectableGroup
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.ExperimentalLayoutApi
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.clearAndSetSemantics
import androidx.compose.foundation.selection.selectable
import androidx.compose.ui.semantics.liveRegion
import androidx.compose.ui.semantics.LiveRegionMode
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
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
import androidx.compose.foundation.layout.requiredWidth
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

class MainActivity : ComponentActivity() {
    private lateinit var host: GlobeHost
    private lateinit var model: AppModel
    private lateinit var reporter: Reporter

    /** true once the data is read and the globe exists (the data is read on a background thread when the app opens) */
    private var ready = false
    private var resumed = false
    private var mapLoad: Thread? = null

    override fun onCreate(savedInstanceState: Bundle?) {
        Reporter.installCrashHandler(applicationContext)
        enableEdgeToEdge()
        super.onCreate(savedInstanceState)
        // the window shows the background colour at once; the data is read off the main thread so the app never freezes opening
        ui = themeById(getSharedPreferences("paises", Context.MODE_PRIVATE).getString("theme", null))
        setContent { Box(Modifier.fillMaxSize().background(Bg)) }
        val main = Handler(Looper.getMainLooper())
        Thread {
            VOYAGES = loadVoyages(this)
            val loaded = try { load() } catch (t: Throwable) { main.post { throw t }; return@Thread }
            main.post { if (!isDestroyed) start(loaded.first, loaded.second, loaded.third) }
            // the History tab opens as soon as its map is read; what only its panels use comes after, still in the background
            mapLoad?.join()
            main.post { if (ready) model.historyLoaded() }
            loaded.first.warmLists()
            main.post { if (ready) { model.listsLoaded(); host.redraw() } }
        }.start()
    }

    private fun load(): Triple<GeoData, List<City>, List<HistEvent>> {
        val data = GeoData(this)
        data.without2 = packageName.endsWith(".teste") && intent.getBooleanExtra("semFormato2", false)   // adb shell am start … --ez semFormato2 true
        // the biggest read, side by side with the rest of the opening: by the first tap in History it is normally done
        mapLoad = Thread { data.warmMap() }.apply { start() }
        val cities = try {
            val a = org.json.JSONArray(assets.open("cities.json").bufferedReader().use { it.readText() })
            List(a.length()) { i -> a.getJSONObject(i).let { City(it.getString("n"), it.getInt("y"), it.getDouble("lon"), it.getDouble("lat"), it.optInt("y1", Int.MAX_VALUE), it.optString("t").ifEmpty { null }) } }
        } catch (_: Exception) { emptyList() }
        val places = try {
            val a = org.json.JSONArray(assets.open("places.json").bufferedReader().use { it.readText() })
            List(a.length()) { i -> a.getJSONObject(i).let { o -> City(o.getString("n"), o.getInt("a"), o.getDouble("lon"), o.getDouble("lat"), o.getInt("b"),
                "${o.getString("t")} · atestado ${yearLabel(o.getInt("a"))}–${yearLabel(o.getInt("b"))}", place = true) } }
        } catch (_: Exception) { emptyList() }
        val events = try {
            val a = org.json.JSONArray(assets.open("events.json").bufferedReader().use { it.readText() })
            List(a.length()) { i -> a.getJSONObject(i).let { HistEvent(withoutYear(it.getString("n"), it.getInt("y")), it.getInt("y"), it.getDouble("lon"), it.getDouble("lat"),
                kind = it.optString("k"), wiki = it.optString("w").ifEmpty { null }, place = it.optString("pl").ifEmpty { null }, prio = it.optInt("p"),
                day = it.optString("d").let { d -> if (d.length == 5) (d.substring(0, 2).toIntOrNull() ?: 0) * 100 + (d.substring(3).toIntOrNull() ?: 0) else 0 },
                text = it.optString("t").ifEmpty { null }) } }
        } catch (_: Exception) { emptyList() }
        return Triple(data, cities + places, events)
    }

    /** the year is always shown beside an event's name: drop it from the end of the name ("… em 1926", "… (217)") */
    private fun withoutYear(name: String, year: Int): String {
        val y = if (year < 0) "${-year} a\\.C\\." else "$year"
        return name.replace(Regex("""(\s+em\s+$y|\s*\($y\))$"""), "").ifBlank { name }
    }

    private fun start(data: GeoData, cities: List<City>, events: List<HistEvent>) {
        model = AppModel(data, getSharedPreferences("paises", Context.MODE_PRIVATE), cities, events)
        model.restore()
        host = GlobeHost(this, data)
        val handler = Handler(Looper.getMainLooper())
        host.listener = object : GlobeListener {
            override fun labels() = model.labels()
            override fun before() = model.compareYear?.takeIf { model.mode == Mode.HISTORY }?.let { model.historyLabels(it) to model.split }
            override fun cities() = model.cities()
            override fun events() = model.events()
            override fun eventDetail() = model.eventDetail
            override fun labelMode() = model.labelMode()
            override fun histFlags() = model.mode == Mode.HISTORY && model.histFlags
            override fun onInfo(item: LabelItem) { if (model.mode == Mode.HISTORY) model.info = item }
            override fun hasVoyage() = model.voyage != null
            override fun onVoyageStop(i: Int) {
                val r = model.voyage ?: return
                model.voyageStop = i
                // the ruler and the borders follow the year of the stop (a voyage of several years, like Darwin's)
                val y = r.pts.take(i + 1).lastOrNull { it.year != null }?.year
                if (y != null && y != model.year && y >= data.histFrom && y <= data.histTo) { model.year = y; model.jumpTo = y }
            }
            override fun onEvent(e: HistEvent) { if (model.mode == Mode.HISTORY) model.eventCard = e }
            override fun leaders() = model.leaders()
            // a ruler: the same card as the events, with the person's article (kind "lead")
            override fun onLeader(p: LeaderPerson, card: LeaderCard) {
                if (model.mode == Mode.HISTORY) model.openLeader(p, card.place, card.lon, card.lat)
            }
            override fun onTap(lon: Double, lat: Double, sx: Float, sy: Float) {
                if (model.historyPending) return
                if (model.mode == Mode.HISTORY) { model.sideOpen = false; model.layersOpen = false; model.historyTap(sx, sy, host); host.redraw(); return }
                val id = model.tapTarget(lon, lat, sx, sy, host)
                if (id == null) { model.clearOutline(); return }
                val right = if (model.quiz != Quiz.NAMES && !model.revealed) model.tapAnswer(id, sx, sy, host) else null
                if (model.quiz != Quiz.NAMES && model.target != null && !model.revealed && (right != null || !model.isFound(id))) {
                    // wrong: the tapped place gets its outline, so it is clear which one was taken
                    val e = model.guess(right ?: id)
                    if (e == null) model.outlineOf(id, host.renderer.hit) else if (e.id != id) host.flyTo(e.lon, e.lat, host.cam.zoom)
                    host.redraw(); handler.postDelayed({ host.redraw() }, 2600)
                    return
                }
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
    override fun onPause() {
        resumed = false
        if (ready) {
            if (model.mode == Mode.HISTORY) model.saveView(host.cam.lon0, host.cam.lat0, host.cam.zoom)
            model.pause(); host.onPause()
        }
        super.onPause()
    }
}

@Composable
fun App(model: AppModel, host: GlobeHost, reporter: Reporter) {
    val ctx = LocalContext.current
    var topY by remember { mutableFloatStateOf(0f) }
    var bottomY by remember { mutableFloatStateOf(0f) }
    val scope = rememberCoroutineScope()

    LaunchedEffect(model.mode, model.year) { model.info = null }
    val inHistory = model.mode == Mode.HISTORY
    DisposableEffect(inHistory) {
        if (inHistory) model.takeSavedView()?.let { host.flyTo(it[0], it[1], it[2]) }
        // kept when the tab is left (and in onPause, when the app is)
        onDispose { if (inHistory) model.saveView(host.cam.lon0, host.cam.lat0, host.cam.zoom) }
    }
    LaunchedEffect(model.histLabels, model.showCities, model.showPlaces, model.showEvents, model.eventDetail, model.hiddenKinds, model.histFlags, ui, model.showLeaders) { host.redraw() }
    LaunchedEffect(model.styleVersion, model.mode, model.selected, model.level, model.revealed, model.year) {
        host.autoRotate = model.mode == Mode.START
        host.widthFill = if (model.mode == Mode.HISTORY) 0.54 else 0.47
        if (model.mode != Mode.HISTORY) { model.playing = false; model.compareYear = null }
        host.applyStyle(model.style(host.renderer.dotEntities))
    }
    // the left side of the curtain does not change with the ruler
    LaunchedEffect(model.styleVersion, model.mode, model.compareYear) {
        host.renderer.before.set(model.compareYear?.takeIf { model.mode == Mode.HISTORY }?.let { model.style(host.renderer.dotEntities, it, main = false) })
        host.redraw()
    }
    LaunchedEffect(model.split) { host.renderer.split = model.split; host.redraw() }
    LaunchedEffect(topY, bottomY) { host.setInsets(topY, bottomY) }
    // the globe is drawn again when the high resolution photo arrives or goes
    LaunchedEffect(SatHd.state) { host.redraw() }
    // the label of a country just found disappears after a moment
    LaunchedEffect(model.toast?.id) { if (model.toast != null) { delay(2700); host.redraw() } }

    LaunchedEffect(model.filters) { model.styleVersion++ }
    // last state kept on disk: a freeze is only found when the app opens again
    LaunchedEffect(model.mode, model.year, model.info, model.historyPending) { delay(1500); try { reporter.saveState(reportContext(model, host, ctx)) } catch (_: Exception) {} }
    BackHandler(enabled = model.mode != Mode.START || model.optionsOpen || model.dialog != null || model.yearDialog || reporter.draft != null || reporter.problem != null || model.historyPending) {
        when {
            reporter.draft != null -> reporter.draft = null
            reporter.problem != null -> reporter.problem = null
            model.tipsShowing -> model.closeTips()
            model.dialog != null -> model.dialog = null
            model.yearDialog -> model.yearDialog = false
            model.optionsOpen -> if (model.optionsPage != null) model.optionsPage = null else model.optionsOpen = false
            model.historyPending -> model.cancelHistory()
            model.eventCard != null -> model.eventCard = null
            model.todayOpen -> model.todayOpen = false
            model.routesOpen -> model.routesOpen = false
            model.sideOpen -> model.sideOpen = false
            model.layersOpen -> model.layersOpen = false
            model.voyage != null -> model.endVoyage(host)
            model.cardPick() != null -> model.closeCard()
            model.info != null -> model.info = null
            model.mode == Mode.GAME -> model.requestQuit()
            else -> model.mode = Mode.START
        }
    }

    Box(Modifier.fillMaxSize().background(Bg)) {
        AndroidView(factory = { host }, modifier = Modifier.fillMaxSize())

        val modal = model.dialog != null || model.yearDialog || reporter.draft != null || reporter.problem != null || model.tipsShowing
        val page = model.optionsOpen || (model.mode == Mode.HISTORY && ((model.sideOpen && model.sideTab == 0) || model.eventCard != null))
        Box(Modifier.fillMaxSize().then(if (modal || page) Modifier.clearAndSetSemantics {} else Modifier)) {
        if (model.mode == Mode.START || model.mode == Mode.HISTORY) {
            // no header: only the status bar above the globe, so it gets the most room
            Box(Modifier.fillMaxWidth().statusBarsPadding().height(1.dp).onGloballyPositioned { topY = it.boundsInRoot().bottom })
            if (model.mode == Mode.HISTORY && !model.layersOpen && !model.sideOpen) Curtain(model, topY, bottomY)
            // never behind what comes up from the bottom: they only have the height above it
            val room = with(LocalDensity.current) { if (bottomY > 0f) (bottomY.toDp() - 4.dp).coerceAtLeast(160.dp) else Dp.Unspecified }
            if (model.mode == Mode.HISTORY) SideButtons(model, Modifier.align(Alignment.TopEnd).heightIn(max = room).onGloballyPositioned {
                val b = it.boundsInRoot()
                host.sideButtons = android.graphics.RectF(b.left, b.top, b.right, b.bottom)
            })
            if (model.mode == Mode.HISTORY && (model.filters.isNotEmpty() || model.cardPick() != null) && !model.sideOpen) FilterKey(model, host, with(LocalDensity.current) { topY.toDp() })
            Column(Modifier.align(Alignment.BottomCenter)) {
                Box(Modifier.fillMaxWidth().onGloballyPositioned { bottomY = it.boundsInRoot().top }) {
                    when {
                        model.mode == Mode.START -> StartSheet(model)
                        model.todayOpen -> TodayPanel(model, host)
                        model.routesOpen -> RoutesPanel(model, host)
                        model.layersOpen -> LayersBar(model)
                        model.sideOpen && model.sideTab == 1 -> ColorsSheet(model)
                        else -> Column {
                            val card = model.cardPick() != null
                            if (model.voyage != null) VoyageBar(model, host) else if (card) PlaceCard(model)
                            TimeBar(model, joined = card)
                        }
                    }
                }
                NavBar(model)
            }
        } else {
            GameHud(model, Modifier.onGloballyPositioned { topY = it.boundsInRoot().bottom }) {
                ReportButton(reporter) { reporter.start(host, reportContext(model, host, ctx)) }
                Spacer(Modifier.width(10.dp))
            }
            Box(Modifier.align(Alignment.BottomCenter).onGloballyPositioned { bottomY = it.boundsInRoot().top }) {
                SearchArea(model, host)
            }
        }
        }
        if (model.mode == Mode.START || model.mode == Mode.HISTORY) Box(Modifier.fillMaxSize().then(if (modal) Modifier.clearAndSetSemantics {} else Modifier)) {
            if (model.mode == Mode.HISTORY && model.sideOpen && model.sideTab == 0) SearchScreen(model, host)
            if (model.mode == Mode.HISTORY) model.eventCard?.let { e -> EventCard(e, model.openPerson.takeIf { e.kind == "lead" }, model) { model.eventCard = null } }
            if (model.optionsOpen) OptionsScreen(model) {
                model.optionsOpen = false
                // the print of the report must show the screen behind the options, not the options
                scope.launch { delay(350); reporter.start(host, reportContext(model, host, ctx)) }
            }
        }

        if (model.tipsShowing) TipCard(model)
        model.dialog?.let { d -> DialogOverlay(model, d) }
        if (model.yearDialog) YearDialog(model)
        reporter.draft?.let { d -> ReportSheet(reporter, d) }
        reporter.problem?.let { p -> ProblemDialog(reporter, p) }
    }
}

// ---------------------------------------------------------------- History: event card
internal class WikiSummary(val title: String, val extract: String, val image: ImageBitmap?, val url: String)

/** summary of a Wikipedia article ("pt:Title" or "en:Title"): text and picture, read from the Wikipedia REST API */
internal fun wikiSummary(wiki: String): WikiSummary? {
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
private fun EventCard(e: HistEvent, who: LeaderPerson?, model: AppModel, onClose: () -> Unit) {
    val ctx = LocalContext.current
    var sum by remember(e) { mutableStateOf<WikiSummary?>(null) }
    var failed by remember(e) { mutableStateOf(false) }
    LaunchedEffect(e) {
        val w = e.wiki
        if (w == null) { failed = true; return@LaunchedEffect }
        val r = kotlinx.coroutines.withContext(kotlinx.coroutines.Dispatchers.IO) {
            var got: WikiSummary? = null
            for (attempt in 0..1) {   // the first read on a cold connection sometimes fails: one more try
                got = try { wikiSummary(w) } catch (_: Exception) { null }
                if (got != null) break
                if (attempt == 0) kotlinx.coroutines.delay(800)
            }
            got
        }
        if (r == null) failed = true else sum = r
    }
    val (kindName, kindColor) = if (e.kind == "lead") "Líder" to 0xFFB0383F.toInt() else if (e.kind == "class") "Classificação" to 0xFFD4A33A.toInt() else EVENT_KINDS[e.kind] ?: EVENT_KINDS.getValue("")
    Modal(Alignment.BottomCenter, onClose, Modifier.navigationBarsPadding().padding(Space.m).heightIn(max = 560.dp)) {
        val url = sum?.url ?: e.wiki?.let { w -> "https://${w.substringBefore(':', "en")}.m.wikipedia.org/wiki/" + java.net.URLEncoder.encode(w.substringAfter(':').replace(' ', '_'), "UTF-8").replace("+", "%20") }
        Column(Modifier.fillMaxWidth().padding(18.dp)) {
        // a ruler has a head of their own: portrait beside the name, not a wide picture that blows the face up
        if (who != null) { LeaderHead(who, e.place.orEmpty(), sum?.image, onClose); Neighbours(model, who) } else {
            Row(verticalAlignment = Alignment.CenterVertically) {
                Box(Modifier.size(10.dp).clip(CircleShape).background(Color(kindColor)))
                Spacer(Modifier.width(Space.s))
                Text(kindName, color = TextC, fontSize = Type.label, fontWeight = FontWeight.Bold, modifier = Modifier.weight(1f))
                IconAction("Fechar", onClose) { close(it) }
            }
            Spacer(Modifier.height(8.dp))
            Text(e.name, color = TextC, fontSize = Type.title, fontWeight = FontWeight.Bold)
            if (e.kind != "class") {
                Spacer(Modifier.height(4.dp))
                Text(listOfNotNull(e.place, yearLabel(e.year)).joinToString(" · "), color = Muted, fontSize = Type.note)
            }
        }
        // the title and the close button stay in view; the photo and the summary scroll under them
        Column(Modifier.weight(1f, fill = false).verticalScroll(rememberScrollState())) {
            sum?.image?.takeIf { who == null }?.let { img ->
                Spacer(Modifier.height(14.dp))
                Image(img, contentDescription = null, contentScale = androidx.compose.ui.layout.ContentScale.Crop,
                    modifier = Modifier.fillMaxWidth().height(170.dp).clip(RoundedCornerShape(14.dp)))
            }
            Spacer(Modifier.height(12.dp))
            // the app is in Portuguese: an article that only exists in English gives the picture, not its text
            val english = e.wiki != null && !e.wiki.startsWith("pt:")
            when {
                e.text != null -> Text(e.text, color = Ink, fontSize = Type.body, lineHeight = 21.sp)
                english -> Text("O artigo da Wikipedia sobre este assunto só existe em inglês.", color = Muted, fontSize = Type.note)
                sum != null -> Text(sum!!.extract, color = Ink, fontSize = Type.body, lineHeight = 21.sp)
                failed -> Text(if (e.wiki == null) if (e.kind == "lead") "Sem artigo da Wikipedia ligado a esta pessoa." else "Sem artigo da Wikipedia para este evento." else "Não foi possível carregar o resumo da Wikipedia (sem internet?).", color = Muted, fontSize = Type.note)
                else -> Text("Carregando resumo da Wikipedia…", color = Muted, fontSize = Type.note)
            }
        }
            // the button stays in view: the summary above scrolls, it does not
            if (url != null) {
                Spacer(Modifier.height(12.dp))
                ActionButton(if (e.wiki?.startsWith("pt:") == false) "Ler na Wikipedia (em inglês)" else "Ler na Wikipedia", primary = false, modifier = Modifier.fillMaxWidth()) {
                    try { ctx.startActivity(android.content.Intent(android.content.Intent.ACTION_VIEW, android.net.Uri.parse(url))) } catch (_: Exception) {}
                }
            }
        }
    }
}

// ---------------------------------------------------------------- Reportar
@Composable
private fun ReportButton(reporter: Reporter, onClick: () -> Unit) {
    Box(
        Modifier.size(46.dp).raised(CircleShape)
            .clickable(enabled = !reporter.busy, onClick = onClick).semantics { contentDescription = "Reportar um problema" },
        contentAlignment = Alignment.Center,
    ) { Ico(22.dp, if (reporter.busy) Gold else Ink) { s -> bubble(s) } }
}

/** the print just taken, the state of the app and a comment; "Enviar" opens the new issue on GitHub */
@Composable
private fun ReportSheet(reporter: Reporter, d: ReportDraft) {
    var text by remember { mutableStateOf("") }
    var showCtx by remember { mutableStateOf(false) }
    val focus = remember { FocusRequester() }
    LaunchedEffect(Unit) { try { focus.requestFocus() } catch (_: Exception) {} }
    val shot = remember(d) { d.shot?.asImageBitmap() }
    Modal(Alignment.BottomCenter, modifier = Modifier.imePadding().navigationBarsPadding().padding(Space.m)) {
        Column(Modifier.fillMaxWidth().padding(18.dp)) {
            Text("Reportar", color = TextC, fontSize = Type.title, fontWeight = FontWeight.Bold)
            Spacer(Modifier.height(4.dp))
            Text("Vai para o GitHub do app com o print e a situação da tela.",
                color = Muted, fontSize = Type.label)
            Spacer(Modifier.height(12.dp))
            Row {
                if (shot != null) {
                    Image(shot, null, Modifier.height(150.dp).widthIn(max = 90.dp).clip(ButtonShape))
                    Spacer(Modifier.width(12.dp))
                }
                TextArea(text, { text = it }, "O que está errado? (opcional)", Modifier.weight(1f).height(150.dp), Modifier.focusRequester(focus))
            }
            Text(if (showCtx) "Ocultar dados enviados" else "Ver dados enviados", color = Gold, fontSize = Type.label,
                modifier = Modifier.clickable { showCtx = !showCtx }.padding(vertical = Space.m))
            if (showCtx) {
                LazyColumn(Modifier.fillMaxWidth().heightIn(max = 160.dp).padding(top = 6.dp)) {
                    item { Text(d.context, color = Muted, fontSize = Type.caption) }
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
    Modal(Alignment.Center, modifier = Modifier.padding(Space.xl)) {
        Column(Modifier.fillMaxWidth().padding(start = 20.dp, end = 20.dp, top = 24.dp, bottom = 18.dp), horizontalAlignment = Alignment.CenterHorizontally) {
            Text(p.kind, color = TextC, fontSize = Type.title, fontWeight = FontWeight.Bold, textAlign = TextAlign.Center)
            Spacer(Modifier.height(8.dp))
            Text("Enviar o relatório do erro?", color = Muted, fontSize = Type.body, textAlign = TextAlign.Center)
            Spacer(Modifier.height(14.dp))
            TextArea(text, { text = it }, "O que você estava fazendo? (opcional)", Modifier.fillMaxWidth().height(90.dp))
            Spacer(Modifier.height(16.dp))
            DialogButtons("Agora não", { reporter.problem = null }, "Enviar") { reporter.sendProblem(p, text) }
        }
    }
}

@Composable
internal fun flagImage(ref: String, big: Boolean = false): ImageBitmap? {
    val ctx = LocalContext.current
    return remember(ref, big) {
        if (ref == "blank") null else {
            val name = (if (ref.startsWith("x:")) "x_" else "h_") + ref.substring(2) + ".png"
            fun read(dir: String) = try { ctx.assets.open("$dir/$name").use { android.graphics.BitmapFactory.decodeStream(it) }?.asImageBitmap() } catch (_: Exception) { null }
            // flags-big has today's flags only (tools/gen-flags-big.py)
            (if (big) read("flags-big") else null) ?: read("flags")
        }
    }
}

// ---------------------------------------------------------------- start screen
@OptIn(ExperimentalLayoutApi::class)
@Composable
private fun StartSheet(model: AppModel) {
    val total = model.selectedTotal()
    Column(Modifier.sheet().padding(start = Space.l, end = Space.l, top = Space.l, bottom = Space.m)) {
        Row(Modifier.fillMaxWidth(), verticalAlignment = Alignment.Bottom) {
            Text("Novo jogo", color = TextC, fontSize = Type.heading, fontWeight = FontWeight.Bold, modifier = Modifier.weight(1f))
            Text(if (total == 1) "1 lugar" else "$total lugares", color = Muted, fontSize = Type.note)
        }
        Spacer(Modifier.height(Space.m))
        Segments(Quiz.entries.map { it.label to null }, model.quiz.ordinal) { model.pickQuiz(Quiz.entries[it]) }
        Spacer(Modifier.height(Space.s))
        // how many places: each level adds to the one before
        Segments(LEVELS.mapIndexed { i, l -> l.name to "${model.countAt(i)}" }, model.level) { model.pickLevel(it) }
        Text(LEVELS[model.level].about, color = Muted, fontSize = Type.caption, modifier = Modifier.padding(start = Space.xs, top = 6.dp, bottom = Space.m))
        FlowRow(horizontalArrangement = Arrangement.spacedBy(Space.s), verticalArrangement = Arrangement.spacedBy(Space.s)) {
            Pill("Todas", model.allRegions) { model.pickAllRegions() }
            for ((r, name) in REGIONS) {
                val count = model.countOf(r)
                Pill(name.replace("América do ", "Am. "), !model.allRegions && r in model.selected, count > 0 || (!model.allRegions && r in model.selected)) { model.toggleRegion(r) }
            }
        }
        Spacer(Modifier.height(Space.l))
        Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
            val enabled = total > 0
            ActionButton("Treino", primary = false, modifier = Modifier.weight(1f), enabled = enabled, height = Sizes.buttonBig,
                icon = { Ico(20.dp, TextC) { s -> book(s) } }) { model.start(true) }
            ActionButton("INICIAR", primary = true, modifier = Modifier.weight(1.35f), enabled = enabled, height = Sizes.buttonBig,
                icon = { Ico(16.dp, OnGold, fill = true) { s -> play(s) } }) { model.start(false) }
        }
    }
}

/** one choice out of a few, side by side */
@Composable
private fun Segments(items: List<Pair<String, String?>>, selected: Int, onPick: (Int) -> Unit) {
    Row(Modifier.fillMaxWidth().clip(ButtonShape).background(Surface).padding(3.dp).selectableGroup(), horizontalArrangement = Arrangement.spacedBy(3.dp)) {
        for ((i, item) in items.withIndex()) {
            val on = selected == i
            Column(
                Modifier.weight(1f).heightIn(min = Sizes.button).clip(ButtonShape).background(if (on) Gold else Color.Transparent)
                    .selectable(selected = on, role = Role.RadioButton) { onPick(i) }.padding(vertical = 5.dp),
                horizontalAlignment = Alignment.CenterHorizontally, verticalArrangement = Arrangement.Center,
            ) {
                Text(item.first, color = if (on) OnGold else TextC, fontSize = Type.label, fontWeight = FontWeight.SemiBold, maxLines = 1)
                item.second?.let { Text(it, color = if (on) OnGold else Muted, fontSize = Type.caption, maxLines = 1) }
            }
        }
    }
}

/** a small choice that is on or off */
@Composable
private fun Pill(name: String, on: Boolean, enabled: Boolean = true, onClick: () -> Unit) {
    Box(
        Modifier.height(Sizes.touch).clip(CircleShape).background(if (on) Gold else Surface2)
            .toggleable(value = on, enabled = enabled, role = Role.Checkbox) { onClick() }.padding(horizontal = 14.dp),
        contentAlignment = Alignment.Center,
    ) { Text(name, color = if (on) OnGold else if (enabled) TextC else Muted.copy(alpha = .6f), fontSize = Type.note, fontWeight = FontWeight.Medium, maxLines = 1) }
}

/** width of an old map's stop on the History ruler */
internal val STOP_W = 72.dp

/** an old map on the History ruler: a tall tick and its year */
@Composable
internal fun StopTick(y: Int, modifier: Modifier, fits: (labelWidth: Float) -> Boolean) {
    var label by remember { mutableFloatStateOf(0f) }
    Box(modifier.width(STOP_W).height(44.dp)) {
        Box(Modifier.align(Alignment.TopCenter).padding(top = 4.dp).width(2.dp).height(18.dp).background(Muted))
        Text(
            yearLabel(y), color = Muted, fontSize = Type.micro, softWrap = false, maxLines = 1,
            modifier = Modifier.align(Alignment.TopCenter).padding(top = 24.dp).width(STOP_W).drawWithContent { if (fits(label)) drawContent() },
            textAlign = TextAlign.Center, onTextLayout = { label = it.getLineRight(0) - it.getLineLeft(0) },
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
internal fun Tick(y: Int, step: Int, modifier: Modifier, fits: (labelWidth: Float) -> Boolean) {
    var label by remember { mutableFloatStateOf(0f) }
    Box(modifier.width(16.dp).height(44.dp)) {
        // one tick per stop: a year, or 10 or 100 years where the ruler goes in bigger steps (a label every 5 stops, a tall tick every 10)
        val big = y % (10 * step) == 0; val mid = y % (5 * step) == 0
        Box(
            Modifier.align(Alignment.TopCenter).padding(top = 4.dp).width(if (big) 2.dp else 1.dp)
                .height(if (big) 18.dp else if (mid) 14.dp else 9.dp)
                .background(if (big) Muted else if (mid) Muted else Line2)
        )
        if (mid) Text(
            yearLabel(y), color = Muted, fontSize = Type.caption, softWrap = false, maxLines = 1,
            // the tick is 16 dp wide: without "required" the year was cut to 3 digits
            modifier = Modifier.align(Alignment.TopCenter).padding(top = 24.dp).requiredWidth(72.dp).drawWithContent { if (fits(label)) drawContent() },
            textAlign = TextAlign.Center, onTextLayout = { label = it.getLineRight(0) - it.getLineLeft(0) },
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
            Modifier.height(46.dp).raised(CircleShape).padding(horizontal = 16.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            Box(Modifier.size(8.dp).clip(CircleShape).background(Gold))
            Spacer(Modifier.width(12.dp))
            Text("${model.found.size}", color = TextC, fontWeight = FontWeight.SemiBold, fontSize = Type.row)
            Text(" / ${model.selectedTotal()}", color = Muted, fontWeight = FontWeight.Medium, fontSize = Type.row)
            if (model.practice) {
                Text("  · treino", color = Muted, fontSize = Type.note)
            } else {
                Spacer(Modifier.width(12.dp))
                Box(Modifier.width(1.dp).height(22.dp).background(Line))
                Spacer(Modifier.width(12.dp))
                Ico(18.dp, Muted) { s -> timer(s) }
                Spacer(Modifier.width(8.dp))
                Text(fmt(now), color = TextC, fontWeight = FontWeight.SemiBold, fontSize = Type.row)
            }
        }
        Spacer(Modifier.weight(1f))
        extra()
        // clue games have "Resposta" on the clue instead of showing every name
        if (model.practice && model.quiz == Quiz.NAMES) {
            Box(
                Modifier.size(46.dp).raised(CircleShape, if (model.revealed) Surface2 else Solid)
                    .clickable(role = Role.Button) { model.toggleReveal() }.semantics { contentDescription = if (model.revealed) "Esconder os países" else "Mostrar os países" },
                contentAlignment = Alignment.Center,
            ) { if (model.revealed) Ico(22.dp, Gold) { s -> eyeOpen(s) } else Ico(22.dp, Ink) { s -> eyeClosed(s) } }
            Spacer(Modifier.width(10.dp))
        }
        Box(
            Modifier.size(46.dp).raised(CircleShape).clickable(role = Role.Button) { model.requestQuit() }.semantics { contentDescription = "Encerrar a partida" },
            contentAlignment = Alignment.Center,
        ) { Ico(20.dp, Ink) { s -> close(s) } }
    }
}

@Composable
private fun SearchArea(model: AppModel, host: GlobeHost) {
    var text by remember { mutableStateOf("") }
    val focus = remember { FocusRequester() }
    val t = model.toast
    LaunchedEffect(t?.id) { if (t != null) { delay(2200); if (model.toast === t) model.toast = null } }
    // what was typed for one clue does not stay for the next
    LaunchedEffect(model.target) { text = "" }
    LaunchedEffect(model.revealed) { if (!model.revealed) try { focus.requestFocus() } catch (_: Exception) {} }

    fun submit() {
        model.submit(text)?.let { host.flyTo(it.lon, it.lat, host.cam.zoom) }
        val kind = model.toast?.kind
        if (kind == ToastKind.OK || kind == ToastKind.WARN) text = ""
    }

    Column(Modifier.fillMaxWidth().imePadding().navigationBarsPadding().padding(start = 16.dp, end = 16.dp, bottom = 16.dp), horizontalAlignment = Alignment.CenterHorizontally) {
        if (t != null) {
            val mark = when (t.kind) { ToastKind.OK -> Ok; ToastKind.WARN -> Warn; ToastKind.ERR -> Err }
            Row(
                Modifier.padding(bottom = 10.dp).raised(ButtonShape).padding(horizontal = 14.dp, vertical = 10.dp).semantics { liveRegion = LiveRegionMode.Polite },
                verticalAlignment = Alignment.CenterVertically,
            ) {
                Box(Modifier.size(10.dp).clip(CircleShape).background(mark))
                Spacer(Modifier.width(Space.s))
                Text(t.text, color = TextC, fontSize = Type.note, fontWeight = FontWeight.Medium, textAlign = TextAlign.Center)
            }
        }
        if (model.quiz != Quiz.NAMES && !model.revealed) ClueCard(model, host)
        val border = when (t?.kind) { ToastKind.OK -> Ok; ToastKind.WARN -> Warn; ToastKind.ERR -> Err; null -> Color.Transparent }
        Row(
            Modifier.fillMaxWidth().height(60.dp).raised(CircleShape).then(if (t != null) Modifier.border(1.5.dp, border, CircleShape) else Modifier).padding(start = 18.dp, end = 8.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            Ico(20.dp, Muted) { s -> search(s) }
            Spacer(Modifier.width(10.dp))
            Box(Modifier.weight(1f), contentAlignment = Alignment.CenterStart) {
                if (text.isEmpty()) Text(when { model.revealed -> "Toque no olho para recomeçar"; model.finished -> "Você achou todos"; model.quiz == Quiz.NAMES -> "Digite um país…"; else -> "Digite ou toque no mapa" }, color = Muted, fontSize = Type.heading)
                BasicTextField(
                    value = text,
                    onValueChange = { text = it },
                    enabled = !model.revealed && !model.finished,
                    singleLine = true,
                    textStyle = TextStyle(color = TextC, fontSize = Type.heading, fontWeight = FontWeight.Medium),
                    cursorBrush = SolidColor(Gold),
                    keyboardOptions = KeyboardOptions(capitalization = KeyboardCapitalization.Words, autoCorrectEnabled = false, imeAction = ImeAction.Go),
                    keyboardActions = KeyboardActions(onGo = { submit() }, onDone = { submit() }),
                    modifier = Modifier.fillMaxWidth().focusRequester(focus),
                )
            }
            Box(Modifier.size(44.dp).clip(CircleShape).background(Gold).clickable { submit() }.semantics { contentDescription = "Enviar" }, contentAlignment = Alignment.Center) {
                Ico(20.dp, OnGold) { s -> arrow(s) }
            }
        }
    }
}

@Composable
private fun DialogOverlay(model: AppModel, d: DialogKind) {
    Modal(Alignment.Center, modifier = Modifier.padding(Space.xl)) {
        Column(Modifier.fillMaxWidth().padding(start = 20.dp, end = 20.dp, top = 24.dp, bottom = 18.dp), horizontalAlignment = Alignment.CenterHorizontally) {
            when (d) {
                DialogKind.ConfirmQuit -> {
                    Text("Encerrar partida?", color = TextC, fontSize = Type.title, fontWeight = FontWeight.Bold)
                    Spacer(Modifier.height(8.dp))
                    Text("Você encontrou ${model.found.size} de ${model.selectedTotal()}. O progresso desta partida será apagado.", color = Muted, fontSize = Type.body, textAlign = TextAlign.Center)
                    Spacer(Modifier.height(20.dp))
                    DialogButtons("Continuar", { model.dialog = null }, "Encerrar") { model.dialog = null; model.endGame() }
                }
                is DialogKind.Finished -> {
                    Text("Você encontrou todos!", color = TextC, fontSize = Type.title, fontWeight = FontWeight.Bold)
                    Spacer(Modifier.height(8.dp))
                    Text("${d.total} países e territórios", color = Muted, fontSize = Type.body)
                    d.timeMs?.let { Text(fmt(it), color = Gold, fontSize = Type.timer, fontWeight = FontWeight.Bold, modifier = Modifier.padding(vertical = 6.dp)) }
                    Spacer(Modifier.height(16.dp))
                    DialogButtons("Ver o globo", { model.dialog = null }, "Jogar de novo") { model.dialog = null; model.endGame() }
                }
            }
        }
    }
}

@Composable
internal fun DialogButtons(a: String, onA: () -> Unit, b: String, onB: () -> Unit) {
    Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
        ActionButton(a, primary = false, modifier = Modifier.weight(1f), onClick = onA)
        ActionButton(b, primary = true, modifier = Modifier.weight(1f), onClick = onB)
    }
}

private fun fmt(ms: Long): String {
    val s = ms / 1000; val h = s / 3600; val m = (s % 3600) / 60; val x = s % 60
    return if (h > 0) "%d:%02d:%02d".format(h, m, x) else "%02d:%02d".format(m, x)
}

// ---------------------------------------------------------------- tiny icons (drawn, no icon library)
@Composable
internal fun Ico(size: Dp, color: Color, fill: Boolean = false, draw: DrawScope.(Float) -> Path) {
    Canvas(Modifier.size(size)) {
        val s = this.size.width / 24f
        val p = draw(s)
        if (fill) drawPath(p, color) else drawPath(p, color, style = Stroke(width = 2f * s, cap = StrokeCap.Round, join = StrokeJoin.Round))
    }
}

internal fun pathOf(s: Float, block: Path.(Float) -> Unit) = Path().apply { block(s) }
internal fun Path.m(x: Float, y: Float, s: Float) = moveTo(x * s, y * s)
internal fun Path.l(x: Float, y: Float, s: Float) = lineTo(x * s, y * s)
internal fun Path.circle(cx: Float, cy: Float, r: Float, s: Float) =
    addOval(androidx.compose.ui.geometry.Rect(Offset((cx - r) * s, (cy - r) * s), androidx.compose.ui.geometry.Size(2 * r * s, 2 * r * s)))

internal fun check(s: Float) = pathOf(s) { m(4.5f, 12.5f, it); l(9.5f, 17.5f, it); l(19.5f, 7f, it) }
internal fun close(s: Float) = pathOf(s) { m(6f, 6f, it); l(18f, 18f, it); m(18f, 6f, it); l(6f, 18f, it) }
internal fun play(s: Float) = pathOf(s) { m(5f, 3f, it); l(21f, 12f, it); l(5f, 21f, it); close() }
private fun arrow(s: Float) = pathOf(s) { m(5f, 12f, it); l(19f, 12f, it); m(13f, 6f, it); l(19f, 12f, it); l(13f, 18f, it) }
internal fun chevron(s: Float, right: Boolean) = pathOf(s) { if (right) { m(9f, 5f, it); l(16f, 12f, it); l(9f, 19f, it) } else { m(15f, 5f, it); l(8f, 12f, it); l(15f, 19f, it) } }
private fun chevron2(s: Float, right: Boolean) = pathOf(s) {
    if (right) { m(5f, 5f, it); l(12f, 12f, it); l(5f, 19f, it); m(12f, 5f, it); l(19f, 12f, it); l(12f, 19f, it) }
    else { m(19f, 5f, it); l(12f, 12f, it); l(19f, 19f, it); m(12f, 5f, it); l(5f, 12f, it); l(12f, 19f, it) }
}
internal fun layers(s: Float) = pathOf(s) {
    m(12f, 3.5f, it); l(21f, 8.5f, it); l(12f, 13.5f, it); l(3f, 8.5f, it); close()
    m(3f, 12.5f, it); l(12f, 17.5f, it); l(21f, 12.5f, it)
    m(3f, 16.5f, it); l(12f, 21.5f, it); l(21f, 16.5f, it)
}
/** painter's palette: the classification (colour the territories by category) */
internal fun palette(s: Float) = pathOf(s) {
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
internal fun bubble(s: Float) = pathOf(s) {
    m(5f, 4f, it); l(19f, 4f, it); quadraticBezierTo(21f * it, 4f * it, 21f * it, 6f * it); l(21f, 15f, it)
    quadraticBezierTo(21f * it, 17f * it, 19f * it, 17f * it); l(10f, 17f, it); l(6f, 21f, it); l(6f, 17f, it); l(5f, 17f, it)
    quadraticBezierTo(3f * it, 17f * it, 3f * it, 15f * it); l(3f, 6f, it); quadraticBezierTo(3f * it, 4f * it, 5f * it, 4f * it); close()
    m(12f, 7.5f, it); l(12f, 11.5f, it); m(12f, 14f, it); l(12f, 14.1f, it)
}
internal fun search(s: Float) = pathOf(s) { circle(10.5f, 10.5f, 6.5f, it); m(15.5f, 15.5f, it); l(21f, 21f, it) }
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
