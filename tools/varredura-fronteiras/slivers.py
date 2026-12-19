"""Lascas: componentes de unidade finos (compacidade baixa) num ano."""
import sys, json, collections
sys.path.insert(0,'/home/user/paises-do-mundo/tools')
from histjson import load_history
from shapely.geometry import shape
from shapely.ops import unary_union
import math
H = load_history(sys.argv[1]); Y = int(sys.argv[2]); bb = list(map(float, sys.argv[3].split(","))) if len(sys.argv) > 3 else None
e = [e for e in H['eras'] if e['y0'] <= Y <= e['y1']][0]
sy = H['snaps'][e['s']]['y']
fr = json.load(open(f"/home/user/work/data/android/frag_{sy}.geojson")); k = fr["keys"]
by = collections.defaultdict(list)
for f in fr["features"]:
    g = shape(f["geometry"])
    if bb and not g.intersects(__import__('shapely.geometry', fromlist=['box']).box(*bb)): continue
    by[e['m'][f["properties"]["u"]]].append((g, k[f["properties"]["u"]]))
out = []
for u, L in by.items():
    U = unary_union([g for g, _ in L]).buffer(0)
    for p in getattr(U, "geoms", [U]):
        if p.area < 1e-9: continue
        c = 4 * math.pi * p.area / p.length ** 2
        if (c < 0.12 and p.area < 1.0) or p.area < 0.002:
            keys = collections.Counter(kk for g, kk in L if g.intersects(p))
            out.append((round(c, 3), round(p.area, 3), e['u'][u][0], keys.most_common(2), round(p.representative_point().x, 2), round(p.representative_point().y, 2)))
for r in sorted(out): print(*r)
print(len(out), "lascas")
