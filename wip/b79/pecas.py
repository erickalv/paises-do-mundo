"""Corta as formas numa grade fixa e guarda cada pedaço uma vez só: o que não muda de um ano para o outro, ou de um dono
para o outro, é o mesmo pedaço no arquivo e na memória do app.
python3 pecas.py FORMAS.json PECAS.json
PECAS.json: {"pecas":[[coluna,linha,[[[x,y,tipo],...],...]]], "formas":[{e,m,d,y0,y1,c,q:[números das peças]}]}
x, y em 1/100 de grau a partir do canto da célula; tipo do lado que sai do vértice: 0 = corte da grade (sem linha), 1 = firme, 2 = incerto.
Os anéis de uma peça vêm como [exterior, buracos...], um grupo por polígono."""
import json,sys,os,numpy as np,shapely
from shapely import make_valid
from shapely.geometry import Polygon
G=200; O=37   # células de 2 graus; o deslocamento evita que uma fronteira reta (49 N, 60 N) caia no corte
def corta(s):
    Q={}; pol=[]; soltos=[]; firmes=[]
    for poly,kk in zip(s['p'],s['k']):
        for r,k in zip(poly,kk):
            troca=set(k); solta=False
            for i in range(len(r)-1):
                if i in troca: solta=not solta
                (soltos if solta else firmes).append((r[i],r[i+1]))
        xs=[q[0] for q in poly[0]]; ys=[q[1] for q in poly[0]]
        g=Polygon(poly[0],poly[1:]); g=g if g.is_valid else make_valid(g)
        x0,x1,y0,y1=(min(xs)-O)//G,(max(xs)-O)//G,(min(ys)-O)//G,(max(ys)-O)//G
        for i in range(x0,x1+1):
            X=i*G+O; col=shapely.clip_by_rect(g,X,y0*G+O,X+G,(y1+1)*G+O) if x0<x1 or y0<y1 else g
            if col.is_empty: continue
            for j in range(y0,y1+1):
                Y=j*G+O; h=shapely.clip_by_rect(col,X,Y,X+G,Y+G) if y0<y1 else col
                for p in getattr(h,'geoms',[h]):
                    if p.geom_type!='Polygon' or p.area<.5: continue
                    rr=[]
                    for r in(p.exterior,*p.interiors):
                        q=[]
                        for x,y in r.coords:
                            v=(round(x)-X,round(y)-Y)
                            if not q or q[-1]!=v: q.append(v)
                        if q[0]!=q[-1]: q.append(q[0])
                        if len(q)>=4: rr.append(q[:-1])
                        elif r is p.exterior: break
                    if rr: Q.setdefault((i,j),[]).append(rr)
    # tipo de cada lado: em cima do corte da grade não há linha; o resto herda do lado original mais perto
    M=[];on=[]
    for (i,j),P in Q.items():
        for a,rr in enumerate(P):
            for b,q in enumerate(rr):
                t=[]
                for n,(u,v) in enumerate(zip(q,q[1:]+q[:1])):
                    c=(u[0]==v[0] and u[0] in(0,G)) or (u[1]==v[1] and u[1] in(0,G)); t.append(0 if c else 1)
                    if not c and soltos: on.append((t,n)); M.append(((u[0]+v[0])/2+i*G+O,(u[1]+v[1])/2+j*G+O))
                P[a][b]=(q,t)
    if M:
        A=shapely.STRtree(shapely.linestrings(np.array(firmes+soltos,float))); nf=len(firmes); pt=shapely.points(np.array(M))
        for (t,n),k in zip(on,A.query_nearest(pt,all_matches=False)[1].tolist()): t[n]=2 if k>=nf else 1
    out=[]
    for (i,j),P in sorted(Q.items()):
        R=[]
        for rr in P:
            l=[]
            for q,t in rr:
                m=min(range(len(q)),key=lambda n:q[n]); l.append([[*q[(m+n)%len(q)],t[(m+n)%len(q)]] for n in range(len(q))])
            R.append(l)
        out.append(json.dumps([i,j,sorted(R)],separators=(',',':')))
    return out
if __name__=='__main__':
    from multiprocessing import Pool
    sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from lejson import itens
    num={}; F=[]; C=[]; tot=0
    def formas():
        for s in itens(sys.argv[1]): C.append(({k:s[k] for k in('e','m','d','y0','y1','c') if k in s},sum(len(r) for p in s['p'] for r in p))); yield s
    with Pool(4) as pool:   # os processos nascem antes de ler as formas: senão cada um copia a memória toda
        for n,l in enumerate(pool.imap(corta,formas(),chunksize=8)): F.append(C[n][0]|{'q':[num.setdefault(t,len(num)) for t in l]}); tot+=C[n][1]
    with open(sys.argv[2],'w') as f: f.write('{"pecas":['+',\n'.join(num)+'],\n"formas":'+json.dumps(F,ensure_ascii=False,separators=(',',':'))+'}')
    print(len(F),'formas;',sum(len(f['q']) for f in F),'pedaços,',len(num),'diferentes;',tot,'vértices nas formas,',sum(t.count('[')-2 for t in num),'guardados (aprox.)')
