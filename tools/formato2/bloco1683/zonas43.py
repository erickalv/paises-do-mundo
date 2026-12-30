# Zonas de guerra, de ocupação e reinos sem fronteira traçada, 1683-1699 (linha solta). Pontos em pontos43.txt
import shapely
Z=[]; CID32='pontos43.txt (cidades; Wikipedia e Cliopatria)'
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
        c[y]=(tuple(sorted(p)),round(d.area,3),tuple(round(v,2) for v in d.bounds),str(k)); ds[y]=d
        if c[y] not in _z and c[y] not in [q[0] for q in f]: f.append((c[y],(pol(d),p,k)))
    if len(f)>1:
        with get_context('fork').Pool(4) as P_: r=P_.map(_zona1,[q[1] for q in f],chunksize=1)
    else: r=[_zona1(q[1]) for q in f]
    _z.update({q[0]:g for q,g in zip(f,r)})
    for y,nm in nomes.items():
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
cada('hetman',lambda y:u(y,[IR,CZA],'UKR RUS').intersection(box(29.5,48.8,36.5,54)),{'h':'Hetmanato Cossaco (sob suserania russa)'},P=.02)
SRB_='Sérvia (ocupação habsburga)'; EUO='HUN SVK HRV SRB ROU BIH MNE KOS BGR MKD'
cada('hung',lambda y:(u(y,[IO],EUO).union(u(y,[AH],'HUN SVK HRV').intersection(box(15.5,45.0,22.9,48.6))).union(u(y,[AH],'ROU').intersection(box(20.2,45.7,22.6,47.45))).union(u(y,[VEN],'HRV BIH MNE').intersection(box(14.5,42,19,44.6)))).intersection(box(14.6,42.15,23.0,48.6)) if y<1699 else box(20,45,20.1,45.1),{'a':AH,'s':SRB_,'v':VEN,'o':IO},P=.02,minkm2=60)
KTH='Principado da Alta Hungria (Thököly, vassalo otomano)'; MUN='Munkács (Ilona Zrínyi)'
cada('tran',lambda y:u(y,[AH],'HUN SVK UKR ROU').intersection(box(19.35,45.1,26.9,49.65)),{'t':[('1683-1685',TRV),('1686-1689',TRI_)],'k':[('1683-1684',KTH),('1685-1687',MUN)]},P=.02,minkm2=200)
cada('gre',lambda y:u(y,[IO],'GRC').intersection(box(20,36,24.2,39.7)).intersection(VGR.buffer(.003).union(box(20.6,38.3,24.2,39.05)).union(box(23.0,37.6,24.1,38.3))) if y<1699 else box(20,38,20.1,38.1),{'v':VEN},P=.012,minkm2=40)
poe(VEN,'1694',NE['GRC'].intersection(box(25.75,38.1,26.25,38.65)),WP+'Morean War; Chios',0)
poe(VEN,'1690',NE['ALB'].intersection(bola(19.45,40.45,.17)),WP+'Vlorë; Morean War',0)
cada('belg',lambda y:u(y,[PBE],'BEL'),{'f':'Países Baixos Espanhóis (ocupação francesa)'},P=.01,minkm2=40)
poe('Huy (ocupação francesa)','1693',NE['BEL'].intersection(bola(5.24,50.52,.07)),WP+'Huy; Nine Years\' War',0)
cada('ren',lambda y:NE['DEU'].intersection(box(6.1,49.0,9.2,51.6)).difference(unary_union([g for n,g,_ in D[y]['DEU'] if n and ('francesa' in n or n==RFE)]+[Point(0,0).buffer(.01)]).buffer(.003)),{'f':'Renânia (ocupação francesa)'},P=.012,minkm2=40)
cada('cat',NE['ESP'].intersection(box(.6,40.9,3.4,42.6)),{'f':'Catalunha (ocupação francesa)'},P=.012,minkm2=60)
IRL_='Reino da Irlanda'
cada('irl',lambda y:u(y,[IRL_],'IRL GBR'),{'j':'Irlanda jacobita (Jaime II)'},P=.02,minkm2=300)
cada('pod',lambda y:u(y,[RDN],'UKR').intersection(box(25.2,48.2,28.7,49.9)) if y<1699 else box(26,49,26.1,49.1),{'d':'Podólia (disputada; Kamianets otomana e bloqueada)'},P=.015,minkm2=100)
cada('mold',lambda y:u(y,['Principado da Moldávia'],'ROU MDA UKR'),{'p':'Moldávia (guarnições polonesas)'},P=.015,minkm2=60)
poe('Kazikermen (ocupação russa)','1695-1699',NE['UKR'].intersection(bola(33.43,46.84,.12)),WP+'Beryslav; Russo-Turkish War (1686–1700)',0)
# --- Oriente Médio, Irã e Afeganistão
cada('basra',NE['IRQ'],{'p':'Baçorá (ocupação persa)','mu':'Baçorá (xeque Mani dos muntafiques)'},P=.03,minkm2=300)
cada('afeg',lambda y:u(y,[MOG,PER],'AFG'),{'mg':MOG,'p':PER},P=.03,minkm2=600)
BKH='Emirado de Bani Khalid (Hasa e Qatif)'
cada('hasa',lambda y:u(y,['Tribos árabes'],'SAU'),{'k':BKH},P=.05,minkm2=600)
# --- Índia e Nepal
MAR='Reino Maratha'; AWA='Awadh (nababos)'; PJD='Punjab (disputado entre a Confederação Sikh e o Império Durrani)'; COLI='Estados rajaputes das colinas do Punjab'; CARN='Nababado do Carnático (Arcot)'; BG0='Nababado de Bengala'
RJ_=RAJ0
domI=lambda y:pol(u(y,[MOG,'Reino de Madurai (naiaques)'],'IND PAK').union(u(y,[RAJ,RAJ0],'IND').intersection(box(76.7,26.6,78.3,28.3))).union(u(y,[BG0],'BGD')).intersection(box(68,7.9,92.7,36.9)))
cada('india',lambda y:make_valid(domI(y).buffer(.004)),dict(b=COI,bj='Sultanato de Bijapur',ca='Carnataca de Bijapur (Adoni, Sira e outras chefias)',gk='Sultanato de Golconda',m=MAR,mw='Decão ocidental (guerra mogol–maratha)',a=AWA,g='Reino de Garhwal',h=COLI,k='Reino de Kutch',
  ct='Chefias do oeste do Punjab (siais, tiwanas e outros)',pe=PER,pt='Província do Norte (Índia Portuguesa: Bassein e Thane)',na='Reino de Madurai (naiaques)',kk='Principados do centro do Kerala (Kayamkulam, Ambalappuzha, Thekkumkur e outros)',gd='Reino de Deogarh (gonds)',cnd='Reino de Chanda (gonds)',rt='Reino de Ratanpur (haihayas)',l='Reino de Ladakh (dinastia Namgyal)',ba='Baltistão (maqpons de Skardu)',fr='Índia Francesa',su='Nababado de Surat',ch='Chhattisgarh (disputado; conquista dos Bhonsles de Nagpur)',**{'or':'Orissa (disputada entre Bengala e os maratas)'},
  hy='Estado de Hyderabad (Nizam)',my='Reino de Mysore',co='Reino de Cochim',tr='Reino de Travancore',vn='Reino de Venad',rm='Reino de Ramnad',cg='Reino de Coorg',th='Reino de Thanjavur',c=CARN,ku='Reino de Kumaon',sa='Reino de Sambalpur',kh='Reino de Kalahandi',bu='Reinos bundelas (Bundelkhand)',
  mg=MOG,nj='Rohillas de Najibabad e Saharanpur',ro='Rohilkhand (chefias rohillas)',fb='Nababado de Farrukhabad (Bangash)',jt='Reino de Bharatpur (jats)',rj=RJ_,nb=BG0,cb='Reino de Cooch Behar (tributário do Butão)',cn='Chefias de Chota Nagpur (nagvanshis, cheros e outros)',
  bh='Nababado de Bharuch',gm='Reino de Garha-Mandla (gonds)',bs='Reino de Bastar',pj=PJD,kd='Nababado de Cuddapah',gy='Gooty (Murari Rao Ghorpade)',cd='Chitradurga (naiaques)',sv='Nababado de Savanur',sr='Nababado de Sira',
  kl='Reino de Keladi (Bednur)',sn='Reino de Sonda',zm='Reinos do Malabar (Calicute, Cananor e outros)',mv='Reinos maravas (Ramnad e Sivaganga)'),P=.03,minkm2=400)
FI_=unary_union([f['g'] for f in pickle.load(open('../b36/bloco.pkl','rb'))[0] if f['e']=='b-india-francesa' and f['y0']==1816]).buffer(.01); FP=FI_.union(Point(79.79,11.93).buffer(.09)).intersection(NE['IND'])
# sem Karikal, Mahé e Yanam (século XVIII); Pondicherry holandesa de setembro de 1693 à devolução em 1699
KKL,MAH,YAN=bola(79.8,10.95,.25),bola(75.53,11.7,.15),bola(82.21,16.73,.2); FPB=FP.difference(KKL.union(MAH).union(YAN))
CHAN=bola(88.36,22.87,.4)
poe('Índia Francesa','1683-1689',FPB.difference(CHAN),WP+'French India; Pondicherry',0); poe('Índia Francesa','1690-1692 1699',FPB,WP+'French India; Chandannagar',0); poe('Índia Francesa','1693-1698',FPB.intersection(CHAN),WP+'French India; Chandannagar',0)
poe('Pondicherry (ocupação holandesa)','1693-1698',FPB.difference(CHAN),WP+'Puducherry; Peace of Ryswick',0)
cada('nepal',NE['NPL'],{'go':'Reino de Gorkha','ma':'Reinos Malla (Catmandu, Patan e Bhaktapur)','mk':'Reino de Makwanpur (Sen)','ki':'Reinos kiratis e Sen (leste do Nepal)','cb':'Reinos Chaubisi (Lamjung, Tanahun, Palpa e outros)','bs':'Reinos Baisi (Jumla, Dailekh e outros)','dt':'Reino de Doti'},P=.02,minkm2=80)
cada('ceilao',NE['LKA'],{'k':'Reino de Kandy','h':'Ceilão Holandês'},P=.02)
# --- Sudeste Asiático
COCH='Cochinchina (senhores Nguyễn)'; TRI='Đại Việt (dinastia Lê, senhores Trịnh)'
cada('vietna',lambda y:u(y,[TRI],'VNM'),{'n':COCH,'ht':'Principado de Hà Tiên (Mạc)','cj':'Reino do Camboja'},P=.03,minkm2=250)
JAV=faixa((105.05,-6.6),(105.75,-5.95),(106.1,-5.85),(114.65,-5.87),(114.65,-8.95),(105.05,-8.95)); cada('java',lambda y:unary_union([g for n,g,_ in D[y]['IDN'] if n=='Índias Orientais Holandesas']).intersection(JAV),{'m':'Sultanato de Mataram','su':'Domínio de Surapati (Pasuruan)','b':'Sultanato de Banten'},P=.02,minkm2=150)
cada('minang',lambda y:unary_union([g for n,g,_ in D[y]['IDN'] if n and n.startswith('Índias Orientais Holandesas')]).intersection(adm('IDN','Sumatera Barat')),{'g':'Reino de Pagaruyung (Minangkabau)'},P=.02)
poe('Reino de Blambangan',T,NE['IDN'].intersection(faixa((113.95,-7.75),(114.7,-7.75),(114.45,-8.9),(113.3,-8.7),(113.55,-8.1))).intersection(box(113,-9,114.47,-7.6)),WP+'Blambangan Kingdom',2)
# --- América do Norte
OHN='Wyandots, shawnees e odawas'; AMN=[CBN,LUI,LUR,CANF]
cada('nacoes',lambda y:u(y,AMN,'USA').intersection(box(-92.6,24,-78,47.6)).difference(adm('USA','Arkansas','Missouri','Louisiana','Iowa','New York').buffer(.02)),{'ck':'Nação Cherokee','cr':'Nação Creek (muscogees)','ct':'Nação Choctaw','cs':'Nação Chickasaw','pw':'Potawatomis','mi':'Miamis e delawares','oj':'Ojíbuas e odawas',
  'oh':OHN,'il':'Illinois (illiniwek)','nt':'Natchez'},P=.03,minkm2=800)
HDN='Confederação Haudenosaunee (iroqueses)'
cada('haud',lambda y:u(y,AMN,'USA').intersection(adm('USA','New York','Pennsylvania').buffer(.002)),{'hd':HDN},P=.02,minkm2=300)
NIA=adm('USA','New York').intersection(bola(-79.02,43.25,.13)); poe(CANF,'1687',NIA,WP+'Fort Niagara',0)   # Fort Denonville, abandonado em 1688
poe('Fort Saint Louis (França, Texas)','1685-1687',NE['USA'].intersection(bola(-96.6,28.75,.25)),WP+'French colonization of Texas',2)
poe(LUI,'1699',NE['USA'].intersection(bola(-88.9,30.45,.2)),WP+'Biloxi, Mississippi; Fort Maurepas',0)
# --- América do Sul
cada('wall',adm('CHL','Bío-Bío','La Araucanía','Los Ríos').buffer(.005).intersection(NE['CHL']),{'w':'Wallmapu (mapuches independentes)'},P=.02)
cada('puel',NE['ARG'].intersection(box(-74,-52.7,-55,-32)),{'p':'Puelmapu (mapuches, ranqueles e tehuelches)'},P=.05,minkm2=3000)
poe('Missões dos omáguas (Espanha)','1686-1699',NE['BRA'].intersection(__import__('shapely').LineString([(-69.95,-4.2),(-69.0,-3.5),(-67.9,-3.15),(-66.8,-2.7),(-65.8,-2.6)]).buffer(.45)),WP+'Samuel Fritz',2)
poe('Quilombo dos Palmares','1683-1693',NE['BRA'].intersection(__import__('shapely').LineString([(-35.85,-8.85),(-36.08,-9.15),(-36.45,-9.3)]).buffer(.28)),WP+'Palmares (quilombo)',2)
poe('Caledônia (colônia escocesa de Darién)','1698-1699',NE['PAN'].intersection(bola(-77.7,8.83,.13)),WP+'Darien scheme',0)
poe('Arguim (Companhia Africana de Brandemburgo)','1685-1699',NE['MRT'].intersection(bola(-16.4,20.55,.2)),WP+'Arguin; Brandenburg African Company',0)
# --- Magrebe
cada('saara',lambda y:u(y,['Tuaregues'],'DZA').union(u(y,['Tuat, Gourara e Tidikelt (oásis independentes)','Tribos saarauis'],'DZA').intersection(box(-3.2,29.2,9,38))),{'reg':'Regência de Argel','con':'Beilhique de Constantina (Ahmed Bey)','fr':'Argélia (França)','b':'Tribos do Sul-Oranês (independentes)','abk':'Emirado de Abd el-Kader','kab':'Cabília (independente)','tri':'Tribos do interior argelino (independentes)'},P=.04,minkm2=300)
cada('fezzan',NE['LBY'],{'f':'Fezzan (Awlad Muhammad)'},P=.06,minkm2=3000)
# --- África Ocidental: um só conjunto de pontos para todos os países
dao=W('SEN MLI GIN CIV BEN BFA NER GHA NGA SLE GNB TGO').buffer(.004)
OESTE_=dict(fr='Senegal (França)',bri='Senegâmbia (britânica)',den='Futa Toro (dinastia Denianke)',hau='Estados hauçás',nup='Reino Nupe',fan='Confederação Fante',oyo='Império de Oió',cay='Reino de Cayor',wal='Reino de Waalo',jol='Reino Jolof',bao='Reinos sereres e uolofes (Baol, Sine e Salum)',fut='Imamato do Futa Toro',fuj='Imamato do Futa Jallon',kab='Reino de Kaabu',tuk='Império Tuculor',kaa='Reino de Kaarta (bambaras)',seg='Império de Ségou (bambaras)',mas='Império de Massina (Hamdallahi)',ken='Reino de Kénédougou',kon='Império de Kong',mos='Reinos mossis',axa='Império Axanti',aky='Estados akyem',
  gc='Costa do Ouro (fortes holandeses, ingleses, dinamarqueses e brandemburgueses)',ax0='Estados axantis (vassalos de Denkyira)',dk='Reino de Denkyira',dao='Reino do Daomé',pn='Reino de Porto-Novo',bog='Estados de Borgu',sok='Califado de Sokoto',bor='Império de Kanem-Bornu',
  dam='Sultanato de Damagaram (Zinder)',gob='Maradi, Gobir e Tessaoua (estados hauçás)',tua='Tuaregues',tub='Toubou (Tibesti, Borku e Ennedi)',mou='Tribos mouras e árabes (Hodh e Azawad)',yor='Reinos iorubás',lgk='Reino de Lagos',ben='Reino do Benim',**{'del':'Cidades-Estado do delta do Níger (Bonny, Brass, Calabar e outras)'},
  po='Guiné Portuguesa',bol='Bolama (britânica, reivindicada por Portugal)',sl='Serra Leoa (Granville Town)',akw='Reino de Akwamu',uid='Reino de Uidá',**{'all':'Reino de Allada'})
cada('ao',dao,OESTE_,P=.04,minkm2=250)
# --- África Central
dac=unary_union([W('TCD CMR CAF GAB COG COD'),NE['AGO'].difference(box(19,-18.5,24.5,-11)),NE['SDS'].intersection(faixa((23.5,6.6),(27.2,7.2),(28.7,5.7),(29.0,4.2),(26,4)))]).buffer(.004)
cada('ac',dac,dict(sok='Califado de Sokoto',bor='Império de Kanem-Bornu',wad='Sultanato de Wadai',bag='Sultanato de Bagirmi',kan='Kanem (tributário do Wadai)',tub='Toubou (Tibesti, Borku e Ennedi)',
  zan='Reinos azandes',dku='Sultanato de Dar al-Kuti (tributário do Wadai)',lgo='Reinos de Loango, Cacongo e Ngoyo',tio='Reino Tio (Anziku)',kgo='Reino do Congo',po='Angola (Portugal)',ovi='Reinos ovimbundos',lun='Império Lunda',ova='Reinos ovambos',
  kub='Reino Kuba',lub='Império Luba',kaz='Reino de Kazembe'),P=.05,minkm2=1500)
# --- Zambeze, Moçambique
daz=W('ZMB ZWE MOZ MWI').union(NE['AGO'].intersection(box(19,-18.5,24.5,-11))).buffer(.004)
MUTA='Reino de Mutapa'
cada('az',daz,dict(mup=MUTA+' (vassalo de Portugal)',mut=MUTA,loz='Reino Lozi (Barotselândia)',kol='Reino dos makololos (Barotselândia)',bem='Reino Bemba',roz='Império Rozvi',gaz='Império de Gaza',ndb='Reino Ndebele',po='Moçambique (Portugal)',kaz='Reino de Kazembe'),P=.05,minkm2=1500)
# --- África Oriental
RU,BU=f35('Reino de Ruanda'),f35('Reino do Burundi')
dae=W('TZA KEN UGA').difference(ZANZ.buffer(.01)).buffer(.004)
SOLTA|={MSC}; dae=dae
MPO=NE['KEN'].intersection(bola(39.67,-4.05,.16))
cada('ae',lambda y:dae.difference(MPO) if y<1698 else dae,dict(zan=MSC,sua='Cidades-Estado suaílis (sob influência portuguesa)',maz='Mombaça (mazruis)',kil='Sultanato de Kilwa',bug='Reino de Buganda',bun='Reino de Bunyoro',tor='Reino de Toro',ank='Reino de Ankole'),P=.04,minkm2=500)
poe('Reino de Ruanda',T,RU,'OpenHistoricalMap; '+WP+'Kingdom of Rwanda',0); poe('Reino do Burundi',T,BU,'OpenHistoricalMap; '+WP+'Kingdom of Burundi',0)
poe('Mombaça (Portugal)','1683-1697',MPO,WP+'Fort Jesus; Siege of Fort Jesus (1696–1698)',0)
# --- África Austral
cada('cabo',lambda y:u(y,[CP],'ZAF'),{'x':'Povos coissãs'},P=.03,minkm2=800)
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
_C=arq.celulas(NE['IDN']); _jz=unary_union([z[3] for z in Z if z[0]=='Reino de Pagaruyung (Minangkabau)' and z[1]<=1699<=z[2]]); SIAK='Sultanato de Siak'; JOH='Sultanato de Johor-Riau'
for n,a,b,g,f in arq.donos(_C):
    if a!=1733: continue
    m=unary_union([h for q,h,_ in D[1699]['IDN'] if q in(arq.IOH,'Sultanato de Banjar')]); g=pol(make_valid(g.intersection(m).difference(_jz))); f+=' (linha pelas cidades)'
    if n==SIAK: poe(JOH,T,g,f,0)   # Raja Kecil funda Siak em 1723
    else: poe(n,T,g,f,0)
