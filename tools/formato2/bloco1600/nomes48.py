# Correções dos nomes por peça, 1600-1617. A divisão parte da de 1618 já corrigida (bloco 1618-1634) e muda só o que era diferente.
# Datas em 31/dez; artigos citados em docs/decisoes/2026-12-23-bloco-1600-1617.md.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Brandemburgo-Prússia'
T='1600-1617'; COI='Índia (Companhia Inglesa das Índias Orientais)'; NADA=None   # NADA: fica o mapa do app
def cl(n,y):
    '''forma da Cliopatria no ano dado'''
    l=[r[3] for r in CL if r[0]==n and r[1]<=y<=r[2]]; assert l,(n,y); return unary_union(l)
def dif(a,b,r=.004): return limpo(a.difference(b.buffer(r)),.006)
def lado(dom,pts,f,mk=20):
    '''a parte de dom mais perto das cidades da facção f (linha solta)'''
    return zona(pol(dom),[(b,a,x) for a,b,x in pts],P=.01,minkm2=mk)[f].buffer(.002)
def d3(nome,ano,*paises):
    '''o que era de `nome` na divisão já corrigida de 1618-1634 (ou de um bloco seguinte)'''
    return unary_union([g.buffer(1e-4) for a in paises for n,g,_ in (D47 if ano<1635 else D46 if ano<1650 else D45 if ano<1660 else D44 if ano<1683 else D43 if ano<1700 else D42 if ano<1715 else D41)[ano][a] if n==nome])
def quem(n,ano=1618): return ' '.join(a for a in D47[ano] if any(x==n for x,_,_ in D47[ano][a]))   # países em que o nome aparece
bola=lambda x,y,r:Point(x,y).buffer(r)
def km(n,g): print(n,'km²',round(km2(g))); return g
d47(T,' '.join(D47[1618]))
RFE='Reino da França'; ESPA='Espanha'; RDN='República das Duas Nações'; DSA='Ducado de Saboia'; VEN='República de Veneza'; CZA='Czarado da Rússia'; NLS='República das Sete Províncias Unidas'; PIN='Povos indígenas do interior da América do Norte'; SUE='Suécia'; DNO='Dinamarca-Noruega'
MOG='Império Mogol'; RAJ0='Reinos rajputes (vassalos do Império Mogol)'; RAJ='Reinos rajputes (tributários dos maratas)'; BG0='Nababado de Bengala'; PER='Pérsia'; PBE='Países Baixos Espanhóis'; SAX='Eleitorado da Saxônia'
INGL,IRLA,ESCO='Reino da Inglaterra','Reino da Irlanda','Reino da Escócia'# --- Irlanda: a confederação de Hugh O'Neill (Tyrone) até março de 1603; espanhóis em Kinsale em 31/12/1601
CTY='Irlanda (confederação de Tyrone)'; IRL_=unary_union([NE['IRL'],NE['GBR'].intersection(box(-8.2,54.0,-5.4,55.4))]); IRC='''Dungannon -6.77 54.5 a;Omagh -7.3 54.6 a;Strabane -7.46 54.83 a;Enniskillen -7.63 54.35 e;Monaghan -6.97 54.25 a;Cavan -7.36 53.99 a;Donegal -8.11 54.65 b;Ballyshannon -8.19 54.5 b;Letterkenny -7.73 54.95 b;Glenties -8.28 54.79 b;Dungloe -8.36 54.95 b;Carndonagh -7.26 55.25 b
Coleraine -6.67 55.13 i;Ballycastle -6.24 55.2 i;Magherafelt -6.6 54.75 e;Maghera -6.67 54.84 e;Dungiven -6.92 54.93 a;Armagh -6.65 54.35 a;Newry -6.34 54.18 i;Carrickfergus -5.81 54.71 i;Belfast -5.93 54.6 i;Antrim -6.21 54.72 a;Downpatrick -5.72 54.33 i;Derry -7.31 55.0 i;Dundalk -6.4 54.0 i;Carrickmacross -6.72 53.97 a
Sligo -8.47 54.27 b;Manorhamilton -8.18 54.31 e;Carrick-on-Shannon -8.09 53.94 e;Drumshanbo -8.04 54.05 e;Boyle -8.3 53.97 i;Ballina -9.15 54.12 i;Castlebar -9.3 53.86 i;Roscommon -8.19 53.63 i;Longford -7.79 53.73 a;Granard -7.5 53.78 a;Athlone -7.94 53.42 i;Mullingar -7.34 53.52 i;Kells -6.88 53.73 i;Navan -6.68 53.65 i;Drogheda -6.35 53.72 i
Tullamore -7.49 53.27 c;Portlaoise -7.3 53.03 i;Birr -7.91 53.1 c;Dublin -6.26 53.35 i;Rathdrum -6.23 52.93 c;Glenmalure -6.35 52.96 c;Wicklow -6.05 52.98 i;Baltinglass -6.71 52.94 i;Carlow -6.93 52.84 i;Kilkenny -7.25 52.65 i;Wexford -6.46 52.34 i;Waterford -7.11 52.26 i;Galway -9.05 53.27 i;Limerick -8.63 52.66 i;Ennis -8.98 52.84 i;Nenagh -8.2 52.86 i;Naas -6.66 53.22 i;Arklow -6.15 52.8 i
Tralee -9.7 52.27 i;Killarney -9.51 52.06 i;Listowel -9.48 52.45 i;Newcastle West -9.05 52.45 i;Cork -8.47 51.9 i;Bantry -9.45 51.68 d;Castletownbere -9.91 51.65 d;Skibbereen -9.26 51.55 i;Kenmare -9.58 51.88 d;Macroom -8.96 51.9 i;Mallow -8.64 52.14 i;Tipperary -8.16 52.47 i'''
def _irl(ano,reb):   # reb: grupos em armas em 31/12 do ano
    p=[]
    for l in IRC.splitlines():
        for q in l.split(';'): w=q.rsplit(' ',3); p.append((float(w[1]),float(w[2]),'r' if w[3] in reb else 'i'))
    corta(str(ano),'IRL GBR',km('Tyrone '+str(ano),lado(IRL_,p,'r')),CTY,[IRLA])
_irl(1600,'abec'); _irl(1601,'aed'); _irl(1602,'e')
corta('1601','IRL',NE['IRL'].intersection(bola(-8.52,51.7,.08)),'Kinsale (guarnição espanhola)',[IRLA,CTY])
# --- França e Saboia: Bresse, Bugey, Valromey e Gex da Saboia até o tratado de Lyon (17/1/1601); o exército francês ocupava também a Saboia em 31/12/1600
SOF='Saboia (ocupação francesa)'; AIN=lado(adm('FRA','Ain'),[(5.23,46.2,'b'),(5.05,45.84,'b'),(5.03,46.0,'b'),(4.99,46.17,'b'),(5.19,45.91,'b'),(5.69,45.76,'b'),(6.06,46.33,'b'),(5.61,46.15,'b'),(5.36,45.95,'b'),(4.9,46.38,'b'),(4.93,46.44,'b'),(5.65,46.26,'b'),(5.83,46.11,'b'),(5.18,46.33,'b'),(4.77,45.94,'d'),(4.79,46.17,'d'),(4.9,46.0,'d'),(4.9,46.07,'d'),(4.84,46.1,'d')],'b')
corta('1600','FRA',km('Bresse, Bugey e Gex',AIN),SOF,[RFE]); corta('1600','FRA',NE['FRA'].intersection(box(5.4,45.05,7.3,46.5)),SOF,[DSA])
# --- Suécia: Älvsborg penhorada à Dinamarca desde 1612; Kalmar dinamarquesa em 1611 e 1612 (com Öland em 1612); Jämtland e Härjedalen com os suecos em 31/12/1611
corta('1600-1611','SWE',NE['SWE'].intersection(unary_union([bola(11.97,57.7,.205),bola(12.15,57.8,.175)])),SUE,[DNO])
corta('1611-1612','SWE',NE['SWE'].intersection(bola(16.33,56.66,.12)),DNO,[SUE]); corta('1612','SWE',NE['SWE'].intersection(Polygon([(16.32,56.15),(16.55,56.15),(17.25,57.4),(17.0,57.45),(16.6,56.95)])),DNO,[SUE])
corta('1611','SWE',adm('SWE','Jämtland').buffer(.01),'Jämtland e Härjedalen (ocupação sueca)',[DNO])
# --- Boêmia, Morávia, Silésia e Lusácias com os Habsburgo
corta(T,'CZE POL DEU',None,AH,['Boêmia (revolta dos estamentos contra os Habsburgo)'])
# --- Brandemburgo sem a Prússia (até agosto de 1618) nem Cleves, Mark e Ravensberg (até 1609)
EBR='Eleitorado de Brandemburgo'; DP0='Ducado da Prússia (Brandemburgo, feudo polonês)'; DPN='Ducado da Prússia (feudo polonês)'
corta(T,quem(DP0),None,DPN,[DP0]); corta(T,quem(PRU),None,EBR,[PRU])
JUL,BER='Ducado de Jülich (Palatinado)','Ducado de Berg (Palatinado)'; JCB='Ducados de Jülich-Cleves-Berg'; JCC='Jülich-Cleves-Berg (posse conjunta de Brandemburgo e Neuburgo)'; JUI_='Jülich (guarnição holandesa)'; WSE='Wesel (guarnição espanhola)'; PBH='Praças do Baixo Reno (guarnição holandesa)'
OEST=box(5.6,50.4,8.95,52.4)
for t,n in(('1600-1608',JCB),('1609-1613',JCC)):
    corta(t,'DEU NLD',None,n,[JUL,BER]); corta(t,'DEU NLD',OEST,n,[EBR,WSE,PBH])
corta('1600-1608','DEU',None,JCB,[JUI_]); corta('1609','DEU',None,'Jülich (guarnição imperial)',[JUI_]); corta('1614-1617','DEU NLD',OEST,'Cleves, Mark e Ravensberg (Brandemburgo)',[EBR])
# --- Outros Estados do Sacro Império antes das partilhas
corta('1600-1606','DEU',NE['DEU'].intersection(bola(10.78,48.72,.05)),'Cidade Livre de Donauwörth',['Ducado da Baviera'])   # ocupada pela Baviera em dezembro de 1607
corta('1600-1602','DEU',None,'Margraviato de Brandemburgo-Ansbach (com Kulmbach)',['Margraviato de Brandemburgo-Ansbach','Margraviato de Brandemburgo-Bayreuth'])
corta('1600-1602','DEU',None,'Ducado de Saxe-Weimar',['Ducado de Saxe-Altemburgo'])
corta('1600-1602','DEU',None,'Principado de Anhalt',['Principado de Anhalt-Zerbst','Principado de Anhalt-Dessau','Principado de Anhalt-Bernburg','Principado de Anhalt-Köthen'])
corta('1600-1616','DEU',d3('Principado de Luneburgo (Celle)',1650,'DEU').intersection(box(9.55,51.35,10.9,51.97)),'Principado de Brunsvique-Wolfenbüttel',['Principado de Luneburgo (Celle)'])   # Grubenhagen, de Wolfenbüttel de 1596 a 1617
corta('1600-1613','DEU',None,'Ducado do Palatinado-Neuburgo',['Ducado do Palatinado-Sulzbach'])
HKA,HDA='Landgraviato de Hesse-Kassel','Landgraviato de Hesse-Darmstadt'; HMA='Landgraviato de Hesse-Marburgo'; ALTO=box(8.0,50.28,9.6,51.25)
MBG=lado(unary_union([d3(HKA,1650,'DEU'),d3(HDA,1618,'DEU')]).intersection(ALTO),[(8.77,50.81,'m'),(8.92,50.82,'m'),(8.8,51.06,'m'),(8.92,50.87,'m'),(8.87,50.97,'m'),(8.72,50.93,'m'),(8.67,50.58,'m'),(8.96,50.6,'m'),(9.01,50.41,'m'),(9.2,50.64,'m'),(9.27,50.75,'m'),(8.54,50.91,'m'),(8.9,50.72,'m'),(9.3,50.55,'m'),(8.8,50.45,'m'),(9.24,50.92,'k'),(9.19,50.91,'k'),(9.41,51.03,'k'),(9.07,51.12,'k'),(9.27,51.13,'k')],'m')
corta('1600-1603','DEU',km('Hesse-Marburgo',MBG).buffer(.003),HMA,[HKA,HDA])   # Luís IV morreu em outubro de 1604
corta('1604-1617','DEU',MBG.intersection(box(8.3,50.68,9.4,51.25)).buffer(.003),HKA,[HDA])   # a metade de Marburgo ficou com Kassel até 1623
# --- Países Baixos: Ostende holandesa até setembro de 1604; Sluis e Aardenburg espanholas até agosto; Grave até setembro de 1602; Rheinberg holandesa de 1601 a 1606; Oldenzaal e Lingen holandesas até 1605, Grol até 1606
corta('1600-1603','BEL',NE['BEL'].intersection(bola(2.92,51.22,.06)),NLS,[PBE])
ZWF=lado(NE['NLD'].intersection(box(3.3,51.18,4.1,51.43)),[(3.39,51.31,'e'),(3.45,51.27,'e'),(3.49,51.33,'e'),(3.62,51.32,'e'),(3.41,51.37,'e'),(3.57,51.4,'e'),(3.83,51.33,'h'),(3.91,51.27,'h'),(3.68,51.35,'h'),(3.75,51.34,'h')],'e'); corta('1600-1603','NLD',km('Sluis e Aardenburg',ZWF),PBE,[NLS])
corta('1600-1601','NLD',NE['NLD'].intersection(bola(5.74,51.76,.07)),PBE,[NLS]); corta('1601-1605','DEU',NE['DEU'].intersection(bola(6.6,51.55,.05)),'Rheinberg (guarnição holandesa)'); corta('1600 1606-1617','DEU',NE['DEU'].intersection(bola(6.6,51.55,.05)),'Rheinberg (guarnição espanhola)')
corta('1600-1604','NLD',NE['NLD'].intersection(bola(6.93,52.31,.125)),NLS,[PBE]); corta('1600-1605','NLD',NE['NLD'].intersection(unary_union([bola(6.62,52.04,.115),bola(6.57,52.0,.105)])),NLS,[PBE])
corta('1600-1604','DEU',NE['DEU'].intersection(box(7.1,52.25,7.95,52.7)),'Condado de Lingen (Casa de Orange)',[PBE])
# --- Itália: Vercelli tomada pelos espanhóis em julho de 1617 e devolvida em 1618
corta('1617','ITA',NE['ITA'].intersection(bola(8.42,45.32,.1)),'Vercelli (ocupação espanhola)',[DSA])
# --- Rússia: Carélia de Korela (Kexholm) e Íngria russas até a guerra de 1610-1617
KXF=ohm('Tsardom of Russia',1605,'FIN'); corta('1600-1610','FIN',km('Korela na Finlândia',KXF),CZA,[SUE]); KXR=d3(SUE,1618,'RUS').intersection(box(28.6,60.45,34,63.6)); ING=d3(SUE,1618,'RUS').difference(KXR).intersection(box(27.3,58.4,33,60.5))
IGO='Íngria (ocupação sueca)'; KGO='Korela (ocupação sueca)'; corta('1611-1616','FIN',KXF,KGO,[SUE])
KRL=lado(d3(SUE,1618,'RUS').intersection(box(26.5,59.2,34,63.6)),[(30.14,61.03,'k'),(30.69,61.7,'k'),(31.0,61.1,'k'),(30.35,60.75,'k'),(31.5,61.6,'k'),(30.2,60.6,'k'),(31.8,61.9,'k'),(29.9,61.55,'k'),(30.95,62.1,'k'),(28.75,60.71,'v'),(29.0,60.9,'v'),(28.6,60.55,'v'),(29.45,60.33,'v'),(29.6,60.65,'v'),(29.1,61.1,'v'),(28.9,61.3,'v'),(29.8,60.95,'v'),(31.03,59.95,'i'),(30.3,59.9,'i'),(29.1,59.7,'i'),(28.2,59.38,'i'),(28.6,59.37,'i'),(30.1,59.55,'i'),(29.75,60.0,'i'),(30.7,60.15,'i'),(30.0,60.25,'i'),(28.4,59.65,'i'),(31.4,59.75,'i')],'k'); km('Korela na Rússia',KRL)
INR=d3(SUE,1618,'RUS').difference(KRL.buffer(.002)).intersection(unary_union([box(27.6,58.9,31.9,60.02),lado(d3(SUE,1618,'RUS').intersection(box(26.5,59.2,34,63.6)),[(28.75,60.71,'v'),(29.0,60.9,'v'),(28.6,60.55,'v'),(29.45,60.33,'v'),(29.6,60.65,'v'),(29.1,61.1,'v'),(29.8,60.95,'v'),(31.03,59.95,'i'),(30.3,59.9,'i'),(29.1,59.7,'i'),(28.2,59.38,'i'),(28.6,59.37,'i'),(30.1,59.55,'i'),(29.75,60.0,'i'),(30.7,60.15,'i'),(30.0,60.25,'i'),(28.4,59.65,'i'),(31.4,59.75,'i')],'i')])); km('Íngria',INR)
corta('1600-1610','RUS',KRL,CZA,[SUE]); corta('1600-1611','RUS',INR,CZA,[SUE]); corta('1611-1616','RUS',KRL,KGO,[SUE]); corta('1612-1616','RUS',INR,IGO,[SUE])
# (a fronteira com a Polônia-Lituânia, as facções do Tempo das Dificuldades e Novgorod: 'les' e 'smuta', zonas48.py)
# --- Transilvânia: governo imperial (Basta) em 1600 e 1602-1604; Sigismundo Báthory em 1601; Estêvão Bocskai em 1605
TRV='Principado da Transilvânia (vassalo otomano)'; TRD='Principado da Transilvânia (governo imperial)'; TRB='Principado da Transilvânia (revolta de Bocskai)'
corta('1600 1602-1604',quem(TRV),None,TRD,[TRV]) if quem(TRV) else print('TRV sem peça: nome do mapa do app')
# --- Oriente Médio: Cáucaso, Azerbaijão e Nahavand otomanos pelo tratado de 1590 até a guerra de 1603 ('cauc', zonas48.py)
KKP,KKO='Reinos de Kartli e Kakheti (vassalos da Pérsia)','Reinos de Kartli e Kakheti (vassalos otomanos)'; corta('1600-1602',quem(KKP),None,KKO,[KKP])   # tratado de 1590 até a guerra de 1603
corta('1600-1603','ARM',None,IO,[PER]); corta('1600-1601','BHR',None,NADA)
corta('1600-1613','IRN',NE['IRN'].intersection(bola(56.28,27.19,.12)),'Ormuz (Portugal)',[PER])
corta('1600-1607','YEM',None,IO,['Imamato do Iêmen'])   # al-Qasim recuado nas montanhas do norte até a trégua de 1608
corta('1606','SYR TUR',lado(unary_union([NE['SYR'],NE['TUR'].intersection(box(35.6,35.8,38.6,37.6))]).intersection(box(35.6,34.9,39,37.6)),[(37.16,36.2,'j'),(37.12,36.72,'j'),(37.05,36.59,'j'),(37.38,37.06,'j'),(37.95,36.53,'j'),(36.63,35.93,'j'),(36.17,36.59,'j'),(36.16,36.2,'j'),(36.72,35.64,'j'),(37.52,36.37,'j'),(37.38,36.0,'j'),(36.87,36.51,'j'),(37.55,35.6,'j'),(36.75,35.13,'o'),(36.72,34.73,'o'),(35.78,35.52,'o'),(38.0,34.6,'o'),(39.0,35.95,'o'),(38.79,37.16,'o'),(37.98,37.02,'o'),(36.93,37.59,'o'),(36.25,37.07,'o'),(35.98,35.6,'o'),(38.3,36.9,'o'),(38.6,35.9,'o')],'j'),'Alepo (Ali Janbulad)',[IO])
# --- Índia: Khandesh só com Asirgarh em 31/12/1600; Mewar até fevereiro de 1615
corta('1600','IND',NE['IND'].intersection(bola(76.29,21.47,.12)),'Sultanato de Khandesh (Asirgarh)',[MOG])
MEW=lado(d3(RAJ0,1618,'IND').intersection(box(72.4,23.3,75.6,26.2)),[(73.71,24.58,'w'),(73.58,25.15,'w'),(73.87,24.16,'w'),(73.54,24.76,'w'),(73.88,25.07,'w'),(73.4,24.35,'w'),(74.2,24.35,'w'),(73.9,24.75,'w'),(73.55,24.1,'w'),(73.3,24.75,'w'),(73.75,25.35,'w'),(74.63,24.88,'v'),(74.3,24.75,'v'),(74.35,25.3,'v'),(73.32,25.77,'v'),(72.86,24.88,'v'),(73.71,23.84,'v'),(74.44,23.55,'v'),(75.08,25.2,'v'),(74.63,25.35,'v'),(75.07,24.07,'v'),(72.72,24.6,'v'),(73.0,23.83,'v'),(74.68,24.62,'v'),(73.2,25.3,'v'),(74.32,26.1,'v'),(74.05,25.8,'v'),(74.75,24.03,'v'),(73.3,23.6,'v')],'w')
corta('1600-1614','IND',km('Mewar',MEW),'Reino de Mewar (independente)',[RAJ0])
# (Bengala, Koch Hajo, Decão e Mysore: pontos48.txt)
# --- Birmânia: o reino refeito por Nyaungyan e Anaukpetlun ('birm', zonas48.py); Chiang Mai siamesa até 1614
LNA='Lan Na (vassalo da Birmânia)'; corta('1600-1613',quem(LNA),None,'Lan Na (sob suserania de Ayutthaya)',[LNA])
# --- Molucas: Amboina portuguesa até fevereiro de 1605; Ternate espanhola desde abril de 1606
corta('1600-1604','IDN',NE['IDN'].intersection(bola(128.17,-3.69,.13)),'Amboina e Tidore (Portugal)'); corta('1600-1604','IDN',NE['IDN'].intersection(bola(127.4,.69,.07)),'Amboina e Tidore (Portugal)'); corta('1600-1605',quem('Ternate (forte espanhol)'),None,'Índias Orientais Holandesas',['Ternate (forte espanhol)'])
# --- Jurchéns: Hada até 1601, Hoifa até 1607, Ula até janeiro de 1613; Nurhaci só proclama o Jin em 1616
JP='Jin Posterior'; JPA=d3(JP,1618,'CHN','RUS','MNG'); JUP=[(124.87,41.7,'j'),(125.0,41.72,'j'),(125.94,41.73,'j'),(126.2,41.13,'j'),(126.92,41.81,'j'),(125.4,41.3,'j'),(124.2,41.88,'j'),(127.3,42.1,'j'),(125.3,42.05,'j'),(128.2,42.0,'j'),(126.4,41.95,'j'),(127.9,41.45,'j'),(125.0,42.4,'h'),(124.7,42.6,'h'),(125.2,42.55,'h'),(125.68,42.53,'f'),(126.05,42.68,'f'),(126.3,42.75,'f'),(125.9,42.95,'f'),(126.8,42.7,'f'),
 (126.55,43.84,'u'),(126.47,44.07,'u'),(126.95,44.4,'u'),(126.5,44.85,'u'),(127.35,43.72,'u'),(126.0,43.5,'u'),(127.15,44.9,'u'),(125.7,44.1,'u'),(126.75,43.3,'u'),(125.98,45.0,'u'),(128.23,43.37,'e'),(130.36,42.86,'e'),(129.5,44.34,'e'),(129.5,42.9,'e'),(128.7,43.9,'e'),(130.0,43.3,'e'),(131.0,43.2,'e'),(129.4,43.6,'e'),(130.9,44.4,'e'),(128.9,42.5,'e'),(130.5,45.1,'e')]
JJ={f:lado(JPA,JUP,f,100).buffer(.004) for f in 'jhfue'}; TJU='Tribos jurchéns'
for f in JJ: km('Jurchéns '+f,JJ[f])
corta('1600-1617','CHN',lado(JPA,JUP+[(123.92,41.87,'m'),(123.85,41.6,'m'),(123.95,42.1,'m')],'m',100).buffer(.004),'Dinastia Ming',[JP])   # Fushun só cai em maio de 1618
JPC=quem(JP); corta('1600','CHN',JJ['h'],'Hada (jurchéns)',[JP]); corta('1600-1606','CHN',JJ['f'],'Hoifa (jurchéns)',[JP]); corta('1600-1612',JPC,JJ['u'],'Ula (jurchéns)',[JP]); corta('1600-1612',JPC,JJ['e'],TJU,[JP]); corta('1600-1615',JPC,None,'Jurchéns de Jianzhou (Nurhaci)',[JP])
# --- Kinmen, Matsu e Penghu: dos Ming
corta(T,'TWN',NE['TWN'].intersection(unary_union([box(118,24.2,118.7,24.7),box(119.7,25.8,120.7,26.5),box(119.2,23.1,119.8,23.9)])),'Dinastia Ming')
corta(T,'HKG',None,'Dinastia Ming')
# --- Japão antes do xogunato (fevereiro de 1603)
corta('1600-1602','JPN',None,NADA,['Japão (xogunato Tokugawa)'])
# --- Tuat e Gourara: guarnição marroquina da conquista de al-Mansur (entre 1583 e 1588) até a morte dele, em agosto de 1603
corta('1600-1602','DZA',box(-2.2,26.3,1.7,30.2),'Tuat e Gourara (ocupação marroquina)',['Tuat, Gourara e Tidikelt (oásis independentes)'])
# --- Marrocos: um só reino até a morte de al-Mansur (agosto de 1603); Larache espanhola em novembro de 1610, La Mamora em agosto de 1614
MAR_='Marrocos'; corta('1600-1609','MAR',None,MAR_,['Larache (Espanha)']); corta('1600-1613','MAR',None,MAR_,['La Mamora (Espanha)']); corta('1600-1602','MAR',None,'Sultanato Saadiano (Marrocos)',[MAR_])
# --- Américas: antes de Jamestown (maio de 1607), Quebec (julho de 1608), Cuper's Cove (1610), Bermudas (1612) e Belém (janeiro de 1616) vale o mapa do app
CBN,NHO,NFR,ACA='Colônias inglesas da América do Norte','Novos Países Baixos (Holanda)','Nova França (Canadá)','Acádia (França)'
corta('1600-1606','USA',None,'Povos algonquinos do litoral (powhatans, narragansetts, abenakis e outros)',[CBN,NHO])   # antes de Jamestown a costa é dos seus povos (as zonas separam lenapes, susquehannocks e haudenosaunee); o mapa do app deixava trechos sem nome
corta('1600-1607',quem(NFR),None,NADA,[NFR]); corta('1600-1604 1607-1609',quem(ACA),None,NADA,[ACA]); corta('1600-1609','CAN',None,NADA,['Terra Nova'])
corta('1600-1611','BMU',None,NADA)
corta('1600-1605','HTI',None,'Santo Domingo (Espanha)')   # as despovoações de 1605-1606 deixaram o oeste aos bucaneiros
EBR_='Estado do Brasil (Portugal)'; corta('1600-1615','BRA',adm('BRA','Pará','Amapá','Tocantins').buffer(.01),NADA,[EBR_]); corta('1600-1614','BRA',adm('BRA','Maranhão').buffer(.01),NADA,[EBR_]); corta('1600-1611','BRA',adm('BRA','Piauí','Ceará').buffer(.01),NADA,[EBR_])
corta('1612-1614','BRA',adm('BRA','Maranhão').intersection(bola(-44.28,-2.62,.42)),'França Equinocial (São Luís)')
ESS='Essequibo (Holanda)'; corta('1600-1615',quem(ESS),None,NADA,[ESS])
TRP='Reino de Tripura'; corta('1600-1617','IND',adm('IND','Tripura'),TRP,[MOG])   # dinastia Manikya; ocupação mogol de 1618 a 1625; tutela britânica desde 1761 (Wikipedia: Kingdom of Tripura, Kalyan Manikya)
exec(open('africa48.py').read())
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0] in '?*': print('SEM NOME',y,a,n)
