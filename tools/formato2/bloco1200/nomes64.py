# Correções dos nomes por peça, 1200-1224. A divisão parte da de 1225 já corrigida (bloco 1225-1249) e muda só o que era diferente.
# Datas em 31/dez; artigos citados em docs/decisoes/2026-12-23-bloco-1200-1224.md.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Brandemburgo-Prússia'
T='1200-1224'; COI='Índia (Companhia Inglesa das Índias Orientais)'; NADA=None   # NADA: fica o mapa do app
def cl(n,y):
    '''forma da Cliopatria no ano dado'''
    l=[r[3] for r in CL if r[0]==n and r[1]<=y<=r[2]]; assert l,(n,y); return unary_union(l)
def dif(a,b,r=.004): return limpo(a.difference(b.buffer(r)),.006)
def lado(dom,pts,f,mk=20):
    '''a parte de dom mais perto das cidades da facção f (linha solta)'''
    return zona(pol(dom),[(b,a,x) for a,b,x in pts],P=.01,minkm2=mk)[f].buffer(.002)
def d3(nome,ano,*paises):
    '''o que era de `nome` na divisão já corrigida de um bloco seguinte'''
    return unary_union([g.buffer(1e-4) for a in paises for n,g,_ in divide(ano)[a] if n==nome])
def quem(n,ano=1225): return ' '.join(a for a in divide(ano) if a!='Z' and any(x==n for x,_,_ in divide(ano)[a]))   # países em que o nome aparece
def pt(f,txt):
    '''"lon lat;lon lat" -> pontos da facção f'''
    return [(*map(float,q.split()),f) for q in txt.split(';')]
bola=lambda x,y,r:Point(x,y).buffer(r)
def km(n,g): print(n,'km²',round(km2(g))); return g
d63(T,' '.join(a for a in divide(1225) if a!='Z'))
RFE='Reino da França'; ESPA='Espanha'; RDN='República das Duas Nações'; DSA='Ducado de Saboia'; VEN='República de Veneza'; CZA='Czarado da Rússia'; NLS='República das Sete Províncias Unidas'; PIN='Povos indígenas do interior da América do Norte'; SUE='Suécia'; DNO='Dinamarca-Noruega'
MOG='Império Mogol'; RAJ0='Reinos rajputes (vassalos do Império Mogol)'; RAJ='Reinos rajputes (tributários dos maratas)'; BG0='Nababado de Bengala'; PER='Pérsia'; PBE='Países Baixos Espanhóis'; SAX='Eleitorado da Saxônia'; PBH='Países Baixos dos Habsburgo'; SOVI='Antiga Confederação Suíça'; SOF='Saboia (ocupação francesa)'; EPA='Estados Papais'
GDL,POL_='Grão-Ducado da Lituânia','Reino da Polônia'; RJP='Reinos rajputes (Mewar, Marwar, Amber e outros)'; MOI='Império Suri'
def ren(t,de,novo,paises=None):
    """troca o nome em todos os países onde ele aparece em 1225"""
    p=' '.join(paises) if isinstance(paises,list) else paises or quem(de)
    if not p: print('SEM EFEITO',t,de,'(não existe em 1225)'); return
    corta(t,p,None,novo,[de])
GPM='Grão-Principado de Moscou'
def tem(ini,ano=1225): return sorted({n for a in divide(ano) if a!='Z' for n,_,_ in divide(ano)[a] if n and n.startswith(ini)})   # nomes de 1225 que começam assim
def novo(nome,ano,*p):
    """a forma do OHM já repartida ou, se o país não a tem, a forma inteira"""
    try: return ohm(nome,ano,*p).buffer(.01)
    except AssertionError: return unary_union([r['g'] for r in OH.values() if r['n']==nome and r['y0']<=ano<=r['y1']]).buffer(.01)
def em(cc,*q): return NE[cc].intersection(unary_union([bola(*p) for p in q]))
def um(ini,*alt):
    """o primeiro nome de 1225 que começa assim"""
    for q in (ini,)+alt:
        l=tem(q)
        if l: return l[0]
    print('NOME NÃO ACHADO',ini); return ini
HOO='Horda de Ouro'; BIZ='Império Bizantino'; NIC='Império de Niceia'; T_=lambda *p: sorted({n for q in p for n in tem(q)})   # todos os nomes de 1225 que começam assim
def rt(t,p,novo_):
    """troca o nome de tudo o que em 1225 começa por p"""
    for n in T_(*([p] if isinstance(p,str) else p)): ren(t,n,novo_)
def seq(p,*l):
    """uma lista de (anos, nome) para tudo o que em 1225 começa por p"""
    for t,n in l: rt(t,p,n)
IMG='Império Mongol'; CHA='Canato de Chagatai'; MAM='Sultanato Mameluco'; CUM='Cumânia (confederação cumana)'; ALM='Califado Almóada'
SIB='Povos da Sibéria (evenques, iacutos, samoiedos e outros)'; TRB='Tribos da Mongólia (mongóis, queraítas, naimanes, merquites e tártaros)'; QKH='Kara Khitai (Liao Ocidental)'; KUH='Kara Khitai (Kuchlug)'
c_=lambda cc,*p:NE[cc].intersection(Polygon(p))
# --- Estepe e Mongólia: as tribos até a assembleia de 1206; a Sibéria do sul submetida em 1207; os quirguizes e cumanos do Cazaquistão são zonas (zonas64.py)
corta('1200-1205','MNG',None,TRB,[IMG]); corta('1200-1206','RUS',box(83,49,125,60),SIB,[IMG]); corta('1200-1219','RUS',box(45,49,83,58),CUM,[IMG])
corta('1200-1203','UKR RUS',bola(33.5,44.62,.3),BIZ,None); corta('1204-1224','UKR RUS',bola(33.5,44.62,.3),'Império de Trebizonda',None)
# --- China: os Jin inteiros até a invasão; Liaodong dos khitans de Yelü Liuge em 1213-1214; Pequim tomada em maio de 1215; Hebei, Shanxi e Shandong perdidos em 1218-1220; Xia Ocidental; Song; Xinjiang dos uigures e dos Kara Khitai
SNG='Dinastia Song (sul)'; JIN='Dinastia Jin'; JGE=cl('Great Jin',1205).buffer(.01); JPQ=cl('Great Jin',1220).buffer(.01); LIA=adm('CHN','Liaoning')
corta('1200-1214','CHN RUS PRK MNG',JGE,JIN,[IMG,'Xia Oriental (Puxian Wannu)']); corta('1200-1214','RUS',NE['RUS'].intersection(box(130.4,42.2,135.5,45.8)),JIN,None)
corta('1213-1214','CHN',LIA.intersection(box(121.5,38.5,126,43.5)),'Liao Oriental (Yelü Liuge)',None)
corta('1215-1217','CHN',adm('CHN','Shanxi','Shandong').union(adm('CHN','Hebei').intersection(box(113,35.9,118,38.6))).union(JPQ),JIN,[IMG]); corta('1218-1219','CHN',adm('CHN','Shandong').union(JPQ),JIN,[IMG]); corta('1220-1224','CHN',JPQ,JIN,[IMG])
for y in range(1200,1225):
    corta(str(y),'CHN',cl('Southern Song',y).intersection(NE['CHN']),SNG,None); corta(str(y),'CHN MNG',cl('Western Xia',min(y,1210)),'Xia Ocidental (tangutes)',[IMG,JIN,TRB])
corta('1200-1224','CHN',adm('CHN','Yunnan'),'Reino de Dali',None)
XIN=adm('CHN','Xinjiang'); UIG=XIN.intersection(box(83.2,40.9,96.5,44.8)); TAR=XIN.intersection(box(73,35,83.2,42.4)).union(XIN.intersection(box(83.2,35.5,90,40.9))); ILI=XIN.intersection(box(79.8,42.4,85,45.3)).difference(UIG); ALT=XIN.intersection(box(82,44.8,91.5,49.5))
corta('1200-1208','CHN',UIG,'Reino Uigur de Qocho (vassalo dos Kara Khitai)',None); corta('1209-1224','CHN',UIG,'Reino Uigur de Qocho (vassalo dos mongóis)',None); corta('1200-1210','CHN',TAR,QKH,None); corta('1211-1217','CHN',TAR,KUH,None)
corta('1200-1210','CHN',ILI,'Carlucos (vassalos dos Kara Khitai)',None); corta('1200-1207','CHN',ALT,'Naimanes',None)
# --- França: a Bretanha de Artur, de Alice e de Pedro Mauclerc; Flandres de Balduíno IX; a Cruzada Albigense: Montfort em Carcassonne e Béziers (agosto de 1209), no Quercy e no Agenais (1212) e em Toulouse (1215-1217); Raimundo VI até agosto de 1222; Amaury saiu em janeiro de 1224
RFE='Reino da França'; TOR='Condado de Toulouse (Raimundo VII)'; TO6='Condado de Toulouse (Raimundo VI)'; MFT='Terras de Simão de Montfort'; TRV='Carcassonne e Béziers (Trencavel)'
ren('1200-1221',TOR,TO6); CBE=adm('FRA','Aude').union(adm('FRA','Hérault').intersection(box(2.5,43,3.4,44))); TRN=adm('FRA','Tarn')
corta('1200-1208','FRA',TRN,TRV,None); corta('1209-1217','FRA',CBE.union(TRN),MFT,None); corta('1218-1223','FRA',CBE.union(TRN),'Terras de Amaury de Montfort',None)
corta('1212-1217','FRA',adm('FRA','Lot','Lot-et-Garonne'),MFT,[TO6,RFE]); corta('1215-1216','FRA',adm('FRA','Haute-Garonne','Tarn-et-Garonne'),MFT,[TO6,RFE]); corta('1215','FRA',adm('FRA','Gard'),MFT,[TO6,RFE])
seq('Ducado da Bretanha',('1200-1202','Ducado da Bretanha (Artur I)'),('1203-1212','Ducado da Bretanha (Alice e Guido de Thouars)'),('1213-1224','Ducado da Bretanha (Pedro Mauclerc)'))
seq('Condado da Holanda',('1200-1221','Condado da Holanda')); seq('Reino da Noruega',('1200-1216','Reino da Noruega')); seq('Condado da Provença',('1200-1208','Condado da Provença (Afonso II)')); seq('Condado de Flandres',('1200-1205','Condado de Flandres (Balduíno IX)')); seq('Franco-Condado',('1200-1204','Franco-Condado (Joana I)'),('1205-1207','Franco-Condado (Beatriz II)'))
# --- Império: Holstein, Hamburgo e Lübeck de Alberto de Orlamünde sob a Dinamarca, de 1201 até 1225-1227; Meissen; Tirol
HLS=adm('DEU','Schleswig-Holstein').intersection(Polygon([(8.4,53.3),(11.4,53.3),(11.4,54.6),(10.15,54.45),(9.7,54.33),(9.05,54.35),(8.7,54.33),(8.4,54.2)])).union(adm('DEU','Hamburg'))
corta('1201-1224','DEU',HLS,'Holstein (Alberto de Orlamünde, vassalo da Dinamarca)',None); seq('Marca de Meissen',('1200-1220','Marca de Meissen (Dietrich)')); seq('Tirol',('1200-1201','Condado do Tirol'))
# --- Ibéria: a Mancha almóada até Las Navas de Tolosa (julho de 1212) e Alcaraz (maio de 1213); Alcácer do Sal até outubro de 1217; as Baleares dos Banu Ghaniya até 1203
e_=lambda *n:adm('ESP',*n); corta('1200-1211','ESP',e_('Ciudad Real'),ALM,None); corta('1200-1212','ESP',e_('Albacete'),ALM,None)
corta('1200-1202','ESP',NE['ESP'].intersection(box(1.0,38.5,4.5,40.2)),'Ilhas Baleares (Banu Ghaniya)',None); corta('1200-1216','PRT',adm('PRT','Setúbal').intersection(box(-9,37.8,-8,38.45)),ALM,None)
# --- Norte: Saaremaa e os curônios independentes (o resto da Livônia são zonas)
corta('1200-1224','EST',NE['EST'].intersection(box(21.6,57.8,23.35,59.1)),'Saaremaa (estonianos)',None); corta('1200-1224','LVA',NE['LVA'].intersection(box(20.8,56.2,22.9,57.8)),'Curônios',None)
# --- Rússia: Tver ainda parte de Vladimir; Riazã ocupada por Vsevolod de 1208 a 1212
[ren('1200-1224',n,GPM) for n in T_('Grão-Principado de Tver','Principado de Tver')]; [ren('1208-1211',n,'Riazã (ocupação de Vladimir)') for n in T_('Principado de Riaz','Grão-Principado de Riaz')]
# --- Bálcãs: o Império Bizantino até abril de 1204; Latinos, Tessalônica (Bonifácio e Demétrio), Épiro (Miguel I, Teodoro), a Bulgária de Kaloyan, Boril e João Asen II, Estrez em Prosek (1208-1214), Alexis Slav no Ródope (desde 1208)
EUR_T=Polygon([(25.5,40.02),(26.15,40.02),(26.42,40.2),(26.75,40.42),(27.3,40.72),(28.0,40.85),(28.98,40.98),(29.04,41.08),(29.15,41.25),(29.1,42.2),(25.5,42.2)])
BUK=(('1200-1206','Império Búlgaro (Kaloyan)'),('1207-1217','Império Búlgaro (Boril)'),('1218-1224','Império Búlgaro (João Asen II)')); TSN='Reino de Tessalônica'; EP1,EPT='Despotado do Épiro (Miguel I)','Despotado do Épiro (Teodoro)'; LAT_='Império Latino'
g_=lambda *n:adm('GRC',*n); seq('Império Búlgaro',*BUK)
CMK=g_('Kentriki Makedonia').intersection(box(21.9,39.9,24.4,41.2)); TRA=NE['GRC'].intersection(box(23.3,40.55,26.7,41.8)).difference(CMK); TRW=TRA.intersection(box(23,40,24.7,42)); WMK=g_('Dytiki Makedonia'); TSL=g_('Thessalia'); EPR=g_('Ipeiros').union(g_('Dytiki Ellada').intersection(Polygon([(20.4,38.32),(21.75,38.36),(22.1,38.45),(22.1,39.3),(20.4,39.3)])))
ROD=NE['BGR'].intersection(box(22.3,41.2,26.6,42.15)); FIL=NE['BGR'].intersection(box(24.2,41.95,25.4,42.45)); SLV=NE['BGR'].intersection(box(23.1,41.35,24.6,41.95)); MKD_=NE['MKD']; EDI=NE['TUR'].intersection(box(26.0,40.95,27.0,42.1)); TRC=NE['TUR'].intersection(EUR_T)
CTG=unary_union([g_('Stereá Elláda'),g_('Attiki')]).difference(EPR)
corta('1200-1203','GRC',NE['GRC'].difference(bola(20.6,38.25,.35)),BIZ,None); corta('1200-1203','TUR',TRC,BIZ,None); corta('1200-1203','BGR',ROD,BIZ,None); corta('1200-1202','MKD',MKD_,BIZ,None)
for t_,n_ in BUK:
    a,b=map(int,t_.split('-'))
    corta(f'{max(a,1203)}-{b}','MKD',MKD_,n_,None); corta(f'{max(a,1204)}-{b}','BGR',ROD,n_,None)
corta('1200','BGR',bola(27.85,43.2,.28),BIZ,None); corta('1200-1201','MKD',NE['MKD'].intersection(box(21.7,41.0,23.1,41.75)),'Prosek (Dobromir Crisos)',None)   # Varna bizantina até março de 1201; Dobromir Crisos até c. 1202
corta('1208-1214','MKD',MKD_.intersection(box(21.2,41.0,23.1,42.2)),'Prosek (Estrez)',None); corta('1216-1224','MKD',MKD_,EPT,None)
corta('1208-1224','BGR',SLV,'Ródope (Alexis Slav)',None); corta('1204 1208-1224','BGR',FIL,'Ducado de Filipópolis (Império Latino)',None)
corta('1204-1224','GRC',TRA,LAT_,None); corta('1204-1220','GRC',TRW,TSN,None); corta('1221-1224','GRC',TRW,EPT,None); corta('1204-1224','TUR',TRC,LAT_,None); corta('1205','TUR',EDI,'Adrianópolis (gregos aliados de Kaloyan)',None)
corta('1204-1223','GRC',CMK,TSN,None); corta('1221-1223','GRC',CMK.intersection(box(23.1,40.95,24.5,41.5)),EPT,None); corta('1224','GRC',CMK,EPT,None); corta('1204-1215','GRC',WMK,TSN,None); corta('1216-1224','GRC',WMK,EPT,None); corta('1204-1211','GRC',TSL,TSN,None); corta('1212-1214','GRC',TSL,EP1,None); corta('1215-1224','GRC',TSL,EPT,None)
corta('1204','GRC',EPR,BIZ,None); corta('1205-1214','GRC',EPR,EP1,None); corta('1215-1224','GRC',EPR,EPT,None); corta('1204','GRC',CTG,TSN,None)
CRE=g_('Kriti'); corta('1204-1205','GRC',CRE,'Creta (senhores gregos)',None); corta('1206-1210','GRC',CRE,'Creta (Enrico Pescatore, genovês)',None); corta('1211-1224','GRC',CRE,'República de Veneza',None)
CFU=NE['GRC'].intersection(box(19.3,39.3,20.15,39.95)); corta('1204-1206','GRC',CFU,'Corfu (Leone Vetrano)',None); corta('1207-1213','GRC',CFU,'República de Veneza',None); corta('1214','GRC',CFU,EP1,None); corta('1215-1224','GRC',CFU,EPT,None)
corta('1204-1206','GRC',NE['GRC'].intersection(box(24.2,36.3,26.1,38.05)),'Cíclades (senhores gregos)',None); corta('1204-1223','GRC',NE['GRC'].intersection(unary_union([box(25.8,38.85,26.7,39.45),box(25.75,38.1,26.25,38.65),box(26.55,37.6,27.1,37.85)])),LAT_,None); corta('1204-1224','GRC',bola(28.0,36.2,.35),'Rodes (família Gabalas)',None)
for q in T_('Ragusa','República de Ragusa'): print('Ragusa em 1225:',q)
# --- Levante: o sultão al-Adil até agosto de 1218; Alepo, Hama e Homs autônomas; Jafa e Sídon muçulmanas até 1204; Damieta dos cruzados de novembro de 1219 a setembro de 1221
AAD='Sultanato Aiúbida (Al-Adil)'; REJ=um('Reino de Jerusalém'); [ren('1200-1217',n,AAD) for n in T_('Sultanato Aiúbida do Egito','Aiúbidas de Damasco','Aiúbidas da Jazira')]
corta('1200-1203','ISR LBN PSX',bola(34.78,32.0,.17).union(bola(35.4,33.55,.15)),AAD,[REJ]); corta('1219-1220','EGY',bola(31.81,31.42,.15),'Damieta (Quinta Cruzada)',None)
# --- Java: Kediri até a batalha de Ganter (1222)
[ren('1200-1221',n,'Reino de Kediri') for n in T_('Reino de Singhasari')]
# --- Gana antiga: Koumbi Saleh até Sumanguru tomá-la (por volta de 1203)
KSL=NE['MRT'].intersection(bola(-7.97,15.77,1.4)); corta('1200-1202','MRT',KSL,'Império de Gana',None); corta('1203-1224','MRT',KSL,'Império Sosso',None)
exec(open('africa64.py').read())
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0] in '?*': print('SEM NOME',y,a,n)
