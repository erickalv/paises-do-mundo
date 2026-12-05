"""Decide one Wikidata person per leader span (conservative) from cand/*.json and write
tools/leaders/people.json: {"Name|y0|y1": "Commons file|pt:Título or en:Title|Qid"}."""
import json, glob, re, urllib.parse, collections, sys, os
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')
A = os.path.join(ROOT, 'android/app/src/main/assets/leaders.json')
L = json.load(open(A))
C = collections.defaultdict(dict)
for f in sorted(glob.glob('cand/*.json')) + sorted(glob.glob('cand2/*.json')):
    for n, lst in json.load(open(f)).items():
        for c in lst: C[n][c['q']] = c

def variants(nm):
    vs = {nm, re.sub(r'\s*\(.*?\)\s*', ' ', nm).strip()}
    m = re.search(r'\((.*?)\)', nm)
    if m: vs.add(m.group(1).strip())
    return [v for v in vs if v]

STRIP = re.compile(r"^(Reino|Império|República|Principado|Grão-Ducado|Ducado|Condado|Sultanato|Emirado|Canato|Califado|Estado|Confederação|Federação|Margraviato|Eleitorado|Landgraviato|Arquiducado|Xogunato|Vice-Reino|Domínio|União|Monarquia|Senhorio)( Unido)?\s+(de|do|da|dos|das)\s+", re.I)
def countries(unit):
    b = re.sub(r'\s*\(.*\)\s*$', '', unit).strip()
    out = {b}
    m = STRIP.match(b)
    if m and not m.group(2): out.add(b[m.end():])
    return out

def ok(c, y0, y1):
    b, d = c['b'], c['d']
    if b is None or b > y0 or b < y0 - 90: return False
    if d is not None and d < y0: return False
    return any(s <= y1 + 1 and (e is None or e >= y0 - 1) for s, e in c['spans'])

def title(u, lang):
    return lang + ':' + urllib.parse.unquote(u.rsplit('/wiki/', 1)[1]).replace('_', ' ') if u else None

out, stats = {}, collections.Counter()
for key in ('l', 'h'):
    for unit, sp in L[key].items():
        for y0, y1, nm in sp:
            if not nm or nm in ('-', 'NONE'): continue
            k = f'{nm}|{y0}|{y1}'
            if k in out: continue
            cands = {}
            for v in variants(nm): cands.update(C.get(v, {}))
            good = [c for c in cands.values() if ok(c, y0, y1)]
            if len(good) != 1:
                # second pass: "Afonso XII de Espanha", "Pedro II do Brasil" (only the label with this unit's country)
                base = re.sub(r'\s*\(.*?\)\s*', ' ', nm).strip(); c2 = {}
                for co in countries(unit):
                    for prep in ('de', 'do', 'da'): c2.update(C.get(f'{base} {prep} {co}', {}))
                g2 = [c for c in c2.values() if ok(c, y0, y1)]
                if len(g2) == 1: good = g2
            if len(good) != 1:
                stats['amb' if good else 'none'] += 1; continue
            c = good[0]
            f = urllib.parse.unquote(c['img'].rsplit('/', 1)[1]) if c['img'] else ''
            w = title(c['pt'], 'pt') or title(c['en'], 'en') or ''
            out[k] = f'{f}|{w}|{c["q"]}'
            stats['photo' if f else 'nophoto'] += 1
json.dump(out, open(os.path.join(ROOT, 'tools/leaders/people.json'), 'w'), ensure_ascii=False, indent=0, sort_keys=True)
print(stats, len(out))
