#!/usr/bin/env python3
"""assets/capitals.json: capital (in Portuguese) of each place of the game, for the "Capitais" mode.

Two sources have to agree: Wikidata (P36, pt-br label) and world-countries 5.1.0 ("capital"). Where they do not,
FIXED decides; a place left out of the file does not come in that mode (none, disputed or several islands).
Capitals that just repeat the name of the place (Singapura, Cidade do México) are left out too.

Run: python3 tools/gen-capitals.py
"""
import collections, json, pathlib, re, unicodedata, urllib.parse, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "android/app/src/main/assets"
QUERY = """SELECT ?iso3 ?cap ?pt ?en WHERE {
  ?c wdt:P298 ?iso3 ; wdt:P36 ?cap .
  OPTIONAL { ?cap rdfs:label ?pt FILTER(LANG(?pt)="pt-br") }
  OPTIONAL { ?cap rdfs:label ?pt FILTER(LANG(?pt)="pt") }
  OPTIONAL { ?cap rdfs:label ?en FILTER(LANG(?en)="en") }
}"""
# checked one by one on Wikipedia (16/dez/2026); None = not asked in this mode
FIXED = {
    "ATG": "Saint John's", "BEL": "Bruxelas", "BOL": "Sucre / La Paz", "GGY": "Saint Peter Port",
    "GNQ": "Ciudad de la Paz",  # decree of January 2026 (before: Malabo)
    "LKA": "Colombo / Sri Jayawardenepura Kotte", "MNP": "Saipan", "MSR": "Brades", "MYT": "Mamoudzou",
    "NGA": "Abuja", "NOR": "Oslo", "PSE": "Ramallah", "SJM": "Longyearbyen", "SWZ": "Mbabane / Lobamba",
    "UNK": "Pristina", "YEM": "Sana / Áden", "ZAF": "Pretória / Cidade do Cabo / Bloemfontein",
    "DJI": None,  # "Djibuti" repeats the name
    "BES": None, "ESH": None, "HKG": None, "IOT": None, "MAC": None, "TKL": None,
}

def norm(s):
    return re.sub("[^a-z]", "", unicodedata.normalize("NFD", s).encode("ascii", "ignore").decode().lower())

def get(url, accept="application/json"):
    req = urllib.request.Request(url, headers={"User-Agent": "PaisesDoMundo-data/1.0", "Accept": accept})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)

wd = collections.defaultdict(dict)
url = "https://query.wikidata.org/sparql?" + urllib.parse.urlencode({"query": QUERY})
for r in get(url, "application/sparql-results+json")["results"]["bindings"]:
    wd[r["iso3"]["value"]][r["cap"]["value"]] = (r.get("pt", {}).get("value"), r.get("en", {}).get("value", ""))
wc = {c["cca3"]: c.get("capital") or [] for c in get("https://unpkg.com/world-countries@5.1.0/countries.json")}

out, left = {}, []
for e in json.load(open(ASSETS / "entities.json", encoding="utf-8")):
    i, name = e["id"], e["n"]
    if i in FIXED:
        cap = FIXED[i]
    else:
        a, b = list(wd.get(i, {}).values()), wc.get(i, [])
        agree = len(a) == 1 and len(b) == 1 and a[0][0] and norm(b[0]) in (norm(a[0][0]), norm(a[0][1]))
        cap = a[0][0] if agree else None
        if not agree and (a or b):
            left.append((i, name, a, b))
    if cap and norm(cap) not in [norm(p + name) for p in ("", "Cidade do ", "Cidade da ", "Cidade de ")]:
        out[i] = cap

(ASSETS / "capitals.json").write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":"), sort_keys=True), encoding="utf-8")
print(len(out), "capitals")
for row in left:
    print("sources disagree, left out:", row)
