"""Third pass (11/dez/2026, issue #12): leaders still without a person. Same exact-label search (name, name without the
parenthesis, and "Name de/do/da Country" in pt), but each candidate also brings how many posts or noble titles it has
(P39/P97, with or without dates) and its floruit (P1317), so rulers whose posts have no dates in Wikidata, or who have no
birth date (Antiquity), can still be matched. decide3.py decides. Writes cand3/."""
import json, os, re, sys, time
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wdq import sparql, lit
A = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'android/app/src/main/assets/leaders.json')
L = json.load(open(A)); P = json.load(open(os.path.join(ROOT, 'tools/leaders/people.json')))
STRIP = re.compile(r"^(Reino|Império|República|Principado|Grão-Ducado|Ducado|Condado|Sultanato|Emirado|Canato|Califado|Estado|Confederação|Federação|Margraviato|Eleitorado|Landgraviato|Arquiducado|Xogunato|Vice-Reino|Domínio|União|Monarquia|Senhorio|Coroa|Dinastia)( Unido)?\s+(de|do|da|dos|das)?\s*", re.I)
def countries(unit):
    b = re.sub(r'\s*\(.*\)\s*$', '', unit).strip()
    out = {b}
    m = STRIP.match(b)
    if m and not m.group(2) and b[m.end():]: out.add(b[m.end():])
    return out
def missing():
    for key in ('l', 'h'):
        for unit, sp in L[key].items():
            for y0, y1, nm in sp:
                if not nm or nm in ('-', 'NONE'): continue
                v = P.get(f'{nm}|{y0}|{y1}')
                if v and v.split('|')[0]: continue
                yield unit, y0, y1, nm
plain, ctry = set(), set()
for unit, y0, y1, nm in missing():
    base = re.sub(r'\s*\(.*?\)\s*', ' ', nm).strip()
    plain.update([nm, base]); m = re.search(r'\((.*?)\)', nm)
    if m: plain.add(m.group(1).strip())
    for c in countries(unit):
        for prep in ('de', 'do', 'da'): ctry.add(f'{base} {prep} {c}')
Q = """SELECT ?n ?p (MIN(?b0) AS ?b) (MAX(?d0) AS ?d) (MIN(?f0) AS ?f) (SAMPLE(?img0) AS ?img) (SAMPLE(?en0) AS ?en) (SAMPLE(?pt0) AS ?pt)
  (COUNT(DISTINCT ?pos) AS ?np) WHERE {
  VALUES ?n { VALUESHERE }
  ?p rdfs:label|skos:altLabel ?n . ?p wdt:P31 wd:Q5 .
  OPTIONAL { ?p wdt:P569 ?b0 } OPTIONAL { ?p wdt:P570 ?d0 } OPTIONAL { ?p wdt:P1317 ?f0 } OPTIONAL { ?p wdt:P18 ?img0 }
  OPTIONAL { ?en0 schema:about ?p ; schema:isPartOf <https://en.wikipedia.org/> }
  OPTIONAL { ?pt0 schema:about ?p ; schema:isPartOf <https://pt.wikipedia.org/> }
  OPTIONAL { ?p wdt:P39|wdt:P97 ?pos }
} GROUP BY ?n ?p"""
def yr(v):
    m = re.match(r'(-?)0*(\d+)-', v or '')
    return (-1 if m.group(1) else 1) * int(m.group(2)) if m else None
os.makedirs('cand3', exist_ok=True)
jobs = [('p', sorted(v for v in plain if v), ('pt', 'en', 'es', 'fr'), 150), ('c', sorted(ctry), ('pt',), 400)]
print('variants', len(plain), len(ctry), flush=True)
for tag, vs, langs, B in jobs:
    for i in range(0, len(vs), B):
        fn = f'cand3/{tag}{i // B:03d}.json'
        if os.path.exists(fn): continue
        values = ' '.join(f'{lit(v)}@{l}' for v in vs[i:i + B] for l in langs)
        t0 = time.time()
        try: rows = sparql(Q.replace('VALUESHERE', values))
        except SystemExit: print('fail', fn, flush=True); time.sleep(60); continue
        out = {}
        for r in rows:
            g = lambda k: r[k]['value'] if k in r else None
            out.setdefault(g('n'), []).append({'q': g('p').rsplit('/', 1)[1], 'b': yr(g('b')), 'd': yr(g('d')), 'f': yr(g('f')),
                'img': g('img'), 'en': g('en'), 'pt': g('pt'), 'np': int(g('np') or 0)})
        json.dump(out, open(fn, 'w'), ensure_ascii=False)
        print(fn, len(rows), round(time.time() - t0), flush=True)
        time.sleep(max(5, 40 - (time.time() - t0)))
print('done', flush=True)
