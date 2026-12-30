# Zonas de guerra, de ocupação e reinos sem fronteira traçada, 1733-1749 (linha solta). Pontos em pontos40.txt
import shapely
Z=[]; CID32='pontos40.txt (cidades; Wikipedia e Cliopatria)'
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
# --- Europa: Guerra da Sucessão Austríaca (1740-1748), da Sucessão Polonesa (1733-1735) e Córsega
IOS=['Império Otomano']; WAS=WP+'War of the Austrian Succession'
cada('corsega',lambda y:NE['FRA'].intersection(box(8.4,41.3,9.7,43.1)),{'ge':'República de Gênova'},P=.01,minkm2=15)
cada('hetman',lambda y:u(y,[IR],'UKR RUS').intersection(box(29.5,48.8,36.5,54)),{'h':'Hetmanato Cossaco (sob suserania russa)'},P=.02)
cada('silesia',lambda y:u(y,[AH],'POL').intersection(box(14.6,49.4,19.2,52.3)),{'p':SILP},P=.015,minkm2=150)
cada('boemia',lambda y:u(y,[AH],'CZE AUT').intersection(box(9.5,46.3,19,51.1)),{'f':'Boêmia (ocupação franco-bávaro-saxã)','l':'Alta Áustria (ocupação franco-bávara)','p':'Morávia e Opava (ocupação prussiana)'},P=.02,minkm2=150)
cada('belgica',lambda y:u(y,[AH],'BEL LUX'),{'f':'Países Baixos Austríacos (ocupação francesa)'},P=.012,minkm2=60)
cada('zelandia',NE['NLD'].intersection(box(3.3,51.15,4.75,51.62)),{'f':'Bergen op Zoom e Flandres Zelandesa (ocupação francesa)'},P=.008,minkm2=15)
poe('Maastricht (ocupação francesa)','1748',NE['NLD'].intersection(bola(5.69,50.85,.08)),WP+'Siege of Maastricht (1748)',0)
cada('lombardia',lambda y:u(y,[AH,SAR],'ITA').intersection(box(6.5,44,11.4,46.7)),{'e':'Milão, Parma e leste do Piemonte (ocupação franco-espanhola)'},P=.012,minkm2=80)
cada('liguria',lambda y:u(y,['República de Gênova'],'ITA'),{'s':'Riviera ocidental de Gênova (ocupação sarda)'},P=.01,minkm2=30)
cada('provenca',lambda y:u(y,[RFE],'FRA').intersection(box(5.3,43,7.3,44.4)),{'a':'Provença oriental (ocupação austro-sarda)'},P=.012,minkm2=60)
cada('escocia',NE['GBR'].intersection(box(-8,54.6,-1,59)),{'j':'Escócia (levante jacobita)'},P=.02,minkm2=150)
poe('Kehl (ocupação francesa)','1733-1736',NE['DEU'].intersection(bola(7.83,48.58,.07)),WP+'War of the Polish Succession; Kehl',0)
poe('Philippsburg (ocupação francesa)','1734-1736',NE['DEU'].intersection(bola(8.46,49.24,.07)),WP+'Siege of Philippsburg (1734)',0)
AZO=NE['RUS'].intersection(bola(39.42,47.1,.2)); poe('Azov (fortaleza otomana)','1733-1735',AZO,WP+'Azov; Siege of Azov (1736)',0); poe('Azov (ocupação russa)','1736-1738',AZO,WP+'Siege of Azov (1736); Treaty of Belgrade',0)
poe('Ochakov (ocupação russa)','1737',NE['UKR'].intersection(bola(31.54,46.65,.2)),WP+'Siege of Ochakov (1737)',0)
# --- Oriente Médio, Cáucaso, Irã e Afeganistão
cada('cauc',lambda y:u(y,[CAZ],'AZE ARM RUS TUR'),{'t':'Leste do Cáucaso (ocupação otomana)','r':'Costa do Cáspio (ocupação russa)','p':PER},P=.02,minkm2=150)
cada('kartli',lambda y:u(y,[KAKA],'GEO ARM AZE'),{'kr':KARA},P=.012,minkm2=60)
cada('afeg',lambda y:u(y,[HOT,DUR],'AFG'),{'mg':MOG,'p':PER},P=.03,minkm2=600)
cada('kirkuk',lambda y:u(y,[IO],'IRQ').intersection(box(42.5,33,46.5,37.4)),{'p':'Kirkuk e Arbil (ocupação persa)'},P=.02,minkm2=300)
cada('julfar',W('ARE OMN').buffer(.004).intersection(box(54,23.5,56.6,26.6)),{'p':'Julfar (ocupação persa)'},P=.012,minkm2=60)
poe('Mascate (ocupação persa)','1743',NE['OMN'].intersection(bola(58.5,23.58,.25)),WP+'Yaruba dynasty; Ahmad bin Said al-Busaidi',0)
cada('levante',W('ISR LBN SYR JOR PSX').buffer(.004).intersection(box(34,31,36.8,34.8)),{'z':'Galileia (Zahir al-Umar)'},P=.012,minkm2=40)
EGM='Egito (beis mamelucos, eialete otomano)'
cada('egito',lambda y:u(y,[EGM],'EGY'),{'hw':[('1740-1749','Alto Egito (Hawwara, xeque Humam)')]},P=.05,minkm2=800)
DIR='Emirado de Diriyah (Primeiro Estado Saudita)'; BKH='Emirado de Bani Khalid (Hasa e Qatif)'
cada('hasa',lambda y:u(y,['Tribos árabes'],'SAU'),{'k':BKH,'d':DIR,'r':'Riade (Dahham ibn Dawwas)'},P=.05,minkm2=600)
# --- Índia e Nepal
MAR='Confederação Maratha'; AWA='Awadh (nababos)'; PJD='Punjab (disputado entre a Confederação Sikh e o Império Durrani)'; COLI='Estados rajaputes das colinas do Punjab'; CARN='Nababado do Carnático (Arcot)'; BG0='Nababado de Bengala'
RJ_=[('1733-1735',RAJ0),('1736-1749',RAJ)]
domI=lambda y:pol(u(y,[COI,MAR,AWA,MOG,CARN],'IND PAK').union(u(y,[RAJ,RAJ0],'IND').intersection(box(76.7,26.6,78.3,28.3))).union(u(y,[BG0],'BGD')).intersection(box(68,7.9,92.7,36.9)))
cada('india',lambda y:make_valid(domI(y).buffer(.004)),dict(b=COI,m=MAR,a=AWA,g='Reino de Garhwal',h=COLI,k='Reino de Kutch',
  ct='Chefias do oeste do Punjab (siais, tiwanas e outros)',d=DUR,pe=PER,pt='Província do Norte (Índia Portuguesa: Bassein e Thane)',na='Reino de Madurai (naiaques)',kk='Principados do centro do Kerala (Kayamkulam, Ambalappuzha, Thekkumkur e outros)',gd='Reino de Deogarh (gonds)',cnd='Reino de Chanda (gonds)',rt='Reino de Ratanpur (haihayas)',l='Reino de Ladakh (dinastia Namgyal)',ba='Baltistão (maqpons de Skardu)',fr='Índia Francesa',su='Nababado de Surat',ch='Chhattisgarh (disputado; conquista dos Bhonsles de Nagpur)',**{'or':'Orissa (disputada entre Bengala e os maratas)'},
  hy='Estado de Hyderabad (Nizam)',my='Reino de Mysore',co='Reino de Cochim',tr='Reino de Travancore',cg='Reino de Coorg',th='Reino de Thanjavur',c=CARN,ku='Reino de Kumaon',sa='Reino de Sambalpur',bu='Reinos bundelas (Bundelkhand)',
  mg=MOG,nj='Rohillas de Najibabad e Saharanpur',ro='Rohilkhand (chefias rohillas)',fb='Nababado de Farrukhabad (Bangash)',jt='Reino de Bharatpur (jats)',rj=RJ_,nb=BG0,cb='Reino de Cooch Behar (tributário do Butão)',cn='Chefias de Chota Nagpur (nagvanshis, cheros e outros)',
  bh='Nababado de Bharuch',gm='Reino de Garha-Mandla (gonds)',bs='Reino de Bastar',pj=PJD,kd='Nababado de Cuddapah',gy='Gooty (Murari Rao Ghorpade)',cd='Chitradurga (naiaques)',sv='Nababado de Savanur',sr='Nababado de Sira',
  kl='Reino de Keladi (Bednur)',sn='Reino de Sonda',zm='Reinos do Malabar (Calicute, Cananor e outros)',mv='Reinos maravas (Ramnad e Sivaganga)'),P=.03,minkm2=400)
FI_=unary_union([f['g'] for f in pickle.load(open('../b36/bloco.pkl','rb'))[0] if f['e']=='b-india-francesa' and f['y0']==1816]).buffer(.01); FP=FI_.union(Point(79.79,11.93).buffer(.09)).intersection(NE['IND'])
KKL=Point(79.8,10.95).buffer(.25)   # Karikal: cedida por Thanjavur em fevereiro de 1739
poe('Índia Francesa','1733-1738',FP.difference(KKL),WP+'French India; Karaikal',0); poe('Índia Francesa','1739-1749',FP,WP+'French India; Karaikal',0)
cada('nepal',NE['NPL'],{'go':'Reino de Gorkha','ma':'Reinos Malla (Catmandu, Patan e Bhaktapur)','mk':'Reino de Makwanpur (Sen)','ki':'Reinos kiratis e Sen (leste do Nepal)','cb':'Reinos Chaubisi (Lamjung, Tanahun, Palpa e outros)','bs':'Reinos Baisi (Jumla, Dailekh e outros)','dt':'Reino de Doti'},P=.02,minkm2=80)
cada('ceilao',NE['LKA'],{'k':'Reino de Kandy','h':'Ceilão Holandês'},P=.02)
# --- Sudeste Asiático
COCH='Cochinchina (senhores Nguyễn)'; TRI='Đại Việt (dinastia Lê, senhores Trịnh)'
cada('birmania',lambda y:u(y,[HAN],'MMR'),{'t':TOU},P=.04,minkm2=500)
cada('vietna',lambda y:u(y,[TRI],'VNM'),{'n':COCH,'ht':'Principado de Hà Tiên (Mạc)','cj':'Reino do Camboja'},P=.03,minkm2=250)
JAV=faixa((105.05,-6.6),(105.75,-5.95),(106.1,-5.85),(114.65,-5.87),(114.65,-8.95),(105.05,-8.95)); cada('java',lambda y:unary_union([g for n,g,_ in D[y]['IDN'] if n=='Índias Orientais Holandesas']).intersection(JAV),{'m':'Sultanato de Mataram','r':'Mataram (rebelião de Mangkubumi e Mas Said)','b':'Sultanato de Banten'},P=.02,minkm2=150)
cada('minang',lambda y:unary_union([g for n,g,_ in D[y]['IDN'] if n and n.startswith('Índias Orientais Holandesas')]).intersection(adm('IDN','Sumatera Barat')),{'g':'Reino de Pagaruyung (Minangkabau)'},P=.02)
poe('Reino de Blambangan',T,NE['IDN'].intersection(faixa((113.95,-7.75),(114.7,-7.75),(114.45,-8.9),(113.3,-8.7),(113.55,-8.1))).intersection(box(113,-9,114.47,-7.6)),WP+'Blambangan Kingdom',2)
# --- América do Norte
OHN='Wyandots, shawnees e odawas'; TRE='Treze Colônias (britânicas)'; LUI='Luisiana (França)'; CANF='Nova França (Canadá)'; AMN=[TRE,LUI,CANF]
cada('nacoes',lambda y:u(y,AMN,'USA').intersection(box(-92.6,24,-78,47.6)).difference(adm('USA','Arkansas','Missouri','Louisiana','Iowa','New York').buffer(.02)),{'ck':'Nação Cherokee','cr':'Nação Creek (muscogees)','ct':'Nação Choctaw','cs':'Nação Chickasaw','pw':'Potawatomis','mi':'Miamis e delawares','oj':'Ojíbuas e odawas',
  'oh':OHN,'kk':'Kickapoos','kp':'Kaskaskias e piankashaws','sf':'Sauks e meskwakis'},P=.03,minkm2=800)
HDN='Confederação Haudenosaunee (iroqueses)'
cada('haud',lambda y:u(y,AMN,'USA').intersection(adm('USA','New York','Pennsylvania').buffer(.002)),{'hd':HDN},P=.02,minkm2=300)
NIA=adm('USA','New York').intersection(bola(-79.02,43.25,.13)); poe(CANF,T,NIA,WP+'Fort Niagara',0)
# --- América do Sul
cada('wall',adm('CHL','Bío-Bío','La Araucanía','Los Ríos').buffer(.005).intersection(NE['CHL']),{'w':'Wallmapu (mapuches independentes)'},P=.02)
cada('puel',NE['ARG'].intersection(box(-74,-52.7,-55,-32)),{'p':'Puelmapu (mapuches, ranqueles e tehuelches)'},P=.05,minkm2=3000)
cada('paraguai',NE['PRY'],{'r':'Paraguai (revolta dos comuneros)'},P=.03,minkm2=300)
# --- Magrebe
_z.clear()
cada('saara',lambda y:u(y,['Tuaregues'],'DZA').union(u(y,['Tuat, Gourara e Tidikelt (oásis independentes)','Tribos saarauis'],'DZA').intersection(box(-3.2,29.2,9,38))),{'reg':'Regência de Argel','con':'Beilhique de Constantina (Ahmed Bey)','fr':'Argélia (França)','b':'Tribos do Sul-Oranês (independentes)','abk':'Emirado de Abd el-Kader','kab':'Cabília (independente)','tri':'Tribos do interior argelino (independentes)'},P=.04,minkm2=300)
cada('fezzan',NE['LBY'],{'f':'Fezzan (Awlad Muhammad)'},P=.06,minkm2=3000)
# --- África Ocidental: um só conjunto de pontos para todos os países
dao=W('SEN MLI GIN CIV BEN BFA NER GHA NGA SLE GNB TGO').buffer(.004)
OESTE_=dict(fr='Senegal (França)',bri='Senegâmbia (britânica)',den='Futa Toro (dinastia Denianke)',hau='Estados hauçás',nup='Reino Nupe',fan='Confederação Fante',oyo='Império de Oió',cay='Reino de Cayor',wal='Reino de Waalo',jol='Reino Jolof',bao='Reinos sereres e uolofes (Baol, Sine e Salum)',fut='Imamato do Futa Toro',fuj='Imamato do Futa Jallon',kab='Reino de Kaabu',tuk='Império Tuculor',kaa='Reino de Kaarta (bambaras)',seg='Império de Ségou (bambaras)',mas='Império de Massina (Hamdallahi)',ken='Reino de Kénédougou',kon='Império de Kong',mos='Reinos mossis',axa='Império Axanti',aky='Estados akyem',
  gc='Costa do Ouro (fortes britânicos, dinamarqueses e holandeses)',dao='Reino do Daomé',pn='Reino de Porto-Novo',bog='Estados de Borgu',sok='Califado de Sokoto',bor='Império de Kanem-Bornu',
  dam='Sultanato de Damagaram (Zinder)',gob='Maradi, Gobir e Tessaoua (estados hauçás)',tua='Tuaregues',tub='Toubou (Tibesti, Borku e Ennedi)',mou='Tribos mouras e árabes (Hodh e Azawad)',yor='Reinos iorubás',lgk='Reino de Lagos',ben='Reino do Benim',**{'del':'Cidades-Estado do delta do Níger (Bonny, Brass, Calabar e outras)'},
  po='Guiné Portuguesa',bol='Bolama (britânica, reivindicada por Portugal)',sl='Serra Leoa (Granville Town)')
cada('ao',dao,OESTE_,P=.04,minkm2=250)
# --- África Central
dac=unary_union([W('TCD CMR CAF GAB COG COD'),NE['AGO'].difference(box(19,-18.5,24.5,-11)),NE['SDS'].intersection(faixa((23.5,6.6),(27.2,7.2),(28.7,5.7),(29.0,4.2),(26,4)))]).buffer(.004)
cada('ac',dac,dict(sok='Califado de Sokoto',bor='Império de Kanem-Bornu',wad='Sultanato de Wadai',bag='Sultanato de Bagirmi',kan='Kanem (tributário do Wadai)',tub='Toubou (Tibesti, Borku e Ennedi)',
  zan='Reinos azandes',dku='Sultanato de Dar al-Kuti (tributário do Wadai)',lgo='Reinos de Loango, Cacongo e Ngoyo',tio='Reino Tio (Anziku)',kgo='Reino do Congo',po='Angola (Portugal)',ovi='Reinos ovimbundos',lun='Império Lunda',ova='Reinos ovambos',
  kub='Reino Kuba',lub='Império Luba',kaz='Reino de Kazembe'),P=.05,minkm2=1500)
# --- Zambeze, Moçambique
daz=W('ZMB ZWE MOZ MWI').union(NE['AGO'].intersection(box(19,-18.5,24.5,-11))).buffer(.004)
cada('az',daz,dict(loz='Reino Lozi (Barotselândia)',kol='Reino dos makololos (Barotselândia)',bem='Reino Bemba',roz='Império Rozvi',gaz='Império de Gaza',ndb='Reino Ndebele',po='Moçambique (Portugal)',kaz='Reino de Kazembe'),P=.05,minkm2=1500)
# --- África Oriental
RU,BU=f35('Reino de Ruanda'),f35('Reino do Burundi')
dae=W('TZA KEN UGA').difference(ZANZ.buffer(.01)).buffer(.004)
SOLTA|={MSC}
cada('ae',dae,dict(zan=MSC,maz='Mombaça (mazruis)',kil='Sultanato de Kilwa',bug='Reino de Buganda',bun='Reino de Bunyoro',tor='Reino de Toro',ank='Reino de Ankole'),P=.04,minkm2=500)
poe('Reino de Ruanda',T,RU,'OpenHistoricalMap; '+WP+'Kingdom of Rwanda',0); poe('Reino do Burundi',T,BU,'OpenHistoricalMap; '+WP+'Kingdom of Burundi',0)
# --- África Austral
cada('cabo',lambda y:u(y,[CP],'ZAF'),{'x':'Povos coissãs'},P=.03,minkm2=800)
cada('sul',W('NAM BWA').buffer(.004),dict(her='Hereros',nam='Namas e orlams',ova='Reinos ovambos',tsw='Reinos tswanas'),P=.05,minkm2=1500)
poe('Reino Venda',T,f35('Reino Venda'),WP+'Venda people; Makhado',0); poe('Reino Pedi',T,f35('Reino Pedi'),WP+'Pedi people; Sekwati',0)
# --- Chifre da África
cada('ch',W('ETH ERI DJI SOL SOM').buffer(.004),dict(oro='Oromos',sid='Reinos sidamas, welayta e povos do Omo',kaf='Reino de Kaffa',har='Emirado de Harar',xoa='Reino de Xoa',ot=IO,cla='Clãs somalis',afa='Afares (Aussa e outros sultanatos)',maj='Sultanato dos Majeerteen',bej='Bejas (hadendoas, beni-amer e outros)',x=PN),P=.04,minkm2=150)
# --- Sudão
cada('sud',W('SDN SDS').buffer(.004),dict(eg='Baixa Núbia (kashifs, Egito)',dar='Sultanato de Darfur',mb='Cordofão (musabba\'at)',ot=IO,nil=PN,fun='Sultanato Funje',mam='Dongola (mamelucos)',sha='Shaigiya',nub='Montes Nuba (Taqali e outros)',bej='Bejas (hadendoas, beni-amer e outros)'),P=.05,minkm2=800)
# o que sobra da base debaixo das zonas leva o nome do governo daquele ano (lascas junto à fronteira)
corta('1733-1737','IND',None,MOG,[MAR]); corta(T,'IND PAK',None,MOG,[PJD])
corta(T,'IND',None,MAR,[COI]); corta('1733-1735','IND',box(77.5,8,80,11.3),'Reino de Madurai (naiaques)',[CARN,MOG,MAR])
corta('1733-1734','AZE ARM RUS TUR',None,'Leste do Cáucaso (ocupação otomana)',[CAZ]); corta('1733-1737','AFG',box(66,33,71.6,36),MOG,[HOT])
# --- Arquipélago indonésio: quem governava a si mesmo dentro da colônia "de papel" (arquipelago.py; a emenda continua até 1905)
import arquipelago as arq
_C=arq.celulas(NE['IDN']); _jz=unary_union([z[3] for z in Z if z[0]=='Reino de Pagaruyung (Minangkabau)' and z[1]==1733])
for n,a,b,g,f in arq.donos(_C):
    if a>1749: continue
    m=unary_union([h for q,h,_ in D[max(a,1733)]['IDN'] if q in(arq.IOH,'Sultanato de Banjar')]); poe(n,f'{a}-{min(b,1749)}',pol(make_valid(g.intersection(m).difference(_jz))),f+' (linha pelas cidades)',0)
