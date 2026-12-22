# África, 1870-1899: chão de cada país (colônia onde há linha de fronteira reconhecida; senão povos e chefias).
# Os reinos e as áreas de fato ocupadas entram por cima em zonas33.py, com linha solta.
PO,PC,PL,PB,PN='Povos e chefias da África Ocidental','Povos e chefias da África Central','Povos e chefias da África Oriental','Povos bantos','Povos do alto Nilo (dincas, nueres, chilucos e outros)'
def todo(t,paises,nome):
    """país inteiro com um nome só, sem as linhas internas da fonte"""
    for y in anos(t):
        for a in paises.split(): D[y][a]=[[nome,NE[a],'—']]
# --- Norte e Saara
todo(T,'TUN','Beilhique de Túnis'); todo('1881-1899','TUN','Tunísia (protetorado francês)')
todo(T,'EGY BRT','Quedivato do Egito'); fora(T,'LBY',IO); corta('1899','LBY',None,'Sudão Anglo-Egípcio',fonte=['Anglo-Egyptian Sudan'])
todo(T,'DZA','Tuaregues'); TUAT=NE['DZA'].intersection(faixa((-2.2,30.1),(.6,30.0),(3.2,27.9),(3.2,26.2),(.2,26.2),(-1.4,27.6),(-2.2,29.2))); corta(T,'DZA',TUAT,'Tuat, Gourara e Tidikelt (oásis independentes)')
corta(T,'DZA',adm('DZA','Tindouf').union(NE['DZA'].intersection(box(-9,26,-2.2,30.6))),'Tribos saarauis')
IFNI=f23('b-ifni')['g']; todo(T,'MAR SAH','Marrocos'); corta(T,'MAR SAH',box(-18,20,-8.0,27.66),'Tribos saarauis'); corta(T,'MAR SAH',box(-12.9,20,-6,28.0),'Tribos saarauis'); corta('1884-1899','MAR SAH',box(-18,20,-8,26.0),'Rio de Oro (Espanha)',['Tribos saarauis'])
# --- África Ocidental
AOF='África Ocidental Francesa'
todo(T,'SEN MLI GIN CIV BEN BFA NER',PO); todo(T,'MRT','Emirados mouros (Trarza, Brakna e Tagant)')
corta(T,'MRT',adm('MRT','Adrar','Inchiri','Tiris Zemmour'),'Emirado de Adrar'); corta(T,'MRT',adm('MRT','Hodh ech Chargui','Hodh el Gharbi','Assaba'),'Tribos mouras e árabes (Hodh e Azawad)')
MSU=ohm('French West Africa',1897,'MRT')
todo('1895-1899','SEN MLI GIN CIV BEN',AOF); corta('1895-1899','MRT',MSU.union(adm('MRT','Hodh ech Chargui','Hodh el Gharbi','Assaba')),AOF); corta('1895-1899','BFA NER',None,AOF)
todo(T,'GMB','Gâmbia'); todo('1870-1885','GNB',PO); todo('1886-1899','GNB','Guiné Portuguesa'); todo('1870-1895','SLE',PO); todo('1896-1899','SLE','Serra Leoa'); todo(T,'LBR','Libéria')
todo(T,'GHA TGO NGA',PO); corta('1884-1898','GHA',ohm('Togoland Protectorate',1890,'GHA'),'Togolândia'); corta('1899','GHA',ohm('Togoland Protectorate',1899,'GHA'),'Togolândia'); todo('1884-1899','TGO','Togolândia')
# --- África Central
todo(T,'CMR CAF TCD GNQ',PC); todo(T,'GAB COG AGO COD',PB); todo(T,'STP','São Tomé e Príncipe'); todo(T,'CPV','Cabo Verde')
CAMN=o32('German Cameroon',1902,'NGA') ; todo('1884-1899','CMR','Camarões Alemão')
corta(T,'GNQ',box(8,3,9.2,4),'Guiné Espanhola'); corta(T,'GNQ',box(5,-2,6,-1),'Guiné Espanhola'); corta(T,'GNQ',box(9.2,.8,9.75,1.25),'Guiné Espanhola'); corta('1885-1899','GNQ',box(9.2,.8,12,2.5),'Rio Muni (disputado por Espanha e França)',[PC])
corta(T,'GAB',None,PB); todo('1885-1899','GAB COG','Congo Francês'); corta('1891-1899','CAF',ohm('French Congo',1891,'CAF').union(ohm('French Congo',1899,'CAF')),'Congo Francês')
todo('1885-1899','COD','Estado Livre do Congo')
corta('1891-1899','AGO',None,'Angola'); corta('1891-1899','AGO',o32('Barotziland – North-Western Rhodesia',1906,'AGO').buffer(.01),'Barotseland ocidental (disputado por Portugal e Reino Unido)')
corta('1870-1890','AGO',box(16,-19,24.5,-6),PB)
# --- África Oriental
todo(T,'KEN UGA TZA RWA BDI',PL); ZANZ=NE['TZA'].intersection(box(39.1,-6.6,39.95,-4.8)).difference(box(39,-6.6,39.13,-4.8)); ZANZ=unary_union([p for p in partes(ZANZ) if km2(p)>50])
corta('1870-1889','TZA',ZANZ,'Sultanato de Zanzibar'); todo('1885-1899','TZA RWA BDI','África Oriental Alemã'); corta('1885-1889','TZA',ZANZ,'Sultanato de Zanzibar'); corta('1890-1899','TZA',ZANZ,'Zanzibar (protetorado britânico)')
IBE='África Oriental Britânica (Cia. Imperial Britânica da África Oriental)'; ABR='África Oriental Britânica'; UGK=ohm('Protectorate of Uganda',1896,'KEN')
todo('1888-1894','KEN',IBE); todo('1895-1899','KEN',ABR); corta('1888-1893','KEN',UGK,PL); corta('1894-1899','KEN',UGK,'Uganda'); WITU=ohm('Protectorate of Wituland',1886,'KEN')
corta(T,'KEN',box(33.9,4.62,36,5.7),PN); corta('1885-1889','KEN',WITU,'Witu (protetorado alemão)'); todo('1896-1899','UGA','Uganda')
todo('1890-1898','RWA BDI','África Oriental Alemã'); 
# --- África Austral e Moçambique
todo(T,'ZMB',PB); todo(T,'MWI',PB); todo('1891-1899','MWI','África Central Britânica'); todo('1891-1899','ZMB','Territórios da Companhia Britânica da África do Sul'); todo('1895-1899','ZMB','Rodésia')
todo(T,'ZWE','Chefaturas xonas'); todo('1890-1894','ZWE','Territórios da Companhia Britânica da África do Sul'); todo('1895-1897','ZWE','Rodésia'); todo('1898-1899','ZWE','Rodésia do Sul')
todo(T,'MOZ',PB); todo('1891-1899','MOZ','Moçambique')
todo('1870-1884','BWA','Povos coissãs'); todo('1885-1899','BWA','Bechuanalândia'); BN=sem(1887,'BWA'); corta('1885-1889','BWA',BN,'Povos coissãs')
todo('1870-1883','NAM','Povos coissãs'); todo('1884-1899','NAM','Sudoeste Africano Alemão'); WB=ohm('Cape Colony',1890,'NAM'); corta('1878-1883','NAM',WB,'Walvis Bay (britânica)'); corta('1884-1899','NAM',WB,'Colônia do Cabo')
CP,TV='Colônia do Cabo','Transvaal (República Sul-Africana)'
corta(T,'ZAF',None,CP,fonte=['Cape Colony']); corta(T,'ZAF',None,'Colônia de Natal',fonte=['Colony of Natal']); corta(T,'ZAF',None,'Estado Livre de Orange',fonte=['Orange Free State'])
for t,n in [('1870-1876',TV),('1877-1879','Transvaal (anexado pelo Reino Unido)'),('1880','Transvaal (Primeira Guerra dos Bôeres)'),('1881-1883','Transvaal (República Sul-Africana, suserania britânica)'),('1884-1899',TV)]: corta(t,'ZAF',None,n,fonte=['South African Republic','Transvaal Colony'])
GW=ohm('Griqualand West',1875,'ZAF'); corta('1870','ZAF',None,'Griqualândia Ocidental (griquas)',fonte=['Griqualand West']); corta('1871-1879','ZAF',None,'Griqualândia Ocidental (britânica)',fonte=['Griqualand West'])
GE=ohm('Griqualand East',1875,'ZAF'); corta('1870-1873','ZAF',None,'Griqualândia Oriental (griquas)',fonte=['Griqualand East']); corta('1874-1878','ZAF',None,'Griqualândia Oriental (britânica)',fonte=['Griqualand East'])
corta(T,'ZAF',None,'Terras dos mfengus (Fingolândia, britânica)',fonte=['Fingoland'])
corta('1885-1894','ZAF',None,'Bechuanalândia Britânica',fonte=['British Bechuanaland'])
OESTE,LESTE=box(16,-29.5,26.5,-24),box(26.5,-33.5,33.5,-22)
corta(T,'ZAF',OESTE,'Povos tswanas e coranas',fonte=['—'])
ZULU=ohm('Colony of Natal',1898,'ZAF').difference(ohm('Colony of Natal',1890,'ZAF')); ZULU=pol(limpo(ZULU)); TONGA=ZULU.intersection(box(31.9,-27.75,33,-26.7)).intersection(faixa((31.95,-26.6),(31.95,-27.35),(32.35,-27.75),(33,-27.75),(33,-26.6)))
for t,n in [('1870-1878','Reino Zulu'),('1879-1886','Zululândia (chefaturas após a Guerra Anglo-Zulu)'),('1887-1896','Zululândia (britânica)')]: corta(t,'ZAF',ZULU,n)
corta('1897-1899','ZAF',ZULU,'Colônia de Natal'); corta('1870-1894','ZAF',TONGA,'Reino Tonga (Maputaland)'); corta('1895-1896','ZAF',TONGA,'Tongaland (protetorado britânico)')
VRY=faixa((30.4,-27.3),(30.45,-27.9),(30.65,-28.1),(31.1,-28.15),(31.5,-27.85),(31.6,-27.3)); corta('1884-1887','ZAF',VRY,'Nova República (Vryheid)',['Zululândia (chefaturas após a Guerra Anglo-Zulu)','Zululândia (britânica)']); corta('1888-1899','ZAF',VRY,TV,['Zululândia (britânica)','Colônia de Natal'])   # o OHM já põe Vryheid em Natal; passou do Transvaal a Natal só em 1903
corta(T,'ZAF',box(26.5,-33.5,30.6,-30.0),'Xhosas e tembus (independentes)',fonte=['—']); PONDO=faixa((29.17,-32.1),(29.05,-31.85),(28.75,-31.6),(28.95,-31.15),(29.2,-30.95),(29.6,-30.75),(29.95,-30.85),(30.19,-31.08),(30.3,-31.3)).intersection(NE['ZAF']); corta('1870-1893','ZAF',PONDO,'Reino Pondo (Pondolândia)')
for t,n in [('1870','Basutolândia (protetorado britânico)'),('1871-1883','Basutolândia (Colônia do Cabo)'),('1884-1899','Basutolândia')]: todo(t,'LSO',n)
todo(T,'SWZ','Suazilândia'); todo('1894-1898','SWZ','Suazilândia (protetorado do Transvaal)')
# --- Oceano Índico
SK='Sacalavas, baras, mahafalys e antandroys (independentes)'; MER=pol(cl('Merina Kingdom',1880)).buffer(.02)
for t,n in [('1870-1882','Reino Merina'),('1883-1884','Reino Merina (Guerra Franco-Hova)'),('1885-1894','Reino Merina (protetorado reivindicado pela França)'),('1895','Reino Merina (invasão francesa)'),('1896','Madagascar (protetorado francês)'),('1897-1899','Madagascar (França)')]: todo(t,'MDG',n)
corta('1870-1896','MDG',NE['MDG'].difference(MER),SK); NSB=NE['MDG'].intersection(box(48.1,-13.5,48.4,-13.2)).union(NE['MDG'].intersection(box(49.75,-17.15,50.1,-16.65))); corta('1870-1896','MDG',NSB,'Nosy Be e Sainte-Marie (França)')
todo(T,'MUS','Maurício'); todo(T,'SYC','Seicheles'); todo('1870-1885','COM','Sultanatos das Comores (Mayotte francesa desde 1841)'); todo('1886-1899','COM','Comores')
# --- Chifre e Nilo
SE,SG,SM,SO_,SA='Sudão Egípcio','Sudão (Guerra Mahdista)','Estado Mahdista','Sudão (ocupação anglo-egípcia)','Sudão Anglo-Egípcio'
todo(T,'ETH','Abissínia'); todo('1870-1889','ERI','Abissínia'); todo('1890-1899','ERI','Eritreia'); corta('1889-1899','ETH',None,'Abissínia')
todo('1870-1883','DJI','Clãs somalis'); todo('1884-1899','DJI','Somalilândia Francesa'); todo('1870-1883','SOL','Clãs somalis'); todo('1884-1899','SOL','Somalilândia Britânica')
todo('1870-1888','SOM','Clãs somalis'); todo('1889-1899','SOM','Somália Italiana'); SBZ=f32('Sultanato de Hobyo (protetorado italiano)').intersection(NE['SOM']),f32('Sultanato dos Majeerteen (protetorado italiano)').intersection(NE['SOM']); corta('1889-1899','SOM',SBZ[0],'Sultanato de Hobyo (protetorado italiano)'); corta('1889-1899','SOM',SBZ[1],'Sultanato dos Majeerteen (protetorado italiano)')
JUBA=ohm('British East Africa',1897,'SOM'); corta('1889-1894','SOM',JUBA,IBE); corta('1895-1899','SOM',JUBA,ABR)
todo(T,'SDN',SE); todo('1870-1898','SDS',PN); todo('1899','SDN SDS',SA); LADO=f32('Estado Livre do Congo').intersection(NE['SDS'].union(NE['UGA'])); corta('1897-1899','SDS UGA',LADO,'Estado Livre do Congo')
DARF=adm('SDN','Central Darfur','Eastern Darfur','North Darfur','Southern Darfur','Western Darfur'); corta('1899','SDN',DARF,'Sultanato de Darfur')
corta('1899','ZMB',ohm('Barotziland – North-Western Rhodesia',1899,'ZMB').union(ohm('Barotziland',1899,'ZMB')),'Rodésia do Noroeste (protetorado britânico)')
