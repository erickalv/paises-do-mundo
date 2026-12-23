#!/bin/bash
# copia o bloco pronto para o repositório (docs/ e tools/formato2/)
set -e; R=/home/user/paises-do-mundo; B=/home/user/b51; O=$R/tools/formato2/bloco1525; D=$R/docs/bloco1525; V=$R/tools/formato2/bloco1550
mkdir -p $O/gaz $D
for f in $(cd $V; ls | grep -v '^gaz$\|README\|^muda\|^base1\|^ohmde$\|^alemanha'); do g=${f//50/51}; cp $B/$g $O/; done
cp $B/interior.txt $O/
cp $B/base1550.txt $B/gera_cidades51.py $B/cid51.txt $B/ilhas.py $B/arquipelago.py $B/cidades_arq.py $B/provas.py $O/; mkdir -p $O/ohmde; cp $B/emenda_confere.py $B/ver.py $B/onde.py $B/olha.py $B/indigenas51.py $B/indigenas.sh $B/postos51.txt $O/; cp $B/../b37/ohmde/{pega.py,monta.py,q.txt,q2.txt} $O/ohmde/
# só as cidades usadas em pontos51.txt (GeoNames, CC BY 4.0)
(cd $B; python3 - $O/gaz/cidades.csv <<'P'
import csv,sys,cidade
U=set()
for l in open('pontos51.txt'):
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
(cd $B; python3 documenta.py $D); cp $B/ohm-usadas.json $D/; gzip -9nc $B/b51-formas.json > $D/formas.json.gz

