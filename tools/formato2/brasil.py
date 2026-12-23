"""Interior do Brasil até 1869 (issue 76): a terra só é do governo português, holandês ou brasileiro desde o primeiro povoado permanente.
brvilas.txt traz as vilas (nome|lat|lon|ano|artigo|povo), com as datas da Wikipedia em português; '-' = sem povoado até 1869.
Cada vila vale para a terra mais perto dela que das outras; antes da data, essa terra é do povo que o mapa já mostrava ali noutro ano, ou o da coluna 'povo', ou 'Povos indígenas'.
As emendas chamam brasil(B, E, _p, cria, NE, ano1, ano2) depois de remenda.py. Linha solta: nenhum desses povos tinha fronteira combinada."""
import collections,functools,shapely
from shapely.prepared import prep
from shapely.ops import unary_union
INI,ATE=1534,1869   # de 1870 em diante valem os países inteiros, como nas outras terras indígenas
GOV=('Estado do Brasil','Capitanias do Brasil','Estado do Maranh','Estado do Grão','Estados do Grão','Reino do Brasil','Império do Brasil','Brasil (prov','Brasil Hol','Pernambuco (disp','Bahia (ocup','República Rio-G','Rio Grande do Sul (')
GER='Povos indígenas'; AQUI=__file__.rsplit('/',1)[0]+'/'
def vilas(arq=AQUI+'brvilas.txt'):
    for l in open(arq):
        if l.strip() and l[0]!='#':
            n,la,lo,a,t,p=(l.rstrip('\n').split('|')+[''])[:6]; yield n,float(la),float(lo),(9999 if a=='-' else int(a)),t,p
def brasil(B,E,_p,cria,NE,a,b,arq=AQUI+'brvilas.txt'):
    """muda B no lugar; devolve {território: anos em que ganhou terra}"""
    from zonas import zona
    a,b=max(a,INI),min(b,ATE); BR=NE['BRA']; anos={}
    if a>b: return anos
    nome=lambda e,y: next((n for p,q,n in E[e]['nomes'] if p<=y<=q),'') if e in E else ''
    V=list(vilas(arq)); C=zona(BR,[(v[1],v[2],f'{v[3]}|{v[5]}') for v in V],minkm2=400,P=.05); C={k:g.simplify(.02) for k,g in C.items()}
    limpa=lambda g: g if g.geom_type in ('Polygon','MultiPolygon') else _p(g)
    ok=lambda g: g if g.is_valid else g.buffer(0)
    # quem habitava cada lugar: as terras indígenas que o mapa já tem em algum ano, a mais antiga primeiro
    M,livre={},BR.simplify(.02).buffer(.05)
    L=[f for f in B if f['e'][:2]=='c-' and f['y0']<=1800 and f['y1']>=1549 and not f['g'].is_empty and f['g'].bounds[2]>-74 and f['g'].bounds[0]<-34 and f['g'].bounds[1]<6 and f['g'].bounds[3]>-34]
    for f in sorted(L,key=lambda f:(max(f['y0'],1549),f['g'].area)):
        n=nome(f['e'],max(f['y0'],1549))
        if E[f['e']].get('br_ind') is None: E[f['e']]['br_ind']=n==GER or any((r or [0,0,''])[2]=='Povos indígenas' or 'ovo' in str(r[2]) for r in E[f['e']].get('t') or [])
        if n.startswith(GOV+('França','Quilombo','Sete ')) or n==GER or not E[f['e']]['br_ind']: continue
        g=limpa(ok(f['g'].simplify(.03)).intersection(livre))
        if g.area<.01: continue
        M.setdefault(n,[]).append(g); livre=limpa(livre.difference(g.buffer(.001)))
    for v in E.values(): v.pop('br_ind',None)
    # terra ainda sem povoado, por nome e ano de chegada
    T=collections.defaultdict(list)
    for k,g in C.items():
        t,p=k.split('|'); t=min(int(t),ATE+1)
        if t<=INI: continue
        for n,gs in M.items():
            q=limpa(g.intersection(unary_union(gs)))
            if q.area>.01: T[t,n].append(q)
        q=limpa(g.intersection(livre))
        if q.area>.01: T[t,p or GER].append(q)
    T={k:limpa(unary_union(g)) for k,g in T.items()}; fim=sorted({t for t,_ in T}|{a,b+1}); nomes=sorted({n for _,n in T}); print('brasil:',len(V),'vilas',len(nomes),'povos',len(fim),'datas',flush=True)
    fecha=lambda g,d: limpa(unary_union(g).buffer(d).buffer(-d))
    _t={}
    def terra(n,y):   # só refaz quando muda alguma parte
        k=tuple(sorted((t,n) for t,m in T if m==n and t>y))
        if k not in _t: _t[k]=fecha([T[q] for q in k],.02).simplify(.01) if k else None
        return _t[k]
    @functools.lru_cache(None)
    def toda(y): return fecha([terra(n,y) for n in nomes if terra(n,y) is not None],.03).simplify(.005)
    grossas=lambda g: limpa(unary_union([q for q in shapely.get_parts(shapely.get_parts(g)) if q.geom_type=='Polygon' and q.area>.004]))
    def parte(f,y0,y1):
        for m,n in ((f['y0'],y0-1),(y1+1,f['y1'])):
            if m<=n: B.append(dict(f,y0=m,y1=n))
        f.update(y0=max(f['y0'],y0),y1=min(f['y1'],y1))
    ALVO=[f for f in B if f['e'][:2]=='c-' and f['y0']<=b and f['y1']>=a and any(nome(f['e'],y).startswith(GOV) for y in (max(f['y0'],a),min(f['y1'],b)))]
    cortes=sorted(set(fim)|{x for f in ALVO for x in (f['y0'],f['y1']+1)}|{x for f in ALVO for p,q,_ in E[f['e']]['nomes'] for x in (p,q+1)}); cortes=[x for x in cortes if a<=x<=b+1]
    memo,vivo={},[]
    def conta(ch,g,f):
        k=(ch,id(g))
        if k not in memo: vivo.append(g); memo[k]=f()
        return memo[k]
    def corte(h,g):   # h dentro de g; a maior parte das terras não toca a costa
        if not hasattr(corte,'p'): corte.p={}
        if id(g) not in corte.p: vivo.append(g); corte.p[id(g)]=prep(ok(g))
        P=corte.p[id(g)]; return h if P.contains(h) else limpa(ok(g).intersection(h)) if P.intersects(h) else None
    for m,n in zip(cortes,cortes[1:]):
        n-=1; t=next(x for x in reversed(fim) if x<=m); S=toda(t); G=[]   # entre duas datas de vila a terra é a mesma
        for f in [f for f in B if f['e'][:2]=='c-' and f['y0']<=m<=f['y1'] and nome(f['e'],m).startswith(GOV)]:
            g0=f['g']; r=conta(('d',id(S)),g0,lambda: grossas(ok(g0).difference(S)) if not g0.is_empty and g0.intersects(S) else g0)
            if r is g0 or g0.area-r.area<1e-3: continue
            parte(f,m,n); f['g']=r; G.append(g0)
        if not G: continue
        for p in nomes:
            h=terra(p,t)
            if h is None: continue
            q=[x for x in (conta(('h',id(h)),g,lambda: corte(h,g)) for g in G) if x is not None and x.area>.003]
            if not q: continue
            h=q[0] if len(q)==1 else limpa(unary_union(q))
            e=cria(p); X=[f for f in B if f['e']==e and not f['z'] and f['y0']<=m and f['y1']>=n and f['g'].bounds[2]>-74 and f['g'].bounds[0]<-34 and f['g'].bounds[1]<6]; X=[f for f in X if shapely.dwithin(f['g'],h,.02)][:1]
            if X: f=X[0]; g0=f['g']; parte(f,m,n); f['g']=conta(('u',id(h)),g0,lambda: limpa(unary_union([ok(g0),h])))
            else: B.append(dict(y0=m,y1=n,c=0,z=0,e=e,g=h,f='brasil.py: Wikipedia (datas das vilas em brvilas.txt)'))
            anos.setdefault(e,set()).update(range(m,n+1))
    # anos seguidos com a mesma forma voltam a ser uma só
    J=collections.defaultdict(list); o=[]
    for f in B:
        if f['g'].is_empty: continue
        if f['e'][:2]=='c-' and f['y1']>=a and f['y0']<=b: J[f['e'],id(f['g']),f['z'],f['c'],f.get('f')].append(f)
        else: o.append(f)
    for L in J.values():
        L.sort(key=lambda f:f['y0']); u=None
        for f in L:
            if u and u['y1']+1==f['y0']: u['y1']=f['y1']
            else: o.append(f); u=f
    B[:]=o
    return anos
