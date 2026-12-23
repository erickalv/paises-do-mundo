import pickle,sys
from shapely.ops import unary_union
from zonas import km2
F,E=pickle.load(open('bloco.pkl','rb')); nm=lambda f:E[f['e']]['nomes'][-1][2]
def ter(n,y):
    S=[f for f in F if f['y0']<=y<=f['y1']]; z=unary_union([f['g'].buffer(0) for f in S if f['z'] and nm(f)!=n]); 
    return unary_union([f['g'].buffer(0) if f['z'] else f['g'].buffer(0).difference(z) for f in S if nm(f)==n])
for q in sys.argv[1:]:
    n,a,m,b=q.split('|'); g=ter(n,int(a)).intersection(ter(m,int(b))).buffer(-.02)
    for p in sorted(getattr(g,'geoms',[g]),key=km2,reverse=True)[:4]: c=p.representative_point(); print(n,'->',m,round(km2(p)),round(c.x,2),round(c.y,2),[round(v,1) for v in p.bounds])
