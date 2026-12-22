"""Religião, forma de Estado, líder e bandeira de cada entidade, ano a ano, tirados do que o app já tem conferido.
python3 atributos.py FORMAS.json NOMES.json SAIDA.json
Procura pelo nome que a entidade tem no ano; se não houver, pelos outros nomes dela no mapa atual, sempre no MESMO ano. Nada é copiado
de um ano para outro nem de um Estado para outro: o que falta fica em branco e sai no relatório.
Religião e forma: na falta, atributos.txt e depois a regra do próprio app (tools/religion/rules.txt e tools/leaders/kinds.py) aplicada ao nome em português."""
import collections, json, os, sys
from grid import RAIZ, ASSETS, hist
sys.path[:0]=[os.path.join(RAIZ,'tools/religion'),os.path.join(RAIZ,'tools/leaders')]
import kinds
import importlib; REL=importlib.import_module('gen-religion')
formas,nomes,saida=sys.argv[1:]
S=json.load(open(formas)); N=json.load(open(nomes)); L=json.load(open(f'{ASSETS}/leaders.json')); R=json.load(open(f'{ASSETS}/religion.json'))
regras=REL.read_rules(os.path.join(REL.HERE,'rules.txt'))
def area(s):   # graus², só para pesar o relatório
    a=lambda r: abs(sum(p[0]*q[1]-q[0]*p[1] for p,q in zip(r,r[1:])))/2e4
    return sum(a(p[0])-sum(map(a,p[1:])) for p in s['p'])
viva=collections.defaultdict(lambda: collections.defaultdict(float))
for s in S:
    a=area(s)
    for y in range(s['y0'],s['y1']+1): viva[s['e']][y]+=a
band=collections.defaultdict(dict)   # nome -> ano -> bandeira
for e in hist()['eras']:
    if e['y1']<1000 or e['y0']>1300: continue
    for u in e['u']:
        if u[0] and u[1]!='blank':
            for y in range(max(1000,e['y0']),min(1300,e['y1'])+1): band[u[0]][y]=u[1]
em=lambda t,y: next((x[2] for x in t or () if x[0]<=y<=x[1]),None)
def regra(nome,y):
    c=next((c for c,a,b,rx,_ in regras if a<=y<=b and rx.search(nome)),None); return REL.LABELS.get(c)
EXTRA=collections.defaultdict(list)
for n,l in enumerate(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'atributos.txt'),encoding='utf-8'),1):
    if not l.strip() or l[0]=='#': continue
    tipo,ents,anos,v=[x.strip() for x in l.split('|')]; a,b=map(int,anos.split('-')) if anos!='*' else (-9999,9999)
    if tipo=='religiao': v=REL.LABELS[v]
    for e in ents.split():
        if e not in N: raise SystemExit(f'atributos.txt:{n}: entidade desconhecida {e}')
        EXTRA[tipo,e].append((a,b,v))
def forma(nome): return next((t for rx,t in kinds.KEYS if rx.search(nome)),None)
CAMPOS={'religiao':lambda n,y: em(R.get(n),y),'forma':lambda n,y: em(L['t'].get(n),y),'lider':lambda n,y: em(L['l'].get(n),y),'titulo':lambda n,y: em(L['c'].get(n),y),
        'foto':lambda n,y: em(L['lp'].get(n),y),'bandeira':lambda n,y: band.get(n,{}).get(y)}
out={}; tot=collections.Counter(); falta=collections.defaultdict(collections.Counter)
for e,anos in viva.items():
    outros=list(dict.fromkeys([x[2] for x in N[e]['nomes']]+[N[e]['pt']])); r=out[e]={k:[] for k in CAMPOS}
    for y,a in sorted(anos.items()):
        do_ano=em(N[e]['nomes'],y); cand=([do_ano] if do_ano else [])+[n for n in outros if n!=do_ano]; tot['area']+=a
        dono=next((n for n in cand if CAMPOS['lider'](n,y)),None)   # líder, título e foto saem sempre do mesmo nome
        for k,f in CAMPOS.items():
            v=(f(dono,y) if dono else None) if k in('lider','titulo','foto') else next((v for n in cand if (v:=f(n,y))),None)
            if k=='religiao' and not v: v=em(EXTRA[k,e],y) or (regra(N[e]['pt'],y) if not EXTRA[k,e] else None)
            if k=='forma' and not v: v=em(EXTRA[k,e],y) or forma(N[e]['pt'])
            if not v: falta[k][e]+=a; continue
            tot[k]+=a; t=r[k]
            if t and t[-1][2]==v and t[-1][1]==y-1: t[-1][1]=y
            else: t.append([y,y,v])
json.dump({e:{k:v for k,v in r.items() if v} for e,r in sorted(out.items())},open(saida,'w'),ensure_ascii=False,indent=0)
print(len(out),'entidades; parte da área × anos com dado:',', '.join(f'{k} {tot[k]/tot["area"]:.0%}' for k in CAMPOS))
for k in CAMPOS:
    if k!='foto': print(f'falta {k}:',', '.join(f'{N[e]["pt"]} {a/tot["area"]:.1%}' for e,a in falta[k].most_common(30)),f'(+{max(0,len(falta[k])-30)})')
