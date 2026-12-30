"""python3 -I toca.py APP.apk|PASTA lon,lat,ano…: o governo que o app publicado mostra no ponto, lido do hist2.bin e do hist2.json de dentro do APK, com a mesma conta do app (Shapes2.kt); (mapa de base) = o formato novo não tem forma ali"""
import sys,json,zipfile,numpy as np
p=sys.argv[1]
le=(lambda n:zipfile.ZipFile(p).read('assets/'+n)) if p.endswith('.apk') else (lambda n:open(p+'/'+n,'rb').read())
b=le('hist2.bin'); J=json.loads(le('hist2.json')); U=J['u']; ini=J['trechos'][-1][0]
assert b[:4]==b'PDM4'; H=np.frombuffer(b,'<u4',11,4); G,O=int(H[0]),int(np.int32(H[1])); np_,nv,ni,nk,nf,nr,nl,nq,na=map(int,H[2:]); o=48
def u8(n):
    global o; a=np.frombuffer(b,np.uint8,n,o); o+=n; return a
def u16(n): a=u8(n).astype(np.int64); return a|(u8(n).astype(np.int64)<<8)
def u32(n): a=u16(n); return a|(u16(n)<<16)
i16=lambda n:u16(n).astype(np.uint16).astype(np.int16).astype(np.int64)
col,row,cv,ct=i16(np_),i16(np_),u16(np_),u16(np_); x=np.cumsum(u8(nv))&255; y=np.cumsum(u8(nv))&255; T=u16(ni); K=[]
for _ in range(nk): n=int(u16(1)[0]); K.append(bytes(u8(n)).decode().partition('#')[0])   # "ficha#grupo": ver tools/grupos/corta.py
y0,y1=i16(nf),i16(nf); u8(nf*4); key=u16(nf); sq=u16(nf); z=u32(nr); R=np.cumsum(np.where(z&1,-((z+1)>>1),z>>1))
F=np.concatenate([[0],np.cumsum(sq)]); V=np.concatenate([[0],np.cumsum(cv)]); I=np.concatenate([[0],np.cumsum(ct*3)]); dono=np.repeat(np.arange(nf),sq)
print('publicado de',ini,'a',J['trechos'][-1][1])
for q in sys.argv[2:]:
    X,Y,a=q.split(','); X=float(X)*100; Y=float(Y)*100; a=int(a); ok=set()
    for c in np.nonzero((col*G+O<=X)&(X<=col*G+O+G)&(row*G+O<=Y)&(Y<=row*G+O+G))[0]:
        t=T[I[c]:I[c+1]].reshape(-1,3)+V[c]; A,B=x[t].astype(float),y[t].astype(float); u,v=X-(col[c]*G+O),Y-(row[c]*G+O)
        s=[(A[:,(i+1)%3]-A[:,i])*(v-B[:,i])-(B[:,(i+1)%3]-B[:,i])*(u-A[:,i]) for i in range(3)]; s=np.array(s)
        if ((((s>=0).all(0))|((s<=0).all(0)))&(s.sum(0)!=0)).any(): ok.add(int(c))
    f=[int(i) for i in set(dono[np.isin(R,list(ok))].tolist()) if y0[i]<=a<=y1[i]]
    if a<ini or not f: print(q,'(mapa de base)'); continue
    k=K[key[max(f)]]; print(q,next((n for p_,r_,n in U[k]['n'] if p_<=a<=r_),'(sem nome) '+k))
