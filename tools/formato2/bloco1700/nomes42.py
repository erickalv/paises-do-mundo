# Correções dos nomes por peça, 1700-1714. A divisão parte da de 1715 já corrigida (bloco 1715-1732) e muda só o que era diferente.
# Datas em 31/dez; artigos citados em docs/decisoes/2026-12-23-bloco-1700-1714.md.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Reino da Prússia'
T='1700-1714'; ING_='1700-1706'; COI='Índia (Companhia Britânica das Índias Orientais)'; NADA=None   # NADA: fica o mapa do app
def cl(n,y):
    '''forma da Cliopatria no ano dado'''
    l=[r[3] for r in CL if r[0]==n and r[1]<=y<=r[2]]; assert l,(n,y); return unary_union(l)
def dif(a,b,r=.004): return limpo(a.difference(b.buffer(r)),.006)
def lado(dom,pts,f,mk=20):
    '''a parte de dom mais perto das cidades da facção f (linha solta)'''
    return zona(pol(dom),[(b,a,x) for a,b,x in pts],P=.01,minkm2=mk)[f].buffer(.002)
def d3(nome,ano,*paises):
    '''o que era de `nome` na divisão já corrigida de 1715-1732 (ou de 1733-1749)'''
    return unary_union([g.buffer(1e-4) for a in paises for n,g,_ in (D41 if ano<1733 else D40)[ano][a] if n==nome])
def quem(n,ano=1715): return ' '.join(a for a in D41[ano] if any(x==n for x,_,_ in D41[ano][a]))   # países em que o nome aparece
bola=lambda x,y,r:Point(x,y).buffer(r)
d41(T,' '.join(D41[1715]))
RFE='Reino da França'; ESPA='Espanha'; RDN='República das Duas Nações'; SAB='Reino da Sicília (Casa de Saboia)'; DSA='Ducado de Saboia'; VEN='República de Veneza'; CZA='Czarado da Rússia'; NLS='República das Sete Províncias Unidas'
# --- Nomes que mudaram com a união da Inglaterra e da Escócia (1º de maio de 1707)
GRB='Reino da Grã-Bretanha'; ESC,ENG=ohm('Kingdom of Scotland',1700,'GBR').buffer(.004),ohm('Kingdom of England',1700,'GBR').buffer(.004)
corta(ING_,'GBR',ESC,'Reino da Escócia',[GRB]); corta(ING_,'GBR',None,'Reino da Inglaterra',[GRB])
for n,m in (('Colônias britânicas da América do Norte','Colônias inglesas da América do Norte'),('Índias Ocidentais Britânicas','Índias Ocidentais Inglesas'),('Assentamento de Belize (britânico)','Assentamento de Belize (inglês)'),('Bencoolen (britânica)','Bencoolen (inglesa)'),('Santa Helena (britânica)','Santa Helena (inglesa)'),('Senhorio de Man (sob a Coroa britânica)','Senhorio de Man (sob a Coroa inglesa)')): corta(ING_,quem(n),None,m,[n])
# --- Itália: o reino da Sicília só passa à Casa de Saboia em 1713; ducado de Milão, Nápoles e Sardenha eram da Espanha
SICI=unary_union([g for n,g,_ in D40[1740]['ITA'] if n=='Reino da Sicília']); SARD=NE['ITA'].intersection(box(7.9,38.7,10,41.36))
corta('1700-1712','ITA',SICI.buffer(.01),ESPA,[SAB]); corta('1700-1712','ITA FRA',None,DSA,[SAB])
PIE=d3(SAB,1715,'ITA').intersection(box(6.4,43.7,9.6,46.6)); SUL_=box(12.0,36,19,43.2)
_pp=[(8.61,44.91,'m'),(8.64,45.01,'m'),(8.74,45.28,'m'),(8.64,45.12,'m'),(8.77,45.0,'m'),(8.27,45.82,'m'),(8.28,45.71,'m'),(8.72,44.99,'m'),(8.9,45.23,'m'),(8.45,45.13,'f'),(8.47,44.68,'f'),(8.36,44.77,'f'),(8.25,45.05,'f'),(8.32,44.92,'f'),(8.42,45.32,'s'),(8.2,44.9,'s'),(8.3,45.2,'s'),(8.03,44.7,'s'),(7.68,45.07,'s'),(7.87,45.47,'s'),(8.05,45.56,'s'),(7.55,44.39,'s'),(8.03,44.39,'s'),(8.29,44.72,'s'),(8.37,45.61,'s'),(8.1,45.18,'s'),(8.03,44.99,'s'),(8.19,44.55,'s'),(7.89,45.19,'s')]
EXMI=lado(PIE,_pp,'m'); MONF=lado(PIE,_pp,'f'); print('ex-Milão, Monferrato km²',round(km2(EXMI)),round(km2(MONF)))
MAN='Ducado de Mântua'
corta('1700-1705','ITA',EXMI,ESPA,[DSA]); corta('1706','ITA',EXMI,AH,[DSA])   # Alexandria e Valenza caíram em outubro de 1706; entregues à Saboia em 1707
corta('1700-1705','ITA',MONF,MAN,[DSA])   # Casale caiu em dezembro de 1706; cessão formal em 1708
corta('1700-1706','ITA',ohm('Duchy of Mantua',1700,'ITA').buffer(.006),MAN,[AH,VEN])
NAPO=box(12.2,37.8,18.6,43.0); corta('1700-1705','ITA CHE',box(7.9,44.5,11.3,46.7).difference(box(10.36,46.2,11.4,46.8)).difference(box(10.475,45.6,11.4,46.35)),ESPA,[AH]); corta('1700-1706','ITA',NAPO,ESPA,[AH]); corta('1700-1707','ITA',SARD,ESPA,[AH]); corta('1700-1707','ITA',box(10.0,42.2,12.2,43),ESPA,[AH])
PRES=next(f['g'] for f in pickle.load(open('../b41/bloco.pkl','rb'))[0] if f['e']=='c-estado-dos-presidios-napoles').intersection(box(10,42.6,10.6,42.9)); print('Porto Longone km²',round(km2(PRES))); corta(T,'ITA',PRES,ESPA,['Principado de Piombino'])
MIRA='Ducado de Mirandola'; MRG=ohm('Duchy of Mirandola',1705,'ITA').buffer(.004); corta('1700-1710','ITA',MRG,MIRA,['Ducado de Módena'])
MOD='Módena (ocupação francesa)'; corta('1702-1705','ITA',None,MOD,['Ducado de Módena'])
GEN='República de Gênova'; FINL=lado(d3(GEN,1715,'ITA').intersection(box(7.9,43.9,8.8,44.6)),[(8.34,44.17,'f'),(8.29,44.36,'f'),(8.2,44.23,'f'),(8.33,44.25,'f'),(8.48,44.31,'g'),(8.21,44.05,'g'),(8.26,44.13,'g'),(8.41,44.2,'g'),(8.57,44.36,'g'),(8.03,43.98,'g'),(8.43,44.27,'g')],'f'); print('Finale km²',round(km2(FINL)))
corta('1700-1706','ITA',FINL,ESPA,[GEN]); corta('1707-1712','ITA',FINL,AH,[GEN])
# Vales alpinos: Oulx, Exilles, Fenestrelle e Casteldelfino eram do Delfinado; Barcelonnette, da Saboia (troca de Utrecht, 1713)
ALPF=lado(PIE.intersection(box(6.5,44.3,7.6,45.4)),[(6.83,45.04,'f'),(6.93,45.1,'f'),(7.05,45.04,'f'),(6.94,45.01,'f'),(6.7,45.08,'f'),(6.79,44.95,'f'),(7.07,44.59,'f'),(7.05,45.14,'s'),(7.19,44.96,'s'),(7.33,44.88,'s'),(7.19,44.58,'s'),(7.25,44.81,'s'),(7.17,44.8,'s'),(6.98,45.17,'s'),(7.17,45.12,'s'),(7.05,44.68,'s'),(7.1,44.48,'s'),(7.2,45.02,'s')],'f'); print('vales do Delfinado km²',round(km2(ALPF)))
corta('1700-1712','ITA',ALPF,RFE,[DSA]); BARC=dif(ohm('Kingdom of France',1714,'FRA'),ohm('Kingdom of France',1713,'FRA')).intersection(box(6.3,44.0,7.2,44.8)).buffer(.004); print('Barcelonnette km²',round(km2(BARC)))
corta('1700-1712','FRA',BARC,DSA,[RFE])
SAVF='Ducado de Saboia (ocupação francesa)'; NIF='Condado de Nice (ocupação francesa)'
corta('1703-1712','FRA',box(5.5,45.05,7.2,46.6),SAVF,[DSA]); corta('1705-1712','FRA ITA',box(6.4,43.6,7.8,44.35).intersection(NE['FRA'].buffer(.02)),NIF,[DSA])
# --- França: principado de Orange até a tomada de posse francesa (1702-1703); Flandres e Hainaut
FBOX=NE['FRA'].intersection(box(4.6,43.95,5.2,44.35)); ORA=lado(FBOX,[(4.81,44.14,'o'),(4.88,44.09,'o'),(4.9,44.13,'o'),(5.0,44.165,'o'),(4.95,44.16,'o'),(4.755,44.1,'p'),(4.76,44.18,'p'),(4.83,44.05,'p'),(4.845,44.19,'p'),(4.875,44.165,'p'),(4.98,44.135,'p'),(4.97,44.08,'p'),(5.03,44.13,'p'),(4.72,44.12,'p'),(5.0,44.2,'p'),(4.9,44.03,'p')],'o'); print('Orange km²',round(km2(ORA))); corta('1700-1701','FRA',ORA,'Principado de Orange')
# --- Países Baixos do Sul: Filipe V até Ramillies (maio de 1706), condomínio anglo-holandês depois; as frentes entram pelas cidades em zonas42.py
PBS='Países Baixos do Sul (administração anglo-holandesa)'; PBF='Países Baixos Espanhóis (Filipe V)'; PBC='Países Baixos Espanhóis (condomínio anglo-holandês)'; BL='BEL LUX DEU NLD FRA'
FBEL=dif(ohm('Kingdom of France',1700,'BEL'),ohm('Kingdom of France',1714,'BEL')).buffer(.004); print('Tournai, Ypres, Menen km²',round(km2(FBEL)))
corta('1700-1712','BEL',FBEL,RFE,[PBS]); corta('1700-1705',BL,None,PBF,[PBS]); corta('1706-1712',BL,None,PBC,[PBS]); LIM=box(5.4,49.3,6.75,51.6)
# Alta Gueldres: Venlo (setembro) e Roermond (outubro) tomadas em 1702; Geldern pelos prussianos em dezembro de 1703
UGE=NE['NLD'].intersection(box(5.5,51.08,6.3,51.75)); _ug=[(5.99,51.19,'r'),(6.09,51.13,'r'),(6.17,51.37,'v'),(6.11,51.43,'g'),(6.03,51.53,'g'),(5.98,51.45,'g'),(6.07,51.28,'g'),(6.02,51.33,'g')]
print('Alta Gueldres:',{n:round(km2(g.intersection(UGE))) for n,g,_ in D41[1715]['NLD'] if km2(g.intersection(UGE))>5})
PRG=unary_union([g for a in('NLD','DEU') for n,g,_ in D41[1715][a] if n==PRU]).intersection(box(5.8,51.25,6.5,51.75)); PRG=lado(PRG,[(6.32,51.52,'g'),(6.17,51.37,'g'),(6.27,51.32,'g'),(6.03,51.53,'g'),(6.11,51.43,'g'),(6.27,51.58,'g'),(6.42,51.33,'k'),(6.43,51.43,'k'),(6.63,51.45,'k'),(6.14,51.79,'k'),(6.27,51.67,'k'),(6.45,51.66,'k'),(6.45,51.55,'k'),(5.97,51.7,'k'),(6.38,51.36,'k')],'g')
print('Gueldres km²',round(km2(PRG))); corta('1700-1701','NLD DEU',PRG,PBF,[PRU]); corta('1702','NLD DEU',PRG,PBF,[PRU])
VENL=NE['NLD'].intersection(bola(6.17,51.37,.035)); corta('1702-1714','NLD',VENL,NLS,[PRU,PBF])
# Roermond, Weert, Elmpt e as partes espanholas do Overmaas (Valkenburg, Daelhem, Herzogenrath) seguiam os Países Baixos do Sul; os aliados as tomaram em 1702; Limburgo em setembro de 1703
PBO='Países Baixos Espanhóis (ocupação aliada)'; ROER=NE['NLD'].intersection(box(5.83,51.11,6.2,51.262)); corta(T,'NLD',ROER,AH,['Principado-Bispado de Liège','Principado-Bispado de Liège (ocupação aliada)'])
OVM=box(5.5,50.7,6.35,51.7); ELM=box(6.0,51.05,6.35,51.27); LIMB=box(5.62,50.52,6.35,50.8)
for t_,n_ in(('1700-1701',PBF),('1702-1705',PBO),('1706-1712',PBC),('1713-1714',PBS)): corta(t_,'NLD',OVM,n_,[AH]); 
corta('1702-1705','DEU',ELM,PBO,[PBF]); corta('1703-1705','BEL DEU NLD',LIMB,PBO,[PBF])
EIF=box(6.7,50.0,6.95,50.15)
for t_,n_ in(('1700-1711',PBF),('1712-1714','Luxemburgo e Namur (Maximiliano Emanuel da Baviera)')): corta(t_,'DEU',EIF,n_,[AH])
# --- Alemanha
ESTM='Estados menores do Sacro Império (condados, abadias, cidades e cavaleiros)'; corta(T,'DEU',unary_union([box(11.05,51.7,11.3,51.9),box(10.7,51.44,10.87,51.56)]),ESTM,['Eleitorado de Mogúncia'])   # abadia de Quedlinburg e cidade livre de Nordhausen
BRPR='Brandemburgo-Prússia'; HRI='Eleitorado de Hanôver'
LING,MOER,TECK=h(2809462).buffer(.005),h(2831009).buffer(.005),h(2809463).buffer(.005); corta('1700-1701','DEU',LING,'Condado de Lingen (Casa de Orange)',[PRU]); corta('1700-1701','DEU',MOER,'Condado de Moers (Casa de Orange)',[PRU]); corta('1700-1706','DEU',TECK,'Condado de Tecklenburg',[PRU])
corta('1700',quem(PRU),None,BRPR,[PRU])
BRV=h(2896786).buffer(.006); corta('1700-1711','DEU',BRV,'Bremen-Verden (Suécia)',[HRI]); VERD=lado(BRV,[(9.23,52.92,'v'),(9.38,53.11,'v'),(9.48,53.02,'v'),(9.24,53.1,'b'),(9.47,53.6,'b'),(9.14,53.48,'b'),(9.35,53.3,'b'),(9.7,53.47,'b'),(8.8,53.23,'b')],'v')
corta('1712-1714','DEU',VERD,'Verden (ocupação hanoveriana)',[HRI]); corta('1712-1714','DEU',BRV,'Bremen-Verden (ocupação dinamarquesa)',[HRI])
HANN=d3(HRI,1715,'DEU').difference(BRV); LUNE=lado(HANN,[(10.08,52.62,'l'),(10.41,53.25,'l'),(10.56,52.97,'l'),(9.98,53.46,'l'),(11.1,53.1,'l'),(10.55,52.49,'l'),(9.84,52.99,'l'),(9.7,52.76,'l'),(9.59,52.86,'l'),(10.08,53.15,'l'),(9.88,53.33,'l'),(10.77,53.7,'l'),(10.55,53.37,'l'),(11.15,52.97,'l'),(10.0,52.4,'l'),(9.14,52.8,'l'),(8.8,52.62,'h'),(9.73,52.37,'h'),(9.21,52.64,'h'),(9.46,52.5,'h'),(9.36,52.1,'h'),(9.93,51.53,'h'),(9.65,51.42,'h'),(10.25,51.73,'h'),(10.0,51.71,'h'),(10.33,51.81,'h'),(9.55,52.2,'h'),(8.37,52.6,'l'),(9.24,52.73,'l'),(9.45,52.43,'h')],'l'); print('Luneburgo km²',round(km2(LUNE)))
corta('1700-1704','DEU',LUNE,'Principado de Luneburgo (Celle)',[HRI])
MKS,MKZ='Ducado de Mecklemburgo-Schwerin','Ducado de Mecklemburgo-Strelitz'; MKG='Mecklemburgo-Güstrow (sucessão disputada)'; MKD=unary_union([g.buffer(1e-4) for n,g,_ in D41[1715]['DEU'] if n in(MKS,MKZ)])
_mk=[(12.18,53.8,'g'),(12.57,53.78,'g'),(12.77,53.74,'g'),(12.9,53.7,'g'),(13.26,53.56,'g'),(13.06,53.36,'g'),(12.75,53.96,'g'),(12.27,53.65,'g'),(12.26,53.46,'g'),(12.61,53.38,'g'),(12.69,53.52,'g'),(12.4,53.97,'g'),(11.81,53.71,'g'),(10.72,53.38,'g'),(13.25,53.33,'g'),(13.5,53.5,'g'),
 (11.41,53.63,'s'),(11.17,53.87,'s'),(11.84,53.43,'s'),(11.65,53.57,'s'),(11.19,53.43,'s'),(11.56,53.28,'s'),(11.12,53.7,'s'),(11.04,53.78,'s'),(11.91,54.1,'s'),(12.1,54.09,'s'),(11.58,53.38,'s'),(10.93,53.85,'s'),(11.67,53.84,'s'),(11.77,54.08,'s'),(12.0,53.88,'s'),(12.43,54.24,'s'),(10.89,53.52,'s'),(11.03,53.55,'s'),(11.98,53.58,'s')]
GUST=lado(MKD,_mk,'g'); print('Güstrow km²',round(km2(GUST))); corta('1700','DEU',GUST,MKG,[MKS,MKZ]); corta('1700','DEU',None,MKS,[MKZ])
GOT,MEI='Ducado de Saxe-Gota-Altemburgo','Ducado de Saxe-Meiningen'
EISB=lado(d3(GOT,1715,'DEU').intersection(box(11.3,50.5,12.7,51.2)),[(11.9,50.97,'e'),(11.71,51.05,'e'),(12.18,50.86,'e'),(11.81,50.88,'e'),(11.84,50.93,'e'),(12.43,50.98,'a'),(12.29,50.99,'a'),(12.4,50.85,'a'),(11.61,50.84,'a'),(11.45,50.75,'a'),(12.33,50.83,'a')],'e'); corta('1700-1706','DEU',EISB,'Ducado de Saxe-Eisenberg',[GOT])
ROMH=lado(d3(MEI,1715,'DEU').intersection(box(10.2,50.1,11.2,50.7)),[(10.54,50.4,'r'),(10.52,50.35,'r'),(10.6,50.42,'r'),(10.41,50.57,'m'),(10.44,50.47,'m'),(10.3,50.45,'m'),(10.75,50.42,'m')],'r'); corta('1700-1709','DEU',ROMH,'Ducado de Saxe-Römhild',[MEI])
print('Eisenberg, Römhild km²',round(km2(EISB)),round(km2(ROMH)))
corta('1706','DEU POL',None,'Eleitorado da Saxônia (ocupação sueca)',['Eleitorado da Saxônia'])
corta('1704-1714',quem('Eleitorado da Baviera'),None,'Baviera (ocupação austríaca)',['Eleitorado da Baviera'])
corta('1703-1714','DEU',None,'Eleitorado de Colônia (ocupação aliada)',['Eleitorado de Colônia']); LIE='Principado-Bispado de Liège'; corta('1702-1714',quem(LIE),None,LIE+' (ocupação aliada)',[LIE])
corta('1700-1706','CHE',None,'Principado de Neuchâtel',['Principado de Neuchâtel (Prússia)'])
# Pomerânia: Estetino em sequestro prussiano desde outubro de 1713; os aliados só tomaram Stralsund em dezembro de 1715
PSU='Pomerânia Sueca'; corta(T,'DEU',None,PSU,['Pomerânia Sueca (ocupação dinamarquesa)']); corta('1700-1712','DEU POL',None,PSU,['Pomerânia (ocupação prussiana)'])
# Holstein-Gottorp: inclui a parte ducal de Schleswig até a ocupação dinamarquesa de 1713
HGO='Ducado de Holstein-Gottorp'; corta('1700-1712','DEU DNK',ohm('Duchy of Schleswig-Holstein-Gottorp',1700,'DEU','DNK').buffer(.004),HGO,['Ducado de Schleswig (Dinamarca)','Holstein-Gottorp (ocupação dinamarquesa)']); corta('1700-1712','DEU',None,HGO,['Holstein-Gottorp (ocupação dinamarquesa)'])
# --- Suécia, Finlândia e Báltico
FOC='Finlândia (ocupação russa)'; INO='Íngria (ocupação russa)'; ELR='Estônia e Livônia (ocupação russa)'; SUE='Suécia'
corta('1700-1702','RUS',None,SUE,[INO]); corta('1700-1709','RUS',None,SUE,[FOC]); corta('1700-1713','FIN ALD',None,SUE,[FOC]); corta('1700-1709','EST LVA',None,SUE,[ELR])
CUR='Ducado da Curlândia e Semigália'; corta('1701-1704 1706-1708','LVA LTU',None,'Ducado da Curlândia (ocupação sueca)',[CUR]); corta('1705 1709','LVA LTU',None,'Ducado da Curlândia (ocupação russa)',[CUR])
# --- Ucrânia: Sich sob a Rússia (paz de 1686) até a destruição em maio de 1709
SIC='Sich de Zaporíjia (sob proteção do Canato da Crimeia)'; SIR='Sich de Zaporíjia (sob suserania russa)'; corta('1700-1708',quem(SIC),None,SIR,[SIC]); corta('1709-1710',quem(SIC),None,CZA,[SIC])
# --- Azov e Taganrog russos até a entrega de janeiro de 1712
AZT=NE['RUS'].intersection(box(38.0,46.95,39.9,47.45)); AZV=lado(AZT,[(38.9,47.22,'r'),(39.42,47.1,'r'),(39.72,47.23,'r'),(38.5,47.3,'r'),(38.07,46.71,'c'),(38.3,46.95,'c'),(38.9,46.93,'c'),(39.7,46.95,'c'),(38.28,46.7,'c')],'r'); corta('1700-1711','RUS',AZV,CZA)
# --- Veneza: Moreia, Egina, Tinos, Suda, Lêucade, Cerigo e Butrinto até a guerra de 1714-1718
corta(T,'GRC',ohm('Republic of Venice',1700,'GRC').buffer(.004),VEN,[IO]); d41(T,'ALB',ano=1716)
# --- Orã e Mers el-Kébir espanholas até janeiro de 1708; Trípoli otomana até 1711
ORAN='Orã e Mers el-Kébir (Espanha)'; corta('1700-1707','DZA',d3(ORAN,1733,'DZA'),ORAN); PTR='Paxalato de Trípoli (dinastia Caramanli)'; corta('1700-1710',quem(PTR),None,'Tripolitânia otomana',[PTR])
# --- Pérsia, Afeganistão e Ásia Central
PER='Pérsia'; HOT='Kandahar (dinastia Hotak)'; MOG='Império Mogol'; corta('1700-1708',quem(HOT),None,PER,[HOT]); KOK_='Canato de Kokand'; corta('1700-1708',quem(KOK_),None,'Canato de Bukhara',[KOK_])
# --- Sudeste da Ásia: Lan Xang se divide em 1707; Champasak se separa em 1713
LP,VI,CP_='Reino de Luang Prabang','Reino de Vientiane','Reino de Champasak'; LXG='Reino de Lan Xang'
corta('1700-1712','KHM',None,'Reino do Camboja',[CP_]); corta('1700-1706','LAO THA KHM VNM',None,LXG,[LP,VI,CP_]); corta('1707-1712','LAO THA VNM',None,VI,[CP_])
corta('1700-1702','MYS',None,'Brunei',['Sultanato de Sulu'])
# --- Curilas: ainus; os cossacos chegaram às ilhas do norte em 1711
JAP='Japão (xogunato Tokugawa)'; corta(T,'RUS',box(145,43,157.5,51.3),'Ainus',[JAP]); corta('1711-1714','RUS',box(154.3,49.9,157,51),CZA,['Ainus'])
# --- Índia
KAL='Sind (dinastia Kalhora)'; BG0='Nababado de Bengala'; RAJ='Reinos rajputes (tributários dos maratas)'; RAJ0='Reinos rajputes (vassalos do Império Mogol)'
MARW=lado(d3(RAJ0,1715,'IND'),[(73.02,26.28,'j'),(73.33,25.77,'j'),(74.03,26.65,'j'),(72.62,25.35,'j'),(73.67,25.92,'j'),(72.42,25.65,'j'),(71.4,25.75,'j'),(72.25,25.0,'j'),(72.37,27.13,'j'),(74.72,27.4,'j'),(73.73,27.2,'n'),(73.31,28.02,'n'),(70.92,26.91,'n'),(71.9,26.92,'n'),(73.69,24.58,'n'),(74.63,24.88,'n'),(73.32,25.13,'n'),(72.85,24.88,'n'),(75.79,26.92,'n'),(75.83,25.18,'n'),(74.47,27.7,'n'),(75.14,27.61,'n'),(74.96,28.3,'n'),(73.9,25.05,'n'),(74.64,26.45,'n')],'j',500); print('Marwar km²',round(km2(MARW)))
corta('1700-1706','IND',MARW,MOG,[RAJ0])   # ocupação mogol de 1679 a março de 1707
# --- América
CBN='Colônias britânicas da América do Norte'; LUI,CANF='Luisiana (França)','Nova França (Canadá)'; NES='Vice-Reino da Nova Espanha (Espanha)'; VPE='Vice-Reino do Peru (Espanha)'; VNZ='Províncias da Venezuela (Espanha)'
ACF,ACB='Acádia (França)','Acádia (ocupação britânica)'; NSC='Nova Escócia'; ACD=next(n for n,_,_ in D41[1715]['CAN'] if n and n.startswith('Acádia (disputada'))
corta('1700-1709','CAN',None,ACF,[NSC]); corta('1710-1712','CAN',None,ACB,[NSC]); corta('1700-1712','CAN USA',None,ACF,[ACD]); corta('1700-1712','CAN',None,ACF,['Île-Royale (França)'])
print('São João:',[n for n,g,_ in D41[1715]['CAN'] if g.intersects(Point(-63.2,46.3))])
TN='Terra Nova'; TNG=d3(TN,1715,'CAN'); PLAI=lado(TNG,[(-53.97,47.25,'p'),(-55.17,47.05,'p'),(-55.83,47.07,'p'),(-55.8,47.48,'p'),(-55.93,47.55,'p'),(-54.0,47.4,'p'),(-54.85,47.37,'p'),(-53.98,46.9,'p'),(-55.07,47.33,'p'),(-52.71,47.56,'t'),(-53.22,47.73,'t'),(-53.36,48.37,'t'),(-53.11,48.65,'t'),(-52.94,47.03,'t'),(-53.55,46.87,'t'),(-53.9,47.75,'t'),(-54.0,48.2,'t'),(-55.6,48.2,'t'),(-56.0,47.95,'t'),(-57.6,47.65,'t'),(-54.6,49.0,'t'),(-56.1,49.5,'t'),(-53.3,47.2,'t'),(-54.95,47.9,'t')],'p'); print('Plaisance km²',round(km2(PLAI)))
PLA='Plaisance (Terra Nova francesa)'; corta('1700-1713','CAN',PLAI,PLA,[TN])
RUP='Terra de Rupert (Cia. da Baía de Hudson)'; corta('1700-1713','CAN',bola(-92.3,57.0,.85).union(bola(-87.65,56.0,.4)),'Fort Bourbon (baía de Hudson francesa)',[RUP])
corta('1700-1705','BHS',None,'Bahamas'); SAC='Colônia do Sacramento (Portugal)'; corta('1700-1704','URY',d3(SAC,1716,'URY'),SAC)
FLO='Flórida (Espanha)'
BRP,MRP='Estado do Brasil (Portugal)','Estado do Maranhão (Portugal)'; corta('1700-1712','BRA',adm('BRA','Amapá').buffer(.01),'Cabo Norte (neutralizado entre Portugal e França)',[MRP])
ESB,DEB='Essequibo e Berbice (Holanda)','Demerara-Essequibo e Berbice (Holanda)'; corta(T,quem(DEB),None,ESB,[DEB])   # Demerara só abre em 1745
MUR='Maurício (Ilha de França)'; corta('1700-1709',quem(MUR),None,'Maurício (Holanda)',[MUR]); corta('1710-1714',quem(MUR),None,'Maurício (sem ocupação)',[MUR])
SKN='São Cristóvão e Névis'; corta('1700-1701','KNA',None,'São Cristóvão (dividida entre Inglaterra e França) e Névis (Inglaterra)',[SKN]); corta('1702-1706','KNA',None,'São Cristóvão (parte francesa ocupada pela Inglaterra) e Névis',[SKN]); corta('1707-1712','KNA',None,'São Cristóvão (parte francesa ocupada pela Grã-Bretanha) e Névis',[SKN])
MNB='Minorca (britânica)'; corta('1700-1707','ESP',None,ESPA,[MNB]); corta('1708-1712','ESP',None,'Minorca (ocupação britânica)',[MNB])
for y in anos('1700-1703'): D[y]['GIB']=[[ESPA,g,o] for n,g,o in D[y]['GIB']]
exec(open('africa42.py').read())
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0] in '?*': print('SEM NOME',y,a,n)
corta('1700-1712','CAN',None,'Acádia (França)',['Ilha de São João (França)'])   # colônia à parte só depois de Utrecht (1713)
# --- Chukotka: os tchuktchis só aceitaram a paz com a Rússia em 1778; linha do Kolyma ao rio Anadyr, com Nizhnekolymsk e Anadyrsk do lado russo
from shapely.geometry import Polygon
CHUK=unary_union([Polygon([(161.8,72.5),(161.8,69.5),(163.5,68.3),(166.5,67.2),(169.5,66.5),(172.0,65.6),(174.5,64.9),(177.0,64.62),(180,64.3),(180,72.5)]),box(-180,62,-168,72.5)])
corta(T,'RUS',CHUK,'Chukotka (tchuktchis independentes)',[CZA])
# --- Estepe do Altai: os primeiros fortes russos firmes são de 1717 e 1718 (Beloyarsk e Biysk)
ALT=box(79,51.2,86.2,53.9); corta(T,'RUS',ALT,'Altai (povos turcos e mongóis)',[CZA])
