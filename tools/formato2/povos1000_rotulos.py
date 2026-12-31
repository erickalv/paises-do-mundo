"""Depois de povos1000.py --grava: onde escrever cada nome que mudou de território, a área dele, e o fim das fichas que sumiram do mapa em
alguns anos. Também o lugar novo ("v") dos nomes do mapa de base que ficaram debaixo das regiões novas. python3 povos1000_rotulos.py [--grava]"""
import collections,json,math,sys,shapely
from shapely.geometry import Point,Polygon
from shapely.ops import unary_union
from povos1000 import Editor,anos_de,junta,em,A,REGIOES
from corta import partes
ULT=max([1899]+[r['a1'] for r in REGIOES])
NOVAS={r['k'] for r in REGIOES if r['n']}   # ilha pequena com ficha própria (Savu) não é sobra
SOME=1e-5       # esterradianos (400 km²): menos que isto é sobra de traçado
def main():
    E=Editor(); M,U=E.M,E.U; nomes={n for r in REGIOES for n in [*r.get('tudo',()),*r.get('sobre',())]}|{r['n'] for r in REGIOES if r['n']}
    # nomes trocados por ano em FICHAS também: a chave decide
    chaves={r['k'] for r in REGIOES}|{f['k'] for f in M.formas if f['y0']<=ULT and f['k'] in U and any(n[2] in nomes and n[0]<=ULT for n in U[f['k']]['n'])}
    G,O=M.G,M.O; fim=collections.defaultdict(lambda:1000)
    for r in REGIOES:
        for k in chaves:
            if k==r['k'] or any(n[2] in {*r.get('tudo',()),*r.get('sobre',())} for n in U[k]['n']): fim[k]=max(fim[k],r['a1'])
    sr=lambda g,lat: g.area*1e-4*(math.pi/180)**2*math.cos(math.radians(lat))
    def ponto(gs):
        g=max(partes(unary_union([p.buffer(.4,join_style=2) for p in gs]),'Polygon'),key=lambda p:p.area); f=math.cos(math.radians(g.centroid.y/100)); h=shapely.affinity.scale(g,f,1,origin=(0,0)).simplify(3)
        c=shapely.maximum_inscribed_circle(h,tolerance=8); x,y=c.coords[0]; return round(x/f),round(y),c.length/100
    velho=json.dumps(E.J['u'],sort_keys=True); feito=[]
    for k in sorted(chaves):
        fs=[f for f in M.formas if f['k']==k]; cs={E.cel(q) for f in fs for q in f['q']}; pc=collections.defaultdict(dict); cortes={1000,fim[k]+1}
        for c in cs:
            ant=None
            for a,b in E.cortes([c],1000,fim[k]):
                est=tuple((i if M.formas[i]['k']==k else -1,q) for i,q in E.I[c] if M.formas[i]['y0']<=a<=M.formas[i]['y1'])
                if est==ant: continue
                ant=est; ac=[]; v=[]
                for i,q in reversed(est):
                    p=M.pol(q)
                    if i>=0: v.append(p.difference(unary_union(ac)) if ac else p)
                    ac.append(p)
                pc[c][a]=unary_union([p for g in v for p in partes(g,'Polygon')]) if v else Polygon(); cortes.add(a)
        cortes=sorted(cortes); novo=[]; some=[]
        for a,b in zip(cortes,cortes[1:]):
            b-=1; vis={c:t[max(y for y in t if y<=a)] for c,t in pc.items() if any(y<=a for y in t)}; vis={c:g for c,g in vis.items() if not g.is_empty}
            ar=sum(sr(g,((c[1]+.5)*G+O)/100) for c,g in vis.items())
            if ar<(1e-6 if k in NOVAS else SOME):
                if any(q[0]<=b and q[1]>=a for q in U[k]['p']+U[k]['n']) or any(f['y0']<=b and f['y1']>=a for f in fs): some.append([a,b])
                continue
            # o lugar de antes serve se ainda está à vista
            cor=sorted({a,b+1}|{y for q in U[k]['p'] for y in(q[0],q[1]+1) if a<y<=b})
            for x,z in zip(cor,cor[1:]):
                p=next((q for q in U[k]['p'] if q[0]<=x<=q[1]),None)
                if p and any(g.covers(Point(p[2],p[3])) for g in vis.values()): L=p[2:4]; ar2=p[4] if abs(p[4]/ar-1)<.05 else ar
                else:
                    if novo and any(g.covers(Point(novo[-1][2],novo[-1][3])) for g in vis.values()) and novo[-1][1]==x-1: L=novo[-1][2:4]
                    else: L=list(ponto(list(vis.values()))[:2])
                    ar2=ar
                novo.append([x,z-1,*L,float(f'{ar2:.3g}')])
        U[k]['p']=junta(novo+anos_de(U[k]['p'],1000,fim[k]))
        for a,b in some:
            for c in U[k]:
                if c!='p': U[k][c]=anos_de(U[k][c],a,b)
            F=[]
            for f in M.formas:
                if f['k']!=k or f['y1']<a or f['y0']>b: F.append(f); continue
                if f['y0']<a: F.append(dict(f,y1=a-1))
                if f['y1']>b: F.append(dict(f,y0=b+1))
            M.formas[:]=F; 
        if some: E.indice()
        feito.append((k,U[k]['p'][:3],some))
    for t in feito: print(*t)
    for k in [k for k,u in U.items() if not u['p']]: print('SEM LUGAR',k); assert not any(f['k']==k for f in M.formas); del U[k]
    # nomes do mapa de base cobertos
    V=E.J['v']; topo=lambda x,y,a: any(M.formas[i]['y0']<=a<=M.formas[i]['y1'] and M.pol(q).covers(Point(x,y)) for i,q in E.I.get((int((x-O)//G),int((y-O)//G)),[])) 
    for n in sorted({n for r in REGIOES for n in [*r.get('tudo',()),*r.get('sobre',())]}-{'(vazio)'}):
        un=collections.defaultdict(list)
        for e in E.eras:
            if e['y1']<1000 or e['y0']>ULT: continue
            for i,u in enumerate(e['u']):
                if u[0]==n: un[max(1000,e['y0']),min(ULT,e['y1'])]=[u[2]*100,u[3]*100,{j for j,m in enumerate(e['m']) if m==i}]
        if not un: continue
        nv=[]; 
        for (a0,a1),(x,y,us) in un.items():
            cs=[c for c in E.tri if us&set(E.tri[c])]; 
            for a,b in E.cortes(cs,a0,min(a1,max(r['a1'] for r in REGIOES if n in {*r.get('tudo',()),*r.get('sobre',())}))):
                if not topo(x,y,a): continue
                old=next((q for q in V.get(n,[]) if q[0]<=a<=q[1]),None)
                if old and not topo(old[2],old[3],a): nv.append([a,b,*old[2:]]); continue
                gs=[g for c in cs if not (g:=E.vista(c,{n},a)[0]).is_empty]
                bs=[]
                for c in cs:
                    g=E.base(c,{n},a)
                    if g.is_empty: continue
                    ac=[M.pol(q) for i,q in E.I.get(c,[]) if M.formas[i]['y0']<=a<=M.formas[i]['y1']]; g=g.difference(unary_union(ac)) if ac else g
                    if not g.is_empty: bs.append((c,g))
                ar=sum(sr(g,((c[1]+.5)*G+O)/100) for c,g in bs)
                if ar<3e-4 or not any(partes(g,'Polygon') for _,g in bs): continue
                X,Y,R=ponto([g for _,g in bs])
                if R>=1: nv.append([a,b,X,Y,float(f'{ar:.3g}')])
        lim=max(r['a1'] for r in REGIOES if n in {*r.get('tudo',()),*r.get('sobre',())}); nv=junta(nv+anos_de(V.get(n,[]),1000,lim))
        if nv!=V.get(n,[]): print('v',n,V.get(n,[])[:3],'->',nv[:4])
        if nv: V[n]=nv
        else: V.pop(n,None)
    if '--grava' in sys.argv: json.dump(E.J,open(A+'hist2.json','w'),ensure_ascii=False,separators=(',',':')); print(M.grava(A+'hist2.bin'),'bytes')
if __name__=='__main__': import shapely.affinity; main()
