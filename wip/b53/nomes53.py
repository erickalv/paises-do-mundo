# Correções dos nomes por peça, 1475-1499. A divisão parte da de 1500 já corrigida (bloco 1500-1524) e muda só o que era diferente.
# Datas em 31/dez; artigos citados em docs/decisoes/2026-12-23-bloco-1475-1499.md.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Brandemburgo-Prússia'
T='1475-1499'; COI='Índia (Companhia Inglesa das Índias Orientais)'; NADA=None   # NADA: fica o mapa do app
def cl(n,y):
    '''forma da Cliopatria no ano dado'''
    l=[r[3] for r in CL if r[0]==n and r[1]<=y<=r[2]]; assert l,(n,y); return unary_union(l)
def dif(a,b,r=.004): return limpo(a.difference(b.buffer(r)),.006)
def lado(dom,pts,f,mk=20):
    '''a parte de dom mais perto das cidades da facção f (linha solta)'''
    return zona(pol(dom),[(b,a,x) for a,b,x in pts],P=.01,minkm2=mk)[f].buffer(.002)
def d3(nome,ano,*paises):
    '''o que era de `nome` na divisão já corrigida de um bloco seguinte'''
    return unary_union([g.buffer(1e-4) for a in paises for n,g,_ in divide(ano)[a] if n==nome])
def quem(n,ano=1500): return ' '.join(a for a in divide(ano) if a!='Z' and any(x==n for x,_,_ in divide(ano)[a]))   # países em que o nome aparece
def pt(f,txt):
    '''"lon lat;lon lat" -> pontos da facção f'''
    return [(*map(float,q.split()),f) for q in txt.split(';')]
bola=lambda x,y,r:Point(x,y).buffer(r)
def km(n,g): print(n,'km²',round(km2(g))); return g
d52(T,' '.join(a for a in divide(1500) if a!='Z'))
RFE='Reino da França'; ESPA='Espanha'; RDN='República das Duas Nações'; DSA='Ducado de Saboia'; VEN='República de Veneza'; CZA='Czarado da Rússia'; NLS='República das Sete Províncias Unidas'; PIN='Povos indígenas do interior da América do Norte'; SUE='Suécia'; DNO='Dinamarca-Noruega'
MOG='Império Mogol'; RAJ0='Reinos rajputes (vassalos do Império Mogol)'; RAJ='Reinos rajputes (tributários dos maratas)'; BG0='Nababado de Bengala'; PER='Pérsia'; PBE='Países Baixos Espanhóis'; SAX='Eleitorado da Saxônia'; PBH='Países Baixos dos Habsburgo'; SOVI='Antiga Confederação Suíça'; SOF='Saboia (ocupação francesa)'; EPA='Estados Papais'
GDL,POL_='Grão-Ducado da Lituânia','Reino da Polônia'; RJP='Reinos rajputes (Mewar, Marwar, Amber e outros)'; MOI='Império Suri'
def ren(t,de,novo,paises=None):
    """troca o nome em todos os países onde ele aparece em 1500"""
    p=' '.join(paises) if isinstance(paises,list) else paises or quem(de)
    if not p: print('SEM EFEITO',t,de,'(não existe em 1500)'); return
    corta(t,p,None,novo,[de])
GPM='Grão-Principado de Moscou'
def tem(ini,ano=1500): return sorted({n for a in divide(ano) if a!='Z' for n,_,_ in divide(ano)[a] if n and n.startswith(ini)})   # nomes de 1500 que começam assim
def novo(nome,ano,*p):
    """a forma do OHM já repartida ou, se o país não a tem, a forma inteira"""
    try: return ohm(nome,ano,*p).buffer(.01)
    except AssertionError: return unary_union([r['g'] for r in OH.values() if r['n']==nome and r['y0']<=ano<=r['y1']]).buffer(.01)
# --- Rússia: Novgorod até janeiro de 1478, Tver até setembro de 1485, Vyatka até 1489 (Severia, Vyazma e Płock em 'les')
corta('1475-1477','RUS FIN NOR EST',novo('Novgorod Republic',1477),'República de Novgorod',[GPM]); corta('1475-1484','RUS',novo('Principality of Tver',1480),'Grão-Principado de Tver',[GPM])
corta('1475-1488','RUS',unary_union([bola(x,y,.95) for x,y in ((49.66,58.6),(48.35,58.3),(50.18,58.73),(48.9,58.54))]),'Terra de Vyatka',[GPM])
# --- Moldávia: Kilia e Cetatea Albă (Bilhorod) até agosto de 1484
corta('1475-1483','UKR MDA ROU',box(28.0,45.1,30.9,46.7),'Principado da Moldávia',[IO])
# --- Boêmia, Áustria e Hungria: Matias Corvino de fato na Morávia, Silésia e Lusácia desde 1469, em Viena de 1485 a 1490; Sigismundo no Tirol até março de 1490; os condes de Gorízia até 1500
BOE=tem('Reino da Boêmia'); HAB=[AH]+tem('Terras dos Habsburgo'); LAU='Morávia, Silésia e Lusácia (Matias Corvino)'
corta('1475-1489','CZE',adm('CZE','Jihomoravský','Zlínský','Olomoucký','Moravskoslezský'),LAU,BOE); corta('1475-1489','POL DEU',None,LAU,BOE)
corta('1485-1489','AUT',adm('AUT','Wien','Niederösterreich').difference(bola(15.6,48.41,.12)),'Baixa Áustria (ocupação húngara)',HAB)
corta('1475-1489','AUT',adm('AUT','Tirol','Vorarlberg'),'Tirol e Áustria Anterior (Sigismundo)',HAB); corta('1475-1489','DEU FRA CHE',None,'Tirol e Áustria Anterior (Sigismundo)',HAB); corta('1475-1489','ITA',box(10,45.7,12.6,47.3),'Tirol e Áustria Anterior (Sigismundo)',HAB)
corta(T,'AUT ITA SVN',unary_union([bola(12.77,46.83,.3),bola(13.57,45.95,.17)]),'Condado de Gorízia',HAB+['Tirol e Áustria Anterior (Sigismundo)'])
# --- Sacro Império: Württemberg condado até julho de 1495; a Saxônia inteira até a partilha de Leipzig (novembro de 1485)
ren('1475-1494','Ducado de Württemberg','Condado de Württemberg'); 
for n in tem('Eleitorado da Saxônia')+tem('Ducado da Saxônia'): ren('1475-1484',n,'Saxônia (Ernesto e Alberto, governo conjunto)')
corta('1475-1481','DEU',adm('DEU','Thüringen'),'Landgraviato da Turíngia (Guilherme III)',['Saxônia (Ernesto e Alberto, governo conjunto)'])
# Hesse dividida de 1458 a 1500: a parte de Marburg, com o condado de Katzenelnbogen herdado em 1479; Vaud com os suíços de outubro de 1475 a 1476
HES=tem('Landgraviato de Hesse'); KZE=unary_union([bola(8.65,49.87,.2),bola(7.72,50.16,.12),bola(7.98,50.26,.12)])
corta(T,'DEU',unary_union([bola(8.77,50.81,.33),bola(8.67,50.58,.22),bola(8.75,51.03,.2)]),'Landgraviato de Hesse-Marburgo',HES)
corta('1475-1478','DEU',KZE,'Condado de Katzenelnbogen',HES+['Landgraviato de Hesse-Marburgo']); corta('1479-1499','DEU',KZE,'Landgraviato de Hesse-Marburgo',HES)
corta('1475','CHE',adm('CHE','Vaud'),'Vaud (ocupação suíça)',tem('Ducado de Saboia'))
# --- Escandinávia: Sten Sture regente até outubro de 1497
ren('1475-1496','Suécia (União de Kalmar, sob João I)','Suécia (União de Kalmar; regentes Sture)')
# --- Escócia: Berwick até agosto de 1482; o Senhorio das Ilhas até 1493
corta('1475-1481','GBR',bola(-2.01,55.78,.07),'Reino da Escócia',tem('Reino da Inglaterra')); corta('1475-1492','GBR',unary_union([box(-8.8,56.7,-6.95,58.6),box(-7.2,57.75,-6.1,58.6),box(-6.95,56.95,-5.72,57.75),box(-7,56.25,-5.72,56.95),box(-6.6,55.5,-5.68,56.25)]),'Senhorio das Ilhas (MacDonald)',tem('Reino da Escócia'))
# --- Estado borgonhês até a morte de Carlos em Nancy (5 de janeiro de 1477); depois Maria (até março de 1482) e os Habsburgo
BUR='Estado Borgonhês (Carlos, o Temerário)'; PBM='Países Baixos Borgonheses (Maria da Borgonha)'; GUE='Ducado de Gueldres'; FCO=tem('Franco-Condado'); LOR=tem('Ducado da Lorena')+tem('Ducados de Lorena'); PBX=[PBH]+tem('Países Baixos')
corta('1475-1476','BEL NLD LUX FRA DEU',None,BUR,PBX+[GUE]+FCO); corta('1475-1476','FRA',adm('FRA',"Côte-d'Or",'Saône-et-Loire','Somme').union(unary_union([bola(1.62,50.72,.2),bola(3.57,47.8,.2),bola(4.37,48.11,.1)]).intersection(NE['FRA'])),BUR,[RFE])
corta('1477-1481','BEL NLD LUX FRA DEU',None,PBM,PBX); corta('1481','NLD DEU',None,PBM,[GUE]); corta('1482-1491','NLD DEU',None,PBH,[GUE])
corta('1475','FRA',adm('FRA','Meurthe-et-Moselle','Vosges','Moselle'),'Lorena (ocupação borgonhesa)',LOR); ren('1475-1476','Principado-Bispado de Liège','Principado-Bispado de Liège (protetorado borgonhês)')
corta('1475-1479','FRA',adm('FRA','Meuse').difference(bola(5.39,49.16,.14)),'Ducado de Bar (René de Anjou)',LOR)   # René I morre em julho de 1480
corta('1477-1491','FRA',adm('FRA','Pas-de-Calais').difference(bola(2.26,50.75,.17)),RFE,[PBM]+PBX); corta('1479-1492','FRA',None,'Franco-Condado (ocupação francesa)',FCO)
# --- França: Provença até dezembro de 1481, Bretanha até novembro de 1491, Rossilhão francês de março de 1475 a setembro de 1493
corta('1475-1480','FRA',adm('FRA','Bouches-du-Rhône','Var','Alpes-de-Haute-Provence','Alpes-Maritimes'),'Condado da Provença',[RFE])
for n in tem('Ducado da Bretanha'): ren('1475-1490',n,'Ducado da Bretanha')
# --- Espanha: Castela e Aragão com reis próprios até janeiro de 1479; Granada; o Rossilhão; Melilla (1497); as Canárias
CEA='Espanha (Coroas de Castela e Aragão)'; CAS,ARA='Coroa de Castela','Coroa de Aragão'
corta('1475-1492','FRA',None,RFE,[CEA])
corta('1475-1478','ESP',novo('Crown of Aragon',1478,'ESP'),ARA,[CEA]); corta('1475-1478','ITA MLT',None,ARA,[CEA]); corta('1475-1478','ESP',None,CAS,[CEA])
corta('1475','ESP',NE['ESP'].intersection(unary_union([bola(-5.39,41.52,.16),bola(-5.75,41.5,.18)])),'Toro e Zamora (Afonso V de Portugal)',[CAS])
def GRA(y):
    g=novo('Emirate of Granada',1475 if y<1487 else 1487 if y<1489 else 1490,'ESP'); f=[]
    if 1482<=y<=1486: f.append(bola(-3.99,37.0,.1))   # Alhama, fevereiro de 1482
    if 1485<=y<=1486: f.append(box(-6,35.9,-4.62,37.3))   # Ronda e Marbella, maio e junho de 1485
    if y==1486: f.append(bola(-4.15,37.18,.2))   # Loja, maio de 1486
    if y in (1487,1488): f.append(Polygon([(-5.5,35.9),(-3.82,36.5),(-3.86,36.86),(-4.1,36.99),(-4.5,37.1),(-5.5,37.2)]))   # Vélez-Málaga (abril) e Málaga (agosto de 1487)
    if y==1488: f.append(bola(-1.87,37.25,.32))   # Vera e Mojácar, junho de 1488
    return g.difference(unary_union(f)) if f else g
for t,y in (('1475-1481',1481),('1482-1484',1484),('1485',1485),('1486',1486),('1487',1487),('1488',1488),('1489-1491',1490)): corta(t,'ESP',GRA(y),'Emirado de Granada',[CEA,CAS])
GUA='Canárias (guanches e outros povos indígenas)'
for t,x,y,r in (('1475-1482',-15.6,27.95,.4),('1475-1492',-17.87,28.66,.3),('1475-1495',-16.6,28.27,.45)): corta(t,'ESP',bola(x,y,r),GUA,[CEA,CAS])   # Gran Canária (1483), La Palma (1493), Tenerife (1496)
OAT=tem('Reino Oatácida'); corta('1475-1496','ESP',bola(-2.95,35.29,.06),(OAT or ['Reino Oatácida de Fez'])[0],[CEA,CAS])   # Melilla, setembro de 1497
# --- Itália: Milão dos Sforza até setembro de 1499; Gênova do duque de Milão até 1478 e de 1488 a 1499; Pisa de Florença até novembro de 1494; o Polesine de Ferrara até agosto de 1482
MIS='Ducado de Milão (Sforza)'; MIF='Ducado de Milão (sob a França)'; ren('1475-1498',MIF,MIS); corta('1475-1498','ITA',adm('ITA','Cremona'),MIS,[VEN])
LVT=adm('CHE','Ticino').intersection(box(8.3,46.3,8.93,46.65)); BLZ=adm('CHE','Ticino').difference(LVT); corta('1475-1498','CHE',BLZ,MIS,tem('Antiga Conf')); corta('1499','CHE',BLZ,MIF,tem('Antiga Conf'))   # Bellinzona suíça desde abril de 1500; a Leventina já era de Uri
GDF='Gênova (domínio francês)'; ren('1475-1477 1488-1498',GDF,'Gênova (sob o duque de Milão)'); ren('1478-1487',GDF,'República de Gênova')
ren('1475-1493','República de Pisa','República de Florença'); MOD_=tem('Ducado de Ferrara')+tem('Ducado de Módena'); corta('1475-1481','ITA',adm('ITA','Rovigo'),MOD_[0],[VEN])
CBO='Ducado da Romanha (César Bórgia)'; RIM,PES=adm('ITA','Rimini'),bola(12.87,43.88,.14); FOR,IMO=bola(12.04,44.2,.17),bola(11.71,44.35,.12)
corta(T,'ITA',RIM,'Senhorio de Rimini (Malatesta)',[CBO]); corta(T,'ITA',PES,'Senhorio de Pesaro (Sforza)',[CBO])
corta('1475-1479','ITA',FOR,'Forlì (Ordelaffi)',[CBO]); corta('1475-1479','ITA',IMO,'Imola (Riario)',[CBO]); corta('1480-1498','ITA',FOR.union(IMO),'Imola e Forlì (Riario)',[CBO]); corta('1475-1499','ITA',adm('ITA','Forlì-Cesena').difference(FOR.union(IMO)),EPA,[CBO])
NAA='Reino de Nápoles (dinastia de Aragão)'; ren('1475-1495','Reino de Nápoles (Frederico de Aragão)',NAA)
_ap=lambda *p:NE['ITA'].intersection(unary_union([bola(*q) for q in p])); OCI=(16.42,41.27,.09),(17.94,40.63,.11),(18.49,40.15,.09); MNP=(17.1,41.05,.08),(17.22,40.99,.07),(17.3,40.95,.09)
corta('1475-1494','ITA',_ap(*OCI,*MNP),NAA,[VEN]); corta('1495','ITA',_ap(*OCI),NAA,[VEN]); corta('1480','ITA',_ap((18.49,40.15,.12)),IO,[NAA])   # Otranto otomana de agosto de 1480 a setembro de 1481
# --- Levante: Chipre reino até fevereiro de 1489; Lepanto, Modon e Coron venezianas até 1499-1500; Lemnos até 1479; os Tocco nas ilhas Jônicas até 1479
corta('1475-1488','CYP CYN ESB WSB CNM',None,'Reino de Chipre (Lusignan, sob controle veneziano)',['Reino de Chipre (Veneza)']); G_=NE['GRC']
corta('1475-1498','GRC',G_.intersection(bola(21.83,38.39,.1)),VEN,[IO]); corta(T,'GRC',G_.intersection(unary_union([bola(21.7,36.85,.13),bola(21.96,36.8,.1)])),VEN,[IO]); corta('1475-1478','GRC',G_.intersection(bola(25.25,39.9,.35)),VEN,[IO])
CEF,ZAN,LEF=G_.intersection(box(20.3,38.05,20.85,38.52)),G_.intersection(box(20.6,37.6,21.02,37.95)),G_.intersection(box(20.5,38.53,20.98,38.95)); TOC='Condado Palatino de Cefalônia e Zacinto (Tocco)'
corta('1475-1478','GRC',unary_union([CEF,ZAN,LEF]),TOC,[VEN,IO]); corta('1479-1482 1485-1499','GRC',CEF,IO,[VEN]); corta('1479-1482','GRC',ZAN,IO,[VEN])
corta('1475-1478','ALB MNE',bola(19.51,42.07,.24),VEN,[IO]); corta('1475-1477','ALB',unary_union([bola(19.79,41.51,.14),bola(19.65,41.78,.14)]),VEN,[IO])   # Shkodër, Krujë e Lezhë
corta('1475-1495','MNE',bola(18.95,42.4,.24),'Principado da Zeta (Crnojević)',[IO,VEN]); corta('1475-1479','HRV',bola(14.62,45.07,.22),'Krk (Frangipani)',[VEN])
# --- Tarim: Kashgar dos cãs mogóis até 1480; Turfan em Hami de 1473 a 1482, de 1488 a 1491 e de 1493 a 1495
KAS,MGT=tem('Kashgar e Khotan'),tem('Mogulistão'); corta('1475-1479','CHN',bola(75.99,39.47,.9),MGT[0],KAS); corta('1475-1481 1488-1490 1493-1494','CHN',bola(93.5,42.8,1.2),MGT[0],tem('Hami')); ren('1475-1486',MGT[0],'Mogulistão (Yunus Khan)')
# --- Áustria e Golfo sem mudança; Portugal: São Tomé sem colonos até 1485; Américas antes de Colombo
corta('1475-1484','STP',None,NADA); corta('1475-1493','DOM HTI',None,NADA)
AZN='Império Asteca'; corta(T,'MEX GTM',None,NADA,[AZN]); AZT=lambda y:cl('Aztec Triple Alliance',y).intersection(NE['MEX'].union(NE['GTM'])).difference(bola(-98.17,19.35,.22))
for t,y in (('1475-1480',1478),('1481-1485',1484),('1486-1491',1490),('1492-1499',1498)): corta(t,'MEX GTM',AZT(y),AZN,[None])
# Império Inca por etapas, pela Cliopatria, mais a costa chimu (tomada por volta de 1470); o limite do OpenHistoricalMap é o do auge, de 1497 em diante
INC='Império Inca'; IP='PER BOL ECU CHL ARG COL'; IW=unary_union([NE[a] for a in IP.split()]); corta('1475-1496',IP,None,NADA,[INC])
for t,y in (('1475-1481',1478),('1482-1496',1490)): corta(t,IP,cl('Inca Empire',y).union(cl('Chimu Empire',1470)).buffer(.02).intersection(IW),INC,[None])
# --- Schleswig e Holstein: nas mãos do rei da Dinamarca (com o irmão Frederico, menor, desde 1482) até a partilha de 1490
SLW_=Polygon([(8.2,54.31),(8.95,54.3),(9.1,54.36),(9.67,54.32),(10.0,54.36),(10.2,54.42),(10.6,54.6),(11.4,54.35),(11.4,54.6),(10.6,55.1),(9.9,55.6),(8.2,55.6)])   # ao norte do Eider e do Levensau: Schleswig (com Fehmarn)
corta('1475-1489','DEU DNK',SLW_,'Ducado de Schleswig (Dinamarca)',['Schleswig e Holstein (parte de Frederico)']); corta('1475-1489','DEU DNK',None,'Ducado de Holstein (Dinamarca)',['Schleswig e Holstein (parte de Frederico)'])
exec(open('africa53.py').read())
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0] in '?*': print('SEM NOME',y,a,n)
