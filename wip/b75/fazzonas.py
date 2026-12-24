import re
t=open('../b74/zonas74.py').read()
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
r('950-974 (linha solta)','925-949 (linha solta)'); r('pontos74.txt','pontos75.txt',0); r('<=974<=','<=949<='); r('D[974]','D[949]')
# França e Gales
var('BGS=',"'Ducado da Borgonha (Hugo, o Negro)'")
C="cada('cem'"
fac(C,'fl',"'Condado de Flandres (Arnulfo I)'"); fac(C,'nb_',"[('925-926','Ducado da Normandia (Rollo)'),('927-941','Ducado da Normandia (Guilherme Espada Longa)'),('942-949','Ducado da Normandia (Ricardo I)')]")
fac(C,'me_',"[('925-932','Condado do Maine (Hugo I)'),('933-949','Condado do Maine (Hugo II)')]"); fac(C,'aq_',"[('925-927 932-934','Condado de Poitiers (Ebles Manzer)'),('928-931','Ducado da Aquitânia (Ebles Manzer)'),('935-949','Condado de Poitiers (Guilherme III)')]")
fac(C,'ga_',"'Ducado da Gasconha'"); AJ="[('925-941','Condado de Anjou (Fulco I)'),('942-949','Condado de Anjou (Fulco II)')]"; fac(C,'aj_',AJ); fac(C,'e',AJ)
mais('BGS,' if 0 else "'FRA').intersection(box(-3,43.0,6,51))","'co_':'Cotentin e Avranchin (colonos nórdicos)','au_':[('925','Ducado da Aquitânia (Guilherme II, o Moço)'),('926','Ducado da Aquitânia (Acfredo)')],")
HYW="[('925-941','Gwynedd e Powys (Idwal Foel)'),('942-949','Gales (Hywel Dda)')]"
C="cada('gales'"; fac(C,'go_',HYW); fac(C,'dh_',"[('925-941','Deheubarth (Hywel Dda)'),('942-949','Gales (Hywel Dda)')]")
# Polônia e Rus
for k in('BO3=','BO4=','GPN='): var(k,"'Polanos e outras tribos eslavas'")
KV="[('925-944','Rus de Kiev (Igor)'),('945-949','Rus de Kiev (Olga, regente de Sviatoslav)')]"
fac('LES_={','kv',KV); fac("cada('liv'",'kv',KV)
# Hungria e Bálcãs
var('BGZ=',"[('925-926','Império Búlgaro (Simeão I)'),('927-949','Império Búlgaro (Pedro I)')]")
fac('HUG={','cr_',"[('925-927','Reino da Croácia (Tomislav)'),('928-934','Reino da Croácia (Trpimir II)'),('935-944','Reino da Croácia (Krešimir I)'),('945-948','Reino da Croácia (Miroslav)'),('949','Reino da Croácia (Miguel Krešimir II)')]")
var('HUR=',"[('925-947','Principado da Hungria (Zoltán)'),('948-949','Principado da Hungria (Fajsz)')]")
mais('HUG={',"'zh_':'Zaclúmia (Miguel Višević)',")
# Oriente
AB="'Califado Abássida'"; BU="[('938-944','Cuzistão (búyida Ahmad)'),('945-949',\"Iraque (búyida Mu'izz al-Dawla)\")]"; BR="'Baçorá e Cuzistão (Baridis)'"
FK="[('934-948','Fars (búyida Imad al-Dawla)'),('949','Emirado Búyida (Adud al-Dawla)')]"; RY="'Ray e Isfahan (búyida Rukn al-Dawla)'"; TA="[('925-941','Tarum (salaridas)'),('942-949','Azerbaijão e Tarum (salaridas)')]"
AZ_="'sj_':'Azerbaijão (sajidas)','mf_':'Azerbaijão (Muflih e outros chefes)','dy_':'Azerbaijão (Daysam)',"
C="cada('basra'"; fac(C,'bu_',BU); mais(C,"'ab_':"+AB+",'br_':"+BR+",")
C="cada('pers'"; fac(C,'bu_',BU); fac(C,'fk_',FK); fac(C,'qw_',FK); fac(C,'ry_',RY); fac(C,'hm_',RY); fac(C,'tr_',TA)
fac(C,'zy_',"[('935-949','Pérsia do norte (ziarida Vushmgir)')]")
mais(C,AZ_+"'ab_':"+AB+",'br_':"+BR+",'mz_':'Pérsia central (ziarida Mardavij)','as_':'Pérsia do norte (Asfar ibn Shiruya)','mk_':'Gorgan (Makan ibn Kaki)','ad_':'Tabaristão (alidas)','hf_':'Tabaristão (al-Hasan ibn al-Fairuzan)',")
C="cada('cauc'"; fac(C,'tr_',TA); mais(C,AZ_)
C="cada('tra'"; fac(C,'gz',"'Gázni e Cabul (Lawiks)'")
C="cada('anat'"; fac(C,'al_',"'Alepo (Sayf al-Dawla)'"); fac(C,'tao_',"'Tao (príncipes bagrátidas)'")
mais(C,"'ab_':"+AB+",'ik_':'Egito (Ikhshídidas)','rq_':\"Síria (Ibn Ra'iq)\",'ml_':'Emirado de Melitene','er_':'Teodosiópolis (emirado de Kalikala)',")
# Índia, Vietnã, Magrebe e China
C="cada('india'"; fac(C,'ec_',"[('925-926','Vengi (Amma I)'),('927-928','Vengi (sucessão disputada)'),('929-933','Vengi (Yuddhamalla II)'),('934-944','Vengi (Bhima II)'),('945-949','Vengi (Amma II)')]"); fac(C,'wc_',"'Império Rashtrakuta'")
fac(C,'sk_',"[('925-940','Gujarat (dinastia Chavda)'),('941-949','Reino Solanki de Guzerate')]"); fac(C,'mu_',"'Emirado de Multan (Banu Munabbih)'"); fac(C,'pm',"[('925-947','Malwa (Paramaras, vassalos dos Rashtrakutas)'),('948-949','Malwa (Siyaka II, Paramara)')]")
fac("cada('vietna'",'ly',"[('925-929','Vietnã (Tĩnh Hải quân, clã Khúc)'),('930','Han do Sul'),('931-936','Vietnã (Dương Đình Nghệ)'),('937','Vietnã (Kiều Công Tiễn)'),('938-943','Vietnã (dinastia Ngô)'),('944-949','Vietnã (Dương Tam Kha)')]")
mais('MGR={',"'ha_':'Fez (al-Hasan al-Hajjam, idríssida)','ms_':'Fez (miknasas de Musa ibn Abi al-Afiya)','sl_':'Tlemcen (sulaimânidas)','ak_':'Ifríquia (revolta de Abu Yazid)',")
C="cada('china'"; r("['Han Posterior (Cinco Dinastias)','Zhou Posterior']","['Han Posterior (Cinco Dinastias)','Jin Posterior (Cinco Dinastias)','Tang Posterior (Cinco Dinastias)']"); fac(C,'qy_',"'Qingyuan (Liu Congxiao)'"); fac(C,'hn_',"'Reino de Chu (Ma)'")
fac(C,'st_',"[('925-936','Reino de Wu (Yang)'),('937-949','Tang do Sul')]"); mais(C,"'mn_':'Reino de Min','yn_':'Yin (Wang Yanzheng)','fu_':'Fuzhou (Li Renda)',")
open('zonas75.py','w').write(t)
print('ainda com anos de 950-974:',[(n+1,re.findall(r"'9(?:5\d|6\d|7[0-4])[^']*','[^']*'",l)[:6]) for n,l in enumerate(t.split('\n')) if re.search(r"'9(5\d|6\d|7[0-4])",l)])
