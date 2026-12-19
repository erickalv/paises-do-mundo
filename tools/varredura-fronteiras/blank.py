"""Terra sem nome no nosso mapa onde Cliopatria e OHM têm um Estado."""
import sys, numpy as np
from scipy import ndimage as nd
from raster import *
for y in map(int, sys.argv[1:]):
    o, names, land = ours(y)
    c, ck = clio(y); h, hk = ohm(y)
    m = (land > 0) & (o == 0) & (c > 0) & (h > 0)
    lab, n = nd.label(m)
    if n == 0: print(y, 0); continue
    s = nd.sum(m, lab, range(1, n + 1))
    print(y, int(m.sum()))
    for i in np.argsort(-s)[:8]:
        if s[i] < 30: break
        ys, xs = np.nonzero(lab == i + 1); r, cc = int(np.median(ys)), int(np.median(xs))
        cv = collections.Counter(ck[v-1] for v in c[lab == i+1] if v).most_common(2) if False else None
        import collections
        cn = collections.Counter(ck[v - 1] for v in c[lab == i + 1]).most_common(2)
        hn = collections.Counter(hk[v - 1] for v in h[lab == i + 1]).most_common(2)
        print("  ", int(s[i]), round(-180 + (cc + .5) * RES, 1), round(90 - (r + .5) * RES, 1), cn, hn, flush=True)
