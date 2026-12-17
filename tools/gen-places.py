"""Gera android/app/src/main/assets/places.json a partir do CSV da Pleiades (branch fontes-pleiades: pleiades-places.csv.gz, CC BY 3.0 AWMC/ISAW).
Só lugares com posição precisa, nome, tipo conhecido e período atestado até 700 (intervalo <= 800 anos). Uso: python3 gen-places.py pleiades-places.csv.gz saida.json"""
import csv, gzip, json, sys
T = {'settlement': 'Povoado', 'port': 'Porto', 'fort': 'Forte', 'fort-2': 'Forte', 'temple': 'Templo', 'temple-2': 'Templo', 'aqueduct': 'Aqueduto', 'mine': 'Mina', 'sanctuary': 'Santuário', 'theatre': 'Teatro', 'amphitheatre': 'Anfiteatro'}
out, seen = [], set()
for x in csv.DictReader(gzip.open(sys.argv[1], 'rt', encoding='utf-8')):
    ts = [t.strip() for t in x['featureTypes'].split(',')]
    k = next((t for t in ts if t in T), None)
    if not k or not x['reprLat'] or not x['title'] or 'unlocated' in ts: continue
    try: a = int(x['minDate']); b = int(x['maxDate'])
    except ValueError: continue
    if b > 700 or b - a > 800 or x['locationPrecision'] != 'precise': continue
    n = x['title'].split('/')[0].strip().split(' (')[0]
    key = (n, round(float(x['reprLat']), 2), round(float(x['reprLong']), 2))
    if not n or key in seen: continue
    seen.add(key)
    out.append(dict(n=n, a=a, b=b, t=T[k], lat=round(float(x['reprLat']), 3), lon=round(float(x['reprLong']), 3)))
out.sort(key=lambda e: (e['a'], e['n']))
open(sys.argv[2], 'w', encoding='utf-8').write(json.dumps(out, ensure_ascii=False, separators=(',', ':')))
