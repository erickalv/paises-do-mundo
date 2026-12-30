"""A estepe ao sul de Moscou: o mapa atual do app e o OpenHistoricalMap a dão a Moscou muito antes dos fortes russos.
Aqui a terra que Moscou (e Riazã) ainda não tinha passa a Campos Selvagens, à Grande Horda Nogai, ao Canato de Cazã e aos cossacos do Don.
Limites: Cliopatria (retratos de 1530, 1565, 1590 e 1620) e as datas de fundação dos fortes na Wikipedia; linha solta, sem limite combinado."""
from shapely.geometry import Polygon
from shapely.ops import unary_union
MOSCOU={'Grão-Principado de Moscou','Czarado da Rússia','Grão-Principado de Riazã','Principado de Riazã'}
CAM,NOG,CAZ,DON='Campos Selvagens (estepe)','Grande Horda Nogai','Canato de Cazã','Cossacos do Don'
# curso do Volga, de Simbirsk a Svetly Yar
VOLGA=[(48.4,54.4),(48.65,53.75),(49.4,53.47),(50.05,53.25),(49.7,53.0),(48.6,53.1),(48.2,52.6),(47.75,52.05),(46.7,51.75),(46.05,51.5),(45.75,50.9),(45.42,50.05),(45.05,49.4),(44.7,48.85),(44.55,48.62),(44.85,48.42)]
faixa=lambda d:[(x-d,y) for x,y in VOLGA]
# limite sul da terra de Moscou, do rio Seim ao Volga, por período
L1=[(33.0,50.7),(35.3,50.9),(36.6,51.4),(36.9,52.4),(38.2,53.0),(39.6,53.4),(41.0,53.7),(42.6,54.0),(44.5,54.2),(46.4,54.3)]
SUL=[(1400,1585,L1),                                                                                              # Tula 1520, Shatsk 1552, Riajsk 1557
     (1586,1595,[(33.0,50.7),(35.3,50.9),(37.0,51.3),(38.3,51.5),(39.6,51.4),(39.8,52.3),(40.6,53.3),(42.6,53.8),(44.5,54.1),(46.4,54.3)]),   # Livny, Voronezh, Kursk 1586
     (1596,1635,[(33.0,50.5),(36.0,50.4),(37.0,50.4),(38.2,50.7),(39.3,51.1),(39.8,51.6),(40.0,52.4),(40.8,53.2),(42.6,53.8),(44.5,54.1),(46.4,54.3)]),   # Belgorod 1596
     (1636,1653,[(33.0,50.4),(36.2,50.3),(38.3,50.1),(39.4,50.7),(40.2,51.4),(41.8,52.2),(43.0,53.0),(45.2,53.5),(46.6,53.9)]),   # Tambov 1636, linha de Belgorod
     (1654,1670,[(33.0,50.4),(35.2,49.5),(37.2,49.3),(38.6,49.6),(39.8,50.4),(40.8,51.3),(42.6,52.2),(45.0,52.7),(46.2,53.0)])]   # Kharkiv 1654, Penza 1663
RIO=1556       # primeiro 31/dez com a margem direita do Volga toda russa (Astracã tomada em 1556)
def direita(y):
    l=next(l for a,b,l in SUL if a<=y<=b); v=faixa(0 if y<RIO else .55); v=[p for p in v if p[1]<l[-1][1]+.15]
    return Polygon(l+v+[(44.6,47.3),(41.5,47.3),(41.5,46.9),(33.0,46.9)]).buffer(0)
def esquerda(y):
    """margem esquerda: nogais até a fundação de Samara (1586), e até 1594 ao sul do rio Samara"""
    n=[(48.4,54.4),(50.5,54.4),(52.5,54.1),(54.0,53.4),(56.0,52.6),(59.5,52.3)] if y<1586 else [(50.05,53.1),(51.5,52.8),(53.5,52.4),(59.5,52.0)]
    v=[p for p in VOLGA if y<1586 or p[1]<53.05]; s=[(59.5,48.0),(53.0,46.0),(48.0,45.0),(46.5,47.0)] if y<RIO else [(59.5,48.45)]
    return Polygon(n+s+v[::-1]).buffer(0)
STAV=Polygon([(41.0,47.3),(46.0,47.3),(47.9,46.0),(47.9,43.2),(41.0,43.2)])      # estepe do Kuma e do Manych
STAV2=Polygon([(41.0,47.3),(43.5,47.3),(45.5,45.0),(45.5,43.2),(41.0,43.2)])
CZ=Polygon([(46.1,56.15),(45.7,56.8),(46.5,57.3),(50.0,57.3),(52.6,56.4),(52.6,54.35),(48.4,54.35),(46.4,54.3),(46.6,54.9),(46.3,55.5)])   # a leste do Sura: chuvaches, mordvinos e maris
CZ2=CZ.intersection(Polygon([(45,56.2),(48.4,55.85),(48.9,55.3),(48.4,54.0),(60,54),(60,58),(45,58)]))      # em 1551 a margem direita (Sviyazhsk) já é russa
TDON=Polygon([(38.9,47.1),(38.4,47.9),(38.6,48.5),(39.4,49.0),(40.2,49.6),(41.2,50.3),(42.4,50.7),(43.6,50.3),(44.0,49.3),(44.0,48.4),(43.2,47.6),(42.2,46.95),(40.6,46.9),(39.6,47.0)])
def areas(y):
    o=[]
    if y<=1551: o.append((CZ if y<1551 else CZ2,CAZ))
    if 1570<=y<=1670: o.append((TDON,DON))
    if y<=1594: o.append((esquerda(y),NOG))
    if y<=1629: o.append((STAV if y<RIO else STAV2,NOG))
    if y<=1670: o.append((direita(y),CAM))
    return o
CORTES=(1551,1552,RIO,1570,1586,1595,1596,1630,1636,1654,1671)
def estepe(B,E,_p,cria,a,b):
    """B: formas (c-) por ano; cria(nome) devolve a chave da entidade. Muda B no lugar e devolve os anos de cada governo"""
    a=max(a,1400)                      # antes de 1400 as zonas de cada bloco já desenham a estepe da Horda
    if a>b: return {}
    nome=lambda f:E[f['e']]['nomes'] if f['e'] in E else []
    ehm=lambda f:f['e'][:2]=='c-' and not f['z'] and any(n in MOSCOU for _,_,n in nome(f))
    c=sorted({a,b+1}|{x for x in CORTES if a<x<=b}|{x for f in B if ehm(f) for x in (f['y0'],f['y1']+1) if a<x<=b}); anos={}
    alvo={n:cria(n) for n in (CAM,NOG,CAZ,DON) if any(n==k for x in c[:-1] for _,k in areas(x))}
    def parte(f,y0,y1):
        for m,n in ((f['y0'],y0-1),(y1+1,f['y1'])):
            if m<=n: B.append(dict(f,y0=m,y1=n))
        f.update(y0=max(f['y0'],y0),y1=min(f['y1'],y1))
    for y0,y1 in zip(c,c[1:]):
        y1-=1; ganho={}
        for f in [f for f in B if ehm(f) and f['y0']<=y0<=f['y1']]:
            parte(f,y0,y1); g=f['g'].buffer(0)
            for ar,n in areas(y0):
                q=g.intersection(ar)
                if q.area>1e-4: ganho.setdefault(n,[]).append(q); g=g.difference(ar)
            f['g']=_p(g)
        if 1570<=y0<=1670:   # os cossacos do Don também tiram terra dos Campos Selvagens
            for f in [f for f in B if f['e']==alvo[CAM] and f['y0']<=y0<=f['y1']]:
                parte(f,y0,y1); q=f['g'].buffer(0).intersection(TDON)
                if q.area>1e-4: ganho.setdefault(DON,[]).append(q); f['g']=_p(f['g'].buffer(0).difference(TDON))
        for n,G in ganho.items():
            e=alvo[n]; G=unary_union([q.buffer(.002) for q in G]); T=[f for f in B if f['e']==e and not f['z'] and f['y0']<=y1 and f['y1']>=y0]; falta=set(range(y0,y1+1))
            for f in T: parte(f,y0,y1); f['g']=_p(unary_union([f['g'].buffer(0),G]).buffer(.004).buffer(-.004)); f['c']=0; falta-=set(range(f['y0'],f['y1']+1))
            while falta:
                m=min(falta); k=m
                while k+1 in falta: k+=1
                B.append(dict(y0=m,y1=k,c=0,z=0,e=e,g=_p(G),f='Cliopatria + datas dos fortes (Wikipedia)')); falta-=set(range(m,k+1))
            anos.setdefault(n,set()).update(range(y0,y1+1))
    B[:]=[f for f in B if not f['g'].is_empty]
    return anos
