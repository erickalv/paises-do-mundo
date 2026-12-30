package br.erick.paises

import android.app.Activity
import android.app.ActivityManager
import android.app.ApplicationExitInfo
import android.content.ClipData
import android.content.ClipboardManager
import android.content.ContentValues
import android.content.Context
import android.content.Intent
import android.content.SharedPreferences
import android.graphics.Bitmap
import android.net.Uri
import android.os.Build
import android.util.Base64
import android.os.Environment
import android.os.Handler
import android.os.Looper
import android.provider.MediaStore
import android.widget.Toast
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import org.json.JSONObject
import java.io.ByteArrayOutputStream
import java.io.File
import java.io.PrintWriter
import java.io.StringWriter
import java.net.HttpURLConnection
import java.net.URL
import java.net.URLEncoder
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

/** what the Reportar sheet shows: the print taken when the button was pressed and the state of the app at that moment */
class ReportDraft(val shot: Bitmap?, val context: String)

/** a crash or a freeze found when the app opens again */
class ProblemReport(val kind: String, val title: String, val body: String)

/**
 * Reports go to the GitHub repo as a pre-filled "new issue" page opened in the browser:
 * no token lives in the app, Erick sends it from his own GitHub account.
 * The print is saved in the phone's gallery to be attached on that page.
 */
class Reporter(private val act: Activity, private val prefs: SharedPreferences) {
    var draft by mutableStateOf<ReportDraft?>(null)
    var problem by mutableStateOf<ProblemReport?>(null)
    var busy by mutableStateOf(false)
    private val main = Handler(Looper.getMainLooper())

    companion object {
        const val REPO = "https://github.com/erickalv/paises-do-mundo"
        /** Cloudflare worker that creates the issue (tools/report-worker.js); empty = browser only */
        const val WORKER = "https://paises-reportar.erickhalves004.workers.dev/"
        private const val CRASH_FILE = "crash.json"

        /** state of the app, read when the app crashes (any thread) */
        @Volatile var liveState: () -> String = { "" }

        /** Java/Kotlin crashes: written to a file, offered on the next start */
        private var installed = false

        fun installCrashHandler(ctx: Context) {
            if (installed) return
            installed = true
            val file = File(ctx.filesDir, CRASH_FILE)
            val prev = Thread.getDefaultUncaughtExceptionHandler()
            Thread.setDefaultUncaughtExceptionHandler { t, e ->
                try {
                    val sw = StringWriter(); e.printStackTrace(PrintWriter(sw))
                    val st = try { liveState() } catch (_: Throwable) { "" }
                    JSONObject().put("time", System.currentTimeMillis()).put("thread", t.name)
                        .put("title", "${e.javaClass.simpleName}: ${e.message ?: ""}")
                        .put("state", st).put("stack", sw.toString().take(12000))
                        .let { file.writeText(it.toString()) }
                } catch (_: Throwable) {}
                prev?.uncaughtException(t, e)
            }
        }

        fun device(ctx: Context): String {
            val v = try { ctx.packageManager.getPackageInfo(ctx.packageName, 0).versionName } catch (_: Exception) { "?" }
            return "App $v · Android ${Build.VERSION.RELEASE} (SDK ${Build.VERSION.SDK_INT}) · ${Build.MANUFACTURER} ${Build.MODEL}"
        }
    }

    /** last state saved to disk, for freezes (the process is gone when they are found) */
    fun saveState(s: String) { prefs.edit().putString("lastState", s).apply() }

    // ---------------------------------------------------------------- problems from the last run
    fun checkProblems() {
        // always read the exit history so the same freeze is never offered twice
        val exit: ProblemReport? = if (Build.VERSION.SDK_INT >= 30) (try { exitReason() } catch (_: Throwable) { null }) else null
        val f = File(act.filesDir, CRASH_FILE)
        if (f.exists()) {
            try {
                val j = JSONObject(f.readText())
                val time = SimpleDateFormat("dd/MM/yyyy HH:mm", Locale.US).format(Date(j.optLong("time")))
                problem = ProblemReport(
                    "O app fechou por um erro", "Travamento: " + j.optString("title").take(90),
                    "O app fechou sozinho em $time (thread ${j.optString("thread")}).\n\n### O que eu estava fazendo\n{{FAZENDO}}\n\n" +
                        "### Situação\n${j.optString("state")}\n\n### Erro\n```\n${j.optString("stack")}\n```\n",
                )
            } catch (_: Exception) {}
            f.delete()
            return
        }
        problem = exit
    }

    @androidx.annotation.RequiresApi(30)
    private fun exitReason(): ProblemReport? {
        val am = act.getSystemService(ActivityManager::class.java) ?: return null
        val list = am.getHistoricalProcessExitReasons(null, 0, 5)
        val newest = list.maxOfOrNull { it.timestamp } ?: return null
        val seen = prefs.getLong("lastExit", 0L)
        prefs.edit().putLong("lastExit", newest).apply()
        if (seen == 0L) return null // first run with reports: older history is not news
        val r = list.firstOrNull {
            it.timestamp > seen && (it.reason == ApplicationExitInfo.REASON_ANR || it.reason == ApplicationExitInfo.REASON_CRASH_NATIVE)
        } ?: return null
        val anr = r.reason == ApplicationExitInfo.REASON_ANR
        val time = SimpleDateFormat("dd/MM/yyyy HH:mm", Locale.US).format(Date(r.timestamp))
        val trace = if (anr) try { r.traceInputStream?.bufferedReader()?.use { mainThread(it.readText()) } } catch (_: Exception) { null } else null
        val desc = r.description ?: ""
        return ProblemReport(
            if (anr) "O app travou da última vez" else "O app fechou por um erro",
            (if (anr) "Travou (sem resposta): " else "Erro nativo: ") + desc.take(80),
            "${if (anr) "O app parou de responder" else "O app fechou (erro nativo, provavelmente gráfico)"} em $time.\n" +
                "Descrição do sistema: $desc\nMemória: PSS ${r.pss / 1024} MB, RSS ${r.rss / 1024} MB\n\n" +
                "### O que eu estava fazendo\n{{FAZENDO}}\n\n### Última situação salva\n${prefs.getString("lastState", "") ?: ""}\n" +
                (trace?.let { "\n### Thread principal\n```\n$it\n```\n" } ?: ""),
        )
    }

    /** the "main" thread block of an ANR dump */
    private fun mainThread(dump: String): String {
        val i = dump.indexOf("\"main\"")
        if (i < 0) return dump.take(4000)
        val end = dump.indexOf("\n\n", i).let { if (it < 0) dump.length else it }
        return dump.substring(i, end).take(6000)
    }

    fun sendProblem(p: ProblemReport, comment: String) {
        problem = null
        val body = "${device(act)}\n\n${p.body}"
        val said = comment.trim()
        busy = true
        Thread {
            val url = post(p.title, body.replace("{{FAZENDO}}", said.ifEmpty { "(não informado)" }), "travamento", null)
            main.post {
                busy = false
                if (url != null) sent(url) else openIssue(p.title, body.replace("{{FAZENDO}}", said), "travamento")
            }
        }.start()
    }

    private fun sent(url: String) {
        Toast.makeText(act, "Enviado ✓ (issue #${url.substringAfterLast('/')})", Toast.LENGTH_LONG).show()
    }

    /** sends straight to the Cloudflare worker, which holds the GitHub token; returns the new issue's link, or null if it failed */
    private fun post(title: String, body: String, label: String, image: Bitmap?): String? {
        if (WORKER.isEmpty()) return null
        return try {
            val json = JSONObject().put("title", title).put("body", body).put("label", label)
            if (image != null) {
                val bos = ByteArrayOutputStream()
                image.compress(Bitmap.CompressFormat.JPEG, 85, bos)
                json.put("image", Base64.encodeToString(bos.toByteArray(), Base64.NO_WRAP)).put("imageType", "jpg")
            }
            val c = URL(WORKER).openConnection() as HttpURLConnection
            try {
                c.requestMethod = "POST"
                c.doOutput = true
                c.connectTimeout = 15000
                c.readTimeout = 45000
                c.setRequestProperty("Content-Type", "application/json")
                c.setRequestProperty("x-app", "paises-do-mundo-app")
                c.outputStream.use { it.write(json.toString().toByteArray(Charsets.UTF_8)) }
                if (c.responseCode != 200) null
                else JSONObject(c.inputStream.bufferedReader().use { it.readText() }).optString("url").ifEmpty { null }
            } finally { c.disconnect() }
        } catch (_: Exception) { null }
    }

    // ---------------------------------------------------------------- Reportar button
    fun start(host: GlobeHost, context: String) {
        if (busy) return
        busy = true
        host.capture(act.window) { bmp -> busy = false; draft = ReportDraft(bmp, context) }
    }

    fun send(d: ReportDraft, comment: String) {
        draft = null
        busy = true
        val title = comment.lineSequence().firstOrNull { it.isNotBlank() }?.trim()?.take(70)?.let { "Reporte: $it" } ?: "Reporte do app"
        val said = comment.trim().ifEmpty { "(sem comentário)" }
        Thread {
            val url = post(title, "### Comentário\n$said\n\n### Print\n{{PRINT}}\n\n### Situação\n${d.context}\n", "reporte", d.shot)
            if (url != null) { main.post { busy = false; sent(url) }; return@Thread }
            // no connection or the worker failed: the old way, through the browser
            val path = d.shot?.let { saveShot(it) }
            val shot = when {
                path != null -> "_O print foi salvo no celular em `$path`. Anexe aqui (arraste ou toque em \"Paste, drop, or click to add files\")._"
                d.shot != null -> "_Não deu para salvar o print._"
                else -> "_Sem print._"
            }
            val body = "### Comentário\n$said\n\n### Print\n$shot\n\n### Situação\n${d.context}\n"
            main.post { busy = false; openIssue(title, body, "reporte") }
        }.start()
    }

    private fun saveShot(b: Bitmap): String? {
        val name = "reporte-" + SimpleDateFormat("yyyyMMdd-HHmmss", Locale.US).format(Date()) + ".png"
        return try {
            if (Build.VERSION.SDK_INT >= 29) {
                val cv = ContentValues().apply {
                    put(MediaStore.Images.Media.DISPLAY_NAME, name)
                    put(MediaStore.Images.Media.MIME_TYPE, "image/png")
                    put(MediaStore.Images.Media.RELATIVE_PATH, Environment.DIRECTORY_PICTURES + "/PaisesDoMundo")
                }
                val uri = act.contentResolver.insert(MediaStore.Images.Media.EXTERNAL_CONTENT_URI, cv) ?: return null
                act.contentResolver.openOutputStream(uri)?.use { b.compress(Bitmap.CompressFormat.PNG, 100, it) } ?: return null
                "Imagens/PaisesDoMundo/$name"
            } else {
                val dir = act.getExternalFilesDir(Environment.DIRECTORY_PICTURES) ?: return null
                val f = File(dir, name)
                f.outputStream().use { b.compress(Bitmap.CompressFormat.PNG, 100, it) }
                f.absolutePath
            }
        } catch (_: Exception) { null }
    }

    /** opens github.com's "new issue" page filled in; the whole text also goes to the clipboard in case the link had to be cut */
    private fun openIssue(title: String, body: String, label: String) {
        try {
            val cb = act.getSystemService(ClipboardManager::class.java)
            cb?.setPrimaryClip(ClipData.newPlainText("Reporte", body))
        } catch (_: Exception) {}
        fun enc(s: String) = URLEncoder.encode(s, "UTF-8").replace("+", "%20")
        fun url(b: String) = "$REPO/issues/new?labels=$label&title=${enc(title)}&body=${enc(b)}"
        var b = body
        if (url(b).length > 7000) {
            val note = "\n\n…_(texto cortado: o texto completo foi copiado, cole aqui embaixo)_\n"
            while (b.isNotEmpty() && url(b + note).length > 7000) b = b.take((b.length * 0.9).toInt())
            b += note
        }
        try {
            act.startActivity(Intent(Intent.ACTION_VIEW, Uri.parse(url(b))))
        } catch (_: Exception) {
            Toast.makeText(act, "Não achei um navegador. O texto foi copiado.", Toast.LENGTH_LONG).show()
        }
    }
}

/** the state of the app in a few lines of Markdown, for reports */
fun reportContext(model: AppModel, host: GlobeHost, ctx: Context): String = buildString {
    appendLine("- ${Reporter.device(ctx)}")
    val tela = when (model.mode) { Mode.START -> if (model.historyPending) "História (carregando)" else "Jogar (início)"; Mode.GAME -> "Jogar (partida)"; Mode.HISTORY -> "História" }
    appendLine("- Tela: $tela")
    if (model.mode == Mode.HISTORY) {
        val y = model.year
        val info = model.data.yearInfo(y)
        val base = if (info.snap >= 0) " · mapa-base ${model.data.snapYears.getOrNull(info.snap)}" else " · unidades modernas"
        appendLine("- Ano: ${if (y < 0) "${-y} a.C." else "$y"}$base")
        model.info?.let { i ->
            appendLine("- Rótulo aberto: ${i.name}${i.sub?.let { " — $it" } ?: ""}")
            i.info?.forEach { (k, v) -> appendLine("  - $k: $v") }
        }
        val picks = model.picked().map { it.second }
        if (picks.isNotEmpty()) appendLine("- Tocado: " + picks.joinToString("; ") { p -> p.name + (p.owner?.let { " (pertence a $it)" } ?: "") })
        val on = buildList {
            add("tema ${ui.name}")
            if (model.showCities) add("cidades")
            if (model.showEvents) add("eventos")
            if (model.showPlaces) add("lugares")
            add("detalhe ${EVENT_DETAIL_NAMES[model.eventDetail]}")
            add(if (model.histLabels) "rótulos ligados" else "rótulos desligados")
        }
        appendLine("- Camadas: ${on.joinToString(", ")}")
        if (model.filters.isNotEmpty()) appendLine("- Classificações: ${model.filters.joinToString(", ") { it.group + " › " + it.label }}")
    } else {
        appendLine("- Regiões: ${model.selected.sorted().joinToString(", ")}")
        if (model.mode == Mode.GAME) appendLine("- Partida: ${model.found.size}/${model.selectedTotal()}${if (model.practice) " · treino" else ""}${if (model.revealed) " · revelado" else ""}")
    }
    val c = host.cam
    appendLine("- Câmera: lon %.2f, lat %.2f, zoom %.2f".format(Locale.US, c.lon0, c.lat0, c.zoom))
    appendLine("- Desenho: ${host.renderer.frameStats()}")
    val rt = Runtime.getRuntime()
    appendLine("- Memória Java: ${(rt.totalMemory() - rt.freeMemory()) shr 20} de ${rt.maxMemory() shr 20} MB")
}
