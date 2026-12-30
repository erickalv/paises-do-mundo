"""confronto.py PASTA_BNN ANO [CLIO.pkl]: cruza o mapa do ano com a Cliopatria numa grade de 0,25 grau e lista, por par (nosso nome × nome dela), os pontos e um lugar.
Serve para achar terra dada ao governo errado; a Cliopatria também erra, então cada par é lido por uma pessoa e só vira correção com outra fonte."""
import pickle,sys,shapely,collections,numpy as np
B,E=pickle.load(open(f'/home/user/{sys.argv[1]}/bloco.pkl','rb'))[:2]; y=int(sys.argv[2]); CL=pickle.load(open(sys.argv[3] if len(sys.argv)>3 else f'/home/user/{sys.argv[1]}/clio.pkl','rb'))
X=np.arange(-179.9,180,.25); Y=np.arange(-56,83,.25); xx,yy=np.meshgrid(X,Y)
def grade(L):
    T=np.full(xx.shape,'',object)
    for n,g in L:
        a,b,c,d=g.bounds; i0,i1=np.searchsorted(X,(a,c)); j0,j1=np.searchsorted(Y,(b,d))
        if i1<=i0 or j1<=j0: continue
        shapely.prepare(g); m=shapely.contains_xy(g,xx[j0:j1,i0:i1],yy[j0:j1,i0:i1]); T[j0:j1,i0:i1][m]=n
    return T
nome=lambda f:next(q[2] for q in E[f['e']]['nomes'] if q[0]<=y<=q[1])
v=[f for f in B if f['e'][:2]=='c-' and f['y0']<=y<=f['y1'] and not f['g'].is_empty]
N=grade([(nome(f),f['g']) for f in reversed([f for f in v if not f['z']])]+[(nome(f),f['g']) for f in v if f['z']])
C=grade(sorted([(r[0],r[3]) for r in CL if r[1]<=y<=r[2]],key=lambda q:-q[1].area))
P=collections.defaultdict(list); tot=collections.Counter(C[C!='']); 
for j,i in zip(*np.nonzero(C!='')): P[C[j,i]].append((N[j,i],j,i))
for c in sorted(P,key=lambda c:-tot[c]):
    k=collections.defaultdict(list)
    for n,j,i in P[c]: k[n or '(mapa do app)'].append((j,i))
    print(f'{c} [{tot[c]}]:','; '.join(f'{n[:44]} {len(l)}@{X[l[len(l)//2][1]]:.1f},{Y[l[len(l)//2][0]]:.1f}' for n,l in sorted(k.items(),key=lambda q:-len(q[1])) if len(l)>=6))
