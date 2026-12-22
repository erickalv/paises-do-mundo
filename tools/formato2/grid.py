"""Grade de 0,05° da janela do piloto (Europa) para comparar as fontes célula a célula.
O mapa atual sai do MESMO arquivo que o app lê (assets/hist/f1900.bin, FIL3): os frag_*.geojson de um build local podem
ter outra numeração de unidades e trocar os nomes de lugar."""
import json, os, struct, sys, numpy as np
RAIZ=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0,os.path.join(RAIZ,'tools'))
from histjson import load_history
from rasterio.features import rasterize
from rasterio.transform import from_origin
from shapely.geometry import box
X0,Y0,X1,Y1=-12,34,45,72; R=0.05
W,H=round((X1-X0)/R),round((Y1-Y0)/R); T=from_origin(X0,Y1,R,R); JAN=box(X0,Y0,X1,Y1)
LAT=Y1-(np.arange(H)+.5)*R; CELL=((R*111.32)**2*np.cos(np.radians(LAT)))[:,None]*np.ones((1,W))  # km² por célula
ASSETS=os.path.join(RAIZ,'android/app/src/main/assets')
def mask(g):
    if g.is_empty: return np.zeros((H,W),bool)
    return rasterize([(g,1)],out_shape=(H,W),transform=T,fill=0,dtype='uint8').astype(bool)
def le_fil3(arq):
    """-> [(unidade, triângulos Nx3x2 em graus)]"""
    b=open(arq,'rb').read(); assert b[:4]==b'FIL3',b[:4]
    nv,ni,nc=struct.unpack_from('<3I',b,4); o=16
    tab=np.frombuffer(b,'<u4',nc*4,o).reshape(nc,4); o+=nc*16
    def planos(n,o): 
        a=np.frombuffer(b,'u1',2*n,o); return a[:n].astype(np.uint32)|(a[n:].astype(np.uint32)<<8)
    dif=lambda o: (np.cumsum(planos(nv,o),dtype=np.uint64)&0xffff).astype(np.uint16).astype(np.int16)
    lon=dif(o)/100; lat=dif(o+2*nv)/100; cod=planos(ni,o+4*nv).astype(np.int64)
    out=[]
    for u,vb,ib,n in tab.tolist():
        hw=-1; idx=np.empty(n,np.int64)
        for k,c in enumerate(cod[ib:ib+n].tolist()):
            v=(hw+1-c)&0xffff; idx[k]=v  # um vértice pode ser pulado: a conta dá a volta em 16 bits
            if v>hw: hw=v
        idx+=vb; out.append((u,np.stack([lon[idx],lat[idx]],1).reshape(-1,3,2)))
    return out
_h=None
def hist():
    global _h
    if _h is None: _h=load_history(os.path.join(ASSETS,'history.json'))
    return _h
_u=None
def unidades():
    """unidade+1 de 1900 em cada célula (0 = mar)"""
    global _u
    if _u is None:
        fs=[]
        for u,t in le_fil3(os.path.join(ASSETS,'hist/f1900.bin')):
            m=((t[:,:,0].max(1)>X0)&(t[:,:,0].min(1)<X1)&(t[:,:,1].max(1)>Y0)&(t[:,:,1].min(1)<Y1))
            fs+=[({'type':'Polygon','coordinates':[[*map(tuple,x),tuple(x[0])]]},u+1) for x in t[m].tolist()]
        _u=rasterize(fs,out_shape=(H,W),transform=T,fill=0,dtype='int32')
    return _u
def atual(ano):
    """(índice de nome+1 por célula, nomes) do mapa atual no ano"""
    e=next(e for e in hist()['eras'] if e['y0']<=ano<=e['y1']); lut=np.zeros(len(e['m'])+1,np.int32); lut[1:]=np.array(e['m'])+1
    return lut[unidades()],[u[0] for u in e['u']]
