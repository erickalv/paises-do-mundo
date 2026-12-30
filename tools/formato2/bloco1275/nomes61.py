# Correções dos nomes por peça, 1275-1299. A divisão parte da de 1300 já corrigida (bloco 1300-1324) e muda só o que era diferente.
# Datas em 31/dez; artigos citados em docs/decisoes/2026-12-23-bloco-1275-1299.md.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Brandemburgo-Prússia'
T='1275-1299'; COI='Índia (Companhia Inglesa das Índias Orientais)'; NADA=None   # NADA: fica o mapa do app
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
def quem(n,ano=1300): return ' '.join(a for a in divide(ano) if a!='Z' and any(x==n for x,_,_ in divide(ano)[a]))   # países em que o nome aparece
def pt(f,txt):
    '''"lon lat;lon lat" -> pontos da facção f'''
    return [(*map(float,q.split()),f) for q in txt.split(';')]
bola=lambda x,y,r:Point(x,y).buffer(r)
def km(n,g): print(n,'km²',round(km2(g))); return g
d60(T,' '.join(a for a in divide(1300) if a!='Z'))
RFE='Reino da França'; ESPA='Espanha'; RDN='República das Duas Nações'; DSA='Ducado de Saboia'; VEN='República de Veneza'; CZA='Czarado da Rússia'; NLS='República das Sete Províncias Unidas'; PIN='Povos indígenas do interior da América do Norte'; SUE='Suécia'; DNO='Dinamarca-Noruega'
MOG='Império Mogol'; RAJ0='Reinos rajputes (vassalos do Império Mogol)'; RAJ='Reinos rajputes (tributários dos maratas)'; BG0='Nababado de Bengala'; PER='Pérsia'; PBE='Países Baixos Espanhóis'; SAX='Eleitorado da Saxônia'; PBH='Países Baixos dos Habsburgo'; SOVI='Antiga Confederação Suíça'; SOF='Saboia (ocupação francesa)'; EPA='Estados Papais'
GDL,POL_='Grão-Ducado da Lituânia','Reino da Polônia'; RJP='Reinos rajputes (Mewar, Marwar, Amber e outros)'; MOI='Império Suri'
def ren(t,de,novo,paises=None):
    """troca o nome em todos os países onde ele aparece em 1300"""
    p=' '.join(paises) if isinstance(paises,list) else paises or quem(de)
    if not p: print('SEM EFEITO',t,de,'(não existe em 1300)'); return
    corta(t,p,None,novo,[de])
GPM='Grão-Principado de Moscou'
def tem(ini,ano=1300): return sorted({n for a in divide(ano) if a!='Z' for n,_,_ in divide(ano)[a] if n and n.startswith(ini)})   # nomes de 1300 que começam assim
def novo(nome,ano,*p):
    """a forma do OHM já repartida ou, se o país não a tem, a forma inteira"""
    try: return ohm(nome,ano,*p).buffer(.01)
    except AssertionError: return unary_union([r['g'] for r in OH.values() if r['n']==nome and r['y0']<=ano<=r['y1']]).buffer(.01)
def em(cc,*q): return NE[cc].intersection(unary_union([bola(*p) for p in q]))
def um(ini,*alt):
    """o primeiro nome de 1300 que começa assim"""
    for q in (ini,)+alt:
        l=tem(q)
        if l: return l[0]
    print('NOME NÃO ACHADO',ini); return ini
HOO='Horda de Ouro'; IO='Império Otomano'; BIZ='Império Bizantino'; G_=NE['GRC']; BOL=um('Reino da Boêmia'); HUN_=um('Reino da Hungria')
T_=lambda *p: sorted({n for q in p for n in tem(q)})   # todos os nomes de 1300 que começam assim
def rt(t,p,novo_):
    """troca o nome de tudo o que em 1300 começa por p"""
    for n in T_(*([p] if isinstance(p,str) else p)): ren(t,n,novo_)
MER='Sultanato Merínida'; CHA='Canato de Chagatai'; IC='ITA'; TSC='Senhorio de Verona (Della Scala)'
# --- Rússia: Kolomna de Riazã, Mozhaysk de Smolensk; Pereslavl de Dmitri até 1294 e Moscou de Daniel como principados próprios de Vladimir
SMO=um('Principado de Smolensk','Grão-Principado de Smolensk'); rt(T,'Galícia e Vol','Galícia e Volínia (Leão I)')
# --- Polônia partilhada: por cidades em zonas61.py. Boêmia de Otacar II até agosto de 1278, com Caríntia, Carníola, Áustria e Estíria até novembro de 1276
BOL=um('Reino da Boêmia'); BOO='Reino da Boêmia (Otacar II)'; BOV='Reino da Boêmia (Venceslau II)'; [ren('1275-1277',n,BOO) for n in T_('Reino da Boêmia')]; [ren('1278-1299',n,BOV) for n in T_('Reino da Boêmia')]
HAA=um('Terras dos Habsburgo'); TKC=um('Tirol, Caríntia'); AEO='Áustria, Estíria, Caríntia e Carníola (Otacar II)'
HHB='Terras dos Habsburgo (Rodolfo I)'; ren('1276-1281',HAA,HHB); ren('1282-1299',HAA,'Terras dos Habsburgo (Alberto I)')
corta('1275','AUT',None,AEO,[HAA]); corta('1275','AUT SVN',adm('AUT','Kärnten').union(NE['SVN']),AEO,[TKC]); corta('1276-1285','AUT SVN',adm('AUT','Kärnten').union(NE['SVN']),HHB,[TKC]); ren('1275-1285',TKC,'Tirol (Meinhard II)'); ren('1286-1294',TKC,'Tirol, Caríntia e Carníola (Meinhard II)')
BRW=um('Marca de Brandemb'); TUR=T_('Turíngia e Meissen','Meissen'); [ren('1275-1287',n,'Turíngia e Meissen (Henrique, o Ilustre, e Alberto)') for n in TUR]; [ren('1288-1291',n,'Turíngia e Meissen (Alberto, o Degenerado)') for n in TUR]
BBX=T_('Baixa Baviera'); ABX=T_('Alta Baviera'); [ren('1275-1289',n,'Baixa Baviera (Henrique XIII)') for n in BBX]; [ren('1290-1299',n,'Baixa Baviera (Otão III e irmãos)') for n in BBX]; [ren('1275-1293',n,'Alta Baviera (Luís II)') for n in ABX]
# --- Países Baixos: Holanda de Florêncio V até junho de 1296, João I até novembro de 1299, com Hainaut depois; Limburgo de Gueldres até Worringen (1288); Flandres de Guido, ocupada em parte pela França desde 1297
FLA=T_('Condado de Flandres','Flandres'); [ren('1275-1277',n,'Condado de Flandres (Margarida)') for n in FLA]; [ren('1278-1299',n,'Condado de Flandres (Guido de Dampierre)') for n in FLA]; rt('1275-1280','Condado de Luxemburgo','Condado de Luxemburgo (Henrique V)'); rt('1281-1287','Condado de Luxemburgo','Condado de Luxemburgo (Henrique VI)'); rt('1288-1299','Condado de Luxemburgo','Condado de Luxemburgo (Henrique VII)')
HZW=[n for n in T_('Holanda, Zelândia','Condado da Holanda')]; corta('1275-1298','BEL FRA',None,'Condado de Hainaut (Avesnes)',HZW); [ren('1275-1295',n,'Condado da Holanda (Florêncio V)') for n in HZW]; [ren('1296-1298',n,'Condado da Holanda (João I)') for n in HZW]
BRB=T_('Ducado de Brabante'); [ren('1275-1293',n,'Ducado de Brabante (João I)') for n in BRB]; [ren('1294-1299',n,'Ducado de Brabante (João II)') for n in BRB]
# --- Noruega de Magnus VI até maio de 1280 e de Érico II até julho de 1299; Provença com o rei de Nápoles: Carlos I até janeiro de 1285, Carlos II depois
NOH=T_('Reino da Noruega'); [ren('1275-1279',n,'Reino da Noruega (Magnus VI)') for n in NOH]; [ren('1280-1298',n,'Reino da Noruega (Érico II)') for n in NOH]; [ren('1299',n,'Reino da Noruega (Haakon V)') for n in NOH]
PRV=T_('Condado da Provença'); [ren('1275-1284',n,'Condado da Provença (Carlos I de Anjou)') for n in PRV]; [ren('1285-1299',n,'Condado da Provença (Carlos II)') for n in PRV]
# --- França: Lyon do arcebispo; Franco-Condado de Otão IV até março de 1295; Navarra com o rei da França desde agosto de 1284; Guiena inglesa até março de 1294, ocupada até 1303
rt('1275-1278','Franco-Condado','Franco-Condado (Adelaide)'); rt('1279-1294','Franco-Condado','Franco-Condado (Otão IV)'); GUI=T_('Guiena'); [ren('1275-1293',n,'Guiena (Inglaterra)') for n in GUI]; [ren('1294-1299',n,'Guiena (ocupação francesa)') for n in GUI]
AGE=adm('FRA','Lot-et-Garonne'); corta('1275-1278','FRA',AGE,RFE,['Guiena (Inglaterra)']); corta('1279-1293','FRA',AGE,'Guiena (Inglaterra)',[RFE]); rt('1275-1285','Ducado da Bretanha','Ducado da Bretanha (João I)'); rt('1286-1299','Ducado da Bretanha','Ducado da Bretanha (João II)'); rt('1275-1299','Delfinado','Delfinado (João I e Humberto I)')
# --- Nápoles e Sicília: um só reino de Carlos I até março de 1282; Sicília aragonesa desde setembro de 1282; Reggio e parte da Calábria nas mãos dos sicilianos
NAP=T_('Reino de Nápoles'); SIC=T_('Reino da Sicília'); [ren('1275-1281',n,'Reino da Sicília (Carlos I de Anjou)') for n in NAP+SIC]; [ren('1282-1284',n,'Reino de Nápoles (Carlos I de Anjou)') for n in NAP]; [ren('1285-1299',n,'Reino de Nápoles (Carlos II)') for n in NAP]
[ren('1282-1295',n,'Reino da Sicília (Pedro III e Jaime de Aragão)') for n in SIC]; [ren('1296-1299',n,'Reino da Sicília (Frederico III)') for n in SIC]
# --- Itália: Milão dos Della Torre até janeiro de 1277 e dos Visconti depois; Sassari pisana até c. 1284-1294; Gênova na Córsega depois de Meloria (agosto de 1284)
MIL=um('Senhorio de Milão'); ren('1275-1276',MIL,'Senhorio de Milão (Della Torre)'); ren('1277-1299',MIL,'Senhorio de Milão (Visconti)'); rt('1275-1282','Senhorio de Treviso','Comuna de Treviso'); PIS='República de Pisa'; SAS=um('Sassari e senhorios'); ren('1275-1293',SAS,PIS) if 0 else None
# --- Ibéria: Tarifa merínida até outubro de 1292 e Algeciras até 1294; Múrcia inteira de Castela até 1296; Maiorca de Jaime II até 1285, Aragão até 1298; Menorca muçulmana até janeiro de 1287
CAS=um('Coroa de Castela'); GRA=um('Reino de Granada','Emirado de Granada'); ARA='Coroa de Aragão'; MER=um('Sultanato Merínida'); MAI=T_('Reino de Maiorca')
corta('1275-1291','ESP',bola(-5.6,36.03,.13),MER,None); corta('1275-1293','ESP',bola(-5.45,36.14,.1),MER,[CAS,GRA]); corta('1275-1295','ESP',adm('ESP','Murcia').union(adm('ESP','Alicante')),CAS,[ARA])
corta('1275','FRA',None,ARA,MAI) if MAI else None; [corta(t,'ESP',NE['ESP'].intersection(box(1.1,38.5,4.4,40.1)),ARA,MAI or None) for t in ('1275','1285-1297')]; corta('1275-1286','ESP',bola(4.1,39.97,.35),'Menorca (ra\'is muçulmano)',None)
# --- Ilhas Britânicas: Gales por cidades em zonas61.py; Escócia de Alexandre III, da guarda do reino e de João Balliol; ocupação inglesa de julho de 1296 a setembro de 1297; Man escocesa até 1289
ESC='Reino da Escócia'; ING=um('Reino da Inglaterra'); SULE=adm('GBR','Scottish Borders','Dumfries and Galloway','East Lothian','Midlothian','Edinburgh','West Lothian'); SOE='Sul da Escócia (ocupação inglesa)'
ren('1275-1295',SOE,ESC); corta('1296','GBR',None,'Escócia (administração inglesa)',[ESC,SOE]); corta('1297','GBR',SULE.difference(bola(-2.0,55.78,.12)),ESC,[SOE])
MAN_=' '.join(a for a in ('IMN','GBR') if a in D[1290]); MANG=NE['IMN'] if 'IMN' in NE else bola(-4.55,54.23,.35); corta('1275-1289',MAN_,MANG,ESC,[ING])
# --- Escandinávia: Vyborg e a Carélia ocidental de Novgorod até 1293; Suécia de Magnus Ladulås até 1290
SUE_=um('Reino da Suécia'); ren('1275-1289',SUE_,'Reino da Suécia (Magnus Ladulås)'); corta('1275-1292','RUS FIN',bola(28.75,60.71,.9),'República de Novgorod',[SUE_,'Reino da Suécia (Magnus Ladulås)'])
# --- Bálcãs: Bulgária de Constantino Tikh (1277), Ivailo (1279), Ivan Asen III, Jorge I Terter (1280-1292), Smilets (1298) e Chaka (1299); Skopje bizantina até 1282; Atenas dos de la Roche; Tessália de João I até 1289; Épiro de Nicéforo I até c. 1297
for t,q in (('1275-1277','Constantino Tikh'),('1278','Ivailo'),('1279','Ivan Asen III'),('1280-1291','Jorge I Terter'),('1292-1297','Smilets'),('1298-1299','Ivan II e Chaka')): rt(t,'Império Búlgaro',f'Império Búlgaro ({q})')
for t,q in (('1275-1277','Constantino Tikh'),('1278','Ivailo'),('1279','Ivan Asen III'),('1280-1290','Jorge I Terter')): corta(t,'BGR SRB ROU',None,f'Império Búlgaro ({q})',['Despotado de Vidin (Shishman)'])   # Shishman com a proteção tártara desde 1291. Wikipedia: Shishman of Vidin
BIZ='Império Bizantino'; TES=T_('Tessália'); [ren('1275-1288',n,'Tessália (João I Ducas)') for n in TES]; EPI=T_('Despotado do Épiro'); [ren('1275-1296',n,'Despotado do Épiro (Nicéforo I)') for n in EPI]
SRK='Reino da Sérvia'; corta('1275-1281','MKD KOS SRB',NE['MKD'],BIZ,[SRK])
# --- Levante: condado de Trípoli até abril de 1289; Latakia do principado de Antioquia até abril de 1287; reino de Jerusalém no litoral até maio-agosto de 1291
MAM='Sultanato Mameluco'; corta('1275-1288','LBN SYR',novo('County of Tripoli',1280) if any(r['n']=='County of Tripoli' for r in OH.values()) else cl('County of Tripoli',1280),'Condado de Trípoli',[MAM]); corta('1275-1286','SYR',bola(35.79,35.52,.13),'Latakia (Principado de Antioquia)',[MAM])
LITJ=unary_union([bola(x,y,r) for x,y,r in ((35.07,32.92,.13),(35.2,33.27,.12),(35.37,33.56,.1),(35.5,33.88,.1),(34.94,32.7,.07),(35.0,32.81,.08))]); corta('1275-1290','ISR LBN PSX',LITJ,'Reino de Jerusalém (Acre)',[MAM])
# --- Ásia Oriental: a corte Song até fevereiro de 1276 e a resistência no sul até março de 1279; Jeju mongol de 1273 a 1294
YUA=um('Dinastia Yuan','Império Yuan'); SNG='Dinastia Song (sul)'; SUL_=cl('Southern Song',1275) if any(r[0]=='Southern Song' for r in CL) else cl('Song Dynasty',1275)
corta('1275','CHN',SUL_.intersection(NE['CHN']),SNG,[YUA]); corta('1276-1277','CHN',adm('CHN','Guangdong','Fujian','Guangxi'),SNG,[YUA]); corta('1278','CHN',adm('CHN','Guangdong'),SNG,[YUA]); corta('1275-1293','KOR',bola(126.55,33.38,.6),YUA,None)
# --- Índia e sudeste da Ásia: reinos por cidades em zonas61.py; Hariphunchai até 1291; Lan Na chamada Ngoenyang até 1291; Singhasari até maio de 1292, Kediri de Jayakatwang até 1293
MJP=T_('Majapahit','Império Majapahit'); [ren('1275-1291',n,'Reino de Singhasari') for n in MJP]; [ren('1292',n,'Reino de Kediri (Jayakatwang)') for n in MJP]
LNA=um('Reino de Lan Na'); ren('1275-1291',LNA,'Reino de Ngoenyang (Mangrai)'); corta('1275-1291','THA',adm('THA','Lamphun','Lampang').union(bola(98.99,18.79,.35)),'Hariphunchai',['Reino de Ngoenyang (Mangrai)'])
# --- Bugia e Constantina só se separam de Túnis em 1285. Wikipedia: Hafsid dynasty
[ren('1275-1284',n,HAF_) for HAF_ in (T_('Reino Haféssida')or[None])[:1] if HAF_ for n in T_('Haféssidas de Bugia')]
# --- Moscou de Daniel e dos filhos: principado pequeno dentro das terras do grão-príncipe de Vladimir até 1327 (funda.txt dá o nome Vladimir ao grão-principado). Wikipedia: Principality of Moscow, Daniel of Moscow, Yury of Moscow
corta('1275-1282','RUS',None,GPM,['Principado de Moscou'])
# --- Vale do Pó e Romanha: Módena dos Este desde 1288 e Reggio desde 1290; Piacenza de Alberto Scotti desde 1290; Cremona dos Cavalcabò desde 1276; a Romanha só é do papa desde 1278, com Rodolfo I; Malatesta em Rimini desde 1295, Ordelaffi em Forlì desde 1296, Maghinardo Pagani em Faenza e Imola desde c. 1291. Wikipedia: Modena, Reggio Emilia, Piacenza, Cremona, Romagna
corta('1275-1287','ITA',adm('ITA','Modena'),'Comuna de Módena',['Marquesado de Ferrara']); corta('1275-1289','ITA',adm('ITA','Reggio Emilia'),'Comuna de Reggio',['Marquesado de Ferrara'])
corta('1275-1289','ITA',None,'Comuna de Piacenza',['Senhorio de Piacenza (Scotti)']); corta('1275','ITA',None,'Comuna de Cremona',['Senhorio de Cremona (Cavalcabò)'])
for t_,n_ in (('1275-1294',T_('Senhorio de Rimini')),('1275-1295',T_('Forlì')),('1275-1290',['Faenza e Imola (Maghinardo Pagani)'])):
    corta(t_,'ITA',None,'Estados Papais',n_)
corta('1275-1277','ITA',adm('ITA','Forlì-Cesena','Rimini','Ravenna').union(bola(11.71,44.36,.2)),'Comunas da Romanha',['Estados Papais'])
exec(open('africa61.py').read())
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0] in '?*': print('SEM NOME',y,a,n)
