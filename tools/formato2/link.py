import json, sys, random, collections
sys.path.insert(0,'/home/user/paises-do-mundo/tools')
from histjson import load_history
from shapely.geometry import shape, Polygon, Point
from shapely.strtree import STRtree
h=load_history('/home/user/paises-do-mundo/android/app/src/main/assets/history.json')
frag={}
def fr(sy):
    if sy not in frag:
        d=json.load(open(f'/home/user/work/data/android/frag_{sy}.geojson'))
        gs=[shape(f['geometry']).buffer(0) for f in d['features']]
        frag[sy]=(STRtree(gs),gs,[f['properties']['u'] for f in d['features']])
    return frag[sy]
def era(y): return next(e for e in h['eras'] if e['y0']<=y<=e['y1'])
d=json.load(open('eu-merged.json'))
random.seed(1)
linked=0; low=0
for s in d:
    y=(s['y0']+s['y1'])//2; e=era(y); tree,gs,us=fr(h['snaps'][e['s']]['y'])
    polys=[Polygon([(a/100,b/100) for a,b in p[0]]).buffer(0) for p in s['p'] if len(p[0])>3]
    tot=sum(p.area for p in polys) or 1
    pts=[]
    for p in polys:
        n=max(1,int(60*p.area/tot)); x0,y0,x1,y1=p.bounds; k=0; t=0
        while k<n and t<n*50:
            t+=1; q=Point(random.uniform(x0,x1),random.uniform(y0,y1))
            if p.contains(q): pts.append(q); k+=1
    c=collections.Counter()
    for q in pts:
        for i in tree.query(q,predicate='intersects'):
            name=e['u'][e['m'][us[i]]][0]; c[name]+=1; break
    if c:
        name,k=c.most_common(1)[0]; sh=k/sum(c.values())
        if name and sh>=0.6: s['pt']=name; s['ps']=round(sh,2); linked+=1
        else: low+=1
    else: low+=1
print('formas',len(d),'com nome do mapa atual (>=60% da área)',linked,'sem',low)
json.dump(d,open('eu-linked.json','w'),separators=(',',':'),ensure_ascii=False)
ex=[s for s in d if s['y0']<=1100<=s['y1']]
for s in sorted(ex,key=lambda s:-len(s['p']))[:14]: print(s['n'],'->',s.get('pt','(sem)'),s.get('ps',''))
