import pickle, json, struct, zlib
from shapely.geometry import box, mapping
from shapely.ops import unary_union
eu=box(-12,34,45,72)
data=pickle.load(open('eu.pkl','rb'))
shapes=[]
for p,g in data:
    if p['Type']!='POLITY': continue
    g=g.intersection(eu)
    if g.is_empty: continue
    g=g.simplify(0.02,preserve_topology=True)
    if g.is_empty: continue
    shapes.append((p,g))
shapes.sort(key=lambda t:-t[1].area)   # grande embaixo, pequeno em cima (prioridade)
out=[]
npts=0
for i,(p,g) in enumerate(shapes):
    polys=[g] if g.geom_type=='Polygon' else list(g.geoms)
    rings=[]
    for pg in polys:
        for r in [pg.exterior,*pg.interiors]:
            c=[[round(x*100),round(y*100)] for x,y in r.coords]
            npts+=len(c); rings.append(c)
    out.append({'id':i,'n':p['Name'],'y0':max(p['FromYear'],1000),'y1':min(p['ToYear'],1300),'wd':p['Wikidata'],'r':rings})
raw=json.dumps(out,separators=(',',':')).encode()
print('formas',len(out),'pontos',npts,'json',len(raw)//1024,'KB','gzip',len(zlib.compress(raw,9))//1024,'KB')
json.dump(out,open('eu-1000-1300.json','w'),separators=(',',':'))
