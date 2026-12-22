"""Conferência visual rápida: python3 desenha.py DADOS.json SAIDA.png ANO [ANO...] — cor por entidade, nome nas maiores, tracejado = linha solta."""
import colorsys, json, sys
from PIL import Image, ImageDraw, ImageFont
import numpy as np
from fontes import *
S=json.load(open(sys.argv[1])); anos=[int(a) for a in sys.argv[3:]]; Z=17; KX=.62
w,h=int((X1-X0)*Z*KX*1.6),int((Y1-Y0)*Z*1.6); f=lambda x,y:((x/100-X0)*Z*KX*1.6,(Y1-y/100)*Z*1.6)
def cor(i): r=colorsys.hls_to_rgb((i*.61803)%1,.62+.1*((i*7)%3-1),.5); return tuple(int(255*x) for x in r)
im=Image.new('RGB',(w*len(anos),h),(205,222,235)); fo=ImageFont.load_default(11)
for q,y in enumerate(anos):
    c=Image.new('RGB',(w,h),(205,222,235)); d=ImageDraw.Draw(c)
    land=Image.fromarray(((unidades()>0)*255).astype('uint8')).resize((w,h)); c.paste((255,255,255),mask=land)
    at=[s for s in S if s['y0']<=y<=s['y1']]
    for s in at:
        m=Image.new('1',(w,h)); dm=ImageDraw.Draw(m); k=cor(IDX[s['e']]); k=k if s['c']==2 else tuple((x+255*1)//2 for x in k)
        for p in s['p']:
            dm.polygon([f(*z) for z in p[0]],fill=1)
            for r in p[1:]: dm.polygon([f(*z) for z in r],fill=0)
        c.paste(k,mask=m)
        for p,kk in zip(s['p'],s['k']):
            for r,ks in zip(p,kk):
                solta=False; ks=set(ks); z=[f(*v) for v in r]; acc=0
                for j in range(len(z)-1):
                    if j in ks: solta=not solta
                    if not solta: d.line([z[j],z[j+1]],fill=(60,60,70))
                    else:
                        L=max(1e-6,((z[j][0]-z[j+1][0])**2+(z[j][1]-z[j+1][1])**2)**.5); n=max(1,int(L/3))
                        for u in range(n):
                            if int((acc+u*L/n)/4)%2==0:
                                a=[z[j][t]+(z[j+1][t]-z[j][t])*u/n for t in(0,1)]; b=[z[j][t]+(z[j+1][t]-z[j][t])*(u+1)/n for t in(0,1)]; d.line([*a,*b],fill=(150,60,60))
                        acc+=L
    for s in at:
        P=max(s['p'],key=lambda p:np.ptp([v[0] for v in p[0]])*np.ptp([v[1] for v in p[0]]))
        if np.ptp([v[0] for v in P[0]])*np.ptp([v[1] for v in P[0]])<22000: continue
        g=__import__('shapely.geometry',fromlist=['Polygon']).Polygon(P[0]).buffer(0).representative_point(); t=TAB.e[s['e']]['pt'][:26]; x,yy=f(g.x,g.y); d.text((x-len(t)*2.6,yy-5),t,fill=(0,0,0),font=fo)
    d.text((6,4),str(y),fill=(0,0,0),font=ImageFont.load_default(28)); im.paste(c,(w*q,0))
im.save(sys.argv[2])
