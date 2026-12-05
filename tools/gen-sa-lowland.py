"""Povos nativos da América do Sul fora da área inca, antes de 1400 (writes hist-sa-lowland.mjs).

Antes de 1400 (quando a camada de povos de hist-sa.mjs começa), a terra desses povos voltava à unidade de origem e
aparecia como "Andes (Reino de Cusco e outros povos)" até no Chaco, em Corrientes, no Beni e em Loreto. Os povos com
a maior parte fora do Império Inca de 1530 (hist-shapes/inca-1530.geojson) passam a ir para a chave "SA fora do Inca | X"
(hist-overrides.json), que se chama "Povos indígenas" até 1532. Rodar depois de hist_overlay.py 1900:
python3 gen-sa-lowland.py
"""
import json, os, re
from shapely.geometry import shape
from shapely.ops import unary_union
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = ["Argentina", "Liga Federal", "State of Buenos Aires", "Paraguay", "Peru", "Ecuador", "Bolivia"]
inca = shape(json.load(open(os.path.join(HERE, "hist-shapes/inca-1530.geojson")))["geometry"])
src = {k: s for k, s in re.findall(r'\["(SA [^"]+)", "([^"]+)"', open(os.path.join(HERE, "hist-sa.mjs")).read())}
fr = json.load(open("data/android/frag_1900.geojson"))
keys = [re.sub(r"#[^#]*$", "", k) for k in fr["keys"]]
area, inside = {}, {}
for f in fr["features"]:
    k = keys[f["properties"]["u"]]
    if k in src and src[k] in BASE:
        g = shape(f["geometry"])
        area[k] = area.get(k, 0) + g.area
        inside[k] = inside.get(k, 0) + g.intersection(inca).area
low = sorted((k, src[k]) for k in area if inside[k] < 0.5 * area[k])
with open(os.path.join(HERE, "hist-sa-lowland.mjs"), "w") as f:
    f.write("// Gerado por gen-sa-lowland.py: povos nativos da Am. do Sul fora da área inca de 1530 (chave, unidade de origem).\n")
    f.write("export const SA_LOWLAND_BASE = " + json.dumps(BASE, ensure_ascii=False) + ";\n")
    f.write("export const SA_LOWLAND = [\n" + "".join(f"  {json.dumps([k, s], ensure_ascii=False)},\n" for k, s in low) + "];\n")
print(len(low), "povos fora da área inca de", len(area))
