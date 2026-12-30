# África, 1840-1869: parte da divisão já corrigida de 1870 (bloco 1870-1899) e muda só o que mudou nos 30 anos.
# Os reinos e as áreas de fato ocupadas entram por cima em zonas34.py, com linha solta.
PO,PC,PL,PB,PN='Povos e chefias da África Ocidental','Povos e chefias da África Central','Povos e chefias da África Oriental','Povos bantos','Povos do alto Nilo (dincas, nueres, chilucos e outros)'
def todo(t,paises,nome):
    """país inteiro com um nome só, sem as linhas internas da fonte"""
    for y in anos(t):
        for a in paises.split(): D[y][a]=[[nome,NE[a],'—']]
d33(T,'TUN EGY BRT LBY DZA MAR SAH SEN MLI GIN CIV BEN BFA NER MRT GMB GNB SLE LBR GHA TGO NGA CMR CAF TCD GNQ GAB COG AGO COD STP CPV KEN UGA TZA RWA BDI ZMB MWI ZWE MOZ BWA NAM ZAF LSO SWZ MDG MUS SYC COM ETH ERI DJI SOL SOM SDN SDS')
todo('1840-1866','EGY BRT','Egito (eialete otomano)')
# --- África Ocidental
todo('1840-1846','LBR','Commonwealth da Libéria (Sociedade Americana de Colonização)')
corta('1840-1853','LBR',ohm('Colony of Maryland',1845,'LBR'),'Maryland na Libéria (colônia)'); corta('1854-1856','LBR',ohm('Republic of Maryland',1855,'LBR'),'República de Maryland')
corta('1840-1842','GNQ',None,PC,['Guiné Espanhola'])   # a Espanha só tomou posse de Fernando Pó em 1843
# --- África Oriental: Zanzibar e a costa eram de Mascate até a morte de Said (outubro de 1856)
ZANZ=unary_union([g for n,g,_ in D33[1870]['TZA'] if n=='Sultanato de Zanzibar']); corta('1840-1855','TZA',None,MSC,['Sultanato de Zanzibar'])
# --- África Austral
TV,CP='Transvaal (República Sul-Africana)','Colônia do Cabo'; XHO='Xhosas e tembus (independentes)'
corta('1840-1842','ZAF',None,'República de Natália',['Colônia de Natal'])
corta('1840-1847','ZAF',None,'Transorânia (bôeres e griquas)',['Estado Livre de Orange']); corta('1848-1853','ZAF',None,'Soberania do Rio Orange (britânica)',['Estado Livre de Orange'])
corta('1840-1851','ZAF',None,'Transvaal (bôeres, independência não reconhecida)',[TV])
corta('1849-1863','ZAF',ohm('The Republic of Zoutpansberg',1855,'ZAF'),'República de Zoutpansberg',[TV,'Transvaal (bôeres, independência não reconhecida)'])
corta('1840-1861','ZAF',None,PB,['Griqualândia Oriental (griquas)'])   # Adam Kok III só chegou em 1862
corta('1840-1864','ZAF',None,XHO,['Terras dos mfengus (Fingolândia, britânica)'])
KAF=ohm('British Kaffraria',1862,'ZAF'); corta('1840-1846','ZAF',KAF,XHO,[CP]); corta('1847-1865','ZAF',KAF,'Cafraria Britânica',[CP])
NCAB=faixa((16,-29.68),(17.1,-29.68),(18.2,-30.3),(19.5,-30.95),(20.8,-30.85),(22.2,-30.75),(23.5,-30.6),(24.5,-30.45),(24.9,-30.2),(24.9,-28),(16,-28)); corta('1840-1846','ZAF',NCAB,'Povos coissãs',[CP])   # o rio Orange só virou limite em 17/12/1847
todo('1840-1867','LSO','Reino Basoto')
