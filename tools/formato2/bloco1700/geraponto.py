"""Monta pontos42.txt: parte de quem mandava em cada cidade em 1715 (base1715.txt, tirado de ../bloco1715/pontos41.txt), troca a facção
nas que mudaram de mão em 1700-1714 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections
Y0,Y1=1700,1714
FORA={'cauc','corsega','escocia','paraguai','levante'}   # sem divisão neste período
base=[]
for l in open('base1715.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 1715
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
# ---- África: Denkyira até a derrota de Feyiase (1701); Kong desde 1710; Ségou desde 1712
muda('ao',"""1700 ax0: Kumasi;Mampong;Bekwai;Ejura;Konongo;Agogo
1700 dk: Tarkwa;Dunkwa;Obuasi;Goaso;Bibiani
1700-1709 x: Dabakala;Katiola;Kong;Ferkessédougou;Téhini
1700-1711 x: Ségou;San;Markala;Barouéli;Niono;Bla;Mopti;Djénné;Ténenkou""")
# ---- Afeganistão: Mirwais toma Kandahar em abril de 1709
muda('afeg','1700-1708 p: Kandahar;Qalat;Spin Boldak;Lashkar Gah;Tarinkot;Musa Qala;Panjwayi')
# ---- Hà Tiên: Mạc Cửu passa à proteção dos Nguyễn em 1708
muda('vietna','1700-1707 cj: Hà Tiên;Phú Quốc;Rạch Giá;Cà Mau;Bạc Liêu')
# ---- Java: domínio de Surapati em Pasuruan até 1706-1707; leste de Madura e Priangan oriental cedidos à VOC em 1705
muda('java','1700-1706 su: Pasuruan;Malang;Probolinggo;Lumajang\n1700-1704 m: Sumenep;Tasikmalaya;Garut')
# ---- Índia: guerra entre mogóis e maratas até 1707; nababo de Arcot de fato desde 1710; Ramnad livre de Madurai desde 1702; Farrukhabad fundada em 1714; Cuddapah desde 1714
muda('india',"""1700-1706 mw: Pune;Satara;Kolhapur;Solapur;Belgaum;Wai;Karad;Baramati;Pandharpur;Miraj;Kittur
1700-1701 na: Ramanathapuram;Sivaganga
1700-1713 mg: Etawah;Farrukhabad;Mainpuri;Etah
1700-1713 mg: Gurramkonda;Madanapalle;Cuddapah;Jammalamadugu;Proddatur""")
for b_ in base:
    if b_[0]=='india' and b_[2]=='c': muda('india','1700-1709 mg: '+b_[3].split('@')[0].split('#')[0])
# ---- Hetmanato em 31/12/1708: cidades com guarnição sueca ou de Mazepa
muda('hetman','1708 sw: Romny;Hadiach;Pryluky')
linha('hetman','UA,RU','h 1700-1707, sw 1708, h 1709-1714: Lokhvytsia@50.36,33.27')
# ---- Margem direita do Dniepre: cossacos de Paliy (1702-1704), Hetmanato e tropas russas (1704-1714), Polônia
linha('dnipro','UA',"""pl 1700-1701, pa 1702-1703, h 1704-1713, pl 1714: Bila Tserkva@49.8,30.11;Fastiv@50.08,29.92;Bohuslav@49.55,30.88;Korsun@49.42,31.26
pl 1700-1703, h 1704-1713, pl 1714: Kaniv@49.75,31.46;Cherkasy@49.44,32.06;Smila@49.22,31.88;Chyhyryn@49.08,32.66;Uman@48.75,30.22;Zvenyhorodka@49.08,30.96
pl 1700-1714: Berdychiv@49.9,28.6;Zhytomyr@50.25,28.66;Vinnytsia@49.23,28.47;Nemyriv@48.97,28.84;Bratslav@48.82,28.94;Kamianets-Podilskyi@48.68,26.58;Bar@49.08,27.68;Lviv@49.84,24.03;Rivne@50.62,26.25;Korosten@50.95,28.65;Ovruch@51.32,28.8;Chornobyl@51.27,30.22;Lutsk@50.75,25.34;Haisyn@48.81,29.39;Skvyra@49.73,29.66;Malyn@50.77,29.24;Mohyliv-Podilskyi@48.45,27.8""")
# ---- Báltico: Narva e Tartu em 1704; Finlândia do sul em 1713
linha('balt','EE,LV',"""s 1702-1703, r 1704-1709: Narva@59.38,28.19;Tartu@58.38,26.72;Jõhvi@59.36,27.42;Mustvee@58.85,26.94;Põlva@58.05,27.07
s 1702-1709: Tallinn@59.44,24.75;Pärnu@58.39,24.5;Riga@56.95,24.11;Cēsis@57.31,25.27;Valmiera@57.54,25.43;Viljandi@58.36,25.59;Paide@58.89,25.56;Kuressaare@58.25,22.49;Haapsalu@58.94,23.54;Valga@57.78,26.05;Rakvere@59.35,26.36;Alūksne@57.42,27.05;Gulbene@57.17,26.75;Madona@56.85,26.22;Kärdla@59.0,22.75;Põltsamaa@58.65,25.97;Limbaži@57.51,24.71""")
linha('finl','FI',"""r 1713: Helsinki@60.17,24.94;Porvoo@60.39,25.66;Hämeenlinna@61.0,24.46;Turku@60.45,22.27;Tampere@61.5,23.76;Lahti@60.98,25.66;Hamina@60.57,27.2;Lappeenranta@61.06,28.19;Pori@61.49,21.8;Kouvola@60.87,26.7;Uusikaupunki@60.8,21.41;Raseborg@59.97,23.43
s 1713: Vaasa@63.1,21.62;Oulu@65.01,25.47;Kuopio@62.89,27.68;Savonlinna@61.87,28.88;Mikkeli@61.69,27.27;Jyväskylä@62.24,25.75;Kokkola@63.84,23.13;Kajaani@64.22,27.73;Joensuu@62.6,29.76;Kristinestad@62.27,21.38;Seinäjoki@62.79,22.84;Virrat@62.24,23.77""")
# ---- Escânia: desembarque dinamarquês de novembro de 1709
linha('escania','SE',"""d 1709: Helsingborg@56.05,12.7;Ängelholm@56.24,12.86;Åstorp@56.13,12.95;Klippan@56.13,13.13;Svalöv@55.91,13.11
s 1709: Malmö@55.6,13.0;Landskrona@55.87,12.83;Lund@55.7,13.19;Ystad@55.43,13.82;Kristianstad@56.03,14.16;Hässleholm@56.16,13.77;Laholm@56.51,13.04;Halmstad@56.67,12.86;Hörby@55.85,13.66;Eslöv@55.84,13.3;Trelleborg@55.38,13.16;Markaryd@56.46,13.6;Båstad@56.43,12.85""")
# ---- Baçorá: ocupação persa de 1697 a março de 1701
linha('basra','IQ',"""p 1700: Basra@30.51,47.78;Az Zubayr@30.39,47.7;Al-Qurnah@31.02,47.43;Al-Faw@29.97,48.47
o 1700: Nasiriyah@31.05,46.26;Amarah@31.84,47.15;Samawah@31.31,45.28;Shatrah@31.41,46.17;Al-Rumaila@30.6,47.0;Al-Majar@31.57,47.17""")
# ---- Hungria: confederados de Rákóczi (r) e Habsburgo (h)
linha('hung','HU,SK,RO,UA',"""r 1703-1710: Mukachevo@48.44,22.72;Uzhhorod@48.62,22.29;Khust@48.18,23.3;Berehove@48.2,22.65;Nyíregyháza@47.96,21.72;Sátoraljaújhely@48.4,21.66;Trebišov@48.63,21.72;Carei@47.69,22.47;Baia Mare@47.66,23.57;Debrecen@47.53,21.63;Sighetu Marmației@47.93,23.89;Mátészalka@47.95,22.32;Humenné@48.94,21.91
h 1703, r 1704-1710: Košice@48.72,21.26
h 1703, r 1704-1709, h 1710: Prešov@49.0,21.24
h 1703-1704, r 1705-1710: Satu Mare@47.79,22.88
h 1703, r 1704-1709, h 1710: Nové Zámky@47.99,18.16
r 1703-1709, h 1710: Miskolc@48.1,20.79;Tokaj@48.12,21.41;Eger@47.9,20.37;Gyöngyös@47.78,19.93;Szolnok@47.17,20.18;Karcag@47.32,20.93;Lučenec@48.33,19.67;Rimavská Sobota@48.38,20.02;Rožňava@48.66,20.53;Levoča@49.03,20.59;Kežmarok@49.13,20.43;Salgótarján@48.1,19.8;Szécsény@48.08,19.52;Bardejov@49.29,21.27
r 1703-1707, h 1708-1710: Banská Bystrica@48.74,19.15;Zvolen@48.58,19.13;Žilina@49.22,18.74;Martin@49.06,18.92;Levice@48.22,18.6;Topoľčany@48.56,18.17;Ružomberok@49.08,19.3;Prievidza@48.77,18.62;Banská Štiavnica@48.46,18.9
h 1703, r 1704-1707, h 1708-1710: Nitra@48.31,18.09
r 1703-1708, h 1709-1710: Kecskemét@46.91,19.69;Nagykőrös@47.03,19.78
h 1703-1704, r 1705-1708, h 1709-1710: Veszprém@47.09,17.91;Pápa@47.33,17.47;Simontornya@46.75,18.55;Dunaföldvár@46.81,18.92;Kaposvár@46.37,17.8;Zalaegerszeg@46.84,16.84;Sümeg@46.98,17.28;Keszthely@46.77,17.24;Paks@46.62,18.86
h 1703-1705, r 1706, h 1707-1710: Cluj-Napoca@46.77,23.6;Dej@47.14,23.88;Turda@46.57,23.79;Alba Iulia@46.07,23.57;Târgu Mureș@46.54,24.56;Odorheiu Secuiesc@46.3,25.29;Miercurea Ciuc@46.36,25.8;Zalău@47.19,23.06;Gheorgheni@46.72,25.59;Reghin@46.78,24.71
h 1703-1710: Sibiu@45.8,24.15;Brașov@45.65,25.61;Sighișoara@46.22,24.79;Mediaș@46.16,24.35;Făgăraș@45.84,24.97;Bistrița@47.13,24.5;Hunedoara@45.75,22.9;Sfântu Gheorghe@45.86,25.79;Oradea@47.07,21.92;Beiuș@46.67,22.35;Arad@46.17,21.32;Gyula@46.65,21.28;Szeged@46.25,20.15;Hódmezővásárhely@46.42,20.33;Baja@46.18,18.95;Kalocsa@46.53,18.98;Bratislava@48.15,17.11;Trnava@48.37,17.58;Komárom@47.74,18.12;Budapest@47.5,19.04;Esztergom@47.79,18.74;Vác@47.78,19.13;Győr@47.69,17.63;Sopron@47.69,16.59;Szombathely@47.23,16.62;Kőszeg@47.39,16.54;Székesfehérvár@47.19,18.41;Pécs@46.07,18.23;Mohács@45.99,18.68;Szigetvár@46.05,17.8;Nagykanizsa@46.45,16.99;Mosonmagyaróvár@47.87,17.27;Skalica@48.84,17.23;Trenčín@48.89,18.04;Senica@48.68,17.37;Tatabánya@47.57,18.4;Piešťany@48.59,17.83""")
# ---- Espanha: Carlos III (a) contra Filipe V (f); j = Junta de Braços e Maiorca austracista
linha('espanha','ES',"""f 1704, a 1705-1712, j 1713, f 1714: Barcelona@41.39,2.17;Cardona@41.91,1.68
f 1704, a 1705-1712, f 1713-1714: Tarragona@41.12,1.25;Reus@41.16,1.11;Manresa@41.73,1.83;Vic@41.93,2.25;Igualada@41.58,1.62;Berga@42.1,1.85;Vilafranca del Penedès@41.35,1.7;Mataró@41.54,2.44;Montblanc@41.38,1.16;Sabadell@41.55,2.11;Prats de Lluçanès@42.01,2.03
f 1704, a 1705-1710, f 1711-1714: Girona@41.98,2.82;Olot@42.18,2.49;Figueres@42.27,2.96;Balaguer@41.79,0.81;La Seu d'Urgell@42.36,1.46;Solsona@41.99,1.52;Tàrrega@41.65,1.14;Tremp@42.17,0.89;Vielha@42.7,0.8;Sant Feliu de Guíxols@41.78,3.03
f 1704, a 1705-1706, f 1707-1714: Lleida@41.62,0.62;Valencia@39.47,-0.38;Sagunto@39.68,-0.28;Castelló@39.99,-0.04;Xàtiva@38.99,-0.52;Gandia@38.97,-0.18;Morella@40.62,-0.1;Alzira@39.15,-0.44
f 1704, a 1705-1707, f 1708-1714: Tortosa@40.81,0.52;Dénia@38.84,0.11;Móra d'Ebre@41.09,0.64
f 1704-1705, a 1706-1707, f 1708-1714: Alicante@38.35,-0.48;Alcoi@38.7,-0.47
f 1704-1705, a 1706, f 1707-1714: Zaragoza@41.65,-0.88;Huesca@42.14,-0.41;Barbastro@42.04,0.13;Teruel@40.34,-1.11;Calatayud@41.35,-1.64;Alcañiz@41.05,-0.13;Daroca@41.11,-1.42;Requena@39.49,-1.1;Segorbe@39.85,-0.49;Monzón@41.91,0.19;Caspe@41.23,-0.04;Fraga@41.52,0.35
f 1704-1714: Roses@42.26,3.18;Puigcerdà@42.43,1.93;Jaca@42.57,-0.55;Tarazona@41.9,-1.72;Tudela@42.06,-1.6;Pamplona@42.82,-1.64;Soria@41.76,-2.46;Molina de Aragón@40.84,-1.89;Cuenca@40.07,-2.14;Albacete@38.99,-1.86;Almansa@38.87,-1.1;Orihuela@38.08,-0.94;Elche@38.27,-0.7;Villena@38.63,-0.87;Murcia@37.99,-1.13;Cartagena@37.6,-0.98;Peñíscola@40.36,0.4;Madrid@40.42,-3.7;Sigüenza@41.07,-2.64;Sangüesa@42.58,-1.28;Utiel@39.57,-1.2;Benasque@42.6,0.52;Ejea de los Caballeros@42.13,-1.14""")
linha('baleares','ES',"""a 1706-1712, j 1713-1714: Palma@39.57,2.65;Alcúdia@39.85,3.12;Manacor@39.57,3.21;Ibiza@38.91,1.43;Formentera@38.71,1.43
f 1706-1714: Maó@39.89,4.26;Ciutadella@40.0,3.84""")
linha('rodrigo','ES',"""p 1706: Ciudad Rodrigo@40.6,-6.53
f 1706: Salamanca@40.96,-5.66;Vitigudino@41.01,-6.44;Béjar@40.39,-5.76;Coria@39.98,-6.54;Robleda@40.38,-6.6;Tamames@40.66,-6.1;Lumbrales@40.94,-6.72""")
# ---- Flandres, Brabante e Luxemburgo: b = condomínio anglo-holandês, v = Filipe V, f = França, m = Maximiliano Emanuel
linha('flan','FR',"""a 1708-1712: Lille@50.63,3.06;Tourcoing@50.72,3.16;Seclin@50.55,3.03
f 1708-1709, a 1710-1712: Béthune@50.53,2.64;Saint-Venant@50.62,2.55;Aire-sur-la-Lys@50.64,2.4
f 1708-1709, a 1710-1711, f 1712: Douai@50.37,3.08
f 1708-1710, a 1711, f 1712: Bouchain@50.29,3.31
f 1708-1712: Dunkerque@51.04,2.38;Bergues@50.97,2.43;Cassel@50.8,2.49;Hazebrouck@50.72,2.54;Saint-Omer@50.75,2.26;Arras@50.29,2.78;Lens@50.43,2.83;Cambrai@50.18,3.24;Valenciennes@50.36,3.52;Condé@50.45,3.59;Maubeuge@50.28,3.97;Le Quesnoy@50.25,3.64;Saint-Pol@50.38,2.33;Fruges@50.52,2.13;Bapaume@50.1,2.85;Lillers Sul@50.5,2.45""")
linha('belg','BE,LU,DE',"""b 1706-1712: Bruxelles@50.85,4.35;Antwerpen@51.22,4.4;Gent@51.05,3.73;Brugge@51.21,3.22;Oostende@51.22,2.92;Mechelen@51.03,4.48;Leuven@50.88,4.7;Kortrijk@50.83,3.26;Oudenaarde@50.85,3.6;Dendermonde@51.03,4.1;Aalst@50.94,4.04;Ath@50.63,3.78;Nivelles@50.6,4.33;Limbourg@50.61,5.94;Menen@50.8,3.12;Roeselare@50.95,3.12;Turnhout@51.32,4.95;Soignies@50.58,4.07;Diksmuide Leste@51.05,2.95;Hannut@50.67,5.08
v 1706-1708, b 1709-1712: Mons@50.45,3.95
f 1706-1708, b 1709-1712: Tournai@50.61,3.39
f 1706-1712: Ieper@50.85,2.88;Veurne@51.07,2.66;Poperinge@50.85,2.73
v 1706-1711, m 1712-1714: Namur@50.47,4.87;Luxembourg@49.61,6.13;Arlon@49.68,5.82;Bastogne@50.0,5.72;Marche@50.23,5.34;Virton@49.57,5.53;Neufchâteau@49.84,5.43;Diekirch@49.87,6.16;Echternach@49.81,6.42;Bitburg@49.97,6.52;La Roche@50.18,5.58;Saint-Hubert@50.03,5.37;Vianden@49.93,6.21;Gembloux Sul@50.52,4.7;Andenne@50.49,5.1;Walcourt@50.25,4.43;Wiltz@49.97,5.93;Houffalize@50.13,5.79;Grevenmacher@49.68,6.44
v 1706-1712, b 1713-1714: Charleroi@50.41,4.44;Nieuwpoort@51.13,2.75;Chimay@50.05,4.32
b 1713-1714: Wavre@50.72,4.61;Mons Norte@50.5,3.95;Nivelles Leste@50.6,4.4;Hannut Oeste@50.67,5.0;Stavelot Norte@50.55,5.9;Binche@50.41,4.17""")
# ---- Piemonte: ocupação francesa (1704-1706)
linha('piem','IT',"""f 1704-1705: Vercelli@45.32,8.42;Ivrea@45.47,7.87;Santhià@45.37,8.17;Aosta@45.74,7.32;Bard@45.61,7.75;Biella@45.57,8.05
f 1704-1706: Susa@45.14,7.05
s 1704, f 1705: Chivasso@45.19,7.89;Crescentino@45.19,8.1;Trino@45.2,8.3
s 1704-1705: Torino@45.07,7.68;Cuneo@44.39,7.55;Alba@44.7,8.03;Asti@44.9,8.2;Mondovì@44.39,7.82;Saluzzo@44.64,7.49;Pinerolo@44.88,7.33;Cherasco@44.65,7.86;Ceva@44.39,8.03;Fossano@44.55,7.72;Moncalieri@45.0,7.68;Avigliana@45.08,7.4;Chieri@45.01,7.82;Rivarolo Sul@45.3,7.72
s 1706: Avigliana Oeste@45.09,7.35;Torino Norte@45.1,7.65;Pinerolo Norte@44.9,7.33;Lanzo@45.27,7.48;Giaveno@45.04,7.35""")
# ---- Alto Palatinado: entregue ao eleitor palatino em 1708 e devolvido à Baviera em 1714
linha('altopal','DE',"""p 1708-1713: Amberg@49.44,11.86;Neumarkt@49.28,11.46;Cham@49.22,12.66;Tirschenreuth@49.88,12.33;Nabburg@49.45,12.18;Kemnath@49.87,11.89;Neunburg@49.35,12.39;Auerbach@49.69,11.63;Nittenau@49.2,12.27;Oberviechtach@49.46,12.42;Burglengenfeld Norte@49.3,12.05
b 1708-1713: Ingolstadt@48.77,11.42;Straubing@48.88,12.57;Kelheim@48.92,11.88;Deggendorf@48.84,12.96;Bad Kötzting@49.18,12.85;Regen@48.97,13.13;Landshut@48.54,12.15;Donauwörth@48.72,10.78;Riedenburg@48.96,11.69;Dietfurt@49.03,11.58;Viechtach@49.08,12.88;Furth im Wald@49.31,12.84;Stadtamhof@49.03,12.1;Hemau@49.05,11.78""")
# ---- saída
o=open('pontos42.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 1700-1714 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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
