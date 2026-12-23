"""Monta pontos50.txt: parte de quem mandava em cada cidade em 1575 (base1575.txt, tirado de ../bloco1575/pontos49.txt), troca a facção
nas que mudaram de mão em 1550-1574 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections,pickle,cidade
from shapely.geometry import Point
Y0,Y1=1550,1574
FORA={'liv','cauc','birm','paba','jap','chich','iem'}   # refeitas abaixo
base=[]
for l in open('base1575.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 1575
def muda(reg,txt):
    """linhas 'anos fac: cidade;cidade'"""
    for l in txt.strip().splitlines():
        if l.strip()[0]=='#': continue
        h,c=l.strip().split(': ',1); p=h.split(); f=p[-1]
        for x in c.split(';'):
            q=[b_ for b_ in base if b_[0]==reg and b_[3].split('@')[0].split('#')[0]==x.strip()]; assert q,(reg,x)
            for an in p[:-1]: a,_,b=an.partition('-'); TR[reg,x.strip()].append((int(a),int(b or a),f))
novo=[]
def linha(reg,cc,txt):
    """linhas 'fac anos anos, fac anos: cidade;cidade' (a história de cada grupo de cidades)"""
    for l in txt.strip().splitlines():
        if not l.strip() or l.strip()[0]=='#': continue
        h,c=l.strip().split(': ',1); vis=set()
        for tr in h.split(','):
            p=tr.split(); f=p[0]
            for an in p[1:]:
                a,_,b=an.partition('-'); a,b=int(a),int(b or a); assert Y0<=a<=b<=Y1 and not vis&set(range(a,b+1)),l; vis|=set(range(a,b+1)); novo.append((reg,cc,f,a,b,c))
def mudapol(reg,pol,txt,so=None):
    """'anos fac, anos fac' para todas as cidades da região que caem dentro do polígono (das facções em so)"""
    v=[]
    for r,cc,f,x in base:
        if r!=reg or so and f not in so: continue
        n=x.split('@')[0].split('#')[0]; q=cidade.acha(x,cc)
        if not q or (reg,n) in TR: continue
        if pol.contains(Point(q[0][1],q[0][0])):
            v.append(n)
            for p in txt.split(', '): an,g=p.split(); a,_,b=an.partition('-'); TR[reg,n].append((int(a),int(b or a),g))
    print(reg,txt,len(v),'cidades:','; '.join(v))
def tudo(reg,fac,txt):
    """'anos fac, anos fac' para todas as cidades da região que em 1575 eram da facção"""
    for r,cc,f,x in base:
        n=x.split('@')[0].split('#')[0]
        if r==reg and f==fac and (reg,n) not in TR:
            for p in txt.split(', '): an,g=p.split(); a,_,b=an.partition('-'); TR[reg,n].append((int(a),int(b or a),g))
# ---- o que era diferente de 1575
# Lituânia e Polônia até a União de Lublin (julho de 1569): l = Grão-Ducado; Polotsk russa de fevereiro de 1563 a agosto de 1579
LT='Alytus;Marijampolė;Volkovysk;Vitebsk;Mogilev;Shklow;Orsha;Surazh;Krychaw;Mstsislaw;Gomel;Rahachow;Vilnius;Minsk;Barysaw;Lepel;Talachyn;Oshmyany;Trakai;Kaunas;Švenčionys;Lida;Navahrudak;Hlybokaye;Maladzyechna;Grodno;Kėdainiai;Šiauliai;Raseiniai;Telšiai;Biržai;Panevėžys;Slutsk;Babruysk;Lyakhavichy;Slonim;Mazyr;Pinsk;Kobryn;Brest;Bykhaw;Poltava;Lubny;Myrhorod;Pereiaslav;Kyiv;Cherkasy;Korsun;Uman;Lysianka;Kaniv;Bohuslav;Zvenyhorodka;Stavyshche;Chyhyryn;Bila Tserkva;Fastiv;Zhytomyr;Berdychiv;Ovruch;Korosten;Kremenchuk;Hadiach;Vinnytsia;Bratslav;Tulchyn;Yampil;Kalnyk;Haisyn;Khmilnyk;Chudniv;Starokostiantyniv;Ostroh;Rivne;Lutsk;Zviahel;Olevsk;Kovel;Sarny;Zbarazh;Biała Podlaska;Białystok;Bielsk Podlaski;Suwałki;Augustów;Tykocin'
muda('les',f'1550-1568 l: {LT}\n1550-1562 l: Polotsk;Verkhnyadzvinsk;Haradok;Velizh;Usvyaty')
# Livônia: a Confederação até 1557; Narva e Dorpat russas em 1558; Ösel e Wiek dinamarquesas em 1560; Reval sueca e o resto polonês-lituano em 1561
linha('liv','EE,LV',"""li 1550-1560, s 1561-1574: Tallinn@59.44,24.75;Rapla@59.0,24.79;Keila@59.3,24.41;Loksa@59.58,25.72;Paldiski@59.35,24.05
li 1550-1557, c 1558-1574: Narva@59.38,28.19;Rakvere@59.35,26.36;Jõhvi@59.36,27.42;Tartu@58.38,26.72;Räpina@58.1,27.46;Mustvee@58.85,26.94;Võru@57.84,27.02;Alūksne@57.42,27.05
li 1550-1559, c 1560-1574: Viljandi@58.36,25.6;Otepää@58.06,26.5
li 1550-1559, c 1560-1569, mg 1570-1574: Põltsamaa@58.65,25.97
li 1550-1561, s 1562-1572, c 1573-1574: Paide@58.89,25.56
li 1550-1559, k 1560-1562, s 1563-1574: Haapsalu@58.94,23.54;Lihula@58.69,23.83
li 1550-1560, p 1561, s 1562-1564, p 1565-1574: Pärnu@58.39,24.5
li 1550-1560, p 1561-1574: Koknese@56.65,25.44;Madona@56.85,26.22;Gulbene@57.18,26.75;Balvi@57.13,27.27;Ērgļi@56.9,25.64;Valmiera@57.54,25.42;Cēsis@57.31,25.27;Smiltene@57.42,25.9;Ludza@56.55,27.72;Rēzekne@56.51,27.33;Daugavpils@55.87,26.52;Valga@57.78,26.05;Limbaži@57.51,24.71;Sigulda@57.15,24.85;Ainaži@57.86,24.36;Ogre@56.82,24.6;Saulkrasti@57.26,24.41
li 1550-1560, rg 1561-1574: Riga@56.95,24.11;Jūrmala@56.97,23.77""")
# Hungria: o reino oriental dos Zápolya (e depois a Transilvânia), nas mãos de Fernando de 1551 a 1555; campanhas otomanas de 1552, 1554, 1566
muda('hung',"""1550 t: Timișoara;Lipova;Arad;Ineu;Șiria;Sebiș;Vršac;Oravița;Gyula;Békéscsaba;Sarkad;Orosháza
1551 a: Timișoara;Lipova;Arad
1552-1574 o: Timișoara
1551-1565 a: Ineu;Șiria;Sebiș;Gyula;Békéscsaba;Sarkad;Orosháza
1551 a: Vršac;Oravița
1551-1555 a: Oradea;Marghita;Berettyóújfalu;Salonta;Beiuș;Lugoj
1550-1551 a: Szolnok;Karcag;Tiszafüred;Balassagyarmat;Szécsény;Virovitica
1550-1553 a: Fiľakovo;Salgótarján;Lučenec Sul
1552-1565 o: Veszprém
1558-1565 o: Tata
1550-1555 a: Kostajnica
1550-1554 a: Kaposvár
1550-1565 a: Szigetvár;Barcs;Nagyatád;Csurgó;Marcali;Lengyeltóti Oeste""")
muda('tran',"""1550 t: Timișoara;Lipova;Arad;Ineu;Făget;Reșița;Vršac;Zrenjanin;Kikinda;Gyula;Békéscsaba;Szarvas
1551 a: Timișoara;Lipova;Arad;Făget;Reșița;Vršac;Kikinda
1551-1565 a: Gyula;Békéscsaba;Ineu
1551 a: Szarvas
1550-1551 a: Szolnok;Tiszafüred;Karcag;Jászberény
1550-1553 a: Fiľakovo;Salgótarján
1551-1555 a: Cluj;Dej;Bistrița;Târgu Mureș;Brașov;Sibiu;Făgăraș;Alba Iulia;Deva;Hațeg;Abrud;Zalău;Șimleu Silvaniei;Sighet;Khust;Tiachiv;Rakhiv;Borșa;Miercurea Ciuc;Gheorgheni;Sfântu Gheorghe;Debrecen;Lugoj;Oradea;Salonta;Beiuș;Marghita;Berettyóújfalu
1550 1556-1564 t: Satu Mare;Carei;Mátészalka;Baia Mare;Mukachevo;Svaliava;Berehove
1550 t: Košice""")
# Cáucaso e oeste do Irã: paz de Amásia (1555); Shaki independente até 1551
linha('cauc','AZ,AM,IR,RU,GE',"""p 1550-1574: Tabriz@38.08,46.29;Marand@38.43,45.77;Maragheh@37.39,46.24;Ahar@38.47,47.07;Sarab@37.94,47.54;Khoy@38.55,44.95;Salmas@38.2,44.77;Urmia@37.55,45.07;Maku@39.29,44.5;Mahabad@36.76,45.72;Derbent@42.06,48.29;Quba@41.36,48.51;Samur@41.85,48.4;Yerevan@40.18,44.51;Ejmiatsin@40.17,44.29;Gavar@40.36,45.12;Nakhchivan@39.21,45.41;Julfa@38.97,45.63;Shamakhi@40.63,48.64;Baku@40.38,49.87;Salyan@39.6,48.98;Göyçay@40.65,47.74;Ganja@40.68,46.36;Barda@40.37,47.13;Shusha@39.76,46.75;Kapan@39.2,46.4;Goris@39.51,46.34;Shamkir@40.83,46.02;Ijevan@40.88,45.15;Nahavand@34.19,48.37;Ardabil@38.25,48.29;Zanjan@36.68,48.5;Lankaran@38.75,48.85;Hamadan@34.8,48.51;Kermanshah@34.31,47.07;Qazvin@36.27,50.0
sk 1550, p 1551-1574: Shaki@41.2,47.19;Qabala@40.98,47.85;Zaqatala@41.63,46.64""")
# Afeganistão: Kandahar dos mogóis até 1558; Cabul do império até 1561 e depois do meio-irmão de Akbar
muda('afeg','1550-1557 cb: Kandahar;Qalat;Spin Boldak;Lashkar Gah;Tarinkot;Musa Qala;Panjwayi')
muda('afeg','1550-1560 cb: Kabul;Ghazni;Jalalabad;Gardez;Khost;Bamiyan;Charikar;Sharana;Waras;Mehtar Lam;Asadabad Sul;Panjshir')
# Índia
GAJ='Rajahmundry;Vizianagaram;Visakhapatnam;Jeypore;Berhampur;Rayagada;Phulbani'
ORI='Cuttack;Puri;Balasore;Baripada;Kendrapara;Keonjhar;Dhenkanal;Bhadrak;Angul;Nayagarh'
BEN='Murshidabad;Rajshahi;Rangpur;Comilla;Dinajpur;Krishnanagar;Malda;Birbhum;Bogra;Midnapore;Burdwan;Bankura;Diamond Harbour;Calcutta;Dhaka;Pabna;Faridpur;Sylhet;Khulna;Barisal;Mymensingh;Jessore;Noakhali'
BIH='Gaya;Patna;Sasaram;Muzaffarpur;Purnia;Bhagalpur;Darbhanga;Motihari;Chapra;Deoghar'
LES_='Benares;Mirzapur;Robertsganj;Jaunpur;Ghazipur;Gorakhpur;Azamgarh;Basti;Faizabad;Sultanpur;Pratapgarh;Allahabad'
DOA='Agra;Aligarh;Mathura;Bharatpur;Deeg;Bayana;Etawah;Farrukhabad;Mainpuri;Etah;Kanpur;Fatehpur;Lucknow;Gonda;Bahraich;Sitapur;Hardoi;Rae Bareli;Lakhimpur;Unnao;Balrampur;Nighasan;Bijnor;Bareilly;Budaun;Moradabad;Pilibhit;Shahjahanpur;Rampur'
DEL='Delhi;Panipat;Karnal;Gurgaon;Rewari;Rohtak;Jhajjar;Hansi;Hisar;Sirsa;Fatehabad;Meerut;Bulandshahr;Saharanpur;Muzaffarnagar;Patiala;Ambala;Ludhiana;Ferozepur;Nabha;Jind;Kaithal;Thanesar;Faridkot;Bathinda;Malerkotla;Moga;Mansa;Rupnagar;Chandigarh;Sangrur;Jagadhri;Fazilka;Palwal'
PUN='Amritsar;Tarn Taran;Chiniot;Sialkot;Pathankot;Sheikhupura;Gujrat;Sahiwal;Pakpattan;Jalandhar;Hoshiarpur;Batala;Gurdaspur;Kapurthala;Phagwara;Lahore;Gujranwala;Kasur;Jhelum;Rawalpindi;Chakwal;Gujar Khan;Multan;Khanewal;Muzaffargarh;Shujabad;Attock;Hasan Abdal;Bhakkar;Mianwali;Leiah;Haripur;Abbottabad;Mansehra;Dera Ghazi Khan;Dera Ismail Khan'
MAL='Indore;Ujjain;Bhopal;Hoshangabad;Guna;Mandsaur;Dhar;Ratlam;Rajgarh;Vidisha;Shivpuri'
BUN='Gwalior;Bhind;Morena;Jhansi;Datia;Jalaun;Tikamgarh'
# cidades que ficavam com os mogóis por falta de linha própria: Umerkot dos sodhas até 1590, Nizamabad de Golconda, Adilabad dos gonds de Chanda, Malegaon de Baglan e Purulia dos chefes de Panchkot
muda('india','1550-1574 sod: Umerkot;Mithi;Islamkot;Chhachhro;Gadra\n1550-1574 gk: Nizamabad\n1550-1574 cnd: Adilabad\n1550-1574 bl: Malegaon\n1550-1574 cn: Purulia')
muda('india',f"""1550-1554 sr: {DEL}
1550-1554 sr: {PUN}
1550-1555 sr: {DOA}
1550-1557 sr: {BUN}
1550-1558 sr: {LES_}
1550-1554 sr: {MAL}
1555-1561 mw_: {MAL}
1550-1556 sr: {BIH}
1557-1563 bi: {BIH}
1564-1573 kr: {BIH}
1550-1553 sr: {BEN}
1574 mg: Murshidabad;Malda;Birbhum;Burdwan;Rajshahi;Krishnanagar;Dinajpur
1550-1570 or: {GAJ}
1550-1567 or: {ORI}
1550-1573 be: Akola;Amravati;Ellichpur;Yavatmal;Buldhana
1550-1553 sd: Sukkur
1554-1573 bk: Sukkur
1550-1571 gu: Ahmadabad;Mehsana;Palanpur
1550-1572 gu: Baroda;Bharuch;Surat;Dahod;Rajpipla;Surendranagar;Bhavnagar
1550-1571 gu: Rajkot;Junagadh;Jamnagar;Porbandar;Dwarka
1550-1563 gm: Sagar;Damoh
1550-1568 rw: Rewa;Satna;Sidhi;Shahdol
1550-1564 vj: Nandyal;Adoni;Bellary;Koppal;Gooty;Anantapur;Dharwad;Hubli;Gadag;Gajendragad;Savantwadi Sul"""
 .replace(';Savantwadi Sul',''))
# Ceilão: Kotte com a costa oeste até 1565; Mannar portuguesa em 1560
muda('ceilao',"""1550-1564 p: Kurunegala;Kalutara;Gampaha;Horana;Puttalam;Negombo;Chilaw;Matara;Akuressa;Galle
1550-1559 jf: Mannar""")
# Java: Demak até 1568, Banten desde 1552
muda('java',"""1550-1567 dm: Yogyakarta;Sragen;Magetan;Wonogiri;Wonosari;Surakarta;Blora;Cilacap;Purwokerto;Salatiga;Purworejo;Magelang;Pacitan Leste;Pekalongan;Tegal;Bojonegoro;Madiun;Ponorogo;Kudus;Semarang;Rembang
1550-1567 sb: Kediri;Tulungagung
1550-1551 cb: Jakarta;Serang;Pandeglang;Rangkasbitung;Labuan;Malingping;Cilegon;Tangerang Oeste""")
# Birmânia: o império de Bayinnaung nasce em 1551-1558
linha('birm','MM,TH',"""av 1550-1554, to 1555-1574: Ava@21.86,95.98;Mandalay@21.98,96.08;Shwebo@22.57,95.7;Monywa@22.11,95.14;Myingyan@21.46,95.39;Yamethin@20.43,96.14;Meiktila@20.88,95.86
pg 1550, to 1551-1574: Pakokku@21.33,95.08;Gangaw@22.17,94.14
pr 1550, to 1551-1574: Pyay@18.82,95.22;Thayetmyo@19.32,95.18;Magway@20.15,94.93;Salin@20.58,94.66
to 1550-1574: Toungoo@18.94,96.43;Pyinmana@19.74,96.2;Nyaunglebin@17.95,96.72
hw 1550-1551, to 1552-1574: Bago@17.34,96.48;Pathein@16.78,94.73;Maubin@16.73,95.65;Thanlyin@16.77,96.25;Yangon@16.8,96.15;Hinthada@17.65,95.46;Mottama@16.53,97.6;Mawlamyine@16.49,97.63;Ye@15.25,97.85;Thaton@16.92,97.37;Hpa-An@16.89,97.63
si 1550-1561, to 1562-1574: Dawei@14.08,98.19
si 1550-1563, to 1564-1574: Myeik@12.44,98.61;Tanintharyi@12.09,99.01
sh 1550-1556, to 1557-1574: Katha@24.18,96.33;Bhamo@24.25,97.23;Myitkyina@25.38,97.4;Homalin@24.87,94.91;Kalay@23.18,94.05;Lashio@22.93,97.75;Hsipaw@22.62,97.3;Taunggyi@20.78,97.04;Mong Nai@20.51,97.87;Kengtung@21.29,99.6;Mong Mit@23.11,96.68;Hsenwi@23.3,97.97;Loilem@20.92,97.55;Tachileik Norte@20.7,99.9""")
# Marrocos em Tlemcen (junho de 1550 a fevereiro de 1551); o último reino zianida até 1554
muda('saara','1550 mr: Tlemcen;Sebdou\n1551-1553 zy: Tlemcen;Sebdou')
# Chile: fundação e perda das cidades espanholas
muda('wall',"""1550-1551 w: Carahue;Nueva Imperial;Toltén;Valdivia;Los Ángeles;San José de la Mariquina;Villarrica;Pucón
1550-1552 w: Angol;Cañete;Lebu
1554-1561 w: Angol
1554-1557 w: Cañete;Lebu
1563-1565 w: Cañete;Lebu
1554-1557 w: Concepción
1554-1558 w: Villarrica;Pucón
1550-1557 w: Osorno;Río Bueno;Purranque;Los Lagos;Puerto Varas;Puerto Montt Norte
1550-1566 w: Carelmapu;Calbuco;Maullín""")
# Rio da Prata: Mendoza só em 1561; San Rafael é posterior
muda('puel','1550-1560 p: Mendoza')
# Angola: antes da colônia portuguesa (1575)
# Chifre: Massawa otomana desde 1557
muda('ch','1550-1556 eth: Massawa;Arkiko')
# Oromos (artigo Oromo expansion): só incursões até a luba Meslé (1554-1562), quando passam a morar na terra tomada (Bale e Dawaro); Wej e Fatagar perdidas até 1572; Xoa ainda da Etiópia
muda('ch',"""1550-1561 eth: Goba;Ginir;Dodola;Asasa;Asella
1550-1574 har: Chiro
1550-1571 eth: Adama;Bishoftu;Butajira
1550-1571 sid: Hosaena
1550-1574 eth: Adis Abeba;Ambo;Welkite""")
# Ásia Central: Badakhshan timúrida em todo o período
# Sibéria: antes de Iermak, a Rússia não passava dos Urais ('sib' sem 'r')
# Países Baixos: a revolta por cidades (1572-1574)
linha('paba','NL,BE,FR,DE,LU',"""e 1550-1571, r 1572-1574: Den Haag@52.08,4.31;Leiden@52.16,4.49;Delft@52.01,4.36;Rotterdam@51.92,4.48;Gouda@52.01,4.71;Dordrecht@51.81,4.67;Alkmaar@52.63,4.75;Hoorn@52.64,5.06;Enkhuizen@52.7,5.29;Den Helder@52.95,4.76;Vlissingen@51.44,3.57;Woerden@52.09,4.88;Buren@51.91,5.33;Zaltbommel@51.81,5.25;Gorinchem@51.83,4.97;Brielle@51.9,4.16;Zijpe@51.65,4.1;Medemblik@52.77,5.1;Hellevoetsluis@51.83,4.13;Zierikzee@51.65,3.92;Oudewater@52.02,4.87;Schoonhoven@51.95,4.85
e 1550-1572, r 1573-1574: Geertruidenberg@51.7,4.86
e 1550-1571, r 1572, e 1573-1574: Haarlem@52.38,4.64
e 1550-1573, r 1574: Middelburg@51.5,3.61
e 1550-1574: Tholen@51.53,4.22;Goes@51.5,3.89;Naarden@52.3,5.16;Amsterdam@52.37,4.9;Weesp@52.31,5.04;Utrecht@52.09,5.12;Amersfoort@52.16,5.39;Arnhem@51.98,5.91;Harderwijk@52.34,5.62;Tiel@51.89,5.43;Nijmegen@51.84,5.86;Leeuwarden@53.2,5.79;Harlingen@53.17,5.42;Sneek@53.03,5.66;Steenwijk@52.79,6.12;Heusden@51.73,5.14;Breda@51.59,4.78;Steenbergen@51.58,4.32;Roosendaal@51.53,4.46;Bergen op Zoom@51.49,4.29;Antwerpen@51.22,4.4;'s-Hertogenbosch@51.69,5.3;Hulst@51.28,4.05;Terneuzen@51.34,3.83;Sluis@51.31,3.39""")
muda('hasa','1550-1551 x: Hofuf;Dammam;Jubail;Qatif;Abqaiq;Nariyah;Khafji;Uqair;Qaryat al-Ulya;Udayliyah')
# Iêmen: a revolta de al-Mutahhar (1567-1570) e as fortalezas do norte que ficaram com os filhos dele
muda('hung','1550-1574 a: Várpalota')
linha('iem','YEM,SAU',"""z 1550-1551, o 1552-1566, z 1567-1574: Saada@16.94,43.76;Amran@15.66,43.94;Hajjah@15.69,43.6;Thula@15.57,43.9;Kawkaban@15.5,43.88;Khamir@15.99,43.95
o 1550-1566, z 1567-1568, o 1569-1574: Sanaa@15.35,44.2;Dhamar@14.54,44.4;Rada@14.41,44.84;Manakhah@15.07,43.74
o 1550-1567, z 1568, o 1569-1574: Ibb@13.97,44.18;Taizz@13.58,44.02;Aden@12.79,45.03;Lahij@13.06,44.88;Ad Dali@13.7,44.73;Mokha@13.32,43.25
o 1550-1574: Zabid@14.2,43.32;Hodeidah@14.8,42.95;Bayt al-Faqih@14.52,43.32;Luhayyah@15.7,42.7;Harad@16.4,43.06;Jizan@16.89,42.55
x 1550-1574: Marib@15.42,45.34;Najran@17.49,44.13;Shabwa@15.37,47.02;Bayhan@14.8,45.72;Ahwar@13.52,46.71""")
# Vilcabamba: o último Estado inca (até junho de 1572)
linha('vilc','PE',"""i 1550-1571, e 1572-1574: Vilcabamba@-13.05,-72.95;Espiritu Pampa@-12.9,-73.2;Quillabamba@-12.87,-72.69;Kiteni@-12.63,-73.03;Vitcos@-13.12,-72.92;Lucma@-13.05,-72.94
e 1550-1574: Cusco@-13.52,-71.97;Ollantaytambo@-13.26,-72.26;Abancay@-13.63,-72.88;Andahuaylas@-13.66,-73.38;Ayacucho@-13.16,-74.22;Calca@-13.32,-71.96;Limatambo@-13.48,-72.44;Huanta@-12.94,-74.25
x 1550-1574: Sepahua@-11.15,-73.05;Manu@-12.25,-70.9;Atalaya@-10.73,-73.76;San Miguel@-13.0,-73.98;Satipo@-11.25,-74.64;Pongo de Mainique@-12.25,-72.82;Quincemil@-13.23,-70.75""")
# Piemonte: as praças francesas (1536-1559; cinco até 1562; Pinerolo, Savigliano e Perosa até dezembro de 1574)
linha('piem','IT',"""f 1550-1561, d 1562-1574: Turin@45.07,7.69;Chivasso@45.19,7.89;Moncalieri@45.0,7.68;Rivoli@45.07,7.51
d 1550, f 1551-1561, d 1562-1574: Chieri@45.01,7.82;Villanova d'Asti@44.94,7.94
f 1550-1573, d 1574: Pinerolo@44.88,7.33;Savigliano@44.65,7.66;Perosa@44.96,7.19
f 1550-1558, d 1559-1574: Susa@45.14,7.05;Carmagnola Norte@44.87,7.72;Avigliana@45.08,7.4;Lanzo@45.27,7.48
d 1550-1553, f 1554-1558, d 1559-1574: Ivrea@45.47,7.88;Santhià@45.37,8.17
d 1550-1574: Vercelli@45.32,8.42;Asti@44.9,8.21;Fossano@44.55,7.72;Cuneo@44.39,7.55;Mondovì@44.39,7.82;Biella@45.57,8.05;Aosta@45.74,7.32;Nizza@43.7,7.27;Bra@44.7,7.85;Alba@44.7,8.04;Ceva@44.39,8.03""")
# Córsega: franceses e corsos de Sampiero (agosto de 1553 a abril de 1559)
linha('cors','FR',"""g 1550-1552, f 1553, g 1554-1574: Bastia@42.7,9.45;Saint-Florent@42.68,9.3
g 1550-1552, f 1553-1558, g 1559-1574: Ajaccio@41.92,8.74;Bonifacio@41.39,9.16;Corte@42.31,9.15;Porto-Vecchio@41.59,9.28;Aléria@42.1,9.51;Sartène@41.62,8.98;Vico@42.17,8.8;Vescovato@42.49,9.44
g 1550-1574: Calvi@42.57,8.76""")
# Siena: a república sob guarnição espanhola até julho de 1552, livre até abril de 1555, em Montalcino até 1559
linha('siena','IT',"""s 1550-1554, e 1555-1556, m 1557-1574: Siena@43.32,11.33;Monteriggioni@43.39,11.22;Asciano@43.23,11.56;Casole@43.34,11.05
s 1550-1558, m 1559-1574: Montalcino@43.06,11.49;Grosseto@42.76,11.11;Chiusi@43.02,11.95;Pienza@43.08,11.68;Massa Marittima@43.05,10.89;Pitigliano Oeste@42.63,11.6;Radicofani@42.9,11.77;Saturnia@42.67,11.5
m 1550-1574: Florence@43.77,11.25;Arezzo@43.46,11.88;Volterra@43.4,10.86;Montepulciano@43.1,11.78;Cortona@43.28,11.99;Pisa@43.72,10.4;Colle@43.42,11.13;Campiglia@43.06,10.61;Montevarchi@43.52,11.57
o 1550-1574: Orbetello@42.44,11.21;Porto Ercole@42.39,11.2;Talamone@42.56,11.13""")
# Tunísia: haféssidas, os xabis de Cairuão, os espanhóis de Mahdia (1550-1554) e os otomanos
linha('tun','TN',"""h 1550-1568, o 1569-1572, h 1573, o 1574: Tunis@36.8,10.18;Bizerte@37.27,9.87;Béja@36.73,9.18;Nabeul@36.45,10.74;Zaghouan@36.4,10.14;El Kef@36.17,8.71;Tabarka Sul@36.85,8.78;Hammamet@36.4,10.62
e 1550-1553, h 1554-1568, o 1569-1574: Mahdia@35.5,11.06
h 1550-1556, o 1557-1574: Sousse@35.83,10.64;Monastir@35.77,10.83;Sfax@34.74,10.76
k 1550-1556, o 1557-1574: Kairouan@35.67,10.1;Sbeïtla@35.23,9.12;Kasserine@35.17,8.83;Sidi Bouzid@35.04,9.48
h 1550-1555, o 1556-1574: Gafsa@34.42,8.78;Tozeur@33.92,8.13;Kebili@33.7,8.97
h 1550, o 1551-1574: Gabès@33.88,10.1;Houmt Souk@33.87,10.86;Médenine@33.35,10.5;Tataouine@32.93,10.45""")
# Japão: quem tinha cada província em 31/12
linha('india','IN,PK,NP,BD',"""gu 1550-1573: Damão@20.41,72.83;Valsad@20.61,72.93
mg 1565-1574: Jodhpur@26.29,73.02;Pali@25.77,73.33;Barmer@25.75,71.4;Merta@26.65,74.03""")
linha('jap','JP',"""od 1550-1574: Nagoya@35.18,136.9
st 1550-1566, od 1567-1574: Gifu@35.42,136.76
my 1550-1567, od 1568-1574: Kyoto@35.01,135.77;Amagasaki@34.73,135.41;Itami@34.78,135.4
x 1550-1567, od 1568-1574: Otsu@35.0,135.86
x 1550-1559, my 1560-1567, od 1568-1574: Nara@34.69,135.83
x 1550-1568, od 1569-1574: Tsu@34.73,136.51;Ise@34.49,136.71
az 1550-1570, od 1571-1574: Hikone@35.27,136.26
az 1550-1572, od 1573-1574: Nagahama@35.38,136.27
as 1550-1572, od 1573-1574: Tsuruga@35.65,136.06
as 1550-1572, od 1573, ik 1574: Fukui@36.06,136.22
ik 1550-1574: Osaka@34.69,135.51;Kanazawa@36.56,136.66;Komatsu@36.4,136.45
x 1550-1574: Nanao@37.04,136.96;Wajima@37.39,136.9;Takaoka@36.75,137.02;Takayama@36.14,137.25;Fukuchiyama@35.3,135.13;Miyazu@35.54,135.2;Kameoka@35.01,135.57;Himeji@34.82,134.69;Toyooka@35.54,134.82;Miki@34.8,134.99;Okayama@34.66,133.92;Tsuyama@35.06,134.0;Tottori@35.5,134.24;Wakayama@34.23,135.17;Tanabe@33.73,135.38;Shingu@33.72,135.99;Owase@34.07,136.19
x 1550-1572, us 1573-1574: Toyama@36.7,137.21
am 1550-1565, mo 1566-1574: Yonago@35.43,133.33;Matsue@35.47,133.05;Izumo@35.37,132.75
ou 1550-1553, mo 1554-1574: Hiroshima@34.39,132.46;Fukuyama@34.49,133.36
ou 1550-1556, mo 1557-1574: Yamaguchi@34.19,131.47;Shimonoseki@33.95,130.94;Hagi@34.4,131.4;Hamada@34.9,132.08
im 1550-1559, tg 1560-1574: Okazaki@34.95,137.17
im 1550-1564, tg 1565-1574: Toyohashi@34.77,137.39
im 1550-1567, tg 1568-1574: Hamamatsu@34.71,137.73
im 1550-1568, tg 1569-1574: Kakegawa@34.77,138.01
im 1550-1567, tk 1568-1574: Shizuoka@34.98,138.38
tk 1550-1574: Kofu@35.66,138.57;Suwa@36.04,138.11;Matsumoto@36.24,137.97;Minobu@35.47,138.44;Saku@36.25,138.48
x 1550-1553, tk 1554-1574: Iida@35.51,137.82;Kiso@35.84,137.69
x 1550-1552, us 1553-1560, tk 1561-1574: Nagano@36.65,138.19
x 1550-1552, us 1553-1574: Iiyama@36.85,138.37
x 1550-1551, ho 1552-1559, us 1560-1574: Maebashi@36.39,139.06;Numata@36.65,139.04
x 1550-1551, ho 1552-1559, x 1560-1565, tk 1566-1574: Takasaki@36.32,139.0
us 1550-1574: Joetsu@37.15,138.24;Nagaoka@37.45,138.85;Kashiwazaki@37.37,138.56;Murakami@38.22,139.48;Itoigawa@37.04,137.86;Shibata@37.95,139.33;Niigata@37.92,139.04
ho 1550-1574: Odawara@35.26,139.15;Tokyo@35.69,139.69;Kawagoe@35.93,139.49;Hachioji@35.66,139.33;Mishima@35.12,138.92;Yokosuka@35.28,139.67;Chiba@35.6,140.12;Sakura@35.72,140.22;Kumagaya@36.15,139.39;Shimoda@34.68,138.95
da 1550-1574: Yonezawa@37.92,140.12;Sendai@38.27,140.87;Shiroishi@38.0,140.62
x 1550-1574: Sado@38.02,138.37;Tateyama@34.99,139.86;Kisarazu Sul@35.2,139.95;Mito@36.37,140.47;Tsuchiura@36.08,140.2;Hitachi@36.6,140.65;Utsunomiya@36.56,139.88;Nikko@36.75,139.6;Iwaki@37.05,140.89;Soma@37.8,140.92;Yamagata@38.26,140.34;Sakata@38.92,139.84;Shinjo@38.76,140.3;Akita@39.72,140.1;Yokote@39.31,140.55;Noshiro@40.21,140.03;Hirosaki@40.6,140.47;Aomori@40.82,140.74;Hachinohe@40.51,141.49;Morioka@39.7,141.15;Miyako@39.64,141.95;Mutsu@41.29,141.18;Osaki@38.58,140.96;Ichinoseki@38.93,141.13;Ishinomaki@38.43,141.3;Nihonmatsu@37.58,140.43;Aizuwakamatsu@37.49,139.93;Koriyama@37.4,140.36;Sukagawa@37.29,140.37;Kitakata@37.65,139.87
x 1550-1562, ch 1563-1574: Kochi@33.56,133.53
x 1550-1568, ch 1569-1574: Aki@33.5,133.9
x 1550-1574: Nakamura@32.99,132.93;Matsuyama@33.84,132.77;Uwajima@33.22,132.56;Imabari@34.07,133.0
x 1550-1552, my 1553-1574: Tokushima@34.07,134.55;Miyoshi@34.03,133.81;Takamatsu@34.34,134.05;Marugame@34.29,133.8
x 1550-1574: Miyazaki@31.91,131.42;Saito@32.11,131.4;Nichinan@31.6,131.38;Nobeoka@32.58,131.66;Hitoyoshi@32.21,130.76;Yatsushiro@32.5,130.6;Nagasaki@32.75,129.88;Hirado@33.37,129.55;Shimabara@32.79,130.37
sh 1550-1574: Kagoshima@31.6,130.56;Makurazaki@31.27,130.3
x 1550-1556, sh 1557-1574: Kirishima@31.74,130.76
x 1550-1573, sh 1574: Kanoya@31.38,130.85
x 1550-1569, sh 1570-1574: Satsumasendai@31.81,130.3
ot 1550-1574: Kumamoto@32.8,130.71;Aso@32.95,131.12;Oita@33.24,131.61;Hita@33.32,130.94;Saiki@32.96,131.9;Usuki@33.12,131.8;Takeda Bungo@32.97,131.4;Kurume@33.32,130.51
ou 1550-1556, ot 1557-1574: Nakatsu@33.6,131.19;Kitakyushu@33.88,130.88;Fukuoka@33.59,130.4
ry 1550-1574: Saga@33.25,130.3
x 1550-1573, ry 1574: Karatsu@33.45,129.97;Imari@33.26,129.88""")
# Grande Chichimeca: a guerra começa em 1550, em volta das minas de Zacatecas
linha('chich','MX',"""e 1550-1574: Zacatecas@22.77,-102.58;Querétaro@20.59,-100.39;Guadalajara Norte@20.9,-103.3;Pánuco@22.05,-98.18;Valles@21.99,-99.01;Pachuca Norte@20.5,-98.8;Tampico@22.25,-97.87
cc 1550-1565, e 1566-1574: Fresnillo@23.17,-102.87
cc 1550-1554, e 1555-1574: Sombrerete@23.63,-103.64;San Miguel@20.91,-100.74
cc 1550-1553, e 1554-1574: Guanajuato@21.02,-101.26
cc 1550-1562, e 1563-1574: Durango@24.02,-104.67;Nombre de Dios@23.85,-104.24;Lagos@21.36,-101.93
cc 1550-1561, e 1562-1574: San Felipe@21.48,-101.21
cc 1550-1570, e 1571-1574: Celaya@20.52,-100.81;Jerez@22.65,-102.99;Colotlán@22.11,-103.27
cc 1550-1574: Aguascalientes@21.88,-102.29;Jalpan@21.22,-99.47;León@21.12,-101.68;Saltillo@25.42,-101.0;San Luis Potosí@22.15,-100.98;Matehuala@23.65,-100.64;Cedral@23.81,-100.73;Río Verde@21.93,-99.99;Salinas@22.63,-101.71;Doctor Arroyo@23.67,-100.18;Tula@23.0,-99.72;Ciudad Victoria@23.74,-99.15;Linares@24.86,-99.57;Monterrey@25.67,-100.31;Monclova@26.9,-101.42;Torreón@25.54,-103.42;Parras@25.44,-102.18;Cuencamé@24.87,-103.7;Concepción del Oro Leste@24.6,-100.9;Ojuelos@21.87,-101.59;Villa de Reyes@21.8,-100.93;San Luis de la Paz@21.3,-100.52;Múzquiz@27.88,-101.52;Nuevo Laredo@27.48,-99.52;Reynosa@26.08,-98.28;San Fernando@24.85,-98.16;Soto la Marina@23.77,-98.21;Cuatrociénegas@26.98,-102.07;Ocampo@27.31,-102.4;Miquihuana@23.57,-99.77""")
# Nepal: Gorkha só é tomada por Dravya Shah em 1559; antes, um dos Chaubisi
tudo('nepal','go','1550-1558 cb')
o=open('pontos50.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 1550-1574 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
def faixas(ys):
    ys=sorted(ys); o=[]
    for y in ys:
        if o and o[-1][1]==y-1: o[-1][1]=y
        else: o.append([y,y])
    return o
L=[]
for r,cc,f,x in base:
    k=(r,x.split('@')[0].split('#')[0]); tr=TR.get(k,[]); ant=set()
    for a,b,g in tr: L.append((r,cc,g,a,b,x)); assert not ant&set(range(a,b+1)),(k,tr); ant|=set(range(a,b+1))
    for a,b in faixas(set(range(Y0,Y1+1))-ant): L.append((r,cc,f,a,b,x))
for LL in(L,novo):
    G=collections.OrderedDict()
    for r,cc,f,a,b,x in LL: G.setdefault((r,cc,f,a,b),[]).append(x)
    for (r,cc,f,a,b),X in G.items(): o.write(f'{r}|{cc}|{f}|{a}-{b}|{";".join(X)}\n')
