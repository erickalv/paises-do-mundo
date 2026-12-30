"""Escolhe os nomes cujo chão difere do mapa atual e grava bloco.pkl"""
import comp,unicodedata,time,shapely
T0=time.time()
from rasterio.features import rasterize
from scipy import ndimage as nd
slug=lambda n:'c-'+re.sub('[^a-z0-9]+','-',unicodedata.normalize('NFKD',n.lower()).encode('ascii','ignore').decode()).strip('-')
# zona com o mesmo nome de um país do ano: entra na divisão, sem linha no meio
Z2=[]
for z in Z:
    fica=[]
    for y in range(z[1],z[2]+1):
        tem=z[0] not in SOLTA and any(n==z[0] for a in D[y] for n,_,_ in D[y][a])
        if tem: corta(y,' '.join(a for a in D[y] if any(g.intersects(z[3]) for _,g,_ in D[y][a])),z[3],z[0])
        else: fica.append(y)
    for y in fica:
        if Z2 and Z2[-1][0]==z[0] and Z2[-1][3] is z[3] and Z2[-1][2]==y-1: Z2[-1][2]=y
        else: Z2.append([z[0],y,y,*z[3:]])
# anos seguidos com a mesma forma
Z3=[]
for z in sorted(Z2,key=lambda z:(z[0],z[1])):
    u=next((u for u in Z3 if u[0]==z[0] and u[2]==z[1]-1 and u[3].symmetric_difference(z[3]).area<min(.02*max(z[3].area,1e-9),.004)),None)
    if u: u[2]=z[2]
    else: Z3.append(z)
print('zonas',round(time.time()-T0),flush=True)
FICA_VELHO=set()
FORCA=set()
MOT=collections.defaultdict(list); P={}; usa=collections.defaultdict(set)
for y in ANOS:
    N=collections.defaultdict(list)
    for a,L in D[y].items():
        if a in FICA_VELHO: continue
        for n,g,_ in L:
            if n and not g.is_empty: N[n].append(g)
    P[y]=N; ix={n:i+1 for i,n in enumerate(N)}; inv={i:n for n,i in ix.items()}
    M=rasterize([(g,ix[n]) for n,l in N.items() for g in l],(comp.H,comp.W),transform=comp.T,fill=0,dtype='int32')
    A,u=comp.atual(y); lut=np.array([0]+[ix.get(x[0],-1) if x[0] else 0 for x in u]); O_=lut[A]
    dif=(M!=O_)&(M>0)&(A>0)&(O_!=0); dif=nd.binary_opening(dif,np.ones((2,2))); lab,k=nd.label(dif); ar=np.bincount(lab.ravel(),comp.CELL.ravel()); ok=ar>400; ok[0]=False; m=ok[lab]
    k2=M[m].astype(np.int64)*10000+O_[m]+1; v,iv=np.unique(k2,return_inverse=True); w=np.bincount(iv,comp.CELL[m])
    for x,q in zip(v.tolist(),w): MOT[inv[x//10000],inv.get(x%10000-1,'fora')].append((y,round(q)))
    for i in np.unique(M[m]): usa[inv[int(i)]].add(y)
    for i in np.unique(O_[m]):
        if i>0: usa[inv[int(i)]].add(y)
    vazio=np.array([0]+[0 if x[0] else 1 for x in u])[A]==1; w=np.bincount(M[vazio&(M>0)],comp.CELL[vazio&(M>0)],minlength=len(ix)+1)   # terra que o mapa atual deixa sem nome
    for i in np.nonzero(w>2000)[0]: usa[inv[int(i)]].add(y)
    for n in N:
        if n not in ERAS[y] or (n,y) in FORCA: usa[n].add(y)
# Estado pequeno (menos de 5.000 km²) ao lado de um vizinho redesenhado: também precisa de forma, senão a do vizinho o cobre
for y in ANOS:
    U=[g for n in P[y] if y in usa.get(n,()) for g in P[y][n]]; arv=shapely.STRtree(U)
    for n in P[y]:
        if y not in usa.get(n,()) and sum(km2(g) for g in P[y][n])<5000 and any(len(arv.query(g,predicate='dwithin',distance=.03)) for g in P[y][n]): usa[n].add(y)
print('escolha',round(time.time()-T0),flush=True)
FORMAS=[]; _u={}
def junta_pecas(l):
    if len(l)==1: return pol(l[0])
    import shapely
    g=pol(shapely.union_all([make_valid(x) for x in l],grid_size=1e-4)); return pol(unary_union([Polygon(p.exterior,[r for r in p.interiors if Polygon(r).area>2e-4]) for p in partes(g)]))   # frestas entre peças
for n in usa:
    anos_n=[y for y in ANOS if n in P[y]]; at=None
    for y in anos_n:
        k=tuple(sorted(id(g) for g in P[y][n]))
        if k not in _u: _u[k]=junta_pecas(P[y][n])
        g=_u[k]
        if at and at['y1']==y-1 and (at['g'] is g or at['g'].symmetric_difference(g).area<1e-4*g.area): at['y1']=y; continue
        at=dict(e=slug(n),y0=y,y1=y,g=g,f='Natural Earth 10m + OpenHistoricalMap (partição do mundo do ano)',c=2,z=0); FORMAS.append(at)
for n,a,b,g,c,f in Z3: FORMAS.append(dict(e=slug(n),y0=a,y1=b,g=g,f=f,c=c,z=1)); usa[n]|=set(range(a,b+1))
NOMES={slug(n):n for n in usa}; assert len(NOMES)==len(usa)
