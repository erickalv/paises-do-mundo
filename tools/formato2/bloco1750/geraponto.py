"""Monta pontos39.txt: parte de quem mandava em cada cidade em 1763 (pontos39_base.txt, tirado de ../bloco1763/pontos38.txt), troca a facção
nas que mudaram de mão em 1750-1762 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections
Y0,Y1=1750,1762
FORA={'rgs'}   # Rio Grande: só foi ocupado pela Espanha em abril de 1763
base=[]
for l in open('pontos39_base.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 1763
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
muda('ao','1750-1757 fr: Saint-Louis\n1750-1753 x: Kayes;Médine;Koniakary;Nioro du Sahel;Yélimané;Diéma;Troungoumbé')   # Kaarta: os Massassi se instalam por volta de 1754
# ---- Levante e Irã
muda('levante','1750-1760 o: Haifa')
linha('persia','IR',"""am 1750, z 1751-1752, a 1753-1754, z 1755, q 1756-1757, z 1758-1762: Isfahan@32.65,51.67;Qom@34.64,50.88;Kashan@33.98,51.44;Shahreza@32.03,51.87;Golpayegan@33.45,50.29;Najafabad@32.63,51.37
z 1750-1752, a 1753-1754, z 1755-1762: Hamadan@34.8,48.51;Malayer@34.3,48.82;Borujerd@33.9,48.75;Arak@34.09,49.69;Khorramabad@33.49,48.36;Aligudarz@33.4,49.7
x 1750-1752, a 1753-1754, z 1755-1762: Kermanshah@34.31,47.07;Kangavar@34.5,47.97
x 1750-1753, z 1754-1762: Shiraz@29.6,52.54;Kazerun@29.62,51.65;Firuzabad@28.84,52.57;Marvdasht@29.87,52.8;Abadeh@31.16,52.65;Fasa@28.94,53.65;Yasuj@30.67,51.59
x 1750, z 1751-1752, a 1753-1754, q 1755-1758, z 1759-1762: Tehran@35.69,51.39;Qazvin@36.28,50.0;Saveh@35.02,50.36;Semnan@35.58,53.39
q 1750-1758, z 1759-1762: Gorgan@36.84,54.44;Sari@36.56,53.06;Amol@36.47,52.35;Babol@36.54,52.68;Behshahr@36.69,53.55
x 1750, q 1751-1758, z 1759-1762: Rasht@37.28,49.58;Lahijan@37.2,50.0;Chalus@36.65,51.42;Damghan@36.17,54.35;Shahrud@36.42,54.97
x 1750-1751, a 1752-1756, q 1757, f 1758-1761, z 1762: Tabriz@38.08,46.29;Ahar@38.48,47.07;Sarab@37.94,47.54;Ardabil@38.25,48.29;Meshginshahr@38.4,47.68;Zanjan@36.68,48.5
x 1750-1751, a 1752-1756, q 1757, f 1758-1762: Urmia@37.55,45.08;Salmas@38.2,44.77;Khoy@38.55,44.95;Maragheh@37.39,46.24;Maku@39.29,44.52;Marand@38.43,45.77;Miandoab@36.97,46.1;Naqadeh@36.96,45.39
x 1750-1758, z 1759-1762: Bushehr@28.97,50.84;Jahrom@28.5,53.56;Lar@27.68,54.34;Darab@28.75,54.54;Neyriz@29.2,54.33;Behbahan@30.6,50.24;Yazd@31.9,54.37;Shushtar@32.05,48.86;Ahvaz@31.32,48.68;Dezful@32.38,48.4;Shahr-e Kord@32.33,50.86;Bandar Abbas@27.19,56.27;Bandar Lengeh@26.56,54.88;Naein@32.86,53.09;Sanandaj@35.31,47.0;Baneh@36.0,45.89
x 1750-1759, z 1760-1762: Kerman@30.28,57.08;Sirjan@29.45,55.68;Rafsanjan@30.41,55.99;Bam@29.11,58.36;Jiroft@28.68,57.74;Ravar@31.27,56.8
x 1750-1762: Birjand@32.87,59.22;Zahedan@29.5,60.86;Iranshahr@27.2,60.69;Chabahar@25.29,60.64;Zabol@31.03,61.5;Nishapur@36.21,58.8;Sabzevar@36.21,57.68;Bojnurd@37.47,57.33;Quchan@37.11,58.51;Torbat-e Heydarieh@35.27,59.22;Tabas@33.6,56.92;Ferdows@34.02,58.17;Qaen@33.73,59.18;Khash@28.22,61.21;Kashmar@35.24,58.47;Jask@25.64,57.77;Saravan@27.37,62.33;Nehbandan@31.54,60.04;Khur@33.77,55.08;Minab Leste@27.1,57.9""")
# ---- Geórgia: Kartli (Teimuraz II) e Kakheti (Erekle II), unidos em 1762
linha('kartli','GE,AM,AZ',"""kr 1750-1761: Tbilisi@41.72,44.79;Gori@41.98,44.11;Khashuri@41.99,43.6;Kaspi@41.93,44.42;Dusheti@42.08,44.69;Bolnisi@41.45,44.54;Marneuli@41.48,44.8;Tskhinvali@42.23,43.97;Dmanisi@41.33,44.2;Alaverdi@41.1,44.66;Stepanavan@41.01,44.38;Stepantsminda@42.66,44.64
kh 1750-1761: Telavi@41.92,45.47;Sighnaghi@41.62,45.92;Gurjaani@41.74,45.8;Akhmeta@42.03,45.21;Tianeti@42.11,44.97;Sagarejo@41.73,45.33;Dedoplistsqaro@41.46,46.1;Kvareli@41.95,45.82;Qazax@41.09,45.37;Ijevan@40.88,45.15;Tovuz@40.99,45.63""")
# ---- Índia
muda('india',"""1750-1756 mg: Patiala;Ambala;Ludhiana;Ferozepur;Nabha;Jind;Kaithal;Thanesar;Faridkot;Bathinda;Malerkotla;Moga;Mansa;Rupnagar;Chandigarh;Sangrur;Jagadhri;Fazilka
1757 1759-1760 d: Patiala;Ambala;Ludhiana;Ferozepur;Nabha;Jind;Kaithal;Thanesar;Faridkot;Bathinda;Malerkotla;Moga;Mansa;Rupnagar;Chandigarh;Sangrur;Jagadhri;Fazilka
1758 m: Patiala;Ambala;Ludhiana;Ferozepur;Nabha;Jind;Kaithal;Thanesar;Faridkot;Bathinda;Malerkotla;Moga;Mansa;Rupnagar;Chandigarh;Sangrur;Jagadhri;Fazilka
1750-1751 mg: Amritsar;Tarn Taran;Chiniot;Sialkot;Pathankot;Sheikhupura;Gujrat;Sahiwal;Pakpattan;Jalandhar;Hoshiarpur;Batala;Gurdaspur;Kapurthala;Phagwara;Lahore;Gujranwala;Kasur
1752-1757 1759-1760 d: Amritsar;Tarn Taran;Chiniot;Sialkot;Pathankot;Sheikhupura;Gujrat;Sahiwal;Pakpattan;Jalandhar;Hoshiarpur;Batala;Gurdaspur;Kapurthala;Phagwara;Lahore;Gujranwala;Kasur
1758 m: Amritsar;Tarn Taran;Chiniot;Sialkot;Pathankot;Sheikhupura;Gujrat;Sahiwal;Pakpattan;Jalandhar;Hoshiarpur;Batala;Gurdaspur;Kapurthala;Phagwara;Lahore;Gujranwala;Kasur
1750-1751 mg: Jhelum;Rawalpindi;Chakwal;Gujar Khan;Attock;Hasan Abdal;Haripur;Abbottabad;Mansehra;Srinagar;Baramulla;Anantnag;Muzaffarabad;Sopore;Kupwara;Bhakkar;Mianwali;Leiah;Multan;Khanewal;Muzaffargarh;Shujabad
1758 m: Multan;Khanewal
1760 m: Delhi;Panipat
1750-1760 mg: Meerut;Bulandshahr;Agra
1750-1756 mg: Saharanpur;Muzaffarnagar
1750-1754 ro: Bijnor
1750-1756 g: Dehradun
1750-1752 mg: Aligarh
1750-1762 mg: Gurgaon;Rewari;Rohtak;Jhajjar
1750-1751 fb: Etawah
1752-1760 m: Etawah
1756 nb: Calcutta
1750-1759 nb: Midnapore;Burdwan;Chittagong;Cox's Bazar;Bankura;Purulia
1750-1756 nb: Diamond Harbour
1750-1758 fr: Masulipatam
1750-1762 c: Chingleput
1758-1759 fr: Cuddalore;Arcot
1750-1758 su: Surat
1750 or: Cuttack;Puri;Balasore;Baripada;Kendrapara;Keonjhar;Dhenkanal;Bhadrak;Angul;Nayagarh
1753-1758 fr: Rajahmundry;Vizianagaram;Berhampur;Eluru;Vijayawada;Visakhapatnam;Guntur;Narasaraopet
1750-1760 fr: Gingee
1750-1762 c: Madurai;Virudhunagar;Theni
1750-1751 hy: Dhule;Jalgaon
1750-1759 hy: Burhanpur;Bijapur
1750-1758 hy: Ahmadnagar
1750-1752 1756-1757 mg: Ahmadabad
1750-1754 ch: Raipur;Bilaspur
1750-1755 sv: Dharwad;Hubli;Gadag;Badami;Bagalkot;Gajendragad
1750-1756 sr: Tumkur;Hiriyur;Sira;Kolar;Chikballapur
1757-1760 m: Tumkur;Hiriyur;Sira;Kolar;Chikballapur
1750-1762 kl: Shimoga;Nagar;Mangalore;Udupi;Honavar;Kundapura;Sagara;Tirthahalli;Chikmagalur
1750-1762 sn: Karwar;Sirsi;Sadashivgad""")
muda('nepal',"""1750-1762 ma: Dhulikhel;Banepa
1750-1753 ma: Charikot;Jiri;Chautara
1750-1761 mk: Makwanpur;Hetauda;Bhimphedi;Birgunj;Janakpur;Sindhuli""")
# ---- Birmânia: t = Toungoo (Ava), h = Hanthawaddy (Pegu), k = Konbaung (Alaungpaya)
linha('birmania','MM',"""t 1750-1751, h 1752-1753, k 1754-1756: Inwa@21.86,95.98;Sagaing@21.88,95.98
t 1750-1751, k 1752-1756: Shwebo@22.57,95.7;Monywa@22.11,95.14;Katha@24.18,96.33;Mandalay@21.98,96.09;Kyaukmyaung@22.58,95.95;Bhamo Oeste@24.26,97.1;Mogok@22.92,96.5;Kale@23.19,94.07;Hkamti@26.0,95.69;Homalin@24.87,94.91;Mogaung@25.3,96.94;Gangaw@22.17,94.14;Tagaung@23.5,96.03
t 1750-1751, h 1752, k 1753-1756: Kyaukse@21.61,96.13;Meiktila@20.88,95.86;Myingyan@21.46,95.39;Pakokku@21.33,95.08;Bagan@21.17,94.86;Yamethin@20.43,96.14
t 1750, h 1751-1752, k 1753-1756: Magway@20.15,94.92;Minbu@20.18,94.88;Pyinmana@19.74,96.21;Thayetmyo@19.32,95.18;Taungdwingyi@20.0,95.55
h 1750-1753, k 1754-1756: Pyay@18.82,95.22
h 1750-1754, k 1755-1756: Yangon@16.8,96.15;Hinthada@17.65,95.46;Pathein@16.78,94.73;Danubyu@17.25,95.59;Labutta@16.15,94.76;Pyapon@16.28,95.68;Tharrawaddy@17.65,95.79;Thandwe Leste@18.4,94.9;Bogale@16.29,95.4
h 1750-1755, k 1756: Thanlyin@16.75,96.25
h 1750-1756: Bago@17.34,96.48;Taungoo@18.94,96.43;Mottama@16.53,97.6;Mawlamyine@16.49,97.63;Thaton@16.92,97.37;Hpa-an@16.89,97.63;Kyaikto@17.31,97.01;Nyaunglebin@17.95,96.72;Ye Norte@15.7,97.9;Hpapun@18.06,97.44""")
# ---- Vietnã e delta do Mekong: cj = Camboja até a cessão de 1757
muda('vietna','1750-1756 cj: Long Xuyên;Sóc Trăng')
linha('vietna','VN',"""cj 1750-1756, n 1757-1762: Trà Vinh@9.93,106.34;Châu Đốc@10.7,105.12;Sa Đéc@10.29,105.76""")
# ---- Java: rebelião de Mangkubumi e Mas Said contra a Companhia Holandesa (até Giyanti, fevereiro de 1755)
linha('java','ID',"""m 1750-1754: Yogyakarta@-7.8,110.36;Sragen@-7.43,111.02;Madiun@-7.63,111.52;Ponorogo@-7.87,111.46;Magetan@-7.65,111.33;Wonogiri@-7.81,110.93;Wonosari@-7.97,110.6
o 1750-1754: Surakarta@-7.57,110.83;Semarang@-6.97,110.42;Pekalongan@-6.89,109.68;Tegal@-6.87,109.14;Surabaya@-7.26,112.75;Kudus@-6.8,110.84;Rembang@-6.71,111.34;Blora@-6.97,111.42;Cilacap@-7.73,109.01;Kediri@-7.82,112.01;Salatiga@-7.33,110.5;Bojonegoro@-7.15,111.88;Purworejo@-7.71,110.01;Magelang@-7.48,110.22;Tulungagung@-8.07,111.9;Pacitan Leste@-8.15,111.6;Tuban@-6.9,112.05;Malang@-7.98,112.62""")
# ---- Guerra dos Sete Anos na Europa (31/12)
linha('saxonia','DE',"""p 1756-1758, a 1759-1762: Dresden@51.05,13.74;Pirna@50.96,13.94;Dippoldiswalde@50.9,13.67;Königstein@50.92,14.07;Altenberg@50.76,13.76
p 1756-1760, a 1761, p 1762: Freiberg@50.91,13.34
p 1756-1762: Leipzig@51.34,12.37;Meissen@51.16,13.47;Torgau@51.56,13.0;Wittenberg@51.87,12.65;Chemnitz@50.83,12.92;Zwickau@50.72,12.49;Plauen@50.5,12.13;Bautzen@51.18,14.42;Görlitz@51.15,14.99;Zittau@50.9,14.81;Döbeln@51.12,13.11;Riesa@51.31,13.29;Großenhain@51.29,13.53;Kamenz@51.27,14.09;Lübben@51.94,13.89;Annaberg@50.58,13.0;Merseburg@51.36,11.99;Naumburg@51.15,11.81;Radeberg@51.12,13.92;Bischofswerda@51.13,14.18;Marienberg@50.65,13.16;Wilsdruff@51.05,13.53;Nossen@51.06,13.3;Langensalza@51.1,10.65""")
linha('silesia','PL',"""a 1757, p 1758-1760, a 1761, p 1762: Świdnica@50.84,16.49
p 1757-1760, a 1761, p 1762: Wałbrzych@50.77,16.28;Kamienna Góra@50.78,16.03
p 1757-1759, a 1760-1762: Kłodzko@50.44,16.65;Bystrzyca Kłodzka@50.3,16.65;Duszniki@50.4,16.39;Lądek-Zdrój@50.34,16.88;Nowa Ruda@50.58,16.5
p 1757-1762: Wrocław@51.11,17.03;Legnica@51.21,16.16;Jelenia Góra@50.9,15.73;Nysa@50.47,17.33;Opole@50.67,17.93;Racibórz@50.09,18.22;Strzegom@50.96,16.35;Dzierżoniów@50.73,16.65;Ząbkowice@50.59,16.81;Ziębice@50.6,17.04;Jawor@51.05,16.19;Głogów@51.66,16.09;Brzeg@50.86,17.47;Lwówek@51.11,15.59;Strzelin@50.78,17.07;Sobótka@50.9,16.74""")
linha('kolberg','PL',"""r 1761: Kołobrzeg@54.18,15.58;Koszalin@54.19,16.18;Białogard@54.0,15.99;Karlino@54.04,15.87
p 1761: Szczecin@53.43,14.55;Stargard@53.34,15.05;Słupsk@54.46,17.03;Gryfice@53.92,15.2;Trzebiatów@54.06,15.27;Świdwin@53.77,15.78;Szczecinek@53.71,16.7;Sławno@54.36,16.68;Lębork@54.54,17.75;Połczyn@53.76,16.1;Bobolice@53.95,16.59;Kamień Pomorski@53.97,14.77""")
linha('hanover','DE',"""f 1757, h 1758-1759, f 1760-1761: Göttingen@51.53,9.93;Hann. Münden@51.42,9.65
f 1757, h 1758-1761: Hannover@52.37,9.73;Hameln@52.1,9.36;Celle Sul@52.6,10.08;Nienburg@52.64,9.21;Northeim@51.71,10.0;Einbeck@51.82,9.87;Clausthal@51.81,10.34;Gifhorn@52.48,10.55;Osterode@51.73,10.25;Diepholz@52.6,8.37
h 1757-1761: Stade@53.6,9.48;Lüneburg@53.25,10.41;Uelzen@52.97,10.56;Harburg Oeste@53.42,9.85;Verden@52.92,9.23;Buxtehude@53.47,9.7;Soltau@52.99,9.84;Dannenberg@53.1,11.09;Bremervörde@53.49,9.14;Rotenburg@53.11,9.4;Bremerhaven@53.55,8.6;Walsrode@52.87,9.59""")
linha('pomsue','DE',"""p 1757: Greifswald@54.09,13.38;Wolgast@54.05,13.77;Loitz@53.97,13.13;Grimmen@54.11,13.04;Tribsees@54.09,12.76;Gützkow@53.93,13.41
s 1757: Stralsund@54.31,13.09;Bergen auf Rügen@54.42,13.43;Sassnitz@54.52,13.64;Garz@54.32,13.35;Sagard@54.52,13.55;Gingst@54.45,13.25""")
# ---- América do Norte: fortes franceses no vale do Ohio
linha('ohio','US',"""f 1753-1758, x 1759: Erie@42.13,-80.09;Waterford@41.94,-79.98;Franklin PA@41.4,-79.83
x 1753, f 1754-1757, x 1758-1759: Pittsburgh@40.44,-80.0
f 1754-1757, x 1753 1758-1759: Kittanning@40.82,-79.52
x 1753-1759: Ligonier@40.24,-79.24;Bedford PA@40.02,-78.5;Uniontown@39.9,-79.72;Warren PA@41.84,-79.14;DuBois@41.12,-78.76;Indiana PA@40.62,-79.15;Brookville@41.16,-79.08;Ridgway@41.42,-78.73;Washington PA@40.17,-80.25;Beaver Oeste@40.7,-80.5""")
# ---- saída
o=open('pontos39.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 1750-1762 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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
