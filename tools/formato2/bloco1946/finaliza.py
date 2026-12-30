"""bloco.pkl -> formas (monta.py) + fichas (rotulos.py) dos blocos 1946-2026, e junta com as do piloto.
python3 finaliza.py PILOTO.json PILOTO-hist2.json SAIDA.json SAIDA-hist2.json"""
import json,pickle,sys,collections,math,numpy as np
from shapely import set_precision,make_valid
from shapely.geometry import shape,Point,LineString
from shapely.ops import unary_union,polylabel
from shapely.prepared import prep
from shapely.strtree import STRtree
pf,ph,sf,sh=sys.argv[1:]; F,E=pickle.load(open('bloco.pkl','rb'))
A0=6371.0**2
NEF=json.load(open('ne/ne_10m_admin_0_countries.geojson'))['features']; NE={f['properties']['ADM0_A3']:make_valid(shape(f['geometry'])) for f in NEF}
partes=lambda g:[p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon']
LIN=[LineString(r.coords[i:i+40]) for g in NE.values() for p in partes(g) for r in(p.exterior,*p.interiors) for i in range(0,len(r.coords)-1,39)]; ARV=STRtree(LIN)
sr=lambda g:sum(p.area*math.cos(math.radians(p.centroid.y)) for p in partes(g))*math.radians(1)**2
def lugar(g,antes=None):
    """ponto mais folgado do maior pedaço; fica onde estava enquanto servir"""
    if antes and g.contains(Point(antes)) and g.boundary.distance(Point(antes))>.05: return antes
    p=max(partes(g),key=lambda p:p.area); s=p.simplify(.02); s=s if s.is_valid and not s.is_empty and s.geom_type=='Polygon' else p; c=polylabel(s,max(.01,math.sqrt(p.area)/50)); return round(c.x,2),round(c.y,2)
def fecha(s):
    g=make_valid(s['g']); g=g if s['c']==2 else unary_union([p for p in partes(g) if p.area>.0004]); g=make_valid(set_precision(g.simplify(.006),.01)); P=[];K=[]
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
    return dict(e=s['e'],n=E[s['e']]['nomes'][0][2],y0=s['y0'],y1=s['y1'],c=s['c'],f=s['f'],p=P,k=K,_a=g.area) if P else None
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
if __name__=='__main__':
    from multiprocessing import Pool
    Y0,Y1=1946,2026
    with Pool(4) as p: S=[s for s in p.map(fecha,F,chunksize=4) if s]
    S.sort(key=lambda s:-s['_a']); [s.pop('_a') for s in S]
    G=[unary_union([shape({'type':'Polygon','coordinates':[[(x/100,y/100) for x,y in r] for r in p]}).buffer(0) for p in s['p']]) for s in S]
    lug=collections.defaultdict(dict); antes={}; mv=collections.defaultdict(dict)
    ent=json.load(open('/home/user/paises-do-mundo/android/app/src/main/assets/entities.json')); H=json.load(open('/home/user/paises-do-mundo/android/app/src/main/assets/history.json'))['units']; dono={m.split('~')[0]:e for e in ent for m in [e['id']]}
    for y in range(Y0,Y1+1):
        at=[i for i,s in enumerate(S) if s['y0']<=y<=s['y1']]; vis=collections.defaultdict(list)
        for n,i in enumerate(at):
            em=[G[j] for j in at[n+1:] if S[j]['e']!=S[i]['e'] and G[j].intersects(G[i])]; g=G[i].difference(unary_union(em)) if em else G[i]
            if not g.is_empty: vis[S[i]['e']].append(g)
        for e,l in vis.items():
            g=unary_union(l); antes[e]=lugar(g,antes.get(e)); a=antes[e]; lug[e][y]=(round(a[0]*100),round(a[1]*100),float(f'{sr(g):.3g}'))
        # nomes do mapa de países cujo lugar ficou coberto
        tudo=unary_union([G[i] for i in at]); T=prep(tudo)
        un=[u for u in H if u[3]<=y<=u[4]]; cob={m.split('~')[0] for u in un for m in u[5] if '~' not in m or u[5][0]==m}
        for nome,mem,ll in [(u[1] or next(e['n'] for e in ent if e['id']==u[5][0].split('~')[0]),u[5],u[6]) for u in un]+[(e['n'],[e['id']],e['ll']) for e in ent if e['id'] not in cob]:
            if not T.contains(Point(ll)): continue
            g=unary_union([NE[m.split('~')[0]] for m in mem if m.split('~')[0] in NE]+([NE['SOL']] if 'SOM' in mem else [])); r=g.difference(tudo)
            if r.is_empty or sr(r)<2e-5: print('nome some:',nome,y); continue
            a=antes[nome]=lugar(r,antes.get(nome)); mv[nome][y]=(round(a[0]*100),round(a[1]*100),float(f'{sr(r):.3g}'))
    falta=[e for e in lug if e not in FORMA]; assert not falta,falta
    U={}
    for e,l in lug.items():
        x=E[e]; ys=sorted(l); f={'p':junta(l),'n':[[max(a,ys[0]),min(b,ys[-1]),n] for a,b,n in x['nomes'] if a<=ys[-1] and b>=ys[0]],'o':[[ys[0],ys[-1],x['sit']]]}
        if x['band']: f['f']=[[ys[0],ys[-1],x['band']]]
        f['t']=[[ys[0],ys[-1],FORMA[e]]]
        U[e]=f
    P=json.load(open(pf)); HP=json.load(open(ph)); assert not set(HP['u'])&set(U)
    HP['anos']=[1000,2026]; HP['trechos']=[[1000,1300],[1946,2026]]; HP['u'].update(U)
    for n,l in mv.items(): HP['v'][n]=HP['v'].get(n,[])+junta(l)
    # nomes do meio (1301-1945) não têm forma nova: o mapa atual vale sozinho
    todas=P+S
    for i,s in enumerate(todas): s['id']=i
    json.dump(todas,open(sf,'w'),separators=(',',':'),ensure_ascii=False); json.dump(HP,open(sh,'w'),ensure_ascii=False,separators=(',',':')); json.dump(S,open('b23-formas.json','w'),separators=(',',':'),ensure_ascii=False)
    print(len(S),'formas do bloco;',len(U),'fichas; nomes com lugar novo:',{n:junta(l)[:2] for n,l in mv.items()})
