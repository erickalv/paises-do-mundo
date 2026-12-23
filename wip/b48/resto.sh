#!/bin/bash
cd /home/user/b48
(python3 pecas.py b48-eu.json pec.json; python3 linhas.py pec.json lin.json; EARCUT=/home/user/work/node_modules/earcut/src/earcut.js node pack-linhas.mjs lin.json hist2.bin; python3 confere_pecas.py b48-eu.json hist2.bin) > pack.txt 2>&1 &
printf '%s\n' cidades48 cidades_arq cidades43 cidades42 cidades41 cidades40 cidades39 cidades38 cidades37 cidades36 cidades35 cidades34 cidades33 cidades32 cidades31 cidades | xargs -P2 -I{} sh -c 'python3 {}.py b48-formas.json > prova-{}.txt 2>&1'
wait; echo FIM > resto.txt
cd /home/user/b49; ./prim.sh > prim.txt 2>&1
