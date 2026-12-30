"""soltos.py bNN ANO [ANO…]: pedaços visíveis pequenos demais para a grade de pedacos.py e longe do corpo principal do mesmo governo (Orbetello de Aragão em 1050).
Um ponto de cada pedaço; vale quem está por cima. Junta os anos em que o mesmo governo aparece no mesmo lugar."""
import pickle,sys,re,shapely,collections
B,E=pickle.load(open(f'/home/user/{sys.argv[1]}/bloco.pkl','rb'))[:2]; AN=[int(a) for a in sys.argv[2:]]; R={}; PT={}
B=[f for f in B if f['e'][:2]=='c-' and any(f['y0']<=y<=f['y1'] for y in AN) and not f['g'].is_empty]
def partes(g):
    if id(g) not in PT: PT[id(g)]=[(p.area,p.representative_point()) for p in shapely.get_parts(shapely.get_parts(g)) if p.geom_type=='Polygon' and p.area>.0015]
    return PT[id(g)]
for y in AN:
    V=[f for f in B if f['y0']<=y<=f['y1']]; V.sort(key=lambda f:(bool(f['z']),-f['g'].area)); T=shapely.STRtree([shapely.box(*f['g'].bounds) for f in V])
    nm=[re.sub(r' \(.*','',next((q[2] for q in E[f['e']]['nomes'] if q[0]<=y<=q[1]),'?')) for f in V]; G=collections.defaultdict(list)
    for i,f in enumerate(V):
        for a,p in partes(f['g']): G[nm[i]].append((a,p,i))
    for n,L in G.items():
        L.sort(key=lambda t:-t[0]); gr=[p for a,p,_ in L if a>.3*L[0][0]]
        for a,p,i in L[1:]:
            if a>.08 or min(p.distance(q) for q in gr)<1.6: continue
            viz=[p.distance(q) for b,q,_ in L if b>a*4]
            if viz and min(viz)<.8: continue
            if any(j>i and V[j]['g'].contains(p) for j in T.query(p,predicate='within')): continue
            R.setdefault((n,round(p.x,1),round(p.y,1)),[round(a,3),y,y])[2]=y
o=''
for (n,x,w),(a,u,v) in sorted(R.items()):
    if n!=o: print(f'\n{n}:',end=' '); o=n
    print(f'{x},{w}({a})[{u}-{v}]',end=' ')
print()
