"""As peças somadas dão a mesma área que as formas, e o arquivo está inteiro? python3 confere_pecas.py FORMAS.json hist2.bin (lê o .bin, como o app)"""
import json,sys,struct,numpy as np
import os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from lejson import itens
S=itens(sys.argv[1]); b=open(sys.argv[2],'rb').read(); assert b[:4]==b'PDM4'; G,O,np_,nv,ni,nk,nf,nr,nl,nq,na=struct.unpack_from('<11I',b,4); o=48
def u8(n):
    global o; a=np.frombuffer(b,np.uint8,n,o); o+=n; return a
def u16(n): a=u8(n).astype(np.int64); return a|(u8(n).astype(np.int64)<<8)
def u32(n): a=u16(n); return a|(u16(n)<<16)
i16=lambda n:u16(n).astype(np.uint16).astype(np.int16).astype(np.int64)
col,lin,cv,ct=i16(np_),i16(np_),u16(np_),u16(np_); x=np.cumsum(u8(nv))&255; y=np.cumsum(u8(nv))&255; T=u16(ni)
for _ in range(nk): n=int(u16(1)[0]); u8(n)
y0,y1=i16(nf),i16(nf); u8(nf*4); u16(nf); sq=u16(nf); z=u32(nr); R=np.cumsum(np.where(z&1,-((z+1)>>1),z>>1))
u16(nl); u16(nl); assert set(u8(nl).tolist())<={1,2}; pl=u16(nl); al=u8(nl); u8(nq*2+(nq+7)//8); a0,a1=i16(na),i16(na); assert o==len(b),(o,len(b)); assert pl.sum()==nq and pl.min()>1 and al.sum()==na and (a0<=a1).all()
fv=np.repeat(np.concatenate([[0],np.cumsum(cv)])[:-1],ct*3); t=(T+fv).reshape(-1,3); X,Y=x[t].astype(float),y[t].astype(float)
ar=abs((X[:,1]-X[:,0])*(Y[:,2]-Y[:,0])-(X[:,2]-X[:,0])*(Y[:,1]-Y[:,0]))/2; pa=np.bincount(np.repeat(np.arange(np_),ct),ar,np_); f=0; pior=[]
for i,s in enumerate(S):
    q=R[f:f+sq[i]]; f+=sq[i]; assert (s['y0'],s['y1'])==(y0[i],y1[i])
    a=0
    for p in s['p']:
        for n,r in enumerate(p):
            r=np.array(r,float); c=abs(np.dot(r[:-1,0],r[1:,1])-np.dot(r[1:,0],r[:-1,1]))/2; a+=-c if n else c
    d=abs(pa[q].sum()-a); pior.append((d/a,round(d),s['e'],s['y0']))
print('maior diferença relativa de área',sorted(pior,reverse=True)[:6]); print('total',sum(p[1] for p in pior))
