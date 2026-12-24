import re
t=open('../b64/zonas64.py').read()
def r(a,b,c=1):
    global t
    assert t.count(a)>=1,a; t=t.replace(a,b) if c==0 else t.replace(a,b,c)
r('1200-1224 (linha solta)','1175-1199 (linha solta)'); r('pontos64.txt','pontos65.txt',0); r('<=1224<=','<=1199<='); r('D[1224]','D[1199]'); r('nomes64.py','nomes65.py',0)
# França e Gales
r("'fl':FLA,'e':[('1200-1203','Império Angevino (João Sem Terra)'),('1204-1224','Guiena (Inglaterra)')]","'fl':[('1175-1190','Condado de Flandres (Filipe da Alsácia)'),('1191-1193','Condado de Flandres (Balduíno VIII)'),('1194-1199','Condado de Flandres (Balduíno IX)')],'e':[('1175-1188','Império Angevino (Henrique II)'),('1189-1198','Império Angevino (Ricardo Coração de Leão)'),('1199','Império Angevino (João Sem Terra)')]")
r("{'gw':'Gwynedd (Llywelyn, o Grande)','pw_':'Powys (Gwenwynwyn)','dh_':'Deheubarth (filhos de Rhys ap Gruffydd)'}","{'gw':'Gwynedd (Llywelyn, o Grande)','gd_':'Gwynedd do leste (Dafydd ab Owain)','gr_':[('1175-1189','Gwynedd do oeste (Rhodri ab Owain)'),('1190-1199','Gwynedd do oeste (filhos de Cynan)')],'pw_':[('1175-1194','Powys (Owain Cyfeiliog)'),('1195-1199','Powys (Gwenwynwyn)')],'pf_':[('1175-1190','Powys do norte (Gruffydd Maelor)'),('1191-1199','Powys do norte (filhos de Gruffydd Maelor)')],'dh_':[('1175-1196','Deheubarth (Rhys ap Gruffydd)'),('1197-1199','Deheubarth (filhos de Rhys ap Gruffydd)')]}")
# Rus e Polônia
i=t.index("GVN=[("); j=t.index("DKN='Galícia (Dmytro Dedko)'")
t=t[:i]+"""GVN='Galícia e Volínia (Romano, o Grande)'; LTI='Lituânia (duques independentes)'; GDL_=LTI; LRD.append(LTI)
CAJ='Polônia (Casimiro, o Justo)'; LES3='Cracóvia e Sandomierz (Leszek, o Branco)'; MIC='Cracóvia e Grande Polônia (Mieszko, o Velho)'; KRN=[('1175-1176 1198-1199',MIC),('1177-1193',CAJ),('1194-1197',LES3)]
SDN=[('1175-1176','Sandomierz (Casimiro, o Justo)'),('1177-1193',CAJ),('1194-1197',LES3),('1198-1199','Sandomierz e Mazóvia (Leszek, o Branco)')]; MZN='Mazóvia e Cujávia (Leszek, filho de Boleslau IV)'
GPN=[('1175-1176 1198-1199',MIC),('1177-1181','Grande Polônia (Odon e Mieszko, o Velho)'),('1182-1197','Grande Polônia (Mieszko, o Velho)')]; """+t[j:]
r("'pmr':[('1200-1206','Pomerélia (Sambor I)'),('1207-1219','Pomerélia (Mestwin I)'),('1220-1224','Pomerélia (Swantopolk II)')]","'ha_':[('1175-1186','Galícia (Yaroslav Osmomysl)'),('1187 1189-1198','Galícia (Vladimir II)')],'vo_':'Volínia (Romano, o Grande)','pmr':[('1175-1177','Pomerélia (Sobieslau I)'),('1178-1199','Pomerélia (Sambor I)')]")
i=t.index("'ga':[('1210',"); j=t.index("]",i); t=t[:i]+"'ga':'Galícia (ocupação húngara)'"+t[j+1:]
i=t.index("cada('liv',LIVD,{"); j=t.index('\n',i)
t=t[:i]+"cada('liv',LIVD,{'li':'Livônios','lv_':'Livônios','ko_':'Principado de Koknese','tl_':'Latgálios (Tālava e Autine)','je_':'Principado de Jersika','es_':'Estonianos (terras independentes)','sg':'Semigália (independente)'},P=.02,minkm2=100)"+t[j:]
# Hungria, Bálcãs
i=t.index("BUN=[("); j=t.index("BUL_=",i)
t=t[:i]+"BUN=[('1185-1195','Império Búlgaro (Pedro e Asen)'),('1196','Império Búlgaro (Pedro)'),('1197-1199','Império Búlgaro (Kaloyan)')]; "+t[j:]
r("'bo':'Banato da Bósnia'","'du_':'Principado da Dóclea (Miguel III)','bo':'Banato da Bósnia (Kulin)'")
r("'arb':'Principado de Arbanon','si':'Reino da Sicília (Manfredo)','bz':BIZL","'arb':'Principado de Arbanon','du_':'Principado da Dóclea (Miguel III)','si':'Reino da Sicília (Guilherme II)','bz':BIZ")
i=t.index("cada('mor'"); j=t.index('\n',i); t=t[:i]+t[j+1:]   # o Peloponeso é todo bizantino
r("BZN=[('1200-1203',BIZ),('1204-1224',NICE)]","BZN=BIZ")
# Oriente
i=t.index("KWA=[("); j=t.index("; KWG=",i); t=t[:i]+"KWA='Império Corásmio (Tekish)'"+t[j:]
i=t.index("GHU=[("); j=t.index("]; YLD=",i); t=t[:i]+"GHU='Império Ghúrida (Ghiyath e Muizz al-Din)'"+t[j+1:]
r("QKH=[('1200-1210','Kara Khitai (Liao Ocidental)'),('1211-1217','Kara Khitai (Kuchlug)')]","QKH='Kara Khitai (Liao Ocidental)'; SJI=[('1175-1190','Sultanato Seljúcida do Iraque (sob os eldiguzidas)'),('1191-1193','Sultanato Seljúcida do Iraque (Tughril III)')]; SSH='Khorasan (Sultan Shah)'; NIS='Emirado de Nishapur (Toghan-Shah)'; BVN='Mazandarão (bavandidas)'; BLK='Balkh (vassala dos Kara Khitai)'",1)
r("cada('cauc',W('AZE ARM'),{","cada('cauc',W('AZE ARM'),{'sj':SJI,")
r("cada('basra',NE['IRQ'],{","cada('basra',NE['IRQ'],{'sj':SJI,'sl':'Sultanato Aiúbida (Saladino)','mo_':'Mosul (zênguidas)','ea':'Sultanato Aiúbida (Al-Adil)',")
i=t.index("'as_':[('1200-1217'"); 
while "'as_':[('1200-1217'" in t:
    i=t.index("'as_':[('1200-1217'"); j=t.index("]",i); t=t[:i]+"'as_':'Sultanato Aiúbida (Al-Adil)'"+t[j+1:]
r("cada('tra',W('AFG TJK UZB KGZ TKM KAZ'),{","cada('tra',W('AFG TJK UZB KGZ TKM KAZ'),{'ss_':SSH,'ni_':NIS,'bk_':BLK,'og_':'Oguzes do Khorasan',")
r("cada('pers',NE['IRN'],{","cada('pers',NE['IRN'],{'sj':SJI,'ni_':NIS,'ss_':SSH,'ks_':'Sultanato Seljúcida de Kerman','sh_':'Cuzistão (afshares de Shumla)',"); r("'ok_':'Kerman (oguzes, shabankaras e salgúridas)'","'ok_':'Kerman (oguzes)'")
r("'al_':[('1204-1206','Antália (Aldobrandini)'),('1212-1215','Antália (revolta, com apoio de Chipre)')],","'da_':'Danismêndidas de Malatya','in_':'Amid (inálidas e nisânidas)','sd_':'Ani (xadádidas)','mo_':'Mosul (zênguidas)','zh_':'Alepo (zênguidas)','sl':'Sultanato Aiúbida (Saladino)',")
r("'cl':'Reino Armênio da Cilícia'","'cl':'Reino Armênio da Cilícia'")
# Índia
i=t.index("dict(gh=GHU,yl=YLD,kw=KWA,qb=["); j=t.index("]",i)
t=t[:i]+"dict(gh=GHU,gz='Reino Gaznévida (Lahore)',cm_='Reino Chahamana de Ajmer',gv_='Reino Gahadavala de Kannauj',rk_='Rashtrakutas de Badaun',jd_='Jadauns de Bayana',kc_='Kachchhapaghatas de Gwalior',bi_='Bihar (senhores locais)',kl_='Kalachuris de Kalyani',wc_='Chalukyas de Kalyani (Someshvara IV)',ve_='Chodas de Velanati',tc_='Telugu Chodas de Nellore'"+t[j+1:]
i=t.index("sn_=[("); j=t.index("]",i); t=t[:i]+"sn_='Reino dos Sena'"+t[j+1:]
i=t.index("lk=[("); j=t.index("]",i); t=t[:i]+"lk='Reino dos Sena'"+t[j+1:]
i=t.index("pd=[("); j=t.index("]",i); t=t[:i]+"pd='Reino Pandya (vassalo dos Chola)'"+t[j+1:]
r("pol(u(y,[MOG,","pol(u(y,['Reino Chahamana de Ajmer',MOG,")
# Magrebe e Iêmen
for q in("cada('tun',NE['TUN'],{","cada('fezzan',NE['LBY'],{"): r(q,q+"'qq_':'Trípoli e Gabès (Qaraqush)',")
t=t.replace("'gy_':'Ifríquia (Yahya ibn Ghaniya)'","'gy_':[('1175-1187','Banu Ghaniya (Ali ibn Ghaniya)'),('1188-1199','Ifríquia (Yahya ibn Ghaniya)')]")
i=t.index("'ay_':[("); j=t.index("]",i); t=t[:i]+"'ay_':[('1175-1180','Iêmen aiúbida (Turan-Shah)'),('1181-1196','Iêmen aiúbida (Tughtakin)'),('1197-1199','Iêmen aiúbida (Al-Muizz Ismail)')]"+t[j+1:]
r("'kh_':'Champa (ocupação khmer)'","'kh_':'Champa (ocupação khmer)'")
# África
i=t.index("poe('Reino do Grande Zimbábue'"); t=t[:i].rstrip()+"\npoe('Reino de Mapungubwe',T,MPG.intersection(W('ZWE BWA ZAF')),'OpenHistoricalMap: Kingdom of Mapungubwe',2)\n"
sobra=[l[:90] for l in t.split('\n') if re.search(r"'12[0-2]\d",l)]; print('ainda com anos de 1200-1224:',sobra)
open('zonas65.py','w').write(t)
