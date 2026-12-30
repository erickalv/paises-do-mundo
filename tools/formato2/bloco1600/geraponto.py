"""Monta pontos48.txt: parte de quem mandava em cada cidade em 1618 (base1618.txt, tirado de ../bloco1618/pontos47.txt), troca a facção
nas que mudaram de mão em 1600-1617 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections,pickle,cidade
from shapely.geometry import Point
Y0,Y1=1600,1617
FORA={'liv','brh','prus'}   # refeitas abaixo ou sem divisão neste período
base=[]
for l in open('base1618.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 1618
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
    """'anos fac, anos fac' para todas as cidades da região que em 1618 eram da facção"""
    for r,cc,f,x in base:
        n=x.split('@')[0].split('#')[0]
        if r==reg and f==fac and (reg,n) not in TR:
            for p in txt.split(', '): an,g=p.split(); a,_,b=an.partition('-'); TR[reg,n].append((int(a),int(b or a),g))
# ---- o que era diferente de 1618
# Rússia e Polônia-Lituânia: Smolensk cai em junho de 1611; a Severia e Chernihiv só passam à República na trégua de Deulino (dezembro de 1618)
muda('les',"""1600-1610 c: Smolensk;Yelnya;Krasny;Demidov;Safonovo
1600-1610 1613-1617 c: Bely
1600-1616 c: Dorogobuzh
1617 p: Vyazma
1600-1617 c: Roslavl;Chernihiv;Hlukhiv;Nizhyn;Baturyn;Novhorod-Siverskyi;Mglin;Pochep;Nevel;Sebezh;Serpeisk
1600-1615 c: Starodub
1600-1608 c: Trubchevsk""")
# Livônia: a guerra de 1600-1611
linha('liv','EE,LV',"""s 1600-1617: Tallinn@59.44,24.75;Narva@59.38,28.19;Rakvere@59.35,26.36;Lihula@58.69,23.83;Haapsalu@58.94,23.54;Rapla@59.0,24.79;Jõhvi@59.36,27.42;Põltsamaa Norte@58.95,26.1
s 1600-1601, p 1602-1607, s 1608-1617: Paide@58.89,25.56
s 1600-1608, p 1609-1616, s 1617: Pärnu@58.39,24.5
s 1600-1601, p 1602-1617: Viljandi@58.36,25.6;Mustla@58.23,25.86;Põltsamaa@58.65,25.97;Mustvee@58.85,26.94
p 1600, s 1601-1602, p 1603-1617: Tartu@58.38,26.72
p 1600, s 1601, p 1602-1617: Räpina@58.1,27.46;Otepää@58.06,26.5
p 1600-1617: Riga@56.95,24.11;Jūrmala@56.97,23.77;Saulkrasti@57.26,24.41;Valmiera@57.54,25.42;Limbaži@57.51,24.71;Cēsis@57.31,25.27;Sigulda@57.15,24.85;Ainaži@57.86,24.36;Võru@57.84,27.02;Valga@57.78,26.05;Koknese@56.65,25.44;Madona@56.85,26.22;Gulbene@57.18,26.75;Alūksne@57.42,27.05;Balvi@57.13,27.27;Ogre@56.82,24.6;Ērgļi@56.9,25.64;Smiltene@57.42,25.9""")
# Rússia no Tempo das Dificuldades (só as cidades que obedeciam a outro governo em 31/12)
linha('smuta','RU,UA,BY',"""d 1604, b 1606, t 1607-1609, c 1610-1617: Putyvl@51.34,33.87;Rylsk@51.57,34.68;Sevsk@52.15,34.49;Kromy@52.69,35.77
d 1604, b 1606, c 1607, t 1608-1609, c 1610-1617: Kursk@51.73,36.19;Belgorod@50.6,36.59;Oskol@51.3,37.84;Valuyki@50.21,38.1
c 1604, b 1606, c 1607, t 1608-1609, c 1610-1617: Livny@52.43,37.6;Yelets@52.62,38.5
d 1604, b 1606, t 1607-1609, c 1610-1617: Chernihiv@51.49,31.29;Moravsk@51.13,30.86
c 1604, b 1606, t 1607-1609, c 1610-1617: Novhorod-Siverskyi@52.0,33.26;Starodub@52.58,32.76;Pochep@52.93,33.45;Oryol@52.97,36.06;Bolkhov@53.44,36.0
c 1604, b 1606, c 1607, t 1608-1609, c 1610-1617: Tula@54.2,37.62;Aleksin@54.51,37.05;Yepifan@53.82,38.55;Odoyev@53.94,36.69
c 1604, b 1606, t 1607-1609, c 1610-1617: Kaluga@54.51,36.26;Kozelsk@54.03,35.78;Likhvin@54.1,36.27
c 1604-1607, t 1608-1609, c 1610-1617: Bryansk@53.24,34.36;Karachev@53.12,34.98;Meshchovsk@54.32,35.28;Mosalsk@54.49,34.98;Dorogobuzh Leste@54.95,33.5;Vyazma@55.21,34.29;Rzhev@56.26,34.33;Zubtsov@56.17,34.59;Volokolamsk@56.03,35.95;Ruza@55.7,36.19;Zvenigorod@55.73,36.85;Tushino@55.84,37.43;Dmitrov@56.34,37.52;Borovsk@55.21,36.49;Serpukhov@54.92,37.41;Pskov@57.82,28.33;Ostrov@57.34,28.35;Opochka@56.71,28.67;Izborsk@57.71,27.86;Gdov@58.74,27.82;Suzdal@56.42,40.45;Shuya@56.85,41.39
c 1604-1607, t 1608-1609, m 1610-1611, c 1612-1617: Mozhaysk@55.51,36.02
c 1604-1607, t 1608, c 1609-1617: Yaroslavl@57.63,39.87;Kostroma@57.77,40.93;Rostov@57.19,39.41;Uglich@57.53,38.33;Kashin@57.36,37.61;Tver@56.86,35.9;Pereslavl-Zalessky@56.74,38.86;Vladimir@56.13,40.41;Murom@55.57,42.05;Aleksandrov@56.4,38.71;Yuryev-Polsky@56.5,39.68;Arzamas@55.39,43.84;Kasimov@54.94,41.39;Staraya Russa@57.99,31.36;Porkhov@57.77,29.56;Toropets@56.5,31.64;Velikiye Luki@56.34,30.53;Kholm@57.15,31.18;Torzhok@57.04,34.96
c 1604-1609, m 1610-1611, c 1612-1617: Moskva@55.75,37.62
c 1604-1610, n 1611-1616, c 1617: Novgorod@58.52,31.27;Staraya Russa Norte@58.15,31.3;Porkhov Norte@57.95,29.7;Ladoga@60.0,32.3;Tesovo@59.0,30.9;Kresttsy@58.25,32.51;Luga@58.74,29.85;Shimsk@58.21,30.72
c 1604-1610, n 1611-1612, c 1613-1617: Tikhvin@59.64,33.54
c 1604-1613, n 1614-1616, c 1617: Gdov Norte@58.9,27.85
c 1604-1612, z 1613, c 1614-1617: Astrakhan@46.35,48.04;Krasny Yar@46.53,48.35;Terki@43.9,47.3
c 1604-1617: Vologda@59.22,39.88;Galich@58.38,42.35;Nizhny Novgorod@56.33,44.0;Balakhna@56.49,43.6;Kazan@55.79,49.12;Sviyazhsk@55.77,48.66;Saratov@51.53,46.03;Tsaritsyn@48.71,44.51;Samara@53.2,50.15;Kolomna@55.08,38.78;Ryazan@54.63,39.74;Sergiev Posad@56.31,38.13;Khimki Leste@55.75,37.95;Podolsk@55.43,37.54;Shatsk@54.03,41.71;Mikhaylov@54.23,39.03;Dankov@53.25,39.15;Voronezh@51.67,39.21;Beloozero@60.03,37.79;Ustyuzhna@58.84,36.43;Cherepovets@59.13,37.9;Valday@57.98,33.25;Vyshny Volochyok@57.59,34.56;Bezhetsk@57.78,36.69;Ostashkov@57.15,33.1;Bely@55.84,32.94;Yelnya@54.58,33.18;Smolensk@54.78,32.05;Roslavl@53.95,32.86;Nevel@56.02,29.92;Sebezh@56.28,28.48;Olonets@60.98,32.97;Vytegra@61.0,36.45;Kargopol@61.5,38.95;Nizhyn@51.05,31.88;Penza@53.2,45.0;Tambov@52.72,41.45;Alatyr@54.84,46.58;Cheboksary@56.13,47.25;Uralsk Oeste@50.6,47.5;Chyorny Yar@48.06,46.11;Mglin@53.06,32.85;Trubchevsk@52.58,33.77;Gomel@52.44,30.99;Lebedyn@50.58,34.48;Kharkiv@49.99,36.23;Izium@49.21,37.25;Kyiv@50.45,30.52;Ovruch@51.32,28.8;Poltava@49.59,34.55;Hadiach@50.37,33.99;Lubny@50.02,33.0;Pereiaslav@50.07,31.45;Loyew@51.94,30.8;Krychaw@53.71,31.71;Mstsislaw@54.02,31.72;Orsha@54.51,30.41;Velizh@55.6,31.18;Usvyaty@55.75,30.75;Vitebsk@55.19,30.2;Polotsk@55.49,28.78;Rezekne@56.51,27.33""")
# Hungria: praças que mudaram de mão na guerra de 1593-1606; Lipova e Arad voltam aos otomanos em junho de 1616
muda('hung',"""1600-1604 a: Esztergom;Visegrád;Štúrovo
1601 a: Székesfehérvár
1603 a: Hatvan
1600-1605 a: Oradea;Marghita;Berettyóújfalu;Salonta;Beiuș
1600-1615 t: Lipova;Arad""")
linha('hung','HU',"""o 1600-1601 1604-1617, a 1602-1603: Pest@47.505,19.09""")
# Alta Hungria e Transilvânia: Estêvão Bocskai (outubro de 1604 a dezembro de 1606)
muda('tran','1600-1617 t: Lugoj')   # condado de Lugoj e Caransebeș: Transilvânia até 1658
muda('tran',"""1604-1605 b: Košice;Rožňava;Sárospatak;Satu Mare;Michalovce;Trebišov;Moldava;Szerencs;Carei;Kisvárda;Mátészalka;Nyíregyháza;Ónod;Miskolc
1605 b: Tokaj;Mukachevo;Svaliava;Berehove;Baia Mare;Banská Bystrica;Zvolen;Martin;Žilina;Trenčín;Nitra;Levice;Krupina;Prievidza;Brezno Oeste;Ružomberok;Levoča;Kežmarok;Poprad;Liptovský Mikuláš;Prešov;Uzhhorod;Humenné;Bardejov;Stropkov;Fiľakovo;Salgótarján
1600-1605 a: Oradea;Marghita;Berettyóújfalu;Salonta;Beiuș
1606-1617 t: Oradea;Marghita;Salonta;Beiuș
1600-1615 t: Lipova;Arad
1600-1617 t: Ineu
1603 a: Hatvan""")
linha('tran','SK,HU,AT',"""b 1605: Trnava@48.38,17.59;Senica@48.68,17.37;Hlohovec@48.43,17.8;Nové Zámky@47.99,18.16
a 1605: Komárno@47.76,18.13;Győr@47.68,17.63;Sopron@47.68,16.6;Mosonmagyaróvár@47.87,17.27;Tata@47.65,18.32;Šamorín Sul@47.93,17.35;Veszprém@47.09,17.91;Pápa@47.33,17.47
o 1605: Esztergom@47.79,18.74;Budapest@47.5,19.04;Székesfehérvár@47.19,18.41;Dunaújváros@46.96,18.94;Cegléd@47.17,19.8;Kecskemét@46.91,19.69;Siófok Leste@46.95,18.2;Kaposvár@46.36,17.8;Szekszárd@46.35,18.7
a 1605: Vác@47.78,19.13;Nógrád@47.9,19.05""")
# Cáucaso e oeste do Irã: a reconquista de Abas I (Tabriz em outubro de 1603, Erivã em junho de 1604, Ganja e Tíflis em 1606, Shamakhi, Baku e Derbent em 1607)
linha('cauc','AZ,AM,IR,RU',"""o 1600-1602, p 1603-1617: Tabriz@38.08,46.29;Marand@38.43,45.77;Khoy@38.55,44.95;Salmas@38.2,44.77;Urmia@37.55,45.07;Maragheh@37.39,46.24;Ahar@38.47,47.07;Maku@39.29,44.5;Mahabad@36.76,45.72;Nahavand@34.19,48.37;Nakhchivan@39.21,45.41;Julfa@38.96,45.63;Sarab@37.94,47.54
o 1600-1603, p 1604-1617: Yerevan@40.18,44.51;Ejmiatsin@40.17,44.29;Gavar@40.36,45.12
o 1600-1605, p 1606-1617: Ganja@40.68,46.36;Barda@40.37,47.13;Shusha@39.76,46.75;Shaki@41.2,47.19;Kapan@39.2,46.4;Goris@39.51,46.34;Shamkir@40.83,46.02;Ijevan@40.88,45.15
o 1600-1606, p 1607-1617: Shamakhi@40.63,48.64;Baku@40.38,49.87;Derbent@42.06,48.29;Quba@41.36,48.51;Salyan@39.6,48.98;Göyçay@40.65,47.74;Samur@41.85,48.4
p 1600-1617: Ardabil@38.25,48.29;Zanjan@36.68,48.5;Lankaran@38.75,48.85;Miyaneh@37.42,47.72;Hamadan@34.8,48.51;Sanandaj@35.31,47.0;Bijar@35.87,47.6;Takab@36.4,47.11;Kermanshah@34.31,47.07;Khorramabad@33.49,48.36;Rasht@37.28,49.58;Qazvin@36.27,50.0;Malayer@34.3,48.82;Borujerd@33.9,48.75;Kangavar@34.5,47.96;Astara@38.42,48.87;Meshgin@38.4,47.68;Arak@34.09,49.69;Bilasuvar@39.45,48.55""")
# Índia: Bengala dos Baro-Bhuyan (conquista mogol de 1608-1613), a cidade de Ahmadnagar com Malik Ambar de 1610 a 1616, Seringapatam tomada por Mysore em 1610
muda('india',"""1600-1609 bb: Dhaka;Pabna;Faridpur
1600-1611 bb: Mymensingh;Sylhet;Jessore;Khulna;Barisal
1600-1612 bb: Noakhali
1610-1615 an: Ahmadnagar
1600-1609 vj: Seringapatam""")
muda('assam','1600-1612 kh: Guwahati;Nalbari;Barpeta;Rangiya;Mangaldoi Oeste;Goalpara;Dhubri')
# Java: Lumajang e Malang em 1614, Lasem em 1616, Pasuruan em 1616-1617; Cirebon independente até 1616; o Priangan era de Sumedang Larang
muda('java',"""1600-1613 sb: Malang;Lumajang
1600-1615 sb: Rembang
1600-1616 sb: Pasuruan;Probolinggo
1600-1616 cb: Cirebon;Indramayu
1600-1617 su: Bandung;Garut;Sukabumi;Cianjur;Tasikmalaya;Pangandaran Norte;Karawang;Pelabuhan Ratu""")
muda('vietna','1600-1610 cp: Tuy Hòa')
# Birmânia repartida até 1613: Ava (Nyaungyan e Anaukpetlun), Prome (1608), Taungu (1610), Sirião de Filipe de Brito (março de 1613), Martaban e Tavoy sob o Sião
linha('birm','MM,TH',"""av 1600-1609, to 1610-1617: Ava@21.86,95.98;Mandalay@21.98,96.08;Shwebo@22.57,95.7;Monywa@22.11,95.14;Myingyan@21.46,95.39;Pakokku@21.33,95.08;Yamethin@20.43,96.14;Meiktila@20.88,95.86;Katha@24.18,96.33;Bhamo@24.25,97.23;Kalay@23.18,94.05;Myitkyina@25.38,97.4;Salin@20.58,94.66;Gangaw@22.17,94.13;Homalin@24.87,94.91
pr 1600-1607, av 1608-1609, to 1610-1617: Pyay@18.82,95.22;Thayetmyo@19.32,95.18;Magway@20.15,94.93;Hinthada@17.65,95.46
tg 1600-1609, to 1610-1617: Toungoo@18.94,96.43;Pyinmana@19.74,96.2;Nyaunglebin@17.95,96.72
tg 1600-1602, br 1603-1612, to 1613-1617: Bago@17.34,96.48;Pathein@16.78,94.73;Maubin@16.73,95.65
mk 1600-1602, br 1603-1612, to 1613-1617: Thanlyin@16.77,96.25;Yangon@16.8,96.15
si 1600-1612, to 1613-1617: Mottama@16.53,97.6;Mawlamyine@16.49,97.63;Ye@15.25,97.85;Thaton@16.92,97.37;Hpa-An@16.89,97.63
si 1600-1613, to 1614-1617: Dawei@14.08,98.19""")
# Marrocos: guerra civil saadiana desde agosto de 1603; Abu Mahalli em Sijilmassa (1611) e Marraquexe (maio de 1612 a novembro de 1613); al-Ayachi e Tazerwalt depois
muda('mar',"""1600-1614 fz: Meknès;Taza;Guercif;Nador Sul;Salé;Rabat;Tétouan;Ksar el-Kebir;Chefchaouen;Ouezzane;Al Hoceima Sul
1600-1611 m: Khenifra;Beni Mellal;Azrou;Kasba Tadla;Midelt
1600-1612 m: Agadir;Tiznit;Taroudant;Tafraout;Guelmim;Tata;Sidi Ifni
1600-1610 m: Rissani;Errachidia;Erfoud;Zagora
1611-1612 ab: Rissani;Errachidia;Erfoud;Zagora
1612 ab: Marrakech;El Kelaa""")
# Chile: Villarrica caiu em fevereiro de 1602 e Osorno em 1603
muda('wall','1600-1601 cl: Villarrica;Pucón')
muda('wall','1600-1602 cl: Osorno;Río Bueno;Purranque;Puerto Varas;Puerto Montt Norte')
# Virgínia: Jamestown em maio de 1607, Hampton e Newport News em 1610, Hopewell em 1613, Cape Charles em 1614
muda('nholl',"""1600-1606 i: Jamestown
1600-1609 i: Hampton;Newport News
1600-1612 i: Hopewell
1600-1613 i: Cape Charles""")
# Sibéria: Mangazeya em 1601, Ketsk em 1602, Tomsk em 1604, Turukhansk em 1607; Kuznetsk só em 1618
muda('sib','1600-1606 n: Turukhansk;Norilsk;Dudinka')
linha('sib','RU',"""r 1600-1617: Surgut@61.25,73.4;Narym@58.92,81.6;Kolpashevo@58.31,82.9;Tara@56.9,74.37;Strezhevoy@60.73,77.6;Tazovsky@67.47,78.7;Tyumen@57.15,65.53
n 1600, r 1601-1617: Mangazeya@66.69,82.25
n 1600-1601, r 1602-1617: Bely Yar@58.45,85.0
n 1600-1603, r 1604-1617: Tomsk@56.5,84.97
n 1600-1617: Kuznetsk@53.76,87.1;Achinsk@56.27,90.5;Novosibirsk@55.03,82.92;Mariinsk@56.21,87.75""")
# Angola: Benguela fundada em maio de 1617; o interior de Caconda só depois
muda('ac',"""1600-1616 x: Benguela;Lobito""")
o=open('pontos48.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 1600-1617 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
# Ennarea, na região do Gibe, resistiu aos oromos até cerca de 1710 (vale até 1709 pela emenda)
muda('ch','1600-1617 enn: Jimma')
linha('ch','ET','enn 1600-1617: Limmu Genet@8.08,36.95;Atnago@8.25,36.9')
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
