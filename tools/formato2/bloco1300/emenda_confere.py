"""continuidade 1839 -> 1840: o que muda de dono de um ano para o outro, em km2 (deve ser só o que a história mudou)"""
import pickle,sys
from shapely.strtree import STRtree
from shapely.ops import unary_union
from zonas import km2
F,E=pickle.load(open('bloco.pkl','rb')); n=lambda f:E[f['e']]['nomes'][-1][2]; a,b=int(sys.argv[1]),int(sys.argv[2])
def mapa(y):
    S=[f for f in F if f['y0']<=y<=f['y1']]; T=[f for f in S if f['z']]; topo=unary_union([f['g'].buffer(0) for f in T]) if T else None; o=[(n(f),f['g'].buffer(0)) for f in T]
    for f in S:
        if not f['z']: o.append((n(f),f['g'].buffer(0).difference(topo) if topo else f['g'].buffer(0)))
    return o
A,B=mapa(a),mapa(b); T=STRtree([g for _,g in B]); R=[]
for x,g in A:
    for j in T.query(g,predicate='intersects').tolist():
        if B[j][0]!=x:
            i=g.intersection(B[j][1]).buffer(-.02)
            if not i.is_empty and km2(i)>1300: R.append((round(km2(i)),x,B[j][0]))
for r in sorted(R,reverse=True)[:70]: print(*r,sep=' | ')
