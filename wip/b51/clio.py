import json,pickle
from shapely.geometry import shape
from shapely import make_valid
L=[]
for f in json.load(open('/home/user/work/dl/cliopatria.geojson'))['features']:
    p=f['properties']
    if p['ToYear']>=1500 and p['FromYear']<=1599 and p['Type']=='POLITY': L.append((p['Name'],p['FromYear'],p['ToYear'],make_valid(shape(f['geometry'])))) 
pickle.dump(L,open('clio.pkl','wb'))
