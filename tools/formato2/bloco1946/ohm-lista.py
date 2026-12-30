"""Lista de territórios do OpenHistoricalMap que existiram num trecho: python3 ohm-lista.py 1946 1974 -> ohm-lista.json (só etiquetas)"""
import json,sys,urllib.request,urllib.parse,time
A,B=map(int,sys.argv[1:3]); E={}
for n in ('2','3','4'):
    # fim entre A e B+? (os que duram além do trecho já são o mapa de hoje); início até B
    d='|'.join(str(y)[:3] for y in range(A,B+25,10)) if n!='4' else '|'.join(str(y)[:3] for y in range(A,B+1,10))
    q=f'[out:json][timeout:110];relation["boundary"="administrative"]["admin_level"="{n}"]["end_date"~"^({d})"];out tags;'
    r=urllib.request.urlopen(urllib.request.Request('https://overpass-api.openhistoricalmap.org/api/interpreter',data=urllib.parse.urlencode({'data':q}).encode(),headers={'User-Agent':'research-script/1.0'}),timeout=115)
    e=json.load(r)['elements']; print(n,len(e),flush=True); E.update({x['id']:x for x in e}); time.sleep(3)
json.dump(list(E.values()),open('ohm-lista.json','w'),ensure_ascii=False)
