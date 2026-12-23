import pickle,sys
from shapely.strtree import STRtree
from zonas import km2
F,E=pickle.load(open('bloco.pkl','rb'))
from shapely.ops import unary_union
for y in map(int,sys.argv[1:]):
    S=[f for f in F if f['y0']<=y<=f['y1']]; G=[]
    top=unary_union([f['g'].buffer(0) for f in S if f['z']])
    for f in S:
        g=f['g'].buffer(0); g=g if f['z'] else g.difference(top)
        for p in getattr(g,'geoms',[g]):
            if p.geom_type=='Polygon': G.append((E[f['e']]['nomes'][-1][2],p))
    T=STRtree([p for _,p in G]); print('==',y,len(G))
    big={}
    for n,p in G: big[n]=max(big.get(n,0),p.area)
    for n,p in G:
        a=km2(p)
        if a<150 or a>30000 or p.area==big[n]: continue
        b=p.boundary; viz={}
        for j in T.query(p.buffer(.02),predicate='intersects').tolist():
            m,q=G[j]
            if q is p or m==n: continue
            viz[m]=viz.get(m,0)+b.intersection(q.buffer(.02)).length/b.length
        if len(viz)==1 and list(viz.values())[0]>.95:
            c=p.representative_point(); print(n,'dentro de',list(viz)[0],round(a),round(c.x,2),round(c.y,2))
