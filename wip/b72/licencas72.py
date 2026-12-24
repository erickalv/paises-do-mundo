"""relações do OpenHistoricalMap usadas em 1000-1024 -> ohm-usadas.json, com a licença de cada uma (CC0 quando não há etiqueta).
Os Estados do Sacro Império e do Reno (ohmde/hre.pkl) são chamados pelo número. Entram também as que dão linha à divisão (bruto.pkl) e as chamadas pelo nome nas correções (nomes72, africa72, zonas72)."""
import pickle,json,re,urllib.request,urllib.parse,collections
L=pickle.load(open('ohm.pkl','rb')); O={r['id']:r for r in L}; B=pickle.load(open('bruto.pkl','rb'))
U={i for a,(o,f) in B.items() for k in f.values() for i in k if i}; na=len(U)
txt=''.join(open(f).read() for f in ('nomes72.py','africa72.py','zonas72.py','acertos72.py')); nomes={m[1] or m[2] for m in re.finditer(r"""\b(?:ohm|o3[12345])\((?:'([^']+)'|"([^"]+)")""",txt)}
U|={r['id'] for r in L if r['n'] in nomes and r['y0']<=1868 and r["y1"]>=1000}; U=sorted(U,key=str); print(na,'na divisão;',len(U),'com as chamadas pelo nome; nomes sem relação:',nomes-{r['n'] for r in L})
H={r['id']:r for r in pickle.load(open('ohmde/hre.pkl','rb'))}; tx2=''.join(open(f).read() for f in ('nomes72.py','africa72.py','zonas72.py','acertos72.py','../b38/alemanha38.py'))
HI=sorted({int(x) for x in re.findall(r'\b(\d{7})\b',tx2) if int(x) in H}-{int(str(i).split('/')[-1].lstrip('r')) for i in U}); print(len(HI),'Estados alemães e italianos chamados pelo número')
num=[int(str(i).split('/')[-1].lstrip('r')) for i in U]; lic={}; got=set(); num+=HI; U+=HI; O.update({i:dict(H[i],y0=int(H[i]['s'][:4]),y1=int(H[i]['e'][:4]) if H[i]['e'] else 9999) for i in HI})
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
