"""m3.pkl (divisão do mundo 1750-1762 + zonas) + bloco 1763-2026 -> bloco.pkl; bandeira, dono e forma de Estado por ano"""
import pickle,json,re
A,B1=1750,1762; B33='/home/user/b38/'
F3,NM,US=pickle.load(open('m3.pkl','rb')); _l=lambda n:n.replace('Landgraviado','Landgraviato'); NM={k:_l(n) for k,n in NM.items()}; US={_l(n):v for n,v in US.items()}; F,E=pickle.load(open(B33+'bloco.pkl','rb')); ER={**pickle.load(open('/home/user/b31/eras.pkl','rb')),**pickle.load(open('/home/user/b32/eras.pkl','rb')),**pickle.load(open('/home/user/b33/eras.pkl','rb')),**pickle.load(open('/home/user/b34/eras.pkl','rb')),**pickle.load(open('/home/user/b35/eras.pkl','rb')),**pickle.load(open('/home/user/b36/eras.pkl','rb')),**pickle.load(open(B33+'eras.pkl','rb')),**pickle.load(open('eras.pkl','rb'))}
ANOS=range(A,B1+1); LT=json.load(open('/home/user/paises-do-mundo/android/app/src/main/assets/leaders.json'))['t']
FI={l.split('|')[0]:l.rstrip('\n').split('|')[1:] for l in open('fichas39.txt') if l.strip() and l[0]!='#'}
FT={'Avinhão e Condado Venaissino (ocupação francesa)':'Ocupação militar','Hetmanato Cossaco (sob suserania russa)':'Estado vassalo','Sich de Zaporíjia (protetorado russo)':'Estado vassalo','Avinhão e Condado Venaissino (Estados Papais)':'Domínio','República de Mulhouse (associada à Confederação Suíça)':'República','Harakbut':'Povos indígenas'}|dict.fromkeys(['Gran Chaco (qom, wichís, pilagás e outros povos)','Mashco Piro','Yaminawá','Yine'],'Povos indígenas')|dict.fromkeys(['Andegerebenha','Yawarawarka','Eyaq',"Kwakwaka'wakw",'Missouri','Oto','Wichita'],'Povos indígenas')|{'Cidade Livre de Danzig (sob proteção francesa)':'Cidade livre','Estados hauçás':'Reinos','Estados sikhs de Malwa':'Principados','Sultanato de Bagirmi':'Sultanato','Império Rozvi':'Império','Império de Kanem-Bornu':'Império','República de Uriankhai':'República','Sultanato de Bagirmi (protetorado francês)':'Protetorado','Sultanato de Wadai':'Sultanato','Tuaregues':'Povos independentes','Bagirmi (domínio de Rabih)': 'Estado vassalo', 'Califado de Sokoto': 'Califado', 'Canato de Kalat': 'Canato', 'Clãs somalis': 'Povos independentes', 'Estado de Tippu Tip (Utetera)': 'Estado de comerciantes', 'Estados de Borgu': 'Reinos', 'Império Luba': 'Império', 'Império Lunda': 'Império', 'Império Tuculor': 'Império', 'Império de Kong': 'Império', 'Oromos': 'Povos independentes', 'Puelmapu (mapuches, ranqueles e tehuelches)': 'Povos indígenas', 'Reino Kuba': 'Reino', 'Reino Lozi (Barotselândia)': 'Reino', 'Reino Tio (Anziku)': 'Reino', 'Reino Yeke (Garanganze)': 'Reino', 'Reino de Ankole': 'Reino', 'Reino de Buganda': 'Reino', 'Reino de Bunyoro': 'Reino', 'Reino de Kazembe': 'Reino', 'Reino de Ruanda': 'Reino', 'Reino do Benim': 'Reino', 'Reino do Daomé': 'Reino', 'Reinos mossis': 'Reinos', 'Sultanato de Bagirmi (tributário do Wadai)': 'Sultanato tributário', 'Wallmapu (mapuches independentes)': 'Povos indígenas'}|{'Reino de Kaabu':'Reino','Reino do Congo':'Reino','Território Indígena (cherokees, creeks, choctaws, chickasaws, seminoles e outros)':'Território autônomo','Território do Noroeste (licença da Cia. da Baía de Hudson)':'Território'}|dict.fromkeys("""Aaniiih;Arapaho;Assiniboines;Barasano/Panenoá;Bora;Cheyennes;Chiricahua;Crows;Dyo'xaiya-o-Ivo'tsa (Okaina);Flathead;Féénemɨnaa;Gurindji;Jicarilla;Juhup-Yuju/Yuhupdëh;Kansa;Kichwa del Río Napo;Kiowa;Lakotas (tetons);Miranha;Muina Murui / Murui-Muinanɨ;Ojíbuas;Paiutes do norte;Paiutes do sul;Papago;Pawnees;Pima;Pés-Pretos;Shoshones;T'atsaot'ine;Tanimuka;Utes;Warlpiri;Yuma;Ainus;Dakotas (santees);Eduria (Taiwano);Iowa;Kalapuya;Magüta (ticunas);Mandan;Mangarayi;Nawa;Ngandi;Nonuya;Walimanai (Baniwa);Wuningangk;Yankuntjatjara;Yanyuwa;kòréβahώ (korebaju/Koreguaje)""".split(';'),'Povos indígenas')|{'Império de Oió': 'Império', 'Reino de Ladakh (dinastia Namgyal)': 'Reino', 'Reinos rajputes (tributários dos maratas)': 'Reinos tributários', 'Sultanato Funje': 'Sultanato'}|dict.fromkeys("""Anggamudi;Antakarinja;Arabana;Arrernte;Bakanh;Bidwell;Biri;Bularnu;Bundjalung;Caddo;Darumbal;Dhirari;Dja Dja Wurrung;Djirbalngan;Doolboong/Miriwoong;Dyungungoo (Gubbi Gubbi);Fox;Ganggalida;Gangulu;Garingbal;Giraiwurung;Gugu-Badhun;Gunditjmara;Gungabula;Guwinmal;Ho-Chunks (winnebagos);Illinois (illiniwek);Jardwadjali;Jaru;Kaantju;Kalkadoon;Karangura;Kaurna Pangkarra;Kija;Kokatha;Kooma;Kukatja;Kullilla;Kunja;Kurtjar;Lamalama;Luritja;Luthigh;Mardu;Mayi-Kutuna;Menomini;Muruwari;Nakako;Nakotas (yanktons);Narangga;Nawu;Ngamini;Ngarigo;Ngarinyin;Ngarluma;Ngarrindjeri;Ngarti;Ngatatjara;Nguburinji;Ngurraiillam;Nukunu;Nyawaygi;Omaha;Osages;Peramangk;Pintupi;Pirlatapa;Pitjantjatjara;Punuba;Quapaw;Taungurung;Waka Waka;Wakabunga;Wakaya;Wangkamana;Wangkangurru;Wangkumara;Wathaurong;Wergaia;Wik;Yalarrnga;Yanda;Yandruwandha;Yarluyandi;Yinhawangka""".split(';'),'Povos indígenas')   # nomes do app sem ficha de governo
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
    """o que em 1762 era de `nome` e que o bloco seguinte dava ao país `e` no ano y"""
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
# situações deste bloco que seguem depois de 1762 (o bloco seguinte não as tinha): {nome: último ano em 31/dez}
ESTENDE={'Pérsia (chefes locais)':1778}   # Karim Khan governou toda a Pérsia menos o Coração e o Baluchistão (artigo Karim Khan Zand); o bloco seguinte dava tudo a ele
# vale do rio Milk (Alberta e Saskatchewan): os blocos de 1763-1802 o davam às Treze Colônias e aos Estados Unidos; só entrou nos Estados Unidos com a Luisiana (1803)
MILK=box(-114.6,48.99,-103.3,50.3)
for n_,a_,b_ in(('treze-colonias-britanicas',1763,1774),('treze-colonias-em-rebeliao',1775,1775),('estados-unidos',1776,1802)): muda(n_,a_,b_,MILK)
for f in list(F3):
    n=NM[f['e']]
    if n in ESTENDE and f['y1']==B1:
        if not f['z']:   # fundo do país: só o que sobra depois das zonas desenhadas por cima em 1762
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
# corredor que o traçado de Puelmapu abria até o Paraná: Rosário, San Nicolás e o sul de Entre Ríos nunca saíram das províncias
PU='puelmapu-mapuches-ranqueles-e-tehuelches'; from shapely.geometry import Polygon,Point
RP=[(-60.7,-31.8),(-60.6,-32.5),(-60.55,-32.95),(-60.2,-33.3),(-59.6,-33.65),(-59.2,-33.9)]
def solta(area,de,ponto,a,b):
    """como passa(), mas onde o vizinho não tem forma própria basta tirar a área: o mapa atual já dá essa terra a ele"""
    p=Point(ponto); viz=[y for y in range(a,b+1) if any(not f['z'] and f['e'][:2]=='c-' and f['e']!='c-'+de and f['y0']<=y<=f['y1'] and f['g'].contains(p) for f in B)]
    if viz: assert len(viz)==b-a+1,viz; passa(area,de,ponto,a,b)
    else: muda(de,a,b,area)
solta(Polygon(RP+[(-59.0,-31.8)]),PU,(-59.0,-32.6),1750,1762)
solta(Polygon([(-62.0,-31.8),(-60.7,-31.8),(-60.6,-32.5),(-60.55,-32.95),(-60.25,-33.28),(-61.0,-33.75),(-61.5,-33.75),(-62.1,-33.3)]),PU,(-60.75,-32.95),1750,1762)
solta(Polygon([(-60.25,-33.28),(-59.6,-33.65),(-59.2,-33.9),(-60.2,-34.45),(-60.9,-34.3),(-61.0,-33.75)]),PU,(-60.0,-33.75),1750,1762)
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
for l in open('lideres39.txt'):
    if l[0]=='#': continue
    n,a,b,q,c,art=l.rstrip('\n').split('|')
    for k,v in(('l',q),('c',c),('lp','|en:'+art)): L.setdefault(n,{}).setdefault(k,[]).append([int(a),int(b),v])
for n,d in L.items():
    for k,v in d.items(): por[n][k]=cola(v,por[n].get(k))
# Vientiane: a lista do artigo dá Ong Long até 1767; o bloco 1763-1788 tinha posto Ong Boun já em 1763
for k,v in(('l',['Ong Long','Ong Boun (Siribunyasan)']),): por['Reino de Vientiane'][k]=[[A,1766,v[0]],[1767,1778,v[1]]]+[x for x in por['Reino de Vientiane'][k] if x[0]>1778]
rel={}
for a in (B33+'religiao38.txt','religiao39.txt'):   # a do bloco seguinte vale também para os nomes que já existiam
    for l in open(a):
        if l[0]=='#': continue
        r,N=l.rstrip('\n').split('|')
        for n in re.split(r';(?! )',N):
            assert n in por or a[0]=='/',n
            if n in por: rel[n]=r
for n,r in rel.items(): por[n]['r']=cola([[A,max(B1,por[n]['t'][-1][1]) if not por[n].get('r') else B1,r]],por[n].get('r'))
print('sem forma de Estado',sorted(semt)); vivos={f['e'] for f in B}; assert vivos<=set(E); E={k:v for k,v in E.items() if k in vivos}
print('fichas do bloco seguinte:',antigos); print('fichas que continuam depois de 1762:',len([n for n in usados if n in de31]))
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
# condados que viraram principados: um território, dois nomes (nomes[-1] é o que os blocos seguintes usam)
for novo,ult,velho in(('Principado de Schaumburg-Lippe',1806,'Condado de Schaumburg-Lippe'),('Principado de Lippe',1788,'Condado de Lippe'),('Principado de Leiningen',1778,'Condado de Leiningen'),('Principado de Reuss-Greiz (linha mais velha)',1777,'Condado de Reuss-Greiz (linha mais velha)')):
    x=next(v for v in E.values() if v['nomes'][-1][2]==novo); x['nomes']=[[-9999,ult,velho],[ult+1,9999,novo]]
    x['t']=junta({y:('Condado' if y<=ult else t) for a,b,t in x['t'] for y in range(a,b+1)})
# nomes que mudaram dentro do período: Bentheim só foi penhorado a Hanôver em 1753; Fulda era abadia até outubro de 1752
for nome,ult,velho in(('Condado de Bentheim (penhorado a Hanôver)',1752,'Condado de Bentheim (linha de Bentheim-Bentheim)'),('Principado-Bispado de Fulda',1751,'Abadia Principesca de Fulda')):
    x=next(v for v in E.values() if v['nomes'][-1][2]==nome); x['nomes']=[[-9999,ult,velho],[ult+1,9999,nome]]
    if 'Bentheim' in nome: x['t']=junta({y:('Condado' if y<=ult else t) for a,b,t in x['t'] for y in range(a,b+1)}); x['sit']='condado do Sacro Império; em 1753 o conde o deu em penhor ao eleitor de Hanôver, que passou a governá-lo'
    else: x['c']=[[A,ult,'Príncipe-abade'],[ult+1,1755,'Príncipe-bispo']]+[q for q in x['c'] if q[0]>1755]
# Ártico canadense: era terra dos inuítes, só reivindicada pela Grã-Bretanha; o nome britânico vale desde as viagens de Ross e Parry (1818-1819)
x=E['c-territorios-articos-britanicos']; x['nomes']=[[-9999,1817,'Inuítes do Ártico canadense'],[1818,9999,'Territórios Árticos Britânicos']]; x['sit']='terra dos inuítes, reivindicada pela Grã-Bretanha; passou ao Canadá em 1880'
x['t']=[[A,1817,'Povos indígenas'],[1818,1879,'Colônia']]; x['band']=[[A,1817,'blank'],[1818,1879,x['band'][-1][2]]]
for f in list(B):
    if f['e']=='c-territorios-articos-britanicos' and f['y0']<=1817:
        if f['y1']>1817: B.append(dict(f,y0=1818)); f['y1']=1817
        f['c']=0
# geleira de Siachen: a peça tinha ficado com o Império Sikh até 1814; é a borda do Baltistão
KAS_=next(f['g'] for f in B if f['e']=='c-imperio-sikh' and f['y0']<=1763<=f['y1']).buffer(.003)
troca(KAS_,'imperio-sikh','baltistao-maqpons-de-skardu',A,1814); B=[f for f in B if not (f['e']=='c-imperio-sikh' and f['g'].area<.01)]
# religião: os blocos anteriores só a escreviam a partir do ano em que o nome tinha entrado na lista; vale desde o primeiro ano do território
k=0
for v in E.values():
    if v.get('r') and v.get('t'):
        a=min(q[0] for q in v['t'])
        if v['r'][0][0]>a and a>=A: v['r'][0]=[a,*v['r'][0][1:]]; k+=1
print('religião estendida para trás em',k,'territórios')
pickle.dump((B,E),open('bloco.pkl','wb')); print(len(B),'formas',len(E),'entidades')
