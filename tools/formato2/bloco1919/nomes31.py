# Correções dos nomes por peça. corta(anos, países, forma ou None, nome novo, nomes de origem, fontes de origem)
RED='Reino Mutawakkilita do Iêmen'
# --- Europa
corta('1919-1920','AUT',adm('AUT','Burgenland'),'Hungria')                      # entregue à Áustria em novembro-dezembro de 1921
corta('1919-1939','KOS',None,'Reino dos Sérvios, Croatas e Eslovenos',['Albânia','Albânia (ocupação italiana)'])
for y in range(1929,1941): corta(y,'KOS',None,'Iugoslávia',['Albânia'])
corta('1919','ITA',ohm('Italy',1920,'ITA').difference(ohm('Italy',1919,'ITA').buffer(.002)),'Trentino e Litoral Austríaco (ocupação italiana)')
corta('1919','SVN HRV',ohm('Italy',1920,'SVN','HRV'),'Trentino e Litoral Austríaco (ocupação italiana)')
corta('1919','BEL',None,'Bélgica')                                              # Eupen e Malmedy: a troca vale desde janeiro de 1920, já sob ocupação belga
TR=adm('GRC','Anatoliki Makedonia kai Thraki').intersection(faixa((24.72,41.7),(24.62,41.35),(24.78,40.75),(26.8,40.4),(27,42)))
corta('1919','GRC',TR,'Trácia Ocidental (administração aliada)')
corta('1943','ITA',None,'Itália (administração militar aliada)',fonte=['Allied Military Government of Occupied Territories'])
REIS=adm('ITA','Bari','Barletta-Andria Trani','Brindisi','Lecce','Taranto','Cagliari','Carbonia-Iglesias','Medio Campidano','Nuoro','Ogliastra','Olbia-Tempio','Oristrano','Sassari')   # só estas ficaram com o governo do rei até fevereiro de 1944 (Wikipedia: Kingdom of the South)
corta('1943','ITA',NE['ITA'].buffer(.01).difference(REIS),'Itália (administração militar aliada)',['Reino da Itália'])
AD=box(12.0,44.3,16,47.3); ADX=box(12.95,44.3,16,45.75).union(faixa((12.3,45.55),(12.75,45.55),(12.6,46.05),(12.45,46.45),(12.75,46.66),(16,46.9),(16,45.4),(12.3,45.4)))
for y in(1943,1944):
    corta(y,'ITA SVN HRV',None,'Zona de Operações dos Pré-Alpes (administração alemã)',fonte=['German occupation of Italy'])
    corta(y,'ITA SVN HRV',ADX,'Zona de Operações do Litoral Adriático (administração alemã)',fonte=['German occupation of Italy'])
corta('1941-1942','SVN',None,'Eslovênia (ocupação alemã)',fonte=['German Reich'])
corta('1941-1942','SVN',box(14.15,45.4,15.8,46.2).difference(ohm('Italy',1940,'SVN').buffer(.01)),'Província de Liubliana (anexada pela Itália)',fonte=['Italy'])
como('1943','SVN MNE',1942,{'Montenegro (ocupação italiana)':'Montenegro (ocupação alemã)','Eslovênia (ocupação alemã)':'Eslovênia (ocupada pela Alemanha)','Província de Liubliana (anexada pela Itália)':'Zona de Operações do Litoral Adriático (administração alemã)','Reino da Itália':'Zona de Operações do Litoral Adriático (administração alemã)','Albânia (ocupada pela Itália)':'Albânia (ocupada pela Alemanha)'})
corta('1941-1942','SVN',None,'Eslovênia (ocupada pela Alemanha)',['Eslovênia (ocupação alemã)'])
como('1944','SVN',1943,{'Hungria':'Hungria'})
corta('1943','MNE',None,'Montenegro (ocupação alemã)',['Reino da Itália'])
corta('1941-1943','KOS',None,'Macedônia (ocupação búlgara)',fonte=['Tsardom of Bulgaria'])
corta('1941-1943','SRB',None,'Pirot e Vranje (ocupação búlgara)',fonte=['Tsardom of Bulgaria'])
corta('1941-1943','GRC',None,'Trácia Ocidental (ocupação búlgara)',fonte=['Tsardom of Bulgaria'])
for y in(1941,1942,1943): corta(y,'KOS',None,'Sérvia (ocupação alemã)',fonte=['Territory of the Military Commander in Serbia'])
corta('1944','ROU SVK UKR SRB',None,'Hungria',fonte=['Kingdom of Hungary'])
NT=ohm('Kingdom of Hungary',1943,'ROU'); corta('1944','ROU',NT,'Transilvânia do Norte (administração soviética)')
corta('1944','UKR',ohm('Kingdom of Hungary',1943,'UKR'),'Transcarpátia (ocupação soviética)')
SSK=ohm('Kingdom of Hungary',1943,'SVK')
corta('1940-1942','FRA',None,'França (ocupação italiana)',fonte=['Italy'])
corta('1940-1943','FRA',None,'Nord e Pas-de-Calais (administração militar alemã de Bruxelas)',fonte=['Military Administration in Belgium and Northern France'])
corta('1944','FRA',box(-6,41,10,52),'França (Governo Provisório)'); corta('1944','BEL',None,'Bélgica'); corta('1944','LUX',None,'Luxemburgo')
corta('1940-1943','BEL',None,'Alemanha',fonte=['German Reich'])
corta('1943','FRA',None,'França de Vichy (ocupada pela Alemanha)',['França de Vichy (ocupada pela Alemanha e Itália)'])   # a Itália saiu em setembro de 1943
# Fiume passou à Itália em 1924; Zara e Lagosta foram italianas de 1920 a 1943 (Tratado de Rapallo)
FIU=NE['HRV'].intersection(faixa((14.40,45.31),(14.405,45.40),(14.47,45.40),(14.475,45.31))); corta('1924-1942','HRV',FIU,'Reino da Itália'); corta('1943-1944','HRV',FIU,'Zona de Operações do Litoral Adriático (administração alemã)')
ZARA=NE['HRV'].intersection(faixa((15.12,44.13),(15.17,44.20),(15.23,44.20),(15.30,44.14),(15.30,44.07),(15.24,44.05),(15.19,44.09)))
corta('1920-1942','HRV',ZARA.union(NE['HRV'].intersection(box(16.6,42.7,17.1,42.85))),'Reino da Itália'); corta('1943','HRV',ZARA,'República Social Italiana (Estado fantoche da Alemanha)')
# Tchecoslováquia: Sudetos na Alemanha de 1938 a 1944; Polônia de 1939: terras já alemãs, anexadas e Governo Geral
SUD=ohm('German Reich',1938,'CZE'); corta('1939-1944','CZE',SUD,'Alemanha',fonte=['German Reich'])
AL38=ohm('German Reich',1938,'POL'); DZ=ohm('Free City of Danzig',1938,'POL')
corta('1939-1944','POL',AL38,'Alemanha',fonte=['German Reich','Slovak Republic']); corta('1939-1944','POL',DZ,'Alemanha',fonte=['German Reich'])
corta('1939-1940','POL',None,'União Soviética',fonte=['Soviet Union']); corta('1939-1944','POL',None,'Governo Geral (ocupação alemã)',['Polônia (ocupada pela Alemanha)','Polônia (Governo Provisório)'])
corta('1941-1944','LTU',box(23.4,53.8,25.2,54.5),'União Soviética',['Alemanha'])
corta('1936-1938','ESP',None,'Espanha nacionalista (guerra civil)')
corta('1919','LTU',ohm('Poland',1925,'LTU'),'Rússia Soviética')
corta('1941-1943','UKR',None,'Governo Geral (ocupação alemã)',fonte=['German Reich']); corta('1939-1940','UKR',None,'União Soviética',fonte=['German Reich'])
corta('1941-1943','BLR',None,'Distrito de Białystok (ocupação alemã)',fonte=['German Reich'])
corta('1944','UKR BLR',None,'União Soviética',fonte=['German Reich'])
corta('1941-1943','UKR',None,'União Soviética',fonte=['Soviet Union']); corta('1941-1943','BLR EST LVA LTU RUS MDA KAB',None,'União Soviética',fonte=['Soviet Union'])
corta('1944','LVA EST LTU',None,'União Soviética',fonte=['Soviet Union'])
corta('1939-1944','LTU',None,'Alemanha',fonte=['German Reich'])
# Polônia de 1919-1921: a leste, a linha do armistício de outubro de 1920 (a mesma de Riga); Alta Silésia sob a comissão aliada até junho de 1922
PL22U=ohm('Poland',1922,'UKR'); PL22B=ohm('Poland',1922,'BLR')
corta('1920-1921','UKR',PL22U,'Polônia'); corta('1920-1921','BLR',PL22B,'Polônia')
SIL=adm('POL','Opole','Silesian').intersection(ohm('German Reich',1919,'POL')).difference(faixa((17.0,50.0),(17.0,51.2),(17.45,51.2),(17.6,50.75),(17.5,50.5),(17.62,50.3),(17.6,50.0)))
corta('1920-1921','POL',SIL,'Alta Silésia (comissão aliada do plebiscito)')
corta('1920-1922','LTU',None,'Território de Memel (Liga das Nações)',fonte=['Klaipėda Region'])
LCENT=None
corta('1919','RUS',box(27.5,67.6,33.5,70.3),'Rússia Soviética',fonte=['Finland'])           # Petsamo só depois do Tratado de Tartu
# --- Rússia
RUSSIA='RUS UKR BLR KAZ TKM KGZ TJK UZB KAB MDA'
corta('1919',RUSSIA,None,'Rússia Soviética',fonte=['Russian Soviet Federative Socialist Republic','Ukrainian SSR'])
corta('1919','UKR BLR',None,'Rússia Soviética',fonte=['—'])
corta('1920-1921','UZB',None,'Rússia Soviética'); corta('1920-1921','RUS KAZ TKM KGZ TJK KAB',None,'Rússia Soviética',fonte=['Russian Soviet Federative Socialist Republic'])
corta('1922-1923','UZB',None,'União Soviética')
cl=lambda n,y:unary_union([r[3] for r in CL if r[0]==n and r[1]<=y<=r[2]])
AC='UZB TKM TJK KGZ KAZ'
BUK=cl('Emirate of Bukhara',1919); assert not BUK.is_empty
KHI=faixa((58.45,43.75),(58.2,43.3),(58.0,42.75),(57.35,42.4),(57.25,41.95),(57.5,41.45),(58.2,41.12),(59.2,40.92),(60.4,40.77),(61.5,40.65),(62.1,40.64),(61.9,41.05),(61.35,41.2),(60.9,41.45),(60.55,41.75),(60.2,42.1),(59.75,42.45),(59.4,42.75),(59.2,43.1),(59.1,43.7))   # margem esquerda do Amu Dária, do Aral ao deserto, com os 62.200 km² que a república herdou em 1920; a forma da Cliopatria tem 385 mil km² e inclui Merv e Asgabate, que eram da Rússia
corta('1919',AC,None,'Rússia Soviética',['Canato de Khiva (protetorado russo)']); corta('1922-1923',AC,None,'União Soviética',['República Popular Soviética de Corásmia'])
corta('1919',AC,BUK,'Emirado de Bukhara (protetorado russo)'); corta('1919',AC,KHI,'Canato de Khiva (protetorado russo)')
corta('1920-1923',AC,BUK,'República Popular Soviética de Bukhara'); corta('1920-1923',AC,KHI,'República Popular Soviética de Corásmia')
corta('1920-1921','UKR',None,'Ucrânia soviética',fonte=['Ukrainian SSR','Russian Soviet Federative Socialist Republic'])
FER=adm('RUS','Amur',"Primor'ye",'Yevrey','Chita').union(adm('RUS','Buryat').intersection(faixa((106.2,49),(106.2,51.4),(105.9,52.2),(108.6,53.6),(110,55.8),(118,58),(118,49)))).union(adm('RUS','Khabarovsk').intersection(box(130,46,142,55)))
corta('1920-1921','RUS',FER,'República do Extremo Oriente')
corta('1920-1924','RUS',box(141,50,145.5,54.7),'Sacalina do Norte (ocupação japonesa)'); corta('1919','RUS',box(141,50,145.5,54.7),'Rússia Soviética')
corta('1925-1944','RUS',box(141,50,145.5,54.7),'União Soviética'); corta('1945','RUS',None,'União Soviética',fonte=['Empire of Japan'])
# --- Turquia e Levante
TT='Império Otomano','Turquia (governo de Ancara)','Turquia'
KARS=ohm('Armenia',1919,'TUR'); GEOT=ohm('Georgia',1919,'TUR'); HAT=ohm('State of Syria',1925,'TUR')
for y in ANOS: corta(y,'TUR',None,TT[0] if y==1919 else TT[1] if y<1923 else TT[2])
corta('1919','TUR',KARS,'Armênia'); corta('1919-1920','TUR',GEOT,'Geórgia')
corta('1920-1937','TUR',HAT,'Síria (mandato francês)'); corta('1938','TUR',ohm('Hatay State',1938),'Estado de Hatay')
ALA=ohm('Alawite State',1925,'SYR'); DRU=ohm('Jabal al-Druze',1927,'SYR')
corta('1920-1921','SYR ISR',None,'Estado de Alepo (mandato francês)',fonte=['State of Aleppo']); corta('1920-1921','SYR ISR',None,'Estado de Damasco (mandato francês)',fonte=['State of Damascus'])
corta('1920-1921','TUR',None,'Estado de Alepo (mandato francês)',['Síria (mandato francês)'])
corta('1922-1943','SYR ISR',None,'Síria (mandato francês)',fonte=['Syrian Federation','State of Syria','Syrian Republic','Souaida','Alawite State','Jabal al-Druze']); corta('1944-1945','SYR ISR',None,'Síria',fonte=['Syrian Republic'])
corta('1920-1935','SYR',ALA,'Estado dos Alauítas (mandato francês)'); corta('1921-1935','SYR',DRU,'Estado do Jabal al-Druze (mandato francês)')
# --- Arábia
ADS=adm('YEM','`Adan','Abyan','Lahij','Shabwah','Hadramawt','Al Mahrah',"Al Dali'"); RC='Kingdom of Hejaz'; SA={**{y:'Emirado de Négede e Hasa' for y in(1919,1920)},**{y:'Sultanato de Négede' for y in range(1921,1926)},**{y:'Reino de Hejaz e Négede' for y in range(1926,1932)},**{y:'Arábia Saudita' for y in range(1932,1946)}}
HEJ,ASI=ohm('Kingdom of Hejaz',1919,'SAU'),ohm('Emirate of Asir',1919,'SAU')
for y in ANOS:
    corta(y,'SAU',None,SA[y]); corta(y,'YEM',None,RED,fonte=['—','Kingdom of Yemen','Sultanate of Nejd','Kingdom of Hejaz and Nejd','Emirate of Asir','Saudi Arabia'])
    corta(y,'YEM',None,RED); corta(y,'YEM',ADS,'Áden e protetorados (britânicos)'); corta(y,'OMN',None,'Mascate e Omã')
corta('1919-1924','SAU',HEJ,'Reino de Hejaz'); corta('1919-1920','SAU',ASI,'Emirado Idríssida de Asir')
JS=cl('Jabal Shammar',1919) if any(r[0]=='Jabal Shammar' for r in CL) else cl('Emirate of Jabal Shammar',1919); assert not JS.is_empty
corta('1919-1920','SAU',JS,'Emirado de Jabal Shammar',['Emirado de Négede e Hasa'])
J25,S25=f23('b-jordania-1925')['g'],f23('b-saudita-1925')['g']
for y in ANOS:
    if y>1919: corta(y,'JOR',None,'Transjordânia' if y==1945 else 'Transjordânia (mandato britânico)')
corta('1926-1945','JOR',S25,'Reino de Hejaz e Négede')
for y in range(1925,1946): corta(y,'JOR',S25,SA[y]); corta(y,'SAU',J25,'Transjordânia' if y==1945 else 'Transjordânia (mandato britânico)')
# --- África
corta('1919-1933','LBY',ohm('Anglo-Egyptian Sudan',1933,'LBY'),'Sudão Anglo-Egípcio')
corta('1919-1932','LBY',None,'Líbia Italiana',fonte=['French Equatorial Africa','French West Africa'])
TRI,CIR=ohm('Italian Tripolitania',1932,'LBY'),ohm('Italian Cyrenaica',1932,'LBY').union(ohm('Anglo-Egyptian Sudan',1933,'LBY')); FEZ=ohm('Fezzan-Ghadames Military Territory',1944,'LBY')
corta('1919-1933','LBY',TRI,'Tripolitânia Italiana',['Líbia Italiana']); corta('1919-1933','LBY',CIR,'Cirenaica Italiana',['Líbia Italiana'])
corta('1934-1942','LBY',None,'Líbia Italiana')
corta('1943-1945','LBY',None,'Tripolitânia (administração britânica)'); corta('1943-1945','LBY',CIR,'Cirenaica (administração britânica)'); corta('1943-1945','LBY',FEZ,'Fezzan-Ghadames (administração francesa)')
corta('1919-1945','DZA',None,'Argélia (França)'); corta('1919-1945','NER',None,'África Ocidental Francesa',['África Equatorial Francesa'])
corta('1944-1945','NER BFA',None,'Níger (França)',[ 'Ubangui-Chari (França)','Chade (França)'])
corta('1919-1944','COG GAB TCD CAF',None,'África Equatorial Francesa'); corta('1919-1945','ETH',None,'Etiópia',['Somália Italiana','Eritreia','Sudão Anglo-Egípcio','Eritreia (Itália)','Eritreia (adm. britânica)','Somalilândia Britânica'])
for y in ANOS:
    n='Abissínia' if y==1919 else 'Etiópia' if y<1936 else 'Etiópia (ocupada pela Itália)' if y<1941 else 'Império da Etiópia'; corta(y,'ETH',None,n)
    corta(y,'GHA',None,'Costa do Ouro'); corta(y,'EGY BRT',None,'Sultanato do Egito' if y<1922 else 'Reino do Egito')
BT=ohm('British Togoland',1920,'GHA'); corta('1919','GHA',BT,'Togolândia (ocupação francesa e britânica)'); corta('1920-1945','GHA',BT,'Togo Britânico')
corta('1919','NGA',None,'Camarões (ocupação francesa e britânica)',fonte=['British Cameroons'])
JUB=ohm('British Kenya',1923,'SOM')
corta('1919','SOM KEN',None,'África Oriental Britânica',fonte=['British East Africa','Protectorate of Wituland','Protectorate of Kenya'])
RUD=ohm('Protectorate of Uganda',1925,'KEN'); corta('1919-1925','KEN',RUD,'Uganda'); corta('1920-1945','KEN',None,'Quênia',fonte=['Protectorate of Kenya','Protectorate of Wituland','British Kenya'])
HOB,MAJ=ohm('Sultanate of Hobyo',1919,'SOM'),ohm('Majeerteen Sultanate',1919,'SOM')
corta('1919-1940','SOM',None,'Somália Italiana',fonte=['Sultanate of Hobyo','Majeerteen Sultanate','British Somaliland','Italian Somaliland','Italian East Africa'])
corta('1920-1924','SOM',JUB,'Quênia'); corta('1919-1924','SOM',HOB,'Sultanato de Hobyo (protetorado italiano)'); corta('1919-1926','SOM',MAJ,'Sultanato dos Majeerteen (protetorado italiano)')
RIF=ohm('Republic of the Rif',1921,'MAR'); corta('1919-1945','MAR',None,'Marrocos (protetorado francês)',fonte=['Republic of the Rif'])
corta('1919','ZMB',None,'Rodésia do Norte'); corta('1919','ZWE',None,'Rodésia do Sul')   # nunca foram uma colônia só: a mesma companhia com duas administrações
corta('1919','MOZ',None,'Moçambique'); corta('1919-1945','AGO',None,'Angola',['Congo Belga'])
corta('1945','TZA',adm('TZA','Zanzibar South and Central','Zanzibar West') if 'Zanzibar West' in ADM['TZA'] else box(39.1,-6.6,39.7,-5.6),'Zanzibar (protetorado britânico)')
# Marrocos e Saara: as mesmas formas do bloco 1946-1974; o Saara ao sul e ao norte do paralelo 26
for y in ANOS:
    corta(y,'MAR SAH',None,'Saara Espanhol',fonte=['Spain']); corta(y,'MAR SAH',box(-18,20,-8,26.0),'Rio de Oro (Espanha)',['Saara Espanhol'])
    corta(y,'MAR SAH ESP',f23('b-marrocos-espanhol')['g'].buffer(.004),'Marrocos (protetorado espanhol)',['Saara Espanhol','Marrocos (protetorado francês)','Rio de Oro (Espanha)'])
    corta(y,'MAR SAH',f23('b-cabo-juby')['g'].buffer(.004),'Cabo Juby (Espanha)',['Saara Espanhol','Marrocos (protetorado francês)'])
    corta(y,'MAR SAH',f23('b-ifni')['g'],'Ifni (Espanha)' if y>=1934 else 'Marrocos (protetorado francês)')
    if y>=1925: corta(y,'MAR SAH',f23('b-tanger')['g'],'Zona Internacional de Tânger' if y<1940 or y==1945 else 'Tânger (ocupação espanhola)')
corta('1921-1925','MAR',RIF,'República do Rif')
# --- Ásia
XZ,XJ=adm('CHN','Xizang'),adm('CHN','Xinjiang')
for y in ANOS:
    c='República da China (governo de Beiyang)' if 1920<=y<=1927 else 'República da China'
    corta(y,'CHN',None,c,fonte=['Tibet','British Raj','Mongolian People\'s Republic','—','China','Soviet Union'] if y>1930 else None)
    corta(y,'CHN',XZ,'Tibete'); corta(y,'CHN',XJ,'Xinjiang'); corta(y,'BTN',None,'Butão'); corta(y,'IND PAK KAS BGD',None,'Índia Britânica',fonte=['Tibet','British Raj','—'])
corta('1935-1938','MMR',None,'Birmânia (britânica)',['Índia Britânica']) if 0 else None
corta('1937-1945','IND',None,'Índia Britânica',['Birmânia (britânica)'])
corta('1921-1945','MNG',None,'República Popular da Mongólia',['Manchukuo (Estado fantoche do Japão)','República da China','República da China (governo de Beiyang)'])
corta('1921-1923','MNG',None,'Mongólia (Canato de Bogd)')
KWA=ohm('Empire of Japan',1931,'CHN'); corta('1919-1944','CHN',KWA,'Kwantung (arrendado ao Japão)')
corta('1919-1929','CHN',ohm('British Weihaiwei',1925,'CHN'),'Weihaiwei (arrendada ao Reino Unido)')
corta('1919-1921','CHN',ohm('Japanese occupation of Kiaochow',1920,'CHN'),'Baía de Jiaozhou (ocupação japonesa)')
corta('1919-1942','CHN',ohm('Kwangchowan',1930,'CHN'),'Guangzhouwan (arrendada à França)')
corta('1943-1945','CHN',ohm('Kwangchowan',1930,'CHN'),'República da China')
MAN=ohm('Manchukuo',1940,'CHN')
corta('1945','CHN',MAN,'Manchúria (ocupação soviética)',['República da China','Manchukuo (Estado fantoche do Japão)'])
MY=dict([('Colony of the Straits Settlement','Colônia dos Estreitos (britânica)'),('Federated Malay States','Estados Malaios Federados (protetorado britânico)'),('Johore Protectorate','Johor (protetorado britânico)'),('Kedah Protectorate','Kedah (protetorado britânico)'),('Kelantan Protectorate','Kelantan (protetorado britânico)'),('Perlis Protectorate','Perlis (protetorado britânico)'),('Trengganu Protectorate','Terengganu (protetorado britânico)'),('British Protectorate of Sarawak','Sarawak (protetorado britânico)'),('North Borneo','Bornéu do Norte (protetorado britânico)')])
como('1941','MYS SGP',1940)
for y in range(1919,1942):
    for o,n in MY.items(): 
        if any(x[2]==o for a in('MYS','SGP') for x in D[y][a]): corta(y,'MYS SGP',None,n,fonte=[o])
corta('1941','MYS',None,'Sarawak (ocupação japonesa)',['Sarawak (protetorado britânico)']); corta('1941','BRN',None,'Brunei (ocupação japonesa)')
corta('1942-1944','MYS SGP',None,'Malásia e Bornéu (ocupação japonesa)',fonte=['Japanese occupation of Malaya','Japanese occupation of Borneo'])
TM=ohm('Thailand',1944,'MYS'); corta('1943-1944','MYS',TM,'Tailândia')
corta('1945','MYS SGP',None,'Malaia (administração militar britânica)'); corta('1945','MYS BRN',box(108.5,.5,119.5,7.6),'Bornéu Britânico (administração militar britânica)')
corta('1945','MMR',None,'Birmânia (britânica)'); corta('1942','MMR',None,'Birmânia (ocupação japonesa)')
corta('1942-1944','IDN',None,'Índias Orientais Holandesas (ocupação japonesa)'); corta('1919-1941 1945','IDN',None,'Índias Orientais Holandesas')
corta('1945','TLS',None,'Timor Português'); corta('1945','IND',None,'Goa (Índia Portuguesa)',fonte=['Portuguese India'])
corta('1943-1944','MMR',ohm('Thailand',1944,'MMR'),'Tailândia')
corta('1941-1945','KHM',ohm('Thailand',1944,'KHM'),'Tailândia'); corta('1941-1945','LAO',ohm('Thailand',1944,'LAO'),'Tailândia'); corta('1945','KHM LAO',None,'Sião',['Tailândia'])
NG=ohm('Australian occupation of German New Guinea',1919,'PNG')
corta('1919-1945','PNG',None,'Papua (Austrália)'); corta('1919','PNG',NG,'Nova Guiné Alemã (ocupação australiana)'); corta('1920-1945','PNG',NG,'Nova Guiné (mandato da Austrália)')
# --- Alemanha de 1945: as formas do bloco 1946-1974; ilhas e dependências com nome próprio no mapa atual
corta('1945','DEU',None,None)
corta('1919-1924','NOR',box(9,74,36,81),None); corta('1925-1945','NOR',box(9,74,36,81),'Svalbard (Noruega)'); corta('1919-1928','NOR',box(-10,70,-7,72),None); corta('1929-1945','NOR',box(-10,70,-7,72),'Jan Mayen (Noruega)')
corta('1919-1945','CHL',box(-110,-28,-109,-27),'Rapa Nui (Chile)'); corta('1945','BRN',None,'Brunei'); corta('1945','IDN',adm('IDN','Papua','Papua Barat'),'Nova Guiné Holandesa')
for y in ANOS:
    for n,b in {'Martini':box(-61.3,14.3,-60.7,15),'Guadalupe':box(-61.9,15.7,-60.9,16.6),'Reunião':box(55,-21.5,56,-20.8),'Guiana Francesa':box(-55,2,-51,6)}.items():
        corta(y,'FRA',b,next(x for x in ERAS[y] if x.startswith(n)) if any(x.startswith(n) for x in ERAS[y]) else 'França')
# --- América
corta('1919-1945','PER COL ECU BRA VEN BOL PRY',None,'',['']) if 0 else None
for a,n in dict(PER='Peru',ECU='Equador',COL='Colômbia',BRA='Brasil',VEN='Venezuela',BOL='Bolívia',PRY='Paraguai').items(): corta('1919-1945',a,None,n,fonte=['Ecuador','Peru','Colombia','Brazil','Paraguay','Bolivia','United States of Venezuela'] )
corta('1919-1928','PER',ohm('Chile',1925,'PER'),'Tacna e Arica (administração chilena)')
corta('1919-1928','CHL',adm('CHL','Arica y Parinacota') if 'Arica y Parinacota' in ADM['CHL'] else box(-71,-19.1,-69,-17),'Tacna e Arica (administração chilena)')
CANAL=unary_union([g for g in ADM['PAN'].get('CZ',[])]) if 'CZ' in ADM['PAN'] else ohm('United States',1930,'PAN')
corta('1919-1945','PAN',None,'Panamá',fonte=['Costa Rica']); corta('1919-1945','PAN',CANAL,'Zona do Canal do Panamá (EUA)')
LET=NE['COL'].intersection(faixa((-70.95,-2.62),(-70.3,-2.55),(-69.74,-2.95),(-69.35,-3.05),(-69.35,-4.4),(-70.95,-4.4)))
corta('1919-1929','COL',LET,'Peru'); corta('1932','COL',LET,'Letícia (ocupação peruana)'); corta('1933','COL',LET,'Letícia (administração da Liga das Nações)')

# --- Finlândia de 1941-1943: retomou o que cedera em 1940; norte da Bucovina e Bessarábia do sul de volta à Romênia
corta('1941-1943','RUS',ohm('Finland',1939,'RUS'),'Finlândia'); corta('1941-1943','UKR',ohm('Kingdom of Romania',1939,'UKR'),'Romênia')
# --- Indochina: as cinco partes, em todos os anos (Wikipedia: French Indochina; limites pelas províncias de hoje)
TONQ=adm('VNM','Bắc Giang','Bắc Ninh','Cao Bằng','Ha Noi','Hà Giang','Hà Nam','Hòa Bình','Hải Dương','Hải Phòng','Lai Chau','Lào Cai','Lạng Sơn','Nam Định','Ninh Bình','Phú Thọ','Quảng Ninh','Son La','Thái Bình','Thái Nguyên','Tuyên Quang','Vĩnh Phúc','Yên Bái','Điện Biên','Đông Bắc','Đồng Bằng Sông Hồng')
COCH=adm('VNM','An Giang','Bà Rịa - Vũng Tàu','Bình Dương','Bình Phước','Bạc Liêu','Bến Tre','Can Tho','Cà Mau','Hau Giang','Hồ Chí Minh city','Kiên Giang','Long An','Sóc Trăng','Tiền Giang','Trà Vinh','Tây Ninh','Vĩnh Long','Ðong Tháp','Đông Nam Bộ')
for y in ANOS: D[y]['VNM']=[['Aname',NE['VNM'].difference(unary_union([TONQ,COCH])),'—'],['Tonquim',NE['VNM'].intersection(TONQ),'—'],['Cochinchina',NE['VNM'].intersection(COCH).difference(TONQ),'—']]
corta('1919-1944','KHM',None,'Camboja',['Indochina Francesa']); corta('1919-1944','LAO',None,'Laos',['Indochina Francesa'])
