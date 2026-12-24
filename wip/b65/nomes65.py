# Correções dos nomes por peça, 1175-1199. A divisão parte da de 1200 já corrigida (bloco 1200-1224) e muda só o que era diferente.
# Datas em 31/dez; artigos citados em docs/decisoes/2026-12-23-bloco-1175-1199.md.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Brandemburgo-Prússia'
T='1175-1199'; COI='Índia (Companhia Inglesa das Índias Orientais)'; NADA=None   # NADA: fica o mapa do app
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
def quem(n,ano=1200): return ' '.join(a for a in divide(ano) if a!='Z' and any(x==n for x,_,_ in divide(ano)[a]))   # países em que o nome aparece
def pt(f,txt):
    '''"lon lat;lon lat" -> pontos da facção f'''
    return [(*map(float,q.split()),f) for q in txt.split(';')]
bola=lambda x,y,r:Point(x,y).buffer(r); REI='Sacro Império Romano'
def km(n,g): print(n,'km²',round(km2(g))); return g
d64(T,' '.join(a for a in divide(1200) if a!='Z'))
RFE='Reino da França'; ESPA='Espanha'; RDN='República das Duas Nações'; DSA='Ducado de Saboia'; VEN='República de Veneza'; CZA='Czarado da Rússia'; NLS='República das Sete Províncias Unidas'; PIN='Povos indígenas do interior da América do Norte'; SUE='Suécia'; DNO='Dinamarca-Noruega'
MOG='Império Mogol'; RAJ0='Reinos rajputes (vassalos do Império Mogol)'; RAJ='Reinos rajputes (tributários dos maratas)'; BG0='Nababado de Bengala'; PER='Pérsia'; PBE='Países Baixos Espanhóis'; SAX='Eleitorado da Saxônia'; PBH='Países Baixos dos Habsburgo'; SOVI='Antiga Confederação Suíça'; SOF='Saboia (ocupação francesa)'; EPA='Estados Papais'
GDL,POL_='Grão-Ducado da Lituânia','Reino da Polônia'; RJP='Reinos rajputes (Mewar, Marwar, Amber e outros)'; MOI='Império Suri'
def ren(t,de,novo,paises=None):
    """troca o nome em todos os países onde ele aparece em 1200"""
    p=' '.join(paises) if isinstance(paises,list) else paises or quem(de)
    if not p: print('SEM EFEITO',t,de,'(não existe em 1200)'); return
    corta(t,p,None,novo,[de])
GPM='Grão-Principado de Moscou'
def tem(ini,ano=1200): return sorted({n for a in divide(ano) if a!='Z' for n,_,_ in divide(ano)[a] if n and n.startswith(ini)})   # nomes de 1200 que começam assim
def novo(nome,ano,*p):
    """a forma do OHM já repartida ou, se o país não a tem, a forma inteira"""
    try: return ohm(nome,ano,*p).buffer(.01)
    except AssertionError: return unary_union([r['g'] for r in OH.values() if r['n']==nome and r['y0']<=ano<=r['y1']]).buffer(.01)
def em(cc,*q): return NE[cc].intersection(unary_union([bola(*p) for p in q]))
def um(ini,*alt):
    """o primeiro nome de 1200 que começa assim"""
    for q in (ini,)+alt:
        l=tem(q)
        if l: return l[0]
    print('NOME NÃO ACHADO',ini); return ini
HOO='Horda de Ouro'; BIZ='Império Bizantino'; NIC='Império de Niceia'; T_=lambda *p: sorted({n for q in p for n in tem(q)})   # todos os nomes de 1200 que começam assim
def rt(t,p,novo_):
    """troca o nome de tudo o que em 1200 começa por p"""
    for n in T_(*([p] if isinstance(p,str) else p)): ren(t,n,novo_)
def seq(p,*l):
    """uma lista de (anos, nome) para tudo o que em 1200 começa por p"""
    for t,n in l: rt(t,p,n)
IMG='Império Mongol'; CHA='Canato de Chagatai'; MAM='Sultanato Mameluco'; CUM='Cumânia (confederação cumana)'; ALM='Califado Almóada'
SIB='Povos da Sibéria (evenques, iacutos, samoiedos e outros)'; TRB='Tribos da Mongólia (mongóis, queraítas, naimanes, merquites e tártaros)'; QKH='Kara Khitai (Liao Ocidental)'; KUH='Kara Khitai (Kuchlug)'
# --- China: Jin, Song, Xia, Kara Khitai e Qocho como em 1200 (fronteira de 1141 e 1164 estável)
# --- Estepe e Crimeia bizantina: como em 1200. O nordeste da Moldávia e a Valáquia cumanas até a fundação da Bulgária
# --- França: Toulouse de Raimundo V até o fim de 1194; Bretanha de Constança; Provença de três irmãos de Barcelona; Flandres de Filipe da Alsácia até o cerco de Acre (junho de 1191) e do cunhado Balduíno VIII; Franco-Condado de Barbarossa e do filho Otão
TO6='Condado de Toulouse (Raimundo VI)'; ren('1175-1193',TO6,'Condado de Toulouse (Raimundo V)')
seq('Ducado da Bretanha',('1175-1180','Ducado da Bretanha (sob Henrique II da Inglaterra)'),('1181-1185','Ducado da Bretanha (Godofredo II)'),('1186-1195','Ducado da Bretanha (Constança)'))
seq('Condado da Provença',('1175-1180','Condado da Provença (Raimundo Berengário III)'),('1181-1184','Condado da Provença (Sancho)'))
seq('Condado de Flandres',('1175-1190','Condado de Flandres (Filipe da Alsácia)'),('1191-1193','Condado de Flandres (Balduíno VIII)'))
seq('Franco-Condado',('1175-1189','Franco-Condado (Frederico Barbarossa)'),('1190-1199','Franco-Condado (Otão I)')); seq('Condado de Luxemburgo',('1175-1195','Condado de Luxemburgo (Henrique, o Cego)'),('1196','Condado de Luxemburgo (Otão da Borgonha)'))
# --- Império: a Baviera de Henrique, o Leão, até 1180; Otão I e Luís I de Wittelsbach; a Boêmia ducado até 1198; a Estíria dos Otacar, ducado em 1180 e dos Babenberg desde maio de 1192; Áustria e Estíria separadas de 1195 a 1198; Meissen tomada pelo imperador de 1195 a 1197
seq('Ducado da Baviera',('1175-1179','Ducado da Baviera (Henrique, o Leão)'),('1180-1182','Ducado da Baviera (Otão I)')); seq('Reino da Boêmia',('1175-1197','Ducado da Boêmia'))
AE6=um('Áustria e Estíria (Leopoldo VI)','Áustria e Estíria'); STY=adm('AUT','Steiermark').union(NE['SVN'])
corta('1175-1179','AUT SVN',STY,'Marca da Estíria (Otacar IV)',[AE6]); corta('1180-1191','AUT SVN',STY,'Ducado da Estíria (Otacar IV)',[AE6]); corta('1194-1197','AUT SVN',STY,'Ducado da Estíria (Leopoldo VI)',[AE6])
ren('1175-1176',AE6,'Ducado da Áustria (Henrique II)'); ren('1177-1191',AE6,'Ducado da Áustria (Leopoldo V)'); ren('1192-1193',AE6,'Áustria e Estíria (Leopoldo V)'); ren('1194-1197',AE6,'Ducado da Áustria (Frederico I)')
seq('Marca de Meissen',('1175-1189','Marca de Meissen (Otão, o Rico)'),('1190-1194','Marca de Meissen (Alberto I)'),('1195-1197','Marca de Meissen (sob o imperador)'))
# --- Itália: Sicília de Guilherme II (até novembro de 1189), Tancredo (até fevereiro de 1194), Henrique VI (até setembro de 1197) e Constança (até novembro de 1198); Spoleto e Ancona imperiais até 1198
seq('Reino da Sicília',('1175-1188','Reino da Sicília (Guilherme II)'),('1189-1193','Reino da Sicília (Tancredo)'),('1194-1196','Reino da Sicília (Henrique VI)'),('1197','Reino da Sicília (Constança)'))
corta('1175-1197','ITA',adm('ITA','Perugia','Terni','Ancona','Pesaro e Urbino','Macerata','Ascoli Piceno','Fermo'),REI,['Estados Papais'])
# --- Ibéria: Cuenca até setembro de 1177; Calatrava castelhana até Alarcos (julho de 1195); Álava e Guipúzcoa navarras até 1200; Alcácer do Sal portuguesa até 1191; Silves em 1189-1191
e_=lambda *n:adm('ESP',*n); CAS=um('Reino de Castela'); NAV=um('Reino de Navarra'); POR=um('Reino de Portugal')
corta('1175-1176','ESP',e_('Cuenca'),ALM,None); corta('1175-1194','ESP',e_('Ciudad Real'),CAS,None); corta('1175-1199','ESP',e_('Álava','Gipuzkoa'),NAV,None)
corta('1175-1190','PRT',adm('PRT','Setúbal').intersection(box(-9,37.8,-8,38.45)),POR,None); corta('1189-1190','PRT',adm('PRT','Faro').intersection(box(-9.1,36.9,-8.15,37.45)),POR,None)
# --- Norte: Jämtland independente até a batalha de Storsjön (1178)
corta('1175-1177','SWE',adm('SWE','Jämtland'),'Jämtland',None)
# --- Rússia: Volínia e Galícia são zonas. Riazã como em 1200
# --- Bálcãs: a Bulgária bizantina até a revolta de Pedro e Asen (outono de 1185); Varna bizantina até março de 1201; Sofia e o Struma búlgaros desde 1195; o Epiro, a Macedônia e a Grécia bizantinos; Dobromir Crisos em Prosek desde 1197; Cefalônia e Zacinto de Margaritone desde 1185
BUK=(('1185-1195','Império Búlgaro (Pedro e Asen)'),('1196','Império Búlgaro (Pedro)')); BKA=um('Império Búlgaro (Kaloyan)','Império Búlgaro'); MBG=NE['BGR'].union(NE['MKD']).union(NE['GRC']).union(NE['SRB']); DOB=NE['ROU'].intersection(box(27.6,43.6,29.8,45.3))
corta('1175-1184','ROU MDA UKR',NE['ROU'].union(NE['MDA']).union(NE['UKR']).difference(DOB),CUM,[BKA]); ren('1175-1184',BKA,BIZ); [ren(t,BKA,n) for t,n in BUK]
corta('1185-1199','BGR',bola(27.85,43.2,.28),BIZ,None); corta('1185-1194','BGR',NE['BGR'].intersection(box(22.2,41.9,24.0,42.95)),BIZ,None)
corta('1197-1199','MKD',NE['MKD'].intersection(box(21.7,41.0,23.1,41.75)),'Prosek (Dobromir Crisos)',None)
corta('1175-1184','GRC',bola(20.6,38.25,.35).union(bola(20.8,37.8,.25)),BIZ,None); corta('1185-1193','GRC',bola(20.6,38.25,.35).union(bola(20.8,37.8,.25)),'Cefalônia e Zacinto (Margaritone, vassalo da Sicília)',None)
corta('1185','GRC',NE['GRC'].intersection(box(19.3,39.3,20.15,39.95)),'Reino da Sicília (Guilherme II)',None)
# --- Chipre: Isaac Comneno desde 1185; Ricardo e os templários em 1191; Guido e Amalrico de Lusignan, rei só em 1197
CYP=um('Reino de Chipre','Chipre'); CY_=' '.join(a for a in divide(1200) if a!='Z' and any(n==CYP for n,_,_ in divide(1200)[a]))
ren('1175-1184',CYP,BIZ); ren('1185-1190',CYP,'Chipre (Isaac Comneno)'); ren('1191',CYP,'Chipre (Ordem do Templo)'); ren('1192-1196',CYP,'Senhorio de Chipre (Lusignan)')
# --- Levante: Saladino no Egito, em Damasco, Homs e Hama desde 1174, em Alepo desde junho de 1183; a partilha entre os filhos em março de 1193; Damasco de al-Adil desde julho de 1196; Egito de al-Mansur até fevereiro de 1200
AAD='Sultanato Aiúbida (Al-Adil)'; SLD='Sultanato Aiúbida (Saladino)'; LEV='SYR JOR LBN PSX ISR'; SYJ=NE['SYR'].intersection(box(38.2,34.6,42.5,37.4)); ALE='Aiúbidas de Alepo'
corta('1175-1192','EGY LBY SDN SAU',None,SLD,[AAD]); corta('1193-1197','EGY LBY SDN SAU',None,'Egito aiúbida (Al-Aziz Uthman)',[AAD]); corta('1198-1199','EGY LBY SDN SAU',None,'Egito aiúbida (Al-Mansur Muhammad)',[AAD])
corta('1175-1181','SYR',SYJ,'Mosul (zênguidas)',[AAD]); corta('1175-1192',LEV,None,SLD,[AAD,'Homs (aiúbidas)','Hama (aiúbidas)']); corta('1193-1195',LEV,NE['SYR'].difference(SYJ).union(NE['JOR']).union(NE['LBN']).union(NE['PSX']).union(NE['ISR']),'Aiúbidas de Damasco (Al-Afdal)',[AAD])
[ren('1175-1182',n,'Alepo (zênguidas)') for n in T_(ALE)]; [ren('1183-1192',n,SLD) for n in T_(ALE)]
# os francos: o reino inteiro até Hattin (julho de 1187); em 31/dez de 1187 só Tiro e os castelos de Kerak e Montréal; Montréal até maio de 1189; Acre em julho de 1191, o litoral até Jafa em 1191-1192; Beirute só em 1197, ano em que Jafa caiu; Latakia até julho de 1188; Biblos de 1187 a 1197
REJ=um('Reino de Jerusalém'); TRP=um('Condado de Trípoli'); ANT=um('Principado de Antioquia'); RJ=cl('Kingdom of Jerusalem',1180).buffer(.02); lit=lambda *q:unary_union([bola(*p) for p in q])
corta('1175-1186','ISR PSX LBN JOR',RJ.intersection(unary_union([NE[a] for a in 'ISR PSX LBN JOR'.split()])).difference(cl('County of Tripoli',1180)),'Reino de Jerusalém',None); corta('1175-1186','LBN SYR',cl('County of Tripoli',1180).buffer(.02),TRP,None); corta('1175-1187','SYR',bola(35.79,35.52,.14),ANT,None)
TIR=lit((35.2,33.27,.12)); corta('1187-1190','ISR LBN PSX',None,SLD,[REJ]); corta('1187-1190','LBN',TIR,'Reino de Jerusalém (Tiro)',None); corta('1187','JOR',lit((35.7,31.18,.1)),'Reino de Jerusalém (Tiro)',None); corta('1187-1188','JOR',lit((35.56,30.53,.1)),'Reino de Jerusalém (Tiro)',None)
corta('1175-1186','ISR PSX',box(34.2,31.3,35.45,33.2),'Reino de Jerusalém',[SLD]); ren('1175-1186',REJ,'Reino de Jerusalém'); corta('1188-1192','SYR',bola(35.79,35.52,.16),SLD,[ANT]); corta('1193-1199','SYR',bola(35.79,35.52,.16),ALE,[ANT])
corta('1191-1196','LBN',lit((35.5,33.88,.2)),SLD,[REJ]); corta('1193-1196','LBN',lit((35.5,33.88,.2)),'Beirute (Usama, emir aiúbida)',[SLD]); corta('1191-1196','ISR',lit((34.76,32.05,.12),(34.81,32.2,.1),(34.89,32.5,.09)),REJ,None); corta('1187-1196','LBN',lit((35.65,34.12,.1)),SLD,[TRP])
# --- Índia: os chahamanas de Ajmer até a segunda batalha de Tarain (1192)
corta('1175-1193','IND',adm('IND','Rajasthan').intersection(box(73.6,25.4,77.3,29.7)),'Reino Chahamana de Ajmer',None); corta('1194-1199','IND',bola(74.64,26.45,.45).union(bola(73.74,27.2,.4)),GHU if 'GHU' in globals() else 'Império Ghúrida (Ghiyath e Muizz al-Din)',None)
# --- Japão: os Fujiwara do Norte em Hiraizumi até Yoritomo (setembro de 1189)
corta('1175-1188','JPN',adm('JPN','Aomori','Iwate','Akita','Miyagi','Yamagata','Fukushima'),'Fujiwara do Norte (Hiraizumi)',None)
# --- Quirguizes, carlucos, Mongólia, Sibéria: como em 1200
exec(open('africa65.py').read())
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0] in '?*': print('SEM NOME',y,a,n)
