import pickle, json, collections
from shapely.geometry import shape, box
from shapely.ops import unary_union
eu=box(-12,34,45,72)
land=pickle.load(open('land.pkl','rb'))
data=pickle.load(open('eu.pkl','rb'))
data=[(p,g.intersection(eu).buffer(0)) for p,g in data if p['Type']=='POLITY']
for y in (1000,1100,1200,1300):
    act=unary_union([g for p,g in data if p['FromYear']<=y<=p['ToYear']])
    hb=json.load(open(f'/home/user/work/dl/hb/world_{y}.geojson'))
    hbn=[];hbany=[]
    for f in hb['features']:
        n=f['properties'].get('NAME')
        g=shape(f['geometry']).buffer(0).intersection(eu)
        if g.is_empty: continue
        hbany.append(g)
        if n: hbn.append((n,g))
    named=unary_union([g for n,g in hbn])
    ours_only=act.intersection(land).difference(named)
    hb_only=named.intersection(land).difference(act)
    both=named.intersection(land).intersection(act)
    L=land.area
    print(y,'ambos %',round(100*both.area/L,1),'só Cliopatria %',round(100*ours_only.area/L,1),'só hb %',round(100*hb_only.area/L,1))
    big=sorted(((g.intersection(hb_only).area,n) for n,g in hbn),reverse=True)[:6]
    print('   hb sem Cliopatria:',[(n,round(a)) for a,n in big if a>5])
