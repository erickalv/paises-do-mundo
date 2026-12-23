"""bloco.pkl -> bloco.pkl com as terras indígenas que os blocos de 1700 a 1869 davam a governos que só as reivindicavam (issue 62).

De onde vem cada povo: o próprio mapa do app (historical-basemaps), no ano ou, onde o app só mudava de dono no papel,
no último ano antes da reivindicação. A linha é refeita sem ângulos retos (média das células vizinhas) e sai tracejada (c=0): nenhum desses
povos tinha fronteira combinada. Até quando: o primeiro posto permanente, o tratado de cessão ou a ocupação de fato (tabelas abaixo e postos42.txt).
Grava também indig.pkl, com as terras de cada povo em 1700, para o bloco 1650-1699."""
import pickle,json,collections,os,sys,numpy as np,comp
from affine import Affine
from rasterio.features import rasterize,shapes
from scipy import ndimage as nd
from shapely.geometry import box,Point,LineString,shape,Polygon
from shapely.ops import unary_union
from shapely import get_parts,set_precision
# bloco0.pkl = bloco.pkl como a emenda42.py o deixou (indigenas.sh faz a cópia)
B,E=pickle.load(open('bloco0.pkl','rb')); nome=lambda f:E[f['e']]['nomes'][-1][2]
def pol(g): return unary_union([p for p in get_parts(g) for p in get_parts(p) if p.geom_type=='Polygon' and p.area>1e-6])
def km(x,y,r):   # círculo de r quilômetros
    a=np.linspace(0,2*np.pi,49)[:-1]; return Polygon([(x+r/111.3/np.cos(np.radians(y))*np.cos(t),y+r/111.3*np.sin(t)) for t in a])
def faixa(pts,r): return unary_union([Polygon(list(km(*a,r).exterior.coords)).union(km(*b,r)).convex_hull for a,b in zip(pts,pts[1:])])
# ---------------------------------------------------------------- postos e povoados (postos42.txt: nome|lon|lat|primeiro ano|último ano|km|artigo)
POSTOS=[l.rstrip('\n').split('|') for l in open('postos42.txt') if l.strip() and l[0]!='#']
def postos(reg,y,cresce=0,teto=0):
    g=[]
    for r,n,x,w,a,b,k,_ in POSTOS:
        a,b,k=int(a),int(b),int(k)
        if r==reg and a<=y<=b: g.append(km(float(x),float(w),max(k,min(teto,k+cresce*(y-a))) if cresce else k))
    return unary_union(g) if g else None
# ---------------------------------------------------------------- regiões
GN=('Luisiana','Nova Fran','Terra de Rupert','Estados Unidos','Vice-Reino da Nova Esp','Alta Luisiana','Acádia','Província de Quebec','Canadá (ocup','Alto Canadá','Baixo Canadá','Alto e Baixo','Província do Canadá','Territórios Árticos','México','República do México','Primeiro Império Mexicano','Deseret','Nova Escócia','Canadá','Território do Noroeste (postos','Território do Noroeste (lic','Colúmbia (postos')
GS=('Estado do Maranhão','Estado do Brasil','Estado do Grão','Vice-Reino do Brasil')
GA=('Nova Gales do Sul','Austrália','Victoria','Vitória (','Queensland','Terra de Van Diemen','Tasmânia')
SL=faixa([(-73.9,45.35),(-72.6,46.3),(-71.2,46.8),(-69.7,47.8),(-68.6,48.4)],45)           # vale do São Lourenço: senhorias, de Montreal a Rimouski
SLO=faixa([(-74.7,45.0),(-76.5,44.2),(-77.6,44.0)],40).union(faixa([(-79.1,43.2),(-79.9,43.2)],30))   # legalistas de 1784: Cornwall a Quinte, e Niágara
ILL=faixa([(-90.2,38.75),(-90.05,37.95),(-89.6,37.35)],45)                                   # País dos Ilinois: St. Louis, Ste. Genevieve, Kaskaskia, Cape Girardeau
def natNA(y,A,u,L,X,Y,G):
    """rótulo de cada célula: nome do povo, '' = fica com o governo, None = não é desta correção"""
    N=np.empty(A.shape,object); app=nomes(A,u); a60=APP60['NA']
    pov=~np.isin(app,list(GOVAPP(app))) & (app!='')
    n0=np.where(pov,app,'')
    ilha=ARTICO&(Y>60); rup=(G=='rup')|np.isin(app,[n for n in np.unique(app) if n.startswith(('Terra de Rupert','Território do Noroeste ('))]); ung=(X>-80)&(Y>50)&~ilha
    ant=np.where(rup&~ilha&((y<=1773)|(ung&(y<=1829))|((Y>=60)&(X<-80)&(y<=1820))),a60,'')
    n0=np.where((n0=='')&(ant!=''),ant,n0)
    ont=(G=='ont')&(X>-95.2)&(X<(-74.4 if y<=1762 else np.where(Y>46.3,-79.4,-76.5)))&(Y<52)
    n0=np.where((n0=='')&ont&((y<=1790)|((Y>=46.3)&(X<-80)&(y<=1849))),a60,n0)
    # nomes: onde o app só dizia 'Povos indígenas'
    gen=(n0=='Povos indígenas')&(X<-77.5)&(Y>41.5)&((X>-84.9)|(Y>47.5)); baia=((X+80.5)*.63)**2+(Y-51.6)**2<2.9**2   # crees da baía de James; ojíbuas e odawas nos Grandes Lagos
    n0=np.where(gen&baia,'Crees',np.where(gen,'Ojíbuas e odawas',n0))
    n0=np.where((n0=='Ojíbuas')&(X<-95.2),'Assiniboines',n0); n0=np.where((X<-80)&(n0=="T'atsaot'ine")&ilha,'',n0)
    vazio=(n0=='')&(a60=='')&~ilha&(X<-80)   # onde o mapa do app não tinha nome antes da carta de 1670
    n0=np.where(rup&~ilha&(Y>=65.3)&(X>-116)&(X<-80)&(y<=1869),'Inuítes',n0); n0=np.where(vazio&(Y>=48.9)&(Y<53.5)&(X>-116)&(X<-104)&(y<=1773),'Pés-Pretos',n0)
    n0=np.where(ilha&(y<=1879)&(Y<74.3),'Inuítes',n0)
    n0=np.where(ilha&(Y>=74.3)&(y<=1879),'-',n0)     # arquipélago ao norte do canal de Parry: sem habitantes
    if y>=1870: n0=np.where(ilha,n0,'')
    n0=np.where((n0=='Illinois (illiniwek)')&(Y>40.4)&(X<(-89.5 if y<=1803 else np.where(Y>42.6,-91.15,-90.7)))&(1734<=y<=1832),'Sauks e meskwakis',n0)   # depois das guerras dos fox com a França, até a compra de Black Hawk
    # leste do Mississippi depois de 1783 e nações já desenhadas pelos tratados: fica como está
    fora=np.isin(n0,['Shawnees','Eries','Cherokees','Nação Cherokee','Yuchi','Chickasaws'])|((n0=='Illinois (illiniwek)')&((X>-90.6)|(y>=1804)))
    return np.where(fora,'',n0)
def natSA(y,A,u,L,X,Y,G):
    app=nomes(A,u); pov=~np.isin(app,list(GOVAPP(app)))&(app!=''); return np.where(pov&(y<=1777),app,'')
def natAU(y,A,u,L,X,Y,G):
    a=APP60['AU']; t=(Y<-39.2); fim=np.where(t,1831,1869); n=np.where(y<=fim,a,''); return np.where(t&(n!=''),'Povos aborígenes da Tasmânia',n)
def guardaNA(y):
    g=[]
    if y<=1762: g+=[SL]
    if 1784<=y<=1790: g+=[SLO,SL]
    elif y>=1763: g+=[SL]
    if y<=1803: g+=[ILL]
    p=postos('NA',y); return unary_union(g+([p] if p else []))
MAR_AU=[1788,1791,1804,1813,1816,1821,1825,1827,1829,1833,1836,1839,1842,1847,1851,1855,1859,1863,1866]
def guardaAU(y): return postos('AU',max([m for m in MAR_AU if m<=y] or [1788]),5,140) if y>=1788 else None
from mundo import carrega_ne
NE=dict(carrega_ne()); _can=[p for p in get_parts(NE['CAN'])]; CONT=max(_can,key=lambda p:p.area)
REG=[*[('NA',(-141,24,-52,84),GN,natNA,guardaNA,r,2.6) for r in(range(1700,1764),range(1764,1822),range(1822,1880))],('SA',(-76,-35,-34,8),GS,natSA,lambda y:postos('SA',y),range(1700,1778),1.6),('AU',(112,-44,155,-10),GA,natAU,guardaAU,range(1788,1870),1.3)]
IX={id(f):i for i,f in enumerate(B)}
if len(sys.argv)>1: REG=[REG[int(sys.argv[1])]]   # uma parte por processo (0 a 4); sem argumento, junta todas
LIM=int(os.environ.get('LIM','0'))
GOVS=GN+GS+GA+('Treze','Colônias','Terra Nova','Nova Brunswick','Nova Escócia','Ilha','Flórida','República','Vice-Reino','Reino','Império','Província','Território','Canadá','Nova Caledônia','Colúmbia','Capitania','Demerara','Suriname','Guiana','América Russa','Cabo Norte','Governo','Audiência','Portugal','Espanha','Missões','Alto Peru','Texas','Companhia','Saint','Nova ','Disputad','None','Essequibo','Berbice','Île','Alta Calif','Colônia','Estado','Novo México','Segundo','Deseret','Fort','Zona','Condad','Principado')
def GOVAPP(a): return {n for n in np.unique(a) if n.startswith(GOVS)}
def nomes(A,u): return np.array(['']+[str(q[0] or '') for q in u],dtype=object)[A].astype(str)
NOVO=collections.defaultdict(list); IND1700=[]; TIRA={}
def ficha(n): return next((k for k,v in E.items() if k[:2]=='c-' and v['nomes'][-1][2]==n),None)
for rn,(x0,y0,x1,y1),GG,nat,guarda,ANOS,sig in (REG if len(sys.argv)>1 else []):
    c0,r0=[int(round(v)) for v in ~comp.T*(x0,y1)]; c1,r1=[int(round(v)) for v in ~comp.T*(x1,y0)]; T=comp.T*Affine.translation(c0,r0); W=(slice(r0,r1),slice(c0,c1)); bb=box(x0,y0,x1,y1)
    Yc,Xc=np.mgrid[0:r1-r0,0:c1-c0]; X=x0+(Xc+.5)*.1; Y=y1-(Yc+.5)*.1
    A,u=comp.atual(1787 if rn=='AU' else 1660); APP60={rn:nomes(A[W],u)}
    if rn=='NA': ARTICO=rasterize([(p,1) for p in _can if p is not CONT and p.centroid.y>60],X.shape,transform=T,fill=0,all_touched=True)>0
    a60=APP60[rn]; APP60[rn]=np.where(np.isin(a60,list(GOVAPP(a60))),'',a60)
    BR=[f for f in B if f['e'][:2]=='c-' and f['y0']<=ANOS[-1] and f['y1']>=ANOS[0] and f['g'].intersects(bb)]; gov=lambda f:nome(f).startswith(GG)
    # anos em que nada muda: nem o mapa novo, nem o do app, nem os postos
    corte=sorted({ANOS[0]}|{y for f in BR for y in(f['y0'],f['y1']+1)}|{e['y0'] for e in comp.grid.hist()['eras']}|({1763,1774,1784,1791,1804,1821,1830,1850,1870} if rn=='NA' else set())|(set(MAR_AU)|{1832} if rn=='AU' else set())|{int(p[k])+d for p in POSTOS if p[0]==rn and rn!='AU' for k,d in((4,0),(5,1))})
    corte=[y for y in corte if y in ANOS]; TR=unary_union([NE[c].intersection(bb) for c in {'NA':('CAN','USA'),'SA':('BRA',),'AU':('AUS',)}[rn]])
    ZN=None
    if rn=='NA':   # onde valia a carta da Companhia da Baía de Hudson e onde era Nova França, Quebec ou Alto Canadá no mapa novo de 1750
        ZN=np.full(X.shape,'',object)
        for t,p,y in(('ont',('Nova Fran',),1750),('ont',('Província de Q',),1785),('rup',('Terra de Rupert',),1750)):
            ZN[rasterize([(f['g'],1) for f in B if f['e'][:2]=='c-' and f['y0']<=y<=f['y1'] and nome(f).startswith(p)],X.shape,transform=T,fill=0)>0]=t
    vm={}; ops=collections.defaultdict(list); memR={}; memC={}; memP={}; memU={}; rot={}; nper=0; fant=[]; pares=None
    def suave(cl,I):
        """rótulos -> polígonos sem ângulos retos: média gaussiana de cada povo, com a célula três vezes menor"""
        H,Wd=I.shape; best=np.zeros((H*3,Wd*3),'int16'); R=np.zeros((H*3,Wd*3),'f4'); m=int(sig*4)+3
        for j,(sl) in enumerate(nd.find_objects(I+1,max_label=len(cl))):
            if sl is None: continue
            a0,a1,b0,b1=max(0,sl[0].start-m),min(H,sl[0].stop+m),max(0,sl[1].start-m),min(Wd,sl[1].stop+m)
            v=nd.zoom(nd.gaussian_filter((I[a0:a1,b0:b1]==j).astype('f4'),sig,mode='nearest'),3,order=1,grid_mode=True,mode='nearest'); w=(slice(a0*3,a1*3),slice(b0*3,b1*3))
            c=v>R[w]; best[w][c]=j; R[w][c]=v[c]
        V=collections.defaultdict(list)
        for g,v in shapes(best,mask=best>0,transform=T*Affine.scale(1/3)): V[int(v)].append(shape(g))
        o={cl[j]:pol(unary_union(g).simplify(.04).buffer(.15).buffer(-.3).buffer(.15)) for j,g in V.items()}; o={n:g for n,g in o.items() if not g.is_empty}; us=None
        for n in sorted(o,key=lambda n:o[n].area):   # sem sobreposição
            g=o[n]; o[n]=pol(g.difference(us)) if us is not None else g; us=g if us is None else us.union(g)
        return o
    for i,y in enumerate(corte):
        if LIM and y>LIM: break
        b=(corte[i+1] if i+1<len(corte) else ANOS[-1]+1)-1; S=[f for f in BR if f['y0']<=y<=f['y1']]; SG=[f for f in S if gov(f)]
        A,u=comp.atual(y); app=nomes(A[W],u); ka=hash(app.tobytes()); kr=(ka,)+tuple(y>=c for c in(1763,1774,1784,1791,1804,1821,1830,1832,1850,1870))
        if kr not in rot:
            N=nat(y,A[W],u,None,X,Y,ZN); cl=['']+sorted(set(N[A[W]>0].tolist())-{''}); I=np.zeros(X.shape,'int16')
            for j,n in enumerate(cl): I[N==n]=j
            I[A[W]==0]=-1; I=I[tuple(nd.distance_transform_edt(I<0,return_distances=False,return_indices=True))]; rot[kr]=(cl,I)
        cl,I=rot[kr]; k=(tuple(cl),I.tobytes())
        if k not in vm: vm[k]=suave(cl,I)
        q=guarda(y); kq=q.wkb if q is not None else b''
        # terra de governo que o mapa novo não desenha porque o mapa atual já a dá a ele (sem forma própria)
        kp=(tuple(sorted(id(f['g']) for f in S)),ka,1734<=y<=1832)
        if kp not in memP:
            M=rasterize([(f['g'],1) for f in S],X.shape,transform=T,fill=0)>0 if S else np.zeros(X.shape,bool); m=~M&np.isin(app,[n for n in np.unique(app) if n.startswith(GG)]); memP[kp]=None
            if rn=='NA' and 1734<=y<=1832: m|=~M&(app=='Illinois (illiniwek)')&(rot[kr][1]==(rot[kr][0].index('Sauks e meskwakis') if 'Sauks e meskwakis' in rot[kr][0] else -9))   # o mapa atual ainda diz Illinois a oeste do Mississippi
            if m.sum()>4:
                g=unary_union([shape(p) for p,v in shapes(m.astype('uint8'),mask=m,transform=T)]).buffer(.1).intersection(TR); us=[f['g'] for f in S if f['g'].intersects(g)]
                g=pol(g.difference(unary_union([x.buffer(0) for x in us]))) if us else pol(g); memP[kp]=dict(g=g,e=None,y0=y,y1=b); fant.append(memP[kp])
        F=SG+([memP[kp]] if memP[kp] else []); saiu=collections.defaultdict(list)
        for f in F:
            kc=(id(f['g']),k,kq)
            if kc not in memC:
                g=f['g'].buffer(0); P={n:h for n,h in vm[k].items() if h.intersects(g)}
                if q is not None: P={n:pol(h.difference(q)) for n,h in P.items()}
                if not P: memC[kc]=None
                else:
                    tudo=unary_union(list(P.values())); fica=pol(g.difference(tudo)); vai=pol(g.intersection(tudo))
                    # tiras e pontas que sobrariam ao governo entre o povo e a costa ou o vizinho: vão junto
                    sobra=[p for p in get_parts(fica) if (p.buffer(-.12).is_empty or p.area<.12) and p.distance(tudo)<.02 and not(q is not None and p.intersects(q))] if not vai.is_empty else []
                    JT=collections.defaultdict(list)
                    for p in sobra: n=min(P,key=lambda n:P[n].distance(p)); JT[n].append(p)
                    if sobra: fica=pol(fica.difference(unary_union(sobra).buffer(1e-4)))
                    h={n:unary_union([p for p in get_parts(pol(unary_union([x.intersection(vai),*JT[n]]))) if p.area>.04 or p.intersects(g.boundary)]) for n,x in P.items() if n!='-'}; memC[kc]=(fica,{n:x for n,x in h.items() if x.area>1e-3}) if vai.area>1e-4 else None
            r=memC[kc]
            if r is None: continue
            if f['e'] is not None: ops[id(f)].append((y,min(b,f['y1']),r[0]))
            for n,h in r[1].items(): saiu[n].append(h)
        for n,l in saiu.items():
            ku=tuple(sorted(map(id,l)))
            if ku not in memU: memU[ku]=l[0] if len(l)==1 else pol(unary_union([h.buffer(.0015) for h in l]))
            g=memU[ku]
            if NOVO[n] and NOVO[n][-1][1]==y-1 and NOVO[n][-1][2] is g: NOVO[n][-1]=(NOVO[n][-1][0],b,g)
            else: NOVO[n].append((y,b,g))
            if y==1700: IND1700.append((n,g))
    print(rn,len(corte),'cortes;',len(vm),'desenhos;',len(memC),'recortes',flush=True)
    pickle.dump(({IX[i]:l for i,l in ops.items()},dict(NOVO),IND1700),open(f'ind_{sys.argv[1]}.pkl','wb')); print('formas de governo cortadas',len(ops)); sys.exit()
OPS=collections.defaultdict(list)
for j in range(len(REG)):
    t,n,i=pickle.load(open(f'ind_{j}.pkl','rb')); IND1700+=i
    for k,l in t.items(): OPS[k]+=l
    for k,l in n.items(): NOVO[k]+=l
for i,l in OPS.items():   # tira dos governos
    f=B[i]; y=f['y0']; ped=[]
    for a,b,v in sorted(l,key=lambda t:t[0]):
        if y<a: ped.append([y,a-1,None])
        if ped and ped[-1][2] is v: ped[-1][1]=b
        else: ped.append([a,b,v])
        y=b+1
    if y<=f['y1']: ped.append([y,f['y1'],None])
    TIRA[i]=[dict(f,y0=a,y1=b,g=f['g'] if v is None else v,f=f['f'] if v is None or 'postos42' in f['f'] else f['f']+' + postos42.txt (Wikipedia)') for a,b,v in ped]
n0=len(B); B=[h for i,f in enumerate(B) for h in TIRA.get(i,[f]) if not h['g'].is_empty]; print('governos cortados',len(TIRA),'formas',n0,'->',len(B),flush=True)
# Natchitoches: posto francês de 1714 e depois da Luisiana espanhola e dos Estados Unidos; a linha da Nova Espanha passava por cima
_NT=km(-93.09,31.76,25); _NO=Point(-90.07,29.95); cs=sorted({1714,1821}|{y for f in B if f['e'][:2]=='c-' and (f['g'].contains(_NO) or nome(f).startswith(('Vice-Reino da Nova Esp','Terra neutra'))) for y in(f['y0'],f['y1']+1) if 1714<y<1821})
def parte(f,a,b):
    for y0_,y1_ in((f['y0'],a-1),(b+1,f['y1'])):
        if y0_<=y1_: B.append(dict(f,y0=y0_,y1=y1_))
    f.update(y0=max(a,f['y0']),y1=min(b,f['y1']))
for f in list(B):
    if f['e'][:2]=='c-' and f['y0']<=1820 and f['y1']>=1714 and nome(f).startswith(('Vice-Reino da Nova Esp','Terra neutra')) and f['g'].intersects(_NT): parte(f,1714,1820); f['g']=pol(f['g'].buffer(0).difference(_NT))
for f in list(B):
    if f['e'][:2]=='c-' and not f['z'] and f['y0']<=1820 and f['y1']>=1714 and f['g'].contains(_NO): parte(f,1714,1820); f['g']=pol(f['g'].buffer(0).union(_NT)); print('Natchitoches',f['y0'],f['y1'],nome(f))
# povoados no meio de terra que o mapa atual dá inteira a um povo: o governo que os tinha
for n,x,y,r,l in (('Salt Lake City',-111.89,40.76,70,((1847,1847,'México'),(1848,1867,'Estados Unidos'))),('Denver',-104.99,39.74,50,((1858,1867,'Estados Unidos'),))):
    for a,b,gv in l:
        e=next(k for k,v in E.items() if k[:2]=='c-' and v['nomes'][-1][2]==gv); B.append(dict(e=e,y0=a,y1=b,c=0,z=1,g=km(x,y,r),f='postos42.txt (Wikipedia: '+n+')'))
# ---------------------------------------------------------------- formas dos povos: junta com a forma que já existia no mesmo ano
ER={}
for p in ('b31','b32','b33','b34','b35','b36','b37','b38','b39','b40','b41','b42'):
    try: ER.update(pickle.load(open(f'/home/user/{p}/eras.pkl','rb')))
    except FileNotFoundError: pass
FONTE='mapa do app (historical-basemaps), linha refeita em indigenas42.py'
NOVAS={'Inuítes':('Povos indígenas','povos inuítes, sem governo europeu até a transferência das ilhas ao Canadá (1880)','Inuit')}
def cobre(v,anos):
    """estende bandeira, dono, forma de Estado e religião da ficha aos anos novos"""
    for k in('band','t','dono','r'):
        s=v.get(k)
        if not s: continue
        s=sorted([list(x) for x in s]); o=[]
        for x in s:
            if o and x[0]>o[-1][1]+1: o[-1][1]=x[0]-1
            o.append(x)
        o[0][0]=min(o[0][0],anos[0]); o[-1][1]=max(o[-1][1],anos[1]); v[k]=o
for n,l in sorted(NOVO.items()):
    e=ficha(n); l.sort(key=lambda t:t[0]); an=(l[0][0],max(b for _,b,_ in l))
    if e is None:
        e='c-'+__import__('re').sub('[^a-z0-9]+','-',__import__('unicodedata').normalize('NFD',n).encode('ascii','ignore').decode().lower()).strip('-'); assert e not in E,(n,e)
        y=min((z for z in ER if n in ER[z]),default=None)
        if n in NOVAS: t,sit,art=NOVAS[n]; E[e]=dict(nomes=[[-9999,9999,n]],sit=sit,fontes=['Wikipedia: '+art],band=None,t=[[*an,t]],forma=None)
        else:
            b,d=(ER[y][n][:2] if y else (None,None)); E[e]=dict(nomes=[[-9999,9999,n]],sit='',dono=[[*an,d]] if d else [],fontes=['nome do mapa atual do app'],band=[[*an,b]] if b else None,t=[[*an,'Povos indígenas']],forma=None)
        E[e]['r']=[[*an,'Religiões tradicionais']]; print('ficha nova',n,an,'no app' if y else '')
    cobre(E[e],an)
    velhas=[f for f in B if f['e']==e and f['y0']<=an[1] and f['y1']>=an[0]]; outras=[f for f in velhas if f['z']]; velhas=[f for f in velhas if not f['z']]
    ids={id(f) for f in velhas}; B=[f for f in B if id(f) not in ids]
    cs=sorted({y for a,b,_ in l for y in(a,b+1)}|{y for f in velhas for y in(f['y0'],f['y1']+1)}); o=[]
    for a,b in zip(cs,cs[1:]):
        g=[h for p,q,h in l if p<=a<=q]; v=[f for f in velhas if f['y0']<=a<=f['y1']]; ch=(tuple(id(x) for x in g),tuple(id(x['g']) for x in v))
        if not g and not v: continue
        if o and o[-1][2]==ch and o[-1][1]==a-1: o[-1][1]=b-1
        else: o.append([a,b-1,ch,g,v])
    pr=None
    for a,b,_,g,v in o:
        if g:
            G=pol(unary_union([x['g'].buffer(.002) for x in v]+g))
            if pr and pr['y1']==a-1 and pr['g'].symmetric_difference(G).area<.004: pr['y1']=b; continue
            pr=dict(e=e,y0=a,y1=b,c=0,z=0,f=FONTE if not v else v[0]['f'].split(' + mapa do app')[0]+' + '+FONTE,g=G); B.append(pr); continue
        B+=[dict(f,y0=a,y1=b) for f in v]
    print(n,an,[(a,b,round(float(sum(x.area for x in g)),1)) for a,b,_,g,_ in o if g][:6])
# leste de Iowa: terra dos illinois até as guerras dos fox; de 1734 à compra de Black Hawk (1832), dos sauks e meskwakis
_IA=Polygon([(-96,43.8),(-91.25,43.8),(-91.15,42.75),(-90.65,42.5),(-90.15,41.85),(-91.1,41.2),(-91.1,40.35),(-96,40.35)]); eI,eS=ficha('Illinois (illiniwek)'),ficha('Sauks e meskwakis'); k=0
for f in list(B):
    if f['e']!=eI or f['y0']>1832 or f['y1']<1734 or not f['g'].intersects(_IA): continue
    g=pol(f['g'].buffer(0).intersection(_IA))
    if g.area<.01: continue
    parte(f,1734,1832); B.append(dict(f,e=eS,g=g,c=0)); f['g']=pol(f['g'].buffer(0).difference(_IA)); k+=1
B=[f for f in B if not f['g'].is_empty]; cobre(E[eS],(1734,1832)); print('Iowa',k)
pickle.dump((B,E),open('bloco.pkl','wb')); pickle.dump(IND1700,open('indig.pkl','wb')); print(len(B),'formas',len(E),'entidades; terras de 1700:',sorted({n for n,_ in IND1700}))
