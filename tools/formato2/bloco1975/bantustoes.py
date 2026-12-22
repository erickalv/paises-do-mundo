"""Bantustões 'independentes' (Transkei, Bophuthatswana, Venda, Ciskei) a partir do mapa do Commons (CC BY-SA 4.0).
O mapa é posto no lugar pelo contorno da África do Sul + Namíbia (Natural Earth): ajuste de 3º grau por pontos mais próximos -> bantustoes.json"""
import json,numpy as np
from scipy.spatial import cKDTree
from shapely.geometry import Polygon,mapping,Point
from shapely.ops import unary_union
from shapely import make_valid
from zonas import paises,km2
NE=paises(); E=json.load(open('bant.json')); dom=unary_union([NE['ZAF'],NE['NAM']]).buffer(.001)
dom=max((p for p in dom.geoms),key=lambda p:p.area) if hasattr(dom,'geoms') else dom
def dens(r,s=.02):
    r=np.array(r.coords); o=[]
    for a,b in zip(r[:-1],r[1:]): n=max(1,int(np.hypot(*(b-a))/s)); o+=[a+(b-a)*i/n for i in range(n)]
    return np.array(o)
alvo=np.vstack([dens(dom.exterior)]+[dens(i) for i in dom.interiors if Polygon(i).area>.5])
pol=lambda e:make_valid(unary_union([make_valid(Polygon(s)) for s in e['subs'] if len(s)>3]))
img=unary_union([pol(e).buffer(1) for e in E]).buffer(-1); img=max(img.geoms,key=lambda p:p.area) if hasattr(img,'geoms') else img
src=np.vstack([dens(img.exterior,1.5)]+[dens(i,1.5) for i in img.interiors if Polygon(i).area>300]); print(len(alvo),len(src),'furos',[round(Polygon(i).area) for i in img.interiors])
def base(p,g):
    x=(p[:,0]-500)/500; y=(p[:,1]-440)/500; return np.stack([x**a*y**b for a in range(g+1) for b in range(g+1-a)],1)
b=dom.bounds; ib=img.bounds; T=lambda p:np.c_[b[0]+(p[:,0]-ib[0])/(ib[2]-ib[0])*(b[2]-b[0]),b[3]-(p[:,1]-ib[1])/(ib[3]-ib[1])*(b[3]-b[1])]
K=np.array([np.cos(np.radians(27)),1]); arv=cKDTree(alvo*K); q=T(src)
for it in range(120):
    g=1 if it<30 else 2 if it<70 else 3; d,i=arv.query(q*K); ok=d<max(np.quantile(d,.9),.02); M=np.linalg.lstsq(base(src[ok],g),alvo[i[ok]],rcond=None)[0]; q=base(src,g)@M
d=arv.query(q*K)[0]*111; print('erro km: mediana',d.__class__ and np.round(np.quantile(d,[.5,.9,.98]),1))
tr=lambda e:make_valid(unary_union([make_valid(Polygon(base(np.array(s),3)@M)) for s in e['subs'] if len(s)>3]))
G={'transkei':[10,11],'ciskei':[9],'venda':[25,26],'bop':list(range(27,37))}; R={}; za=NE['ZAF']
for k,L in G.items():
    g=unary_union([tr(E[i]).buffer(.012) for i in L]).buffer(-.004).simplify(.004); perto=g.buffer(.06).intersection(za).difference(g); costa=za.boundary
    # faixas finas entre a forma e a costa/fronteira ficam com ela
    tiras=[p for p in getattr(make_valid(za.difference(g)).intersection(g.buffer(.08)),'geoms',[]) if p.geom_type=='Polygon' and p.area<.05 and p.intersects(costa)]
    g=make_valid(unary_union([g,*tiras]).buffer(.003).intersection(za)); g=unary_union([p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon' and p.area>.0008]); R[k]=mapping(g); print(k,round(km2(g)),'km²',[round(v,2) for v in g.bounds])
json.dump(R,open('bantustoes.json','w'))
cid={'transkei':[('Mthatha',-31.589,28.784),('Butterworth',-32.33,28.15),('Lusikisiki',-31.36,29.58)],'ciskei':[('Bisho',-32.848,27.438),('Zwelitsha',-32.93,27.43)],'venda':[('Thohoyandou',-22.95,30.483)],'bop':[('Mmabatho',-25.85,25.63),('Ga-Rankuwa',-25.617,27.983),('Taung',-27.53,24.78),('Thaba Nchu',-29.2,26.833)]}
fora=[('East London',-33.015,27.9),('King William',-32.87,27.39),('Mafikeng velha',-25.865,25.644),('Pretoria',-25.746,28.188),('Louis Trichardt',-23.05,29.9),('Rustenburg',-25.667,27.25),('Port St Johns?',-31.63,29.53)]
from shapely.geometry import shape
for k,L in cid.items(): print(k,[(n,shape(R[k]).contains(Point(o,a)) or round(shape(R[k]).distance(Point(o,a))*111,1)) for n,a,o in L])
for n,a,o in fora: print(n,[k for k in R if shape(R[k]).contains(Point(o,a))])
