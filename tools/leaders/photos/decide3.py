"""Third decision (issue #12), for spans still without a portrait in people.json, from cand3/ (pass3.py).
A candidate is good when it is a human with a Wikipedia article (pt or en), at least one post or noble title (P39/P97),
and dates that fit the span: born at most 90 years before its start (and not after it), not dead before it; with no
birth date, dead at most 90 years after its end; with neither, floruit within 50 years of the span. Exactly one good
candidate among the "Name de/do/da Country" labels wins; else exactly one among the plain names. Ambiguous = left empty.
Only adds to people.json (an entry that already has a portrait is kept). Usage: decide3.py LEADERS.json"""
import json, glob, re, urllib.parse, collections, os, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')
A = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'android/app/src/main/assets/leaders.json')
PJ = os.path.join(ROOT, 'tools/leaders/people.json')
L = json.load(open(A)); P = json.load(open(PJ))
C = collections.defaultdict(dict)
for f in sorted(glob.glob('cand3/*.json')):
    for n, lst in json.load(open(f)).items():
        for c in lst: C[n][c['q']] = c
STRIP = re.compile(r"^(Reino|Império|República|Principado|Grão-Ducado|Ducado|Condado|Sultanato|Emirado|Canato|Califado|Estado|Confederação|Federação|Margraviato|Eleitorado|Landgraviato|Arquiducado|Xogunato|Vice-Reino|Domínio|União|Monarquia|Senhorio|Coroa|Dinastia)( Unido)?\s+(de|do|da|dos|das)?\s*", re.I)
def countries(unit):
    b = re.sub(r'\s*\(.*\)\s*$', '', unit).strip()
    out = {b}
    m = STRIP.match(b)
    if m and not m.group(2) and b[m.end():]: out.add(b[m.end():])
    return out
def ok(c, y0, y1):
    if not (c['pt'] or c['en']) or c['np'] < 1: return False
    b, d, f = c['b'], c['d'], c['f']
    if b is not None:
        if b > y0 + 1 or b < y0 - 90: return False
        return d is None or d >= y0 - 1
    if d is not None: return y0 - 1 <= d <= y1 + 90
    return f is not None and y0 - 50 <= f <= y1 + 50
def title(u, lang):
    return lang + ':' + urllib.parse.unquote(u.rsplit('/wiki/', 1)[1]).replace('_', ' ') if u else None
stats = collections.Counter(); new = {}
for key in ('l', 'h'):
    for unit, sp in L[key].items():
        for y0, y1, nm in sp:
            if not nm or nm in ('-', 'NONE'): continue
            k = f'{nm}|{y0}|{y1}'
            if k in new or (P.get(k) and P[k].split('|')[0]): continue
            base = re.sub(r'\s*\(.*?\)\s*', ' ', nm).strip()
            c2 = {}
            for co in countries(unit):
                for prep in ('de', 'do', 'da'): c2.update(C.get(f'{base} {prep} {co}', {}))
            good = [c for c in c2.values() if ok(c, y0, y1)]
            if len(good) != 1:
                c1 = {}
                vs = {nm, base}; m = re.search(r'\((.*?)\)', nm)
                if m: vs.add(m.group(1).strip())
                for v in vs: c1.update(C.get(v, {}))
                good = [c for c in c1.values() if ok(c, y0, y1)]
            if len(good) != 1: stats['amb' if good else 'none'] += 1; continue
            c = good[0]
            f = urllib.parse.unquote(c['img'].rsplit('/', 1)[1]) if c['img'] else ''
            old = P.get(k)
            if old and old.split('|')[2] != c['q']: stats['conflict'] += 1; continue   # the earlier pass chose another person
            w = title(c['pt'], 'pt') or title(c['en'], 'en') or ''
            new[k] = f'{f}|{w}|{c["q"]}'
            stats['photo' if f else 'nophoto'] += 1
P.update(new)
json.dump(P, open(PJ, 'w'), ensure_ascii=False, indent=0, sort_keys=True)
print(stats, len(new))
