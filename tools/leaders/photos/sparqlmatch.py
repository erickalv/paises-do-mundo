"""Leaders -> Wikidata people by exact label/alias (pt, en, es, fr, de, it), through WDQS in batches (the action API is
rate limited here). Writes cand/<batch>.json: {name: [{q, b, d, img, en, pt, spans:[[s,e],...]}]}; decide.py then decidess."""
import json, os, re, sys, time
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wdq import UA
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
A = os.path.join(ROOT, 'android/app/src/main/assets/leaders.json')
os.makedirs('cand', exist_ok=True)
L = json.load(open(A))
names = set()
for key in ('l', 'h'):
    for unit, sp in L[key].items():
        for y0, y1, nm in sp:
            if nm and nm not in ('-', 'NONE'): names.add(nm.strip())
vs = set()
for nm in names:
    vs.add(nm); b = re.sub(r'\s*\(.*?\)\s*', ' ', nm).strip(); vs.add(b)
    m = re.search(r'\((.*?)\)', nm)
    if m: vs.add(m.group(1).strip())
vs = sorted(v for v in vs if v)
print('variants', len(vs), flush=True)
B = 120
def lit(s): return '"' + s.replace('\\', '\\\\').replace('"', '\\"') + '"'
for i in range(0, len(vs), B):
    fn = f'cand/{i // B:03d}.json'
    if os.path.exists(fn): continue
    batch = vs[i:i + B]
    values = ' '.join(f'{lit(v)}@{l}' for v in batch for l in ('pt', 'en', 'es', 'fr', 'de', 'it'))
    q = f"""SELECT ?n ?p (MIN(?b0) AS ?b) (MAX(?d0) AS ?d) (SAMPLE(?img0) AS ?img) (SAMPLE(?en0) AS ?en) (SAMPLE(?pt0) AS ?pt)
  (GROUP_CONCAT(DISTINCT CONCAT(STR(YEAR(?s)), "~", COALESCE(STR(YEAR(?e)), "")); separator="|") AS ?sp) WHERE {{
  VALUES ?n {{ {values} }}
  ?p rdfs:label|skos:altLabel ?n . ?p wdt:P31 wd:Q5 .
  OPTIONAL {{ ?p wdt:P569 ?b0 }} OPTIONAL {{ ?p wdt:P570 ?d0 }} OPTIONAL {{ ?p wdt:P18 ?img0 }}
  OPTIONAL {{ ?en0 schema:about ?p ; schema:isPartOf <https://en.wikipedia.org/> }}
  OPTIONAL {{ ?pt0 schema:about ?p ; schema:isPartOf <https://pt.wikipedia.org/> }}
  OPTIONAL {{ ?p p:P39|p:P97 ?st . ?st pq:P580 ?s . OPTIONAL {{ ?st pq:P582 ?e }} }}
}} GROUP BY ?n ?p"""
    t0 = time.time()
    try:
        rows = sparql(q)
    except SystemExit:
        print('fail batch', i, flush=True); time.sleep(60); continue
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
    json.dump(out, open(fn, 'w'), ensure_ascii=False)
    print(i // B, len(rows), round(time.time() - t0), flush=True)
    time.sleep(max(5, 62 - (time.time() - t0)))
print('done')
