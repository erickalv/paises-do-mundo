#!/bin/bash
# copia o bloco pronto para o repositório (docs/ e tools/formato2/)
set -e; R=/home/user/paises-do-mundo; B=/home/user/b35; O=$R/tools/formato2/bloco1815; D=$R/docs/bloco1815; V=$R/tools/formato2/bloco1840
mkdir -p $O/gaz $D
for f in $(cd $V; ls | grep -v '^gaz$\|README'); do cp $B/${f//34/35} $O/; done
cp $B/emenda_confere.py $O/
# só as cidades usadas em pontos35.txt (GeoNames, CC BY 4.0)
(cd $B; python3 - $O/gaz/cidades.csv <<'P'
import csv,sys,cidade
U=set()
for l in open('pontos35.txt'):
    if l.strip() and l[0]!='#':
        r,cc,f,an,t=l.rstrip('\n').split('|')
        for x in t.split(';'):
            if '@' not in x: U|={(q[0],q[1]) for q in cidade.acha(x,cc)}
R=csv.DictReader(open('gaz/cidades.csv')); w=csv.DictWriter(open(sys.argv[1],'w'),R.fieldnames); w.writeheader(); k=0
for r in R:
    if (float(r['lat']),float(r['lon'])) in U: w.writerow(r); k+=1
print(k,'cidades do GeoNames')
P
)
(cd $B; python3 documenta.py $D); cp $B/ohm-usadas.json $D/; gzip -9nc $B/b35-formas.json > $D/formas.json.gz
for f in cidades34.py; do cp $B/$f $V/; done
