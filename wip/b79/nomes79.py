# Correções dos nomes por peça, 840-849. A divisão parte da de 850 já corrigida (bloco 850-874) e muda só o que era diferente.
# Datas em 31/dez; artigos citados em docs/decisoes/2026-12-24-bloco-840-849.md.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Brandemburgo-Prússia'
T='840-849'; COI='Índia (Companhia Inglesa das Índias Orientais)'; NADA=None   # NADA: fica o mapa do app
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
def quem(n,ano=850): return ' '.join(a for a in divide(ano) if a!='Z' and any(x==n for x,_,_ in divide(ano)[a]))   # países em que o nome aparece
def pt(f,txt):
    '''"lon lat;lon lat" -> pontos da facção f'''
    return [(*map(float,q.split()),f) for q in txt.split(';')]
bola=lambda x,y,r:Point(x,y).buffer(r); REI='Sacro Império Romano'
def km(n,g): print(n,'km²',round(km2(g))); return g
d62(T,' '.join(a for a in divide(850) if a!='Z'))
RFE='Reino da França'; ESPA='Espanha'; RDN='República das Duas Nações'; DSA='Ducado de Saboia'; VEN='República de Veneza'; CZA='Czarado da Rússia'; NLS='República das Sete Províncias Unidas'; PIN='Povos indígenas do interior da América do Norte'; SUE='Suécia'; DNO='Dinamarca-Noruega'
MOG='Império Mogol'; RAJ0='Reinos rajputes (vassalos do Império Mogol)'; RAJ='Reinos rajputes (tributários dos maratas)'; BG0='Nababado de Bengala'; PER='Pérsia'; PBE='Países Baixos Espanhóis'; SAX='Eleitorado da Saxônia'; PBH='Países Baixos dos Habsburgo'; SOVI='Antiga Confederação Suíça'; SOF='Saboia (ocupação francesa)'; EPA='Estados Papais'
GDL,POL_='Grão-Ducado da Lituânia','Reino da Polônia'; RJP='Reinos rajputes (Mewar, Marwar, Amber e outros)'; MOI='Império Suri'
def ren(t,de,novo,paises=None):
    """troca o nome em todos os países onde ele aparece em 850"""
    p=' '.join(paises) if isinstance(paises,list) else paises or quem(de)
    if not p: print('SEM EFEITO',t,de,'(não existe em 850)'); return
    corta(t,p,None,novo,[de])
GPM='Grão-Principado de Moscou'
def tem(ini,ano=850): return sorted({n for a in divide(ano) if a!='Z' for n,_,_ in divide(ano)[a] if n and n.startswith(ini)})   # nomes de 850 que começam assim
def novo(nome,ano,*p):
    """a forma do OHM já repartida ou, se o país não a tem, a forma inteira"""
    try: return ohm(nome,ano,*p).buffer(.01)
    except AssertionError: return unary_union([r['g'] for r in OH.values() if r['n']==nome and r['y0']<=ano<=r['y1']]).buffer(.01)
def em(cc,*q): return NE[cc].intersection(unary_union([bola(*p) for p in q]))
def um(ini,*alt):
    """o primeiro nome de 850 que começa assim"""
    for q in (ini,)+alt:
        l=tem(q)
        if l: return l[0]
    print('NOME NÃO ACHADO',ini); return ini
HOO='Horda de Ouro'; BIZ='Império Bizantino'; NIC='Império de Niceia'; T_=lambda *p: sorted({n for q in p for n in tem(q)})   # todos os nomes de 850 que começam assim
def rt(t,p,novo_):
    """troca o nome de tudo o que em 850 começa por p"""
    for n in T_(*([p] if isinstance(p,str) else p)): ren(t,n,novo_)
def seq(p,*l):
    """uma lista de (anos, nome) para tudo o que em 850 começa por p"""
    for t,n in l: rt(t,p,n)
IMG='Império Mongol'; CHA='Canato de Chagatai'; MAM='Sultanato Mameluco'; CUM='Cumânia (confederação cumana)'; ALM='Califado Almóada'
SIB='Povos da Sibéria (evenques, iacutos, samoiedos e outros)'; TRB='Tribos da Mongólia (mongóis, queraítas, naimanes, merquites e tártaros)'; QKH='Kara Khitai (Liao Ocidental)'; KUH='Kara Khitai (Kuchlug)'
CX=lambda t,p,g,nv,*de: corta(t,p,g,nv,list(de) or None)
SNG=um('Dinastia Song'); XIA=um('Xia Ocidental'); ch=lambda *n: adm('CHN',*n)
XIA=um('Xia Ocidental'); TSK=um('Tsongkha'); LIA=um('Dinastia Liao')
# --- O Império Carolíngio em guerra civil desde a morte de Luís, o Piedoso (junho de 840), até o tratado de Verdun (agosto de 843)
FO,FOR,FM='Frância Ocidental','Frância Oriental','Frância Média (Lotário I)'; CIV='Império Carolíngio (guerra civil entre os filhos de Luís, o Piedoso)'; LUI='Reino da Itália (Luís II)'
ren('843',LUI,'Reino da Itália (Lotário I)')
AQT=adm('FRA','Vienne','Deux-Sèvres','Vendée','Charente','Charente-Maritime','Haute-Vienne','Creuse','Corrèze','Dordogne','Lot','Aveyron','Cantal','Puy-de-Dôme','Haute-Loire','Lozère','Tarn','Tarn-et-Garonne','Lot-et-Garonne','Cher','Indre','Allier')
corta('840-847','FRA',AQT,'Aquitânia (Pepino II)',[FO]+T_('Condado de Poitiers'))
for n in (FO,FOR,FM,LUI): ren('840-842',n,CIV)
# --- Bretanha: Rennes e Nantes só em 850
corta('840-849','FRA',adm('FRA','Ille-et-Vilaine','Loire-Atlantique'),FO,['Bretanha (Nominoe)']); corta('840-842','FRA',adm('FRA','Ille-et-Vilaine','Loire-Atlantique'),CIV,[FO])
# --- Itália: Bari lombarda até 847; Cápua de Landulfo, o Velho, até 843; Messina, Modica, Lentini e Ragusa ainda bizantinas
corta('840-846','ITA',adm('ITA','Bari','Barletta-Andria-Trani'),'Principado de Benevento (Radelchis I)',['Emirado de Bari']); ren('840-842','Condado de Cápua (Landão I)','Condado de Cápua (Landulfo, o Velho)')
corta('840-842','ITA',bola(15.5,38.17,.2),BIZ,None); corta('840-845','ITA',bola(15.0,37.28,.17),BIZ,None); corta('840-847','ITA',bola(14.72,36.92,.24),BIZ,None)
# --- Ibéria: Afonso II até 842 e Ramiro I até fevereiro de 850; Musa ibn Musa rebelde desde c. 842; Galindo Garcés em Aragão até 844
AST=um('Reino das Astúrias'); ren('840-841',AST,'Reino das Astúrias (Afonso II)'); ren('842-849',AST,'Reino das Astúrias (Ramiro I)')
ren('840-841',um('Banu Qasi'),um('Emirado de Córdoba')); ren('840-843','Condado de Aragão (Galindo Aznárez I)','Condado de Aragão (Galindo Garcés)')
# --- Ilhas Britânicas: Eanred, Etelredo II e Osberht na Nortúmbria; Merfyn em Gwynedd; Dál Riata à parte até Kenneth MacAlpin (c. 843)
NOR=um('Nortúmbria'); ren('840',NOR,'Nortúmbria (Eanred)'); ren('841-848',NOR,'Nortúmbria (Etelredo II)')
corta('840-842','GBR',box(-6.7,55.3,-4.95,56.75),'Dál Riata',['Reino dos Pictos'])
# --- Panônia: Pribina recebe o Balaton em janeiro de 846 (vem das zonas)
# --- Hexi: Zhang Yichao toma Shazhou e Guazhou em 848; antes e em volta, os tibetanos; o império acaba em 842
GUY=um('Circuito de Guiyi'); TBH=um('Tibetanos de Hexi'); TBT='Império Tibetano'
ren('840-841',GUY,TBT); ren('842-847',GUY,TBH); corta('848-849','CHN',box(97.3,36.6,104.5,41.5),TBH,[GUY]); ren('840-841',TBH,TBT)
for n in T_('Tibete','Kokonor'): ren('840-841',n,TBT)
exec(open('africa79.py').read())
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0] in '?*': print('SEM NOME',y,a,n)
