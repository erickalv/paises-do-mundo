"""As quatro fontes na mesma grade e com a mesma numeração de entidades (entidades.txt).
camada(fonte, ano) -> matriz int16: 0 = a fonte não diz nada ali; k = ORD[k-1]."""
import json, os, pickle, sys, numpy as np
from grid import *
from entidades import Tabela
from shapely.geometry import shape
PILOTO=os.environ.get('PILOTO','/home/user/pilot'); DL=os.environ.get('DL','/home/user/work/dl')
TAB=Tabela(wd=json.load(open(f'{PILOTO}/names-wd.json'))); ORD=list(TAB.e); IDX={i:k+1 for k,i in enumerate(ORD)}
SNAPS=[1000,1100,1200,1279,1300]
def _ano(s,padrao): return int(s[:4]) if s else padrao
def _carrega():
    arq=f'{PILOTO}/fontes.pkl'
    aqui=os.path.dirname(os.path.abspath(__file__))
    ent=[*(f'{aqui}/{x}' for x in('entidades.txt','entidades.py','fontes.py','grid.py')),f'{PILOTO}/eu.pkl',f'{PILOTO}/names-wd.json',f'{DL}/ohm-polys.jsonl',*(f'{DL}/hb/world_{s}.geojson' for s in SNAPS)]
    if os.path.exists(arq) and os.path.getmtime(arq)>max(map(os.path.getmtime,ent)): return pickle.load(open(arq,'rb'))
    r={'clio':[],'ohm':[],'hb':[]}
    for p,g in pickle.load(open(f'{PILOTO}/eu.pkl','rb')):
        if p['Type']=='POLITY': r['clio'].append((p['FromYear'],p['ToYear'],TAB.de_clio(p['Name']),g.intersection(JAN).buffer(0),p['Name']))
    for l in open(f'{DL}/ohm-polys.jsonl'):
        o=json.loads(l)
        try: a,b=_ano(o['s'],-9999),_ano(o['e'],9999)
        except ValueError: continue
        if b<1000 or a>1300: continue
        g=shape(o['g']).buffer(0)
        if not g.intersects(JAN): continue
        i=TAB.de_ohm(o.get('wd'),o['name']) or TAB.de_ohm(o.get('wd'),o.get('name_en'))
        # situação em 31/dez: vale até o ano anterior ao do fim
        if i: r['ohm'].append((a,b-1,i,g.intersection(JAN).buffer(0),o['name']))
    for k,sy in enumerate(SNAPS):
        fim=SNAPS[k+1]-1 if k+1<len(SNAPS) else 1300
        for f in json.load(open(f'{DL}/hb/world_{sy}.geojson'))['features']:
            n=f['properties'].get('NAME')
            if not n: continue
            g=shape(f['geometry']).buffer(0)
            if g.intersects(JAN): r['hb'].append((sy,fim,TAB.de_hb(n,sy),g.intersection(JAN),n))
    for v in r.values(): v[:]=[x for x in v if not x[3].is_empty]; v.sort(key=lambda x:-x[3].area)
    for k,v in r.items():
        sem={(x[4],x[0],round(x[3].area,2)) for x in v if not x[2]}
        if sem: print('sem entidade em',k,sorted(sem),file=sys.stderr)
        v[:]=[x for x in v if x[2]]
    pickle.dump(r,open(arq,'wb')); return r
F=_carrega()
def camada(fonte,ano,so_estados=True):
    if fonte=='atual':
        c,n=atual(ano); return np.array([0]+[IDX.get(TAB.de_app(x) if x else None,0) for x in n],np.int16)[c]
    fs=[(g,IDX[i]) for a,b,i,g,_ in F[fonte] if a<=ano<=b]
    return rasterize(fs,out_shape=(H,W),transform=T,fill=0,dtype='int16') if fs else np.zeros((H,W),np.int16)
def concordancia(ano):
    """matriz K x K: as entidades concordam no ano (iguais ou uma acima da outra); índice 0 = sem dado, não concorda"""
    k=len(ORD)+1; m=np.zeros((k,k),bool); ac=[TAB.acima(i,ano) for i in ORD]
    for a,s in enumerate(ac):
        for x in s: m[a+1,IDX[x]]=m[IDX[x],a+1]=True
    return m
