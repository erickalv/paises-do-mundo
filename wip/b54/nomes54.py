# Correções dos nomes por peça, 1450-1474. A divisão parte da de 1475 já corrigida (bloco 1475-1499) e muda só o que era diferente.
# Datas em 31/dez; artigos citados em docs/decisoes/2026-12-23-bloco-1450-1474.md.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Brandemburgo-Prússia'
T='1450-1474'; COI='Índia (Companhia Inglesa das Índias Orientais)'; NADA=None   # NADA: fica o mapa do app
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
def quem(n,ano=1475): return ' '.join(a for a in divide(ano) if a!='Z' and any(x==n for x,_,_ in divide(ano)[a]))   # países em que o nome aparece
def pt(f,txt):
    '''"lon lat;lon lat" -> pontos da facção f'''
    return [(*map(float,q.split()),f) for q in txt.split(';')]
bola=lambda x,y,r:Point(x,y).buffer(r)
def km(n,g): print(n,'km²',round(km2(g))); return g
d53(T,' '.join(a for a in divide(1475) if a!='Z'))
RFE='Reino da França'; ESPA='Espanha'; RDN='República das Duas Nações'; DSA='Ducado de Saboia'; VEN='República de Veneza'; CZA='Czarado da Rússia'; NLS='República das Sete Províncias Unidas'; PIN='Povos indígenas do interior da América do Norte'; SUE='Suécia'; DNO='Dinamarca-Noruega'
MOG='Império Mogol'; RAJ0='Reinos rajputes (vassalos do Império Mogol)'; RAJ='Reinos rajputes (tributários dos maratas)'; BG0='Nababado de Bengala'; PER='Pérsia'; PBE='Países Baixos Espanhóis'; SAX='Eleitorado da Saxônia'; PBH='Países Baixos dos Habsburgo'; SOVI='Antiga Confederação Suíça'; SOF='Saboia (ocupação francesa)'; EPA='Estados Papais'
GDL,POL_='Grão-Ducado da Lituânia','Reino da Polônia'; RJP='Reinos rajputes (Mewar, Marwar, Amber e outros)'; MOI='Império Suri'
def ren(t,de,novo,paises=None):
    """troca o nome em todos os países onde ele aparece em 1475"""
    p=' '.join(paises) if isinstance(paises,list) else paises or quem(de)
    if not p: print('SEM EFEITO',t,de,'(não existe em 1475)'); return
    corta(t,p,None,novo,[de])
GPM='Grão-Principado de Moscou'
def tem(ini,ano=1475): return sorted({n for a in divide(ano) if a!='Z' for n,_,_ in divide(ano)[a] if n and n.startswith(ini)})   # nomes de 1475 que começam assim
def novo(nome,ano,*p):
    """a forma do OHM já repartida ou, se o país não a tem, a forma inteira"""
    try: return ohm(nome,ano,*p).buffer(.01)
    except AssertionError: return unary_union([r['g'] for r in OH.values() if r['n']==nome and r['y0']<=ano<=r['y1']]).buffer(.01)
def em(cc,*q): return NE[cc].intersection(unary_union([bola(*p) for p in q]))
# --- Rússia: Yaroslavl até 1463, Rostov até 1474, a Grande Perm até 1472, Ustyug de Dmitri Shemyaka até 1452
corta('1450-1462','RUS',em('RUS',(39.89,57.63,.75),(38.85,58.05,.55)),'Principado de Yaroslavl',[GPM]); corta('1450-1473','RUS',em('RUS',(39.41,57.19,.28)),'Principado de Rostov',[GPM,'Principado de Yaroslavl'])
corta('1450-1451','RUS',em('RUS',(46.3,60.76,.8)),'Ustyug (Dmitri Shemyaka)',[GPM,'República de Novgorod']); corta('1452-1474','RUS',em('RUS',(46.3,60.76,.8)),GPM,['República de Novgorod'])   # Ustyug já era dos príncipes de Moscou
corta('1450-1471','RUS',box(54.2,59.5,59,62.3).intersection(NE['RUS']),'Grande Perm',[GPM,'República de Novgorod']); corta('1472-1474','RUS',box(54.2,59.5,59,62.3).intersection(NE['RUS']),GPM,['República de Novgorod'])
# --- Ordem Teutônica: Neumark até 1455 (o resto da Prússia em 'les'); Rügen e Pomerânia sem mudança
OTT=tem('Estado da Ordem'); ren('1450-1465',OTT[0],'Estado da Ordem Teutônica'); NMK=novo('State of the Teutonic Order',1450,'POL','DEU').difference(box(16.9,52,24,56)); corta('1450-1454','POL DEU',NMK,'Estado da Ordem Teutônica',tem('Eleitorado de Brandemburgo')+tem('Marca de Brandemburgo'))
corta('1450-1456','POL',em('POL',(19.24,50.04,.2)),'Ducado de Oświęcim',tem('Reino da Polônia')+tem('Polônia'))
# --- Moldávia e Valáquia: Kilia com guarnição húngara e valáquia até janeiro de 1465
corta('1450-1464','UKR ROU',bola(29.26,45.45,.35),'Principado da Valáquia',tem('Principado da Moldávia'))
# --- Constantinopla até maio de 1453, com a Trácia até Selímbria e a costa de Mesembria; Trebizonda em 'anat'; o Despotado da Moreia até maio de 1460; o Ducado de Atenas até 1456; Lesbos até 1462; Tasos, Lemnos e Samotrácia
BIZ='Império Bizantino'; MOR='Despotado da Moreia'; ATE='Ducado de Atenas (Acciaiuoli)'; GAT='Senhorio de Lesbos (Gattilusio)'; G_=NE['GRC']; VEN='República de Veneza'
corta('1450-1452','TUR',NE['TUR'].intersection(box(27.95,40.9,29.05,41.45)),BIZ,[IO]); corta('1450-1452','BGR',em('BGR',(27.72,42.66,.16),(27.64,42.55,.1)),BIZ,[IO])
PEL=G_.intersection(box(21.0,36.3,23.25,38.33)).difference(unary_union([bola(21.7,36.85,.17),bola(21.96,36.8,.12),bola(22.8,37.6,.24),bola(21.83,38.39,.1),bola(23.1,37.45,.16)]))
corta('1450-1459','GRC',PEL,MOR,[IO]); corta('1450-1459','GRC',em('GRC',(23.04,36.69,.12)),MOR,[IO,VEN]); corta('1460-1463','GRC',em('GRC',(23.04,36.69,.12)),EPA,[IO,VEN])
corta(T,'GRC',em('GRC',(22.8,37.57,.17),(22.72,37.63,.12),(23.1,37.45,.16)),VEN,[IO]); corta('1463-1474','GRC',em('GRC',(22.72,37.63,.1)),IO,[VEN])   # Nauplia sempre; Argos até abril de 1463
corta('1450-1455','GRC',G_.intersection(box(22.75,37.95,24.1,38.5)).difference(box(23.55,38.35,24.3,39)),ATE,[IO]); corta('1450-1469','GRC',G_.intersection(box(22.8,37.95,24.7,39.1)).difference(box(22.6,37.9,23.35,38.72)).difference(box(23.3,37.9,24.1,38.33)),VEN,[IO])   # Negroponto
corta('1450-1461','GRC',G_.intersection(box(25.8,38.9,26.65,39.45)),GAT,[IO]); corta('1450-1455','GRC',G_.intersection(unary_union([box(24.95,39.75,25.5,40.05),box(24.45,40.5,24.85,40.85),box(25.4,40.35,25.75,40.55)])),GAT,[IO,VEN])
corta('1456-1463','GRC',G_.intersection(box(24.95,39.75,25.5,40.05)),IO,[VEN]); corta('1450-1459','GRC',G_.intersection(box(20.9,38.33,21.6,38.75)),'Condado Palatino de Cefalônia e Zacinto (Tocco)',[IO])
# --- Crimeia: Caffa e Soldaia genovesas até junho de 1475; Theodoro até dezembro
corta(T,'UKR RUS',unary_union([bola(35.38,45.03,.33),bola(34.97,44.85,.22),bola(36.47,45.35,.22)]).union(box(33.55,44.35,34.6,44.52)),'Gazária (colônias genovesas)',[IO]+tem('Canato da Crimeia')); corta(T,'UKR RUS',Polygon([(33.55,44.53),(33.6,44.66),(33.85,44.73),(34.15,44.66),(34.45,44.8),(34.62,44.76),(34.5,44.62),(34.15,44.5)]),'Principado de Theodoro',None)
# --- Boêmia: Matias só desde 1469; antes, o reino inteiro
LAU='Morávia, Silésia e Lusácia (Matias Corvino)'; BOE=tem('Reino da Boêmia'); ren('1450-1468',LAU,BOE[0]); ren('1458-1470',BOE[0],'Reino da Boêmia (Jorge de Poděbrady)'); ren('1450-1457',BOE[0],'Reino da Boêmia')
# --- Áustria: Ladislau, o Póstumo, de setembro de 1452 a novembro de 1457; Alberto VI na Alta Áustria de 1458 a dezembro de 1463 e em Viena desde dezembro de 1462; os condes de Cilli até novembro de 1456
HAB=tem('Terras dos Habsburgo')+[AH]; UOE,NOE=adm('AUT','Oberösterreich'),adm('AUT','Niederösterreich','Wien')
corta('1452-1456','AUT',UOE.union(NOE),'Arquiducado da Áustria (Ladislau, o Póstumo)',HAB); corta('1458-1461','AUT',UOE,'Áustria (Alberto VI)',HAB); corta('1462','AUT',UOE.union(NOE),'Áustria (Alberto VI)',HAB)
corta('1450-1455','SVN HRV AUT',unary_union([bola(15.27,46.23,.3),bola(15.0,46.45,.15),bola(15.87,46.16,.2)]),'Condado de Cilli',HAB+tem('Reino da Hungria'))
# --- Sacro Império: Turgóvia dos Habsburgo até 1460; Baixo Valais da Saboia até novembro de 1475; Hesse inteira até 1458; Holstein de Adolfo VIII até dezembro de 1459; Stettin até 1464; Mecklemburgo-Stargard até 1471; Alsácia empenhada à Borgonha de 1469 a 1474
SUI='Antiga Confederação Suíça'; TIR='Tirol e Áustria Anterior (Sigismundo)'; SAB=tem('Ducado de Saboia'); corta('1450-1459','CHE',adm('CHE','Thurgau'),TIR,[SUI]); corta(T,'CHE',adm('CHE','Vaud'),SAB[0],['Vaud (ocupação suíça)'])
corta('1450-1474','CHE',adm('CHE','Valais').intersection(box(6.7,45.8,7.28,46.45)),SAB[0],tem('República das Sete')+tem('Principado-Bispado de Sion')+tem('Valais')+[SUI]); HES=tem('Landgraviato de Hesse'); ren('1450-1463','Saxônia (Ernesto e Alberto, governo conjunto)','Eleitorado da Saxônia')   # Ernesto sucede a Frederico II em setembro de 1464
for n in HES: ren('1450-1457',n,'Landgraviato de Hesse')
corta('1450-1457','DEU',unary_union([bola(8.65,49.87,.2),bola(7.72,50.16,.12),bola(7.98,50.26,.12)]),'Condado de Katzenelnbogen',['Landgraviato de Hesse'])
SCH=unary_union([adm('DEU','Schleswig-Holstein'),NE['DNK'].intersection(box(8.4,54.8,10.1,55.45))]); DAN=tem('Reino da Dinamarca')+tem('Dinamarca')+tem('Schleswig')+tem('Ducado')
corta('1450-1458','DEU DNK',SCH,'Schleswig e Holstein (Adolfo VIII)',[n for n in DAN if 'olstein' in n or 'chleswig' in n or 'Dinamarca' in n])
corta('1469-1473','FRA DEU',NE['FRA'].intersection(box(6.85,47.45,7.65,48.05)).union(em('DEU',(7.95,47.65,.25))),'Estado Borgonhês (Carlos, o Temerário)',[TIR])
# --- Escandinávia: Carlos Knutsson na Suécia até 1457, de 1464 a 1465 e desde 1467; Cristiano I de 1457 a 1464; Sten Sture desde 1470
SWE='Suécia (União de Kalmar; regentes Sture)'; ren('1450-1456 1467-1469',SWE,'Reino da Suécia (Carlos Knutsson)'); ren('1457-1463',SWE,'Suécia (União de Kalmar, sob Cristiano I)'); ren('1464-1466',SWE,'Reino da Suécia (disputado)')
# --- Escócia e Inglaterra: Órcades e Shetland norueguesas até setembro de 1468 e maio de 1469; Berwick inglesa até abril de 1461; Roxburgh até agosto de 1460; o condado de Ross do senhor das Ilhas até 1475
ESC=tem('Reino da Escócia'); ING=tem('Reino da Inglaterra'); DIN=(tem('Reino da Dinamarca')+tem('Dinamarca'))[0]
corta('1450-1467','GBR',box(-3.6,58.7,-2.3,59.45),DIN,ESC); corta('1450-1468','GBR',box(-2.2,59.45,-.6,61),DIN,ESC); corta('1450-1460','GBR',bola(-2.01,55.78,.07),ING[0],ESC); corta('1450-1459','GBR',bola(-2.44,55.59,.06),ING[0],ESC)
corta(T,'GBR',box(-6,57.35,-3.75,58.0).union(box(-5.85,55.28,-5.38,55.87)).union(box(-6.0,57.0,-5.0,57.7)),'Senhorio das Ilhas (MacDonald)',ESC)
# --- França: a Guiena inglesa até agosto de 1451 e em 1452; o Somme da Borgonha até 1463 e desde 1465; Armagnac até março de 1473
corta('1450','FRA',adm('FRA','Gironde','Landes','Pyrénées-Atlantiques').intersection(box(-1.9,43.25,.35,45.6)).difference(bola(-.6,43.25,.3)),'Guiena (Inglaterra)',[RFE]); corta('1452','FRA',adm('FRA','Gironde'),'Guiena (Inglaterra)',[RFE])
BUR='Estado Borgonhês (Carlos, o Temerário)'; ren('1450-1466',BUR,'Estado Borgonhês (Filipe, o Bom)'); BF='Estado Borgonhês (Filipe, o Bom)'; corta('1463-1464','FRA',adm('FRA','Somme'),RFE,[BF])
GLD=novo('Duchy of Guelders',1492,'NLD','DEU') if any(r['n']=='Duchy of Guelders' for r in OH.values()) else adm('NLD','Gelderland'); corta('1450-1472','NLD DEU',GLD,'Ducado de Gueldres',[BUR,BF])
LIE='Principado-Bispado de Liège'; ren('1450-1466',LIE+' (protetorado borgonhês)',LIE); LOR=tem('Lorena (ocupação')[0]; ren(T,LOR,'Ducado da Lorena')
ren('1450-1452','Ducado de Bar (René de Anjou)','Ducado da Lorena')   # João de Anjou recebe a Lorena em 1453 e o pai fica com Bar
corta('1450-1472','FRA',adm('FRA','Gers'),'Condado de Armagnac',[RFE])
# --- Península Ibérica: a guerra civil catalã; Rossilhão francês de 1463 a 1472; Gibraltar granadina até agosto de 1462; Tânger e Arzila até agosto de 1471; Alcácer-Ceguer até outubro de 1458
CAS,ARA,GRA='Coroa de Castela','Coroa de Aragão','Emirado de Granada'; corta('1450-1461','GIB',None,GRA); corta('1462-1474','GIB',None,CAS); ren(T,'Toro e Zamora (Afonso V de Portugal)',CAS)
corta('1450-1462 1473-1474','FRA',adm('FRA','Pyrénées-Orientales'),ARA,[RFE]); corta('1450-1461','ESP',em('ESP',(-5.35,36.14,.08),(-4.39,37.1,.12)),GRA,[CAS])
corta('1462-1471','ESP',adm('ESP','Barcelona','Gerona'),'Principado da Catalunha (em revolta contra João II)',[ARA])
MRI=lambda y:'Sultanato Merínida' if y<1465 else 'Reino de Fez (xerife al-Juti)'; POR=(tem('Reino de Portugal')+tem('Portugal'))[0]; TNG=lambda *q:unary_union([bola(*p) for p in q])
for t,q,n in (('1450-1464',((-5.81,35.77,.12),(-6.04,35.47,.1)),'Sultanato Merínida'),('1465-1470',((-5.81,35.77,.12),(-6.04,35.47,.1)),'Reino de Fez (xerife al-Juti)'),('1450-1457',((-5.56,35.85,.07),),'Sultanato Merínida')): corta(t,'MAR',TNG(*q),n,None)
for n in tem('Reino Oatácida'): ren('1450-1464',n,'Sultanato Merínida'); ren('1465-1471',n,'Reino de Fez (xerife al-Juti)')
# --- Itália: Gênova livre até maio de 1458, francesa até março de 1461, livre até abril de 1464; Córsega do Banco de São Jorge desde 1453; Nápoles de Afonso V até junho de 1458; Cesena dos Malatesta até 1465; Imola dos Manfredi até 1473
GMI='Gênova (sob o duque de Milão)'; ren('1450-1457 1461-1463',GMI,'República de Gênova'); ren('1458-1460',GMI,'Gênova (domínio francês)')
NAA='Reino de Nápoles (dinastia de Aragão)'; corta('1450-1464','ITA',bola(12.24,44.14,.17),'Senhorio de Cesena (Malatesta)',[EPA]); ren('1450-1472','Imola (Riario)','Imola (Manfredi)')
# --- Chipre: Famagusta genovesa até janeiro de 1464
ren('1450-1473','Reino de Chipre (Lusignan, sob controle veneziano)','Reino de Chipre (Lusignan)'); corta('1450-1473','CYP CYN ESB WSB CNM',None,'Reino de Chipre (Lusignan)',None)
corta('1450-1463','CYP CYN ESB CNM',bola(33.94,35.12,.12),'Famagusta (Gênova)',['Reino de Chipre (Lusignan)'])
# --- Cáucaso: a Geórgia unida até 1466
GEO=tem('Reinos de Kartli')+tem('Reino da Cártlia')+tem('Reino da Cachétia')+tem('Reino da Imerícia')+tem('Reino de Kartli')+tem('Reino de Kakheti')+tem('Reino de Imereti')
for n in GEO: ren('1450-1465',n,'Reino da Geórgia')
# --- Japão: xogunato inteiro até a guerra de Ōnin (1467)
# (sem zonas de clãs em zonas54.py: vale o mapa do app)
# --- Bengala e Goa: Chittagong bengali até a conquista arracanesa de 1459; Goa de Vijayanagara até Mahmud Gawan (1472)
for n in tem('Reino de Mrauk-U'): corta('1450-1458','BGD',None,'Sultanato de Bengala (dinastia Ilyas Shahi)',[n])
GOA_=box(73.6,14.88,74.36,15.82); corta('1450-1471','IND',GOA_,'Império de Vijayanagara',['Sultanato de Bijapur','Sultanato Bahmânida']); corta('1472-1474','IND',GOA_,'Sultanato Bahmânida',['Sultanato de Bijapur'])
# --- Vietnã, Malaca e Brunei: Pahang sob o Sião até cerca de 1454; Sulu sem sultanato até 1457
corta('1450-1453','MYS',adm('MYS','Pahang'),'Pahang (sob o Sião)',tem('Sultanato de Malaca')+tem('Sultanato de Pahang')); SUL=tem('Sultanato de Sulu')
if SUL: corta('1450-1456','PHL MYS',None,NADA,SUL)
# --- Américas: Império Asteca por etapas
AZN='Império Asteca'; corta(T,'MEX GTM',None,NADA,[AZN]); AZT=lambda y:cl('Aztec Triple Alliance',y).intersection(NE['MEX'].union(NE['GTM'])).difference(bola(-98.17,19.35,.22))
for t,y in (('1450-1457',1454),('1458-1468',1463),('1469-1474',1472)): corta(t,'MEX GTM',AZT(y),AZN,[None])
# Império Inca e reino chimu pela Cliopatria; a queda de Chan Chan por volta de 1470
INC='Império Inca'; IP='PER BOL ECU CHL ARG COL'; IW=unary_union([NE[a] for a in IP.split()]); CHM=cl('Chimu Empire',1460).intersection(IW); corta(T,IP,None,NADA,[INC])
corta('1450-1470',IP,cl('Inca Empire',1460).intersection(IW).difference(CHM),INC,[None]); corta('1471-1474',IP,cl('Inca Empire',1460).union(CHM).buffer(.02).intersection(IW),INC,[None]); corta('1450-1470','PER ECU',CHM,'Reino Chimú',[None])
exec(open('africa54.py').read())
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0] in '?*': print('SEM NOME',y,a,n)
