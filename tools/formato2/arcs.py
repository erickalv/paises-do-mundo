import json, zlib, pickle
from shapely.geometry import shape, box, mapping, Polygon, MultiPolygon
from shapely.ops import unary_union
from shapely import make_valid
import topojson as tp
d=json.load(open('eu-merged.json'))
def geom(s):
    polys=[]
    # anéis: primeiro de cada polígono é exterior; reconstruir por orientação não é trivial, usar buffer(0) da união
    rings=[Polygon([(a/100,b/100) for a,b in r]) for r in s['r']]
    g=None
    ext=[r for r in rings if r.exterior.is_ccw is not None]
    # tratar o maior como exterior e os demais contidos como furos, simplificado: união de exteriores menos furos
    acc=[];
    for r in sorted(rings,key=lambda r:-r.area):
        if acc and any(a.contains(r) for a in acc): 
            continue  # furo ignorado no experimento
        acc.append(r)
    return make_valid(unary_union([make_valid(a) for a in acc]))
for y in (1100,1200):
    act=[s for s in d if s['y0']<=y<=s['y1']]
    act.sort(key=lambda s:(s['c'],-geom(s).area))  # por prioridade: embaixo -> em cima
    parts=[];taken=None
    for s in reversed(act):  # em cima primeiro
        g=geom(s)
        g=make_valid(g)
        if taken is not None: g=make_valid(g).difference(taken)
        if g.is_empty: continue
        taken=g if taken is None else make_valid(taken.union(g))
        parts.append((s['n'],g))
    ind=sum(len(json.dumps(mapping(g),separators=(',',':'))) for n,g in parts)
    topo=tp.Topology([g for n,g in parts],prequantize=False)
    t=topo.to_json()
    tj=json.loads(t)
    narcs=len(tj['arcs']); npts=sum(len(a) for a in tj['arcs'])
    pts_ind=sum(len(r.coords) for n,g in parts for p in ([g] if g.geom_type=='Polygon' else g.geoms if g.geom_type=='MultiPolygon' else []) for r in [p.exterior,*p.interiors])
    print(y,'formas',len(parts),'contornos independentes: pontos',pts_ind,'| arestas compartilhadas: arcos',narcs,'pontos',npts)
