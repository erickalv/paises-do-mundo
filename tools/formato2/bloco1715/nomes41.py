# Correções dos nomes por peça, 1715-1732. A divisão parte da de 1733 já corrigida (bloco 1733-1749) e muda só o que era diferente.
# Datas em 31/dez; artigos citados em docs/decisoes/2026-12-23-bloco-1715-1732.md.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Reino da Prússia'
T='1715-1732'; COI='Índia (Companhia Britânica das Índias Orientais)'; NADA=None   # NADA: fica o mapa do app
def cl(n,y):
    '''forma da Cliopatria no ano dado'''
    l=[r[3] for r in CL if r[0]==n and r[1]<=y<=r[2]]; assert l,(n,y); return unary_union(l)
def dif(a,b,r=.004): return limpo(a.difference(b.buffer(r)),.006)
def lado(dom,pts,f,mk=20):
    '''a parte de dom mais perto das cidades da facção f (linha solta)'''
    return zona(pol(dom),[(b,a,x) for a,b,x in pts],P=.01,minkm2=mk)[f].buffer(.002)
def d3(nome,ano,*paises):
    '''o que era de `nome` na divisão já corrigida de 1733-1749'''
    return unary_union([g.buffer(1e-4) for a in paises for n,g,_ in D40[ano][a] if n==nome])
bola=lambda x,y,r:Point(x,y).buffer(r)
d40(T,' '.join(D40[1733]))
RFE='Reino da França'; SAR='Reino da Sardenha'; RDN='República das Duas Nações'; MIT=NE['ITA']; SAB='Reino da Sicília (Casa de Saboia)'
# --- Itália: tratados de Utrecht (1713), Londres/Haia (1718-1720)
corta(T,'ITA',None,AH,['Ducado de Milão (ocupação franco-sarda)']); corta('1715-1730','ITA',None,'Ducado de Parma (Farnese)',['Ducado de Parma (Carlos de Bourbon)'])
corta('1715-1719','ITA FRA',None,SAB,[SAR])
SARD=NE['ITA'].intersection(box(7.9,38.7,10,41.36)); corta('1715-1716','ITA',SARD,AH,[SAB]); corta('1717-1719','ITA',SARD,'Sardenha (ocupação espanhola)',[SAB])
SICI=unary_union([g for n,g,_ in D40[1740]['ITA'] if n=='Reino da Sicília']); assert not SICI.is_empty
corta('1715-1717','ITA',SICI,SAB,[AH]); corta('1718-1719','ITA',SICI,'Sicília (ocupação espanhola)',[AH])   # repartida pelas cidades em zonas41.py
corta('1715-1729 1732','FRA',None,'República de Gênova',['Córsega (revolta contra Gênova)'])   # em 1732 as tropas do imperador tinham acabado com a primeira revolta
# --- França e Lorena
corta(T,'FRA',None,'Ducado da Lorena',['Ducado da Lorena (ocupação francesa)']); corta('1715-1722','FRA',None,'Principado de Montbéliard',['Condado de Montbéliard (Württemberg)'])
# --- Países Baixos do Sul: administração anglo-holandesa até a entrega ao imperador (fevereiro de 1716)
corta('1715','BEL LUX DEU',box(2.4,49.3,6.75,51.6),'Países Baixos do Sul (administração anglo-holandesa)',[AH])
# --- Alemanha do norte: Grande Guerra do Norte
corta('1715-1720','DEU',None,'Pomerânia Sueca (ocupação dinamarquesa)',['Pomerânia Sueca'])
POME=dif(ohm('Kingdom of Prussia',1720,'POL','DEU'),ohm('Kingdom of Prussia',1719,'POL','DEU')).intersection(box(12.8,53.0,15.2,54.4)).buffer(.004); corta('1715-1719','DEU POL',POME,'Pomerânia (ocupação prussiana)',[PRU])
corta('1716-1720','DEU',None,'Wismar (ocupação aliada)',['Wismar (Suécia)']); corta('1715-1719','DEU',None,'Holstein-Gottorp (ocupação dinamarquesa)',['Ducado de Holstein-Gottorp'])
# --- Rússia e Suécia: czarado até outubro de 1721; as províncias bálticas eram suecas de direito até Nystad (setembro de 1721)
CZA='Czarado da Rússia'; corta('1715-1720',' '.join(a for a in D[1715] if any(n==IR for n,_,_ in D[1715][a])),None,CZA,[IR])
SFR=ohm('Swedish Empire',1715,'RUS').buffer(.003); ING=lado(SFR,[(30.3,59.94,'i'),(28.2,59.37,'i'),(28.6,59.37,'i'),(30.13,59.57,'i'),(31.03,59.95,'i'),(30.5,60.12,'i'),(29.77,59.99,'i'),(30.13,61.03,'k'),(30.7,61.7,'k'),(28.75,60.71,'k'),(29.7,60.22,'k'),(28.61,60.36,'k'),(30.25,60.5,'k'),(31.0,60.55,'k'),(30.3,60.35,'k')],'i')
FOC='Finlândia (ocupação russa)'; corta('1715-1720','RUS',ING,'Íngria (ocupação russa)',[CZA]); corta('1715-1720','RUS',SFR,FOC,[CZA]); corta('1715-1720','FIN',None,FOC,[CZA])
corta('1715-1720','FIN ALD',box(18,59,33,66.3),FOC,['Suécia']); corta('1715-1720','EST LVA',None,'Estônia e Livônia (ocupação russa)',[CZA])
# --- Danúbio: guerra de 1716-1718 (paz de Passarowitz, julho de 1718)
VAL='Principado da Valáquia'; BSE='Belgrado e norte da Sérvia (ocupação austríaca)'; BTE='Banato de Temesvár (ocupação austríaca)'
D18=dif(ohm('Ottoman Empire',1717,'ROU','SRB','HUN'),ohm('Ottoman Empire',1718,'ROU','SRB','HUN')).buffer(.004)
_bp=[(20.39,45.38,'b'),(20.64,44.87,'b'),(20.46,45.83,'b'),(21.3,45.12,'b'),(20.2,45.8,'b'),(20.37,45.22,'b'),(21.23,45.75,'b'),(21.02,44.8,'b'),(21.9,45.29,'b'),(22.2,45.4,'b'),(20.88,46.07,'b'),(20.3,46.2,'b'),(20.41,44.84,'s'),(20.16,44.98,'s'),(20.25,45.1,'s'),(19.61,44.97,'s'),(19.82,45.0,'s'),(20.08,45.05,'s'),(19.9,44.8,'s'),(19.2,44.95,'s')]
BANA=lado(D18,_bp,'b'); SIRM=lado(D18,_bp,'s'); print('Banato, Sirmia km²',round(km2(BANA)),round(km2(SIRM)))
SERN=dif(d3(AH,1733,'SRB'),d3(AH,1740,'SRB')).buffer(.004); OLTE=dif(d3(AH,1733,'ROU'),d3(AH,1740,'ROU')).buffer(.004); BOSN=dif(d3(AH,1733,'BIH'),d3(AH,1740,'BIH')).buffer(.004)
corta('1715','ROU SRB HUN',BANA,IO,[AH]); corta('1716-1717','ROU SRB HUN',BANA,BTE,[AH])
corta('1715-1716','SRB HRV',SIRM.union(SERN),IO,[AH]); corta('1717','SRB HRV',SIRM.union(SERN),BSE,[AH])
corta('1715-1717','ROU',OLTE,VAL,[AH]); corta('1715-1717','BIH',BOSN,IO,[AH])
# --- Veneza: Lêucade e Butrinto abandonadas em 1715 e retomadas em 1716; Cerigo perdida em 1715 e devolvida em 1718; Preveza, Vonitsa e Imotski em 1717
VEN='República de Veneza'; corta('1715','GRC',box(20.5,38.5,20.76,38.88),IO,[VEN]); corta('1715','ALB',None,IO,[VEN]); corta('1715-1716','GRC',box(20.6,38.86,21.1,39.15),IO,[VEN]); corta('1715-1717','GRC',box(22.6,35.7,23.5,36.45),IO,[VEN])
corta('1715-1716','HRV',lado(d3(VEN,1733,'HRV'),[(17.21,43.45,'o'),(17.1,43.5,'o'),(17.3,43.4,'o'),(16.95,43.58,'v'),(17.37,43.2,'v'),(17.02,43.29,'v'),(17.1,43.35,'v'),(16.64,43.7,'v'),(16.69,43.44,'v'),(16.8,43.6,'v')],'o'),IO,[VEN])
# --- Espanha: Guipúscoa ocupada pela França em 1719 entra em zonas41.py. Groenlândia: Hans Egede chega em 1721
corta('1715-1720','GRL',None,'Groenlândia (inuítes; reivindicada pela Dinamarca-Noruega)')
# --- Cazaques: canato único até a morte de Tauke (1715/1718), três zhuzes depois; o Júnior pede a proteção russa em 1730-1731; Tashkent cai na mão dos zungares em 1723
ZJ,ZM,ZS='Zhuz Júnior cazaque (sob proteção russa)','Zhuz Médio cazaque','Zhuz Sênior cazaque'; TSH='Tashkent (cazaques, sob suserania zungar)'; KZ=' '.join(a for a in D[1715] if any(n in(ZJ,ZM,ZS,TSH) for n,_,_ in D[1715][a]))
corta('1715-1717',KZ,None,'Canato Cazaque',[ZJ,ZM,ZS,TSH]); corta('1718-1730',KZ,None,'Zhuz Júnior cazaque',[ZJ]); corta('1718-1722',KZ,None,ZS,[TSH])
# --- Tibete e Kokonor
KHT=ohm('Khoshut Khanate',1715,'CHN').buffer(.004); QH=adm('CHN','Qinghai').buffer(.01)
KOK=lado(QH,[(101.77,36.62,'q'),(102.4,36.48,'q'),(101.43,36.04,'q'),(101.5,36.75,'q'),(102.0,35.93,'q'),(102.8,36.33,'q'),(100.99,36.9,'k'),(100.62,36.28,'k'),(97.37,37.37,'k'),(94.9,36.4,'k'),(98.1,36.3,'k'),(97.0,33.0,'k'),(100.24,34.47,'k'),(99.65,33.75,'k'),(101.62,37.38,'k'),(100.25,38.18,'k'),(100.65,35.25,'k'),(101.47,35.52,'k'),(101.6,34.73,'k'),(92.45,34.2,'k'),(95.8,33.85,'k'),(90.9,36.5,'k'),(101.27,36.68,'k')],'k'); KHT=KHT.union(KOK).union(adm('CHN','Xizang').buffer(.01)).union(QH.intersection(box(88,31,93,37.6))); print('Khoshut, Kokonor km²',round(km2(KHT)),round(km2(KOK)))
corta('1715-1716','CHN',KHT,'Canato Khoshut (Tibete)',[QI]); corta('1717-1723','CHN',KOK,'Kokonor (mongóis Khoshut)',[QI]); corta('1717-1719','CHN',KHT,'Tibete (ocupação zungar)',[QI])
# --- Sudeste da Ásia
corta('1715-1726','THA LAO',None,'Lan Na (vassalo da Birmânia)',['Lan Na (Chiang Mai)'])
# --- Cáucaso e Pérsia: as ocupações entram pelas cidades em zonas41.py
CAZ='Canatos do Azerbaijão'; PER='Pérsia'; HOT='Kandahar (dinastia Hotak)'; DUR='Império Durrani'; MOG='Império Mogol'; LCO='Leste do Cáucaso (ocupação otomana)'
KKO,KKP='Reinos de Kartli e Kakheti (vassalos otomanos)','Reinos de Kartli e Kakheti (vassalos da Pérsia)'
corta('1715-1722','GEO ARM AZE',None,KKP,[KKO]); corta(T,'AZE ARM RUS TUR',None,CAZ,[LCO])
# --- Arábia: Aden e Lahej com o Iêmen até 1728
corta('1715-1727','YEM',bola(44.9,13.1,.45),'Imamato do Iêmen',['Sultanatos do Sul da Arábia'])
# --- Índia: os domínios de cada governo entram pelas cidades em zonas41.py
KAL='Sind (dinastia Kalhora)'; BG0='Nababado de Bengala'; RAJ='Reinos rajputes (tributários dos maratas)'; RAJ0='Reinos rajputes (vassalos do Império Mogol)'
corta(T,'KAS',None,'Baltistão (maqpons de Skardu)',['Império Sikh'])
HAN='Reino de Hanthawaddy Restaurado'; TOU='Reino de Toungoo (Ava)'
# --- América
VPE,VNG,VNZ='Vice-Reino do Peru (Espanha)','Vice-Reino de Nova Granada (Espanha)','Províncias da Venezuela (Espanha)'; NGR=d3(VNG,1740,'COL','ECU','PER','BRA','GUY','VEN').buffer(.003); corta('1718-1723','COL ECU PER BRA GUY VEN',NGR,VNG,[VPE,VNZ])
TRE='Treze Colônias (britânicas)'; CBN='Colônias britânicas da América do Norte'; corta('1715-1731','USA CAN',None,CBN,[TRE])
NES='Vice-Reino da Nova Espanha (Espanha)'; TEX=adm('USA','Texas').union(adm('USA','Louisiana')).buffer(.03).intersection(box(-107,26,-93,37)); corta('1715','USA',TEX,NADA,[NES])   # sem presença espanhola até 1716: povos do mapa do app
LUI,CANF='Luisiana (França)','Nova França (Canadá)'; ILL=dif(ohm('Colony of Canada',1716,'USA'),ohm('Colony of Canada',1717,'USA')).buffer(.004).intersection(adm('USA','Illinois').buffer(.02)); print('Illinois km²',round(km2(ILL))); corta('1715-1716','USA',ILL,CANF,[LUI])
corta('1715-1717','BHS',None,'Bahamas (sem governo; república de corsários e piratas)'); corta(T,'VIR',box(-65,17.6,-64.4,17.85),'Santa Cruz (França, desabitada)')
corta('1715','URY',None,VPE,['Colônia do Sacramento (Portugal)'])
BRP='Estado do Brasil (Portugal)'; corta('1715-1718','BRA',adm('BRA','Mato Grosso').buffer(.01),NADA,[BRP]); corta('1715-1718','BRA',adm('BRA','Mato Grosso do Sul','Rondônia').buffer(.01),'Povos indígenas',[BRP]); corta('1715-1725','BRA',adm('BRA','Goiás','Distrito Federal','Tocantins').buffer(.01),'Povos indígenas',[BRP])
corta('1715-1731','DZA',None,'Regência de Argel',['Orã e Mers el-Kébir (Espanha)'])
exec(open('africa41.py').read())
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0] in '?*': print('SEM NOME',y,a,n)
