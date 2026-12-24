# Correções dos nomes por peça, 1250-1274. A divisão parte da de 1275 já corrigida (bloco 1275-1299) e muda só o que era diferente.
# Datas em 31/dez; artigos citados em docs/decisoes/2026-12-23-bloco-1250-1274.md.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Brandemburgo-Prússia'
T='1250-1274'; COI='Índia (Companhia Inglesa das Índias Orientais)'; NADA=None   # NADA: fica o mapa do app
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
def quem(n,ano=1275): return ' '.join(a for a in divide(ano) if a!='Z' and any(x==n for x,_,_ in divide(ano)[a]))   # países em que o nome aparece
def pt(f,txt):
    '''"lon lat;lon lat" -> pontos da facção f'''
    return [(*map(float,q.split()),f) for q in txt.split(';')]
bola=lambda x,y,r:Point(x,y).buffer(r)
def km(n,g): print(n,'km²',round(km2(g))); return g
d61(T,' '.join(a for a in divide(1275) if a!='Z'))
RFE='Reino da França'; ESPA='Espanha'; RDN='República das Duas Nações'; DSA='Ducado de Saboia'; VEN='República de Veneza'; CZA='Czarado da Rússia'; NLS='República das Sete Províncias Unidas'; PIN='Povos indígenas do interior da América do Norte'; SUE='Suécia'; DNO='Dinamarca-Noruega'
MOG='Império Mogol'; RAJ0='Reinos rajputes (vassalos do Império Mogol)'; RAJ='Reinos rajputes (tributários dos maratas)'; BG0='Nababado de Bengala'; PER='Pérsia'; PBE='Países Baixos Espanhóis'; SAX='Eleitorado da Saxônia'; PBH='Países Baixos dos Habsburgo'; SOVI='Antiga Confederação Suíça'; SOF='Saboia (ocupação francesa)'; EPA='Estados Papais'
GDL,POL_='Grão-Ducado da Lituânia','Reino da Polônia'; RJP='Reinos rajputes (Mewar, Marwar, Amber e outros)'; MOI='Império Suri'
def ren(t,de,novo,paises=None):
    """troca o nome em todos os países onde ele aparece em 1275"""
    p=' '.join(paises) if isinstance(paises,list) else paises or quem(de)
    if not p: print('SEM EFEITO',t,de,'(não existe em 1275)'); return
    corta(t,p,None,novo,[de])
GPM='Grão-Principado de Moscou'
def tem(ini,ano=1275): return sorted({n for a in divide(ano) if a!='Z' for n,_,_ in divide(ano)[a] if n and n.startswith(ini)})   # nomes de 1275 que começam assim
def novo(nome,ano,*p):
    """a forma do OHM já repartida ou, se o país não a tem, a forma inteira"""
    try: return ohm(nome,ano,*p).buffer(.01)
    except AssertionError: return unary_union([r['g'] for r in OH.values() if r['n']==nome and r['y0']<=ano<=r['y1']]).buffer(.01)
def em(cc,*q): return NE[cc].intersection(unary_union([bola(*p) for p in q]))
def um(ini,*alt):
    """o primeiro nome de 1275 que começa assim"""
    for q in (ini,)+alt:
        l=tem(q)
        if l: return l[0]
    print('NOME NÃO ACHADO',ini); return ini
HOO='Horda de Ouro'; BIZ='Império Bizantino'; NIC='Império de Niceia'; T_=lambda *p: sorted({n for q in p for n in tem(q)})   # todos os nomes de 1275 que começam assim
def rt(t,p,novo_):
    """troca o nome de tudo o que em 1275 começa por p"""
    for n in T_(*([p] if isinstance(p,str) else p)): ren(t,n,novo_)
def seq(p,*l):
    """uma lista de (anos, nome) para tudo o que em 1275 começa por p"""
    for t,n in l: rt(t,p,n)
IMG='Império Mongol'; CHA='Canato de Chagatai'; ILC='Ilcanato'; MAM='Sultanato Mameluco'
# --- Mongóis: um só império até 1259-1260. A Pérsia de Hulagu desde 1256, os Chagatai desde a guerra entre Kublai e Ariq Böke (1260-1264), a China chamada Yuan desde dezembro de 1271
seq(ILC,('1250-1255',IMG)); seq(CHA,('1250-1260',IMG)); YUA=um('Dinastia Yuan','Império Yuan'); ren('1250-1270',YUA,IMG); rt('1250-1268','Ulus de Ögedei',IMG)
SNG='Dinastia Song (sul)'
for y in range(1250,1275): corta(str(y),'CHN',cl('Southern Song',y).intersection(NE['CHN']),SNG,None)
corta('1250-1252','CHN',adm('CHN','Yunnan'),'Reino de Dali',None)
# --- Coreia: Goryeo inteira até 1258 (Ssangseong) e 1269 (Dongnyeong); Jeju dos Sambyeolcho até 1273
GOR=um('Goryeo','Reino de Goryeo'); corta('1250-1257','PRK KOR',NE['PRK'].intersection(box(124,37.5,130.8,40.9)),GOR,None); corta('1258-1268','PRK KOR',NE['PRK'].intersection(box(124,37.5,126.9,40.3)),GOR,None)
corta('1250-1269','KOR',bola(126.55,33.38,.6),GOR,None); corta('1270-1272','KOR',bola(126.55,33.38,.6),'Jeju (Sambyeolcho)',None)
# --- França: Toulouse de Afonso de Poitiers (morto em agosto de 1271); Borgonha de Hugo IV até 1272; o Venaissin papal só em 1274; Artois em zonas62.py
TOU=adm('FRA','Haute-Garonne','Tarn','Tarn-et-Garonne','Lot','Lot-et-Garonne','Aveyron'); corta('1250-1270','FRA',TOU,'Condado de Toulouse (Afonso de Poitiers)',[RFE]+T_('Guiena'))
VEN_=T_('Avinhão','Condado Venaissino','Venaissin'); [ren('1250-1270',n,'Condado de Toulouse (Afonso de Poitiers)') for n in VEN_]; [ren('1271-1273',n,RFE) for n in VEN_]
seq('Ducado da Borgonha',('1250-1271','Ducado da Borgonha (Hugo IV)')); seq('Franco-Condado',('1250-1274','Franco-Condado (Adelaide)'))
# --- Império: Baviera de Otão II até novembro de 1253, dos filhos em comum até a partilha da Páscoa de 1255
for p in ('Baixa Baviera','Alta Baviera'): seq(p,('1250-1252','Ducado da Baviera (Otão II)'),('1253-1254','Ducado da Baviera (Luís II e Henrique XIII)'))
seq('Turíngia e Meissen',('1250-1264','Turíngia e Meissen (Henrique, o Ilustre)'))
BOO=um('Reino da Boêmia'); ren('1250-1252',BOO,'Reino da Boêmia (Venceslau I)')
AEO=um('Áustria, Estíria'); STY=adm('AUT','Steiermark'); CAR=adm('AUT','Kärnten').union(NE['SVN'])
ren('1250',AEO,'Ducado da Áustria (disputado)'); corta('1251-1268','AUT SVN',NE['AUT'],'Áustria (Otacar II)',[AEO]); corta('1250','AUT SVN',CAR,'Caríntia e Carníola (Spanheim)',['Ducado da Áustria (disputado)']); corta('1251-1268','AUT SVN',CAR,'Caríntia e Carníola (Spanheim)',[AEO,'Áustria (Otacar II)'])
corta('1254-1259','AUT',STY,'Estíria (sob a coroa da Hungria)',['Áustria (Otacar II)']); corta('1260-1268','AUT',STY.union(NE['AUT'].difference(CAR)),'Áustria e Estíria (Otacar II)',['Áustria (Otacar II)'])
seq('Tirol',('1250-1252','Tirol (Alberto III)'),('1253-1257','Tirol (Meinhard I)'))
# --- Países Baixos: Guilherme II da Holanda até janeiro de 1256; Brabante de Henrique III até fevereiro de 1261 e de Henrique IV até 1267. Noruega de Haakon IV até dezembro de 1263
seq('Condado da Holanda',('1250-1255','Condado da Holanda (Guilherme II)')); seq('Ducado de Brabante',('1250-1260','Ducado de Brabante (Henrique III)'),('1261-1266','Ducado de Brabante (Henrique IV)'))
seq('Reino da Noruega',('1250-1262','Reino da Noruega (Haakon IV)'))
# --- Itália: Sicília de Conrado (maio de 1254), de Conradino sob Manfredo até agosto de 1258, de Manfredo até fevereiro de 1266
seq('Reino da Sicília',('1250-1253','Reino da Sicília (Conrado)'),('1254-1257','Reino da Sicília (Conradino, sob a regência de Manfredo)'),('1258-1265','Reino da Sicília (Manfredo)'))
seq('Senhorio de Milão',('1250-1258','Comuna de Milão')); seq('Senhorio de Mântua',('1250-1271','Comuna de Mântua')); seq('Senhorio de Novara',('1250-1259','Comuna de Novara'))
VCZ=adm('ITA','Verona','Vicenza'); BLF=adm('ITA','Belluno'); PDV=adm('ITA','Padova'); EZZ='Senhorio de Ezzelino III da Romano'
corta('1250-1258','ITA',VCZ.union(BLF),EZZ,None); corta('1250-1255','ITA',PDV,EZZ,None); corta('1256-1274','ITA',PDV,'Comuna de Pádua',[EZZ]+T_('Comuna de Pádua')); corta('1259-1261','ITA',adm('ITA','Verona'),'Comuna de Verona',None); corta('1259-1274','ITA',adm('ITA','Vicenza'),'Comuna de Vicenza',None); corta('1250-1259','ITA',adm('ITA','Treviso'),'Treviso (Alberico da Romano)',None); corta('1260-1274','ITA',adm('ITA','Treviso'),'Comuna de Treviso',None)
corta('1250-1257','ITA',adm('ITA','Cagliari','Carbonia-Iglesias'),'Juizado de Cagliari',None)
# --- Ibéria: a costa merínida só desde 1275; Múrcia vassala de Castela até a revolta de 1264-1266; Niebla até fevereiro de 1262
CAS=um('Coroa de Castela'); GRA=um('Reino de Granada','Emirado de Granada'); corta('1250-1274','ESP',bola(-5.5,36.08,.2),GRA,None)
corta('1250-1265','ESP',adm('ESP','Murcia'),'Reino de Múrcia (vassalo de Castela)',[CAS]); corta('1250-1261','ESP',adm('ESP','Huelva').intersection(box(-7.6,36.9,-6.4,37.75)),'Taifa de Niebla (vassala de Castela)',[CAS])
CEU=bola(-5.32,35.89,.13).union(bola(-5.8,35.75,.2)); corta('1250-1272','MAR ESP',CEU,'Ceuta e Tânger (Azáfidas)',None)
# --- Norte: Hébridas e Man do rei da Noruega até o tratado de Perth (julho de 1266); Islândia independente até 1262-1264; Groenlândia nórdica até 1261
ESC=um('Reino da Escócia'); ILHAS=NE['GBR'].intersection(box(-7.8,55.5,-5.7,58.6)).difference(box(-6.1,56.3,-5.0,58.7)).union(NE['GBR'].intersection(box(-6.8,57.0,-5.9,57.75))); MANG=NE['IMN'] if 'IMN' in NE else bola(-4.55,54.23,.35)
corta('1250-1265',' '.join(a for a in ('GBR','IMN') if a in D[1260]),ILHAS.union(MANG),'Reino de Man e das Ilhas (vassalo da Noruega)',None); rt('1250-1261','Reino da Noruega','Reino da Noruega') if 0 else None
corta('1250-1261','ISL',None,'Comunidade Livre da Islândia',None)
SUE_=um('Reino da Suécia'); rt('1250-1274','Reino da Suécia','Reino da Suécia')
# --- Hungria e Bálcãs: Bulgária de Miguel II Asen até 1256, Mitso até 1257 e Constantino Tikh; Niceia até a volta a Constantinopla em julho de 1261; o Império Latino na capital
seq('Império Búlgaro',('1250-1255','Império Búlgaro (Miguel II Asen)'),('1256','Império Búlgaro (Mitso Asen)')); ren('1250-1260',BIZ,NIC)
corta('1250-1260','TUR GRC BGR',NE['TUR'].intersection(box(28.0,40.95,29.12,41.35)),'Império Latino (Constantinopla)',None)
rt('1250-1267','Despotado do Épiro','Despotado do Épiro (Miguel II)'); seq('Tessália',('1250-1267','Despotado do Épiro (Miguel II)'))
seq('Ducado de Atenas',('1250-1262','Senhorio de Atenas (Guido I de la Roche)'))
corta('1250-1267','GRC',adm('GRC','Kentriki Makedonia').intersection(box(22.3,40.2,24.3,41.2)),NIC,['Despotado do Épiro (Miguel II)'])
# --- Rússia
seq('Galícia e Vol',('1250-1252','Galícia e Volínia (Daniel)'),('1253-1263','Reino da Galícia e Volínia (Daniel)'),('1264-1274','Galícia e Volínia (Leão I e irmãos)'))
seq('Grão-Ducado da Lituânia',('1253-1262','Reino da Lituânia (Mindaugas)'))
# --- Cáucaso: Geórgia de David Ulu e David Narin; Imereti separada em 1259
rt('1250-1258','Reino de Imereti',um('Reino da Geórgia'))
# --- Levante: aiúbidas da Síria até a invasão mongol (janeiro-março de 1260), Kerak até 1263, Homs até 1263; os francos no litoral; nizaris até 1273
AYB='Aiúbidas de Damasco e Alepo (An-Nasir Yusuf)'; REJ='Reino de Jerusalém (Acre)'; TRIP='Condado de Trípoli'; ANT='Principado de Antioquia'
corta('1250-1259','SYR JOR LBN PSX ISR IRQ',None,AYB,[MAM]); KER=NE['JOR'].intersection(box(34.9,29.1,37.2,31.9)); corta('1250-1262','JOR',KER,'Emirado de Kerak (Al-Mughith Umar)',None)
corta('1260-1262','SYR',bola(36.72,34.73,.28),'Homs (Al-Ashraf Musa)',None); corta('1250-1259','SYR',bola(36.75,35.13,.22),'Hama (aiúbidas)',None); corta('1260-1274','SYR',bola(36.75,35.13,.22),'Hama (aiúbidas, sob os mamelucos)',[MAM])
corta('1253-1255','PSX ISR',NE['PSX'].union(NE['ISR'].intersection(box(34.2,31.2,35.0,32.0))).difference(bola(34.76,32.05,.12)),MAM,[AYB])
corta('1250-1267','SYR',bola(35.79,35.52,.13).union(bola(36.1,36.0,.25)),ANT,None); corta('1268-1274','SYR',bola(35.79,35.52,.13),'Latakia (Principado de Antioquia)',None)
corta('1250-1270','SYR LBN',bola(36.29,34.76,.12),TRIP,None); corta('1250-1272','SYR',bola(36.3,35.1,.17),'Nizaris da Síria (Masyaf)',None)
def fr(t,*q): corta(t,'ISR LBN PSX',unary_union([bola(x,y,r) for x,y,r in q]),REJ,None)
fr('1250-1274',(35.07,32.92,.13),(35.2,33.27,.12),(35.37,33.56,.1),(35.5,33.88,.1),(34.94,32.7,.07),(35.0,32.81,.08)); fr('1250-1264',(34.89,32.5,.08),(34.81,32.2,.08)); fr('1250-1265',(35.5,32.97,.12)); fr('1250-1267',(34.76,32.05,.1),(35.53,33.32,.08)); fr('1250-1270',(35.23,33.04,.07))
# --- Ásia do sul e sudeste: Ngoenyang antes de Mangrai (1259-1261)
seq('Reino de Ngoenyang',('1250-1258','Reino de Ngoenyang'))
exec(open('africa62.py').read())
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0] in '?*': print('SEM NOME',y,a,n)
