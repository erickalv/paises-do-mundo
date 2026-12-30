"""python3 compara.py bAA bBB ANO…: pontos do mundo (0,2 grau) que mudaram de governo entre as emendas de dois blocos, agrupados por dono antigo -> dono novo.
Rodar depois de cada emenda nos anos já publicados: só pode mudar o que foi mudado de propósito."""
import sys,pickle,collections,gc,numpy as np,shapely
A,Z=sys.argv[1:3]; Y=list(map(int,sys.argv[3:]))
x,y=np.meshgrid(np.arange(-179.9,180,.2),np.arange(-55.9,80,.2)); X,W=x.ravel(),y.ravel()
def donos(b):
    B,E=pickle.load(open(f'/home/user/{b}/bloco.pkl','rb')); o={}; c={}
    for a in Y:
        V=[f for f in B if f['y0']<=a<=f['y1'] and not f['g'].is_empty]; V.sort(key=lambda f:(f.get('z',1),-f['g'].area)); D=np.zeros(len(X),np.int32); N=['']
        for f in V:
            k=id(f['g'])
            if k not in c:
                q=f['g'].bounds; i=np.flatnonzero((X>=q[0])&(X<=q[2])&(W>=q[1])&(W<=q[3])); shapely.prepare(f['g']); c[k]=i[shapely.contains_xy(f['g'],X[i],W[i])]
            N.append(next((n for p,q,n in E[f['e']]['nomes'] if p<=a<=q),'')); D[c[k]]=len(N)-1
        o[a]=np.array(N,object)[D]
    return o
P=donos(A); gc.collect(); Q=donos(Z)
S=collections.OrderedDict()
for a in Y:
    m=P[a]!=Q[a]; g=collections.defaultdict(list)
    for i in np.flatnonzero(m): g[P[a][i],Q[a][i]].append((round(float(X[i]),1),round(float(W[i]),1)))
    for k,v in g.items(): S.setdefault(k,[]).append((a,len(v),v[0],v[-1]))
for (p,q),l in sorted(S.items(),key=lambda t:-max(r[1] for r in t[1])): print(f'{p or "(mapa do app)"} -> {q or "(mapa do app)"}: '+' '.join(f'{a}:{n}' for a,n,_,_ in l)+f' | {l[0][2]} a {l[0][3]}')
