"""Monta pontos44.txt: parte de quem mandava em cada cidade em 1683 (base1683.txt, tirado de ../bloco1683/pontos43.txt), troca a facção
nas que mudaram de mão em 1660-1682 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections,pickle,cidade
from shapely.geometry import Point
Y0,Y1=1660,1682
FORA={'ren','cat','irl','mold','gre','hung','tran','pod','belg'}   # sem divisão neste período ou refeitas abaixo
base=[]
for l in open('base1683.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 1683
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
muda('cabo','1660-1678 x: Stellenbosch\n1660-1682 x: Paarl;Worcester')
muda('hasa','1660-1669 ot: '+';'.join(x.split('@')[0] for r,cc,f,x in base if r=='hasa' and f=='k'))
muda('basra','1660-1667 af: '+';'.join(x.split('@')[0] for r,cc,f,x in base if r=='basra'))
linha('basra','IQ',"""o 1660-1667: Baghdad@33.31,44.37;Kut@32.51,45.82;Ad Diwaniyah@31.99,44.93;Najaf@32.0,44.33;Karbala@32.62,44.02;Hillah@32.48,44.43;Badra@33.11,45.96;Ali al-Gharbi@32.46,46.69;Shabakah@30.8,43.7;Nukhayb@32.04,42.25;Ar Rutbah@33.04,40.28;Samarra@34.2,43.87;Kirkuk@35.47,44.39;Mosul@36.34,43.13;Al-Rumaitha@31.53,45.2;Sulaymaniyah@35.56,45.43""")
muda('minang','1660-1662 ac: '+';'.join(x.split('@')[0] for r,cc,f,x in base if r=='minang' and f=='h'))
muda('vietna','1660-1676 mc: Cao Bằng')
muda('java',"""1660-1676 m: Bandung;Cirebon;Indramayu;Karawang;Cianjur;Sukabumi;Pangandaran Norte;Pelabuhan Ratu
1660-1677 m: Semarang
1676 t: Surabaya;Tuban;Rembang;Kudus
1676-1677 t: Sampang;Bangkalan;Sumenep
1676-1678 t: Pasuruan;Probolinggo
1677 t: Kediri;Madiun;Ponorogo;Tulungagung;Bojonegoro;Lumajang
1677-1678 t: Malang""")
linha('ao','GH','ga 1660-1676, akw 1677-1682: Ayawaso@5.68,-0.28;Nungua@5.65,-0.08;Prampram@5.72,0.12')
linha('ac','AO','nd 1660-1670, po 1671-1682: Pungo Andongo@-9.67,15.58')
muda('nacoes','1660-1678 oh: '+';'.join(x.split('@')[0] for r,cc,f,x in base if r=='nacoes' and f=='mi'))
muda('india',"""1660-1663 mg: Pune;Baramati
1665-1669 mg: Pune;Baramati
1660-1672 bj: Satara;Kolhapur;Karad;Miraj
1660-1676 bj: Belgaum;Kittur
1660 bj: Ratnagiri
1660-1663 bj: Savantwadi
1660-1676 bj: Gingee;Cuddalore;Tiruvannamalai;Villupuram;Vriddhachalam;Bangalore;Hosur;Savandurga;Dharmapuri;Krishnagiri;Tirupattur
1660-1677 bj: Vellore
1660-1672 bj: Kurnool;Nandyal;Adoni;Bellary;Koppal;Gooty;Anantapur;Penukonda;Tumkur;Hiriyur;Sira;Chikballapur
1660-1664 pt: Mumbai
1661-1662 mg: Cooch Behar;Dinhata;Tufanganj""")
# Assam: Kamrup mudou de mãos quatro vezes entre o Império Mogol e os ahoms; em 1662 Mir Jumla ocupava a capital
linha('assam','IN',"""a 1660-1661, m 1662-1666, a 1667-1678, m 1679-1681, a 1682: Guwahati@26.18,91.75;Nalbari@26.44,91.44;Barpeta@26.32,91.0;Rangiya@26.45,91.62;Mangaldoi Oeste@26.45,91.95
a 1660-1661, o 1662, a 1663-1682: Tezpur@26.63,92.8;Nagaon@26.35,92.68;Kaliabor@26.54,92.96;Jorhat@26.75,94.2;Sibsagar@26.98,94.64;Garhgaon@26.93,94.75
a 1660-1682: Namrup@27.19,95.33;Dibrugarh@27.48,94.91;Lakhimpur@27.24,94.1;Sadiya@27.83,95.66
m 1660-1682: Goalpara@26.17,90.62;Dhubri@26.02,89.98""")
linha('hung','HU,SK,HR,RS,RO,BA,XK,BG,ME',"""a 1660-1682: Tokaj@48.12,21.41;Lučenec Norte@48.43,19.75;Hnúšťa@48.58,19.95;Detva@48.55,19.42;Rožňava@48.66,20.53;Miskolc@48.1,20.79;Putnok@48.29,20.44;Nyíregyháza@47.95,21.72;Debrecen@47.53,21.63;Hajdúnánás@47.84,21.43;Mátészalka@47.95,22.32;Carei@47.68,22.47;Satu Mare@47.79,22.88;Komárno@47.76,18.13;Győr@47.68,17.63;Pápa@47.33,17.47;Zalaegerszeg@46.84,16.84;Keszthely@46.77,17.25;Veszprém@47.09,17.91;Tata@47.65,18.32;Čakovec@46.38,16.43;Koprivnica@46.16,16.83;Križevci@46.03,16.54;Bjelovar@45.9,16.85;Sisak@45.49,16.37;Petrinja@45.44,16.28;Karlovac@45.49,15.55;Ogulin@45.27,15.23;Senj@44.99,14.9;Otočac@44.87,15.24;Bratislava@48.15,17.11;Trnava@48.37,17.59;Banská Bystrica@48.74,19.15;Zvolen@48.57,19.13;Krupina@48.35,19.07;Trenčín@48.89,18.04;Topoľčany@48.56,18.17
a 1660-1662, o 1663, a 1664-1682: Nitra@48.31,18.09;Levice@48.22,18.6;Hlohovec@48.42,17.8
a 1660-1662, o 1663-1682: Nové Zámky@47.99,18.16;Nitra Sul@48.2,18.1;Želiezovce@48.05,18.66;Nógrád@47.9,19.05;Balassagyarmat@48.08,19.3
o 1660-1682: Esztergom@47.79,18.74;Zemun@44.85,20.4;Sremska Mitrovica@44.97,19.61;Smederevo@44.66,20.93;Šabac@44.75,19.69;Valjevo@44.27,19.89;Lazarevac@44.38,20.26;Požarevac@44.62,21.19;Kragujevac@44.01,20.91;Kruševac@43.58,21.33;Niš@43.32,21.9;Zaječar@43.9,22.28;Negotin@44.23,22.53;Kraljevo@43.73,20.69;Pristina@42.66,21.17;Prizren@42.21,20.74;Kosovska Mitrovica@42.89,20.87;Vršac@45.12,21.3;Oravița@45.03,21.69;Bosanska Gradiška@45.14,17.25;Doboj@44.73,18.09;Tuzla@44.54,18.67;Zenica@44.2,17.91;Sarajevo@43.86,18.41;Jajce@44.34,17.27;Livno@43.83,17.0;Glamoč@44.05,16.85;Bosansko Grahovo@44.18,16.36;Duvno@43.72,17.22;Mostar@43.34,17.81;Konjic@43.65,17.96;Foča@43.51,18.77;Nevesinje@43.26,18.11;Bileća@42.87,18.43;Trebinje@42.71,18.34;Nikšić@42.77,18.95;Podgorica@42.44,19.26;Novi Pazar@43.14,20.51;Peć@42.66,20.29;Prijepolje@43.39,19.65;Vranje@42.55,21.9;Pirot@43.16,22.59;Užice@43.86,19.85;Štúrovo@47.8,18.72;Vác@47.78,19.13;Visegrád@47.79,18.97;Virovitica@45.83,17.38;Szolnok@47.17,20.18;Lučenec Sul@48.2,19.7;Salgótarján@48.1,19.8;Budapest@47.5,19.04;Hatvan@47.67,19.68;Gyöngyös@47.78,19.93;Cegléd@47.17,19.8;Kecskemét@46.91,19.69;Szeged@46.25,20.15;Hódmezővásárhely@46.42,20.33;Szentes@46.65,20.26;Pécs@46.07,18.23;Siklós@45.85,18.3;Kaposvár@46.36,17.8;Dombóvár@46.38,18.14;Simontornya@46.75,18.55;Szekszárd@46.35,18.71;Dunaújváros@46.96,18.94;Eger@47.9,20.37;Mezőkövesd@47.81,20.57;Tiszafüred@47.62,20.76;Karcag@47.32,20.93;Várpalota@47.2,18.14;Mohács@45.99,18.68;Baja@46.18,18.95;Kalocsa@46.53,18.99;Osijek@45.55,18.69;Valpovo@45.66,18.42;Našice@45.49,18.09;Novi Sad@45.25,19.84;Sombor@45.77,19.11;Subotica@46.1,19.67;Székesfehérvár@47.19,18.41;Siófok Leste@46.9,18.15;Kostajnica@45.22,16.54;Požega@45.33,17.67;Pakrac@45.43,17.19;Daruvar@45.59,17.23;Slavonski Brod@45.16,18.02;Nova Gradiška@45.26,17.38;Szigetvár@46.05,17.81;Barcs@45.96,17.46;Nagyatád@46.23,17.36;Nagykanizsa@46.45,16.99;Csurgó@46.25,17.1;Marcali@46.58,17.41;Lengyeltóti Oeste@46.67,17.6;Udbina@44.53,15.76;Gospić@44.55,15.37;Gračac@44.3,15.85;Korenica@44.74,15.71;Lički Osik@44.61,15.42;Bihać@44.81,15.87;Cazin@44.97,15.94;Prijedor@44.98,16.71;Oradea@47.06,21.93;Marghita@47.33,22.34;Berettyóújfalu@47.22,21.54;Salonta@46.8,21.65;Beiuș@46.67,22.35;Ineu@46.43,21.84;Șiria@46.26,21.63;Sebiș@46.37,22.13;Gyula@46.64,21.28;Békéscsaba@46.68,21.09;Orosháza@46.56,20.67;Sarkad@46.74,21.38;Lipova@46.09,21.69;Arad@46.18,21.32;Timișoara@45.75,21.23;Belgrado@44.8,20.47;Banja Luka@44.77,17.19;Lugoj@45.69,21.9
v 1660-1682: Zadar@44.12,15.23;Šibenik@43.73,15.9;Split@43.51,16.45;Klis@43.56,16.52;Trogir@43.52,16.25;Kotor@42.42,18.77;Budva@42.29,18.84;Nin@44.24,15.18
o 1660-1682: Skradin@43.82,15.92;Benkovac@44.03,15.61;Obrovac@44.2,15.68;Karin@44.13,15.62;Makarska@43.3,17.02;Omiš Leste@43.45,16.85;Drniš@43.86,16.16;Risan@42.51,18.7;Sinj@43.7,16.64;Trilj@43.62,16.72;Herceg Novi@42.45,18.54;Knin@44.04,16.2;Vrlika@43.91,16.4;Vrgorac@43.2,17.37;Metković@43.05,17.65;Imotski@43.45,17.22""")
linha('tran','HU,SK,UA,RO',"""t 1660-1682: Cluj@46.77,23.59;Dej@47.14,23.88;Bistrița@47.13,24.49;Târgu Mureș@46.54,24.56;Brașov@45.65,25.6;Sibiu@45.8,24.15;Făgăraș@45.84,24.97;Alba Iulia@46.07,23.57;Deva@45.88,22.91;Hațeg@45.61,22.95;Abrud@46.27,23.06;Zalău@47.19,23.06;Șimleu Silvaniei@47.23,22.8;Sighet@47.93,23.89;Khust@48.18,23.3;Tiachiv@48.01,23.57;Rakhiv@48.05,24.2;Borșa@47.65,24.66;Miercurea Ciuc@46.36,25.8;Gheorgheni@46.72,25.59;Sfântu Gheorghe@45.86,25.79;Debrecen@47.53,21.63
a 1660-1682: Satu Mare@47.79,22.88;Baia Mare@47.66,23.58;Carei@47.68,22.47;Mátészalka@47.95,22.32;Banská Bystrica@48.74,19.15;Zvolen@48.57,19.13;Martin@49.07,18.92;Žilina@49.22,18.74;Trenčín@48.89,18.04;Bratislava@48.15,17.11;Nitra@48.31,18.09;Levice@48.22,18.6;Krupina@48.35,19.07;Prievidza@48.77,18.62;Brezno Oeste@48.8,19.5;Ružomberok@49.08,19.3;Mukachevo@48.44,22.72;Svaliava@48.55,22.99;Berehove@48.21,22.64;Levoča@49.02,20.59;Kežmarok@49.14,20.43;Poprad@49.06,20.3;Liptovský Mikuláš@49.08,19.61
o 1660-1682: Oradea@47.06,21.93;Eger@47.9,20.37;Gyöngyös@47.78,19.93;Hatvan@47.67,19.68;Szolnok@47.17,20.2;Jászberény@47.5,19.91;Tiszafüred@47.62,20.76;Karcag@47.32,20.93;Gyula@46.65,21.28;Békéscsaba@46.68,21.09;Szeged@46.25,20.15;Szarvas@46.87,20.55;Arad@46.17,21.32;Lipova@46.09,21.69;Ineu@46.43,21.84;Salonta@46.8,21.66;Beiuș@46.67,22.35;Marghita@47.35,22.33;Timișoara@45.75,21.23;Lugoj@45.69,21.9;Fiľakovo@48.27,19.82;Salgótarján@48.1,19.8;Mezőkövesd@47.81,20.57;Berettyóújfalu@47.22,21.54;Făget@45.85,22.18;Reșița@45.3,21.89;Vršac@45.12,21.3;Zrenjanin@45.38,20.39;Kikinda@45.83,20.46
a 1660-1681, k 1682: Košice@48.72,21.26;Prešov@49.0,21.24;Rožňava@48.66,20.53;Tokaj@48.12,21.41;Sárospatak@48.32,21.57;Szerencs@48.16,21.2;Ónod@48.0,20.91;Miskolc@48.1,20.79;Uzhhorod@48.62,22.29;Humenné@48.93,21.91;Michalovce@48.75,21.92;Trebišov@48.63,21.72;Bardejov@49.29,21.28;Stropkov@49.2,21.65;Nyíregyháza@47.95,21.72;Kisvárda@48.22,22.08;Moldava@48.61,21.0""")
# margem direita do Dniepre e Podólia
linha('hetd','UA,MD',"""p 1660-1671, d 1672-1682: Kamianets-Podilskyi@48.68,26.58;Zhvanets@48.55,26.49;Dunaivtsi@48.89,26.86;Khmelnytskyi@49.42,26.99;Medzhybizh@49.44,27.41;Bar@49.08,27.68;Sataniv@49.25,26.26;Chortkiv@49.02,25.8;Horodok@49.17,26.58;Mohyliv@48.45,27.8;Zalishchyky@48.64,25.74;Letychiv@49.38,27.62;Buchach@49.06,25.4;Yarmolyntsi@49.19,26.84;Nova Ushytsia@48.84,27.28
p 1660-1682: Ternopil@49.55,25.59;Zbarazh@49.66,25.78;Starokostiantyniv@49.76,27.2;Khmilnyk@49.56,27.96;Sniatyn@48.45,25.57;Kolomyia@48.53,25.04;Terebovlia@49.3,25.69;Volochysk@49.53,26.17;Berezhany@49.45,24.94;Bila Tserkva@49.8,30.11;Fastiv@50.08,29.92;Zhytomyr@50.25,28.66;Berdychiv@49.9,28.58;Chudniv@50.05,28.12;Ovruch@51.32,28.81;Korosten@50.95,28.64
h 1660-1682: Cherkasy@49.44,32.06;Korsun@49.43,31.26;Uman@48.75,30.22;Haisyn@48.81,29.39;Lysianka@49.25,30.83;Kaniv@49.75,31.46;Vinnytsia@49.23,28.47;Bratslav@48.82,28.94;Tulchyn@48.67,28.85;Yampil@48.24,28.29;Boguslav@49.55,30.88;Zvenyhorodka@49.08,30.97;Kalnyk@49.2,29.5;Stavyshche@49.39,30.2
h 1660-1675, r 1676-1677, h 1678-1682: Chyhyryn@49.08,32.66""")
# leste da Lituânia e Latgália: ocupação russa até Andrusovo
linha('rut','BY,LT,LV,RU',"""r 1660-1666, p 1667-1682: Vitebsk@55.19,30.2;Polotsk@55.49,28.79;Daugavpils@55.87,26.52;Rezekne@56.51,27.33;Ludza@56.55,27.72;Haradok@55.46,29.98;Verkhnyadzvinsk@55.78,27.94;Krāslava@55.9,27.17;Surazh@55.41,30.73;Velizh@55.6,31.2
r 1660, p 1661-1682: Vilnius@54.69,25.28;Mogilev@53.9,30.34;Shklow@54.21,30.29;Bykhaw@53.52,30.25
p 1660-1682: Trakai@54.64,24.93;Oshmyany@54.42,25.94;Švenčionys@55.13,26.16;Minsk@53.9,27.57;Barysaw@54.23,28.5;Lepel@54.88,28.69;Braslaw@55.64,27.05;Hlybokaye@55.14,27.69;Zarasai@55.73,26.25;Utena@55.5,25.6;Ukmergė@55.25,24.75;Kaunas@54.9,23.9;Lida@53.89,25.3;Navahrudak@53.6,25.83;Slutsk@53.02,27.55;Babruysk@53.14,29.22;Gomel@52.44,30.98;Rahachow@53.08,30.05;Orsha@54.51,30.43;Talachyn@54.41,29.69;Krychaw@53.71,31.71;Mstsislaw@54.02,31.72;Rēzekne Oeste@56.5,26.8;Līvāni@56.35,26.18;Balvi@57.13,27.27""")
# Livônia sueca: Dorpat, Kokenhusen e Marienburg russas até a paz de Cardis (julho de 1661)
linha('liv','EE,LV',"""r 1660, s 1661-1682: Tartu@58.38,26.72;Koknese@56.64,25.42;Alūksne@57.42,27.05;Põlva@58.06,27.07;Vasknarva@58.99,27.73
s 1660-1682: Riga@56.95,24.11;Tallinn@59.44,24.75;Narva@59.38,28.19;Pärnu@58.39,24.5;Viljandi@58.36,25.59;Valmiera@57.54,25.43;Cēsis@57.31,25.27;Valga@57.78,26.05;Rakvere@59.35,26.36;Paide@58.89,25.56;Sigulda@57.15,24.85;Madona@56.85,26.22;Gulbene@57.18,26.75;Võru@57.83,27.0;Jõgeva@58.75,26.39;Ogre@56.82,24.6;Kohtla@59.4,27.27""")
# Países Baixos do Sul e fronteira norte da França
linha('belg','FR',"""p 1660-1666, o 1667, f 1668-1682: Lille@50.63,3.06;Douai@50.37,3.08;Orchies@50.47,3.24;Bergues@50.97,2.43;Armentières@50.69,2.88;Tourcoing@50.72,3.16
p 1660-1675, o 1676-1677, f 1678-1682: Condé-sur-l'Escaut@50.45,3.59;Bouchain@50.28,3.31;Aire@50.64,2.4
p 1660-1676, o 1677, f 1678-1682: Valenciennes@50.36,3.52;Cambrai@50.18,3.24;Saint-Omer@50.75,2.25;Le Cateau@50.1,3.54;Cassel@50.8,2.49
p 1660-1677, f 1678-1682: Maubeuge@50.28,3.97;Bavay@50.3,3.79;Bailleul@50.74,2.73;Hazebrouck@50.72,2.54
f 1660-1682: Dunkerque@51.03,2.37;Arras@50.29,2.78;Béthune@50.53,2.64;Lens@50.43,2.83;Hesdin@50.37,2.04;Bapaume@50.1,2.85;Lillers@50.56,2.48;Gravelines@50.99,2.13;Calais@50.95,1.86;Le Quesnoy@50.25,3.64;Landrecies@50.12,3.69;Avesnes@50.12,3.93;Guise@49.9,3.63;Saint-Quentin@49.85,3.29;Péronne@49.93,2.94;Montreuil@50.46,1.76;Rocroi@49.92,4.52""")
# Guerra da Holanda
linha('holl','NL',"""x 1660-1671, f 1672, x 1673-1682: Utrecht@52.09,5.12;Amersfoort@52.16,5.39;Woerden@52.09,4.88;Harderwijk@52.35,5.62;Zaltbommel@51.81,5.25;Tiel@51.89,5.43;Culemborg@51.96,5.23;Wageningen@51.97,5.66;Steenwijk@52.79,6.12;Meppel@52.7,6.19;Hoogeveen Sul@52.68,6.48
x 1660-1671, f 1672, x 1673-1682: Naarden@52.3,5.16
x 1660-1671, f 1672-1673, x 1674-1682: Arnhem@51.98,5.91;Nijmegen@51.84,5.86;Zutphen@52.14,6.2;Doesburg@52.01,6.14;Deventer@52.25,6.16;Zwolle@52.52,6.09;Kampen@52.56,5.91;Almelo@52.36,6.66;Enschede@52.22,6.89;Hardenberg@52.57,6.62;Apeldoorn@52.21,5.97;Winterswijk@51.97,6.72;Grave@51.76,5.74;Doetinchem@51.96,6.29
x 1660-1672, f 1673-1677, x 1678-1682: Maastricht@50.85,5.69
x 1660-1682: Amsterdam@52.37,4.9;Haarlem@52.38,4.64;Gouda@52.01,4.71;Gorinchem@51.83,4.97;Muiden@52.33,5.07;Den Haag@52.08,4.3;Rotterdam@51.92,4.48;Leiden@52.16,4.49;Breda@51.59,4.78;Den Bosch@51.69,5.3;Tilburg@51.56,5.09;Eindhoven@51.44,5.48;Helmond@51.48,5.66;Heusden@51.73,5.14;Groningen@53.22,6.57;Leeuwarden@53.2,5.8;Heerenveen@52.96,5.92;Assen@52.99,6.56;Coevorden@52.66,6.74;Emmen@52.79,6.9;Lelystad@52.5,5.47;Sneek@53.03,5.66;Alphen@52.13,4.66;Schoonhoven@51.95,4.85;Valkenburg Leste@50.86,5.95;Sittard@51.0,5.87""")
# Guerra da Escânia
linha('pom','DE,PL',"""s 1660-1674, b 1675-1678, s 1679-1682: Wolin@53.84,14.61;Świnoujście@53.91,14.25;Wolgast@54.05,13.77
s 1660-1675, b 1676-1678, s 1679-1682: Anklam@53.86,13.69;Demmin@53.91,13.04;Ueckermünde@53.74,14.04;Pasewalk@53.5,13.99;Gartz@53.21,14.39;Altentreptow@53.7,13.25;Löcknitz@53.45,14.21
s 1660-1676, b 1677-1678, s 1679-1682: Szczecin@53.43,14.55;Dąbie@53.39,14.67;Goleniów@53.56,14.83;Police@53.55,14.57
s 1660-1676, b 1677-1682: Gryfino@53.25,14.49;Kamień Pomorski@53.97,14.77
s 1660-1677, b 1678, s 1679-1682: Stralsund@54.31,13.09;Greifswald@54.1,13.39;Grimmen@54.11,13.04;Barth@54.37,12.72;Tribsees@54.1,12.76
s 1660-1676, d 1677-1678, s 1679-1682: Bergen@54.42,13.43;Sassnitz@54.52,13.64;Garz@54.32,13.35;Wittow@54.63,13.35""")
linha('scan','SE',"""s 1660-1675, d 1676-1678, s 1679-1682: Landskrona@55.87,12.83
s 1660-1675, d 1676-1677, s 1678-1682: Kristianstad@56.03,14.16
s 1660-1682: Malmö@55.6,13.0;Lund@55.7,13.19;Ystad@55.43,13.82;Simrishamn@55.56,14.35;Hässleholm@56.16,13.77;Ängelholm@56.24,12.86;Helsingborg@56.05,12.69;Halmstad@56.67,12.86;Karlshamn@56.17,14.86;Höör@55.94,13.54;Svalöv@55.91,13.1;Markaryd@56.46,13.6""")
# Marrocos: queda dos saadianos, Dila, Marrakech dos Chabana, Iligh, Ghailan, Salé e os alauitas
linha('mar','MA',"""d 1660-1665, a 1666-1682: Fès@34.03,-5.0;Meknès@33.9,-5.55;Sefrou@33.83,-4.83
d 1660-1667, a 1668-1682: Khenifra@32.93,-5.66;Beni Mellal@32.34,-6.35;Azrou@33.44,-5.22;Kasba Tadla@32.6,-6.26;Midelt@32.68,-4.74
d 1660-1663, a 1664-1682: Taza@34.21,-4.01;Guercif@34.23,-3.35;Oujda@34.69,-1.91;Nador Sul@34.95,-3.0
a 1660-1682: Rissani@31.28,-4.27;Errachidia@31.93,-4.43;Erfoud@31.43,-4.23;Figuig@32.11,-1.23;Bouarfa@32.53,-1.96;Zagora@30.33,-5.84
m 1660-1667, a 1668-1682: Marrakech@31.63,-7.99;Safi@32.3,-9.24;Essaouira@31.51,-9.77;Settat@33.0,-7.62;Khouribga@32.88,-6.91;El Kelaa@32.05,-7.41;Casablanca@33.57,-7.59;Azilal@31.96,-6.57
z 1660-1669, a 1670-1682: Agadir@30.42,-9.6;Tiznit@29.7,-9.73;Taroudant@30.47,-8.88;Tafraout@29.72,-8.97;Guelmim@28.99,-10.06;Tata@29.75,-7.97;Sidi Ifni@29.38,-10.17
g 1660-1665, a 1666-1682: Tétouan@35.57,-5.37;Ksar el-Kebir@35.0,-5.9;Chefchaouen@35.17,-5.27;Ouezzane@34.8,-5.58;Al Hoceima Sul@35.1,-3.95
s 1660-1667, a 1668-1682: Salé@34.05,-6.8;Rabat@34.02,-6.84""")
# Nova Holanda e lenapes
linha('nholl','US',"""n 1660-1663, e 1664-1672, n 1673, e 1674-1682: New York@40.71,-74.0;Flushing@40.76,-73.83;Yonkers@40.93,-73.9;Albany@42.65,-73.75;Kingston@41.93,-74.0;Schenectady@42.81,-73.94;Hudson@42.25,-73.79;Jersey City@40.72,-74.05;New Castle@39.66,-75.56;Lewes@38.77,-75.14;Wilmington@39.74,-75.55
l 1660-1665, e 1666-1682: Newark@40.74,-74.17;Elizabeth@40.66,-74.21;Middletown@40.39,-74.1
l 1660-1676, e 1677-1682: Burlington@40.07,-74.85;Salem@39.57,-75.47;Trenton@40.22,-74.76
l 1660-1681, e 1682: Philadelphia@39.95,-75.17;Chester@39.85,-75.36
l 1660-1682: Allentown@40.6,-75.47;Easton@40.69,-75.21;Reading@40.34,-75.93;Port Jervis@41.38,-74.69;Atlantic City@39.36,-74.42;Stroudsburg@40.99,-75.2;Newton NJ@41.06,-74.75;Millville@39.4,-75.04;Toms River@39.95,-74.2;Lebanon PA@40.34,-76.4
u 1660-1674, h 1675-1682: Lancaster@40.04,-76.31;Harrisburg@40.27,-76.88;York@39.96,-76.73;Lewistown@40.6,-77.57
h 1660-1682: Sunbury@40.86,-76.79;Williamsport@41.24,-77.0;Binghamton@42.1,-75.92;Utica@43.1,-75.23;Cooperstown@42.7,-74.92;Scranton@41.41,-75.66
e 1660-1682: Hartford@41.76,-72.67;New Haven@41.31,-72.92;Stamford@41.05,-73.54;Danbury@41.4,-73.45;Pittsfield@42.45,-73.25;Springfield@42.1,-72.59;Southampton@40.88,-72.39;Riverhead@40.92,-72.66;Baltimore@39.29,-76.61;Annapolis@38.98,-76.49;Elkton@39.61,-75.83;Easton MD@38.77,-76.08;Salisbury@38.37,-75.6;Bennington@42.88,-73.2""")
o=open('pontos44.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 1660-1682 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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
