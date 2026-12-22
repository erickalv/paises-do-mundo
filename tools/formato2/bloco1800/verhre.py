"""desenha as peças do Sacro Império em um ano: python3 verhre.py 1801 x0 y0 x1 y1 saida.jpg"""
import pickle,sys,hashlib
from PIL import Image,ImageDraw,ImageFont
from shapely.geometry import box
from shapely.ops import unary_union
from shapely import make_valid
from zonas import km2
y=int(sys.argv[1]); bb=[float(v) for v in sys.argv[2:6]]; W=1500; S=W/(bb[2]-bb[0]); K=1.55; H=int((bb[3]-bb[1])*S*K)
L=pickle.load(open('ohmde/hre.pkl','rb')); d=lambda s,f:(s or('9999'if f else'0000')) if len(s or '')>=10 else (s or ('9999' if f else '0000'))[:4]+('-12-31' if f else '-01-01')
L=[r for r in L if d(r['s'],0)<=f'{y}-12-31'<d(r['e'],1) and r['l'] in('2','4') and r['g'].intersects(box(*bb))]
im=Image.new('RGB',(W,H),'white'); dr=ImageDraw.Draw(im); F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',11)
def ps(g): return [p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon'] if g.geom_type!='GeometryCollection' else [q for x in g.geoms for q in ps(x)]
P=lambda c:[((x-bb[0])*S,(bb[3]-v)*S*K) for x,v,*_ in c]
CL=pickle.load(open('clio.pkl','rb'))
for r in sorted(L,key=lambda r:-r['km']):
    c=hashlib.md5(r['n'].encode()).digest(); c=tuple(150+v%95 for v in c[:3])
    if r['n']=='Holy Roman Empire': c=(255,255,255)
    for p in ps(r['g'].intersection(box(*bb).buffer(1))):
        dr.polygon(P(p.exterior.coords),fill=c,outline=(60,60,60))
for r in CL:
    if r[1]<=y<=r[2] and r[3].intersects(box(*bb)) and r[0][0]!='(' and any(k in r[0] for k in('Bavaria','Baden','Saxe','Reuss','Württ','Nassau','Minor','Würz','Hohen')):
        for p in ps(r[3]): dr.line(P(p.exterior.coords),fill=(220,0,0),width=2)
        q=max(ps(r[3].intersection(box(*bb))),key=lambda p:p.area).representative_point(); dr.text(P([(q.x,q.y)])[0],r[0],fill=(220,0,0),font=F)
for r in L:
    if r['km']>250:
        q=max(ps(r['g'].intersection(box(*bb))),key=lambda p:p.area,default=None)
        if q is not None: q=q.representative_point(); dr.text(P([(q.x,q.y)])[0],r['n'].replace('Prince-Bishopric of','PB').replace('Free Imperial City of','FC'),fill=(0,0,0),font=F)
im.save(sys.argv[6],quality=85)
