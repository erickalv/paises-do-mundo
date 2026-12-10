"""Gives stray pieces of a unit to the unit around them (writes hist-enclaves.json, read by hist-old.mjs).

The years 840-1912 are drawn on the 1900 map, so a 1900 unit that is renamed or joined to an older state as a whole
can leave a piece of it far from the rest (a piece of "Russian Empire" in Turkmenistan going with Rostov-Suzdal in 1000).
hist_overlay.py makes each such piece its own key "KEY#ISO". For every year, a piece cut off from the rest of its unit
is checked against the historical-basemaps maps just before and after that year:
- if the old map (or the Cliopatria or OpenHistoricalMap, when given) puts the piece in the same state as the main body of
  its unit, it is a real exclave and stays;
- if the old map puts it in the same state as a neighbouring unit, it goes to that unit ("hb");
- otherwise, if one neighbour holds most of its land border and the old map does not put it with its own unit, it goes
  to that neighbour ("viz").
Run after a build (it reads PASTA/history.json): python3 fix_enclaves.py PASTA [relatorio.tsv]. Then build again; run it
again until nothing changes (a piece given away can leave another one stray).
"""
import re
import json, os, sys
from collections import Counter, defaultdict
import numpy as np
from rasterio.features import rasterize
from rasterio.transform import from_origin
from shapely.geometry import shape
from histjson import load_history

RES = 0.05
W, H = int(360 / RES), int(180 / RES)
T = from_origin(-180, 90, RES, RES)
HB_YEARS = [900, 1000, 1100, 1200, 1279, 1300, 1400, 1492, 1500, 1530, 1600, 1650, 1700, 1715, 1783, 1800, 1815, 1880, 1900,
            1914, 1920, 1930, 1938, 1945]
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]
REPORT = sys.argv[2] if len(sys.argv) > 2 else None


# keys placed by hand from checked sources (hist-fixes.mjs with shapes in hist-shapes/): never moved
# povos nativos (gen-natives.py): "Povos indígenas"/"Povos aborígenes" é o resto sem nome de cada lugar, não um Estado, então
# pedaços separados são normais; e um povo nunca vai para a colônia vizinha só porque a Cliopatria/OHM desenham a reivindicação
# colonial por cima (reporte #10: bolsões de povos na Amazônia colombiana e peruana em 1816)
GENERIC = re.compile(r"^(Povos indígenas|Povos aborígenes)$")
NATIVE = re.compile(r"^(SA|NA|AU) ")
WHOLE_FIXED = ["Andorra", "Asir", "Calais", "Constantinople", "Crimea", "Denmark", "Duchy of Holstein", "Duchy of Parma", "ES Tortosa", "Erivan", "Feudatories Hunan", "Three Feudatories", "Free City of Hamburg", "Free City of Lübeck", "Gibraltar", "Greece", "Thessaly", "Halland", "Scania", "Hejaz", "Herat", "IN Gujarat", "Imereti", "Kartli-Kakheti", "India", "Liechtenstein", "Manchu Empire", "Netherlands Indies", "Nice", "Orissa", "PT Lisbon", "Polish Livonia", "RU Astrakhan", "RU Ryazan", "Royal Prussia", "Serbia 1878 gains", "Swedish Baltic", "Trebizond", "West Persia", "Western Cochinchina"]  # unidades inteiras com nome conferido à mão: o mapa antigo não as tira (issue #22)
PROTECT = re.compile(r"^(AR Chaco|CL |PL |DE Neukamerun|DE Netze|FR Comtat|TR |CA Arctic|ES Douro|ES Soria|BR Acre|PE Bolivia 1909|CL Atacama|RU Karafuto|PE Tacna|CL Arica|YE Aden|SO (Bari|Awdal|Jubaland)|SA Jizan|FR Corsica)| \| esp$|^(" + "|".join(map(re.escape, WHOLE_FIXED)) + ")$")
def rast(pairs):
    return rasterize(pairs, out_shape=(H, W), transform=T, fill=0, dtype="int32")


def cell_of(pt):
    return min(H - 1, max(0, int((90 - pt.y) / RES))), min(W - 1, max(0, int((pt.x + 180) / RES)))


_hb = {}
def hb(y):
    if y not in _hb:
        g = json.load(open(f"dl/hb/world_{y}.geojson"))
        keys, idx, vals = [], {}, []
        for f in g["features"]:
            n = (f["properties"].get("NAME") or "").strip()
            if not f.get("geometry") or not n or n == "?":
                continue
            if n not in idx:
                idx[n] = len(keys); keys.append(n)
            vals.append((f["geometry"], idx[n] + 1))
        _hb[y] = (rast(vals), keys)
    return _hb[y]


# other independent maps (optional): a piece that one of them puts with the rest of its unit stays
# CLIO=cliopatria.geojson (github.com/Seshat-Global-History-Databank/cliopatria), OHM=polys.jsonl (OpenHistoricalMap
# countries, one JSON per line with "s", "e" dates and "g" geometry); read every 10 years
_src = {}
def _date(t, end=False):
    if not t: return None
    try:
        neg = t.startswith("-"); p = t.lstrip("-").split("-"); y = int(p[0]); y = -y if neg else y
        return y + ((int(p[1]) - 1) / 12 if len(p) > 1 and p[1] else 0)
    except Exception: return None
_feats = {}
def other(name, y):
    if (name, y) in _src: return _src[(name, y)]
    if name not in _feats:
        path = os.environ.get(name.upper())
        if not path: _feats[name] = None
        elif name == "clio":
            _feats[name] = [(f["geometry"], f["properties"]["Name"], f["properties"]["FromYear"], f["properties"]["ToYear"] + 1) for f in json.load(open(path))["features"] if f.get("geometry") and f["properties"].get("Type") == "POLITY"]
        else:
            _feats[name] = []
            for l in open(path):
                r = json.loads(l); s0, e0 = _date(r["s"]), _date(r["e"])
                if s0 is not None: _feats[name].append((r["g"], r.get("name_en") or r.get("name") or str(r["id"]), s0, e0 if e0 is not None else 1e9))
    if _feats[name] is None:
        _src[(name, y)] = None; return None
    t = y + 0.999
    sel = [(g, n) for g, n, a, b in _feats[name] if a <= t < b]
    sel.sort(key=lambda gn: -shape(gn[0]).area)
    keys = sorted({n for _, n in sel}); ix = {n: i + 1 for i, n in enumerate(keys)}
    if len(_src) >= 6:  # a 0.05° grid is ~100 MB: keep only the last few years
        for k in list(_src)[:len(_src) - 5]: del _src[k]
    _src[(name, y)] = (rast([(g, ix[n]) for g, n in sel]) if sel else np.zeros((H, W), np.int32), keys)
    return _src[(name, y)]

h = load_history(f"{OUT}/history.json")
result, report = {}, []
for si, snap in enumerate(h["snaps"]):
    sy = snap["y"]
    if sy < 840:
        continue
    fr = json.load(open(f"data/android/frag_{sy}.geojson"))
    keys = fr["keys"]
    S = rast([(f["geometry"], f["properties"]["u"] + 1) for f in fr["features"]])
    # cells of every snapshot unit (a unit too small for the grid gets the cell of a point inside it)
    flat = S.ravel()
    order = np.argsort(flat, kind="stable")
    bounds = np.searchsorted(flat[order], np.arange(len(keys) + 2))
    cells = {u: order[bounds[u + 1]:bounds[u + 2]] for u in range(len(keys))}
    for f in fr["features"]:
        u = f["properties"]["u"]
        if len(cells[u]) == 0:
            r, c = cell_of(shape(f["geometry"]).representative_point())
            cells[u] = np.array([r * W + c])
    # adjacency of snapshot units: shared cell edges on the grid (+ sea edges), plus touching shapes the grid misses
    adj = defaultdict(Counter)
    for a, b in ((S[:, :-1], S[:, 1:]), (S[:-1, :], S[1:, :])):
        d = a != b
        pc, pn = np.unique(a[d].astype(np.int64) * 100000 + b[d], return_counts=True)
        for code, n_ in zip(pc.tolist(), pn.tolist()):
            x, y_ = divmod(code, 100000)
            adj[x - 1][y_ - 1] += n_; adj[y_ - 1][x - 1] += n_
    print(sy, "adjacency", flush=True)
    from shapely.strtree import STRtree
    geoms = [shape(f["geometry"]) for f in fr["features"]]
    us = [f["properties"]["u"] for f in fr["features"]]
    tree = STRtree(geoms)
    for i, g in enumerate(geoms):
        for j in tree.query(g.buffer(1e-6), predicate="intersects"):
            small = min(len(cells[us[i]]), len(cells[us[j]])) < 4
            if us[j] != us[i] and adj[us[i]][us[j]] == 0 and small:
                adj[us[i]][us[j]] = 1; adj[us[j]][us[i]] = 1
    area = {u: len(cells[u]) for u in cells}
    is_part = {u: "#" in k for u, k in enumerate(keys)}

    def hb_mode(units, y, src=None):
        if y is None:
            return None, 0
        a, hk = hb(y) if src is None else (other(src, y) or (None, None))
        if a is None:
            return None, 0
        v = a.ravel()[np.concatenate([cells[u] for u in units])]
        v = v[v > 0]
        if len(v) == 0:
            return None, 0
        c = Counter(v.tolist()).most_common(1)[0]
        return hk[c[0] - 1], c[1] / len(v)

    done = {}
    for e in h["eras"]:
        if e["s"] != si:
            continue
        m, names = e["m"], [u[0] for u in e["u"]]
        print(" era", e["y0"], e["y1"], flush=True)
        for y in range(e["y0"], e["y1"] + 1):
            prev = max([x for x in HB_YEARS if x <= y], default=None)
            nxt = min([x for x in HB_YEARS if x >= y], default=None)
            ck = (id(e), prev, nxt)
            if ck in done:
                dec = done[ck]
            else:
                dec = {}
                members = defaultdict(list)
                for u in range(len(keys)):
                    if u < len(m):
                        members[m[u]].append(u)
                for r, mem in members.items():
                    if not names[r] or len(mem) < 2 or GENERIC.match(names[r]):
                        continue
                    ms = set(mem); seen, comps = set(), []
                    for s0 in mem:
                        if s0 in seen:
                            continue
                        comp, st = [], [s0]; seen.add(s0)
                        while st:
                            a_ = st.pop(); comp.append(a_)
                            for b_ in adj[a_]:
                                if b_ in ms and b_ not in seen:
                                    seen.add(b_); st.append(b_)
                        comps.append(comp)
                    if len(comps) < 2:
                        continue
                    comps.sort(key=lambda c: -sum(area[u] for u in c))
                    main = comps[0]
                    for comp in comps[1:]:
                        parts = list(comp)
                        ca = sum(area[u] for u in comp)
                        if ca > 0.5 * sum(area[u] for u in main):
                            continue
                        nb = Counter()
                        sea = 0
                        for u in comp:
                            for v_, n_ in adj[u].items():
                                if v_ in ms:
                                    continue
                                if v_ < 0 or v_ >= len(m):
                                    sea += n_; continue
                                nb[v_] += n_
                        if not nb:
                            continue
                        by_era = Counter()
                        for v_, n_ in nb.items():
                            by_era[m[v_]] += n_
                        verdict = None
                        # a map supports keeping the piece only when it puts the piece with the rest of its unit AND not also
                        # with the unit around it (when one state of the old map covers all three, it says nothing)
                        around = members[by_era.most_common(1)[0][0]]
                        for hy in (prev, nxt):
                            hc, share = hb_mode(comp, hy)
                            hm, _ = hb_mode(main, hy)
                            if hc is not None and hc == hm and hc != hb_mode(around, hy)[0]:
                                verdict = ("keep", hy, hc); break
                        if verdict is None:
                            for src in ("clio", "ohm"):
                                for oy in sorted({y // 10 * 10, -(-y // 10) * 10}):
                                    oc, _ = hb_mode(comp, oy, src)
                                    if oc is not None and oc == hb_mode(main, oy, src)[0] and oc != hb_mode(around, oy, src)[0]:
                                        verdict = ("keep", oy, f"{src}:{oc}"); break
                                if verdict:
                                    break
                        if verdict is None:
                            for hy in (prev, nxt):
                                hc, share = hb_mode(comp, hy)
                                if hc is None or share < 0.5:
                                    continue
                                for n_era, _ in by_era.most_common():
                                    nmem = [v_ for v_ in members[n_era]]
                                    hn, _ = hb_mode(nmem, hy)
                                    if hn == hc:
                                        verdict = ("hb", hy, hc, n_era); break
                                if verdict:
                                    break
                        if verdict is None:
                            n_era, n_ = by_era.most_common(1)[0]
                            land = sum(by_era.values())
                            # a piece of a 1900 unit cut off from it is an artefact: the main neighbour takes it
                            if names[n_era] and (n_ >= 0.6 * land or all(is_part[u] for u in comp)):
                                verdict = ("viz", None, None, n_era)
                        if verdict is None or verdict[0] == "keep":
                            report.append((y, sy, names[r], [keys[u] for u in parts], "fica" if verdict else "?", verdict[1] if verdict else "", verdict[2] if verdict else "", ""))
                            continue
                        # the old maps leave the piece blank but put the rest of its unit in a state: not part of it either
                        blank = all(hb_mode(comp, hy)[0] is None and hb_mode(main, hy)[0] is not None for hy in (prev, nxt) if hy is not None)
                        if verdict[0] == "viz" and not all(is_part[u] for u in comp) and not blank:
                            report.append((y, sy, names[r], [keys[u] for u in parts], "?viz", "", "", names[verdict[3]]))
                            continue  # a whole unit of the 1900 map (not a stray piece of one) only moves on the old map's word
                        if all(PROTECT.search(keys[u]) for u in parts):
                            report.append((y, sy, names[r], [keys[u] for u in parts], "fixo", "", "", ""))
                            continue  # placed by hand from checked sources (hist-fixes.mjs, hist-shapes/)
                        n_era = verdict[3]
                        # target: the neighbouring snapshot unit of that era unit with the longest shared border, not a piece if possible
                        cand = [(not is_part[v_], n_, v_) for v_, n_ in nb.items() if m[v_] == n_era]
                        q = max(cand)[2]
                        if all(NATIVE.match(keys[u]) for u in parts) and not NATIVE.match(keys[q]):
                            report.append((y, sy, names[r], [keys[u] for u in parts], "nativo", "", "", names[n_era]))
                            continue
                        for u in parts:
                            dec[keys[u]] = keys[q]
                            report.append((y, sy, names[r], keys[u], verdict[0], verdict[1] or "", verdict[2] or "", names[n_era]))
                done[ck] = dec
            for k, q in dec.items():
                sp = result.setdefault(str(sy), {}).setdefault(k, [])
                if sp and sp[-1][1] == y - 1 and sp[-1][2] == q:
                    sp[-1][1] = y
                else:
                    sp.append([y, y, q])
    print(sy, "pieces", len(result.get(str(sy), {})), flush=True)

def smooth(spans, K=2, drop=True):
    """tira piscas: junta brechas de até K anos entre dois trechos com o mesmo destino e apaga trechos de até K anos
    soltos (sem decisão no ano antes e no ano depois), que fazem a peça ir e voltar sem fonte"""
    out = []
    for a, b, q in spans:
        if out and out[-1][2] == q and a - out[-1][1] - 1 <= K:
            out[-1][1] = b
        else:
            out.append([a, b, q])
    keep = []
    for i, (a, b, q) in enumerate(out):
        before = i > 0 and out[i - 1][1] == a - 1
        after = i + 1 < len(out) and out[i + 1][0] == b + 1
        if drop and b - a + 1 <= K and not before and not after:
            continue
        keep.append([a, b, q])
    return keep

# keep what an earlier run decided for pieces this run no longer sees as stray (they are no longer stray because of it)
path = os.path.join(HERE, "hist-enclaves.json")
old = json.load(open(path)) if os.path.exists(path) else {}
for sy, d in old.items():
    for k, spans in d.items():
        if PROTECT.search(k):
            continue
        if NATIVE.match(k):  # povo nativo nunca vai para a colônia vizinha (decisões antigas assim caem)
            spans = [sp for sp in spans if NATIVE.match(sp[2])]
        cur = result.setdefault(sy, {}).setdefault(k, [])
        for a, b, q in spans:
            yrs = {y for s in cur for y in range(s[0], s[1] + 1)}
            for y in range(a, b + 1):
                if y not in yrs:
                    cur.append([y, y, q])
        cur.sort()
        merged = []
        for a, b, q in cur:
            if merged and merged[-1][1] == a - 1 and merged[-1][2] == q:
                merged[-1][1] = b
            else:
                merged.append([a, b, q])
        d2 = result[sy]; d2[k] = smooth(merged, drop=sy == "1900")  # outros snapshots cobrem poucos anos
for sy, d in result.items():
    for k in list(d):
        if PROTECT.search(k):
            del d[k]; continue
        d[k] = smooth(sorted(d[k]), drop=sy == "1900")
        if not d[k]: del d[k]
json.dump({sy: dict(sorted(d.items())) for sy, d in sorted(result.items())}, open(path, "w"), ensure_ascii=False, indent=0)
if REPORT:
    with open(REPORT, "w") as f:
        for row in report:
            f.write("\t".join(map(str, row)) + "\n")
print("decisions", sum(1 for r in report if r[4] in ("hb", "viz")), "kept", sum(1 for r in report if r[4] == "fica"), "open", sum(1 for r in report if r[4] == "?"))
