"""Monta pontos37.txt: parte de quem mandava em cada cidade em 1800 (pontos37_base.txt, tirado de ../bloco1800/pontos36.txt), troca a facção
nas que mudaram de mão em 1789-1799 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections
Y0,Y1=1789,1799
FORA={'india','ceilao'}   # regiões refeitas aqui
TIRA={('nacoes',x) for x in('Zanesville','Chillicothe','Cleveland Leste','Youngstown','Lawrenceburg')}|{('nacoes','Buffalo')}
base=[]
for l in open('pontos37_base.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';') if (r,x.split('@')[0]) not in TIRA]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 1800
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
linha('ao','SL','sl 1792-1799: Freetown@8.48,-13.23')
# ---- Bálcãs
muda('servia','''1789-1790 a: Belgrade;Šabac;Smederevo;Požarevac;Valjevo;Jagodina;Ćuprija;Svilajnac;Aranđelovac;Obrenovac;Kragujevac;Gornji Milanovac;Petrovac;Krupanj;Loznica;Kladovo;Negotin;Majdanpek;Paraćin''')
muda('vidin','''1789-1793 io: Vidin;Lom;Belogradchik;Oryahovo;Kozloduy;Montana
1794-1796 io: Oryahovo;Kozloduy;Montana''')
muda('janina','''1798-1799 ali: Preveza''')
# ---- França: Vendeia
linha('vendeia','FR','''v 1793: Legé@46.89,-1.6;Challans@46.85,-1.88;Palluau@46.81,-1.62;Aizenay@46.74,-1.61;Le Poiré@46.77,-1.51;Rocheservière@46.94,-1.51;Belleville@46.78,-1.43;Les Lucs@46.84,-1.49;Noirmoutier@47.0,-2.24
v 1794: Legé@46.89,-1.6;Belleville@46.78,-1.43;Le Poiré@46.77,-1.51;Rocheservière@46.94,-1.51;Les Lucs@46.84,-1.49;Montaigu Leste@46.95,-1.15;Maulévrier@47.01,-0.76;Les Herbiers@46.87,-1.01;Châtillon@46.94,-0.67
f 1793-1794: Nantes@47.22,-1.55;Les Sables@46.5,-1.78;Luçon@46.45,-1.17;Fontenay@46.47,-0.81;Machecoul@47.0,-1.82;Beauvoir@46.91,-2.05;Bourgneuf@47.04,-1.95;Saint-Gilles@46.7,-1.94;La Roche Sul@46.58,-1.4;Clisson@47.09,-1.28;Chantonnay@46.69,-1.05;Saumur@47.26,-0.08;Angers@47.47,-0.55;Bressuire@46.84,-0.49;Thouars@46.98,-0.21;Vihiers@47.15,-0.53;Paimboeuf@47.29,-2.03;Saint-Philbert@47.04,-1.64
f 1793: Montaigu@46.97,-1.31;Cholet@47.06,-0.88;Les Herbiers@46.87,-1.01;Châtillon@46.94,-0.67;Mortagne@46.99,-0.95
f 1794: Noirmoutier@47.0,-2.24;Challans@46.85,-1.88;Cholet@47.06,-0.88;Mortagne@46.99,-0.95;Montaigu@46.98,-1.33;Aizenay@46.74,-1.61''')
# ---- Renânia: f = tropas francesas; e = Sacro Império (austríacos e prussianos)
linha('reno','DE','''f 1792, e 1793, f 1794, e 1795-1796: Mainz Oeste@49.97,8.2;Bingen@49.96,7.92;Oppenheim@49.86,8.36;Worms@49.63,8.36;Alzey@49.75,8.12;Ingelheim@49.97,8.06
f 1792, e 1793, f 1794, e 1795, f 1796: Speyer@49.32,8.43;Frankenthal@49.53,8.35;Neustadt@49.35,8.14;Grünstadt@49.56,8.17;Dürkheim@49.46,8.17;Bad Kreuznach@49.84,7.86;Ludwigshafen@49.48,8.44
e 1792-1793, f 1794, e 1795, f 1796: Kaiserslautern@49.44,7.77;Kirchheimbolanden@49.67,8.01;Otterberg@49.5,7.77
e 1792, f 1793-1796: Saarbrücken@49.23,7.0;Zweibrücken@49.25,7.37;Homburg@49.33,7.33;Blieskastel@49.24,7.25;Neunkirchen@49.35,7.18;Ottweiler@49.4,7.16;Bad Bergzabern@49.1,8.0;Landau@49.2,8.11
e 1792-1793, f 1794-1796: Pirmasens@49.2,7.61;Kusel@49.54,7.4;Trier@49.76,6.64;Koblenz@50.355,7.58;Wittlich@49.99,6.89;Mayen@50.33,7.22;Cochem@50.15,7.17;Bernkastel@49.92,7.07;Prüm@50.21,6.42;Daun@50.2,6.83;Boppard@50.23,7.59;Köln@50.94,6.95;Bonn@50.73,7.09;Neuss@51.2,6.69;Krefeld@51.33,6.57;Moers@51.45,6.63;Kleve@51.79,6.14;Geldern@51.52,6.32;Jülich Leste@50.92,6.45;Mönchengladbach@51.19,6.44;Düren@50.8,6.5;Euskirchen@50.66,6.79;Simmern@49.98,7.52;Idar-Oberstein@49.71,7.31;Merzig@49.44,6.64;Sankt Wendel@49.47,7.17;Bitburg@49.97,6.52;Saarburg@49.61,6.55;Blankenheim@50.44,6.65;Meisenheim@49.71,7.67;Andernach@50.44,7.4;Xanten@51.66,6.45;Heinsberg@51.06,6.1
f 1792, e 1793, f 1794-1796: Aachen@50.78,6.08;Eschweiler@50.82,6.26;Monschau@50.55,6.24;Geilenkirchen@50.96,6.12
e 1794: Mainz@50.0,8.27''')
# ---- Holanda: sul dos rios ocupado em dezembro de 1794
linha('holanda','NL','''f 1794: 's-Hertogenbosch@51.69,5.3;Nijmegen@51.84,5.86;Maastricht@50.85,5.69;Venlo@51.37,6.17;Roermond@51.19,5.99;Eindhoven@51.44,5.48;Tilburg@51.56,5.09;Hulst@51.28,4.05;Terneuzen@51.33,3.83;Sluis@51.31,3.39;Grave@51.76,5.74;Helmond@51.48,5.66;Weert@51.25,5.71;Sittard@51.0,5.87
h 1794: Breda@51.59,4.78;Bergen op Zoom@51.5,4.29;Tholen@51.53,4.22;Middelburg@51.5,3.61;Vlissingen@51.45,3.58;Goes@51.5,3.89;Willemstad@51.69,4.44;Geertruidenberg@51.7,4.86;Heusden Norte@51.76,5.13;Gorinchem@51.83,4.97;Tiel@51.89,5.43;Arnhem@51.98,5.91;Rotterdam@51.92,4.48;Utrecht@52.09,5.12;Zevenaar@51.93,6.07;Steenbergen@51.58,4.32;Zaltbommel@51.81,5.25''')
# ---- Pirineus: 1793 (e = Espanha no Rossilhão) e 1794 (f = França na Catalunha e em Guipúscoa)
linha('pirineus','ES,FR','''f 1794: Figueres@42.27,2.96;La Jonquera@42.42,2.87;Llançà@42.36,3.15;Camprodon@42.31,2.37;Maçanet@42.39,2.75;Castelló d'Empúries Norte@42.32,3.05;San Sebastián@43.32,-1.98;Hondarribia@43.36,-1.79;Tolosa@43.13,-2.08;Irun@43.34,-1.79;Azpeitia Leste@43.18,-2.15;Bera@43.28,-1.68;Elizondo@43.15,-1.52
e 1794: Roses@42.27,3.18;Girona@41.98,2.82;Banyoles@42.12,2.77;Olot@42.18,2.49;Puigcerdà Sul@42.33,1.93;Ripoll@42.2,2.19;L'Escala@42.12,3.13;Bàscara@42.16,2.91;Besalú@42.2,2.7;Pamplona@42.82,-1.64;Bilbao@43.26,-2.93;Vitoria@42.85,-2.67;Bergara@43.12,-2.41;Mutriku@43.31,-2.38;Lekunberri@43.0,-1.89;Zumaia@43.3,-2.25;Roncesvalles@43.01,-1.32;Ochagavía@42.91,-1.09;Isaba@42.86,-0.92;Canfranc@42.72,-0.53;Jaca@42.57,-0.55;Bielsa@42.63,0.22;Vielha@42.7,0.79;Esterri@42.63,1.12''')
linha('rossilhao','FR','''e 1793: Céret@42.49,2.75;Collioure@42.53,3.08;Port-Vendres@42.52,3.1;Argelès@42.55,3.02;Le Perthus@42.46,2.86;Le Boulou@42.52,2.84;Banyuls@42.48,3.13;Prats-de-Mollo@42.4,2.48;Arles-sur-Tech@42.46,2.63;Elne@42.6,2.97
f 1793: Perpignan@42.7,2.9;Prades@42.62,2.42;Thuir@42.63,2.76;Rivesaltes@42.77,2.87;Villefranche@42.59,2.37;Mont-Louis@42.51,2.12;Canet@42.7,3.02;Vinça@42.65,2.53''')
# ---- Itália, 1798: nada; Irã até 1791
linha('persia','IR','''z 1789-1790: Shiraz@29.6,52.54;Bushehr@28.97,50.84;Kazerun@29.62,51.65;Firuzabad@28.84,52.57;Jahrom@28.5,53.56;Fasa@28.94,53.65;Lar@27.68,54.34;Abadeh Sul@30.85,52.9;Marvdasht@29.87,52.8;Darab@28.75,54.54;Neyriz@29.2,54.33;Behbahan@30.6,50.24
q 1789-1790: Tehran@35.69,51.39;Isfahan@32.65,51.67;Qom@34.64,50.88;Kashan@33.98,51.44;Hamadan@34.8,48.51;Qazvin@36.28,50.0;Rasht@37.28,49.58;Sari@36.56,53.06;Gorgan@36.84,54.44;Shahrud@36.42,54.97;Semnan@35.58,53.39;Yazd@31.9,54.37;Zanjan@36.68,48.5;Shahr-e Kord@32.33,50.86;Kermanshah@34.31,47.07;Sanandaj@35.31,47.0;Khorramabad@33.49,48.36;Shushtar@32.05,48.86;Ahvaz@31.32,48.68;Kerman@30.28,57.08;Sirjan@29.45,55.68;Rafsanjan@30.41,55.99;Bam@29.11,58.36;Birjand@32.87,59.22;Zahedan@29.5,60.86;Iranshahr@27.2,60.69;Tabas@33.6,56.92;Sabzevar@36.21,57.68;Bojnurd@37.47,57.33;Bandar Abbas@27.18,56.27;Minab@27.15,57.08;Jask@25.64,57.77;Miandoab Sul@36.3,46.27;Yasuj@30.67,51.59;Shahreza@32.03,51.87
a 1789-1790: Tabriz@38.08,46.29;Urmia@37.55,45.08;Khoy@38.55,44.95;Ardabil@38.25,48.29;Ahar@38.48,47.07;Marand@38.43,45.77;Maragheh@37.39,46.24;Maku@39.29,44.52;Salmas@38.2,44.77;Khalkhal@37.62,48.53;Sarab@37.94,47.54;Meshginshahr@38.4,47.68;Miandoab@36.97,46.11''')
# ---- Península Arábica: Hasa e Catar
linha('hasa','SA','''k 1789-1792, d 1793-1799: Hofuf@25.38,49.59;Dammam@26.43,50.1;Jubail@27.0,49.65;Qatif@26.56,50.0;Abqaiq@25.93,49.67;Nariyah@27.47,48.49;Khafji@28.44,48.49;Uqair@25.64,50.21;Qaryat al-Ulya@27.55,47.7;Udayliyah@25.1,49.3
d 1789-1799: Riyadh@24.69,46.72;Diriyah@24.73,46.57;Majmaah@25.9,45.34;Buraydah@26.33,43.97;Kharj@24.15,47.31;Haradh@24.24,49.05;Hafar al-Batin@28.43,45.97;Rumah@25.56,47.16;Zulfi@26.3,44.8;Ha'il@27.52,41.69;Haradh Norte@24.8,48.4;Al-Aflaj@22.3,46.73;Wadi ad-Dawasir@20.5,45.2''')
# ---- Índia: Companhia (b), maratas (m), Awadh (a), Nepal (n), Garhwal (g), Kumaon (ku), colinas (h), sikhs (mi, mw, s), Hyderabad (hy), Mysore (my) e reinos do sul
_ant=open('../b36/pontos36.txt').read().splitlines()   # as cidades do norte da Índia em 1800
def norte(fora):
    for l in _ant:
        if not l.startswith('india|'): continue
        r,cc,f,an,t=l.split('|'); a,b=map(int,an.split('-'))
        if a<=1800<=b:
            x=[c for c in t.split(';') if c.split('@')[0] not in fora]
            if x: novo.append((r,cc,f,Y0,Y1,';'.join(x)))
HYD='Aurangabad@19.88,75.34;Jalna@19.84,75.88;Bid@18.99,75.76;Osmanabad@18.18,76.04;Latur@18.4,76.57;Nanded@19.15,77.3;Parbhani@19.26,76.77;Akola@20.7,77.0;Amravati@20.93,77.75;Ellichpur@21.26,77.51;Yavatmal@20.39,78.13;Buldhana@20.53,76.18;Adilabad@19.67,78.53;Nizamabad@18.67,78.1;Hyderabad@17.38,78.47;Gulbarga@17.33,76.83;Raichur@16.2,77.36;Bidar@17.91,77.52;Warangal@17.98,79.6;Khammam@17.25,80.15;Karimnagar@18.44,79.13;Bhadrachalam@17.67,80.89;Sironcha@18.84,79.96'
SUL='Bellary@15.14,76.92;Koppal@15.35,76.15;Karwar@14.81,74.13;Sirsi@14.62,74.84;Chitradurga@14.23,76.4'
nomes=lambda t:{c.split('@')[0] for c in t.split(';')}
norte(nomes(HYD)|nomes(SUL)|{'Dharwad','Hubli','Bagalkot','Almora','Pithoragarh','Bageshwar','Ranikhet','Champawat','Dharchula','Munsiari','Nainital','Hansi','Hisar','Rohtak','Lahore','Gujranwala','Sambalpur','Bargarh','Banda','Hamirpur','Panna','Chhatarpur','Kalinjar'})
linha('india','IN,PK,NP','hy 1789-1797, b 1798-1799: '+HYD+'''
hy 1789-1797, b 1798-1799: Mahbubnagar@16.74,77.99;Nalgonda@17.05,79.27;Adoni@15.63,77.27;Kurnool@15.83,78.04;Nandyal@15.48,78.48;Solapur Leste@17.5,76.5;Yadgir@16.77,77.14;Lingsugur@16.16,76.52
my 1789-1791, hy 1792-1797, b 1798-1799: Koppal@15.35,76.15;Cuddapah@14.47,78.82;Jammalamadugu@14.85,78.38;Proddatur@14.75,78.55
my 1789-1798, b 1799: Bellary@15.14,76.92;Gooty@15.12,77.63;Anantapur@14.68,77.6;Penukonda@14.08,77.6;Gurramkonda@13.78,78.58;Madanapalle@13.55,78.5;Chitradurga@14.23,76.4;Mysore@12.3,76.65;Seringapatam@12.42,76.69;Shimoga@13.93,75.57;Nagar@13.82,75.03;Tumkur@13.34,77.1;Chikmagalur@13.32,75.77;Hassan@13.0,76.1;Mangalore@12.87,74.84;Udupi@13.34,74.75;Honavar@14.28,74.44;Karwar@14.81,74.13;Sirsi@14.62,74.84;Sadashivgad@14.85,74.12;Kundapura@13.63,74.69;Sagara@14.17,75.03;Davangere@14.46,75.92;Tirthahalli@13.69,75.24;Kollegal@12.15,77.11;Satyamangalam@11.5,77.24;Erode@11.34,77.72;Karur@10.96,78.08;Dharapuram@10.73,77.53;Wayanad@11.6,76.08;Bhavani@11.45,77.68;Hiriyur@13.94,76.61;Harihar@14.51,75.8;Gundlupet@11.81,76.69
my 1789-1790, b 1791, my 1792-1798, b 1799: Bangalore@12.97,77.59;Kolar@13.14,78.13;Hosur@12.74,77.83;Savandurga@12.92,77.29;Chikballapur@13.43,77.73
my 1789, b 1790, my 1791-1798, b 1799: Coimbatore@11.02,76.96;Pollachi@10.66,77.01
my 1789, b 1790-1799: Palghat@10.78,76.65;Calicut@11.25,75.78;Cannanore@11.87,75.37;Dindigul@10.36,77.98;Palani@10.45,77.52;Ponnani@10.77,75.93;Malappuram@11.07,76.07;Kasaragod@12.5,75.0;Tellicherry Leste@11.8,75.6
my 1789-1791, b 1792-1799: Salem@11.66,78.15;Dharmapuri@12.13,78.16;Krishnagiri@12.52,78.21;Namakkal@11.22,78.17;Attur@11.6,78.6;Tirupattur@12.5,78.57
my 1789-1790, m 1791-1799: Dharwad@15.46,75.01;Hubli@15.36,75.12;Haveri@14.79,75.4;Savanur@14.97,75.33;Gadag@15.43,75.63;Ranebennur@14.62,75.63
m 1789-1799: Badami@15.92,75.68;Bagalkot@16.18,75.7;Gajendragad@15.74,75.97;Kittur@15.6,74.79
cg 1789, b 1790-1799: Madikeri@12.42,75.74;Virajpet@12.2,75.8;Somwarpet@12.6,75.85
co 1789-1790, b 1791-1799: Cochin@9.97,76.28;Thrissur@10.53,76.21;Ernakulam@9.98,76.3;Chalakudy@10.3,76.33;Kunnamkulam@10.65,76.07;Chittur@10.7,76.74
tr 1789-1794, b 1795-1799: Trivandrum@8.52,76.94;Quilon@8.89,76.61;Alleppey@9.5,76.34;Kottayam@9.59,76.52;Nagercoil@8.18,77.43;Padmanabhapuram@8.25,77.33;Peermade@9.57,76.98;Pathanamthitta@9.26,76.79;Thodupuzha@9.9,76.71;Munnar@10.09,77.06;Aluva@10.11,76.35;Attingal@8.7,76.81;Shencottah@8.97,77.25
th 1789-1798, b 1799: Thanjavur@10.79,79.14;Kumbakonam@10.96,79.39;Mayiladuthurai@11.1,79.65;Mannargudi@10.67,79.45;Pattukkottai@10.42,79.32;Thiruvarur@10.77,79.64;Orathanadu@10.63,79.25
c 1789-1799: Arcot@12.9,79.33;Vellore@12.92,79.13;Tiruchirappalli@10.79,78.7;Madurai@9.93,78.12;Tirunelveli@8.73,77.7;Ramanathapuram@9.37,78.83;Sivaganga@9.85,78.48;Nellore@14.44,79.99;Ongole@15.5,80.05;Tiruvannamalai@12.23,79.07;Gingee@12.25,79.42;Pudukkottai@10.38,78.82;Tenkasi@8.96,77.31;Virudhunagar@9.58,77.96;Theni@10.01,77.48;Perambalur@11.23,78.88;Villupuram@11.94,79.49;Chittoor@13.22,79.1;Kovilpatti@9.17,77.87;Tuticorin@8.8,78.14;Vriddhachalam@11.51,79.32;Tirupati@13.63,79.42;Kavali@14.91,79.99
b 1789-1799: Madras@13.08,80.27;Chingleput@12.69,79.98;Guntur@16.3,80.44;Masulipatam@16.18,81.13;Vijayawada@16.51,80.63;Cuddalore@11.75,79.77;Eluru@16.71,81.1;Narasaraopet@16.23,80.05
ku 1789, n 1790-1799: Almora@29.6,79.66;Pithoragarh@29.58,80.22;Bageshwar@29.84,79.77;Ranikhet@29.64,79.43;Champawat@29.34,80.09;Dharchula@29.85,80.54;Munsiari@30.07,80.24;Nainital@29.39,79.46
m 1789-1797, t 1798-1799: Hansi@29.1,75.97;Hisar@29.15,75.72;Rohtak@28.9,76.59
mi 1789-1797, d 1798, s 1799: Lahore@31.55,74.34
mi 1789-1798, s 1799: Gujranwala@32.16,74.19
sa 1789-1799: Sambalpur@21.47,83.97;Bargarh@21.33,83.62;Rairakhol@21.07,84.35
bu 1789-1790, m 1791-1799: Banda@25.48,80.33;Hamirpur@25.95,80.15;Panna@24.72,80.19;Chhatarpur@24.91,79.59;Kalinjar@25.0,80.49;Mahoba@25.29,79.87;Ajaigarh@24.9,80.26''')
linha('doti','NP','''dt 1789, n 1790-1799: Dipayal@29.26,80.94;Dadeldhura@29.3,80.58;Baitadi@29.53,80.42;Darchula Leste@29.85,80.75;Chainpur@29.55,81.2;Mangalsen@29.15,81.28;Dhangadhi Norte@28.9,80.65
n 1789-1799: Tikapur@28.52,81.12;Gulariya@28.23,81.35;Dailekh@28.84,81.71;Jumla@29.27,82.18;Surkhet@28.6,81.62;Simikot@29.97,81.83;Nepalgunj Norte@28.2,81.7;Jajarkot@28.7,82.2''')
linha('ceilao','LK','''k 1789-1799: Kandy@7.29,80.64;Badulla@6.99,81.06;Matale@7.47,80.62;Nuwara Eliya@6.97,80.77;Ratnapura@6.68,80.4;Kegalle@7.25,80.35;Kurunegala@7.49,80.36;Dambulla@7.86,80.65;Anuradhapura@8.31,80.4;Polonnaruwa@7.94,81.0;Monaragala@6.87,81.35;Mahiyangana@7.32,80.99;Wellawaya@6.74,81.1;Bibile@7.16,81.22;Medawachchiya@8.54,80.49;Ampara Oeste@7.28,81.5;Balangoda@6.65,80.7
h 1789-1795, c 1796-1799: Colombo@6.93,79.85;Negombo@7.21,79.84;Chilaw@7.58,79.8;Puttalam@8.03,79.83;Hambantota@6.12,81.12;Matara@5.95,80.55;Galle@6.03,80.22;Kalutara@6.58,79.96;Gampaha@7.09,80.0;Horana@6.72,80.06;Akuressa@6.1,80.48;Tissamaharama@6.28,81.29
h 1789-1794, c 1795-1799: Mannar@8.98,79.91;Jaffna@9.67,80.01;Kilinochchi@9.39,80.4;Mullaitivu@9.27,80.81;Trincomalee@8.57,81.23;Batticaloa@7.72,81.7;Kalmunai@7.41,81.83;Pottuvil@6.87,81.83;Vavuniya@8.75,80.5''')
muda('vietna','''1789-1792 t: Nha Trang;Tuy Hòa;Đà Lạt;Buôn Ma Thuột
1793-1798 t: Tuy Hòa
1789-1798 t: Quy Nhơn;Phù Mỹ''')
# ---- Egito: em dezembro de 1798 Desaix chegava a Girga; Murad Bey tinha o resto do sul
muda('egito','''1798 m: Qena;Luxor;Esna;Edfu;Aswan;Kom Ombo;Nag Hammadi;Kharga;Abu Simbel;Marsa Alam;Quseir;Mut;Farafra
1789-1797 e: Girga;Sohag;Qena;Luxor;Esna;Edfu;Aswan;Kom Ombo;Nag Hammadi;Kharga;Abu Simbel;Marsa Alam;Quseir;Mut''')
# ---- América do Norte: até o tratado de Greenville (agosto de 1795) quase todo o Ohio era indígena
muda("nacoes",'''1789-1794 oh: Dayton;Columbus;Springfield OH
1789-1793 mi: Fort Wayne
1789-1794 mi: Richmond IN''')
linha('nacoes','US','''eu 1795-1799: Zanesville@39.94,-82.01;Chillicothe@39.33,-82.98;Cleveland Leste@41.55,-81.3;Youngstown@41.1,-80.65;Cleveland Centro@41.47,-81.64;Lawrenceburg@39.09,-84.85
eu 1789-1799: Buffalo@42.89,-78.88
oh 1789-1794: Zanesville@39.94,-82.01;Chillicothe@39.33,-82.98;Cleveland Leste@41.55,-81.3;Youngstown@41.1,-80.65;Lawrenceburg@39.09,-84.85
oh 1789-1794: Zanesville Norte@40.05,-82.0;Chillicothe Norte@39.4,-83.0;Canton OH@40.8,-81.38;Cleveland Centro@41.48,-81.68;Akron Leste@41.05,-81.4;Lancaster OH@39.72,-82.6;Newark OH@40.06,-82.4;Hillsboro OH@39.2,-83.61;Wilmington OH@39.45,-83.83;Coshocton@40.27,-81.86;New Philadelphia@40.49,-81.45;Xenia@39.68,-83.93;Circleville@39.6,-82.95;Ravenna OH@41.16,-81.24;Logan OH@39.54,-82.41;Jackson OH@39.05,-82.64;Ashtabula@41.87,-80.79;Warren OH@41.24,-80.82;Cambridge OH Oeste@40.02,-81.75;Portsmouth Norte@38.95,-83.0;Washington CH@39.54,-83.44
eu 1789-1794: Marietta Centro@39.42,-81.46;Gallipolis@38.81,-82.2;Cincinnati Leste@39.1,-84.4;Losantiville@39.12,-84.5;Steubenville@40.36,-80.63;Pomeroy@39.03,-82.03;Hamilton OH@39.3,-84.56;Maysville@38.64,-83.74;Athens OH Sul@39.25,-81.8''')
# ---- Saint-Domingue: r = república francesa, b = britânicos, e = espanhóis; em 1799 t = Toussaint, g = Rigaud
linha('saintdomingue','HT','''r 1793-1798, t 1799: Cap-Français@19.76,-72.2;Port-de-Paix@19.94,-72.83;Limbé@19.71,-72.4;Tortuga@20.03,-72.75
e 1793, r 1794-1798, t 1799: Gonaïves@19.45,-72.69;Dondon@19.52,-72.24;Marmelade@19.52,-72.35;Ennery@19.49,-72.48;Hinche@19.15,-72.01;Saint-Michel@19.37,-72.33;Grande-Rivière@19.58,-72.17;Gros-Morne@19.67,-72.68;Plaisance@19.6,-72.47
e 1793-1795, r 1796-1798, t 1799: Fort-Dauphin@19.67,-71.84;Ouanaminthe@19.55,-71.72;Vallière@19.44,-71.92
b 1793-1797, r 1798, t 1799: Môle Saint-Nicolas@19.8,-73.38;Saint-Marc@19.11,-72.69;Arcahaie@18.77,-72.51;Jean-Rabel@19.85,-73.19;Montrouis@18.95,-72.7
b 1793-1797, r 1798, g 1799: Jérémie@18.65,-74.12;Dame-Marie@18.56,-74.42;Pestel@18.54,-73.79;Corail@18.57,-73.89
r 1793, b 1794-1797, r 1798, t 1799: Port-au-Prince@18.54,-72.34;Gonâve@18.84,-73.05;Gonâve Sul@18.76,-72.95;Croix-des-Bouquets@18.58,-72.23
e 1793, r 1794-1795, b 1796, r 1797-1798, t 1799: Mirebalais@18.83,-72.11;Lascahobas@18.83,-71.94
e 1793, r 1794-1798, t 1799: Verrettes@19.05,-72.47;Petite-Rivière@19.13,-72.48
b 1793, r 1794-1798, t 1799: Léogâne@18.51,-72.63
r 1793-1798, g 1799: Les Cayes@18.19,-73.75;Jacmel@18.23,-72.53;Aquin@18.28,-73.39;Miragoâne@18.45,-73.09;Petit-Goâve@18.43,-72.87;Tiburon@18.33,-74.4;Port-Salut@18.08,-73.92;Bainet@18.18,-72.75;Côtes-de-Fer@18.18,-73.0
r 1793-1798, t 1799: Kenscoff@18.45,-72.29;Fonds-Verrettes@18.39,-71.86''')
# ---- saída
o=open('pontos37.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 1789-1799 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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
