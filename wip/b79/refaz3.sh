#!/bin/bash
cd "$(dirname "$0")"; python3 emenda79.py > em.txt 2>&1 && cp bloco.pkl bloco0.pkl && ./indigenas.sh && python3 gera_cidades79.py && ./faz.sh; echo FIM $?
