"""Bloco 3.10a (1575-1599, mundo inteiro). Mesmo método do bloco 1600-1617 (../b48/bloco48.py): partição do mundo por ano
(Natural Earth onde a fronteira da época é a de hoje, OpenHistoricalMap onde não é), nomes do mapa do app, correções uma por
linha (nomes49.py) e zonas pelas cidades (zonas49.py, pontos49.txt). Emenda com ../b48/bloco.pkl em emenda49.py."""
import json,collections,pickle,copy,os,re,sys,numpy as np
from mundo import partes,pol,carrega_ne
from zonas import zona,km2
from shapely.geometry import box,Polygon,Point,shape
from shapely.ops import unary_union
from shapely import make_valid
import cidade
sys.path.insert(0,'/home/user/paises-do-mundo/tools/formato2')
ANOS=range(1575,1600)
NE=dict(carrega_ne()); B=pickle.load(open('bruto.pkl','rb')); TAB=pickle.load(open('tab.pkl','rb')); ERAS=pickle.load(open('eras.pkl','rb'))
OH={r['id']:r for r in pickle.load(open('ohm.pkl','rb'))}; ON={i:r['n'] for i,r in OH.items()}
CL=pickle.load(open('clio.pkl','rb')); CID=cidade.le()
F23,_E=pickle.load(open('../b23/bloco.pkl','rb')); F31,NM31,_U=pickle.load(open('../b31/m3.pkl','rb')); B31=pickle.load(open('../b31/bruto.pkl','rb')); ON31={r['id']:r['n'] for r in pickle.load(open('../b31/ohm.pkl','rb'))}
F32,NM32,_U=pickle.load(open('../b32/m3.pkl','rb')); B32=pickle.load(open('../b32/bruto.pkl','rb')); ON32={r['id']:r['n'] for r in pickle.load(open('../b32/ohm.pkl','rb'))}
F33,NM33,_U=pickle.load(open('../b33/m3.pkl','rb')); D33=pickle.load(open('../b33/d2.pkl','rb')); B33=pickle.load(open('../b33/bruto.pkl','rb')); ON33={r['id']:r['n'] for r in pickle.load(open('../b33/ohm.pkl','rb'))}
F34,NM34,_U=pickle.load(open('../b34/m3.pkl','rb')); D34=pickle.load(open('../b34/d2.pkl','rb')); B34=pickle.load(open('../b34/bruto.pkl','rb')); ON34={r['id']:r['n'] for r in pickle.load(open('../b34/ohm.pkl','rb'))}
F35,NM35,_U=pickle.load(open('../b35/m3.pkl','rb')); D35=pickle.load(open('../b35/d2.pkl','rb')); B35=pickle.load(open('../b35/bruto.pkl','rb')); ON35={r['id']:r['n'] for r in pickle.load(open('../b35/ohm.pkl','rb'))}   # 1800-1839
F36,NM36,_U=pickle.load(open('../b36/m3.pkl','rb')); D36=pickle.load(open('../b36/d2.pkl','rb'))
F37,NM37,_U=pickle.load(open('../b37/m3.pkl','rb'))
F38,NM38,_U=pickle.load(open('../b38/m3.pkl','rb'))
F39,NM39,_U=pickle.load(open('../b39/m3.pkl','rb')); D39=pickle.load(open('../b39/d2.pkl','rb')); Z39=D39.pop('Z')
F40,NM40,_U=pickle.load(open('../b40/m3.pkl','rb')); D40=pickle.load(open('../b40/d2.pkl','rb')); Z40=D40.pop('Z')
F41,NM41,_U=pickle.load(open('../b41/m3.pkl','rb')); D41=pickle.load(open('../b41/d2.pkl','rb')); Z41=D41.pop('Z')
F42,NM42,_U=pickle.load(open('../b42/m3.pkl','rb')); D42=pickle.load(open('../b42/d2.pkl','rb')); Z42=D42.pop('Z')
F43,NM43,_U=pickle.load(open('../b43/m3.pkl','rb')); D43=pickle.load(open('../b43/d2.pkl','rb')); Z43=D43.pop('Z')
F44,NM44,_U=pickle.load(open('../b44/m3.pkl','rb')); D44=pickle.load(open('../b44/d2.pkl','rb')); Z44=D44.pop('Z')
F45,NM45,_U=pickle.load(open('../b45/m3.pkl','rb')); D45=pickle.load(open('../b45/d2.pkl','rb')); Z45=D45.pop('Z')
F46,NM46,_U=pickle.load(open('../b46/m3.pkl','rb')); D46=pickle.load(open('../b46/d2.pkl','rb')); Z46=D46.pop('Z')
F47,NM47,_U=pickle.load(open('../b47/m3.pkl','rb')); D47=pickle.load(open('../b47/d2.pkl','rb')); Z47=D47.pop('Z')
F48,NM48,_U=pickle.load(open('../b48/m3.pkl','rb')); D48=pickle.load(open('../b48/d2.pkl','rb')); Z48=D48.pop('Z')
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
def f35(nome,ano=1815):
    '''forma já pronta do bloco 1815-1839'''
    l=[s['g'] for s in F35 if NM35[s['e']]==nome and s['y0']<=ano<=s['y1']]; assert l,(nome,ano); return unary_union(l)
def o35(nome,ano,*paises):
    l=[g for a in (paises or B35) for i,g in B35[a][1][B35[a][0][ano]].items() if i and ON35[i]==nome]; assert l,(nome,ano,paises); return unary_union(l)
def f36(nome,ano=1800):
    '''forma já pronta do bloco 1800-1814'''
    l=[s['g'] for s in F36 if NM36[s['e']]==nome and s['y0']<=ano<=s['y1']]; assert l,(nome,ano); return unary_union(l)
def d36(t,paises,troca={},ano=1800):
    '''nos anos t, os países ficam divididos como na divisão já corrigida de 1800'''
    for y in anos(t):
        for a in paises.split(): D[y][a]=[[troca.get(n,n),g,o] for n,g,o in D36[ano][a]]
def d39(t,paises,troca={},ano=1750):
    '''nos anos t, os países ficam divididos como na divisão já corrigida de 1750'''
    for y in anos(t):
        for a in paises.split(): D[y][a]=[[troca.get(n,n),g,o] for n,g,o in D39[ano][a]]
def d40(t,paises,troca={},ano=1733):
    '''nos anos t, os países ficam divididos como na divisão já corrigida de 1733'''
    for y in anos(t):
        for a in paises.split(): D[y][a]=[[troca.get(n,n),g,o] for n,g,o in D40[ano][a]]
def f40(nome,ano=1733):
    '''forma já pronta do bloco 1733-1749'''
    l=[s['g'] for s in F40 if NM40[s['e']]==nome and s['y0']<=ano<=s['y1']]; assert l,(nome,ano); return unary_union(l)
def d41(t,paises,troca={},ano=1715):
    '''nos anos t, os países ficam divididos como na divisão já corrigida de 1715'''
    for y in anos(t):
        for a in paises.split(): D[y][a]=[[troca.get(n,n),g,o] for n,g,o in D41[ano][a]]
def f41(nome,ano=1715):
    '''forma já pronta do bloco 1715-1732'''
    l=[s['g'] for s in F41 if NM41[s['e']]==nome and s['y0']<=ano<=s['y1']]; assert l,(nome,ano); return unary_union(l)
def d42(t,paises,troca={},ano=1700):
    '''nos anos t, os países ficam divididos como na divisão já corrigida de 1700'''
    for y in anos(t):
        for a in paises.split(): D[y][a]=[[troca.get(n,n),g,o] for n,g,o in D42[ano][a]]
def f42(nome,ano=1700):
    '''forma já pronta do bloco 1700-1714'''
    l=[s['g'] for s in F42 if NM42[s['e']]==nome and s['y0']<=ano<=s['y1']]; assert l,(nome,ano); return unary_union(l)
def d43(t,paises,troca={},ano=1683):
    '''nos anos t, os países ficam divididos como na divisão já corrigida de 1683'''
    for y in anos(t):
        for a in paises.split(): D[y][a]=[[troca.get(n,n),g,o] for n,g,o in D43[ano][a]]
def f43(nome,ano=1683):
    '''forma já pronta do bloco 1683-1699'''
    l=[s['g'] for s in F43 if NM43[s['e']]==nome and s['y0']<=ano<=s['y1']]; assert l,(nome,ano); return unary_union(l)
def d44(t,paises,troca={},ano=1660):
    '''nos anos t, os países ficam divididos como na divisão já corrigida de 1660'''
    for y in anos(t):
        for a in paises.split(): D[y][a]=[[troca.get(n,n),g,o] for n,g,o in D44[ano][a]]
def f44(nome,ano=1660):
    '''forma já pronta do bloco 1660-1682'''
    l=[s['g'] for s in F44 if NM44[s['e']]==nome and s['y0']<=ano<=s['y1']]; assert l,(nome,ano); return unary_union(l)
def d45(t,paises,troca={},ano=1650):
    '''nos anos t, os países ficam divididos como na divisão já corrigida de 1650'''
    for y in anos(t):
        for a in paises.split(): D[y][a]=[[troca.get(n,n),g,o] for n,g,o in D45[ano][a]]
def f45(nome,ano=1650):
    '''forma já pronta do bloco 1650-1659'''
    l=[s['g'] for s in F45 if NM45[s['e']]==nome and s['y0']<=ano<=s['y1']]; assert l,(nome,ano); return unary_union(l)
def d46(t,paises,troca={},ano=1635):
    '''nos anos t, os países ficam divididos como na divisão já corrigida de 1635'''
    for y in anos(t):
        for a in paises.split(): D[y][a]=[[troca.get(n,n),g,o] for n,g,o in D46[ano][a]]
def f46(nome,ano=1635):
    '''forma já pronta do bloco 1635-1649'''
    l=[s['g'] for s in F46 if NM46[s['e']]==nome and s['y0']<=ano<=s['y1']]; assert l,(nome,ano); return unary_union(l)
def d47(t,paises,troca={},ano=1618):
    '''nos anos t, os países ficam divididos como na divisão já corrigida de 1618'''
    for y in anos(t):
        for a in paises.split(): D[y][a]=[[troca.get(n,n),g,o] for n,g,o in D47[ano][a]]
def f47(nome,ano=1618):
    '''forma já pronta do bloco 1618-1634'''
    l=[s['g'] for s in F47 if NM47[s['e']]==nome and s['y0']<=ano<=s['y1']]; assert l,(nome,ano); return unary_union(l)
def d48(t,paises,troca={},ano=1600):
    '''nos anos t, os países ficam divididos como na divisão já corrigida de 1600'''
    for y in anos(t):
        for a in paises.split(): D[y][a]=[[troca.get(n,n),g,o] for n,g,o in D48[ano][a]]
def f48(nome,ano=1600):
    '''forma já pronta do bloco 1600-1617'''
    l=[s['g'] for s in F48 if NM48[s['e']]==nome and s['y0']<=ano<=s['y1']]; assert l,(nome,ano); return unary_union(l)
def f39(nome,ano=1750):
    '''forma já pronta do bloco 1750-1762'''
    l=[s['g'] for s in F39 if NM39[s['e']]==nome and s['y0']<=ano<=s['y1']]; assert l,(nome,ano); return unary_union(l)
def f38(nome,ano=1763):
    '''forma já pronta do bloco 1763-1788'''
    l=[s['g'] for s in F38 if NM38[s['e']]==nome and s['y0']<=ano<=s['y1']]; assert l,(nome,ano); return unary_union(l)
def f37(nome,ano=1789):
    '''forma já pronta do bloco 1789-1799'''
    l=[s['g'] for s in F37 if NM37[s['e']]==nome and s['y0']<=ano<=s['y1']]; assert l,(nome,ano); return unary_union(l)
def h(*ids):
    '''formas do OpenHistoricalMap pelo número da relação'''
    return unary_union([HRE[i]['g'] for i in ids])
def d35(t,paises,troca={},ano=1815):
    '''nos anos t, os países ficam divididos como na divisão já corrigida de 1815'''
    for y in anos(t):
        for a in paises.split(): D[y][a]=[[troca.get(n,n),g,o] for n,g,o in D35[ano][a]]
D35.pop('Z',None); D36.pop('Z',None)
def d33(t,paises,troca={},ano=1870):
    '''nos anos t, os países ficam divididos como na divisão já corrigida de 1870'''
    for y in anos(t):
        for a in paises.split(): D[y][a]=[[troca.get(n,n),g,o] for n,g,o in D33[ano][a]]
def d34(t,paises,troca={},ano=1840):
    '''nos anos t, os países ficam divididos como na divisão já corrigida de 1840'''
    for y in anos(t):
        for a in paises.split(): D[y][a]=[[troca.get(n,n),g,o] for n,g,o in D34[ano][a]]
D34.pop('Z',None)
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
    for arq in ('nomes49.py','africa49.py'):
        for nd_ in ast.parse(open(arq).read()).body:
            if isinstance(nd_,ast.FunctionDef) or isinstance(nd_,ast.Assign) and isinstance(nd_.value,ast.Lambda): exec(compile(ast.Module([nd_],[]),arq,'exec'))
else:
    exec(open('nomes49.py').read())   # correções
    _g={k:v for k,v in globals().items() if k not in _antes and k[0]!='_' and (hasattr(v,'geom_type') or isinstance(v,(str,list,tuple)))}; pickle.dump({**_g,'D':D},open('d1.pkl','wb'))
