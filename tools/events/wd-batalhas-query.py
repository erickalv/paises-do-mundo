import sys,urllib.request,urllib.parse,json,time
a,b=int(sys.argv[1]),int(sys.argv[2])
q=f"""SELECT ?b ?en ?pt ?t ?lat ?lon ?sl WHERE {{
?b wdt:P31/wdt:P279* wd:Q178561; wdt:P585 ?t; wdt:P625 ?c; wikibase:sitelinks ?sl.
FILTER(YEAR(?t)>={a} && YEAR(?t)<={b} && ?sl>=8)
OPTIONAL{{?b rdfs:label ?en FILTER(LANG(?en)="en")}} OPTIONAL{{?b rdfs:label ?pt FILTER(LANG(?pt)="pt")}}
BIND(geof:latitude(?c) AS ?lat) BIND(geof:longitude(?c) AS ?lon)}}"""
u="https://query.wikidata.org/sparql"
req=urllib.request.Request(u,data=urllib.parse.urlencode({"query":q}).encode(),headers={"Accept":"application/sparql-results+json","User-Agent":"paises-do-mundo-data/1.0"})
r=urllib.request.urlopen(req,timeout=120).read()
open(f"w_{a}_{b}.json","wb").write(r); print(a,b,len(json.loads(r)["results"]["bindings"]))
