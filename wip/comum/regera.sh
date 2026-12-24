#!/bin/bash
# regera as bases e os pontos dos blocos ainda não montados, do mais novo para o mais velho
cd /home/user; set -e
passo(){ python3 basegen.py b$1/pontos$1.txt $2 b$3/base$2.txt >/dev/null; (cd b$3; python3 geraponto.py | tail -1; python3 cidade.py | grep "SEM\|CONFL"); echo "b$3 ok"; }
passo 49 1575 50; passo 50 1550 51; passo 51 1525 52; passo 52 1500 53; passo 53 1475 54; passo 54 1450 55; passo 55 1425 56; passo 56 1400 57
passo 57 1375 58; passo 58 1350 59
passo 59 1325 60; passo 60 1300 61; passo 61 1275 62; passo 62 1250 63; passo 63 1225 64
passo 64 1200 65
passo 65 1175 66
passo 66 1150 67; passo 67 1125 68
passo 68 1100 69
passo 69 1075 70
passo 70 1050 71
passo 71 1025 72
passo 72 1000 73
passo 73 975 74
passo 74 950 75
passo 75 925 76
passo 76 900 77
passo 77 875 78
passo 78 850 79
