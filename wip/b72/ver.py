"""mapa de uma divisão guardada: python3 ver.py al.pkl ano,x0,y0,x1,y1 saida.jpg [largura] (nomes nas peças > min km²)"""
import pickle,sys,hashlib
from PIL import Image,ImageDraw,ImageFont
from shapely.geometry import box
from zonas import km2
D=pickle.load(open(sys.argv[1],'rb')); D=D.get('D',D); a=sys.argv[2].split(','); y=int(a[0]); bb=[float(v) for v in a[1:5]]; W=int((sys.argv+['']*2)[4] or 1400); S=W/(bb[2]-bb[0]); import math; K=1/math.cos(math.radians((bb[1]+bb[3])/2)); H=int((bb[3]-bb[1])*S*K)
im=Image.new('RGB',(W,H),(205,222,235)); dr=ImageDraw.Draw(im); F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',11); P=lambda c:[((x-bb[0])*S,(bb[3]-v)*S*K) for x,v,*_ in c]
ps=lambda g:[p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon']; V=D[y]; L=[(n,g) for l in (V.values() if isinstance(V,dict) else [V]) for n,g,*_ in l]+[(z[0],z[3]) for z in D.get('Z',[]) if z[1]<=y<=z[2]]
B=box(*bb); T=[]
for n,g in L:
    if not g.intersects(B): continue
    c=hashlib.md5((n or '-').encode()).digest(); c=tuple(140+v%105 for v in c[:3])
    for p in ps(g):
        if p.intersects(B):
            dr.polygon(P(p.exterior.coords),fill=c if n else (240,240,240),outline=(70,70,70))
            for r in p.interiors: dr.line(P(r.coords),fill=(70,70,70))
    q=[p for p in ps(g.intersection(B))]
    if q and n: q=max(q,key=lambda p:p.area); T.append((q.area,q.representative_point(),n))
lim=(bb[2]-bb[0])**2/6000
for ar,q,n in T:
    if ar>lim: x,v=P([(q.x,q.y)])[0]; t=n if len(n)<30 else n[:28]+'…'; w=dr.textlength(t,font=F); dr.text((x-w/2,v-6),t,fill=(0,0,0),font=F)
im.save(sys.argv[3],quality=85)
