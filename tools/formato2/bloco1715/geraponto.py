"""Monta pontos41.txt: parte de quem mandava em cada cidade em 1733 (base1733.txt, tirado de ../bloco1733/pontos40.txt), troca a facção
nas que mudaram de mão em 1715-1732 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections
Y0,Y1=1715,1732
FORA={'cauc','egito'}   # refeitas abaixo ou sem divisão neste período
base=[]
for l in open('base1733.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 1733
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
muda('ao',"""1715-1729 akw: Akropong;Nsawam;Koforidua
1715-1723 all: Allada;Porto-Novo;Cotonou
1724-1729 x: Porto-Novo;Cotonou
1715-1726 uid: Ouidah
1715-1724 x: Labé;Mamou;Pita;Dalaba;Télimélé;Tougué;Timbo;Koubia;Gaoual;Lélouma;Kindia
1715-1722 x: Techiman;Kintampo;Berekum;Sunyani;Atebubu""")
muda('ae','1728 mpo: Mombasa;Vanga;Takaungu;Malindi')
muda('cabo','1715-1724 x: Swellendam;Clanwilliam;Vanrhynsdorp')
# ---- Levante
muda('levante','1715-1729 o: Tiberíades')
# ---- América do Norte: litoral da Geórgia dos creeks até a fundação de Savannah (1733); nação Natchez até a derrota de janeiro de 1731
muda('nacoes','1715-1732 cr: Savannah;Brunswick;Statesboro')
muda('nacoes','1715-1730 nt: Natchez')
linha('nacoes','US','nt 1715-1730, eu 1731-1732: Port Gibson@31.96,-90.98;Fayette MS@31.71,-91.06;Woodville MS@31.1,-91.3')
linha('nacoes','US','eu 1715-1732: Charleston@32.78,-79.93;Beaufort SC@32.43,-80.67;Walterboro@32.9,-80.67;Georgetown SC@33.38,-79.29;Orangeburg@33.49,-80.86;Moncks Corner@33.2,-80.01')   # Carolina do Sul até o rio Savannah
# ---- Cáucaso
linha('cauc','GE,AM,AZ,RU',"""p 1715-1723, t 1724-1732: Yerevan@40.18,44.51;Gyumri@40.79,43.85;Vanadzor@40.81,44.49;Nakhchivan@39.21,45.41;Ordubad@38.91,46.02;Sevan@40.55,44.95
p 1715-1721, s 1722-1729, t 1730-1732: Goris@39.51,46.34;Meghri@38.9,46.24;Kapan@39.2,46.41
p 1715-1724, t 1725-1732: Shusha@39.76,46.75;Barda@40.37,47.13;Ganja@40.68,46.36;Mingachevir@40.77,47.05;Shaki@41.2,47.17;Fizuli@39.6,47.15;Yevlakh@40.62,47.15
p 1715-1720, d 1721-1722, t 1723-1732: Shamakhi@40.63,48.64;Kurdamir@40.34,48.15;Gabala@40.98,47.85;Agsu@40.57,48.4
p 1715-1721, r 1722-1732: Derbent@42.06,48.29;Magaramkent@41.61,48.34
p 1715-1722, r 1723-1732: Baku@40.41,49.87;Quba@41.36,48.51;Khachmaz@41.46,48.81;Siazan@41.08,49.11
p 1715-1725, r 1726-1732: Salyan@39.6,48.98;Lankaran@38.75,48.85;Astara@38.46,48.87;Neftchala@39.36,49.24;Bilasuvar@39.46,48.55;Shirvan@39.93,48.92""")
# ---- Pérsia: h = Império Hotak (Isfahan), o = ocupação otomana, r = ocupação russa de Guilão, mm = Malek Mahmud em Mashhad, p = safávidas (Tahmasp II desde 1722)
linha('persia','IR',"""p 1720-1721, h 1722-1728, p 1729-1732: Isfahan@32.65,51.67;Shahreza@32.03,51.87;Najafabad@32.63,51.37
p 1720-1722, h 1723-1728, p 1729-1732: Qom@34.64,50.88;Kashan@33.98,51.44;Golpayegan@33.45,50.29
p 1720-1723, h 1724-1728, p 1729-1732: Arak@34.09,49.69;Naein@32.86,53.09;Abadeh@31.16,52.65
p 1720-1723, h 1724-1729, p 1730-1732: Shiraz@29.6,52.54;Marvdasht@29.87,52.8;Kazerun@29.62,51.65;Firuzabad@28.84,52.57;Fasa@28.94,53.65;Jahrom@28.5,53.56;Lar@27.68,54.34;Darab@28.75,54.54;Neyriz@29.2,54.33
p 1720-1724, h 1725-1728, p 1729-1732: Tehran@35.69,51.39;Saveh@35.02,50.36
p 1720-1721, h 1722, p 1723-1724, h 1725-1728, p 1729-1732: Qazvin@36.28,50.0
p 1720-1722, o 1723-1729, p 1730, o 1731, p 1732: Kermanshah@34.31,47.07;Kangavar@34.5,47.97;Sanandaj@35.31,47.0;Baneh@36.0,45.89
p 1720-1723, o 1724-1729, p 1730, o 1731, p 1732: Hamadan@34.8,48.51;Malayer@34.3,48.82
p 1720-1724, o 1725-1729, p 1730-1732: Borujerd@33.9,48.75;Khorramabad@33.49,48.36
p 1720-1723, o 1724-1729, p 1730, o 1731, p 1732: Khoy@38.55,44.95;Marand@38.43,45.77;Salmas@38.2,44.77;Maku@39.29,44.52
p 1720-1724, o 1725-1729, p 1730, o 1731, p 1732: Tabriz@38.08,46.29;Urmia@37.55,45.08;Maragheh@37.39,46.24;Miandoab@36.97,46.1;Naqadeh@36.96,45.39
p 1720-1725, o 1726-1729, p 1730-1732: Ahar@38.48,47.07;Sarab@37.94,47.54;Ardabil@38.25,48.29;Meshginshahr@38.4,47.68
p 1720-1725, o 1726-1728, p 1729-1732: Zanjan@36.68,48.5
p 1720-1721, r 1722-1731, p 1732: Rasht@37.28,49.58;Lahijan@37.2,50.0
p 1720-1721, mm 1722-1725, p 1726-1732: Mashhad@36.3,59.6;Nishapur@36.21,58.8;Sabzevar@36.21,57.68;Torbat-e Heydarieh@35.27,59.22;Kashmar@35.24,58.47
p 1720-1732: Yasuj@30.67,51.59;Semnan@35.58,53.39;Aligudarz@33.4,49.7;Chalus@36.65,51.42;Damghan@36.17,54.35;Shahrud@36.42,54.97;Gorgan@36.84,54.44;Sari@36.56,53.06;Amol@36.47,52.35;Babol@36.54,52.68;Behshahr@36.69,53.55;Bushehr@28.97,50.84;Behbahan@30.6,50.24;Yazd@31.9,54.37;Shushtar@32.05,48.86;Ahvaz@31.32,48.68;Dezful@32.38,48.4;Shahr-e Kord@32.33,50.86;Bandar Abbas@27.19,56.27;Bandar Lengeh@26.56,54.88;Kerman@30.28,57.08;Sirjan@29.45,55.68;Rafsanjan@30.41,55.99;Bam@29.11,58.36;Jiroft@28.68,57.74;Ravar@31.27,56.8;Birjand@32.87,59.22;Zahedan@29.5,60.86;Iranshahr@27.2,60.69;Chabahar@25.29,60.64;Zabol@31.03,61.5;Bojnurd@37.47,57.33;Quchan@37.11,58.51;Tabas@33.6,56.92;Ferdows@34.02,58.17;Qaen@33.73,59.18;Torbat-e Jam@35.24,60.62;Sarakhs@36.54,61.16;Khash@28.22,61.21;Jask@25.64,57.77;Saravan@27.37,62.33;Nehbandan@31.54,60.04;Khur@33.77,55.08;Minab Leste@27.1,57.9""")
# ---- Afeganistão: Kandahar dentro do império de Isfahan até a morte de Mahmud (abril de 1725); Herat dos sadozais desde 1716
muda('afeg',"""1722-1724 h: Kandahar;Qalat;Spin Boldak;Lashkar Gah;Tarinkot;Musa Qala;Panjwayi
1716-1728 1730-1731 sd: Herat;Farah;Chaghcharan;Qala-i-Naw;Shindand;Obeh;Kushk;Bala Murghab;Tulak;Delaram""")
# ---- Índia
muda('india',"""1715-1723 mg: Masulipatam;Rajahmundry;Vizianagaram;Berhampur;Eluru;Vijayawada;Visakhapatnam;Guntur;Narasaraopet;Jeypore;Rayagada;Phulbani
1715-1716 mg: Gaya;Patna;Sasaram;Muzaffarpur;Purnia;Bhagalpur;Murshidabad;Dhaka;Rajshahi;Rangpur;Sylhet;Khulna;Barisal;Mymensingh;Comilla;Pabna;Dinajpur;Krishnanagar;Jessore;Malda;Birbhum;Noakhali;Bogra;Faridpur;Darbhanga;Motihari;Chapra;Deoghar;Midnapore;Burdwan;Chittagong;Cox's Bazar;Bankura;Purulia;Diamond Harbour;Cuttack;Puri;Balasore;Baripada;Kendrapara;Keonjhar;Dhenkanal;Bhadrak;Angul;Nayagarh
1715-1721 mg: Gorakhpur;Azamgarh;Basti;Lucknow;Faizabad;Gonda;Bahraich;Sitapur;Hardoi;Rae Bareli;Sultanpur;Pratapgarh;Lakhimpur;Unnao;Balrampur;Nighasan
1715-1727 mg: Benares;Mirzapur;Robertsganj;Jaunpur;Ghazipur
1715-1721 mg: Mathura;Bharatpur;Deeg;Bayana
1715-1732 mg: Bharuch;Surat
1715-1718 mg: Nashik;Malegaon
1715-1728 vn: Trivandrum;Nagercoil;Padmanabhapuram;Attingal;Shencottah
1715-1729 rm: Ramanathapuram;Sivaganga
1715-1732 sa: Bolangir;Sundargarh
1715-1732 cn: Ambikapur
1715-1718 mg: Rajpipla
1715-1732 kd: Gurramkonda;Madanapalle""")   # Gaekwads em Songadh a partir de 1719; Gurramkonda do nababo de Cuddapah desde 1714 (artigo Gurramkonda Fort)
# o resto do que em 1733 era do Nizam e o subah de Sira ficam com o Império Mogol até a independência de fato do Decão (outubro de 1724)
for b_ in base:
    if b_[0]=='india' and b_[2] in('hy','sr') and not TR['india',b_[3].split('@')[0].split('#')[0]]: muda('india','1715-1723 mg: '+b_[3].split('@')[0].split('#')[0])
muda('vietna','1715-1731 cj: Vĩnh Long')
muda('vietna','1715-1732 cj: Cần Thơ')   # Trấn Giang só em 1739
muda('india','1715-1732 kh: Kalahandi')   # reino da dinastia Naga, fora dos dezoito Garhjat de Sambalpur (artigos Kalahandi State e Sambalpur State)
# ---- Java: leste rebelado (regentes de Surabaia e descendentes de Surapati, depois os príncipes Blitar e Purbaya) até 1723
muda('java','1717-1718 rb: Surabaya\n1717-1722 rb: Malang;Pasuruan;Probolinggo;Lumajang\n1719-1722 rb: Kediri;Tulungagung;Ponorogo;Madiun')
# ---- Paraguai: Antequera (1722 a março de 1725) e os comuneros (1730-1735)
muda('paraguai','1715-1721 1725-1729 x: Asunción;Villarrica;Curuguaty;Paraguarí;Carapeguá;Caacupé;Ybycuí;Quyquyhó;Coronel Oviedo;Piribebuy;Itá;Villeta')
# ---- Sicília: conquista espanhola (1718) e austríaca (1719-1720); v = guarnições saboianas
linha('sicilia','IT',"""v 1718, a 1719: Siracusa@37.08,15.28;Milazzo@38.22,15.24;Trapani@38.02,12.51
e 1718, a 1719: Messina@38.19,15.55;Taormina@37.85,15.29;Catania@37.5,15.09;Augusta@37.23,15.22;Patti@38.14,14.97
e 1718-1719: Palermo@38.12,13.36;Agrigento@37.31,13.58;Caltanissetta@37.49,14.06;Enna@37.57,14.28;Ragusa@36.93,14.73;Noto@36.89,15.07;Gela@37.07,14.25;Sciacca@37.51,13.08;Marsala Leste@37.8,12.6;Alcamo@37.98,12.96;Cefalù@38.04,14.02;Corleone@37.81,13.3;Castelvetrano@37.68,12.79;Mistretta@37.93,14.36;Adrano@37.66,14.83;Randazzo@37.88,14.95;Lentini@37.28,15.0;Modica@36.86,14.76;Palazzolo@37.06,14.9;Barcellona Sul@38.05,15.15;Calatafimi@37.92,12.86""")
# ---- Escócia: levante jacobita (31/12/1715)
linha('escocia','GB',"""j 1715: Perth@56.4,-3.43;Dundee@56.46,-2.97;Aberdeen@57.15,-2.09;Montrose@56.71,-2.47;Crieff@56.37,-3.84;Blair Atholl@56.77,-3.85;Pitlochry@56.7,-3.73;Peterhead@57.51,-1.78;Banff@57.67,-2.52;Huntly@57.45,-2.79;Braemar@57.01,-3.4;Forfar@56.64,-2.89;St Andrews@56.34,-2.8;Fochabers@57.61,-3.1
g 1715: Inverness@57.48,-4.22;Fort William@56.82,-5.11;Edinburgh@55.95,-3.19;Stirling@56.12,-3.94;Dumbarton@55.94,-4.57;Inveraray@56.23,-5.07;Dornoch@57.88,-4.03;Wick@58.44,-3.09;Glasgow@55.86,-4.25;Dunfermline@56.07,-3.45;Burntisland@56.06,-3.23;Forres@57.61,-3.62;Oban@56.41,-5.47;Killin@56.47,-4.32;Fort Augustus@57.14,-4.68""")
# ---- saída
o=open('pontos41.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 1715-1732 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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
