"""m3.pkl (divisão do mundo 1733-1749 + zonas) + bloco 1750-2026 -> bloco.pkl; bandeira, dono e forma de Estado por ano"""
import pickle,json,re
A,B1=1733,1749; B33='/home/user/b39/'
F3,NM,US=pickle.load(open('m3.pkl','rb')); _l=lambda n:n.replace('Landgraviado','Landgraviato'); NM={k:_l(n) for k,n in NM.items()}; US={_l(n):v for n,v in US.items()}; F,E=pickle.load(open(B33+'bloco.pkl','rb')); ER={**pickle.load(open('/home/user/b31/eras.pkl','rb')),**pickle.load(open('/home/user/b32/eras.pkl','rb')),**pickle.load(open('/home/user/b33/eras.pkl','rb')),**pickle.load(open('/home/user/b34/eras.pkl','rb')),**pickle.load(open('/home/user/b35/eras.pkl','rb')),**pickle.load(open('/home/user/b36/eras.pkl','rb')),**pickle.load(open('/home/user/b37/eras.pkl','rb')),**pickle.load(open('/home/user/b38/eras.pkl','rb')),**pickle.load(open(B33+'eras.pkl','rb')),**pickle.load(open('eras.pkl','rb'))}
ANOS=range(A,B1+1); LT=json.load(open('/home/user/paises-do-mundo/android/app/src/main/assets/leaders.json'))['t']
FI={l.split('|')[0]:l.rstrip('\n').split('|')[1:] for l in open('fichas40.txt') if l.strip() and l[0]!='#'}
FT={'Sich de Zaporíjia (sob proteção do Canato da Crimeia)':'Estado vassalo','Avinhão e Condado Venaissino (ocupação francesa)':'Ocupação militar','Hetmanato Cossaco (sob suserania russa)':'Estado vassalo','Sich de Zaporíjia (protetorado russo)':'Estado vassalo','Avinhão e Condado Venaissino (Estados Papais)':'Domínio','República de Mulhouse (associada à Confederação Suíça)':'República','Harakbut':'Povos indígenas'}|dict.fromkeys(['Gran Chaco (qom, wichís, pilagás e outros povos)','Mashco Piro','Yaminawá','Yine'],'Povos indígenas')|dict.fromkeys(['Andegerebenha','Yawarawarka','Eyaq',"Kwakwaka'wakw",'Missouri','Oto','Wichita'],'Povos indígenas')|{'Cidade Livre de Danzig (sob proteção francesa)':'Cidade livre','Estados hauçás':'Reinos','Estados sikhs de Malwa':'Principados','Sultanato de Bagirmi':'Sultanato','Império Rozvi':'Império','Império de Kanem-Bornu':'Império','República de Uriankhai':'República','Sultanato de Bagirmi (protetorado francês)':'Protetorado','Sultanato de Wadai':'Sultanato','Tuaregues':'Povos independentes','Bagirmi (domínio de Rabih)': 'Estado vassalo', 'Califado de Sokoto': 'Califado', 'Canato de Kalat': 'Canato', 'Clãs somalis': 'Povos independentes', 'Estado de Tippu Tip (Utetera)': 'Estado de comerciantes', 'Estados de Borgu': 'Reinos', 'Império Luba': 'Império', 'Império Lunda': 'Império', 'Império Tuculor': 'Império', 'Império de Kong': 'Império', 'Oromos': 'Povos independentes', 'Puelmapu (mapuches, ranqueles e tehuelches)': 'Povos indígenas', 'Reino Kuba': 'Reino', 'Reino Lozi (Barotselândia)': 'Reino', 'Reino Tio (Anziku)': 'Reino', 'Reino Yeke (Garanganze)': 'Reino', 'Reino de Ankole': 'Reino', 'Reino de Buganda': 'Reino', 'Reino de Bunyoro': 'Reino', 'Reino de Kazembe': 'Reino', 'Reino de Ruanda': 'Reino', 'Reino do Benim': 'Reino', 'Reino do Daomé': 'Reino', 'Reinos mossis': 'Reinos', 'Sultanato de Bagirmi (tributário do Wadai)': 'Sultanato tributário', 'Wallmapu (mapuches independentes)': 'Povos indígenas'}|{'Reino de Kaabu':'Reino','Reino do Congo':'Reino','Território Indígena (cherokees, creeks, choctaws, chickasaws, seminoles e outros)':'Território autônomo','Território do Noroeste (licença da Cia. da Baía de Hudson)':'Território'}|dict.fromkeys("""Aaniiih;Arapaho;Assiniboines;Barasano/Panenoá;Bora;Cheyennes;Chiricahua;Crows;Dyo'xaiya-o-Ivo'tsa (Okaina);Flathead;Féénemɨnaa;Gurindji;Jicarilla;Juhup-Yuju/Yuhupdëh;Kansa;Kichwa del Río Napo;Kiowa;Lakotas (tetons);Miranha;Muina Murui / Murui-Muinanɨ;Ojíbuas;Paiutes do norte;Paiutes do sul;Papago;Pawnees;Pima;Pés-Pretos;Shoshones;T'atsaot'ine;Tanimuka;Utes;Warlpiri;Yuma;Ainus;Dakotas (santees);Eduria (Taiwano);Iowa;Kalapuya;Magüta (ticunas);Mandan;Mangarayi;Nawa;Ngandi;Nonuya;Walimanai (Baniwa);Wuningangk;Yankuntjatjara;Yanyuwa;kòréβahώ (korebaju/Koreguaje)""".split(';'),'Povos indígenas')|{'Império de Oió': 'Império', 'Reino de Ladakh (dinastia Namgyal)': 'Reino', 'Reinos rajputes (tributários dos maratas)': 'Reinos tributários', 'Sultanato Funje': 'Sultanato'}|dict.fromkeys("""Anggamudi;Antakarinja;Arabana;Arrernte;Bakanh;Bidwell;Biri;Bularnu;Bundjalung;Caddo;Darumbal;Dhirari;Dja Dja Wurrung;Djirbalngan;Doolboong/Miriwoong;Dyungungoo (Gubbi Gubbi);Fox;Ganggalida;Gangulu;Garingbal;Giraiwurung;Gugu-Badhun;Gunditjmara;Gungabula;Guwinmal;Ho-Chunks (winnebagos);Illinois (illiniwek);Jardwadjali;Jaru;Kaantju;Kalkadoon;Karangura;Kaurna Pangkarra;Kija;Kokatha;Kooma;Kukatja;Kullilla;Kunja;Kurtjar;Lamalama;Luritja;Luthigh;Mardu;Mayi-Kutuna;Menomini;Muruwari;Nakako;Nakotas (yanktons);Narangga;Nawu;Ngamini;Ngarigo;Ngarinyin;Ngarluma;Ngarrindjeri;Ngarti;Ngatatjara;Nguburinji;Ngurraiillam;Nukunu;Nyawaygi;Omaha;Osages;Peramangk;Pintupi;Pirlatapa;Pitjantjatjara;Punuba;Quapaw;Taungurung;Waka Waka;Wakabunga;Wakaya;Wangkamana;Wangkangurru;Wangkumara;Wathaurong;Wergaia;Wik;Yalarrnga;Yanda;Yandruwandha;Yarluyandi;Yinhawangka""".split(';'),'Povos indígenas')   # nomes do app sem ficha de governo
def junta(d):
    o=[]
    for y,v in sorted(d.items()):
        if v is None: continue
        if o and o[-1][1]==y-1 and o[-1][2]==v: o[-1][1]=y
        else: o.append([y,y,v])
    return o
def cola(a,b):
    """segmentos deste bloco + os do seguinte; o que continua igual vira um só"""
    o=[list(x) for x in a or []]
    for x in b or []:
        if o and o[-1][1]==x[0]-1 and o[-1][2]==x[2]: o[-1][1]=x[1]
        else: o.append(list(x))
    return o
# ---- territórios do bloco seguinte que já existiam: primeiro ano em 31/dez
DESDE={}; vistos=set()
B=[]
for f in F:
    k=f['e'][2:]
    if f['e'][:2]=='b-' and k in DESDE and f['y0']==B1+1: f=dict(f,y0=DESDE[k]); vistos.add(k)
    B.append(dict(f))
# ---- acertos deste bloco que valem também nos anos seguintes
from shapely.geometry import box
def muda(nome,a,b,fora):
    """de a a b, tira uma área das formas de um país"""
    e='c-'+nome; n=0
    for f in list(B):
        if f['e']!=e or f['z'] or f['y1']<a or f['y0']>b: continue
        g=f['g'].difference(fora)
        if g.equals(f['g']): continue
        for y0,y1 in ((f['y0'],a-1),(b+1,f['y1'])):
            if y0<=y1: B.append(dict(f,y0=y0,y1=y1))
        f.update(y0=max(a,f['y0']),y1=min(b,f['y1']),g=g); n+=1
    assert n,nome
from shapely.ops import unary_union
def em(e,y): return next((f for f in B if f['e']==e and not f['z'] and f['y0']<=y<=f['y1']),None)
def passa(area,de,ponto,a,b):
    """de a a b, a área sai do país `de` e entra no que governa o ponto"""
    from shapely.geometry import Point
    muda(de,a,b,area); p=Point(ponto); n=0
    for f in list(B):
        if f['z'] or f['e'][:2]!='c-' or f['y1']<a or f['y0']>b or not f['g'].contains(p): continue
        for y0,y1 in ((f['y0'],a-1),(b+1,f['y1'])):
            if y0<=y1: B.append(dict(f,y0=y0,y1=y1))
        f.update(y0=max(a,f['y0']),y1=min(b,f['y1']),g=unary_union([f['g'],area.buffer(.002)])); n+=1
    assert n
from shapely.geometry import MultiPolygon
def _p(g): return unary_union([p for p in getattr(g,'geoms',[g]) if p.geom_type in('Polygon','MultiPolygon')])
_n=lambda x,y,z=None:unary_union([f['g'].buffer(0) for f in F3 if NM[f['e']]==x and f['y0']<=y<=f['y1'] and (z is None or bool(f['z'])==z)])
def comum(nome,e,y,cx=None):
    """o que em 1749 era de `nome` e que o bloco seguinte dava ao país `e` no ano y"""
    g=_n(nome,B1).intersection(em(e,y)['g'].buffer(0)); g=g.intersection(cx) if cx is not None else g
    g=_p(g.buffer(-.01).buffer(.012)); print('acerto',nome,'<-',e,round(g.area,2),[round(v,1) for v in g.bounds]); return g
def troca(area,de,para,a,b):
    """como passa(), também para formas de zona: de a a b a área sai de `de` e entra em `para`"""
    from shapely.geometry import Point
    for e_,op in((de,lambda g:g.difference(area)),(para,lambda g:unary_union([g,area.buffer(.002)]))):
        n=0
        for f in list(B):
            if f['e']!='c-'+e_ or f['y1']<a or f['y0']>b or (e_==de and not f['g'].intersects(area)) or (e_==para and f['g'].distance(area)>.05): continue
            g=_p(op(f['g'].buffer(0)))
            for y0,y1 in ((f['y0'],a-1),(b+1,f['y1'])):
                if y0<=y1: B.append(dict(f,y0=y0,y1=y1))
            f.update(y0=max(a,f['y0']),y1=min(b,f['y1']),g=g); n+=1
        assert n,(e_,a,b)
# situações deste bloco que seguem depois de 1749 (o bloco seguinte não as tinha): {nome: último ano em 31/dez}
ESTENDE={}
from shapely.geometry import Point
SAVO=pickle.load(open('savo.pkl','rb')); PRES=pickle.load(open('presidi.pkl','rb'))
# Ilhas da Baía: os blocos seguintes as davam à Grã-Bretanha de 1750 a 1781 (linha do OpenHistoricalMap); a guarnição foi de 1742 a 1749 (artigo Roatán) e a volta só com a guerra de 1779
BAI=_p(unary_union([f['g'].buffer(0) for f in B if f['e']=='c-ilhas-da-baia-britanicas'])); GUA_=next(f['g'] for f in B if f['e']=='c-capitania-geral-da-guatemala-espanha' and f['y0']<=1755<=f['y1']).representative_point()
passa(BAI,'ilhas-da-baia-britanicas',(GUA_.x,GUA_.y),1750,1778); B=[f for f in B if not (f['e']=='c-ilhas-da-baia-britanicas' and f['g'].area<1e-6)]
# Kehl era de Baden desde 1698 (artigo Kehl); os blocos seguintes a davam à Áustria e aos Estados menores
KEH=box(7.7,48.5,7.9,48.64).intersection(Point(7.83,48.57).buffer(.075)).difference(em('c-reino-da-franca',1755)['g'].buffer(0)); KEH=KEH.intersection(em('c-monarquia-de-habsburgo',1755)['g'].buffer(0)); passa(KEH,'monarquia-de-habsburgo',(8.2,48.86),1750,1796); passa(KEH,'estados-menores-do-sacro-imperio-condados-abadias-cidades-e-cavaleiros',(8.2,48.86),1797,1802)
# Olavinlinna (Nyslott) e arredores: russos desde 1743 (Treaty of Åbo)
passa(SAVO,'suecia',(28.75,60.71),1750,1807)
for f in list(F3):
    n=NM[f['e']]
    if n in ESTENDE and f['y1']==B1:
        if not f['z']:   # fundo do país: só o que sobra depois das zonas desenhadas por cima em 1749
            f=dict(f,g=_p(f['g'].buffer(0).difference(unary_union([h['g'].buffer(0) for h in F3 if h['z'] and h['y0']<=B1<=h['y1']])).buffer(-.02).buffer(.02)))
        F3.append(dict(f,y0=B1+1,y1=ESTENDE[n],z=1)); b=ESTENDE.pop(n); print('estende',n,'até',b,[round(v,1) for v in f['g'].bounds],round(f['g'].area,1))
        for h in list(B):   # outra zona por cima da mesma terra: perde esta parte
            if not h['z'] or h['y1']<=B1 or h['y0']>b or not h['g'].intersects(f['g']): continue
            g=h['g'].buffer(0).difference(f['g'].buffer(0))
            if g.area>h['g'].area-1e-3: continue
            print('zona cortada',n,'<-',h['e'],h['y0'],h['y1'],round(h['g'].area-g.area,2))
            if h['y1']>b: B.append(dict(h,y0=b+1))
            if g.area<.02: B=[x for x in B if x is not h]
            else: h.update(y1=min(b,h['y1']),g=g)
assert not ESTENDE,ESTENDE
assert vistos==set(DESDE),set(DESDE)-vistos
E={k:dict(v) for k,v in E.items()}; de31={v['nomes'][-1][2]:k for k,v in E.items() if k[:2]=='c-'}
# ---- a divisão do mundo: só formas de algum ano em que o chão difere do mapa atual
chave={n:k for k,n in NM.items()}; usados=set(); semt=set(); antigos=[]
def ent(n):
    e=de31.get(n) or 'c-'+chave[n][2:]; assert e not in E or E[e]['nomes'][-1][2]==n,(e,n); return e
for f in F3:
    n=NM[f['e']]
    if f['y0']>B1 or any(y in US[n] for y in range(f['y0'],f['y1']+1)): B.append(dict({k:f[k] for k in 'y0 y1 c f g z'.split()},e=ent(n))); usados.add(n)
# Estado dos Presídios (Orbetello, Porto Ercole, Talamone e Porto Longone): de Nápoles de 1735 a 1801 (artigo State of the Presidi); a divisão o dava à Toscana, e Porto Longone a Piombino
PN='Estado dos Presídios (Nápoles)'; B.append(dict(y0=1735,y1=1800,c=0,z=1,e='c-estado-dos-presidios-napoles',g=PRES,f='Natural Earth 10m + State of the Presidi (Wikipedia)'))
# arquipélago indonésio depois de 1749 (arquipelago.py): os blocos seguintes davam as ilhas inteiras à Holanda, ou ao sultanato de Banjar em Bornéu
import arquipelago as arq,unicodedata,shapely
from mundo import carrega_ne
_slug=lambda n:'c-'+re.sub('[^a-z0-9]+','-',unicodedata.normalize('NFKD',n.lower()).encode('ascii','ignore').decode()).strip('-')
_LIV=('c-indias-orientais-holandesas','c-sultanato-de-banjar'); _IDN=dict(carrega_ne())['IDN']; ARQ={}; PROPRIA=[]
for n,a,b,g,f in arq.donos(arq.celulas(_IDN)):
    if b<=B1: continue
    a=max(a,B1+1)
    if n in('Sultanato de Palembang','Sultanato de Banjar'):   # já têm forma própria: a área passa a ela, logo abaixo
        PROPRIA.append((_slug(n),b,g)); continue
    S=[h for h in B if h['e'][:2]=='c-' and h['y0']<=b and h['y1']>=a and h['g'].intersects(g)]
    fora_=[h['g'].buffer(0) for h in S if h['z'] or not h['e'].startswith(_LIV)]
    g=_p(shapely.make_valid(g.difference(unary_union(fora_)) if fora_ else g).buffer(-.004).buffer(.004)); assert not g.is_empty,n
    if n not in chave: chave[n]=_slug(n); NM[chave[n]]=n; US[n]=[]
    US[n]=sorted({*US[n],*range(a,b+1)}); usados.add(n); B.append(dict(y0=a,y1=b,c=0,z=1,e=ent(n),g=g,f=f+' (linha pelas cidades)')); ARQ[n]=max(ARQ.get(n,0),b)
    if fora_: print('arquipélago',n,a,b,'fora:',sorted({h['e'] for h in S if h['z'] or not h['e'].startswith(_LIV)}))
print('arquipélago:',len(ARQ),'governos')
# Bangka (Palembang, até a cessão aos britânicos em 1812) e a faixa de Kotawaringin (Banjar): saem das formas holandesas e entram na do sultanato
for k_,u_,g_ in PROPRIA:
    for f in list(B):
        if f['z'] or f['y1']<=B1 or f['y0']>u_ or not(f['e']==k_ or f['e'].startswith(_LIV[0]) and f['g'].intersects(g_)): continue
        if f['y0']<=B1: B.append(dict(f,y1=B1))
        if f['y1']>u_: B.append(dict(f,y0=u_+1))
        q=f['g'].buffer(0); outros=unary_union([h['g'].buffer(0) for h in B if h['e'][:2]=='c-' and not h['z'] and h['e']!=k_ and not h['e'].startswith(_LIV[0]) and h['y0']<=u_ and h['y1']>B1 and h['g'].intersects(g_)])
        f.update(y0=max(f['y0'],B1+1),y1=min(f['y1'],u_),g=_p(unary_union([q,g_.difference(outros)]) if f['e']==k_ else q.difference(g_)))
# Nova Guiné ocidental: a Holanda reclamou em 1828, mas os primeiros postos são de 1898 (artigo Dutch New Guinea); até lá governavam os povos papuas
_pp=next(f for f in B if f['e']=='c-povos-papuas' and f['y1']==1827 and not f['z']); B.append(dict(_pp,y0=1828,y1=1897,c=0,z=1,f=_pp['f']+' + Dutch New Guinea (Wikipedia)',g=_p(_pp['g'].buffer(0).intersection(_IDN)))); ARQ['Povos papuas']=1897
# corredor que o traçado de Puelmapu abria até o Paraná: Rosário, San Nicolás e o sul de Entre Ríos nunca saíram das províncias
PU='puelmapu-mapuches-ranqueles-e-tehuelches'; from shapely.geometry import Polygon,Point
RP=[(-60.7,-31.8),(-60.6,-32.5),(-60.55,-32.95),(-60.2,-33.3),(-59.6,-33.65),(-59.2,-33.9)]
def solta(area,de,ponto,a,b):
    """como passa(), mas onde o vizinho não tem forma própria basta tirar a área: o mapa atual já dá essa terra a ele"""
    p=Point(ponto); viz=[y for y in range(a,b+1) if any(not f['z'] and f['e'][:2]=='c-' and f['e']!='c-'+de and f['y0']<=y<=f['y1'] and f['g'].contains(p) for f in B)]
    if viz: assert len(viz)==b-a+1,viz; passa(area,de,ponto,a,b)
    else: muda(de,a,b,area)
solta(Polygon(RP+[(-59.0,-31.8)]),PU,(-59.0,-32.6),A,B1)
solta(Polygon([(-62.0,-31.8),(-60.7,-31.8),(-60.6,-32.5),(-60.55,-32.95),(-60.25,-33.28),(-61.0,-33.75),(-61.5,-33.75),(-62.1,-33.3)]),PU,(-60.75,-32.95),A,B1)
solta(Polygon([(-60.25,-33.28),(-59.6,-33.65),(-59.2,-33.9),(-60.2,-34.45),(-60.9,-34.3),(-61.0,-33.75)]),PU,(-60.0,-33.75),A,B1)
# ---- pedaços isolados dentro de outro país que eram sobra de recorte, não território (ilhas.py os acha): passam ao governo em volta
def engole(pt,viz,a,b,maxg=3.0):
    """de a a b, o pedaço solto que contém pt passa a quem governa viz"""
    from shapely.geometry import Point
    p,v=Point(pt),Point(viz); feito=set(); quem=set()
    for y in range(a,b+1):
        S=[f for f in B if f['e'][:2]=='c-' and f['y0']<=y<=f['y1']]; topo=lambda q:max((f for f in S if f['g'].contains(q)),key=lambda f:bool(f['z']),default=None)
        d,r=topo(p),topo(v)
        if d is None or r is None or d is r or d['e']==r['e']: continue
        k=(id(d),id(r))
        if k in feito: continue
        furo=next((Polygon(i) for q in getattr(r['g'],'geoms',[r['g']]) for i in q.interiors if Polygon(i).contains(p)),None) if r['z'] else None
        g=furo or next(q for q in getattr(d['g'].buffer(0),'geoms',[d['g'].buffer(0)]) if q.contains(p))
        if g.area>=maxg: continue   # ligado ao resto do país: não é sobra
        y0,y1=max(a,d['y0'],r['y0'],y),min(b,d['y1'],r['y1'])
        for f,op in(((d,lambda q:q.difference(g)),) if not furo else ())+((r,lambda q:unary_union([q,g.buffer(.004)])),):
            for m,n in((f['y0'],y0-1),(y1+1,f['y1'])):
                if m<=n: B.append(dict(f,y0=m,y1=n))
            f.update(y0=y0,y1=y1,g=_p(op(f['g'].buffer(0))))
        feito.add((id(d),id(r))); quem.add((d['e'],r['e']))
    assert quem,pt; print('engole',pt,sorted(quem))
engole((63.38,45.98),(62.7,46.0),A,1846)          # Baikonur é arrendada à Rússia desde 1994: a linha de hoje tinha entrado no mapa antigo
engole((-55.19,-31.16),(-55.6,-31.35),A,1800)     # fronteira do Brasil com o Uruguai
engole((-87.8,41.71),(-87.86,41.12),A,1802)       # Chicago: terra dos potawatomis até o forte Dearborn (1803)
engole((68.72,39.99),(68.72,39.6),A,1860); engole((69.29,40.46),(69.29,40.7),A,1860)
engole((105.56,14.71),(105.2,14.9),A,1814); engole((105.54,15.36),(105.0,15.3),A,1814)
engole((19.23,42.85),(19.6,43.1),A,1795)   # de 1796 em diante (Martinići e Krusi) a área já é do Montenegro
fora=lambda n,y:min((abs(z-y),z) for z in ER if n in ER[z])[1]; por={}
for n in sorted(usados):
    e=ent(n); x=E.get(e); an=sorted({y for f in B if f['e']==e for y in range(f['y0'],f['y1']+1) if y<=B1 or not x})
    if n in FI:
        t,sit,b,art=FI[n]; band={y:next((ER[y][m][0] for m in b[1:].split('/') if m in ER[y]),None) if b[0]=='=' else b for y in an}; assert all(band.values()),(n,band)
        v=dict(nomes=[[-9999,9999,n]],sit=sit,fontes=['Wikipedia: '+art],band=junta(band),t=junta({y:t for y in an}),forma=None)
    elif x and not any(n in ER[z] for z in ER):   # nome criado num bloco seguinte: vale a ficha de lá, com o valor do primeiro ano
        v=dict(nomes=[[-9999,9999,n]],sit=x['sit'],fontes=list(x['fontes']),forma=None,**{k:junta({y:x[k][0][2] for y in an}) for k in('band','t','dono') if x.get(k)}); antigos.append(n)
    else:
        w={y:ER[y].get(n) or ER[fora(n,y)][n] for y in an}; l=LT.get(n,[]); t={}
        for y in an:
            q=min(l,key=lambda s:max(s[0]-y,y-s[1],0),default=None)
            if q: t[y]=q[2]
        if not t: t={y:FT[n] for y in an} if n in FT else semt.add(n) or {}
        v=dict(nomes=[[-9999,9999,n]],sit='',dono=junta({y:x_[1] for y,x_ in w.items()}),fontes=['nome, bandeira e governo do mapa atual do app'],band=junta({y:x_[0] for y,x_ in w.items()}),t=junta(t),forma=None)
    if x and len(x['nomes'])>1: v['nomes']=[list(q) for q in x['nomes']]   # um território, vários nomes ao longo do tempo
    if x:
        for q in(x,v):
            if n in FI and not q.get('dono',1): del q['dono']   # sem dono no mapa do app: vale a situação escrita
        if ('dono' in x)!=('dono' in v):   # um lado com situação escrita, o outro com dono do mapa do app
            for q in(x,v):
                if 'dono' not in q: q['dono']=[[a,b,q['sit']] for a,b,_ in q['t']]
        for k in('band','t','dono'):
            if k in v: v[k]=cola(v[k],x.get(k))
        for k in('l','c','lp','r'):
            if k in x: v[k]=x[k]
        if n in FI: v['sit']=x['sit'] if n in FI and x['sit']==FI[n][1] else FI[n][1]
        v['fontes']=list(dict.fromkeys(v['fontes']+x['fontes']))
    E[e]=v; por[n]=v
for n,b in ARQ.items():   # o que segue depois do último ano que a ficha tinha
    v=por.get(n) or E[_slug(n)]
    for q in('band','t','dono','r'):
        if v.get(q) and v[q][-1][1]<b: v[q][-1]=[v[q][-1][0],b,v[q][-1][2]]
NA_=E['c-reino-de-napoles']; E['c-estado-dos-presidios-napoles']=por[PN]=dict(nomes=[[-9999,9999,PN]],sit='praças da costa toscana e de Elba (Orbetello, Porto Ercole, Talamone e Porto Longone), guarnecidas pelo Reino de Nápoles',fontes=['Wikipedia: State of the Presidi'],band=[[max(a,1735),min(b,1800),v] for a,b,v in NA_['band'] if a<=1800 and b>=1735],t=[[1735,1800,'Domínio']],r=[[1735,1800,'Cristianismo católico']],forma=None)
# ---- líderes e religião dos territórios novos
L={}
for l in open('lideres40.txt'):
    if l[0]=='#': continue
    n,a,b,q,c,art=l.rstrip('\n').split('|')
    for k,v in(('l',q),('c',c),('lp','|en:'+art)): L.setdefault(n,{}).setdefault(k,[]).append([int(a),int(b),v])
for n,d in L.items():
    for k,v in d.items(): por[n][k]=cola(v,por[n].get(k))
rel={}
for a in ('/home/user/b38/religiao38.txt',B33+'religiao39.txt','religiao40.txt'):   # a do bloco seguinte vale também para os nomes que já existiam
    for l in open(a):
        if l[0]=='#': continue
        r,N=l.rstrip('\n').split('|')
        for n in re.split(r';(?! )',N):
            assert n in por or a[0]=='/',n
            if n in por: rel[n]=r
for n,r in rel.items(): por[n]['r']=cola([[A,max(B1,por[n]['t'][-1][1]) if not por[n].get('r') else B1,r]],por[n].get('r'))
print('sem forma de Estado',sorted(semt)); vivos={f['e'] for f in B}; assert vivos<=set(E); E={k:v for k,v in E.items() if k in vivos}
print('fichas do bloco seguinte:',antigos); print('fichas que continuam depois de 1749:',len([n for n in usados if n in de31]))
# ---- terras sem limite combinado (desertos, tribos, povos, emirados): linha solta até 1918; finaliza.py mantém firme o trecho que segue uma fronteira conhecida
SOLTAS=re.compile(r"^(Povos |Tribos |Clãs |Chefaturas |Tuaregues|Tuat|Emirados? (de Adrar|mouros|de Négede|de Jabal|de Asir)|Imamato do Iêmen|Sultanatos? (do Sul da Arábia|de Ili|dos Majeerteen|de Hobyo|de Sulu)|Estados (da Trégua|Shan|Karenni)|Karategin|Shughnan|Pamir|Cafiristão|Áreas tribais|Kuwait|Jarais|Sacalavas|Maguindanao|Reino Pondo|Xhosas|Puelmapu|Wallmapu|Gran Chaco|Mashco|Yaminawa|Yine|Chan Santa|Contestado|Rio de Oro|Comancheria|Quirguizes|Canatos uzbeques|Principado de Candaar|Kharan|Imamato do Cáucaso|Tihama|Cabília|Emirado de Abd|Fezzan|Namas|Transorânia|Faixa do Nueces|Hereros|Reinos|Reino dos makololos|Zhuz|Baixo Syr|Médio Syr|Canato de (Kokand|Khiva)|Emirado de Bukhara|Circássia|Império Sikh|Ilhas Andamão)")
SOLTAS2=re.compile(r"^(Al-Hasa|Assam|Betsimi|Chechênia|Horda de Bukey|Muang Phuan|Colúmbia|Território do Noroeste \(postos|Nova Caledônia|Reino (Ahom|de (Cachar|Jaintia|Siquim|Vientiane|Manipur|Lombok|Ladakh)|Merina|Zulu|Basoto|Mosquito|Tonga)|Manipur|Império Durrani|Emirado de (Diriyah|Herat)|Négede|Ha'il|Afeganistão|Sudão Egípcio|Sultanato Funje|Suazilândia|Xeicados|Baltistão|Canatos? cazaq|Sultanato de Banjar|Cáucaso do Norte|Transvaal|Império de Oió|Reinos rajputes|Amirados do Sind)")   # só até 1799
IND={e for e,v in E.items() if any(x[2]=='Povos indígenas' for x in v.get('t',[]))}   # terras de povos indígenas: nunca tiveram linha combinada
for f in B:
    if f['c']==2 and f['e'][:2]=='c-' and (f['y0']<=1918 and f['e'] in IND or f['y1']<=B1 and SOLTAS2.match(E[f['e']]['nomes'][-1][2])): f['c']=0
q=0
for f in B:
    if f['y0']<=1918 and f['c']==2 and f['e'][:2]=='c-' and SOLTAS.match(E[f['e']]['nomes'][-1][2]): f['c']=0; q+=1
# de onde veio a linha, quando não é do Natural Earth nem do OpenHistoricalMap
CLIO=re.compile(r'^(Emirado de (Négede|Jabal Shammar)|Reino Merina|Principado da Bulgária|Rumélia Oriental|Império Sikh|Imamato do Cáucaso)')
for f in B:
    if f['y0']<=1899 and f['f'].startswith('Natural Earth') and CLIO.match(E[f['e']]['nomes'][-1][2]): f['f']+=' + Cliopatria'
print('linha solta em mais',q,'formas')
# religião: os blocos anteriores só a escreviam a partir do ano em que o nome tinha entrado na lista; vale desde o primeiro ano do território
k=0
for v in E.values():
    if v.get('r') and v.get('t'):
        a=min(q[0] for q in v['t'])
        if v['r'][0][0]>a and a>=A: v['r'][0]=[a,*v['r'][0][1:]]; k+=1
print('religião estendida para trás em',k,'territórios')
pickle.dump((B,E),open('bloco.pkl','wb')); print(len(B),'formas',len(E),'entidades')
