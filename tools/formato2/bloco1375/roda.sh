#!/bin/bash
# Refaz o bloco 1375-1399 do zero. Rode na pasta de trabalho (ver README.md). Uns 30 min, 4 processos.
set -e; cd "$(dirname "$0")"
python3 lista.py; python3 clio.py          # OpenHistoricalMap e Cliopatria do período
python3 bruto.py                           # divide cada país de hoje pelas fronteiras de cada ano
python3 tab31.py                           # que nome do app corresponde a cada peça
python3 roda.py                            # nomes e datas corrigidos, reinos e zonas de guerra, escolha das formas (GUARDADO=1 reaproveita a divisão)
python3 conf_fichas.py; python3 emenda57.py; ./indigenas.sh
./faz.sh
