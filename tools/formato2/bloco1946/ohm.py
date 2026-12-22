"""Formas do OpenHistoricalMap por id de relação: python3 ohm.py ids... -> ohm/<id>.json ; ohm.forma(id)"""
import json,os,sys,urllib.request,urllib.parse
from shapely.geometry import LineString
from shapely.ops import polygonize,unary_union
os.makedirs('ohm',exist_ok=True)
def forma(i):
    if not os.path.exists(f'ohm/{i}.json') and os.path.exists('ohm-formas.json'):
        from shapely.geometry import shape   # as formas usadas, já montadas e simplificadas (0,0015 grau)
        return shape(json.load(open('ohm-formas.json'))[str(i)]['g'])
    e=json.load(open(f'ohm/{i}.json')); L={'o':[],'i':[]}
    for m in e['members']:
        if m['type']=='way' and len(m.get('geometry') or [])>1: L['i' if m.get('role')=='inner' else 'o'].append(LineString([(p['lon'],p['lat']) for p in m['geometry']]))
    f=lambda l:unary_union(list(polygonize(unary_union(l)))) if l else None
    g=f(L['o']); h=f(L['i']); return g.difference(h) if h else g
if __name__=='__main__':
    ids=[i for i in sys.argv[1:] if not os.path.exists(f'ohm/{i}.json')]
    if ids:
        q='[out:json][timeout:110];('+''.join(f'relation({i});' for i in ids)+');out geom;'
        r=urllib.request.urlopen(urllib.request.Request('https://overpass-api.openhistoricalmap.org/api/interpreter',data=urllib.parse.urlencode({'data':q}).encode(),headers={'User-Agent':'research-script/1.0'}),timeout=115)
        for e in json.load(r)['elements']: json.dump(e,open(f'ohm/{e["id"]}.json','w'))
    from zonas import km2
    for i in sys.argv[1:]:
        g=forma(i); t=json.load(open(f'ohm/{i}.json'))['tags']; print(i,t.get('name:en') or t.get('name'),t.get('start_date'),t.get('end_date'),t.get('license'),round(km2(g)),[round(x,2) for x in g.bounds],len(getattr(g,'geoms',[g])))
