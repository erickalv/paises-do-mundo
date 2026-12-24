BGA='Império Búlgaro (João Alexandre)'; FRV='Borgonha, Artois e Franco-Condado (Filipe de Rouvres)'   # nomes de blocos seguintes, só para as listas
HUR='Reino da Hungria'; HOR='Reino da Hungria Oriental (vassalo otomano)'; HOZ='Hungria (João Zápolya)'; AQ='Confederação Aq Qoyunlu'; UZH='Coração (Canato Xaibânida)'; MAM='Sultanato Mameluco'; LOD='Sultanato de Délhi (dinastia Lodi)'; MLK='Sultanato de Malaca'   # nomes de blocos seguintes
# Zonas de guerra, de ocupação e reinos sem fronteira traçada, 1025-1049 (linha solta). Pontos em pontos71.txt
import shapely
Z=[]; CID32='pontos71.txt (cidades; Wikipedia e Cliopatria)'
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
        if d.is_empty: print(reg,y,'sem chão'); continue
        c[y]=(tuple(sorted(p)),round(d.area,3),tuple(round(v,2) for v in d.bounds),str(k)); ds[y]=d
        if c[y] not in _z and c[y] not in [q[0] for q in f]: f.append((c[y],(pol(d),p,k)))
    if len(f)>1:
        with get_context('fork').Pool(4) as P_: r=P_.map(_zona1,[q[1] for q in f],chunksize=1)
    else: r=[_zona1(q[1]) for q in f]
    _z.update({q[0]:g for q,g in zip(f,r)})
    for y,nm in nomes.items():
        if y not in ds: continue
        for f_,g in _z[c[y]].items():
            if f_ in nm: Z.append([nm[f_],y,y,pol(make_valid(g.buffer(.02).intersection(ds[y]))),0,CID32])
def poe(nome,t,g,fonte,c=2):
    ys=anos(t); assert not g.is_empty,nome; Z.append([nome,ys[0],ys[-1],pol(g),c,fonte])
WP='Wikipedia: '

def f35(n): return f37(n)
_b=lambda *c:[(a,b,f) for a,b,f in c]
def u(y,nomes,paises): return uni(y,{m for n in nomes for m in ([n] if n is None or isinstance(n,str) else [q for _,q in n])},paises)   # um nome pode ser uma lista (anos, nome)
POLX=sorted({n for y in D for a in D[y] if a!='Z' for n,_,_ in D[y][a] if n and n.startswith(('Reino da Polônia','Polônia'))})   # todos os nomes da Polônia neste bloco, com ou sem o governante
def zpts(nome,t,dom,p,fac,fonte,**k):
    """zona por pontos escritos aqui: p(y) -> pontos"""
    for y in anos(t):
        d=dom(y) if callable(dom) else dom; G=zona(pol(d),p(y),**k)
        if fac in G: Z.append([nome,y,y,pol(make_valid(G[fac].buffer(.02).intersection(d))),0,fonte])
EURB=box(-6,41,9.8,51.6)
SAA='Sultanato Saadiano (Marrocos)'; CBU='Canato de Bukhara'; SOLTA=set()   # nomes que ficam como zona mesmo quando já existem na divisão do ano
def cada(reg,dom,fac,**k):
    """fac: {facção: [(anos, nome)]} (nome pode variar com o ano)"""
    falta={f for k in CID if isinstance(k,tuple) and k[0]==reg and k[1] in D for _,_,f,_ in CID[k]}-set(fac); falta and print(reg,'sem nome:',falta)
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
HET='Hetmanato Cossaco'
BFO='Ducado da Borgonha (Eudes IV)'; BGS=[('1025-1031','Ducado da Borgonha (Henrique Capeto)'),('1032-1049','Ducado da Borgonha (Roberto I)')]; BEU='Borgonha, Artois e Franco-Condado (Eudes IV)'; FLA='Condado de Flandres (Luís de Male)'; ATF='Artois e Franco-Condado (Margarida I)'
GUI='Guiena (Inglaterra)'; ATM='Artois (Roberto II)'; AJO='Artois e Franco-Condado (Joana II)'
cada('cem',lambda y:u(y,[RFE,BFO,BEU,FLA,ATF,ATM,AJO,FRV,GUI,'Guiena (ocupação francesa)'],'FRA').intersection(box(-3,43.0,6,51)).difference(adm('FRA','Nord','Doubs','Jura','Haute-Saône').buffer(.002)),{'nv':'Normandia (Carlos II de Navarra)','v':RFE,'at':ATF,'fr':FRV,'bg':BGS,'be':BEU,'am':ATM,'pt':'Ponthieu (Inglaterra)','fl':[('1025-1034','Condado de Flandres (Balduíno IV)'),('1035-1049','Condado de Flandres (Balduíno V)')],'nb_':[('1025','Ducado da Normandia (Ricardo II)'),('1026','Ducado da Normandia (Ricardo III)'),('1027-1034','Ducado da Normandia (Roberto I)'),('1035-1049','Ducado da Normandia (Guilherme, o Conquistador)')],'rb_':'Normandia (Roberto Curthose)','me_':[('1025-1034','Condado do Maine (Herberto I)'),('1035-1049','Condado do Maine (Hugo IV)')],'aq_':[('1025-1029','Ducado da Aquitânia (Guilherme V)'),('1030-1037','Ducado da Aquitânia (Guilherme VI)'),('1038','Ducado da Aquitânia (Odo)'),('1039-1049','Ducado da Aquitânia (Guilherme VII)')],'ga_':[('1025-1031','Ducado da Gasconha (Sancho VI Guilherme)'),('1032-1038','Ducado da Gasconha (Odo)'),('1039-1049','Ducado da Gasconha (Bernardo Tumapaler)')],'aj_':[('1025-1039','Condado de Anjou (Fulco III Nerra)'),('1040-1049','Condado de Anjou (Godofredo Martel)')],'e':[('1025-1039','Condado de Anjou (Fulco III Nerra)'),('1040-1049','Condado de Anjou (Godofredo Martel)')]},P=.02,minkm2=60)
cada('gales',lambda y:NE['GBR'].intersection(box(-5.4,51.35,-2.65,53.45)),{'go_':[('1025-1038','Gwynedd e Powys (Iago ab Idwal)'),('1039-1049','Gwynedd e Powys (Gruffydd ap Llywelyn)')],'mg_':'Morgannwg e Gwent (reis galeses)','br_':'Brycheiniog','pm_':'Powys (filhos de Bleddyn ap Cynfyn)','dh_':[('1025-1032','Deheubarth e Powys (Rhydderch ab Iestyn)'),('1033-1043','Deheubarth (Hywel ab Edwin)'),('1044-1046','Deheubarth (Gruffydd ap Llywelyn)'),('1047-1049','Deheubarth (Gruffydd ap Rhydderch)')]},P=.02,minkm2=100)
RUSN=GPM; LRD=[GDL,RDN,CZA,GPM,'Pechenegues e torques (estepe)']; CUM='Cumânia (confederação cumana)'; PEC='Pechenegues e torques (estepe)'; CUL=PEC; POLR=(tem('Reino da Polônia')+tem('Polônia'))[0]; HUR_=(tem('Reino da Hungria') or ['Reino da Hungria'])[0]
PLN=(tem('Reino da Polônia')+tem('Polônia'))[0]; MZD=tem('Ducado da Mas')[0]
GVN='Galícia e Volínia (Romano, o Grande)'; LTI='Lituânia (duques independentes)'; GDL_=LTI; LRD.append(LTI)
BO3=[('1025-1030','Reino da Polônia (Miecislau II)'),('1031','Polônia (Bezprym)'),('1032','Polônia (dividida entre Miecislau II, Otão e Dietrich)'),('1033','Polônia (Miecislau II)'),('1034-1038','Polônia (crise dinástica e revolta pagã)'),('1039-1049','Polônia (Casimiro I, o Restaurador)')]; LD2='Polônia (Ladislau II, o Exilado)'; BO4=[('1025-1030','Reino da Polônia (Miecislau II)'),('1031','Polônia (Bezprym)'),('1032','Polônia (dividida entre Miecislau II, Otão e Dietrich)'),('1033','Polônia (Miecislau II)'),('1034-1038','Polônia (crise dinástica e revolta pagã)'),('1039-1049','Polônia (Casimiro I, o Restaurador)')]; KRN=BO3; MZN=BO3
GPN=[('1025-1030','Reino da Polônia (Miecislau II)'),('1031','Polônia (Bezprym)'),('1032','Polônia (dividida entre Miecislau II, Otão e Dietrich)'),('1033','Polônia (Miecislau II)'),('1034-1038','Polônia (crise dinástica e revolta pagã)'),('1039-1049','Polônia (Casimiro I, o Restaurador)')]; SDN='Sandomierz (Henrique)'; DKN='Galícia (Dmytro Dedko)'
PRN='Prussianos (clãs independentes)'; HOZL=IMG; LRD+=[IMG,CUM]
LES_={'mc_':'Mazóvia (Miecław)','b3':BO3,'zb_':'Grande Polônia e Mazóvia (Zbigniew)','mo_':'Terras de Vladimir Monômaco (Pereiaslavl, Smolensk, Rostov e Novgorod)','ld_':LD2,'b4':BO4,'hs':'Sandomierz (Henrique)','kr':KRN,'kp':SDN,'kv_':SDN,'gp':GPN,'kz_':'Kalisz (Ladislau Odonic)','ha_':'Peremyshl e Terebovl (Rostislavichi)','vo_':'Volínia (Igor Yaroslavich)','pmr':'Pomerélia (duques locais)','pr':PRN,'sb_':'Sambianos (prussianos)','sud':'Sudóvios (iotvíngios)','pk1':'Nadruvianos e escalovianos','pk_':'Principado de Polotsk','vt':'Principado de Vitebsk','tu':'Principado de Turov e Pinsk','mk':'Principado de Minsk','hd':HOZL,'cu':CUL,'kv':'Rus de Kiev (Yaroslav, o Sábio)','vv_':[('1054-1072','Terras de Vsevolod (Pereiaslavl e Rostov)'),('1073-1074','Terras de Vsevolod (Pereiaslavl, Smolensk e Rostov)')],'cg':'Principado de Chernigov (Mstislav)','sm_':[('1054-1056','Smolensk (Vyacheslav Yaroslavich)'),('1057-1059','Smolensk (Igor Yaroslavich)'),('1060-1072','Smolensk (dividida entre os três irmãos)')],'bk':'Principado de Briansk','pe_':'Principado de Pereiaslavl','br_':'Principados da Rutênia Negra (Novogródek e Grodno)','p':KRN,'mz':MZN,'gv':GVN,'gm_':'Galícia (Mstislav, o Audaz)','ga':'Galícia (ocupação húngara)','ig':'Galícia (príncipes Igorevich)','gd_':'Galícia (Daniel)','bo_':[('1212','Galícia (Mstislav, o Mudo)'),('1213','Galícia (Volodislav, o boiardo)')],'dk':DKN}
LES_['sm']=LES_['kv']   # Smolensk só tem príncipe próprio (e de passagem) desde 1054
cada('les',lambda y:u(y,LRD+[HOO],'LTU BLR UKR').union(u(y,POLX,'UKR').intersection(box(25.9,48.0,29.2,49.9))).union(u(y,LRD,'RUS').intersection(box(27.5,49,36.4,57))).difference(d3('Ducado da Prússia (Brandemburgo, feudo polonês)',1618,'POL','RUS','LTU').buffer(.01)),{'l':GDL_,'sm':'Principado de Smolensk','po':'Podólia (Koriatovich)','c':RUSN,**LES_},P=.02,minkm2=150)
OTT=tem('Estado da Ordem')[0]; cada('les',lambda y:u(y,[OTT]+POLX+tem('Vármia')+tem('Principado-Bispado da Vármia'),'POL RUS LTU').intersection(box(16.6,52.93,23,55.4)),{**{q:LES_[q] for q in LES_ if q not in ('p','mz','hd')},'k':OTT,'mz':MZN,'p':KRN},P=.02,minkm2=150)
cada('les',lambda y:u(y,POLX+tem('Ducado da Mas'),'POL UKR').union(u(y,[GDL,LTI],'POL UKR')).intersection(box(14.0,47.7,26.3,52.95)),{**{q:LES_[q] for q in LES_ if q not in ('p','mz','hd')},'op':'Terras de Vladislau de Opole','hg':'Rutênia (sob a coroa da Hungria)','po':'Podólia (Koriatovich)','l':GDL_,'mz':MZN,'p':KRN,'hd':HOZL},P=.02,minkm2=150)
LIVD=W('EST LVA').difference(box(21.6,57.8,23.35,59.1)).difference(box(20.8,56.2,22.9,57.8))   # sem Saaremaa nem os curônios (nomes71.py)
cada('liv',LIVD,{'kv':'Rus de Kiev (Yaroslav, o Sábio)','li':'Livônios','lv_':'Livônios','ko_':'Principado de Koknese','tl_':'Latgálios (Tālava e Autine)','je_':'Principado de Jersika','es_':'Estonianos (terras independentes)','sg':'Semigália (independente)'},P=.02,minkm2=100)
DCL=[('1040-1042','Dóclea (Estêvão Vojislav)'),('1043-1049','Dóclea (Mihailo e os irmãos)')]; SUL_=IO; OTO=[IO]; OTU=IO
SRK='Reino da Sérvia'; EUO='HUN SVK HRV SRB ROU BIH MNE KOS BGR MKD'
TRN=HOR
BUN=BIZ; BUL_=[]
HUG={'pd_':'Bulgária (revolta de Pedro Delyan)','bz':BIZ,'mo':'Hungria (ocupação mongol)','bg':'Império Búlgaro (João Asen II)','rj':'Hungria oriental (Estêvão, rei júnior)','mc':'Terras de Máté Csák','dk':'Braničevo (Drman e Kudelin)','su':'Croácia e Bósnia (Šubić)','dr':'Reino da Sírmia (Dragutin)','kn':'Transilvânia (Ladislau Kán)','se':SRK,'ne':'Croácia interior (Nelipić)','at':'Terras de Nikola Altomanović','bu':BUN,'vz':VEN,'sr':'Principado da Sérvia (Lazar)','vd':'Czarado de Vidin','br':'Terras dos Branković','zb':'Principado da Zeta (Balšić)','mk':'Reino de Prilep (Marko)','du_':DCL,'bs_':'Bósnia (senhores locais)','dl_':'Cidades da Dalmácia (bizantinas de nome)','cr_':[('1025-1029','Reino da Croácia (Krešimir III)'),('1030-1049','Reino da Croácia (Estêvão I)')],'h':HUR,'z':HOZ,'a':AH,'v':VEN,'t':HOR}
HUU=['Terras de Máté Csák','Croácia e Bósnia (Šubić)','Reino da Sírmia (Dragutin)','Transilvânia (Ladislau Kán)',AH,HUR,HOZ,HOR]   # tudo o que era do rei da Hungria, de um ou de outro partido
SIE_='República de Siena'; cada('siena',lambda y:u(y,['República de Florença','Ducado de Florença'],'ITA'),{'al_':'Condado Aldobrandeschi','s':SIE_,'o':SIE_,'mm':'Comuna de Massa Marittima'},P=.015,minkm2=60)
cada('hung',lambda y:(u(y,[SRK,BIZ]+BUL_,'SRB').union(u(y,OTO,EUO)).union(u(y,HUU,'HUN SVK HRV SRB BIH').intersection(box(15.5,44.4,22.9,48.6).union(box(16.8,48.5,19.36,49.65)))).union(u(y,HUU,'ROU').intersection(box(20.2,45.0,22.6,47.45))).union(u(y,[VEN],'HRV BIH MNE').intersection(box(14.5,42,19,44.6)))).intersection(box(14.6,42.15,23.0,48.6).union(box(16.8,48.5,19.36,49.65))),HUG,P=.02,minkm2=60)
cada('tran',lambda y:u(y,HUU,'HUN SVK UKR ROU SRB').union(u(y,OTO,'HUN SVK ROU')).intersection(box(19.35,45.1,26.9,49.65)),HUG,P=.02,minkm2=200)
NICE='Império de Niceia'; EPM='Despotado do Épiro (Miguel I)'; EPT='Despotado do Épiro (Teodoro)'; BZN=BIZ
cada('alb',lambda y:u(y,OTO+BUL_+[VEN,SRK,BIZ,NICE,EPM,EPT,'Terras dos Branković','Reino de Prilep (Vukašin)','Reino de Prilep (Marko)'],'ALB MKD KOS').intersection(box(19.2,39.6,20.95,42.4)),{'pd_':'Bulgária (revolta de Pedro Delyan)','se':SRK,'vz':VEN,'bg':BUN,'ab':'Senhores albaneses','arb':'Principado de Arbanon','ap_':'Ducado da Apúlia (Roberto Guiscardo)','du_':DCL,'si':'Reino da Sicília (Rogério II)','bz':BIZ,'an':'Reino da Albânia (Carlos I de Anjou)','va_':'Principado de Valona','th':'Principado da Albânia (Thopia)','zb':'Principado da Zeta (Balšić)','gr':'Ohrid (Gropa)','mu':'Korçë (Muzaka)','mk':'Reino de Prilep (Marko)','br':'Terras dos Branković','al':'Principados albaneses (Kastrioti, Dukagjini, Zaharia e outros)','va':'Vlorë e Berat (Balsha e Muzaka)','ze':'Gjirokastër (Zenevisi)','v':VEN,'o':OTU},P=.02,minkm2=60)
DBU=lambda y:u(y,[BIZ,IO],'BGR MKD KOS GRC ALB').difference(box(19.2,39.6,20.95,42.4).intersection(W('ALB MKD KOS'))).intersection(box(20,37.5,28.7,44.3))   # Bulgária, Macedônia e norte da Grécia
cada('bulg',DBU,{'pd_':'Bulgária (revolta de Pedro Delyan)','bz':BIZ},P=.02,minkm2=60)
SJI='Império Seljúcida (Tughril Beg)'; MOS='Mosul (uqáilidas)'; ZHA=[('1100-1124','Império Zênguida (Imad al-Din Zengi)')]
MSC='Mascate e Omã'
# --- Oriente Médio, Irã e Afeganistão
TIM='Império Timúrida (Timur)'; MKW='Timúridas do oeste (Omar e Abu Bakr)'; JLI='Sultanato Jalaírida'; CHO='Emirado dos Chobânidas'; CGT='Canato de Chagatai'; ILK='Ilcanato'; ILKL=IMG; CGTL=IMG; KWA=[('1025-1033','Corásmia (Altuntash e filhos, vassalos de Gázni)'),('1034-1040','Corásmia (Harun e Ismail)'),('1041-1042','Corásmia (Shah Malik de Jand)'),('1043-1049','Império Seljúcida (Tughril Beg)')]; KWG='Império Corásmio (Ghiyath al-Din)'; ELD='Atabeis do Azerbaijão (eldiguzidas)'; AHM='Maragheh (ahmadilis)'; GHU='Reino Ghúrida (chefes locais)'; SAN='Khorasan (Chaghri Beg)'; MHK='Khorasan (Mahmud Khan)'; HER_='Herat (emires turcos)'; YLD='Ghazni (Tajuddin Yildiz)'; NSR='Sistão (maliques nasridas)'; INT='Sistão (Inaltigin)'; GEO_='Reino da Geórgia'; TTM='Khorasan ocidental e Gorgan (Togha Temür)'
MZF='Yazd (Muzafáridas)'
cada('cauc',W('AZE ARM'),{'arm_':'Reino da Armênia (Ani)','bz':BIZ,'tr_':'Tarum e Zanjan (salaridas)','rw_':'Azerbaijão (rauádidas)','xg_':'Ganja e Dvin (xadádidas)','sj':SJI,'siu':'Reino de Siuni (Kapan)','ez':ELD,'am_':AHM,'kg_':KWG,'il':ILKL,'kw':KWA,'ge':GEO_,'ht_':'Reino da Caquétia e Herécia','td_':'Reino de Tashir-Dzoraget','sh':TIM,'jl':JLI,'mk':MKW,'qq':'Qara Qoyunlu (Ovelha Negra)','sk':'Canato de Shaki','sv':'Xirvan (xirvanxás)','cb':CHO,'hd':HOO},P=.03,minkm2=300)
cada('basra',NE['IRQ'],{'bu_':[('1025-1043','Emirado Búyida do Iraque (Jalal al-Dawla)'),('1044-1047','Emirado Búyida (Abu Kalijar)'),('1048-1049','Emirado Búyida (al-Malik al-Rahim)')],'bsi':'Bagdá (al-Basasiri, pelos fatímidas)','sj':SJI,'uq_':'Mosul (uqáilidas)','sl':'Sultanato Aiúbida (Saladino)','mo_':MOS,'ea':'Sultanato Aiúbida (Al-Adil)','ab':'Califado Abássida','er_':MOS,'as_':'Sultanato Aiúbida (Al-Adil)','zs_':'Sinjar (zênguidas)','lu':MOS,'il':ILKL,'sh':TIM,'qq':'Qara Qoyunlu (Ovelha Negra)','jl':JLI,'mu':'Emirado de Baçorá (Al Mughamis)','pe':PER,'o':IO,'aq':AQ},P=.03,minkm2=300)
CBK='Cabul e Kandahar (mogóis, sob Kamran e Humayun)'; CBB='Cabul (Babur)'; ARG_='Cabul e Kandahar (dinastia Arghun)'; HTI='Sultanato Timúrida de Herat'
PHM='Balkh e Kandahar (Pir Muhammad)'
CBN_=tem('Canato de Bukhara')+tem('Canatos uzbeques')+tem('Tasquente')
# --- Transoxiana: Xaibani Khan, Babur e os cãs mogóis
QKH='Kara Khitai (Liao Ocidental)'; NIS='Emirado de Nishapur (Ai-Aba)'; BVN='Mazandarão (bavandidas)'; BLK='Balkh (vassala dos Kara Khitai)'
cada('tra',W('AFG TJK UZB KGZ TKM KAZ'),{'sa_':SAN,'mh_':MHK,'he_':HER_,'gz':'Império Gaznévida','ni_':NIS,'bk_':BLK,'og_':'Oguzes do Khorasan','gh':GHU,'yl':YLD,'ns_':NSR,'kw':KWA,'ql':'Ghazni (qarlughidas)','bdx':'Badakhshan (xás locais)','ko':'Canato Caracânida Oriental','kc_':'Canato Caracânida','kk':[('1025-1033','Transoxiana (Ali-Tigin, caracânida)'),('1034-1039','Transoxiana (filhos de Ali-Tigin)'),('1040-1041','Transoxiana (Böritigin, caracânida)'),('1042-1049','Canato Caracânida Ocidental')],'qi_':QKH,'ca_':'Carlucos','na_':'Naimanes','cg':IMG,'cu':'Quimaques, quipchaques e oguzes (estepe)','sib_':'Povos da Sibéria (evenques, iacutos, samoiedos e outros)'},P=.04,minkm2=900)
# --- Pérsia: a conquista de Ismail, ano a ano; leste da Anatólia: Aq Qoyunlu, safávidas, mamelucos, Dulkadir e Ramadan
cada('pers',NE['IRN'],{'bu_':[('1025-1043','Emirado Búyida do Iraque (Jalal al-Dawla)'),('1044-1047','Emirado Búyida (Abu Kalijar)'),('1048-1049','Emirado Búyida (al-Malik al-Rahim)')],'rw_':'Azerbaijão (rauádidas)','kk_':[('1025-1046','Isfahan e Hamadan (kakuyidas)'),('1047-1049','Isfahan e Yazd (kakuyidas)')],'fk_':'Fars e Cuzistão (búyida Abu Kalijar)','qw_':'Kerman (búyida Qawam al-Dawla)','ry_':'Ray (búyida Majd al-Dawla)','tr_':'Tarum e Zanjan (salaridas)','zy_':'Gorgan e Tabaristão (ziáridas)','gz':'Império Gaznévida','an_':'Kermanshah (anázidas)','sk_':'Fars (Fadluya, curdo shabankara)','sj':SJI,'ni_':NIS,'sa_':SAN,'mh_':MHK,'ai_':'Gorgan (Ai Taq, emir turco)','ks_':'Sultanato Seljúcida de Kerman','sh_':'Cuzistão (afshares de Shumla)','ez':ELD,'am_':AHM,'kg_':KWG,'gh':GHU,'bv_':'Mazandarão (bavandidas)','ok_':'Kerman (oguzes)','ns_':NSR,'x':'Hormuz e Macrã (chefes locais)','kw':KWA,'isf':'Isfahan (senhores locais)','in_':INT,'ab':'Califado Abássida','nz':'Estado nizari (Alamut)','sg_':'Fars (Salgúridas)','qk':'Kerman (Qutlugh-khânidas)','il':ILKL,'cb':CHO,'hd':HOO,'ij':'Fars (Injuídas)','kq':'Kerman (Qutb al-Din)','tt':TTM,'mz':MZF,'lk':'Luristão (atabeis de Lur-i Kuchik)','kt':'Herat (dinastia Kart)','mi':'Sistão (Mihrabânidas)','sb':'Sarbadares (Sabzevar)','jq':'Jauni Qurban (Tus e Mashhad)','av':'Astarabad (Amir Vali)','fa':'Fars e Isfahan (príncipes timúridas)','jl':JLI,'qq':'Qara Qoyunlu (Ovelha Negra)','sh':TIM,'ti':'Pérsia central (timúrida Muhammad)','as':'Império Timúrida (Abu Said)','aq':AQ,'pe':PER,'tm':HTI,'uz':UZH,'gl':'Principados do Cáspio (Gilan e Mazandaran)','ms':"Emirado Musha'sha' (Hoveyzeh)"},P=.04,minkm2=600)
EUT=Polygon([(25.5,40.02),(26.15,40.02),(26.42,40.2),(26.75,40.42),(27.3,40.72),(28.0,40.85),(28.98,40.98),(29.04,41.08),(29.15,41.25),(29.1,42.2),(25.5,42.2)])   # Trácia: fora das zonas da Anatólia
cada('anat',lambda y:NE['TUR'].intersection(box(26,35.7,45.1,42.2)).difference(EUT),{'arm_':'Reino da Armênia (Ani)','nu_':'Harã e Edessa (numáiridas)','ro_':'Terras de Roussel de Bailleul','ka_':'Reino de Kars (Gagik-Abas)','ck_':'Esmirna e Éfeso (Çaka e outros emires)','tk_':'Turcomanos da Anatólia','fl_':'Terras de Filareto Bracâmio','mw_':'Emirado Maruânida','th_':'Edessa (Thoros)','dv_':'Mengujekidas de Divriği','ru':'Sultanato de Rum','st_':'Saltúquidas de Erzurum','sa_':'Shah-Armens (Ahlat)','dm_':'Emirado Danismêndida (Danismende Gazi)','ed_':'Condado de Edessa (Balduíno I)','gm_':'Melitene (Gabriel)','kg_':'Kaysun e Raban (Kogh Vasil)','cb_':'Harput (Çubuk e Mehmed)','sj':SJI,'gb_':'Trebizonda (Constantino Gabras)','da_':'Danismêndidas de Malatya','ds_':'Danismêndidas de Sivas','dk_':'Danismêndidas de Kayseri','in_':'Amid (inálidas e nisânidas)','sd_':'Ani (xadádidas)','mo_':MOS,'zh_':ZHA,'sl':'Sultanato Aiúbida (Saladino)','mk_':'Mengujekidas','sl_':'Erzurum (ramo seljúcida)','ah':'Artúquidas de Harput','aq_':'Artúquidas de Hasankeyf e Amid','as_':'Sultanato Aiúbida (Al-Adil)','ea':'Sultanato Aiúbida (Al-Adil)','ge':GEO_,'zg_':'Cizre (zênguidas)','la':'Império Latino','ayd':'Aiúbidas de Alepo','atq':'Principado de Antioquia','pv':'Sinop (Pervane)','il':ILKL,'ot':IO,'cy':'Antália (Chipre)','bz':BZN,'kr':'Beilhique de Karesi','cl':[('1075-1094','Armênios da Cilícia (Ruben I)'),('1095-1099','Armênios da Cilícia (Constantino I)')],'cb':CHO,'hd':HOO,'jl':JLI,'et':'Sultanato de Eretna','kb':'Sivas e Kayseri (cádi Burhan al-Din)','am':'Emirado de Amasya','hm':'Beilhique de Hamid','kd':'Emirados curdos (Bitlis, Hakkari e Cizre)','mn':'Beilhique de Menteşe','sa':'Beilhique de Saruhan','tk':'Beilhique de Teke','er':'Emirado de Erzincan','ar':'Artúquidas de Mardin','sh':TIM,'qq':'Qara Qoyunlu (Ovelha Negra)','ayb':'Aiúbidas de Hasankeyf','km':'Beilhique de Caramânia','gm':'Beilhique de Germiyan','ay':'Beilhique de Aydın','ck':'Beilhique de Canik','tz':'Império de Trebizonda','cd':'Beilhique de Candar','al':'Beilhique de Alaiye','aq':AQ,'sf':PER,'dk':'Beilhique de Dulkadir','rm':'Beilhique de Ramadan (vassalo mameluco)','mm':MAM},P=.02,minkm2=300)

# --- Índia e Nepal
BGL='Sultanato de Lakhnauti (Bengala)'   # Bengala
MAR='Reino Maratha'; AWA='Awadh (nababos)'; PJD='Punjab (disputado entre a Confederação Sikh e o Império Durrani)'; COLI='Estados rajaputes das colinas do Punjab'; CARN='Nababado do Carnático (Arcot)'; BG0='Nababado de Bengala'
RJ_=RAJ0
domI=lambda y:pol(u(y,['Reino Chahamana de Ajmer','Tomaras de Délhi',MOG,MOI,LOD,'Reino de Madurai (naiaques)','Império de Vijayanagara'],'IND PAK').union(u(y,[RAJ,RAJ0,RJP],'IND').intersection(box(76.7,26.6,78.3,28.3)))  .union(u(y,[MOG,MOI,LOD],'BGD')).intersection(box(66.5,7.9,92.7,36.9)))
cada('india',lambda y:make_valid(domI(y).buffer(.004)),dict(gh=GHU,mu_='Emirado de Multan (ismaelitas)',tm='Tomaras de Délhi',pl_='Império Pala',vr_='Vanga (dinastia Varman)',sv_='Utkala (Somavamshis)',kv_='Varendra (chefes caivartas)',ec_='Vengi (Rajaraja Narendra, aliado dos Chola)',gp_='Reino Gurjara-Pratihara (Kannauj)',ca_='Vanga (dinastia Chandra)',hb_='Mansura (habáridas)',kn_='Kannauj (raxtracutas)',ch_='Reino Chera de Mahodayapuram',vw_='Vengi (sob os Chalukyas de Kalyani)',gz='Império Gaznévida',cm_='Reino Chahamana de Sakambhari',gv_='Reino Gahadavala de Kannauj',rk_='Rashtrakutas de Badaun',jd_='Jadauns de Bayana',kc_='Kachchhapaghatas de Gwalior',bi_='Bihar (senhores locais)',kl_='Kalachuris de Kalyani',wc_='Império Chalukya de Kalyani',ve_='Chodas de Velanati',tc_='Telugu Chodas de Nellore',gw_='Gwalior (pariharas)',sn_='Reino dos Sena',sk_='Reino Solanki de Guzerate',dv='Reino Deva (Bengala oriental)',kd='Reino dos Kadavas (Kopperunjinga II)',yd='Reino Yadava de Devagiri',slc='Silaharas do Concão (Thane)',slk='Silaharas de Kolhapur',yv='Reino Yadava de Devagiri (vassalo de Délhi)',kka='Reino Kakatiya de Warangal',kkv='Reino Kakatiya de Warangal (tributário de Délhi)',pd='Reino Pandya (vassalo dos Chola)',vg='Reino Vaghela de Guzerate',pm='Reino Paramara de Malwa',lk='Reino dos Sena',mt='Reino de Mithila (dinastia Karnat)',aa='Bengala ocidental (Alauddin Ali Shah)',hy_='Reino Hoysala',kp='Reino de Kampili',kr_='Reino da Caxemira',sg='Bengala oriental (Sonargaon)',kn='Naiaques de Warangal (Musunuri)',sb='Tondaimandalam (Sambuvarayas)',so='Sind (dinastia Soomra)',rd='Reino Reddi de Rajahmundry',gg='Reino dos Ganga Orientais (Orissa)',sy='Sultanato de Délhi (dinastia Sayyid)',tg='Sultanato de Délhi (dinastia mameluca)',dh_='Sultanato de Délhi (dinastia mameluca)',kmr='Reino de Kamarupa',cl_='Império Chola',kk_='Punjab e Multan (Khizr Khan)',rk='Reino Reddi de Kondavidu',ra_='Rachakonda (velamas)',cd_='Junagadh (Chudasama)',sq='Sultanato de Jaunpur (Sharqi)',khe='Reino de Kamata (Khen)',chp='Reino de Champaner (Chauhan)',sr=MOI,mw_='Malwa (Dilawar Khan, governador)',md='Sultanato de Madurai',bi='Bihar (chefes afegãos)',be='Sultanato de Berar',gu='Guzerate (Zafar Khan, governador)',ld='Punjab (Bahlul Lodi)',sm='Sind (dinastia Samma)',ar=ARG_,ct_=IMG,tm_='Reino de Gwalior (Tomar)',bh_='Sultanato Bahmânida',bbh='Chefias Baro-Bhuyan (Kamrup)',lg='Sultanato de Multan (Langah)',lo='Bihar (chefes afegãos)',oi='Reino de Mithila (dinastia Oiniwar)',hs=BGL,kz='Sultanato de Khandesh',kx='Sultanato da Caxemira',kb=CBB,sd='Sind (dinastia Arghun)',jn='Chefias de Saurashtra (Junagadh e Nawanagar)',bb='Bengala (Baro-Bhuyan)',b=COI,bj='Sultanato de Bijapur',ca='Império de Vijayanagara',gk='Sultanato de Golconda',m=MAR,mw='Decão ocidental (guerra mogol–maratha)',a=AWA,g='Reino de Garhwal',h=COLI,k='Reino de Kutch',
  ct='Chefias do oeste do Punjab (siais, tiwanas e outros)',pe=PER,pt='Província do Norte (Índia Portuguesa: Bassein e Thane)',na='Império de Vijayanagara',kk='Principados do centro do Kerala (Kayamkulam, Ambalappuzha, Thekkumkur e outros)',gd='Reino de Deogarh (gonds)',cnd='Reino de Chanda (gonds)',rt='Reino de Ratanpur (haihayas)',ktr='Kalachuris de Tripuri',l='Reino de Ladakh (dinastia Namgyal)',ba='Baltistão (maqpons de Skardu)',fr='Índia Francesa',an='Sultanato de Ahmadnagar',bd='Sultanato de Bidar',bl='Reino de Baglana',gi='Império de Vijayanagara',su='Nababado de Surat',ch='Chhattisgarh (disputado; conquista dos Bhonsles de Nagpur)',**{'or':'Reino de Orissa (Gajapati)'},
  hy='Estado de Hyderabad (Nizam)',my='Império de Vijayanagara',co='Reino de Cochim',tr='Reino de Travancore',vn='Reino de Venad',rm='Império de Vijayanagara',cg='Reino de Coorg',th='Império de Vijayanagara',pk='Império de Vijayanagara',vj='Império de Vijayanagara',c=CARN,ku='Reino de Kumaon',sa='Reino de Sambalpur',kh='Reino de Kalahandi',bu='Reinos bundelas (Bundelkhand)',
  mg=MOG,rw='Reino de Rewa (baghelas)',nj='Rohillas de Najibabad e Saharanpur',ro='Rohilkhand (chefias rohillas)',fb='Nababado de Farrukhabad (Bangash)',jt='Reino de Bharatpur (jats)',rj=RJP,nb=BG0,cb='Reino Koch (Kamata)',cn='Chefias de Chota Nagpur (nagvanshis, cheros e outros)',
  bh='Nababado de Bharuch',gm='Reino de Garha-Mandla (gonds)',bs='Reino de Bastar',pj=PJD,gy='Gooty (Murari Rao Ghorpade)',cd='Império de Vijayanagara',sv='Império de Vijayanagara',sod='Umerkot (rajputes sodhas)',
  kl='Império de Vijayanagara',sn='Império de Vijayanagara',zm='Reinos do Malabar (Calicute, Cananor e outros)',mv='Reinos maravas (Ramnad e Sivaganga)'),P=.03,minkm2=400)
MALP='Praças portuguesas do Malabar'; CRA,COC,CNN,QUI=bola(76.2,10.2,.08),bola(76.26,9.95,.1),bola(75.37,11.87,.09),bola(76.6,8.9,.09)
cada('assam',lambda y:u(y,['Reino Ahom (Assam)',MOG,MOI,LOD],'IND BGD').intersection(box(89.7,25.6,96.2,28.3)),{'mb':'Chefias do alto Assam (morans e borahis)','a':'Reino Ahom (Assam)','m':MOG,'kh':'Koch Hajo (Kamrup)','kc':'Reino Koch (Kamata)','o':'Assam (ocupação mogol)','kac':'Reino de Cachar','khe':'Reino de Kamata (Khen)','kmr':'Reino de Kamarupa','hs':BGL,'bbh':'Chefias Baro-Bhuyan (Kamrup)','ch':'Reino Chutiya'},P=.03,minkm2=200)
cada('nepal',NE['NPL'],{'mt0':'Mithila (chefes locais)','go':'Reino de Gorkha','ma':'Reino Malla (Yaksha Malla)','mk':'Reino de Mithila (dinastia Karnat)','ki':'Reinos kiratis e Sen (leste do Nepal)','cb':'Reino Khasa Malla (Sinja)','bs':'Reino Khasa Malla (Sinja)','dt':'Reino Khasa Malla (Sinja)'},P=.02,minkm2=80)
cada('ceilao',NE['LKA'],{'co_':'Império Chola','k':'Reino de Kandy','jf':'Reino de Jaffna','st':'Reino de Sitawaka','p':'Reino de Kotte','gp':'Reino de Gampola','kg':'Reino de Yapahuwa','db':'Reino de Dambadeniya','mg':'Reino de Polonnaruwa (Kalinga Magha)','pn_':'Reino de Polonnaruwa (Vijayabahu I)','dk_':'Dakkhinadesa (príncipes locais)','ro_':'Rohana (príncipes locais)','rg':'Reino de Raigama'},P=.02)
# --- Sudeste Asiático
COCH='Cochinchina (senhores Nguyễn)'; TRI='Đại Việt (dinastia Lê, senhores Trịnh)'; TRL='Đại Việt (dinastia Lê)'; MQN='Đại Việt (dinastia Mạc)'
cada('vietna',lambda y:u(y,[TRI,MQN,'Đại Việt (dinastia Trần)','Đại Việt (dinastia Lý)','Champa'],'VNM'),{'kh_':'Champa (ocupação khmer)','ly':'Đại Việt (dinastia Lý)','tn':'Đại Việt (dinastia Trần)','n':'Đại Việt (dinastia Trần)','tr':'Lam Sơn (Lê Lợi)','cj':'Reino do Camboja','mc':'Cao Bằng (dinastia Mạc)','cp':'Champa','mi':'Jiaozhi (ocupação Ming)','ho':'Đại Ngu (dinastia Hồ)','lt':'Đại Việt (dinastia Trần posterior)'},P=.03,minkm2=250)
cada('birm',lambda y:u(y,['Reino de Toungoo (Birmânia)','Reino de Ayutthaya (Sião)','Reino de Ayutthaya (vassalo da Birmânia)','Reino de Suphannaphum','Reino de Phetchaburi','Reino de Lavo (Lopburi)'],'MMR').intersection(box(93,11.7,101.3,28.6)) ,{'mn_':'Mons do baixo Irauádi (Thaton e Pegu)','pg_':'Reino de Pagan','tb':'Pegu (Tarabya)','my_':'Reino de Myinsaing','pn':'Reino de Pinya','sg':'Reino de Sagaing','ra':'Reino de Ava','av':'Ava (Confederação dos Estados Shan)','sh':'Estados Shan','hw':'Reino de Hanthawaddy (Pegu)','pg':'Pagan (Sokkate)','pr':'Reino de Prome','sp':'Reino de Suphannaphum','si':'Reino de Ayutthaya (Sião)','to':'Reino de Toungoo'},P=.03,minkm2=300)
JAV=faixa((105.05,-6.6),(105.75,-5.95),(106.1,-5.85),(114.65,-5.87),(114.65,-8.95),(105.05,-8.95)); cada('java',lambda y:unary_union([g for n,g,_ in D[y]['IDN'] if n=='Índias Orientais Holandesas']).intersection(JAV),{'dm':'Sultanato de Demak','mj':'Majapahit (Daha)','sn':'Reino da Sunda (Pajajaran)','pj':'Sultanato de Pajang','m':'Sultanato de Mataram','b':'Sultanato de Banten','sb':'Ducado de Surabaya e aliados (Madura, Tuban e Gresik)','cb':'Sultanato de Cirebon','su':'Reino de Sumedang Larang'},P=.02,minkm2=150)
cada('minang',lambda y:unary_union([g for n,g,_ in D[y]['IDN'] if n and n.startswith('Índias Orientais Holandesas')]).intersection(adm('IDN','Sumatera Barat')),{'g':'Reino de Pagaruyung (Minangkabau)','ac':'Sultanato de Aceh'},P=.02)
poe('Reino de Blambangan',T,NE['IDN'].intersection(faixa((113.95,-7.75),(114.7,-7.75),(114.45,-8.9),(113.3,-8.7),(113.55,-8.1))).intersection(box(113,-9,114.47,-7.6)),WP+'Blambangan Kingdom',2)
RYU=NE['JPN'].intersection(box(122.5,23.9,130.2,28.55)); poe('Reinos de Hokuzan, Chūzan e Nanzan (Ryukyu)',T,RYU,WP+'Sanzan period',0)
# (China: os Yuan inteiros; a primeira revolta que tomou cidades é a de Fang Guozhen, em 1348, no mar)
# --- Japão: os clãs até a unificação por Hideyoshi (Odawara, agosto de 1590); Coreia: a invasão de 1592-1598
JPD={'od':'Domínio de Oda Nobunaga','hs':'Domínio de Hashiba (Toyotomi) Hideyoshi','sb':'Domínio de Shibata Katsuie','tk':'Clã Takeda','tg':'Domínio de Tokugawa Ieyasu','ho':'Clã Hōjō (Kantō)','us':'Clã Uesugi','mo':'Clã Mōri','sh':'Clã Shimazu','ot':'Clã Ōtomo','hk':'Clã Hosokawa','ry':'Clã Ryūzōji','ch':'Clã Chōsokabe','da':'Clã Date','my':'Clã Miyoshi','ik':'Ligas Ikkō-ikki (Hongan-ji)','x':'Outros domínios do Japão (período Sengoku)'}
JPD.update({'ou':'Clã Ōuchi','am':'Clã Amago','im':'Clã Imagawa','st':'Clã Saitō','as':'Clã Asakura','az':'Clã Azai','od':'Clã Oda (Owari)','us':'Clã Nagao (Echigo)'})
# (Japão: antes de 1467 vale o xogunato, sem zonas de clãs)
# --- América do Norte
cada('chich',lambda y:NE['MEX'].intersection(box(-105,20.4,-97,29.6)),{'cc':'Grande Chichimeca (zacatecos, guachichiles, pames e outros)'},P=.05,minkm2=1500)
CBN='Colônias inglesas da América do Norte'; CANF='Nova França (Canadá)'; LUR='Luisiana (reivindicada pela França)'; CARP='Povos das Carolinas (tuscaroras, catawbas, cusabos e outros)'
OHN='Wyandots, shawnees e odawas'; ALG='Povos algonquinos do litoral (powhatans, narragansetts, abenakis e outros)'; AMN=[CBN,LUR,CANF,PIN,CARP,ALG]
cada('nacoes',lambda y:u(y,AMN,'USA').intersection(box(-92.6,24,-78,47.6)).difference(adm('USA','Arkansas','Missouri','Louisiana','Iowa','New York').buffer(.02)),{'ck':'Nação Cherokee','cr':'Nação Creek (muscogees)','ct':'Nação Choctaw','cs':'Nação Chickasaw','pw':'Potawatomis','mi':'Miamis e delawares','oj':'Ojíbuas e odawas',
  'oh':OHN,'il':'Illinois (illiniwek)','nt':'Natchez','er':'Eries'},P=.03,minkm2=800)
HDN='Confederação Haudenosaunee (iroqueses)'
cada('haud',lambda y:u(y,AMN,'USA').intersection(adm('USA','New York','Pennsylvania').buffer(.002)),{'hd':HDN,'er':'Eries'},P=.02,minkm2=300)
NHO='Novos Países Baixos (Holanda)'
NHC=lambda y:u(y,[CBN,NHO,ALG],'USA').intersection(box(-84,35.8,-66,48)).union(u(y,[PIN],'USA').intersection(box(-78.6,38.3,-71.6,43.7)))
cada('nholl',NHC,{'e':CBN,'i':ALG,'n':NHO,'v':'Nova Suécia','l':'Lenapes','u':'Susquehannocks','h':HDN},P=.02,minkm2=60)
SIB='Povos da Sibéria (evenques, iacutos, samoiedos e outros)'; cada('sib',lambda y:u(y,[CZA,GPM],'RUS').intersection(box(59.8,51,180,82)),{'n':SIB,'kc':'Canato de Sibir'},P=.06,minkm2=3000)
poe('Cahokia (cultura mississippiana)',T,NE['USA'].intersection(bola(-90.06,38.66,.35)),WP+'Cahokia',2)
# --- América do Sul
poe('Vales calchaquis (diaguitas independentes)',T,NE['ARG'].intersection(__import__('shapely').LineString([(-66.15,-25.1),(-65.98,-26.07),(-66.03,-26.65),(-66.25,-27.2)]).buffer(.4)),WP+'Calchaquí Wars; Quilmes people',2)
cada('wall',adm('CHL','Bío-Bío','La Araucanía','Los Ríos').union(adm('CHL','Los Lagos').intersection(box(-74.3,-41.72,-71.5,-39.8))).buffer(.005).intersection(NE['CHL']),{'w':'Wallmapu (mapuches independentes)'},P=.02)
cada('puel',NE['ARG'].intersection(box(-74,-52.7,-55,-32)),{'p':'Puelmapu (mapuches, ranqueles e tehuelches)'},P=.05,minkm2=3000)

# --- Magrebe
AVR=[('1055-1059','Almorávidas (Abdallah ibn Yasin e Abu Bakr)'),('1060-1070','Império Almorávida (Abu Bakr ibn Umar)'),('1071-1074','Império Almorávida (Yusuf ibn Tashfin)')]; ALH='Almóadas (Ibn Tumart)'; MGR={'hd_':"Reino Hamádida (Qal'a dos Banu Hammad)",'kb_':'Túnis (Banu Khurasan)','sr_':'Ifríquia (tribos árabes e senhores locais)','rd_':'Gafsa (Banu al-Rand)','mt_':'Trípoli (Banu Khazrun)','si':'Condado da Sicília (Rogério I)','sf_':'Sfax (Hammu ibn Malil)','mz_':'Tlemcen (magrauas)','ce_':'Ceuta e Tânger (hamúdidas)','zi_':'Reino Zirida (Cairuão)','mf_':'Fez (magrauas)','if_':'Tadla (Banu Ifran)','bg_':'Bargauatas (Tamesna)','sj_':'Sijilmassa (magrauas)','ag_':'Aghmat (magrauas)','su_':'Tribos do Sus','gj_':'Gabès (Banu Jami)','av_':AVR,'al_':ALH}

HAF='Reino Haféssida de Túnis'; MZW='Emirado de Marraquexe (Hintata)'; cada('mar',lambda y:u(y,[SAA],'MAR'),{**MGR,'av_':AVR,'al_':ALH,'zy':'Reino Zianida de Tlemcen','mq':'Marraquexe (Abd al-Rahman)','mr':'Sultanato Merínida','sj':'Sijilmassa (Abu Ali)','jo':'Reino de Fez (xerife al-Juti)','oa':'Reino Oatácida de Fez','m':SAA,'hi':MZW,'su':'Chefias do Sus'},P=.03,minkm2=300)
cada('saara',lambda y:u(y,['Tuaregues'],'DZA').union(u(y,['Tuat, Gourara e Tidikelt (oásis independentes)','Tribos saarauis'],'DZA').intersection(box(-3.2,29.2,9,38))),{**MGR,'hb':'Haféssidas de Bugia e Constantina','me':'Sultanato Merínida','mr':SAA,'zy':'Reino Zianida de Tlemcen','reg':'Argel (Aruj e Hayreddin Barba-Ruiva)','th':"Argel (Tha'aliba)",'kk':'Reino de Cuco','h':HAF,'con':'Beilhique de Constantina (Ahmed Bey)','fr':'Argélia (França)','b':'Tribos do Sul-Oranês (independentes)','abk':'Emirado de Abd el-Kader','kab':'Cabília (independente)','tri':'Tribos do interior argelino (independentes)'},P=.04,minkm2=300)
HAV='Reino Haféssida de Túnis (vassalo da Espanha)'
cada('tun',NE['TUN'],{'qq_':'Trípoli e Gabès (Qaraqush)',**MGR,'h':HAF,'me':'Sultanato Merínida'},P=.02,minkm2=80)
IEM='Imamato zaidita do Iêmen'; cada('iem',lambda y:u(y,OTO,'YEM'),{'sy_':'Reino Sulayhida (Ali al-Sulayhi)','sn_':'Sanaa (chefes hamdanitas e imames zaiditas)','mn_':"Áden (Banu Ma'n)",'hm_':'Sanaa (hamdânidas)','zr_':'Áden (zuráyidas)','nj_':'Zabid (najáhidas)','md_':'Zabid (mahdidas)','ay_':'Iêmen aiúbida (Turan-Shah)','z':IEM,'rs':'Sultanato Rassúlida do Iêmen','tt':'Sultanato Taírida do Iêmen'},P=.03,minkm2=150)
cada('fezzan',NE['LBY'],{'qq_':'Trípoli e Gabès (Qaraqush)',**MGR,'mk':'Trípoli (Banu Makki de Gabès)','bt':'Trípoli (Banu Thabit)','f':'Fezzan (Awlad Muhammad)','h':HAF},P=.06,minkm2=3000)
# --- África Ocidental: um só conjunto de pontos para todos os países
dao=W('SEN MLI GIN CIV BEN BFA NER GHA NGA SLE GNB TGO').buffer(.004)
OESTE_=dict(sos='Império Sosso',gao='Reino de Gao',dj='Reino de Djenné',son='Império Songai',mal='Império do Mali',fr='Senegal (França)',bri='Senegâmbia (britânica)',den='Futa Toro (dinastia Denianke)',hau='Estados hauçás',nup='Reino Nupe',fan='Confederação Fante',oyo='Império de Oió',cay='Reino de Cayor',wal='Reino de Waalo',jol='Reino Jolof',bao='Reinos sereres e uolofes (Baol, Sine e Salum)',fut='Imamato do Futa Toro',fuj='Imamato do Futa Jallon',kab='Reino de Kaabu',tuk='Império Tuculor',kaa='Reino de Kaarta (bambaras)',seg='Império de Ségou (bambaras)',mas='Império de Massina (Hamdallahi)',ken='Reino de Kénédougou',kon='Império de Kong',mos='Reinos mossis',axa='Império Axanti',aky='Estados akyem',
  gc='Costa do Ouro (fortes portugueses)',ax0='Estados axantis (vassalos de Denkyira)',dk='Reino de Denkyira',dao='Reino do Daomé',pn='Reino de Porto-Novo',bog='Estados de Borgu',sok='Califado de Sokoto',bor='Império de Kanem-Bornu',
  dam='Sultanato de Damagaram (Zinder)',gob='Maradi, Gobir e Tessaoua (estados hauçás)',tua='Tuaregues',tub='Toubou (Tibesti, Borku e Ennedi)',mou='Tribos mouras e árabes (Hodh e Azawad)',yor='Reinos iorubás',lgk='Reino de Lagos',ben='Reino do Benim',**{'del':'Cidades-Estado do delta do Níger (Bonny, Brass, Calabar e outras)'},
  po='Guiné Portuguesa',bol='Bolama (britânica, reivindicada por Portugal)',sl='Serra Leoa (Granville Town)',akw='Reino de Akwamu',ga='Reino de Acra (gãs)',uid='Reino de Uidá',**{'all':'Reino de Allada'})
cada('ao',dao,OESTE_,P=.04,minkm2=250)
poe('Arguim (Portugal)',T,NE['MRT'].intersection(bola(-16.4,20.55,.2)),WP+'Arguin',0)
# --- África Central
dac=unary_union([W('TCD CMR CAF GAB COG COD'),NE['AGO'].difference(box(19,-18.5,24.5,-11)),NE['SDS'].intersection(faixa((23.5,6.6),(27.2,7.2),(28.7,5.7),(29.0,4.2),(26,4)))]).buffer(.004)
cada('ac',dac,dict(sok='Califado de Sokoto',bor='Império de Kanem-Bornu',bul='Kanem (bilalas)',wad='Sultanato de Wadai',bag='Sultanato de Bagirmi',kan='Kanem (tributário do Wadai)',tub='Toubou (Tibesti, Borku e Ennedi)',
  zan='Reinos azandes',dku='Sultanato de Dar al-Kuti (tributário do Wadai)',lgo='Reinos de Loango, Cacongo e Ngoyo',tio='Reino Tio (Anziku)',kgo='Chefias bacongas (Mpemba, Nsundi e Mbata)',po='Angola (Portugal)',nd='Reino do Ndongo',ovi='Reinos ovimbundos',lun='Império Lunda',ova='Reinos ovambos',
  kub='Reino Kuba',lub='Império Luba',kaz='Reino de Kazembe'),P=.05,minkm2=1500)
# --- Zambeze, Moçambique
daz=W('ZMB ZWE MOZ MWI').union(NE['AGO'].intersection(box(19,-18.5,24.5,-11))).buffer(.004)
MUTA='Reino de Mutapa'
cada('az',daz,dict(mup=MUTA,mut=MUTA,loz='Reino Lozi (Barotselândia)',kol='Reino dos makololos (Barotselândia)',bem='Reino Bemba',roz='Reino de Butua (Torwa)',gaz='Império de Gaza',ndb='Reino Ndebele',po='Moçambique (Portugal)',kaz='Reino de Kazembe'),P=.05,minkm2=1500)
# --- África Oriental
RU,BU=f35('Reino de Ruanda'),f35('Reino do Burundi')
dae=W('TZA KEN UGA').difference(ZANZ.buffer(.01)).buffer(.004)

MPO=NE['KEN'].intersection(bola(39.67,-4.05,.16))
cada('ae',dae.difference(MPO),dict(zan=MSC,sua='Cidades-Estado suaílis',maz='Mombaça (mazruis)',kil='Sultanato de Kilwa',pq='Quíloa (Portugal)',bug='Reino de Buganda',bun='Reino de Bunyoro',tor='Reino de Toro',ank='Reino de Ankole'),P=.04,minkm2=500)
poe('Reino de Ruanda',T,RU,'OpenHistoricalMap; '+WP+'Kingdom of Rwanda',0)
poe('Sultanato de Mombaça',T,MPO,WP+'Mombasa',0)
# --- África Austral
# (Cabo: sem colônia antes de 1652)
cada('sul',W('NAM BWA').buffer(.004),dict(her='Hereros',nam='Namas e orlams',ova='Reinos ovambos',tsw='Reinos tswanas'),P=.05,minkm2=1500)
poe('Reino Venda',T,f35('Reino Venda'),WP+'Venda people; Makhado',0); poe('Reino Pedi',T,f35('Reino Pedi'),WP+'Pedi people; Sekwati',0)
# --- Chifre da África
cada('ch',W('ETH ERI DJI SOL SOM').buffer(.004),dict(zg='Reino da Etiópia (fim da dinastia axumita)',oro='Oromos',bal='Sultanato de Bale',dmt='Reino de Damot',sw='Sultanato de Xoa (Makhzumi)',enn='Reino de Ennarea (tributário da Etiópia)',sid='Reinos sidamas, welayta e povos do Omo',kaf='Reino de Kaffa',har='Sultanato de Adal',ifi='Sultanato de Ifat',**{'if':'Sultanato de Ifat (tributário da Etiópia)'},ad='Etiópia (ocupação do Sultanato de Adal)',xoa='Reino de Xoa',ot=IO,cla='Clãs somalis',afa='Afares (Aussa e outros sultanatos)',maj='Sultanato dos Majeerteen',bej='Bejas (hadendoas, beni-amer e outros)',x=PN),P=.04,minkm2=150)
# --- Sudão
cada('sud',W('SDN SDS').buffer(.004),dict(dg='Makúria (Dongola)',eg='Baixa Núbia (kashifs, Egito)',dar='Sultanato de Darfur',mb='Cordofão (musabba\'at)',ot=IO,nil=PN,fun='Sultanato Funje',al='Reino de Alódia (Soba)',mam=MAM,sha='Shaigiya',nub='Montes Nuba (Taqali e outros)',bej='Bejas (hadendoas, beni-amer e outros)'),P=.05,minkm2=800)
# o que sobra da base debaixo das zonas leva o nome do governo daquele ano (lascas junto à fronteira)
# (nada a trocar na Índia)
# --- Arquipélago indonésio: quem governava a si mesmo dentro da colônia "de papel" (arquipelago.py, do bloco 1733-1749)
import arquipelago as arq
_C=arq.celulas(NE['IDN']); _jz=unary_union([z[3] for z in Z if z[0]=='Reino de Pagaruyung (Minangkabau)' and z[1]<=1049<=z[2]]); SIAK='Sultanato de Siak'; JOH='Sultanato de Johor-Riau'
for n,a,b,g,f in arq.donos(_C):
    if a!=1733: continue
    m=unary_union([h for q,h,_ in D[1049]['IDN'] if q in(arq.IOH,'Sultanato de Banjar')]); g=pol(make_valid(g.intersection(m).difference(_jz))); f+=' (linha pelas cidades)'
    if n==SIAK: poe(MLK,T,g,f,0)   # Raja Kecil funda Siak em 1723
    elif n=='Sultanato de Banjar': poe('Bornéu (reinos locais)',T,g,f,0)   # fundado em 1526
    elif n=='Sultanato de Aceh':   # Daya em 1520, Pidie em 1521 e Pasai em 1524
        poe('Reinos do norte de Sumatra (Pasai, Pidie, Daya e Lamuri)',T,g,f,0)
    else: poe(n,T,g,f,0)
poe('Reino de Aru',T,NE['IDN'].intersection(bola(98.75,3.75,.62)),WP+'Aru Kingdom',2)   # tomado por Aceh em 1539
poe('Reino de Mapungubwe',T,MPG.intersection(W('ZWE BWA ZAF')),'OpenHistoricalMap: Kingdom of Mapungubwe',2)
