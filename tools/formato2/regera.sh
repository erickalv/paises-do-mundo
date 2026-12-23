#!/bin/bash
# regera as bases e os pontos dos blocos ainda não montados, do mais novo para o mais velho
cd /home/user; set -e
passo(){ python3 basegen.py b$1/pontos$1.txt $2 b$3/base$2.txt >/dev/null; (cd b$3; python3 geraponto.py | tail -1; python3 cidade.py | grep "SEM\|CONFL"); echo "b$3 ok"; }
passo 49 1575 50; passo 50 1550 51; passo 51 1525 52; passo 52 1500 53; passo 53 1475 54; passo 54 1450 55; passo 55 1425 56; passo 56 1400 57
