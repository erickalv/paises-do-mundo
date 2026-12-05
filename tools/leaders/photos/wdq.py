import json, os, re, sys, time
UA = "paises-do-mundo-research/0.1 (educational app data; contact via github.com/erickalv)"
import urllib.request, urllib.parse
def sparql(q):
    for t in range(3):
        try:
            r = urllib.request.Request("https://query.wikidata.org/sparql", data=urllib.parse.urlencode({"query": q}).encode(),
                headers={"User-Agent": UA, "Accept": "application/sparql-results+json", "Content-Type": "application/x-www-form-urlencoded"})
            return json.load(urllib.request.urlopen(r, timeout=120))["results"]["bindings"]
        except Exception as e:
            print("retry", e, file=sys.stderr, flush=True); time.sleep(30 * (t + 1))
    raise SystemExit("fail")
def lit(s): return '"' + s.replace('\\', '\\\\').replace('"', '\\"') + '"'
QT = """SELECT ?n ?p (MIN(?b0) AS ?b) (MAX(?d0) AS ?d) (SAMPLE(?img0) AS ?img) (SAMPLE(?en0) AS ?en) (SAMPLE(?pt0) AS ?pt)
  (GROUP_CONCAT(DISTINCT CONCAT(STR(YEAR(?s)), "~", COALESCE(STR(YEAR(?e)), "")); separator="|") AS ?sp) WHERE {
  VALUES ?n { VALUESHERE }
  ?p rdfs:label|skos:altLabel ?n . ?p wdt:P31 wd:Q5 .
  OPTIONAL { ?p wdt:P569 ?b0 } OPTIONAL { ?p wdt:P570 ?d0 } OPTIONAL { ?p wdt:P18 ?img0 }
  OPTIONAL { ?en0 schema:about ?p ; schema:isPartOf <https://en.wikipedia.org/> }
  OPTIONAL { ?pt0 schema:about ?p ; schema:isPartOf <https://pt.wikipedia.org/> }
  OPTIONAL { ?p p:P39|p:P97 ?st . ?st pq:P580 ?s . OPTIONAL { ?st pq:P582 ?e } }
} GROUP BY ?n ?p"""
def parse(rows):
    out = {}
    for r in rows:
        g = lambda k: r[k]['value'] if k in r else None
        sp = []
        for x in (g('sp') or '').split('|'):
            if '~' in x:
                a, z = x.split('~')
                try: sp.append([int(a), int(z) if z else None])
                except ValueError: pass
        def yr(v):
            m = re.match(r'(-?)0*(\d+)-', v or '')
            return (-1 if m.group(1) else 1) * int(m.group(2)) if m else None
        out.setdefault(g('n'), []).append({'q': g('p').rsplit('/', 1)[1], 'b': yr(g('b')), 'd': yr(g('d')),
            'img': g('img'), 'en': g('en'), 'pt': g('pt'), 'spans': sp})
    return out
