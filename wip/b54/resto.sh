#!/bin/bash
set -e; cd "$(dirname "$0")"
(python3 pecas.py b54-eu.json pec.json; python3 linhas.py pec.json lin.json; EARCUT=${EARCUT:-/home/user/work/node_modules/earcut/src/earcut.js} node pack-linhas.mjs lin.json hist2.bin; python3 confere_pecas.py b54-eu.json hist2.bin)
python3 provas.py b54-formas.json cidades54 cidades_arq cidades53 cidades52 cidades51 cidades50 cidades49 cidades48 cidades47 cidades46 cidades45 cidades44 cidades43 cidades42 cidades41 cidades40 cidades39 cidades38 cidades37 cidades36 cidades35 cidades34 cidades33 cidades32 cidades31 cidades
