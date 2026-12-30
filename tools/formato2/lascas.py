"""Devolve ao vizinho as lascas: pedacinhos (menos de 400 km² e de 2% do território) que o traçado deixou com o nome de um Estado
muito antes ou depois de ele existir ("Império Mongol" em 1050, "Nepal" em 1500, "Ceilão" em 1500). O pedacinho não se via, mas o nome
entrava na lista, na busca e nas classificações do ano. Corrige assets/hist2.bin e hist2.json; a linha entre a lasca e o vizinho sai.
Rodar com o hist2.bin sem os cortes dos impérios (python3 tools/grupos/corta.py --sem), e corta.py de novo depois.
Uso: python3 tools/formato2/lascas.py [--grava]   (sem --grava só lista). O que é pedaço de verdade (Ceuta, Chandernagore, Roses) não entra."""
import collections,json,os,sys
AQUI=os.path.dirname(os.path.abspath(__file__)); A=os.path.join(AQUI,'../../android/app/src/main/assets/'); sys.path.insert(0,os.path.join(AQUI,'../grupos'))
import shapely
import mapbox_earcut,numpy as np
from shapely.geometry import Point,box
from shapely.ops import unary_union
from corta import Mapa,partes
# começo da chave da ficha e anos em que ela só tinha a lasca
LISTA=[('c-imperio-mongol',1050,1205),('c-principado-da-valaquia',1050,1241),('c-nepal',1500,1767),('c-beilhique-de-tunis',1534,1573),
 ('c-republica-das-sete-provincias-unidas',1575,1587),('c-ceilao',1500,1657),('c-sudao-egipcio',1815,1819),('c-bulgaria',1900,1907),
 ('c-reino-de-toungoo-birmania',1500,1538),('c-canatos-uzbeques-e-badakhshan',1500,1505),('c-sultanato-de-banjar',1500,1525),('c-sultanato-funje',1500,1503),
 ('c-imperio-mogol',1542,1554),('c-ai-viet-dinastia-le',1400,1424),('c-sultanato-de-malaca',1402,1413),('c-sultanato-saadiano-marrocos',1500,1509),
 ('c-reino-de-madurai-naiaques',1500,1564),('c-karategin-e-darvaz-principados-independentes',1221,1224),('c-condado-de-cilli',1091,1340),
 ('c-marquesado-de-ferrara',1000,1083),('c-marquesado-de-ferrara',1101,1114),('c-comuna-de-asti',1314,1338),('c-reino-de-ormuz',1200,1224),('c-marrocos',1631,1665),
 ('c-reino-zianida-de-tlemcen',1337,1347),('c-reino-zianida-de-tlemcen',1352,1358),('c-reino-zianida-de-tlemcen',1370,1371),('c-emirado-de-granada',1227,1231),
 ('c-schleswig-e-holstein-condes-de-holstein',1201,1224),('c-condado-de-gorizia',1000,1076),('c-principado-de-anhalt',1000,1137),('c-condado-de-oldemburgo',1000,1137),
 ('c-margraviato-de-brandemburgo-ansbach-com-kulmbach',1000,1137),('c-principado-de-grubenhagen',1138,1179),('c-principado-de-luneburg-otao-ii',1000,1179),
 ('c-estados-menores-do-sacro-imperio-condados-abadias-cidades-e-cavaleiros',1000,1032),('c-sultanato-aiubida-saladino',1193,1196),('c-tasquente-xaibanidas',1500,1502),
 ('c-reinos-malla-catmandu-patan-e-bhaktapur',1768,1768),('c-despotado-do-epiro-miguel-ii',1204,1204),('c-bispado-da-curlandia',1227,1229)]
NAO={'c-sultanato-aiubida-saladino':('c-condado-de-tripoli',)}   # vizinho que não pode ser o dono
def main():
    J=json.load(open(A+'hist2.json')); U=J['u']; M=Mapa(A+'hist2.bin'); assert not any('#' in f['k'] for f in M.formas),'rodar antes corta.py --sem'
    cel=lambda q:(M.col[q],M.row[q])
    def indice():
        d=collections.defaultdict(list)
        for i,f in enumerate(M.formas):
            for q in f['q']: d[cel(q)].append((i,q))
        return d
    I=indice()
    def topo(x,y,a,fora=()):
        """a forma que se vê no ponto (centésimos de grau) naquele ano"""
        for i,q in reversed(I[int((x-M.O)//M.G),int((y-M.O)//M.G)]):
            f=M.formas[i]
            if f['y0']<=a<=f['y1'] and i not in fora and M.pol(q).covers(Point(x,y)): return i
    novas=collections.defaultdict(list); para=collections.defaultdict(set); apaga=collections.defaultdict(set); mexidas=[]; pecas={}
    def caixa(c): return box(c[0]*M.G+M.O,c[1]*M.G+M.O,(c[0]+1)*M.G+M.O,(c[1]+1)*M.G+M.O)
    def peca(c,g):
        """triângulos de um polígono da célula, como em corta.py"""
        cx,cy=c[0]*M.G+M.O,c[1]*M.G+M.O; ks=[p for p in partes(shapely.set_precision(g.intersection(caixa(c)),1),'Polygon') if p.area>=1]
        if not ks: return None
        ch=(c,shapely.normalize(shapely.MultiPolygon(ks)).wkb)
        if ch not in pecas:
            X=[];Y=[];T=[]
            for p in ks:
                an=[np.array(r.coords)[:-1,:2] for r in [p.exterior,*p.interiors]]; v=np.concatenate(an); t=mapbox_earcut.triangulate_float64(v,np.cumsum([len(r) for r in an]).astype(np.uint32)); T+=[int(k)+len(X) for k in t]; X+=(v[:,0]-cx).round().astype(int).tolist(); Y+=(v[:,1]-cy).round().astype(int).tolist()
            pecas[ch]=len(M.col); M.col.append(c[0]); M.row.append(c[1]); M.verts.append((np.array(X),np.array(Y))); M.tris.append(np.array(T))
        return pecas[ch]
    for k,a0,a1 in LISTA:
        meus={i for i,f in enumerate(M.formas) if f['k']==k and f['y0']<=a1 and f['y1']>=a0}
        if not meus: print('NÃO ACHADA',k,a0); continue
        area=max(p[4] for p in U[k]['p'] if p[0]<=a1 and p[1]>=a0)*40.6e6; assert area<400,(k,a0,area)
        vis={}; dono={}
        def visivel(i,c,a):
            """o que se vê da forma i na célula c naquele ano: o resto está debaixo de outras"""
            acima=frozenset(q for j,q in I[c] if j>i and M.formas[j]['y0']<=a<=M.formas[j]['y1'] and j not in meus)
            if (i,c,acima) not in vis:
                g=unary_union([M.pol(q) for q in M.formas[i]['q'] if cel(q)==c]); vis[i,c,acima]=[p for p in partes(g.difference(unary_union([M.pol(q) for q in acima])) if acima else g,'Polygon') if p.area>=1]
            return vis[i,c,acima]
        def vizinho(p,a):
            perto=[]; X0,Y0,X1,Y1=p.bounds
            for d in (3,12,40,120):     # o vizinho encostado; a sobra solta na costa fica com o mais perto
                v=collections.Counter()
                for e in partes(p.buffer(d),'Polygon'):
                    n=max(8,int(e.exterior.length//3))
                    for s in range(n):
                        c=e.exterior.interpolate(s/n,normalized=True); t=topo(c.x,c.y,a,meus)
                        if t is not None and M.formas[t]['k'] not in NAO.get(k,()): v[M.formas[t]['k']]+=1
                if v: return v.most_common(1)[0][0]
        for i in sorted(meus):
            f=M.formas[i]; ant=None
            for a in range(max(a0,f['y0']),min(a1,f['y1'])+1):
                r=collections.defaultdict(set); 
                for c in {cel(q) for q in f['q']}:
                    ps=collections.defaultdict(list)
                    for p in visivel(i,c,a):
                        w=vizinho(p,a); ps[w].append(p)
                        if w: para[k,w].add(a)
                        else: print('SEM VIZINHO',k,a,[round(v/100,2) for v in p.bounds])
                    for w,l in ps.items():
                        q=peca(c,unary_union(l))
                        if w and q is not None: r[w].add(q)
                for w,qs in r.items(): mexidas.append((frozenset(qs),a,w)); novas[i].append((a,w,frozenset(qs)))
                apaga[k].add(a)
    for (k,w),ys in para.items(): print(k,min(ys),max(ys),f'{len(ys)} anos ->',[q[2] for q in U[w]['n'] if q[0]<=max(ys) and q[1]>=min(ys)] if w in U else w,sep=' | ')
    F=[]
    for i,f in enumerate(M.formas):
        ys=[a for a in range(f['y0'],f['y1']+1) if a in apaga.get(f['k'],())]
        if not ys: F.append(f); continue
        fica=[]
        for a in range(f['y0'],f['y1']+1):
            if a in apaga[f['k']]: continue
            if fica and fica[-1]['y1']==a-1: fica[-1]['y1']=a
            else: fica.append(dict(f,y0=a,y1=a))
        F+=fica; g={}
        for a,w,qs in sorted(novas[i],key=lambda t:t[0]):
            h=g.get((w,qs))
            if h and h['y1']==a-1: h['y1']=a; continue
            m=next(x for x in M.formas if x['k']==w and x['y0']<=a<=x['y1']); h=g[w,qs]=dict(y0=a,y1=a,c=m['c'],rgb=m['rgb'],k=w,q=sorted(qs)); F.append(h)
    if '--grava' not in sys.argv: return
    M.formas=F; I=indice(); tiradas=0
    juntas={}
    for qs,a,w in mexidas: juntas.setdefault(qs,set()).add(a)
    for qs,anos in juntas.items():
        b_=unary_union([M.pol(q) for q in qs]).boundary.buffer(1.5); cs={cel(q) for q in qs}
        for l in M.linhas:
            if (l[0],l[1]) not in cs or len(l[3])<2: continue
            P=[(l[0]*M.G+M.O+x,l[1]*M.G+M.O+y) for x,y,_ in l[3]]; L=shapely.LineString(P)
            if L.length==0 or not b_.covers(L): continue
            m=L.interpolate(.5,normalized=True); n=L.interpolate(min(L.length,L.length/2+1)); dx,dy=n.x-m.x,n.y-m.y; h=(dx*dx+dy*dy)**.5 or 1; dx,dy=dx/h*2,dy/h*2
            an=set(); mudou=False
            for p,q in l[4]:
                for y in range(p,q+1):
                    if y in anos:
                        e=topo(m.x-dy,m.y+dx,y); d=topo(m.x+dy,m.y-dx,y)
                        if e is not None and d is not None and M.formas[e]['k']==M.formas[d]['k']: mudou=True; continue
                    an.add(y)
            if mudou:
                l[4]=[]; tiradas+=1
                for y in sorted(an):
                    if l[4] and l[4][-1][1]==y-1: l[4][-1][1]=y
                    else: l[4].append([y,y])
    M.linhas=[l for l in M.linhas if l[4]]
    for k,ys in apaga.items():
        u=U[k]
        for c,v in u.items():
            if not(isinstance(v,list) and v and isinstance(v[0],list)): continue
            out=[]
            for q in v:
                for y in range(q[0],q[1]+1):
                    if y in ys: continue
                    if out and out[-1][2:]==q[2:] and out[-1][1]==y-1 and y>q[0]: out[-1][1]=y
                    else: out.append([y,y,*q[2:]])
            u[c]=out
    json.dump(J,open(A+'hist2.json','w'),ensure_ascii=False,separators=(',',':')); print(M.grava(A+'hist2.bin'),'bytes;',tiradas,'linhas mexidas')
if __name__=='__main__': main()
