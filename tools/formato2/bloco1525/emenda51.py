"""m3.pkl (divisão do mundo 1525-1549 + zonas) + bloco 1550-2026 -> bloco.pkl; bandeira, dono e forma de Estado por ano"""
import pickle,json,re,unicodedata
A,B1=1525,1549; B33='/home/user/b50/'
F3,NM,US=pickle.load(open('m3.pkl','rb')); _l=lambda n:n.replace('Landgraviado','Landgraviato'); NM={k:_l(n) for k,n in NM.items()}; US={_l(n):v for n,v in US.items()}; F,E=pickle.load(open(B33+'bloco.pkl','rb')); ER={**pickle.load(open('/home/user/b31/eras.pkl','rb')),**pickle.load(open('/home/user/b32/eras.pkl','rb')),**pickle.load(open('/home/user/b33/eras.pkl','rb')),**pickle.load(open('/home/user/b34/eras.pkl','rb')),**pickle.load(open('/home/user/b35/eras.pkl','rb')),**pickle.load(open('/home/user/b36/eras.pkl','rb')),**pickle.load(open('/home/user/b37/eras.pkl','rb')),**pickle.load(open('/home/user/b38/eras.pkl','rb')),**pickle.load(open('/home/user/b39/eras.pkl','rb')),**pickle.load(open('/home/user/b40/eras.pkl','rb')),**pickle.load(open('/home/user/b41/eras.pkl','rb')),**pickle.load(open('/home/user/b42/eras.pkl','rb')),**pickle.load(open('/home/user/b43/eras.pkl','rb')),**pickle.load(open('eras.pkl','rb'))}
ANOS=range(A,B1+1); LT=json.load(open('/home/user/paises-do-mundo/android/app/src/main/assets/leaders.json'))['t']
FI={l.split('|')[0]:l.rstrip('\n').split('|')[1:] for l in open('fichas51.txt') if l.strip() and l[0]!='#'}
FT={'Matsigenka':'Povos indígenas','Mirning':'Povos indígenas','Tekohá (guaranis)':'Povos indígenas','Wirangu':'Povos indígenas','Império do Mali':'Império','Sultanato de Adal':'Sultanato','Sultanato de Berar':'Sultanato','Império Songai':'Império','Reino de Mutapa':'Reino','Sultanato de Ahmadnagar':'Sultanato','Sultanato de Bidar':'Sultanato',**dict.fromkeys(['Eries','Esse ejja','Inikana/Kukama Kukamiria/Kokama','Pacahuara','Povos da Sibéria (evenques, iacutos, samoiedos e outros)'],'Povos indígenas'),'Reino de Butua (Torwa)':'Reino','Reino do Ndongo':'Reino','Itelmenes':'Povos indígenas','Natchez':'Povos indígenas','Navajos':'Povos indígenas','Sich de Zaporíjia (condomínio russo-polonês)':'Estado vassalo','Sultanato de Bijapur':'Sultanato','Canato Cazaque':'Canato','Karijona':'Povos indígenas','Yurí':'Povos indígenas','Sich de Zaporíjia (sob proteção do Canato da Crimeia)':'Estado vassalo','Avinhão e Condado Venaissino (ocupação francesa)':'Ocupação militar','Hetmanato Cossaco (sob suserania russa)':'Estado vassalo','Sich de Zaporíjia (protetorado russo)':'Estado vassalo','Avinhão e Condado Venaissino (Estados Papais)':'Domínio','República de Mulhouse (associada à Confederação Suíça)':'República','Harakbut':'Povos indígenas'}|dict.fromkeys(['Gran Chaco (qom, wichís, pilagás e outros povos)','Mashco Piro','Yaminawá','Yine'],'Povos indígenas')|dict.fromkeys(['Andegerebenha','Yawarawarka','Eyaq',"Kwakwaka'wakw",'Missouri','Oto','Wichita'],'Povos indígenas')|{'Cidade Livre de Danzig (sob proteção francesa)':'Cidade livre','Estados hauçás':'Reinos','Estados sikhs de Malwa':'Principados','Sultanato de Bagirmi':'Sultanato','Império Rozvi':'Império','Império de Kanem-Bornu':'Império','República de Uriankhai':'República','Sultanato de Bagirmi (protetorado francês)':'Protetorado','Sultanato de Wadai':'Sultanato','Tuaregues':'Povos independentes','Bagirmi (domínio de Rabih)': 'Estado vassalo', 'Califado de Sokoto': 'Califado', 'Canato de Kalat': 'Canato', 'Clãs somalis': 'Povos independentes', 'Estado de Tippu Tip (Utetera)': 'Estado de comerciantes', 'Estados de Borgu': 'Reinos', 'Império Luba': 'Império', 'Império Lunda': 'Império', 'Império Tuculor': 'Império', 'Império de Kong': 'Império', 'Oromos': 'Povos independentes', 'Puelmapu (mapuches, ranqueles e tehuelches)': 'Povos indígenas', 'Reino Kuba': 'Reino', 'Reino Lozi (Barotselândia)': 'Reino', 'Reino Tio (Anziku)': 'Reino', 'Reino Yeke (Garanganze)': 'Reino', 'Reino de Ankole': 'Reino', 'Reino de Buganda': 'Reino', 'Reino de Bunyoro': 'Reino', 'Reino de Kazembe': 'Reino', 'Reino de Ruanda': 'Reino', 'Reino do Benim': 'Reino', 'Reino do Daomé': 'Reino', 'Reinos mossis': 'Reinos', 'Sultanato de Bagirmi (tributário do Wadai)': 'Sultanato tributário', 'Wallmapu (mapuches independentes)': 'Povos indígenas'}|{'Reino de Kaabu':'Reino','Reino do Congo':'Reino','Território Indígena (cherokees, creeks, choctaws, chickasaws, seminoles e outros)':'Território autônomo','Território do Noroeste (licença da Cia. da Baía de Hudson)':'Território'}|dict.fromkeys("""Aaniiih;Arapaho;Assiniboines;Barasano/Panenoá;Bora;Cheyennes;Chiricahua;Crows;Dyo'xaiya-o-Ivo'tsa (Okaina);Flathead;Féénemɨnaa;Gurindji;Jicarilla;Juhup-Yuju/Yuhupdëh;Kansa;Kichwa del Río Napo;Kiowa;Lakotas (tetons);Miranha;Muina Murui / Murui-Muinanɨ;Ojíbuas;Paiutes do norte;Paiutes do sul;Papago;Pawnees;Pima;Pés-Pretos;Shoshones;T'atsaot'ine;Tanimuka;Utes;Warlpiri;Yuma;Ainus;Dakotas (santees);Eduria (Taiwano);Iowa;Kalapuya;Magüta (ticunas);Mandan;Mangarayi;Nawa;Ngandi;Nonuya;Walimanai (Baniwa);Wuningangk;Yankuntjatjara;Yanyuwa;kòréβahώ (korebaju/Koreguaje)""".split(';'),'Povos indígenas')|{'Império de Oió': 'Império', 'Reino de Ladakh (dinastia Namgyal)': 'Reino', 'Reinos rajputes (tributários dos maratas)': 'Reinos tributários', 'Sultanato Funje': 'Sultanato'}|dict.fromkeys("""Anggamudi;Antakarinja;Arabana;Arrernte;Bakanh;Bidwell;Biri;Bularnu;Bundjalung;Caddo;Darumbal;Dhirari;Dja Dja Wurrung;Djirbalngan;Doolboong/Miriwoong;Dyungungoo (Gubbi Gubbi);Fox;Ganggalida;Gangulu;Garingbal;Giraiwurung;Gugu-Badhun;Gunditjmara;Gungabula;Guwinmal;Ho-Chunks (winnebagos);Illinois (illiniwek);Jardwadjali;Jaru;Kaantju;Kalkadoon;Karangura;Kaurna Pangkarra;Kija;Kokatha;Kooma;Kukatja;Kullilla;Kunja;Kurtjar;Lamalama;Luritja;Luthigh;Mardu;Mayi-Kutuna;Menomini;Muruwari;Nakako;Nakotas (yanktons);Narangga;Nawu;Ngamini;Ngarigo;Ngarinyin;Ngarluma;Ngarrindjeri;Ngarti;Ngatatjara;Nguburinji;Ngurraiillam;Nukunu;Nyawaygi;Omaha;Osages;Peramangk;Pintupi;Pirlatapa;Pitjantjatjara;Punuba;Quapaw;Taungurung;Waka Waka;Wakabunga;Wakaya;Wangkamana;Wangkangurru;Wangkumara;Wathaurong;Wergaia;Wik;Yalarrnga;Yanda;Yandruwandha;Yarluyandi;Yinhawangka""".split(';'),'Povos indígenas')   # nomes do app sem ficha de governo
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
# Constança já era cidade livre em 1525 (a divisão só a punha desde 1526)
if A==1525:
    _k=[f for f in F3 if NM[f['e']]=='Cidade Livre Imperial de Constança']; _g=_k[0]['g']
    for f in list(F3):
        if f['y0']<=1525<=f['y1'] and f is not _k[0] and NM[f['e']].startswith('Terras dos Habsburgo') and f['g'].intersects(_g):
            if f['y1']>1525: F3.append(dict(f,y0=1526))
            f.update(y1=1525,g=f['g'].difference(_g))
    min(_k,key=lambda f:f['y0'])['y0']=1525; US['Cidade Livre Imperial de Constança']=sorted({1525,*US['Cidade Livre Imperial de Constança']})
# ---- territórios do bloco seguinte que já existiam: primeiro ano em 31/dez
DESDE={'damao-diu':1535}; vistos=set()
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
    """o que no último ano do bloco era de `nome` e que o bloco seguinte dava ao país `e` no ano y"""
    g=_n(nome,B1).intersection(em(e,y)['g'].buffer(0)); g=g.intersection(cx) if cx is not None else g
    g=_p(g.buffer(-.01).buffer(.012)); print('acerto',nome,'<-',e,round(g.area,2),[round(v,1) for v in g.bounds]); return g
def muda_ze(nome,a,b,fora):
    """como muda(), também para formas de zona"""
    for f in list(B):
        if f['e']!='c-'+nome or f['y1']<a or f['y0']>b or not f['g'].intersects(fora): continue
        for y0,y1 in ((f['y0'],a-1),(b+1,f['y1'])):
            if y0<=y1: B.append(dict(f,y0=y0,y1=y1))
        f.update(y0=max(a,f['y0']),y1=min(b,f['y1']),g=_p(f['g'].buffer(0).difference(fora)))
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
# situações deste bloco que seguem depois de 1549 (o bloco seguinte não as tinha): {nome: último ano em 31/dez}
ESTENDE={}
from shapely.geometry import Point,Polygon
bola=lambda x,y,r:Point(x,y).buffer(r)
# ---- acertos nos blocos seguintes (1550 em diante) achados ao desenhar 1525-1549
nome=lambda f:E[f['e']]['nomes'][-1][2] if f['e'] in E else NM[f['e']]
def _parte(f,a,b):
    """limita a forma f aos anos a..b; o resto dos anos fica numa cópia igual"""
    for y0,y1 in ((f['y0'],a-1),(b+1,f['y1'])):
        if y0<=y1: B.append(dict(f,y0=y0,y1=y1))
    f.update(y0=max(a,f['y0']),y1=min(b,f['y1']))
def segue(area,ponto,a,b):
    """de a a b, a área passa ao governo que tem o ponto naquele ano (o vizinho certo), saindo de quem a tinha"""
    from shapely.geometry import Point
    P=Point(ponto); y=a; log=[]
    while y<=b:
        S=[f for f in B if f['e'][:2]=='c-' and f['y0']<=y<=f['y1'] and f['g'].intersects(area.union(P))]
        al=[f for f in S if not f['z'] and f['g'].contains(P)]; assert len(al)==1,(ponto,y,[nome(f) for f in al]); al=al[0]
        do=[f for f in S if f is not al and f['g'].buffer(0).intersection(area).area>1e-5]; y1=min([b,al['y1']]+[f['y1'] for f in do])
        for f in do: _parte(f,y,y1); f['g']=_p(f['g'].buffer(0).difference(area))
        _parte(al,y,y1); al['g']=_p(unary_union([al['g'].buffer(0),area.buffer(.002)])); log.append((y,y1,[nome(f) for f in do],nome(al))); y=y1+1
    print('segue',ponto,log[0],'...',log[-1])
from mundo import carrega_ne
NE_=dict(carrega_ne())
def da(area,novo,a,b,fonte):
    """de a a b, a área sai de quem a tinha e vira forma própria de `novo` (nome do mapa do app)"""
    for f in list(B):
        if f['e'][:2]!='c-' or f['y1']<a or f['y0']>b or f['g'].buffer(0).intersection(area).area<1e-5: continue
        _parte(f,a,b); f['g']=_p(f['g'].buffer(0).difference(area))
    B.append(dict(y0=a,y1=b,c=0,z=0,e=next(k for k,n in NM.items() if n==novo),g=area,f=fonte))
_m=lambda n:unary_union([f['g'].buffer(0) for f in F3 if NM[f['e']]==n and f['y0']<=B1<=f['y1']])
def vira(velho,novo,a,b):
    """de a a b, as formas de zona do território `velho` passam a ser do território `novo` (que existe neste bloco)"""
    e=next(k for k,n in NM.items() if n==novo); n=0
    for f in list(B):
        if f['e'][:2]=='c-' and f['z'] and f['y0']<=b and f['y1']>=a and nome(f)==velho: _parte(f,a,b); f['e']=e; n+=1
    assert n,velho; print('vira',velho,'->',novo,n)
for f in list(F3):
    n=NM[f['e']]
    if n in ESTENDE and f['y1']==B1:
        if not f['z']:   # fundo do país: só o que sobra depois das zonas desenhadas por cima no último ano do bloco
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
# ---- Arquipélago malaio: a Companhia Holandesa só tem Amboina em 1605 e Banda em 1621; Ternate é vassala desde 1683, Manado tem forte desde 1658
IOH_='Índias Orientais Holandesas'; BAS='Reinos e chefias do arquipélago malaio'; MOL='Sultanatos de Ternate e Tidore e seus tributários'
from shapely.geometry import box as _bx
MOLR=unary_union([_bx(119.6,-.12,125.5,2.2),_bx(126.8,-2.3,129.6,2.8),_bx(125.7,-4.1,131.4,-2.65),_bx(120.9,-1.9,123.7,-.5)])
def posto(y):
    """o que era de fato da Companhia dentro de MOLR no ano y"""
    l=([_bx(127.85,-3.85,128.8,-3.47)] if y>=1605 else [])+([_bx(127.3,.72,127.42,.9)] if y>=1607 else [])+([bola(124.85,1.45,.25)] if y>=1658 else []); return unary_union(l) if l else Polygon()
OUTRAS=[(1605,1620,_bx(129.6,-4.75,130.1,-4.4)),(1605,1811,_bx(107.4,-3.35,108.45,-2.4)),(1605,1899,_bx(100.55,-1.3,102.1,.16))]   # Banda, Belitung e Kuantan
for n_,l_ in ((BAS,range(A,B1+1)),(MOL,range(A,B1+1))):
    if n_ not in NM.values(): NM['n-'+re.sub('[^a-z]+','-',__import__('unicodedata').normalize('NFD',n_).encode('ascii','ignore').decode().lower())]=n_
    US[n_]=set(l_)
def reparte(L,cod,novo):
    """troca a companhia pelos reinos onde ela ainda não mandava; cod(nome) = chave da forma"""
    k=0
    for f in list(L):
        if not cod(f['e']) or f['y0']>1899 or f['g'].is_empty: continue
        cortes=sorted({f['y0'],f['y1']+1}|{c for c in (1605,1607,1621,1658,1683,1812,1900) if f['y0']<c<=f['y1']}); g0=f['g'].buffer(0); vol=[]
        for y0,y1 in zip(cortes,cortes[1:]):
            y1-=1; m=g0.intersection(MOLR).difference(posto(y0)) if y0<=1682 else Polygon(); b=g0.difference(m)
            if y0>=1605: b=g0.intersection(unary_union([q for p0,p1,q in OUTRAS if p0<=y0<=p1]+[Polygon()])).difference(m)
            r=g0.difference(m).difference(b)
            for n_,g in ((MOL,m),(BAS,b),(None,r)):
                g=_p(g) if not g.is_empty else g
                if g.area>1e-4: vol.append(dict(f,y0=y0,y1=y1,g=g,**({'e':novo(n_)} if n_ else {})))
        L.remove(f); L+=vol; k+=1
    print('reparte',k)
_cv={n:k for k,n in NM.items()}
reparte(F3,lambda e:NM.get(e)==IOH_,lambda n:_cv[n])
E={k:dict(v) for k,v in E.items()}; de31={v['nomes'][-1][2]:k for k,v in E.items() if k[:2]=='c-'}
# ---- territórios que tinham outro nome ou outro título no começo (um território, vários nomes)
def antes(n,ult,nm,t):
    '''até o ano ult (31/dez) o território n se chama nm, com forma de Estado t'''
    v=next(v for k,v in E.items() if k[:2]=='c-' and v['nomes'][0][2]==n); a0,b0,x0=v['nomes'][0]; assert ult<b0,(n,v['nomes']); v['nomes'][:1]=[[-9999,ult,nm],[ult+1,b0,n]]; forma_(v['nomes'][-1][2],ult,t)   # n: o nome mais antigo que ele já tem
def forma_(n,ult,t):
    v=E[de31[n]]; q=[]
    for a,b,x in v['t']:
        if b<=ult: x_=[[a,b,t]]
        elif a>ult: x_=[[a,b,x]]
        else: x_=[[a,ult,t],[ult+1,b,x]]
        for z in x_:
            if q and q[-1][2]==z[2] and q[-1][1]==z[0]-1: q[-1][1]=z[1]
            else: q.append(z)
    v['t']=q
# ---- Ehrenbreitstein só teve guarnição francesa de 1632 a 1637 (Wikipedia: Ehrenbreitstein Fortress); antes era do eleitorado de Tréveris
def _une(de,para,y0_,y1_,g_=None):
    """o chão de `de` (ou g_) passa a `para` nos anos y0_-y1_"""
    k_={n:k for k,n in NM.items()}[para]
    for f in ([f for f in list(F3) if NM[f['e']]==de] if g_ is None else [dict(y0=y0_,y1=y1_,g=g_)]):
        if g_ is None: F3.remove(f)
        for t in [h for h in F3 if h['e']==k_ and h['y0']<=f['y1'] and h['y1']>=f['y0'] and (g_ is None or h['g'].distance(g_)<.05)]:
            y0,y1=max(t['y0'],f['y0']),min(t['y1'],f['y1'])
            for a_,b_ in ((t['y0'],y0-1),(y1+1,t['y1'])):
                if a_<=b_: F3.append(dict(t,y0=a_,y1=b_))
            t.update(y0=y0,y1=y1,g=_p(unary_union([t['g'].buffer(0),f['g'].buffer(.002)])))
_une('Ehrenbreitstein (guarnição francesa)','Eleitorado de Tréveris',A,A+24)
# ==== acertos só deste bloco
_v=E['b-damao-diu']['nomes']; assert _v[0][1]==1782; _v[:1]=[[-9999,1558,'Diu (Portugal)'],[1559,1782,_v[0][2]]]
for _n,_u,_v,_t in (('Reino Jolof',1548,'Império Jolof','Império'),('Fezzan (Awlad Muhammad)',1549,'Fezzan (chefes locais)','Chefias'),('Reinos de Imerina (Ambohimanga, Antananarivo e outros)',1539,'Chefias merinas','Chefias'),): antes(_n,_u,_v,_t)
for f in list(B):   # Philippeville e Mariembourg eram dos Países Baixos dos Habsburgo até a abdicação de Carlos V
    if f['e']=='c-paises-baixos-espanhois' and f['y0']<=1554: _parte(f,f['y0'],1554); f['e']=de31['Países Baixos dos Habsburgo']
# ---- nomes fora da época que vinham dos blocos já publicados (Wikipedia: Egypt Eyalet, Beylik of Tunis, History of Bhutan, Altyn Khan, House of Reuss, Schwarzburg-Rudolstadt, Principality of Neuchâtel, Principality of Sedan, Hesse-Homburg, Fort Ancient)
for _n,_u,_v,_t in (('Egito (beis mamelucos, eialete otomano)',1687,'Egito (eialete otomano)','Eialete'),('Beilhique de Túnis',1704,'Tunísia otomana (eialete)','Eialete'),('Butão',1615,'Butão (vales e mosteiros rivais)','Senhorios'),('Quirguizes do Ienissei (tributários dos Altan Khans)',1608,'Quirguizes do Ienissei','Principados'),
    ('Condados de Reuss (linha mais nova)',1672,'Senhorios de Reuss (linha mais nova)','Senhorios'),('Senhorios de Reuss (linha mais nova)',1563,'Senhorio de Reuss','Senhorio'),('Condado de Reuss-Greiz (linha mais velha)',1672,'Senhorio de Reuss-Greiz (linha mais velha)','Senhorio'),('Senhorio de Reuss-Greiz (linha mais velha)',1563,'Senhorio de Reuss','Senhorio'),
    ('Condado de Schwarzburg-Rudolstadt',1598,'Condado de Schwarzburg','Condado'),('Condado de Schwarzburg-Sondershausen',1598,'Condado de Schwarzburg','Condado'),('Principado de Neuchâtel',1617,'Condado de Neuchâtel','Condado'),('Principado de Sedan',1559,'Senhorio de Sedan','Senhorio'),('Homburg (Hesse-Darmstadt)',1566,'Landgraviato de Hesse','Landgraviato'),
    ('Condado de Löwenstein-Wertheim',1573,'Condado de Wertheim','Condado'),('Afares (Aussa e outros sultanatos)',1576,'Afares','Chefias'),('Vale do Ohio (terras de caça dos haudenosaunee)',1649,'Vale do Ohio (povos Fort Ancient e Monongahela)','Povos indígenas')): antes(_n,_u,_v,_t)
_une(None,'Monarquia de Habsburgo',1548,1549,next(f['g'] for f in F3 if NM[f['e']]=='Cidade Livre Imperial de Constança'))   # Constança, tomada em outubro de 1548
# ---- a divisão do mundo: só formas de algum ano em que o chão difere do mapa atual
chave={n:k for k,n in NM.items()}; usados=set(); semt=set(); antigos=[]
def ent(n):
    e=de31.get(n) or 'c-'+chave[n][2:]; assert e not in E or E[e]['nomes'][-1][2]==n,(e,n); return e
for f in F3:
    n=NM[f['e']]
    if f['y0']>B1 or any(y in US[n] for y in range(f['y0'],f['y1']+1)): B.append(dict({k:f[k] for k in 'y0 y1 c f g z'.split()},e=ent(n))); usados.add(n)
# margem leste do Paraná e Uruguai: sem governo espanhol antes de Corrientes (abril de 1588) e de Santo Domingo de Soriano (1624)
CHR='Charruas, chanás e guaranis'; _ne=dict(carrega_ne())
PRATA=_p(unary_union([f['g'].buffer(0) for f in B if f['e']==ent(CHR) and f['y0']<=B1<=f['y1']])); URU=_p(PRATA.intersection(unary_union([_ne['URY'],_ne['BRA']]).buffer(.01)))
for g_,a_,b_ in((PRATA,B1+1,1587),(URU,1588,1623)): muda_ze('vice-reino-do-peru-espanha',a_,b_,g_); B.append(dict(y0=a_,y1=b_,c=0,z=0,e=ent(CHR),g=g_,f='Natural Earth'))
print('margem leste do Paraná e Uruguai',round(PRATA.area,1),round(URU.area,1))
# interior da América espanhola que a Espanha só reivindicava (interior.txt): volta aos povos dali até a primeira fundação que durou
ESP=re.compile(r'Espanha|^Peru .rebelião de Gonzalo|^Collas, charcas|^Tekohá|^Diaguitas, atacamenhos|^Paraguai|realistas|^Províncias Unidas do Rio|^Chile'); _adm={}
for _f in json.load(open('/home/user/work/dl/admin1.geojson'))['features']: _adm.setdefault((_f['properties']['adm0_a3'],_f['properties']['name']),[]).append(_f['geometry'])
def interior():
    """lê a tabela, junta tudo o que sai de cada forma e recorta uma vez só por forma e trecho de anos"""
    from shapely.geometry import shape,box
    from shapely import make_valid,clip_by_rect
    C=[f for f in B if f['e'][:2]=='c-']; tira={}; novas=[]; caixa=[f['g'].bounds for f in C]
    nm=lambda f,y:next((q[2] for q in E[f['e']]['nomes'] if q[0]<=y<=q[1]),'') if f['e'] in E else NM.get(f['e']) or next(k for k,c in chave.items() if c[2:]==f['e'][2:])
    for l in open('interior.txt'):
        if l[0]=='#': continue
        cc,P,a,b,n,art=l.rstrip('\n').split('|'); a,b=int(a),int(b)
        g=unary_union([make_valid(shape(q)) for x in P.split(',') for q in _adm[cc,x]]).buffer(.003).intersection(_ne[cc])
        if P=='La Guajira': g=g.intersection(box(-72.75,11.3,-71,12.6))
        if P=='Tamaulipas': g=g.difference(Point(-97.95,22.35).buffer(.45))   # Tampico (1554)
        if P=='Coahuila': g=g.difference(Point(-101.0,25.3).buffer(.75))      # Saltillo (1577)
        g=_p(g); w=g.bounds; q=g.simplify(.02).buffer(.03)
        chave.setdefault(n,'x-'+re.sub('[^a-z]+','-',unicodedata.normalize('NFD',n).encode('ascii','ignore').decode().lower()).strip('-')); e=ent(n); usados.add(n)
        X=[]
        for k,(f,c) in enumerate(zip(C,caixa)):
            if f['y0']>b or f['y1']<a or f['e']==e or c[0]>w[2] or c[2]<w[0] or c[1]>w[3] or c[3]<w[1]: continue
            r=clip_by_rect(f['g'],w[0]-.1,w[1]-.1,w[2]+.1,w[3]+.1)
            if not r.is_empty and r.intersects(q): X.append((k,f,r.buffer(0)))
        cor=sorted({a,b+1}|{c for _,f,_ in X for c in(f['y0'],f['y1']+1) if a<c<=b}|{q_[1]+1 for _,f,_ in X if f['e'] in E for q_ in E[f['e']]['nomes'] if a<q_[1]+1<=b}); fica=[]; v=set(); memo={}; iguais={}
        for y0,y1 in zip(cor,cor[1:]):
            V=[(k,f,r) for k,f,r in X if f['y0']<=y0<=f['y1']]; o=tuple(k for k,f,_ in V if not ESP.search(nm(f,y0)))
            if o not in memo: memo[o]=_p((g.difference(unary_union([r for k,_,r in V if k in o]).buffer(.004)) if o else g).buffer(-.004).buffer(.004))
            m=memo[o]=iguais.setdefault(m_.wkb,m_) if (m_:=memo[o]) is not None else m_
            if m.area<=.02: continue
            if fica and fica[-1][1]==y0-1 and fica[-1][2] is m: fica[-1][1]=y1-1
            else: fica.append([y0,y1-1,m])
            for k,f,_ in V:
                if k not in o: tira.setdefault(k,[]).append((y0,y1-1,m)); v.add(nm(f,y0))
        for y0,y1,m in fica: novas.append(dict(y0=y0,y1=y1,c=0,z=0,e=e,g=m,f='Natural Earth'))
        print('interior',cc,P[:30],a,b,round(g.area,1),len(fica),sorted(v)[:6])
    for k,T in tira.items():
        f=C[k]; T=[(max(a,f['y0']),min(b,f['y1']),m) for a,b,m in T]; cor=sorted({f['y0'],f['y1']+1}|{a for a,_,_ in T}|{b+1 for _,b,_ in T}); g0=f['g'].buffer(0); memo={}; P=[]
        for y0,y1 in zip(cor,cor[1:]):
            m=[m for a,b,m in T if a<=y0<=b]; c=tuple(sorted({id(x) for x in m}))
            if c not in memo: memo[c]=_p(g0.difference(unary_union(m))) if m else f['g']
            if P and P[-1][2] is memo[c]: P[-1][1]=y1-1
            else: P.append([y0,y1-1,memo[c]])
        P=[p_ for p_ in P if not p_[2].is_empty]; f['y1']=f['y0']-1
        B.extend(dict(f,y0=a,y1=b,g=g) for a,b,g in P)
    B[:]=[f for f in B if f['y0']<=f['y1']]+novas
interior()
# corredor que o traçado de Puelmapu abria até o Paraná: Rosário, San Nicolás e o sul de Entre Ríos nunca saíram das províncias
PU='puelmapu-mapuches-ranqueles-e-tehuelches'; from shapely.geometry import Polygon,Point
RP=[(-60.7,-31.8),(-60.6,-32.5),(-60.55,-32.95),(-60.2,-33.3),(-59.6,-33.65),(-59.2,-33.9)]
def solta(area,de,ponto,a,b):
    """como passa(), mas onde o vizinho não tem forma própria basta tirar a área: o mapa atual já dá essa terra a ele"""
    p=Point(ponto); viz=[y for y in range(a,b+1) if any(not f['z'] and f['e'][:2]=='c-' and f['e']!='c-'+de and f['y0']<=y<=f['y1'] and f['g'].contains(p) for f in B)]
    import itertools
    for k,g in itertools.groupby(range(a,b+1),lambda y:y in viz):   # o vizinho pode só ter forma própria em parte dos anos
        g=list(g); passa(area,de,ponto,g[0],g[-1]) if k else muda(de,g[0],g[-1],area)
if A>=1573: solta(Polygon(RP+[(-59.0,-31.8)]),PU,(-59.0,-32.6),A,B1)
if A>=1573: solta(Polygon([(-62.0,-31.8),(-60.7,-31.8),(-60.6,-32.5),(-60.55,-32.95),(-60.25,-33.28),(-61.0,-33.75),(-61.5,-33.75),(-62.1,-33.3)]),PU,(-60.75,-32.95),A,B1)
if A>=1573: solta(Polygon([(-60.25,-33.28),(-59.6,-33.65),(-59.2,-33.9),(-60.2,-34.45),(-60.9,-34.3),(-61.0,-33.75)]),PU,(-60.0,-33.75),A,B1)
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
    print('engole',pt,sorted(quem))
# cidades que ficavam com os mogóis por falta de linha própria nos blocos seguintes
def fundo(pt,a,b,r=.6):
    # a zona que tem o ponto no último ano do bloco continua ali de a a b, sem cobrir outras zonas
    P=Point(pt); f=next(f for f in F3 if f['z'] and f['y0']<=B1<=f['y1'] and f['g'].contains(P)); g=f['g'].buffer(0).intersection(P.buffer(r))
    g=_p(g.difference(unary_union([h['g'].buffer(.004) for h in B if h['z'] and h['y0']<=b and h['y1']>=a and h['g'].intersects(g)]))); assert g.contains(P),pt
    B.append(dict(y0=a,y1=b,c=0,z=1,e=ent(NM[f['e']]),g=g,f=f['f'])); print('fundo',pt,NM[f['e']],a,b,round(g.area,2))
engole((63.38,45.98),(62.7,46.0),A,B1)          # Baikonur é arrendada à Rússia desde 1994: a linha de hoje tinha entrado no mapa antigo
engole((-55.19,-31.16),(-55.6,-31.35),A,B1)     # fronteira do Brasil com o Uruguai
engole((-87.8,41.71),(-87.86,41.12),A,B1)       # Chicago: terra dos potawatomis até o forte Dearborn (1803)
engole((68.72,39.99),(68.72,39.6),A,B1); engole((69.29,40.46),(69.29,40.7),A,B1)
engole((105.56,14.71),(105.2,14.9),A,B1); engole((105.54,15.36),(105.0,15.3),A,B1)
engole((98.09,33.72),(97.0,33.0),A,B1)     # vão na linha do canato Khoshut
engole((19.23,42.85),(19.6,43.1),A,B1)   # de 1796 em diante (Martinići e Krusi) a área já é do Montenegro
fora=lambda n,y:min((abs(z-y),z) for z in ER if n in ER[z])[1]; por={}
for n in sorted(usados):
    e=ent(n); x=E.get(e); an=sorted({y for f in B if f['e']==e for y in range(f['y0'],f['y1']+1) if y<=B1 or not x or x.get('t') and y<min(q[0] for q in x['t'])})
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
    if x and len(x['nomes'])>1 and x.get('t'): v['t']=junta({y:x['t'][0][2] for y in an})   # nome antigo: vale a forma de Estado que ele tinha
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
# ---- líderes e religião dos territórios novos
L={}
for l in open('lideres51.txt'):
    if l[0]=='#': continue
    n,a,b,q,c,art=l.rstrip('\n').split('|')
    for k,v in(('l',q),('c',c),('lp','|en:'+art)): L.setdefault(n,{}).setdefault(k,[]).append([int(a),int(b),v])
for n,d in L.items():
    for k,v in d.items(): por[n][k]=cola(v,por[n].get(k))
rel={}
for a in ('/home/user/b38/religiao38.txt','/home/user/b39/religiao39.txt','/home/user/b40/religiao40.txt','/home/user/b41/religiao41.txt','/home/user/b42/religiao42.txt','/home/user/b43/religiao43.txt','/home/user/b44/religiao44.txt','/home/user/b45/religiao45.txt','/home/user/b46/religiao46.txt','/home/user/b47/religiao47.txt','/home/user/b48/religiao48.txt','/home/user/b49/religiao49.txt',B33+'religiao50.txt','religiao51.txt'):   # a do bloco seguinte vale também para os nomes que já existiam
    for l in open(a):
        if l[0]=='#': continue
        r,N=l.rstrip('\n').split('|')
        for n in re.split(r';(?! )',N):
            assert n in por or a[0]=='/',n
            if n in por: rel[n]=r
for n,r in rel.items(): por[n]['r']=cola([[A,max(B1,por[n]['t'][-1][1]) if not por[n].get('r') else B1,r]],por[n].get('r'))
print('sem forma de Estado',sorted(semt)); vivos={f['e'] for f in B}; assert vivos<=set(E); E={k:v for k,v in E.items() if k in vivos}
print('fichas do bloco seguinte:',antigos); print('fichas que continuam depois de 1549:',len([n for n in usados if n in de31]))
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
# forma de Estado dos nomes antigos que tinha ficado com a do nome novo
VELHAS={'Reino Tunjur (Wadai)':'Reino','Chefias brahuis de Kalat':'Chefias','Povos luianas (alto Zambeze)':'Povos e chefias','Chefias do planalto de Abomé':'Chefias','Homburg (Hesse-Darmstadt)':'Landgraviato','Condado de Schwarzburg-Sondershausen':'Condado','Condado de Fürstenberg':'Condado','Condados de Oettingen':'Condados','Condado de Guastalla':'Condado','Reino de Gowa':'Reino','Reino de Jambi':'Reino','Principado de Mirandola':'Principado','Estados acãs do interior':'Chefias','Chefias de Denkyira (acãs)':'Chefias','Kham (reinos locais)':'Reinos'}
for v in E.values():
    for a_,b_,n_ in v['nomes'][:-1]:
        if n_ not in VELHAS or not v.get('t'): continue
        q=[]
        for a,b,x in v['t']:
            if a<=b_: q.append([a,min(b,b_),VELHAS[n_]])
            if b>b_: q.append([max(a,b_+1),b,x])
        v['t']=q
pickle.dump((B,E),open('bloco.pkl','wb')); print(len(B),'formas',len(E),'entidades')
