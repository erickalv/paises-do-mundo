"""Monta pontos45.txt: parte de quem mandava em cada cidade em 1660 (base1660.txt, tirado de ../bloco1660/pontos44.txt), troca a facção
nas que mudaram de mão em 1650-1659 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections,pickle,cidade
from shapely.geometry import Point
Y0,Y1=1650,1659
FORA={'hetman','hetd','rut','belg','mar','nholl','holl','pom','scan','liv'}   # sem divisão neste período ou refeitas abaixo
base=[]
for l in open('base1660.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 1660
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
# ---- o que era diferente de 1660
muda('cabo','1650-1651 x: Cape Town')
muda('ao',"""1650-1658 x: Saint-Louis""")
muda('assam','1650-1657 m: Guwahati;Nalbari;Barpeta;Rangiya;Mangaldoi Oeste')
muda('hung',"""1650-1659 t: Oradea;Marghita;Berettyóújfalu;Salonta;Beiuș
1650-1657 t: Ineu;Șiria;Sebiș;Lugoj""")
linha('hung','RO',"""t 1650-1657, o 1658-1659: Caransebeș@45.41,22.22
o 1650-1659: Timișoara@45.75,21.23;Deta@45.39,21.22;Reșița@45.3,21.89;Lipova@46.09,21.69;Arad@46.18,21.31;Sânnicolau Mare@46.07,20.63
t 1650-1659: Hațeg@45.61,22.95;Deva@45.88,22.91;Brad@46.13,22.79""")
# Ceilão: Negombo e Galle holandesas desde 1640-1644; Colombo tomada em maio de 1656, Mannar e Jaffna em 1658
muda('ceilao',"""1650-1655 p: Colombo;Kalutara;Gampaha;Horana
1650-1657 p: Mannar;Jaffna;Kilinochchi;Mullaitivu""")
# Vietname: os Nguyễn ocuparam o sul de Nghệ An (hoje Hà Tĩnh) de 1655 a 1660; Kauthara foi dos chams até 1653
muda('india',"""1650-1656 bj: Bidar
1650-1659 bj: Kolar
1650-1659 m: Pune;Baramati
1650-1655 bj: Wai;Alibag Sul
1650-1653 pk: Honavar;Mangalore;Kundapura
1650-1653 vj: Vellore""")
muda('vietna',"""1655-1659 n: Hà Tĩnh""")
muda('vietna','1650-1652 cp: Nha Trang')
linha('vietna','VN',"""cp 1650-1652, n 1653-1659: Ninh Hòa@12.49,109.13""")
# ---- Polônia-Lituânia: guerra com a Rússia desde 1654, o Dilúvio sueco de 1655-1660 e o Hetmanato
linha('les','PL,LT,LV,BY,UA,RU',"""h 1650-1659: Hlukhiv@51.68,33.91;Chernihiv@51.49,31.29;Nizhyn@51.05,31.89;Poltava@49.59,34.55;Baturyn@51.34,32.88;Lubny@50.02,33.0;Myrhorod@49.96,33.61;Pereiaslav@50.07,31.45;Starodub@52.59,32.77;Pochep@52.93,33.45;Mglin@53.06,32.85;Novhorod-Siverskyi@52.0,33.27;Kyiv@50.45,30.52;Cherkasy@49.44,32.06;Korsun@49.43,31.26;Uman@48.75,30.22;Lysianka@49.25,30.83;Kaniv@49.75,31.46;Bohuslav@49.55,30.88;Zvenyhorodka@49.08,30.97;Stavyshche@49.39,30.2;Chyhyryn@49.08,32.66;Bila Tserkva@49.8,30.11;Fastiv@50.08,29.92;Zhytomyr@50.25,28.66;Berdychiv@49.9,28.58;Ovruch@51.32,28.81;Korosten@50.95,28.64;Kremenchuk@49.07,33.42;Hadiach@50.37,33.99
h 1650, p 1651, h 1652-1659: Vinnytsia@49.23,28.47;Bratslav@48.82,28.94;Tulchyn@48.67,28.85;Yampil@48.24,28.29;Kalnyk@49.2,29.5;Haisyn@48.81,29.39
p 1650-1659: Kamianets-Podilskyi@48.68,26.58;Zhvanets@48.55,26.49;Khmelnytskyi@49.42,26.99;Medzhybizh@49.44,27.41;Bar@49.08,27.68;Sataniv@49.25,26.26;Chortkiv@49.02,25.8;Mohyliv@48.45,27.8;Letychiv@49.38,27.62;Khmilnyk@49.56,27.96;Chudniv@50.05,28.12;Starokostiantyniv@49.76,27.2;Ternopil@49.55,25.59;Zbarazh@49.66,25.78;Sniatyn@48.45,25.57;Kolomyia@48.53,25.04;Berezhany@49.45,24.94;Lviv@49.84,24.03;Ostroh@50.33,26.52;Rivne@50.62,26.25;Lutsk@50.75,25.33;Zviahel@50.59,27.62;Olevsk@51.22,27.65;Kovel@51.21,24.71;Sarny@51.34,26.6
c 1650-1659: Kharkiv@49.99,36.23;Sumy@50.91,34.8;Okhtyrka@50.31,34.9;Izium@49.21,37.27;Sevsk@52.15,34.49;Bryansk@53.24,34.36;Kursk@51.73,36.19;Rylsk@51.57,34.68;Putyvl@51.33,33.87;Bohodukhiv@50.16,35.53;Trubchevsk@52.58,33.77;Karachev@53.12,34.98;Zhizdra@53.75,34.74;Kirov@54.08,34.31;Vyazma@55.21,34.3;Spas-Demensk@54.41,34.02;Rzhev@56.26,34.33;Toropets@56.5,31.63;Velikiye Luki@56.34,30.54;Zapadnaya Dvina@56.26,32.07;Opochka@56.71,28.66;Pustoshka@56.33,29.36;Nelidovo@56.23,32.79;Sychyovka@55.83,34.28
p 1650-1653, c 1654-1659: Smolensk@54.78,32.05;Roslavl@53.95,32.86;Dorogobuzh@54.91,33.3;Yelnya@54.58,33.18;Bely@55.83,32.95;Krasny@54.57,31.43;Demidov@55.27,31.52;Safonovo@55.12,33.24
p 1650-1653, r 1654-1659: Nevel@56.02,29.93;Sebezh@56.28,28.48;Velizh@55.6,31.2;Usvyaty@55.75,30.75;Vitebsk@55.19,30.2;Polotsk@55.49,28.79;Mogilev@53.9,30.34;Shklow@54.21,30.29;Orsha@54.51,30.43;Haradok@55.46,29.98;Verkhnyadzvinsk@55.78,27.94;Surazh@55.41,30.73;Krychaw@53.71,31.71;Mstsislaw@54.02,31.72;Gomel@52.44,30.98;Rezekne@56.51,27.33;Ludza@56.55,27.72;Rahachow@53.08,30.05
p 1650-1654, r 1655-1659: Vilnius@54.69,25.28;Minsk@53.9,27.57;Barysaw@54.23,28.5;Lepel@54.88,28.69;Talachyn@54.41,29.69;Oshmyany@54.42,25.94;Trakai@54.64,24.93;Kaunas@54.9,23.9;Švenčionys@55.13,26.16;Lida@53.89,25.3;Navahrudak@53.6,25.83;Hlybokaye@55.14,27.69;Maladzyechna@54.31,26.84
p 1650-1654, r 1655, p 1656-1658, r 1659: Grodno@53.68,23.83
p 1650-1658, r 1659: Bykhaw@53.52,30.25
p 1650-1654, s 1655, r 1656-1659: Daugavpils@55.87,26.52;Krāslava@55.9,27.17
p 1650-1654, s 1655, p 1656-1659: Warszawa@52.23,21.01;Kalisz@51.76,18.09;Sieradz@51.6,18.73;Piotrków@51.41,19.7;Płock@52.55,19.71;Gniezno@52.53,17.6;Radom@51.4,21.15;Sandomierz@50.68,21.75;Kielce@50.87,20.63;Ciechanów@52.88,20.62;Ostrołęka@53.08,21.57;Łomża@53.18,22.06;Kėdainiai@55.29,23.98;Šiauliai@55.93,23.32;Raseiniai@55.38,23.12;Telšiai@55.98,22.25;Biržai@56.2,24.75;Panevėžys@55.73,24.36;Konin@52.22,18.25;Rawa@51.77,20.26;Łuków@51.93,22.38
p 1650-1654, s 1655, b 1656, p 1657-1659: Poznań@52.41,16.93;Kościan@52.09,16.65;Leszno@51.84,16.57;Międzyrzecz@52.44,15.58
p 1650-1654, s 1655-1656, p 1657-1659: Kraków@50.06,19.94;Łowicz@52.11,19.95;Łęczyca@52.06,19.2;Tykocin@53.21,22.77;Bochnia@49.97,20.43;Wieliczka@49.99,20.06
p 1650-1654, s 1655-1657, p 1658-1659: Toruń@53.01,18.6;Brodnica@53.26,19.4
p 1650-1654, s 1655-1658, p 1659: Grudziądz@53.48,18.75
p 1650-1654, s 1655-1659: Elbląg@54.16,19.4
p 1650-1655, s 1656-1659: Malbork@54.03,19.03;Sztum@53.92,19.03;Nowy Staw@54.13,19.01
p 1650-1655, b 1656, p 1657-1659: Lidzbark Warmiński@54.13,20.58;Braniewo@54.38,19.82;Orneta@54.11,20.13;Olsztyn@53.78,20.48;Biskupiec@53.86,20.96
p 1650-1659: Gdańsk@54.35,18.65;Puck@54.72,18.41;Kartuzy@54.33,18.2;Tczew@54.09,18.78;Chojnice@53.7,17.56;Starogard@53.97,18.53;Tuchola@53.59,17.86;Bydgoszcz@53.12,18.0;Wałcz@53.28,16.47;Włocławek@52.65,19.07;Częstochowa@50.81,19.12;Lublin@51.25,22.57;Zamość@50.72,23.25;Chełm@51.14,23.47;Rzeszów@50.04,22.0;Przemyśl@49.78,22.77;Nowy Sącz@49.62,20.69;Krosno@49.69,21.77;Tarnów@50.01,20.99;Oświęcim@50.04,19.24;Biała Podlaska@52.03,23.12;Białystok@53.13,23.16;Bielsk Podlaski@52.77,23.19;Suwałki@54.1,22.93;Augustów@53.84,22.98;Siedlce@52.17,22.29;Wieluń@51.22,18.57;Brest@52.1,23.69;Pinsk@52.12,26.1;Kobryn@52.21,24.36;Slutsk@53.02,27.55;Babruysk@53.14,29.22;Lyakhavichy@53.04,26.27;Slonim@53.09,25.32;Mazyr@52.05,29.27;Alytus@54.4,24.05;Marijampolė@54.56,23.35;Balvi@57.13,27.27;Līvāni@56.35,26.18;Volkovysk@53.16,24.45""")
# Livônia sueca: guerra russo-sueca de 1656-1658; trégua de Valiesar até 1661
linha('liv','EE,LV',"""s 1650-1655, r 1656-1659: Tartu@58.38,26.72;Koknese@56.64,25.42;Alūksne@57.42,27.05;Põlva@58.06,27.07;Vasknarva@58.99,27.73
s 1650-1659: Riga@56.95,24.11;Tallinn@59.44,24.75;Narva@59.38,28.19;Pärnu@58.39,24.5;Viljandi@58.36,25.59;Valmiera@57.54,25.43;Cēsis@57.31,25.27;Valga@57.78,26.05;Rakvere@59.35,26.36;Paide@58.89,25.56;Sigulda@57.15,24.85;Madona@56.85,26.22;Gulbene@57.18,26.75;Võru@57.83,27.0;Jõgeva@58.75,26.39;Ogre@56.82,24.6;Kohtla@59.4,27.27""")
# Pomerânia Oriental: guarnições suecas até o tratado de Stettin (maio de 1653)
linha('pomo','PL',"""s 1650-1652, b 1653-1659: Kołobrzeg@54.18,15.58;Koszalin@54.19,16.18;Słupsk@54.46,17.03;Białogard@54.0,15.99;Szczecinek@53.71,16.7;Stargard@53.34,15.05;Gryfice@53.92,15.2;Trzebiatów@54.06,15.27;Świdwin Oeste@53.8,15.6;Sławno@54.36,16.68;Bytów Oeste@54.2,17.2;Łobez@53.64,15.62;Pyrzyce@53.15,14.89;Nowogard@53.67,15.12
b 1650-1659: Gorzów@52.73,15.24;Myślibórz@52.92,14.87;Choszczno@53.17,15.42;Drawsko@53.53,15.81;Strzelce@52.88,15.53;Chojna@52.96,14.43;Dębno@52.74,14.7;Świebodzin@52.25,15.53;Krosno Odrzańskie@52.05,15.1
""".rstrip())
# Dinamarca: Jutlândia ocupada em 31/12/1657, as ilhas em 1658 e 1659 (menos Copenhague; a Fiônia foi libertada em novembro de 1659)
linha('dinam','DK',"""d 1650-1656, s 1657, d 1658-1659: Aalborg@57.05,9.92;Aarhus@56.16,10.2;Viborg@56.45,9.4;Ribe@55.33,8.76;Kolding@55.49,9.47;Randers@56.46,10.04;Horsens@55.86,9.85;Ringkøbing@56.09,8.24;Thisted@56.96,8.69;Hjørring@57.46,9.98;Esbjerg@55.47,8.45;Skagen@57.72,10.58;Vejle@55.71,9.54;Holstebro@56.36,8.62;Herning@56.14,8.97;Grenaa@56.42,10.88
d 1650-1656, s 1657-1658, d 1659: Fredericia@55.57,9.75
d 1650-1657, s 1658, d 1659: Odense@55.4,10.39;Nyborg@55.31,10.79;Svendborg@55.06,10.61;Assens@55.27,9.9;Middelfart@55.5,9.75;Bogense@55.57,10.09
d 1650-1657, s 1658-1659: Rudkøbing@54.94,10.71;Roskilde@55.64,12.08;Helsingør@56.03,12.61;Køge@55.46,12.18;Slagelse@55.4,11.35;Næstved@55.23,11.76;Vordingborg@55.01,11.91;Kalundborg@55.68,11.09;Holbæk@55.72,11.71;Hillerød@55.93,12.3;Stege@54.99,12.29
d 1650-1658, s 1659: Nakskov@54.83,11.14;Maribo@54.78,11.5;Nykøbing Falster@54.77,11.87
d 1650-1659: Copenhague@55.68,12.57;Amager@55.6,12.61;Samsø@55.85,10.6""")
# Escócia: Cromwell domina o sul desde a batalha de Dunbar (setembro de 1650); as Terras Altas só se submetem em 1652
linha('esc','GB',"""i 1650-1652: Edimburgo@55.95,-3.19;Dunbar@56.0,-2.52;Berwick@55.77,-2.0;Haddington@55.96,-2.78;Glasgow@55.86,-4.25;Hamilton@55.78,-4.04;Kelso@55.6,-2.43;Hawick@55.42,-2.79;Dumfries@55.07,-3.61;Ayr@55.46,-4.63;Lanark@55.67,-3.78;Linlithgow@55.98,-3.6;Kirkcudbright@54.84,-4.05
e 1650, i 1651-1652: Stirling@56.12,-3.94;Perth@56.4,-3.43;Dundee@56.46,-2.97;St Andrews@56.34,-2.8;Aberdeen@57.15,-2.09;Montrose@56.71,-2.47;Dunfermline@56.07,-3.44;Stranraer@54.9,-5.03;Elgin@57.65,-3.32;Peterhead@57.5,-1.78
e 1650-1651, i 1652: Inverness@57.48,-4.22;Fort William@56.82,-5.11;Oban@56.42,-5.47;Ullapool@57.9,-5.16;Wick@58.44,-3.09;Durness@58.57,-4.75;Portree@57.41,-6.19;Stornoway@58.21,-6.38;Kirkwall@58.98,-2.96;Lerwick@60.15,-1.14;Pitlochry@56.7,-3.73;Kingussie@57.08,-4.05;Campbeltown@55.42,-5.6;Stonehaven@56.96,-2.21""")
# Irlanda: conquista de Cromwell, praça a praça (Limerick em outubro de 1651, Galway em maio de 1652)
linha('irl','IE,GB',"""i 1650-1652: Dublin@53.35,-6.26;Drogheda@53.72,-6.35;Dundalk@54.0,-6.4;Wexford@52.34,-6.46;New Ross@52.4,-6.94;Kilkenny@52.65,-7.25;Clonmel@52.36,-7.7;Waterford@52.26,-7.11;Cork@51.9,-8.47;Youghal@51.95,-7.85;Kinsale@51.71,-8.53;Bandon@51.75,-8.74;Carlow@52.84,-6.93;Wicklow@52.98,-6.05;Naas@53.22,-6.66;Belfast@54.6,-5.93;Carrickfergus@54.72,-5.81;Coleraine@55.13,-6.67;Derry@55.0,-7.31;Armagh@54.35,-6.65;Omagh@54.6,-7.3;Newry@54.18,-6.34;Letterkenny@54.95,-7.73;Trim@53.55,-6.79;Fermoy@52.14,-8.28;Mallow@52.14,-8.65;Birr@53.1,-7.91;Portlaoise@53.03,-7.3
k 1650, i 1651-1652: Limerick@52.66,-8.62;Athlone@53.42,-7.94;Ennis@52.84,-8.98;Kilrush@52.64,-9.48;Nenagh Oeste@52.86,-8.3;Portumna@53.09,-8.22;Loughrea@53.2,-8.57;Longford@53.73,-7.79
k 1650-1651, i 1652: Galway@53.27,-9.05;Tuam@53.51,-8.85;Clifden@53.49,-10.02;Castlebar@53.85,-9.3;Westport@53.8,-9.52;Belmullet@54.22,-9.99;Ballina@54.12,-9.16;Sligo@54.27,-8.48;Ballyshannon@54.5,-8.19;Carrick-on-Shannon@53.95,-8.09;Cavan@53.99,-7.36;Roscommon@53.63,-8.19;Killarney@52.06,-9.51;Tralee@52.27,-9.7;Kenmare@51.88,-9.58;Dingle@52.14,-10.27""")
# Catalunha francesa até a queda de Barcelona (outubro de 1652)
linha('cat','ES',"""f 1650-1651, e 1652-1659: Barcelona@41.39,2.17;Girona@41.98,2.82;Figueres@42.27,2.96;Palamós@41.85,3.13;Hostalric@41.75,2.64;Vic@41.93,2.25;Olot@42.18,2.49;Ripoll@42.2,2.19;Berga@42.1,1.85;Puigcerdà@42.43,1.93;La Seu d'Urgell@42.36,1.46;Solsona@42.0,1.52;Granollers@41.61,2.29;Manresa@41.73,1.83
f 1650-1659: Roses@42.26,3.18
e 1650-1659: Tarragona@41.12,1.25;Lleida@41.62,0.62;Tortosa@40.81,0.52;Fraga@41.52,0.35;Balaguer@41.79,0.81;Tremp Oeste@42.1,0.75;Benabarre@42.11,0.48;Flix@41.23,0.55;Falset@41.15,0.82;Valls@41.29,1.25;Cervera@41.67,1.27;Tàrrega@41.65,1.14;Castelló d'Empúries@42.26,3.07;Vilafranca@41.35,1.7;Igualada@41.58,1.62""")
# Fronteira norte da França
linha('belg','FR',"""p 1650-1659: Lille@50.63,3.06;Douai@50.37,3.08;Orchies@50.47,3.24;Armentières@50.69,2.88;Tourcoing@50.72,3.16;Bouchain@50.28,3.31;Aire@50.64,2.4;Valenciennes@50.36,3.52;Cambrai@50.18,3.24;Saint-Omer@50.75,2.25;Le Cateau@50.1,3.54;Cassel@50.8,2.49;Maubeuge@50.28,3.97;Bavay@50.3,3.79;Bailleul@50.74,2.73;Hazebrouck@50.72,2.54;Avesnes@50.12,3.93
p 1650-1654, o 1655, p 1656-1659: Condé-sur-l'Escaut@50.45,3.59
p 1650-1654, o 1655-1659: Landrecies@50.12,3.69
p 1650-1653, o 1654-1659: Le Quesnoy@50.25,3.64
o 1650-1651, p 1652-1657, o 1658-1659: Gravelines@50.99,2.13
o 1650, p 1651-1657, o 1658-1659: Bergues@50.97,2.43
o 1650-1651, p 1652-1656, o 1657-1659: Mardyck@51.02,2.25
o 1650, p 1651-1656, o 1657-1659: Bourbourg@50.95,2.2
o 1650-1651, p 1652-1657: Dunkerque@51.03,2.37
p 1650-1656, o 1657-1659: Saint-Venant@50.62,2.55
o 1650-1659: Arras@50.29,2.78;Béthune@50.53,2.64;Lens@50.43,2.83;Hesdin@50.37,2.04;Bapaume@50.1,2.85;Lillers@50.56,2.48;Saint-Pol@50.38,2.33;Frévent@50.28,2.29;Auxi@50.23,2.11
f 1650-1659: Calais@50.95,1.86;Guise@49.9,3.63;Saint-Quentin@49.85,3.29;Péronne@49.93,2.94;Montreuil@50.46,1.76;Doullens@50.16,2.34;Abbeville@50.11,1.83;Crécy@50.25,1.88;Albert@50.0,2.65;Vervins@49.83,3.9;Hirson@49.92,4.08;La Capelle@49.975,3.92;Bohain@49.98,3.45;Ardres@50.86,1.98;Guînes@50.87,1.87;Desvres@50.67,1.83;Amiens@49.89,2.3;Ham@49.75,3.07;Laon Norte@49.65,3.65""")
# Marrocos: saadianos em Marraquexe até 1659, Dila no norte e no centro, Iligh no Suz, alauitas no Tafilete
linha('mar','MA',"""d 1650-1659: Fès@34.03,-5.0;Meknès@33.9,-5.55;Sefrou@33.83,-4.83;Khenifra@32.93,-5.66;Beni Mellal@32.34,-6.35;Azrou@33.44,-5.22;Kasba Tadla@32.6,-6.26;Midelt@32.68,-4.74;Taza@34.21,-4.01;Guercif@34.23,-3.35;Nador Sul@34.95,-3.0;Salé@34.05,-6.8;Rabat@34.02,-6.84
a 1650-1659: Rissani@31.28,-4.27;Errachidia@31.93,-4.43;Erfoud@31.43,-4.23;Figuig@32.11,-1.23;Bouarfa@32.53,-1.96;Zagora@30.33,-5.84;Oujda@34.69,-1.91
m 1650-1658, c 1659: Marrakech@31.63,-7.99;Safi@32.3,-9.24;Essaouira@31.51,-9.77;Settat@33.0,-7.62;Khouribga@32.88,-6.91;El Kelaa@32.05,-7.41;Casablanca@33.57,-7.59;Azilal@31.96,-6.57
z 1650-1659: Agadir@30.42,-9.6;Tiznit@29.7,-9.73;Taroudant@30.47,-8.88;Tafraout@29.72,-8.97;Guelmim@28.99,-10.06;Tata@29.75,-7.97;Sidi Ifni@29.38,-10.17
d 1650-1652, g 1653-1659: Tétouan@35.57,-5.37;Ksar el-Kebir@35.0,-5.9;Chefchaouen@35.17,-5.27;Ouezzane@34.8,-5.58;Al Hoceima Sul@35.1,-3.95""")
# Novos Países Baixos, Nova Suécia (1638-1655), lenapes
linha('nholl','US',"""n 1650-1659: New York@40.71,-74.0;Flushing@40.76,-73.83;Yonkers@40.93,-73.9;Albany@42.65,-73.75;Hudson@42.25,-73.79;Jersey City@40.72,-74.05;Lewes@38.77,-75.14
l 1650-1651, n 1652-1659: Kingston@41.93,-74.0
v 1650, n 1651-1653, v 1654, n 1655-1659: New Castle@39.66,-75.56
v 1650-1654, n 1655-1659: Wilmington@39.74,-75.55;Chester@39.85,-75.36
l 1650-1659: Newark@40.74,-74.17;Elizabeth@40.66,-74.21;Middletown@40.39,-74.1;Burlington@40.07,-74.85;Salem@39.57,-75.47;Trenton@40.22,-74.76;Philadelphia@39.95,-75.17;Allentown@40.6,-75.47;Easton@40.69,-75.21;Reading@40.34,-75.93;Port Jervis@41.38,-74.69;Atlantic City@39.36,-74.42;Stroudsburg@40.99,-75.2;Newton NJ@41.06,-74.75;Millville@39.4,-75.04;Toms River@39.95,-74.2;Lebanon PA@40.34,-76.4
u 1650-1659: Lancaster@40.04,-76.31;Harrisburg@40.27,-76.88;York@39.96,-76.73;Lewistown@40.6,-77.57
h 1650-1659: Schenectady@42.81,-73.94;Sunbury@40.86,-76.79;Williamsport@41.24,-77.0;Binghamton@42.1,-75.92;Utica@43.1,-75.23;Cooperstown@42.7,-74.92;Scranton@41.41,-75.66
e 1650-1659: Hartford@41.76,-72.67;New Haven@41.31,-72.92;Stamford@41.05,-73.54;Danbury@41.4,-73.45;Pittsfield@42.45,-73.25;Springfield@42.1,-72.59;Southampton@40.88,-72.39;Riverhead@40.92,-72.66;Baltimore@39.29,-76.61;Annapolis@38.98,-76.49;Elkton@39.61,-75.83;Easton MD@38.77,-76.08;Salisbury@38.37,-75.6;Bennington@42.88,-73.2""")
# Eries ao sul do lago Erie, dispersos pela Haudenosaunee entre 1654 e 1657
muda('haud','1650-1656 er: Erie;Jamestown NY;Warren PA;Oil City;Meadville')
muda('nacoes','1650-1656 er: Akron Oeste;Elyria')
o=open('pontos45.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 1650-1659 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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
