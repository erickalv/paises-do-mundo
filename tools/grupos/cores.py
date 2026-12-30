"""cor de cada império no mapa: o número (0 a 7) na lista "land" dos temas, escolhido para não repetir a cor de quem faz fronteira com ele.
Uso: python3 tools/grupos/cores.py   (depois de gera.py; ~1 min) -> cores.json, que gera.py leva para grupos.json ("k")

O app dá a cor de um território pelo nome dele (AppModel.terrColor). Com um império inteiro de uma cor só, a coincidência aparece: o Sacro
Império e a França tinham a mesma. Aqui a fronteira comum é medida no mapa de 20 em 20 anos e ganha a cor com menos vizinhança igual.
Antes de 1000 as formas são do mapa antigo: ali vale a distância entre os lugares dos nomes, contra o tamanho dos territórios.
O território com o mesmo nome do império fica com a cor dele também nos outros anos (Reino da França depois de 1531)."""
import collections,json,os
from multiprocessing import Pool
import numpy as np
AQUI=os.path.dirname(os.path.abspath(__file__)); N=8
em=lambda T,a:any(p<=a<=q for p,q in T)
def grupos(): return [g for g in json.load(open(os.path.join(AQUI,'../../android/app/src/main/assets/grupos.json'))) if g.get('t')!='vinculo']
def jhash(t):
    h=0
    for i in range(0,len(b:=t.encode('utf-16-le')),2): h=(h*31+(b[i]|b[i+1]<<8))&0xffffffff
    return h-(1<<32) if h>>31 else h
def vizinhos(a):
    """fronteiras do ano entre donos diferentes: {(dono, dono): pontos}; dono = código do grupo ou nome do território"""
    G=grupos(); NOMES={g['n']:'#'+g['id'] for g in G}
    def dono_de(b): return next(('#'+g['id'] for g in G if em(g['p'].get(b,[])+g['m'].get(b,[]),a)),NOMES.get(b,b))
    c=collections.Counter()
    if a<1000:
        import mapa
        U=[u for u in mapa.unidades(a) if u['n']]; lo,la,r=(np.array([f(u) for u in U]) for f in(lambda u:u['lon'],lambda u:u['lat'],lambda u:(max(u['sr'],0)/np.pi)**.5)); lo,la=np.radians(lo),np.radians(la)
        d=np.arccos(np.clip(np.sin(la)[:,None]*np.sin(la)+np.cos(la)[:,None]*np.cos(la)*np.cos(lo[:,None]-lo),-1,1)); D=[dono_de(u['n']) for u in U]
        for i,j in zip(*np.nonzero(np.triu(d<1.4*(r[:,None]+r),1))):
            if D[i]!=D[j] and '#' in D[i][0]+D[j][0]: c[tuple(sorted((D[i],D[j])))]+=float(min(r[i],r[j]))*573   # em décimos de grau, como os pontos do mapa novo
        return c
    import raster
    m,n,_=raster.ano(a,True); dono=[]
    for x in n:
        b,_,parte=(x or '').partition('#'); dono.append('#'+parte if parte else dono_de(b))
    for p,q in((m[:,1:],m[:,:-1]),(m[1:],m[:-1])):
        d=p!=q; par,k=np.unique(np.stack([p[d],q[d]]),axis=1,return_counts=True)
        for i,j,v in zip(*par,k):
            u,w=dono[i],dono[j]
            if u and w and u!=w and '#' in u+w: c[tuple(sorted((u,w)))]+=int(v)
    return c
def main():
    G=grupos(); anos=sorted({a for g in G for T in[*g['p'].values(),*g['m'].values()] for p,q in T for a in range(p-p%20,q+1,20) if p<=a})
    viz=collections.defaultdict(collections.Counter)
    with Pool(4) as pool:
        for c in pool.imap_unordered(vizinhos,anos,chunksize=4):
            for (u,w),v in c.items(): viz[u][w]+=v; viz[w][u]+=v
    cor={}
    def custo(i,k): return sum(v for w,v in viz['#'+i].items() if (cor.get(w[1:]) if w[0]=='#' else jhash(w)%N)==k)
    for _ in range(4):
        for g in sorted(G,key=lambda g:-sum(viz['#'+g['id']].values())):
            cor[g['id']]=min(range(N),key=lambda k:(custo(g['id'],k),k))
    for g in G:
        i=g['id']; t=sum(viz['#'+i].values()); print(f"{i:16} cor {cor[i]}: {custo(i,cor[i])/max(t,1):.1%} da fronteira com a mesma cor; pelo nome seria {custo(i,jhash(g['n'])%N)/max(t,1):.1%}")
    json.dump(cor,open(os.path.join(AQUI,'cores.json'),'w'),indent=0,sort_keys=True)
if __name__=='__main__': main()
