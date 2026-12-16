#!/usr/bin/env python3
"""Varredura automática do traçado da História (eras antes de 1946).

Para cada era do history.json acha, sem usar fontes externas:
  vazio   terra sem nome (componente >= MIN_GAP células) -> territorio = o vizinho que mais faz fronteira
  faixa   pedaço fino (some numa abertura 3x3) de um território
  bolsao  pedaço solto de um território cercado por outro (>= 90% do anel)
  pisca   A -> B -> A em até 3 eras na mesma área (>= MIN_FLK células)
  salto   transição entre eras com área trocada fora do normal (pelas MADs de todas as transições)
Uso: python3 tools/varredura.py HISTORY.json PASTA_DOS_FRAGS SAIDA_PREFIXO [Y0 Y1]
  (frags = work/data/android/frag_<ano>.geojson, do hist_overlay.py). Grava SAIDA.tsv (achados) e SAIDA.md (ranking).
"""
import sys, json, math, collections
import numpy as np
from multiprocessing import Pool
from scipy import ndimage as ndi
from rasterio.features import rasterize
from rasterio.transform import from_origin

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from histjson import load_history

RES = 0.2
W, H = int(360 / RES), int(180 / RES)
T = from_origin(-180, 90, RES, RES)
LAT = 90 - (np.arange(H) + .5) * RES
AREA = np.cos(np.radians(LAT))[:, None] * np.ones((1, W))   # peso relativo de cada célula (1 ~ equador)
MIN_GAP, MIN_FLK, MIN_ENC = 8, 6, 6
S4 = ndi.generate_binary_structure(2, 1)
S8 = np.ones((3, 3), bool)

G = {}


def init(hpath, fdir):
    h = load_history(hpath)
    names, nid = [None], {None: 0}
    G["h"] = h
    G["fdir"] = fdir
    G["snap"] = {}
    G["names"] = names
    G["nid"] = nid
    G["rowname"] = {}


def snapraster(sy):
    if sy not in G["snap"]:
        fr = json.load(open(f"{G['fdir']}/frag_{sy}.geojson"))
        a = rasterize([(f["geometry"], f["properties"]["u"] + 1) for f in fr["features"]],
                      out_shape=(H, W), transform=T, fill=0, dtype="int32")
        G["snap"][sy] = a
    return G["snap"][sy]


def nameid_of(e):
    """vetor unidade-da-snapshot -> id de nome (0 = sem nome)"""
    out = np.zeros(len(e["m"]), np.int32)
    for i, k in enumerate(e["m"]):
        n = e["u"][k][0]
        if not n:
            continue
        if n not in G["nid"]:
            G["nid"][n] = len(G["names"]); G["names"].append(n)
        out[i] = G["nid"][n]
    return out


def era_grid(i):
    h = G["h"]; e = h["eras"][i]
    sy = h["snaps"][e["s"]]["y"]
    a = snapraster(sy)
    v = nameid_of(e)
    N = np.where(a > 0, v[np.maximum(a - 1, 0)], 0).astype(np.int32)
    land = a > 0
    return N, land


def comps(mask, st=S8):
    lab, n = ndi.label(mask, st)
    return lab, n


def era_checks(i, N, land):
    e = G["h"]["eras"][i]
    res = []
    y0, y1 = e["y0"], e["y1"]
    # vazios
    gap = land & (N == 0) & (LAT[:, None] > -60) & (LAT[:, None] < 75)
    lab, n = comps(gap)
    if n:
        cnt = ndi.sum(AREA * gap, lab, range(1, n + 1))
        ncell = np.bincount(lab.ravel(), minlength=n + 1)[1:]
        for j in np.nonzero(ncell >= MIN_GAP)[0]:
            m = lab == j + 1
            ring = ndi.binary_dilation(m, S8) & ~m & (N > 0)
            nb = collections.Counter(N[ring].tolist())
            par = G["names"][nb.most_common(1)[0][0]] if nb else "?"
            ys, xs = np.nonzero(m)
            res.append(("vazio", par, y0, y1, round(float(cnt[j]), 1), round(float(-180 + xs.mean() * RES), 1), round(float(90 - ys.mean() * RES), 1), ""))
    # faixas e bolsões, por nome
    ids = np.unique(N[N > 0])
    objs = ndi.find_objects(N, max_label=0) if False else None
    for nm in ids:
        m0 = N == nm
        ys, xs = np.nonzero(m0)
        r0, r1, c0, c1 = max(ys.min() - 2, 0), min(ys.max() + 3, H), max(xs.min() - 2, 0), min(xs.max() + 3, W)
        sub = m0[r0:r1, c0:c1]
        lab, n = comps(sub)
        if n == 0:
            continue
        sizes = np.bincount(lab.ravel(), minlength=n + 1)
        big = int(np.argmax(sizes[1:])) + 1
        opened = ndi.binary_opening(sub, S8)
        keep = np.unique(lab[opened])
        subN = N[r0:r1, c0:c1]
        for j in range(1, n + 1):
            if sizes[j] < 3:
                continue
            m = lab == j
            yy, xx = np.nonzero(m)
            cx, cy = round(float(-180 + (xx.mean() + c0) * RES), 1), round(float(90 - (yy.mean() + r0) * RES), 1)
            area = round(float((AREA[r0:r1, c0:c1] * m).sum()), 1)
            if j not in keep and max(np.ptp(yy), np.ptp(xx)) >= 4:
                res.append(("faixa", G["names"][nm], y0, y1, area, cx, cy, ""))
            if j != big and sizes[j] >= MIN_ENC:
                ring = ndi.binary_dilation(m, S8) & ~m
                if ring.sum() == 0:
                    continue
                vals = subN[ring]
                c = collections.Counter(vals.tolist()).most_common(1)[0]
                if c[1] >= 0.9 * ring.sum() and c[0] != 0:
                    res.append(("bolsao", G["names"][nm], y0, y1, area, cx, cy, "em " + G["names"][c[0]]))
    return res


def chunk(args):
    a, b = args
    out, trans = [], []
    prev2 = prev1 = None
    for i in range(max(a - 2, 0), b):
        N, land = era_grid(i)
        e = G["h"]["eras"][i]
        if i >= a:
            out += era_checks(i, N, land)
            if prev1 is not None:
                both = (N > 0) & (prev1[0] > 0)
                ch = both & (N != prev1[0])
                trans.append((i, float((AREA * ch).sum()), float((AREA * (land & ((N == 0) != (prev1[0] == 0)))).sum())))
                if prev2 is not None:
                    # A -> B -> A
                    fl = both & (prev2[0] == N) & (prev1[0] != N) & (prev2[0] > 0)
                    lab, n = comps(fl)
                    if n:
                        ncell = np.bincount(lab.ravel(), minlength=n + 1)
                        for j in np.nonzero(ncell >= MIN_FLK)[0]:
                            if j == 0:
                                continue
                            m = lab == j; yy, xx = np.nonzero(m)
                            out.append(("pisca", G["names"][N[m][0]], e["y0"] - 1, e["y0"] - 1, round(float((AREA * m).sum()), 1),
                                        round(float(-180 + xx.mean() * RES), 1), round(float(90 - yy.mean() * RES), 1),
                                        "-> " + G["names"][prev1[0][m][0]]))
        prev2, prev1 = prev1, (N, land)
    return out, trans


def main():
    hpath, fdir, outp = sys.argv[1:4]
    h = load_history(hpath)
    n = len(h["eras"])
    # só eras com mapa-base de 1900 e anteriores a 1946
    idx = [i for i, e in enumerate(h["eras"]) if e["y1"] >= -3100 and e["y0"] <= 1945]
    a0, a1 = idx[0], idx[-1] + 1
    step = math.ceil((a1 - a0) / 8)
    jobs = [(s, min(s + step, a1)) for s in range(a0, a1, step)]
    with Pool(4, initializer=init, initargs=(hpath, fdir)) as p:
        rs = p.map(chunk, jobs)
    rows = [r for o, _ in rs for r in o]
    trans = sorted(t for _, tr in rs for t in tr)
    # saltos por MAD
    ch = np.array([t[1] for t in trans]) if trans else np.zeros(1)
    med = np.median(ch); mad = np.median(np.abs(ch - med)) or 1.0
    thr = med + 8 * mad
    era = h["eras"]
    for i, c, v in trans:
        if c > thr and c > 60:
            rows.append(("salto", "(transição)", era[i]["y0"] - 1, era[i]["y0"], round(c, 1), "", "", f"mudam {c:.0f} (mediana {med:.0f})"))
    with open(outp + ".tsv", "w") as f:
        f.write("tipo\tterritorio\tano0\tano1\tarea\tlon\tlat\tnota\n")
        for r in sorted(rows, key=lambda r: (r[1], r[0], r[2])):
            f.write("\t".join(map(str, r)) + "\n")
    # ranking por território: nº de anos-era com alerta e áreas
    agg = collections.defaultdict(lambda: collections.Counter())
    span = collections.defaultdict(lambda: [10**9, -10**9])
    for t, nm, y0, y1, area, *_ in rows:
        yrs = y1 - y0 + 1
        agg[nm][t] += 1
        agg[nm]["anos_" + t] += yrs
        span[nm][0] = min(span[nm][0], y0); span[nm][1] = max(span[nm][1], y1)
    rank = sorted(agg.items(), key=lambda kv: -(kv[1]["vazio"] * 3 + kv[1]["faixa"] * 2 + kv[1]["pisca"] * 3 + kv[1]["bolsao"]))
    with open(outp + ".md", "w") as f:
        f.write(f"# Varredura ({len(rows)} achados em {len(idx)} eras)\n\n| território | vazio | faixa | bolsão | pisca | período |\n|---|---|---|---|---|---|\n")
        for nm, c in rank[:150]:
            f.write(f"| {nm} | {c['vazio']} | {c['faixa']} | {c['bolsao']} | {c['pisca']} | {span[nm][0]}–{span[nm][1]} |\n")
    print(len(rows), "achados;", len(agg), "territórios")


if __name__ == "__main__":
    main()
