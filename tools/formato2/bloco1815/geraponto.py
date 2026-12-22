"""Monta pontos35.txt: parte de quem mandava em cada cidade em 1840 (pontos35_base.txt, tirado de ../b34/pontos34.txt), troca a facção
nas que mudaram de mão em 1815-1839 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections
Y0,Y1=1815,1839
FORA={'farrapos','franca','gansu','yunnan','xinjiang','basoto'}   # regiões que só começam depois ou são refeitas aqui
base=[]
for l in open('pontos35_base.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 1840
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
muda('ao','''1815-1816 bri: Saint-Louis
1815-1819 x: Bakel
1815-1837 x: Sédhiou
1815-1817 seg: Mopti;Djénné;Ténenkou
1815-1817 x: Bandiagara
1815-1817 tua: Niafunké
1815-1825 tua: Tombouctou;Goundam
1815-1824 x: Sikasso;Kadiolo
1815-1825 axa: Akim Oda;Tarkwa;Koforidua;Kibi;Akropong;Nsawam;Dunkwa
1815-1834 oyo: Oyo;Iseyin;Saki;Ogbomoso;Iwo;Ede;Kishi
1815-1816 oyo: Ilorin
1817-1822 yor: Ilorin
1815-1822 oyo: Offa
1815-1822 x: Lafiagi
1815-1816 x: Jalingo
1815-1818 sok: Maradi;Madarounfa
1815-1835 x: Tibiri''')
muda('ac','''1815-1829 x: Ngaoundéré;Tibati;Tignère;Banyo;Ndélé;Birao;Ouadda;Tiringoulou;Chá
1815-1837 x: Calandula
1815-1839 x: Moçâmedes''')
muda('az','''1815-1837 loz: Mongu;Senanga;Kalabo;Sesheke;Lukulu;Kaoma;Livingstone;Shang'ombo;Kazungula;Lealui;Rivungo;Kalabo Oeste
1815-1824 x: Xai-Xai;Chibuto;Manjacaze;Chaimite;Massangena;Chicualacuala;Mabalane;Massinga;Funhalouro;Chókwè
1815-1835 x: Espungabera;Vilankulo;Machaze;Chimoio;Dombe;Nova Mambone;Chigubo
1815-1831 po: Manica
1832-1835 x: Manica
1815-1835 po: Zumbo
1815-1833 roz: Bulawayo;Gwanda;Plumtree;Lupane;Gweru;Shangani;Nkayi;Tsholotsho;Filabusi;Matobo
1834-1837 x: Bulawayo;Gwanda;Plumtree;Lupane;Gweru;Shangani;Nkayi;Tsholotsho;Filabusi;Matobo
1815-1837 x: Hwange''')
muda('ae','''1815-1836 maz: Mombasa;Takaungu;Vanga
1815-1823 x: Pate;Faza
1815-1829 bun: Fort Portal;Kyenjojo''')
muda('sul','''1815-1839 her: Okahandja;Otjimbingwe;Karibib
1815-1834 her: Windhoek''')
muda('ch','''1815-1839 bej: Agordat;Teseney;Karora''')
muda('sud','''1815-1820 fun: Berber;Atbara;Khartoum;Sennar;Shendi;Gedaref;Wad Madani;Abu Hamed;Ed Damazin;Kosti;Singa;Ed Dueim
1815-1839 bej: Kassala;Tokar
1815-1819 mam: Dongola
1815-1819 sha: Merowe
1815-1820 dar: El Obeid;Bara;En Nahud;Abu Zabad
1815-1820 nub: Talodi;Kadugli;Jebel Gedir''')
muda('saara','''1815-1829 reg: Algiers;Oran;Constantine;Tlemcen;Tébessa;Biskra;Mostaganem;Annaba;Skikda;Béjaïa;Médéa;Miliana;Cherchell;Blida;Guelma;Sétif;Jijel;El Kala;Mila;Arzew;Boufarik;Mascara;Tiaret;Saïda;Boghar;Theniet El Had;Relizane;Chlef;Sebdou;Ténès;Tissemsilt;Frenda;Ksar El Boukhari;Sour El Ghozlane;Tizi Ouzou;Bouira;Collo;El Milia;Batna;Khenchela;M'Sila;Barika;Aïn Beïda
1815-1839 tri: Ouled Djellal;Aflou
1815-1829 tri: Ksar Chellala
1830 tri: Oran
1830-1837 con: Arris
1830-1836 con: Constantine;Skikda;Guelma;Sétif;Mila;Tébessa;Batna;Khenchela;Barika;Aïn Beïda;Biskra;El Kala
1837 con: Tébessa;Batna;Khenchela;Aïn Beïda;Barika;Biskra
1837 tri: Skikda;Sétif;Mila
1838 tri: Sétif
1838-1839 tri: Tébessa;Batna;Khenchela;Aïn Beïda;Barika;Biskra
1830-1831 con: Annaba
1830-1832 kab: Béjaïa
1830-1838 kab: Jijel
1831-1834 tri: Médéa
1835-1839 abk: Médéa;Miliana
1830-1834 tri: Miliana;Cherchell;Boghar;Theniet El Had;Tissemsilt;Ksar Chellala;Ksar El Boukhari
1835-1839 abk: Cherchell
1830-1837 tri: Blida;Sour El Ghozlane
1830-1834 tri: Boufarik
1830-1832 tri: Arzew;Mostaganem
1830-1831 tri: Mascara;Tiaret;Saïda;Relizane;Chlef;Ténès;Frenda
1830-1833 tri: Tlemcen;Sebdou
1834-1835 abk: Tlemcen
1836 fr: Tlemcen
1830-1839 tri: M'Sila''')
muda('fezzan','''1815-1830 o: Murzuq;Sabha;Ubari;Brak;Zuwayla;Al Qatrun;Waddan;Hun;Tmassah''')
muda('puel','''1815-1822 p: Tandil
1815-1827 p: Bahía Blanca;Junín;Tapalqué
1815-1831 p: Azul
1815-1816 p: Dolores''')
linha('sul_af','ZA','''so 1815-1822, nd 1823-1837, bo 1838-1839: Pretoria@-25.75,28.19;Rustenburg@-25.67,27.24;Zeerust@-25.54,26.08;Brits@-25.63,27.78;Potchefstroom@-26.71,27.1;Lichtenburg@-26.15,26.16;Thabazimbi@-24.6,27.4;Bela-Bela@-24.88,28.29;Middelburg@-25.77,29.46;Johannesburg@-26.2,28.04
so 1815-1837, bo 1838-1839: Klerksdorp@-26.85,26.67;Vereeniging@-26.67,27.93;Mokopane@-24.19,29.01;Polokwane@-23.9,29.45;Lephalale@-23.68,27.7;Mussina@-22.35,30.04;Tzaneen@-23.83,30.16;Mbombela@-25.47,30.97;Ermelo@-26.53,29.98;Volksrust@-27.36,29.88;Standerton@-26.95,29.24;Piet Retief@-27.01,30.8;Lydenburg@-25.1,30.45;Phalaborwa@-23.94,31.14
so 1815-1825, gr 1826-1839: Philippolis@-30.26,25.27;Springfontein@-30.27,25.71;Bethulie@-30.5,25.98;Fauresmith@-29.76,25.32;Koffiefontein@-29.41,25.01
so 1815-1835, bo 1836-1839: Winburg@-28.52,27.01;Bloemfontein@-29.12,26.21;Kroonstad@-27.65,27.23;Bethlehem@-28.23,28.31;Senekal@-28.32,27.62;Heilbron@-27.28,27.97;Brandfort@-28.7,26.46;Hoopstad@-27.83,25.91;Vrede@-27.43,29.16;Harrismith@-28.27,29.13
so 1815-1821, ba 1822-1839: Ladybrand@-29.19,27.46;Ficksburg@-28.87,27.88;Clocolan@-28.91,27.57;Fouriesburg@-28.62,28.21;Wepener@-29.73,27.03;Hobhouse@-29.53,27.14;Zastron@-30.3,27.08
so 1815-1839: Thaba Nchu@-29.21,26.84;Smithfield@-30.21,26.53;Rouxville@-30.42,26.84''')
# ---- Bálcãs e Oriente Médio
linha('servia','RS','''s 1815-1832: Belgrade;Kragujevac;Valjevo;Šabac;Smederevo;Požarevac;Užice;Čačak;Jagodina;Ćuprija;Gornji Milanovac;Arilje@43.75,20.1;Svilajnac@44.23,21.2;Aranđelovac@44.3,20.56;Obrenovac@44.65,20.2;Kraljevo@43.73,20.69;Petrovac@44.38,21.42
io 1815-1832: Loznica@44.53,19.22;Krupanj@44.37,19.36;Ljubovija@44.19,19.37;Bajina Bašta Oeste@43.95,19.4;Negotin@44.23,22.53;Kladovo@44.61,22.61;Majdanpek@44.42,21.94;Bor@44.07,22.1;Zaječar@43.9,22.28;Knjaževac@43.57,22.26;Kruševac@43.58,21.33;Aleksinac@43.54,21.7;Paraćin@43.86,21.41;Ražanj@43.67,21.55;Ivanjica@43.58,20.23;Raška@43.29,20.61;Brus@43.38,21.03;Niš@43.32,21.9;Novi Pazar@43.14,20.52;Nova Varoš@43.46,19.82;Prokuplje@43.23,21.59;Vranje@42.55,21.9;Pirot@43.15,22.59;Leskovac@43.0,21.95;Srebrenica@44.1,19.3;Bijeljina@44.76,19.21''')
linha('grecia','GR','''g 1821-1824 1828-1831, io 1825-1827: Tripoli@37.51,22.37;Kalamata@37.04,22.11;Megalopoli@37.4,22.14
g 1821-1824 1828-1831, io 1825-1827: Pylos@36.91,21.7;Kyparissia@37.25,21.67;Pyrgos@37.67,21.44;Andritsaina@37.49,21.9;Messini@37.05,22.0
io 1821-1827, g 1828-1831: Patras@38.25,21.73;Methoni@36.82,21.71;Koroni@36.8,21.96;Rio@38.31,21.78
io 1821-1822, g 1823-1831: Corinth@37.91,22.88
io 1821, g 1822-1831: Nafplio@37.57,22.8
g 1821-1831: Argos@37.63,22.73;Gytheio@36.76,22.56;Areopoli@36.67,22.38;Monemvasia@36.69,23.05;Leonidio@37.17,22.87;Sparta@37.07,22.43;Dimitsana@37.6,22.04;Kranidi@37.38,23.16;Hydra@37.35,23.47;Spetses@37.26,23.16;Poros@37.5,23.45;Aegina@37.75,23.43;Kalavryta@38.03,22.11;Aigio@38.25,22.08;Xylokastro@38.08,22.63;Nemea@37.82,22.66;Astros@37.4,22.72;Megara@38.0,23.34;Salamina@37.96,23.5
g 1821-1831: Andros@37.84,24.94;Tinos@37.54,25.16;Mykonos@37.45,25.33;Syros@37.44,24.94;Naxos@37.1,25.38;Paros@37.08,25.15;Santorini@36.42,25.43;Milos@36.72,24.43;Kea@37.64,24.34;Ios@36.72,25.28;Amorgos@36.83,25.9;Serifos@37.15,24.5;Sifnos@36.97,24.72;Kythnos@37.41,24.43;Folegandros@36.63,24.92;Anafi@36.35,25.77
io 1821-1822, g 1823-1831: Skopelos@39.12,23.73;Skyros@38.9,24.56;Skiathos@39.16,23.49;Alonissos@39.15,23.87
g 1821-1825, io 1826-1828, g 1829-1831: Missolonghi@38.37,21.43;Aitoliko@38.44,21.35
g 1821-1824, io 1825-1828, g 1829-1831: Agrinio@38.62,21.41;Karpenisi@38.92,21.79;Nafpaktos Norte@38.55,21.9
io 1821-1828, g 1829-1831: Nafpaktos@38.39,21.83;Livadeia@38.44,22.87;Thebes@38.32,23.32;Vonitsa@38.92,20.89;Amfilochia@38.86,21.17
g 1821-1824, io 1825-1827, g 1828-1831: Amfissa@38.53,22.38;Galaxidi@38.38,22.38
io 1821, g 1822-1826, io 1827-1831: Athens@37.97,23.72
io 1821-1828, g 1829-1831: Atalanti@38.65,23.0
io 1821-1831: Lamia@38.9,22.43;Chalcis@38.46,23.6;Karystos@38.02,24.42;Kymi@38.63,24.1;Istiaia@38.95,23.15;Volos@39.36,22.94;Larissa@39.64,22.42;Trikala@39.56,21.77;Karditsa@39.36,21.92;Arta@39.16,20.99;Preveza@38.96,20.75;Ioannina@39.67,20.85;Domokos@39.13,22.3;Farsala@39.3,22.38;Marathon@38.15,23.96;Thessaloniki@40.64,22.93;Katerini@40.27,22.5;Polygyros@40.38,23.44;Arnaia@40.49,23.6;Karyes@40.26,24.25;Sithonia@40.05,23.85;Tsagkarada@39.38,23.17;Trikeri@39.1,23.08;Lemnos@39.88,25.06;Lesbos@39.1,26.55;Chios@38.37,26.13;Ikaria@37.61,26.3;Patmos@37.31,26.55;Leros@37.14,26.85;Kos@36.89,27.29;Rhodes@36.44,28.22;Astypalaia@36.55,26.35;Heraklion@35.34,25.14;Chania@35.51,24.02;Karpathos@35.5,27.2''')
linha('janina','GR,AL,MK','''ali 1815-1821, io 1822-1823: Ioannina@39.67,20.85
ali 1815-1819, io 1820: Arta@39.16,20.99;Preveza@38.96,20.75;Igoumenitsa@39.5,20.27;Konitsa@40.05,20.75;Metsovo@39.77,21.18;Paramythia@39.47,20.51;Grevena@40.08,21.43;Trikala@39.56,21.77;Karditsa@39.36,21.92;Kalabaka@39.7,21.63;Agrinio@38.62,21.41;Karpenisi@38.92,21.79;Vonitsa@38.92,20.89;Missolonghi@38.37,21.43;Gjirokastër@40.08,20.14;Tepelenë@40.3,20.02;Berat@40.71,19.95;Vlorë@40.47,19.49;Përmet@40.23,20.35;Delvinë@39.95,20.1;Himarë@40.1,19.75;Fier@40.72,19.56;Këlcyrë@40.31,20.19;Skrapar@40.53,20.28;Ersekë@40.34,20.68
io 1815-1820: Durrës@41.32,19.45;Tirana@41.33,19.82;Elbasan@41.11,20.08;Lushnjë@40.94,19.7;Pogradec@40.9,20.65;Korçë@40.62,20.78;Shkodër@42.07,19.51;Ohrid@41.12,20.8;Bitola@41.03,21.34;Kastoria@40.52,21.26;Florina@40.78,21.41;Kozani@40.3,21.79;Larissa@39.64,22.42;Elassona@39.9,22.19;Farsala@39.3,22.38;Volos@39.36,22.94;Lamia@38.9,22.43;Amfissa@38.53,22.38;Nafpaktos@38.39,21.83;Patras@38.25,21.73;Livadeia@38.44,22.87;Domokos@39.13,22.3''')
linha('bulgaria','BG,RO','''ru 1828-1829: Varna@43.2,27.91;Provadia@43.18,27.44;Balchik@43.42,28.16;Kavarna@43.43,28.34;Dobrich@43.57,27.83;Mangalia@43.82,28.58;Constanța@44.17,28.63;Medgidia@44.25,28.27;Hârșova@44.68,27.95;Babadag@44.89,28.72;Tulcea@45.18,28.8;Isaccea@45.27,28.46;Măcin@45.24,28.13;Sulina@45.16,29.65
io 1828, ru 1829: Silistra@44.12,27.27;Burgas@42.5,27.47;Aytos@42.7,27.25;Pomorie@42.56,27.64;Sozopol@42.42,27.7;Sliven@42.68,26.33;Yambol@42.48,26.5;Karnobat@42.65,26.98
io 1828-1829: Shumen@43.27,26.92;Ruse@43.85,25.95;Razgrad@43.53,26.52;Targovishte@43.25,26.57;Veliko Tarnovo@43.08,25.63;Tutrakan@44.05,26.61;Stara Zagora@42.43,25.64;Haskovo@41.93,25.56;Svilengrad@41.77,26.2;Gabrovo@42.87,25.33;Svishtov@43.62,25.35;Vidin@43.99,22.87;Elhovo@42.17,26.57;Kazanlak@42.62,25.4;Malko Tarnovo@41.98,27.53
io 1828, x 1829: Novi Pazar BG@43.35,27.2;Dulovo@43.82,27.15''')
linha('anatolia','TR','''ru 1828-1829: Kars@40.6,43.09;Ardahan@41.11,42.7;Posof@41.51,42.73;Doğubayazıt@39.55,44.08;Ağrı@39.72,43.05;Diyadin@39.54,43.68;Kağızman@40.15,43.13;Iğdır@39.92,44.04;Sarıkamış@40.33,42.59;Göle@40.79,42.61
io 1828, ru 1829: Erzurum@39.9,41.27;Pasinler@39.98,41.68;Oltu@40.55,42.0;Horasan@40.04,42.17;Narman@40.35,41.87;Hınıs@39.36,41.7;Muş@38.73,41.49
io 1828-1829: Bayburt@40.26,40.22;Trabzon@41.0,39.72;Rize@41.02,40.52;Artvin@41.18,41.82;Erzincan@39.75,39.49;Bingöl@38.88,40.5;Bitlis@38.4,42.11;Van@38.5,43.37;Erciş@39.03,43.36;Gümüşhane@40.46,39.48;Yusufeli@40.82,41.54;Tortum@40.3,41.55;Ispir@40.48,41.0;Patnos@39.23,42.86;Aşkale@39.92,40.69''')
linha('azerbaijao','IR','''ru 1827: Tabriz@38.08,46.29;Khoy@38.55,44.95;Maku@39.29,44.52;Marand@38.43,45.77;Salmas@38.2,44.77;Jolfa@38.94,45.63;Shabestar@38.18,45.7
pe 1827: Urmia@37.55,45.07;Maragheh@37.39,46.24;Mianeh@37.42,47.71;Ardabil@38.25,48.29;Ahar@38.48,47.07;Sarab@37.94,47.54;Meshginshahr@38.4,47.68;Mahabad@36.76,45.72;Zanjan@36.67,48.48;Bonab@37.34,46.06;Parsabad@39.65,47.92''')
linha('siria','SY,LB,PS,IL,JO,TR,IQ','''eg 1831-1839: Gaza@31.5,34.47;Jaffa@32.05,34.75;Haifa@32.82,34.99;Jerusalém@31.78,35.22;Nablus@32.22,35.26;Hebron@31.53,35.1;Tiro@33.27,35.2;Sídon@33.56,35.37;Beirute@33.89,35.5;Trípoli LB@34.44,35.85;Nazaré@32.7,35.3;Bersebá@31.25,34.79
io 1831, eg 1832-1839: Damasco@33.51,36.29;Alepo@36.2,37.16;Homs@34.73,36.71;Hama@35.13,36.76;Latakia@35.52,35.79;Tartus@34.89,35.89;Idlib@35.93,36.63;Baalbek@34.0,36.21;Zahlé@33.85,35.9;Quneitra@33.13,35.82;Daraa@32.62,36.1;Salt@32.04,35.73;Karak@31.18,35.7;Irbid@32.56,35.85;Antakya@36.2,36.16;İskenderun@36.59,36.17;Manbij@36.53,37.95;Azaz@36.59,37.05;Adana@37.0,35.32;Tarsus@36.92,34.9;Mersin@36.8,34.63;Kozan@37.45,35.81;Osmaniye@37.07,36.25;Gaziantep@37.06,37.38;Kilis@36.72,37.12;Al-Nabk@34.02,36.73;Palmira@34.56,38.28;As-Suwayda@32.71,36.57;Maan@30.2,35.73;Aqaba@29.53,35.0
io 1831, eg 1832, io 1833-1839: Konya@37.87,32.49;Karaman@37.18,33.22;Ereğli@37.51,34.05;Niğde@37.97,34.69;Akşehir@38.36,31.42
io 1831, eg 1832, io 1833-1838, eg 1839: Kahramanmaraş@37.58,36.93;Urfa@37.16,38.79
io 1831-1839: Kayseri@38.73,35.49;Aksaray@38.37,34.03;Silifke@36.38,33.93;Mut@36.65,33.44;Beyşehir@37.68,31.72;Afyon@38.76,30.54;Ancara@39.92,32.85;Antália@36.9,30.7;Malatya@38.35,38.31;Diyarbakır@37.91,40.24;Siverek@37.75,39.32;Mardin@37.31,40.74;Adıyaman@37.76,38.28;Elbistan@38.2,37.2;Pınarbaşı@38.72,36.39;Deir ez-Zor@35.34,40.14;Raqqa@35.95,39.01;Birecik@37.03,37.98;Al-Hasakah@36.5,40.75;Isparta@37.76,30.55;Alanya@36.55,32.0
x 1831-1839: Bukamal@34.45,40.92;Rutba@33.04,40.28;Azraq@31.83,36.82;Ruwaished@32.5,38.2;Al-Sukhnah@34.89,38.87''')
# ---- Índia, Punjab e Caxemira
linha('sikh','PK,IN','''s 1815-1839: Lahore@31.55,74.34;Amritsar@31.63,74.87;Gujranwala@32.16,74.19;Sialkot@32.49,74.53;Gujrat@32.57,74.08;Jhelum@32.93,73.73;Rawalpindi@33.6,73.05;Chiniot@31.72,72.98;Kasur@31.12,74.45;Jammu@32.73,74.87;Pathankot@32.27,75.65;Kangra@32.1,76.27;Jalandhar@31.33,75.58;Hoshiarpur@31.53,75.91;Attock@33.77,72.36;Batala@31.81,75.2;Sahiwal@30.67,73.1;Pakpattan@30.34,73.39;Chakwal@32.93,72.85;Rajouri@33.38,74.31;Bhimber@32.98,74.07;Udhampur@32.92,75.14
b 1815, s 1816-1839: Jhang@31.27,72.32;Khushab@32.3,72.35;Sargodha@32.08,72.67
m 1815-1817, s 1818-1839: Multan@30.2,71.47;Muzaffargarh@30.07,71.19;Khanewal@30.3,71.93;Shujabad@29.88,71.3
d 1815-1818, s 1819-1839: Srinagar@34.09,74.8;Baramulla@34.2,74.34;Anantnag@33.73,75.15;Muzaffarabad@34.37,73.47;Sopore@34.3,74.47;Kupwara@34.53,74.26;Punch@33.77,74.09
d 1815-1819, s 1820-1839: Dera Ghazi Khan@30.05,70.64
d 1815-1820, s 1821-1839: Dera Ismail Khan@31.83,70.9;Bhakkar@31.63,71.07;Mianwali@32.58,71.54;Leiah@30.96,70.94
d 1815-1822, p 1823-1833, s 1834-1839: Peshawar@34.01,71.58;Kohat@33.59,71.44;Charsadda@34.15,71.74;Nowshera@34.01,71.98;Mardan@34.2,72.04;Hangu@33.53,71.06
d 1815-1822, s 1823-1839: Bannu@32.99,70.6
d 1815-1817, s 1818-1839: Haripur@33.99,72.93;Abbottabad@34.15,73.22;Mansehra@34.33,73.2
l 1815-1834, s 1835-1839: Leh@34.16,77.58;Kargil@34.56,76.13;Padum@33.47,76.88;Nubra@34.6,77.62;Hanle@32.78,78.98;Dras@34.43,75.76
k 1815-1839: Skardu@35.3,75.64;Khaplu@35.16,76.33;Shigar@35.42,75.74;Rondu@35.6,75.2;Astore@35.37,74.86;Kharmang@34.93,76.22''')
linha('birmania','MM','''br 1824-1825: Yangon@16.8,96.15;Thanlyin@16.76,96.25;Twante@16.71,95.93
bi 1824, br 1825: Bago@17.34,96.48;Danubyu@17.26,95.59;Pyay@18.82,95.22;Pathein@16.78,94.73;Hinthada@17.65,95.46;Pyapon@16.28,95.68;Thayarwady@17.65,95.79;Nyaunglebin Oeste@17.95,96.3;Myanaung@18.28,95.32
bi 1824-1825: Taungoo@18.94,96.43;Thayet@19.32,95.18;Magway@20.15,94.93;Naypyidaw@19.75,96.1;Mandalay@21.97,96.08;Pyinmana@19.73,96.21;Kyaukkyi@18.33,96.77;Hpa-an@16.89,97.63;Shwegyin@17.92,96.88''')
linha('xinjiang','CN','''j 1826: Kashgar@39.47,75.99;Yengisar@38.93,76.17;Yarkand@38.42,77.24;Hotan@37.11,79.93
q 1826: Aksu@41.18,80.27;Kuqa@41.72,82.94;Yutian@36.86,81.67;Bachu@39.79,78.55;Wushi@41.22,79.22;Korla@41.76,86.15;Akqi@40.94,78.46;Baicheng@41.8,81.87''')
linha('java','ID','''dn 1825-1828, nl 1829: Wates@-7.86,110.16;Purworejo@-7.71,110.01
dn 1825-1827, nl 1828-1829: Bantul@-7.89,110.33;Wonosari@-7.97,110.6
nl 1825, dn 1826-1828, nl 1829: Kebumen@-7.67,109.65
nl 1825, dn 1826-1827, nl 1828-1829: Wonosobo@-7.36,109.9;Sleman@-7.72,110.36
nl 1825, dn 1826, nl 1827-1829: Klaten@-7.71,110.6;Boyolali@-7.53,110.6
nl 1825-1829: Yogyakarta@-7.8,110.37;Surakarta@-7.57,110.82;Magelang@-7.48,110.22;Semarang@-6.99,110.42;Salatiga@-7.33,110.5;Banyumas@-7.52,109.29;Purwokerto@-7.42,109.23;Cilacap@-7.73,109.01;Pekalongan@-6.89,109.68;Temanggung@-7.31,110.18;Wonogiri@-7.81,110.93;Pacitan@-8.2,111.1;Madiun@-7.63,111.52;Banjarnegara@-7.4,109.69;Sragen@-7.43,111.02;Kendal@-6.92,110.2''')
linha('minang','ID','''p 1815-1821, h 1822-1839: Batusangkar@-0.46,100.59;Padang Panjang@-0.46,100.4
p 1815-1824, h 1825-1839: Bukittinggi@-0.31,100.37;Lubuk Basung Leste@-0.3,100.15
p 1815-1831, h 1832-1839: Payakumbuh@-0.22,100.63;Lintau@-0.5,100.8
p 1815-1836, h 1837-1839: Bonjol@-0.01,100.22;Lubuk Sikaping@0.14,100.17;Rao@0.56,100.02
h 1815-1839: Padang@-0.95,100.35;Pariaman@-0.62,100.12;Painan@-1.35,100.58;Air Bangis@0.2,99.38;Solok@-0.8,100.66;Sawahlunto@-0.68,100.78;Muara Labuh@-1.48,101.05;Sijunjung@-0.68,100.95;Tiku@-0.4,99.92;Sasak@0.02,99.72''')
# ---- Península Ibérica
linha('liberais','PT','''li 1829-1833: Angra@38.66,-27.22;Praia da Vitória@38.73,-27.07
mi 1829-1830, li 1831-1833: Ponta Delgada@37.74,-25.67;Horta@38.53,-28.63;Velas@38.68,-28.21;Santa Cruz da Graciosa@39.09,-28.01;Lajes do Pico@38.4,-28.25;Santa Cruz das Flores@39.45,-31.13;Vila do Porto@36.95,-25.15;Corvo@39.67,-31.11
mi 1831-1832, li 1833: Lisboa@38.72,-9.14;Sintra@38.8,-9.38;Cascais@38.7,-9.42;Almada@38.68,-9.16;Setúbal@38.52,-8.89;Torres Vedras@39.09,-9.26;Peniche@39.36,-9.38;Óbidos@39.36,-9.16;Mafra@38.94,-9.33;Vila Franca de Xira@38.96,-8.99;Cartaxo@39.16,-8.79;Faro@37.02,-7.93;Olhão@37.03,-7.84;Lagos@37.1,-8.67;Tavira@37.13,-7.65;Portimão@37.14,-8.54;Vila Real de Santo António@37.19,-7.42
li 1832-1833: Porto@41.15,-8.61;Matosinhos@41.18,-8.69
mi 1832-1833: Gaia Sul@41.05,-8.58;Braga@41.55,-8.42;Viana do Castelo@41.69,-8.83;Guimarães@41.44,-8.29;Penafiel@41.21,-8.28;Vila Real@41.3,-7.74;Bragança@41.81,-6.76;Aveiro@40.64,-8.65;Viseu@40.66,-7.91;Coimbra@40.21,-8.43;Figueira da Foz@40.15,-8.86;Leiria@39.74,-8.81;Santarém@39.24,-8.69;Tomar@39.6,-8.41;Guarda@40.54,-7.27;Castelo Branco@39.82,-7.49;Portalegre@39.3,-7.43;Elvas@38.88,-7.16;Évora@38.57,-7.91;Beja@38.02,-7.86;Sines@37.96,-8.87;Mértola@37.64,-7.66;Odemira@37.6,-8.64;Alcácer do Sal@38.37,-8.51;Monchique@37.32,-8.56;São Brás de Alportel Norte@37.3,-7.9;Póvoa de Varzim@41.38,-8.76;Santo Tirso@41.34,-8.48''')
linha('carlistas','ES','''c 1833-1838, i 1839: Estella@42.67,-2.03;Lumbier Norte@42.8,-1.35;Elizondo@43.15,-1.52
i 1833-1834, c 1835-1838, i 1839: Durango@43.17,-2.63;Gernika@43.32,-2.68;Eibar@43.18,-2.47;Bergara@43.12,-2.41;Oñati@43.03,-2.41;Azpeitia@43.18,-2.27;Tolosa@43.13,-2.08;Ordizia@43.05,-2.18;Alsasua@42.9,-2.17;Llodio@43.14,-2.96
i 1833-1836, c 1837-1839: Berga@42.1,1.85;Cantavieja@40.53,-0.41
i 1833-1837, c 1838-1839: Morella@40.62,-0.1
i 1833-1839: Bilbao@43.26,-2.93;San Sebastián@43.32,-1.98;Pamplona@42.82,-1.64;Vitoria@42.85,-2.67;Tafalla@42.53,-1.67;Logroño@42.47,-2.45;Tudela@42.06,-1.6;Santander@43.46,-3.8;Burgos@42.34,-3.7;Miranda de Ebro@42.69,-2.95;Castro Urdiales@43.38,-3.22;Jaca@42.57,-0.55;Huesca@42.14,-0.41;Zaragoza@41.65,-0.89;Alcañiz@41.05,-0.13;Teruel@40.34,-1.11;Castellón@39.99,-0.04;Vinaròs@40.47,0.47;Tortosa@40.81,0.52;Lleida@41.62,0.62;Cardona@41.91,1.68;Vic@41.93,2.25;Manresa@41.73,1.83;Puigcerdà@42.43,1.93;Solsona@41.99,1.52;Ripoll@42.2,2.19;La Seu d'Urgell@42.36,1.46;Soria@41.77,-2.47;Calatayud@41.35,-1.64;Sangüesa@42.57,-1.28;Hondarribia@43.36,-1.79;Lucena del Cid@40.14,-0.28;Montalbán@40.83,-0.8;Aliaga@40.67,-0.7''')
# ---- Américas: independências
linha('venez','VE','''p 1815-1820: La Asunción@11.03,-63.86;Porlamar@10.96,-63.85
r 1815, p 1816-1820: Achaguas@7.78,-68.22;Guasdualito@7.24,-70.73;Mantecal@7.56,-69.14
r 1815-1816, p 1817-1820: Ciudad Bolívar@8.12,-63.55;Upata@8.01,-62.4;El Dorado@6.71,-61.64;Ciudad Guayana@8.35,-62.65;Caicara@7.64,-66.17;Tucupita@9.06,-62.05;Maturín@9.75,-63.18;El Tigre@8.89,-64.25;Pariaguán@8.84,-64.71
r 1815-1817, p 1818-1820: San Fernando de Apure@7.89,-67.47;Santa María de Ipire@8.81,-65.32
r 1815-1819, p 1820: Mérida@8.6,-71.14;Trujillo@9.37,-70.44;Barcelona@10.13,-64.69;Barinas@8.62,-70.21;Bailadores@8.25,-71.83;San Cristóbal@7.77,-72.22
r 1815-1820, p 1821-1822: Caracas@10.49,-66.88;Valencia@10.16,-68.0;Calabozo@8.93,-67.43;Barquisimeto@10.07,-69.32;San Carlos@9.66,-68.58;Guanare@9.04,-69.75;Ocumare@10.12,-66.78;Carora@10.17,-70.08;Zaraza@9.35,-65.32;Cumaná@10.46,-64.17;Carúpano@10.67,-63.25;Río Chico@10.32,-65.98;El Tocuyo@9.79,-69.79
r 1815-1822: Puerto Cabello@10.47,-68.01
r 1815-1820, p 1821, r 1822: Maracaibo@10.64,-71.61;Coro@11.4,-69.67;Altagracia@10.71,-71.52;Puerto Cumarebo@11.49,-69.35
x 1816-1820: San Fernando de Atabapo@4.05,-67.7;Esmeralda@3.17,-65.55;San Carlos RN@1.92,-67.06''')
linha('granada','CO,PA','''p 1815, r 1816-1818, p 1819: Bogotá@4.6,-74.08;Tunja@5.54,-73.36;Neiva@2.93,-75.28;Medellín@6.25,-75.56;Socorro@6.47,-73.26;Pamplona@7.38,-72.65;Quibdó@5.69,-76.66;Honda@5.2,-74.74;Ibagué@4.44,-75.24;Cartago@4.75,-75.91;Bucaramanga@7.12,-73.12;Santa Fe de Antioquia@6.56,-75.83;Manizales@5.07,-75.52;San José de Cúcuta@7.89,-72.5;Villavicencio@4.15,-73.64;Cali@3.44,-76.52;Buenaventura@3.88,-77.03
p 1815, r 1816, p 1817-1819: Yopal@5.34,-72.39;Arauca@7.08,-70.76;Tame@6.46,-71.74;Orocué@4.79,-71.34;Pore@5.73,-71.99
p 1815, r 1816-1819, p 1820: Popayán@2.44,-76.61
r 1815-1819, p 1820: Santa Marta@11.24,-74.2;Riohacha@11.54,-72.91;Valledupar@10.46,-73.25;Ocaña@8.24,-73.35;El Banco@9.0,-73.97
r 1815-1820: Cartagena@10.4,-75.51
p 1815, r 1816-1819, p 1820: Mompós@9.24,-74.43;Magangué@9.24,-74.75;Montería@8.75,-75.88;Barranquilla@10.97,-74.78;Sincelejo@9.3,-75.4
r 1815-1821: Pasto@1.21,-77.28;Ipiales@0.83,-77.64;La Unión@1.6,-77.13;Barbacoas@1.67,-78.14
r 1815-1818: Tumaco@1.8,-78.8
r 1815-1820: Panamá@8.95,-79.53;Portobelo@9.55,-79.65;Santiago de Veraguas@8.1,-80.98;David@8.43,-82.43;Los Santos@7.93,-80.41;Penonomé@8.52,-80.36;Yaviza@8.16,-77.69
p 1820: Bogotá@4.6,-74.08;Tunja@5.54,-73.36;Neiva@2.93,-75.28;Medellín@6.25,-75.56;Pamplona@7.38,-72.65;Quibdó@5.69,-76.66;Cartago@4.75,-75.91;Bucaramanga@7.12,-73.12;Santa Fe de Antioquia@6.56,-75.83;Honda@5.2,-74.74;Cali@3.44,-76.52;Buenaventura@3.88,-77.03;Yopal@5.34,-72.39;Arauca@7.08,-70.76;Villavicencio@4.15,-73.64
p 1821: Popayán@2.44,-76.61;Cali@3.44,-76.52;Neiva@2.93,-75.28;Buenaventura@3.88,-77.03;Tumaco@1.8,-78.8;Guapi@2.57,-77.89;La Plata@2.39,-75.89;Bogotá@4.6,-74.08;Mercaderes@1.79,-77.16''')
linha('peru','PE','''r 1820, p 1821-1823: Lima@-12.05,-77.03;Callao@-12.06,-77.15;Cañete@-13.08,-76.39
p 1820-1823: Huacho@-11.11,-77.61;Barranca@-10.75,-77.76;Trujillo@-8.11,-79.03;Chiclayo@-6.77,-79.84;Chimbote@-9.08,-78.58;Casma@-9.47,-78.31
r 1820, p 1821-1823: Piura@-5.19,-80.63;Tumbes@-3.57,-80.45;Cajamarca@-7.16,-78.51;Huaraz@-9.53,-77.53;Chachapoyas@-6.23,-77.87;Jaén@-5.71,-78.81;Huamachuco@-7.82,-78.05;Moyobamba@-6.03,-76.97;Iquitos@-3.75,-73.25;Tarapoto@-6.49,-76.36;Huari@-9.35,-77.17;Tayabamba@-8.28,-77.3
r 1820-1823: Cusco@-13.53,-71.97;Arequipa@-16.4,-71.54;Puno@-15.84,-70.03;Ayacucho@-13.16,-74.22;Huancayo@-12.07,-75.21;Jauja@-11.78,-75.5;Huancavelica@-12.79,-74.97;Tarma@-11.42,-75.69;Cerro de Pasco@-10.68,-76.26;Huánuco@-9.93,-76.24;Ica@-14.07,-75.73;Pisco@-13.71,-76.2;Nazca@-14.83,-74.94;Abancay@-13.63,-72.88;Andahuaylas@-13.66,-73.38;Tacna@-18.01,-70.25;Arica@-18.48,-70.33;Iquique@-20.21,-70.15;Moquegua@-17.19,-70.93;Camaná@-16.62,-72.71;Juliaca@-15.5,-70.13;Sicuani@-14.27,-71.23;Caravelí@-15.77,-73.37;Oxapampa@-10.57,-75.4;Tingo María@-9.3,-76.0;Quillabamba@-12.86,-72.69;Atalaya@-10.73,-73.76''')
linha('altoperu','BO','''a 1815, r 1816-1824: Santa Cruz@-17.79,-63.18;Samaipata@-18.18,-63.87;Vallegrande@-18.49,-64.11;Warnes@-17.51,-63.17;Portachuelo@-17.35,-63.39;Camiri Norte@-19.4,-63.5
a 1815, r 1816-1824: Padilla@-19.31,-64.3;Tarabuco Leste@-19.18,-64.6
a 1815-1824: Independencia@-17.08,-66.82;Inquisivi@-16.91,-67.14;Quime@-17.0,-67.22;Morochata@-17.23,-66.52
r 1815-1824: Cochabamba@-17.38,-66.16;La Paz@-16.5,-68.15;Oruro@-17.97,-67.11;Potosí@-19.58,-65.75;Sucre@-19.03,-65.26;Tarija@-21.53,-64.73;Tupiza@-21.45,-65.72;Aiquile@-18.2,-65.18;Mizque@-17.94,-65.34;Coroico@-16.19,-67.72;Chulumani@-16.41,-67.53;Trinidad@-14.83,-64.9;Uyuni@-20.46,-66.83;Quillacollo@-17.39,-66.28;Villa Tunari@-16.97,-65.42;Tarapaya@-19.4,-65.8;Caracollo@-17.63,-67.22;Camargo@-20.64,-65.21;Tarata@-17.61,-66.02;San Ignacio@-16.37,-60.96;Concepción BO@-16.13,-62.03;San José de Chiquitos@-17.85,-60.74;Roboré@-18.33,-59.76''')
linha('chile','CL','''p 1817, r 1818, p 1819: Concepción@-36.83,-73.05;Los Ángeles@-37.47,-72.35;Arauco@-37.25,-73.32
r 1817-1818, p 1819: Talcahuano@-36.72,-73.12
r 1817-1819: Puerto Varas@-41.32,-72.98;Valdivia@-39.81,-73.24;Osorno@-40.57,-73.14;San José de la Mariquina@-39.54,-72.96;Río Bueno@-40.33,-72.96
r 1817-1825: Ancud@-41.87,-73.82;Castro@-42.48,-73.76;Quellón@-43.12,-73.62;Achao@-42.47,-73.49;Maullín@-41.62,-73.6;Chaitén@-42.92,-72.71
p 1820-1825: Puerto Varas@-41.32,-72.98;Valdivia@-39.81,-73.24;Osorno@-40.57,-73.14;Río Bueno@-40.33,-72.96
p 1817-1825: Santiago@-33.45,-70.67;Talca@-35.43,-71.66;Chillán@-36.61,-72.1;Cauquenes@-35.97,-72.32
w 1817-1825: Temuco@-38.74,-72.6;Angol@-37.8,-72.71;Villarrica@-39.28,-72.23
x 1817-1825: Coyhaique@-45.57,-72.07;Puerto Aysén@-45.4,-72.7;Cochrane@-47.25,-72.57;Melinka@-43.9,-73.75;La Junta@-43.97,-72.4''')
linha('mexico','MX','''i 1815-1816, r 1817-1820: Tehuacán@18.46,-97.39;Zacatlán@19.93,-97.96;Zitácuaro@19.44,-100.36;Teotitlán@18.13,-97.07;Misantla@19.93,-96.85
i 1815-1817, r 1818-1820: Pénjamo@20.43,-101.72;Mezcala@20.33,-103.03;Comanja@21.32,-101.7
i 1815-1820: Huetamo@18.63,-100.9;Ajuchitlán@18.16,-100.5;Coahuayutla@18.32,-101.65;Zirándaro@18.48,-100.98;Tlatlaya@18.62,-100.21;Petatlán@17.54,-101.27;San Miguel Totolapan@18.17,-100.38;La Unión@17.98,-101.81
r 1815-1820: Mexico@19.43,-99.13;Puebla@19.04,-98.2;Veracruz@19.2,-96.13;Xalapa@19.53,-96.92;Orizaba@18.85,-97.1;Toluca@19.29,-99.66;Cuernavaca@18.92,-99.23;Pachuca@20.12,-98.73;Tulancingo@20.08,-98.36;Querétaro@20.59,-100.39;Guanajuato@21.02,-101.26;León@21.12,-101.68;San Luis Potosí@22.15,-100.98;Guadalajara@20.67,-103.35;Colima@19.24,-103.72;Morelia@19.7,-101.19;Uruapan@19.42,-102.06;Zamora@19.98,-102.28;Celaya@20.52,-100.81;Acapulco@16.86,-99.88;Chilpancingo@17.55,-99.5;Tixtla@17.57,-99.4;Taxco@18.56,-99.6;Iguala@18.34,-99.54;Teloloapan@18.37,-99.87;Tlapa@17.55,-98.58;Oaxaca@17.06,-96.72;Huajuapan@17.8,-97.78;Tuxpan@20.96,-97.4;Perote@19.56,-97.24;Tlaxcala@19.32,-98.24;Tepeji@18.6,-97.93;Pátzcuaro@19.51,-101.61;Tacámbaro@19.24,-101.46;La Piedad@20.34,-102.03;Irapuato@20.68,-101.35;Lagos@21.36,-101.93;Ocotlán@20.35,-102.77;Tejupilco@18.91,-100.15;Coalcomán@18.78,-103.16;Papantla@20.45,-97.32;Tuxtepec@18.09,-96.12''')
linha('brasil22','BR','''pt 1822: Salvador@-12.97,-38.5;Itaparica Norte@-12.75,-38.55;São Luís@-2.53,-44.3;Alcântara@-2.41,-44.41;Caxias@-4.86,-43.36;Itapecuru Mirim@-3.39,-44.36;Belém@-1.46,-48.5;Cametá@-2.24,-49.5;Santarém@-2.44,-54.71;Macapá@0.03,-51.07;Bragança@-1.05,-46.77;Marabá@-5.37,-49.12;Óbidos@-1.92,-55.52;Oeiras@-7.02,-42.13;Teresina@-5.09,-42.8;Campo Maior@-4.83,-42.17;Pastos Bons@-6.6,-44.08;Imperatriz@-5.53,-47.49;Altamira@-3.2,-52.21;Itaituba@-4.28,-55.98;Manaus@-3.12,-60.02;Tefé@-3.35,-64.71;Barcelos@-0.97,-62.93;São Gabriel@-0.13,-67.09;Boa Vista@2.82,-60.67;Tabatinga@-4.25,-69.94;Borba@-4.39,-59.59;Lábrea@-7.26,-64.8;Oiapoque@3.84,-51.83
br 1822: Cachoeira@-12.62,-38.96;Santo Amaro@-12.55,-38.71;Feira de Santana@-12.27,-38.97;Nazaré@-13.03,-39.01;Mata de São João@-12.53,-38.3;Valença@-13.37,-39.07;Ilhéus@-14.79,-39.05;Jacobina@-11.18,-40.52;Parnaíba@-2.9,-41.78;Piracuruca@-3.93,-41.71;Sobral@-3.69,-40.35;Fortaleza@-3.72,-38.54;Crato@-7.23,-39.41;Crateús@-5.18,-40.68;Icó@-6.4,-38.86;Recife@-8.05,-34.9;Petrolina@-9.39,-40.5;Barreiras@-12.15,-45.0;Natal@-5.79,-35.21;Aracaju@-10.91,-37.07;Cuiabá@-15.6,-56.1;Vila Bela@-15.01,-59.95;Porto Velho@-8.76,-63.9;Palmas@-10.18,-48.33;Porto Nacional@-10.71,-48.42;Alta Floresta@-9.88,-56.09;São Félix do Araguaia@-11.62,-50.67;Goiás@-15.93,-50.14;São Raimundo Nonato@-9.02,-42.7;Araguaína@-7.19,-48.2;Balsas Sul@-9.0,-46.0;Rio Branco@-9.97,-67.81''')
linha('cabanagem','BR','''c 1835: Belém@-1.46,-48.5;Barcarena@-1.51,-48.62;Vigia@-0.86,-48.14;Acará@-1.96,-48.2;Moju@-1.88,-48.77;Beja PA@-1.62,-48.88
b 1835: Cametá@-2.24,-49.5;Bragança@-1.05,-46.77;Tatuoca@-1.2,-48.5;Soure@-0.72,-48.52;Santarém@-2.44,-54.71;Capanema@-1.2,-47.18;Tomé-Açu@-2.42,-48.15;Muaná@-1.53,-49.22;Tucuruí@-3.77,-49.67;Salinópolis@-0.61,-47.36;Irituia@-1.77,-47.44''')
linha('farrapos','BR','''f 1835, b 1836-1839: Porto Alegre@-30.03,-51.23;São Leopoldo@-29.76,-51.15
f 1835-1839: Bagé@-31.33,-54.1;Piratini@-31.45,-53.1;Caçapava do Sul@-30.51,-53.49;São Gabriel@-30.34,-54.32;Alegrete@-29.78,-55.79;Santana do Livramento@-30.89,-55.53;Rosário do Sul@-30.25,-54.92;Uruguaiana@-29.75,-57.09;Dom Pedrito@-30.98,-54.67;Jaguarão@-32.56,-53.38;São Borja@-28.66,-56.0;Itaqui@-29.13,-56.55;São Sepé@-30.16,-53.57;Quaraí@-30.39,-56.45;Santiago@-29.19,-54.87;Santa Maria@-29.68,-53.8
f 1835, b 1836-1837, f 1838-1839: Rio Pardo@-29.99,-52.38;Cachoeira do Sul@-30.04,-52.89;Cruz Alta@-28.64,-53.61;Camaquã@-30.85,-51.81;Santo Ângelo@-28.3,-54.26
b 1835-1839: Rio Grande@-32.03,-52.1;São José do Norte@-32.01,-52.04;Torres@-29.33,-49.73;Lages@-27.82,-50.33;Santa Vitória do Palmar@-33.52,-53.37;Erechim@-27.63,-52.27;Laguna@-28.48,-48.78;Florianópolis@-27.6,-48.55
f 1835, b 1836-1839: Pelotas@-31.77,-52.34;Passo Fundo@-28.26,-52.41;Vacaria@-28.51,-50.93''')
# ---- Estados Unidos: povos com terra reconhecida em tratado, a leste do Mississippi (até o ano anterior à cessão ou à remoção)
linha('nacoes','US','''ck 1815-1837, eu 1838-1839: New Echota@34.54,-84.91;Dalton@34.77,-84.97;Rome@34.26,-85.16;Ellijay@34.69,-84.48;Canton@34.24,-84.49;Cartersville@34.17,-84.8;Fort Payne@34.44,-85.72;Chattanooga@35.03,-85.3;Cleveland TN@35.16,-84.87;Murphy@35.09,-84.03;Blue Ridge@34.86,-84.32;Cedartown@34.02,-85.25;Marietta@33.95,-84.55;Centre@34.15,-85.68;LaFayette@34.7,-85.28;Ducktown@35.04,-84.38
ck 1815-1818, eu 1819-1839: Franklin NC@35.18,-83.38;Bryson City@35.43,-83.45;Clarkesville@34.61,-83.52;Scottsboro@34.67,-86.03;Jasper TN@35.07,-85.63;Dayton TN@35.49,-85.01;Guntersville Norte@34.55,-86.25
cr 1815-1831, eu 1832-1839: Tuskegee@32.42,-85.69;Opelika@32.65,-85.38;Talladega@33.44,-86.1;Sylacauga@33.17,-86.25;Ashland@33.27,-85.84;Wedowee@33.31,-85.48;Dadeville@32.83,-85.76;Lanett@32.87,-85.19;Phenix City@32.47,-85.0;Eufaula@31.89,-85.15;Anniston Sul@33.55,-85.85;Union Springs@32.14,-85.71
cr 1815-1825, eu 1826-1839: Columbus GA@32.48,-84.98;LaGrange@33.04,-85.03;Carrollton@33.58,-85.08;Newnan@33.38,-84.8;Buena Vista@32.32,-84.52;Thomaston Oeste@32.88,-84.45;Greenville GA@33.03,-84.71
cr 1815-1820, eu 1821-1839: Griffin@33.25,-84.26;Forsyth@33.03,-83.94;Perry@32.46,-83.73;Decatur@33.77,-84.3;Jackson GA@33.29,-83.97
ct 1815-1829, eu 1830-1839: Philadelphia@32.77,-89.12;Louisville MS@33.12,-89.06;Macon MS@33.11,-88.56;Starkville@33.45,-88.82;Kosciusko@33.06,-89.59;Greenwood@33.52,-90.18;Meridian@32.36,-88.7;Carthage@32.73,-89.54;Winona@33.48,-89.73;Butler@32.09,-88.22;Grenada Sul@33.72,-89.8;Decatur MS@32.44,-89.11
ct 1815-1819, eu 1820-1839: Jackson MS@32.3,-90.18;Yazoo City@32.86,-90.41;Greenville MS@33.41,-91.06;Belzoni@33.18,-90.49;Rolling Fork@32.91,-90.88;Raymond@32.26,-90.42;Morton Sul@32.3,-89.65
cs 1815-1831, eu 1832-1839: Tupelo@34.26,-88.7;Pontotoc@34.25,-89.0;Oxford MS@34.37,-89.52;Holly Springs@34.77,-89.45;Corinth@34.93,-88.52;Batesville MS@34.31,-89.94;Aberdeen Oeste@33.88,-88.75;New Albany@34.49,-89.01;Iuka@34.81,-88.19;Hernando@34.82,-89.99;Coffeeville@33.98,-89.68;Tunica@34.68,-90.38
cs 1815-1817, eu 1818-1839: Memphis@35.15,-90.05;Jackson TN@35.61,-88.81;Paducah@37.08,-88.6;Dyersburg@36.03,-89.39;Paris TN@36.3,-88.33;Mayfield@36.74,-88.64;Savannah TN Oeste@35.22,-88.4;Bolivar@35.26,-88.99
se 1823-1839: Bartow@27.9,-81.84;Sebring@27.5,-81.44;Immokalee@26.42,-81.42;Everglades City@25.86,-81.38;Clewiston@26.75,-80.93;Miami Oeste@25.77,-80.6;Okeechobee@27.24,-80.83;Lake Wales@27.9,-81.59;LaBelle@26.76,-81.44
se 1821-1834, eu 1835-1839: Ocala@29.19,-82.14;Dade City@28.36,-82.2;Wildwood@28.87,-82.04;Kissimmee@28.29,-81.41
se 1821-1822, eu 1823-1839: Micanopy@29.5,-82.28;Tallahassee Leste@30.45,-84.0;Perry FL@30.12,-83.58;Mayo@30.05,-83.17
se 1821-1822: Bartow@27.9,-81.84;Sebring@27.5,-81.44;Immokalee@26.42,-81.42;Everglades City@25.86,-81.38;Clewiston@26.75,-80.93;Miami Oeste@25.77,-80.6;Okeechobee@27.24,-80.83;Lake Wales@27.9,-81.59;LaBelle@26.76,-81.44
eu 1821-1839: St. Augustine@29.89,-81.31;Pensacola@30.42,-87.22;Jacksonville@30.33,-81.66;Key West@24.56,-81.78;Tallahassee@30.44,-84.28;Tampa@27.95,-82.46;Daytona@29.21,-81.02;Fort Pierce@27.45,-80.33;Apalachicola@29.73,-84.98;Marianna@30.77,-85.23;Jupiter@26.93,-80.09
pw 1815-1831, eu 1832-1839: South Bend@41.68,-86.25;Rochester IN@41.06,-86.22;Plymouth@41.34,-86.31;Valparaiso@41.47,-87.06;Warsaw@41.24,-85.85;Winamac@41.05,-86.6;Kankakee@41.12,-87.86
pw 1815-1832, eu 1833-1839: Waukegan@42.36,-87.84;Elgin@42.04,-88.28;Milwaukee@43.04,-87.91;Sheboygan@43.75,-87.71;Kenosha@42.58,-87.82;DeKalb@41.93,-88.75
pw 1815-1820, eu 1821-1839: Kalamazoo@42.29,-85.59;Niles@41.83,-86.25;Battle Creek@42.32,-85.18;St. Joseph@42.1,-86.48;Coldwater@41.94,-85.0;Allegan@42.53,-85.86
mi 1815-1817, eu 1818-1839: Indianapolis@39.77,-86.16;Kokomo@40.49,-86.13;Muncie@40.19,-85.39;Lafayette IN@40.42,-86.88;Anderson@40.11,-85.68;Logansport@40.75,-86.36;Marion@40.56,-85.66;Franklin IN@39.48,-86.05
oj 1815-1835, eu 1836-1839: Traverse City@44.76,-85.62;Grand Rapids Norte@43.1,-85.67;Cadillac@44.25,-85.4;Gaylord@45.03,-84.67;Manistee@44.24,-86.32;Muskegon@43.23,-86.25;Petoskey@45.37,-84.96;Alpena Oeste@45.1,-83.7;Big Rapids@43.7,-85.48;Cheboygan@45.65,-84.47;St. Ignace@45.87,-84.73;Escanaba@45.75,-87.06;Newberry@46.35,-85.51
oj 1815-1818, eu 1819-1839: Saginaw@43.42,-83.95;Mount Pleasant@43.6,-84.77;Bay City@43.59,-83.89;Lansing@42.73,-84.56;Bad Axe@43.8,-83.0;Tawas City@44.27,-83.51;Flint Norte@43.15,-83.7;West Branch@44.28,-84.24
oj 1815-1839: Houghton@47.12,-88.57;Marquette@46.54,-87.4;Ashland WI@46.59,-90.88;Superior@46.72,-92.1;Rhinelander@45.64,-89.41;Rice Lake@45.51,-91.74;Ironwood@46.45,-90.17;Iron Mountain Norte@46.1,-88.3;Hayward@46.01,-91.48
eu 1815-1839: Detroit@42.33,-83.05;Port Huron@42.97,-82.42;Monroe@41.92,-83.4;Toledo@41.65,-83.54;Fort Wayne@41.08,-85.14;Chicago@41.88,-87.65;Cincinnati@39.1,-84.51;Vincennes@38.68,-87.53;Louisville@38.25,-85.76;Terre Haute@39.47,-87.41;Richmond IN@39.83,-84.89;Dayton@39.76,-84.19;Columbus@39.96,-83.0;Springfield OH@39.92,-83.81;Defiance@41.28,-84.36;Lima@40.74,-84.11;Peoria@40.69,-89.59;Springfield IL@39.8,-89.64;Danville IL@40.12,-87.63;Joliet@41.53,-88.08;Mackinac@45.85,-84.62;Bloomington IN@39.17,-86.53;Green Bay@44.51,-88.02
eu 1815-1839: Nashville@36.16,-86.78;Knoxville@35.96,-83.92;Huntsville@34.73,-86.59;Florence AL@34.8,-87.68;Decatur AL@34.61,-86.98;Tuscaloosa@33.21,-87.57;Birmingham@33.52,-86.8;Montgomery@32.37,-86.3;Selma@32.41,-87.02;Mobile@30.69,-88.04;Columbus MS@33.5,-88.42;Natchez@31.56,-91.4;Vicksburg@32.35,-90.88;Hattiesburg@31.33,-89.29;Laurel@31.69,-89.13;Demopolis@32.52,-87.84;Monticello MS@31.55,-90.11;Athens GA@33.96,-83.38;Gainesville GA@34.3,-83.82;Milledgeville@33.08,-83.23;Macon GA@32.84,-83.63;Augusta@33.47,-81.97;Hawkinsville@32.28,-83.47;Dothan@31.22,-85.39;Albany GA@31.58,-84.16;Bainbridge@30.9,-84.58;Troy AL@31.81,-85.97;Asheville@35.6,-82.55;Greeneville@36.16,-82.83;Columbia TN@35.62,-87.04;Shelbyville@35.48,-86.46;Sparta TN@35.93,-85.46;Clarksville@36.53,-87.36;Bowling Green@36.99,-86.44;Hopkinsville@36.87,-87.49;Owensboro@37.77,-87.11;Greenville SC@34.85,-82.4;Hamilton AL Leste@34.1,-87.6;Gadsden Oeste@34.0,-86.3;Maryville@35.76,-83.97;Waynesville@35.49,-82.99;New Orleans@29.95,-90.07;Monroe LA@32.51,-92.12;Helena@34.53,-90.59;Cape Girardeau@37.31,-89.52;Cairo@37.0,-89.18;Centreville AL@32.94,-87.14;Linden@35.62,-87.84
fx 1815-1839: Oshkosh Oeste@44.0,-88.9;Madison@43.07,-89.4;Wausau@44.96,-89.63;Rockford@42.27,-89.09;La Crosse@43.8,-91.24;Marinette@45.1,-87.63;Appleton@44.26,-88.41;Eau Claire@44.81,-91.5;Prairie du Chien@43.05,-91.14''')
# ---- saída
o=open('pontos35.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 1815-1839 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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
