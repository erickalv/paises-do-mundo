# Correções dos nomes por peça, 1683-1699. A divisão parte da de 1700 já corrigida (bloco 1700-1714) e muda só o que era diferente.
# Datas em 31/dez; artigos citados em docs/decisoes/2026-12-23-bloco-1683-1699.md.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Reino da Prússia'
T='1683-1699'; COI='Índia (Companhia Inglesa das Índias Orientais)'; NADA=None   # NADA: fica o mapa do app
def cl(n,y):
    '''forma da Cliopatria no ano dado'''
    l=[r[3] for r in CL if r[0]==n and r[1]<=y<=r[2]]; assert l,(n,y); return unary_union(l)
def dif(a,b,r=.004): return limpo(a.difference(b.buffer(r)),.006)
def lado(dom,pts,f,mk=20):
    '''a parte de dom mais perto das cidades da facção f (linha solta)'''
    return zona(pol(dom),[(b,a,x) for a,b,x in pts],P=.01,minkm2=mk)[f].buffer(.002)
def d3(nome,ano,*paises):
    '''o que era de `nome` na divisão já corrigida de 1700-1714 (ou de um bloco seguinte)'''
    return unary_union([g.buffer(1e-4) for a in paises for n,g,_ in (D42 if ano<1715 else D41 if ano<1733 else D40)[ano][a] if n==nome])
def quem(n,ano=1700): return ' '.join(a for a in D42[ano] if any(x==n for x,_,_ in D42[ano][a]))   # países em que o nome aparece
bola=lambda x,y,r:Point(x,y).buffer(r)
d42(T,' '.join(D42[1700]))
RFE='Reino da França'; ESPA='Espanha'; RDN='República das Duas Nações'; DSA='Ducado de Saboia'; VEN='República de Veneza'; CZA='Czarado da Rússia'; NLS='República das Sete Províncias Unidas'
# --- Países Baixos do Sul: Carlos II da Espanha; Luxemburgo francês de junho de 1684 à paz de Ryswick (guarnição até janeiro de 1698)
PBE='Países Baixos Espanhóis'; PBF='Países Baixos Espanhóis (Filipe V)'; corta(T,quem(PBF),None,PBE,[PBF])
LXF='Luxemburgo (ocupação francesa)'; LUXP=box(5.3,49.3,6.95,50.35)
BLUX=lado(d3(PBF,1700,'BEL'),[(5.81,49.68,'l'),(5.72,50.0,'l'),(5.57,49.57,'l'),(5.38,50.23,'l'),(5.58,50.18,'l'),(5.79,50.29,'l'),(5.52,49.84,'l'),(5.38,49.93,'l'),(5.99,50.29,'l'),(6.12,50.28,'l'),(5.33,49.69,'l'),(4.87,50.47,'x'),(5.09,50.23,'x'),(5.3,50.38,'x'),(5.94,50.61,'x'),(5.86,50.63,'x'),(5.57,50.64,'x'),(4.8,50.05,'x')],'l')
print('Luxemburgo belga km²',round(km2(BLUX))); corta('1684-1697','LUX',None,LXF,[PBE]); corta('1684-1697','BEL',BLUX,LXF,[PBE]); corta('1684-1697','DEU FRA',LUXP,LXF,[PBE])
# Dinant (terra de Liège): guarnição francesa de 1675 até Ryswick; a linha do bloco seguinte a dava aos Países Baixos
LIE='Principado-Bispado de Liège'; DINA=NE['BEL'].intersection(bola(4.92,50.255,.07)); corta('1683-1697','BEL',DINA,'Dinant (ocupação francesa)'); corta('1698-1699','BEL',DINA,LIE)
# --- França: reuniões de 1680-1681, Lorena, Orange, Montbéliard e praças do Alto Reno
corta(T,'BEL',NE['BEL'].intersection(bola(4.44,50.41,.035)),PBE,[LIE])   # Charleroi: praça espanhola fundada em 1666 em terra do condado de Namur
LOR='Ducado da Lorena'; corta('1683-1697',quem(LOR),None,LOR+' (ocupação francesa)',[LOR])
ORA='Principado de Orange'; corta('1683-1697','FRA',None,ORA+' (ocupação francesa)',[ORA]); MTB='Principado de Montbéliard'; corta('1683-1697','FRA',None,MTB+' (ocupação francesa)',[MTB])
ZWE='Ducado do Palatinado-Zweibrücken'; corta('1683-1697','DEU',None,ZWE+' (anexação francesa)',[ZWE])
SARR=NE['DEU'].intersection(box(6.3,49.05,7.45,49.52)); NAS='Principados de Nassau'
print('Sarre: ',{n:round(km2(g.intersection(SARR))) for n,g,_ in D42[1700]['DEU'] if km2(g.intersection(SARR))>20})
corta('1683-1697','DEU FRA',box(6.3,48.7,7.45,49.52),'Condado de Saarbrücken (anexação francesa)',[NAS])
BRE=NE['DEU'].intersection(bola(7.6,48.03,.075)); corta(T,'DEU',BRE,RFE)   # Breisach: francesa de 1648 até a entrega de abril de 1700
FRB=NE['DEU'].intersection(bola(7.83,48.0,.1)); corta('1683-1697','DEU',FRB,RFE)   # Freiburg: cedida em Nimega (1679), devolvida em Ryswick
KEH=NE['DEU'].intersection(bola(7.83,48.57,.05)); corta('1683-1697','DEU',KEH,RFE)
PHB=NE['DEU'].intersection(bola(8.45,49.23,.08)); corta('1688-1697','DEU',PHB,'Philippsburg (ocupação francesa)')
LDA=NE['DEU'].intersection(bola(8.12,49.2,.07)); corta(T,'DEU',LDA,RFE)
# --- Itália: Pinerolo francesa até setembro de 1696; Saboia e Nice na Guerra dos Nove Anos; Guastalla com Mântua até 1692
MAN='Ducado de Mântua'; GUA='Ducado de Guastalla'; corta('1683-1691','ITA',None,MAN,[GUA])
PIN=ohm('Kingdom of France',1690,'ITA').intersection(box(6.9,44.6,7.6,45.2)); print('Pinerolo km²',round(km2(PIN))); corta('1683-1695','ITA',NE['ITA'].intersection(bola(7.33,44.89,.09)).union(PIN),RFE,[DSA])
SAVF='Ducado de Saboia (ocupação francesa)'; NIF='Condado de Nice (ocupação francesa)'
corta('1690-1695','FRA',box(5.5,45.05,7.2,46.6),SAVF,[DSA]); corta('1691-1695','FRA ITA',box(6.4,43.6,7.8,44.35).intersection(NE['FRA'].buffer(.02)),NIF,[DSA]); corta('1690-1695','ITA',NE['ITA'].intersection(bola(7.05,45.14,.1)),'Susa (ocupação francesa)',[DSA])
# --- Espanha: praças do norte da África
MARR='Marrocos'; corta('1683','MAR',NE['MAR'].intersection(bola(-5.81,35.78,.09)),'Tânger (Inglaterra)'); corta('1683-1688','MAR',NE['MAR'].intersection(bola(-6.15,35.19,.07)),'Larache (Espanha)')
corta('1683-1691','MAR',NE['MAR'].intersection(bola(-6.03,35.46,.07)),'Arzila (Espanha)')
# --- Alemanha
CELL='Principado de Luneburgo (Celle)'; HRI='Eleitorado de Hanôver'; CALB='Principado de Calenberg (Hanôver)'; corta('1683-1691','DEU',None,CALB,[HRI])
LAUE=h(2807242).buffer(.005); print('Lauenburgo:',{n:round(km2(g.intersection(LAUE))) for n,g,_ in D42[1700]['DEU'] if km2(g.intersection(LAUE))>5}); corta('1683-1688','DEU',LAUE,'Ducado de Saxe-Lauenburgo',[CELL])
EIS='Ducado de Saxe-Eisenach'; JENA=lado(d3(EIS,1700,'DEU').intersection(box(11.2,50.7,11.95,51.3)),[(11.59,50.93,'j'),(11.62,51.02,'j'),(11.52,50.95,'j'),(11.68,50.97,'j')],'j'); print('Jena km²',round(km2(JENA))); corta('1683-1689','DEU',JENA,'Ducado de Saxe-Jena',[EIS])
COB='Ducado de Saxe-Coburgo-Saalfeld'; COBG=d3(COB,1700,'DEU').intersection(box(10.5,49.9,11.6,50.45)); print('Coburgo, Saalfeld km²',round(km2(COBG)),round(km2(d3(COB,1700,'DEU').difference(COBG))))
corta('1683-1698','DEU',COBG.buffer(.002),'Ducado de Saxe-Coburgo',[COB]); corta('1683-1698','DEU',None,'Ducado de Saxe-Saalfeld',[COB])
MKG='Mecklemburgo-Güstrow (sucessão disputada)'; corta('1683-1694','DEU',None,'Ducado de Mecklemburgo-Güstrow',[MKG])
# Holstein-Gottorp: a parte ducal de Schleswig ocupada pela Dinamarca de 1684 ao tratado de Altona (1689)
HGO='Ducado de Holstein-Gottorp'; SLE=ohm('Duchy of Schleswig-Holstein-Gottorp',1690,'DEU','DNK'); SCHL=box(8.2,54.33,10.2,55.6).difference(faixa((8.2,54.2),(9.0,54.31),(9.65,54.36),(10.05,54.4),(10.3,54.3),(10.3,54.0),(8.2,54.0)))
corta('1684-1688','DEU DNK',SCHL,'Ducado de Schleswig (Dinamarca)',[HGO])
# --- Hungria, Transilvânia, Sérvia e Croácia: linha otomana de antes da guerra; as praças tomadas entram pelas cidades em zonas43.py
TRV='Principado da Transilvânia (vassalo otomano)'; TRI_='Principado da Transilvânia'
HO=unary_union([ohm('Ottoman Empire',y_,a) for y_ in(1683,1690) for a in('HUN','SVK','HRV','SRB')]); HUOT=HO.buffer(.004)
corta('1683-1698','HUN SVK HRV SRB ROU BIH',HUOT,IO,[AH])
# --- Grécia e Dalmácia venezianas antes da guerra de 1684-1699 (as conquistas entram em zonas43.py)
corta(T,'UKR MDA',box(26.0,47.95,27.9,48.65),'Principado da Moldávia',[IO])   # Hotin: os otomanos só tiraram a fortaleza da Moldávia em 1713
VGR=d3(VEN,1700,'GRC'); JON=box(19.2,37.5,21.05,39.9).difference(bola(20.7,38.72,.2)); FICAV=unary_union([JON.difference(box(20.72,38.0,21.2,39.2)).difference(box(21.0,37,23,38.6)),bola(23.0,36.2,.25),bola(25.15,37.6,.15),bola(24.16,35.49,.05),bola(25.74,35.3,.05)])
VPRE=pol(VGR.intersection(FICAV)); print('Veneza na Grécia, 1683 km²',round(km2(VPRE)),'1700',round(km2(VGR)))
corta('1683-1698','GRC',VGR.difference(VPRE.buffer(.01)),IO,[VEN])
# --- Rússia e Ucrânia
SIR='Sich de Zaporíjia (sob suserania russa)'; corta('1683-1685',quem(SIR),None,'Sich de Zaporíjia (condomínio russo-polonês)',[SIR])
CRI='Canato da Crimeia'; AZT=NE['RUS'].intersection(box(38.0,46.95,39.9,47.45)); AZV=lado(AZT,[(38.9,47.22,'r'),(39.42,47.1,'r'),(39.72,47.23,'r'),(38.5,47.3,'r'),(38.07,46.71,'c'),(38.3,46.95,'c'),(38.9,46.93,'c'),(39.7,46.95,'c'),(38.28,46.7,'c')],'r'); print('Azov:',{n:round(km2(g.intersection(AZV))) for n,g,_ in D42[1700]['RUS'] if km2(g.intersection(AZV))>5})
corta('1683-1695','RUS',AZV,CRI,[CZA])
KAM='Kamchatka (conquista russa em curso)'; corta('1683-1696','RUS',None,'Itelmenes',[KAM])   # Atlasov chega em 1697
YEN='Quirguizes do Ienissei (tributários do Canato Zungar)'; YENG=lado(NE['RUS'].intersection(box(87.6,51.5,95.6,56.2)),[(91.4,53.7,'q'),(90.4,54.5,'q'),(91.7,53.7,'q'),(89.9,53.2,'q'),(90.2,55.0,'q'),(91.6,54.3,'q'),(90.0,52.6,'q'),(91.4,53.05,'q'),(92.9,56.0,'r'),(91.8,55.9,'r'),(92.16,58.45,'r'),(88.0,56.2,'r'),(87.1,53.76,'r'),(88.05,53.7,'r'),(94.4,51.7,'m'),(91.6,51.5,'m'),(92.9,52.4,'m'),(93.9,55.8,'r'),(95.5,55.0,'r'),(94.0,54.0,'r')],'q'); print('Quirguizes do Ienissei km²',round(km2(YENG)),{n:round(km2(g.intersection(YENG))) for n,g,_ in D42[1700]['RUS'] if km2(g.intersection(YENG))>50})
corta(T,'RUS',YENG,YEN,[CZA])
# Amur: até o tratado de Nerchinsk (agosto de 1689) os cossacos de Albazin e Nerchinsk iam até o Zeya; a Qing tinha a foz do Zeya (Aigun, 1683) e o rio abaixo
AMUR=d3(QI,1700,'RUS'); ALBZ=lado(AMUR.intersection(box(115,49,130.5,56.5)),[(124.1,53.4,'r'),(121.9,53.75,'r'),(120.0,53.6,'r'),(123.9,54.0,'r'),(126.0,54.6,'r'),(118.0,50.4,'r'),(127.5,50.25,'q'),(127.3,53.7,'q'),(128.5,51.4,'q'),(126.6,51.7,'q'),(129.6,49.4,'q'),(128.4,54.6,'q'),(125.8,52.4,'q')],'r'); print('Albazin km²',round(km2(ALBZ)))
corta('1683-1688','RUS',ALBZ,CZA,[QI])
# --- Mongólia: canatos khalkhas até a invasão de Galdan (1688); sob a Qing desde a assembleia de Dolon Nor (1691); o oeste (Khovd) ficou com os zungares até 1696-1697
KHA,KHZ='Mongóis Khalkha','Khalkha (ocupação zungar)'; ZUN='Canato Zungar'; MOES=adm('MNG','Hovd','Bayan-Ölgiy','Uvs').buffer(.003)
corta('1683-1696','MNG',MOES,ZUN,[QI]); corta('1683-1687','MNG',None,KHA,[QI]); corta('1688-1690','MNG',None,KHZ,[QI])
TUV=AMUR.intersection(box(86,49.5,99.3,54.0)); print('Tuva km²',round(km2(TUV))); corta('1683-1687','RUS',TUV,KHA,[QI]); corta('1688-1696','RUS',TUV,ZUN,[QI])
HAMI=NE['CHN'].intersection(box(91.4,41.0,96.4,45.1)); corta('1683-1696','CHN',lado(NE['CHN'].intersection(box(88,40,99,46)),[(93.5,42.8,'h'),(93.0,43.6,'h'),(94.7,43.25,'h'),(89.2,42.95,'t'),(91.0,42.7,'t'),(94.66,40.14,'q'),(96.0,40.5,'q'),(97.0,41.8,'q'),(98.5,39.7,'q'),(90.2,43.9,'t'),(97.0,43.5,'q'),(91.2,41.0,'t'),(89.6,44.0,'t'),(92.0,45.5,'t')],'h'),ZUN,[QI])
# --- Índia
MOG='Império Mogol'; KAL='Sind (dinastia Kalhora)'; corta(T,'PAK',None,MOG,[KAL]); PER='Pérsia'   # os Kalhoras só foram reconhecidos governadores em 1701
RAJ0='Reinos rajputes (vassalos do Império Mogol)'; CARN='Nababado do Carnático (Arcot)'; BG0='Nababado de Bengala'; RAJ='Reinos rajputes (tributários dos maratas)'
# --- Sudeste da Ásia
LXG='Reino de Lan Xang'; TRI='Đại Việt (dinastia Lê, senhores Trịnh)'; CHAM='Champa (Panduranga)'; THT='Principado de Thuận Thành (cham, vassalo do Vietnã)'
corta('1683-1692','VNM',None,CHAM,[THT]); corta('1683-1692','VNM',ohm('Panduranga',1690,'VNM'),CHAM,['Đại Việt (dinastia Lê, senhores Trịnh)']); corta('1693-1694','VNM',None,'Cochinchina (senhores Nguyễn)',[THT])   # anexada em 1693; principado vassalo desde 1695
VNS=unary_union([g for a in('VNM',) for n,g,_ in D42[1700][a] if n==TRI])
BAU='Senhores Bầu (Tuyên Quang)'; BAUG=ohm('Bầu lords',1690,'VNM').buffer(.004); print('Bầu km²',round(km2(BAUG))); corta('1683-1698','VNM',BAUG,BAU,[TRI])
corta('1683-1684','IDN',None,NADA,['Bencoolen (inglesa)'])   # o forte inglês é de 1685
CARO='Carolinas e Marianas (Espanha)'; corta('1683-1694','MNP',None,'Marianas do Norte (chamorros)',[CARO])   # Saipan e Tinian só foram tomadas em 1695
# --- América
CBN='Colônias inglesas da América do Norte'; LUI,CANF='Luisiana (França)','Nova França (Canadá)'; LUR='Luisiana (reivindicada pela França)'; NES='Vice-Reino da Nova Espanha (Espanha)'; VPE='Vice-Reino do Peru (Espanha)'; VNZ='Províncias da Venezuela (Espanha)'
corta('1683-1698',quem(LUI),None,LUR,[LUI])
ACF='Acádia (França)'; corta('1690','CAN USA',None,'Acádia (disputada entre França e Inglaterra)',[ACF])   # Port Royal caiu em maio de 1690; Villebon voltou em 1691
RUP='Terra de Rupert (Cia. da Baía de Hudson)'; FBO='Fort Bourbon (baía de Hudson francesa)'; corta('1683-1693 1696','CAN',None,RUP,[FBO]); YORK=NE['CAN'].intersection(bola(-92.3,57.0,.6)); corta('1683','CAN',YORK,FBO,[RUP])
corta('1686-1692','CAN',unary_union([bola(-80.6,51.26,.5),bola(-78.76,51.49,.45),bola(-81.68,52.21,.55)]),'Baía de James (fortes ingleses tomados pela França)',[RUP])
TN='Terra Nova'; corta('1696','CAN',NE['CAN'].intersection(box(-53.62,46.5,-52.5,47.85)),'Península de Avalon (ocupação francesa)',[TN])
PUEB='Novo México (Revolta dos Pueblos)'; NMG=lado(NE['USA'].intersection(box(-110.5,31.5,-103,38)),[(-105.94,35.69,'p'),(-105.57,36.41,'p'),(-106.65,35.08,'p'),(-107.58,34.9,'p'),(-108.85,35.07,'p'),(-106.89,34.06,'p'),(-106.74,35.6,'p'),(-105.67,35.55,'p'),(-106.07,36.05,'p'),(-106.32,34.5,'p'),(-106.49,31.76,'e'),(-106.77,32.31,'e'),(-107.27,33.13,'e'),(-108.2,36.73,'n'),(-109.55,36.15,'n'),(-110.0,35.0,'n'),(-109.2,33.7,'n'),(-105.0,37.2,'n'),(-104.4,36.9,'n'),(-104.5,35.0,'n'),(-105.6,33.4,'n'),(-107.0,37.0,'n')],'p'); print('Pueblos km²',round(km2(NMG)),{n:round(km2(g.intersection(NMG))) for n,g,_ in D42[1700]['USA'] if km2(g.intersection(NMG))>50})
corta('1683-1692','USA',NMG,PUEB,[NES])
BCN=adm('MEX','Baja California','Baja California Sur').buffer(.004); corta('1683-1696','MEX',BCN,'Povos da Baixa Califórnia (cochimís, guaicuras e pericúes)',[NES])   # primeira missão: Loreto, outubro de 1697
GUA_='Capitania-Geral da Guatemala (Espanha)'; ITZ=ohm('Itza Kingdom',1690,'GTM','BLZ').buffer(.004); print('Itza km²',round(km2(ITZ))); corta('1683-1696','GTM BLZ',ITZ,'Reino Itzá (Nojpetén)')
SKN='São Cristóvão (dividida entre Inglaterra e França) e Névis (Inglaterra)'; corta('1689','KNA',None,'São Cristóvão (parte inglesa ocupada pela França) e Névis',[SKN]); corta('1690-1696','KNA',None,'São Cristóvão (parte francesa ocupada pela Inglaterra) e Névis',[SKN])
SDF='Saint-Domingue'; corta('1683-1696','HTI',None,'Saint-Domingue (França; não reconhecido pela Espanha)',[SDF])
corta('1683-1694','VIR',None,'Santa Cruz (França)',['Santa Cruz (França, desabitada)'])   # evacuada em 1695
corta('1684-1685','BHS',None,NADA); BRP,MRP='Estado do Brasil (Portugal)','Estado do Maranhão (Portugal)'; corta(T,'BRA',None,MRP,['Cabo Norte (neutralizado entre Portugal e França)'])   # Bahamas vazias entre o ataque espanhol de 1684 e 1686; Cabo Norte: neutro só desde o tratado de 1700
exec(open('africa43.py').read())
MASC='Mascate e Omã'; ZANZ=unary_union([g for n,g,_ in D42[1700]['TZA'] if n==MASC]); corta('1683-1697','TZA',ZANZ.buffer(.01),'Zanzibar e Pemba (reinos suaílis, tributários de Portugal)',[MASC])
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0] in '?*': print('SEM NOME',y,a,n)
