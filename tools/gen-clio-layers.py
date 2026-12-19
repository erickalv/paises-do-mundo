#!/usr/bin/env python3
"""Camadas de Estados tiradas da Cliopatria sobre a chave de uma unidade do mapa de 1900 (lotes da issue #46).

Uso: python3 gen-clio-layers.py CLIOPATRIA.geojson OHM-POLYS.jsonl FRAG_1900.geojson [LOTE ...]
Cada lote de SPECS diz: chaves-mãe do mapa de 1900 de onde o território é cortado, uma caixa, e as "peças" (Estado da
Cliopatria, anos, nome na régua, prioridade). A Cliopatria dá o polígono de cada faixa de anos (as faixas dela); a peça
vale nos anos de `y0`–`y1` (a primeira/última faixa se estende até as pontas). Num ano, a peça de menor prioridade perde
o que a de maior prioridade já cobre. O script:
  1. parte o território em "átomos" (regiões com a mesma sequência de nomes ao longo dos anos);
  2. grava um polígono por átomo em hist-shapes/clio/LOTE-N.geojson;
  3. grava hist-layers.json (chave, mãe, trechos de anos e nomes), lido por hist-fixes.mjs;
  4. põe as chaves em hist-overrides.json (cut "file"), tirando as antigas do mesmo lote.
Fora dos anos da peça a chave volta para a unidade-mãe (join em hist-fixes.mjs): nada muda onde só uma fonte fala.
Regra do projeto: só entra Estado em que 2+ fontes concordam. Peça com nomes do OHM (6º campo) vale só onde a Cliopatria e o OHM
cobrem o mesmo chão (interseção dos dois polígonos no ano do meio da faixa); sem nomes do OHM vale o polígono da Cliopatria
(conferido à mão com o OHM e a Wikipedia, ver docs). FRAG_1900 (data/android/frag_1900.geojson) diz de que chave-mãe é cada pedaço.
"""
import json, os, sys
import shapely
from shapely.geometry import shape, mapping, box
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
MIN_AREA = 0.1  # graus quadrados: átomo menor que isso e sem vizinho é descartado (volta para a unidade-mãe)
MERGE_AREA = 0.8  # átomo menor que isso é absorvido pelo vizinho de linha do tempo mais parecida (as faixas da Cliopatria não se encaixam e deixam lascas)

# peça: (Estado na Cliopatria, y0, y1, nome na régua, prioridade: menor vence)
SPECS = {
    "moscou": {
        "parents": ["Russian Empire", "RU Tver", "RU Ryazan", "RU Chernozem", "RU Severia", "RU Novgorod", "Smolensk", "RU Middle Volga", "RU Kazan", "RU Ingria"],
        "bbox": [28, 48, 60, 62],
        "pieces": [
            ("Grand Principality of Moscow", 1305, 1388, "Principado de Moscou", 0, ["Principality of Moscow"]),
            ("Grand Principality of Moscow", 1389, 1500, "Grão-Principado de Moscou", 0, ["Grand Principality of Moscow (1389-1392)", "Grand Principality of Moscow (1392-1478)", "Grand Principality of Moscow"]),
        ],
        "rename": [("Russian Empire", 1305, 1388, "Rus' setentrional (principados sob a Horda de Ouro; Moscou, Vladimir, Murom e outros)")],
    },
    "kuban": {
        "parents": ("auto", ["SA ", "NA ", "AU ", "CL ", "HB "]),
        "bbox": [35, 43, 48, 52],
        "pieces": [
            ("Tsardom of Russia", 1556, 1720, "Czarado da Rússia", 0, ["Tsardom of Russia"]),
            ("Russian Empire", 1721, 1782, "Império Russo", 0, ["Russian Empire"]),
            ("Nogai Horde", 1556, 1634, "Horda Nogai", 1, ["Nogai Horde"]),
        ],
        "rename": [],
    },
    "amur": {
        "parents": ("auto", ["SA ", "NA ", "AU "]),
        "bbox": [100, 42, 150, 62],
        "pieces": [
            ("Qing Dynasty", 1689, 1850, "Império Qing", 0, ["Qing"]),
            ("Tsardom of Russia", 1689, 1720, "Czarado da Rússia", 1, ["Tsardom of Russia"]),
            ("Russian Empire", 1721, 1850, "Império Russo", 1, ["Russian Empire"]),
        ],
        "rename": [],
    },
    "sulamerica": {
        "parents": ("auto", ["SA ", "NA ", "AU ", "HB ", "CL "]),
        "bbox": [-82, -35, -34, 6],
        "pieces": [
            ("Portuguese Empire", 1780, 1821, "Estado do Brasil (Portugal)", 0, ["Brazil State", "State of Grão-Pará and Rio Negro"]),
            ("Spanish Empire", 1780, 1821, "Vice-Reino do Peru (Espanha)", 1, ["Viceroyalty of Peru"]),
            ("Spanish Empire", 1780, 1821, "Vice-Reino do Rio da Prata (Espanha)", 1, ["Viceroyalty of the Río de la Plata"]),
            ("Empire of Brazil", 1822, 1860, "Império do Brasil", 0, ["Empire of Brazil"]),
            ("Bolivia", 1825, 1860, "Bolívia", 1, ["Bolivia"]),
            ("Republic of Peru", 1822, 1860, "Peru", 1, ["Peru", "Republic of Peru"]),
            ("Argentine Confederation", 1834, 1860, "Confederação Argentina", 1, ["Argentine Confederation"]),
        ],
        "rename": [],
    },
    "asiacentral": {
        "parents": ["Bukhara", "Balkh", "Khiva", "Kokand", "Syr", "Samarkand", "Khujand", "Tashkent", "Kazakh Junior", "Kazakh Middle",
                    "Lower Syr", "Semirechye", "North Kyrgyz", "Xinjiang", "Kashmir", "Peshawar", "Afghanistan"],
        "bbox": [52, 34, 90, 56],
        "pieces": [
            ("Khanate of Kokand", 1709, 1820, "Canato de Kokand", 0, ["Khanate of Kokand"]),
            ("Khanate of Khiva", 1530, 1820, "Canato de Khiva", 1, ["Khanate of Khiva"]),
            ("Khanate of Bukhara", 1530, 1747, "Canato de Bukhara", 1, ["Khanate of Bukhara"]),
            ("Dzungar Khanate", 1636, 1755, "Canato Zungar", 2, ["Dzungar Khanate"]),
            ("Mughal Empire", 1530, 1730, "Império Mogol", 2, ["Mughal Empire"], {"parents": ["Kashmir", "Peshawar", "Afghanistan"]}),
            ("Kazakh Khanate", 1530, 1820, "Canato Cazaque", 3, ["Kazakh Khanate"]),
        ],
        "rename": [],
    },
    "deccan": {
        "parents": ["Maratha", "Hyderabad", "Mysore", "IN Bidar", "IN Gulbarga", "IN Bijapur", "Andhra", "Orissa", "IN Gondwana", "Carnatic"],
        "bbox": [68, 8, 90, 26],
        "pieces": [
            ("Berar Sultanate", 1492, 1573, "Sultanato de Berar", 0, ["Berar Sultanate"]),
            ("Bidar Sultanate", 1492, 1618, "Sultanato de Bidar", 0, ["Bidar Sultanate"]),
            ("Ahmadnagar Sultanate", 1492, 1635, "Sultanato de Ahmadnagar", 1, ["Ahmadnagar Sultanate"]),
            ("Bijapur Sultanate", 1492, 1685, "Sultanato de Bijapur", 1, ["Sultanate of Bijapur", "Bijapur Sultanate"]),
        ],
        "rename": [],
    },
    "anatolia": {
        "parents": ["Ottoman Empire", "Candar", "Karaman"],
        "bbox": [24, 35, 46, 43],
        "pieces": [
            ("Ottoman Empire", 1305, 1343, "Império Otomano", 0),
            ("Latin Empire", 1204, 1249, "Império Latino de Constantinopla", 1),
            ("Byzantine Empire", 1099, 1203, "Império Bizantino", 2),
            ("Nicaean Empire", 1204, 1260, "Império de Niceia", 2),
            ("Nicaean Empire", 1261, 1278, "Império Bizantino", 2),
            ("Byzantine Empire", 1279, 1332, "Império Bizantino", 2),
        ],
        # o resto da chave-mãe (Anatólia interior) troca de nome nesses anos
        "rename": [
            ("Ottoman Empire", 1308, 1335, "Anatólia (Ilcanato e beilhiques turcomanos)"),
            ("Ottoman Empire", 1336, 1343, "Anatólia (beilhiques turcomanos)"),
        ],
    },
}


_OHM = []
PARENT_GEOM = {}


def _date(s, end=False):
    if not s: return None
    try:
        neg = s.startswith("-"); p = s.lstrip("-").split("-")
        y = int(p[0]); y = -y if neg else y
        mo = int(p[1]) if len(p) > 1 and p[1] else (12 if end else 1); d = int(p[2]) if len(p) > 2 and p[2] else 1
        return y + (mo - 1) / 12 + (d - 1) / 365
    except Exception: return None


def ohm_at(y, names):
    """união dos polígonos do OHM com esses nomes em vigor em 31/dez do ano y"""
    t = y + 0.999
    gs = []
    for r in _OHM:
        if (r.get("name_en") or r.get("name")) not in names: continue
        s0, e0 = _date(r["s"]), _date(r["e"])
        if s0 is None or s0 > t or (e0 is not None and e0 <= t): continue
        gs.append(shape(r["g"]).buffer(0))
    return unary_union(gs) if gs else None


def clio_features(path):
    return json.load(open(path, encoding="utf-8"))["features"]


def bins_of(feats, name, y0, y1):
    """faixas da Cliopatria do Estado `name` que tocam [y0, y1]: (de, até, geometria)"""
    out = sorted((f["properties"]["FromYear"], f["properties"]["ToYear"], f) for f in feats
                 if f["properties"]["Name"] == name and f["properties"]["Type"] == "POLITY" and f.get("geometry")
                 and f["properties"]["ToYear"] >= y0 and f["properties"]["FromYear"] <= y1)
    # uma faixa pode ter mais de um polígono do mesmo Estado: junta por faixa
    byr = {}
    for a, b, f in out:
        byr.setdefault((a, b), []).append(shape(f["geometry"]).buffer(0))
    return [(a, b, unary_union(g)) for (a, b), g in sorted(byr.items())]


def build(lot, spec, feats):
    bb = box(*spec["bbox"])
    sub = []  # (a, b, nome, prio, geometria)
    for cname, y0, y1, nome, prio, *extra in spec["pieces"]:
        ohmn, opts = extra[:1], (extra[1] if len(extra) > 1 else {})
        bins = bins_of(feats, cname, y0, y1)
        if not bins:
            raise SystemExit(f"{lot}: sem faixa de {cname} em {y0}-{y1}")
        for i, (a, b, g) in enumerate(bins):
            a2 = y0 if i == 0 else max(a, y0)  # a primeira faixa vale desde o começo da peça
            b2 = y1 if i == len(bins) - 1 else min(b, y1)
            if a2 > b2: continue
            g = g.intersection(bb)
            if "parents" in opts:  # a peça só vale sobre estas chaves-mãe
                g = shapely.set_precision(g, 1e-6).intersection(unary_union([shapely.set_precision(PARENT_GEOM[p], 1e-6) for p in opts["parents"] if p in PARENT_GEOM]))
            if ohmn:
                o = ohm_at((a2 + b2) // 2, ohmn[0])
                g = g.intersection(o) if o is not None else None
                if g is None or g.is_empty or g.area < 0.05: continue
            sub.append((a2, b2, nome, prio, shapely.set_precision(g.simplify(0.01).buffer(0), 1e-4)))
    cuts = sorted({a for a, *_ in sub} | {b + 1 for _, b, *_ in sub})
    segs = [(cuts[i], cuts[i + 1] - 1) for i in range(len(cuts) - 1)]
    resolved = []  # (índice do trecho, nome, geometria disjunta)
    for si, (a, b) in enumerate(segs):
        act = sorted((p for p in sub if p[0] <= a and b <= p[1]), key=lambda p: p[3])
        taken = None
        for _, _, nome, prio, g in act:
            g2 = g if taken is None else g.difference(taken)
            if not g2.is_empty and g2.area > 1e-6: resolved.append((si, nome, g2))
            taken = g if taken is None else taken.union(g)
    # átomos: partição do território por todas as formas
    atoms = [(unary_union([g for _, _, g in resolved]).buffer(0), {})]
    for si, nome, g in resolved:
        nxt = []
        for ag, lab in atoms:
            inter = ag.intersection(g)
            if not inter.is_empty and inter.area > 1e-7:
                l2 = dict(lab); l2[si] = nome
                nxt.append((inter, l2))
                rest = ag.difference(g)
                if not rest.is_empty and rest.area > 1e-7: nxt.append((rest, lab))
            else:
                nxt.append((ag, lab))
        atoms = nxt
    # junta átomos com a mesma sequência de nomes
    groups = {}
    for ag, lab in atoms:
        groups.setdefault(tuple(sorted(lab.items())), []).append(ag)
    groups = [[lab, unary_union(gs)] for lab, gs in groups.items()]
    while True:
        small = sorted((g for g in groups if g[1].area < MERGE_AREA), key=lambda g: g[1].area)
        done = False
        for g in small:
            best, blen = None, (0, 0)
            for h in groups:
                if h is g: continue
                l = g[1].buffer(1e-4).intersection(h[1].buffer(1e-4)).area
                if l <= 0: continue
                same = sum(segs[si][1] - segs[si][0] + 1 for si, nome in g[0] if (si, nome) in set(h[0]))
                if (same, l) > blen: best, blen = h, (same, l)
            if best is not None:
                best[1] = unary_union([best[1], g[1]]); groups.remove(g); done = True; break
        if not done: break
    layers = []
    for lab, g in sorted(groups, key=lambda kv: -kv[1].area):
        if g.area < MIN_AREA: continue
        spans = []
        for si, nome in lab:
            a, b = segs[si]
            if spans and spans[-1][2] == nome and spans[-1][1] + 1 == a: spans[-1][1] = b
            else: spans.append([a, b, nome])
        layers.append((g, spans))
    return layers


def main():
    feats = clio_features(sys.argv[1])
    _OHM.extend(json.loads(l) for l in open(sys.argv[2], encoding="utf-8"))
    fr = json.load(open(sys.argv[3], encoding="utf-8"))
    parent_geom = {}
    for f in fr["features"]:
        k = fr["keys"][f["properties"]["u"]]
        parent_geom.setdefault(k, []).append(shape(f["geometry"]).buffer(0))
    # o frag pode já ter cortes de uma geração anterior deste script: devolve cada pedaço à sua chave-mãe
    # (o nome da chave diz: "CL46 LOTE N @MÃE"; sem "@", a primeira mãe do lote)
    for k in [k for k in parent_geom if k.startswith("CL46 ")]:
        lot_k = k.split(" ")[1]
        mother = k.split(" @")[1] if " @" in k else SPECS[lot_k]["parents"][0]
        parent_geom.setdefault(mother, []).append(unary_union(parent_geom.pop(k)))
    parent_geom = {k: unary_union(v) for k, v in parent_geom.items()}
    PARENT_GEOM.update(parent_geom)
    lots = sys.argv[4:] or list(SPECS)
    for sp in SPECS.values():  # "parents": ("auto", prefixos a pular): toda chave do mapa de 1900 que toca a caixa
        if isinstance(sp["parents"], tuple):
            skip, bb = sp["parents"][1], box(*sp["bbox"])
            sp["parents"] = [k for k, g in parent_geom.items() if not k.startswith(tuple(skip)) and not k.startswith("_") and g.intersects(bb) and g.intersection(bb).area > 0.3]
    lp = os.path.join(HERE, "hist-layers.json")
    layers_all = json.load(open(lp, encoding="utf-8")) if os.path.exists(lp) else {}
    op = os.path.join(HERE, "hist-overrides.json")
    ovr = json.load(open(op, encoding="utf-8"))
    os.makedirs(os.path.join(HERE, "hist-shapes", "clio"), exist_ok=True)
    for lot in lots:
        spec = SPECS[lot]
        layers = build(lot, spec, feats)
        prefix = f"CL46 {lot} "
        out, n = [], 0
        for g, spans in layers:
            for p in spec["parents"]:
                pg = shapely.set_precision(g, 1e-6).intersection(shapely.set_precision(parent_geom[p], 1e-6)) if p in parent_geom else None
                if pg is None or pg.is_empty or pg.area < MIN_AREA: continue
                n += 1
                key = f"{prefix}{n} @{p}"
                fn = f"hist-shapes/clio/{lot}-{n}.geojson"
                json.dump({"type": "Feature", "properties": {"name": key, "src": "Cliopatria (Seshat), CC BY 4.0; OHM (ODbL)"}, "geometry": mapping(pg)},
                          open(os.path.join(HERE, fn), "w"), separators=(",", ":"))
                out.append({"key": key, "parents": [p], "spans": spans})
                print(key, p, round(pg.area, 2), spans)
        for f in os.listdir(os.path.join(HERE, "hist-shapes", "clio")):
            if f.startswith(lot + "-") and int(f[len(lot) + 1:].split(".")[0]) > n:
                os.remove(os.path.join(HERE, "hist-shapes", "clio", f))
        layers_all[lot] = {"layers": out, "rename": spec.get("rename", [])}
        ovr["1900"] = [e for e in ovr["1900"] if not e["key"].startswith(prefix)]
        for l in out:
            ovr["1900"].append({"key": l["key"], "cut": {"file": f"hist-shapes/clio/{lot}-{l['key'].split(' ')[2]}.geojson", "from": l["parents"]}})
    json.dump(layers_all, open(lp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(lp, "a").write("\n")
    open(op, "w", encoding="utf-8").write(json.dumps(ovr, indent=1, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
