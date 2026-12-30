#!/bin/bash
# ./prepara.sh 68 69 1100 1075: deixa a pasta de um bloco pronta para dividir (README, scripts do bloco seguinte, provas antigas, ensaio)
set -e; cd "$(dirname "$0")"; a=$1; b=$2; ya=$3; yb=$4
python3 docbloco.py $a $b $ya $yb | tail -n 1; python3 porta.py $a $b $ya $yb | tail -n 2
T=$(head -1 b$b/README.md | sed 's/^# //'); python3 - "$b" "$T" <<'P'
import sys,re
b,t=sys.argv[1:]; p=f'/home/user/b{b}/bloco{b}.py'; s=open(p).read().split('\n'); s[0]=re.sub(r'"""Bloco .*?(?=\. Mesmo)',lambda m:'"""'+t,s[0],count=1); open(p,'w').write('\n'.join(s)); print(s[0][:160])
P
cp --update=none b$a/cidades[3-6]*.py b$a/cid_arq.txt b$b/
for f in junta.sh refaz4.sh refaz3.sh; do [ -f b$a/$f ] && sed "s/b$a/b$b/g; s/emenda$a/emenda$b/g; s/gera_cidades$a/gera_cidades$b/g; s/cidades$a/cidades$b/g" b$a/$f > b$b/$f && chmod +x b$b/$f; done
sed -i 's/-P[0-9]/-P1/' b$b/indigenas.sh; chmod +x b$b/*.sh
sed -n 21p b$b/nomes$b.py | cut -c1-80; python3 lintadm.py b$b/nomes$b.py b$b/zonas$b.py | tail -n 2 | cut -c1-200; python3 ensaio.py $b $((yb+24)) $yb 2>&1 | tail -n 1 | cut -c1-200
