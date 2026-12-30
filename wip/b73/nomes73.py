# Correções dos nomes por peça, 975-999. A divisão parte da de 1000 já corrigida (bloco 1000-1024) e muda só o que era diferente.
# Datas em 31/dez; artigos citados em docs/decisoes/2026-12-24-bloco-975-999.md.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Brandemburgo-Prússia'
T='975-999'; COI='Índia (Companhia Inglesa das Índias Orientais)'; NADA=None   # NADA: fica o mapa do app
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
def quem(n,ano=1000): return ' '.join(a for a in divide(ano) if a!='Z' and any(x==n for x,_,_ in divide(ano)[a]))   # países em que o nome aparece
def pt(f,txt):
    '''"lon lat;lon lat" -> pontos da facção f'''
    return [(*map(float,q.split()),f) for q in txt.split(';')]
bola=lambda x,y,r:Point(x,y).buffer(r); REI='Sacro Império Romano'
def km(n,g): print(n,'km²',round(km2(g))); return g
d72(T,' '.join(a for a in divide(1000) if a!='Z'))
RFE='Reino da França'; ESPA='Espanha'; RDN='República das Duas Nações'; DSA='Ducado de Saboia'; VEN='República de Veneza'; CZA='Czarado da Rússia'; NLS='República das Sete Províncias Unidas'; PIN='Povos indígenas do interior da América do Norte'; SUE='Suécia'; DNO='Dinamarca-Noruega'
MOG='Império Mogol'; RAJ0='Reinos rajputes (vassalos do Império Mogol)'; RAJ='Reinos rajputes (tributários dos maratas)'; BG0='Nababado de Bengala'; PER='Pérsia'; PBE='Países Baixos Espanhóis'; SAX='Eleitorado da Saxônia'; PBH='Países Baixos dos Habsburgo'; SOVI='Antiga Confederação Suíça'; SOF='Saboia (ocupação francesa)'; EPA='Estados Papais'
GDL,POL_='Grão-Ducado da Lituânia','Reino da Polônia'; RJP='Reinos rajputes (Mewar, Marwar, Amber e outros)'; MOI='Império Suri'
def ren(t,de,novo,paises=None):
    """troca o nome em todos os países onde ele aparece em 1000"""
    p=' '.join(paises) if isinstance(paises,list) else paises or quem(de)
    if not p: print('SEM EFEITO',t,de,'(não existe em 1000)'); return
    corta(t,p,None,novo,[de])
GPM='Grão-Principado de Moscou'
def tem(ini,ano=1000): return sorted({n for a in divide(ano) if a!='Z' for n,_,_ in divide(ano)[a] if n and n.startswith(ini)})   # nomes de 1000 que começam assim
def novo(nome,ano,*p):
    """a forma do OHM já repartida ou, se o país não a tem, a forma inteira"""
    try: return ohm(nome,ano,*p).buffer(.01)
    except AssertionError: return unary_union([r['g'] for r in OH.values() if r['n']==nome and r['y0']<=ano<=r['y1']]).buffer(.01)
def em(cc,*q): return NE[cc].intersection(unary_union([bola(*p) for p in q]))
def um(ini,*alt):
    """o primeiro nome de 1000 que começa assim"""
    for q in (ini,)+alt:
        l=tem(q)
        if l: return l[0]
    print('NOME NÃO ACHADO',ini); return ini
HOO='Horda de Ouro'; BIZ='Império Bizantino'; NIC='Império de Niceia'; T_=lambda *p: sorted({n for q in p for n in tem(q)})   # todos os nomes de 1000 que começam assim
def rt(t,p,novo_):
    """troca o nome de tudo o que em 1000 começa por p"""
    for n in T_(*([p] if isinstance(p,str) else p)): ren(t,n,novo_)
def seq(p,*l):
    """uma lista de (anos, nome) para tudo o que em 1000 começa por p"""
    for t,n in l: rt(t,p,n)
IMG='Império Mongol'; CHA='Canato de Chagatai'; MAM='Sultanato Mameluco'; CUM='Cumânia (confederação cumana)'; ALM='Califado Almóada'
SIB='Povos da Sibéria (evenques, iacutos, samoiedos e outros)'; TRB='Tribos da Mongólia (mongóis, queraítas, naimanes, merquites e tártaros)'; QKH='Kara Khitai (Liao Ocidental)'; KUH='Kara Khitai (Kuchlug)'
CX=lambda t,p,g,nv,*de: corta(t,p,g,nv,list(de) or None)
SNG=um('Dinastia Song'); XIA=um('Xia Ocidental'); ch=lambda *n: adm('CHN',*n)
XIA=um('Xia Ocidental'); TSK=um('Tsongkha'); LIA=um('Dinastia Liao')
# --- China: Dingnan dos tangutes até Li Jipeng entregar as cinco prefeituras aos Song (982), com Li Jiqian na estepe do norte desde então e dono de tudo desde 998; o Goryeo sem a margem sul do Yalu até 993-994
TGD=um('Tangutes de Dingnan'); TG=quem(TGD); NOR=box(105,38.15,111.5,41.5)
corta('975-981',TG,None,'Tangutes de Dingnan (clã Li)',[TGD]); corta('982-997','CHN',NOR,'Tangutes de Li Jiqian',[TGD]); corta('982-997',TG,None,SNG,[TGD])
GOR=um('Reino de Goryeo','Goryeo'); YALU=novo('Goryeo',998).difference(novo('Goryeo',980).buffer(.03)).intersection(box(123.5,39,128,41.5)); corta('975-993','PRK',YALU,'Jurchéns (clãs do Yalu)',None)
# --- França: a coroa carolíngia até maio de 987; condes e duques
FRO='Frância Ocidental'; ren('975-986',RFE,FRO)
seq('Ducado da Bretanha',('975-980','Ducado da Bretanha (Hoël I)'),('981-987','Ducado da Bretanha (Guerech)'),('988-989','Ducado da Bretanha (Alano)'),('990-991','Ducado da Bretanha (Conan I)'))
seq('Condado da Provença',('975-992','Condado da Provença (Guilherme I)')); seq('Franco-Condado',('975-981','Franco-Condado (Alberico II de Mâcon)'),('982-999','Franco-Condado (Otão Guilherme)'))
seq('Condado de Toulouse',('975-977','Condado de Toulouse')); seq('Condado de Luxemburgo',('975-997','Condado de Luxemburgo (Sigefredo)'),('998-999','Condado de Luxemburgo (Henrique I)')); seq('Marca da Estíria',(T,'Marca da Estíria (Marcuardo de Eppenstein)'))
BGR=um('Reino da Borgonha'); ren('975-992',BGR,'Reino da Borgonha (Conrado, o Pacífico)'); ren('993-999',BGR,'Reino da Borgonha (Rodolfo III)')
# --- Império: a Caríntia separada da Baviera em 976; os liutícios e os obotritas livres desde a revolta de 983
seq('Ducado da Baviera',('975','Ducado da Baviera (Henrique II, o Briguento)'),('976-982','Ducado da Baviera (Oto I da Suábia)'),('983-984','Ducado da Baviera (Henrique III)'),('985-994','Ducado da Baviera (Henrique II, o Briguento)'),('995-999','Ducado da Baviera (Henrique IV, futuro imperador)'))
seq('Marca da Áustria',('975','Marca Oriental (Burcardo)'),('976-993','Marca da Áustria (Leopoldo I)'),('994-999','Marca da Áustria (Henrique I)'))
seq('Marca de Meissen',('975-978','Marca de Meissen (Tietmar)'),('979-984','Marca de Meissen (Rikdag)'),('985-999','Marca de Meissen (Ecardo I)'))
seq('Obotritas',('975-994','Obotritas (Mstivoj)'),('995-999','Obotritas (Mstislav)'))
for n in T_('Liutícios','Hevélios'): corta('975-982','DEU',None,REI,[n])
# --- Polônia, Boêmia e Rus: a Silésia da Boêmia até c. 990; as cidades de Cherven da Rus desde 981 (as zonas dizem quem as tinha antes); Yaropolk até 978, com Vladimir em Novgorod até 977
P1=um('Polônia (Boleslau I','Reino da Polônia'); PLM='Polônia (Mieszko I)'; BOE=um('Ducado da Boêmia')
corta('975-989','POL CZE DEU',adm('POL','Lower Silesian','Opole','Silesian','Lesser Poland'),BOE,[P1]); corta('975-991',quem(P1),None,PLM,[P1])
YAR=um('Rus de Kiev'); RUZ='RUS UKR BLR POL EST LVA'; CAU=box(36,44,40,46.2)
corta('975-987','RUS UKR',CAU,'Khazares do Bósforo (Taman e Kerch)',[YAR])
NOV=sorted({n for n,_,_ in divide(1150)['RUS'] if n and 'Novgorod' in n}); print('Novgorod em 1150:',NOV); NVG=unary_union([d3(n,1150,'RUS') for n in NOV]) if NOV else box(27.5,56.8,40,62)
corta('975-980','POL UKR',unary_union([bola(22.77,49.85,.55),bola(23.5,51.1,.6),bola(24.0,50.45,.5)]),'Lendianos (cidades de Cherven)',[YAR]); corta('975-976','RUS',NVG,'Novgorod (Vladimir)',[YAR]); corta('975-977',RUZ,None,'Rus de Kiev (Yaropolk I)',[YAR])
# --- Hungria e Croácia: príncipes; o reino só na coroação do Natal de 1000
HU_=um('Reino da Hungria'); ren('975-996',HU_,'Principado da Hungria (Géza)'); ren('997-999',HU_,'Principado da Hungria (Estêvão I)')
# --- Itália: a Toscana de Hugo; Canossa de Adalberto Atto; Cápua, Benevento e Salerno unidos por Pandolfo Cabeça de Ferro (978-981); Salerno de Manso de Amalfi (982-983)
TOC=T_('Marca da Toscana'); CAN=T_('Terras dos Canossa'); CAP=T_('Principado de Cápua'); BEN=T_('Principado de Benevento'); SAL=T_('Principado de Salerno')
corta(T,'ITA',None,'Marca da Toscana (Hugo)',TOC); corta('975-987','ITA',None,'Terras dos Canossa (Adalberto Atto)',CAN); corta('988-999','ITA',None,'Terras dos Canossa (Tedaldo)',CAN)
PF='Cápua e Benevento (Pandolfo Cabeça de Ferro)'; PG='Cápua, Benevento e Salerno (Pandolfo Cabeça de Ferro)'
corta('975-977','ITA',None,PF,CAP+BEN); corta('978-980','ITA',None,PG,CAP+BEN+SAL)
for t_,n_ in (('981','Principado de Cápua (Landolfo IV)'),('982-992','Principado de Cápua (Landenolfo II)'),('993-998','Principado de Cápua (Laidolfo)'),('999','Principado de Cápua (Ademar)')): corta(t_,'ITA',None,n_,CAP)
for t_,n_ in (('975-977','Principado de Salerno (Gisolfo I)'),('981-982','Principado de Salerno (Manso de Amalfi)'),('983-998','Principado de Salerno (João II)'),('999','Principado de Salerno (Guaimar III)')): corta(t_,'ITA',None,n_,SAL)
# --- Ibéria: a linha do Mondego leonesa até Almançor tomar Coimbra (987); Osma, Gormaz e San Esteban castelhanas até 989; os reis
CAL=um('Califado de Córdoba'); LEO=um('Reino de Leão'); GAS=um('Condado de Castela'); SA3=um('Reino de Pamplona')
corta('975-986','PRT',box(-8.95,40.12,-6.75,41.2),LEO,[CAL]); corta('975-988','ESP',box(-3.6,41.45,-2.85,41.85),GAS,[CAL])
for t_,n_ in (('975-983','Reino de Leão (Ramiro III)'),('984-998','Reino de Leão (Bermudo II)'),('999','Reino de Leão (Afonso V)')): corta(t_,quem(LEO),None,n_,[LEO])
corta('975-994','ESP',None,'Condado de Castela (García Fernández)',[GAS]); corta('995-999','ESP',None,'Condado de Castela (Sancho García)',[GAS]); corta('975-993','ESP',None,'Reino de Pamplona (Sancho Garcés II)',[SA3]); corta('994-999','ESP',None,'Reino de Pamplona (García Sánchez II)',[SA3])
# --- Norte: Eduardo, o Mártir, até março de 978; a Noruega de Haakon Jarl e de Olavo Tryggvason; a Dinamarca de Haroldo Dente-Azul até c. 986; a Groenlândia nórdica só desde c. 985
IN_=um('Reino da Inglaterra'); ren('975-977',IN_,'Reino da Inglaterra (Eduardo, o Mártir)'); ren('978-999',IN_,'Reino da Inglaterra (Etelredo II)')
NO_=um('Noruega (jarls de Lade','Reino da Noruega'); ren('975-994',NO_,'Noruega (Haakon Jarl)'); ren('995-999',NO_,'Reino da Noruega (Olavo Tryggvason)')
# --- Oriente: Alepo de Carquia e Bakjur até 977 e dos hamdânidas depois; Damasco de Alptakin, turco, de 975 a 978; os reinos georgianos
for n in T_('Alepo'):
    corta('975-976',quem(n),None,'Alepo (Carquia e Bakjur)',[n]); corta('977-999',quem(n),None,'Alepo (hamdânidas)',[n])
FAT=um('Califado Fatímida'); corta('975-977','SYR LBN',bola(36.3,33.5,.75),'Damasco (Alptakin)',[FAT])
for n in T_('Reino da Abecásia'): ren('975-977',n,'Reino da Abecásia (Teodósio III)'); ren('978-993',n,'Reino da Abecásia (Bagrat III) e Ibéria (Bagrat II)')
# --- Đại Cồ Việt dos Đinh até 980; o Kuwait com os búyidas do Iraque; o Khorasan e Áden vêm das zonas
rt('975-979','Đại Việt','Đại Cồ Việt (dinastia Đinh)')
BUJ=T_('Emirado Búyida (Baha','Iraque')
for t_,n_ in (('975-976','Iraque (búyida Izz al-Dawla)'),('977-982','Emirado Búyida (Adud al-Dawla)'),('983-986','Iraque (búyida Samsam al-Dawla)'),('987-988','Emirado Búyida (Sharaf al-Dawla)'),('989-997','Iraque e Cuzistão (búyida Baha al-Dawla)')): [corta(t_,quem(n),None,n_,[n]) for n in BUJ]
# --- Flandres (a parte da Bélgica e do norte da França não vem das zonas)
rt('975-986','Condado de Flandres','Condado de Flandres (Arnulfo II)'); rt('987-999','Condado de Flandres','Condado de Flandres (Balduíno IV)')
exec(open('africa73.py').read())
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0] in '?*': print('SEM NOME',y,a,n)
