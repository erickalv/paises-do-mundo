#!/bin/bash
cd "$(dirname "$0")"; python3 emenda54.py > em.txt 2>&1 && ./indigenas.sh && python3 gera_cidades54.py && ./faz.sh; echo FIM $?
