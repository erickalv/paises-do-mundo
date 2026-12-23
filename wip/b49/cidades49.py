"""Prova do bloco 1575-1599: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades49.py [b49-formas.json]"""
import json,re,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b49-formas.json')); S=[s for s in S if s['y0']<=1885]
for s in S: s['b']=[(min(q[0] for q in p[0])-20,min(q[1] for q in p[0])-20,max(q[0] for q in p[0])+20,max(q[1] for q in p[0])+20) for p in s['p']]
import pickle; E=pickle.load(open('bloco.pkl','rb'))[1]; V={}
def nome(s,y): return next(n for a,b,n in E[s['e']]['nomes'] if a<=y<=b)
def quem(lo,la,y):
    r=p_=None; x,z=lo*100,la*100
    for s in S:
        if s['y0']<=y<=s['y1'] and any(b[0]<x<b[2] and b[1]<z<b[3] for b in s['b']):
            d=min(shape({'type':'Polygon','coordinates':p}).buffer(0).distance(Point(x,z)) for p in s['p'])
            if d==0: r=nome(s,y)
            elif d<1.5: p_=nome(s,y)
    r=r or p_   # a forma que contém o ponto; na falta dela, uma a menos de 1,5 km (porto na linha da costa)
    if r: return r
    if y not in V: V[y]=comp.atual(y)
    A,u=V[y]; i=int((90-la)*10); j=int((lo+180)*10)
    for d in((0,0),(0,1),(1,0),(0,-1),(-1,0),(1,1),(-1,-1),(1,-1),(-1,1)):
        k=A[i+d[0],j+d[1]]
        if k: return '*'+str(u[k-1][0])
    return '-'
# cidade lon lat | ano: começo do nome esperado (várias possibilidades com /)
T='''Amsterdam 4.9 52.37|1577 Países Baixos Esp;1578 Estados Gerais;1581 Províncias Unidas (rev;1588 República das Sete
Leiden 4.49 52.16|1575 Holanda e Zel;1576 Estados Gerais
Haarlem 4.64 52.38|1575 Países Baixos Esp;1577 Estados Gerais
Antuérpia 4.4 51.22|1575 Países Baixos Esp;1577 Estados Gerais;1584 Províncias Unidas (rev;1585 Países Baixos Esp;1599 Países Baixos Esp
Bruxelas 4.35 50.85|1576 Estados Gerais;1584 Províncias Unidas (rev;1585 Países Baixos Esp
Gante 3.72 51.05|1583 Províncias Unidas (rev;1584 Países Baixos Esp
Maastricht 5.69 50.85|1578 Estados Gerais;1579 Países Baixos Esp
Breda 4.78 51.59|1580 Estados Gerais;1581 Países Baixos Esp;1589 Países Baixos Esp;1590 República das Sete
Groningen 6.57 53.22|1579 Estados Gerais;1580 Países Baixos Esp;1593 Países Baixos Esp;1594 República das Sete
Nijmegen 5.86 51.84|1584 Províncias Unidas (rev;1585 Países Baixos Esp;1591 República das Sete
Ostende 2.92 51.22|1576 Estados Gerais;1590 República das Sete;1599 República das Sete
Cambrai 3.24 50.18|1575 Países Baixos Esp;1581 Cambrai (Fran;1594 Cambrai (Fran;1595 Países Baixos Esp
Lille 3.06 50.63|1575 Países Baixos Esp;1599 Países Baixos Esp
Calais 1.86 50.94|1595 Reino da França;1596 Praças da Picardia;1597 Praças da Picardia;1598 Reino da França
Paris 2.35 48.86|1588 Reino da França;1589 Liga Cat;1593 Liga Cat;1594 Reino da França
Nantes -1.55 47.22|1589 Liga Cat;1597 Liga Cat;1598 Reino da França
Marselha 5.37 43.3|1595 Liga Cat;1596 Reino da França
Bordéus -.58 44.84|1589 Reino da França;1595 Reino da França
Tours .69 47.39|1589 Reino da França
Saluzzo 7.49 44.64|1575 Marquesado de Sal;1587 Marquesado de Sal;1588 Ducado de Sab
Bourg 5.23 46.2|1575 Ducado de Sab;1599 Ducado de Sab
Dungannon -6.77 54.5|1594 Reino da Irlanda;1595 Irlanda (conf;1599 Irlanda (conf
Lisboa -9.14 38.72|1579 Reino de Portugal;1580 Portugal (Uni
Terceira -27.2 38.72|1579 Reino de Portugal;1580 Açores;1582 Açores;1583 Portugal (Uni
Ferrara 11.62 44.84|1575 Ducado de Ferrara;1597 Ducado de Ferrara;1598 Estados Papais
Módena 10.93 44.65|1575 Ducado de Ferrara;1598 Ducado de Módena
Riga 24.11 56.95|1580 Cidade Livre de Riga;1581 República das Duas
Reval 24.75 59.44|1575 Suécia;1577 Suécia
Narva 28.12 59.36|1580 Livônia (ocu;1581 Suécia;1599 Suécia
Tartu 26.72 58.38|1575 Livônia (ocu;1581 Livônia (ocu;1582 República das Duas
Cēsis 25.27 57.31|1576 República das Duas;1577 Livônia (ocu;1578 República das Duas
Põltsamaa 25.97 58.65|1575 Reino da Livônia;1577 Reino da Livônia;1578 Suécia
Polotsk 28.79 55.49|1575 Czarado;1578 Czarado;1579 República das Duas
Velikiye_Luki 30.55 56.34|1579 Czarado;1580 República das Duas;1581 República das Duas;1582 Czarado
Ivangorod 28.25 59.35|1580 Czarado;1581 Íngria;1589 Íngria;1590 Czarado
Priozersk 30.14 61.03|1579 Czarado;1580 Korela;1596 Korela;1597 Czarado
Tobolsk 68.25 58.2|1575 Canato de Sibir;1586 Canato de Sibir;1587 Czarado
Fiľakovo 19.82 48.27|1575 Império Oto;1592 Império Oto;1593 Monarquia
Esztergom 18.74 47.79|1594 Império Oto;1595 Monarquia
Győr 17.64 47.68|1593 Monarquia;1594 Império Oto;1597 Império Oto;1598 Monarquia
Eger 20.37 47.9|1595 Monarquia;1596 Império Oto
Bihać 15.87 44.82|1591 Monarquia;1592 Império Oto
Nagykanizsa 16.99 46.45|1575 Monarquia;1599 Monarquia
Oradea 21.93 47.06|1594 Principado da Trans;1597 Principado da Trans;1598 Monarquia
Lipova 21.69 46.09|1594 Império Oto;1595 Principado da Trans
Cluj 23.6 46.77|1594 Principado da Transilvânia (vas;1595 Principado da Transilvânia (ali;1599 Principado da Transilvânia (Mig
Tabriz 46.29 38.08|1584 Pérsia;1585 Império Oto;1599 Império Oto
Yerevan 44.51 40.18|1582 Pérsia;1583 Império Oto
Ganja 46.36 40.68|1587 Pérsia;1588 Império Oto
Baku 49.87 40.38|1582 Pérsia;1583 Império Oto
Akhaltsikhe 42.98 41.64|1575 Atabegado;1577 Atabegado;1578 Império Oto
Herat 62.2 34.35|1587 Pérsia;1588 Canato de Bukhara;1597 Canato de Bukhara;1598 Pérsia
Mashhad 59.6 36.3|1588 Pérsia;1589 Canato de Bukhara;1598 Pérsia
Kandahar 65.7 31.61|1594 Pérsia;1595 Império Mog
Cabul 69.17 34.53|1575 Reino de Cabul;1584 Reino de Cabul;1585 Império Mog
Fayzabad 70.58 37.12|1583 Badakhshan;1584 Canato de Bukhara
Tasquente 69.24 41.3|1575 Tasquente;1581 Tasquente;1582 Canato de Bukhara;1597 Canato de Bukhara;1598 Canato Caz
Khiva 60.36 41.38|1592 Canato de Khiva;1593 Canato de Khiva (ocu;1597 Canato de Khiva (ocu;1598 Canato de Khiva
Srinagar 74.8 34.09|1585 Sultanato da Cax;1586 Império Mog
Dhaka_Gaur 88.14 25.0|1575 Bengala (sult;1576 Império Mog
Cuttack 85.88 20.46|1580 Orissa;1591 Orissa;1592 Império Mog
Thatta 67.92 24.75|1591 Sind;1592 Império Mog
Junagadh 70.46 21.52|1575 Chefias de Sau;1591 Chefias de Sau;1592 Império Mog
Ahmedabad 72.57 23.02|1582 Império Mog;1583 Gujarate;1584 Império Mog
Burhanpur 76.23 21.31|1575 Sultanato de Kha;1599 Sultanato de Kha
Ellichpur 77.51 21.26|1595 Sultanato de Ahm;1596 Império Mog
Udaipur 73.71 24.58|1575 Reino de Mewar;1599 Reino de Mewar
Kandy 80.64 7.29|1581 Reino de Kandy;1582 Reino de Sit;1590 Reino de Sit;1591 Reino de Kandy
Ratnapura 80.4 6.68|1575 Reino de Sit;1592 Reino de Sit
Ayutthaya 100.57 14.35|1583 Reino de Ayutthaya (vas;1584 Reino de Ayutthaya (Sião
Chiang_Mai 98.99 18.79|1595 Lan Na (vas;1596 Lan Na (sob
Vientiane 102.6 17.97|1590 Reino de Lan Xang (vas;1591 Reino de Lan Xang
Dawei 98.19 14.08|1592 Reino de Tou;1593 Reino de Ayutthaya (Sião
Mottama 97.6 16.53|1593 Reino de Tou;1594 Reino de Ayutthaya (Sião
Ava 95.98 21.86|1596 Reino de Tou;1597 Reino de Ava
Bago 96.48 17.34|1598 Reino de Tou;1599 Reino de Taungu
Hanói 105.85 21.03|1575 Đại Việt do N;1591 Đại Việt do N;1592 Đại Việt (din
Huế 107.59 16.46|1575 Đại Việt (din;1599 Đại Việt (din
Bandung 107.61 -6.92|1578 Reino da Sunda;1579 Reino de Sumedang
Surakarta 110.83 -7.57|1586 Sultanato de Pajang;1587 Sultanato de Mataram
Quioto 135.77 35.01|1575 Domínio de Oda;1581 Domínio de Oda;1582 Domínio de Hashiba;1590 Japão (regime Toyotomi)
Kofu 138.57 35.66|1581 Clã Takeda;1582 Domínio de Tok;1589 Domínio de Tok
Odawara 139.15 35.26|1575 Clã Hōjō;1589 Clã Hōjō
Kagoshima 130.56 31.6|1575 Clã Shimazu;1589 Clã Shimazu
Kumamoto 130.71 32.8|1583 Clã Ōtomo;1584 Clã Shimazu;1587 Domínio de Hashiba
Tokushima 134.55 34.07|1581 Clã Miyoshi;1582 Clã Chō;1585 Domínio de Hashiba
Busan 129.06 35.12|1591 Reino de Joseon;1592 Coreia (ocu;1597 Coreia (ocu;1598 Reino de Joseon
Pyongyang 125.75 39.03|1592 Coreia (ocu;1593 Reino de Joseon
Seul 126.98 37.57|1592 Coreia (ocu;1593 Reino de Joseon;1597 Reino de Joseon
Arzila -6.04 35.47|1576 Sultanato Saa;1577 Arzila (Portugal;1588 Arzila (Portugal;1589 Sultanato Saa
Timbuctu -3.0 16.77|1575 Império Songai;1590 Império Songai;1591 Paxalato
Gao -.04 16.27|1575 Império Songai;1590 Império Songai
Luanda 13.24 -8.84|1575 Reino do Congo;1576 Angola (Port
Mombaça 39.60 -3.95|1575 Sultanato de Mom;1592 Sultanato de Mom;1593 Mombaça (Port
San_Luis_Potosí -100.98 22.15|1575 Grande Chich;1589 Grande Chich;1590 Vice-Reino da Nova Esp
Angol -72.7 -37.8|1575 Capitania-Geral do Chile;1598 Capitania-Geral do Chile;1599 Wallmapu
Buenos_Aires -58.4 -34.65|1579 Puelmapu;1580 Vice-Reino do Peru
Aquisgrano_Rheinberg 6.6 51.55|1575 Eleitorado de Col;1585 Rheinberg (guarnição hol;1590 Rheinberg (guarnição esp;1597 Rheinberg (guarnição hol
Göttingen 9.93 51.53|1575 Principado de Cal;1583 Principado de Cal;1584 Principado de Brunsvique-W
Osterode 10.25 51.73|1575 Principado de Gru;1595 Principado de Gru;1596 Principado de Brunsvique-W
Chambéry 5.92 45.57|1575 Ducado de Saboia;1587 Ducado de Saboia;1599 Ducado de Saboia
Bourg-en-Bresse 5.23 46.2|1575 Ducado de Saboia;1587 Ducado de Saboia;1599 Ducado de Saboia
Rheinberg 6.6 51.55|1575 Eleitorado de Colônia;1587 Rheinberg (guarnição holandesa);1599 Rheinberg (guarnição espanhola)
Viljandi 25.6 58.36|1575 Livônia (ocupação russa);1587 República das Duas Nações;1599 República das Duas Nações
Pärnu 24.5 58.39|1575 Livônia (ocupação russa);1587 República das Duas Nações;1599 República das Duas Nações
Erivã 44.51 40.18|1575 Pérsia;1587 Império Oto;1599 Império Oto
Ahmadnagar 74.74 19.1|1575 Sultanato de Ahmadnagar;1587 Sultanato de Ahmadnagar;1599 Sultanato de Ahmadnagar
Daca 90.41 23.81|1575 Bengala (sultanato Karrani);1587 Bengala (B;1599 Bengala (B
Guwahati 91.74 26.14|1575 Reino Koch (Kamata);1587 Koch Hajo;1599 Koch Hajo
Hooghly 88.39 22.9|1575 Bengala (sultanato Karrani);1587 Hooghly;1599 Hooghly
Galle 80.22 6.06|1575 Reino de Sitawaka;1587 Reino de Sitawaka;1599 Ceilão P
Prome 95.22 18.82|1575 Reino de Toungoo (Birmânia);1587 Reino de Toungoo (Birmânia);1599 Reino de Pro
Taungu 96.43 18.94|1575 Reino de Toungoo (Birmânia);1587 Reino de Toungoo (Birmânia);1599 Reino de Tau
Hetu_Ala 124.87 41.7|1575 Tribos jurchéns;1587 Tribos jurchéns;1599 Jurchéns de J
Amboina 128.18 -3.7|1575 Amboina (Portugal);1587 Amboina e Tidore (Portugal);1599 Amboina e Tidore (Portugal)
Vác 19.13 47.78|1575 Império Otomano;1587 Império Otomano;1599 Monarquia de Habsburgo
Brașov 25.6 45.65|1575 Principado da Transilvânia (vassalo otom;1587 Principado da Transilvânia (vassalo otom;1599 Principado da Transilvânia (Miguel, o Va
Tbilisi 44.79 41.72|1575 Reinos de Kartli e Kakheti (vassalos da ;1587 Reinos de Kartli e Kakheti (disputados; ;1599 Reinos de Kartli e Kakheti (vassalos oto
Kapan 46.41 39.2|1575 Pérsia;1587 Pérsia;1599 Império Otomano
Şamaxı 48.64 40.63|1575 Pérsia;1587 Império Otomano;1599 Império Otomano
Derbent 48.29 42.06|1575 Pérsia;1587 Império Otomano;1599 Império Otomano
Pegu 96.48 17.34|1575 Reino de Toungoo (Birmânia);1587 Reino de Toungoo (Birmânia);1599 Reino de Taungu
Yangon 96.15 16.8|1575 Reino de Toungoo (Birmânia);1587 Reino de Toungoo (Birmânia);1599 Reino de Mrauk-U (Arracão)
Ambon 128.18 -3.7|1575 Amboina (Portugal);1587 Amboina e Tidore (Portugal);1599 Amboina e Tidore (Portugal)
Breda_NL 4.78 51.59|1575 Países Baixos Espanhóis;1587 Países Baixos Espanhóis;1599 República das Sete
Hanôver 9.73 52.37|1575 Principado de Calenberg-Göttingen;1587 Principado de Brunsvique-Wolfenbüttel;1599 Principado de Brunsvique-Wolfenbüttel
Rastatt 8.2 48.86|1575 Margraviato de Baden-Baden;1587 Margraviato de Baden-Baden;1599 Margraviato de Baden-Durlach
Bogor 106.8 -6.6|1575 Reino da Sunda (Pajajaran);1587 Sultanato de Banten;1599 Sultanato de Banten
Lučenec_Sul 19.66 48.2|1575 Império Otomano;1587 Império Otomano;1599 Monarquia de Hab
Olivença -7.1 38.68|1575 Reino de Portugal;1587 Espanha;1599 Espanha
Fort-Dauphin 46.98 -25.0|1575 Povos e chefias de Madagascar;1587 Povos e chefias de Madagascar;1599 Povos e chefias de Madagascar
Colombo 79.88 6.93|1575 Reino de Kotte (Dharmapala, sob proteção;1587 Reino de Kotte (Dharmapala, sob proteção;1599 Ceilão P
Amsterdã 4.9 52.37|1575 Países Baixos Espanhóis;1587 Províncias Unidas (revolta contra a Espa;1599 República das Sete
Cooch_Behar 89.45 26.32|1575 Reino Koch (Kamata);1587 Reino de Cooch;1599 Reino de Cooch
Baçorá 47.78 30.5|1575 Império Otomano;1587 Império Otomano;1599 Eialete
Cao_Bằng 106.26 22.67|1575 Đại Việt do Norte (dinastia Mạc);1587 Đại Việt do Norte (dinastia Mạc);1599 Cao
Semarang 110.42 -7.1|1575 Sultanato de Pajang;1587 Sultanato de Mat;1599 Sultanato de Mat
Santa_Fé -105.94 35.69|1575 Pewa;1587 Pewa;1599 Vice-Reino da N
Québec -71.21 46.81|1575 Caçadores-coletores da floresta subártic;1587 Caçadores-coletores da floresta subártic;1599 Caçadores-coletores da floresta subártic
Hyderabad-Sind 68.37 25.39|1575 Sind (dinastia Tarkhan);1587 Sind (dinastia Tarkhan);1599 Império Mog
Kumasi -1.62 6.69|1575 Estados acãs do interior;1587 Estados acãs do interior;1599 Estados acãs do interior
Bergen_op_Zoom 4.29 51.49|1575 Países Baixos Espanhóis;1587 Províncias Unidas (revolta contra a Espa;1599 República das Sete
Murshidabad 88.27 24.18|1575 Bengala (sultanato Karrani);1587 Império Mog;1599 Império Mog
Tashkent 69.25 41.3|1575 Tasquente (xaibânidas de Baba Sultão);1587 Canato de Bukhara;1599 Canato Caz
Midnapore 87.32 22.42|1575 Bengala (sultanato Karrani);1587 Império Mog;1599 Império Mog
Kuwait 47.98 29.37|1575 Costa do Cuaite (tribo Bani Khalid);1587 Costa do Cuaite (tribo Bani Khalid);1599 Costa do Cuaite (tribo Bani Khalid)
Yogyakarta 110.36 -7.8|1575 Sultanato de Pajang;1587 Sultanato de Mat;1599 Sultanato de Mat
Hue 107.59 16.46|1575 Đại Việt (dinastia Lê, senhores Trịnh);1587 Đại Việt (dinastia Lê, senhores Trịnh);1599 Đại Việt (dinastia Lê, senhores Trịnh)
Mergui 98.6 12.44|1575 Reino de Toungoo (Birmânia);1587 Reino de Toungoo (Birmânia);1599 Reino de Ayu
Tóquio 139.69 35.69|1575 Clã Hōjō (Kantō);1587 Clã Hōjō (Kantō);1599 Japão
El_Fasher 25.35 13.63|1575 Reino Tunjur (Darfur);1587 Reino Tunjur (Darfur);1599 Reino Tunjur (Darfur)
Abomei 1.99 7.19|1575 Chefias do planalto de Abomé;1587 Chefias do planalto de Abomé;1599 Chefias do planalto de Abomé
Port_of_Spain -61.51 10.65|1575 Trinidad (povos indígenas; reivindicada ;1587 Trinidad (povos indígenas; reivindicada ;1599 Trinidad (E
Edimburgo -3.19 55.95|1575 Reino da Esc;1587 Reino da Esc;1599 Reino da Esc
Londres -0.13 51.5|1575 Reino da Ing;1587 Reino da Ing;1599 Reino da Ing
Dublin -6.3 53.34|1575 Reino da Irl;1587 Reino da Irl;1599 Reino da Irl
Kinsale -8.52 51.71|1575 Reino da Irl;1587 Reino da Irl;1599 Reino da Irl
Vercelli 8.42 45.32|1575 Ducado de Sab;1587 Ducado de Sab;1599 Ducado de Sab
Urbino 12.64 43.73|1575 Ducado de Urb;1587 Ducado de Urb;1599 Ducado de Urb
Mântua 10.79 45.16|1575 Ducado de M;1587 Ducado de M;1599 Ducado de M
Barcelona 2.15 41.4|1575 Espanha;1587 Espanha;1599 Espanha
Visby 18.3 57.63|1575 Dinamarca-N;1587 Dinamarca-N;1599 Dinamarca-N
Praga 14.44 50.09|1575 Monarquia;1587 Monarquia;1599 Monarquia
Brno 16.61 49.2|1575 Monarquia;1587 Monarquia;1599 Monarquia
Viena 16.37 48.21|1575 Monarquia;1587 Monarquia;1599 Monarquia
Heidelberg 8.69 49.41|1575 Eleitorado do Pal;1587 Eleitorado do Pal;1599 Eleitorado do Pal
Munique 11.58 48.14|1575 Ducado da Bav;1587 Ducado da Bav;1599 Ducado da Bav
Donauwörth 10.78 48.72|1575 Cidade Livre de Don;1587 Cidade Livre de Don;1599 Cidade Livre de Don
Düsseldorf 6.78 51.23|1575 Ducados de J;1587 Ducados de J;1599 Ducados de J
Cleves 6.14 51.79|1575 Ducados de J;1587 Ducados de J;1599 Ducados de J
Marburgo 8.77 50.8|1575 Landgraviato de Hesse-M;1587 Landgraviato de Hesse-M;1599 Landgraviato de Hesse-M
Bayreuth 11.58 49.95|1575 Margraviato de Brandemburgo-Ansbach (com;1587 Margraviato de Brandemburgo-Ansbach (com;1599 Margraviato de Brandemburgo-Ansbach (com
Bois-le-Duc 5.3 51.69|1575 Países Baixos Esp;1587 Países Baixos Esp;1599 Países Baixos Esp
Königsberg 20.6 54.7|1575 Ducado da Prússia (feudo;1587 Ducado da Prússia (feudo;1599 Ducado da Prússia (feudo
Gdańsk 18.65 54.35|1575 República das Du;1587 República das Du;1599 República das Du
Tallinn 24.75 59.44|1575 Suécia;1587 Suécia;1599 Suécia
Moscou 37.62 55.75|1575 Czarado;1587 Czarado;1599 Czarado
Nijni_Novgorod 44.0 56.33|1575 Czarado;1587 Czarado;1599 Czarado
Smolensk 32.05 54.78|1575 Czarado;1587 Czarado;1599 Czarado
Kiev 30.52 50.45|1575 República das Du;1587 República das Du;1599 República das Du
Bratislava 17.11 48.15|1575 Monarquia;1587 Monarquia;1599 Monarquia
Košice 21.26 48.72|1575 Monarquia;1587 Monarquia;1599 Monarquia
Budapeste_46 19.04 47.5|1575 Império Oto;1587 Império Oto;1599 Império Oto
Székesfehérvár 18.41 47.19|1575 Império Oto;1587 Império Oto;1599 Império Oto
Bagdá 44.37 33.31|1575 Império Oto;1587 Império Oto;1599 Império Oto
Ardabil 48.29 38.25|1575 Pérsia;1587 Pérsia;1599 Pérsia
Ormuz 56.46 27.09|1575 Ormuz (P;1587 Ormuz (P;1599 Ormuz (P
Asirgarh 76.29 21.47|1575 Sultanato de Kha;1587 Sultanato de Kha;1599 Sultanato de Kha
Daulatabad 75.21 19.94|1575 Sultanato de Ahm;1587 Sultanato de Ahm;1599 Sultanato de Ahm
Bidar 77.52 17.91|1575 Sultanato de Bidar;1587 Sultanato de Bidar;1599 Sultanato de Bidar
Agartala 91.28 23.83|1575 Reino de Trip;1587 Reino de Trip;1599 Reino de Trip
Jaffna 80.02 9.7|1575 Reino de Jaf;1587 Reino de Jaf;1599 Reino de Jaf
Shigatse 88.88 29.27|1575 Tibete;1587 Tibete;1599 Tibete
Shenyang 123.43 41.8|1575 Dinastia Ming;1587 Dinastia Ming;1599 Dinastia Ming
Pequim 116.4 39.9|1575 Dinastia Ming;1587 Dinastia Ming;1599 Dinastia Ming
Manila 120.98 14.6|1575 Filipinas (Espanha);1587 Filipinas (Espanha);1599 Filipinas (Espanha)
Tainan 120.2 23.0|1575 Povos indígenas de T/Povos aborígenes;1587 Povos indígenas de T/Povos aborígenes;1599 Povos indígenas de T/Povos aborígenes
Surabaya 112.74 -7.26|1575 Ducado de Sur;1587 Ducado de Sur;1599 Ducado de Sur
Cirebon 108.56 -6.71|1575 Sultanato de Cir;1587 Sultanato de Cir;1599 Sultanato de Cir
Malaca 102.25 2.19|1575 Malaca;1587 Malaca;1599 Malaca
Fez -4.99 34.05|1575 Sultanato Saadiano (Marrocos);1587 Sultanato Saadiano (Marrocos);1599 Sultanato Saadiano (Marrocos)
Marraquexe -7.99 31.63|1575 Sultanato Saadiano (Marrocos);1587 Sultanato Saadiano (Marrocos);1599 Sultanato Saadiano (Marrocos)
Benguela 13.4 -12.58|1575 Povos bantos;1587 Povos bantos;1599 Povos bantos
Mossuril 40.6 -14.95|1575 Moçambique;1587 Moçambique;1599 Moçambique
Arguim -16.45 20.6|1575 Arguim (P;1587 Arguim (P;1599 Arguim (P
Salvador -38.5 -12.97|1575 Estado do Bra;1587 Estado do Bra;1599 Estado do Bra
Recife -34.93 -8.06|1575 Estado do Bra;1587 Estado do Bra;1599 Estado do Bra
Osorno -73.14 -40.57|1575 Capitania-Geral;1587 Capitania-Geral;1599 Capitania-Geral
Yeniseysk 92.17 58.45|1575 Povos da Sibéria (evenques, iacutos, sam;1587 Povos da Sibéria (evenques, iacutos, sam;1599 Povos da Sibéria (evenques, iacutos, sam
Pilsen 13.38 49.75|1575 Monarquia de Habsburgo;1587 Monarquia de Habsburgo;1599 Monarquia de Habsburgo
Dorogobuzh 33.3 54.91|1575 Czarado da Rússia;1587 Czarado da Rússia;1599 Czarado da Rússia
Starodub 32.77 52.59|1575 Czarado da Rússia;1587 Czarado da Rússia;1599 Czarado da Rússia
Salé -6.8 34.04|1575 Sultanato Saadiano (Marrocos);1587 Sultanato Saadiano (Marrocos);1599 Sultanato Saadiano (Marrocos)
Tétouan -5.4 35.55|1575 Sultanato Saadiano (Marrocos);1587 Sultanato Saadiano (Marrocos);1599 Sultanato Saadiano (Marrocos)
Rabat -6.83 34.0|1575 Sultanato Saadiano (Marrocos);1587 Sultanato Saadiano (Marrocos);1599 Sultanato Saadiano (Marrocos)
Baturyn 32.88 51.34|1575 Czarado da Rússia;1587 Czarado da Rússia;1599 Czarado da Rússia
Hlukhiv 33.91 51.68|1575 Czarado da Rússia;1587 Czarado da Rússia;1599 Czarado da Rússia
Marraquexe_45 -7.99 31.63|1575 Sultanato Saadiano (Marrocos);1587 Sultanato Saadiano (Marrocos);1599 Sultanato Saadiano (Marrocos)
Annapolis_Royal -65.4 44.75|1575 Mi'kma'ki (mi'kmaq);1587 Mi'kma'ki (mi'kmaq);1599 Mi'kma'ki (mi'kmaq)
Port-de-Paix -72.83 19.92|1575 Santo Domingo (Espanha);1587 Santo Domingo (Espanha);1599 Santo Domingo (Espanha)
Port_Royal_Acádia -65.5 44.75|1575 Mi'kma'ki (mi'kmaq);1587 Mi'kma'ki (mi'kmaq);1599 Mi'kma'ki (mi'kmaq)
Port_Royal -65.5 44.75|1575 Mi'kma'ki (mi'kmaq);1587 Mi'kma'ki (mi'kmaq);1599 Mi'kma'ki (mi'kmaq)
Marrakech -7.99 31.63|1575 Sultanato Saadiano (Marrocos);1587 Sultanato Saadiano (Marrocos);1599 Sultanato Saadiano (Marrocos)
Cap-Haïtien -72.2 19.76|1575 Santo Domingo (Espanha);1587 Santo Domingo (Espanha);1599 Santo Domingo (Espanha)
Porto_Príncipe -72.34 18.54|1575 Santo Domingo (Espanha);1587 Santo Domingo (Espanha);1599 Santo Domingo (Espanha)
Altenburg 12.43 50.99|1575 Ducado de Saxe-Weimar;1587 Ducado de Saxe-Weimar;1599 Ducado de Saxe-Weimar
Sulzbach 11.75 49.5|1575 Ducado do Palatinado-Neuburgo;1587 Ducado do Palatinado-Neuburgo;1599 Ducado do Palatinado-Neuburgo
Agadir -9.55 30.42|1575 Sultanato Saadiano (Marrocos);1587 Sultanato Saadiano (Marrocos);1599 Sultanato Saadiano (Marrocos)
Mehdia -6.65 34.26|1575 Sultanato Saadiano (Marrocos);1587 Sultanato Saadiano (Marrocos);1599 Sultanato Saadiano (Marrocos)
Palmares -36.05 -9.17|1575 Estado do Brasil (Portugal);1587 Estado do Brasil (Portugal);1599 Estado do Brasil (Portugal)
Malang 112.63 -7.98|1575 Ducado de Surabaya e aliados (Madura, Tu;1587 Ducado de Surabaya e aliados (Madura, Tu;1599 Ducado de Surabaya e aliados (Madura, Tu
Mirandola 11.07 44.89|1575 Principado de Mirandola;1587 Principado de Mirandola;1599 Principado de Mirandola
Berlim 13.4 52.52|1575 Eleitorado de Brandemburgo;1587 Eleitorado de Brandemburgo;1599 Eleitorado de Brandemburgo
São_Petersburgo 30.35 59.93|1575 Czarado da Rússia;1587 Czarado da Rússia;1599 Czarado da Rússia
Georgetown -58.16 6.81|1575 Povos indígenas;1587 Povos indígenas;1599 Povos indígenas
Fushun 123.92 41.87|1575 Dinastia Ming;1587 Dinastia Ming;1599 Dinastia Ming
Bone 120.25 -4.54|1575 Reino de Bone;1587 Reino de Bone;1599 Reino de Bone
Breslávia 17.03 51.11|1575 Monarquia de Habsburgo;1587 Monarquia de Habsburgo;1599 Monarquia de Habsburgo
Bautzen 14.42 51.18|1575 Monarquia de Habsburgo;1587 Monarquia de Habsburgo;1599 Monarquia de Habsburgo
Linz 14.29 48.31|1575 Monarquia;1587 Monarquia;1599 Monarquia
Frankenthal 8.35 49.53|1575 Eleitorado do Pal;1587 Eleitorado do Pal;1599 Eleitorado do Pal
Amberg 11.86 49.44|1575 Eleitorado do Palatinado;1587 Eleitorado do Palatinado;1599 Eleitorado do Palatinado
Mogúncia 8.27 50.0|1575 Eleitorado de Mog;1587 Eleitorado de Mog;1599 Eleitorado de Mog
Würzburg 9.93 49.79|1575 Principado-Bispado de W;1587 Principado-Bispado de W;1599 Principado-Bispado de W
Magdeburgo 11.63 52.13|1575 Arcebispado de Mag;1587 Arcebispado de Mag;1599 Arcebispado de Mag
Wismar 11.46 53.89|1575 Ducado de Meck;1587 Ducado de Meck;1599 Ducado de Meck
Güstrow 12.18 53.8|1575 Ducado de Meck;1587 Ducado de Meck;1599 Ducado de Meck
Stralsund 13.08 54.31|1575 Ducado da Pomerânia-Wolgast;1587 Ducado da Pomerânia-Wolgast;1599 Ducado da Pomerânia-Wolgast
Szczecin 14.55 53.43|1575 Ducado da Pomerânia-Stettin;1587 Ducado da Pomerânia-Stettin;1599 Ducado da Pomerânia-Stettin
Bremervörde 9.14 53.48|1575 Príncipe-Arc;1587 Príncipe-Arc;1599 Príncipe-Arc
Aarhus 10.15 56.16|1575 Dinamarca-N;1587 Dinamarca-N;1599 Dinamarca-N
Copenhague 12.57 55.68|1575 Dinamarca-N;1587 Dinamarca-N;1599 Dinamarca-N
Venlo 6.17 51.37|1575 Países Baixos Esp;1587 Países Baixos Esp;1599 Países Baixos Esp
Nancy 6.18 48.69|1575 Ducado da Lorena;1587 Ducado da Lorena;1599 Ducado da Lorena
La_Rochelle -1.15 46.16|1575 Reino da França;1587 Reino da França;1599 Reino da França
Pinerolo 7.33 44.88|1575 Ducado de Sab;1587 Ducado de Sab;1599 Ducado de Sab
Sondrio 9.87 46.17|1575 República das Três Ligas (Grisões);1587 República das Três Ligas (Grisões);1599 República das Três Ligas (Grisões)
Elbląg 19.4 54.15|1575 República das Du;1587 República das Du;1599 República das Du
Klaipėda 21.13 55.71|1575 Ducado da Prússia;1587 Ducado da Prússia;1599 Ducado da Prússia
Mossul 43.13 36.34|1575 Império Oto;1587 Império Oto;1599 Império Oto
Sana 44.21 15.35|1575 Império Otomano;1587 Império Otomano;1599 Império Otomano
Pune 73.86 18.52|1575 Sultanato de Ahm;1587 Sultanato de Ahm;1599 Sultanato de Ahm
Tsaparang 79.67 31.48|1575 Reino de Guge;1587 Reino de Guge;1599 Reino de Guge
Kaiyuan 124.04 42.54|1575 Dinastia Ming;1587 Dinastia Ming;1599 Dinastia Ming
Jinzhou 121.13 41.1|1575 Dinastia Ming;1587 Dinastia Ming;1599 Dinastia Ming
Keelung 121.74 25.13|1575 Povos indígenas de T/Povos aborígenes;1587 Povos indígenas de T/Povos aborígenes;1599 Povos indígenas de T/Povos aborígenes
Jacarta 106.83 -6.18|1575 Sultanato de Banten;1587 Sultanato de Banten;1599 Sultanato de Banten
Ilha_de_Moçambique 40.72 -15.03|1575 *;1587 *;1599 *
Plymouth_MA -70.67 41.96|1575 Povos algonquinos do litoral (powhatans,;1587 Povos algonquinos do litoral (powhatans,;1599 Povos algonquinos do litoral (powhatans,
Boston -71.06 42.36|1575 Povos algonquinos do litoral (powhatans,;1587 Povos algonquinos do litoral (powhatans,;1599 Povos algonquinos do litoral (powhatans,
Nova_Amsterdã -73.98 40.75|1575 Lenapes;1587 Lenapes;1599 Lenapes
Yakutsk 129.73 62.03|1575 Povos da Sibéria (evenques, iacutos, sam;1587 Povos da Sibéria (evenques, iacutos, sam;1599 Povos da Sibéria (evenques, iacutos, sam
Azov 39.42 47.11|1575 Azov (fort;1587 Azov (fort;1599 Azov (fort
Landau 8.12 49.2|1575 Cidade Livre de Land;1587 Cidade Livre de Land;1599 Cidade Livre de Land
Quilengues 14.08 -14.08|1575 Povos bantos;1587 Povos bantos;1599 Povos bantos
Caconda 15.06 -13.74|1575 Povos bantos;1587 Povos bantos;1599 Povos bantos
Kołobrzeg 15.6 54.15|1575 Ducado da Pomerânia-Stettin;1587 Ducado da Pomerânia-Stettin;1599 Ducado da Pomerânia-Stettin
Colmar 7.36 48.08|1575 Alsácia (bispado de Estrasburgo, Décapol;1587 Alsácia (bispado de Estrasburgo, Décapol;1599 Alsácia (bispado de Estrasburgo, Décapol
Providência -81.37 13.35|1575 Vice-Reino do Peru (Espanha);1587 Vice-Reino do Peru (Espanha);1599 Vice-Reino do Peru (Espanha)
Philippsburg 8.45 49.23|1575 Principado-Bispado de Esp;1587 Principado-Bispado de Esp;1599 Principado-Bispado de Esp
Lębork 17.75 54.54|1575 Ducado da Pomerânia-Stettin;1587 Ducado da Pomerânia-Stettin;1599 Ducado da Pomerânia-Stettin
Tobago -60.7 11.23|1575 Tobago (caribes);1587 Tobago (caribes);1599 Tobago (caribes)
Erfurt 11.03 50.98|1575 Cidade de E;1587 Cidade de E;1599 Cidade de E
Gryfino_leste 14.6 53.25|1575 Ducado da Pomerânia-Stettin;1587 Ducado da Pomerânia-Stettin;1599 Ducado da Pomerânia-Stettin
Karlsruhe 8.4 49.01|1575 Margraviato de Baden-Durlach;1587 Margraviato de Baden-Durlach;1599 Margraviato de Baden-Durlach
Mannheim 8.47 49.49|1575 Eleitorado do Palatinado;1587 Eleitorado do Palatinado;1599 Eleitorado do Palatinado
Casale 8.45 45.13|1575 Ducado de Mântua;1587 Ducado de Mântua;1599 Ducado de Mântua
Jelgava 23.72 56.65|1575 Ducado da Cur;1587 Ducado da Cur;1599 Ducado da Cur
Kassa_Košice 21.26 48.72|1575 Monarquia;1587 Monarquia;1599 Monarquia
Satu_Mare 22.88 47.79|1575 Monarquia;1587 Monarquia;1599 Monarquia
Saarbrücken 7.0 49.24|1575 Condados de Nassau;1587 Condados de Nassau;1599 Condados de Nassau
Nova_York -73.95 40.72|1575 Lenapes;1587 Lenapes;1599 Lenapes
Fenestrelle 7.05 45.04|1575 Ducado de Saboia;1587 Ducado de Saboia;1599 Ducado de Saboia
Braunau 13.04 48.26|1575 Ducado da Baviera;1587 Ducado da Baviera;1599 Ducado da Baviera
Montreal_ -73.6 45.5|1575 Caçadores-coletores da floresta subártic;1587 Caçadores-coletores da floresta subártic;1599 Caçadores-coletores da floresta subártic
Yining 81.33 43.92|1575 Oirates (dörbetes, torgutes, khoshut e z;1587 Oirates (dörbetes, torgutes, khoshut e z;1599 Oirates (dörbetes, torgutes, khoshut e z
Surabaia 112.7 -7.3|1575 Ducado de Surabaya e aliados (Madura, Tu;1587 Ducado de Surabaya e aliados (Madura, Tu;1599 Ducado de Surabaya e aliados (Madura, Tu
Aden 45.03 12.79|1575 Império Otomano;1587 Império Otomano;1599 Império Otomano
Áden 45.0 12.79|1575 Império Otomano;1587 Império Otomano;1599 Império Otomano
Emden 7.21 53.37|1575 Condado da Frísia Oriental;1587 Condado da Frísia Oriental;1599 Condado da Frísia Oriental
Frankfurt 8.68 50.11|1575 Cidade Livre;1587 Cidade Livre;1599 Cidade Livre
Urumqi 87.6 43.8|1575 Oirates (dörbetes, torgutes, khoshut e z;1587 Oirates (dörbetes, torgutes, khoshut e z;1599 Oirates (dörbetes, torgutes, khoshut e z
Montreal -73.57 45.5|1575 Caçadores-coletores da floresta subártic;1587 Caçadores-coletores da floresta subártic;1599 Caçadores-coletores da floresta subártic
Elista 44.27 46.31|1575 Grande Horda Nogai;1587 Grande Horda Nogai;1599 Grande Horda Nogai
Saná 44.21 15.35|1575 Império Otomano;1587 Império Otomano;1599 Império Otomano
Savanur 75.33 14.97|1575 Savanur (senhorio sob Bijapur);1587 Savanur (senhorio sob Bijapur);1599 Savanur (senhorio sob Bijapur)
Pointe-à-Pitre -61.53 16.24|1575 Caribes;1587 Caribes;1599 Caribes
Kinmen 118.37 24.45|1575 Dinastia Ming;1587 Dinastia Ming;1599 Dinastia Ming
Hong_Kong 114.15 22.35|1575 Dinastia Ming;1587 Dinastia Ming;1599 Dinastia Ming
Palembang 104.75 -2.98|1575 Reino de Palembang;1587 Reino de Palembang;1599 Reino de Palembang
Harar 42.12 9.31|1575 Imamato de Aussa;1587 Imamato de Aussa;1599 Imamato de Aussa
Guastalla 10.65 44.92|1575 Condado de Gua;1587 Condado de Gua;1599 Condado de Gua
Turim 7.68 45.07|1575 Ducado de Sab;1587 Ducado de Sab;1599 Ducado de Sab
Halberstadt 11.05 51.9|1575 Principado-Bispado de Halb;1587 Principado-Bispado de Halb;1599 Principado-Bispado de Halb
Moca 43.25 13.32|1575 Império Oto;1587 Império Oto;1599 Império Oto
Mascate 58.55 23.6|1575 Mascate e pra;1587 Mascate e pra;1599 Mascate e pra
Lassa 91.1 29.65|1575 Tibete (d;1587 Tibete (d;1599 Tibete (d
Nashik 73.79 20.0|1575 Sultanato de Ahm;1587 Sultanato de Ahm;1599 Sultanato de Ahm
Hyderabad 78.47 17.38|1575 Sultanato de Gol;1587 Sultanato de Gol;1599 Sultanato de Gol
Gingee 79.42 12.25|1575 Naiaques;1587 Naiaques;1599 Naiaques
Vellore 79.13 12.92|1575 Vijayanagara;1587 Vijayanagara;1599 Vijayanagara
Granada -61.68 12.12|1575 Granada (car;1587 Granada (car;1599 Granada (car
Sedan 4.94 49.7|1575 Principado de Sed;1587 Principado de Sed;1599 Principado de Sed
Ceuta -5.32 35.888|1575 Ceuta (P;1587 Ceuta (P;1599 Ceuta (P
Lhasa 91.1 29.65|1575 Tibete (d;1587 Tibete (d;1599 Tibete (d
Dege 98.58 31.81|1575 Kham;1587 Kham;1599 Kham
Limerick -8.6 52.65|1575 Reino da Irlanda;1587 Reino da Irlanda;1599 Reino da Irlanda
Galway -8.95 53.3|1575 Reino da Irlanda;1587 Reino da Irlanda;1599 Reino da Irlanda
Vinnytsia 28.47 49.23|1575 República das Duas Naç;1587 República das Duas Naç;1599 República das Duas Naç
Kunming 102.71 25.05|1575 Dinastia Ming;1587 Dinastia Ming;1599 Dinastia Ming
Guiyang 106.7 26.6|1575 Dinastia Ming;1587 Dinastia Ming;1599 Dinastia Ming
Guilin 110.28 25.28|1575 Dinastia Ming;1587 Dinastia Ming;1599 Dinastia Ming
Zhoushan 122.1 30.05|1575 Dinastia Ming;1587 Dinastia Ming;1599 Dinastia Ming
Xiamen_45 118.1 24.5|1575 Dinastia Ming;1587 Dinastia Ming;1599 Dinastia Ming
Santa_Cruz_45 -64.75 17.73|1575 None;1587 None;1599 None
Kolar 78.13 13.14|1575 Vijayanagara (dinastia;1587 Vijayanagara (dinastia;1599 Vijayanagara (dinastia
Pereiaslav 31.45 50.07|1575 República das Duas Naç;1587 República das Duas Naç;1599 República das Duas Naç
Chyhyryn 32.66 49.08|1575 República das Duas Naç;1587 República das Duas Naç;1599 República das Duas Naç
Bratslav 28.94 48.82|1575 República das Duas Naç;1587 República das Duas Naç;1599 República das Duas Naç
Bila_Tserkva 30.11 49.8|1575 República das Duas Naç;1587 República das Duas Naç;1599 República das Duas Naç
Kyiv 30.52 50.45|1575 República das Duas Naç;1587 República das Duas Naç;1599 República das Duas Naç
Xiamen 118.1 24.47|1575 Dinastia Ming;1587 Dinastia Ming;1599 Dinastia Ming
Raigad 73.44 18.23|1575 Sultanato de Ahmadnaga;1587 Sultanato de Ahmadnaga;1599 Sultanato de Ahmadnaga
Santa_Cruz -64.75 17.73|1575 None;1587 None;1599 None
Freiburg 7.85 48.0|1575 Monarquia;1587 Monarquia;1599 Monarquia
Tânger -5.81 35.78|1575 Tânger (Port;1587 Tânger (Port;1599 Tânger (Port
Gota 10.7 50.95|1575 Ducado de Saxe-Weimar;1587 Ducado de Saxe-Weimar;1599 Ducado de Saxe-Weimar
Poltava 34.55 49.59|1575 República das Duas Naç;1587 República das Duas Naç;1599 República das Duas Naç
Madras 80.27 13.08|1575 Vijayanagara (dinastia;1587 Vijayanagara (dinastia;1599 Vijayanagara (dinastia
Gurramkonda 78.58 13.78|1575 Vijayanagara (dinastia;1587 Vijayanagara (dinastia;1599 Vijayanagara (dinastia
Kadapa 78.82 14.47|1575 Vijayanagara (dinastia;1587 Vijayanagara (dinastia;1599 Vijayanagara (dinastia
Arcot 79.33 12.9|1575 Vijayanagara (dinastia;1587 Vijayanagara (dinastia;1599 Vijayanagara (dinastia
Porto_Longone 10.4 42.77|1575 Espanha;1587 Espanha;1599 Espanha
Bremen_Stade 9.47 53.6|1575 Príncipe-Arcebispado d;1587 Príncipe-Arcebispado d;1599 Príncipe-Arcebispado d
Nizhnekolymsk 160.9 68.5|1575 Povos da Sibéria (even;1587 Povos da Sibéria (even;1599 Povos da Sibéria (even
Xining 101.77 36.62|1575 Dinastia Ming;1587 Dinastia Ming;1599 Dinastia Ming
Golmud 94.9 36.4|1575 Kokonor (mongóis);1587 Kokonor (mongóis);1599 Kokonor (mongóis)
Castries -60.99 14.01|1575 Caribes;1587 Caribes;1599 Caribes
Richmond -77.44 37.54|1575 Povos algonquinos do l;1587 Povos algonquinos do l;1599 Povos algonquinos do l
Belize -88.2 17.5|1575 Vice-Reino da Nova Esp;1587 Vice-Reino da Nova Esp;1599 Vice-Reino da Nova Esp
Aberdeen -2.15 57.15|1575 Reino da Esc;1587 Reino da Esc;1599 Reino da Esc
Inverness -4.25 57.47|1575 Reino da Esc;1587 Reino da Esc;1599 Reino da Esc
Montmédy 5.37 49.52|1575 Países Baixos Esp;1587 Países Baixos Esp;1599 Países Baixos Esp
Ypres 2.88 50.85|1575 Países Baixos Esp;1587 Países Baixos Esp;1599 Países Baixos Esp
Orange 4.81 44.14|1575 Principado de Or;1587 Principado de Or;1599 Principado de Or
Varsóvia 21.01 52.23|1575 República das Du;1587 República das Du;1599 República das Du
Lviv 24.03 49.84|1575 República das Du;1587 República das Du;1599 República das Du
Vilnius 25.28 54.69|1575 República das Du;1587 República das Du;1599 República das Du
Kharkiv 36.23 49.99|1575 Czarado;1587 Czarado;1599 Czarado
Copenhague_45 12.53 55.67|1575 Dinamarca-N;1587 Dinamarca-N;1599 Dinamarca-N
Malmö 13.05 55.58|1575 Dinamarca-N;1587 Dinamarca-N;1599 Dinamarca-N
Trondheim 10.4 63.4|1575 Dinamarca-N;1587 Dinamarca-N;1599 Dinamarca-N
Lugoj 21.9 45.69|1575 Principado da Tran;1587 Principado da Tran;1599 Principado da Tran
Budapeste_45 19.04 47.5|1575 Império Oto;1587 Império Oto;1599 Império Oto
Bratislava_45 17.11 48.17|1575 Monarquia;1587 Monarquia;1599 Monarquia
Chita 113.5 52.05|1575 Transba;1587 Transba;1599 Transba
Mangalore 74.86 12.88|1575 Praças portuguesas do Can;1587 Praças portuguesas do Can;1599 Praças portuguesas do Can
Nagapattinam 79.83 10.77|1575 Nagapattinam;1587 Nagapattinam;1599 Nagapattinam
Ha_Tinh 105.88 18.34|1575 Đại Việt (d;1587 Đại Việt (d;1599 Đại Việt (d
Nha_Trang 109.17 12.25|1575 Champa (K;1587 Champa (K;1599 Champa (K
Cidade_do_Cabo 18.45 -33.95|1575 Povos cois;1587 Povos cois;1599 Povos cois
Kingston_Jamaica -76.8 18.02|1575 Jamaica (Es;1587 Jamaica (Es;1599 Jamaica (Es
Paramaribo -55.2 5.82|1575 Povos da Gui;1587 Povos da Gui;1599 Povos da Gui
Erie_PA -80.08 42.1|1575 Eries;1587 Eries;1599 Eries
Melilla -2.945 35.285|1575 Espanha;1587 Espanha;1599 Espanha
Philippeville 4.54 50.2|1575 Países Baixos Esp;1587 Países Baixos Esp;1599 Países Baixos Esp
Mariembourg 4.52 50.1|1575 Países Baixos Esp;1587 Países Baixos Esp;1599 Países Baixos Esp
Minsk 27.57 53.9|1575 República das D;1587 República das D;1599 República das D
Nerchinsk 116.55 51.98|1575 Transbai;1587 Transbai;1599 Transbai
Caiena -52.33 4.92|1575 Povos da Gui;1587 Povos da Gui;1599 Povos da Gui
Mortara 8.74 45.25|1575 Espanha;1587 Espanha;1599 Espanha
Perth -3.43 56.4|1575 Reino da Esc;1587 Reino da Esc;1599 Reino da Esc
Saint-Louis -16.5 16.03|1575 Povos e che;1587 Povos e che;1599 Povos e che
Budapeste 19.04 47.5|1575 Império Oto;1587 Império Oto;1599 Império Oto
Debrecen 21.63 47.53|1575 Principado da Trans;1587 Principado da Trans;1599 Principado da Trans
Komárno 18.13 47.76|1575 Monarquia;1587 Monarquia;1599 Monarquia
Belgrado 20.46 44.8|1575 Império Oto;1587 Império Oto;1599 Império Oto
Skradin 15.93 43.82|1575 Império Oto;1587 Império Oto;1599 Império Oto
Zadar 15.23 44.12|1575 República de V;1587 República de V;1599 República de V
Heraclião 25.13 35.33|1575 República de V;1587 República de V;1599 República de V
Chania 24.02 35.5|1575 Império Oto;1587 Império Oto;1599 Império Oto
Dinant 4.92 50.255|1575 Principado-Bispado de L;1587 Principado-Bispado de L;1599 Principado-Bispado de L
Besançon 6.02 47.24|1575 Franco-Condado (Esp;1587 Franco-Condado (Esp;1599 Franco-Condado (Esp
Estrasburgo 7.75 48.58|1575 Cidade Livre;1587 Cidade Livre;1599 Cidade Livre
Zweibrücken 7.36 49.25|1575 Ducado do Pal;1587 Ducado do Pal;1599 Ducado do Pal
Halle 11.97 51.48|1575 Arcebispado;1587 Arcebispado;1599 Arcebispado
Brunsvique 10.52 52.27|1575 Cidade de B;1587 Cidade de B;1599 Cidade de B
Oldenburg 8.21 53.14|1575 Condado de Old;1587 Condado de Old;1599 Condado de Old
Weimar 11.33 50.98|1575 Ducado de Saxe-Wei;1587 Ducado de Saxe-Wei;1599 Ducado de Saxe-Wei
Neuburg 11.18 48.73|1575 Ducado do Palatinado-Neu;1587 Ducado do Palatinado-Neu;1599 Ducado do Palatinado-Neu
Khotyn 26.49 48.51|1575 Principado da Mol;1587 Principado da Mol;1599 Principado da Mol
Hualien 121.55 23.98|1575 Povos indígenas de T;1587 Povos indígenas de T;1599 Povos indígenas de T
Kashgar 75.99 39.47|1575 Canato de Y;1587 Canato de Y;1599 Canato de Y
Hami 93.5 42.8|1575 Canato de Y;1587 Canato de Y;1599 Canato de Y
Chittagong 91.83 22.35|1575 Reino de Mrauk;1587 Reino de Mrauk;1599 Reino de Mrauk
Mumbai 72.88 19.07|1575 Província do Norte;1587 Província do Norte;1599 Província do Norte
Cochim 76.26 9.95|1575 Praças port;1587 Praças port;1599 Praças port
Quilon 76.6 8.9|1575 Praças port;1587 Praças port;1599 Praças port
Thanjavur 79.13 10.79|1575 Reino de Thanjavur (nai;1587 Reino de Thanjavur (nai;1599 Reino de Thanjavur (nai
Hofuf 49.58 25.38|1575 Império Oto;1587 Império Oto;1599 Império Oto
Banten 106.15 -6.12|1575 Sultanato de Ban;1587 Sultanato de Ban;1599 Sultanato de Ban
Padang 100.4 -0.93|1575 Sultanato de Ac;1587 Sultanato de Ac;1599 Sultanato de Ac
Guam 144.79 13.45|1575 Guam (c;1587 Guam (c;1599 Guam (c
Filadélfia -75.17 39.98|1575 Lenapes;1587 Lenapes;1599 Lenapes
Colônia_do_Sacramento -57.75 -34.42|1575 Vice-Reino do P;1587 Vice-Reino do P;1599 Vice-Reino do P
Cafayate -65.98 -26.07|1575 Vales;1587 Vales;1599 Vales
Ayawaso -0.28 5.68|1575 Reino de Acra;1587 Reino de Acra;1599 Reino de Acra
Pungo_Andongo 15.58 -9.67|1575 Reino do Nd;1587 Reino do Nd;1599 Reino do Nd
Bulawayo 28.58 -20.15|1575 Reino de Butua;1587 Reino de Butua;1599 Reino de Butua
Pristina 21.17 42.66|1575 Império Otomano;1587 Império Otomano;1599 Império Otomano
Podgorica 19.26 42.44|1575 Império Otomano;1587 Império Otomano;1599 Império Otomano
Bratislava_44 17.11 48.15|1575 Monarquia;1587 Monarquia;1599 Monarquia
São_Tomé_de_Meliapor 80.25 13.02|1575 São Tomé de Meliapor (Portugal;1587 São Tomé de Meliapor (Portugal;1599 São Tomé de Meliapor (Portugal
Timișoara 21.23 45.75|1575 Império Oto;1587 Império Oto;1599 Império Oto
Sarajevo 18.41 43.86|1575 Império Oto;1587 Império Oto;1599 Império Oto
Zagreb 15.98 45.81|1575 Monarquia;1587 Monarquia;1599 Monarquia
Mostar 17.81 43.34|1575 Império Oto;1587 Império Oto;1599 Império Oto
Split 16.45 43.52|1575 República de Ven;1587 República de Ven;1599 República de Ven
Dubrovnik 18.1 42.65|1575 República de Rag;1587 República de Rag;1599 República de Rag
Lefkada 20.7 38.75|1575 Império Oto;1587 Império Oto;1599 Império Oto
Corfu 19.9 39.6|1575 República de Ven;1587 República de Ven;1599 República de Ven
Tessalônica 22.95 40.65|1575 Império Oto;1587 Império Oto;1599 Império Oto
Iași 27.59 47.16|1575 Principado da Mol;1587 Principado da Mol;1599 Principado da Mol
Bucareste 26.1 44.43|1575 Principado da Val;1587 Principado da Val;1599 Principado da Val
Abakan 91.4 53.7|1575 Quirguizes;1587 Quirguizes;1599 Quirguizes
Urga 106.9 47.92|1575 Mongóis;1587 Mongóis;1599 Mongóis
Luxemburgo 6.13 49.61|1575 Países Baixos Esp;1587 Países Baixos Esp;1599 Países Baixos Esp
Milão 9.19 45.46|1575 Espanha;1587 Espanha;1599 Espanha
Gênova 8.93 44.41|1575 República de Gên;1587 República de Gên;1599 República de Gên
Madri -3.7 40.42|1575 Espanha;1587 Espanha;1599 Espanha
Orã -0.64 35.7|1575 Orã;1587 Orã;1599 Orã
Isfahan 51.67 32.65|1575 Pérsia;1587 Pérsia;1599 Pérsia
Délhi 77.2 28.65|1575 Império Mog;1587 Império Mog;1599 Império Mog
Goa 73.9 15.5|1575 Goa;1587 Goa;1599 Goa
Saigon 106.7 10.78|1575 Reino do Camb;1587 Reino do Camb;1599 Reino do Camb
Nojpetén -89.89 16.93|1575 Reino Itzá;1587 Reino Itzá;1599 Reino Itzá
Cidade_do_México -99.13 19.43|1575 Vice-Reino da Nova;1587 Vice-Reino da Nova;1599 Vice-Reino da Nova
Havana -82.38 23.13|1575 Cuba/Capitania;1587 Cuba/Capitania;1599 Cuba/Capitania
Lima -77.03 -12.05|1575 Vice-Reino do Pe;1587 Vice-Reino do Pe;1599 Vice-Reino do Pe
Santiago -70.65 -33.45|1575 Capitania-Geral do Ch;1587 Capitania-Geral do Ch;1599 Capitania-Geral do Ch
Hotin 26.49 48.51|1575 Principado da Moldávia;1587 Principado da Moldávia;1599 Principado da Moldávia
Buda 19.04 47.5|1575 Império Oto;1587 Império Oto;1599 Império Oto
Lêucade 20.7 38.83|1575 Império Oto;1587 Império Oto;1599 Império Oto
Machilipatnam 81.14 16.19|1575 Sultanato de Gol;1587 Sultanato de Gol;1599 Sultanato de Gol
Hyderabad_Decão 78.47 17.38|1575 Sultanato de Gol;1587 Sultanato de Gol;1599 Sultanato de Gol
Petropavlovsk-Kamchatski 158.65 53.02|1575 Itelmenes;1587 Itelmenes;1599 Itelmenes
Bencoolen 102.26 -3.8|1575 Sumatra;1587 Sumatra;1599 Sumatra
Lexington -84.5 38.04|1575 Vale do Ohio;1587 Vale do Ohio;1599 Vale do Ohio
Columbus -83.0 39.96|1575 Vale do Ohio;1587 Vale do Ohio;1599 Vale do Ohio
Alessandria 8.61 44.91|1575 Espanha;1587 Espanha;1599 Espanha
Barcelonnette 6.65 44.39|1575 Ducado de Sab;1587 Ducado de Sab;1599 Ducado de Sab
Finale 8.34 44.17|1575 Espanha;1587 Espanha;1599 Espanha
Cagliari 9.11 39.22|1575 Espanha;1587 Espanha;1599 Espanha
Palermo 13.36 38.12|1575 Espanha;1587 Espanha;1599 Espanha
Merano 11.16 46.67|1575 Monarquia;1587 Monarquia;1599 Monarquia
Liège 5.57 50.64|1575 Principado-Bispado de Liège;1587 Principado-Bispado de Liège;1599 Principado-Bispado de Liège
Celle 10.08 52.62|1575 Principado de Lun;1587 Principado de Lun;1599 Principado de Lun
Kiel 10.13 54.32|1575 Ducado de Hol;1587 Ducado de Hol;1599 Ducado de Hol
Quedlinburg 11.15 51.79|1575 Estados men;1587 Estados men;1599 Estados men
Nordhausen 10.79 51.5|1575 Estados men;1587 Estados men;1599 Estados men
Neuchâtel 6.93 47.0|1575 Principado de Neu;1587 Principado de Neu;1599 Principado de Neu
Mahón 4.26 39.88|1575 Espanha;1587 Espanha;1599 Espanha
Trípoli 13.18 32.88|1575 Tripolitânia ot;1587 Tripolitânia ot;1599 Tripolitânia ot
Vyborg 28.73 60.71|1575 Suécia;1587 Suécia;1599 Suécia
Turku 22.27 60.45|1575 Suécia;1587 Suécia;1599 Suécia
Estocolmo 18.07 59.33|1575 Suécia;1587 Suécia;1599 Suécia
Jodhpur 73.02 26.29|1575 Império Mog;1587 Império Mog;1599 Império Mog
Luang_Prabang 102.14 19.89|1575 Reino de Lan;1587 Reino de Lan;1599 Reino de Lan
Paramushir 155.8 50.35|1575 Ainus;1587 Ainus;1599 Ainus
Simushir 152.0 47.0|1575 Ainus;1587 Ainus;1599 Ainus
Kunashir 145.9 44.15|1575 Ainus;1587 Ainus;1599 Ainus
Novara 8.62 45.45|1575 Espanha;1587 Espanha;1599 Espanha
Vigevano 8.86 45.32|1575 Espanha;1587 Espanha;1599 Espanha
Sassari 8.56 40.73|1575 Espanha;1587 Espanha;1599 Espanha
Bari 16.87 41.1|1575 Espanha;1587 Espanha;1599 Espanha
Orbetello 11.21 42.46|1575 Espanha;1587 Espanha;1599 Espanha
Helsinque 24.94 60.17|1575 Suécia;1587 Suécia;1599 Suécia
Savonlinna 28.88 61.87|1575 Suécia;1587 Suécia;1599 Suécia
Kythira 23.0 36.2|1575 República de Ven;1587 República de Ven;1599 República de Ven
Ramanathapuram 78.83 9.37|1575 Reino de Mad;1587 Reino de Mad;1599 Reino de Mad
Nassau -77.35 25.06|1575 Bahamas;1587 Bahamas;1599 Bahamas
Farrukhabad 79.58 27.40|1575 Império Mog;1587 Império Mog;1599 Império Mog
Ha_Tien 104.49 10.38|1575 Reino do Cam;1587 Reino do Cam;1599 Reino do Cam
Champasak 105.87 14.89|1575 Reino de Lan;1587 Reino de Lan;1599 Reino de Lan
Anadyr 177.0 64.8|1575 Chukotka;1587 Chukotka;1599 Chukotka
Barnaul 83.77 53.35|1575 Altai;1587 Altai;1599 Altai
Iqaluit -68.52 63.75|1575 Inuítes;1587 Inuítes;1599 Inuítes
Kuujjuaq -68.4 58.1|1575 Innus;1587 Innus;1599 Innus
Parma 10.33 44.8|1575 Ducado de Parma (Far;1587 Ducado de Parma (Far;1599 Ducado de Parma (Far
Bastia 9.45 42.7|1575 República de Gên;1587 República de Gên;1599 República de Gên
Corte 9.15 42.31|1575 República de Gên;1587 República de Gên;1599 República de Gên
Hanau 8.92 50.13|1575 Condado de Han;1587 Condado de Han;1599 Condado de Han
Kazan 49.12 55.79|1575 Czarado;1587 Czarado;1599 Czarado
Kragujevac 20.92 44.02|1575 Império Oto;1587 Império Oto;1599 Império Oto
Craiova 23.8 44.32|1575 Principado da Val;1587 Principado da Val;1599 Principado da Val
Imotski 17.21 43.45|1575 Império Oto;1587 Império Oto;1599 Império Oto
San_Sebastián -1.98 43.32|1575 Reino da Esp/Espanha;1587 Reino da Esp/Espanha;1599 Reino da Esp/Espanha
Nikopol 34.4 47.57|1575 Sich;1587 Sich;1599 Sich
Rasht 49.58 37.28|1575 Pérsia;1587 Pérsia;1599 Pérsia
Shiraz 52.54 29.6|1575 Pérsia;1587 Pérsia;1599 Pérsia
Teerã 51.40 35.69|1575 Pérsia;1587 Pérsia;1599 Pérsia
Kerman 57.08 30.28|1575 Pérsia;1587 Pérsia;1599 Pérsia
Gorgan 54.44 36.84|1575 Pérsia;1587 Pérsia;1599 Pérsia
Patna 85.14 25.6|1575 Império Mog;1587 Império Mog;1599 Império Mog
Lucknow 80.95 26.85|1575 Império Mog;1587 Império Mog;1599 Império Mog
Benares 82.97 25.32|1575 Império Mog;1587 Império Mog;1599 Império Mog
Bharatpur 77.49 27.22|1575 Império Mog;1587 Império Mog;1599 Império Mog
Surat 72.83 21.2|1575 Império Mog;1587 Império Mog;1599 Império Mog
Bharuch 72.99 21.7|1575 Império Mog;1587 Império Mog;1599 Império Mog
Trivandrum 76.94 8.52|1575 Reino de Ven;1587 Reino de Ven;1599 Reino de Ven
Sambalpur 83.97 21.47|1575 Reino de Sam;1587 Reino de Sam;1599 Reino de Sam
Balangir 83.49 20.72|1575 Reino de Sam;1587 Reino de Sam;1599 Reino de Sam
Bhawanipatna 83.16 19.91|1575 Reino de Kal;1587 Reino de Kal;1599 Reino de Kal
Petropavl 69.15 54.0|1575 Canato Caz/Czar;1587 Canato Caz/Czar;1599 Canato Caz/Czar
Aktobe 57.2 50.28|1575 Canato Caz;1587 Canato Caz;1599 Canato Caz
Siak 102.05 0.8|1575 Sultanato de Joh;1587 Sultanato de Joh;1599 Sultanato de Joh
Vĩnh_Long 105.97 10.25|1575 Reino do Cam;1587 Reino do Cam;1599 Reino do Cam
Cần_Thơ 105.78 10.04|1575 Reino do Cam;1587 Reino do Cam;1599 Reino do Cam
Ouidah 2.09 6.4|1575 Reino de Uid;1587 Reino de Uid;1599 Reino de Uid
Allada 2.15 6.66|1575 Reino de All;1587 Reino de All;1599 Reino de All
Nsawam -0.35 5.81|1575 Reino de Akw;1587 Reino de Akw;1599 Reino de Akw
Labé -12.28 11.32|1575 Povos;1587 Povos;1599 Povos
Tiberíades 35.53 32.79|1575 Império Oto;1587 Império Oto;1599 Império Oto
Riad 46.72 24.63|1575 Tribos;1587 Tribos;1599 Tribos
Savannah -81.09 32.08|1575 Nação Creek;1587 Nação Creek;1599 Nação Creek
Natchez -91.4 31.56|1575 Natchez;1587 Natchez;1599 Natchez
Pensacola -87.2 30.42|1575 Fl/Vice-Reino da Nova;1587 Fl/Vice-Reino da Nova;1599 Fl/Vice-Reino da Nova
Bogotá -74.08 4.61|1575 Vice-Reino do Peru;1587 Vice-Reino do Peru;1599 Vice-Reino do Peru
Caracas -66.9 10.48|1575 Províncias da V;1587 Províncias da V;1599 Províncias da V
Assunção -57.6 -25.3|1575 Vice-Reino do Peru;1587 Vice-Reino do Peru;1599 Vice-Reino do Peru
Rosário -60.65 -32.95|1575 Vice-Reino do Peru;1587 Vice-Reino do Peru;1599 Vice-Reino do Peru
Vila_Boa_de_Goiás -50.14 -15.93|1575 Povos;1587 Povos;1599 Povos
Nuuk -51.74 64.18|1575 Groenlândia (in;1587 Groenlândia (in;1599 Groenlândia (in
Rajpipla 73.5 21.87|1575 Império Mog;1587 Império Mog;1599 Império Mog
Brod 18.0 45.1|1575 Império Oto/Monarquia;1587 Império Oto/Monarquia;1599 Império Oto/Monarquia
Orenburg 55.1 51.77|1575 Czarado;1587 Czarado;1599 Czarado
Swellendam 20.44 -34.02|1575 Povos coi;1587 Povos coi;1599 Povos coi
Varanasi 83.0 25.32|1575 Império Mog;1587 Império Mog;1599 Império Mog
Dresden 13.74 51.05|1575 Eleitorado da Sax;1587 Eleitorado da Sax;1599 Eleitorado da Sax
Bakhchysarai 33.86 44.75|1575 Canato da Crim;1587 Canato da Crim;1599 Canato da Crim
Merv 61.83 37.6|1575 Pérsia/Tribos;1587 Pérsia/Tribos;1599 Pérsia/Tribos
Lahore 74.34 31.55|1575 Império Mog;1587 Império Mog;1599 Império Mog
Multan 71.47 30.2|1575 Império Mog;1587 Império Mog;1599 Império Mog
Bahawalpur 71.68 29.4|1575 Império Mog;1587 Império Mog;1599 Império Mog
Delhi 77.21 28.65|1575 Império Mog;1587 Império Mog;1599 Império Mog
Agra 78.02 27.18|1575 Império Mog;1587 Império Mog;1599 Império Mog
Jaipur 75.79 26.91|1575 Reinos rajputes (vas;1587 Reinos rajputes (vas;1599 Reinos rajputes (vas
Ujjain 75.77 23.18|1575 Império Mog/Confederação Mar;1587 Império Mog/Confederação Mar;1599 Império Mog/Confederação Mar
Thane 72.97 19.2|1575 Província do N;1587 Província do N;1599 Província do N
Bassein 72.83 19.37|1575 Província do N;1587 Província do N;1599 Província do N
Nagpur 79.09 21.15|1575 Reino de Deo;1587 Reino de Deo;1599 Reino de Deo
Madurai 78.12 9.92|1575 Reino de Mad;1587 Reino de Mad;1599 Reino de Mad
Kottayam 76.52 9.59|1575 Principados do c;1587 Principados do c;1599 Principados do c
Tiruchirappalli 78.7 10.8|1575 Reino de Mad;1587 Reino de Mad;1599 Reino de Mad
Bareilly 79.42 28.36|1575 Império Mog;1587 Império Mog;1599 Império Mog
Karikal 79.83 10.92|1575 Reino de Than;1587 Reino de Than;1599 Reino de Than
Katmandu 85.32 27.71|1575 Reinos Malla;1587 Reinos Malla;1599 Reinos Malla
Kirkuk 44.39 35.47|1575 Império Oto;1587 Império Oto;1599 Império Oto
Ras_al-Khaimah 55.96 25.78|1575 Xeicados;1587 Xeicados;1599 Xeicados
Acre 35.08 32.93|1575 Império Oto;1587 Império Oto;1599 Império Oto
Haifa 34.99 32.82|1575 Império Oto;1587 Império Oto;1599 Império Oto
Cairo 31.24 30.04|1575 Egito/Império Oto;1587 Egito/Império Oto;1599 Egito/Império Oto
Girga 31.89 26.34|1575 Egito/Império Oto;1587 Egito/Império Oto;1599 Egito/Império Oto
Bucara 64.42 39.77|1575 Canato de Buk;1587 Canato de Buk;1599 Canato de Buk
Kyzylorda 65.5 44.85|1575 Baixo Syr;1587 Baixo Syr;1599 Baixo Syr
Kuala_Selangor 101.28 3.33|1575 Sultanato de Joh;1587 Sultanato de Joh;1599 Sultanato de Joh
Serang 106.15 -6.15|1575 Sultanato de Ban;1587 Sultanato de Ban;1599 Sultanato de Ban
Kyebi -0.55 6.17|1575 Estados ak;1587 Estados ak;1599 Estados ak
Rio_Grande -52.1 -32.03|1575 Povos/Charrua/Minuano;1587 Povos/Charrua/Minuano;1599 Povos/Charrua/Minuano
Santo_Ângelo -54.26 -28.3|1575 Vice-Reino do Peru/Missões;1587 Vice-Reino do Peru/Missões;1599 Vice-Reino do Peru/Missões
Roatán -86.53 16.33|1575 Capitania-Geral da Gua;1587 Capitania-Geral da Gua;1599 Capitania-Geral da Gua
Nioro -9.59 15.23|1575 Povos/Tribos;1587 Povos/Tribos;1599 Povos/Tribos
Porto_Alegre -51.23 -30.03|1575 Povos;1587 Povos;1599 Povos
Rampur 79.03 28.81|1575 Império Mog;1587 Império Mog;1599 Império Mog
Baikonur 63.38 45.98|1575 Baixo Syr;1587 Baixo Syr;1599 Baixo Syr
Rivera -55.55 -30.9|1575 Vice-Reino do Peru/Povos;1587 Vice-Reino do Peru/Povos;1599 Vice-Reino do Peru/Povos
Masoller -55.19 -31.16|1575 Vice-Reino do Peru;1587 Vice-Reino do Peru;1599 Vice-Reino do Peru
Encarnação -55.87 -27.3|1575 Vice-Reino do Peru;1587 Vice-Reino do Peru;1599 Vice-Reino do Peru
Patiala 76.39 30.34|1575 Império Mog;1587 Império Mog;1599 Império Mog
Mysore 76.64 12.3|1575 Reino de Mys;1587 Reino de Mys;1599 Reino de Mys
Bednur 75.03 13.82|1575 Reino de Kel;1587 Reino de Kel;1599 Reino de Kel
Hetauda 85.03 27.43|1575 Reino de Makw;1587 Reino de Makw;1599 Reino de Makw
Gorkha 84.63 28.0|1575 Reino de Gor;1587 Reino de Gor;1599 Reino de Gor
Mrauk-U 93.2 20.59|1575 Reino de Mrauk;1587 Reino de Mrauk;1599 Reino de Mrauk
Syracuse -76.15 43.05|1575 Confederação Haud;1587 Confederação Haud;1599 Confederação Haud
Echota -84.2 35.5|1575 Nação Cher;1587 Nação Cher;1599 Nação Cher
St_Augustine -81.31 29.89|1575 Flórida (Esp;1587 Flórida (Esp;1599 Flórida (Esp
Victoria_SC 55.45 -4.62|1575 */-;1587 */-;1599 */-
Port_Stanley -59.79 -51.52|1575 */-/Ilhas Mal;1587 */-/Ilhas Mal;1599 */-/Ilhas Mal
Mulhouse 7.34 47.75|1575 República de Mulhouse;1587 República de Mulhouse;1599 República de Mulhouse
Veneza 12.33 45.44|1575 República de Ven;1587 República de Ven;1599 República de Ven
Florença 11.25 43.77|1575 Grão-Ducado da Toscana;1587 Grão-Ducado da Toscana;1599 Grão-Ducado da Toscana
Lucca 10.5 43.84|1575 República de Luc;1587 República de Luc;1599 República de Luc
Roma 12.48 41.89|1575 Estados Papais;1587 Estados Papais;1599 Estados Papais
La_Valletta 14.51 35.9|1575 Malta;1587 Malta;1599 Malta
Berna 7.45 46.95|1575 Antiga Conf;1587 Antiga Conf;1599 Antiga Conf
Genebra 6.14 46.2|1575 República de Gen;1587 República de Gen;1599 República de Gen
Salzburgo 13.04 47.8|1575 Principado-Arce;1587 Principado-Arce;1599 Principado-Arce
Münster 7.63 51.96|1575 Principado-Bispado de Mün;1587 Principado-Bispado de Mün;1599 Principado-Bispado de Mün
Stuttgart 9.18 48.78|1575 Ducado de Würt;1587 Ducado de Würt;1599 Ducado de Würt
Nuremberg 11.08 49.45|1575 Cidade Livre Imperial de Nur;1587 Cidade Livre Imperial de Nur;1599 Cidade Livre Imperial de Nur
Hamburgo 10.0 53.55|1575 Cidade Livre;1587 Cidade Livre;1599 Cidade Livre
Schwerin 11.41 53.63|1575 Ducado de Meck;1587 Ducado de Meck;1599 Ducado de Meck
Douglas -4.48 54.15|1575 Senhorio de Man;1587 Senhorio de Man;1599 Senhorio de Man
Cetinje 18.92 42.39|1575 Príncipe-Bispado de Mon;1587 Príncipe-Bispado de Mon;1599 Príncipe-Bispado de Mon
Kherson 32.61 46.64|1575 Canato da Cri/Sich/Império Oto;1587 Canato da Cri/Sich/Império Oto;1599 Canato da Cri/Sich/Império Oto
Istambul 28.98 41.01|1575 Império Oto;1587 Império Oto;1599 Império Oto
Melitopol 35.37 46.85|1575 Canato da Cri;1587 Canato da Cri;1599 Canato da Cri
Kutaisi 42.7 42.25|1575 Reino de Ime;1587 Reino de Ime;1599 Reino de Ime
Damasco 36.29 33.51|1575 Império Oto;1587 Império Oto;1599 Império Oto
Jerusalém 35.23 31.78|1575 Império Oto;1587 Império Oto;1599 Império Oto
Meca 39.82 21.42|1575 Xerifado de Meca;1587 Xerifado de Meca;1599 Xerifado de Meca
Leh 77.58 34.16|1575 Reino de Lad;1587 Reino de Lad;1599 Reino de Lad
Bhuj 69.67 23.25|1575 Reino de Kut;1587 Reino de Kut;1599 Reino de Kut
Ranchi 85.33 23.36|1575 Chefias;1587 Chefias;1599 Chefias
Jabalpur 79.95 23.17|1575 Reino de Gar;1587 Reino de Gar;1599 Reino de Gar
Jagdalpur 82.02 19.08|1575 Reino de Bas;1587 Reino de Bas;1599 Reino de Bas
Chitradurga 76.4 14.23|1575 Chitra;1587 Chitra;1599 Chitra
Jumla 82.18 29.27|1575 Reinos Bai;1587 Reinos Bai;1599 Reinos Bai
Almora 79.66 29.6|1575 Reino de Kum;1587 Reino de Kum;1599 Reino de Kum
Imphal 93.94 24.81|1575 Reino de Man;1587 Reino de Man;1599 Reino de Man
Bangcoc 100.5 13.75|1575 Reino de Ayu;1587 Reino de Ayu;1599 Reino de Ayu
Patani 101.27 6.87|1575 Reino de Ayu/Sultanato de Pat;1587 Reino de Ayu/Sultanato de Pat;1599 Reino de Ayu/Sultanato de Pat
Phnom_Penh 104.92 11.56|1575 Reino do Cam;1587 Reino do Cam;1599 Reino do Cam
Penang 100.33 5.41|1575 Kedah;1587 Kedah;1599 Kedah
Banyuwangi 114.37 -8.22|1575 Reino de Bla;1587 Reino de Bla;1599 Reino de Bla
Cebu 123.89 10.3|1575 Filipinas;1587 Filipinas;1599 Filipinas
Jolo 121.0 6.05|1575 Sultanato de Sulu;1587 Sultanato de Sulu;1599 Sultanato de Sulu
Macau 113.55 22.2|1575 Macau;1587 Macau;1599 Macau
Naha 127.68 26.21|1575 Reino de Ry/Reino das Ry/Ryukyu;1587 Reino de Ry/Reino das Ry/Ryukyu;1599 Reino de Ry/Reino das Ry/Ryukyu
Argel 3.06 36.75|1575 Regência;1587 Regência;1599 Regência
El_Jadida -8.5 33.25|1575 Mazagão;1587 Mazagão;1599 Mazagão
Túnis 10.17 36.8|1575 Beilhique;1587 Beilhique;1599 Beilhique
Murzuq 13.92 25.92|1575 Fezzan;1587 Fezzan;1599 Fezzan
Sennar 33.57 13.55|1575 Sultanato Funje;1587 Sultanato Funje;1599 Sultanato Funje
El_Obeid 30.22 13.18|1575 Sultanato Fun;1587 Sultanato Fun;1599 Sultanato Fun
Gondar 37.46 12.6|1575 Abissínia;1587 Abissínia;1599 Abissínia
Kilwa 39.51 -8.96|1575 Sultanato de Kil;1587 Sultanato de Kil;1599 Sultanato de Kil
Quelimane 36.89 -17.88|1575 Moçambique/África Oriental Port;1587 Moçambique/África Oriental Port;1599 Moçambique/África Oriental Port
Oió 3.93 7.85|1575 Império de Oió;1587 Império de Oió;1599 Império de Oió
Kano 8.52 12.0|1575 Estados hau;1587 Estados hau;1599 Estados hau
Graaff-Reinet 24.53 -32.25|1575 Povos/Khoi/San;1587 Povos/Khoi/San;1599 Povos/Khoi/San
Antananarivo 47.52 -18.91|1575 Reino/Reinos de Ime;1587 Reino/Reinos de Ime;1599 Reino/Reinos de Ime
Chattanooga -85.31 35.05|1575 Reserva/Nação Che;1587 Reserva/Nação Che;1599 Reserva/Nação Che
Montgomery -86.3 32.38|1575 Reserva/Nação Creek;1587 Reserva/Nação Creek;1599 Reserva/Nação Creek
San_Francisco -122.42 37.77|1575 */-;1587 */-;1599 */-
San_Diego -117.16 32.72|1575 */-;1587 */-;1599 */-
Guatemala -90.51 14.63|1575 Capitania-Geral da Gua;1587 Capitania-Geral da Gua;1599 Capitania-Geral da Gua
Kingston -76.79 17.97|1575 Jamaica/Índias Ocid;1587 Jamaica/Índias Ocid;1599 Jamaica/Índias Ocid
Santo_Domingo -69.9 18.48|1575 Santo Domingo (E;1587 Santo Domingo (E;1599 Santo Domingo (E
Cusco -71.98 -13.52|1575 Vice-Reino do Peru;1587 Vice-Reino do Peru;1599 Vice-Reino do Peru
La_Paz -68.15 -16.5|1575 Vice-Reino do Peru;1587 Vice-Reino do Peru;1599 Vice-Reino do Peru
Potosí -65.75 -19.58|1575 Vice-Reino do Peru;1587 Vice-Reino do Peru;1599 Vice-Reino do Peru
Mendoza -68.84 -32.89|1575 Capitania-Geral do Ch;1587 Capitania-Geral do Ch;1599 Capitania-Geral do Ch
Temuco -72.6 -38.74|1575 Wallmapu;1587 Wallmapu;1599 Wallmapu
Rio_de_Janeiro -43.2 -22.9|1575 Estado do Bra;1587 Estado do Bra;1599 Estado do Bra
Sydney 151.21 -33.87|1575 Povos;1587 Povos;1599 Povos
Alice_Springs 133.88 -23.7|1575 Arrernte;1587 Arrernte;1599 Arrernte
Auckland 174.76 -36.85|1575 Nova Zel;1587 Nova Zel;1599 Nova Zel
Honolulu -157.86 21.31|1575 Reino/Reinos/Ilhas Hav;1587 Reino/Reinos/Ilhas Hav;1599 Reino/Reinos/Ilhas Hav
Papeete -149.57 -17.54|1575 Taiti/Reino/Povos;1587 Taiti/Reino/Povos;1599 Taiti/Reino/Povos'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in re.split(r';(?! )',r):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q in('-','*None') if x in('*','-') else q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
