# Correções dos nomes por peça, 1325-1349. A divisão parte da de 1350 já corrigida (bloco 1350-1374) e muda só o que era diferente.
# Datas em 31/dez; artigos citados em docs/decisoes/2026-12-23-bloco-1325-1349.md.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Brandemburgo-Prússia'
T='1325-1349'; COI='Índia (Companhia Inglesa das Índias Orientais)'; NADA=None   # NADA: fica o mapa do app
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
def quem(n,ano=1350): return ' '.join(a for a in divide(ano) if a!='Z' and any(x==n for x,_,_ in divide(ano)[a]))   # países em que o nome aparece
def pt(f,txt):
    '''"lon lat;lon lat" -> pontos da facção f'''
    return [(*map(float,q.split()),f) for q in txt.split(';')]
bola=lambda x,y,r:Point(x,y).buffer(r)
def km(n,g): print(n,'km²',round(km2(g))); return g
d58(T,' '.join(a for a in divide(1350) if a!='Z'))
RFE='Reino da França'; ESPA='Espanha'; RDN='República das Duas Nações'; DSA='Ducado de Saboia'; VEN='República de Veneza'; CZA='Czarado da Rússia'; NLS='República das Sete Províncias Unidas'; PIN='Povos indígenas do interior da América do Norte'; SUE='Suécia'; DNO='Dinamarca-Noruega'
MOG='Império Mogol'; RAJ0='Reinos rajputes (vassalos do Império Mogol)'; RAJ='Reinos rajputes (tributários dos maratas)'; BG0='Nababado de Bengala'; PER='Pérsia'; PBE='Países Baixos Espanhóis'; SAX='Eleitorado da Saxônia'; PBH='Países Baixos dos Habsburgo'; SOVI='Antiga Confederação Suíça'; SOF='Saboia (ocupação francesa)'; EPA='Estados Papais'
GDL,POL_='Grão-Ducado da Lituânia','Reino da Polônia'; RJP='Reinos rajputes (Mewar, Marwar, Amber e outros)'; MOI='Império Suri'
def ren(t,de,novo,paises=None):
    """troca o nome em todos os países onde ele aparece em 1350"""
    p=' '.join(paises) if isinstance(paises,list) else paises or quem(de)
    if not p: print('SEM EFEITO',t,de,'(não existe em 1350)'); return
    corta(t,p,None,novo,[de])
GPM='Grão-Principado de Moscou'
def tem(ini,ano=1350): return sorted({n for a in divide(ano) if a!='Z' for n,_,_ in divide(ano)[a] if n and n.startswith(ini)})   # nomes de 1350 que começam assim
def novo(nome,ano,*p):
    """a forma do OHM já repartida ou, se o país não a tem, a forma inteira"""
    try: return ohm(nome,ano,*p).buffer(.01)
    except AssertionError: return unary_union([r['g'] for r in OH.values() if r['n']==nome and r['y0']<=ano<=r['y1']]).buffer(.01)
def em(cc,*q): return NE[cc].intersection(unary_union([bola(*p) for p in q]))
def um(ini,*alt):
    """o primeiro nome de 1350 que começa assim"""
    for q in (ini,)+alt:
        l=tem(q)
        if l: return l[0]
    print('NOME NÃO ACHADO',ini); return ini
HOO='Horda de Ouro'; IO='Império Otomano'; BIZ='Império Bizantino'; G_=NE['GRC']; BOL='Reino da Boêmia (dinastia de Luxemburgo)'; HUN_=um('Reino da Hungria')
T_=lambda *p: sorted({n for q in p for n in tem(q)})   # todos os nomes de 1350 que começam assim
def rt(t,p,novo_):
    """troca o nome de tudo o que em 1350 começa por p"""
    for n in T_(*([p] if isinstance(p,str) else p)): ren(t,n,novo_)
MER='Sultanato Merínida'; CHA='Canato de Chagatai'; IC='ITA'; TSC='Senhorio de Verona (Della Scala)'
# --- Estepe e leste: a marca da Moldávia só depois da vitória húngara sobre a Horda (1345-1346); Suzdal sem Nizhny Novgorod até 1341
ren('1325-1345','Moldávia (marca da Hungria)',HOO); rt('1325-1340','Principado de Nizhny','Principado de Suzdal')
rt('1325-1346','Moghul',CHA); rt('1325-1346','Ulus Chagatai',CHA)
# Estônia dinamarquesa até a venda à Ordem (agosto de 1346)
corta('1325-1345','EST',adm('EST','Harju','Lääne-Viru','Ida-Viru'),'Estônia (Dinamarca)',T_('Ordem','Estado da Ordem','Livônia','Confed','Terra'))
# --- o que ainda vinha com nome de 1363 em diante: restos do Estado Borgonhês (cada um volta ao dono de antes) e a Morávia, do rei até 1333, do filho Carlos até dezembro de 1349
BF0='Estado Borgonhês (Filipe, o Ousado)'; LX0='Condado de Luxemburgo (Carlos IV)'; corta('1325-1349','DEU',box(7,52,8,52.8),'Condado de Tecklenburg',[BF0]); corta('1325-1349','DEU',box(5.9,51.1,6.5,51.8),tem('Ducado de Gueldres')[0],[BF0]); corta('1325-1349','DEU',None,LX0,[BF0])
corta('1325-1349','FRA',box(5.2,49.2,5.6,49.7),LX0,[BF0]); corta('1325-1349','FRA',None,'Reino da França',[BF0]); MOJ='Margraviato da Morávia (Jobst)'
ren('1325-1333',MOJ,'Reino da Boêmia (dinastia de Luxemburgo)'); ren('1334-1348',MOJ,'Margraviato da Morávia (Carlos)'); ren('1349',MOJ,'Margraviato da Morávia (João Henrique)')
# --- Império: Silésia dos Piastas até as homenagens de 1327 a 1331; Jawor de Henrique I até 1346; Görlitz até 1329
SWN='Ducado de Świdnica-Jawor (Bolko II)'; SIL='Ducados da Silésia (Piastas)'; ren('1325-1345',SWN,'Ducados de Świdnica e Jawor')
SLB=box(14.4,50.2,17.95,52.3); BRE=bola(17.03,51.1,.35)
corta('1325-1326','POL',None,SIL,[BOL]); corta('1327-1328','POL',SLB.difference(BRE),SIL,[BOL]); corta('1329-1330','POL',bola(16.1,51.66,.35),SIL,[BOL])
corta('1325-1328','DEU POL',bola(15.0,51.12,.25),'Ducados de Świdnica e Jawor',[BOL,'Ducados da Silésia (Piastas)'])
LEG=bola(16.15,51.3,.21); corta('1325-1328','POL',LEG,SIL,[SWN,'Ducados de Świdnica e Jawor']); corta('1329-1349','POL',LEG,BOL,[SWN,'Ducados de Świdnica e Jawor'])   # Legnica: nunca foi de Bolko; homenagem à Boêmia em 1329
# Habsburgo: Frederico, o Belo, até janeiro de 1330, Alberto II e Otão até fevereiro de 1339; Caríntia, Carníola e Tirol de Henrique até abril de 1335; Tirol de Margarida; Lucerna até 1332
HA2='Terras dos Habsburgo (Alberto II)'; HBN=lambda y:'Terras dos Habsburgo (Frederico, o Belo)' if y<1330 else 'Terras dos Habsburgo (Alberto II e Otão)' if y<1339 else HA2
TIW='Condado do Tirol (Margarida e os Wittelsbach)'; HTK='Tirol, Caríntia e Carníola (Henrique)'
corta('1325-1334','AUT ITA SVN',adm('AUT','Kärnten').union(NE['SVN'].intersection(box(13.6,45.35,15.05,46.55))),HTK,[HA2]); ren('1325-1334',TIW,HTK); ren('1335-1340',TIW,'Condado do Tirol (Margarida e João Henrique)')
CHF=T_('Antiga Conf'); corta('1325-1331','CHE',adm('CHE','Lucerne'),HA2,CHF); ren('1325-1329',HA2,HBN(1325)); ren('1330-1338',HA2,HBN(1330))
# Baviera: a Alta de Luís IV; a Baixa à parte até dezembro de 1340; tudo de Luís IV até outubro de 1347 e dos filhos até a partilha de setembro de 1349; o Palatinado com ele até a paz de Pavia (agosto de 1329)
ABV='Alta Baviera (Luís V e Meinardo)'; BAE='Ducado da Baviera (Estêvão II)'
ren('1325-1339',BAE,'Baixa Baviera (Henrique XIV, Otão IV e Henrique XV)'); ren('1325-1339',ABV,'Alta Baviera (Luís IV)'); ren('1340-1346',ABV,'Ducado da Baviera (Luís IV)'); ren('1340-1346',BAE,'Ducado da Baviera (Luís IV)')
ren('1347-1348',ABV,'Ducado da Baviera (filhos de Luís IV)'); ren('1347-1348',BAE,'Ducado da Baviera (filhos de Luís IV)'); rt('1325-1328',('Eleitorado do Palatinado','Condado do Palatinado','Condado Palatino','Palatinado'),'Alta Baviera (Luís IV)')
ren('1325-1329','Principado de Lüneburg (Guilherme II)','Principado de Lüneburg (Otão II)'); rt('1325-1347',('Ducado de Meck','Mecklemb'),'Senhorio de Mecklemburgo'); rt('1325-1335','Marquesado de Jülich','Condado de Jülich'); rt('1325-1338','Ducado de Gueldres','Condado de Gueldres')
ren('1325-1348','Turíngia e Meissen (Wettin, terras indivisas)','Turíngia e Meissen (Frederico II)')
# --- Países Baixos: Luxemburgo de João, o Cego, até agosto de 1346; Flandres de Luís I até a mesma batalha de Crécy, com as três cidades de Artevelde no governo de 1338 a 1344
ren('1325-1345','Condado de Luxemburgo (Carlos IV)','Condado de Luxemburgo (João, o Cego)'); FLA='Condado de Flandres (Luís de Male)'; ren('1325-1337',FLA,'Condado de Flandres (Luís I)'); ren('1338-1344',FLA,'Flandres (Gante, Bruges e Ypres)'); ren('1345',FLA,'Condado de Flandres (Luís I)')
# --- Polônia: Płock, ducado masóvio (vassalo da Boêmia desde 1329) até a morte de Boleslau III, em 1351
corta('1325-1349','POL',box(19.3,52.38,20.45,52.95),'Ducado da Masóvia',T_('Reino da Polônia'))
# --- França: Borgonha, Artois e Franco-Condado; Calais até agosto de 1347; o reino de Maiorca; o Delfinado independente até julho de 1349; Avinhão vendida ao papa em junho de 1348
FRV='Borgonha, Artois e Franco-Condado (Filipe de Rouvres)'; ATM='Artois (Mahaut)'; AJO='Artois e Franco-Condado (Joana II)'; BEU='Borgonha, Artois e Franco-Condado (Eudes IV)'
corta('1325-1328','FRA',adm('FRA','Doubs','Jura','Haute-Saône'),'Franco-Condado (Joana II)',[FRV]); ren('1325-1328',FRV,ATM); ren('1329',FRV,AJO); ren('1330-1348',FRV,BEU); rt('1325-1346',('Calais','Pale de Calais'),RFE)
ARA='Coroa de Aragão'; MAI='Reino de Maiorca'; corta('1325-1348','FRA',bola(3.88,43.61,.15),MAI,None); corta('1325-1342','ESP',NE['ESP'].intersection(box(1.0,38.5,4.6,40.3)),MAI,[ARA]); corta('1325-1343','FRA',adm('FRA','Pyrénées-Orientales'),MAI,None); corta('1325-1343','ESP',bola(1.93,42.43,.2),MAI,[ARA])
DLF=adm('FRA','Isère','Hautes-Alpes'); corta('1325-1332','FRA',DLF,'Delfinado (Guigues VIII)',[RFE]); corta('1333-1348','FRA',DLF,'Delfinado (Humberto II)',[RFE]); corta('1349','FRA',DLF,'Delfinado (herdeiro da França)',[RFE])
BRI='Bretanha (disputada entre Blois e Montfort)'; ren('1325-1340',BRI,'Ducado da Bretanha (João III)')
PRV='Condado da Provença (Roberto)'; corta('1325-1347','FRA',bola(4.81,43.95,.06),(T_('Condado da Proven') or ['Condado da Provença'])[0],T_('Avin','Avign','Estados Papais')); [corta('1325-1342','FRA ITA',None,PRV,[n]) for n in T_('Condado da Proven')]
# --- Nápoles, Sicília, Sardenha e Córsega
NAD='Reino de Nápoles (disputado entre Joana I e Luís da Hungria)'; ren('1325-1342',NAD,'Reino de Nápoles (Roberto)'); ren('1343-1346',NAD,'Reino de Nápoles (Joana I)')
SIC='Reino da Sicília (Luís)'; ren('1325-1336',SIC,'Reino da Sicília (Frederico III)'); ren('1337-1341',SIC,'Reino da Sicília (Pedro II)'); corta('1325','ITA',bola(9.11,39.22,.1),'República de Pisa',[ARA]); GEN='República de Gênova'
corta('1325-1346','FRA',adm('FRA','Haute-Corse','Corse-du-Sud'),'Córsega (senhores da ilha)',None)
# --- Lombardia e Vêneto: os Visconti crescem de Milão com Azzone (1329-1339) e Luchino; Mastino II della Scala no auge de 1329 a 1337
MIS='Senhorio de Milão (Visconti)'; SCA=um('Senhorio de Verona','Verona'); FER=um('Ducado de Ferrara, M'); FLO=um('República de Florença'); VEN='República de Veneza'; EPA='Estados Papais'; MON=um('Marquesado de Monferrato','Monferrato'); GON=um('Senhorio de Mântua','Marquesado de Mântua','Mântua'); JBO='Parma, Módena e Reggio (João da Boêmia)'
def cid(q,*l):
    """uma cidade e o seu contado, ano a ano: (anos, nome)"""
    g=unary_union([bola(*p) for p in (q if isinstance(q,list) else [q])]); de=T_('Senhorio','Marquesado','Comuna','República','Estados Papais','Ducado','Pavia','Bolonha')+[MIS,SCA,FER,FLO,VEN,EPA,MON,GON]
    for t,n in l: corta(t,'ITA',g,n,de)
cid((9.08,45.85,.25),('1325-1334','Senhorio de Como (Rusca)')); cid((9.5,45.31,.12),('1325-1334','Comuna de Lodi')); cid((9.67,45.7,.28),('1325-1331','Comuna de Bérgamo')); cid((10.22,45.54,.33),('1325-1331','Comuna de Bréscia'),('1332-1336',SCA))
cid((8.42,45.32,.2),('1325-1333','Comuna de Vercelli')); cid((8.62,45.45,.14),('1325-1331','Senhorio de Novara (Tornielli)')); cid((10.02,45.13,.18),('1328-1333','Comuna de Cremona')); cid((9.69,45.05,.22),('1325-1335',EPA)); cid((8.2,44.9,.2),('1325-1339','Comuna de Asti')); cid((8.61,44.91,.16),('1325-1347','Comuna de Alessandria')); cid((8.86,44.89,.1),('1325-1346','Comuna de Tortona'))
cid((10.33,44.8,.25),('1325-1330',EPA),('1331-1332',JBO),('1333-1334','Senhorio de Parma (Rossi)'),('1335-1340',SCA),('1341-1343','Senhorio de Parma (da Correggio)'),('1344-1345',FER))
cid((10.93,44.64,.2),('1325-1326','Senhorio de Mântua (Bonacolsi)'),('1327-1330',EPA),('1331-1332',JBO),('1333-1335','Senhorio de Módena (Pio)')); cid((10.63,44.7,.2),('1325-1330',EPA),('1331-1332',JBO),('1333-1334','Senhorio de Reggio (Fogliani)'))
ren('1325-1335',FER,'Marquesado de Ferrara')   # Módena voltou aos Este em 1336
ren('1325-1327',GON,'Senhorio de Mântua (Bonacolsi)'); rt('1325-1330','Pavia',MIS)
CAR='Senhorio de Pádua (Carrara)'; ren('1328-1336',CAR,SCA); corta('1325-1328','ITA',adm('ITA','Treviso'),'Senhorio de Treviso',[VEN]); corta('1329-1338','ITA',adm('ITA','Treviso'),SCA,[VEN]); rt('1325-1336','Belluno e Feltre',SCA)
# --- Toscana e Estados Papais: Castruccio em Lucca até setembro de 1328, os della Scala de 1335 a 1341, Florença um ano e Pisa desde julho de 1342; Arezzo dos Tarlati até 1337 e de Florença até 1343; Bolonha do legado de 1327 a 1334 e dos Pepoli de 1337 a 1350
LUC=unary_union([d3(n,1375,'ITA') for n in tem('República de Lucca',1375)+tem('Senhorio de Lucca',1375)+tem('Lucca',1375)]); PSA=T_('República de Pisa')
CASL='Senhorio de Lucca (Castruccio Castracani)'; corta('1325-1327','ITA',LUC,CASL,PSA); corta('1328-1334','ITA',LUC,'Senhorio de Lucca (Spinola, João da Boêmia e Rossi)',PSA); corta('1335-1340','ITA',LUC,SCA,PSA); corta('1341','ITA',LUC,FLO,PSA)
corta('1325-1327','ITA',bola(10.92,43.95,.15),CASL,[FLO]); corta('1328-1330','ITA',bola(10.92,43.95,.15),'Comuna de Pistoia',[FLO]); corta('1325-1346','ITA',bola(10.85,43.68,.06),'Comuna de San Miniato',[FLO])
rt('1325-1336','Comuna de Arezzo','Senhorio de Arezzo (Tarlati)'); rt('1337-1342','Comuna de Arezzo',FLO)
BLN=unary_union([d3(n,1400,'ITA') for n in tem('Comuna de Bolonha',1400)]); cid2=lambda t,n: corta(t,'ITA',BLN,n,[MIS,EPA])
cid2('1325-1326','Comuna de Bolonha'); cid2('1327-1333',EPA); cid2('1334-1336','Comuna de Bolonha'); cid2('1337-1349','Senhorio de Bolonha (Pepoli)')
rt('1327-1332','Forlì',EPA); rt('1327-1338','Faenza',EPA); rt('1325-1337','Viterbo',EPA)
# --- Ibéria: Algeciras merínida de 1329 a março de 1344 e granadina antes; Gibraltar castelhana até junho de 1333; Ronda granadina até 1329; Alcalá la Real até 1341
GRA=um('Reino de Granada','Emirado de Granada'); CAS=um('Coroa de Castela'); ALG_=bola(-5.46,36.12,.08)
corta('1325-1328','ESP',ALG_,GRA,[CAS]); corta('1329-1343','ESP',ALG_,MER,[CAS]); corta('1325-1332','ESP GIB',bola(-5.35,36.14,.05),CAS,[MER]); corta('1325-1328','ESP',bola(-5.17,36.74,.25),GRA,[MER]); corta('1325-1340','ESP',bola(-3.93,37.46,.15),GRA,[CAS])
# --- Escócia: Berwick inglesa desde julho de 1333; o sul cedido por Balliol em 1334 e retomado até 1341; o sul de novo depois de Neville's Cross (outubro de 1346); Man escocesa até 1333
ESC='Reino da Escócia'; ING=um('Reino da Inglaterra'); SULE=adm('GBR','Scottish Borders','Dumfries and Galloway','East Lothian','Midlothian','Edinburgh','West Lothian'); FRO=adm('GBR','Scottish Borders').union(bola(-3.4,55.1,.25))
corta('1333','GBR',bola(-2.0,55.78,.12),ING,[ESC]); corta('1334-1340','GBR',SULE,'Sul da Escócia (ocupação inglesa)',[ESC]); corta('1341-1345','GBR',bola(-2.0,55.78,.12),ING,[ESC]); corta('1346-1349','GBR',FRO,'Sul da Escócia (ocupação inglesa)',[ESC])
corta('1325-1332',' '.join(a for a in ('IMN','GBR') if a in D[1330]),NE['IMN'] if 'IMN' in NE else bola(-4.55,54.23,.35),ESC,None)
# --- Escandinávia: Escânia, Halland e Blekinge dinamarquesas até 1332; a Dinamarca sem rei de 1332 a 1340, nas mãos dos condes de Holstein
SWG='Reino da Suécia (Magnus IV)'; DAN=um('Reino da Dinamarca','Dinamarca'); corta('1325-1331','SWE',adm('SWE','Skåne','Blekinge','Halland'),DAN,[SWG]); ren('1332-1339',DAN,'Dinamarca (condes Gerardo III e João III de Holstein)')
# --- Bálcãs: a Sérvia é reino até abril de 1346; Ohrid, Prilep, Kastoria e Strumica tomadas em 1334, Vodena por volta de 1343, Serres em setembro de 1345, Épiro e Tessália em 1348; Bulgária de Miguel Shishman até julho de 1330; Plovdiv bizantina de 1323 a 1344
SEB='Império Sérvio'; SRK='Reino da Sérvia'; BGA='Império Búlgaro (João Alexandre)'; BU=NE['BGR']
MKS=NE['MKD'].intersection(Polygon([(20.4,40.7),(20.4,41.7),(21.2,41.7),(21.75,41.6),(22.2,41.45),(22.4,41.6),(23.05,41.7),(23.05,41.0),(21,40.7)])); corta('1325-1333','MKD',MKS,BIZ,[SEB])
corta('1325-1333','GRC',bola(21.27,40.52,.35),BIZ,[SEB]); corta('1325-1342','GRC',bola(22.05,40.8,.25),BIZ,[SEB]); corta('1325-1344','GRC',em('GRC',(23.55,41.09,.35),(24.15,41.05,.35)).union(G_.intersection(box(23.45,39.9,24.5,40.75))),BIZ,[SEB]); corta('1325-1345','GRC',bola(22.2,40.52,.2),BIZ,[SEB])
TSS=unary_union([d3(n,1375,'GRC') for n in tem('Tessália',1375)]); EPS=unary_union([d3(n,1375,'GRC') for n in tem('Despotado do Épiro',1375)+tem('Arta',1375)])
corta('1325-1332','GRC',TSS,'Tessália (Gabrielopoulos)',[SEB]); corta('1333-1347','GRC',TSS,BIZ,[SEB]); corta('1325-1336','GRC',EPS,'Despotado do Épiro (Orsini)',[SEB]); corta('1337-1347','GRC',EPS,BIZ,[SEB]); ren('1325-1345',SEB,SRK)
corta('1325-1343','BGR',BU.intersection(box(24.0,41.55,25.9,42.35)),BIZ,[BGA]); ren('1325-1329',BGA,'Império Búlgaro (Miguel Shishman)'); ren('1330',BGA,'Império Búlgaro (João Estêvão)')
rt('1325-1348','Despotado da Moreia',BIZ); corta('1342-1349','GRC',bola(22.94,40.64,.12),'Tessalônica (zelotas)',[BIZ])
rt('1325-1328',('Quios','Chios'),'Quios (Zaccaria)'); rt('1329-1345',('Quios','Chios'),BIZ); rt('1325-1343','Esmirna','Beilhique de Aydın')
# --- Cáucaso: Imereti à parte até 1330
corta('1325-1329','GEO',box(41.5,41.7,43.4,43.3),'Reino de Imereti',T_('Reino da Geórgia','Geórgia'))
# --- Ásia: Kamakura até julho de 1333, a restauração Kenmu até 1336, a corte de Yoshino desde dezembro de 1336; Phayao até 1338; Bali até 1343
rt('1325-1332',('Xogunato Ashikaga','Japão (xogunato','Corte do Sul'),'Xogunato Kamakura'); rt('1333-1335',('Xogunato Ashikaga','Japão (xogunato','Corte do Sul'),'Japão (Restauração Kenmu)')
AY_=T_('Reino de Ayutthaya'); KH_=um('Reino do Camboja','Império Khmer')   # Ayutthaya é de março de 1351: o planalto de Khorat era khmer (Cliopatria até 1374) e Tak, de Sukhothai
if AY_: corta(T,'THA LAO KHM',box(101.2,13.0,105.8,18.6),KH_,AY_); corta(T,'THA MMR',None,T_('Reino de Sukhothai')[0],AY_)
corta('1325-1337','THA',bola(99.9,19.17,.35),'Reino de Phayao',T_('Reino de Lan Na','Lan Na')); corta('1325-1342','IDN',adm('IDN','Bali'),'Reino de Bali (Bedahulu)',None)
# --- Moscou de Daniel e dos filhos: principado pequeno dentro das terras do grão-príncipe de Vladimir até 1327 (funda.txt dá o nome Vladimir ao grão-principado). Wikipedia: Principality of Moscow, Daniel of Moscow, Yury of Moscow
corta('1325-1327','RUS',unary_union([bola(37.6,55.75,.6),bola(38.78,55.08,.3),bola(38.85,56.74,.4),bola(36.02,55.5,.35)]),'Principado de Moscou',[GPM])
exec(open('africa59.py').read())
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0] in '?*': print('SEM NOME',y,a,n)
