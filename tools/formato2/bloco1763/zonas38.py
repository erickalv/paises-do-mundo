# Zonas de guerra, de ocupação e reinos sem fronteira traçada, 1763-1788 (linha solta). Pontos em pontos38.txt
import shapely
Z=[]; CID32='pontos38.txt (cidades; Wikipedia e Cliopatria)'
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
# --- Europa e Mediterrâneo
IOS=['Império Otomano']
cada('janina',lambda y:u(y,IOS,'GRC ALB MKD'),{'ali':'Paxalato de Janina (Ali Paxá)'},P=.03)
poe('Confederação de Souli',T,u(1788,IOS,'GRC').intersection(bola(20.62,39.36,.14)),WP+'Souli; Souliotes',0)
cada('corsega',NE['FRA'].intersection(COR),{'ge':'República de Gênova','fr':'Córsega (ocupação francesa)'},P=.01,minkm2=15)
CIC=unary_union([p for p in partes(NE['GRC'].intersection(box(24.2,36.25,26.15,38.05))) if not p.intersects(box(24,37.5,24.35,38.1))]); poe('Cíclades (ocupação russa)','1771-1773',CIC,WP+'Russo-Turkish War (1768–1774); Orlov revolt; Paros',0)
cada('hetman',lambda y:u(y,[IR],'UKR RUS').intersection(box(29.5,48.8,36.5,54)),{'h':'Hetmanato Cossaco (sob suserania russa)'},P=.02)
cada('pugachev',lambda y:u(y,[IR],'RUS KAZ').intersection(box(47,50.5,61.5,58.5)),{'p':'Revolta de Pugachev (cossacos e basquires)'},P=.04,minkm2=1500)
poe('Yedisan (ocupação russa)','1788',NE['UKR'].intersection(bola(31.54,46.62,.3)),WP+'Siege of Ochakov (1788)',0)   # Ochakov tomada em 17 de dezembro de 1788
for q in Z:
    if q[0].startswith('Revolta de Pug'): q[3]=q[3].difference(bola(55.1,51.77,.16))   # Oremburgo resistiu ao cerco
poe('Benevento e Pontecorvo (ocupação napolitana)','1768-1773',h(2696926).union(h(2696923)),'OpenHistoricalMap; '+WP+'Pope Clement XIII; Pope Clement XIV',0)
# --- Oriente Médio e Irã
cada('levante',W('ISR LBN SYR JOR PSX').buffer(.004).intersection(box(34,31,36.8,34.8)),{'z':'Galileia (Zahir al-Umar)','ru':'Beirute (ocupação russa)'},P=.012,minkm2=40)
poe('Baçorá (ocupação persa)','1776-1778',NE['IRQ'].intersection(bola(47.75,30.55,.55)),WP+'Siege of Basra (1775–1776)',0)
cada('egito',lambda y:u(y,['Egito (Ali Bey al-Kabir)',EGM],'EGY'),{'m':'Alto Egito (mamelucos)','hw':'Alto Egito (Hawwara, xeque Humam)'},P=.05,minkm2=800)
cada('persia',lambda y:u(y,['Pérsia'],'IRN'),{'z':'Império Zande (sucessores de Karim Khan)','a':KAZE,'j':'Mazandarão e Astarabad (Qajar)'},P=.05,minkm2=1500)
DIR='Emirado de Diriyah (Primeiro Estado Saudita)'
cada('hasa',lambda y:u(y,['Tribos árabes'],'SAU'),{'k':BKH,'d':[('1763-1786',DIR)],'r':'Riade (Dahham ibn Dawwas)'},P=.05,minkm2=600)
for q in Z37:
    if q[0]==BKH and q[1]==1789: poe(BKH,'1787-1788',shapely.make_valid(q[3]) if not isinstance(q[3],str) else shapely.from_wkt(q[3]),'desenho de 1789 (zonas37.py)',2)   # com Diriyah já em todo o Négede, vale o desenho de 1789
# --- Índia e Nepal
DUR='Império Durrani'; MAR='Confederação Maratha'; AWA='Awadh (nababos)'
SIKG='Império Sikh'; COLI='Estados rajaputes das colinas do Punjab'; CARN='Nababado do Carnático (Arcot)'; RAJ='Reinos rajputes (tributários dos maratas)'
BGA='Nababado de Bengala (tutelado pela Companhia Britânica)'
domI=lambda y:pol(u(y,[COI,MAR,AWA,SIKG,CARN],'IND PAK').union(u(y,[RAJ],'IND').intersection(box(76.7,26.6,78.3,28.3)) if y<1785 else Point()).union(u(y,[COI],'BGD') if y<1773 else Point()).intersection(box(68,7.9,92.7,36.9))) 
cada('india',lambda y:make_valid(domI(y).buffer(.004)),dict(b=COI,m=MAR,a=AWA,g='Reino de Garhwal',h=COLI,mw='Estados sikhs de Malwa',k='Reino de Kutch',
  mi='Confederação Sikh (misls)',ka='Nababado de Kasur',ct='Chefias do oeste do Punjab (siais, tiwanas e outros)',mu='Nababado de Multan (Sadozai)',d=DUR,l='Reino de Ladakh (dinastia Namgyal)',ba='Baltistão (maqpons de Skardu)',
  hy='Estado de Hyderabad (Nizam)',my='Reino de Mysore',co='Reino de Cochim',tr='Reino de Travancore',cg='Reino de Coorg',th='Reino de Thanjavur',c=CARN,ku='Reino de Kumaon',sa='Reino de Sambalpur',bu='Reinos bundelas (Bundelkhand)',
  mg='Império Mogol',nj='Rohillas de Najibabad e Saharanpur',ro='Rohilkhand (chefias rohillas)',fb='Nababado de Farrukhabad (Bangash)',jt='Reino de Bharatpur (jats)',rj=RAJ,nb=BGA,cb='Reino de Cooch Behar (tributário do Butão)',cn='Chefias de Chota Nagpur (nagvanshis, cheros e outros)',
  bh='Nababado de Bharuch',gm='Reino de Garha-Mandla (gonds)',bs='Reino de Bastar',pj='Punjab (disputado entre a Confederação Sikh e o Império Durrani)',kd='Nababado de Cuddapah',gy='Gooty (Murari Rao Ghorpade)',cd='Chitradurga (naiaques)',sv='Nababado de Savanur',
  zm='Reinos do Malabar (Calicute, Cananor e outros)',yk='Madurai (Yusuf Khan)',mv='Reinos maravas (Ramnad e Sivaganga)'),P=.03,minkm2=400)
FI_=unary_union([f['g'] for f in pickle.load(open('../b36/bloco.pkl','rb'))[0] if f['e']=='b-india-francesa' and f['y0']==1816]).buffer(.01); FP=FI_.union(Point(79.79,11.93).buffer(.09)).intersection(NE['IND'])
for a_ in ('1763-1764','1778-1784'): poe('Índia Francesa (ocupação britânica)',a_,FP,WP+'French India; Siege of Pondicherry (1778); Treaty of Paris (1783)',0)
for a_ in ('1765-1777','1785-1788'): poe('Índia Francesa',a_,FP,WP+'French India',0)
cada('nepal',NE['NPL'],{'go':[('1763-1767','Reino de Gorkha'),('1768-1788','Nepal')],'ma':'Reinos Malla (Catmandu, Patan e Bhaktapur)','ki':'Reinos kiratis e Sen (leste do Nepal)','cb':'Reinos Chaubisi (Lamjung, Tanahun, Palpa e outros)','bs':'Reinos Baisi (Jumla, Dailekh e outros)','dt':'Reino de Doti'},P=.02,minkm2=80)
poe('Reinos Malla (Catmandu, Patan e Bhaktapur)','1768',NE['NPL'].intersection(bola(85.45,27.68,.07)),WP+'Battle of Bhaktapur (1769)',0)
cada('ceilao',NE['LKA'],{'k':'Reino de Kandy','h':'Ceilão Holandês'},P=.02)
# --- Sudeste Asiático
TAY='Vietnã (dinastia Tây Sơn)'; COCH='Cochinchina (senhores Nguyễn)'; LEQ='Đại Việt (dinastia Lê, ocupação Qing)'
cada('vietna',lambda y:u(y,[TAY],'VNM'),{'tr':'Đại Việt (dinastia Lê, senhores Trịnh)','n':COCH,'t':[('1763-1777','Tây Sơn (rebelião)'),('1778-1788',TAY)],'q':LEQ,'ht':'Principado de Hà Tiên (Mạc)','si':'Hà Tiên (ocupação siamesa)'},P=.03,minkm2=250)
cada('minang',lambda y:unary_union([g for n,g,_ in D[y]['IDN'] if n and n.startswith('Índias Orientais Holandesas')]).intersection(adm('IDN','Sumatera Barat')),{'g':'Reino de Pagaruyung (Minangkabau)'},P=.02)
poe('Reino de Blambangan','1763-1766',NE['IDN'].intersection(faixa((113.95,-7.75),(114.7,-7.75),(114.45,-8.9),(113.3,-8.7),(113.55,-8.1))).intersection(box(113,-9,114.47,-7.6)),WP+'Blambangan Kingdom',2)
poe('Manila (ocupação britânica)','1763',NE['PHL'].intersection(bola(120.97,14.55,.17)),WP+'British occupation of Manila',0)
# --- América do Norte
OHN='Wyandots, shawnees e odawas'
cada('nacoes',lambda y:u(y,[EUA,TRE,TRR,RES,QUE,FOC,NES],'USA').intersection(box(-92.6,24,-78,47.6)).difference(adm('USA','Arkansas','Missouri','Louisiana','Iowa','New York').buffer(.02)),{'ck':'Nação Cherokee','cr':'Nação Creek (muscogees)','ct':'Nação Choctaw','cs':'Nação Chickasaw','pw':'Potawatomis','mi':'Miamis e delawares','oj':'Ojíbuas e odawas',
  'oh':OHN,'kk':'Kickapoos','kp':'Kaskaskias e piankashaws','sf':'Sauks e meskwakis'},P=.03,minkm2=800)
HDN='Confederação Haudenosaunee (iroqueses)'
cada('haud',lambda y:u(y,[EUA,TRE,TRR,RES,QUE],'USA').intersection(adm('USA','New York','Pennsylvania').buffer(.002)),{'hd':HDN},P=.02,minkm2=300)
BRI='Zonas sob ocupação britânica (Guerra da Independência)'
cada('eua',lambda y:u(y,[EUA,TRR],'USA').intersection(box(-83.5,30.5,-68,45)),{'b':BRI},P=.012,minkm2=40)
poe(BRI,'1783',adm('USA','Maine').intersection(bola(-68.8,44.39,.13)),WP+'Penobscot Expedition; Castine, Maine',0)
QUEN='Montreal (ocupação americana)'
cada('canada75',lambda y:u(y,[QUE],'CAN').intersection(box(-76.5,44.9,-69,48)),{'a':QUEN},P=.015,minkm2=60)
for q in Z:
    if q[0]==QUEN: q[3]=q[3].difference(bola(-71.23,46.82,.07))   # a cidade de Quebec resistiu (31 de dezembro de 1775)
for a_,l_ in(('1778-1782',[(-89.92,37.97,.16),(-90.19,38.57,.14)]),('1779-1782',[(-87.53,38.68,.16)])):
    for x_,y_,r_ in l_: poe(EUA,a_,NE['USA'].intersection(bola(x_,y_,r_)).difference(ohm('Viceroyalty of New Spain',1780,'USA')),WP+'Illinois campaign; Siege of Fort Vincennes',0)
poe(QUE,'1776-1782',adm('USA','New York').intersection(bola(-79.02,43.25,.13)),WP+'Fort Niagara',0)
cada('franklin',lambda y:u(y,[EUA],'USA').intersection(adm('USA','Tennessee')),{'fk':'Estado de Franklin'},P=.015,minkm2=100)
# --- América do Sul
cada('rgs',adm('BRA','Rio Grande do Sul').intersection(NE['BRA']),{'e':'Rio Grande (ocupação espanhola)'},P=.02,minkm2=300)
cada('tupac',lambda y:u(y,[PRV,PLA],'PER BOL'),{'t':'Rebelião de Túpac Amaru II'},P=.02,minkm2=300)
cada('wall',adm('CHL','Bío-Bío','La Araucanía','Los Ríos').buffer(.005).intersection(NE['CHL']),{'w':'Wallmapu (mapuches independentes)'},P=.02)
cada('puel',NE['ARG'].intersection(box(-74,-52.7,-55,-32)),{'p':'Puelmapu (mapuches, ranqueles e tehuelches)'},P=.05,minkm2=3000)
# --- Magrebe
_z.clear()
cada('saara',lambda y:u(y,['Tuaregues'],'DZA').union(u(y,['Tuat, Gourara e Tidikelt (oásis independentes)','Tribos saarauis'],'DZA').intersection(box(-3.2,29.2,9,38))),{'reg':'Regência de Argel','con':'Beilhique de Constantina (Ahmed Bey)','fr':'Argélia (França)','b':'Tribos do Sul-Oranês (independentes)','abk':'Emirado de Abd el-Kader','kab':'Cabília (independente)','tri':'Tribos do interior argelino (independentes)'},P=.04,minkm2=300)
cada('fezzan',NE['LBY'],{'f':'Fezzan (Awlad Muhammad)'},P=.06,minkm2=3000)
# --- África Ocidental: um só conjunto de pontos para todos os países
dao=W('SEN MLI GIN CIV BEN BFA NER GHA NGA SLE GNB TGO').buffer(.004)
OESTE_=dict(fr='Senegal (França)',bri='Senegâmbia (britânica)',den='Futa Toro (dinastia Denianke)',hau='Estados hauçás',nup='Reino Nupe',fan='Confederação Fante',oyo='Império de Oió',cay='Reino de Cayor',wal='Reino de Waalo',jol='Reino Jolof',bao='Reinos sereres e uolofes (Baol, Sine e Salum)',fut='Imamato do Futa Toro',fuj='Imamato do Futa Jallon',kab='Reino de Kaabu',tuk='Império Tuculor',kaa='Reino de Kaarta (bambaras)',seg='Império de Ségou (bambaras)',mas='Império de Massina (Hamdallahi)',ken='Reino de Kénédougou',kon='Império de Kong',mos='Reinos mossis',axa='Império Axanti',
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
poe('Baía de Delagoa (Companhia Austríaca)','1777-1780',NE['MOZ'].intersection(bola(32.6,-25.95,.16)),WP+'Austrian East India Company; Delagoa Bay',0)
cada('sul',W('NAM BWA').buffer(.004),dict(her='Hereros',nam='Namas e orlams',ova='Reinos ovambos',tsw='Reinos tswanas'),P=.05,minkm2=1500)
poe('Reino Venda',T,f35('Reino Venda'),WP+'Venda people; Makhado',0); poe('Reino Pedi',T,f35('Reino Pedi'),WP+'Pedi people; Sekwati',0)
0 and cada('sul_af',lambda y:u(y,[SOT,TVN,TON],'ZAF'),dict(nd='Reino Ndebele (Mzilikazi)',gr='Philippolis (griquas)',ba='Reino Basoto',so=[('1836-1839',SOT)]),P=.03,minkm2=300)
# --- Chifre da África
cada('ch',W('ETH ERI DJI SOL SOM').buffer(.004),dict(oro='Oromos',sid='Reinos sidamas, welayta e povos do Omo',kaf='Reino de Kaffa',har='Emirado de Harar',xoa='Reino de Xoa',ot=IO,cla='Clãs somalis',afa='Afares (Aussa e outros sultanatos)',maj='Sultanato dos Majeerteen',bej='Bejas (hadendoas, beni-amer e outros)',x=PN),P=.04,minkm2=150)
# --- Sudão
cada('sud',W('SDN SDS').buffer(.004),dict(eg='Baixa Núbia (kashifs, Egito)',dar='Sultanato de Darfur',mb='Cordofão (musabba\'at)',ot=IO,nil=PN,fun='Sultanato Funje',mam='Dongola (mamelucos)',sha='Shaigiya',nub='Montes Nuba (Taqali e outros)',bej='Bejas (hadendoas, beni-amer e outros)'),P=.05,minkm2=800)
# o que sobra da base debaixo das zonas leva o nome do governo daquele ano (lascas junto à fronteira)
corta('1763-1786','VNM',None,'Đại Việt (dinastia Lê, senhores Trịnh)',[TAY]); corta('1763-1764','BGD',None,BGA,[COI])
corta('1763-1764','IND PAK',None,'Punjab (disputado entre a Confederação Sikh e o Império Durrani)',[SIKG]); corta('1765-1788','IND PAK',None,'Confederação Sikh (misls)',[SIKG])
