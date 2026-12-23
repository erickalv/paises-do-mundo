"""Monta pontos49.txt: parte de quem mandava em cada cidade em 1600 (base1600.txt, tirado de ../bloco1600/pontos48.txt), troca a facção
nas que mudaram de mão em 1575-1599 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections,pickle,cidade
from shapely.geometry import Point
Y0,Y1=1575,1599
FORA={'liv','smuta','cauc','birm','sib','belg'}   # refeitas abaixo ou sem divisão neste período   # belg: agora em nomes49.py (PBF)
base=[]
for l in open('base1600.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 1600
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
    """'anos fac, anos fac' para todas as cidades da região que em 1600 eram da facção"""
    for r,cc,f,x in base:
        n=x.split('@')[0].split('#')[0]
        if r==reg and f==fac and (reg,n) not in TR:
            for p in txt.split(', '): an,g=p.split(); a,_,b=an.partition('-'); TR[reg,n].append((int(a),int(b or a),g))
# ---- o que era diferente de 1600
# Rússia e Polônia-Lituânia: Polotsk russa de fevereiro de 1563 a agosto de 1579; Velikiye Luki, Nevel, Kholm e Velizh polonesas de 1580 à trégua de Jam Zapolski (janeiro de 1582)
muda('les','''1580-1581 p: Nevel;Velikiye Luki
1575-1578 c: Polotsk;Verkhnyadzvinsk
1575-1579 c: Velizh;Usvyaty;Haradok''')
# Livônia (guerra de 1558-1583): a Dinamarca em Wiek até 1576, a campanha russa de 1577, a reconquista sueca de 1581 e a trégua de 1582
linha('liv','EE,LV',"""s 1575-1599: Tallinn@59.44,24.75;Rapla@59.0,24.79;Keila@59.3,24.41;Loksa@59.58,25.72
s 1575, c 1576-1579, s 1580-1599: Paldiski@59.35,24.05
c 1575-1580, s 1581-1599: Narva@59.38,28.19;Rakvere@59.35,26.36;Jõhvi@59.36,27.42;Paide@58.89,25.56
k 1575, c 1576-1580, s 1581-1599: Haapsalu@58.94,23.54;Lihula@58.69,23.83
mg 1575-1577, s 1578, c 1579-1581, p 1582-1599: Põltsamaa@58.65,25.97
c 1575-1581, p 1582-1599: Tartu@58.38,26.72;Viljandi@58.36,25.6;Räpina@58.1,27.46;Otepää@58.06,26.5;Mustvee@58.85,26.94;Pärnu@58.39,24.5;Võru@57.84,27.02;Alūksne@57.42,27.05
p 1575-1576, c 1577-1581, p 1582-1599: Koknese@56.65,25.44;Madona@56.85,26.22;Gulbene@57.18,26.75;Balvi@57.13,27.27;Ērgļi@56.9,25.64
p 1575-1576, c 1577, p 1578-1599: Valmiera@57.54,25.42;Cēsis@57.31,25.27;Smiltene@57.42,25.9;Ludza@56.55,27.72;Rēzekne@56.51,27.33;Daugavpils@55.87,26.52;Valga@57.78,26.05
p 1575-1599: Limbaži@57.51,24.71;Sigulda@57.15,24.85;Ainaži@57.86,24.36;Ogre@56.82,24.6;Saulkrasti@57.26,24.41
rg 1575-1580, p 1581-1599: Riga@56.95,24.11;Jūrmala@56.97,23.77""")
# Hungria antes e durante a Guerra Longa (1593-1606)
muda('hung',"""1575-1592 o: Fiľakovo;Szécsény;Salgótarján;Balassagyarmat;Lučenec Sul
1575-1594 o: Lipova;Arad;Ineu;Șiria;Sebiș
1575-1595 a: Eger;Mezőkövesd
1594-1597 o: Győr;Tata
1594-1596 o: Pápa
1593-1597 o: Veszprém
1575-1594 o: Esztergom;Štúrovo;Visegrád;Vác
1593 o: Sisak
1592-1594 o: Petrinja
1575-1591 a: Bihać
1575 a: Cazin
1575-1599 a: Nagykanizsa
1575-1597 t: Oradea;Marghita;Berettyóújfalu;Salonta;Beiuș""")
muda('tran',"""1575-1595 a: Eger;Mezőkövesd
1575-1592 o: Fiľakovo;Salgótarján
1575-1594 o: Lipova;Arad;Ineu
1575-1597 t: Oradea;Marghita;Berettyóújfalu;Salonta;Beiuș
1585-1597 t: Baia Mare""")
# Cáucaso e oeste do Irã: a guerra de 1578-1590
linha('cauc','AZ,AM,IR,RU,GE',"""p 1575-1584, o 1585-1599: Tabriz@38.08,46.29;Marand@38.43,45.77;Maragheh@37.39,46.24;Ahar@38.47,47.07;Sarab@37.94,47.54
p 1575-1577, o 1578-1599: Khoy@38.55,44.95;Salmas@38.2,44.77;Urmia@37.55,45.07;Maku@39.29,44.5;Mahabad@36.76,45.72;Derbent@42.06,48.29;Shaki@41.2,47.19;Quba@41.36,48.51;Samur@41.85,48.4
p 1575-1582, o 1583-1599: Yerevan@40.18,44.51;Ejmiatsin@40.17,44.29;Gavar@40.36,45.12;Nakhchivan@39.21,45.41;Julfa@38.97,45.63;Shamakhi@40.63,48.64;Baku@40.38,49.87;Salyan@39.6,48.98;Göyçay@40.65,47.74
p 1575-1587, o 1588-1599: Ganja@40.68,46.36;Barda@40.37,47.13;Shusha@39.76,46.75;Kapan@39.2,46.4;Goris@39.51,46.34;Shamkir@40.83,46.02;Ijevan@40.88,45.15
p 1575-1586, o 1587-1599: Nahavand@34.19,48.37
p 1575-1599: Ardabil@38.25,48.29;Zanjan@36.68,48.5;Lankaran@38.75,48.85;Miyaneh@37.42,47.72;Hamadan@34.8,48.51;Sanandaj@35.31,47.0;Bijar@35.87,47.6;Takab@36.4,47.11;Kermanshah@34.31,47.07;Khorramabad@33.49,48.36;Qazvin@36.27,50.0;Malayer@34.3,48.82;Borujerd@33.9,48.75;Kangavar@34.5,47.97;Astara@38.43,48.87;Meshgin@38.4,47.67;Arak@34.09,49.69;Bilasuvar@39.38,48.35;Rasht@37.28,49.58""")
# Coração: os uzbeques de Abdullah Khan tomam Herat em 1588 e Mexede em 1589; Abas I reconquista tudo em agosto de 1598
muda('afeg','1588-1597 uz: Herat;Qala-i-Naw;Shindand;Obeh;Kushk;Bala Murghab;Tulak;Chaghcharan;Farah;Delaram')
muda('afeg','1575-1594 p: Kandahar;Qalat;Spin Boldak;Lashkar Gah;Tarinkot;Musa Qala;Panjwayi')
muda('afeg','1575-1584 kb: Kabul;Ghazni;Jalalabad;Gardez;Khost;Bamiyan;Charikar;Sharana;Waras;Mehtar Lam;Asadabad Sul;Panjshir')
linha('khor','IR,TM',"""p 1575-1588, uz 1589-1597, p 1598-1599: Mashhad@36.3,59.6;Nishapur@36.21,58.8;Torbat-e Heydarieh@35.27,59.22;Torbat-e Jam@35.24,60.62;Sarakhs@36.54,61.16;Quchan@37.1,58.51;Kashmar@35.24,58.47;Taybad@34.74,60.78;Khaf@34.57,60.14;Sabzevar@36.21,57.68;Esfarayen@37.07,57.51;Bojnord@37.47,57.33;Gonabad@34.35,58.68
p 1575-1599: Damghan@36.17,54.34;Shahrud@36.42,54.97;Gorgan@36.84,54.43;Birjand@32.87,59.22;Tabas@33.6,56.93;Ferdows@34.02,58.17;Qaen@33.73,59.18;Nehbandan@31.54,60.04;Abbasabad@36.35,56.4;Jajarm@36.95,56.38""")
# Índia: Bengala dos Karrani (até julho de 1576) e dos Baro-Bhuyan, Orissa afegã (1580-1592), Caxemira dos Chak (até outubro de 1586), Sind dos Tarkhan (até 1592), Khandesh, Berar e Ahmadnagar
# cidades que ficavam com os mogóis por falta de linha própria: Umerkot dos sodhas até 1590, Nizamabad de Golconda, Adilabad dos gonds de Chanda (Berar mogol desde 1596), Malegaon de Baglana e Purulia dos chefes de Panchkot
muda('india','1575-1589 sod: Umerkot;Mithi;Islamkot;Chhachhro;Gadra\n1575-1599 gk: Nizamabad\n1575-1595 cnd: Adilabad\n1575-1599 bl: Malegaon\n1575-1599 cn: Purulia')
# Guiné: o primeiro forte, Cacheu, é de 1588
muda('ao','1575-1587 x: Bissau;Cacheu;Farim;Buba;Bolama')
muda('india',"""1575 kr: Dhaka;Pabna;Faridpur;Sylhet;Khulna;Barisal;Mymensingh;Jessore;Noakhali;Murshidabad;Rajshahi;Rangpur;Comilla;Dinajpur;Krishnanagar;Malda;Birbhum;Bogra;Midnapore;Burdwan;Bankura;Diamond Harbour;Calcutta
1575 kr: Cuttack;Puri;Balasore;Baripada;Kendrapara;Keonjhar;Dhenkanal;Bhadrak;Angul;Nayagarh
1580-1591 or: Cuttack;Puri;Balasore;Baripada;Kendrapara;Keonjhar;Dhenkanal;Bhadrak;Angul;Nayagarh
1575-1599 an: Ahmadnagar;Bid
1575-1595 an: Akola;Amravati;Ellichpur;Yavatmal;Buldhana;Nanded;Parbhani;Latur
1575-1599 kz: Burhanpur;Jalgaon;Dhule;Khandwa
1575-1585 kx: Srinagar;Baramulla;Anantnag;Muzaffarabad;Sopore;Kupwara
1575-1584 kb: Peshawar;Kohat;Charsadda;Nowshera;Mardan;Hangu;Bannu
1575-1591 sd: Thatta;Badin;Hyderabad do Sind;Mirpur Khas;Sehwan;Sanghar;Khipro
1575-1591 jn: Junagadh;Jamnagar;Porbandar;Dwarka;Rajkot
1583 gz: Ahmadabad;Baroda;Bharuch;Mehsana
1575-1578 vj: Guntur;Narasaraopet;Ongole""")
# Reino Koch: um só até a divisão de 1581
muda('assam','1575-1580 kc: Guwahati;Nalbari;Barpeta;Rangiya;Mangaldoi Oeste;Goalpara;Dhubri')
# Ceilão: Sitawaka domina a ilha de 1582 a 1590 (Kandy retomada em 1591) e se desfaz em 1593
muda('ceilao',"""1575-1592 st: Ratnapura;Kegalle;Kurunegala;Balangoda;Hambantota;Kalutara;Gampaha;Horana;Matara;Akuressa;Chilaw;Puttalam;Negombo
1582-1590 st: Kandy;Badulla;Matale;Nuwara Eliya;Dambulla;Monaragala;Mahiyangana;Wellawaya;Bibile;Ampara Oeste;Tissamaharama""")
# Badakhshan dos timúridas até a conquista uzbeque de 1584
linha('badk','AF,TJ',"""bd 1575-1583, uz 1584-1599: Fayzabad@37.12,70.58;Taloqan@36.74,69.53;Kunduz@36.73,68.86;Jurm@36.86,70.83;Khost wa Fereng@36.1,69.6;Rustaq@37.13,69.83;Kulob@37.91,69.78;Baghlan@36.13,68.7
uz 1575-1599: Balkh@36.76,66.9;Mazar-i-Sharif@36.71,67.11;Khulm@36.7,67.7;Aybak@36.26,68.02;Maymana@35.92,64.78;Sheberghan@36.67,65.75;Andkhoy@36.95,65.12;Hisar@38.53,68.57;Bokhtar@37.84,68.78;Termez Leste@37.3,67.9""")
# Java: Pajajaran até 1579; Pajang até 1587; o leste do interior só com Mataram em 1590-1591
muda('java',"""1575-1578 sn: Tasikmalaya;Garut;Bandung;Sukabumi;Karawang;Cianjur;Pangandaran Norte;Pelabuhan Ratu;Bogor
1579-1599 b: Bogor
1575-1586 pj: Yogyakarta;Sragen;Magetan;Wonogiri;Wonosari;Surakarta;Blora;Cilacap;Purwokerto;Salatiga;Purworejo;Magelang;Pacitan Leste;Pekalongan;Tegal;Bojonegoro;Madiun;Ponorogo;Kediri;Tulungagung;Kudus;Semarang
1587-1590 sb: Magetan;Madiun;Ponorogo;Kediri;Tulungagung;Pacitan Leste;Bojonegoro""")
# Vietnã: os Mạc em Thăng Long até 1592; Nguyễn Hoàng governava o sul em nome dos Lê até 1600
muda('vietna',"""1575-1591 mq: Hanói;Hải Phòng;Lạng Sơn;Lào Cai;Hà Giang;Móng Cái;Thái Nguyên;Bắc Ninh;Sơn La;Điện Biên;Hòa Bình;Nam Định;Ninh Bình;Cao Bằng
1575-1599 tr: Đồng Hới;Quảng Trị;Huế;Đà Nẵng;Hội An;Tam Kỳ;Quảng Ngãi;Quy Nhơn;Phù Mỹ""")
# Birmânia: o império de Bayinnaung e o seu desmanche em 1593-1599
linha('birm','MM,TH',"""to 1575-1596, av 1597-1599: Ava@21.86,95.98;Mandalay@21.98,96.08;Shwebo@22.57,95.7;Monywa@22.11,95.14;Myingyan@21.46,95.39;Pakokku@21.33,95.08;Yamethin@20.43,96.14;Meiktila@20.88,95.86;Katha@24.18,96.33;Bhamo@24.25,97.23;Kalay@23.18,94.05;Myitkyina@25.38,97.4;Salin@20.58,94.66;Gangaw@22.17,94.14;Homalin@24.87,94.91
to 1575-1594, pr 1595-1599: Pyay@18.82,95.22;Thayetmyo@19.32,95.18;Magway@20.15,94.93;Hinthada@17.65,95.46
to 1575-1596, tg 1597-1599: Toungoo@18.94,96.43;Pyinmana@19.74,96.2;Nyaunglebin@17.95,96.72
to 1575-1598, tg 1599: Bago@17.34,96.48;Pathein@16.78,94.73;Maubin@16.73,95.65
to 1575-1598, mk 1599: Thanlyin@16.77,96.25;Yangon@16.8,96.15
to 1575-1593, si 1594-1599: Mottama@16.53,97.6;Mawlamyine@16.49,97.63;Ye@15.25,97.85;Thaton@16.92,97.37;Hpa-An@16.89,97.63
to 1575-1592, si 1593-1599: Dawei@14.08,98.19;Myeik@12.44,98.61;Tanintharyi@12.09,99.01""")
# Império Songhai até a batalha de Tondibi (março de 1591)
muda('ao','1575-1590 son: Tombouctou;Goundam;Gao;Ansongo;Bourem;Gourma-Rharous;Niafunké;Hombori;Djénné;Ténenkou;Mopti;Tillabéri;Niamey;Say;Gaya;Ayorou;Malanville;Bandiagara')
muda('ao','1575-1583 son: Terhazza')
muda('ceilao','1575-1587 st: Galle')
# Marrocos: um só reino
tudo('mar','fz','1575-1599 m')
# Chile antes do desastre de Curalaba (dezembro de 1598): as sete cidades do sul
muda('wall','1575-1598 cl: Angol;Cañete;Carahue;Nueva Imperial;Toltén;Lebu')
# Angola: Luanda desde fevereiro de 1576, Massangano desde 1583
muda('ac',"""1575 kgo: Luanda
1575-1582 kgo: Caxito
1575-1582 nd: Dondo
1575-1599 nd: N'dalatando
1575-1599 x: Porto Amboim""")
# Congo de antes dos reinos mais novos: Lunda e Kuba só no século XVII
tudo('ac','lun','1575-1599 x'); tudo('ac','kub','1575-1599 x')
# Rio da Prata: Santa Fé (1573) e Buenos Aires (junho de 1580)
# Oeste da Etiópia: os boranas (oromos) tomaram a região do Gibe entre 1578 e 1586; Ennarea resistiu até cerca de 1710
muda('ch','1575-1585 x: Nekemte;Shambu')
muda('ch','1575-1585 eth: Adis Abeba;Ambo;Welkite')   # Xoa: só incursões até 1574; perdida no tempo da luba Birmajé (1578-1586)
muda('ch','1575-1599 x: Gimbi;Dembidolo;Gore;Bedele')
muda('ch','1575-1599 enn: Jimma')
linha('ch','ET','enn 1575-1599: Limmu Genet@8.08,36.95;Atnago@8.25,36.9')
muda('hung','1575-1592 a: Várpalota')
# Iêmen: os filhos de al-Mutahhar nas fortalezas do norte até a conquista de Hasan Paxá (1583-1585)
linha('iem','YEM,SAU',"""z 1575-1582, o 1583-1599: Saada@16.94,43.76
z 1575-1584, o 1585-1599: Amran@15.66,43.94;Hajjah@15.69,43.6;Thula@15.57,43.9;Khamir@15.99,43.95
o 1575-1599: Kawkaban@15.5,43.88;Sanaa@15.35,44.2;Dhamar@14.54,44.4;Rada@14.41,44.84;Manakhah@15.07,43.74;Zabid@14.2,43.32;Hodeidah@14.8,42.95;Bayt al-Faqih@14.52,43.32;Luhayyah@15.7,42.7;Harad@16.4,43.06;Jizan@16.89,42.55;Marib@15.46,45.32""")
muda('puel','1575-1579 p: Buenos Aires')
muda('puel','1575-1593 p: San Luis')
# Golfo Pérsico, Sudão e Chifre: sem mudança de cidade
# Sibéria: Tiumen (1586), Tobolsk (1587), Tara, Surgut (1594), Obdorsk (1595), Narym (1596-1598); antes, o canato de Kuchum
linha('sib','RU',"""kc 1575-1585, r 1586-1599: Tyumen@57.15,65.53
kc 1575-1586, r 1587-1599: Tobolsk@58.2,68.25
kc 1575-1593, r 1594-1599: Tara@56.9,74.37
kc 1575-1597, r 1598-1599: Ishim@56.11,69.49;Omsk@54.99,73.37;Tyukalinsk@55.87,72.2;Kurgan@55.44,65.34
n 1575-1592, r 1593-1599: Beryozovo@63.93,65.05
n 1575-1593, r 1594-1599: Surgut@61.25,73.4;Khanty-Mansiysk@61.0,69.0
n 1575-1594, r 1595-1599: Salekhard@66.53,66.6
n 1575-1597, r 1598-1599: Narym@58.92,81.6;Kolpashevo@58.31,82.9;Strezhevoy@60.73,77.6;Verkhoturye@58.86,60.8
n 1575-1599: Mangazeya@66.69,82.25;Tazovsky@67.47,78.7;Bely Yar@58.45,85.0;Tomsk@56.5,84.97;Kuznetsk@53.76,87.1;Achinsk@56.27,90.5;Novosibirsk@55.03,82.92;Mariinsk@56.21,87.75;Turukhansk@65.79,87.96;Norilsk@69.35,88.2;Dudinka@69.4,86.18;Yeniseysk@58.45,92.18;Krasnoyarsk@56.01,92.87;Boguchany@58.38,97.45;Bratsk@56.15,101.63;Ust-Kut@56.8,105.8;Kirensk@57.78,108.1;Yakutsk@62.03,129.73;Vilyuysk@63.75,121.63;Olyokminsk@60.37,120.42;Khatanga@71.98,102.5;Tura@64.28,100.22;Zhigansk@66.77,123.37;Verkhoyansk@67.55,133.39;Okhotsk@59.36,143.24;Magadan@59.56,150.8;Aldan@58.61,125.4;Novy Urengoy@66.08,76.68;Noyabrsk@63.2,75.45""")
# Países Baixos, ano a ano. e: governo espanhol; r: Estados Gerais em revolta (Holanda e Zelândia até 1576); c: Cambrai de Anjou e Balagny
linha('paba','NL,BE,FR,DE,LU',"""r 1575-1599: Den Haag@52.08,4.31;Leiden@52.16,4.49;Delft@52.01,4.36;Rotterdam@51.92,4.48;Gouda@52.01,4.71;Dordrecht@51.81,4.67;Alkmaar@52.63,4.75;Hoorn@52.64,5.06;Enkhuizen@52.7,5.29;Den Helder@52.95,4.76;Middelburg@51.5,3.61;Vlissingen@51.44,3.57;Woerden@52.09,4.88;Buren@51.91,5.33;Zaltbommel@51.81,5.25;Gorinchem@51.83,4.97;Brielle@51.9,4.16;Zijpe@51.65,4.1;Medemblik@52.77,5.1;Hellevoetsluis@51.83,4.13
r 1575, r 1576-1599: Zierikzee@51.65,3.92
e 1575-1576, r 1577-1599: Haarlem@52.38,4.64;Oudewater@52.02,4.87;Schoonhoven@51.95,4.85;Tholen@51.53,4.22;Goes@51.5,3.89;Naarden@52.3,5.16
e 1575-1577, r 1578-1599: Amsterdam@52.37,4.9;Weesp@52.31,5.04
e 1575, r 1576-1599: Utrecht@52.09,5.12;Amersfoort@52.16,5.39;Arnhem@51.98,5.91;Harderwijk@52.34,5.62;Tiel@51.89,5.43;Wageningen@51.97,5.67;Leeuwarden@53.2,5.79;Sneek@53.03,5.66;Harlingen@53.17,5.42;Heerenveen@52.96,5.92;Dokkum@53.33,6.0;Zwolle@52.51,6.09;Heusden@51.73,5.14;Oostende@51.22,2.92;Apeldoorn@52.21,5.96
e 1575-1577, r 1578-1599: Kampen@52.56,5.91
e 1575-1577, r 1578-1586, e 1587-1590, r 1591-1599: Deventer@52.25,6.16
e 1575, r 1576-1582, e 1583-1590, r 1591-1599: Zutphen@52.14,6.2
e 1575, r 1576-1584, e 1585, r 1586-1599: Doesburg@52.01,6.13
e 1575, r 1576-1584, e 1585-1590, r 1591-1599: Nijmegen@51.84,5.86
e 1575, r 1576-1579, e 1580-1593, r 1594-1599: Groningen@53.22,6.57;Winschoten@53.14,7.04;Assen@52.99,6.56;Appingedam Sul@53.28,6.86
e 1575, r 1576-1579, e 1580-1591, r 1592-1599: Coevorden@52.66,6.74;Emmen@52.78,6.9;Hoogeveen@52.72,6.48
e 1575, r 1576-1581, e 1582-1591, r 1592-1599: Steenwijk@52.79,6.12;Meppel@52.7,6.19
e 1575, r 1576-1579, e 1580-1596, r 1597-1599: Oldenzaal@52.31,6.93;Enschede@52.22,6.89;Ootmarsum@52.41,6.9;Almelo@52.36,6.66;Groenlo@52.04,6.62;Winterswijk@51.97,6.72;Bredevoort@51.94,6.62;Lingen@52.52,7.32
e 1575, r 1576-1585, e 1586-1599: Grave@51.76,5.74;Venlo@51.37,6.17
e 1575, r 1576-1586, e 1587-1599: Geldern@51.52,6.32
e 1575-1599: Roermond@51.19,5.99;Weert@51.25,5.71;Luxembourg@49.61,6.13;Bastogne@50.0,5.72;Arlon@49.68,5.82;Thionville@49.36,6.17;Echternach@49.81,6.42;Marche@50.23,5.34;Bitburg@49.97,6.52
e 1575-1576, r 1577-1578, e 1579-1599: 's-Hertogenbosch@51.69,5.3;Oss@51.77,5.52
e 1575-1576, r 1577-1579, e 1580-1599: Eindhoven@51.44,5.48;Helmond@51.48,5.66
e 1575-1576, r 1577-1580, e 1581-1589, r 1590-1599: Breda@51.59,4.78
e 1575-1576, r 1577-1582, e 1583-1589, r 1590-1599: Steenbergen@51.58,4.32;Roosendaal@51.53,4.46
e 1575-1576, r 1577-1599: Bergen op Zoom@51.49,4.29
r 1575-1588, e 1589-1592, r 1593-1599: Geertruidenberg@51.7,4.86
e 1575-1576, r 1577-1584, e 1585-1599: Antwerpen@51.22,4.4
e 1575, r 1576-1584, e 1585-1599: Brussel@50.85,4.35
e 1575, r 1576-1578, e 1579, r 1580-1584, e 1585-1599: Mechelen@51.03,4.48
e 1575, r 1576-1583, e 1584-1599: Gent@51.05,3.72;Brugge@51.21,3.22;Ieper@50.85,2.89;Dendermonde@51.03,4.1;Aalst@50.94,4.04;Vilvoorde@50.93,4.43;Eeklo@51.19,3.56
e 1575, r 1576-1586, e 1587-1599: Sluis@51.31,3.39
e 1575, r 1576-1582, e 1583-1585, r 1586-1599: Axel@51.27,3.91;Terneuzen@51.34,3.83
e 1575, r 1576-1582, e 1583-1590, r 1591-1595, e 1596-1599: Hulst@51.28,4.05
e 1575, r 1576-1582, e 1583-1599: Dunkerque@51.03,2.38;Nieuwpoort@51.13,2.75;Veurne@51.07,2.66;Diksmuide@51.03,2.86;Bergues@50.97,2.43;Herentals@51.18,4.83;Turnhout@51.32,4.95
e 1575, r 1576-1581, e 1582-1599: Oudenaarde@50.85,3.6;Ninove@50.83,4.02;Geraardsbergen@50.77,3.88
e 1575-1576, r 1577-1581, e 1582-1599: Lier@51.13,4.57
e 1575, r 1576-1580, e 1581-1599: Tournai@50.61,3.39
e 1575, r 1576-1579, e 1580-1599: Kortrijk@50.83,3.26;Bouchain@50.28,3.31
e 1575, r 1576-1577, e 1578, r 1579-1582, e 1583-1599: Diest@50.98,5.05
e 1575, r 1576-1577, e 1578-1599: Leuven@50.88,4.7;Tienen@50.81,4.94;Nivelles@50.6,4.33;Philippeville@50.2,4.54;Binche@50.41,4.17;Aarschot@50.99,4.83;Limbourg@50.61,5.94;Beaumont@50.24,4.24;Soignies@50.58,4.07;Chimay@50.05,4.32;Gembloux@50.56,4.69;Wavre@50.72,4.6
e 1575, r 1576, e 1577-1599: Namur@50.47,4.87
e 1575, r 1576-1578, e 1579-1599: Mons@50.45,3.95;Ath@50.63,3.78;Lille@50.63,3.06;Douai@50.37,3.08;Valenciennes@50.36,3.52;Arras@50.29,2.78;Saint-Omer@50.75,2.25;Béthune@50.53,2.64;Hesdin@50.37,2.04;Aire@50.64,2.4;Le Quesnoy@50.25,3.64;Avesnes@50.12,3.93;Maubeuge@50.28,3.97;Bapaume@50.1,2.85;Hazebrouck@50.72,2.54;Bailleul@50.74,2.73;Armentières@50.69,2.88
e 1575-1576, r 1577-1578, e 1579-1599: Maastricht@50.85,5.69
e 1575, r 1576-1580, c 1581-1594, e 1595-1599: Cambrai@50.18,3.24;Le Cateau@50.1,3.54""")
# França: Liga Católica (dezembro de 1588 a 1598), rei e praças espanholas de 1595-1598
linha('fra','FR',"""l 1589-1593, r 1594-1599: Paris@48.86,2.35;Rouen@49.44,1.1;Orléans@47.9,1.91;Bourges@47.08,2.4;Lyon@45.76,4.84;Troyes@48.3,4.08;Amiens@49.89,2.3;Reims@49.26,4.03;Laon@49.56,3.62;Poitiers@46.58,.34;Meaux@48.96,2.88;Sens@48.2,3.28;Auxerre@47.8,3.57;Beauvais@49.43,2.08;Abbeville@50.1,1.83;Le Havre@49.49,.11;Péronne@49.93,2.93;Riom@45.89,3.11;Agen@44.2,.62;Périgueux@45.18,.72;Aix@43.53,5.45;Lisieux@49.15,.23;Verneuil@48.74,.93;Morlaix@48.58,-3.83;Quimper@48.0,-4.1;Saint-Malo@48.65,-2.0;Mâcon@46.31,4.83;Montdidier@49.65,2.57;Château-Thierry@49.04,3.4;Bar-sur-Seine@48.11,4.37;Montargis@48.0,2.73;Villefranche@45.99,4.72;Pithiviers@48.17,2.25
l 1589-1594, r 1595-1599: Dijon@47.32,5.04;Beaune@47.02,4.84;Autun@46.95,4.3;Vienne@45.52,4.88;Semur@47.49,4.33;Châtillon@47.86,4.57
l 1589-1595, r 1596-1599: Toulouse@43.6,1.44;Soissons@49.38,3.32;Marseille@43.3,5.37;Chalon@46.78,4.85;Narbonne@43.18,3.0;Carcassonne@43.21,2.35;Albi@43.93,2.15;Rodez@44.35,2.57;La Fère@49.66,3.37;Seurre@47.0,5.15;Castelnaudary@43.32,1.95;Gaillac@43.9,1.9
l 1589-1597, r 1598-1599: Nantes@47.22,-1.55;Vannes@47.66,-2.76;Dinan@48.45,-2.05;Fougères@48.35,-1.2;Redon@47.65,-2.08;Lamballe@48.47,-2.52;Ancenis@47.37,-1.18;Rochefort-sur-Loire@47.36,-.66;Pontivy@48.07,-2.96;Châteaubriant@47.72,-1.38
l 1589-1589, r 1590-1599: Falaise@48.89,-.2;Melun@48.54,2.66;Vernon@49.09,1.48;Mantes@48.99,1.72;Honfleur@49.42,.23;Corbeil@48.61,2.47;Saint-Denis@48.94,2.36
l 1589-1590, r 1591-1599: Chartres@48.44,1.49
l 1589, r 1590-1599: Grenoble Norte@45.35,5.5
l 1589-1590, r 1591-1599: Noyon@49.58,3.0
l 1589-1592, r 1593-1599: Dreux@48.74,1.37
r 1589-1599: Tours@47.39,.69;Blois@47.59,1.33;Angers@47.47,-.55;Rennes@48.11,-1.68;Brest@48.39,-4.49;Vitré@48.12,-1.21;Caen@49.18,-.37;Dieppe@49.92,1.08;Alençon@48.43,.09;Le Mans@48.0,.2;Laval@48.07,-.77;Saint-Lô@49.12,-1.09;Cherbourg@49.64,-1.62;Évreux@49.02,1.15;Compiègne@49.42,2.83;Senlis@49.21,2.58;Châlons@48.96,4.36;Langres@47.86,5.33;Sedan Sul@49.4,4.9;Metz@49.12,6.18;Verdun@49.16,5.39;Vitry@48.72,4.59;Saint-Dizier@48.64,4.95;Chaumont@48.11,5.14;Tonnerre@47.86,3.97;Clamecy@47.46,3.52;Nevers@46.99,3.16;Moulins@46.57,3.33;Clermont@45.78,3.08;Issoire@45.54,3.25;Aurillac@44.93,2.44;Limoges@45.83,1.26;Bordeaux@44.84,-.58;Bergerac@44.85,.48;Angoulême@45.65,.16;Saintes@45.75,-.63;La Rochelle@46.16,-1.15;Niort@46.32,-.46;Fontenay@46.47,-.81;Saumur@47.26,-.08;Loudun@47.01,.08;Châtellerault@46.82,.55;Châteauroux@46.81,1.69;Issoudun@46.95,1.99;Cahors@44.45,1.44;Montauban@44.02,1.36;Castres@43.61,2.24;Millau@44.1,3.08;Mende@44.52,3.5;Nîmes@43.84,4.36;Montpellier@43.61,3.88;Béziers@43.34,3.22;Privas@44.73,4.6;Valence@44.93,4.89;Die@44.75,5.37;Gap@44.56,6.08;Grenoble@45.19,5.72;Embrun@44.56,6.5;Sisteron@44.2,5.94;Tarascon@43.8,4.66;Toulon@43.12,5.93;Pau@43.3,-.37;Bayonne@43.49,-1.48;Mont-de-Marsan@43.89,-.5;Auch@43.65,.59;Foix@42.97,1.61;Tarbes@43.23,.08;Nérac@44.14,.34;Boulogne@50.73,1.61;Montreuil@50.46,1.76;Calais Sul@50.7,1.9;Saint-Quentin@49.85,3.29;Vervins@49.84,3.9;Romorantin@47.36,1.74;Gien@47.69,2.63;Sancerre@47.33,2.84;Montbrison@45.61,4.07;Le Puy Norte@45.3,3.9;Guingamp@48.56,-3.15;Ploërmel@47.93,-2.4;Granville@48.84,-1.6""")
# Japão: quem tinha cada província em 31/12
linha('jap','JP',"""od 1575-1581, hs 1582-1589: Kyoto@35.01,135.77;Otsu@35.0,135.86;Nara@34.69,135.83;Tsu@34.73,136.51;Takayama@36.14,137.25;Ise@34.49,136.71;Hikone@35.27,136.26;Tsuruga@35.65,136.06;Nagahama@35.38,136.27;Amagasaki@34.73,135.41
od 1575-1583, hs 1584-1589: Nagoya@35.18,136.9;Gifu@35.42,136.76
ik 1575-1579, od 1580-1581, hs 1582-1589: Osaka@34.69,135.51
od 1575-1581, sb 1582, hs 1583-1589: Fukui@36.06,136.22
ik 1575-1579, od 1580-1581, sb 1582, hs 1583-1589: Kanazawa@36.56,136.66;Komatsu@36.4,136.45
x 1575-1576, us 1577-1580, od 1581, sb 1582, hs 1583-1589: Nanao@37.04,136.96;Wajima@37.39,136.9
us 1575-1580, od 1581, sb 1582-1584, hs 1585-1589: Toyama@36.7,137.21;Takaoka@36.75,137.02
x 1575-1578, od 1579-1581, hs 1582-1589: Fukuchiyama@35.3,135.13;Miyazu@35.54,135.2;Kameoka@35.01,135.57
od 1575-1577, x 1578, od 1579-1581, hs 1582-1589: Itami@34.78,135.4
x 1575-1576, od 1577-1581, hs 1582-1589: Himeji@34.82,134.69
x 1575-1579, od 1580-1581, hs 1582-1589: Toyooka@35.54,134.82;Miki@34.8,134.99;Okayama@34.66,133.92;Tsuyama@35.06,134.0
mo 1575-1580, od 1581, hs 1582-1589: Tottori@35.5,134.24
mo 1575-1589: Yonago@35.43,133.33;Matsue@35.47,133.05;Hiroshima@34.39,132.46;Fukuyama@34.49,133.36;Yamaguchi@34.19,131.47;Shimonoseki@33.95,130.94;Hagi@34.4,131.4;Hamada@34.9,132.08;Izumo@35.37,132.75
x 1575-1584, hs 1585-1589: Wakayama@34.23,135.17;Tanabe@33.73,135.38;Shingu@33.72,135.99;Owase@34.07,136.19
tg 1575-1589: Okazaki@34.95,137.17;Toyohashi@34.77,137.39;Hamamatsu@34.71,137.73;Kakegawa@34.77,138.01
tk 1575-1581, tg 1582-1589: Shizuoka@34.98,138.38;Kofu@35.66,138.57;Iida@35.51,137.82;Suwa@36.04,138.11;Matsumoto@36.24,137.97;Minobu@35.47,138.44;Saku@36.25,138.48;Kiso@35.84,137.69
tk 1575-1581, us 1582-1589: Nagano@36.65,138.19
us 1575-1577, tk 1578-1581, us 1582-1589: Iiyama@36.85,138.37
tk 1575-1581, ho 1582-1589: Takasaki@36.32,139.0
us 1575-1578, tk 1579-1581, ho 1582-1589: Maebashi@36.39,139.06
us 1575-1577, ho 1578-1579, tk 1580-1581, ho 1582-1589: Numata@36.65,139.04
us 1575-1589: Joetsu@37.15,138.24;Nagaoka@37.45,138.85;Kashiwazaki@37.37,138.56;Murakami@38.22,139.48;Itoigawa@37.04,137.86
us 1575-1580, x 1581-1586, us 1587-1589: Shibata@37.95,139.33;Niigata@37.92,139.04
x 1575-1588, us 1589: Sado@38.02,138.37
ho 1575-1589: Odawara@35.26,139.15;Tokyo@35.69,139.69;Kawagoe@35.93,139.49;Hachioji@35.66,139.33;Mishima@35.12,138.92;Yokosuka@35.28,139.67;Chiba@35.6,140.12;Sakura@35.72,140.22;Kumagaya@36.15,139.39;Shimoda@34.68,138.95
x 1575-1589: Tateyama@34.99,139.86;Kisarazu Sul@35.2,139.95;Mito@36.37,140.47;Tsuchiura@36.08,140.2;Hitachi@36.6,140.65;Utsunomiya@36.56,139.88;Nikko@36.75,139.6;Iwaki@37.05,140.89;Soma@37.8,140.92;Yamagata@38.26,140.34;Sakata@38.92,139.84;Shinjo@38.76,140.3;Akita@39.72,140.1;Yokote@39.31,140.55;Noshiro@40.21,140.03;Hirosaki@40.6,140.47;Aomori@40.82,140.74;Hachinohe@40.51,141.49;Morioka@39.7,141.15;Miyako@39.64,141.95;Mutsu@41.29,141.18;Osaki@38.58,140.96;Ichinoseki@38.93,141.13;Ishinomaki@38.43,141.3
da 1575-1589: Yonezawa@37.92,140.12;Sendai@38.27,140.87;Shiroishi@38.0,140.62
x 1575-1585, da 1586-1589: Nihonmatsu@37.58,140.43
x 1575-1588, da 1589: Aizuwakamatsu@37.49,139.93;Koriyama@37.4,140.36;Sukagawa@37.29,140.37;Kitakata@37.65,139.87
ch 1575-1584, hs 1585-1589: Kochi@33.56,133.53;Nakamura@32.99,132.93;Aki@33.5,133.9
my 1575-1581, ch 1582-1584, hs 1585-1589: Tokushima@34.07,134.55;Miyoshi@34.03,133.81
my 1575-1583, ch 1584, hs 1585-1589: Takamatsu@34.34,134.05;Marugame@34.29,133.8
x 1575-1584, hs 1585-1589: Matsuyama@33.84,132.77;Uwajima@33.22,132.56;Imabari@34.07,133.0
x 1575-1576, sh 1577-1586, hs 1587-1589: Miyazaki@31.91,131.42;Saito@32.11,131.4;Nichinan@31.6,131.38
x 1575-1577, sh 1578-1586, hs 1587-1589: Nobeoka@32.58,131.66
sh 1575-1589: Kagoshima@31.6,130.56;Kirishima@31.74,130.76;Kanoya@31.38,130.85;Satsumasendai@31.81,130.3;Makurazaki@31.27,130.3
x 1575-1580, sh 1581-1586, hs 1587-1589: Hitoyoshi@32.21,130.76;Yatsushiro@32.5,130.6
ot 1575-1583, sh 1584-1586, hs 1587-1589: Kumamoto@32.8,130.71;Aso@32.95,131.12
ot 1575-1586, hs 1587-1589: Oita@33.24,131.61;Nakatsu@33.6,131.19;Hita@33.32,130.94;Saiki@32.96,131.9;Kitakyushu@33.88,130.88;Usuki@33.12,131.8;Takeda Bungo@32.97,131.4
ot 1575-1579, ry 1580-1583, ot 1584-1585, sh 1586, hs 1587-1589: Fukuoka@33.59,130.4;Kurume@33.32,130.51
ry 1575-1586, hs 1587-1589: Saga@33.25,130.3;Karatsu@33.45,129.97;Imari@33.26,129.88
x 1575-1586, hs 1587-1589: Nagasaki@32.75,129.88;Hirado@33.37,129.55;Shimabara@32.79,130.37""")
# Coreia: a ocupação japonesa de 1592 (até Pyongyang e Hamgyong), as fortalezas do sul em 1593-1596 e a segunda campanha em 1597
linha('cor','KR,KP',"""j 1592-1597: Busan@35.1,129.04;Gimhae@35.23,128.88;Ungcheon@35.1,128.75;Geoje Norte@34.98,128.7;Seosaengpo@35.34,129.33
j 1592, k 1593-1596, j 1597: Yangsan@35.34,129.04;Changwon@35.23,128.6;Ulsan@35.55,129.32
j 1592, k 1593-1597: Miryang@35.49,128.75;Daegu@35.87,128.6;Gimcheon@36.14,128.11;Sangju@36.41,128.16;Mungyeong@36.59,128.19;Chungju@36.99,127.93;Wonju@37.34,127.92;Yeoju@37.3,127.64;Seoul@37.57,126.98;Suwon@37.27,127.01;Kaesong@37.97,126.55;Haeju Norte@38.4,125.8;Pyongyang@39.03,125.75;Chunghwa@38.86,125.8;Sariwon@38.51,125.76;Wonsan@39.15,127.44;Hamhung@39.91,127.54;Kilju@40.96,129.33;Pukchong@40.24,128.31;Chuncheon@37.88,127.73;Cheorwon@38.15,127.31;Kumhwa@38.29,127.45;Anbyon@39.04,127.52;Tanchon@40.46,128.91
k 1592-1596, j 1597: Suncheon Costa@34.92,127.55;Sacheon@35.0,128.07;Namhae@34.84,127.89;Goseong@34.97,128.32
k 1592-1597: Jinju@35.19,128.08;Hapcheon@35.57,128.17;Goryeong@35.73,128.26;Geochang@35.69,127.91;Gyeongju@35.86,129.21;Yeongcheon@35.97,128.94;Andong@36.57,128.73;Pohang@36.02,129.34;Uljin@36.99,129.4;Gangneung@37.75,128.88;Samcheok@37.45,129.17;Cheongju@36.64,127.49;Gongju@36.46,127.12;Hongseong@36.6,126.66;Asan@36.79,127.0;Jeonju@35.82,127.15;Namwon@35.42,127.39;Gwangju@35.16,126.85;Naju@35.02,126.71;Mokpo@34.81,126.39;Haenam@34.57,126.6;Yeosu@34.75,127.66;Hansan@34.79,128.47;Suncheon Norte@35.05,127.45;Yeonan@37.91,126.16;Haeju@38.04,125.71;Ongjin@37.93,125.36;Sunan@39.2,125.7;Anju@39.62,125.66;Uiju@40.2,124.53;Chongju@39.69,125.21;Kanggye@40.97,126.59;Kusong@39.98,125.25;Kyongsong@41.59,129.6;Hoeryong@42.44,129.75;Hyesan@41.4,128.18;Ganghwa@37.75,126.49;Incheon@37.46,126.7""")
# Grande Chichimeca: terra dos povos em guerra com a Nova Espanha até a paz de 1590; cidades, minas e presídios espanhóis em volta
linha('chich','MX',"""e 1575-1589: Zacatecas@22.77,-102.58;Fresnillo@23.17,-102.87;Sombrerete@23.63,-103.64;Durango@24.02,-104.67;Nombre de Dios@23.85,-104.24;Aguascalientes@21.88,-102.29;Guanajuato@21.02,-101.26;San Miguel@20.91,-100.74;San Felipe@21.48,-101.21;Celaya@20.52,-100.81;Querétaro@20.59,-100.39;Guadalajara Norte@20.9,-103.3;Lagos@21.36,-101.93;Pánuco@22.05,-98.18;Valles@21.99,-99.01;Jalpan@21.22,-99.47;Pachuca Norte@20.5,-98.8;Jerez@22.65,-102.99;Tampico@22.25,-97.87;Colotlán@22.11,-103.27
cc 1575, e 1576-1589: León@21.12,-101.68
cc 1575-1576, e 1577-1589: Saltillo@25.42,-101.0
cc 1575-1589: San Luis Potosí@22.15,-100.98;Matehuala@23.65,-100.64;Cedral@23.81,-100.73;Río Verde@21.93,-99.99;Salinas@22.63,-101.71;Doctor Arroyo@23.67,-100.18;Tula@23.0,-99.72;Ciudad Victoria@23.74,-99.15;Linares@24.86,-99.57;Monterrey@25.67,-100.31;Monclova@26.9,-101.42;Torreón@25.54,-103.42;Parras@25.44,-102.18;Cuencamé@24.87,-103.7;Concepción del Oro Leste@24.6,-100.9;Ojuelos@21.87,-101.59;Villa de Reyes@21.8,-100.93;San Luis de la Paz@21.3,-100.52;Múzquiz@27.88,-101.52;Nuevo Laredo@27.48,-99.52;Reynosa@26.08,-98.28;San Fernando@24.85,-98.16;Soto la Marina@23.77,-98.21;Cuatrociénegas@26.98,-102.07;Ocampo@27.31,-102.4;Miquihuana@23.57,-99.77""")
# Mali: o mansa ainda reinava em Kangaba; a derrota diante de Djenné (1599) desfaz o que restava
muda('ao','1575-1599 mal: Siguiri;Kankan;Kouroussa;Kita;Bamako;Kati;Bissandougou')
tudo('basra','af','1575-1595 o')
o=open('pontos49.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 1575-1599 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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
