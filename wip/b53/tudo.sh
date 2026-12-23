#!/bin/bash
cd "$(dirname "$0")"; python3 geraponto.py && python3 roda.py > r2.txt 2>&1 && python3 conf_fichas.py > conf.txt 2>&1 && ./refaz3.sh; echo FIMTUDO $?
