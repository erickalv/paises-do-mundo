"""Baixa as fronteiras admin_level=2 do OpenHistoricalMap (overpass) em lotes e guarda polígonos simplificados."""
import json, subprocess, os, sys, time
from shapely.geometry import LineString, mapping
from shapely.ops import polygonize, unary_union
IDS = open("/home/user/ext/ohm/ids.txt").read().split()
OUT = "/home/user/ext/ohm/polys.jsonl"
done = set()
if os.path.exists(OUT):
    for l in open(OUT): done.add(str(json.loads(l)["id"]))
todo = [i for i in IDS if i not in done]
B = 40
for k in range(0, len(todo), B):
    ids = ",".join(todo[k:k + B])
    for tries in range(3):
        r = subprocess.run(["curl", "-s", "-m", "280", "https://overpass-api.openhistoricalmap.org/api/interpreter", "--data-urlencode",
                            f"data=[out:json][timeout:250];relation(id:{ids});out geom;", "-o", "/tmp/ohm_batch.json"])
        try:
            d = json.load(open("/tmp/ohm_batch.json")); break
        except Exception:
            time.sleep(20); d = None
    if d is None:
        print("fail", k, flush=True); continue
    with open(OUT, "a") as f:
        for e in d["elements"]:
            lines = [LineString([(p["lon"], p["lat"]) for p in m["geometry"]]) for m in e.get("members", []) if m.get("type") == "way" and m.get("geometry") and len(m["geometry"]) > 1 and m.get("role") in ("outer", "", "inner")]
            outer = [LineString([(p["lon"], p["lat"]) for p in m["geometry"]]) for m in e.get("members", []) if m.get("type") == "way" and m.get("geometry") and len(m["geometry"]) > 1 and m.get("role") in ("outer", "")]
            inner = [LineString([(p["lon"], p["lat"]) for p in m["geometry"]]) for m in e.get("members", []) if m.get("type") == "way" and m.get("geometry") and len(m["geometry"]) > 1 and m.get("role") == "inner"]
            try:
                po = unary_union(list(polygonize(unary_union(outer))))
                if inner:
                    pi = unary_union(list(polygonize(unary_union(inner))))
                    po = po.difference(pi)
                po = po.simplify(0.01)
            except Exception as ex:
                continue
            if po.is_empty: continue
            t = e.get("tags", {})
            f.write(json.dumps({"id": e["id"], "name": t.get("name"), "name_en": t.get("name:en"), "s": t.get("start_date"), "e": t.get("end_date"), "wd": t.get("wikidata"), "g": mapping(po)}) + "\n")
    print(k + B, "/", len(todo), flush=True)
