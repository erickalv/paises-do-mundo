import sys,pickle,zlib,numpy as np
from rasterio.features import rasterize; from rasterio.transform import from_bounds
from PIL import Image,ImageDraw,ImageFont
from scipy import ndimage as nd
import json
C=pickle.load(open(sys.argv[2],'rb')); FT=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',11)
if isinstance(C[0],dict): C=[(r['n'],r['y0'],r['y1'],r['g']) for r in C]
C=sorted([r for r in C if not r[0].startswith('(') or 1],key=lambda r:-r[3].area)
NE=[f['geometry'] for f in json.load(open('ne/ne_10m_admin_0_countries.geojson'))['features']]
Q=[]
for a in sys.argv[3:]:
    y,x0,y0,x1,y1=map(float,a.split(',')); W=900; H=int(W*(y1-y0)/((x1-x0)*np.cos(np.radians((y0+y1)/2)))); T=from_bounds(x0,y0,x1,y1,W,H)
    L=[r for r in C if r[1]<=y<=r[2]]; M=rasterize([(r[3],i+1) for i,r in enumerate(L)],(H,W),transform=T,dtype='int32'); terra=rasterize(NE,(H,W),transform=T,dtype='uint8')>0
    pal=np.array([(225,235,245)]+[tuple(110+zlib.crc32((r[0]+c).encode())%140 for c in'abc') for r in L],np.uint8); I=pal[M]; I[terra&(M==0)]=(205,205,205); b=(M!=np.roll(M,1,0))|(M!=np.roll(M,1,1)); I[b]=(60,60,60); im=Image.fromarray(I); d=ImageDraw.Draw(im)
    for i,r in enumerate(L):
        m=M==i+1
        if m.sum()<150: continue
        lab,k=nd.label(m); s=np.bincount(lab.ravel()); s[0]=0; dt=nd.distance_transform_edt(lab==s.argmax()); p=np.unravel_index(dt.argmax(),dt.shape); d.text((p[1]-len(r[0][:30])*3,p[0]-6),r[0][:30],fill='black',font=FT)
    d.text((6,6),str(int(y)),fill='red',font=FT); Q.append(im)
R=[Q[i:i+2] for i in range(0,len(Q),2)]; F=Image.new('RGB',(1800,sum(max(q.height for q in l) for l in R)),'white'); yy=0
for l in R:
    for j,q in enumerate(l): F.paste(q,(j*900,yy))
    yy+=max(q.height for q in l)
F.save(sys.argv[1],quality=88)
