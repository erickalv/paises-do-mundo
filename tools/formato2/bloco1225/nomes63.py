# Correções dos nomes por peça, 1225-1249. A divisão parte da de 1250 já corrigida (bloco 1250-1274) e muda só o que era diferente.
# Datas em 31/dez; artigos citados em docs/decisoes/2026-12-23-bloco-1225-1249.md.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Brandemburgo-Prússia'
T='1225-1249'; COI='Índia (Companhia Inglesa das Índias Orientais)'; NADA=None   # NADA: fica o mapa do app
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
def quem(n,ano=1250): return ' '.join(a for a in divide(ano) if a!='Z' and any(x==n for x,_,_ in divide(ano)[a]))   # países em que o nome aparece
def pt(f,txt):
    '''"lon lat;lon lat" -> pontos da facção f'''
    return [(*map(float,q.split()),f) for q in txt.split(';')]
bola=lambda x,y,r:Point(x,y).buffer(r)
def km(n,g): print(n,'km²',round(km2(g))); return g
d62(T,' '.join(a for a in divide(1250) if a!='Z'))
RFE='Reino da França'; ESPA='Espanha'; RDN='República das Duas Nações'; DSA='Ducado de Saboia'; VEN='República de Veneza'; CZA='Czarado da Rússia'; NLS='República das Sete Províncias Unidas'; PIN='Povos indígenas do interior da América do Norte'; SUE='Suécia'; DNO='Dinamarca-Noruega'
MOG='Império Mogol'; RAJ0='Reinos rajputes (vassalos do Império Mogol)'; RAJ='Reinos rajputes (tributários dos maratas)'; BG0='Nababado de Bengala'; PER='Pérsia'; PBE='Países Baixos Espanhóis'; SAX='Eleitorado da Saxônia'; PBH='Países Baixos dos Habsburgo'; SOVI='Antiga Confederação Suíça'; SOF='Saboia (ocupação francesa)'; EPA='Estados Papais'
GDL,POL_='Grão-Ducado da Lituânia','Reino da Polônia'; RJP='Reinos rajputes (Mewar, Marwar, Amber e outros)'; MOI='Império Suri'
def ren(t,de,novo,paises=None):
    """troca o nome em todos os países onde ele aparece em 1250"""
    p=' '.join(paises) if isinstance(paises,list) else paises or quem(de)
    if not p: print('SEM EFEITO',t,de,'(não existe em 1250)'); return
    corta(t,p,None,novo,[de])
GPM='Grão-Principado de Moscou'
def tem(ini,ano=1250): return sorted({n for a in divide(ano) if a!='Z' for n,_,_ in divide(ano)[a] if n and n.startswith(ini)})   # nomes de 1250 que começam assim
def novo(nome,ano,*p):
    """a forma do OHM já repartida ou, se o país não a tem, a forma inteira"""
    try: return ohm(nome,ano,*p).buffer(.01)
    except AssertionError: return unary_union([r['g'] for r in OH.values() if r['n']==nome and r['y0']<=ano<=r['y1']]).buffer(.01)
def em(cc,*q): return NE[cc].intersection(unary_union([bola(*p) for p in q]))
def um(ini,*alt):
    """o primeiro nome de 1250 que começa assim"""
    for q in (ini,)+alt:
        l=tem(q)
        if l: return l[0]
    print('NOME NÃO ACHADO',ini); return ini
HOO='Horda de Ouro'; BIZ='Império Bizantino'; NIC='Império de Niceia'; T_=lambda *p: sorted({n for q in p for n in tem(q)})   # todos os nomes de 1250 que começam assim
def rt(t,p,novo_):
    """troca o nome de tudo o que em 1250 começa por p"""
    for n in T_(*([p] if isinstance(p,str) else p)): ren(t,n,novo_)
def seq(p,*l):
    """uma lista de (anos, nome) para tudo o que em 1250 começa por p"""
    for t,n in l: rt(t,p,n)
IMG='Império Mongol'; CHA='Canato de Chagatai'; MAM='Sultanato Mameluco'; CUM='Cumânia (confederação cumana)'; ALM='Califado Almóada'
# --- Estepe: cumanos a oeste do Volga até as campanhas de 1237-1239 e até 1241 no baixo Danúbio; Bulgária do Volga até 1236; a Horda de Ouro só depois da volta de Batu (1242)
corta('1225-1238','RUS UKR',box(26,43,40.5,53),CUM,[HOO]); corta('1225-1236','RUS KAZ',box(40.5,43,51.5,51.6),CUM,[HOO]); corta('1225-1240','ROU MDA BGR',None,CUM,[HOO]); corta('1225-1235','RUS',cl('Volga Bulgaria',1230),'Bulgária do Volga',None); ren('1225-1241',HOO,IMG)
# Quersoneso e a Gótia pagam tributo a Trebizonda (guerra de Sinope pelo navio do tributo, 1223-1228), até a conquista mongol da Crimeia (1239)
corta('1225-1238','UKR RUS',bola(33.5,44.62,.3),'Império de Trebizonda',None)
# --- China: Xia Ocidental até setembro de 1227; Jin em Henan até a queda de Kaifeng (1233) e em Shaanxi até 1231; Xia Oriental de Puxian Wannu até 1233; Song por ano
SNG='Dinastia Song (sul)'
for y in range(1225,1250): corta(str(y),'CHN',cl('Southern Song',y).intersection(NE['CHN']),SNG,None)
corta('1225-1249','CHN',adm('CHN','Yunnan'),'Reino de Dali',None); XIA_=cl('Western Xia',1210); corta('1225','CHN MNG',XIA_,'Xia Ocidental (tangutes)',[IMG]); corta('1226','CHN MNG',XIA_.intersection(box(105,36.6,109,40)),'Xia Ocidental (tangutes)',[IMG])   # em 1226 caíram Khara-Khoto, Ganzhou, Suzhou e Xiliang; a forma da Cliopatria de 1216-1226 está fora do lugar
HEN=adm('CHN','Henan').union(NE['CHN'].intersection(box(116,33.4,118.4,34.9))); corta('1225-1232','CHN',HEN,'Dinastia Jin',[IMG]); corta('1225-1230','CHN',adm('CHN','Shaanxi').intersection(box(105,33.6,111.5,38)).union(NE['CHN'].intersection(box(104.6,34.2,108,36))),'Dinastia Jin',[IMG])
corta('1225-1232','CHN RUS',NE['CHN'].intersection(box(126.2,41.3,135.2,47)).union(NE['RUS'].intersection(box(130.4,42.2,135.5,45.8))),'Xia Oriental (Puxian Wannu)',None)
GOR=um('Goryeo','Reino de Goryeo'); corta('1225-1249','PRK KOR',NE['PRK'].intersection(box(124,37.5,130.8,40.9)),GOR,None)
# --- França: Toulouse de Raimundo VII até setembro de 1249; o Venaissin com o papa de 1229 a 1234; o baixo Languedoc até a cruzada de Luís VIII (1226); Bretanha, Provença, Flandres e Franco-Condado
TOA='Condado de Toulouse (Afonso de Poitiers)'; TOR='Condado de Toulouse (Raimundo VII)'; ren('1225-1248',TOA,TOR); corta('1229-1233','FRA',adm('FRA','Vaucluse'),'Condado Venaissino (Estados Papais)',[TOR])
corta('1225','FRA',adm('FRA','Gard'),TOR,[RFE]); corta('1225','FRA',adm('FRA','Aude').union(adm('FRA','Hérault').intersection(box(2.5,43,3.4,44))),'Carcassonne e Béziers (Trencavel)',[RFE])
seq('Ducado da Bretanha',('1225-1236','Ducado da Bretanha (Pedro Mauclerc)'),('1237-1249','Ducado da Bretanha (João I)')); seq('Condado da Provença',('1225-1244','Condado da Provença (Raimundo Berengário IV)'))
seq('Condado de Flandres',('1225-1243','Condado de Flandres (Joana)'),('1244-1249','Condado de Flandres (Margarida)')); seq('Franco-Condado',('1225-1233','Franco-Condado (Otão II da Merânia)'),('1234-1247','Franco-Condado (Otão III da Merânia)'))
seq('Condado da Holanda',('1225-1233','Condado da Holanda (Florêncio IV)')); seq('Ducado de Brabante',('1225-1234','Ducado de Brabante (Henrique I)'),('1235-1247','Ducado de Brabante (Henrique II)'))
[ren('1225-1236',n,'Reino da França') for n in T_('Artois')]
seq('Condado de Luxemburgo',('1225-1246','Condado de Luxemburgo (Ermesinda)'))
# --- Império: Baviera, Boêmia, Áustria dos Babenberg até junho de 1246, Turíngia dos ludovíngios até fevereiro de 1247
seq('Ducado da Baviera',('1225-1230','Ducado da Baviera (Luís I)')); seq('Reino da Boêmia',('1225-1229','Reino da Boêmia (Otacar I)'))
seq('Ducado da Áustria',('1225-1229','Áustria e Estíria (Leopoldo VI)'),('1230-1245','Áustria e Estíria (Frederico II, o Belicoso)'))
TMN=um('Turíngia e Meissen'); corta('1225-1246','DEU',adm('DEU','Thüringen'),'Landgraviato da Turíngia (ludovíngios)',[TMN]); seq('Hesse',('1225-1246','Landgraviato da Turíngia (ludovíngios)')); seq('Landgraviato de Hesse',('1225-1246','Landgraviato da Turíngia (ludovíngios)')); ren('1225-1246',TMN,'Marca de Meissen (Henrique, o Ilustre)')
seq('Tirol',('1225-1249','Tirol (Alberto III)'))
# --- Itália: Frederico II na Sicília; Ezzelino em Verona e Vicenza desde 1236, em Pádua desde 1237, em Belluno desde 1249; Alberico em Treviso desde 1239
seq('Reino da Sicília',('1225-1249','Reino da Sicília (Frederico II)'))
EZZ='Senhorio de Ezzelino III da Romano'
corta('1225-1235','ITA',adm('ITA','Verona'),'Comuna de Verona',[EZZ]); corta('1225-1235','ITA',adm('ITA','Vicenza'),'Comuna de Vicenza',[EZZ]); corta('1225-1236','ITA',adm('ITA','Padova'),'Comuna de Pádua',[EZZ]); corta('1225-1248','ITA',adm('ITA','Belluno'),'Bispado de Belluno',[EZZ]); corta('1225-1238','ITA',adm('ITA','Treviso'),'Comuna de Treviso',None)
# --- Ibéria: Leão e Castela separados até setembro de 1230; almóadas até 1228; Ibn Hud até 1238; Valência de Zayyan; os nacéridas desde 1232 e em Granada desde 1238
CAS=um('Coroa de Castela'); GRA=um('Reino de Granada','Emirado de Granada'); ARA=um('Coroa de Aragão'); PT_='Reino de Portugal'; IBH='Taifa de Múrcia (Ibn Hud)'; VLZ='Taifa de Valência (Zayyan)'; SVL='Sevilha (governo próprio)'; NIB='Taifa de Niebla (Ibn Mahfuz)'
for y in range(1225,1230): corta(str(y),'ESP',cl('Kingdom of León',y),'Reino de Leão',[CAS])
ren('1225-1229',CAS,'Reino de Castela'); e_=lambda *n:adm('ESP',*n)
corta('1225-1228','ESP',e_('Cáceres').intersection(box(-7.6,39,-5,39.75)),ALM,None); corta('1225-1227','ESP',e_('Badajoz'),ALM,None); corta('1228-1229','ESP',e_('Badajoz'),IBH,None)
corta('1225-1227','ESP',e_('Huelva','Sevilla','Cádiz','Córdoba','Granada','Málaga','Almería','Murcia'),ALM,None); corta('1228-1235','ESP',e_('Córdoba'),IBH,None); corta('1228-1237','ESP',e_('Huelva','Sevilla','Cádiz','Granada','Málaga','Almería','Murcia'),IBH,None)
corta('1238-1247','ESP',e_('Sevilla','Cádiz','Huelva'),SVL,None); corta('1238-1247','ESP',bola(-5.5,36.08,.25).union(bola(-5.3,36.45,.3)),GRA,None); corta('1234-1247','ESP',e_('Huelva').intersection(box(-7.6,36.9,-6.4,37.75)),NIB,None); corta('1238-1249','ESP',e_('Granada','Málaga','Almería'),GRA,None); corta('1238-1242','ESP',e_('Murcia'),'Taifa de Múrcia',None)
JAN=e_('Jaén').intersection(box(-4.4,37.85,-2.3,38.6)); JAS=e_('Jaén').difference(box(-4.4,37.85,-2.3,38.6)); corta('1225-1226','ESP',JAN,ALM,None); corta('1225-1227','ESP',JAS,ALM,None); corta('1228-1231','ESP',JAS,IBH,None); corta('1232-1245','ESP',JAS,GRA,None)
ALB_=e_('Albacete').difference(bola(-2.49,38.67,.4)); corta('1225-1227','ESP',ALB_,ALM,None); corta('1228-1237','ESP',ALB_,IBH,None); corta('1238-1240','ESP',ALB_,'Taifa de Múrcia',None)
ALS,ALN=e_('Alicante').intersection(box(-1.2,37.8,-.05,38.55)),e_('Alicante').intersection(box(-1.2,38.55,.3,39)); corta('1225-1227','ESP',ALS,ALM,None); corta('1228-1237','ESP',ALS,IBH,None); corta('1238-1242','ESP',ALS,'Taifa de Múrcia',None); corta('1225-1228','ESP',ALN.union(e_('Valencia','Castellón')),ALM,None); corta('1229-1232','ESP',ALN.union(e_('Valencia','Castellón')),VLZ,None); corta('1233-1237','ESP',ALN.union(e_('Valencia')),VLZ,None); corta('1238-1243','ESP',ALN,'Dénia (governo muçulmano)',None)
corta('1225-1228','ESP',NE['ESP'].intersection(box(2.2,39.1,3.6,40.0)),ALM,None); corta('1225-1230','ESP',NE['ESP'].intersection(box(3.7,39.7,4.5,40.2)),ALM,None); corta('1225-1234','ESP',NE['ESP'].intersection(box(1.0,38.5,1.8,39.2)),ALM,None)
BJ,FA=adm('PRT','Beja'),adm('PRT','Faro'); corta('1225-1227','PRT',BJ.union(FA),ALM,None); corta('1228-1233','PRT',BJ.union(FA),IBH,None); corta('1234-1237','PRT',BJ.intersection(box(-9,37,-7.75,38.2)).union(FA),NIB,None); corta('1238-1241','PRT',FA,NIB,None); corta('1242-1248','PRT',FA.intersection(box(-9.1,36.9,-7.8,37.6)),NIB,None)
CEU=bola(-5.32,35.89,.13).union(bola(-5.8,35.75,.2)); corta('1225-1248','MAR ESP',CEU,ALM,None)
# --- Norte: Livônia dos Irmãos da Espada até a batalha de Saule (setembro de 1236); Estônia do norte deles de 1227 a 1238; Saaremaa até o inverno de 1227; curônios até 1230; Häme até 1249
ESD='Irmãos Livônios da Espada'; LVO=T_('Livônia','Ordem da Liv','Estado da Ordem da Liv'); [ren('1225-1236',n,ESD) for n in LVO]; [ren('1227-1237',n,ESD) for n in T_('Estônia','Ducado da Estônia')]
corta('1225-1226','EST',NE['EST'].intersection(box(21.6,57.8,23.35,59.1)),'Saaremaa (estonianos)',None); corta('1225-1229','LVA',NE['LVA'].intersection(box(20.8,56.2,22.9,57.8)),'Curônios',None)
corta('1225-1248','FIN',NE['FIN'].intersection(box(23.4,60.75,26.6,62.6)),'Häme (tavastianos)',None)
# --- Bálcãs: Teodoro de Tessalônica até Klokotnitsa (março de 1230); a Bulgária de João Asen II, Calimã e Miguel II; Niceia na Trácia desde 1235 e na Macedônia desde dezembro de 1246; o Império Latino
EUR_T=Polygon([(25.5,40.02),(26.15,40.02),(26.42,40.2),(26.75,40.42),(27.3,40.72),(28.0,40.85),(28.98,40.98),(29.04,41.08),(29.15,41.25),(29.1,42.2),(25.5,42.2)]); TSS='Império de Tessalônica (Teodoro)'; TSD='Império de Tessalônica'; BUY=(('1230-1240','Império Búlgaro (João Asen II)'),('1241-1245','Império Búlgaro (Calimã I)')); g_=lambda *n:adm('GRC',*n)
seq('Império Búlgaro',('1225-1240','Império Búlgaro (João Asen II)'),('1241-1245','Império Búlgaro (Calimã I)'),('1246-1249','Império Búlgaro (Miguel II Asen)'))
TRA=NE['GRC'].intersection(box(23.3,40.55,26.7,41.8)); ROD=NE['BGR'].intersection(box(22.3,41.2,26.6,42.15)); EDI=NE['TUR'].intersection(box(26.0,40.95,27.0,42.1)); MKD_=NE['MKD']; WMK=g_('Dytiki Makedonia'); TSL=g_('Thessalia'); CMK=g_('Kentriki Makedonia').intersection(box(21.9,39.9,24.4,41.2)); EPR=g_('Ipeiros')
corta('1225-1229','GRC BGR TUR MKD',unary_union([TRA,ROD,EDI,MKD_,WMK,TSL,CMK,EPR]),TSS,None)
for t_,n_ in BUY: corta(t_,'GRC BGR TUR MKD',unary_union([TRA.difference(CMK),ROD,EDI,MKD_,WMK]),n_,None)
corta('1230-1245','GRC',CMK,TSD,None); corta('1230-1240','GRC',TSL,TSD,None)
corta('1225-1227','BGR',NE['BGR'].intersection(box(23.1,41.35,24.6,41.95)),'Ródope (Alexis Slav)',None); corta('1225-1229','BGR',NE['BGR'].intersection(box(24.2,41.95,25.4,42.45)),'Ducado de Filipópolis (Império Latino)',None)
corta('1225-1234','MRT',NE['MRT'].intersection(bola(-7.97,15.77,1.4)),'Império Sosso',None)
LAT=NE['TUR'].intersection(box(27.0,40.0,29.2,42.1)).difference(NE['TUR'].intersection(box(26,39.8,29.4,40.42))); GAL=NE['TUR'].intersection(Polygon([(26.1,40.0),(26.4,40.2),(26.8,40.5),(27.4,40.75),(27.4,40.98),(26.0,40.7)]))
corta('1225-1234','TUR',LAT.intersection(EUR_T).union(GAL),'Império Latino',None); corta('1235-1246','TUR',LAT.intersection(EUR_T).difference(GAL),'Império Latino',None); corta('1247-1249','TUR',NE['TUR'].intersection(box(28.0,40.95,29.12,41.35)),'Império Latino (Constantinopla)',None)
corta('1225-1247','GRC',bola(28.0,36.2,.35),'Rodes (família Gabalas)',None); corta('1248-1249','GRC',bola(28.0,36.2,.35),'Rodes (Gênova)',None)
# --- Rússia: Tver separada de Vladimir por volta de 1246
[ren('1225-1245',n,GPM) for n in T_('Grão-Principado de Tver','Principado de Tver')]
# --- Cáucaso: Tbilisi tomada por Jalal al-Din em março de 1226 e perdida em 1230
corta('1226-1229','GEO',NE['GEO'].intersection(box(44.1,41.1,46.7,42.1)),'Império Corásmio (Jalal al-Din)',None)
# --- Levante: os reinos aiúbidas; Jerusalém franca de 1229 a 1239 e de 1241 a agosto de 1244; Damasco com o Egito desde outubro de 1245
AYB=um('Aiúbidas de Damasco e Alepo'); EGA='Sultanato Aiúbida do Egito'; DAM='Aiúbidas de Damasco'; ALP='Aiúbidas de Alepo'; ASH='Aiúbidas da Jazira (Al-Ashraf Musa)'; REJ=um('Reino de Jerusalém')
s_=lambda *n:adm('SYR',*n); [ren('1225-1249',n,EGA) for n in T_('Sultanato Mameluco')]
JAZ=NE['SYR'].intersection(box(38.6,34.9,42.5,37.4)); NOR=NE['SYR'].intersection(box(35.7,35.5,38.6,36.95))
corta('1225-1228','SYR',JAZ,ASH,[AYB]); corta('1229-1239','SYR',JAZ,EGA,[AYB]); corta('1240-1249','SYR',JAZ,ALP,[AYB]); corta('1225-1249','SYR',NOR,ALP,[AYB])
HMS=bola(36.72,34.73,.28); corta('1225-1247','SYR',HMS,'Homs (aiúbidas)',None); corta('1248-1249','SYR',HMS,ALP,None); corta('1225-1249','SYR',bola(36.75,35.13,.22),'Hama (aiúbidas)',None)
KRK='Emirado de Kerak (An-Nasir Dawud)'; KER=NE['JOR'].intersection(box(34.9,29.1,37.2,31.9)); [ren(t_,n,KRK if t_=='1229-1248' else DAM if t_=='1225-1228' else EGA) for n in T_('Emirado de Kerak') for t_ in ('1225-1228','1229-1248','1249')]
corta('1229-1246','PSX',NE['PSX'].intersection(box(34.8,31.3,35.7,32.7)),KRK,[AYB]); corta('1239-1240 1244-1246','ISR PSX',bola(35.2,31.77,.12),KRK,None)
ren('1225-1244',AYB,DAM); ren('1245-1249',AYB,EGA)
def fr(t,*q): corta(t,'ISR LBN PSX',unary_union([bola(x,y,r) for x,y,r in q]),REJ,None)
fr('1229-1238',(35.2,31.77,.1),(35.0,31.87,.1),(34.85,31.95,.08)); fr('1241-1243',(35.2,31.77,.1),(35.0,31.87,.1),(34.85,31.95,.08)); fr('1229-1249',(35.29,32.7,.08)); fr('1241-1246',(35.5,32.8,.12),(34.56,31.67,.08))
corta('1249','EGY',bola(31.81,31.42,.15),'Damieta (cruzados de Luís IX)',None)
# --- Sudeste da Ásia: Sukhothai só desde 1238; antes, governador khmer
KHM=um('Império Khmer','Reino do Camboja'); [ren('1225-1237',n,KHM) for n in T_('Reino de Sukhothai','Sukhothai')]
exec(open('africa63.py').read())
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0] in '?*': print('SEM NOME',y,a,n)
