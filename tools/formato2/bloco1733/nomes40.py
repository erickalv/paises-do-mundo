# Correções dos nomes por peça, 1733-1749. A divisão parte da de 1750 já corrigida (bloco 1750-1762) e muda só o que era diferente.
# Datas em 31/dez; artigos citados em docs/decisoes/2026-12-22-bloco-1733-1749.md.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Reino da Prússia'
T='1733-1749'; COI='Índia (Companhia Britânica das Índias Orientais)'; NADA=None   # NADA: fica o mapa do app
def cl(n,y):
    '''forma da Cliopatria no ano dado'''
    l=[r[3] for r in CL if r[0]==n and r[1]<=y<=r[2]]; assert l,(n,y); return unary_union(l)
def dif(a,b,r=.004): return limpo(a.difference(b.buffer(r)),.006)
def lado(dom,pts,f):
    '''a parte de dom mais perto das cidades da facção f (linha solta)'''
    return zona(pol(dom),[(b,a,x) for a,b,x in pts],P=.01,minkm2=20)[f].buffer(.002)
d39(T,' '.join(D39[1750]))
RFE='Reino da França'; SAR='Reino da Sardenha'; RDN='República das Duas Nações'; MIT=NE['ITA']
# --- Itália
bola=lambda x,y,r:Point(x,y).buffer(r)
MIL=ohm('Duchy of Milan',1733,'ITA').buffer(.003); SAB_=[(8.61,44.91,'s'),(8.64,45.01,'s'),(8.74,45.25,'s'),(8.79,45.12,'s'),(8.92,45.2,'s'),(8.59,45.29,'s'),(8.26,45.81,'s'),(8.28,45.71,'s'),(8.36,45.6,'s'),(8.62,45.45,'m'),(8.72,45.37,'m'),(8.86,45.32,'m'),(8.99,45.31,'m'),(9.16,45.19,'m'),(9.01,44.99,'m'),(8.86,44.9,'m'),(8.8,44.76,'m'),(8.46,45.7,'m'),(8.41,45.88,'m'),(8.56,45.76,'m'),(8.29,46.12,'m'),(8.5,45.59,'m'),(8.35,46.0,'m')]
# Alessandria, Valenza, a Lomellina e a Valsesia eram da Saboia desde a guerra da sucessão espanhola: a linha do OpenHistoricalMap ainda as dava a Milão
MIL=MIL.difference(lado(MIL,SAB_,'s')); PAR=ohm('Duchy of Parma and Piacenza',1748,'ITA').buffer(.004)
corta('1733-1735','ITA',MIL,'Ducado de Milão (ocupação franco-sarda)',[SAR,AH])
# Tratados de Viena (1735/1738): Novara e Tortona com a Sardenha; Vigevano, Voghera, Angera e o Ossola só em 1743 (Worms)
LOMB=[(8.62,45.45,'s'),(8.45,45.6,'s'),(8.72,45.35,'s'),(8.42,45.75,'s'),(8.86,44.9,'s'),(8.75,44.72,'s'),(8.86,45.32,'h'),(9.01,44.99,'h'),(9.16,45.0,'h'),(9.39,44.77,'h'),(9.2,44.85,'h'),(8.58,45.78,'h'),(8.56,45.93,'h'),(8.29,46.12,'h'),(8.35,46.3,'h'),(8.42,45.97,'h')]
N_=unary_union([g for n,g,_ in D39[1750]['ITA'] if n==SAR]).intersection(MIL); corta('1736-1742','ITA',lado(N_,LOMB,'h'),AH,[SAR])
corta('1733-1735','ITA',None,'Ducado de Parma (Carlos de Bourbon)',['Ducado de Parma']); corta('1736-1748','ITA',None,AH,['Ducado de Parma'])
GUA=ohm('Duchy of Guastalla',1740,'ITA').buffer(.002); corta('1733-1745','ITA',GUA,'Ducado de Guastalla'); corta('1746-1748','ITA',GUA,AH)
corta('1733-1736','ITA',OH[2852300]['g'].buffer(.002),'Condado de Novellara e Bagnolo')
corta('1742-1748','ITA',None,'Ducado de Módena (ocupação austro-sarda)',['Ducado de Módena'])
corta('1733','ITA',None,AH,['Reino de Nápoles','Reino da Sicília'])
# Estado dos Presídios: do imperador até maio de 1735, depois de Carlos de Bourbon (artigo State of the Presidi; ver emenda40.py)
PRES=box(11.0,42.3,11.4,42.62).intersection(Polygon([(11.0,42.3),(11.32,42.36),(11.36,42.43),(11.29,42.5),(11.21,42.585),(11.0,42.6)])).intersection(NE['ITA']); corta('1733-1734','ITA',PRES,AH)
# --- França, Saboia, Nice, Lorena, Córsega
corta('1733-1736','FRA',None,'Ducado da Lorena (ocupação francesa)',['Ducado da Lorena e Bar (Estanislau Leszczyński)'])
corta('1742-1748','FRA',box(5,44.95,7.4,46.6),'Saboia (ocupação espanhola)',[SAR]); corta('1744-1745 1747-1748','FRA ITA',NE['FRA'].intersection(box(6.5,43.5,7.8,44.5)),'Nice (ocupação francesa)',[SAR])
corta('1739-1740','FRA',None,'República de Gênova',['Córsega (revolta contra Gênova)'])
# --- Alemanha
KEH=bola(7.83,48.57,.06).intersection(NE['DEU']); corta('1733-1749','DEU',KEH,'Margraviato de Baden-Baden',[AH])   # Kehl foi cedida a Baden em 1698 (artigo Kehl)
corta('1733-1743','DEU',box(6.5,53.1,8.0,53.85),'Principado da Frísia Oriental',[PRU])
corta('1733-1735','DEU',box(8.6,49.9,9.8,50.44),'Condado de Hanau',['Landgraviato de Hesse-Kassel']); corta('1733-1735','DEU',box(7.2,48.6,8.2,49.4),'Condado de Hanau',['Landgraviato de Hesse-Darmstadt'])
SWE_='Ducado de Saxe-Weimar-Eisenach'; WEI=unary_union([g for n,g,_ in D39[1750]['DEU'] if n==SWE_]); corta('1733-1740','DEU',lado(WEI,[(10.32,50.98,'e'),(10.1,50.6,'e'),(10.15,50.75,'e'),(11.59,50.93,'e'),(11.33,50.98,'w'),(11.25,50.85,'w'),(11.47,51.02,'w'),(10.92,50.68,'w'),(11.35,51.2,'w')],'e'),'Ducado de Saxe-Eisenach',[SWE_]); corta('1733-1740','DEU',None,'Ducado de Saxe-Weimar',[SWE_])
BAV='Eleitorado da Baviera'; corta('1743','DEU AUT CZE',None,'Baviera (ocupação austríaca)',[BAV])
corta('1744','DEU',box(7.4,47.4,8.4,48.35),'Brisgóvia (ocupação francesa)',[AH])
# --- Silésia: parte do Sacro Império a leste dos Sudetos que não era da Saxônia
SIL=ohm('Holy Roman Empire',1740,'POL').buffer(.003); KLO=box(16.12,50.05,17.0,50.72); SILP='Silésia (ocupação prussiana)'
corta('1733-1741','POL CZE',SIL.union(NE['CZE']),AH,[PRU]); corta('1741','POL',SIL.difference(KLO).difference(box(18.55,49.3,19.2,49.98)),SILP,[AH])
# --- Danúbio: Sérvia e Oltênia dos Habsburgos (paz de Passarowitz, 1718; de Belgrado, 1739)
OLT=adm('ROU','Gorj','Dolj','Mehedinti','Vâlcea').union(NE['ROU'].intersection(box(23.8,43.5,24.36,44.75))).buffer(.003); corta('1733-1736','ROU',OLT,AH,['Principado da Valáquia'])
BOS=NE['BIH'].intersection(NE['HRV'].union(NE['SRB'].intersection(box(18.9,44.75,20,45.5))).buffer(.1)).intersection(box(16.2,44.75,19.4,45.4)); corta('1733-1738','BIH',BOS,AH,[IO])
SRBP=[(20.46,44.8,'h'),(19.89,44.27,'h'),(20.92,44.01,'h'),(21.26,43.98,'h'),(21.19,44.62,'h'),(19.7,44.75,'h'),(20.35,43.89,'h'),(19.22,44.53,'h'),(20.93,44.66,'h'),(20.5,44.13,'h'),(21.41,43.86,'h'),(21.35,43.68,'h'),(22.53,44.22,'h'),(22.61,44.61,'h'),(21.95,44.42,'h'),(22.1,44.08,'h'),(21.44,44.09,'h'),(20.1,43.85,'h'),(19.45,44.2,'h'),
 (21.55,43.64,'o'),(19.84,43.8,'o'),(21.33,43.55,'o'),(20.69,43.69,'o'),(22.35,43.85,'o'),(21.95,43.83,'o'),(21.9,43.32,'o'),(20.0,43.57,'o'),(20.52,43.14,'o'),(19.55,43.9,'o'),(21.0,43.55,'o'),(22.26,43.57,'o'),(20.23,43.58,'o'),(21.7,43.7,'o')]
corta('1733-1738','SRB',lado(NE['SRB'],SRBP,'h'),AH,[IO])
# --- Finlândia: linha de Nystad até a paz de Åbo (agosto de 1743)
SF=ohm('Sweden',1740,'FIN').buffer(.004); corta('1733-1742','FIN RUS',NE['FIN'].intersection(SF),'Suécia',[IR]); SAVO=unary_union([bola(28.88,61.88,.08),bola(28.95,61.68,.1)]).convex_hull.intersection(NE['FIN']); corta('1743-1749','FIN',SAVO,IR,['Suécia'])   # Olavinlinna e arredores cedidos em 1743 (Treaty of Åbo); a linha do OpenHistoricalMap passava ao sul
corta('1742','FIN',box(18,59,33,66.3),'Finlândia (ocupação russa)',['Suécia'])
# --- Rússia, estepe, Cáucaso
SICH='Sich de Zaporíjia (protetorado russo)'; corta('1733','UKR RUS',None,'Sich de Zaporíjia (sob proteção do Canato da Crimeia)',[SICH])
CAZ='Canatos do Azerbaijão'; KAKA='Reino de Kakheti'; KARA='Reino de Kartli'; PER='Pérsia'
KKO,KKP='Reinos de Kartli e Kakheti (vassalos otomanos)','Reinos de Kartli e Kakheti (vassalos da Pérsia)'
corta('1733-1734','GEO ARM AZE',None,KKO,[KAKA]); corta('1735-1743','GEO ARM AZE',None,KKP,[KAKA])   # 1744-1749: Kartli entra em zonas40.py
corta('1735-1746','AZE ARM RUS TUR',None,PER,[CAZ])
# --- Irã, Afeganistão, Ásia Central
CUZ='Canatos uzbeques e Badakhshan'; DUR='Império Durrani'; MOG='Império Mogol'; HOT='Kandahar (dinastia Hotak)'
corta(T,'IRN',None,PER,['Pérsia (chefes locais)','Mashhad (afexáridas)'])
corta('1737-1746','AFG',box(60,33,69.6,38.7),PER,[CUZ]); corta('1738-1746','AFG',None,PER,[DUR]); corta('1733-1737','AFG',None,HOT,[DUR])   # repartido pelas cidades em zonas40.py
KHI,BUK='Canato de Khiva','Canato de Bukhara'; VP=' (vassalo da Pérsia afsharida)'; corta('1740-1746','UZB TKM KAZ TJK KGZ AFG',None,KHI+VP,[KHI]); corta('1740-1746','UZB TKM KAZ TJK KGZ AFG',None,BUK+VP,[BUK])
corta('1733-1739','KAZ RUS KGZ UZB',None,'Zhuz Médio cazaque',['Zhuz Médio cazaque (sob proteção russa)'])
corta(T,'KAZ UZB KGZ TJK',None,'Tashkent (cazaques, sob suserania zungar)',['Tashkent (disputado entre cazaques e Kokand)']); corta(T,'KAZ UZB TKM',None,'Baixo Syr Darya (cazaques e caracalpaques)',['Baixo Syr Darya (disputado entre cazaques, Khiva e Kokand)'])
# --- Iraque: os mamelucos começam com Sulayman Abu Layla (1749); Kirkuk e Arbil com Nader Shah, 1743-1745
corta('1733-1748','IRQ SYR TUR IRN',None,IO,['Iraque (mamelucos de Bagdá, vassalos otomanos)'])
corta('1733-1735','BHR',None,NADA)
# --- Índia: os domínios de cada governo entram pelas cidades em zonas40.py; Sind com Thatta mogol até 1736
KAL='Sind (dinastia Kalhora)'; corta('1733-1735','PAK',box(66.3,23.3,71.5,25.35),MOG,[KAL]); corta('1733-1747','PAK IND',None,MOG,['Nababado de Bahawalpur'])
RAJ='Reinos rajputes (tributários dos maratas)'; RAJ0='Reinos rajputes (vassalos do Império Mogol)'; corta('1733-1735','IND PAK',None,RAJ0,[RAJ])
# --- Birmânia, Malaia
HAN='Reino de Hanthawaddy Restaurado'; AYU='Reino de Ayutthaya (Sião)'; TOU='Reino de Toungoo (Ava)'; TOU0='Reino de Toungoo (Birmânia)'
corta('1733-1739','MMR',box(97,13.45,99.5,17),TOU0,[AYU]); corta('1733-1739','MMR',None,TOU0,[HAN])   # 1740-1749: repartida pelas cidades em zonas40.py
corta('1733-1741','MYS',None,'Sultanato de Johor-Riau',['Sultanato de Selangor'])
# --- América
VPE,VNG='Vice-Reino do Peru (Espanha)','Vice-Reino de Nova Granada (Espanha)'; corta('1733-1738','VEN',None,'Províncias da Venezuela (Espanha)',[VNG]); corta('1733-1738','COL ECU PAN PER BRA GUY',None,VPE,[VNG])
corta('1733-1741 1749','HND',None,'Capitania-Geral da Guatemala (Espanha)',['Ilhas da Baía (britânicas)'])
corta('1745-1748','CAN',None,'Île-Royale (ocupação britânica)',['Île-Royale (França)','Ilha de São João (França)'])
corta('1733-1736','BRA',adm('BRA','Rio Grande do Sul').buffer(.02),'Povos indígenas',['Estado do Brasil (Portugal)'])
exec(open('africa40.py').read())
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0] in '?*': print('SEM NOME',y,a,n)
import pickle as _pk; _pk.dump(SAVO,open('savo.pkl','wb')); _pk.dump(unary_union([PRES,bola(10.4,42.765,.045).intersection(NE['ITA'])]),open('presidi.pkl','wb'))
