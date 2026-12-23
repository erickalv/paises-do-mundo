#!/bin/bash
cd "$(dirname "$0")"; python3 roda.py > r2.txt 2>&1 && python3 conf_fichas.py > conf.txt 2>&1; python3 emenda48.py > em.txt 2>&1 && ./indigenas.sh && python3 gera_cidades48.py && ./faz.sh; echo FIM $?
