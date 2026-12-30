# Correções dos nomes por peça, 1800-1814. A divisão parte da de 1815 já corrigida (bloco 1815-1839) e muda só o que era diferente;
# na Europa, onde Napoleão mudou quase tudo, parte do OpenHistoricalMap ano a ano (dohm) e a Alemanha é montada à parte (alemanha36.py).
# Datas em 31/dez; artigos citados em docs/decisoes.
AE,IO,IR,QI,PRU='Império Austríaco','Império Otomano','Império Russo','Império Qing','Reino da Prússia'
T='1800-1814'; COI='Índia (Companhia Britânica das Índias Orientais)'; EGI='Egito (eialete otomano)'
def cl(n,y):
    '''forma da Cliopatria no ano dado'''
    l=[r[3] for r in CL if r[0]==n and r[1]<=y<=r[2]]; assert l,(n,y); return unary_union(l)
def fora(t,paises,nome):
    """o país inteiro com um nome só"""
    corta(t,paises,None,nome)
def dohm(t,paises,troca):
    """nos anos t, a divisão do OpenHistoricalMap daquele ano com os nomes trocados; o que não estiver em troca fica '?nome'"""
    for y in anos(t):
        for a in paises.split():
            D[y][a]=[[troca.get(o,'?'+o),g,o] for i,g in B[a][1][B[a][0][y]].items() for o in [ON[i] if i else '—']]
def segue(l,paises,de):
    """[(anos, nome novo)] para as peças chamadas de"""
    for t,n in l: corta(t,paises,None,n,de if isinstance(de,list) else [de])
d35(T,' '.join(D35[1815]))
exec(open('alemanha36.py').read()); alemanha(); print('Alemanha pronta',flush=True)
AH='Monarquia de Habsburgo'; HAB=lambda t,p:segue([(t,AH)],p,AE)
RF,IFR,RFR='República Francesa (Consulado)','Império Francês','Reino da França (Restauração)'; FRS=['French Republic','French Republic (Empire)','French Empire']
FRN=lambda y:RF if y<1804 else IFR
SAR='Reino da Sardenha'; ILI,ILO='Províncias Ilírias (Império Francês)','Províncias Ilírias (ocupação austríaca)'; KIT='Reino da Itália (napoleônico)'; BMR='Baixo e Médio Reno (administração prussiana)'
# --- França, Países Baixos, Suíça
for y in ANOS:
    f={k:FRN(y) for k in FRS}|{'Kingdom of France':RFR,'—':RFR if y==1814 else FRN(y)}
    dohm(y,'BEL LUX',f|{'Batavian Republic':'República Batava','Batavian Commonwealth':'República Batava','Kingdom of Holland':'Reino da Holanda'})
    dohm(y,'NLD',f|{'Batavian Republic':'República Batava','Batavian Commonwealth':'República Batava','Kingdom of Holland':'Reino da Holanda','Sovereign Principality of the United Netherlands':'Principado Soberano dos Países Baixos Unidos'})
    dohm(y,'CHE',f|{'Helvetic Republic':'República Helvética','Valais Republic':'República do Valais','Swiss Confederation':'Suíça','Kingdom of Prussia':'Principado de Neuchâtel (Prússia)','Principality of Neuchâtel':'Principado de Neuchâtel (marechal Berthier)','Holy Roman Empire':AH,'—':'Principado de Neuchâtel (Prússia)'})
    dohm(y,'FRA',f|{'Kingdom of Sardinia':SAR}); corta(y,'FRA',box(-65,-30,-20,30),'?',None); corta(y,'FRA',box(40,-30,60,0),'?',None)
corta('1800-1814','NLD',box(-75,5,-55,25),'Curaçao e dependências')
BGO='Bélgica (governo-geral provisório)'; corta('1814','BEL NLD',None,BGO,[RFR],['—'])
MOSA=faixa((4.75,49.4),(4.8,50.0),(4.83,50.14),(4.91,50.26),(4.87,50.46),(5.09,50.49),(5.24,50.52),(5.57,50.64),(5.70,50.73),(5.69,50.85),(5.80,51.10),(5.98,51.19),(6.17,51.37),(6.05,51.6),(5.95,51.75),(6.6,51.8),(6.8,50),(6.6,49.3))
corta('1814','BEL NLD',MOSA,BMR,[BGO]); corta('1814','BEL',adm('BEL','Luxembourg'),BMR,[BGO]); corta('1814','LUX',None,BMR)   # a margem direita do Mosa ficou com a administração prussiana até 1815
FRIC=[g for n,g,_ in D[1800]['CHE'] if n==AH]; corta('1801','CHE',None,RF,[AH]); corta('1802','CHE',None,'República Helvética',[AH])
VAL=h(2956014); GEN=box(5.9,46.1,6.34,46.4); corta('1810-1812','CHE',VAL,IFR); corta('1813','CHE',VAL,'Valais (ocupação aliada)',[IFR]); corta('1813','CHE',GEN,'República de Genebra (restaurada)',[IFR])
BASI='Antigo Bispado da Basileia (governo-geral aliado)'; corta('1813','CHE',None,BASI,[IFR]); corta('1814','CHE',VAL.union(GEN).union(h(2748491)),'Suíça'); corta('1814','CHE',None,BASI,['Principado de Neuchâtel (Prússia)'])
corta('1814','FRA',box(5.5,43.4,8,46.5),SAR,[RFR],['—']); corta('1814','FRA',None,RFR,[SAR],['Kingdom of France'])
corta('1800-1803','MCO',None,RF); corta('1804-1813','MCO',None,IFR); corta('1814','MCO',None,'Mônaco')
# --- colônias francesas
GUI,GUA,MTQ,REU=box(-55,2,-51,6.2),box(-62,15.7,-60.9,16.7),box(-61.4,14.3,-60.7,15),box(55,-21.6,56,-20.7)
for g,l in ((GUI,[('1800-1808','Guiana Francesa'),('1809-1814','Guiana Francesa (ocupação luso-brasileira)')]),(GUA,[('1800 1802-1809 1814','Guadalupe'),('1801','Guadalupe (governo de Magloire Pélage)'),('1810-1813','Guadalupe (ocupação britânica)')]),
            (MTQ,[('1800-1801 1809-1813','Martinica (ocupação britânica)'),('1802-1808 1814','Martinica')]),(REU,[('1800-1805','Reunião'),('1806-1809','Ilha Bonaparte (França)'),('1810-1814','Ilha Bourbon (ocupação britânica)')])):
    for t,n in l: corta(t,'FRA',g,n)
corta(T,'FRA',None,'Sultanatos das Comores',['?'])
corta('1800-1809','MUS',None,'Maurício (Ilha de França)'); corta('1810-1814','MUS',None,'Maurício (ocupação britânica)'); corta('1800-1809','SYC',None,'Seicheles (França)')
corta('1800-1802 1807-1814','CUW',None,'Curaçao (ocupação britânica)'); corta('1800-1802 1807-1814','NLD',box(-75,5,-55,25),'Curaçao (ocupação britânica)'); corta('1803-1806','CUW NLD',None,'Curaçao (República Batava)',['Curaçao e dependências'])
corta('1801 1807-1814','VIR',None,'Índias Ocidentais Dinamarquesas (ocupação britânica)'); corta('1800-1801','LCA',None,'Santa Lúcia (ocupação britânica)'); corta('1802','LCA',None,'Santa Lúcia (França)'); corta('1802','TTO',box(-60.95,11.08,-60.4,11.45),'Tobago (França)')
corta('1802-1803','SUR',None,'Suriname (República Batava)'); corta('1802','GUY',None,'Demerara-Essequibo e Berbice (República Batava)',['Demerara-Essequibo e Berbice (britânicas)']); corta('1800-1801 1803-1814','GUY',None,'Demerara-Essequibo e Berbice (ocupação britânica)',['Demerara-Essequibo e Berbice (britânicas)'])
# --- Ilhas Britânicas, Malta, Escandinávia
corta('1800','GBR',None,'Reino da Grã-Bretanha'); corta('1800','IRL',None,'Reino da Irlanda'); corta('1800','GBR',box(-8.3,53.9,-5.3,55.4).difference(box(-6.0,55.2,-5.0,56)),'Reino da Irlanda')
corta('1800-1812','MLT',None,'Malta (protetorado britânico)')
DN='Dinamarca-Noruega'; corta('1800-1813','DNK NOR',None,DN,['Dinamarca','Noruega (em união com a Suécia)']); corta('1809-1813','DNK',box(11.4,56.6,11.8,56.8),'Anholt (ocupação britânica)')
SUE='Suécia'; GDF='Grão-Ducado da Finlândia'; corta('1800-1813','SWE',None,SUE); corta('1800-1808','ALD',None,SUE)
FRU='Finlândia (ocupação russa)'; NKEM=faixa((20,69.6),(20,65.5),(24.5,65.4),(24.55,65.75),(25.7,66.5),(26.6,67.0),(27.4,68.0),(28.6,69.9),(26,70.5))
SFI=ohm('Sweden',1800,'FIN'); SRU=unary_union([g for n,g,_ in D35[1815]['RUS'] if n==GDF]).intersection(box(27,65.3,31,68.7))   # Salla e Kuusamo oriental
corta('1800-1811','FIN RUS',None,IR,[GDF]); corta('1800-1807','FIN RUS',SFI.union(SRU).buffer(.002),SUE,[IR]); corta('1808','FIN RUS',SFI.union(SRU).buffer(.002),FRU,[IR]); corta('1808','FIN',NKEM,SUE,[FRU]); corta('1809-1811','FIN RUS',SFI.union(SRU).buffer(.002),GDF,[IR])   # a Velha Finlândia (Vyborg) só se uniu em janeiro de 1812
# --- Áustria e Boêmia
HAB('1800-1803','CZE HUN SVK ROU SRB BIH'); 
for y in range(1800,1814):
    N=AH if y<1804 else AE; f={k:N for k in('Holy Roman Empire','—','Austrian Empire')}|{'Kingdom of Prussia':PRU}
    dohm(y,'AUT',f|{'French Empire':ILI,'Kingdom of Bavaria':'Reino da Baviera'}); dohm(y,'SVN',f|{'French Empire':ILI,'Kingdom of Italy':KIT}); dohm(y,'HRV',f|{'French Empire':ILI,'Kingdom of Italy':KIT,'Republic of Ragusa':'República de Ragusa'})
SAL=h(2806820); SA2=h(2809504); TIR=unary_union([h(2806830),adm('AUT','Vorarlberg')]).buffer(.003); corta('1800-1802','AUT',SAL.buffer(.002),'Principado-Arcebispado de Salzburgo'); corta('1803-1805','AUT',SA2.buffer(.002),'Eleitorado de Salzburgo')
TOF='Tirol (ocupação franco-bávara)'; corta('1805','AUT',TIR,TOF,[AE]); corta('1806-1808','AUT',None,'Reino da Baviera',[AE],['—']); corta('1809','AUT',None,'Salzburgo e Innviertel (administração francesa)',[AE],['—']); corta('1809','AUT',TIR,'Reino da Baviera',['Salzburgo e Innviertel (administração francesa)'])
corta('1809','AUT',adm('AUT','Tirol'),'Reino da Baviera',[ILI]); corta('1805','SVN HRV',None,AE,[KIT]); corta('1813','AUT SVN HRV',None,ILO,[ILI]); corta('1806-1807','HRV',None,'República de Ragusa (ocupação francesa)',['República de Ragusa'])
RAG=ohm('Republic of Ragusa',1800,'HRV').buffer(.002); corta('1813','HRV',RAG,'Ragusa (guarnição francesa)',[ILO]); corta('1811-1814','HRV',box(16.03,42.99,16.27,43.09),'Vis (base britânica)')
# --- Itália
IT_={'Kingdom of Naples':'Reino de Nápoles','Kingdom of Sicily':'Reino da Sicília','Kingdom of Sardinia':SAR,'Cisalpine Republic':'República Cisalpina','Italian Republic':'República Italiana','Papal States':'Estados Papais','Grand Duchy of Tuscany':'Grão-Ducado da Toscana (ocupação francesa)',
 'Kingdom of Etruria':'Reino da Etrúria','Duchy of Parma and Piacenza':'Ducado de Parma','Ligurian Republic':'República Lígure','Republic of Lucca':'República de Lucca','Principality of Piombino':'Principado de Piombino','Principality of Lucca and Piombino':'Principado de Lucca e Piombino','Kingdom of Italy':KIT,'Kingdom of Bavaria':'Reino da Baviera'}
for y in range(1800,1814):
    N=AH if y<1804 else AE; dohm(y,'ITA',IT_|{k:FRN(y) for k in FRS}|{'Holy Roman Empire':N,'Austrian Empire':N,'—':N})
SUBA=box(6,43.9,9.2,46.6); corta('1800-1801','ITA',SUBA,'República Subalpina (ocupação francesa)',[AH]); corta('1800-1802','ITA',adm('ITA','Trento'),'Príncipe-Bispado de Trento',[AH])
corta('1802-1807','ITA',None,'Parma e Placência (administração francesa)',['Ducado de Parma'])
VEN=h(2832651).buffer(.002); VOF='Vêneto (ocupação francesa)'; corta('1805','ITA',VEN,VOF,[KIT]); TREN=adm('ITA','Trento','Bozen').buffer(.004); corta('1805','ITA',TREN,TOF,[AE]); corta('1806-1809','ITA',TREN.union(box(11.95,46.4,12.4,46.7)),'Reino da Baviera',[AE,KIT])
TOSC=unary_union([ohm('Kingdom of Etruria',1804,'ITA'),ohm('Kingdom of Etruria',1802,'ITA')]).buffer(.002); corta('1807','ITA',TOSC,'Toscana (administração francesa)',[IFR])
MARC=pol(ohm('Kingdom of Italy',1809,'ITA').difference(ohm('Kingdom of Italy',1808,'ITA').buffer(.002))).difference(TREN); corta('1808','ITA',MARC,KIT,['Estados Papais']); corta('1808','ITA',None,'Estados Papais (ocupação francesa)',['Estados Papais'])
corta('1806-1807','ITA',None,'Reino de Nápoles (José Bonaparte)',['Reino de Nápoles']); corta('1808-1814','ITA',None,'Reino de Nápoles (Joaquim Murat)',['Reino de Nápoles']); corta('1806-1814','ITA',None,'Reino da Sicília (Bourbon)',['Reino da Sicília']); corta('1810-1813','ITA',None,ILI,[AE]); corta('1813','ITA',None,ILO,[ILI])
BEN,PON=h(2696926),h(2696923); corta('1800-1805','ITA',BEN.union(PON),'Estados Papais'); corta('1806-1814','ITA',BEN,'Principado de Benevento (Talleyrand)'); corta('1806-1814','ITA',PON,'Principado de Pontecorvo (Bernadotte)')
corta('1800','ITA',box(10.3,43.75,10.75,44.15),'República de Lucca',['?']) if 0 else None
GENO='República Genovesa (restaurada; ocupação britânica)'; corta('1814','ITA',ohm('Ligurian Republic',1804,'ITA').buffer(.002),GENO,[SAR]); LEG=adm('ITA','Bologna','Ferrara','Ravenna','Forlì-Cesena','Rimini'); corta('1814','ITA',LEG,'Legações (ocupação austríaca)',['Estados Papais']); corta('1814','ITA',adm('ITA','Pesaro e Urbino','Ancona','Macerata','Fermo','Ascoli Piceno'),'Marcas (ocupação napolitana)',['Estados Papais'])
corta('1814','ITA',box(10.08,42.7,10.46,42.9),'Principado de Elba (Napoleão)'); corta('1814','ITA',None,'Ducado de Parma (administração austríaca)',['Ducado de Parma'])
# --- Polônia, Lituânia, Belarus
DV='Ducado de Varsóvia'; DVR=DV+' (ocupação russa)'; DZ='Cidade Livre de Danzig (sob proteção francesa)'
for y in ANOS:
    N=AH if y<1804 else AE; dohm(y,'POL LTU BLR',{'Kingdom of Prussia':PRU,'Russian Empire':IR,'Austrian Empire':N,'Holy Roman Empire':PRU,'Duchy of Warsaw':DV if y<1813 else DVR,'Free City of Danzig':DZ,'Kingdom of Saxony':'Reino da Saxônia','—':PRU if y==1814 else N})
SAXP=ohm('Kingdom of Saxony',1806,'POL').buffer(.003); corta('1800-1805','POL',SAXP,'Eleitorado da Saxônia',[PRU]); corta('1813','POL',None,'Saxônia (administração russa)',['Reino da Saxônia']); corta('1814','POL',None,'Saxônia (administração prussiana)',['Reino da Saxônia'])
corta('1800-1805','POL',box(18,49.3,19.5,50.1),AH,[PRU],['Holy Roman Empire']) ; corta('1804-1805','POL',None,AE,[AH])
STET,KUS,GLO=[NE['POL'].intersection(Point(p).buffer(.09)) for p in((14.55,53.43),(14.65,52.59),(16.09,51.66))]
for g,n,t in((STET,'Stettin (guarnição francesa)','1808-1812'),(KUS,'Küstrin (guarnição francesa)','1808-1813'),(GLO,'Glogau (guarnição francesa)','1808-1813')): corta(t,'POL',g,n,[PRU])
# --- Ucrânia, Moldávia, Romênia
TARN=pol(ohm('Austrian Empire',1808,'UKR').difference(ohm('Austrian Empire',1810,'UKR').buffer(.003))); corta('1810-1814','UKR',TARN,IR); HAB('1800-1803','UKR')
R1,R2='Principado da Moldávia','Principado da Valáquia'; BESS=ohm('Ottoman Empire',1810,'MDA','UKR').buffer(.002); KHO=faixa((25.8,48.8),(26.0,48.08),(26.6,48.15),(27.05,48.0),(27.45,48.05),(27.75,48.3),(27.9,48.55),(28.0,48.8)); BUD=faixa((28.05,46.4),(28.6,46.55),(29.3,46.72),(29.42,46.95),(29.65,46.95),(30.9,46.4),(30.9,45.0),(28.0,45.2)); BOC='Budjak e Khotyn (ocupação russa)'
corta('1800-1811','MDA UKR',BESS,R1); corta('1800-1811','MDA UKR',BUD.intersection(BESS),IO); corta('1800-1811','UKR MDA',KHO.intersection(BESS),IO)
corta('1806-1811','MDA ROU',None,R1+' (ocupação russa)',[R1]); corta('1806-1811','UKR',BESS,BOC,[R1]); corta('1806-1811','MDA UKR',None,BOC,[IO]); corta('1806-1808','UKR',Point(28.84,45.35).buffer(.12),IO,[BOC]); corta('1806-1811','ROU',None,R2+' (ocupação russa)',[R2])
corta('1809-1811','ROU',Point(27.95,45.27).buffer(.21),R2+' (ocupação russa)',[IO]); corta('1810-1811','ROU',Point(25.97,43.9).buffer(.14).union(Point(24.87,43.75).buffer(.11)),R2+' (ocupação russa)',[IO])
# --- Bálcãs
corta('1800-1806','GRC',None,'República Septinsular (protetorado russo)',['Estados Unidos das Ilhas Jônicas (protetorado britânico)']); JF,JB='Ilhas Jônicas (França)','Ilhas Jônicas (ocupação britânica)'; ION='Estados Unidos das Ilhas Jônicas (protetorado britânico)'
corta('1807-1808','GRC',None,JF,[ION]); corta('1809','GRC',box(19,38.55,21,40),JF,[ION]); corta('1810-1813','GRC',box(19,39.1,20.4,40),JF,[ION]); corta('1809-1814','GRC',None,JB,[ION])
BOK=[AE]; corta('1800-1803','MNE',None,AH,BOK); corta('1806','MNE',None,'Boca de Kotor (ocupação russa)',BOK); corta('1807-1808','MNE',None,KIT,BOK); corta('1809-1812','MNE BIH',None,ILI,BOK); corta('1813','MNE',None,'Boca de Kotor (união com Montenegro)',BOK)
# --- Cáucaso
KK='Reino de Kartli-Kakheti'; KAK=ohm('Kingdom of Kartli-Kakheti',1800,'GEO','ARM','AZE').union(ohm('Qajar Iran',1800,'GEO')).buffer(.002); IME=pol(NE['GEO'].difference(KAK)); DJA=faixa((46.0,41.75),(46.45,41.3),(47.2,41.25),(47.3,41.6),(46.4,41.95)); RUS_=[IR]
corta('1800','GEO ARM',KAK,KK,RUS_); corta('1800','AZE',KAK,KK,RUS_); corta('1800-1803','GEO',IME,'Reino de Imereti',RUS_); corta('1804-1809','GEO',IME,'Reino de Imereti (vassalo russo)',RUS_)
segue([('1800-1802','Principado da Mingrélia')],'GEO','Principado da Mingrélia (vassalo russo)'); segue([('1800-1809','Principado da Gúria')],'GEO','Principado da Gúria (vassalo russo)'); segue([('1800-1809','Principado da Abecásia')],'GEO','Principado da Abecásia (vassalo russo)')
KAZE='Canatos do Azerbaijão'; KDI='Canatos do Azerbaijão (disputados, controlados pela Rússia)'; GANJ=Point(46.36,40.65).buffer(.55).intersection(box(45.6,40.35,47.0,41.1)); NORD=faixa((47.6,42.2),(47.75,41.25),(48.7,40.95),(49.0,40.2),(49.3,39.9),(51,40.1),(50,42)); TAL=box(48.0,38.3,49.2,39.2)
corta('1800-1812','AZE',NE['AZE'].difference(KAK),KDI,RUS_); corta('1800-1803','AZE',None,KAZE,[KDI]); corta('1804','AZE',NE['AZE'].difference(GANJ),KAZE,[KDI]); corta('1805','AZE',NORD.union(TAL),KAZE,[KDI]); corta('1804-1805','AZE',GANJ,IR,[KDI]); corta('1809-1812','AZE',TAL,'Pérsia',[KDI])
corta('1800-1804','ARM',NE['ARM'].difference(KAK),KAZE,RUS_); corta('1805-1812','ARM',NE['ARM'].difference(KAK).intersection(box(45.2,38.8,46.7,40.0)),KDI,RUS_); corta('1800-1804','ARM',box(43.4,40.3,44.35,41.2),'Canatos de Erivã e Nakhchivan (Pérsia)',[KAZE])
corta('1800-1802','AZE',DJA,'Comunidades livres de Djaro-Belokani'); corta('1803-1812','AZE',DJA,IR,[KDI]); corta('1809-1811','RUS',Point(37.32,44.89).buffer(.09),'Anapa (ocupação russa)',[IO]); corta('1809-1811','GEO',Point(41.67,42.15).buffer(.08),'Poti (ocupação russa)',[IO])
# --- Ásia Central
KOK_='Canato de Kokand'; KIN='Quirguizes do norte (vale do Chu e Issyk-Kul)'; KHI='Canato de Khiva'; BKH='Emirado de Bukhara'; TSH='Estado de Tashkent'; ZS='Zhuz Sênior cazaque'
corta(T,'KGZ',None,KIN,[IR]); corta(T,'UZB',box(62.5,41.5,67,44),BKH,[IR]); corta(T,'UZB',None,KHI,[IR])
corta(T,'KAZ',adm('KAZ','Zhambyl'),ZS,[KOK_]); corta('1800-1807','KAZ',None,TSH,[KOK_]); corta('1808-1814','KAZ',None,'Médio Syr Darya (disputado entre cazaques e Kokand)',[KOK_]); corta('1800-1807','UZB',adm('UZB','Tashkent').intersection(box(68.5,40.6,70.6,42.5)),TSH)
corta('1800','KAZ',None,IR,['Horda de Bukey (vassala russa)'])   # a horda nasceu em 1801
# --- Oriente Médio
corta('1800','EGY',NE['EGY'].difference(box(32.6,27.5,36,31.6)),'Egito (ocupação francesa)',[EGI]); corta('1800','EGY',None,IO,[EGI])
DIR='Emirado de Diriyah (Primeiro Estado Saudita)'; TA='Tribos árabes'; XEI='Xerifado de Meca (Império Otomano)'; HEJ=unary_union([g for n,g,_ in D35[1815]['SAU'] if n==EGI])
ASI=box(41.0,17.3,44.6,20.3); corta('1802-1814','SAU',ASI,'Asir (vassalo de Diriyah)',[EGI]); corta('1800-1801','SAU',ASI,TA,[EGI]); corta('1800-1802','SAU',None,XEI,[EGI]); corta('1803-1811','SAU',None,'Xerifado de Meca (vassalo saudita)',[EGI])
MED=box(34,23.2,41.5,30); corta('1812','SAU',HEJ.difference(MED),'Xerifado de Meca (vassalo saudita)',[EGI])
IMA='Imamato do Iêmen'; corta('1800-1802','YEM',None,IMA,['Tihama (xarifes de Abu Arish)'])
corta('1800-1802','IRN',Point(59.6,36.3).buffer(.75),'Mashhad (afexáridas)')
# --- Índia: maratas até 1803, Awadh e Carnático antes de 1801 (sikhs, Nepal e maratas do norte entram por cidade em zonas36.py)
MAR='Confederação Maratha'; AWA='Awadh (nababos)'; corta('1800','IND',ohm('Awadh',1800,'IND'),AWA,[COI]); corta('1801-1814','IND',ohm('Awadh',1805,'IND'),AWA,[COI]); corta('1800','IND',ohm('Carnatic Sultanate',1800,'IND'),'Nababado do Carnático (Arcot)',[COI])
corta('1800-1813','NPL',None,'Nepal')
# --- Indochina, Malásia, Indonésia
BIR='Reino da Birmânia'; corta('1800-1803','THA LAO',unary_union([sem(1800,'THA'),sem(1800,'LAO')]),BIR,['Sião']); corta('1800-1801','VNM',None,'Vietnã (dinastia Tây Sơn)',['Vietnã (dinastia Nguyễn)'])
IOH='Índias Orientais Holandesas'; IOB=IOH+' (ocupação britânica)'; MOLU=adm('IDN','Maluku','Maluku Utara'); corta('1800-1810','IDN',None,IOH,[IOB]); corta('1800','IDN',adm('IDN','Maluku'),IOB,[IOH]); corta('1801-1802','IDN',MOLU,IOB,[IOH]); corta('1800-1802','IDN',adm('IDN','Sumatera Barat'),IOB,[IOH])
corta('1810','IDN',MOLU,IOB,[IOH]); corta('1806-1809','IDN',None,IOH+' (Reino da Holanda)',[IOH]); corta('1810','IDN',None,IOH+' (Império Francês)',[IOH])
corta('1800-1806','JPN',None,'Ezo (ainus; leste sob o xogunato desde 1799)',['Ezo (ainus; administração do xogunato)'])
# --- Pacífico
NSW='Nova Gales do Sul (britânica)'; ABO='Povos aborígenes'; corta('1800-1802','AUS',box(143,-44.5,149.5,-39.3),'Povos aborígenes da Tasmânia',[NSW]); corta('1800-1813','NFK',None,NSW); corta('1800-1809','USA',box(-160.4,21.7,-159.2,22.3),'Reino de Kauai')
# --- América do Norte
EUA='Estados Unidos'; VNE='Vice-Reino da Nova Espanha (Espanha)'; RUP='Terra de Rupert (Cia. da Baía de Hudson)'; ASS='Colônia do Rio Vermelho (Assiniboia)'; FLO='Flórida (Espanha)'; COLN='Colúmbia (postos de peles da Cia. do Noroeste)'; NTW='Território do Noroeste (postos da Cia. do Noroeste)'; NCP='Nova Caledônia (postos de peles britânicos)'
corta('1800-1811','USA CAN',None,RUP,[ASS]); corta('1800-1814','USA',h(2747198).union(ohm('Louisiana Neutral Ground',1816,'USA')) if 0 else h(2744902),FLO,[EUA]); corta('1800-1809','USA',h(2744901),FLO,[EUA]); corta('1810-1812','USA',h(2747243),FLO,[EUA]); corta('1800-1805','USA',None,VNE,['Terra neutra da Louisiana (Estados Unidos e Espanha)'])
LUIS=h(2807216); corta('1800-1802','USA',LUIS,'Luisiana (Espanha)',[EUA]); corta('1803','USA',LUIS.intersection(box(-116,33.0,-88,50.5)),'Alta Luisiana (administração espanhola)',[EUA])
corta('1800-1806','USA CAN',None,'Povos indígenas',[COLN]); corta('1800-1804','CAN',None,'Povos indígenas',[NCP])
corta('1800-1801','ALA',None,None) if 0 else None
# --- Caribe
TOU='Saint-Domingue (governo de Toussaint Louverture)'; fora('1800-1801','HTI',TOU); fora('1801','DOM',TOU); fora('1802','HTI','Saint-Domingue (guerra de independência)'); fora('1803','HTI','Saint-Domingue (exército de Dessalines)'); fora('1802-1808','DOM','Santo Domingo (França)')
fora('1804-1805','HTI','Império do Haiti (Jacques I)'); corta('1806-1810','HTI',None,'Estado do Haiti (Christophe)',['Reino do Haiti (Henrique I)']); corta('1810-1811','HTI',adm('HTI','Sud',"Grand'Anse",'Nippes') if "Grand'Anse" in ADM['HTI'] and 'Nippes' in ADM['HTI'] else box(-74.6,17.9,-73.0,18.75),'Estado do Sul (Haiti; Rigaud e Borgella)',['República do Haiti'])
# --- América do Sul
VRG='Vice-Reino de Nova Granada (Espanha)'; NG='Províncias Unidas de Nova Granada'; CV='Capitania-Geral da Venezuela (Espanha)'; PLA='Vice-Reino do Rio da Prata (Espanha)'; PUP='Províncias Unidas do Rio da Prata'; APR='Alto Peru (realistas)'; LFA='Liga Federal (Artigas)'; CCH='Capitania-Geral do Chile (Espanha)'
segue([('1800-1809',VRG),('1810','Nova Granada (juntas autônomas)')],'COL PAN VEN ECU PER BRA',NG)
segue([('1810','Junta Suprema de Caracas'),('1811','Primeira República da Venezuela'),('1813','Segunda República da Venezuela')],'VEN GUY COL BRA',CV)
segue([('1800-1809',PLA),('1810',PUP)],'BOL CHL ARG PER PRY BRA',APR); segue([('1800-1809',PLA)],'ARG CHL BOL URY PRY BRA',PUP); segue([('1800-1809',PLA),('1810-1814',PUP)],'ARG URY BRA',LFA); segue([('1810-1813','Chile (Pátria Velha)')],'CHL ARG',CCH)
segue([('1800-1809',PLA),('1810','Paraguai (Espanha; governador Velasco)')],'PRY ARG BRA','Paraguai')
corta('1810','URY',None,'Banda Oriental (Espanha)'); corta('1811','URY',None,'Banda Oriental (Espanha; vice-rei Elío)'); corta('1812-1813','URY',Point(-56.17,-34.85).buffer(.13),'Montevidéu (realistas, sitiada)',[PUP])
BRP,BRC='Estado do Brasil (Portugal)','Estado do Brasil (Portugal; sede da corte)'; RBR='Reino do Brasil (Reino Unido de Portugal, Brasil e Algarves)'; segue([('1800-1807',BRP),('1808-1814',BRC)],'BRA PER BOL PRY COL VEN URY',RBR)
MISS=faixa((-56.65,-29.45),(-55.6,-29.6),(-54.6,-29.55),(-53.8,-29.25),(-53.3,-28.6),(-53.35,-27.9),(-53.8,-27.0),(-56,-27.3),(-58,-29.5)); QUAR=faixa((-58,-30.4),(-57.5,-29.6),(-56.65,-29.45),(-55.6,-29.6),(-55.0,-30.0),(-54.9,-30.6),(-55.2,-31.0),(-55.6,-31.1),(-58,-30.5)); JAG=faixa((-55.2,-31.0),(-54.9,-30.6),(-54.3,-30.7),(-53.7,-31.2),(-53.1,-31.7),(-53.2,-32.9),(-54.6,-32))
corta('1800','BRA',MISS.union(QUAR).union(JAG),PLA,[BRP]); corta('1801-1809','BRA',QUAR,PLA,[BRP,BRC]); corta('1810-1811','BRA',QUAR,PUP,[BRC])   # Sete Povos: conquista de 1801; entre o Quaraí e o Ibicuí: 1811-1812
corta('1800-1810','FLK',None,'Ilhas Malvinas (Espanha)')
corta('1800-1806 1808-1814','PRT',None,'Reino de Portugal'); corta('1807','PRT',None,'Portugal (ocupação francesa)'); corta('1807','PRT',box(-26,36,-24,40).union(box(-32,36.5,-24.5,40)),'Reino de Portugal'); corta('1801 1807','PRT',box(-17.6,32.3,-16,33.3),'Madeira (ocupação britânica)')
corta('1800-1801','ESP',box(3.7,39.75,4.4,40.15),'Minorca (ocupação britânica)'); OLIV=Point(-7.1,38.68).buffer(.13); corta('1800','ESP',OLIV,'Reino de Portugal')
# --- Povos indígenas que o mapa do app já mostra fora do domínio dos Estados e que a divisão de 1815 não tinha
import grid,time; _t0=time.time(); print('até povos indígenas',flush=True)
INDIG={l.strip() for l in open('indig36.txt')}
_ap={}; _ig={}
def forma_app(y):
    """formas do mapa atual do app em y: nome -> polígono (só os de INDIG)"""
    e=next(e for e in grid.hist()['eras'] if e['y0']<=y<=e['y1']); sy=grid.hist()['snaps'][e['s']]['y']
    if e['y0'] in _ap: return _ap[e['y0']]
    U={i for i,u in enumerate(e['u']) if u[0] in INDIG}; o=collections.defaultdict(list)
    for u,t in grid.le_fil3(f'{grid.ASSETS}/hist/f{sy}.bin'):
        k=e['m'][u] if u<len(e['m']) else -1
        if k in U: o[e['u'][k][0]]+=[Polygon(x) for x in t.tolist()]
    r={}
    for n,l in o.items():
        g=pol(make_valid(unary_union([p.buffer(2e-4) for p in l if p.is_valid and p.area>0]))); q=(n,round(g.area,4),tuple(round(v,2) for v in g.bounds)); r[n]=_ig.setdefault(q,g)
    _ap[e['y0']]=r; return r
for y in ANOS:
    for n_,g_ in forma_app(y).items():
        for a_,de_ in (('USA',[EUA,VNE,COLN,ASS,RUP,'Luisiana (Espanha)','Alta Luisiana (administração espanhola)','Povos indígenas']),('CAN',[NCP,COLN,NTW,RUP,EUA,'Povos indígenas'])):
            if g_.intersects(NE[a_]): corta(y,a_,g_,n_,de_)
exec(open('africa36.py').read())
_q=collections.defaultdict(set)
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0]=='?': _q[a,n].add(y)
for k,v in _q.items(): print('SEM NOME',k,sorted(v),flush=True)

# --- guerras: nome do ano
ESG='Espanha (Guerra Peninsular)'; corta('1808-1813','ESP',None,ESG,['Espanha'])
EUA='Estados Unidos'; EUG='Estados Unidos (Guerra de 1812)'; corta('1812-1814','USA',None,EUG,[EUA])
PRUF='Prússia (ocupação francesa)'
# Trieste e Gorizia: das Províncias Ilírias, não da França; ocupadas pela Áustria no fim de 1813
TRI=box(13.3,45.5,14.0,46.75); corta('1809-1812','ITA',TRI,ILI,['Império Francês']); corta('1813','ITA',TRI,ILO,['Império Francês'])
# Elba: do principado de Piombino (com praças da Toscana e de Nápoles) até a França a anexar em 1802
ELB=box(9.75,42.5,10.46,42.9); corta('1800-1801','ITA',ELB,'Principado de Piombino'); corta('1802-1803','ITA',ELB,'República Francesa (Consulado)'); corta('1804-1813','ITA',ELB,'Império Francês')
# Derbent: canato, tomado pela Rússia em 1806
corta('1800-1805','RUS',Polygon([(47.6,41.0),(48.9,41.0),(48.65,42.0),(48.25,42.3),(47.95,42.2),(47.7,41.8)]),'Canatos do Azerbaijão',['Império Russo'])
