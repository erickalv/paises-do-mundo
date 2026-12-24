# Correções dos nomes por peça, 875-899. A divisão parte da de 900 já corrigida (bloco 900-924) e muda só o que era diferente.
# Datas em 31/dez; artigos citados em docs/decisoes/2026-12-24-bloco-875-899.md.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Brandemburgo-Prússia'
T='875-899'; COI='Índia (Companhia Inglesa das Índias Orientais)'; NADA=None   # NADA: fica o mapa do app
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
def quem(n,ano=900): return ' '.join(a for a in divide(ano) if a!='Z' and any(x==n for x,_,_ in divide(ano)[a]))   # países em que o nome aparece
def pt(f,txt):
    '''"lon lat;lon lat" -> pontos da facção f'''
    return [(*map(float,q.split()),f) for q in txt.split(';')]
bola=lambda x,y,r:Point(x,y).buffer(r); REI='Sacro Império Romano'
def km(n,g): print(n,'km²',round(km2(g))); return g
d62(T,' '.join(a for a in divide(900) if a!='Z'))
RFE='Reino da França'; ESPA='Espanha'; RDN='República das Duas Nações'; DSA='Ducado de Saboia'; VEN='República de Veneza'; CZA='Czarado da Rússia'; NLS='República das Sete Províncias Unidas'; PIN='Povos indígenas do interior da América do Norte'; SUE='Suécia'; DNO='Dinamarca-Noruega'
MOG='Império Mogol'; RAJ0='Reinos rajputes (vassalos do Império Mogol)'; RAJ='Reinos rajputes (tributários dos maratas)'; BG0='Nababado de Bengala'; PER='Pérsia'; PBE='Países Baixos Espanhóis'; SAX='Eleitorado da Saxônia'; PBH='Países Baixos dos Habsburgo'; SOVI='Antiga Confederação Suíça'; SOF='Saboia (ocupação francesa)'; EPA='Estados Papais'
GDL,POL_='Grão-Ducado da Lituânia','Reino da Polônia'; RJP='Reinos rajputes (Mewar, Marwar, Amber e outros)'; MOI='Império Suri'
def ren(t,de,novo,paises=None):
    """troca o nome em todos os países onde ele aparece em 900"""
    p=' '.join(paises) if isinstance(paises,list) else paises or quem(de)
    if not p: print('SEM EFEITO',t,de,'(não existe em 900)'); return
    corta(t,p,None,novo,[de])
GPM='Grão-Principado de Moscou'
def tem(ini,ano=900): return sorted({n for a in divide(ano) if a!='Z' for n,_,_ in divide(ano)[a] if n and n.startswith(ini)})   # nomes de 900 que começam assim
def novo(nome,ano,*p):
    """a forma do OHM já repartida ou, se o país não a tem, a forma inteira"""
    try: return ohm(nome,ano,*p).buffer(.01)
    except AssertionError: return unary_union([r['g'] for r in OH.values() if r['n']==nome and r['y0']<=ano<=r['y1']]).buffer(.01)
def em(cc,*q): return NE[cc].intersection(unary_union([bola(*p) for p in q]))
def um(ini,*alt):
    """o primeiro nome de 900 que começa assim"""
    for q in (ini,)+alt:
        l=tem(q)
        if l: return l[0]
    print('NOME NÃO ACHADO',ini); return ini
HOO='Horda de Ouro'; BIZ='Império Bizantino'; NIC='Império de Niceia'; T_=lambda *p: sorted({n for q in p for n in tem(q)})   # todos os nomes de 900 que começam assim
def rt(t,p,novo_):
    """troca o nome de tudo o que em 900 começa por p"""
    for n in T_(*([p] if isinstance(p,str) else p)): ren(t,n,novo_)
def seq(p,*l):
    """uma lista de (anos, nome) para tudo o que em 900 começa por p"""
    for t,n in l: rt(t,p,n)
IMG='Império Mongol'; CHA='Canato de Chagatai'; MAM='Sultanato Mameluco'; CUM='Cumânia (confederação cumana)'; ALM='Califado Almóada'
SIB='Povos da Sibéria (evenques, iacutos, samoiedos e outros)'; TRB='Tribos da Mongólia (mongóis, queraítas, naimanes, merquites e tártaros)'; QKH='Kara Khitai (Liao Ocidental)'; KUH='Kara Khitai (Kuchlug)'
CX=lambda t,p,g,nv,*de: corta(t,p,g,nv,list(de) or None)
SNG=um('Dinastia Song'); XIA=um('Xia Ocidental'); ch=lambda *n: adm('CHN',*n)
XIA=um('Xia Ocidental'); TSK=um('Tsongkha'); LIA=um('Dinastia Liao')
# --- China: a dinastia Tang inteira até Huang Chao tomar Chang'an (janeiro de 881); depois, os governadores militares, que vêm das zonas
TPO=um('Dinastia Tang (domínio','Tang Posterior','Liang Posterior'); ren('875-880',TPO,'Dinastia Tang'); ren('881-899',TPO,'Dinastia Tang (governadores militares rivais)')
rt('875-891','Baekje Posterior','Silla'); rt('892-899','Baekje Posterior','Gwangju e Jeonju (Gyeon Hwon)')
# --- Frância Ocidental: a Bretanha partilhada, a Provença de Bosão e a Borgonha de além do Jura antes dos seus reis
for n in T_('Bretanha'): ren('875-876',n,'Bretanha (Pascwetten e Gurvand)'); ren('877-887',n,'Bretanha (Judicael e Alano I)')
FO,FOR,GER='Frância Ocidental','Frância Oriental','Reino da Germânia'
for n in T_('Alta Borgonha','Franco-Condado'): ren('875-879',n,FO); ren('880-887',n,FOR); ren('888-899',n,'Alta Borgonha (Rodolfo I)')
for n in T_('Provença'): ren('875-878',n,FO); ren('879-886',n,'Provença (Bosão)'); ren('887-889',n,'Provença (Ermengarda, regente)')
# --- Lotaríngia: a oeste do Mosa é de Carlos, o Calvo, desde Meerssen (870) até Ribemont (fevereiro de 880); reino de Zwentibold de 895 a 900
MEER=Polygon([(2.5,52.0),(4.1,51.95),(5.0,51.82),(5.85,51.75),(6.1,51.35),(5.98,51.15),(5.7,50.85),(5.58,50.63),(5.2,50.52),(4.87,50.47),(4.9,50.25),(4.72,49.95),(4.95,49.7),(5.25,49.45),(5.6,49.2),(5.95,48.95),(6.2,48.75),(6.4,48.3),(6.3,47.9),(2.5,47.9)])
RENO=[(6.0,51.87),(6.25,51.83),(6.45,51.7),(6.6,51.55),(6.72,51.4),(6.72,51.27),(6.88,51.1),(6.97,50.95),(7.08,50.75),(7.2,50.65),(7.32,50.52),(7.5,50.42),(7.6,50.35),(7.63,50.22),(7.75,50.1),(7.9,49.97),(7.65,49.8),(7.3,49.68),(7.2,49.45),(7.3,49.2),(7.45,49.0),(5.0,49.0),(5.0,51.87)]
LOTG=unary_union([NE['NLD'],NE['BEL'],NE['LUX'],NE['FRA'],NE['DEU'].intersection(Polygon(RENO))])
ren('875-899',GER,FOR); LOTN=T_('Lotaríngia')
for n in LOTN: ren('875-894',n,FOR)
corta('875-879','NLD BEL LUX FRA',MEER,FO,[FOR]); corta('895-899','NLD BEL LUX FRA DEU',LOTG,'Lotaríngia (Zwentibold)',[FOR]+LOTN)
# --- Frância Oriental: a partilha entre os três filhos de Luís, o Germânico (agosto de 876), até a morte de Luís, o Jovem (janeiro de 882)
BA_=um('Baviera (marquês Luitpoldo)','Ducado da Baviera'); ARP=um('Principado da Hungria (Árpád)','Principado da Hungria'); AUSL='AUT DEU SVN ITA LIE CHE CZE'
ALA=unary_union([box(5.8,45.7,10.88,49.0),box(7.3,49.0,9.6,49.15)])
for n in T_('Baviera'): ren('876-879',n,'Baviera (Carlomano)'); ren('880-881',n,'Saxônia, Francônia e Baviera (Luís, o Jovem)'); ren('875',n,FOR); ren('882-899',n,FOR)
BAYE=unary_union([NE['AUT'],NE['SVN'],NE['DEU'].intersection(box(10.88,47.2,13.9,49.75))])
corta('876-881','DEU CHE LIE AUT FRA',ALA,'Alemânia (Carlos, o Gordo)',[FOR])
corta('876-879','DEU AUT SVN',BAYE,'Baviera (Carlomano)',[FOR]); corta('876-879','DEU NLD BEL LUX FRA CHE DNK',None,'Saxônia e Francônia (Luís, o Jovem)',[FOR]); corta('880-881','DEU NLD BEL LUX FRA CHE DNK AUT SVN',None,'Saxônia, Francônia e Baviera (Luís, o Jovem)',[FOR])
# --- Bacia dos Cárpatos: os magiares cruzam os Cárpatos em 895; antes, a planície do Tisza sem governo conhecido
TIS='Planície do Tisza (ávaros, eslavos e búlgaros)'; ren('875-894',ARP,TIS)
rt('890-894','Ducado da Boêmia','Boêmia (sob a Grande Morávia)')
# --- Itália: Carlos, o Calvo, coroado imperador em 25 de dezembro de 875; Carlomano, Carlos, o Gordo, Berengário I, Guido e Lamberto de Espoleto, com Berengário em Friuli
ITR=um('Reino da Itália'); VERO=adm('ITA','Verona','Vicenza','Padova','Treviso','Belluno','Trento','Udine','Pordenone','Gorizia')
for t_,n_ in (('875-876','Carlos, o Calvo'),('877-878','Carlomano'),('879-887','Carlos, o Gordo'),('888','Berengário I'),('889-893','Guido de Espoleto'),('894-897','Lamberto de Espoleto'),('898-899','Berengário I')): ren(t_,ITR,f'Reino da Itália ({n_})')
corta('889-897','ITA',VERO,'Friuli e Verona (Berengário I)',['Reino da Itália (Guido de Espoleto)','Reino da Itália (Lamberto de Espoleto)'])
rt('875-885','Marca da Toscana','Marca da Toscana (Adalberto I)')
CBN=um('Cápua e Benevento'); BENP=('Benevento','Avellino','Foggia','Potenza','Campobasso','Isernia')
for t_,n_ in (('875-877','Principado de Benevento (Adelchis)'),('878-880','Principado de Benevento (Guaifério)'),('881-883','Principado de Benevento (Radelchis II)'),('884-890','Principado de Benevento (Aiulfo II)'),('891-894',BIZ),('895-896','Principado de Benevento (Guido IV de Espoleto)'),('897-899','Principado de Benevento (Radelchis II)')): ren(t_,CBN,n_)
CAPU=unary_union([adm('ITA','Caserta'),box(13.85,40.95,14.45,41.45).intersection(NE['ITA'])]); BNN=['Principado de Benevento (%s)'%q for q in ('Adelchis','Guaifério','Radelchis II','Aiulfo II','Guido IV de Espoleto')]
for t_,n_ in (('875-878','Landulfo II, o bispo'),('879-881','Pandenulfo'),('882-884','Landão III'),('885-886','Landenulfo'),('887-899','Atenulfo I')): corta(t_,'ITA',CAPU,f'Condado de Cápua ({n_})',BNN+[BIZ])
rt('875-879','Principado de Salerno','Principado de Salerno (Guaifério)'); rt('880-899','Principado de Salerno','Principado de Salerno (Guaimário I)')
# o Império Bizantino em Bari desde o Natal de 876, em Tarento desde 880 e no norte da Calábria e na Lucânia desde Nicéforo Focas (885-886); Siracusa até maio de 878, Catânia até 900
corta('875','ITA',adm('ITA','Bari','Barletta-Andria-Trani','Brindisi'),'Principado de Benevento (Adelchis)',[BIZ])
for t_,n_ in (('875-877','Adelchis'),('878-880','Guaifério'),('881-883','Radelchis II'),('884','Aiulfo II')): corta(t_,'ITA',adm('ITA','Foggia','Potenza','Matera'),f'Principado de Benevento ({n_})',[BIZ])
corta('875-879','ITA',adm('ITA','Taranto'),'Tarento (sarracenos)',None)
corta('875-885','ITA',unary_union([bola(16.08,39.13,.14),bola(15.9,38.68,.12),bola(16.95,39.15,.13)]),'Amantea, Tropea e Santa Severina (sarracenos)',None)
corta('875-877','ITA',bola(15.22,37.07,.25),BIZ,None); corta('875-899','ITA',bola(15.08,37.5,.14),BIZ,None); corta('875-899','ITA',bola(15.25,37.87,.16),BIZ,None)
GAE=next(n for n,g,_ in divide(917)['ITA'] if g.buffer(.02).contains(Point(13.72,41.27))); SAR=um('Sarracenos do Garigliano'); ren('875-881',SAR,GAE)
for n in T_('Fraxin'): ren('875-886',n,FO)
# --- Ibéria: o reino das Astúrias inteiro com Afonso III; Pamplona; o vale do Ebro dos Banu Qasi antes dos tujíbidas; Vifredo em Barcelona
PAM=um('Reino de Pamplona'); ren('875-881',PAM,'Reino de Pamplona (García Íñiguez)'); ren('882-899',PAM,'Reino de Pamplona (Fortún Garcés)')
for n in T_('Condado de Aragão'): ren('875-892',n,'Condado de Aragão (Aznar Galíndez II)'); ren('893-899',n,'Condado de Aragão (Galindo Aznárez II)')
COR=um('Emirado de Córdoba'); e_=lambda *n:adm('ESP',*n); QSI=um('Banu Qasi'); SAG=um('Saragoça (tujíbidas)'); HUE=um('Huesca (Banu al-Tawil)')
ren('875-883',SAG,QSI); ren('884-889',SAG,COR); ren('875-886',HUE,COR)
for n in T_('Badajoz'): ren('875-883',n,COR)
for n in T_('Bobastro'): ren('875-879 883-884',n,COR); ren('880-882 885-899',n,'Bobastro (Umar ibn Hafsun)')
for n in T_('Sevilha'): ren('875-898',n,COR)
# --- Ilhas Britânicas: Alfredo, rei dos saxões ocidentais (871), depois dos anglo-saxões (c. 886), até 26 de outubro de 899; a Mércia de Ceolwulf II e de Etelredo; o exército dinamarquês
IN_=um('Reino dos Anglo-Saxões'); EDV='Reino dos Anglo-Saxões (Eduardo, o Velho)'
ren('875-885',IN_,'Wessex (Alfredo, o Grande)'); ren('886-898',IN_,'Reino dos Anglo-Saxões (Alfredo, o Grande)'); ren('899',IN_,EDV)
for n in T_('Mércia'): ren('875-878',n,'Mércia (Ceolwulf II)'); ren('879-898',n,'Mércia (Etelredo, sob Alfredo)')
for n in T_('Ânglia Oriental'): ren('875-878',n,'Ânglia Oriental (exército dinamarquês)'); ren('879-889',n,'Ânglia Oriental (Guthrum)'); ren('890-899',n,'Ânglia Oriental (Eohric)')
for n in T_('Cinco Burgos'): ren('875-876',n,'Mércia (Ceolwulf II)')
for n in T_('Reino de York'): ren('875',n,'Nortúmbria (Ricsige)'); ren('876-882',n,'Reino de York (exército dinamarquês)'); ren('883-894',n,'Reino de York (Guthred)'); ren('895-899',n,'Reino de York (Siefred)')
for n in T_('Bamburgo'): ren('875',n,'Nortúmbria (Ricsige)'); ren('876-899',n,'Bamburgo (senhores anglos)')
for n in T_('Reino da Escócia','Reino de Alba'): ren('875-899',n,'Reino dos Pictos')   # "rei de Alba" só aparece em 900
# --- Rus: Rurik e Oleg em Novgorod até Oleg tomar Kiev (882)
for n in T_('Rus de Kiev'): ren('875-878',n,'Rus (Rurik, em Novgorod)'); ren('879-881',n,'Rus (Oleg, em Novgorod)')
# --- Bulgária de Bóris I (até 889), Vladimir Rasate (até 893) e Simeão I; a estepe do Dniepre é dos magiares até 895, e os pechenegues ainda estão a leste do Volga
rt('875-888','Império Búlgaro','Bulgária (Bóris I)'); rt('889-892','Império Búlgaro','Bulgária (Vladimir Rasate)')
PEC=um('Pechenegues'); KHZ=um('Khazaria','Canato Cázaro'); ETK='Etelköz (magiares)'
for n in T_('Pechenegues'):
    corta('875-894','UKR MDA ROU',box(20,43,37.5,52),ETK,[n]); ren('875-894',n,KHZ)
# --- Egito e Síria: Ibn Tulun no Egito desde 868 e na Síria desde 878; Alepo e Raqqa até 899
ABB='Califado Abássida'; TUL=um('Egito e Síria (Tulúnidas)')
corta('875-877','SYR LBN ISR PSX PSE JOR',None,ABB,[TUL]); ren('875-877',TUL,'Egito (Tulúnidas)')
corta('878-898','SYR LBN ISR PSX PSE JOR',box(34,29,41,37),TUL,[ABB])
# --- Flandres (a parte da Bélgica e do norte da França não vem das zonas)
rt('875-878','Condado de Flandres','Condado de Flandres (Balduíno I)'); rt('879-899','Condado de Flandres','Condado de Flandres (Balduíno II)')
# --- Hexi: Ganzhou e Liangzhou do circuito de Guiyi até os uigures (c. 894)
rt('875-893','Reino Uigur de Ganzhou',um('Circuito de Guiyi'))
# --- O Douro: Coimbra só em 878; Burgos em 884; Zamora em 893; Toro em 899-900. Antes, terra de fronteira sem governo seguro
DUE='Vale do Douro (fronteira pouco povoada)'; ASA=um('Reino das Astúrias')
corta('875-877','PRT',box(-9.0,39.9,-6.7,41.05),COR,[ASA]); corta('875-892','ESP',box(-6.6,41.0,-3.0,42.02),DUE,[ASA]); corta('893-898','ESP',box(-5.55,41.0,-3.0,41.95),DUE,[ASA]); corta('875-883','ESP',box(-4.3,42.0,-3.0,42.4),DUE,[ASA])
# --- Essex de Wessex e Bedford da Mércia até o tratado de Alfredo e Guthrum (c. 879-886)
corta('875-877','GBR',adm('GBR','Essex','Southend-on-Sea'),'Wessex (Alfredo, o Grande)',['Ânglia Oriental (exército dinamarquês)']); corta('875-876','GBR',adm('GBR','Bedford','Central Bedfordshire','Luton'),'Mércia (Ceolwulf II)',['Ânglia Oriental (exército dinamarquês)'])
exec(open('africa77.py').read())
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0] in '?*': print('SEM NOME',y,a,n)
