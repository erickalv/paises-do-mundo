# Correções dos nomes por peça, 1550-1574. A divisão parte da de 1575 já corrigida (bloco 1575-1599) e muda só o que era diferente.
# Datas em 31/dez; artigos citados em docs/decisoes/2026-12-23-bloco-1550-1574.md.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Brandemburgo-Prússia'
T='1550-1574'; COI='Índia (Companhia Inglesa das Índias Orientais)'; NADA=None   # NADA: fica o mapa do app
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
def quem(n,ano=1575): return ' '.join(a for a in divide(ano) if a!='Z' and any(x==n for x,_,_ in divide(ano)[a]))   # países em que o nome aparece
def pt(f,txt):
    '''"lon lat;lon lat" -> pontos da facção f'''
    return [(*map(float,q.split()),f) for q in txt.split(';')]
bola=lambda x,y,r:Point(x,y).buffer(r)
def km(n,g): print(n,'km²',round(km2(g))); return g
d49(T,' '.join(a for a in divide(1575) if a!='Z'))
RFE='Reino da França'; ESPA='Espanha'; RDN='República das Duas Nações'; DSA='Ducado de Saboia'; VEN='República de Veneza'; CZA='Czarado da Rússia'; NLS='República das Sete Províncias Unidas'; PIN='Povos indígenas do interior da América do Norte'; SUE='Suécia'; DNO='Dinamarca-Noruega'
MOG='Império Mogol'; RAJ0='Reinos rajputes (vassalos do Império Mogol)'; RAJ='Reinos rajputes (tributários dos maratas)'; BG0='Nababado de Bengala'; PER='Pérsia'; PBE='Países Baixos Espanhóis'; SAX='Eleitorado da Saxônia'


def ren(t,de,novo,paises=None):
    """troca o nome em todos os países onde ele aparece em 1575"""
    p=paises or quem(de)
    if not p: print('SEM EFEITO',t,de,'(não existe em 1575)'); return
    corta(t,p,None,novo,[de])
GDL,POL_='Grão-Ducado da Lituânia','Reino da Polônia'; SOVI='Antiga Confederação Suíça'
# --- Polônia e Lituânia: dois Estados com o mesmo rei até a União de Lublin (julho de 1569); a Ucrânia e a Podláquia passam à Coroa em 1569
LIT=ohm('Grand Duchy of Lithuania',1560); corta('1550-1568','POL LTU BLR UKR RUS LVA',LIT,GDL,[RDN]); corta('1550-1568','POL LTU BLR UKR RUS LVA SVK MDA',None,POL_,[RDN])
# --- Livônia: os cinco Estados da Confederação até 1557 (linhas do OpenHistoricalMap); a guerra em 'liv' (zonas50.py)
for n,o in (('Livônia (Ordem Teutônica)','State of the Teutonic Order'),('Arcebispado de Riga','Archbishopric of Riga'),('Bispado de Dorpat','Bishopric of Dorpat'),('Bispado de Ösel-Wiek','Bishopric of Ösel-Wiek'),('Bispado da Curlândia','Bishopric of Courland')):
    corta('1550-1557','EST LVA',ohm(o,1550,'EST','LVA').buffer(.01),n)
OSE=NE['EST'].intersection(box(21.5,57.8,23.45,58.75)); DAG=NE['EST'].intersection(box(21.9,58.65,23.2,59.2)); CUR=ohm('Bishopric of Courland',1550,'LVA'); CUO=NE['LVA'].intersection(box(20.5,56,26.9,57.8)).difference(CUR.buffer(.005))
corta('1558-1559','EST LVA',None,'Livônia (Ordem Teutônica)'); corta('1558-1559','EST',ohm('Bishopric of Ösel-Wiek',1550,'EST').buffer(.01),'Bispado de Ösel-Wiek'); corta('1558-1559','LVA',CUR.buffer(.01),'Bispado da Curlândia'); corta('1558-1561','LVA',ohm('Archbishopric of Riga',1550,'LVA').buffer(.01),'Arcebispado de Riga')
corta('1560','EST LVA',None,'Livônia (Ordem Teutônica)',['Ducado da Curlândia e Semigália',SUE,RDN,GDL]); corta('1560-1574','EST',OSE,DNO); corta('1560-1562','EST',DAG,'Livônia (Ordem Teutônica)'); corta('1563-1574','EST',DAG,SUE)
corta('1560','LVA',CUR.buffer(.01),DNO)
# --- Rússia: os canatos de Cazã (até outubro de 1552) e de Astracã (até 1556), os bashkires sob os nogais (até 1557)
KZN=ohm('Khanate of Qazan',1550,'RUS'); AST=ohm('Khanate of Astrakhan',1550,'RUS'); BSK=adm('RUS','Bashkortostan').difference(KZN)
corta('1550-1551','RUS',KZN,'Canato de Cazã',[CZA]); corta('1550-1556','RUS',BSK,'Bashkíria (tribos bashkires)',[CZA]); corta('1550-1555','RUS',AST.intersection(box(45.2,45.2,49.6,47.6)),'Canato de Astracã')
# --- Cáucaso
KKP='Reinos de Kartli e Kakheti (vassalos da Pérsia)'; ren('1550-1554',KKP,'Reinos de Kartli e Kakheti')
# --- Hungria oriental e Transilvânia (bordas em 'hung' e 'tran')
TRV='Principado da Transilvânia (vassalo otomano)'; HOR='Reino da Hungria Oriental (vassalo otomano)'; TRF='Transilvânia (governo de Fernando de Habsburgo)'
ren('1550 1556-1569',TRV,HOR); ren('1551-1555',TRV,TRF)
# --- Veneza e Gênova no Oriente: Chipre até setembro de 1570 (Famagusta até agosto de 1571), Quios até abril de 1566, Naxos até 1566, Antivari e Dulcigno até 1571
CPV='Reino de Chipre (Veneza)'; CYPS=' '.join(a for a in D[1574] if a in('CYP','CYN','CNM','ESB','WSB')); corta('1550-1569',CYPS,None,CPV); corta('1570',CYPS,bola(33.94,35.12,.1),CPV)
corta('1550-1565','GRC',box(25.8,38.1,26.2,38.65),'Quios (Gênova)',[IO]); corta('1550-1565','GRC',unary_union([box(24.65,37.6,25.02,38.02),box(24.8,37.35,25.0,37.55),box(25.0,36.9,25.65,37.25),box(24.2,36.6,24.6,36.85),box(25.3,36.3,25.5,36.5),box(25.2,36.6,25.5,36.85),box(24.6,36.9,24.85,37.1)]),'Ducado de Naxos (tributário otomano)',[IO])
corta('1550-1570','MNE',unary_union([bola(19.1,42.09,.09),bola(19.21,41.94,.1)]),VEN,[IO])
# --- Itália
TOS='Grão-Ducado da Toscana'; FLO='Ducado de Florença'; SIE='República de Siena'; ren('1550-1568',TOS,FLO)
corta('1550-1555','ITA',adm('ITA','Piacenza'),'Piacenza (ocupação espanhola)',[x for x in ('Ducado de Parma (Farnese)','Ducado de Parma e Piacenza (Farnese)')])
corta('1550-1554','ITA',None,SIE,['Estado dos Presídios (Nápoles)']); corta('1555-1556','ITA',None,ESPA,['Estado dos Presídios (Nápoles)'])
# --- Saboia: francesa de 1536 a 1559; Berna no Chablais ocidental, Ternier e Gex até 1567
SOF='Saboia (ocupação francesa)'; corta('1550-1558','FRA',box(4,44.9,7.4,46.6),SOF,[DSA])
CHB=lado(d3(DSA,1575,'FRA').intersection(box(5.7,45.8,7.1,46.55)),pt('b','6.48 46.37;6.06 46.33;6.08 46.14;6.3 46.3;6.4 46.33;6.0 46.28;6.2 46.17;6.55 46.35;6.02 46.2;6.35 46.24')+pt('s','6.13 45.9;6.41 46.08;5.83 46.11;6.58 46.06;6.31 46.05;6.73 46.08;6.71 46.18;6.57 46.22;6.13 46.04;5.95 46.02;6.55 46.12;5.9 46.17;6.75 46.3')+pt('v','6.68 46.38;6.75 46.36;6.72 46.33'),'b'); corta('1550-1566','FRA',km('Chablais e Gex',CHB),SOVI,[DSA,SOF])
# (Piemonte, Siena e Córsega: 'piem', 'siena' e 'cors', zonas50.py)
# --- França: Calais inglesa até janeiro de 1558; Metz, Toul e Verdun desde abril de 1552; praças da guerra de 1557-1559; Le Havre inglês em 1562
corta('1550-1557','FRA',NE['FRA'].intersection(Polygon([(1.6,50.9),(1.66,50.83),(1.85,50.82),(2.0,50.86),(2.08,50.93),(2.12,51.01),(1.9,51.02),(1.7,50.97)])),'Pale de Calais (Inglaterra)',[RFE])
corta('1557-1558','FRA',unary_union([bola(3.29,49.85,.09),bola(3.07,49.75,.05),bola(3.24,50.0,.05)]),'Saint-Quentin (ocupação espanhola)',[RFE]); corta('1558','LUX FRA',bola(6.17,49.36,.08),'Thionville (ocupação francesa)',[PBE])
PBH='Países Baixos dos Habsburgo'; corta('1554-1558','BEL',bola(4.52,50.095,.06),'Mariembourg (ocupação francesa)',['Principado-Bispado de Liège',PBE,PBH]); corta('1562','FRA',bola(.13,49.49,.07),'Le Havre (guarnição inglesa)',[RFE])
corta('1550-1551','FRA',unary_union([bola(6.18,49.12,.14),bola(5.89,48.68,.1),bola(5.39,49.16,.14)]),'Bispados de Metz, Toul e Verdun (Sacro Império)',[RFE])
# --- Países Baixos: dos Habsburgo até a abdicação de Carlos V (outubro de 1555); a revolta em 'paba'
PBH='Países Baixos dos Habsburgo'; corta(T,'NLD BEL LUX DEU FRA',None,PBE,[NLS]); corta('1550-1554',quem(PBE),None,PBH,[PBE]); corta('1550-1554','NLD',None,PBH,[PBE])
ren('1550-1555','Franco-Condado (Espanha)','Franco-Condado (Habsburgo)')
# --- Sacro Império
HES='Landgraviato de Hesse'
for n in ('Landgraviato de Hesse-Kassel','Landgraviato de Hesse-Darmstadt','Landgraviato de Hesse-Marburgo','Landgraviato de Hesse-Rheinfels'): ren('1550-1566',n,HES)   # Filipe I morre em março de 1567
SER='Ducado da Saxônia (ramo ernestino)'
for n in ('Ducado de Saxe-Weimar','Ducado de Saxe-Coburgo-Eisenach'): ren('1550-1571',n,SER)
for n in ('Ducado de Mecklemburgo-Schwerin','Ducado de Mecklemburgo-Güstrow'): ren('1550-1554',n,'Ducado de Mecklemburgo')
ren('1550-1564','Margraviato de Baden-Durlach','Margraviato de Baden-Pforzheim')
corta('1550-1570','POL',None,'Margraviato de Brandemburgo-Küstrin',[PRU,'Eleitorado de Brandemburgo'])
KUL=d3('Margraviato de Brandemburgo-Bayreuth',1650,'DEU'); corta('1550-1556','DEU',KUL,'Margraviato de Brandemburgo-Kulmbach',['Margraviato de Brandemburgo-Ansbach (com Kulmbach)'])
DIT=lado(NE['DEU'].intersection(box(8.5,53.8,9.75,54.45)),pt('d','9.1 54.2;9.07 54.09;9.14 53.9;8.86 54.13;9.22 54.14;8.93 54.25;9.14 54.28;9.17 54.02;9.02 53.97')+pt('h','9.52 53.93;9.35 53.92;9.4 54.02;9.55 54.1;9.36 54.12;9.3 54.32;9.09 54.38;9.25 54.36;8.83 54.32;9.45 54.25;9.42 53.79;9.33 54.04'),'d'); corta('1550-1558','DEU',km('Dithmarschen',DIT),'República de Dithmarschen')
corta('1550-1574','DEU',bola(7.9,53.58,.15),'Senhorio de Jever',['Principado de Anhalt','Condado de Oldemburgo'])
# --- Suécia e Dinamarca: guerra dos Sete Anos do Norte (1563-1570)
ALV=d3(DNO,1618,'SWE').difference(d3(DNO,1620,'SWE').buffer(.01)); corta('1563-1570','SWE',limpo(ALV,.01),'Älvsborg (ocupação dinamarquesa)',[SUE])
corta('1564-1569','SWE',adm('SWE','Jämtland'),'Jämtland (ocupação sueca)',[DNO])
corta('1565-1568','SWE',NE['SWE'].intersection(bola(12.3,57.12,.17)),'Varberg (ocupação sueca)',[DNO])
# --- Oriente Médio e Índia
MOI='Império Suri'; corta('1550-1554','IND PAK BGD NPL',None,MOI,[MOG]); RJP='Reinos rajputes (Mewar, Marwar, Amber e outros)'
ren('1550-1569',RAJ0,RJP); ren('1550-1569','Reino de Mewar (independente)',RJP)
# Marwar: Maldeo e Chandrasen até a tomada de Jodhpur pelos mogóis em 1565 (em 1575 aparece como terra mogol)
MRW=adm('IND','Rajasthan').buffer(.01).intersection(d3(MOG,1575,'IND')); corta('1550-1564','IND',MRW,RJP,[MOG,MOI])
corta('1550-1558','IND',box(72.6,20.2,73.1,20.6),'Sultanato de Guzerate',['Goa (Índia Portuguesa)',None])
# --- Ásia Central
ren(T,'Tasquente (xaibânidas de Baba Sultão)','Tasquente (xaibânidas)')
# --- Birmânia de Bayinnaung: Lan Na desde abril de 1558; Ayutthaya em 1564-1567 e desde agosto de 1569; Lan Xang em 1565-1567, 1570-1571 e desde dezembro de 1574
ren('1550-1557','Lan Na (vassalo da Birmânia)','Reino de Lan Na'); ren('1550-1563 1568','Reino de Ayutthaya (vassalo da Birmânia)','Reino de Ayutthaya (Sião)'); ren('1550-1564 1568-1569 1572-1573','Reino de Lan Xang (vassalo da Birmânia)','Reino de Lan Xang')
# --- Molucas e Filipinas
AMB='Amboina (Portugal)'; corta('1550-1568','IDN',None,NADA,[AMB]); corta(T,'IDN',NE['IDN'].intersection(bola(127.33,.79,.09)),'Ternate (forte português)')
FES='Filipinas (Espanha)'; corta('1550-1564','PHL',None,NADA,[FES]); corta('1565-1568','PHL',NE['PHL'].difference(bola(123.85,10.35,.45)),NADA,[FES]); corta('1569-1570','PHL',NE['PHL'].difference(bola(123.85,10.35,.45).union(box(121.8,10.4,123.2,12.0))),NADA,[FES])
corta('1550-1556','MAC CHN',bola(113.55,22.16,.08),'Dinastia Ming',['Macau',None])
# --- Magrebe: Bugia espanhola até setembro de 1555; Trípoli dos Cavaleiros de São João até agosto de 1551; Goleta espanhola até agosto de 1574 ('tun' e 'saara', zonas50.py)
corta('1550-1554','DZA',NE['DZA'].intersection(bola(5.07,36.75,.12)),'Bugia (Espanha)'); corta('1550','LBY',None,'Tribos da Tripolitânia e da Cirenaica',['Tripolitânia otomana']); corta('1550','LBY',NE['LBY'].intersection(bola(13.18,32.85,.2)),'Trípoli (Cavaleiros de São João)')
# --- Américas: Flórida espanhola desde setembro de 1565 (Forte Caroline, francês, em 1564); Rio de Janeiro desde 1565
corta('1550-1564','USA',None,NADA,['Flórida (Espanha)']); corta('1564','USA',NE['USA'].intersection(bola(-81.5,30.38,.2)),'Forte Caroline (França)')
EBR_='Estado do Brasil (Portugal)'; corta('1550-1564','BRA',adm('BRA','Rio de Janeiro').buffer(.01),NADA,[EBR_]); corta('1555-1559','BRA',NE['BRA'].intersection(bola(-43.15,-22.88,.22)),'França Antártica')
# --- o que ainda não existia: a Sich de Zaporíjia (Khortytsia, 1552) e a dinastia Tsangpa (1565)
corta('1550-1551','UKR',None,'Campos Selvagens (estepe)',['Sich de Zaporíjia (autônoma)']); ren('1550-1564','Tibete (dinastia Tsangpa)','Tibete (Rinpungpa)')
exec(open('africa50.py').read())
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0] in '?*': print('SEM NOME',y,a,n)
