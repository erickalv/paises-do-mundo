#!/bin/bash
# copia o bloco pronto para o repositório (docs/ e tools/formato2/)
set -e; R=/home/user/paises-do-mundo; B=/home/user/b68; O=$R/tools/formato2/bloco1100; D=$R/docs/bloco1100; V=$R/tools/formato2/bloco1125
mkdir -p $O/gaz $D
for f in $(cd $V; ls | grep -v '^gaz$\|README\|^muda\|^base[0-9]\|^ohmde$\|^alemanha\|^interior'); do g=${f//67/68}; cp $B/$g $O/; done
cp $B/base1125.txt $B/gera_cidades68.py $B/cid68.txt $B/ilhas.py $B/arquipelago.py $B/cidades_arq.py $B/provas.py $O/; mkdir -p $O/ohmde; cp $B/emenda_confere.py $B/ver.py $B/onde.py $B/olha.py $B/indigenas68.py $B/indigenas.sh $B/postos68.txt $O/; cp $B/../b37/ohmde/{pega.py,monta.py,q.txt,q2.txt} $O/ohmde/
# só as cidades usadas em pontos68.txt (GeoNames, CC BY 4.0)
(cd $B; python3 - $O/gaz/cidades.csv <<'P'
import csv,sys,cidade
U=set()
for l in open('pontos68.txt'):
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
(cd $B; python3 documenta.py $D); cp $B/ohm-usadas.json $D/; xz -T3 -6 -c $B/b68-formas.json > $D/formas.json.xz

