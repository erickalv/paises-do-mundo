# Correções dos nomes por peça, 1350-1374. A divisão parte da de 1375 já corrigida (bloco 1375-1399) e muda só o que era diferente.
# Datas em 31/dez; artigos citados em docs/decisoes/2026-12-23-bloco-1350-1374.md.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Brandemburgo-Prússia'
T='1350-1374'; COI='Índia (Companhia Inglesa das Índias Orientais)'; NADA=None   # NADA: fica o mapa do app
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
def quem(n,ano=1375): return ' '.join(a for a in divide(ano) if a!='Z' and any(x==n for x,_,_ in divide(ano)[a]))   # países em que o nome aparece
def pt(f,txt):
    '''"lon lat;lon lat" -> pontos da facção f'''
    return [(*map(float,q.split()),f) for q in txt.split(';')]
bola=lambda x,y,r:Point(x,y).buffer(r)
def km(n,g): print(n,'km²',round(km2(g))); return g
d57(T,' '.join(a for a in divide(1375) if a!='Z'))
RFE='Reino da França'; ESPA='Espanha'; RDN='República das Duas Nações'; DSA='Ducado de Saboia'; VEN='República de Veneza'; CZA='Czarado da Rússia'; NLS='República das Sete Províncias Unidas'; PIN='Povos indígenas do interior da América do Norte'; SUE='Suécia'; DNO='Dinamarca-Noruega'
MOG='Império Mogol'; RAJ0='Reinos rajputes (vassalos do Império Mogol)'; RAJ='Reinos rajputes (tributários dos maratas)'; BG0='Nababado de Bengala'; PER='Pérsia'; PBE='Países Baixos Espanhóis'; SAX='Eleitorado da Saxônia'; PBH='Países Baixos dos Habsburgo'; SOVI='Antiga Confederação Suíça'; SOF='Saboia (ocupação francesa)'; EPA='Estados Papais'
GDL,POL_='Grão-Ducado da Lituânia','Reino da Polônia'; RJP='Reinos rajputes (Mewar, Marwar, Amber e outros)'; MOI='Império Suri'
def ren(t,de,novo,paises=None):
    """troca o nome em todos os países onde ele aparece em 1375"""
    p=' '.join(paises) if isinstance(paises,list) else paises or quem(de)
    if not p: print('SEM EFEITO',t,de,'(não existe em 1375)'); return
    corta(t,p,None,novo,[de])
GPM='Grão-Principado de Moscou'
def tem(ini,ano=1375): return sorted({n for a in divide(ano) if a!='Z' for n,_,_ in divide(ano)[a] if n and n.startswith(ini)})   # nomes de 1375 que começam assim
def novo(nome,ano,*p):
    """a forma do OHM já repartida ou, se o país não a tem, a forma inteira"""
    try: return ohm(nome,ano,*p).buffer(.01)
    except AssertionError: return unary_union([r['g'] for r in OH.values() if r['n']==nome and r['y0']<=ano<=r['y1']]).buffer(.01)
def em(cc,*q): return NE[cc].intersection(unary_union([bola(*p) for p in q]))
def um(ini,*alt):
    """o primeiro nome de 1375 que começa assim"""
    for q in (ini,)+alt:
        l=tem(q)
        if l: return l[0]
    print('NOME NÃO ACHADO',ini); return ini
HOO='Horda de Ouro'; IO='Império Otomano'; BIZ='Império Bizantino'; G_=NE['GRC']; BOL='Reino da Boêmia (dinastia de Luxemburgo)'; HUN_=um('Reino da Hungria')
# --- Estepe: a Horda inteira até a morte de Berdi Beg (1359) e a divisão de 1361; Urus Khan no leste desde cerca de 1368; Corásmia dos sufis desde 1361
HMM='Horda de Mamai'; HBR='Horda Branca (Urus Khan e sucessores)'; SAR='Horda de Ouro (cãs rivais de Sarai)'; ren('1350-1360','Corásmia (dinastia Sufi)',HOO)
ren('1350-1360',HMM,HOO); ren('1350-1360',HBR,HOO); ren('1361-1367',HBR,SAR); corta('1368-1374','RUS KAZ UZB TKM KGZ UKR',box(46.4,38,55,60),SAR,[HBR])
# Moldávia: marca da Hungria a oeste do Prut até Bogdan (1363-1365); a leste e no sul a Horda até a batalha das Águas Azuis (1362)
MOL=um('Principado da Moldávia'); MDL=Polygon([(26.9,48.7),(27.3,48.0),(27.8,47.0),(28.15,46.3),(27.4,45.9),(26.9,45.2),(27.3,44.9),(31,45),(31,48.7)])
corta('1350-1361','MDA UKR ROU',MDL,HOO,[MOL]); ren('1350-1362',MOL,'Moldávia (marca da Hungria)')
# --- Império: Brandemburgo dos Wittelsbach até agosto de 1373; Baixa Lusácia empenhada aos Wettin (1353-1363) e de Bolko II (1364-1367); Świdnica-Jawor de Bolko II até julho de 1368; a Nova Boêmia de Carlos IV (1353-1373)
WET='Turíngia e Meissen (Wettin, terras indivisas)'; BRW='Marca de Brandemburgo (Wittelsbach)'
for n in tem('Eleitorado de Brandemburgo')+tem('Marca de Brandemburgo'): ren('1350-1372',n,BRW)
LUS=box(13.4,51.45,14.75,52.12); SWJ=Polygon([(15.2,50.75),(16.0,50.55),(16.75,50.6),(16.95,50.95),(16.35,51.35),(15.35,51.45),(15.1,51.2)]); SWN='Ducado de Świdnica-Jawor (Bolko II)'
corta('1350-1352','DEU POL',LUS,BRW,[BOL]); corta('1353-1363','DEU POL',LUS,WET,[BOL]); corta('1364-1367','DEU POL',LUS,SWN,[BOL]); corta('1350-1367','POL',SWJ,SWN,[BOL])
corta('1353-1372','DEU',unary_union([bola(11.75,49.5,.17),bola(11.43,49.51,.13),bola(11.63,49.69,.13),bola(12.1,49.55,.13)]),BOL,tem('Ducado da Baviera')+tem('Eleitorado do Palatinado')+tem('Palatinado')+tem('Condado do Palatinado')+tem('Condado Palatino'))
# Habsburgo: Alberto II até julho de 1358, Rodolfo IV até julho de 1365; o Tirol dos Wittelsbach até setembro de 1363; Freiburg desde 1368
HAB='Terras dos Habsburgo (Alberto III e Leopoldo III)'; HBN=lambda y:'Terras dos Habsburgo (Alberto II)' if y<1358 else 'Terras dos Habsburgo (Rodolfo IV)' if y<1365 else HAB
corta('1350-1362','AUT ITA CHE DEU',adm('AUT','Tirol').union(adm('ITA','Bozen')),'Condado do Tirol (Margarida e os Wittelsbach)',[HAB]); corta('1350-1367','DEU',bola(7.85,48.0,.12),'Condado de Freiburg',[HAB])
ren('1350-1357',HAB,HBN(1350)); ren('1358-1364',HAB,HBN(1360))
CHF=tem('Antiga Conf'); corta('1350','CHE',adm('CHE','Zürich'),'Cidade Livre Imperial de Zurique',CHF); corta('1350-1352','CHE',adm('CHE','Bern'),'Cidade Livre Imperial de Berna',CHF)
for y in range(1350,1365): corta(str(y),'CHE',adm('CHE','Zug'),HBN(y),CHF)
# Baviera: a Alta de Luís V e Meinardo até janeiro de 1363, a Baixa de Estêvão II; Lüneburg dos guelfos até novembro de 1369; Schwerin comprada por Mecklemburgo em 1358; Arnsberg de Colônia desde 1368
BAV='Ducado da Baviera (Estêvão III, Frederico e João II)'; BAE='Ducado da Baviera (Estêvão II)'
_ba=pt('u','11.57 48.14;11.42 48.77;11.18 48.73;11.14 47.84;12.13 47.86;11.9 48.3;11.43 48.26;10.87 48.05;11.76 47.71;11.2 48.2')+pt('l','12.15 48.54;12.83 48.17;12.57 48.88;12.1 48.95;13.0 48.6;12.52 48.25;11.88 48.8;12.0 48.45;12.69 48.4')
corta('1350-1362','DEU',lado(NE['DEU'].intersection(box(10.8,47.4,13.9,49.1)),_ba,'u'),'Alta Baviera (Luís V e Meinardo)',[BAV]); ren('1350-1374',BAV,BAE)
LNB='Lüneburg (disputada entre guelfos e ascânios)'; ren('1350-1368',LNB,'Principado de Lüneburg (Guilherme II)')
corta('1350-1357','DEU',em('DEU',(11.41,53.63,.2),(11.2,53.5,.15)),'Condado de Schwerin',tem('Ducado de Meck')+tem('Mecklemb')); corta('1350-1367','DEU',em('DEU',(8.07,51.4,.18),(8.35,51.45,.14)),'Condado de Arnsberg',tem('Eleitorado de Col')+tem('Eleitorado da Col')+tem('Arcebispado de Col'))
ren('1350-1355','Ducado de Jülich','Marquesado de Jülich')
# --- Países Baixos: Luxemburgo de Carlos IV até dezembro de 1353; Brabante de João III até dezembro de 1355, sem Antuérpia e Mechelen desde a guerra de 1356-1357
BRB=um('Ducado de Brabante','Brabante'); FLA='Condado de Flandres (Luís de Male)'; ren('1350-1352','Ducado de Luxemburgo (Venceslau I)','Condado de Luxemburgo (Carlos IV)')
corta('1350-1355','BEL',em('BEL',(4.4,51.22,.1),(4.48,51.03,.07)),BRB,[FLA]); ren('1350-1354',BRB,'Ducado de Brabante (João III)')
# Borgonha, Artois e Franco-Condado de Filipe de Rouvres até novembro de 1361
ATF='Artois e Franco-Condado (Margarida I)'; FRV='Borgonha, Artois e Franco-Condado (Filipe de Rouvres)'; ren('1350-1360',ATF,FRV)
# --- Escandinávia: Magnus IV até fevereiro de 1364; o oeste com ele e Haakon até agosto de 1371; Escânia, Halland e Blekinge suecas até julho de 1360 e Gotlândia até julho de 1361; os castelos da Hansa desde 1370
SWA='Reino da Suécia (Alberto de Mecklemburgo)'; SWG='Reino da Suécia (Magnus IV)'; DAN=um('Reino da Dinamarca','Dinamarca'); CST='Castelos da Escânia (Liga Hanseática)'; NOH='Reino da Noruega (Haakon VI)'
ren('1360-1369',CST,DAN); corta('1350-1359','SWE',None,SWG,[CST]); corta('1350-1359','SWE',adm('SWE','Skåne','Blekinge','Halland'),SWG,[DAN]); corta('1350-1360','SWE',NE['SWE'].intersection(box(17.9,56.8,19.6,58.1)),SWG,[DAN])
corta('1364-1370','SWE',adm('SWE','Värmland','Västra Götaland'),'Oeste da Suécia (Magnus e Haakon)',[SWA]); ren('1350-1363',SWA,SWG); ren('1350-1354',NOH,'Reino da Noruega (Magnus VII)')
# --- Bretanha: guerra de sucessão até setembro de 1364, João IV até 1373; Montpellier de Navarra desde 1371
BRO='Bretanha (ocupação francesa)'; ren('1350-1363',BRO,'Bretanha (disputada entre Blois e Montfort)'); ren('1364-1372',BRO,'Ducado da Bretanha'); ren('1350-1370','Montpellier (Navarra)',RFE)
SAB='Condado de Saboia'; corta('1350-1358','CHE',em('CHE',(6.8,46.67,.14),(6.64,46.78,.15),(6.24,46.38,.08),(6.5,46.51,.05),(6.92,46.7,.08)),'Baronia de Vaud (Catarina de Saboia)',[SAB]); corta('1350-1354','FRA',em('FRA',(6.55,46.1,.2),(6.65,45.95,.15)),'Delfinado (herdeiro da França)',[SAB])
# --- Itália: Bolonha de Visconti (1350-1355), Oleggio (1355-1360) e do papa; Gênova dos Visconti de outubro de 1353 a novembro de 1356; Pavia dos Beccaria até novembro de 1359; Asti de Monferrato desde 1356; Reggio dos Gonzaga até 1371; Lucca de Pisa até abril de 1369
MIS='Senhorio de Milão (Visconti)'; EPA='Estados Papais'; FLO=um('República de Florença'); MON=um('Marquesado de Monferrato','Monferrato'); GEN='República de Gênova'
BLN=unary_union([d3(n,1400,'ITA') for n in tem('Comuna de Bolonha',1400)]); corta('1350-1354','ITA',BLN,MIS,[EPA]); corta('1355-1359','ITA',BLN,'Bolonha (Giovanni da Oleggio)',[EPA])
corta('1350-1371','FRA',None,GEN,['Córsega (Arrigo della Rocca)']); ren('1353-1355',GEN,'Gênova (domínio dos Visconti)')
corta('1350-1358','ITA',bola(9.16,45.18,.2),'Pavia (Beccaria)',[MIS]); corta('1350-1355','ITA',bola(8.2,44.9,.2),MIS,[MON]); corta('1350-1370','ITA',bola(10.63,44.7,.2),um('Senhorio de Mântua','Marquesado de Mântua','Mântua'),[MIS])
for n in tem('República de Lucca')+tem('Senhorio de Lucca')+tem('Lucca'): ren('1350-1368',n,'República de Pisa')
corta('1350-1360','ITA',bola(10.86,43.4,.15),'Comuna de Volterra',[FLO]); corta('1367-1369','ITA',bola(10.85,43.68,.06),'Comuna de San Miniato',[FLO]); ren('1371-1374','Comuna de Perugia',EPA)
VIT='Viterbo (Francesco di Vico)'; VIG='Viterbo e Orvieto (Giovanni di Vico)'; ren('1350-1353',VIT,VIG); ren('1354-1374',VIT,EPA); corta('1352-1353','ITA',bola(12.11,42.72,.13),VIG,[EPA])
corta('1350-1356','ITA',bola(12.24,44.14,.1),'Forlì e Cesena (Ordelaffi)',[EPA]); corta('1350-1358','ITA',bola(12.04,44.22,.13),'Forlì e Cesena (Ordelaffi)',[EPA]); corta('1350-1355','ITA',bola(11.88,44.29,.13),'Faenza (Manfredi)',[EPA])
BLU=adm('ITA','Belluno').difference(bola(12.35,46.45,.2)); CAR='Senhorio de Pádua (Carrara)'
for t,n in (('1350-1357','Belluno e Feltre (Carlos IV)'),('1358-1359',HUN_),('1360-1372',CAR)): corta(t,'ITA',BLU,n,[HAB,HBN(1350),HBN(1360)])
corta('1350-1368','ITA SVN',bola(13.78,45.66,.09),'Comuna de Trieste',[VEN])
# Nápoles e as ilhas: a guerra de Luís da Hungria até 1352; Sicília de Luís até outubro de 1355; Arborea só com o próprio julgado até 1365
NAC='Reino de Nápoles (Joana I)'; ren('1350-1351',NAC,'Reino de Nápoles (disputado entre Joana I e Luís da Hungria)'); ren('1350-1354','Reino da Sicília (Frederico IV)','Reino da Sicília (Luís)')
ARA='Coroa de Aragão'; JAR='Julgado de Arborea'; corta('1350-1364','ITA',None,ARA,[JAR]); corta('1350-1364','ITA',novo('Judicate of Arborea',1350),JAR,[ARA])
# --- Ibéria: Algeciras castelhana até julho de 1369; Gibraltar merínida até 1374 e Ronda até 1361; Molina de Aragão de 1369 a 1375; a ocupação castelhana de Calatayud, Tarazona e Teruel; a guerra civil de 1366-1369
GRA=um('Reino de Granada','Emirado de Granada'); CAS=um('Coroa de Castela'); MER='Sultanato Merínida'
corta('1350-1368','ESP',bola(-5.46,36.12,.08),CAS,[GRA]); corta('1350-1373','ESP GIB',bola(-5.35,36.14,.05),MER,[GRA]); corta('1350-1360','ESP',bola(-5.17,36.74,.25),MER,[GRA]); corta('1369-1374','ESP',bola(-1.89,40.85,.25),ARA,[CAS])
corta('1362-1365','ESP',em('ESP',(-1.64,41.35,.28),(-1.72,41.9,.18)),'Aragão (ocupação castelhana)',[ARA]); corta('1363-1365','ESP',bola(-1.11,40.34,.25),'Aragão (ocupação castelhana)',[ARA]); ren('1366-1368',CAS,'Coroa de Castela (disputada entre Pedro I e Henrique II)')
# --- Bulgária de João Alexandre até fevereiro de 1371, sem Vidin desde 1356 (húngara de 1365 a 1369); Plovdiv até 1364 e o vale do Tundzha até cerca de 1372; Mesêmbria até outubro de 1366
BU=NE['BGR']; CZT='Czarado da Bulgária (Tarnovo)'; VID='Czarado de Vidin'; BGA='Império Búlgaro (João Alexandre)'; SEB='Império Sérvio'
corta('1350-1355','BGR',None,BGA,[VID]); ren('1365-1368',VID,'Banato de Vidin (Hungria)'); corta('1350-1363','BGR',BU.intersection(box(24.0,41.55,26.3,42.72)),BGA,[IO]); corta('1350-1371','BGR',BU.intersection(box(26.2,42.1,27.95,42.75)),CZT,[IO]); corta('1350-1365','BGR',None,CZT,[BIZ]); ren('1350-1370',CZT,BGA)
# Império Sérvio: Dušan até dezembro de 1355, Uroš V até 1371; Vukašin em Prilep desde 1365; Serres de Helena e Uglješa de 1356 a setembro de 1371; Épiro e Tessália: Dušan, Nicéforo II (1356-1359), Simeão Uroš (até 1366 no Épiro e 1370 na Tessália)
MRK='Reino de Prilep (Marko)'; DJN='Terras dos Dejanović (Velbužd)'; BRK='Terras dos Branković'; SRE='Serres (Jovan Uglješa)'; KAT='Senhorios sérvios da Macedônia (Kastoria e Vodena)'
ren('1350-1364',MRK,SEB); ren('1365-1370',MRK,'Reino de Prilep (Vukašin)'); ren('1350-1370',DJN,SEB); ren('1350-1370',BRK,SEB); ren('1350-1355',KAT,SEB)
SRG=em('GRC',(23.55,41.09,.35),(24.15,41.05,.35)).union(G_.intersection(box(23.45,39.9,24.5,40.75))); corta('1350-1355','GRC',SRG,SEB,[BIZ]); corta('1356-1370','GRC',SRG,SRE,[BIZ]); corta('1350-1373','GRC',bola(22.2,40.52,.2),SEB,[BIZ]); corta('1356-1373','GRC',bola(22.2,40.52,.2),KAT,[SEB])
EPT='Despotado do Épiro (Tomás Preljubović)'; TSN='Tessália (Alexios e Manuel Angelos)'; NIC='Épiro e Tessália (Nicéforo II Orsini)'; SIM='Épiro e Tessália (Simeão Uroš)'; ART=um('Arta (Spata)')
ren('1350-1355',EPT,SEB); ren('1350-1355',ART,SEB); ren('1350-1355',TSN,SEB); ren('1356-1358',EPT,NIC); ren('1356-1358',ART,NIC); ren('1356-1358',TSN,NIC); ren('1359-1365',EPT,SIM); ren('1359-1374',ART,'Arta e Angelokastro (Losha e Spata)'); ren('1359-1365',TSN,SIM); ren('1366-1369',TSN,'Tessália (Simeão Uroš)'); ren('1370-1372',TSN,'Tessália (João Uroš)')
corta('1350-1354','GRC',None,BIZ,tem('Senhorio de Lesbos')); ren('1350-1357','Ragusa',VEN); [ren('1350-1357',n,VEN) for n in tem('República de Ragusa')]
corta('1350-1356','HRV',cl('Republic of Venice',1350).buffer(.03).intersection(NE['HRV']).intersection(box(14.2,42.4,18.6,44.95)),VEN,[HUN_])   # Dalmácia, até a paz de Zadar (fevereiro de 1358; as cidades passaram em 1357)
# --- Trácia bizantina: Gallipoli otomana de março de 1354 a 1366; o sul até 1360; Didymoteicho até 1361, Komotini até 1363, Edirne até 1369
EUT=Polygon([(25.5,40.02),(26.15,40.02),(26.42,40.2),(26.75,40.42),(27.3,40.72),(28.0,40.85),(28.98,40.98),(29.04,41.08),(29.15,41.25),(29.1,42.2),(25.5,42.2)]); TRA=NE['TUR'].intersection(EUT); GAL=bola(26.67,40.41,.14)
corta('1354-1365','TUR',GAL,IO,[BIZ]); corta('1350-1353','TUR',TRA,BIZ,[IO]); corta('1354-1359','TUR',TRA.difference(box(25.5,40,27.6,40.9)),BIZ,[IO]); corta('1360-1368','TUR',TRA.intersection(box(26,41.35,28.2,42.2)),BIZ,[IO])
corta('1350-1360','GRC',G_.intersection(box(25.95,40.7,26.7,41.8)),BIZ,[IO]); corta('1350-1362','GRC',G_.intersection(box(25.1,40.8,25.95,41.45)),BIZ,[IO]); corta('1350-1370','GRC',G_.intersection(box(24.35,40.7,25.1,41.55)),BIZ,[IO])
# --- Ásia: Goryeo sem Ssangseong até 1356; os Yuan até setembro de 1368; o Tibete dos Sakya até 1354
GOR='Reino de Goryeo'; YUA='Império Yuan'; corta('1350-1355','PRK KOR',NE['PRK'].difference(novo('Goryeo',1350)),YUA,[GOR])
for n in tem('Yuan do Norte')+tem('Mongóis')+tem('Mongólia'): ren('1350-1367',n,YUA)
MIN=(tem('Dinastia Ming')+tem('Império Ming'))[0]; ren('1350-1367',MIN,YUA)
for n in tem('Tibete')+tem('Tibet')+tem('Phagmo'): ren('1350-1353',n,'Tibete (Sakya, sob os Yuan)')
corta('1361-1371','JPN',adm('JPN','Fukuoka','Saga','Kumamoto','Ōita'),'Corte do Sul (Kyushu, clã Kikuchi)',tem('Xogunato Ashikaga')+tem('Japão'))
# --- Sudeste Asiático: Lavo, Suphannaphum e Phetchaburi até março de 1351; Lan Xang desde 1353; Angkor tomada por Ayutthaya de 1353 a 1357
AYU=um('Reino de Ayutthaya'); 
for a,b in (('Lavo Kingdom','Reino de Lavo (Lopburi)'),('Suphannaphum Kingdom','Reino de Suphannaphum'),('Phetchaburi Kingdom','Reino de Phetchaburi')): corta('1350','THA MMR KHM LAO',novo(a,1350),b,[AYU])
for n in tem('Reino de Lan Xang')+tem('Lan Xang'): ren('1350-1352',n,'Principados laos (Muang Sua e Muang Phuan)')
corta('1353-1356','KHM THA',em('KHM',(103.87,13.41,.75)),'Angkor (ocupação de Ayutthaya)',[um('Reino do Camboja','Império Khmer')])
# --- Crimeia: Theodoro atestado desde c. 1362 (antes, Horda de Ouro); Soldaia tomada pelos genoveses em julho de 1365; Caffa genovesa desde 1266. Wikipedia: Principality of Theodoro; Sudak; Gazaria (Genoese colonies)
corta('1350-1361','UKR RUS',None,HOO,['Principado de Theodoro']); corta('1350-1364','UKR RUS',box(33,44,35.12,45.2).union(box(36,45,37,46)),HOO,['Gazária (colônias genovesas)'])
exec(open('africa58.py').read())
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0] in '?*': print('SEM NOME',y,a,n)
