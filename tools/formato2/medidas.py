"""Antes e depois: python3 medidas.py NOME=ARQ.json ... (o nome 'antes' usa os nomes do hb/Cliopatria pela tabela)
Por ano: terra sem dono; concordância (por área) com cada fonte; área em que 2 fontes juntas discordam; saltos de um ano para o outro."""
import json, pickle, sys, numpy as np
from multiprocessing import Pool
from shapely.geometry import Polygon, MultiPolygon
from fontes import *
_t=None
def TERRA():
    '''a terra de verdade: o preenchimento do app passa um pouco da costa, para dentro do mar'''
    global _t
    if _t is None: _t=(unidades()>0)&mask(pickle.load(open(f'{PILOTO}/land.pkl','rb')))
    return _t
def carrega(arq):
    S=[]
    for s in json.load(open(arq)):
        e=s.get('e') or TAB.de_clio(s['n']) or next((TAB.de_hb(s['n'],y) for y in SNAPS if TAB.de_hb(s['n'],y)),None)
        # o contorno no formato do app: furos incluídos
        S.append((s['y0'],s['y1'],IDX[e],[{'type':'Polygon','coordinates':[[(x/100,y/100) for x,y in r] for r in p]} for p in s['p'] if len(p[0])>3]))
    return S
def topo(S,y):
    fs=[(g,i) for a,b,i,gs in S if a<=y<=b for g in gs]; return rasterize(fs,out_shape=(H,W),transform=T,fill=0,dtype='int16')
def um(arg):
    nome,S,y=arg; terra=TERRA(); km=CELL*terra; t=km.sum(); l=topo(S,y); M=concordancia(y); o={f:camada(f,y) for f in('atual','ohm','hb')}
    r=[km[l==0].sum()/t]
    for f,x in o.items(): v=(l>0)&(x>0); r.append(km[v&M[l,x]].sum()/max(1,km[v].sum()))
    par=np.zeros_like(terra)
    for a,b in(('atual','hb'),('atual','ohm'),('ohm','hb')): par|=M[o[a],o[b]]&~M[l,o[a]]&~M[l,o[b]]
    r.append(km[par&(l>0)].sum()/t); return nome,y,r,l
if __name__=='__main__':
    TERRA(); hist(); cj={k:carrega(v) for k,v in(a.split('=') for a in sys.argv[1:])}
    anos=list(range(1000,1301,5))
    with Pool(4) as p: res=p.map(um,[(n,S,y) for n,S in cj.items() for y in anos],chunksize=4)
    terra=TERRA(); km=CELL*terra
    print('fonte: sem dono | concorda atual | OHM | hb | duas fontes juntas contra')
    for n in cj:
        L=[(y,r,l) for nn,y,r,l in res if nn==n]
        for y,r,_ in L:
            if y%50==0: print(f'{n:7}{y}',' '.join(f'{x:6.1%}' for x in r))
        print(f'{n:7}média',' '.join(f'{x:6.1%}' for x in np.mean([r for _,r,_ in L],0)))
        pul=[(km[a[2]!=b[2]].sum()/1000,b[0]) for a,b in zip(L,L[1:])]; print('   área que troca de dono a cada 5 anos (mil km²): média',round(np.mean([x for x,_ in pul])),'maiores',[(y,round(x)) for x,y in sorted(pul,reverse=True)[:8]])
        import collections; c=collections.Counter()
        for y,r,l in L:
            M=concordancia(y); at=camada('atual',y); hb=camada('hb',y); oh=camada('ohm',y)
            x=(l>0)&terra&((M[at,hb]&~M[l,at]&~M[l,hb])|(M[at,oh]&~M[l,at]&~M[l,oh])); q=l[x].astype(np.int64)*1000+at[x]
            u,i=np.unique(q,return_inverse=True)
            for k,w in zip(u,np.bincount(i,weights=km[x]/1000)): c[k,]+=w
        print('   maiores divergências contra 2 fontes:','; '.join(f'{ORD[k//1000-1]}→{ORD[k%1000-1]} {w/len(L):.0f}k' for (k,),w in c.most_common(28)))
