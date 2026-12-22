import json, pickle, urllib.request, urllib.parse, time
data=pickle.load(open('eu.pkl','rb'))
q={}
for p,g in data:
    if p['Type']=='POLITY' and p['Wikidata']: q.setdefault(p['Name'],p['Wikidata'].split(';')[0].strip())
ids=sorted(set(v for v in q.values() if v.startswith('Q')))
lab={}
for i in range(0,len(ids),150):
    sp='SELECT ?i ?pt ?br WHERE { VALUES ?i {%s} OPTIONAL{?i rdfs:label ?pt FILTER(lang(?pt)="pt")} OPTIONAL{?i rdfs:label ?br FILTER(lang(?br)="pt-br")} }'%' '.join('wd:'+x for x in ids[i:i+150])
    req=urllib.request.Request('https://query.wikidata.org/sparql?format=json&query='+urllib.parse.quote(sp),headers={'User-Agent':'paises-pilot/1.0 (generic data client)'})
    r=json.load(urllib.request.urlopen(req,timeout=90))
    for b in r['results']['bindings']:
        k=b['i']['value'].split('/')[-1]; lab[k]=b.get('br',b.get('pt',{})).get('value')
    time.sleep(1)
out={n:[v,lab.get(v)] for n,v in q.items()}
json.dump(out,open('names-wd.json','w'),ensure_ascii=False,indent=0)
print('nomes',len(out),'com rótulo pt',sum(1 for v in out.values() if v[1]))
for n in ['Holy Roman Empire','Byzantine Empire','Kievan Rus\'','Old Kingdom of Norway','Crown of Castile','Taifa of Toledo','County of Berga','Jaemtland','Sultanate of Rum','North Sea Empire','Angevins','House of Habsburg','Viking settlements','Halych-Volhynia occupation']:
    print(n,'->',out.get(n))
