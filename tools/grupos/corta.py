"""Traça, em hist2.bin, o limite dentro dos territórios que tinham só uma parte num império ("/" em regras.txt): a Monarquia de
Habsburgo com a Hungria, a Prússia com a Prússia Oriental, o Estado Borgonhês entre a França e o Sacro Império, a Holsácia com o Schleswig.
Cada parte de dentro vira uma forma própria, logo acima da do território, com a chave "ficha#grupo": o app lê a ficha do território e
sabe de que grupo é aquele chão. Rodar de novo depois de cada publicação de hist2.bin: refaz os cortes do zero.
Uso: python3 tools/grupos/corta.py [--sem]   (--sem: só tira os cortes)"""
import collections,math,os,sys,numpy as np,shapely,mapbox_earcut
from shapely.geometry import Polygon,box
from shapely.ops import unary_union,linemerge
AQUI=os.path.dirname(os.path.abspath(__file__)); ARQ=os.path.join(AQUI,'../../android/app/src/main/assets/hist2.bin')
sys.path.insert(0,os.path.join(AQUI,'../formato2'))
# de que chão é cada parte: (grupo, começo do nome do território, anos do mapa em que o chão era do grupo)
CHAO=[('sacro',('Monarquia de Habsburgo','Império Austríaco'),(1525,1560)),
      ('sacro',('Brandemburgo-Prússia','Reino da Prússia'),(1600,)),
      ('sacro',('Schleswig e Holstein','Ducado de Holstein-Gottorp'),(1374,)),
      ('sacro',('Estado Borgonhês','Países Baixos','Borgonha, Artois','Artois e Franco'),(1328,)),
      ('franca',('Estado Borgonhês','Países Baixos','Borgonha, Artois','Artois e Franco'),(1328,))]
CORTE=3     # tipo da linha posta aqui: o app desenha como firme (1)
FINO=4      # centésimos de grau: tira mais fina que isso é sobra de traçado, não território
class Mapa:
    """hist2.bin aberto em listas, como em pack-linhas.mjs"""
    def __init__(s,arq):
        s._p={}; b=open(arq,'rb').read(); assert b[:4]==b'PDM4'; o=4
        def u8(n):
            nonlocal o; a=np.frombuffer(b,np.uint8,int(n),int(o)).astype(np.int64); o+=n; return a
        def u16(n): a=u8(n); return a|(u8(n)<<8)
        def u32(n): a=u16(n); return a|(u16(n)<<16)
        i16=lambda n:u16(n).astype(np.uint16).astype(np.int16).astype(np.int64)
        s.G,s.O,npc,nv,ni,nk,nf,nr,nl,nq,na=[int.from_bytes(b[4+4*i:8+4*i],'little',signed=True) for i in range(11)]; o=48
        s.col,s.row,cv,ct=i16(npc).tolist(),i16(npc).tolist(),u16(npc),u16(npc)
        x,y,t=np.cumsum(u8(nv))&255,np.cumsum(u8(nv))&255,u16(ni); V=np.r_[0,np.cumsum(cv)]; I=np.r_[0,np.cumsum(ct*3)]
        s.verts=[(x[V[p]:V[p+1]],y[V[p]:V[p+1]]) for p in range(npc)]; s.tris=[t[I[p]:I[p+1]] for p in range(npc)]
        s.chaves=[]
        for _ in range(nk): n=int(u16(1)[0]); s.chaves.append(b[o:o+n].decode()); o+=n
        y0,y1,c=i16(nf),i16(nf),u8(nf); rgb=[u8(nf) for _ in range(3)]; k=u16(nf); q=u16(nf); z=u32(nr); R=np.cumsum(np.where(z&1,-((z+1)>>1),z>>1)); F=np.r_[0,np.cumsum(q)]
        s.formas=[dict(y0=int(y0[f]),y1=int(y1[f]),c=int(c[f]),rgb=[int(v[f]) for v in rgb],k=s.chaves[k[f]],q=R[F[f]:F[f+1]].tolist()) for f in range(nf)]
        lc,ll,lt,ln,la=i16(nl),i16(nl),u8(nl),u16(nl),u8(nl); lx,ly=np.cumsum(u8(nq))&255,np.cumsum(u8(nq))&255; bit=np.unpackbits(np.frombuffer(b,np.uint8,(nq+7)//8,o),bitorder='little')[:nq]; o+=(nq+7)//8
        a0,a1=i16(na),i16(na); P=np.r_[0,np.cumsum(ln)]; A=np.r_[0,np.cumsum(la)]
        s.linhas=[[int(lc[l]),int(ll[l]),int(lt[l]),np.c_[lx[P[l]:P[l+1]],ly[P[l]:P[l+1]],bit[P[l]:P[l+1]]].tolist(),np.c_[a0[A[l]:A[l+1]],a1[A[l]:A[l+1]]].tolist()] for l in range(nl)]
        assert o==len(b)
    def grava(s,arq):
        B=[]; u8=lambda a:B.append((np.asarray(a,np.int64)&255).astype(np.uint8).tobytes())
        def u16(a): a=np.asarray(a,np.int64); u8(a); u8(a>>8)
        def u32(a): a=np.asarray(a,np.int64); u16(a&65535); u16(a>>16)
        dif=lambda a:np.diff(np.asarray(a,np.int64),prepend=0); junta=lambda l:np.concatenate(l) if len(l) else np.zeros(0,np.int64)
        chaves=[]; idx={}
        for f in s.formas:
            if f['k'] not in idx: idx[f['k']]=len(chaves); chaves.append(f['k'])
        X=junta([v[0] for v in s.verts]); Y=junta([v[1] for v in s.verts]); T=junta(s.tris); R=np.array([q for f in s.formas for q in f['q']],np.int64); pts=np.array([p for l in s.linhas for p in l[3]],np.int64); an=np.array([a for l in s.linhas for a in l[4]],np.int64)
        cab=b'PDM4'+b''.join(int(v).to_bytes(4,'little',signed=True) for v in (s.G,s.O,len(s.col),len(X),len(T),len(chaves),len(s.formas),len(R),len(s.linhas),len(pts),len(an)))
        u16(s.col); u16(s.row); u16([len(v[0]) for v in s.verts]); u16([len(t)//3 for t in s.tris]); u8(dif(X)); u8(dif(Y)); u16(T)
        for k in chaves: e=k.encode(); B.append(len(e).to_bytes(2,'little')+e)
        F=s.formas; u16([f['y0'] for f in F]); u16([f['y1'] for f in F]); u8([f['c'] for f in F]); [u8([f['rgb'][i] for f in F]) for i in range(3)]; u16([idx[f['k']] for f in F]); u16([len(f['q']) for f in F]); d=dif(R); u32(np.where(d<0,-d*2-1,d*2))
        L=s.linhas; u16([l[0] for l in L]); u16([l[1] for l in L]); u8([l[2] for l in L]); u16([len(l[3]) for l in L]); u8([len(l[4]) for l in L]); u8(dif(pts[:,0])); u8(dif(pts[:,1])); B.append(np.packbits(pts[:,2].astype(np.uint8),bitorder='little').tobytes()); u16(an[:,0]); u16(an[:,1])
        assert max(len(l[4]) for l in L)<256
        open(arq,'wb').write(cab+b''.join(B)); return len(cab)+sum(map(len,B))
    def sem_cortes(s):
        """o arquivo como saiu de formato2: sem as formas, peças e linhas (tipo CORTE) que este programa pôs"""
        velhas=sum('#' in f['k'] for f in s.formas); s.formas=[f for f in s.formas if '#' not in f['k']]
        n=max(q for f in s.formas for q in f['q'])+1; tira=len(s.col)-n
        for c in('col','row','verts','tris'): setattr(s,c,getattr(s,c)[:n])
        s.linhas=[l for l in s.linhas if l[2]!=CORTE]
        return velhas,tira
    def pol(s,p):
        if p not in s._p:
            x=s.verts[p][0]+s.col[p]*s.G+s.O; y=s.verts[p][1]+s.row[p]*s.G+s.O; t=s.tris[p].reshape(-1,3)
            s._p[p]=unary_union([g for g in shapely.polygons(np.stack([x[t],y[t]],-1).astype(float)) if g.area>0])
        return s._p[p]
def abre(g,r=FINO/2): return g.buffer(-r,join_style=2).buffer(r*1.02,join_style=2)
def partes(g,tipo): return [p for p in shapely.get_parts(shapely.get_parts(g)) if p.geom_type==tipo]

def main():
    import json,mapa
    from linhas import longe
    M=Mapa(ARQ); print('cortes antigos (formas, peças):',M.sem_cortes())
    if '--sem' in sys.argv: print(M.grava(ARQ),'bytes'); return
    GR={g['id']:g for g in json.load(open(os.path.join(AQUI,'../../android/app/src/main/assets/grupos.json'))) if g.get('t')!='vinculo'}
    em=lambda T,a:any(p<=a<=q for p,q in T)
    cel=lambda q:(M.col[q],M.row[q])
    def caixa(c): return box(c[0]*M.G+M.O,c[1]*M.G+M.O,(c[0]+1)*M.G+M.O,(c[1]+1)*M.G+M.O)
    porcel=collections.defaultdict(list)
    for i,f in enumerate(M.formas):
        for q in f['q']: porcel[cel(q)].append((i,q))
    nome=lambda f,a:(mapa.carta(f['k'],a) or {}).get('n') if f['k'] in mapa.U else None
    _ch={}
    def chao(g,anos,c):
        """o chão do grupo na célula c, naqueles anos: o que se vê dos territórios inteiros dele"""
        if (g,anos,c) not in _ch:
            u=[]
            for a in anos:
                acima=None
                for i,q in reversed(porcel[c]):
                    f=M.formas[i]
                    if not f['y0']<=a<=f['y1']: continue
                    n=nome(f,a); 
                    if n is None: continue
                    p=M.pol(q); v=p if acima is None else shapely.difference(p,acima)
                    if em(GR[g]['m'].get(n,[])+GR[g]['p'].get(n,[]),a): u.append(v)
                    acima=p if acima is None else shapely.union(acima,p)
            _ch[g,anos,c]=unary_union(u) if u else Polygon()
        return _ch[g,anos,c]
    _dentro={}
    def dentro(qs,g,anos):
        k=(frozenset(qs),g,anos)
        if k not in _dentro:
            P=unary_union([M.pol(q) for q in qs]).buffer(.01); R=P.intersection(unary_union([chao(g,anos,c) for c in {cel(q) for q in qs}]).buffer(.6).buffer(-.6))
            fora=abre(P.difference(R)); R=abre(P.difference(fora))
            _dentro[k]=unary_union([p for p in partes(R,'Polygon') if p.area>400])
        return _dentro[k]
    novas={}; pecas={}; linhas=collections.defaultdict(set)
    def peca(c,g):
        """triângulos de um polígono da célula, em centésimos de grau"""
        cx,cy=c[0]*M.G+M.O,c[1]*M.G+M.O; g=shapely.set_precision(g,1); ks=[p for p in partes(g,'Polygon') if p.area>=1]
        if not ks: return None
        ch=(c,shapely.normalize(shapely.MultiPolygon(ks)).wkb)
        if ch not in pecas:
            X=[];Y=[];T=[]
            for p in ks:
                an=[np.array(r.coords)[:-1,:2] for r in [p.exterior,*p.interiors]]; v=np.concatenate(an); t=mapbox_earcut.triangulate_float64(v,np.cumsum([len(r) for r in an]).astype(np.uint32)); T+=[int(k)+len(X) for k in t]; X+=(v[:,0]-cx).round().astype(int).tolist(); Y+=(v[:,1]-cy).round().astype(int).tolist()
            assert min(X+Y)>=0 and max(X+Y)<=M.G,(c,min(X+Y),max(X+Y))
            pecas[ch]=len(M.col); M.col.append(c[0]); M.row.append(c[1]); M.verts.append((np.array(X),np.array(Y))); M.tris.append(np.array(T))
        return pecas[ch]
    npeca=len(M.col)
    for i,f in enumerate(list(M.formas)):
        if f['k'] not in mapa.U or not any(nome(f,a) for a in(f['y0'],f['y1'])) and f['y1']-f['y0']<2: continue
        for g,ini,anos in CHAO:
            c=GR[g].get('c',{}); ys=[a for a in range(max(f['y0'],GR_INI),min(f['y1'],1806)+1) if (n:=nome(f,a)) and n.startswith(ini) and em(c.get(n,[]),a)]
            if not ys: continue
            R=dentro(f['q'],g,anos)
            if R.is_empty: continue
            qs=[]; borda=collections.defaultdict(list)
            for c_ in sorted({cel(q) for q in f['q']}):
                meu=[q for q in f['q'] if cel(q)==c_]; r=R.intersection(caixa(c_))
                if r.is_empty: continue
                pc=unary_union([M.pol(q) for q in meu])
                for q in meu:
                    p=M.pol(q); d=p.intersection(r)
                    if d.area<1: continue
                    if p.area-d.area<max(1,.002*p.area): qs.append(q)
                    else:
                        n=peca(c_,d)
                        if n is not None: qs.append(n)
                # o limite novo: a borda de dentro que não é borda do território
                l=unary_union([p.boundary for p in partes(shapely.set_precision(r,1),'Polygon')]).intersection(pc.buffer(-1.2)).intersection(caixa(c_).buffer(-.5))
                borda[c_]=[s for s in partes(linemerge(partes(l,'LineString')) if len(partes(l,'LineString'))>1 else l,'LineString') if s.length>=3]
            if not qs: continue
            for y0,y1 in trechos(ys): novas.setdefault(i,[]).append(dict(f,y0=y0,y1=y1,k=f['k']+'#'+g,q=sorted(set(qs))))
            for c_,ls in borda.items():
                sobre=[(j,q) for j,q in porcel[c_] if j>i and M.formas[j]['y1']>=ys[0] and M.formas[j]['y0']<=ys[-1]]
                for l in ls:
                    toca=[(M.formas[j]['y0'],M.formas[j]['y1'],q) for j,q in sobre if M.pol(q).intersects(l)]
                    for y0,y1 in trechos(ys):
                        m=sorted({y0,y1+1}|{y for a,b,_ in toca for y in(a,b+1) if y0<y<=y1})
                        for a,b in zip(m,m[1:]):
                            v=l
                            for p0,p1,q in toca:
                                if p0<=a<=p1: v=v.difference(M.pol(q))
                            for s in partes(v,'LineString'):
                                pts=[]
                                for x,y in s.coords:
                                    x,y=round(x)-c_[0]*M.G-M.O,round(y)-c_[1]*M.G-M.O
                                    if not pts or pts[-1]!=(x,y): pts.append((min(max(x,0),M.G),min(max(y,0),M.G)))
                                if len(pts)>1 and s.length>=2: linhas[c_,tuple(min(pts,pts[::-1]))].update(range(a,b))
    out=[]
    for i,f in enumerate(M.formas): out.append(f); out+=novas.get(i,[])
    M.formas=out
    for (c,pts),ys in linhas.items(): M.linhas.append([c[0],c[1],CORTE,[[x,y,z] for (x,y),z in zip(pts,longe(list(pts),c[1]))],trechos(ys)])
    M.linhas.sort(key=lambda l:(l[0],l[1]))
    print(sum(map(len,novas.values())),'formas,',len(M.col)-npeca,'peças e',len(linhas),'linhas novas'); print(M.grava(ARQ),'bytes')
GR_INI=1300
def trechos(s):
    out=[]
    for a in sorted(s):
        if out and a==out[-1][1]+1: out[-1][1]=a
        else: out.append([a,a])
    return out
if __name__=='__main__': main()
