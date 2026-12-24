#!/bin/bash
# só regras novas de remenda.py: bloco.pkl a partir de bloco0.pkl, sem montar o arquivo do app
cd "$(dirname "$0")"; python3 ../remendo.py b67 > em4.txt 2>&1 && ./indigenas.sh && python3 gera_cidades67.py; echo FIM $?
