# Zonas de guerra e de ocupação e territórios menores, por cima da partição. Z: [nome, ano, ano, forma, certeza, fonte]
Z=[]; CID32='pontos32.txt (cidades; Wikipedia e Cliopatria)'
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
                Z.append([nomes[f],y,y,g,0,CID32])
def poe(nome,t,g,fonte,c=2):
    ys=anos(t); assert not g.is_empty,nome; Z.append([nome,ys[0],ys[-1],pol(g),c,fonte])
WP='Wikipedia: '

_b=lambda *c:[(a,b,f) for a,b,f in c]
def u(y,nomes,paises): return uni(y,set(nomes),paises)
def zpts(nome,t,dom,p,fac,fonte,**k):
    """zona por pontos escritos aqui: p(y) -> pontos"""
    for y in anos(t):
        d=dom(y) if callable(dom) else dom; G=zona(pol(d),p(y),**k)
        if fac in G: Z.append([nome,y,y,pol(make_valid(G[fac].buffer(.02).intersection(d))),0,fonte])
EURB=box(-6,41,9.8,51.6)
# --- Frente ocidental
guerra('oeste','1914-1917',lambda y:u(y,['França'],'FRA').intersection(EURB),{'al':'Norte da França (ocupação alemã)'},minkm2=60,P=.015)
guerra('oeste','1914-1917',lambda y:u(y,['Bélgica'],'BEL'),{'al':'Bélgica (ocupação alemã)'},minkm2=60,P=.015)
guerra('alsacia','1914-1917',lambda y:u(y,[IA],'FRA'),{'fr':'França'},minkm2=60,P=.015)
# --- Itália
guerra('isonzo','1915-1916',lambda y:u(y,[AH],'ITA SVN'),{'it':'Áreas da Áustria-Hungria ocupadas pela Itália'},minkm2=60,P=.015)
guerra('veneto','1917',lambda y:u(y,['Reino da Itália'],'ITA').intersection(box(10.5,44.5,14,47)),{'au':'Friul e Vêneto (ocupação austro-húngara)'},minkm2=60,P=.015)
# --- Frente oriental
GALB=unary_union([NE['POL'],adm('UKR',"L'viv","Ternopil'","Ivano-Frankivs'k",'Chernivtsi'),adm('ROU','Suceava')]).buffer(.01)   # Galícia e Bucovina: a Transilvânia e a Transcarpátia ficaram com a Áustria-Hungria
def gl(y): return unary_union([u(y,[IR,RS,AH],'POL BLR LTU LVA EST UKR ROU'),u(y,[IA],'POL RUS LTU').intersection(box(18.9,53,24,56))]).intersection(box(17,46.6,31,60))
RUS_={'POL':'Polônia russa (ocupação alemã e austro-húngara)','LTU':'Lituânia (ocupação alemã)','LVA':'Letônia (ocupação alemã)','BLR':'Bielorrússia ocidental (ocupação alemã)','UKR':'Volínia (ocupação alemã e austro-húngara)'}
for y in range(1914,1918):
    d=gl(y).union(u(y,['República Popular Ucraniana'],'UKR').intersection(box(20,46.6,31,60))) if y==1917 else gl(y); G=zona(pol(d),pontos('gleste',y),minkm2=500)
    for a,n in RUS_.items():
        if y==1914 and a!='POL': continue
        g=G['cp'].buffer(.02).intersection(u(y,[IR,RS,'República Popular Ucraniana'],a)); g=unary_union([p for p in partes(g) if km2(p)>300]); 
        if not g.is_empty: Z.append([n,y,y,pol(limpo(g)),0,CID32])
    g=G['ru'].buffer(.02).intersection(u(y,[AH],'POL UKR ROU')).intersection(GALB); g=unary_union([p for p in partes(g) if km2(p)>300]); Z.append(['Galícia e Bucovina (ocupação russa)',y,y,pol(limpo(g)),0,CID32])
    if y==1914: g=G['ru'].buffer(.02).intersection(u(y,[IA],'POL RUS LTU')); Z.append(['Prússia Oriental (ocupação russa)',y,y,pol(unary_union([p for p in partes(limpo(g)) if km2(p)>300])),0,CID32])
poe('Ilhas da Estônia (ocupação alemã)','1917',adm('EST','Saare','Hiiu'),WP+'Operation Albion',2)
guerra('romenia','1916-1917',lambda y:u(y,['Romênia'],'ROU'),{'cp':'Romênia (ocupação das Potências Centrais)'})
# --- Bálcãs
EUTR=max((p for p in partes(NE['TUR']) if p.contains(Point(27.5,41.2))),key=lambda p:p.area).buffer(.005)
def b12(y): return u(y,[IO],'GRC BGR MKD KOS SRB MNE').union(u(y,[IO],'TUR').intersection(EUTR))
guerra('balcas12','1912',b12,{'gr':'Grécia','bu':'Bulgária','se':'Sérvia','mo':'Reino de Montenegro'})
_g=next(k[3] for k in reversed(Z) if k[0]=='Bulgária' and k[1]==1912).intersection(EUTR); Z.append(['Trácia Oriental (ocupação búlgara)',1912,1912,pol(limpo(_g)),0,CID32])
guerra('albania12','1912',NE['ALB'],{'se':'Albânia (ocupação sérvia)','gr':'Epiro do Norte (ocupação grega)','ab':'Albânia'})
corta('1913','ALB',None,'Albânia'); corta('1914','ALB',None,'Principado da Albânia'); corta('1915','ALB',None,'Albânia'); corta('1916-1917','ALB',None,'Albânia (ocupação austro-húngara)'); corta('1918','ALB',None,'Albânia (ocupação italiana)')
guerra('albania','1913-1918',NE['ALB'],{'mo':'Shkodër (ocupação montenegrina)','gr':'Epiro do Norte (ocupação grega)','it':'Albânia (ocupação italiana)','fr':'Korçë (ocupação francesa)'},minkm2=150)
corta('1915-1917','SRB MKD KOS',None,'Sérvia (ocupação austro-húngara)',['Sérvia'])
guerra('servia','1915-1917',lambda y:u(y,['Sérvia (ocupação austro-húngara)'],'SRB MKD KOS'),{'bu':'Sérvia e Macedônia (ocupação búlgara)','al':'Monastir (retomada pelos Aliados)'},minkm2=150)
guerra('grecia','1916-1917',lambda y:u(y,['Grécia','Grécia (Governo de Defesa Nacional)'],'GRC').intersection(box(20.8,40.2,25.6,41.8)),{'bu':'Macedônia Oriental (ocupação búlgara)'})
# --- Fim de 1918 na Europa central
DAL=unary_union([adm('HRV','Zadarska','Šibensko-Kninska')]+[NE['HRV'].intersection(box(*b)) for b in((15.95,42.95,16.3,43.12),(16.35,43.08,17.25,43.25),(16.55,42.68,17.25,42.99),(17.28,42.66,17.8,42.83))]); poe('Dalmácia (ocupação italiana)','1918',DAL,WP+'Governorate of Dalmatia',0)
FIU=NE['HRV'].intersection(faixa((14.40,45.31),(14.405,45.40),(14.47,45.40),(14.475,45.31))); poe('Fiume (ocupação aliada)','1918',FIU,WP+'Free State of Fiume; Italian Regency of Carnaro',0)
poe('Baranya e Baja (ocupação sérvia)','1918',f31('Baranya e Baja (ocupação sérvia)'),WP+'Serbian–Hungarian Baranya–Baja Republic',0)
TRS=o31('Kingdom of Romania',1925,'ROU').difference(ohm('Kingdom of Romania',1915,'ROU')).difference(box(24.6,47.35,27.5,48.4)); TRS=pol(limpo(TRS,.02))
guerra('romenia18','1918',TRS,{'hu':'Hungria','se':'Banato (ocupação sérvia)'})
guerra('eslovaquia18','1918',NE['SVK'],{'hu':'Hungria'})
guerra('posnania18','1918',lambda y:u(y,['Alemanha'],'POL'),{'po':'Polônia (Grande Polônia)'},minkm2=300)
# --- Rússia no fim de 1917
def r17(y): return u(y,[RS],'RUS').intersection(box(34,41,66,60))
guerra('russia17','1917',r17,{'d':'Don (governo cossaco)','k':'Kuban (governo cossaco)','o':'Orenburg (governo cossaco)','t':'Terek e Daguestão (governos locais)'},minkm2=3000,P=.05)
guerra('ucrania17','1917',lambda y:u(y,['República Popular Ucraniana'],'UKR').intersection(box(30,44,41,52.5)),{'r':RS},troca={'u':'u'})
# --- Rússia no fim de 1918
def r18(y): return u(y,[RS],'RUS KAZ KGZ TJK TKM UZB KAB')
guerra('russia18','1918',r18,{'s':'Sul da Rússia (Exército Branco)','n':'Norte da Rússia (Exército Branco)','b':'Sibéria e Extremo Oriente (Exército Branco)','m':'República das Montanhas do Cáucaso do Norte','tr':'Transcáspia (governo antibolchevique)'},minkm2=3000,P=.05)
guerra('baltico18','1918',lambda y:u(y,['Estônia','Letônia','Lituânia'],'EST LVA LTU'),{'r':RS})
def by18(y): return u(y,[RS],'BLR').union(u(y,['Polônia'],'POL').intersection(box(21.8,51.8,24.5,54.6)))
guerra('belarus18','1918',by18,{'al':'Ober Ost (ocupação alemã)'})
guerra('ucrania18','1918',lambda y:u(y,['República Popular Ucraniana'],'UKR'),{'r':RS,'fr':'Odessa (ocupação francesa)','w':'Sul da Rússia (Exército Branco)'},alcance={'fr':45},troca={'u':'gov'})
guerra('galicia18','1918',lambda y:u(y,['República Popular da Ucrânia Ocidental'],'UKR'),{'po':'Polônia'})
# --- Cáucaso, Mesopotâmia, Síria e Arábia
guerra('caucaso','1914-1917',lambda y:u(y,[IO],'TUR').intersection(box(36,36.5,45,41.6)),{'ru':'Anatólia Oriental (ocupação russa)'})
guerra('iraque','1914-1917',lambda y:u(y,[IO],'IRQ'),{'br':'Mesopotâmia (ocupação britânica)'})
guerra('palestina','1917',lambda y:u(y,[IO],'ISR PSX'),{'br':'Palestina (ocupação britânica)'},minkm2=100)
poe('Sinai (ocupação otomana)','1914-1915',adm('EGY',"Shamal Sina'","Janub Sina'").intersection(faixa((32.85,31.4),(32.95,30.3),(33.2,29.5),(34.95,29.4),(34.3,31.4))),WP+'Sinai and Palestine campaign; Raid on the Suez Canal',0)
guerra('hejaz','1916-1918',lambda y:u(y,['Reino de Hejaz'],'SAU'),{'ot':IO},P=.04)
poe('Reino de Hejaz','1917',NE['JOR'].intersection(Point(35.0,29.45).buffer(.3)),WP+'Battle of Aqaba',0)
CON=f31('Constantinopla (ocupação aliada)'); poe('Constantinopla (ocupação aliada)','1918',CON,WP+'Occupation of Constantinople',0)
poe('Cilícia (ocupação francesa)','1918',unary_union([f31('Cilícia (ocupação francesa)').buffer(.001).intersection(adm('TUR','Adana','Mersin','Osmaniye','Hatay')),NE['TUR'].intersection(adm('TUR','Hatay'))]),WP+'Franco-Turkish War',0)
IDR=_b((17.15,42.63,'d'),(16.89,42.55,'d'),(16.97,42.83,'d'),(17.72,42.25,'d'),(18.21,41.54,'d'),(16.7,42.93,'d'),(17.3,42.75,'d'),(18.22,42.5,'n'),(18.3,42.73,'n'),(18.55,42.05,'n'),(20.0,42.6,'n'),(17.49,44.13,'n'),(17.66,43.52,'n'),(19.13,41.08,'n'),(18.98,42.1,'n'),(17.97,42.35,'n'))
G=zona(pol(ASI),IDR); poe('Emirado Idríssida de Asir','1909-1917',G['d'],WP+'Idrisid Emirate of Asir',0); poe('Emirado Idríssida de Asir','1918',ASI,WP+'Idrisid Emirate of Asir; Emirate of Upper Asir',0)
# --- Líbia: cidades com guarnição italiana em 31/12
LIB=[('Tripoli',32.89,13.18,'1911-1918'),('Homs',32.65,14.26,'1911-1918'),('Benghazi',32.12,20.07,'1911-1918'),('Derna',32.76,22.64,'1911-1918'),('Tobruk',32.08,23.96,'1911-1918'),('Zuwarah',32.93,12.08,'1912-1914 1916-1918'),('Azizia',32.53,13.02,'1912-1914'),('Gharyan',32.17,13.02,'1912-1914'),('Tarhuna',32.43,13.63,'1913-1914'),('Yafran',32.06,12.53,'1913-1914'),('Nalut',31.87,10.98,'1913-1914'),('Misrata',32.38,15.09,'1912-1914'),('Bani Walid',31.75,13.99,'1913-1914'),('Mizda',31.45,12.98,'1913-1914'),('Ghadames',30.13,9.5,'1913'),('Sirte',31.2,16.59,'1913-1914'),('Hun',29.13,15.95,'1913'),('Brak',27.55,14.27,'1913'),('Al Marj',32.49,20.83,'1913-1918'),('Shahhat',32.83,21.86,'1913-1918'),('Ajdabiya',30.75,20.22,'1914-1916'),('Zella',28.55,17.55,''),('Jaghbub',29.74,24.52,''),('Jalu',29.03,21.55,''),('Sabha',27.04,14.43,''),('Murzuq',25.92,13.92,''),('Ghat',24.96,10.18,''),('Awbari',26.59,12.78,''),('Kufra',24.2,23.3,''),('Tazirbu',25.8,21.1,''),('Rebiana',23.3,20.3,''),('Sul',22.6,14.5,''),('Sul2',24.8,17.5,'')]
plib=lambda y:[(a,b,'i' if y in anos(t) else 'l') for _,a,b,t in LIB]
FL=WP+'Italian invasion of Libya; Pacification of Libya; Senussi campaign'
zpts('Costa da Líbia (ocupação italiana)','1911',lambda y:u(y,[IO],'LBY'),plib,'i',FL,minkm2=250,P=.03)
zpts('Interior da Líbia (fora do controle italiano)','1912-1918',lambda y:u(y,['Tripolitânia Italiana','Cirenaica Italiana'],'LBY'),plib,'l',FL,minkm2=250,P=.03)
# --- África
guerra('marrocos','1907-1911',lambda y:u(y,['Marrocos'],'MAR'),{'fr':'Marrocos (ocupação francesa)','es':'Marrocos (ocupação espanhola)'},P=.03)
guerra('camaroes','1914-1915',lambda y:u(y,['Camarões Alemão'],'CMR NGA GAB COG CAF TCD'),{'al':'Camarões (ocupação francesa e britânica)'},P=.03)
guerra('tanga16','1916',lambda y:u(y,['África Oriental Alemã'],'TZA'),{'br':'África Oriental Alemã (ocupação britânica)','be':'Tabora e Kigoma (ocupação belga)'},P=.04)
guerra('nigeria','1900-1902',lambda y:u(y,[NN],'NGA'),{'so':'Califado de Sokoto'},P=.03)
def som(y): return unary_union([NE['SOL'],NE['SOM'].intersection(box(46,6.5,51.5,12))])
DV1=_b((7.98,49.85,'d'),(8.0,49.3,'d'),(8.2,48.9,'d'),(8.41,48.48,'d'),(7.8,48.9,'d'),(6.6,49.0,'x'),(7.2,49.3,'x'),(6.77,47.43,'x'),(9.5,49.1,'x'),(9.5,50.8,'x'),(8.6,50.1,'x'),(8.48,47.36,'x'),(8.23,46.33,'x'),(9.15,48.42,'x'),(11.28,49.18,'x'),(10.6,47.4,'x'))
poe('Estado Dervixe','1905-1908',zona(pol(som(1905)),DV1,P=.03)['d'],WP+'Dervish movement (Somali); Illig Treaty',0)
DV2=_b((9.15,48.42,'d'),(9.15,47.48,'d'),(8.48,47.36,'d'),(8.33,48.3,'d'),(8.8,48.6,'d'),(9.6,48.0,'d'),(10.55,47.75,'d'),(8.23,46.33,'x'),(9.52,45.53,'x'),(8.95,46.4,'x'),(10.44,45.02,'x'),(9.56,44.06,'x'),(10.62,47.37,'x'),(11.15,48.2,'x'),(10.9,46.9,'x'),(9.95,45.2,'x'),(10.4,46.4,'x'))
poe('Estado Dervixe','1909-1918',zona(NE['SOL'],DV2,P=.03)['d'],WP+'Dervish movement (Somali); Taleh',0)
# --- China
guerra('zhili1900','1900',HB,{'al':'Zhili (ocupação das potências)'},P=.03)
MR='Manchúria (ocupação russa)'
guerra('manch04','1904',lambda y:u(y,[MR],'CHN'),{'jp':'Manchúria (ocupação japonesa)'},P=.04); guerra('manch05','1905',lambda y:u(y,[MR],'CHN'),{'jp':'Manchúria (ocupação japonesa)'},P=.04)
# --- América
guerra('mexico','1913-1914',NE['MEX'],{'c':'México (constitucionalistas)','v':'México (Convenção: Villa e Zapata)'},P=.04,minkm2=2000)
poe('Morelos (zapatistas)','1912-1913 1915-1917'.split()[0],adm('MEX','Morelos'),WP+'Emiliano Zapata',0) if 0 else None
poe('Morelos (zapatistas)','1915-1917',adm('MEX','Morelos'),WP+'Emiliano Zapata; Liberation Army of the South',0)
CHAC=f31('Chaco Boreal (disputado por Bolívia e Paraguai)'); poe('Chaco Boreal (disputado por Bolívia e Paraguai)','1900-1918',CHAC,WP+'Chaco War',0)
ORI=f31('Maynas, disputado (controlado pelo Peru)'); poe('Maynas, disputado (controlado pelo Peru)','1900-1918',ORI,WP+'Ecuadorian–Peruvian territorial dispute; OpenHistoricalMap',0)
PUT=NE['COL'].intersection(faixa((-74.35,-2),(-74.35,-.55),(-73.4,-.62),(-72.4,-.62),(-71.7,-.95),(-71.0,-1.35),(-70.3,-1.6),(-69.9,-1.42),(-69.45,-1.3),(-69.3,-1.7),(-69.6,-2.9),(-69.8,-2.9),(-70.3,-2.5),(-70.95,-2.6),(-72.5,-2.6))).difference(LET); poe('Putumayo, disputado (controlado pelo Peru)','1908-1918',PUT,WP+'Putumayo genocide; Salomón–Lozano Treaty',0)
