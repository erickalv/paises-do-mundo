"""Folha de conferência do resultado: formas gravadas sobre o mapa atual do app, uma cor por nome.
python3 vista71.py saida.jpg ano,x0,y0,x1,y1 ..."""
import sys,json,pickle,zlib,numpy as np,comp,grid
from rasterio.features import rasterize; from rasterio.transform import from_bounds
from scipy import ndimage as nd
from PIL import Image,ImageDraw,ImageFont
S=[s for s in json.load(open('b71-formas.json')) if s['y0']<=max(int(a.split(',')[0]) for a in sys.argv[2:])]; E=pickle.load(open('bloco.pkl','rb'))[1]
FT=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',11); NEG=None
NE=[f['geometry'] for f in json.load(open('ne/ne_10m_admin_0_countries.geojson'))['features']]
cor=lambda n:tuple(110+(zlib.crc32((n+c).encode())%140) for c in'abc')
tri={}
def quadro(y,x0,y0,x1,y1,W=900):
    k=np.cos(np.radians((y0+y1)/2)); H=int(W*(y1-y0)/((x1-x0)*k)); T=from_bounds(x0,y0,x1,y1,W,H)
    e=next(e for e in grid.hist()['eras'] if e['y0']<=y<=e['y1']); sy=grid.hist()['snaps'][e['s']]['y']
    if sy not in tri: tri[sy]=[(u,t) for u,t in grid.le_fil3(f'{grid.ASSETS}/hist/f{sy}.bin')]
    fs=[({'type':'Polygon','coordinates':[[*map(tuple,x),tuple(x[0])]]},u+1) for u,t in tri[sy] for x in t.tolist() if max(p[0] for p in x)>x0 and min(p[0] for p in x)<x1 and max(p[1] for p in x)>y0 and min(p[1] for p in x)<y1]
    A=rasterize(fs,(H,W),transform=T,fill=0,dtype='int32') if fs else np.zeros((H,W),int); m=e['m']; nomes=['']; ix={}
    def ident(n): return ix.setdefault(n,len(ix)+1)
    l=np.zeros(len(m)+1,np.int32)
    for i,u in enumerate(m): l[i+1]=ident('*'+str(e['u'][u-0][0])) if u>=0 and u<len(e['u']) else 0
    M=l[A]; at=[s for s in S if s['y0']<=y<=s['y1']]
    g=[({'type':'Polygon','coordinates':[[(a/100,b/100) for a,b in r] for r in p]},ident(next(n for a,b,n in E[s['e']]['nomes'] if a<=y<=b))) for s in at for p in s['p'] if max(q[0] for q in p[0])/100>x0 and min(q[0] for q in p[0])/100<x1 and max(q[1] for q in p[0])/100>y0 and min(q[1] for q in p[0])/100<y1]
    if g: N=rasterize(g,(H,W),transform=T,fill=0,dtype='int32'); M=np.where(N>0,N,M)
    terra=rasterize(NE,(H,W),transform=T,fill=0,dtype='uint8')>0; M=np.where(terra,M,0)
    pal=np.zeros((len(ix)+1,3),np.uint8); pal[0]=(225,235,245)
    for n,i in ix.items(): pal[i]=cor(n.lstrip('*'))
    I=pal[M]; I[terra&(M==0)]=(255,0,255); b=(M!=np.roll(M,1,0))|(M!=np.roll(M,1,1)); I[b]=(60,60,60); im=Image.fromarray(I); d=ImageDraw.Draw(im)
    for n,i in ix.items():
        lab,k2=nd.label(M==i)
        if not k2: continue
        s=np.bincount(lab.ravel()); s[0]=0
        if s.max()<350: continue
        dt=nd.distance_transform_edt(lab==s.argmax()); r,c=np.unravel_index(dt.argmax(),dt.shape); t=n[:34]; d.text((c-len(t)*3,r-6),t,fill='black',font=FT)
    d.text((6,6),str(y),fill='red',font=FT); return im
if __name__=='__main__':
    Q=[]
    for a in sys.argv[2:]:
        y,*b=a.split(','); Q.append(quadro(int(y),*map(float,b)))
    W=1800; linhas=[Q[i:i+2] for i in range(0,len(Q),2)]; H=sum(max(q.height for q in l) for l in linhas); F=Image.new('RGB',(W,H),'white'); yy=0
    for l in linhas:
        for j,q in enumerate(l): F.paste(q,(j*900,yy))
        yy+=max(q.height for q in l)
    F.save(sys.argv[1],quality=88)
