"""python3 bordas.py bNN-formas.json ANO 'regex': onde fica cada forma do nome naquele ano (centro, caixa, área km²)"""
import json,sys,re
from shapely.geometry import Polygon
from shapely.ops import unary_union
import math
y=int(sys.argv[2]); q=re.compile(sys.argv[3])
F=json.load(open(sys.argv[1])); F=F if isinstance(F,list) else F.get('formas',F)
print(type(F).__name__,len(F))
for r in F:
    if r['y0']<=y<=r['y1'] and q.search(r['n']):
        P=unary_union([Polygon([(a/100,b/100) for a,b in x[0]]).buffer(0) for x in r['p']]); print(r['n'],r['y0'],r['y1'],r['e'][:40],[round(v,2) for v in P.bounds],round(P.area*12364*math.cos(math.radians(P.centroid.y))),'km²')
