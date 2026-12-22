import pickle
from shapely.ops import unary_union
from shapely.geometry import box
eu=box(-12,34,45,72)
data=pickle.load(open('eu.pkl','rb'))
data=[(p,g.intersection(eu)) for p,g in data if p['Type']=='POLITY']
print('unique features',len(data))
tot=0
for y in (1000,1066,1100,1200,1250,1300):
    act=[(p,g) for p,g in data if p['FromYear']<=y<=p['ToYear']]
    tot+=len(act)
    areas=sum(g.area for p,g in act); u=unary_union([g for p,g in act]).area
    print(y,len(act),'sum',round(areas),'union',round(u),'overlap %',round(100*(areas-u)/u,1))
