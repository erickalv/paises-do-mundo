"""Conferência rápida em PIL: python3 folhas.py saida.png ano@lon0,lat0,lon1,lat1 ... (cores só separam vizinhos)"""
import sys,pickle
from zonas import *
from PIL import Image,ImageDraw
from shapely.geometry import box
F,E=pickle.load(open('bloco.pkl','rb')); NE=paises()
def mapa(y,b,w):
    x0,y0,x1,y1=b; k=np.cos(np.radians((y0+y1)/2)); s=w/((x1-x0)*k); im=Image.new('RGB',(w,int((y1-y0)*s)),'#cfe3f0'); d=ImageDraw.Draw(im,'RGBA'); B=box(*b)
    def des(g,c,o):
        for p in getattr(g,'geoms',[g]):
            if p.geom_type=='Polygon': d.polygon([((x-x0)*k*s,(y1-yy)*s) for x,yy in p.exterior.coords],fill=c,outline=o)
    for n,g in NE.items():
        if g.intersects(B): des(g.intersection(B).simplify(.01),'#eee8d5','#888')
    C=['#e6194Bb0','#3cb44bb0','#4363d8b0','#f58231b0','#911eb4b0','#46a0f0b0']; i=0; t=[]
    for q in sorted((q for q in F if q['y0']<=y<=q['y1'] and q['g'].intersects(B)),key=lambda q:-q['g'].area):
        des(q['g'].intersection(B),C[i%6],'#000'); r=q['g'].intersection(B).representative_point(); t.append(((r.x-x0)*k*s,(y1-r.y)*s,q['e'][2:])); i+=1
    for x,yy,n in t: d.text((x-15,yy-5),n,fill='#000')
    d.text((5,5),str(y),fill='#000'); return im
L=[(int(a.split('@')[0]),tuple(map(float,a.split('@')[1].split(',')))) for a in sys.argv[2:]]; w=500; c=3; I=[mapa(y,b,w) for y,b in L]; R=[I[i:i+c] for i in range(0,len(I),c)]; H=[max(i.height for i in r) for r in R]; o=Image.new('RGB',(w*c,sum(H)),'#fff'); y=0
for r,h in zip(R,H):
    for j,i in enumerate(r): o.paste(i,(j*w,y))
    y+=h
o.save(sys.argv[1]); print(o.size)
