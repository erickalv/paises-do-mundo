#!/bin/bash
# bloco.pkl -> hist2.bin + b78-hist2.json, com as conferências (as provas depois do empacotamento: juntas não cabem na memória)
set -e; cd "$(dirname "$0")"
python3 finaliza.py ${PILOTO:-/home/user/b23/piloto.json} ${PILOTOH:-/home/user/pilot/hist2.json} b78-eu.json b78-hist2.json > fin.txt 2>&1 || { tail -3 fin.txt; exit 1; }
grep "área" fin.txt || true
grep "anos do formato novo" fin.txt
(python3 pecas.py b78-eu.json pec.json; python3 linhas.py pec.json lin.json; EARCUT=${EARCUT:-/home/user/work/node_modules/earcut/src/earcut.js} node pack-linhas.mjs lin.json hist2.bin; python3 confere_pecas.py b78-eu.json hist2.bin)
python3 provas.py b78-formas.json cidades78 cidades_arq cidades77 cidades76 cidades75 cidades74 cidades73 cidades72 cidades71 cidades70 cidades69 cidades68 cidades67 cidades66 cidades65 cidades64 cidades63 cidades62 cidades61 cidades60 cidades59 cidades58 cidades57 cidades56 cidades55 cidades54 cidades53 cidades52 cidades51 cidades50 cidades49 cidades48 cidades47 cidades46 cidades45 cidades44 cidades43 cidades42 cidades41 cidades40 cidades39 cidades38 cidades37 cidades36 cidades35 cidades34 cidades33 cidades32 cidades31 cidades
