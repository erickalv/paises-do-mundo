import re
t=open('../b73/zonas73.py').read()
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
r('975-999 (linha solta)','950-974 (linha solta)'); r('pontos73.txt','pontos74.txt',0); r('<=999<=','<=974<='); r('D[999]','D[974]')
T="950-974"
# França e Gales
var('BGS=',"[('950-951','Ducado da Borgonha (Hugo, o Negro)'),('952-955','Ducado da Borgonha (Gilberto de Chalon)'),('956-964','Ducado da Borgonha (Oto)'),('965-974','Ducado da Borgonha (Henrique I)')]")
r("RFE_=[('975-986','Frância Ocidental'),('987-999',RFE)]","RFE_='Frância Ocidental'")
C="cada('cem'"
fac(C,'fl',"[('950-964','Condado de Flandres (Arnulfo I)'),('965-974','Condado de Flandres (Arnulfo II)')]"); fac(C,'nb_',"'Ducado da Normandia (Ricardo I)'")
fac(C,'me_',"[('950','Condado do Maine (Hugo I)'),('951-974','Condado do Maine (Hugo II)')]"); fac(C,'aq_',"[('950-958','Condado de Poitiers (Guilherme III)'),('959-962','Ducado da Aquitânia (Guilherme III)'),('963-974','Ducado da Aquitânia (Guilherme IV)')]")
fac(C,'ga_',"[('950-954','Ducado da Gasconha'),('955-960','Ducado da Gasconha (Sancho V)'),('961-974','Ducado da Gasconha (Guilherme Sanches)')]")
AJ="[('950-959','Condado de Anjou (Fulco II)'),('960-974','Condado de Anjou (Godofredo I)')]"; fac(C,'aj_',AJ); fac(C,'e',AJ)
C="cada('gales'"; fac(C,'go_',"[('950-968','Gwynedd e Powys (Iago e Ieuaf ab Idwal)'),('969-974','Gwynedd e Powys (Iago ab Idwal Foel)')]"); fac(C,'dh_',"'Deheubarth (Owain ap Hywel)'")
# Polônia e Rus
PL="[('950-959','Polanos e outras tribos eslavas'),('960-974','Polônia (Mieszko I)')]"
for k in('BO3=','BO4=','GPN='): var(k,PL)
KV="[('950-961','Rus de Kiev (Olga, regente de Sviatoslav)'),('962-971','Rus de Kiev (Sviatoslav I)'),('972-974','Rus de Kiev (Yaropolk I)')]"
fac('LES_={','kv',KV); fac("cada('liv'",'kv',KV); mais('LES_={',"'vs_':'Vistulanos',")
# Hungria e Bálcãs
var('BGZ=',"[('950-968','Império Búlgaro (Pedro I)'),('969-970','Império Búlgaro (Bóris II)'),('971-974','Bulgária ocidental (cometopuli)')]")
var('DCL=',"'Dóclea (príncipes locais)'"); fac('HUG={','cr_',"[('950-968','Reino da Croácia (Miguel Krešimir II)'),('969-974','Reino da Croácia (Estêvão Držislav)')]")
var('HUR=',"[('950-954','Principado da Hungria (Fajsz)'),('955-971','Principado da Hungria (Taksony)'),('972-974','Principado da Hungria (Géza)')]")
mais('HUG={',"'se_':'Principado da Sérvia (Časlav)','rs_':'Ráscia (chefes sérvios)',"); mais("cada('bulg'","'rb_':'Bulgária (Bóris II, sob Sviatoslav de Kiev)',")
# Oriente
BU="[('950-966',\"Iraque (búyida Mu'izz al-Dawla)\"),('967-974','Iraque (búyida Izz al-Dawla)')]"; FK="'Emirado Búyida (Adud al-Dawla)'"; RY="'Ray e Isfahan (búyida Rukn al-Dawla)'"
TR="'Azerbaijão e Tarum (salaridas)'"; AR="'Reino da Armênia (Ani)'"
C="cada('basra'"; fac(C,'bu_',BU)
C="cada('pers'"; fac(C,'bu_',BU); fac(C,'fk_',FK); fac(C,'qw_',FK); fac(C,'ry_',RY); fac(C,'hm_',RY); fac(C,'tr_',TR); mais(C,"'il_':'Kerman (Banu Ilyas)',")
C="cada('cauc'"; fac(C,'tr_',TR); fac(C,'siu',"'Principado de Siuni'")
var('KWA=',"'Corásmia (afríguidas)'")
C="cada('tra'"; fac(C,'gz',"[('950-961','Gázni e Cabul (Lawiks)'),('962','Gázni (Alp-Tegin)'),('963-965','Gázni (Abu Ishaq Ibrahim)'),('966-974','Gázni (Bilgetegin)')]")
AL="[('950-966','Alepo (Sayf al-Dawla)'),('967',\"Alepo (Sa'd al-Dawla)\"),('968-974','Alepo (Carquia e Bakjur)')]"
C="cada('anat'"; fac(C,'by_',"'Iraque (búyida Izz al-Dawla)'"); fac(C,'al_',AL); fac(C,'tao_',"[('950-960','Tao (Adarnase V)'),('961-965','Tao (Bagrat III)'),('966-974','Tao (David III)')]"); fac(C,'ka_',"'Reino de Kars (Mushegh)'")
mais(C,"'ts_':'Tarso (emirado da fronteira)','ta_':'Principado de Taron',")
# Índia, Ceilão, Vietnã, Magrebe e China
C="cada('india'"; fac(C,'ec_',"[('950-969','Vengi (Amma II)'),('970-972','Vengi (Danarnava)'),('973-974','Vengi (Jata Choda Bhima)')]"); fac(C,'pd',"'Reino Pandya'"); fac(C,'wc_',"[('950-972','Império Rashtrakuta'),('973-974','Império Chalukya de Kalyani')]")
fac(C,'mu_',"[('950-958','Emirado de Multan (Banu Munabbih)'),('959-974','Emirado de Multan (ismaelitas)')]"); fac(C,'pm',"[('950-971','Malwa (Siyaka II, Paramara)'),('972-974','Reino Paramara de Malwa')]")
fac("cada('vietna'",'ly',"[('950-964','Vietnã (dinastia Ngô)'),('965-967','Vietnã (doze senhores da guerra)'),('968-974','Đại Cồ Việt (dinastia Đinh)')]")
mais('MGR={',"'id_':'Rif (idríssidas)','fz_':'Fez (zenetas aliados de Córdoba)','yl_':'Tlemcen e Mascara (Banu Ifran)',"); fac('MGR={','if_',"'Tadla (tribos locais)'"); fac('MGR={','ag_',"'Haouz (tribos masmudas)'")
C="IEM='Imamato"; fac(C,'sn_',"'Sanaa (iufíridas)'")
C="cada('china'"; r("tem('Dinastia Song')","tem('Dinastia Song')+['Han Posterior (Cinco Dinastias)','Zhou Posterior']"); fac(C,'qy_',"[('950-962','Qingyuan (Liu Congxiao)'),('963-974','Qingyuan (Chen Hongjin)')]")
mais(C,"'sh_':'Shu Posterior','jn_':'Jingnan (Nanping)','hn_':[('950','Reino de Chu (Ma)'),('951','Tang do Sul'),('952-962','Hunan (governantes locais do antigo Chu)')],'sh2_':'Han do Sul','li_':LIA,")
open('zonas74.py','w').write(t)
print('ainda com anos de 975-999:',[(n+1,l[:80],re.findall(r"'9(?:7[5-9]|[89]\d)[^']*','[^']*'",l)[:6]) for n,l in enumerate(t.split('\n')) if re.search(r"'9(7[5-9]|[89]\d)",l)])
