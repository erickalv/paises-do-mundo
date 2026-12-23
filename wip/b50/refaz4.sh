#!/bin/bash
cd "$(dirname "$0")"; ./indigenas.sh && python3 gera_cidades50.py && ./faz.sh; echo FIM $?
