"""Fronteiras dos mapas antigos corrigidas pela Cliopatria onde o historical-basemaps erra (writes hist-shapes/antigos/*.geojson).

Uso: python3 gen-ancient-borders.py CLIOPATRIA.geojson HB_GEOJSON_DIR
Cada forma = polígono da Cliopatria (Estado certo, ano do mapa) ∩ polígono do historical-basemaps (Estado errado) ∩ caixa.
As chaves e eventos estão em hist-overrides.json (cut "file") e em hist-ancient.mjs (FIX_OLD, BORDERS).
"""
import json, os, sys
from shapely.geometry import shape, mapping, box
from shapely.ops import unary_union
HERE = os.path.dirname(os.path.abspath(__file__))
# (ano, Estado na Cliopatria, chave errada no historical-basemaps, caixa ou None, nome do arquivo)
FIXES = [
    (-100, "Parthian Empire", "Seleucid Kingdom", None, "partia-bc100"),
    (-1, "Parthian Empire", "Roman Empire", [38, 30, 48, 38], "partia-bc1"),
    (-1, "Kingdom of Osroene", "Roman Empire", None, "osroena-bc1"),
    (100, "Parthian Empire", "Roman Empire", [38, 30, 48, 38], "partia-100"),
    (100, "Kingdom of Osroene", "Roman Empire", None, "osroena-100"),
    (200, "Parthian Empire", "Roman Empire", [38, 30, 48, 38], "partia-200"),
    (200, "Kingdom of Osroene", "Roman Empire", None, "osroena-200"),
    (300, "Roman Empire", "Parthian Empire", [37, 34, 46, 39], "roma-mesopotamia-300"),
    (500, "Northern Wei", "Jin Empire", None, "wei-500"),
    (500, "Visigothic Kingdom", "Franks", [-2, 42, 5, 48], "visigodos-aquitania-500"),
    (500, "Visigothic Kingdom", "Ostrogoths", [4, 42, 8, 45], "visigodos-provenca-500"),
    (500, "Ostrogothic Kingdom", "Vandals", [12, 36, 16, 39], "ostrogodos-sicilia-500"),
    (500, "Eastern Roman Empire", "Sasanian Empire", [38, 36, 43, 39], "bizancio-mesopotamia-500"),
    (600, "Kingdom of the Lombards", "Eastern Roman Empire", [10, 40, 16, 45], "lombardos-600"),
    (600, "Eastern Roman Empire", "Lombard principalities", [7.5, 43.5, 10.5, 44.6], "bizancio-liguria-600"),
    (600, "Visigothic Kingdom", "Eastern Roman Empire", [-10, 35, 0, 44], "visigodos-betica-600"),
    (600, "Eastern Roman Empire", "Sasanian Empire", [38, 37, 46, 42], "bizancio-armenia-600"),
    (700, "Kingdom of the Lombards", "Eastern Roman Empire", [10, 40, 16, 45], "lombardos-700"),
    (700, "Umayyad Caliphate", "Eastern Roman Empire", [38, 37, 46, 42], "omiadas-armenia-700"),
    (800, "Kingdom of the Franks", "Slavonic tribes", [13, 44, 20, 49], "francos-panonia-800"),
    (800, "Nanzhao", "Tibetan Empire", None, "nanzhao-800"),
    (800, "Pala Empire", "Tibetan Empire", None, "pala-800"),
]
def hbfile(y): return f"bc{-y}" if y < 0 else str(y)
if __name__ == "__main__":
    clio = json.load(open(sys.argv[1]))["features"]
    for y, cn, hn, bb, fn in FIXES:
        c = unary_union([shape(f["geometry"]).buffer(0) for f in clio if f["properties"]["Name"] == cn and f["properties"]["FromYear"] <= y <= f["properties"]["ToYear"] and f.get("geometry")])
        h = unary_union([shape(f["geometry"]).buffer(0) for f in json.load(open(os.path.join(sys.argv[2], f"world_{hbfile(y)}.geojson")))["features"] if f.get("geometry") and f["properties"].get("NAME") == hn])
        g = c.intersection(h.buffer(0.05))
        if bb: g = g.intersection(box(*bb))
        g = unary_union([p for p in getattr(g, "geoms", [g]) if p.area > 0.01]).simplify(0.01)
        print(y, fn, round(g.area, 2))
        json.dump({"type": "Feature", "properties": {"year": y, "state": cn, "source": "Cliopatria (Seshat, CC BY 4.0)"}, "geometry": mapping(g)},
                  open(os.path.join(HERE, "hist-shapes", "antigos", fn + ".geojson"), "w"))
