#!/bin/bash
# só a emenda e as terras indígenas: bloco.pkl pronto para o bloco anterior no tempo, sem montar o arquivo do app
cd "$(dirname "$0")"; python3 emenda65.py > em.txt 2>&1 && cp bloco.pkl bloco0.pkl && ./indigenas.sh && python3 gera_cidades65.py; echo FIM $?
