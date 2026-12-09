"""Terra sem nome no mapa de 1900 onde a Cliopatria tem um Estado e uma segunda fonte confirma (pedido do Erick, 5/dez:
usar todas as fontes em todos os anos). Roda depois de gen-hbgaps.py, sobre o mapa já com as chaves "HB ".

Uso (na pasta de trabalho, depois de hist_overlay.py 1900 e build-android-assets.mjs SEM as chaves "CL "):
  python3 gen-cliogaps.py <history.json> <cliopatria.geojson> <ohm polys.jsonl>
Regra: num lugar e num ano em que a nossa unidade não tem nome, o Estado P da Cliopatria naquele ano entra só se
- P está na tabela abaixo (nome em português conferido nos nossos próprios dados ou na en.wikipedia), e
- outra fonte põe o mesmo Estado em ao menos 30% da célula: o OpenHistoricalMap no mesmo ano, ou o historical-basemaps no mapa que vale
  naquele ano, no anterior ou no seguinte, ou num mapa antes e noutro depois de y (o mapa pode ter deixado o lugar
  em branco por falta de dado).
Se o nosso mapa já tem naquele ano uma unidade cujo nome começa com o nome em português, o pedaço se junta a ela.
Grava hist-cells-clio.json (formas, ids "kN"), hist-clio.mjs (CLIO_GAPS: chave, unidade de origem, [ano0, ano1, nome, alvo])
e as entradas "cut" das chaves "CL " em hist-overrides.json.
"""
import json, re, sys, os
from shapely.geometry import shape, mapping
from shapely.strtree import STRtree
from shapely.ops import unary_union
from shapely import set_precision
sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
from histjson import load_history

# Cliopatria -> (nome em português, nomes do historical-basemaps, nomes do OHM)
TABLE = {
    "Khanate of Sibir": ("Canato de Sibir", {"Khanate of Sibir"}, set()),
    "Funj Sultanate": ("Sultanato Funje", {"Funj"}, set()),
    "Yenisei Kyrgyz": ("Canato Quirguiz do Ienissei", set(), set()),
    "Mongol Empire": ("Império Mongol", {"Mongol Empire"}, {"Mongol Empire", "Mongol Empire (1219-1231)"}),
    "Yuan Dynasty": ("Dinastia Yuan", {"Great Khanate"}, set()),
    "Northern Yuan": ("Yuan do Norte", {"Mongols", "Great Khanate"}, set()),  # o mapa de 1400 chama a Yuan do Norte de "Great Khanate"
    "Timurid Empire": ("Império Timúrida", {"Timurid Empire", "Timurid Emirates"}, set()),
    "Samanid Empire": ("Império Samânida", set(), set()),
    "Abbasid Caliphate": ("Califado Abássida", set(), {"Abbasid Caliphate"}),
    "Alodia": ("Reino de Alódia", set(), set()),
    "Mali Empire": ("Império do Mali", {"Mali"}, {"Mali"}),
    "Khanate of Khiva": ("Canato de Khiva", {"Khiva Khanate"}, {"Khanate of Khiva"}),
    "Khwarezmid Dynasty": ("Império Corásmio", {"Khwarazmian dynasty"}, {"Khwarazmian Empire"}),
    "Khwarezmid Empire": ("Império Corásmio", {"Khwarazmian dynasty"}, {"Khwarazmian Empire"}),
    "Wadai Empire": ("Sultanato de Wadai", {"Wadai", "Wadai Empire"}, set()),
    "Bornu Empire": ("Império de Kanem-Bornu", {"Kanem-Bornu", "Kanem"}, {"Kanem–Bornu Empire"}),
    "Ilkhanate": ("Ilcanato", {"Ilkhanate"}, {"Il-khanate"}),
    "Great Seljuk Empire": ("Império Seljúcida", {"Seljuk Empire", "Seljuk Caliphate"}, {"Seljuk Empire"}),
    "Ghaznavid Empire": ("Império Gaznévida", {"Ghaznavid Emirate"}, set()),
    "Liao Dynasty": ("Dinastia Liao", {"Liao"}, set()),
    "Songhai Empire": ("Império Songai", {"Songhai"}, {"Songhai Empire"}),
    "Four Oirats": ("Confederação Oirate", {"Oirat Confederation"}, set()),
    "Makuria": ("Reino da Macúria", {"Makkura"}, {"Kingdom of Makuria"}),
    "Makuria Kingdom": ("Reino da Macúria", {"Makkura"}, {"Kingdom of Makuria"}),
    "Great Jin": ("Dinastia Jin", set(), set()),
    "Ifat Sultanate": ("Sultanato de Ifat", {"Ifat"}, set()),
    "Khanate of Bukhara": ("Canato de Bukhara", {"Bokhara Khanate", "Bukara Khanate"}, {"Khanate of Bukhara"}),
    "Sokoto Caliphate": ("Califado de Sokoto", {"Sokoto Caliphate"}, {"Sokoto Caliphate"}),
    "Kimek-Kipchak confederation": ("Confederação Kimek-Kipchak", {"Kimek-Kipchak khaganate"}, set()),
    "Durrani Empire": ("Império Durrani", {"Afghanistan"}, set()),
    "Fatimid Caliphate": ("Califado Fatímida", {"Fatimid Caliphate"}, {"Fatimid Caliphate"}),
    "Takrur": ("Reino de Tekrur", {"Takrur", "Tekrur"}, set()),
    "Safavid Dynasty": ("Pérsia", {"Safavid Empire", "Persia"}, set()),
    "Ethiopian Empire": ("Abissínia", {"Abyssinia", "Ethiopia"}, {"Ethiopian Empire"}),
    "Chagatai Khanate": ("Canato de Chagatai", {"Chagatai Khanate"}, set()),
    "Golden Horde": ("Horda de Ouro", {"Golden Horde", "Khanate of the Golden Horde"}, set()),
    "White Horde": ("Horda Branca", {"White Horde"}, set()),
    "Kazakh Khanate": ("Canatos cazaques", {"Quazaq Khanate"}, set()),
    "Nogai Horde": ("Horda Nogai", {"Nogai Horde"}, set()),
    "Ghana Empire": ("Império do Gana", {"Ghana"}, set()),
    "Khanate of Kokand": ("Canato de Kokand", set(), set()),
    "Mughal Empire": ("Império Mogol", {"Mughal Empire"}, set()),
    "Adal Sultanate": ("Sultanato de Adal", {"Adal"}, set()),
}
# Estados de datas conferidas na en.wikipedia em que a Cliopatria basta dentro dessas datas, mesmo com o
# historical-basemaps desenhando outra coisa no lugar (ex.: põe o Império Otomano em Sennar de 1530 a 1700):
# Funj Sultanate, capital Sennar, 1504 – 14/jun/1821.
FORCE = {"Funj Sultanate": (1504, 1821)}
HIST = load_history(sys.argv[1]); CLIO = sys.argv[2]; OHMF = sys.argv[3]
raw = open("hist-overrides.json").read(); OVR = json.loads(raw)
OVR["1900"] = [o for o in OVR["1900"] if not o["key"].startswith("CL ")]
frag = json.load(open("data/android/frag_1900.geojson"))
keys = [re.sub(r"#[^#]*$", "", k) for k in frag["keys"]] + ["_none"]
assert not any(k.startswith("CL ") for k in keys), "rode hist_overlay.py 1900 sem as chaves CL antes"
fg = [shape(f["geometry"]) for f in frag["features"]]; fu = [f["properties"]["u"] for f in frag["features"]]
tree = STRtree(fg)
si = [s["y"] for s in HIST["snaps"]].index(1900)
eras = sorted((e for e in HIST["eras"] if e["s"] == si), key=lambda e: e["y0"])
Y0, Y1 = max(eras[0]["y0"], 840), eras[-1]["y1"]
pname = {y: e for e in eras for y in range(e["y0"], e["y1"] + 1)}
SKIP = ("SA ", "NA ", "AU ")
# terra que fica sem nome em algum ano (fora das camadas de povos nativos)
blank_u = set()
for e in eras:
    for ki, ui in enumerate(e["m"]):
        if ki < len(keys) and not e["u"][ui][0] and not keys[ki].startswith(SKIP) and keys[ki] != "_none": blank_u.add(ki)
BL = unary_union([g for g, u in zip(fg, fu) if u in blank_u]).buffer(0)
print("terra sem nome em algum ano:", round(BL.area, 1), "graus²", flush=True)

def fix(g):
    g = set_precision(g.buffer(0), 1e-6)
    return g if g.geom_type in ("Polygon", "MultiPolygon") else unary_union([p for p in getattr(g, "geoms", []) if p.geom_type in ("Polygon", "MultiPolygon")])

# 1. Cliopatria (só os Estados da tabela), recortada na terra sem nome
CF = []
for f in json.load(open(CLIO))["features"]:
    p = f["properties"]
    if p["Name"] not in TABLE or not f.get("geometry") or p["ToYear"] < Y0 or p["FromYear"] > Y1: continue
    g = shape(f["geometry"])
    if not g.intersects(BL): continue
    g = fix(g.simplify(0.02).intersection(BL))
    if g.area > 0.02: CF.append((g, p["Name"], p["FromYear"], p["ToYear"]))
print("polígonos da Cliopatria", len(CF), flush=True)
# 2. células: sobreposição desses polígonos
cells = []  # (geom, set of CF indices)
for i, (g, *_r) in enumerate(CF):
    new = []; rest = g
    for c, s in cells:
        if not c.intersects(rest) and not c.intersects(g): new.append((c, s)); continue
        inter = fix(c.intersection(g))
        if inter.area > 0.02: new.append((inter, s | {i}))
        out = fix(c.difference(g))
        if out.area > 0.02: new.append((out, s))
        rest = fix(rest.difference(c))
    if rest.area > 0.02: new.append((rest, {i}))
    cells = new
    if i % 100 == 0: print(" ", i, len(cells), flush=True)
print("células", len(cells), flush=True)
# 3. outras fontes no ponto de cada célula
MAPS = [1000, 1100, 1200, 1279, 1300, 1400, 1492, 1500, 1530, 1600, 1650, 1700, 1715, 1783, 1800, 1815, 1880]
HB = {}
for M in MAPS:
    fs = [(fix(shape(x["geometry"])), x["properties"].get("NAME")) for x in json.load(open(f"dl/hb/world_{M}.geojson"))["features"] if x["geometry"] and x["properties"].get("NAME")]
    HB[M] = (STRtree([g for g, _ in fs]), fs)
COVER = 0.3  # a outra fonte tem de cobrir ao menos 30% da célula
def hb_at(M, g):
    t, fs = HB[M]
    return {fs[j][1] for j in t.query(g) if fs[j][0].intersection(g).area >= COVER * g.area}
def _date(s):
    if not s: return None
    try:
        neg = s.startswith("-"); y = int(s.lstrip("-").split("-")[0]); return -y if neg else y
    except Exception: return None
OHM = []
for l in open(OHMF):
    r = json.loads(l); n = r.get("name_en") or r.get("name")
    if any(n in v[2] for v in TABLE.values()):
        OHM.append((shape(r["g"]), n, _date(r["s"]), _date(r["e"])))
_oc = {}
def ohm_at(y, cg):
    if id(cg) not in _oc: _oc[id(cg)] = [(n, s, e) for g, n, s, e in OHM if s is not None and g.intersects(cg) and g.intersection(cg).area >= COVER * cg.area]
    return {n for n, s, e in _oc[id(cg)] if s <= y and (e is None or e > y)}
def mapi(y):
    i = max([k for k, M in enumerate(MAPS) if M <= y], default=None)
    return [MAPS[k] for k in (i - 1 if i else None, i, (i + 1) if i is not None else 0) if k is not None and 0 <= k < len(MAPS)]

def labels(g, s):
    vec = {}
    hbcache = {}
    for y in range(Y0, Y1 + 1):
        act = [i for i in s if CF[i][2] <= y <= CF[i][3]]
        if not act: continue
        i = min(act, key=lambda i: CF[i][0].area)  # o menor polígono vale (como no raster)
        name = CF[i][1]; lab, hbn, ohn = TABLE[name]
        ok = bool(ohn & ohm_at(y, g)) if ohn else False
        if name in FORCE and FORCE[name][0] <= y <= FORCE[name][1]: ok = True
        if not ok and hbn:
            for M in mapi(y):
                if M not in hbcache: hbcache[M] = hb_at(M, g)
                if hbn & hbcache[M]: ok = True; break
        if not ok and hbn:  # o historical-basemaps põe o Estado ali antes e depois de y (lacuna entre mapas)
            for M in MAPS:
                if M not in hbcache: hbcache[M] = hb_at(M, g)
            ok = any(hbn & hbcache[M] for M in MAPS if M <= y) and any(hbn & hbcache[M] for M in MAPS if M > y)
        if ok: vec[y] = lab
    return vec

_nm = {}
def same_name(e, lab):
    if id(e) not in _nm:
        d = {}
        for ki, ui in enumerate(e["m"]):
            n = e["u"][ui][0]
            if n and ki < len(keys) and not keys[ki].startswith(SKIP + ("HB ",)): d.setdefault(n, keys[ki])
        _nm[id(e)] = d
    d = _nm[id(e)]
    if lab in d: return d[lab]
    hits = sorted(k for n, k in d.items() if n.startswith(lab + " ("))
    return hits[0] if hits else None

entries, rows, cellgeo = [], [], {}
for ci, (g, s) in enumerate(sorted(cells, key=lambda c: -c[0].area)):
    if g.area < 0.15: continue
    vec = labels(g, s)
    if not vec: continue
    cid = f"k{ci}"; share = {}
    for i in tree.query(g, predicate="intersects"):
        a = g.intersection(fg[i]).area
        if a > 0: share[keys[fu[i]]] = share.get(keys[fu[i]], 0) + a
    used = False
    for parent, a in share.items():
        if a < 0.05 or parent == "_none" or parent.startswith(SKIP): continue
        pidx = keys.index(parent)
        yrs = {y: lab for y, lab in vec.items() if y in pname and pname[y]["u"][pname[y]["m"][pidx]][0] is None}
        if not yrs: continue
        rng = []
        for y in sorted(yrs):
            tgt = same_name(pname[y], yrs[y])
            if rng and rng[-1][1] == y - 1 and rng[-1][2] == yrs[y] and (rng[-1][3:] or [None])[0] == tgt: rng[-1][1] = y
            else: rng.append([y, y, yrs[y]] + ([tgt] if tgt else []))
        key = f"CL {cid} | {parent}"
        entries.append({"key": key, "cut": {"cell": cid, "from": [parent]}}); rows.append([key, parent, rng]); used = True
    if used: cellgeo[cid] = mapping(set_precision(g, 1e-3))
OVR["1900"] += entries
open("hist-overrides.json", "w").write(json.dumps(OVR, ensure_ascii=False, indent=1) + ("\n" if raw.endswith("\n") else ""))
here = os.path.dirname(os.path.realpath(__file__))
json.dump(cellgeo, open(os.path.join(here, "hist-cells-clio.json"), "w"), separators=(",", ":"))
with open(os.path.join(here, "hist-clio.mjs"), "w") as fo:
    fo.write("// Gerado por gen-cliogaps.py: Estados da Cliopatria (com 2ª fonte) onde o nosso mapa não tem nome (chave, unidade de origem, [ano inicial, ano final, nome, alvo]).\n")
    fo.write("export const CLIO_GAPS = [\n" + ",\n".join("  " + json.dumps(r, ensure_ascii=False) for r in rows) + (",\n" if rows else "") + "];\n")
print("células", len(cellgeo), "chaves", len(rows), "anos-célula", sum(b - a + 1 for r in rows for a, b, *_ in r[2]))
