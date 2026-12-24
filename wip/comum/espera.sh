#!/bin/bash
# espera.sh SEGUNDOS arquivo...: espera até uma linha FIM/VIGIA em algum arquivo (ou o tempo acabar) e mostra o estado
n=$1; shift; f=$(date +%s); while [ $(( $(date +%s)-f )) -lt $n ]; do for a in "$@"; do grep -q "^FIM\|^VIGIA" $a 2>/dev/null && { echo "$a: $(grep '^FIM\|^VIGIA' $a)"; f=0; }; done; sleep 3; done
date +%T; G=$(dirname $(find /sys/fs/cgroup -name memory.limit_in_bytes -path "*bash*" | head -1)); echo "$(( ($(cat $G/memory.limit_in_bytes)-$(awk "/^rss /{print \$2}" $G/memory.stat))/1048576 )) MB livres"
