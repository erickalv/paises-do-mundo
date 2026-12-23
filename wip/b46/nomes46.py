# Correções dos nomes por peça, 1635-1649. A divisão parte da de 1650 já corrigida (bloco 1650-1659) e muda só o que era diferente.
# Datas em 31/dez; artigos citados em docs/decisoes/2026-12-23-bloco-1635-1649.md.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Brandemburgo-Prússia'
T='1635-1649'; COI='Índia (Companhia Inglesa das Índias Orientais)'; NADA=None   # NADA: fica o mapa do app
def cl(n,y):
    '''forma da Cliopatria no ano dado'''
    l=[r[3] for r in CL if r[0]==n and r[1]<=y<=r[2]]; assert l,(n,y); return unary_union(l)
def dif(a,b,r=.004): return limpo(a.difference(b.buffer(r)),.006)
def lado(dom,pts,f,mk=20):
    '''a parte de dom mais perto das cidades da facção f (linha solta)'''
    return zona(pol(dom),[(b,a,x) for a,b,x in pts],P=.01,minkm2=mk)[f].buffer(.002)
def d3(nome,ano,*paises):
    '''o que era de `nome` na divisão já corrigida de 1650-1659 (ou de um bloco seguinte)'''
    return unary_union([g.buffer(1e-4) for a in paises for n,g,_ in (D45 if ano<1660 else D44 if ano<1683 else D43 if ano<1700 else D42 if ano<1715 else D41)[ano][a] if n==nome])
def quem(n,ano=1650): return ' '.join(a for a in D45[ano] if any(x==n for x,_,_ in D45[ano][a]))   # países em que o nome aparece
bola=lambda x,y,r:Point(x,y).buffer(r)
def km(n,g): print(n,'km²',round(km2(g))); return g
d45(T,' '.join(D45[1650]))
RFE='Reino da França'; ESPA='Espanha'; RDN='República das Duas Nações'; DSA='Ducado de Saboia'; VEN='República de Veneza'; CZA='Czarado da Rússia'; NLS='República das Sete Províncias Unidas'; PIN='Povos indígenas do interior da América do Norte'; SUE='Suécia'; DNO='Dinamarca-Noruega'
MOG='Império Mogol'; RAJ0='Reinos rajputes (vassalos do Império Mogol)'; RAJ='Reinos rajputes (tributários dos maratas)'; BG0='Nababado de Bengala'; PER='Pérsia'
# --- Inglaterra, Escócia e Irlanda: monarquia até janeiro de 1649; as áreas dos realistas e dos confederados saem das cidades (zonas46.py)
CWE='Commonwealth da Inglaterra'; ESCO,IRLA,INGL='Reino da Escócia','Reino da Irlanda','Reino da Inglaterra'; IRO='Irlanda (ocupação inglesa)'
corta('1635-1648',quem(CWE),None,INGL,[CWE]); corta('1635-1649','GBR IRL',None,IRLA,[IRO])
# --- Dinamarca e Suécia: Jämtland, Härjedalen, Halland, Gotland e Ösel dinamarquesas até a paz de Brömsebro (agosto de 1645)
DN0=ohm('Denmark–Norway',1640,'SWE'); corta('1635-1644','SWE',km('Suécia dinamarquesa',DN0).buffer(.003),DNO,[SUE]); corta('1635-1644','EST',NE['EST'].intersection(box(21.7,57.85,23.45,58.72)).difference(bola(22.75,58.92,.2)),DNO,[SUE])
# --- Sacro Império antes da paz da Vestfália (outubro de 1648)
BRV='Bremen-Verden (Suécia)'; corta('1635-1644','DEU',None,'Príncipe-Arcebispado de Bremen e Príncipe-Bispado de Verden',[BRV]); corta('1645-1647','DEU',None,'Bremen-Verden (ocupação sueca)',[BRV])
POM='Pomerânia (ocupação sueca)'; POS='Pomerânia Sueca'; corta('1635-1647','DEU POL',None,POM,[POS])
PMO=d3(PRU,1650,'POL').intersection(box(14.2,53.0,18.2,55.0)); PMO=lado(PMO,[(15.58,54.18,'p'),(16.18,54.19,'p'),(17.03,54.46,'p'),(15.99,54.0,'p'),(16.7,53.71,'p'),(15.05,53.34,'p'),(15.2,53.92,'p'),(15.6,53.8,'p'),(16.68,54.36,'p'),(15.62,53.64,'p'),(14.89,53.15,'p'),(15.2,53.48,'p'),(16.99,54.17,'p'),(17.2,54.55,'p'),(15.24,52.73,'b'),(14.87,52.92,'b'),(15.42,53.17,'b'),(15.81,53.53,'b'),(15.53,52.88,'b'),(14.43,52.96,'b'),(16.2,53.4,'b')],'p')
corta('1635-1647','POL',km('Pomerânia Oriental',PMO),POM,[PRU])
corta('1648-1649','POL',PMO,'Pomerânia Oriental (ocupação sueca)',[PRU])   # guarnições suecas até o tratado de Stettin (1653)
LAUB=lado(d3(RDN,1650,'POL').intersection(box(17.0,53.9,18.3,54.9)),[(17.75,54.54,'l'),(17.49,54.17,'l'),(17.75,54.7,'l'),(17.9,54.62,'l'),(18.05,54.4,'p'),(18.2,54.6,'p'),(17.97,54.12,'p'),(17.55,53.98,'p'),(18.4,54.72,'p'),(17.35,53.85,'p')],'l'); corta('1635-1636','POL',km('Lauenburg e Bütow',LAUB),POM,[RDN])   # feudo polonês dos duques da Pomerânia até a morte de Bogislau XIV (março de 1637)
WIS='Wismar (Suécia)'; corta('1635-1647','DEU',None,'Wismar (ocupação sueca)',[WIS])
HAL=h(*[i for i,r in HRE.items() if r['n']=='Principality of Halberstadt'][:1]) if any(r['n']=='Principality of Halberstadt' for r in HRE.values()) else None
MIN=h(*[i for i,r in HRE.items() if r['n']=='Principality of Minden'][:1]) if any(r['n']=='Principality of Minden' for r in HRE.values()) else None
print('Halberstadt e Minden no OHM:',HAL is not None,MIN is not None)
if HAL is None: HAL=lado(d3(PRU,1650,'DEU').intersection(box(10.4,51.55,11.8,52.25)),[(11.06,51.9,'h'),(10.95,52.02,'h'),(11.47,51.76,'h'),(11.15,51.79,'h')],'h')
if MIN is None: MIN=lado(d3(PRU,1650,'DEU').intersection(box(8.3,52.15,9.2,52.6)),[(8.92,52.29,'m'),(8.62,52.38,'m'),(8.73,52.2,'m')],'m')
corta('1635-1647','DEU',km('Halberstadt',HAL).buffer(.003),'Principado-Bispado de Halberstadt',[PRU]); corta(T,'DEU',km('Minden',MIN).buffer(.003),'Minden (ocupação sueca)',[PRU])
# Palatinado: a margem direita do Reno com a Baviera (1635-1648), a esquerda com guarnições espanholas até a campanha francesa de setembro de 1644
EPA='Eleitorado do Palatinado'; PBV='Palatinado Renano (ocupação bávara)'; PES='Palatinado Renano (ocupação espanhola)'; RFR='Médio Reno (guarnições francesas)'
corta('1635-1648','DEU FRA',NE['DEU'].intersection(Polygon([(8.36,50.2),(8.36,49.95),(8.38,49.75),(8.36,49.63),(8.46,49.5),(8.47,49.33),(8.4,49.2),(8.3,48.95),(9.9,48.95),(9.9,50.2)])),PBV,[EPA]); corta('1635-1643','DEU FRA',None,PES,[EPA]); corta('1644-1648','DEU FRA',None,RFR,[EPA])
MNZ=NE['DEU'].intersection(unary_union([bola(8.22,49.96,.13)])); corta('1635','DEU',MNZ,'Mogúncia (ocupação sueca)'); corta(T.replace('1635','1644'),'DEU',MNZ,RFR,['Eleitorado de Mogúncia']); corta('1644-1649','DEU',NE['DEU'].intersection(unary_union([bola(8.43,49.32,.09),bola(8.36,49.63,.08),bola(8.12,49.2,.08)])),RFR)
PHB='Philippsburg (ocupação francesa)'; corta('1635-1643','DEU',None,'Principado-Bispado de Espira',[PHB])
corta('1635-1644','DEU',NE['DEU'].intersection(bola(6.64,49.75,.1)),'Tréveris (ocupação espanhola)')
corta('1635-1637','DEU',None,'Ducado de Württemberg (ocupação imperial)',['Ducado de Württemberg'])
corta('1635-1647','DEU',None,'Baden-Durlach (dado a Baden-Baden pelo imperador)',['Margraviato de Baden-Durlach'])
# Alsácia: os Habsburgo a perdem de fato para suecos (1632), franceses e Bernardo de Saxe-Weimar; cedida em 1648
ALS=pol(NE['FRA'].intersection(Polygon([(6.85,47.42),(7.65,47.42),(7.65,48.1),(8.3,48.95),(8.3,49.1),(7.3,49.05),(7.05,48.6),(7.05,48.25),(6.82,47.85)]))); km('Alsácia',ALS)
corta('1635-1647','FRA',ALS,'Alsácia (ocupação francesa)',[RFE]); 
BRS=NE['DEU'].intersection(bola(7.6,48.03,.08)); corta('1635-1637','DEU',None,AH,[RFE,'Breisach (França)']); corta('1638','DEU',BRS,'Breisach (Bernardo de Saxe-Weimar)'); corta('1639-1647','DEU',BRS,'Breisach (ocupação francesa)')
BRG=NE['DEU'].intersection(unary_union([bola(7.85,48.0,.12),bola(7.79,47.56,.09),bola(8.06,47.57,.07),bola(7.95,47.55,.06)])); FLO=NE['DEU'].intersection(unary_union([bola(7.79,47.56,.09),bola(8.06,47.57,.07),bola(7.95,47.55,.06)]))
corta('1638','DEU',BRG,'Brisgóvia (Bernardo de Saxe-Weimar)',[AH]); corta('1639-1643','DEU',BRG,'Brisgóvia (ocupação francesa)',[AH]); corta('1644-1649','DEU',FLO,'Brisgóvia (ocupação francesa)',[AH])
corta(T,'FRA',NE['FRA'].intersection(bola(7.59,48.37,.06)),'Benfeld (guarnição sueca)')
# Hesse: Marburgo com Hesse-Darmstadt até novembro de 1645
HKA='Landgraviato de Hesse-Kassel'; HDA='Landgraviato de Hesse-Darmstadt'
MBG=lado(d3(HKA,1650,'DEU').intersection(box(8.4,50.6,9.4,51.2)),[(8.77,50.81,'m'),(8.92,50.82,'m'),(8.8,51.06,'m'),(8.92,50.87,'m'),(8.87,50.97,'m'),(8.72,50.93,'m'),(9.24,50.92,'k'),(9.19,50.91,'k'),(9.41,51.03,'k'),(9.07,51.12,'k'),(9.27,51.13,'k')],'m'); corta('1635-1644','DEU',km('Marburgo',MBG),HDA,[HKA])
SCH=NE['DEU'].intersection(unary_union([bola(9.21,52.32,.13),bola(9.09,52.18,.13),bola(9.35,52.42,.1)])); NSC=[n for n in {x for x,_,_ in D45[1650]['DEU']} if n and 'Schaumb' in n]; print('Schaumburg:',NSC)
if NSC: corta('1635-1639','DEU',None,'Condado de Holstein-Schaumburg',NSC); corta('1640-1646','DEU',None,'Condado de Schaumburg (sucessão disputada)',NSC)
corta('1635-1639','DEU',NE['DEU'].intersection(box(9.55,53.55,10.05,53.85)),'Condado de Holstein-Schaumburg',['Ducado de Holstein (Dinamarca)','Ducado de Holstein-Gottorp'])   # Pinneberg
# Ducados saxões da casa Ernestina
SW,SA,SG='Ducado de Saxe-Weimar','Ducado de Saxe-Altemburgo','Ducado de Saxe-Gota'; COB=d3('Ducado de Saxe-Coburgo',1682,'DEU'); EIS=d3('Ducado de Saxe-Eisenach',1665,'DEU'); km('Coburgo',COB); km('Eisenach',EIS)
corta('1635-1639','DEU',None,SW,[SG]); corta('1635-1637','DEU',unary_union([COB,EIS]).buffer(.003),'Ducado de Saxe-Coburgo-Eisenach',[SA,SW]); corta('1640-1643','DEU',EIS.buffer(.003),'Ducado de Saxe-Eisenach',[SW,SG])
# Guarnições suecas
corta('1636-1649','DEU',None,'Erfurt (guarnição sueca)',['Cidade de Erfurt'])
corta('1642-1649','DEU',NE['DEU'].intersection(bola(12.38,51.34,.1)),'Leipzig (ocupação sueca)'); corta('1642-1649','POL',NE['POL'].intersection(bola(16.09,51.66,.12)),'Głogów (ocupação sueca)'); corta('1642-1649','CZE',NE['CZE'].intersection(bola(17.25,49.6,.14)),'Olomouc (ocupação sueca)')
corta('1648','CZE',NE['CZE'].intersection(bola(14.39,50.09,.05)),'Praga (margem esquerda, ocupação sueca)'); corta('1645-1646','CZE',NE['CZE'].intersection(bola(15.59,49.4,.1)),'Jihlava (ocupação sueca)'); corta('1647-1648','CZE',NE['CZE'].intersection(bola(12.37,50.08,.1)),'Cheb (ocupação sueca)')
corta('1635-1642','DEU',None,'Osnabrück (ocupação sueca)',['Principado-Bispado de Osnabrück'])
# Hildesheim: o Grande Bispado com os duques de Brunsvique desde 1523, devolvido em 1643; ao bispo ficavam só a cidade, Steuerwald, Marienburg e Peine
HIL=lado(d3('Principado-Bispado de Hildesheim',1650,'DEU'),[(9.95,52.15,'h'),(10.05,52.1,'h'),(9.9,52.2,'h'),(10.1,52.2,'h'),(10.23,52.32,'h'),(10.18,52.27,'h'),(9.75,52.12,'c'),(9.78,52.08,'c'),(9.72,52.2,'c'),(9.82,51.99,'w'),(9.95,51.95,'w'),(10.13,52.01,'w'),(10.55,51.95,'w'),(10.5,52.03,'w'),(10.35,52.05,'w'),(9.85,51.85,'w'),(10.3,52.13,'w'),(10.0,52.02,'w')],'h',5)
HIC=lado(d3('Principado-Bispado de Hildesheim',1650,'DEU'),[(9.95,52.15,'h'),(10.05,52.1,'h'),(9.9,52.2,'h'),(10.23,52.32,'h'),(9.75,52.12,'c'),(9.78,52.08,'c'),(9.72,52.2,'c'),(9.82,51.99,'w'),(9.95,51.95,'w'),(10.13,52.01,'w'),(10.55,51.95,'w')],'c',5)
HID=d3('Principado-Bispado de Hildesheim',1650,'DEU').buffer(.003); corta('1635-1642','DEU',HID.difference(HIL),'Principado de Brunsvique-Wolfenbüttel',['Principado-Bispado de Hildesheim']); corta('1635-1642','DEU',km('Hildesheim, parte de Calenberg',HIC),'Principado de Calenberg (Hanôver)',['Principado de Brunsvique-Wolfenbüttel'])
# guarnições: Wolfenbüttel imperial de 1627 a setembro de 1643; Wesel, Emmerich e Rees holandesas até 1672; Ehrenbreitstein francês até junho de 1637
corta('1635-1642','DEU',NE['DEU'].intersection(bola(10.54,52.16,.05)),'Wolfenbüttel (guarnição imperial)',['Principado de Brunsvique-Wolfenbüttel'])
corta('1635-1649','DEU',NE['DEU'].intersection(unary_union([bola(6.62,51.66,.08),bola(6.25,51.84,.08),bola(6.4,51.76,.06)])),'Praças do Baixo Reno (guarnição holandesa)',['Brandemburgo-Prússia','Ducado de Cleves'])
corta('1635-1636','DEU',NE['DEU'].intersection(bola(7.65,50.365,.045)),'Ehrenbreitstein (guarnição francesa)',['Eleitorado de Tréveris','Tréveris (ocupação espanhola)'])
VEC='Vechta (guarnição sueca)'; corta('1635-1646','DEU',None,'Principado-Bispado de Münster',[VEC])
# --- Países Baixos: Breda (outubro de 1637), Venlo e Roermond holandesas de 1632 a agosto de 1637, Sas van Gent (1644), Hulst (1645)
PBE='Países Baixos Espanhóis'; PBO='Países Baixos Espanhóis (ocupação francesa)'
corta('1635-1636','NLD BEL',NE['NLD'].intersection(bola(4.78,51.58,.14)),PBE,[NLS]); corta('1635-1636','NLD DEU',NE['NLD'].intersection(unary_union([bola(6.17,51.37,.1),bola(5.99,51.19,.1)])),NLS,[PBE])
corta('1635-1644','NLD',NE['NLD'].intersection(box(3.93,51.2,4.25,51.36)),PBE,[NLS]); corta('1635-1643','NLD',NE['NLD'].intersection(bola(3.8,51.23,.07)),PBE,[NLS])
# --- França: praças da fronteira com os Países Baixos espanhóis (o resto em 'belg', zonas46.py)
PFO='Praças da fronteira francesa (ocupação espanhola)'; corta(T,'FRA',None,RFE,[PFO])
corta('1636','FRA',NE['FRA'].intersection(bola(3.92,49.975,.07)),PFO,[RFE]); corta('1636-1637','FRA',NE['FRA'].intersection(bola(3.24,50.01,.07)),PFO,[RFE])   # La Capelle e Le Catelet
corta('1635-1642','FRA LUX',NE['FRA'].intersection(bola(6.17,49.37,.12)),PBE,[RFE])   # Thionville, até agosto de 1643
corta('1635-1636','FRA',NE['FRA'].intersection(bola(5.4,49.32,.08)),PBE,[RFE])   # Damvillers, até outubro de 1637
corta('1645-1646','BEL',NE['BEL'].intersection(bola(3.12,50.8,.06)),PBO,[PBE]); corta('1646-1647','BEL',NE['BEL'].intersection(bola(3.26,50.83,.09)),PBO,[PBE]); corta('1648','BEL',NE['BEL'].intersection(bola(2.88,50.85,.12)),PBO,[PBE]); corta('1646-1649','BEL',NE['BEL'].intersection(bola(2.66,51.07,.08)),PBO,[PBE])   # Menin, Courtrai, Ypres e Furnes
corta('1635-1641','FRA',NE['FRA'].intersection(unary_union([bola(4.94,49.7,.11),bola(4.95,49.61,.07)])),'Principado de Sedan',[RFE])   # anexado à França em setembro de 1642
# --- Rossilhão
RSO='Rossilhão (ocupação francesa)'; corta('1635-1641','FRA',None,ESPA,[RSO])
# --- Portugal: união com a Espanha até 1/12/1640; Ceuta ficou com a Espanha, Tânger e Mazagão com Portugal (Tânger em agosto de 1643)
UNI='Portugal (União Ibérica)'; corta('1635-1639','PRT ESP',None,UNI,['Reino de Portugal']); corta('1640-1642','MAR',None,'Tânger (Espanha)',['Tânger (Portugal)'])
CEU=NE['ESP'].intersection(box(-5.45,35.8,-5.2,35.95)); corta('1635-1639','ESP',CEU,'Ceuta (Portugal, União Ibérica)',[ESPA])
# --- Itália
CAS='Casale (guarnição francesa)'; VCE='Vercelli (ocupação espanhola)'; corta('1635-1637','ITA',None,DSA,[VCE])
ORB=d3('Principado de Piombino',1650,'ITA'); corta('1646-1649','ITA',None,'Piombino e Porto Longone (ocupação francesa)',['Principado de Piombino']); corta('1646-1649','ITA',NE['ITA'].intersection(bola(10.4,42.77,.06)),'Piombino e Porto Longone (ocupação francesa)',[ESPA])
CST=lado(NE['ITA'].intersection(Polygon([(11.4,42.2),(12.35,42.2),(12.35,42.75),(11.4,42.75)])),[(11.65,42.53,'c'),(11.75,42.47,'c'),(11.73,42.55,'c'),(11.61,42.35,'c'),(11.87,42.57,'c'),(11.93,42.55,'c'),(12.22,42.29,'r'),(12.24,42.33,'r'),(12.1,42.42,'p'),(11.75,42.25,'p'),(11.87,42.42,'p'),(11.96,42.35,'p'),(12.03,42.54,'p'),(12.1,42.64,'p'),(11.87,42.75,'p'),(12.3,42.4,'p'),(12.35,42.25,'p'),(12.1,42.25,'p'),(11.43,42.4,'t'),(11.52,42.64,'t'),(11.68,42.68,'t'),(11.46,42.47,'t')],'c')
CST=unary_union([CST,NE['ITA'].intersection(bola(12.23,42.31,.05))]); corta('1635-1640 1644-1648','ITA',km('Castro e Ronciglione',CST),'Ducado de Parma (Farnese)',['Estados Papais'])
corta('1647','ITA',NE['ITA'].intersection(unary_union([bola(14.27,40.86,.13),bola(14.77,40.69,.12),bola(14.63,40.75,.1)])),'Nápoles (República Napolitana)',[ESPA])
VAL=d3('República das Três Ligas (Grisões)',1650,'ITA'); corta('1635-1636','ITA',None,'Valtelina (ocupação francesa)',['República das Três Ligas (Grisões)'])
corta('1635-1643','DEU',NE['DEU'].intersection(bola(8.12,49.2,.075)),'Cidade Livre de Landau')   # cidade imperial da Décapole; guarnição francesa em 1644
# --- Rússia: Azov com os cossacos do Don (junho de 1637 a abril de 1642)
corta('1637-1641','RUS',NE['RUS'].intersection(bola(39.42,47.11,.3)),'Azov (cossacos do Don)')
corta('1635-1636 1642-1649','RUS',f41('Azov (fortaleza otomana)',1720),'Azov (fortaleza otomana)')
# --- Malaca portuguesa até 14 de janeiro de 1641
corta('1635-1640','MYS',None,'Malaca (Portugal)',['Malaca (Holanda)'])
# --- Oriente Médio: Erivã otomana em 31/12/1635; Bagdá safávida até dezembro de 1638; Iêmen: otomanos em Zabid e Moca até 1636
corta('1635','ARM',NE['ARM'].intersection(box(43.3,39.7,44.9,40.6)),'Erivã (ocupação otomana)',[PER])
SAF=lado(d3(IO,1650,'IRQ'),[(44.37,33.31,'s'),(44.43,32.48,'s'),(44.02,32.62,'s'),(44.33,32.0,'s'),(43.87,34.2,'s'),(45.82,32.51,'s'),(45.96,33.11,'s'),(44.93,31.99,'s'),(45.39,34.35,'s'),(45.43,35.56,'s'),(44.65,33.75,'s'),(43.13,36.34,'o'),(44.39,35.47,'o'),(44.01,36.19,'o'),(43.49,34.93,'o'),(42.0,34.4,'o'),(41.92,34.45,'o'),(43.3,33.43,'s'),(42.83,33.64,'o'),(42.25,32.04,'o'),(40.28,33.04,'o'),(43.7,30.8,'o'),(42.44,36.37,'o'),(47.78,30.51,'o'),(46.26,31.05,'o'),(47.15,31.84,'o'),(45.28,31.31,'o'),(44.95,34.89,'o')],'s',300)
corta('1635-1637','IRQ',km('Iraque safávida',SAF),PER,[IO])
YEM=lado(d3('Imamato do Iêmen',1650,'YEM'),[(43.32,14.2,'o'),(43.25,13.32,'o'),(43.31,14.75,'q'),(42.95,14.8,'o'),(44.2,15.35,'q'),(44.02,13.58,'q'),(43.76,16.94,'q'),(44.4,14.55,'q'),(45.03,12.8,'q'),(43.6,15.2,'q'),(43.95,14.9,'q'),(43.3,13.9,'o'),(43.6,13.6,'q'),(43.6,14.4,'q'),(43.25,15.7,'q'),(44.18,13.97,'q')],'o'); corta('1635','YEM',km('Tihama otomana',YEM),IO,['Imamato do Iêmen'])
MSC='Mascate e Omã'; PMU='Mascate e praças portuguesas de Omã'; corta(T,'OMN',NE['OMN'].intersection(bola(58.55,23.6,.15)),PMU,[MSC]); corta('1635-1642','OMN',NE['OMN'].intersection(unary_union([bola(56.73,24.35,.15),bola(58.92,23.25,.09)])),PMU,[MSC])   # Mascate e Matara; Soar e Curiate até 1643
# --- Índia: o que vem de linhas (as cidades em geraponto.py)
# --- Mongólia, Manchúria e China
JP,MING,XI,SHUN='Jin Posterior','Dinastia Ming','Grande Xi (Zhang Xianzhong)','Dinastia Shun (Li Zicheng)'; MGS='Ming do Sul (Yongli)'
CHI=lambda *n:adm('CHN',*n); import chinacid; CHC=lambda provs,nomes,dom=None:lado(CHI(*provs.split(' ')) if dom is None else dom,chinacid.pts(provs.split(' '),nomes),'m')   # a parte das cidades dadas
PROV=['Shaanxi','Shanxi','Hebei','Beijing','Tianjin','Shandong','Henan','Jiangsu','Shanghai','Anhui','Zhejiang','Jiangxi','Hubei','Hunan','Fujian','Guangdong','Guangxi','Guizhou','Yunnan','Hainan']
ZHILI=adm('CHN','Hebei').difference(box(113,41.0,120,43))
TIBK=unary_union([h for n,h,o in D[1649]['CHN'] if n=='Canato Khoshut (Tibete)']); SICX=dif(CHI('Sichuan','Chongqing'),TIBK); XIN=dif(CHI('Qinghai'),TIBK)   # Sichuan e Xining até a linha dos khoshut de 1650
YUNX=CHI('Yunnan'); LIAO=NE['CHN'].intersection(Polygon([(119.5,39.6),(119.8,40.15),(120.0,40.7),(120.5,41.0),(121.3,41.25),(121.5,41.0),(121.2,40.75),(121.0,40.3)]))
GANX=CHI('Gansu','Ningxia').intersection(Polygon([(97.9,40.0),(98.8,40.1),(100.2,39.6),(101.5,39.1),(103,39.2),(104.5,37.6),(106.0,39.4),(107.4,39.5),(107.8,37.6),(109,36.6),(109,33.6),(104,32.4),(102.7,34.5),(102.3,35.8),(101.5,37.0),(99.6,38.4),(98.2,39.2)])).union(XIN)
SHX=CHI('Shaanxi').difference(box(107,38.6,112,40)); CHINA=unary_union([CHI(*[p for p in PROV if p not in('Hebei','Shaanxi','Yunnan')]),ZHILI,SHX,YUNX,SICX,GANX]).buffer(.004)
DECH=['Império Qing',MGS,'Zhoushan (príncipe de Lu, Ming do Sul)','Reino de Tungning (Taiwan)']
corta('1635-1643','CHN',CHINA,MING,DECH); corta('1635-1641','CHN',LIAO.buffer(.004),MING,DECH); corta('1642-1643','CHN',LIAO.intersection(box(119,39,120.95,40.75)),MING,DECH)   # Jinzhou cai em abril de 1642, Ningyuan em 1644
corta('1635','CHN RUS MNG',None,JP,[QI])
HBN=CHC('Hubei','Xiangyang Shiyan Suizhou Fangxian Anlu Zhongxiang'); HNS=CHC('Henan','Nanyang Runan Xinyang'); HNW=CHC('Henan','Luoyang Sanmenxia Lushi Ruzhou'); SCS=CHC('Sichuan Chongqing','Chongqing Fuling Fengdu Shizhu Qianjiang Xiushan Nanchuan Wanzhou',SICX)
SHU43=unary_union([SHX,GANX,CHI('Henan'),HBN]).buffer(.004); corta('1643','CHN',SHU43,SHUN,[MING])
corta('1643','CHN',CHI('Hunan').buffer(.004),XI,[MING])   # Zhang Xianzhong em Changsha, do outono de 1643 ao começo de 1644
SIC=SICX.buffer(.004); SUL44=unary_union([CHI('Jiangsu','Shanghai','Anhui','Zhejiang','Jiangxi','Hunan','Fujian','Guangdong','Guangxi','Guizhou','Yunnan','Hainan'),dif(CHI('Hubei'),HBN),HNS,SCS]).buffer(.004)
HO=['Império Qing']+DECH[1:]
SHU44=unary_union([SHX,GANX,HNW,HBN]).buffer(.004)
corta('1644','CHN',CHINA,QI,HO); corta('1644','CHN',SIC,XI,[QI]); corta('1644','CHN',SUL44,'Ming do Sul (Hongguang)',[QI,XI]); corta('1644','CHN',SHU44,SHUN,[QI])
SUL45=unary_union([CHI('Hunan','Fujian','Guangdong','Guangxi','Guizhou','Yunnan','Hainan'),CHC('Jiangxi','Jian Ganzhou Dayu Ruijin Ningdu'),SCS]).buffer(.004)
corta('1645','CHN',CHINA,QI,HO); corta('1645-1646','CHN',SIC,XI,[QI]+DECH[1:]); corta('1645','CHN',SUL45,'Ming do Sul (Longwu)',[QI,XI]); corta('1645','CHN',CHC('Zhejiang','Shaoxing Ningbo Taizhou Wenzhou Lishui Jinhua').buffer(.004),'Ming do Sul (príncipe de Lu, em Shaoxing)',[QI])
SUL46=unary_union([CHI('Hunan','Guangdong','Guangxi','Guizhou','Yunnan','Hainan'),SCS]).buffer(.004)
corta('1646','CHN',CHINA.difference(SIC),QI,HO); corta('1646','CHN',SUL46,MGS,[QI,XI])
SICN=CHC('Sichuan Chongqing','Guangyuan Langzhong Bazhong Dazhou Mianyang Pingwu Chengkou Kaizhou',SICX); GXI=CHI('Guangxi'); QG=[QI]
SUL47=unary_union([dif(GXI,CHC('Guangxi','Wuzhou')),CHI('Guizhou','Yunnan'),dif(SICX,SICN)]).buffer(.004); corta('1647','CHN',CHINA,QI,HO); corta('1647','CHN',SUL47,MGS,QG)
SUL48=unary_union([CHI('Guangdong','Guangxi','Guizhou','Yunnan','Hainan','Hunan'),CHI('Jiangxi'),dif(SICX,SICN)]).buffer(.004); corta('1648','CHN',CHINA,QI,HO); corta('1648','CHN',SUL48,MGS,QG)
corta('1648','CHN',CHC('Shanxi','Datong Hunyuan Yanggao Zuoyun'),'Datong (Jiang Xiang, revolta contra os Qing)',QG)
SUL49=unary_union([CHI('Guangdong','Guangxi','Guizhou','Yunnan','Hainan'),dif(SICX,SICN),CHC('Hunan','Zhijiang Jingzhou-HN Wugang Yuanling')]).buffer(.004); corta('1649','CHN',CHINA,QI,HO); corta('1649','CHN',SUL49,MGS,QG)
ZHO=NE['CHN'].intersection(box(121.7,29.75,122.95,30.9)); corta('1645-1649','CHN',ZHO,'Zhoushan (príncipe de Lu, Ming do Sul)'); corta('1647-1649','CHN',NE['CHN'].intersection(bola(118.1,24.47,.14)),'Reino de Tungning (Taiwan)')
# Tibete: Tsangpa até 1642, o rei de Beri no Kham até 1640, mongóis em Kokonor (Güshi Khan desde 1637)
KHO='Canato Khoshut (Tibete)'; TIBP=[(float(q[1]),float(q[2]),q[3]) for q in (l.split() for l in '''Dege 98.58 31.81 k;Garze 99.99 31.62 k;Qamdo 97.17 31.14 k;Batang 99.11 30.0 k;Litang 100.27 30.0 k;Baiyu 98.82 31.21 k;Markam 98.59 29.68 k;Zogang 97.84 29.67 k;Yushu 97.01 33.0 k;Nangqen 96.48 32.2 k;Luhuo 100.68 31.39 k;Dawu 101.12 30.98 k;Riwoqe 96.6 31.21 k;Xinlong 100.31 30.94 k;Sershu 98.1 32.98 k;Yajiang 101.01 30.03 k;Xiangcheng 99.8 28.93 k;Muli 101.28 27.93 k;Derong 99.29 28.71 k;Lhorong 95.83 30.74 k;Baxoi 96.92 30.05 k;Zayu 97.47 28.66 k;Dengqen 95.6 31.41 k;Zadoi 95.3 32.89 k;Sertar 100.33 32.27 k;Zamtang 100.98 32.27 k
Banbar 94.7 30.93 t;Bomi 95.77 29.86 t;Lhari 93.25 30.64 t;Biru 93.68 31.48 t;Sog 93.78 31.89 t;Nyainrong 92.3 32.1 t;Amdo 91.68 32.26 t;Nagqu 92.05 31.48 t;Medog 95.33 29.33 t;Nyingchi 94.36 29.65 t;Geladandong 91.0 33.4 t;Shuanghu 88.84 33.19 t;Changtang 87.5 35.0 t;Lhasa 91.1 29.65 t;Shigatse 88.88 29.27 t;Gerze 84.06 32.3 t;Rutog 79.7 33.4 t;Changtang2 83.0 35.0 t;Mainling 94.2 29.2 t;Metok2 96.2 28.4 t
Zhidoi 95.61 33.85 q;Qumarleb 95.8 34.13 q;Madoi 98.21 34.92 q;Darlag 99.65 33.75 q;Jiuzhi 101.48 33.43 q;Banma 100.74 32.93 q;Ngawa 101.7 32.9 q;Golmud 94.9 36.4 q;Tuotuohe 92.44 34.22 q;Wudaoliang 93.08 35.2 q;Kekexili 90.8 35.4 q;Mangnai 90.15 37.9 q;Lenghu 93.3 38.7 q;Delingha 97.4 37.4 q;Dulan 98.1 36.3 q;Maqin 100.24 34.47 q;Gonghe 100.62 36.28 q'''.replace('\n',';').split(';'))]   # Kham (k), Tibete central (t), Kokonor (q)
KOK=lado(TIBK,TIBP,'q').buffer(.004); KHA=lado(TIBK,TIBP,'k').buffer(.004)
corta('1635-1641','CHN',KOK,'Kokonor (mongóis)',[KHO]); corta('1637-1641','CHN',None,'Kokonor (Khoshut, Güshi Khan)',['Kokonor (mongóis)']); corta('1635-1639','CHN',KHA,'Kham (rei de Beri e outros)',[KHO]); corta('1640-1641','CHN',KHA,'Kokonor (Khoshut, Güshi Khan)',[KHO]); corta('1635-1641','CHN',None,'Tibete (dinastia Tsangpa)',[KHO])
corta('1635-1641',quem('Reino de Siquim'),None,'Siquim (chefias lepchas e bhutias)',['Reino de Siquim'])   # o reino começa em 1642
# --- Taiwan: espanhóis no norte até agosto de 1642
FORM='Formosa Holandesa'; TN=NE['TWN'].intersection(unary_union([bola(121.74,25.13,.1),bola(121.43,25.18,.1)])); corta('1635-1641','TWN',TN,'Formosa Espanhola')
# --- Sibéria: os fortes russos avançam ano a ano ('sib', zonas46.py)
# --- América do Norte
CBN='Colônias inglesas da América do Norte'; CANF='Nova França (Canadá)'; LUR='Luisiana (reivindicada pela França)'; CARP='Povos das Carolinas (tuscaroras, catawbas, cusabos e outros)'; NES='Vice-Reino da Nova Espanha (Espanha)'; VPE='Vice-Reino do Peru (Espanha)'
WEN=NE['CAN'].intersection(ohm('Wendat Confederacy',1640,'CAN')); corta('1635-1648','CAN',km('Wendat',WEN).buffer(.003),'Confederação Wendat (hurões)')
NEU=NE['CAN'].intersection(bola(-80.1,43.2,.75)); corta(T,'CAN',NEU,'Neutros (attawandarons)')
corta('1635-1637','BLZ',None,'Vice-Reino da Nova Espanha (Espanha)',['Assentamento de Belize (inglês)'])   # os primeiros madeireiros ingleses são de 1638, segundo a tradição
# --- Caribe e Guianas
WIE='Índias Ocidentais Inglesas'; STC='Santa Cruz (França)'; corta('1635-1640','VIR',None,NADA,[STC]); corta('1641-1645','VIR',None,'Santa Cruz (Holanda e Inglaterra)',[STC]); corta('1646-1649','VIR',None,'Santa Cruz (Inglaterra)',[STC])
corta('1635-1636','TTO',None,'Tobago (Holanda)',['Tobago (caribes)'])
corta('1635-1642','FRA',None,'Povos da Guiana (caribes, aruaques e outros)',['Caiena (França)'])
corta('1635-1640','COL',NE['COL'].intersection(box(-81.9,12.4,-81.2,13.5)),'Ilha Providência (Inglaterra)')
corta('1635-1648','GRD',None,'Granada (caribes)'); corta('1649','GRD',None,'Granada (França)')
corta('1635-1647','BLM',None,NADA)
TRP='Reino de Tripura'; corta('1635-1649','IND',adm('IND','Tripura'),TRP,[MOG])   # dinastia Manikya; ocupação mogol de 1618 a 1625; tutela britânica desde 1761 (Wikipedia: Kingdom of Tripura, Kalyan Manikya)
exec(open('africa46.py').read())
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0] in '?*': print('SEM NOME',y,a,n)
