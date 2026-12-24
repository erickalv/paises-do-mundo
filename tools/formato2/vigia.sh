#!/bin/bash
# ./vigia.sh pasta comando: roda o comando na pasta e o encerra se a memória do grupo passar do limite menos 0,9 GB (MINIMO=1600 faz este sair antes do outro)
cd "$1"; shift; setsid "$@" & p=$!; G=$(find /sys/fs/cgroup -name memory.limit_in_bytes -path '*bash*' | head -1); G=$(dirname $G); L=$(cat $G/memory.limit_in_bytes)
while kill -0 $p 2>/dev/null; do l=$(( (L-$(awk '/^rss /{print $2}' $G/memory.stat))/1048576 )); [ $l -lt ${m:-99999} ] && m=$l; if [ $l -lt ${MINIMO:-900} ]; then kill -9 -- -$p; echo "VIGIA encerrou com $l MB livres"; exit 9; fi; sleep .5; done
wait $p; r=$?; echo "mínimo livre $m MB"; echo "FIM $r"; exit $r
