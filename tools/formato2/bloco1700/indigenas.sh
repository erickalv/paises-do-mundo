#!/bin/bash
# depois de emenda42.py: devolve aos povos as terras só reivindicadas (bloco0.pkl -> bloco.pkl), uma parte por processo (cerca de 12 min)
set -e; cd "$(dirname "$0")"; cp bloco.pkl bloco0.pkl
printf '%s\n' 0 1 2 3 4 | xargs -P4 -I{} sh -c 'python3 indigenas42.py {} > ind_{}.txt 2>&1'
python3 indigenas42.py > ind.txt 2>&1 || { tail -3 ind.txt; exit 1; }; tail -1 ind.txt | cut -c1-60
