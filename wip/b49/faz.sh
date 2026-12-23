#!/bin/bash
# bloco.pkl -> hist2.bin + b49-hist2.json, com as conferências (as provas das cidades correm ao lado do empacotamento)
set -e; cd "$(dirname "$0")"
python3 finaliza.py ${PILOTO:-/home/user/b23/piloto.json} ${PILOTOH:-/home/user/pilot/hist2.json} b49-eu.json b49-hist2.json > fin.txt 2>&1 || { tail -3 fin.txt; exit 1; }
grep "área" fin.txt
grep "anos do formato novo" fin.txt
(python3 pecas.py b49-eu.json pec.json; python3 linhas.py pec.json lin.json; EARCUT=${EARCUT:-/home/user/work/node_modules/earcut/src/earcut.js} node pack-linhas.mjs lin.json hist2.bin; python3 confere_pecas.py b49-eu.json hist2.bin) &
printf '%s\n' cidades_arq cidades49 cidades43 cidades42 cidades41 cidades40 cidades39 cidades38 cidades37 cidades36 cidades35 cidades34 cidades33 cidades32 cidades31 cidades | xargs -P2 -I{} sh -c 'python3 {}.py b49-formas.json > prova-{}.txt 2>&1'; for c in cidades_arq cidades49 cidades43 cidades42 cidades41 cidades40 cidades39 cidades38 cidades37 cidades36 cidades35 cidades34 cidades33 cidades32 cidades31 cidades; do echo "$c: $(tail -1 prova-$c.txt)"; grep DIFERE prova-$c.txt || true; done; wait
