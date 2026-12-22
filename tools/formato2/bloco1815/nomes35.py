# Correções dos nomes por peça, 1815-1839. Parte da divisão já corrigida de 1840 (bloco 1840-1869) e muda só o que era diferente:
# d34(anos, países) copia 1840; corta(anos, países, forma ou None, nome novo, nomes de origem, fontes de origem) troca o nome.
# Datas em 31/dez; artigos citados em docs/decisoes.
AE,IO,IR,QI,PRU='Império Austríaco','Império Otomano','Império Russo','Império Qing','Reino da Prússia'
T='1815-1839'; COI='Índia (Companhia Britânica das Índias Orientais)'; EGI='Egito (eialete otomano)'
def cl(n,y):
    '''forma da Cliopatria no ano dado'''
    l=[r[3] for r in CL if r[0]==n and r[1]<=y<=r[2]]; assert l,(n,y); return unary_union(l)
def fora(t,paises,nome):
    """o país inteiro com um nome só"""
    corta(t,paises,None,nome)
d34(T,' '.join(D34[1840]))
# --- Europa ocidental
corta('1815-1829','BEL NLD',None,'Reino Unido dos Países Baixos',['Bélgica','Países Baixos']); corta('1830','BEL',None,'Bélgica (Revolução Belga)',['Bélgica'])
corta('1815-1829','BEL',adm('BEL','Luxembourg'),'Luxemburgo')   # o grão-ducado incluía a atual província belga até 1830
LUXC=Point(6.13,49.61).buffer(.09); corta('1830','LUX',NE['LUX'].difference(LUXC),'Bélgica (Revolução Belga)'); corta('1831-1838','LUX',NE['LUX'].difference(LUXC),'Bélgica')   # a fortaleza ficou com a guarnição prussiana
LIMB=ohm('Belgium',1835,'NLD').difference(Point(5.69,50.85).buffer(.06)); corta('1830','NLD',LIMB,'Bélgica (Revolução Belga)'); corta('1831-1838','NLD',LIMB,'Bélgica')   # Maastricht continuou holandesa
# --- Alemanha e Áustria em 1815: a troca de Salzburgo pelo Palatinado só veio em abril de 1816
BAV='Reino da Baviera'; HDA='Grão-Ducado de Hesse'; PAL='Palatinado e Hesse renano (administração austro-bávara)'; HBD=ohm('Grand Duchy of Hesse',1814,'DEU')
SALZ=sem(1815,'AUT').difference(adm('AUT','Tirol','Vorarlberg').buffer(.03)); corta('1815','AUT',SALZ,BAV)
ESQR=adm('DEU','Rheinland-Pfalz','Saarland'); corta('1815','DEU',sem(1815,'DEU').intersection(ESQR).buffer(.002),PAL,[BAV]); corta('1815','DEU',ESQR,PAL,[HDA,'Landgraviato de Hesse-Homburg'])
corta('1815','DEU',HBD.difference(ESQR).intersection(box(7.6,50.9,9.0,51.7)),HDA,[PRU]); corta('1815-1816','DEU',box(6.9,49.4,7.4,49.85),PRU,['Grão-Ducado de Oldemburgo'])   # Ducado da Vestfália até julho de 1816; Birkenfeld é de abril de 1817
# ducados saxões antes da partilha de 12/11/1826
SGA,SCS,SHB,SCG='Ducado de Saxe-Gota-Altemburgo','Ducado de Saxe-Coburgo-Saalfeld','Ducado de Saxe-Hildburghausen','Ducado de Saxe-Coburgo-Gota'; SME='Ducado de Saxe-Meiningen'
corta('1815-1825','DEU',None,SGA,['Ducado de Saxe-Altemburgo']); corta('1815-1825','DEU',box(9.8,50.55,11.2,51.3),SGA,[SCG])
corta('1815-1825','DEU',faixa((10.62,50.47),(10.7,50.56),(10.95,50.52),(10.98,50.44),(10.93,50.36),(10.87,50.2),(10.62,50.18),(10.6,50.35)),SHB,[SME]); corta('1815-1825','DEU',box(11.03,50.12,11.3,50.3),SHB,[SCG])
corta('1815-1825','DEU',None,SCS,[SCG]); corta('1815-1825','DEU',box(11.2,50.42,11.65,50.78),SCS,[SME])
LICH=ohm('Saxe-Coburg and Gotha',1830,'DEU').difference(ohm('Saxe-Coburg and Gotha',1836,'DEU').buffer(.003)).intersection(box(6.8,49.2,7.8,49.9)); corta('1816-1825','DEU',LICH,SCS); corta('1826-1833','DEU',LICH,SCG)
# --- Itália
corta('1815','ITA',box(12.0,35,15.66,38.32).difference(faixa((15.62,38.32),(15.655,38.2),(15.6,38.0),(15.66,37.9),(15.7,38.32))),'Reino da Sicília',['Reino das Duas Sicílias']); corta('1815','ITA',None,'Reino de Nápoles',['Reino das Duas Sicílias'])
corta('1815-1816','ITA',None,'Ducado de Lucca (administração austríaca)',['Ducado de Lucca']); corta('1815-1828','ITA',box(9.97,43.95,10.32,44.17),'Ducado de Massa e Carrara',['Ducado de Módena'])
# --- Península Ibérica: a guerra carlista e a liberal entram por cidade em zonas35.py
corta('1815-1821','PRT',None,'Reino Unido de Portugal, Brasil e Algarves'); corta('1828-1833','PRT',None,'Portugal (reinado de D. Miguel)')
# --- Polônia, Rússia e Escandinávia
RP=sem(1820,'POL','LTU','BLR').buffer(.003); corta('1815-1829','POL LTU BLR',RP,'Reino da Polônia (unido à Rússia)',[IR]); corta('1830','POL LTU BLR',RP,'Reino da Polônia (Revolta de Novembro)',[IR])
COMUM=faixa((29.05,68.9),(29.05,69.86),(29.7,69.97),(31.3,70.0),(31.3,68.9)); corta('1815-1825','NOR RUS',COMUM,'Distrito comum russo-norueguês (Pasvik e Petchenga)')
# --- Bálcãs
corta('1815-1832','SRB KOS BIH MNE BGR MKD',None,IO,['Sérvia'])
R1,R2='Principado da Moldávia','Principado da Valáquia'; DELTA=ohm('Russian Empire',1835,'ROU')
for t,s in(('1821',' (ocupação otomana)'),('1828-1833',' (ocupação russa)')):
    for r in(R1,R2): corta(t,'ROU',None,r+s,[r])
corta('1815-1827','ROU',None,IO,[IR]); corta('1815-1827','ROU',unary_union([Point(27.95,45.27).buffer(.2),Point(25.97,43.9).buffer(.13),Point(24.87,43.75).buffer(.1)]),IO,[R2,R2+' (ocupação otomana)'])   # raias de Brăila, Giurgiu e Turnu
corta('1815-1831','GRC',None,IO,['Grécia']); SAM='Principado de Samos (tributário do Império Otomano)'; corta('1815-1820','GRC',None,IO,[SAM]); corta('1821-1833','GRC',None,'Samos (governo revolucionário)',[SAM])
corta('1830-1839','GRC',box(23.2,34.7,26.5,35.75),EGI,[IO])   # Creta
# --- Cáucaso
SHM='Imamato do Cáucaso (Shamil)'; ABK,MIN='Principado da Abecásia (vassalo russo)','Principado da Mingrélia (vassalo russo)'
corta('1815-1828','RUS GEO AZE',None,'Chechênia e Daguestão (povos e canatos independentes)',[SHM]); corta('1829-1833','RUS GEO AZE',None,'Imamato do Cáucaso',[SHM])
corta('1815-1828','GEO',adm('GEO','Guria'),'Principado da Gúria (vassalo russo)',[IR]); corta('1815-1827','GEO',adm('GEO','Samtskhe-Javakheti').intersection(box(42.3,41,44.2,41.78)),IO,[IR]); corta('1815-1827','GEO',Point(41.67,42.15).buffer(.08),IO); corta('1815-1827','RUS',Point(37.32,44.89).buffer(.09),IO)
PER_=ohm('Persia',1815,'ARM','TUR').union(ohm('Persia',1815,'AZE').intersection(box(44.6,38.8,46.25,39.85)))
for t,n in(('1815-1826','Canatos de Erivã e Nakhchivan (Pérsia)'),('1827','Canatos de Erivã e Nakhchivan (ocupação russa)')): corta(t,'ARM AZE TUR',PER_,n)
corta('1828','TUR',o33('Russian Empire',1885,'TUR').difference(o33('Russian Empire',1876,'TUR').buffer(.01)).difference(box(41,40.9,42.6,41.7)),'Kars e Ardahan (ocupados pela Rússia)')
# --- Ásia Central
RUK=unary_union([ohm('Russian Empire',1820,'KAZ'),NE['KAZ'].intersection(faixa((65.8,54.6),(67.2,54.6),(69.2,54.8),(71.2,54.7),(71.2,55.6),(65.8,55.6)))]);   # com a linha de fortes de Petropavlovsk (1752)
JUN=faixa((46,40),(46,56),(61.6,56),(61.8,52),(62.5,50.6),(63.2,49),(64.3,47.6),(64.3,40)); BUK_=faixa((46.4,50.4),(47.3,50.9),(49.0,51.2),(50.6,51.3),(51.2,50.6),(51.6,49.5),(51.75,48.5),(51.8,47.3),(51.9,46.6),(49.0,45.8),(46.0,48.0))
corta('1815-1821','KAZ',NE['KAZ'].difference(JUN),'Zhuz Médio cazaque (sob proteção russa)',[IR]); corta('1815-1823','KAZ',JUN,'Zhuz Júnior cazaque (sob proteção russa)',[IR]); corta('1815-1823','KAZ',RUK,IR,['Zhuz Médio cazaque (sob proteção russa)','Zhuz Júnior cazaque (sob proteção russa)'])
corta(T,'KAZ',BUK_,'Horda de Bukey (vassala russa)',[IR,'Zhuz Júnior cazaque (sob proteção russa)'])
BSD='Baixo Syr Darya (disputado entre cazaques, Khiva e Kokand)'; corta('1815-1816','KAZ',adm('KAZ','Qyzylorda'),BSD,['Canato de Kokand'])   # Ak-Mechet é de 1817-1820
# --- Oriente Médio
IQM=NE['IRQ'].difference(adm('IRQ','Ninawa','Dihok','Arbil')); corta('1815-1830','IRQ',IQM,'Iraque (mamelucos de Bagdá, vassalos otomanos)')
corta('1815-1819','ARE',None,'Xeicados da costa do Golfo Pérsico')
KHB='Négede (ocupação egípcia; Khalid bin Saud)'; TA='Tribos árabes'; SHA=cl('Emirate of Jabal Shammar',1826); NEG=unary_union([g for n,g,_ in D34[1840]['SAU'] if n==KHB]); HASA=adm('SAU','Ash Sharqiyah').intersection(faixa((47,29.5),(47.2,25),(48.6,24.1),(50.0,23.5),(51.2,23.9),(51.7,24.7),(51,29.5)))
corta('1815-1837','SAU',None,TA,[KHB]); corta('1815-1835','SAU',None,TA,['Emirado de Jabal Shammar']); corta('1815-1817','SAU',cl('Emirate of Diriyah',1815).union(HASA),'Emirado de Diriyah (Primeiro Estado Saudita)',[TA])
corta('1818-1823','SAU',NEG.difference(HASA),'Négede (ocupação egípcia)',[TA]); corta('1819-1829','SAU',HASA,'Al-Hasa (Banu Khalid)',[TA]); corta('1818','SAU',HASA,'Négede (ocupação egípcia)',[TA]); corta('1818-1835','SAU',SHA,"Ha'il",[TA])
for y in range(1824,1838):
    corta(y,'SAU',(cl('Emirate of Nejd',max(y,1824)) if y>1824 else cl('Emirate of Nejd',1826).intersection(box(44.8,22.5,48.2,26.4))).difference(HASA),'Emirado de Négede' if y<1837 else KHB,[TA])
corta('1830-1837','SAU',HASA,'Emirado de Négede',[TA])
AST='Emirado de Asir (Al Aidh)'; TIH='Tihama (xarifes de Abu Arish)'; IMA='Imamato do Iêmen'
corta(T,'SAU',None,EGI,[IO]); corta('1815-1823','SAU',None,EGI,[AST]); corta('1819-1832','YEM',None,IMA,[TIH]); corta('1833-1839','YEM',None,EGI,[TIH]); corta('1815-1838','YEM',None,'Sultanatos do Sul da Arábia',['Áden (britânica)'])
# --- Afeganistão
DUR,KDR,HER_='Império Durrani','Principado de Candaar','Emirado de Herat'; AF1='Afeganistão (Primeira Guerra Anglo-Afegã)'; KDH=adm('AFG','Kandahar','Hilmand','Zabul','Uruzgan','Farah','Nimroz')
corta('1815-1822','AFG',None,DUR,[AF1]); corta('1815-1817','AFG',None,DUR,[HER_]); corta('1823-1838','AFG',None,'Afeganistão',[AF1]); corta('1818-1838','AFG',KDH,KDR,[DUR,'Afeganistão'])
# --- Índia (os sikhs, Multan, Caxemira e Peshawar entram por cidade em zonas35.py)
SIK='Império Sikh'; SIKD=unary_union([g for a in('PAK','IND','KAS') for n,g,_ in D34[1840][a] if n==SIK]); corta('1815-1832','PAK',None,'Nababado de Bahawalpur',[COI])
MAR=ohm('Maratha Confederacy',1816,'IND').difference(box(73.5,28.2,80,33)); corta('1815-1816','IND',MAR,'Confederação Maratha',[COI]); corta('1817','IND',MAR,'Confederação Maratha (Terceira Guerra Anglo-Maratha)',[COI]); corta('1815-1817','IND',ohm('Rajputana',1816,'IND'),'Reinos rajputes (tributários dos maratas)',[COI])
corta('1815-1817','IND',None,'Awadh (nababos)',['Reino de Awadh'])
VALE=adm('IND','Assam').intersection(faixa((90.55,25.7),(90.55,27.2),(96.2,28.2),(96.2,27.0),(94.6,26.2),(93.9,25.9),(93.0,26.0),(91.8,25.9))); COL='Povos das colinas do nordeste da Índia (nagas, mizos, garos, abors e outros)'
CACH=adm('IND','Assam').intersection(faixa((92.45,24.1),(92.45,25.1),(92.9,25.75),(93.5,25.75),(93.4,24.7),(93.1,24.3))); JAIN=adm('IND','Meghalaya').intersection(box(92.0,24.9,92.9,25.8)); NEI=adm('IND','Arunachal Pradesh','Nagaland','Mizoram','Meghalaya').union(adm('IND','Assam').intersection(box(92.4,23.5,97,28.3)))
corta('1815-1825','IND',NEI,COL,[COI]); corta('1815-1831','IND',CACH,'Reino de Cachar',[COI,COL]); corta('1815-1834','IND',JAIN,'Reino de Jaintia',[COI,COL])
corta('1815-1820','IND',VALE,'Reino Ahom (Assam)',[COI,COL]); corta('1821-1823','IND',VALE,'Assam (ocupação birmanesa)',[COI,COL]); corta('1824','IND',VALE.intersection(box(92.2,25,97,28.5)),'Assam (ocupação birmanesa)',[COI,COL]); corta('1824-1825','IND',VALE,COI,[COL]); corta('1833-1837','IND',VALE.intersection(box(93.3,25,95.2,28.5)),'Reino Ahom (protegido britânico)',[COI])
MANI=adm('IND','Manipur'); corta('1815-1818 1825','IND',MANI,'Reino de Manipur',[COI]); corta('1819-1824','IND',MANI,'Manipur (ocupação birmanesa)',[COI]); corta('1815-1816','IND',adm('IND','Sikkim'),'Reino de Siquim',[COI])
corta('1815','NPL',None,'Nepal (Guerra Anglo-Nepalesa)')
NAYA=adm('NPL','Mahakali','Seti','Bheri').intersection(faixa((80.0,29.2),(80.35,29.06),(80.9,28.82),(81.35,28.45),(81.75,28.2),(82.05,28.02),(82.05,27.6),(80.0,28.0))); corta('1816-1817','NPL',NAYA,'Awadh (nababos)'); corta('1818-1839','NPL',NAYA,'Reino de Awadh')   # Terai ocidental: cedido em 1816, devolvido em 1860
# --- China, Japão
corta('1815-1820','JPN',None,'Ezo (ainus; administração do xogunato)',['Ezo (ainus; domínio Matsumae no sul)'])
# --- Birmânia, Sião e Indochina
BIR='Reino da Birmânia'; ARR=NE['MMR'].intersection(faixa((92,21.6),(92,23),(93.3,22.6),(93.9,20.9),(94.3,19.4),(94.55,17.4),(94.3,15.9),(92,18))); corta('1815-1823','MMR',None,BIR,[COI]); corta('1824','MMR',ARR,BIR,[COI]); corta('1825','MMR',ARR,'Arracão (ocupação britânica)',[COI]); corta('1824-1825','MMR',None,'Tenasserim (ocupação britânica)',[COI])
for y in(1824,1825): corta(y,'MMR',None,BIR+' (Primeira Guerra Anglo-Birmanesa)',[BIR])
corta('1815-1833','KHM',None,'Reino do Camboja',['Camboja (província vietnamita de Trấn Tây)']); corta('1815-1838','VNM',None,'Vietnã (dinastia Nguyễn)',['Đại Nam (Vietnã)'])
corta('1815-1831','VNM',ohm('Principality of Thuận Thành',1820,'VNM'),'Principado de Thuận Thành (cham, vassalo do Vietnã)')
corta('1832-1839','LAO',adm('LAO','Xiangkhoang'),'Muang Phuan (ocupação vietnamita)'); corta('1815-1826','LAO',cl('Kingdom of Vientiane',1820),'Reino de Vientiane (tributário do Sião)',['Sião'])
# --- Malásia e Indonésia
KKT='Kedah, Kelantan e Terengganu (tributários do Sião)'; STR='Estabelecimentos dos Estreitos (Índia Britânica)'; KED=adm('MYS','Kedah','Perlis')
corta('1821-1839','MYS',KED,'Kedah (ocupação siamesa)',[KKT]); corta('1821-1839','MYS',None,'Kelantan e Terengganu (tributários do Sião)',[KKT])
MLC=box(101.8,1.9,102.7,2.6)
for t,n in(('1815-1817','Malaca (ocupação britânica)'),('1818-1824','Malaca (Holanda)'),('1825','Malaca (Reino Unido)')): corta(t,'MYS',MLC,n,[STR])
corta('1815-1818','SGP',None,'Sultanato de Johor-Riau'); corta('1815-1823','MYS',adm('MYS','Johor'),'Sultanato de Johor-Riau'); corta('1819-1825','SGP',None,'Singapura (Companhia Britânica das Índias Orientais)'); corta('1815-1825','MYS',box(99.5,3.5,101,6.5),'Penang (Companhia Britânica das Índias Orientais)',[STR])
IOH='Índias Orientais Holandesas'; IOB=IOH+' (ocupação britânica)'; corta('1815','IDN',None,IOB,[IOH]); corta('1816','IDN',adm('IDN','Maluku','Maluku Utara'),IOB,[IOH]); corta('1816-1818','IDN',adm('IDN','Sumatera Barat'),IOB,[IOH])
corta('1815-1824','IDN',ohm('British Bencoolen',1820,'IDN'),'Bencoolen (britânica)',[IOH,IOB]); corta('1815-1827','IDN',adm('IDN','Papua','Papua Barat'),'Povos papuas',[IOH,IOB]); corta('1815-1825','IDN',ohm('Sultanate of Banjar',1820,'IDN'),'Sultanato de Banjar',[IOH,IOB])
corta('1815-1820','IDN',adm('IDN','Sumatera Selatan'),'Sultanato de Palembang',[IOH,IOB]); corta('1815-1823','IDN',adm('IDN','Kepulauan Riau'),'Sultanato de Johor-Riau',[IOH,IOB])
# --- Pacífico
fora(T,'NZL','Nova Zelândia (maoris)'); AUO='Austrália Ocidental (britânica)'; NSW='Nova Gales do Sul (britânica)'; ABO='Povos aborígenes'
corta('1815-1835','AUS',None,NSW,['Austrália Meridional (britânica)']); corta('1815-1824','AUS',None,NSW,['Terra de Van Diemen (britânica)'])
# --- América do Norte
NCO='Nova Caledônia e Colúmbia (Cia. da Baía de Hudson)'; ORE='Oregon (ocupação conjunta do Reino Unido e dos Estados Unidos)'; NTE='Território do Noroeste (licença da Cia. da Baía de Hudson)'; NTW='Território do Noroeste (postos da Cia. do Noroeste)'; RUP='Terra de Rupert (Cia. da Baía de Hudson)'; ASS='Colônia do Rio Vermelho (Assiniboia)'; EUA='Estados Unidos'
CANS='Alto e Baixo Canadá (britânicos)'; corta(T,'CAN',None,'Alto Canadá (britânico)',[CANS],['Province of Upper Canada']); corta(T,'CAN',None,'Baixo Canadá (britânico)',[CANS])
corta('1815-1817','CAN',ohm('United States',1816,'CAN'),EUA,[RUP]); corta('1815-1817','USA',ohm('Red River Colony',1816,'USA'),ASS,[EUA])
corta('1815-1817','CAN USA',None,'Colúmbia (postos de peles da Cia. do Noroeste)',[ORE]); corta('1815-1820','CAN',None,'Nova Caledônia (postos de peles britânicos)',[NCO]); corta('1815-1820','CAN',None,NTW,[NTE]); corta('1815-1819','CAN',ohm('Colony of Cape Breton',1816,'CAN'),'Cabo Bretão (britânico)')
VNE='Vice-Reino da Nova Espanha (Espanha)'; IMX='Império Mexicano'; NUE='Faixa do Nueces e oeste do Texas (disputada por Texas e México)'; MX='México'; TXR='República do Texas'
corta('1815-1835','USA',None,MX,[NUE]); corta('1815-1834','USA',None,MX,[TXR]); corta('1835','USA',None,'Texas (Revolução do Texas)',[TXR]); corta(T,'MEX',None,MX,['Yucatán (rebelião federalista)'])
corta('1815-1820','USA MEX',None,VNE,[MX]); corta('1821-1822','USA MEX',None,IMX,[MX])
corta('1815-1820','USA',adm('USA','Florida'),'Flórida (Espanha)'); corta('1815-1820','USA',ohm('Louisiana Neutral Ground',1816,'USA'),'Terra neutra da Louisiana (Estados Unidos e Espanha)')
CGG='Capitania-Geral da Guatemala (Espanha)'; RFC='República Federal da América Central'; SLU='El Salvador (último Estado da Federação)'; CA_='GTM SLV HND NIC CRI'; CAN5=['Guatemala',SLU,'Honduras','Nicarágua','Costa Rica']; CHI=adm('MEX','Chiapas')
corta('1815-1820',CA_,None,CGG,CAN5); corta('1821',CA_,None,'América Central (independente da Espanha)',CAN5); corta('1822',CA_,None,IMX,CAN5); corta('1822','SLV',None,'El Salvador (resistência à anexação mexicana)'); corta('1823-1837',CA_,None,RFC,CAN5); corta('1829-1830','CRI',None,'Costa Rica (fora da Federação)',[RFC]); corta('1838','GTM SLV',None,RFC+' (em dissolução)')
corta('1838-1839','GTM',o34('Los Altos',1848,'GTM'),'Estado de Los Altos')
corta('1815-1820','MEX',CHI,CGG); corta('1823','MEX',CHI,'Chiapas (junta provisória)'); corta('1824-1839','MEX',CHI.intersection(faixa((-93.0,15.0),(-93.0,15.6),(-92.55,15.5),(-92.12,15.25),(-92.0,14.3),(-93.0,14.3))),'Soconusco (neutro, disputado por México e América Central)')
corta('1815','FRA',box(-62,15.8,-60.9,16.6),'Guadalupe (ocupação britânica)'); corta('1815','SUR',None,'Suriname (ocupação britânica)'); corta('1815','SPM',None,None); corta('1815-1816','FRA',None,'Guiana Francesa (ocupação luso-brasileira)',['Guiana Francesa'])
corta('1815-1819','HTI',ohm('Kingdom of Haiti',1816,'HTI'),'Reino do Haiti (Henrique I)'); corta('1815-1819','HTI',None,'República do Haiti',['Haiti']); fora('1815-1820','DOM','Santo Domingo (Espanha)'); fora('1821','DOM','Haiti Espanhol (independência efêmera)')
# --- América do Sul (as guerras de independência entram por cidade em zonas35.py)
corta('1815-1830','GUY',None,'Demerara-Essequibo e Berbice (britânicas)')
def pais(n0,paises,l):
    '''o nome de 1840 trocado em cada período: [(anos, nome)]'''
    for t,n in l: corta(t,paises,None,n,n0)
RNG='República de Nova Granada'; GC='Grã-Colômbia'; VRG='Vice-Reino de Nova Granada (Espanha)'; VEI='Venezuela (Guerra de Independência)'; RAQ='Real Audiência de Quito (Espanha)'; VRP='Vice-Reino do Peru (Espanha)'; PEI='Peru (Guerra de Independência)'
corta(T,'PAN CRI',None,RNG,['Estado do Istmo (Panamá)'])
pais([RNG],'COL PAN BRA VEN ECU PER',[('1815','Províncias Unidas de Nova Granada'),('1816-1818',VRG),('1819-1820','República da Colômbia (Nova Granada)'),('1821-1829',GC),('1830','Colômbia (Grã-Colômbia em dissolução)')])
pais(['Venezuela'],'VEN GUY COL BRA',[('1815','Capitania-Geral da Venezuela (Espanha)'),('1816-1820',VEI),('1821-1829',GC)])
corta('1815-1831','ECU',adm('ECU','Galápagos'),None); pais(['Equador'],'ECU COL PER',[('1815-1818',VRG),('1819-1821',RAQ),('1822-1829',GC)]); corta('1820-1821','ECU',ohm('Free Province of Guayaquil',1821,'ECU'),'Província Livre de Guayaquil')
corta('1830-1831','COL',ohm('Ecuador State',1831,'COL').intersection(box(-79.2,0,-75.2,3.6)),'Equador',[RNG,'Colômbia (Grã-Colômbia em dissolução)'])   # Cauca e Pasto uniram-se ao Equador até 1832
pais(['Peru'],'PER CHL ECU BRA BOL COL',[('1815-1820',VRP),('1821-1823',PEI),('1836-1837','Confederação Peru-Boliviana'),('1838','Confederação Peru-Boliviana (Guerra da Confederação)')])
corta('1815-1824','BRA',None,'Povos indígenas',['Bolívia']); pais(['Bolívia'],'BOL BRA CHL ARG PER PRY',[('1815-1824','Alto Peru (realistas)'),('1836-1837','Confederação Peru-Boliviana'),('1838','Confederação Peru-Boliviana (Guerra da Confederação)')])
pais(['Chile'],'CHL ARG',[('1815-1816','Capitania-Geral do Chile (Espanha)'),('1817','Chile (governo patriota)')])
CFA,CRR='Confederação Argentina','Corrientes (em guerra com Rosas)'; PUP='Províncias Unidas do Rio da Prata'; PUS=PUP+' (sem governo central)'; LFA='Liga Federal (Artigas)'
corta('1815-1838','ARG',None,CFA,[CRR]); corta('1815-1820','ARG',adm('ARG','Misiones'),CFA,['Paraguai']); pais([CFA],'ARG CHL',[('1815-1819 1825-1826',PUP),('1820-1824 1827-1830',PUS)])
corta('1815-1819','ARG',ohm('Federal League',1816,'ARG'),LFA,[PUP]); corta('1820','ARG',ohm('Republic of Entre Ríos',1820,'ARG'),'República de Entre Ríos',[PUS]); corta('1820','ARG',ohm('Tucumán',1820,'ARG'),'República de Tucumán',[PUS])
corta('1830','ARG',adm('ARG','Córdoba','San Luis','Mendoza','San Juan','La Rioja','Catamarca','Tucumán','Santiago del Estero','Salta','Jujuy'),'Liga do Interior (unitária)',[PUS]); corta('1825','BOL',adm('BOL','Tarija').intersection(box(-65.5,-23,-63.6,-20.5)),PUP,['Bolívia'])
corta('1815-1827','FLK',None,None); corta('1828-1831','FLK',None,'Ilhas Malvinas (colônia de Buenos Aires)'); corta('1832','FLK',None,'Ilhas Malvinas (guarnição de Buenos Aires)')
RBR='Reino do Brasil (Reino Unido de Portugal, Brasil e Algarves)'; IBR='Império do Brasil'; corta('1815-1835','BRA',None,IBR,['Contestado do Amapá (disputado por Brasil e França)']); corta('1815-1821','BRA PER BOL PRY COL VEN',None,RBR,[IBR])
for t,n in(('1815',LFA),('1816','Banda Oriental (Artigas; invasão luso-brasileira)'),('1817-1820','Banda Oriental (ocupação luso-brasileira)'),('1821',RBR),('1822-1824',IBR),('1825-1827','Banda Oriental (Guerra da Cisplatina)'),('1828-1829','Estado Oriental do Uruguai')): corta(t,'URY',None,n)
# --- Povos indígenas que o mapa do app já mostra fora do domínio dos Estados: ficam como estão
import grid,time; _t0=time.time(); print('até povos indígenas',flush=True)
_mod=re.compile(r'\((Portugal|Espanha|França|Holanda|Reino Unido|brit|ocupa|artigas|guerra|revolu|Áustria|Pérsia|vassal|tribut|sob |Primeir|unid|contr|gover|reina|Henri|Associ|em |sem |fora|último|Cia|postos|independ|licen|disput|mameluc|nabab|dinastia|qas|litoral|realist|patriot|barakz|griquas|bôer|maoris|cham|ainus|Vietn|domínio|xogun|Nova|Grã)',re.I)
_est=re.compile(r'^(Reino|Rep[úu]b|Imp[ée]rio|Vice|Prov|Princ|Ducado|Grão|Sult|Canat|Emir|Estad|Conf|Colôn|Capit|Terr|Índi|Ilha|Nova|Novo|Guiana|Guian|Banda|Alto|Baixo|Santo|Real|Regên|Paxal|Commonw|Imam|Neg|Nég|Liga|Zhuz|Camboja|Libéria|Lagos|Mal(ac|t)|Egito|Sudão|Austr|América|Flórida|Afeg|Peshawar|Áden|Đại|Bélgica|Países|Peru|Chile|Bol[íi]via|Equador|Venezuela|México|Colômbia|Uruguai|Paraguai|Brasil|Grécia|Haiti|Honduras|Nicar|Costa|Guatemala|El Salv|Espanha|Portugal|França|Suécia|Noruega|Dinam|Hungria|Texas|Rio|Serra|Senegal|Argel|Argélia|Arrac|Assam|Awadh|Demerara|Manipur|Nepal|Suriname|Tenasserim|Trans|Xeic|Ezo|Caçadores|Comanches|Ha.il|Grã)')
ERA4=pickle.load(open('../b34/eras.pkl','rb'))[1840]
INDIG=['Barasano/Panenoá','Eduria (Taiwano)','Esse ejja','Harakbut','Juhup-Yuju/Yuhupdëh','Karapana/Muteamasa','Karijona','Kubéwa/Cubeo','Mashco Piro','Matsigenka','Miranha','Gran Chaco (qom, wichís, pilagás e outros povos)','Muina Murui / Murui-Muinanɨ','Nawa','Pacahuara','Tanimuka','Tinigua','Walimanai (Baniwa)','Yaminawá','Yine','kòréβahώ (korebaju/Koreguaje)','Povos indígenas','Território Indígena (cherokees, creeks, choctaws, chickasaws, seminoles e outros)',"T'atsaot'ine",'Ojíbuas','Povos aborígenes','Povos atabascanos']
INDIG=set(INDIG)|{n for a in ('USA','CAN','AUS','COL','PER','BOL','BRA','ARG','ECU','VEN','CHL') for n,_,_ in D34[1840][a] if n and n in ERA4 and not _est.match(n) and not _mod.search(n)}|{n for y in ANOS for n in ERAS[y] if n not in ERA4 and not _est.match(n) and not _mod.search(n)}
open('indig.txt','w').write('\n'.join(sorted(INDIG)))
_ap={}; _ig={}
def forma_app(y):
    """formas do mapa atual do app em y: nome -> polígono (só os de INDIG)"""
    e=next(e for e in grid.hist()['eras'] if e['y0']<=y<=e['y1']); sy=grid.hist()['snaps'][e['s']]['y']
    if e['y0'] in _ap: return _ap[e['y0']]
    U={i for i,u in enumerate(e['u']) if u[0] in INDIG}; o=collections.defaultdict(list)
    for u,t in grid.le_fil3(f'{grid.ASSETS}/hist/f{sy}.bin'):
        k=e['m'][u] if u<len(e['m']) else -1
        if k in U: o[e['u'][k][0]]+=[Polygon(x) for x in t.tolist()]
    r={}
    for n,l in o.items():
        g=pol(make_valid(unary_union([p.buffer(2e-4) for p in l if p.is_valid and p.area>0]))); q=(n,round(g.area,4),tuple(round(v,2) for v in g.bounds)); r[n]=_ig.setdefault(q,g)   # a mesma forma em épocas seguidas é um objeto só: o corte já feito serve
    _ap[e['y0']]=r; return r
# na América do Sul e no Canadá os povos já vieram com a divisão de 1840; aqui entram os que o app mostra só antes dela
_ja={a:{n for n,_,_ in D34[1840][a]} for a in ('USA','CAN','AUS')}
for y in ANOS:
    for n_,g_ in forma_app(y).items():
        for a_,de_ in (('USA',[EUA,VNE,IMX,MX,ORE,'Colúmbia (postos de peles da Cia. do Noroeste)',TXR,NUE,'Texas (Revolução do Texas)',ASS,RUP]),('CAN',[NCO,'Nova Caledônia (postos de peles britânicos)',NTE,NTW,RUP,EUA]),('AUS',[NSW,AUO,'Austrália Meridional (britânica)'])):
            if n_ not in _ja[a_] and g_.intersects(NE[a_]): corta(y,a_,g_,n_,de_)
corta('1815-1828','AUS',None,ABO,[AUO]); corta('1829-1831','AUS',None,'Colônia do Rio Swan (britânica)',[AUO])
exec(open('africa35.py').read())
