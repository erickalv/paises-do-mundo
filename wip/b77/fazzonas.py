import re
t=open('../b76/zonas76.py').read()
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
r('900-924 (linha solta)','875-899 (linha solta)'); r('pontos76.txt','pontos77.txt',0); r('<=924<=','<=899<='); r('D[924]','D[899]')
def ini(nome,novo):
    """acrescenta facções a um dicionário com nome (LES_, HUG...)"""
    mais(nome+'={',novo)
# França e Gales
var('BGS=',"[('880-899','Ducado da Borgonha (Ricardo, o Justiceiro)')]")
C="cada('cem'"
fac(C,'fl',"[('875-878','Condado de Flandres (Balduíno I)'),('879-899','Condado de Flandres (Balduíno II)')]")
fac(C,'me_',"'Condado do Maine (Roger)'"); fac(C,'aq_',"[('875-889','Condado de Poitiers (Ranulfo II)'),('890-891','Condado de Poitiers (Ebles Manzer)'),('892-899','Condado de Poitiers (Ademar)')]")
fac(C,'au_',"[('875-885','Auvérnia (Bernardo Plantevelue)'),('886-899','Ducado da Aquitânia (Guilherme I, o Pio)')]")
BR="[('875-876','Bretanha (Pascwetten e Gurvand)'),('877-887','Bretanha (Judicael e Alano I)'),('888-899','Bretanha (Alano I)')]"
while "'bn_':'Bretanha (Alano I)'" in t: r("'bn_':'Bretanha (Alano I)'","'bn_':"+BR)
C="cada('gales'"; RH="('875-877','Gwynedd, Powys e Seisyllwg (Rhodri, o Grande)')"; fac(C,'go_',"["+RH+",('878-899','Gwynedd e Powys (Anarawd ap Rhodri)')]")
fac(C,'dh_',"["+RH+",('878-899','Seisyllwg (Cadell ap Rhodri)')]"); fac(C,'df_',"[('875-892','Dyfed (Hyfaidd ap Bleddri)'),('893-899','Dyfed (Llywarch ap Hyfaidd)')]")
# Rus, eslavos do leste e estepe
KV="'Rus de Kiev (Oleg)'"; fac('LES_={','kv',KV); C="cada('liv'"; fac(C,'kv',KV)
RN="[('875-878','Rus (Rurik, em Novgorod)'),('879-881','Rus (Oleg, em Novgorod)')]"; ETK='Etelköz (magiares)'
r("CUL=PEC","CUL=[('875-894','Etelköz (magiares)'),('895-899',PEC)]")
r("LRD=[GDL,","LRD=['Etelköz (magiares)','Rus (Rurik, em Novgorod)','Rus (Oleg, em Novgorod)','Khazaria',GDL,")
ini('LES_',"'ka_':'Kiev (Askold e Dir)','dr_':'Drevlianos','dl_':'Volínios, buzhanos e ulíquios (tribos eslavas)','dg_':'Dregoviches','rd_':'Radimiches (tributários dos cázaros)','sv_':'Severianos (tributários dos cázaros)','kr_':'Krivichis','rn_':"+RN+",'ek_':'Etelköz (magiares)',")
# Hungria e Bálcãs
var('BGZ=',"[('875-888','Bulgária (Bóris I)'),('889-892','Bulgária (Vladimir Rasate)'),('893-899','Império Búlgaro (Simeão I)')]")
fac('HUG={','cr_',"[('875','Ducado da Croácia (Domagoj)'),('876-877','Ducado da Croácia (filhos de Domagoj)'),('878','Ducado da Croácia (Zdeslav)'),('879-891','Ducado da Croácia (Branimir)'),('892-899','Ducado da Croácia (Muncimir)')]")
fac('HUG={','se_',"[('875-890','Principado da Sérvia (Mutimir)'),('891','Principado da Sérvia (Pribislav)'),('892-899','Principado da Sérvia (Petar)')]")
var('HUR=',"[('875-894','Planície do Tisza (ávaros, eslavos e búlgaros)'),('895-899','Principado da Hungria (Árpád)')]")
ini('HUG',"'ti_':'Planície do Tisza (ávaros, eslavos e búlgaros)','mv_':'Grande Morávia','pn_':[('875','Baixa Panônia (Kocel)'),('876-895','Panônia (Arnulfo da Caríntia)'),('896-899','Baixa Panônia (Braslav)')],'pb_':[('875-881','Croatas da Panônia (sob a Frância Oriental)'),('882-899','Baixa Panônia (Braslav)')],")
# Oriente
SF="'Emirado Saffárida'"; RF="'rf_':'Khorasan (Rafi ibn Harthama)',"
C="cada('pers'"; fac(C,'sf_',SF); mais(C,RF+"'du_':'Isfahan e Karaj (duláfidas)','zd_':'Emirado Zaidita do Tabaristão','zj_':'Revolta dos Zanj',")
C="cada('tra'"; fac(C,'sf_',SF); mais(C,RF+"'bj_':'Balkh e Tocaristão (banijúridas)',")
C="cada('cauc'"; mais(C,"'sh0_':'Principado de Shaki',"); fac(C,'arm_',"[('875-884','Principado da Armênia (Achot Bagratúnio)'),('885-899','Reino da Armênia (bagrátidas)')]")
C="cada('anat'"; fac(C,'arm_',"[('875-884','Principado da Armênia (Achot Bagratúnio)'),('885-899','Reino da Armênia (bagrátidas)')]"); fac(C,'vp_',"'Principado de Vaspurakan (Artsruni)'")
mais(C,"'pa_':'Paulicianos de Tefrique','sh_':'Diyar Bakr (xaibânidas)','hd_':'Mardin (Hamdan ibn Hamdun)','tu_':'Egito e Síria (Tulúnidas)',")
mais("cada('basra'","'zj_':'Revolta dos Zanj','sf_':'Emirado Saffárida',")
# Índia, Vietnã, Magrebe, Iêmen e China
C="cada('india'"; fac(C,'ec_',"[('875-891','Vengi (Vijayaditya III)'),('892-899','Vengi (Bhima I)')]"); fac(C,'ca_',"'Vanga (chefes locais)'"); fac(C,'cl_',"'Reino Chola (Aditya I)'")
fac(C,'hy_',"'Reino Ganga Ocidental (Talakad)'"); fac(C,'slk',"'Império Rashtrakuta'"); fac(C,'jd_',"'Reino Gurjara-Pratihara (Kannauj)'"); fac(C,'pm',"'Reino Gurjara-Pratihara (Kannauj)'")
k=t.index('dict(',t.index(C))+5; t=t[:k]+"pa_='Reino Pallava',"+t[k:]
fac("cada('vietna'",'ly',"'Vietnã (Tĩnh Hải quân, dinastia Tang)'")
i=t.index('MGR={'); fac('MGR={','i3_',"'Reino Idríssida (Fez)'")
C="cada('china'"; r("'Dinastia Tang (domínio de Zhu Wen)']","'Dinastia Tang','Dinastia Tang (governadores militares rivais)']")
TG="[('875-880','Dinastia Tang'),('881-899','Dinastia Tang (governadores militares rivais)')]"
fac(C,'st_',"'Huainan (Yang Xingmi)'"); fac(C,'wy_',"'Zhejiang (Qian Liu)'"); fac(C,'mn_',"'Fujian (clã Wang)'"); fac(C,'sh_',"'Sichuan (Wang Jian)'"); fac(C,'jn_',"'Jingnan (Cheng Rui)'"); fac(C,'hn_',"'Hunan (Ma Yin)'")
fac(C,'sh2_',"'Lingnan (governadores locais)'"); fac(C,'ji_',"'Hedong (Li Keyong)'"); fac(C,'ya_',"'Youzhou (Liu Rengong)'"); fac(C,'yw_',"[('879-894','Yiwu (Wang Chucun)'),('895-899','Yiwu (Wang Gao)')]"); fac(C,'zh_',"[('875-882','Chengde (Wang Jingchong)'),('883-899','Chengde (Wang Rong)')]")
fac(C,'pq_',"[('882-888','Pinglu (Wang Jingwu)'),('889-899','Pinglu (Wang Shifan)')]"); fac(C,'gz_',"'Ganzhou (Lu Guangchou)'"); fac(C,'wp_',"'Wuzhen (Lei Man)'"); fac(C,'dn_',"'Yueyang (clã Deng)'")
mais(C,"""'yu':"""+TG+""",'bi_':'Bianzhou (Zhu Wen)','cj_':'Sichuan (Chen Jingxuan)','dg_':'Zhedong (Dong Chang)','lh_':'Zhedong (Liu Hanhong)','dt_':'Datong (revolta dos shatuo)','he_':'Datong (Helian Duo)','gp_':'Huainan (Gao Pian)','sr_':'Huainan (Sun Ru)','gy_':'Dongchuan (irmãos Gu)','hc_':'Qi (Huang Chao)','hl_':'Hunan (governadores locais)','hz_':'Hezhong (clã Wang)','lu_':'Youzhou (governadores de Lulong)','yc_':'Yichang (Lu Yanwei)','mf_':'Xingzhou (Meng Fangli)','qz_':'Caizhou (Qin Zongquan)','sp_':'Xuzhou (Shi Pu)','wh_':'Weibo (clã Han)','wl_':'Weibo (Le Yanzhen)','wx_':'Binzhou (Wang Xingyu)','ys_':'Xingyuan (Yang Shouliang)','zd_':'Xiangyang (Zhao Deyin)','zx_':'Tianping e Taining (Zhu Xuan e Zhu Jin)',""")
open('zonas77.py','w').write(t)
print('ainda com anos de 900-924:',[(n+1,re.findall(r"'9(?:0\d|1\d|2[0-4])[^']*','[^']*'",l)[:6]) for n,l in enumerate(t.split('\n')) if re.search(r"'9(0\d|1\d|2[0-4])",l)])
