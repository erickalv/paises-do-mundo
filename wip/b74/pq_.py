"""Prova do bloco 1635-1649: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades46.py [b46-formas.json]"""
import json,re,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b46-formas.json')); S=[s for s in S if any(1 for p in s['p'])]
for s in S: s['b']=[(min(q[0] for q in p[0])-20,min(q[1] for q in p[0])-20,max(q[0] for q in p[0])+20,max(q[1] for q in p[0])+20) for p in s['p']]
import pickle; E=pickle.load(open('bloco.pkl','rb'))[1]; V={}
def nome(s,y): return next(n for a,b,n in E[s['e']]['nomes'] if a<=y<=b)
def quem(lo,la,y):
    r=p_=None; x,z=lo*100,la*100
    for s in S:
        if s['y0']<=y<=s['y1'] and any(b[0]<x<b[2] and b[1]<z<b[3] for b in s['b']):
            d=min(shape({'type':'Polygon','coordinates':p}).buffer(0).distance(Point(x,z)) for p in s['p'])
            if d==0: r=nome(s,y)
            elif d<1.5: p_=nome(s,y)
    r=r or p_   # a forma que contém o ponto; na falta dela, uma a menos de 1,5 km (porto na linha da costa)
    if r: return r
    if y not in V: V[y]=comp.atual(y)
    A,u=V[y]; i=int((90-la)*10); j=int((lo+180)*10)
    for d in((0,0),(0,1),(1,0),(0,-1),(-1,0),(1,1),(-1,-1),(1,-1),(-1,1)):
        k=A[i+d[0],j+d[1]]
        if k: return '*'+str(u[k-1][0])
    return '-'
# cidade lon lat | ano: começo do nome esperado (várias possibilidades com /)

P=dict(Agartala=(91.28,23.83),Kailashahar=(92.0,24.33),Comilla=(91.18,23.46),Osorno=(-73.14,-40.57),PuertoVaras=(-72.98,-41.3),Caconda=(15.06,-13.74),Quilengues=(14.08,-14.08),Kohima=(94.1,25.67))
bb=[(v[0]*100,v[1]*100) for v in P.values()]
S=[s for s in S if any(b[0]<x<b[2] and b[1]<z<b[3] for b in s['b'] for x,z in bb)]
for n,(x,z) in P.items():
    ant=None
    for y in [1500,1600,1618,1635,1649,1650,1660,1680,1682,1690,1700,1720,1740,1760,1761,1763,1780,1792,1793,1800,1820,1850,1870,1900,1930]:
        q=quem(x,z,y)
        if q!=ant: print(n,y,q)
        ant=q
