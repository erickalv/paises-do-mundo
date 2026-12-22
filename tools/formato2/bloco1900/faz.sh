#!/bin/bash
# bloco.pkl -> hist2.bin + b32-hist2.json, com as conferências
set -e; cd "$(dirname "$0")"
python3 finaliza.py ${PILOTO:-/home/user/b23/piloto.json} ${PILOTOH:-/home/user/pilot/hist2.json} b32-eu.json b32-hist2.json > fin.txt 2>&1 || { tail -3 fin.txt; exit 1; }
grep "área" fin.txt; python3 pecas.py b32-eu.json pec.json; python3 linhas.py pec.json lin.json; EARCUT=${EARCUT:-/home/user/work/node_modules/earcut/src/earcut.js} node pack-linhas.mjs lin.json hist2.bin; python3 confere_pecas.py b32-eu.json hist2.bin; python3 cidades32.py & python3 cidades31.py b32-formas.json & python3 cidades.py b32-formas.json & wait
