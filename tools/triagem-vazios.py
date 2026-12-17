import json, glob, os, re, sys
from shapely.geometry import shape, Point
from shapely.prepared import prep
runs=json.load(open('runs.json'))
vz=[r for r in runs if r['tipo']=='vazio' and r['territorio']!='?' and 840<=r['y0'] and r['y1']<=1945 and r['amax']>=20]
print(len(vz),'vazios', file=sys.stderr)
hbyears=sorted(int(re.sub(r'bc','-',os.path.basename(f)[6:-8])) for f in glob.glob('/home/user/work/dl/hb/world_*.geojson'))
cache={}
GEN=re.compile(r'hunter|gatherer|nomad|Siberians|tribes|peoples|farmers|herders|Indigenous|natives|Native|people',re.I)
def hb(y,p):
    ys=[h for h in hbyears if h<=y]; h=ys[-1]
    if h not in cache:
        fn=f"/home/user/work/dl/hb/world_{'bc'+str(-h) if h<0 else h}.geojson"
        cache[h]=[(f['properties'].get('NAME'),shape(f['geometry'])) for f in json.load(open(fn))['features'] if f.get('geometry') and f['properties'].get('NAME')]
    return [n for n,g in cache[h] if g.contains(p) and not GEN.search(n)]
clio=[(f['properties'],shape(f['geometry'])) for f in json.load(open('/home/user/work/dl/cliopatria.geojson'))['features'] if f.get('geometry') and f['properties'].get('Type')=='POLITY']
def cl(y,p): return sorted({pr['Name'] for pr,g in clio if pr['FromYear']<=y<=pr['ToYear'] and g.contains(p)})
def dt(s,end=False):
    if not s: return None
    try:
        neg=s.startswith('-'); q=s.lstrip('-').split('-'); y=int(q[0]); return -y if neg else y
    except: return None
ohm=[]
for l in open('/home/user/work/dl/ohm-polys.jsonl'):
    r=json.loads(l); s,e=dt(r['s']),dt(r['e']); ohm.append((s,e,r.get('name_en') or r.get('name') or str(r['id']),shape(r['g'])))
def om(y,p): return sorted({n for s,e,n,g in ohm if s is not None and s<=y and (e is None or e>y) and g.contains(p)})
out=[]
for r in vz:
    y=(r['y0']+r['y1'])//2; p=Point(float(r['lon']),float(r['lat']))
    a,b,c=hb(y,p),cl(y,p),om(y,p)
    sup=sum(bool(x) for x in (a,b,c))
    out.append(dict(r,hb=a[:2],clio=b[:2],ohm=c[:2],sup=sup))
json.dump(out,open('triagem.json','w'),ensure_ascii=False)
print(sum(o['sup']>=2 for o in out),'com >=2 fontes')
