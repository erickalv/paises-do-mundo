# Correções dos nomes por peça, 1650-1659. A divisão parte da de 1660 já corrigida (bloco 1660-1682) e muda só o que era diferente.
# Datas em 31/dez; artigos citados em docs/decisoes/2026-12-23-bloco-1650-1659.md.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Brandemburgo-Prússia'
T='1650-1659'; COI='Índia (Companhia Inglesa das Índias Orientais)'; NADA=None   # NADA: fica o mapa do app
def cl(n,y):
    '''forma da Cliopatria no ano dado'''
    l=[r[3] for r in CL if r[0]==n and r[1]<=y<=r[2]]; assert l,(n,y); return unary_union(l)
def dif(a,b,r=.004): return limpo(a.difference(b.buffer(r)),.006)
def lado(dom,pts,f,mk=20):
    '''a parte de dom mais perto das cidades da facção f (linha solta)'''
    return zona(pol(dom),[(b,a,x) for a,b,x in pts],P=.01,minkm2=mk)[f].buffer(.002)
def d3(nome,ano,*paises):
    '''o que era de `nome` na divisão já corrigida de 1660-1682 (ou de um bloco seguinte)'''
    return unary_union([g.buffer(1e-4) for a in paises for n,g,_ in (D44 if ano<1683 else D43 if ano<1700 else D42 if ano<1715 else D41)[ano][a] if n==nome])
def quem(n,ano=1660): return ' '.join(a for a in D44[ano] if any(x==n for x,_,_ in D44[ano][a]))   # países em que o nome aparece
bola=lambda x,y,r:Point(x,y).buffer(r)
def km(n,g): print(n,'km²',round(km2(g))); return g
d44(T,' '.join(D44[1660]))
RFE='Reino da França'; ESPA='Espanha'; RDN='República das Duas Nações'; DSA='Ducado de Saboia'; VEN='República de Veneza'; CZA='Czarado da Rússia'; NLS='República das Sete Províncias Unidas'; PIN='Povos indígenas do interior da América do Norte'; SUE='Suécia'; DNO='Dinamarca-Noruega'
MOG='Império Mogol'; RAJ0='Reinos rajputes (vassalos do Império Mogol)'; RAJ='Reinos rajputes (tributários dos maratas)'; BG0='Nababado de Bengala'; PER='Pérsia'
# --- Inglaterra, Escócia e Irlanda: Commonwealth e Protetorado; a conquista da Escócia e da Irlanda em 1650-1652 sai das cidades (zonas45.py)
CWE,CW3='Commonwealth da Inglaterra','Commonwealth da Inglaterra, Escócia e Irlanda'; ESCO,IRLA='Reino da Escócia','Reino da Irlanda'
corta('1650-1652',quem('Reino da Inglaterra'),None,CWE,['Reino da Inglaterra']); corta('1653-1659',quem('Reino da Inglaterra'),None,CW3,['Reino da Inglaterra']); corta('1653-1659','GBR',None,CW3,[ESCO]); corta('1653-1659','GBR IRL',None,CW3,[IRLA])
corta('1650-1652','GBR IRL',None,'Irlanda (ocupação inglesa)',[IRLA])
# --- Países Baixos do Sul e norte da França: as praças saem das cidades; Filipeville e Mariemburgo só são cedidas pela paz dos Pireneus (entregues em 1660)
PBE='Países Baixos Espanhóis'; PBO='Países Baixos Espanhóis (ocupação francesa)'
corta(T,'BEL',None,PBE,[RFE]); corta('1650-1657','FRA',None,RFE,['Dunquerque (Inglaterra)'])
corta('1658-1659','BEL',NE['BEL'].intersection(unary_union([bola(2.88,50.85,.12),bola(2.66,51.07,.07),bola(3.12,50.8,.06),bola(3.6,50.85,.08),bola(2.86,51.03,.06)])),PBO,[PBE])   # Ypres, Furnes, Menin, Oudenaarde e Dixmude
corta('1655-1656','BEL',NE['BEL'].intersection(bola(3.82,50.45,.06)),PBO,[PBE])   # Saint-Ghislain, até março de 1657
corta('1650-1656','FRA',NE['FRA'].intersection(bola(5.38,49.52,.1)),PBE,[RFE])   # Montmédy, tomada em agosto de 1657
CAPE=[bola(3.92,49.975,.07),bola(3.24,50.01,.07)]   # La Capelle e Le Catelet, espanholas de 1650 a 1656 e a 1655
corta('1650-1655','FRA',CAPE[0],'Praças da fronteira francesa (ocupação espanhola)',[RFE]); corta('1650-1654','FRA',CAPE[1],'Praças da fronteira francesa (ocupação espanhola)',[RFE])
corta('1652','FRA',NE['FRA'].intersection(unary_union([bola(4.37,49.51,.1),bola(4.9,49.09,.1)])),'Praças da fronteira francesa (ocupação espanhola)',[RFE])   # Rethel e Sainte-Menehould
corta('1653-1659','FRA',NE['FRA'].intersection(bola(4.52,49.92,.08)),'Praças da fronteira francesa (ocupação espanhola)',[RFE])   # Rocroi, com Condé
ORA='Principado de Orange'; corta(T,'FRA',None,ORA,[ORA+' (ocupação francesa)'])   # ocupado em março de 1660
# --- Rossilhão e Catalunha
ROS=ohm('Spain',1655,'FRA').intersection(box(1.6,42.2,3.3,43.0)); km('Rossilhão',ROS); corta('1650-1658','FRA',ROS.buffer(.003),'Rossilhão (ocupação francesa)',[RFE])
# --- Portugal e Espanha
OLI='Olivença (ocupação espanhola)'; corta('1650-1656','ESP',None,'Reino de Portugal',[OLI])   # tomada em maio de 1657
# --- Itália
corta('1650-1651','ITA',NE['ITA'].intersection(bola(8.45,45.13,.09)),'Casale (guarnição francesa)'); corta(T,'ITA',NE['ITA'].intersection(bola(8.42,45.33,.12)),'Vercelli (ocupação espanhola)',[DSA])
corta('1656-1659','ITA',NE['ITA'].intersection(bola(8.64,45.01,.07)),'Ducado de Milão (praças ocupadas pela França)',[ESPA]); corta('1658-1659','ITA',NE['ITA'].intersection(bola(8.74,45.25,.08)),'Ducado de Milão (praças ocupadas pela França)',[ESPA])
# --- Sacro Império: os ducados saxões dos filhos de João Jorge I são de 1656-1657 e já ficam no Eleitorado; guarnições até 1652 e 1654
FRK=NE['DEU'].intersection(bola(8.36,49.53,.06)); corta('1650-1651','DEU',FRK,'Frankenthal (guarnição espanhola)')
VEC=NE['DEU'].intersection(bola(8.29,52.73,.11)); corta('1650-1653','DEU',VEC,'Vechta (guarnição sueca)')
# --- Prússia: feudo polonês até 1655, sueco em janeiro de 1656, soberana desde o tratado de Labiau (novembro de 1656)
DPR=unary_union([ohm('Brandenburg-Prussia',1658,a) for a in('RUS','LTU')]+[ohm('Brandenburg-Prussia',1658,'POL').intersection(box(18.8,53.1,23.2,54.6))]); km('Ducado da Prússia',DPR)
corta('1650-1655','POL RUS LTU',DPR.buffer(.004),'Ducado da Prússia (Brandemburgo, feudo polonês)',[PRU]); corta('1656','POL RUS LTU',DPR.buffer(.004),'Ducado da Prússia (Brandemburgo)',[PRU])
LAUB=lado(d3(PRU,1660,'POL').intersection(box(17.0,53.9,18.3,54.9)),[(17.75,54.54,'l'),(17.49,54.17,'l'),(17.75,54.7,'l'),(17.9,54.62,'l'),(17.03,54.46,'b'),(17.2,54.55,'b'),(17.1,54.1,'b'),(17.3,54.3,'b')],'l'); corta('1650-1656','POL',km('Lauenburg e Bütow',LAUB),RDN,[PRU])   # cedidas em novembro de 1657
# --- Dinamarca e Suécia: Escânia, Blekinge e Bohuslän dinamarquesas até Roskilde (fevereiro de 1658)
SKA=ohm('Denmark–Norway',1650,'SWE'); corta('1650-1657','SWE',km('Escânia, Blekinge e Bohuslän',SKA).buffer(.003),DNO,[SUE])
KUR='Ducado da Curlândia e Semigália'; corta('1658','LVA',None,'Curlândia (ocupação sueca)',[KUR])
# --- Grécia: Tênedos e Lemnos venezianas em 31/12/1656
corta('1656','GRC',NE['GRC'].intersection(box(25.0,39.7,25.5,40.1)),VEN,[IO]); corta('1656','TUR',NE['TUR'].intersection(box(25.9,39.77,26.1,39.87)),VEN,[IO])
# --- China: Ming do Sul (Yongli), Zhoushan, Xiamen
MGS='Ming do Sul (Yongli)'; import chinacid; CHC=lambda provs,nomes,dom=None:lado(adm('CHN',*provs.split(' ')) if dom is None else dom,chinacid.pts(provs.split(' '),nomes),'m')
GXO=CHC('Guangxi','Nanning Baise Hechi Chongzuo'); HUNS=CHC('Hunan','Hengyang Chenzhou Yongzhou Shaoyang Daozhou Wugang Jingzhou-HN Zhijiang'); HUNO=CHC('Hunan','Wugang Jingzhou-HN Zhijiang Yuanling')
SICS=CHC('Sichuan Chongqing','Chengdu Leshan Yaan Xichang Yibin Luzhou Zigong Suining Guangan Neijiang Panzhihua Dujiangyan Chongqing Fuling Fengdu Shizhu Qianjiang Xiushan Hechuan Nanchuan')
QG=[QI]
for t,g in(('1650',unary_union([adm('CHN','Yunnan','Guizhou'),SICS,GXO])),('1651',unary_union([adm('CHN','Yunnan','Guizhou'),SICS])),('1652',unary_union([adm('CHN','Yunnan','Guizhou','Guangxi'),SICS,HUNS])),('1653-1654',unary_union([adm('CHN','Yunnan','Guizhou'),SICS,HUNO,GXO])),('1655-1657',unary_union([adm('CHN','Yunnan','Guizhou'),SICS])),('1658',adm('CHN','Yunnan'))):
    corta(t,'CHN',g.buffer(.004),MGS,QG)
TUN='Reino de Tungning (Taiwan)'; corta('1650','CHN',NE['CHN'].intersection(box(121.7,29.75,122.95,30.9)),'Zhoushan (príncipe de Lu, Ming do Sul)',QG); corta('1655','CHN',NE['CHN'].intersection(box(121.7,29.75,122.95,30.9)),TUN,QG)
corta('1654-1655','CHN',NE['CHN'].intersection(unary_union([bola(117.75,24.45,.4)])),TUN,QG)   # Zhangzhou, de dezembro de 1654 a junho de 1656
FORM='Formosa Holandesa'
# --- Sibéria: a Transbaicália só passa a ter fortes russos em 1653-1658
TRB=km('Transbaicália',lado(d3(CZA,1660,'RUS').intersection(box(105.5,49.2,121,57)),[(107.6,51.83,'b'),(106.6,51.1,'b'),(108.8,51.3,'b'),(113.5,52.03,'b'),(116.58,51.98,'b'),(116.5,50.4,'b'),(118.0,50.2,'b'),(112.4,50.4,'b'),(110.5,51.5,'b'),(107.6,50.7,'b'),(119.5,51.6,'b'),(119.8,53.0,'b'),(109.6,53.62,'r'),(107.7,54.5,'r'),(109.3,55.65,'r'),(104.3,52.3,'r'),(105.9,53.9,'r'),(108.1,57.8,'r'),(115.8,56.3,'r'),(113.0,54.9,'r'),(118.3,56.9,'r'),(121,56,'r')],'b')); corta('1650-1652','RUS',TRB,'Transbaikália (buriates e evenques)',[CZA])
# --- Índia: Quilon holandesa em 31/12/1658; o resto pelas cidades
# --- América do Norte
CBN='Colônias inglesas da América do Norte'; CANF='Nova França (Canadá)'; LUR='Luisiana (reivindicada pela França)'; CARP='Povos das Carolinas (tuscaroras, catawbas, cusabos e outros)'; NES='Vice-Reino da Nova Espanha (Espanha)'; VPE='Vice-Reino do Peru (Espanha)'
corta('1650-1653','CAN USA',None,'Acádia (França)',['Acádia (ocupação inglesa)'])
NEU=NE['CAN'].intersection(unary_union([bola(-80.1,43.2,.75)])); corta('1650','CAN',NEU,'Neutros (attawandarons)')
# --- Caribe e Guianas
corta('1650-1658','HTI',None,'Hispaniola ocidental (bucaneiros, reivindicada pela Espanha)',['Saint-Domingue (França; não reconhecido pela Espanha)'])
WIE='Índias Ocidentais Inglesas'; corta('1650-1654','JAM',None,'Jamaica (Espanha)',[WIE]); corta('1655-1659','JAM',None,'Jamaica (ocupação inglesa)',[WIE])
corta('1650','VIR',None,'Santa Cruz (França)',['Santa Cruz (Ordem de Malta)'])
corta('1650-1653','TTO',None,'Tobago (caribes)',['Tobago (Holanda)']); corta('1654-1659','TTO',None,'Tobago (colônias curlandesa e holandesa)',['Tobago (Holanda)'])
corta('1650-1655','FRA',None,'Povos da Guiana (caribes, aruaques e outros)',['Caiena (Holanda)'])
corta('1652-1653','FRA',None,'Caiena (França)',['Povos da Guiana (caribes, aruaques e outros)'])
corta('1650','SUR',None,'Povos da Guiana (caribes, aruaques e outros)',['Suriname (Inglaterra)'])
corta('1650-1659','ESP',None,'Espanha',['Marrocos'])   # Ceuta e Melilla: o traçado do OpenHistoricalMap as punha em Marrocos
exec(open('africa45.py').read())
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0] in '?*': print('SEM NOME',y,a,n)
