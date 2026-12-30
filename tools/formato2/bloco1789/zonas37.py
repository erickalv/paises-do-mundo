# Zonas de guerra, de ocupação e reinos sem fronteira traçada, 1789-1799 (linha solta). Pontos em pontos37.txt
Z=[]; CID32='pontos37.txt (cidades; Wikipedia e Cliopatria)'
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
cada('servia',lambda y:u(y,IOS,'SRB'),{'a':'Sérvia (ocupação austríaca)'},P=.02)
cada('janina',lambda y:u(y,IOS,'GRC ALB MKD'),{'ali':'Paxalato de Janina (Ali Paxá)'},P=.03)
cada('vidin',lambda y:u(y,IOS,'BGR'),{'v':'Vidin (Osman Pazvantoğlu)'},P=.03)
FRAC_=lambda y:u(y,[FRN(y)],'FRA')
cada('vendeia',lambda y:FRAC_(y).intersection(box(-2.6,46.3,.2,47.5)),{'v':'Vendeia (insurreição monarquista)'},P=.02,minkm2=60)
# Mogúncia resistiu ao cerco de 1794-95 e ficou com os austríacos: fica fora da zona francesa em 1794
cada('reno',lambda y:NE['DEU'].intersection(MARG).difference(FKD).difference(bola(8.25,49.99,.07) if y==1794 else Point()),{'f':REN},P=.02,minkm2=100)
poe(REN,'1795-1796',NE['DEU'].intersection(bola(6.79,51.22,.09)),WP+'Rhine campaign of 1795',0)   # cabeça de ponte de Düsseldorf
cada('holanda',lambda y:u(y,[RPU],'NLD'),{'f':'Sul da Holanda (ocupação francesa)'},P=.02,minkm2=60)
cada('pirineus',lambda y:NE['ESP'].intersection(box(-3,41.8,3.5,43.6)),{'f':'Norte da Espanha (ocupação francesa)'},P=.015,minkm2=60)
cada('rossilhao',lambda y:NE['FRA'].intersection(box(1.7,42.3,3.3,42.95)),{'e':'Rossilhão (ocupação espanhola)'},P=.012,minkm2=40)
poe('Valenciennes (ocupação austríaca)','1793',NE['FRA'].intersection(faixa((3.35,50.4),(3.5,50.33),(3.55,50.22),(3.72,50.22),(3.75,50.35),(3.65,50.5),(3.45,50.5))),WP+'Siege of Valenciennes (1793)',0)
poe('Confederação de Souli',T,u(1799,IOS,'GRC').intersection(bola(20.62,39.36,.14)),WP+'Souli; Souliotes',0)
# --- Oriente Médio e Irã
cada('egito',lambda y:u(y,['Egito (ocupação francesa)',EGM],'EGY'),{'m':'Alto Egito (mamelucos)'},P=.05,minkm2=800)
cada('persia',lambda y:u(y,['Pérsia'],'IRN'),{'z':'Império Zande (Lotf Ali Khan)','a':KAZE},P=.05,minkm2=1500)
DIR='Emirado de Diriyah (Primeiro Estado Saudita)'
cada('hasa',lambda y:u(y,[DIR,'Tribos árabes'],'SAU').intersection(faixa((43,29.2),(52,29.2),(52,24.4),(50.4,24.0),(49.2,24.3),(48.4,25.2),(43,25.2))),{'k':BKH},P=.05,minkm2=1500)
# --- Índia e Nepal
DUR='Império Durrani'; MAR='Confederação Maratha'; AWA='Awadh (nababos)'
SIKG='Império Sikh'; COLI='Estados rajaputes das colinas do Punjab'; CARN='Nababado do Carnático (Arcot)'
cada('india',lambda y:pol(u(y,[COI,MAR,AWA,SIKG,CARN],'IND PAK').intersection(box(68,7.9,87.6,36.9))),dict(b=COI,m=MAR,a=AWA,n='Nepal',g='Reino de Garhwal',h=COLI,mw='Estados sikhs de Malwa',t='Hansi (George Thomas)',k='Reino de Kutch',
  s=SIKG,mi='Confederação Sikh (misls)',ka='Nababado de Kasur',ct='Chefias do oeste do Punjab (siais, tiwanas e outros)',mu='Nababado de Multan (Sadozai)',d=DUR,l='Reino de Ladakh (dinastia Namgyal)',ba='Baltistão (maqpons de Skardu)',
  hy='Estado de Hyderabad (Nizam)',my='Reino de Mysore',co='Reino de Cochim',tr='Reino de Travancore',cg='Reino de Coorg',th='Reino de Thanjavur',c=CARN,ku='Reino de Kumaon',sa='Reino de Sambalpur',bu='Reinos bundelas (Bundelkhand)'),P=.03,minkm2=400)
FI_=unary_union([f['g'] for f in pickle.load(open('../b36/bloco.pkl','rb'))[0] if f['e']=='b-india-francesa' and f['y0']==1816]).buffer(.01); FP=FI_.union(Point(79.79,11.93).buffer(.09)).intersection(NE['IND'])
poe('Índia Francesa','1789-1792',FP,WP+'French India; Siege of Pondicherry (1793)',0); poe(COI,'1793-1799',Point(79.79,11.93).buffer(.12).intersection(NE['IND']),WP+'Siege of Pondicherry (1793)',0)
cada('doti',NE['NPL'].intersection(box(79.9,27.5,83.2,31)),{'dt':'Reino de Doti'},P=.02)
cada('ceilao',NE['LKA'],{'k':'Reino de Kandy','h':'Ceilão Holandês'},P=.02)
cada('vietna',lambda y:u(y,['Vietnã (dinastia Tây Sơn)'],'VNM'),{'n':'Cochinchina (senhores Nguyễn)'},P=.03)
cada('minang',lambda y:unary_union([g for n,g,_ in D[y]['IDN'] if n and n.startswith('Índias Orientais Holandesas')]).intersection(adm('IDN','Sumatera Barat')),{'g':'Reino de Pagaruyung (Minangkabau)'},P=.02)
# --- América do Norte
cada('nacoes',lambda y:u(y,[EUA],'USA').intersection(box(-92.6,24,-78,47.6)).difference(adm('USA','Arkansas','Missouri','Louisiana','Iowa','New York').buffer(.02)),{'ck':'Nação Cherokee','cr':'Nação Creek (muscogees)','ct':'Nação Choctaw','cs':'Nação Chickasaw','pw':'Potawatomis','mi':'Miamis e delawares','oj':'Ojíbuas e odawas',
  'oh':'Wyandots, shawnees e odawas','kk':'Kickapoos','kp':'Kaskaskias e piankashaws','sf':'Sauks e meskwakis'},P=.03,minkm2=800)
# --- Caribe
cada('saintdomingue',NE['HTI'],{'b':'Saint-Domingue (ocupação britânica)','e':'Saint-Domingue (ocupação espanhola)','t':'Saint-Domingue (governo de Toussaint Louverture)','g':'Sul de Saint-Domingue (governo de Rigaud)'},P=.012,minkm2=40)
# --- América do Sul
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
  po='Guiné Portuguesa',bol='Bolama (britânica, reivindicada por Portugal)',sl='Serra Leoa (assentamento de Freetown)')
cada('ao',dao,OESTE_,P=.04,minkm2=250)
# --- África Central
dac=unary_union([W('TCD CMR CAF GAB COG COD'),NE['AGO'].difference(box(19,-18.5,24.5,-11)),NE['SDS'].intersection(faixa((23.5,6.6),(27.2,7.2),(28.7,5.7),(29.0,4.2),(26,4)))]).buffer(.004)
cada('ac',dac,dict(sok='Califado de Sokoto',bor='Império de Kanem-Bornu',wad='Sultanato de Wadai',bag='Sultanato de Bagirmi',kan='Kanem (tributário do Wadai)',tub='Toubou (Tibesti, Borku e Ennedi)',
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
