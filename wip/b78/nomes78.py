# Correções dos nomes por peça, 850-874. A divisão parte da de 875 já corrigida (bloco 875-899) e muda só o que era diferente.
# Datas em 31/dez; artigos citados em docs/decisoes/2026-12-24-bloco-850-874.md.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Brandemburgo-Prússia'
T='850-874'; COI='Índia (Companhia Inglesa das Índias Orientais)'; NADA=None   # NADA: fica o mapa do app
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
def quem(n,ano=875): return ' '.join(a for a in divide(ano) if a!='Z' and any(x==n for x,_,_ in divide(ano)[a]))   # países em que o nome aparece
def pt(f,txt):
    '''"lon lat;lon lat" -> pontos da facção f'''
    return [(*map(float,q.split()),f) for q in txt.split(';')]
bola=lambda x,y,r:Point(x,y).buffer(r); REI='Sacro Império Romano'
def km(n,g): print(n,'km²',round(km2(g))); return g
d77(T,' '.join(a for a in divide(875) if a!='Z'))
RFE='Reino da França'; ESPA='Espanha'; RDN='República das Duas Nações'; DSA='Ducado de Saboia'; VEN='República de Veneza'; CZA='Czarado da Rússia'; NLS='República das Sete Províncias Unidas'; PIN='Povos indígenas do interior da América do Norte'; SUE='Suécia'; DNO='Dinamarca-Noruega'
MOG='Império Mogol'; RAJ0='Reinos rajputes (vassalos do Império Mogol)'; RAJ='Reinos rajputes (tributários dos maratas)'; BG0='Nababado de Bengala'; PER='Pérsia'; PBE='Países Baixos Espanhóis'; SAX='Eleitorado da Saxônia'; PBH='Países Baixos dos Habsburgo'; SOVI='Antiga Confederação Suíça'; SOF='Saboia (ocupação francesa)'; EPA='Estados Papais'
GDL,POL_='Grão-Ducado da Lituânia','Reino da Polônia'; RJP='Reinos rajputes (Mewar, Marwar, Amber e outros)'; MOI='Império Suri'
def ren(t,de,novo,paises=None):
    """troca o nome em todos os países onde ele aparece em 875"""
    p=' '.join(paises) if isinstance(paises,list) else paises or quem(de)
    if not p: print('SEM EFEITO',t,de,'(não existe em 875)'); return
    corta(t,p,None,novo,[de])
GPM='Grão-Principado de Moscou'
def tem(ini,ano=875): return sorted({n for a in divide(ano) if a!='Z' for n,_,_ in divide(ano)[a] if n and n.startswith(ini)})   # nomes de 875 que começam assim
def novo(nome,ano,*p):
    """a forma do OHM já repartida ou, se o país não a tem, a forma inteira"""
    try: return ohm(nome,ano,*p).buffer(.01)
    except AssertionError: return unary_union([r['g'] for r in OH.values() if r['n']==nome and r['y0']<=ano<=r['y1']]).buffer(.01)
def em(cc,*q): return NE[cc].intersection(unary_union([bola(*p) for p in q]))
def um(ini,*alt):
    """o primeiro nome de 875 que começa assim"""
    for q in (ini,)+alt:
        l=tem(q)
        if l: return l[0]
    print('NOME NÃO ACHADO',ini); return ini
HOO='Horda de Ouro'; BIZ='Império Bizantino'; NIC='Império de Niceia'; T_=lambda *p: sorted({n for q in p for n in tem(q)})   # todos os nomes de 875 que começam assim
def rt(t,p,novo_):
    """troca o nome de tudo o que em 875 começa por p"""
    for n in T_(*([p] if isinstance(p,str) else p)): ren(t,n,novo_)
def seq(p,*l):
    """uma lista de (anos, nome) para tudo o que em 875 começa por p"""
    for t,n in l: rt(t,p,n)
IMG='Império Mongol'; CHA='Canato de Chagatai'; MAM='Sultanato Mameluco'; CUM='Cumânia (confederação cumana)'; ALM='Califado Almóada'
SIB='Povos da Sibéria (evenques, iacutos, samoiedos e outros)'; TRB='Tribos da Mongólia (mongóis, queraítas, naimanes, merquites e tártaros)'; QKH='Kara Khitai (Liao Ocidental)'; KUH='Kara Khitai (Kuchlug)'
CX=lambda t,p,g,nv,*de: corta(t,p,g,nv,list(de) or None)
SNG=um('Dinastia Song'); XIA=um('Xia Ocidental'); ch=lambda *n: adm('CHN',*n)
XIA=um('Xia Ocidental'); TSK=um('Tsongkha'); LIA=um('Dinastia Liao')
# --- China e Vietnã: os Tang inteiros, menos Hebei; o protetorado de Annam até Gao Pian criar o Tĩnh Hải quân (866)
rt('850-862','Vietnã (Tĩnh','Annam (protetorado Tang)')
# --- Hexi: Zhang Yichao toma Ganzhou, Suzhou e Yizhou em 850 e 851 e Liangzhou em 861; Xizhou passa aos uigures em 866
# --- França: a Bretanha de Nominoe (até março de 851), Erispoe (até novembro de 857) e Salomão (até junho de 874)
FO,FOR='Frância Ocidental','Frância Oriental'; FBI=T_('Condado de Flandres'); LUI='Reino da Itália (Luís II)'
for n in T_('Bretanha'): ren('850',n,'Bretanha (Nominoe)'); ren('851-856',n,'Bretanha (Erispoe)'); ren('857-873',n,'Bretanha (Salomão)')
for n in FBI: ren('850-861',n,FO)
# --- Herança de Lotário I: Frância Média até setembro de 855; depois Lotaríngia, Provença e Itália; Carlos da Provença morto em janeiro de 863; Lotário II morto em agosto de 869
LOTW=Polygon([(4.25,51.45),(4.2,51.25),(3.95,51.02),(3.75,50.95),(3.6,50.6),(3.36,50.35),(3.15,50.2),(3.35,50.0),(4.1,49.95),(4.6,49.85),(4.95,49.4),(5.02,49.0),(5.2,48.6),(5.45,48.2),(5.6,47.9),(5.45,47.55),(5.4,47.3),(5.2,47.05),(4.95,46.75),(4.85,46.4),(4.75,46.1),(6.1,45.9),(7.3,45.7),(8.2,46.2),(8.3,46.9),(8.05,47.5),(7.6,47.6),(7.55,48.0),(7.85,48.6),(8.2,48.97),(7.45,49.0),(7.3,49.2),(7.2,49.45),(7.3,49.68),(7.65,49.8),(7.9,49.97),(7.75,50.1),(7.63,50.22),(7.6,50.35),(7.5,50.42),(7.32,50.52),(7.2,50.65),(7.08,50.75),(6.97,50.95),(6.88,51.1),(6.72,51.27),(6.72,51.4),(6.6,51.55),(6.45,51.7),(6.25,51.83),(6.7,52.0),(7.3,52.8),(7.3,53.9),(3.0,53.9),(3.2,51.4)])
PRV=T_('Provença'); BGA=T_('Alta Borgonha','Franco-Condado')
TRJ=unary_union([NE['CHE'],NE['FRA'].intersection(box(5.8,45.7,7.2,46.45))]).intersection(box(5.8,45.7,8.4,47.0))   # Genebra, Lausanne e Sion
MED=[FO,FOR]
for t_,n_ in (('850-854','Frância Média (Lotário I)'),('855-868','Lotaríngia (Lotário II)')): corta(t_,'NLD BEL LUX FRA DEU CHE',LOTW,n_,MED)
PRG=unary_union([adm('FRA','Bouches-du-Rhône','Var','Vaucluse','Alpes-de-Haute-Provence','Hautes-Alpes','Alpes-Maritimes','Drôme','Isère','Savoie','Haute-Savoie','Ain','Rhône','Loire','Ardèche'),NE['MCO']]).difference(LOTW)
VIE=adm('FRA','Drôme','Isère','Savoie','Haute-Savoie','Ain','Rhône','Loire','Ardèche')
corta('850-854','FRA MCO',PRG,'Frância Média (Lotário I)',[FO]); corta('855-862','FRA MCO',PRG,'Provença (Carlos)',[FO])
corta('863-874','FRA MCO',PRG.difference(VIE),LUI,[FO]); corta('863-868','FRA',PRG.intersection(VIE),'Lotaríngia (Lotário II)',[FO])
corta('859-874','CHE FRA',TRJ,LUI,[FO,FOR,'Lotaríngia (Lotário II)'])
# --- Bacia dos Cárpatos e Boêmia
rt('850-871','Ducado da Boêmia','Boêmia (duques tribais)')
# --- Itália: Luís II; Benevento e Salerno separados em 849; Cápua do gastaldo Landão; o emirado de Bari até fevereiro de 871; Malta e o interior da Sicília ainda bizantinos
ITR=um('Reino da Itália'); ren('850-874',ITR,LUI)
BNA=um('Principado de Benevento'); bn=lambda n:f'Principado de Benevento ({n})'; ren('850',BNA,bn('Radelchis I')); ren('851-853',BNA,bn('Radelgário'))
SAL=um('Principado de Salerno'); sl=lambda n:f'Principado de Salerno ({n})'; ren('850',SAL,sl('Siconulfo')); ren('851-852',SAL,sl('Sico II')); ren('853-860',SAL,sl('Pedro e Ademaro'))
CPA=um('Condado de Cápua'); ren('850-859',CPA,'Condado de Cápua (Landão I)'); ren('860-862',CPA,'Condado de Cápua (sucessão disputada)')
corta('850-870','ITA',adm('ITA','Bari','Barletta-Andria Trani'),'Emirado de Bari',None)
corta('850-869','MLT',None,BIZ,None); corta('850-858','ITA',bola(14.28,37.57,.28),BIZ,None); corta('850-863','ITA',bola(15.05,36.88,.16),BIZ,None)
# --- Ibéria: Ordonho I até maio de 866; o ermo do Douro; Íñigo Arista; Musa ibn Musa, "terceiro rei da Espanha", e os filhos dele desde 871-872
AST=um('Reino das Astúrias'); ren('850-865',AST,'Reino das Astúrias (Ordonho I)'); DUE='Vale do Douro (fronteira pouco povoada)'; ASS=['Reino das Astúrias (Ordonho I)',AST]
corta('850-855','ESP',box(-7.0,41.8,-3.9,42.75),DUE,ASS); corta('856-859','ESP',box(-4.9,41.8,-3.9,42.75),DUE,ASS); corta('850-867','PRT',box(-9.0,40.9,-6.1,41.75),DUE,ASS)
PAM=um('Reino de Pamplona'); ren('850',PAM,'Reino de Pamplona (Íñigo Arista)')
for n in T_('Condado de Aragão'): ren('850-866',n,'Condado de Aragão (Galindo Aznárez I)')
COR=um('Emirado de Córdoba'); SRG=NE['ESP'].intersection(box(-1.55,40.95,.05,42.05)); QSI=um('Banu Qasi')
ren('862-870',QSI,COR); corta('850-851','ESP',SRG,COR,[QSI])
# --- Ilhas Britânicas: Etelvulfo e os filhos; Beorhtwulf e Burgred na Mércia; Edmundo na Ânglia Oriental até novembro de 869; Osberht e Ælla até março de 867; Kenneth MacAlpin e Donaldo I
WES=um('Wessex (Alfredo'); w=lambda n:f'Wessex ({n})'
for t_,n_ in (('850-854','Etelvulfo'),('855-859','Etelbaldo'),('860-864','Etelberto'),('865-870','Etelredo I')): ren(t_,WES,w(n_))
MCE=um('Mércia'); ren('850-851',MCE,'Mércia (Beorhtwulf)'); ren('852-873',MCE,'Mércia (Burgred)')
EAG=um('Ânglia Oriental'); ren('850-854',EAG,'Ânglia Oriental (Etelvardo)'); ren('855-868',EAG,'Ânglia Oriental (Edmundo)')
NOR=um('Nortúmbria'); ren('850-865',NOR,'Nortúmbria (Osberht)'); ren('866',NOR,'Nortúmbria (Osberht e Ælla em guerra)'); ren('867-872',NOR,'Nortúmbria (Ecgberht I, sob os dinamarqueses)')
# --- Norte: Haroldo Cabelo Belo só depois de Hafrsfjord (c. 872); a Islândia sem colonos até 874
rt('850-871','Reino da Noruega','Noruega (pequenos reinos)'); corta('850-873','ISL',None,'Islândia (quase desabitada)',None)
# --- Rus e estepe
rt('850-861','Rus (Rurik','Eslavos do Ilmen, krivichis e povos fínicos')
# --- Bulgária de Presiano até 852
rt('850-851','Bulgária','Bulgária (Presiano)')
# --- Egito: do califa até Ibn Tulun chegar (setembro de 868)
ABB='Califado Abássida'; ren('850-867',um('Egito (Tulúnidas)'),ABB)
# --- Transoxiana: os samânidas sob os taíridas até 873
SMN=um('Império Samânida'); ren('850-872',SMN,'Samânidas (vassalos dos taíridas)')
# --- Hexi
GUY=um('Circuito de Guiyi'); corta('850-860','CHN',box(100.9,36.6,104.5,39.6),'Tibetanos de Hexi',[GUY])
exec(open('africa78.py').read())
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0] in '?*': print('SEM NOME',y,a,n)
