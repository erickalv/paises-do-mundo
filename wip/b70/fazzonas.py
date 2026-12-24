import re
t=open('../b69/zonas69.py').read()
def r(a,b,c=1):
    global t
    assert t.count(a)>=1,a; t=t.replace(a,b) if c==0 else t.replace(a,b,c)
def lista(ini,novo):
    """troca a lista [...] ou o texto '...' ou "..." que vem logo depois de `ini`"""
    global t
    i=t.find(ini)
    while i>=0 and t[i+len(ini)] not in '[\'"': i=t.find(ini,i+1)
    assert i>=0,ini
    k=i+len(ini); j=t.index({'[':']'}.get(t[k],t[k]),k+1); t=t[:k]+novo+t[j+1:]
r('1075-1099 (linha solta)','1050-1074 (linha solta)'); r('pontos69.txt','pontos70.txt',0); r('<=1099<=','<=1074<='); r('D[1099]','D[1074]'); r('nomes69.py','nomes70.py',0) if 'nomes69.py' in t else None
def poem(ini,mais):
    """acrescenta facções logo depois de `ini`"""
    r(ini,ini+mais)
# França e Gales
lista("'fl':","[('1050-1066','Condado de Flandres (Balduíno V)'),('1067-1069','Condado de Flandres (Balduíno VI)'),('1070','Condado de Flandres (Arnulfo III)'),('1071-1074','Condado de Flandres (Roberto I, o Frísio)')]")
lista("'nb_':","[('1050-1065','Ducado da Normandia (Guilherme, o Conquistador)'),('1066-1074','Normandia (Guilherme I da Inglaterra)')]")
lista("'me_':","[('1050','Condado do Maine (Hugo IV)'),('1060-1062','Condado do Maine (Herberto II)'),('1069-1072','Condado do Maine (revolta contra os normandos)')]")
lista("'aq_':","[('1050-1057','Ducado da Aquitânia (Guilherme VII)'),('1058-1074','Ducado da Aquitânia (Guilherme VIII)')],'ga_':[('1050-1051','Ducado da Gasconha (Bernardo Tumapaler)'),('1052-1057','Ducado da Gasconha (Guido Godofredo)')]")
AJ="[('1050-1059','Condado de Anjou (Godofredo Martel)'),('1060-1067','Condado de Anjou (Godofredo III)'),('1068-1074','Condado de Anjou (Fulco IV)')]"
r("'aj_':'Condado de Anjou (Fulco IV)','e':'Condado de Anjou (Fulco IV)'","'aj_':"+AJ+",'e':"+AJ); lista("BGS=","'Ducado da Borgonha (Roberto I)'")
GAL="País de Gales (Gruffydd ap Llywelyn)"
lista("'go_':",f"[('1050-1054','Gwynedd e Powys (Gruffydd ap Llywelyn)'),('1055-1062','{GAL}'),('1063-1074','Gwynedd e Powys (Bleddyn ap Cynfyn)')]")
r("'mg_':'Morgannwg e Gwent (reis galeses)','br_':'Brycheiniog'",f"'mg_':[('1050-1054','Morgannwg e Gwent (reis galeses)'),('1055-1062','{GAL}'),('1063-1074','Morgannwg e Gwent (reis galeses)')],'br_':[('1050-1054','Brycheiniog'),('1055-1062','{GAL}'),('1063-1074','Brycheiniog')]")
lista("'dh_':",f"[('1050-1054','Deheubarth (Gruffydd ap Rhydderch)'),('1055-1062','{GAL}'),('1063-1071','Deheubarth (Maredudd ab Owain)'),('1072-1074','Deheubarth (Rhys ab Owain)')]")
# Polônia e Rus
PL="[('1050-1057','Polônia (Casimiro I, o Restaurador)'),('1058-1074','Polônia (Boleslau II, o Generoso)')]"
lista("BO3=",PL); lista("BO4=",PL); lista("GPN=",PL)
KV="[('1050-1053','Rus de Kiev (Yaroslav, o Sábio)'),('1054-1067','Rus de Kiev (Iziaslav I)'),('1068','Rus de Kiev (Vseslav de Polotsk)'),('1069-1072','Rus de Kiev (Iziaslav I)'),('1073-1074','Rus de Kiev (Sviatoslav II)')]"
lista("'kv':",KV); r("'cg':'Chernigov e Novgorod-Severski'","'cg':'Terras de Sviatoslav (Chernigov, Murom e Riazã)','sm_':[('1054-1056','Smolensk (Vyacheslav Yaroslavich)'),('1057-1059','Smolensk (Igor Yaroslavich)'),('1060-1072','Smolensk (dividida entre os três irmãos)')]")
r("'vo_':'Volínia (Davi Igorevich)'","'vo_':'Volínia (Igor Yaroslavich)'"); r("'pk_':'Principado de Polotsk'","'pk_':[('1050-1068','Principado de Polotsk'),('1069-1070','Polotsk (filhos de Iziaslav I)'),('1071-1074','Principado de Polotsk')]")
r("CUM='Cumânia (confederação cumana)'","CUM='Cumânia (confederação cumana)'; PEC='Pechenegues, torques e cumanos (estepe)'; CUL=[('1050-1060',PEC),('1061-1074',CUM)]"); r("LRD=[GDL,RDN,CZA,GPM]","LRD=[GDL,RDN,CZA,GPM,'Pechenegues, torques e cumanos (estepe)']"); r("'cu':CUM,'kv'","'cu':CUL,'kv'")
i=t.index("cada('liv'"); t=t[:i]+t[i:].replace("{'li':'Livônios'","{'kv':"+KV+",'li':'Livônios'",1)
# Hungria e Bálcãs
lista("DCL=","'Dóclea (Mihailo)'"); lista("'cr_':","[('1050-1057','Reino da Croácia (Estêvão I)'),('1058-1074','Reino da Croácia (Petar Krešimir IV)')]")
# Oriente
SJ="[('1050-1062','Império Seljúcida (Tughril Beg)'),('1063-1071','Império Seljúcida (Alp Arslan)'),('1072-1074','Império Seljúcida (Malik Shah I)')]"
lista("SJI=",SJ); lista("SAN=","[('1050-1058','Khorasan (Chaghri Beg)'),('1059-1062','Khorasan (Alp Arslan)'),('1063-1071','Império Seljúcida (Alp Arslan)'),('1072-1074','Império Seljúcida (Malik Shah I)')]"); lista("KWA=",SJ); lista("MOS=","'Mosul (uqáilidas)'")
lista("'kk':","'Canato Caracânida Ocidental'")
poem("cada('cauc',W('AZE ARM'),{","'rw_':'Azerbaijão (rauádidas)','xg_':'Ganja e Dvin (xadádidas)',")
BU="'bu_':[('1050-1054','Emirado Búyida (al-Malik al-Rahim)'),('1055-1061','Fars (búyida Fulad Sutun)')],"
poem("cada('basra',NE['IRQ'],{",BU+"'bsi':'Bagdá (al-Basasiri, pelos fatímidas)',")
poem("cada('pers',NE['IRN'],{",BU+"'rw_':'Azerbaijão (rauádidas)','kk_':'Isfahan e Yazd (kakuyidas)','an_':'Kermanshah (anázidas)','sk_':'Fars (Fadluya, curdo shabankara)',")
i=t.index("cada('anat'"); j=t.index('\n',i); cab,a,fim=t[:i],t[i:j],t[j:]; t=a
poem("{'ck_':","'x','ro_':'Terras de Roussel de Bailleul','ka_':'Reino de Kars (Gagik-Abas)','ck_':"); t=t.replace("{'ck_':'x','ro_'","{'ro_'",1); a=t; t=cab+a+fim
# Índia, Ceilão, Vietnã, Birmânia, Magrebe e Iêmen
r("kv_='Varendra (chefes caivartas)'","kv_='Varendra (chefes caivartas)',ec_=[('1050-1060','Vengi (Rajaraja Narendra, aliado dos Chola)'),('1061-1074','Vengi (Vijayaditya VII)')]")
poem("cada('ceilao',NE['LKA'],{","'co_':'Império Chola',"); r("'ro_':'Rohana (príncipes locais)'","'ro_':[('1050-1054','Rohana (príncipes locais)'),('1055-1069','Rohana (Vijayabahu I)')]")
poem("cada('birm',","") ; r("{'pg_':'Reino de Pagan'","{'mn_':'Mons do baixo Irauádi (Thaton e Pegu)','pg_':'Reino de Pagan'")
lista("AVR=","[('1055-1059','Almorávidas (Abdallah ibn Yasin e Abu Bakr)'),('1060-1070','Império Almorávida (Abu Bakr ibn Umar)'),('1071-1074','Império Almorávida (Yusuf ibn Tashfin)')]")
lista("'hd_':",'"Reino Hamádida (Qal\'a dos Banu Hammad)"')
r("'zi_':'Reino Zirida (Mahdia)'","'zi_':[('1050-1056','Reino Zirida (Cairuão)'),('1057-1074','Reino Zirida (Mahdia)')],'mf_':'Fez (magrauas)','if_':'Tadla (Banu Ifran)','bg_':'Bargauatas (Tamesna)','sj_':'Sijilmassa (magrauas)','ag_':'Aghmat (magrauas)','su_':'Tribos do Sus'")
lista("'sy_':","[('1050-1066','Reino Sulayhida (Ali al-Sulayhi)'),('1067-1074','Reino Sulayhida (al-Mukarram Ahmad)')],'sn_':'Sanaa (chefes hamdanitas e imames zaiditas)','mn_':\"Áden (Banu Ma'n)\"")
r("'ce_':'Ceuta e Tânger (Suqut al-Barghawati e o filho)'","'ce_':[('1050-1060','Ceuta e Tânger (hamúdidas)'),('1061-1074','Ceuta e Tânger (Suqut al-Barghawati e o filho)')]"); r("'vv_':'Terras de Vsevolod (Pereiaslavl, Smolensk e Rostov)'","'vv_':[('1054-1072','Terras de Vsevolod (Pereiaslavl e Rostov)'),('1073-1074','Terras de Vsevolod (Pereiaslavl, Smolensk e Rostov)')]")
r("'cu':CUM,'sib_'","'cu':[('1050-1060','Quimaques, quipchaques e oguzes (estepe)'),('1061-1074',CUM)],'sib_'")   # a estepe cazaque antes dos cumanos
open('zonas70.py','w').write(t)
print('ainda com anos de 1075-1099:',[(n+1,l[:110],re.findall(r"'10(?:7[5-9]|[89]\d)[^']*','[^']*'",l)[:4]) for n,l in enumerate(t.split('\n')) if re.search(r"'10(7[5-9]|[89]\d)",l)])
