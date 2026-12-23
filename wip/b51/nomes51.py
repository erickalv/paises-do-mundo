# Correções dos nomes por peça, 1525-1549. A divisão parte da de 1550 já corrigida (bloco 1550-1574) e muda só o que era diferente.
# Datas em 31/dez; artigos citados em docs/decisoes/2026-12-23-bloco-1525-1549.md.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Brandemburgo-Prússia'
T='1525-1549'; COI='Índia (Companhia Inglesa das Índias Orientais)'; NADA=None   # NADA: fica o mapa do app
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
def quem(n,ano=1550): return ' '.join(a for a in divide(ano) if a!='Z' and any(x==n for x,_,_ in divide(ano)[a]))   # países em que o nome aparece
def pt(f,txt):
    '''"lon lat;lon lat" -> pontos da facção f'''
    return [(*map(float,q.split()),f) for q in txt.split(';')]
bola=lambda x,y,r:Point(x,y).buffer(r)
def km(n,g): print(n,'km²',round(km2(g))); return g
d50(T,' '.join(a for a in divide(1550) if a!='Z'))
RFE='Reino da França'; ESPA='Espanha'; RDN='República das Duas Nações'; DSA='Ducado de Saboia'; VEN='República de Veneza'; CZA='Czarado da Rússia'; NLS='República das Sete Províncias Unidas'; PIN='Povos indígenas do interior da América do Norte'; SUE='Suécia'; DNO='Dinamarca-Noruega'
MOG='Império Mogol'; RAJ0='Reinos rajputes (vassalos do Império Mogol)'; RAJ='Reinos rajputes (tributários dos maratas)'; BG0='Nababado de Bengala'; PER='Pérsia'; PBE='Países Baixos Espanhóis'; SAX='Eleitorado da Saxônia'; PBH='Países Baixos dos Habsburgo'; SOVI='Antiga Confederação Suíça'; SOF='Saboia (ocupação francesa)'; EPA='Estados Papais'
GDL,POL_='Grão-Ducado da Lituânia','Reino da Polônia'; RJP='Reinos rajputes (Mewar, Marwar, Amber e outros)'; MOI='Império Suri'
def ren(t,de,novo,paises=None):
    """troca o nome em todos os países onde ele aparece em 1550"""
    p=paises or quem(de)
    if not p: print('SEM EFEITO',t,de,'(não existe em 1550)'); return
    corta(t,p,None,novo,[de])
# --- Rússia: grão-principado até a coroação de Ivã IV como czar (janeiro de 1547)
GPM='Grão-Principado de Moscou'; ren('1525-1546',CZA,GPM)
# (Livônia, Cazã, Astracã e Bashkíria: como em 1550)
# --- Polônia: o Ducado da Masóvia até a morte de Janusz III, em março de 1526 (a voivodia herdou os limites)
corta('1525','POL',h(2696437),'Ducado da Masóvia',[POL_])
# --- Hungria e Boêmia dos Jaguelões até Mohács (agosto de 1526); a guerra dos dois reis em 'hung' e 'tran'
HUR='Reino da Hungria'; HOR='Reino da Hungria Oriental (vassalo otomano)'; HOZ='Hungria (João Zápolya)'
BOE='Reino da Boêmia (Jagelões)'; corta('1525','CZE',None,BOE,[AH]); corta('1525','POL',None,BOE,[AH]); corta('1525','DEU',box(13.2,50.7,15.3,52.2),BOE,[AH])
corta('1525','SVK HUN UKR ROU',None,HUR,[AH,HOR]); corta('1525','HRV',NE['HRV'].difference(adm('HRV','Istarska').buffer(.01)),HUR,[AH])
corta('1525','SVN',adm('SVN',*[x for x in ADM['SVN'] if x in ('Murska Sobota','Lendava','Puconci','Gornji Petrovci','Beltinci','Turnišče','Moravske Toplice','Tišina','Cankova','Rogašovci','Kuzma','Grad','Hodoš','Šalovci','Dobrovnik','Kobilje','Velika Polana','Črenšovci','Odranci')]),HUR,[AH]) if 'Murska Sobota' in ADM['SVN'] else None
ren('1526-1540',HOR,HOZ); ren('1526-1540','Principado da Transilvânia (vassalo otomano)',HOZ) if quem('Principado da Transilvânia (vassalo otomano)') else None
ren('1525',AH,'Terras dos Habsburgo (Áustria)')
# --- Moldávia: Tighina e o Budjak otomanos só desde a campanha de Solimão (setembro de 1538); Chilia e Cetatea Albă desde 1484
corta('1525-1537','MDA',bola(29.48,46.83,.16),'Principado da Moldávia',[IO])
# --- Veneza no Egeu: Nauplia e Monemvasia até novembro de 1540, Egina até 1537, Naxos ducado livre até 1537, as Espórades do norte até 1538
corta('1525-1539','GRC',unary_union([bola(22.8,37.56,.12),bola(23.04,36.69,.12)]),VEN,[IO]); corta('1525-1536','GRC',box(23.4,37.65,23.57,37.8),VEN,[IO]); corta('1525-1537','GRC',unary_union([box(23.38,39.08,24.1,39.45),box(24.4,38.75,24.72,39.02)]),VEN,[IO])
corta('1525-1537','GRC',box(26.85,35.42,27.3,35.95),VEN,[IO]); corta('1525-1536','GRC',unary_union([box(26.8,35.3,27.05,35.419),box(25.25,37.38,25.5,37.52)]),VEN,[IO]); corta('1525-1536','GRC',box(24.2,37.5,24.45,37.75),'Ducado de Naxos',[IO])   # Cárpatos (Cornaro, até 1538), Cassos e Míconos (até 1537); Ceos era do ducado
ren('1525-1536','Ducado de Naxos (tributário otomano)','Ducado de Naxos')
corta('1538','MNE',NE['MNE'].intersection(bola(18.54,42.45,.08)),'Castelnuovo (Espanha)',[IO,VEN])   # Herceg Novi, outubro de 1538 a agosto de 1539
# --- Itália
FLO='Ducado de Florença'; ren('1525-1531',FLO,'República de Florença')   # Alexandre de Médici só é duque em maio de 1532
corta('1525-1534','ITA',box(7.8,44.55,10.6,46.5),'Ducado de Milão (Sforza)',[ESPA])   # Francisco II Sforza morre em novembro de 1535; depois, de Carlos V, com o mesmo nome dos anos seguintes
PAR=[x for x in ('Ducado de Parma (Farnese)','Ducado de Parma e Piacenza (Farnese)') if quem(x)]; PIA='Piacenza (ocupação espanhola)'
corta('1525-1544','ITA',None,EPA,PAR+[PIA]); corta('1545-1546','ITA',None,'Ducado de Parma (Farnese)',[PIA]); corta('1547-1549','ITA',None,EPA,PAR)   # o ducado nasce em setembro de 1545; Parma volta à Igreja depois do assassinato de Pier Luigi (setembro de 1547)
MOD='Ducado de Ferrara, Módena e Reggio (Este)'; corta('1525-1526','ITA',adm('ITA','Modena'),EPA,[MOD])   # Reggio voltou aos Este em setembro de 1523
corta('1525-1538','ITA',bola(13.07,43.13,.2),'Ducado de Camerino',[EPA])
corta('1525-1547','ITA',bola(7.45,44.62,.24),'Marquesado de Saluzzo',[RFE,DSA,'Piemonte (ocupação francesa)'])
corta('1525-1535','ITA',box(7.9,44.4,8.8,45.3),'Marquesado de Monferrato',['Ducado de Mântua','Ducado de Mântua e Monferrato'])
ren('1525-1529','Ducado de Mântua','Marquesado de Mântua')   # ducado desde 1530
corta('1527','ITA FRA',None,'Gênova (domínio francês)',['República de Gênova'])
MAL_='Malta (Ordem de São João)'; corta('1525-1529','MLT',None,ESPA); corta('1525-1529','LBY',NE['LBY'].intersection(bola(13.18,32.85,.2)),'Trípoli (Espanha)'); corta('1530-1549','LBY',NE['LBY'].intersection(bola(13.18,32.85,.2)),'Trípoli (Cavaleiros de São João)')
# --- Saboia: inteira até a invasão francesa e bernesa de janeiro a março de 1536 (com o Vaud); Genebra livre desde 1534-1536
corta('1525-1535','FRA',box(4,44.9,7.4,46.6),DSA,[SOF,SOVI]); corta('1525-1535','ITA',None,DSA,['Piemonte (ocupação francesa)'])
VAUD=lado(NE['CHE'].intersection(box(6.0,46.15,7.3,46.95)),pt('v','6.63 46.52;6.23 46.38;6.5 46.51;6.64 46.78;6.52 46.72;6.85 46.67;6.37 46.6;6.3 46.45;6.75 46.6;6.92 46.46;6.84 46.46;6.93 46.82;6.42 46.68;6.99 46.7;6.78 46.76')+pt('o','6.14 46.2;7.0 46.32;6.95 46.25;7.08 46.62;7.16 46.8;7.08 46.92;6.64 46.85;6.57 46.9;6.93 46.99;7.13 46.47;7.1 46.93;6.65 46.63;6.12 46.23;7.29 46.48')[:],'v'); corta('1525-1535','CHE',km('Vaud',VAUD),DSA,[SOVI])
corta('1525-1535','CHE',box(6.55,46.47,6.82,46.6),'Principado-Bispado de Lausanne',[DSA])
corta('1525-1528','ITA',bola(8.2,44.92,.19),'Condado de Asti (Casa de Orléans)',[DSA,'Piemonte (ocupação francesa)',ESPA,'Ducado de Milão (Sforza)'])   # dote de Valentina Visconti (1389); da Saboia desde 1531
corta('1525-1533','CHE',None,'Principado-Bispado de Genebra',['República de Genebra'])
# --- França: Boulogne inglesa de setembro de 1544 a abril de 1550; a Bretanha unida em 1532 já era do rei
corta('1544-1549','FRA',NE['FRA'].intersection(bola(1.61,50.72,.1)),'Boulogne (Inglaterra)',[RFE]); corta('1548','GBR',bola(-2.78,55.96,.09),'Haddington (guarnição inglesa)',['Reino da Escócia'])
# a Bretanha era ducado à parte, do delfim, até o édito de união de agosto de 1532
corta('1525-1531','FRA',adm('FRA','Finistère','Côtes-d\'Armor','Morbihan','Ille-et-Vilaine','Loire-Atlantique'),'Ducado da Bretanha (união pessoal com a França)',[RFE])
# --- Países Baixos: Utrecht e Overijssel até outubro de 1528, Groninga e Drente de Gueldres até 1536, Gueldres até setembro de 1543
GUE='Ducado de Gueldres'; UTB='Principado-Bispado de Utrecht'
corta('1525-1542','NLD',adm('NLD','Gelderland'),GUE,[PBH]); corta('1525-1542','NLD DEU',lado(NE['NLD'].union(NE['DEU']).intersection(box(5.8,51.1,6.45,51.75)),pt('g','6.17 51.37;5.99 51.19;6.32 51.51;6.17 51.6;5.95 51.6;6.05 51.45;6.27 51.42')+pt('h','5.71 51.25;5.7 51.4;5.98 51.1;5.8 51.7;6.35 51.31;6.44 51.4;6.12 51.76;6.45 51.6;5.75 51.55;6.16 51.17'),'g'),GUE,[PBH])
corta('1525-1527','NLD',adm('NLD','Utrecht','Overijssel'),UTB,[PBH]); corta('1525-1535','NLD',adm('NLD','Groningen','Drenthe'),GUE,[PBH])
# --- Sacro Império
corta('1525-1533','DEU',None,'Ducado de Württemberg (governo austríaco)',['Ducado de Württemberg'])
for n in ('Margraviato de Baden-Pforzheim','Margraviato de Baden-Baden','Margraviato de Baden-Durlach'):   # partilha de 1535
    if quem(n): ren('1525-1534',n,'Margraviato de Baden')
SER='Ducado da Saxônia (ramo ernestino)'; EER='Eleitorado da Saxônia (ramo ernestino)'; ALB='Ducado da Saxônia (ramo albertino)'
SXP=pt('e','12.65 51.87;13.0 51.56;12.72 51.24;12.8 51.13;12.92 51.16;12.63 51.46;12.49 50.72;12.13 50.5;12.78 50.55;12.59 51.67;13.24 51.7;12.8 51.7;13.0 51.8;12.45 50.9;12.98 50.5;12.36 50.35;13.05 51.98;12.57 51.99;12.62 50.63')+pt('a','12.37 51.34;13.74 51.05;13.47 51.16;12.92 50.83;13.34 50.92;13.94 50.96;13.1 51.12;11.99 51.36;11.3 51.47;11.07 51.2;10.65 51.1;13.3 51.31;13.53 51.3;12.98 50.99;13.17 51.12;13.0 50.65;13.17 50.65;12.33 51.52;11.8 51.15;11.63 51.21;13.66 50.87')
SXD=d3(SAX,1550,'DEU'); corta('1525-1546','DEU',km('Saxônia ernestina',lado(SXD,SXP,'e',200)),EER,[SAX]); corta('1525-1546','DEU',None,ALB,[SAX]); corta('1525-1546','DEU',None,EER,[SER])   # troca em 19 de maio de 1547
corta('1525-1534','DEU POL',None,'Eleitorado de Brandemburgo',['Margraviato de Brandemburgo-Küstrin'])   # João de Küstrin herda a Nova Marca em 1535
POM='Ducado da Pomerânia'
for n in ('Ducado da Pomerânia-Stettin','Ducado da Pomerânia-Wolgast'): ren('1525-1531',n,POM)   # partilha de outubro de 1532
WOL='Principado de Brunsvique-Wolfenbüttel'; corta('1542-1546','DEU',None,'Brunsvique-Wolfenbüttel (ocupação da Liga de Esmalcalda)',[WOL])
corta('1534','DEU',bola(7.63,51.96,.06),'Münster (anabatistas)',['Principado-Bispado de Münster'])
corta('1525-1547','DEU',bola(9.17,47.68,.035),'Cidade Livre Imperial de Constança',[AH])   # austríaca desde outubro de 1548
# --- Dinamarca: a guerra do conde (1534-1536)
GDC='Dinamarca (partido de Cristiano II)'; corta('1534','DNK',NE['DNK'].intersection(box(9.7,54.5,12.8,56.25)).difference(NE['DNK'].intersection(box(8,54.7,9.78,56.3))),GDC,[DNO]); corta('1534','SWE',NE['SWE'].intersection(box(12.4,55.2,14.6,56.35)),GDC,[DNO]); corta('1535','DNK SWE',unary_union([bola(12.55,55.67,.12),bola(13.0,55.6,.08)]),GDC,[DNO])
# --- Irlanda: senhorio até junho de 1542
corta('1525-1541','IRL GBR',None,'Senhorio da Irlanda (Inglaterra)',['Reino da Irlanda'])
# --- Oriente Médio: Van safávida até agosto de 1548; o Iraque em 'basra' (zonas51.py)
corta('1525-1533 1535-1547','TUR',adm('TUR','Van'),PER,[IO])
corta('1525-1545','IRQ',None,PER,[IO])   # as zonas devolvem ao sultão o norte e o que ele toma em 1534
# --- Índia
MRW=adm('IND','Rajasthan').buffer(.01).intersection(d3(MOG,1575,'IND')); corta('1544','IND',MRW,MOI,[RJP])   # Sher Shah ocupou Jodhpur de 1544 a maio de 1545
LOD='Sultanato de Délhi (dinastia Lodi)'; corta('1525','IND PAK BGD NPL',None,LOD,[MOI]); corta('1526-1539','IND PAK BGD NPL',None,MOG,[MOI])
corta('1525-1534','IND',bola(70.98,20.72,.06),'Sultanato de Guzerate',['Diu (Portugal)','Goa (Índia Portuguesa)'])
# --- Birmânia, Sião, Vietnã
ren('1525-1526','Đại Việt (dinastia Lê, senhores Trịnh)','Đại Việt (dinastia Lê)'); ren('1527-1542','Đại Việt (dinastia Lê, senhores Trịnh)','Đại Việt (dinastia Mạc)')
# --- Japão, China: como em 1550
# --- Magrebe: Bugia espanhola; Bona de 1535 a 1541; as praças portuguesas de Marrocos
corta(T,'DZA',NE['DZA'].intersection(bola(5.07,36.75,.12)),'Bugia (Espanha)'); corta('1535-1540','DZA',NE['DZA'].intersection(bola(7.76,36.9,.1)),'Bona (Espanha)')
PMA=lambda x,y,r=.09:NE['MAR'].intersection(bola(x,y,r))
corta('1525-1540','MAR',unary_union([PMA(-9.24,32.3),PMA(-8.34,33.29),PMA(-9.6,30.42)]),'Safim, Azamor e Santa Cruz do Cabo de Gué (Portugal)'); corta(T,'MAR',PMA(-6.03,35.46),'Arzila (Portugal)'); corta(T,'MAR',PMA(-5.56,35.85,.05),'Alcácer-Ceguer (Portugal)')   # a primeira praça cai em março de 1541; as outras duas são evacuadas em 1550
# --- Américas: a conquista, ano a ano
NVE='Vice-Reino da Nova Espanha (Espanha)'; NVG='Nova Espanha (Espanha)'; GUA='Capitania-Geral da Guatemala (Espanha)'; VPE='Vice-Reino do Peru (Espanha)'; VEZ='Províncias da Venezuela (Espanha)'; CHI='Capitania-Geral do Chile (Espanha)'
NES={}
for y in ANOS:   # o território do vice-reino no OpenHistoricalMap, ano a ano
    NES[y]=unary_union([g for a in ('MEX','GTM','BLZ','SLV','HND','NIC','CRI') if a in B for i,g in B[a][1][B[a][0][y]].items() if i and ON[i]=='Viceroyalty of New Spain']).buffer(.01)
    fora=unary_union([NE[a] for a in ('MEX','GTM','BLZ','SLV','HND')]).difference(NES[y])
    corta(str(y),'MEX GTM BLZ SLV HND',fora,NADA,[NVE,GUA])
GGH='Governações da Guatemala, Honduras e Nicarágua (Espanha)'; corta('1525-1534','MEX',None,NVG,[NVE,GUA]); corta('1525-1542','GTM SLV HND NIC BLZ',None,GGH,[GUA,NVE]); corta('1535-1542','MEX',None,GGH,[GUA])   # a audiência que as uniu é de 1542-1543
corta('1525-1529','MEX',ohm('Purépecha Empire',1525,'MEX').buffer(.01),'Reino Purépecha (Michoacán)')
corta(T,'CRI',None,NADA,[GUA])   # só expedições até 1561
# Iucatã: as províncias maias do OpenHistoricalMap, cada uma até o ano da conquista (1528-1547)
MAIA=[('Ah Canul','Ah Canul'),('Ah Kin Chel','Ah Kin Chel'),('Ceh Pech','Ceh Pech'),('Chactemal','Chetumal'),('Chakán','Chakán'),('Chikinchel de Chinkín','Chikinchel'),('Kock Wah','Cochuah'),('Kupul','Cupul'),('Ekab','Ekab'),('Hocabá-Homún','Hocabá'),('Sotuta','Sotuta'),('Tases','Tases'),('Tutul-Xiu','Maní (Tutul Xiu)'),('Uaymil','Uaymil'),('Chakan Putum','Champotón'),('Kaan Peech','Campeche'),('Dzuluinicob','Dzuluinicob'),('Calotmul','Calotmul')]
for o_,n in MAIA:
    for y in ANOS:
        k=[r for r in OH.values() if r['n']==o_ and r['y0']<=y<=r['y1']]
        if k: corta(str(y),'MEX BLZ GTM',ohm(o_,y).buffer(.004),n+' (província maia)')
# Peru: o Império Inca até a queda de Cusco (novembro de 1533); Quito em dezembro de 1534; o Collao em 1538; Santiago em 1541; a rebelião de Gonzalo Pizarro (outubro de 1544 a abril de 1548)
NCA='Governação da Nova Castela (Espanha)'; COLLAO='Collas, charcas e outros povos do Collao'; DIA='Diaguitas, omaguacas, huarpes e outros povos'; DIC='Diaguitas, atacamenhos e picunches'; NGR='Novo Reino de Granada (Espanha)'
corta('1525-1532','PER ECU BOL CHL ARG COL PRY',None,NADA,[VPE,CHI]); corta('1533','ECU COL',None,NADA,[VPE]); corta('1534-1537','COL',None,NADA,[VPE])
INCF=unary_union([make_valid(r['g']) for r in OH.values() if r['n']=='Inca Empire' and r['y0']<=1525<=r['y1']]).buffer(.01); corta('1525-1532','PER ECU BOL CHL ARG COL',INCF,'Império Inca')   # limite do OpenHistoricalMap; Quito resistiu com Rumiñahui até 1534
corta('1533','ECU',INCF,'Império Inca',[None])
corta('1533-1537','BOL',None,COLLAO,[VPE]); corta('1533-1540','CHL',None,DIC,[CHI,VPE]); corta('1533-1549','ARG',None,DIA,[VPE,CHI]); corta('1533-1536','PRY',None,'Tekohá (guaranis)',[VPE])
CHR='Charruas, chanás e guaranis'   # nenhum povoado espanhol a leste do Paraná antes de Corrientes (1588); no Uruguai, antes de Santo Domingo de Soriano (1624)
corta('1525-1549','URY BRA',None,CHR,[VPE]); corta('1525-1549','ARG',adm('ARG','Entre Ríos','Corrientes','Misiones'),CHR,[None,DIA,VPE])
corta('1541-1549','CHL',box(-76,-45,-69,-35.3),'Wallmapu (mapuches independentes)',[CHI])   # Concepción só é fundada em março de 1550
corta('1533-1541','PER',None,NCA,[VPE]); corta('1534-1541','ECU',None,NCA,[VPE]); corta('1538-1541','BOL',None,NCA,[VPE]); corta('1538-1541','COL',None,NGR,[VPE]); corta('1544-1547','PER ECU BOL',None,'Peru (rebelião de Gonzalo Pizarro)',[VPE])
# Colômbia: Santa Marta (1525) e Cartagena (1533), antes da conquista dos muíscas (1537-1538)
SMA=NE['COL'].intersection(bola(-74.2,11.2,.25)); CTG=NE['COL'].intersection(box(-76,9.6,-74.7,11.05)); corta('1525-1541','COL',SMA,'Santa Marta (Espanha)'); corta('1533-1541','COL',CTG,'Cartagena (Espanha)')
# Venezuela: Coro em 1527, os Welser de 1528 a 1546
VWE='Província da Venezuela (concessão aos Welser, Espanha)'; LVE=ohm('Little Venice',1530,'VEN').buffer(.01); corta('1525-1526','VEN',None,NADA,[VEZ]); corta('1527-1545','VEN',NE['VEN'].difference(LVE),NADA,[VEZ]); corta('1527','VEN',LVE,'Província da Venezuela (Espanha)',[VEZ]); corta('1528-1545','VEN',LVE,VWE,[VEZ])
corta('1525-1541','PAN',None,'Castela do Ouro (Espanha)',[VPE])
corta(T,'USA',None,NADA,['Flórida (Espanha)',NVE])
# Brasil: feitorias até 1531, as capitanias desde 1534, o governo-geral desde 1549
EBR_='Estado do Brasil (Portugal)'; corta('1525-1531','BRA',None,NADA,[EBR_]); corta('1532-1533','BRA',NE['BRA'].difference(bola(-46.4,-23.95,.3)),NADA,[EBR_]); corta('1532-1533','BRA',None,'São Vicente (Portugal)',[EBR_]); corta('1534-1548','BRA',None,'Capitanias do Brasil (Portugal)',[EBR_])
# --- o que ainda não existia: os Bầu de Tuyên Quang (1527), os naiaques de Madurai (1529, em 'india') e Johor (1528)
corta('1525-1526','VNM',None,'Đại Việt (dinastia Lê)',['Senhores Bầu (Tuyên Quang)'])
MLE='Sultanato de Malaca (corte exilada em Bintão e Kampar)'; ren('1525-1527','Sultanato de Johor-Riau',MLE); ren('1525-1527','Sultanato de Perak',MLE)
# --- Schleswig e Holstein: nas mãos do rei da Dinamarca de 1523 até a partilha entre os irmãos em 1544
SLW_=Polygon([(8.2,54.31),(8.95,54.3),(9.1,54.36),(9.67,54.32),(10.0,54.36),(10.2,54.42),(10.6,54.6),(11.4,54.35),(11.4,54.6),(10.6,55.1),(9.9,55.6),(8.2,55.6)])   # ao norte do Eider e do Levensau: Schleswig (com Fehmarn)
corta('1525-1543','DEU DNK',SLW_,'Ducado de Schleswig (Dinamarca)',['Ducado de Holstein-Gottorp']); corta('1525-1543','DEU DNK',None,'Ducado de Holstein (Dinamarca)',['Ducado de Holstein-Gottorp'])
exec(open('africa51.py').read())
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0] in '?*': print('SEM NOME',y,a,n)
