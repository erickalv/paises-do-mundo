#!/usr/bin/env bash
# Baixa as fontes externas nas versões fixas abaixo e grava em PASTA (padrão: up/).
# Roda no GitHub Actions (workflow "Fontes dos dados"), que publica a pasta no release "fontes".
# Para trocar a versão de uma fonte: mude a linha aqui e dê push (o workflow roda sozinho).
set -euo pipefail
OUT=${1:-up}
mkdir -p "$OUT"; OUT=$(cd "$OUT" && pwd)
T=$(mktemp -d)

HB=4b5039e50d8d2464b065bd76ad6086cd4597108d    # aourednik/historical-basemaps
NE=ca96624a56bd078437bca8184e78163e5039ad19    # nvkelso/natural-earth-vector (= v5.1.2)
CLIO=04b4e06bb4cce4f4834a057efbd23d4453619256  # Seshat-Global-History-Databank/cliopatria
REIGN=e4c5e4edfad088abf77603107eb40a5059f3cf49 # OEFDataScience/REIGN.github.io (gh-pages)
RAW=https://raw.githubusercontent.com

# historical-basemaps: só a pasta geojson/ (world_ANO.geojson)
git clone -q --filter=blob:none --no-checkout https://github.com/aourednik/historical-basemaps "$T/hb"
git -C "$T/hb" checkout -q "$HB" -- geojson
tar -czf "$OUT/hb.tar.gz" -C "$T/hb/geojson" .

# Natural Earth admin-1 10m
curl -fsSL "$RAW/nvkelso/natural-earth-vector/$NE/geojson/ne_10m_admin_1_states_provinces.geojson" | gzip -9 > "$OUT/admin1.geojson.gz"

# Cliopatria
curl -fsSL -o "$OUT/cliopatria.geojson.zip" "$RAW/Seshat-Global-History-Databank/cliopatria/$CLIO/cliopatria.geojson.zip"

# REIGN (líderes 1950–2021)
mkdir -p "$T/reign"
for f in REIGN_2021_8.csv leader_list_8_21.csv; do
  curl -fsSL -o "$T/reign/$f" "$RAW/OEFDataScience/REIGN.github.io/$REIGN/data_sets/$f"
done
tar -czf "$OUT/reign.tar.gz" -C "$T/reign" .

# OpenHistoricalMap (polígonos com datas): não tem versão fixa na origem (baixado por overpass).
# Vem do branch "fontes-ohm" (arquivo ohm-polys.jsonl.gz) quando ele existe; senão fica o do release.
if git ls-remote --exit-code origin fontes-ohm >/dev/null 2>&1; then
  git fetch -q --depth 1 origin fontes-ohm
  git show FETCH_HEAD:ohm-polys.jsonl.gz > "$OUT/ohm-polys.jsonl.gz"
fi

cat > "$OUT/VERSOES.txt" <<V
historical-basemaps $HB
natural-earth-vector $NE
cliopatria $CLIO
REIGN $REIGN
V
rm -rf "$T"
ls -la "$OUT"
