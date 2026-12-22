# Zonas de guerra e de ocupação e territórios menores, por cima da partição. Z: [nome, ano, ano, forma, certeza, fonte]
Z=[]; CID31='pontos31.txt (cidades; Wikipedia e Cliopatria)'
def uni(y,nomes,paises=None): return unary_union([g.buffer(1e-4) for a in (paises.split() if paises else D[y]) for n,g,_ in D[y][a] if n in nomes])
def pontos(reg,y,troca={}): return [(a,b,troca.get(f,f)) for a,b,f,_ in CID.get((reg,y),[])]
_z={}
def guerra(reg,t,dom,nomes,troca={},extra=(),**k):
    """nomes: {facção: nome}; as facções sem nome ficam com o país de baixo"""
    for y in anos(t):
        d=dom(y) if callable(dom) else dom; p=pontos(reg,y,troca)+list(extra); assert p,(reg,y)
        c=(tuple(sorted(p)),round(d.area,3),tuple(round(v,2) for v in d.bounds),str(k))
        if c not in _z: _z[c]=zona(pol(d),p,**k)
        for f,g in _z[c].items():
            if f in nomes:
                g=pol(make_valid(g.buffer(.02).intersection(d)))
                Z.append([nomes[f],y,y,g,0,CID31])
def poe(nome,t,g,fonte,c=2):
    ys=anos(t); assert not g.is_empty,nome; Z.append([nome,ys[0],ys[-1],pol(g),c,fonte])
WP='Wikipedia: '
URSS={'União Soviética'}
# --- Frente oriental: a parte ocupada de cada país
def leste(y): return uni(y,URSS,'RUS UKR BLR EST LVA LTU MDA KAB').intersection(box(19,43,60,71))
OC={'EST':'Estônia (ocupada pela Alemanha)','LVA':'Letônia (ocupada pela Alemanha)','LTU':'Lituânia (ocupada pela Alemanha)','BLR':'Bielorrússia soviética (ocupada pela Alemanha)','UKR':'Ucrânia soviética (ocupada pela Alemanha)','RUS':'Rússia soviética (ocupada pela Alemanha)'}
for y in(1941,1942,1943):
    d=leste(y); R_=zona(pol(d),pontos('leste',y),minkm2=600)
    for a,n in OC.items():
        g=limpo(R_['al'].buffer(.02).intersection(uni(y,URSS,a)),.02); 
        if a in('EST','LVA','LTU') : g=uni(y,URSS,a)
        g=unary_union([p for p in partes(g) if km2(p)>600 or a=='EST'])
        if not g.is_empty: Z.append([n,y,y,pol(g),0,CID31])
    Z.append(['Carélia Oriental (ocupação finlandesa)',y,y,pol(R_['fi'].buffer(.02).intersection(uni(y,URSS,'RUS'))),0,CID31])
poe('Bolsão da Curlândia (ocupado pela Alemanha)','1944',NE['LVA'].intersection(faixa((20.5,56.0),(21.35,56.38),(21.9,56.42),(22.4,56.5),(22.75,56.65),(23.0,56.85),(23.15,57.05),(23.0,57.5),(22.6,57.9),(20.5,57.9))),WP+'Courland Pocket',0)
# --- Polônia ocupada
def pol39(y): return uni(y,{'Governo Geral (ocupação alemã)'},'POL')
_dom=pol39(1942); BIA=pol(zona(pol(_dom),pontos('polonia',1942))['bi'].buffer(.02).intersection(_dom)); corta('1941-1944','POL',BIA,'Distrito de Białystok (ocupação alemã)',['Governo Geral (ocupação alemã)'])
guerra('polonia','1939-1944',lambda y:pol39(1940 if y<1941 else 1942),{'an':'Terras polonesas anexadas pela Alemanha'})
guerra('polonia44','1944',lambda y:uni(y,{'Governo Geral (ocupação alemã)','Distrito de Białystok (ocupação alemã)'},'POL'),{'ur':'Polônia (Governo Provisório)'})
# --- Espanha
for y in(1936,1937,1938):
    G=zona(NE['ESP'],pontos('espanha',y)+[(28.1,-15.4,'n'),(28.46,-16.25,'n'),(39.57,2.65,'n'),(38.9,1.43,'n'),(35.89,-5.31,'n'),(35.29,-2.94,'n')]); 
    for f,n in(('r','República Espanhola (guerra civil)'),): Z.append([n,y,y,pol(G[f].buffer(.01).intersection(NE['ESP'])),0,CID31])
# --- Turquia
def tur(y): return uni(y,{'Império Otomano','Turquia (governo de Ancara)'},'TUR')
guerra('turquia','1919-1922',tur,{'gr':'Esmirna e Trácia Oriental (ocupação grega)','al':'Constantinopla (ocupação aliada)','fr':'Cilícia (ocupação francesa)','it':'Sudoeste da Anatólia (ocupação italiana)'})
for z in Z:
    if z[0].startswith('Esmirna e') and z[1]==1919: z[0]='Esmirna (ocupação grega)'
# --- Rússia
def r19(y): return uni(y,{'Rússia Soviética'},'RUS UKR BLR KAZ TKM KGZ TJK UZB KAB').union(uni(y,{'Rússia Soviética'},'LTU'))
R19=zona(pol(r19(1919)),pontos('russia19',1919),minkm2=3000,P=.05)
for f,n in(('su','Sul da Rússia (Exército Branco)'),('no','Norte da Rússia (Exército Branco)'),('si','Sibéria e Extremo Oriente (Exército Branco)'),('po','Polônia (terras do leste ocupadas)')):
    Z.append([n,1919,1919,pol(R19[f].buffer(.02).intersection(r19(1919))),0,CID31])
def fer(y): return uni(y,{'República do Extremo Oriente'},'RUS')
guerra('priamur','1921',fer,{'pr':'Governo Provisório do Priamur (Exército Branco)'})
_b=lambda *c:[(a,b,f) for a,b,f in c]
SSB=_b((53.9,27.56,'b'),(54.23,28.5,'b'),(53.14,29.22,'b'),(53.02,27.55,'b'),(52.05,29.25,'b'),(53.5,28.43,'b'),(52.75,28.0,'b'),(55.19,30.2,'r'),(55.49,28.77,'r'),(54.5,30.42,'r'),(53.9,30.33,'r'),(52.44,30.98,'r'),(52.36,30.39,'r'),(53.52,30.24,'r'),(54.87,29.16,'r'),(52.9,30.03,'r'),(51.79,30.55,'r'),(54.87,28.7,'r'),(54.51,29.4,'r'))
for y in(1920,1921):
    g=zona(uni(y,{'Bielorrússia soviética'},'BLR'),SSB); Z.append(['Rússia Soviética (Vitebsk e Gomel)',y,y,pol(g['r']),0,WP+'Socialist Soviet Republic of Byelorussia'])
# --- China
MANN={'Manchúria (ocupação japonesa)'}
CH31=pol(ohm('Manchukuo',1940,'CHN').union(KWA)); 
guerra('manchuria','1931',CH31.difference(KWA),{'jp':'Manchúria (ocupação japonesa)'},minkm2=2000,P=.05)
corta('1932','CHN',pol(zona(pol(MAN),pontos('rehe',1932),minkm2=2000,P=.05)['re']),'República da China',['Manchukuo (Estado fantoche do Japão)'])
def chi(y): return uni(y,{'República da China','Manchúria (ocupação soviética)'} if y==1945 else {'República da China'},'CHN')
HB=adm('CHN','Hebei','Beijing','Tianjin')
CHN_={'jp':'China ocupada pelo Japão','mj':'Mengjiang (Mongólia Interior sob o Japão)','hd':'Leste de Hebei (governo autônomo sob o Japão)','pc':'China (Partido Comunista)'}
guerra('china','1935-1944',chi,CHN_,minkm2=1500,P=.05)
for z in Z:
    if z[0]==CHN_['hd']: z[3]=pol(z[3].intersection(HB))
    if z[0]==CHN_['jp'] and z[1]>1937: z[0]='China ocupada pelo Japão (governos fantoches)' if z[1]<1940 else 'China ocupada pelo Japão (governo de Wang Jingwei, Estado fantoche)'
_c=zona(pol(chi(1945)),pontos('china',1945),minkm2=1500,P=.05); Z.append([CHN_['pc'],1945,1945,pol(_c['pc']),0,CID31]); corta('1945','CHN',pol(unary_union([p for p in partes(pol(_c['cn'].buffer(.02))) if p.bounds[1]<44])),'República da China',['Manchúria (ocupação soviética)'])
guerra('soviete','1931-1934',chi,{'pc':'República Soviética da China'},minkm2=1000,P=.05,alcance={'pc':90},troca={'cn':'gov'})
GOV={1919:('Guangdong','Guangxi','Yunnan','Guizhou','Hainan'),1920:('Guangdong','Hainan'),1921:('Guangdong','Guangxi','Hainan'),1923:('Guangdong',),1924:('Guangdong',),1925:('Guangdong','Guangxi','Hainan'),1926:('Guangdong','Guangxi','Hainan','Guizhou','Hunan','Hubei','Jiangxi','Fujian'),
     1927:('Guangdong','Guangxi','Hainan','Guizhou','Yunnan','Hunan','Hubei','Jiangxi','Fujian','Zhejiang','Shanghai','Sichuan','Chongqing','Henan','Shaanxi','Gansu','Ningxia','Qinghai','Shanxi')}
for y,l in GOV.items():
    g=adm('CHN',*l); 
    if y==1927: g=g.union(adm('CHN','Jiangsu','Anhui').intersection(box(114,29,122.5,33.2)))
    Z.append(['China (governo militar de Cantão)' if y<1925 else 'China (Governo Nacionalista)',y,y,pol(limpo(g).intersection(uni(y,{'República da China','República da China (governo de Beiyang)'},'CHN'))),0,'Natural Earth 10m (províncias) + '+WP+'Warlord Era; Northern Expedition'])
KAS=zona(XJ,_b((39.47,75.99,'e'),(38.41,77.24,'e'),(37.11,79.93,'e'),(37.62,78.28,'e'),(38.93,76.17,'e'),(36.86,81.68,'e'),(39.79,78.55,'e'),(41.17,80.26,'x'),(41.72,82.94,'x'),(43.8,87.6,'x'),(43.9,81.3,'x'),(41.73,86.15,'x'),(39.02,88.17,'x'),(42.83,93.5,'x'),(38.14,85.53,'x')),minkm2=2000,P=.05)
Z.append(['República Islâmica do Turquestão Oriental',1933,1933,pol(KAS['e']),0,WP+'First East Turkestan Republic'])
ILI=zona(XJ,_b((43.9,81.3,'e'),(44.05,80.87,'e'),(43.4,83.25,'e'),(43.8,82.5,'e'),(43.15,81.13,'e'),(43.48,82.23,'e'),(43.2,81.8,'e'),(46.75,82.98,'x'),(44.43,84.68,'x'),(44.6,82.9,'x'),(44.9,82.07,'x'),(47.85,88.13,'x'),(41.72,82.94,'x'),(41.17,80.26,'x'),(43.8,87.6,'x'),(42.3,84.3,'x'),(41.8,81.87,'x'),(43.3,84.9,'x')),minkm2=2000,P=.05)
Z.append(['República do Turquestão Oriental (Ili)',1944,1944,pol(ILI['e']),0,WP+'Second East Turkestan Republic; Ili Rebellion'])
# --- África
guerra('cirenaica','1941-1942',lambda y:uni(y,{'Líbia Italiana'},'LBY'),{'al':'Cirenaica (ocupação britânica)'} ,minkm2=3000,P=.05)
Z[-1][0]='Líbia (ocupação britânica)' if Z[-1][3].area>Z[-2][3].area*1.4 else Z[-1][0]
guerra('tunisia','1942',NE['TUN'],{'ei':'Tunísia (ocupação do Eixo)'})
guerra('etiopia','1935',lambda y:uni(y,{'Etiópia'},'ETH'),{'it':'Etiópia (ocupada pela Itália)'})
_l={'i':[],'l':[]}
LIB=[('Tripoli',32.89,13.18,1919),('Zuwarah',32.93,12.08,1919),('Homs',32.65,14.26,1919),('Benghazi',32.12,20.07,1919),('Derna',32.76,22.64,1919),('Tobruk',32.08,23.96,1919),('Al Marj',32.49,20.83,1919),('Azizia',32.53,13.02,1922),('Gharyan',32.17,13.02,1922),('Yafran',32.06,12.53,1922),('Nalut',31.87,10.98,1922),('Misrata',32.38,15.09,1923),('Tarhuna',32.43,13.63,1923),('Bani Walid',31.75,13.99,1923),('Ghadames',30.13,9.5,1924),('Mizda',31.45,12.98,1924),('Sirte',31.2,16.59,1924),('Ajdabiya',30.75,20.22,1923),('Jaghbub',29.74,24.52,1926),('Hun',29.13,15.95,1928),('Zella',28.55,17.55,1928),('Jalu',29.03,21.55,1928),('Brak',27.55,14.27,1929),('Sabha',27.04,14.43,1929),('Murzuq',25.92,13.92,1930),('Ghat',24.96,10.18,1930),('Awbari',26.59,12.78,1930)]
for y in range(1919,1931):
    p=[(a,b,'i' if y>=c else 'l') for _,a,b,c in LIB]+[(24.2,23.3,'l'),(25.8,21.1,'l'),(23.3,20.3,'l')]
    if y>=1930: p+=[(22.6,14.5,'i'),(24.8,17.5,'i')]
    else: p+=[(22.6,14.5,'l'),(24.8,17.5,'l')]
    G=zona(uni(y,{'Tripolitânia Italiana','Cirenaica Italiana'},'LBY'),p,minkm2=250,P=.03); Z.append(['Interior da Líbia (fora do controle italiano)',y,y,pol(G['l']),0,WP+'Pacification of Libya; Italian Libya'])
OG=f23('b-ogaden-britanico'); CH='b-'
# --- Oriente Médio
_a=_b((21.42,39.83,'x'))
guerra('hejaz24','1924',lambda y:uni(y,{'Reino de Hejaz'},'SAU'),{'ne':'Sultanato de Négede'},P=.03)
AS=NE['SAU'].intersection(ASI.buffer(.3)); IDR=_b((17.15,42.63,'d'),(16.89,42.55,'d'),(16.97,42.83,'d'),(17.72,42.25,'d'),(18.21,41.54,'d'),(16.7,42.93,'d'),(17.3,42.75,'d'),(18.22,42.5,'n'),(18.3,42.73,'n'),(18.55,42.05,'n'),(20.0,42.6,'n'),(17.49,44.13,'n'),(17.66,43.52,'n'),(19.13,41.08,'n'),(18.98,42.1,'n'),(17.97,42.35,'n'))
G=zona(pol(ASI),IDR)
for t in ANOS:
    if 1921<=t<=1929: Z.append(['Emirado Idríssida de Asir',t,t,pol(G['d']),0,WP+'Idrisid Emirate of Asir'])
TIH=_b((14.8,42.95,'d'),(15.70,42.69,'d'),(16.32,42.81,'d'),(15.33,43.01,'d'),(15.09,42.72,'d'),(15.0,42.97,'d'),(15.35,44.2,'i'),(15.69,43.6,'i'),(15.06,43.29,'i'),(14.2,43.31,'i'),(14.52,43.32,'i'),(16.94,43.76,'i'),(14.68,43.6,'i'),(15.9,43.4,'i'),(16.25,43.3,'i'),(13.32,43.25,'i'),(13.58,44.02,'i'),(14.54,44.4,'i'),(15.46,45.32,'i'))
G=zona(uni(1921,{RED},'YEM'),TIH)
for t in(1921,1922,1923,1924): Z.append(['Emirado Idríssida de Asir',t,t,pol(G['d']),0,WP+'Idrisid Emirate of Asir; Al Hudaydah'])
MAAN=_b((30.19,35.73,'h'),(29.53,35.0,'h'),(29.32,36.0,'h'),(30.32,35.48,'h'),(29.6,37.2,'h'),(30.84,35.6,'t'),(31.18,35.7,'t'),(31.95,35.93,'t'),(31.83,36.82,'t'),(30.53,35.56,'t'),(30.8,36.7,'t'),(31.5,37.0,'t'))
for y in range(1920,1925): G=zona(uni(y,{'Transjordânia (mandato britânico)'},'JOR'),MAAN); Z.append(['Reino de Hejaz',y,y,pol(G['h']),0,WP+'Ma\'an; Aqaba (vilaiete de Maã até 1925)'])
guerra('ira','1920',NE['IRN'],{'gi':'República Soviética do Guilão'}); guerra('ira','1945',NE['IRN'],{'az':'Governo Popular do Azerbaijão','mh':'Mahabad (governo curdo)'})
# --- Sudeste da Ásia e Pacífico
guerra('birmania','1944',lambda y:uni(y,{'Estado da Birmânia (Estado fantoche do Japão)'},'MMR'),{'al':'Birmânia (retomada pelos britânicos)'})
guerra('novaguine','1942-1944',NE['PNG'],{'jp':'Nova Guiné (ocupação japonesa)'})
guerra('novaguineh','1942-1944',lambda y:NE['IDN'].intersection(box(127,-9.5,141.1,2.8)),{'al':'Nova Guiné Holandesa (sob os Aliados)'})
guerra('filipinas','1941',NE['PHL'],{'jp':'Filipinas (ocupação japonesa)'}); guerra('filipinas','1944',NE['PHL'],{'eu':'Filipinas (retomadas pelos Estados Unidos)'})
guerra('malaia41','1941',lambda y:unary_union([NE['MYS'],NE['SGP']]).intersection(box(99,1,104.7,7)),{'jp':'Malaia (ocupação japonesa)'})
guerra('vietna45','1945',NE['VNM'],{'vm':'Vietnã (Viet Minh)'})
poe('Ilhas Gilbert (ocupação japonesa)','1942',NE['KIR'].intersection(box(172,-3,177.5,4)),WP+'Japanese occupation of the Gilbert Islands',2)
poe('Attu e Kiska (ocupação japonesa)','1942',NE['USA'].intersection(box(172,51.7,178,53.2)),WP+'Aleutian Islands campaign',2)
poe('Ilhas Salomão (ocupação japonesa)','1942',NE['SLB'].intersection(faixa((155,-8.7),(155,-6.4),(158,-6.4),(160.0,-8.0),(159.9,-8.62),(159.2,-8.7))),WP+'Solomon Islands campaign',0)
poe('Ilhas Salomão (ocupação japonesa)','1943',NE['SLB'].intersection(faixa((155,-7.35),(155,-6.4),(158,-6.4),(158,-7.8),(157.0,-7.45),(156.4,-7.3))),WP+'Solomon Islands campaign',0)
FI42=_b((45.19,5.72,'i'),(43.7,7.27,'i'),(43.55,7.01,'i'),(44.09,6.24,'i'),(44.56,6.08,'i'),(45.57,5.92,'i'),(45.9,6.13,'i'),(44.9,6.64,'i'),(43.54,6.46,'i'),(43.12,6.13,'i'),(44.93,4.89,'i'),(44.56,4.75,'i'),(44.2,5.94,'i'),(43.84,5.78,'i'),(45.76,4.84,'a'),(43.95,4.81,'a'),(43.3,5.38,'a'),(43.53,5.45,'a'),(43.12,5.93,'a'),(44.73,4.6,'a'),(45.44,4.39,'a'),(45.52,4.87,'a'),(44.14,4.81,'a'),(46.2,5.23,'a'),(43.84,4.36,'a'),(46.19,6.2,'a'))
g=zona(uni(1942,{'França de Vichy (ocupada pela Alemanha e Itália)'},'FRA').intersection(box(4,42.8,8,46.5)),FI42)['i']; Z.append(['França (ocupação italiana)',1942,1942,pol(g),0,WP+'Italian occupation of France'])
# --- Europa em 1944 e no pós-guerra de 1919
guerra('iugoslavia44','1944',lambda y:unary_union([g.buffer(1e-4) for a in 'SRB HRV BIH SVN MNE MKD KOS'.split() for n,g,o in D[y][a] if o not in('German occupation of Italy','Kingdom of Hungary')]),{'pa':'Iugoslávia (governo dos partisans)'})
guerra('hungria44','1944',NE['HUN'],{'ur':'Hungria (ocupação soviética)'})
guerra('eslovaquia44','1944',NE['SVK'],{'ur':'Eslováquia oriental (ocupação soviética)'})
guerra('franca44','1944',NE['FRA'].intersection(box(-6,41,9,51.5)),{'al':'Bolsões na França (ocupação alemã)'},minkm2=60,alcance={'al':28},troca={'fr':'gov'})
guerra('belgica44','1944',unary_union([NE['BEL'],NE['LUX']]),{'al':'Ardenas (ofensiva alemã)'},minkm2=100)
guerra('holanda44','1944',NE['NLD'].intersection(box(3,50,8,54)),{'li':'Sul dos Países Baixos (libertado)'},minkm2=100)
guerra('noruega44','1944',NE['NOR'].intersection(box(4,57,32,72)),{'li':'Finnmark oriental (libertado pela União Soviética)'})
guerra('alemanha44','1944',NE['DEU'],{'eu':'Aachen (ocupação aliada)'},minkm2=60,alcance={'eu':22},troca={'al':'gov'})
guerra('franca40','1940-1942',lambda y:uni(y,{'França de Vichy (norte ocupado pela Alemanha)','França de Vichy (ocupada pela Alemanha e Itália)'},'FRA').intersection(box(-6,42,9,51.5)),{'oc':'França (norte e oeste ocupados pela Alemanha)'})
guerra('hungria19','1919-1920',NE['HUN'],{'ro':'Leste da Hungria (ocupação romena)','se':'Baranya e Baja (ocupação sérvia)'})
guerra('polonia19','1919',lambda y:uni(y,{'Alemanha'},'POL').intersection(box(14,50.2,19.8,54)),{'po':'Polônia (Grande Polônia)'})
guerra('letonia19','1919',NE['LVA'],{'ru':'Letgália (ocupação soviética)'})
FIU=NE['HRV'].intersection(faixa((14.40,45.31),(14.405,45.40),(14.47,45.40),(14.475,45.31))); poe('Dalmácia (ocupação italiana)','1919',unary_union([adm('HRV','Zadarska','Šibensko-Kninska')]+[NE['HRV'].intersection(box(*b)) for b in((15.95,42.95,16.3,43.12),(16.35,43.08,17.25,43.25),(16.55,42.68,17.25,42.99),(17.28,42.66,17.8,42.83))]),WP+'Governorate of Dalmatia',0); poe('Fiume (governo de D’Annunzio)','1919',FIU,WP+'Free State of Fiume',0); poe('Estado Livre de Fiume','1920-1923',FIU,WP+'Free State of Fiume',0)
ERA={}
CHAC=pol(unary_union([adm('PRY','Alto Paraguay','Boquerón','Presidente Hayes'),ohm('Paraguay',1925,'BOL')]).buffer(.004)); poe('Chaco Boreal (disputado por Bolívia e Paraguai)','1919-1934',CHAC,WP+'Chaco War',0); poe('Chaco Boreal, disputado (controlado pelo Paraguai)','1935-1937',CHAC,WP+'Chaco War',0)
ORI=limpo(ohm('Ecuador',1922,'PER').difference(NE['ECU'])); poe('Maynas, disputado (controlado pelo Peru)','1919-1941',ORI,WP+'Ecuadorian–Peruvian territorial dispute; OpenHistoricalMap',0)

poe('Creta (ocupação alemã)','1944',NE['GRC'].intersection(faixa((23.4,35.7),(23.4,35.2),(23.75,35.38),(24.1,35.38),(24.3,35.45),(24.3,35.7))),WP+'Battle of Crete; Axis occupation of Greece (perímetro de Chania)',0)
poe('Cidade do Vaticano','1929-1945',Point(12.4534,41.9034).buffer(.012),'Natural Earth 10m',2)
# --- Somalilândia: Estado Dervixe até a campanha de janeiro-fevereiro de 1920 (mesmas cidades do bloco 1900-1918)
_b=lambda *p:[(a,b,c) for a,b,c in p]
DV2=_b((9.15,48.42,'d'),(9.15,47.48,'d'),(8.48,47.36,'d'),(8.33,48.3,'d'),(8.8,48.6,'d'),(9.6,48.0,'d'),(10.55,47.75,'d'),(8.23,46.33,'x'),(9.52,45.53,'x'),(8.95,46.4,'x'),(10.44,45.02,'x'),(9.56,44.06,'x'),(10.62,47.37,'x'),(11.15,48.2,'x'),(10.9,46.9,'x'),(9.95,45.2,'x'),(10.4,46.4,'x'))
poe('Estado Dervixe','1919',zona(NE['SOL'],DV2,P=.03)['d'],WP+'Dervish movement (Somali); Taleh',0)
# --- Putumayo: peruano de fato até a entrega de 1930 (Tratado Salomón-Lozano, aprovado em dezembro de 1927)
PUT=NE['COL'].intersection(faixa((-74.35,-2),(-74.35,-.55),(-73.4,-.62),(-72.4,-.62),(-71.7,-.95),(-71.0,-1.35),(-70.3,-1.6),(-69.9,-1.42),(-69.45,-1.3),(-69.3,-1.7),(-69.6,-2.9),(-69.8,-2.9),(-70.3,-2.5),(-70.95,-2.6),(-72.5,-2.6))).difference(LET); poe('Putumayo, disputado (controlado pelo Peru)','1919-1929',PUT,WP+'Putumayo genocide; Salomón–Lozano Treaty',0)
