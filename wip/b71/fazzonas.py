import re
t=open('../b70/zonas70.py').read()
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
r('1050-1074 (linha solta)','1025-1049 (linha solta)'); r('pontos70.txt','pontos71.txt',0); r('<=1074<=','<=1049<='); r('D[1074]','D[1049]'); r('nomes70.py','nomes71.py',0) if 'nomes70.py' in t else None
def poem(ini,mais):
    """acrescenta facções logo depois de `ini`"""
    r(ini,ini+mais)
# França e Gales
lista("'fl':","[('1025-1034','Condado de Flandres (Balduíno IV)'),('1035-1049','Condado de Flandres (Balduíno V)')]")
lista("'nb_':","[('1025','Ducado da Normandia (Ricardo II)'),('1026','Ducado da Normandia (Ricardo III)'),('1027-1034','Ducado da Normandia (Roberto I)'),('1035-1049','Ducado da Normandia (Guilherme, o Conquistador)')]")
lista("'me_':","[('1025-1034','Condado do Maine (Herberto I)'),('1035-1049','Condado do Maine (Hugo IV)')]")
lista("'aq_':","[('1025-1029','Ducado da Aquitânia (Guilherme V)'),('1030-1037','Ducado da Aquitânia (Guilherme VI)'),('1038','Ducado da Aquitânia (Odo)'),('1039-1049','Ducado da Aquitânia (Guilherme VII)')]")
lista("'ga_':","[('1025-1031','Ducado da Gasconha (Sancho VI Guilherme)'),('1032-1038','Ducado da Gasconha (Odo)'),('1039-1049','Ducado da Gasconha (Bernardo Tumapaler)')]")
AJ="[('1025-1039','Condado de Anjou (Fulco III Nerra)'),('1040-1049','Condado de Anjou (Godofredo Martel)')]"
lista("'aj_':",AJ); i=t.index("'aj_':"); j=t.index('\n',i); l=t[i:j]; k=l.index("'e':["); m=l.index(']',k); t=t[:i]+l[:k]+"'e':"+AJ+l[m+1:]+t[j:]
r("BGS='Ducado da Borgonha (Roberto I)'","BGS=[('1025-1031','Ducado da Borgonha (Henrique Capeto)'),('1032-1049','Ducado da Borgonha (Roberto I)')]")
lista("'go_':","[('1025-1038','Gwynedd e Powys (Iago ab Idwal)'),('1039-1049','Gwynedd e Powys (Gruffydd ap Llywelyn)')]")
lista("'mg_':","'Morgannwg e Gwent (reis galeses)'"); lista("'br_':[('1050","'") if 0 else None
i=t.index("cada('gales'"); j=t.index('\n',i); l=t[i:j]; k=l.index("'br_':["); m=l.index(']',k); l=l[:k]+"'br_':'Brycheiniog'"+l[m+1:]; t=t[:i]+l+t[j:]
lista("'dh_':","[('1025-1032','Deheubarth e Powys (Rhydderch ab Iestyn)'),('1033-1043','Deheubarth (Hywel ab Edwin)'),('1044-1046','Deheubarth (Gruffydd ap Llywelyn)'),('1047-1049','Deheubarth (Gruffydd ap Rhydderch)')]")
# Polônia e Rus
PL="[('1025-1030','Reino da Polônia (Miecislau II)'),('1031','Polônia (Bezprym)'),('1032','Polônia (dividida entre Miecislau II, Otão e Dietrich)'),('1033','Polônia (Miecislau II)'),('1034-1038','Polônia (crise dinástica e revolta pagã)'),('1039-1049','Polônia (Casimiro I, o Restaurador)')]"
lista("BO3=",PL); lista("BO4=",PL); lista("GPN=",PL)
KV="'Rus de Kiev (Yaroslav, o Sábio)'"
r("LES_={","LES_={'mc_':'Mazóvia (Miecław)',"); r("'cg':'Terras de Sviatoslav (Chernigov, Murom e Riazã)'","'cg':'Principado de Chernigov (Mstislav)'")
i=t.index("LES_={"); j=t.index('\n',i); l=t[i:j]; k=l.index("'kv':["); m=l.index(']',k); l=l[:k]+"'kv':"+KV+l[m+1:]; k=l.index("'pk_':["); m=l.index(']',k); l=l[:k]+"'pk_':'Principado de Polotsk'"+l[m+1:]; t=t[:i]+l+t[j:]
i=t.index("cada('liv'"); j=t.index('\n',i); l=t[i:j]; k=l.index("'kv':["); m=l.index(']',k); t=t[:i]+l[:k]+"'kv':"+KV+l[m+1:]+t[j:]
r("PEC='Pechenegues, torques e cumanos (estepe)'; CUL=[('1050-1060',PEC),('1061-1074',CUM)]","PEC='Pechenegues e torques (estepe)'; CUL=PEC"); r("LRD=[GDL,RDN,CZA,GPM,'Pechenegues, torques e cumanos (estepe)']","LRD=[GDL,RDN,CZA,GPM,'Pechenegues e torques (estepe)']")
# Hungria e Bálcãs
r("DCL='Dóclea (Mihailo)'","DCL=[('1040-1042','Dóclea (Estêvão Vojislav)'),('1043-1049','Dóclea (Mihailo e os irmãos)')]"); lista("'cr_':","[('1025-1029','Reino da Croácia (Krešimir III)'),('1030-1049','Reino da Croácia (Estêvão I)')]")
r("HUG={","HUG={'pd_':'Bulgária (revolta de Pedro Delyan)',"); i=t.index("cada('alb'"); t=t[:i]+t[i:].replace("{'se':SRK","{'pd_':'Bulgária (revolta de Pedro Delyan)','se':SRK",1)
# Oriente
SJ="'Império Seljúcida (Tughril Beg)'"
lista("SJI=",SJ); lista("SAN=","'Khorasan (Chaghri Beg)'")
lista("KWA=","[('1025-1033','Corásmia (Altuntash e filhos, vassalos de Gázni)'),('1034-1040','Corásmia (Harun e Ismail)'),('1041-1042','Corásmia (Shah Malik de Jand)'),('1043-1049','Império Seljúcida (Tughril Beg)')]")
ARM="'arm_':'Reino da Armênia (Ani)','bz':BIZ,"
poem("cada('cauc',W('AZE ARM'),{",ARM+"'tr_':'Tarum e Zanjan (salaridas)',")
BU="[('1025-1043','Emirado Búyida do Iraque (Jalal al-Dawla)'),('1044-1047','Emirado Búyida (Abu Kalijar)'),('1048-1049','Emirado Búyida (al-Malik al-Rahim)')]"
i=t.index("cada('basra'"); t=t[:i]+re.sub(r"'bu_':\[[^]]*\]",lambda m:"'bu_':"+BU,t[i:],count=2)
r("'kk_':'Isfahan e Yazd (kakuyidas)'","'kk_':[('1025-1046','Isfahan e Hamadan (kakuyidas)'),('1047-1049','Isfahan e Yazd (kakuyidas)')],'fk_':'Fars e Cuzistão (búyida Abu Kalijar)','qw_':'Kerman (búyida Qawam al-Dawla)','ry_':'Ray (búyida Majd al-Dawla)','tr_':'Tarum e Zanjan (salaridas)','zy_':'Gorgan e Tabaristão (ziáridas)','gz':'Império Gaznévida'")
r("'kk':'Canato Caracânida Ocidental'","'kc_':'Canato Caracânida','kk':[('1025-1033','Transoxiana (Ali-Tigin, caracânida)'),('1034-1039','Transoxiana (filhos de Ali-Tigin)'),('1040-1041','Transoxiana (Böritigin, caracânida)'),('1042-1049','Canato Caracânida Ocidental')]")
r("'cu':[('1050-1060','Quimaques, quipchaques e oguzes (estepe)'),('1061-1074',CUM)],'sib_'","'cu':'Quimaques, quipchaques e oguzes (estepe)','sib_'")
i=t.index("cada('anat'"); t=t[:i]+t[i:].replace("{'ro_'","{'arm_':'Reino da Armênia (Ani)','nu_':'Harã e Edessa (numáiridas)','ro_'",1)
# Índia, Ceilão, Magrebe e Iêmen
r("ec_=[('1050-1060','Vengi (Rajaraja Narendra, aliado dos Chola)'),('1061-1074','Vengi (Vijayaditya VII)')]","ec_='Vengi (Rajaraja Narendra, aliado dos Chola)',gp_='Reino Gurjara-Pratihara (Kannauj)',ca_='Vanga (dinastia Chandra)',hb_='Mansura (habáridas)'")
r("'ro_':[('1050-1054','Rohana (príncipes locais)'),('1055-1069','Rohana (Vijayabahu I)')]","'ro_':'Rohana (príncipes locais)'")
i=t.index("'zi_':["); j=t.index(']',i); t=t[:i]+"'zi_':'Reino Zirida (Cairuão)'"+t[j+1:]
i=t.index("'ce_':["); j=t.index(']',i); t=t[:i]+"'ce_':'Ceuta e Tânger (hamúdidas)'"+t[j+1:]
i=t.index("'sy_':["); j=t.index(']',i); t=t[:i]+"'sy_':'Reino Sulayhida (Ali al-Sulayhi)'"+t[j+1:]
i=t.index("cada('alb'"); j=t.index('\n',i); t=t[:j+1]+'''DBU=lambda y:u(y,[BIZ,IO],'BGR MKD KOS GRC ALB').difference(box(19.2,39.6,20.95,42.4).intersection(W('ALB MKD KOS'))).intersection(box(20,37.5,28.7,44.3))   # Bulgária, Macedônia e norte da Grécia
cada('bulg',DBU,{'pd_':'Bulgária (revolta de Pedro Delyan)','bz':BIZ},P=.02,minkm2=60)
'''+t[j+1:]
open('zonas71.py','w').write(t)
print('ainda com anos de 1050-1074:',[(n+1,l[:110],re.findall(r"'10(?:[56]\d|7[0-4])[^']*','[^']*'",l)[:4]) for n,l in enumerate(t.split('\n')) if re.search(r"'10([56]\d|7[0-4])",l)])
