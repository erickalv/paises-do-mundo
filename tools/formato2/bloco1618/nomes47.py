# Correções dos nomes por peça, 1618-1634. A divisão parte da de 1635 já corrigida (bloco 1635-1649) e muda só o que era diferente.
# Datas em 31/dez; artigos citados em docs/decisoes/2026-12-23-bloco-1618-1634.md.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Brandemburgo-Prússia'
T='1618-1634'; COI='Índia (Companhia Inglesa das Índias Orientais)'; NADA=None   # NADA: fica o mapa do app
def cl(n,y):
    '''forma da Cliopatria no ano dado'''
    l=[r[3] for r in CL if r[0]==n and r[1]<=y<=r[2]]; assert l,(n,y); return unary_union(l)
def dif(a,b,r=.004): return limpo(a.difference(b.buffer(r)),.006)
def lado(dom,pts,f,mk=20):
    '''a parte de dom mais perto das cidades da facção f (linha solta)'''
    return zona(pol(dom),[(b,a,x) for a,b,x in pts],P=.01,minkm2=mk)[f].buffer(.002)
def d3(nome,ano,*paises):
    '''o que era de `nome` na divisão já corrigida de 1635-1649 (ou de um bloco seguinte)'''
    return unary_union([g.buffer(1e-4) for a in paises for n,g,_ in (D46 if ano<1650 else D45 if ano<1660 else D44 if ano<1683 else D43 if ano<1700 else D42 if ano<1715 else D41)[ano][a] if n==nome])
def quem(n,ano=1635): return ' '.join(a for a in D46[ano] if any(x==n for x,_,_ in D46[ano][a]))   # países em que o nome aparece
bola=lambda x,y,r:Point(x,y).buffer(r)
def km(n,g): print(n,'km²',round(km2(g))); return g
d46(T,' '.join(D46[1635]))
RFE='Reino da França'; ESPA='Espanha'; RDN='República das Duas Nações'; DSA='Ducado de Saboia'; VEN='República de Veneza'; CZA='Czarado da Rússia'; NLS='República das Sete Províncias Unidas'; PIN='Povos indígenas do interior da América do Norte'; SUE='Suécia'; DNO='Dinamarca-Noruega'
MOG='Império Mogol'; RAJ0='Reinos rajputes (vassalos do Império Mogol)'; RAJ='Reinos rajputes (tributários dos maratas)'; BG0='Nababado de Bengala'; PER='Pérsia'; PBE='Países Baixos Espanhóis'; SAX='Eleitorado da Saxônia'
INGL,IRLA,ESCO='Reino da Inglaterra','Reino da Irlanda','Reino da Escócia'
# --- Suécia: Älvsborg e a região de Gotemburgo penhoradas à Dinamarca de 1613 a janeiro de 1619
corta('1618','SWE',NE['SWE'].intersection(unary_union([bola(11.97,57.7,.2),bola(12.15,57.8,.17)])),DNO,[SUE])
# --- Boêmia: revolta (1618), Confederação (1619), Silésia ainda revoltada em 31/12/1620
BOP=[(14.42,50.08,'b'),(13.38,49.75,'b'),(14.47,48.97,'b'),(14.66,49.41,'b'),(15.83,50.21,'b'),(15.78,50.04,'b'),(15.27,49.95,'b'),(13.62,50.51,'b'),(14.13,50.53,'b'),(14.04,50.66,'b'),(12.87,50.23,'b'),(12.37,50.08,'b'),(12.7,49.8,'b'),(13.3,49.4,'b'),(14.0,48.95,'b'),(15.0,49.15,'b'),(15.22,49.43,'b'),(15.58,49.6,'b'),(16.27,49.87,'b'),(16.19,50.35,'b'),(15.91,50.56,'b'),(15.05,50.77,'b'),(16.4,50.0,'b'),(16.16,50.16,'b'),(14.9,50.41,'b'),(13.2,50.25,'b'),(16.65,50.43,'b'),(16.5,50.58,'b'),(15.9,49.75,'b'),
  (15.59,49.4,'m'),(15.88,49.21,'m'),(15.45,49.09,'m'),(15.44,49.18,'m'),(16.05,48.86,'m'),(16.6,49.2,'m'),(16.47,49.49,'m'),(16.47,49.76,'m'),(16.66,49.76,'m'),(16.88,49.88,'m'),(16.97,49.97,'m'),(17.25,49.6,'m'),(17.12,49.47,'m'),(17.66,49.22,'m'),(17.13,48.85,'m'),(18.0,49.34,'m'),(18.01,49.6,'m'),(15.94,49.56,'m'),(16.26,49.52,'m'),(18.15,49.64,'m'),(17.3,49.93,'m'),
  (17.9,49.94,'s'),(17.7,50.09,'s'),(17.38,50.12,'s'),(17.2,50.23,'s'),(18.55,49.86,'s'),(18.63,49.75,'s'),(18.35,49.68,'s'),(18.45,49.93,'s'),(17.39,50.29,'s'),(17.02,50.6,'s'),(16.8,50.72,'s'),(16.29,50.77,'s'),(16.45,50.68,'s'),(16.03,50.78,'s'),(15.74,50.9,'s')]
AHB=unary_union([d3(AH,1635,'CZE'),d3(AH,1635,'POL')]); BOE=lado(AHB,BOP,'b'); MOR=lado(AHB,BOP,'m'); km('Boêmia',BOE); km('Morávia',MOR)
BOR='Boêmia (revolta dos estamentos contra os Habsburgo)'; CBO='Confederação Boêmia (Frederico V do Palatinado)'
corta('1618','CZE POL',BOE.buffer(.003),BOR,[AH]); corta('1618','CZE',NE['CZE'].intersection(bola(14.47,48.97,.17)),AH,[BOR])   # České Budějovice fiel ao imperador
corta('1619','CZE POL',None,CBO,[AH]); corta('1620','CZE POL',AHB.difference(unary_union([BOE,MOR])),CBO,[AH]); corta('1619','CZE',NE['CZE'].intersection(bola(14.47,48.97,.17)),AH,[CBO])
# Lusácias: da Boêmia até 1620; ocupadas pela Saxônia em 1620, penhoradas em 1623 e cedidas em 1635
LUP=[(14.42,51.18,'l'),(14.99,51.15,'l'),(14.81,50.9,'l'),(14.67,51.1,'l'),(14.1,51.27,'l'),(13.71,51.87,'l'),(13.89,51.94,'l'),(14.72,51.95,'l'),(14.38,51.57,'l'),(14.25,51.44,'l'),(15.13,51.63,'l'),(14.64,51.74,'l'),(15.29,51.12,'l'),(13.95,51.83,'l'),(14.6,52.13,'l'),(14.72,51.55,'l'),(14.4,52.1,'l'),(15.0,51.35,'l'),(13.74,51.05,'s'),(13.53,51.29,'s'),(13.94,50.96,'s'),(14.07,51.05,'s'),(14.2,51.12,'s'),(13.0,51.56,'s'),(13.23,51.69,'s'),(13.52,51.46,'s'),(13.07,51.99,'s'),(13.92,51.18,'s'),(14.0,51.52,'s'),(13.71,51.63,'s'),(12.65,51.87,'s'),(14.15,50.92,'s'),(13.36,51.95,'s'),(13.7,51.38,'s')]
LUS=lado(d3(SAX,1635,'DEU','POL').intersection(box(13.2,50.7,15.8,52.4)),LUP,'l').union(d3(SAX,1635,'POL')); km('Lusácias',LUS)
corta('1618','DEU POL',LUS.buffer(.003),AH,[SAX]); corta('1619','DEU POL',LUS.buffer(.003),CBO,[SAX]); corta('1620-1634','DEU POL',LUS.buffer(.003),'Lusácias (penhoradas à Saxônia)',[SAX])
corta('1631','CZE',lado(NE['CZE'],[(14.42,50.08,'s'),(14.13,50.53,'s'),(13.82,50.64,'s'),(14.21,50.78,'s'),(14.04,50.66,'s'),(13.64,50.5,'s'),(13.42,50.46,'s'),(12.37,50.08,'s'),(12.87,50.23,'s'),(13.55,50.33,'s'),(14.47,50.35,'s'),(13.2,50.25,'s'),(14.3,50.35,'s'),(12.6,50.18,'s'),(13.38,49.75,'a'),(14.66,49.41,'a'),(15.27,49.95,'a'),(14.9,50.41,'a'),(15.05,50.77,'a'),(14.07,49.96,'a'),(14.65,49.78,'a'),(15.83,50.21,'a'),(12.7,49.8,'a'),(14.83,50.0,'a'),(13.75,50.04,'a')],'s'),'Praga e noroeste da Boêmia (ocupação saxã)',[AH])
corta('1620-1627','AUT',adm('AUT','Oberösterreich'),'Alta Áustria (penhorada à Baviera)',[AH])
# --- Baviera e Palatinado
EBA='Eleitorado da Baviera'; DBA='Ducado da Baviera'; EPA='Eleitorado do Palatinado'; PBV='Palatinado Renano (ocupação bávara)'; PES='Palatinado Renano (ocupação espanhola)'; PSU='Palatinado Renano (ocupação sueca)'; FRK='Frankenthal (guarnição espanhola)'
APA=lado(d3(EBA,1635,'DEU').intersection(box(11.0,48.8,13.4,50.2)),[(11.86,49.45,'o'),(11.46,49.28,'o'),(12.66,49.22,'o'),(12.18,49.45,'o'),(12.39,49.35,'o'),(12.71,49.38,'o'),(12.33,49.88,'o'),(11.89,49.87,'o'),(11.63,49.69,'o'),(11.83,49.75,'o'),(12.3,50.0,'o'),(12.52,49.34,'o'),(12.16,49.68,'o'),(11.7,49.3,'o'),(11.5,49.15,'o'),(11.87,48.92,'b'),(12.85,49.18,'b'),(12.84,49.31,'b'),(12.57,48.88,'b'),(12.1,49.0,'b'),(11.43,48.77,'b'),(11.58,49.03,'b'),(11.68,48.96,'b'),(12.88,49.08,'b'),(12.4,49.0,'b'),(13.13,49.02,'b')],'o'); km('Alto Palatinado',APA)
corta('1618-1620','DEU',APA.buffer(.003),EPA,[EBA]); corta('1621-1627','DEU',APA.buffer(.003),'Alto Palatinado (ocupação bávara)',[EBA]); corta('1618-1622',quem(EBA),None,DBA,[EBA])
PQ=quem(PBV)+' '+' '.join(a for a in quem(PES).split() if a not in quem(PBV).split())
corta('1618-1621',PQ,None,EPA,[PBV]); corta('1618-1619',PQ,None,EPA,[PES]); corta('1618-1622','DEU',None,EPA,[FRK])
corta('1632-1634',PQ,None,PSU,[PES,FRK]); corta('1633-1634',PQ,None,PSU,[PBV]); corta('1632','DEU',NE['DEU'].intersection(bola(8.47,49.49,.07)),PSU,[PBV])   # Mannheim
# --- Renânia, Francônia e Suábia na guerra
ETR='Eleitorado de Tréveris'; TRE='Tréveris (ocupação espanhola)'; TFR='Tréveris e Ehrenbreitstein (guarnições francesas)'
corta('1618-1629','DEU',None,ETR,[TRE]); corta('1632-1634','DEU',None,TFR,[TRE]); corta('1632-1634','DEU',NE['DEU'].intersection(bola(7.62,50.365,.05)),TFR,[ETR])
EMO='Eleitorado de Mogúncia'; MSU='Mogúncia (ocupação sueca)'; corta('1618-1630','DEU',None,EMO,[MSU]); corta('1631-1633','DEU',None,MSU,[EMO])
corta('1631-1634','DEU',None,'Frankfurt (guarnição sueca)',['Cidade Livre de Frankfurt']); corta('1631-1634','DEU',None,'Erfurt (guarnição sueca)',['Cidade de Erfurt'])
WUR,BAM='Principado-Bispado de Würzburg','Principado-Bispado de Bamberg'; FSU='Francônia (ocupação sueca)'; corta('1631-1633','DEU',None,FSU,[WUR]); corta('1633','DEU',None,FSU,[BAM])
PSA='Praças suecas no sul da Alemanha'; corta('1632-1634','DEU',NE['DEU'].intersection(bola(10.9,48.37,.08)),PSA); corta('1632-1633','DEU',NE['DEU'].intersection(bola(10.78,48.72,.07)),PSA); corta('1633','DEU',NE['DEU'].intersection(bola(12.1,49.02,.08)),PSA)   # Augsburgo, Donauwörth e Ratisbona
corta('1618-1633','DEU',None,'Ducado de Württemberg',['Ducado de Württemberg (ocupação imperial)'])
BDX='Baden-Durlach (dado a Baden-Baden pelo imperador)'; BDL,BBA='Margraviato de Baden-Durlach','Margraviato de Baden-Baden'
corta('1618-1633',quem(BDX),None,BDL,[BDX]); corta('1618-1621 1632-1633',quem(BBA),None,BDL,[BBA])
PHB=NE['DEU'].intersection(bola(8.45,49.23,.07)); corta('1634','DEU',PHB,'Philippsburg (ocupação francesa)')
ALF='Alsácia (ocupação francesa)'; ALN='Alsácia (bispado de Estrasburgo, Décapole e senhorios do Sacro Império)'; ALS=d3(ALF,1635,'FRA').union(d3('Benfeld (guarnição sueca)',1635,'FRA'))
ALH=lado(ALS,[(6.86,47.64,'a'),(7.24,47.62,'a'),(7.1,47.81,'a'),(7.35,47.86,'a'),(7.21,47.91,'a'),(7.31,47.49,'a'),(7.55,47.6,'a'),(7.0,47.6,'a'),(7.3,47.75,'a'),(7.53,47.85,'a'),(7.3,47.96,'c'),(7.36,48.08,'c'),(7.45,48.26,'c'),(7.13,48.04,'c'),(7.32,48.19,'c'),(7.5,48.03,'c'),(7.26,48.14,'c'),(7.59,48.37,'c'),(7.48,48.46,'c'),(7.79,48.82,'c'),(7.36,48.74,'c'),(7.95,49.04,'c'),(7.5,48.83,'c'),(7.6,48.3,'c')],'a')
corta('1618-1631','FRA',None,ALN,[ALF,'Benfeld (guarnição sueca)']); corta('1618-1631','FRA',ALH.buffer(.003),AH,[ALN]); corta('1632-1633','FRA',None,'Alsácia (ocupação sueca)',[ALF])
# --- Hesse, Turíngia e Baixa Saxônia
HKA='Landgraviato de Hesse-Kassel'; HDA='Landgraviato de Hesse-Darmstadt'
MBG=lado(d3(HKA,1650,'DEU').intersection(box(8.4,50.6,9.4,51.2)),[(8.77,50.81,'m'),(8.92,50.82,'m'),(8.8,51.06,'m'),(8.92,50.87,'m'),(8.87,50.97,'m'),(8.72,50.93,'m'),(9.24,50.92,'k'),(9.19,50.91,'k'),(9.41,51.03,'k'),(9.07,51.12,'k'),(9.27,51.13,'k')],'m'); corta('1618-1622','DEU',MBG.buffer(.003),HKA,[HDA])
SCE='Ducado de Saxe-Coburgo-Eisenach'; EIS=d3('Ducado de Saxe-Eisenach',1640,'DEU'); corta('1618-1632','DEU',None,'Ducado de Saxe-Coburgo',[SCE]); corta('1618-1632','DEU',EIS.buffer(.003),'Ducado de Saxe-Eisenach',['Ducado de Saxe-Coburgo'])
BWO='Principado de Brunsvique-Wolfenbüttel'; corta('1618-1634','DEU',None,BWO,['Principado de Calenberg (Hanôver)'])   # a linha de Wolfenbüttel tinha Calenberg e Göttingen até 1634; partilha em dezembro de 1635
corta('1618-1626','DEU',NE['DEU'].intersection(bola(10.54,52.16,.05)),BWO,['Wolfenbüttel (guarnição imperial)'])
HBS='Principado-Bispado de Halberstadt'; corta('1625-1630','DEU',None,HBS+' (ocupação imperial)',[HBS]); corta('1631-1634','DEU',None,HBS+' (ocupação sueca)',[HBS])
MGA='Arcebispado de Magdeburgo (administrador saxão)'; MGB='Arcebispado de Magdeburgo'; MGC=NE['DEU'].intersection(bola(11.63,52.13,.07)); MGI,MGS_=MGB+' (ocupação imperial)',MGB+' (ocupação sueca)'
corta('1618-1624','DEU',None,MGB,[MGA]); corta('1625-1630','DEU',None,MGI,[MGA]); corta('1625-1630','DEU',MGC,MGB,[MGI]); corta('1631-1634','DEU',None,MGS_,[MGA]); corta('1631','DEU',MGC,MGI,[MGS_])
MIS='Minden (ocupação sueca)'; corta('1618-1624','DEU',None,'Principado-Bispado de Minden',[MIS]); corta('1625-1633','DEU',None,'Minden (ocupação imperial)',[MIS])
corta('1618-1632','DEU',None,'Principado-Bispado de Osnabrück',['Osnabrück (ocupação sueca)'])
BRE='Príncipe-Arcebispado de Bremen e Príncipe-Bispado de Verden'; corta('1627-1631','DEU',None,'Bremen e Verden (ocupação imperial)',[BRE])
MES,MEG='Ducado de Mecklemburgo-Schwerin','Ducado de Mecklemburgo-Güstrow'; MEC='Ducado de Mecklemburgo'; WIS='Wismar (ocupação sueca)'
corta('1618-1620','DEU',None,MEC,[MES,MEG,WIS]); corta('1621-1626','DEU',None,MES,[WIS]); corta('1627','DEU',None,MEC+' (ocupação imperial)',[MES,MEG,WIS]); corta('1628-1630','DEU',None,MEC+' (Wallenstein)',[MES,MEG,WIS]); corta('1631','DEU',None,'Wismar (guarnição imperial)',[WIS])
# --- Pomerânia: Stettin e Wolgast até 1625; ocupação imperial em novembro de 1627; suecos desde julho de 1630
POM='Pomerânia (ocupação sueca)'; DPO='Ducado da Pomerânia'; POI=DPO+' (ocupação imperial)'; POA=d3(POM,1635,'DEU','POL')
WOL=lado(POA,[(13.09,54.31,'w'),(13.38,54.09,'w'),(13.77,54.05,'w'),(13.69,53.86,'w'),(13.03,53.91,'w'),(12.73,54.37,'w'),(13.43,54.42,'w'),(13.92,53.87,'w'),(14.05,53.74,'w'),(14.0,53.51,'w'),(14.2,53.92,'w'),(13.27,53.98,'w'),(14.39,53.25,'s'),(14.24,53.3,'s'),(14.55,53.43,'s'),(14.62,53.84,'s'),(14.6,53.55,'s'),(15.05,53.34,'s'),(14.49,53.25,'s'),(14.35,53.45,'s')],'w'); km('Wolgast',WOL)
corta('1618-1624','DEU POL',None,DPO+'-Stettin',[POM]); corta('1618-1624','DEU POL',WOL.buffer(.003),DPO+'-Wolgast',[DPO+'-Stettin']); corta('1625-1626','DEU POL',None,DPO,[POM]); corta('1627-1629','DEU POL',None,POI,[POM])
corta('1628-1629','DEU',NE['DEU'].intersection(bola(13.09,54.31,.1)),'Stralsund (guarnição sueca)',[POI]); corta('1630','DEU POL',unary_union([bola(15.58,54.18,.15),bola(13.38,54.09,.1),bola(13.03,53.91,.12)]),POI,[POM])   # Kołobrzeg, Greifswald e Demmin
# --- Dinamarca: Holstein, Schleswig e Jutlândia ocupados pelos imperiais do outono de 1627 à paz de Lübeck (maio de 1629)
JUI='Jutlândia e Holstein (ocupação imperial)'; GOT='Ducado de Holstein-Gottorp'; SLD='Ducado de Schleswig (Dinamarca)'; HOD='Ducado de Holstein (Dinamarca)'; HSC='Condado de Holstein-Schaumburg'
JUT=lado(NE['DNK'].intersection(box(7.9,54.6,11.6,57.9)),[(9.92,57.05,'s'),(10.2,56.16,'s'),(9.4,56.45,'s'),(8.76,55.33,'s'),(9.47,55.49,'s'),(10.04,56.46,'s'),(9.85,55.86,'s'),(8.24,56.09,'s'),(8.69,56.96,'s'),(9.98,57.46,'s'),(8.45,55.47,'s'),(10.58,57.72,'s'),(9.54,55.71,'s'),(8.62,56.36,'s'),(10.88,56.41,'s'),(9.42,55.05,'s'),(9.49,55.25,'s'),(8.86,54.94,'s'),(9.42,54.95,'s'),(9.67,55.0,'s'),(10.53,57.35,'s'),(10.39,55.4,'d'),(9.72,55.51,'d'),(10.6,55.85,'d'),(9.8,54.91,'d'),(9.95,54.9,'d'),(10.09,55.57,'d'),(9.9,55.27,'d'),(10.24,55.1,'d'),(11.0,57.28,'d'),(11.09,55.68,'d'),(9.85,55.0,'d'),(11.5,56.7,'d')],'s')
corta('1627-1628','DNK',JUT.buffer(.004),JUI,[DNO,SLD,GOT,HOD]); corta('1627-1628','DEU',None,JUI,[GOT,HOD,SLD]); corta('1627-1628','DEU',NE['DEU'].intersection(box(9.55,53.55,10.05,53.85)),JUI,[HSC]); corta('1627-1628','DEU',NE['DEU'].intersection(bola(9.43,53.79,.08)),DNO,[JUI])   # Glückstadt resistiu
# --- Países Baixos: tréguas até 1621; Breda espanhola de 1625 a 1637; 's-Hertogenbosch (1629), Maastricht, Venlo, Roermond, Limburgo e Overmaas holandeses desde 1632 (Limburgo até 1635)
corta('1618-1624','NLD BEL',NE['NLD'].intersection(bola(4.78,51.58,.14)),NLS,[PBE]); corta('1618-1631','NLD DEU',NE['NLD'].intersection(unary_union([bola(6.17,51.37,.11),bola(5.99,51.19,.11)])),PBE,[NLS])
MEI=lado(d3(NLS,1635,'NLD').intersection(box(4.6,51.2,6.1,51.9)),[(5.3,51.69,'b'),(5.48,51.44,'b'),(5.66,51.48,'b'),(5.09,51.56,'b'),(5.53,51.77,'b'),(5.33,51.59,'b'),(5.31,51.5,'b'),(5.55,51.62,'b'),(5.57,51.27,'b'),(5.39,51.36,'b'),(5.14,51.76,'b'),(5.18,51.42,'b'),(5.8,51.42,'b'),(5.14,51.73,'n'),(4.86,51.7,'n'),(4.78,51.58,'n'),(5.07,51.68,'n'),(5.25,51.81,'n'),(5.43,51.89,'n'),(5.74,51.76,'n'),(5.86,51.84,'n'),(4.95,51.52,'n'),(4.93,51.44,'n'),(4.76,51.78,'n'),(5.94,51.65,'n'),(5.64,51.8,'n')],'b'); km('Meierij',MEI); corta('1618-1628','NLD BEL',MEI.buffer(.003),PBE,[NLS])
corta('1618-1631','NLD BEL',unary_union([bola(5.69,50.85,.09)]),PBE,[NLS])
corta('1632-1634','NLD BEL',unary_union([box(5.72,50.74,6.13,50.98),lado(d3(PBE,1635,'BEL').intersection(box(5.55,50.45,6.2,50.85)),[(5.94,50.61,'l'),(5.86,50.63,'l'),(5.72,50.75,'l'),(6.03,50.63,'l'),(5.86,50.59,'x'),(6.03,50.43,'x'),(5.57,50.63,'x'),(5.98,50.52,'x')],'l')]),NLS,[PBE])
corta('1618-1625','NLD',NE['NLD'].intersection(bola(6.93,52.31,.12)),PBE,[NLS]); corta('1618-1626','NLD',NE['NLD'].intersection(unary_union([bola(6.62,52.04,.11),bola(6.57,52.0,.1)])),PBE,[NLS])   # Oldenzaal (agosto de 1626) e Grol (agosto de 1627)
corta('1618-1631','DEU',None,PBE,['Condado de Lingen (Casa de Orange)'])
WSE='Wesel (guarnição espanhola)'; BRP='Brandemburgo-Prússia'; corta('1618-1628','DEU',NE['DEU'].intersection(bola(6.62,51.66,.08)),WSE,[BRP,'Praças do Baixo Reno (guarnição holandesa)']); corta('1618-1621','DEU',NE['DEU'].intersection(bola(6.36,50.92,.07)),'Jülich (guarnição holandesa)')
# (Emmerich e Rees, e Wesel desde 1629, já vêm da divisão de 1635)
# --- Lorena, Sedan e as revoltas huguenotes
LOF='Ducado da Lorena (ocupação francesa)'; LOR='Ducado da Lorena'; corta('1618-1633','FRA DEU',None,LOR,[LOF]); corta('1633','FRA',NE['FRA'].intersection(unary_union([bola(6.18,48.69,.13),bola(6.61,48.79,.08),bola(5.19,49.49,.08),bola(5.07,49.1,.08)])),LOF,[LOR])   # Nancy, Marsal, Stenay e Clermont
HUG='Praças huguenotes em revolta'; pr=lambda *q:NE['FRA'].intersection(unary_union([bola(x,y,.13) for x,y in q])); ROC,MTB,CAS_,NIM,MIL,PRV,MPL,UZE,ALE=(-1.12,46.17),(1.35,44.02),(2.24,43.6),(4.36,43.84),(3.08,44.1),(4.6,44.73),(3.88,43.61),(4.42,44.01),(4.08,44.13)
corta('1621','FRA',pr(ROC,MTB,CAS_,NIM,MIL,PRV,MPL,UZE,ALE),HUG,[RFE]); corta('1625','FRA',pr(ROC,MTB,CAS_,MIL,NIM),HUG,[RFE]); corta('1627','FRA',pr(ROC,NIM,UZE,MIL,ALE),HUG,[RFE]); corta('1628','FRA',pr(MTB,CAS_,NIM,MIL,PRV,UZE,ALE),HUG,[RFE])
# --- Itália: Pinerolo (1631) e Casale (1629) francesas; Monferrato de Mântua até 1628; Urbino até 1631; Valtelina
CAS='Casale (guarnição francesa)'; DMA='Ducado de Mântua'; corta('1618-1629','ITA',None,DSA,[RFE]); corta('1618-1628','ITA',None,DMA,[CAS])
MOF=lado(d3(DSA,1635,'ITA').intersection(box(7.5,44.2,8.75,45.6)),[(8.3,45.2,'m'),(8.03,44.7,'m'),(8.12,45.28,'m'),(8.06,44.83,'m'),(8.1,44.63,'m'),(8.2,45.2,'m'),(7.99,44.62,'m'),(7.68,45.07,'s'),(7.82,45.01,'s'),(8.2,44.9,'s'),(7.55,44.39,'s'),(7.82,44.39,'s'),(8.42,45.32,'s'),(8.17,45.36,'s'),(7.89,45.19,'s'),(7.86,44.65,'s'),(7.85,44.7,'s'),(8.03,44.39,'s'),(7.72,44.55,'s'),(8.05,44.98,'s'),(8.4,45.35,'s'),(7.92,44.78,'s')],'m'); km('Monferrato saboiano',MOF); corta('1618-1627','ITA',MOF.buffer(.003),DMA,[DSA])
corta('1630','ITA',box(10.4,44.8,11.5,45.5),'Mântua (ocupação imperial)',[DMA]); corta('1630','FRA',NE['FRA'].intersection(box(5.4,45.05,7.3,46.5)),'Saboia (ocupação francesa)',[DSA])
corta('1630','ITA',NE['ITA'].intersection(unary_union([bola(7.05,45.14,.1),bola(7.49,44.65,.12)])),'Saboia (ocupação francesa)',[DSA])   # Susa e Saluzzo
URB=lado(NE['ITA'].intersection(box(12.0,43.2,13.35,44.05)).difference(d3('Grão-Ducado da Toscana',1635,'ITA')),[(12.64,43.73,'u'),(12.91,43.91,'u'),(13.22,43.72,'u'),(12.58,43.35,'u'),(12.81,43.69,'u'),(12.65,43.55,'u'),(12.52,43.67,'u'),(12.34,43.9,'u'),(12.26,43.8,'u'),(12.84,43.56,'u'),(13.1,43.67,'u'),(12.98,43.68,'u'),(12.4,43.75,'u'),(12.55,43.85,'u'),(12.57,44.06,'p'),(13.02,43.84,'p'),(13.5,43.6,'p'),(13.24,43.52,'p'),(12.9,43.34,'p'),(12.24,43.46,'p'),(12.39,43.11,'p'),(12.34,43.31,'p'),(12.86,43.43,'p'),(12.77,43.23,'p'),(12.62,43.07,'p'),(12.45,43.94,'x'),(12.25,44.05,'p'),(13.25,43.38,'p'),(12.74,43.97,'p'),(13.06,43.5,'p')],'u'); km('Urbino',URB); corta('1618-1630','ITA',URB.buffer(.003),'Ducado de Urbino',['Estados Papais'])
VAF='Valtelina (ocupação francesa)'; corta('1618-1619','ITA',None,'República das Três Ligas (Grisões)',[VAF]); corta('1620-1622','ITA',None,'Valtelina (ocupação espanhola)',[VAF]); corta('1623','ITA',None,'Valtelina (guarnições papais)',[VAF]); corta('1626','ITA',None,'Valtelina (guarnições papais)',[VAF]); corta('1627-1634','ITA',None,'Valtelina (governo católico próprio)',[VAF])
# --- Livônia: polonesa até as campanhas de 1621 e 1625 ('liv' e 'prus', zonas47.py)
# --- Oriente Médio
corta(T,'ARM',None,PER,['Erivã (ocupação otomana)']); corta('1618-1623','IRQ',None,IO,[PER])
HOZ=NE['IRN'].buffer(.02).intersection(unary_union([bola(56.46,27.07,.12),bola(56.37,26.86,.1)])); corta('1618-1621','IRN',HOZ,'Ormuz (Portugal)')
OMN_='Mascate e Omã'; corta('1618-1623','OMN',None,'Omã (nabânidas; costa portuguesa)',[OMN_])
YEN=lado(unary_union([d3('Imamato do Iêmen',1635,'YEM'),d3(IO,1635,'YEM')]),[(43.76,16.94,'q'),(43.96,16.2,'q'),(43.7,16.16,'q'),(43.27,16.4,'q'),(43.98,16.35,'q'),(43.5,15.85,'q'),(44.2,15.35,'o'),(43.6,15.7,'o'),(43.95,15.66,'o'),(44.4,14.55,'o'),(44.02,13.58,'o'),(44.18,13.97,'o'),(43.32,14.2,'o'),(43.25,13.32,'o'),(42.95,14.8,'o'),(43.25,15.7,'o'),(45.03,12.8,'o'),(43.6,15.2,'o'),(42.7,15.7,'o'),(44.88,13.05,'o'),(45.3,15.4,'o')],'o',100); corta('1618-1628','YEM',YEN.buffer(.004),IO,['Imamato do Iêmen'])
corta('1618-1629',quem('Canato Calmuco (sob suserania russa)'),None,'Grande Horda Nogai',['Canato Calmuco (sob suserania russa)'])
corta('1618-1633',quem('Canato Zungar'),None,'Oirates (dörbetes, torgutes, khoshut e zungares)',['Canato Zungar'])
# --- Tibete ocidental: Guge até a conquista de Ladakh (1630)
LDK='Reino de Ladakh (dinastia Namgyal)'; corta('1618-1629','CHN IND',lado(d3(LDK,1635,'CHN','IND').intersection(box(78.2,29.9,83.5,34.7)),[(79.8,31.48,'g'),(80.1,32.5,'g'),(81.17,30.29,'g'),(81.3,31.07,'g'),(79.0,31.9,'g'),(79.7,33.4,'g'),(80.7,31.2,'g'),(78.6,33.8,'l'),(78.4,33.0,'l'),(78.3,32.5,'l'),(79.2,34.5,'l')],'g').buffer(.004),'Reino de Guge',[LDK])
# --- China e Manchúria: Fushun (1618), Kaiyuan e Tieling (1619), Shenyang e Liaoyang (1621), Guangning (1622), Lüshun (1633)
JP,MING='Jin Posterior','Dinastia Ming'; MGO='Yuan do Norte (mongóis do sul)'; AMU='Povos do Amur (daures, solons e jurchéns do leste)'
JPA=d3(JP,1635,'CHN','RUS','MNG'); MAP=[(125.0,41.72,'j'),(125.94,41.73,'j'),(126.2,41.13,'j'),(126.55,43.84,'j'),(126.75,42.97,'j'),(128.23,43.37,'j'),(130.36,42.86,'j'),(129.5,44.34,'j'),(129.5,42.9,'j'),(125.68,42.53,'j'),(126.92,41.81,'j'),(128.2,42.0,'j'),(126.4,42.1,'j'),(124.4,43.17,'y'),(125.13,42.9,'y'),(124.35,43.5,'y'),(125.3,43.88,'j'),(125.35,41.27,'j'),(123.95,41.88,'f'),(124.1,41.6,'f'),(123.84,42.29,'k'),(124.04,42.54,'k'),(123.35,42.5,'m'),
 (123.43,41.8,'s'),(123.17,41.27,'s'),(122.98,41.11,'s'),(122.75,40.85,'s'),(124.38,40.13,'s'),(123.28,40.29,'s'),(122.38,40.41,'s'),(122.0,39.62,'s'),(123.0,40.0,'s'),(124.05,40.46,'s'),(123.75,41.3,'s'),(121.26,38.81,'l'),(121.62,38.95,'l'),(121.79,41.6,'g'),(122.05,41.2,'g'),(121.8,41.4,'g'),(122.4,41.4,'g'),(122.5,41.99,'m'),(121.7,42.02,'m'),
 (111.75,40.84,'m'),(109.84,40.66,'m'),(107.4,40.75,'m'),(109.8,39.8,'m'),(112.0,43.65,'m'),(116.05,43.93,'m'),(118.9,42.26,'m'),(122.24,43.65,'m'),(122.07,46.08,'m'),(116.5,42.2,'m'),(114.7,41.16,'m'),(120.45,41.8,'m'),(117.9,41.3,'m'),(121.3,44.9,'m'),(123.3,44.6,'m'),(119.4,44.0,'m'),(117.6,45.5,'m'),(105.7,38.8,'m'),(101.07,41.95,'m'),(119.65,41.4,'m'),(119.0,46.2,'m'),(107.0,39.7,'m'),(120.5,46.0,'m'),(118.7,48.3,'m'),
 (126.6,45.8,'a'),(126.97,46.65,'a'),(129.55,46.32,'a'),(130.35,46.8,'a'),(131.87,45.54,'a'),(132.98,45.76,'a'),(127.5,50.25,'a'),(123.95,47.35,'a'),(125.22,49.18,'a'),(135.07,48.48,'a'),(131.89,43.12,'a'),(131.95,43.8,'a'),(140.7,53.15,'a'),(136.9,50.55,'a'),(128.5,52.0,'a'),(124.1,52.0,'a'),(124.7,50.4,'a'),(127.0,44.9,'a'),(132.5,47.65,'a'),(120.0,49.2,'a'),(121.5,50.8,'a'),(134.7,45.1,'a'),(133.1,43.3,'a'),(119.0,52.5,'a'),(130.9,45.3,'a'),(124.87,45.15,'a')]
MJ={f:lado(JPA,MAP,f,100).buffer(.004) for f in 'jyfksglma'}
for f in MJ: km('Manchúria '+f,MJ[f])
corta(T,'CHN RUS MNG',MJ['m'],MGO,[JP]); corta(T,'CHN RUS MNG',MJ['a'],AMU,[JP]); corta('1618','CHN',unary_union([MJ['k'],MJ['s'],MJ['g'],MJ['l']]),MING,[JP]); corta('1618','CHN',MJ['y'],'Yehe (jurchéns)',[JP]); corta('1619-1620','CHN',unary_union([MJ['s'],MJ['g'],MJ['l']]),MING,[JP]); corta('1621','CHN',unary_union([MJ['g'],MJ['l']]),MING,[JP]); corta('1622-1632','CHN',MJ['l'],MING,[JP])
# --- Taiwan: os holandeses em 1624, os espanhóis em maio de 1626
TWI='Povos indígenas de Taiwan'; corta('1618-1625','TWN',None,TWI,['Formosa Espanhola']); corta('1618-1623','TWN',None,TWI,['Formosa Holandesa'])
corta(T,'HKG',None,'Dinastia Ming')   # Guangdong só cai para os Qing em 1647
_KM=NE['TWN'].intersection(unary_union([box(118,24.2,118.7,24.7),box(119.7,25.8,120.7,26.5)])); _PG=NE['TWN'].intersection(box(119.2,23.1,119.8,23.9))   # Kinmen, Matsu e Penghu: Ming; a Holanda ocupou Penghu de 1622 a agosto de 1624
corta('1618-1634','TWN',_KM,MING); corta('1618-1621','TWN',_PG,MING); corta('1624-1634','TWN',_PG,MING); corta('1622-1623','TWN',_PG,'Formosa Holandesa')
# --- Américas
corta('1629-1631',quem('Nova França (Canadá)'),None,'Nova França (ocupação inglesa)',['Nova França (Canadá)']); corta('1629-1631',quem('Acádia (França)'),None,'Acádia (disputada; colônia escocesa de Port-Royal)',['Acádia (França)'])
WIE='Índias Ocidentais Inglesas'; corta('1618-1626','BRB',None,NADA); corta('1618-1631','ATG MSR',None,NADA); corta('1618-1627','KNA',None,NADA); corta(T,'FRA',None,NADA,['Guadalupe','Martinica'])
corta('1618-1633','CUW ABW NLD',None,'Curaçao, Aruba e Bonaire (Espanha)',['Curaçao (Holanda)'])
TBH='Tobago (Holanda)'; corta('1618-1627 1630-1632','TTO',None,'Tobago (caribes)',[TBH])
corta('1618-1629','COL',None,'Vice-Reino do Peru (Espanha)',['Ilha Providência (Inglaterra)'])
corta('1618-1626',quem('Essequibo e Berbice (Holanda)'),None,'Essequibo (Holanda)',['Essequibo e Berbice (Holanda)'])
corta('1618-1620','BRA',None,'Estado do Brasil (Portugal)',['Estado do Maranhão (Portugal)'])
corta('1624','BRA',NE['BRA'].intersection(unary_union([bola(-38.47,-12.93,.17)])),'Bahia (ocupação holandesa)',['Estado do Brasil (Portugal)'])
TRP='Reino de Tripura'; corta('1618-1625','IND',None,MOG,[TRP])   # dinastia Manikya; ocupação mogol de 1618 a 1625; tutela britânica desde 1761 (Wikipedia: Kingdom of Tripura, Kalyan Manikya)
exec(open('africa47.py').read())
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0] in '?*': print('SEM NOME',y,a,n)
