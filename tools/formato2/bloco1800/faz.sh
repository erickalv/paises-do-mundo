#!/bin/bash
# bloco.pkl -> hist2.bin + b35-hist2.json, com as conferências
set -e; cd "$(dirname "$0")"
python3 finaliza.py ${PILOTO:-/home/user/b23/piloto.json} ${PILOTOH:-/home/user/pilot/hist2.json} b35-eu.json b35-hist2.json > fin.txt 2>&1 || { tail -3 fin.txt; exit 1; }
grep "área" fin.txt; python3 pecas.py b35-eu.json pec.json; python3 linhas.py pec.json lin.json; EARCUT=${EARCUT:-/home/user/work/node_modules/earcut/src/earcut.js} node pack-linhas.mjs lin.json hist2.bin; python3 confere_pecas.py b35-eu.json hist2.bin; python3 cidades35.py & python3 cidades34.py b35-formas.json & python3 cidades33.py b35-formas.json & python3 cidades32.py b35-formas.json & python3 cidades31.py b35-formas.json & python3 cidades.py b35-formas.json & wait
