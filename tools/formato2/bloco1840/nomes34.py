# Correções dos nomes por peça, 1840-1869. corta(anos, países, forma ou None, nome novo, nomes de origem, fontes de origem)
AH,AE,IA,IO,IR,QI,PRU,CAN_='Áustria-Hungria','Império Austríaco','Império Alemão','Império Otomano','Império Russo','Império Qing','Reino da Prússia','Confederação da Alemanha do Norte'
T='1840-1869'; COI,RAJ='Índia (Companhia Britânica das Índias Orientais)','Índia Britânica'
cl=lambda n,y:unary_union([r[3] for r in CL if r[0]==n and r[1]<=y<=r[2]])   # Cliopatria
def fora(t,paises,nome):
    """o país inteiro com um nome só"""
    corta(t,paises,None,nome)
# --- Europa: o OHM tem quase todos os Estados com a data certa
EUR='FRA BEL LUX DNK DEU POL CZE AUT HUN SVK SVN HRV BIH ITA ROU UKR SRB MNE LTU RUS'
for f,n in {'Austria-Hungary':AH,'Austrian Empire':AE,'North German Confederation':CAN_,'Kingdom of Prussia':PRU,'Kingdom of Bavaria':'Reino da Baviera','Württemberg':'Reino de Württemberg','Baden':'Grão-Ducado de Baden','Grand Duchy of Hesse':'Grão-Ducado de Hesse','Hesse':'Grão-Ducado de Hesse','Kingdom of Saxony':'Reino da Saxônia','Hanover':'Reino de Hanôver','Brunswick':'Ducado de Brunsvique','Oldenburg':'Grão-Ducado de Oldemburgo','Electorate of Hesse':'Eleitorado de Hesse','Nassau':'Ducado de Nassau',
 'Grand Duchy of Mecklenburg-Schwerin':'Grão-Ducado de Mecklemburgo-Schwerin','Grand Duchy of Mecklenburg-Strelitz':'Grão-Ducado de Mecklemburgo-Strelitz','Free and Hanseatic City of Hamburg':'Cidade Livre de Hamburgo','Free and Hanseatic City of Lübeck':'Cidade Livre de Lübeck','Bremen':'Cidade Livre de Bremen','Frankfur':'Cidade Livre de Frankfurt','Hesse-Homburg':'Landgraviato de Hesse-Homburg',
 'Duchy of Anhalt':'Anhalt','Duchy of Anhalt-Dessau':'Ducado de Anhalt-Dessau','Duchy of Anhalt-Köthen':'Ducado de Anhalt-Köthen','Duchy of Anhalt-Bernburg':'Ducado de Anhalt-Bernburg','Principality of Lippe':'Principado de Lippe','Schaumburg-Lippe':'Principado de Schaumburg-Lippe','Waldeck':'Principado de Waldeck','Waldeck-Pyrmont':'Principado de Waldeck','Pyrmont':'Principado de Waldeck','Hohenzollern-Hechingen':'Principado de Hohenzollern-Hechingen','Hohenzollern-Sigmaringen':'Principado de Hohenzollern-Sigmaringen',
 'Saxe-Weimar-Eisenach':'Grão-Ducado de Saxe-Weimar-Eisenach','Saxe-Meiningen':'Ducado de Saxe-Meiningen','Saxe-Altenburg':'Ducado de Saxe-Altemburgo','Saxe-Coburg and Gotha':'Ducado de Saxe-Coburgo-Gota','Principality of Reuss-Gera':'Principado de Reuss-Gera (linha mais nova)','Principality of Reuss-Greiz':'Principado de Reuss-Greiz (linha mais velha)','Principality of Schwarzburg-Rudolstadt':'Principado de Schwarzburg-Rudolstadt','Principality of Schwarzburg-Sondershausen':'Principado de Schwarzburg-Sondershausen',
 'Italy':'Reino da Itália','Kingdom of Sardinia':'Reino da Sardenha','Kingdom of the Two Sicilies':'Reino das Duas Sicílias','Papal States':'Estados Papais','Grand Duchy of Tuscany':'Grão-Ducado da Toscana','Duchy of Modena and Reggio':'Ducado de Módena','Duchy of Parma and Piacenza':'Ducado de Parma','Duchy of Lucca':'Ducado de Lucca','United Provinces of Central Italy':'Províncias Unidas da Itália Central','Belgium':'Bélgica'}.items():
    corta(T,EUR,box(-25,35,40,72),n,fonte=[f])
corta('1840-1866','DEU LTU POL RUS',None,PRU,['Reino da Prússia'])
corta(T,'FRA',box(-5.5,41,10,51.5),'França',fonte=['Kingdom of France','French Republic','Second French Empire']); fora(T,'LUX','Luxemburgo')
CRA=ohm('Austrian Empire',1847,'POL').difference(ohm('Austrian Empire',1844,'POL').buffer(.004)); corta('1840-1845','POL',CRA,'Cidade Livre de Cracóvia')
corta('1849-1865','ITA',ohm('Papal States',1849,'ITA').intersection(box(0,0,0,0)),'Estados Papais') if 0 else None
# Dinamarca e os ducados (Eider = divisa entre Schleswig e Holstein)
NSC=ohm('Kingdom of Prussia',1866,'DNK'); DUC=ohm('Denmark',1845,'DEU'); EID=faixa((7.5,54.28),(8.85,54.28),(9.05,54.37),(9.35,54.31),(9.67,54.30),(9.95,54.36),(10.17,54.40),(10.3,54.5),(10.95,54.39),(11.5,54.39),(11.5,55.6),(7.5,55.6))
LAU=DUC.intersection(faixa((10.3,53.42),(10.33,53.6),(10.45,53.72),(10.6,53.83),(10.78,53.82),(10.99,53.7),(10.99,53.33),(10.6,53.3))); SCH=DUC.intersection(EID).union(NSC); HOL=DUC.difference(EID).difference(LAU)
fora(T,'DNK','Dinamarca')
for t,s,h,l in [('1840-1847','Ducado de Schleswig (Dinamarca)','Ducado de Holstein (Dinamarca)','Ducado de Lauemburgo (Dinamarca)'),('1848','Schleswig (Primeira Guerra do Schleswig)','Holstein (governo provisório de Schleswig-Holstein)','Holstein (governo provisório de Schleswig-Holstein)'),('1849','Schleswig (comissão mista do armistício)','Holstein (lugar-tenência alemã)','Holstein (lugar-tenência alemã)'),
 ('1850','Ducado de Schleswig (Dinamarca)','Holstein (governo de Schleswig-Holstein)','Holstein (governo de Schleswig-Holstein)'),('1851-1862','Ducado de Schleswig (Dinamarca)','Ducado de Holstein (Dinamarca)','Ducado de Lauemburgo (Dinamarca)'),('1863','Ducado de Schleswig (Dinamarca)','Holstein e Lauemburgo (ocupação da Confederação Germânica)','Holstein e Lauemburgo (ocupação da Confederação Germânica)'),
 ('1864','Schleswig-Holstein (condomínio austro-prussiano)','Schleswig-Holstein (condomínio austro-prussiano)','Schleswig-Holstein (condomínio austro-prussiano)'),('1865','Schleswig (administração prussiana)','Holstein (administração austríaca)',PRU),('1866',PRU,PRU,PRU),('1867-1869',CAN_,CAN_,CAN_)]:
    corta(t,'DEU DNK',SCH,s); corta(t,'DEU',HOL,h); corta(t,'DEU',LAU,l)
# Itália em 1848
corta('1848','ITA',None,'República de San Marco',fonte=['Republic of San Marco']); corta('1848','ITA',adm('ITA','Palermo','Trapani','Agrigento','Caltanissetta','Enna','Catania','Siracusa','Ragusa').union(adm('ITA','Messina')),'Reino da Sicília (revolução de 1848)',['Reino das Duas Sicílias','Reino da Sicília (revolução de 1848)']); corta('1848','ITA',Point(15.55,38.2).buffer(.17),'Reino das Duas Sicílias')   # Messina, retomada pelos Bourbon em setembro de 1848
corta('1848','ITA',None,'Estados Papais (papa refugiado em Gaeta)',['Estados Papais'])
corta('1860','ITA',Point(13.57,41.23).buffer(.09),'Reino das Duas Sicílias')   # Gaeta, cercada até fevereiro de 1861
# --- Bálcãs
SER=o33('Principality of Serbia',1874); MOLD=adm('ROU','Iasi','Bacau','Botosani','Galati','Neamt','Suceava','Vaslui').union(adm('ROU','Vrancea').intersection(box(26,45.71,28,47))); DOB=adm('ROU','Constanta','Tulcea')
corta(T,'BGR SRB MKD KOS MNE GRC ALB BIH ROU',None,IO,fonte=['Ottoman Empire','—']); corta(T,'SRB KOS',SER,'Sérvia'); corta('1840-1851','MNE',None,'Príncipe-Bispado de Montenegro',fonte=['Prince-Bishopric of Montenegro']); corta('1852-1869','MNE',None,'Principado de Montenegro',fonte=['Principality of Montenegro'])
corta('1840-1863','GRC',None,'Estados Unidos das Ilhas Jônicas (protetorado britânico)',fonte=['United States of the Ionian Islands']); corta(T,'GRC',None,'Grécia',fonte=['Kingdom of Greece']); corta(T,'GRC',box(26.5,37.6,27.12,37.87),'Principado de Samos (tributário do Império Otomano)',[IO])
BESS=ohm('Ottoman Empire',1860,'MDA','UKR'); R1='Principado da Moldávia'; R2='Principado da Valáquia'
for t,m,v in [('1840-1847',R1,R2),('1848-1850',R1+' (ocupação russa)',R2+' (ocupação russa e otomana)'),('1851-1852',R1,R2),('1853',R1+' (ocupação russa)',R2+' (ocupação russa)'),('1854-1856',R1+' (ocupação austríaca)',R2+' (ocupação austríaca)'),('1857-1858',R1,R2)]+[(t,n,n) for t,n in(('1859-1861','Principados Unidos da Moldávia e Valáquia'),('1862-1865','Principados Unidos (Romênia)'),('1866-1869','Romênia'))]:
    corta(t,'ROU',NE['ROU'].difference(DOB).difference(MOLD),v,[IO]); corta(t,'ROU',MOLD,m,[IO]); 
    if int(t[-4:])>=1856: corta(t if t!='1854-1856' else '1856','MDA UKR',None,m,fonte=['Ottoman Empire'])
corta('1856-1869','UKR',box(28.8,45.15,29.9,45.46),IO,fonte=['Ottoman Empire']); corta('1840-1855','UKR MDA',None,IR,fonte=['Ottoman Empire'])   # o delta do Danúbio voltou aos otomanos em 1857
corta('1840-1855','ROU',None,IR,fonte=['Russian Empire'])
# --- Rússia, Cáucaso e Ásia Central
corta(T,'RUS UKR BLR MDA EST LVA LTU POL FIN GEO ARM AZE KAB',None,IR,fonte=['Russian Empire','—','Kazakh Khanate','Turkmen tribes'])
corta(T,'TUR',None,IO); corta(T,'GEO',None,IO,fonte=['Ottoman Empire']); corta(T,'TUR',None,IR,fonte=['Russian Empire'])
corta(T,'RUS',o32('Finland',1917,'RUS'),'Grão-Ducado da Finlândia'); fora(T,'FIN','Grão-Ducado da Finlândia')
corta('1855','TUR',o33('Russian Empire',1885,'TUR').difference(o33('Russian Empire',1876,'TUR').buffer(.01)).difference(box(41,40.9,42.6,41.7)),'Kars e Ardahan (ocupados pela Rússia)')
corta('1840-1863','RUS',ohm('Circassia',1850,'RUS'),'Circássia (adigues)'); corta('1840-1858','RUS GEO AZE',cl('Caucasian Imamate',1850),'Imamato do Cáucaso (Shamil)',[IR,'Circássia (adigues)'])
corta('1840-1863','GEO',adm('GEO','Abkhazia'),'Principado da Abecásia (vassalo russo)'); corta('1840-1866','GEO',adm('GEO','Samegrelo-Zemo Svaneti').intersection(box(41,42,42.6,42.95)),'Principado da Mingrélia (vassalo russo)')
TUVA=o32('Uryankhay Republic',1912,'RUS'); corta('1840-1857','RUS',None,QI,fonte=['Qing']); corta('1858-1859','RUS',ohm('Qing',1859,'RUS'),QI); corta('1860-1863','RUS',ohm('Qing',1862,'RUS'),QI); corta('1864-1869','RUS',ohm('Qing',1865,'RUS'),IR); corta(T,'RUS',TUVA,QI)
corta('1858-1859','RUS',ohm('Qing',1859,'RUS').intersection(box(129,42,142,50)),'Região do Ussuri (condomínio russo-chinês)')
SAC=box(141.4,45.8,144.9,54.5); corta('1840-1867','RUS',None,'Japão (xogunato Tokugawa)',fonte=['Tokugawa Shogunate']); corta('1868-1869','RUS',None,'Império do Japão',fonte=['Empire of Japan']); corta('1840-1854','RUS',SAC,'Ainus'); corta('1855-1869','RUS',SAC,'Sacalina (indivisa entre Rússia e Japão)')
AC='UZB TKM TJK KGZ KAZ KAB'; SKZ=adm('KAZ','South Kazakhstan','Zhambyl'); ALM=adm('KAZ','Almaty','Almaty City'); QYZ=adm('KAZ','Qyzylorda'); TASH=adm('UZB','Tashkent')
BUK=f32('Emirado de Bukhara (protetorado russo)'); KHI=f32('Canato de Khiva (protetorado russo)'); KH0=ohm('Khanate of Khiva',1865); KOK=o33('Khanate of Kokand',1875); KO0=ohm('Khanate of Kokand',1850); BU0=ohm('Emirate of Bukhara',1850)
TUR_=ohm('Turkmen tribes',1855,'TKM','KAZ','UZB'); MERV=faixa((60.3,34),(60.3,38.2),(61.2,39.3),(62.5,39.6),(64.3,38.2),(65.5,37.6),(65.5,34))
corta(T,AC,None,IR); corta(T,AC,TUR_.intersection(box(50,34,67,44.6)),'Tribos turcomanas'); corta('1869','TKM',box(52,38.9,54.6,41.4),IR)     # Krasnovodsk, novembro de 1869
KOKG=unary_union([KOK,KO0]); JIZ=adm('UZB','Jizzakh').union(adm('TJK','Leninabad').intersection(box(67,38.5,69.4,40.1)) if 'Leninabad' in ADM['TJK'] else Polygon())
corta('1840-1863',AC,SKZ,'Canato de Kokand'); corta('1840-1852',AC,QYZ.intersection(box(64.2,40,69,46)),'Canato de Kokand'); corta('1840-1846',AC,QYZ.intersection(box(58,43,64.2,47)),'Baixo Syr Darya (disputado entre cazaques, Khiva e Kokand)')
corta('1840-1864',AC,TASH.union(adm('UZB','Sirdaryo')),'Canato de Kokand'); corta('1840-1865',AC,KO0,'Canato de Kokand'); corta('1866-1869',AC,KOK,'Canato de Kokand')
corta('1840-1867',AC,BU0,'Emirado de Bukhara',[IR,'Tribos turcomanas']); corta('1840-1865',AC,adm('UZB','Jizzakh'),'Emirado de Bukhara'); corta('1866-1867',AC,adm('UZB','Jizzakh'),IR); corta('1868-1869',AC,BUK,'Emirado de Bukhara')
corta(T,AC,KH0.union(KHI),'Canato de Khiva',[IR,'Tribos turcomanas'])
corta('1840-1846','KAZ',ALM,'Zhuz Sênior cazaque'); corta('1847-1853','KAZ',ALM.intersection(faixa((73,42),(73,44.9),(75.8,44.9),(76.6,44.1),(77.6,43.85),(79.0,43.75),(80.5,43.7),(80.5,42))),'Zhuz Sênior cazaque')    # ao sul do Ili; Kopal é de 1847, Verny de 1854
ZAI=ohm('Qing',1850,'KAZ').intersection(adm('KAZ','East Kazakhstan')); corta('1840-1863','KAZ',ZAI,QI)
NKG=adm('KGZ',*[x for x in ADM['KGZ'] if x and any(k in x for k in('Issyk','Ysyk','Chuy','Chüy','Naryn','Bishkek','Biskek'))]); corta('1840-1861','KGZ',NKG,'Quirguizes do norte (vale do Chu e Issyk-Kul)'); corta('1862-1869','KGZ',NKG,IR)
PAMO=adm('TJK','Gorno-Badakhshan').intersection(faixa((70.5,36.4),(70.5,38.6),(71.9,38.75),(72.6,38.4),(72.9,37.7),(73.0,37.2),(73.4,37.6),(74.0,37.5),(74.0,36.4))); PAME=adm('TJK','Gorno-Badakhshan').difference(PAMO)
KARD=NE['TJK'].intersection(faixa((69.85,38.55),(69.75,39.05),(70.6,39.45),(72.2,39.45),(72.2,38.75),(71.6,38.5),(71.35,37.95),(70.5,37.95),(70.1,37.6),(69.95,38.1)))
corta(T,'TJK',KARD,'Karategin e Darvaz (principados independentes)'); corta(T,'TJK',PAMO,'Shughnan, Rushan e Wakhan (principados do Pamir)'); corta(T,'TJK',PAME.difference(KARD),'Quirguizes do Pamir Oriental')
# --- Império Otomano, Pérsia, Arábia
fora(T,'IRQ SYR LBN ISR PSX JOR CYP CYN CNM',IO); fora(T,'IRN','Pérsia'); fora(T,'KWT','Kuwait'); fora(T,'BHR','Bahrein'); fora(T,'QAT','Catar'); fora(T,'ARE','Estados da Trégua (tratados com o Reino Unido)')
MSC='Mascate e Omã'; ADS=adm('YEM','`Adan','Abyan','Lahij','Shabwah','Hadramawt','Al Mahrah',"Al Dali'"); fora(T,'OMN','Mascate e Omã'); corta(T,'YEM',None,IO); corta(T,'YEM',ADS,'Sultanatos do Sul da Arábia'); corta(T,'YEM',box(44.8,12.6,45.15,12.9),'Áden (britânica)')
IMAM=NE['YEM'].difference(ADS).intersection(faixa((43.45,13.2),(43.55,14.3),(43.45,15.3),(43.35,16.2),(43.1,16.7),(43.2,17.6),(47,17.6),(47,13.0),(44.2,13.0))); corta('1840-1848','YEM',None,'Tihama (xarifes de Abu Arish)',[IO]); corta(T,'YEM',IMAM,'Imamato do Iêmen')
HEJ,ASI=o31('Kingdom of Hejaz',1919,'SAU'),o31('Emirate of Asir',1919,'SAU'); HASA=adm('SAU','Ash Sharqiyah').intersection(faixa((47,29.5),(47.2,25),(48.6,24.1),(50.0,23.5),(51.2,23.9),(51.7,24.7),(51,29.5)))
fora(T,'SAU','Tribos árabes'); NEG=cl('Emirate of Nejd',1848); SHA=cl('Emirate of Jabal Shammar',1840)
corta('1840','SAU',NEG.union(HASA),'Négede (ocupação egípcia; Khalid bin Saud)'); corta('1841-1869','SAU',NEG.union(HASA),'Emirado de Négede'); corta(T,'SAU',SHA,'Emirado de Jabal Shammar'); corta(T,'SAU',HEJ.union(ASI),IO); corta(T,'SAU',ASI.intersection(box(42.2,16.5,45,22)),'Emirado de Asir (Al Aidh)'); corta('1840-1848','SAU',adm('SAU','Jizan'),'Tihama (xarifes de Abu Arish)')
# --- Afeganistão e Índia
HER=adm('AFG','Hirat','Badghis'); KDH=adm('AFG','Kandahar','Hilmand','Zabul','Uruzgan','Farah','Nimroz'); TU1=adm('AFG','Balkh','Jawzjan','Sari Pul','Samangan'); TU2=adm('AFG','Kunduz','Takhar','Baghlan','Badakhshan','Faryab'); UZ='Canatos uzbeques e Badakhshan'
fora(T,'AFG','Afeganistão'); corta('1840-1841','AFG',None,'Afeganistão (Primeira Guerra Anglo-Afegã)'); corta('1842-1854','AFG',KDH,'Principado de Candaar'); corta('1840-1855','AFG',HER,'Emirado de Herat'); corta('1856','AFG',HER,'Herat (ocupação persa)'); corta('1857-1862','AFG',HER,'Emirado de Herat'); corta('1840-1848','AFG',TU1,UZ); corta('1840-1858','AFG',TU2,UZ); corta(T,'AFG',adm('AFG','Nuristan'),'Cafiristão')
SI1,SI2=cl('Sikh Empire',1840),cl('Sikh Empire',1847)
for t,n in(('1840-1857',COI),('1858-1869',RAJ)):
    corta(t,'IND PAK KAS BGD MMR',None,n)
corta(T,'IND',None,'Goa (Índia Portuguesa)',fonte=['Portuguese India']); corta('1840-1855','IND',None,'Reino de Awadh',fonte=['Awadh'])
corta('1840-1845','IND PAK KAS',SI1,'Império Sikh'); corta('1846-1848','IND PAK KAS',SI2,'Império Sikh'); corta('1840-1848','PAK',None,COI,fonte=['Bahawalpur State'])
corta('1840-1845','KAS IND PAK',box(72.5,31.95,80.5,37.2),'Império Sikh',[COI])   # Ladakh, Lahaul, Spiti e Baltistão eram dos Dogras, vassalos dos sikhs
corta('1840-1842','PAK',None,'Amirados do Sind (Talpur)',fonte=['Sind Sultanate']); corta(T,'PAK',o33('Khanate of Kalat',1874,'PAK'),'Canato de Kalat',[COI,RAJ,'Império Sikh']); corta(T,'PAK',o33('Emirate of Afghanistan',1890,'PAK'),'Áreas tribais pashtuns e Chitral')
corta(T,'PAK',box(60.5,24.8,66.2,30.2),'Kharan e Chagai (chefes balúchis)',[COI,RAJ])
fora(T,'BTN','Butão'); corta('1840','IND',ohm('Bhutan',1840,'IND'),'Butão'); corta('1840-1864','IND',NE['IND'].intersection(faixa((88.42,27.2),(88.45,26.85),(88.75,26.62),(89.3,26.52),(89.87,26.45),(89.9,26.75),(89.5,26.9),(88.9,27.35))),'Butão'); fora(T,'NPL','Nepal'); fora(T,'LKA','Ceilão')
AND_=box(92,10.4,94.5,14.5); NIC_=box(92,6.4,94.5,10.4); corta('1840-1857','IND',AND_,'Ilhas Andamão e Nicobar (povos indígenas)'); corta('1840-1868','IND',NIC_,'Ilhas Andamão e Nicobar (povos indígenas)')
# --- China, Coreia e Japão
fora(T,'CHN MNG TWN',QI); fora(T,'KOR PRK','Reino de Joseon')
RYU=ohm('Ryukyu Kingdom',1850,'JPN'); fora('1840-1867','JPN','Japão (xogunato Tokugawa)'); fora('1868-1869','JPN','Império do Japão'); corta(T,'JPN',RYU,'Reino de Ryukyu'); HOK=adm('JPN','Hokkaido') if 'Hokkaido' in ADM['JPN'] else adm('JPN','Hokkaidō'); corta('1840-1854','JPN',HOK,'Ezo (ainus; domínio Matsumae no sul)'); corta('1868','JPN',HOK.intersection(faixa((139,41),(141.3,41),(141.3,42.2),(140.5,42.35),(139.6,42.7),(139,42.7))),'Ezo (forças do antigo xogunato)')
fora(T,'HKG',QI); ILH=box(114.10,22.19,114.28,22.292); corta('1841','HKG',ILH,'Hong Kong (Primeira Guerra do Ópio)'); corta('1842-1859','HKG',ILH,'Hong Kong'); corta('1860-1869','HKG',box(114.10,22.19,114.28,22.335),'Hong Kong')
# --- Birmânia, Sião e Indochina
SHAN,KARN=adm('MMR','Shan'),adm('MMR','Kayah'); corta(T,'MMR',None,'Reino da Birmânia',fonte=['—','Qing','Rattanakosin Kingdom Mandala','Siam']); corta('1852','MMR',ohm('Company Raj',1853,'MMR').difference(ohm('Company Raj',1851,'MMR').buffer(.01)),'Pegu (ocupação britânica)')
corta(T,'MMR',SHAN,'Estados Shan',['Reino da Birmânia']); corta(T,'MMR',KARN,'Estados Karenni')
fora(T,'THA LAO','Sião'); KHMS=o33('Siam',1885,'KHM'); fora('1840','KHM','Camboja (província vietnamita de Trấn Tây)'); fora('1841-1862','KHM','Camboja (vassalo do Sião)'); fora('1863-1869','KHM','Camboja (protetorado francês)'); corta(T,'KHM',KHMS,'Sião')
CO1,CO2=ohm('French Cochinchina',1863,'VNM'),f32('Cochinchina'); JRA=ohm("J'rai",1850,'VNM'); COF='Cochinchina (ocupação francesa)'
fora(T,'VNM','Đại Nam (Vietnã)'); corta('1858-1859','VNM',Point(108.21,16.1).buffer(.1),'Tourane (ocupação franco-espanhola)'); corta('1859-1860','VNM',Point(106.69,10.77).buffer(.14),COF); corta('1861','VNM',CO1,COF); corta('1862-1866','VNM',CO1,'Cochinchina'); corta('1867-1869','VNM',CO2,'Cochinchina'); corta(T,'VNM',JRA,'Jarais (Reis do Fogo e da Água)')
# --- Malásia, Bornéu e Indonésia
MAL='Kedah, Perlis, Kelantan e Terengganu (tributários do Sião)'
corta('1840-1841','MYS SGP',box(99,0,105.5,8),'Kedah, Kelantan e Terengganu (tributários do Sião)'); corta('1842-1869','MYS SGP',box(99,0,105.5,8),MAL); STR=o33('Colony of the Straits Settlement',1885,'MYS','SGP')
for k,n in [('Johor','Sultanato de Johor'),('Pahang','Sultanato de Pahang'),('Perak','Sultanato de Perak'),('Negeri Sembilan','Negeri Sembilan')]: corta(T,'MYS',adm('MYS',k),n)
corta(T,'MYS',adm('MYS','Selangor','Kuala Lumpur','Putrajaya'),'Sultanato de Selangor'); corta('1840-1866','MYS SGP',STR.union(NE['SGP']),'Estabelecimentos dos Estreitos (Índia Britânica)'); corta('1867-1869','MYS SGP',STR.union(NE['SGP']),'Colônia dos Estreitos (britânica)')
corta(T,'MYS BRN',box(108,0,120,8),'Brunei'); corta('1841-1869','MYS BRN',None,'Raj de Sarawak',fonte=['Raj of Sarawak']); corta(T,'MYS',o33('North Borneo',1885,'MYS'),'Sultanato de Sulu')
fora(T,'IDN','Índias Orientais Holandesas'); fora(T,'TLS','Timor Português'); corta(T,'IDN',ohm('Portuguese Timor',1850,'IDN'),'Índias Orientais Holandesas'); corta('1840-1858','IDN',ohm('Portuguese Timor',1850,'IDN'),'Timor Português'); corta(T,'IDN',adm('IDN','Aceh'),'Sultanato de Aceh'); BAL=f32('Reinos de Bali (independentes)'); corta('1840-1848','IDN',adm('IDN','Bali'),'Reinos de Bali (independentes)'); corta('1849-1869','IDN',BAL,'Reinos de Bali (independentes)'); corta(T,'IDN',NE['IDN'].intersection(box(115.8,-9,116.77,-8.15)),'Reino de Lombok (Mataram)')
corta(T,'PHL',None,'Filipinas (Espanha)'); corta(T,'PHL',o33('Sultanate of Sulu',1875,'PHL'),'Sultanato de Sulu'); corta(T,'PHL',o33('Sultanate of Maguindanao',1890,'PHL').union(o33('Confederate States of Lanao',1890,'PHL')),'Maguindanao, Buayan e Lanao (sultanatos moros)')
# --- Pacífico
fora(T,'PNG','Povos papuas'); fora('1853-1869','NCL','Nova Caledônia (França)')
fora('1840','NZL','Nova Zelândia (parte de Nova Gales do Sul)'); fora('1841-1869','NZL','Nova Zelândia')
# --- América do Norte
TN=o32('Dominion of Newfoundland',1907,'CAN'); NCO='Nova Caledônia e Colúmbia (Cia. da Baía de Hudson)'; ORE='Oregon (ocupação conjunta do Reino Unido e dos Estados Unidos)'; NTE='Território do Noroeste (licença da Cia. da Baía de Hudson)'; RUP='Terra de Rupert (Cia. da Baía de Hudson)'
for f,n in {"Rupert's Land":RUP,'Red River Colony':'Colônia do Rio Vermelho (Assiniboia)','British Arctic Territories':'Territórios Árticos Britânicos','North-West Territories':NTE,'Province of Upper Canada':'Alto e Baixo Canadá (britânicos)','Province of Lower Canada':'Alto e Baixo Canadá (britânicos)','United Province of Canada':'Província do Canadá','Dominion of Canada':'Canadá','Colony of New Brunswick':'Nova Brunswick','Colony of Nova Scotia':'Nova Escócia','New Caledonia':NCO,'Columbia District':NCO,
 'Colony of British Columbia':'Colônia da Colúmbia Britânica','Colony of Vancouver Island':'Colônia da Ilha de Vancouver','Colony of the Queen Charlotte Islands':'Colônia das Ilhas da Rainha Carlota','Stickeen Territories':'Território de Stikine (britânico)','Russian America':'América Russa'}.items(): corta(T,'CAN',None,n,fonte=[f])
corta(T,'CAN',box(-142,48,-113.5,71),NTE,fonte=['—']); corta(T,'CAN',box(-113.5,40,-50,84),RUP,fonte=['—']); corta('1867-1869','CAN',box(-142,48,-113.5,71),NTE,['América Russa'])
corta(T,'CAN',TN,'Terra Nova'); corta(T,'CAN',box(-64.6,45.9,-61.9,47.15),'Ilha do Príncipe Eduardo',fonte=['Prince Edward Island Colony']); corta('1840-1845','CAN',None,ORE,fonte=['Columbia District']); corta('1869','CAN',None,'Governo Provisório do Rio Vermelho (Louis Riel)',['Colônia do Rio Vermelho (Assiniboia)'])
COM='Comancheria (comanches e kiowas)'; NUE='Faixa do Nueces e oeste do Texas (disputada por Texas e México)'; CONT=box(-125.5,24,-66,49.6)
corta('1840-1866','USA',box(-180,50,-129,72),'América Russa'); corta('1867-1869','USA',box(-180,50,-129,72),'Estados Unidos')
JOI=ohm('Joint Mexico-Texas Claim',1842,'USA'); TXR=ohm('Republic of Texas',1842,'USA'); COMF=ohm('Comancheria',1845,'USA'); MX0=ohm('Mexico',1844,'USA'); GAD=ohm('Mexico',1850,'USA')
corta(T,'USA',CONT,'Estados Unidos'); corta('1840-1845','USA',None,ORE,fonte=['Columbia District']); corta('1840-1841','USA',ohm('Colony of New Brunswick',1840,'USA'),'Aroostook e Madawaska (disputados por Estados Unidos e Reino Unido)')
corta('1840-1845','USA',MX0,'México'); corta('1846-1847','USA',MX0,'Alta Califórnia (ocupação americana)'); corta('1846','USA',MX0,'Alta Califórnia (guerra mexicano-americana)'); corta('1846-1847','USA',MX0.intersection(box(-109.05,31,-103,37)),'Novo México (ocupação americana)'); corta('1846-1847','USA',JOI.intersection(box(-109.1,31.9,-103.0,37)),'Novo México (ocupação americana)'); corta('1848-1853','USA',GAD,'México')
corta('1840-1844','USA',TXR,'República do Texas'); corta('1840-1845','USA',JOI,NUE); corta('1840-1845','USA',JOI.intersection(box(-109.1,31.9,-103.0,43)),'México'); corta('1840-1859','USA',COMF,COM)
SHO=ohm('Shoshone',1850,'USA'); corta('1840-1867','USA',SHO,'Shoshones'); corta('1851-1867','USA',ohm('Apsáalooke people',1855,'USA'),'Crows')
fora(T,'MEX','México'); YUC=ohm('Republic of Yucatán',1842,'MEX'); corta('1840','MEX',YUC,'Yucatán (rebelião federalista)'); corta('1841-1842 1846-1847','MEX',YUC,'República de Yucatán'); corta('1850-1869','MEX',ohm('Chan Santa Cruz',1860,'MEX'),'Chan Santa Cruz (maias cruzob)')
for a,n in dict(GTM='Guatemala',CRI='Costa Rica',NIC='Nicarágua',HND='Honduras').items(): fora(T,a,n)
fora('1840-1861','BLZ','Assentamento de Belize (britânico)'); fora('1862-1869','BLZ','Honduras Britânica'); corta('1848','GTM',ohm('Los Altos',1848,'GTM'),'Estado de Los Altos')
corta('1840-1843','NIC',ohm('Miskito Kingdom',1846,'NIC'),'Reino Mosquito'); corta('1844-1859','NIC HND',None,'Costa dos Mosquitos (protetorado britânico)',fonte=['Miskito Kingdom']); corta('1860-1869','NIC',ohm('Mosquito Reserve',1865,'NIC'),'Reserva Mosquita (autônoma, Nicarágua)'); corta('1852-1860','HND',box(-87.2,16.15,-85.6,16.65),'Ilhas da Baía (colônia britânica)')
# --- América do Sul
d33(T,'PER ECU COL PAN VEN GUY SUR BRA BOL PRY URY CHL ARG FLK')
CO_=[('1840-1857','República de Nova Granada'),('1858-1860','Confederação Granadina'),('1861-1869','Estados Unidos da Colômbia')]
for t,n in CO_: corta(t,'COL PAN BRA VEN ECU PER',None,n,['Estados Unidos da Colômbia']) if n[0]!='E' else None
corta('1840','PAN CRI',NE['PAN'],'Estado do Istmo (Panamá)'); BO0=ohm('Bolivia',1850,'BRA'); corta('1840-1866','BRA',BO0,'Bolívia')
corta('1840-1860','ARG',None,'Confederação Argentina',['Argentina']); corta('1852-1860','ARG',ohm('Buenos Aires State',1855,'ARG'),'Estado de Buenos Aires'); corta('1840-1864','ARG',adm('ARG','Misiones'),'Paraguai')
corta('1840-1841 1843-1846','ARG',adm('ARG','Corrientes'),'Corrientes (em guerra com Rosas)')
FUE=adm('ARG','Tierra del Fuego').union(NE['CHL'].intersection(box(-70.6,-55.7,-66,-52.7))); corta('1840-1842','CHL',adm('CHL','Magallanes y Antártica Chilena'),'Povos fueguinos (selknam, yámana e outros)')
# Povos indígenas que o mapa do app já mostra fora do domínio dos Estados: ficam como estão
import grid,time; _t0=time.time(); print('até povos indígenas',flush=True)
INDIG=['Barasano/Panenoá','Eduria (Taiwano)','Esse ejja','Harakbut','Juhup-Yuju/Yuhupdëh','Karapana/Muteamasa','Karijona','Kubéwa/Cubeo','Mashco Piro','Matsigenka','Miranha','Gran Chaco (qom, wichís, pilagás e outros povos)','Muina Murui / Murui-Muinanɨ','Nawa','Pacahuara','Tanimuka','Tinigua','Walimanai (Baniwa)','Yaminawá','Yine','kòréβahώ (korebaju/Koreguaje)','Povos indígenas','Território Indígena (cherokees, creeks, choctaws, chickasaws, seminoles e outros)','Aaniiih','Alawa','Alyawarre','Andegerebenha','Anmatyerre','Arapaho','Arikara','Arrernte','Assiniboines','Bilinara','Binbinga','Bora','Bularnu','Cayuse','Cheyennes','Chiricahua','Dakotas (santees)','Dangbon','Doolboong/Miriwoong',"Dyo'xaiya-o-Ivo'tsa (Okaina)",'Eyaq','Flathead','Féénemɨnaa','Garawa','Gunindiri','Gunwinggu','Gurindji','Havasupai','Hopis','Inikana/Kukama Kukamiria/Kokama','Inupiat','Iowa','Jaminjung','Jawoyn','Jicarilla','Jingili','Kalapuya','Kalispel','Kansa','Karangpurru','Kaytej','Kichwa del Río Napo','Kiowa','Klickitats','Kungarakany','Lakotas (tetons)','Luritja','Magüta (ticunas)','Mandan','Mangarayi','Mara','Mudburra','Nakotas (yanktonais)','Nakotas (yanktons)','Navajos','Nez Percés','Ngalakan','Ngalkbun','Ngandi','Ngandji','Ngan’giwumirri','Ngarinman','Ngarti','Nonuya','Ojíbuas','Omaha','Osages','Oto','Paiutes do norte','Paiutes do sul','Papago','Pawnees','Pima','Pintupi','Pitjantjatjara','Ponca','Povos aborígenes','Povos atabascanos','Pés-Pretos','Rembarnga','Spokane',"T'atsaot'ine",'Tenimo','Umatilla','Utes','Waanyi','Wagiman','Wakabunga','Wakaya','Walapai','Wambaya','Wangkangurru','Wardaman','Warlmanpa','Warlpiri','Warray','Warumungu','Wuningangk','Yakima','Yangman','Yankuntjatjara','Yanyuwa','Yavapai','Yihamwo (yaguas)','Yolngu','Yuma','Yurí','pʌʌsíʌhʌ (Andoque/Paasiaja)']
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
ESTADOS=['Colômbia','Estados Unidos da Colômbia','Peru','Bolívia','Brasil','Império do Brasil','Argentina','Equador','Venezuela','Estados Unidos','República de Nova Granada','Confederação Granadina','Confederação Argentina','Estado de Buenos Aires','México','República do Texas',ORE,NUE,'Alta Califórnia (ocupação americana)','Alta Califórnia (guerra mexicano-americana)','Novo México (ocupação americana)','América Russa','Nova Gales do Sul (britânica)','Austrália Meridional (britânica)','Queensland (britânica)','Austrália Ocidental (britânica)','Chile','Paraguai','Maynas, disputado (controlado pelo Peru)',NCO,NTE,RUP]
_sul={n for a in 'COL PER BOL BRA ARG ECU VEN CHL'.split() for n,_,_ in D33[1870][a]}   # a América do Sul já veio dividida de 1870
for y in ANOS:
    for n_,g_ in forma_app(y).items(): corta(y,'USA AUS CAN' if n_ in _sul else 'COL PER BOL BRA ARG ECU VEN USA AUS CHL CAN',g_,n_,ESTADOS)
exec(open('africa34.py').read())
