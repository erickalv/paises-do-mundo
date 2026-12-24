# Correções dos nomes por peça, 950-974. A divisão parte da de 975 já corrigida (bloco 975-999) e muda só o que era diferente.
# Datas em 31/dez; artigos citados em docs/decisoes/2026-12-24-bloco-950-974.md.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Brandemburgo-Prússia'
T='950-974'; COI='Índia (Companhia Inglesa das Índias Orientais)'; NADA=None   # NADA: fica o mapa do app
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
def quem(n,ano=975): return ' '.join(a for a in divide(ano) if a!='Z' and any(x==n for x,_,_ in divide(ano)[a]))   # países em que o nome aparece
def pt(f,txt):
    '''"lon lat;lon lat" -> pontos da facção f'''
    return [(*map(float,q.split()),f) for q in txt.split(';')]
bola=lambda x,y,r:Point(x,y).buffer(r); REI='Sacro Império Romano'
def km(n,g): print(n,'km²',round(km2(g))); return g
d62(T,' '.join(a for a in divide(975) if a!='Z'))
RFE='Reino da França'; ESPA='Espanha'; RDN='República das Duas Nações'; DSA='Ducado de Saboia'; VEN='República de Veneza'; CZA='Czarado da Rússia'; NLS='República das Sete Províncias Unidas'; PIN='Povos indígenas do interior da América do Norte'; SUE='Suécia'; DNO='Dinamarca-Noruega'
MOG='Império Mogol'; RAJ0='Reinos rajputes (vassalos do Império Mogol)'; RAJ='Reinos rajputes (tributários dos maratas)'; BG0='Nababado de Bengala'; PER='Pérsia'; PBE='Países Baixos Espanhóis'; SAX='Eleitorado da Saxônia'; PBH='Países Baixos dos Habsburgo'; SOVI='Antiga Confederação Suíça'; SOF='Saboia (ocupação francesa)'; EPA='Estados Papais'
GDL,POL_='Grão-Ducado da Lituânia','Reino da Polônia'; RJP='Reinos rajputes (Mewar, Marwar, Amber e outros)'; MOI='Império Suri'
def ren(t,de,novo,paises=None):
    """troca o nome em todos os países onde ele aparece em 975"""
    p=' '.join(paises) if isinstance(paises,list) else paises or quem(de)
    if not p: print('SEM EFEITO',t,de,'(não existe em 975)'); return
    corta(t,p,None,novo,[de])
GPM='Grão-Principado de Moscou'
def tem(ini,ano=975): return sorted({n for a in divide(ano) if a!='Z' for n,_,_ in divide(ano)[a] if n and n.startswith(ini)})   # nomes de 975 que começam assim
def novo(nome,ano,*p):
    """a forma do OHM já repartida ou, se o país não a tem, a forma inteira"""
    try: return ohm(nome,ano,*p).buffer(.01)
    except AssertionError: return unary_union([r['g'] for r in OH.values() if r['n']==nome and r['y0']<=ano<=r['y1']]).buffer(.01)
def em(cc,*q): return NE[cc].intersection(unary_union([bola(*p) for p in q]))
def um(ini,*alt):
    """o primeiro nome de 975 que começa assim"""
    for q in (ini,)+alt:
        l=tem(q)
        if l: return l[0]
    print('NOME NÃO ACHADO',ini); return ini
HOO='Horda de Ouro'; BIZ='Império Bizantino'; NIC='Império de Niceia'; T_=lambda *p: sorted({n for q in p for n in tem(q)})   # todos os nomes de 975 que começam assim
def rt(t,p,novo_):
    """troca o nome de tudo o que em 975 começa por p"""
    for n in T_(*([p] if isinstance(p,str) else p)): ren(t,n,novo_)
def seq(p,*l):
    """uma lista de (anos, nome) para tudo o que em 975 começa por p"""
    for t,n in l: rt(t,p,n)
IMG='Império Mongol'; CHA='Canato de Chagatai'; MAM='Sultanato Mameluco'; CUM='Cumânia (confederação cumana)'; ALM='Califado Almóada'
SIB='Povos da Sibéria (evenques, iacutos, samoiedos e outros)'; TRB='Tribos da Mongólia (mongóis, queraítas, naimanes, merquites e tártaros)'; QKH='Kara Khitai (Liao Ocidental)'; KUH='Kara Khitai (Kuchlug)'
CX=lambda t,p,g,nv,*de: corta(t,p,g,nv,list(de) or None)
SNG=um('Dinastia Song'); XIA=um('Xia Ocidental'); ch=lambda *n: adm('CHN',*n)
XIA=um('Xia Ocidental'); TSK=um('Tsongkha'); LIA=um('Dinastia Liao')
# --- China: Han Posterior até janeiro de 951, Zhou Posterior até fevereiro de 960, Song depois; Dingnan na estepe do Ordos sob o clã Li o tempo todo (nome já certo em 975); os outros Estados vêm das zonas
ren('950',SNG,'Han Posterior (Cinco Dinastias)'); ren('951-959',SNG,'Zhou Posterior')
# --- França: Borgonha, Aquitânia e condados; a coroa já é a Frância Ocidental em 975
seq('Ducado da Bretanha',('950-951','Ducado da Bretanha (Alano II Barbatorta)'),('952-957','Ducado da Bretanha (Drogo)'),('958-974','Ducado da Bretanha (Hoël I)'))
seq('Condado da Provença',('950-966','Condado da Provença (Boso II)'),('967-974','Condado da Provença (Guilherme I)')); seq('Franco-Condado',('950-951','Franco-Condado (Hugo, o Negro)'),('952-964','Franco-Condado (Letaldo II de Mâcon)'),('965-974','Franco-Condado (Alberico II de Mâcon)'))
# --- Germânia e Itália: Oto I rei dos francos do leste até fevereiro de 962; o reino da Itália de Berengário II de dezembro de 950 a 961, menos o fim de 951, com Oto em Pavia; Verona e Friul com a Baviera desde 952
GER='Reino da Germânia'; BAV=T_('Ducado da Baviera'); MOR=T_('Marca Oriental','Marca da Áustria'); STI=T_('Marca da Estíria'); MEI=T_('Marca de Meissen'); LUX=T_('Condado de Luxemburgo')
TOC=T_('Marca da Toscana'); CAN=T_('Terras dos Canossa'); PFE=T_('Cápua'); SAL=T_('Principado de Salerno')
HU_=um('Principado da Hungria','Reino da Hungria'); HUN='Principado da Hungria (Taksony)'; HUF='Principado da Hungria (Fajsz)'
corta('950-961',quem(REI),None,GER,[REI])
for n in LUX: corta('950-961',quem(n),None,GER,[n]); corta('962',quem(n),None,REI,[n])
VERO=adm('ITA','Verona','Vicenza','Padova','Treviso','Belluno','Trento','Udine','Pordenone','Gorizia'); ITC=unary_union([NE['ITA'],NE['CHE'].intersection(box(8.4,45.8,9.2,46.6))])
for t_,n_ in (('950','Reino da Itália (Berengário II)'),('951','Reino da Itália (Oto I)'),('952-960','Reino da Itália (Berengário II)'),('961','Reino da Itália (Oto I)')):
    corta(t_,'ITA CHE',ITC,n_,[GER]+CAN+(BAV if t_ in('950','951') else []))
for n in CAN: corta('962-974','ITA',None,'Terras dos Canossa (Adalberto Atto)',[n])
corta('950-969','ITA',None,'Marca da Toscana (Huberto)',TOC); corta('970-974','ITA',None,'Marca da Toscana (Hugo)',TOC)
# Baviera com a Caríntia; o leste do Enns dos húngaros até a batalha do Lech (955); a marca da Estíria só aparece c. 970; Meissen na marca de Gero até a morte dele (965)
for n in BAV: ren('950-954',n,'Ducado da Baviera (Henrique I)'); ren('955-974',n,'Ducado da Baviera (Henrique II, o Briguento)')
for n in MOR: corta('950-954',quem(n),None,HUF,[n]); corta('955-969',quem(n),None,'Marca Oriental (Ducado da Baviera)',[n]); ren('970-974',n,'Marca Oriental (Burcardo)')
for n in STI: corta('950-954',quem(n),None,HUF,[n]); corta('955-969',quem(n),None,'Ducado da Baviera (Henrique II, o Briguento)',[n])
for n in MEI: corta('950-961',quem(n),None,GER,[n]); corta('962-964',quem(n),None,REI,[n]); ren('965-974',n,'Marca de Meissen (Wigberto)')
seq('Obotritas',('950-954','Obotritas (Nako e Stoignew)'),('955-965','Obotritas (Nako)'),('966-974','Obotritas (Mstivoj)'))
# --- Boêmia, Polônia e Rus: a Silésia e a Pequena Polônia tribais e a Morávia dos húngaros até 955; Mieszko conhecido desde c. 960; Olga regente até c. 962, Sviatoslav até março de 972; Vladimir em Novgorod desde 970; os cázaros até a queda de Itil (c. 969)
BOE=um('Ducado da Boêmia'); P1=um('Polônia (Mieszko')
corta('950-954','POL',adm('POL','Lower Silesian','Opole','Silesian'),'Silésia (tribos eslavas)',[BOE]); corta('950-954','POL',None,'Vistulanos',[BOE])
corta('950-954','CZE SVK AUT',box(16.2,48.5,19,50.2).intersection(unary_union([adm('CZE','Jihomoravský','Olomoucký','Zlínský','Moravskoslezský')]).buffer(.02)),HUF,[BOE])
corta('950-959',quem(P1),None,'Polanos e outras tribos eslavas',[P1])
YAR=um('Rus de Kiev'); NVG=um('Novgorod (Vladimir')
OLG='Rus de Kiev (Olga, regente de Sviatoslav)'; SVI='Rus de Kiev (Sviatoslav I)'
corta('950-961',quem(NVG),None,OLG,[NVG]); corta('962-969',quem(NVG),None,SVI,[NVG])
ren('950-961',YAR,OLG); ren('962-971',YAR,SVI)
KHZ=cl('Khazaria',960); CZR='Canato Cázaro'; BOS=um('Khazares do Bósforo')
corta('950-967','RUS UKR KAZ',KHZ.difference(NE['UKR'].difference(box(33,44,40.5,47.2))),CZR,None); ren('950-967',BOS,CZR)
# --- Hungria, Croácia e Bálcãs (as zonas repartem o resto)
ren('950-954',HU_,'Principado da Hungria (Fajsz)'); ren('955-971',HU_,HUN); ren('972-974',HU_,'Principado da Hungria (Géza)')
# --- Sul da Itália: Landolfo II até 961, Pandolfo Cabeça de Ferro depois; Gisolfo I em Salerno
corta('950-960','ITA',None,'Cápua e Benevento (Landolfo II)',PFE); corta('961-974','ITA',None,'Cápua e Benevento (Pandolfo Cabeça de Ferro)',PFE); corta(T,'ITA',None,'Principado de Salerno (Gisolfo I)',SAL)
# --- Roma de Alberico II, príncipe dos romanos, até agosto de 954
for n in T_('Estados Papais'): corta('950-953',quem(n),None,'Roma (Alberico II, príncipe dos romanos)',[n])
# --- Creta dos árabes até março de 961; Chipre dividido até 965
corta('950-960','GRC',box(23.4,34.7,26.4,35.8),'Emirado de Creta',[BIZ]); corta('950-964','CYP CYN GBR',box(32,34.4,34.8,35.8),'Chipre (condomínio bizantino e árabe)',None)
# --- Ibéria: Castela no reino de Leão até c. 961; os reis
LEO=um('Reino de Leão'); GAS=um('Condado de Castela'); SA3=um('Reino de Pamplona')
R3=(('950','Reino de Leão (Ramiro II)'),('951-955','Reino de Leão (Ordonho III)'),('956-957','Reino de Leão (Sancho I)'),('958-959','Reino de Leão (Ordonho IV)'),('960-965','Reino de Leão (Sancho I)'),('966-974','Reino de Leão (Ramiro III)'))
for t_,n_ in R3:
    corta(t_,quem(LEO),None,n_,[LEO])
    if t_[:3]=='950' or t_ in('951-955','956-957','958-959'): corta(t_,'ESP',None,n_,[GAS])
corta('960','ESP',None,'Reino de Leão (Sancho I)',[GAS]); corta('961-969','ESP',None,'Condado de Castela (Fernán González)',[GAS]); corta('970-974','ESP',None,'Condado de Castela (García Fernández)',[GAS])
corta('950-969','ESP',None,'Reino de Pamplona (García Sánchez I)',[SA3])
# --- Ilhas Britânicas e Norte: o reino de York até 954; Edgar ao norte do Tâmisa em 957 e 958; Edimburgo inglesa até c. 960
IN_=um('Reino da Inglaterra')
YRK=cl('Danelaw',950).intersection(box(-3.2,53.2,.3,54.9))
corta('950-954',quem(IN_),None,'Reino da Inglaterra (Eadred)',[IN_]); corta('955-958',quem(IN_),None,'Reino da Inglaterra (Eadwig)',[IN_]); corta('959-974',quem(IN_),None,'Reino da Inglaterra (Edgar)',[IN_])
corta('950-951','GBR',YRK,'Reino de York (Olavo Cuaran)',['Reino da Inglaterra (Eadred)']); corta('952-953','GBR',YRK,'Reino de York (Érico Machado Sangrento)',['Reino da Inglaterra (Eadred)'])
TAM=[(1.6,51.52),(.75,51.49),(.45,51.46),(.2,51.48),(0,51.5),(-.12,51.505),(-.3,51.47),(-.33,51.4),(-.5,51.42),(-.61,51.49),(-.75,51.55),(-.9,51.54),(-.97,51.46),(-1.1,51.5),(-1.13,51.6),(-1.28,51.67),(-1.33,51.75),(-1.45,51.71),(-1.7,51.69),(-1.95,51.65),(-2.2,51.62),(-2.35,51.5),(-2.7,51.5),(-3.2,51.3),(-6.6,51.1),(-6.6,49.5),(1.6,49.5)]; SUL_=Polygon(TAM)   # o Tâmisa e o Avon de Bristol
corta('957-958','GBR',NE['GBR'].difference(SUL_),'Mércia e Nortúmbria (Edgar)',['Reino da Inglaterra (Eadwig)'])
ESC=um('Reino da Escócia'); LOT=adm('GBR','Edinburgh','West Lothian','Midlothian','East Lothian')
corta('950-954','GBR',LOT,'Reino da Inglaterra (Eadred)',[ESC]); corta('955-956','GBR',LOT,'Reino da Inglaterra (Eadwig)',[ESC]); corta('957-958','GBR',LOT,'Mércia e Nortúmbria (Edgar)',[ESC]); corta('959','GBR',LOT,'Reino da Inglaterra (Edgar)',[ESC])
NO_=um('Noruega (Haakon','Reino da Noruega'); ren('950-960',NO_,'Reino da Noruega (Haakon, o Bom)'); ren('961-969',NO_,'Reino da Noruega (Haroldo Manto-Cinzento)')
# --- Síria e Egito: Sayf al-Dawla até 967, o filho até Carquia tomar Alepo (968); os ikhshídidas até julho de 969; a Síria do sul dos carmatas de 971 a 973; os fatímidas
ALP=T_('Alepo'); DAM=T_('Damasco'); FAT=um('Califado Fatímida'); IKH='Egito (Ikhshídidas)'
for n in ALP: corta('950-966',quem(n),None,'Alepo (Sayf al-Dawla)',[n]); corta('967',quem(n),None,"Alepo (Sa'd al-Dawla)",[n]); corta('968-974',quem(n),None,'Alepo (Carquia e Bakjur)',[n])
SIR='SYR LBN ISR PSX JOR PSE'
corta('950-968',' '.join(a for a in quem(FAT).split() if a in('EGY','SYR','LBN','ISR','PSX','JOR','SAU','SDN','PSE')),None,IKH,[FAT]); corta('950-968',' '.join(quem(n) for n in DAM),None,IKH,DAM)
corta('969',SIR,None,IKH,[FAT]+DAM); corta('970',SIR,None,FAT,DAM); corta('971-973',SIR,None,'Síria (carmatas)',[FAT]+DAM); corta('974',SIR,None,FAT,DAM)
# --- Geórgia
for n in T_('Reino da Abecásia'): ren('950-956',n,'Reino da Abecásia (Jorge II)'); ren('957-966',n,'Reino da Abecásia (Leão III)'); ren('967-974',n,'Reino da Abecásia (Demétrio III)')
# --- Vietnã dos Ngô até 965, dos doze senhores até 967, dos Đinh depois
VI=um('Đại Cồ Việt'); ren('950-964',VI,'Vietnã (dinastia Ngô)'); ren('965-967',VI,'Vietnã (doze senhores da guerra)')
# --- Iraque dos búyidas
BUJ=T_('Iraque (búyida')
for n in BUJ: corta('950-966',quem(n),None,'Iraque (búyida Mu\'izz al-Dawla)',[n]); corta('967-974',quem(n),None,'Iraque (búyida Izz al-Dawla)',[n])
# --- Flandres (a parte da Bélgica e do norte da França não vem das zonas)
rt('950-964','Condado de Flandres','Condado de Flandres (Arnulfo I)'); rt('965-974','Condado de Flandres','Condado de Flandres (Arnulfo II)')
exec(open('africa74.py').read())
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0] in '?*': print('SEM NOME',y,a,n)
