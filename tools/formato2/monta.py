"""Monta o piloto: Cliopatria corrigida e datada + preenchimento do hb votado pelas fontes + recorte da costa + certeza por trecho.
python3 monta.py SAIDA.json   (~1 min)
Forma: {id,e,n,y0,y1,c,f,r?,p:[[anel,...],...],k:[[[i,...],...],...]}
 e = entidade (entidades.txt); n = nome na fonte; c = 2 se outra fonte confirma a entidade em >= metade da área, senão 0;
 r = regra de correcoes.py; k = por anel, os índices de ponto em que a linha troca de firme para solta e vice-versa (começa firme)."""
import json, pickle, sys, zlib, collections, numpy as np
from multiprocessing import Pool
from functools import lru_cache
from scipy.ndimage import distance_transform_edt, binary_erosion
from shapely import make_valid, set_precision
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
from shapely.strtree import STRtree
from fontes import *
from correcoes import corrige, troca
from datas import data_tudo, _pol
KM_FONTE=30; KM_COSTA=8; MINFILL=0.05   # km; graus²
land=pickle.load(open(f'{PILOTO}/land.pkl','rb'))
LSIMP=land.simplify(.01)   # só para achar os vazios; o recorte final usa a costa inteira
# até quando o nome do hb faz sentido nos vazios da janela; fora disso vale o que as outras fontes dizem ali
VIDA={'hamdanidas':(890,1003),'fatimidas':(969,1013),'buidas':(934,1055),'pechenegues':(900,1054),'cumanos':(1055,1240),'polabios':(600,1157),'prussianos':(500,1283),
      'curonianos':(500,1267),'balticos':(500,1236),'benevento':(774,1077),'rus':(882,1240),'armenia':(885,1064),'bulgaria1':(681,1018),'bulgaria':(1185,1396),
      'normandos-italia':(1040,1130),'almoravidas':(1040,1147),'almoadas':(1147,1269),'cordova':(929,1031),'plantageneta':(1154,1214)}
# povos sem Estado: um reino que só os reivindicava no papel não os cobre (o mais conservador), mesmo que outra fonte o pinte ali
POVOS={'samis','fino-ugricos','carelios','siberianos'}
LUGAR={'alanos':(37,49),'prussianos':(18,30)}   # longitudes em que o nome do hb vale; o hb de 1100 também põe alanos na Moldávia

FRANJA=.35   # graus: a costa da Cliopatria é grossa; a terra que sobra até a costa de verdade é de quem está ao lado
HB=[(a,b,i,make_valid(g),n) for a,b,i,g,n in F['hb']]
@lru_cache(40)   # cada camada tem 1,7 MB por processo
def cam(f,y): return camada(f,y)
def dominante(m,lay):
    q=np.bincount(lay[m],weights=CELL[m],minlength=len(ORD)+1); t=q.sum()
    if not t: return 0
    k=int(q.argmax()); return k if q[k]>=.5*t else (int(q[1:].argmax())+1 if q[1:].max()>=.4*t else 0)
def especifica(h,x,y):
    """o hb dá só o agregado ("Rus de Kiev") e outra fonte dá o membro: fica o membro"""
    return x if TAB.e[ORD[h-1]]['agregado'] and x!=h and ORD[h-1] in TAB.acima(ORD[x-1],y) else h
def preenche(arg):
    y,gs=arg; cov=unary_union(gs).simplify(.01); gap=LSIMP.difference(cov.buffer(.03,quad_segs=1)); M=concordancia(y); at=cam('atual',y); oh=cam('ohm',y)
    gm=mask(gap)&(unidades()>0); melhor=None
    ant=max(s for s in SNAPS if s<=y); prox=min((s for s in SNAPS if s>y),default=ant)
    for sy in dict.fromkeys((ant,prox)):
        lay=cam('hb',sy); n=CELL[gm&M[lay,at]].sum()
        if melhor is None or n>melhor[0]*1.02: melhor=(n,sy)
    sy=melhor[1]; res=[]; clio=set(np.unique(cam('clio',y)).tolist())
    for a,b,i,g,n in HB:
        if a!=sy: continue
        r=_pol(g.intersection(gap))
        if i in LUGAR and not r.is_empty:   # separa o que fica dentro e fora das longitudes em que o nome vale
            c=box(LUGAR[i][0],-90,LUGAR[i][1],90); r=[q for z in(r.intersection(c),r.difference(c)) for q in getattr(_pol(z),'geoms',[_pol(z)])]
        for p in r if isinstance(r,list) else getattr(r,'geoms',[r]):
            if p.is_empty or p.area<.01: continue
            m=mask(p); 
            if not m.any(): m=mask(p.buffer(.05))
            h=IDX[i]; A=dominante(m,at); O=dominante(m,oh)
            va,vo=bool(A and M[h,A]),bool(O and M[h,O]); viva=VIDA.get(i,(-9999,9999)); viva=viva[0]<=y<=viva[1]
            if i in LUGAR and not LUGAR[i][0]<=p.representative_point().x<=LUGAR[i][1]: viva=False
            # a Cliopatria tem este Estado no ano e o deixa fora daqui: com o mapa atual também contra, são duas contra o hb
            if A and not va and not vo and h in clio: viva=False
            if va or vo: e,c=(especifica(h,A if va else O,y) if viva else (A if va else O)),2
            elif i in POVOS and viva: e,c=h,0
            elif A and O and M[A,O]: e,c=A,2
            elif viva: e,c=h,0
            elif A: e,c=A,0
            else: continue
            res.append((ORD[e-1],c,p,n,sy))
    # o que ainda sobra: outros retratos do hb, só onde outra fonte confirma o nome no ano
    sobra=_pol(gap.difference(unary_union([x[2] for x in res]).buffer(.03,quad_segs=1))) if res else gap
    for s2 in sorted((s for s in SNAPS if s!=sy),key=lambda s:abs(s-y)):
        for a,b,i,g,n in HB:
            viva=VIDA.get(i,(-9999,9999))
            if a!=s2 or not viva[0]<=y<=viva[1] or not g.intersects(sobra): continue
            r=_pol(g.intersection(sobra)); q=[]
            for p in getattr(r,'geoms',[r]):
                if p.is_empty or p.area<MINFILL: continue
                m=mask(p); A,O=dominante(m,at),dominante(m,oh); h=IDX[i]
                if (A and M[h,A]) or (O and M[h,O]): res.append((ORD[especifica(h,A if A and M[h,A] else O,y)-1],2,p,n,s2)); q.append(p)
            if q: sobra=_pol(sobra.difference(unary_union(q).buffer(.03,quad_segs=1)))
    por=collections.defaultdict(list)
    for e,c,p,n,s in res: por[e,c].append((p,n))
    return y,[(e,c,unary_union([p for p,_ in v]),v[0][1],sy) for (e,c),v in por.items()]
@lru_cache(120)   # 3,4 MB cada: as formas vêm em ordem de ano, então basta guardar as últimas
def dist(f,y,e):
    lay=cam(f,y) if f!='hb' else cam('hb',y); m=concordancia_c(y)[IDX[e]][lay]&terra()
    if m.sum()<4: return None
    b=m&~binary_erosion(m,border_value=1); return distance_transform_edt(~b,sampling=(R*111.32,R*111.32*.65)).astype(np.float32)
@lru_cache(400)
def concordancia_c(y): return concordancia(y)
@lru_cache(1)
def terra(): return unidades()>0
@lru_cache(1)
def costa():
    mar=~mask(land.buffer(.0)); return distance_transform_edt(~mar,sampling=(R*111.32,R*111.32*.65)).astype(np.float32)
def junta(L):
    """partes encostadas do mesmo Estado (de fontes ou formas diferentes) viram uma forma só enquanto valem juntas, sem linha no meio"""
    por=collections.defaultdict(list); out=[]
    for s in L: por[s['e']].append(s)
    for P in por.values():
        lim=sorted({v for s in P for v in(s['y0'],s['y1']+1)}); aberto={}; perto={}
        def toca(a,b):
            k=(id(a),id(b))
            if k not in perto: perto[k]=a['g'].distance(b['g'])<.04
            return perto[k]
        for a,b in zip(lim,lim[1:]):
            resta=[s for s in P if s['y0']<=a<=s['y1']]; novos={}
            while resta:
                g=[resta.pop(0)]; k=0
                while k<len(g):
                    x=[t for t in resta if toca(g[k],t)]; g+=x; resta=[t for t in resta if not any(t is u for u in x)]; k+=1
                ch=frozenset(map(id,g))
                if ch in aberto: o=aberto[ch]; o['y1']=b-1
                else:
                    c=[s for s in g if s['f']=='Cliopatria'] or g; f=[s for s in g if s['f']!='Cliopatria']; o=dict(max(c,key=lambda s:s['g'].area),y0=a,y1=b-1)
                    if len(g)>1:
                        o.update(g=unary_union([s['g'].buffer(.02,quad_segs=1) for s in g]),ord=sum(s['g'].area for s in c),r=next((s['r'] for s in c if s.get('r')),None))
                        if f and c is not g and c!=g: o.update(pf=unary_union([s['g'] for s in f]),f='Cliopatria+historical-basemaps')
                    out.append(o)
                novos[ch]=o
            aberto=novos
    return out
def fecha(s):
    """recorta, simplifica, mede certeza"""
    # franja até a costa: a terra que nenhuma forma cobre em ano nenhum, até FRANJA de distância
    g0=make_valid(s['g']); b=g0.simplify(.03).buffer(FRANJA,quad_segs=2)
    fr=_pol(unary_union([p.intersection(b) for p in s.pop('fr')]))
    g=_pol(make_valid(g0.intersection(land).union(fr)).buffer(.025,quad_segs=1).buffer(-.025,quad_segs=1).simplify(.02,preserve_topology=True))
    # arredonda para 1/100 de grau SEM cruzar contornos (arredondar ponto a ponto cruzava, e a triangulação saía errada no app)
    g=_pol(set_precision(g,.01))
    if g.is_empty: return None
    y=(s['y0']+s['y1'])//2; m=mask(g)&terra(); M=concordancia_c(y); i=IDX[s['e']]
    c=0; soh=mask(s['pf'].buffer(.1)) if 'pf' in s else None   # onde a forma veio do hb, ele não serve de confirmação
    if m.any():
        t=CELL[m].sum(); outras=[f for f in('ohm','hb','atual') if f!=s.get('fb')]
        if any((CELL[m]*(M[i][cam(f,y)[m]]&(~soh[m] if soh is not None and f=='hb' else True))).sum()>=.5*t for f in outras): c=2
    ds=[costa()]; ds2=[d if soh is None or f!='hb' else np.where(soh,9e9,d) for f in('ohm','hb','atual') if f!=s.get('fb') and (d:=dist(f,y,s['e'])) is not None]
    P=[];K=[]; tot=firme=0.
    for pg in getattr(g,'geoms',[g]):
        if pg.area<.004 or not pg.is_valid: continue
        rr=[];kk=[]
        for r in [pg.exterior,*pg.interiors]:
            q=[]
            for x,y_ in r.coords:
                z=[round(x*100),round(y_*100)]
                if not q or q[-1]!=z: q.append(z)
            if len(q)<4: continue
            a=np.array(q)/100; mid=(a[:-1]+a[1:])/2; L=np.hypot((a[1:,0]-a[:-1,0])*np.cos(np.radians(mid[:,1])),a[1:,1]-a[:-1,1])*111.32
            # amostra 3 pontos por lado: todos perto = firme
            ok=np.ones(len(mid),bool)
            for w in(.15,.5,.85):
                p=a[:-1]+(a[1:]-a[:-1])*w; ix=np.clip(((p[:,0]-X0)/R).astype(int),0,W-1); iy=np.clip(((Y1-p[:,1])/R).astype(int),0,H-1)
                o=ds[0][iy,ix]<=KM_COSTA
                for d in ds2: o|=d[iy,ix]<=KM_FONTE
                o|=(p[:,0]<X0+.06)|(p[:,0]>X1-.06)|(p[:,1]<Y0+.06)|(p[:,1]>Y1-.06)
                ok&=o
            # trechos de menos de 40 km não trocam o estilo da linha
            runs=[]; 
            for j,o in enumerate(ok):
                if runs and runs[-1][0]==o: runs[-1][2]+=L[j]
                else: runs.append([bool(o),j,L[j]])
            lim=[]; 
            for u in runs:
                if lim and (u[2]<40 or lim[-1][0]==u[0]): lim[-1][2]+=u[2]
                else: lim.append(u)
            k=[] if lim[0][0] else [0]
            k+=[u[1] for u in lim[1:]]
            tot+=L.sum(); firme+=sum(u[2] for u in lim if u[0]); rr.append(q); kk.append(k)
        if rr: P.append(rr); K.append(kk)
    if not P: return None
    d=dict(e=s['e'],n=s['n'],y0=s['y0'],y1=s['y1'],c=c,f=s['f'],p=P,k=K,_a=s.get('ord',g.area),_t=float(tot),_f=float(firme))
    if s.get('r'): d['r']=s['r']
    return d
if __name__=='__main__':
    import time; t0=time.time(); passo=lambda x: print(f'{time.time()-t0:.0f}s',x,flush=True)
    unidades(); hist(); terra(); costa()
    S=corrige([dict(e=i,n=n,y0=a,y1=b,g=g,f='Cliopatria',r=None) for a,b,i,g,n in F['clio']]); D,reg=data_tudo(S)
    passo('datado'); cortes=sorted({1000}|{s['y0'] for s in D}|{s['y1']+1 for s in D if s['y1']<1300}|{v for a,b in VIDA.values() for v in(a,b+1) if 1000<v<=1300})
    with Pool(4) as p:
        fill=p.map(preenche,[(y,[s['g'] for s in D if s['y0']<=y<=s['y1']]) for y in cortes],chunksize=2)
        ab={}; E=[]
        for k,(y,L) in enumerate(fill):
            y1=cortes[k+1]-1 if k+1<len(cortes) else 1300; novo={}
            for e,c,g,n,sy in L:
                if g.area<MINFILL: continue
                a=ab.get(e)
                if a and a['g'].symmetric_difference(g).area<.12*a['g'].area: a['y1']=y1; novo[e]=a
                else: a=dict(e=e,n=n,y0=y,y1=y1,g=g,f='historical-basemaps',fb='hb'); E.append(a); novo[e]=a
            ab=novo
        passo('preenchido'); T_=sorted(junta(troca(D+E)),key=lambda s:(s['y0']+s['y1'])//2)
        nunca=_pol(land.difference(unary_union([s['g'].simplify(.005) for s in T_])))
        # em ladrilhos, para cada forma só olhar o que está perto
        lad=[q for p_ in getattr(nunca,'geoms',[nunca]) for q in ([p_] if p_.area<.5 else [p_.intersection(box(x,y,x+2,y+2)) for x in range(X0,X1,2) for y in range(Y0,Y1,2)]) if not q.is_empty and q.area>1e-5]
        print('terra nunca coberta (graus²)',round(nunca.area,1),'de',round(land.area),'em',len(lad),'pedaços',flush=True); arv=STRtree(lad)
        for s in T_: s['fr']=[lad[j] for j in arv.query(s['g'].buffer(FRANJA,quad_segs=1) if s['g'].area<4 else s['g'].envelope.buffer(FRANJA))]
        out=[d for d in p.map(fecha,T_,chunksize=24) if d]
    passo('fechado'); out.sort(key=lambda s:(s['f']!='historical-basemaps',-s['_a']))   # preenchimento embaixo; grande embaixo de pequena
    tt=sum(s['_t'] for s in out); ff=sum(s['_f'] for s in out)
    for i,s in enumerate(out): s['id']=i; [s.pop(x) for x in('_a','_t','_f')]
    raw=json.dumps(out,separators=(',',':'),ensure_ascii=False).encode()
    print('formas',len(out),'Cliopatria',sum(s['f']=='Cliopatria' for s in out),'hb',sum(s['f']=='historical-basemaps' for s in out),'as duas',sum('+' in s['f'] for s in out),'| confirmadas',sum(s['c']==2 for s in out),
          f'| linha firme {ff/tt:.0%} | pontos',sum(len(r) for s in out for p in s['p'] for r in p),'| gzip KB',len(zlib.compress(raw,9))//1024,'| anos com mudança',len({s['y0'] for s in out}))
    open(sys.argv[1],'wb').write(raw); json.dump(reg,open(f'{PILOTO}/datas-registro.json','w'),ensure_ascii=False)
