# Correções dos nomes por peça, 1025-1049. A divisão parte da de 1050 já corrigida (bloco 1050-1074) e muda só o que era diferente.
# Datas em 31/dez; artigos citados em docs/decisoes/2026-12-24-bloco-1025-1049.md.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Brandemburgo-Prússia'
T='1025-1049'; COI='Índia (Companhia Inglesa das Índias Orientais)'; NADA=None   # NADA: fica o mapa do app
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
def quem(n,ano=1050): return ' '.join(a for a in divide(ano) if a!='Z' and any(x==n for x,_,_ in divide(ano)[a]))   # países em que o nome aparece
def pt(f,txt):
    '''"lon lat;lon lat" -> pontos da facção f'''
    return [(*map(float,q.split()),f) for q in txt.split(';')]
bola=lambda x,y,r:Point(x,y).buffer(r); REI='Sacro Império Romano'
def km(n,g): print(n,'km²',round(km2(g))); return g
d70(T,' '.join(a for a in divide(1050) if a!='Z'))
RFE='Reino da França'; ESPA='Espanha'; RDN='República das Duas Nações'; DSA='Ducado de Saboia'; VEN='República de Veneza'; CZA='Czarado da Rússia'; NLS='República das Sete Províncias Unidas'; PIN='Povos indígenas do interior da América do Norte'; SUE='Suécia'; DNO='Dinamarca-Noruega'
MOG='Império Mogol'; RAJ0='Reinos rajputes (vassalos do Império Mogol)'; RAJ='Reinos rajputes (tributários dos maratas)'; BG0='Nababado de Bengala'; PER='Pérsia'; PBE='Países Baixos Espanhóis'; SAX='Eleitorado da Saxônia'; PBH='Países Baixos dos Habsburgo'; SOVI='Antiga Confederação Suíça'; SOF='Saboia (ocupação francesa)'; EPA='Estados Papais'
GDL,POL_='Grão-Ducado da Lituânia','Reino da Polônia'; RJP='Reinos rajputes (Mewar, Marwar, Amber e outros)'; MOI='Império Suri'
def ren(t,de,novo,paises=None):
    """troca o nome em todos os países onde ele aparece em 1050"""
    p=' '.join(paises) if isinstance(paises,list) else paises or quem(de)
    if not p: print('SEM EFEITO',t,de,'(não existe em 1050)'); return
    corta(t,p,None,novo,[de])
GPM='Grão-Principado de Moscou'
def tem(ini,ano=1050): return sorted({n for a in divide(ano) if a!='Z' for n,_,_ in divide(ano)[a] if n and n.startswith(ini)})   # nomes de 1050 que começam assim
def novo(nome,ano,*p):
    """a forma do OHM já repartida ou, se o país não a tem, a forma inteira"""
    try: return ohm(nome,ano,*p).buffer(.01)
    except AssertionError: return unary_union([r['g'] for r in OH.values() if r['n']==nome and r['y0']<=ano<=r['y1']]).buffer(.01)
def em(cc,*q): return NE[cc].intersection(unary_union([bola(*p) for p in q]))
def um(ini,*alt):
    """o primeiro nome de 1050 que começa assim"""
    for q in (ini,)+alt:
        l=tem(q)
        if l: return l[0]
    print('NOME NÃO ACHADO',ini); return ini
HOO='Horda de Ouro'; BIZ='Império Bizantino'; NIC='Império de Niceia'; T_=lambda *p: sorted({n for q in p for n in tem(q)})   # todos os nomes de 1050 que começam assim
def rt(t,p,novo_):
    """troca o nome de tudo o que em 1050 começa por p"""
    for n in T_(*([p] if isinstance(p,str) else p)): ren(t,n,novo_)
def seq(p,*l):
    """uma lista de (anos, nome) para tudo o que em 1050 começa por p"""
    for t,n in l: rt(t,p,n)
IMG='Império Mongol'; CHA='Canato de Chagatai'; MAM='Sultanato Mameluco'; CUM='Cumânia (confederação cumana)'; ALM='Califado Almóada'
SIB='Povos da Sibéria (evenques, iacutos, samoiedos e outros)'; TRB='Tribos da Mongólia (mongóis, queraítas, naimanes, merquites e tártaros)'; QKH='Kara Khitai (Liao Ocidental)'; KUH='Kara Khitai (Kuchlug)'
CX=lambda t,p,g,nv,*de: corta(t,p,g,nv,list(de) or None)
SNG=um('Dinastia Song'); XIA=um('Xia Ocidental'); ch=lambda *n: adm('CHN',*n)
XIA=um('Xia Ocidental'); TSK=um('Tsongkha'); MS_='Império Seljúcida (Tughril Beg)'; LIA=um('Dinastia Liao')
# --- China: os tangutes de Dingnan só tomam Ganzhou em 1028, Liangzhou em 1032 e Guazhou e Shazhou em 1036, e só se dizem império em 1038; Lanzhou tibetana até 1036; a revolta de Da Yanlin em Liaoyang, de agosto de 1029 a agosto de 1030
GU=box(92,38.5,97.3,42.8).intersection(ch('Gansu')); GZ=box(97.3,37.8,101.6,43).intersection(ch('Gansu','Inner Mongol')); LZ=unary_union([bola(102.64,37.93,.95),bola(103.2,37.2,.6)]).intersection(ch('Gansu'))
corta(T,'CHN',GU.union(LZ),XIA,[IMG,'Kokonor (mongóis)','Kokonor (tibetanos e mongóis locais)'])   # sobra do mapa mais novo: Dunhuang e Liangzhou são do Xia
corta('1025-1035','CHN',GU,'Circuito de Guiyi (Dunhuang)',[XIA]); corta('1025-1027','CHN',GZ,'Reino Uigur de Ganzhou',[XIA]); corta('1025-1031','CHN',LZ,'Liangzhou (tibetanos)',[XIA]); corta('1025-1035','CHN',bola(103.83,36.06,.5).intersection(ch('Gansu')),TSK,[XIA,SNG])
corta('1025-1037',quem(XIA),None,'Tangutes de Dingnan (Li Deming e Li Yuanhao)',[XIA]); corta('1029','CHN',unary_union([bola(123.2,41.3,1.0),bola(122.6,40.6,.6)]).intersection(ch('Liaoning')),'Xingliao (revolta de Da Yanlin)',[LIA])
# --- França e o reino da Borgonha: Rodolfo III até setembro de 1032; a herança disputada por Conrado II e Odo II de Blois até 1034
seq('Ducado da Bretanha',('1025-1039','Ducado da Bretanha (Alano III)')); seq('Condado de Toulouse',('1025-1036','Condado de Toulouse (Guilherme III)'))
seq('Condado da Provença',('1025-1049','Condado da Provença (Fulco Bertrando)')); seq('Franco-Condado',('1025','Franco-Condado (Otão Guilherme)')); seq('Condado de Flandres',('1025-1034','Condado de Flandres (Balduíno IV)'))
ARL=cl('Kingdom of Arles',1030).buffer(.05); BGR='Reino da Borgonha (Rodolfo III)'; PB_=' '.join(p for p in 'FRA CHE ITA MCO'.split() if p in quem(REI).split())
corta('1025-1031',PB_,ARL,BGR,[REI]); corta('1032-1033',PB_,ARL,'Reino da Borgonha (disputado por Conrado II e Odo de Blois)',[REI])
# --- Império: a Baviera de Henrique V até fevereiro de 1026, do futuro imperador Henrique III de 1027 a 1042, de Henrique VII de Luxemburgo até outubro de 1047 e outra vez do imperador até fevereiro de 1049
seq('Ducado da Baviera',('1025','Ducado da Baviera (Henrique V)'),('1026','Ducado da Baviera (rei Conrado II)'),('1027-1041','Ducado da Baviera (Henrique VI, futuro imperador)'),('1042-1046','Ducado da Baviera (Henrique VII de Luxemburgo)'),('1047-1048','Ducado da Baviera (imperador Henrique III)'))
seq('Marca da Estíria',('1025-1034','Marca da Estíria (Adalbero de Eppenstein)')); seq('Marca de Meissen',('1025-1037','Marca de Meissen (Hermano I)'),('1038-1045','Marca de Meissen (Ecardo II)'))
seq('Condado de Luxemburgo',('1025','Condado de Luxemburgo (Henrique I)'),('1026-1046','Condado de Luxemburgo (Henrique II)')); seq('Obotritas',('1025-1027','Obotritas (Udo)'),('1028-1042','Obotritas (Ratibor)'))
# --- Polônia: Miecislau II rei até 1031; Bezprym; a partilha de 1032; a crise de 1034-1039. As Lusácias polonesas de 1018 a 1031, as cidades de Cherven também; a Silésia com a Boêmia de c. 1038 a 1050
PLC=T_('Polônia'); P1='Reino da Polônia (Miecislau II)'; YAR='Rus de Kiev (Yaroslav, o Sábio)'; BOE=um('Ducado da Boêmia')
LUS=Polygon([(13.6,51.0),(14.0,50.95),(14.6,50.85),(15.1,50.95),(15.2,52.1),(14.4,52.15),(13.5,51.95),(13.35,51.5),(13.9,51.25)])
corta('1025-1030','DEU',LUS,P1,None); corta('1025-1030','UKR',unary_union([bola(24.0,50.45,.5),bola(23.9,51.0,.35)]),P1,[YAR]); corta('1025-1030','POL',box(22.3,49.3,24.3,51.5),P1,[YAR])
corta('1038-1049','POL',adm('POL','Lower Silesian','Opole','Silesian').buffer(.002),BOE,PLC)
for t_,n_ in (('1025-1030',P1),('1031','Polônia (Bezprym)'),('1032','Polônia (dividida entre Miecislau II, Otão e Dietrich)'),('1033','Polônia (Miecislau II)'),('1034-1038','Polônia (crise dinástica e revolta pagã)')): corta(t_,quem(PLC[0]),None,n_,PLC)
# --- Itália: a Toscana de Rainério até 1027; a Apúlia bizantina até os normandos tomarem Melfi (1041) e escolherem Guilherme Braço de Ferro conde (setembro de 1042); Cápua de Pandolfo V até 1026, de Pandolfo IV até 1038, de Guaimar IV até 1047; Amalfi de Guaimar desde abril de 1039
it=lambda *n: adm('ITA',*n); APU=um('Condado da Apúlia'); TOC=T_('Toscana e Canossa'); CAP=T_('Principado de Cápua'); SAL=T_('Principado de Salerno')
TOS=Polygon([(9.5,44.45),(10.1,44.4),(10.6,44.13),(11.1,44.1),(11.5,44.15),(11.8,43.95),(12.45,43.75),(12.45,42.2),(9.5,42.2)])
corta('1025-1026','ITA',TOS,'Marca da Toscana (Rainério)',TOC); corta('1025-1026','ITA',None,'Terras dos Canossa (Bonifácio III)',TOC)
corta('1041','ITA',it('Foggia','Potenza').union(box(15.7,40.95,16.5,41.45)),'Normandos de Melfi',[APU]); corta('1025-1041','ITA',None,BIZ,[APU]); corta('1042-1045','ITA',None,'Condado da Apúlia (Guilherme Braço de Ferro)',[APU])
corta('1025-1038','ITA',bola(14.6,40.63,.09).intersection(NE['ITA']),'Ducado de Amalfi',SAL); corta('1025-1026','ITA',None,'Principado de Salerno (Guaimar III)',SAL)
for t_,n_ in (('1025','Principado de Cápua (Pandolfo V)'),('1026-1037','Principado de Cápua (Pandolfo IV)'),('1038-1046','Principado de Cápua (Guaimar IV de Salerno)')): corta(t_,'ITA',None,n_,CAP)
# a Sicília dos cálbidas até 1044, com o desembarque de Jorge Maniaces: Messina em 1038, a costa leste até Siracusa em 1040, só Messina em 1041; depois os quatro caides
SIC=T_('Siracusa e Cat','Palermo (muç','Trapani e Mazara','Agrigento e Enna'); print('Sicília em 1050:',SIC)
corta('1038-1041','ITA',it('Messina'),BIZ,SIC); corta('1040','ITA',it('Catania','Siracusa'),BIZ,SIC); corta('1025-1043','ITA',None,'Emirado da Sicília (cálbidas)',SIC); corta('1044-1049','ITA',None,'Siracusa e Catânia (emires muçulmanos)',T_('Siracusa e Cat'))
# --- Ibéria: Sancho III até outubro de 1035, conde de fato de Castela desde maio de 1029 e em Leão em 1034; Fernando conde de Castela até Tamarón (setembro de 1037); Ramiro em Aragão e Gonzalo em Sobrarbe e Ribagorza até 1045
e_=lambda *n:adm('ESP',*n); p_=lambda *n:adm('PRT',*n); LEF=um('Leão e Castela'); NAG=um('Reino de Pamplona'); ARS=um('Reino de Aragão'); ZG_=um('Taifa de Saragoça'); TSM=um('Taifa de Sevilha'); TOL=um('Taifa de Toledo'); TBA=um('Taifa de Badajoz'); TGR=um('Taifa de Granada'); VA_=um('Taifa de Valência'); LER=um('Taifa de Lérida'); TAL=um('Taifa de Almería'); TMU=um('Taifa de Múrcia'); TMA=um('Taifa de Málaga'); ALG=um('Taifa de Algeciras'); SLV=um('Taifa de Silves'); SMA=um('Taifa de Santa Maria'); COR=um('Taifa de Córdova')
SA3='Reino de Pamplona (Sancho III, o Grande)'; BUR=e_('Burgos').intersection(box(-3.6,42.3,-2.4,43.3)).union(e_('Cantabria').intersection(box(-3.65,43,-3,43.6))); CST=e_('Burgos','Cantabria','Palencia','Soria','Segovia').union(BUR)
corta('1025-1028','ESP',CST,'Condado de Castela (García Sánchez)',[LEF]); corta('1025-1028','ESP',BUR,'Condado de Castela (García Sánchez)',[NAG]); corta('1029-1034','ESP',CST,'Castela (Fernando, sob Sancho III de Pamplona)',[LEF]); corta('1029-1034','ESP',BUR,'Castela (Fernando, sob Sancho III de Pamplona)',[NAG]); corta('1035-1036','ESP',CST,'Condado de Castela (Fernando)',[LEF])
corta('1025-1034','ESP',None,SA3,[NAG,ARS]); corta('1035-1042','ESP',e_('Huesca').intersection(box(-.12,42.2,.95,42.9)),'Sobrarbe e Ribagorza (Gonzalo)',[ARS])
corta('1034','ESP',e_('León','Zamora','Valladolid').buffer(.002),'Leão (tomada por Sancho III de Pamplona)',[LEF]); corta('1025-1027','ESP PRT',None,'Reino de Leão (Afonso V)',[LEF]); corta('1028-1036','ESP PRT',None,'Reino de Leão (Bermudo III)',[LEF])
# as taifas: o califado em Córdova até novembro de 1031; Almería de Khayran e Zuhayr, com Múrcia e Jaén, até 1038, de Valência até 1041; Saragoça dos tujíbidas até 1039; Lérida à parte desde 1046; Silves desde 1027, Santa Maria desde 1026, Mértola de 1033 a 1044
corta('1025-1030','ESP',None,'Califado de Córdoba',[COR]); corta('1025-1042','ESP',None,'Taifa de Toledo',[TOL])
for t_,n_ in (('1025-1027','Taifa de Almería (Khayran)'),('1028-1037','Taifa de Almería (Zuhayr)')): corta(t_,'ESP',e_('Jaén'),n_,[TGR]); corta(t_,'ESP',None,n_,[TAL,TMU])
corta('1038-1040','ESP',None,VA_,[TAL]); corta('1038-1049','ESP',None,VA_,[TMU]); corta('1025-1034',quem(ALG),None,TMA,[ALG]); corta('1025-1038','ESP',bola(-5.17,36.74,.28),TMA,T_('Taifa de Ronda'))
corta('1039-1045','ESP',None,ZG_,[LER]); corta('1025-1038','ESP',None,'Taifa de Saragoça (tujíbidas)',[ZG_,LER])
corta('1033-1043','PRT',bola(-7.66,37.64,.33),'Taifa de Mértola',[TSM,TBA]); corta('1025-1043','PRT',None,TBA,[TSM]); corta('1025-1026','PRT',None,TBA,[SLV]); corta('1025','PRT',None,TBA,[SMA]); corta('1025-1041','ESP PRT GIB',None,'Taifa de Sevilha (Abu al-Qasim ibn Abbad)',[TSM])
# --- Norte: Canuto na Inglaterra até novembro de 1035 e na Noruega de 1028 a 1035; Haroldo I até março de 1040, Hardacanuto até junho de 1042; Magno da Noruega na Dinamarca de 1042 a outubro de 1047
seq('Reino da Inglaterra',('1025-1034','Reino da Inglaterra (Canuto, o Grande)'),('1035-1039','Reino da Inglaterra (Haroldo I)'),('1040-1041','Reino da Inglaterra (Hardacanuto)'))
seq('Reino da Noruega',('1028-1034','Noruega (sob Canuto, o Grande)')); seq('Reino da Dinamarca',('1042-1046','Dinamarca (sob Magno da Noruega)'))
# --- Rus: Mstislav na margem esquerda do Dniepre, em Chernigov e em Tmutarakan até c. 1036
NCG=sorted({n for a in 'RUS UKR BLR'.split() for n,_,_ in divide(1100)[a] if n and ('Chernigov' in n or 'Murom' in n)}); MST='Principado de Chernigov (Mstislav)'
CG=unary_union([d3(n,1100,'RUS','UKR','BLR') for n in NCG]).union(Polygon([(30.6,50.45),(31.5,49.72),(33.4,49.0),(34.5,49.4),(35.6,50.5),(35.0,51.2),(33,51.2),(31,51.2)]))
corta('1025-1035','RUS UKR BLR',CG,MST,[YAR]); rt('1025-1035','Tmutarakan',MST)
rt(T,'Pechenegues, torques e cumanos','Pechenegues e torques (estepe)')
# --- Oriente: Alepo fatímida de 1038 a 1042; o Canato Caracânida unido até 1041; Java de Airlangga até a partilha (1042)
rt('1038-1041','Alepo','Alepo (fatímidas)'); rt('1025-1041','Canato Caracânida Oriental','Canato Caracânida')
rt('1025-1041',('Reino de Janggala','Reino de Kediri'),'Reino de Kahuripan (Airlangga)')
print('seljúcidas em 1050:',quem(MS_)); 'KWT' in quem(MS_).split() and corta('1025-1049','KWT',None,'Emirado Búyida do Iraque (Jalal al-Dawla)',[MS_])
exec(open('africa71.py').read())
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0] in '?*': print('SEM NOME',y,a,n)
