# Correções dos nomes por peça, 1400-1424. A divisão parte da de 1425 já corrigida (bloco 1425-1449) e muda só o que era diferente.
# Datas em 31/dez; artigos citados em docs/decisoes/2026-12-23-bloco-1400-1424.md.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Brandemburgo-Prússia'
T='1400-1424'; COI='Índia (Companhia Inglesa das Índias Orientais)'; NADA=None   # NADA: fica o mapa do app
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
def quem(n,ano=1425): return ' '.join(a for a in divide(ano) if a!='Z' and any(x==n for x,_,_ in divide(ano)[a]))   # países em que o nome aparece
def pt(f,txt):
    '''"lon lat;lon lat" -> pontos da facção f'''
    return [(*map(float,q.split()),f) for q in txt.split(';')]
bola=lambda x,y,r:Point(x,y).buffer(r)
def km(n,g): print(n,'km²',round(km2(g))); return g
d55(T,' '.join(a for a in divide(1425) if a!='Z'))
RFE='Reino da França'; ESPA='Espanha'; RDN='República das Duas Nações'; DSA='Ducado de Saboia'; VEN='República de Veneza'; CZA='Czarado da Rússia'; NLS='República das Sete Províncias Unidas'; PIN='Povos indígenas do interior da América do Norte'; SUE='Suécia'; DNO='Dinamarca-Noruega'
MOG='Império Mogol'; RAJ0='Reinos rajputes (vassalos do Império Mogol)'; RAJ='Reinos rajputes (tributários dos maratas)'; BG0='Nababado de Bengala'; PER='Pérsia'; PBE='Países Baixos Espanhóis'; SAX='Eleitorado da Saxônia'; PBH='Países Baixos dos Habsburgo'; SOVI='Antiga Confederação Suíça'; SOF='Saboia (ocupação francesa)'; EPA='Estados Papais'
GDL,POL_='Grão-Ducado da Lituânia','Reino da Polônia'; RJP='Reinos rajputes (Mewar, Marwar, Amber e outros)'; MOI='Império Suri'
def ren(t,de,novo,paises=None):
    """troca o nome em todos os países onde ele aparece em 1425"""
    p=' '.join(paises) if isinstance(paises,list) else paises or quem(de)
    if not p: print('SEM EFEITO',t,de,'(não existe em 1425)'); return
    corta(t,p,None,novo,[de])
GPM='Grão-Principado de Moscou'
def tem(ini,ano=1425): return sorted({n for a in divide(ano) if a!='Z' for n,_,_ in divide(ano)[a] if n and n.startswith(ini)})   # nomes de 1425 que começam assim
def novo(nome,ano,*p):
    """a forma do OHM já repartida ou, se o país não a tem, a forma inteira"""
    try: return ohm(nome,ano,*p).buffer(.01)
    except AssertionError: return unary_union([r['g'] for r in OH.values() if r['n']==nome and r['y0']<=ano<=r['y1']]).buffer(.01)
def em(cc,*q): return NE[cc].intersection(unary_union([bola(*p) for p in q]))
# (Horda de Ouro, Moscou, Tver, Riazã, Novgorod e Pskov como em 1425; Smolensk e Samogícia em 'les')
# --- Boêmia: Venceslau IV até agosto de 1419; hussitas desde 1420; Morávia de Jobst até janeiro de 1411 e de Alberto V só desde outubro de 1423
ALB='Ducado da Áustria e Morávia (Alberto V)'; HUS='Boêmia (hussitas)'; SIL='Silésia e Lusácia (Sigismundo)'; BOL='Reino da Boêmia (dinastia de Luxemburgo)'
ren('1400-1419',HUS,BOL); ren('1400-1419',SIL,BOL); corta('1400-1410','CZE',None,'Margraviato da Morávia (Jobst)',[ALB]); corta('1411-1419','CZE',None,BOL,[ALB]); corta('1420-1422','CZE',None,'Morávia (Sigismundo)',[ALB])
corta('1400-1422','AUT',None,'Ducado da Áustria (Alberto IV e Alberto V)',[ALB])
TIR='Tirol e Áustria Anterior (Frederico IV)'; corta('1400-1414','CHE',adm('CHE','Aargau'),TIR,tem('Antiga Conf')); ren('1400-1405',TIR,'Tirol e Áustria Anterior (Leopoldo IV)')
# --- Turíngia de Baltazar até maio de 1406; Saxe-Wittenberg dos ascânios até novembro de 1422 e os Wettin eleitores só desde janeiro de 1423
TUR_='Landgraviato da Turíngia (Frederico, o Pacífico)'; ren('1400-1405',TUR_,'Landgraviato da Turíngia (Baltazar)')
SXW=em('DEU',(12.65,51.87,.36),(13.1,51.75,.27),(12.6,52.14,.16)); MEI='Margraviato de Meissen (Wettin)'
corta('1400-1422','DEU',SXW,'Eleitorado da Saxônia (ascânios)',[SAX]); ren('1400-1422',SAX,MEI)
# --- Palatinado indiviso até a morte do rei Roberto (maio de 1410); Neumark da Ordem só desde 1402; Gueldres e Jülich com o mesmo duque até junho de 1423
PAL=[n for n in tem('Eleitorado do Palatinado')+tem('Ducado do Palatinado')+tem('Condado do Palatinado')+tem('Palatinado')]
for n in PAL: corta('1400-1409','DEU FRA',None,'Eleitorado do Palatinado (indiviso)',[n])
NMK=box(14.2,52.45,16.1,53.35); corta('1400-1401','POL',NMK,'Eleitorado de Brandemburgo',tem('Estado da Ordem'))
GUE='Ducado de Gueldres'; JUB=tem('Ducados de Jülich')+tem('Ducado de Jülich'); GJ='Ducados de Gueldres e Jülich'
corta('1400-1422','DEU NLD BEL',box(5.4,50.2,6.82,51.6),GJ,JUB); ren('1400-1422',GUE,GJ); [ren('1400-1422',n,'Ducado de Berg') for n in JUB]
# --- Estado borgonhês: Filipe, o Ousado, até abril de 1404; João sem Medo até setembro de 1419
BF='Estado Borgonhês (Filipe, o Bom)'; BFO,BFJ='Estado Borgonhês (Filipe, o Ousado)','Estado Borgonhês (João sem Medo)'; ren('1400-1403',BF,BFO); ren('1404-1418',BF,BFJ)
LUXI='Ducado de Luxemburgo (Isabel de Görlitz)'; ren('1400-1401 1407-1410',LUXI,'Ducado de Luxemburgo (Jobst da Morávia)'); ren('1402-1406',LUXI,'Ducado de Luxemburgo (Luís de Orléans)')
HZH='Holanda, Zelândia e Hainaut (Jacqueline da Baviera)'; ren('1400-1416',HZH,'Holanda, Zelândia e Hainaut (Wittelsbach)'); corta('1419-1424','NLD',None,'Holanda e Zelândia (João da Baviera)',[HZH]); corta('1419-1424','BEL FRA',None,'Condado de Hainaut (Jacqueline da Baviera)',[HZH])
SHH='Schleswig e Holstein (Henrique IV)'; ren('1400-1403',SHH,'Schleswig e Holstein (Gerardo VI)')
# --- Escandinávia: Margarida I até outubro de 1412; Gotlândia da Ordem Teutônica até setembro de 1408; o Assentamento Oriental da Groenlândia até cerca de 1408
SWK='Suécia (União de Kalmar, sob Érico da Pomerânia)'; SWM='Suécia (União de Kalmar, sob Margarida I)'; ren('1400-1411',SWK,SWM)
corta('1400-1407','SWE',NE['SWE'].intersection(box(17.9,56.8,19.6,58.1)),'Gotlândia (Ordem Teutônica)',[SWM]+tem('Reino da Dinamarca')+tem('Dinamarca'))
corta('1400-1407','GRL',novo('Eastern Settlement',1405),'Assentamento Oriental da Groenlândia (Noruega)')
# --- Itália: Gian Galeazzo Visconti até setembro de 1402 e o desmanche do ducado; Veneza em Vicenza e Belluno (1404), Verona e Pádua (1405), Friuli (1420)
MIV='Ducado de Milão (Visconti)'; EPA='Estados Papais'; FLO=tem('República de Florença')[0]; MNF=tem('Marquesado de Monferrato'); SAB=tem('Ducado de Saboia')
VCB=adm('ITA','Vicenza','Belluno'); VRN,PDV=adm('ITA','Verona'),adm('ITA','Padova'); CAR='Senhorio de Pádua (Carrara)'
corta('1400-1403','ITA',VCB.union(VRN),MIV,[VEN]); corta('1404','ITA',VRN,CAR,[VEN]); corta('1400-1404','ITA',PDV,CAR,[VEN])
corta('1400-1419','ITA SVN',adm('ITA','Udine','Pordenone','Gorizia').union(bola(12.35,46.45,.2)),'Patriarcado de Aquileia',[VEN])
corta('1404-1420','ITA',adm('ITA','Brescia'),'Senhorio de Brescia e Bérgamo (Pandolfo Malatesta)',[MIV,VEN]); corta('1407-1418','ITA',adm('ITA','Bergamo'),'Senhorio de Brescia e Bérgamo (Pandolfo Malatesta)',[MIV,VEN])
corta('1403-1419','ITA',adm('ITA','Cremona').difference(bola(9.69,45.36,.13)),'Senhorio de Cremona (Cavalcabò e Fondulo)',[MIV]); corta('1403-1422','ITA',bola(9.69,45.36,.12),'Senhorio de Crema (Benzoni)',[MIV,VEN])
corta('1403-1415','ITA',bola(9.5,45.28,.15),'Senhorio de Lodi (Vignati)',[MIV]); corta('1408-1415','ITA',adm('ITA','Como'),'Senhorio de Como (Rusca)',[MIV])
corta('1404-1411','ITA',unary_union([bola(8.62,44.91,.17),bola(8.87,44.9,.12),bola(8.62,45.45,.2)]),'Senhorio de Facino Cane (Alessandria, Tortona e Novara)',[MIV])
EST=(tem('Ducado de Ferrara')+tem('Ferrara')+tem('Marquesado de Ferrara'))[0]; PAR=adm('ITA','Parma'); REG=adm('ITA','Reggio Emilia'); corta('1404-1408','ITA',PAR,'Parma e Reggio (Ottobuono Terzi)',[MIV]); corta('1400-1403','ITA',REG,MIV,[EST]); corta('1404-1408','ITA',REG,'Parma e Reggio (Ottobuono Terzi)',[EST]); corta('1409-1419','ITA',PAR,EST,[MIV])
corta('1404-1416','ITA',adm('ITA','Vercelli').difference(bola(8.0,45.75,.2)),MNF[0],[MIV])
PIS=adm('ITA','Pisa').union(adm('ITA','Livorno').intersection(box(10.2,43.4,10.6,43.7))); corta('1400-1401','ITA',PIS,MIV,[FLO]); corta('1402-1404','ITA',PIS,'Senhorio de Pisa (Gabriele Maria Visconti)',[FLO]); corta('1405','ITA',PIS,'República de Pisa',[FLO])
for n in tem('República de Siena'): ren('1400-1403',n,MIV)
PER_=adm('ITA','Perugia').difference(bola(12.58,43.35,.12)); corta('1400-1402','ITA',PER_,MIV,[EPA]); corta('1408-1413','ITA',PER_,'Roma e Úmbria (Ladislau de Nápoles)',[EPA]); corta('1416-1423','ITA',PER_,'Perugia (Braccio da Montone)',[EPA])
corta('1408-1409 1413','ITA',adm('ITA','Roma','Latina','Frosinone','Terni'),'Roma e Úmbria (Ladislau de Nápoles)',[EPA])
BLN=unary_union([d3(n,1450,'ITA') for n in tem('Bolonha',1450)]); COB='Comuna de Bolonha'; corta('1400 1411 1416-1419','ITA',BLN,COB,[EPA]); corta('1401','ITA',BLN,'Bolonha (Giovanni Bentivoglio)',[EPA]); corta('1402','ITA',BLN,MIV,[EPA])
FRL,IML=d3('Forlì (Ordelaffi)',1450,'ITA'),d3('Imola (Manfredi)',1450,'ITA'); corta('1400-1404 1411-1422','ITA',FRL,'Forlì (Ordelaffi)',[EPA,MIV]); corta('1405-1410','ITA',FRL,EPA,[MIV]); corta('1400-1423','ITA',IML,'Imola (Alidosi)',[EPA,MIV])
GNM='Gênova (sob o duque de Milão)'; ren('1400-1408',GNM,'Gênova (domínio francês)'); ren('1409-1412',GNM,'Gênova (sob o marquês de Monferrato)'); ren('1413-1420',GNM,'República de Gênova')
corta('1400-1417','ITA',adm('ITA','Turin').intersection(box(7.0,44.6,8.0,45.17)),'Piemonte (Saboia-Acaia)',SAB); corta('1400','FRA',adm('FRA','Haute-Savoie'),'Condado de Genebra',SAB)
for n in SAB: ren('1400-1415',n,'Condado de Saboia')
corta('1400','FRA',NE['FRA'].intersection(box(8.4,41.2,9.7,43.1)).difference(bola(9.16,41.4,.1)).difference(bola(8.75,42.56,.09)),'Córsega (Arrigo della Rocca)',tem('Gênova')+tem('República de Gênova')+tem('Córsega')+['Gênova (domínio francês)','República de Gênova'])   # até a morte dele, em junho de 1401
# --- Leventina: de Uri e Obwalden de 1403 a 1422; Bellinzona dos Sacco de 1403 a 1419 e dos suíços de 1419 a 1422
LVT=adm('CHE','Ticino').intersection(box(8.3,46.3,8.93,46.65)); BLZ=bola(9.03,46.19,.09); corta('1403-1421','CHE',LVT,tem('Antiga Conf')[0],[MIV]); corta('1419-1421','CHE',BLZ,tem('Antiga Conf')[0],[MIV])
# --- Sicília de Martim, o Jovem, até julho de 1409; Arborea até a venda de 1420; Antequera de Granada até setembro de 1410; Ceuta até agosto de 1415; Madeira sem colonos até 1419
CAS,ARA,GRA='Coroa de Castela','Coroa de Aragão','Emirado de Granada'; SIC=adm('ITA','Agrigento','Caltanissetta','Catania','Enna','Messina','Palermo','Ragusa','Siracusa','Trapani')
corta('1400-1408','ITA MLT',SIC.union(NE['MLT']),'Reino da Sicília (Martim, o Jovem)',[ARA]); SRD=NE['ITA'].intersection(box(8.0,38.8,9.95,41.35)); ALG=bola(8.32,40.56,.1); CGL=bola(9.13,39.22,.14)
corta('1400-1408','ITA',SRD.difference(ALG).difference(CGL),'Julgado de Arborea',[ARA]); corta('1409','ITA',novo('Judicate of Arborea',1410),'Julgado de Arborea',[ARA]); corta('1410-1419','ITA',SRD.intersection(bola(8.62,40.78,.33)).difference(ALG),'Julgado de Arborea',[ARA])   # a ilha toda menos Cagliari e Alghero até Sanluri (junho de 1409); Oristano rende-se em 1410 e a corte fica em Sassari até 1420
corta('1400-1409','ESP',bola(-4.56,37.03,.2),GRA,[CAS]); CEU=tem('Ceuta'); [ren('1400-1414',n,'Sultanato Merínida') for n in CEU]
corta('1400-1418','PRT',box(-17.5,32.3,-16,33.3),NADA,tem('Reino de Portugal'))
CNR=tem('Canárias'); CNI='Canárias (guanches e outros povos indígenas)'; corta('1400-1401','ESP',box(-18.5,27.4,-13.2,29.5),CNI,CNR+[CAS]); corta('1402-1404','ESP',box(-14.6,27.9,-13.9,28.8).union(box(-18.3,27.5,-17.8,28)),CNI,CNR+[CAS])
# --- Bálcãs: os filhos de Bayezid na Rumélia; Tessalônica e a costa bizantinas de 1403 a 1423; Atenas veneziana até 1402; Épiro de Esaú e dos Spata; a Dobruja da Valáquia de 1404 a 1419
IO='Império Otomano'; G_=NE['GRC']; EPI='Despotado do Épiro (Tocco)'; BIZ='Império Bizantino'; ATE=tem('Ducado de Atenas')
SUL_,MUS='Império Otomano (Süleyman Çelebi)','Império Otomano (Musa Çelebi)'
import shapely as _sh
MNE_=_sh.LineString([(29.1,41.23),(28.45,41.45),(28.0,41.85),(27.95,42.05),(27.68,42.45),(27.73,42.68)]).buffer(.13).union(_sh.LineString([(28.9,41.03),(28.2,41.08),(27.5,40.98),(27.42,40.87)]).buffer(.13))
corta('1403-1422','TUR BGR',MNE_,BIZ,[IO]); corta('1403-1422','GRC',em('GRC',(22.95,40.63,.2),(23.35,40.3,.3),(23.75,40.2,.35),(24.2,40.25,.25)),BIZ,[IO,VEN]); corta('1400-1402','GRC',em('GRC',(22.95,40.63,.14)),IO,[VEN])
corta('1400-1402','GRC',em('GRC',(23.75,38.0,.32)),VEN,ATE)
IOA=G_.intersection(box(20.2,39.35,21.1,39.95)); ART=G_.intersection(box(20.4,38.75,21.45,39.35)); AET=G_.intersection(box(20.9,38.33,21.6,38.75))
corta('1400-1410','GRC',IOA,'Despotado do Épiro (Esaú Buondelmonti)',[EPI]); corta('1400-1415','GRC',ART,'Arta (Spata)',[EPI]); corta('1400-1406','GRC',AET,'Arta (Spata)',[EPI])
DBJ=unary_union([adm('ROU','Constanta','Tulcea'),adm('BGR','Silistra','Dobrich')]); corta('1404-1419','ROU BGR',DBJ,tem('Principado da Valáquia')[0],[IO])
ren('1402-1410',IO,SUL_); ren('1411-1412',IO,MUS)
# --- Extremo Oriente: Sukhothai com rei próprio até 1412; Malaca só desde cerca de 1402 e sultanato desde 1414; Laungkyet até a invasão birmanesa de 1406
ren('1400-1411','Reino de Sukhothai (vassalo de Ayutthaya)','Reino de Sukhothai'); MLK='Sultanato de Malaca'; ren('1400-1401',MLK,'Chefias malaias da península'); ren('1402-1413',MLK,'Reino de Malaca')
ren('1400-1405','Arracão (disputado entre Ava e Pegu)','Reino de Laungkyet (Arracão)')
# --- México: Texcoco (Acolhuacan) com reis próprios até a conquista tepaneca de 1418
corta('1400-1417','MEX',novo('Tetzcoco',1410),'Acolhuacan (Texcoco)',['Império Tepaneca (Azcapotzalco)',None])
exec(open('africa56.py').read())
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0] in '?*': print('SEM NOME',y,a,n)
