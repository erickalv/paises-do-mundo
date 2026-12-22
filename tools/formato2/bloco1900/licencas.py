"""ids do OpenHistoricalMap usados na divisão 1900-1918 -> ohm-usadas.json, com a etiqueta de licença de cada um (CC0 quando não há)"""
import pickle,json,urllib.request,urllib.parse
O={r['id']:r for r in pickle.load(open('ohm.pkl','rb'))}; B=pickle.load(open('bruto.pkl','rb'))
U=sorted({i for a,(o,f) in B.items() for k in f.values() for i in k if i}); print(len(U),U[:3])
lic={}; got=set()
num=[int(str(i).split('/')[-1].lstrip('r')) for i in U]
for i in range(0,len(num),400):
    q='[out:json][timeout:110];relation(id:'+','.join(map(str,num[i:i+400]))+');out tags;'
    r=urllib.request.urlopen(urllib.request.Request('https://overpass-api.openhistoricalmap.org/api/interpreter',data=urllib.parse.urlencode({'data':q}).encode(),headers={'User-Agent':'research-script/1.0'}),timeout=115)
    for e in json.load(r)['elements']:
        got.add(e['id']); t=e.get('tags',{})
        if t.get('license'): lic[e['id']]=t['license']
import collections; print(len(got),collections.Counter(lic.values()))
json.dump([[n,O[i]['n'],O[i]['y0'],O[i]['y1'],lic.get(n,'')] for i,n in zip(U,num)],open('ohm-usadas.json','w'),ensure_ascii=False,indent=0)
for i,n in zip(U,num):
    if n in lic and 'CC0' not in lic[n].upper().replace('-','').replace(' ',''): print(n,O[i]['n'],O[i]['y0'],O[i]['y1'],lic[n],round(O[i]['km']))
