"""visiveis.py PASTA_BNN ANO ['regex'] [ilhas]: nomes que se veem de fato no ano (grade de 0,25 grau, mesma regra de grade.py), com quantos pontos e um lugar; o que fica por baixo de outra camada não sai.
Com "ilhas": só os pedaços de cada nome separados do maior por terra de outro (2 pontos ou mais; as ilhas do mar não contam). Serve para achar governo certo em lugar errado."""
import pickle,sys,re,shapely,collections,numpy as np
B,E=pickle.load(open(f'/home/user/{sys.argv[1]}/bloco.pkl','rb'))[:2]; y=int(sys.argv[2]); rx=re.compile(sys.argv[3]) if len(sys.argv)>3 and sys.argv[3]!='ilhas' else None
X=np.arange(-179.9,180,.25); Y=np.arange(-56,83,.25); T={}; N={}
for z in (0,1):
    for f in B:
        if f['e'][:2]!='c-' or bool(f['z'])!=bool(z) or not f['y0']<=y<=f['y1']: continue
        n=next(q[2] for q in E[f['e']]['nomes'] if q[0]<=y<=q[1]); a,b,c,d=f['g'].bounds
        i0,i1=np.searchsorted(X,(a,c)); j0,j1=np.searchsorted(Y,(b,d)); N.setdefault(n,f['g'].representative_point())
        if i1<=i0 or j1<=j0: continue
        shapely.prepare(f['g']); xx,yy=np.meshgrid(X[i0:i1],Y[j0:j1]); m=shapely.contains_xy(f['g'],xx,yy)
        for j,i in zip(*np.nonzero(m)): T[(i0+i,j0+j)]=n if z else T.get((i0+i,j0+j),n)
if sys.argv[-1]=='ilhas':
    V=set(); P=collections.defaultdict(list)
    for k,n in T.items():
        if k in V: continue
        V.add(k); q=[k]; viz=set()
        for i,j in q:
            for a in (-1,0,1):
                for b in (-1,0,1):
                    t=(i+a,j+b); m=T.get(t)
                    if m==n:
                        if t not in V: V.add(t); q.append(t)
                    elif m: viz.add(m)
        P[n].append((len(q),q[len(q)//2],viz))
    for n in sorted(P):
        l=sorted(P[n],key=lambda x:-x[0])[1:]; l=[(c,k,v) for c,k,v in l if c>1 and v]
        if l and (not rx or rx.search(n)): print(n,'; '.join(f"{c} em {X[k[0]]:.1f},{Y[k[1]]:.1f} ({'/'.join(sorted(v))[:60]})" for c,k,v in l[:9]))
    sys.exit()
C=collections.defaultdict(list)
for k,n in T.items(): C[n].append(k)
for n in sorted(C):
    if not rx or rx.search(n): i,j=C[n][len(C[n])//2]; print(f'{n} [{len(C[n])}: {X[i]:.1f},{Y[j]:.1f}]')
print('SEM PONTO (pequenos ou cobertos):','; '.join(n for n in sorted(N) if n not in C and (not rx or rx.search(n))))
