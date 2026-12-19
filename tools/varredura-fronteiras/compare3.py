"""Fronteiras: onde pelo menos duas fontes (historical-basemaps, Cliopatria, OpenHistoricalMap) concordam e a nossa não."""
import sys, json, numpy as np
from scipy import ndimage as nd
from raster import *
from compare import border, dist
FAR, NEAR = 5, 2
import os
MINAGREE = int(os.environ.get("AGREE", "2"))
HBY = [900, 1000, 1100, 1200, 1279, 1300, 1400, 1492, 1500, 1530, 1600, 1650, 1700, 1715, 1783, 1800, 1815, 1880, 1900, 1914, 1920, 1930, 1938, 1945]
def run(y, out):
    o, onames, land = ours(y); land = land > 0
    srcs = {}
    if y in HBY: srcs["hb"] = hb(y)
    srcs["clio"] = clio(y); srcs["ohm"] = ohm(y)
    B = {k: border(a, land) for k, (a, _) in srcs.items()}
    D = {k: dist(b) for k, b in B.items()}
    bo = border(o, land); do = dist(bo)
    anyb = np.zeros_like(bo)
    for b in B.values(): anyb |= b
    near = sum((D[k] <= NEAR).astype(int) for k in B)
    cover = sum((srcs[k][0] > 0).astype(int) for k in B)
    miss = anyb & (near >= MINAGREE) & (do > FAR)
    if os.environ.get("PAIR"):
        a, b = os.environ["PAIR"].split(",")
        miss = B[a] & (D[b] <= NEAR) & (do > FAR)
        extra = bo & (D[a] > FAR) & (D[b] > FAR) & (srcs[a][0] > 0) & (srcs[b][0] > 0)
    farall = np.ones_like(bo)
    for k in B: farall &= (D[k] > FAR) | (srcs[k][0] == 0)
    if not os.environ.get("PAIR"): extra = bo & farall & (cover >= 2)
    res = {"year": y, "srcs": list(srcs), "ours": int(bo.sum()), "miss": int(miss.sum()), "extra": int(extra.sum()), "clusters": []}
    for kind, m in (("falta", miss), ("sobra", extra)):
        lab, n = nd.label(nd.binary_dilation(m, iterations=3))
        if n == 0: continue
        sizes = nd.sum(m, lab, range(1, n + 1))
        for i in np.argsort(-sizes)[:60]:
            if sizes[i] < 10: break
            ys, xs = np.nonzero((lab == i + 1) & m)
            r, cc = int(np.median(ys)), int(np.median(xs))
            win = (slice(max(r - 8, 0), r + 9), slice(max(cc - 8, 0), cc + 9))
            def names(a, keys):
                v, cnt = np.unique(a[win][a[win] > 0], return_counts=True)
                return [keys[x - 1] for x in v[np.argsort(-cnt)][:3]]
            c = {"kind": kind, "cells": int(sizes[i]), "lon": round(-180 + (cc + .5) * RES, 1), "lat": round(90 - (r + .5) * RES, 1), "ours": names(o, onames)}
            for k, (a, kk) in srcs.items(): c[k] = names(a, kk)
            res["clusters"].append(c)
    out.write(json.dumps(res, ensure_ascii=False) + "\n"); out.flush()
    print(y, {k: v for k, v in res.items() if k != "clusters"}, flush=True)
if __name__ == "__main__":
    with open(sys.argv[1], "a") as out:
        for y in map(int, sys.argv[2:]): run(y, out)
