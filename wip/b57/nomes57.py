# Correções dos nomes por peça, 1375-1399. A divisão parte da de 1400 já corrigida (bloco 1400-1424) e muda só o que era diferente.
# Datas em 31/dez; artigos citados em docs/decisoes/2026-12-23-bloco-1375-1399.md.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Brandemburgo-Prússia'
T='1375-1399'; COI='Índia (Companhia Inglesa das Índias Orientais)'; NADA=None   # NADA: fica o mapa do app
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
def quem(n,ano=1400): return ' '.join(a for a in divide(ano) if a!='Z' and any(x==n for x,_,_ in divide(ano)[a]))   # países em que o nome aparece
def pt(f,txt):
    '''"lon lat;lon lat" -> pontos da facção f'''
    return [(*map(float,q.split()),f) for q in txt.split(';')]
bola=lambda x,y,r:Point(x,y).buffer(r)
def km(n,g): print(n,'km²',round(km2(g))); return g
d56(T,' '.join(a for a in divide(1400) if a!='Z'))
RFE='Reino da França'; ESPA='Espanha'; RDN='República das Duas Nações'; DSA='Ducado de Saboia'; VEN='República de Veneza'; CZA='Czarado da Rússia'; NLS='República das Sete Províncias Unidas'; PIN='Povos indígenas do interior da América do Norte'; SUE='Suécia'; DNO='Dinamarca-Noruega'
MOG='Império Mogol'; RAJ0='Reinos rajputes (vassalos do Império Mogol)'; RAJ='Reinos rajputes (tributários dos maratas)'; BG0='Nababado de Bengala'; PER='Pérsia'; PBE='Países Baixos Espanhóis'; SAX='Eleitorado da Saxônia'; PBH='Países Baixos dos Habsburgo'; SOVI='Antiga Confederação Suíça'; SOF='Saboia (ocupação francesa)'; EPA='Estados Papais'
GDL,POL_='Grão-Ducado da Lituânia','Reino da Polônia'; RJP='Reinos rajputes (Mewar, Marwar, Amber e outros)'; MOI='Império Suri'
def ren(t,de,novo,paises=None):
    """troca o nome em todos os países onde ele aparece em 1400"""
    p=' '.join(paises) if isinstance(paises,list) else paises or quem(de)
    if not p: print('SEM EFEITO',t,de,'(não existe em 1400)'); return
    corta(t,p,None,novo,[de])
GPM='Grão-Principado de Moscou'
def tem(ini,ano=1400): return sorted({n for a in divide(ano) if a!='Z' for n,_,_ in divide(ano)[a] if n and n.startswith(ini)})   # nomes de 1400 que começam assim
def novo(nome,ano,*p):
    """a forma do OHM já repartida ou, se o país não a tem, a forma inteira"""
    try: return ohm(nome,ano,*p).buffer(.01)
    except AssertionError: return unary_union([r['g'] for r in OH.values() if r['n']==nome and r['y0']<=ano<=r['y1']]).buffer(.01)
def em(cc,*q): return NE[cc].intersection(unary_union([bola(*p) for p in q]))
def um(ini,*alt):
    """o primeiro nome de 1400 que começa assim"""
    for q in (ini,)+alt:
        l=tem(q)
        if l: return l[0]
    print('NOME NÃO ACHADO',ini); return ini
HOO='Horda de Ouro'; IO='Império Otomano'; BIZ='Império Bizantino'; G_=NE['GRC']
# --- resto da Rússia: na divisão de 1400 tudo o que não tinha dono certo ficava com Moscou (Sibéria, Urais e a estepe). A Moscou de verdade acaba na linha de Tula; ao sul e no sudoeste da Sibéria é a Horda
import sys as _s; _s.path.insert(0,'/home/user'); import estepe as _est, remenda as _rem
T='1375-1399'; ALC=_est.direita(1400).union(_est.STAV).union(_est.CZ).union(_est.TDON).union(_est.esquerda(1400)).buffer(.02)
CAM_=tem('Campos Selvagens'); corta(T,'RUS UKR KAZ',None,HOO,CAM_)
corta(T,'RUS',ALC.union(box(59,50,80.5,60.5).difference(box(59,57.8,63.5,60.5)).difference(box(76,50,80.5,53))).union(box(43,46.5,48.5,49.5)).union(box(57.5,50,64,52)),HOO,[GPM])
BSK_=Polygon([(52.6,52.0),(52.6,55.7),(53.9,56.0),(54.0,58.5),(55.3,58.62),(56.3,58.45),(57.0,58.6),(58.2,58.35),(59.5,58.6),(60.2,57),(60.2,52),(56,51.4)])
corta(T,'RUS',BSK_,'Bashkíria (tribos bashkires)',[GPM,HOO]); corta(T,'RUS',_rem.provincias(('RUS','North Ossetia'),('RUS','Ingush')).buffer(.15).intersection(box(42,42,46,43.25)),'Ossétia (sociedades das montanhas)',[GPM]); corta(T,'RUS',_rem.provincias(('RUS','Dagestan'),('RUS','Chechnya')).buffer(.15).intersection(box(44,41,49,43.7)),'Chechênia e Daguestão (povos e canatos independentes)',[GPM])
corta(T,'RUS',box(76,49.2,87.5,52.6),'Altai (povos turcos e mongóis)',[GPM]); corta(T,'RUS',box(98,49.2,120,53),'Transbaikália (buriates e evenques)',[GPM]); corta(T,'RUS',box(53,58.3,60.6,61.2),'Grande Perm',[GPM]); corta(T,'RUS',box(49,57,53,60.3),'Terra de Vyatka',[GPM])
corta(T,'RUS',box(60,41,180,82).union(box(-180,60,-168,75)).union(box(49,69.6,70,82)),'Povos da Sibéria (evenques, iacutos, samoiedos e outros)',[GPM])
corta(T,'RUS',box(27,56.4,33,60.6).difference(box(29.6,55,33,56.9)),'República de Novgorod',[GPM]); corta(T,'RUS',box(26,60,33,71),'República de Novgorod',[GPM])
# --- Rússia e estepe: Nizhny Novgorod-Suzdal e Murom até 1392; a Horda dividida entre Mamai (oeste) e os cãs do leste até a vitória de Tokhtamysh em 1380; Corásmia dos sufis até 1388
corta('1375-1391','RUS',cl('Nizhny Novgorod',1380).union(bola(43.95,56.35,.55)),'Principado de Nizhny Novgorod-Suzdal',[GPM]); corta('1375-1391','RUS',bola(42.05,55.57,.45),'Principado de Murom',[GPM]+tem('Principado de Riaz')+tem('Grão-Principado de Riaz'))
corta('1375-1379','RUS UKR MDA ROU GEO KAZ',box(26,41,46.4,57),'Horda de Mamai',[HOO]); corta('1375-1379','RUS KAZ UZB TKM KGZ UKR',box(46.4,38,95,60),'Horda Branca (Urus Khan e sucessores)',[HOO])
corta('1375-1379','RUS',box(46.4,53.6,52.5,57.2),'Horda de Mamai',['Horda Branca (Urus Khan e sucessores)'])   # Bulgar e o médio Volga: o emir Hasan, sob Mamai desde 1370
for n in tem('Azov'): ren('1375-1379',n,'Horda de Mamai'); ren('1380-1399',n,HOO)
KHW=tem('Corásmia')+tem('Khwarezm')+[HOO]+tem('Horda de Mamai')+['Horda Branca (Urus Khan e sucessores)','Império Timúrida (Timur)']+tem('Império Tim')
corta('1375-1387','UZB TKM',adm('UZB','Khorezm','Karakalpakstan').intersection(box(58.2,41,61.9,43.6)).union(NE['TKM'].intersection(box(57.6,41.3,60.6,42.8))),'Corásmia (dinastia Sufi)',KHW)
for n in tem('Corásmia (Sultanato'): ren('1375-1387',n,'Corásmia (dinastia Sufi)'); ren('1388-1399',n,'Império Timúrida (Timur)')
corta('1375-1391','MDA UKR ROU',box(27.8,45.1,30.8,46.75),HOO,tem('Principado da Moldávia')); corta('1375-1379','MDA UKR ROU',box(27.8,45.1,30.8,46.75),'Horda de Mamai',[HOO])
# --- Boêmia: Görlitz de João de 1377 a 1396; Áustria dos dois irmãos até a partilha de Neuberg (setembro de 1379), de novo sob Alberto III de 1386 a 1395
corta('1377-1395','DEU POL',bola(14.98,51.15,.3),'Ducado de Görlitz (João de Luxemburgo)',['Reino da Boêmia (dinastia de Luxemburgo)'])
AUA='Ducado da Áustria (Alberto IV e Alberto V)'; TLL='Tirol e Áustria Anterior (Leopoldo IV)'; AIN=tem('Áustria Interior')+tem('Terras dos Habsburgo (Áustria)'); AIN or print('Áustria Interior: nome?')
ren('1375-1378 1386-1394',AUA,'Ducado da Áustria (Alberto III)'); ren('1379-1385',AUA,'Ducado da Áustria (Alberto III)'); ren('1375-1378',TLL,'Terras dos Habsburgo (Alberto III e Leopoldo III)')
LEO='Áustria Interior e Tirol (Leopoldo III)'
for n in AIN+[TLL]: ren('1379-1385',n,LEO); ren('1386-1394',n,'Terras dos Habsburgo (Alberto III, regente)')
for n in AIN: ren('1375-1378',n,'Terras dos Habsburgo (Alberto III e Leopoldo III)')
corta('1375-1378',quem(AUA),None,'Terras dos Habsburgo (Alberto III e Leopoldo III)',['Ducado da Áustria (Alberto III)'])
HB_=lambda y:'Terras dos Habsburgo (Alberto III e Leopoldo III)' if y<1379 else LEO if y<1386 else 'Terras dos Habsburgo (Alberto III, regente)'
CHF=tem('Antiga Conf')
for y in range(1375,1388):   # Glarus livre dos Habsburgo desde abril de 1388; Sempach e o norte de Lucerna desde 1386
    corta(str(y),'CHE',adm('CHE','Glarus'),HB_(y),CHF)
    if y<1386: corta(str(y),'CHE',adm('CHE','Lucerne').intersection(box(7.85,47.08,8.4,47.4)),HB_(y),CHF)
corta('1375-1377','ITA SVN',bola(13.78,45.66,.09),VEN,AIN+[HB_(1375),LEO]); corta('1378-1381','ITA SVN',bola(13.78,45.66,.09),'Patriarcado de Aquileia',AIN+[HB_(1378),LEO])   # Trieste: de Veneza de 1369 a 1378, dos Habsburgo desde 1382
# --- Wettin indivisos até a partilha de Chemnitz (novembro de 1382); Baviera até a de 1392; Lüneburg disputada até 1388; Gueldres e Jülich separados até dezembro de 1393
MEI='Margraviato de Meissen (Wettin)'; WET='Turíngia e Meissen (Wettin, terras indivisas)'; ren('1375-1381',MEI,WET); ren('1375-1381','Landgraviato da Turíngia (Baltazar)',WET)
for n in tem('Ducado da Baviera'):
    if 'traubing' not in n: ren('1375-1391',n,'Ducado da Baviera (Estêvão III, Frederico e João II)')
for n in tem('Principado de Lün')+tem('Ducado de Lün')+tem('Ducado de Brunsvique-Lün')+tem('Brunsvique-Lün')+tem('Principado de Luneb'): ren('1375-1387',n,'Lüneburg (disputada entre guelfos e ascânios)')
GJ='Ducados de Gueldres e Jülich'; corta('1375-1392','DEU NLD BEL',box(5.4,50.2,6.82,51.28),'Ducado de Jülich',[GJ]); ren('1375-1392',GJ,'Ducado de Gueldres'); ren('1375-1379','Ducado de Berg','Condado de Berg')
# --- Países Baixos: Flandres de Luís de Male e o Artois e o Franco-Condado de Margarida I até maio de 1382 (depois do filho, até janeiro de 1384); Luxemburgo e Brabante de Venceslau I até dezembro de 1383
BFO='Estado Borgonhês (Filipe, o Ousado)'; FLA='Condado de Flandres (Luís de Male)'; FCO=adm('FRA','Doubs','Jura','Haute-Saône')
corta('1375-1383','BEL NLD',None,FLA,[BFO]); corta('1375-1383','FRA',adm('FRA','Nord','Nièvre','Ardennes'),FLA,[BFO]); corta('1375-1381','FRA',FCO.union(adm('FRA','Pas-de-Calais')),'Artois e Franco-Condado (Margarida I)',[BFO]); corta('1382-1383','FRA',FCO.union(adm('FRA','Pas-de-Calais')),FLA,[BFO])
LXJ='Ducado de Luxemburgo (Jobst da Morávia)'; ren('1375-1382',LXJ,'Ducado de Luxemburgo (Venceslau I)'); ren('1383-1387',LXJ,'Ducado de Luxemburgo (rei Venceslau)')
# --- Escandinávia: Alberto de Mecklemburgo rei da Suécia até fevereiro de 1389 e Estocolmo do seu partido e da Hansa até 1398; a Noruega de Haakon VI até 1380; os castelos da Escânia da Hansa até 1385; Gotlândia dos vitalianos de 1394 a 1398
SWM='Suécia (União de Kalmar, sob Margarida I)'; ren('1375-1388',SWM,'Reino da Suécia (Alberto de Mecklemburgo)'); ren('1389-1396',SWM,'Suécia (sob Margarida I)'); STO=bola(18.05,59.33,.12)
corta('1389-1394','SWE',STO,'Estocolmo (partido de Alberto de Mecklemburgo)',['Suécia (sob Margarida I)']); corta('1395-1397','SWE',STO,'Estocolmo (Liga Hanseática)',['Suécia (sob Margarida I)',SWM])
DAN=um('Reino da Dinamarca','Dinamarca'); corta('1375-1384','SWE',em('SWE',(12.83,55.41,.11),(13.0,55.6,.1),(12.7,56.05,.1)),'Castelos da Escânia (Liga Hanseática)',[DAN])
GOT=NE['SWE'].intersection(box(17.9,56.8,19.6,58.1)); GTO='Gotlândia (Ordem Teutônica)'; corta('1375-1393','SWE',None,DAN,[GTO]); corta('1394-1397','SWE',None,'Gotlândia (Irmãos Vitalianos)',[GTO])
# antes de 1380 a coroa de Haakon VI e a da Dinamarca eram separadas (no Reino Unido, Órcades e Xetlândia; na Suécia, Jämtland, Härjedalen e Bohuslän são noruegueses e a Escânia, dinamarquesa)
corta('1375-1379','NOR GBR',None,'Reino da Noruega (Haakon VI)',[DAN]); corta('1375-1379','SWE',adm('SWE','Jämtland').union(NE['SWE'].intersection(box(10.8,57.8,12.1,59.2))),'Reino da Noruega (Haakon VI)',[DAN]); corta('1375-1379','DNK SWE',None,'Reino da Dinamarca',[DAN])
ren('1375-1385','Schleswig e Holstein (Gerardo VI)','Schleswig e Holstein (condes de Holstein)')
# --- Inglaterra na Escócia e na França: Annandale até fevereiro de 1384; Brest de 1375 a 1397; a Bretanha ocupada pela França de 1373 a agosto de 1379; Montpellier de Navarra até 1378
ESC=um('Reino da Escócia'); ING=um('Reino da Inglaterra','Inglaterra'); corta('1375-1383','GBR',em('GBR',(-3.4,55.13,.2)),ING,[ESC])
BRT=um('Ducado da Bretanha','Bretanha'); corta('1375-1378','FRA',None,'Bretanha (ocupação francesa)',[BRT]); corta('1375-1396','FRA',bola(-4.52,48.4,.12),'Brest (Inglaterra)',[BRT,'Bretanha (ocupação francesa)'])
corta('1375-1377','FRA',bola(3.88,43.61,.14),'Montpellier (Navarra)',[RFE])
# --- Provença de Joana até 1382 e disputada até 1387; Nice da Saboia desde setembro de 1388; Cuneo da Saboia desde 1382
PRV=[n for n in tem('Condado da Provença')+tem('Provença')]; SAB='Condado de Saboia'; NAC='Reino de Nápoles (Joana I)'
for n in PRV: ren('1375-1381',n,'Condado da Provença (Joana I de Nápoles)'); ren('1382-1387',n,'Provença (disputada entre Luís de Anjou e Carlos de Durazzo)')
NIC=adm('FRA','Alpes-Maritimes').difference(box(6.5,43.4,7.13,44.0)); 
for t,n in (('1375-1381','Condado da Provença (Joana I de Nápoles)'),('1382-1387','Provença (disputada entre Luís de Anjou e Carlos de Durazzo)')): corta(t,'FRA',NIC,n,[SAB])
corta('1375-1381','ITA',bola(7.55,44.39,.17),'Condado da Provença (Joana I de Nápoles)',[SAB,'Piemonte (Saboia-Acaia)'])
# --- Itália: os Visconti sem Verona e Vicenza até outubro de 1387, sem Pádua fora de 1388-1390, sem Belluno e Feltre até 1388, ducado desde setembro de 1395; Pisa desde fevereiro e Siena desde setembro de 1399
MIV='Ducado de Milão (Visconti)'; CAR='Senhorio de Pádua (Carrara)'; EPA='Estados Papais'; FLO=um('República de Florença')
VIC,BLU,VRN,PDV=adm('ITA','Vicenza'),adm('ITA','Belluno'),adm('ITA','Verona'),adm('ITA','Padova'); SCA='Senhorio de Verona e Vicenza (Della Scala)'
corta('1375-1386','ITA',VIC.union(VRN),SCA,[MIV,VEN]); corta('1388-1389','ITA',PDV,MIV,[CAR])
for y in range(1375,1388): corta(str(y),'ITA',BLU.difference(bola(12.35,46.45,.2)),HB_(y) if y<1386 else CAR,[MIV,VEN])
TRV=adm('ITA','Treviso'); corta('1381-1383','ITA',TRV,LEO,[VEN]); corta('1384-1387','ITA',TRV,CAR,[VEN])
corta('1375-1394','ITA CHE',None,'Senhorio de Milão (Visconti)',[MIV]); MIS='Senhorio de Milão (Visconti)'
PIS=adm('ITA','Pisa').union(adm('ITA','Livorno').intersection(box(10.2,43.4,10.6,43.7))); corta('1375-1398','ITA',PIS,'República de Pisa',[MIV,MIS,FLO])
SI_=unary_union([d3(n,1404,'ITA') for n in tem('República de Siena',1404)]); corta('1375-1398','ITA',SI_,'República de Siena',[MIV,MIS])
for n in tem('Condado de Asti'): ren('1375-1378',n,um('Marquesado de Monferrato','Monferrato')); ren('1379-1388',n,MIS)   # Asti: de Monferrato até 1379
GNF='Gênova (domínio francês)'; ren('1375-1395',GNF,'República de Gênova')
CRS=NE['FRA'].intersection(box(8.4,41.2,9.7,43.1)); corta('1375-1391 1394-1399','FRA',CRS.difference(bola(9.16,41.4,.1)).difference(bola(8.75,42.56,.09)),'Córsega (Arrigo della Rocca)',tem('Gênova')+tem('Córsega')+['República de Gênova'])
corta('1392-1393','FRA',CRS,'República de Gênova',tem('Córsega'))
corta('1375-1383','ITA',bola(11.88,43.46,.25),'Comuna de Arezzo',[FLO])
PER_=adm('ITA','Perugia').difference(bola(12.58,43.35,.12)); corta('1375-1391','ITA',PER_,'Comuna de Perugia',[EPA,MIV,MIS]); corta('1393-1397','ITA',PER_,'Perugia (Biordo Michelotti)',[EPA,MIV,MIS]); corta('1392 1398-1399','ITA',PER_,EPA,[MIV,MIS])
corta('1375-1386','ITA',bola(12.1,42.42,.18),'Viterbo (Francesco di Vico)',[EPA]); BLN=unary_union([d3(n,1400,'ITA') for n in tem('Comuna de Bolonha')]); corta('1375','ITA',BLN,EPA,['Comuna de Bolonha'])
corta('1375','ITA',None,EPA,['Forlì (Ordelaffi)']); [corta('1375-1376','ITA',None,EPA,[n]) for n in tem('Faenza')]
# --- Nápoles: Joana I até agosto de 1381, Carlos III e Ladislau; a capital e quase todo o reino de Luís II de Anjou de 1387 a julho de 1399; Sicília de Frederico IV até julho de 1377, dos quatro vigários até 1392
NAA='Reino de Nápoles (dinastia de Anjou-Durazzo)'; ren('1375-1380',NAA,NAC); ren('1387-1398',NAA,'Reino de Nápoles (disputado entre Luís II de Anjou e Ladislau)')
SCM='Reino da Sicília (Martim, o Jovem)'; ren('1375-1376',SCM,'Reino da Sicília (Frederico IV)'); ren('1377-1391',SCM,'Reino da Sicília (quatro vigários)')
corta('1388-1390','ITA',None,'Coroa de Aragão',['Julgado de Arborea']); corta('1388-1390','ITA',novo('Judicate of Arborea',1390),'Julgado de Arborea',['Coroa de Aragão'])
# --- Bálcãs: a Bulgária em três até 1393, 1396 e 1389; Marko em Prilep e os Dejanović em Velbužd até maio de 1395; Skopje de Vuk Branković até janeiro de 1392; Sófia até cerca de 1382
BU=NE['BGR']; VDN=BU.intersection(box(22.2,42.95,23.75,44.3)); DBJ=unary_union([adm('ROU','Constanta','Tulcea'),adm('BGR','Dobrich','Varna')]); TRN=BU.intersection(box(23.75,42.72,27.6,44.2)).union(adm('BGR','Silistra')).difference(adm('BGR','Dobrich','Varna'))
SOF_=BU.intersection(bola(23.32,42.69,.5)); KYU=BU.intersection(box(22.3,41.6,23.3,42.45)); CZT='Czarado da Bulgária (Tarnovo)'; DJN='Terras dos Dejanović (Velbužd)'; MRK='Reino de Prilep (Marko)'; VLQ=um('Principado da Valáquia')
corta('1375-1388','ROU BGR',DBJ,'Despotado da Dobruja',[IO,VLQ]); corta('1389-1392','ROU BGR',DBJ,VLQ,[IO]); corta('1375-1381','BGR',SOF_,CZT,[IO]); corta('1375-1392','BGR',TRN,CZT,[IO,VLQ]); corta('1393-1394','BGR',BU.intersection(bola(24.9,43.7,.35)),CZT,[IO]); corta('1375-1395','BGR',VDN,'Czarado de Vidin',[IO]); corta('1375-1394','BGR',KYU,DJN,[IO])
MK_=pt('m','21.55 41.35;21.33 41.03;21.25 41.37;20.96 41.51;21.78 41.72;22.0 41.33')+pt('b','21.43 42.0;20.97 42.01;21.35 42.2;21.71 42.13')+pt('d','22.19 41.74;22.64 41.44;22.18 42.08;22.51 41.88;22.33 42.2;22.5 41.14')+pt('x','20.8 41.12;20.68 41.18;20.52 41.52')
_mk=lambda f:lado(NE['MKD'],MK_,f)
corta('1375-1394','MKD',_mk('m'),MRK,[IO]); corta('1375-1376','MKD',_mk('b'),MRK,[IO]); corta('1377-1391','MKD',_mk('b'),'Terras dos Branković',[IO]); corta('1375-1394','MKD',_mk('d'),DJN,[IO])
ren('1375-1376','Reino da Bósnia','Banato da Bósnia')   # Tvrtko, rei desde outubro de 1377
# --- Grécia: a Tessália dos Angeli até 1393; Tessalônica bizantina até abril de 1387 e Serres até setembro de 1383; a oeste os senhores sérvios até 1385; Atenas dos catalães até maio de 1388, dos Acciaiuoli até 1394 e de Veneza desde 1395; Tebas dos navarros de 1379 a 1388; Salona até 1394
TSS=G_.intersection(box(21.35,39.1,23.4,40.02)).difference(bola(23.75,38.6,.3)); corta('1375-1392','GRC',TSS,'Tessália (Alexios e Manuel Angelos)',[IO])
corta('1375-1386','GRC',G_.intersection(box(21.9,40.05,24.45,41.0)),BIZ,[IO,VEN]); corta('1375-1382','GRC',em('GRC',(23.55,41.09,.35),(24.15,41.05,.35)),BIZ,[IO]); corta('1375-1384','GRC',G_.intersection(box(20.9,40.1,21.9,40.95)),'Senhorios sérvios da Macedônia (Kastoria e Vodena)',[IO])
ATE=um('Ducado de Atenas'); ATC='Ducado de Atenas (Companhia Catalã)'; ATI=em('GRC',(23.75,38.0,.32)); BEO=G_.intersection(box(22.75,38.15,23.75,38.62)); FTI=G_.intersection(box(22.0,38.68,22.95,39.08)); SLN=em('GRC',(22.38,38.53,.2))
corta('1375-1387','GRC',None,ATC,[ATE]); corta('1375-1387','GRC',ATI,ATC,[VEN,IO]); corta('1379-1387','GRC',BEO,'Tebas (Companhia Navarresa)',[ATC,ATE]); corta('1388-1393','GRC',ATI,ATE,[VEN]); corta('1375-1389','GRC',FTI,ATC,[IO]); corta('1390-1392','GRC',FTI,ATE,[IO]); corta('1375-1393','GRC',SLN,'Condado de Salona',[IO,ATE,ATC])
ESB='Despotado do Épiro (Esaú Buondelmonti)'; ren('1375-1383',ESB,'Despotado do Épiro (Tomás Preljubović)')
COR=G_.intersection(box(19.3,39.3,20.15,39.9)); corta('1375-1380','GRC',COR,NAC,[VEN]); corta('1381-1385','GRC',COR,NAA,[VEN]); corta('1375-1387','GRC',em('GRC',(22.8,37.57,.17),(22.72,37.63,.12)),'Argos e Náuplia (Enghien)',[VEN,IO]+tem('Despotado da Moreia')); corta('1388-1393','GRC',em('GRC',(22.72,37.65,.09)),um('Despotado da Moreia'),[VEN])
# Trácia: Constantinopla e a costa até Mesêmbria; Gallipoli devolvida aos otomanos em 1376-1377; Filadélfia até 1390; Esmirna dos hospitalários
import shapely as _sh
MNE_=_sh.LineString([(29.1,41.23),(28.45,41.45),(28.0,41.85),(27.95,42.05),(27.68,42.45),(27.73,42.68)]).buffer(.13).union(_sh.LineString([(28.9,41.03),(28.2,41.08),(27.5,40.98),(27.42,40.87)]).buffer(.13))
corta('1375-1395','TUR BGR',MNE_,BIZ,[IO]); corta('1396-1399','TUR',bola(28.98,41.03,.13).union(bola(28.25,41.08,.1)),BIZ,[IO]); corta('1375','TUR',bola(26.67,40.41,.14),BIZ,[IO])
# --- Índia: Goa bahmânida até 1380
VIJ='Império de Vijayanagara'; BHM='Sultanato Bahmânida'; corta('1375-1379','IND',NE['IND'].intersection(box(73.6,14.85,74.35,15.8)),BHM,[VIJ])
# --- Extremo Oriente: Goryeo até agosto de 1392; a Corte do Sul no Japão até 1392; o Yunnan do príncipe de Liang até o começo de 1382; os Trần até março de 1400; Singapura até 1398; Sukhothai vassalo de 1378 a 1388
JOS=um('Reino de Joseon','Joseon'); ren('1375-1391',JOS,'Reino de Goryeo')
JPN_=um('Xogunato Ashikaga','Japão'); corta('1375-1391','JPN',adm('JPN','Nara','Wakayama').difference(box(135.6,34.45,136.2,34.9)),'Corte do Sul (Yoshino)',None); corta('1375-1380','JPN',adm('JPN','Kumamoto'),'Corte do Sul (Kyushu, clã Kikuchi)',None)
corta('1375-1381','CHN',adm('CHN','Yunnan'),'Yuan do Norte (príncipe de Liang, Yunnan)',tem('Dinastia Ming')+tem('Império Ming'))
for n in tem('Đại Việt')+tem('Đại Ngu'): ren(T,n,'Đại Việt (dinastia Trần)')
ren('1378-1387','Reino de Sukhothai','Reino de Sukhothai (vassalo de Ayutthaya)')
MCH='Chefias malaias da península'; corta('1375-1397','SGP',None,'Reino de Singapura',[MCH]+tem('Reino de Singapura'))
# --- México: Colhuacan até 1377
corta('1375-1376','MEX',novo('Colhuacan',1376),'Colhuacan',['Império Tepaneca (Azcapotzalco)',None])
# --- nomes que em 1400 (ou depois) ficaram com terra antes de o governo existir
corta(T,'GEO',None,um('Reino da Geórgia'),tem('Principado da Mingr')+tem('Principado da Gúria')+tem('Principado da Abec'))   # os principados só rompem com o rei em 1463
AQ_='Confederação Aq Qoyunlu'; corta('1375-1392','IRN',box(55.2,25.2,57.9,27.8),um('Reino de Ormuz'),[AQ_]); corta('1375-1392','IRN',None,'Macrã (chefes locais)',[AQ_]); corta('1393-1399','IRN',None,um('Império Timúrida (Timur)'),[AQ_])   # sudeste do Irã: os Aq Qoyunlu só chegam em 1469
for n in tem('Senhorio de Piombino')+tem('Principado de Piombino'): ren('1375-1398',n,um('República de Pisa'))   # dos Appiani só em fevereiro de 1399
for n in tem('Senhorio de Cesena'): ren('1375-1377',n,'Estados Papais')   # dos Malatesta em 1378
for n in tem('Mônaco'): ren('1375-1396',n,um('República de Gênova'))
for n in tem('Condado de Guastalla'): ren(T,n,MIS)   # dos Torelli em 1406
for n in tem('Marquesado de Massa e Carrara'): ren(T,n,um('República de Lucca'))   # marquesado em 1473
for n in tem('Margraviato de Brandemburgo-Kulmbach'): ren('1375-1397',n,um('Margraviato de Brandemburgo-Ansbach'))   # um só burgraviato até a morte de Frederico V
exec(open('africa57.py').read())
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0] in '?*': print('SEM NOME',y,a,n)
