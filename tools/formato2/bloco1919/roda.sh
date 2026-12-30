#!/bin/bash
# Refaz o bloco 1919-1945 do zero. Rode na pasta de trabalho (ver README.md). Uns 15 min, 4 processos.
set -e; cd "$(dirname "$0")"
python3 lista.py; python3 clio.py          # OpenHistoricalMap e Cliopatria do período
python3 bruto.py                           # divide cada país de hoje pelas fronteiras de cada ano
python3 tab31.py                           # que nome do app corresponde a cada peça
python3 roda2.py; python3 roda3.py         # nomes e datas corrigidos, zonas de guerra, escolha das formas
python3 conf_fichas.py; python3 emenda31.py
./faz.sh
