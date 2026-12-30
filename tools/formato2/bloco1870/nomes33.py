# Correções dos nomes por peça, 1870-1899. corta(anos, países, forma ou None, nome novo, nomes de origem, fontes de origem)
AH,IA,IO,IR,QI='Áustria-Hungria','Império Alemão','Império Otomano','Império Russo','Império Qing'
T='1870-1899'
cl=lambda n,y:unary_union([r[3] for r in CL if r[0]==n and r[1]<=y<=r[2]])   # Cliopatria
def fora(t,paises,nome):
    """peças do OHM que o mapa do app não nomeia ou nomeia errado: o país inteiro com um nome só"""
    corta(t,paises,None,nome)
# --- Europa Ocidental e Central
EUR='FRA BEL LUX DNK DEU POL CZE AUT HUN SVK SVN HRV BIH ITA ROU UKR SRB MNE LTU RUS'
corta('1871-1899',EUR,None,IA,fonte=['German Reich']); corta(T,EUR,None,AH,fonte=['Austria-Hungary']); corta(T,'FRA ITA',None,'Reino da Itália',fonte=['Italy'])
corta('1870',EUR,None,'Confederação da Alemanha do Norte',fonte=['North German Confederation'])
for f,n in {'Kingdom of Bavaria':'Reino da Baviera','Württemberg':'Reino de Württemberg','Baden':'Grão-Ducado de Baden','Hesse':'Grão-Ducado de Hesse'}.items(): corta('1870','DEU',None,n,fonte=[f])
for a,n in dict(FRA='França',BEL='Bélgica',DNK='Dinamarca').items(): corta(T,a,box(-25,35,30,72),n,fonte=['French Republic','Belgium','Denmark'])
fora(T,'LUX','Luxemburgo')
# --- Bálcãs. O OHM deixa a Bulgária otomana até 1908 e não tem a forma do Império Otomano em 1897
BU08=o32('Tsardom of Bulgaria',1908,'BGR'); PBU=cl('Principality of Bulgaria',1882)
corta(T,'BGR SRB MKD KOS MNE GRC ALB BIH',None,IO,fonte=['Ottoman Empire','—'])
corta('1878-1884','BGR',BU08,'Rumélia Oriental (província autônoma otomana)'); corta('1878-1884','BGR',PBU,'Principado da Bulgária',['Rumélia Oriental (província autônoma otomana)']); corta('1878-1884','BGR',faixa((24.4,42.74),(24.9,42.72),(25.3,42.76),(25.8,42.78),(26.3,42.82),(26.7,42.86),(27.1,42.82),(27.5,42.76),(28.1,42.70),(28.8,42.70),(28.8,44.3),(24.4,44.3)),'Principado da Bulgária',['Rumélia Oriental (província autônoma otomana)'])   # a leste, a divisa seguia a crista dos Bálcãs até o cabo Emine
corta('1885-1899','BGR',BU08,'Principado da Bulgária')
corta('1878-1899','SRB',o32('Tsardom of Bulgaria',1908,'SRB'),'Principado da Bulgária',[IO])
corta(T,'SRB MKD KOS',None,'Sérvia',fonte=['Principality of Serbia','Kingdom of Serbia']); corta(T,'MNE KOS SRB',None,'Principado de Montenegro',fonte=['Principality of Montenegro'])
corta('1878-1899','BIH',None,'Bósnia e Herzegovina (ocupação austro-húngara)'); corta(T,'GRC',None,'Grécia',fonte=['Kingdom of Greece'])
ARTA=faixa((20.975,39.17),(21.0,39.2),(21.03,39.27),(21.1,39.35),(21.3,39.35),(21.3,39.0),(21.05,39.0),(21.02,39.08),(20.975,39.13)); corta('1881-1899','GRC',ARTA,'Grécia',[IO])   # Arta é grega desde 1881, com o rio Arachthos por limite; a linha do OHM passa a leste da cidade
corta('1897','GRC',ohm('Cretan State',1899,'GRC'),'Creta (ocupação das Grandes Potências)'); corta('1898-1899','GRC',None,'Estado de Creta',fonte=['Cretan State'])
corta(T,'GRC',box(26.5,37.6,27.12,37.87),'Principado de Samos (tributário do Império Otomano)',[IO])
DOB=adm('ROU','Constanta','Tulcea'); BESS=ohm('Ottoman Empire',1875,'MDA','UKR').buffer(.01)
corta(T,'ROU MDA UKR',None,'Romênia',fonte=['United Romanian Principalities','Kingdom of Romania','Ottoman Empire']); corta('1870-1877','ROU',DOB,IO); corta('1870-1877','UKR',box(28.0,45.0,29.9,45.48).intersection(BESS),'Romênia')
# --- Rússia, Cáucaso e Ásia Central
corta(T,'RUS UKR BLR KAZ MDA EST LVA LTU POL FIN GEO ARM AZE TUR KAB',None,IR,fonte=['Russian Empire','—'])
corta(T,'TUR',None,IO,fonte=['Ottoman Empire','—']); corta('1870-1877','GEO',None,IO,fonte=['Ottoman Empire'])
corta(T,'RUS',o32('Finland',1917,'RUS'),'Grão-Ducado da Finlândia'); fora(T,'FIN','Grão-Ducado da Finlândia')
KARS=ohm('Russian Empire',1885,'TUR').difference(ohm('Russian Empire',1876,'TUR').buffer(.01)); corta('1877','TUR',KARS,'Kars e Ardahan (ocupados pela Rússia)')
corta(T,'RUS KAZ KGZ',None,IR,fonte=['Qing','Turkmen tribes','—']); TUVA=o32('Uryankhay Republic',1912,'RUS'); corta(T,'RUS',TUVA,QI)   # o Cazaquistão e o Quirguistão já eram russos pelo protocolo de Chuguchak (1864)
corta('1870-1874','RUS',None,'Império do Japão',fonte=['Empire of Japan']); corta('1875-1899','RUS',ohm('Empire of Japan',1885,'RUS'),'Império do Japão')   # Curilas inteiras desde o tratado de São Petersburgo, 7/5/1875
corta('1870-1874','RUS',box(141.4,45.8,144.9,54.5),'Sacalina (indivisa entre Rússia e Japão)',[IR])
AC='UZB TKM TJK KGZ KAZ'
BUK=f32('Emirado de Bukhara (protetorado russo)'); KHI=f32('Canato de Khiva (protetorado russo)'); KH0=ohm('Khanate of Khiva',1872); KOK=ohm('Khanate of Kokand',1875)
corta(T,AC,None,IR); corta('1870-1875',AC,KOK,'Canato de Kokand')
corta('1870-1872',AC,BUK,'Emirado de Bukhara'); corta('1873-1899',AC,BUK,'Emirado de Bukhara (protetorado russo)')
corta('1870-1872',AC,KH0.union(KHI),'Canato de Khiva',[IR]); corta('1873-1899',AC,KHI,'Canato de Khiva (protetorado russo)')
TUR_=ohm('Turkmen tribes',1875,'TKM'); MERV=faixa((60.3,34),(60.3,38.2),(61.2,39.3),(62.5,39.6),(64.3,38.2),(65.5,37.6),(65.5,34)); KRAS=box(52,38.9,54.6,41.4).union(box(52,37.2,54.2,38.9))
corta('1870-1883',AC,TUR_,'Tribos turcomanas',[IR]); corta('1870-1883',AC,KRAS,IR,['Tribos turcomanas']); corta('1881-1883',AC,TUR_.difference(MERV),IR,['Tribos turcomanas'])
corta('1884','TKM',box(61.5,35,64,36.25),'Afeganistão')                             # Panjdeh: guarnição afegã até a batalha de 30/3/1885
PAMO=adm('TJK','Gorno-Badakhshan').intersection(faixa((70.5,36.4),(70.5,38.6),(71.9,38.75),(72.6,38.4),(72.9,37.7),(73.0,37.2),(73.4,37.6),(74.0,37.5),(74.0,36.4))); PAME=adm('TJK','Gorno-Badakhshan').difference(PAMO)
KARD=NE['TJK'].intersection(faixa((69.85,38.55),(69.75,39.05),(70.6,39.45),(72.2,39.45),(72.2,38.75),(71.6,38.5),(71.35,37.95),(70.5,37.95),(70.1,37.6),(69.95,38.1)))
corta('1870-1876','TJK',KARD,'Karategin e Darvaz (principados independentes)'); corta('1870-1882','TJK',PAMO,'Shughnan, Rushan e Wakhan (principados do Pamir)'); corta('1883-1894','TJK',PAMO,'Afeganistão')
corta('1870-1894','TJK',PAME.difference(KARD),'Pamir Oriental (disputado por Rússia, China e Afeganistão)')
# --- Império Otomano, Pérsia, Arábia
fora(T,'IRQ SYR LBN ISR PSX JOR',IO); corta('1870-1877','CYP CYN CNM',None,IO); corta('1878-1899','CYP CYN CNM',None,'Chipre (administração britânica)'); fora(T,'IRN','Pérsia')
ADS=adm('YEM','`Adan','Abyan','Lahij','Shabwah','Hadramawt','Al Mahrah',"Al Dali'"); fora(T,'OMN','Mascate e Omã'); corta(T,'YEM',None,IO); corta('1870-1885','YEM',ADS,'Sultanatos do Sul da Arábia'); corta('1886-1899','YEM',ADS,'Áden e protetorados (britânicos)')
corta('1870-1885','YEM',box(44.8,12.6,45.15,12.9),'Áden (britânica)')
IMAM=NE['YEM'].difference(ADS).intersection(faixa((43.45,13.2),(43.55,14.3),(43.45,15.3),(43.35,16.2),(43.1,16.7),(43.2,17.6),(47,17.6),(47,13.0),(44.2,13.0))); corta('1870-1871','YEM',IMAM,'Imamato do Iêmen')
HEJ,ASI=o31('Kingdom of Hejaz',1919,'SAU'),o31('Emirate of Asir',1919,'SAU'); HASA=adm('SAU','Ash Sharqiyah').intersection(faixa((47,29.5),(47.2,25),(48.6,24.1),(50.0,23.5),(51.2,23.9),(51.7,24.7),(51,29.5)))
fora(T,'SAU','Tribos árabes')
for y in ANOS:
    if y<=1890: corta(y,'SAU',cl('Emirate of Nejd',y),'Emirado de Négede'); corta(y,'SAU',cl('Emirate of Jabal Shammar',y),'Emirado de Jabal Shammar')
    else: corta(y,'SAU',cl('Emirate of Jabal Shammar',1900),'Emirado de Jabal Shammar')
corta('1870','SAU',HASA,'Emirado de Négede'); corta('1871-1899','SAU',HASA,IO); corta(T,'SAU',HEJ.union(ASI),IO); corta('1870','SAU',ASI.intersection(box(42.2,16.5,45,22)),'Emirado de Asir (Al Aidh)')
# --- Afeganistão e Índia
fora(T,'AFG','Afeganistão'); corta('1870-1895','AFG',adm('AFG','Nuristan'),'Cafiristão'); corta('1870-1899','IND PAK KAS BGD MMR',None,'Índia Britânica'); corta(T,'IND',None,'Goa (Índia Portuguesa)',fonte=['Portuguese India']); fora(T,'BTN','Butão'); fora(T,'NPL','Nepal')
corta('1870-1875','PAK',ohm('Khanate of Kalat',1874,'PAK'),'Canato de Kalat'); corta('1870-1892','PAK',ohm('Emirate of Afghanistan',1890,'PAK'),'Áreas tribais pashtuns e Chitral')
corta('1870-1883','PAK',box(60.5,24.8,66.2,30.2),'Kharan e Chagai (chefes balúchis)',['Índia Britânica'])   # Kharan só entrou na órbita britânica em 1884
# --- China, Coreia e Japão
fora(T,'CHN MNG TWN',QI); corta('1895-1899','TWN',None,'Taiwan (Japão)')
corta('1871-1881','CHN',ohm('Russian Empire',1875,'CHN'),'Kulja (ocupação russa)'); corta('1870','CHN',ohm('Russian Empire',1875,'CHN'),'Sultanato de Ili (taranchis)')
RYU=ohm('Ryukyu Kingdom',1871,'JPN'); fora(T,'JPN','Império do Japão'); corta('1870-1871','JPN',RYU,'Reino de Ryukyu'); corta('1872-1878','JPN',RYU,'Domínio de Ryukyu')
corta('1898-1899','CHN',f32('Port Arthur e Dalian (arrendados à Rússia)'),'Port Arthur e Dalian (arrendados à Rússia)'); KIA=f32('Baía de Jiaozhou (arrendada à Alemanha)'); corta('1897','CHN',KIA,'Baía de Jiaozhou (ocupação alemã)'); corta('1898-1899','CHN',KIA,'Baía de Jiaozhou (arrendada à Alemanha)')
WHW=f32('Weihaiwei (arrendada ao Reino Unido)'); corta('1895-1897','CHN',WHW,'Weihaiwei (ocupação japonesa)'); corta('1898-1899','CHN',WHW,'Weihaiwei (arrendada ao Reino Unido)'); corta('1898-1899','CHN',f32('Guangzhouwan (arrendada à França)'),'Guangzhouwan (arrendada à França)')
fora(T,'HKG','Hong Kong'); corta('1870-1898','HKG',NE['HKG'].difference(box(114.10,22.19,114.28,22.335)),QI)       # Novos Territórios: tomados em abril de 1899
# --- Birmânia, Sião e Indochina
UBU=ohm('Kingdom of Burma',1875,'MMR') if any(i and ON[i]=='Kingdom of Burma' for i in B['MMR'][1][B['MMR'][0][1875]]) else sem(1875,'MMR').union(ohm('Qing',1875,'MMR')); SHAN,KARN=adm('MMR','Shan'),adm('MMR','Kayah')
corta('1870-1884','MMR',UBU,'Reino da Birmânia'); corta('1885','MMR',UBU,'Birmânia (ocupação britânica)'); corta('1870-1886','MMR',SHAN,'Estados Shan'); corta('1870-1891','MMR',KARN,'Estados Karenni')
fora(T,'THA','Sião'); KHMS=ohm('Siam',1885,'KHM'); fora(T,'KHM','Camboja'); corta('1870-1892','KHM',KHMS,'Sião'); corta('1893-1899','KHM',None,'Sião',fonte=['Siam'])
fora('1870-1892','LAO','Sião'); fora('1893-1899','LAO','Laos'); corta('1893-1899','LAO',None,'Sião',fonte=['Siam']); corta('1893-1899','LAO',adm('LAO','Champasak').intersection(faixa((105.0,15.6),(105.5,15.32),(105.81,15.11),(105.94,14.9),(105.93,14.6),(105.85,14.3),(105.87,13.8),(105.0,13.8))),'Sião')
TONQ,COCH=f32('Tonquim'),f32('Cochinchina')
JRA=ohm("J'rai",1875,'VNM')
for y in ANOS:
    D[y]['VNM']=[['Đại Nam (Vietnã)',NE['VNM'].difference(COCH),'—'],['Cochinchina',NE['VNM'].intersection(COCH),'—']] if y<1883 else [['Aname',NE['VNM'].difference(unary_union([TONQ,COCH])),'—'],['Tonquim',NE['VNM'].intersection(TONQ),'—'],['Cochinchina',NE['VNM'].intersection(COCH).difference(TONQ),'—']]
corta('1870-1892','VNM',JRA,'Jarais (Reis do Fogo e da Água)',['Đại Nam (Vietnã)','Aname'])
# --- Malásia, Bornéu e Indonésia
MAL='Kedah, Perlis, Kelantan e Terengganu (tributários do Sião)'; SS='Colônia dos Estreitos (britânica)'; BP=lambda n:n+' (protetorado britânico)'
corta(T,'MYS SGP',box(99,0,105.5,8),MAL); STR=ohm('Colony of the Straits Settlement',1885,'MYS','SGP')
for t,k,n in [('1870-1884','Johor','Sultanato de Johor'),('1885-1899','Johor',BP('Johor')),('1870-1887','Pahang','Sultanato de Pahang'),('1888-1895','Pahang',BP('Pahang')),('1870-1873','Perak','Sultanato de Perak'),('1874-1895','Perak',BP('Perak')),('1870-1873','Negeri Sembilan','Negeri Sembilan'),('1874-1895','Negeri Sembilan',BP('Negeri Sembilan'))]: corta(t,'MYS',adm('MYS',k),n)
SEL=adm('MYS','Selangor','Kuala Lumpur','Putrajaya'); corta('1870-1873','MYS',SEL,'Sultanato de Selangor'); corta('1874-1895','MYS',SEL,BP('Selangor')); corta('1896-1899','MYS',adm('MYS','Pahang','Perak','Negeri Sembilan').union(SEL),'Estados Malaios Federados (protetorado britânico)')
corta(T,'MYS SGP',STR,SS); corta(T,'SGP',None,SS)
corta(T,'MYS BRN',box(108,0,120,8),'Brunei'); corta('1870-1887','MYS BRN',None,'Raj de Sarawak',fonte=['Raj of Sarawak']); corta('1888-1899','MYS BRN',None,'Sarawak (protetorado britânico)',fonte=['British Protectorate of Sarawak'])
SAB=ohm('North Borneo',1885,'MYS'); corta('1870-1877','MYS',SAB,'Sultanato de Sulu'); corta('1878-1880','MYS',SAB,'Bornéu do Norte (concessão de Overbeck e Dent)'); corta('1881-1887','MYS',SAB,'Bornéu do Norte (Cia. Britânica de Bornéu do Norte)'); corta('1888-1899','MYS',SAB,'Bornéu do Norte (protetorado britânico)')
fora(T,'IDN','Índias Orientais Holandesas'); fora(T,'TLS','Timor Português'); corta('1870-1873','IDN',adm('IDN','Aceh'),'Sultanato de Aceh'); corta(T,'IDN',f32('Reinos de Bali (independentes)'),'Reinos de Bali (independentes)'); corta('1870-1893','IDN',NE['IDN'].intersection(box(115.8,-9,116.77,-8.15)),'Reino de Lombok (Mataram)')
corta('1870-1897','PHL',None,'Filipinas (Espanha)'); corta('1898','PHL',None,'Filipinas (Revolução Filipina)'); corta('1899','PHL',None,'Filipinas (EUA)')
corta('1870-1877','PHL',ohm('Sultanate of Sulu',1875,'PHL'),'Sultanato de Sulu'); corta('1870-1898','PHL',ohm('Sultanate of Maguindanao',1890,'PHL').union(ohm('Confederate States of Lanao',1890,'PHL')),'Maguindanao, Buayan e Lanao (sultanatos moros)')
corta('1896','PHL',adm('PHL','Cavite'),'Cavite (Katipunan)'); corta('1898','PHL',adm('PHL','Manila','Pasay','Makati','Caloocan','Mandaluyong City').union(Point(120.9,14.48).buffer(.03).intersection(NE['PHL'])),'Manila (ocupação americana)')
# --- Pacífico
NG=f32('Nova Guiné Alemã'); corta('1870-1883','PNG',None,'Povos papuas'); corta('1884-1899','PNG',None,'Nova Guiné Britânica'); corta('1884-1899','PNG',NG,'Nova Guiné Alemã')
corta('1886-1899','SLB',ohm('German New Guinea',1890,'SLB'),'Nova Guiné Alemã')
for y in ANOS:
    for n,b in {'Martini':box(-61.3,14.3,-60.7,15),'Guadalupe':box(-61.9,15.7,-60.9,16.6),'Reunião':box(55,-21.5,56,-20.8),'Guiana Francesa':box(-55,2,-51,6)}.items(): corta(y,'FRA',b,next(x for x in ERAS[y] if x.startswith(n)))
# --- América do Norte e Central
TN=o32('Dominion of Newfoundland',1907,'CAN'); fora(T,'CAN','Canadá'); corta(T,'CAN',TN,'Terra Nova'); corta('1870','CAN',None,'Colônia da Colúmbia Britânica',fonte=['Colony of British Columbia']); corta('1870-1872','CAN',ohm('Prince Edward Island Colony',1870,'CAN'),'Ilha do Príncipe Eduardo'); corta('1870-1879','CAN',ohm('British Arctic Territories',1875,'CAN'),'Territórios Árticos Britânicos')
corta(T,'USA',box(-180,24,-66,72),'Estados Unidos')
corta(T,'MEX',None,'México'); corta(T,'MEX',ohm('Chan Santa Cruz',1890,'MEX'),'Chan Santa Cruz (maias cruzob)')
for a,n in dict(GTM='Guatemala',CRI='Costa Rica',NIC='Nicarágua',HND='Honduras',SLV='El Salvador',HTI='Haiti',DOM='República Dominicana',BLZ='Honduras Britânica').items(): fora(T,a,n)
corta('1870-1893','NIC',ohm('Mosquito Reserve',1885,'NIC'),'Reserva Mosquita (autônoma, Nicarágua)')
# --- América do Sul
fora('1870-1885','COL PAN','Estados Unidos da Colômbia'); fora('1886-1899','COL PAN','Colômbia')
for a,n in dict(PER='Peru',ECU='Equador',VEN='Venezuela',BOL='Bolívia',PRY='Paraguai',URY='Uruguai',GUY='Guiana Britânica',SUR='Guiana Holandesa',ARG='Argentina',FLK='Ilhas Malvinas (britânicas)').items(): fora(T,a,n)
fora('1870-1888','BRA','Império do Brasil'); fora('1889-1899','BRA','Brasil'); corta(T,'CHL',box(-80,-57,-65,-17),'Chile')
LET=NE['COL'].intersection(faixa((-70.95,-2.62),(-70.3,-2.55),(-69.74,-2.95),(-69.35,-3.05),(-69.35,-4.4),(-70.95,-4.4))); corta(T,'COL',LET,'Peru')
ACRE=o32('Bolivia',1902,'BRA'); corta('1870-1898','BRA',ACRE,'Bolívia'); corta('1899','BRA',ACRE,'República do Acre (Luis Gálvez)')
corta(T,'BRA',ohm('Republic of Independent Guiana',1887,'BRA'),'Contestado do Amapá (disputado por Brasil e França)')
corta('1870-1882','ARG',ohm('Bolivia',1880,'ARG'),'Bolívia'); PUNA=ohm('Chile',1890,'ARG').intersection(box(-69,-27.5,-65,-22)); corta('1883','ARG',PUNA,'Bolívia'); corta('1884-1898','ARG',PUNA,'Puna de Atacama (ocupação chilena)')
LITO=adm('CHL','Antofagasta').intersection(box(-71,-24,-66,-21)); corta('1870-1878','CHL',LITO,'Bolívia'); corta('1879-1883','CHL',LITO,'Litoral boliviano (ocupado pelo Chile)'); corta('1884-1899','CHL',LITO,'Litoral boliviano (administração chilena)')
TARA=adm('CHL','Tarapacá'); corta('1870-1878','CHL',TARA,'Peru'); corta('1879-1883','CHL',TARA,'Tarapacá (ocupada pelo Chile)')
TA,AR=o31('Chile',1925,'PER'),adm('CHL','Arica y Parinacota')
for t,n in(('1870-1879','Peru'),('1880-1883','Tacna e Arica (ocupadas pelo Chile)'),('1884-1899','Tacna e Arica (administração chilena)')): corta(t,'PER',TA,n) if n!='Peru' else None; corta(t,'CHL',AR,n)
corta(T,'CHL',box(-110,-28,-109,-27),None)   # Rapa Nui: fica o mapa do app
FUE=adm('ARG','Tierra del Fuego').union(NE['CHL'].intersection(box(-70.6,-55.7,-66,-52.7))); corta('1870-1880','ARG CHL',FUE,'Povos fueguinos (selknam, yámana e outros)')
# Povos indígenas que o mapa do app já mostra fora do domínio dos Estados: ficam como estão
import grid
INDIG=['Barasano/Panenoá','Eduria (Taiwano)','Esse ejja','Harakbut','Juhup-Yuju/Yuhupdëh','Karapana/Muteamasa','Karijona','Kubéwa/Cubeo','Mashco Piro','Matsigenka','Miranha','Gran Chaco (qom, wichís, pilagás e outros povos)','Muina Murui / Murui-Muinanɨ','Nawa','Pacahuara','Tanimuka','Tinigua','Walimanai (Baniwa)','Yaminawá','Yine','kòréβahώ (korebaju/Koreguaje)','Povos indígenas','Território Indígena (cherokees, creeks, choctaws, chickasaws, seminoles e outros)']
_ap={}
def forma_app(y):
    """formas do mapa atual do app em y: nome -> polígono (só os de INDIG)"""
    e=next(e for e in grid.hist()['eras'] if e['y0']<=y<=e['y1']); sy=grid.hist()['snaps'][e['s']]['y']
    if e['y0'] in _ap: return _ap[e['y0']]
    U={i for i,u in enumerate(e['u']) if u[0] in INDIG}; o=collections.defaultdict(list)
    for u,t in grid.le_fil3(f'{grid.ASSETS}/hist/f{sy}.bin'):
        k=e['m'][u] if u<len(e['m']) else -1
        if k in U: o[e['u'][k][0]]+=[Polygon(x) for x in t.tolist()]
    _ap[e['y0']]={n:pol(make_valid(unary_union([p.buffer(2e-4) for p in l if p.is_valid and p.area>0]))) for n,l in o.items()}; return _ap[e['y0']]
ESTADOS=['Colômbia','Estados Unidos da Colômbia','Peru','Bolívia','Brasil','Império do Brasil','Argentina','Equador','Venezuela','Estados Unidos']
for y in ANOS:
    for n_,g_ in forma_app(y).items(): corta(y,'COL PER BOL BRA ARG ECU VEN USA',g_,n_,ESTADOS)
exec(open('africa33.py').read())
