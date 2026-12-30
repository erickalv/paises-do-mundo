"""Mapa atual do app x OpenHistoricalMap, grade mundial de 0,1 grau, 1919-1945: pares de nome com área -> pares.json"""
import sys,json,pickle,collections,numpy as np
sys.path.insert(0,'/home/user/paises-do-mundo/tools/formato2')
import grid; from rasterio.features import rasterize; from rasterio.transform import from_origin
R=.1; W,H=3600,1800; T=from_origin(-180,90,R,R); CELL=((R*111.32)**2*np.cos(np.radians(90-(np.arange(H)+.5)*R)))[:,None]*np.ones((1,W))
def unid(sy):
    fs=[]
    for u,t in grid.le_fil3(f'{grid.ASSETS}/hist/f{sy}.bin'): fs+=[({'type':'Polygon','coordinates':[[*map(tuple,x),tuple(x[0])]]},u+1) for x in t.tolist()]
    return rasterize(fs,out_shape=(H,W),transform=T,fill=0,dtype='int32')
Us={}
def atual(y):
    e=next(e for e in grid.hist()['eras'] if e['y0']<=y<=e['y1']); sy=grid.hist()['snaps'][e['s']]['y']
    if sy not in Us: Us[sy]=unid(sy)
    l=np.zeros(len(e['m'])+1,np.int32); l[1:]=np.array(e['m'])+1; return l[Us[sy]],e['u']
O=pickle.load(open('ohm.pkl','rb')); O.sort(key=lambda r:-r['km'])
def ohm(y):
    fs=[(r['g'],i+1) for i,r in enumerate(O) if r['y0']<=y<=r['y1']]; return rasterize(fs,out_shape=(H,W),transform=T,fill=0,dtype='int32')
if __name__=='__main__':
    out={}
    for y in range(1840,1870):
        a,u=atual(y); o=ohm(y); terra=a>0; k=a[terra].astype(np.int64)*1000+o[terra]; v,i=np.unique(k,return_inverse=True); ar=np.bincount(i,CELL[terra]); P=[(u[x//1000-1][0],u[x//1000-1][5],int(x%1000)and O[x%1000-1]['id'],int(x%1000)and O[x%1000-1]['n'],round(s)) for x,s in zip(v.tolist(),ar)]
        out[y]=sorted(P,key=lambda p:-p[4]); print(y,'terra',round(ar.sum()/1e6,1),'sem OHM',round(sum(p[4] for p in P if not p[2])/1e6,2),flush=True)
    json.dump(out,open('pares.json','w'),ensure_ascii=False)
