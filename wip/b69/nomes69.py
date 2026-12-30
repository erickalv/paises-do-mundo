# Correções dos nomes por peça, 1075-1099. A divisão parte da de 1100 já corrigida (bloco 1100-1124) e muda só o que era diferente.
# Datas em 31/dez; artigos citados em docs/decisoes/2026-12-23-bloco-1075-1099.md.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Brandemburgo-Prússia'
T='1075-1099'; COI='Índia (Companhia Inglesa das Índias Orientais)'; NADA=None   # NADA: fica o mapa do app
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
def quem(n,ano=1100): return ' '.join(a for a in divide(ano) if a!='Z' and any(x==n for x,_,_ in divide(ano)[a]))   # países em que o nome aparece
def pt(f,txt):
    '''"lon lat;lon lat" -> pontos da facção f'''
    return [(*map(float,q.split()),f) for q in txt.split(';')]
bola=lambda x,y,r:Point(x,y).buffer(r); REI='Sacro Império Romano'
def km(n,g): print(n,'km²',round(km2(g))); return g
d68(T,' '.join(a for a in divide(1100) if a!='Z'))
RFE='Reino da França'; ESPA='Espanha'; RDN='República das Duas Nações'; DSA='Ducado de Saboia'; VEN='República de Veneza'; CZA='Czarado da Rússia'; NLS='República das Sete Províncias Unidas'; PIN='Povos indígenas do interior da América do Norte'; SUE='Suécia'; DNO='Dinamarca-Noruega'
MOG='Império Mogol'; RAJ0='Reinos rajputes (vassalos do Império Mogol)'; RAJ='Reinos rajputes (tributários dos maratas)'; BG0='Nababado de Bengala'; PER='Pérsia'; PBE='Países Baixos Espanhóis'; SAX='Eleitorado da Saxônia'; PBH='Países Baixos dos Habsburgo'; SOVI='Antiga Confederação Suíça'; SOF='Saboia (ocupação francesa)'; EPA='Estados Papais'
GDL,POL_='Grão-Ducado da Lituânia','Reino da Polônia'; RJP='Reinos rajputes (Mewar, Marwar, Amber e outros)'; MOI='Império Suri'
def ren(t,de,novo,paises=None):
    """troca o nome em todos os países onde ele aparece em 1100"""
    p=' '.join(paises) if isinstance(paises,list) else paises or quem(de)
    if not p: print('SEM EFEITO',t,de,'(não existe em 1100)'); return
    corta(t,p,None,novo,[de])
GPM='Grão-Principado de Moscou'
def tem(ini,ano=1100): return sorted({n for a in divide(ano) if a!='Z' for n,_,_ in divide(ano)[a] if n and n.startswith(ini)})   # nomes de 1100 que começam assim
def novo(nome,ano,*p):
    """a forma do OHM já repartida ou, se o país não a tem, a forma inteira"""
    try: return ohm(nome,ano,*p).buffer(.01)
    except AssertionError: return unary_union([r['g'] for r in OH.values() if r['n']==nome and r['y0']<=ano<=r['y1']]).buffer(.01)
def em(cc,*q): return NE[cc].intersection(unary_union([bola(*p) for p in q]))
def um(ini,*alt):
    """o primeiro nome de 1100 que começa assim"""
    for q in (ini,)+alt:
        l=tem(q)
        if l: return l[0]
    print('NOME NÃO ACHADO',ini); return ini
HOO='Horda de Ouro'; BIZ='Império Bizantino'; NIC='Império de Niceia'; T_=lambda *p: sorted({n for q in p for n in tem(q)})   # todos os nomes de 1100 que começam assim
def rt(t,p,novo_):
    """troca o nome de tudo o que em 1100 começa por p"""
    for n in T_(*([p] if isinstance(p,str) else p)): ren(t,n,novo_)
def seq(p,*l):
    """uma lista de (anos, nome) para tudo o que em 1100 começa por p"""
    for t,n in l: rt(t,p,n)
IMG='Império Mongol'; CHA='Canato de Chagatai'; MAM='Sultanato Mameluco'; CUM='Cumânia (confederação cumana)'; ALM='Califado Almóada'
SIB='Povos da Sibéria (evenques, iacutos, samoiedos e outros)'; TRB='Tribos da Mongólia (mongóis, queraítas, naimanes, merquites e tártaros)'; QKH='Kara Khitai (Liao Ocidental)'; KUH='Kara Khitai (Kuchlug)'
CX=lambda t,p,g,nv,*de: corta(t,p,g,nv,list(de) or None)
SNG=um('Dinastia Song'); XIA=um('Xia Ocidental'); ch=lambda *n: adm('CHN',*n)
# --- China: Lanzhou da Xia Ocidental até os Song a tomarem (outubro de 1081); a guerra de 1075-1077 no Vietnã não mudou a fronteira de forma duradoura
corta('1075-1080','CHN',bola(103.83,36.06,.45).intersection(ch('Gansu')),XIA,[SNG])
# --- França: Hoël II na Bretanha até abril de 1084; Bertrando II na Provença até 1093; Guilherme I na Borgonha até novembro de 1087 e Reinaldo II até 1097; Guilherme IV em Toulouse até 1094, Raimundo de Saint-Gilles até 1097; Guilherme IX da Aquitânia de 1098 a 1100
seq('Ducado da Bretanha',('1075-1083','Ducado da Bretanha (Hoël II)')); seq('Condado da Provença',('1075-1092','Condado da Provença (Bertrando II)'))
seq('Franco-Condado',('1075-1086','Franco-Condado (Guilherme I, o Grande)'),('1087-1096','Franco-Condado (Reinaldo II)'))
seq('Condado de Flandres',('1075-1092','Condado de Flandres (Roberto I, o Frísio)'))
seq('Condado de Toulouse',('1075-1093','Condado de Toulouse (Guilherme IV)'),('1094-1097','Condado de Toulouse (Raimundo IV de Saint-Gilles)'),('1098-1099','Condado de Toulouse (Guilherme IX da Aquitânia)'))
# --- Império: a Baviera de Welf I (1070-1077 e desde 1096), do rei Henrique IV no meio; a Áustria de Leopoldo II; a Estíria de Adalbero; Meissen de Egberto II; Luxemburgo de Conrado I e Henrique III
seq('Ducado da Baviera',('1077-1095','Ducado da Baviera (rei Henrique IV)')); seq('Marca da Áustria',('1075-1094','Marca da Áustria (Leopoldo II, o Belo)')); seq('Marca da Estíria',('1075-1081','Marca da Estíria (Adalbero)'))
seq('Marca de Meissen',('1075-1088','Marca de Meissen (Egberto II)')); seq('Condado de Luxemburgo',('1075-1085','Condado de Luxemburgo (Conrado I)'),('1086-1095','Condado de Luxemburgo (Henrique III)'))
# Obotritas: Kruto, pagão, de 1066 até ser morto por volta de 1093
rt('1075-1092','Obotritas','Obotritas (Kruto)')
# --- Polônia: Boleslau II até 1079
PO_=T_('Polônia'); corta('1075-1078','POL',None,'Polônia (Boleslau II, o Generoso)',PO_)
# --- Itália: a Sicília muçulmana cai cidade a cidade: Trapani 1077, Taormina 1079, Siracusa outubro de 1086, Agrigento e Enna 1087, Butera 1089, Noto fevereiro de 1091; Salerno lombarda até maio de 1077; a Apúlia de Roberto Guiscardo até julho de 1085; Taranto e Bari de Boemundo desde 1088-1089; Cápua de Ricardo I, Jordão I e Ricardo II (exilado em 1091-1098)
it=lambda *n: adm('ITA',*n); APU=um('Ducado da Apúlia'); SI_=um('Condado da Sicília'); TA_='Principado de Taranto (Boemundo I)'; GUI_='Ducado da Apúlia (Roberto Guiscardo)'; BOR_='Ducado da Apúlia (Rogério Borsa)'
SEI='Emirado de Siracusa e Noto (Benavert)'; HAM='Agrigento e Enna (hamúdidas)'
corta('1075-1076','ITA',it('Trapani').intersection(box(12.2,37.86,12.9,38.3)),'Trapani (muçulmana)',[SI_]); corta('1075-1085','ITA',it('Siracusa').union(it('Ragusa')).union(it('Catania').intersection(box(14.5,37,15.3,37.45))),SEI,[SI_]); corta('1086-1090','ITA',it('Siracusa').intersection(box(14.7,36.6,15.3,37.0)).union(it('Ragusa')),SEI,[SI_])
corta('1075-1086','ITA',it('Agrigento','Enna','Caltanissetta'),HAM,[SI_]); corta('1087-1088','ITA',it('Caltanissetta').intersection(box(13.9,36.9,14.4,37.3)),HAM,[SI_]); corta('1075-1078','ITA',bola(15.28,37.85,.14).intersection(NE['ITA']),SEI,[SI_])
corta('1075-1087','ITA',None,BOR_,[TA_]); corta('1088','ITA',bola(16.87,41.1,.35).intersection(NE['ITA']),BOR_,[TA_]); corta('1075-1084','ITA',None,GUI_,[BOR_,APU])
corta('1075-1076','ITA',it('Salerno').intersection(box(14.6,40.2,15.4,40.9)).difference(bola(14.6,40.63,.06)),'Principado de Salerno (Gisulfo II)',[GUI_])
for t_,n_ in (('1075-1077','Ricardo I'),('1078-1089','Jordão I')): corta(t_,'ITA',None,'Principado de Cápua ('+n_+')',T_('Principado de Cápua'))
corta('1075','ITA',None,'Toscana e Canossa (Beatriz e Matilde)',['Toscana e Canossa (Matilde)'])
# --- Comunas: só contam desde os primeiros cônsules conhecidos (Pisa 1085, Asti 1095, Milão 1097, Gênova 1099; as outras depois); antes, reino da Itália do Império. Wikipedia: Medieval commune; Republic of Pisa; Republic of Genoa
for t_,n_ in (('1075-1084',T_('República de Pisa')),('1075-1098',T_('República de Gênova','República de Génova')),('1075-1096',T_('Comuna de Milão')),('1075-1094',T_('Comuna de Asti')),
              ('1075-1099',[n for n in T_('Comuna de','Comunas ','República de Florença','República de Siena','República de Lucca') if n not in T_('Comuna de Milão','Comuna de Asti')])):
    if n_: corta(t_,'ITA',None,REI,n_)
# Malta: muçulmana até 1091
if 'MLT' in quem(SI_).split(): corta('1075-1090','MLT',None,'Malta (muçulmana)',[SI_])
# --- Ibéria: Toledo até maio de 1085; Sevilha até setembro de 1091, Granada até setembro de 1090, Almería até 1091, Badajoz até o começo de 1094; Córdova de Toledo em 1075-1077; Múrcia dos Banu Tahir até 1078; Denia da taifa de Saragoça desde 1076; Valência de al-Qadir 1086-1092 e do Cid desde junho de 1094; Navarra até junho de 1076; Huesca em novembro de 1096
e_=lambda *n:adm('ESP',*n); LC6=um('Leão e Castela'); ANP=um('Aragão e Navarra'); AV0=um('Império Almorávida'); ZG_=um('Taifa de Saragoça'); LE_=um('Taifa de Lérida'); VAL=um('Senhorio de Valência'); POR=um('Condado Portucalense')
ANS='Aragão e Navarra (Sancho Ramírez)'; NAV='Reino de Pamplona (Sancho IV)'; ARS='Reino de Aragão (Sancho Ramírez)'
RIO=e_('La Rioja','Álava','Bizkaia','Gipuzkoa')
corta('1075','ESP',e_('Navarra').difference(e_('Navarra').intersection(box(-2,41.88,-1.3,42.2))).union(RIO),NAV,[ANP,LC6]); corta('1075','ESP',None,ARS,[ANP]); corta('1076-1093','ESP',None,ANS,[ANP])
corta('1075-1095','ESP',bola(-.41,42.14,.28).intersection(e_('Huesca')),ZG_,[ANP,ANS,ARS]); corta('1075-1088','ESP',bola(.19,41.91,.2),LE_,[ANS,ARS]); corta('1075-1082','ESP',bola(.34,42.18,.17),ZG_,[ANS,ARS])
AVI=e_('Toledo','Madrid','Guadalajara','Cuenca','Ciudad Real'); BAD=e_('Badajoz','Cáceres'); SEV=e_('Sevilla','Huelva','Cádiz','Córdoba','Jaén').difference(bola(-3.6,37.45,.35)); GRA=e_('Granada','Málaga').union(bola(-3.6,37.45,.35)).difference(bola(-2.6,37.5,.3))
TOL='Taifa de Toledo (al-Qadir)'; TSE="Taifa de Sevilha (al-Mu'tamid)"; TGR='Taifa de Granada (ziridas)'; TBA='Taifa de Badajoz (aftássidas)'; TAL='Taifa de Almería (Banu Sumadih)'; TMU='Taifa de Múrcia (Banu Tahir)'
SAG=e_('Segovia','Ávila')
corta('1075-1084','ESP',AVI.difference(SAG),TOL,[LC6,AV0]); corta('1085-1090','ESP',e_('Ciudad Real').intersection(box(-5.1,38.3,-2.6,38.95)),TSE,[AV0])
corta('1075-1093','ESP',BAD,TBA,[AV0]); corta('1075-1078','ESP',bola(-6.53,39.98,.35),TBA,[LC6])
corta('1075-1090','ESP',SEV,TSE,[AV0]); corta('1075-1077','ESP',e_('Córdoba'),'Taifa de Toledo (al-Qadir)',[TSE]); corta('1075-1089','ESP',GRA,TGR,[AV0]); corta('1075-1090','ESP',e_('Almería').union(bola(-2.6,37.5,.3)),TAL,[AV0])
corta('1075-1077','ESP',e_('Murcia','Albacete'),TMU,[AV0]); corta('1078-1090','ESP',e_('Murcia','Albacete'),TSE,[AV0])
corta('1075-1091','ESP',e_('Alicante'),'Taifa de Denia',[AV0,VAL]); corta('1076-1091','ESP',None,'Taifa de Denia (sob Saragoça e Lérida)',['Taifa de Denia'])
corta('1075-1084','ESP',None,'Taifa de Valência',[VAL]); corta('1085-1091','ESP',None,'Taifa de Valência (al-Qadir)',[VAL]); corta('1092-1093','ESP',None,'Taifa de Valência (Ibn Jahhaf)',[VAL]); corta('1094-1098','ESP',None,'Senhorio de Valência (El Cid)',[VAL])
corta('1075-1078','ESP',None,'Taifa de Lérida (al-Muzaffar)',[LE_]); corta('1079-1080','ESP',None,ZG_,[LE_]); corta('1075','ESP',None,'Taifa de Denia',T_('Taifa de Maiorca')); corta('1076-1092','ESP',None,'Taifa de Maiorca (Abdallah al-Murtada)',T_('Taifa de Maiorca'))
# Portugal: de Leão e Castela até Henrique da Borgonha (c. 1096); Lisboa, Sintra e Santarém cristãs desde maio de 1093, Lisboa perdida no fim de 1094; o sul dos aftássidas de Badajoz e dos abádidas de Sevilha
p_=lambda *n:adm('PRT',*n); corta('1075-1095','PRT',None,LC6,[POR]); corta('1075-1092','PRT',p_('Santarém').union(p_('Lisboa')),TBA,None); corta('1093','PRT',p_('Lisboa').intersection(box(-9.6,38.65,-8.9,39.1)),LC6,[AV0]); corta('1075-1093','PRT',p_('Évora','Portalegre','Setúbal','Castelo Branco'),TBA,[AV0]); corta('1075-1090','PRT',p_('Faro','Beja'),TSE,[AV0]); corta('1093','PRT',None,TBA,[AV0])
# --- Marrocos: Ceuta e Tânger de Suqut (Tânger 1077-1078, Ceuta 1083-1084): zonas; Gibraltar com Algeciras
CEU='Ceuta e Tânger (Suqut al-Barghawati e o filho)'; corta('1075-1082','ESP',e_('Ceuta'),CEU,None); corta('1075-1077','MAR',bola(-5.8,35.75,.22).intersection(NE['MAR']),CEU,None)
if 'GIB' in quem(AV0).split(): corta('1075-1085','GIB',None,TSE,[AV0])
# --- Ilhas Britânicas: Carlisle escocesa até 1092; as Ilhas de Godred Crovan de 1079 a 1095
sc=lambda x0,y0,x1,y1: NE['GBR'].intersection(box(x0,y0,x1,y1)); ING=um('Reino da Inglaterra'); ESC=um('Reino da Escócia')
ren('1075-1086',ING,'Reino da Inglaterra (Guilherme I)'); ren('1087-1099',ING,'Reino da Inglaterra (Guilherme II)')
corta('1075-1091','GBR',adm('GBR','Cumbria').intersection(box(-3.7,54.5,-2.3,55.2)),ESC,['Reino da Inglaterra (Guilherme I)','Reino da Inglaterra (Guilherme II)'])
rt('1075-1078',('Reino das Ilhas','Reino de Man e'),'Reino das Ilhas'); rt('1079-1094',('Reino das Ilhas','Reino de Man e'),'Reino das Ilhas (Godred Crovan)'); rt('1095-1097',('Reino das Ilhas','Reino de Man e'),'Reino das Ilhas')
# --- Rússia: Novgorod com Kiev até 1088 e do filho de Monômaco depois; Rostov e Smolensk de Vsevolod e de Monômaco
MON=um('Terras de Vladimir Monômaco')
ren('1075-1076',MON,'Terras de Vsevolod (Pereiaslavl, Smolensk e Rostov)'); ren('1077',MON,'Terras de Vsevolod (Pereiaslavl, Smolensk e Rostov)'); ren('1078-1092',MON,'Rus de Kiev (Vsevolod I)')
NVG=NE['RUS'].intersection(box(27,57,45,67)); corta('1075-1076','RUS',NVG,'Rus de Kiev (Sviatoslav II)',['Terras de Vsevolod (Pereiaslavl, Smolensk e Rostov)']); corta('1077','RUS',NVG,'Rus de Kiev (Iziaslav I)',['Terras de Vsevolod (Pereiaslavl, Smolensk e Rostov)'])
KV_=um('Rus de Kiev (Sviatopolk II'); ren('1075-1076',KV_,'Rus de Kiev (Sviatoslav II)'); ren('1077',KV_,'Rus de Kiev (Iziaslav I)'); ren('1078-1092',KV_,'Rus de Kiev (Vsevolod I)')
CHG=um('Principado de Chernigov','Chernigov'); ren('1075-1076',CHG,'Rus de Kiev (Sviatoslav II)'); ren('1077',CHG,'Terras de Vsevolod (Pereiaslavl, Smolensk e Rostov)'); ren('1078-1092',CHG,'Rus de Kiev (Vsevolod I)'); ren('1093',CHG,MON)
# Tmutarakan: dos príncipes de Chernigov até c. 1094
corta('1075-1093','RUS',bola(36.9,45.25,.6).intersection(NE['RUS']),'Tmutarakan (príncipes da Rus)',None)
# --- Oriente Seljúcida
MS_='Império Seljúcida (Malik Shah I)'; SJB=um('Império Seljúcida (Barkiyaruq'); rt('1075-1091','Império Seljúcida (Barkiyaruq',MS_); rt('1075-1091','Khorasan (Sanjar',MS_); rt('1092-1096','Khorasan (Sanjar','Khorasan (Arslan Arghun)')
rt('1075-1091','Corásmia (Qutb',MS_); rt('1092-1096','Corásmia (Qutb',SJB); rt('1075-1095','Mosul (','Mosul (uqáilidas)')
# --- Cáucaso: Tbilisi seljúcida ou de notáveis; a Baixa Cártlia georgiana até c. 1080; a Geórgia de Jorge II
GEO_=um('Reino da Geórgia'); g_=lambda *n:adm('GEO',*n); corta('1075-1079','GEO',g_('Kvemo Kartli').intersection(box(43.4,41,44.4,41.8)),GEO_,[MS_])
# --- Levante: Jerusalém e a Palestina de Atsiz até 1078, de Tutush e dos artúquidas até agosto de 1098, fatímida até julho de 1099; Damasco de Atsiz desde 1076; a costa fatímida desde 1089; Tiro dos Banu Abi Aqil; Antioquia bizantina de nome (Filareto), de Rum em 1084-1086, seljúcida até junho de 1098; Alepo mirdássida até 1080, uqáilida até 1085, seljúcida desde 1086; Homs de Khalaf ibn Mula'ib até 1090
FAT=um('Califado Fatímida'); REJ=um('Reino de Jerusalém'); ANT=um('Principado de Antioquia'); DMS=um('Emirado de Damasco'); ALP=um('Alepo'); HMS=um('Homs'); AMR=um('Trípoli (Banu Ammar'); LB,SY,IL,JO=NE['LBN'],NE['SYR'],NE['ISR'],NE['JOR']; LV='ISR PSX LBN JOR SYR'
def le(t,g,n,o):
    for p in LV.split():
        if p in NE and any(q in quem(x).split() for q in [p] for x in (o or [])): corta(t,p,g,n,o)
ATS='Damasco e Palestina (Atsiz)'; TUT='Damasco e Palestina (Tutush)'
COS=unary_union([bola(35.0,32.7,.32),bola(35.05,33.0,.25)])
le('1075-1078',None,ATS,[REJ]); le('1079-1097',None,TUT,[REJ]); le('1098',None,FAT,[REJ]); le('1089-1097',COS,FAT,[TUT])
corta('1075-1078','ISR',box(34.6,32.1,35.3,33.1),ATS,[FAT]); corta('1079-1088','ISR',box(34.6,32.1,35.3,33.1),TUT,[FAT])
corta('1075-1078','LBN',box(35.2,33.45,35.6,34.0),ATS,[FAT]); corta('1079-1088','LBN',box(35.2,33.45,35.6,34.0),TUT,[FAT]); corta('1075-1088','LBN',bola(35.2,33.25,.16).intersection(LB),'Tiro (Banu Abi Aqil)',[FAT])
le('1075',None,FAT,[DMS]); le('1076-1078',None,ATS,[DMS]); le('1079-1094',None,TUT,[DMS])
le('1075-1079',None,'Alepo (mirdássidas)',[ALP,HMS]); le('1080-1081',None,'Alepo (uqáilidas)',[HMS]); le('1080-1084',None,'Alepo (uqáilidas)',[ALP]); le('1085-1094',None,'Alepo (governadores seljúcidas)',[ALP])
le('1082-1089',None,"Homs (Khalaf ibn Mula'ib)",[HMS]); le('1090-1094',None,TUT,[HMS])
FIL='Terras de Filareto Bracâmio'
for p in ('SYR','TUR'):
    if p in quem(ANT).split(): corta('1075-1077',p,None,BIZ,[ANT]); corta('1078-1083',p,None,FIL,[ANT]); corta('1084-1086',p,None,'Sultanato de Rum',[ANT]); corta('1087-1097',p,None,'Antioquia (Yaghi-Siyan, emir seljúcida)',[ANT])
corta('1081-1085','SYR',bola(35.8,35.53,.22).intersection(SY),'Xaizar (Banu Munqidh)',None); corta('1086-1097','SYR',bola(35.8,35.53,.22).intersection(SY),'Antioquia (Yaghi-Siyan, emir seljúcida)',None)
EDE=um('Condado de Edessa')
for t_,n_ in (('1075-1086',FIL),('1087-1091',MS_),('1092-1097',SJB),('1098-1099','Condado de Edessa (Balduíno I)')): corta(t_,'SYR',None,n_,[EDE])
XAI=um('Xaizar'); corta('1075-1080','SYR',bola(36.57,35.27,.12).intersection(SY),BIZ,[XAI])
# --- Iêmen, Índia e Sudeste Asiático como em 1100, menos nas zonas
rt('1075-1085','Reino Sulayhida','Reino Sulayhida (al-Mukarram Ahmad)')
rt('1075-1088','Canato Caracânida (vassalo','Canato Caracânida Ocidental')
rt('1075-1099','Reino Ghúrida','Reino Ghúrida (chefes locais)')
# --- Estepe a oeste do Dniestre: pechenegues até o monte Levúnion (abril de 1091)
corta('1075-1090','ROU MDA UKR',box(22.4,43.5,30.6,48.7),'Pechenegues',[um('Cumânia')])
exec(open('africa69.py').read())
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0] in '?*': print('SEM NOME',y,a,n)
