# Correções dos nomes por peça, 1500-1524. A divisão parte da de 1525 já corrigida (bloco 1525-1549) e muda só o que era diferente.
# Datas em 31/dez; artigos citados em docs/decisoes/2026-12-23-bloco-1500-1524.md.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Brandemburgo-Prússia'
T='1500-1524'; COI='Índia (Companhia Inglesa das Índias Orientais)'; NADA=None   # NADA: fica o mapa do app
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
def quem(n,ano=1525): return ' '.join(a for a in divide(ano) if a!='Z' and any(x==n for x,_,_ in divide(ano)[a]))   # países em que o nome aparece
def pt(f,txt):
    '''"lon lat;lon lat" -> pontos da facção f'''
    return [(*map(float,q.split()),f) for q in txt.split(';')]
bola=lambda x,y,r:Point(x,y).buffer(r)
def km(n,g): print(n,'km²',round(km2(g))); return g
d51(T,' '.join(a for a in divide(1525) if a!='Z'))
RFE='Reino da França'; ESPA='Espanha'; RDN='República das Duas Nações'; DSA='Ducado de Saboia'; VEN='República de Veneza'; CZA='Czarado da Rússia'; NLS='República das Sete Províncias Unidas'; PIN='Povos indígenas do interior da América do Norte'; SUE='Suécia'; DNO='Dinamarca-Noruega'
MOG='Império Mogol'; RAJ0='Reinos rajputes (vassalos do Império Mogol)'; RAJ='Reinos rajputes (tributários dos maratas)'; BG0='Nababado de Bengala'; PER='Pérsia'; PBE='Países Baixos Espanhóis'; SAX='Eleitorado da Saxônia'; PBH='Países Baixos dos Habsburgo'; SOVI='Antiga Confederação Suíça'; SOF='Saboia (ocupação francesa)'; EPA='Estados Papais'
GDL,POL_='Grão-Ducado da Lituânia','Reino da Polônia'; RJP='Reinos rajputes (Mewar, Marwar, Amber e outros)'; MOI='Império Suri'
def ren(t,de,novo,paises=None):
    """troca o nome em todos os países onde ele aparece em 1525"""
    p=' '.join(paises) if isinstance(paises,list) else paises or quem(de)
    if not p: print('SEM EFEITO',t,de,'(não existe em 1525)'); return
    corta(t,p,None,novo,[de])
GPM='Grão-Principado de Moscou'
def tem(ini,ano=1525): return sorted({n for a in divide(ano) if a!='Z' for n,_,_ in divide(ano)[a] if n and n.startswith(ini)})   # nomes de 1525 que começam assim
# --- Rússia e Báltico: Pskov até janeiro de 1510, Riazã até 1521, a Ordem Teutônica até abril de 1525 (Smolensk em 'les')
corta('1500-1509','RUS EST LVA BLR',ohm('Pskov Republic',1509).buffer(.01) if any(r['n']=='Pskov Republic' for r in OH.values()) else cl('Pskov Republic',1509),'República de Pskov',[GPM])
corta('1500-1520','RUS',ohm('Principality of Ryazan',1510).buffer(.01),'Grão-Principado de Riazã',[GPM])
for n in tem('Ducado da Prússia'): ren(T,n,'Estado da Ordem Teutônica (vassalo da Polônia)')
# --- Estepe: a Grande Horda até junho de 1502; os cazaques só avançam para oeste do Emba por volta de 1520
GHO=ohm('Great Horde',1500).buffer(.01); corta('1500-1501','RUS KAZ',GHO,'Grande Horda',tem('Canato de Astracã')+tem('Grande Horda Nogai')+tem('Campos Selvagens'))
NOG=ohm('Nogai Horde',1510).buffer(.01); corta('1500-1519','KAZ RUS',NOG,'Grande Horda Nogai',tem('Canato Cazaque'))
# --- Boêmia, Hungria e Áustria: como em 1525 (as cidades do Danúbio em 'hung'); a Moldávia na Pocútia de 1502 a 1505
corta('1502-1504','UKR',NE['UKR'].intersection(box(24.7,48.0,25.9,48.75)),'Principado da Moldávia',[POL_])
# --- Veneza: o Levante e a terra firme na guerra da Liga de Cambrai
corta('1500-1521','GRC',box(26.2,36.45,26.5,36.65),VEN,[IO])   # Astipaleia (Querini), otomana desde 1522
corta('1500','ALB',NE['ALB'].intersection(bola(19.47,41.33,.1)),VEN,[IO])   # Durazzo, até agosto de 1501
corta('1502','GRC',NE['GRC'].intersection(box(20.5,38.5,20.78,38.9)),VEN,[IO])   # Santa Maura (Lêucade), agosto de 1502 a 1503
corta('1500-1521','GRC',ohm('Knights Hospitaller',1510).buffer(.01),'Rodes e Dodecaneso (Cavaleiros Hospitalários)',[IO]); corta('1500-1521','TUR',NE['TUR'].intersection(bola(27.43,37.03,.09)),'Rodes e Dodecaneso (Cavaleiros Hospitalários)',[IO])   # Bodrum
_ap=lambda *p:NE['ITA'].intersection(unary_union([bola(*q) for q in p]))
corta('1500-1508','ITA',_ap((16.42,41.27,.07),(17.1,41.05,.06),(17.22,40.99,.05),(17.3,40.95,.07),(17.94,40.63,.09),(18.49,40.15,.07)),VEN,[ESPA])   # Trani, Mola, Polignano, Monopoli, Brindisi e Otranto
corta('1500-1508','ITA',NE['ITA'].intersection(unary_union([bola(11.04,45.87,.1),bola(10.85,45.89,.06),bola(11.0,45.76,.05)])),VEN,[AH,'Terras dos Habsburgo (Áustria)','Príncipe-Bispado de Trento'])   # Rovereto, Riva e Ala
corta('1500-1510','ITA',NE['ITA'].intersection(unary_union([bola(12.13,46.54,.09),bola(13.5,45.89,.06)])),VEN,[AH,'Terras dos Habsburgo (Áustria)'])   # Ampezzo e Gradisca, até 1511
corta('1508','ITA SVN',unary_union([bola(13.78,45.65,.08),bola(13.62,45.95,.08)]),VEN,[AH,'Terras dos Habsburgo (Áustria)'])   # Trieste e Gorízia
VER,BRE,BGA=adm('ITA','Verona'),adm('ITA','Brescia'),adm('ITA','Bergamo'); CRM=NE['ITA'].intersection(bola(9.69,45.36,.1)); FRV='Bérgamo, Bréscia e Crema (ocupação francesa)'
corta('1509-1511','ITA',unary_union([BRE,BGA,CRM]),FRV,[VEN]); corta('1512-1515','ITA',BRE,'Bréscia (guarnição espanhola)',[VEN]); corta('1513','ITA',BGA,'Bréscia (guarnição espanhola)',[VEN]); corta('1509-1516','ITA',VER,'Verona (ocupação imperial)',[VEN])
corta('1500-1508','ITA',adm('ITA','Cremona'),VEN,None)
# --- Milão: francesa desde 1500; Maximiliano Sforza com os suíços de 1512 a 1515; Francisco I; Francisco II Sforza de novembro de 1521 a outubro de 1524
MIS='Ducado de Milão (Sforza)'; MIF='Ducado de Milão (sob a França)'; ren('1500-1511',MIS,MIF); ren('1515-1520',MIS,MIF)
corta('1524','ITA',NE['ITA'].intersection(unary_union([bola(9.19,45.46,.3),bola(8.75,45.4,.3),bola(9.0,45.6,.25)])),MIF,[MIS])   # Pavia, Lodi e Cremona resistem
PPR=adm('ITA','Parma','Piacenza'); corta('1500-1511','ITA',PPR,MIF,[EPA]); corta('1515-1520','ITA',PPR,MIF,[EPA])
corta('1500-1511','ITA',adm('ITA','Sondrio'),MIF); corta('1500-1511','CHE',unary_union([bola(8.96,46.0,.13),bola(8.98,45.87,.09),bola(8.8,46.17,.1)]).intersection(NE['CHE']),MIF)   # Valtelina, Lugano, Mendrísio e Locarno
# --- Gênova (com a Córsega): da França até 1512 e de 1515 a maio de 1522
corta('1500-1511 1515-1521','ITA FRA',None,'Gênova (domínio francês)',['República de Gênova'])
# --- Toscana e Romanha
corta('1500-1508','ITA',adm('ITA','Pisa').intersection(bola(10.42,43.7,.2)),'República de Pisa',['República de Florença'])
CBO='Ducado da Romanha (César Bórgia)'; RIM,FAE,PES,CAM=adm('ITA','Rimini'),bola(11.88,44.29,.15),bola(12.87,43.88,.14),bola(13.07,43.13,.2)
corta('1500-1502','ITA',adm('ITA','Forlì-Cesena').union(bola(11.71,44.35,.12)),CBO,[EPA]); corta('1500-1502','ITA',RIM,CBO,[EPA]); corta('1501-1502','ITA',FAE,CBO,[EPA]); corta('1500','ITA',FAE,'Faenza (Manfredi)',[EPA])
corta('1500-1508','ITA',adm('ITA','Ravenna').difference(FAE).difference(bola(11.71,44.35,.12)),VEN,[EPA]); corta('1503-1508','ITA',RIM.union(FAE),VEN,[EPA])   # Ravena e Cérvia; Rimini e Faenza
URB='Ducado de Urbino'; corta('1502','ITA',None,CBO,[URB]); corta('1516-1520','ITA',None,'Urbino (governo dos Médici)',[URB])
corta('1500-1502','ITA',PES,CBO,[URB]); corta('1503-1511','ITA',PES,'Senhorio de Pesaro (Sforza)',[URB]); corta('1512','ITA',PES,EPA,[URB])
corta('1502','ITA',CAM,CBO); corta('1500-1501 1503-1514','ITA',None,'Senhorio de Camerino',['Ducado de Camerino'])
corta('1500-1505 1511','ITA',adm('ITA','Bologna').difference(bola(11.71,44.35,.12)),'Bolonha (Bentivoglio)',[EPA])   # Júlio II entra em novembro de 1506; os Bentivoglio voltam de maio de 1511 a junho de 1512
MOD_=tem('Ducado de Ferrara')+tem('Ducado de Módena'); MO_=MOD_[0]
corta('1500-1509','ITA',adm('ITA','Modena'),MO_,[EPA]); corta('1513-1522','ITA',adm('ITA','Reggio Emilia').intersection(bola(10.63,44.7,.2)),EPA,MOD_)   # Módena papal ou imperial desde agosto de 1510
# --- Nápoles: Frederico até 1501, a partilha e a guerra até dezembro de 1503
NAP=adm('ITA',*[x for x in ('Napoli','Caserta','Benevento','Avellino','Salerno','Potenza','Matera','Cosenza','Crotone','Catanzaro','Vibo Valentia','Reggio Calabria','Foggia','Bari','Barletta-Andria Trani','Taranto','Brindisi','Lecce','Campobasso','Isernia',"L'Aquila",'Teramo','Pescara','Chieti') if x in ADM['ITA']])
corta('1500','ITA',NAP,'Reino de Nápoles (Frederico de Aragão)',[ESPA]); corta('1501-1502','ITA',NAP,'Reino de Nápoles (disputado entre França e Espanha)',[ESPA])
# --- Espanha: as coroas de Castela e Aragão até 1516; Navarra até julho de 1512; Fuenterrabía francesa de outubro de 1521 a março de 1524
CEA='Espanha (Coroas de Castela e Aragão)'; ren('1500-1515',ESPA,CEA)
corta('1500-1511','ESP',adm('ESP','Navarra').buffer(.002),'Reino de Navarra',[CEA]); corta('1521-1523','ESP',NE['ESP'].intersection(bola(-1.79,43.35,.06)),'Fuenterrabía (ocupação francesa)',[ESPA])
# --- França: Tournai francesa até setembro de 1513, inglesa até fevereiro de 1519, francesa de novo até o fim de 1521
TOU=NE['BEL'].intersection(bola(3.39,50.61,.13)); corta('1500-1512 1519-1520','BEL',TOU,RFE,[PBH]); corta('1513-1518','BEL',TOU,'Tournai (Inglaterra)',[PBH])
# --- Países Baixos: a Frísia do duque da Saxônia (1498-1515), de Gueldres e Carlos V; Groninga de Edzardo (1506-1514) e de Gueldres
FRI=adm('NLD','Friesland'); GRO=adm('NLD','Groningen'); GUE='Ducado de Gueldres'; UTB='Principado-Bispado de Utrecht'
corta('1500-1514','NLD',FRI,'Frísia (governo do duque da Saxônia)'); corta('1515-1522','NLD',FRI,'Frísia (disputada entre Gueldres e Habsburgos)')
corta('1500-1505','NLD',GRO,'Groninga e Ommelanden'); corta('1506-1513','NLD',GRO,'Groninga (Edzardo I da Frísia Oriental)'); corta('1500-1521','NLD',adm('NLD','Drenthe'),UTB,[GUE])
corta('1522-1524','NLD',NE['NLD'].intersection(bola(6.1,52.5,.17)),GUE,[UTB])   # Zwolle
# --- Suíça: Basileia (junho) e Schaffhausen (agosto) entram na Confederação em 1501
corta('1500','CHE',NE['CHE'].intersection(bola(7.62,47.53,.1)),'Cidade Livre Imperial de Basileia',[SOVI]); corta('1500','CHE',adm('CHE','Schaffhausen'),'Cidade Livre Imperial de Schaffhausen',[SOVI])
CNZ='Cidade Livre Imperial de Constança'; corta(T,'DEU',d3(CNZ,1530,'DEU'),CNZ,[AH,'Terras dos Habsburgo (Áustria)'])   # cidade livre até 1548; os Habsburgo só tinham o entorno
# --- Sacro Império: Württemberg de Ulrico até 1519; Baviera-Landshut até a guerra de sucessão (1504-1505); Cleves-Mark e Jülich-Berg unidos em 1521; Hildesheim inteiro até a guerra de 1519-1523
WUA='Ducado de Württemberg (governo austríaco)'; corta('1500-1518','DEU',None,'Ducado de Württemberg',[WUA]); corta('1519','DEU',None,'Württemberg (ocupação da Liga da Suábia)',[WUA])
BAV='Ducado da Baviera'; NEU=tem('Ducado do Palatinado-Neuburgo')
LSP=pt('l','12.15 48.54;11.43 48.76;12.83 48.16;13.04 48.26;13.43 48.46;13.49 48.21;12.68 48.23;11.91 48.31;12.35 48.45;12.94 48.43;12.76 48.4;10.92 48.69;11.18 48.74;10.43 48.57;12.23 48.06;12.13 47.86;12.39 47.45;12.17 47.58;11.94 48.47;12.5 48.63;11.19 49.14;11.75 49.5;11.13 48.46;11.88 47.44')
LSP+=pt('m','11.58 48.14;12.57 48.88;12.96 48.83;11.89 48.92;11.88 48.82;11.62 48.77;11.43 48.26;11.34 48.0;11.14 47.84;11.56 47.76;10.9 47.81;10.87 48.05;11.51 48.53;13.13 48.97;12.88 49.08;12.05 49.2;12.68 48.68;11.75 48.4;11.08 47.6;12.1 49.1')
LAN=lado(unary_union([g for a in ('DEU','AUT') for n,g,_ in D[1524][a] if n in [BAV]+NEU]),LSP,'l',80); corta('1500-1504','DEU AUT',km('Baviera-Landshut',LAN),'Ducado da Baviera-Landshut',[BAV]+NEU); corta('1500-1504','DEU',None,'Ducado da Baviera-Landshut',NEU)
TIR=NE['AUT'].intersection(unary_union([bola(12.17,47.58,.16),bola(12.39,47.45,.17),bola(11.88,47.44,.1)])); corta('1500-1503','AUT',TIR,'Ducado da Baviera-Landshut',[AH,'Terras dos Habsburgo (Áustria)'])   # Kufstein, Kitzbühel e Rattenberg, tomadas por Maximiliano em 1504
corta('1500-1504','DEU',None,'Ducado da Baviera-Munique',[BAV])
CMK=f48('Cleves, Mark e Ravensberg (Brandemburgo)',1617).difference(box(8.05,51.85,9.1,52.5))   # Ravensberg era dos duques de Jülich-Berg
JCB=tem('Ducados de Jülich'); corta('1500-1520','DEU NLD',km('Cleves e Mark',CMK),'Ducado de Cleves e condado de Mark',JCB); corta('1500-1520','DEU NLD',None,'Ducados de Jülich e Berg',JCB)
HIL='Principado-Bispado de Hildesheim'; corta('1500-1520','DEU',km('Hildesheim antes de 1523',d3(HIL,1650,'DEU')),HIL)
# --- Escandinávia: a União de Kalmar, os regentes Sture, Cristiano II e a guerra de libertação
for t,n in (('1500','Suécia (União de Kalmar, sob João I)'),('1501-1519','Suécia (União de Kalmar; regentes Sture)'),('1520','Suécia (União de Kalmar, sob Cristiano II)'),('1521-1522','Suécia (disputada; Guerra de Libertação Sueca)')): ren(t,SUE,n)
for y in ('1521-1522',): corta(y,'SWE FIN ALD',unary_union([bola(18.06,59.33,.12),bola(16.36,56.66,.12),bola(23.46,59.98,.12),bola(22.27,60.45,.1)]),'Praças de Cristiano II na Suécia',['Suécia (disputada; Guerra de Libertação Sueca)'])
# --- Mamelucos: Síria e Palestina otomanas em 31/12/1516 (Marj Dabiq em agosto, Gaza em outubro); o Egito em janeiro de 1517
MAM='Sultanato Mameluco'; corta('1500-1515','SYR LBN ISR PSX JOR',None,MAM,[IO]); corta('1500-1516','EGY',None,MAM); corta('1500-1516','SAU',None,'Xerifado de Meca (vassalo mameluco)',tem('Xerifado de Meca')); corta('1500-1516','SAU SDN ERI',None,MAM,[IO])
corta('1500-1516','LBY',NE['LBY'].intersection(box(24.6,31,25.3,33)),NADA)
# --- Pérsia, Iraque e Cáucaso: Aq Qoyunlu até a vitória de Ismail (Sharur e Tabriz em julho de 1501; Hamadã em junho de 1503); o resto em 'pers', 'basra', 'anat' e 'cauc'
AQ='Confederação Aq Qoyunlu'; HET='Sultanato Timúrida de Herat'; UZH='Coração (Canato Xaibânida)'
corta('1500','ARM AZE GEO TUR',None,AQ,[PER]); corta('1500-1502','IRN',None,AQ,[PER]); corta('1500-1507','IRQ',None,AQ,[PER,IO]); corta('1508-1524','IRQ',None,PER,[IO])
corta('1501-1524','TUR',adm('TUR','Van'),PER,[IO])
KHI='Canato de Khiva'; KZ_=tem('Canato de Khiva'); corta('1500-1504','UZB TKM KAZ',None,'Corásmia (Sultanato Timúrida de Herat)',KZ_); corta('1505-1510','UZB TKM KAZ',None,'Corásmia (Canato Xaibânida)',KZ_)
corta('1500-1506','AFG TKM',None,HET,[PER]); corta('1507-1509','AFG TKM',None,UZH,[PER])
corta('1500-1503','AFG PAK',None,'Cabul e Kandahar (Arghun)',[MOG,'Sultanato de Délhi (dinastia Lodi)']) if 0 else None
# --- Mogulistão: Kashgar de Abu Bakr Dughlat até 1514; Turfan e Aksu dos cãs mogóis; Hami até 1513
YAR=tem('Canato de Yarkent'); corta('1500-1513','CHN KGZ TJK',lado(NE['CHN'].intersection(box(73,34.5,97,45)),pt('k','75.99 39.47;77.25 38.42;79.92 37.11;76.17 38.93;78.27 37.88;81.67 36.86;78.55 39.78;75.2 37.8')+pt('t','80.26 41.17;82.96 41.72;86.15 41.76;89.18 42.95;93.5 42.83;84.25 41.78;81.3 43.9;87.6 43.8;88.17 39.02;85.5 38.1'),'k',3000),'Kashgar e Khotan (Mirza Abu Bakr Dughlat)',YAR)
corta('1500-1513','CHN KGZ KAZ TJK',None,'Mogulistão (Turfan e Aksu)',YAR); corta('1500-1512','CHN',NE['CHN'].intersection(bola(93.5,42.8,1.1)),'Hami (Kara Del)')
# --- Golfo e Arábia: Ormuz livre até março de 1515; Mascate com Ormuz; Bahrein dos jábridas até 1521; Socotorá portuguesa de 1507 a 1511
OZP=tem('Ormuz')+tem('Reino de Ormuz'); corta('1500-1514','IRN OMN ARE BHR',None,'Reino de Ormuz',OZP); corta('1500-1514','OMN',None,'Reino de Ormuz',tem('Mascate')); corta('1500-1520','BHR',None,'Bahrein (Sultanato Jabrida)'); corta('1507-1510','YEM',NE['YEM'].intersection(box(52,11.8,55,13)),'Socotorá (Portugal)')
corta('1500-1506','OMN',None,'Omã (nabânidas; costa do Reino de Ormuz)',tem('Omã (nab'))
# --- Índia portuguesa: Cochim (1503), Cananor (1505), Chaul (1521), Coulão (1519); Goa desde novembro de 1510
GOA=tem('Goa'); corta('1500-1509','IND',None,'Sultanato de Bijapur',GOA)
LOD='Sultanato de Délhi (dinastia Lodi)'
# --- Malaca: o sultanato até agosto de 1511; a corte exilada depois
MLE='Sultanato de Malaca (corte exilada em Bintão e Kampar)'; MLK='Sultanato de Malaca'; ren('1500-1510',MLE,MLK); corta('1500-1510','MYS',None,MLK,['Malaca (Portugal)'])
# --- As Filipinas, Brunei, Sulu e Molucas como em 1525; Maguindanao desde cerca de 1515
for n in tem('Maguindanao'): ren('1500-1514',n,'Chefias de Mindanao')
# --- Magrebe: Orã espanhola desde maio de 1509 (Mazalquivir desde 1505), Bugia e Trípoli desde 1510; as praças portuguesas de Marrocos, uma a uma
ZIA='Reino Zianida de Tlemcen'; HAF='Reino Haféssida de Túnis'; ORA=tem('Orã'); corta('1500-1504','DZA',None,ZIA,ORA); corta('1505-1508','DZA',NE['DZA'].intersection(bola(-.55,35.68,.12)),ZIA,ORA)
corta('1500-1509','DZA',None,HAF,['Bugia (Espanha)']); corta('1500-1509','LBY',None,HAF,['Trípoli (Espanha)']); corta('1510-1524','DZA',NE['DZA'].intersection(bola(3.06,36.785,.03)),'Peñón de Argel (Espanha)')
SAF,AZM,AGA=[NE['MAR'].intersection(bola(x,y,.11)) for x,y in ((-9.24,32.3),(-8.34,33.29),(-9.6,30.42))]; PTM='Safim, Azamor e Santa Cruz do Cabo de Gué (Portugal)'; SAA_='Sultanato Saadiano (Marrocos)'
corta('1500-1504','MAR',AGA,SAA_,[PTM]); corta('1500-1507','MAR',SAF,SAA_,[PTM]); corta('1500-1512','MAR',AZM,SAA_,[PTM]); corta('1500-1513','MAR',None,SAA_,['Mazagão (Portugal)'])
# --- Américas: as ilhas, o México, o Darién
def app(t,p,n): corta(t,p,None,NADA)   # fica o mapa do app
app('1500-1510','CUB',0); app('1500-1508','JAM',0); app('1500-1507','PRI',0)
NVG='Nova Espanha (Espanha)'; NES={}
for y in range(1521,1525): NES[y]=unary_union([g for a in ('MEX','GTM','BLZ','SLV','HND') if a in B for i,g in B[a][1][B[a][0][y]].items() if i and ON[i]=='Viceroyalty of New Spain']).buffer(.01); corta(str(y),'MEX',NE['MEX'].difference(NES[y]),NADA,[NVG])
AZT=lambda y:cl('Aztec Triple Alliance',y).intersection(NE['MEX'].union(NE['GTM'])).difference(bola(-98.17,19.35,.22)); corta('1500-1520','MEX',None,NADA)
corta('1500-1501','MEX GTM',AZT(1501),'Império Asteca'); corta('1502-1520','MEX GTM',AZT(1510),'Império Asteca'); corta('1500-1520','MEX',NE['MEX'].intersection(bola(-98.17,19.35,.22)),'Tlaxcala')
corta('1519-1520','MEX',NE['MEX'].intersection(bola(-96.4,19.6,.15)),'Vila Rica da Vera Cruz (Espanha)'); corta('1500-1524','MEX',ohm('Purépecha Empire',1510,'MEX').buffer(.01),'Reino Purépecha (Michoacán)')
MAIA=[('Ah Canul','Ah Canul'),('Ah Kin Chel','Ah Kin Chel'),('Ceh Pech','Ceh Pech'),('Chactemal','Chetumal'),('Chakán','Chakán'),('Chikinchel de Chinkín','Chikinchel'),('Kock Wah','Cochuah'),('Kupul','Cupul'),('Ekab','Ekab'),('Hocabá-Homún','Hocabá'),('Sotuta','Sotuta'),('Tases','Tases'),('Tutul-Xiu','Maní (Tutul Xiu)'),('Uaymil','Uaymil'),('Chakan Putum','Champotón'),('Kaan Peech','Campeche'),('Dzuluinicob','Dzuluinicob'),('Calotmul','Calotmul')]
corta('1500-1523','GTM SLV HND NIC BLZ CRI',None,NADA)
for o_,n in MAIA:
    try: g=ohm(o_,1510).buffer(.004)
    except AssertionError: print('SEM FORMA',o_); continue
    corta(T,'MEX BLZ GTM',g,n+' (província maia)')
corta('1500-1517','MEX',ohm('Tavasco',1510).buffer(.004),'Tabasco (chontais)')
corta('1500-1524','PER ECU BOL CHL ARG COL',None,NADA); corta(T,'PER ECU BOL CHL ARG COL',unary_union([make_valid(r['g']) for r in OH.values() if r['n']=='Inca Empire' and r['y0']<=1510<=r['y1']]).buffer(.01),'Império Inca')
corta(T,'ARG',adm('ARG','Entre Ríos','Corrientes','Misiones'),'Charruas, chanás e guaranis',[None])
corta('1500-1518','PAN',None,NADA); corta('1510-1518','PAN COL',unary_union([bola(-77.02,8.2,.3),bola(-77.68,8.8,.25)]),'Castela do Ouro (Espanha)'); corta('1500-1524','COL',None,NADA,['Santa Marta (Espanha)'])
# --- Schleswig e Holstein: a parte de Frederico, irmão do rei João, desde a partilha de 1490 até ele ser rei (1523)
GOT_=d3('Ducado de Holstein-Gottorp',1550,*[a for a in ('DEU','DNK') if any(n=='Ducado de Holstein-Gottorp' for n,_,_ in divide(1550)[a])])
corta('1500-1522','DEU DNK',GOT_,'Schleswig e Holstein (parte de Frederico)',['Ducado de Schleswig (Dinamarca)','Ducado de Holstein (Dinamarca)'])
exec(open('africa52.py').read())
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0] in '?*': print('SEM NOME',y,a,n)
# --- Norte de Sumatra: Daya (1520), Pidie (1521) e Pasai (1524) só então tomadas por Aceh
PAS_='Reinos do norte de Sumatra (Pasai, Pidie, Daya e Lamuri)'; corta('1500-1523','IDN',None,PAS_,['Sultanato de Aceh']); corta('1514-1523','IDN',bola(95.4,5.45,.3),'Sultanato de Aceh',[PAS_])
