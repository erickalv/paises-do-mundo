import sys, json, numpy as np
from raster import *
y = int(sys.argv[1])
o, names, land = ours(y); e = era_of(y); sy = hist()["snaps"][e["s"]]["y"]; S, keys = snapr(sy)
srcs = {"clio": clio(y), "ohm": ohm(y)}
try: srcs["hb"] = hb(y)
except Exception: pass
for a in sys.argv[2:]:
    lon, lat = map(float, a.split(",")); r, c = int((90 - lat) / RES), int((lon + 180) / RES)
    out = [f"{lon},{lat}", names[o[r, c] - 1] if o[r, c] else "-", keys[S[r, c] - 1] if S[r, c] else "-"]
    for k, (A, kk) in srcs.items(): out.append(f"{k}:{kk[A[r, c] - 1] if A[r, c] else '-'}")
    print(" | ".join(out))
