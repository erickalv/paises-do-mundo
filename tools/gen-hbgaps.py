"""Estados e povos do historical-basemaps onde o nosso mapa de 1900 não tem nome (África e Ásia), como unidades novas.

Uso (na pasta de trabalho, depois de hist_overlay.py e build-android-assets.mjs SEM as chaves "HB "):
  python3 gen-hbgaps.py <history.json>
Sobrepõe os mapas do historical-basemaps de 1000 a 1880 (só os nomes de POL), corta a terra em células com a mesma
sequência de nomes, e grava hist-cells.json (formas), hist-gaps.mjs (anos e nomes de cada chave) e as entradas "cut" de
hist-overrides.json. Regras:
- um nome do mapa do ano M vale de M até o ano anterior ao próximo mapa;
- Estados (POL com anos) só aparecem entre o começo e o fim conferidos (en.wikipedia) e, antes do primeiro mapa em que
  aparecem, desde o começo conferido com a forma desse mapa;
- povos e grupos genéricos (POL sem anos) só nos anos dos mapas em que aparecem;
- só nos anos em que a unidade do nosso mapa naquele lugar não tem nome; se o nosso mapa já tem uma unidade com o mesmo
  nome naquele ano, o pedaço se junta a ela.
"""
import json, re, sys, os
from shapely.geometry import shape, mapping
from shapely.strtree import STRtree
from shapely.ops import unary_union
from shapely import set_precision
sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
from histjson import load_history
from hbpol import POL

HIST = load_history(sys.argv[1])
raw = open("hist-overrides.json").read(); OVR = json.loads(raw)
OVR["1900"] = [o for o in OVR["1900"] if not o["key"].startswith("HB ")]
frag = json.load(open("data/android/frag_1900.geojson"))
keys = [re.sub(r"#[^#]*$", "", k) for k in frag["keys"]] + ["_none"]  # pieces "KEY#ISO" (hist_overlay.py split_parts) count as KEY
assert not any(k.startswith("HB ") for k in keys), "rode hist_overlay.py 1900 sem as chaves HB antes"
fg = [shape(f["geometry"]) for f in frag["features"]]; fu = [f["properties"]["u"] for f in frag["features"]]
tree = STRtree(fg)
si = [s["y"] for s in HIST["snaps"]].index(1900)
eras = sorted((e for e in HIST["eras"] if e["s"] == si), key=lambda e: e["y0"])
Y0, Y1 = eras[0]["y0"], eras[-1]["y1"]
MAPS = [1000, 1100, 1200, 1279, 1300, 1400, 1492, 1500, 1530, 1600, 1650, 1700, 1715, 1783, 1800, 1815, 1880]
EPS = 0.02          # graus²: retalhos menores são descartados
MIN_CELL = 0.15     # células menores ficam com a unidade de origem


def region_ok(c):
    """África, Ásia e Oceania (sem a Europa, a Sibéria do norte e a Austrália, feita em gen-natives.py)."""
    if c.x < -20 or (c.x < 60 and c.y > 37) or c.y > 56: return False
    if 112 < c.x < 155 and c.y < -10: return False
    return True


def fix(g):
    g = set_precision(g.buffer(0), 1e-6)
    return g if g.geom_type in ("Polygon", "MultiPolygon") else unary_union([p for p in getattr(g, "geoms", []) if p.geom_type in ("Polygon", "MultiPolygon")])


# 1. overlay: cells with the hb name of each map
cells = []  # (geom, {map: name})
for M in MAPS:
    hb = json.load(open(f"dl/hb/world_{M}.geojson"))
    polys = {}
    for f in hb["features"]:
        n = f["properties"].get("NAME")
        if n not in POL or not f["geometry"]: continue
        g = fix(shape(f["geometry"]))
        if g.is_empty or not region_ok(g.representative_point()): continue
        polys[n] = fix(unary_union([polys[n], g])) if n in polys else g
    names = list(polys); geoms = [polys[n] for n in names]
    if not geoms: continue
    pt = STRtree(geoms)
    new = []
    for g, d in cells:
        rest = g
        for j in pt.query(g, predicate="intersects"):
            part = fix(g.intersection(geoms[j]))
            if part.area > EPS: new.append((part, {**d, M: names[j]}))
            rest = fix(rest.difference(geoms[j]))
        if rest.area > EPS: new.append((rest, d))
    covered = unary_union([g for g, _ in cells]) if cells else None
    for n, g in zip(names, geoms):
        part = fix(g.difference(covered)) if covered is not None else g
        if part.area > EPS: new.append((part, {M: n}))
    cells = new
    print(M, "cells", len(cells), flush=True)

# 2. label of each cell for every year
def inside(rngs, y):
    return rngs is None or any(a <= y <= b for a, b in rngs)


def bridge(d):
    """Povos e grupos genéricos (POL sem anos) não somem nem aparecem só porque um mapa vizinho deixou o lugar sem nome:
    o nome segue pelos mapas seguintes sem nome e vale para trás desde o começo da régua quando nenhum mapa anterior dá
    nome ao lugar (pedido do Erick, 5/dez: nada de saltos sem motivo de um ano para o outro)."""
    d = dict(d); last = None
    for M in MAPS:
        n = d.get(M)
        if n: last = n if not POL[n][2] else None
        elif last: d[M] = last
    first = next((d[M] for M in MAPS if d.get(M)), None)
    if first and not POL[first][2]: d["start"] = first
    return d


def labels(d):
    vec = {}
    d = bridge(d)
    for i, M in enumerate(MAPS):
        n = d.get(M)
        if not n: continue
        lab, rngs, _ = POL[n]
        end = (MAPS[i + 1] - 1) if i + 1 < len(MAPS) else Y1
        start = Y0 if d.get("start") == n and not any(d.get(m) or any_name(m, d["_pt"]) for m in MAPS[:i]) else M
        for y in range(max(start, Y0), min(end, Y1) + 1):
            if inside(rngs, y): vec[y] = lab
    # a state shows from its checked start, before the first map that has it (with that map's shape)
    seen = set()
    for i, M in enumerate(MAPS):
        n = d.get(M)
        if not n or POL[n][0] in seen: continue
        lab, rngs, state = POL[n]; seen.add(lab)
        if not state: continue
        # ...mas não por cima de um mapa anterior que dá outro nome ao lugar (mesmo fora de POL: a Horda Branca de 1400 não
        # volta para 1225 onde os mapas de 1279 e 1300 desenham a Horda de Ouro)
        floor = Y0
        for M2 in reversed(MAPS[:i]):
            if d.get(M2) or any_name(M2, d["_pt"]):
                floor = MAPS[MAPS.index(M2) + 1]; break
        y = M - 1
        while y >= floor and y not in vec and inside(rngs, y): vec[y] = lab; y -= 1
    return vec

_named = {}
def any_name(M, pt):
    """o ponto tem algum nome (qualquer um) no mapa M do historical-basemaps"""
    if M not in _named:
        gs = [fix(shape(f["geometry"])) for f in json.load(open(f"dl/hb/world_{M}.geojson"))["features"]
              if f["geometry"] and (f["properties"].get("NAME") or "").strip() not in ("", "?")]
        _named[M] = (STRtree(gs), gs)
    t, gs = _named[M]
    return any(gs[j].contains(pt) for j in t.query(pt))
merged = {}
for g, d in cells:
    d = {**d, "_pt": g.representative_point()}
    vec = labels(d)
    if not vec: continue
    k = json.dumps(sorted(vec.items()))
    merged.setdefault(k, []).append(g)
cellgeo, entries, rows = {}, [], []
_nm = {}
def same_name(e, lab):
    """key of a unit of our map named lab in era e (None if there is none)"""
    if id(e) not in _nm:
        d = {}
        for ki, ui in enumerate(e["m"]):
            n = e["u"][ui][0]
            if n and ki < len(keys) and not keys[ki].startswith(("SA ", "NA ", "AU ")): d.setdefault(n, keys[ki])
        _nm[id(e)] = d
    return _nm[id(e)].get(lab)
pname = {}
for e in eras:
    for y in range(e["y0"], e["y1"] + 1): pname[y] = e
for ci, (k, gs) in enumerate(sorted(merged.items(), key=lambda kv: -sum(g.area for g in kv[1]))):
    g = fix(unary_union(gs))
    if g.area < MIN_CELL: continue
    vec = dict(json.loads(k))
    vec = {int(y): v for y, v in vec.items()}
    cid = f"c{ci}"
    share = {}
    for i in tree.query(g, predicate="intersects"):
        a = g.intersection(fg[i]).area
        if a > 0: share[keys[fu[i]]] = share.get(keys[fu[i]], 0) + a
    used = False
    for parent, a in share.items():
        if a < MIN_CELL / 3 or parent == "_none" or parent.startswith(("SA ", "NA ", "AU ")): continue
        pidx = keys.index(parent)
        yrs = {y: lab for y, lab in vec.items() if (lambda e: e["u"][e["m"][pidx]][0])(pname[y]) is None}
        if not yrs: continue
        rng = []
        for y in sorted(yrs):
            tgt = same_name(pname[y], yrs[y])  # our map already has a unit with this name that year: join it
            if rng and rng[-1][1] == y - 1 and rng[-1][2] == yrs[y] and (rng[-1][3:] or [None])[0] == tgt: rng[-1][1] = y
            else: rng.append([y, y, yrs[y]] + ([tgt] if tgt else []))
        key = f"HB {cid} | {parent}"
        entries.append({"key": key, "cut": {"cell": cid, "from": [parent]}})
        rows.append([key, parent, rng]); used = True
    if used: cellgeo[cid] = mapping(set_precision(g, 1e-3))

OVR["1900"] += entries
open("hist-overrides.json", "w").write(json.dumps(OVR, ensure_ascii=False, indent=1) + ("\n" if raw.endswith("\n") else ""))
here = os.path.dirname(os.path.realpath(__file__))
json.dump(cellgeo, open(os.path.join(here, "hist-cells.json"), "w"), separators=(",", ":"))
with open(os.path.join(here, "hist-gaps.mjs"), "w") as fo:
    fo.write("// Gerado por gen-hbgaps.py: Estados e povos do historical-basemaps onde o nosso mapa não tem nome (chave, unidade de origem, [ano inicial, ano final, nome]).\n")
    fo.write("export const HB_GAPS = [\n" + ",\n".join("  " + json.dumps(r, ensure_ascii=False) for r in rows) + ",\n];\n")
print("células", len(cellgeo), "chaves", len(rows))
