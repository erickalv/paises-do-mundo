// Cloudflare Worker that receives the app's "Reportar" and creates the GitHub issue.
// The GitHub token stays here (secret GITHUB_TOKEN), never in the APK.
// The print is committed to the "reportes" branch and shown in the issue.
// Deploy: Cloudflare dashboard > Workers > Create > paste this file > Deploy;
// then Settings > Variables and Secrets > add secret GITHUB_TOKEN (fine-grained, this repo only: Issues + Contents read/write).

const REPO = "erickalv/paises-do-mundo";
const APP_KEY = "paises-do-mundo-app"; // not a secret: only keeps casual traffic out

export default {
  async fetch(req, env) {
    if (req.method !== "POST") return new Response("Reportar do Países do Mundo: ok");
    if (req.headers.get("x-app") !== APP_KEY) return new Response("forbidden", { status: 403 });
    if (+(req.headers.get("content-length") || 0) > 8_000_000) return new Response("too large", { status: 413 });

    let j;
    try { j = await req.json(); } catch { return new Response("bad json", { status: 400 }); }
    const title = String(j.title || "Reporte do app").slice(0, 200);
    let body = String(j.body || "").slice(0, 60000);
    const label = j.label === "travamento" ? "travamento" : "reporte";

    const gh = (path, init) => fetch(`https://api.github.com/repos/${REPO}${path}`, {
      ...init,
      headers: {
        authorization: `Bearer ${env.GITHUB_TOKEN}`,
        accept: "application/vnd.github+json",
        "content-type": "application/json",
        "user-agent": "paises-reportar",
      },
    });

    let print = "_Sem print._";
    if (typeof j.image === "string" && j.image.length > 0) {
      const ext = j.imageType === "png" ? "png" : "jpg";
      const name = `reportes/${new Date().toISOString().replace(/[:.]/g, "-")}-${crypto.randomUUID().slice(0, 6)}.${ext}`;
      const r = await gh(`/contents/${name}`, {
        method: "PUT",
        body: JSON.stringify({ message: "Print de reporte", content: j.image, branch: "reportes" }),
      });
      print = r.ok
        ? `![print](https://raw.githubusercontent.com/${REPO}/reportes/${name})`
        : `_Falha ao subir o print (${r.status})._`;
    }
    body = body.includes("{{PRINT}}") ? body.replace("{{PRINT}}", print) : body;

    const r = await gh("/issues", { method: "POST", body: JSON.stringify({ title, body, labels: [label] }) });
    const t = await r.json().catch(() => ({}));
    return Response.json(r.ok ? { url: t.html_url, number: t.number } : { error: t.message || `GitHub ${r.status}` }, { status: r.ok ? 200 : 502 });
  },
};
