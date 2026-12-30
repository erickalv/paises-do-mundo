# Zonas de guerra, de ocupação e reinos sem fronteira traçada, 1800-1814 (linha solta). Pontos em pontos36.txt
Z=[]; CID32='pontos36.txt (cidades; Wikipedia e Cliopatria)'
def uni(y,nomes,paises=None): return unary_union([g.buffer(1e-4) for a in (paises.split() if paises else D[y]) for n,g,_ in D[y][a] if n in nomes])
def pontos(reg,y,troca={}): return [(a,b,troca.get(f,f)) for a,b,f,_ in CID.get((reg,y),[])]
_z={}
def _zona1(q): return zona(*q[:2],**q[2])
def guerra(reg,t,dom,nomes,troca={},extra=(),**k):
    """nomes: {facção: nome}; as facções sem nome ficam com o país de baixo"""
    varias(reg,{y:nomes for y in anos(t)},dom,troca,extra,**k)
def varias(reg,nomes,dom,troca={},extra=(),**k):
    """o mesmo para vários anos de uma vez (nomes: {ano: {facção: nome}}): anos com as mesmas cidades e o mesmo chão são desenhados uma vez só, em paralelo"""
    from multiprocessing import get_context
    c={}; ds={}; f=[]
    for y in nomes:
        d=dom(y) if callable(dom) else dom; p=pontos(reg,y,troca)+list(extra); assert p,(reg,y)
        c[y]=(tuple(sorted(p)),round(d.area,3),tuple(round(v,2) for v in d.bounds),str(k)); ds[y]=d
        if c[y] not in _z and c[y] not in [q[0] for q in f]: f.append((c[y],(pol(d),p,k)))
    if len(f)>1:
        with get_context('fork').Pool(4) as P_: r=P_.map(_zona1,[q[1] for q in f],chunksize=1)
    else: r=[_zona1(q[1]) for q in f]
    _z.update({q[0]:g for q,g in zip(f,r)})
    for y,nm in nomes.items():
        for f_,g in _z[c[y]].items():
            if f_ in nm: Z.append([nm[f_],y,y,pol(make_valid(g.buffer(.02).intersection(ds[y]))),0,CID32])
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
SOLTA=set()   # nomes que ficam como zona mesmo quando já existem na divisão do ano
def cada(reg,dom,fac,**k):
    """fac: {facção: [(anos, nome)]} (nome pode variar com o ano)"""
    ys=sorted({k[1] for k in CID if isinstance(k,tuple) and k[0]==reg and k[1] in D}); nomes={}
    for y in ys:
        nm={}
        for f,l in fac.items():
            for t,n in ([(T,l)] if isinstance(l,str) else l):
                if y in anos(t): nm[f]=n
        if nm: nomes[y]=nm
    varias(reg,nomes,dom,**k); print(reg,round(_t.time()-_t0),flush=True)
W=lambda s:unary_union([NE[a] for a in s.split()])
bola=lambda x,y,r:Point(x,y).buffer(r)
# --- Europa
IOS=['Império Otomano']
cada('servia',lambda y:u(y,IOS,'SRB'),{'s':'Sérvia (Primeira Revolta Sérvia)'},P=.02)
cada('janina',lambda y:u(y,IOS,'GRC ALB MKD'),{'ali':'Paxalato de Janina (Ali Paxá)'},P=.03)
cada('vidin',lambda y:u(y,IOS,'BGR'),{'v':'Vidin (Osman Pazvantoğlu)'},P=.03)
cada('bulgaria',lambda y:u(y,IOS,'BGR ROU'),{'ru':'Dobruja e leste da Bulgária (ocupação russa)'},P=.03)
ESF='Espanha (José Bonaparte; ocupação francesa)'; NBAL=box(1.1,38.5,4.5,40.2)
cada('espanha',lambda y:u(y,[ESG],'ESP').intersection(box(-10,35.95,3.5,44)).difference(NBAL),{'f':ESF},P=.02,minkm2=200)
CAD=Point(-6.25,36.5).buffer(.1)   # Cádis e San Fernando nunca caíram; as linhas francesas ficavam em Chiclana e Puerto Real
for q in Z:
    if q[0]==ESF: q[3]=pol(q[3].difference(CAD))
cada('portugal',lambda y:u(y,['Reino de Portugal'],'PRT').intersection(box(-9.7,36.8,-6,42.3)),{'f':'Portugal (ocupação francesa)'},P=.02,minkm2=200)
cada('prussia',lambda y:u(y,['Reino da Prússia'],'POL RUS LTU'),{'f':PRUF},P=.03,minkm2=400)
cada('veneto',lambda y:u(y,[KIT],'ITA').intersection(box(9,44.3,14,47.2)),{'a':'Vêneto e Trentino (ocupação austríaca)'},P=.02)
poe('Sudoeste da França (ocupação aliada)','1813',NE['FRA'].intersection(faixa((-1.85,43.3),(-1.72,43.42),(-1.6,43.46),(-1.47,43.44),(-1.32,43.37),(-1.25,43.29),(-1.4,43.2),(-1.6,43.2))),WP+'Battle of the Nive',0)
# --- Oriente Médio
cada('egito',lambda y:u(y,['Egito (ocupação francesa)',EGI],'EGY'),{'f':'Alto Egito (Murad Bey, sob a França)','m':'Alto Egito (mamelucos)'},P=.05,minkm2=800)
# --- Ásia
DUR='Império Durrani'
SIKG='Império Sikh'; COLI='Estados rajaputes das colinas do Punjab'; NPL=lambda *k:[('1800-1813','Nepal'),('1814','Nepal (Guerra Anglo-Nepalesa)')]
cada('india',lambda y:pol(u(y,[COI,MAR,AWA,SIKG],'IND PAK').intersection(box(68,14.2,87.6,36.9))),dict(b=COI,m=MAR,a=AWA,n=NPL(),g='Reino de Garhwal',h=COLI,mw='Estados sikhs de Malwa',t='Hansi (George Thomas)',k='Reino de Kutch',
  s=SIKG,mi='Confederação Sikh (misls)',ka='Nababado de Kasur',ct='Chefias do oeste do Punjab (siais, tiwanas e outros)',mu='Nababado de Multan (Sadozai)',d=DUR,l='Reino de Ladakh (dinastia Namgyal)',ba='Baltistão (maqpons de Skardu)'),P=.03,minkm2=500)
cada('ceilao',NE['LKA'],{'k':'Reino de Kandy'},P=.02)
cada('vietna',lambda y:u(y,['Vietnã (dinastia Tây Sơn)'],'VNM'),{'n':'Cochinchina (senhores Nguyễn)'},P=.03)
cada('minang',lambda y:unary_union([g for n,g,_ in D[y]['IDN'] if n and n.startswith('Índias Orientais Holandesas')]).intersection(adm('IDN','Sumatera Barat')),{'p':'Minang (padris)','g':'Reino de Pagaruyung (Minangkabau)'},P=.02)
# --- América do Norte
cada('nacoes',lambda y:u(y,[EUA,EUG],'USA').intersection(box(-92.6,24,-78,47.6)).difference(adm('USA','Arkansas','Missouri','Louisiana','Iowa').buffer(.02)),{'ck':'Nação Cherokee','cr':'Nação Creek (muscogees)','ct':'Nação Choctaw','cs':'Nação Chickasaw','pw':'Potawatomis','mi':'Miamis e delawares','oj':'Ojíbuas e odawas',
  'oh':'Wyandots, shawnees e odawas','kk':'Kickapoos','kp':'Kaskaskias e piankashaws','sf':'Sauks e meskwakis'},P=.03,minkm2=800)
poe('Fort Ross (Companhia Russo-Americana)','1812-1814',NE['USA'].intersection(faixa((-123.45,38.55),(-123.22,38.68),(-122.98,38.4),(-122.95,38.25),(-123.2,38.2))),WP+'Fort Ross, California',0)
UB='(ocupação britânica)'
poe('Território de Michigan '+UB,'1812',NE['USA'].intersection(faixa((-83.6,41.85),(-83.5,42.35),(-83.0,42.65),(-82.7,42.65),(-82.95,42.3),(-83.1,42.0))),WP+'Siege of Detroit',0)
poe('Mackinac '+UB,'1812-1814',NE['USA'].intersection(bola(-84.62,45.86,.16)),WP+'Siege of Fort Mackinac; Battle of Mackinac Island',0)
poe('Fort Niagara '+UB,'1813-1814',NE['USA'].intersection(bola(-79.06,43.26,.1)),WP+'Capture of Fort Niagara',0)
poe('Prairie du Chien '+UB,'1814',NE['USA'].intersection(bola(-91.14,43.05,.18)),WP+'Siege of Prairie du Chien',0)
poe('Leste do Maine '+UB,'1814',NE['USA'].intersection(faixa((-68.9,43.9),(-68.78,44.8),(-68.3,44.85),(-67.6,45.0),(-67.3,45.2),(-66.8,45.0),(-66.8,44.5),(-68,43.8))),WP+'Battle of Hampden; Eastport, Maine',0)
poe('Oeste do Alto Canadá (ocupação americana)','1813-1814',NE['CAN'].intersection(faixa((-83.25,41.9),(-83.15,42.3),(-82.75,42.45),(-82.45,42.35),(-82.4,41.9))),WP+'Battle of the Thames; Fort Malden',0)
cada('mexico',lambda y:u(y,[VNE],'MEX'),{'i':'México (insurgentes)'},P=.03)
cada('texas',lambda y:u(y,[VNE],'USA').intersection(box(-101,25.5,-93.4,32.6)),{'t':'Texas (expedição Gutiérrez–Magee)'},P=.03)
# --- América do Sul
VENR='Capitania-Geral da Venezuela (Espanha)'
cada('venez',lambda y:u(y,['Junta Suprema de Caracas','Primeira República da Venezuela','Segunda República da Venezuela',VENR],'VEN'),{'p':[('1814','Venezuela (Guerra de Independência)')],'r':[('1810-1811 1813',VENR)]},P=.03,minkm2=60)
VRGE='Vice-Reino de Nova Granada (Espanha)'
cada('granada',lambda y:u(y,['Nova Granada (juntas autônomas)','Províncias Unidas de Nova Granada'],'COL PAN'),{'r':VRGE,'c':'Estado Livre de Cundinamarca'},P=.03)
cada('quito',lambda y:u(y,[VRGE],'ECU'),{'q':'Estado de Quito'},P=.03)
cada('altoperu',lambda y:u(y,['Alto Peru (realistas)'],'BOL'),{'a':'Republiquetas do Alto Peru (patriotas)'},P=.03)
cada('cusco',lambda y:u(y,['Vice-Reino do Peru (Espanha)'],'PER'),{'c':'Cusco (rebelião de 1814)'},P=.03)
cada('chile',lambda y:u(y,['Chile (Pátria Velha)'],'CHL'),{'r':'Capitania-Geral do Chile (Espanha)'},P=.03)
MVD=NE['URY'].intersection(bola(-56.17,-34.85,.13)); COLO=NE['URY'].intersection(bola(-57.8,-34.44,.1)); MALD=NE['URY'].intersection(bola(-54.95,-34.88,.14))
LFA=pol(unary_union([g for a in('ARG','URY') for n,g,_ in D35[1815][a] if n=='Liga Federal (Artigas)']).buffer(.001)).intersection(unary_union([NE['URY'],adm('ARG','Entre Ríos','Corrientes','Misiones')])).difference(unary_union([MVD,COLO,MALD]))
poe('Liga Federal (Artigas)','1814',LFA,WP+'Federal League; José Gervasio Artigas',0)
poe('Maldonado (ocupação britânica)','1806',MALD,WP+'British invasions of the River Plate',0)
cada('wall',adm('CHL','Bío-Bío','La Araucanía','Los Ríos').buffer(.005).intersection(NE['CHL']),{'w':'Wallmapu (mapuches independentes)'},P=.02)
cada('puel',NE['ARG'].intersection(box(-74,-52.7,-55,-32)),{'p':'Puelmapu (mapuches, ranqueles e tehuelches)'},P=.05,minkm2=3000)
# --- Magrebe
_z.clear()
cada('saara',lambda y:u(y,['Tuaregues'],'DZA').union(u(y,['Tuat, Gourara e Tidikelt (oásis independentes)','Tribos saarauis'],'DZA').intersection(box(-3.2,29.2,9,38))),{'reg':'Regência de Argel','con':'Beilhique de Constantina (Ahmed Bey)','fr':'Argélia (França)','b':'Tribos do Sul-Oranês (independentes)','abk':'Emirado de Abd el-Kader','kab':'Cabília (independente)','tri':'Tribos do interior argelino (independentes)'},P=.04,minkm2=300)
cada('fezzan',NE['LBY'],{'f':'Fezzan (Awlad Muhammad)'},P=.06,minkm2=3000)
# --- África Ocidental: um só conjunto de pontos para todos os países
dao=W('SEN MLI GIN CIV BEN BFA NER GHA NGA SLE GNB TGO').buffer(.004)
OESTE_=dict(fr='Senegal (França)',bri='Senegal (britânico)',hau='Estados hauçás',nup='Reino Nupe',fan='Confederação Fante',oyo='Império de Oió',cay='Reino de Cayor',wal='Reino de Waalo',jol='Reino Jolof',bao='Reinos sereres e uolofes (Baol, Sine e Salum)',fut='Imamato do Futa Toro',fuj='Imamato do Futa Jallon',kab='Reino de Kaabu',tuk='Império Tuculor',kaa='Reino de Kaarta (bambaras)',seg='Império de Ségou (bambaras)',mas='Império de Massina (Hamdallahi)',ken='Reino de Kénédougou',kon='Império de Kong',mos='Reinos mossis',axa='Império Axanti',
  gc='Costa do Ouro (fortes britânicos, dinamarqueses e holandeses)',dao='Reino do Daomé',pn='Reino de Porto-Novo',bog='Estados de Borgu',sok='Califado de Sokoto',bor='Império de Kanem-Bornu',
  dam='Sultanato de Damagaram (Zinder)',gob='Maradi, Gobir e Tessaoua (estados hauçás)',tua='Tuaregues',tub='Toubou (Tibesti, Borku e Ennedi)',mou='Tribos mouras e árabes (Hodh e Azawad)',yor='Reinos iorubás',lgk='Reino de Lagos',ben='Reino do Benim',**{'del':'Cidades-Estado do delta do Níger (Bonny, Brass, Calabar e outras)'},
  po='Guiné Portuguesa',bol='Bolama (britânica, reivindicada por Portugal)',sl=[('1800-1807','Serra Leoa (assentamento de Freetown)'),('1808-1814','Serra Leoa')])
cada('ao',dao,OESTE_,P=.04,minkm2=250)
# --- África Central
dac=unary_union([W('TCD CMR CAF GAB COG COD'),NE['AGO'].difference(box(19,-18.5,24.5,-11)),NE['SDS'].intersection(faixa((23.5,6.6),(27.2,7.2),(28.7,5.7),(29.0,4.2),(26,4)))]).buffer(.004)
cada('ac',dac,dict(sok='Califado de Sokoto',bor='Império de Kanem-Bornu',wad='Sultanato de Wadai',bag=[('1800-1805','Sultanato de Bagirmi'),('1806-1814','Sultanato de Bagirmi (tributário do Wadai)')],kan='Kanem (tributário do Wadai)',tub='Toubou (Tibesti, Borku e Ennedi)',
  zan='Reinos azandes',dku='Sultanato de Dar al-Kuti (tributário do Wadai)',lgo='Reinos de Loango, Cacongo e Ngoyo',tio='Reino Tio (Anziku)',kgo='Reino do Congo',po='Angola (Portugal)',ovi='Reinos ovimbundos',lun='Império Lunda',ova='Reinos ovambos',
  kub='Reino Kuba',lub='Império Luba',kaz='Reino de Kazembe'),P=.05,minkm2=1500)
# --- Zambeze, Moçambique
daz=W('ZMB ZWE MOZ MWI').union(NE['AGO'].intersection(box(19,-18.5,24.5,-11))).buffer(.004)
cada('az',daz,dict(loz='Reino Lozi (Barotselândia)',kol='Reino dos makololos (Barotselândia)',bem='Reino Bemba',roz='Império Rozvi',gaz='Império de Gaza',ndb='Reino Ndebele',po='Moçambique (Portugal)',kaz='Reino de Kazembe'),P=.05,minkm2=1500)
# --- África Oriental
RU,BU=f35('Reino de Ruanda'),f35('Reino do Burundi')
dae=W('TZA KEN UGA').difference(ZANZ.buffer(.01)).buffer(.004)
SOLTA|={MSC}
cada('ae',dae,dict(zan=MSC,maz='Mombaça (mazruis)',bug='Reino de Buganda',bun='Reino de Bunyoro',tor='Reino de Toro',ank='Reino de Ankole'),P=.04,minkm2=500)
poe('Reino de Ruanda',T,RU,'OpenHistoricalMap; '+WP+'Kingdom of Rwanda',0); poe('Reino do Burundi',T,BU,'OpenHistoricalMap; '+WP+'Kingdom of Burundi',0)
# --- África Austral
cada('sul',W('NAM BWA').buffer(.004),dict(her='Hereros',nam='Namas e orlams',ova='Reinos ovambos',tsw='Reinos tswanas'),P=.05,minkm2=1500)
poe('Reino Venda',T,f35('Reino Venda'),WP+'Venda people; Makhado',0); poe('Reino Pedi',T,f35('Reino Pedi'),WP+'Pedi people; Sekwati',0)
0 and cada('sul_af',lambda y:u(y,[SOT,TVN,TON],'ZAF'),dict(nd='Reino Ndebele (Mzilikazi)',gr='Philippolis (griquas)',ba='Reino Basoto',so=[('1836-1839',SOT)]),P=.03,minkm2=300)
# --- Chifre da África
cada('ch',W('ETH ERI DJI SOL SOM').buffer(.004),dict(oro='Oromos',sid='Reinos sidamas, welayta e povos do Omo',kaf='Reino de Kaffa',har='Emirado de Harar',xoa='Reino de Xoa',ot=IO,cla='Clãs somalis',afa='Afares (Aussa e outros sultanatos)',maj='Sultanato dos Majeerteen',bej='Bejas (hadendoas, beni-amer e outros)',x=PN),P=.04,minkm2=150)
# --- Sudão
cada('sud',W('SDN SDS').buffer(.004),dict(eg='Baixa Núbia (kashifs, Egito)',dar='Sultanato de Darfur',ot=IO,nil=PN,fun='Sultanato Funje',mam='Dongola (mamelucos)',sha='Shaigiya',nub='Montes Nuba (Taqali e outros)',bej='Bejas (hadendoas, beni-amer e outros)'),P=.05,minkm2=800)
