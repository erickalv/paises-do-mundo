"""Leva até a fronteira de verdade os Estados que a janela do piloto corta em linha reta.
python3 emenda.py FORMAS.json SAIDA.json
Só mexe nas formas que encostam na beira da janela sobre terra. O que falta vem da mesma fonte, no mesmo ano (Cliopatria; senão o
historical-basemaps do retrato vigente ou do seguinte; depois a Cliopatria do ano mais próximo em que o Estado
existe, até 60 anos; por fim o mapa atual do app, só até 1,5° além da beira).
Fora da janela há uma fonte só: a linha fica solta, menos na costa. Os Estados inteiramente de fora continuam no mapa atual."""
import collections, json, pickle, os, sys, numpy as np, shapely
from functools import lru_cache
from multiprocessing import Pool
from shapely import make_valid, set_precision
from shapely.geometry import MultiPolygon, Polygon, box, shape
from shapely.ops import unary_union
from grid import ASSETS, hist, le_fil3
from fontes import TAB, SNAPS, DL, PILOTO, X0, Y0, X1, Y1, JAN
from datas import _pol
FORA=box(-30,0,150,80); DENTRO=box(X0+.05,Y0+.05,X1-.05,Y1-.05); BEIRA=JAN.exterior
def terra():
    arq=f'{PILOTO}/land-fora.pkl'
    if os.path.exists(arq): return pickle.load(open(arq,'rb'))
    g=[shape(f['geometry']).buffer(0) for f in json.load(open(f'{DL}/admin1.geojson'))['features'] if f['geometry']]
    r=unary_union([x.simplify(.01).buffer(.02,quad_segs=1) for x in g if x.intersects(FORA)]).buffer(-.02,quad_segs=1).intersection(FORA)
    pickle.dump(r,open(arq,'wb')); return r
def fontes_fora():
    c=collections.defaultdict(list); h=collections.defaultdict(list)
    for p,g in pickle.load(open(f'{PILOTO}/eu.pkl','rb')):
        if p['Type']=='POLITY' and (e:=TAB.de_clio(p['Name'])): c[e].append((p['FromYear'],p['ToYear'],g))
    for sy in SNAPS:
        for f in json.load(open(f'{DL}/hb/world_{sy}.geojson'))['features']:
            n=f['properties'].get('NAME')
            if n and (e:=TAB.de_hb(n,sy)): h[e].append((sy,shape(f['geometry'])))
    return c,h
@lru_cache(1)
def tris():
    d=collections.defaultdict(list)
    for u,t in le_fil3(f'{ASSETS}/hist/f1900.bin'):
        if t[:,:,0].max()>-20 and t[:,:,0].min()<100 and t[:,:,1].max()>10: d[u].append(t)
    return d
@lru_cache(2000)
def unidade(u): return shapely.union_all(shapely.make_valid(shapely.polygons(np.concatenate(tris()[u])))).buffer(.01,quad_segs=1) if u in tris() else Polygon()
@lru_cache(2000)
def do_app(e,y):
    era=next(x for x in hist()['eras'] if x['y0']<=y<=x['y1']); ids={i for i,u in enumerate(era['u']) if u[0] and TAB.de_app(u[0])==e}
    return unary_union([unidade(k) for k,i in enumerate(era['m']) if i in ids])
def beira(g): return _lin(g.boundary.intersection(BEIRA.buffer(.05)))
def _lin(g): return unary_union([x for x in getattr(g,'geoms',[g]) if x.length>.11]) if not g.is_empty else g
def poligonos(s): return _pol(make_valid(MultiPolygon([Polygon(p[0],p[1:]) for p in s['p']])))
def cresce(s):
    g=shapely.transform(poligonos(s),lambda c:c/100); b=beira(g)
    if b.is_empty or b.length<.1: return [s],0,None
    e=s['e']; clio=C.get(e,[]); hb=H.get(e,[])
    lim=sorted({s['y0'],*(v for a,z,_ in clio for v in(a,z+1) if s['y0']<v<=s['y1']),*(v for v in SNAPS if s['y0']<v<=s['y1'])}); partes=[]; resto=0.
    for a,z in zip(lim,[*(v-1 for v in lim[1:]),s['y1']]):
        ant=max(x for x in SNAPS if x<=a); prox=min((x for x in SNAPS if x>a),default=ant); vivos=[q for y0,y1,q in clio if y0<=a<=y1]
        perto=sorted((min(abs(y0-a),abs(y1-a)),k) for k,(y0,y1,_) in enumerate(clio))
        cand=[vivos,[q for y,q in hb if y==ant],[q for y,q in hb if y==prox],[clio[k][2] for d,k in perto[:1] if d<=60],None]
        falta=b; add=[]; usa=[]
        for nivel,l in enumerate(cand):
            if falta.is_empty or falta.length<.3: break
            # o mapa atual segue os países de hoje: dele só vale um palmo além da beira
            for q in [do_app(e,a).intersection(falta.buffer(1.5))] if l is None else l:
                q=_pol(make_valid(q).intersection(FORA).difference(DENTRO)); novo=[p for p in getattr(q,'geoms',[q]) if not p.is_empty and p.distance(falta)<.06]
                if novo: add+=novo; usa.append(nivel)
            if add: falta=_lin(falta.difference(unary_union(add).buffer(.12)))
        resto+=falta.length*(z-a+1); k=tuple(x.wkb for x in add)
        if partes and partes[-1][2]==k: partes[-1][1]=z
        else: partes.append([a,z,k,add])
    velho={}
    for pg,kp in zip(s['p'],s['k']):
        for r,k in zip(pg,kp):
            solta=False; troca=set(k)
            for i,(u,v) in enumerate(zip(r,r[1:])):
                if i in troca: solta=not solta
                velho[frozenset((tuple(u),tuple(v)))]=solta
    out=[]
    for a,z,_,add in partes:
        if not add: out.append(dict(s,y0=a,y1=z)); continue
        x=_pol(make_valid(unary_union(add).intersection(L)).simplify(.02))
        u=_pol(set_precision(unary_union([g,x.buffer(.015,quad_segs=1)]),.01)); P=[];K=[]
        for pg in getattr(u,'geoms',[u]):
            if pg.area<.004: continue
            rr=[];kk=[]
            for n,r in enumerate([pg.exterior,*pg.interiors]):
                if n and Polygon(r).area<.003: continue   # frestas na emenda
                q=[]
                for c in r.coords:
                    w=[round(c[0]*100),round(c[1]*100)]
                    if not q or q[-1]!=w: q.append(w)
                if len(q)<4: continue
                m=np.array(q)/100; m=(m[1:]+m[:-1])/2; dc=np.full(len(m),9.); (i,_),d=T.query_nearest(shapely.points(m),return_distance=True,all_matches=False,max_distance=1); dc[i]=d
                st=[velho.get(frozenset((tuple(u0),tuple(v0))),bool(dc[j]>.08)) for j,(u0,v0) in enumerate(zip(q,q[1:]))]
                kk.append([j for j,(x0,x1) in enumerate(zip([False,*st],st)) if x0!=x1]); rr.append(q)
            if rr: P.append(rr); K.append(kk)
        out.append(dict(s,y0=a,y1=z,p=P,k=K,x=1))
    return out,resto,(e,s['y0'],s['y1'],s['f'],max(usa,default=None))
L=terra(); C,H=fontes_fora()
_s=np.array([(u,v) for p in getattr(L,'geoms',[L]) for r in [p.exterior,*p.interiors] for u,v in zip(r.coords,r.coords[1:])]); T=shapely.STRtree(shapely.linestrings(_s))
if __name__=='__main__':
    S=json.load(open(sys.argv[1])); out=[]; sobra=collections.Counter()
    with Pool(4) as p:
        for l,r,q in p.imap(cresce,S,chunksize=16):
            out+=l
            if r: sobra[q]+=round(r)
    # restos de recorte com menos de 0,005 grau² (uns 50 km²) não chegam a aparecer
    out=[s for s in out if poligonos(s).area/1e4>=.005]
    for i,s in enumerate(out): s['id']=i
    json.dump(out,open(sys.argv[2],'w'),separators=(',',':'),ensure_ascii=False)
    print(len(S),'->',len(out),'formas;',sum('x' in s for s in out),'levadas para fora da janela; sem fonte do lado de fora (graus × anos):',sobra.most_common(25))
