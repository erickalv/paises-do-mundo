"""As linhas de cada ano, separadas das formas e já sem o que fica escondido: uma fronteira entre dois territórios é uma linha só,
e o pedaço de borda que passa por baixo de outra forma não existe. Assim o app desenha cores e linhas uma vez cada.
python3 linhas.py PECAS.json SAIDA.json
Junta a PECAS.json: "linhas": [[coluna,linha,tipo,[[x,y,longe],...],[[ano,ano],...]]], tipo 1 = firme, 2 = incerta (tracejada).
longe = 1 nos pontos que bastam para desenhar a linha com o globo inteiro na tela (erro de até LONGE centésimos de grau)."""
import json,sys,math,collections,shapely
from shapely.geometry import Point,Polygon
from multiprocessing import Pool
G=200; O=37; LONGE=3
def le(p):
    """polígono da peça e os lados dela que têm linha: {(ponta, ponta): tipo}, pontas em ordem"""
    i,j,polys=p; L={}; Q=[]
    for rr in polys:
        for r in rr:
            for a,b in zip(r,r[1:]+r[:1]):
                if a[2]: u,v=(a[0],a[1]),(b[0],b[1]); L[(u,v) if u<v else (v,u)]=a[2]
        g=Polygon([q[:2] for q in rr[0]],[[q[:2] for q in h] for h in rr[1:]]); Q.append(g if g.is_valid else shapely.make_valid(g))
    return shapely.unary_union(Q),L
def visiveis(ch):
    """ch: peças da célula, da mais alta para a mais baixa -> {(ponta,ponta): tipo} do que se vê.
    Uma fronteira é incerta se for incerta para um dos dois lados."""
    out={}; cob=None
    for q in ch:
        g,L=PE[q]
        if cob is not None:
            for (a,b),t in L.items():
                if t==2 and out.get((a,b))==1:      # só se a forma de baixo aparece do outro lado da linha
                    d=math.dist(a,b); mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2; nx,ny=(b[1]-a[1])/d*.05,(a[0]-b[0])/d*.05
                    if any(g.contains(p) and not cob.contains(p) for p in(Point(mx+nx,my+ny),Point(mx-nx,my-ny))): out[a,b]=2
            novo={e:t for e,t in L.items() if e not in out}
            if novo:
                es=list(novo); ls=shapely.linestrings([[a,b] for a,b in es]); shapely.prepare(cob); toca=shapely.intersects(cob,ls); L={}
                for e,l,c in zip(es,ls,toca.tolist()):
                    if not c: L[e]=novo[e]; continue
                    for s in shapely.get_parts(shapely.difference(l,cob)).tolist():
                        if s.geom_type!='LineString' or s.is_empty: continue
                        c_=[(round(x),round(y)) for x,y in s.coords]; u,v=c_[0],c_[-1]
                        if u==v or s.length<.7: continue
                        k=(u,v) if u<v else (v,u)
                        if k not in out: L[k]=novo[e]
            else: L={}
        out.update(L); cob=g if cob is None else shapely.unary_union([cob,g])
    return out
def correntes(L):
    """segmentos -> linhas compridas, sempre iguais para o mesmo conjunto; param onde três se encontram"""
    out=[]
    for t in(1,2):
        viz=collections.defaultdict(list)
        for (u,v),k in L.items():
            if k==t: viz[u].append(v); viz[v].append(u)
        # param também onde encosta uma linha do outro tipo
        outro={p for e,k in L.items() if k!=t for p in e}
        no=lambda p:len(viz[p])!=2 or p in outro
        usados=set()
        def anda(a,b):
            l=[a,b]; usados.add((a,b)); usados.add((b,a))
            while not no(l[-1]):
                n=next((q for q in sorted(viz[l[-1]]) if (l[-1],q) not in usados),None)
                if n is None: break
                usados.add((l[-1],n)); usados.add((n,l[-1])); l.append(n)
            return l
        for p in sorted(viz):
            if no(p):
                for q in sorted(viz[p]):
                    if (p,q) not in usados: l=anda(p,q); out.append((t,tuple(l if l<=l[::-1] else l[::-1])))
        for p in sorted(viz):
            for q in sorted(viz[p]):
                if (p,q) not in usados: out.append((t,tuple(anda(p,q))))
    return out
def longe(l,j):
    """de longe, uma ilhota menor que a espessura da linha não aparece"""
    f=math.cos(math.radians((j*G+O+l[0][1])/100)); q=[(x*f,y) for x,y in l]
    if l[0]==l[-1] and max(max(p[k] for p in q)-min(p[k] for p in q) for k in(0,1))<2*LONGE: return [0]*len(l)
    n=len(l); fica=[0]*n; fica[0]=fica[-1]=1; pilha=[(0,n-1)]
    if l[0]==l[-1]: m=max(range(n),key=lambda i:math.dist(q[i],q[0])); fica[m]=1; pilha=[(0,m),(m,n-1)]
    while pilha:
        a,b=pilha.pop()
        if b-a<2: continue
        (ax,ay),(bx,by)=q[a],q[b]; dx,dy=bx-ax,by-ay; dd=dx*dx+dy*dy; pior,k=0,0
        for i in range(a+1,b):
            t=max(0,min(1,((q[i][0]-ax)*dx+(q[i][1]-ay)*dy)/dd)) if dd else 0; e=math.hypot(q[i][0]-ax-t*dx,q[i][1]-ay-t*dy)
            if e>pior: pior,k=e,i
        if pior>LONGE: fica[k]=1; pilha+=[(a,k),(k,b)]
    return fica
def celula(c):
    (i,j),E=c; cortes=sorted({y for _,a,b,_ in E for y in(a,b+1)}); anos=collections.defaultdict(list); feito={}
    for a,b in zip(cortes,cortes[1:]):
        ch=[]
        for z,y0,y1,q in reversed(E):          # a última forma fica por cima
            if y0<=a<=y1 and q not in ch: ch.append(q)
        ch=tuple(ch)
        if not ch: continue
        if ch not in feito: feito[ch]=correntes(visiveis(ch))
        for l in feito[ch]:
            s=anos[l]
            if s and s[-1][1]==a-1: s[-1][1]=b-1
            else: s.append([a,b-1])
    return [[i,j,t,[[*p,k] for p,k in zip(l,longe(l,j))],s] for (t,l),s in sorted(anos.items())]
if __name__=='__main__':
    d=json.load(open(sys.argv[1])); P=d['pecas']; C=collections.defaultdict(list)
    for z,f in enumerate(d['formas']):
        for q in f['q']: C[P[q][0],P[q][1]].append((z,f['y0'],f['y1'],q))
    PE=[le(p) for p in P]
    with Pool(4) as pool: L=[l for r in pool.imap(celula,sorted(C.items(),key=lambda c:-len(c[1])),chunksize=4) for l in r]
    L.sort(key=lambda l:(l[0],l[1],l[4][0][0],l[2],l[3])); d['linhas']=L
    json.dump(d,open(sys.argv[2],'w'),ensure_ascii=False,separators=(',',':'))
    print(len(L),'linhas,',sum(len(l[3]) for l in L),'pontos,',sum(len(l[4]) for l in L),'trechos de anos')
    for y in(1100,1200,1905,1916,1942,1990): print(y,*[sum(max(0,f(l[3])-1) for l in L if any(a<=y<=b for a,b in l[4])) for f in(len,lambda r:sum(p[2] for p in r))],'lados, de perto e de longe')
