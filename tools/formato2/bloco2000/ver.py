"""formas do bloco sobre os países de hoje, só para olhar no harness"""
import json
from shapely.geometry import shape
from shapely import set_precision,make_valid
S=json.load(open('b21-formas.json')); B=[]
for f in json.load(open('ne/ne_10m_admin_0_countries.geojson'))['features']:
    g=make_valid(set_precision(make_valid(shape(f['geometry'])).simplify(.02),.01)); P=[[[[round(x*100),round(y*100)] for x,y in r.coords] for r in(p.exterior,*p.interiors)] for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon' and p.area>.002]
    if P: B.append(dict(e='pais '+f['properties']['ADM0_A3'],y0=2000,y1=2026,c=0,p=P,k=[[[] for _ in p] for p in P],id=0,n='',f=''))
json.dump(B+S,open('ver.json','w'))
