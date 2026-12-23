"""Monta pontos51.txt: parte de quem mandava em cada cidade em 1550 (base1550.txt, tirado de ../bloco1550/pontos50.txt), troca a facção
nas que mudaram de mão em 1525-1549 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections,pickle,cidade
from shapely.geometry import Point
Y0,Y1=1525,1549
FORA={'cauc','birm','jap','chich','iem','tun','piem','vilc','basra'}   # refeitas abaixo
base=[]
for l in open('base1550.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 1550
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
    """'anos fac, anos fac' para todas as cidades da região que em 1550 eram da facção"""
    for r,cc,f,x in base:
        n=x.split('@')[0].split('#')[0]
        if r==reg and f==fac and (reg,n) not in TR:
            for p in txt.split(', '): an,g=p.split(); a,_,b=an.partition('-'); TR[reg,n].append((int(a),int(b or a),g))
# ---- o que era diferente de 1550
BEN='Murshidabad;Rajshahi;Rangpur;Comilla;Dinajpur;Krishnanagar;Malda;Birbhum;Bogra;Midnapore;Burdwan;Bankura;Diamond Harbour;Calcutta;Dhaka;Pabna;Faridpur;Sylhet;Khulna;Barisal;Mymensingh;Jessore;Noakhali'
BIH='Gaya;Patna;Sasaram;Muzaffarpur;Purnia;Bhagalpur;Darbhanga;Motihari;Chapra;Deoghar'
LES_='Benares;Mirzapur;Robertsganj;Jaunpur;Ghazipur;Gorakhpur;Azamgarh;Basti;Faizabad;Sultanpur;Pratapgarh;Allahabad'
DOA='Agra;Aligarh;Mathura;Bharatpur;Deeg;Bayana;Etawah;Farrukhabad;Mainpuri;Etah;Kanpur;Fatehpur;Lucknow;Gonda;Bahraich;Sitapur;Hardoi;Rae Bareli;Lakhimpur;Unnao;Balrampur;Nighasan;Bijnor;Bareilly;Budaun;Moradabad;Pilibhit;Shahjahanpur;Rampur'
DEL='Delhi;Panipat;Karnal;Gurgaon;Rewari;Rohtak;Jhajjar;Hansi;Hisar;Sirsa;Fatehabad;Meerut;Bulandshahr;Saharanpur;Muzaffarnagar;Patiala;Ambala;Ludhiana;Ferozepur;Nabha;Jind;Kaithal;Thanesar;Faridkot;Bathinda;Malerkotla;Moga;Mansa;Rupnagar;Chandigarh;Sangrur;Jagadhri;Fazilka;Palwal'
PUN='Amritsar;Tarn Taran;Chiniot;Sialkot;Pathankot;Sheikhupura;Gujrat;Sahiwal;Pakpattan;Jalandhar;Hoshiarpur;Batala;Gurdaspur;Kapurthala;Phagwara;Lahore;Gujranwala;Kasur;Jhelum;Rawalpindi;Chakwal;Gujar Khan;Multan;Khanewal;Muzaffargarh;Shujabad;Attock;Hasan Abdal;Bhakkar;Mianwali;Leiah;Haripur;Abbottabad;Mansehra;Dera Ghazi Khan;Dera Ismail Khan'
MAL='Indore;Ujjain;Bhopal;Hoshangabad;Guna;Mandsaur;Dhar;Ratlam;Rajgarh;Vidisha;Shivpuri'
BUN='Gwalior;Bhind;Morena;Jhansi;Datia;Jalaun;Tikamgarh'

# Lituânia e Moscóvia: Gomel russa até 1535 (retomada na guerra de 1534-1537); Sebezh, Velizh e Usvyaty: fortes russos de 1535-1536 em terra lituana, Velizh segue lituana na divisão de 1550
muda('les','1525-1534 c: Gomel\n1525-1534 l: Sebezh')
muda('les','1525 mz: Warszawa;Ciechanów;Ostrołęka;Łomża')   # Ducado da Masóvia até a morte de Janusz III (março de 1526)
# Hungria: o reino dos Jaguelões até 1526; João Zápolya e Fernando de Habsburgo; Buda otomana em agosto de 1541
HA='Tokaj;Lučenec Norte;Hnúšťa;Detva;Rožňava;Miskolc;Putnok;Nyíregyháza;Hajdúnánás;Komárno;Zalaegerszeg;Keszthely;Čakovec;Koprivnica;Križevci;Bjelovar;Karlovac;Ogulin;Otočac;Bratislava;Trnava;Banská Bystrica;Zvolen;Krupina;Trenčín;Topoľčany;Nitra;Levice;Hlohovec;Nové Zámky;Nitra Sul;Želiezovce;Nógrád;Pásztó Norte;Nagykanizsa;Győr;Pápa;Sisak;Petrinja;Bihać;Eger;Mezőkövesd;Cazin;Várpalota;Tata;Veszprém;Balassagyarmat;Szécsény;Virovitica;Szolnok;Tiszafüred;Karcag;Fiľakovo;Salgótarján;Lučenec Sul;Kaposvár;Kostajnica;Szigetvár;Barcs;Nagyatád;Csurgó;Marcali;Lengyeltóti Oeste'
LES='Szolnok;Tiszafüred;Karcag'; ORI='Lipova;Arad;Ineu;Șiria;Sebiș;Vršac;Oravița;Gyula;Békéscsaba;Orosháza;Sarkad;Timișoara;Oradea;Marghita;Berettyóújfalu;Salonta;Beiuș;Lugoj;Caransebeș;Hațeg;Deva;Brad;Debrecen;Mátészalka;Carei;Satu Mare'
muda('hung',"1525 h: "+';'.join(x for x in HA.split(';') if x not in LES.split(';'))+f""";Senj
1525 h: {LES}
1526-1540 z: {LES}
1525 h: {ORI}
1526 1529-1540 z: {ORI}
1527-1528 a: {ORI}
1541-1549 t: {ORI}
1525 h: Budapest;Pest;Gyöngyös;Hatvan;Cegléd;Kecskemét;Szeged;Hódmezővásárhely;Szentes;Dunaújváros;Kalocsa;Baja;Subotica;Sombor;Novi Sad;Vác;Visegrád;Pécs;Siklós;Dombóvár;Simontornya;Szekszárd;Mohács;Siófok Leste;Székesfehérvár
1526 1529-1540 z: Budapest;Pest;Gyöngyös;Hatvan;Cegléd;Kecskemét;Szeged;Hódmezővásárhely;Szentes;Dunaújváros;Kalocsa;Baja;Subotica;Sombor;Pécs;Siklós;Dombóvár;Simontornya;Szekszárd;Mohács;Siófok Leste
1527-1528 a: Budapest;Pest;Gyöngyös;Hatvan;Cegléd;Kecskemét;Szeged;Hódmezővásárhely;Szentes;Dunaújváros;Kalocsa;Baja;Subotica;Sombor;Vác;Visegrád;Pécs;Siklós;Dombóvár;Simontornya;Szekszárd;Mohács;Siófok Leste;Székesfehérvár
1541-1542 a: Gyöngyös;Hatvan;Szeged;Hódmezővásárhely;Szentes;Pécs;Siklós;Dombóvár;Simontornya;Szekszárd;Siófok Leste
1543 a: Gyöngyös;Hatvan
1526 1529-1539 z: Vác;Visegrád;Székesfehérvár
1540-1543 a: Vác;Visegrád
1540-1542 a: Székesfehérvár
1525 h: Esztergom;Štúrovo
1526 z: Esztergom;Štúrovo
1527-1542 a: Esztergom;Štúrovo
1525-1535 h: Osijek;Valpovo;Našice;Požega;Pakrac;Daruvar;Slavonski Brod;Nova Gradiška
1525-1526 h: Udbina;Gospić;Gračac;Korenica;Lički Osik;Obrovac;Karin
1525-1526 h: Jajce;Banja Luka;Prijedor;Bosanska Gradiška
1525-1536 h: Klis
1525 h: Deta;Reșița;Sânnicolau Mare
1526 1529-1549 z: Deta;Reșița;Sânnicolau Mare
1527-1528 a: Deta;Reșița;Sânnicolau Mare""".replace(';Novi Sad','').replace('Osijek;Valpovo;Našice;Požega','Osijek;Valpovo;Našice;Požega'))
TOR='Cluj;Dej;Bistrița;Târgu Mureș;Brașov;Sibiu;Făgăraș;Alba Iulia;Deva;Hațeg;Abrud;Zalău;Șimleu Silvaniei;Sighet;Khust;Tiachiv;Rakhiv;Borșa;Miercurea Ciuc;Gheorgheni;Sfântu Gheorghe;Debrecen;Lugoj;Oradea;Salonta;Beiuș;Marghita;Berettyóújfalu;Ineu;Arad;Lipova;Gyula;Békéscsaba;Szarvas;Timișoara;Făget;Reșița;Vršac;Zrenjanin;Kikinda;Satu Mare;Carei;Mátészalka;Mukachevo;Svaliava;Berehove;Baia Mare'
muda('tran',f"""1525 h: {TOR};Košice
1526 1529-1540 z: {TOR}
1527-1528 a: {TOR}
1526-1535 a: Košice
1536-1540 z: Košice
1525 h: Fiľakovo;Salgótarján;Gyöngyös;Szeged;Hatvan;Szolnok;Jászberény;Tiszafüred;Karcag;Rožňava;Sárospatak;Szerencs;Ónod;Miskolc;Michalovce;Trebišov;Nyíregyháza;Kisvárda;Moldava;Tokaj;Banská Bystrica;Zvolen;Martin;Žilina;Trenčín;Nitra;Levice;Krupina;Prievidza;Brezno Oeste;Ružomberok;Levoča;Kežmarok;Poprad;Liptovský Mikuláš;Prešov;Uzhhorod;Humenné;Bardejov;Stropkov;Bratislava;Eger;Mezőkövesd
1526 1529-1540 z: Gyöngyös;Hatvan;Szeged;Szolnok;Jászberény;Tiszafüred;Karcag
1527-1528 a: Gyöngyös;Hatvan;Szeged
1541-1543 a: Gyöngyös;Hatvan
1541-1542 a: Szeged""")
# Cáucaso: os xirvanxás até 1538; Shaki independente
linha('cauc','AZ,AM,IR,RU,GE',"""p 1525-1549: Tabriz@38.08,46.29;Marand@38.43,45.77;Maragheh@37.39,46.24;Ahar@38.47,47.07;Sarab@37.94,47.54;Khoy@38.55,44.95;Salmas@38.2,44.77;Urmia@37.55,45.07;Maku@39.29,44.5;Mahabad@36.76,45.72;Yerevan@40.18,44.51;Ejmiatsin@40.17,44.29;Gavar@40.36,45.12;Nakhchivan@39.21,45.41;Julfa@38.97,45.63;Ganja@40.68,46.36;Barda@40.37,47.13;Shusha@39.76,46.75;Kapan@39.2,46.4;Goris@39.51,46.34;Shamkir@40.83,46.02;Ijevan@40.88,45.15;Ardabil@38.25,48.29;Zanjan@36.68,48.5;Lankaran@38.75,48.85;Derbent@42.06,48.29
sv 1525-1537, p 1538-1549: Shamakhi@40.63,48.64;Baku@40.38,49.87;Quba@41.36,48.51;Samur@41.85,48.4;Salyan@39.6,48.98;Göyçay@40.65,47.74
sk 1525-1549: Shaki@41.2,47.19;Qabala@40.98,47.85;Zaqatala@41.63,46.64""")
# Afeganistão: Babur em Cabul e Kandahar; Kamran senhor de fato desde a queda de Humayun (1540)
muda('afeg','1525 bb_: Kandahar;Qalat;Spin Boldak;Lashkar Gah;Tarinkot;Musa Qala;Panjwayi;Kabul;Ghazni;Jalalabad;Gardez;Khost;Bamiyan;Charikar;Sharana;Waras;Mehtar Lam;Asadabad Sul;Panjshir\n1526-1539 mg: Kandahar;Qalat;Spin Boldak;Lashkar Gah;Tarinkot;Musa Qala;Panjwayi;Kabul;Ghazni;Jalalabad;Gardez;Khost;Bamiyan;Charikar;Sharana;Waras;Mehtar Lam;Asadabad Sul;Panjshir')
# Iraque: safávida até dezembro de 1534; Baçorá dos Al Mughamis até dezembro de 1546; Mossul otomana desde 1517
linha('basra','IQ',"""mu 1525-1545, o 1546-1549: Basra@30.51,47.81;Az Zubayr@30.39,47.7;Al-Qurnah@31.02,47.43;Al-Faw@29.98,48.47;Nasiriyah@31.05,46.26;Shatrah@31.41,46.17;Al-Rumaila@30.3,47.4;Al-Majar@31.57,47.17
pe 1525-1533, o 1534-1549: Baghdad@33.31,44.36;Kut@32.51,45.82;Ad Diwaniyah@31.99,44.93;Najaf@32.0,44.34;Karbala@32.62,44.02;Hillah@32.48,44.43;Badra@33.11,45.94;Ali al-Gharbi@32.46,46.69;Samarra@34.2,43.87;Amarah@31.84,47.14;Samawah@31.31,45.28;Al-Rumaitha@31.53,45.2;Kirkuk@35.47,44.39;Sulaymaniyah@35.56,45.43;Tikrit@34.61,43.68;Khanaqin@34.35,45.39
o 1525-1549: Mosul@36.34,43.13;Sinjar@36.32,41.86;Erbil@36.19,44.01;Zakho@37.14,42.69;Ana@34.37,41.99""")
# Índia
RJT='Guna;Mandsaur;Rajgarh;Vidisha;Shivpuri'; MAL1=';'.join(x for x in MAL.split(';') if x not in RJT.split(';'))
MUL='Multan;Khanewal;Muzaffargarh;Shujabad;Leiah;Dera Ghazi Khan'; PUN1=';'.join(x for x in PUN.split(';') if x not in MUL.split(';'))
TIR='Muzaffarpur;Darbhanga;Motihari'; PUR='Purnia'; BIH1=';'.join(x for x in BIH.split(';') if x not in (TIR+';'+PUR).split(';'))
BEO='Murshidabad;Malda;Birbhum;Rajshahi;Dinajpur'; BEN1=';'.join(x for x in BEN.split(';') if x not in BEO.split(';'))
GUC='Ahmadabad;Mehsana;Palanpur;Baroda;Bharuch;Surat;Dahod;Rajpipla;Surendranagar'
muda('india',f"""1525 ld: {DEL};{PUN1};{DOA};{LES_}
1526-1539 mg: {DEL};{PUN1};{DOA}
1526-1538 mg: {LES_}
1525 ld: {BUN}
1526-1541 mg: {BUN}
1525-1526 lg: {MUL}
1527-1529 sd: {MUL}
1530-1540 mg: {MUL}
1541-1542 lg: {MUL}
1525-1533 lo: {BIH1}
1534-1539 sk_: {BIH1}
1525 oi: {TIR}
1526-1537 hs: {TIR}
1538-1539 sk_: {TIR}
1525-1537 hs: {PUR}
1538-1539 sk_: {PUR}
1525-1537 hs: {BEN1};{BEO}
1538 mg: {BEO}
1538-1539 sk_: {BEN1}
1539 sk_: {BEO}
1539 sk_: {LES_}
1525-1530 mw_: {MAL1}
1525-1530 rj: {RJT}
1531-1534 gu: {MAL}
1535 mg: {MAL}
1536-1541 mw_: {MAL}
1535 mg: {GUC}
1525-1537 hs: Chittagong;Cox's Bazar
1525-1533 gu: Mumbai;Thane;Vasai Norte
1525-1529 vj: Raichur;Lingsugur""")
# Assam: o vale do Kopili dos dimasas (Cachar) até os ahoms tomarem Dimapur (1536)
muda('assam','1525-1535 kac: Nagaon')
# Ceilão: a partilha de Kotte entre três irmãos (1521); Raigama volta a Sitawaka com a morte de Raigam Bandara (1538)
muda('ceilao','1525-1537 rg: Horana;Kalutara')
# Java: os últimos anos de Majapahit em Daha (até 1527); Sunda Kelapa e Banten tomadas em 1527; o leste de Demak até a morte de Trenggana (1546)
muda('java',"""1525-1526 sn: Jakarta;Serang;Pandeglang;Rangkasbitung;Labuan;Malingping;Cilegon;Tangerang Oeste
1525-1526 mj: Kediri;Tulungagung;Malang;Madiun;Ponorogo;Magetan;Bojonegoro;Pasuruan;Probolinggo;Lumajang;Surabaya;Sidoarjo;Lamongan;Gresik;Sampang;Bangkalan;Sumenep;Tuban
1527-1545 dm: Kediri;Tulungagung;Tuban
1531-1545 dm: Surabaya;Sidoarjo;Lamongan;Gresik
1535-1545 dm: Pasuruan""")
# Birmânia: Ava até março de 1527; Pegu cai em 1538-1539, Martaban em 1541, Prome em 1542, Pagan em 1544
linha('birm','MM,TH',"""ra 1525-1526, av 1527-1549: Ava@21.86,95.98;Mandalay@21.98,96.08;Shwebo@22.57,95.7;Monywa@22.11,95.14;Myingyan@21.46,95.39;Yamethin@20.43,96.14;Meiktila@20.88,95.86
ra 1525-1526, av 1527-1543, to 1544-1549: Pakokku@21.33,95.08;Gangaw@22.17,94.14
pr 1525-1541, to 1542-1549: Pyay@18.82,95.22;Thayetmyo@19.32,95.18;Magway@20.15,94.93;Salin@20.58,94.66
to 1525-1549: Toungoo@18.94,96.43;Pyinmana@19.74,96.2;Nyaunglebin@17.95,96.72
hw 1525-1538, to 1539-1549: Bago@17.34,96.48;Pathein@16.78,94.73;Maubin@16.73,95.65;Thanlyin@16.77,96.25;Yangon@16.8,96.15;Hinthada@17.65,95.46
hw 1525-1540, to 1541-1549: Mottama@16.53,97.6;Mawlamyine@16.49,97.63;Ye@15.25,97.85;Thaton@16.92,97.37;Hpa-An@16.89,97.63
si 1525-1549: Dawei@14.08,98.19;Myeik@12.44,98.61;Tanintharyi@12.09,99.01
sh 1525-1549: Katha@24.18,96.33;Bhamo@24.25,97.23;Myitkyina@25.38,97.4;Homalin@24.87,94.91;Kalay@23.18,94.05;Lashio@22.93,97.75;Hsipaw@22.62,97.3;Taunggyi@20.78,97.04;Mong Nai@20.51,97.87;Kengtung@21.29,99.6;Mong Mit@23.11,96.68;Hsenwi@23.3,97.97;Loilem@20.92,97.55;Tachileik Norte@20.7,99.9""")
# Vietnã: os Lê até junho de 1527, os Mạc no país todo até a restauração tomar Tây Đô (1543)
SVN='Tuyên Quang;Thanh Hóa;Vinh;Ba Đồn;Con Cuông;Hà Tĩnh;Đồng Hới;Quảng Trị;Huế;Đà Nẵng;Hội An;Tam Kỳ;Quảng Ngãi;Quy Nhơn;Phù Mỹ'
NVN='Hanói;Hải Phòng;Lạng Sơn;Lào Cai;Hà Giang;Móng Cái;Thái Nguyên;Bắc Ninh;Sơn La;Điện Biên;Hòa Bình;Nam Định;Ninh Bình;Cao Bằng'
muda('vietna',f'1525-1526 tr: {NVN}\n1527-1542 mq: {SVN}')
# Marrocos e Argélia: Tlemcen dos zianidas; oatácidas em Fez, saadianos no sul (Marraquexe em 1524-1525, Meknès em 1548, Fez em janeiro de 1549)
muda('saara','1525-1549 zy: Tlemcen;Sebdou')
muda('mar',"""1525-1547 oa: Meknès;Khenifra;Beni Mellal;Azrou;Kasba Tadla;Khouribga
1525-1548 oa: Fès;Sefrou;Taza;Guercif;Nador Sul;Salé;Rabat;Tétouan;Ksar el-Kebir;Chefchaouen;Ouezzane;Al Hoceima Sul;Midelt;Rissani;Errachidia;Erfoud;Casablanca""")
# Tunísia: haféssidas; Barba-Ruiva em Túnis de agosto de 1534 a julho de 1535; os xabis em Cairuão
linha('tun','TN',"""h 1525-1533, o 1534, h 1535-1549: Tunis@36.8,10.18;Bizerte@37.27,9.87;Béja@36.73,9.18;Nabeul@36.45,10.74;Zaghouan@36.4,10.14;El Kef@36.17,8.71;Tabarka Sul@36.85,8.78;Hammamet@36.4,10.62
h 1525-1549: Mahdia@35.5,11.06;Sousse@35.83,10.64;Monastir@35.77,10.83;Sfax@34.74,10.76;Gafsa@34.42,8.78;Tozeur@33.92,8.13;Kebili@33.7,8.97;Gabès@33.88,10.1;Houmt Souk@33.87,10.86;Médenine@33.35,10.5;Tataouine@32.93,10.45
h 1525-1534, k 1535-1549: Kairouan@35.67,10.1;Sbeïtla@35.23,9.12;Kasserine@35.17,8.83;Sidi Bouzid@35.04,9.48""")
# Iêmen: zaiditas de Sharaf ad-Din no planalto; mamelucos em Zabid e taíridas em Áden até a frota otomana de 1538; Taiz e Saná otomanas em 1546-1547
linha('iem','YEM,SAU',"""z 1525-1549: Saada@16.94,43.76;Amran@15.66,43.94;Hajjah@15.69,43.6;Thula@15.57,43.9;Kawkaban@15.5,43.88;Khamir@15.99,43.95
z 1525-1546, o 1547-1549: Sanaa@15.35,44.2;Dhamar@14.54,44.4;Manakhah@15.07,43.74
tt 1525-1533, z 1534-1546, o 1547-1549: Rada@14.41,44.84
tt 1525-1533, z 1534-1545, o 1546-1549: Taizz@13.58,44.02;Ibb@13.97,44.18
tt 1525-1537, o 1538-1549: Aden@12.79,45.03;Lahij@13.06,44.88
tt 1525-1545, o 1546-1549: Ad Dali@13.7,44.73
mm 1525-1537, o 1538-1549: Zabid@14.2,43.32;Hodeidah@14.8,42.95;Bayt al-Faqih@14.52,43.32;Mokha@13.32,43.25;Luhayyah@15.7,42.7
x 1525-1537, o 1538-1549: Harad@16.4,43.06;Jizan@16.89,42.55
x 1525-1549: Marib@15.42,45.34;Najran@17.49,44.13;Shabwa@15.37,47.02;Bayhan@14.8,45.72;Ahwar@13.52,46.71""")
# Peru: o último Estado inca nasce com a retirada de Manco Inca para Vilcabamba (1537)
linha('vilc','PE',"""i 1537-1549: Vilcabamba@-13.05,-72.95;Espiritu Pampa@-12.9,-73.2;Quillabamba@-12.87,-72.69;Kiteni@-12.63,-73.03;Vitcos@-13.12,-72.92;Lucma@-13.05,-72.94
e 1537-1549: Cusco@-13.52,-71.97;Ollantaytambo@-13.26,-72.26;Abancay@-13.63,-72.88;Andahuaylas@-13.66,-73.38;Ayacucho@-13.16,-74.22;Calca@-13.32,-71.96;Limatambo@-13.48,-72.44;Huanta@-12.94,-74.25
x 1537-1549: Sepahua@-11.15,-73.05;Manu@-12.25,-70.9;Atalaya@-10.73,-73.76;San Miguel@-13.0,-73.98;Satipo@-11.25,-74.64;Pongo de Mainique@-12.25,-72.82;Quincemil@-13.23,-70.75""")
# Piemonte: as praças francesas desde 1536
linha('piem','IT',"""f 1536-1549: Turin@45.07,7.69;Chivasso@45.19,7.89;Moncalieri@45.0,7.68;Rivoli@45.07,7.51;Pinerolo@44.88,7.33;Savigliano@44.65,7.66;Perosa@44.96,7.19;Susa@45.14,7.05;Carmagnola Norte@44.87,7.72;Avigliana@45.08,7.4;Lanzo@45.27,7.48
d 1536-1549: Chieri@45.01,7.82;Villanova d'Asti@44.94,7.94;Ivrea@45.47,7.88;Santhià@45.37,8.17;Vercelli@45.32,8.42;Asti@44.9,8.21;Fossano@44.55,7.72;Cuneo@44.39,7.55;Mondovì@44.39,7.82;Biella@45.57,8.05;Aosta@45.74,7.32;Nizza@43.7,7.27;Bra@44.7,7.85;Alba@44.7,8.04;Ceva@44.39,8.03""")
# Chile: Santiago só em 1541; Concepción em 1550
muda('wall','1525-1549 w: Concepción')
# Etiópia: a ocupação de Adal (1531-1542); os oromos ainda ao sul do Wabi Shebelle
muda('ch',"""1525-1530 eth: Ankober;Debre Berhan;Fiche
1531-1542 ad: Goba;Ginir;Dodola;Asasa;Asella;Adama;Bishoftu;Butajira;Adis Abeba;Ambo;Welkite;Ankober;Debre Berhan;Fiche;Dessie;Weldiya;Lalibela
1533-1542 ad: Mekele;Adigrat;Adwa;Aksum;Shire;Sokota
1535-1542 ad: Gondar;Debre Tabor;Debark""")
# Moçambique: Sena e Tete desde 1531, Inhambane 1534, Quelimane 1544
muda('az','1525-1530 mup: Tete;Vila de Sena;Caia\n1525-1543 x: Quelimane;Pebane;Moma\n1525-1533 x: Inhambane')
# Japão: quem tinha cada província em 31/12 (os Hosokawa em Kyoto até junho de 1549)
linha('jap','JP',"""od 1525-1549: Nagoya@35.18,136.9
x 1525-1541, st 1542-1549: Gifu@35.42,136.76
hk 1525-1548, my 1549: Kyoto@35.01,135.77;Amagasaki@34.73,135.41;Itami@34.78,135.4
x 1525-1549: Otsu@35.0,135.86;Nara@34.69,135.83;Tsu@34.73,136.51;Ise@34.49,136.71;Nanao@37.04,136.96;Wajima@37.39,136.9;Takaoka@36.75,137.02;Takayama@36.14,137.25;Fukuchiyama@35.3,135.13;Miyazu@35.54,135.2;Kameoka@35.01,135.57;Himeji@34.82,134.69;Toyooka@35.54,134.82;Miki@34.8,134.99;Okayama@34.66,133.92;Tsuyama@35.06,134.0;Tottori@35.5,134.24;Wakayama@34.23,135.17;Tanabe@33.73,135.38;Shingu@33.72,135.99;Owase@34.07,136.19;Toyama@36.7,137.21;Matsumoto@36.24,137.97;Iida@35.51,137.82;Kiso@35.84,137.69;Nagano@36.65,138.19;Iiyama@36.85,138.37;Maebashi@36.39,139.06;Numata@36.65,139.04;Takasaki@36.32,139.0;Sado@38.02,138.37;Tateyama@34.99,139.86;Kisarazu Sul@35.2,139.95;Mito@36.37,140.47;Tsuchiura@36.08,140.2;Hitachi@36.6,140.65;Utsunomiya@36.56,139.88;Nikko@36.75,139.6;Iwaki@37.05,140.89;Soma@37.8,140.92;Yamagata@38.26,140.34;Sakata@38.92,139.84;Shinjo@38.76,140.3;Akita@39.72,140.1;Yokote@39.31,140.55;Noshiro@40.21,140.03;Hirosaki@40.6,140.47;Aomori@40.82,140.74;Hachinohe@40.51,141.49;Morioka@39.7,141.15;Miyako@39.64,141.95;Mutsu@41.29,141.18;Osaki@38.58,140.96;Ichinoseki@38.93,141.13;Ishinomaki@38.43,141.3;Nihonmatsu@37.58,140.43;Aizuwakamatsu@37.49,139.93;Koriyama@37.4,140.36;Sukagawa@37.29,140.37;Kitakata@37.65,139.87;Kochi@33.56,133.53;Aki@33.5,133.9;Nakamura@32.99,132.93;Matsuyama@33.84,132.77;Uwajima@33.22,132.56;Imabari@34.07,133.0;Miyazaki@31.91,131.42;Saito@32.11,131.4;Nichinan@31.6,131.38;Nobeoka@32.58,131.66;Hitoyoshi@32.21,130.76;Yatsushiro@32.5,130.6;Nagasaki@32.75,129.88;Hirado@33.37,129.55;Shimabara@32.79,130.37;Kirishima@31.74,130.76;Kanoya@31.38,130.85;Satsumasendai@31.81,130.3;Kumamoto@32.8,130.71;Karatsu@33.45,129.97;Imari@33.26,129.88
az 1525-1549: Hikone@35.27,136.26;Nagahama@35.38,136.27
as 1525-1549: Tsuruga@35.65,136.06;Fukui@36.06,136.22
hk 1525-1532, ik 1533-1549: Osaka@34.69,135.51
ik 1525-1549: Kanazawa@36.56,136.66;Komatsu@36.4,136.45
am 1525-1549: Yonago@35.43,133.33;Matsue@35.47,133.05;Izumo@35.37,132.75
x 1525-1540, ou 1541-1549: Hiroshima@34.39,132.46
ou 1525-1549: Fukuyama@34.49,133.36;Yamaguchi@34.19,131.47;Shimonoseki@33.95,130.94;Hagi@34.4,131.4;Hamada@34.9,132.08;Nakatsu@33.6,131.19;Kitakyushu@33.88,130.88;Fukuoka@33.59,130.4
x 1525-1548, im 1549: Okazaki@34.95,137.17
x 1525-1545, im 1546-1549: Toyohashi@34.77,137.39
im 1525-1549: Hamamatsu@34.71,137.73;Kakegawa@34.77,138.01;Shizuoka@34.98,138.38
tk 1525-1549: Kofu@35.66,138.57;Minobu@35.47,138.44
x 1525-1541, tk 1542-1549: Suwa@36.04,138.11
x 1525-1546, tk 1547-1549: Saku@36.25,138.48
us 1525-1549: Joetsu@37.15,138.24;Nagaoka@37.45,138.85;Kashiwazaki@37.37,138.56;Murakami@38.22,139.48;Itoigawa@37.04,137.86;Shibata@37.95,139.33;Niigata@37.92,139.04
ho 1525-1549: Odawara@35.26,139.15;Tokyo@35.69,139.69;Mishima@35.12,138.92;Yokosuka@35.28,139.67;Shimoda@34.68,138.95
x 1525-1536, ho 1537-1549: Kawagoe@35.93,139.49
x 1525-1545, ho 1546-1549: Hachioji@35.66,139.33;Chiba@35.6,140.12;Sakura@35.72,140.22;Kumagaya@36.15,139.39
da 1525-1549: Yonezawa@37.92,140.12;Sendai@38.27,140.87;Shiroishi@38.0,140.62
hk 1525-1549: Tokushima@34.07,134.55;Miyoshi@34.03,133.81;Takamatsu@34.34,134.05;Marugame@34.29,133.8
sh 1525-1549: Kagoshima@31.6,130.56;Makurazaki@31.27,130.3
ot 1525-1549: Aso@32.95,131.12;Oita@33.24,131.61;Hita@33.32,130.94;Saiki@32.96,131.9;Usuki@33.12,131.8;Takeda Bungo@32.97,131.4;Kurume@33.32,130.51
ry 1546-1549, x 1525-1545: Saga@33.25,130.3""")
# Grande Chichimeca: independente até as minas de Zacatecas (setembro de 1546); caxcanes vencidos na guerra do Mixtón (1541)
linha('chich','MX',"""cc 1525-1545, e 1546-1549: Zacatecas@22.77,-102.58
cc 1525-1530, e 1531-1549: Querétaro@20.59,-100.39
cc 1525-1540, e 1541-1549: Guadalajara Norte@20.9,-103.3
e 1525-1549: Pánuco@22.05,-98.18;Pachuca Norte@20.5,-98.8;Tampico@22.25,-97.87
cc 1525-1532, e 1533-1549: Valles@21.99,-99.01
cc 1525-1549: Fresnillo@23.17,-102.87;Sombrerete@23.63,-103.64;San Miguel@20.91,-100.74;Guanajuato@21.02,-101.26;Durango@24.02,-104.67;Nombre de Dios@23.85,-104.24;Lagos@21.36,-101.93;San Felipe@21.48,-101.21;Celaya@20.52,-100.81;Jerez@22.65,-102.99;Colotlán@22.11,-103.27;Aguascalientes@21.88,-102.29;Jalpan@21.22,-99.47;León@21.12,-101.68;Saltillo@25.42,-101.0;San Luis Potosí@22.15,-100.98;Matehuala@23.65,-100.64;Cedral@23.81,-100.73;Río Verde@21.93,-99.99;Salinas@22.63,-101.71;Doctor Arroyo@23.67,-100.18;Tula@23.0,-99.72;Ciudad Victoria@23.74,-99.15;Linares@24.86,-99.57;Monterrey@25.67,-100.31;Monclova@26.9,-101.42;Torreón@25.54,-103.42;Parras@25.44,-102.18;Cuencamé@24.87,-103.7;Concepción del Oro Leste@24.6,-100.9;Ojuelos@21.87,-101.59;Villa de Reyes@21.8,-100.93;San Luis de la Paz@21.3,-100.52;Múzquiz@27.88,-101.52;Nuevo Laredo@27.48,-99.52;Reynosa@26.08,-98.28;San Fernando@24.85,-98.16;Soto la Marina@23.77,-98.21;Cuatrociénegas@26.98,-102.07;Ocampo@27.31,-102.4;Miquihuana@23.57,-99.77""")
# Senegâmbia: Cayor, Waalo e Baol são do Império Jolof até a batalha de Danki (1549); Kaabu é província do Mali até 1537; Nupe só com Tsoede (1531)
tudo('ao','cay','1525-1548 jol'); tudo('ao','wal','1525-1548 jol'); tudo('ao','kab','1525-1536 mal'); tudo('ao','nup','1525-1530 x')
# extras53: Benkovac (Vrana e Nadin) otomana só em 1538; Pariaman de Aceh desde Alauddin al-Kahar (1539)
muda('hung','1525 h: Benkovac\n1526-1537 a: Benkovac'); tudo('minang','ac','1525-1538 g')
linha('india','IN','sr 1544: Jodhpur@26.29,73.02;Pali@25.77,73.33;Barmer@25.75,71.4;Merta@26.65,74.03;Nagaur@27.2,73.73')   # Marwar ocupado por Sher Shah de 1544 a maio de 1545
o=open('pontos51.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 1525-1549 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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
