"""pedacos.py bNN ANO [ANO…]: todo pedaço visível (grade de 0,25 grau), fora o maior de cada território, inclusive ilhas do mar; junta os anos em que o mesmo território aparece no mesmo lugar.
Para ler um a um e achar governo em lugar errado (Lampedusa dos Habsburgo em 1300)."""
import pickle,sys,re,shapely,collections,numpy as np
B,E=pickle.load(open(f'/home/user/{sys.argv[1]}/bloco.pkl','rb'))[:2]; AN=[int(a) for a in sys.argv[2:]]
B=[f for f in B if f['e'][:2]=='c-' and any(f['y0']<=y<=f['y1'] for y in AN)]
X=np.arange(-179.9,180,.25); Y=np.arange(-56,83,.25); M={}; R=collections.OrderedDict()
def pts(f):
    k=id(f['g'])
    if k not in M:
        a,b,c,d=f['g'].bounds; i0,i1=np.searchsorted(X,(a,c)); j0,j1=np.searchsorted(Y,(b,d)); q=[]
        if i1>i0 and j1>j0:
            shapely.prepare(f['g']); xx,yy=np.meshgrid(X[i0:i1],Y[j0:j1]); j,i=np.nonzero(shapely.contains_xy(f['g'],xx,yy)); q=((i+i0)*1000+j+j0).tolist()
        M[k]=q
    return M[k]
for y in AN:
    T={}; V=[f for f in B if f['y0']<=y<=f['y1']]; V.sort(key=lambda f:(bool(f['z']),-f['g'].area)); nm=[next((q[2] for q in E[f['e']]['nomes'] if q[0]<=y<=q[1]),'?') for f in V]
    for i,f in enumerate(V): T.update(dict.fromkeys(pts(f),i))
    vis=set(); P=collections.defaultdict(list)
    for k,i in T.items():
        if k in vis: continue
        vis.add(k); q=[k]; n=nm[i]
        for t in q:
            for d in (-1001,-1000,-999,-1,1,999,1000,1001):
                m=T.get(t+d)
                if m is not None and t+d not in vis and nm[m]==n: vis.add(t+d); q.append(t+d)
        P[n].append(q)
    for n,l in P.items():
        l.sort(key=len,reverse=True)
        for q in l[1:]:
            x=np.mean([X[t//1000] for t in q]); w=np.mean([Y[t%1000] for t in q]); base=re.sub(r' \(.*','',n)
            for (b,x1,w1),v in R.items():
                if b==base and abs(x-x1)<.6 and abs(w-w1)<.6: v[0].append(y); break
            else: R[base,x,w]=([y],len(q))
D=collections.defaultdict(list)
for (n,x,w),(a,k) in R.items(): D[n].append(f"{k}@{x:.1f},{w:.1f}"+(f"[{a[0]}-{a[-1]}]" if len(a)>1 else f"[{a[0]}]"))
for n in sorted(D):
    if not re.match(r'Povos |Estados menores|Inuítes|Tribos |Chefias',n): print(n+':',' '.join(D[n]))
