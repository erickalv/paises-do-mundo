# Correções dos nomes por peça, 1000-1024. A divisão parte da de 1025 já corrigida (bloco 1025-1049) e muda só o que era diferente.
# Datas em 31/dez; artigos citados em docs/decisoes/2026-12-24-bloco-1000-1024.md.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Brandemburgo-Prússia'
T='1000-1024'; COI='Índia (Companhia Inglesa das Índias Orientais)'; NADA=None   # NADA: fica o mapa do app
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
def quem(n,ano=1025): return ' '.join(a for a in divide(ano) if a!='Z' and any(x==n for x,_,_ in divide(ano)[a]))   # países em que o nome aparece
def pt(f,txt):
    '''"lon lat;lon lat" -> pontos da facção f'''
    return [(*map(float,q.split()),f) for q in txt.split(';')]
bola=lambda x,y,r:Point(x,y).buffer(r); REI='Sacro Império Romano'
def km(n,g): print(n,'km²',round(km2(g))); return g
d71(T,' '.join(a for a in divide(1025) if a!='Z'))
RFE='Reino da França'; ESPA='Espanha'; RDN='República das Duas Nações'; DSA='Ducado de Saboia'; VEN='República de Veneza'; CZA='Czarado da Rússia'; NLS='República das Sete Províncias Unidas'; PIN='Povos indígenas do interior da América do Norte'; SUE='Suécia'; DNO='Dinamarca-Noruega'
MOG='Império Mogol'; RAJ0='Reinos rajputes (vassalos do Império Mogol)'; RAJ='Reinos rajputes (tributários dos maratas)'; BG0='Nababado de Bengala'; PER='Pérsia'; PBE='Países Baixos Espanhóis'; SAX='Eleitorado da Saxônia'; PBH='Países Baixos dos Habsburgo'; SOVI='Antiga Confederação Suíça'; SOF='Saboia (ocupação francesa)'; EPA='Estados Papais'
GDL,POL_='Grão-Ducado da Lituânia','Reino da Polônia'; RJP='Reinos rajputes (Mewar, Marwar, Amber e outros)'; MOI='Império Suri'
def ren(t,de,novo,paises=None):
    """troca o nome em todos os países onde ele aparece em 1025"""
    p=' '.join(paises) if isinstance(paises,list) else paises or quem(de)
    if not p: print('SEM EFEITO',t,de,'(não existe em 1025)'); return
    corta(t,p,None,novo,[de])
GPM='Grão-Principado de Moscou'
def tem(ini,ano=1025): return sorted({n for a in divide(ano) if a!='Z' for n,_,_ in divide(ano)[a] if n and n.startswith(ini)})   # nomes de 1025 que começam assim
def novo(nome,ano,*p):
    """a forma do OHM já repartida ou, se o país não a tem, a forma inteira"""
    try: return ohm(nome,ano,*p).buffer(.01)
    except AssertionError: return unary_union([r['g'] for r in OH.values() if r['n']==nome and r['y0']<=ano<=r['y1']]).buffer(.01)
def em(cc,*q): return NE[cc].intersection(unary_union([bola(*p) for p in q]))
def um(ini,*alt):
    """o primeiro nome de 1025 que começa assim"""
    for q in (ini,)+alt:
        l=tem(q)
        if l: return l[0]
    print('NOME NÃO ACHADO',ini); return ini
HOO='Horda de Ouro'; BIZ='Império Bizantino'; NIC='Império de Niceia'; T_=lambda *p: sorted({n for q in p for n in tem(q)})   # todos os nomes de 1025 que começam assim
def rt(t,p,novo_):
    """troca o nome de tudo o que em 1025 começa por p"""
    for n in T_(*([p] if isinstance(p,str) else p)): ren(t,n,novo_)
def seq(p,*l):
    """uma lista de (anos, nome) para tudo o que em 1025 começa por p"""
    for t,n in l: rt(t,p,n)
IMG='Império Mongol'; CHA='Canato de Chagatai'; MAM='Sultanato Mameluco'; CUM='Cumânia (confederação cumana)'; ALM='Califado Almóada'
SIB='Povos da Sibéria (evenques, iacutos, samoiedos e outros)'; TRB='Tribos da Mongólia (mongóis, queraítas, naimanes, merquites e tártaros)'; QKH='Kara Khitai (Liao Ocidental)'; KUH='Kara Khitai (Kuchlug)'
CX=lambda t,p,g,nv,*de: corta(t,p,g,nv,list(de) or None)
SNG=um('Dinastia Song'); XIA=um('Xia Ocidental'); ch=lambda *n: adm('CHN',*n)
XIA=um('Xia Ocidental'); TSK=um('Tsongkha'); LIA=um('Dinastia Liao')
# --- China: Lingzhou da dinastia Song até março de 1002, o norte de Ningxia até 1001; o reino de Khotan até Yusuf Qadir Khan o tomar (c. 1006)
TGD=um('Tangutes de Dingnan'); TG_='Tangutes de Dingnan (Li Deming)'; NIX=box(105.2,37.3,107.4,39.5).intersection(ch('Ningxia'))
corta('1000','CHN',NIX,SNG,[TGD]); corta('1001','CHN',bola(106.3,38.05,.55),SNG,[TGD]); corta('1000-1003',quem(TGD),None,'Tangutes de Dingnan (Li Jiqian)',[TGD]); corta('1004-1024',quem(TGD),None,TG_,[TGD])
KHO=cl('Kingdom of Khotan',1003).buffer(.02); corta('1000-1005','CHN',KHO,'Reino de Khotan',T_('Canato Caracânida'))
# --- França e o reino da Borgonha
seq('Ducado da Bretanha',('1000-1007','Ducado da Bretanha (Godofredo I)')); seq('Condado da Provença',('1000-1018','Condado da Provença (Guilherme II)'))
# --- Império: a Baviera de Henrique IV, rei desde junho de 1002; Henrique V de Luxemburgo de 1004 a 1009 e outra vez desde 1017
seq('Ducado da Baviera',('1000-1001','Ducado da Baviera (Henrique IV, futuro imperador)'),('1002-1003','Ducado da Baviera (rei Henrique II)'),('1009-1016','Ducado da Baviera (rei Henrique II)'))
seq('Marca da Áustria',('1000-1017','Marca da Áustria (Henrique I)')); seq('Marca de Meissen',('1000-1001','Marca de Meissen (Ecardo I)'),('1002-1008','Marca de Meissen (Guncelino)')); seq('Obotritas',('1000-1017','Obotritas (Mstislav)'))
# --- Polônia de Boleslau I: a Lusácia de 1002 a 1004 e desde 1007, a Boêmia em 1003, a Morávia de 1003 a 1018, as cidades de Cherven desde 1018, a Pomerânia até 1005
P1=um('Reino da Polônia'); PLB='Polônia (Boleslau I, o Bravo)'; YAR=um('Rus de Kiev'); BOE=um('Ducado da Boêmia'); PMN=T_('Pomerânios')
corta('1000-1017','UKR',None,YAR,[P1]); corta('1000-1017','POL',box(22.3,49.3,24.3,51.5),YAR,[P1]); corta('1000-1001','DEU',None,REI,[P1]); corta('1004-1006','DEU',None,REI,[P1])
ren(T,P1,PLB); PMN and corta('1000-1004','POL',None,PLB,PMN)
MOR=adm('CZE','Jihomoravský','Olomoucký','Moravskoslezský','Zlínský').buffer(.002)
corta('1003-1018','CZE',MOR,PLB,[BOE]); corta('1003','CZE',None,'Boêmia (ocupada por Boleslau I da Polônia)',[BOE])
# --- Rus: Vladimir I até julho de 1015; Sviatopolk em Kiev no fim de 1015 e em 1018, com Yaroslav em Novgorod; Mstislav só em Tmutarakan até 1023
MST=um('Principado de Chernigov'); TMU_=[MST]; CAU=box(36,44,40,46.2)   # Taman e Kerch
corta('1000-1014','RUS UKR',CAU,'Rus de Kiev (Vladimir I)',TMU_); corta('1015-1023','RUS UKR',CAU,'Tmutarakan (Mstislav)',TMU_); corta('1000-1023','RUS UKR BLR',None,YAR,TMU_)
NOV=sorted({n for n,_,_ in divide(1150)['RUS'] if n and 'Novgorod' in n}); print('Novgorod em 1150:',NOV); NVG=unary_union([d3(n,1150,'RUS') for n in NOV]) if NOV else box(27.5,56.8,40,62)
RUZ='RUS UKR BLR POL EST LVA'; corta('1000-1014',RUZ,None,'Rus de Kiev (Vladimir I)',[YAR])
for t_ in ('1015','1018'): corta(t_,'RUS',NVG,'Novgorod (Yaroslav)',[YAR]); corta(t_,RUZ,None,'Rus de Kiev (Sviatopolk I)',[YAR])
# --- Itália: Arduíno rei no norte entre a morte de Otão III e a campanha de Henrique II (1004); a Toscana de Hugo até dezembro de 1001, de Bonifácio até c. 1011; as revoltas de Melo na Apúlia
it=lambda *n: adm('ITA',*n); TOC=T_('Marca da Toscana'); CAN=T_('Terras dos Canossa'); CAP=T_('Principado de Cápua')
corta('1000','ITA',None,'Marca da Toscana (Hugo)',TOC); corta('1001-1011','ITA',None,'Marca da Toscana (Bonifácio)',TOC); corta('1012-1013','ITA',None,'Marca da Toscana (sem marquês conhecido)',TOC); corta('1000-1011','ITA',None,'Terras dos Canossa (Tedaldo)',CAN)
corta('1002-1003','ITA',it('Turin','Cuneo','Asti','Alessandria','Vercelli','Biella','Novara','Verbano-Cusio-Ossola','Varese','Como','Lecco','Sondrio','Milano','Monza e Brianza','Lodi','Pavia','Cremona','Bergamo','Brescia','Piacenza','Parma','Genova','Savona','Imperia'),'Reino da Itália (Arduíno de Ivrea)',[REI])
corta('1009','ITA',it('Bari','Barletta-Andria Trani'),'Bari (revolta de Melo)',[BIZ]); corta('1010','ITA',it('Bari','Barletta-Andria Trani').union(bola(15.27,41.36,.2)).union(bola(15.56,41.2,.2)).intersection(NE['ITA']),'Bari (revolta de Melo)',[BIZ]); corta('1017','ITA',it('Foggia').union(box(15.7,40.95,16.5,41.45)),'Apúlia (Melo e os normandos)',[BIZ])
for t_,n_ in (('1000-1006','Principado de Cápua (Landolfo VII)'),('1007-1015','Principado de Cápua (Pandolfo II)'),('1016-1021','Principado de Cápua (Pandolfo IV)')): corta(t_,'ITA',None,n_,CAP)
# --- Ibéria: o califado inteiro até a guerra civil (1009); cada taifa entra no ano em que passou a se governar
e_=lambda *n:adm('ESP',*n); CAL='Califado de Córdoba'; SA3=um('Reino de Pamplona'); GAS=um('Condado de Castela')
def taifa(ini,ano):
    """antes de `ano` a terra da taifa era do califado"""
    for n in T_(ini): corta(f'1000-{ano-1}',quem(n),None,CAL,[n])
corta('1010-1014','ESP',e_('Baleares'),CAL,T_('Taifa de Dénia'))
corta('1000-1014','ESP',box(-.12,42.2,.3,42.9).intersection(e_('Huesca')),CAL,[SA3]); corta('1000-1017','ESP',box(.3,42.15,.95,42.9).intersection(e_('Huesca')),'Condado de Ribagorza',[SA3])
corta('1000-1010','ESP',box(-3.6,41.35,-2.7,41.85),CAL,[GAS])
for n_,a_ in (('Taifa de Alpuente',1009),('Taifa de Dénia',1010),('Taifa de Valência',1010),('Taifa de Tortosa',1010),('Taifa de Morón',1010),('Taifa de Arcos',1011),('Taifa de Albarracín',1012),('Taifa de Almería',1012),('Taifa de Múrcia',1012),('Taifa de Huelva',1012),('Taifa de Saltés',1012),('Taifa de Badajoz',1013),('Taifa de Granada',1013),('Taifa de Carmona',1013),('Taifa de Saragoça',1013),('Taifa de Toledo',1018),('Taifa de Sevilha',1023),('Taifa de Niebla',1023),('Taifa de Málaga',1023),('Taifa de Ronda',1025),('Taifa de Lérida',1025)): taifa(n_,a_)
corta('1000-1016','ESP',None,'Condado de Castela (Sancho García)',[GAS]); corta('1000-1003','ESP',None,'Reino de Pamplona (García Sánchez II)',[SA3])
# --- Norte: Etelredo II na Inglaterra, com Sueno Barba-Bifurcada rei no fim de 1013; Canuto desde novembro de 1016; a Noruega dos jarls de Lade, sob a Dinamarca, de Svolder (1000) até Olavo II (1016); Strathclyde à parte até c. 1018
seq('Reino da Inglaterra',('1000-1012','Reino da Inglaterra (Etelredo II)'),('1013','Reino da Inglaterra (Sueno Barba-Bifurcada)'),('1014-1015','Reino da Inglaterra (Etelredo II)'))
seq('Reino da Noruega',('1000-1015','Noruega (jarls de Lade, sob a Dinamarca)'))
ESC=um('Reino da Escócia'); STR=cl('Strathclyde',1010).buffer(.03).intersection(box(-5.6,54.6,-3,56.4)); corta('1000-1017','GBR',STR,'Reino de Strathclyde (Alt Clud)',[ESC])
TWD=Polygon([(-1.7,55.85),(-2.3,55.93),(-2.75,55.8),(-3.1,55.6),(-3.05,55.2),(-2.6,55.2),(-1.7,55.5)])   # entre o Tweed e as colinas de Lammermuir: inglesa até a batalha de Carham (1018)
for t_,n_ in (('1000-1012','Reino da Inglaterra (Etelredo II)'),('1013','Reino da Inglaterra (Sueno Barba-Bifurcada)'),('1014-1015','Reino da Inglaterra (Etelredo II)'),('1016-1017','Reino da Inglaterra (Canuto, o Grande)')): corta(t_,'GBR',TWD,n_,[ESC])
# --- Oriente: Alepo de Lu'lu' e do filho até 1016, fatímida até janeiro de 1025; a Geórgia unida em 1008, com a Caquétia de 1010 a 1013
ALP=T_('Alepo'); GEO=um('Reino da Geórgia'); CQT=um('Reino da Caquétia')
for t_,n_ in (('1000-1007',"Alepo (Lu'lu', sucessor dos hamdânidas)"),('1008-1015',"Alepo (Mansur ibn Lu'lu')"),('1016-1024','Alepo (fatímidas)')): [corta(t_,quem(n),None,n_,[n]) for n in ALP]
ren('1010-1013',CQT,GEO); ren('1000-1007',GEO,'Reino da Abecásia (Bagrat III) e Ibéria (Gurgen)')
# --- Java: Medang até o ataque de 1016, senhores locais até Airlangga (1019)
KAH=um('Reino de Kahuripan','Java (Reino de Kahuripan'); ren('1000-1015',KAH,'Java (Reino de Medang)'); ren('1016-1018',KAH,'Java (reinos locais)')
# --- Đại Việt dos Lê anteriores até novembro de 1009; o Kuwait com os búyidas do Iraque
rt('1000-1008','Đại Việt','Đại Việt (dinastia Lê anterior)')
BUJ=T_('Emirado Búyida do Iraque')
for t_,n_ in (('1000-1011','Emirado Búyida (Baha al-Dawla)'),('1012-1020','Emirado Búyida (Sultan al-Dawla)'),('1021-1024','Emirado Búyida do Iraque (Musharrif al-Dawla)')): [corta(t_,quem(n),None,n_,[n]) for n in BUJ]
exec(open('africa72.py').read())
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0] in '?*': print('SEM NOME',y,a,n)
