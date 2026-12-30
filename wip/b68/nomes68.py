# Correções dos nomes por peça, 1100-1124. A divisão parte da de 1125 já corrigida (bloco 1125-1149) e muda só o que era diferente.
# Datas em 31/dez; artigos citados em docs/decisoes/2026-12-23-bloco-1100-1124.md.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Brandemburgo-Prússia'
T='1100-1124'; COI='Índia (Companhia Inglesa das Índias Orientais)'; NADA=None   # NADA: fica o mapa do app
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
def quem(n,ano=1125): return ' '.join(a for a in divide(ano) if a!='Z' and any(x==n for x,_,_ in divide(ano)[a]))   # países em que o nome aparece
def pt(f,txt):
    '''"lon lat;lon lat" -> pontos da facção f'''
    return [(*map(float,q.split()),f) for q in txt.split(';')]
bola=lambda x,y,r:Point(x,y).buffer(r); REI='Sacro Império Romano'
def km(n,g): print(n,'km²',round(km2(g))); return g
d67(T,' '.join(a for a in divide(1125) if a!='Z'))
RFE='Reino da França'; ESPA='Espanha'; RDN='República das Duas Nações'; DSA='Ducado de Saboia'; VEN='República de Veneza'; CZA='Czarado da Rússia'; NLS='República das Sete Províncias Unidas'; PIN='Povos indígenas do interior da América do Norte'; SUE='Suécia'; DNO='Dinamarca-Noruega'
MOG='Império Mogol'; RAJ0='Reinos rajputes (vassalos do Império Mogol)'; RAJ='Reinos rajputes (tributários dos maratas)'; BG0='Nababado de Bengala'; PER='Pérsia'; PBE='Países Baixos Espanhóis'; SAX='Eleitorado da Saxônia'; PBH='Países Baixos dos Habsburgo'; SOVI='Antiga Confederação Suíça'; SOF='Saboia (ocupação francesa)'; EPA='Estados Papais'
GDL,POL_='Grão-Ducado da Lituânia','Reino da Polônia'; RJP='Reinos rajputes (Mewar, Marwar, Amber e outros)'; MOI='Império Suri'
def ren(t,de,novo,paises=None):
    """troca o nome em todos os países onde ele aparece em 1125"""
    p=' '.join(paises) if isinstance(paises,list) else paises or quem(de)
    if not p: print('SEM EFEITO',t,de,'(não existe em 1125)'); return
    corta(t,p,None,novo,[de])
GPM='Grão-Principado de Moscou'
def tem(ini,ano=1125): return sorted({n for a in divide(ano) if a!='Z' for n,_,_ in divide(ano)[a] if n and n.startswith(ini)})   # nomes de 1125 que começam assim
def novo(nome,ano,*p):
    """a forma do OHM já repartida ou, se o país não a tem, a forma inteira"""
    try: return ohm(nome,ano,*p).buffer(.01)
    except AssertionError: return unary_union([r['g'] for r in OH.values() if r['n']==nome and r['y0']<=ano<=r['y1']]).buffer(.01)
def em(cc,*q): return NE[cc].intersection(unary_union([bola(*p) for p in q]))
def um(ini,*alt):
    """o primeiro nome de 1125 que começa assim"""
    for q in (ini,)+alt:
        l=tem(q)
        if l: return l[0]
    print('NOME NÃO ACHADO',ini); return ini
HOO='Horda de Ouro'; BIZ='Império Bizantino'; NIC='Império de Niceia'; T_=lambda *p: sorted({n for q in p for n in tem(q)})   # todos os nomes de 1125 que começam assim
def rt(t,p,novo_):
    """troca o nome de tudo o que em 1125 começa por p"""
    for n in T_(*([p] if isinstance(p,str) else p)): ren(t,n,novo_)
def seq(p,*l):
    """uma lista de (anos, nome) para tudo o que em 1125 começa por p"""
    for t,n in l: rt(t,p,n)
IMG='Império Mongol'; CHA='Canato de Chagatai'; MAM='Sultanato Mameluco'; CUM='Cumânia (confederação cumana)'; ALM='Califado Almóada'
SIB='Povos da Sibéria (evenques, iacutos, samoiedos e outros)'; TRB='Tribos da Mongólia (mongóis, queraítas, naimanes, merquites e tártaros)'; QKH='Kara Khitai (Liao Ocidental)'; KUH='Kara Khitai (Kuchlug)'
CX=lambda t,p,g,nv,*de: corta(t,p,g,nv,list(de) or None)
JIN=um('Dinastia Jin'); SNG=um('Dinastia Song'); ch=lambda *n: adm('CHN',*n); LIA='Dinastia Liao (quitanos)'; JUR='Jurchéns (clãs tributários dos Liao)'
# --- China, 31/dez de cada ano: os Liao no norte até Aguda (Jin, janeiro de 1115): Huanglong em 1115, Liaodong em 1116, Shangjing em 1120, Datong e Zhongjing em 1122; Yanjing dos Liao do Norte em 31/dez/1122 e dos Song de maio de 1123 em diante; Tianzuo refugiado no Yinshan até março de 1125. Os Song ao sul do Baigou e de Yanmen
SHX=ch('Shanxi').intersection(box(110,34.3,114.7,39.35)); YAN=ch('Beijing','Tianjin').union(ch('Hebei').intersection(box(114.9,38.95,118.6,40.6)))
HLJ=ch('Heilongjiang').union(ch('Jilin').intersection(box(125.5,40,132,47))); NMG=ch('Inner Mongol'); LDG=ch('Liaoning').intersection(box(121.5,38.5,126,43.6)); SJG=NMG.intersection(box(116.5,42.7,124,47))
[ren('1100-1114',JIN,LIA,p_) for p_ in ('CHN','RUS','PRK','MNG') if p_ in quem(JIN).split()]
corta('1100-1114','CHN',HLJ,JUR,[LIA])
if 'RUS' in quem(JIN).split(): corta('1100-1114','RUS',None,JUR,[LIA])
corta('1115','CHN',ch('Liaoning','Hebei','Shanxi','Beijing','Tianjin').union(NMG),LIA,[JIN]); corta('1116-1119','CHN',ch('Liaoning').difference(LDG).union(ch('Hebei','Shanxi','Beijing','Tianjin')).union(NMG),LIA,[JIN])
corta('1120-1121','CHN',ch('Liaoning').difference(LDG).union(ch('Hebei','Shanxi','Beijing','Tianjin')).union(NMG.difference(SJG)),LIA,[JIN])
corta('1100-1122','CHN',YAN,LIA,[SNG]); corta('1122','CHN',YAN,'Liao do Norte (Yanjing)',[LIA]); corta('1122-1124','CHN',NMG.intersection(box(105,40.2,113.5,42.8)),'Dinastia Liao (Tianzuo, em fuga)',[JIN])
corta('1100-1119','MNG',cl('Liao Dynasty',1100).intersection(NE['MNG']),LIA,None)
corta('1100-1103','CHN',ch('Qinghai').intersection(box(100.7,35.6,103.2,37.4)),'Tsongkha (Gusiluo, tibetanos)',[SNG])   # Xining: os Song a ocuparam em 1099-1101 e de vez em 1104
[ren('1100-1123',n,TRB) for n in T_('Liao Ocidental (Yelü Dashi')]   # Yelü Dashi só chegou a Kedun em 1124
corta('1100-1124','IDN',adm('IDN','Jawa Timur').intersection(box(112.3,-8.6,114.7,-6.8)),'Reino de Janggala',T_('Reino de Kediri'))
# --- Índia: Ajmer fundada por volta de 1113
[ren('1100-1112',n,'Reino Chahamana de Sakambhari') for n in T_('Reino Chahamana')]
# --- França: Alano IV na Bretanha até 1112; a Provença de Gerberga até 1112; Toulouse de Bertrando até 1109, de Afonso Jordão, e de Guilherme IX da Aquitânia de 1114 a 1119
seq('Ducado da Bretanha',('1100-1111','Ducado da Bretanha (Alano IV)')); seq('Condado da Provença',('1100-1111','Condado da Provença (Gerberga)')); seq('Franco-Condado',('1100-1124','Franco-Condado (Guilherme II)'))
seq('Condado de Flandres',('1100-1110','Condado de Flandres (Roberto II)'),('1111-1118','Condado de Flandres (Balduíno VII)'))
seq('Condado de Toulouse',('1100-1108','Condado de Toulouse (Bertrando)'),('1114-1119','Condado de Toulouse (Guilherme IX da Aquitânia)'))
# --- Império: a Baviera dos Welf; a Estíria de Otacar II até novembro de 1122; Meissen antes de Conrado (1123); a Pomerânia só tem duque conhecido desde 1121
seq('Ducado da Baviera',('1100','Ducado da Baviera (Welf I)'),('1101-1119','Ducado da Baviera (Welf II)')); seq('Marca da Estíria',('1100-1121','Marca da Estíria (Otacar II)')); seq('Marca de Meissen',('1100-1122','Marca de Meissen (condes de Eilenburg)'))
rt('1100-1120',('Ducado da Pomerânia','Pomerânia'),'Pomerânios (sem duque conhecido)')
# --- Polônia: Ladislau Herman até junho de 1102; Zbigniew na Grande Polônia, na Cujávia e na Mazóvia até 1106; Boleslau III sozinho desde 1107
B3_=T_('Polônia (Boleslau III'); GPZ=adm('POL','Greater Poland','Kuyavian-Pomeranian','Łódź','Masovian').buffer(.002)
corta('1100-1101','POL',None,'Polônia (Ladislau I Herman)',B3_); corta('1102-1106','POL',GPZ,'Grande Polônia e Mazóvia (Zbigniew)',B3_)
# --- Itália: Rogério I da Sicília até junho de 1101, Simão até 1105; a Apúlia de Rogério Borsa até fevereiro de 1111; Taranto e Bari dos Boemundos (Bari de Grimoaldo desde 1118); Matilde de Canossa até julho de 1115
it=lambda *n: adm('ITA',*n); I_=NE['ITA']; SI_=um('Condado da Sicília'); APU='Ducado da Apúlia (Guilherme II)'
ren('1100',SI_,'Condado da Sicília (Rogério I)'); ren('1101-1104',SI_,'Condado da Sicília (Simão)'); corta('1100-1110','ITA',None,'Ducado da Apúlia (Rogério Borsa)',[APU])
for t_,n_ in (('1100-1110','Principado de Taranto (Boemundo I)'),('1111-1124','Principado de Taranto (Boemundo II)')): corta(t_,'ITA',it('Lecce','Brindisi','Taranto'),n_,None)
corta('1100-1110','ITA',None,'Principado de Taranto (Boemundo I)',['Bari (Grimoaldo)']); corta('1111-1117','ITA',None,'Principado de Taranto (Boemundo II)',['Bari (Grimoaldo)'])
for t_,n_ in (('1100-1105','Ricardo II'),('1106-1119','Roberto I')): corta(t_,'ITA',None,'Principado de Cápua ('+n_+')',T_('Principado de Cápua'))
corta('1100-1114','ITA',it('Firenze','Prato','Pistoia','Lucca','Livorno','Arezzo','Siena','Mantova','Modena','Reggio Emilia'),'Toscana e Canossa (Matilde)',[n for n in T_('República de','Comuna de','Marca da Toscana','Sacro Império','Toscana','Mântua','Módena','Reggio')])
# --- Ibéria: Afonso VI até julho de 1109; Pedro I de Aragão até setembro de 1104; Valência de Jimena até maio de 1102; os Banu Hud em Saragoça até maio de 1110; a cidade tomada por Afonso I em dezembro de 1118, Tudela em 1119, Calatayud e Daroca em 1120; Santarém cristã até 1111; Maiorca até a cruzada de 1114-1115
e_=lambda *n:adm('ESP',*n); LCU=um('Leão e Castela'); LC6='Leão e Castela (Afonso VI)'; ANB=um('Aragão e Navarra'); ANP='Aragão e Navarra (Pedro I)'; AV0='Império Almorávida (Yusuf ibn Tashfin)'; AV1=um('Império Almorávida'); BCN=um('Condado de Barcelona')
corta('1109-1110','ESP',e_('Soria','La Rioja','Burgos'),LCU,[ANB]); corta('1100-1108','ESP',e_('Soria','La Rioja','Burgos'),LC6,[ANB]); ren('1100-1108',LCU,LC6)
corta('1100-1107','ESP',e_('Cuenca').intersection(box(-3.2,39.8,-1.9,40.8)),LC6,[AV1]); corta('1100-1108','ESP',e_('Cáceres').intersection(box(-7,39.7,-5.9,40.4)),LC6,[AV1])
ZGZ=e_('Zaragoza').intersection(box(-2.3,40.9,.4,42.05)).union(e_('Teruel').intersection(box(-1.6,40.75,.3,41.4))).union(e_('Navarra').intersection(box(-2,41.88,-1.3,42.2))).union(e_('Huesca').intersection(box(-.4,41.3,.45,41.72)))
SWZ=ZGZ.intersection(box(-2.3,40.9,-1.15,41.55)); TUD=ZGZ.intersection(e_('Navarra')); HUD='Taifa de Saragoça (Banu Hud)'; ANO_=T_('Aragão e Navarra')
corta('1100-1109','ESP',ZGZ,HUD,[ANB,AV1]); corta('1110-1117','ESP',ZGZ,AV1,[ANB]); corta('1118','ESP',TUD,AV1,[ANB]); corta('1118-1119','ESP',SWZ,AV1,[ANB])
LER=e_('Tarragona','Lérida').intersection(box(.15,40.5,1.0,41.75)).union(bola(.35,41.52,.2)); corta('1100-1101','ESP',LER,'Taifa de Lérida e Tortosa (Banu Hud)',[AV1])
corta('1100-1101','ESP',bola(.81,41.8,.13),'Taifa de Lérida e Tortosa (Banu Hud)',[BCN]); corta('1102-1104','ESP',bola(.81,41.8,.13),AV1,[BCN])
corta('1100-1101','ESP',e_('Valencia').union(e_('Castellón').intersection(box(-.8,39.6,.4,40.1))),'Senhorio de Valência (Jimena Díaz)',[AV1]); corta('1100-1105','ESP',bola(-1.01,39.88,.2),'Taifa de Alpuente (Banu Qasim)',None); corta('1100-1103','ESP',bola(-1.44,40.41,.35).intersection(e_('Teruel')),'Taifa de Albarracín (Banu Razin)',None)
corta('1100-1114','ESP',e_('Baleares'),'Taifa de Maiorca (Mubashir)',None); ren('1100-1103',ANB,ANP); ren('1100-1105',AV1,AV0)
for t_,n_ in (('1100-1105',AV0),): corta(t_,'ESP',None,n_,[AV1]); corta(t_,'PRT',None,n_,[AV1])
p_=lambda *n:adm('PRT',*n); POR=um('Condado Portucalense'); corta('1100-1110','PRT',p_('Santarém'),POR,[AV0,AV1]); ren('1100-1111',POR,'Condado Portucalense (Henrique da Borgonha)')
corta('1100-1110','PRT',None,'Condado Portucalense (Henrique da Borgonha)',[POR])
# --- Ilhas Britânicas: Moray e Galloway sem nome certo de senhor; as Ilhas de Magno da Noruega até agosto de 1103
[ren('1100-1124',n,'Moray (mormaers)') for n in T_('Moray')]; [ren('1100-1119',n,'Galloway (senhores gaélico-nórdicos)') for n in T_('Galloway')]
rt('1100-1102',('Reino das Ilhas','Reino de Man e'),'Reino das Ilhas (Magno III da Noruega)')
# --- Rússia: Novgorod e Rostov dos filhos de Monômaco, que reinou em Kiev desde abril de 1113
MON='Terras de Vladimir Monômaco (Pereiaslavl, Smolensk, Rostov e Novgorod)'
for n in T_('Rus de Kiev (Mstislau'): ren('1100-1112',n,MON); ren('1113-1124',n,'Rus de Kiev (Vladimir Monômaco)')
# --- Cáucaso: Caquétia até 1104, Baixa Cártlia até 1110, Tbilisi até a conquista de fevereiro de 1122
GEO_=um('Reino da Geórgia'); g_=lambda *n:adm('GEO',*n); SJB,SJM='Império Seljúcida (Barkiyaruq)','Império Seljúcida (Muhammad I)'
corta('1100-1103','GEO',g_('Kakheti'),'Reino da Caquétia e Herécia',[GEO_]); corta('1100-1104','GEO',g_('Kvemo Kartli'),SJB,[GEO_]); corta('1105-1109','GEO',g_('Kvemo Kartli'),SJM,[GEO_]); corta('1100-1121','GEO',bola(44.8,41.72,.17),'Tbilisi (conselho da cidade)',None)
# --- Levante: a conquista franca do litoral, cidade por cidade: Cesareia 1101, Tortosa 1102, Jubayl e Acre 1104, Trípoli 1109, Beirute e Sídon 1110, Tiro 1124; Latakia bizantina, menos em 1103, até 1108; Apameia 1106, al-Atharib 1110; Montreal 1115
FAT=um('Califado Fatímida'); REJ=um('Reino de Jerusalém'); ANT=um('Principado de Antioquia'); DMS=um('Emirado de Damasco'); ALP=um('Alepo'); LB,SY=NE['LBN'],NE['SYR']; TRI=T_('Condado de Trípoli'); AMR='Trípoli (Banu Ammar)'
corta('1100','ISR',box(34.6,32.1,35.05,32.65),FAT,[REJ]); corta('1100-1103','ISR',bola(35.09,32.95,.13).intersection(NE['ISR']),FAT,None); corta('1100-1123','LBN',bola(35.2,33.25,.14).intersection(LB),FAT,None)
for x_,y_ in ((35.37,33.55),(35.51,33.87)): corta('1100-1109','LBN',bola(x_,y_,.15).intersection(LB),FAT,None)
if TRI: corta('1100-1101','LBN SYR',None,AMR,TRI)
corta('1102-1108','LBN',bola(35.84,34.43,.13).intersection(LB),AMR,None); corta('1102-1103','LBN',bola(35.65,34.12,.12).intersection(LB),AMR,None)
for t_ in ('1100-1102','1104-1107'): corta(t_,'SYR',bola(35.8,35.53,.2).intersection(SY),BIZ,None)
ren('1100-1112',ALP,'Alepo (Ridwan)'); ren('1113-1117',ALP,'Alepo (filhos de Ridwan)'); ren('1118-1124',ALP,'Alepo (artúquidas)')
corta('1100-1105','SYR',SY.intersection(box(36.3,35.35,36.95,35.75)),'Alepo (Ridwan)',[ANT]); corta('1100-1109','SYR',SY.intersection(box(36.72,35.75,36.95,36.25)),'Alepo (Ridwan)',[ANT]); corta('1100-1112','SYR',bola(36.75,35.13,.4).intersection(SY),'Alepo (Ridwan)',[DMS])
corta('1100-1102','SYR',bola(36.7,34.73,.45).intersection(SY),'Homs (Janah al-Dawla)',None); ren('1100-1103',DMS,'Emirado de Damasco (Duqaq)')
corta('1100-1114','JOR',box(35.2,29.2,36.1,31.0),'Tribos árabes',[REJ])
for n in T_('Condado de Edessa'): ren('1100-1117',n,'Condado de Edessa (Balduíno II)')
corta('1100-1117','SYR TUR',None,'Condado de Edessa (Balduíno II)',['Condado de Edessa (Joscelino I)'])
corta('1101-1107','IRQ',bola(44.42,32.48,.75).intersection(NE['IRQ']),'Hillah (Banu Mazyad)',None)
# --- Quirguizes, Sibéria: como em 1125.
exec(open('africa68.py').read())
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0] in '?*': print('SEM NOME',y,a,n)
