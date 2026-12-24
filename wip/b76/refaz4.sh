#!/bin/bash
# só regras novas de remenda.py: a partir de bloco0.pkl
cd "$(dirname "$0")"; python3 ../remendo.py b76 > em4.txt 2>&1 && ./indigenas.sh && python3 gera_cidades76.py && ./faz.sh; echo FIM $?
