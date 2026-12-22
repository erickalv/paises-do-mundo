# Zonas de guerra, de ocupação e reinos sem fronteira traçada, 1870-1899 (linha solta). Pontos em pontos33.txt
Z=[]; CID32='pontos33.txt (cidades; Wikipedia e Cliopatria)'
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
# --- Europa
guerra('franca','1870',lambda y:u(y,['França'],'FRA').intersection(EURB),{'al':'Norte e leste da França (ocupação alemã)'},minkm2=100,P=.015)
cada('carlista',NE['ESP'].intersection(box(-4.6,40.5,3.4,44)),{'c':'País Basco, Navarra e interior da Catalunha (carlistas)'},minkm2=150)
guerra('bulg77','1877',lambda y:u(y,[IO],'BGR SRB MKD KOS').union(u(y,[IO],'ROU')),{'ru':'Bulgária (Guerra Russo-Turca)','se':'Niš e Pirot (ocupação sérvia)'})
guerra('tessalia','1897',lambda y:u(y,['Grécia'],'GRC').intersection(box(20.9,38.6,23.6,40.25)),{'ot':'Tessália (ocupação otomana)'},minkm2=80)
poe('Cantão de Cartagena','1873',adm('ESP','Murcia').intersection(Point(-.98,37.6).buffer(.16)),WP+'Cantonal rebellion; Canton of Cartagena',0)
# --- Ásia
XJ=adm('CHN','Xinjiang').difference(adm('CHN','Xinjiang').intersection(box(73,34,80,35.2))); cada('xinjiang',lambda y:XJ.intersection(u(y,[QI],'CHN')),{'y':'Yettishar (Emirado de Kashgar)'},P=.05,minkm2=5000)
cada('gansu',adm('CHN','Gansu','Ningxia','Qinghai'),{'d':'Dunganes de Gansu, Ningxia e Xining'},P=.04)
cada('yunnan',adm('CHN','Yunnan'),{'p':'Sultanato de Pingnan (Yunnan)'},P=.03)
cada('liao94',adm('CHN','Liaoning'),{'jp':'Liaodong (ocupação japonesa)'},P=.03)
cada('tonquim',lambda y:u(y,['Tonquim'],'VNM'),{'f':'Delta do Tonquim (ocupação francesa)','c':'Alto Tonquim (tropas Qing e Bandeiras Negras)'},P=.03)
cada('afega',lambda y:u(y,['Afeganistão','Áreas tribais pashtuns e Chitral'],'AFG PAK'),{'br':'Afeganistão (ocupação britânica)'},P=.04)
cada('filip99',lambda y:u(y,['Filipinas (EUA)'],'PHL'),{'re':'Primeira República Filipina'},P=.03,minkm2=150)
cada('aceh',adm('IDN','Aceh'),{'a':'Aceh (resistência do sultanato)'},P=.02)
# --- América
cada('wall',adm('CHL','Bío-Bío','La Araucanía','Los Ríos').buffer(.005).intersection(NE['CHL']),{'w':'Wallmapu (mapuches independentes)'},P=.02)
cada('puel',NE['ARG'].intersection(box(-74,-52.7,-55,-32)),{'p':'Puelmapu (mapuches, ranqueles e tehuelches)'},P=.05,minkm2=3000)
cada('lima',lambda y:u(y,['Peru'],'PER').intersection(box(-82,-17,-73,-4)),{'cl':'Lima e costa do Peru (ocupação chilena)'},P=.03,minkm2=300)
CHAC=f31('Chaco Boreal (disputado por Bolívia e Paraguai)'); VOC=adm('PRY','Presidente Hayes').intersection(faixa((-57.55,-25.35),(-57.9,-25.0),(-58.6,-24.4),(-59.6,-24.0),(-60.2,-23.6),(-58.9,-23.38),(-57.55,-23.44),(-57.0,-24.2),(-57.3,-25.0)))
poe('Chaco Boreal (disputado por Bolívia e Paraguai)',T,CHAC,WP+'Chaco War',0); poe('Villa Occidental, disputada (controlada pela Argentina)','1870-1877',VOC.intersection(NE['PRY']),WP+'Villa Hayes; Presidente Hayes Department',0)
ORI=f31('Maynas, disputado (controlado pelo Peru)'); poe('Maynas, disputado (controlado pelo Peru)',T,ORI,WP+'Ecuadorian–Peruvian territorial dispute; OpenHistoricalMap',0)
poe('Desterro (governo federalista)','1893',NE['BRA'].intersection(box(-48.7,-27.9,-48.3,-27.35)),WP+'Federalist Revolution; Florianópolis',0)
# --- Nova Zelândia: a aukati (linha do King Country), até Tāwhiao depor as armas em julho de 1881
cada('kingitanga',NE['NZL'].intersection(box(173.4,-40,177.2,-36.4)),{'k':'Terra do Rei maori (Kīngitanga)'},P=.02)
# --- Argélia
_z.clear()
cada('saara',lambda y:u(y,['Tuaregues'],'DZA').union(u(y,['Tuat, Gourara e Tidikelt (oásis independentes)','Tribos saarauis'],'DZA').intersection(box(-3.2,29.2,9,38))),{'fr':'Argélia (França)','b':'Tribos do Sul-Oranês (independentes)'},P=.04,minkm2=1500)
# --- África Ocidental: um só conjunto de pontos para todos os países
WD=W('SEN MLI GIN CIV BEN BFA NER GHA NGA'); WD1=W('GNB SLE'); TG=NE['TGO']
def dao(y):
    g=[WD]; 
    if y<=1895: g.append(NE['SLE'])
    if y<=1885: g.append(NE['GNB'])
    if y<=1883: g.append(TG)
    d=unary_union(g).buffer(.004)
    return d.difference(u(y,['Togolândia'],'GHA')) if y>=1884 else d
OESTE_=dict(fr=[('1870-1894','§')],cay='Reino de Cayor',jol='Reino Jolof',bao='Reinos sereres e uolofes (Baol, Sine e Salum)',fut='Imamato do Futa Toro',fuj='Imamato do Futa Jallon',tuk='Império Tuculor',sam='Império de Samori (Wassoulou)',sd=[('1870-1894','Sudão Francês')],ken='Reino de Kénédougou',kon='Império de Kong',mos='Reinos mossis',axa='Império Axanti',axb='Axanti (protetorado britânico)',
  gc=[('1870-1871','Costa do Ouro (fortes holandeses e britânicos)'),('1872-1899','Costa do Ouro')],dag='Reinos de Dagbon, Gonja e Mamprusi',dao='Reino do Daomé',dfr=[('1870-1894','Daomé e dependências (França)')],pn=[('1870-1882','Reino de Porto-Novo'),('1883-1899','Reino de Porto-Novo (protetorado francês)')],bog='Estados de Borgu',sok='Califado de Sokoto',bor='Império de Kanem-Bornu',rab='Bornu (domínio de Rabih)',
  dam='Sultanato de Damagaram (Zinder)',gob='Maradi, Gobir e Tessaoua (estados hauçás)',tua='Tuaregues',tub='Toubou (Tibesti, Borku e Ennedi)',mou='Tribos mouras e árabes (Hodh e Azawad)',yor='Reinos iorubás',lgp='Protetorado de Lagos (britânico)',lag='Colônia de Lagos (britânica)',ben='Reino do Benim',**{'del':'Cidades-Estado do delta do Níger (Bonny, Brass, Calabar e outras)'},
  oil=[('1870-1892','Protetorado dos Rios do Petróleo (britânico)'),('1893-1899','Protetorado da Costa do Níger (britânico)')],rnc='Companhia Real do Níger (britânica)',po=[('1870-1885','Guiné Portuguesa')],sl=[('1870-1895','Serra Leoa')])
cada('ao',dao,OESTE_,P=.04,minkm2=250)
FR_={'SEN':lambda y:'Senegal (França)','GIN':lambda y:'Rios do Sul (França)' if y<1891 else 'Guiné Francesa','CIV':lambda y:'Assinie e Grand-Bassam (França)' if y<1889 else 'Costa do Marfim (França)','GNB':lambda y:'Senegal (França)','MLI':lambda y:'Senegal (França)','MRT':lambda y:'Senegal (França)','BEN':lambda y:'Daomé e dependências (França)'}
Z0=Z; Z=[]
for z in Z0:
    if z[0]!='§': Z.append(z); continue
    for a,f in FR_.items():
        g=pol(z[3].intersection(NE[a])); g=unary_union([p for p in partes(limpo(g,.03) if a in('GNB','MLI','MRT') else g) if km2(p)>60])   # sem as lascas junto à fronteira do vizinho
        if not g.is_empty: Z.append([f(z[1]),z[1],z[2],g,*z[4:]])
# --- África Central
def dac(y):
    g=[NE['TCD'],NE['CMR'],NE['CAF']]
    if y<=1884: g+=[NE['GAB'],NE['COG']]
    if y<=1890: g+=[NE['AGO'].difference(box(19,-18.5,24.5,-11))]
    g+=[NE['COD'],NE['SDS'].intersection(faixa((23.5,6.6),(27.2,7.2),(28.7,5.7),(29.0,4.2),(26,4)))]
    return unary_union(g).buffer(.004)
cada('ac',dac,dict(sok='Califado de Sokoto',bor='Império de Kanem-Bornu',rab='Bornu (domínio de Rabih)',wad='Sultanato de Wadai',bag=[('1870-1892','Sultanato de Bagirmi (tributário do Wadai)'),('1893-1896','Bagirmi (domínio de Rabih)'),('1897-1899','Sultanato de Bagirmi (protetorado francês)')],kan='Kanem (tributário do Wadai)',tub=[('1870-1898','Toubou (Tibesti, Borku e Ennedi)'),('1899','Toubou e Senússia (Borku, Ennedi e Tibesti)')],
  zan='Reinos azandes',dku=[('1870-1896','Sultanato de Dar al-Kuti (tributário do Wadai)'),('1897-1899','Dar al-Kuti (protetorado francês)')],fr=[('1870-1879','Gabão (França)'),('1880-1884','Congo Francês')],lgo='Reinos de Loango, Cacongo e Ngoyo',tio='Reino Tio (Anziku)',kgo='Reino do Congo',po='Angola (Portugal)',ovi='Reinos ovimbundos',lun='Império Lunda',ova='Reinos ovambos',aic='Associação Internacional do Congo',
  ara=[('1870-1874','Árabe-suaílis do alto Congo'),('1875-1892','Estado de Tippu Tip (Utetera)')],kub='Reino Kuba',lub='Império Luba',yek='Reino Yeke (Garanganze)'),P=.05,minkm2=1500)
# --- Zambeze, Moçambique
def daz(y):
    g=[NE['ZMB'],NE['ZWE'],NE['MOZ']]+([NE['MWI'],NE['AGO'].intersection(box(19,-18.5,24.5,-11))] if y<=1890 else []); return unary_union(g).buffer(.004)
cada('az',daz,dict(loz='Reino Lozi (Barotselândia)',bem='Reino Bemba',ngo='Reinos ngonis',gaz='Império de Gaza',ndb='Reino Ndebele',po=[('1870-1890','Moçambique (Portugal)')],kaz='Reino de Kazembe',yek='Reino Yeke (Garanganze)'),P=.05,minkm2=1500)
# --- África Oriental
RU,BU=ohm('Kingdom of Rwanda',1880),ohm('Kingdom of Burundi',1880)
def dae(y): return unary_union([NE['TZA'],NE['KEN'],NE['UGA']]).difference(ZANZ.buffer(.01)).buffer(.004) if y<=1887 else NE['TZA'].union(NE['UGA']).difference(ZANZ.buffer(.01))
SOLTA|={'Sultanato de Zanzibar'}
cada('ae',dae,dict(zan='Sultanato de Zanzibar',abu='Costa suaíli (revolta de Abushiri)',mir='Reino de Mirambo (Urambo)',heh='Reino Hehe',bug='Reino de Buganda',bun='Reino de Bunyoro',tor='Reino de Toro',ank='Reino de Ankole',ibe='Uganda (Cia. Imperial Britânica da África Oriental)',uga='Uganda',egi=[('1870-1883','Sudão Egípcio'),('1884-1888','Equatória (Emin Paxá, Egito)')]),P=.04,minkm2=500)
poe('Reino de Ruanda','1870-1896',RU,'OpenHistoricalMap; '+WP+'Kingdom of Rwanda',0); poe('Reino do Burundi','1870-1898',BU,'OpenHistoricalMap; '+WP+'Kingdom of Burundi',0)
# --- África Austral
def dsu(y): return NE['NAM'].union(NE['BWA']).buffer(.004).difference(WB.buffer(.01)) if y<=1883 else NE['BWA'] if y==1884 else BN
cada('sul',dsu,dict(her='Hereros',nam='Namas e basters',ova='Reinos ovambos',tsw='Reinos tswanas'),P=.05,minkm2=1500)
poe('Estados de Stellaland e Goshen','1882-1884',NE['ZAF'].intersection(faixa((24.0,-27.4),(24.0,-26.6),(24.5,-26.1),(25.2,-25.75),(25.65,-25.75),(25.6,-26.1),(25.3,-26.6),(24.9,-27.4))),WP+'Stellaland; State of Goshen',0)
VEN=adm('ZAF','Limpopo').intersection(faixa((29.4,-23.25),(29.4,-22.55),(30.0,-22.35),(31.0,-22.35),(31.1,-22.9),(30.5,-23.2))); poe('Reino Venda',"1870-1897",VEN,WP+'Venda people; Makhado',0)
PED=adm('ZAF','Limpopo').union(adm('ZAF','Mpumalanga')).intersection(faixa((29.5,-24.35),(29.45,-24.85),(29.8,-25.1),(30.4,-24.95),(30.5,-24.5),(30.1,-24.15))); poe('Reino Pedi (Sekhukhune)','1870-1878',PED,WP+'Sekukuni Wars; Sekhukhune',0)
guerra('guerraboer','1899',lambda y:u(y,[CP,'Colônia de Natal'],'ZAF').intersection(box(20,-33,33,-24)),{'bo':'Norte do Natal e do Cabo (ocupação bôer)'},P=.03)
# --- Chifre da África
def dch(y): return unary_union([NE['ETH'].buffer(.004)]+([NE['ERI']] if y<=1889 else [])+([NE['DJI']] if y<=1883 else [])+([NE['SOL']] if y<=1883 else [])+([NE['SOM']] if y<=1888 else []))
cada('ch',dch,dict(xoa='Reino de Xoa',oro='Oromos',sid='Reinos sidamas, welayta e povos do Omo',kaf='Reino de Kaffa',har='Emirado de Harar',egi=[('1870-1884','§')],cla='Clãs somalis',afa='Afares (Aussa e outros sultanatos)',ita=[('1882-1884','Assab (Itália)'),('1885-1889','Possessões italianas do Mar Vermelho')],it95='Tigré (ocupação italiana)',maj='Sultanato dos Majeerteen',hob='Sultanato de Hobyo',zan='Costa do Benadir (Zanzibar)',zei='Zeila (vilaiete otomano do Iêmen)',sud=[('1870-1884',SE),('1885-1889',SM)],x=PN),P=.04,minkm2=300)
Z0=Z; Z=[]
for z in Z0:
    if z[0]!='§': Z.append(z); continue
    for n,d in (('Massawa e Keren (Egito)',NE['ERI']),('Harar, Zeila e Berbera (Egito)' if z[1]>=1875 else 'Berbera (Egito)',W('ETH SOL SOM DJI'))):
        g=pol(z[3].intersection(d)); g=unary_union([p for p in partes(g) if km2(p)>25])
        if not g.is_empty: Z.append([n,z[1],z[2],g,*z[4:]])
poe('Obock (França)','1884',NE['DJI'].intersection(box(42.9,11.7,43.5,12.4)),WP+'French Somaliland; Obock',0) if 0 else None   # a Somalilândia Francesa já vale desde 1884
# --- Sudão
todo('1885-1897','SDN',SM); todo('1898','SDN',SO_); SOLTA|=set()
def dsd(y): return NE['SDN'].union(NE['SDS']).buffer(.004) if y<=1896 else NE['SDN'].union(NE['SDS']).difference(LADO.buffer(.01)).buffer(.004)
cada('sud',dsd,dict(eg=[('1870-1883',SE),('1884-1888','Equatória (Emin Paxá, Egito)')],mah=[('1881-1898',SM)],dar='Sultanato de Darfur',it='Kassala (ocupação italiana)',egi='Suakin e Wadi Halfa (Egito)',ang=SO_),P=.05,minkm2=1500)
# Emin Paxá só na Equatória: em 1884 as guarnições do norte ainda eram o Sudão Egípcio
Z=[z for z in Z if not(z[0]=='Equatória (Emin Paxá, Egito)' and z[1]==1884)]
G=zona(pol(NE['SDN'].union(NE['SDS'])),pontos('sud',1884),P=.05)['eg']; Z.append(['Equatória (Emin Paxá, Egito)',1884,1884,pol(G.intersection(box(28,3,34,7.6))),0,CID32])
