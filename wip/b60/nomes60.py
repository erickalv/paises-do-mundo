# Correções dos nomes por peça, 1300-1324. A divisão parte da de 1325 já corrigida (bloco 1325-1349) e muda só o que era diferente.
# Datas em 31/dez; artigos citados em docs/decisoes/2026-12-24-bloco-1300-1324.md.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Brandemburgo-Prússia'
T='1300-1324'; COI='Índia (Companhia Inglesa das Índias Orientais)'; NADA=None   # NADA: fica o mapa do app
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
def quem(n,ano=1325): return ' '.join(a for a in divide(ano) if a!='Z' and any(x==n for x,_,_ in divide(ano)[a]))   # países em que o nome aparece
def pt(f,txt):
    '''"lon lat;lon lat" -> pontos da facção f'''
    return [(*map(float,q.split()),f) for q in txt.split(';')]
bola=lambda x,y,r:Point(x,y).buffer(r)
def km(n,g): print(n,'km²',round(km2(g))); return g
d59(T,' '.join(a for a in divide(1325) if a!='Z'))
RFE='Reino da França'; ESPA='Espanha'; RDN='República das Duas Nações'; DSA='Ducado de Saboia'; VEN='República de Veneza'; CZA='Czarado da Rússia'; NLS='República das Sete Províncias Unidas'; PIN='Povos indígenas do interior da América do Norte'; SUE='Suécia'; DNO='Dinamarca-Noruega'
MOG='Império Mogol'; RAJ0='Reinos rajputes (vassalos do Império Mogol)'; RAJ='Reinos rajputes (tributários dos maratas)'; BG0='Nababado de Bengala'; PER='Pérsia'; PBE='Países Baixos Espanhóis'; SAX='Eleitorado da Saxônia'; PBH='Países Baixos dos Habsburgo'; SOVI='Antiga Confederação Suíça'; SOF='Saboia (ocupação francesa)'; EPA='Estados Papais'
GDL,POL_='Grão-Ducado da Lituânia','Reino da Polônia'; RJP='Reinos rajputes (Mewar, Marwar, Amber e outros)'; MOI='Império Suri'
def ren(t,de,novo,paises=None):
    """troca o nome em todos os países onde ele aparece em 1325"""
    p=' '.join(paises) if isinstance(paises,list) else paises or quem(de)
    if not p: print('SEM EFEITO',t,de,'(não existe em 1325)'); return
    corta(t,p,None,novo,[de])
GPM='Grão-Principado de Moscou'
def tem(ini,ano=1325): return sorted({n for a in divide(ano) if a!='Z' for n,_,_ in divide(ano)[a] if n and n.startswith(ini)})   # nomes de 1325 que começam assim
def novo(nome,ano,*p):
    """a forma do OHM já repartida ou, se o país não a tem, a forma inteira"""
    try: return ohm(nome,ano,*p).buffer(.01)
    except AssertionError: return unary_union([r['g'] for r in OH.values() if r['n']==nome and r['y0']<=ano<=r['y1']]).buffer(.01)
def em(cc,*q): return NE[cc].intersection(unary_union([bola(*p) for p in q]))
def um(ini,*alt):
    """o primeiro nome de 1325 que começa assim"""
    for q in (ini,)+alt:
        l=tem(q)
        if l: return l[0]
    print('NOME NÃO ACHADO',ini); return ini
HOO='Horda de Ouro'; IO='Império Otomano'; BIZ='Império Bizantino'; G_=NE['GRC']; BOL=um('Reino da Boêmia'); HUN_=um('Reino da Hungria')
T_=lambda *p: sorted({n for q in p for n in tem(q)})   # todos os nomes de 1325 que começam assim
def rt(t,p,novo_):
    """troca o nome de tudo o que em 1325 começa por p"""
    for n in T_(*([p] if isinstance(p,str) else p)): ren(t,n,novo_)
MER='Sultanato Merínida'; CHA='Canato de Chagatai'; IC='ITA'; TSC='Senhorio de Verona (Della Scala)'
# --- Estepe e Rússia: Kolomna de Riazã até 1301 e de Moscou depois; Mozhaysk de Smolensk até 1303
RIA=um('Grão-Principado de Riaz','Principado de Riaz','Riaz'); SMO=um('Principado de Smolensk','Grão-Principado de Smolensk'); 
rt('1308-1322','Galícia e Vol','Galícia e Volínia (André e Leão II)'); rt('1301-1307','Galícia e Vol','Galícia e Volínia (Yuri I)'); rt('1300','Galícia e Vol','Galícia e Volínia (Leão I)')
# --- Polônia: Venceslau II e III até agosto de 1306; Łokietek em Cracóvia desde 1306, a Grande Polônia dos duques de Głogów até 1313; Pomerélia da Ordem desde novembro de 1308
PLK=um('Reino da Polônia','Polônia'); ORD=um('Estado da Ordem'); BO3='Polônia (Venceslau II e III da Boêmia)'; ren('1300-1305',PLK,BO3); ren('1306-1319',PLK,'Polônia (Vladislau Łokietek)')
# (Grande Polônia dos duques de Głogów: por cidades, em zonas60.py)
POM_=NE['POL'].intersection(box(17.0,53.35,19.3,54.9)); corta('1300-1305','POL',POM_,BO3,[ORD]); corta('1306-1307','POL',POM_,'Polônia (Vladislau Łokietek)',[ORD])
# --- Império: Habsburgo de Alberto I até maio de 1308; Boêmia de Venceslau II, III, Rodolfo, Henrique e João; Lusácias e Brandemburgo dos Ascânios até 1319
HFB='Terras dos Habsburgo (Frederico, o Belo)'; ren('1300-1307',HFB,'Terras dos Habsburgo (Alberto I)'); HTK='Tirol, Caríntia e Carníola (Henrique)'; ren('1300-1309',HTK,'Tirol, Caríntia e Carníola (filhos de Meinhard II)')
ren('1300-1305',BOL,'Reino da Boêmia (Venceslau II e III)'); ren('1306',BOL,'Reino da Boêmia (Rodolfo de Habsburgo)'); ren('1307-1309',BOL,'Reino da Boêmia (Henrique da Caríntia)')
BRA=[n for n in T_('Marca de Brandemb','Margraviato de Brandemb','Eleitorado de Brandemb') if 'Ansbach' not in n and 'Kulmbach' not in n]; BRW='Marca de Brandemburgo (dinastia ascânia)'
for n in BRA: ren('1300-1319',n,BRW); ren('1320-1322',n,'Marca de Brandemburgo (interregno)')
corta('1300-1318','DEU POL',bola(14.85,51.15,.42),BRW,[BOL,'Reino da Boêmia (Venceslau II e III)','Reino da Boêmia (Rodolfo de Habsburgo)','Reino da Boêmia (Henrique da Caríntia)','Ducados de Świdnica e Jawor']+T_('Alta Lus'))
TUR=T_('Turíngia e Meissen','Meissen'); [ren('1300-1306',n,'Turíngia e Meissen (disputados entre os Wettin e o rei)') for n in TUR]; [ren('1307-1322',n,'Turíngia e Meissen (Frederico I)') for n in TUR]
BBX=T_('Baixa Baviera'); ABX=T_('Alta Baviera'); [ren('1300-1309',n,'Baixa Baviera (Otão III e Estêvão I)') for n in BBX]; [ren('1300-1316',n,'Alta Baviera (Rodolfo I e Luís IV)') for n in ABX]
corta('1300-1324','CHE',NE['CHE'].intersection(box(6.7,45.8,10.5,47.9)),NADA,None) if 0 else None
# --- Países Baixos: Holanda com Hainaut desde 1299; Luxemburgo de Henrique VII até 1310 (João conde em 1310); Flandres ocupada pela França de 1300 a julho de 1302 e as três castelanias francesas desde 1304
FLA=T_('Condado de Flandres','Flandres'); [ren('1300-1301',n,'Flandres (ocupação francesa)') for n in FLA]; [ren('1302-1304',n,'Condado de Flandres (Guido e Filipe de Dampierre)') for n in FLA]; [ren('1305-1321',n,'Condado de Flandres (Roberto III)') for n in FLA]
corta('1302-1303','FRA',bola(3.06,50.55,.22),'Condado de Flandres (Guido e Filipe de Dampierre)',[RFE]); rt('1300-1309','Condado de Luxemburgo','Condado de Luxemburgo (Henrique VII)')
# --- França: Lyon do arcebispo até 1312; Franco-Condado de Joana II com o rei; Borgonha dos duques capetianos; Guiena ocupada pela França até maio de 1303
corta('1300-1311','FRA',bola(4.78,45.76,.12),'Arcebispado de Lyon',[RFE]); rt('1300-1302','Franco-Condado','Franco-Condado (administração francesa)'); GUI=T_('Guiena'); [ren('1300-1302',n,'Guiena (ocupação francesa)') for n in GUI]
ren('1300-1311','Ducado da Bretanha (João III)','Ducado da Bretanha (João II e Artur II)'); rt('1300-1318','Delfinado','Delfinado (Humberto I e João II)'); rt('1319-1324','Delfinado','Delfinado (Guigues VIII)')
# --- Nápoles e Sicília: Carlos II até maio de 1309; paz de Caltabellotta em agosto de 1302; Sardenha pisana, genovesa e dos juízes até a conquista aragonesa de 1323-1324
rt('1300-1308','Reino de Nápoles','Reino de Nápoles (Carlos II)'); ARA='Coroa de Aragão'; SAR=NE['ITA'].intersection(box(8,38.8,9.9,41.35))
corta('1300-1323','ITA',SAR,'República de Pisa',[ARA]); corta('1300-1323','ITA',adm('ITA','Oristrano').union(bola(8.6,39.95,.3)),'Juizado de Arborea',['República de Pisa',ARA]); corta('1300-1323','ITA',bola(8.55,40.72,.33),'Sassari e senhorios genoveses (Doria e Malaspina)',['República de Pisa',ARA]); corta('1324','ITA',bola(9.11,39.22,.1),'República de Pisa',[ARA])
# --- Lombardia, Vêneto e Toscana
MIL='Senhorio de Milão (Visconti)'; GEN='República de Gênova'; EPA='Estados Papais'; FER=T_('Marquesado de Ferrara','Ferrara'); SCA=um('Senhorio de Verona','Verona'); VEN='República de Veneza'; FLO=um('República de Florença'); PIS='República de Pisa'
ren('1302-1310',MIL,'Senhorio de Milão (Della Torre)'); [ren('1309-1316',n,'Ferrara (Estados Papais)') for n in FER]
CAR='Senhorio de Pádua (Carrara)'; ren('1300-1317',CAR,'Comuna de Pádua'); corta('1300-1310','ITA',adm('ITA','Vicenza'),'Comuna de Pádua',[SCA]); rt('1300-1311','Senhorio de Treviso','Senhorio de Treviso (Da Camino)'); rt('1312-1324','Senhorio de Treviso','Comuna de Treviso')
CASL='Senhorio de Lucca (Castruccio Castracani)'; ren('1300-1313',CASL,'Comuna de Lucca'); ren('1314-1315',CASL,'Lucca e Pisa (Uguccione della Faggiuola)'); rt('1300-1320','Senhorio de Arezzo','Comuna de Arezzo'); corta('1300-1323','ITA',bola(10.92,43.95,.15),'Comuna de Pistoia',[CASL,'Comuna de Lucca'])
MOF=T_('Marquesado de Monferrato','Monferrato'); [ren('1300-1304',n,'Marquesado de Monferrato (Aleramici)') for n in MOF]
# --- Ibéria: Gibraltar granadina até setembro de 1309; Múrcia oriental com Aragão até maio de 1305; Ceuta granadina de 1306 a julho de 1309
CAS=um('Coroa de Castela'); GRA=um('Reino de Granada','Emirado de Granada'); corta('1300-1308','ESP GIB',bola(-5.35,36.14,.05),GRA,[CAS]); corta('1300-1303','ESP',adm('ESP','Murcia').union(adm('ESP','Alicante')),ARA,[CAS]); corta('1306-1308','ESP MAR',bola(-5.31,35.88,.12),GRA,[MER,CAS]+T_('Ceuta'))
# --- Escócia e Irlanda: administração inglesa de 1304 a 1306; Berwick inglesa até abril de 1318, Edimburgo até março de 1314; Man inglesa até 1317, menos 1313; Eduardo Bruce no Ulster de 1315 a 1317
ESC='Reino da Escócia'; ING=um('Reino da Inglaterra'); SULE=adm('GBR','Scottish Borders','Dumfries and Galloway','East Lothian','Midlothian','Edinburgh','West Lothian')
corta('1300-1303','GBR',SULE,'Sul da Escócia (ocupação inglesa)',[ESC]); ren('1304-1306',ESC,'Escócia (administração inglesa)'); corta('1307-1313','GBR',SULE,'Sul da Escócia (ocupação inglesa)',[ESC]); corta('1314-1317','GBR',bola(-2.0,55.78,.12),ING,[ESC])
MAN_=' '.join(a for a in ('IMN','GBR') if a in D[1310]); MANG=NE['IMN'] if 'IMN' in NE else bola(-4.55,54.23,.35); corta('1300-1312 1314-1316',MAN_,MANG,ING,[ESC]); corta('1315-1317','IRL GBR',bola(-6.2,54.6,.75),'Ulster (Eduardo Bruce)',None)
# --- Escandinávia: Suécia de Birger até 1318, partida com os irmãos de 1310 a 1317
SWG='Reino da Suécia (Magnus IV)'; ren('1300-1309 1318',SWG,'Reino da Suécia (Birger)'); ren('1310-1317',SWG,'Reino da Suécia (partilhado entre Birger, Érico e Valdemar)')
# --- Hungria: Máté Csák no noroeste até março de 1321; Ladislau Kán na Transilvânia até 1315; Dragutin e Vladislau II na Sírmia e Belgrado; Croácia dos Šubić até 1322
HUN_=um('Reino da Hungria'); # (Csák, Kán, Dragutin e Šubić: por cidades, em zonas60.py)
rt('1300-1321','Banato da Bósnia','Croácia e Bósnia (Šubić)')
# --- Bálcãs: Bulgária de Teodoro Svetoslav; Durazzo sérvia até 1303; Atenas dos de la Roche e de Brienne até março de 1311; Tessália de João II até 1318
rt('1300-1321','Império Búlgaro','Império Búlgaro (Teodoro Svetoslav)'); rt('1322','Império Búlgaro','Império Búlgaro (Jorge II)'); SRK='Reino da Sérvia'; rt('1300-1303','Durazzo',SRK)
ATE=T_('Ducado de Atenas'); [ren('1300-1307',n,'Ducado de Atenas (De la Roche)') for n in ATE]; [ren('1308-1310',n,'Ducado de Atenas (Gualtério de Brienne)') for n in ATE]
TES=T_('Tessália'); [ren('1300-1317',n,'Tessália (Angelos)') for n in TES]; EPI=T_('Despotado do Épiro'); [ren('1300-1317',n,'Despotado do Épiro (Tomás)') for n in EPI]; rt('1300-1303',('Quios','Chios'),BIZ)
ROD=T_('Rodes'); [ren('1300-1309',n,BIZ) for n in ROD]
# --- Oriente: Ilcanato inteiro; Chagatai com o reino de Kaidu e Chapar até 1306
GEO_=T_('Reino da Geórgia'); corta('1300-1324','GEO',box(41.5,41.7,43.4,43.3),'Reino de Imereti',GEO_)
[ren('1300-1324',n,CHA) for n in T_('Mogulistão','Kashgar e Khotan')]   # o Mogulistão só nasce em 1347
corta('1300-1305','KAZ KGZ CHN MNG',Polygon([(74.0,42.2),(76.5,42.2),(80.2,42.1),(84.5,43.2),(88.5,44.4),(91.5,46.0),(90.0,48.3),(87.3,49.2),(83.0,50.3),(79.5,50.8),(76.0,49.2),(73.8,46.6),(71.0,44.2),(69.6,43.2),(69.9,42.4),(71.5,42.3)]),'Ulus de Ögedei (Kaidu e Chapar)',None)
# --- Índia e sudeste da Ásia: as anexações de Délhi e os reinos entram por cidades em zonas60.py; Hue de Champa até 1306; Myinsaing até 1312; Kurunegala desde c. 1300
corta('1300-1305','VNM',adm('VNM','Quảng Trị','Thừa Thiên - Huế'),'Champa',T_('Đại Việt'))
rt('1300-1312','Reino de Pinya','Reino de Myinsaing'); rt('1300-1314','Reino de Sagaing','Reino de Myinsaing'); rt('1313-1314','Reino de Sagaing','Reino de Pinya')
# --- Caffa: tomada por Tokhta em 1308 e refundada pelos genoveses cinco anos depois. Wikipedia: Gazaria (Genoese colonies)
corta('1308-1312','UKR RUS',None,HOO,['Gazária (colônias genovesas)'])
# --- Moscou de Daniel e dos filhos: principado pequeno dentro das terras do grão-príncipe de Vladimir até 1327 (funda.txt dá o nome Vladimir ao grão-principado). Wikipedia: Principality of Moscow, Daniel of Moscow, Yury of Moscow
corta('1300','RUS',bola(37.6,55.75,.6),'Principado de Moscou',[GPM]); corta('1301','RUS',unary_union([bola(37.6,55.75,.6),bola(38.78,55.08,.3)]),'Principado de Moscou',[GPM]); corta('1302','RUS',unary_union([bola(37.6,55.75,.6),bola(38.78,55.08,.3),bola(38.85,56.74,.4)]),'Principado de Moscou',[GPM]); corta('1303-1324','RUS',unary_union([bola(37.6,55.75,.6),bola(38.78,55.08,.3),bola(38.85,56.74,.4),bola(36.02,55.5,.35)]),'Principado de Moscou',[GPM])
MOS_='Principado de Moscou'; corta('1300','RUS',bola(38.78,55.08,.3),RIA,[MOS_,GPM]); corta('1300-1301','RUS',bola(38.85,56.74,.4),GPM,[MOS_]); corta('1300-1302','RUS',bola(36.02,55.5,.35),SMO,[MOS_,GPM])   # a base de 1325 já traz o principado inteiro
corta('1300-1324','GRC',box(20.2,37.55,21.05,38.9),'Cefalônia e Zacinto (Orsini)',None)   # com Lêucade desde 1295. Wikipedia: County Palatine of Cephalonia and Zakynthos, Lefkada
for t_ in ('1300-1308','1311-1317'): corta(t_,'DZA',None,'Haféssidas de Bugia e Constantina',['Reino Haféssida de Túnis'])   # Wikipedia: Hafsids of Béjaïa
corta('1301-1324','RUS',bola(38.78,55.08,.3),MOS_,[RIA])   # Kolomna
# --- Vale do Pó: Módena e Reggio dos Este até janeiro de 1306; Parma de Giberto da Correggio de 1303 a 1316; Piacenza de Alberto Scotti até 1313; Cremona dos Cavalcabò até novembro de 1322; papais só desde 1322 (Reggio em 1326)
EPA_=T_('Estados Papais'); BON_=T_('Senhorio de Mântua'); MI_=tem('Senhorio de Milão'); FER_='Marquesado de Ferrara'
corta('1300-1305','ITA',adm('ITA','Modena'),FER_,BON_+EPA_); corta('1306-1311','ITA',adm('ITA','Modena'),'Comuna de Módena',BON_+EPA_)
corta('1300-1305','ITA',adm('ITA','Reggio Emilia'),FER_,EPA_); corta('1306-1324','ITA',adm('ITA','Reggio Emilia'),'Comuna de Reggio',EPA_)
corta('1300-1302','ITA',adm('ITA','Parma'),'Comuna de Parma',EPA_); corta('1303-1315','ITA',adm('ITA','Parma'),'Senhorio de Parma (Giberto da Correggio)',EPA_); corta('1316-1321','ITA',adm('ITA','Parma'),'Comuna de Parma',EPA_)
corta('1300-1312','ITA',adm('ITA','Piacenza'),'Senhorio de Piacenza (Scotti)',EPA_); corta('1313-1321','ITA',adm('ITA','Piacenza'),'Senhorio de Milão (Visconti)',EPA_)
corta('1300-1321','ITA',adm('ITA','Cremona'),'Senhorio de Cremona (Cavalcabò)',['Senhorio de Milão (Visconti)','Senhorio de Milão (Della Torre)'])
corta('1300-1301','ITA',adm('ITA','Ravenna').union(bola(11.71,44.36,.2)),'Faenza e Imola (Maghinardo Pagani)',['Imola (Alidosi)','Faenza (Manfredi)']); corta('1302-1312','ITA',None,'Estados Papais',['Faenza (Manfredi)']); corta('1311-1324','ITA',None,'Estados Papais',['Imola (Alidosi)'])
# --- Vidin dos Shishman, semi-independente até Miguel virar tsar em 1323. Wikipedia: Shishman of Vidin
corta('1300-1322','BGR SRB ROU',adm('BGR','Vidin','Montana').union(box(21.6,43.4,22.9,44.8)),'Despotado de Vidin (Shishman)',['Império Búlgaro (Teodoro Svetoslav)','Império Búlgaro (Jorge II)','Império Búlgaro (João Alexandre)'])
exec(open('africa60.py').read())
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0] in '?*': print('SEM NOME',y,a,n)
