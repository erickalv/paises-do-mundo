"""Onde a Cliopatria fica sozinha: células em que as outras fontes que têm dado concordam entre si e não com ela.
python3 divergencias.py [passo] -> tabela por entidade e resumo por ano"""
import collections, sys
from fontes import *
from multiprocessing import Pool
FO=('ohm','hb','atual'); TERRA=None
def um(ano):
    M=concordancia(ano); terra=unidades()>0; c=camada('clio',ano); o={f:camada(f,ano) for f in FO}
    ok=sum((M[c,o[f]]).astype(np.int8) for f in FO); tem=sum((o[f]>0).astype(np.int8) for f in FO); ctr=tem-ok
    v=terra&(c>0); km=CELL/1000
    # duas fontes contrárias que concordam entre si
    par=np.zeros_like(v); quem=np.zeros_like(c)
    for a,b in (('atual','hb'),('atual','ohm'),('ohm','hb')):
        x=M[o[a],o[b]]&~M[c,o[a]]&~M[c,o[b]]&~par; par|=x; quem[x]=o[a][x]
    cnt=collections.Counter()
    x=v&par&(ok==0)
    for (p,q),a in zip(*_grupos(c[x],quem[x],km[x])): cnt[(ORD[p-1],ORD[q-1])]+=a
    tot=km[terra].sum()
    r=[(~v&terra),v&(ok==0)&(tem==0),v&(ok==0)&(tem>0),x,v&(ok==1),v&(ok>=2)]
    vaz=terra&(c==0); dois=np.zeros_like(v)
    for a,b in (('atual','hb'),('atual','ohm'),('ohm','hb')): dois|=M[o[a],o[b]]
    return ano,[km[z&terra].sum()/tot for z in r+[vaz&dois]],cnt
def _grupos(a,b,w):
    if not len(a): return [],[]
    k=a.astype(np.int64)*10000+b; u,i=np.unique(k,return_inverse=True); return [(int(x//10000),int(x%10000)) for x in u],np.bincount(i,weights=w).tolist()
if __name__=='__main__':
    passo=int(sys.argv[1]) if len(sys.argv)>1 else 10; unidades(); hist()
    anos=list(range(1000,1301,passo))
    with Pool(4) as p: res=p.map(um,anos)
    print('ano  sem Clio | Clio só | Clio contra alguma | (dessas, 2 fontes juntas contra) | confirmada por 1 | por 2+ || vazio da Clio com 2 fontes de acordo')
    for a,r,_ in res:
        if a%50==0: print(a,' '.join(f'{x:6.1%}' for x in r))
    tot=collections.defaultdict(lambda:[0,0,None,None])
    for a,_,c in res:
        for k,v in c.items(): t=tot[k]; t[0]+=v*passo; t[1]=max(t[1],v); t[2]=t[2] or a; t[3]=a
    print('\nCliopatria diz -> duas outras dizem: mil km² máx, anos'); 
    for k,t in sorted(tot.items(),key=lambda x:-x[1][0])[:75]: print(f'{k[0]} -> {k[1]}: {t[1]:.0f}k {t[2]}-{t[3]}')
