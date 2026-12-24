import re
t=open('../b71/zonas71.py').read()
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
r('1025-1049 (linha solta)','1000-1024 (linha solta)'); r('pontos71.txt','pontos72.txt',0); r('<=1049<=','<=1024<='); r('D[1049]','D[1024]')
T="1000-1024"
# França e Gales
r("BGS=[('1025-1031','Ducado da Borgonha (Henrique Capeto)'),('1032-1049','Ducado da Borgonha (Roberto I)')]","BGS=[('1000-1001','Ducado da Borgonha (Henrique I)'),('1002-1004','Ducado da Borgonha (disputado por Roberto II e Otão Guilherme)'),('1005-1015','Ducado da Borgonha (rei Roberto II)'),('1016-1024','Ducado da Borgonha (Henrique Capeto)')]")
C="cada('cem'"
fac(C,'fl',"'Condado de Flandres (Balduíno IV)'"); fac(C,'nb_',"'Ducado da Normandia (Ricardo II)'"); fac(C,'me_',"[('1000-1014','Condado do Maine (Hugo III)'),('1015-1024','Condado do Maine (Herberto I)')]")
fac(C,'aq_',"'Ducado da Aquitânia (Guilherme V)'"); fac(C,'ga_',"[('1000-1008','Ducado da Gasconha (Bernardo Guilherme)'),('1009-1024','Ducado da Gasconha (Sancho VI Guilherme)')]"); fac(C,'aj_',"'Condado de Anjou (Fulco III Nerra)'"); fac(C,'e',"'Condado de Anjou (Fulco III Nerra)'")
C="cada('gales'"; LL="('1018-1022','Gwynedd, Powys e Deheubarth (Llywelyn ap Seisyll)')"
fac(C,'go_',"[('1000-1004','Gwynedd (Cynan ap Hywel)'),('1005-1017','Gwynedd (Aeddan ap Blegywryd)'),"+LL+",('1023-1024','Gwynedd e Powys (Iago ab Idwal)')]")
fac(C,'dh_',"[('1000-1017','Deheubarth e Powys (herdeiros de Maredudd ab Owain)'),"+LL+",('1023-1024','Deheubarth e Powys (Rhydderch ab Iestyn)')]")
# Polônia e Rus
PL="'Polônia (Boleslau I, o Bravo)'"
for k in('BO3=','BO4=','GPN='): var(k,PL)
KV="[('1000-1014','Rus de Kiev (Vladimir I)'),('1015','Rus de Kiev (Sviatopolk I)'),('1016-1017','Rus de Kiev (Yaroslav, o Sábio)'),('1018','Rus de Kiev (Sviatopolk I)'),('1019-1024','Rus de Kiev (Yaroslav, o Sábio)')]"
fac('LES_={','kv',KV); fac("cada('liv'",'kv',KV)
r("CUL=PEC","CUL=PEC")
# Hungria e Bálcãs
r("DCL=[('1040-1042','Dóclea (Estêvão Vojislav)'),('1043-1049','Dóclea (Mihailo e os irmãos)')]","DCL='Dóclea (Jovan Vladimir)'; BGZ=[('1000-1013','Império Búlgaro (Samuel)'),('1014','Império Búlgaro (Gavril Radomir)'),('1015-1017','Império Búlgaro (Ivan Vladislav)')]")
fac('HUG={','cr_',"'Reino da Croácia (Krešimir III)'"); fac('HUG={','dl_',"[('1000-1018','Cidades da Dalmácia (juradas a Veneza)'),('1019-1024','Cidades da Dalmácia (bizantinas de nome)')]")
r("HUG={","HUG={'bg_':BGZ,'gy_':'Transilvânia (Gyula)',"); mais("cada('alb'","'bg_':BGZ,"); mais("cada('bulg'","'bg_':BGZ,")
# Oriente
BU="[('1000-1011','Emirado Búyida (Baha al-Dawla)'),('1012-1020','Emirado Búyida (Sultan al-Dawla)'),('1021-1024','Emirado Búyida do Iraque (Musharrif al-Dawla)')]"
fac("cada('basra'",'bu_',BU); C="cada('pers'"; fac(C,'bu_',BU)
fac(C,'kk_',"'Isfahan e Hamadan (kakuyidas)'"); fac(C,'fk_',"[('1000-1011','Emirado Búyida (Baha al-Dawla)'),('1012-1020','Emirado Búyida (Sultan al-Dawla)'),('1021-1023','Fars e Cuzistão (búyida Sultan al-Dawla)'),('1024','Fars e Cuzistão (búyida Abu Kalijar)')]")
fac(C,'qw_',"[('1000-1011','Emirado Búyida (Baha al-Dawla)'),('1012-1024','Kerman (búyida Qawam al-Dawla)')]")
SF="'sf_':'Sistão (saffáridas)',"
mais(C,SF+"'hm_':'Hamadan (búyidas)','hw_':'Kermanshah e Luristão (hasanuídas)',")
var('KWA=',"[('1000-1016','Corásmia (Mamúnidas)'),('1017-1024','Corásmia (Altuntash e filhos, vassalos de Gázni)')]")
C="cada('tra'"; mais(C,SF); fac(C,'kk',"[('1020-1024','Transoxiana (Ali-Tigin, caracânida)')]")
fac("cada('cauc'",'ht_',"[('1000-1009','Reino da Caquétia e Herécia'),('1010-1013','Reino da Geórgia'),('1014-1024','Reino da Caquétia e Herécia')]")
mais("cada('anat'","'vp_':'Reino de Vaspurakan (Artsruni)',")
# Índia, Ceilão, Vietnã, Magrebe e Iêmen
C="cada('india'"; fac(C,'ec_',"[('1000-1010','Vengi (Shaktivarman I, aliado dos Chola)'),('1011-1017','Vengi (Vimaladitya, aliado dos Chola)'),('1018-1024','Vengi (Rajaraja Narendra, aliado dos Chola)')]")
r("dict(gh=GHU,mu_=","dict(hs_='Reino Xahi hindu (Punjab)',wg_='Reino Ganga Ocidental (Talakad)',gh=GHU,mu_=")
fac("cada('ceilao'",'ro_',"'Anuradhapura (Mahinda V, refugiado em Rohana)'")
fac("cada('vietna'",'ly',"[('1000-1008','Đại Việt (dinastia Lê anterior)'),('1009-1024','Đại Việt (dinastia Lý)')]")
r("MGR={","MGR={'cc_':'Califado de Córdoba',")
C="IEM='Imamato"; fac(C,'nj_',"[('1000-1017','Zabid (ziyádidas)'),('1018-1021','Zabid (regentes mamelucos)'),('1022-1024','Zabid (najáhidas)')]")
open('zonas72.py','w').write(t)
print('ainda com anos de 1025-1049:',[(n+1,l[:80],re.findall(r"'10(?:2[5-9]|[34]\d)[^']*','[^']*'",l)[:6]) for n,l in enumerate(t.split('\n')) if re.search(r"'10(2[5-9]|[34]\d)",l)])
