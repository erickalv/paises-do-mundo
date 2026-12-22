"""Cards of the app in Portuguese (#59): for events and voyages whose article in events.json / routes.json is in English,
points to the Portuguese article when Wikidata has one (pt-titles.json), and otherwise adds "t", a summary in Portuguese
written from the English article (resumos-pt.json: English title -> text). Run again after regenerating events.json."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "..", "..", "android", "app", "src", "main", "assets")


def load(name):
    path = os.path.join(HERE, name)
    return json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {}


titles, texts = load("pt-titles.json"), load("resumos-pt.json")


def apply(row):
    w = row.get("w", "")
    if not w.startswith("en:"):
        return 0
    en = w[3:]
    if en in titles:
        row["w"] = "pt:" + titles[en]
        row.pop("t", None)
        return 1
    if en in texts:
        row["t"] = texts[en]
        return 1
    return 0


for name in ("events.json", "routes.json"):
    path = os.path.join(ASSETS, name)
    raw = open(path, encoding="utf-8").read()
    data = json.loads(raw)
    rows = data if isinstance(data, list) else data["routes"]
    n = sum(apply(r) for r in rows)
    left = sum(1 for r in rows if r.get("w", "").startswith("en:") and "t" not in r)
    second = raw.split("\n", 2)[1]   # keep the indentation the file has
    out = json.dumps(data, ensure_ascii=False, indent=len(second) - len(second.lstrip()))
    open(path, "w", encoding="utf-8").write(out + ("\n" if raw.endswith("\n") else ""))
    print(name, "changed", n, "still without Portuguese", left)
