import pickle,collections,sys
from comp import *
from zonas import km2
B=pickle.load(open('bruto.pkl','rb')); N={r['id']:r['n'] for r in O}; T0={}
A={y:atual(y) for y in range(1800,1840)}
def rot(g,y):
    a,u=A[y]; b=g.bounds; x0,x1=int((b[0]+180)/R),min(W,int((b[2]+180)/R)+1); y0,y1=int((90-b[3])/R),min(H,int((90-b[1])/R)+1)
    t=from_origin(-180+x0*R,90-y0*R,R,R); m=rasterize([(g,1)],out_shape=(y1-y0,x1-x0),transform=t,fill=0,dtype='uint8',all_touched=g.area<.5)>0
    s=a[y0:y1,x0:x1]; c=np.bincount(s[m],weights=CELL[y0:y1,x0:x1][m]); 
    if len(c): c[0]=0
    q=c.sum(); return tuple((u[i-1][0],round(100*c[i]/q)) for i in np.argsort(-c)[:4] if c[i]>.04*q and c[i]>400) if q else ()
L=[]
for a,(o,f) in B.items():
    runs=[]
    for y in range(1800,1840):
        d=f[o[y]]; row=tuple(sorted(((N.get(i,'—'),i,round(km2(g)),rot(g,y)) for i,g in d.items()),key=lambda r:-r[2]))
        if runs and runs[-1][2]==row: runs[-1][1]=y
        else: runs.append([y,y,row])
    for y0,y1,row in runs: L.append(f'{a} {y0}-{y1}: '+' || '.join(f'{n} [{k}] {s} ~ '+', '.join(f'{x} {p}%' if p<97 else f'{x}' for x,p in r) for n,k,s,r in row))
open('quadro.txt','w').write('\n'.join(L)); print(len(L),sum(map(len,L)))
