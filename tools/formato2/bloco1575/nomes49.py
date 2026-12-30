# Correções dos nomes por peça, 1575-1599. A divisão parte da de 1600 já corrigida (bloco 1600-1617) e muda só o que era diferente.
# Datas em 31/dez; artigos citados em docs/decisoes/2026-12-23-bloco-1575-1599.md.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Brandemburgo-Prússia'
T='1575-1599'; COI='Índia (Companhia Inglesa das Índias Orientais)'; NADA=None   # NADA: fica o mapa do app
def cl(n,y):
    '''forma da Cliopatria no ano dado'''
    l=[r[3] for r in CL if r[0]==n and r[1]<=y<=r[2]]; assert l,(n,y); return unary_union(l)
def dif(a,b,r=.004): return limpo(a.difference(b.buffer(r)),.006)
def lado(dom,pts,f,mk=20):
    '''a parte de dom mais perto das cidades da facção f (linha solta)'''
    return zona(pol(dom),[(b,a,x) for a,b,x in pts],P=.01,minkm2=mk)[f].buffer(.002)
def d3(nome,ano,*paises):
    '''o que era de `nome` na divisão já corrigida de 1600-1617 (ou de um bloco seguinte)'''
    return unary_union([g.buffer(1e-4) for a in paises for n,g,_ in (D48 if ano<1618 else D47 if ano<1635 else D46 if ano<1650 else D45 if ano<1660 else D44 if ano<1683 else D43)[ano][a] if n==nome])
def quem(n,ano=1600): return ' '.join(a for a in D48[ano] if any(x==n for x,_,_ in D48[ano][a]))   # países em que o nome aparece
def pt(f,txt):
    '''"lon lat;lon lat" -> pontos da facção f'''
    return [(*map(float,q.split()),f) for q in txt.split(';')]
bola=lambda x,y,r:Point(x,y).buffer(r)
def km(n,g): print(n,'km²',round(km2(g))); return g
d48(T,' '.join(D48[1600]))
RFE='Reino da França'; ESPA='Espanha'; RDN='República das Duas Nações'; DSA='Ducado de Saboia'; VEN='República de Veneza'; CZA='Czarado da Rússia'; NLS='República das Sete Províncias Unidas'; PIN='Povos indígenas do interior da América do Norte'; SUE='Suécia'; DNO='Dinamarca-Noruega'
MOG='Império Mogol'; RAJ0='Reinos rajputes (vassalos do Império Mogol)'; RAJ='Reinos rajputes (tributários dos maratas)'; BG0='Nababado de Bengala'; PER='Pérsia'; PBE='Países Baixos Espanhóis'; SAX='Eleitorado da Saxônia'

INGL,IRLA,ESCO='Reino da Inglaterra','Reino da Irlanda','Reino da Escócia'
CTY='Irlanda (confederação de Tyrone)'; IRL_=unary_union([NE['IRL'],NE['GBR'].intersection(box(-8.2,54.0,-5.4,55.4))]); IRC='''Dungannon -6.77 54.5 a;Omagh -7.3 54.6 a;Strabane -7.46 54.83 a;Enniskillen -7.63 54.35 e;Monaghan -6.97 54.25 a;Cavan -7.36 53.99 a;Donegal -8.11 54.65 b;Ballyshannon -8.19 54.5 b;Letterkenny -7.73 54.95 b;Glenties -8.28 54.79 b;Dungloe -8.36 54.95 b;Carndonagh -7.26 55.25 b
Coleraine -6.67 55.13 i;Ballycastle -6.24 55.2 i;Magherafelt -6.6 54.75 e;Maghera -6.67 54.84 e;Dungiven -6.92 54.93 a;Armagh -6.65 54.35 a;Newry -6.34 54.18 i;Carrickfergus -5.81 54.71 i;Belfast -5.93 54.6 i;Antrim -6.21 54.72 a;Downpatrick -5.72 54.33 i;Derry -7.31 55.0 i;Dundalk -6.4 54.0 i;Carrickmacross -6.72 53.97 a
Sligo -8.47 54.27 b;Manorhamilton -8.18 54.31 e;Carrick-on-Shannon -8.09 53.94 e;Drumshanbo -8.04 54.05 e;Boyle -8.3 53.97 i;Ballina -9.15 54.12 i;Castlebar -9.3 53.86 i;Roscommon -8.19 53.63 i;Longford -7.79 53.73 a;Granard -7.5 53.78 a;Athlone -7.94 53.42 i;Mullingar -7.34 53.52 i;Kells -6.88 53.73 i;Navan -6.68 53.65 i;Drogheda -6.35 53.72 i
Tullamore -7.49 53.27 c;Portlaoise -7.3 53.03 i;Birr -7.91 53.1 c;Dublin -6.26 53.35 i;Rathdrum -6.23 52.93 c;Glenmalure -6.35 52.96 c;Wicklow -6.05 52.98 i;Baltinglass -6.71 52.94 i;Carlow -6.93 52.84 i;Kilkenny -7.25 52.65 i;Wexford -6.46 52.34 i;Waterford -7.11 52.26 i;Galway -9.05 53.27 i;Limerick -8.63 52.66 i;Ennis -8.98 52.84 i;Nenagh -8.2 52.86 i;Naas -6.66 53.22 i;Arklow -6.15 52.8 i
Tralee -9.7 52.27 i;Killarney -9.51 52.06 i;Listowel -9.48 52.45 i;Newcastle West -9.05 52.45 i;Cork -8.47 51.9 i;Bantry -9.45 51.68 d;Castletownbere -9.91 51.65 d;Skibbereen -9.26 51.55 i;Kenmare -9.58 51.88 d;Macroom -8.96 51.9 i;Mallow -8.64 52.14 i;Tipperary -8.16 52.47 i'''
def _irl(ano,reb):   # reb: grupos em armas em 31/12 do ano
    p=[]
    for l in IRC.splitlines():
        for q in l.split(';'): w=q.rsplit(' ',3); p.append((float(w[1]),float(w[2]),'r' if w[3] in reb else 'i'))
    corta(str(ano),'IRL GBR',km('Tyrone '+str(ano),lado(IRL_,p,'r')),CTY,[IRLA])

corta(T,'IRL GBR',None,IRLA,[CTY,'Kinsale (guarnição espanhola)']); _irl(1595,'abe'); _irl(1596,'abe'); _irl(1597,'abe'); _irl(1598,'abec'); _irl(1599,'abec')
# --- França e Saboia: Bresse, Bugey, Gex e a Saboia nas mãos do duque; Saluzzo francês até novembro de 1588
SOF='Saboia (ocupação francesa)'; corta(T,'FRA',None,DSA,[SOF])
SAL=lado(d3(DSA,1600,'ITA').intersection(box(6.85,44.2,7.95,45.0)),pt('s','7.49 44.64;7.39 44.65;7.28 44.68;7.36 44.47;7.4 44.56;7.19 44.58;7.07 44.59;6.99 44.47;7.72 44.85;7.48 44.6;7.2 44.5;7.15 44.69')+pt('d','7.66 44.65;7.72 44.55;7.54 44.39;7.48 44.52;7.33 44.73;7.37 44.78;7.68 44.77;7.6 44.76;7.5 44.78;7.3 44.32;7.33 44.89;7.68 44.91;7.43 44.42;7.8 44.7;7.62 44.98;7.02 44.8;7.23 44.82;6.95 44.3;7.85 44.8;7.83 44.95'),'s')
corta('1575-1587','ITA',km('Saluzzo',SAL),'Marquesado de Saluzzo (França)',[DSA])
PIC=[(1590,1597,[(-3.35,47.72,.08)],'Blavet (guarnição espanhola)'),(1594,1597,[(3.92,49.97,.06)],None),(1595,1597,[(2.34,50.16,.07),(3.24,50.0,.05)],None),(1596,1597,[(1.86,50.93,.12),(1.98,50.86,.06)],None)]
# --- Artois, Cambrésis, Flandres e Hainaut do sul: do rei da Espanha, com os limites de 1600
PBF=pol(f48(PBE,1600).buffer(1e-4).intersection(NE['FRA'])); corta(T,'FRA',km('Países Baixos Espanhóis na França',PBF),PBE,[RFE])
for a,b,l,n in PIC: corta(f'{a}-{b}','FRA',NE['FRA'].intersection(unary_union([bola(*q) for q in l])),n or 'Praças da Picardia (ocupação espanhola)',[RFE,PBE])
# --- Portugal: rei próprio até 1580; os Açores (menos São Miguel e Santa Maria) com António, prior do Crato, até julho de 1583
PUI,CEP='Portugal (União Ibérica)','Ceuta (Portugal, União Ibérica)'; corta('1575-1579',quem(PUI),None,'Reino de Portugal',[PUI]); corta('1575-1579',quem(CEP),None,'Ceuta (Portugal)',[CEP])
corta('1580-1582','PRT',box(-31.6,38.3,-26.9,39.9),'Açores (António, prior do Crato)')
# --- Itália: Ferrara dos Este até janeiro de 1598
FEN='Ducado de Ferrara, Módena e Reggio (Este)'; LUG=lado(NE['ITA'].intersection(box(11.55,44.2,12.35,44.75)),pt('e','11.91 44.42;11.98 44.41;11.94 44.38;11.82 44.45;11.96 44.47;11.83 44.51;11.9 44.5;11.84 44.61')+pt('p','12.2 44.42;11.88 44.29;11.71 44.35;11.64 44.48;12.03 44.38;12.04 44.5;11.8 44.33;12.2 44.55;11.6 44.6;11.99 44.33'),'e')
corta('1575-1597','ITA',unary_union([adm('ITA','Ferrara'),LUG]),FEN,['Estados Papais']); corta('1575-1597','ITA',None,FEN,['Ducado de Módena'])
# --- Sacro Império
HKA,HDA='Landgraviato de Hesse-Kassel','Landgraviato de Hesse-Darmstadt'; ELP,CEL,BWO='Eleitorado do Palatinado','Principado de Luneburgo (Celle)','Principado de Brunsvique-Wolfenbüttel'
corta('1575-1593','DEU',d3('Margraviato de Baden-Baden',1650,'DEU'),'Margraviato de Baden-Baden',['Margraviato de Baden-Durlach'])   # Baden-Durlach ocupa Baden-Baden em novembro de 1594
corta('1575','DEU',None,'Condado de Hohenzollern',['Principado de Hohenzollern-Hechingen','Principado de Hohenzollern-Sigmaringen'])   # partilha de 1576
corta('1575-1582','DEU',d3(HKA,1650,'DEU').intersection(box(7.5,50.0,8.25,50.42)),'Landgraviato de Hesse-Rheinfels',[HKA,HDA])
corta('1575-1595','DEU',None,'Ducado de Saxe-Coburgo-Eisenach',['Ducado de Saxe-Coburgo','Ducado de Saxe-Eisenach'])
corta('1575-1583','DEU',d3('Principado de Calenberg (Hanôver)',1650,'DEU'),'Principado de Calenberg-Göttingen',[BWO])
GRB=lado(unary_union([g for n,g,_ in D[1575]['DEU'] if n in (BWO,'Principado de Calenberg-Göttingen')]).intersection(box(9.6,51.5,10.75,52.0)),pt('g','9.87 51.82;9.86 51.79;10.25 51.73;10.34 51.65;10.34 51.81;10.43 51.71;10.5 51.62;10.13 51.77')+pt('o','10.0 51.71;9.93 51.53;10.43 51.92;10.18 51.89;10.02 51.87;9.65 51.89;9.63 51.65;9.75 51.98;10.62 51.8;10.26 51.51;10.65 51.5;9.86 51.94'),'g',50)
corta('1575-1595','DEU',km('Grubenhagen',GRB),'Principado de Grubenhagen',[BWO,'Principado de Calenberg-Göttingen'])
RHB='Rheinberg (guarnição espanhola)'; ECO='Eleitorado de Colônia'; corta('1575-1583','DEU',None,ECO,[RHB]); corta('1584-1589 1597','DEU',None,'Rheinberg (guarnição holandesa)',[RHB])
corta('1585','DEU',bola(6.69,51.2,.07),'Praças de Colônia (guarnição holandesa)',[ECO]); corta('1587','DEU',bola(7.1,50.73,.06),'Praças de Colônia (guarnição holandesa)',[ECO])
LIN='Condado de Lingen (Casa de Orange)'; corta('1575-1577 1580-1596','DEU',None,PBE,[LIN])
# --- Rússia e Suécia: Korela sueca de novembro de 1580 a 1597; Ivangorod, Jama e Koporie suecas de 1581 a fevereiro de 1590
KXF=ohm('Tsardom of Russia',1590,'FIN'); IGO='Íngria (ocupação sueca)'; KGO='Korela (ocupação sueca)'; corta('1580-1596','FIN',km('Korela na Finlândia',KXF),KGO)
KRL=lado(d3(SUE,1618,'RUS').intersection(box(26.5,59.2,34,63.6)),[(30.14,61.03,'k'),(30.69,61.7,'k'),(31.0,61.1,'k'),(30.35,60.75,'k'),(31.5,61.6,'k'),(30.2,60.6,'k'),(31.8,61.9,'k'),(29.9,61.55,'k'),(30.95,62.1,'k'),(28.75,60.71,'v'),(29.0,60.9,'v'),(28.6,60.55,'v'),(29.45,60.33,'v'),(29.6,60.65,'v'),(29.1,61.1,'v'),(28.9,61.3,'v'),(29.8,60.95,'v'),(31.03,59.95,'i'),(30.3,59.9,'i'),(29.1,59.7,'i'),(28.2,59.38,'i'),(28.6,59.37,'i'),(30.1,59.55,'i'),(29.75,60.0,'i'),(30.7,60.15,'i'),(30.0,60.25,'i'),(28.4,59.65,'i'),(31.4,59.75,'i')],'k'); km('Korela na Rússia',KRL)
corta('1580-1596','RUS',KRL,KGO,[CZA])
IGW=lado(d3(SUE,1618,'RUS').intersection(box(27.3,58.9,31.5,60.3)),pt('i','28.2 59.38;28.6 59.37;29.0 59.71;28.4 59.65;28.75 59.55;29.0 59.45;28.1 59.55')+pt('r','31.03 59.95;30.3 59.9;30.1 59.55;30.7 60.15;29.75 60.0;29.6 59.4;28.1 59.1;28.6 59.05;29.3 59.15;29.5 59.75;30.0 59.3'),'i')
corta('1581-1589','RUS',km('Íngria',IGW),IGO,[CZA])
# (Livônia, Polotsk e Velikiye Luki: 'liv' e 'les', zonas49.py)
# --- Transilvânia: vassala dos otomanos até 1594; aliada dos Habsburgo em 1595-1598; Miguel, o Valente, desde outubro de 1599
# (os nomes vêm do mapa do app; bordas em 'hung' e 'tran', zonas49.py)
TRX=[x for x in ('Principado da Transilvânia (governo imperial)','Principado da Transilvânia (disputado; controlado pelos Habsburgo)') if quem(x)]
for t,n in(('1575-1594','Principado da Transilvânia (vassalo otomano)'),('1595-1598','Principado da Transilvânia (aliado dos Habsburgo)'),('1599','Principado da Transilvânia (Miguel, o Valente, governador imperial)')):
    if TRX: corta(t,'ROU HUN UKR SVK',None,n,TRX)
# --- Cáucaso: a guerra otomano-safávida de 1578-1590 ('cauc', zonas49.py)
KKO='Reinos de Kartli e Kakheti (vassalos otomanos)'; corta('1575-1577',quem(KKO),None,'Reinos de Kartli e Kakheti (vassalos da Pérsia)',[KKO]); corta('1578-1589',quem(KKO),None,'Reinos de Kartli e Kakheti (disputados; guerra otomano-safávida)',[KKO])
corta(T,'ARM',None,PER,[IO]); SMT=lado(unary_union([NE['GEO'],NE['TUR']]).intersection(box(41.3,40.3,44.2,42.0)),pt('s','42.98 41.64;43.48 41.4;42.7 41.11;42.73 41.51;42.06 41.13;43.13 41.13;43.39 41.84;43.6 41.6;43.29 41.63;42.35 41.24')+pt('o','41.63 41.64;43.1 40.6;41.27 39.9;40.99 40.48;41.82 41.18;41.99 40.55;42.17 40.05;43.0 40.3;43.6 40.75;41.5 41.4;42.3 40.6;42.0 41.7;42.3 41.95')+pt('k','44.1 41.85;44.0 41.5;43.6 42.0;42.7 42.05;44.0 41.2;43.84 40.79'),'s')
corta('1575-1577','GEO TUR',km('Samtskhe',SMT),'Atabegado de Samtskhe (Jaqeli)',[IO,'Reinos de Kartli e Kakheti (vassalos da Pérsia)'])
# --- Ásia Central: Tasquente dos xaibânidas de Baba Sultão até 1582 e de Bucara até 1598; Khiva ocupada por Bucara de 1593 a 1598
CKZ,CBU,CKH='Canato Cazaque','Canato de Bukhara','Canato de Khiva'; corta('1575-1581','UZB',None,'Tasquente (xaibânidas de Baba Sultão)',[CKZ]); corta('1582-1597','UZB',None,CBU,[CKZ]); corta('1593-1597',quem(CKH),None,'Canato de Khiva (ocupação de Bucara)',[CKH])
# --- Índia: Khandesh inteiro até 1600 ('india', zonas49.py); Mewar independente
corta(T,'IND',None,MOG,['Sultanato de Khandesh (Asirgarh)'])
# --- Birmânia de Bayinnaung: Ayutthaya vassala até 1584, Lan Na até 1596, Lan Xang até a coroação de Nokeo Koumane (1591)
AYU,LNS,LXG='Reino de Ayutthaya (Sião)','Lan Na (sob suserania de Ayutthaya)','Reino de Lan Xang'; corta('1575-1583',quem(AYU),None,'Reino de Ayutthaya (vassalo da Birmânia)',[AYU]); corta('1575-1595',quem(LNS),None,'Lan Na (vassalo da Birmânia)',[LNS]); corta('1575-1590',quem(LXG),None,'Reino de Lan Xang (vassalo da Birmânia)',[LXG])
# --- Molucas: os portugueses, expulsos de Ternate em dezembro de 1575, só se fixam em Tidore em 1578
AMT='Amboina e Tidore (Portugal)'; corta('1575-1577','IDN',NE['IDN'].intersection(bola(127.4,.69,.09)),NADA,[AMT]); corta('1575-1577','IDN',None,'Amboina (Portugal)',[AMT])
# --- Jurchéns: Nurhaci só reúne os de Jianzhou em 1588
JZ='Jurchéns de Jianzhou (Nurhaci)'; corta('1575-1587',quem(JZ),None,'Tribos jurchéns',[JZ])
# --- Japão e Ezo: mapa do app; os clãs até 1590 em 'jap' (zonas49.py)
corta(T,'JPN',None,NADA,['Ezo (ainus; domínio Matsumae no sul)'])
# --- Marrocos: Arzila portuguesa de 1577 a 1589; Tuat e Gourara desde a conquista de al-Mansur (entre 1583 e 1588)
SAA='Sultanato Saadiano (Marrocos)'; ARZ='Arzila (Espanha)'; corta('1577-1588','MAR',None,'Arzila (Portugal)',[ARZ]); corta('1575-1576 1589-1599','MAR',None,SAA,[ARZ])
TUA='Tuat e Gourara (ocupação marroquina)'; corta('1575-1587','DZA',None,'Tuat, Gourara e Tidikelt (oásis independentes)',[TUA])
# --- Américas: antes de Paraíba (1585), Sergipe (1590), Natal (dezembro de 1599), Trinidad (1592) e Novo México (1598) vale o mapa do app
corta(T,'VGB',None,NADA,['Tortola (Holanda)']); EBR_='Estado do Brasil (Portugal)'; corta('1575-1598','BRA',adm('BRA','Rio Grande do Norte').buffer(.01),NADA,[EBR_]); corta('1575-1584','BRA',adm('BRA','Paraíba').buffer(.01),NADA,[EBR_]); corta('1575-1589','BRA',adm('BRA','Sergipe').buffer(.01),NADA,[EBR_])
corta('1575-1591','TTO',None,NADA,['Trinidad (Espanha)']); NVE='Vice-Reino da Nova Espanha (Espanha)'; corta('1575-1597','USA',None,NADA,[NVE])
exec(open('africa49.py').read())
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0] in '?*': print('SEM NOME',y,a,n)
