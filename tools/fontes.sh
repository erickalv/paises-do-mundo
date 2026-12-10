#!/usr/bin/env bash
# Prepara a pasta de trabalho dos scripts de dados numa sessão nova, em ~5 min:
# programas (rsvg-convert, Python), pacotes npm fixos, links para tools/ e as fontes
# do release "fontes" (historical-basemaps, Natural Earth admin-1, Cliopatria, OHM, REIGN).
# Uso: bash tools/fontes.sh [PASTA]      (padrão: /home/user/work)
set -euo pipefail
TOOLS=$(cd "$(dirname "$0")" && pwd)
W=${1:-/home/user/work}
URL=https://github.com/erickalv/paises-do-mundo/releases/download/fontes
mkdir -p "$W/dl/hb" "$W/scratch" "$W/data"

# 1. Programas
if ! command -v rsvg-convert >/dev/null; then
  apt-get update -q >/dev/null && apt-get install -y -q librsvg2-bin >/dev/null
fi
python3 -c "import shapely, rasterio, scipy, PIL; assert shapely.__version__ == '2.0.6'" 2>/dev/null ||
  pip install -q --break-system-packages -r "$TOOLS/requirements.txt"

# 2. Links para tools/ (o build usa NODE_OPTIONS="--preserve-symlinks --preserve-symlinks-main")
for f in "$TOOLS"/*; do
  n=$(basename "$f")
  [ "$n" = node_modules ] && continue
  [ -e "$W/$n" ] || ln -s "$f" "$W/$n"
done

# 3. Pacotes npm (versões em tools/package-lock.json)
(cd "$W" && npm ci --no-audit --no-fund --loglevel=error)

# 4. Fontes do release
cd "$W/dl"
curl -fsSL -o SHA256SUMS "$URL/SHA256SUMS"
for f in $(awk '{print $2}' SHA256SUMS); do
  if ! (grep " $f\$" SHA256SUMS | sha256sum -c --status) 2>/dev/null; then
    curl -fsSL --retry 3 -o "$f" "$URL/$f"
  fi
done
sha256sum -c --quiet SHA256SUMS
tar -xzf hb.tar.gz -C hb
[ -s admin1.geojson ] || gunzip -k admin1.geojson.gz
[ -s cliopatria.geojson ] || python3 -c "import zipfile; zipfile.ZipFile('cliopatria.geojson.zip').extractall('.')"
[ -s ohm-polys.jsonl ] || gunzip -k ohm-polys.jsonl.gz
mkdir -p reign && tar -xzf reign.tar.gz -C reign

cat <<MSG
Pronto: $W
  dl/hb/world_ANO.geojson, dl/admin1.geojson, dl/cliopatria.geojson, dl/ohm-polys.jsonl, dl/reign/
  export NODE_OPTIONS="--preserve-symlinks --preserve-symlinks-main --max-old-space-size=12288"
  Arquivo novo em tools/ depois disto: rode o script de novo (só cria os links que faltam).
  Antes de cada build: ls -la $W | grep -v -- '->' (todo arquivo de tools/ tem de ser link).
MSG
