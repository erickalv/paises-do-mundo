# Zonas de guerra, de ocupação e reinos sem fronteira traçada, 1840-1869 (linha solta). Pontos em pontos34.txt
Z=[]; CID32='pontos34.txt (cidades; Wikipedia e Cliopatria)'
def uni(y,nomes,paises=None): return unary_union([g.buffer(1e-4) for a in (paises.split() if paises else D[y]) for n,g,_ in D[y][a] if n in nomes])
def pontos(reg,y,troca={}): return [(a,b,troca.get(f,f)) for a,b,f,_ in CID.get((reg,y),[])]
_z={}
def guerra(reg,t,dom,nomes,troca={},extra=(),**k):
    """nomes: {facção: nome}; as facções sem nome ficam com o país de baixo"""
    for y in anos(t):
        d=dom(y) if callable(dom) else dom; p=pontos(reg,y,troca)+list(extra); assert p,(reg,y)
        c=(tuple(sorted(p)),round(d.area,3),tuple(round(v,2) for v in d.bounds),str(k))
        if c not in _z: _z[c]=zona(pol(d),p,**k)
        for f,g in _z[c].items():
            if f in nomes:
                g=pol(make_valid(g.buffer(.02).intersection(d)))
                Z.append([nomes[f],y,y,g,0,CID32])
def poe(nome,t,g,fonte,c=2):
    ys=anos(t); assert not g.is_empty,nome; Z.append([nome,ys[0],ys[-1],pol(g),c,fonte])
WP='Wikipedia: '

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
    ys=sorted({k[1] for k in CID if isinstance(k,tuple) and k[0]==reg and k[1] in D})
    for y in ys:
        nm={}
        for f,l in fac.items():
            for t,n in ([(T,l)] if isinstance(l,str) else l):
                if y in anos(t): nm[f]=n
        if nm: guerra(reg,y,dom,nm,**k)
W=lambda s:unary_union([NE[a] for a in s.split()])
# --- nomes de base que mudam por causa das guerras
corta('1843-1850','URY',None,'Uruguai (governo do Cerrito, Oribe)',['Uruguai'])
corta('1864-1868','PRY',None,'Paraguai (Guerra do Paraguai)',['Paraguai']); corta('1869','PRY',None,'Paraguai (governo provisório, ocupação aliada)',['Paraguai'])
corta('1858-1859','MEX',None,'México (governo liberal, Juárez)',['México']); corta('1863-1866','MEX',None,'México (República, governo Juárez)',['México'])
corta('1864-1869','CHN',o33('Russian Empire',1875,'CHN'),'Sultanato de Ili (taranchis)')
# --- Europa
cada('hungria',lambda y:u(y,[AE],'HUN SVK ROU SRB HRV UKR'),{'h':'Hungria (governo revolucionário)'},P=.02)
UR=W('UKR RUS'); bola=lambda x,y,r:Point(x,y).buffer(r)
for t,l in(('1854',[(33.52,44.53,.12),(33.37,45.2,.07)]),('1855',[(33.5,44.55,.15),(33.37,45.2,.07),(36.5,45.34,.12),(31.6,46.53,.08)])): poe('Crimeia e Kinburn (ocupação aliada)' if t=='1855' else 'Crimeia (ocupação aliada)',t,UR.intersection(unary_union([bola(*b) for b in l])),WP+'Crimean War; Siege of Sevastopol; Battle of Kinburn',0)
# --- Ásia
cada('sepoy',lambda y:u(y,[COI],'IND').intersection(box(76.5,23.5,85,30.6)),{'re':'Norte da Índia (Rebelião de 1857)'},P=.03)
poe('Zhoushan (ocupação britânica)','1840-1845',NE['CHN'].intersection(box(121.8,29.9,122.45,30.35)),WP+'Capture of Chusan; Zhoushan',0)
poe('Ningbo e Zhenhai (ocupação britânica)','1841',NE['CHN'].intersection(bola(121.62,29.91,.13)),WP+'Battle of Ningpo; First Opium War',0)
poe('Cantão (ocupação anglo-francesa)','1857-1860',NE['CHN'].intersection(bola(113.26,23.13,.14)),WP+'Battle of Canton (1857)',0)
poe('Xangai (Sociedade da Espada Curta)','1853-1854',NE['CHN'].intersection(bola(121.49,31.22,.06)),WP+'Small Swords Society',0)
TPD=adm('CHN','Jiangsu','Anhui','Zhejiang','Jiangxi','Hubei','Hunan','Fujian','Guangdong','Guangxi','Shanghai')
cada('taiping',TPD,{'t':'Reino Celestial Taiping'},P=.03,minkm2=150)
cada('guangxi',adm('CHN','Guangxi','Guangdong'),{'dc':'Reino de Dacheng (Xunzhou, Guangxi)'},P=.03)
cada('nian',adm('CHN','Anhui','Henan','Jiangsu'),{'ni':'Nian (norte de Anhui)'},P=.03)
XJ=adm('CHN','Xinjiang').difference(adm('CHN','Xinjiang').intersection(box(73,34,80,35.2)))
cada('xinjiang',lambda y:XJ.intersection(u(y,[QI],'CHN')),{'y':'Yettishar (Emirado de Kashgar)','kuc':'Kucha (khojas de Rashidin)','kho':'Khotan (Habibullah)','dun':'Dunganes de Ürümqi'},P=.05,minkm2=5000)
cada('gansu',adm('CHN','Gansu','Ningxia','Qinghai','Shaanxi'),{'d':[('1862-1868','Dunganes de Shaanxi, Gansu e Ningxia'),('1869','Dunganes de Gansu, Ningxia e Xining')]},P=.04)
cada('yunnan',adm('CHN','Yunnan'),{'p':'Sultanato de Pingnan (Yunnan)'},P=.03)
# --- América
cada('wall',adm('CHL','Bío-Bío','La Araucanía','Los Ríos').buffer(.005).intersection(NE['CHL']),{'w':'Wallmapu (mapuches independentes)'},P=.02)
cada('puel',NE['ARG'].intersection(box(-74,-52.7,-55,-32)),{'p':'Puelmapu (mapuches, ranqueles e tehuelches)'},P=.05,minkm2=3000)
cada('farrapos',NE['BRA'].intersection(box(-58,-34,-49.5,-26.9)),{'fa':'República Rio-Grandense (Farrapos)'},P=.03)
cada('guerragrande',NE['URY'],{'de':'Uruguai (governo da Defesa, Montevidéu)'},P=.01,minkm2=20)
cada('mtparaguai',adm('BRA','Mato Grosso do Sul','Mato Grosso').intersection(box(-59,-24.5,-51,-15)),{'py':'Sul de Mato Grosso (ocupação paraguaia)'},P=.03)
cada('aliados',NE['PRY'].intersection(box(-59,-28,-54,-22)),{'al':[('1866-1868','Sul do Paraguai (ocupação aliada)')],'lo':'Paraguai (governo de Solano López)'},P=.02,minkm2=60)
cada('ingavi',lambda y:u(y,['Peru'],'PER CHL').intersection(box(-73,-21.6,-68,-13)),{'bo':'Sul do Peru (ocupação boliviana)'},P=.03)
cada('guayaquil',lambda y:u(y,['Equador'],'ECU').intersection(box(-81.2,-5.1,-77.8,1.6)),{'fr':'Guayaquil (governo de Guillermo Franco)'},P=.03)
cada('walker',NE['NIC'].intersection(box(-86.9,10.9,-84.5,12.4)),{'wa':'Rivas (William Walker)'},P=.01,minkm2=50)
cada('dominicana',NE['DOM'],{'re':'República Dominicana (governo da Restauração)'},P=.02)
MXD=NE['MEX']
cada('mexguerra',lambda y:u(y,['México','República de Yucatán'],'MEX'),{'us':'México (ocupação americana)'},P=.04,minkm2=500)
cada('reforma',lambda y:u(y,['México (governo liberal, Juárez)'],'MEX'),{'co':'México (governo conservador)'},P=.04)
cada('imperio',lambda y:u(y,['México','México (República, governo Juárez)'],'MEX'),{'fr':[('1862','México (ocupação francesa)'),('1863','México (Regência, ocupação francesa)')],'im':'Segundo Império Mexicano'},P=.04)
poe('Veracruz (ocupação espanhola)','1861',NE['MEX'].intersection(bola(-96.15,19.18,.15)),WP+'Second French intervention in Mexico',0)
cada('civil',lambda y:u(y,['Estados Unidos'],'USA').intersection(box(-107.6,24,-74.5,40.9)),{'c':'Estados Confederados da América'},P=.04,minkm2=600)
CHAC=f31('Chaco Boreal (disputado por Bolívia e Paraguai)'); poe('Chaco Boreal (disputado por Bolívia e Paraguai)',T,CHAC,WP+'Chaco War',0)
ORI=f31('Maynas, disputado (controlado pelo Peru)'); poe('Maynas, disputado (controlado pelo Peru)',T,ORI,WP+'Ecuadorian–Peruvian territorial dispute; OpenHistoricalMap',0)
# --- Nova Zelândia
cada('kingitanga',NE['NZL'].intersection(box(173.4,-40,177.2,-36.4)),{'k':'Terra do Rei maori (Kīngitanga)'},P=.02)
# --- Magrebe
_z.clear()
cada('saara',lambda y:u(y,['Tuaregues'],'DZA').union(u(y,['Tuat, Gourara e Tidikelt (oásis independentes)','Tribos saarauis'],'DZA').intersection(box(-3.2,29.2,9,38))),{'fr':'Argélia (França)','b':'Tribos do Sul-Oranês (independentes)','abk':'Emirado de Abd el-Kader','kab':'Cabília (independente)','tri':'Tribos do interior argelino (independentes)'},P=.04,minkm2=300)
cada('fezzan',NE['LBY'],{'f':'Fezzan (Awlad Sulayman)'},P=.06,minkm2=3000)
poe('Tetuão (ocupação espanhola)','1860-1861',NE['MAR'].intersection(bola(-5.36,35.58,.13)),WP+'Hispano-Moroccan War (1859–1860); Tétouan',0)
# --- África Ocidental: um só conjunto de pontos para todos os países
dao=W('SEN MLI GIN CIV BEN BFA NER GHA NGA SLE GNB TGO').buffer(.004)
OESTE_=dict(fr=[(T,'§')],cay='Reino de Cayor',wal='Reino de Waalo',jol='Reino Jolof',bao='Reinos sereres e uolofes (Baol, Sine e Salum)',fut='Imamato do Futa Toro',fuj='Imamato do Futa Jallon',kab='Reino de Kaabu',tuk='Império Tuculor',kaa='Reino de Kaarta (bambaras)',seg='Império de Ségou (bambaras)',mas='Império de Massina (Hamdallahi)',ken='Reino de Kénédougou',kon='Império de Kong',mos='Reinos mossis',axa='Império Axanti',
  gc=[('1840-1849','Costa do Ouro (fortes britânicos, dinamarqueses e holandeses)'),('1850-1869','Costa do Ouro (fortes holandeses e britânicos)')],dao='Reino do Daomé',pn=[('1840-1862 1865-1869','Reino de Porto-Novo'),('1863-1864','Reino de Porto-Novo (protetorado francês)')],bog='Estados de Borgu',sok='Califado de Sokoto',bor='Império de Kanem-Bornu',
  dam='Sultanato de Damagaram (Zinder)',gob='Maradi, Gobir e Tessaoua (estados hauçás)',tua='Tuaregues',tub='Toubou (Tibesti, Borku e Ennedi)',mou='Tribos mouras e árabes (Hodh e Azawad)',yor='Reinos iorubás',lgk='Reino de Lagos',lag='Colônia de Lagos (britânica)',ben='Reino do Benim',**{'del':'Cidades-Estado do delta do Níger (Bonny, Brass, Calabar e outras)'},
  po='Guiné Portuguesa',bol='Bolama (britânica, reivindicada por Portugal)',sl='Serra Leoa')
cada('ao',dao,OESTE_,P=.04,minkm2=250)
FR_={'SEN':'Senegal (França)','GIN':'Rios do Sul (França)','CIV':'Assinie e Grand-Bassam (França)','GNB':'Senegal (França)','MLI':'Senegal (França)','MRT':'Senegal (França)'}
Z0=Z; Z=[]
for z in Z0:
    if z[0]!='§': Z.append(z); continue
    for a,f in FR_.items():
        g=pol(z[3].intersection(NE[a])); g=unary_union([p for p in partes(limpo(g,.03) if a in('GNB','MLI','MRT') else g) if km2(p)>60])   # sem as lascas junto à fronteira do vizinho
        if not g.is_empty: Z.append([f,z[1],z[2],g,*z[4:]])
# --- África Central
dac=unary_union([W('TCD CMR CAF GAB COG COD'),NE['AGO'].difference(box(19,-18.5,24.5,-11)),NE['SDS'].intersection(faixa((23.5,6.6),(27.2,7.2),(28.7,5.7),(29.0,4.2),(26,4)))]).buffer(.004)
cada('ac',dac,dict(sok='Califado de Sokoto',bor='Império de Kanem-Bornu',wad='Sultanato de Wadai',bag='Sultanato de Bagirmi (tributário do Wadai)',kan='Kanem (tributário do Wadai)',tub='Toubou (Tibesti, Borku e Ennedi)',
  zan='Reinos azandes',dku='Sultanato de Dar al-Kuti (tributário do Wadai)',fr='Gabão (França)',lgo='Reinos de Loango, Cacongo e Ngoyo',tio='Reino Tio (Anziku)',kgo='Reino do Congo',po='Angola (Portugal)',ovi='Reinos ovimbundos',lun='Império Lunda',ova='Reinos ovambos',
  ara='Árabe-suaílis do alto Congo',kub='Reino Kuba',lub='Império Luba',yek='Reino Yeke (Garanganze)',kaz='Reino de Kazembe'),P=.05,minkm2=1500)
# --- Zambeze, Moçambique
daz=W('ZMB ZWE MOZ MWI').union(NE['AGO'].intersection(box(19,-18.5,24.5,-11))).buffer(.004)
cada('az',daz,dict(loz='Reino Lozi (Barotselândia)',kol='Reino dos makololos (Barotselândia)',bem='Reino Bemba',ngo='Reinos ngonis',gaz='Império de Gaza',ndb='Reino Ndebele',po='Moçambique (Portugal)',kaz='Reino de Kazembe',yek='Reino Yeke (Garanganze)'),P=.05,minkm2=1500)
# --- África Oriental
RU,BU=o33('Kingdom of Rwanda',1880),o33('Kingdom of Burundi',1880)
dae=W('TZA KEN UGA').difference(ZANZ.buffer(.01)).buffer(.004)
SOLTA|={'Sultanato de Zanzibar',MSC}
cada('ae',dae,dict(zan=[('1840-1855',MSC),('1856-1869','Sultanato de Zanzibar')],heh='Reino Hehe',bug='Reino de Buganda',bun='Reino de Bunyoro',tor='Reino de Toro',ank='Reino de Ankole'),P=.04,minkm2=500)
poe('Reino de Ruanda',T,RU,'OpenHistoricalMap; '+WP+'Kingdom of Rwanda',0); poe('Reino do Burundi',T,BU,'OpenHistoricalMap; '+WP+'Kingdom of Burundi',0)
# --- África Austral
cada('sul',W('NAM BWA').buffer(.004),dict(her='Hereros',nam='Namas e orlams',ova='Reinos ovambos',tsw='Reinos tswanas'),P=.05,minkm2=1500)
VEN=adm('ZAF','Limpopo').intersection(faixa((29.4,-23.25),(29.4,-22.55),(30.0,-22.35),(31.0,-22.35),(31.1,-22.9),(30.5,-23.2))); poe('Reino Venda',T,VEN,WP+'Venda people; Makhado',0)
PED=adm('ZAF','Limpopo').union(adm('ZAF','Mpumalanga')).intersection(faixa((29.5,-24.35),(29.45,-24.85),(29.8,-25.1),(30.4,-24.95),(30.5,-24.5),(30.1,-24.15))); poe('Reino Pedi (Sekhukhune)' if 0 else 'Reino Pedi','1840-1860',PED,WP+'Pedi people; Sekwati',0); poe('Reino Pedi (Sekhukhune)','1861-1869',PED,WP+'Sekukuni Wars; Sekhukhune',0)
MPU=adm('ZAF','Mpumalanga').union(adm('ZAF','Limpopo')); poe('República de Lydenburg','1856-1858',MPU.intersection(faixa((29.9,-25.95),(29.9,-25.05),(30.45,-24.9),(30.55,-24.35),(31.1,-24.2),(31.95,-24.4),(32.05,-25.9))),WP+'Lydenburg; South African Republic',0)
poe('República de Utrecht','1854-1857',u(1855,[TV],'ZAF').intersection(box(29.9,-28.2,30.75,-27.3)),WP+'Republic of Utrecht',0)
cada('basoto',lambda y:u(y,['Transorânia (bôeres e griquas)','Soberania do Rio Orange (britânica)','Estado Livre de Orange'],'ZAF'),{'b':'Reino Basoto'},P=.02)
# --- Chifre da África
cada('ch',W('ETH ERI DJI SOL SOM').buffer(.004),dict(oro='Oromos',sid='Reinos sidamas, welayta e povos do Omo',kaf='Reino de Kaffa',har='Emirado de Harar',xoa='Reino de Xoa',egi='Massawa (Egito)',ot=IO,cla='Clãs somalis',afa='Afares (Aussa e outros sultanatos)',maj='Sultanato dos Majeerteen',zan=[('1843-1855','Costa do Benadir (Mascate e Omã)'),('1856-1869','Costa do Benadir (Zanzibar)')],zei='Zeila (vilaiete otomano do Iêmen)',sud='Sudão Egípcio',x=PN),P=.04,minkm2=150)
# --- Sudão
cada('sud',W('SDN SDS').buffer(.004),dict(eg='Sudão Egípcio',dar='Sultanato de Darfur',ot=IO,nil=PN),P=.05,minkm2=800)
