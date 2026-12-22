"""Monta pontos36.txt: parte de quem mandava em cada cidade em 1815 (pontos36_base.txt, tirado de ../bloco1815/pontos35.txt), troca a facção
nas que mudaram de mão em 1800-1814 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections
Y0,Y1=1800,1814
FORA={'franca','sikh','minang','venez','granada','altoperu','mexico'}   # regiões refeitas aqui
base=[]
for l in open('pontos36_base.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 1815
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
muda('ao','''1800-1808 fr: Saint-Louis
1800-1804 hau: Sokoto;Zaria;Daura;Hadejia;Kaduna;Gusau;Kaura Namoda;Birnin Gwari
1800-1806 hau: Kano;Dutse
1800-1807 hau: Gwandu;Birnin Kebbi;Yelwa;Argungu;Birni N Konni
1800-1805 hau: Katsina;Maradi;Madarounfa
1800-1808 hau: Tibiri;Tessaoua;Dakoro
1800-1803 x: Gombe
1800-1808 x: Bauchi;Yola;Mubi;Numan;Keffi;Lafia
1800-1806 bor: Azare;Misau;Jamaare
1800-1814 nup: Bida;Minna;Kontagora;Lafiagi
1800-1809 x: Dori;Say''')
linha('ao','GH','fan 1800-1806: Mankessim@5.27,-1.02;Assin Fosu@5.70,-1.28;Ajumako@5.47,-0.99;Agona Swedru@5.53,-0.70;Abura@5.27,-1.18')
linha('ao','NG','''hau 1800-1807, sok 1808-1814: Sabon Birni@13.56,6.36;Alkalawa@13.45,6.15
nup 1800-1814: Mokwa@9.29,5.05;Baro Norte@8.8,6.4''')
muda('ac','''1800-1808 x: Garoua;Maroua;Rey Bouba;Guider''')
muda('ae','''1800-1812 x: Lamu''')
muda('sud','''1800-1811 sha: Dongola''')
muda('fezzan','''1800-1811 f: Murzuq;Sabha;Ubari;Brak;Zuwayla;Al Qatrun;Waddan;Hun;Tmassah''')
linha('egito','EG','''f 1800, m 1801-1809, e 1810-1814: Girga@26.34,31.89;Sohag@26.56,31.69;Qena@26.16,32.72;Luxor@25.69,32.64;Esna@25.29,32.55;Edfu@24.98,32.87;Aswan@24.09,32.9;Kom Ombo@24.48,32.95;Nag Hammadi@26.05,32.24;Kharga@25.44,30.55;Abu Simbel@22.34,31.63;Marsa Alam@25.07,34.9;Quseir@26.1,34.28;Mut@25.49,28.98
e 1800, m 1801-1807, e 1808-1814: Minya@28.09,30.75;Asyut@27.18,31.18;Mallawi@27.73,30.84;Manfalut@27.31,30.97;Farafra@27.06,27.97
e 1800-1814: Cairo@30.04,31.24;Beni Suef@29.07,31.1;Faiyum@29.31,30.84;Suez@29.97,32.55;Alexandria@31.2,29.92;Bawiti@28.35,28.86;Siwa@29.2,25.52;Ras Gharib@28.36,33.08;Sharm el-Sheikh@27.91,34.33;Hurghada@27.26,33.81''')
# ---- Bálcãs
muda('servia','''1800-1803 io: Belgrade;Kragujevac;Valjevo;Šabac;Smederevo;Požarevac;Užice;Čačak;Jagodina;Ćuprija;Gornji Milanovac;Arilje;Svilajnac;Aranđelovac;Obrenovac;Kraljevo;Petrovac
1804-1805 io: Belgrade
1804-1806 io: Šabac;Užice;Arilje
1804 io: Smederevo;Čačak;Kraljevo;Ćuprija
1805-1812 s: Paraćin;Ražanj;Aleksinac
1806-1812 s: Kruševac
1807-1812 s: Krupanj;Negotin;Kladovo;Majdanpek
1810-1812 s: Loznica;Zaječar;Bor;Knjaževac
1813-1814 io: Belgrade;Kragujevac;Valjevo;Šabac;Smederevo;Požarevac;Užice;Čačak;Jagodina;Ćuprija;Gornji Milanovac;Arilje;Svilajnac;Aranđelovac;Obrenovac;Kraljevo;Petrovac''')
muda('janina','''1800-1805 io: Preveza
1800-1808 io: Berat;Fier;Skrapar
1800-1810 io: Gjirokastër;Vlorë;Delvinë;Himarë''')
linha('vidin','BG','''v 1800-1806: Vidin@43.99,22.87;Lom@43.82,23.24;Belogradchik@43.63,22.69;Oryahovo@43.74,23.96;Kozloduy@43.78,23.73;Montana@43.41,23.23
io 1800-1806: Sofia@42.7,23.32;Vratsa@43.21,23.56;Berkovitsa@43.24,23.13;Pleven@43.41,24.61;Nikopol@43.7,24.9;Lovech@43.13,24.72;Mezdra@43.14,23.71;Svishtov@43.62,25.35;Plovdiv@42.15,24.75;Ruse@43.85,25.95;Varna@43.2,27.91''')
linha('bulgaria','BG,RO','''ru 1809-1811: Hârșova@44.68,27.95;Babadag@44.89,28.72;Tulcea@45.18,28.8;Isaccea@45.27,28.46;Măcin@45.24,28.13
ru 1809-1810, io 1811: Constanța@44.17,28.63;Medgidia@44.25,28.27;Mangalia@43.82,28.58;Cernavodă@44.34,28.03
io 1809, ru 1810-1811: Silistra@44.12,27.27
io 1809, ru 1810, io 1811: Dobrich@43.57,27.83;Balchik@43.42,28.16;Kavarna@43.43,28.34;Ruse@43.85,25.95;Razgrad@43.53,26.52;Tutrakan@44.05,26.61;Svishtov@43.62,25.35;Nikopol@43.7,24.9;Dulovo@43.82,27.15
io 1809-1811: Varna@43.2,27.91;Shumen@43.27,26.92;Targovishte@43.25,26.57;Veliko Tarnovo@43.08,25.63;Pleven@43.41,24.61;Lovech@43.13,24.72;Vidin@43.99,22.87;Sofia@42.7,23.32;Provadia@43.18,27.44;Novi Pazar BG@43.35,27.2;Burgas@42.5,27.47;Sliven@42.68,26.33;Popovo@43.35,26.23;Byala@43.46,25.74;Pavlikeni@43.24,25.3''')
# ---- Península Ibérica (f = José Bonaparte e exército francês)
linha('espanha','ES','''f 1808-1812, e 1813: Madrid@40.42,-3.7;Burgos@42.34,-3.7;Valladolid@41.65,-4.72;Vitoria@42.85,-2.67;Bilbao@43.26,-2.93;Palencia@42.01,-4.53;Logroño@42.47,-2.45;Soria@41.76,-2.46;Segovia@40.95,-4.12;Toledo@39.86,-4.02;Guadalajara@40.63,-3.17;Talavera@39.96,-4.83;Tudela@42.06,-1.6;Aranda@41.67,-3.69;Aranjuez@40.03,-3.6;Miranda@42.69,-2.95;Pamplona@42.82,-1.64;San Sebastián@43.32,-1.98;Estella@42.67,-2.03;Tolosa@43.13,-2.08;Medina del Campo@41.31,-4.91;Ávila@40.66,-4.7
f 1808-1811, e 1812-1813: Santander@43.46,-3.81;Reinosa@43.0,-4.14
f 1808-1813: Santoña@43.44,-3.46;Barcelona@41.39,2.17;Figueres@42.27,2.96
e 1808, f 1809-1812, e 1813: Zaragoza@41.65,-0.89;Huesca@42.14,-0.41;Teruel@40.34,-1.11;Alcañiz@41.05,-0.13;Calatayud@41.35,-1.64;Daroca@41.11,-1.41;Barbastro@42.04,0.13;Salamanca@40.97,-5.66;Zamora@41.5,-5.75;Ciudad Real@38.99,-3.93;Manzanares@39.0,-3.37;Valdepeñas@38.76,-3.38;Almagro@38.89,-3.71;Ocaña@39.96,-3.5;Alcázar de San Juan@39.39,-3.21;Toro@41.52,-5.39
e 1808, f 1809-1813: Girona@41.98,2.82;Jaca@42.57,-0.55
f 1808-1811: León@42.6,-5.57
e 1808-1809, f 1810-1813: Lleida@41.62,0.62;Mequinenza@41.37,0.3;Hostalric@41.75,2.63;Monzón@41.91,0.19
e 1808-1809, f 1810-1812, e 1813: Morella@40.62,-0.1
e 1808-1810, f 1811-1813: Tortosa@40.81,0.52;Sagunto@39.68,-0.27
e 1808-1810, f 1811-1812, e 1813: Tarragona@41.12,1.25;Reus@41.16,1.11;Castellón@39.99,-0.04
e 1808-1811, f 1812, e 1813: Valencia@39.47,-0.38;Xàtiva@38.99,-0.52;Alzira@39.15,-0.44
e 1808-1811, f 1812-1813: Peñíscola@40.36,0.4
e 1808-1809, f 1810-1811, e 1812-1813: Astorga@42.46,-6.06;Oviedo@43.36,-5.85;Gijón@43.54,-5.66;Avilés@43.56,-5.92;Ciudad Rodrigo@40.6,-6.53;Sevilla@37.39,-5.99;Córdoba@37.88,-4.78;Granada@37.18,-3.6;Jaén@37.77,-3.79;Málaga@36.72,-4.42;Écija@37.54,-5.08;Jerez@36.69,-6.14;Almería@36.84,-2.46;Antequera@37.02,-4.56;Baza@37.49,-2.77;Úbeda@38.01,-3.37;Osuna@37.24,-5.1;Carmona@37.47,-5.64;Motril@36.75,-3.52;El Puerto de Santa María@36.6,-6.23;Guadix@37.3,-3.14
e 1808-1810, f 1811, e 1812-1813: Badajoz@38.88,-6.97;Mérida@38.92,-6.34;Zafra@38.42,-6.42;Llerena@38.24,-6.02
e 1808-1813: Cádiz@36.53,-6.29;Tarifa@36.01,-5.61;Algeciras@36.13,-5.45;Huelva@37.26,-6.95;Ayamonte@37.22,-7.4;Aracena@37.89,-6.56;Murcia@37.99,-1.13;Cartagena@37.6,-0.98;Lorca@37.67,-1.7;Alicante@38.35,-0.48;Albacete@38.99,-1.86;Hellín@38.51,-1.7;Caravaca@38.11,-1.86;Cáceres@39.48,-6.37;Coria@39.98,-6.54;Alcántara@39.72,-6.88;Alburquerque@39.22,-7.0;A Coruña@43.36,-8.41;Lugo@43.01,-7.56;Ourense@42.34,-7.86;Vigo@42.24,-8.72;Santiago@42.88,-8.55;Ribadeo@43.54,-7.04;Ponferrada@42.55,-6.59;Puebla de Sanabria@42.05,-6.63;Manresa@41.73,1.83;Vic@41.93,2.25;Berga@42.1,1.85;La Seu d'Urgell@42.36,1.46;Solsona@41.99,1.52;Cardona@41.91,1.68;Sort@42.41,1.13;Potes@43.15,-4.62''')
linha('portugal','PT','''f 1810: Almeida@40.73,-6.91;Santarém@39.24,-8.69;Torres Novas@39.48,-8.54;Tomar@39.6,-8.41;Leiria@39.74,-8.81;Rio Maior@39.34,-8.94;Alcanena@39.46,-8.67;Pombal@39.92,-8.63
p 1810: Lisboa@38.72,-9.14;Torres Vedras@39.09,-9.26;Peniche@39.36,-9.38;Abrantes@39.46,-8.2;Castelo Branco@39.82,-7.49;Coimbra@40.21,-8.43;Guarda@40.54,-7.27;Viseu@40.66,-7.91;Porto@41.15,-8.61;Almeirim@39.21,-8.63;Coruche@38.96,-8.53;Setúbal@38.52,-8.89;Portalegre@39.29,-7.43;Trancoso@40.78,-7.35;Alenquer@39.05,-9.01;Figueira da Foz@40.15,-8.86;Pinhel@40.77,-7.06;Sabugal@40.35,-7.09;Penela@40.03,-8.39''')
# ---- Prússia e Polônia, norte da Itália
linha('prussia','PL,DE,RU,LT','''f 1806-1807: Stettin@53.43,14.55;Küstrin@52.59,14.65;Stargard@53.34,15.05;Landsberg@52.73,15.24;Glogau@51.66,16.09;Köslin@54.19,16.18;Schneidemühl@53.15,16.74;Greifenberg@53.93,15.2;Neustettin@53.71,16.7;Crossen@52.05,15.1;Berlim@52.52,13.4;Frankfurt (Oder)@52.34,14.55
f 1806: Posen@52.41,16.93;Varsóvia@52.23,21.01;Kalisch@51.76,18.09;Thorn@53.01,18.6;Bromberg@53.12,18.01;Plock@52.55,19.7;Lowicz@52.11,19.94;Gnesen@52.53,17.6;Lissa@51.84,16.57;Tschenstochau@50.8,19.12;Petrikau@51.4,19.7;Leslau@52.65,19.07;Praga@52.25,21.08;Wieluń@51.22,18.57
p 1806, f 1807: Breslau@51.11,17.03;Oppeln@50.67,17.92;Schweidnitz@50.84,16.49;Liegnitz@51.21,16.16;Neisse@50.47,17.33;Brieg@50.86,17.47;Hirschberg@50.9,15.73;Gleiwitz@50.29,18.67;Beuthen@50.35,18.92;Ratibor@50.09,18.22;Namslau@51.08,17.71;Stolp@54.46,17.03;Lauenburg@54.54,17.75;Elbing@54.16,19.4;Marienburg@54.03,19.03;Konitz@53.7,17.56;Preußisch Stargard@53.97,18.53;Marienwerder@53.73,18.93
p 1806-1807: Glatz@50.44,16.65;Kolberg@54.18,15.58;Graudenz@53.48,18.75;Königsberg@54.71,20.51;Memel@55.71,21.13;Tilsit@55.08,21.88;Insterburg@54.63,21.81;Allenstein@53.78,20.49;Rastenburg@54.08,21.38;Lyck@53.83,22.36;Heilsberg@54.13,20.58;Osterode@53.7,19.97;Braunsberg@54.38,19.82;Neidenburg@53.36,20.43
p 1806: Danzig@54.35,18.65;Suwalki@54.1,22.93;Bialystok@53.13,23.16;Lomza@53.18,22.07;Ostroleka@53.08,21.57;Pultusk@52.7,21.08;Mlawa@53.11,20.38;Ciechanow@52.88,20.62;Mariampol@54.56,23.35;Bielsk@52.77,23.19''')
linha('veneto','IT','''a 1813: Udine@46.06,13.24;Belluno@46.14,12.22;Treviso@45.67,12.24;Padova@45.41,11.88;Vicenza@45.55,11.55;Bassano@45.77,11.73;Trento@46.07,11.12;Rovereto@45.89,11.04;Rovigo@45.07,11.79;Adria@45.05,12.06;Conegliano@45.89,12.3;Pordenone@45.96,12.66;Portogruaro@45.78,12.84;Chioggia Oeste@45.2,12.15;Este@45.23,11.66;Feltre@46.02,11.91;Tolmezzo@46.4,13.02;Bolzano@46.5,11.35;Riva@45.89,10.84;Monselice@45.24,11.75;Cortina@46.54,12.14
i 1813: Veneza@45.44,12.33;Mestre@45.49,12.27;Verona@45.44,10.99;Legnago@45.19,11.31;Palmanova@45.9,13.31;Mântua@45.16,10.79;Peschiera@45.44,10.69;Brescia@45.54,10.22;Ferrara@44.84,11.62;Bolonha@44.49,11.34;Milão@45.46,9.19;Sondrio@46.17,9.87;Edolo@46.18,10.33;Módena@44.65,10.92;Salò@45.6,10.52;Malcesine@45.76,10.81;Comacchio@44.69,12.18''')
# ---- Índia: Companhia e aliados (b), maratas (m), Awadh (a), Nepal (n), Garhwal (g), colinas (h), sikhs do sul do Sutlej (mw)
linha('india','IN','''m 1800-1802, b 1803-1814: Delhi@28.65,77.2;Agra@27.18,78.0;Mathura@27.49,77.67;Aligarh@27.88,78.08;Meerut@28.98,77.7;Bulandshahr@28.41,77.85;Saharanpur@29.97,77.55;Muzaffarnagar@29.47,77.7;Gurgaon@28.46,77.03;Rewari@28.2,76.62;Karnal@29.69,76.99;Panipat@29.39,76.97;Palwal@28.14,77.33;Banda@25.48,80.33;Hamirpur@25.95,80.15;Cuttack@20.46,85.88;Puri@19.81,85.83;Balasore@21.49,86.93;Baripada@21.93,86.73;Kendrapara@20.5,86.42;Keonjhar@21.63,85.58;Dhenkanal@20.66,85.6;Bhadrak@21.06,86.5;Angul@20.84,85.1;Nayagarh@20.13,85.1;Bharuch@21.7,72.99
m 1800-1801, b 1802-1814: Jhajjar@28.61,76.66
t 1800, m 1801-1802, b 1803-1814: Hansi@29.1,75.97;Hisar@29.15,75.72;Rohtak@28.9,76.59
m 1800-1802, b 1803-1805, m 1806-1814: Sambalpur@21.47,83.97;Bargarh@21.33,83.62;Bolangir@20.72,83.49;Sundargarh@22.12,84.03
m 1800-1806, b 1807-1814: Panna@24.72,80.19;Chhatarpur@24.91,79.59
m 1800-1811, b 1812-1814: Rewa@24.53,81.3;Satna@24.6,80.83;Sidhi@24.4,81.88;Kalinjar@25.0,80.49;Tikamgarh@24.74,78.83;Shahdol@23.3,81.36
m 1800-1814: Pune@18.52,73.86;Satara@17.68,74.0;Kolhapur@16.7,74.24;Solapur@17.66,75.91;Ahmadnagar@19.09,74.74;Nashik@20.0,73.79;Dhule@20.9,74.77;Jalgaon@21.01,75.56;Burhanpur@21.31,76.23;Belgaum@15.85,74.5;Dharwad@15.46,75.01;Bijapur@16.83,75.71;Bagalkot@16.18,75.7;Ratnagiri@16.99,73.3;Alibag Sul@18.4,72.95;Vasai Norte@19.45,72.85;Baroda@22.31,73.18;Ahmadabad@23.02,72.57;Rajkot@22.3,70.8;Junagadh@21.52,70.46;Bhavnagar@21.77,72.15;Jamnagar@22.47,70.07;Porbandar@21.64,69.61;Dwarka@22.24,68.97;Palanpur@24.17,72.43;Mehsana@23.6,72.38;Surendranagar@22.73,71.64;Indore@22.72,75.86;Ujjain@23.18,75.78;Gwalior@26.22,78.18;Bhopal@23.26,77.41;Sagar@23.84,78.74;Jabalpur@23.17,79.95;Nagpur@21.15,79.09;Chandrapur@19.95,79.3;Raipur@21.25,81.63;Bilaspur@22.08,82.15;Jhansi@25.45,78.57;Datia@25.67,78.46;Jalaun@26.14,79.33;Hoshangabad@22.75,77.73;Betul@21.9,77.9;Chhindwara@22.06,78.94;Balaghat@21.8,80.19;Seoni@22.09,79.55;Mandla@22.6,80.37;Jagdalpur@19.07,82.03;Kanker@20.27,81.49;Ambikapur@23.12,83.2;Raigarh@21.9,83.4;Guna@24.65,77.32;Mandsaur@24.07,75.07;Dhar@22.6,75.3;Khandwa@21.83,76.35;Ratlam@23.33,75.04;Rajgarh@24.01,76.73;Vidisha@23.53,77.81;Shivpuri@25.42,77.66;Dahod@22.83,74.26;Rajpipla@21.87,73.5;Kalahandi@19.91,83.16;Wardha@20.75,78.6;Bhandara@21.17,79.65;Gadchiroli@20.18,80.0;Bhind@26.56,78.79;Morena@26.5,78.0;Damoh@23.83,79.44;Wai@17.95,73.89;Karad@17.29,74.18;Baramati@18.15,74.58;Pandharpur@17.68,75.33;Miraj@16.83,74.65;Savantwadi@15.9,73.82;Hubli@15.36,75.12;Malegaon@20.55,74.53
k 1800-1814: Bhuj@23.25,69.67;Mandvi@22.83,69.35;Anjar@23.11,70.03;Rapar@23.57,70.64;Lakhpat@23.83,68.78;Khavda@23.85,69.73
b 1800-1814: Surat@21.19,72.83;Mumbai@19.0,72.85;Thane@19.2,72.97;Aurangabad@19.88,75.34;Jalna@19.84,75.88;Bid@18.99,75.76;Osmanabad@18.18,76.04;Latur@18.4,76.57;Nanded@19.15,77.3;Parbhani@19.26,76.77;Akola@20.7,77.0;Amravati@20.93,77.75;Ellichpur@21.26,77.51;Yavatmal@20.39,78.13;Buldhana@20.53,76.18;Adilabad@19.67,78.53;Nizamabad@18.67,78.1;Hyderabad@17.38,78.47;Gulbarga@17.33,76.83;Raichur@16.2,77.36;Bidar@17.91,77.52;Warangal@17.98,79.6;Khammam@17.25,80.15;Karimnagar@18.44,79.13;Bellary@15.14,76.92;Koppal@15.35,76.15;Karwar@14.81,74.13;Sirsi@14.62,74.84;Chitradurga@14.23,76.4;Rajahmundry@17.0,81.8;Visakhapatnam@17.69,83.22;Vizianagaram@18.11,83.4;Berhampur@19.31,84.79;Jeypore@18.86,82.57;Rayagada@19.17,83.42;Phulbani@20.48,84.23;Midnapore@22.42,87.32;Calcutta@22.57,88.36;Ranchi@23.34,85.31;Chaibasa@22.55,85.8;Hazaribagh@23.99,85.36;Daltonganj@24.04,84.07;Gaya@24.8,85.0;Patna@25.59,85.14;Sasaram@24.95,84.01;Benares@25.32,82.99;Mirzapur@25.15,82.57;Robertsganj@24.69,83.07;Jaunpur@25.75,82.69;Muzaffarpur@26.12,85.39;Purnia@25.78,87.47;Bhagalpur@25.24,86.98;Bhadrachalam@17.67,80.89;Sironcha@18.84,79.96
a 1800, b 1801-1814: Allahabad@25.43,81.85;Fatehpur@25.93,80.81;Kanpur@26.45,80.33;Etawah@26.78,79.02;Farrukhabad@27.39,79.58;Mainpuri@27.23,79.02;Etah@27.56,78.66;Bareilly@28.36,79.42;Budaun@28.04,79.12;Moradabad@28.84,78.77;Bijnor@29.37,78.13;Pilibhit@28.63,79.8;Shahjahanpur@27.88,79.91;Gorakhpur@26.76,83.37;Azamgarh@26.07,83.18;Basti@26.79,82.76;Kashipur@29.21,78.96;Rampur@28.8,79.03
a 1800-1814: Lucknow@26.85,80.95;Faizabad@26.77,82.14;Gonda@27.13,81.96;Bahraich@27.57,81.6;Sitapur@27.57,80.68;Hardoi@27.4,80.13;Rae Bareli@26.23,81.23;Sultanpur@26.26,82.07;Pratapgarh@25.9,81.95;Lakhimpur@27.95,80.78;Unnao@26.55,80.49;Balrampur@27.43,82.18;Nighasan@28.24,80.87
n 1800-1814: Almora@29.6,79.66;Pithoragarh@29.58,80.22;Bageshwar@29.84,79.77;Ranikhet@29.64,79.43;Champawat@29.34,80.09;Dharchula@29.85,80.54;Munsiari@30.07,80.24;Nainital@29.39,79.46
g 1800-1803, n 1804-1814: Srinagar Garhwal@30.22,78.78;Joshimath@30.56,79.56;Uttarkashi@30.73,78.44;Dehradun@30.32,78.03;Pauri@30.15,78.78;Tehri@30.38,78.48;Karnaprayag@30.26,79.22;Barkot@30.81,78.21;Badrinath@30.74,79.49;Kotdwar Norte@29.85,78.55
h 1800-1804, n 1805-1814: Nahan@30.56,77.3;Paonta@30.44,77.62;Rajgarh HP@30.85,77.3
h 1800-1805, n 1806-1814: Shimla@31.1,77.17;Solan@30.9,77.1;Bilaspur HP@31.33,76.76;Jubbal@31.11,77.66;Rohru@31.2,77.75;Arki@31.15,76.97;Nalagarh@31.04,76.72
h 1800-1814: Rampur Bushahr@31.45,77.63;Kalpa@31.54,78.26;Pooh@31.77,78.6
mw 1800-1808, b 1809-1814: Patiala@30.34,76.38;Ambala@30.38,76.78;Ludhiana@30.9,75.86;Ferozepur@30.92,74.6;Nabha@30.37,76.15;Jind@29.32,76.32;Kaithal@29.8,76.4;Thanesar@29.97,76.84;Faridkot@30.67,74.75;Bathinda@30.21,74.95;Malerkotla@30.53,75.88;Moga@30.82,75.17;Mansa@29.99,75.39;Rupnagar@30.97,76.53;Chandigarh@30.73,76.78;Sangrur@30.25,75.84;Jagadhri@30.17,77.3;Fazilka@30.4,74.03
m 1800-1802, b 1803-1814: Sirsa@29.53,75.03;Fatehabad@29.51,75.45''')
linha('india','PK,IN','''s 1800-1814: Lahore@31.55,74.34;Gujranwala@32.16,74.19
mi 1800-1804, s 1805-1814: Amritsar@31.63,74.87;Tarn Taran@31.45,74.93
mi 1800-1802, s 1803-1814: Chiniot@31.72,72.98
mi 1800-1807, s 1808-1814: Sialkot@32.49,74.53;Pathankot@32.27,75.65;Sheikhupura@31.71,73.98
mi 1800-1809, s 1810-1814: Gujrat@32.57,74.08;Jhelum@32.93,73.73;Rawalpindi@33.6,73.05;Chakwal@32.93,72.85;Sahiwal@30.67,73.1;Pakpattan@30.34,73.39;Gujar Khan@33.25,73.3
mi 1800-1810, s 1811-1814: Jalandhar@31.33,75.58;Hoshiarpur@31.53,75.91;Batala@31.81,75.2;Gurdaspur@32.04,75.4;Kapurthala@31.38,75.38;Phagwara@31.22,75.77
ka 1800-1806, s 1807-1814: Kasur@31.12,74.45
h 1800-1808, s 1809-1814: Kangra@32.1,76.27;Chamba@32.56,76.13;Mandi@31.71,76.93;Kullu@31.96,77.11;Hamirpur HP@31.68,76.52;Nurpur@32.3,75.88;Una@31.47,76.27;Bharmour@32.44,76.54
h 1800-1807, s 1808-1814: Jammu@32.73,74.87;Udhampur@32.92,75.14
h 1800-1814: Rajouri@33.38,74.31;Punch@33.77,74.09;Kishtwar@33.32,75.77;Bhadarwah@32.98,75.71;Ramban@33.24,75.24;Reasi@33.08,74.83
h 1800-1811, s 1812-1814: Bhimber@32.98,74.07;Mirpur@33.15,73.75;Kotli@33.52,73.9
ct 1800-1806, s 1807-1814: Jhang@31.27,72.32;Toba Tek Singh@30.97,72.48;Faisalabad@31.42,73.09
ct 1800-1808, s 1809-1814: Khushab@32.3,72.35;Sargodha@32.08,72.67
mu 1800-1814: Multan@30.2,71.47;Muzaffargarh@30.07,71.19;Khanewal@30.3,71.93;Shujabad@29.88,71.3
d 1800-1812, s 1813-1814: Attock@33.77,72.36;Hasan Abdal@33.82,72.69
d 1800-1814: Srinagar@34.09,74.8;Baramulla@34.2,74.34;Anantnag@33.73,75.15;Muzaffarabad@34.37,73.47;Sopore@34.3,74.47;Kupwara@34.53,74.26;Dera Ghazi Khan@30.05,70.64;Dera Ismail Khan@31.83,70.9;Bhakkar@31.63,71.07;Mianwali@32.58,71.54;Leiah@30.96,70.94;Peshawar@34.01,71.58;Kohat@33.59,71.44;Charsadda@34.15,71.74;Nowshera@34.01,71.98;Mardan@34.2,72.04;Hangu@33.53,71.06;Bannu@32.99,70.6;Haripur@33.99,72.93;Abbottabad@34.15,73.22;Mansehra@34.33,73.2
l 1800-1814: Leh@34.16,77.58;Kargil@34.56,76.13;Padum@33.47,76.88;Nubra@34.6,77.62;Hanle@32.78,78.98;Dras@34.43,75.76;Kaza@32.22,78.07;Keylong@32.57,77.03
ba 1800-1814: Skardu@35.3,75.64;Khaplu@35.16,76.33;Shigar@35.42,75.74;Rondu@35.6,75.2;Astore@35.37,74.86;Kharmang@34.93,76.22''')
linha('ceilao','LK','''k 1800-1814: Kandy@7.29,80.64;Badulla@6.99,81.06;Matale@7.47,80.62;Nuwara Eliya@6.97,80.77;Ratnapura@6.68,80.4;Kegalle@7.25,80.35;Kurunegala@7.49,80.36;Dambulla@7.86,80.65;Anuradhapura@8.31,80.4;Polonnaruwa@7.94,81.0;Monaragala@6.87,81.35;Mahiyangana@7.32,80.99;Wellawaya@6.74,81.1;Bibile@7.16,81.22;Medawachchiya@8.54,80.49;Ampara Oeste@7.28,81.5;Balangoda@6.65,80.7
c 1800-1814: Colombo@6.93,79.85;Negombo@7.21,79.84;Chilaw@7.58,79.8;Puttalam@8.03,79.83;Mannar@8.98,79.91;Jaffna@9.67,80.01;Kilinochchi@9.39,80.4;Mullaitivu@9.27,80.81;Trincomalee@8.57,81.23;Batticaloa@7.72,81.7;Kalmunai@7.41,81.83;Pottuvil@6.87,81.83;Hambantota@6.12,81.12;Matara@5.95,80.55;Galle@6.03,80.22;Kalutara@6.58,79.96;Gampaha@7.09,80.0;Horana@6.72,80.06;Akuressa@6.1,80.48;Tissamaharama@6.28,81.29;Vavuniya@8.75,80.5''')
linha('vietna','VN','''n 1800-1801: Saigon@10.78,106.7;Mỹ Tho@10.36,106.36;Vĩnh Long@10.25,105.97;Cần Thơ@10.03,105.78;Hà Tiên@10.38,104.49;Rạch Giá@10.01,105.08;Cà Mau@9.18,105.15;Biên Hòa@10.95,106.82;Tây Ninh@11.31,106.1;Nha Trang@12.24,109.19;Tuy Hòa@13.08,109.3;Đà Lạt@11.94,108.44;Đồng Xoài@11.54,106.89;Buôn Ma Thuột@12.67,108.04
n 1800, t 1801: Quy Nhơn@13.78,109.22;Phù Mỹ@14.17,109.05
t 1800, n 1801: Quảng Ngãi@15.12,108.8;Tam Kỳ@15.57,108.47;Đà Nẵng@16.07,108.22;Hội An@15.88,108.33;Huế@16.46,107.6;Quảng Trị@16.75,107.19;Đồng Hới@17.47,106.6;Kon Tum Norte@15.08,107.73
t 1800-1801: Ba Đồn@17.8,106.4;Hà Tĩnh@18.34,105.91;Vinh@18.67,105.69;Thanh Hóa@19.81,105.78;Hanói@21.03,105.85;Hải Phòng@20.86,106.68;Lạng Sơn@21.85,106.76;Cao Bằng@22.67,106.26;Lào Cai@22.49,103.97;Sơn La@21.33,103.91;Điện Biên@21.39,103.02;Hà Giang@22.82,104.98;Móng Cái@21.52,107.97''')
linha('minang','ID','''g 1800-1814: Batusangkar@-0.46,100.59;Padang Panjang@-0.46,100.4;Solok@-0.8,100.66;Sawahlunto@-0.68,100.78;Sijunjung@-0.68,100.95
g 1800-1807, p 1808-1814: Bukittinggi@-0.31,100.37;Lubuk Basung Leste@-0.3,100.15
g 1800-1812, p 1813-1814: Payakumbuh@-0.22,100.63;Lintau@-0.5,100.8
g 1800-1806, p 1807-1814: Bonjol@-0.01,100.22;Lubuk Sikaping@0.14,100.17;Rao@0.56,100.02
h 1800-1814: Padang@-0.95,100.35;Pariaman@-0.62,100.12;Painan@-1.35,100.58;Air Bangis@0.2,99.38;Tiku@-0.4,99.92;Sasak@0.02,99.72
g 1800-1814: Muara Labuh@-1.48,101.05''')
# ---- América do Norte
muda('nacoes','''1800-1804 ck: Sparta TN
1800-1804 cs: Columbia TN;Florence AL;Linden
1805-1814 cs: Florence AL
1800-1805 ck: Huntsville;Shelbyville
1800-1814 ck: Decatur AL
1800-1814 ct: Columbus MS;Demopolis;Tuscaloosa
1800-1804 ct: Hattiesburg;Laurel;Monticello MS
1800-1813 cr: Montgomery;Selma;Birmingham;Troy AL;Dothan;Albany GA;Bainbridge;Centreville AL;Gadsden Oeste
1800-1801 cr: Milledgeville
1800-1804 cr: Hawkinsville;Macon GA
1800-1814 oh: Lima
1800-1806 oh: Defiance;Toledo
1800-1808 mi: Terre Haute
1800-1808 mi: Bloomington IN
1800-1814 kk: Peoria;Springfield IL;Danville IL
1800-1806 oj: Port Huron''')
linha('nacoes','US','''oh 1800-1804, eu 1805-1814: Sandusky@41.45,-82.71;Mansfield@40.76,-82.52;Akron Oeste@41.1,-81.75;Elyria@41.37,-82.11;Norwalk@41.24,-82.62
oh 1800-1814: Findlay@41.04,-83.65;Marion OH@40.59,-83.13;Upper Sandusky@40.83,-83.28;Kenton@40.65,-83.61;Wapakoneta@40.57,-84.19;Fremont Sul@41.2,-83.15
oh 1800-1806, eu 1807-1814: Adrian@41.9,-84.04;Ann Arbor@42.28,-83.74;Bryan@41.47,-84.55
mi 1800-1804, eu 1805-1814: Columbus IN@39.2,-85.92;Madison IN@38.74,-85.38;Seymour@38.96,-85.89;Evansville@37.97,-87.57;Bedford IN@38.86,-86.49;Connersville@39.64,-85.14
mi 1800-1808, eu 1809-1814: Seymour Norte@39.1,-86.1;New Castle IN@39.93,-85.37
kp 1800-1802, eu 1803-1814: Mount Vernon IL@38.32,-88.9;Carbondale@37.73,-89.22;Harrisburg IL@37.74,-88.54;Effingham Sul@38.9,-88.6
kk 1800-1814: Bloomington IL@40.48,-88.99;Decatur IL@39.84,-88.95;Champaign@40.12,-88.24
eu 1800-1814: East St. Louis@38.62,-90.15;Kaskaskia@37.92,-89.91;Marietta OH@39.42,-81.45;Cleveland Leste@41.55,-81.3;Zanesville@39.94,-82.01;Chillicothe@39.33,-82.98;New Albany IN@38.29,-85.82;Lawrenceburg@39.09,-84.85
sf 1800-1803, eu 1804-1814: Quincy IL@39.94,-91.41;Jacksonville IL@39.73,-90.23;Galesburg@40.95,-90.37
sf 1800-1814: Rock Island@41.51,-90.58
cr 1800-1813, eu 1814: Valdosta@30.83,-83.28;Waycross@31.21,-82.35;Thomasville@30.84,-83.98;Tifton@31.45,-83.51;Moultrie@31.18,-83.79;Greenville AL@31.83,-86.62;Andalusia@31.31,-86.48;Cullman@34.17,-86.84;Clanton@32.84,-86.63
cr 1800-1804, eu 1805-1814: Dublin@32.54,-82.9;Eastman@32.2,-83.18;Monticello GA@33.3,-83.68
eu 1800-1814: Pittsburgh@40.44,-80.0;Erie@42.13,-80.09;Buffalo@42.89,-78.88;Youngstown@41.1,-80.65;Warren PA@41.84,-79.15;Charleston WV@38.35,-81.63;Morgantown@39.63,-79.96;Roanoke@37.27,-79.94;Charlotte@35.2,-80.84;Columbia SC@34.0,-81.03;Lexington@38.04,-84.5;Savannah@32.08,-81.09;Brunswick@31.15,-81.49;St. Stephens@31.55,-88.05;Statesboro@32.45,-81.78''')
linha('mexico','MX','''i 1810, r 1811-1814: Guadalajara@20.67,-103.35;Zacatecas@22.77,-102.58;San Luis Potosí@22.15,-100.98;Colima@19.24,-103.72;Tepic@21.5,-104.89;San Blas@21.54,-105.29;Aguascalientes@21.88,-102.29;Fresnillo@23.18,-102.87;Zamora@19.98,-102.28;El Rosario@22.99,-105.86;Lagos@21.36,-101.93;Matehuala@23.65,-100.64;Ocotlán@20.35,-102.77;Autlán@19.77,-104.37;La Piedad@20.34,-102.03;Jerez MX@22.65,-102.99;Tlaltenango@21.78,-103.3
r 1810, i 1811, r 1812, i 1813, r 1814: Tixtla@17.57,-99.4;Chilpancingo@17.55,-99.5
r 1810, i 1811-1813, r 1814: Tlapa@17.55,-98.58;Chilapa@17.6,-99.18
r 1810, i 1811, r 1812-1814: Cuautla@18.81,-98.95;Izúcar@18.6,-98.47;Taxco@18.56,-99.6;Zitácuaro@19.44,-100.36;Sultepec@18.87,-99.95
r 1810-1811, i 1812-1813, r 1814: Oaxaca@17.06,-96.72;Huajuapan@17.8,-97.78;Tlaxiaco@17.27,-97.68;Miahuatlán@16.33,-96.6;Juxtlahuaca@17.33,-98.01;Tehuantepec@16.32,-95.24;Puerto Escondido@15.87,-97.07;Pinotepa@16.34,-98.05
r 1810-1812, i 1813, r 1814: Acapulco@16.86,-99.88;Ometepec@16.69,-98.41
i 1810-1814: Petatlán@17.54,-101.27;Tecpan@17.22,-100.63;Coahuayutla@18.32,-101.65;La Unión@17.98,-101.81
r 1810, i 1811-1814: Huetamo@18.63,-100.9;Ajuchitlán@18.16,-100.5;Zirándaro@18.48,-100.98;San Miguel Totolapan@18.17,-100.38;Tlatlaya@18.62,-100.21
r 1810-1811, i 1812-1814: Tehuacán@18.46,-97.39;Zacatlán@19.93,-97.96;Teotitlán@18.13,-97.07;Misantla@19.93,-96.85
r 1810-1811, i 1812-1814: Pénjamo@20.43,-101.72
r 1810-1814: Mexico@19.43,-99.13;Puebla@19.04,-98.2;Veracruz@19.2,-96.13;Xalapa@19.53,-96.92;Orizaba@18.85,-97.1;Toluca@19.29,-99.66;Cuernavaca@18.92,-99.23;Pachuca@20.12,-98.73;Tulancingo@20.08,-98.36;Querétaro@20.59,-100.39;Guanajuato@21.02,-101.26;León@21.12,-101.68;Morelia@19.7,-101.19;Celaya@20.52,-100.81;Irapuato@20.68,-101.35;Iguala@18.34,-99.54;Perote@19.56,-97.24;Tlaxcala@19.32,-98.24;Tepeji@18.6,-97.93;Uruapan@19.42,-102.06;Pátzcuaro@19.51,-101.61;Tacámbaro@19.24,-101.46;Durango@24.02,-104.66;Culiacán@24.8,-107.39;Mazatlán@23.22,-106.42;Saltillo@25.42,-101.0;Monterrey@25.67,-100.31;Ciudad Victoria@23.74,-99.15;Tampico@22.25,-97.86;Río Verde@21.93,-99.99;Ciudad Valles@21.99,-99.01;Tuxpan@20.96,-97.4;Papantla@20.45,-97.32;Tuxtepec@18.09,-96.12;Coatzacoalcos@18.14,-94.44;Villahermosa@17.99,-92.93;Campeche@19.84,-90.53;Parras@25.44,-102.18;Sombrerete@23.63,-103.64;Coalcomán@18.78,-103.16;Tejupilco@18.91,-100.15;Mier y Noriega@23.42,-100.12;Mérida@20.97,-89.62''')
linha('texas','US','''t 1812: Nacogdoches@31.6,-94.65;Goliad@28.67,-97.39;Trinity@30.95,-95.38;Victoria TX@28.81,-97.0;San Augustine@31.53,-94.11;Houston@29.76,-95.36
r 1812: San Antonio@29.42,-98.49;Laredo@27.51,-99.51;Bastrop@30.11,-97.32;Corpus Christi@27.8,-97.4;Austin@30.27,-97.74;Pearsall@28.89,-99.1''')
# ---- América do Sul
linha('venez','VE','''p 1810-1811, r 1812, p 1813-1814: La Asunción@11.03,-63.86;Porlamar@10.96,-63.85
p 1810-1811, r 1812, p 1813, r 1814: Caracas@10.49,-66.88;Valencia@10.16,-68.0;Barquisimeto@10.07,-69.32;San Carlos@9.66,-68.58;Guanare@9.04,-69.75;Ocumare@10.12,-66.78;Carora@10.17,-70.08;Cumaná@10.46,-64.17;Carúpano@10.67,-63.25;Río Chico@10.32,-65.98;El Tocuyo@9.79,-69.79;Mérida@8.6,-71.14;Trujillo@9.37,-70.44;Barcelona@10.13,-64.69;Barinas@8.62,-70.21;Bailadores@8.25,-71.83;San Cristóbal@7.77,-72.22;Maturín@9.75,-63.18;El Tigre@8.89,-64.25;Pariaguán@8.84,-64.71
p 1810-1811, r 1812-1814: Calabozo@8.93,-67.43;Zaraza@9.35,-65.32;Santa María de Ipire@8.81,-65.32;San Fernando de Apure@7.89,-67.47;Achaguas@7.78,-68.22;Guasdualito@7.24,-70.73;Mantecal@7.56,-69.14;Puerto Cabello@10.47,-68.01;Valle de la Pascua@9.22,-66.01
r 1810-1814: Ciudad Bolívar@8.12,-63.55;Upata@8.01,-62.4;El Dorado@6.71,-61.64;Ciudad Guayana@8.35,-62.65;Caicara@7.64,-66.17;Tucupita@9.06,-62.05;Maracaibo@10.64,-71.61;Coro@11.4,-69.67;Altagracia@10.71,-71.52;Puerto Cumarebo@11.49,-69.35;Machiques@10.06,-72.55;Punto Fijo@11.7,-70.2;Puerto Ayacucho@5.66,-67.6;Dabajuro@11.02,-70.68''')
linha('granada','CO,PA','''p 1810, c 1811-1813, p 1814: Bogotá@4.6,-74.08;Zipaquirá@5.02,-74.0;Honda@5.2,-74.74;Villavicencio@4.15,-73.64;Girardot@4.3,-74.8;Villeta@5.01,-74.47;Chocontá@5.15,-73.68;Mariquita@5.2,-74.89
p 1810-1814: Tunja@5.54,-73.36;Neiva@2.93,-75.28;Medellín@6.25,-75.56;Socorro@6.47,-73.26;Pamplona@7.38,-72.65;Quibdó@5.69,-76.66;Ibagué@4.44,-75.24;Cartago@4.75,-75.91;Bucaramanga@7.12,-73.12;Santa Fe de Antioquia@6.56,-75.83;Manizales@5.07,-75.52;Cali@3.44,-76.52;Buenaventura@3.88,-77.03;Yopal@5.34,-72.39;Arauca@7.08,-70.76;Tame@6.46,-71.74;Orocué@4.79,-71.34;Pore@5.73,-71.99;Mompós@9.24,-74.43;Magangué@9.24,-74.75;Montería@8.75,-75.88;Barranquilla@10.97,-74.78;Sincelejo@9.3,-75.4;Cartagena@10.4,-75.51;Duitama@5.83,-73.03
r 1810, p 1811-1812, r 1813, p 1814: Popayán@2.44,-76.61;El Bordo@2.11,-76.98
p 1810-1811, r 1812, p 1813-1814: San José de Cúcuta@7.89,-72.5
r 1810-1814: Santa Marta@11.24,-74.2;Riohacha@11.54,-72.91;Valledupar@10.46,-73.25;Ocaña@8.24,-73.35;El Banco@9.0,-73.97;Panamá@8.95,-79.53;Portobelo@9.55,-79.65;Santiago de Veraguas@8.1,-80.98;David@8.43,-82.43;Los Santos@7.93,-80.41;Penonomé@8.52,-80.36;Yaviza@8.16,-77.69;Pasto@1.21,-77.28;Ipiales@0.83,-77.64;La Unión@1.6,-77.13;Barbacoas@1.67,-78.14;Tumaco@1.8,-78.8''')
linha('quito','EC','''q 1810-1811: Quito@-0.22,-78.51;Ibarra@0.35,-78.12;Latacunga@-0.93,-78.62;Ambato@-1.25,-78.62;Riobamba@-1.67,-78.65;Guaranda@-1.59,-79.0;Tulcán@0.81,-77.72;Otavalo@0.23,-78.26;Santo Domingo de los Colorados@-0.25,-79.17
r 1810-1811: Guayaquil@-2.19,-79.89;Cuenca@-2.9,-79.0;Loja@-3.99,-79.2;Machala@-3.26,-79.96;Portoviejo@-1.05,-80.45;Azogues@-2.74,-78.85;Alausí@-2.2,-78.85;Babahoyo@-1.8,-79.53;Esmeraldas@0.97,-79.65;Macas@-2.31,-78.12;Quevedo@-1.02,-79.46''')
linha('altoperu','BO','''a 1811, r 1812-1814: Cochabamba@-17.38,-66.16;Quillacollo@-17.39,-66.28;Tarata@-17.61,-66.02;Aiquile@-18.2,-65.18;Mizque@-17.94,-65.34
a 1811-1814: Santa Cruz@-17.79,-63.18;Samaipata@-18.18,-63.87;Vallegrande@-18.49,-64.11;Warnes@-17.51,-63.17;Portachuelo@-17.35,-63.39;Camiri Norte@-19.4,-63.5
r 1811-1812, a 1813-1814: Padilla@-19.31,-64.3;Tarabuco Leste@-19.18,-64.6;Independencia@-17.08,-66.82;Inquisivi@-16.91,-67.14;Quime@-17.0,-67.22;Morochata@-17.23,-66.52
r 1811-1814: La Paz@-16.5,-68.15;Oruro@-17.97,-67.11;Potosí@-19.58,-65.75;Sucre@-19.03,-65.26;Tarija@-21.53,-64.73;Tupiza@-21.45,-65.72;Coroico@-16.19,-67.72;Chulumani@-16.41,-67.53;Trinidad@-14.83,-64.9;Uyuni@-20.46,-66.83;Villa Tunari@-16.97,-65.42;Tarapaya@-19.4,-65.8;Caracollo@-17.63,-67.22;Camargo@-20.64,-65.21;San Ignacio@-16.37,-60.96;Concepción BO@-16.13,-62.03;San José de Chiquitos@-17.85,-60.74;Roboré@-18.33,-59.76''')
linha('cusco','PE','''c 1814: Cusco@-13.52,-71.98;Abancay@-13.63,-72.88;Sicuani@-14.27,-71.23;Urubamba@-13.3,-72.12;Quillabamba@-12.86,-72.69;Puno@-15.84,-70.02;Ayaviri@-14.88,-70.59;Juliaca@-15.49,-70.13;Azángaro@-14.91,-70.2;Paucartambo@-13.32,-71.6;Espinar@-14.79,-71.41
r 1814: Lima@-12.05,-77.04;Huancayo@-12.07,-75.2;Ayacucho@-13.16,-74.22;Andahuaylas@-13.66,-73.38;Arequipa@-16.4,-71.54;Moquegua@-17.19,-70.93;Tacna@-18.01,-70.25;Nazca@-14.83,-74.94;Chivay@-15.64,-71.6;Desaguadero@-16.56,-69.04;Cerro de Pasco@-10.68,-76.26;Ica@-14.07,-75.73;Puquio@-14.69,-74.12;Huancavelica@-12.79,-74.97;Juli@-16.21,-69.46''')
linha('chile','CL','''c 1810-1811: Santiago@-33.45,-70.67;Valparaíso@-33.05,-71.62;La Serena@-29.9,-71.25;Talca@-35.43,-71.67;Chillán@-36.61,-72.1;Concepción@-36.82,-73.05;Los Ángeles@-37.47,-72.35;Valdivia@-39.81,-73.24;Osorno@-40.57,-73.14;Los Lagos@-39.86,-72.81;Copiapó@-27.37,-70.33
r 1810-1811: Ancud@-41.87,-73.83;Castro@-42.48,-73.76;Puerto Montt@-41.47,-72.94;Quellón@-43.12,-73.62
c 1812-1813: Santiago@-33.45,-70.67;Valparaíso@-33.05,-71.62;Copiapó@-27.37,-70.33;La Serena@-29.9,-71.25;Rancagua@-34.17,-70.74;Talca@-35.43,-71.67;Curicó@-34.98,-71.24;San Fernando@-34.58,-70.99
c 1812, r 1813: Chillán@-36.61,-72.1;San Carlos CL@-36.42,-71.96
c 1812-1813: Concepción@-36.82,-73.05;Cauquenes@-35.97,-72.32;Linares@-35.85,-71.6;Los Ángeles@-37.47,-72.35
r 1812-1813: Valdivia@-39.81,-73.24;Osorno@-40.57,-73.14;Ancud@-41.87,-73.83;Castro@-42.48,-73.76;Puerto Montt@-41.47,-72.94;Quellón@-43.12,-73.62;Los Lagos@-39.86,-72.81''')
# ---- saída
o=open('pontos36.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 1800-1814 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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
