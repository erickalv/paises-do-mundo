"""OHM (polys.jsonl) em vigor em 31/dez de cada ano 900-999 -> tabela id, nome, datas, área"""
import json,pickle
from shapely.geometry import shape
from shapely import make_valid
from zonas import km2
def d(s,fim=False):
    if not s: return '9999' if fim else '0000'
    if not s.startswith('-'): p=s.split('-'); p[0]=p[0].zfill(4); s='-'.join(p)
    return s if len(s)>=10 else s+('-12-31' if fim else '-01-01')[len(s)-4:] if len(s)>=4 else s
L=[]
for l in open('/home/user/work/dl/ohm-polys.jsonl'):
    o=json.loads(l); a,b=d(o['s']),d(o['e'],True)
    if a.startswith('-') or a>'0999-12-31' or b<='0900-12-31': continue
    ys=[y for y in range(900,1000) if a<=f'{y:04d}-12-31'<b]
    if not ys: continue
    g=make_valid(shape(o['g'])).simplify(.002); g=make_valid(g); L.append(dict(id=o['id'],n=o.get('name_en') or o['name'],s=o['s'],e=o['e'],y0=ys[0],y1=ys[-1],g=g,km=km2(g)))
pickle.dump(L,open('ohm.pkl','wb')); L.sort(key=lambda r:(r['n'] or '',r['s'] or ''))
for r in L: print(r['id'],r['n'],'|',r['s'],r['e'],'|',r['y0'],r['y1'],round(r['km']))
