#!/bin/bash
# faixa_prim.sh BLOCO…: divide os blocos um depois do outro ao lado da emenda; se faltar memória, espera e tenta de novo
cd /home/user
for b in "$@"; do
  for t in 1 2 3 4 5 6 7 8; do
    while [ "$(./espera.sh 1 /dev/null | tail -1 | cut -d' ' -f1)" -lt "${LIVRE:-7500}" ]; do sleep 15; done
    MINIMO=${MINIMO:-1500} ./vigia.sh b$b ./prim.sh > b$b/prim.txt 2>&1; echo "FIM $?" >> b$b/prim.txt
    grep -q VIGIA b$b/prim.txt || break
  done
  echo "b$b $(tail -1 b$b/prim.txt) $(date +%H:%M)" >> faixa_prim.log
done
