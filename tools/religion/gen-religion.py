#!/usr/bin/env python3
"""Religion of each territory of the History tab, year by year (from the first year of the History ruler, OPEN_FROM), into android/app/src/main/assets/religion.json.

Rule (shown in the app): the religion of the STATE: its official religion, or that of the ruler/dynasty where there was
no formal one, or that of most of the people where the state is secular. In colonies and provinces ruled from outside,
the religion of most of the local people. Occupied or disputed land keeps the religion of the country it belongs to.
Where this is not clear from the sources, the territory is left out ("-").

rules.txt: one rule per line, "CODE | y0-y1 | regex" (regex searched in the territory name; "*" = every year).
In place of a regex, "@file.txt" matches the exact names listed in that file (one per line, next to rules.txt).
The first rule that matches the name and the year wins. Sources of each block are noted in rules.txt.

Usage: python3 gen-religion.py [--report]
"""
import json, re, sys, os

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.environ.get('HIST_ASSETS') or os.path.join(HERE, '..', '..', 'android', 'app', 'src', 'main', 'assets')
# first year of the History ruler (OPEN_FROM in hist-modern.mjs; HIST_OPEN overrides it, as in the build)
FROM = int(os.environ.get('HIST_OPEN') or re.search(r'OPEN_FROM = .*?(-?\d+);', open(os.path.join(HERE, '..', 'hist-modern.mjs'), encoding='utf-8').read()).group(1))

LABELS = {
    'CAT': 'Cristianismo católico',
    'ORT': 'Cristianismo ortodoxo',
    'PROT': 'Cristianismo protestante',
    'MIA': 'Cristianismo ortodoxo oriental',
    'CRI': 'Cristianismo (vários ramos)',
    'SUN': 'Islã sunita',
    'XII': 'Islã xiita',
    'IBA': 'Islã ibadita',
    'JUD': 'Judaísmo',
    'HIN': 'Hinduísmo',
    'HB': 'Hinduísmo e budismo',
    'BUD': 'Budismo',
    'SIK': 'Sikhismo',
    'CHI': 'Religiões chinesas (confucionismo, taoismo e budismo)',
    'CON': 'Confucionismo',
    'JAP': 'Xintoísmo e budismo',
    'TRA': 'Religiões tradicionais',
    'ATE': 'Ateísmo de Estado',
}


def read_rules(path):
    rules = []
    for n, line in enumerate(open(path, encoding='utf-8'), 1):
        line = line.rstrip('\n')
        if not line.strip() or line.lstrip().startswith('#'):
            continue
        parts = [p.strip() for p in line.split(' | ', 2)]
        if len(parts) != 3:
            sys.exit(f'rules.txt:{n}: bad line: {line}')
        code, yr, rx = parts
        if code != '-' and code not in LABELS:
            sys.exit(f'rules.txt:{n}: unknown code {code}')
        if yr == '*':
            y0, y1 = -9999, 9999
        else:
            a, b = re.fullmatch(r'(-?\d+)-(-?\d+)', yr).groups()  # anos a.C. negativos: "-99--1"
            y0, y1 = int(a), int(b)
        if rx.startswith('@'):
            names = [l.strip() for l in open(os.path.join(HERE, rx[1:]), encoding='utf-8') if l.strip()]
            rx = '^(?:' + '|'.join(re.escape(x) for x in names) + ')$'
        rules.append((code, y0, y1, re.compile(rx), n))
    return rules


def territory_years():
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); from histjson import load_history
    h = load_history(os.path.join(ASSETS, 'history.json'))
    ents = json.load(open(os.path.join(ASSETS, 'entities.json'), encoding='utf-8'))
    years = {}
    def add(name, y0, y1):
        if not name:
            return
        s = years.setdefault(name, set())
        s.update(range(max(y0, FROM), y1 + 1))
    modern = h['modernFrom']
    for e in h['eras']:
        for u in e['u']:
            add(u[0], e['y0'], min(e['y1'], modern - 1))
    # 1946 on: a country of today's map shows under its own name only in the years no historical row takes it in
    covered = {}
    for u in h['units']:
        add(u[1], max(u[3], modern), u[4])
        for m in u[5]:
            covered.setdefault(m, set()).update(range(u[3], u[4] + 1))
    for e in ents:
        add(e['n'], modern, h['to'])
        years[e['n']] -= covered.get(e['id'], set())
    return {k: v for k, v in years.items() if v}


def main():
    rules = read_rules(os.path.join(HERE, 'rules.txt'))
    out, missing, used = {}, {}, set()
    for name, ys in sorted(territory_years().items()):
        runs = []
        for y in sorted(ys):
            code = None
            for c, y0, y1, rx, n in rules:
                if y0 <= y <= y1 and rx.search(name):
                    code = c; used.add(n)
                    break
            if code is None:
                missing.setdefault(name, []).append(y)
            if code in (None, '-'):
                continue
            lab = LABELS[code]
            if runs and runs[-1][2] == lab and runs[-1][1] == y - 1:
                runs[-1][1] = y
            else:
                runs.append([y, y, lab])
        if runs:
            out[name] = runs
    with open(os.path.join(ASSETS, 'religion.json'), 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, separators=(',', ':'))
    print(f'{len(out)} territories with religion; {len(missing)} with years matched by no rule', file=sys.stderr)
    if '--report' in sys.argv:
        for name, ys in missing.items():
            print(f'{name} {ys[0]}-{ys[-1]}')
        unused = [n for c, y0, y1, rx, n in rules if n not in used]
        if unused:
            print('unused rules at lines:', unused, file=sys.stderr)


if __name__ == '__main__':
    main()
