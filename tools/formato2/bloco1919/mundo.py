"""Divide o mundo de cada ano (1919-1945) entre quem o governava: a linha é a do Natural Earth onde a fronteira da época é a de hoje
e a da fonte histórica onde não é. Assim nada pula em 1946 e nenhuma linha vem das províncias de hoje.
Para cada país de hoje, as formas da época que o cortam (a menor por cima) são separadas em miolos; a tira de até 2R graus ao longo
de uma fronteira é só diferença de desenho entre as fontes e vai para o vizinho com quem mais encosta."""
import json,pickle,collections,sys
from functools import lru_cache
from shapely import make_valid
from shapely.geometry import shape,box
from shapely.ops import unary_union
from shapely.strtree import STRtree
R=.035
partes=lambda g:[p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon' and not p.is_empty]
pol=lambda g:unary_union(partes(g)) if partes(g) else shape({'type':'Polygon','coordinates':[]})
def carrega_ne():
    out=[]
    for f in json.load(open('ne/ne_10m_admin_0_countries.geojson'))['features']:
        a=f['properties']['ADM0_A3']
        if a=='ATA': continue
        out.append((a,make_valid(shape(f['geometry']))))
    return out
def divide(C,pec):
    """C polígono; pec [(dono,forma)] do menor para o maior -> {dono: polígono}, None = sem fonte"""
    out=collections.defaultdict(list)
    for p in partes(C):
        resto=p; tiras=[]; miolo=collections.defaultdict(list)
        for d,g in [*pec,(None,None)]:
            if resto.is_empty: break
            q=pol(resto.intersection(g)) if g is not None else resto
            if q.is_empty: continue
            if g is not None: resto=pol(resto.difference(g))
            for c in partes(q):
                if c.area<1e-7: continue
                e=c.buffer(-R)
                if e.is_empty: tiras.append((d,c)); continue
                a=pol(c.intersection(e.buffer(R*1.15))); miolo[d].append(a)
                tiras+=[(d,t) for t in partes(c.difference(a)) if t.area>1e-7]
        if not miolo:   # ilha ou país pequeno: de quem tem a maior parte
            s=collections.Counter()
            for d,t in tiras: s[d]+=t.area
            if s: 
                d=max((k for k in s if k is not None),key=lambda k:s[k],default=None); d=d if d is not None and s[d]>.15*sum(s.values()) else None; out[d].append(p)
            else: out[None].append(p)
            continue
        if len(miolo)==1: out[next(iter(miolo))].append(p); continue
        L=[(d,m) for d,l in miolo.items() for m in l]
        for d,t in tiras:
            b=t.buffer(.0004); d2=max(L,key=lambda x:(b.intersection(x[1].boundary).length if b.intersects(x[1]) else -x[1].distance(t)))[0]; miolo[d2].append(t)
        for d,l in miolo.items(): out[d].append(unary_union([x.buffer(1e-6) for x in l]))
    return {d:unary_union(l) for d,l in out.items()}
