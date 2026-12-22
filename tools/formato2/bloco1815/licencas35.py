"""relações do OpenHistoricalMap usadas em 1815-1839 -> ohm-usadas.json, com a licença de cada uma (CC0 quando não há etiqueta).
Entram as que dão linha à divisão (bruto.pkl) e as chamadas pelo nome nas correções (nomes35, africa35, zonas35)."""
import pickle,json,re,urllib.request,urllib.parse,collections
L=pickle.load(open('ohm.pkl','rb')); O={r['id']:r for r in L}; B=pickle.load(open('bruto.pkl','rb'))
U={i for a,(o,f) in B.items() for k in f.values() for i in k if i}; na=len(U)
txt=''.join(open(f).read() for f in ('nomes35.py','africa35.py','zonas35.py','acertos35.py')); nomes={m[1] or m[2] for m in re.finditer(r"""\b(?:ohm|o3[1234])\((?:'([^']+)'|"([^"]+)")""",txt)}
U|={r['id'] for r in L if r['n'] in nomes and r['y0']<=1918 and r['y1']>=1815}; U=sorted(U,key=str); print(na,'na divisão;',len(U),'com as chamadas pelo nome; nomes sem relação:',nomes-{r['n'] for r in L})
num=[int(str(i).split('/')[-1].lstrip('r')) for i in U]; lic={}; got=set()
for i in range(0,len(num),400):
    q='[out:json][timeout:110];relation(id:'+','.join(map(str,num[i:i+400]))+');out tags;'
    r=urllib.request.urlopen(urllib.request.Request('https://overpass-api.openhistoricalmap.org/api/interpreter',data=urllib.parse.urlencode({'data':q}).encode(),headers={'User-Agent':'research-script/1.0'}),timeout=115)
    for e in json.load(r)['elements']:
        got.add(e['id']); t=e.get('tags',{})
        if t.get('license'): lic[e['id']]=t['license']
print(len(got),'lidas;',collections.Counter(lic.values()))
json.dump([[n,O[i]['n'],O[i]['y0'],O[i]['y1'],lic.get(n,'')] for i,n in zip(U,num)],open('ohm-usadas.json','w'),ensure_ascii=False,indent=0)
for i,n in zip(U,num):
    if n in lic and 'CC0' not in lic[n].upper().replace('-','').replace(' ',''): print('CONFERIR',n,O[i]['n'],O[i]['y0'],O[i]['y1'],lic[n],round(O[i]['km']))
