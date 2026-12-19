"""Rasteriza, para um ano, o nosso mapa (frag do snapshot + era), o historical-basemaps e a Cliopatria numa grade."""
import json, sys, os, numpy as np
sys.path.insert(0, "/home/user/paises-do-mundo/tools")
from histjson import load_history
from rasterio.features import rasterize
from rasterio.transform import from_origin
from shapely.geometry import shape
RES = 0.1
W, H = int(360 / RES), int(180 / RES)
T = from_origin(-180, 90, RES, RES)
WORK = "/home/user/work"
_H = None
_frag = {}
_clio = None
def hist():
    global _H
    if _H is None: _H = load_history(f"{WORK}/out/history.json")
    return _H
def era_of(y):
    h = hist()
    for e in h["eras"]:
        if e["y0"] <= y <= e["y1"]: return e
def frag(sy):
    if sy not in _frag: _frag[sy] = json.load(open(f"{WORK}/data/android/frag_{sy}.geojson"))
    return _frag[sy]
def rast(pairs):
    pairs = [(g, v) for g, v in pairs if v > 0]
    if not pairs: return np.zeros((H, W), np.int32)
    return rasterize(pairs, out_shape=(H, W), transform=T, fill=0, dtype="int32", all_touched=False)
def ours(y):
    e = era_of(y); sy = hist()["snaps"][e["s"]]["y"]; fr = frag(sy)
    names = [u[0] for u in e["u"]]
    vals = []
    for f in fr["features"]:
        k = e["m"][f["properties"]["u"]]
        vals.append((f["geometry"], k + 1 if names[k] else 0))
    land = rasterize([(f["geometry"], 1) for f in fr["features"]], out_shape=(H, W), transform=T, fill=0, dtype="uint8")
    return rast(vals), names, land
def hbfile(y): return f"bc{-y}" if y < 0 else str(y)
def hb(y):
    g = json.load(open(f"/home/user/ext/hb/geojson/world_{hbfile(y)}.geojson"))
    keys, idx, vals = [], {}, []
    for f in g["features"]:
        n = (f["properties"].get("NAME") or "").strip()
        if not f.get("geometry") or not n or n == "?": continue
        if n not in idx: idx[n] = len(keys); keys.append(n)
        vals.append((f["geometry"], idx[n] + 1))
    return rast(vals), keys
def clio(y):
    global _clio
    if _clio is None: _clio = json.load(open("/home/user/ext/cliopatria/cliopatria.geojson"))["features"]
    keys, idx, vals = [], {}, []
    for f in _clio:
        p = f["properties"]
        if not (p["FromYear"] <= y <= p["ToYear"]) or not f.get("geometry"): continue
        if p.get("Type") != "POLITY": continue
        n = p["Name"]
        if n not in idx: idx[n] = len(keys); keys.append(n)
        vals.append((f["geometry"], idx[n] + 1))
    # sorted by area descending so small ones paint over big ones
    vals.sort(key=lambda gv: -shape(gv[0]).area)
    return rast(vals), keys
_snapr = {}
def snapr(sy):
    """raster of snapshot unit index + 1"""
    if sy not in _snapr:
        fr = frag(sy)
        _snapr[sy] = rast([(f["geometry"], f["properties"]["u"] + 1) for f in fr["features"]])
    return _snapr[sy], frag(sy)["keys"]
_ohm = None
def _date(s, end=False):
    if not s: return None
    try:
        neg = s.startswith("-"); p = s.lstrip("-").split("-")
        y = int(p[0]); y = -y if neg else y
        mo = int(p[1]) if len(p) > 1 and p[1] else (12 if end else 1); d = int(p[2]) if len(p) > 2 and p[2] else 1
        return y + (mo - 1) / 12 + (d - 1) / 365
    except Exception: return None
def ohm(y):
    """OHM countries in force on 31 Dec of year y"""
    global _ohm
    if _ohm is None:
        _ohm = [json.loads(l) for l in open("/home/user/ext/ohm/polys.jsonl")]
    t = y + 0.999
    keys, idx, vals = [], {}, []
    for r in _ohm:
        s, e = _date(r["s"]), _date(r["e"])
        if s is None or s > t or (e is not None and e <= t): continue
        n = r.get("name_en") or r.get("name") or str(r["id"])
        if n not in idx: idx[n] = len(keys); keys.append(n)
        vals.append((r["g"], idx[n] + 1))
    vals.sort(key=lambda gv: -shape(gv[0]).area)
    return rast(vals), keys
