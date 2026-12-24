import re
t=open('../b75/zonas75.py').read()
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
r('925-949 (linha solta)','900-924 (linha solta)'); r('pontos75.txt','pontos76.txt',0); r('<=949<=','<=924<='); r('D[949]','D[924]')
# França e Gales
var('BGS=',"[('900-920','Ducado da Borgonha (Ricardo, o Justiceiro)'),('921-922','Ducado da Borgonha (Raul)'),('923-924','Ducado da Borgonha (Hugo, o Negro)')]")
C="cada('cem'"
fac(C,'fl',"[('900-917','Condado de Flandres (Balduíno II)'),('918-924','Condado de Flandres (Arnulfo I)')]"); fac(C,'nb_',"'Ducado da Normandia (Rollo)'")
fac(C,'me_',"'Condado do Maine (Hugo I)'"); fac(C,'aq_',"[('900-901','Condado de Poitiers (Ademar)'),('902-924','Condado de Poitiers (Ebles Manzer)')]")
AJ="'Anjou (visconde Fulco I)'"; fac(C,'aj_',AJ); fac(C,'e',AJ)
fac(C,'au_',"[('900-917','Ducado da Aquitânia (Guilherme I, o Pio)'),('918-924','Ducado da Aquitânia (Guilherme II, o Moço)')]")
C="cada('cem'"; i=t.index("'FRA').intersection(box(-3,43.0,6,51))"); k=t.index('{',i)+1; t=t[:k]+"'bn_':'Bretanha (Alano I)',"+t[k:]
C="cada('gales'"; fac(C,'go_',"[('900-915','Gwynedd e Powys (Anarawd ap Rhodri)'),('916-924','Gwynedd e Powys (Idwal Foel)')]")
fac(C,'dh_',"[('900-904','Seisyllwg (Cadell ap Rhodri)'),('905-908','Seisyllwg e Dyfed (Cadell e Hywel Dda)'),('909-919','Seisyllwg e Dyfed (Hywel Dda)'),('920-924','Deheubarth (Hywel Dda)')]"); mais(C,"'df_':'Dyfed (Llywarch ap Hyfaidd)',")
# Rus, Letônia
KV="[('900-911','Rus de Kiev (Oleg)'),('912-924','Rus de Kiev (Igor)')]"
fac('LES_={','kv',KV); C="cada('liv'"; fac(C,'kv',KV)
for q in ('ko_','tl_','je_'): fac(C,q,"'Latgálios (chefias locais)'")   # Koknese, Tālava e Jersika só aparecem nas fontes do século XII em diante
# Hungria e Bálcãs
var('BGZ=',"'Império Búlgaro (Simeão I)'")
fac('HUG={','cr_',"[('900-909','Ducado da Croácia (Muncimir)'),('910-924','Ducado da Croácia (Tomislav)')]")
fac('HUG={','se_',"[('900-916','Principado da Sérvia (Petar)'),('917-920','Principado da Sérvia (Pavle)'),('921-923','Principado da Sérvia (Zaharija)')]")
fac('HUG={','gy_',"'Transilvânia (chefes locais)'")
var('HUR=',"[('900-906','Principado da Hungria (Árpád)'),('907-924','Principado da Hungria (Zoltán)')]")
# Oriente
SF="[('900-910','Emirado Saffárida'),('923-924','Sistão (saffáridas)')]"; SI="'si_':'Sistão (governadores e milícias locais)',"
C="cada('pers'"; fac(C,'sf_',SF); fac(C,'tr_',"'Tarum (salaridas)'"); mais(C,SI)
C="cada('tra'"; fac(C,'sf_',SF); mais(C,SI)
C="cada('cauc'"; fac(C,'tr_',"'Tarum (salaridas)'"); mais(C,"'sm_':'Império Samânida','ab_':'Califado Abássida',")
C="cada('anat'"; fac(C,'vp_',"[('900-907','Principado de Vaspurakan (Artsruni)'),('908-924','Reino de Vaspurakan (Artsruni)')]")
# Índia, Vietnã, Magrebe, Iêmen e China
C="cada('india'"; fac(C,'ec_',"[('900-921','Vengi (Bhima I)'),('922-924','Vengi (Amma I)')]"); fac(C,'sk_',"'Gujarat (dinastia Chavda)'"); fac(C,'sv_',"'Reino Bhauma-Kara (Tosali)'")
fac("cada('vietna'",'ly',"[('900-904','Vietnã (Tĩnh Hải quân, dinastia Tang)'),('905-924','Vietnã (Tĩnh Hải quân, clã Khúc)')]")
mais('MGR={',"'gl_':'Emirado Aglábida','ku_':'Cabília e Constantina (kutamas de Abu Abdallah)','rs_':'Emirado Rustâmida (Tiaret)','i3_':'Fez (Yahya III, idríssida)','i4_':'Fez (Yahya IV, idríssida)',")
mais("cada('iem'","'iq_':'Iêmen (ismaelitas de Ali ibn al-Fadl e Ibn Hawshab)',")
C="cada('china'"; r("['Han Posterior (Cinco Dinastias)','Jin Posterior (Cinco Dinastias)','Tang Posterior (Cinco Dinastias)']","['Tang Posterior (Cinco Dinastias)','Liang Posterior (Cinco Dinastias)','Dinastia Tang (domínio de Zhu Wen)']")
fac(C,'st_',"[('900-901','Huainan (Yang Xingmi)'),('902-924','Reino de Wu (Yang)')]"); fac(C,'wy_',"[('900-906','Zhejiang (Qian Liu)'),('907-924','Reino de Wuyue')]")
fac(C,'mn_',"[('900-908','Fujian (clã Wang)'),('909-924','Reino de Min')]"); fac(C,'sh_',"[('900-906','Sichuan (Wang Jian)'),('907-924','Shu Anterior')]")
fac(C,'jn_',"[('900-904','Jingnan (governadores locais)'),('913-924','Jingnan (Nanping)')]"); fac(C,'hn_',"[('900-906','Hunan (Ma Yin)'),('907-924','Reino de Chu (Ma)')]")
fac(C,'sh2_',"[('900-904','Lingnan (governadores locais)'),('905-910','Qinghai (Liu Yin)'),('911-916','Qinghai (Liu Yan)'),('917-924','Han do Sul')]")
mais(C,"""'ji_':'Jin (Li Keyong e Li Cunxu)','wb_':'Weibo (clã Luo)','ya_':[('900-910','Youzhou (Liu Rengong e Liu Shouguang)'),('911-912','Yan (Liu Shouguang)')],'yw_':'Yiwu (Wang Chuzhi)','zh_':[('900-909','Chengde (Wang Rong)'),('910-921','Zhao (Wang Rong)')],'pq_':'Pinglu (Wang Shifan)','tc_':"Dinastia Tang (corte de Chang'an)",'qi_':'Qi (Li Maozhen)','zk_':'Xiangyang (Zhao Kuangning)','dh_':'Ezhou (Du Hong)','jx_':'Jiangxi (Zhong Chuan)','gz_':'Ganzhou (Lu Guangchou e Tan Quanbo)','wp_':'Wuzhen (Lei Man e Lei Yanwei)','dn_':'Yueyang (Deng Chune e Deng Jinzhong)','wz_':'Wenzhou e Lishui (chefes locais)','lg_':'Lingnan (governadores locais)',""")
open('zonas76.py','w').write(t)
print('ainda com anos de 925-949:',[(n+1,re.findall(r"'9(?:2[5-9]|3\d|4\d)[^']*','[^']*'",l)[:6]) for n,l in enumerate(t.split('\n')) if re.search(r"'9(2[5-9]|3\d|4\d)",l)])
