# Zonas de guerra, de ocupação e reinos sem fronteira traçada, 1815-1839 (linha solta). Pontos em pontos35.txt
Z=[]; CID32='pontos35.txt (cidades; Wikipedia e Cliopatria)'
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
SRV='Sérvia'
cada('servia',lambda y:u(y,[IO],'SRB BIH'),{'s':SRV},P=.02)
GRD=lambda y:u(y,[IO],'GRC')
cada('grecia',GRD,{'g':[('1821-1828','Grécia (Guerra de Independência)'),('1829-1831','Estado Helênico')]},P=.02,minkm2=20)
cada('janina',lambda y:u(y,[IO],'GRC ALB MKD'),{'ali':[('1815-1819','Paxalato de Janina (Ali Paxá)')]},P=.03)
poe('Paxalato de Janina (Ali Paxá)','1820-1821',NE['GRC'].intersection(bola(20.85,39.67,.1)),WP+'Ali Pasha of Ioannina',0)
cada('bulgaria',lambda y:u(y,[IO],'BGR ROU'),{'ru':'Dobruja e leste da Bulgária (ocupação russa)'},P=.03)
poe('Silistra (ocupação russa)','1830-1835',W('BGR ROU').intersection(bola(27.27,44.08,.12)),WP+'Silistra; Treaty of Adrianople (1829)',0)
cada('liberais',lambda y:u(y,['Portugal (reinado de D. Miguel)'],'PRT'),{'li':'Portugal (governo liberal, D. Maria II)'},P=.02,minkm2=20)
cada('carlistas',lambda y:u(y,['Espanha'],'ESP').intersection(box(-4.6,39.6,3.4,44)),{'c':'Espanha (carlistas, D. Carlos)'},P=.02,minkm2=150)
poe('Ancona (ocupação francesa)','1832-1837',NE['ITA'].intersection(bola(13.5,43.6,.07)),WP+'Ancona; Papal States',0)
# --- Oriente Médio e Cáucaso
cada('anatolia',lambda y:u(y,[IO],'TUR'),{'ru':'Leste da Anatólia (ocupação russa)'},P=.04)
cada('azerbaijao',lambda y:u(y,['Pérsia'],'IRN'),{'ru':'Azerbaijão persa (ocupação russa)'},P=.04)
cada('siria',lambda y:u(y,[IO],'SYR LBN PSX PSE ISR JOR TUR IRQ' if 0 else ' '.join(a for a in 'SYR LBN PSX PSE ISR JOR TUR IRQ GOL'.split() if a in D[y])),{'eg':EGI},P=.04)
# --- Ásia
SIKH=SIKD
cada('sikh',SIKD,{'m':'Nababado de Multan (Sadozai)','d':DUR,'p':'Peshawar (sardares barakzais)','l':'Reino de Ladakh (dinastia Namgyal)','k':'Baltistão (maqpons de Skardu)'},P=.03)
cada('birmania',lambda y:u(y,[BIR+' (Primeira Guerra Anglo-Birmanesa)'],'MMR'),{'br':'Baixa Birmânia (ocupação britânica)'},P=.03)
cada('xinjiang',lambda y:u(y,[QI],'CHN').intersection(adm('CHN','Xinjiang')).difference(box(73,34,80,35.2)),{'j':'Kashgar (Jahangir Khoja)'},P=.04)
cada('java',lambda y:u(y,[IOH],'IDN').intersection(box(108.5,-8.6,112,-6.3)),{'dn':'Forças de Diponegoro (Guerra de Java)'},P=.02)
cada('minang',lambda y:u(y,[IOH,IOB],'IDN').intersection(adm('IDN','Sumatera Barat')),{'p':'Minang (padris)'},P=.02)
poe('Saigon (Lê Văn Khôi)','1833-1834',NE['VNM'].intersection(bola(106.7,10.78,.13)),WP+'Lê Văn Khôi revolt',0)
# --- Índios e colônias da América do Norte
cada('nacoes',lambda y:u(y,[EUA],'USA').intersection(box(-92.6,24,-78,47.6)).difference(adm('USA','Arkansas','Missouri','Louisiana','Iowa').buffer(.02)),{'ck':'Nação Cherokee','cr':'Nação Creek (muscogees)','ct':'Nação Choctaw','cs':'Nação Chickasaw','se':'Seminoles','pw':'Potawatomis','mi':'Miamis e delawares','oj':'Ojíbuas e odawas'},P=.03,minkm2=800)
poe('Fort Ross (Companhia Russo-Americana)',T,NE['USA'].intersection(faixa((-123.45,38.55),(-123.22,38.68),(-122.98,38.4),(-122.95,38.25),(-123.2,38.2))),WP+'Fort Ross, California',0)
poe('República de Fredonia','1826',NE['USA'].intersection(bola(-94.65,31.6,.35)),WP+'Fredonian Rebellion',0)
cada('mexico',lambda y:u(y,[VNE],'MEX'),{'i':'México (insurgentes)'},P=.03)
# --- América do Sul
cada('venez',lambda y:u(y,['Capitania-Geral da Venezuela (Espanha)',VEI,GC],'VEN'),{'p':[('1815',VEI)],'r':[('1816-1822','Capitania-Geral da Venezuela (Espanha)')],'x':[('1816-1820','Capitania-Geral da Venezuela (Espanha)')]},P=.03,minkm2=60)
cada('granada',lambda y:u(y,['Províncias Unidas de Nova Granada',VRG,'República da Colômbia (Nova Granada)',GC],'COL PAN'),{'p':[('1816-1818','Casanare (patriotas)')],'r':[('1815 1819-1821',VRG)]},P=.03)
cada('peru',lambda y:u(y,[VRP,PEI],'PER CHL'),{'p':[('1820',PEI)],'r':[('1821-1823',VRP)]},P=.04)
poe('Callao (realistas)','1824-1825',NE['PER'].intersection(bola(-77.13,-12.05,.05)),WP+'Siege of Callao (1824–1826)',0)
cada('altoperu',lambda y:u(y,['Alto Peru (realistas)'],'BOL'),{'a':'Republiquetas do Alto Peru (patriotas)'},P=.03)
cada('chile',lambda y:u(y,['Chile','Chile (governo patriota)'],'CHL'),{'r':'Capitania-Geral do Chile (Espanha)'},P=.03)
cada('brasil22',lambda y:u(y,[IBR],'BRA'),{'pt':'Brasil (províncias fiéis a Portugal)'},P=.05)
MVD=NE['URY'].intersection(bola(-56.17,-34.85,.13)); COLO=NE['URY'].intersection(bola(-57.8,-34.44,.1))
poe('Montevidéu (guarnição portuguesa)','1822-1823',MVD,WP+'Cisplatina; Siege of Montevideo (1823)',0); poe('Montevidéu e Colônia (guarnições brasileiras)','1825-1827',MVD.union(COLO),WP+'Cisplatine War',0)
cada('cabanagem',lambda y:u(y,[IBR],'BRA').intersection(box(-51,-4,-46,0.5)),{'c':'Belém (Cabanagem)'},P=.03)
poe('Salvador (Sabinada)','1837',NE['BRA'].intersection(bola(-38.48,-12.95,.12)),WP+'Sabinada',0)
cada('farrapos',NE['BRA'].intersection(box(-58,-34,-49.5,-26.9)).intersection(adm('BRA','Rio Grande do Sul').buffer(.01)),{'f':[('1835','Rio Grande do Sul (Guerra dos Farrapos)'),('1836-1839','República Rio-Grandense (Farrapos)')]},P=.03)
cada('wall',adm('CHL','Bío-Bío','La Araucanía','Los Ríos').buffer(.005).intersection(NE['CHL']),{'w':'Wallmapu (mapuches independentes)'},P=.02)
cada('puel',NE['ARG'].intersection(box(-74,-52.7,-55,-32)),{'p':'Puelmapu (mapuches, ranqueles e tehuelches)'},P=.05,minkm2=3000)
CHAC=f34('Chaco Boreal (disputado por Bolívia e Paraguai)'); poe('Chaco Boreal (disputado por Bolívia e Paraguai)','1825-1839',CHAC,WP+'Chaco War',0)
ORI=f34('Maynas, disputado (controlado pelo Peru)'); poe('Maynas, disputado (controlado pelo Peru)','1822-1839',ORI,WP+'Ecuadorian–Peruvian territorial dispute; OpenHistoricalMap',0)
# --- Magrebe
_z.clear()
cada('saara',lambda y:u(y,['Tuaregues'],'DZA').union(u(y,['Tuat, Gourara e Tidikelt (oásis independentes)','Tribos saarauis'],'DZA').intersection(box(-3.2,29.2,9,38))),{'reg':'Regência de Argel','con':'Beilhique de Constantina (Ahmed Bey)','fr':'Argélia (França)','b':'Tribos do Sul-Oranês (independentes)','abk':'Emirado de Abd el-Kader','kab':'Cabília (independente)','tri':'Tribos do interior argelino (independentes)'},P=.04,minkm2=300)
cada('fezzan',NE['LBY'],{'f':'Fezzan (Awlad Sulayman)'},P=.06,minkm2=3000)
# --- África Ocidental: um só conjunto de pontos para todos os países
dao=W('SEN MLI GIN CIV BEN BFA NER GHA NGA SLE GNB TGO').buffer(.004)
OESTE_=dict(fr=[('1817-1839','§')],bri='Senegal (britânico)',oyo='Império de Oió',cay='Reino de Cayor',wal='Reino de Waalo',jol='Reino Jolof',bao='Reinos sereres e uolofes (Baol, Sine e Salum)',fut='Imamato do Futa Toro',fuj='Imamato do Futa Jallon',kab='Reino de Kaabu',tuk='Império Tuculor',kaa='Reino de Kaarta (bambaras)',seg='Império de Ségou (bambaras)',mas='Império de Massina (Hamdallahi)',ken='Reino de Kénédougou',kon='Império de Kong',mos='Reinos mossis',axa='Império Axanti',
  gc='Costa do Ouro (fortes britânicos, dinamarqueses e holandeses)',dao='Reino do Daomé',pn='Reino de Porto-Novo',bog='Estados de Borgu',sok='Califado de Sokoto',bor='Império de Kanem-Bornu',
  dam='Sultanato de Damagaram (Zinder)',gob='Maradi, Gobir e Tessaoua (estados hauçás)',tua='Tuaregues',tub='Toubou (Tibesti, Borku e Ennedi)',mou='Tribos mouras e árabes (Hodh e Azawad)',yor='Reinos iorubás',lgk='Reino de Lagos',ben='Reino do Benim',**{'del':'Cidades-Estado do delta do Níger (Bonny, Brass, Calabar e outras)'},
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
  zan='Reinos azandes',dku='Sultanato de Dar al-Kuti (tributário do Wadai)',lgo='Reinos de Loango, Cacongo e Ngoyo',tio='Reino Tio (Anziku)',kgo='Reino do Congo',po='Angola (Portugal)',ovi='Reinos ovimbundos',lun='Império Lunda',ova='Reinos ovambos',
  kub='Reino Kuba',lub='Império Luba',kaz='Reino de Kazembe'),P=.05,minkm2=1500)
# --- Zambeze, Moçambique
daz=W('ZMB ZWE MOZ MWI').union(NE['AGO'].intersection(box(19,-18.5,24.5,-11))).buffer(.004)
cada('az',daz,dict(loz='Reino Lozi (Barotselândia)',kol='Reino dos makololos (Barotselândia)',bem='Reino Bemba',roz='Império Rozvi',gaz='Império de Gaza',ndb='Reino Ndebele',po='Moçambique (Portugal)',kaz='Reino de Kazembe'),P=.05,minkm2=1500)
# --- África Oriental
RU,BU=f34('Reino de Ruanda'),f34('Reino do Burundi')
dae=W('TZA KEN UGA').difference(ZANZ.buffer(.01)).buffer(.004)
SOLTA|={MSC}
cada('ae',dae,dict(zan=MSC,maz='Mombaça (mazruis)',bug='Reino de Buganda',bun='Reino de Bunyoro',tor='Reino de Toro',ank='Reino de Ankole'),P=.04,minkm2=500)
poe('Reino de Ruanda',T,RU,'OpenHistoricalMap; '+WP+'Kingdom of Rwanda',0); poe('Reino do Burundi',T,BU,'OpenHistoricalMap; '+WP+'Kingdom of Burundi',0)
# --- África Austral
cada('sul',W('NAM BWA').buffer(.004),dict(her='Hereros',nam='Namas e orlams',ova='Reinos ovambos',tsw='Reinos tswanas'),P=.05,minkm2=1500)
poe('Reino Venda',T,f34('Reino Venda'),WP+'Venda people; Makhado',0); poe('Reino Pedi','1815-1825 1829-1839',f34('Reino Pedi'),WP+'Pedi people; Sekwati',0)
cada('sul_af',lambda y:u(y,[SOT,TVN,TON],'ZAF'),dict(nd='Reino Ndebele (Mzilikazi)',gr='Philippolis (griquas)',ba='Reino Basoto',so=[('1836-1839',SOT)]),P=.03,minkm2=300)
# --- Chifre da África
cada('ch',W('ETH ERI DJI SOL SOM').buffer(.004),dict(oro='Oromos',sid='Reinos sidamas, welayta e povos do Omo',kaf='Reino de Kaffa',har='Emirado de Harar',xoa='Reino de Xoa',ot=IO,cla='Clãs somalis',afa='Afares (Aussa e outros sultanatos)',maj='Sultanato dos Majeerteen',bej='Bejas (hadendoas, beni-amer e outros)',x=PN),P=.04,minkm2=150)
# --- Sudão
cada('sud',W('SDN SDS').buffer(.004),dict(eg=[('1820-1839','Sudão Egípcio'),('1815-1819','Baixa Núbia (kashifs, Egito)')],dar='Sultanato de Darfur',ot=IO,nil=PN,fun='Sultanato Funje',mam='Dongola (mamelucos)',sha='Shaigiya',nub='Montes Nuba (Taqali e outros)',bej='Bejas (hadendoas, beni-amer e outros)'),P=.05,minkm2=800)
