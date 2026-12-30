"""bloco.pkl -> formas (monta.py) + fichas (rotulos.py) dos blocos 1025-2026.
python3 finaliza.py PILOTO.json PILOTO-hist2.json SAIDA.json SAIDA-hist2.json"""
import json,os,pickle,sys,collections,math,numpy as np
import shapely
from shapely import set_precision,make_valid
from shapely.geometry import shape,Point,LineString,Polygon
from shapely.ops import unary_union,polylabel
from shapely.prepared import prep
from shapely.strtree import STRtree
pf,ph,sf,sh=sys.argv[1:5]; F,E=pickle.load(open('bloco.pkl','rb'))
fiapo=lambda f:f['f'].startswith('remenda.py') and 2*f['g'].area<.007*f['g'].length   # tira de menos de 700 m, sobra de uma regra em cima da outra: não é terra de ninguém
k0,e0=len(F),{f['e'] for f in F}; F[:]=[f for f in F if not fiapo(f)]; print('fiapos fora:',k0-len(F),'· sumiram:',sorted(e0-{f['e'] for f in F}),flush=True)
A0=6371.0**2
NEF=json.load(open('ne/ne_10m_admin_0_countries.geojson'))['features']; NE={f['properties']['ADM0_A3']:make_valid(shape(f['geometry'])) for f in NEF}
partes=lambda g:[p for p in shapely.get_parts(shapely.get_parts(g)) if p.geom_type=='Polygon' and not p.is_empty]
LIN=[LineString(r.coords[i:i+40]) for g in NE.values() for p in partes(g) for r in(p.exterior,*p.interiors) for i in range(0,len(r.coords)-1,39)]; ARV=STRtree(LIN)
sr=lambda g:sum(p.area*math.cos(math.radians(p.centroid.y)) for p in partes(g))*math.radians(1)**2
def lugar(g,antes=None):
    """ponto mais folgado do maior pedaço; fica onde estava enquanto servir"""
    if antes and g.contains(Point(antes)) and g.boundary.distance(Point(antes))>.05: return antes
    p=max(partes(g),key=lambda p:p.area); s=p.simplify(.02); s=s if s.is_valid and not s.is_empty and s.geom_type=='Polygon' else p; c=polylabel(s,max(.01,math.sqrt(p.area)/50)); return round(c.x,2),round(c.y,2)
def ancora(p): return hash((round(p[0]*1e5),round(p[1]*1e5)))%37==0
def simples(g,t=.006):
    """simplifica cada trecho entre vértices-âncora, escolhidos só pela coordenada: a mesma fronteira dá os mesmos pontos
    nos dois vizinhos e em todos os anos (e os pedaços iguais são guardados uma vez só, ver pecas.py)"""
    def anel(r):
        q=list(r.coords)[:-1]; A=[i for i,p in enumerate(q) if ancora(p)]
        if len(A)<2:
            m=min(range(len(q)),key=lambda i:q[i]); A=sorted({m,max(range(len(q)),key=lambda i:math.dist(q[i],q[m]))})
        out=[]
        for a,b in zip(A,A[1:]+[A[0]+len(q)]):
            l=[q[i%len(q)] for i in range(a,b+1)]; inv=l[0]>l[-1]
            if inv: l=l[::-1]
            l=list(LineString(l).simplify(t,preserve_topology=False).coords) if len(l)>2 else l
            if inv: l=l[::-1]
            out+=l[:-1]
        return out
    P=[]
    for p in partes(g):
        e=anel(p.exterior)
        if len(e)<3: continue
        P.append(Polygon(e,[h for h in map(anel,p.interiors) if len(h)>=3]))
    import shapely
    return unary_union([q for p in P for q in shapely.get_parts(shapely.get_parts(make_valid(p))) if q.geom_type=='Polygon']) if P else Polygon()
def fecha(s):
    g=make_valid(s['g']); g=g if s['c']==2 else unary_union([p for p in partes(g) if p.area>.0004]); g=make_valid(set_precision(simples(g),.01)); P=[];K=[]
    for p in partes(g):
        if p.area<.0003: continue
        rr=[];kk=[]
        for r in(p.exterior,*p.interiors):
            q=[[round(x*100),round(y*100)] for x,y in r.coords]
            if len(q)<4: continue
            k=[]; solta=False
            if s['c']!=2:
                est=[]
                for a,b in zip(q,q[1:]):
                    ok=all(ARV.query_nearest(Point((a[0]+(b[0]-a[0])*w)/100,(a[1]+(b[1]-a[1])*w)/100),return_distance=True)[1][0]<.035 for w in(.2,.5,.8)); est.append(ok)
                # trechos curtos não trocam o estilo da linha
                L=[math.dist(a,b) for a,b in zip(q,q[1:])]; runs=[]
                for i,o in enumerate(est):
                    if runs and runs[-1][0]==o: runs[-1][2]+=L[i]
                    else: runs.append([o,i,L[i]])
                lim=[]
                for u in runs:
                    if lim and (u[2]<15 or lim[-1][0]==u[0]): lim[-1][2]+=u[2]
                    else: lim.append(u)
                k=([] if lim[0][0] else [0])+[u[1] for u in lim[1:]]
            rr.append(q); kk.append(k)
        if rr: P.append(rr);K.append(kk)
    return dict(e=s['e'],n=E[s['e']]['nomes'][0][2],y0=s['y0'],y1=s['y1'],c=s['c'],_z=s.get('z',1),f=s['f'],p=json.dumps(P,separators=(',',':')),k=K,_a=g.area,_o=s['g'].area,_n=sum(len(r) for p in P for r in p),_g=geo(P)) if P else None
def _fecha(i): return fecha(F[i])
def grava(L,arq):
    """os contornos ficam em texto (as listas do Python ocupavam 10 vezes mais e a montagem não cabia na memória)"""
    with open(arq,'w') as f:
        for i,s in enumerate(L): f.write('[' if i==0 else ','); f.write(json.dumps({**s,'p':'@P@'},separators=(',',':'),ensure_ascii=False).replace('"@P@"',s['p'] if isinstance(s['p'],str) else json.dumps(s['p'],separators=(',',':')),1))
        f.write(']')
# forma de governo da ficha: a lista de categorias do app lê daqui ("guerra", "disputado", "ocupado", "administrado")
TIPO={'Território disputado (governo próprio)':'somalilandia artsaque abkhazia ossetia transnistria chipre-norte donetsk lugansk krajina srpska herceg-bosna bosnia-ocidental gagauzia chechenia libano-livre bougainville',
 'Território disputado':'halaib neguev-sul saara-marrocos saara-mauritania saara-polisario aouzou gola bakassi abyei','Território administrado pela África do Sul':'walvis','Território partilhado por dois países':'zona-neutra-kuwait zona-neutra','Território sob administração do Egito':'sinai-egito','Bantustão (dependente da África do Sul)':'transkei bop venda ciskei','Território administrado pela ONU':'kosovo-onu chipre-onu eslavonia-onu',
 'Território ocupado':'triangulo sinai-1956 canal-oeste basa tharparkar porto-artur siria-turquia ucrania-ocupada gola-zona gaza-israel libano-israel berlim-ocidental ira-iraque faw ogaden','Território palestino (governo do Hamas)':'gaza',
 'Governo rival (guerra civil)':'china-pcc roc-ilhas viet-minh stanleyville indonesia-republica iemen-ima grp-vietna alianca-norte libia-leste houthis tigre rsf','Região autônoma de fato':'ima-oma tres-distritos dadra anguila curdistao-iraque wa anjouan moheli mong-la',
 'Território ocupado pelos Aliados':'alemanha-eua alemanha-uk alemanha-fr alemanha-urss berlim-aliada austria-eua austria-uk austria-fr austria-urss viena marca-juliana coreia-sul-38 coreia-norte-38',
 'Território sob administração estrangeira':'trieste-a trieste-b elten sokal ustrzyki tende porkkala dodecaneso amami ogasawara ogaden-britanico volta-niger volta-sudao jordania-1925 saudita-1925',
 'Protetorado':'sarre marrocos-espanhol','Zona internacional':'tanger','Colônia':'ifni cabo-juby kuria-muria kamaran india-francesa damao-diu','Possessão de Mascate e Omã':'gwadar','Território sob tutela da ONU':'togo-britanico camaroes-britanicos',
 'Estado principesco (governo próprio)':'hyderabad kalat kharan las-bela makran','Território rebelde (guerra civil)':'biafra catanga kasai-sul simba curdistao-pdk dhofar kmt pathet-lao khmer-vermelho cuba-rebelde rcd-goma mlc rcd-ml ruf tamil costa-marfim-norte mali-norte siria-oposicao rojava m23 kidal ei aqap boko-haram shabaab nuba idlib sts taang kokang kachin arakan suwayda pcb unita npfl ulimo lpc afdl spla eritreia-fple tigre-fplt chade-norte taliba'}
FORMA={'b-'+k:t for t,l in TIPO.items() for k in l.split()}
def junta(anos):
    out=[]
    for y,v in sorted(anos.items()):
        if v is None: continue
        if out and out[-1][1]==y-1 and out[-1][2:]==list(v): out[-1][1]=y
        else: out.append([y,y,*v])
    return out
def velhos(y,at):
    """(nome, lugar, área) dos nomes do mapa atual cujo ponto as formas novas cobrem e que ainda têm chão à vista"""
    import comp; from scipy import ndimage as nd; from rasterio.features import rasterize
    global TERRA
    if 'TERRA' not in globals(): TERRA=rasterize(list(NE.values()),(comp.H,comp.W),transform=comp.T,fill=0,dtype='uint8')>0
    A,u=comp.atual(y); M=rasterize([G[i] for i in at],(comp.H,comp.W),transform=comp.T,fill=0,dtype='uint8')>0; livre=(A>0)&~M&TERRA; cx=nd.find_objects(A); NAT=set(at); out=[]
    for i,x in enumerate(u):
        if not x[0]: continue
        p=Point(x[2],x[3])
        if not any(G[j].contains(p) for j in ARVG.query(p).tolist() if j in NAT): continue
        q=cx[i] if i<len(cx) else None
        if q is None: continue
        m=nd.binary_opening((A[q]==i+1)&livre[q],np.ones((2,2))); lab,k=nd.label(np.pad(m,1))
        if not k: continue
        lab=lab[1:-1,1:-1]; s=np.bincount(lab.ravel(),comp.CELL[q].ravel()); s[0]=0
        if s.max()<400: continue
        d=nd.distance_transform_edt(np.pad(lab==s.argmax(),1))[1:-1,1:-1]; r_,c_=np.unravel_index(d.argmax(),d.shape); r_+=q[0].start; c_+=q[1].start; out.append((x[0],(round((c_+.5)*10-18000),round(9000-(r_+.5)*10)),float(f'{s.sum()/6371**2:.3g}')))
    return out
def _chama(x): return _f(x)
def geo(P): return unary_union([shape({'type':'Polygon','coordinates':[[(x/100,y/100) for x,y in r] for r in p]}).buffer(0) for p in P])
if __name__=='__main__':
    from multiprocessing import Pool
    import sys,inspect; sys.path.insert(0,'/home/user'); import guardado as gd; import reforma; reforma.aplica(E); reforma.funda(E)   # religião e descrição que só valem desde um ano
    import gc; gc.collect(); gc.freeze()
    # REUSA=1: aproveita as formas já fechadas (fin.pkl) quando só a segunda parte falhou
    if os.environ.get('REUSA'):
        S,G=pickle.load(open('fin.pkl','rb')); F.clear(); import time; T0=time.time(); Y0,Y1=min(s['y0'] for s in S),2026; print('anos do formato novo:',Y0,Y1,flush=True)
    else:
        # cada geometria é fechada uma vez só e guardada para as montagens seguintes (guardado.py)
        sal=gd.h(*(inspect.getsource(f) for f in(fecha,simples,ancora,geo))); C=[gd.h(sal,s['c'],shapely.to_wkb(s['g'])) for s in F]; T=gd.tem(C); um={}
        for i,k in enumerate(C):
            if k not in T: um.setdefault(k,i)
        print('formas a fechar',len(um),'de',len(F),flush=True)
        if um:
            gc.collect(); gc.freeze(); novo={}
            with Pool(4) as p:
                for k,s in zip(um,p.imap(_fecha,um.values(),chunksize=4)):
                    novo[k]={q:s[q] for q in('p','k','_a','_o','_n','_g')} if s else None
                    if len(novo)==2000: gd.grava(novo); novo={}   # aos poucos: se a montagem parar, o que já foi feito fica
            gd.grava(novo)
        S=[dict(e=s['e'],n=E[s['e']]['nomes'][0][2],y0=s['y0'],y1=s['y1'],c=s['c'],_z=s.get('z',1),f=s['f']) for s in F]; F.clear(); gc.unfreeze(); gc.collect(); T=gd.le(C)
        S=[dict(s,**T[k]) for k,s in zip(C,S) if T[k]]; del T,C
        Y0,Y1=min(s['y0'] for s in S),2026; print('anos do formato novo:',Y0,Y1,flush=True)   # vem das formas: escrito à mão, tinha ficado em 1715
        import time; T0=time.time(); print('formas',len(S),'vértices',sum(s.pop('_n') for s in S),flush=True)
        ruins=[(s['e'],s['y0'],round(s['_o'],3),round(s['_a'],3)) for s in S if abs(s['_o']-s['_a'])>.02*s['_a']+.003]; [s.pop('_o') for s in S]; print('área mudou na simplificação:',ruins,flush=True); assert not any(o>.03 and abs(o-a)>.05*o+.01 for _,_,o,a in ruins)
        S.sort(key=lambda s:(s['_z'],-s['_a'])); [(s.pop('_a'),s.pop('_z')) for s in S]   # a divisão do mundo por baixo, ocupações e disputas por cima
        G=[s.pop('_g') for s in S]; grava(S,'b71-formas.json')
        pickle.dump((S,G),open('fin.pkl','wb'))
    if sys.argv[5:]==['formas']: sys.exit()
    lug=collections.defaultdict(dict); antes={}; mv=collections.defaultdict(dict)
    ent=json.load(open('/home/user/paises-do-mundo/android/app/src/main/assets/entities.json')); H=json.load(open('/home/user/paises-do-mundo/android/app/src/main/assets/history.json'))['units']; dono={m.split('~')[0]:e for e in ent for m in [e['id']]}
    BB=ARVG=STRtree(G); vis1={}; lug1={}
    # contas independentes, em 4 processos: o que cada forma mostra debaixo das outras, a união por território e os nomes antigos
    def par(f,l,c):
        global _f; _f=f
        import gc; from multiprocessing import get_context; from concurrent.futures import ProcessPoolExecutor
        gc.collect(); gc.freeze()   # sem isto a coleta de lixo de cada processo copia a memória toda (11 GB) e um deles morre
        with ProcessPoolExecutor(4,mp_context=get_context('fork')) as p: return dict(p.map(_chama,l,chunksize=c))   # se um processo morrer, dá erro em vez de esperar para sempre
    HG=[gd.h(shapely.to_wkb(g)) for g in G]; HK={}
    def parg(f,l,c,hk):
        """par() só para o que ainda não está guardado; hk dá a chave da conta"""
        l=list(l); HK.update((k,hk(k)) for k in l); T=gd.le(HK[k] for k in l); um={}
        for k in l:
            if HK[k] not in T: um.setdefault(HK[k],k)
        print('contas novas',len(um),'de',len(l),flush=True)
        um=list(um.values()); lote=c*1000 if c>2 else 100   # aos poucos: a memória volta a cada lote, e o que já foi feito fica se a montagem parar
        for i in range(0,len(um),lote): novo={HK[k]:v for k,v in par(f,um[i:i+lote],c).items()}; gd.grava(novo); T.update(novo)
        return {k:T[HK[k]] for k in l}
    # quem cobre quem: só as formas de cima (j>i) que existem em algum ano igual
    def _viz(i): return i,[j for j in BB.query(G[i]).tolist() if j>i and S[j]['e']!=S[i]['e'] and S[j]['y0']<=S[i]['y1'] and S[j]['y1']>=S[i]['y0'] and G[i].intersects(G[j])]
    viz=par(_viz,range(len(G)),16); print('vizinhas',round(time.time()-T0),flush=True)
    AT={y:[i for i,s in enumerate(S) if s['y0']<=y<=s['y1']] for y in range(Y0,Y1+1)}
    chv=lambda i,y:(i,tuple(j for j in viz[i] if S[j]['y0']<=y<=S[j]['y1']))
    def _vis(k): return k,(G[k[0]].difference(unary_union([G[j] for j in k[1]])) if k[1] else G[k[0]])
    def _uni(ch): return ch,unary_union([vis1[k] for k in ch])
    def _vel(y): return y,velhos(y,AT[y])
    vis1.update(parg(_vis,sorted({chv(i,y) for y in AT for i in AT[y]},key=lambda k:-len(k[1])),8,lambda k:gd.h('vis',HG[k[0]],*sorted(HG[j] for j in k[1])))); print('visíveis',len(vis1),round(time.time()-T0),flush=True)
    CH=set()
    for y in AT:
        q=collections.defaultdict(list)
        for i in AT[y]:
            k=chv(i,y); g=vis1[k]
            if not g.is_empty and sr(g)>1e-9: q[S[i]['e']].append(k)
        CH|={tuple(l) for l in q.values()}
    UNI=parg(_uni,CH,8,lambda ch:gd.h('uni',*sorted(HK[k] for k in ch)))
    import comp,glob; app=gd.h(inspect.getsource(velhos),inspect.getsource(comp.atual),inspect.getsource(comp.unid),*(open(f,'rb').read() for f in [*sorted(glob.glob('/home/user/paises-do-mundo/android/app/src/main/assets/hist/*')),'/home/user/paises-do-mundo/android/app/src/main/assets/history.json']))
    VEL=parg(_vel,[y for y in AT if y<1946],2,lambda y:gd.h('vel',y,app,*sorted(HG[i] for i in AT[y]))); print('nomes antigos',round(time.time()-T0),flush=True)
    # lugar do nome: cada território é uma conta à parte (o lugar de um ano depende só do ano anterior do mesmo território)
    SEQ=collections.defaultdict(list)
    for y in range(Y0,Y1+1):
        q=collections.defaultdict(list)
        for i in AT[y]:
            k=chv(i,y); g=vis1[k]
            if not g.is_empty and sr(g)>1e-9: q[S[i]['e']].append(k)
        for e,l in q.items(): SEQ[e].append((y,tuple(l)))
    def _lug(e):
        o={}; an=None; m={}
        for y,ch in SEQ[e]:
            if ch not in m: m[ch]=(lugar(UNI[ch],an),float(f'{sr(UNI[ch]):.3g}'))
            an,ar=m[ch]; o[y]=(round(an[0]*100),round(an[1]*100),ar)
        return e,(o,an)
    for e,(o,an) in par(_lug,sorted(SEQ,key=lambda e:-len(SEQ[e])),4).items(): lug[e]=o; antes[e]=an
    print('lugares novos',round(time.time()-T0),flush=True)
    for y in range(Y0,Y1+1):
        at=AT[y]
        # nomes do mapa atual cujo lugar ficou coberto
        if y<1946:
            for nome,lo,la in VEL[y]: mv[nome][y]=(lo[0],lo[1],la)
            continue
        tudo=unary_union([G[i] for i in at]); T=prep(tudo)
        un=[u for u in H if u[3]<=y<=u[4]]; cob={m.split('~')[0] for u in un for m in u[5] if '~' not in m or u[5][0]==m}
        for nome,mem,ll in [(u[1] or next(e['n'] for e in ent if e['id']==u[5][0].split('~')[0]),u[5],u[6]) for u in un]+[(e['n'],[e['id']],e['ll']) for e in ent if e['id'] not in cob]:
            if not T.contains(Point(ll)): continue
            g=unary_union([NE[m.split('~')[0]] for m in mem if m.split('~')[0] in NE]+([NE['SOL']] if 'SOM' in mem else [])); r=g.difference(tudo).buffer(-.015).buffer(.015)   # sem as lascas entre fontes
            if r.is_empty or sr(r)<2e-5: print('nome some:',nome,y); continue
            a=antes[nome]=lugar(r,antes.get(nome)); mv[nome][y]=(round(a[0]*100),round(a[1]*100),float(f'{sr(r):.3g}'))
    falta=[e for e in lug if e not in FORMA and 't' not in E[e]]; assert not falta,falta
    corta=lambda l,a,b:[[max(p,a),min(q,b),n] for p,q,n in l if p<=b and q>=a]
    print('lugares',round(time.time()-T0),flush=True); U={}
    for e,l in lug.items():
        x=E[e]; ys=sorted(l); f={'p':junta(l),'n':[[max(a,ys[0]),min(b,ys[-1]),n] for a,b,n in x['nomes'] if a<=ys[-1] and b>=ys[0]],'o':corta(x['dono'],ys[0],ys[-1]) if 'dono' in x else reforma.descricao(x,ys[0],ys[-1])}
        if isinstance(x['band'],list): f['f']=corta(x['band'],ys[0],ys[-1])
        elif x['band']: f['f']=[[ys[0],ys[-1],x['band']]]
        f['t']=corta(x['t'],ys[0],ys[-1]) if 't' in x else [[ys[0],ys[-1],FORMA[e]]]
        for k in('l','c','lp','r'):
            if k in x: f[k]=corta(x[k],ys[0],ys[-1])
        f={k:v for k,v in f.items() if v}
        U[e]=f
    P=[]; HP={'u':{},'v':{}}   # o piloto (1000–1300) ficou de fora em 30/12/2026: os nomes dele apareciam por cima dos blocos (issue do piloto); pf e ph não são mais lidos
    HP['anos']=[Y0,Y1]; HP['trechos']=[[Y0,Y1]]; HP['u'].update(U)
    for n,l in mv.items(): HP['v'][n]=HP['v'].get(n,[])+junta(l)
    for n,l in {'Sinai (ocupação israelense)':[[1980,1981,3440,2940,.00055]]}.items():   # lugar conferido à mão: pelo mapa de 1900 o Egito inteiro cai no nome do Sinai
        if n in HP['v']: HP['v'][n]=l
    # nomes do meio (1301-1814) não têm forma nova: o mapa atual vale sozinho
    todas=P+S
    for i,s in enumerate(todas): s['id']=i
    grava(todas,sf); json.dump(HP,open(sh,'w'),ensure_ascii=False,separators=(',',':'))
    print(len(S),'formas do bloco;',len(U),'fichas; nomes com lugar novo:',{n:junta(l)[:2] for n,l in mv.items()})
