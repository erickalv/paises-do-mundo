# Correções dos nomes por peça, 900-924. A divisão parte da de 925 já corrigida (bloco 925-949) e muda só o que era diferente.
# Datas em 31/dez; artigos citados em docs/decisoes/2026-12-24-bloco-900-924.md.
AH,IO,IR,QI,PRU='Monarquia de Habsburgo','Império Otomano','Império Russo','Império Qing','Brandemburgo-Prússia'
T='900-924'; COI='Índia (Companhia Inglesa das Índias Orientais)'; NADA=None   # NADA: fica o mapa do app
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
def quem(n,ano=925): return ' '.join(a for a in divide(ano) if a!='Z' and any(x==n for x,_,_ in divide(ano)[a]))   # países em que o nome aparece
def pt(f,txt):
    '''"lon lat;lon lat" -> pontos da facção f'''
    return [(*map(float,q.split()),f) for q in txt.split(';')]
bola=lambda x,y,r:Point(x,y).buffer(r); REI='Sacro Império Romano'
def km(n,g): print(n,'km²',round(km2(g))); return g
d62(T,' '.join(a for a in divide(925) if a!='Z'))
RFE='Reino da França'; ESPA='Espanha'; RDN='República das Duas Nações'; DSA='Ducado de Saboia'; VEN='República de Veneza'; CZA='Czarado da Rússia'; NLS='República das Sete Províncias Unidas'; PIN='Povos indígenas do interior da América do Norte'; SUE='Suécia'; DNO='Dinamarca-Noruega'
MOG='Império Mogol'; RAJ0='Reinos rajputes (vassalos do Império Mogol)'; RAJ='Reinos rajputes (tributários dos maratas)'; BG0='Nababado de Bengala'; PER='Pérsia'; PBE='Países Baixos Espanhóis'; SAX='Eleitorado da Saxônia'; PBH='Países Baixos dos Habsburgo'; SOVI='Antiga Confederação Suíça'; SOF='Saboia (ocupação francesa)'; EPA='Estados Papais'
GDL,POL_='Grão-Ducado da Lituânia','Reino da Polônia'; RJP='Reinos rajputes (Mewar, Marwar, Amber e outros)'; MOI='Império Suri'
def ren(t,de,novo,paises=None):
    """troca o nome em todos os países onde ele aparece em 925"""
    p=' '.join(paises) if isinstance(paises,list) else paises or quem(de)
    if not p: print('SEM EFEITO',t,de,'(não existe em 925)'); return
    corta(t,p,None,novo,[de])
GPM='Grão-Principado de Moscou'
def tem(ini,ano=925): return sorted({n for a in divide(ano) if a!='Z' for n,_,_ in divide(ano)[a] if n and n.startswith(ini)})   # nomes de 925 que começam assim
def novo(nome,ano,*p):
    """a forma do OHM já repartida ou, se o país não a tem, a forma inteira"""
    try: return ohm(nome,ano,*p).buffer(.01)
    except AssertionError: return unary_union([r['g'] for r in OH.values() if r['n']==nome and r['y0']<=ano<=r['y1']]).buffer(.01)
def em(cc,*q): return NE[cc].intersection(unary_union([bola(*p) for p in q]))
def um(ini,*alt):
    """o primeiro nome de 925 que começa assim"""
    for q in (ini,)+alt:
        l=tem(q)
        if l: return l[0]
    print('NOME NÃO ACHADO',ini); return ini
HOO='Horda de Ouro'; BIZ='Império Bizantino'; NIC='Império de Niceia'; T_=lambda *p: sorted({n for q in p for n in tem(q)})   # todos os nomes de 925 que começam assim
def rt(t,p,novo_):
    """troca o nome de tudo o que em 925 começa por p"""
    for n in T_(*([p] if isinstance(p,str) else p)): ren(t,n,novo_)
def seq(p,*l):
    """uma lista de (anos, nome) para tudo o que em 925 começa por p"""
    for t,n in l: rt(t,p,n)
IMG='Império Mongol'; CHA='Canato de Chagatai'; MAM='Sultanato Mameluco'; CUM='Cumânia (confederação cumana)'; ALM='Califado Almóada'
SIB='Povos da Sibéria (evenques, iacutos, samoiedos e outros)'; TRB='Tribos da Mongólia (mongóis, queraítas, naimanes, merquites e tártaros)'; QKH='Kara Khitai (Liao Ocidental)'; KUH='Kara Khitai (Kuchlug)'
CX=lambda t,p,g,nv,*de: corta(t,p,g,nv,list(de) or None)
SNG=um('Dinastia Song'); XIA=um('Xia Ocidental'); ch=lambda *n: adm('CHN',*n)
XIA=um('Xia Ocidental'); TSK=um('Tsongkha'); LIA=um('Dinastia Liao')
# --- China: o domínio de Zhu Wen no fim dos Tang, o Liang Posterior de junho de 907 a novembro de 923 e o Tang Posterior; os outros governadores e Estados vêm das zonas
TPO=um('Tang Posterior'); ren('900-906',TPO,'Dinastia Tang (domínio de Zhu Wen)'); ren('907-922',TPO,'Liang Posterior (Cinco Dinastias)')
ren('900-906',LIA,'Quitanos'); ren('907-915',LIA,'Quitanos (Abaoji)')
corta('900-918','CHN PRK RUS',cl('Balhae',905),'Balhae',None)   # o Liaodong só passa aos quitanos c. 919
# --- Coreia: Silla e Baekje Posterior em 900; o Estado de Gung Ye de 901 até Wang Geon o derrubar (junho de 918)
GOR=um('Reino de Goryeo','Goryeo')
for t_,n_ in (('900','Silla'),('901-903','Goguryeo Posterior (Gung Ye)'),('904-910','Majin (Gung Ye)'),('911-917','Taebong (Gung Ye)')): ren(t_,GOR,n_)
# --- Yunnan: Nanzhao até Zheng Maisi matar a família real (902); Vietnã dos governadores Tang até Khúc Thừa Dụ (c. 905)
for n in T_('Dachanghe'): ren('900-901',n,'Nanzhao (Yunnan)')
ren('900-904',um('Vietnã (Tĩnh'),'Vietnã (Tĩnh Hải quân, dinastia Tang)')
# --- França e Borgonha: a Bretanha de Alano I até 907, de Gourmaëlon até c. 914 e dos vikings desde 919; a Alta Borgonha de Rodolfo I até 912
for n in T_('Bretanha (ocupação'): ren('900-906',n,'Bretanha (Alano I)'); ren('907-913',n,'Bretanha (Gourmaëlon)'); ren('914-918',n,'Bretanha (condes locais)')
rt('900-911','Alta Borgonha','Alta Borgonha (Rodolfo I)')
for n in T_('Franco-Condado'): ren('900-911',n,'Alta Borgonha (Rodolfo I)'); ren('912-922',n,'Alta Borgonha (Rodolfo II)')
# --- Germânia: Luís, o Menino, até setembro de 911 e Conrado I até dezembro de 918 (reis dos francos do leste); Henrique I depois; a Lotaríngia do rei da Frância Ocidental de 911 a 923
GER='Reino da Germânia'; FOR='Frância Oriental'
RENO=[(6.0,51.87),(6.25,51.83),(6.45,51.7),(6.6,51.55),(6.72,51.4),(6.72,51.27),(6.88,51.1),(6.97,50.95),(7.08,50.75),(7.2,50.65),(7.32,50.52),(7.5,50.42),(7.6,50.35),(7.63,50.22),(7.75,50.1),(7.9,49.97),(7.65,49.8),(7.3,49.68),(7.2,49.45),(7.3,49.2),(7.45,49.0),(5.0,49.0),(5.0,51.87)]
LOTG=unary_union([NE['NLD'],NE['BEL'],NE['LUX'],NE['FRA'],NE['DEU'].intersection(Polygon(RENO))])
ren('900-918',GER,FOR)
for t_,n_ in (('911-922','Lotaríngia (Frância Ocidental)'),('923-924','Lotaríngia (disputada entre Raul e Henrique I)')): corta(t_,'NLD BEL LUX FRA DEU',LOTG,n_,[FOR,GER])
for n in T_('Ducado da Baviera'): ren('900-906',n,'Baviera (marquês Luitpoldo)')
# --- Hungria e Morávia: Árpád até c. 907; o leste da Áustria da Baviera até a batalha de Pressburg (julho de 907); a Grande Morávia até c. 906
HU_=um('Principado da Hungria (Zolt'); ARP='Principado da Hungria (Árpád)'
ren('900-906',HU_,ARP)
corta('900-906','AUT DEU SVN',None,'Baviera (marquês Luitpoldo)',[ARP]); corta('900-906','CZE',None,'Grande Morávia',[ARP]); corta('900-906','SVK',box(16.8,47.6,19.2,49.6),'Grande Morávia',[ARP])
# --- Itália: Luís III em Pavia de outubro de 900 a 902, Berengário I, Rodolfo II contra ele desde 922; a Toscana de Adalberto II; os príncipes lombardos; os sarracenos do Garigliano até 915; Taormina bizantina até agosto de 902
ITR=um('Reino da Itália'); VERO=adm('ITA','Verona','Vicenza','Padova','Treviso','Belluno','Trento','Udine','Pordenone','Gorizia')
ren('900-901',ITR,'Reino da Itália (Luís III)'); ren('902-921',ITR,'Reino da Itália (Berengário I)'); corta('922-923','ITA',VERO,'Reino da Itália (Berengário I)',[ITR])
rt('900-914','Marca da Toscana','Marca da Toscana (Adalberto II)')
rt('900-909','Cápua','Cápua e Benevento (Atenulfo I)'); rt('900','Principado de Salerno','Principado de Salerno (Guaimário I)')
corta('900-914','ITA',bola(13.72,41.27,.13),'Sarracenos do Garigliano',None)
corta('900-901','ITA',bola(15.25,37.87,.16),BIZ,None)
# --- Ibéria: Afonso III até 910; os três filhos: García em Leão, Ordonho na Galiza e Fruela nas Astúrias; Ordonho II de 914 a 924; Fruela II
LEO=um('Reino de Leão'); COR=um('Emirado de Córdoba'); e_=lambda *n:adm('ESP',*n)
ren('900-909',LEO,'Reino das Astúrias (Afonso III)'); ren('910-913',LEO,'Reino de Leão (García I)'); ren('914-923',LEO,'Reino de Leão (Ordonho II)'); ren('924',LEO,'Reino de Leão (Fruela II)')
corta('910-913','ESP PRT',unary_union([e_('La Coruña','Lugo','Orense','Pontevedra'),NE['PRT'].intersection(box(-9.6,39.8,-6.1,42.3))]),'Galiza (Ordonho II)',['Reino de Leão (García I)'])
corta('910-923','ESP',e_('Asturias'),'Astúrias (Fruela II)',['Reino de Leão (García I)','Reino de Leão (Ordonho II)'])
PAM=um('Reino de Pamplona'); ren('900-904',PAM,'Reino de Pamplona (Fortún Garcés)'); ren('905-924',PAM,'Reino de Pamplona (Sancho I)')
def varios(t,dom,nomes,**p):
    """várias facções por pontos ('lon lat;...'), 'x' = quem já estava"""
    G=zona(pol(dom),[(b,a,f) for f,s in p.items() for a,b in (map(float,q.split()) for q in s.split(';'))],P=.01,minkm2=20)
    for f,n in nomes.items():
        if f in G: corta(t,'ESP PRT',G[f].buffer(.002),n,None)
        else: print('ZONA VAZIA',t,n)
EBRO=NE['ESP'].intersection(box(-3.0,40.8,1.3,42.75))
XE='-1.64 42.82;-2.03 42.67;-1.21 42.5;-2.47 41.76;-2.85 42.57;-3.0 42.45;-2.67 42.85;-0.74 42.26;-0.05 42.42;.55 42.17;.9 42.0;1.1 41.6;1.25 41.12;.52 40.81;-2.43 41.16;-2.0 40.95;-.6 40.9;-.29 42.32;-1.28 42.58'
Q1='-1.6 42.06;-2.1 42.23;-1.96 42.3;-1.72 41.9;-1.53 41.83;-1.65 42.18'; NV=';-2.73 42.42;-2.53 42.31'; EJ=';-1.14 42.13'; ZG='-.88 41.65;-1.64 41.35;-1.41 41.11;-.75 41.47;-.03 41.23;-1.3 41.6'
HU='-.41 42.14;-.36 41.91'; LL='.62 41.61;.35 41.52;.81 41.79'; BM='.13 42.04;.19 41.91'
NB={'q':'Banu Qasi (vale do Ebro)','z':'Saragoça (tujíbidas)','h':'Huesca (Banu al-Tawil)'}
for t_,q_,z_,h_ in (('900-905',Q1+NV+EJ+';'+LL+';'+BM,ZG,HU),('906',Q1+NV+EJ+';'+LL+';.19 41.91',ZG,HU+';.13 42.04'),('907-913',Q1+NV,ZG+EJ,HU+';'+LL+';'+BM),('914-917',Q1+NV+';'+LL+';.19 41.91',ZG+EJ,HU+';.13 42.04'),('918-922',Q1+NV+';'+LL,ZG+EJ,HU+';'+BM),('923',Q1+';'+LL,ZG+EJ,HU+';'+BM)):
    varios(t_,EBRO,NB,q=q_,z=z_,h=h_,x=XE+('' if t_!='923' else ';-2.73 42.42;-2.53 42.31'))
varios('900-921',NE['ESP'].intersection(box(-1.2,42.3,.1,42.95)),{'a':'Condado de Aragão (Galindo Aznárez II)'},a='-.55 42.57;-.75 42.74;-.52 42.72;-.36 42.52',x='-.41 42.14;-1.21 42.5;.14 42.42;-.69 42.28;-1.28 42.58;-1.01 42.79;-.05 42.62;-1.0 42.4')
SULE=NE['ESP'].intersection(box(-7.0,36.0,-3.6,38.1)); XS='-4.42 36.72;-4.78 37.88;-5.08 37.54;-5.1 37.24;-4.15 37.17;-5.45 36.13;-6.29 36.53;-6.14 36.68;-5.45 37.12;-4.48 37.41;-3.6 37.18;-6.56 37.89;-6.83 37.36;-5.0 37.75;-4.05 36.75;-5.3 37.7'
for t_,s_ in (('900-912','-5.98 37.39;-5.64 37.47;-5.78 37.18;-6.22 37.38'),('913',None)):
    B_='-4.78 36.9;-4.56 37.02;-4.86 36.56;-5.17 36.74;-4.76 36.66'
    if s_: varios(t_,SULE,{'b':'Bobastro (Umar ibn Hafsun)','s':'Sevilha (Banu Hajjaj)'},b=B_,s=s_,x=XS)
    else: varios(t_,SULE,{'b':'Bobastro (Umar ibn Hafsun)'},b=B_,x=XS+';-5.98 37.39;-5.64 37.47')
for n in T_('Bobastro'): ren('914-916',n,'Bobastro (Umar ibn Hafsun)')
corta('900-901','ESP',e_('Baleares'),'Baleares (cristãs)',None)
# --- Ilhas Britânicas: Eduardo, o Velho, até julho de 924; a Mércia de Etelredo e Etelfleda até junho de 918; os dinamarqueses da Ânglia Oriental até 917 e dos Cinco Burgos até 918; York; Bamburgo; Dublin sem nórdicos de 902 a 917
IN_=um('Reino dos Anglo-Saxões'); YO_=um('Reino de York'); EDV='Reino dos Anglo-Saxões (Eduardo, o Velho)'
ren('900-923',IN_,EDV)
CINCO=adm('GBR','Lincolnshire','Nottinghamshire','Derbyshire','Leicestershire','Nottingham','Derby','Leicester','Rutland','Northamptonshire'); ANGO=adm('GBR','Norfolk','Suffolk','Cambridgeshire','Essex','Bedford','Central Bedfordshire','Luton','Peterborough','Southend-on-Sea')
corta('900-916','GBR',ANGO,'Ânglia Oriental (reino dinamarquês)',[EDV]); corta('900-916','GBR',CINCO,'Cinco Burgos (exércitos dinamarqueses)',[EDV])
corta('917','GBR',adm('GBR','Lincolnshire','Nottinghamshire','Nottingham','Leicestershire','Leicester','Rutland'),'Cinco Burgos (exércitos dinamarqueses)',[EDV])
MERC=box(-3.4,51.75,.6,53.75).difference(box(-.75,51.6,.6,52.0)); corta('900-910','GBR',MERC,'Mércia (Etelredo, sob Eduardo)',[EDV]); corta('911-917','GBR',MERC,'Mércia (Etelfleda, sob Eduardo)',[EDV])
ren('900-918',YO_,'Reino de York (reis escandinavos)'); ren('919-920',YO_,'Reino de York (Ragnall)')
BAMB=box(-2.75,54.62,-1.0,56.2)
corta('900-912','GBR',BAMB,'Bamburgo (Eadwulfo)',[EDV,IN_,'Bamburgo (Ealdred)']); corta('913-924','GBR',BAMB,'Bamburgo (Ealdred)',[EDV,IN_])
# --- Rus de Oleg até 912
for n in T_('Rus de Kiev'): ren('900-911',n,'Rus de Kiev (Oleg)')
# --- Egito e Síria: os tulúnidas até janeiro de 905 (a Síria até novembro de 903; Alepo já do califa desde 899); os fatímidas em Alexandria em 914, 919 e 920 e no Faium em 920
ABB='Califado Abássida'; TUL='Egito e Síria (Tulúnidas)'
corta('900-904','EGY',None,TUL,[ABB]); corta('900-902','SYR LBN ISR PSX PSE JOR',box(34,29,41,35.35),TUL,[ABB])
corta('914 919-920','EGY',bola(30.0,31.1,.75),'Califado Fatímida',[ABB]); corta('920','EGY',bola(30.75,29.35,.4),'Califado Fatímida',[ABB])
# --- Flandres (a parte da Bélgica e do norte da França não vem das zonas)
rt('900-917','Condado de Flandres','Condado de Flandres (Balduíno II)'); rt('918-924','Condado de Flandres','Condado de Flandres (Arnulfo I)')
exec(open('africa76.py').read())
for y in ANOS:
    for a in D[y]:
        for n,g,o in D[y][a]:
            if n and n[0] in '?*': print('SEM NOME',y,a,n)
