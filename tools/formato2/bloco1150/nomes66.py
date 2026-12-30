# Correções dos nomes por peça, 1150-1174. A divisão parte da de 1175 já corrigida (bloco 1175-1199) e muda só o que era diferente.
# Datas em 31/dez; artigos citados em docs/decisoes/2026-12-23-bloco-1150-1174.md.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Brandemburgo-Prússia'
T='1150-1174'; COI='Índia (Companhia Inglesa das Índias Orientais)'; NADA=None   # NADA: fica o mapa do app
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
def quem(n,ano=1175): return ' '.join(a for a in divide(ano) if a!='Z' and any(x==n for x,_,_ in divide(ano)[a]))   # países em que o nome aparece
def pt(f,txt):
    '''"lon lat;lon lat" -> pontos da facção f'''
    return [(*map(float,q.split()),f) for q in txt.split(';')]
bola=lambda x,y,r:Point(x,y).buffer(r); REI='Sacro Império Romano'
def km(n,g): print(n,'km²',round(km2(g))); return g
d65(T,' '.join(a for a in divide(1175) if a!='Z'))
RFE='Reino da França'; ESPA='Espanha'; RDN='República das Duas Nações'; DSA='Ducado de Saboia'; VEN='República de Veneza'; CZA='Czarado da Rússia'; NLS='República das Sete Províncias Unidas'; PIN='Povos indígenas do interior da América do Norte'; SUE='Suécia'; DNO='Dinamarca-Noruega'
MOG='Império Mogol'; RAJ0='Reinos rajputes (vassalos do Império Mogol)'; RAJ='Reinos rajputes (tributários dos maratas)'; BG0='Nababado de Bengala'; PER='Pérsia'; PBE='Países Baixos Espanhóis'; SAX='Eleitorado da Saxônia'; PBH='Países Baixos dos Habsburgo'; SOVI='Antiga Confederação Suíça'; SOF='Saboia (ocupação francesa)'; EPA='Estados Papais'
GDL,POL_='Grão-Ducado da Lituânia','Reino da Polônia'; RJP='Reinos rajputes (Mewar, Marwar, Amber e outros)'; MOI='Império Suri'
def ren(t,de,novo,paises=None):
    """troca o nome em todos os países onde ele aparece em 1175"""
    p=' '.join(paises) if isinstance(paises,list) else paises or quem(de)
    if not p: print('SEM EFEITO',t,de,'(não existe em 1175)'); return
    corta(t,p,None,novo,[de])
GPM='Grão-Principado de Moscou'
def tem(ini,ano=1175): return sorted({n for a in divide(ano) if a!='Z' for n,_,_ in divide(ano)[a] if n and n.startswith(ini)})   # nomes de 1175 que começam assim
def novo(nome,ano,*p):
    """a forma do OHM já repartida ou, se o país não a tem, a forma inteira"""
    try: return ohm(nome,ano,*p).buffer(.01)
    except AssertionError: return unary_union([r['g'] for r in OH.values() if r['n']==nome and r['y0']<=ano<=r['y1']]).buffer(.01)
def em(cc,*q): return NE[cc].intersection(unary_union([bola(*p) for p in q]))
def um(ini,*alt):
    """o primeiro nome de 1175 que começa assim"""
    for q in (ini,)+alt:
        l=tem(q)
        if l: return l[0]
    print('NOME NÃO ACHADO',ini); return ini
HOO='Horda de Ouro'; BIZ='Império Bizantino'; NIC='Império de Niceia'; T_=lambda *p: sorted({n for q in p for n in tem(q)})   # todos os nomes de 1175 que começam assim
def rt(t,p,novo_):
    """troca o nome de tudo o que em 1175 começa por p"""
    for n in T_(*([p] if isinstance(p,str) else p)): ren(t,n,novo_)
def seq(p,*l):
    """uma lista de (anos, nome) para tudo o que em 1175 começa por p"""
    for t,n in l: rt(t,p,n)
IMG='Império Mongol'; CHA='Canato de Chagatai'; MAM='Sultanato Mameluco'; CUM='Cumânia (confederação cumana)'; ALM='Califado Almóada'
SIB='Povos da Sibéria (evenques, iacutos, samoiedos e outros)'; TRB='Tribos da Mongólia (mongóis, queraítas, naimanes, merquites e tártaros)'; QKH='Kara Khitai (Liao Ocidental)'; KUH='Kara Khitai (Kuchlug)'
# --- China, Coreia, Tibete, estepe: como em 1175 (fronteira Jin-Song de 1141 e 1164 estável); a Bulgária, a Valáquia e a Grécia como em 1175 (bizantinas e cumanas)
# --- França: Bretanha de Odon de Porhoët e de Conan IV até 1166; Provença dos barceloneses; Franco-Condado de Beatriz, casada com Barbarossa em junho de 1156
BRT=um('Ducado da Bretanha'); ren('1150-1155',BRT,'Ducado da Bretanha (Odon de Porhoët)'); ren('1156-1165',BRT,'Ducado da Bretanha (Conan IV)')
PRV=um('Condado da Provença'); [ren(t,PRV,'Condado da Provença ('+n+')') for t,n in (('1150-1165','Raimundo Berengário II'),('1166','Dulce II'),('1167-1172','Afonso II de Aragão'))]
seq('Condado de Flandres',('1150-1167','Condado de Flandres (Teodorico da Alsácia)')); seq('Franco-Condado',('1150-1155','Franco-Condado (Beatriz I)'))
# --- Império: a Baviera de Henrique Jasomirgott até setembro de 1156 e a Áustria marca até o mesmo mês; Boêmia reino de Vladislau II de 1158 a 1172; Meissen de Conrado até novembro de 1156
seq('Ducado da Baviera',('1150-1155','Ducado da Baviera (Henrique Jasomirgott)')); seq('Ducado da Boêmia',('1158-1172','Reino da Boêmia (Vladislau II)'))
seq('Ducado da Áustria',('1150-1155','Marca da Áustria (Henrique Jasomirgott)')); seq('Marca da Estíria',('1150-1163','Marca da Estíria (Otacar III)')); seq('Marca de Meissen',('1150-1155','Marca de Meissen (Conrado)'))
# Henrique, o Leão: a Saxônia; os obotritas de Niklot até agosto de 1160, tomados pelo duque e devolvidos em parte a Pribislau em 1167; a Marca do Norte vira Brandemburgo em junho de 1157; Rügen independente até a conquista dinamarquesa de junho de 1168
OBO=adm('DEU','Mecklenburg-Vorpommern').intersection(box(10.6,53.1,12.9,54.35)); corta('1150-1159','DEU',OBO,'Obotritas (Niklot)',None); corta('1160-1166','DEU',OBO,'Terras obotritas (ocupação de Henrique, o Leão)',None); corta('1167-1174','DEU',OBO,'Mecklemburgo (Pribislau, vassalo da Saxônia)',None)
corta('1150-1167','DEU',adm('DEU','Mecklenburg-Vorpommern').intersection(box(12.4,54.05,13.95,54.75)).difference(box(13.6,53.9,14.3,54.2)),'Rügen (ranis)',None)
# (o ducado da Saxônia não aparece à parte, como em 1175: não há linha certa entre as terras dele e as dos bispos e condes)
[ren('1150-1156',n,'Marca do Norte (Alberto, o Urso)') for n in T_('Marca de Brandemb')]; [ren('1157-1169',n,'Marca de Brandemburgo (Alberto, o Urso)') for n in T_('Marca de Brandemb')]; [ren('1170-1174',n,'Marca de Brandemburgo (Otão I)') for n in T_('Marca de Brandemb')]
# a Silésia volta aos filhos de Ladislau, o Exilado, em 1163
[ren('1150-1162',n,'Polônia (Boleslau IV, o Crespo)') for n in T_('Silésia','Ducados da Silésia','Ducados de Świdnica','Ducado da Silésia','Ducado de Bres','Baixa Silésia','Alta Silésia')]
# --- Itália: Rogério II até fevereiro de 1154, Guilherme I até maio de 1166
seq('Reino da Sicília',('1150-1153','Reino da Sicília (Rogério II)'),('1154-1165','Reino da Sicília (Guilherme I)'))
# --- Ibéria: Castela e Leão de Afonso VII até agosto de 1157; Logroño e a Rioja de Navarra de 1163 a 1176; almorávidas em Granada até 1155; Almería e Jaén cristãs até 1157; Valência e Múrcia de Ibn Mardanish; Alcácer do Sal tomada em junho de 1158, Évora em setembro de 1165; Teruel em 1171
e_=lambda *n:adm('ESP',*n); CAS=um('Reino de Castela'); LEO=um('Reino de Leão'); NAV=um('Reino de Navarra'); POR=um('Reino de Portugal'); LCA='Leão e Castela (Afonso VII)'; IMD='Múrcia e Valência (Ibn Mardanish)'; ALM=um('Califado Almóada')
ren('1150-1156',CAS,LCA); ren('1150-1156',LEO,LCA)
corta('1163-1174','ESP',e_('La Rioja').intersection(box(-3.2,42.1,-1.6,42.7)),NAV,None); ren('1150-1161',NAV,'Reino de Pamplona')
corta('1166-1173','ESP',bola(-6.75,39.6,.4).intersection(NE['ESP']),LEO,[ALM])
corta('1150-1156','ESP',e_('Jaén').union(bola(-2.46,36.9,.45).intersection(NE['ESP'])),LCA,None); corta('1150-1154','ESP',e_('Granada'),'Granada (almorávidas)',None)
corta('1159-1168','ESP',e_('Jaén'),IMD,None); corta('1150-1171','ESP',e_('Murcia','Alicante','Albacete','Cuenca'),IMD,[ALM]); corta('1150-1170','ESP',e_('Valencia','Castellón','Teruel'),IMD,[ALM]); corta('1150-1170','ESP',bola(-1.1,40.34,.35),IMD,None)
corta('1150-1152','ESP',e_('Málaga'),'Málaga (Banu Hassun)',[ALM]); corta('1150','ESP',e_('Badajoz'),'Badajoz (Banu Wazir e outros)',[ALM]); corta('1150','PRT',adm('PRT','Beja','Faro'),'Mértola e Silves (Ibn Qasi)',None)
corta('1150-1157','PRT',adm('PRT','Setúbal').intersection(box(-9,37.8,-8,38.45)),ALM,None); corta('1150-1164','PRT',adm('PRT','Évora','Portalegre'),ALM,None); corta('1151-1164','PRT',adm('PRT','Beja'),ALM,None)
# --- Ilhas Britânicas: a Inglaterra de Estêvão até outubro de 1154; Cumbria e Nortúmbria do rei dos escoceses até 1157; a Irlanda sem ingleses até a tomada de Wexford, Waterford e Dublin (1169-1170); Meath dado a Hugh de Lacy em março de 1172
ING=um('Reino da Inglaterra'); ESC=um('Reino da Escócia'); IRG='Reinos gaélicos da Irlanda'; IRE=adm('IRL',*[]) if 0 else NE['IRL']; NIR=NE['GBR'].intersection(box(-8.3,54.0,-5.4,55.35)).difference(box(-5.9,55.2,-5.0,55.9))
ren('1150-1153',ING,'Reino da Inglaterra (Estêvão)'); corta('1150-1156','GBR',adm('GBR','Cumbria','Northumberland'),ESC,None)
corta('1150-1168','IRL',IRE,IRG,None); corta('1150-1174','GBR',NIR,IRG,None); corta('1150-1169','IRL',bola(-6.3,53.38,.22),'Reino de Dublin',None)
corta('1169','IRL',bola(-6.6,52.35,.3),'Leinster (Diarmait e os normandos)',None); corta('1170','IRL',bola(-6.6,52.6,.62).union(bola(-6.3,53.38,.22)).union(bola(-7.1,52.25,.2)),'Leinster (Diarmait e os normandos)',None)
corta('1169-1174','IRL',IRE.intersection(Polygon([(-10.8,51.3),(-8.6,51.3),(-8.2,52.0),(-7.9,52.6),(-8.0,53.3),(-7.9,54.0),(-7.2,54.2),(-7.0,55.5),(-10.8,55.5)])),IRG,None); corta('1169-1171','IRL',IRE.intersection(box(-8.0,53.35,-6.55,54.2)),IRG,None)
corta('1150-1159','GBR',adm('GBR','Dumfries and Galloway').intersection(box(-5.3,54.5,-4.0,55.2)),'Galloway (Fergus)',[ESC])   # tomada por Malcolm IV em 1160
# --- Rússia: Yuri Dolgoruki em Rostov-Suzdal até maio de 1157; Kiev e a Volínia são zonas
RSU=box(34.5,54.3,48.5,62.5); RS_=T_('Grão-Principado de Moscou','Principado de Rostov','Principado de Suzdal','Principado de Yaroslavl'); corta('1150-1156','RUS',RSU,'Rostov e Suzdal (Yuri Dolgoruki)',RS_)
# --- Chipre, Creta, Bulgária: bizantinas como em 1175
# --- Levante e Egito: os fatímidas até setembro de 1171, Saladino em nome de Nur al-Din até maio de 1174; Damasco dos búridas até abril de 1154; Ascalão fatímida até agosto de 1153; Banias franca até outubro de 1164; Áqaba franca até dezembro de 1170; Alepo, Homs e Hama de Nur al-Din
SLD=um('Sultanato Aiúbida (Saladino)'); NUR='Império Zênguida (Nur al-Din)'; FAT='Califado Fatímida'; REJ=um('Reino de Jerusalém'); LEV='SYR JOR LBN PSX ISR'; HOM=bola(36.7,34.73,.45).union(bola(36.75,35.13,.4)).intersection(NE['SYR'])
corta('1150-1170','EGY LBY SDN SAU',None,FAT,[SLD]); corta('1171-1173','EGY LBY SDN SAU',None,'Egito (Saladino, em nome de Nur al-Din)',[SLD])
corta('1150-1153',LEV,None,'Emirado de Damasco (búridas)',[SLD]); corta('1154-1173',LEV,None,NUR,[SLD]); corta('1150-1153','SYR',HOM,NUR,None)
[ren('1150-1173',n,NUR) for n in T_('Alepo (zênguidas)','Aiúbidas de Alepo')]
corta('1150-1152','PSX ISR',bola(34.57,31.67,.14).intersection(NE['ISR'].union(NE['PSX'])),FAT,None); corta('1150-1163','SYR ISR LBN',bola(35.69,33.25,.09),REJ,None); corta('1150-1169','JOR ISR',bola(34.98,29.55,.1),REJ,None)
corta('1150-1156','SYR',bola(36.57,35.27,.08).intersection(NE['SYR']),'Xaizar (Banu Munqidh)',None)   # até o terremoto de agosto de 1157
# --- Maldivas: budistas até a conversão do rei em 1153
ren('1150-1152',um('Sultanato das Maldivas','Maldivas'),'Reino das Maldivas (budista)')
# --- Quirguizes, carlucos, Mongólia, Sibéria: como em 1175
exec(open('africa66.py').read())
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0] in '?*': print('SEM NOME',y,a,n)
