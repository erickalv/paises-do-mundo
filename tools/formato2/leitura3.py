"""python3 leitura3.py NN ANO...: como leitura.py, mas lê a divisão (m3.pkl) antes da emenda; saem com * as cidades sem forma (vale o mapa de baixo)."""
import pickle,sys,re,collections,shapely
N=sys.argv[1]; M=str(int(N)-1); m=pickle.load(open(f'/home/user/b{N}/m3.pkl','rb')); T,NO=m[0],m[1]; C={}
for l in open(f'/home/user/b{M}/cidades{M}.py'):
    q=re.match(r"^([^|\s'\"]+) (-?[\d.]+) (-?[\d.]+)\|",l)
    if q: C[q[1]]=(float(q[2]),float(q[3]))
ns=list(C); pts=shapely.points([C[n] for n in ns]); tr=shapely.STRtree([e['g'] for e in T]); i,j=tr.query(pts,predicate='within'); H=collections.defaultdict(list)
for a,b in zip(i.tolist(),j.tolist()): H[a].append(T[b])
for y in map(int,sys.argv[2:]):
    G=collections.defaultdict(list)
    for k,n in enumerate(ns):
        L=[f for f in H[k] if f['y0']<=y<=f['y1']]; G[NO[max(L,key=lambda f:f['z'])['e']] if L else '*'].append(n)
    print('##',y,len(ns),'cidades'); [print(n,':',' '.join(sorted(G[n]))) for n in sorted(G)]
