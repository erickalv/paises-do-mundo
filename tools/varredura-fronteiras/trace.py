import sys; from raster import *
from shapely.geometry import Point
lon,lat=map(float,sys.argv[1].split(",")); y0,y1=map(int,sys.argv[2].split("-"))
P=Point(lon,lat); prev=None
for y in range(y0,y1+1):
    e=era_of(y); sy=hist()["snaps"][e["s"]]["y"]; fr=frag(sy)
    hits=[f["properties"] for f in fr["features"] if shape(f["geometry"]).contains(P)]
    out=[(fr["keys"][h["u"]], e["u"][e["m"][h["u"]]][0]) for h in hits]
    if out!=prev: print(y, out); prev=out
