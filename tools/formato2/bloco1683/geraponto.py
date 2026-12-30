"""Monta pontos43.txt: parte de quem mandava em cada cidade em 1700 (base1700.txt, tirado de ../bloco1700/pontos42.txt), troca a facção
nas que mudaram de mão em 1683-1699 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections,pickle,cidade
from shapely.geometry import Point
Y0,Y1=1683,1699
FORA={'afeg0'}
base=[]
for l in open('base1700.txt'):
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
# ---- África: os rozvis tomam Butua c. 1683 e expulsam os portugueses do planalto em 1693-1695; Mutapa ao norte, ligado a Portugal até 1692; costa suaíli sob Portugal até 1698
muda('az',"""1683-1692 mup: Mount Darwin;Bindura
1693-1699 mut: Mount Darwin;Bindura
1683-1699 x: Zumbo
1696-1699 x: Manica""")
novo+=[('az','ZW',f,a,b,'Centenary@-16.72,31.11;Mutoko Norte@-17.1,32.2;Mvurwi@-17.03,30.85') for a,b,f in((1683,1692,'mup'),(1693,1699,'mut'))]
novo+=[('az','MZ',f,a,b,'Mágoè@-15.82,31.7;Chioco@-16.42,32.83') for a,b,f in((1683,1692,'mup'),(1693,1699,'mut'))]
SUA=[x.split('@')[0] for r,cc,f,x in base if r=='ae' and f=='zan']; muda('ae','1683-1697 sua: '+';'.join(SUA))
# ---- Sudeste da Ásia: Saigon e Biên Hòa cambojanas até 1698; Surapati em Pasuruan desde 1686; Baçorá
muda('vietna','1683-1697 cj: Saigon;Mỹ Tho;Biên Hòa;Tây Ninh;Đồng Xoài;Bà Rịa')
muda('java','1683-1685 m: Malang;Pasuruan;Probolinggo;Lumajang')
muda('basra','1683-1693 o: '+';'.join(x.split('@')[0] for r,cc,f,x in base if r=='basra' and f=='p'))
muda('basra','1694-1696 mu: '+';'.join(x.split('@')[0] for r,cc,f,x in base if r=='basra' and f=='p'))
# ---- América do Norte: illinois até a virada do século; miamis no sul do lago Michigan até c. 1695
muda('nacoes',"""1683-1699 mi: Chicago
1683-1699 il: Peoria;Springfield IL;Danville IL;Bloomington IL;Decatur IL;Champaign;Mount Vernon IL;Carbondale;Harrisburg IL;Effingham Sul;Quincy IL;Jacksonville IL;Galesburg;Rock Island
1683-1699 oh: Detroit;Monroe
1683-1694 mi: South Bend;Rochester IN;Plymouth;Valparaiso;Warsaw;Winamac;Kankakee;Kalamazoo;Niles;Battle Creek;St. Joseph;Coldwater""")
# ---- Índia
CL=pickle.load(open('clio.pkl','rb')); clp=lambda n,y:[r[3] for r in CL if r[0]==n and r[1]<=y<=r[2]][0]
muda('india',"""1683-1688 m: Pune;Satara;Kolhapur;Belgaum;Wai;Karad;Baramati;Miraj;Ratnagiri;Alibag Sul;Savantwadi;Kittur
1689-1697 mw: Ratnagiri;Alibag Sul;Savantwadi
1683-1697 m: Gingee;Tiruvannamalai;Villupuram;Vriddhachalam;Vellore
1683-1689 m: Cuddalore
1683-1689 mg: Calcutta
1686-1688 mg: Solapur;Pandharpur
1683-1685 ca: Kurnool;Nandyal
1683-1686 ca: Bellary;Koppal;Gooty;Anantapur;Penukonda;Tumkur;Hiriyur;Sira;Chikballapur
1683-1687 ca: Adoni
1683-1685 bj: Raichur;Yadgir;Lingsugur;Solapur;Pandharpur;Dharwad;Hubli;Gadag;Badami;Bagalkot;Gajendragad
1683-1686 m: Bangalore;Hosur;Savandurga
1683-1688 m: Dharmapuri;Krishnagiri;Tirupattur
1683-1688 na: Salem;Namakkal;Attur
1683-1693 kl: Hassan
1683-1686 gk: Chingleput;Chittoor;Nellore;Ongole;Tirupati;Kavali;Arcot;Gurramkonda;Madanapalle;Cuddapah;Jammalamadugu;Proddatur""")
muda('india','1683-1699 mg: Bidar')
mudapol('india',clp('Bijapur Sultanate',1683).buffer(.05),'1683-1685 bj',{'mg'})
mudapol('india',clp('Golconda Sultanate',1683).buffer(.05),'1683-1686 gk',{'mg'})
# ---- Hungria, Croácia, Banato, Sérvia: praças tomadas pelos Habsburgos (a), otomanas (o), Sérvia ocupada (s) e Dalmácia (v = Veneza)
# Sind: província mogol de Thatta e distrito de Bhakkar (os Kalhoras só foram reconhecidos em 1701)
linha('india','IN,PK,NP,BD','mg 1683-1699: Thatta@24.75,67.92;Badin@24.65,68.84;Hyderabad do Sind@25.39,68.37;Mirpur Khas@25.53,69.01;Umerkot@25.36,69.74;Sehwan@26.42,67.86;Sukkur@27.7,68.86;Sanghar@26.05,68.95;Khipro@25.83,69.37;Mithi@24.74,69.8;Islamkot@24.7,70.18;Chhachhro@25.1,70.25;Gadra@25.75,70.6')
linha('hung','HU,SK,HR,RS,RO,BA,XK,BG,ME',"""a 1683-1698: Bratislava@48.15,17.11;Trnava@48.37,17.59;Banská Bystrica@48.74,19.15;Zvolen@48.57,19.13;Krupina@48.35,19.07;Trenčín@48.89,18.04;Topoľčany@48.56,18.17;Levice@48.22,18.6;Hlohovec@48.42,17.8;Nitra@48.31,18.09;Tokaj@48.12,21.41;Miskolc@48.1,20.79;Putnok@48.29,20.44;Nyíregyháza@47.95,21.72;Debrecen@47.53,21.63;Hajdúnánás@47.84,21.43;Mátészalka@47.95,22.32;Carei@47.68,22.47;Satu Mare@47.79,22.88;Štúrovo@47.8,18.72;Esztergom@47.79,18.74;Komárno@47.76,18.13;Győr@47.68,17.63;Pápa@47.33,17.47;Zalaegerszeg@46.84,16.84;Keszthely@46.77,17.25;Čakovec@46.38,16.43;Koprivnica@46.16,16.83;Križevci@46.03,16.54;Bjelovar@45.9,16.85;Sisak@45.49,16.37;Petrinja@45.44,16.28;Karlovac@45.49,15.55;Ogulin@45.27,15.23;Senj@44.99,14.9;Otočac@44.87,15.24;Balassagyarmat Norte@48.2,19.3;Tata@47.65,18.32
o 1683, a 1684-1698: Vác@47.78,19.13;Visegrád@47.79,18.97;Virovitica@45.83,17.38
o 1683-1684, a 1685-1698: Nové Zámky@47.99,18.16;Nitra Sul@48.2,18.1;Želiezovce@48.05,18.66;Nógrád@47.9,19.05;Balassagyarmat@48.08,19.3;Szolnok@47.17,20.18;Lučenec Sul@48.2,19.7;Salgótarján@48.1,19.8;Rimavská Sobota@48.38,20.02
o 1683-1685, a 1686-1698: Budapest@47.5,19.04;Hatvan@47.67,19.68;Gyöngyös@47.78,19.93;Cegléd@47.17,19.8;Kecskemét@46.91,19.69;Szeged@46.25,20.15;Hódmezővásárhely@46.42,20.33;Szentes@46.65,20.26;Kiskunfélegyháza@46.71,19.85;Pécs@46.07,18.23;Siklós@45.85,18.3;Kaposvár@46.36,17.8;Dombóvár@46.38,18.14;Simontornya@46.75,18.55;Szekszárd@46.35,18.71;Paks@46.62,18.86;Dunaújváros@46.96,18.94;Tamási@46.63,18.29
o 1683-1686, a 1687-1698: Eger@47.9,20.37;Mezőkövesd@47.81,20.57;Tiszafüred@47.62,20.76;Karcag@47.32,20.93;Várpalota@47.2,18.14;Mohács@45.99,18.68;Baja@46.18,18.95;Kalocsa@46.53,18.99;Osijek@45.55,18.69;Valpovo@45.66,18.42;Vukovar@45.35,19.0;Vinkovci@45.29,18.8;Našice@45.49,18.09;Ilok@45.22,19.38;Novi Sad@45.25,19.84;Sombor@45.77,19.11;Subotica@46.1,19.67;Bačka Topola@45.82,19.63;Vrbas@45.57,19.64;Senta@45.93,20.08
o 1683-1687, a 1688-1698: Székesfehérvár@47.19,18.41;Kostajnica@45.22,16.54;Siófok Leste@46.9,18.15
o 1683-1687, a 1688-1689, o 1690, a 1691-1698: Požega@45.33,17.67;Pakrac@45.43,17.19;Daruvar@45.59,17.23;Đakovo@45.31,18.41;Slavonski Brod@45.16,18.02;Nova Gradiška@45.26,17.38
o 1683-1687, a 1688-1689, o 1690-1698: Zemun@44.85,20.4;Sremska Mitrovica@44.97,19.61;Ruma@45.0,19.82
o 1683-1688, a 1689-1698: Szigetvár@46.05,17.81;Barcs@45.96,17.46;Nagyatád@46.23,17.36;Udbina@44.53,15.76;Gospić@44.55,15.37;Gračac@44.3,15.85;Korenica@44.74,15.71;Lički Osik@44.61,15.42
o 1683-1689, a 1690-1698: Nagykanizsa@46.45,16.99;Csurgó@46.25,17.1;Marcali@46.58,17.41;Lengyeltóti Oeste@46.67,17.6
o 1683-1691, a 1692-1698: Oradea@47.06,21.93;Marghita@47.33,22.34;Berettyóújfalu@47.22,21.54;Beiuș@46.67,22.35;Salonta@46.8,21.65
o 1683-1692, a 1693-1698: Ineu@46.43,21.84;Șiria@46.26,21.63;Sebiș@46.37,22.13
o 1683-1694, a 1695-1698: Gyula@46.64,21.28;Békéscsaba@46.68,21.09;Orosháza@46.56,20.67;Sarkad@46.74,21.38
o 1683-1687, a 1688-1689, o 1690-1691, a 1692-1694, o 1695-1698: Lipova@46.09,21.69
o 1683-1687, a 1688-1689, o 1690-1691, a 1692-1694, o 1695-1698: Lugoj@45.69,21.9;Caransebeș@45.41,22.22
o 1683-1687, a 1688-1698: Arad@46.18,21.32;Curtici@46.35,21.3;Pecica Norte@46.2,21.07
o 1683-1698: Vinga@46.01,21.2;Sânnicolau Mare@46.07,20.63;Timișoara@45.75,21.23;Zrenjanin@45.38,20.39;Kikinda@45.83,20.46;Pančevo@44.87,20.64;Vršac@45.12,21.3;Reșița@45.3,21.89;Oravița@45.03,21.69;Titel@45.21,20.3;Bihać@44.81,15.87;Cazin@44.97,15.94;Banja Luka@44.77,17.19;Prijedor@44.98,16.71;Bosanska Gradiška@45.14,17.25;Derventa@44.98,17.91;Brčko@44.87,18.81;Doboj@44.73,18.09;Tuzla@44.54,18.67;Zenica@44.2,17.91;Sarajevo@43.86,18.41;Jajce@44.34,17.27;Livno@43.83,17.0;Glamoč@44.05,16.85;Bosansko Grahovo@44.18,16.36;Drvar@44.37,16.38;Duvno@43.72,17.22;Mostar@43.34,17.81;Konjic@43.65,17.96;Foča@43.51,18.77;Nevesinje@43.26,18.11;Bileća@42.87,18.43;Trebinje@42.71,18.34;Imotski@43.45,17.22;Nikšić@42.77,18.95;Podgorica@42.44,19.26;Novi Pazar@43.14,20.51;Sjenica@43.27,20.0;Peć@42.66,20.29;Prijepolje@43.39,19.65;Vranje@42.55,21.9;Leskovac Sul@42.9,21.95;Pirot@43.16,22.59;Zvornik@44.39,19.1;Užice@43.86,19.85
o 1683-1687, s 1688-1689, o 1690-1698: Belgrado@44.8,20.47;Smederevo@44.66,20.93;Šabac@44.75,19.69;Valjevo@44.27,19.89;Lazarevac@44.38,20.26;Požarevac@44.62,21.19;Aranđelovac@44.31,20.56
o 1683-1688, s 1689, o 1690-1698: Kragujevac@44.01,20.91;Jagodina@43.98,21.26;Kruševac@43.58,21.33;Niš@43.32,21.9;Aleksinac@43.54,21.71;Zaječar@43.9,22.28;Negotin@44.23,22.53;Bor@44.08,22.1;Kraljevo@43.73,20.69;Čačak@43.89,20.35;Majdanpek@44.42,21.94;Pristina@42.66,21.17;Prizren@42.21,20.74;Kosovska Mitrovica@42.89,20.87
v 1683-1698: Zadar@44.12,15.23;Šibenik@43.73,15.9;Split@43.51,16.45;Klis@43.56,16.52;Trogir@43.52,16.25;Omiš@43.44,16.69;Kotor@42.42,18.77;Budva@42.29,18.84;Nin@44.24,15.18;Skradin@43.82,15.92;Benkovac@44.03,15.61;Obrovac@44.2,15.68;Karin@44.13,15.62;Makarska@43.3,17.02
o 1683, v 1684-1698: Drniš@43.86,16.16;Risan@42.51,18.7
o 1683-1685, v 1686-1698: Sinj@43.7,16.64;Trilj@43.62,16.72
o 1683-1686, v 1687-1698: Herceg Novi@42.45,18.54
o 1683-1687, v 1688-1698: Knin@44.04,16.2;Vrlika@43.91,16.4
o 1683-1689, v 1690-1698: Vrgorac@43.2,17.37
o 1683-1693, v 1694-1698: Metković@43.05,17.65;Opuzen@43.02,17.57;Gabela@43.06,17.69;Čitluk@43.23,17.7""")
# ---- Transilvânia (t), Alta Hungria de Thököly (k) e a Hungria habsburga (a)
linha('tran','HU,SK,UA,RO',"""t 1683-1689, a 1690-1699: Cluj@46.77,23.59;Dej@47.14,23.88;Bistrița@47.13,24.49;Târgu Mureș@46.54,24.56;Brașov@45.65,25.6;Sibiu@45.8,24.15;Făgăraș@45.84,24.97;Alba Iulia@46.07,23.57;Deva@45.88,22.91;Hațeg@45.61,22.95;Abrud@46.27,23.06;Zalău@47.19,23.06;Șimleu Silvaniei@47.23,22.8;Sighet@47.93,23.89;Khust@48.18,23.3;Tiachiv@48.01,23.57;Rakhiv@48.05,24.2;Borșa@47.65,24.66;Miercurea Ciuc@46.36,25.8;Gheorgheni@46.72,25.6;Sfântu Gheorghe@45.86,25.79;Târgu Secuiesc@46.0,26.14;Sighișoara@46.22,24.79;Mediaș@46.16,24.35;Năsăud@47.28,24.4;Reghin@46.78,24.7;Toplița@46.93,25.35;Chioar@47.44,23.6;Brad@46.13,22.79;Petroșani@45.42,23.37;Debrecen@47.53,21.63;Hajdúböszörmény@47.67,21.51;Aleșd@47.06,22.4;Târgu Lăpuș@47.45,23.86;Odorheiu@46.3,25.3;Aiud@46.31,23.72;Săcueni@47.35,22.1
a 1683-1699: Satu Mare@47.79,22.88;Baia Mare@47.66,23.58;Carei@47.68,22.47;Mátészalka@47.95,22.32;Banská Bystrica@48.74,19.15;Zvolen@48.57,19.13;Martin@49.07,18.92;Žilina@49.22,18.74;Trenčín@48.89,18.04;Bratislava@48.15,17.11;Nitra@48.31,18.09;Levice@48.22,18.6;Krupina@48.35,19.07;Prievidza@48.77,18.62;Brezno Oeste@48.8,19.5;Ružomberok@49.08,19.3
k 1683, a 1684-1699: Levoča@49.02,20.59;Kežmarok@49.14,20.43;Bardejov@49.29,21.28;Poprad@49.06,20.3;Liptovský Mikuláš@49.08,19.61;Stará Ľubovňa Sul@49.2,20.7
k 1683-1684, a 1685-1699: Košice@48.72,21.26;Prešov@49.0,21.24;Rožňava@48.66,20.53;Tokaj@48.12,21.41;Sárospatak@48.32,21.57;Szerencs@48.16,21.2;Ónod@48.0,20.91;Miskolc@48.1,20.79;Uzhhorod@48.62,22.29;Humenné@48.93,21.91;Michalovce@48.75,21.92;Trebišov@48.63,21.72;Stropkov@49.2,21.65;Revúca@48.68,20.12;Nyíregyháza@47.95,21.72;Kisvárda@48.22,22.08;Berehove Oeste@48.2,22.5;Putnok@48.29,20.44;Moldava@48.61,21.0;Velykyi Bereznyi@48.9,22.46
k 1683-1687, a 1688-1699: Mukachevo@48.44,22.72;Svaliava@48.55,22.99;Berehove@48.21,22.64""")
# ---- Grécia: conquistas venezianas
linha('gre','GR,AL',"""o 1683, v 1684-1698: Lefkada@38.83,20.7;Preveza@38.96,20.75;Vonitsa@38.92,20.89;Meganisi@38.64,20.78;Kalamos@38.62,20.92
o 1683-1684, v 1685-1698: Koroni@36.8,21.96;Kalamata@37.04,22.11;Gytheio@36.76,22.56;Areopoli@36.67,22.38;Messini@37.05,22.0
o 1683-1685, v 1686-1698: Pylos@36.91,21.7;Methoni@36.82,21.71;Kyparissia@37.25,21.67;Argos@37.63,22.73;Nafplio@37.57,22.8;Astros@37.41,22.73;Ermioni@37.39,23.25;Epidavros@37.6,23.13;Poros@37.5,23.45
o 1683-1686, v 1687-1698: Patras@38.25,21.73;Aigio@38.25,22.08;Corinto@37.94,22.93;Kiato@38.01,22.75;Mystras@37.07,22.37;Tripoli@37.51,22.38;Kalavryta@38.03,22.11;Pyrgos@37.67,21.44;Andritsaina@37.49,21.9;Megalopoli@37.4,22.14;Dimitsana@37.6,22.04;Leonidio@37.17,22.86;Nafpaktos@38.39,21.83;Amaliada@37.8,21.35;Vytina@37.67,22.18;Molaoi@36.81,22.85;Andravida@37.9,21.27;Kyllini@37.93,21.15;Kranidi@37.38,23.16;Égina@37.74,23.45;Hidra@37.34,23.47;Agkistri@37.7,23.35;Salamina@37.96,23.5
o 1683-1689, v 1690-1698: Monemvasia@36.69,23.05;Neapoli@36.51,23.06
o 1683-1686, v 1687, o 1688-1698: Atenas@37.98,23.73;Pireu@37.94,23.65;Marousi@38.05,23.8;Koropi@37.9,23.87
v 1683-1698: Zakynthos@37.79,20.9
o 1683-1698: Elefsina@38.06,23.54;Megara@38.0,23.34;Thiva@38.32,23.32;Livadeia@38.44,22.88;Amfissa@38.53,22.38;Chalkida@38.46,23.6;Lamia@38.9,22.43;Karpenisi@38.91,21.79;Agrinio@38.62,21.41;Mesolongi@38.37,21.43;Astakos@38.53,21.08;Amfilochia@38.86,21.17;Arta@39.16,20.99;Parga Norte@39.35,20.5;Ioannina@39.66,20.85;Trikala@39.56,21.77;Volos@39.36,22.94;Marathon@38.15,23.96;Lavrio@37.71,24.05;Eantio Norte@38.4,23.0;Lidoriki@38.53,22.2;Antirrio Norte@38.45,21.7""")
# ---- Países Baixos do Sul: f = França, p = Espanha
linha('belg','BE',"""f 1683, p 1684-1688, f 1689-1697, p 1698-1699: Kortrijk@50.83,3.26
f 1683, p 1684-1699: Diksmuide@51.03,2.86
p 1683, f 1684-1697, p 1698-1699: Chimay@50.05,4.32;Beaumont@50.24,4.24
p 1683-1690, f 1691-1697, p 1698-1699: Mons@50.45,3.95;Quiévrain@50.4,3.68;Dour@50.4,3.78
p 1683-1691, f 1692-1694, p 1695-1699: Namur@50.47,4.87
p 1683-1692, f 1693-1697, p 1698-1699: Charleroi@50.41,4.44;Binche@50.41,4.17
p 1683-1696, f 1697, p 1698-1699: Ath@50.63,3.78
p 1683-1699: Bruxelles@50.85,4.35;Antwerpen@51.22,4.4;Gent@51.05,3.73;Brugge@51.21,3.22;Oostende@51.22,2.92;Nieuwpoort@51.13,2.75;Mechelen@51.03,4.48;Leuven@50.88,4.7;Oudenaarde@50.85,3.6;Dendermonde@51.03,4.1;Aalst@50.94,4.04;Nivelles@50.6,4.33;Soignies@50.58,4.07;Halle@50.73,4.24;Geraardsbergen@50.77,3.88;Tielt@51.0,3.33;Deinze@50.98,3.53;Roeselare Norte@51.0,3.13;Gembloux@50.56,4.7;Wavre@50.72,4.61;Tienen@50.81,4.94;Zoutleeuw@50.83,5.1;Turnhout@51.32,4.94;Walcourt Norte@50.3,4.5;Fosses@50.4,4.7;Ronse@50.75,3.6;Wevelgem Norte@50.9,3.25;Lessines@50.71,3.83;Limbourg@50.61,5.94;Andenne@50.49,5.1;Bouvignes@50.28,4.89;Hannut@50.67,5.08""")
# ---- Renânia: praças imperiais ocupadas pela França na Guerra dos Nove Anos
linha('ren','DE',"""x 1683-1687, f 1688-1697, x 1698-1699: Speyer@49.32,8.43;Worms@49.63,8.36;Neustadt@49.35,8.14;Kaiserslautern@49.44,7.77;Bad Kreuznach@49.84,7.86;Alzey@49.74,8.12;Frankenthal@49.53,8.35;Pirmasens@49.2,7.61;Kusel@49.54,7.4;Kirn@49.79,7.46;Trier@49.76,6.64;Traben-Trarbach@49.95,7.12;Bernkastel@49.92,7.07;Wittlich@49.99,6.89;Simmern@49.98,7.52;Saarburg@49.61,6.55;Idar-Oberstein@49.71,7.31;Rockenhausen@49.63,7.82;Birkenfeld@49.65,7.16;Bergzabern@49.1,8.0;Germersheim@49.22,8.37;Konz@49.7,6.58
x 1683-1687, f 1688, x 1689-1699: Mainz@50.0,8.27;Heidelberg@49.41,8.7;Mannheim@49.49,8.47;Bonn@50.73,7.1;Kaiserswerth@51.3,6.74;Oppenheim@49.86,8.36;Bingen@49.97,7.9;Ingelheim@49.97,8.06;Neuss@51.2,6.69;Rheinberg@51.55,6.6
x 1683-1699: Koblenz@50.36,7.59;Karlsruhe@49.01,8.4;Durlach@49.0,8.47;Linkenheim@49.13,8.41;Rastatt@48.86,8.2;Bruchsal@49.12,8.6;Boppard@50.23,7.59;Mayen@50.33,7.22;Cochem@50.15,7.17;Daun@50.2,6.83;Prüm@50.21,6.42;Gerolstein@50.22,6.66;Köln@50.94,6.96;Düsseldorf@51.23,6.78;Jülich@50.92,6.36;Aachen@50.78,6.08;Euskirchen@50.66,6.79;Siegburg@50.8,7.2;Krefeld@51.33,6.56;Moers@51.45,6.62;Ratingen@51.3,6.85;Frankfurt@50.11,8.68;Wiesbaden@50.08,8.24;Darmstadt@49.87,8.65;Bensheim@49.68,8.62;Weinheim@49.55,8.67;Mosbach@49.35,9.14;Sinsheim@49.25,8.88;Bruchsal@49.12,8.6;Bitburg@49.97,6.52;Sankt Goar@50.15,7.71;Bacharach@50.06,7.77;Kastellaun@50.07,7.44;Zell@50.03,7.18;Andernach@50.44,7.4;Remagen@50.58,7.23;Brühl@50.83,6.9;Grevenbroich@51.09,6.59;Geldern@51.52,6.32;Königswinter@50.67,7.19;Schwetzingen@49.38,8.57;Ladenburg@49.47,8.61""")
# ---- Catalunha e Irlanda
linha('cat','ES',"""e 1683-1692, f 1693-1697, e 1698-1699: Roses@42.26,3.18;Castelló d'Empúries@42.26,3.07
e 1683-1693, f 1694-1697, e 1698-1699: Girona@41.98,2.82;Figueres@42.27,2.96;Palamós@41.85,3.13;Hostalric@41.75,2.64;Torroella@42.04,3.13;Sant Feliu de Guíxols@41.78,3.03;Banyoles@42.12,2.77;La Bisbal@41.96,3.04;Santa Coloma de Farners@41.86,2.66;Blanes Norte@41.7,2.79
e 1683-1696, f 1697, e 1698-1699: Barcelona@41.39,2.17;Mataró@41.54,2.44;Granollers@41.61,2.29;Badalona@41.45,2.25
e 1683-1699: Vic@41.93,2.25;Olot@42.18,2.49;Ripoll@42.2,2.19;Manresa@41.73,1.83;Martorell@41.47,1.93;Vilafranca del Penedès@41.35,1.7;Tarragona@41.12,1.25;Igualada@41.58,1.62;Berga@42.1,1.85;Terrassa@41.56,2.01;Sant Celoni Oeste@41.72,2.4;Sitges@41.24,1.81""")
linha('irl','IE,GB',"""i 1683-1688, j 1689, i 1690-1699: Dublin@53.35,-6.26;Drogheda@53.72,-6.35;Dundalk Sul@53.95,-6.42;Wexford@52.34,-6.46;Waterford@52.26,-7.11;Kilkenny@52.65,-7.25;Cork@51.9,-8.47;Kinsale@51.71,-8.53;Youghal@51.95,-7.85;Carlow@52.84,-6.93;Clonmel@52.35,-7.7;Cashel@52.52,-7.89;Tullamore@53.27,-7.49;Navan@53.65,-6.68;Mullingar@53.53,-7.34;Port Laoise@53.03,-7.3;Wicklow@52.98,-6.04;Naas@53.22,-6.66;Birr@53.1,-7.91;Mallow@52.14,-8.65;Longford@53.73,-7.8;Charlemont@54.45,-6.68
i 1683-1688, j 1689-1690, i 1691-1699: Limerick@52.66,-8.62;Galway@53.27,-9.05;Athlone Oeste@53.42,-7.95;Castlebar@53.86,-9.3;Westport@53.8,-9.52;Ennis@52.84,-8.98;Tralee@52.27,-9.7;Killarney@52.06,-9.51;Listowel@52.45,-9.49;Roscommon@53.63,-8.19;Tuam@53.51,-8.85;Loughrea@53.2,-8.57;Belmullet@54.22,-9.99;Ballina@54.12,-9.16;Carrick@53.95,-8.09;Clifden@53.49,-10.02;Sligo@54.27,-8.48;Kilrush@52.64,-9.49;Cahersiveen@51.95,-10.22;Boyle@53.97,-8.3
i 1683-1699: Belfast@54.6,-5.93;Derry@55.0,-7.31;Enniskillen@54.34,-7.64;Carrickfergus@54.72,-5.81;Coleraine@55.13,-6.67;Omagh@54.6,-7.3;Newry@54.18,-6.34;Armagh@54.35,-6.65;Downpatrick@54.33,-5.72;Donegal@54.65,-8.11;Letterkenny@54.95,-7.73;Dungloe@54.95,-8.36;Ballyshannon@54.5,-8.19;Monaghan@54.25,-6.97;Cavan@53.99,-7.36;Carndonagh@55.25,-7.26;Belturbet@54.1,-7.45""")
# ---- Podólia otomana e guarnições polonesas na Moldávia
linha('pod','UA,MD',"""d 1683-1698: Kamianets-Podilskyi@48.68,26.58;Zhvanets@48.55,26.49;Dunaivtsi@48.89,26.86;Nova Ushytsia Oeste@48.84,27.1
d 1683, p 1684-1698: Khmelnytskyi@49.42,26.99;Medzhybizh@49.44,27.41;Bar@49.08,27.68;Sataniv@49.25,26.26;Chortkiv@49.02,25.8;Horodok@49.17,26.58;Mohyliv@48.45,27.8;Zalishchyky@48.64,25.74;Letychiv@49.38,27.62;Buchach@49.06,25.4;Yarmolyntsi@49.19,26.84;Nova Ushytsia@48.84,27.28
p 1683-1698: Ternopil@49.55,25.59;Zbarazh@49.66,25.78;Starokostiantyniv@49.76,27.2;Khmilnyk@49.56,27.96;Vinnytsia@49.23,28.47;Bratslav@48.82,28.94;Sniatyn@48.45,25.57;Kolomyia@48.53,25.04;Terebovlia@49.3,25.69;Volochysk@49.53,26.17;Zhmerynka@49.04,28.11;Yampil@48.24,28.29;Berezhany@49.45,24.94""")
linha('mold','RO,MD,UA',"""m 1683-1690, p 1691-1698, m 1699: Suceava@47.65,26.26;Câmpulung@47.53,25.56;Târgu Neamț@47.2,26.36;Rădăuți@47.84,25.92;Vatra Dornei@47.35,25.36;Gura Humorului@47.55,25.89;Soroca@48.16,28.28
m 1683-1699: Iași@47.16,27.59;Botoșani@47.75,26.67;Chernivtsi@48.29,25.94;Dorohoi@47.96,26.4;Piatra Neamț@46.93,26.37;Roman@46.92,26.93;Fălticeni Leste@47.4,26.6;Bălți@47.76,27.93;Hotin@48.51,26.49;Orhei@47.38,28.82;Chișinău@47.01,28.86;Bacău@46.57,26.91;Vaslui@46.64,27.73;Florești@47.9,28.3;Dondușeni@48.24,27.6;Rezina@47.75,28.96;Siret@47.95,26.07;Storozhynets@48.16,25.72;Edineț@48.17,27.31;Drochia@48.03,27.81;Pașcani@47.25,26.72;Bicaz@46.91,26.09""")
# ---- saída
o=open('pontos43.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 1683-1699 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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
