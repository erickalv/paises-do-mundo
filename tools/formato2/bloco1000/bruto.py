import pickle,time,sys,collections
from multiprocessing import Pool
from mundo import *
from zonas import km2
NE=carrega_ne(); O=pickle.load(open('ohm.pkl','rb')); O.sort(key=lambda r:r['km']); O={r['id']:r for r in O}
def pais(k):
    a,C=NE[k]; I=[r for r in O.values() if r['g'].intersects(C)]; from shapely.prepared import prep
    env=box(*C.bounds).buffer(.1); G={r['id']:pol(make_valid(r['g'].intersection(env))) for r in I}; feito={}; out={}
    for y in range(1000,1100):
        ch=tuple(r['id'] for r in I if r['y0']<=y<=r['y1'])
        if ch not in feito: feito[ch]=divide(C,[(i,G[i]) for i in ch])
        out[y]=ch
    return a,out,feito
if __name__=='__main__':
    t=time.time(); ordem=sorted(range(len(NE)),key=lambda k:-len(NE[k][1].wkb))
    with Pool(2) as p:
        R_={}
        for a,o,f in p.imap_unordered(pais,ordem): R_[a]=(o,f); print(a,len(f),round(time.time()-t),flush=True) if time.time()-t>60 else 0
    pickle.dump(R_,open('bruto.pkl','wb')); print('ok',round(time.time()-t))
