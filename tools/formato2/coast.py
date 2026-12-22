import pickle, json
from shapely.geometry import shape, box, mapping
from shapely.ops import unary_union
from shapely.prepared import prep
eu=box(-12,34,45,72)
adm=json.load(open('/home/user/work/dl/admin1.geojson'))
land=[]
for f in adm['features']:
    g=shape(f['geometry'])
    if g.intersects(eu): land.append(g.buffer(0))
land=unary_union(land).intersection(eu).buffer(0.02).buffer(-0.02)
pickle.dump(land,open('land.pkl','wb'))
print('land area deg2',round(land.area))
data=pickle.load(open('eu.pkl','rb'))
data=[(p,g.intersection(eu)) for p,g in data if p['Type']=='POLITY']
print('feature ok')
res={}
for y in (1000,1100,1200,1300):
    act=[g for p,g in data if p['FromYear']<=y<=p['ToYear']]
    u=unary_union([g.buffer(0) for g in act])
    uncovered=land.difference(u)
    over=u.difference(land)
    print(y,'terra sem forma %',round(100*uncovered.area/land.area,1),'forma no mar (graus2)',round(over.area))
