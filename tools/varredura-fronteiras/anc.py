"""Mapas antigos: onde o historical-basemaps e a Cliopatria têm os dois Estados mas discordam da fronteira."""
import sys, json, collections, numpy as np
sys.path.insert(0, "/home/user/work/cmp")
from raster import rast, RES, hbfile
import raster
for y in map(int, sys.argv[1:]):
    h, hk = raster.hb(y); c, ck = raster.clio(y)
    m = (h > 0) & (c > 0)
    pairs = collections.Counter(zip(h[m].tolist(), c[m].tolist()))
    best_c = {}; best_h = {}
    for (a, b), n in pairs.items():
        if n > best_c.get(a, (0, 0))[1]: best_c[a] = (b, n)
        if n > best_h.get(b, (0, 0))[1]: best_h[b] = (a, n)
    out = []
    for (a, b), n in pairs.items():
        if best_c[a][0] != b and best_h[b][0] != a and n >= 150:  # hb a sits where clio has b, and b is matched to another hb polity
            ys, xs = np.nonzero((h == a) & (c == b))
            out.append((n, hk[a-1], ck[b-1], hk[best_h[b][0]-1], round(-180 + (np.median(xs)+.5)*RES, 1), round(90 - (np.median(ys)+.5)*RES, 1)))
    for r in sorted(out, reverse=True)[:15]:
        print(y, *r, flush=True)
