"""Correções de lugar que valem em vários blocos: a terra que o mapa do app ou o OpenHistoricalMap dá a um governo décadas antes da hora.
Cada regra: (área, {governos que perdem a terra}, [(ano1, ano2, governo novo)]), sempre em 31/dez. Governo novo '@lon,lat' = quem tem esse ponto naquele ano.
As emendas chamam remenda(B, E, _p, cria, NE, ano1, ano2) depois da estepe; motivo e fonte de cada regra ao lado dela e em docs/decisoes/."""
import json,unicodedata,ducados,norte
from shapely.geometry import box,Point,Polygon,shape
from shapely.ops import unary_union
import shapely
OIR,ZUN={'Oirates (dörbetes, torgutes, khoshut e zungares)'},{'Canato Zungar'}
UZB="Canato Uzbeque (Abu'l-Khayr)"; CAZ,QUI,TAS='Canato Cazaque','Quirguizes do norte (vale do Chu e Issyk-Kul)','Tasquente (cã Mahmud, mogóis)'; AKS='@80.26,41.17'
MOG_=[(1000,1486,AKS),(1487,1502,TAS),(1503,1510,AKS)]   # Yunus Khan; o filho Mahmud, de Tasquente, até 1503; os mogóis perdem a região até 1510-1511
PERU='Senhorios da costa central e sul do Peru (Ichma, Chincha e outros)'
BGR,BGD='Reino da Borgonha (Rodolfo III)','Reino da Borgonha (disputado por Conrado II e Odo de Blois)'; ZAH='Reitorado da Borgonha (duques de Zähringen)'; SIR,LUS,PYU,CAR,UIU='Sacro Império Romano','Marca da Lusácia','Cidades pyus (Sri Ksetra)','Carmatas do Bahrein (Hasa e Qatif)','Emirado Uiúnida (Hasa, Qatif e Bahrein)'
FUNDO=[(840,1430,'Reino do Camboja',box(103.4,8.3,106.9,11.3),'VNM'),   # o delta do Mekong, para o nome não mudar no meio do reino
    (1100,1437,PERU,Polygon([(-78.2,-10.6),(-77.4,-10.75),(-77.15,-11.3),(-76.85,-11.9),(-76.5,-12.5),(-76.1,-12.9),(-75.85,-13.3),(-75.55,-13.75),(-75.3,-14.2),(-75.0,-14.7),(-74.55,-15.2),(-74.2,-15.6),(-73.2,-15.95),(-72.3,-16.0),(-72.2,-16.6),(-72.4,-17.0),(-74.0,-16.6),(-75.8,-15.6),(-76.9,-13.8),(-78.2,-11.4)]),'PER'),
    (1238,1274,'Emirado de Granada',box(-5.4,36.05,-5.3,36.2),'GIB'),(1275,1293,'Sultanato Merínida',box(-5.4,36.05,-5.3,36.2),'GIB'),(1294,1308,'Emirado de Granada',box(-5.4,36.05,-5.3,36.2),'GIB'),(1309,1332,'Coroa de Castela',box(-5.4,36.05,-5.3,36.2),'GIB'),(1333,1373,'Sultanato Merínida',box(-5.4,36.05,-5.3,36.2),'GIB')]   # terra que o mapa de baixo dá a quem já não existia (Wari, até 1437; Gibraltar): (ano1, ano2, nome, área, país). Wikipedia: Ichma culture, Chincha culture
FRI='Frísia (comunidades livres)'
OTO_={'Império Otomano (Süleyman Çelebi)','Império Otomano (Musa Çelebi)','Império Otomano (Mehmed Çelebi)','Império Otomano (İsa Çelebi)'}
FRB={'Reino da França','França (Carlos VI, sob Henrique V)','França (Henrique VI da Inglaterra)','Estado Borgonhês (Filipe, o Ousado)','Estado Borgonhês (João sem Medo)','Estado Borgonhês (Filipe, o Bom)'}
KOTOR=Polygon([(18.45,42.40),(18.62,42.455),(18.64,42.485),(18.69,42.50),(18.78,42.50),(18.81,42.42),(18.82,42.37),(18.75,42.33),(18.6,42.25),(18.45,42.3)])   # as Bocas de Cattaro sem Risan e Herceg Novi
ESM='Estados menores do Sacro Império (condados, abadias, cidades e cavaleiros)'
class Comeca(set):   # conjunto por prefixo: vale para todos os nomes que começam assim (um nome por governante)
    def __contains__(s,n): return n.startswith(tuple(s))
ARAG=Comeca({'Aragão e Navarra','Reino de Aragão','Coroa de Aragão'}); SARD=Comeca({'República de Pisa','Sacro Império Romano','Sassari e senhorios'})
FRC=Comeca(FRB|{'Condado de Flandres','Flandres (','Borgonha, Artois'})   # quem tomava o Cambrésis no mapa antigo
FLB=Comeca({'Estado Borgonhês','Condado de Flandres','Ducado da Borgonha','Reino da França'})
def provincias(*q):
    return unary_union([shape(f['geometry']).buffer(0) for f in json.load(open('/home/user/work/dl/admin1.geojson'))['features'] if (f['properties']['adm0_a3'],f['properties']['name']) in q])
def pais(iso,fora=()):
    return unary_union([shape(f['geometry']).buffer(0) for f in json.load(open('/home/user/work/dl/admin1.geojson'))['features'] if f['properties']['adm0_a3']==iso and unicodedata.normalize('NFD',f['properties']['name'] or '').encode('ascii','ignore').decode() not in fora])
OSS,DAG='Ossétia (sociedades das montanhas)','Chechênia e Daguestão (povos e canatos independentes)'; RUS_={'Grão-Principado de Moscou','Czarado da Rússia','Império Russo','Astracã (Ivan Zarutsky)'}
ANS='Margraviato de Brandemburgo-Ansbach'; FIN='Marquesado de Finale (Del Carretto)'; SUE={'Suécia','Suécia (União de Kalmar; regentes Sture)','Suécia (União de Kalmar, sob Cristiano II)','Suécia (União de Kalmar, sob João I)','Suécia (União de Kalmar, sob Cristiano I)','Reino da Suécia (Carlos Knutsson)','Reino da Suécia (disputado)','Suécia (disputada; Guerra de Libertação Sueca)'}
YED=Polygon([(30.1,46.3),(29.6,46.9),(29.0,47.2),(28.75,47.7),(28.6,48.25),(29.5,48.6),(31.5,48.5),(33.6,48.3),(33.5,47.2),(32.6,46.62),(32.3,46.3),(31.0,46.0)])   # do Dniester ao Dnieper
ILI=Polygon([(79.8,44.95),(81.0,44.75),(82.0,44.6),(83.0,44.25),(84.0,43.9),(84.8,43.45),(84.4,43.0),(83.2,42.75),(82.0,42.45),(80.2,42.05),(79.8,42.4)])   # o vale do Ili pelas serras de Borohoro e Narat
PIR=[(f,x,y) for f,t in (('n','-1.237,43.163;-1.032,43.328;-1.345,43.175;-1.18,43.28;-1.10,43.24;-1.255,43.43;-1.05,43.34;-1.2,43.36;-1.33,43.26'),
    ('b','-.37,43.3;-.77,43.49;-.92,43.47;-.94,43.40;-.76,43.32;-.61,43.19;-.26,43.35;-.11,43.45;-.26,43.18;-.42,42.99;-.6,42.98;-.27,43.56;-.58,43.32;-.11,43.19;-.72,43.09'),
    ('f','-1.47,43.49;-1.305,43.385;-1.4,43.36;-1.44,43.34;-1.55,43.32;-.885,43.22;-.86,43.12;-.95,43.02;-.82,43.0;-.94,43.19;-1.14,43.485;-.41,43.535;.07,43.23;.05,43.45')) for q in t.split(';') for x,y in [map(float,q.split(','))]]   # cidades da Baixa Navarra (n), do Béarn (b) e vizinhas: Labourd, Soule, Bidache, Tursan, Bigorre (f)
def pireneus(f):
    """a parte dos Pirineus Atlânticos mais perto das cidades de f (limite aproximado pelas cidades)"""
    V=shapely.get_parts(shapely.voronoi_polygons(shapely.multipoints([(x,y) for _,x,y in PIR]),extend_to=box(-3,42,1,44.5)))
    return provincias(('FRA','Pyrénées-Atlantiques')).intersection(unary_union([v for v in V if any(q==f and v.contains(Point(x,y)) for q,x,y in PIR)]))
def regras(NE):
    G,C=NE['KGZ'],NE['CHN']; SEM=unary_union([Polygon(g.exterior) for g in shapely.get_parts(provincias(('KAZ','Almaty')))]).buffer(.35).intersection(NE['KAZ']); TAL=provincias(('KAZ','Zhambyl')).difference(SEM)   # Talas e Chu; Semirechye (a província vai do Balkhash às serras)
    return [
    # Semirechye (Zhetysu), Talas e Chu: mogóis até c. 1510, cazaques e quirguizes depois; os zungares só com as campanhas de Galdan (1681; Taraz e os quirguizes em 1685). Wikipedia: Kazakh Khanate, Moghulistan, Galdan Boshugtu Khan, Kyrgyz people; Cliopatria 1478, 1530 e 1610
    (TAL,OIR|ZUN,[(1225,1464,AKS),(1465,1684,CAZ)]),
    (SEM,OIR|ZUN,MOG_+[(1511,1680,CAZ)]),
    (G,OIR|ZUN,MOG_+[(1511,1684,QUI)]),
    (G,{QUI},MOG_),
    (C.intersection(ILI),OIR,[(1225,1510,AKS)]),
    (G.intersection(box(69,40.6,74,42.6)),{'Canato de Bukhara'},[(840,1502,'@71.7,41.0')]),   # oeste do Quirguistão com Fergana até Xaibani
    # leste de Marrocos: saadianos só depois de tomarem Fez (1549)
    (box(-5.5,30.5,-.9,35.6),{'Sultanato Saadiano (Marrocos)'},[(840,1548,'@-5.0,34.03')]),
    # Ossétia: sem Estado até a Rússia chegar (1774). Litoral do Daguestão: do shamkhal de Tarki até o tratado de Gulistão (1813), menos a ocupação de 1722-1734, que é zona à parte
    (provincias(('RUS','North Ossetia'),('RUS','Ingush')).buffer(.15).intersection(box(42,42,46,43.25)),RUS_,[(840,1773,OSS)]),
    (provincias(('RUS','Dagestan')).buffer(.15).intersection(box(46,41,49,43.25)),RUS_,[(840,1812,DAG)]),
    # Derbent e o litoral vizinho: com o Xirvan até a conquista safávida (1509)
    (box(47.5,41.2,49,42.6),{'Pérsia'},[(840,1508,'@48.64,40.63')]),
    # colinas de Chittagong: Toungoo nunca as teve
    (box(91.5,20.4,93.4,23.6),{'Reino de Toungoo (Birmânia)'},[(1430,1784,'Reino de Mrauk-U (Arracão)')]),
    # Frísia: sem conde nem duque até a nomeação de Alberto da Saxônia (1498). Wikipedia: Frisian freedom
    (box(5,52.7,6.6,53.6),{'Frísia (governo do duque da Saxônia)'},[(1000,1497,FRI)]),
    (box(24,21,38,32),{'Egito (eialete otomano)'},[(840,1516,'@31.24,30.04')]),
    (box(73.5,14.5,75,16.3),{'Sultanato de Bijapur'},[(840,1471,'@76.46,15.33'),(1472,1489,'@77.53,17.91')]),   # Goa: tomada pelos bahmânidas em 1472
    (box(6.7,44.3,7.75,44.95),{'Marquesado de Saluzzo (França)'},[(1142,1547,'Marquesado de Saluzzo')]),   # a França só o anexou em 1548
    (box(45.5,41.2,47.3,42.2),{'Comunidades livres de Djaro-Belokani'},[(840,1615,'@45.47,41.92')]),   # depois da devastação da Caquétia por Abas I
    (box(70.5,36.5,75.2,39.6),{'Canatos uzbeques e Badakhshan'},[(840,1599,'@71.55,37.6')]),
    (box(60,39,72,45),{'Canato de Bukhara'},[(840,1499,'@64.42,39.77')]),   # Quizil Cum: de quem tinha Bucara até Xaibani (1500)
    (box(63,34,70,38),{'Canatos uzbeques e Badakhshan'},[(840,1505,'@66.9,36.76')]),   # de quem tinha Balkh até Xaibani (1506)
    # Corásmia: de Timur desde 1388, de Edigu (Horda de Ouro) de cerca de 1406 a 1412 e dos timúridas de Herat depois. Wikipedia: Edigu, Khwarazm
    (box(52,38,64,46.5),{'Corásmia (Sultanato Timúrida de Herat)'},[(1388,1405,'@62.2,34.35'),(1406,1412,'Horda de Ouro'),(1413,1468,'@62.2,34.35')]),
    # Siak, em Sumatra: vassala de Malaca só com Mansur Shah (1459-1477). Wikipedia: Malacca Sultanate
    (Polygon([(99.5,2.8),(100.9,2.5),(101.6,2.13),(102.4,1.58),(103.0,0.98),(103.4,0.5),(103.6,-0.6),(100,-0.6)]),{'Sultanato de Malaca','Reino de Malaca'},[(840,1458,'Costa leste de Sumatra (chefias malaias e bataks)')]),
    # Planalto de Dak Nong e Binh Phuoc: povos das montanhas na órbita do Camboja até os senhores Nguyễn chegarem ao baixo Dong Nai (1698)
    (box(106.4,11.4,108.05,12.75),{'Đại Việt (dinastia Lê)','Đại Việt (dinastia Mạc)','Đại Việt (dinastia Lê, senhores Trịnh)','Cochinchina (senhores Nguyễn)'},[(840,1697,'@107.2,12.0')]),
    # Norte do Peipus e margem oeste do Narva: da Estônia dinamarquesa e, desde 1346, da Ordem Teutônica até a guerra da Livônia (1558). Wikipedia: Danish Estonia, Livonian Order
    # Terras que só foram dos Borgonha, Habsburgo ou Aragão depois (Wikipedia: Duchy of Limburg, Duchy of Luxembourg, Duchy of Guelders, County of Tecklenburg, Lingen, Zuiderzee Works, Kingdom of Naples)
    (box(5.05,52.2,6.05,52.9),FLB,[(840,1432,'@4.9,52.37')]),
    (box(7.2,52.3,7.7,52.7),Comeca(set(FLB)|{'Países Baixos dos Habsburgo','Países Baixos Borgonheses'}),[(840,1502,'@7.81,52.22')]),
    (box(5.65,49.4,6.9,50.4),FLB,[(840,1442,'@6.13,49.61')]),
    (box(5.7,51.05,6.9,51.75),FLB,[(840,1472,'@5.9,51.98')]),
    (box(5.35,50.3,5.7,50.62),FLB,[(840,1476,'@5.57,50.63')]),
    (box(5.7,50.4,6.9,51.05),FLB,[(840,1429,'@4.35,50.85')]),
    (box(16.4,38.7,17.4,39.6).union(box(12.7,42.0,13.6,42.85)),Comeca({'Coroa de Aragão'}),[(840,1442,'@14.25,40.85')]),
    (box(12.7,38.7,18.6,42.9).union(box(15.7,37.85,18,38.7)),Comeca({'Coroa de Aragão'}),[(840,1419,'@14.25,40.85')]),
    (box(6.4,44.25,7.1,44.65).union(box(6.8,43.7,7.75,44.35)),Comeca({'Condado de Saboia'}),[(840,1387,'@6.0,43.95')]),   # Barcelonnette e Nice entregam-se à Saboia em 1388
    (box(15.4,53.3,16.45,53.72),Comeca({'Estado da Ordem Teutônica'}),[(840,1383,'@13.4,52.5')]),   # Schivelbein comprada em 1384
    (box(9.65,44.3,10.03,44.5),Comeca({'República de Florença'}),[(1339,1499,'@9.19,45.46')]),   # Pontremoli, dos Visconti
    (box(9.6,44.0,10.35,44.5),Comeca({'República de Florença'}),[(840,1476,'Estados menores do Sacro Império (condados, abadias, cidades e cavaleiros)')]),   # Lunigiana dos Malaspina; Fivizzano florentina em 1477
    (box(11.8,60.8,13.9,62.6),{'Reino da Dinamarca'},[(840,1379,'@11.4,61.1')]),   # Särna e Idre, norueguesas até 1645
    (box(26.0,58.2,27.8,59.3),Comeca({'Suécia','Reino da Suécia'}),[(1346,1557,'@26.5,58.7')]),
    # Estepe e Urais antes da expansão de Moscou (Wikipedia: Golden Horde, Great Perm)
    (box(46.3,44,58.5,53.7),Comeca({'Grão-Principado de Moscou'}),[(840,1502,'@54.2,50.5')]),
    (box(52.6,57.0,57.5,59),Comeca({'Grão-Principado de Moscou'}),[(840,1471,'@56.6,59.5')]),
    (box(27.2,47.4,30.5,48.35),Comeca({'Reino da Polônia','Polônia'}),[(1359,1502,'@27.9,47.76')]),   # margem moldava do Dniestre
    (box(25.5,48.6,26.6,49.35),Comeca({'Reino da Polônia','Polônia'}),[(1362,1393,'@26.6,48.9')]),
    # Grécia e Pérsia antes dos otomanos e de Timur (Wikipedia: Despotate of Epirus, County of Salona, Duchy of Athens, Corinth, Muzaffarids, Lar)
    (box(20.5,39.2,20.9,40.25),{'Império Otomano'},[(840,1429,'@20.85,39.66')]),
    (box(20.85,39.98,22.0,41.05),{'Império Otomano'},[(1346,1384,'@21.4,40.5')]),
    (box(21.1,39.2,21.6,39.98),{'Império Otomano'},[(840,1392,'@22.0,39.6')]),
    (box(21.5,38.25,22.2,39.25),{'Império Otomano'},[(840,1399,'@21.2,38.9')]),
    (box(22.15,38.3,23.4,38.95),{'Império Otomano'},[(840,1392,'@22.43,38.9')]),
    (box(22.4,37.2,23.6,38.0),{'Império Otomano'},[(840,1429,'@22.93,37.9')]),
    (box(53.5,26.3,56.7,28.4),{'Macrã (chefes locais)'},[(840,1392,'@54.5,28.3')]),
    (box(69.8,32.0,73,34.8),{'Império Timúrida (Timur)'},[(1370,1397,'@68.1,31.5')]),
    (box(69.8,32.0,73,34.8),{'Sultanato de Délhi (dinastia Lodi)'},[(840,1397,'@68.1,31.5')]),
    (box(73.3,33.4,77,35.2),{'Punjab (Bahlul Lodi)'},[(1431,1450,'Sultanato da Caxemira')]),
    (box(38.9,40.0,40.1,40.78),{'Império Otomano'},[(840,1397,'@38.6,40.2')]),   # Şebinkarahisar: Eretna e o cádi Burhan al-Din
    (box(77,8,78.6,9.4),{'Império de Vijayanagara'},[(1335,1377,'@78.12,9.92')]),
    (box(26.0,58.5,27.6,59.3),SUE|{'Suécia (União de Kalmar, sob Margarida I)','Suécia (União de Kalmar, sob Érico da Pomerânia)','Suécia (em revolta contra Érico da Pomerânia)','Suécia (União de Kalmar, sob Cristóvão da Baviera)','Suécia (União de Kalmar, sob Cristóvão III)'},[(840,1557,'@27.0,59.3')]),
    (Point(28.16,59.38).buffer(.045),{'República de Novgorod'},[(1219,1477,'@27.0,59.3')]),
    # Zeta alta: dos Balšić até abril de 1421, do déspota da Sérvia até 1441, de Stefan Vukčić Kosača até 1444 e de novo do déspota até Stefan Crnojević (1451). Wikipedia: Podgorica, Stefan I Crnojević, Medun
    (box(19.0,42.2,19.5,42.68),{'Império Otomano'},[(1439,1440,'Despotado da Sérvia'),(1441,1443,'Terras dos Kosača (Hum)')]),
    # Kotor: húngara (1371), veneziana (1382), bósnia (1384), autônoma de 1391 a 1420 e veneziana daí em diante; Budva e Paštrovići seguem a Zeta até 1441. Wikipedia: Kotor, Second Scutari War
    (KOTOR,{'Príncipe-Bispado de Montenegro','Principado da Zeta (Crnojević)','Principado da Zeta (Balšić)','Despotado da Sérvia','Terras dos Kosača (Hum)','Reino da Bósnia'},[(1371,1381,'Reino da Hungria'),(1382,1383,'República de Veneza'),(1384,1390,'Reino da Bósnia'),(1391,1419,'Cattaro (Kotor, cidade autônoma)'),(1420,1441,'República de Veneza')]),
    (box(18.3,41.8,19.9,43.1),{'Príncipe-Bispado de Montenegro','Principado da Zeta (Crnojević)'},[(840,1450,'@19.26,42.44')]),
    (box(18.3,41.8,19.9,43.1),{'Príncipe-Bispado de Montenegro'},[(1451,1495,'@19.1,42.5'),(1496,1499,'@19.26,42.44')]),   # a Zeta dos Crnojević até a conquista otomana de 1496; o principado dos bispos vem depois
    # Creta: veneziana até a guerra de 1645-1669 (Chania cai em ago/1645, Rethymno em nov/1646, o interior em 1647, Cândia em 1669). Wikipedia: Kingdom of Candia, Cretan War
    (box(23.3,34.7,26.5,35.8),{'Império Otomano'},[(1212,1644,'República de Veneza')]),
    # Cambrai e o Cambrésis: bispado do Império; os bispos da casa da Borgonha só desde 1439. Ostrevant (Bouchain) era do Hainaut e Montmédy (Chiny) do Luxemburgo. Wikipedia: Prince-Bishopric of Cambrai, John of Burgundy (bishop of Cambrai), County of Chiny, Montmédy
    (Polygon([(3.05,50.22),(3.2,50.25),(3.35,50.25),(3.6,50.17),(3.72,50.08),(3.62,50.02),(3.35,50.0),(3.15,50.02),(3.05,50.1)]),FRC,[(1007,1438,'Principado-Bispado de Cambrai')]),
    (Polygon([(3.2,50.25),(3.18,50.39),(3.42,50.42),(3.5,50.3),(3.35,50.25)]),FRC,[(840,1432,'@3.52,50.36')]),
    (Polygon([(5.22,49.44),(5.2,49.6),(5.47,49.62),(5.62,49.52),(5.55,49.42),(5.35,49.4)]),FRC,[(840,1442,'@5.53,49.57')]),
    (Polygon([(24.25,35.7),(24.3,35.38),(24.22,35.28),(24.28,35.05),(24.2,34.7),(26.5,34.7),(26.5,35.8),(24.25,35.8)]),{'Império Otomano'},[(1645,1645,'República de Veneza')]),
    # Iêmen: os otomanos entram no planalto em 1547 (Sana) e na Tihama em 1538; Marib e o Jawf eram das tribos. Wikipedia: Yemen Eyalet, Marib
    (box(44.0,14.6,47.2,18.5),{'Império Otomano'},[(1000,1546,'Tribos árabes')]),
    (box(42.8,15.3,44.0,17.6),{'Império Otomano'},[(840,1546,'@43.76,16.94')]),
    (Point(46.3,60.76).buffer(.8),{'República de Novgorod'},[(1452,1477,'Grão-Principado de Moscou')]),   # Ustyug já era dos príncipes de Moscou. Wikipedia: Veliky Ustyug
    (box(-5.38,36.1,-5.32,36.165),{'Espanha','Espanha (Coroas de Castela e Aragão)'},[(1462,1478,'Coroa de Castela')]),   # Gibraltar, castelhana desde 1462
    # Kotor, Perast, Budva e Paštrovići: venezianas de 1420-1423 até 1797, depois com o destino de Kotor até 1918 (Risan e Herceg Novi são otomanas até 1684-1687). Wikipedia: Kotor, Budva, Paštrovići, Venetian Albania
    (Polygon([(18.45,42.40),(18.62,42.455),(18.64,42.485),(18.69,42.50),(18.78,42.50),(18.81,42.42),(18.83,42.36),(18.89,42.32),(18.99,42.24),(19.02,42.16),(18.95,42.05),(18.45,42.3)]),{'Príncipe-Bispado de Montenegro','Principado da Zeta (Crnojević)','Ducado de Santo Sava (Kosača)','Império Otomano'},[(1442,1796,'República de Veneza')]),
    (Polygon([(18.83,42.36),(18.89,42.32),(18.99,42.24),(19.02,42.16),(18.95,42.05),(18.6,42.2),(18.79,42.35)]),{'Príncipe-Bispado de Montenegro','Principado de Montenegro','Reino de Montenegro','Montenegro (ocupação austro-húngara)'},[(1797,1917,'@18.77,42.42')]),
    # Merv e o Akhal: do Coração timúrida até 1506, xaibânidas, Pérsia de dezembro de 1510 até c. 1524; Merv com governador safávida de 1600 a 1714. Entre 1525 e 1599 as fontes divergem (Khiva ou Pérsia): fica como estava. Wikipedia: Merv; Cliopatria
    (Point(62.0,37.5).buffer(.75),{'Tribos turcomanas'},[(1395,1524,'@61.15,36.53'),(1600,1714,'Pérsia')]),
    (Polygon([(57.1,38.35),(58.3,38.25),(59.6,37.75),(60.6,37.65),(61.3,37.3),(61.2,36.5),(60.3,36.5),(59.2,37.0),(57.3,37.8)]),{'Tribos turcomanas'},[(1395,1506,'@61.15,36.53')]),
    # Béarn soberano desde setembro de 1347 e Baixa Navarra do reino de Navarra: unidos à coroa francesa só em 1620; tropas espanholas na Baixa Navarra de 1512 a 1521 e de 1524 a 1527. Wikipedia: Béarn, Lower Navarre, Spanish conquest of Iberian Navarre
    (pireneus('b'),Comeca({'Reino da França','Guiena','Principado da Aquitânia','Ducado da Aquitânia','Ducado da Gasconha','Gasconha','Coroa de Aragão','Reino de Aragão'}),[(1000,1346,'Viscondado de Béarn'),(1347,1619,'Béarn (principado soberano)')]),   # dos viscondes de Béarn, dos Moncada e, desde 1290, dos condes de Foix. Wikipedia: Viscounts of Béarn
    (pireneus('n'),Comeca({'Reino da França','Guiena','Principado da Aquitânia','Ducado da Aquitânia'}),[(1194,1511,'Reino de Navarra'),(1512,1521,'@-3.7,40.42'),(1522,1523,'Reino de Navarra (Baixa Navarra)'),(1524,1527,'@-3.7,40.42'),(1528,1619,'Reino de Navarra (Baixa Navarra)')]),
    # Costa sul da Crimeia e Kerch: sandjak otomano de Kefe, tomado de Gênova e de Teodoro em 1475 e à parte do Canato até a ocupação russa de 1771. Wikipedia: Kefe Eyalet, Mangup, Sudak, Kerch
    (unary_union([Polygon([(33.3,44.56),(33.62,44.62),(33.85,44.66),(34.15,44.64),(34.4,44.82),(34.8,44.98),(35.15,45.07),(35.45,45.12),(35.9,45.1),(35.9,44.7),(34.6,44.1),(33.3,44.3)]),Polygon([(36.3,45.2),(36.3,45.45),(36.7,45.5),(36.7,45.0),(36.4,45.0)])]),{'Canato da Crimeia'},[(1475,1770,'Império Otomano')]),
    # Yedisan (entre o Dniester e o Dnieper): estepe; Canato da Crimeia desde a fortaleza de Özü (1492); otomana com a campanha da Moldávia (1538). Wikipedia: Ochakiv, Yedisan
    (YED,{'Império Otomano','Principado da Moldávia'},[(1240,1491,'Campos Selvagens (estepe)'),(1492,1537,'@34.1,44.95')]),
    (box(45.4,13.9,46.3,14.6),{'Império Otomano'},[(840,1546,'@45.57,13.99')]),
    # Batumi e Ajara: dos Gurieli até a ocupação otomana de 1547. Wikipedia: Batumi, Principality of Guria
    (provincias(('GEO','Ajaria')),{'Império Otomano'},[(840,1546,'@42.0,41.93')]),
    # Samtskhe: Artvin e Ardanuç até 1551, Ardahan antes das guerras otomano-persas. Wikipedia: Ardanuç, Artvin, Ardahan, Samtskhe-Saatabago
    (provincias(('TUR','Artvin')).difference(box(41,41.25,41.62,41.7)),{'Império Otomano','Pérsia','Confederação Aq Qoyunlu','Qara Qoyunlu (Ovelha Negra)'},[(840,1550,'@42.98,41.64')]),
    (provincias(('TUR','Ardahan')),{'Pérsia','Confederação Aq Qoyunlu','Qara Qoyunlu (Ovelha Negra)'},[(840,1513,'@42.98,41.64')]),
    (box(42.3,41.0,44.3,42.2),{'Império Otomano'},[(840,1577,'@42.98,41.64')]),
    # Kungur, Perm e o sul dos Urais: tribos bashkires até a união de 1557 (Stroganov na Kama em 1558, Kungur em 1648). A Grande Perm (Cherdyn) é de Moscou desde 1472. Wikipedia: Great Perm, Kungur, Perm, Bashkortostan
    (Polygon([(52.6,52.0),(52.6,55.7),(53.9,56.0),(54.0,58.5),(55.3,58.62),(56.3,58.45),(57.0,58.6),(58.2,58.35),(59.5,58.6),(60.2,57),(60.2,52),(56,51.4)]),RUS_,[(840,1556,'Bashkíria (tribos bashkires)')]),
    (provincias(('RUS',"Perm'")).intersection(box(50,58.3,62,62)),{'República de Novgorod'},[(1472,1477,'@37.6,55.7')]),
    (box(57.5,50,64,52),RUS_,[(840,1594,'@58.5,51.2')]),(box(51,44.4,55.2,46.6),{CAZ},[(840,1519,'@54.5,45.0')]),   # estepe do Ural e Mangyshlak: nogais
    # Nova Zembla e Vaigach: samoiedos, só com visitas de caçadores russos até a conquista do norte da Sibéria
    (box(49,70.4,70,78).union(box(58.2,69.6,61,70.7)),RUS_,[(840,1597,'Povos da Sibéria (evenques, iacutos, samoiedos e outros)')]),
    # fatias de fronteira de hoje: Rudny Altai (forte de Ust-Kamenogorsk em 1720), oeste da Buriácia (cossacos em 1650), Trans-Ural (Tiumen em 1586)
    (box(77,49.5,87,52.2),RUS_,[(840,1717,'Altai (povos turcos e mongóis)')]),
    (box(98,49.5,107,52),RUS_,[(840,1652,'Transbaikália (buriates e evenques)')]),
    (box(64,53.8,72,56),RUS_,[(840,1597,'@65.3,55.45')]),
    # entre Novgorod, Pskov e a Lituânia: o que ainda não era de Moscou
    (box(27,58.4,33,60.2).union(box(27.8,56.4,29.4,57.2)),RUS_,[(840,1477,'@31.27,58.52')]),
    (box(29.5,55.6,32.2,56.9),RUS_,[(840,1499,'@31.64,56.5')]),
    # estepe a oeste do Volga: Grande Horda até 1502
    (box(39,42.8,48.5,48),{'Grande Horda Nogai'},[(840,1501,'@44.3,46.3')]),
    # Taghaza: só com Askia Muhammad I (1493)
    (box(-8,20,-2,26),{'Império Songai'},[(840,1492,'@-3.0,20.0')]),
    # Las Bela: chefias locais até a conquista mogol de Sind (1591-1592)
    (box(65,24.8,67,27.2),{'Sultanato de Délhi (dinastia Lodi)','Império Mogol','Império Suri'},[(840,1591,'Chefias brahuis de Kalat')]),
    (C.intersection(box(88,38,93.5,41.6)),OIR|ZUN,[(840,1679,'@88.2,39.0')]),   # deserto de Lop: dos mogóis e de Yarkent
    (box(99,32.5,103,35.5),{'Yuan do Norte (mongóis do sul)'},[(840,1633,'@97.4,37.4')]),   # Golog: com o Kokonor
    # Finale: marquesado dos Del Carretto até a ocupação espanhola (1602). Wikipedia: Marquisate of Finale
    # Vaupés, Guaviare, Caquetá e Amazonas colombiano: a floresta só era do Peru no papel; nenhum povoado espanhol antes do Vice-Reino de Nova Granada (1717)
    (provincias(('COL','Vaupés'),('COL','Guaviare'),('COL','Caquetá'),('COL','Guainía'),('COL','Amazonas')),{'Vice-Reino do Peru (Espanha)'},[(1542,1717,'Povos indígenas')]),
    # Leste do Irã: o Quhistão e o Sistão com quem tinha Herat, o Baluchistão com quem tinha Kerman, até os Aq Qoyunlu (1469). Wikipedia: Kerman, Sistan, Qara Qoyunlu
    (box(56,29.3,63.6,35),{'Confederação Aq Qoyunlu'},[(1400,1468,'@62.2,34.35')]),
    (box(53,24.9,63.6,29.3),{'Confederação Aq Qoyunlu'},[(1400,1468,'@57.08,30.28')]),
    (box(59,24.9,63.5,28.7),{'Império Timúrida (Abu Said)','Sultanato Timúrida de Herat'},[(1452,1468,'@57.08,30.28')]),
    # Khotan e Yarkand: Mirza Abu Bakr só funda o seu reino em 1465. Wikipedia: Mirza Abu Bakr Dughlat
    (box(73,33.5,87,42),{'Kashgar e Khotan (Mirza Abu Bakr Dughlat)'},[(840,1464,'@76.0,39.47')]),
    # Silésia: com a Boêmia até a guerra de Matias Corvino (1469); os Jagelões só desde 1471
    (box(11.5,48,20.5,52.6),{'Reino da Boêmia (Jagelões)'},[(840,1468,'@14.42,50.08')]),
    # Java: a corte só está em Daha (Kediri) depois de 1478. Wikipedia: Majapahit
    (box(104.5,-9.6,117,-5),{'Majapahit (Daha)','Majapahit'},[(1293,1477,'Império Majapahit')]),
    # Ansbach e Kulmbach: juntos com Alberto Aquiles (1457-1486) e Frederico (1495-1515), à parte nos outros anos até 1557. Wikipedia: Principality of Bayreuth, Siegmund Margrave of Bayreuth
    (box(8.5,48.5,12.8,50.8),{ANS+' (com Kulmbach)'},[(1192,1456,ANS),(1486,1494,ANS),(1515,1556,ANS)]),
    (box(8.5,48.5,12.8,50.8),{'Margraviato de Brandemburgo-Kulmbach'},[(1457,1485,'@10.57,49.3'),(1495,1514,'@10.57,49.3')]),
    # alto Kama e alto Vyatka: a Grande Perm até 1472 e a Terra de Vyatka até 1489, antes de Moscou. Wikipedia: Great Perm, Vyatka Land
    (box(49,57,53,60.3),RUS_,[(840,1488,'@49.66,58.6')]),
    (box(53,58.3,60.6,61.2),RUS_,[(840,1471,'Grande Perm')]),
    # terra de Pskov: Opochka (1414) e a fronteira do sul, até Moscou anexar Pskov (1510). Wikipedia: Opochka, Pskov Republic
    (box(27.9,56.1,29.0,57.15),{'República de Novgorod','Grão-Principado de Moscou'},[(840,1509,'@28.33,57.82')]),
    (box(27.2,57.6,27.95,58.0),{'Grão-Principado de Moscou'},[(840,1509,'@28.33,57.82')]),
    (box(73.8,36.6,75.6,37.4),{'Sultanato de Délhi (dinastia Lodi)','Sultanato de Délhi (dinastia Sayyid)'},[(840,1525,'@74.67,37.08')]),   # Kilik e Mintaka: sobra de linha no Pamir
    (Point(30.53,56.34).buffer(.3),{'Grão-Ducado da Lituânia'},[(840,1135,'@31.27,58.52'),(1136,1477,'República de Novgorod'),(1478,1499,'Grão-Principado de Moscou')]),
    (Point(4.4,51.22).buffer(.13).intersection(NE['BEL']),Comeca({'Ducado de Brabante'}),[(1357,1405,'@3.72,51.05')]),   # Antuérpia: do conde de Flandres pela paz de Ath (1357), de volta ao Brabante em 1406. Wikipedia: Margraviate of Antwerp
    (Point(4.48,51.03).buffer(.06),Comeca({'Ducado de Brabante'}),[(1357,1429,'@3.72,51.05')]),   # Malinas: do conde de Flandres desde 1357. Wikipedia: War of the Brabantian Succession
    (Polygon([(6.22,46.2),(6.22,46.45),(7.1,46.5),(7.1,46.2)]).intersection(provincias(('FRA','Haute-Savoie'))),{'Condado de Genebra'},[(1032,1400,'@5.92,45.57')]),   # Chablais: de Saboia. Wikipedia: Chablais
    (Polygon([(6.38,46.2),(7.1,46.2),(7.1,45.7),(6.6,45.82),(6.5,45.93),(6.36,46.04)]).intersection(provincias(('FRA','Haute-Savoie'))),{'Condado de Genebra'},[(1268,1354,'@5.72,45.19'),(1355,1400,'@5.92,45.57')]),   # Faucigny: do delfim até 1355, depois de Saboia. Wikipedia: Amadeus VI, Count of Savoy
    (Polygon([(6.68,51.36),(6.74,51.31),(6.72,51.27),(6.78,51.235),(6.74,51.21),(6.79,51.19),(6.83,51.12),(6.9,51.1),(7.1,51.1),(7.1,51.4),(6.75,51.4)]),Comeca({'Condado de Jülich','Marquesado de Jülich','Ducado de Jülich','Ducados de Gueldres e Jülich'}),[(1138,1422,'@7.15,51.26')]),   # Düsseldorf, a leste do Reno: do condado (depois ducado) de Berg. Wikipedia: Düsseldorf, County of Berg
    (Point(10.84,43.37).buffer(.17),Comeca({'República de Pisa','Senhorio de Pisa','Ducado de Milão'}),[(1361,1405,'@11.25,43.77')]),   # Volterra: sob Florença desde 1361. Wikipedia: Volterra
    (Point(-5.46,36.13).buffer(.08),Comeca({'Coroa de Castela'}),[(1369,1461,'@-5.17,36.74')]),   # Algeciras: de Granada desde julho de 1369. Wikipedia: Siege of Algeciras
    # Bulgária antes dos otomanos: a sobra das zonas do bloco seguinte volta ao vizinho da época. Wikipedia: Second Bulgarian Empire, Dejanović noble family, Despotate of the Rhodopes (Momchil); Cliopatria
    (box(22.2,42.35,23.0,43.1).intersection(NE['BGR']),{'Império Otomano'},[(840,1381,'@23.32,42.7')]),   # Tran e Breznik: com Sófia
    (box(22.8,42.1,24.25,42.75).intersection(NE['BGR']),{'Império Otomano'},[(840,1371,'@23.32,42.7')]),   # Samokov e Ihtiman: com Sófia
    (box(22.8,41.72,24.25,42.1).intersection(NE['BGR']),{'Império Otomano'},[(840,1371,'@22.9,42.0')]),   # Blagoevgrad e Razlog: com Velbužd
    (box(22.8,41.2,24.25,41.72).intersection(NE['BGR']),{'Império Otomano'},[(840,1370,'@23.55,41.09')]),   # Melnik e Petrich: com Serres
    (box(24.25,41.1,26.25,41.7).intersection(NE['BGR']),{'Império Otomano'},[(840,1362,'@25.4,41.12')]),   # Ródopes orientais: com Komotini
    (box(26.2,41.6,28.1,42.15).intersection(NE['BGR']),{'Império Otomano'},[(840,1368,'@27.0,42.4')]),   # Strandzha e Topolovgrad
    (provincias(('IRN','Khuzestan')),Comeca({'Yazd e Kerman (Muzaf','Fars e Kerman (Muzaf','Fars, Isfahan e Kerman (Muzaf'}),[(1336,1392,'@44.4,33.3')]),   # Cuzistão: dos jalaíridas de Bagdá até Timur (1393). Cliopatria; Wikipedia: Jalayirid Sultanate
    (box(24.3,55.3,27.2,56.6).intersection(NE['LTU']),Comeca({'Reino da Polônia','Polônia'}),[(840,1385,'@25.3,54.7')]),   # norte da Lituânia
    (box(97.5,25.0,105.5,30.2).intersection(NE['CHN']),{'Yuan do Norte'},[(1368,1381,'@102.7,25.04')]),   # Lijiang e Jianchang: do príncipe de Liang. Wikipedia: Basalawarmi
    # Bohuslän norueguesa até a paz de Roskilde (1658); Särna e Idre com a Noruega, Älvdalen com a Suécia. Wikipedia: Bohuslän, Treaty of Roskilde, Särna and Idre
    (Polygon([(10.7,57.75),(11.72,57.80),(12.0,57.835),(12.04,57.95),(12.1,58.12),(12.12,58.3),(12.15,58.42),(11.95,58.47),(11.8,58.6),(11.68,58.72),(11.66,58.92),(11.5,59.1),(10.7,59.1)]).intersection(NE['SWE']),Comeca({'Suécia','Reino da Suécia','Oeste da Suécia'}),[(1000,1657,'@10.75,59.91')]),
    (box(13.9,60.9,15.2,61.9).intersection(NE['SWE']),Comeca({'Reino da Dinamarca','Dinamarca','Reino da Noruega','Noruega'}),[(1000,1644,'@14.55,61.0')]),
    (box(11.9,60.5,16.6,63.2).intersection(NE['SWE']),Comeca({'Reino da Dinamarca'}),[(1000,1379,'@10.4,63.4')]),
    (Point(30.53,56.34).buffer(.5),{'Grão-Principado de Moscou'},[(840,1135,'@31.27,58.52'),(1136,1477,'República de Novgorod')]),   # Wikipedia: Velikiye Luki (de Novgorod)
    (box(29.5,56.85,30.8,57.4),{'Grão-Principado de Moscou'},[(840,1477,'República de Novgorod')]),
    # Argólida e Ática: em volta de Argos, a Moreia dos Paleólogos até 1460; a Ática, do ducado de Atenas até 1456. Wikipedia: Despotate of the Morea, Duchy of Athens
    (box(22.4,37.2,23.35,37.96),{'Império Otomano'},[(1430,1459,'@22.4,37.5')]),
    (box(23.55,37.6,24.1,38.2),{'Império Otomano'},[(1400,1455,'@23.32,38.32')]),
    (box(8.1,44.05,8.5,44.4),{'Coroa de Aragão','Espanha','Espanha (Coroas de Castela e Aragão)'},[(1142,1601,FIN)]),
    (Polygon([(15.6,37.8),(18.6,37.8),(18.6,43),(12.5,43),(12.5,39.6),(15.3,39.6),(15.3,38.9),(15.68,38.4),(15.61,38.2)]),{'Coroa de Aragão','Espanha','Espanha (Coroas de Castela e Aragão)'},[(1443,1502,'@14.25,40.85')]),   # lascas no reino de Nápoles
    (box(6.4,48.3,7.6,49.3),{'Reino da França'},[(840,1660,'@6.18,48.69')]),(box(5.6,48.9,6.4,49.6),{'Reino da França'},[(840,1551,'@6.18,49.12')]),
    (box(11.6,44.75,12.6,45.2),{'Estados Papais'},[(840,1597,'@11.79,45.07')]),
    (box(26.5,57.3,28.2,59.3),SUE,[(840,1557,'@26.35,59.35')]),
    (box(31,-27.2,33,-25),{'Reino de Mutapa'},[(840,1700,'@32.6,-27.2')]),
    (unary_union([box(-121,32.5,-118.2,34.3),box(-102.2,30.3,-100,31.8)]),{'Povos algonquinos do litoral (powhatans, narragansetts, abenakis e outros)','Colônias inglesas da América do Norte'},[(840,1700,'Povos indígenas')]),   # ilhas da Califórnia (chumash e tongvas) e oeste do Texas
    (box(-113,43.5,-110,46),{'Povos algonquinos do litoral (powhatans, narragansetts, abenakis e outros)','Colônias inglesas da América do Norte'},[(840,1700,'Shoshones')]),
    (box(7.3,50.5,8.1,51),{'Margraviato de Brandemburgo-Ansbach','Margraviato de Brandemburgo-Ansbach (com Kulmbach)'},[(1174,1740,'Condados de Sayn-Wittgenstein')]),
    (G.intersection(box(71,41.2,74,43)),{QUI},[(1685,1754,'@74.6,42.87')]),
    # San Juan (Navajos) e Pampa: vice-reinos de papel
    (box(-109.8,35.6,-107,37.6),{'Vice-Reino da Nova Espanha (Espanha)','Nova Espanha (Espanha)'},[(1598,1820,'Navajos')]),
    (box(-61.6,-34.4,-59.2,-32.2),{'Vice-Reino do Peru (Espanha)'},[(1550,1572,'Diaguitas, omaguacas, huarpes e outros povos')]),   # Santa Fé é de 1573
    # estepe cazaque: Horda de Ouro até 1427 e canato uzbeque de Abu'l-Khayr de 1428 até a morte dele (1468); em 1465-1467 o Canato Cazaque é só Talas e Chu. Wikipedia: Uzbek Khanate, Abu'l-Khayr Khan, Kazakh Khanate
    (box(44,37,92,57).difference(TAL.buffer(.01)),{CAZ,'Baixo Syr Darya (cazaques e caracalpaques)'},[(1000,1219,'Cumânia (confederação cumana)'),(1220,1241,'Império Mongol'),(1242,1427,'Horda de Ouro'),(1428,1467,UZB)]),
    (box(44,40,64,57),{'Grande Horda Nogai'},[(1000,1236,'Cumânia (confederação cumana)'),(1237,1241,'Império Mongol'),(1242,1439,'Horda de Ouro')]),   # a horda nogai só se separa por volta de 1440. Wikipedia: Nogai Horde
    (box(58,52,80,62),{'Canato de Sibir',"Canato de Tiumen (Abu'l-Khayr)",'Canato de Tiumen (Hajji Muhammad)'},[(1000,1241,'@66.0,61.0'),(1242,1419,'Horda de Ouro')]),   # Wikipedia: Khanate of Sibir
    # jurchéns Haixi (Hada, Hoifa, Ula e Yehe): só aparecem na fronteira Ming na década de 1520. Wikipedia: Haixi Jurchens
    (box(121,40,131,48),{f'{n} (jurchéns)' for n in ('Hada','Hoifa','Ula','Yehe')},[(1000,1519,'Tribos jurchéns')]),
    (box(44,37,92,57),{CAZ},[(1000,1464,AKS)]),   # o que sobra no norte da província de Zhambyl (Moiynkum) segue o vale do Chu até Kerei e Janibek (1465)
    # Garh Kundar (perto de Orchha e Jhansi) foi a sede dos bundelas do fim do século XIII até a mudança para Orchha, sob Rudra Pratap (1501-1531). Wikipedia: Garh Kundar, Orchha State
    (box(78.2,24.8,79.3,25.75),{'Sultanato de Délhi (dinastia Lodi)'},[(1347,1525,'@79.87,25.29')]),
    # Bahlul Lodi: dono do Punjab antes de ocupar Délhi em 1451. Wikipedia: Bahlul Khan Lodi
    (box(77.1,24,82,30.6),{'Sultanato de Délhi (dinastia Lodi)'},[(1431,1450,'Sultanato de Délhi (dinastia Sayyid)')]),
    (box(69,26,82,35),{'Sultanato de Délhi (dinastia Lodi)'},[(1431,1450,'Punjab (Bahlul Lodi)')]),
    # Cazã só se separa da Horda de Ouro em 1438. Wikipedia: Khanate of Kazan
    (box(40,50,60,62),{'Canato de Cazã'},[(1000,1235,'Bulgária do Volga'),(1236,1241,'Império Mongol'),(1242,1437,'Horda de Ouro')]),
    # baixo Volga e oeste da Bashkíria: restos dados a Moscou antes de Astracã (1556) e de Cazã (1552)
    (box(43,46.5,48.5,49.5),{'Grão-Principado de Moscou'},[(840,1546,'@47.5,47.2')]),
    (box(60,43,66.5,48),{'Grão-Principado de Moscou'},[(840,1546,'@67.7,47.8')]),   # Baikonur: segue a estepe
    (box(50.5,53.2,54.5,55.2),{'Grão-Principado de Moscou'},[(840,1546,'@55.3,55.2')]),
    # norte do atual Mali (Taghaza): os masufas; o Mali já tinha perdido Tombuctu em 1433. Wikipedia: Taghaza, Timbuktu
    (box(-9,22,-3,26),{'Império do Mali'},[(1400,1467,'Tribos mouras e árabes (Hodh e Azawad)')]),
    # Bengala: o sudeste segue o resto do sultanato entre 1415 e 1435. Wikipedia: Raja Ganesha, Jalaluddin Muhammad Shah
    (box(90,20.5,93,24.5),{'Sultanato de Bengala (dinastia Ilyas Shahi)'},[(1415,1435,'@90.0,24.0')]),
    (box(91.5,20.4,93.4,23.6),{'Reino de Toungoo (Birmânia)'},[(840,1429,'@93.1,20.0')]),
    # restos do Estado Borgonhês antes de Filipe, o Ousado, ter as terras (1363 e 1384): Lingen dos condes de Tecklenburg; a margem do Mosela é do Luxemburgo
    (box(7,52,8,52.8),{'Estado Borgonhês (Filipe, o Ousado)'},[(1139,1383,'Condado de Tecklenburg')]),
    (box(5.95,47.9,6.4,48.2),{'Estado Borgonhês (Filipe, o Ousado)'},[(840,1383,'@6.18,48.69')]),
    (box(5.25,47,5.6,47.7),{'Estado Borgonhês (Filipe, o Ousado)'},[(1350,1383,'@5.04,47.32')]),
    # Legnica: ducado próprio que prestou homenagem à Boêmia em 1329; nunca foi de Bolko de Świdnica. Wikipedia: Duchy of Legnica
    (Point(16.15,51.3).buffer(.21),{'Ducado de Świdnica-Jawor (Bolko II)'},[(1329,1367,'@17.03,51.1')]),
    # o Delfinado continuou à parte, do herdeiro Carlos, até ele virar rei em abril de 1364. Wikipedia: Dauphiné, Charles V of France
    (provincias(('FRA','Isère'),('FRA','Hautes-Alpes')),{'Reino da França'},[(1349,1363,'Delfinado (herdeiro da França)')]),
    # Ansbach e Kulmbach com o mesmo margrave, Frederico I de Brandemburgo, de 1420 a 1440. Wikipedia: Principality of Bayreuth
    (box(8.5,48.5,12.8,50.8),{ANS,'Margraviato de Brandemburgo-Kulmbach'},[(1420,1439,ANS+' (com Kulmbach)')]),
    # sudoeste da Sibéria: a parte da Horda que sobrou com Moscou no mapa do app antes do canato de Tiumen. Wikipedia: Khanate of Sibir, Golden Horde
    (box(59,50,80.5,60.5).difference(box(59,57.8,63.5,60.5)),{'Grão-Principado de Moscou'},[(840,1219,'Cumânia (confederação cumana)'),(1220,1241,'Império Mongol'),(1242,1419,'Horda de Ouro')]),
    # estepe do Dniestre ao Volga: a Horda ainda acampava nela até a morte de Edigu (1419). Wikipedia: Golden Horde, Edigu, Wild Fields
    (box(29,44,60,56),{'Campos Selvagens (estepe)'},[(1242,1419,'Horda de Ouro')]),
    # sudeste do Irã: os Aq Qoyunlu só chegam a Kerman em 1469; a costa de Minab era de Ormuz até os safávidas; o resto seguia quem tinha Kerman. Wikipedia: Aq Qoyunlu, Ormus, Kerman
    (box(56.55,25.4,57.9,27.6),{'Confederação Aq Qoyunlu','Qara Qoyunlu (Ovelha Negra)','Império Timúrida (Timur)','Império Timúrida (Shah Rukh)','Império Timúrida (Abu Said)','Pérsia central (timúrida Muhammad)'},[(1393,1502,'Reino de Ormuz')]),
    (box(55.5,25,63.5,32.2),{'Confederação Aq Qoyunlu'},[(1393,1468,'@57.08,30.28')]),
    # oeste da Geórgia: Mingrélia, Gúria e Abecásia só rompem com o rei em 1463. Wikipedia: Principality of Mingrelia, Guria, Abkhazia
    (box(39.6,41.4,43.2,43.8),{'Principado da Mingrélia','Principado da Gúria','Principado da Abecásia'},[(840,1462,'@42.7,42.27')]),
    # Itália: Piombino dos Appiani (1399), Cesena dos Malatesta (1378), Guastalla dos Torelli (1406), Massa dos Malaspina (1442), Mônaco dos Grimaldi (1297-1301, 1331-1357, 1397-1402 e desde 1419)
    (box(10.3,42.4,11,43.2),{'Senhorio de Piombino'},[(1116,1398,'República de Pisa')]),
    (box(10.5,44.7,10.85,45.05),{'Condado de Guastalla'},[(840,1405,'@10.63,44.7')]),
    (box(9.8,43.9,10.3,44.3),{'Marquesado de Massa e Carrara'},[(840,1441,'@10.49,43.93')]),
    (box(7.35,43.68,7.5,43.8),{'Mônaco'},[(840,1296,'@8.93,44.41'),(1301,1330,'@8.93,44.41'),(1357,1396,'@8.93,44.41'),(1402,1418,'@8.93,44.41')]),
    # Holstein só é ducado, do rei da Dinamarca, em 1474; até 1459, dos condes de Schauenburg. Wikipedia: Duchy of Holstein
    (box(8.5,53.3,11.4,54.6),{'Ducado de Holstein (Dinamarca)'},[(840,1459,'@9.9,54.2')]),
    (box(7.3,50.3,8.1,51),{'Margraviato de Brandemburgo-Ansbach','Margraviato de Brandemburgo-Ansbach (com Kulmbach)'},[(1174,1740,'Condados de Sayn-Wittgenstein')]),
    (box(10.8,49.6,12.4,50.6),{'Margraviato de Brandemburgo-Kulmbach'},[(840,1397,'@10.57,49.3')]),
    # planalto de Khorat com os khmers até c. 1374 (Cliopatria); Tak com Sukhothai. Wikipedia: Ayutthaya Kingdom, Sukhothai Kingdom
    (NE['THA'].intersection(box(101.2,13.9,105.8,18.6)).difference(box(101.2,17.3,101.9,18.6)),{'Reino de Ayutthaya (Sião)'},[(1000,1374,'@105.0,12.6')]),
    (NE['THA'].intersection(box(97.3,15.6,99.9,18)),{'Reino de Ayutthaya (Sião)'},[(1000,1374,'@99.71,17.01')]),
    # sobras de linha: Ilam com os atabeis do Luristão, a costa de Mocha a Adem com os rassúlidas (1229-1454), Ghat com os tuaregues, Serres com a Sérvia antes dos otomanos, o Dniestre médio com a Horda. Wikipedia: Atabegs of Luristan, Rasulid dynasty, Ghat, Serbian Empire
    (box(46,31.5,50.2,34.2),{'Yazd e Kerman (Muzafáridas)','Fars, Isfahan e Kerman (Muzafáridas)'},[(840,1392,'@48.35,33.49')]),
    (box(43.2,12.5,45.4,13.5),{'Sultanatos do Sul da Arábia'},[(1229,1453,'@44.02,13.58')]),
    (box(9.3,23.8,11.9,26.9),{'Tribos da Tripolitânia e da Cirenaica'},[(1000,1657,'Tuaregues')]),
    (box(22.5,40.6,25,42),{'Império Otomano'},[(840,1352,'@23.55,41.09')]),
    (box(28.2,47.5,29.6,48.4),{'Reino da Polônia'},[(1242,1361,'Horda de Ouro')]),
    # achados na conferência de 1325-1349
    (box(20.9,39.9,21.7,40.35),{'Império Otomano'},[(840,1384,'@21.27,40.52')]),   # ao sul de Kastoria: otomana só c. 1385
    (box(7.9,51.85,8.7,52.35),Comeca({'Condado de Berg'}),[(840,1345,'Estados menores do Sacro Império (condados, abadias, cidades e cavaleiros)')]),   # Ravensberg: condado próprio até 1346
    (box(15.6,46.0,16.6,46.45),{'Condado de Cilli'},[(840,1396,'@15.97,45.81')]),(box(14.7,45.9,15.6,46.6),{'Condado de Cilli'},[(840,1340,'@15.64,46.55')]),   # Krapina e Zagorje: aos Cilli em 1397; os senhores de Žovnek só são condes em 1341
    (box(6.8,46.3,7.35,46.75),{'Antiga Confederação Suíça'},[(840,1536,'Estados menores do Sacro Império (condados, abadias, cidades e cavaleiros)')]),   # Gruyères (até 1554) e Bulle (do bispo de Lausanne até 1536)
    (box(7.55,47.3,8.05,47.6),{'Antiga Confederação Suíça'},[(840,1399,'@7.36,47.36'),(1400,1500,'@7.59,47.56')]),   # Liestal: do bispo e, desde 1400, da cidade de Basileia, suíça em 1501
    (box(107,11.3,108.5,13),Comeca({'Đại Việt','Đại Ngu'}),[(840,1697,'@107.2,12.0')]),   # planalto de Đà Lạt
    (box(22,43.7,23.2,44.8),{'Império Búlgaro (João Alexandre)'},[(840,1330,'@23.32,42.7')]),
    (box(87,36.3,89.2,37.3),Comeca({'Kokonor'}),[(840,1636,'@88.0,35.0')]),   # Kunlun central, longe do lago
    (box(19.3,52.38,20.45,52.95),{'Reino da Polônia'},[(1350,1350,'Ducado da Masóvia')]),   # Płock: à Polônia com a morte de Boleslau III, em agosto de 1351
    (box(11.3,50.05,11.8,50.35),Comeca({'Margraviato de Brandemburgo-Ansbach','Margraviato de Brandemburgo-Kulmbach'}),[(840,1339,'Estados menores do Sacro Império (condados, abadias, cidades e cavaleiros)')]),   # Kulmbach: dos condes de Orlamünde até 1340
    # achados da leitura do mundo por cidade (leitura.py), 24/dez
    (box(60,30,100,53),{'Mogulistão','Mogulistão (Yunus Khan)'},[(1266,1346,'Canato de Chagatai')]),   # o Mogulistão nasce em 1347, com Tughlugh Timur. Wikipedia: Moghulistan
    (box(79,43.5,92,50.5).intersection(NE['CHN']),OIR,[(1207,1399,AKS)]),   # Dzungária e Beshbalik: dos chagataídas e depois do Mogulistão; os oirates só descem no século XV
    (box(79,45,90,50.9).intersection(NE['KAZ']),OIR,[(1207,1399,'@82.6,49.9')]),
    (box(80,45,100,56).difference(unary_union([NE['CHN'],NE['KAZ']])),OIR,[(1207,1367,'@106.9,47.9')]),   # Altai: dos Yuan até a queda da dinastia
    (Polygon([(2.78,50.66),(2.85,50.72),(3.05,50.78),(3.2,50.77),(3.3,50.6),(3.4,50.47),(3.3,50.33),(3.1,50.3),(2.95,50.33),(2.9,50.45),(2.85,50.58)]).intersection(NE['FRA']),Comeca({'Condado de Flandres','Flandres ('}),[(1304,1368,'Reino da França')]),   # Lille, Douai e Orchies: da coroa pela batalha de Mons-en-Pévèle e o tratado de Athis, de volta à Flandres em 1369. Wikipedia: Lille, Franco-Flemish War
    (box(20.2,37.55,21.05,38.52),Comeca({'Alta Baviera','Condado Palatino de Cefalônia'}),[(1325,1356,'Cefalônia e Zacinto (casa de Anjou)')]),   # João de Gravina toma as ilhas em 1325; Tocco só em 1357. Wikipedia: County Palatine of Cephalonia and Zakynthos
    (box(20.78,38.72,21.02,38.98),{'Cefalônia e Zacinto (Orsini)'},[(1206,1324,'@20.98,39.16')]),   # Vonitsa, em terra firme, do Épiro
    (Point(21.82,38.4).buffer(.16),{'República de Veneza'},[(1205,1293,'@20.98,39.16'),(1294,1377,'Lepanto (Anjou)'),(1378,1406,'@20.98,39.16')]),   # Lepanto: dote de Tamar a Filipe de Tarento em 1294; dos Spata por volta de 1378; veneziana só em 1407. Wikipedia: Nafpaktos
    (Polygon([(13.95,51.0),(14.55,51.0),(14.85,50.99),(15.0,50.97),(15.2,51.03),(15.4,51.1),(15.35,51.25),(15.2,51.42),(14.8,51.5),(14.1,51.45),(13.95,51.3)]).intersection(NE['DEU'].union(NE['POL'])),Comeca({'Reino da Boêmia','Ducados de Świdnica','Ducados da Silésia'}),[(1253,1318,'@13.4,52.5')]),   # Alta Lusácia (Bautzen e Görlitz): dos ascânios de Brandemburgo. Wikipedia: Upper Lusatia
    (box(20.5,38.52,21.02,38.98),Comeca({'Alta Baviera','Condado Palatino de Cefalônia'}),[(1206,1330,'@20.98,39.16'),(1331,1361,'Lêucade (Brienne e Zorzi)')]),   # Lêucade: do Épiro até Gualtério de Brienne (1331), dos Zorzi em 1355, dos Tocco em 1362. Wikipedia: Lefkada
    (box(33.7,34.9,34.2,35.3),{'Famagusta (Gênova)'},[(1192,1372,'@33.36,35.17')]),   # tomada em outubro de 1373
    (box(-5.2,48.1,-4.2,48.7),{'Brest (Inglaterra)'},[(840,1341,'@-2.76,47.66')]),   # guarnição inglesa só desde 1342
    (Point(-2.0,55.77).buffer(.13),{'Reino da Inglaterra'},[(1018,1295,'@-3.19,55.95'),(1318,1332,'@-3.19,55.95')]),   # Berwick: retomada por Roberto I em abril de 1318, perdida em 1333
    (box(-3.6,54.98,-3.2,55.25),{'Reino da Inglaterra'},[(1018,1295,'@-3.19,55.95'),(1314,1332,'@-3.19,55.95')]),   # Lochmaben e Annandale: escocesas depois de Bannockburn
    (box(11.05,42.36,11.4,42.52),Comeca({'Coroa de Aragão','Espanha'}),[(840,1554,'@11.11,42.76')]),   # Orbetello: de Siena e senhores vizinhos; espanhol só com o Estado dos Presídios (1557). Wikipedia: Orbetello, State of the Presidi
    (box(10.05,42.68,10.48,42.9),Comeca({'Coroa de Aragão','Espanha'}),[(1007,1602,'@10.32,42.81')]),   # Porto Longone (Elba): de Pisa e de Piombino; fortaleza espanhola de 1603
    (box(8.1,40.45,8.45,40.72),Comeca({'Coroa de Aragão'}),[(1102,1353,'Alghero (Doria)')]),   # tomada por Pedro IV em 1353-1354. Wikipedia: Alghero
    (Point(12.43,50.99).buffer(.17),Comeca({'Landgraviato da Turíngia'}),[(1382,1481,'@12.37,51.34')]),   # Altenburg e o Osterland ficaram com o ramo de Meissen nas partilhas de 1382 e 1445. Wikipedia: Division of Altenburg
    (box(91.4,21.9,92.4,22.95),Comeca({'Sultanato de Bengala'}),[(1204,1339,'@91.28,23.83'),(1340,1351,'@90.6,23.65')]),   # Chittagong: tomada por Fakhruddin, de Sonargaon, em 1340; de Ilyas Shah em 1352. Wikipedia: History of Chittagong
    (box(72.5,14.5,81,21.5),{'Sultanato Bahmânida'},[(969,1311,'Kadambas de Goa'),(1312,1346,'@77.21,28.65')]),   # Goa: dos kadambas até Malik Kafur, sob Délhi desde 1312; o sultanato é de agosto de 1347. Wikipedia: Goa, Kadambas of Goa
    (Point(34.75,-20.15).buffer(.3),{'Povos bantos'},[(1180,1504,'Sultanato de Kilwa')]),   # Sofala. Wikipedia: Sofala, Kilwa Sultanate
    (Point(7.36,49.25).buffer(.2),Comeca({'Alta Baviera','Eleitorado do Palatinado','Baviera'}),[(1190,1393,'Estados menores do Sacro Império (condados, abadias, cidades e cavaleiros)')]),   # condado próprio até 1394. Wikipedia: County of Zweibrücken
    (Point(38.78,55.08).buffer(.22),Comeca({'Grão-Principado de Riaz'}),[(1301,1520,'@37.6,55.75')]),   # Kolomna: de Moscou desde 1301. Wikipedia: Kolomna
    (box(28.2,11.9,31.5,15.6).intersection(NE['SDN']),{'Sultanato Funje','Reino de Alódia (Soba)'},[(1000,1699,'Cordofão (chefias locais)')]),   # os funjes só chegam no começo do século XVIII. Wikipedia: Kordofan, Alodia
    (box(57.0,36.2,64.2,39.2).intersection(NE['TKM']),{'Tribos turcomanas'},[(1256,1335,'@59.61,36.29')]),   # Merv, Nisa e Sarakhs: dos ilcãs. Wikipedia: Merv
    (box(60.5,36.2,64.2,38.6).intersection(NE['TKM']),{'Tribos turcomanas'},[(1344,1394,'@62.2,34.35')]),   # Merv: dos Kart de Herat e, com Herat, de Timur
    (box(26.5,42.5,29.8,45.5),{'Despotado da Dobruja'},[(840,1339,'@25.64,43.08')]),   # Balik só aparece por volta de 1340. Wikipedia: Despotate of Dobruja
    (Point(19.2,41.93).buffer(.12),{'República de Veneza'},[(1186,1404,'@19.3,42.44')]),   # Ulcinj: da Sérvia e dos Balšić até 1405
    (box(5.95,51.15,6.35,51.6),Comeca({'Flandres','Condado de Flandres'}),[(1096,1344,'@5.91,51.98')]),   # Venlo: de Gueldres
    (Point(10.63,44.7).buffer(.4).intersection(box(10.2,44.2,10.85,45.0)),{'Estados Papais'},[(1325,1325,'Comuna de Reggio')]),   # anexada pelo legado em 1326. Wikipedia: Reggio Emilia
    (Point(9.69,45.36).buffer(.12),Comeca({'Senhorio de Milão'}),[(1185,1334,'Comuna de Crema')]),   # Wikipedia: Crema, Lombardy
    (box(7.9,44.7,8.45,45.08),{'Comuna de Asti'},[(1314,1338,'@7.55,44.39')]),   # deu-se a Roberto de Nápoles em 1314, retomada em 1339. Wikipedia: Asti
    (box(112.3,-8.6,114.7,-6.8),{'Reino de Kediri'},[(1042,1135,'Reino de Janggala')]),   # Airlangga partiu o reino por volta de 1042; Kediri o reuniu por volta de 1136. Wikipedia: Janggala
    (provincias(('ITA','Pavia')),Comeca({'Senhorio de Milão','Comuna de Milão'}),[(1085,1314,'Comuna de Pavia')]),   # rival de Milão, dos Langosco e dos Beccaria até os Visconti a tomarem em outubro de 1315. Wikipedia: Pavia
    (provincias(('ITA','Sondrio')).union(box(8.75,45.8,9.2,46.18).intersection(NE['CHE'])),Comeca({'Senhorio de Milão','Comuna de Milão'}),[(1100,1334,'@9.08,45.81')]),   # Valtellina e Lugano: de Como até Azzone Visconti (1335). Wikipedia: Valtellina, Lugano
    (box(10.8,44.75,11.3,45.02),{'Condado de Mirandola'},[(1000,1310,'@10.93,44.65')]),   # Mirandola: de Módena até Henrique VII a dar aos Pico em 1311. Wikipedia: Duchy of Mirandola
    (provincias(('FRA','Lot-et-Garonne')),{'Reino da França'},[(1279,1323,'@-.58,44.84')]),   # Agenais: do duque da Guiena pelo tratado de Amiens (1279) até a guerra de Saint-Sardos (1324). Wikipedia: Agenais, War of Saint-Sardos
    (Point(-.03,44.58).buffer(.17),{'Reino da França'},[(1254,1323,'@-.58,44.84')]),   # La Réole. Wikipedia: La Réole
    (box(11.55,45.88,12.6,46.7),{'Senhorio de Verona e Vicenza (Della Scala)'},[(1260,1282,'Estados menores do Sacro Império (condados, abadias, cidades e cavaleiros)'),(1283,1311,'Senhorio de Treviso (Da Camino)'),(1312,1320,'Estados menores do Sacro Império (condados, abadias, cidades e cavaleiros)')]),   # Belluno e Feltre: dos Da Camino até 1312, dos bispos até Cangrande as tomar em 1321 e 1322. Wikipedia: Belluno, Feltre, Da Camino
    # Schleswig: ducado à parte, dos descendentes do rei Abel, até a linha acabar em 1375; em 1326-1329 de Gerardo III de Holstein; antes de 1254, dentro da Dinamarca. Limite no Eider. Wikipedia: Duchy of Schleswig
    (Polygon([(8.0,54.25),(8.8,54.27),(8.98,54.315),(9.08,54.365),(9.3,54.30),(9.5,54.27),(9.66,54.31),(9.9,54.36),(10.1,54.37),(10.2,54.45),(10.6,54.6),(10.6,55.6),(8.0,55.6)]),{'Schleswig e Holstein (condes de Holstein)'},[(840,1253,'@10.2,56.15'),(1254,1325,'Ducado de Schleswig'),(1330,1374,'Ducado de Schleswig')]),
    (box(6.0,46.15,7.3,47.0),{'Baronia de Vaud (Catarina de Saboia)'},[(1033,1206,'Estados menores do Sacro Império (condados, abadias, cidades e cavaleiros)'),(1207,1285,'@5.92,45.57')]),   # Vaud: do próprio conde de Saboia até a partilha de janeiro de 1286. Wikipedia: Barony of Vaud
    (unary_union([box(113.8,22.1,114.5,22.6),box(118.1,24.3,118.6,24.6)]),Comeca({'Império Yuan','Império Mongol'}),[(1127,1278,'Dinastia Song (sul)')]),   # Hong Kong e Quemoy seguem Cantão e Xiamen
    (box(14.9,46.05,15.75,46.5),Comeca({'Terras dos Habsburgo','Condado de Cilli'}),[(1000,1340,'@15.44,47.07')]),   # Celje: com a Estíria; condado próprio só em 1341. Wikipedia: Counts of Celje
    (Point(6.55,46.34).buffer(.28).intersection(NE['FRA']),{'Condado de Genebra'},[(1040,1400,'@5.92,45.57')]),   # Thonon e o Chablais: dos condes de Saboia
    (box(34.9,44.7,35.8,45.3),{'Gazária (colônias genovesas)'},[(840,1265,'@34.5,45.3')]),   # Caffa: os genoveses chegam por volta de 1266. Wikipedia: Feodosia, Gazaria (Genoese colonies)
    # Song contra Yuan: Xiangyang rendida em março de 1273; Ezhou, Jiangling e Jiankang (Nanjing) em 1275; Diaoyucheng e a região de Chongqing resistiram até janeiro de 1279
    (Point(112.1,32.0).buffer(.7),{'Dinastia Song (sul)'},[(1273,1274,'Império Yuan')]),
    (unary_union([provincias(('CHN','Hubei')),Polygon([(116.2,30.0),(117.0,30.3),(118.0,31.0),(119.2,31.5),(119.3,32.15),(118.6,32.3),(117.9,31.6),(116.8,30.8),(116.0,30.5)])]),{'Dinastia Song (sul)'},[(1275,1275,'Império Yuan')]),
    (Point(106.6,29.8).buffer(.8),{'Império Yuan'},[(1276,1278,'Dinastia Song (sul)')]),
    (box(20.9,55.3,21.6,56.0),{'Estado da Ordem Teutônica'},[(840,1251,'@21.57,56.6'),(1252,1327,'@25.27,57.31')]),   # Memel (Klaipėda): do ramo da Livônia até 1328. Wikipedia: Memel Castle
    (Point(46.3,60.76).buffer(1.3),Comeca({'Grão-Principado de Moscou','Grão-Principado de Vladimir','Principado de Moscou'}),[(1218,1327,'@39.42,57.19')]),   # Ústiug: dos príncipes de Rostov até Moscou a anexar em 1328. Wikipedia: Veliky Ustyug
    (Point(105.85,14.95).buffer(.8),{'Principados laos (Muang Sua e Muang Phuan)'},[(840,1352,'@104.92,11.56')]),   # Champasak: khmer até Lan Xang (1353)
    (Point(10.73,44.8).buffer(.3),{'Senhorio de Novellara e Bagnolo (Gonzaga)','Condado de Novellara e Bagnolo'},[(840,1370,'@10.63,44.7')]),   # Novellara e Bagnolo: dos Gonzaga só depois de Feltrino vender Reggio (1371)
    (Point(12.9,43.9).buffer(.35),{'Senhorio de Pesaro (Malatesta)'},[(840,1284,'Estados Papais')]),   # Pesaro: dos Malatesta desde 1285. Wikipedia: Pesaro
    # pedaços soltos dos Habsburgo (linhas de 1560 em diante) em terra de outros
    (Point(12.6,35.5).buffer(.25),Comeca({'Terras dos Habsburgo','Tirol','Áustria Interior','Monarquia de Habsburgo'}),[(840,1840,'@14.0,37.5')]),   # Lampedusa: do reino da Sicília
    (box(10.0,44.05,10.65,44.45),Comeca({'Terras dos Habsburgo','Tirol','Áustria Interior','Monarquia de Habsburgo'}),[(840,1796,'Estados menores do Sacro Império (condados, abadias, cidades e cavaleiros)')]),   # Lunigiana: feudos imperiais dos Malaspina
    (box(15.3,44.4,15.75,45.05),Comeca({'Terras dos Habsburgo','Tirol','Áustria Interior','Monarquia de Habsburgo'}),[(840,1526,'@16.0,45.8'),(1550,1688,'@16.3,44.6')]),   # Lika: da Croácia húngara; otomana de 1527 a 1689
    (box(14.9,45.55,15.6,46.05),Comeca({'Terras dos Habsburgo','Tirol','Áustria Interior','Monarquia de Habsburgo'}),[(840,1276,'@14.5,46.05'),(1277,1373,'Condado de Gorízia')]),   # marca víndica e Metlika. Wikipedia: White Carniola, Windic March
    (box(13.7,45.0,14.25,45.4),Comeca({'Terras dos Habsburgo','Tirol','Áustria Interior','Monarquia de Habsburgo'}),[(840,1185,'@13.6,45.3'),(1186,1373,'Condado de Gorízia')]),   # Pazin. Wikipedia: Margraviate of Istria, Pazin
    (box(13.2,46.3,14.0,46.65),Comeca({'Terras dos Habsburgo','Tirol','Áustria Interior','Monarquia de Habsburgo'}),[(1007,1758,'Principado-Bispado de Bamberg')]),   # Tarvisio e Villach. Wikipedia: Tarvisio, Villach
    (box(13.15,45.65,13.62,46.0),Comeca({'Terras dos Habsburgo','Tirol','Áustria Interior','Monarquia de Habsburgo'}),[(1077,1419,'Patriarcado de Aquileia'),(1420,1510,'República de Veneza')]),   # Monfalcone e Gradisca
    (box(15.7,46.3,16.35,46.85),Comeca({'Terras dos Habsburgo','Tirol','Áustria Interior','Monarquia de Habsburgo'}),[(840,1525,'@15.45,47.07')]),   # Radkersburg: Estíria
    (box(14.3,51.95,14.95,52.35),Comeca({'Terras dos Habsburgo','Tirol','Áustria Interior','Monarquia de Habsburgo'}),[(840,1525,'@14.14,51.87')]),   # Fürstenberg (Oder): Baixa Lusácia
    (box(10.4,45.6,10.8,46.0),Comeca({'Terras dos Habsburgo','Tirol','Áustria Interior','Monarquia de Habsburgo'}),[(840,1525,'@11.12,46.07')]),   # Riva e Ledro: Trento
    (box(12.2,47.35,12.9,47.72),Comeca({'Terras dos Habsburgo','Tirol','Áustria Interior','Monarquia de Habsburgo'}),[(840,1503,'@12.1,47.85')]),   # Kitzbühel: Baviera até 1504
    (Point(26.75,37.75).buffer(.35),Comeca({'Império Otomano'}),[(840,1345,'@26.3,39.2'),(1346,1474,'@26.05,38.4')]),   # Samos: bizantina e dos genoveses de Quios. Wikipedia: Samos
    (box(39.8,42.6,41.8,43.9),Comeca({'Reino da Geórgia'}),[(1259,1329,'@42.7,42.25')]),   # Abkházia: Imereti, separada da Geórgia
    (box(35.2,55.0,36.7,56.0),{'Principado de Smolensk'},[(1303,1404,'@37.6,55.75')]),   # Mozhaysk: de Moscou desde 1303
    (box(31.5,45.9,36,47.9),Comeca({'Império Otomano'}),[(840,1474,'@34.1,45.3')]),   # Kakhovka e Perekop: da Horda e da Crimeia; os otomanos só chegam ao mar Negro do norte em 1475
    # São Galo, Toggenburg e Appenzell: Appenzell aliada dos suíços desde 1411, São Galo desde 1451-1454; Rapperswil dos Habsburgo de 1354 a 1457. Wikipedia: Appenzell Wars, Princely Abbey of Saint Gall, Rapperswil
    (provincias(('CHE','Appenzell Ausserrhoden'),('CHE','Appenzell Innerrhoden')),{'Antiga Confederação Suíça'},[(840,1410,'Estados menores do Sacro Império (condados, abadias, cidades e cavaleiros)')]),
    (Point(8.82,47.23).buffer(.1),{'Antiga Confederação Suíça'},[(1354,1457,'@8.73,47.5')]),
    (box(8.7,46.8,9.75,47.65).difference(provincias(('CHE','Glarus'),('CHE','Schwyz'),('CHE','Zürich'),('CHE','Uri')).buffer(.004)),{'Antiga Confederação Suíça'},[(840,1410,'Estados menores do Sacro Império (condados, abadias, cidades e cavaleiros)')]),(box(8.7,46.8,9.75,47.65).difference(provincias(('CHE','Glarus'),('CHE','Schwyz'),('CHE','Zürich'),('CHE','Uri'),('CHE','Appenzell Ausserrhoden'),('CHE','Appenzell Innerrhoden')).buffer(.01)),{'Antiga Confederação Suíça'},[(1411,1450,'Estados menores do Sacro Império (condados, abadias, cidades e cavaleiros)')]),
    (box(10.1,48.2,10.65,48.6),Comeca({'Cidade Livre Imperial de Ulm','Terras dos Habsburgo'}),[(1181,1300,'Estados menores do Sacro Império (condados, abadias, cidades e cavaleiros)')]),   # Burgau: margraves da casa de Berg até 1301. Wikipedia: Margraviate of Burgau
    (box(10.4,51.4,10.78,51.63),{'Condado de Schwarzburg','Marca de Brandemburgo (dinastia ascânia)','Marca de Brandemburgo (Wittelsbach)','Eleitorado de Brandemburgo'},[(1180,1593,'Estados menores do Sacro Império (condados, abadias, cidades e cavaleiros)')]),   # Hohnstein (Klettenberg, Lohra). Wikipedia: County of Hohenstein
    (Point(35.85,35.52).buffer(.17).union(Point(35.93,35.36).buffer(.1)),{'Principado de Antioquia'},[(1188,1259,'@37.16,36.2')]),   # Latakia e Jabala: tomadas por Saladino em julho de 1188, de Alepo até os francos voltarem em 1260. Wikipedia: Latakia, Siege of Laodicea (1188)
    (box(24.2,41.5,28.2,42.55),Comeca({'Império Búlgaro'}),[(1197,1203,'@28.4,41.3')]),   # Trácia do norte: bizantina até a Quarta Cruzada. Wikipedia: Kaloyan of Bulgaria, Duchy of Philippopolis
    (box(18.9,49.6,19.8,50.35),{'Ducado de Oświęcim'},[(840,1178,'@19.94,50.06'),(1179,1314,'Ducados da Silésia (Piastas)')]),   # Oświęcim: dos piastas da Silésia desde 1179; ducado próprio em 1315. Wikipedia: Duchy of Oświęcim
    (box(10.2,53.2,11.2,54.0),{'Ducado de Saxe-Lauenburgo'},[(1143,1226,'@10.0,53.95')]),   # Ratzeburg e Lauenburg: com o Holstein (Alberto de Orlamünde) até Bornhöved (1227), quando passam aos ascânios. Wikipedia: Ratzeburg, Saxe-Lauenburg
    # 'Império Mongol' que sobrava do mapa mais novo antes da conquista de cada região. Wikipedia: Mongol conquest of Western Xia, Mongol conquest of the Song dynasty, Mongol invasion of Volga Bulgaria, Mongol invasion of Kievan Rus'
    (box(104,23,109,26),Comeca({'Império Mongol'}),[(840,1275,'@108.37,22.82')]),
    (box(104,27.5,106.5,28.8),Comeca({'Império Mongol'}),[(840,1274,'@106.55,29.56')]),
    (box(99.4,35,104.6,38.4),Comeca({'Império Mongol'}),[(1136,1226,'@106.27,38.47')]),   # Xining e Linxia: Xia Ocidental até 1227
    (box(38,52.8,39.3,53.4),Comeca({'Império Mongol'}),[(840,1236,'@39.74,54.62')]),
    (box(40.3,51.4,45.3,54.4),Comeca({'Império Mongol'}),[(840,1236,'@46.0,50.5')]),
    (box(63,57.8,81,60.8),Comeca({'Império Mongol'}),[(840,1219,'@78.0,62.0')]),
    (box(24.7,47.5,26.2,48.9),Comeca({'Império Mongol'}),[(840,1240,'@25.0,49.0')]),
    # o Palatinado só é dos Wittelsbach desde 1214. Wikipedia: Electoral Palatinate, Conrad of Hohenstaufen
    (box(6.9,48.85,9.1,50.25),Comeca({'Ducado da Baviera'}),[(919,1213,'Palatinado Renano')]),
    (box(18.5,51.4,23.4,54.0),{'Ducado da Masóvia'},[(840,1137,'@16.93,52.41')]),   # ducado só no testamento de Boleslau III (1138). Wikipedia: Duchy of Masovia
    (box(35,51.5,46,57),{'Grão-Principado de Riazã'},[(840,1128,'@31.3,51.5')]),   # Murom e Riazã: de Chernigov até 1127-1129. Wikipedia: Principality of Ryazan, Principality of Murom
    (box(38,54,46,57),{'Principado de Murom'},[(840,1126,'@31.3,51.5')]),
    (box(6.7,44.1,8.0,45.0),Comeca({'Marquesado de Saluzzo'}),[(840,1091,'@7.68,45.07'),(1092,1141,'Estados menores do Sacro Império (condados, abadias, cidades e cavaleiros)')]),   # Manfredo I, desde 1142. Wikipedia: Marquisate of Saluzzo
    (box(9.8,48.4,11.0,49.3),{'Principados de Oettingen'},[(1138,1146,'Estados menores do Sacro Império (condados, abadias, cidades e cavaleiros)')]),   # Wikipedia: House of Oettingen-Wallerstein
    (box(107.3,13.2,109.6,16.4),{'Champa'},[(1145,1148,'Champa (ocupação khmer)')]),   # Vijaya tomada por Suryavarman II em 1145, retomada em 1149. Wikipedia: Vijaya (Champa), Jaya Harivarman I
    (box(112.3,-8.6,114.7,-6.8),{'Reino de Kediri'},[(1045,1135,'Reino de Janggala')]),   # o leste de Java separado por Airlangga até Jayabaya o reunir. Wikipedia: Janggala
    (Point(44.42,32.48).buffer(.6),Comeca({'Império Seljúcida','Sultanato Seljúcida do Iraque'}),[(1101,1107,'Hillah (Banu Mazyad)')]),   # Sadaqa fundou Hillah em 1101 e morreu em março de 1108. Wikipedia: Banu Mazyad
    (box(96,28,104.7,35.05),Comeca({'Império Mongol'}),[(840,1239,'@97.5,31.2')]),   # Kham e Amdo: sem mongóis antes de 1240. Wikipedia: Mongol invasions of Tibet
    (box(55.9,22,60,26.7),{'Reino de Ormuz'},[(840,1261,'@57.3,21.5')]),   # a costa de Omã só com Mahmud Qalhati, por volta de 1262. Wikipedia: Kingdom of Hormuz
    (box(12,45.7,14,47.3),{'Condado de Gorízia'},[(840,1116,'@14.3,46.62')]),   # condes desde 1117. Wikipedia: County of Gorizia
    (box(11.9,51.4,13.9,52.4),Comeca({'Eleitorado da Saxônia (asc','Ducado da Saxônia (asc','Principado de Anhalt'}),[(840,1137,'@13.5,51.15')]),   # Wittenberg: marca do leste, antes dos ascânios
    (box(45,36,48,38.2),{'Maragheh (ahmadilis)'},[(840,1121,'@46.3,38.07')]),   # Wikipedia: Ahmadilis
    (box(29,52.5,37.5,57.2),{'Principado de Smolensk'},[(840,1124,'@31.5,50.07')]),   # de quem tinha Pereiaslavl, até Rostislau (1125). Wikipedia: Principality of Smolensk
    (box(9.6,42.3,12.5,44.4),Comeca({'República de Florença','República de Siena'}),[(840,1114,'@11.25,43.77')]),   # Toscana dos marqueses até a morte de Matilde (1115)
    (box(98,25.5,103.9,29),Comeca({'Império Mongol'}),[(840,1252,'@100.2,25.65')]),   # noroeste de Yunnan: de Dali até 1253
    (box(121,29,123,31),Comeca({'Império Mongol'}),[(840,1275,'@120.15,30.25')]),   # Zhoushan: dos Song
    (box(31.5,56.3,34.6,59),{'Grão-Principado de Moscou'},[(840,1246,'@31.27,58.52')]),   # Torzhok e Bezhetsk: de Novgorod. Wikipedia: Torzhok, Novgorod Republic
    (box(42,53.3,46.5,54.4),{'Grão-Principado de Moscou'},[(840,1236,'@46.0,50.5')]),   # Mordóvia: fora de Vladimir
    (box(-8.2,37.6,-4.5,39.9),{'Badajoz (Banu Wazir e outros)'},[(840,1143,'@-6.37,39.47')]),   # Banu Wazir só na revolta de 1144: antes, o governo de Cáceres (almorávidas, taifa)
    (box(38,33.5,46,38.5),{'Mosul (zênguidas)'},[(840,1126,'@43.13,36.35')]),   # Zengi só recebe Mossul em 1127: antes, o mesmo governo da cidade
    (box(11,52.8,14.5,54.7),{'Senhorio de Mecklemburgo'},[(840,1166,'@11.6,53.8')]),   # Pribislau só recebe a terra em 1167: antes, dos obotritas
    (box(15.5,52.6,17.8,53.7),{'Polônia (Boleslau III, o Boca-Torta)'},[(1138,1149,'@16.93,52.41')]),   # norte da Grande Polônia: Boleslau III morreu em outubro de 1138
    (Point(-5.17,36.74).buffer(.28),Comeca({'Taifa de Granada'}),[(1065,1090,'@-5.98,37.39')]),   # Ronda: de Sevilha desde 1065. Wikipedia: Taifa of Ronda
    (Point(.52,40.85).buffer(.42).intersection(provincias(('ESP','Tarragona'),('ESP','Castellón'),('ESP','Teruel'))),Comeca({'Taifa de Lérida (al-Muzaffar)'}),[(1060,1080,'@-0.88,41.65')]),   # Tortosa: de Saragoça de 1060 até a partilha de 1081. Wikipedia: Taifa of Tortosa
    (box(12.21,44.05,12.6,44.36),{'República de Veneza'},[(1441,1462,'@12.24,44.1')]),(box(12.1,44.05,12.21,44.36),{'República de Veneza'},[(1441,1462,'@12.04,44.22')]),   # Cervia: dos Malatesta de Cesena até Veneza a comprar em 1463; Forlì, dos Ordelaffi. Wikipedia: Cervia
    # Abruzos: dos condes normandos e locais até Rogério II os tomar em 1140; antes de c. 1060, do ducado de Espoleto e do Império. Wikipedia: County of Loritello, Abruzzo
    (provincias(('ITA',"L'Aquila"),('ITA','Teramo'),('ITA','Pescara'),('ITA','Chieti')),Comeca({'Condado da Sicília','Normandos na Sicília','Ducado da Apúlia','Condado da Apúlia'}),[(840,1060,'@13.57,42.85'),(1061,1139,'Abruzos (condes normandos e locais)')]),
    # corredor de Gansu: Dunhuang do circuito de Guiyi (851-1036) e Liangzhou dos tibetanos (até 1032), depois do Xia até os mongóis (1226 e 1227). Wikipedia: Guiyi Circuit, Wuwei, Western Xia
    (box(92,38.5,97.3,42.8).intersection(provincias(('CHN','Gansu'))),{'Império Mongol','Kokonor (mongóis)','Kokonor (tibetanos e mongóis locais)'},[(851,1035,'Circuito de Guiyi (Dunhuang)'),(1036,1226,'@100.45,38.93')]),
    (unary_union([Point(102.64,37.93).buffer(.95),Point(103.2,37.2).buffer(.6)]).intersection(provincias(('CHN','Gansu'))),{'Império Mongol','Kokonor (mongóis)','Kokonor (tibetanos e mongóis locais)'},[(861,905,'Circuito de Guiyi (Dunhuang)'),(906,1031,'Liangzhou (tibetanos)'),(1032,1225,'@100.45,38.93')]),
    (box(-5.45,35.8,-5.2,35.95),Comeca({'Ceuta e Tânger'}),[(931,1012,'Califado de Córdoba'),(1013,1060,'Ceuta e Tânger (hamúdidas)')]),   # a cidade de Ceuta: do califado de 931 aos hamúdidas. Wikipedia: Ceuta, Taifa of Ceuta
    (Point(75.99,39.47).buffer(.9),{'Reino de Khotan'},[(840,1005,'@71.37,42.9')]),   # Kashgar: dos caracânidas. Wikipedia: Kashgar, Kara-Khanid Khanate
    (box(12.4,42.45,13.3,43.05),{'Comuna de Perugia'},[(840,1197,'Sacro Império Romano')]),   # Espoleto: ducado do Império até 1198. Wikipedia: Duchy of Spoleto
    (box(24.8,56.2,26.6,57),{'Principado de Koknese'},[(840,1179,'@25.27,57.31')]),(box(25.1,56.4,26,56.85),Comeca({'Lituânia (duques','Lituanos'}),[(840,1179,'@25.27,57.31')]),   # Koknese só é principado no fim do século XII: terra latgália. Wikipedia: Principality of Koknese
    (box(104.5,35.3,108.6,38.6),Comeca({'Dinastia Liao','Dinastia Jin'}),[(840,1126,'@106.3,38.5')]),   # sul de Ningxia: do Xia. Wikipedia: Western Xia
    (box(92.7,23.5,95,26),Comeca({'Reino das Ilhas','Reino de Man e'}),[(840,1124,'Reino de Manipur')]),
    # pedaços soltos achados com pedacos.py (30/dez): terra que o mapa de baixo dava ao dono de séculos depois
    (box(16.4,38.7,17.4,39.6),ARAG,[(840,1136,'@16.6,38.9')]),(box(13.4,41.3,14.1,41.9),ARAG,[(840,1136,'@14.21,41.11')]),(box(12.8,42.0,13.5,42.8),ARAG,[(840,1136,'@12.74,42.73')]),   # Crotone, vale do Liri e Rieti
    (box(8.0,44.1,8.45,44.45),ARAG,[(840,1136,ESM)]),   # Finale: dos marqueses aleramicos
    (box(3.6,43.4,4.1,43.85),ARAG,[(840,1203,'Reino da França')]),   # Montpellier: de Aragão só com o casamento de 1204. Wikipedia: Lordship of Montpellier
    (NE['FRA'].intersection(Polygon([(2.62,42.95),(3.25,42.95),(3.25,42.42),(2.85,42.42),(2.62,42.55)])),ARAG,[(840,1171,'Condado do Rossilhão')]),   # Perpignan e Elne: conde próprio até o testamento de 1172. Wikipedia: County of Roussillon
    (NE['FRA'].intersection(box(1.6,42.3,2.95,42.95)),ARAG,[(840,1136,'@2.82,41.98')]),   # Cerdanha, Conflent e Vallespir: dos condes de Barcelona, Cerdanha e Besalú
    (box(.9,41.3,1.5,41.85),ARAG,[(840,1136,'@1.62,41.58')]),   # Segarra: catalã
    (box(-1.5,39.8,.3,40.75),Comeca(ARAG|{'Império Almorávida (Yusuf'}),[(840,1168,'@-1.44,40.41')]),   # serras de Teruel: de Aragão desde 1169. Wikipedia: Teruel, Taifa of Albarracín
    (box(2.6,41.9,3.4,42.55),Comeca({'Leão e Castela','Reino de Castela','Coroa de Castela'}),[(840,1249,'@2.82,41.98')]),   # Empúries e Roses: catalãs
    # Sardenha: os quatro juizados. Wikipedia: Sardinian medieval kingdoms, Giudicato of Logudoro, Giudicato of Gallura, Giudicato of Cagliari
    (box(9.0,40.2,9.95,41.4),SARD,[(840,1287,'Juizado de Gallura')]),(box(8.0,40.2,9.0,41.2),SARD,[(840,1258,'Juizado de Torres')]),(box(8.2,38.7,9.95,40.2),SARD,[(840,1257,'Juizado de Cagliari')]),
    (box(8.0,38.7,9.95,41.4),{'Julgado de Arborea'},[(840,1420,'Juizado de Arborea')]),
    # Cuneo e Mondovì: da marca de Turim até a morte de Adelaide (1091); depois dos Del Vasto e de Saluzzo; os Anjou da Provença só em 1259 e a Saboia só em 1382. Wikipedia: Cuneo, March of Turin, Marquisate of Saluzzo
    (NE['ITA'].intersection(box(6.8,44.15,8.4,44.7)),Comeca({'Condado da Provença'}),[(840,1091,'@7.68,45.07'),(1092,1258,'@7.49,44.645')]),
    (NE['ITA'].intersection(box(7.3,44.15,8.4,44.65)),Comeca({'Condado de Saboia'}),[(1092,1258,'@7.49,44.645'),(1259,1381,ESM)]),
    (box(9.2,44.3,10.4,45.08),Comeca({'Comuna de Milão','Senhorio de Milão'}),[(840,1312,'@9.69,45.05')]),   # Bobbio e o sul do Pó: de Piacenza até os Visconti (1313). Wikipedia: Piacenza, Bobbio
    (box(11.0,44.3,12.6,45.2),Comeca({'Marquesado de Ferrara','Estados Papais'}),[(840,1083,'@10.92,44.65'),(1101,1114,'@10.92,44.65')]),   # Ferrara: dos Canossa até a morte de Matilde, menos a revolta de 1084-1101. Wikipedia: Ferrara, Matilda of Tuscany
    (box(12.2,44.05,12.6,44.36),{'República de Veneza'},[(840,1099,'@12.04,44.22')]),   # Cervia
    (box(15.6,46.2,16.5,46.75),Comeca({'Condado de Cilli','Senhorio de Sanneck'}),[(840,1099,'@16.87,46.46')]),   # Medjimurje: da Hungria
    (box(14.2,44.4,15.95,45.6),Comeca({'Reino da Hungria'}),[(840,1090,'@15.9,44.04')]),   # Lika: croata até a sucessão de 1091. Wikipedia: Kingdom of Croatia (925–1102)
    (NE['DEU'].intersection(box(7.55,47.5,8.95,48.45)),Comeca({'Terras dos Habsburgo'}),[(840,1172,'@7.85,48.0')]),(NE['DEU'].intersection(box(7.55,47.8,8.95,48.45)),Comeca({'Terras dos Habsburgo'}),[(1173,1324,'@7.85,48.0')]),   # Brisgóvia e Floresta Negra: dos Zähringen e condes de Freiburg. Wikipedia: Further Austria, Triberg im Schwarzwald
    (NE['CHE'].intersection(box(8.3,46.95,9.4,47.6)),Comeca({'Terras dos Habsburgo'}),[(919,1137,'Ducado da Suábia'),(1138,1172,ESM)]),   # Zurique, Zug e Toggenburg. Wikipedia: House of Habsburg, Duchy of Swabia
    (box(23.6,54.0,24.1,54.4),Comeca({'Marca do Norte'}),[(840,1199,'@24.2,54.5')]),(box(15.9,53.3,16.7,53.9),Comeca({'Marca do Norte'}),[(840,1199,'@16.6,53.75')]),   # Serrey e Draheim: prussianas só séculos depois
    (box(-5.45,55.4,-5.0,55.8),Comeca({'Reino da Escócia'}),[(840,1265,'@-6.2,55.8')]),   # Arran: do reino das ilhas até o tratado de Perth. Wikipedia: Isle of Arran
    (box(-3.65,54.9,-3.02,55.4),Comeca({'Reino da Inglaterra','Império Plantageneta'}),[(840,1199,'@-3.6,55.4')]),   # Annandale: escocesa. Wikipedia: Annandale, Dumfries and Galloway
    (NE['FIN'].intersection(box(21,61.4,24.2,62.95)),Comeca({'Reino da Suécia'}),[(840,1248,'@23.76,61.5')]),(box(28.3,60.0,30.4,60.72),Comeca({'Reino da Suécia'}),[(840,1292,norte.CAR)]),   # norte de Satakunta e o istmo da Carélia: antes das cruzadas suecas
    (box(27.9,45.2,30.95,46.95),Comeca({'Peremyshl e Terebovl','Império Bizantino'}),[(840,1185,'@32.6,46.6')]),   # Budjak: estepe dos pechenegues e cumanos. Wikipedia: Budjak
    (box(105,18,123,33),{'Império Mongol'},[(840,1126,'@113.3,23.1')]),(box(100.9,37.3,105,38.1),{'Império Mongol'},[(840,1225,'@100.45,38.93')]),(box(101.7,35.2,102.75,35.85),{'Império Mongol'},[(840,1073,'@101.78,36.62')]),   # sul da China, Gansu e Hezhou
    (box(102.6,35.8,103.6,36.5),Comeca({'Dinastia Song (norte)'}),[(1036,1080,'@103.83,36.06')]),   # Lanzhou: do Xia de 1036 a 1081. Wikipedia: Lanzhou
    (box(8.2,49.6,9.1,50.06),{'Turíngia (condes ludovíngios)'},[(840,1124,'@8.68,50.11')]),
    (box(-10.8,51.2,-5.3,55.5),{'Senhorio da Irlanda (Inglaterra)'},[(840,1170,norte.IRG)]),   # os ingleses só mandam na ilha com Henrique II, em outubro de 1171
    (norte.KUU,Comeca({'Reino da Suécia'}),[(840,1322,norte.SAM)]),
    (box(28,68.5,31.5,70.2),{'Samis de Pasvik e Petchenga','Distrito comum russo-norueguês (Pasvik e Petchenga)'},[(840,1322,norte.SAM)]),
    (norte.GAL,Comeca({'Gwynedd','Principado de Gales'}),[(840,1283,'@-1.5,52.5')]),   # Wirral e Chester: inglesas. Wikipedia: Cheshire, Wirral Peninsula
    # Feldkirch e Bregenz: condes de Montfort até a compra de 1375. Wikipedia: Feldkirch, Vorarlberg; Counts of Montfort
    (box(9.4,46.9,10.25,47.65),Comeca({'Ducado da Áustria','Áustria e Estíria','Marca da Áustria','Terras dos Habsburgo'}),[(840,1124,'@9.6,48.0'),(1125,1374,'Estados menores do Sacro Império (condados, abadias, cidades e cavaleiros)')]),
    (box(36,55.5,42.5,60),{'Principado de Rostov'},[(1157,1206,'@40.4,56.13')]),   # Rostov só tem príncipe próprio (Constantino) desde 1207. Wikipedia: Konstantin of Rostov, Vladimir-Suzdal
    (Point(40.45,56.42).buffer(.2),{'Grão-Principado de Moscou'},[(1255,1391,'@44.0,56.33')]),   # Suzdal: cidade dos príncipes de Suzdal e Nizhny Novgorod até 1392. Wikipedia: Andrey II of Vladimir, Principality of Nizhny Novgorod-Suzdal
    # achados com nomesdobro.py: um pedaço pequeno guardava o nome do governante de outro ano
    (box(20,42.5,29,45),{'Império Búlgaro (João Asen II)'},[(1241,1249,'@25.65,43.08')]),
    (box(20,42.5,29,45),{'Império Búlgaro (João Alexandre)'},[(1325,1330,'@25.65,43.08')]),
    (box(5,44,7,46),{'Delfinado (herdeiro da França)'},[(1325,1348,'@5.72,45.19')]),
    (box(19,39,21,41.5),{'Despotado do Épiro (Miguel II)'},[(1268,1271,'@20.85,39.67')]),
    (box(91,20.5,93,23),{'Sultanato de Bengala (dinastia Ilyas Shahi)'},[(1415,1436,'@88.13,24.87')]),
    (box(103,17,107,20),{'Đại Việt (dinastia Lê)'},[(1407,1413,'@105.7,18.67')]),
    (box(93,17,98,20),{'Reino de Toungoo (Birmânia)'},[(1510,1538,'@96.43,18.94')]),
    (box(74,25,79,29),{'Reinos rajputes (vassalos do Império Mogol)'},[(1550,1561,'Reinos rajputes (Mewar, Marwar, Amber e outros)')]),   # Amber: vassalo desde 1562. Wikipedia: Bharmal
    (box(-4.5,30,-1,34.5),{'Marrocos'},[(1554,1658,'Marrocos (dinastia saadiana)')]),
    (box(31.5,21,37,24),{'Egito (eialete otomano)'},[(1688,1797,'@31.24,30.04')]),
    (box(98,38,126,54),{'Império Mongol'},[(840,1205,'Tribos da Mongólia (mongóis, queraítas, naimanes, merquites e tártaros)')]),   # o império é de 1206. Wikipedia: Mongol Empire
    (provincias(('CHE','Glarus')),{'Antiga Confederação Suíça'},[(840,1351,'Estados menores do Sacro Império (condados, abadias, cidades e cavaleiros)')]),   # Glarus: aliado em 1352, livre dos Habsburgo desde Näfels (1388). Wikipedia: Canton of Glarus
    (provincias(('CHE','Uri')),{'Cidade Livre Imperial de Berna'},[(840,1290,'Estados menores do Sacro Império (condados, abadias, cidades e cavaleiros)')]),(provincias(('CHE','Uri')),Comeca({'Terras dos Habsburgo'}),[(840,1290,'Estados menores do Sacro Império (condados, abadias, cidades e cavaleiros)')]),   # Uri: só do imperador desde 1231. Wikipedia: Canton of Uri
    # campo de Genebra: de Berna em 1536-1567; Versoix, com Gex, francesa desde 1601; o sul, da Saboia; suíço só em 1815. Wikipedia: Versoix, Pays de Gex
    (box(5.9,46.205,6.35,46.45),{'Antiga Confederação Suíça'},[(840,1535,'@5.92,45.57'),(1568,1600,'@5.92,45.57'),(1601,1814,'@6.05,46.33')]),
    (box(5.9,46.0,6.35,46.205),{'Antiga Confederação Suíça'},[(840,1535,'@5.92,45.57'),(1568,1814,'@6.1,46.1')]),
    (box(15.8,52.9,17.3,53.7),Comeca({'Polônia (Venceslau','Cracóvia e Sandomierz'}),[(840,1295,'@16.93,52.41'),(1296,1299,'@14.8,52.7')]),   # Wałcz e Drawsko: da Grande Polônia até o avanço de Brandemburgo, por volta de 1296. Wikipedia: Wałcz, Neumark
    (box(6.6,49.0,7.35,49.5),Comeca({'Condados de Nassau','Principados de Nassau'}),[(1080,1380,'Estados menores do Sacro Império (condados, abadias, cidades e cavaleiros)')]),   # Saarbrücken: condado próprio até passar aos Nassau em 1381. Wikipedia: County of Saarbrücken
    # istmo da península Malaia: Tambralinga separada até entrar na órbita de Sukhothai (1278); Langkasuka, mais ao sul, citada à parte na China em 1225. Wikipedia: Tambralinga, Langkasuka, Nakhon Si Thammarat Kingdom
    (provincias(('THA','Nakhon Si Thammarat'),('THA','Surat Thani'),('THA','Krabi'),('THA','Phangnga'),('THA','Phuket'),('THA','Trang'),('THA','Phatthalung'),('THA','Songkhla'),('THA','Satun')),{'Reino de Sukhothai','Reino do Camboja','Império Khmer','Reino de Lavo (Lopburi)','Reino de Suphannaphum'},[(970,1277,'Tambralinga (Nakhon Si Thammarat)')]),
    (provincias(('THA','Pattani'),('THA','Yala'),('THA','Narathiwat')),{'Reino de Sukhothai','Reino do Camboja','Império Khmer','Reino de Lavo (Lopburi)','Reino de Suphannaphum'},[(840,1277,'Langkasuka')]),
    # Ferrette: condado próprio até o casamento de Joana com Alberto II (1324); antes de 1125, de Montbéliard. Wikipedia: County of Ferrette
    (Polygon([(6.7,47.35),(7.5,47.35),(7.5,47.62),(7.3,47.7),(7.2,47.85),(6.7,47.85)]),Comeca({'Terras dos Habsburgo'}),[(840,1124,'@6.8,47.51'),(1125,1323,'Condado de Ferrette')]),
    (box(91.6,20.5,93,22.6),Comeca({'Sultanato de Bengala'}),[(840,1339,'@93.1,20.8')]),   # Cox's Bazar: Arracão até a conquista de Chittagong (1340). Wikipedia: Chittagong
    (box(22.3,52.9,23.3,53.9),Comeca({'Polônia','Reino da Polônia'}),[(840,1282,'Sudóvios (iotvíngios)'),(1283,1382,'@22.07,53.18')]),   # Goniądz e Augustów
    (box(22,43,29,46.2),{'Principado da Valáquia'},[(1050,1241,'Cumânia (confederação cumana)')]),   # voivodados só depois dos mongóis. Wikipedia: Founding of Wallachia, Litovoi
    (pais('ROU',('Constanta','Tulcea')).intersection(box(22.3,43.5,28.3,45.7)),{'Império Bizantino'},[(1000,1090,'Pechenegues')]),   # ao norte do Danúbio, Bizâncio não governava. Wikipedia: Pechenegs, Paristrion
    (box(52,40,62.5,58),{'Cumânia (confederação cumana)'},[(1221,1235,'Império Mongol')]),   # a leste do Ural e a Corásmia: do ulus de Jochi desde a queda de Urgench (1221). Wikipedia: Mongol conquest of the Khwarazmian Empire, Jochi
    (pais('MMR').intersection(box(97,11.5,99.4,15.8)),{'Reino de Suphannaphum'},[(840,1056,'Mons do baixo Irauádi (Thaton e Pegu)')]),   # Tenasserim: dos mons até Pagan (1057). Wikipedia: Thaton Kingdom
    (provincias(('CHN','Guizhou')),Comeca({'Império Mongol','Império Yuan','Dinastia Jin'}),[(960,1278,GZH)]),   # Guizhou: reinos yi independentes até os Yuan. Wikipedia: Mu'ege, Ziqi Kingdom
    (box(4.4,36.4,5.7,37.0),{'Reino Haféssida de Túnis'},[(840,1228,'@5.41,36.19')]),   # Bugia: almóada até os haféssidas se separarem (1229)
    (Point(-.64,35.7).buffer(.3),{'Reino Zianida de Tlemcen'},[(840,1235,'@-0.63,35.2')]),   # Orã: como o interior, até os zianidas (1236)
    (Point(-6.03,35.46).buffer(.14),{'Sultanato Merínida'},[(840,1249,'@-5.9,35.0')]),   # Arzila
    (provincias(('IRN','Gilan')),Comeca({'Império Corásmio'}),[(840,1230,'Principados do Cáspio (Gilan e Mazandaran)')]),
    (box(28.2,45.2,30.9,47.0),Comeca({'Galícia'}),[(1100,1240,'@29.5,44.9'),(1241,1300,'@34.1,45.3')]),   # Budjak: cumanos até os mongóis
    (box(19.3,39.3,20.15,39.95),Comeca({'Reino da Sicília'}),[(1214,1257,'@20.98,39.16')]),   # Corfu: do Épiro até Manfredo a receber como dote (1258-1259). Wikipedia: Corfu
    (Point(10.57,49.3).buffer(.15),{'Margraviato de Brandemburgo-Ansbach'},[(1288,1330,'Condados de Oettingen')]),   # Ansbach: vendida aos burgraves de Nuremberg em 1331. Wikipedia: Ansbach
    (Point(11.71,44.36).buffer(.25),{'Imola (Alidosi)'},[(1311,1333,'Estados Papais')]),   # Alidosi de novo em 1334. Wikipedia: Alidosi
    (Point(15.58,-9.67).buffer(.3),{'Povos bantos'},[(1683,1837,'Angola (Portugal)')]),   # Pungo Andongo: presídio português desde 1671, sem interrupção. Wikipedia: Pungo Andongo
    # ---- 30/12/2026: leitura dos 626 nomes em vigor em 1000 e dos que surgem até 1048
    (box(6.0,46.15,7.3,47.0),{'Baronia de Vaud (Catarina de Saboia)'},[(888,1031,BGR),(1032,1032,BGD)]),(box(6.4,46.4,6.9,46.7),{'Principado-Bispado de Lausanne'},[(888,1010,BGR)]),   # Vaud e Lausanne: do rei da Borgonha; o bispo só tem o condado desde 1011. Wikipedia: Vaud, Prince-Bishopric of Lausanne
    (box(6.4,46.8,7.2,47.2),{'Condado de Neuchâtel'},[(888,1031,BGR),(1032,1033,BGD)]),   # em 1011 Neuchâtel ainda é residência do rei Rodolfo III. Wikipedia: Neuchâtel
    (NE['CHE'].intersection(Polygon([(6.75,46.6),(7.1,46.5),(8.3,46.6),(8.4,47.0),(8.2,47.35),(6.9,47.2)])),{'República do Valais','Condado de Saboia'},[(888,1031,BGR),(1032,1033,BGD),(1034,1126,ESM),(1127,1190,ZAH)]),   # Friburgo e Berna: nem do bispo de Sion nem de Saboia; dos Zähringen, reitores da Borgonha, desde 1127. Wikipedia: Rectorate of Burgundy
    (box(4.4,43.9,8.2,46.8),{'Delfinado (João I e Humberto I)'},[(888,1029,BGR)]),   # Viennois: do rei e, desde 1023, do arcebispo de Vienne, que o deu a Guigues por volta de 1030. Wikipedia: County of Albon
    (box(7.4,46.9,8.8,47.8),{'Terras dos Habsburgo (Alberto I)'},[(840,1029,'Ducado da Suábia')]),   # o castelo é de 1020-1030. Wikipedia: Habsburg Castle
    (provincias(('ITA','Rieti')),Comeca({'Condado da Sicília','Normandos na Sicília'}),[(840,1060,'@13.57,42.85')]),(box(10.1,43.9,10.95,44.35),{'Comuna de Ferrara'},[(840,1400,'@10.5,43.85')]),
    (box(3.5,50.3,6.2,51.9),Comeca({'Condado de Lovaina','Ducado de Brabante'}),[(959,1002,'Ducado da Baixa Lorena')]),   # Lambert I, desde 1003. Wikipedia: County of Louvain
    (box(94,17.8,98,20.8),{'Reino de Toungoo (Birmânia)'},[(840,1043,PYU)]),   # Wikipedia: Pyu city-states, Sri Ksetra
    (box(-.45,38.4,.4,39.1),{'Taifa de Denia'},[(929,1009,'Califado de Córdoba')]),(box(1.0,38.4,4.6,40.3),{'Taifa de Denia'},[(929,1014,'Califado de Córdoba')]),   # Mujahid em Dénia em 1010 e nas Baleares em 1015. Wikipedia: Taifa of Dénia
    (box(12,31,16.5,33.5),{'Trípoli (Banu Khazrun)'},[(972,1000,'Reino Zirida (Cairuão)')]),   # os Banu Khazrun entram em 1001. Wikipedia: Banu Khazrun
    (Polygon([(-2.7,55.45),(-2.38,55.52),(-2.345,55.6),(-2.345,55.66),(-2.7,55.7)]),Comeca({'Reino da Inglaterra','Império Plantageneta'}),[(1018,1173,'@-2.55,55.48'),(1190,1295,'@-2.55,55.48'),(1314,1332,'@-2.55,55.48')]),   # Kelso e Roxburgh: escocesas desde Carham, menos sob o tratado de Falaise e nas guerras. Wikipedia: Roxburgh Castle, Battle of Carham
    (box(-3.8,54.3,-2.3,55.15),{'Reino da Escócia'},[(945,1017,'Reino de Strathclyde (Alt Clud)')]),   # Cúmbria. Wikipedia: Kingdom of Strathclyde
    (box(10,49.4,12,50.6),{'Principado-Bispado de Bamberg'},[(840,1006,'Francônia (terras do rei)')]),   # fundado em novembro de 1007. Wikipedia: Prince-Bishopric of Bamberg
    (box(10.3,45.6,12.6,46.55),{'Príncipe-Bispado de Trento','Bispados de Trento e Brixen'},[(952,1003,'@10.99,45.44')]),(box(9.9,46.55,13,48),{'Príncipe-Bispado de Trento','Bispados de Trento e Brixen'},[(840,1026,'@11.58,48.14')]),   # Trento do bispo desde 1004; Bolzano, Brixen e Innsbruck da Baviera até 1027. Wikipedia: Prince-Bishopric of Trent
    (box(12.42,45.5,14.1,46.75),{'Bispado de Belluno','Patriarcado de Aquileia'},[(952,1076,'@10.99,45.44')]),   # Friul: da marca de Verona e Aquileia até 1077. Wikipedia: March of Verona
    (box(13.0,50.4,15.4,51.5),{SIR},[(965,1030,'@13.47,51.16')]),(box(14.1,50.95,15.1,51.5),{'Ducado da Boêmia'},[(1031,1074,'@13.47,51.16')]),   # Dresden e Bautzen: de Meissen; os boêmios só em 1075-1076. Wikipedia: Upper Lusatia
    (Polygon([(13.35,51.62),(13.6,51.9),(14.0,52.05),(14.75,52.12),(15.0,51.9),(14.95,51.55),(14.1,51.5),(13.5,51.52)]),Comeca({SIR,'Marca do Norte','Marca de Brandemburgo'}),[(965,1302,LUS)]),   # Luckau e Cottbus: vendida a Brandemburgo em 1303. Wikipedia: March of Lusatia
    (box(-6.1,35.5,-5.2,35.95),Comeca({'Ceuta e Tânger'}),[(951,1012,'Califado de Córdoba'),(1013,1060,'Ceuta e Tânger (hamúdidas)')]),   # Suqut só por volta de 1061
    (NE['SAU'].intersection(Polygon([(48.6,28.25),(48.45,27.6),(48.6,26.6),(48.8,25.7),(49.0,25.0),(49.6,24.75),(50.4,24.8),(50.6,26.8),(49.4,28.0)])).union(box(50.3,25.5,50.9,26.4)),Comeca({'Tribos árabes','Bahrein ('}),[(899,1075,CAR),(1076,1252,UIU)]),   # Hasa, Qatif e a ilha de Awal. Wikipedia: Qarmatians, Uyunid Emirate
    # ---- 30/12/2026: pedaços soltos de 1000, 1025 e 1048 (pedacos.py e soltos.py)
    (box(106.9,14.7,109.1,16.3),{'Đại Việt (dinastia Lê anterior)'},[(980,1008,'Champa')]),(box(105.5,10.2,107.8,12.5),{'Đại Việt (dinastia Lê anterior)'},[(980,1008,'Reino do Camboja')]),   # os Lê anteriores não passavam do passo de Ngang. Wikipedia: Early Lê dynasty, Champa
    (norte.HAME.intersection(NE['FIN'].buffer(.1)),Comeca({'Reino da Suécia'}),[(840,1248,norte.HAM)]),   # mesma regra de norte.py (issue 78)
    (box(72.3,36.8,75.3,39.4),Comeca({'Império Gaznévida','Khorasan','Império Seljúcida','Império Corásmio','Império Gúrida'}),[(960,1218,'Pamir Oriental (pastores, sem Estado)')]),   # nenhuma fonte põe o planalto sob esses Estados
    (box(73.5,39.1,75.8,40.7),{'Reino de Khotan'},[(960,1005,'@75.99,39.47')]),   # Kashgar é caracânida. Wikipedia: Kara-Khanid Khanate
    (box(.2,41.3,1.5,42.02),Comeca({'Reino de Pamplona','Reino de Aragão','Aragão e Navarra'}),[(840,1088,'@.62,41.61')]),(box(-1.4,40.9,.2,42.02),Comeca({'Reino de Pamplona','Reino de Aragão','Aragão e Navarra'}),[(840,1088,'@-.88,41.65')]),(box(-1.4,39.9,.2,40.9),Comeca({'Reino de Pamplona','Reino de Aragão'}),[(840,1079,'@-1.44,40.41')]),(box(.2,39.9,1.2,41.3),Comeca({'Reino de Pamplona','Reino de Aragão'}),[(840,1079,'@.52,40.81')]),   # Monzón, Teruel e Tárrega: muçulmanas; Monzón só em 1089
    (box(2.7,41.9,3.4,42.5),Comeca({'Reino de Leão'}),[(912,1024,'@2.17,41.4')]),   # Ampúrias e Rosas: condados catalães
    (NE['ITA'].intersection(box(6.5,43.7,8.45,45.3)),Comeca({'Condado de Saboia',BGR,BGD}),[(950,1090,'@7.68,45.07')]),   # Cuneo e Mondovì: da marca de Turim até a morte de Adelaide (1091). Wikipedia: March of Turin
    (box(-5.1,54.7,-2.6,55.62),{'Reino da Escócia'},[(945,1017,'Reino de Strathclyde (Alt Clud)')]),
    (box(108.4,33.3,109.5,33.7),Comeca({'Dinastia Liao'}),[(916,1125,'@108.9,34.3')]),(box(108.4,37.5,109,38.1),Comeca({'Dinastia Liao'}),[(916,1125,'@108.8,37.6')]),
    (box(129,41,131.5,43.5),Comeca({'Corásmia','Império Seljúcida','Império Corásmio','Império Gaznévida'}),[(840,1230,'@129.5,43.3')]),
    (box(10.4,51.3,10.85,51.6),Comeca({'Marca do Norte'}),[(965,1136,'@10.9,51.2')]),(box(11.45,51.3,11.9,51.6),Comeca({'Marca do Norte'}),[(965,1136,'@11.97,51.48')]),(box(14.8,50.8,15.35,51.45),Comeca({'Marca do Norte'}),[(965,1136,'@14.42,51.18')]),   # Nordhausen, Eisleben e Görlitz
    (box(8.45,50.1,8.9,50.4),Comeca({'Turíngia'}),[(840,1136,'@8.68,50.11')]),(box(10.65,50.15,11.2,50.42),Comeca({'Marca de Meissen'}),[(965,1136,'@11.0,50.0')]),(box(4.4,49.8,5.15,50.3),Comeca({'Condado de Flandres'}),[(840,1321,'@4.87,50.25')]),   # Friedberg, Coburgo e Givet
    (box(9.0,48.2,9.9,49.0),Comeca({'Ducado da Baviera'}),[(919,1137,'@9.2,48.8')]),(box(8.9,49.2,9.9,49.7),Comeca({'Ducado da Baviera'}),[(919,1137,'@9.0,49.4')]),
    (box(12.8,41.8,13.6,42.9),Comeca({'Condado da Sicília','Normandos na Sicília'}),[(840,1129,'@13.57,42.85')]),   # costura entre Rieti e Perúgia
    (box(4.85,49.6,5.1,49.82),Comeca({'Senhorio de Sedan','Condado de Flandres','Estado Borgonhês'}),[(840,1423,'@4.03,49.25')]),   # Sedan antes de Évrard de La Marck (1424): terra da abadia de Mouzon, sob Reims. Wikipedia: Principality of Sedan
    ]
# restos de poucos quilômetros quadrados que uma forma mais nova deixou antes de o governo existir: saem, e fica o mapa de baixo
NASCE={'Pérsia':1501,'Estado Borgonhês (Filipe, o Ousado)':1363,'Sultanato Timúrida de Herat':1405,'Reino de Madurai (naiaques)':1529,'Arguim (Portugal)':1445,'Reino de Malaca':1402,'Sultanato de Malaca':1402,'Canatos uzbeques e Badakhshan':1506,'Canato de Bukhara':1500,'Tasquente (xaibânidas)':1503,'Sultanato Funje':1504,'Sultanato Saadiano (Marrocos)':1510,'Marquesado de Saluzzo (França)':1548,'Frísia (governo do duque da Saxônia)':1498,'Cuba (Espanha)':1511,
    'Império Mogol':1526,'Império Suri':1538,'Sultanato de Délhi (dinastia Lodi)':1451,'Canato Zungar':1634,'Canato de Khiva':1511,'Canato da Crimeia':1441,'Czarado da Rússia':1547,'Império Russo':1721,'Colônias inglesas da América do Norte':1607}
GZH="Reinos yi de Guizhou (Mu'ege, Luodian e outros)"
FICHA={'Palatinado Renano':('Condado palatino','dos condes palatinos do Reno; de Conrado de Hohenstaufen, meio-irmão de Barbarossa, entre 1156 e 1195; dos Wittelsbach desde 1214','blank','Electoral Palatinate','Cristianismo católico'),
'Tambralinga (Nakhon Si Thammarat)':('Reino','porto do istmo malaio, ora livre, ora na órbita do Srivijaya e de Angkor; o rei Chandrabhanu invadiu o Ceilão em 1247','blank','Tambralinga','Budismo'),
'Langkasuka':('Reino','antigo reino hindu-budista da região de Pattani, tributário do Srivijaya','blank','Langkasuka','Budismo'),
'Condado de Ferrette':('Condado','dos condes de Ferrette, vassalos do bispo de Basileia desde 1271; passa aos Habsburgo em 1324','blank','County of Ferrette','Cristianismo católico'),
GZH:('Reinos e chefias','dos povos yi, entre Dali e a China dos Song; chefias sob os Yuan desde 1279','blank',"Mu'ege",'Religiões tradicionais'),
'Cefalônia e Zacinto (casa de Anjou)':('Condado','de João de Gravina, desde 1325, e de Roberto de Tarento, príncipes da casa real de Nápoles; cedido a Leonardo Tocco em 1357','blank','County Palatine of Cephalonia and Zakynthos','Cristianismo ortodoxo'),
'Lêucade (Brienne e Zorzi)':('Senhorio','de Gualtério de Brienne desde 1331 e do veneziano Graziano Zorzi, seu governador e depois feudatário; dos Tocco em 1362','blank','Lefkada','Cristianismo ortodoxo'),
'Cordofão (chefias locais)':('Chefias independentes','nubas, dajus e povos árabes, entre o Nilo Branco e o Darfur; tributários dos funjes só desde o começo do século XVIII','blank','Kordofan','Religiões tradicionais'),
'Kadambas de Goa':('Reino','ramo de Goa dos kadambas, vassalo dos chalukyas, dos yadavas e independente entre uns e outros; Malik Kafur saqueou a capital no começo do século XIV','blank','Kadambas of Goa','Hinduísmo'),
'Comuna de Reggio':('Comuna','livre dos Este desde 1306; tomada pelo legado do papa em 1326','blank','Reggio Emilia','Cristianismo católico'),
'Comuna de Crema':('Comuna','reconstruída desde a paz de Constança (1183); dos Visconti desde 1335','blank','Crema, Lombardy','Cristianismo católico'),
'Alghero (Doria)':('Senhorio','porto fortificado dos Doria, família genovesa, até a conquista aragonesa de 1353-1354','blank','Alghero','Cristianismo católico'),
PERU:('Reinos e senhorios independentes','vales da costa depois do fim de Wari: Ichma em Lima e Pachacámac, Chincha e outros mais ao sul; tomados pelos incas no século XV','blank','Ichma culture','Religiões tradicionais'),
'Principado-Bispado de Cambrai':('Principado-Bispado do Sacro Império Romano','do bispo desde 1007, entre a França, o Hainaut e a Flandres; com bispos da casa da Borgonha desde 1439','blank','Prince-Bishopric of Cambrai','Cristianismo católico'),
'Punjab (Bahlul Lodi)':('Governo de fato','governador nominal dos Sayyid, dono de Lahore, Sirhind e Multan antes de tomar Délhi em 1451','blank','Bahlul Khan Lodi','Islã sunita'),
UZB:('Canato',"nômade, de Abu'l-Khayr; tomou as cidades do Syr Darya em 1446 e se desfez depois da morte dele, em 1468",'blank','Uzbek Khanate','Islã sunita'),
'Império Majapahit':('Império','hindu-budista do leste de Java, em declínio no século XV','blank','Majapahit','Hinduísmo'),
'Caiapós do sul (panarás)':('Povos indígenas','','blank','Panará','Religiões tradicionais'),
'Ducado de Schleswig':('Ducado','vassalo da Dinamarca, dos descendentes do rei Abel; os condes de Holstein o tiveram em penhor desde meados do século XIV','blank','Duchy of Schleswig','Cristianismo católico'),
'Lepanto (Anjou)':('Senhorio','de Filipe de Tarento, da casa de Anjou de Nápoles, desde 1294; dos Spata, senhores de Arta, por volta de 1378','blank','Nafpaktos','Cristianismo ortodoxo'),
    'Reino de Janggala':('Reino','no leste de Java, separado de Kediri na partilha de Airlangga e unido a ele por volta de 1136','blank','Janggala','Hinduísmo'),
    'Comuna de Pavia':('Comuna','cidade-Estado gibelina da Lombardia, com os condes de Langosco e os Beccaria à frente, até os Visconti de Milão a tomarem em 1315','blank','Pavia','Cristianismo católico'),
    'Viscondado de Béarn':('Viscondado','dos Moncada e, desde 1290, dos condes de Foix; vassalo da Gasconha, por um tempo de Aragão, e soberano desde 1347','blank','Viscounts of Béarn','Cristianismo católico'),
    'Béarn (principado soberano)':('Principado','dos viscondes de Foix e depois dos Albret, reis de Navarra; soberano desde 1347 e unido à França em 1620','blank','Béarn','Cristianismo católico'),
    'Reino de Navarra (Baixa Navarra)':('Reino','a parte ao norte dos Pirineus que ficou com os Albret depois da conquista espanhola, unida à França em 1620','navarra','Lower Navarre','Cristianismo católico'),
    'Reino de Navarra':('Reino','dos dois lados dos Pirineus até a conquista espanhola de 1512','navarra','Kingdom of Navarre','Cristianismo católico'),
    FIN:('Marquesado','dos Del Carretto, feudo do Sacro Império','blank','Marquisate of Finale','Cristianismo católico'),
    FRI:('Comunidades livres','a "liberdade frísia": terras e cidades sem conde nem duque, governadas por juízes e chefes locais','blank','Frisian freedom','Cristianismo católico'),
    'Cattaro (Kotor, cidade autônoma)':('Cidade autônoma','independente desde a morte de Tvrtko da Bósnia (1391); entregou-se a Veneza em julho de 1420','blank','Kotor','Cristianismo católico'),
    OSS:('Povos independentes','vales de clãs livres, em parte tributários da Cabárdia; união com a Rússia em 1774','blank','Ossetians','Cristianismo ortodoxo')}
FICHA.update({'Champa (ocupação khmer)':('Ocupação','norte de Champa, com Vijaya, sob Suryavarman II de Angkor','blank','Champa','Hinduísmo'),
'Reino de Janggala':('Reino','a metade leste do reino de Airlangga, em volta do delta do Brantas; reunida a Kediri por volta de 1135','blank','Janggala','Hinduísmo'),
'Hillah (Banu Mazyad)':('Emirado','árabe e xiita, de Sadaqa, no Eufrates; vassalo rebelde dos seljúcidas','blank','Banu Mazyad','Islã xiita')})
FICHA.update({'Condado do Rossilhão':('Condado','de Perpignan e Elne; o último conde, Gerardo II, o deixou ao rei de Aragão em 1172','blank','County of Roussillon','Cristianismo católico'),
    'Juizado de Gallura':('Juizado','reino do nordeste da Sardenha; dos Visconti de Pisa desde o século XIII, tomado por Pisa em 1288','blank','Giudicato of Gallura','Cristianismo católico'),
    'Juizado de Torres':('Juizado','reino do noroeste da Sardenha, também chamado Logudoro; acabou com a morte da juíza Adelásia, em 1259','blank','Giudicato of Logudoro','Cristianismo católico')})
FUNDO+=norte.FUNDO; FICHA.update(norte.FICHA)   # Finlândia, Lapônia, Carélia e Irlanda gaélica
FICHA.update(ducados.FICHA)   # os ducados da Alemanha antes de os condados existirem
FICHA.update({ZAH:('Reitorado do Sacro Império','dos duques de Zähringen, que governavam a Borgonha a leste do Jura em nome do imperador; fundaram Friburgo em 1157 e Berna em 1191','blank','Rectorate of Burgundy','Cristianismo católico'),
    LUS:('Marca','do Sacro Império Romano, entre os rios Elster Negro e Bober; dos Wettin desde 1136, vendida a Brandemburgo em 1303','blank','March of Lusatia','Cristianismo católico'),
    PYU:('Cidades-Estado','do povo pyu, no médio Irauádi, com Sri Ksetra; absorvidas por Pagan no século XI','blank','Pyu city-states','Budismo'),
    CAR:('Estado carmata','dos carmatas ismaelitas, no leste da Arábia; caiu diante dos uiúnidas por volta de 1077','blank','Qarmatians','Islã xiita'),
    UIU:('Emirado','da tribo dos Abd al-Qays, no leste da Arábia; dos usfúridas desde 1253','blank','Uyunid Emirate','Islã xiita')})
def remenda(B,E,_p,cria,NE,a,b):
    """muda B no lugar; devolve {governo: anos em que ganhou terra}"""
    nascidos(B,E,a,1840)   # antes das regras: assim elas ainda acertam o vizinho que recebeu a terra
    def nome(e,y): return next((n for p,q,n in E[e]['nomes'] if p<=y<=q),None) if e in E else None
    def parte(f,y0,y1):
        for m,n in ((f['y0'],y0-1),(y1+1,f['y1'])):
            if m<=n: B.append(dict(f,y0=m,y1=n))
        f.update(y0=max(f['y0'],y0),y1=min(f['y1'],y1))
    vivo=[]; memo={}
    def lembra(ch,geos,conta):   # os trechos de anos de uma forma repetem a mesma geometria: cada conta é feita uma vez só
        ch=(ch,)+tuple(id(g) for g in geos)
        if ch not in memo: vivo.append(geos); memo[ch]=conta()
        return memo[ch]
    def ok(g): return lembra('ok',(g,),lambda: g if g.is_valid else g.buffer(0))
    def limpa(g): return g if g.geom_type in ('Polygon','MultiPolygon') else _p(g)
    def junta(g,G):   # fecha a costura só em volta da terra nova: as formas grandes (Rússia) têm centenas de milhares de pontos
        perto=limpa(ok(g).intersection(box(*G.bounds).buffer(.2)))
        return limpa(unary_union([ok(g),unary_union([perto,G]).buffer(.004).buffer(-.004)]))
    def tem_ponto(g,P):
        a,b,c,d=g.bounds; return a<=P.x<=c and b<=P.y<=d and g.contains(P)
    def quem(p,y0,y1):   # {ano: quem governa o ponto}; a zona fica por cima; no fundo vale a primeira
        P=Point(*map(float,p[1:].split(','))); L=[f for f in B if f['e'][:2]=='c-' and f['y0']<=y1 and f['y1']>=y0 and not f['g'].is_empty and lembra(p,(f['g'],),lambda: tem_ponto(f['g'],P))]
        L=[f for f in reversed(L) if f['z']]+[f for f in L if not f['z']]
        return {y:next((f['e'] for f in L if f['y0']<=y<=f['y1']),None) for y in range(y0,y1+1)},{(f['e'],f['y0']) for f in L}
    anos={}
    for i_,(area,de,per) in enumerate(regras(NE)+ducados.regras()):
        if 'Império Otomano' in de: de=set(de)|OTO_   # os filhos de Bayezid (1402-1413) contam como otomanos
        toca=lambda f: lembra(('toca',i_),(f['g'],),lambda: not f['g'].is_empty and bool(shapely.box(*f['g'].bounds).intersects(area)) and ok(f['g']).intersection(area).area>1e-4)
        for y0,y1,novo in per:
            y0,y1=max(y0,a),min(y1,b)
            if y0>y1: continue
            alvo=[f for f in B if f['e'][:2]=='c-' and f['y0']<=y1 and f['y1']>=y0 and any(n in de for n in (nome(f['e'],max(f['y0'],y0)),nome(f['e'],min(f['y1'],y1)))) and toca(f)]
            if not alvo: continue
            c={y0,y1+1}|{x for f in alvo for x in (f['y0'],f['y1']+1) if y0<x<=y1}|{x for f in alvo for p,q,_ in E[f['e']]['nomes'] for x in (p,q+1) if y0<x<=y1}
            if novo[0]=='@':
                D,ini=quem(novo,y0,y1); c|={y for y in D if y==y0 or D[y]!=D[y-1] or (D[y],y) in ini}
            else: k=cria(novo); c|={x for f in B if f['e']==k for x in (f['y0'],f['y1']+1) if y0<x<=y1}
            c=sorted(c)
            for m,n in zip(c,c[1:]):
                n-=1; zz=0; e=D[m] if novo[0]=='@' else cria(novo); G=[]   # e None: o ponto é do mapa do app; a terra só sai de quem a tinha
                for f in [f for f in B if f['e'][:2]=='c-' and f['e']!=e and f['y0']<=m<=f['y1'] and nome(f['e'],m) in de and toca(f)]:
                    q=lembra(('q',i_),(f['g'],),lambda: limpa(ok(f['g']).intersection(area)))
                    if q.area<1e-4: continue
                    parte(f,m,n); G.append(q); zz=max(zz,int(bool(f['z']))); f['g']=lembra(('d',i_),(f['g'],),lambda: limpa(ok(f['g']).difference(area)))
                if G and not e: print('remenda',m,n,'/'.join(sorted(de))[:40],'-> mapa do app',round(sum(q.area for q in G),2))
                if not G or not e: continue
                G=lembra('G',tuple(G),lambda: unary_union([q.buffer(.002) for q in G])); T=[f for f in B if f['e']==e and f['y0']<=n and f['y1']>=m]; T=[f for f in T if not f['z']] or T; falta=set(range(m,n+1))
                for f in T:
                    if not set(range(max(m,f['y0']),min(n,f['y1'])+1))<=falta: continue
                    parte(f,m,n); f['g']=lembra('u',(f['g'],G),lambda: junta(f['g'],G)); falta-=set(range(f['y0'],f['y1']+1))
                while falta:
                    i=min(falta); j=i
                    while j+1 in falta: j+=1
                    B.append(dict(y0=i,y1=j,c=0,z=zz,e=e,g=_p(G),f='remenda.py (fontes ao lado de cada regra)')); falta-=set(range(i,j+1))
                anos.setdefault(e,set()).update(range(m,n+1)); print('remenda',m,n,'/'.join(sorted(de))[:40],'->',nome(e,m),round(G.area,2))
    for y0,y1,n,area,pais in FUNDO:
        y0,y1=max(y0,a),min(y1,b); e=cria(n) if y0<=y1 else None
        if e:
            chao=area.intersection(NE[pais]); tem=[f for f in B if f['e']==e and f['g'].intersects(chao) and f['g'].intersection(chao).area>.5*chao.area]; falta=[y for y in range(y0,y1+1) if not any(f['y0']<=y<=f['y1'] for f in tem)]
            if falta: B.append(dict(y0=falta[0],y1=falta[-1],c=0,z=1,e=e,g=_p(chao),f='remenda.py (terra sem governo próprio no mapa de baixo)')); anos.setdefault(e,set()).update(falta); print('remenda fundo',falta[0],falta[-1],n)
    SOME={'Império Mogol','Império Suri','Sultanato de Délhi (dinastia Lodi)'}   # formas de fundo, cobertas por outras: antes da fundação vale o mapa do app
    for f in [f for f in B if f['e'][:2]=='c-' and (f['g'].area<(.1 if f['z'] else .05) or nome(f['e'],f['y0']) in SOME)]:
        n0=NASCE.get(nome(f['e'],f['y0']))
        if n0 and f['y0']<n0:
            print('remenda resto',f['y0'],min(f['y1'],n0-1),nome(f['e'],f['y0']),round(f['g'].area,4))
            f['y0']=n0
    B[:]=[f for f in B if not f['g'].is_empty and f['y0']<=f['y1']]
    return anos
def perto(g,c):   # só o pedaço da forma grande que está na janela do corte
    a_,b_,c_,d_=g.bounds
    if c[0]-.1<=a_ and c[1]-.1<=b_ and c_<=c[2]+.1 and d_<=c[3]+.1: return g
    k=shapely.clip_by_rect(g,c[0]-.1,c[1]-.1,c[2]+.1,c[3]+.1); return k if k.is_valid else k.buffer(0)
def nascidos(B,E,a,b):
    """terra que linhas de mapas mais novos deixavam com um governo antes de ele existir (nasce.txt): passa ao vizinho com que divide mais fronteira. Anos a-b; muda B no lugar"""
    import collections,os,re
    R=[]
    for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'nasce.txt')):
        if not l.strip() or l[0]=='#': continue
        n,u,c,_=l.rstrip('\n').split('|'); g=box(*map(float,c.lstrip('!').split(','))) if c else None
        u,_,x=u.partition(';'); x=tuple(map(int,x.split('-'))) if x else (0,-1)   # '1512;1322-1335': de 1512 em diante e também de 1322 a 1335
        if int(u)>a: R.append((n,int(u),None if g is None else box(-180,-90,180,90).difference(g) if c[0]=='!' else g,x))
    def nome(e,y): return next((n for p,q,n in E[e]['nomes'] if p<=y<=q),'') if e in E else ''
    vale=lambda j,y: y<R[j][1] and not R[j][3][0]<=y<=R[j][3][1]; junto={}; val={}
    def lim(g):
        if id(g) not in val: val[id(g)]=(g,g if g.is_valid else g.buffer(0))
        return val[id(g)][1]
    def pol(g): return [p for p in shapely.get_parts(shapely.get_parts(g)) if p.geom_type=='Polygon' and p.area>1e-5]
    novos={}; corte={}; conta=collections.Counter(); memo={}; tocado=collections.defaultdict(set); sem=collections.Counter()
    for y in range(a,min(b,max([q[1] for q in R],default=a)-1)+1):
        if y%50==0: print('nascidos',y,len(memo),flush=True)
        r=[(q[0],q[2]) for j,q in enumerate(R) if vale(j,y)]; V=[f for f in B if f['y0']<=y<=f['y1'] and not f['g'].is_empty]; V.sort(key=lambda f:(f.get('z',1),-f['g'].area))
        N=[nome(f['e'],y) for f in V]; T=None
        for i,f in enumerate(V):
            S=[j for j in range(len(R)) if vale(j,y) and N[i].startswith(R[j][0])] if f['e'][:2]=='c-' else []   # todas as linhas que valem para esse governo nesse ano, juntas
            if S:
                S=tuple(S)
                if S not in junto: junto[S]=None if any(R[j][2] is None for j in S) else unary_union([R[j][2] for j in S])
                g=junto[S]; ch=(id(f['g']),S)
                if ch not in corte:
                    k=lim(f['g']); corte[ch]=(k,shapely.geometry.Polygon()) if g is None else (k.intersection(g),k.difference(g)) if k.intersects(g) else None
                    if corte[ch] and not pol(corte[ch][0]): corte[ch]=None
                if not corte[ch]: continue
                q,resto=corte[ch]
                if T is None: G=[lim(v['g']) for v in V]; T=shapely.STRtree(G)
                viz=sorted(T.query(q.buffer(.05)).tolist()); mk=(ch,tuple(id(V[k]['g']) for k in viz),tuple(V[k]['e'] for k in viz))
                if mk not in memo:
                    cima=[perto(G[k],q.bounds) for k in viz if k>i and V[k]['e']!=f['e']]; vis=q.difference(unary_union(cima)) if cima else q; d=[]
                    for p in pol(vis):
                        for raio in (.03,.12,.5,1.5,4):
                            an=p.buffer(raio).exterior; P=shapely.points([an.interpolate(t/60,normalized=True).coords[0] for t in range(60)]); dono={}
                            for a_,k in zip(*T.query(P,predicate='within').tolist()):
                                if V[k]['e'][:2]=='c-' and not any(N[k].startswith(m) and (h is None or h.contains(P[a_])) for m,h in r): dono[a_]=max(k,dono.get(a_,-1))
                            if dono: d.append((collections.Counter(V[k]['e'] for k in dono.values()).most_common(1)[0][0],p)); d[-1]=(d[-1][0],p if d[-1][0]==f['e'] else p.buffer(.006)); break
                        else: sem[N[i]]+=1
                    memo[mk]=d
                tocado[id(f)].add((y,ch)); conta[N[i][:40]]+=1
                for m,(e,p) in enumerate(memo[mk]): novos.setdefault((mk,m,e),(p,set()))[1].add(y)
    out=[]
    for f in B:
        Y=dict(tocado.get(id(f),()))
        if not Y: out.append(f); continue
        for y in range(f['y0'],f['y1']+1):   # anos seguidos com o mesmo corte ficam numa forma só
            ch=Y.get(y); 
            if y>f['y0'] and ch==ant: out[-1]['y1']=y
            else: out.append(dict(f,y0=y,y1=y,g=f['g'] if ch is None else corte[ch][1]))
            ant=ch
    ganhou=collections.Counter()
    for (_,_,e),(q,Y) in novos.items():
        Y=sorted(Y); i=Y[0]
        for u,v in zip(Y,Y[1:]+[None]):
            if v!=u+1: out.append(dict(y0=i,y1=u,c=0,z=1,e=e,g=q,f='remenda.py (terra de governo que ainda não existia, dada ao vizinho)')); ganhou[nome(e,i)[:40]]+=1; i=v
    B[:]=[f for f in out if not f['g'].is_empty]; print('antes de nascer:',' · '.join(f'{n} {k}' for n,k in sorted(conta.items())),'| ganharam:',' · '.join(f'{n} {k}' for n,k in ganhou.most_common(40)),'| sem vizinho:',dict(sem))
CEDE=[('Khorasan','Canato Caracânida',box(61,37.7,72.5,39.5))]   # (quem cede, a quem, janela): formas que se cruzam na fronteira. Fica por cima a menor, e um corte noutro lugar (o Pamir) trocava a ordem
def cede(B,E):
    for de,para,c in CEDE:
        n=lambda f: any(q[2].startswith(de) for q in E[f['e']]['nomes']) if f['e'] in E else False
        P=[f for f in B if f.get('z',1) and f['e'] in E and any(q[2].startswith(para) for q in E[f['e']]['nomes']) and f['g'].intersects(c)]; feito={}
        for f in B:
            if not (n(f) and f['g'].intersects(c)): continue
            Q=[p for p in P if p['y0']<=f['y1'] and p['y1']>=f['y0']]
            if not Q: continue
            k=(id(f['g']),tuple(id(q['g']) for q in Q))
            if k not in feito:
                g=f['g'].difference(unary_union([shapely.clip_by_rect(q['g'],*c.bounds).buffer(0) for q in Q])); feito[k]=(f['g'],g if g.geom_type in ('Polygon','MultiPolygon') else unary_union([x for x in shapely.get_parts(g) if x.area>0]))
            f['g']=feito[k][1]

def sobras(B,E,a,b):
    """restos finos de formas de fundo que as zonas cobrem quase por inteiro (um governo de outra época aparecia numa costura de
    alguns quilômetros, com nome e tudo): cada resto passa ao vizinho com que divide mais fronteira. Anos a-b; muda B no lugar"""
    cede(B,E)
    import collections
    def nome(e,y): return next((n for p,q,n in E[e]['nomes'] if p<=y<=q),None) if e in E else None
    def pol(g): return [p for p in shapely.get_parts(shapely.get_parts(g)) if p.geom_type=='Polygon' and p.area>1e-5]
    ok={}; vis={}; fim={}; conta=collections.Counter()   # vis: (forma, formas por cima) -> chão à vista
    def lim(f):
        k=id(f['g'])
        if k not in ok: ok[k]=(f['g'],f['g'] if f['g'].is_valid else f['g'].buffer(0))
        return ok[k][1]
    tira=collections.defaultdict(set); novos={}
    for y in range(a,b+1):
        if y>a: atual={L[i][0] for i in L}; vis={k:v for k,v in vis.items() if k in atual}; fim={k:v for k,v in fim.items() if k in atual}   # só as contas do ano anterior servem
        V=[f for f in B if f['y0']<=y<=f['y1'] and not f['g'].is_empty]; V.sort(key=lambda f:(f.get('z',1),-f['g'].area)); G=[lim(f) for f in V]; T=shapely.STRtree(G); L={}
        for i,f in enumerate(V):
            j=tuple(sorted(k for k in T.query(G[i],predicate='intersects').tolist() if k>i and V[k]['e']!=f['e'])); ch=(id(f['g']),tuple(id(V[k]['g']) for k in j))
            if ch not in vis: vis[ch]=G[i].difference(unary_union([perto(G[k],G[i].bounds) for k in j])) if j else G[i]
            L[i]=(ch,j)
        tot=collections.Counter()
        for i,f in enumerate(V): tot[nome(f['e'],y)]+=vis[L[i][0]].area
        for i,f in enumerate(V):
            if f.get('z',1) or f['e'][:2]!='c-' or f['g'].area<.05: continue
            ch,j=L[i]; r=vis[ch]; n=nome(f['e'],y)
            if not j or r.area>.05*f['g'].area or tot[n]>r.area*1.5+1e-9: continue
            if ch not in fim:
                fino=r.is_empty or r.buffer(-.04).area<.1*r.area; d=[]
                if fino:
                    for p in pol(r):
                        q=p.buffer(.01); m=max(j,key=lambda k:G[k].intersection(q).area)
                        if G[m].intersects(q): d.append((V[m]['e'],q))
                c=collections.Counter()
                for k in j: c[V[k]['e']]+=G[i].intersection(G[k]).area   # por baixo fica quem mais a cobre: a simplificação das linhas ainda abre frestas
                fim[ch]=[(c.most_common(1)[0][0],f['g'])]+d if fino or r.is_empty else None
            if fim[ch] is None: continue
            tira[id(f)].add(y); conta[n]+=1
            for m,(e,q) in enumerate(fim[ch]): novos.setdefault((ch,m,e,f['c']),(q,set()))[1].add(y)
    out=[]
    for f in B:
        Y=tira.get(id(f))
        if not Y: out.append(f); continue
        i=f['y0']
        for y in sorted(Y)+[None]:
            fim_=(y-1) if y is not None else f['y1']
            if i<=fim_: out.append(dict(f,y0=i,y1=fim_))
            i=(y+1) if y is not None else i
    for (_,_,e,ck),(q,Y) in novos.items():
        Y=sorted(Y); i=Y[0]
        for u,v in zip(Y,Y[1:]+[None]):
            if v!=u+1: out.append(dict(y0=i,y1=u,c=ck,z=0,e=e,g=q,f='remenda.py (costura entre formas)')); i=v
    B[:]=out; print('sobras de fundo:',' · '.join(f'{n} {k}' for n,k in sorted(conta.items(),key=lambda t:str(t[0]))))
