# Correções dos nomes por peça. corta(anos, países, forma ou None, nome novo, nomes de origem, fontes de origem)
AH,IA,IO,IR,RS='Áustria-Hungria','Império Alemão','Império Otomano','Império Russo','Rússia Soviética'
KS='Reino dos Sérvios, Croatas e Eslovenos'
# --- Europa: fronteiras dos impérios (o mapa atual do app segue as províncias de hoje)
EUR='FRA BEL LUX DNK DEU POL CZE AUT HUN SVK SVN HRV BIH ITA ROU UKR SRB MNE LTU RUS'
corta('1900-1917',EUR,None,IA,fonte=['German Reich']); corta('1918',EUR,None,'Alemanha',fonte=['German Reich'])
corta('1900-1917',EUR,None,AH,fonte=['Austria-Hungary']); corta('1900-1918','FRA ITA',None,'Reino da Itália',fonte=['Italy'])
for a,n in dict(FRA='França',BEL='Bélgica',DNK='Dinamarca').items(): corta('1900-1918',a,box(-25,35,30,72),n,fonte=['French Republic','Belgium','Denmark'])
corta('1900-1918','LUX',None,'Luxemburgo'); corta('1914-1917','LUX',None,'Luxemburgo (ocupação alemã)')
corta('1914-1917','BEL',None,'Bélgica',fonte=['Belgium'])
corta('1918','ITA',None,'Trentino e Litoral Austríaco (ocupação italiana)',fonte=['—'])
corta('1918','AUT',None,'Áustria Alemã'); corta('1918','AUT',adm('AUT','Burgenland'),'Hungria'); corta('1918','HUN',None,'Hungria'); corta('1918','CZE SVK',None,'Tchecoslováquia')
corta('1918','CZE',None,'Polônia',fonte=['—'])                                   # Zaolzie: partilha provisória de 5/11/1918
corta('1918','SVN HRV SRB MNE BIH MKD KOS',None,KS,fonte=['—','Principality of Albania'])
IT20=o31('Italy',1920,'SVN','HRV'); corta('1918','SVN HRV',IT20,'Trentino e Litoral Austríaco (ocupação italiana)')
corta('1918','ROU',None,'Romênia'); corta('1918','MDA',None,'Romênia')
corta('1918','UKR',o31('Kingdom of Romania',1925,'UKR'),'Romênia'); corta('1918','UKR',o31('Czechoslovakia',1925,'UKR') if 1 else None,'Hungria')
corta('1918','POL',None,'Polônia',fonte=['—','Poland','General Government of Warsaw'])
# --- Bálcãs. Bulgária e Rumélia Oriental: unidas de fato desde 1885 (o OHM só troca em 1908)
como('1900-1907','BGR',1908); como('1900-1907','SRB',1908)
for y in ANOS:
    b='Principado da Bulgária' if y<1908 else 'Bulgária'; m='Principado de Montenegro' if y<1910 else 'Reino de Montenegro'
    corta(y,'BGR SRB MKD GRC',None,b,fonte=['Tsardom of Bulgaria']) if y>=1908 or 1 else None
    if y<1918: corta(y,'SRB MKD KOS',None,'Sérvia',fonte=['Kingdom of Serbia'])
    if y<1918: corta(y,'MNE KOS',None,m if y<1916 else 'Montenegro (ocupação austro-húngara)',fonte=['Principality of Montenegro','Kingdom of Montenegro'])
    corta(y,'GRC',None,'Grécia',fonte=['Kingdom of Greece'])
    if y<1913: corta(y,'BGR SRB MKD KOS MNE GRC ALB',None,IO,fonte=['Ottoman Empire'])
    if y<1912: corta(y,'ALB',None,IO); corta(y,'GRC',None,'Estado de Creta',fonte=['Cretan State'])
corta('1912','KOS ALB',None,IO); corta('1912','GRC',None,'Grécia',fonte=['Cretan State'])
corta('1915','KOS',None,'Montenegro (ocupação austro-húngara)',['Reino de Montenegro'])   # Peja e Gjakova caíram em dezembro de 1915; Cetinje só em janeiro
corta('1913-1917','KOS',None,'Sérvia',fonte=['Albania','Principality of Albania'])
corta('1912-1918','GRC',None,'Dodecaneso (ocupação italiana)',fonte=['Italian Islands of the Aegean'])
ARTA=faixa((20.975,39.17),(21.0,39.2),(21.03,39.27),(21.1,39.35),(21.3,39.35),(21.3,39.0),(21.05,39.0),(21.02,39.08),(20.975,39.13)); corta('1900-1911','GRC',ARTA,'Grécia',[IO])   # Arta é grega desde 1881, com o rio Arachthos por limite; a linha do OHM passa a leste da cidade
corta('1900-1911','GRC',box(26.5,37.6,27.12,37.87),'Principado de Samos (tributário do Império Otomano)',[IO])
corta('1913-1915','BGR ROU',None,'Romênia',fonte=['Kingdom of Romania']); corta('1916-1917','BGR',None,'Dobruja do Sul (ocupação búlgara)',fonte=['Kingdom of Romania']); corta('1918','BGR',None,'Dobruja do Sul (ocupação búlgara)',fonte=['—'])
corta('1900-1917','ROU',None,'Romênia',fonte=['Kingdom of Romania'])
DEFN=adm('GRC','Kentriki Makedonia','Dytiki Makedonia','Kriti','Voreio Aigaio','Ayion Oros').union(NE['GRC'].intersection(box(24.4,40.55,24.85,40.85)))
corta('1916','GRC',DEFN,'Grécia (Governo de Defesa Nacional)',['Grécia'])
# --- Rússia e países que saíram dela
RUSSIA='RUS UKR BLR KAZ TKM KGZ TJK UZB KAB MDA EST LVA LTU POL FIN GEO ARM AZE TUR'
corta('1900-1916',RUSSIA,None,IR,fonte=['Russian Empire','—','General Government of Warsaw'])
FI17=ohm('Finland',1917,'RUS'); corta('1900-1916','RUS',FI17,'Grão-Ducado da Finlândia'); corta('1900-1916','FIN',None,'Grão-Ducado da Finlândia')
corta('1917',RUSSIA,None,RS,fonte=['Russian Soviet Federative Socialist Republic','—']); corta('1917','RUS',None,'Finlândia',fonte=['Finland'])
corta('1917','POL LTU',None,RS,fonte=['Russian Soviet Federative Socialist Republic','—','Russian Empire'])
corta('1917','UKR',None,'República Popular Ucraniana',[RS]); corta('1917','RUS UKR',box(32,44,37,46.4),'Crimeia (República Popular da Crimeia)',fonte=["Crimean People's Republic"])
corta('1917','RUS UKR',None,'República Popular Ucraniana',fonte=["Crimean People's Republic"]) if 0 else None
corta('1917','MDA',None,'República Democrática Moldava'); corta('1917','UKR',o31('Kingdom of Romania',1925,'UKR').difference(ohm('Austria-Hungary',1917,'UKR').buffer(.01)),'República Democrática Moldava')
corta('1917','GEO ARM AZE TUR',None,'Transcaucásia (Comissariado Transcaucasiano)',[RS,'Transcaucásia (Comissariado Transcaucasiano)'])
corta('1918','RUS KAZ KGZ TJK TKM UZB KAB BLR',None,RS,fonte=['Russian Soviet Federative Socialist Republic','—',"Belarusian People's Republic",'Ukraine','Mountainous Republic of the Northern Caucasus','Estonia','Finland'])
corta('1918','RUS',FI17,'Finlândia'); corta('1918','EST',None,'Estônia'); corta('1918','LVA',None,'Letônia'); corta('1918','LTU',None,'Lituânia',fonte=['—'])
corta('1918','UKR',None,'República Popular Ucraniana',fonte=['Ukraine','Russian Soviet Federative Socialist Republic']); corta('1918','UKR',None,'República Popular da Ucrânia Ocidental',['República Popular da Ucrânia Ocidental','Polônia'])
corta('1918','RUS UKR',box(32.3,44.2,36.7,46.1).difference(box(32.3,46.0,33.4,47)),'Crimeia (Governo Regional)',[RS,'República Popular Ucraniana'])
corta('1918','TUR',None,IO); corta('1918','GEO',None,'Geórgia'); corta('1918','ARM',None,'Armênia'); corta('1918','AZE',None,'Azerbaijão')
corta('1918','GEO',adm('GEO','Ajaria'),'Batum (ocupação britânica)')
AC='UZB TKM TJK KGZ KAZ'; cl=lambda n,y:unary_union([r[3] for r in CL if r[0]==n and r[1]<=y<=r[2]])
PAMO=faixa((70.5,36.4),(70.5,38.6),(71.9,38.75),(72.6,38.4),(72.9,37.7),(73.0,37.2),(73.4,37.6),(74.0,37.5),(74.0,36.4)); PAME=adm('TJK','Gorno-Badakhshan').difference(PAMO).difference(faixa((69.85,38.55),(69.75,39.05),(70.6,39.45),(72.2,39.45),(72.2,38.75),(71.6,38.5),(71.35,37.95),(70.5,37.95),(70.1,37.6),(69.95,38.1)))   # Pamir Oriental (Murghab): administração militar russa direta desde 1895
BUK=cl('Emirate of Bukhara',1918).difference(PAME); KHI=faixa((58.45,43.75),(58.2,43.3),(58.0,42.75),(57.35,42.4),(57.25,41.95),(57.5,41.45),(58.2,41.12),(59.2,40.92),(60.4,40.77),(61.5,40.65),(62.1,40.64),(61.9,41.05),(61.35,41.2),(60.9,41.45),(60.55,41.75),(60.2,42.1),(59.75,42.45),(59.4,42.75),(59.2,43.1),(59.1,43.7))   # margem esquerda do Amu Dária, do Aral ao deserto, com os 62.200 km² que a república herdou em 1920; a forma da Cliopatria tem 385 mil km² e inclui Merv e Asgabate, que eram da Rússia
corta('1900-1918',AC,BUK,'Emirado de Bukhara (protetorado russo)'); corta('1900-1918',AC,KHI,'Canato de Khiva (protetorado russo)')
for y in ANOS:   # sem dono de Bukhara e Khiva fora da forma acima
    corta(y,AC,None,IR if y<1917 else RS,['Emirado de Bukhara (protetorado russo)','Canato de Khiva (protetorado russo)']); corta(y,AC,BUK,'Emirado de Bukhara (protetorado russo)'); corta(y,AC,KHI,'Canato de Khiva (protetorado russo)')
corta('1915','KOS',None,'Reino de Montenegro',['Montenegro (ocupação austro-húngara)','Sérvia (ocupação austro-húngara e búlgara)'])   # Peja só caiu em 8/jan/1916
TUVA=ohm('Uryankhay Republic',1912,'RUS'); corta('1900-1911','RUS',TUVA,'Império Qing'); corta('1912-1913','RUS',TUVA,'República de Uriankhai'); corta('1914-1917','RUS',TUVA,'Uriankhai (protetorado russo)')
SAC=box(141,46,147.5,50); corta('1905-1918','RUS',None,'Império do Japão',fonte=['Empire of Japan'])
corta('1900-1918','NOR',box(9,74,36,81),None); corta('1900-1918','NOR',box(-10,70,-7,72),None)
# --- Império Otomano e vizinhos
corta('1900-1917','TUR IRQ SYR LBN ISR PSX JOR',None,IO,fonte=['Ottoman Empire','—','Kingdom of Hejaz'])
corta('1918','SYR JOR',None,'Síria (governo árabe de Faiçal)'); corta('1918','LBN',None,'Líbano (ocupação francesa)'); corta('1918','ISR PSX',None,'Palestina (ocupação britânica)'); corta('1918','IRQ',None,'Mesopotâmia (ocupação britânica)')
corta('1900-1913','CYP CYN',None,'Chipre (administração britânica)'); corta('1914-1918','CYP CYN',None,'Chipre')
# --- Arábia
ADS=adm('YEM','`Adan','Abyan','Lahij','Shabwah','Hadramawt','Al Mahrah',"Al Dali'")
corta('1900-1917','YEM',None,IO); corta('1918','YEM',None,'Reino Mutawakkilita do Iêmen'); corta('1900-1918','YEM',ADS,'Áden e protetorados (britânicos)'); corta('1900-1918','OMN',None,'Mascate e Omã')
HEJ,ASI=o31('Kingdom of Hejaz',1919,'SAU'),o31('Emirate of Asir',1919,'SAU'); HASA=adm('SAU','Ash Sharqiyah').intersection(faixa((47,29.5),(47.2,25),(48.6,24.1),(50.0,23.5),(51.2,23.9),(51.7,24.7),(51,29.5)))
JS0,TS,JS=cl('Emirate of Jabal Shammar',1900),cl('Third Saudi State',1906),cl('Emirate of Jabal Shammar',1918); QAS=adm('SAU','Al Quassim')
corta('1900-1912','SAU',None,'Tribos árabes'); corta('1900-1901','SAU',JS0,'Emirado de Jabal Shammar')
corta('1902-1903','SAU',JS0,'Emirado de Jabal Shammar'); RIA=zona(pol(JS0.union(TS).intersection(NE['SAU'])),[(24.63,46.72,'r'),(24.15,47.3,'r'),(23.5,46.85,'r'),(22.28,46.73,'r'),(20.5,45.2,'r'),(24.6,46.13,'r'),(25.25,45.25,'r'),(25.9,45.35,'r'),(26.33,43.97,'j'),(26.08,43.99,'j'),(27.52,41.69,'j'),(25.87,43.5,'j'),(24.5,44.4,'j'),(23.8,42.9,'j'),(26.3,44.8,'j'),(27.5,45.0,'j'),(25.4,49.6,'j'),(28.5,46.0,'j'),(22.9,42.0,'j'),(21.9,43.5,'j')],P=.05)['r']   # Riade, Kharj, Hota, Layla, Dawasir, Durma, Shaqra e Majmaa
corta('1902-1903','SAU',RIA,'Emirado de Riad')
corta('1904-1912','SAU',JS,'Emirado de Jabal Shammar'); corta('1904-1912','SAU',TS,'Emirado de Riad'); corta('1900-1912','SAU',HASA,IO)
corta('1913-1918','SAU',None,'Emirado de Négede e Hasa'); corta('1913-1918','SAU',JS,'Emirado de Jabal Shammar')
corta('1900-1915','SAU',HEJ,IO); corta('1916-1918','SAU',HEJ,'Reino de Hejaz'); corta('1900-1918','SAU',ASI,IO)
# --- África do Norte e Saara
corta('1900-1918','LBY',None,'Sudão Anglo-Egípcio',fonte=['Anglo-Egyptian Sudan'])
LBO=['—','French Equatorial Africa','French West Africa','Territory of Chad','Ubangi-Shari-Chad','Italian Tripolitania','Italian Cyrenaica']
TRI=o31('Italian Tripolitania',1932,'LBY'); corta('1900-1911','LBY',None,IO,fonte=LBO); corta('1912-1918','LBY',None,'Cirenaica Italiana',fonte=LBO); corta('1912-1918','LBY',TRI,'Tripolitânia Italiana',['Cirenaica Italiana'])
corta('1900-1918','DZA',None,'Argélia (França)'); corta('1900-1903','DZA',adm('DZA','Tamanghasset').intersection(box(-2,18,12,26.4)),'Tuaregues'); corta('1900-1910','DZA',adm('DZA','Illizi').intersection(box(5,20,13,27)),'Tuaregues')
corta('1900-1913','EGY BRT',None,'Quedivato do Egito'); corta('1914-1918','EGY BRT',None,'Sultanato do Egito')
E26=['Spain','—']
for y in ANOS:
    p='Marrocos' if y<1912 else 'Marrocos (protetorado francês)'
    corta(y,'MAR SAH',None,p,fonte=['French protectorate in Morocco','Alawi Sultanate'])
    corta(y,'MAR SAH',None,'Saara Espanhol' if y>=1904 else 'Tribos saarauis',fonte=['Spain']+(['—'] if y<1904 else [])); corta(y,'MAR SAH',None,p,fonte=['—']) if y>=1904 else None
    corta(y,'MAR SAH',box(-18,20,-8,26.0),'Rio de Oro (Espanha)',['Saara Espanhol','Tribos saarauis']); corta(y,'MAR SAH',box(-14,27.66,-1,36.5),p,['Saara Espanhol','Tribos saarauis'])
    if y>=1912:
        corta(y,'MAR SAH ESP',f23('b-marrocos-espanhol')['g'].buffer(.004),'Marrocos (protetorado espanhol)',['Saara Espanhol',p,'Rio de Oro (Espanha)'])
        corta(y,'MAR SAH',f23('b-cabo-juby')['g'].buffer(.004),'Cabo Juby (Espanha)',['Saara Espanhol',p])
    corta(y,'MAR SAH',f23('b-ifni')['g'],p)
# --- África Ocidental
AOF='África Ocidental Francesa'; corta('1900-1918','SEN GMB MLI GIN CIV BEN BFA NER MRT',None,AOF,fonte=['—','French West Africa','Upper Senegal and Niger','French Upper Volta','Zinder Military Territory','Kingdom of Sine','Sokoto Caliphate','Protectorate of Mauritania'])
corta('1900-1902','MRT',adm('MRT','Trarza','Brakna','Nouakchott'),'Emirados mouros (Trarza, Brakna e Tagant)'); corta('1900-1904','MRT',adm('MRT','Tagant'),'Emirados mouros (Trarza, Brakna e Tagant)')
corta('1900-1908','MRT',adm('MRT','Adrar','Inchiri','Tiris Zemmour'),'Emirado de Adrar'); corta('1900-1903','NER',adm('NER','Agadez'),'Tuaregues')
como('1900','GHA',1901); corta('1900-1918','GHA',None,'Costa do Ouro',fonte=['Gold Coast Colony','Northern Territories','Ashanti Colony']); corta('1900-1901','GHA',None,'Axanti (protetorado britânico)',fonte=['Ashanti Colony'])
corta('1900-1913','GHA TGO',None,'Togolândia',fonte=['Togoland Protectorate']); corta('1914-1918','GHA TGO',None,'Togolândia (ocupação francesa e britânica)',fonte=['Togoland Protectorate','British Togoland','French West Africa'])
NN,NS='Nigéria do Norte (protetorado britânico)','Nigéria do Sul (protetorado britânico)'
corta('1900-1913','NGA',None,NN,fonte=['Northern Nigeria Protectorate','Sokoto Caliphate','—']); corta('1900-1913','NGA',None,NS,fonte=['Southern Nigeria Protectorate','Colony and Protectorate of Southern Nigeria']); corta('1900-1905','NGA',None,'Colônia de Lagos (britânica)',fonte=['Lagos Colony'])
corta('1900-1913','NGA',box(4.5,4,9.6,6.6),NS,[NN])   # retalho sem nome do OHM junto ao rio Cross
corta('1914-1918','NGA',None,'Nigéria',fonte=['Colony and Protectorate of Nigeria','—'])
corta('1900-1901','NGA',adm('NGA','Borno','Yobe'),'Império de Kanem-Bornu',[NN])
corta('1900-1915','NGA CMR TCD',None,'Camarões Alemão',fonte=['German Cameroon']); corta('1916-1918','NGA CMR',None,'Camarões (ocupação francesa e britânica)',fonte=['British Cameroons','French Cameroon'])
# --- África Equatorial: Neukamerun entregue à Alemanha em outubro de 1912
AEQ='GAB COG CAF TCD'; ALLF=['French Congo','—','Territory of Chad','Colony of Middle Congo','Ubangi-Shari','Ubangi-Shari-Chad','French Gabon','French Equatorial Africa','French West Africa','Sultanate of Dar al Kuti']
corta('1900-1909',AEQ,None,'Congo Francês',fonte=ALLF); corta('1910-1918',AEQ,None,'África Equatorial Francesa',fonte=ALLF)
corta('1911','GAB COG CAF',None,'África Equatorial Francesa',fonte=['German Cameroon']); corta('1912-1915',AEQ,None,'Camarões Alemão',fonte=['German Cameroon'])
corta('1900-1910','CAF',ohm('Sultanate of Dar al Kuti',1905,'CAF'),'Dar al-Kuti (protetorado francês)')
corta('1900-1908','TCD',cl('Wadai Empire',1905),'Sultanato de Wadai',['Congo Francês']); corta('1900-1901','TCD',adm('TCD','Chari-Baguirmi'),'Sultanato de Bagirmi (protetorado francês)',['Congo Francês'])
corta('1900-1912','TCD',adm('TCD','Borkou','Ennedi','Tibesti'),'Toubou e Senússia (Borku, Ennedi e Tibesti)')
corta('1900-1907','COD SDS UGA',None,'Estado Livre do Congo',fonte=['Congo Free State']); corta('1908-1918','COD SDS UGA',None,'Congo Belga',fonte=['Belgian Congo'])
corta('1900-1907','COD',None,'Estado Livre do Congo'); corta('1908-1918','COD',None,'Congo Belga')
# --- África Oriental
corta('1900-1918','SDN SDS',None,'Sudão Anglo-Egípcio',fonte=['Anglo-Egyptian Sudan']); corta('1910-1918','SDS UGA',None,'Sudão Anglo-Egípcio',fonte=['Anglo-Egyptian Sudan'])
corta('1900-1915','SDN',adm('SDN','Central Darfur','Eastern Darfur','North Darfur','Southern Darfur','Western Darfur'),'Sultanato de Darfur')
corta('1900-1918','KEN UGA',None,'Uganda',fonte=['Protectorate of Uganda']); corta('1900-1918','KEN SOM',None,'África Oriental Britânica',fonte=['British East Africa','Protectorate of Wituland','—']) 
corta('1900-1918','SOM',None,'Somália Italiana',fonte=['—','Italian Somaliland','British Somaliland','Sultanate of Hobyo','Majeerteen Sultanate']); corta('1900-1918','SOL',None,'Somalilândia Britânica')
corta('1900-1918','SOM',ohm('Sultanate of Hobyo',1910,'SOM'),'Sultanato de Hobyo (protetorado italiano)'); corta('1900-1918','SOM',ohm('Majeerteen Sultanate',1910,'SOM'),'Sultanato dos Majeerteen (protetorado italiano)')
corta('1900-1918','SOM',box(47.5,7.6,50.2,11.6),'Sultanato dos Majeerteen (protetorado italiano)',['Somália Italiana'])   # fresta entre as linhas das fontes
corta('1900-1918','SOM',ohm('British East Africa',1910,'SOM'),'África Oriental Britânica'); corta('1900-1918','ETH',None,'Abissínia')
corta('1900-1915','MOZ TZA RWA BDI',None,'África Oriental Alemã',fonte=['German East Africa']); corta('1916-1918','MOZ',None,'Moçambique'); corta('1916','TZA',None,'África Oriental Alemã',fonte=['German East Africa'])
corta('1917-1918','TZA',None,'África Oriental Alemã (ocupação britânica)',fonte=['German East Africa'])
# --- África Austral
corta('1900-1910','ZMB',None,'Rodésia do Noroeste (protetorado britânico)'); corta('1900-1910','ZMB',None,'Rodésia do Nordeste (protetorado britânico)',fonte=['North Eastern Rhodesia'])
corta('1911-1918','ZMB',None,'Rodésia do Norte'); corta('1900-1918','ZWE',None,'Rodésia do Sul')
corta('1900-1918','AGO',None,'Angola'); corta('1900-1904','AGO',ohm('Barotziland – North-Western Rhodesia',1906,'AGO'),'Barotseland ocidental (disputado por Portugal e Reino Unido)')
corta('1900-1914','NAM',None,'Sudoeste Africano Alemão',fonte=['German South-West Africa','Barotziland']); corta('1915-1918','NAM',None,'Sudoeste Africano (ocupação sul-africana)',fonte=['German South-West Africa']); corta('1900-1909','NAM',None,'Colônia do Cabo',fonte=['Cape Colony']); corta('1910-1918','NAM',None,'União Sul-Africana',fonte=['Union of South Africa'])
corta('1900-1918','BWA',None,'Bechuanalândia'); corta('1900-1906','MWI',None,'África Central Britânica'); corta('1907-1918','MWI',None,'Niassalândia'); corta('1900-1918','LSO',None,'Basutolândia')
# --- China
XZ,XJ=adm('CHN','Xizang'),adm('CHN','Xinjiang'); QI,RC='Império Qing','República da China'
KWA=ohm('Empire of Japan',1910,'CHN'); MAN=adm('CHN','Heilongjiang','Jilin','Liaoning').union(adm('CHN','Inner Mongol').intersection(faixa((115.3,47.6),(119,47.0),(121.5,47.0),(126.5,48.5),(126.5,54),(115.3,54)))).difference(KWA)
corta('1900-1911','CHN MNG',None,QI); corta('1912-1918','CHN',None,RC); corta('1911-1918','MNG',None,'Mongólia (Canato de Bogd)')
corta('1900-1905','CHN',MAN,'Manchúria (ocupação russa)')
CHAM=XZ.intersection(faixa((96.7,27.5),(96.6,29.2),(96.3,30.6),(95.9,31.6),(95.6,32.9),(100,33),(100,27.5)))
corta('1912-1918','CHN',XZ,'Tibete'); corta('1912-1917','CHN',CHAM,RC); corta('1912-1918','CHN',XJ,'Xinjiang')
corta('1900-1904','CHN',KWA,'Port Arthur e Dalian (arrendados à Rússia)'); corta('1905-1918','CHN',KWA,'Kwantung (arrendado ao Japão)')
KIA=o31('Japanese occupation of Kiaochow',1920,'CHN'); corta('1900-1913','CHN',KIA,'Baía de Jiaozhou (arrendada à Alemanha)'); corta('1914-1918','CHN',KIA,'Baía de Jiaozhou (ocupação japonesa)')
corta('1900-1918','CHN',o31('British Weihaiwei',1925,'CHN'),'Weihaiwei (arrendada ao Reino Unido)'); corta('1900-1918','CHN',o31('Kwangchowan',1930,'CHN'),'Guangzhouwan (arrendada à França)')
HB=adm('CHN','Hebei','Beijing','Tianjin')
corta('1901','CHN',adm('CHN','Tianjin').intersection(Point(117.35,39.08).buffer(.42)),'Tianjin (governo provisório das potências)')
REV=adm('CHN','Hunan','Shaanxi','Yunnan','Guizhou','Jiangxi','Zhejiang','Shanghai','Anhui','Guangxi','Guangdong','Hainan','Fujian','Sichuan','Chongqing','Hubei').union(adm('CHN','Jiangsu').intersection(box(116,30,123,33.6)))
corta('1911','CHN',REV,'China (províncias revolucionárias)',[QI]); corta('1915','CHN',adm('CHN','Yunnan'),'Yunnan (Exército de Proteção Nacional)')
corta('1917-1918','CHN',adm('CHN','Guangdong','Guangxi','Yunnan','Guizhou','Hainan'),'China (governo militar de Cantão)',[RC])
corta('1900-1918','IND PAK KAS BGD MMR',None,'Índia Britânica',fonte=['Tibet','British Raj','—','Qing']); corta('1900-1918','PAK KAS',None,'Índia Britânica'); corta('1900-1918','BTN',None,'Butão'); corta('1900-1918','IND',None,'Goa (Índia Portuguesa)',fonte=['Portuguese India'])
# --- Sudeste da Ásia e Pacífico
SI,MAL='Sião','Kedah, Perlis, Kelantan e Terengganu (tributários do Sião)'
MY=dict([('Colony of the Straits Settlement','Colônia dos Estreitos (britânica)'),('Federated Malay States','Estados Malaios Federados (protetorado britânico)'),('Johore Protectorate','Johor (protetorado britânico)'),('Kedah Protectorate','Kedah (protetorado britânico)'),('Kelantan Protectorate','Kelantan (protetorado britânico)'),('Perlis Protectorate','Perlis (protetorado britânico)'),('Trengganu Protectorate','Terengganu (protetorado britânico)'),('British Protectorate of Sarawak','Sarawak (protetorado britânico)'),('North Borneo','Bornéu do Norte (protetorado britânico)'),('British Protectorate of Brunei','Brunei'),('—',MAL)])
for y in ANOS:
    for o,n in MY.items():
        if any(x[2]==o for a in('MYS','SGP','BRN') for x in D[y][a]): corta(y,'MYS SGP BRN',None,n,fonte=[o])
corta('1909-1918','MYS',None,'Kedah (protetorado britânico)',[MAL]) if any(x[0]==MAL for x in D[1912]['MYS']) else None
corta('1900-1918','THA',None,SI,fonte=['Siam']); corta('1900-1918','IDN',None,'Índias Orientais Holandesas'); corta('1900-1918','TLS',None,'Timor Português')
TONQ=adm('VNM','Bắc Giang','Bắc Ninh','Cao Bằng','Ha Noi','Hà Giang','Hà Nam','Hòa Bình','Hải Dương','Hải Phòng','Lai Chau','Lào Cai','Lạng Sơn','Nam Định','Ninh Bình','Phú Thọ','Quảng Ninh','Son La','Thái Bình','Thái Nguyên','Tuyên Quang','Vĩnh Phúc','Yên Bái','Điện Biên','Đông Bắc','Đồng Bằng Sông Hồng')
COCH=adm('VNM','An Giang','Bà Rịa - Vũng Tàu','Bình Dương','Bình Phước','Bạc Liêu','Bến Tre','Can Tho','Cà Mau','Hau Giang','Hồ Chí Minh city','Kiên Giang','Long An','Sóc Trăng','Tiền Giang','Trà Vinh','Tây Ninh','Vĩnh Long','Ðong Tháp','Đông Nam Bộ')
VN_=[['Aname',NE['VNM'].difference(unary_union([TONQ,COCH])),'—'],['Tonquim',NE['VNM'].intersection(TONQ),'—'],['Cochinchina',NE['VNM'].intersection(COCH).difference(TONQ),'—']]
for y in ANOS: D[y]['VNM']=[list(x) for x in VN_]
corta('1900-1918','KHM',None,'Camboja',fonte=['—','Indochinese Union']); corta('1900-1918','LAO',None,'Laos',fonte=['—','Indochinese Union']); corta('1900-1906','KHM LAO',None,SI,fonte=['Siam'])
corta('1900-1903','LAO',adm('LAO','Champasak').intersection(faixa((105.0,15.6),(105.5,15.32),(105.81,15.11),(105.94,14.9),(105.93,14.6),(105.85,14.3),(105.87,13.8),(105.0,13.8))),SI)   # margem direita do Mekong, cedida em fevereiro de 1904
corta('1904-1906','THA',box(97,10,106,13.6),'Camboja',fonte=['—']); corta('1904-1906','THA',box(97,13.6,106,21),'Laos',fonte=['—'])
corta('1900-1905','IDN',cl('Balinese Kingdom',1900).intersection(NE['IDN']),'Reinos de Bali (independentes)'); 
NG=o31('Australian occupation of German New Guinea',1919,'PNG'); corta('1900-1905','PNG',None,'Nova Guiné Britânica'); corta('1906-1918','PNG',None,'Papua (Austrália)'); corta('1900-1913','PNG',NG,'Nova Guiné Alemã'); corta('1914-1918','PNG',NG,'Nova Guiné Alemã (ocupação australiana)')
# --- América
for y in ANOS:
    for n,b in {'Martini':box(-61.3,14.3,-60.7,15),'Guadalupe':box(-61.9,15.7,-60.9,16.6),'Reunião':box(55,-21.5,56,-20.8),'Guiana Francesa':box(-55,2,-51,6)}.items(): corta(y,'FRA',b,next(x for x in ERAS[y] if x.startswith(n)))
corta('1900-1918','CHL',box(-110,-28,-109,-27),'Rapa Nui (Chile)'); corta('1913-1918','BHS',None,'Bahamas (britânicas)'); corta('1913-1918','JAM',None,'Jamaica'); corta('1913-1918','TTO',None,'Trinidad')
corta('1900-1918','ARG',None,'Argentina'); corta('1900-1918','CHL',box(-80,-57,-65,-17),'Chile')
for a,n in dict(PER='Peru',ECU='Equador',COL='Colômbia',BRA='Brasil',VEN='Venezuela',BOL='Bolívia',PRY='Paraguai',NIC='Nicarágua',MEX='México').items(): corta('1900-1918',a,None,n)
corta('1900-1902','PAN',None,'Colômbia'); corta('1903-1918','PAN',None,'Panamá'); CANAL=f31('Zona do Canal do Panamá (EUA)'); corta('1904-1918','PAN',CANAL,'Zona do Canal do Panamá (EUA)')
corta('1900-1903','CHL',adm('CHL','Antofagasta').intersection(box(-71,-24,-66,-21)),'Litoral boliviano (administração chilena)')
corta('1900-1918','PER',o31('Chile',1925,'PER'),'Tacna e Arica (administração chilena)'); corta('1900-1918','CHL',adm('CHL','Arica y Parinacota'),'Tacna e Arica (administração chilena)')
ACRE=ohm('Bolivia',1902,'BRA'); corta('1900-1901','BRA',ACRE,'Acre, disputado (controlado pela Bolívia)'); corta('1902','BRA',ACRE,'Acre (revolta acreana)')
corta('1904-1908','PER',ohm('Brazil',1906,'PER'),'Alto Purus e Alto Juruá (disputados por Brasil e Peru)')
LET=NE['COL'].intersection(faixa((-70.95,-2.62),(-70.3,-2.55),(-69.74,-2.95),(-69.35,-3.05),(-69.35,-4.4),(-70.95,-4.4))); corta('1900-1918','COL',LET,'Peru')
corta('1900','MEX',ohm('Chan Santa Cruz',1900,'MEX'),'Chan Santa Cruz (maias cruzob)')
como('1900-1906','CAN',1907,{'Domínio da Terra Nova':'Terra Nova'})

# Povos indígenas que o mapa do app já mostra fora do domínio dos Estados (tools/hist-sa*.mjs): ficam como estão
import grid
INDIG=['Barasano/Panenoá','Eduria (Taiwano)','Esse ejja','Harakbut','Juhup-Yuju/Yuhupdëh','Karapana/Muteamasa','Karijona','Kubéwa/Cubeo','Mashco Piro','Matsigenka','Miranha','Gran Chaco (qom, wichís, pilagás e outros povos)','Muina Murui / Murui-Muinanɨ','Muteamasa (Karapanã)','Nawa','Pacahuara','Tanimuka','Tinigua','Walimanai (Baniwa)','Yaminawá','Yine','kòréβahώ (korebaju/Koreguaje)','Povos indígenas']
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
for y in ANOS:
    for n_,g_ in forma_app(y).items(): corta(y,'COL PER BOL BRA ARG ECU VEN',g_,n_,['Colômbia','Peru','Bolívia','Brasil','Argentina','Equador','Venezuela'])
# Distrito de Vryheid: do Transvaal até janeiro de 1903 (o OHM já o põe em Natal desde 1897)
VRY=faixa((30.4,-27.3),(30.45,-27.9),(30.65,-28.1),(31.1,-28.15),(31.5,-27.85),(31.6,-27.3))
for y in(1900,1901,1902): corta(y,'ZAF',VRY,next(n for n,g,_ in D[y]['ZAF'] if g.contains(Point(28.19,-25.75))),['Colônia de Natal'])
