import pickle, json, datetime
from shapely.geometry import shape, box
from shapely.ops import unary_union
eu=box(-12,34,45,72)
land=pickle.load(open('land.pkl','rb'))
data=pickle.load(open('eu.pkl','rb'))
clio_all=[(p,g.intersection(eu).buffer(0)) for p,g in data if p['Type']=='POLITY']
ohm=[]
for l in open('/home/user/work/dl/ohm-polys.jsonl'):
    o=json.loads(l)
    try:
        s=int(o['s'][:4]) if o['s'] else -9999; e=int(o['e'][:4]) if o['e'] else 9999
    except: continue
    if e<1000 or s>1300: continue
    g=shape(o['g']).buffer(0)
    if not g.intersects(eu): continue
    ohm.append((o['name'],s,e,g.intersection(eu).buffer(0)))
print('ohm formas na janela',len(ohm))
L=land.area
for y in (1000,1100,1200,1300):
    c=unary_union([g for p,g in clio_all if p['FromYear']<=y<=p['ToYear']])
    o=unary_union([g for n,s,e,g in ohm if s<=y<=e])
    hb=json.load(open(f'/home/user/work/dl/hb/world_{y}.geojson'))
    h=unary_union([shape(f['geometry']).buffer(0).intersection(eu) for f in hb['features'] if f['properties'].get('NAME')])
    cl=c.intersection(land); ol=o.intersection(land); hl=h.intersection(land)
    gap=land.difference(c)
    hb_gap=hl.intersection(gap)
    conf=hb_gap.intersection(ol)
    print(y,'vazio da Cliopatria %',round(100*gap.area/L,1),'| hb preenche %',round(100*hb_gap.area/L,1),'| desses, OHM também %',round(100*conf.area/L,1),'| OHM sozinho %',round(100*ol.difference(c).difference(hl).area/L,1))
