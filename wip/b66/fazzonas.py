import re
t=open('../b65/zonas65.py').read()
def r(a,b,c=1):
    global t
    assert t.count(a)>=1,a; t=t.replace(a,b) if c==0 else t.replace(a,b,c)
def troca(ini,fim,novo,c=0):
    """troca o trecho de `ini` até `fim` (sem ele)"""
    global t
    i=t.index(ini); n=0
    while i>=0:
        j=t.index(fim,i); t=t[:i]+novo+t[j:]; n+=1; i=t.find(ini,i+len(novo))
r('1175-1199 (linha solta)','1150-1174 (linha solta)'); r('pontos65.txt','pontos66.txt',0); r('<=1199<=','<=1174<='); r('D[1199]','D[1174]'); r('nomes65.py','nomes66.py',0)
# França e Gales
r("'fl':[('1175-1190','Condado de Flandres (Filipe da Alsácia)'),('1191-1193','Condado de Flandres (Balduíno VIII)'),('1194-1199','Condado de Flandres (Balduíno IX)')],'e':[('1175-1188','Império Angevino (Henrique II)'),('1189-1198','Império Angevino (Ricardo Coração de Leão)'),('1199','Império Angevino (João Sem Terra)')]","'fl':[('1150-1167','Condado de Flandres (Teodorico da Alsácia)'),('1168-1174','Condado de Flandres (Filipe da Alsácia)')],'e':[('1150-1151','Normandia e Anjou (casa de Anjou)'),('1152-1153','Normandia, Anjou e Aquitânia (Henrique Plantageneta)'),('1154-1174','Império Angevino (Henrique II)')]")
i=t.index("{'gw':'Gwynedd (Llywelyn, o Grande)'"); j=t.index("},P=",i)
t=t[:i]+"{'go_':'Gwynedd (Owain Gwynedd)','gx_':'Gwynedd (filhos de Owain Gwynedd)','gd_':'Gwynedd (Dafydd ab Owain)','pm_':'Powys (Madog ap Maredudd)','pw_':'Powys (Owain Cyfeiliog)','pf_':'Powys do norte (Gruffydd Maelor)','dh_':[('1150-1154','Deheubarth (filhos de Gruffydd ap Rhys)'),('1155-1174','Deheubarth (Rhys ap Gruffydd)')]"+t[j:]
# Rus e Polônia
i=t.index("CAJ='Polônia (Casimiro"); j=t.index("DKN='Galícia (Dmytro Dedko)'")
t=t[:i]+"""BO4='Polônia (Boleslau IV, o Crespo)'; KRN=[('1150-1172',BO4),('1173-1174','Cracóvia e Grande Polônia (Mieszko, o Velho)')]; MZN='Mazóvia e Cujávia (Leszek, filho de Boleslau IV)'
GPN=[('1150-1172','Grande Polônia (Mieszko, o Velho)'),('1173-1174','Cracóvia e Grande Polônia (Mieszko, o Velho)')]; SDN='Sandomierz (Casimiro, o Justo)'; """+t[j:]
r("LES_={'kr':KRN,","LES_={'b4':BO4,'hs':'Sandomierz (Henrique)','kr':KRN,")
troca("'ha_':[(","]","'ha_':[('1150-1152','Galícia (Volodymyrko)'),('1153-1174','Galícia (Yaroslav Osmomysl)')")
r("'vo_':'Volínia (Romano, o Grande)'","'vo_':[('1150-1169','Principado da Volínia'),('1170-1174','Volínia (Romano, o Grande)')]"); r("'pmr':[('1175-1177','Pomerélia (Sobieslau I)'),('1178-1199','Pomerélia (Sambor I)')]","'pmr':[('1150-1154','Pomerélia (duques locais)'),('1155-1174','Pomerélia (Sobieslau I)')]")
# Hungria e Bálcãs
i=t.index("BUN=[("); j=t.index("HUG={",i); t=t[:i]+"BUN=BIZ; BUL_=[]\n"+t[j:]
r("'bo':'Banato da Bósnia (Kulin)'","'bo':'Banato da Bósnia (Borić)'"); r("BIZL=[('1200-1204',BIZ)]; ","")
r("Reino da Sicília (Guilherme II)","Reino da Sicília (Guilherme I)",0)
r("'te':[('1205-1214',EPM),('1215-1224',EPT)],","")
# Oriente
r("KWA='Império Corásmio (Tekish)'","KWA=[('1150-1155','Corásmia (Atsiz)'),('1156-1171','Corásmia (Il-Arslan)'),('1172-1174','Império Corásmio (Tekish)')]")
r("GHU='Império Ghúrida (Ghiyath e Muizz al-Din)'","GHU=[('1150-1160','Reino Ghúrida (Ala al-Din Husayn)'),('1161-1162','Reino Ghúrida (Sayf al-Din)'),('1163-1174','Império Ghúrida (Ghiyath al-Din)')]; SAN='Grande Império Seljúcida (Sanjar)'; MHK='Khorasan (Mahmud Khan)'; HER_='Herat (emires turcos)'")
i=t.index("SJI=[("); j=t.index("BLK=",i)
t=t[:i]+"SJI=[('1150-1160','Sultanato Seljúcida do Iraque'),('1161-1174','Sultanato Seljúcida do Iraque (sob os eldiguzidas)')]; NIS='Emirado de Nishapur (Ai-Aba)'; BVN='Mazandarão (bavandidas)'; "+t[j:]
r("cada('basra',NE['IRQ'],{","cada('basra',NE['IRQ'],{'sj':SJI,") if "NE['IRQ'],{'sj'" not in t else None
r("{'ss_':SSH,'ni_':NIS,'bk_':BLK,'og_':'Oguzes do Khorasan',","{'sa_':SAN,'mh_':MHK,'he_':HER_,'gz':'Império Gaznévida','ni_':NIS,'bk_':BLK,'og_':'Oguzes do Khorasan',")
r("'ni_':NIS,'ss_':SSH,'ks_'","'ni_':NIS,'sa_':SAN,'mh_':MHK,'ai_':'Gorgan (Ai Taq, emir turco)','ks_'")
r("'zh_':'Alepo (zênguidas)'","'zh_':[('1150-1173','Império Zênguida (Nur al-Din)'),('1174','Alepo (zênguidas)')]"); r("'da_':'Danismêndidas de Malatya'","'da_':'Danismêndidas de Malatya','ds_':'Danismêndidas de Sivas','dk_':'Danismêndidas de Kayseri'")
# Índia e Ceilão
r("gz='Reino Gaznévida (Lahore)'","tm='Tomaras de Délhi',pl_='Reino Pala (Bihar)',gz='Império Gaznévida'"); r("wc_='Chalukyas de Kalyani (Someshvara IV)'","wc_='Império Chalukya de Kalyani'")
r("'pn_':'Reino de Polonnaruwa'","'pn_':[('1150-1152','Reino de Polonnaruwa (Gajabahu II)'),('1153-1174','Reino de Polonnaruwa (Parakramabahu I)')],'dk_':'Dakkhinadesa (Parakramabahu)'"); r("'ro_':'Rohana e Maya (chefes locais)'","'ro_':'Rohana (príncipes locais)'")
r("['Reino Chahamana de Ajmer',MOG","['Reino Chahamana de Ajmer','Tomaras de Délhi',MOG")
# Magrebe e Iêmen
r("cada('saara',","MGR={'hd_':'Reino Hamádida (Bugia)','kb_':'Túnis (Banu Khurasan)','sr_':'Ifríquia (tribos árabes e senhores locais)','rd_':'Gafsa (Banu al-Rand)','mt_':'Trípoli (Banu Matruh)','si':[('1150-1153','Reino da África (Rogério II da Sicília)'),('1154-1159','Reino da África (Guilherme I da Sicília)')]}\ncada('saara',")
GY="'gy_':[('1175-1187','Banu Ghaniya (Ali ibn Ghaniya)'),('1188-1199','Ifríquia (Yahya ibn Ghaniya)')]"
r("{"+GY,"{**MGR"); r(GY,"**MGR",0)
r("'ay_':[('1175-1180','Iêmen aiúbida (Turan-Shah)'),('1181-1196','Iêmen aiúbida (Tughtakin)'),('1197-1199','Iêmen aiúbida (Al-Muizz Ismail)')]","'hm_':'Sanaa (hamdânidas)','zr_':'Áden (zuráyidas)','nj_':'Zabid (najáhidas)','md_':'Zabid (mahdidas)','ay_':'Iêmen aiúbida (Turan-Shah)'")
sobra=[l[:120] for l in t.split('\n') if re.search(r"'11(7[5-9]|[89]\d)|SSH",l)]; print('ainda com anos de 1175-1199:',sobra)
open('zonas66.py','w').write(t)
