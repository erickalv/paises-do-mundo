"""Pontos de controle (cidade, facção) -> polígonos de cada facção dentro do país.
Cada célula (0,02°) fica com a facção dos pontos mais perto (voto dos 3 mais próximos, peso 1/d²); manchas pequenas somem.
zona(pais, pontos, faccoes) -> {faccao: geometria}"""
import json,re,functools,numpy as np
from scipy.spatial import cKDTree
from scipy import ndimage
from rasterio.features import rasterize,shapes
from rasterio.transform import from_origin
from shapely.geometry import shape,Point
from shapely.ops import unary_union
from shapely import make_valid
P=.02
def cor(m):
    """cor da marca = quem controla; None = disputada, sem cidade ou só enfeite"""
    m=m.strip("'\" ").lower()
    if re.search(r'anim|ctl2|arc|circle|pass|4x4dot|overlay|crossed|stable_opp_jan|roundel|siege|battle|\.png$(?<!icon\.png)',m): return None
    if m.startswith(('m.','mk.')): return m.split('.')[1]
    c=re.findall(r'red|lime|green|black|yellow|grey|gray|blue|teal|purple|orange|brown|white|pink|maroon|olive|cyan|magenta|violet',m)
    return c[0].replace('gray','grey') if c else None
@functools.lru_cache(1)
def paises():
    d=json.load(open('/home/user/b21/ne/ne_10m_admin_0_countries.geojson')); return {f['properties']['ADM0_A3']:make_valid(shape(f['geometry'])) for f in d['features']}
def zona(dom,pts,minkm2=250,suav=2,alcance=None,P=P):
    """pts: [(lat,lon,faccao)]; dom: polígono; alcance: {faccao: km} além do qual a facção não vale (vira 'gov')"""
    x0,y0,x1,y1=dom.bounds; W,H=int((x1-x0)/P)+3,int((y1-y0)/P)+3; T=from_origin(x0-P,y1+P,P,P)
    M=rasterize([(dom,1)],(H,W),transform=T,all_touched=True).astype(bool); F=sorted({p[2] for p in pts}); f=np.array([F.index(p[2]) for p in pts]); la0=np.radians((y0+y1)/2)
    xy=np.array([(p[1]*np.cos(la0),p[0]) for p in pts])*111.32; l,c=np.nonzero(M)
    q=np.c_[(x0-P+(c+.5)*P)*np.cos(la0),y1+P-(l+.5)*P]*111.32; k=min(3,len(pts)); d,i=cKDTree(xy).query(q,k=k); d=d.reshape(-1,k); i=i.reshape(-1,k)
    V=np.zeros((len(F),H,W),'f4'); w=1/(d+1)**2
    for j in range(k): V+=np.bincount(np.ravel_multi_index((f[i[:,j]],l,c),V.shape),w[:,j],V.size).reshape(V.shape)
    s=V.sum(0); V/=np.where(s>0,s,1); V=np.array([ndimage.gaussian_filter(v,suav) for v in V]); A=V.argmax(0)
    if alcance:
        for a,km in alcance.items():
            if a not in F: continue
            t=cKDTree(xy[f==F.index(a)]).query(q)[0]; g=np.zeros((H,W),bool); g[l,c]=t>km; A[(A==F.index(a))&g]=F.index('gov')
    cel=(P*111.32)**2*np.cos(la0); B=A.copy()
    for a in range(len(F)):   # manchas pequenas passam para a facção em volta
        L,n=ndimage.label((A==a)&M)
        if not n: continue
        S=np.bincount(L.ravel())*cel; pq=S<minkm2; pq[0]=False; B[pq[L]]=-1
    if (B<0).any(): ix=ndimage.distance_transform_edt((B<0)|~M,return_distances=False,return_indices=True); B=np.where((B<0),B[tuple(ix)],B)
    out={}; cru={}
    for a,n in enumerate(F):
        m=(B==a)&M
        if not m.any(): continue
        cru[n]=g=make_valid(unary_union([shape(z) for z,v in shapes(m.astype('uint8'),m,transform=T) if v])); g=g.buffer(P*1.5).buffer(-P*3).buffer(P*1.5).simplify(P*.8); g=make_valid(g)
        if not g.is_empty: out[n]=g
    # o alisamento come pontas estreitas da costa e da fronteira (Áden, por exemplo): voltam para quem as tinha
    tudo=unary_union(list(out.values())); beira=dom.boundary.buffer(P*1.5)
    for n in out:
        r=cru[n].difference(tudo); r=[p for p in getattr(r,'geoms',[r]) if p.geom_type=='Polygon' and p.area>P*P and p.intersects(beira)]
        if r: out[n]=make_valid(unary_union([out[n],*r]).buffer(P*.2).buffer(-P*.2))
    return out
def km2(g):
    c=g.centroid; return g.area*111.32**2*np.cos(np.radians(c.y)) if not g.is_empty else 0
