# Correções dos nomes por peça, 1660-1682. A divisão parte da de 1683 já corrigida (bloco 1683-1699) e muda só o que era diferente.
# Datas em 31/dez; artigos citados em docs/decisoes/2026-12-23-bloco-1660-1682.md.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Brandemburgo-Prússia'
T='1660-1682'; COI='Índia (Companhia Inglesa das Índias Orientais)'; NADA=None   # NADA: fica o mapa do app
def cl(n,y):
    '''forma da Cliopatria no ano dado'''
    l=[r[3] for r in CL if r[0]==n and r[1]<=y<=r[2]]; assert l,(n,y); return unary_union(l)
def dif(a,b,r=.004): return limpo(a.difference(b.buffer(r)),.006)
def lado(dom,pts,f,mk=20):
    '''a parte de dom mais perto das cidades da facção f (linha solta)'''
    return zona(pol(dom),[(b,a,x) for a,b,x in pts],P=.01,minkm2=mk)[f].buffer(.002)
def d3(nome,ano,*paises):
    '''o que era de `nome` na divisão já corrigida de 1683-1699 (ou de um bloco seguinte)'''
    return unary_union([g.buffer(1e-4) for a in paises for n,g,_ in (D43 if ano<1700 else D42 if ano<1715 else D41 if ano<1733 else D40)[ano][a] if n==nome])
def quem(n,ano=1683): return ' '.join(a for a in D43[ano] if any(x==n for x,_,_ in D43[ano][a]))   # países em que o nome aparece
bola=lambda x,y,r:Point(x,y).buffer(r)
def km(n,g): print(n,'km²',round(km2(g))); return g
d43(T,' '.join(D43[1683]))
RFE='Reino da França'; ESPA='Espanha'; RDN='República das Duas Nações'; DSA='Ducado de Saboia'; VEN='República de Veneza'; CZA='Czarado da Rússia'; NLS='República das Sete Províncias Unidas'; PIN='Povos indígenas do interior da América do Norte'
# --- Países Baixos do Sul: o que a França tomou em 1667, 1676-1678; a linha das praças de Nord e Pas-de-Calais sai das cidades (zonas44.py)
PBE='Países Baixos Espanhóis'; PBO='Países Baixos Espanhóis (ocupação francesa)'; LIE='Principado-Bispado de Liège'
FB1,FB2,FB3=[ohm('Kingdom of France',y,'BEL') for y in(1661,1670,1680)]; km('França na Bélgica 1661',FB1); km('1670',FB2); km('1680',FB3)
corta('1660-1677','BEL',None,PBE,[RFE]); corta('1660-1677','BEL',FB1,RFE,[PBE]); corta('1667','BEL',FB2.difference(FB1.buffer(.01)),PBO,[PBE]); corta('1668-1677','BEL',FB2,RFE,[PBE])
DINA=NE['BEL'].intersection(bola(4.92,50.255,.07)); corta('1660-1674','BEL',DINA,LIE)
BOU=h(2748541).buffer(.003); corta('1660-1675','BEL FRA',BOU.intersection(NE['BEL']),LIE,['Ducado de Bouillon']); corta('1676-1677','BEL',None,'Ducado de Bouillon (ocupação francesa)',['Ducado de Bouillon'])
corta('1660-1661','FRA',bola(2.35,51.03,.085).intersection(NE['FRA']),'Dunquerque (Inglaterra)')   # vendida à França em outubro de 1662
# --- França: Lorena, Franco-Condado, Estrasburgo e praças do Alto Reno, Orange, Avinhão
LOR='Ducado da Lorena'; corta('1661-1669',quem(LOR+' (ocupação francesa)'),None,LOR,[LOR+' (ocupação francesa)'])
FCO=km('Franco-Condado',h(2812122).buffer(.003).intersection(NE['FRA'])); corta('1660-1673','FRA',FCO,'Franco-Condado (Espanha)',[RFE]); corta('1674-1677','FRA',FCO,'Franco-Condado (ocupação francesa)',[RFE])
ESTR='Cidade Livre Imperial de Estrasburgo'; corta('1660-1680','FRA',NE['FRA'].intersection(bola(7.72,48.57,.11)),ESTR,[RFE])   # rendição em 30/set/1681
KEH=NE['DEU'].intersection(bola(7.83,48.57,.05)); corta('1660-1680','DEU',KEH,ESTR,[RFE])
FRB=NE['DEU'].intersection(bola(7.83,48.0,.1)); corta('1660-1676','DEU',FRB,AH,[RFE])   # tomada em novembro de 1677
PHB=NE['DEU'].intersection(bola(8.45,49.23,.08)); corta('1660-1675','DEU',PHB,'Philippsburg (ocupação francesa)')
ORA='Principado de Orange'; corta('1665-1671 1678-1681','FRA',None,ORA,[ORA+' (ocupação francesa)'])
MTB='Principado de Montbéliard'; corta('1660-1675','FRA',None,MTB,[MTB+' (ocupação francesa)'])
AVI='Avinhão e Condado Venaissino (Estados Papais)'; corta('1663','FRA',None,'Avinhão e Condado Venaissino (ocupação francesa)',[AVI])
ZWE='Ducado do Palatinado-Zweibrücken'; corta('1660-1679','DEU FRA',None,ZWE,[ZWE+' (anexação francesa)'])
corta('1660-1679','DEU FRA',None,'Principados de Nassau',['Condado de Saarbrücken (anexação francesa)'])
corta('1673-1674','DEU',NE['DEU'].intersection(bola(6.64,49.75,.1)),'Tréveris (ocupação francesa)')
# --- Itália e Espanha
GUA='Ducado de Guastalla'; corta('1660-1677','ITA',km('Guastalla',d3(GUA,1700,'ITA')).buffer(.002),GUA,['Ducado de Mântua'])
MES='Messina (revoltada, com tropas francesas)'; corta('1674-1677','ITA',NE['ITA'].intersection(unary_union([bola(15.48,38.17,.17)])),MES); corta('1675-1677','ITA',NE['ITA'].intersection(bola(15.2,37.23,.09)),MES)
OLI=km('Olivença',d3('Reino de Portugal',1683,'ESP')); corta('1660-1667','ESP',OLI.buffer(.002),'Olivença (ocupação espanhola)',['Reino de Portugal']); corta('1662-1667','PRT',NE['PRT'].intersection(bola(-7.24,38.74,.05)),'Juromenha (ocupação espanhola)')
corta('1664-1667','ESP',NE['ESP'].intersection(bola(-7.2,39.42,.09)),'Valência de Alcântara (ocupação portuguesa)')
corta('1660-1661','MAR',None,'Tânger (Portugal)',['Tânger (Inglaterra)']); corta('1660-1680','MAR',NE['MAR'].intersection(bola(-6.6,34.27,.07)),'La Mamora (Espanha)')
# --- Alemanha
MAGD=km('Magdeburgo',h(2809711).buffer(.003)); corta('1660-1679','DEU',MAGD,'Arcebispado de Magdeburgo (administrador saxão)',[PRU])
ERF=km('Erfurt',h(2831882).buffer(.003)); corta('1660-1663','DEU',ERF,'Cidade de Erfurt',['Eleitorado de Mogúncia'])
corta('1660-1670','DEU',NE['DEU'].intersection(bola(10.52,52.27,.08)),'Cidade de Brunsvique',['Principado de Brunsvique-Wolfenbüttel'])
OLD='Condados de Oldemburgo e Delmenhorst (Dinamarca)'; corta('1660-1666','DEU',None,'Condado de Oldemburgo',[OLD])   # Anton Günther morreu em junho de 1667
LING='Condado de Lingen (Casa de Orange)'; corta('1672-1673','DEU',None,'Condado de Lingen (ocupação de Münster)',[LING])
SGA,SCO,SME,SRO,SHI,SEI,SSA='Ducado de Saxe-Gota-Altemburgo','Ducado de Saxe-Coburgo','Ducado de Saxe-Meiningen','Ducado de Saxe-Römhild','Ducado de Saxe-Hildburghausen','Ducado de Saxe-Eisenberg','Ducado de Saxe-Saalfeld'
corta('1660-1679','DEU',None,SGA,[SCO,SME,SRO,SHI,SEI,SSA])   # as sete partes de Gota são de fevereiro de 1680
SAG=d3(SGA,1683,'DEU'); LESTE=unary_union([SAG.intersection(box(11.3,50.3,13,51.3))]+[d3(n,1683,'DEU') for n in(SCO,SME,SRO,SHI,SEI,SSA)]); km('Saxe-Altemburgo até 1671',LESTE)
corta('1660-1671','DEU',LESTE.buffer(.002),'Ducado de Saxe-Altemburgo',[SGA]); corta('1660-1671','DEU',None,'Ducado de Saxe-Gota',[SGA])
WEI,EIS,JEN='Ducado de Saxe-Weimar','Ducado de Saxe-Eisenach','Ducado de Saxe-Jena'; corta('1660-1671','DEU',None,WEI,[JEN]); corta('1660-1661','DEU',None,WEI,[EIS])
PAL='Eleitorado do Palatinado'; NEUB=km('Neuburgo',d3(PAL,1683,'DEU').intersection(box(10,48.3,12.6,49.22))); SULZ=km('Sulzbach',d3(PAL,1683,'DEU').intersection(box(10,49.22,12.8,50.3)))
corta(T,'DEU',NEUB.buffer(.002),'Ducado do Palatinado-Neuburgo',[PAL]); corta(T,'DEU',SULZ.buffer(.002),'Ducado do Palatinado-Sulzbach',[PAL])
# --- Guerra da Escânia e de Holanda no norte
BRV='Bremen-Verden (Suécia)'; corta('1676-1678','DEU',None,'Bremen-Verden (ocupado por Brunsvique-Luneburgo, Münster e Dinamarca)',[BRV]); corta('1675-1679','DEU',None,'Wismar (ocupação dinamarquesa)',['Wismar (Suécia)'])
HGO='Ducado de Holstein-Gottorp'; SCHL=box(8.2,54.33,10.2,55.6).difference(faixa((8.2,54.2),(9.0,54.31),(9.65,54.36),(10.05,54.4),(10.3,54.3),(10.3,54.0),(8.2,54.0)))
corta('1675-1678','DEU DNK',SCHL,'Ducado de Schleswig (Dinamarca)',[HGO])
POS='Pomerânia Sueca'; SUOD=km('Suécia a leste do Oder',ohm('Swedish Empire',1670,'POL')); corta('1660-1678','POL',SUOD.buffer(.003),POS,[PRU])
corta('1676-1678','SWE',NE['SWE'].intersection(box(17.9,56.8,19.5,58.1)),'Gotlândia (ocupação dinamarquesa)',['Suécia'])
# --- Hungria: a Alta Hungria e as praças de 1663 entram pelas cidades (zonas44.py); Cândia veneziana até setembro de 1669
CAND=NE['GRC'].intersection(bola(25.13,35.33,.1)); corta('1660-1668','GRC',CAND,VEN,[IO])
# --- Rússia, Lituânia e Ucrânia
SIC='Sich de Zaporíjia (condomínio russo-polonês)'; corta('1660-1666',quem(SIC),None,'Sich de Zaporíjia (autônoma)',[SIC])
NVS=km('Nevel, Sebej e Velij',lado(NE['RUS'].intersection(box(27.6,55.3,32.2,56.8)).difference(box(31.0,55.3,32.2,55.48)),[(28.48,56.28,'l'),(29.93,56.02,'l'),(31.2,55.6,'l'),(30.75,55.75,'l'),(28.3,56.15,'l'),(29.2,56.1,'l'),(28.66,56.71,'r'),(29.36,56.33,'r'),(30.54,56.34,'r'),(28.35,56.6,'r'),(28.1,56.55,'r'),(31.63,56.5,'r'),(32.07,56.26,'r'),(31.5,55.27,'r'),(31.75,55.75,'r'),(31.1,56.2,'r')],'l'))
corta('1678-1682','RUS',NVS,RDN,[CZA])   # devolvidas na renovação da trégua (1678)
LVO='Lituânia oriental (ocupação russa)'; RAZ='Baixo Volga (revolta de Stenka Razin)'
corta('1670','RUS',unary_union([bola(48.04,46.35,.55),bola(44.5,48.7,.4),bola(46.0,50.0,.3)]).intersection(NE['RUS']),RAZ)
AMUR=d3(QI,1700,'RUS'); ALBP=AMUR.intersection(d3(CZA,1683,'RUS').buffer(.001)).intersection(box(119.3,49,131,57)); corta('1660-1664','RUS',km('Amur de Albazin',ALBP),'Povos do Amur (daurs, evenques e nanais)',[CZA])   # Albazin foi reocupada pelos cossacos em 1665
QNI='Quirguizes do Ienissei (tributários do Canato Zungar)'
# --- China: Três Feudatários, Taiwan, Xiamen, Ngari
FEU='Três Feudatários (revolta contra a Qing)'
for t,p in(('1673','Yunnan'),('1674-1675','Yunnan Guizhou Hunan Sichuan Guangxi Fujian'),('1676','Yunnan Guizhou Hunan Sichuan Guangxi Guangdong'),('1677-1678','Yunnan Guizhou Sichuan Guangxi'),('1679','Yunnan Guizhou Sichuan'),('1680','Yunnan')):
    corta(t,'CHN',adm('CHN',*p.split()).buffer(.004),FEU,[QI])
HUNS=NE['CHN'].intersection(box(108.7,24.5,114.3,27.45)).intersection(adm('CHN','Hunan')); corta('1677-1678','CHN',HUNS,FEU,[QI])   # Wu Sangui em Hengyang
TUN='Reino de Tungning (Taiwan)'; FORM='Formosa Holandesa'; PTW='Povos indígenas de Taiwan'; TW=NE['TWN'].intersection(box(119.9,21.8,122.1,25.4))
def tw(*c): return lado(TW,[(x,y,f) for x,y,f in c]+[(121.6,23.98,'i'),(121.15,22.75,'i'),(121.37,23.33,'i'),(121.75,24.75,'i'),(120.97,23.97,'i'),(120.95,23.4,'i'),(120.7,22.9,'i'),(121.2,24.5,'i'),(120.85,22.05,'i')],'t')
_S=[(120.2,23.0,'t'),(120.3,22.63,'t'),(120.45,23.48,'t'),(120.29,23.31,'t'),(120.49,22.68,'t')]; _N=[(120.54,24.08,'i'),(120.65,24.15,'i'),(120.97,24.8,'i'),(121.3,24.99,'i'),(121.5,25.05,'i')]
TWS=km('Tungning',tw(*_S,*_N)); _O=[(120.54,24.08,'t'),(120.52,23.7,'t')]; _P=[(120.68,24.35,'t'),(120.97,24.8,'t'),(120.82,24.56,'t'),(121.3,24.99,'t'),(121.5,25.05,'t'),(121.74,25.13,'t'),(121.37,24.8,'i'),(121.35,24.55,'i'),(121.0,24.35,'i')]
TWQ=[km('Taiwan Qing '+a_,lado(TW,[(x,y,f) for x,y,f in _S+_O+c]+[(121.6,23.98,'i'),(121.15,22.75,'i'),(121.37,23.33,'i'),(121.72,24.55,'i'),(120.97,23.97,'i'),(120.95,23.4,'i'),(120.7,22.9,'i'),(121.2,24.5,'i'),(120.85,22.05,'i')],'t')) for a_,c in(('1683',[(121.75,24.75,'i'),(120.68,24.35,'i'),(120.97,24.8,'i'),(121.3,24.99,'i'),(121.5,25.05,'i')]),('1723',[(121.75,24.75,'i'),*_P]),('1812',[(121.75,24.75,'t'),*_P]))]; pickle.dump(TWQ,open('twq.pkl','wb')); PENG=NE['TWN'].intersection(box(119,23,119.8,23.9))
corta(T,'TWN',TW,PTW); corta('1660-1661','TWN',TWS,FORM); corta('1662-1682','TWN',TWS.union(PENG),TUN); corta('1660-1661','TWN',PENG,FORM)
corta('1661','TWN',dif(TWS,bola(120.17,23.0,.09)).union(PENG),TUN); corta('1660','TWN',NE['TWN'].intersection(unary_union([bola(121.74,25.13,.1),bola(121.43,25.18,.1)])),FORM); corta('1663-1667','TWN',NE['TWN'].intersection(bola(121.74,25.13,.1)),'Keelung (Holanda)')
corta('1660-1662 1674-1679','CHN',NE['CHN'].intersection(unary_union([bola(118.1,24.47,.14)])),TUN); corta('1660-1662 1674-1679','TWN',NE['TWN'].intersection(box(118.1,24.3,118.6,24.6)),TUN)
KHO='Canato Khoshut (Tibete)'; LAD='Reino de Ladakh (dinastia Namgyal)'; NGA=km('Ngari',lado(d3(KHO,1683,'CHN').intersection(box(77.5,28.5,88,36)),[(79.73,33.38,'l'),(80.1,32.5,'l'),(79.67,31.48,'l'),(81.17,30.29,'l'),(81.15,32.39,'l'),(81.3,31.0,'l'),(84.06,32.3,'t'),(84.03,29.77,'t'),(85.16,31.02,'t'),(83.0,30.4,'t'),(82.5,34.5,'t'),(83.5,33.4,'t'),(82.2,33.5,'t')],'l'))
corta('1660-1678','CHN',NGA,LAD,[KHO])
ALT='Altishahr (cojas, sob suserania zungar)'; YAR='Canato de Yarkent'; ZUN='Canato Zungar'
corta('1660-1679','CHN',None,YAR,[ALT]); TURF=NE['CHN'].intersection(box(87.6,41.0,95.8,43.45)); corta('1660-1678','CHN',lado(d3(ZUN,1683,'CHN').intersection(box(84,40.5,96.5,45.1)),[(93.5,42.8,'y'),(94.7,43.25,'y'),(89.2,42.95,'y'),(90.2,42.87,'y'),(88.65,42.8,'y'),(91.0,42.7,'y'),(93.0,43.6,'z'),(91.0,43.9,'z'),(87.6,43.8,'z'),(89.2,44.0,'z'),(86.0,44.3,'z'),(86.4,43.0,'z'),(95.0,44.2,'z')],'y'),YAR,[ZUN])   # Turfan e Hami: tomadas por Galdan em 1679
# --- Bengala oriental, Assam e sul da Ásia (o resto pelas cidades)
MOG='Império Mogol'; ARR='Reino de Mrauk-U (Arracão)'; CHIT=km('Chittagong',lado(NE['BGD'].intersection(box(91.2,20.5,92.8,23.8)),[(91.83,22.35,'a'),(91.98,21.43,'a'),(92.1,21.8,'a'),(91.6,22.75,'a'),(92.0,22.2,'a'),(92.3,20.87,'a'),(91.75,22.6,'a'),(91.4,23.02,'m'),(91.1,22.85,'m'),(91.2,23.46,'m')],'a')); corta('1660-1665','BGD',CHIT,ARR,[MOG])   # tomada em janeiro de 1666
MGT='Povos das colinas de Chittagong (chakmas, marmas e outros)'
RAJ0='Reinos rajputes (vassalos do Império Mogol)'; RAJ='Reinos rajputes (tributários dos maratas)'; BG0='Nababado de Bengala'; PER='Pérsia'; KAL='Sind (dinastia Kalhora)'; CARN='Nababado do Carnático (Arcot)'
# --- Sudeste da Ásia
LXG='Reino de Lan Xang'; TRI='Đại Việt (dinastia Lê, senhores Trịnh)'; LNA='Lan Na (vassalo da Birmânia)'; corta('1662-1663','THA LAO',None,'Lan Na (ocupação siamesa)',[LNA])
FIL='Filipinas (Espanha)'; corta('1660-1662','PHL',NE['PHL'].intersection(bola(122.07,6.95,.14)),FIL); corta('1660-1662','IDN',NE['IDN'].intersection(bola(127.33,.79,.05)),'Ternate (forte espanhol)')
corta('1660-1667','GUM',None,'Guam (chamorros)',['Guam (Espanha)']); CPA='Ilhas Carolinas e Palau (chefias independentes)'; corta(T,'FSM PLW',None,CPA,['Carolinas e Marianas (Espanha)'])
# --- América do Norte
CBN='Colônias inglesas da América do Norte'; LUI,CANF='Luisiana (França)','Nova França (Canadá)'; LUR='Luisiana (reivindicada pela França)'; NES='Vice-Reino da Nova Espanha (Espanha)'; VPE='Vice-Reino do Peru (Espanha)'
corta('1660-1681',quem(LUR),None,PIN,[LUR])
CAN0=unary_union([ohm('Colony of Canada',1665,a) for a in('CAN','USA')]).buffer(.004); print('Canadá 1665: ',round(km2(CAN0)),'1683',round(km2(d3(CANF,1683,'CAN','USA'))))
for a in('CAN','USA'): corta('1660-1672',a,dif(d3(CANF,1683,a),CAN0.union(NE['CAN'].intersection(box(-70,43,-52,50.2)))),PIN,[CANF])
ACF='Acádia (França)'; corta('1660-1669','CAN USA',Polygon([(-72,42),(-64.5,42),(-59.5,44.9),(-61.0,45.32),(-61.45,45.65),(-62.2,45.42),(-63.6,45.62),(-64.1,45.9),(-65.0,46.2),(-66.5,46.9),(-68.0,47.2),(-72,47.6)]),'Acádia (ocupação inglesa)',[ACF])   # Cabo Bretão, a ilha Saint-Jean e a costa do golfo seguiram com Nicolas Denys, reconhecido pelo rei da França
RUP='Terra de Rupert (Cia. da Baía de Hudson)'; FBO='Fort Bourbon (baía de Hudson francesa)'; corta('1660-1681','CAN',None,RUP,[FBO]); corta('1660-1669','CAN USA',None,PIN,[RUP])
corta('1660-1661','CAN',None,'Terra Nova',['Plaisance (Terra Nova francesa)'])
PUEB='Novo México (Revolta dos Pueblos)'; corta('1660-1679','USA',None,NES,[PUEB])
# Carolina: Charles Town é de 1670; antes só havia colonos no estreito de Albemarle
CARP='Povos das Carolinas (tuscaroras, catawbas, cusabos e outros)'
CARG=lado(d3(CBN,1683,'USA').intersection(box(-84,30.4,-75.3,36.6)),[(-76.61,36.06,'e'),(-76.25,36.3,'e'),(-76.0,36.5,'e'),(-76.95,36.4,'e'),(-77.1,36.85,'e'),(-77.4,37.2,'e'),(-77.55,36.45,'c'),(-77.05,35.1,'c'),(-77.05,35.55,'c'),(-76.8,35.75,'c'),(-77.94,34.23,'c'),(-78.64,35.78,'c'),(-79.8,36.07,'c'),(-80.84,35.23,'c'),(-81.03,34.0,'c'),(-79.93,32.78,'c'),(-80.67,32.43,'c'),(-81.1,32.08,'c'),(-78.9,36.0,'c'),(-79.3,33.38,'c'),(-81.9,33.5,'c'),(-80.4,36.4,'c'),(-79.0,36.75,'v'),(-80.0,36.95,'v')],'c'); corta('1660-1669','USA',km('Carolinas',CARG),CARP,[CBN])
CHAR=NE['USA'].intersection(unary_union([bola(-79.95,32.8,.35)])); corta('1670-1682','USA',dif(CARG,CHAR),CARP,[CBN])   # até 1682 a colônia era o entorno de Charles Town
# --- Caribe
SKN='São Cristóvão (dividida entre Inglaterra e França) e Névis (Inglaterra)'; corta('1666-1670','KNA',None,'São Cristóvão (parte inglesa ocupada pela França) e Névis',[SKN])
corta('1660-1664','VIR',None,'Santa Cruz (Ordem de Malta)',['Santa Cruz (França)']); corta('1660-1671','VIR',None,'São Tomás e São João (ilhas sem colônia)',['Índias Ocidentais Dinamarquesas'])
WIE='Índias Ocidentais Inglesas'; corta('1660-1671','VGB',None,'Tortola (Holanda)',[WIE]); corta('1660-1669','CYM',None,NADA,[WIE]); corta('1660-1680','TCA',None,NADA,[WIE])
corta('1666','ATG',None,'Antígua (ocupação francesa)',['Antígua e Barbuda']); corta('1667','MSR',None,'Montserrat (ocupação francesa)',['Montserrat']); corta('1666','AIA',None,'Anguila (ocupação francesa)',['Anguila'])
TOB=NE['TTO'].intersection(box(-61,11,-60.4,11.5)); corta('1660-1665 1668-1671 1674-1676','TTO',TOB,'Tobago (Holanda)')
# --- América do Sul
corta('1660-1666','SUR',None,'Suriname (Inglaterra)',['Suriname (Holanda)']); corta('1660-1663','FRA',None,'Caiena (Holanda)',['Guiana Francesa'])
corta(T,'URY',None,VPE,['Colônia do Sacramento (Portugal)'])   # fundada em janeiro de 1680, tomada pelos espanhóis em agosto e devolvida em 1683
exec(open('africa44.py').read())
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0] in '?*': print('SEM NOME',y,a,n)
