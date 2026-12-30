"""python3 formas_json.py bNN lon lat ANO…: como formas_em.py, mas lê bNN-formas.json uma forma de cada vez (pouca memória); a última da lista de cada ano é a que aparece"""
import sys
from shapely.geometry import Point,shape
from lejson import itens
b,x,y=sys.argv[1:4]; P=Point(float(x)*100,float(y)*100); A=[int(a) for a in sys.argv[4:]]; R=[]; v=0
def cx(c):
    if isinstance(c[0],(int,float)): yield c
    else:
        for q in c: yield from cx(q)
for o in itens(f'/home/user/{b}/{b}-formas.json'):
    if not v: print({k:(w if not isinstance(w,(list,dict)) else type(w).__name__) for k,w in o.items()}); v=1
    y0,y1=o.get('y0',o.get('a')),o.get('y1',o.get('b'))
    if not any(y0<=a<=y1 for a in A): continue
    g={'type':'MultiPolygon','coordinates':[q if isinstance(q[0][0],(list,tuple)) else [q] for q in o['p']]}
    l=list(cx(g['coordinates'])); X=[p[0] for p in l]; Y=[p[1] for p in l]
    if min(X)<=P.x<=max(X) and min(Y)<=P.y<=max(Y) and shape(g).contains(P): print(y0,y1,o.get('c'),o.get('e'),round(shape(g).area/1e4,4),str(o.get('f'))[:150])
