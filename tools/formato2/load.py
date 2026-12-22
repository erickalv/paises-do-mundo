import json, pickle
from shapely.geometry import shape, box
d=json.load(open('/home/user/work/dl/cliopatria.geojson'))
eu=box(-12,34,45,72)
out=[]
for f in d['features']:
    p=f['properties']
    if p['ToYear']<1000 or p['FromYear']>1300: continue
    g=shape(f['geometry'])
    if not g.intersects(eu): continue
    out.append((p,g))
pickle.dump(out,open('eu.pkl','wb'))
print(len(out))
import collections
print(collections.Counter(p['Type'] for p,g in out))
for p,g in out[:15]: print(p['Name'],p['FromYear'],p['ToYear'],p['Type'],p['MemberOf'],p['Components'][:40])
