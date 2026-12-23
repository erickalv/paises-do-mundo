"""Monta pontos40.txt: parte de quem mandava em cada cidade em 1750 (base1750.txt, tirado de ../bloco1750/pontos39.txt), troca a facção
nas que mudaram de mão em 1733-1749 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections
Y0,Y1=1733,1749
FORA={'persia','kartli','java','birmania'}   # refeitas abaixo ou sem divisão neste período
base=[]
for l in open('base1750.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 1750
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
# ---- África
muda('ao',"""1733-1741 aky: Akim Oda;Koforidua;Kibi;Akropong;Nsawam
1733-1743 x: Salaga
1733-1744 x: Yendi;Tamale
1733-1739 x: Bondoukou""")
muda('ac','1733-1739 x: Kasenga;Pweto'); muda('az','1733-1739 x: Mwansabombwe;Kawambwa;Nchelenge;Mansa'); muda('ae','1733-1745 zan: Mombasa;Vanga;Takaungu')
muda('cabo','1733-1744 x: George;Oudtshoorn;Prince Albert;Sutherland\n1733-1739 x: Mossel Bay;Laingsburg;Calvinia')
# ---- Levante e Arábia
muda('levante','1733-1739 o: Nazaré;Safed;Shefa-Amr\n1733-1745 o: Acre')
muda('hasa','1733-1743 x: Diriyah;Uyaynah\n1733-1744 x: Huraymila\n1733-1749 x: Dhurma;Shaqra;Thadiq\n1733-1737 x: Riyadh')
muda('nepal','1733-1743 ma: Nuwakot;Rasuwa')
# ---- Cáucaso: ocupações otomana (t) e russa (r) até 1735; Kartli e Kakheti com um rei cada desde 1744
linha('cauc','GE,AM,AZ,RU',"""t 1733-1734: Yerevan@40.18,44.51;Gyumri@40.79,43.85;Vanadzor@40.81,44.49;Nakhchivan@39.21,45.41;Ordubad@38.91,46.02;Goris@39.51,46.34;Meghri@38.9,46.24;Sevan@40.55,44.95;Shusha@39.76,46.75;Barda@40.37,47.13;Ganja@40.68,46.36;Mingachevir@40.77,47.05;Shaki@41.2,47.17;Fizuli@39.6,47.15;Yevlakh@40.62,47.15
t 1733, p 1734: Shamakhi@40.63,48.64;Kurdamir@40.34,48.15;Gabala@40.98,47.85;Agsu@40.57,48.4
r 1733-1734: Baku@40.41,49.87;Quba@41.36,48.51;Khachmaz@41.46,48.81;Derbent@42.06,48.29;Siazan@41.08,49.11;Magaramkent@41.61,48.34
r 1733, p 1734: Salyan@39.6,48.98;Lankaran@38.75,48.85;Astara@38.46,48.87;Neftchala@39.36,49.24;Bilasuvar@39.46,48.55;Shirvan@39.93,48.92""")
linha('kartli','GE,AM,AZ',"""kr 1744-1749: Tbilisi@41.72,44.79;Gori@41.98,44.11;Khashuri@41.99,43.6;Kaspi@41.93,44.42;Dusheti@42.08,44.69;Bolnisi@41.45,44.54;Marneuli@41.48,44.8;Tskhinvali@42.23,43.97;Dmanisi@41.33,44.2;Alaverdi@41.1,44.66;Stepanavan@41.01,44.38;Stepantsminda@42.66,44.64
kh 1744-1749: Telavi@41.92,45.47;Sighnaghi@41.62,45.92;Gurjaani@41.74,45.8;Akhmeta@42.03,45.21;Tianeti@42.11,44.97;Sagarejo@41.73,45.33;Dedoplistsqaro@41.46,46.1;Kvareli@41.95,45.82;Qazax@41.09,45.37;Ijevan@40.88,45.15;Tovuz@40.99,45.63""")
# ---- Afeganistão: hotaques (Kandahar), mogóis (Cabul), Pérsia (Herat); durrani desde 1747, com Herat ainda persa
linha('afeg','AF',"""ho 1733-1737, d 1747-1749: Kandahar@31.61,65.71;Qalat@32.11,66.9;Spin Boldak@31.01,66.4;Lashkar Gah@31.59,64.37;Tarinkot@32.63,65.87;Musa Qala@32.36,64.75;Panjwayi@31.55,65.45
mg 1733-1737, d 1747-1749: Kabul@34.53,69.17;Ghazni@33.55,68.42;Jalalabad@34.43,70.45;Gardez@33.6,69.22;Khost@33.34,69.92;Bamiyan@34.82,67.83;Charikar@35.01,69.17;Sharana@33.18,68.73;Waras@34.2,66.9;Mehtar Lam@34.67,70.2;Asadabad Sul@34.6,71.0;Panjshir@35.3,69.6
p 1733-1737 1747-1749: Herat@34.35,62.2;Farah@32.37,62.11;Chaghcharan@34.52,65.25;Qala-i-Naw@34.99,63.13;Shindand@33.3,62.14;Zaranj@30.96,61.86;Obeh@34.37,63.18;Kushk@34.95,62.35;Bala Murghab@35.58,63.33;Tulak@33.97,63.73;Delaram@32.17,63.43""")
linha('kirkuk','IQ',"""p 1743-1745: Kirkuk@35.47,44.39;Arbil@36.19,44.01;Altun Kupri@35.75,44.14;Tuz Khurmatu Norte@35.1,44.5;Daquq@35.14,44.45
o 1743-1745: Mosul@36.34,43.13;Sulaymaniyah@35.56,45.43;Baghdad@33.32,44.42;Tikrit@34.61,43.68;Samarra@34.2,43.87;Khanaqin@34.35,45.39;Rawanduz@36.61,44.52;Kifri@34.69,44.96;Akre@36.74,43.89;Koy Sanjaq@36.08,44.63;Makhmur@35.77,43.58;Hawija@35.32,43.77;Chamchamal@35.53,44.83;Baiji@34.93,43.49""")
linha('julfar','AE,OM',"""p 1737-1747: Julfar@25.79,55.94;Khasab@26.18,56.25;Rams@25.88,56.02
x 1737-1747: Sharjah@25.35,55.4;Dubai@25.2,55.27;Fujairah@25.13,56.33;Umm al-Quwain@25.55,55.6;Al Ain@24.2,55.75;Abu Dhabi@24.45,54.4;Khor Fakkan@25.35,56.35;Masafi@25.3,56.16;Dibba@25.6,56.25""")
# ---- Índia
muda('india',"""1733-1735 mg: Bharuch
1733-1737 mg: Dera Ghazi Khan;Dera Ismail Khan;Peshawar;Kohat;Charsadda;Nowshera;Mardan;Hangu;Bannu
1738-1746 pe: Peshawar;Kohat;Charsadda;Nowshera;Mardan;Hangu;Bannu
1738 mg: Dera Ghazi Khan;Dera Ismail Khan
1739-1746 pe: Dera Ghazi Khan;Dera Ismail Khan
1733-1741 1745-1747 mg: Bijnor;Bareilly;Budaun;Moradabad;Pilibhit;Shahjahanpur;Rampur
1733-1749 mg: Palwal
1733-1742 mg: Allahabad;Fatehpur;Kanpur
1733-1741 nb: Cuttack;Puri;Balasore;Baripada;Kendrapara;Keonjhar;Dhenkanal;Bhadrak;Angul;Nayagarh
1733-1737 mg: Indore;Ujjain;Gwalior;Sagar;Hoshangabad;Guna;Mandsaur;Dhar;Khandwa;Ratlam;Rajgarh;Vidisha;Shivpuri;Bhind;Morena;Damoh;Bhopal;Jhansi;Datia;Jalaun;Tikamgarh
1733-1741 mg: Rewa;Satna;Sidhi;Shahdol
1733 mg: Baroda
1733-1749 mg: Rajkot;Junagadh;Bhavnagar;Jamnagar;Porbandar;Dwarka;Palanpur;Mehsana;Surendranagar;Dahod
1733-1742 gd: Nagpur;Betul;Chhindwara;Balaghat;Seoni;Wardha;Bhandara
1733-1748 cnd: Chandrapur;Gadchiroli
1733-1740 rt: Raipur;Bilaspur;Raigarh;Kanker
1741-1744 ch: Raigarh;Kanker
1733-1736 pt: Thane
1733-1738 pt: Vasai Norte
1733-1749 hy: Masulipatam
1746-1748 fr: Madras
1733-1749 c: Gingee
1733-1743 hy: Gooty;Anantapur;Penukonda
1733-1735 na: Madurai;Virudhunagar;Theni;Tiruchirappalli;Tirunelveli;Pudukkottai;Tenkasi;Perambalur;Kovilpatti;Tuticorin;Dindigul;Palani
1741-1742 m: Tiruchirappalli;Madurai;Dindigul;Palani;Perambalur
1736-1740 1743-1744 c: Dindigul;Palani
1733-1745 kk: Quilon;Pathanamthitta;Alleppey
1733-1749 kk: Kottayam;Thodupuzha;Peermade;Munnar
1746-1749 kk: Alleppey
1733-1749 co: Aluva""")
# ---- Birmânia: h = Hanthawaddy (Pegu) desde novembro de 1740; Prome e Toungoo tomadas até 1745
linha('birmania','MM',"""h 1740-1749: Yangon@16.8,96.15;Hinthada@17.65,95.46;Pathein@16.78,94.73;Danubyu@17.25,95.59;Labutta@16.15,94.76;Pyapon@16.28,95.68;Tharrawaddy@17.65,95.79;Thandwe Leste@18.4,94.9;Bogale@16.29,95.4;Thanlyin@16.75,96.25;Bago@17.34,96.48;Mottama@16.53,97.6;Mawlamyine@16.49,97.63;Thaton@16.92,97.37;Hpa-an@16.89,97.63;Kyaikto@17.31,97.01;Nyaunglebin@17.95,96.72;Ye Norte@15.7,97.9;Hpapun@18.06,97.44
t 1740-1744, h 1745-1749: Pyay@18.82,95.22;Taungoo@18.94,96.43
t 1740-1749: Inwa@21.86,95.98;Sagaing@21.88,95.98;Shwebo@22.57,95.7;Monywa@22.11,95.14;Katha@24.18,96.33;Mandalay@21.98,96.09;Bhamo Oeste@24.26,97.1;Mogok@22.92,96.5;Kale@23.19,94.07;Hkamti@26.0,95.69;Homalin@24.87,94.91;Mogaung@25.3,96.94;Gangaw@22.17,94.14;Tagaung@23.5,96.03;Kyaukse@21.61,96.13;Meiktila@20.88,95.86;Myingyan@21.46,95.39;Pakokku@21.33,95.08;Bagan@21.17,94.86;Yamethin@20.43,96.14;Magway@20.15,94.92;Minbu@20.18,94.88;Pyinmana@19.74,96.21;Thayetmyo@19.32,95.18;Taungdwingyi@20.0,95.55""")
# ---- Java: Mataram perde a costa norte e o leste em 1743 e a soberania em dezembro de 1749; m = Mataram, r = rebelião de Mangkubumi
linha('java','ID',"""m 1733-1748, r 1749: Yogyakarta@-7.8,110.36;Sragen@-7.43,111.02;Madiun@-7.63,111.52;Ponorogo@-7.87,111.46;Magetan@-7.65,111.33;Wonogiri@-7.81,110.93;Wonosari@-7.97,110.6
m 1733-1748, o 1749: Surakarta@-7.57,110.83;Blora@-6.97,111.42;Cilacap@-7.73,109.01;Purwokerto@-7.43,109.24;Kediri@-7.82,112.01;Salatiga@-7.33,110.5;Bojonegoro@-7.15,111.88;Purworejo@-7.71,110.01;Magelang@-7.48,110.22;Tulungagung@-8.07,111.9;Pacitan Leste@-8.15,111.6
m 1733-1742, o 1743-1749: Pekalongan@-6.89,109.68;Tegal@-6.87,109.14;Kudus@-6.8,110.84;Rembang@-6.71,111.34;Tuban@-6.9,112.05;Surabaya@-7.26,112.75;Malang@-7.98,112.62;Pasuruan@-7.65,112.9;Probolinggo@-7.76,113.21;Sampang@-7.19,113.25;Bangkalan@-7.03,112.75;Lumajang@-8.13,113.22
o 1733-1749: Semarang@-6.97,110.42;Jakarta@-6.2,106.85;Bogor@-6.6,106.8;Bandung@-6.92,107.61;Cirebon@-6.71,108.56;Sukabumi@-6.93,106.93;Tasikmalaya@-7.33,108.22;Garut@-7.22,107.9;Indramayu@-6.33,108.32;Karawang@-6.3,107.3;Sumenep@-7.01,113.86;Cianjur@-6.82,107.14;Pangandaran Norte@-7.5,108.5;Pelabuhan Ratu@-6.99,106.55
b 1733-1749: Serang@-6.12,106.15;Pandeglang@-6.31,106.1;Rangkasbitung@-6.36,106.25;Labuan@-6.37,105.83;Malingping@-6.78,106.01;Cilegon@-6.02,106.05;Tangerang Oeste@-6.2,106.45""")
# ---- Guerra da Sucessão Austríaca (31/12)
linha('silesia','PL',"""p 1740: Zielona Góra@51.94,15.51;Żagań@51.62,15.32;Kożuchów@51.75,15.6;Szprotawa@51.57,15.54;Legnica@51.21,16.16;Lubin@51.4,16.2;Nowa Sól@51.8,15.72;Krosno@52.05,15.1;Środa Śląska@51.16,16.59;Bolesławiec@51.26,15.57;Góra@51.67,16.54;Wołów@51.34,16.64
a 1740: Głogów@51.66,16.09;Wrocław@51.11,17.03;Brzeg@50.86,17.47;Nysa@50.47,17.33;Opole@50.67,17.93;Racibórz@50.09,18.22;Kłodzko@50.44,16.65;Świdnica@50.84,16.49;Jelenia Góra@50.9,15.73;Namysłów@51.08,17.72;Oleśnica@51.21,17.38;Cieszyn@49.75,18.63;Bytom@50.35,18.91;Kluczbork@50.97,18.22;Milicz@51.53,17.28""")
linha('boemia','CZ,AT',"""f 1741: Praha@50.08,14.42;Plzeň@49.75,13.38;Karlovy Vary@50.23,12.87;Cheb@50.08,12.37;Chomutov@50.46,13.42;Litoměřice@50.53,14.13;Mladá Boleslav@50.41,14.9;Beroun@49.96,14.07;Domažlice@49.44,12.93;Písek@49.31,14.15;Kolín@50.03,15.2;Liberec@50.77,15.06;Kladno@50.14,14.1;Rakovník@50.1,13.73;Kutná Hora@49.95,15.27;Benešov@49.78,14.69;Jičín@50.44,15.35
l 1741: Linz@48.31,14.29;Wels@48.16,14.03;Enns@48.21,14.48;Vöcklabruck@48.0,13.65;Gmunden@47.92,13.8;Freistadt Sul@48.42,14.45;Eferding@48.31,14.02;Rohrbach@48.57,13.99
p 1741: Olomouc@49.59,17.25;Opava@49.94,17.9;Krnov@50.09,17.7;Šternberk@49.73,17.3;Bruntál@49.99,17.46;Šumperk@49.97,16.97;Prostějov@49.47,17.11;Jeseník@50.23,17.2
f 1742: Cheb@50.08,12.37
a 1741: Steyr Leste@48.03,14.55;Tábor@49.41,14.66;České Budějovice@48.97,14.47;Jihlava@49.4,15.59;Brno@49.2,16.61;Znojmo@48.86,16.05;Kroměříž Sul@49.2,17.4;Ostrava@49.82,18.26;Zlín@49.22,17.67;Wien@48.21,16.37;Graz@47.07,15.44;Amstetten@48.12,14.87;St. Pölten@48.2,15.63;Hradec Králové@50.21,15.83;Pardubice@50.03,15.78;Trutnov@50.56,15.91;Svitavy@49.76,16.47;Liezen@47.57,14.24;Jindřichův Hradec@49.14,15.0;Pelhřimov@49.43,15.22;Zwettl@48.6,15.17;Krems@48.41,15.6;Přerov Leste@49.45,17.6;Innsbruck@47.27,11.4;Klagenfurt@46.62,14.31;Bad Ischl@47.6,13.6;Český Krumlov@48.81,14.32
a 1742: Karlovy Vary@50.23,12.87;Mariánské Lázně@49.96,12.7;Plzeň@49.75,13.38;Praha@50.08,14.42;Sokolov@50.18,12.64;Linz@48.31,14.29;Tachov@49.8,12.63""")
linha('belgica','BE,LU',"""f 1744-1748: Ieper@50.85,2.89;Menen@50.8,3.12;Veurne@51.07,2.66;Diksmuide@51.03,2.86;Poperinge@50.86,2.73
a 1744, f 1745-1748: Tournai@50.61,3.39;Gent@51.05,3.72;Brugge@51.21,3.22;Oudenaarde@50.84,3.6;Dendermonde@51.03,4.1;Oostende@51.23,2.92;Nieuwpoort@51.13,2.75;Ath@50.63,3.78;Kortrijk@50.83,3.27;Aalst@50.94,4.04;Eeklo@51.18,3.56;Roeselare@50.95,3.12
a 1744-1745, f 1746-1748: Brussel@50.85,4.35;Leuven@50.88,4.7;Mechelen@51.03,4.48;Antwerpen@51.22,4.4;Mons@50.45,3.95;Charleroi@50.41,4.44;Namur@50.47,4.87;Nivelles@50.6,4.33;Turnhout@51.32,4.94;Lier@51.13,4.57;Tienen@50.81,4.94;Wavre@50.72,4.61;Halle@50.73,4.24;Aarschot@50.98,4.84;Herentals@51.18,4.84;Gembloux@50.56,4.7;Walcourt@50.25,4.43
a 1744-1748: Luxembourg@49.61,6.13;Arlon@49.68,5.82;Bastogne@50.0,5.72;Limbourg@50.61,5.94;Marche@50.23,5.34;La Roche@50.18,5.58;Neufchâteau@49.84,5.43;Virton@49.57,5.53;Vianden@49.93,6.21;Echternach@49.81,6.42;Eupen@50.63,6.03;Durbuy@50.35,5.46;St. Vith@50.28,6.13""")
linha('zelandia','NL',"""f 1747-1748: Sluis@51.31,3.39;Oostburg@51.33,3.49;Axel@51.27,3.91;Hulst@51.28,4.05;Terneuzen@51.33,3.83;Bergen op Zoom@51.49,4.29;Ossendrecht@51.4,4.33
z 1747-1748: Vlissingen@51.45,3.57;Middelburg@51.5,3.61;Goes@51.5,3.89;Roosendaal@51.53,4.46;Tholen@51.53,4.22;Steenbergen@51.58,4.32;Yerseke@51.49,4.05;Breskens Norte@51.46,3.7;Borssele@51.42,3.73;Zundert@51.47,4.65""")
linha('lombardia','IT',"""e 1745: Milano@45.46,9.19;Pavia@45.19,9.16;Lodi@45.31,9.5;Piacenza@45.05,9.69;Parma@44.8,10.33;Tortona@44.9,8.86;Voghera@44.99,9.01;Valenza@45.01,8.64;Casale Monferrato@45.13,8.45;Asti@44.9,8.21;Alessandria@44.91,8.61;Acqui@44.68,8.47;Vigevano@45.32,8.86;Bobbio@44.77,9.39;Mortara@45.25,8.74;Novi@44.76,8.79;Fidenza@44.87,10.06;Guastalla@44.92,10.65
x 1745: Mantova@45.16,10.79;Cremona@45.13,10.02;Torino@45.07,7.69;Cuneo@44.39,7.55;Vercelli@45.32,8.42;Novara@45.45,8.62;Como@45.81,9.08;Varese@45.82,8.83;Pizzighettone@45.19,9.79;Lecco@45.86,9.39;Ivrea@45.47,7.88;Alba@44.7,8.03;Chieri@45.01,7.82;Mondovì@44.39,7.82;Arona@45.76,8.56;Biella@45.57,8.05;Ceva@44.39,8.03;Domodossola@46.12,8.29;Bozzolo@45.1,10.48;Viadana@44.93,10.52""")
linha('liguria','IT',"""s 1746-1748: Savona@44.31,8.48;Finale@44.17,8.34;Albenga@44.05,8.21;Cairo Montenotte@44.4,8.28;Varazze@44.36,8.58
s 1746, g 1747-1748: Imperia@43.89,8.03;Sanremo@43.82,7.78;Ventimiglia@43.79,7.61
g 1746-1748: Genova@44.41,8.93;Voltri@44.43,8.75;Chiavari@44.32,9.32;La Spezia@44.1,9.82;Sestri Levante@44.27,9.4;Novi@44.76,8.79;Rapallo@44.35,9.23;Sarzana@44.11,9.96""")
linha('provenca','FR',"""a 1746: Grasse@43.66,6.92;Cannes@43.55,7.02;Fréjus@43.43,6.74;Draguignan@43.54,6.46;Vence@43.72,7.11;Castellane@43.85,6.51
f 1746: Toulon@43.12,5.93;Marseille@43.3,5.37;Aix@43.53,5.45;Digne@44.09,6.24;Brignoles@43.41,6.06;Hyères@43.12,6.13;Sisteron@44.2,5.94;Riez@43.82,6.09;Barcelonnette@44.39,6.65;Le Luc@43.39,6.31;Manosque@43.83,5.79;Saint-Tropez@43.27,6.64;Colmars@44.18,6.63""")
linha('escocia','GB',"""j 1745: Glasgow@55.86,-4.25;Perth@56.4,-3.43;Dundee@56.46,-2.97;Aberdeen@57.15,-2.09;Montrose@56.71,-2.47;Crieff@56.37,-3.84;Blair Atholl@56.77,-3.85;Pitlochry@56.7,-3.73;Glenfinnan@56.87,-5.43;Peterhead@57.51,-1.78;Banff@57.67,-2.52;Huntly@57.45,-2.79;Braemar@57.01,-3.4;Kilsyth@55.98,-4.06;Arisaig@56.91,-5.84;Laggan@57.02,-4.28;Doune@56.19,-4.05;Inverurie@57.28,-2.37;Ballachulish@56.68,-5.13
g 1745: Inverness@57.48,-4.22;Fort William@56.82,-5.11;Edinburgh@55.95,-3.19;Stirling@56.12,-3.94;Dumbarton@55.94,-4.57;Inveraray@56.23,-5.07;Dornoch@57.88,-4.03;Wick@58.44,-3.09;Ayr@55.46,-4.63;Dumfries@55.07,-3.6;Berwick@55.77,-2.0;Carlisle@54.9,-2.93;Dunfermline@56.07,-3.45;Hamilton@55.77,-4.04;Oban@56.41,-5.47;Campbeltown@55.42,-5.6;Ullapool@57.9,-5.16;Portree@57.41,-6.19;Dingwall@57.6,-4.43;Lairg@58.02,-4.4;Peebles@55.65,-3.19;St Andrews@56.34,-2.79;Elgin@57.65,-3.32;Fort Augustus@57.14,-4.68;Greenock@55.95,-4.76;Newcastle@54.97,-1.61""")
# ---- Paraguai: comuneros com Assunção de 1730 a março de 1735; as missões ao sul do Tebicuary e o Chaco ficam fora
linha('paraguai','PY',"""r 1733-1734: Asunción@-25.28,-57.6;Villarrica@-25.78,-56.45;Curuguaty@-24.48,-55.7;Paraguarí@-25.63,-57.15;Carapeguá@-25.77,-57.25;Caacupé@-25.39,-57.14;Ybycuí@-26.01,-56.77;Quyquyhó@-26.24,-56.98;Coronel Oviedo@-25.45,-56.44;Piribebuy@-25.48,-57.03;Itá@-25.5,-57.36;Villeta@-25.51,-57.56
x 1733-1734: San Ignacio@-26.88,-57.02;Encarnación@-27.33,-55.87;Caazapá Sul@-26.4,-56.3;San Juan Bautista@-26.67,-57.15;San Pedro@-24.1,-57.08;Concepción@-23.41,-57.43;Villa Hayes@-25.05,-57.7;Ciudad del Este@-25.51,-54.61;Pilar@-26.86,-58.3;Salto del Guairá@-24.06,-54.31;Caaguazú Leste@-25.4,-55.6;San Estanislao@-24.66,-56.44;Pozo Colorado@-23.49,-58.8""")
# ---- saída
o=open('pontos40.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 1733-1749 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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
