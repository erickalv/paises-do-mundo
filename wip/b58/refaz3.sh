#!/bin/bash
cd "$(dirname "$0")"; python3 emenda58.py > em.txt 2>&1 && ./indigenas.sh && python3 gera_cidades58.py && ./faz.sh; echo FIM $?
