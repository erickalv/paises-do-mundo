"""Povos e Estados de 1000 em diante fora da Europa e da Ásia escrita, corrigidos com fontes de arqueologia (31/dez/2026): cada região
nova fica por cima dos nomes que ela substitui e de mais nenhum, com o limite tracejado (tipo 2), e as linhas antigas de dentro dela saem.
Motivos e fontes: docs/decisoes/2026-12-31-fronteiras-1000-1049-novas-fontes.md. Tabela das regiões, nomes e descrições: povos1000_dados.py.
Outra tabela, só com as regiões novas: TABELA=povos_indonesia python3 ... (uma ou várias, com vírgula; o rotulos precisa de todas).
Uma vez só por tabela, com o hist2.bin sem os cortes: python3 tools/grupos/corta.py --sem; python3 tools/formato2/povos1000.py [--grava]; depois a sequência
de sempre (README, "Impérios agrupados")."""
import collections,importlib,json,math,os,sys,numpy as np,shapely,mapbox_earcut
AQUI=os.path.dirname(os.path.abspath(__file__)); A=os.path.join(AQUI,'../../android/app/src/main/assets/'); sys.path[:0]=[AQUI,os.path.join(AQUI,'../grupos')]
from shapely.geometry import Polygon,LineString,Point,box
from shapely.ops import unary_union,linemerge
from corta import Mapa,partes,trechos
from linhas import longe
from grid import hist,le_fil3
TABELAS=[importlib.import_module(t) for t in os.environ.get('TABELA','povos1000_dados').split(',')]; REGIOES,FICHAS=[[r for t in TABELAS for r in getattr(t,n)] for n in('REGIOES','FICHAS')]
def anos_de(v,a,b):
    """recorta uma lista [ano,ano,...] para fora de a..b"""
    out=[]
    for q in v:
        if q[1]<a or q[0]>b: out.append(q); continue
        if q[0]<a: out.append([q[0],a-1,*q[2:]])
        if q[1]>b: out.append([b+1,q[1],*q[2:]])
    return out
def junta(v):
    out=[]
    for q in sorted(v,key=lambda q:q[0]):
        if out and out[-1][2:]==q[2:] and out[-1][1]==q[0]-1: out[-1][1]=q[1]
        else: out.append(list(q))
    return out
def em(v,a): return next((q[2] for q in v if q[0]<=a<=q[1]),None)
class Editor:
    def __init__(s):
        s.J=json.load(open(A+'hist2.json')); s.U=s.J['u']; s.M=Mapa(A+'hist2.bin'); assert not any('#' in f['k'] for f in s.M.formas),'rodar antes corta.py --sem'
        s.pecas={}; s._b={}; s.erros=[]; s.indice(); G,O=s.M.G,s.M.O
        s.tri=collections.defaultdict(lambda:collections.defaultdict(list))     # célula -> unidade do mapa de base -> triângulos
        for u,t in le_fil3(A+'hist/f1900.bin'):
            q=t*100; ps=shapely.polygons(np.concatenate([q,q[:,:1]],1))
            for p,mn,mx in zip(ps,q.min(1),q.max(1)):
                if p.area<=0: continue
                for c in range(int((mn[0]-O)//G),int((mx[0]-O)//G)+1):
                    for l in range(int((mn[1]-O)//G),int((mx[1]-O)//G)+1): s.tri[c,l][u].append(p)
        s.eras=hist()['eras']
    def caixa(s,c): G,O=s.M.G,s.M.O; return box(c[0]*G+O,c[1]*G+O,(c[0]+1)*G+O,(c[1]+1)*G+O)
    def cel(s,q): return s.M.col[q],s.M.row[q]
    def indice(s):
        s.I=collections.defaultdict(list)
        for i,f in enumerate(s.M.formas):
            for q in f['q']: s.I[s.cel(q)].append((i,q))
        s.L=collections.defaultdict(list)
        for l in s.M.linhas: s.L[l[0],l[1]].append(l)
    def era(s,a): return next(i for i,e in enumerate(s.eras) if e['y0']<=a<=e['y1'])
    def base(s,c,nomes,a):
        """o chão do mapa de base na célula: só o dos nomes dados, ou todo (nomes None)"""
        if c not in s.tri: return Polygon()
        e=s.era(a); E=s.eras[e]; us=frozenset(u for u in s.tri[c] if nomes is None or (E['m'][u]>=0 and (E['u'][E['m'][u]][0] or '(vazio)') in nomes) or (E['m'][u]<0 and '(vazio)' in nomes))
        if (c,us) not in s._b: s._b[c,us]=unary_union([p for u in us for p in s.tri[c][u]]).buffer(.6,join_style=2).buffer(-.6,join_style=2).buffer(0).intersection(s.caixa(c)) if us else Polygon()
        return s._b[c,us]
    def nome(s,k,a): return em(s.U[k]['n'],a) if k in s.U else None
    def vista(s,c,nomes,a):
        """o que se vê dos nomes dados na célula, naquele ano; e as formas que são deles"""
        acima=None; out=[]; meus=[]
        for i,q in reversed(s.I.get(c,[])):
            f=s.M.formas[i]
            if not f['y0']<=a<=f['y1']: continue
            p=s.M.pol(q)
            if s.nome(f['k'],a) in nomes: out.append(p if acima is None else p.difference(acima)); meus.append(i)
            acima=p if acima is None else acima.union(p)
        b=s.base(c,nomes,a)
        if not b.is_empty: out.append(b if acima is None else b.difference(acima))
        return (unary_union(out) if out else Polygon()),meus
    def terra(s,c,a):
        return unary_union([s.base(c,None,a)]+[s.M.pol(q) for i,q in s.I.get(c,[]) if s.M.formas[i]['y0']<=a<=s.M.formas[i]['y1']])
    def peca(s,c,g):
        M=s.M; cx,cy=c[0]*M.G+M.O,c[1]*M.G+M.O; ks=[p for p in partes(shapely.set_precision(g.intersection(s.caixa(c)),1),'Polygon') if p.area>=1]
        if not ks: return None,None
        mp=shapely.normalize(shapely.MultiPolygon(ks)); ch=(c,mp.wkb)
        if ch not in s.pecas:
            X=[];Y=[];T=[]
            for p in ks:
                an=[np.array(r.coords)[:-1,:2] for r in [p.exterior,*p.interiors]]; v=np.concatenate(an); t=mapbox_earcut.triangulate_float64(v,np.cumsum([len(r) for r in an]).astype(np.uint32))
                T+=[int(k)+len(X) for k in t]; X+=(v[:,0]-cx).round().astype(int).tolist(); Y+=(v[:,1]-cy).round().astype(int).tolist()
            assert min(X+Y)>=0 and max(X+Y)<=M.G and len(X)<65536
            s.pecas[ch]=len(M.col); M.col.append(c[0]); M.row.append(c[1]); M.verts.append((np.array(X),np.array(Y))); M.tris.append(np.array(T))
        return s.pecas[ch],mp
    def cortes(s,cs,a0,a1):
        v={a0,a1+1}|{e['y0'] for e in s.eras}
        for c in cs:
            for i,_ in s.I.get(c,[]): f=s.M.formas[i]; v|={f['y0'],f['y1']+1}
        for k in {s.M.formas[i]['k'] for c in cs for i,_ in s.I.get(c,[])}:
            if k in s.U:
                for n in s.U[k]['n']: v|={n[0],n[1]+1}
        v=sorted(y for y in v if a0<=y<=a1+1); return [(p,q-1) for p,q in zip(v,v[1:])]
    def poe(s,r):
        """uma região: r = dict(k chave, a0, a1, pol [(lon,lat)...] ou lista deles, sobre nomes que o polígono cobre, tudo nomes trocados por inteiro,
        so = caixa que limita 'tudo', rgb)"""
        G,O=s.M.G,s.M.O; pol=None
        if r.get('pol'):
            ps=r['pol'] if isinstance(r['pol'][0][0],(list,tuple)) else [r['pol']]; pol=unary_union([Polygon([(x*100,y*100) for x,y in p]).buffer(0) for p in ps])
        so=unary_union([box(*[v*100 for v in b]) for b in (r['so'] if isinstance(r['so'][0],(list,tuple)) else [r['so']])]) if r.get('so') else None
        sobre=frozenset(r.get('sobre',())); tudo=frozenset(r.get('tudo',()))
        lim=[g for g in (pol,so) if g is not None]; cs=set(s.tri)|set(s.I)
        if tudo and so is None: pass
        else: cs={c for c in cs if any(g.intersects(s.caixa(c)) for g in lim)}
        if len(cs)>300:      # só as células em que os nomes aparecem
            ks={k for k,u in s.U.items() if any(n[2] in tudo|sobre for n in u['n'])}; un={u for e in s.eras if e['y0']<=r['a1'] and e['y1']>=r['a0'] for u,m in enumerate(e['m']) if m>=0 and e['u'][m][0] in tudo|sobre}
            cs={c for c in cs if any(s.M.formas[i]['k'] in ks for i,_ in s.I.get(c,[])) or un&set(s.tri.get(c,()))}
        formas=collections.defaultdict(set); linhas=collections.defaultdict(set)
        for c in sorted(cs):
            seg=[]      # anos seguidos com o mesmo chão à vista contam uma vez só
            for a,b in s.cortes([c],r['a0'],r['a1']):
                e=s.era(a); E=s.eras[e]
                est=(tuple((q,s.nome(s.M.formas[i]['k'],a) in tudo,s.nome(s.M.formas[i]['k'],a) in sobre) for i,q in s.I.get(c,[]) if s.M.formas[i]['y0']<=a<=s.M.formas[i]['y1']),
                     tuple((m:=E['u'][E['m'][u]][0] or '(vazio)' if E['m'][u]>=0 else '(vazio)') in tudo or m in sobre and 2 for u in sorted(s.tri.get(c,()))))
                if seg and seg[-1][2]==est: seg[-1][1]=b
                else: seg.append([a,b,est])
            for a,b,est in seg:
                if not any(x[1] or x[2] for x in est[0]) and not any(est[1]): continue
                gs=[]
                if tudo:
                    g,_=s.vista(c,tudo,a); gs.append(g if so is None else g.intersection(so))
                if pol is not None:
                    g,_=s.vista(c,sobre|tudo,a); gs.append(g.intersection(pol))
                g=unary_union(gs)
                if g.is_empty or g.area<1: continue
                g=s.sobras(c,g,a); q,g=s.peca(c,g)
                if q is None: continue
                ys=range(a,b+1); formas[c,q].update(ys); s.risca(c,g,ys,a,linhas)
        if not formas: s.erros.append(('SEM CHÃO',r['k'],r['a0'])); print('SEM CHÃO',r['k'],r['a0']); return
        # peças de cada ano -> formas com anos seguidos
        an=collections.defaultdict(set)
        for (c,q),ys in formas.items():
            for y in ys: an[y].add(q)
        rgb=r.get('rgb') or s.cor(r['k'],an[min(an)])
        fs=[]
        for y in sorted(an):
            if fs and fs[-1]['y1']==y-1 and fs[-1]['q']==sorted(an[y]): fs[-1]['y1']=y
            else: fs.append(dict(y0=y,y1=y,c=2,rgb=rgb,k=r['k'],q=sorted(an[y])))
        s.M.formas+=fs
        for (c,pts),ys in linhas.items():
            l=[c[0],c[1],2,[[x,y,z] for (x,y),z in zip(pts,longe(list(pts),c[1]))],trechos(ys)]; s.M.linhas.append(l)
        s.indice(); print(r['k'],r['a0'],r['a1'],len(fs),'formas',len(an),'anos',min(an),max(an))
    def sobras(s,c,g,a):
        """a região fica também com as tiras finas do mapa de base encostadas nela (a beira do mar, as frestas) e com os buraquinhos dentro dela"""
        g=unary_union([Polygon(p.exterior,[h for h in p.interiors if Polygon(h).area>=600]) for p in partes(g,'Polygon')])
        fr=g.buffer(10,join_style=2).buffer(-10,join_style=2).difference(g); g=unary_union([g]+[p.buffer(.3,join_style=2) for p in partes(fr,'Polygon') if p.boundary.intersection(g.buffer(.5)).length>=.75*p.length]).intersection(s.terra(c,a).buffer(.3))
        ac=[s.M.pol(q) for i,q in s.I.get(c,[]) if s.M.formas[i]['y0']<=a<=s.M.formas[i]['y1']]; X=s.base(c,None,a).difference(unary_union([g,*ac]))
        fino=X.difference(X.buffer(-8,join_style=2).buffer(8.2,join_style=2)); perto=g.buffer(1.2)
        return unary_union([g]+[p.buffer(.6,join_style=2) for p in partes(fino,'Polygon') if p.area>=1 and p.boundary.intersection(perto).length>=.3*p.length]).intersection(s.caixa(c))
    def cor(s,k,qs):
        """cor clara própria, longe das vizinhas"""
        import colorsys,zlib
        ja=next((f['rgb'] for f in s.M.formas if f['k']==k),None)
        if ja: return ja
        viz=[f['rgb'] for c in {(s.cel(q)[0]+i,s.cel(q)[1]+j) for q in qs for i in(-1,0,1) for j in(-1,0,1)} for i_,_ in s.I.get(c,[])[:400] for f in [s.M.formas[i_]] if f['y0']<=1300]
        viz=[v for v in {tuple(v) for v in viz}]; best=None
        for n in range(60):
            h=((zlib.crc32(k.encode())%360)/360+n*.618)%1; c=[round(v*255) for v in colorsys.hls_to_rgb(h,.8+.06*(n%3-1),.38)]
            d=min((sum((x-y)**2 for x,y in zip(c,v)) for v in viz),default=1e9)
            if best is None or d>best[0]: best=(d,c)
            if d>900: break
        return best[1]
    def risca(s,c,g,ys,a,linhas):
        """tira as linhas de dentro da região naqueles anos e põe a borda dela, tracejada, onde ainda não há linha e do outro lado há terra"""
        G,O=s.M.G,s.M.O; X0,Y0=c[0]*G+O,c[1]*G+O; dentro=g.buffer(-1.5); ja=[]; novas=[]
        bd=unary_union([p.boundary for p in partes(g,'Polygon')]); perto=bd.buffer(1.8); T=s.terra(c,a); fora=T.difference(g.buffer(.3)).buffer(2.5)   # terra do outro lado
        for l in s.L.get(c,[]):
            if len(l[3])<2 or not any(p<=ys[-1] and q>=ys[0] for p,q in l[4]): continue
            L=LineString([(X0+x,Y0+y) for x,y,_ in l[3]])
            vivos=[y for p,q in l[4] for y in range(max(p,ys[0]),min(q,ys[-1])+1)]
            if dentro.intersects(L) and L.intersection(dentro).length>1:
                resto=L.difference(dentro.buffer(.2)); out=[y for p,q in l[4] for y in range(p,q+1) if not ys[0]<=y<=ys[-1]]; l[4]=trechos(out)
                for p in partes(resto,'LineString'):
                    if p.length<2: continue
                    pts=s.pontos(p,X0,Y0)
                    if len(pts)>1: novas.append([c[0],c[1],l[2],[[x,y,z] for (x,y),z in zip(pts,longe(list(pts),c[1]))],trechos(vivos)]); ja.append(p)
            elif len(vivos)==len(ys):
                ja.append(L)
                # limite de região aproximada nunca é linha firme, salvo na costa
                if l[2]==1 and L.length and L.intersection(perto).length>.6*L.length and L.intersection(fora).length>.6*L.length:
                    l[4]=trechos([y for p,q in l[4] for y in range(p,q+1) if not ys[0]<=y<=ys[-1]]); novas.append([c[0],c[1],2,l[3],trechos(vivos)])
        s.M.linhas+=novas; s.L[c]=[l for l in s.L[c] if l[4]]+novas
        bd=bd.intersection(s.caixa(c).buffer(-.6)).intersection(fora)
        if ja: bd=bd.difference(unary_union(ja).buffer(1.8))
        ps=partes(bd,'LineString'); m=linemerge(ps) if len(ps)>1 else bd
        for p in partes(m,'LineString'):
            if p.length<4: continue
            pts=s.pontos(p,X0,Y0)
            if len(pts)>1: linhas[c,tuple(min(pts,pts[::-1]))].update(ys)
    def pontos(s,p,X0,Y0):
        pts=[]; G=s.M.G
        for x,y in p.coords:
            q=(min(max(round(x-X0),0),G),min(max(round(y-Y0),0),G))
            if not pts or pts[-1]!=q: pts.append(q)
        return pts
    def limpa(s):
        """tira as formas que ficaram inteiras debaixo das regiões novas, nos anos em que isso acontece"""
        s.M.linhas=[l for l in s.M.linhas if l[4]]
def ficha(U,k,a0,a1,campos):
    u=U.setdefault(k,{'p':[],'n':[]})
    for c,v in campos.items():
        u[c]=junta(anos_de(u.get(c,[]),a0,a1)+([[a0,a1,v]] if v is not None else []))
        if not u[c] and c not in 'pn': del u[c]
def main():
    E=Editor(); U=E.U
    for t in TABELAS:
        if hasattr(t,'prepara'): t.prepara(E)
    import time
    for r in REGIOES:
        if '--so' in sys.argv and r['k']!=sys.argv[sys.argv.index('--so')+1]: continue
        t=time.time(); E.poe(r); print(round(time.time()-t,1),'s',flush=True)
        if '--ate' in sys.argv and r['k']==sys.argv[sys.argv.index('--ate')+1]: break
    for r in REGIOES:
        anos=[(f['y0'],f['y1']) for f in E.M.formas if f['k']==r['k'] and f['c']==2 and f['y0']<=r['a1'] and f['y1']>=r['a0']]
        if not anos or r['n'] is None: continue
        a0,a1=max(r['a0'],min(a for a,_ in anos)),min(r['a1'],max(b for _,b in anos))
        ficha(U,r['k'],a0,a1,dict(n=r['n'],f='blank',t=r.get('t','Povos indígenas'),r=r.get('r','Religiões tradicionais'),**({'o':r['o']} if r.get('o') else {})))
    for k,a0,a1,c in FICHAS:
        assert k in U,k
        # só nos anos em que a ficha tem nome: um texto não cria anos
        for p,q in [(max(a0,n[0]),min(a1,n[1])) for n in U[k]['n'] if n[0]<=a1 and n[1]>=a0]: ficha(U,k,p,q,c)
    E.limpa(); print('erros:',E.erros)
    if '--grava' in sys.argv:
        json.dump(E.J,open(A+'hist2.json','w'),ensure_ascii=False,separators=(',',':')); print(E.M.grava(A+'hist2.bin'),'bytes; falta povos1000_rotulos.py')
if __name__=='__main__': main()
