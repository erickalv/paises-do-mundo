import re
t=open('../b72/zonas72.py').read()
def r(a,b,c=1):
    global t
    assert t.count(a)>=1,a; t=t.replace(a,b) if c==0 else t.replace(a,b,c)
def fim(k):
    """onde acaba o texto entre aspas ou a lista que começa em k"""
    if t[k]=='[': return t.index(']',k)+1
    return t.index(t[k],k+1)+1
def fac(onde,chave,novo):
    """troca o nome da facção `chave` ('x' ou x=) na primeira ocorrência depois de `onde`"""
    global t
    i=t.index(onde)
    m=re.compile(r"(?:'%s':\s*|(?<![\w'])%s=)(?=['\"\[])"%(chave,chave)).search(t,i); assert m,(onde,chave)
    k=m.end(); t=t[:k]+novo+t[fim(k):]
def mais(onde,novo):
    """acrescenta facções no começo do dicionário (o primeiro '{' depois de `onde`)"""
    global t
    k=t.index('{',t.index(onde))+1; t=t[:k]+novo+t[k:]
def var(ini,novo):
    global t
    i=t.index(ini)+len(ini); t=t[:i]+novo+t[fim(i):]
r('1000-1024 (linha solta)','975-999 (linha solta)'); r('pontos72.txt','pontos73.txt',0); r('<=1024<=','<=999<='); r('D[1024]','D[999]')
T="975-999"
# França: a coroa dos carolíngios até maio de 987 (o nome da coroa vem de RFE_) e Gales
var('BGS=',"'Ducado da Borgonha (Henrique I)'")
r("cada('cem'","RFE_=[('975-986','Frância Ocidental'),('987-999',RFE)]\ncada('cem'")
C="cada('cem'"; i=t.index(C); j=t.index("'v':RFE",i); t=t[:j]+"'v':RFE_"+t[j+7:]; j=t.index('u(y,[RFE',i); t=t[:j]+"u(y,['Frância Ocidental',RFE"+t[j+8:]
fac(C,'fl',"[('975-986','Condado de Flandres (Arnulfo II)'),('987-999','Condado de Flandres (Balduíno IV)')]"); fac(C,'nb_',"[('975-995','Ducado da Normandia (Ricardo I)'),('996-999','Ducado da Normandia (Ricardo II)')]")
fac(C,'me_',"[('975-990','Condado do Maine (Hugo II)'),('991-999','Condado do Maine (Hugo III)')]"); fac(C,'aq_',"[('975-989','Ducado da Aquitânia (Guilherme IV)'),('990-999','Ducado da Aquitânia (Guilherme V)')]")
fac(C,'ga_',"[('975-995','Ducado da Gasconha (Guilherme Sanches)'),('996-999','Ducado da Gasconha (Bernardo Guilherme)')]")
AJ="[('975-986','Condado de Anjou (Godofredo I)'),('987-999','Condado de Anjou (Fulco III Nerra)')]"; fac(C,'aj_',AJ); fac(C,'e',AJ)
C="cada('gales'"; MA="('986-998','Gwynedd, Powys e Deheubarth (Maredudd ab Owain)')"
fac(C,'go_',"[('975-978','Gwynedd e Powys (Iago ab Idwal Foel)'),('979-984','Gwynedd e Powys (Hywel ab Ieuaf)'),('985','Gwynedd e Powys (Cadwallon ab Ieuaf)'),"+MA+",('999','Gwynedd (Cynan ap Hywel)')]")
fac(C,'dh_',"[('975-985','Deheubarth (Owain ap Hywel)'),"+MA+",('999','Deheubarth e Powys (herdeiros de Maredudd ab Owain)')]")
# Polônia, Rus e Livônia
PL="[('975-991','Polônia (Mieszko I)'),('992-999','Polônia (Boleslau I, o Bravo)')]"
for k in('BO3=','BO4=','GPN='): var(k,PL)
KV="[('975-977','Rus de Kiev (Yaropolk I)'),('978-999','Rus de Kiev (Vladimir I)')]"
fac('LES_={','kv',KV); fac("cada('liv'",'kv',KV)
r("LES_={","LES_={'be_':'Ducado da Boêmia','ln_':'Lendianos (cidades de Cherven)','hr_':'Croatas brancos (tribos locais)','ol_':'Drevlianos (Oleg Sviatoslavich)','pr_':'Principado de Polotsk (Rogvolod)',")
# Hungria e Bálcãs
r("BGZ=[('1000-1013','Império Búlgaro (Samuel)'),('1014','Império Búlgaro (Gavril Radomir)'),('1015-1017','Império Búlgaro (Ivan Vladislav)')]","BGZ=[('975-976','Bulgária ocidental (cometopuli)'),('977-996','Império Búlgaro (Romano e Samuel)'),('997-999','Império Búlgaro (Samuel)')]")
r("DCL='Dóclea (Jovan Vladimir)'","DCL=[('975-989','Dóclea (príncipes locais)'),('990-999','Dóclea (Jovan Vladimir)')]")
fac('HUG={','cr_',"[('975-996','Reino da Croácia (Estêvão Držislav)'),('997-999','Reino da Croácia (Svetoslav Suronja)')]"); fac('HUG={','dl_',"'Cidades da Dalmácia (bizantinas de nome)'")
var('HUR=',"[('975-996','Principado da Hungria (Géza)'),('997-999','Principado da Hungria (Estêvão I)')]")
# Oriente
BU="[('975-976','Iraque (búyida Izz al-Dawla)'),('977-982','Emirado Búyida (Adud al-Dawla)'),('983-986','Iraque (búyida Samsam al-Dawla)'),('987-988','Emirado Búyida (Sharaf al-Dawla)'),('989-997','Iraque e Cuzistão (búyida Baha al-Dawla)'),('998-999','Emirado Búyida (Baha al-Dawla)')]"
FK="[('975-982','Emirado Búyida (Adud al-Dawla)'),('983-988','Emirado Búyida (Sharaf al-Dawla)'),('989-997','Fars e Kerman (búyida Samsam al-Dawla)'),('998-999','Emirado Búyida (Baha al-Dawla)')]"
KZ="'kz_':'Cuzistão e Baçorá (búyida Taj al-Dawla)',"; HM="'hm_':'Mosul (hamdânidas)',"; SM="'sm_':'Império Samânida',"
C="cada('basra'"; fac(C,'bu_',BU); mais(C,KZ+HM)
C="cada('pers'"; fac(C,'bu_',BU); fac(C,'fk_',FK); fac(C,'qw_',FK); fac(C,'ry_',"[('975','Ray e Isfahan (búyida Rukn al-Dawla)'),('976-983',\"Ray e Isfahan (búyida Mu'ayyad al-Dawla)\"),('984-996','Ray e Jibal (búyida Fakhr al-Dawla)'),('997-999','Ray (búyida Majd al-Dawla)')]")
fac(C,'hm_',"[('975','Ray e Isfahan (búyida Rukn al-Dawla)'),('976-979','Hamadan (búyida Fakhr al-Dawla)'),('980-983',\"Ray e Isfahan (búyida Mu'ayyad al-Dawla)\"),('984-996','Ray e Jibal (búyida Fakhr al-Dawla)'),('997-999','Hamadan (búyidas)')]")
fac(C,'tr_',"[('975-980','Azerbaijão e Tarum (salaridas)'),('981-999','Tarum e Zanjan (salaridas)')]"); mais(C,KZ+SM)
C="cada('cauc'"; fac(C,'tr_',"[('975-980','Azerbaijão e Tarum (salaridas)'),('981-999','Tarum e Zanjan (salaridas)')]"); fac(C,'siu',"[('975-986','Principado de Siuni'),('987-999','Reino de Siuni (Kapan)')]")
fac(C,'xg_',"'Ganja (xadádidas)'"); fac(C,'ht_',"'Reino da Caquétia e Herécia'")
GZ="[('975-976','Gázni (Böritigin, governador turco)'),('977-996','Império Gaznévida (Sabuktigin)'),('997-999','Império Gaznévida')]"
var('KWA=',"[('975-994','Gurganj (mamúnidas)'),('995-999','Corásmia (Mamúnidas)')]")
C="cada('tra'"; mais(C,SM+"'af_':'Corásmia (afríguidas)','bt_':'Bust e Kandahar (emires turcos)','hs_':'Reino Xahi hindu (Punjab)',"); fac(C,'gz',GZ)
C="cada('anat'"; mais(C,"'tao_':'Tao (David III)','em_':'Emires do norte do lago Van','hm_':'Mosul (hamdânidas)','by_':"+BU+",'al_':[('975-976','Alepo (Carquia e Bakjur)'),('977-989','Alepo (hamdânidas)')],'bs_':'Anatólia (revolta de Bardas Esclero)','bp_':'Anatólia (revolta de Bardas Focas)',")
# Índia, Ceilão, Vietnã, Magrebe, Iêmen e China
C="cada('india'"; fac(C,'ec_',"[('975-998','Vengi (Jata Choda Bhima)'),('999','Vengi (Shaktivarman I, aliado dos Chola)')]"); fac(C,'pd',"[('975-993','Reino Pandya'),('994-999','Reino Pandya (vassalo dos Chola)')]")
r("dict(hs_=","dict(kj_='Bengala do norte e do oeste (Camboja-Palas)',hs_=")
C="cada('ceilao'"; fac(C,'ro_',"'Anuradhapura (Mahinda V, refugiado em Rohana)'"); mais(C,"'an_':'Reino de Anuradhapura',")
fac("cada('vietna'",'ly',"[('975-979','Đại Cồ Việt (dinastia Đinh)'),('980-999','Đại Việt (dinastia Lê anterior)')]")
r("MGR={","MGR={'mi_':'Sijilmassa (midráridas)','ft_':'Califado Fatímida',"); fac('MGR={','ag_',"[('975-990','Haouz (tribos masmudas)'),('991-999','Aghmat (magrauas)')]"); fac('MGR={','if_',"[('975-987','Tadla (tribos locais)'),('988-999','Tadla (Banu Ifran)')]")
C="IEM='Imamato"; fac(C,'nj_',"'Zabid (ziyádidas)'"); fac(C,'sn_',"[('975-996','Sanaa (iufíridas)'),('997-999','Sanaa (chefes hamdanitas e imames zaiditas)')]")
r("IEM='Imamato","cada('china',lambda y:u(y,tem('Dinastia Song'),'CHN'),{'st_':'Tang do Sul','wy_':'Reino de Wuyue','qy_':'Qingyuan (Chen Hongjin)','nh_':'Han do Norte'},P=.03,minkm2=300)\nIEM='Imamato")
open('zonas73.py','w').write(t)
print('ainda com anos de 1000-1024:',[(n+1,l[:80],re.findall(r"'10(?:[01]\d|2[0-4])[^']*','[^']*'",l)[:6]) for n,l in enumerate(t.split('\n')) if re.search(r"'10([01]\d|2[0-4])",l)])
