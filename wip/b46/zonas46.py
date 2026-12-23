# Zonas de guerra, de ocupação e reinos sem fronteira traçada, 1635-1649 (linha solta). Pontos em pontos46.txt
import shapely
Z=[]; CID32='pontos46.txt (cidades; Wikipedia e Cliopatria)'
def uni(y,nomes,paises=None): return unary_union([g.buffer(1e-4) for a in (paises.split() if paises else D[y]) for n,g,_ in D[y][a] if n in nomes])
def pontos(reg,y,troca={}): return [(a,b,troca.get(f,f)) for a,b,f,_ in CID.get((reg,y),[])]
_z={}
def _zona1(q): return zona(*q[:2],**q[2])
def guerra(reg,t,dom,nomes,troca={},extra=(),**k):
    """nomes: {facção: nome}; as facções sem nome ficam com o país de baixo"""
    varias(reg,{y:nomes for y in anos(t)},dom,troca,extra,**k)
def varias(reg,nomes,dom,troca={},extra=(),**k):
    """o mesmo para vários anos de uma vez (nomes: {ano: {facção: nome}}): anos com as mesmas cidades e o mesmo chão são desenhados uma vez só, em paralelo"""
    from multiprocessing import get_context
    c={}; ds={}; f=[]
    for y in nomes:
        d=dom(y) if callable(dom) else dom; p=pontos(reg,y,troca)+list(extra); assert p,(reg,y)
        if d.is_empty: print(reg,y,'sem chão'); continue
        c[y]=(tuple(sorted(p)),round(d.area,3),tuple(round(v,2) for v in d.bounds),str(k)); ds[y]=d
        if c[y] not in _z and c[y] not in [q[0] for q in f]: f.append((c[y],(pol(d),p,k)))
    if len(f)>1:
        with get_context('fork').Pool(4) as P_: r=P_.map(_zona1,[q[1] for q in f],chunksize=1)
    else: r=[_zona1(q[1]) for q in f]
    _z.update({q[0]:g for q,g in zip(f,r)})
    for y,nm in nomes.items():
        if y not in ds: continue
        for f_,g in _z[c[y]].items():
            if f_ in nm: Z.append([nm[f_],y,y,pol(make_valid(g.buffer(.02).intersection(ds[y]))),0,CID32])
def poe(nome,t,g,fonte,c=2):
    ys=anos(t); assert not g.is_empty,nome; Z.append([nome,ys[0],ys[-1],pol(g),c,fonte])
WP='Wikipedia: '

def f35(n): return f37(n)
_b=lambda *c:[(a,b,f) for a,b,f in c]
def u(y,nomes,paises): return uni(y,set(nomes),paises)
def zpts(nome,t,dom,p,fac,fonte,**k):
    """zona por pontos escritos aqui: p(y) -> pontos"""
    for y in anos(t):
        d=dom(y) if callable(dom) else dom; G=zona(pol(d),p(y),**k)
        if fac in G: Z.append([nome,y,y,pol(make_valid(G[fac].buffer(.02).intersection(d))),0,fonte])
EURB=box(-6,41,9.8,51.6)
SOLTA=set()   # nomes que ficam como zona mesmo quando já existem na divisão do ano
def cada(reg,dom,fac,**k):
    """fac: {facção: [(anos, nome)]} (nome pode variar com o ano)"""
    falta={f for k in CID if isinstance(k,tuple) and k[0]==reg and k[1] in D for _,_,f,_ in CID[k]}-set(fac); falta and print(reg,'sem nome:',falta)
    ys=sorted({k[1] for k in CID if isinstance(k,tuple) and k[0]==reg and k[1] in D}); nomes={}
    for y in ys:
        nm={}
        for f,l in fac.items():
            for t,n in ([(T,l)] if isinstance(l,str) else l):
                if y in anos(t): nm[f]=n
        if nm: nomes[y]=nm
    varias(reg,nomes,dom,**k); print(reg,round(_t.time()-_t0),flush=True)
W=lambda s:unary_union([NE[a] for a in s.split()])
bola=lambda x,y,r:Point(x,y).buffer(r)
# --- Europa
HET='Hetmanato Cossaco'
cada('les',lambda y:u(y,[RDN,CZA],'POL LTU LVA BLR UKR').union(u(y,[RDN,CZA],'RUS').intersection(box(27.5,49,36.4,57))).difference(d3('Ducado da Prússia (Brandemburgo, feudo polonês)',1650,'POL','RUS','LTU').buffer(.01)),{'p':RDN,'c':CZA,'h':[('1648-1649',HET)]},P=.02,minkm2=150)
# (Livônia: toda sueca)
# (Pomerânia Oriental: nomes46.py)
cada('dinam',lambda y:u(y,[DNO,'Ducado de Schleswig (Dinamarca)'],'DNK').intersection(box(7.9,54.4,12.75,57.9)) if y==1644 else Polygon(),{'s':'Dinamarca (ocupação sueca)'},P=.015,minkm2=30)
cada('esca',lambda y:u(y,[DNO],'SWE').intersection(box(12.2,55.2,16,57.6)) if y==1644 else Polygon(),{'s':'Escânia, Halland e Blekinge (ocupação sueca)'},P=.015,minkm2=30)
cada('ing',lambda y:u(y,[INGL],'GBR IMN'),{'r':'Inglaterra (áreas do rei Carlos I)','s':'Norte da Inglaterra (ocupação escocesa)'},P=.015,minkm2=30)
cada('irl',lambda y:u(y,[IRLA],'IRL GBR'),{'i':[('1649',IRO)],'k':[('1641','Irlanda (rebelião de 1641)'),('1642-1648','Irlanda Confederada (Kilkenny)'),('1649','Irlanda (confederados católicos e realistas)')]},P=.02,minkm2=30)
cada('cat',lambda y:u(y,[ESPA],'ESP').intersection(box(0.05,40.5,3.4,42.95)),{'f':[('1640','Catalunha (revolta dos Segadores)'),('1641-1649','Catalunha (sob o rei da França)')]},P=.015,minkm2=30)
EUO='HUN SVK HRV SRB ROU BIH MNE KOS BGR MKD'
PHI=NE['BEL'].intersection(unary_union([bola(4.543,50.196,.055),bola(4.52,50.095,.05)])); poe('Países Baixos Espanhóis',T,PHI,WP+'Philippeville; Mariembourg',0)   # praças fundadas em 1555 e 1546; francesas pelo tratado de 1659
cada('hung',lambda y:(u(y,[IO],EUO).union(u(y,[AH],'HUN SVK HRV').intersection(box(15.5,45.0,22.9,48.6))).union(u(y,[AH],'ROU').intersection(box(20.2,45.7,22.6,47.45))).union(u(y,[VEN],'HRV BIH MNE').intersection(box(14.5,42,19,44.6)))).intersection(box(14.6,42.15,23.0,48.6)),{'a':AH,'v':VEN,'o':IO,'t':'Principado da Transilvânia (vassalo otomano)'},P=.02,minkm2=60)
TRV='Principado da Transilvânia (vassalo otomano)'
cada('tran',lambda y:u(y,[AH],'HUN SVK UKR ROU').union(u(y,[IO],'HUN SVK ROU')).intersection(box(19.35,45.1,26.9,49.65)),{'o':IO,'t':TRV},P=.02,minkm2=200)
cada('belg',lambda y:u(y,[RFE],'FRA').intersection(box(1.55,49.6,4.4,51.1)),{'p':PBE,'o':PBO},P=.012,minkm2=40)
# --- Oriente Médio, Irã e Afeganistão
cada('basra',NE['IRQ'],{'af':'Eialete de Baçorá (casa de Afrasiab)'},P=.03,minkm2=300)
cada('afeg',lambda y:u(y,[MOG,PER],'AFG'),{'mg':MOG,'p':PER},P=.03,minkm2=600)
poe('Balkh (ocupação mogol)','1646',adm('AFG','Balkh','Samangan','Kunduz','Takhar','Baghlan','Jawzjan'),WP+'Balkh; Shah Jahan')

BKH='Emirado de Bani Khalid (Hasa e Qatif)'
cada('hasa',lambda y:u(y,['Tribos árabes'],'SAU'),{'k':BKH,'ot':IO},P=.05,minkm2=600)
# --- Índia e Nepal
MAR='Reino Maratha'; AWA='Awadh (nababos)'; PJD='Punjab (disputado entre a Confederação Sikh e o Império Durrani)'; COLI='Estados rajaputes das colinas do Punjab'; CARN='Nababado do Carnático (Arcot)'; BG0='Nababado de Bengala'
RJ_=RAJ0
domI=lambda y:pol(u(y,[MOG,'Reino de Madurai (naiaques)'],'IND PAK').union(u(y,[RAJ,RAJ0],'IND').intersection(box(76.7,26.6,78.3,28.3))).union(u(y,[BG0],'BGD')).intersection(box(68,7.9,92.7,36.9)))
cada('india',lambda y:make_valid(domI(y).buffer(.004)),dict(b=COI,bj='Sultanato de Bijapur',ca='Carnataca de Bijapur (Adoni, Sira e outras chefias)',gk='Sultanato de Golconda',m=MAR,mw='Decão ocidental (guerra mogol–maratha)',a=AWA,g='Reino de Garhwal',h=COLI,k='Reino de Kutch',
  ct='Chefias do oeste do Punjab (siais, tiwanas e outros)',pe=PER,pt='Província do Norte (Índia Portuguesa: Bassein e Thane)',na='Reino de Madurai (naiaques)',kk='Principados do centro do Kerala (Kayamkulam, Ambalappuzha, Thekkumkur e outros)',gd='Reino de Deogarh (gonds)',cnd='Reino de Chanda (gonds)',rt='Reino de Ratanpur (haihayas)',l='Reino de Ladakh (dinastia Namgyal)',ba='Baltistão (maqpons de Skardu)',fr='Índia Francesa',an='Sultanato de Ahmadnagar (Shahaji)',bl='Reino de Baglana',gi='Naiaques de Gingee',su='Nababado de Surat',ch='Chhattisgarh (disputado; conquista dos Bhonsles de Nagpur)',**{'or':'Orissa (disputada entre Bengala e os maratas)'},
  hy='Estado de Hyderabad (Nizam)',my='Reino de Mysore',co='Reino de Cochim',tr='Reino de Travancore',vn='Reino de Venad',rm='Reino de Ramnad',cg='Reino de Coorg',th='Reino de Thanjavur (naiaques)',pk='Praças portuguesas do Canará',vj='Vijayanagara (dinastia Aravidu)',c=CARN,ku='Reino de Kumaon',sa='Reino de Sambalpur',kh='Reino de Kalahandi',bu='Reinos bundelas (Bundelkhand)',
  mg=MOG,nj='Rohillas de Najibabad e Saharanpur',ro='Rohilkhand (chefias rohillas)',fb='Nababado de Farrukhabad (Bangash)',jt='Reino de Bharatpur (jats)',rj=RJ_,nb=BG0,cb='Reino de Cooch Behar (tributário do Butão)',cn='Chefias de Chota Nagpur (nagvanshis, cheros e outros)',
  bh='Nababado de Bharuch',gm='Reino de Garha-Mandla (gonds)',bs='Reino de Bastar',pj=PJD,kd='Nababado de Cuddapah',gy='Gooty (Murari Rao Ghorpade)',cd='Chitradurga (naiaques)',sv='Nababado de Savanur',sr='Nababado de Sira',
  kl='Reino de Keladi (Bednur)',sn='Reino de Sonda',zm='Reinos do Malabar (Calicute, Cananor e outros)',mv='Reinos maravas (Ramnad e Sivaganga)'),P=.03,minkm2=400)
MALP='Praças portuguesas do Malabar'; CRA,COC,CNN,QUI=bola(76.2,10.2,.08),bola(76.26,9.95,.1),bola(75.37,11.87,.09),bola(76.6,8.9,.09)
poe(MALP,T,NE['IND'].buffer(.04).intersection(unary_union([CRA,COC,CNN,QUI])),WP+'Portuguese Cochin; Dutch Malabar; Kollam',0)
poe('São Tomé de Meliapor (Portugal)',T,NE['IND'].intersection(bola(80.25,13.02,.07)).intersection(box(80,12.9,80.4,13.055)),WP+'São Tomé de Meliapore',0)
poe('Nagapattinam (Portugal)',T,NE['IND'].intersection(bola(79.83,10.77,.09)),WP+'Nagapattinam; Dutch Coromandel',0)
cada('assam',lambda y:u(y,['Reino Ahom (Assam)',MOG],'IND BGD').intersection(box(89.7,25.6,96.2,28.3)),{'a':'Reino Ahom (Assam)','m':MOG,'o':'Assam (ocupação mogol)'},P=.03,minkm2=200)
cada('nepal',NE['NPL'],{'go':'Reino de Gorkha','ma':'Reinos Malla (Catmandu, Patan e Bhaktapur)','mk':'Reino de Makwanpur (Sen)','ki':'Reinos kiratis e Sen (leste do Nepal)','cb':'Reinos Chaubisi (Lamjung, Tanahun, Palpa e outros)','bs':'Reinos Baisi (Jumla, Dailekh e outros)','dt':'Reino de Doti'},P=.02,minkm2=80)
cada('ceilao',NE['LKA'],{'k':'Reino de Kandy','h':'Ceilão Holandês','p':'Ceilão Português'},P=.02)
# --- Sudeste Asiático
COCH='Cochinchina (senhores Nguyễn)'; TRI='Đại Việt (dinastia Lê, senhores Trịnh)'
cada('vietna',lambda y:u(y,[TRI],'VNM'),{'n':COCH,'cj':'Reino do Camboja','mc':'Cao Bằng (dinastia Mạc)','cp':'Champa (Kauthara)'},P=.03,minkm2=250)
JAV=faixa((105.05,-6.6),(105.75,-5.95),(106.1,-5.85),(114.65,-5.87),(114.65,-8.95),(105.05,-8.95)); cada('java',lambda y:unary_union([g for n,g,_ in D[y]['IDN'] if n=='Índias Orientais Holandesas']).intersection(JAV),{'m':'Sultanato de Mataram','b':'Sultanato de Banten'},P=.02,minkm2=150)
cada('minang',lambda y:unary_union([g for n,g,_ in D[y]['IDN'] if n and n.startswith('Índias Orientais Holandesas')]).intersection(adm('IDN','Sumatera Barat')),{'g':'Reino de Pagaruyung (Minangkabau)','ac':'Sultanato de Aceh'},P=.02)
poe('Reino de Blambangan',T,NE['IDN'].intersection(faixa((113.95,-7.75),(114.7,-7.75),(114.45,-8.9),(113.3,-8.7),(113.55,-8.1))).intersection(box(113,-9,114.47,-7.6)),WP+'Blambangan Kingdom',2)
# --- América do Norte
OHN='Wyandots, shawnees e odawas'; AMN=[CBN,LUR,CANF,PIN,CARP]
cada('nacoes',lambda y:u(y,AMN,'USA').intersection(box(-92.6,24,-78,47.6)).difference(adm('USA','Arkansas','Missouri','Louisiana','Iowa','New York').buffer(.02)),{'ck':'Nação Cherokee','cr':'Nação Creek (muscogees)','ct':'Nação Choctaw','cs':'Nação Chickasaw','pw':'Potawatomis','mi':'Miamis e delawares','oj':'Ojíbuas e odawas',
  'oh':OHN,'il':'Illinois (illiniwek)','nt':'Natchez','er':'Eries'},P=.03,minkm2=800)
HDN='Confederação Haudenosaunee (iroqueses)'
cada('haud',lambda y:u(y,AMN,'USA').intersection(adm('USA','New York','Pennsylvania').buffer(.002)),{'hd':HDN,'er':'Eries'},P=.02,minkm2=300)
NHO='Novos Países Baixos (Holanda)'; ALG='Povos algonquinos do litoral (powhatans, narragansetts, abenakis e outros)'
NHC=lambda y:u(y,[CBN,NHO],'USA').intersection(box(-84,35.8,-66,48)).union(u(y,[PIN],'USA').intersection(box(-78.6,38.3,-71.6,43.7)))
cada('nholl',NHC,{'e':CBN,'i':ALG,'n':NHO,'v':'Nova Suécia','l':'Lenapes','u':'Susquehannocks','h':HDN},P=.02,minkm2=60)
SIB='Povos da Sibéria (evenques, iacutos, samoiedos e outros)'; cada('sib',lambda y:u(y,[CZA],'RUS').intersection(box(89,51,180,82)),{'n':SIB},P=.06,minkm2=3000)
# --- América do Sul
poe('Vales calchaquis (diaguitas independentes)',T,NE['ARG'].intersection(__import__('shapely').LineString([(-66.15,-25.1),(-65.98,-26.07),(-66.03,-26.65),(-66.25,-27.2)]).buffer(.4)),WP+'Calchaquí Wars; Quilmes people',2)
cada('wall',adm('CHL','Bío-Bío','La Araucanía','Los Ríos').union(adm('CHL','Los Lagos').intersection(box(-74.3,-41.72,-71.5,-39.8))).buffer(.005).intersection(NE['CHL']),{'w':'Wallmapu (mapuches independentes)'},P=.02)
cada('puel',NE['ARG'].intersection(box(-74,-52.7,-55,-32)),{'p':'Puelmapu (mapuches, ranqueles e tehuelches)'},P=.05,minkm2=3000)
NOH='Brasil Holandês (praças do litoral)'; poe(NOH,'1645-1649',NE['BRA'].intersection(unary_union([bola(-34.93,-8.06,.16),bola(-34.88,-7.76,.1),bola(-34.87,-6.98,.1),bola(-35.2,-5.77,.13),bola(-38.52,-3.73,.12)])),WP+'Dutch Brazil',0)   # Recife, Itamaracá, Cabedelo, Natal e Fortaleza
cada('brh',lambda y:u(y,['Estado do Brasil (Portugal)','Estado do Maranhão (Portugal)'],'BRA').intersection(box(-46,-12.2,-34,-1.8)) if y<=1644 else Polygon(),{'d':'Brasil Holandês'},P=.02,minkm2=60)
poe('Quilombo dos Palmares',T,NE['BRA'].intersection(__import__('shapely').LineString([(-35.85,-8.85),(-36.08,-9.15),(-36.45,-9.3)]).buffer(.28)),WP+'Palmares (quilombo)',2)
# --- Magrebe
cada('mar',lambda y:u(y,['Marrocos'],'MAR'),{'y':'Norte de Marrocos (al-Ayachi, Salé)','fz':'Fez (facções locais)','d':'Zauia de Dila','a':'Tafilete (alauitas)','m':'Marrocos (dinastia saadiana)','c':'Marraquexe (xeques chabanat)','z':'Principado de Tazerwalt (Iligh, Suz)','g':'Norte de Marrocos (Ghaïlan)'},P=.03,minkm2=150)
cada('saara',lambda y:u(y,['Tuaregues'],'DZA').union(u(y,['Tuat, Gourara e Tidikelt (oásis independentes)','Tribos saarauis'],'DZA').intersection(box(-3.2,29.2,9,38))),{'reg':'Regência de Argel','con':'Beilhique de Constantina (Ahmed Bey)','fr':'Argélia (França)','b':'Tribos do Sul-Oranês (independentes)','abk':'Emirado de Abd el-Kader','kab':'Cabília (independente)','tri':'Tribos do interior argelino (independentes)'},P=.04,minkm2=300)
cada('fezzan',NE['LBY'],{'f':'Fezzan (Awlad Muhammad)'},P=.06,minkm2=3000)
# --- África Ocidental: um só conjunto de pontos para todos os países
dao=W('SEN MLI GIN CIV BEN BFA NER GHA NGA SLE GNB TGO').buffer(.004)
OESTE_=dict(fr='Senegal (França)',bri='Senegâmbia (britânica)',den='Futa Toro (dinastia Denianke)',hau='Estados hauçás',nup='Reino Nupe',fan='Confederação Fante',oyo='Império de Oió',cay='Reino de Cayor',wal='Reino de Waalo',jol='Reino Jolof',bao='Reinos sereres e uolofes (Baol, Sine e Salum)',fut='Imamato do Futa Toro',fuj='Imamato do Futa Jallon',kab='Reino de Kaabu',tuk='Império Tuculor',kaa='Reino de Kaarta (bambaras)',seg='Império de Ségou (bambaras)',mas='Império de Massina (Hamdallahi)',ken='Reino de Kénédougou',kon='Império de Kong',mos='Reinos mossis',axa='Império Axanti',aky='Estados akyem',
  gc=[('1635-1641','Costa do Ouro (fortes portugueses, holandeses e ingleses)'),('1642-1649','Costa do Ouro (fortes holandeses e ingleses)')],ax0='Estados axantis (vassalos de Denkyira)',dk='Reino de Denkyira',dao='Reino do Daomé',pn='Reino de Porto-Novo',bog='Estados de Borgu',sok='Califado de Sokoto',bor='Império de Kanem-Bornu',
  dam='Sultanato de Damagaram (Zinder)',gob='Maradi, Gobir e Tessaoua (estados hauçás)',tua='Tuaregues',tub='Toubou (Tibesti, Borku e Ennedi)',mou='Tribos mouras e árabes (Hodh e Azawad)',yor='Reinos iorubás',lgk='Reino de Lagos',ben='Reino do Benim',**{'del':'Cidades-Estado do delta do Níger (Bonny, Brass, Calabar e outras)'},
  po='Guiné Portuguesa',bol='Bolama (britânica, reivindicada por Portugal)',sl='Serra Leoa (Granville Town)',akw='Reino de Akwamu',ga='Reino de Acra (gãs)',uid='Reino de Uidá',**{'all':'Reino de Allada'})
cada('ao',dao,OESTE_,P=.04,minkm2=250)
ARMA=lambda pts,r=.3:NE['MLI'].intersection(shapely.LineString(pts).buffer(r))   # os fortes dos armas ao longo do Níger
poe('Paxalato de Timbuctu (armas)',T,ARMA([(-4.55,13.9),(-4.19,14.5),(-3.89,14.94),(-3.99,15.93),(-3.39,16.26),(-3.0,16.72),(-1.4,17.0),(-.35,16.95),(-.04,16.27),(.45,15.7)]),WP+'Pashalik of Timbuktu',2)
poe('Arguim (Holanda)',T,NE['MRT'].intersection(bola(-16.4,20.55,.2)),WP+'Arguin',0)
# --- África Central
dac=unary_union([W('TCD CMR CAF GAB COG COD'),NE['AGO'].difference(box(19,-18.5,24.5,-11)),NE['SDS'].intersection(faixa((23.5,6.6),(27.2,7.2),(28.7,5.7),(29.0,4.2),(26,4)))]).buffer(.004)
cada('ac',dac,dict(sok='Califado de Sokoto',bor='Império de Kanem-Bornu',wad='Sultanato de Wadai',bag='Sultanato de Bagirmi',kan='Kanem (tributário do Wadai)',tub='Toubou (Tibesti, Borku e Ennedi)',
  zan='Reinos azandes',dku='Sultanato de Dar al-Kuti (tributário do Wadai)',lgo='Reinos de Loango, Cacongo e Ngoyo',tio='Reino Tio (Anziku)',kgo='Reino do Congo',po='Angola (Portugal)',nd='Reino do Ndongo',ovi='Reinos ovimbundos',lun='Império Lunda',ova='Reinos ovambos',
  kub='Reino Kuba',lub='Império Luba',kaz='Reino de Kazembe'),P=.05,minkm2=1500)
# --- Zambeze, Moçambique
daz=W('ZMB ZWE MOZ MWI').union(NE['AGO'].intersection(box(19,-18.5,24.5,-11))).buffer(.004)
MUTA='Reino de Mutapa'
cada('az',daz,dict(mup=MUTA+' (vassalo de Portugal)',mut=MUTA,loz='Reino Lozi (Barotselândia)',kol='Reino dos makololos (Barotselândia)',bem='Reino Bemba',roz='Reino de Butua (Torwa)',gaz='Império de Gaza',ndb='Reino Ndebele',po='Moçambique (Portugal)',kaz='Reino de Kazembe'),P=.05,minkm2=1500)
# --- África Oriental
RU,BU=f35('Reino de Ruanda'),f35('Reino do Burundi')
dae=W('TZA KEN UGA').difference(ZANZ.buffer(.01)).buffer(.004)

MPO=NE['KEN'].intersection(bola(39.67,-4.05,.16))
cada('ae',dae.difference(MPO),dict(zan=MSC,sua='Cidades-Estado suaílis (sob influência portuguesa)',maz='Mombaça (mazruis)',kil='Sultanato de Kilwa',bug='Reino de Buganda',bun='Reino de Bunyoro',tor='Reino de Toro',ank='Reino de Ankole'),P=.04,minkm2=500)
poe('Reino de Ruanda',T,RU,'OpenHistoricalMap; '+WP+'Kingdom of Rwanda',0)
poe('Mombaça (Portugal)',T,MPO,WP+'Fort Jesus; Siege of Fort Jesus (1696–1698)',0)
poe('Fort-Dauphin (França)','1643-1649',NE['MDG'].intersection(bola(46.98,-25.0,.2)),WP+'Tôlanaro; Fort Dauphin',0)
poe('Angola (ocupação holandesa)','1641-1647',NE['AGO'].intersection(unary_union([bola(13.25,-8.82,.45),bola(13.41,-12.58,.25)])),WP+'Dutch Loango-Angola; Luanda; Benguela',0)
# --- África Austral
# (Cabo: sem colônia antes de 1652)
cada('sul',W('NAM BWA').buffer(.004),dict(her='Hereros',nam='Namas e orlams',ova='Reinos ovambos',tsw='Reinos tswanas'),P=.05,minkm2=1500)
poe('Reino Venda',T,f35('Reino Venda'),WP+'Venda people; Makhado',0); poe('Reino Pedi',T,f35('Reino Pedi'),WP+'Pedi people; Sekwati',0)
# --- Chifre da África
cada('ch',W('ETH ERI DJI SOL SOM').buffer(.004),dict(oro='Oromos',sid='Reinos sidamas, welayta e povos do Omo',kaf='Reino de Kaffa',har='Emirado de Harar',xoa='Reino de Xoa',ot=IO,cla='Clãs somalis',afa='Afares (Aussa e outros sultanatos)',maj='Sultanato dos Majeerteen',bej='Bejas (hadendoas, beni-amer e outros)',x=PN),P=.04,minkm2=150)
# --- Sudão
cada('sud',W('SDN SDS').buffer(.004),dict(eg='Baixa Núbia (kashifs, Egito)',dar='Sultanato de Darfur',mb='Cordofão (musabba\'at)',ot=IO,nil=PN,fun='Sultanato Funje',mam='Dongola (mamelucos)',sha='Shaigiya',nub='Montes Nuba (Taqali e outros)',bej='Bejas (hadendoas, beni-amer e outros)'),P=.05,minkm2=800)
# o que sobra da base debaixo das zonas leva o nome do governo daquele ano (lascas junto à fronteira)
# (nada a trocar na Índia)
# --- Arquipélago indonésio: quem governava a si mesmo dentro da colônia "de papel" (arquipelago.py, do bloco 1733-1749)
import arquipelago as arq
_C=arq.celulas(NE['IDN']); _jz=unary_union([z[3] for z in Z if z[0]=='Reino de Pagaruyung (Minangkabau)' and z[1]<=1649<=z[2]]); SIAK='Sultanato de Siak'; JOH='Sultanato de Johor-Riau'
GOWV={'Reino de Bone','Reinos bugis menores (Soppeng, Sidenreng e outros)','Reino de Wajo','Reinos mandares','Sultanato de Buton'}   # vassalos de Makassar até a campanha de 1666-1667
for n,a,b,g,f in arq.donos(_C):
    if a!=1733: continue
    m=unary_union([h for q,h,_ in D[1649]['IDN'] if q in(arq.IOH,'Sultanato de Banjar')]); g=pol(make_valid(g.intersection(m).difference(_jz))); f+=' (linha pelas cidades)'
    if n==SIAK: poe(JOH,T,g,f,0)   # Raja Kecil funda Siak em 1723
    elif n in GOWV: poe('Sultanato de Gowa',T,g,f,0)
    else: poe(n,T,g,f,0)
