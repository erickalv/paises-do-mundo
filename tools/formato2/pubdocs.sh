#!/bin/bash
# uso: pubdocs.sh BNN(44) NOVO(1660) VELHO(1683) "1660–1682" "1683–1699" DECISAO.md
set -e; N=$1; NV=$2; VL=$3; AN="$4"; AV="$5"; DEC=$6; W=/home/user/b$N; R=/home/user/paises-do-mundo; cd $R
(cd $W; bash publica.sh | tail -3); cp $W/README.md tools/formato2/bloco$NV/README.md; cp $W/decisao.md docs/decisoes/$DEC
for m in $W/muda$N.txt $W/conf_fichas.py; do [ -f $m ] && cp $m tools/formato2/bloco$NV/; done
rm -f tools/formato2/bloco$NV/cidades$((N-1)).py
[ -f docs/bloco$VL/formas.json.gz ] && git rm -q docs/bloco$VL/formas.json.gz
sed -i "s#docs/bloco$VL/formas.json.gz#docs/bloco$NV/formas.json.gz#g; s#Formas prontas ($VL–2026)#Formas prontas ($NV–2026)#g" tools/formato2/*/README.md
python3 - "$N" "$NV" "$VL" "$AN" "$AV" <<'P'
import sys,json,re
N,NV,VL,AN,AV=sys.argv[1:]; V=str(int(N)-1)
p='tools/formato2/README.md'; s=open(p).read(); a=f' e `bloco{VL}/` ({AV}), cada um'; assert a in s; s=s.replace(a,f', `bloco{VL}/` ({AV}) e `bloco{NV}/` ({AN}), cada um'); open(p,'w').write(s)
rel=len(json.load(open(f'docs/bloco{NV}/ohm-usadas.json'))); p='docs/fontes-e-licencas.md'; L=open(p).read().split('\n')
k=[i for i,l in enumerate(L) if f'bloco {AV} ' in l]; assert len(k)==4,k
novo=[]
for i in k:
    l=L[i].replace(AV,AN).replace(f'bloco{VL}',f'bloco{NV}').replace(f'nomes{V}.py',f'nomes{N}.py').replace(f'africa{V}.py',f'africa{N}.py'); novo.append(re.sub(r'OpenHistoricalMap, \d+ relações',f'OpenHistoricalMap, {rel} relações',l))
L[k[-1]+1:k[-1]+1]=novo; open(p,'w').write('\n'.join(L))
P
grep -c "license\|licen" $W/ohm-usadas.json; git status -s | wc -l; du -sh docs/bloco$NV tools/formato2/bloco$NV
