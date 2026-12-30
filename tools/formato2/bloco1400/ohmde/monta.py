import json,pickle
from multiprocessing import Pool
from shapely.geometry import LineString
from shapely.ops import polygonize,unary_union,linemerge
from shapely import make_valid
def f(r):
    t=r['tags']; o,i=[],[]
    def liga(ls):
        ls=[LineString([(round(a,7),round(b,7)) for a,b in l]) for l in ls if len(l)>1]
        if not ls: return None
        return unary_union([make_valid(p) for p in polygonize(unary_union(ls))])
    for m in r.get('members',[]):
        if m['type']!='way' or 'geometry' not in m: continue
        (i if m.get('role')=='inner' else o).append([(p['lon'],p['lat']) for p in m['geometry'] if p])
    a=liga(o); 
    if a is None or a.is_empty: return dict(id=r['id'],n=t.get('name:en') or t.get('name'),erro=1)
    b=liga(i)
    # buracos: áreas do polígono de fora que são só anéis internos
    if b is not None and not b.is_empty: a=a.difference(b)
    a=make_valid(a.simplify(.001)); return dict(id=r['id'],n=t.get('name:en') or t.get('name'),s=t.get('start_date'),e=t.get('end_date'),l=t.get('admin_level'),lic=t.get('license',''),src=t.get('source',''),g=a)
if __name__=='__main__':
    R=json.load(open('geo.json'))
    with Pool(4) as P: L=P.map(f,R,chunksize=4)
    print('erro',[(x['id'],x['n']) for x in L if 'erro' in x]); L=[x for x in L if 'erro' not in x]
    import sys; sys.path.insert(0,'..'); from zonas import km2
    for x in L: x['km']=km2(x['g'])
    pickle.dump(L,open('hre.pkl','wb')); print(len(L))
    for x in sorted(L,key=lambda x:x['n']): print(x['id'],x['n'],x['s'],x['e'],round(x['km']/1000,2),end='; ')
