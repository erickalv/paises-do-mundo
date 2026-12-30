"""Leitor do mapa da História igual ao app (Shapes2.kt e Data.kt): unidades de cada ano, com nome, dono, lugar e tamanho."""
import json,numpy as np
from collections import defaultdict
import os
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../android/app/src/main/assets/')
b=open(P+'hist2.bin','rb').read(); J=json.load(open(P+'hist2.json')); U=J['u']; INI,FIM=J['trechos'][-1]
H=np.frombuffer(b,'<u4',11,4); G,O=int(H[0]),int(np.int32(H[1])); np_,nv,ni,nk,nf,nr,nl,nq,na=map(int,H[2:]); o=48
def u8(n):
    global o; a=np.frombuffer(b,np.uint8,n,o); o+=n; return a
def u16(n): a=u8(n).astype(np.int64); return a|(u8(n).astype(np.int64)<<8)
def u32(n): a=u16(n); return a|(u16(n)<<16)
i16=lambda n:u16(n).astype(np.uint16).astype(np.int16).astype(np.int64)
col,row,cv,ct=i16(np_),i16(np_),u16(np_),u16(np_); x=np.cumsum(u8(nv))&255; y=np.cumsum(u8(nv))&255; T=u16(ni); K=[]
for _ in range(nk): n=int(u16(1)[0]); K.append(bytes(u8(n)).decode())
KC=[k.partition('#')[2] for k in K]; K=[k.partition('#')[0] for k in K]   # "ficha#grupo": a parte de dentro de um território cortado (corta.py)
y0,y1=i16(nf),i16(nf); u8(nf*4); key=u16(nf); sq=u16(nf); z=u32(nr); R=np.cumsum(np.where(z&1,-((z+1)>>1),z>>1))
F=np.concatenate([[0],np.cumsum(sq)]); V=np.concatenate([[0],np.cumsum(cv)]); I=np.concatenate([[0],np.cumsum(ct*3)]); dono=np.repeat(np.arange(nf),sq)
cel=defaultdict(list)
for c in range(np_): cel[(int(col[c]),int(row[c]))].append(c)
ordem=np.argsort(R,kind='stable'); Rs=R[ordem]; Ds=dono[ordem]
def _u(c): a,b_=np.searchsorted(Rs,[c,c+1]); return Ds[a:b_]
_sob={}
def sob(X,Y):
    k=(X,Y)
    if k in _sob: return _sob[k]
    X*=100;Y*=100; ci=int((X-O)//G); ri=int((Y-O)//G); fs=set()
    for c in cel.get((ci,ri),[]):
        t=T[I[c]:I[c+1]].reshape(-1,3)+V[c]; A,B=x[t].astype(float),y[t].astype(float); u,v=X-(col[c]*G+O),Y-(row[c]*G+O)
        s=np.array([(A[:,(i+1)%3]-A[:,i])*(v-B[:,i])-(B[:,(i+1)%3]-B[:,i])*(u-A[:,i]) for i in range(3)])
        if ((((s>=0).all(0))|((s<=0).all(0)))&(s.sum(0)!=0)).any(): fs.update(_u(c).tolist())
    _sob[k]=sorted(fs); return _sob[k]
def em(L,a): return next((v for p,q,v in L if p<=a<=q),None)
def carta(k,a):
    u=U[k]; p=next((q for q in u['p'] if q[0]<=a<=q[1]),None); n=em(u['n'],a)
    return None if not p or n is None else dict(k=k,n=n,o=em(u.get('o',[]),a),t=em(u.get('t',[]),a),lon=p[2]/100,lat=p[3]/100,sr=p[4])
def quem(X,Y,a):
    for f in reversed(sob(X,Y)):
        if y0[f]<=a<=y1[f]:
            c=carta(K[key[f]],a)
            if c: return c
HJ=json.load(open(P+'history.json')); UT=HJ['U']; eras=[]; cur={}
for e in HJ['eras']:
    s=e['s']
    if 'g' in e: g=list(e['g'])
    else:
        g=list(cur[s]); d=e['gd']
        for i in range(0,len(d)-1,2): g[d[i]]=d[i+1]
    cur[s]=g; eras.append((e['y0'],e['y1'],s,g if e['y1']>=-1600 else None))
MOD=HJ['modernFrom']; L=json.load(open(P+'leaders.json'))
def velhas(a):
    if a>=MOD:
        return [dict(k=h[0],n=h[1],o=h[7] if len(h)>7 else None,t=None,lon=0,lat=0,sr=0) for h in HJ['units'] if h[3]<=a<=h[4] and h[1]]
    g=next(e[3] for e in eras if e[0]<=a<=e[1])
    return [dict(k='u%d'%r,n=UT[r][0],o=UT[r][5] if len(UT[r])>5 else None,t=None,lon=UT[r][2],lat=UT[r][3],sr=UT[r][4]) for r in dict.fromkeys(g) if UT[r][0]]
def unidades(a):
    novas={}
    if INI<=a<=FIM:
        for k in U:
            c=carta(k,a)
            if c and (c['n'] not in novas or c['sr']>novas[c['n']]['sr']): novas[c['n']]=c
    out=dict(novas)
    for u in velhas(a):
        if a<MOD and INI<=a and quem(u['lon'],u['lat'],a): 
            m=next((p for p in J['v'].get(u['n'],[]) if p[0]<=a<=p[1]),None)
            if not m: continue
            u=dict(u,lon=m[2]/100,lat=m[3]/100,sr=m[4])
        if u['n'] not in out or u['sr']>out[u['n']]['sr']: out[u['n']]=u
    for u in out.values():
        if not u['t']: u['t']=em(L['t'].get(u['n'],[]),a)
    return list(out.values())
