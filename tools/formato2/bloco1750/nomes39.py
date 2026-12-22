# Correções dos nomes por peça, 1750-1762. A divisão parte da de 1763 já corrigida (bloco 1763-1788) e muda só o que era diferente.
# Datas em 31/dez; artigos citados em docs/decisoes/2026-12-22-bloco-1750-1762.md.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Reino da Prússia'
T='1750-1762'; COI='Índia (Companhia Britânica das Índias Orientais)'; NADA=None   # NADA: fica o mapa do app
def cl(n,y):
    '''forma da Cliopatria no ano dado'''
    l=[r[3] for r in CL if r[0]==n and r[1]<=y<=r[2]]; assert l,(n,y); return unary_union(l)
def dif(a,b,r=.004): return limpo(a.difference(b.buffer(r)),.006)
d38(T,' '.join(D38[1763]))
RFE='Reino da França'; SAR='Reino da Sardenha'; RDN='República das Duas Nações'
# --- Caribe: onde o mapa do app já tem o governo certo de cada ano, fica ele
corta(T,'GRD VCT LCA DMA SPM',None,NADA); TOB=box(-60.95,11.08,-60.4,11.45); corta(T,'TTO',TOB,NADA)
corta('1759-1762','FRA',None,'Guadalupe (ocupação britânica)',['Guadalupe']); corta('1762','FRA',None,'Martinica (ocupação britânica)',['Martinica'])
corta('1762','CUB',ohm('British Occupation of West Cuba',1762,'CUB').buffer(.002),'Havana e oeste de Cuba (ocupação britânica)')
# --- Itália, Córsega, Minorca, Portugal
COR=box(8.4,41.3,9.7,43.1); PAO='República Corsa'; COR0='Córsega (revolta contra Gênova)'; corta('1750-1754','FRA',COR,COR0,[PAO])
corta('1756-1762','ESP',box(3.7,39.75,4.4,40.15),'Minorca (ocupação francesa)',['Minorca (britânica)'])
# --- Alemanha: ocupações de países inteiros; as partes entram em zonas39.py
SAX='Eleitorado da Saxônia'; SAXP=SAX+' (ocupação prussiana)'; corta('1756-1762','DEU POL CZE',None,SAXP,[SAX])
FRO=' (ocupação francesa)'; RENO=box(5.7,51.15,6.98,52.05); CLE='Cleves, Mörs e Geldern'+FRO
corta('1757-1762','DEU NLD',RENO,CLE,[PRU])
corta('1759-1762','DEU',None,'Frankfurt'+FRO,['Cidade Livre de Frankfurt'])
corta('1760-1761','DEU',box(8.3,50.45,10.4,51.75),'Hesse-Kassel'+FRO,['Landgraviato de Hesse-Kassel']); corta('1759-1762','DEU',box(8.6,49.9,9.8,50.44),'Hanau'+FRO,['Landgraviato de Hesse-Kassel'])
corta('1757','DEU',box(6.99,51.1,9.3,52.75),'Minden, Ravensberg e Mark'+FRO,[PRU])
corta('1757','DEU',None,'Brunsvique-Wolfenbüttel'+FRO,['Principado de Brunsvique-Wolfenbüttel']); corta('1757','DEU',None,'Hesse-Kassel'+FRO,['Landgraviato de Hesse-Kassel'])
corta('1757','DEU',box(6.5,53.1,8.0,53.85),'Frísia Oriental (ocupação francesa e austríaca)',[PRU])
PO_='Prússia Oriental (ocupação russa)'; corta('1758-1761','POL RUS LTU',box(18.7,53,23.5,56),PO_,[PRU])
# --- Rússia, Cáucaso, Ásia Central
KAL='Canato Calmuco (sob suserania russa)'
corta('1750-1755','RUS',adm('RUS','Kamchatka').buffer(.01),'Kamchatka (conquista russa em curso)',[IR])
ZUN='Canato Zungar'; ZGU='Zungária (guerra entre Qing e zungares)'; ALT='Altishahr (cojas, sob suserania zungar)'; ALK='Altishahr (revolta dos cojas contra os Qing)'
DZ={a:ohm('Dzungar Khanate',1750,a).buffer(.003) for a in('CHN','KAZ','KGZ','RUS')}
ALTS=faixa((73,34),(73,41.2),(76,41.0),(79.2,41.95),(80.6,42.5),(82.5,42.55),(84.5,42.65),(86.5,42.5),(87.6,42.0),(88.6,41.0),(89.5,38.5),(89.5,34))   # bacia do Tarim, ao sul da cordilheira Tian Shan
corta('1750-1754','CHN',DZ['CHN'],ZUN,[QI]); corta('1750-1754','CHN',ALTS,ALT,[ZUN])
for a_ in('KAZ','KGZ','RUS'): corta('1750-1754',a_,DZ[a_],ZUN)
corta('1755-1758','CHN',DZ['CHN'],'*z',[QI]); corta('1755-1758','CHN',ALTS,'*t',['*z'])
corta('1755-1756','CHN',None,ZGU,['*z']); corta('1757-1758','CHN',None,QI,['*z']); corta('1755-1756','CHN',None,ALT.replace('zungar','Qing'),['*t']); corta('1757-1758','CHN',None,ALK,['*t'])
corta('1755-1756','KAZ',DZ['KAZ'],ZGU,[QI]); corta('1755-1756','RUS',DZ['RUS'],ZGU,[QI])
KAKA='Reino de Kakheti'; KARA='Reino de Kartli'; corta('1750-1761','GEO ARM AZE',None,KAKA,['Reino de Kartli-Kakheti'])   # Kartli entra em zonas39.py
# --- Irã e Golfo: os territórios de cada pretendente entram pelas cidades em zonas39.py
PER='Pérsia (chefes locais)'; corta(T,'IRN',None,PER,['Império Zande (Karim Khan)']); BKH='Emirado de Bani Khalid (Hasa e Qatif)'; corta('1750-1751','KWT',None,BKH,['Kuwait'])
# --- Índia, Bengala
BGA='Nababado de Bengala (tutelado pela Companhia Britânica)'; BG0='Nababado de Bengala'; corta('1750-1756','BGD',None,BG0,[BGA])
# --- Birmânia, Sião
BIR='Reino da Birmânia'; AYU='Reino de Ayutthaya (Sião)'; LANC='Lan Na (Chiang Mai)'; corta(T,'THA LAO',None,LANC,['Lan Na (vassalo da Birmânia)',BIR]); 
corta('1750-1756','MMR',ohm('Ayutthaya Kingdom',1751,'MMR').buffer(.004),AYU,[BIR]); corta('1750-1756','MMR',None,'Reino de Hanthawaddy Restaurado',[BIR])   # repartido pelas cidades em zonas39.py
# --- Oceano Índico
corta('1750-1755','SYC',None,NADA)
# --- América do Norte
TRE='Treze Colônias (britânicas)'; QUE='Província de Quebec (britânica)'; RES='Reserva Indígena (Proclamação Real de 1763)'; NES='Nova Escócia'; LUI='Luisiana (França)'; FLE='Flórida (Espanha)'
FOR,FOC='Flórida Oriental (britânica)','Flórida Ocidental (britânica)'; CANF='Nova França (Canadá)'; CANB='Canadá (ocupação britânica)'; ACA='Acádia (disputada entre França e Grã-Bretanha)'
corta(T,'CAN',None,NADA,[TRE])   # vale do rio Milk: povos das planícies
FL_=ohm('French Louisiana',1755,'USA').buffer(.002); CC_={a:ohm('Colony of Canada',1755,a).buffer(.002) for a in('USA','CAN')}; AC_={a:ohm('Colony of Acadia',1755,a).buffer(.002) for a in('USA','CAN')}
corta(T,'USA',box(-87.45,24,-79,31.2),FLE,[FOR,FOC]); corta(T,'USA',None,LUI,[FOC]); corta(T,'USA',None,TRE,[FOR])
for t_,n_ in(('1750-1759',CANF),('1760-1762',CANB)):
    corta(t_,'USA',CC_['USA'],n_,[TRE,RES,QUE,NES]); corta(t_,'CAN',CC_['CAN'],n_,[RES,QUE,'Terra Nova',NADA])
corta(T,'CAN',faixa((-74,52.2),(-66,51.3),(-60,50.9),(-57,51.05),(-50,51.0),(-50,64),(-74,64)),NADA,[CANF,CANB])   # interior do Labrador: innus, como no mapa do app
corta('1759','USA',box(-76.5,42.5,-71,45.1),TRE,[CANF])   # lago Champlain: Carillon e Saint-Frédéric perdidos em julho de 1759
corta(T,'USA',FL_,LUI,[TRE,RES]); corta(T,'USA CAN',None,NADA,[RES]); corta(T,'CAN',None,NADA,[QUE])
corta('1750-1754','CAN',AC_['CAN'],ACA,[NES]); corta('1750-1754','USA',AC_['USA'],ACA,[NES,TRE])
CBR=f37('Cabo Bretão (britânico)',1789).buffer(.02); corta('1750-1757','CAN',CBR,'Île-Royale (França)',[NES]); corta('1758-1762','CAN',CBR,'Île-Royale (ocupação britânica)',[NES])
corta('1750-1757','CAN',None,'Ilha de São João (França)',['Ilha de São João (britânica)'])
corta(T,'CAN',NE['CAN'].difference(box(-59.7,46.4,-52.4,51.75)),NADA,['Terra Nova']); corta(T,'CAN',NE['CAN'].intersection(faixa((-59.7,51.75),(-59.7,51.2),(-57.3,51.0),(-56.75,51.45),(-55.2,51.75))),NADA,['Terra Nova'])   # o Labrador era dos innus e inuítes
# --- América do Sul
corta('1762','URY',None,'Vice-Reino do Peru (Espanha)',['Colônia do Sacramento (Portugal)']); corta('1750','BRA VEN',None,'Estado do Maranhão (Portugal)',['Estado do Grão-Pará e Maranhão (Portugal)'])
VP_='Vice-Reino do Peru (Espanha)'; MISS=adm('BRA','Rio Grande do Sul').buffer(.05); corta('1754-1755','BRA',MISS,'Sete Povos das Missões (resistência guarani)',[VP_]); corta('1756-1760','BRA',MISS,'Sete Povos das Missões (ocupação luso-espanhola)',[VP_])
exec(open('africa39.py').read())
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0] in '?*': print('SEM NOME',y,a,n)
