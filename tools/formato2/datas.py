"""Datas: a Cliopatria só muda em 38 dos 301 anos (retratos a cada ~8 anos). Para cada troca A -> B entre dois retratos,
procura o ano em que o mapa atual (conferido à mão) ou o OHM fazem a mesma troca naquele lugar, e divide as formas nesse ano."""
import collections, numpy as np
from fontes import *
from shapely import make_valid
from shapely.ops import unary_union
NASCE={'plantageneta':1154}   # antes disso Henrique é só duque e conde
MIN=3.0   # mil km²: trocas menores acompanham o retrato
def _pol(g):
    g=make_valid(g)
    if g.geom_type in('Polygon','MultiPolygon'): return g
    return unary_union([x for x in getattr(g,'geoms',[]) if x.geom_type in('Polygon','MultiPolygon')])
def data_tudo(S):
    """S: formas corrigidas. Devolve (formas com datas, registro)."""
    terra=np.flatnonzero((unidades()>0).ravel()); km=CELL.ravel()[terra]/1000
    anos=range(1000,1301); src={f:np.stack([camada(f,y).ravel()[terra] for y in anos]) for f in('atual','ohm')}
    S=[dict(s,y0=max(1000,s['y0']),y1=min(1300,s['y1'])) for s in S if s['y1']>=1000 and s['y0']<=1300]
    S.sort(key=lambda s:-s['g'].area)
    cortes=sorted({s['y0'] for s in S}|{s['y1']+1 for s in S if s['y1']<1300})
    topo=lambda y: rasterize([(s['g'],IDX[s['e']]) for s in S if s['y0']<=y<=s['y1']],out_shape=(H,W),transform=T,fill=0,dtype='int16').ravel()[terra]
    camadas={y:topo(y) for y in cortes}
    datas={}; cel={}; reg=[]
    for k,Y in enumerate(cortes):
        if Y==1000: continue
        P=cortes[k-1]; N=cortes[k+1] if k+1<len(cortes) else 1301
        # um corte exato, posto por uma correção com data conhecida, não se mexe
        a,b=camadas[P],camadas[Y]; dif=np.flatnonzero(a!=b)
        if not len(dif): continue
        par=a[dif].astype(np.int64)*1000+b[dif]; M=concordancia(Y)
        for q in np.unique(par):
            A,B=int(q//1000),int(q%1000); c=dif[par==q]; ar=km[c].sum()
            if ar<MIN: continue
            achado={}
            for f,m in src.items():
                j=m[P-1000:N-1000][:,c]                       # anos P..N-1
                ehB=M[B][j] if B else j==0; ehA=M[A][j] if A else j==0
                if A and B and M[A,B]: ehA,ehB=(j==A),(j==B)   # vassalo/suserano: só a troca exata conta
                t=(~ehB[:-1])&ehB[1:] if B else ehA[:-1]&~ehA[1:]
                w=(t*km[c]).sum(1)
                if len(w) and w.max()>=.35*ar: achado[f]=(P+1+int(w.argmax()),round(float(w.max()/ar),2))
            if achado:
                f='atual' if 'atual' in achado else 'ohm'; t=min(N-1,max(achado[f][0],NASCE.get(ORD[B-1],0) if B else 0))
                # A só pode perder o lugar depois de o ter ganhado (troca tardia do retrato anterior nas mesmas células)
                for (y,_,Z),u in list(datas.items()):
                    if y==P and Z==A and u>t and len(np.intersect1d(c,cel[y,_,Z]))>.1*len(c): t=u
                datas[Y,A,B]=t; cel[Y,A,B]=c
                reg.append((Y,ORD[A-1] if A else '-',ORD[B-1] if B else '-',round(float(ar)),achado))
            else: reg.append((Y,ORD[A-1] if A else '-',ORD[B-1] if B else '-',round(float(ar)),{}))
    # aplica: cada entidade, em cada corte, muda por partes nas datas achadas
    por=collections.defaultdict(list)
    for s in S: por[s['e']].append(s)
    out=[]
    for e,L in por.items():
        i=IDX[e]; est={}
        for Y in cortes: 
            v=[s for s in L if s['y0']<=Y<=s['y1']]
            est[Y]=(unary_union([s['g'] for s in v]) if v else None,v)
        partes={}   # corte -> data -> [(ganha/perde, região)]
        for k,Y in enumerate(cortes[1:],1):
            P=cortes[k-1]; ant,vz=est[P]; g,v=est[Y]; d=partes[Y]=collections.defaultdict(list)
            if {id(s) for s in v}=={id(s) for s in vz}: continue
            de=lambda q,y: unary_union([s['g'] for s in S if IDX[s['e']]==q and s['y0']<=y<=s['y1']])
            outros=lambda y: unary_union([s['g'] for s in S if s['e']!=e and s['y0']<=y<=s['y1']])
            for (y,A,B),t in datas.items():
                if y!=Y or t==Y or i not in(A,B): continue
                if B==i and g is not None:      # ganha de A
                    r=g.difference(ant) if ant is not None else g
                    d[t].append((1,_pol(r.intersection(de(A,P)) if A else r.difference(outros(P)))))
                elif A==i and ant is not None:  # perde para B
                    r=ant.difference(g) if g is not None else ant
                    d[t].append((-1,_pol(r.intersection(de(B,Y)) if B else r.difference(outros(Y)))))
        def muda(g,sg,r):
            if sg>0: return _pol(r if g is None else g.union(r))
            return None if g is None else _pol(g.difference(r))
        # cada ano sai do seu retrato: desfaz o que dele só acontece depois e aplica o que do seguinte já aconteceu
        seq=[]   # (ano, geometria ou None, origem)
        for k,Y in enumerate(cortes):
            N=cortes[k+1] if k+1<len(cortes) else 1301; dele=partes.get(Y,{}); prox=partes.get(N,{})
            for y in sorted({Y}|{t for t in dele if t>Y}|{t for t in prox if t<N}):
                g,v=est[Y]
                for t in sorted((t for t in dele if t>y),reverse=True):
                    for sg,r in dele[t]: g=muda(g,-sg,r)
                for t in sorted(t for t in prox if t<=y):
                    for sg,r in prox[t]: g=muda(g,sg,r)
                seq.append((y,g,v or (est[N][1] if N in est else []) or (est[cortes[k-1]][1] if k else [])))
        for k,(y,g,v) in enumerate(seq):
            y1=(seq[k+1][0]-1) if k+1<len(seq) else 1300
            if g is None or g.is_empty or g.area<.003 or y1<y: continue
            out.append(dict(e=e,n=v[0]['n'] if v else '',y0=y,y1=y1,g=g,f='Cliopatria',r=next((s['r'] for s in v if s.get('r')),None)))
    # formas iguais seguidas viram uma só
    out.sort(key=lambda s:(s['e'],s['y0'])); j=[]
    for s in out:
        if j and j[-1]['e']==s['e'] and j[-1]['y1']+1==s['y0'] and j[-1]['g'].symmetric_difference(s['g']).area<.01: j[-1]['y1']=s['y1']
        else: j.append(s)
    return j,reg
