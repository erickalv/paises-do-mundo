# Correções dos nomes por peça, 1763-1788. A divisão parte da de 1789 já corrigida (bloco 1789-1799) e muda só o que era diferente;
# a Alemanha é montada à parte (alemanha38.py). Datas em 31/dez; artigos citados em docs/decisoes.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Reino da Prússia'
T='1763-1788'; COI='Índia (Companhia Britânica das Índias Orientais)'; NADA=None   # NADA: fica o mapa do app (povos indígenas que ele já mostra)
def cl(n,y):
    '''forma da Cliopatria no ano dado'''
    l=[r[3] for r in CL if r[0]==n and r[1]<=y<=r[2]]; assert l,(n,y); return unary_union(l)
def segue(l,paises,de):
    """[(anos, nome novo)] para as peças chamadas de"""
    for t,n in l: corta(t,paises,None,n,de if isinstance(de,list) else [de])
def dif(a,b,r=.004): return limpo(a.difference(b.buffer(r)),.006)
d37(T,' '.join(D37[1789]))
RFE='Reino da França'; SAR='Reino da Sardenha'; RDN='República das Duas Nações'; JUL='Ducado de Jülich (Casa da Baviera)'
exec(open('alemanha38.py').read()); alemanha(); print('Alemanha pronta',flush=True)
# --- França, Córsega, Mônaco
LOR=h(2815359).union(h(2815332)).buffer(.002); corta('1763-1765','FRA',LOR,'Ducado da Lorena e Bar (Estanislau Leszczyński)',[RFE])
corta('1768-1773','FRA',None,'Avinhão e Condado Venaissino (ocupação francesa)',['Avinhão e Condado Venaissino (Estados Papais)'])
COR=box(8.4,41.3,9.7,43.1); PAO='República Corsa'; corta('1763-1768','FRA',COR,PAO,[RFE])   # as praças da costa entram em zonas38.py
# --- Caribe e Guianas
DHOL,DBR,DFR=['Demerara-Essequibo e Berbice '+x for x in('(Holanda)','(ocupação britânica)','(ocupação francesa)')]
corta('1778-1783','LCA',None,'Santa Lúcia (ocupação britânica)'); TOB=box(-60.95,11.08,-60.4,11.45); BWI='Índias Ocidentais Britânicas'
corta('1763-1780','TTO',TOB,BWI); corta('1781-1782','TTO',TOB,'Tobago (ocupação francesa)')
corta('1778-1783','DMA',None,'Dominica (ocupação francesa)'); corta('1779-1782','GRD',None,'Granada (ocupação francesa)'); corta('1779-1782','VCT',None,'São Vicente (ocupação francesa)')
corta('1782','KNA',None,'São Cristóvão e Névis (ocupação francesa)'); corta('1782','MSR',None,'Montserrat (ocupação francesa)'); corta('1782','BHS',None,'Bahamas (ocupação espanhola)')
corta('1781','GUY',None,DBR); corta('1782-1783','GUY',None,DFR)
for a_,b_ in(('1763-1765','Ilhas Malvinas (França)'),('1766','Ilhas Malvinas (disputadas entre França e Grã-Bretanha)'),('1767-1769 1771-1773','Ilhas Malvinas (disputadas entre Espanha e Grã-Bretanha)')): corta(a_,'FLK',None,b_)
corta('1763','FLK',None,NADA)   # desabitadas até fevereiro de 1764
corta('1779-1783','BLZ',None,'Belize (assentamento britânico abandonado)')
MOSQ=ohm('Mosquito Kingdom',1785,'HND','NIC').buffer(.002); GUA='Capitania-Geral da Guatemala (Espanha)'; corta('1763-1786','HND NIC',MOSQ,'Reino Mosquito'); corta('1763-1781','HND',ohm('British Bay Islands',1775,'HND').buffer(.01),'Ilhas da Baía (britânicas)')
# --- Bélgica, Países Baixos, Luxemburgo
corta(T,'BEL NLD',None,'Principado-Bispado de Liège',['República de Liège']); corta(T,'BEL NLD',None,AH,['Estados Belgas (Revolução de Brabante)']); corta('1763-1776','NLD',None,JULP,[JUL])
# --- Grã-Bretanha, Espanha
corta('1763-1764','IMN',None,'Senhorio de Man (sob a Coroa britânica)'); MEN_=box(3.7,39.75,4.4,40.15); corta('1763-1780','ESP',MEN_,'Minorca (britânica)'); corta('1781','ESP',MEN_,'Minorca (sítio franco-espanhol)')
# --- Áustria: o Innviertel só passou da Baviera em maio de 1779
corta('1763-1778','AUT',h(2852593).buffer(.002),'Eleitorado da Baviera',[AH])
# --- Polônia, Lituânia, Prússia, Galícia (primeira partilha, 1772)
CUR='Ducado da Curlândia e Semigália'; PL0=lambda a:ohm('Poland-Lithuania',1763,a).buffer(.002)
for a in 'POL LTU BLR UKR'.split(): corta('1763-1771',a,PL0(a),RDN)
corta('1763-1771','LVA',dif(PL0('LVA'),ohm('Poland-Lithuania',1789,'LVA')),RDN,[IR]); SPI=PL0('SVK'); corta('1763-1768','SVK',SPI,RDN); corta('1769-1771','SVK',SPI,'Spiš (ocupação austríaca)')
corta('1763-1771','POL LTU',ohm('Kingdom of Prussia',1763,'POL','LTU').buffer(.002),PRU,[RDN])
# --- Moldávia, Valáquia, Budjak, Yedisan, Crimeia
R1,R2,BUD,YE,KH='Principado da Moldávia','Principado da Valáquia','Budjak (ocupação russa)','Yedisan (ocupação russa)','Khotyn (ocupação austríaca)'
for n_,p_,l_ in((R2,'ROU',[R2+' (ocupação austríaca)']),(R1,'ROU MDA UKR',[R1+' (ocupação russa)','Oeste da Moldávia (ocupação austríaca)'])):
    corta('1763-1768 1774-1787',p_,None,n_,l_); corta('1769-1773',p_,None,n_+' (ocupação russa)',l_)
corta('1788','ROU',None,R2,[R2+' (ocupação austríaca)'])
corta('1763-1768 1774-1787','UKR MDA',None,IO,[KH]); corta('1769-1773','UKR MDA',None,'Khotyn (ocupação russa)',[KH])
corta('1763-1769 1774-1788','UKR MDA',None,IO,[BUD]); corta('1763-1787','UKR MDA',None,IO,[YE])
BUK=dif(ohm('Ottoman Empire',1763,'ROU','UKR'),ohm('Ottoman Empire',1776,'ROU','UKR')).intersection(box(24.5,47,26.9,48.8)); corta('1763-1768','ROU UKR',BUK,R1,[AH]); corta('1769-1773','ROU UKR',BUK,R1+' (ocupação russa)',[AH]); corta('1774','ROU UKR',BUK,'Bucovina (ocupação austríaca)',[AH])
OT63=ohm('Ottoman Empire',1763,'UKR').buffer(.002); KRI=h(2849499).buffer(.002); CRI='Canato da Crimeia'
corta('1763-1773','UKR',OT63,IO,[IR]); corta('1763-1770 1774-1782','UKR RUS',KRI,CRI,[IO,IR]); corta('1771-1773','UKR RUS',KRI,CRI+' (ocupação russa)',[IO,IR])
KERCH=Point(36.5,45.33).buffer(.12); corta('1774-1782','UKR RUS',KERCH,IR,[CRI])
SIC='Sich de Zaporíjia (protetorado russo)'; corta('1763-1774','UKR RUS',h(2692681).buffer(.002),SIC,[IR])
# --- Rússia: calmucos, Chukotka, Alasca
KAL='Canato Calmuco (sob suserania russa)'
for y in range(1763,1771): corta(y,'RUS KAZ',cl('Kalmyk Khanate',y).difference(NE['UKR']).intersection(box(42,43,52,52)),KAL,[IR])
CHUK=dif(ohm('Russian Empire',1780,'RUS'),ohm('Russian Empire',1765,'RUS')); CHUK=unary_union([p for p in partes(CHUK) if p.centroid.x>150 or p.centroid.x<-100]); corta('1763-1777','RUS',CHUK,'Chukotka (tchuktchis independentes)',[IR])
corta('1763-1783','USA CAN',None,NADA,['América Russa'])
# --- Goa: as Novas Conquistas entraram aos poucos (OpenHistoricalMap); sul em 1763, norte em 1781-1788
GOA='Goa (Índia Portuguesa)'; G88=ohm('Portuguese India',1788,'IND')
for a_,b_ in(('1763-1782',1764),('1783-1784',1783),('1785-1787',1785)): corta(a_,'IND',dif(G88,ohm('Portuguese India',b_,'IND')),'Confederação Maratha',[GOA])
# --- Oriente Médio, Irã, Arábia
corta('1763-1778','IRN',None,'Império Zande (Karim Khan)',['Pérsia']); corta('1763-1782','PAK',None,'Sind (dinastia Kalhora)',['Amirados do Sind (Talpur)']); corta(T,'SAU',None,'Tribos árabes',['Emirado de Diriyah (Primeiro Estado Saudita)'])
KAZE='Canatos do Azerbaijão'; BKH='Emirado de Bani Khalid (Hasa e Qatif)'; EGM='Egito (beis mamelucos, eialete otomano)'; corta('1769-1771','EGY',None,'Egito (Ali Bey al-Kabir)',[EGM]); corta('1763-1782','BHR',None,NADA)
# --- Ásia Central
corta('1763-1784','UZB TJK TKM',None,'Canato de Bukhara',['Emirado de Bukhara']); corta('1763-1783','KAZ UZB',None,'Tashkent (disputado entre cazaques e Kokand)',['Estado de Tashkent'])
# --- Birmânia, Sião, Laos, Camboja
BIR='Reino da Birmânia'; SIA='Sião'; AYU='Reino de Ayutthaya (Sião)'; THO='Reino de Thonburi (Sião)'; LANN='Lan Na (vassalo da Birmânia)'; VIE='Reino de Vientiane'; LUA='Reino de Luang Prabang'; CHP='Reino de Champasak'
corta('1763-1784','MMR',adm('MMR','Rakhine'),'Reino de Mrauk-U (Arracão)',[BIR])
_an={y:(1763 if y==1764 else 1775 if y in(1774,1776) else y) for y in ANOS}   # 1764, 1774 e 1776: lacunas do OHM
_tr={'Ayutthaya Kingdom':AYU,'Thonburi Kingdom':THO,'Rattanakosin Kingdom Mandala':SIA,'ອານາຈັກຈຳປາສັກ':CHP,'Mueang Phimai':'Phimai (príncipe Thepphiphit)','Mueang Phitsanulok':'Phitsanulok','Mueang Nakhon Si Thammarat':'Nakhon Si Thammarat','Mueang Sawangkaburi':'Fang (Sawangkhaburi)','Mueang Suwannaphum':CHP,'Nakhon Khuean Khan Kab Kaew Bua Ban':VIE}
def _tha(y):
    L=[]
    for i,g in B['THA'][1][B['THA'][0][_an[y]]].items():
        o=ON[i] if i else '—'
        if o!='—': L.append([_tr.get(o,'?'+o),g,o]); continue
        for p in partes(g):
            c=p.representative_point()
            for reg,n in((box(97,16.2,101.35,21),LANN if y<1775 else BIR),(box(101.35,13.8,106,19),VIE),(box(97,5,103,16.2),'*sul')):
                q=pol(p.intersection(reg))
                if not q.is_empty: L.append([n,q,'—'])
    return L
for y in ANOS:
    if y<1782: D[y]['THA']=_tha(y)
PATN=adm('THA','Pattani','Yala','Narathiwat')
corta('1763-1766','THA',None,AYU,['*sul']); corta('1767-1768','THA',None,'Nakhon Si Thammarat',['*sul']); corta('1769-1781','THA',None,THO,['*sul']); corta('1767-1784','THA',PATN,'Sultanato de Patani')
corta('1763-1766','MMR',ohm('Ayutthaya Kingdom',1763,'MMR').buffer(.004),AYU,[BIR]); corta('1765-1766','MMR',box(97,13.2,99.5,15.5),BIR,[AYU])   # Tavoy tomada em 1764-65
LPc=cl('Kingdom of Luang Phrabang',1770); CHc=ohm('ອານາຈັກຈຳປາສັກ',1770,'LAO').buffer(.003)
corta('1763-1778','LAO',None,VIE,[SIA,'Reino de Vientiane (tributário do Sião)']); corta('1763-1778','LAO',LPc,LUA,[VIE]); corta('1763-1777','LAO',CHc,CHP); corta('1778','LAO',CHc,'Reino de Champasak (ocupação siamesa)'); corta('1779-1781','LAO',None,VIE+' (ocupação siamesa)',['Reino de Vientiane (tributário do Sião)'])
corta('1763-1781','LAO',None,THO,[SIA]); CAM='Reino do Camboja'; corta('1763-1778','KHM',None,CAM,[SIA]); corta('1763-1777','KHM',ohm('ອານາຈັກຈຳປາສັກ',1770,'KHM').buffer(.003),CHP,[CAM]); corta('1779-1781','KHM',None,THO,[SIA]); corta('1771','KHM',None,'Camboja (ocupação siamesa)',[CAM])
# --- Malásia, Austrália, Pacífico
KED='Kedah, Kelantan e Terengganu (tributários do Sião)'; corta('1763-1785','MYS',None,KED,['Penang (Companhia Britânica das Índias Orientais)']); corta('1784','MYS',None,'Selangor (ocupação holandesa)',['Sultanato de Selangor'])
corta('1763-1787','AUS NFK',None,NADA,['Nova Gales do Sul (britânica)']); corta('1763-1787','PYF',None,'Taiti e ilhas da Polinésia (chefias rivais)',['Reino do Taiti'])
# --- América do Norte
EUA='Estados Unidos'; TRE='Treze Colônias (britânicas)'; TRR='Treze Colônias (em rebelião)'; QUE='Província de Quebec (britânica)'; RES='Reserva Indígena (Proclamação Real de 1763)'; FLO='Flórida (Espanha)'; FOR,FOC='Flórida Oriental (britânica)','Flórida Ocidental (britânica)'; NES='Nova Escócia'; POSB='Postos britânicos nos Grandes Lagos'; HAU='Senecas (haudenosaunees)'; VNE='Vice-Reino da Nova Espanha (Espanha)'; LUI='Luisiana (Espanha)'
Q63=ohm('Province of Quebec',1765,'CAN').buffer(.002); corta('1763-1773','CAN',NE['CAN'].difference(Q63),RES,[QUE])
corta('1763-1783','CAN',None,NES,['Nova Brunswick','Cabo Bretão (britânico)']); corta('1763-1782','USA',None,NES,['Aroostook e Madawaska (disputados por Estados Unidos e Reino Unido)'])
corta('1763-1776','USA',None,EUA,['República de Vermont']); corta('1763-1782','USA',None,EUA,[POSB]); corta('1763-1787','USA',None,EUA,[HAU])
NOHI=ohm('Province of Quebec',1778,'USA').buffer(.004); corta('1763-1773','USA',NOHI,RES,[EUA]); corta('1774-1782','USA',NOHI,QUE,[EUA])
corta('1763-1774','USA CAN',None,TRE,[EUA]); corta('1775','USA CAN',None,TRR,[EUA]); corta('1788','UKR MDA',None,IO,['Yedisan (ocupação russa)'])
WF=box(-91.9,29.8,-85.02,33); corta('1763-1782','USA',WF,FOC,[FLO]); corta('1763-1782','USA',None,FOR,[FLO]); corta('1783','USA',NE['USA'].difference(WF).intersection(box(-85.1,24,-79,31.1)),FOR,[FLO])
corta('1779-1780','USA',box(-91.9,30.0,-89.55,33),'Flórida Ocidental (ocupação espanhola)',[FOC]); corta('1780','USA',box(-89.6,30.0,-87.45,32),'Flórida Ocidental (ocupação espanhola)',[FOC]); corta('1781-1782','USA',None,'Flórida Ocidental (ocupação espanhola)',[FOC])
for a_,b_ in(('1763-1765','Luisiana (França)'),('1766','Luisiana (transição da França para a Espanha)'),('1768','Luisiana (governo interino de Aubry após a revolta de 1768)')): corta(a_,'USA',None,b_,[LUI])
corta('1763-1768','USA',adm('USA','California'),NADA,[VNE])
# --- América do Sul
PLA='Vice-Reino do Rio da Prata (Espanha)'; PRV='Vice-Reino do Peru (Espanha)'; NGR='Vice-Reino de Nova Granada (Espanha)'; CHI='Capitania-Geral do Chile (Espanha)'; EBR='Estado do Brasil (Portugal)'
corta('1763-1775','ARG BOL PRY URY CHL BRA PER',None,PRV,[PLA]); corta('1763-1775','ARG',adm('ARG','Mendoza','San Juan','San Luis'),CHI,[PRV]); corta('1763-1776','VEN',None,NGR,['Capitania-Geral da Venezuela (Espanha)'])
corta('1763-1776','URY',Point(-57.83,-34.44).buffer(.13),'Colônia do Sacramento (Portugal)')
GP0=ohm('State of Grão-Pará and Maranhão',1765,'BRA').buffer(.003); corta('1763-1771','BRA',GP0,'Estado do Grão-Pará e Maranhão (Portugal)',[EBR]); corta('1772-1774','BRA',GP0,'Estados do Grão-Pará e Rio Negro e do Maranhão e Piauí (Portugal)',[EBR])
corta('1777','BRA',adm('BRA','Santa Catarina').intersection(box(-49.0,-28.4,-48.2,-27.0)),'Ilha de Santa Catarina (ocupação espanhola)',[EBR])
exec(open('africa38.py').read())
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0] in '?*': print('SEM NOME',y,a,n)
