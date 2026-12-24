# Correções dos nomes por peça, 1425-1449. A divisão parte da de 1450 já corrigida (bloco 1450-1474) e muda só o que era diferente.
# Datas em 31/dez; artigos citados em docs/decisoes/2026-12-23-bloco-1425-1449.md.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Brandemburgo-Prússia'
T='1425-1449'; COI='Índia (Companhia Inglesa das Índias Orientais)'; NADA=None   # NADA: fica o mapa do app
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
def quem(n,ano=1450): return ' '.join(a for a in divide(ano) if a!='Z' and any(x==n for x,_,_ in divide(ano)[a]))   # países em que o nome aparece
def pt(f,txt):
    '''"lon lat;lon lat" -> pontos da facção f'''
    return [(*map(float,q.split()),f) for q in txt.split(';')]
bola=lambda x,y,r:Point(x,y).buffer(r)
def km(n,g): print(n,'km²',round(km2(g))); return g
d54(T,' '.join(a for a in divide(1450) if a!='Z'))
RFE='Reino da França'; ESPA='Espanha'; RDN='República das Duas Nações'; DSA='Ducado de Saboia'; VEN='República de Veneza'; CZA='Czarado da Rússia'; NLS='República das Sete Províncias Unidas'; PIN='Povos indígenas do interior da América do Norte'; SUE='Suécia'; DNO='Dinamarca-Noruega'
MOG='Império Mogol'; RAJ0='Reinos rajputes (vassalos do Império Mogol)'; RAJ='Reinos rajputes (tributários dos maratas)'; BG0='Nababado de Bengala'; PER='Pérsia'; PBE='Países Baixos Espanhóis'; SAX='Eleitorado da Saxônia'; PBH='Países Baixos dos Habsburgo'; SOVI='Antiga Confederação Suíça'; SOF='Saboia (ocupação francesa)'; EPA='Estados Papais'
GDL,POL_='Grão-Ducado da Lituânia','Reino da Polônia'; RJP='Reinos rajputes (Mewar, Marwar, Amber e outros)'; MOI='Império Suri'
def ren(t,de,novo,paises=None):
    """troca o nome em todos os países onde ele aparece em 1450"""
    p=' '.join(paises) if isinstance(paises,list) else paises or quem(de)
    if not p: print('SEM EFEITO',t,de,'(não existe em 1450)'); return
    corta(t,p,None,novo,[de])
GPM='Grão-Principado de Moscou'
def tem(ini,ano=1450): return sorted({n for a in divide(ano) if a!='Z' for n,_,_ in divide(ano)[a] if n and n.startswith(ini)})   # nomes de 1450 que começam assim
def novo(nome,ano,*p):
    """a forma do OHM já repartida ou, se o país não a tem, a forma inteira"""
    try: return ohm(nome,ano,*p).buffer(.01)
    except AssertionError: return unary_union([r['g'] for r in OH.values() if r['n']==nome and r['y0']<=ano<=r['y1']]).buffer(.01)
def em(cc,*q): return NE[cc].intersection(unary_union([bola(*p) for p in q]))
# --- Escócia: Alexandre MacDonald só é conde de Ross desde 1437; antes o condado ficou com a Coroa e com os Stewart (Wikipedia: Earl of Ross; Alexander of Islay, Earl of Ross)
corta('1425-1436','GBR',box(-6,57.35,-3.7,58.1),'Reino da Escócia',['Senhorio das Ilhas (MacDonald)'])
# --- Rússia e estepe: Ustyug de Shemyaka só desde 1450; a Horda de Ouro inteira até os canatos da Crimeia (1441), de Cazã (1438) e da Horda Nogai (1440)
ren(T,'Ustyug (Dmitri Shemyaka)',GPM); HOO='Horda de Ouro'
for n,t in (('Canato da Crimeia','1425-1440'),('Canato de Cazã','1425-1437'),('Grande Horda Nogai','1425-1439')): ren(t,n,HOO)
ren('1425-1449','Grande Horda',HOO)
# --- Hussitas: a Boêmia sem rei reconhecido até agosto de 1436; Alberto da Áustria na Morávia desde 1423; Silésia e Lusácia com Sigismundo
BOE=tem('Reino da Boêmia'); MOV=adm('CZE','Jihomoravský','Zlínský','Olomoucký','Moravskoslezský'); ALB='Ducado da Áustria e Morávia (Alberto V)'
corta('1425-1435','CZE',MOV,ALB,BOE); corta('1425-1435','CZE',None,'Boêmia (hussitas)',BOE); corta('1425-1435','POL DEU',None,'Silésia e Lusácia (Sigismundo)',BOE)
# --- Áustria: Alberto V até outubro de 1439; o Tirol de Frederico IV até junho de 1439, de Sigismundo desde 1446
HAB=tem('Terras dos Habsburgo')+[AH]; UOE,NOE=adm('AUT','Oberösterreich'),adm('AUT','Niederösterreich','Wien'); corta('1425-1438','AUT',UOE.union(NOE),ALB,HAB)
TIR='Tirol e Áustria Anterior (Sigismundo)'; ren('1425-1438',TIR,'Tirol e Áustria Anterior (Frederico IV)'); ren('1439-1445',TIR,HAB[0])
TUR_='Landgraviato da Turíngia (Guilherme III)'; ren('1425-1439',TUR_,'Landgraviato da Turíngia (Frederico, o Pacífico)'); ren('1440-1444',TUR_,'Eleitorado da Saxônia')
# --- Baviera: Ingolstadt até 1447; Straubing até a partilha de 1429
BAV=tem('Ducado da Baviera'); corta('1425-1446','DEU',unary_union([bola(11.42,48.76,.22),bola(11.18,48.73,.17),bola(10.9,48.66,.12),bola(11.18,48.56,.12)]),'Ducado da Baviera-Ingolstadt',BAV); corta('1425-1428','DEU',unary_union([bola(12.57,48.88,.32),bola(12.87,49.05,.3),bola(13.1,48.75,.2),bola(12.2,48.9,.15)]),'Ducado da Baviera-Straubing',BAV)
# --- Países Baixos: a Holanda, a Zelândia e o Hainaut até a cessão de abril de 1433; Brabante e Limburgo até agosto de 1430; Namur até março de 1429; Luxemburgo até novembro de 1443
BF='Estado Borgonhês (Filipe, o Bom)'; corta('1425-1432','NLD BEL FRA',unary_union([adm('NLD','Noord-Holland','Zuid-Holland','Zeeland'),adm('BEL','Hainaut'),em('FRA',(3.52,50.36,.18),(3.93,50.28,.14))]),'Holanda, Zelândia e Hainaut (Jacqueline da Baviera)',[BF])
corta('1425-1429','NLD BEL',unary_union([adm('NLD','Noord-Brabant'),adm('BEL','Antwerp','Brussels','Flemish Brabant','Walloon Brabant')]),'Ducado de Brabante',[BF]); corta('1425-1428','BEL',adm('BEL','Namur').intersection(box(4.5,50.25,5.3,50.7)),'Condado de Namur',[BF])
corta('1425-1442','LUX BEL FRA DEU',unary_union([NE['LUX'],adm('BEL','Luxembourg'),em('FRA',(6.17,49.36,.14))]),'Ducado de Luxemburgo (Isabel de Görlitz)',[BF])
ren('1425-1426','Schleswig e Holstein (Adolfo VIII)','Schleswig e Holstein (Henrique IV)')
# --- Escandinávia: Érico da Pomerânia deposto na Suécia; Cristóvão da Baviera de 1440 a janeiro de 1448; Gotlândia de Érico até 1449
SWE=tem('Reino da Suécia (Carlos')[0]; ren('1425-1433',SWE,'Suécia (União de Kalmar, sob Érico da Pomerânia)'); ren('1434-1439',SWE,'Suécia (em revolta contra Érico da Pomerânia)'); ren('1440-1447',SWE,'Suécia (União de Kalmar, sob Cristóvão da Baviera)')
corta('1439-1448','SWE',NE['SWE'].intersection(box(17.9,56.8,19.6,58.1)),'Gotlândia (Érico da Pomerânia)',tem('Reino da Dinamarca')+tem('Dinamarca')+[SWE])
# --- Itália: os Visconti até agosto de 1447, a República Ambrosiana até fevereiro de 1450; Bréscia veneziana desde 1426, Bérgamo desde 1428, Ravena desde 1441, Crema desde 1449
MIL=tem('Ducado de Milão')[0]; MIV='Ducado de Milão (Visconti)'; MIA='República Ambrosiana (Milão)'; ren('1425-1446',MIL,MIV); ren('1447-1449',MIL,MIA)
corta('1425','ITA',adm('ITA','Brescia'),MIV,[VEN]); corta('1425-1427','ITA',adm('ITA','Bergamo'),MIV,[VEN]); CRM=bola(9.69,45.36,.12); corta('1425-1446','ITA',CRM,MIV,[VEN]); corta('1447-1448','ITA',CRM,MIA,[VEN])
SAB=tem('Ducado de Saboia'); corta('1425-1426','ITA',adm('ITA','Vercelli').difference(bola(8.0,45.75,.2)),MIV,SAB); corta('1425-1438','CHE',adm('CHE','Ticino').intersection(box(8.3,46.3,8.93,46.65)),MIV,tem('Antiga Conf')); corta('1425-1430','FRA',adm('FRA','Meuse').difference(bola(5.39,49.16,.14)),'Ducado de Bar',tem('Ducado da Lorena'))   # Vercelli (paz de dezembro de 1427), Leventina (Uri desde 1439), Bar e Lorena unidos em 1431
corta('1425-1440','ITA',bola(12.2,44.42,.17),'Senhorio de Ravena (Da Polenta)',[VEN,EPA]); ren('1425-1434','República de Gênova','Gênova (sob o duque de Milão)')
ren('1425-1444','Senhorio de Pesaro (Sforza)','Senhorio de Pesaro (Malatesta)'); ren('1425','Forlì (Ordelaffi)',MIV); ren('1426-1432','Forlì (Ordelaffi)',EPA); ren('1425','Imola (Manfredi)',MIV); ren('1426-1433','Imola (Manfredi)',EPA); ren('1434-1438','Imola (Manfredi)',MIV)
corta('1434-1444','ITA',adm('ITA','Macerata','Fermo','Ascoli Piceno').union(bola(13.24,43.52,.15)),'Marca de Ancona (Francesco Sforza)',[EPA])
for n in tem('Bolonha'): ren('1425-1427 1431-1437',n,EPA); ren('1428-1430',n,'Comuna de Bolonha'); ren('1438-1442',n,MIV)
NAA='Reino de Nápoles (dinastia de Aragão)'; ren('1425-1434',NAA,'Reino de Nápoles (dinastia de Anjou-Durazzo)'); ren('1435-1441',NAA,'Reino de Nápoles (disputado entre Renato de Anjou e Afonso V)')
# --- Bálcãs: Salônica veneziana até março de 1430; Ioannina dos Tocco até outubro de 1430 e Arta até março de 1449; Kilia moldava até 1448
IO='Império Otomano'; G_=NE['GRC']; EPI='Despotado do Épiro (Tocco)'
corta('1425-1429','GRC',em('GRC',(22.95,40.63,.14)),VEN,[IO]); corta('1425-1429','GRC',G_.intersection(box(20.2,39.35,21.1,39.95)),EPI,[IO]); corta('1425-1448','GRC',G_.intersection(box(20.4,38.75,21.45,39.35)),EPI,[IO]); corta('1425-1449','GRC',G_.intersection(box(20.9,38.33,21.6,38.75)),EPI,tem('Condado Palatino')+[IO])
corta('1425-1447','UKR ROU',bola(29.26,45.45,.35),tem('Principado da Moldávia')[0],tem('Principado da Valáquia')+tem('Valáquia'))
MRK=tem('Reino de Mrauk-U')+tem('Arracão'); [ren('1425-1428',n,'Arracão (disputado entre Ava e Pegu)') for n in MRK]
# --- Rússia lituana, Prússia: em 'les'. Extremo Oriente: Ryukyu em dois reinos até 1429; Sukhothai até 1438; Nan e Phrae até 1449 e 1443
ren('1425-1428','Reino de Ryukyu','Reinos de Chūzan e Nanzan (Ryukyu)'); SIA=tem('Reino de Ayutthaya')
corta('1425-1437','THA',adm('THA','Sukhothai','Phitsanulok','Kamphaeng Phet','Phichit','Uttaradit').union(adm('THA','Nakhon Sawan').intersection(box(99,15.6,101,17))),'Reino de Sukhothai (vassalo de Ayutthaya)',SIA)
LNA=tem('Lan Na')+tem('Reino de Lan Na'); corta('1425-1448','THA',adm('THA','Nan'),'Reino de Nan',LNA); corta('1425-1442','THA',adm('THA','Phrae'),'Reino de Phrae',LNA)
# --- Atlântico: Açores sem colonos até 1439; Arguim só desde 1445
corta('1425-1438','PRT',NE['PRT'].intersection(box(-32,36,-24,40)),NADA)
# --- Américas: Azcapotzalco até 1428; o Império Inca só desde 1438; a liga de Mayapan até 1441
AZN='Império Asteca'; corta(T,'MEX GTM',None,NADA,[AZN]); AZT=lambda y:cl('Aztec Triple Alliance',y).intersection(NE['MEX']).difference(bola(-98.17,19.35,.22))
corta('1425-1427','MEX',AZT(1435),'Império Tepaneca (Azcapotzalco)',[None])
for t,y in (('1428-1439',1435),('1440-1449',1445)): corta(t,'MEX',AZT(y),AZN,[None])
INC='Império Inca'; IP='PER BOL ECU CHL ARG COL'; corta('1425-1437',IP,None,NADA,[INC]); corta('1425-1437','PER',novo('Cuzco',1430),'Reino de Cusco',[None]); corta('1425-1437','PER',novo('Chanka',1430),'Chancas',[None])
corta('1425-1440','MEX BLZ GTM',novo('Luub Mayapan',1430),'Liga de Mayapan')
exec(open('africa55.py').read())
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0] in '?*': print('SEM NOME',y,a,n)
