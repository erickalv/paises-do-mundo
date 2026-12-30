"""python3 mapa31.py arquivo.pkl saida.jpg ano,x0,y0,x1,y1 ... -> folha de mapas com nomes (conferência)"""
import pickle,sys,math,hashlib,collections
from PIL import Image,ImageDraw,ImageFont
from mundo import partes
from shapely.geometry import box
from shapely.ops import unary_union
D=pickle.load(open(sys.argv[1],'rb')); D=D.get('D',D); Z=D.pop('Z',[]); vs=[tuple(map(float,a.split(','))) for a in sys.argv[3:]]
cor=lambda n:tuple(110+b%130 for b in hashlib.md5(n.encode()).digest()[:3]); F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',11)
W=700; T=[]
for y,x0,y0,x1,y1 in vs:
    y=int(y); k=math.cos(math.radians((y0+y1)/2)); e=W/((x1-x0)*k); H=int((y1-y0)*e); im=Image.new('RGB',(W,H),(200,215,235)); d=ImageDraw.Draw(im); jan=box(x0,y0,x1,y1); P=lambda r:[((a-x0)*k*e,(y1-b)*e) for a,b in r.coords]
    N=collections.defaultdict(list)
    for L in D[y].values():
        for n,g,_ in L:
            if n and g.intersects(jan): N[n].append(g.intersection(jan))
    N={n:unary_union([g.buffer(.002) for g in l]) for n,l in N.items()}; Q=sorted(N.items(),key=lambda t:-t[1].area)+[(n,g.intersection(jan)) for n,a,b,g in Z if a<=y<=b and g.intersects(jan)]
    for n,g in Q:
        for p in partes(g):
            d.polygon(P(p.exterior),fill=cor(n),outline=(40,40,40))
            for r in p.interiors: 
                if len(P(r))>2: d.line(P(r),fill=(40,40,40))
    for n,g in Q:
        if not partes(g): continue
        p=max(partes(g),key=lambda p:p.area)
        if p.area*k*e*e<250: continue
        c=p.representative_point(); a,b=P(c)[0]; t=n.split(' (')[0][:26]+(' ('+n.split(' (')[1][:14] if ' (' in n else ''); w=d.textlength(t,font=F); d.text((a-w/2,b-6),t,fill=(0,0,0),font=F)
    d.rectangle((0,0,40,14),fill=(255,255,255)); d.text((3,1),str(y),fill=(200,0,0),font=F); T.append(im)
c=min(len(T),3); R=[T[i:i+c] for i in range(0,len(T),c)]; S=Image.new('RGB',(W*c,sum(max(i.height for i in r)+4 for r in R)),(255,255,255)); yy=0
for r in R:
    for j,i in enumerate(r): S.paste(i,(j*W,yy))
    yy+=max(i.height for i in r)+4
S.save(sys.argv[2],quality=88)
