#!/bin/bash
set -e; cd "$(dirname "$0")"; python3 pecas.py b70-eu.json pec.json; python3 linhas.py pec.json lin.json; EARCUT=${EARCUT:-/home/user/work/node_modules/earcut/src/earcut.js} node pack-linhas.mjs lin.json hist2.bin; python3 confere_pecas.py b70-eu.json hist2.bin; echo FIM $?
