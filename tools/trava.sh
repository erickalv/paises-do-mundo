#!/usr/bin/env bash
# Trava de push em main entre frentes que rodam o build longo (ver tools/README.md, "Push em main").
# A trava é o branch "trava" no GitHub: cada mudança é um commit vazio cujo título diz o estado
# ("livre" ou "trava: FRENTE"). O push sem --force só passa se ninguém mexeu no branch desde
# a leitura, então duas frentes nunca pegam a trava ao mesmo tempo.
#   bash tools/trava.sh ver
#   bash tools/trava.sh pegar "nome da frente"   (sai com 1 se outra frente está com ela)
#   bash tools/trava.sh soltar
#   bash tools/trava.sh forcar "nome da frente"  (só se a trava tem mais de 3 h: a outra sessão caiu)
set -euo pipefail
cd "$(dirname "$0")/.."
B=refs/remotes/origin/trava
estado() { git fetch -q --depth 1 origin "+refs/heads/trava:$B"; git log -1 --format=%s "$B"; }
mover() {  # mover "título": novo commit vazio sobre a ponta lida
  local c
  c=$(git -c user.name="erickalv" -c user.email="erickalv@users.noreply.github.com" \
      commit-tree "$(git hash-object -t tree /dev/null)" -p "$B" -m "$1")
  git push -q origin "$c:refs/heads/trava" 2>/dev/null
}
case "${1:-ver}" in
  ver) estado >/dev/null; git log -1 --format="%s (desde %cI)" "$B" ;;
  pegar)
    s=$(estado)
    if [ "$s" != livre ]; then git log -1 --format="OCUPADA: %s (desde %cI)" "$B"; exit 1; fi
    if mover "trava: ${2:?nome da frente}"; then echo "trava pegada: $2"
    else echo "outra frente pegou antes"; estado >/dev/null; git log -1 --format="OCUPADA: %s" "$B"; exit 1; fi ;;
  soltar) estado >/dev/null; mover "livre" && echo "trava solta" ;;
  forcar) estado >/dev/null; mover "trava: ${2:?nome da frente} (forçada)" && echo "trava forçada: $2" ;;
  *) echo "uso: trava.sh ver|pegar NOME|soltar|forcar NOME"; exit 2 ;;
esac
