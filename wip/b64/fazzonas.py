import re
t=open('../b63/zonas63.py').read()
def r(a,b,c=1):
    global t
    assert t.count(a)>=1,a; t=t.replace(a,b) if c==0 else t.replace(a,b,c)
r('1225-1249 (linha solta)','1200-1224 (linha solta)'); r('pontos63.txt','pontos64.txt',0); r('<=1249<=','<=1224<='); r('D[1249]','D[1224]')
# França e Gales
r("'e':GUI}","'e':[('1200-1203','Império Angevino (João Sem Terra)'),('1204-1224','Guiena (Inglaterra)')]}")
r("{'gw':[('1225-1239','Gwynedd (Llywelyn, o Grande)'),('1240-1245','Gwynedd (Dafydd ap Llywelyn)'),('1246-1249','Gwynedd (Owain e Llywelyn ap Gruffudd)')]}","{'gw':'Gwynedd (Llywelyn, o Grande)','pw_':'Powys (Gwenwynwyn)','dh_':'Deheubarth (filhos de Rhys ap Gruffydd)'}")
# Rus, Polônia, Livônia
i=t.index("GVN=[("); j=t.index("DKN='Galícia (Dmytro Dedko)'")
t=t[:i]+"""GVN=[('1200-1204','Galícia e Volínia (Romano, o Grande)'),('1205','Galícia e Volínia (Daniel)'),('1206-1214','Volínia (príncipes em disputa)'),('1215-1224','Volínia (Daniel)')]; LTI='Lituânia (duques independentes)'; GDL_=LTI; LRD.append(LTI)
LSZ='Cracóvia e Sandomierz (Leszek, o Branco)'; MIE='Cracóvia e Grande Polônia (Mieszko, o Velho)'; KRN=[('1200-1201',MIE),('1202-1205','Cracóvia (Ladislau III)'),('1206-1209 1211-1224',LSZ),('1210','Cracóvia (Mieszko, duque de Ratibor)')]
SDN=[('1200-1204','Sandomierz e Mazóvia (Leszek, o Branco)'),('1205 1210','Sandomierz (Leszek, o Branco)'),('1206-1209 1211-1224',LSZ)]; MZN=[('1205-1224','Mazóvia e Cujávia (Conrado I)')]
GPN=[('1200-1201',MIE),('1202-1224','Grande Polônia (Ladislau III)')]; """+t[j:]
r("PRN=[('1225-1241','Prussianos (clãs independentes)'),('1242-1249','Prussianos (em revolta)')]; HOZL=[('1225-1241',IMG),('1242-1249',HOO)]","PRN='Prussianos (clãs independentes)'; HOZL=IMG")
r("'si_':[('1234-1237 1241-1243','Grande Polônia (duques da Silésia)'),('1238-1240','Grande Polônia (duques da Silésia)')],'kj':'Cujávia, Sieradz e Łęczyca (Casimiro I)','pmr':'Pomerélia (Swantopolk II)'","'kz_':'Kalisz (Ladislau Odonic)','pmr':[('1200-1206','Pomerélia (Sambor I)'),('1207-1219','Pomerélia (Mestwin I)'),('1220-1224','Pomerélia (Swantopolk II)')]")
r("'kv':[('1225-1239','Principado de Kiev'),('1240-1249','Principado de Kiev (vassalo da Horda)')]","'kv':'Principado de Kiev'")
r("'ga':'Galícia (André da Hungria)','gc':'Galícia (príncipes de Chernigov)'","'ga':[('1210','Galícia (ocupação húngara)'),('1214-1220','Reino da Galícia (Colomano da Hungria)')],'ig':'Galícia (príncipes Igorevich)','gd_':'Galícia (Daniel)','bo_':[('1212','Galícia (Mstislav, o Mudo)'),('1213','Galícia (Volodislav, o boiardo)')]")
i=t.index("LIV_=tem("); j=t.index("SUL_=IO")
t=t[:i]+"""LIVD=W('EST LVA').difference(box(21.6,57.8,23.35,59.1)).difference(box(20.8,56.2,22.9,57.8))   # sem Saaremaa nem os curônios (nomes64.py)
cada('liv',LIVD,{'li':[('1201','Bispado da Livônia (Riga)'),('1202-1224','Livônia (Bispado de Riga e Irmãos da Espada)')],'lv_':'Livônios','ko_':'Principado de Koknese','tl_':'Latgálios (Tālava e Autine)','je_':[('1200-1208','Principado de Jersika'),('1209-1224','Principado de Jersika (feudo do bispo de Riga)')],'es_':'Estonianos (terras independentes)','dk_':'Estônia (Dinamarca)','sg':'Semigália (independente)'},P=.02,minkm2=100)
"""+t[j:]
# Hungria, Sérvia, Grécia
BUY="[('1200-1206','Império Búlgaro (Kaloyan)'),('1207-1217','Império Búlgaro (Boril)'),('1218-1224','Império Búlgaro (João Asen II)')]"
r("HUG={","BUN="+BUY+"; BUL_=[q[1] for q in BUN]\nHUG={'bz':BIZ,"); r("'bu':'Império Búlgaro (João Asen II)'","'bu':BUN")
r("cada('hung',lambda y:(u(y,OTO,EUO)","cada('hung',lambda y:(u(y,[SRK,BIZ]+BUL_,'SRB').union(u(y,OTO,EUO))")
r("{'ac_':'Corinto (Acciaiuoli)','to':'Corinto (Carlo Tocco)','mv':'Monemvasia (arcontes gregos)','ac':[('1225-1228','Principado da Acaia (Godofredo I)'),('1229-1245','Principado da Acaia (Godofredo II)'),('1246-1249','Principado da Acaia (Guilherme II)')]}","{'bz':BIZ,'sg_':[('1203-1208','Corinto e Argólida (Leão Sgouros)'),('1209','Corinto (Teodoro do Épiro)')],'mv':[('1204-1208','Moreia (arcontes gregos)'),('1209-1224','Monemvasia (arcontes gregos)')],'ac':[('1205-1208','Principado da Acaia (Guilherme de Champlitte)'),('1209-1224','Principado da Acaia (Godofredo I)')]}")
i=t.index("NICE='Império de Niceia'"); j=t.index("cada('alb'")
t=t[:i]+"NICE='Império de Niceia'; EPM='Despotado do Épiro (Miguel I)'; EPT='Despotado do Épiro (Teodoro)'; BIZL=[('1200-1204',BIZ)]; BZN=[('1200-1203',BIZ),('1204-1224',NICE)]\n"+t[j:]
r("NICE,EPM,TSS,","NICE,EPM,EPT,"); r("'te':TSS,","'te':[('1205-1214',EPM),('1215-1224',EPT)],'vz':VEN,"); r("'ep':EPM,","")
r("cada('mor',lambda y:u(y,['Despotado da Moreia',","cada('mor',lambda y:u(y,['Despotado da Moreia','Principado da Acaia (Godofredo I)',")
# Oriente
r("KWA='Império Corásmio (Jalal al-Din)'","KWA=[('1200-1219','Império Corásmio (Muhammad II)'),('1220-1224','Império Corásmio (Jalal al-Din)')]; KWG='Império Corásmio (Ghiyath al-Din)'; ELD='Atabeis do Azerbaijão (eldiguzidas)'; AHM='Maragheh (ahmadilis)'; GHU=[('1200-1202','Império Ghúrida (Ghiyath e Muizz al-Din)'),('1203-1205','Império Ghúrida (Muizz al-Din)'),('1206-1214','Ghúridas de Firuzkuh e Bamiyan')]; YLD='Ghazni (Tajuddin Yildiz)'; NSR='Sistão (maliques nasridas)'")
r("cada('cauc',lambda y:u(y,[PER,AQ,ILK,IMG,GEO_],'AZE ARM IRN').intersection(box(43.5,33.2,50.7,43)),{","cada('cauc',W('AZE ARM'),{'ez':ELD,'am_':AHM,'kg_':KWG,")
r("'as_':'Aiúbidas da Jazira (Al-Ashraf Musa)','lu':[('1225-1233','Mosul (zênguidas)'),('1234-1249',\"Mosul (Badr al-Din Lu'lu' e filhos)\")]","'as_':'Aiúbidas da Jazira (Al-Ashraf Musa)','zs_':'Sinjar (zênguidas)','lu':'Mosul (zênguidas)'")
i=t.index("cada('afeg'"); j=t.index("CBN_=tem("); t=t[:i]+t[j:]
i=t.index("cada('badk'"); j=t.index("# --- Transoxiana"); t=t[:i]+t[j:]
i=t.index("cada('tra'"); j=t.index("# --- Pérsia: a conquista")
t=t[:i]+"""QKH=[('1200-1210','Kara Khitai (Liao Ocidental)'),('1211-1217','Kara Khitai (Kuchlug)')]
cada('tra',W('AFG TJK UZB KGZ TKM KAZ'),{'gh':GHU,'yl':YLD,'ns_':NSR,'kw':KWA,'ql':'Ghazni e Bamiyan (qarlughidas)','bdx':'Badakhshan (xás locais)','kk':'Canato Caracânida (vassalo dos Kara Khitai)','qi_':QKH,'ca_':'Carlucos (vassalos dos Kara Khitai)','na_':'Naimanes','cg':IMG,'cu':CUM,'sib_':'Povos da Sibéria (evenques, iacutos, samoiedos e outros)'},P=.04,minkm2=900)
"""+t[j:]
r("cada('pers',lambda y:u(y,[PER,AQ,HTI,ILK,IMG],'IRN'),{","cada('pers',NE['IRN'],{'ez':ELD,'am_':AHM,'kg_':KWG,'gh':GHU,'bv_':'Mazandarão (bavandidas)','ok_':'Kerman (oguzes, shabankaras e salgúridas)','ns_':NSR,'x':'Hormuz e Macrã (chefes locais)',")
r("{'ru':[('1225-1242','Sultanato de Rum'),('1243-1249','Sultanato de Rum (vassalo dos mongóis)')]","{'ru':'Sultanato de Rum','st_':'Saltúquidas de Erzurum','sa_':'Shah-Armens (Ahlat)','al_':[('1204-1206','Antália (Aldobrandini)'),('1212-1215','Antália (revolta, com apoio de Chipre)')]"); r("'cy':'Antália (Chipre)','bz':BIZL","'cy':'Antália (Chipre)','bz':BZN")
# Índia e Ceilão
r("dict(qb='Multan e Uch (Qabacha)'","dict(gh=GHU,yl=YLD,kw=KWA,qb=[('1200-1209 1217-1224','Multan e Uch (Qabacha)'),('1210-1216','Lahore, Multan e Uch (Qabacha)')]")
r("pd='Reino Pandya de Madurai'","pd=[('1200-1215','Reino Pandya (vassalo dos Chola)'),('1216-1224','Reino Pandya de Madurai')]"); r("lk='Sultanato de Lakhnauti (Bengala)'","lk=[('1204-1205','Lakhnauti (Bakhtiyar Khalji)'),('1206-1224','Sultanato de Lakhnauti (Bengala)')]"); r("sn_='Reino dos Sena (Vikrampur)'","sn_=[('1200-1203','Reino dos Sena'),('1204-1224','Reino dos Sena (Vikrampur)')]")
r("'mg':[('1225-1235','Reino de Polonnaruwa (Kalinga Magha)'),('1236-1249','Jaffna (Kalinga Magha)')]","'mg':'Reino de Polonnaruwa (Kalinga Magha)','pn_':'Reino de Polonnaruwa','ro_':'Rohana e Maya (chefes locais)'")
r("{'ly':'Đại Việt (dinastia Lý)'","{'kh_':'Champa (ocupação khmer)','ly':'Đại Việt (dinastia Lý)'")
# Magrebe, Iêmen, Toscana
for q in("cada('tun',NE['TUN'],{","'DZA').intersection(box(-3.2,29.2,9,38))),{","cada('fezzan',NE['LBY'],{"): r(q,q+"'gy_':'Ifríquia (Yahya ibn Ghaniya)',")
r("'ay_':'Iêmen aiúbida (Al-Masud Yusuf)'","'ay_':[('1200-1201','Iêmen aiúbida (Al-Muizz Ismail)'),('1202-1213','Iêmen aiúbida (An-Nasir Ayyub)'),('1214','Iêmen aiúbida (Al-Muzaffar Sulayman)'),('1215-1224','Iêmen aiúbida (Al-Masud Yusuf)')]")
r("{'s':SIE_,","{'al_':'Condado Aldobrandeschi','s':SIE_,")
# África
r("poe('Reino do Grande Zimbábue',T,","poe('Reino do Grande Zimbábue','1220-1224',"); 
i=t.index("poe('Reino de Mapungubwe'"); t=t[:i]+"for t_,g_ in(('1200-1219',MPG),('1220-1224',MPG.difference(GZI))): poe('Reino de Mapungubwe',t_,g_.intersection(W('ZWE BWA ZAF')),'OpenHistoricalMap: Kingdom of Mapungubwe',2)\n"
# nomes que ficam para trás sem uso
t=t.replace("NE['XXX']",'')
r("'as_':'Aiúbidas da Jazira (Al-Ashraf Musa)'","'as_':[('1200-1217','Sultanato Aiúbida (Al-Adil)'),('1218-1224','Aiúbidas da Jazira (Al-Ashraf Musa)')]",0); r("'ea':'Sultanato Aiúbida do Egito'","'ea':'Sultanato Aiúbida (Al-Adil)'")
open('zonas64.py','w').write(t)
