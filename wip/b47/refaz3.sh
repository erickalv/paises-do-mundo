#!/bin/bash
cd "$(dirname "$0")"; python3 emenda47.py > em.txt 2>&1 && ./indigenas.sh && python3 gera_cidades47.py && ./faz.sh; echo FIM $?
