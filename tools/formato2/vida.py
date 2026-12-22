"""Confere quando cada Estado aparece no piloto contra o começo e o fim que o Wikidata lhe dá.
python3 vida.py FORMAS.json NOMES.json  -> lista só o que passa de 3 anos; é pista para conferir, não correção automática."""
import collections, json, sys, urllib.parse, urllib.request
S=json.load(open(sys.argv[1])); N=json.load(open(sys.argv[2])); v=collections.defaultdict(set)
for s in S: v[s['e']]|=set(range(s['y0'],s['y1']+1))
q={N[e]['qid']:e for e in v if N[e]['qid']}
sp='SELECT ?e ?a ?b WHERE { VALUES ?e {%s} OPTIONAL{?e wdt:P571|wdt:P580 ?a} OPTIONAL{?e wdt:P576|wdt:P582 ?b} }'%' '.join('wd:'+x for x in q)
r=urllib.request.Request('https://query.wikidata.org/sparql',data=urllib.parse.urlencode({'query':sp,'format':'json'}).encode(),headers={'User-Agent':'map-research/1.0 (generic data client)'})
D=collections.defaultdict(lambda:(set(),set()))
for b in json.load(urllib.request.urlopen(r,timeout=80))['results']['bindings']:
    for k,c in((0,'a'),(1,'b')):
        t=b.get(c,{}).get('value','')
        if t[:4].isdigit(): D[q[b['e']['value'].split('/')[-1]]][k].add(int(t[:4]))
for e in sorted(v):
    a,b=min(v[e]),max(v[e]); A,B=D[e]; p=[]
    if A and a>1000 and min(abs(a-x) for x in A)>3: p.append(f'começa {a}, Wikidata {sorted(A)}')
    if A and a==1000 and min(A)>1003: p.append(f'começa <=1000, Wikidata {sorted(A)}')
    if B and b<1300 and min(abs(b+1-x) for x in B)>3: p.append(f'acaba {b}, Wikidata {sorted(B)}')
    if B and b==1300 and max(B)<1298: p.append(f'ainda em 1300, Wikidata {sorted(B)}')
    if p: print(f'{e} | {N[e]["pt"]} |','; '.join(p))
print('sem data no Wikidata:',' '.join(sorted(e for e in v if not D[e][0] and not D[e][1])))
