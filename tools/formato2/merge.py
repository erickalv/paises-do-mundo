import pickle, json, zlib
from shapely.geometry import shape, box
from shapely.ops import unary_union
eu=box(-12,34,45,72)
land=pickle.load(open('land.pkl','rb'))
data=pickle.load(open('eu.pkl','rb'))
clio=[(p,g.intersection(eu).buffer(0)) for p,g in data if p['Type']=='POLITY']
snaps=[1000,1100,1200,1300]
shapes=[]
for p,g in clio:
    g=g.simplify(0.02,preserve_topology=True)
    if g.is_empty: continue
    shapes.append(dict(n=p['Name'],y0=max(p['FromYear'],1000),y1=min(p['ToYear'],1300),c=2,s='Cliopatria',g=g))
# hb só onde a Cliopatria está vazia no intervalo inteiro da validade; certeza baixa (c=0)
for i,sy in enumerate(snaps):
    y0=sy; y1=snaps[i+1]-1 if i+1<len(snaps) else 1300
    # união da Cliopatria em TODOS os anos do intervalo (conservador: só o que nunca é coberto)
    cov=unary_union([g for p,g in clio if not (p['ToYear']<y0 or p['FromYear']>y1)])
    hb=json.load(open(f'/home/user/work/dl/hb/world_{sy}.geojson'))
    for f in hb['features']:
        n=f['properties'].get('NAME')
        if not n: continue
        g=shape(f['geometry']).buffer(0).intersection(eu).intersection(land).difference(cov)
        if g.is_empty or g.area<0.05: continue
        g=g.simplify(0.02,preserve_topology=True)
        if g.is_empty: continue
        shapes.append(dict(n=n,y0=y0,y1=y1,c=0,s='historical-basemaps',g=g))
shapes.sort(key=lambda s:(-s['c'],-s['g'].area))  # certos primeiro; dentro, grande embaixo
shapes=sorted(shapes,key=lambda s:(s['c'],-s['g'].area))  # incertos embaixo, certos em cima
out=[];npts=0
for i,s in enumerate(shapes):
    g=s['g']; polys=[g] if g.geom_type=='Polygon' else [x for x in g.geoms if x.geom_type=='Polygon']
    pp=[]
    for pg in polys:
        rr=[]
        for r in [pg.exterior,*pg.interiors]:
            c=[[round(x*100),round(y*100)] for x,y in r.coords]; npts+=len(c); rr.append(c)
        pp.append(rr)
    out.append({'id':i,'n':s['n'],'y0':s['y0'],'y1':s['y1'],'c':s['c'],'f':s['s'],'p':pp})
raw=json.dumps(out,separators=(',',':')).encode()
print('formas',len(out),'cliopatria',sum(1 for s in out if s['c']==2),'hb',sum(1 for s in out if s['c']==0),'pontos',npts,'KB',len(raw)//1024,'gzip KB',len(zlib.compress(raw,9))//1024)
json.dump(out,open('eu-merged.json','w'),separators=(',',':'))
