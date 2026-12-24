"""Bloco 4.14: 840–849, mundo inteiro. Mesmo método do bloco 850-874 (../b78/bloco78.py): partição do mundo por ano
(Natural Earth onde a fronteira da época é a de hoje, OpenHistoricalMap onde não é), nomes do mapa do app, correções uma por
linha (nomes79.py) e zonas pelas cidades (zonas79.py, pontos79.txt). Emenda com ../b78/bloco.pkl em emenda79.py."""
import json,collections,pickle,copy,os,re,sys,numpy as np
from mundo import partes,pol,carrega_ne
from zonas import zona,km2
from shapely.geometry import box,Polygon,Point,shape
from shapely.ops import unary_union
from shapely import make_valid
import cidade
sys.path.insert(0,'/home/user/paises-do-mundo/tools/formato2')
ANOS=range(840,850)
NE=dict(carrega_ne()); B=pickle.load(open('bruto.pkl','rb')); TAB=pickle.load(open('tab.pkl','rb')); ERAS=pickle.load(open('eras.pkl','rb'))
OH={r['id']:r for r in pickle.load(open('ohm.pkl','rb'))}; ON={i:r['n'] for i,r in OH.items()}
CL=pickle.load(open('clio.pkl','rb')); CID=cidade.le()
F23,_E=pickle.load(open('../b23/bloco.pkl','rb'))
# divisões e formas dos blocos seguintes: carregadas só quando alguém pede (todas juntas passavam de 5 GB)
_mem={}
PRIM={31:1919,32:1900,33:1870,34:1840,35:1815,36:1800,37:1789,38:1763,39:1750,40:1733,41:1715,42:1700,43:1683,44:1660,45:1650,46:1635,47:1618,48:1600,49:1575,50:1550,51:1525,52:1500,53:1475,54:1450,55:1425,56:1400,57:1375,58:1350,59:1325,60:1300,61:1275,62:1250,63:1225,64:1200,65:1175,66:1150,67:1125,68:1100,69:1075,70:1050,71:1025,72:1000,73:975,74:950,75:925,76:900,77:875,78:850}   # bloco -> primeiro ano
def _le(k,arq):
    if (k,arq) not in _mem: _mem[k,arq]=pickle.load(open(f'../b{k}/{arq}.pkl','rb')); print('carregado',k,arq,flush=True)
    return _mem[k,arq]
def divide(ano):
    """a divisão já corrigida do ano dado (de 850 em diante)"""
    k=max((k for k in PRIM if PRIM[k]<=ano and k>=33),key=lambda k:PRIM[k]); return _le(k,'d2')[ano]
def _faz_f(k):
    def f(nome,ano=PRIM[k]):
        F,NM=_le(k,'m3')[:2]; l=[s['g'] for s in F if NM[s['e']]==nome and s['y0']<=ano<=s['y1']]; assert l,(k,nome,ano); return unary_union(l)
    return f
def _faz_d(k):
    def d(t,paises,troca={},ano=PRIM[k]):
        for y in anos(t):
            for a in paises.split(): D[y][a]=[[troca.get(n,n),g,o] for n,g,o in divide(ano)[a]]
    return d
def _faz_o(k):
    def o(nome,ano,*paises):
        Bk=_le(k,'bruto'); O={r['id']:r['n'] for r in _le(k,'ohm')}; l=[g for a in (paises or Bk) for i,g in Bk[a][1][Bk[a][0][ano]].items() if i and O[i]==nome]; assert l,(nome,ano,paises); return unary_union(l)
    return o
for _k in PRIM:
    globals()[f'f{_k}']=_faz_f(_k)
    if _k>=33: globals()[f'd{_k}']=_faz_d(_k)
    if _k<=35: globals()[f'o{_k}']=_faz_o(_k)
# Estados do Sacro Império e outras divisões internas do OpenHistoricalMap (ohmde/pega.py e ohmde/monta.py)
HRE={r['id']:r for f in('../b36/ohmde/hre.pkl','../b38/ohmde/hre.pkl') for r in pickle.load(open(f,'rb'))}; HRE.update({i:r for i,r in OH.items() if i not in HRE})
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
def h(*ids):
    '''formas do OpenHistoricalMap pelo número da relação'''
    return unary_union([HRE[i]['g'] for i in ids])
D={y:{a:[] for a in B} for y in ANOS}   # ano -> país -> [[nome, forma, fonte]]; nomes40.py parte da divisão já corrigida de 1800
def anos(t):
    out=[]
    for p in str(t).split(): 
        a,_,b=p.partition('-'); out+=range(int(a),int(b or a)+1)
    return out
CC={}
def corta(t,paises,g,novo,de=None,fonte=None):
    """nos anos t, a parte dos países dentro de g passa a se chamar novo (só das peças de nome ou fonte em 'de', se dado); g None = tudo"""
    n=0
    if de is not None and not de: print('ORIGEM VAZIA',t,paises,novo); return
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
    for arq in ('nomes79.py','africa79.py'):
        for nd_ in ast.parse(open(arq).read()).body:
            if isinstance(nd_,ast.FunctionDef) or isinstance(nd_,ast.Assign) and isinstance(nd_.value,ast.Lambda): exec(compile(ast.Module([nd_],[]),arq,'exec'))
else:
    exec(open('nomes79.py').read())   # correções
    _g={k:v for k,v in globals().items() if k not in _antes and k[0]!='_' and (hasattr(v,'geom_type') or isinstance(v,(str,list,tuple)))}; pickle.dump({**_g,'D':D},open('d1.pkl','wb'))
