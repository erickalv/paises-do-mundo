"""O que a Wikipedia não deu: lugar com o mesmo nome no Wikidata, no país da região"""
import json,urllib.request,urllib.parse
P={'congo':'Q974','kivu':'Q974','serraleoa':'Q1044','ossetia':'Q230','abkhazia':'Q230','bokoharam':'Q1033'}; C=json.load(open('coords.json')); F={}
for l in open('pontos-extra.txt'):
    if l.strip() and l[0]!='#':
        r,_,_,t=l.strip().split('|')
        for x in t.split(';'):
            if x not in C: F[x]=P[r]
v=' '.join(f'("{n}"@en wd:{q} "{t}")' for t,q in F.items() for n in {t.split(',')[0],t.split(',')[0].replace('Kitchanga','Kitshanga').replace(' Airport',''),{'Upper Abkhazia':'Azhara','Malemba Nkulu':'Malemba-Nkulu'}.get(t,t.split(',')[0])})
q=f'''SELECT ?t ?i ?c ?tl WHERE {{ VALUES (?n ?p ?t) {{ {v} }} ?i rdfs:label ?n; wdt:P17 ?p; wdt:P625 ?c. OPTIONAL {{ ?i wdt:P31 ?ty. ?ty rdfs:label ?tl. FILTER(LANG(?tl)="en") }} }}'''
r=urllib.request.urlopen(urllib.request.Request('https://query.wikidata.org/sparql?format=json&query='+urllib.parse.quote(q),headers={'User-Agent':'research-script/1.0'}),timeout=60); import collections
D=collections.defaultdict(list)
for b in json.load(r)['results']['bindings']: D[b['t']['value']].append((b['i']['value'].split('/')[-1],b['c']['value'],b.get('tl',{}).get('value')))
for t in F: print(t,D.get(t))
json.dump(D,open('coords-wd.json','w'))
