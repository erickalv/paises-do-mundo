"""Monta pontos52.txt: parte de quem mandava em cada cidade em 1525 (base1525.txt, tirado de ../bloco1525/pontos51.txt), troca a facção
nas que mudaram de mão em 1500-1524 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections,pickle,cidade
from shapely.geometry import Point
Y0,Y1=1500,1524
FORA={'birm','iem','tun','badk','afeg','vilc','piem'}   # refeitas abaixo
base=[]
for l in open('base1525.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 1525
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
    """'anos fac, anos fac' para todas as cidades da região que em 1525 eram da facção"""
    for r,cc,f,x in base:
        n=x.split('@')[0].split('#')[0]
        if r==reg and f==fac and (reg,n) not in TR:
            for p in txt.split(', '): an,g=p.split(); a,_,b=an.partition('-'); TR[reg,n].append((int(a),int(b or a),g))
# ---- o que era diferente de 1525
# Lituânia e Moscóvia: Smolensk só em julho de 1514; o resto da Severia e do alto Oka já era russo no fim de 1500 (trégua de 1503)
muda('les','1500-1513 l: Smolensk;Krasny;Demidov')
# Hungria: Belgrado, Zemun e Šabac até agosto de 1521; Knin e Skradin até maio de 1522; Drniš e Vrlika com eles; Doboj e Tuzla (banato de Srebrenik) até 1512
muda('hung',"""1500-1520 h: Belgrado;Zemun;Šabac;Sremska Mitrovica;Novi Sad
1500-1521 h: Knin;Skradin;Drniš;Vrlika
1500-1511 h: Doboj;Tuzla""")
# Cáucaso e Azerbaijão: Aq Qoyunlu até a tomada de Tabriz (julho de 1501)
tudo('cauc','p','1500 aq')
# Iraque: Aq Qoyunlu até 1508; safávida até 1523 em Baçorá; Mossul otomana desde 1517
tudo('basra','pe','1500-1507 aq'); tudo('basra','mu','1508-1523 pe'); tudo('basra','o','1500-1507 aq, 1508-1516 pe')
# Afeganistão: timúridas de Herat até 1507, uzbeques até 1510; Cabul de Babur desde outubro de 1504; Kandahar dos Arghun até 1522
linha('afeg','AF',"""tm 1500-1506, uz 1507-1509, p 1510-1524: Herat@34.35,62.2;Farah@32.37,62.11;Chaghcharan@34.52,65.25;Qala-i-Naw@34.99,63.13;Shindand@33.3,62.14;Obeh@34.37,63.18;Kushk@34.95,62.35;Bala Murghab@35.58,63.33;Tulak@33.97,63.73;Delaram@32.17,63.43;Zaranj@30.96,61.86
ar 1500-1521, bb_ 1522-1524: Kandahar@31.61,65.71;Qalat@32.11,66.9;Spin Boldak@31.01,66.4;Lashkar Gah@31.59,64.37;Tarinkot@32.63,65.87;Musa Qala@32.36,64.75;Panjwayi@31.55,65.45
ct 1500, ar 1501-1503, bb_ 1504-1524: Kabul@34.53,69.17;Ghazni@33.55,68.42;Jalalabad@34.43,70.45;Gardez@33.6,69.22;Khost@33.34,69.92;Bamiyan@34.82,67.83;Charikar@35.01,69.17;Sharana@33.18,68.73;Waras@34.2,66.9;Mehtar Lam@34.67,70.2;Asadabad Sul@34.6,71.0;Panjshir@35.3,69.6""")
# Alto Oxus: Khusrau Shah até 1504; uzbeques até 1510; Babur em Hisar em 1511; Badakhshan dos timúridas
linha('badk','AF,TJ',"""ks 1500-1503, uz 1504-1509, bd 1510-1524: Taloqan@36.74,69.53;Kunduz@36.73,68.86;Khost wa Fereng@36.1,69.6;Baghlan@36.13,68.7
ks 1500-1503, bd 1504-1524: Fayzabad@37.12,70.58;Jurm@36.86,70.83;Rustaq@37.13,69.83
ks 1500-1503, uz 1504-1510, bb 1511, uz 1512-1524: Hisar@38.53,68.57;Bokhtar@37.84,68.78;Kulob@37.91,69.78;Termez Leste@37.3,67.9
tm 1500-1505, uz 1506-1509, pe 1510, bb 1511-1512, uz 1513-1524: Balkh@36.76,66.9;Mazar-i-Sharif@36.71,67.11;Khulm@36.7,67.7;Aybak@36.26,68.02;Maymana@35.92,64.78;Sheberghan@36.67,65.75;Andkhoy@36.95,65.12""")
# Transoxiana: Bukhara uzbeque desde 1500; Samarkand de Babur no fim de 1500 e de 1511; Tasquente dos mogóis do cã Mahmud até 1503; Fergana de Babur e Jahangir até 1504
linha('tra','UZ,TJ,KG,KZ,TM',"""uz 1500-1510, bb 1511, uz 1512-1524: Bukhara@39.77,64.42;Karmana@40.14,65.37;Qarshi@38.86,65.79;Navoi@40.1,65.38;Guzar@38.62,66.25;Olot@39.4,63.8;Kerki@37.84,65.2;Uchquduq@42.16,63.55
bb 1500, uz 1501-1510, bb 1511, uz 1512-1524: Samarkand@39.65,66.96;Shahrisabz@39.06,66.83;Panjakent@39.5,67.61;Jizzakh@40.12,67.84;Nurota@40.56,65.69
mo 1500-1502, uz 1503-1524: Tashkent@41.31,69.28;Chirchiq@41.47,69.58;Shymkent@42.32,69.6;Sayram@42.3,69.76;Guliston@40.49,68.78;Angren@41.02,70.14
fe 1500-1503, uz 1504-1524: Andijan@40.78,72.34;Osh@40.53,72.8;Namangan@41.0,71.67;Kokand@40.53,70.94;Khujand@40.28,69.62;Fergana@40.39,71.78;Isfara@40.13,70.63;Batken@40.06,70.82;Jalal-Abad@40.93,73.0
x 1500-1524: Khiva@41.38,60.36;Urgench@41.55,60.63;Nukus@42.46,59.6;Turtkul@41.55,61.0;Kyzylorda@44.85,65.5;Turkistan@43.3,68.25;Taraz@42.9,71.37;Naryn@41.43,76.0;Talas@42.52,72.24;Toktogul@41.87,72.94;Merv@37.66,62.19;Serhetabad@35.28,62.34;Murghab@38.17,73.97;Khorog@37.49,71.55;Suzak@44.13,68.47""")
# Pérsia: Azerbaijão em 1501, Pérsia ocidental em 1503, Kerman e Yazd em 1504, Mazandarão em 1504, Cuzistão em 1508, Coração em 1510
linha('pers','IR',"""aq 1500, pe 1501-1524: Tabriz@38.08,46.29;Ardabil@38.25,48.29;Maragheh@37.39,46.24;Khoy@38.55,44.95;Urmia@37.55,45.07;Zanjan@36.68,48.5;Ahar@38.47,47.07;Mahabad@36.76,45.72
aq 1500-1502, pe 1503-1524: Hamadan@34.8,48.52;Kermanshah@34.32,47.07;Qom@34.64,50.88;Isfahan@32.65,51.67;Shiraz@29.6,52.53;Kazerun@29.62,51.65;Qazvin@36.27,50.0;Tehran@35.69,51.39;Kashan@33.98,51.44;Arak@34.09,49.69;Khorramabad@33.49,48.36;Sanandaj@35.31,47.0;Bushehr@28.97,50.84;Fasa@28.94,53.65;Abadeh@31.16,52.65;Yasuj@30.67,51.58;Shahr-e Kord@32.33,50.86;Behbahan@30.6,50.24;Saveh@35.02,50.36;Neyriz@29.2,54.33
aq 1500-1503, pe 1504-1524: Kerman@30.28,57.08;Yazd@31.9,54.36;Bam@29.1,58.36;Sirjan@29.45,55.68;Rafsanjan@30.4,56.0;Baft@29.23,56.6;Semnan@35.58,53.39;Firuzkuh@35.76,52.77
tm 1500-1506, uz 1507-1509, pe 1510-1524: Mashhad@36.3,59.6;Nishapur@36.21,58.8;Sabzevar@36.21,57.68;Torbat@35.27,59.22;Qaen@33.73,59.18;Birjand@32.87,59.22;Quchan@37.1,58.51;Bojnurd@37.47,57.33;Gorgan@36.84,54.43;Damghan@36.17,54.35;Shahrud@36.42,54.97;Tabas@33.6,56.92;Gonabad@34.35,58.68;Kashmar@35.24,58.47;Nehbandan@31.54,60.04;Gonbad@37.25,55.17
gl 1500-1503, pe 1504-1524: Rasht@37.28,49.58;Lahijan@37.2,50.0;Sari@36.57,53.06;Amol@36.47,52.35;Babol@36.54,52.68;Ramsar@36.92,50.65;Nowshahr@36.65,51.5;Astara Sul@38.2,48.8
ms 1500-1507, pe 1508-1524: Hoveyzeh@31.46,48.07;Ahvaz@31.32,48.67;Shushtar@32.05,48.86;Dezful@32.38,48.4;Khorramshahr@30.44,48.17
x 1500-1524: Lar@27.68,54.34;Bandar Abbas@27.18,56.27;Minab@27.15,57.08;Bandar Lengeh@26.56,54.88;Jask@25.64,57.77;Chabahar@25.29,60.64;Iranshahr@27.2,60.68;Zahedan@29.5,60.86;Saravan@27.37,62.33;Zabol@31.03,61.5;Khash@28.22,61.21;Jiroft@28.68,57.74;Kahnuj@27.95,57.7""")
# Leste da Anatólia: Aq Qoyunlu, safávidas e a conquista otomana de 1514 a 1517; Dulkadir até 1522; Ramadânidas e mamelucos até 1516
linha('anat','TR',"""ot 1500-1524: Konya@37.87,32.48;Kayseri@38.73,35.48;Sivas@39.75,37.02;Niğde@37.97,34.68;Silifke@36.38,33.93;Karaman@37.18,33.22;Trabzon@41.0,39.72;Giresun@40.92,38.39;Tokat@40.31,36.55;Şebinkarahisar@40.29,38.42;Rize@41.02,40.52;Ereğli@37.51,34.05;Aksaray@38.37,34.03;Suşehri@40.16,38.09;Gümüşhane@40.46,39.48;Yozgat@39.82,34.8;Mut@36.64,33.44
aq 1500-1502, sf 1503-1513, ot 1514-1524: Erzincan@39.75,39.49;Bayburt@40.26,40.22;Kemah@39.6,39.03;Erzurum@39.9,41.27;Tercan@39.78,40.39;İspir@40.48,41.0
aq 1500, sf 1501-1513, ot 1514-1524: Kars@40.6,43.1;Ağrı@39.72,43.05;Iğdır@39.92,44.04;Horasan@40.04,42.17
aq 1500-1506, sf 1507-1514, ot 1515-1524: Diyarbakır@37.91,40.24;Siirt@37.93,41.94;Hasankeyf@37.71,41.41;Bitlis@38.4,42.11;Bingöl@38.88,40.5;Muş@38.73,41.49
aq 1500-1506, sf 1507-1515, ot 1516-1524: Harput@38.7,39.25;Mardin@37.31,40.74;Cizre@37.33,42.19;Tunceli@39.11,39.55;Şırnak@37.52,42.46
aq 1500-1506, sf 1507-1516, ot 1517-1524: Urfa@37.16,38.8;Viranşehir@37.23,39.76;Siverek@37.75,39.32
aq 1500-1502, sf 1503-1524: Van@38.5,43.38;Erciş@39.03,43.36;Hakkari@37.57,43.74;Başkale@38.05,44.02
dk 1500-1521, ot 1522-1524: Maraş@37.58,36.93;Elbistan@38.2,37.2;Göksun@38.02,36.49;Afşin@38.25,36.91
rm 1500-1515, ot 1516-1524: Adana@37.0,35.32;Tarsus@36.92,34.89;Kozan@37.45,35.81;Mersin@36.8,34.63;Kadirli@37.37,36.1;Pozantı@37.43,34.87
mm 1500-1515, ot 1516-1524: Gaziantep@37.07,37.38;Kilis@36.72,37.12;Antakya@36.2,36.16;Malatya@38.35,38.31;Birecik@37.03,37.98;Darende@38.55,37.49;Divriği@39.37,38.12;Adıyaman@37.76,38.28;İskenderun@36.59,36.17;Kahta@37.78,38.62""")
# Índia: Gwalior dos Tomar até 1518; Malwa inteira até Gagron (1519); Bihar dos Lodi até a revolta dos Lohani (1523); Golconda até 1518 com os bahmânidas; Goa em 'nomes'; costa ao sul do Krishna dos Gajapati até 1514-1515
muda('india',"""1500-1517 tm_: Gwalior;Morena;Bhind
1500-1518 mw_: Guna;Mandsaur;Rajgarh;Vidisha;Shivpuri
1500-1522 ld: Gaya;Patna;Sasaram;Chapra
1500-1524 hs: Bhagalpur;Deoghar
1500-1520 sm: Sukkur;Thatta;Badin;Hyderabad do Sind;Mirpur Khas;Sehwan;Sanghar;Khipro
1500-1517 bh_: Hyderabad;Warangal;Khammam;Karimnagar;Bhadrachalam;Sironcha;Mahbubnagar;Nalgonda;Bidar;Nizamabad
1500-1524 or: Masulipatam;Eluru;Vijayawada
1500-1514 or: Guntur;Narasaraopet;Ongole
1500-1513 or: Nellore;Kavali
1500-1519 bj: Raichur;Lingsugur
1500-1514 bbh: Cooch Behar;Dinhata;Tufanganj
1500 ct_: Peshawar;Kohat;Charsadda;Nowshera;Mardan;Hangu;Bannu
1501-1503 ar: Peshawar;Kohat;Charsadda;Nowshera;Mardan;Hangu;Bannu""")
muda('assam','1500-1514 bbh: Guwahati;Nalbari;Barpeta;Rangiya;Mangaldoi Oeste;Goalpara;Dhubri\n1500-1522 ch: Sadiya\n1500-1524 kac: Nagaon')
# Ceilão: Kotte inteiro até a partilha de 1521
muda('ceilao','1500-1520 p: Ratnapura;Kegalle;Balangoda;Hambantota;Kalutara;Horana')
# Birmânia: Toungoo livre de Ava desde 1510; Prome já separado
linha('birm','MM,TH',"""ra 1500-1524: Ava@21.86,95.98;Mandalay@21.98,96.08;Shwebo@22.57,95.7;Monywa@22.11,95.14;Myingyan@21.46,95.39;Yamethin@20.43,96.14;Meiktila@20.88,95.86;Pakokku@21.33,95.08;Gangaw@22.17,94.14
pr 1500-1524: Pyay@18.82,95.22;Thayetmyo@19.32,95.18;Magway@20.15,94.93;Salin@20.58,94.66
ra 1500-1509, to 1510-1524: Toungoo@18.94,96.43;Pyinmana@19.74,96.2;Nyaunglebin@17.95,96.72
hw 1500-1524: Bago@17.34,96.48;Pathein@16.78,94.73;Maubin@16.73,95.65;Thanlyin@16.77,96.25;Yangon@16.8,96.15;Hinthada@17.65,95.46;Mottama@16.53,97.6;Mawlamyine@16.49,97.63;Ye@15.25,97.85;Thaton@16.92,97.37;Hpa-An@16.89,97.63
si 1500-1524: Dawei@14.08,98.19;Myeik@12.44,98.61;Tanintharyi@12.09,99.01
sh 1500-1524: Katha@24.18,96.33;Bhamo@24.25,97.23;Myitkyina@25.38,97.4;Homalin@24.87,94.91;Kalay@23.18,94.05;Lashio@22.93,97.75;Hsipaw@22.62,97.3;Taunggyi@20.78,97.04;Mong Nai@20.51,97.87;Kengtung@21.29,99.6;Mong Mit@23.11,96.68;Hsenwi@23.3,97.97;Loilem@20.92,97.55;Tachileik Norte@20.7,99.9""")
# Marrocos: Marraquexe dos hintata até 1524-1525; os saadianos no Sus desde 1510
muda('mar','1500-1524 hi: Marrakech;El Kelaa;Azilal;Essaouira;Settat;Safi\n1500-1509 su: Agadir;Tiznit;Taroudant;Tafraout;Guelmim;Tata;Sidi Ifni;Zagora')
# Argélia: Argel dos Thaaliba até 1516, dos Barba-Ruiva até 1520 e do reino de Cuco até 1525; o leste haféssida; o oeste dos zianidas
muda('saara',"""1500-1515 th: Algiers;Blida;Boufarik
1520-1524 kk: Algiers;Blida;Boufarik;Cherchell
1500-1516 zy: Cherchell;Médéa;Miliana;Ténès;Chlef;Boghar;Theniet El Had;Ksar El Boukhari
1520-1524 zy: Médéa;Miliana;Ténès;Chlef;Boghar;Theniet El Had;Ksar El Boukhari
1500-1524 zy: Oran;Mostaganem;Arzew;Mascara;Tiaret;Saïda;Relizane;Tissemsilt;Frenda
1500-1524 kab: Tizi Ouzou;Bouira;Sour El Ghozlane
1500-1513 h: Jijel
1500-1521 h: Constantine;Biskra;Tébessa;Annaba;Skikda;Béjaïa;Guelma;Sétif;El Kala;Mila;Collo;El Milia;Batna;Khenchela;M'Sila;Barika;Aïn Beïda""")
linha('tun','TN',"""h 1500-1524: Tunis@36.8,10.18;Bizerte@37.27,9.87;Béja@36.73,9.18;Nabeul@36.45,10.74;Zaghouan@36.4,10.14;El Kef@36.17,8.71;Sousse@35.83,10.64;Sfax@34.74,10.76;Gafsa@34.42,8.78;Tozeur@33.92,8.13;Kebili@33.7,8.97;Gabès@33.88,10.1;Médenine@33.35,10.5;Tataouine@32.93,10.45;Kairouan@35.67,10.1;Sbeïtla@35.23,9.12;Kasserine@35.17,8.83;Sidi Bouzid@35.04,9.48""")
muda('fezzan','1500-1509 h: Tripoli;Misrata;Gharyan;Bani Walid;Ghadamis')
# Iêmen: taíridas até a expedição mameluca (Zabid em 1516, Saná em 1517); o imame em Saná desde 1518
linha('iem','YEM,SAU',"""z 1500-1524: Saada@16.94,43.76;Amran@15.66,43.94;Hajjah@15.69,43.6;Thula@15.57,43.9;Kawkaban@15.5,43.88;Khamir@15.99,43.95
z 1500-1503, tt 1504-1516, mm 1517, z 1518-1524: Sanaa@15.35,44.2;Manakhah@15.07,43.74
tt 1500-1516, mm 1517, z 1518-1524: Dhamar@14.54,44.4
tt 1500-1524: Rada@14.41,44.84;Taizz@13.58,44.02;Ibb@13.97,44.18;Aden@12.79,45.03;Lahij@13.06,44.88;Ad Dali@13.7,44.73
tt 1500-1515, mm 1516-1524: Zabid@14.2,43.32;Hodeidah@14.8,42.95;Bayt al-Faqih@14.52,43.32;Mokha@13.32,43.25;Luhayyah@15.7,42.7
x 1500-1524: Harad@16.4,43.06;Jizan@16.89,42.55;Marib@15.42,45.34;Najran@17.49,44.13;Shabwa@15.37,47.02;Bayhan@14.8,45.72;Ahwar@13.52,46.71""")
tudo('hasa','x','1500-1524 x')
# Sudão: Alódia em pedaços até a fundação de Sennar (1504); Suaquém dos mamelucos até 1517
tudo('sud','fun','1500-1503 al'); tudo('sud','ot','1500-1516 mam'); muda('sud','1500-1516 mam: Wadi Halfa')
# Moçambique: Sofala portuguesa em setembro de 1505, a ilha em 1507
muda('az','1500-1504 x: Sofala;Beira;Manica;Ibo;Pemba;Mocímboa da Praia\n1500-1506 x: Ilha de Moçambique\n1505-1524 x: Manica')
# Ndongo: o reino só aparece por volta de 1518, na embaixada a Lisboa
muda('ac','1500-1506 bul: Mao;Moussoro;Bol;Nokou;Rig Rig;Salal')   # Kanem dos bilalas desde cerca de 1380 até Idris Katakarmabe
muda('ac',"1500-1517 x: Dondo;N'dalatando;Pungo Andongo")
muda('ae','1505-1511 pq: Kilwa Kivinje')
# Costa do Ouro: Elmina desde 1482; Axim desde 1503; o resto da costa segue como em 1525
# Japão: os Hōjō em Odawara desde 1495-1501, na Sagami em 1516 e em Edo em 1524
muda('jap','1500-1523 x: Tokyo\n1500-1515 x: Yokosuka')
# Grande Chichimeca: a Huasteca (Pánuco) livre até 1522; os otomis de Pachuca com os astecas até 1521
muda('chich','1500-1521 cc: Pánuco;Tampico')
# Senegâmbia: Sine e Salum deixam o Império Jolof por volta de 1520; o Futa Toro dos Denianke nasce em 1512
tudo('ao','bao','1500-1519 jol'); tudo('ao','den','1500-1511 x')
# extras53: Sinj cai em 1516; Bhagalpur e Deoghar do sultanato de Bengala (tratado de Barh, 1495); os Azai só em 1516
muda('hung','1500-1515 h: Sinj;Trilj'); tudo('jap','az','1500-1515 x')
linha('india','IN,PK,NP,BD','mw_ 1500-1518, rj 1519-1524: Chanderi@24.71,78.14')   # com Medini Rai e Rana Sanga depois da guerra com Malwa
o=open('pontos52.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 1500-1524 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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
