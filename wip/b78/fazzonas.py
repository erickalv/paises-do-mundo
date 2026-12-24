import re
t=open('../b77/zonas77.py').read()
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
r('875-899 (linha solta)','850-874 (linha solta)'); r('pontos77.txt','pontos78.txt',0); r('<=899<=','<=874<='); r('D[899]','D[874]')
def ini(nome,novo): mais(nome+'={',novo)
# França e Gales
C="cada('cem'"
fac(C,'fl',"'Condado de Flandres (Balduíno I)'"); fac(C,'aq_',"[('850-865','Condado de Poitiers (Ranulfo I)'),('866-874','Condado de Poitiers (Ranulfo II)')]"); fac(C,'au_',"'Auvérnia (Bernardo Plantevelue)'")
BR0="[('875-876','Bretanha (Pascwetten e Gurvand)'),('877-887','Bretanha (Judicael e Alano I)'),('888-899','Bretanha (Alano I)')]"
r(BR0,"[('867-873','Bretanha (Salomão)'),('874','Bretanha (Pascwetten e Gurvand)')]",0)
C="cada('gales'"; fac(C,'go_',"[('850-855','Gwynedd (Rhodri, o Grande)'),('856-871','Gwynedd e Powys (Rhodri, o Grande)'),('872-874','Gwynedd, Powys e Seisyllwg (Rhodri, o Grande)')]")
fac(C,'dh_',"'Gwynedd, Powys e Seisyllwg (Rhodri, o Grande)'"); fac(C,'df_',"'Dyfed (reis galeses)'"); mais(C,"'pw_':'Powys (Cyngen ap Cadell)','ce_':'Ceredigion (Gwgon ap Meurig)',")
# Rus, eslavos do leste e estepe
r("('875-894','Etelköz (magiares)'),('895-899',PEC)","('850-874','Etelköz (magiares)')")
fac('LES_={','rn_',"'Rus (Rurik, em Novgorod)'"); ini('LES_',"'il_':'Eslavos do Ilmen, krivichis e povos fínicos','pn_':'Polanos do Dniepre (tributários dos cázaros)',")
r("LRD=['Etelköz (magiares)',","LRD=['Etelköz (magiares)','Eslavos do Ilmen, krivichis e povos fínicos',")
# Hungria e Bálcãs
var('BGZ=',"[('850-851','Bulgária (Presiano)'),('852-874','Bulgária (Bóris I)')]")
fac('HUG={','cr_',"[('850-863','Ducado da Croácia (Trpimir I)'),('864-874','Ducado da Croácia (Domagoj)')]"); fac('HUG={','se_',"'Principado da Sérvia (Mutimir)'")
var('HUR=',"'Planície do Tisza (ávaros, eslavos e búlgaros)'"); fac('HUG={','pn_',"[('850-860','Baixa Panônia (Pribina)'),('861-874','Baixa Panônia (Kocel)')]"); fac('HUG={','pb_',"'Croatas da Panônia (sob a Frância Oriental)'")
# Oriente
TA="'ta_':'Khorasan (taíridas)',"; SI="'Sistão (governadores e milícias locais)'"; SMV="[('850-872','Samânidas (vassalos dos taíridas)'),('873-874','Império Samânida')]"
C="cada('pers'"; mais(C,TA); C="cada('tra'"; fac(C,'sm_',SMV); mais(C,TA+"'zn_':'Zunbis (Zabulistão e Zamindawar)',"); fac(C,'hs_',"'Reino Xahi hindu (Cabul e Punjab)'")
C="cada('cauc'"; fac(C,'arm_',"'Principado da Armênia (Achot Bagratúnio)'"); C="cada('anat'"; fac(C,'arm_',"'Principado da Armênia (Achot Bagratúnio)'")
# Índia e Vietnã
C="cada('india'"; fac(C,'ec_',"'Vengi (Vijayaditya III)'"); fac(C,'cl_',"[('850-870','Reino Chola (Vijayalaya)'),('871-874','Reino Chola (Aditya I)')]"); fac(C,'cd_',"'Reino Gurjara-Pratihara (Kannauj)'"); fac(C,'hs_',"'Reino Xahi hindu (Cabul e Punjab)'"); fac(C,'kr_',"[('850-854','Caxemira (dinastia Karkota)'),('855-874','Reino da Caxemira')]")
fac(C,'yd',"[('850-859','Império Rashtrakuta'),('860-874','Reino Yadava de Devagiri')]"); k=t.index('dict(',t.index(C))+5; t=t[:k]+"sd_='Sind (Califado Abássida)',"+t[k:]
fac("cada('vietna'",'ly',"[('850-862','Annam (protetorado Tang)'),('866-874','Vietnã (Tĩnh Hải quân, dinastia Tang)')]"); mais("cada('vietna'","'nz_':'Annam (ocupação de Nanzhao)',"); r("cada('vietna',lambda y:u(y,[","cada('vietna',lambda y:u(y,['Annam (protetorado Tang)','Vietnã (Tĩnh Hải quân, dinastia Tang)',")
# China: só os três governos hereditários de Hebei
C="cada('china'"; r("[('875-880','Dinastia Tang'),('881-899','Dinastia Tang (governadores militares rivais)')]","'Dinastia Tang'"); fac(C,'zh_',"[('850-865','Chengde (clã Wang)'),('866-874','Chengde (Wang Jingchong)')]"); mais(C,"'wq_':'Weibo (clã He)','lt_':'Tibetanos de Longyou',")
open('zonas78.py','w').write(t)
print('ainda com anos de 875-899:',[(n+1,re.findall(r"'8(?:7[5-9]|[89]\d)[^']*','[^']*'",l)[:8]) for n,l in enumerate(t.split('\n')) if re.search(r"'8(7[5-9]|[89]\d)",l)])
