"""Monta pontos38.txt: parte de quem mandava em cada cidade em 1789 (pontos38_base.txt, tirado de ../bloco1789/pontos37.txt), troca a facção
nas que mudaram de mão em 1763-1788 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections
Y0,Y1=1763,1788
FORA={'india','servia','vidin','egito','persia','janina','vietna','hasa'}   # regiões refeitas aqui
TIRA=set()
base=[]; IND={}   # IND: as cidades da Índia de 1789, agrupadas por facção
for l in open('pontos38_base.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r=='india':
        for x in t.split(';'): IND[x.split('@')[0].split('#')[0]]=(cc,f,x)
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';') if (r,x.split('@')[0]) not in TIRA]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 1789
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
muda('ao','1763-1778 bri: Saint-Louis')
muda('ao','1763-1775 den: Podor;Matam;Kanel;Ouro Sogui;Thilogne;Kaédi;Bogué')   # os almamis tomam o Futa Toro em 1776
muda('ao','1763-1786 x: Freetown;Waterloo')
muda('sud','1763-1774 fun: El Obeid;Bara;Abu Zabad\n1775-1781 mb: El Obeid;Bara;Abu Zabad\n1782-1784 fun: El Obeid;Bara;Abu Zabad')
muda('ae','1763-1784 kil: Kilwa Kivinje;Mohoro')
linha('egito','EG',"""hw 1763-1768, e 1769-1785, m 1786-1788: Girga@26.34,31.89;Sohag@26.56,31.69;Qena@26.16,32.72;Luxor@25.69,32.64;Esna@25.29,32.55;Edfu@24.98,32.87;Aswan@24.09,32.9;Kom Ombo@24.47,32.95;Nag Hammadi@26.05,32.24;Akhmim@26.56,31.75
e 1763-1788: Asyut@27.18,31.18;Minya@28.09,30.76;Mallawi@27.73,30.84;Manfalut@27.31,30.97;Cairo@30.04,31.24;Beni Suef@29.07,31.1;Kharga@25.45,30.55;Quseir@26.1,34.28;Mut@25.49,28.98;Marsa Alam@25.07,34.9;Abu Simbel@22.35,31.62;Ras Gharib@28.36,33.08;Farafra@27.06,27.97;Hurghada@27.26,33.81""")
linha('cabo','ZA',"""c 1763-1788: Cape Town@-33.93,18.42;Stellenbosch@-33.94,18.86;Paarl@-33.73,18.96;Swellendam@-34.02,20.44;Worcester@-33.65,19.44;Clanwilliam@-32.18,18.89;Vanrhynsdorp@-31.61,18.74;Mossel Bay@-34.18,22.13;George@-33.96,22.46;Oudtshoorn@-33.59,22.2;Calvinia@-31.47,19.78;Sutherland@-32.4,20.66;Laingsburg@-33.2,20.86;Prince Albert@-33.22,22.03
x 1763-1769, c 1770-1788: Beaufort West@-32.35,22.58;Willowmore@-33.29,23.49;Humansdorp@-34.03,24.77;Aberdeen@-32.48,24.06;Graaff-Reinet@-32.25,24.53;Jansenville@-32.94,24.67;Joubertina@-33.83,23.86
x 1763-1774, c 1775-1788: Somerset East@-32.72,25.58;Uitenhage@-33.77,25.4;Port Elizabeth@-33.96,25.6;Pearston@-32.58,25.14;Kirkwood@-33.4,25.44
x 1763-1779, c 1780-1788: Cradock@-32.16,25.62;Middelburg EC@-31.49,25.01;Tarkastad@-32.01,26.26;Bedford@-32.68,26.09;Colesberg@-30.72,25.1
x 1763-1785, c 1786-1788: Fraserburg@-31.92,21.51;Victoria West@-31.4,23.12;Richmond NC@-31.41,23.94
x 1763-1788: Springbok@-29.66,17.89;Carnarvon@-30.97,22.13;Prieska@-29.66,22.75;De Aar@-30.65,24.01;Kenhardt@-29.35,21.15""")
# ---- Bálcãs e Mediterrâneo
_jan=[l.rstrip('\n').split('|') for l in open('pontos38_base.txt') if l.startswith('janina|')]
for r,cc,f,t in _jan: novo.append((r,cc,f,1788,1788,t))   # Ali Paxá governa Janina desde 1788
linha('corsega','FR',"""ge 1763-1767, fr 1768: Bastia@42.7,9.45;Saint-Florent@42.68,9.3;Calvi@42.57,8.76;Algajola@42.61,8.86;Ajaccio@41.93,8.74;Bonifacio@41.39,9.16
pa 1763-1767, fr 1768: Rogliano@42.96,9.42;Nonza@42.79,9.34;Barbaggio@42.69,9.37
pa 1763-1768: Corte@42.31,9.15;L'Île-Rousse@42.63,8.94;Sartène@41.62,8.97;Porto-Vecchio@41.59,9.28;Cervione@42.33,9.49;Aléria@42.1,9.51;Vico@42.17,8.8;Porto@42.27,8.7;Propriano@41.68,8.9;Zonza@41.75,9.17;Murato@42.58,9.33;Ghisonaccia@42.02,9.4;Bastelica@42.0,9.05;Borgo@42.55,9.43;Belgodère@42.59,9.02;Ponte Leccia@42.46,9.2;Cauro@41.92,8.92;Figari@41.49,9.13;Galéria@42.41,8.65""")
linha('levante','IL,LB,SY,JO,PS',"""z 1763-1774: Acre@32.93,35.08;Haifa@32.82,34.99;Nazaré@32.7,35.3;Tiberíades@32.79,35.53;Safed@32.96,35.5;Shefa-Amr@32.81,35.17
o 1763-1770, z 1771-1774: Sídon@33.56,35.37
o 1763-1770, z 1771, o 1772, z 1773-1774: Jafa@32.05,34.75;Ramla@31.93,34.87
o 1763-1772, ru 1773, o 1774: Beirute@33.89,35.5
o 1763-1774: Nablus@32.22,35.26;Jerusalém@31.78,35.23;Damasco@33.51,36.29;Trípoli@34.43,35.84;Baalbek@34.0,36.21;Quneitra@33.12,35.82;Jenin@32.46,35.3;Deir al-Qamar@33.7,35.56;Tiro@33.27,35.2;Nabatieh@33.38,35.48;Irbid@32.56,35.85;Gaza@31.5,34.47;Hebron@31.53,35.1;Jbeil@34.12,35.65;Zahlé@33.85,35.9;Tulkarm@32.31,35.03;Cesareia Leste@32.5,35.0""")
# ---- Rússia e Ucrânia
linha('hetman','UA,RU',"""h 1763: Hlukhiv@51.68,33.91;Chernihiv@51.49,31.29;Nizhyn@51.05,31.89;Poltava@49.59,34.55;Baturyn@51.34,32.88;Pryluky@50.59,32.39;Lubny@50.02,33.0;Myrhorod@49.96,33.61;Hadiach@50.37,33.99;Pereiaslav@50.07,31.45;Starodub@52.59,32.77;Pochep@52.93,33.45;Mglin@53.06,32.85;Novhorod-Siverskyi@52.0,33.26;Horodnia@51.89,31.6;Kremenchuk@49.07,33.42;Zolotonosha@49.67,32.04;Romny@50.75,33.47;Konotop@51.24,33.2;Oster@50.95,30.88;Krolevets@51.55,33.38;Surazh@53.02,32.39;Novozybkov@52.54,31.94;Zinkiv@50.21,34.37;Pyriatyn@50.24,32.51
r 1763: Kyiv@50.45,30.52;Kharkiv@49.99,36.23;Sumy@50.91,34.8;Okhtyrka@50.31,34.9;Izium@49.21,37.27;Sevsk@52.15,34.49;Bryansk@53.24,34.36;Kursk@51.73,36.19;Rylsk@51.57,34.68;Putyvl@51.33,33.87;Krasnohrad@49.37,35.45;Bohodukhiv@50.16,35.53;Roslavl@53.95,32.86;Smolensk@54.78,32.05;Karachev@53.12,34.99;Trostianets@50.48,34.96;Krasnokutsk@50.06,35.15;Lebedyn@50.58,34.48""")
linha('pugachev','RU,KZ',"""p 1773: Berda@51.85,55.1;Tatishchevo@51.67,54.4;Iletsk@51.49,53.36;Sol-Iletsk@51.16,54.99;Sorochinsk@52.43,53.15;Buzuluk@52.79,52.25;Samara@53.2,50.15;Buguruslan@53.65,52.43;Sterlitamak@53.63,55.95;Chesnokovka@54.6,56.0;Kargala@51.95,54.9;Novosergievka@52.09,53.64;Bugulma@54.54,52.8;Belebey@54.1,54.11;Birsk@55.41,55.53;Beloretsk@53.97,58.4;Osa@57.29,55.47;Meleuz@52.96,55.93;Krasnoufimsk@56.61,57.77
r 1773: Orenburg@51.77,55.1;Ufa@54.74,55.97;Oralsk@51.22,51.37;Kazan@55.79,49.12;Orsk@51.23,58.47;Verkhneuralsk@53.88,59.21;Yekaterinburg@56.84,60.61;Kungur@57.43,56.94;Simbirsk@54.32,48.4;Syzran@53.16,48.47;Saratov@51.53,46.03;Menzelinsk@55.73,53.1;Chelyabinsk@55.16,61.4;Yelabuga@55.76,52.06;Chistopol@55.37,50.63;Perm@58.01,56.23;Magnitogorsk@53.41,58.98;Sarapul@56.47,53.8;Volsk@52.05,47.38;Zilair Leste@52.2,58.0;Glazov@58.14,52.66;Zlatoust Leste@55.2,60.2""")
# ---- Pérsia: depois da morte de Karim Khan (março de 1779)
linha('persia','IR',"""z 1779-1788: Shiraz@29.6,52.54;Bushehr@28.97,50.84;Kazerun@29.62,51.65;Firuzabad@28.84,52.57;Jahrom@28.5,53.56;Fasa@28.94,53.65;Lar@27.68,54.34;Abadeh Sul@30.85,52.9;Marvdasht@29.87,52.8;Darab@28.75,54.54;Neyriz@29.2,54.33;Behbahan@30.6,50.24
z 1779-1784, q 1785-1788: Isfahan@32.65,51.67;Qom@34.64,50.88;Kashan@33.98,51.44;Arak@34.09,49.69;Shahreza@32.03,51.87;Shahr-e Kord@32.33,50.86;Yasuj@30.67,51.59
z 1779-1785, q 1786-1788: Hamadan@34.8,48.51;Khorramabad@33.49,48.36;Kermanshah@34.31,47.07;Tehran@35.69,51.39;Qazvin@36.28,50.0;Zanjan@36.68,48.5
j 1779-1784, q 1785-1788: Sari@36.56,53.06;Gorgan@36.84,54.44;Amol@36.47,52.35;Babol@36.54,52.68;Shahrud@36.42,54.97;Semnan@35.58,53.39;Damghan@36.17,54.35;Behshahr@36.69,53.55
q 1779-1788: Rasht@37.28,49.58;Chalus@36.65,51.42;Yazd@31.9,54.37;Sanandaj@35.31,47.0;Shushtar@32.05,48.86;Ahvaz@31.32,48.68;Kerman@30.28,57.08;Sirjan@29.45,55.68;Rafsanjan@30.41,55.99;Bam@29.11,58.36;Birjand@32.87,59.22;Zahedan@29.5,60.86;Iranshahr@27.2,60.69;Tabas@33.6,56.92;Sabzevar@36.21,57.68;Bojnurd@37.47,57.33;Bandar Abbas@27.18,56.27;Minab@27.15,57.08;Jask@25.64,57.77;Miandoab Sul@36.3,46.27
a 1779-1788: Tabriz@38.08,46.29;Urmia@37.55,45.08;Khoy@38.55,44.95;Ardabil@38.25,48.29;Ahar@38.48,47.07;Marand@38.43,45.77;Maragheh@37.39,46.24;Maku@39.29,44.52;Salmas@38.2,44.77;Khalkhal@37.62,48.53;Sarab@37.94,47.54;Meshginshahr@38.4,47.68;Miandoab@36.97,46.11""")
# ---- Península Arábica
linha('hasa','SA',"""k 1763-1788: Hofuf@25.38,49.59;Dammam@26.43,50.1;Jubail@27.0,49.65;Qatif@26.56,50.0;Abqaiq@25.93,49.67;Nariyah@27.47,48.49;Khafji@28.44,48.49;Uqair@25.64,50.21;Qaryat al-Ulya@27.55,47.7;Udayliyah@25.1,49.3
d 1763-1788: Diriyah@24.73,46.57;Uyaynah@24.91,46.39;Huraymila@25.12,46.12;Dhurma@24.6,46.13;Shaqra@25.24,45.25;Thadiq@25.29,45.86
r 1763-1772, d 1773-1788: Riyadh@24.63,46.74
x 1763-1766, d 1767-1788: Majmaah@25.9,45.34;Zulfi@26.3,44.8;Rumah@25.56,47.16
x 1763-1774, d 1775-1788: Buraydah@26.33,43.97;Unaizah@26.09,43.99;Dawadmi@24.51,44.39;Quwayiyah@24.05,45.27
x 1763-1784, d 1785-1788: Kharj@24.15,47.31;Hawtat Bani Tamim@23.52,46.84;Haradh@24.24,49.05;Haradh Norte@24.8,48.4
x 1763-1786, d 1787-1788: Ha'il@27.52,41.69;Al-Aflaj@22.3,46.73;Wadi ad-Dawasir@20.5,45.2;Baqaa@27.9,42.4
x 1763-1788: Medina@24.47,39.61;Khaybar@25.69,39.29;Tayma@27.63,38.55;Sakaka@29.97,40.2;Najran@17.49,44.13;Bisha@20.0,42.6;Taif@21.27,40.42;Afif@23.91,42.92;Ranyah@21.25,42.85;Hafar al-Batin@28.43,45.97;Rafha@29.62,43.5;Arar@30.98,41.04;Sulayyil@20.46,45.58;Sharurah@17.47,47.11;Mahd adh Dhahab@23.5,40.86;Hanakiyah@24.86,40.5;Rub al-Khali Norte@22.9,50.6;Rub al-Khali@21.5,52.0;Yabrin Sul@22.6,49.0;Batn al-Ghul@23.0,52.0""")
# ---- Vietnã: tr = Lê e Trịnh, n = Nguyễn, t = Tây Sơn, q = Lê restaurado pelo exército Qing (dez. 1788), ht = Hà Tiên, si = Sião
linha('vietna','VN',"""tr 1763-1786, t 1787, q 1788: Hanói@21.03,105.85;Hải Phòng@20.86,106.68;Lạng Sơn@21.85,106.76;Cao Bằng@22.67,106.26;Lào Cai@22.49,103.97;Hà Giang@22.82,104.98;Móng Cái@21.52,107.97;Thái Nguyên@21.59,105.84;Bắc Ninh@21.19,106.08;Tuyên Quang@21.82,105.21;Sơn La@21.33,103.91;Điện Biên@21.39,103.02;Hòa Bình@20.82,105.34;Nam Định@20.42,106.17
tr 1763-1786, t 1787-1788: Ninh Bình@20.15,105.93;Thanh Hóa@19.81,105.78;Vinh@18.68,105.68;Hà Tĩnh@18.34,105.9;Ba Đồn@17.8,106.42;Con Cuông@19.05,104.88
n 1763-1773, tr 1774-1785, t 1786-1788: Đồng Hới@17.47,106.6;Quảng Trị@16.75,107.19
n 1763-1774, tr 1775-1785, t 1786-1788: Huế@16.46,107.59
n 1763-1774, tr 1775-1776, t 1777-1788: Đà Nẵng@16.07,108.22;Hội An@15.88,108.33
n 1763-1774, t 1775-1788: Tam Kỳ@15.57,108.47;Tuy Hòa@13.1,109.3
n 1763-1772, t 1773-1788: Quảng Ngãi@15.12,108.8;Quy Nhơn@13.78,109.22;Phù Mỹ@14.17,109.05;An Khê@13.95,108.65;Kon Tum Norte@14.6,108.0
n 1763-1776, t 1777-1788: Nha Trang@12.24,109.19;Đà Lạt@11.94,108.44;Buôn Ma Thuột@12.67,108.04;Phan Rang Norte@11.8,109.0
n 1763-1776, t 1777, n 1778-1782, t 1783-1787, n 1788: Saigon@10.78,106.7;Mỹ Tho@10.36,106.36;Vĩnh Long@10.25,105.97;Cần Thơ@10.04,105.78;Biên Hòa@10.95,106.82;Tây Ninh@11.31,106.1;Đồng Xoài@11.54,106.9;Long Xuyên@10.38,105.44;Sóc Trăng@9.6,105.97;Bà Rịa@10.5,107.17
ht 1763-1770, si 1771-1772, ht 1773-1776, t 1777, n 1778-1782, t 1783-1787, n 1788: Hà Tiên@10.38,104.49;Phú Quốc@10.22,103.97;Rạch Giá@10.01,105.08
ht 1763-1776, t 1777, n 1778-1782, t 1783-1787, n 1788: Cà Mau@9.18,105.15;Bạc Liêu@9.28,105.72""")
# ---- Índia
usadas=set()
def ind(txt):
    """linhas 'fac anos, fac anos: cidade;cidade': cidades de 1789 (sem coordenadas) ou novas (com @lat,lon)"""
    for l in txt.strip().splitlines():
        h,c=l.strip().split(': ',1); P=[]
        for x in c.split(';'):
            x=x.strip(); k=x.split('@')[0]; assert k not in usadas,k; usadas.add(k)
            if '@' not in x: x=IND[k][2]
            P.append(x)
        linha('india','IN,PK,NP,BD',h+': '+';'.join(P))
ind(r"""mg 1763-1784, m 1785-1786, mg 1787, m 1788: Delhi
nj 1763-1770, mg 1771-1784, m 1785-1786, mg 1787, m 1788: Meerut;Bulandshahr
mg 1763-1784, m 1785-1788: Karnal;Panipat
nj 1763-1776, mg 1777-1779, nj 1780-1788: Saharanpur;Muzaffarnagar
nj 1763-1773, a 1774-1788: Bijnor
jt 1763-1773, mg 1774-1784, m 1785-1788: Agra;Mathura;Aligarh;Gurgaon;Rewari;Palwal;Rohtak;Jhajjar
jt 1763-1784, rj 1785-1788: Bharatpur@27.22,77.49;Deeg@27.47,77.33;Bayana@26.91,77.29
rj 1763-1788: Alwar@27.55,76.63;Dausa@26.89,76.34;Karauli@26.5,77.02;Dholpur Oeste@26.65,77.5
mg 1763-1773, mw 1774-1780, mg 1781-1784, m 1785-1788: Hansi;Hisar;Sirsa;Fatehabad
a 1763-1764, mg 1765-1771, b 1772, a 1773-1788: Allahabad;Fatehpur;Kanpur
ro 1763-1769, m 1770-1772, a 1773-1788: Etawah
fb 1763-1773, a 1774-1788: Farrukhabad;Mainpuri;Etah
ro 1763-1773, a 1774-1788: Bareilly;Budaun;Moradabad;Pilibhit;Shahjahanpur;Rampur
ku 1763-1776, a 1777-1788: Kashipur
a 1763-1788: Gorakhpur;Azamgarh;Basti;Lucknow;Faizabad;Gonda;Bahraich;Sitapur;Hardoi;Rae Bareli;Sultanpur;Pratapgarh;Lakhimpur;Unnao;Balrampur;Nighasan
a 1763-1774, b 1775-1788: Benares;Mirzapur;Robertsganj;Jaunpur;Ghazipur@25.58,83.58
nb 1763-1764, b 1765-1788: Gaya;Patna;Sasaram;Muzaffarpur;Purnia;Bhagalpur;Murshidabad@24.18,88.27;Dhaka@23.71,90.41;Rajshahi@24.37,88.6;Rangpur@25.75,89.25;Sylhet@24.9,91.87;Khulna@22.82,89.55;Barisal@22.7,90.37;Mymensingh@24.75,90.4;Comilla@23.46,91.18;Pabna@24.0,89.24;Dinajpur@25.63,88.64;Krishnanagar@23.4,88.5;Jessore@23.17,89.21;Malda@25.0,88.14;Birbhum@23.9,87.53;Noakhali@22.82,91.1;Bogra@24.85,89.37;Faridpur@23.6,89.84;Darbhanga@26.15,85.9;Motihari@26.65,84.92;Chapra@25.78,84.75;Deoghar@24.49,86.7
b 1763-1788: Calcutta;Midnapore;Burdwan@23.23,87.86;Chittagong@22.34,91.83;Cox's Bazar@21.43,92.0;Bankura@23.23,87.07;Purulia@23.33,86.37;Diamond Harbour@22.2,88.2;Masulipatam;Madras;Chingleput;Cuddalore;Surat;Mumbai
cb 1763-1772, b 1773-1788: Cooch Behar@26.32,89.45;Dinhata@26.13,89.47;Tufanganj@26.32,89.67
cn 1763-1770, b 1771-1788: Ranchi;Hazaribagh;Daltonganj;Chaibasa
hy 1763-1765, b 1766-1788: Rajahmundry;Vizianagaram;Berhampur;Jeypore;Rayagada;Phulbani;Eluru;Vijayawada;Visakhapatnam
hy 1763-1787, b 1788: Guntur;Narasaraopet
m 1763-1788: Cuttack;Puri;Balasore;Baripada;Kendrapara;Keonjhar;Dhenkanal;Bhadrak;Angul;Nayagarh;Bolangir;Sundargarh;Rewa;Satna;Sidhi;Tikamgarh;Shahdol;Pune;Satara;Kolhapur;Solapur;Ahmadnagar;Nashik;Dhule;Jalgaon;Burhanpur;Belgaum;Bijapur;Ratnagiri;Alibag Sul;Baroda;Ahmadabad;Rajkot;Junagadh;Bhavnagar;Jamnagar;Porbandar;Dwarka;Palanpur;Mehsana;Surendranagar;Indore;Ujjain;Gwalior;Bhopal;Sagar;Nagpur;Chandrapur;Raipur;Bilaspur;Jhansi;Datia;Jalaun;Hoshangabad;Betul;Chhindwara;Balaghat;Seoni;Kanker;Ambikapur;Raigarh;Guna;Mandsaur;Dhar;Khandwa;Ratlam;Rajgarh;Vidisha;Shivpuri;Dahod;Rajpipla;Kalahandi;Wardha;Bhandara;Gadchiroli;Bhind;Morena;Damoh;Wai;Karad;Baramati;Pandharpur;Miraj;Savantwadi;Malegaon
bh 1763-1771, b 1772-1782, m 1783-1788: Bharuch
m 1763-1773, b 1774-1788: Thane
m 1763-1779, b 1780-1782, m 1783-1788: Vasai Norte
gm 1763-1780, m 1781-1788: Jabalpur;Mandla
bs 1763-1777, m 1778-1788: Jagdalpur
sa 1763-1788: Sambalpur;Bargarh;Rairakhol
bu 1763-1788: Banda;Hamirpur;Panna;Chhatarpur;Kalinjar;Mahoba;Ajaigarh
k 1763-1788: Bhuj;Mandvi;Anjar;Rapar;Lakhpat;Khavda
nj 1763-1769, g 1770-1788: Dehradun
g 1763-1788: Srinagar Garhwal;Joshimath;Uttarkashi;Pauri;Tehri;Karnaprayag;Barkot;Badrinath;Kotdwar Norte
h 1763-1788: Nahan;Paonta;Rajgarh HP;Shimla;Solan;Bilaspur HP;Jubbal;Rohru;Arki;Nalagarh;Rampur Bushahr;Kalpa;Pooh;Kangra;Chamba;Mandi;Kullu;Hamirpur HP;Nurpur;Una;Bharmour;Jammu;Udhampur;Rajouri;Punch;Kishtwar;Bhadarwah;Ramban;Reasi;Bhimber;Mirpur;Kotli
pj 1763, mw 1764-1788: Patiala;Ambala;Ludhiana;Ferozepur;Nabha;Jind;Kaithal;Thanesar;Faridkot;Bathinda;Malerkotla;Moga;Mansa;Rupnagar;Chandigarh;Sangrur;Jagadhri;Fazilka
pj 1763-1764, mi 1765-1788: Amritsar;Tarn Taran;Chiniot;Sialkot;Pathankot;Sheikhupura;Gujrat;Sahiwal;Pakpattan;Jalandhar;Hoshiarpur;Batala;Gurdaspur;Kapurthala;Phagwara;Lahore;Gujranwala
d 1763-1766, mi 1767-1788: Jhelum;Rawalpindi;Chakwal;Gujar Khan
pj 1763-1764, ka 1765-1788: Kasur
ct 1763-1788: Jhang;Toba Tek Singh;Faisalabad;Khushab;Sargodha
d 1763-1771, mi 1772-1779, mu 1780-1788: Multan;Khanewal
d 1763-1771, mu 1772-1788: Muzaffargarh;Shujabad
d 1763-1788: Attock;Hasan Abdal;Srinagar;Baramulla;Anantnag;Muzaffarabad;Sopore;Kupwara;Dera Ghazi Khan;Dera Ismail Khan;Bhakkar;Mianwali;Leiah;Peshawar;Kohat;Charsadda;Nowshera;Mardan;Hangu;Bannu;Haripur;Abbottabad;Mansehra
l 1763-1788: Leh;Kargil;Padum;Nubra;Hanle;Dras;Kaza;Keylong
ba 1763-1788: Skardu;Khaplu;Shigar;Rondu;Astore;Kharmang
ku 1763-1788: Almora;Pithoragarh;Bageshwar;Ranikhet;Champawat;Dharchula;Munsiari;Nainital
hy 1763-1788: Aurangabad;Jalna;Bid;Osmanabad;Latur;Nanded;Parbhani;Akola;Amravati;Ellichpur;Yavatmal;Buldhana;Adilabad;Nizamabad;Hyderabad;Gulbarga;Raichur;Bidar;Warangal;Khammam;Karimnagar;Bhadrachalam;Sironcha;Mahbubnagar;Nalgonda;Kurnool;Nandyal;Solapur Leste;Yadgir;Lingsugur
hy 1763-1785, my 1786, hy 1787-1788: Adoni
hy 1763-1774, my 1775-1788: Bellary;Koppal
kd 1763-1778, my 1779-1788: Cuddapah;Jammalamadugu;Proddatur
gy 1763-1775, my 1776-1788: Gooty;Anantapur;Penukonda
m 1763-1773, my 1774-1788: Gurramkonda;Madanapalle
my 1763-1766, m 1767-1773, my 1774-1788: Tumkur;Hiriyur;Sira@13.74,76.9
my 1763-1769, m 1770-1773, my 1774-1788: Kolar;Chikballapur
cd 1763-1778, my 1779-1788: Chitradurga;Davangere;Harihar
m 1763-1777, my 1778-1788: Dharwad;Hubli;Gadag
sv 1763-1785, my 1786-1788: Savanur;Haveri;Ranebennur
m 1763-1777, my 1778-1785, m 1786-1788: Badami;Bagalkot;Gajendragad
m 1763-1777, my 1778-1786, m 1787-1788: Kittur
my 1763-1788: Mysore;Seringapatam;Bangalore;Hosur;Savandurga;Hassan;Chikmagalur;Shimoga;Nagar;Mangalore;Udupi;Honavar;Karwar;Sirsi;Sadashivgad;Kundapura;Sagara;Tirthahalli;Kollegal;Gundlupet;Salem;Dharmapuri;Krishnagiri;Namakkal;Attur;Tirupattur;Satyamangalam;Erode;Bhavani
my 1763-1782, b 1783, my 1784-1788: Coimbatore;Pollachi;Dindigul;Palani;Karur;Dharapuram
zm 1763-1765, my 1766-1767, zm 1768-1773, my 1774-1782, b 1783, my 1784-1788: Palghat;Cannanore
zm 1763-1765, my 1766-1767, zm 1768-1773, my 1774-1781, b 1782-1783, my 1784-1788: Calicut
zm 1763-1765, my 1766-1767, zm 1768-1773, my 1774-1788: Ponnani;Malappuram;Kasaragod;Tellicherry Leste
zm 1763-1773, my 1774-1788: Wayanad
cg 1763-1779, my 1780-1787, cg 1788: Madikeri;Virajpet;Somwarpet
co 1763-1788: Cochin;Thrissur;Ernakulam;Chalakudy;Kunnamkulam;Chittur
tr 1763-1788: Trivandrum;Quilon;Alleppey;Kottayam;Nagercoil;Padmanabhapuram;Peermade;Pathanamthitta;Thodupuzha;Munnar;Aluva;Attingal;Shencottah
th 1763-1772, c 1773-1775, th 1776-1788: Thanjavur;Kumbakonam;Mayiladuthurai;Mannargudi;Pattukkottai;Thiruvarur;Orathanadu
yk 1763, c 1764-1788: Madurai;Virudhunagar;Theni
mv 1763-1771, c 1772-1780, mv 1781-1788: Ramanathapuram
mv 1763-1771, c 1772-1779, mv 1780-1788: Sivaganga
c 1763-1779, my 1780-1782, c 1783-1788: Arcot;Tiruvannamalai;Gingee;Chittoor;Villupuram
c 1763-1788: Vellore;Tiruchirappalli;Tirunelveli;Nellore;Ongole;Pudukkottai;Tenkasi;Perambalur;Kovilpatti;Tuticorin;Vriddhachalam;Tirupati;Kavali""")
assert not set(IND)-usadas,set(IND)-usadas
linha('nepal','NP',"""go 1763-1788: Gorkha@28.0,84.63;Nuwakot@27.92,85.16;Dhading@27.87,84.93;Makwanpur@27.42,85.15;Dhulikhel@27.62,85.54;Banepa@27.63,85.52;Rasuwa@28.12,85.3;Birgunj@27.01,84.87;Hetauda@27.43,85.03;Bhimphedi@27.55,85.13;Charikot@27.67,86.03;Jiri@27.63,86.23;Chautara@27.77,85.71
ma 1763-1767, go 1768-1788: Kathmandu@27.71,85.32;Patan@27.66,85.32
ma 1763-1768, go 1769-1788: Bhaktapur@27.67,85.43
ki 1763-1771, go 1772-1788: Diktel@27.21,86.79;Dingla@27.36,87.14;Bhojpur@27.17,87.05;Okhaldhunga@27.32,86.5;Salleri@27.5,86.59;Namche@27.8,86.71
ki 1763-1772, go 1773-1788: Chaudandi@26.93,86.7;Lahan@26.72,86.48;Rajbiraj@26.54,86.75;Udayapur@26.85,86.55
ki 1763-1773, go 1774-1788: Vijaypur@26.81,87.29;Dhankuta@26.98,87.34;Ilam@26.91,87.93;Biratnagar@26.46,87.28;Taplejung@27.35,87.67;Terhathum@27.13,87.54;Bhadrapur@26.55,88.09;Chainpur Leste@27.28,87.31
go 1763-1788: Janakpur@26.73,85.92;Sindhuli@27.25,85.97
cb 1763-1781, go 1782-1788: Besisahar@28.23,84.38;Bandipur@27.93,84.41;Damauli@27.97,84.27;Bharatpur NP@27.68,84.43
cb 1763-1784, go 1785-1788: Pokhara@28.21,83.99;Syangja@28.09,83.87
cb 1763-1785, go 1786-1788: Beni@28.35,83.57;Baglung@28.27,83.6;Gulmi@28.08,83.25;Argha@27.97,83.13;Pyuthan@28.1,82.85;Dang@28.05,82.49;Salyan@28.38,82.17;Jomsom@28.78,83.73;Libang@28.3,82.63;Lo Manthang@29.18,83.96
cb 1763-1788: Tansen@27.87,83.55;Butwal@27.7,83.45;Taulihawa@27.55,83.06
bs 1763-1788: Jumla@29.27,82.18;Dailekh@28.84,81.71;Surkhet@28.6,81.62;Simikot@29.97,81.83;Jajarkot@28.7,82.2;Dunai@28.95,82.91;Tikapur@28.52,81.12;Gulariya@28.23,81.35;Nepalgunj Norte@28.2,81.7;Musikot@28.63,82.49
dt 1763-1788: Dipayal@29.26,80.94;Dadeldhura@29.3,80.58;Baitadi@29.53,80.42;Darchula Leste@29.85,80.75;Chainpur@29.55,81.2;Mangalsen@29.15,81.28;Dhangadhi Norte@28.9,80.65""")
base=[b for b in base if b[0]!='doti']

# ---- Patagônia: Carmen de Patagones foi fundada em 1779
for _x in [b_[3].split('@')[0].split('#')[0] for b_ in base if b_[0]=='puel' and b_[2]!='p' and float(b_[3].split('@')[1].split(',')[0])<-40 and float(b_[3].split(',')[1])>-64]: muda('puel','1763-1778 p: '+_x)
# ---- América do Norte: nações indígenas
muda('nacoes',"""1763-1787 oh: Marietta Centro;Cincinnati Leste;Losantiville
1763-1785 oh: Steubenville
1763-1787 oh: Gallipolis;Pomeroy;Hamilton OH;Athens OH Sul
1763-1783 oh: Maysville
1763-1783 mi: New Albany IN
1763-1774 oh: Lexington
1763-1777 oh: Louisville
1763-1779 ck: Owensboro;Bowling Green;Hopkinsville;Clarksville;Nashville
1763-1785 ck: Knoxville
1763-1782 ck: Greeneville
1763-1784 ck: Maryville;Waynesville
1763-1783 ck: Asheville
1763-1776 ck: Greenville SC
1763-1782 ck: Gainesville GA
1763-1782 cr: Athens GA
1763-1773 oh: Charleston WV
1763-1767 oh: Morgantown
1763-1784 mi: Vincennes""")
linha('nacoes','US',"""ck 1763-1771, eu 1772-1788: Elizabethton@36.35,-82.21;Jonesborough@36.29,-82.47
ck 1763-1769, eu 1770-1788: Kingsport@36.55,-82.56
cr 1763-1772, eu 1773-1788: Washington GA@33.74,-82.74
eu 1763-1788: Louisville GA@33.0,-82.41;Pittsburgh Centro@40.43,-79.95;Wheeling Leste@40.05,-80.4;Abingdon@36.71,-81.97;Spartanburg@34.95,-81.93;Morganton NC@35.75,-81.69;Lewisburg WV@37.8,-80.45;Clarksburg WV Leste@39.3,-79.9;Vincennes Vila@38.68,-87.53
oh 1763-1773, eu 1774-1788: Point Pleasant@38.84,-82.14;Huntington WV@38.42,-82.4
oh 1763-1774, eu 1775-1788: Harrodsburg@37.76,-84.85;Danville KY@37.65,-84.77
ck 1763-1774, eu 1775-1788: Middlesboro@36.61,-83.72;London KY@37.13,-84.08
oh 1763-1788: Pikeville Oeste@37.5,-83.3""".replace('oh 1763-1788: Pikeville Oeste@37.5,-83.3','oh 1763-1774, eu 1775-1788: Pikeville Oeste@37.5,-83.3'))
linha('haud','US',"""hd 1763-1783, x 1784-1787: Erie@42.13,-80.09;Jamestown NY@42.1,-79.24;Warren PA@41.84,-79.14;Oil City@41.43,-79.71;Meadville@41.64,-80.15;Bradford@41.96,-78.64;DuBois@41.12,-78.76;Wellsboro@41.75,-77.3;Emporium@41.51,-78.24;Ridgway@41.42,-78.73
hd 1763-1787: Buffalo@42.89,-78.88;Olean@42.08,-78.43;Batavia@43.0,-78.19;Rochester@43.16,-77.61;Canandaigua@42.89,-77.28;Geneva@42.87,-76.98;Bath@42.34,-77.32;Elmira@42.09,-76.81;Ithaca@42.44,-76.5;Auburn@42.93,-76.57;Syracuse@43.05,-76.15;Cortland@42.6,-76.18;Oneida@43.09,-75.65;Norwich Oeste@42.55,-75.6;Oswego Sul@43.3,-76.4;Watertown@43.97,-75.91;Hornell@42.33,-77.66;Lowville@43.79,-75.49
hd 1763-1767, x 1768-1787: Binghamton@42.1,-75.91;Towanda@41.77,-76.44;Williamsport@41.24,-77.0;Oneonta@42.45,-75.06;Lock Haven@41.14,-77.45;Rome NY@43.21,-75.46;Clearfield@41.02,-78.44;Indiana PA Norte@40.75,-79.1
x 1763-1787: Utica Leste@43.06,-75.1;Albany@42.65,-73.76;Johnstown@43.01,-74.37;Cooperstown Leste@42.7,-74.7;Scranton@41.41,-75.66;Sunbury PA@40.86,-76.79;Bedford PA@40.02,-78.5;Pittsburgh@40.44,-80.0;Ligonier@40.24,-79.24;Carlisle@40.2,-77.19;Port Jervis@41.37,-74.69;Delhi NY@42.28,-74.92;Lake Placid Leste@44.2,-73.6;Plattsburgh@44.7,-73.45""")
# ---- Guerra da Independência dos EUA: b = tropas britânicas, a = Congresso (31/12)
linha('eua','US',"""b 1775, a 1776-1782: Boston@42.36,-71.06
a 1775, b 1776-1782: New York@40.71,-74.01;Staten Island@40.58,-74.15;Hempstead@40.71,-73.62;Huntington@40.87,-73.43;Jersey City@40.72,-74.04;Kingsbridge@40.88,-73.9;Riverhead@40.92,-72.66;Patchogue@40.77,-73.02;Southampton NY@40.88,-72.39
a 1775, b 1776, a 1777-1782: New Brunswick NJ@40.49,-74.45;Princeton@40.35,-74.66;Perth Amboy@40.51,-74.27
a 1775, b 1776-1778, a 1779-1782: Newport@41.49,-71.31;Portsmouth RI@41.6,-71.25;Jamestown RI@41.5,-71.37
a 1775-1776, b 1777, a 1778-1782: Philadelphia@39.95,-75.17;Germantown@40.04,-75.17;Gloucester City@39.89,-75.12;Chester@39.85,-75.36
a 1775-1777, b 1778-1781, a 1782: Savannah@32.08,-81.09;Tybee@32.0,-80.85
a 1775-1778, b 1779-1781, a 1782: Ebenezer GA@32.37,-81.18
a 1775-1779, b 1780, a 1781-1782: Augusta GA@33.47,-81.97;Ninety Six@34.18,-82.02;Camden SC@34.25,-80.61;Winnsboro@34.38,-81.09;Georgetown SC@33.38,-79.29;Waynesboro GA@33.09,-82.01;Orangeburg@33.49,-80.86;Statesboro@32.45,-81.78;Moncks Corner@33.2,-80.01;Sunbury GA@31.77,-81.28;Columbia SC@34.0,-81.03;Barnwell@33.24,-81.36;Kingstree@33.67,-79.83
a 1775-1779, b 1780-1781, a 1782: Charleston@32.78,-79.93;Mount Pleasant SC@32.8,-79.86
a 1775-1779, b 1780, a 1781-1782: Beaufort SC@32.43,-80.67
a 1775-1778, b 1779-1782: Castine@44.39,-68.8
a 1775-1782: Cambridge@42.37,-71.11;Dover DE@39.16,-75.52;Lewes@38.77,-75.14;Salem NJ@39.57,-75.47;Woodbury NJ@39.84,-75.15;Vineland@39.49,-75.03;Cape May@38.94,-74.91;Toms River@39.95,-74.2;Atlantic City@39.36,-74.42;Mount Holly@39.99,-74.79;Annapolis@38.98,-76.49;Baltimore@39.29,-76.61;Easton MD@38.77,-76.08;Salisbury MD@38.36,-75.6;Chestertown@39.21,-76.07;Cape Charles@37.27,-76.02;Accomac@37.72,-75.67;Elkton@39.61,-75.83;Leonardtown@38.29,-76.64;West Chester@39.96,-75.61;Norristown@40.12,-75.34;Allentown@40.6,-75.47;Stroudsburg@40.99,-75.19;Scranton@41.41,-75.66;Newton NJ@41.06,-74.75;Port Jervis@41.38,-74.69;Newburgh@41.5,-74.01;Bridgeport@41.19,-73.2;New London@41.36,-72.1;Salem@42.52,-70.9;Quincy@42.25,-71.0;Providence@41.82,-71.41;New Haven@41.31,-72.92;White Plains@41.03,-73.76;Stamford@41.05,-73.54;Morristown@40.8,-74.48;Newark NJ@40.74,-74.2;Trenton@40.22,-74.76;Freehold@40.26,-74.27;Valley Forge@40.1,-75.45;Wilmington DE@39.74,-75.55;Haddonfield@39.89,-74.98;Bristol PA@40.1,-74.87;Hillsborough@36.08,-79.1;Charlotte@35.23,-80.84;Fall River@41.7,-71.13;Westerly@41.38,-71.83;New Bedford@41.64,-70.93;Belfast ME@44.43,-69.05;Bangor@44.8,-68.77;Ellsworth@44.55,-68.35;Rockland ME@44.1,-69.11;Spartanburg@34.95,-81.93;Cheraw@34.7,-79.88;Florence SC@34.2,-79.76;Conway SC@33.84,-79.05;Darien GA@31.37,-81.43;Washington GA@33.74,-82.74;Milledgeville@33.08,-83.23;Rock Hill@34.92,-81.03;Greenville SC@34.85,-82.4;Anderson SC@34.5,-82.65;Brunswick GA@31.15,-81.49;Baxley@31.78,-82.35
a 1775-1777: Statesboro Oeste@32.4,-82.0""")
linha('canada75','CA',"""a 1775: Montreal@45.5,-73.57;Saint-Jean@45.31,-73.26;Sorel@46.04,-73.12;Trois-Rivières@46.35,-72.55;Chambly@45.45,-73.29;Lachine@45.44,-73.68;Berthier@46.09,-73.17;Sainte-Foy@46.78,-71.33;Lévis@46.74,-71.2;Beauce@46.35,-70.8
q 1775: Québec@46.815,-71.205;Saint-Hyacinthe Leste@45.6,-72.3;Coteau@45.25,-74.2;Ottawa@45.42,-75.7;Tadoussac@48.14,-69.71;Sherbrooke@45.4,-71.89;Rimouski@48.45,-68.52;La Malbaie@47.65,-70.15;Montmagny@46.98,-70.55;Mont-Laurier@46.55,-75.5;La Tuque@47.44,-72.78;Shawinigan Norte@46.8,-72.9""")
linha('franklin','US',"""fk 1784-1787: Jonesborough@36.29,-82.47;Greeneville@36.16,-82.83;Elizabethton@36.35,-82.21;Newport TN@35.97,-83.19;Kingsport@36.52,-82.56;Sevierville@35.87,-83.56;Rogersville@36.41,-83.0;Dandridge@36.02,-83.41
u 1784-1787: Abingdon@36.71,-81.97;Knoxville@35.96,-83.92;Asheville@35.6,-82.55;Boone@36.22,-81.67;Maryville@35.6,-83.97;Middlesboro@36.61,-83.72;Morganton NC@35.75,-81.69;Big Stone Gap@36.87,-82.78""")
# ---- América do Sul
linha('rgs','BR',"""e 1763-1775: Rio Grande@-32.03,-52.1;Santa Vitória@-33.52,-53.37;Chuí@-33.69,-53.46;Jaguarão@-32.57,-53.38;Taim@-32.5,-52.6
e 1763-1766, p 1767-1775: São José do Norte@-32.0,-52.0
p 1763-1775: Porto Alegre@-30.03,-51.23;Viamão@-30.08,-51.02;Rio Pardo@-29.99,-52.38;Mostardas@-31.1,-50.92;Camaquã@-30.85,-51.81;Osório@-29.89,-50.27;Triunfo@-29.94,-51.72;Pelotas Norte@-31.4,-52.1;Caçapava@-30.51,-53.49;Encruzilhada@-30.54,-52.52;Tavares@-31.5,-51.3
p 1763-1773, e 1774-1775: Bagé@-31.33,-54.11""")
linha('tupac','PE,BO',"""t 1780: Tungasuca@-14.17,-71.45;Tinta@-14.15,-71.41;Sicuani@-14.27,-71.23;Ayaviri@-14.88,-70.59;Lampa@-15.36,-70.37;Azángaro@-14.91,-70.2;Santa Rosa@-14.61,-70.79;Acomayo@-13.92,-71.68;Livitaca@-14.31,-71.69;Yauri@-14.79,-71.41;Macusani@-14.07,-70.43;Quiquijana@-13.82,-71.53
p 1780: Cusco@-13.52,-71.97;Paruro@-13.76,-71.85;Paucartambo@-13.32,-71.6;Puno@-15.84,-70.02;Sorata@-15.77,-68.65;Arequipa@-16.4,-71.54;Abancay@-13.63,-72.88;Juliaca@-15.5,-70.13;Chumbivilcas Oeste@-14.45,-72.1;Caylloma@-15.19,-71.77;Urubamba@-13.3,-72.12;Huancané@-15.2,-69.76;Quincemil@-13.24,-70.75;Sandia@-14.32,-69.47;Crucero@-14.36,-70.02""")
# baía de Delagoa: os portugueses só se instalaram em 1781, depois de expulsar os austríacos
for c_ in('Maputo','Marracuene'): TR[('az',c_)]=[(1763,1780,'bt')]
# ---- saída
o=open('pontos38.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 1763-1788 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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
