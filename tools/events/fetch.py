import sys,json; sys.path.insert(0,'.')
from wd import sparql
def q(cls, minsl, sub=True):
    path="wdt:P31/wdt:P279*" if sub else "wdt:P31"
    return f"""SELECT ?e ?sl ?date ?coord ?lcoord ?cty ?pt ?en ?ptl ?enl WHERE {{
 ?e {path} wd:{cls}; wikibase:sitelinks ?sl. FILTER(?sl >= {minsl})
 OPTIONAL {{ ?e wdt:P585 ?d1 }} OPTIONAL {{ ?e wdt:P580 ?d2 }} BIND(COALESCE(?d1,?d2) AS ?date) FILTER(BOUND(?date))
 OPTIONAL {{ ?e wdt:P625 ?coord }}
 OPTIONAL {{ ?e wdt:P276 ?loc. ?loc wdt:P625 ?lcoord }}
 OPTIONAL {{ ?e wdt:P17 ?cty }}
 OPTIONAL {{ ?pt schema:about ?e; schema:isPartOf <https://pt.wikipedia.org/> }}
 OPTIONAL {{ ?en schema:about ?e; schema:isPartOf <https://en.wikipedia.org/> }}
 OPTIONAL {{ ?e rdfs:label ?ptl FILTER(LANG(?ptl)="pt") }}
 OPTIONAL {{ ?e rdfs:label ?enl FILTER(LANG(?enl)="en") }}
}}"""
if __name__=="__main__":
    cls,minsl,name=sys.argv[1],int(sys.argv[2]),sys.argv[3]
    r=sparql(q(cls,minsl, sub=(len(sys.argv)<5)))
    json.dump(r,open(f"raw_{name}.json","w"))
    print(name,len(r),len({x['e']['value'] for x in r}))
