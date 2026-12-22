"""Territórios menores dentro de um Estado maior (Baviera, Áustria, Saboia... dentro do Sacro Império), que a Cliopatria só traz a partir de 1260.
python3 membros.py FORMAS.json SAIDA.json
O nome e o lugar vêm do mapa atual (conferido à mão); o limite dele segue as províncias de hoje, por isso a linha é sempre solta (salvo costa e a
fronteira do próprio Estado maior) e a certeza é baixa. Entra logo acima do Estado maior e embaixo de tudo o que a Cliopatria já traz ali.
Forma extra: m = nome do membro, e = entidade dele, d = Estado maior."""
import collections, json, re, sys, unicodedata, numpy as np
from shapely import make_valid, set_precision
from shapely.geometry import LineString, Polygon
from shapely.ops import unary_union
from fontes import *
MAIOR=('sri','arles','franca','hungria')
# nomes de região (o recorte é o de um país de hoje, não o de um membro): ali fica só o Estado maior
REGIAO=re.compile(r'\((terras|estados|disputad|marca de verona)|sacro império|terras saxãs|e outros|^estados d|^países baixos|^vêneto|^reino da frança|^sacro|\(suábia\)|\(ducado da saxônia\)|\(reino da itália\)',re.I)
JUNTA={'Lucca (Marca da Toscana)':'Marca da Toscana'}
MIN=800   # km²
def limpa(g):
    g=make_valid(g); return unary_union([x for x in getattr(g,'geoms',[g]) if x.geom_type in('Polygon','MultiPolygon')])
if __name__=='__main__':
    S=json.load(open(sys.argv[1])); terra=unidades()
    G={s['id']:limpa(unary_union([Polygon(p[0],p[1:]).buffer(0) for p in s['p']])) for s in S if s['e'] in MAIOR}
    pol={}
    def unidade(u):
        if u not in pol: pol[u]=unary_union([Polygon(t).buffer(.3) for t in TRI[u] if Polygon(t).area>0]).buffer(-.3)
        return pol[u]
    TRI={u:(t*100) for u,t in le_fil3(os.path.join(ASSETS,'hist/f1900.bin'))}
    # nome -> unidades, ano a ano, onde a Cliopatria só tem o Estado maior por cima
    km=np.bincount(terra.ravel(),weights=CELL.ravel()); vivos=collections.defaultdict(list)
    eras=[(e,max(1000,e['y0']),min(1300,e['y1'])) for e in hist()['eras'] if e['y0']<=1300 and e['y1']>=1000]
    for e,a,b in eras:
        g=collections.defaultdict(list)
        for u in range(len(e['m'])):
            if u+1>=len(km) or not km[u+1]: continue
            n=e['u'][e['m'][u]][0]; n=JUNTA.get(n,n)
            if n and not REGIAO.search(n): g[n].append(u)
        for n,us in g.items():
            x=TAB.de_app(n)
            if not x: continue
            L=vivos[n]
            if L and L[-1][2]==us and L[-1][1]==a-1: L[-1][1]=b
            else: L.append([a,b,us])
    novas=[]; mapa=collections.defaultdict(list)
    for s in S: mapa[s['e']].append(s)
    for d in MAIOR:
        for n,L in vivos.items():
            x=TAB.de_app(n)
            for a,b,us in L:
                if x!=d and d not in TAB.acima(x,a): continue
                if n==TAB.e[d]['pt'] or sum(km[u+1] for u in us)<MIN: continue
                U=None
                for s in mapa[d]:
                    y0,y1=max(a,s['y0']),min(b,s['y1'])
                    # se a própria entidade já tem forma da Cliopatria nesses anos, ela basta
                    if y0>y1: continue
                    livres=[y for y in range(y0,y1+1) if x==d or not any(t['y0']<=y<=t['y1'] and t['f']!='historical-basemaps' for t in mapa[x])]
                    if not livres: continue
                    if U is None: U=unary_union([unidade(u) for u in us]).buffer(1).buffer(-1)
                    g=limpa(U.intersection(G[s['id']]))
                    if g.area<.4*U.area or g.area<800: continue
                    g=limpa(set_precision(limpa(g.buffer(-3).buffer(3)).intersection(G[s['id']]).simplify(2),1)); fim=limpa(G[s['id']]).boundary.buffer(4); P=[];K=[]
                    for p in getattr(g,'geoms',[g]):
                        if p.area<60: continue
                        rr=[];kk=[]
                        for r in [p.exterior,*p.interiors]:
                            q=[[round(c[0]),round(c[1])] for c in r.coords]; q=[c for i,c in enumerate(q) if not i or c!=q[i-1]]
                            if len(q)<4: continue
                            ok=[fim.contains(LineString([a_,b_])) for a_,b_ in zip(q,q[1:])]; k=[]; at=True
                            for i,o in enumerate(ok):
                                if o!=at: k.append(i); at=o
                            rr.append(q); kk.append(k)
                        if rr: P.append(rr); K.append(kk)
                    if not P: continue
                    i=0
                    while i<len(livres):
                        j=i
                        while j+1<len(livres) and livres[j+1]==livres[j]+1: j+=1
                        novas.append((s['id'],dict(e=x,n=n,m=n,d=d,y0=livres[i],y1=livres[j],c=0,f='mapa atual',p=P,k=K))); i=j+1
    por=collections.defaultdict(list)
    for i,s in novas: por[i].append(s)
    out=[]
    for s in S:
        out.append(s); out+=sorted(por[s['id']],key=lambda t:-sum(abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(p[0],p[0][1:]))) for p in t['p']))
    for i,s in enumerate(out): s['id']=i
    json.dump(out,open(sys.argv[2],'w'),separators=(',',':'),ensure_ascii=False)
    print(len(novas),'formas de membros;',len({s['m'] for _,s in novas}),'nomes; total',len(out))
    for y in(1000,1100,1200,1300): print(y,sorted({s['m'] for _,s in novas if s['y0']<=y<=s['y1']}))
