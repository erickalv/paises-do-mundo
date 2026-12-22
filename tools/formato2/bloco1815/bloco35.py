"""Bloco 3.5a (1815-1839, mundo inteiro). Mesmo método do bloco 1840-1869 (../b34/bloco34.py): partição do mundo por ano
(Natural Earth onde a fronteira da época é a de hoje, OpenHistoricalMap onde não é), nomes do mapa do app, correções uma por
linha (nomes35.py) e zonas pelas cidades (zonas35.py, pontos35.txt). Emenda com ../b34/bloco.pkl em emenda35.py."""
import json,collections,pickle,copy,os,re,sys,numpy as np
from mundo import partes,pol,carrega_ne
from zonas import zona,km2
from shapely.geometry import box,Polygon,Point,shape
from shapely.ops import unary_union
from shapely import make_valid
import cidade
sys.path.insert(0,'/home/user/paises-do-mundo/tools/formato2')
ANOS=range(1815,1840)
NE=dict(carrega_ne()); B=pickle.load(open('bruto.pkl','rb')); TAB=pickle.load(open('tab.pkl','rb')); ERAS=pickle.load(open('eras.pkl','rb'))
OH={r['id']:r for r in pickle.load(open('ohm.pkl','rb'))}; ON={i:r['n'] for i,r in OH.items()}
CL=pickle.load(open('clio.pkl','rb')); CID=cidade.le()
F23,_E=pickle.load(open('../b23/bloco.pkl','rb')); F31,NM31,_U=pickle.load(open('../b31/m3.pkl','rb')); B31=pickle.load(open('../b31/bruto.pkl','rb')); ON31={r['id']:r['n'] for r in pickle.load(open('../b31/ohm.pkl','rb'))}
F32,NM32,_U=pickle.load(open('../b32/m3.pkl','rb')); B32=pickle.load(open('../b32/bruto.pkl','rb')); ON32={r['id']:r['n'] for r in pickle.load(open('../b32/ohm.pkl','rb'))}
F33,NM33,_U=pickle.load(open('../b33/m3.pkl','rb')); D33=pickle.load(open('../b33/d2.pkl','rb')); B33=pickle.load(open('../b33/bruto.pkl','rb')); ON33={r['id']:r['n'] for r in pickle.load(open('../b33/ohm.pkl','rb'))}
F34,NM34,_U=pickle.load(open('../b34/m3.pkl','rb')); D34=pickle.load(open('../b34/d2.pkl','rb')); B34=pickle.load(open('../b34/bruto.pkl','rb')); ON34={r['id']:r['n'] for r in pickle.load(open('../b34/ohm.pkl','rb'))}
ADM=collections.defaultdict(lambda:collections.defaultdict(list))
for f in json.load(open('/home/user/work/dl/admin1.geojson'))['features']:
    p=f['properties']; ADM[p['adm0_a3']][p['name']].append(make_valid(shape(f['geometry'])))
def adm(k,*n):
    for x in n: assert x in ADM[k],(k,x,sorted(ADM[k]))
    return unary_union([g for x in n for g in ADM[k][x]])
faixa=lambda *p:Polygon(p)
def limpo(g,r=.012): return pol(make_valid(g)).buffer(-r).buffer(r*1.02) if not g.is_empty else g
def ohm(nome,ano,*paises):
    """a parte de uma forma do OHM, já repartida, nos países dados"""
    l=[g for a in (paises or B) for i,g in B[a][1][B[a][0][ano]].items() if i and ON[i]==nome]; assert l,(nome,ano,paises); return unary_union(l)
def sem(ano,*paises):
    '''a parte dos países sem nome no OHM'''
    return unary_union([g for a in paises for i,g in B[a][1][B[a][0][ano]].items() if not i])
def f23(k,ano=1946): return next(s for s in F23 if s['e']==k and s['y0']<=ano<=s['y1'])
def o31(nome,ano,*paises):
    l=[g for a in (paises or B31) for i,g in B31[a][1][B31[a][0][ano]].items() if i and ON31[i]==nome]; assert l,(nome,ano,paises); return unary_union(l)
def f31(nome,ano=1919):
    '''forma já pronta do bloco 1919-1945'''
    l=[s['g'] for s in F31 if NM31[s['e']]==nome and s['y0']<=ano<=s['y1']]; assert l,(nome,ano); return unary_union(l)
def o32(nome,ano,*paises):
    l=[g for a in (paises or B32) for i,g in B32[a][1][B32[a][0][ano]].items() if i and ON32[i]==nome]; assert l,(nome,ano,paises); return unary_union(l)
def f32(nome,ano=1900):
    '''forma já pronta do bloco 1900-1918'''
    l=[s['g'] for s in F32 if NM32[s['e']]==nome and s['y0']<=ano<=s['y1']]; assert l,(nome,ano); return unary_union(l)
def o33(nome,ano,*paises):
    l=[g for a in (paises or B33) for i,g in B33[a][1][B33[a][0][ano]].items() if i and ON33[i]==nome]; assert l,(nome,ano,paises); return unary_union(l)
def f33(nome,ano=1870):
    '''forma já pronta do bloco 1870-1899'''
    l=[s['g'] for s in F33 if NM33[s['e']]==nome and s['y0']<=ano<=s['y1']]; assert l,(nome,ano); return unary_union(l)
def o34(nome,ano,*paises):
    l=[g for a in (paises or B34) for i,g in B34[a][1][B34[a][0][ano]].items() if i and ON34[i]==nome]; assert l,(nome,ano,paises); return unary_union(l)
def f34(nome,ano=1840):
    '''forma já pronta do bloco 1840-1869'''
    l=[s['g'] for s in F34 if NM34[s['e']]==nome and s['y0']<=ano<=s['y1']]; assert l,(nome,ano); return unary_union(l)
def d33(t,paises,troca={},ano=1870):
    '''nos anos t, os países ficam divididos como na divisão já corrigida de 1870'''
    for y in anos(t):
        for a in paises.split(): D[y][a]=[[troca.get(n,n),g,o] for n,g,o in D33[ano][a]]
def d34(t,paises,troca={},ano=1840):
    '''nos anos t, os países ficam divididos como na divisão já corrigida de 1840'''
    for y in anos(t):
        for a in paises.split(): D[y][a]=[[troca.get(n,n),g,o] for n,g,o in D34[ano][a]]
D34.pop('Z',None)
# ---------- 1. nome de cada peça ----------
casa={}; lar=collections.defaultdict(collections.Counter)
for y in ANOS:
    s=collections.defaultdict(collections.Counter)
    for a in B:
        for i,(k,q) in TAB[a,y].items():
            if i:
                for m,p in q:
                    if m: s[m][ON[i]]+=k*p; lar[ON[i],y][m]+=k*p; lar[ON[i],0][m]+=k*p
    for m,c in s.items(): casa[y,m]=c.most_common(1)[0][0]
def padrao(a,y,i,k,q):
    q=[(m,p) for m,p in q if m]; m=q[0][0] if q else None
    if not i or k<450 or not m: return m
    n=ON[i]
    if casa.get((y,m))==n: return m
    c=[x for x,_ in lar[n,y].most_common() if casa.get((y,x))==n]
    if c: return c[0]
    c=[x for x,_ in lar[n,0].most_common() if any(casa.get((z,x))==n for z in ANOS)]
    c=[x for x in c if x in ERAS[y]] or c
    return c[0] if c else m
D={}   # ano -> país -> [[nome, forma]]
for y in ANOS:
    D[y]={}
    for a,(o,f) in B.items():
        L=[]
        for i,g in f[o[y]].items():
            k,q=TAB[a,y][i]; L.append([padrao(a,y,i,k,q),g,ON.get(i,'—')])
        # peça sem nome vai com a maior do país
        nm=max(((km2(g),n) for n,g,_ in L if n),default=(0,None))[1]
        for x in L: x[0]=x[0] or nm
        D[y][a]=L
def anos(t):
    out=[]
    for p in str(t).split(): 
        a,_,b=p.partition('-'); out+=range(int(a),int(b or a)+1)
    return out
CC={}
def corta(t,paises,g,novo,de=None,fonte=None):
    """nos anos t, a parte dos países dentro de g passa a se chamar novo (só das peças de nome ou fonte em 'de', se dado); g None = tudo"""
    n=0
    for y in anos(t):
        for a in paises.split():
            L=[]
            for nome,h,o in D[y][a]:
                if (de and nome not in de) or (fonte and o not in fonte): L.append([nome,h,o]); continue
                if g is None: L.append([novo,h,o]); n+=1; continue
                k=(id(h),id(g))
                if k not in CC: 
                    if not h.intersects(g): CC[k]=(None,h,h,g)
                    else:
                        d=pol(h.intersection(g)); r=pol(h.difference(g)); mi=lambda x:unary_union([p for p in partes(x) if not p.buffer(-.012).is_empty or p.area>.0008]) 
                        CC[k]=(mi(d),mi(r),h,g)
                d,r=CC[k][:2]
                if d is not None and not d.is_empty: L.append([novo,d,o]); n+=1
                if not r.is_empty: L.append([nome,r,o])
            D[y][a]=L
    if not n: print('SEM EFEITO',t,paises,novo)
def como(t,paises,ano,troca={}):
    """nos anos t, os países ficam divididos como no ano dado"""
    for y in anos(t):
        for a in paises.split(): D[y][a]=[[troca.get(n,n),g,o] for n,g,o in D[ano][a]]
_antes=set(globals())
if os.environ.get('GUARDADO'):
    globals().update(pickle.load(open('d1.pkl','rb')))   # retoma a divisão já corrigida
    import ast
    for arq in ('nomes35.py','africa35.py'):
        for nd_ in ast.parse(open(arq).read()).body:
            if isinstance(nd_,ast.FunctionDef) or isinstance(nd_,ast.Assign) and isinstance(nd_.value,ast.Lambda): exec(compile(ast.Module([nd_],[]),arq,'exec'))
else:
    exec(open('nomes35.py').read())   # correções
    _g={k:v for k,v in globals().items() if k not in _antes and k[0]!='_' and (hasattr(v,'geom_type') or isinstance(v,(str,list,tuple)))}; pickle.dump({**_g,'D':D},open('d1.pkl','wb'))
