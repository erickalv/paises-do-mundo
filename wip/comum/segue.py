"""Acertos de cidade que valem em vários blocos anteriores a 1450; geraponto.py chama conserta('pontosNN.txt') no fim.
Cada cidade de SEGUE tem o mesmo governo de outra; TROCA muda a facção até um ano. Motivos ao lado."""
import collections
SEGUE=[('pers','Jiroft;Kahnuj','Kerman'),   # sul de Kerman: sempre da província (Wikipedia: Kerman, Jiroft)
       ('india','Burhanpur','Jalgaon'),   # Khandesh: dos Yadavas até Alauddin Khalji; vinha de Délhi desde 1200 por engano
       ('pers','Lar','Shiraz')]   # Larestão: senhores locais que obedeciam a quem tinha Fars (Wikipedia: Lar, Iran)
TROCA=[('ac','bul',1379,'bor'),   # Kanem: dos Sayfawa até os bilalas os expulsarem de Njimi, por volta de 1380 (Wikipedia: Kanem-Bornu Empire, Bilala)
       ('fezzan','bt',1326,'h'),   # Trípoli: haféssida até os Banu Thabit
      ]
CIDADES=[('les','Balvi;Līvāni;Rezekne;Ludza;Daugavpils;Krāslava',1374,'l'),   # na zona da Lituânia estas cidades letãs só servem de guarda; a Letônia é desenhada na região liv
         ('cem','Nevers;Cosne-Cours-sur-Loire;Rethel',1321,'v'),  # Nevers e Rethel: condes próprios, vassalos do rei, até Luís de Nevers herdar Flandres em 1322 (Wikipedia: County of Nevers, Louis I, Count of Flanders)
         ('ao','Gao;Ansongo;Bourem;Ayorou;Tillabéri',1284,'gao'),   # Gao: reino songai até Sakura do Mali (1285-1300) (Wikipedia: Gao Empire, Sakura)
         ('ao','Gourma-Rharous;Hombori;Niamey;Say;Gaya;Malanville',1284,'x'),
         ('ao','Nder;Rosso Sénégal;Linguère;Dahra;Yang-Yang;Kaolack;Foundiougne;Joal-Fadiout;Mbour;Diourbel;Mbacké;Bambey;Vélingara;Kolda;Bafatá;Gabú;Basse Santa Su',1239,'x'),   # Senegâmbia: só depois da campanha de Tiramakhan Traoré (Wikipedia: Tiramakhan Traore)
         ('ao','Terhazza',1234,'mou'),
         ('ao','Kolokani;Banamba;Nara',1234,'sos'),   # Kaniaga, o centro do reino sosso (Wikipedia: Sosso Empire)
         ('anat','Kahta;Adıyaman',(1150,1225),'aq_'),   # do condado de Edessa até 1149-1150; tomadas aos artúquidas por Kayqubad I em 1226 (Wikipedia: Kayqubad I)
         ('india','Tiruchirappalli;Perambalur;Namakkal;Karur',1230,'cl_'),   # os hoysalas só se instalaram em Kannanur depois de 1231 (Wikipedia: Vira Narasimha II)
         ('india','Mumbai;Thane;Vasai Norte;Alibag Sul;Kalyan',1264,'slc'),   # Concão do norte: silaharas de Thane até 1265 (Wikipedia: Shilahara dynasty)
         ('india','Kolhapur;Karad;Miraj',1211,'slk'),   # silaharas de Kolhapur até Singhana (1212) (Wikipedia: Shilahara dynasty)
         ('india','Dharwad;Hubli;Gadag;Harihar;Savanur;Haveri;Ranebennur',(1191,1209),'hy_'),   # ao sul do Malaprabha: Veera Ballala II desde Soratur (1191) até Singhana (c. 1210) (Wikipedia: Veera Ballala II, Simhana)
         ('india','Rewa;Satna;Sidhi;Shahdol;Sagar;Damoh;Jabalpur;Mandla',1211,'ktr'),   # Kalachuris de Tripuri até 1212 (Wikipedia: Kalachuris of Tripuri)
         ('india','Malegaon;Satana;Mulher;Kalwan',1299,'yd'),   # Baglana: reino próprio só desde c. 1300 (Wikipedia: Baglana)
         ('india','Bhagalpur;Deoghar',(1162,1203),'sn_'),   # dos palas até c. 1161 (Madanapala); antes de Bakhtiyar Khalji (Wikipedia: Lakshmana Sena)
         ('ao','Tombouctou;Goundam',1284,'tua')]   # Timbuktu, acampamento tuaregue antes do Mali (Wikipedia: Timbuktu)
# Ragusa: ausente das listas de cidades, ficava com a Sérvia. Bizantina de nome até 1204, com conde veneziano de 1205 até o tratado de Zadar (1358) (Wikipedia: Republic of Ragusa)
NOVAS=[('hung','HU,SK,HR,RS,RO,BA,XK,BG,ME','Dubrovnik@42.65,18.09;Ston@42.84,17.70',[(840,1104,'dl_'),(1105,1204,'bz'),(1205,1357,'vz')])]
SO_NO_BLOCO={'Nîmes','Alès','Montpellier','Béziers','Narbonne','Carcassonne','Le Puy-en-Velay','Uzès','Lodève','Saint-Affrique'}   # cidades de guarda do Languedoc de 1350-1374: não passam para as bases dos blocos anteriores (basegen.py)
def conserta(arq):
    cab=[]; L=[]
    for l in open(arq):
        if l[0]=='#' or not l.strip(): cab.append(l); continue
        r,cc,f,an,t=l.rstrip('\n').split('|')
        for p in an.split():
            a,_,b=p.partition('-')
            L+=[[r,cc,f,int(a),int(b or a),x] for x in t.split(';')]
    nome=lambda x:x.split('@')[0].split('#')[0]; n0=len(L); k=0
    for r,cs,ref in SEGUE:
        R=[(q[2],q[3],q[4]) for q in L if q[0]==r and nome(q[5])==ref]; assert R,(arq,ref)
        for c in cs.split(';'):
            v=[q for q in L if q[0]==r and nome(q[5])==c]
            if not v: continue
            i=L.index(v[0]); L=[q for q in L if q not in v]; L[i:i]=[[r,v[0][1],f,a,b,v[0][5]] for f,a,b in R]; k+=1
    def corta(ok,ate,novo):
        nonlocal L,k; M=[]; de,ate=ate if isinstance(ate,tuple) else (0,ate)
        for q in L:
            if ok(q) and q[3]<=ate and q[4]>=de and q[2]!=novo:
                k+=1
                if q[3]<de: M.append([q[0],q[1],q[2],q[3],de-1,q[5]]); q=q[:3]+[de]+q[4:]
                M.append([q[0],q[1],novo,q[3],min(q[4],ate),q[5]])
                if q[4]>ate: M.append([q[0],q[1],q[2],ate+1,q[4],q[5]])
            else: M.append(q)
        L=M
    for r,f,ate,novo in TROCA: corta(lambda q:q[0]==r and q[2]==f,ate,novo)
    for r,cs,ate,novo in CIDADES: S=set(cs.split(';')); corta(lambda q:q[0]==r and nome(q[5]) in S,ate,novo)
    ya,yb=min(q[3] for q in L),max(q[4] for q in L)
    for r,cc,cs,v in NOVAS:
        C=[c for c in cs.split(';')]; L=[q for q in L if not(q[0]==r and nome(q[5]) in {nome(c) for c in C})]
        L+=[[r,cc,f,max(a,ya),min(b,yb),c] for c in C for a,b,f in v if a<=yb and b>=ya]
    G=collections.OrderedDict()
    for r,cc,f,a,b,x in L: G.setdefault((r,cc,f,a,b),[]).append(x)
    open(arq,'w').write(''.join(cab)+''.join(f'{r}|{cc}|{f}|{a}-{b}|{";".join(dict.fromkeys(X))}\n' for (r,cc,f,a,b),X in G.items()))
    print('segue.py:',k,'cidades acertadas em',arq)
if __name__=='__main__':
    import sys; conserta(sys.argv[1])
