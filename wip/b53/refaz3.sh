#!/bin/bash
cd "$(dirname "$0")"; python3 emenda53.py > em.txt 2>&1 && ./indigenas.sh && python3 gera_cidades53.py && ./faz.sh; echo FIM $?
