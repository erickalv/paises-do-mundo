"""Second pass: spans still without a person get name variants with their country, as the Portuguese labels name rulers
("Afonso XII de Espanha", "Pedro II do Brasil", "Eduardo VII do Reino Unido"). Same WDQS query as sparqlmatch.py; writes cand2/."""
import json, os, re, sys, time, glob
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')
sys.argv = [sys.argv[0]]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wdq import sparql, lit, QT, parse
A = os.path.join(ROOT, 'android/app/src/main/assets/leaders.json')
L = json.load(open(A)); P = json.load(open(os.path.join(ROOT, 'tools/leaders/people.json')))
STRIP = re.compile(r"^(Reino|Império|República|Principado|Grão-Ducado|Ducado|Condado|Sultanato|Emirado|Canato|Califado|Estado|Confederação|Federação|Margraviato|Eleitorado|Landgraviato|Arquiducado|Xogunato|Vice-Reino|Domínio|União|Monarquia|Senhorio)( Unido)?\s+(de|do|da|dos|das)\s+", re.I)
def countries(unit):
    b = re.sub(r'\s*\(.*\)\s*$', '', unit).strip()
    out = {b}
    m = STRIP.match(b)
    if m and not m.group(2): out.add(b[m.end():])
    return out
vs = set()
for key in ('l', 'h'):
    for unit, sp in L[key].items():
        for y0, y1, nm in sp:
            if not nm or nm in ('-', 'NONE') or f'{nm}|{y0}|{y1}' in P: continue
            base = re.sub(r'\s*\(.*?\)\s*', ' ', nm).strip()
            for c in countries(unit):
                for prep in ('de', 'do', 'da'):
                    vs.add(f'{base} {prep} {c}')
vs = sorted(vs); print('variants', len(vs), flush=True)
os.makedirs('cand2', exist_ok=True)
B = 150
for i in range(0, len(vs), B):
    fn = f'cand2/{i // B:03d}.json'
    if os.path.exists(fn): continue
    batch = vs[i:i + B]
    values = ' '.join(f'{lit(v)}@pt' for v in batch)
    q = QT.replace('VALUESHERE', values)
    t0 = time.time()
    try: rows = sparql(q)
    except SystemExit: print('fail', i, flush=True); time.sleep(60); continue
    json.dump(parse(rows), open(fn, 'w'), ensure_ascii=False)
    print(i // B, len(rows), round(time.time() - t0), flush=True)
    time.sleep(max(5, 62 - (time.time() - t0)))
print('done')
