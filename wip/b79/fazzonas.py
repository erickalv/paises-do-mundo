import re
t=open('../b78/zonas78.py').read()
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
r('850-874 (linha solta)','840-849 (linha solta)'); r('pontos78.txt','pontos79.txt',0); r('<=874<=','<=849<='); r('D[874]','D[849]')
def ini(nome,novo): mais(nome+'={',novo)
# França e Gales: Poitiers com a Aquitânia de Pepino II até 847
CIV="Império Carolíngio (guerra civil entre os filhos de Luís, o Piedoso)"
C="cada('cem'"; fac(C,'aq_',"[('840-847','Aquitânia (Pepino II)'),('848-849','Condado de Poitiers (Ranulfo I)')]"); fac(C,'v',"[('840-842','"+CIV+"'),('843-849','Frância Ocidental')]")
r("cada('cem',lambda y:u(y,[","cada('cem',lambda y:u(y,['"+CIV+"','Aquitânia (Pepino II)',")
C="cada('gales'"; fac(C,'go_',"[('840-843','Gwynedd (Merfyn Frych)'),('844-849','Gwynedd (Rhodri, o Grande)')]")
r("('850-874','Etelköz (magiares)')","('840-849','Etelköz (magiares)')")
# Bálcãs e Panônia
var('BGZ=',"'Bulgária (Presiano)'"); fac('HUG={','cr_',"[('840-844','Ducado da Croácia (Mislav)'),('845-849','Ducado da Croácia (Trpimir I)')]"); fac('HUG={','se_',"'Principado da Sérvia (Vlastimir)'")
fac('HUG={','pn_',"[('840-845','Panônia (marca da Frância Oriental)'),('846-849','Baixa Panônia (Pribina)')]")
# Oriente, Índia, Birmânia e China
C="cada('tra'"; fac(C,'sm_',"'Samânidas (vassalos dos taíridas)'"); mais(C,"'tx_':'Xahis turcos (Cabul)',")
C="cada('india'"; fac(C,'ec_',"[('840-847','Vengi (Vijayaditya II)'),('848-849','Vengi (Vijayaditya III)')]"); fac(C,'cl_',"'Reino Chola (Vijayalaya)'"); fac(C,'kr_',"'Caxemira (dinastia Karkota)'"); fac(C,'yd',"'Império Rashtrakuta'"); k=t.index('dict(',t.index(C))+5; t=t[:k]+"tx_='Xahis turcos (Cabul)',"+t[k:]
fac("cada('vietna'",'ly',"'Annam (protetorado Tang)'"); mais("cada('birm'","'py_':'Cidades-Estado pyus',"); mais("cada('iem'","'ab_':'Califado Abássida',")
C="cada('china'"; fac(C,'zh_',"'Chengde (clã Wang)'"); fac(C,'lt_',"[('840-841','Império Tibetano'),('842-849','Tibetanos de Longyou')]"); mais(C,"'lz_':'Zhaoyi (Liu Zhen)',")
open('zonas79.py','w').write(t)
print('ainda com anos de 850-874:',[(n+1,re.findall(r"'8(?:5\d|6\d|7[0-4])[^']*','[^']*'",l)[:8]) for n,l in enumerate(t.split('\n')) if re.search(r"'8(5\d|6\d|7[0-4])",l)])
