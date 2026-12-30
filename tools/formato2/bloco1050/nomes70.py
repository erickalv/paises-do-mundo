# Correções dos nomes por peça, 1050-1074. A divisão parte da de 1075 já corrigida (bloco 1075-1099) e muda só o que era diferente.
# Datas em 31/dez; artigos citados em docs/decisoes/2026-12-24-bloco-1050-1074.md.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Brandemburgo-Prússia'
T='1050-1074'; COI='Índia (Companhia Inglesa das Índias Orientais)'; NADA=None   # NADA: fica o mapa do app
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
def quem(n,ano=1075): return ' '.join(a for a in divide(ano) if a!='Z' and any(x==n for x,_,_ in divide(ano)[a]))   # países em que o nome aparece
def pt(f,txt):
    '''"lon lat;lon lat" -> pontos da facção f'''
    return [(*map(float,q.split()),f) for q in txt.split(';')]
bola=lambda x,y,r:Point(x,y).buffer(r); REI='Sacro Império Romano'
def km(n,g): print(n,'km²',round(km2(g))); return g
d69(T,' '.join(a for a in divide(1075) if a!='Z'))
RFE='Reino da França'; ESPA='Espanha'; RDN='República das Duas Nações'; DSA='Ducado de Saboia'; VEN='República de Veneza'; CZA='Czarado da Rússia'; NLS='República das Sete Províncias Unidas'; PIN='Povos indígenas do interior da América do Norte'; SUE='Suécia'; DNO='Dinamarca-Noruega'
MOG='Império Mogol'; RAJ0='Reinos rajputes (vassalos do Império Mogol)'; RAJ='Reinos rajputes (tributários dos maratas)'; BG0='Nababado de Bengala'; PER='Pérsia'; PBE='Países Baixos Espanhóis'; SAX='Eleitorado da Saxônia'; PBH='Países Baixos dos Habsburgo'; SOVI='Antiga Confederação Suíça'; SOF='Saboia (ocupação francesa)'; EPA='Estados Papais'
GDL,POL_='Grão-Ducado da Lituânia','Reino da Polônia'; RJP='Reinos rajputes (Mewar, Marwar, Amber e outros)'; MOI='Império Suri'
def ren(t,de,novo,paises=None):
    """troca o nome em todos os países onde ele aparece em 1075"""
    p=' '.join(paises) if isinstance(paises,list) else paises or quem(de)
    if not p: print('SEM EFEITO',t,de,'(não existe em 1075)'); return
    corta(t,p,None,novo,[de])
GPM='Grão-Principado de Moscou'
def tem(ini,ano=1075): return sorted({n for a in divide(ano) if a!='Z' for n,_,_ in divide(ano)[a] if n and n.startswith(ini)})   # nomes de 1075 que começam assim
def novo(nome,ano,*p):
    """a forma do OHM já repartida ou, se o país não a tem, a forma inteira"""
    try: return ohm(nome,ano,*p).buffer(.01)
    except AssertionError: return unary_union([r['g'] for r in OH.values() if r['n']==nome and r['y0']<=ano<=r['y1']]).buffer(.01)
def em(cc,*q): return NE[cc].intersection(unary_union([bola(*p) for p in q]))
def um(ini,*alt):
    """o primeiro nome de 1075 que começa assim"""
    for q in (ini,)+alt:
        l=tem(q)
        if l: return l[0]
    print('NOME NÃO ACHADO',ini); return ini
HOO='Horda de Ouro'; BIZ='Império Bizantino'; NIC='Império de Niceia'; T_=lambda *p: sorted({n for q in p for n in tem(q)})   # todos os nomes de 1075 que começam assim
def rt(t,p,novo_):
    """troca o nome de tudo o que em 1075 começa por p"""
    for n in T_(*([p] if isinstance(p,str) else p)): ren(t,n,novo_)
def seq(p,*l):
    """uma lista de (anos, nome) para tudo o que em 1075 começa por p"""
    for t,n in l: rt(t,p,n)
IMG='Império Mongol'; CHA='Canato de Chagatai'; MAM='Sultanato Mameluco'; CUM='Cumânia (confederação cumana)'; ALM='Califado Almóada'
SIB='Povos da Sibéria (evenques, iacutos, samoiedos e outros)'; TRB='Tribos da Mongólia (mongóis, queraítas, naimanes, merquites e tártaros)'; QKH='Kara Khitai (Liao Ocidental)'; KUH='Kara Khitai (Kuchlug)'
CX=lambda t,p,g,nv,*de: corta(t,p,g,nv,list(de) or None)
SNG=um('Dinastia Song'); XIA=um('Xia Ocidental'); ch=lambda *n: adm('CHN',*n)
XIA=um('Xia Ocidental'); TSK=um('Tsongkha'); MS_='Império Seljúcida (Malik Shah I)'
# --- China: o alto Tao e o Daxia (Xizhou e Hezhou) dos tibetanos de Tsongkha até as campanhas de Wang Shao (Xizhou em 1072, Hezhou em 1073-1074); o Reino do Grande Sul de Nong Zhigao em Yongzhou, no fim de 1052; Lanzhou da Xia (como em 1075)
XZ=bola(103.86,35.38,.45).intersection(ch('Gansu')); HZ=unary_union([bola(103.2,35.6,.4),bola(104.03,34.43,.4),bola(103.4,34.7,.45)]).intersection(ch('Gansu'))
corta('1050-1071','CHN',XZ,TSK,[SNG]); corta('1050-1072','CHN',HZ,TSK,[SNG]); corta('1052','CHN',bola(108.3,22.75,1.2).intersection(ch('Guangxi')),'Reino do Grande Sul (Nong Zhigao)',[SNG])
# --- França: Conan II na Bretanha até dezembro de 1066; Fulco Bertrando na Provença até abril de 1051 e Godofredo I até 1061-1062; Reinaldo I na Borgonha até setembro de 1057; Pons em Toulouse até c. 1060; Balduíno V em Flandres até setembro de 1067
seq('Ducado da Bretanha',('1050-1065','Ducado da Bretanha (Conan II)')); seq('Condado da Provença',('1050','Condado da Provença (Fulco Bertrando)'),('1051-1061','Condado da Provença (Godofredo I)'))
seq('Franco-Condado',('1050-1056','Franco-Condado (Reinaldo I)')); seq('Condado de Toulouse',('1050-1059','Condado de Toulouse (Pons)'))
seq('Condado de Flandres',('1050-1066','Condado de Flandres (Balduíno V)'),('1067-1069','Condado de Flandres (Balduíno VI)'),('1070','Condado de Flandres (Arnulfo III)'))
# --- Império: a Baviera de Conrado I até a Páscoa de 1053, de Conrado II em 1054-1055, do rei Henrique IV (e da imperatriz Inês) até 1061, de Oto de Nordheim até agosto de 1070, de Welf I desde dezembro de 1070
seq('Ducado da Baviera',('1050-1052','Ducado da Baviera (Conrado I)'),('1053','Ducado da Baviera (rei Henrique IV)'),('1054','Ducado da Baviera (Conrado II)'),('1055-1060','Ducado da Baviera (rei Henrique IV)'),('1061-1069','Ducado da Baviera (Oto de Nordheim)'))
seq('Marca da Áustria',('1050-1054','Marca da Áustria (Adalberto)'),('1055-1074','Marca da Áustria (Ernesto)')); seq('Marca da Estíria',('1050-1055','Marca da Estíria (Arnoldo II de Lambach)'),('1056-1074','Marca da Estíria (Otacar I)'))
seq('Marca de Meissen',('1050-1061','Marca de Meissen (Guilherme de Weimar)'),('1062-1066','Marca de Meissen (Oto I)'),('1067','Marca de Meissen (Egberto I)')); seq('Condado de Luxemburgo',('1050-1058','Condado de Luxemburgo (Giselberto)'))
rt('1050-1065','Obotritas','Obotritas (Gottschalk)')
corta('1050-1057','POL',None,'Polônia (Casimiro I, o Restaurador)',T_('Polônia'))
# --- Itália: os normandos da Apúlia (Drogo até agosto de 1051, Hunifredo até agosto de 1057, Roberto Guiscardo, duque desde 1059); bizantinas ainda: Bari e Brindisi até abril de 1071, Otranto até 1068, Taranto até 1063, a Calábria até a queda de Régio (1060); Cápua lombarda até 1058; Amalfi de Guaimar de Salerno até 1052 e própria até novembro de 1073
it=lambda *n: adm('ITA',*n); GUI_=um('Ducado da Apúlia'); SI_=um('Condado da Sicília'); TT_=um('Trapani'); SEI=um('Emirado de Siracusa','Siracusa'); HAM=um('Agrigento e Enna')
COB=it('Bari').intersection(box(16.55,40.75,17.45,41.3)); corta('1050-1070','ITA',COB.union(it('Brindisi')),BIZ,[GUI_]); corta('1050-1067','ITA',it('Lecce'),BIZ,[GUI_]); corta('1050-1062','ITA',it('Taranto'),BIZ,[GUI_])
corta('1050-1059','ITA',it('Reggio Calabria','Vibo Valentia','Catanzaro','Crotene'),BIZ,[GUI_,SI_]); corta('1060','ITA',it('Reggio Calabria','Vibo Valentia','Catanzaro','Crotene','Cosenza'),GUI_,[SI_]); corta('1050-1055','ITA',it('Cosenza'),BIZ,[GUI_,SI_]); corta('1056-1059','ITA',it('Cosenza'),GUI_,[SI_])
for t_,n_ in (('1050','Condado da Apúlia (Drogo)'),('1051-1056','Condado da Apúlia (Hunifredo)'),('1057-1058','Condado da Apúlia (Roberto Guiscardo)')): corta(t_,'ITA',None,n_,[GUI_])
corta('1052-1072','ITA',bola(14.6,40.63,.09).intersection(NE['ITA']),'Ducado de Amalfi',None); corta('1050-1051','ITA',bola(14.6,40.63,.09).intersection(NE['ITA']),'Principado de Salerno (Guaimar IV)',None)
corta('1050-1057','ITA',None,'Principado de Cápua (lombardo)',T_('Principado de Cápua')); corta('1050-1051','ITA',None,'Principado de Salerno (Guaimar IV)',T_('Principado de Salerno'))
for t_,n_ in (('1050-1051','Bonifácio III'),('1052-1053','Beatriz'),('1054-1068','Beatriz e Godofredo, o Barbudo')): corta(t_,'ITA',None,'Toscana e Canossa ('+n_+')',T_('Toscana e Canossa'))
# a Sicília dos emires: Palermo até janeiro de 1072, Ibn Mankut no oeste, Ibn al-Hawwas no centro, Ibn al-Thumna em Siracusa e Catânia; os normandos em Messina desde maio de 1061 e em Catânia desde 1071
ITH='Siracusa e Catânia (Ibn al-Thumna)'; SCE='Siracusa e Catânia (emires muçulmanos)'
corta('1050-1071','ITA',it('Palermo'),'Palermo (muçulmana)',[SI_]); corta('1050-1071','ITA',it('Trapani'),'Trapani e Mazara (Ibn Mankut)',[SI_,TT_]); corta('1050-1060','ITA',it('Messina'),ITH,[SI_,SEI])
corta('1050-1061','ITA',it('Catania'),ITH,[SI_,SEI]); corta('1062-1070','ITA',it('Catania'),SCE,[SI_,SEI]); corta('1050-1061','ITA',None,ITH,[SEI]); corta('1062-1070','ITA',None,SCE,[SEI]); corta('1050-1064','ITA',None,'Agrigento e Enna (Ibn al-Hawwas)',[HAM]); corta('1065-1074','ITA',None,'Agrigento e Enna (emires muçulmanos)',[HAM])
corta('1061-1070','ITA',None,'Normandos na Sicília (Rogério de Altavila)',[SI_])
# --- Ibéria: Fernando I até dezembro de 1065; Castela de Sancho II, Leão de Afonso VI e Galiza de Garcia II até outubro de 1072; Navarra de Garcia até setembro de 1054, com a Bureba; Aragão de Ramiro até maio de 1063
e_=lambda *n:adm('ESP',*n); LC6=um('Leão e Castela'); NAV=um('Reino de Pamplona'); ARS=um('Reino de Aragão'); ZG_=um('Taifa de Saragoça'); TSE=um('Taifa de Sevilha'); TOL=um('Taifa de Toledo'); TBA=um('Taifa de Badajoz'); TGR=um('Taifa de Granada'); VA_=um('Taifa de Valência','Valência')
NAG='Reino de Pamplona (García Sánchez III)'; LEF='Leão e Castela (Fernando I)'; LEA='Reino de Leão (Afonso VI)'; CAS='Reino de Castela (Sancho II)'; GAL='Reino da Galiza (Garcia II)'
CST=e_('Burgos','Cantabria','Palencia','Soria','Segovia')
corta('1050-1053','ESP',e_('Burgos').intersection(box(-3.6,42.3,-2.4,43.3)).union(e_('Cantabria').intersection(box(-3.65,43,-3,43.6))),NAG,[LC6]); corta('1050-1053','ESP',None,NAG,[NAV]); corta('1050-1062','ESP',None,'Reino de Aragão (Ramiro I)',[ARS])
corta('1050-1064','ESP PRT',None,LEF,[LC6]); corta('1065-1071','ESP',CST,CAS,[LC6]); corta('1065-1070','ESP',e_('La Coruña','Lugo','Orense','Pontevedra'),GAL,[LC6]); corta('1065-1070','PRT',None,GAL,[LC6]); corta('1065-1071','ESP PRT',None,LEA,[LC6])
TLM='Taifa de Toledo (al-Mamun)'; TSM="Taifa de Sevilha (al-Mu'tadid)"
corta('1050-1059','ESP',bola(.52,40.85,.42).intersection(e_('Tarragona','Castellón','Teruel')),'Taifa de Tortosa',[ZG_,VA_]+T_('Taifa de Denia','Taifa de Lérida')); corta('1060-1074','ESP',bola(.52,40.85,.42).intersection(e_('Tarragona','Castellón','Teruel')),ZG_,T_('Taifa de Lérida'))
corta('1065-1074','ESP',None,'Valência (sob a taifa de Toledo)',[VA_]); corta(T,'ESP',e_('Córdoba'),'Taifa de Córdova (Banu Jahwar)',[TOL,TSE]); corta(T,'ESP',None,TLM,[TOL])
corta('1070-1074','ESP',None,TSE,['Taifa de Córdova (Banu Jahwar)']); corta('1050-1073','ESP',e_('Jaén'),TGR,[TSE])
corta('1050-1056','ESP',e_('Málaga').difference(bola(-5.17,36.74,.28)),'Taifa de Málaga (hamúdidas)',[TGR]); corta('1050-1054','ESP',bola(-5.45,36.15,.33),'Taifa de Algeciras (hamúdidas)',[TSE])
for t_,p,n in (('1050-1066',(-5.55,37.5,.3),'Carmona'),('1050-1065',(-5.45,37.1,.24),'Morón'),('1050-1067',(-5.85,36.73,.27),'Arcos'),('1050-1064',(-5.17,36.74,.28),'Ronda'),('1050-1053',(-6.65,37.5,.33),'Niebla'),('1050-1051',(-7.0,37.3,.24),'Huelva e Saltes')): corta(t_,'ESP',bola(*p),'Taifa de '+n,[TSE,TGR])
corta('1050-1068','ESP PRT',None,TSM,[TSE])
if 'GIB' in quem(TSE).split(): corta('1050-1054','GIB',None,'Taifa de Algeciras (hamúdidas)',[TSE]); corta('1055-1068','GIB',None,TSM,[TSE])
p_=lambda *n:adm('PRT',*n); NRT=[LEF,LEA,GAL]
corta('1050-1063','PRT',p_('Coimbra','Leiria').union(p_('Aveiro').intersection(box(-9,40,-8,40.85))),TBA,NRT); corta('1050-1057','PRT',p_('Viseu').union(p_('Guarda').intersection(box(-8,40,-7.2,40.9))),TBA,NRT); corta('1050-1063','PRT',p_('Guarda'),TBA,NRT)
corta('1050-1062','PRT',p_('Faro').intersection(box(-9.1,36.9,-8.1,37.5)),'Taifa de Silves (Banu Muzayn)',[TSM,TSE]); corta('1050','PRT',p_('Faro').intersection(box(-8.1,36.9,-7.3,37.5)),'Taifa de Santa Maria do Algarve',[TSM,TSE])
# --- Ilhas Britânicas: Eduardo, o Confessor, até janeiro de 1066
ING=um('Reino da Inglaterra'); ren('1050-1065',ING,'Reino da Inglaterra (Eduardo, o Confessor)')
# --- Rus: toda de Yaroslav até fevereiro de 1054 (menos Polotsk); depois Kiev e Novgorod de Iziaslav, Chernigov, Murom e Riazã de Sviatoslav, Pereiaslavl e Rostov de Vsevolod; Vseslav em Kiev de setembro de 1068 a abril de 1069
VSE=um('Terras de Vsevolod'); KVS=um('Rus de Kiev'); YAR='Rus de Kiev (Yaroslav, o Sábio)'; IZI='Rus de Kiev (Iziaslav I)'; SVC='Terras de Sviatoslav (Chernigov, Murom e Riazã)'
NCG=sorted({n for a in 'RUS UKR BLR'.split() for n,_,_ in divide(1100)[a] if n and ('Chernigov' in n or 'Murom' in n)}); print('Chernigov em 1100:',NCG)
CG=unary_union([d3(n,1100,'RUS','UKR','BLR') for n in NCG])
corta('1054-1072','RUS UKR BLR',CG,SVC,[KVS]); corta('1050-1053',quem(VSE),None,YAR,[VSE]); corta('1054-1072',quem(VSE),None,'Terras de Vsevolod (Pereiaslavl e Rostov)',[VSE])
corta('1050-1053',quem(KVS),None,YAR,[KVS]); corta('1054-1067 1069-1072',quem(KVS),None,IZI,[KVS]); corta('1068','RUS',NE['RUS'].intersection(box(27,57,45,67)),IZI,[KVS]); corta('1068',quem(KVS),None,'Rus de Kiev (Vseslav de Polotsk)',[KVS])
# --- Estepe: os cumanos chegam ao Dniepre em 1055 e atacam a Rus em 1061; antes, pechenegues e torques a oeste do Ural e quimaques, quipchaques e oguzes a leste
CUM=um('Cumânia'); LST='Quimaques, quipchaques e oguzes (estepe)'
corta('1050-1060',quem(CUM),box(51,35,100,62),LST,[CUM]); corta('1050-1060',quem(CUM),None,'Pechenegues, torques e cumanos (estepe)',[CUM])
# --- Oriente Seljúcida: Tughril até setembro de 1063, Alp Arslan até novembro de 1072
# Tbilisi: os emires jafáridas e depois os notáveis da cidade até Alp Arslan a tomar (1068); Harã e Raqqa dos numáiridas até os seljúcidas (c. 1081; aqui até 1070). Wikipedia: Emirate of Tbilisi, Numayrid dynasty
corta('1050-1067','GEO',None,'Emirado de Tbilisi',[MS_]); corta('1050-1070','SYR',None,'Harã e Raqqa (numáiridas)',[MS_])
corta('1050-1062',quem(MS_),None,'Império Seljúcida (Tughril Beg)',[MS_]); corta('1063-1071',quem(MS_),None,'Império Seljúcida (Alp Arslan)',[MS_])
# --- Levante: fatímida até Atsiz tomar Ramla (1071) e Jerusalém (1073); Trípoli dos Banu Ammar desde c. 1065-1070, Tiro dos Banu Abi Aqil desde 1070; Alepo fatímida em 1058-1059; Antioquia, Latakia e a margem do Eufrates bizantinas
FAT=um('Califado Fatímida'); ATS=um('Damasco e Palestina'); FIL=um('Terras de Filareto'); AMR=um('Trípoli (Banu Ammar'); TIR=um('Tiro (Banu','Tiro'); COS=unary_union([bola(35.0,32.7,.32),bola(35.05,33.0,.25)])
corta('1050-1070',quem(ATS),None,FAT,[ATS]); corta('1071-1073',quem(ATS),COS,FAT,[ATS]); corta('1071-1072',quem(ATS),bola(35.22,31.78,.12),FAT,[ATS])
corta('1050-1064',quem(AMR),None,FAT,[AMR]); corta('1050-1069',quem(TIR),None,FAT,[TIR]); corta('1050-1072',quem(FIL),None,BIZ,[FIL])
ALP=um('Alepo'); corta('1058-1059',quem(ALP),None,'Alepo (fatímidas)',[ALP])
# --- Iêmen, Canato Caracânida, Índia e Sudeste Asiático como em 1075, menos nas zonas
rt('1050-1066','Reino Sulayhida','Reino Sulayhida (Ali al-Sulayhi)')
exec(open('africa70.py').read())
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0] in '?*': print('SEM NOME',y,a,n)
