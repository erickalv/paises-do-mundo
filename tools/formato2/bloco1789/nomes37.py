# Correções dos nomes por peça, 1789-1799. A divisão parte da de 1800 já corrigida (bloco 1800-1814) e muda só o que era diferente;
# a Alemanha é montada à parte (alemanha37.py) e parte da Europa usa o OpenHistoricalMap ano a ano (dohm).
# Datas em 31/dez; artigos citados em docs/decisoes.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Reino da Prússia'
T='1789-1799'; COI='Índia (Companhia Britânica das Índias Orientais)'; EGI='Egito (eialete otomano)'
def cl(n,y):
    '''forma da Cliopatria no ano dado'''
    l=[r[3] for r in CL if r[0]==n and r[1]<=y<=r[2]]; assert l,(n,y); return unary_union(l)
def fora(t,paises,nome):
    """o país inteiro com um nome só"""
    corta(t,paises,None,nome)
def dohm(t,paises,troca):
    """nos anos t, a divisão do OpenHistoricalMap daquele ano com os nomes trocados; o que não estiver em troca fica '?nome'"""
    for y in anos(t):
        for a in paises.split():
            D[y][a]=[[troca.get(o,'?'+o),g,o] for i,g in B[a][1][B[a][0][y]].items() for o in [ON[i] if i else '—']]
def segue(l,paises,de):
    """[(anos, nome novo)] para as peças chamadas de"""
    for t,n in l: corta(t,paises,None,n,de if isinstance(de,list) else [de])
d36(T,' '.join(D36[1800]))
RFE,RFC,RFD,RFK='Reino da França','República Francesa (Convenção Nacional)','República Francesa (Diretório)','República Francesa (Consulado)'
FRN=lambda y:RFE if y<1792 else RFC if y<1795 else RFD if y<1799 else RFK
JUL='Ducado de Jülich (Casa da Baviera)'; SAR='Reino da Sardenha'; REN='Renânia (ocupação francesa)'
exec(open('alemanha37.py').read()); alemanha(); print('Alemanha pronta',flush=True)
# --- França
for y in ANOS: segue([(y,FRN(y))],'FRA MCO','República Francesa (Consulado)')
S89=ohm('Kingdom of Sardinia',1789,'FRA').buffer(.002); SAV=S89.intersection(box(5,44.9,8,46.6)); NIC=S89.intersection(box(6.5,43.4,8,44.7)); ROIA=NIC.intersection(box(7.45,43.93,7.8,44.3))   # vale do Roia: Saorge só caiu em abril de 1794
corta('1789-1791','FRA',SAV.union(NIC),SAR); corta('1792','FRA',NIC,'Nice (ocupação francesa)'); corta('1792-1793','FRA',ROIA,SAR)
corta('1789-1790','FRA',ohm('Papal States',1789,'FRA').buffer(.002).union(faixa((4.80,43.985),(4.86,43.995),(4.96,43.97),(4.95,43.9),(4.86,43.895),(4.785,43.92))),'Avinhão e Condado Venaissino (Estados Papais)')
corta('1789-1792','FRA',h(2812115).buffer(.002),'Condado de Montbéliard (Württemberg)'); corta('1789-1792','FRA',h(2810440).buffer(.002),'Principado de Salm-Salm'); corta('1789-1792','FRA',h(2742090).buffer(.002),'Principados de Nassau')
corta('1789-1797','FRA',h(2831155).buffer(.002),'República de Mulhouse (associada à Confederação Suíça)'); corta('1789-1792','MCO',None,'Mônaco')
COR=box(8.4,41.3,9.7,43.1); corta('1793','FRA',COR,'Córsega (secessão de Paoli)',[RFC]); corta('1793','FRA',unary_union([Point(p).buffer(r) for *p,r in((9.42,42.68,.1),(9.30,42.68,.07),(8.76,42.56,.06))]),RFC,['Córsega (secessão de Paoli)']); corta('1794-1795','FRA',COR,'Reino Anglo-Corso')
VEND=faixa((-2.35,47.05),(-1.95,47.12),(-1.62,47.02),(-1.35,46.95),(-1.2,46.75),(-1.5,46.6),(-1.95,46.68),(-2.15,46.8))
# --- colônias francesas
MTQ,REU=box(-61.4,14.3,-60.7,15),box(55,-21.6,56,-20.7)
corta('1789-1793','FRA',MTQ,'Martinica'); corta('1789-1792','FRA',REU,'Ilha Bourbon (França)')
corta('1789-1793 1795','LCA',None,'Santa Lúcia (França)'); corta('1789-1792','TTO',box(-60.95,11.08,-60.4,11.45),'Tobago (França)'); corta('1789-1796','TTO',box(-62.2,9.9,-60.85,10.95),'Trinidad (Espanha)')
corta('1789-1794','CUW NLD',box(-75,5,-55,25),'Curaçao (Holanda)'); corta('1795-1799','CUW NLD',box(-75,5,-55,25),'Curaçao (República Batava)')
segue([('1789-1794','Demerara-Essequibo e Berbice (Holanda)'),('1795','Demerara-Essequibo e Berbice (República Batava)')],'GUY','Demerara-Essequibo e Berbice (ocupação britânica)')
segue([('1789-1794','Suriname (Holanda)'),('1795-1798','Suriname (República Batava)')],'SUR','Suriname (ocupação britânica)')
# --- Países Baixos, Bélgica, Luxemburgo
RPU='República das Sete Províncias Unidas'; MENO='Estados menores do Sacro Império (condados, abadias, cidades e cavaleiros)'; JUL='Ducado de Jülich (Casa da Baviera)'; PBF='Países Baixos Austríacos (ocupação francesa)'; EBB='Estados Belgas (Revolução de Brabante)'
LGE='Principado-Bispado de Liège'; LGR='República de Liège'; LGF='Liège (ocupação francesa)'
dohm('1789-1794','BEL NLD LUX',{'Sovereign Duchy of Bouillon':'Ducado de Bouillon','Republic of Bouillon':'República de Bouillon','Republic of Liège':LGR,'Republic of the Seven United Netherlands':RPU,'Holy Roman Empire':AH,'Kingdom of Prussia':PRU,'Kingdom of France':RFE,'French Republic':RFC,'—':RPU})
_L=h(2946306).union(h(2831137)); corta('1789-1790','BEL NLD LUX',_L,LGR,[AH]); corta('1791 1793','BEL NLD LUX',_L,LGE,[AH]); corta('1792 1794','BEL NLD LUX',_L,LGF,[AH])
corta('1789-1794','NLD',h(2958284),JUL); corta('1789-1794','NLD BEL',h(2958283,2958282,2831130),MENO)
corta('1789-1793','BEL',h(2810078),'Abadia Principesca de Stavelot-Malmedy',[AH])
LUXD=h(2748501).buffer(.002); corta('1789','BEL NLD',NE['BEL'].union(NE['NLD']).difference(LUXD),EBB,[AH]); corta('1792 1794','BEL NLD',NE['BEL'].union(NE['NLD']).difference(LUXD),PBF,[AH]); corta('1794','BEL LUX',LUXD,PBF,[AH]); corta('1794','LUX',Point(6.13,49.61).buffer(.07),AH)
corta('1789-1794','NLD',box(-75,5,-55,25),'Curaçao (Holanda)')
for y in range(1795,1800): segue([(y,FRN(y))],'BEL NLD LUX','República Francesa (Consulado)')
# --- Suíça
CSU='Antiga Confederação Suíça'; RTL='República das Três Ligas (Grisões)'
for y in ANOS: segue([(y,FRN(y))],'CHE','República Francesa (Consulado)')
dohm('1789-1797','CHE',{'Republic of the Seven Tithings':'República do Valais','Free State of the Three Leagues':RTL,'Swiss Confederacy':CSU,'Kingdom of Prussia':'Principado de Neuchâtel (Prússia)','Holy Roman Empire':AH,'French Republic':RFD,'—':CSU})
corta('1789-1797','CHE',h(2831188).union(box(5.95,46.12,6.32,46.37).intersection(sem(1789,'CHE'))),'República de Genebra',[CSU])
BSL=h(2852254).buffer(.002); BSN='Principado-Bispado da Basileia'; BNOR=faixa((6.8,47.25),(6.95,47.2),(7.2,47.29),(7.5,47.33),(7.75,47.4),(7.75,47.6),(6.8,47.6))
corta('1789-1796','CHE',BSL,BSN); corta('1792','CHE',BNOR,'República Rauraciana',[BSN]); corta('1793-1794','CHE',BNOR,RFC,[BSN]); corta('1795-1796','CHE',BNOR,RFD,[BSN]); corta('1797','CHE',BSL,RFD,[AH,CSU])
GRI=h(2830615).buffer(.002); corta('1798','CHE',GRI,'República das Três Ligas (ocupação austríaca)',['República Helvética']); corta('1799','CHE',GRI.union(adm('CHE','Ticino')),'Grisões e Ticino (ocupação austríaca)',['República Helvética'])
# --- Itália
IT_={'Kingdom of Naples':'Reino de Nápoles','Kingdom of Sicily':'Reino da Sicília','Kingdom of Sardinia':SAR,'Papal States':'Estados Papais','Grand Duchy of Tuscany':'Grão-Ducado da Toscana','Duchy of Parma and Piacenza':'Ducado de Parma','Republic of Genoa':'República de Gênova','Republic of Lucca':'República de Lucca','Principality of Piombino':'Principado de Piombino',
 'Duchy of Modena and Reggio':'Ducado de Módena','Duchy of Massa and Carrara':'Ducado de Massa e Carrara','Free State of the Three Leagues':RTL,'Duchy of Milan':AH,'Republic of Venice':'República de Veneza','Holy Roman Empire':AH,'Transpadane Republic':'Lombardia (ocupação francesa)','Cispadane Republic':'República Cispadana','—':AH}
dohm('1789-1796','ITA',IT_)
SUBA=box(6,43.9,9.2,46.6); PIE='República Subalpina (ocupação francesa)'; TRT='Príncipe-Bispado de Trento'; corta('1789-1796','ITA',adm('ITA','Trento'),TRT,[AH])
corta('1796','ITA',SUBA,SAR,[AH]); corta('1796','ITA',box(9.7,43.9,10.3,44.4),'República Cispadana',[AH])
MANT=h(2849102).buffer(.01); LOF='Lombardia (ocupação francesa)'; corta('1796','ITA',MANT,LOF,[AH]); corta('1796','ITA',Point(10.79,45.16).buffer(.06),AH); ROMA=adm('ITA','Ravenna','Forlì-Cesena','Rimini'); corta('1796','ITA',ROMA.difference(box(11.75,44.36,12.02,44.7)).union(box(11.58,44.1,11.87,44.42)),'Estados Papais',['República Cispadana'])
corta('1789-1796','ITA',h(2696926).union(h(2696923)),'Estados Papais')
VEN=h(2832651).buffer(.002); corta('1797','ITA',VEN,'Veneza (ocupação francesa)',[AH])
segue([('1797',SAR),('1798','República Piemontesa (ocupação francesa)'),('1799','Piemonte (ocupação austro-russa)')],'ITA',PIE); TOS='Grão-Ducado da Toscana'; segue([('1797-1798',TOS),('1799',TOS+' (ocupação austríaca)')],'ITA',TOS+' (ocupação francesa)')
BOB=box(9.15,44.6,9.45,45.12); [corta(a,'ITA',BOB,n,[AH]) for a,n in(('1797',SAR),('1798','República Piemontesa (ocupação francesa)'),('1799','Piemonte (ocupação austro-russa)'))]   # Bobbio e o Oltrepò: o OHM deixa sem dono
NOVA=unary_union([g for n,g,_ in D[1796]['ITA'] if n==SAR]).buffer(0); NOVC='República Cisalpina'; [corta(a,'ITA',NOVA,n,[NOVC]) for a,n in(('1797',SAR),('1798','República Piemontesa (ocupação francesa)'),('1799','Piemonte (ocupação austro-russa)'))]   # Novara, Lomellina e Ossola só passaram à Cisalpina em 1800
corta('1799','ITA',None,'República Cisalpina (ocupação austríaca)',['República Cisalpina']); corta('1799','ITA',None,'Lucca (ocupação austríaca)',['República de Lucca'])
EP=['Estados Papais']; corta('1797','ITA',adm('ITA','Ancona'),'República Anconitana',EP); corta('1798','ITA',None,'República Romana',EP); MUM=adm('ITA','Pesaro e Urbino','Ancona','Macerata','Fermo','Ascoli Piceno','Perugia'); corta('1799','ITA',MUM,'Marcas e Úmbria (ocupação austríaca)',EP); corta('1799','ITA',box(11,41,14.2,43.5),'Estados Papais (ocupação napolitana)',EP)
# --- Áustria, Adriático, Bálcãs
VNZ='República de Veneza'
for a in('SVN','HRV','MNE'): corta('1789-1796',a,ohm('Republic of Venice',1789,a).buffer(.002),VNZ,[AH])
BRDA=box(19.03,42.42,19.75,42.8); corta('1789-1795','MNE',BRDA,IO,['Príncipe-Bispado de Montenegro'])   # Piperi e Bjelopavlići só se uniram a Montenegro em 1796
JFR,JRO='Ilhas Jônicas (domínio francês)','Ilhas Jônicas (ocupação russo-otomana)'; ION=['República Septinsular (protetorado russo)']; EPI=unary_union([Point(p).buffer(r) for *p,r in((20.75,38.96,.09),(20.89,38.92,.06),(20.4,39.28,.05),(20.02,39.75,.05))])   # Preveza, Vonitsa, Parga e Butrinto
corta('1789-1797','GRC ALB',EPI,ION[0],[IO]); corta('1789-1796','GRC ALB',None,VNZ,ION); corta('1797','GRC ALB',None,JFR,ION); corta('1798','GRC',box(19,39.1,20.4,40),JFR,ION); corta('1798-1799','GRC',None,JRO,ION)
corta('1789-1797','MLT',None,'Malta (Ordem de São João)'); corta('1798-1799','MLT',None,'Malta (cerco de Valletta)'); corta('1789-1797','ESP',box(3.7,39.75,4.4,40.15),'Espanha')
R1,R2='Principado da Moldávia','Principado da Valáquia'; BUO='Budjak (ocupação russa)'
corta('1789-1790','ROU',None,R2+' (ocupação austríaca)',[R2]); corta('1789-1791','ROU MDA UKR',None,R1+' (ocupação russa)',[R1]); MOLO=faixa((25.0,48.2),(26.07,48.0),(26.25,47.75),(26.72,47.25),(26.85,47.0),(26.95,46.7),(26.98,46.45),(27.2,46.08),(27.25,45.85),(27.5,45.6),(28.0,45.42),(27.3,45.3),(26.3,45.4),(25.5,46.0)); corta('1789-1790','ROU',MOLO,'Oeste da Moldávia (ocupação austríaca)',[R1+' (ocupação russa)'])
KHO=faixa((25.8,48.8),(26.0,48.08),(26.6,48.15),(27.05,48.0),(27.45,48.05),(27.75,48.3),(27.9,48.55),(28.0,48.8)); corta('1789-1791','UKR MDA',KHO,'Khotyn (ocupação austríaca)',[IO])
# --- Polônia, Lituânia, Curlândia, Yedisan
RDN='República das Duas Nações'; CUR='Ducado da Curlândia e Semigália'
YED=pol(ohm('Ottoman Empire',1789,'UKR','MDA').difference(ohm('Ottoman Empire',1793,'UKR','MDA').buffer(.003))); corta('1789-1791','UKR MDA',YED,'Yedisan (ocupação russa)',[IR])
corta('1789','UKR MDA',ohm('Ottoman Empire',1793,'UKR','MDA').buffer(.01),BUO,[IO]); corta('1790-1791','UKR MDA',None,BUO,[IO]); corta('1789','UKR',unary_union([Point(28.84,45.35).buffer(.2),Point(29.27,45.44).buffer(.2),box(28.9,45.1,29.9,45.42)]),IO,[BUO])   # em 1789 Izmail e Kiliya ainda eram otomanas
for y in range(1789,1795): corta(y,'POL LTU BLR UKR MDA',ohm('Poland-Lithuania',y,'POL','LTU','BLR','UKR',*(['MDA'] if y<1793 else [])).buffer(.002),RDN if y<1794 else RDN+' (ocupação estrangeira)'); corta(y,'LVA',ohm('Poland-Lithuania',y,'LVA').buffer(.002),CUR); corta(y,'LTU',box(20.9,55.85,21.3,56.45).intersection(ohm('Poland-Lithuania',y,'LTU')),RDN if y<1794 else RDN+' (ocupação estrangeira)')
corta('1791','RUS',Point(37.32,44.89).buffer(.09),'Anapa (ocupação russa)',[IO])
# --- Cáucaso, Irã, Oriente Médio
KAZE='Canatos do Azerbaijão'; corta('1789-1794','ARM AZE TUR IRN',None,KAZE,['Canatos de Erivã e Nakhchivan (Pérsia)']); corta('1796','IRN',None,'Pérsia',['Mashhad (afexáridas)'])
EGM='Egito (beis mamelucos, eialete otomano)'; corta('1789-1797','EGY',None,EGM); corta('1789-1797','EGY',ohm('Ottoman Empire',1789,'EGY').intersection(box(32.6,27.5,36,31.6)),EGM) if 0 else None
HASA=box(47.0,22.8,51,28.9); BKH='Emirado de Bani Khalid (Hasa e Qatif)'
corta('1793-1794','LBY',None,'Trípoli (Ali Burghul, governador otomano)',['Paxalato de Trípoli (dinastia Caramanli)']); corta('1789-1791','DZA',Point(-.68,35.72).buffer(.1),'Orã e Mers el-Kébir (Espanha)')
# --- Índia (os reinos entram por cidade em zonas37.py)
corta('1789-1794','PAK',Point(66.99,24.87).buffer(.22),'Canato de Kalat',['Amirados do Sind (Talpur)'])
# --- Sudeste Asiático, Japão, Pacífico
IOH='Índias Orientais Holandesas'; IOB=IOH+' (ocupação britânica)'; corta('1789-1794','IDN',None,IOH,[IOB]); corta('1795','IDN',adm('IDN','Maluku'),IOH,[IOB]); corta('1789-1794','MYS',None,'Malaca (Holanda)',['Malaca (ocupação britânica)']); corta(T,'MYS',box(100.33,5,101,5.8),'Kedah, Kelantan e Terengganu (tributários do Sião)',['Penang (Companhia Britânica das Índias Orientais)'])
corta('1789-1794','KHM',adm('KHM','Batdâmbâng','Siemréab','Bântéay Méanchey','Krong Pailin','Otdar Mean Chey'),'Reino do Camboja',['Sião'])
corta('1789-1798','JPN',None,'Ezo (ainus; domínio Matsumae no sul)',['Ezo (ainus; leste sob o xogunato desde 1799)']); corta('1789-1798','TON',None,'Tonga',['Tonga (guerra civil)']); corta('1789-1794','USA',None,'Ilhas Havaianas (chefias rivais)',['Reino do Havaí','Reino de Kauai'])
# --- América do Norte
EUA='Estados Unidos'; VNE='Vice-Reino da Nova Espanha (Espanha)'; FLO='Flórida (Espanha)'
corta('1789-1790','CAN',None,'Província de Quebec (britânica)',['Alto Canadá (britânico)','Baixo Canadá (britânico)']); corta('1789-1798','CAN',None,'Ilha de São João (britânica)',['Ilha do Príncipe Eduardo']); corta('1789-1790','USA',adm('USA','Vermont'),'República de Vermont',[EUA])
corta('1790-1794','CAN',Point(-126.62,49.6).buffer(.22),'Nootka (posto espanhol)')
NATC=faixa((-91.75,30.95),(-91.0,30.95),(-90.85,31.6),(-90.7,32.2),(-90.72,32.5),(-91.3,32.55)); corta('1789-1797','USA',NATC.union(Point(-88.03,31.5).buffer(.12).union(box(-88.12,30.9,-87.92,31.5))),FLO,[EUA])
POSB='Postos britânicos nos Grandes Lagos'; corta('1789-1795','USA',unary_union([Point(p).buffer(r) for *p,r in((-83.07,42.33,.17),(-84.62,45.86,.16),(-79.06,43.26,.09),(-76.5,43.45,.09),(-73.35,44.95,.07))]),POSB,[EUA])
HAU='Senecas (haudenosaunees)'; corta('1789-1796','USA',adm('USA','New York').intersection(faixa((-79.8,41.95),(-77.98,41.95),(-77.98,42.6),(-77.85,42.75),(-77.75,42.95),(-77.7,43.05),(-77.85,43.12),(-78.02,43.15),(-78.02,43.4),(-79.1,43.4))),HAU,[EUA])
# --- Caribe e América do Sul
fora('1789-1798','HTI','Saint-Domingue'); PLA='Vice-Reino do Rio da Prata (Espanha)'; PRV='Vice-Reino do Peru (Espanha)'
corta('1789-1795','PER',ohm('Viceroyalty of the Río de la Plata',1789,'PER').buffer(.002),PLA,[PRV])   # a intendência de Puno passou ao Peru em 1796
corta('1789-1796','VIR',None,'Índias Ocidentais Dinamarquesas') if 0 else None
exec(open('africa37.py').read())
_q=collections.defaultdict(set)
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0]=='?': _q[a,n].add(y)
for k,v in _q.items(): print('SEM NOME',k,sorted(v),flush=True)
