#!/bin/bash
# regras novas de remenda.py e, em seguida, a montagem
cd "$(dirname "$0")"; ./refaz5.sh > refaz.txt 2>&1; tail -1 refaz.txt | grep -q "FIM 0" && ./faz.sh > faz.txt 2>&1; echo FIM $? >> faz.txt
