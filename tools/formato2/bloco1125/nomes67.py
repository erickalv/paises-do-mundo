# Correções dos nomes por peça, 1125-1149. A divisão parte da de 1150 já corrigida (bloco 1150-1174) e muda só o que era diferente.
# Datas em 31/dez; artigos citados em docs/decisoes/2026-12-23-bloco-1125-1149.md.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Brandemburgo-Prússia'
T='1125-1149'; COI='Índia (Companhia Inglesa das Índias Orientais)'; NADA=None   # NADA: fica o mapa do app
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
def quem(n,ano=1150): return ' '.join(a for a in divide(ano) if a!='Z' and any(x==n for x,_,_ in divide(ano)[a]))   # países em que o nome aparece
def pt(f,txt):
    '''"lon lat;lon lat" -> pontos da facção f'''
    return [(*map(float,q.split()),f) for q in txt.split(';')]
bola=lambda x,y,r:Point(x,y).buffer(r); REI='Sacro Império Romano'
def km(n,g): print(n,'km²',round(km2(g))); return g
d66(T,' '.join(a for a in divide(1150) if a!='Z'))
RFE='Reino da França'; ESPA='Espanha'; RDN='República das Duas Nações'; DSA='Ducado de Saboia'; VEN='República de Veneza'; CZA='Czarado da Rússia'; NLS='República das Sete Províncias Unidas'; PIN='Povos indígenas do interior da América do Norte'; SUE='Suécia'; DNO='Dinamarca-Noruega'
MOG='Império Mogol'; RAJ0='Reinos rajputes (vassalos do Império Mogol)'; RAJ='Reinos rajputes (tributários dos maratas)'; BG0='Nababado de Bengala'; PER='Pérsia'; PBE='Países Baixos Espanhóis'; SAX='Eleitorado da Saxônia'; PBH='Países Baixos dos Habsburgo'; SOVI='Antiga Confederação Suíça'; SOF='Saboia (ocupação francesa)'; EPA='Estados Papais'
GDL,POL_='Grão-Ducado da Lituânia','Reino da Polônia'; RJP='Reinos rajputes (Mewar, Marwar, Amber e outros)'; MOI='Império Suri'
def ren(t,de,novo,paises=None):
    """troca o nome em todos os países onde ele aparece em 1150"""
    p=' '.join(paises) if isinstance(paises,list) else paises or quem(de)
    if not p: print('SEM EFEITO',t,de,'(não existe em 1150)'); return
    corta(t,p,None,novo,[de])
GPM='Grão-Principado de Moscou'
def tem(ini,ano=1150): return sorted({n for a in divide(ano) if a!='Z' for n,_,_ in divide(ano)[a] if n and n.startswith(ini)})   # nomes de 1150 que começam assim
def novo(nome,ano,*p):
    """a forma do OHM já repartida ou, se o país não a tem, a forma inteira"""
    try: return ohm(nome,ano,*p).buffer(.01)
    except AssertionError: return unary_union([r['g'] for r in OH.values() if r['n']==nome and r['y0']<=ano<=r['y1']]).buffer(.01)
def em(cc,*q): return NE[cc].intersection(unary_union([bola(*p) for p in q]))
def um(ini,*alt):
    """o primeiro nome de 1150 que começa assim"""
    for q in (ini,)+alt:
        l=tem(q)
        if l: return l[0]
    print('NOME NÃO ACHADO',ini); return ini
HOO='Horda de Ouro'; BIZ='Império Bizantino'; NIC='Império de Niceia'; T_=lambda *p: sorted({n for q in p for n in tem(q)})   # todos os nomes de 1150 que começam assim
def rt(t,p,novo_):
    """troca o nome de tudo o que em 1150 começa por p"""
    for n in T_(*([p] if isinstance(p,str) else p)): ren(t,n,novo_)
def seq(p,*l):
    """uma lista de (anos, nome) para tudo o que em 1150 começa por p"""
    for t,n in l: rt(t,p,n)
IMG='Império Mongol'; CHA='Canato de Chagatai'; MAM='Sultanato Mameluco'; CUM='Cumânia (confederação cumana)'; ALM='Califado Almóada'
SIB='Povos da Sibéria (evenques, iacutos, samoiedos e outros)'; TRB='Tribos da Mongólia (mongóis, queraítas, naimanes, merquites e tártaros)'; QKH='Kara Khitai (Liao Ocidental)'; KUH='Kara Khitai (Kuchlug)'
# --- China, 31/dez de cada ano: em 1125 os Song ainda tinham Taiyuan e, desde 1123, Yan (Pequim), que os Jin tomaram na virada do ano; Taiyuan caiu em setembro de 1126, Kaifeng em janeiro de 1127; Hebei em 1127-1128, Shandong em 1128-1129, Henan em 1130, Shaanxi depois de Fuping (outubro de 1130); Qi de 1130 a 1137; Henan e Shaanxi devolvidos aos Song em 1139 e retomados em 1140
JIN=um('Dinastia Jin'); SNG=um('Dinastia Song'); XIA=um('Xia Ocidental'); QI_='Da Qi (Liu Yu, vassalo dos Jin)'; ch=lambda *n: adm('CHN',*n)
SHX=ch('Shanxi').intersection(box(110,34.3,114.7,39.35)); YAN=ch('Beijing','Tianjin').union(ch('Hebei').intersection(box(114.9,38.95,118.6,40.6))); HEB=ch('Hebei').intersection(box(113.3,35.9,118.4,38.95))
SHD=ch('Shandong'); HEN=ch('Henan'); SHA=ch('Shaanxi').intersection(box(105,33.5,111.3,38.2)); GAN=ch('Gansu').intersection(box(102.3,33.6,109,37.2)).union(ch('Ningxia').intersection(box(105,35.1,107,36.6))); BAI=ch('Anhui','Jiangsu').intersection(box(114.5,32.5,121,35.2))
for t_,g_ in (('1125',YAN),('1125',SHX),('1125-1126',HEB),('1125-1127',SHD),('1125-1129',HEN.union(BAI)),('1125-1129',SHA.union(GAN)),('1139',HEN.union(SHA))): corta(t_,'CHN',g_,SNG,[JIN])
corta('1130-1136','CHN',SHD.union(HEN).union(BAI),QI_,[JIN]); corta('1131-1136','CHN',SHA,QI_,[JIN])
corta('1125-1130','CHN',ch('Qinghai').intersection(box(100.7,35.6,103.2,37.4)).union(ch('Gansu').intersection(box(102.6,35.2,104.3,36.4))),SNG,[XIA,'Império Mongol']); corta('1131-1135','CHN',ch('Qinghai').intersection(box(100.7,35.6,103.2,37.4)).union(ch('Gansu').intersection(box(102.6,35.2,104.3,36.4))),JIN,[XIA,'Império Mongol'])   # Xining e Lanzhou: Song até 1131, Xia desde 1136
ren('1125-1126',SNG,'Dinastia Song (norte)')
# Yelü Dashi em Kedun (vale do Orkhon) de 1124 a 1130; no Emil desde 1131-1132; Balasagun por volta de 1134; Kashgar, Khotan e Qocho vassalos depois
corta('1125-1129','MNG',bola(103.6,47.9,2.2).intersection(NE['MNG']),'Liao Ocidental (Yelü Dashi, em Kedun)',None)
for n in T_('Kara Khitai'): ren('1125-1130',n,'Canato Caracânida Oriental'); ren('1131-1133',n,'Canato Caracânida Oriental')
for n in T_('Canato Caracânida Oriental'): ren('1125-1133',n,'Canato Caracânida Oriental')
seq('Reino Uigur de Qocho',('1125-1131','Reino Uigur de Qocho'))
corta('1131-1133','CHN',bola(84.2,46.6,1.3).intersection(NE['CHN']),'Kara Khitai (Yelü Dashi, no Emil)',None)
# --- Coreia, Japão, Tibete, Dali, Đại Việt: como em 1150. Vijaya (Champa) com os khmers de 1145 a 1148
corta('1145-1148','VNM',NE['VNM'].intersection(box(107.3,13.2,109.6,16.3)),'Champa (ocupação khmer)',['Champa'])
# --- França: Bretanha de Conan III; Provença dos condes de Barcelona; Franco-Condado de Reinaldo III; Toulouse de Afonso Jordão
for n in T_('Ducado da Bretanha'): ren('1125-1147',n,'Ducado da Bretanha (Conan III)')
PRV=um('Condado da Provença'); [ren(t,PRV,'Condado da Provença ('+n+')') for t,n in (('1125-1130','Raimundo Berengário I'),('1131-1143','Berengário Raimundo'))]
seq('Condado de Flandres',('1125-1126','Condado de Flandres (Carlos, o Bom)'),('1127','Condado de Flandres (Guilherme Clito)')); seq('Franco-Condado',('1125-1126','Franco-Condado (Guilherme III)'),('1127-1147','Franco-Condado (Reinaldo III)'))
seq('Condado de Toulouse',('1125-1147','Condado de Toulouse (Afonso Jordão)'))
# --- Império: a Baviera de Henrique, o Negro, até dezembro de 1126, de Henrique, o Soberbo, até 1138 e dos Babenberg depois; a Áustria marca; a Marca do Norte de Alberto, o Urso, desde 1134; Meissen de Conrado desde 1123; os hevélios de Pribislau Henrique em Brandemburgo até 1150
seq('Ducado da Baviera',('1125','Ducado da Baviera (Henrique, o Negro)'),('1126-1137','Ducado da Baviera (Henrique, o Soberbo)'),('1138-1140','Ducado da Baviera (Leopoldo de Babenberg)'),('1141-1142','Ducado da Baviera (rei Conrado III)'))
seq('Marca da Áustria',('1125-1135','Marca da Áustria (Leopoldo III, o Santo)'),('1136-1140','Marca da Áustria (Leopoldo IV)')); seq('Marca da Estíria',('1125-1128','Marca da Estíria (Leopoldo, o Forte)'),('1129-1149','Marca da Estíria (Otacar III)'))
for n in T_('Marca do Norte'): ren('1125-1133',n,'Marca do Norte')
HEV=adm('DEU','Brandenburg').union(adm('DEU','Berlin')).intersection(box(12.3,52.2,13.5,53.0)); corta('1127-1149','DEU',HEV,'Hevélios (Pribislau Henrique)',None); corta('1125-1126','DEU',HEV,'Hevélios',None)
seq('Condado de Luxemburgo',('1125-1130','Condado de Luxemburgo (Guilherme I)'),('1131-1135','Condado de Luxemburgo (Conrado II)')); seq('Landgraviato da Turíngia',('1125-1130','Turíngia (condes ludovíngios)')); seq('Condado do Tirol',('1125-1139','Bispados de Trento e Brixen'))
JAG=lambda t: corta(t,'IDN',adm('IDN','Jawa Timur').intersection(box(112.3,-8.6,114.7,-6.8)),'Reino de Janggala',T_('Reino de Kediri')); JAG('1125-1135')
# os obotritas: Henrique de Lübeck até março de 1127, a guerra entre os filhos e Canuto Lavard até janeiro de 1131, Niklot no leste e Pribislau na Vágria (até a conquista de Henrique de Badwide, 1138-1139)
VAG=adm('DEU','Schleswig-Holstein').intersection(box(10.35,53.75,11.35,54.5)); OB_=T_('Obotritas')
for n in OB_: ren('1125-1126',n,'Obotritas (Henrique de Lübeck)'); ren('1127-1130',n,'Obotritas')
corta('1125-1126','DEU',VAG,'Obotritas (Henrique de Lübeck)',None); corta('1127-1130','DEU',VAG,'Obotritas',None); corta('1131-1137','DEU',VAG,'Vágria (Pribislau)',None)
# a Silésia da Polônia unida até outubro de 1138 e de Ladislau II até 1146
for n in T_('Polônia','Grande Polônia','Mazóvia'): corta('1125-1137','POL',None,'Polônia (Boleslau III, o Boca-Torta)',[n])
corta('1138-1145','POL',adm('POL','Lower Silesian','Opole','Silesian').buffer(.002),'Polônia (Ladislau II, o Exilado)',T_('Polônia'))
# --- Itália: Rogério II conde da Sicília e da Calábria, duque da Apúlia desde agosto de 1127, rei em dezembro de 1130; Bari de Grimoaldo até 1132; Cápua até 1134; Nápoles até o fim de 1137; os Abruzos em 1140
SIC=um('Reino da Sicília'); it=lambda *n: adm('ITA',*n); SUL_I=it('Napoli','Caserta','Salerno','Avellino','Benevento','Foggia','Bari','Barletta-Andria Trani','Brindisi','Lecce','Taranto','Potenza','Matera','Campobasso','Isernia'); ABR=it("L'Aquila",'Teramo','Pescara','Chieti')
ren('1130-1149',SIC,'Reino da Sicília (Rogério II)'); ren('1127-1129',SIC,'Sicília e Apúlia (Rogério II)'); ren('1125-1126',SIC,'Condado da Sicília (Rogério II)')
corta('1125-1126','ITA',SUL_I,'Ducado da Apúlia (Guilherme II)',None); corta('1125-1131','ITA',bola(16.87,41.1,.22).intersection(NE['ITA']),'Bari (Grimoaldo)',None)
corta('1125-1133','ITA',it('Caserta').union(bola(13.6,41.3,.3).intersection(NE['ITA'])),'Principado de Cápua (Roberto II)',None); corta('1125-1126','ITA',None,'Principado de Cápua (Jordão II)',['Principado de Cápua (Roberto II)']); corta('1125-1126','ITA',it('Lecce','Brindisi','Taranto'),'Principado de Taranto (Boemundo II)',None); corta('1125-1136','ITA',bola(14.25,40.85,.2).intersection(NE['ITA']),'Ducado de Nápoles',None)
corta('1125-1139','ITA',ABR,'Abruzos (condes normandos e locais)',[SIC]); corta('1125-1149','ITA',bola(14.78,41.13,.1),EPA,None)
# --- Ibéria: Urraca até março de 1126, Afonso VII depois; Afonso I, o Batalhador, com Navarra, Soria, a Rioja e (até 1127) Burgos; Barcelona e Aragão unidas em novembro de 1137; os almorávidas até as revoltas de 1144-1145; Coria 1142, Calatrava 1147, Almería e Tortosa 1147-1148, Lérida e Fraga 1149; Santarém e Lisboa 1147
e_=lambda *n:adm('ESP',*n); LCA='Leão e Castela (Afonso VII)'; LCU='Leão e Castela (Urraca)'; IMD='Múrcia e Valência (Ibn Mardanish)'; ALM=um('Califado Almóada'); NAV=um('Reino de Pamplona','Reino de Navarra'); ARA=um('Coroa de Arag','Reino de Arag'); POR=um('Reino de Portugal'); AV1='Império Almorávida (Ali ibn Yusuf)'; AV2='Império Almorávida (Tashfin e sucessores)'; ANB='Aragão e Navarra (Afonso I, o Batalhador)'; VAL='Valência e Múrcia (Ibn Iyad e outros)'; BCN='Condado de Barcelona'
LC_=T_('Leão e Castela')[0]; ren('1125',LC_,LCU)
CAT=e_('Barcelona','Gerona','Tarragona').union(e_('Lérida').intersection(box(.3,41.75,2,43)))
ren('1125-1133',ARA,ANB); ren('1125-1133',NAV,ANB); ren('1134-1136',ARA,'Reino de Aragão (Ramiro II)'); corta('1125-1136','ESP',CAT,BCN,[ANB,'Reino de Aragão (Ramiro II)'])
corta('1125-1133','ESP',e_('Soria','La Rioja'),ANB,None); corta('1125-1126','ESP',e_('Burgos'),ANB,None); corta('1134-1135','ESP',e_('Zaragoza').intersection(box(-1.9,41.0,-.4,42.1)),LCA,None)
for t_,a_ in (('1125-1142',AV1),('1143-1144',AV2)):
    [ren(t_,n,a_) for n in [ALM]+T_('Múrcia e Valência','Granada (almor','Ilhas Baleares','Banu Ghaniya','Málaga','Mértola')]
    corta(t_,'ESP',e_('Jaén').union(bola(-2.46,36.9,.45).intersection(NE['ESP'])),a_,None)
corta('1145-1146','ESP',e_('Murcia','Alicante','Albacete','Cuenca','Valencia','Castellón','Teruel'),VAL,[IMD]); corta('1145-1146','ESP',e_('Jaén').union(bola(-2.46,36.9,.45).intersection(NE['ESP'])),AV2,None)
corta('1145-1146','ESP',e_('Sevilla','Cádiz','Huelva'),AV2,None); corta('1145-1147','ESP',e_('Córdoba'),AV2,None); [ren('1145-1146',n,AV2) for n in T_('Ilhas Baleares','Banu Ghaniya')]
corta('1125-1142','ESP',e_('Tarragona','Lérida').intersection(box(.15,40.5,1.0,41.75)).union(bola(.35,41.52,.2)),AV1,None); corta('1143-1144','ESP',e_('Tarragona','Lérida').intersection(box(.15,40.5,1.0,41.75)).union(bola(.35,41.52,.2)),AV2,None)
corta('1145-1147','ESP',e_('Tarragona').intersection(box(.15,40.5,.8,41.05)),VAL,None); corta('1145-1148','ESP',e_('Lérida').intersection(box(.3,41.25,1.0,41.75)).union(bola(.35,41.52,.2)),'Lérida e Fraga (muçulmanas)',None)
corta('1125-1141','ESP',e_('Cáceres').intersection(box(-7,39.7,-5.9,40.4)),AV1,None); corta('1125-1142','ESP',e_('Ciudad Real'),AV1,None); corta('1143-1146','ESP',e_('Ciudad Real'),AV2,None)
corta('1145-1149','ESP',e_('Málaga'),'Málaga (Banu Hassun)',None); corta('1144-1149','ESP',e_('Badajoz'),'Badajoz (Banu Wazir e outros)',None)
p_=lambda *n:adm('PRT',*n); GAR=p_('Setúbal','Évora','Beja','Faro','Portalegre'); TEJ=p_('Lisboa','Santarém')
ren('1125-1127',POR,'Condado Portucalense (Teresa)'); ren('1128-1138',POR,'Condado Portucalense (Afonso Henriques)')
corta('1125-1142','PRT',GAR.union(TEJ),AV1,None); corta('1143','PRT',GAR,AV2,None); corta('1143-1146','PRT',TEJ,AV2,None); corta('1144-1149','PRT',p_('Évora','Portalegre'),'Badajoz (Banu Wazir e outros)',None); corta('1145','PRT',p_('Beja','Faro'),'Badajoz (Banu Wazir e outros)',None); corta('1144','PRT',p_('Beja','Faro'),'Mértola e Silves (Ibn Qasi)',None); corta('1146-1149','PRT',p_('Beja','Faro'),'Mértola e Silves (Ibn Qasi)',None); corta('1144-1146','PRT',p_('Setúbal'),AV2,None)
# --- Ilhas Britânicas: Henrique I até dezembro de 1135, Estêvão depois; Carlisle dos escoceses desde 1136 e a Nortúmbria desde 1139; Moray de Óengus até 1130; Galloway de Fergus
ING=um('Reino da Inglaterra'); ESC=um('Reino da Escócia')
ren('1125-1134',ING,'Reino da Inglaterra (Henrique I)'); corta('1125-1134','GBR',adm('GBR','Cumbria','Northumberland'),'Reino da Inglaterra (Henrique I)',[ESC]); corta('1135','GBR',adm('GBR','Cumbria','Northumberland'),ING,[ESC]); corta('1136-1138','GBR',adm('GBR','Northumberland'),ING,[ESC])
corta('1125-1129','GBR',adm('GBR','Moray').union(bola(-4.0,57.5,.45)).intersection(NE['GBR']).intersection(box(-4.6,57.1,-2.9,57.75)),'Moray (Óengus)',[ESC])
corta('1125-1149','GBR',adm('GBR','Dumfries and Galloway').intersection(box(-5.3,54.5,-4.0,55.2)),'Galloway (Fergus)',[ESC])
# --- Rússia: Novgorod e Rostov-Suzdal dentro da Rus de Mstislav até 1132; Novgorod só escolhe os príncipes desde 1136
MSK=um('Principado de Vladimir','Vladimir-Suzdal','Rostov-Suzdal'); NVG=um('República de Novgorod')
RSU=box(34.5,54.3,48.5,62.5); RS_=T_('Grão-Principado de Moscou','Principado de Rostov','Principado de Suzdal','Principado de Yaroslavl','Rostov e Suzdal'); corta('1125-1131','RUS',RSU,'Rus de Kiev (Mstislau, o Grande)',RS_); corta('1132-1149','RUS',RSU,'Rostov e Suzdal (Yuri Dolgoruki)',RS_)
ren('1125-1131',NVG,'Rus de Kiev (Mstislau, o Grande)'); ren('1132-1135',NVG,'Novgorod (príncipe Vsevolod)')
# --- Balcãs, Chipre, Creta: bizantinos como em 1150
# --- Levante: Damasco com Hama até 1129 e Homs até 1138 (Hama de Zengi em 1130-1132 e desde 1135); Alepo de Zengi desde junho de 1128; o leste do Orontes franco até 1135 e Harim até 1149; Banias dos assassinos 1126-1128, franca 1129-1131, de Damasco 1132-1139; Baalbek de Zengi 1139-1145; Kerak franca desde 1142 (senhorio de Montreal desde 1115)
REJ=um('Reino de Jerusalém'); ANT=um('Principado de Antioquia'); DMS='Emirado de Damasco (búridas)'; ZIM='Império Zênguida (Imad al-Din Zengi)'; NUR='Império Zênguida (Nur al-Din)'; sy=lambda x,y_,q:bola(x,y_,q).intersection(NE['SYR'])
ren('1125-1127',NUR,'Alepo (emires de Mosul)'); ren('1128-1145',NUR,ZIM)
corta('1125-1129','SYR',sy(36.75,35.13,.4),DMS,None); corta('1133-1134','SYR',sy(36.75,35.13,.4),DMS,None); corta('1125-1137','SYR',sy(36.7,34.73,.28),DMS,None); corta('1139-1145','LBN',bola(36.2,34.0,.15).intersection(NE['LBN']),ZIM,None)
corta('1125-1134','SYR',NE['SYR'].intersection(box(36.3,35.35,36.95,36.25)),ANT,None); corta('1135-1148','SYR',NE['SYR'].intersection(box(36.3,35.95,36.62,36.3)).union(NE['SYR'].intersection(box(36.3,35.35,36.5,35.6))),ANT,None)
corta('1125-1149','SYR',sy(36.57,35.27,.08),'Xaizar (Banu Munqidh)',None)
corta('1131-1149','SYR TUR',bola(37.6,36.7,.45),'Condado de Edessa (Joscelino II)',[ZIM,NUR]) ; corta('1125-1130','SYR TUR',bola(37.6,36.7,.45),'Condado de Edessa (Joscelino I)',[ZIM,NUR,'Alepo (emires de Mosul)'])
BAN=bola(35.69,33.25,.09); corta('1126-1128','SYR ISR LBN',BAN,'Nizaris da Síria (Banias)',None); corta('1125','SYR ISR LBN',BAN,DMS,None); corta('1132-1139','SYR ISR LBN',BAN,DMS,None)
# --- Quirguizes, Mongólia, Sibéria: como em 1150.
exec(open('africa67.py').read())
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0] in '?*': print('SEM NOME',y,a,n)
