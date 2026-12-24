"""Prova do bloco 1550-1574: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades50.py [b50-formas.json]"""
import json,re,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b50-formas.json')); S=[s for s in S if s['y0']<=1885]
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
T='''Tartu 26.72 58.38|1550 Bispado de Dor;1557 Bispado de Dor;1558 Livônia (ocup;1574 Livônia (ocup
Cēsis 25.27 57.31|1550 Livônia (Ordem;1560 Livônia (Ordem;1561 Grão-Ducado da Lit;1568 Grão-Ducado da Lit;1569 República das Duas
Riga 24.11 56.95|1550 Livônia (Ordem/Arcebispado de Riga;1561 Cidade Livre de Riga;1574 Cidade Livre de Riga
Tallinn 24.75 59.44|1550 Livônia (Ordem;1560 Livônia (Ordem;1561 Suécia;1574 Suécia
Narva 28.12 59.36|1557 Livônia (Ordem;1558 Livônia (ocup;1574 Livônia (ocup
Kuressaare 22.49 58.25|1550 Bispado de Ösel;1559 Bispado de Ösel;1560 Dinamarca;1574 Dinamarca
Haapsalu 23.54 58.94|1559 Bispado de Ösel;1560 Dinamarca;1563 Suécia
Jelgava 23.72 56.65|1550 Livônia (Ordem;1560 Livônia (Ordem;1561 Ducado da Curl
Vilnius 25.28 54.69|1550 Grão-Ducado da Lit;1568 Grão-Ducado da Lit;1569 República das Duas
Kiev 30.52 50.45|1550 Grão-Ducado da Lit;1568 Grão-Ducado da Lit;1569 República das Duas
Cracóvia 19.94 50.06|1550 Reino da Pol;1568 Reino da Pol;1569 República das Duas
Lviv 24.03 49.84|1550 Reino da Pol;1569 República das Duas
Polotsk 28.79 55.49|1550 Grão-Ducado da Lit;1562 Grão-Ducado da Lit;1563 Czarado;1574 Czarado
Smolensk 32.05 54.78|1550 Czarado;1574 Czarado
Kazan 49.12 55.79|1550 Canato de Caz;1551 Canato de Caz;1552 Czarado
Astracã 48.04 46.35|1550 Canato de Astrac;1555 Canato de Astrac;1556 Czarado
Ufa 55.97 54.74|1550 Bashk;1556 Bashk;1557 Czarado
Dithmarschen_Heide 9.1 54.2|1550 República de Dith;1558 República de Dith;1559 Ducado de Holstein-Gottorp
Küstrin 14.65 52.58|1550 Margraviato de Brandemburgo-K;1570 Margraviato de Brandemburgo-K;1571 Eleitorado de Brandemburgo
Kassel 9.48 51.31|1550 Landgraviato de Hesse;1566 Landgraviato de Hesse;1567 Landgraviato de Hesse-Kassel
Marburgo 8.77 50.8|1566 Landgraviato de Hesse;1567 Landgraviato de Hesse-Mar
Weimar 11.33 50.98|1550 Ducado da Sax;1571 Ducado da Sax;1572 Ducado de Saxe-W
Kulmbach 11.45 50.11|1550 Margraviato de Brandemburgo-Kulm;1556 Margraviato de Brandemburgo-Kulm;1557 Margraviato de Brandemburgo-Ans
Jever 7.9 53.57|1550 Senhorio de Jever;1574 Senhorio de Jever;1590 Condado de Old;1650 Condado de Old
Schwerin 11.41 53.63|1550 Ducado de Mecklemburgo;1554 Ducado de Mecklemburgo;1555 Ducado de Mecklemburgo
Metz 6.18 49.12|1550 Bispados de Metz;1551 Bispados de Metz;1552 Reino da Fra
Verdun 5.39 49.16|1551 Bispados de Metz;1552 Reino da Fra
Calais 1.86 50.95|1550 Pale de Cal;1557 Pale de Cal;1558 Reino da Fra
Saint-Quentin 3.29 49.85|1556 Reino da Fra;1557 Saint-Quentin;1558 Saint-Quentin;1559 Reino da Fra
Le_Havre 0.13 49.49|1561 Reino da Fra;1562 Le Havre;1563 Reino da Fra
Thionville 6.17 49.36|1557 Países Baixos Esp;1558 Thionville;1559 Países Baixos Esp
Bruxelas 4.35 50.85|1550 Países Baixos dos Hab;1554 Países Baixos dos Hab;1555 Países Baixos Esp;1574 Países Baixos Esp
Leiden 4.49 52.16|1571 Países Baixos Esp;1572 Holanda e Zel;1574 Holanda e Zel
Haarlem 4.64 52.38|1571 Países Baixos Esp;1572 Holanda e Zel;1573 Países Baixos Esp
Middelburg 3.61 51.5|1573 Países Baixos Esp;1574 Holanda e Zel
Chambéry 5.92 45.57|1550 Saboia (ocup;1558 Saboia (ocup;1559 Ducado de Sab
Turim 7.69 45.07|1550 Piemonte (ocup;1561 Piemonte (ocup;1562 Ducado de Sab
Pinerolo 7.33 44.88|1550 Piemonte (ocup;1573 Piemonte (ocup;1574 Ducado de Sab
Gex 6.06 46.33|1550 Antiga Conf;1566 Antiga Conf;1567 Ducado de Sab
Thonon 6.48 46.37|1550 Antiga Conf;1566 Antiga Conf;1567 Ducado de Sab
Siena 11.33 43.32|1550 República de Siena;1554 República de Siena;1555 Siena (ocup;1556 Siena (ocup;1557 Ducado de Flo
Montalcino 11.49 43.06|1550 República de Siena;1558 República de Siena;1559 Ducado de Flo
Florença 11.26 43.77|1550 Ducado de Flo;1568 Ducado de Flo;1569 Grão-Ducado da Tos
Piacenza 9.69 45.05|1550 Piacenza (ocup;1555 Piacenza (ocup;1556 Ducado de Parma
Bastia 9.45 42.7|1552 República de Gên;1559 República de Gên
Ajaccio 8.74 41.93|1552 República de Gên;1553 Córsega (ocup;1558 Córsega (ocup;1559 República de Gên
Nicósia 33.36 35.17|1550 Reino de Chipre;1569 Reino de Chipre;1570 Império Otomano
Famagusta 33.94 35.12|1569 Reino de Chipre;1570 Reino de Chipre;1571 Império Otomano
Quios 26.1 38.37|1550 Quios;1565 Quios;1566 Império Otomano
Naxos 25.45 37.07|1550 Ducado de Naxos;1565 Ducado de Naxos;1566 Império Otomano
Ulcinj 19.21 41.93|1550 República de Ven;1570 República de Ven;1571 Império Otomano
Buda 19.04 47.5|1550 Império Otomano;1574 Império Otomano
Bratislava 17.11 48.15|1550 Monarquia de Hab;1574 Monarquia de Hab
Timișoara 21.23 45.75|1551 Transilvânia (gov/Monarquia de Hab;1552 Império Otomano;1574 Império Otomano
Szigetvár 17.8 46.05|1550 Monarquia de Hab;1565 Monarquia de Hab;1566 Império Otomano
Gyula 21.28 46.65|1565 Monarquia de Hab;1566 Império Otomano
Cluj 23.6 46.77|1550 Reino da Hungria O;1551 Monarquia de Habsburgo;1555 Monarquia de Habsburgo;1556 Reino da Hungria O;1569 Reino da Hungria O;1570 Principado da Trans
Gotemburgo_Älvsborg 11.9 57.69|1562 Suécia;1563 Älvsborg;1570 Älvsborg;1571 Suécia
Varberg 12.25 57.11|1564 Dinamarca;1565 Varberg;1568 Varberg;1569 Dinamarca
Lisboa -9.14 38.71|1550 Reino de Portugal;1574 Reino de Portugal
Saná 44.2 15.35|1550 Império Otomano;1566 Império Otomano;1567 Imamato zaid;1568 Imamato zaid;1569 Império Otomano
Zabid 43.32 14.2|1550 Império Otomano;1568 Império Otomano;1574 Império Otomano
Massawa 39.45 15.61|1556 Abissínia;1557 Império Otomano
Bagdá 44.37 33.31|1550 Império Otomano;1574 Império Otomano
Tabriz 46.29 38.08|1550 Pérsia;1574 Pérsia
Tbilisi 44.8 41.72|1550 Reinos de Kartli e Kakheti;1554 Reinos de Kartli e Kakheti;1555 Reinos de Kartli e Kakheti (vassalos da P
Shaki 47.17 41.2|1550 Canato de Shaki;1551 Pérsia
Kandahar 65.7 31.62|1550 Cabul e Kan;1554 Cabul e Kan;1555 Império Mogol;1557 Império Mogol;1558 Pérsia
Cabul 69.17 34.53|1550 Cabul e Kan;1554 Cabul e Kan;1555 Império Mogol;1560 Império Mogol;1561 Reino de Cabul
Délhi 77.21 28.65|1550 Império Suri;1554 Império Suri;1555 Império Mogol;1574 Império Mogol
Lahore 74.34 31.55|1550 Império Suri;1555 Império Mogol
Mandu 75.4 22.36|1554 Império Suri;1555 Sultanato de Malwa;1561 Sultanato de Malwa;1562 Império Mogol
Ahmedabad 72.58 23.02|1550 Sultanato de Guz;1571 Sultanato de Guz;1573 Império Mogol
Patna 85.14 25.6|1550 Império Suri;1557 Bihar;1563 Bihar;1573 Sultanato de Bengala;1574 Império Mogol
Dhaka 90.41 23.81|1550 Império Suri;1564 Sultanato de Bengala (dinastia K;1574 Sultanato de Bengala (dinastia K
Cuttack 85.88 20.46|1550 Reino de Orissa;1567 Reino de Orissa;1568 Sultanato de Bengala;1574 Sultanato de Bengala
Hampi 76.46 15.33|1550 Império de Vij;1564 Império de Vij
Madurai 78.12 9.93|1550 Império de Vij;1564 Império de Vij;1565 Reino de Madurai
Goa 73.83 15.5|1550 Goa (Índia;1574 Goa (Índia
Damão 72.83 20.41|1558 Sultanato de Guz;1559 Damão e;1574 Damão e;1700 Damão e
Colombo 79.86 6.93|1550 Reino de Kotte/Ceilão;1574 Reino de Kotte/Ceilão/Colombo
Kotte 79.9 6.89|1550 Reino de Kotte
Jaffna 80.02 9.67|1550 Reino de Jaffna;1574 Reino de Jaffna
Ava 95.98 21.86|1550 Ava (Conf;1554 Ava (Conf;1555 Reino de Toungoo;1574 Reino de Toungoo
Bago 96.48 17.34|1550 Reino mon;1551 Reino mon;1552 Reino de Toungoo
Mrauk-U 93.19 20.59|1550 Reino de Mrauk;1574 Reino de Mrauk
Chiang_Mai 98.98 18.79|1550 Reino de Lan Na;1557 Reino de Lan Na;1558 Lan Na;1574 Lan Na
Ayutthaya 100.57 14.35|1550 Reino de Ayutthaya (Sião);1563 Reino de Ayutthaya (Sião);1564 Reino de Ayutthaya (vas;1568 Reino de Ayutthaya (Sião);1569 Reino de Ayutthaya (vas
Vientiane 102.6 17.97|1550 Reino de Lan Xang;1564 Reino de Lan Xang;1565 Reino de Lan Xang (vas;1572 Reino de Lan Xang;1574 Reino de Lan Xang (vas
Malaca 102.25 2.19|1550 Malaca;1574 Malaca
Demak 110.64 -6.89|1550 Sultanato de Dem;1567 Sultanato de Dem;1568 Sultanato de Paj
Banten 106.15 -6.12|1551 Sultanato de Cir/Reino da Sunda;1552 Sultanato de Ban;1574 Sultanato de Ban
Ambon 128.18 -3.7|1568 Molucas (Ternate, Tidore e outros);1569 Amboina;1574 Amboina
Cebu 123.89 10.32|1564 Reinos e sultanatos locais;1565 Filipinas (Esp;1574 Filipinas (Esp
Manila 120.98 14.6|1570 Filipinas (Espanha);1571 Filipinas (Esp;1574 Filipinas (Esp
Macau 113.55 22.19|1556 Dinastia Ming;1557 Macau;1574 Macau
Pequim 116.4 39.9|1550 Dinastia Ming;1574 Dinastia Ming
Kyoto 135.77 35.01|1550 Clã Miy/Outros;1567 Clã Miy/Outros;1568 Domínio de Oda
Yamaguchi 131.47 34.18|1550 Clã Ōuchi;1556 Clã Ōuchi;1557 Clã Mōri;1574 Clã Mōri
Nagoya 136.9 35.18|1550 Clã Oda;1567 Clã Oda;1568 Domínio de Oda
Gifu 136.76 35.42|1550 Clã Saitō;1566 Clã Saitō;1567 Clã Oda;1574 Domínio de Oda
Fukui 136.22 36.06|1550 Clã Asa;1572 Clã Asa
Shizuoka 138.38 34.98|1550 Clã Ima;1567 Clã Ima;1574 Clã Tak
Matsue 133.05 35.47|1550 Clã Ama;1565 Clã Ama;1566 Clã Mōri
Argel 3.06 36.77|1550 Regência de Arg;1574 Regência de Arg
Bejaia 5.07 36.75|1550 Bugia;1554 Bugia;1555 Regência de Arg/Reino
Orã -0.64 35.7|1550 Orã;1574 Orã
Tlemcen -1.32 34.88|1550 Sultanato Saad;1551 Reino Zian;1553 Reino Zian;1554 Regência de Arg
Túnis 10.18 36.8|1550 Reino Haf;1568 Reino Haf;1569 Tunísia (ocup;1572 Tunísia (ocup;1573 Reino Haf;1574 Tunísia otomana
La_Goleta 10.305 36.818|1550 La Goleta;1573 La Goleta;1574 Tunísia otomana
Trípoli 13.18 32.89|1550 Trípoli (Cav;1551 Tripolitânia otomana;1574 Tripolitânia otomana
Fez -5.0 34.03|1550 Sultanato Saad;1574 Sultanato Saad
Mombaça 39.60 -3.95|1550 Sultanato de Mom;1574 Sultanato de Mom
Harar 42.12 9.31|1550 Sultanato de Adal;1576 Sultanato de Adal;1577 Imamato de Aussa
Gao -0.04 16.27|1550 Império Songai;1574 Império Songai
Cusco -71.98 -13.52|1550 Vice-Reino do Peru;1574 Vice-Reino do Peru
Vilcabamba -73.2 -12.9|1550 Reino Inca;1571 Reino Inca;1572 Vice-Reino do Peru
Cidade_do_México -99.13 19.43|1550 Vice-Reino da Nova;1574 Vice-Reino da Nova
St_Augustine -81.31 29.89|1564 Flórida (Forte Caroline, colônia frances;1565 Flórida (Esp;1574 Flórida (Esp
Fort_Caroline -81.5 30.38|1563 *;1564 Forte Car;1565 Flórida (Esp
Rio_de_Janeiro -43.2 -22.9|1554 Puri;1555 França Ant;1559 França Ant;1560 Puri;1565 Estado do Bra
Salvador -38.5 -12.97|1550 Estado do Bra;1574 Estado do Bra
Temuco -72.6 -38.74|1550 Wallmapu;1574 Wallmapu
Diu 70.98 20.715|1550 Damão e;1574 Damão e;1650 Damão e
Moers 6.63 51.45|1550 Condado de Moers (N;1599 Condado de Moers (N;1600 Condado de Moers (C
Ehrenbreitstein 7.615 50.365|1550 Eleitorado de Tré;1600 Eleitorado de Tré;1631 Tréveris (ocupação espanhola);1635 Ehrenbreitstein
Antuérpia 4.4 51.22|1550 Países Baixos dos Habsburgo;1562 Países Baixos Esp;1574 Países Baixos Esp
Cambrai 3.24 50.18|1550 Países Baixos dos Habsburgo;1562 Países Baixos Esp;1574 Países Baixos Esp
Lille 3.06 50.63|1550 Países Baixos dos Habsburgo;1562 Países Baixos Esp;1574 Países Baixos Esp
Bourg 5.23 46.2|1550 Saboia (ocupação francesa);1562 Ducado de Sab;1574 Ducado de Sab
Reval 24.75 59.44|1550 Livônia (Ordem Teutônica);1562 Suécia;1574 Suécia
Põltsamaa 25.97 58.65|1550 Livônia (Ordem Teutônica);1562 Livônia (ocupação russa);1574 Reino da Livônia
Fiľakovo 19.82 48.27|1550 Monarquia de Habsburgo;1562 Império Oto;1574 Império Oto
Dhaka_Gaur 88.14 25.0|1550 Império Suri;1562 Sultanato de Bengala (dinastia Muhammad ;1574 Império Mogol
Junagadh 70.46 21.52|1550 Sultanato de Guzerate;1562 Sultanato de Guzerate;1574 Chefias de Sau
Udaipur 73.71 24.58|1550 Reinos rajputes (Mewar, Marwar, Amber e ;1562 Reinos rajputes (Mewar, Marwar, Amber e ;1574 Reino de Mewar
Quioto 135.77 35.01|1550 Outros domínios do Japão (período Sengok;1562 Outros domínios do Japão (período Sengok;1574 Domínio de Oda
Angol -72.7 -37.8|1550 Wallmapu (mapuches independentes);1562 Capitania-Geral do Chile;1574 Capitania-Geral do Chile
Bourg-en-Bresse 5.23 46.2|1550 Saboia (ocupação francesa);1562 Ducado de Saboia;1574 Ducado de Saboia
Viljandi 25.6 58.36|1550 Livônia (Ordem Teutônica);1562 Livônia (ocupação russa);1574 Livônia (ocupação russa)
Pärnu 24.5 58.39|1550 Bispado de Ösel-Wiek;1562 Suécia;1574 República das Duas Nações
Daca 90.41 23.81|1550 Império Suri;1562 Sultanato de Bengala (dinastia Muhammad ;1574 Sultanato de Bengala (dinastia Karrani)
Hooghly 88.39 22.9|1550 Império Suri;1562 Sultanato de Bengala (dinastia Muhammad ;1574 Sultanato de Bengala (dinastia Karrani)
Galle 80.22 6.06|1550 Reino de Kotte (aliado dos portugueses);1562 Reino de Kotte (aliado dos portugueses);1574 Reino de Sitawaka
Prome 95.22 18.82|1550 Reino de Prome;1562 Reino de Toungoo (Birmânia);1574 Reino de Toungoo (Birmânia)
Amboina 128.18 -3.7|1550 Molucas (Ternate, Tidore e outros);1562 Molucas (Ternate, Tidore e outros);1574 Amboina (Portugal)
Brașov 25.6 45.65|1550 Reino da Hungria Oriental (vassalo otoma;1562 Reino da Hungria Oriental (vassalo otoma;1574 Principado da Transilvânia (vassalo otom
Pegu 96.48 17.34|1550 Reino mon de Pegu (Smim Htaw);1562 Reino de Toungoo (Birmânia);1574 Reino de Toungoo (Birmânia)
Yangon 96.15 16.8|1550 Reino mon de Pegu (Smim Htaw);1562 Reino de Toungoo (Birmânia);1574 Reino de Toungoo (Birmânia)
Breda_NL 4.78 51.59|1550 Países Baixos dos Habsburgo;1562 Países Baixos Espanhóis;1574 Países Baixos Espanhóis
Lučenec_Sul 19.66 48.2|1550 Monarquia de Habsburgo;1562 Império Otomano;1574 Império Otomano
Amsterdã 4.9 52.37|1550 Países Baixos dos Habsburgo;1562 Países Baixos Espanhóis;1574 Países Baixos Espanhóis
Semarang 110.42 -7.1|1550 Sultanato de Demak;1562 Sultanato de Demak;1574 Sultanato de Pajang
Hyderabad-Sind 68.37 25.39|1550 Sind (dinastia Arghun);1562 Sind (dinastia Tarkhan);1574 Sind (dinastia Tarkhan)
Bergen_op_Zoom 4.29 51.49|1550 Países Baixos dos Habsburgo;1562 Países Baixos Espanhóis;1574 Países Baixos Espanhóis
Murshidabad 88.27 24.18|1550 Império Suri;1562 Sultanato de Bengala (dinastia Muhammad ;1574 Império Mogol
Tashkent 69.25 41.3|1550 Tasquente (xaibânidas);1562 Tasquente (xaibânidas);1574 Tasquente (xaibânidas)
Midnapore 87.32 22.42|1550 Império Suri;1562 Sultanato de Bengala (dinastia Muhammad ;1574 Sultanato de Bengala (dinastia Karrani)
Yogyakarta 110.36 -7.8|1550 Sultanato de Demak;1562 Sultanato de Demak;1574 Sultanato de Pajang
Mergui 98.6 12.44|1550 Reino de Ayutthaya (Sião);1562 Reino de Ayutthaya (Sião);1574 Reino de Ayutthaya (vassalo da Birmânia)
Bayreuth 11.58 49.95|1550 Margraviato de Brandemburgo-Kulmbach;1562 Margraviato de Brandemburgo-Ansbach (com;1574 Margraviato de Brandemburgo-Ansbach (com
Bois-le-Duc 5.3 51.69|1550 Países Baixos dos Habsburgo;1562 Países Baixos Esp;1574 Países Baixos Esp
Gdańsk 18.65 54.35|1550 Reino da Polônia;1562 Reino da Polônia;1574 República das Du
Košice 21.26 48.72|1550 Reino da Hungria Oriental (vassalo otoma;1562 Monarquia;1574 Monarquia
Osorno -73.14 -40.57|1550 Wallmapu (mapuches independentes);1562 Capitania-Geral;1574 Capitania-Geral
Altenburg 12.43 50.99|1550 Ducado da Saxônia (ramo ernestino);1562 Ducado da Saxônia (ramo ernestino);1574 Ducado de Saxe-Weimar
Palmares -36.05 -9.17|1550 Povos indígenas;1562 Povos indígenas;1574 Estado do Brasil (Portugal)
Mirandola 11.07 44.89|1550 Condado de Mirandola;1562 Condado de Mirandola;1574 Condado de Mirandola
Venlo 6.17 51.37|1550 Países Baixos dos Habsburgo;1562 Países Baixos Esp;1574 Países Baixos Esp
Elbląg 19.4 54.15|1550 Reino da Polônia;1562 Reino da Polônia;1574 República das Du
Jacarta 106.83 -6.18|1550 Sultanato de Cirebon;1562 Sultanato de Banten;1574 Sultanato de Banten
Karlsruhe 8.4 49.01|1550 Margraviato de Baden-Pforzheim;1562 Margraviato de Baden-Pforzheim;1574 Margraviato de Baden-Durlach
Kassa_Košice 21.26 48.72|1550 Reino da Hungria Oriental (vassalo otoma;1562 Monarquia;1574 Monarquia
Satu_Mare 22.88 47.79|1550 Reino da Hungria Oriental (vassalo otoma;1562 Reino da Hungria Oriental (vassalo otoma;1574 Monarquia
Fenestrelle 7.05 45.04|1550 Piemonte (ocupação francesa);1562 Piemonte (ocupação francesa);1574 Ducado de Saboia
Savanur 75.33 14.97|1550 Império de Vijayanagara;1562 Império de Vijayanagara;1574 Império de Vijayanagara
Lassa 91.1 29.65|1550 Tibete (Rinpungpa);1562 Tibete (Rinpungpa);1574 Tibete (d
Gingee 79.42 12.25|1550 Império de Vijayanagara;1562 Império de Vijayanagara;1574 Naiaques
Vellore 79.13 12.92|1550 Império de Vijayanagara;1562 Império de Vijayanagara;1574 Vijayanagara
Lhasa 91.1 29.65|1550 Tibete (Rinpungpa);1562 Tibete (Rinpungpa);1574 Tibete (d
Vinnytsia 28.47 49.23|1550 Grão-Ducado da Lituânia;1562 Grão-Ducado da Lituânia;1574 República das Duas Naç
Kolar 78.13 13.14|1550 Império de Vijayanagara;1562 Império de Vijayanagara;1574 Vijayanagara (dinastia
Pereiaslav 31.45 50.07|1550 Grão-Ducado da Lituânia;1562 Grão-Ducado da Lituânia;1574 República das Duas Naç
Chyhyryn 32.66 49.08|1550 Grão-Ducado da Lituânia;1562 Grão-Ducado da Lituânia;1574 República das Duas Naç
Bratslav 28.94 48.82|1550 Grão-Ducado da Lituânia;1562 Grão-Ducado da Lituânia;1574 República das Duas Naç
Bila_Tserkva 30.11 49.8|1550 Grão-Ducado da Lituânia;1562 Grão-Ducado da Lituânia;1574 República das Duas Naç
Kyiv 30.52 50.45|1550 Grão-Ducado da Lituânia;1562 Grão-Ducado da Lituânia;1574 República das Duas Naç
Gota 10.7 50.95|1550 Ducado da Saxônia (ramo ernestino);1562 Ducado da Saxônia (ramo ernestino);1574 Ducado de Saxe-Weimar
Poltava 34.55 49.59|1550 Grão-Ducado da Lituânia;1562 Grão-Ducado da Lituânia;1574 República das Duas Naç
Madras 80.27 13.08|1550 Império de Vijayanagara;1562 Império de Vijayanagara;1574 Vijayanagara (dinastia
Gurramkonda 78.58 13.78|1550 Império de Vijayanagara;1562 Império de Vijayanagara;1574 Vijayanagara (dinastia
Kadapa 78.82 14.47|1550 Império de Vijayanagara;1562 Império de Vijayanagara;1574 Vijayanagara (dinastia
Arcot 79.33 12.9|1550 Império de Vijayanagara;1562 Império de Vijayanagara;1574 Vijayanagara (dinastia
Montmédy 5.37 49.52|1550 Países Baixos dos Habsburgo;1562 Países Baixos Esp;1574 Países Baixos Esp
Ypres 2.88 50.85|1550 Países Baixos dos Habsburgo;1562 Países Baixos Esp;1574 Países Baixos Esp
Varsóvia 21.01 52.23|1550 Reino da Polônia;1562 Reino da Polônia;1574 República das Du
Lugoj 21.9 45.69|1550 Reino da Hungria Oriental (vassalo otoma;1562 Reino da Hungria Oriental (vassalo otoma;1574 Principado da Tran
Mangalore 74.86 12.88|1550 Império de Vijayanagara;1562 Império de Vijayanagara;1574 Praças portuguesas do Can
Minsk 27.57 53.9|1550 Grão-Ducado da Lituânia;1562 Grão-Ducado da Lituânia;1574 República das D
Debrecen 21.63 47.53|1550 Reino da Hungria Oriental (vassalo otoma;1562 Reino da Hungria Oriental (vassalo otoma;1574 Principado da Trans
Besançon 6.02 47.24|1550 Franco-Condado (Habsburgo);1562 Franco-Condado (Esp;1574 Franco-Condado (Esp
Thanjavur 79.13 10.79|1550 Império de Vijayanagara;1562 Império de Vijayanagara;1574 Reino de Thanjavur (nai
Hofuf 49.58 25.38|1550 Tribos árabes;1562 Império Oto;1574 Império Oto
Luxemburgo 6.13 49.61|1550 Países Baixos dos Habsburgo;1562 Países Baixos Esp;1574 Países Baixos Esp
Jodhpur 73.02 26.29|1550 Reinos rajputes (Mewar, Marwar, Amber e ;1562 Reinos rajputes (Mewar, Marwar, Amber e ;1574 Império Mog
Ramanathapuram 78.83 9.37|1550 Império de Vijayanagara;1562 Império de Vijayanagara;1574 Reino de Mad
Farrukhabad 79.58 27.40|1550 Império Suri;1562 Império Mog;1574 Império Mog
Nikopol 34.4 47.57|1550 Campos Selvagens (estepe);1562 Sich;1574 Sich
Lucknow 80.95 26.85|1550 Império Suri;1562 Império Mog;1574 Império Mog
Benares 82.97 25.32|1550 Império Suri;1562 Império Mog;1574 Império Mog
Bharatpur 77.49 27.22|1550 Império Suri;1562 Império Mog;1574 Império Mog
Surat 72.83 21.2|1550 Sultanato de Guzerate;1562 Sultanato de Guzerate;1574 Império Mog
Bharuch 72.99 21.7|1550 Sultanato de Guzerate;1562 Sultanato de Guzerate;1574 Império Mog
Savannah -81.09 32.08|1550 Chefias mississipianas (Coosa e outras);1562 Chefias mississipianas (Coosa e outras);1574 Chefias mississipianas (Coosa e outras)
Pensacola -87.2 30.42|1550 None;1562 None;1574 Fl/Vice-Reino da Nova
Rajpipla 73.5 21.87|1550 Sultanato de Guzerate;1562 Sultanato de Guzerate;1574 Império Mog
Varanasi 83.0 25.32|1550 Império Suri;1562 Império Mog;1574 Império Mog
Multan 71.47 30.2|1550 Império Suri;1562 Império Mog;1574 Império Mog
Bahawalpur 71.68 29.4|1550 Império Suri;1562 Império Mog;1574 Império Mog
Delhi 77.21 28.65|1550 Império Suri;1562 Império Mog;1574 Império Mog
Agra 78.02 27.18|1550 Império Suri;1562 Império Mog;1574 Império Mog
Jaipur 75.79 26.91|1550 Reinos rajputes (Mewar, Marwar, Amber e ;1562 Reinos rajputes (Mewar, Marwar, Amber e ;1574 Reinos rajputes (vas
Ujjain 75.77 23.18|1550 Império Suri;1562 Império Mog/Confederação Mar;1574 Império Mog/Confederação Mar
Tiruchirappalli 78.7 10.8|1550 Império de Vijayanagara;1562 Império de Vijayanagara;1574 Reino de Mad
Bareilly 79.42 28.36|1550 Império Suri;1562 Império Mog;1574 Império Mog
Karikal 79.83 10.92|1550 Império de Vijayanagara;1562 Império de Vijayanagara;1574 Reino de Than
Serang 106.15 -6.15|1550 Sultanato de Cirebon;1562 Sultanato de Ban;1574 Sultanato de Ban
Rampur 79.03 28.81|1550 Império Suri;1562 Império Mog;1574 Império Mog
Patiala 76.39 30.34|1550 Império Suri;1562 Império Mog;1574 Império Mog
Mysore 76.64 12.3|1550 Império de Vijayanagara;1562 Império de Vijayanagara;1574 Reino de Mys
Bednur 75.03 13.82|1550 Império de Vijayanagara;1562 Império de Vijayanagara;1574 Reino de Kel
Gorkha 84.63 28.0|1550 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1562 Reino de Gor;1574 Reino de Gor
Chitradurga 76.4 14.23|1550 Império de Vijayanagara;1562 Império de Vijayanagara;1574 Chitra
Montgomery -86.3 32.38|1550 Chefias mississipianas (Coosa e outras);1562 Chefias mississipianas (Coosa e outras);1574 Chefias mississipianas (Coosa e outras)
Mendoza -68.84 -32.89|1550 Puelmapu (mapuches, ranqueles e tehuelch;1562 Capitania-Geral do Ch;1574 Capitania-Geral do Ch
Saluzzo 7.49 44.64|1550 Marquesado de Sal;1562 Marquesado de Sal;1574 Marquesado de Sal
Ferrara 11.62 44.84|1550 Ducado de Ferrara;1562 Ducado de Ferrara;1574 Ducado de Ferrara
Módena 10.93 44.65|1550 Ducado de Ferrara;1562 Ducado de Ferrara;1574 Ducado de Ferrara
Tobolsk 68.25 58.2|1550 Canato de Sibir;1562 Canato de Sibir;1574 Canato de Sibir
Nagykanizsa 16.99 46.45|1550 Monarquia;1562 Monarquia;1574 Monarquia
Akhaltsikhe 42.98 41.64|1550 Atabegado;1562 Atabegado;1574 Atabegado
Tasquente 69.24 41.3|1550 Tasquente;1562 Tasquente;1574 Tasquente
Burhanpur 76.23 21.31|1550 Sultanato de Kha;1562 Sultanato de Kha;1574 Sultanato de Kha
Ratnapura 80.4 6.68|1550 Reino de Sit;1562 Reino de Sit;1574 Reino de Sit
Hanói 105.85 21.03|1550 Đại Việt do N;1562 Đại Việt do N;1574 Đại Việt do N
Huế 107.59 16.46|1550 Đại Việt (din;1562 Đại Việt (din;1574 Đại Việt (din
Odawara 139.15 35.26|1550 Clã Hōjō;1562 Clã Hōjō;1574 Clã Hōjō
Kagoshima 130.56 31.6|1550 Clã Shimazu;1562 Clã Shimazu;1574 Clã Shimazu
Timbuctu -3.0 16.77|1550 Império Songai;1562 Império Songai;1574 Império Songai
Luanda 13.24 -8.84|1550 Reino do Congo;1562 Reino do Congo;1574 Reino do Congo
San_Luis_Potosí -100.98 22.15|1550 Grande Chich;1562 Grande Chich;1574 Grande Chich
Aquisgrano_Rheinberg 6.6 51.55|1550 Eleitorado de Col;1562 Eleitorado de Col;1574 Eleitorado de Col
Göttingen 9.93 51.53|1550 Principado de Cal;1562 Principado de Cal;1574 Principado de Cal
Osterode 10.25 51.73|1550 Principado de Gru;1562 Principado de Gru;1574 Principado de Gru
Rheinberg 6.6 51.55|1550 Eleitorado de Colônia;1562 Eleitorado de Colônia;1574 Eleitorado de Colônia
Erivã 44.51 40.18|1550 Pérsia;1562 Pérsia;1574 Pérsia
Ahmadnagar 74.74 19.1|1550 Sultanato de Ahmadnagar;1562 Sultanato de Ahmadnagar;1574 Sultanato de Ahmadnagar
Guwahati 91.74 26.14|1550 Reino Koch (Kamata);1562 Reino Koch (Kamata);1574 Reino Koch (Kamata)
Taungu 96.43 18.94|1550 Reino de Toungoo (Birmânia);1562 Reino de Toungoo (Birmânia);1574 Reino de Toungoo (Birmânia)
Hetu_Ala 124.87 41.7|1550 Tribos jurchéns;1562 Tribos jurchéns;1574 Tribos jurchéns
Vác 19.13 47.78|1550 Império Otomano;1562 Império Otomano;1574 Império Otomano
Kapan 46.41 39.2|1550 Pérsia;1562 Pérsia;1574 Pérsia
Şamaxı 48.64 40.63|1550 Pérsia;1562 Pérsia;1574 Pérsia
Derbent 48.29 42.06|1550 Pérsia;1562 Pérsia;1574 Pérsia
Hanôver 9.73 52.37|1550 Principado de Calenberg-Göttingen;1562 Principado de Calenberg-Göttingen;1574 Principado de Calenberg-Göttingen
Rastatt 8.2 48.86|1550 Margraviato de Baden-Baden;1562 Margraviato de Baden-Baden;1574 Margraviato de Baden-Baden
Bogor 106.8 -6.6|1550 Reino da Sunda (Pajajaran);1562 Reino da Sunda (Pajajaran);1574 Reino da Sunda (Pajajaran)
Olivença -7.1 38.68|1550 Reino de Portugal;1562 Reino de Portugal;1574 Reino de Portugal
Fort-Dauphin 46.98 -25.0|1550 Povos e chefias de Madagascar;1562 Povos e chefias de Madagascar;1574 Povos e chefias de Madagascar
Cooch_Behar 89.45 26.32|1550 Reino Koch (Kamata);1562 Reino Koch (Kamata);1574 Reino Koch (Kamata)
Baçorá 47.78 30.5|1550 Império Otomano;1562 Império Otomano;1574 Império Otomano
Cao_Bằng 106.26 22.67|1550 Đại Việt do Norte (dinastia Mạc);1562 Đại Việt do Norte (dinastia Mạc);1574 Đại Việt do Norte (dinastia Mạc)
Santa_Fé -105.94 35.69|1550 Pewa;1562 Pewa;1574 Pewa
Québec -71.21 46.81|1550 Caçadores-coletores da floresta subártic;1562 Caçadores-coletores da floresta subártic;1574 Caçadores-coletores da floresta subártic
Kumasi -1.62 6.69|1550 Estados acãs do interior;1562 Estados acãs do interior;1574 Estados acãs do interior
Kuwait 47.98 29.37|1550 Costa do Cuaite (tribo Bani Khalid);1562 Costa do Cuaite (tribo Bani Khalid);1574 Costa do Cuaite (tribo Bani Khalid)
Hue 107.59 16.46|1550 Đại Việt (dinastia Lê, senhores Trịnh);1562 Đại Việt (dinastia Lê, senhores Trịnh);1574 Đại Việt (dinastia Lê, senhores Trịnh)
Tóquio 139.69 35.69|1550 Clã Hōjō (Kantō);1562 Clã Hōjō (Kantō);1574 Clã Hōjō (Kantō)
El_Fasher 25.35 13.63|1550 Reino Tunjur (Darfur);1562 Reino Tunjur (Darfur);1574 Reino Tunjur (Darfur)
Abomei 1.99 7.19|1550 Chefias do planalto de Abomé;1562 Chefias do planalto de Abomé;1574 Chefias do planalto de Abomé
Port_of_Spain -61.51 10.65|1550 Trinidad (povos indígenas;1562 Trinidad (povos indígenas;1574 Trinidad (povos indígenas
Edimburgo -3.19 55.95|1550 Reino da Esc;1562 Reino da Esc;1574 Reino da Esc
Londres -0.13 51.5|1550 Reino da Ing;1562 Reino da Ing;1574 Reino da Ing
Dublin -6.3 53.34|1550 Reino da Irl;1562 Reino da Irl;1574 Reino da Irl
Kinsale -8.52 51.71|1550 Reino da Irl;1562 Reino da Irl;1574 Reino da Irl
Vercelli 8.42 45.32|1550 Ducado de Sab;1562 Ducado de Sab;1574 Ducado de Sab
Urbino 12.64 43.73|1550 Ducado de Urb;1562 Ducado de Urb;1574 Ducado de Urb
Mântua 10.79 45.16|1550 Ducado de M;1562 Ducado de M;1574 Ducado de M
Barcelona 2.15 41.4|1550 Espanha;1562 Espanha;1574 Espanha
Visby 18.3 57.63|1550 Dinamarca-N;1562 Dinamarca-N;1574 Dinamarca-N
Praga 14.44 50.09|1550 Monarquia;1562 Monarquia;1574 Monarquia
Brno 16.61 49.2|1550 Monarquia;1562 Monarquia;1574 Monarquia
Viena 16.37 48.21|1550 Monarquia;1562 Monarquia;1574 Monarquia
Heidelberg 8.69 49.41|1550 Eleitorado do Pal;1562 Eleitorado do Pal;1574 Eleitorado do Pal
Munique 11.58 48.14|1550 Ducado da Bav;1562 Ducado da Bav;1574 Ducado da Bav
Donauwörth 10.78 48.72|1550 Cidade Livre de Don;1562 Cidade Livre de Don;1574 Cidade Livre de Don
Düsseldorf 6.78 51.23|1550 Ducados de J;1562 Ducados de J;1574 Ducados de J
Cleves 6.14 51.79|1550 Ducados de J;1562 Ducados de J;1574 Ducados de J
Königsberg 20.6 54.7|1550 Ducado da Prússia (feudo;1562 Ducado da Prússia (feudo;1574 Ducado da Prússia (feudo
Moscou 37.62 55.75|1550 Czarado;1562 Czarado;1574 Czarado
Nijni_Novgorod 44.0 56.33|1550 Czarado;1562 Czarado;1574 Czarado
Budapeste_46 19.04 47.5|1550 Império Oto;1562 Império Oto;1574 Império Oto
Székesfehérvár 18.41 47.19|1550 Império Oto;1562 Império Oto;1574 Império Oto
Ardabil 48.29 38.25|1550 Pérsia;1562 Pérsia;1574 Pérsia
Ormuz 56.46 27.09|1550 Ormuz (P;1562 Ormuz (P;1574 Ormuz (P
Asirgarh 76.29 21.47|1550 Sultanato de Kha;1562 Sultanato de Kha;1574 Sultanato de Kha
Daulatabad 75.21 19.94|1550 Sultanato de Ahm;1562 Sultanato de Ahm;1574 Sultanato de Ahm
Bidar 77.52 17.91|1550 Sultanato de Bidar;1562 Sultanato de Bidar;1574 Sultanato de Bidar
Agartala 91.28 23.83|1550 Reino de Trip;1562 Reino de Trip;1574 Reino de Trip
Shigatse 88.88 29.27|1550 Tibete;1562 Tibete;1574 Tibete
Shenyang 123.43 41.8|1550 Dinastia Ming;1562 Dinastia Ming;1574 Dinastia Ming
Tainan 120.2 23.0|1550 Povos indígenas de T/Povos aborígenes;1562 Povos indígenas de T/Povos aborígenes;1574 Povos indígenas de T/Povos aborígenes
Surabaya 112.74 -7.26|1550 Ducado de Sur;1562 Ducado de Sur;1574 Ducado de Sur
Cirebon 108.56 -6.71|1550 Sultanato de Cir;1562 Sultanato de Cir;1574 Sultanato de Cir
Marraquexe -7.99 31.63|1550 Sultanato Saadiano (Marrocos);1562 Sultanato Saadiano (Marrocos);1574 Sultanato Saadiano (Marrocos)
Benguela 13.4 -12.58|1550 Povos bantos;1562 Povos bantos;1574 Povos bantos
Mossuril 40.6 -14.95|1550 Moçambique;1562 Moçambique;1574 Moçambique
Arguim -16.45 20.6|1550 Arguim (P;1562 Arguim (P;1574 Arguim (P
Recife -34.93 -8.06|1550 Estado do Bra;1562 Estado do Bra;1574 Estado do Bra
Yeniseysk 92.17 58.45|1550 Povos da Sibéria (evenques, iacutos, sam;1562 Povos da Sibéria (evenques, iacutos, sam;1574 Povos da Sibéria (evenques, iacutos, sam
Pilsen 13.38 49.75|1550 Monarquia de Habsburgo;1562 Monarquia de Habsburgo;1574 Monarquia de Habsburgo
Dorogobuzh 33.3 54.91|1550 Czarado da Rússia;1562 Czarado da Rússia;1574 Czarado da Rússia
Starodub 32.77 52.59|1550 Czarado da Rússia;1562 Czarado da Rússia;1574 Czarado da Rússia
Salé -6.8 34.04|1550 Sultanato Saadiano (Marrocos);1562 Sultanato Saadiano (Marrocos);1574 Sultanato Saadiano (Marrocos)
Tétouan -5.4 35.55|1550 Sultanato Saadiano (Marrocos);1562 Sultanato Saadiano (Marrocos);1574 Sultanato Saadiano (Marrocos)
Rabat -6.83 34.0|1550 Sultanato Saadiano (Marrocos);1562 Sultanato Saadiano (Marrocos);1574 Sultanato Saadiano (Marrocos)
Baturyn 32.88 51.34|1550 Czarado da Rússia;1562 Czarado da Rússia;1574 Czarado da Rússia
Hlukhiv 33.91 51.68|1550 Czarado da Rússia;1562 Czarado da Rússia;1574 Czarado da Rússia
Marraquexe_45 -7.99 31.63|1550 Sultanato Saadiano (Marrocos);1562 Sultanato Saadiano (Marrocos);1574 Sultanato Saadiano (Marrocos)
Annapolis_Royal -65.4 44.75|1550 Mi'kma'ki (mi'kmaq);1562 Mi'kma'ki (mi'kmaq);1574 Mi'kma'ki (mi'kmaq)
Port-de-Paix -72.83 19.92|1550 Santo Domingo (Espanha);1562 Santo Domingo (Espanha);1574 Santo Domingo (Espanha)
Port_Royal_Acádia -65.5 44.75|1550 Mi'kma'ki (mi'kmaq);1562 Mi'kma'ki (mi'kmaq);1574 Mi'kma'ki (mi'kmaq)
Port_Royal -65.5 44.75|1550 Mi'kma'ki (mi'kmaq);1562 Mi'kma'ki (mi'kmaq);1574 Mi'kma'ki (mi'kmaq)
Marrakech -7.99 31.63|1550 Sultanato Saadiano (Marrocos);1562 Sultanato Saadiano (Marrocos);1574 Sultanato Saadiano (Marrocos)
Cap-Haïtien -72.2 19.76|1550 Santo Domingo (Espanha);1562 Santo Domingo (Espanha);1574 Santo Domingo (Espanha)
Porto_Príncipe -72.34 18.54|1550 Santo Domingo (Espanha);1562 Santo Domingo (Espanha);1574 Santo Domingo (Espanha)
Sulzbach 11.75 49.5|1550 Ducado do Palatinado-Neuburgo;1562 Ducado do Palatinado-Neuburgo;1574 Ducado do Palatinado-Neuburgo
Agadir -9.55 30.42|1550 Sultanato Saadiano (Marrocos);1562 Sultanato Saadiano (Marrocos);1574 Sultanato Saadiano (Marrocos)
Mehdia -6.65 34.26|1550 Sultanato Saadiano (Marrocos);1562 Sultanato Saadiano (Marrocos);1574 Sultanato Saadiano (Marrocos)
Malang 112.63 -7.98|1550 Ducado de Surabaya e aliados (Madura, Tu;1562 Ducado de Surabaya e aliados (Madura, Tu;1574 Ducado de Surabaya e aliados (Madura, Tu
Berlim 13.4 52.52|1550 Eleitorado de Brandemburgo;1562 Eleitorado de Brandemburgo;1574 Eleitorado de Brandemburgo
São_Petersburgo 30.35 59.93|1550 Czarado da Rússia;1562 Czarado da Rússia;1574 Czarado da Rússia
Georgetown -58.16 6.81|1550 Povos indígenas;1562 Povos indígenas;1574 Povos indígenas
Fushun 123.92 41.87|1550 Dinastia Ming;1562 Dinastia Ming;1574 Dinastia Ming
Bone 120.25 -4.54|1550 Reino de Bone;1562 Reino de Bone;1574 Reino de Bone
Breslávia 17.03 51.11|1550 Monarquia de Habsburgo;1562 Monarquia de Habsburgo;1574 Monarquia de Habsburgo
Bautzen 14.42 51.18|1550 Monarquia de Habsburgo;1562 Monarquia de Habsburgo;1574 Monarquia de Habsburgo
Linz 14.29 48.31|1550 Monarquia;1562 Monarquia;1574 Monarquia
Frankenthal 8.35 49.53|1550 Eleitorado do Pal;1562 Eleitorado do Pal;1574 Eleitorado do Pal
Amberg 11.86 49.44|1550 Eleitorado do Palatinado;1562 Eleitorado do Palatinado;1574 Eleitorado do Palatinado
Mogúncia 8.27 50.0|1550 Eleitorado de Mog;1562 Eleitorado de Mog;1574 Eleitorado de Mog
Würzburg 9.93 49.79|1550 Principado-Bispado de W;1562 Principado-Bispado de W;1574 Principado-Bispado de W
Magdeburgo 11.63 52.13|1550 Arcebispado de Mag;1562 Arcebispado de Mag;1574 Arcebispado de Mag
Wismar 11.46 53.89|1550 Ducado de Meck;1562 Ducado de Meck;1574 Ducado de Meck
Güstrow 12.18 53.8|1550 Ducado de Meck;1562 Ducado de Meck;1574 Ducado de Meck
Stralsund 13.08 54.31|1550 Ducado da Pomerânia-Wolgast;1562 Ducado da Pomerânia-Wolgast;1574 Ducado da Pomerânia-Wolgast
Szczecin 14.55 53.43|1550 Ducado da Pomerânia-Stettin;1562 Ducado da Pomerânia-Stettin;1574 Ducado da Pomerânia-Stettin
Bremervörde 9.14 53.48|1550 Príncipe-Arc;1562 Príncipe-Arc;1574 Príncipe-Arc
Aarhus 10.15 56.16|1550 Dinamarca-N;1562 Dinamarca-N;1574 Dinamarca-N
Copenhague 12.57 55.68|1550 Dinamarca-N;1562 Dinamarca-N;1574 Dinamarca-N
Nancy 6.18 48.69|1550 Ducado da Lorena;1562 Ducado da Lorena;1574 Ducado da Lorena
La_Rochelle -1.15 46.16|1550 Reino da França;1562 Reino da França;1574 Reino da França
Sondrio 9.87 46.17|1550 República das Três Ligas (Grisões);1562 República das Três Ligas (Grisões);1574 República das Três Ligas (Grisões)
Klaipėda 21.13 55.71|1550 Ducado da Prússia;1562 Ducado da Prússia;1574 Ducado da Prússia
Mossul 43.13 36.34|1550 Império Oto;1562 Império Oto;1574 Império Oto
Sana 44.21 15.35|1550 Império Otomano;1562 Império Otomano;1574 Império Otomano
Pune 73.86 18.52|1550 Sultanato de Ahm;1562 Sultanato de Ahm;1574 Sultanato de Ahm
Tsaparang 79.67 31.48|1550 Reino de Guge;1562 Reino de Guge;1574 Reino de Guge
Kaiyuan 124.04 42.54|1550 Dinastia Ming;1562 Dinastia Ming;1574 Dinastia Ming
Jinzhou 121.13 41.1|1550 Dinastia Ming;1562 Dinastia Ming;1574 Dinastia Ming
Keelung 121.74 25.13|1550 Povos indígenas de T/Povos aborígenes;1562 Povos indígenas de T/Povos aborígenes;1574 Povos indígenas de T/Povos aborígenes
Ilha_de_Moçambique 40.72 -15.03|1550 *;1562 *;1574 *
Plymouth_MA -70.67 41.96|1550 Povos algonquinos do litoral (powhatans,;1562 Povos algonquinos do litoral (powhatans,;1574 Povos algonquinos do litoral (powhatans,
Boston -71.06 42.36|1550 Povos algonquinos do litoral (powhatans,;1562 Povos algonquinos do litoral (powhatans,;1574 Povos algonquinos do litoral (powhatans,
Nova_Amsterdã -73.98 40.75|1550 Lenapes;1562 Lenapes;1574 Lenapes
Yakutsk 129.73 62.03|1550 Povos da Sibéria (evenques, iacutos, sam;1562 Povos da Sibéria (evenques, iacutos, sam;1574 Povos da Sibéria (evenques, iacutos, sam
Azov 39.42 47.11|1550 Azov (fort;1562 Azov (fort;1574 Azov (fort
Landau 8.12 49.2|1550 Cidade Livre de Land;1562 Cidade Livre de Land;1574 Cidade Livre de Land
Quilengues 14.08 -14.08|1550 Povos bantos;1562 Povos bantos;1574 Povos bantos
Caconda 15.06 -13.74|1550 Povos bantos;1562 Povos bantos;1574 Povos bantos
Kołobrzeg 15.6 54.15|1550 Ducado da Pomerânia-Stettin;1562 Ducado da Pomerânia-Stettin;1574 Ducado da Pomerânia-Stettin
Colmar 7.36 48.08|1550 Alsácia (bispado de Estrasburgo, Décapol;1562 Alsácia (bispado de Estrasburgo, Décapol;1574 Alsácia (bispado de Estrasburgo, Décapol
Providência -81.37 13.35|1550 Vice-Reino do Peru (Espanha);1562 Vice-Reino do Peru (Espanha);1574 Vice-Reino do Peru (Espanha)
Philippsburg 8.45 49.23|1550 Principado-Bispado de Esp;1562 Principado-Bispado de Esp;1574 Principado-Bispado de Esp
Lębork 17.75 54.54|1550 Ducado da Pomerânia-Stettin;1562 Ducado da Pomerânia-Stettin;1574 Ducado da Pomerânia-Stettin
Tobago -60.7 11.23|1550 Tobago (caribes);1562 Tobago (caribes);1574 Tobago (caribes)
Erfurt 11.03 50.98|1550 Cidade de E;1562 Cidade de E;1574 Cidade de E
Gryfino_leste 14.6 53.25|1550 Ducado da Pomerânia-Stettin;1562 Ducado da Pomerânia-Stettin;1574 Ducado da Pomerânia-Stettin
Mannheim 8.47 49.49|1550 Eleitorado do Palatinado;1562 Eleitorado do Palatinado;1574 Eleitorado do Palatinado
Casale 8.45 45.13|1550 Ducado de Mântua;1562 Ducado de Mântua;1574 Ducado de Mântua
Saarbrücken 7.0 49.24|1550 Condados de Nassau;1562 Condados de Nassau;1574 Condados de Nassau
Nova_York -73.95 40.72|1550 Lenapes;1562 Lenapes;1574 Lenapes
Braunau 13.04 48.26|1550 Ducado da Baviera;1562 Ducado da Baviera;1574 Ducado da Baviera
Montreal_ -73.6 45.5|1550 Caçadores-coletores da floresta subártic;1562 Caçadores-coletores da floresta subártic;1574 Caçadores-coletores da floresta subártic
Yining 81.33 43.92|1550 Oirates (dörbetes, torgutes, khoshut e z;1562 Oirates (dörbetes, torgutes, khoshut e z;1574 Oirates (dörbetes, torgutes, khoshut e z
Surabaia 112.7 -7.3|1550 Ducado de Surabaya e aliados (Madura, Tu;1562 Ducado de Surabaya e aliados (Madura, Tu;1574 Ducado de Surabaya e aliados (Madura, Tu
Aden 45.03 12.79|1550 Império Otomano;1562 Império Otomano;1574 Império Otomano
Áden 45.0 12.79|1550 Império Otomano;1562 Império Otomano;1574 Império Otomano
Emden 7.21 53.37|1550 Condado da Frísia Oriental;1562 Condado da Frísia Oriental;1574 Condado da Frísia Oriental
Frankfurt 8.68 50.11|1550 Cidade Livre;1562 Cidade Livre;1574 Cidade Livre
Urumqi 87.6 43.8|1550 Oirates (dörbetes, torgutes, khoshut e z;1562 Oirates (dörbetes, torgutes, khoshut e z;1574 Oirates (dörbetes, torgutes, khoshut e z
Montreal -73.57 45.5|1550 Caçadores-coletores da floresta subártic;1562 Caçadores-coletores da floresta subártic;1574 Caçadores-coletores da floresta subártic
Elista 44.27 46.31|1550 Grande Horda Nogai;1562 Grande Horda Nogai;1574 Grande Horda Nogai
Pointe-à-Pitre -61.53 16.24|1550 Caribes;1562 Caribes;1574 Caribes
Kinmen 118.37 24.45|1550 Dinastia Ming;1562 Dinastia Ming;1574 Dinastia Ming
Hong_Kong 114.15 22.35|1550 Dinastia Ming;1562 Dinastia Ming;1574 Dinastia Ming
Palembang 104.75 -2.98|1550 Reino de Palembang;1562 Reino de Palembang;1574 Reino de Palembang
Guastalla 10.65 44.92|1550 Condado de Gua;1562 Condado de Gua;1574 Condado de Gua
Halberstadt 11.05 51.9|1550 Principado-Bispado de Halb;1562 Principado-Bispado de Halb;1574 Principado-Bispado de Halb
Moca 43.25 13.32|1550 Império Oto;1562 Império Oto;1574 Império Oto
Mascate 58.55 23.6|1550 Mascate e pra;1562 Mascate e pra;1574 Mascate e pra
Nashik 73.79 20.0|1550 Sultanato de Ahm;1562 Sultanato de Ahm;1574 Sultanato de Ahm
Hyderabad 78.47 17.38|1550 Sultanato de Gol;1562 Sultanato de Gol;1574 Sultanato de Gol
Granada -61.68 12.12|1550 Granada (car;1562 Granada (car;1574 Granada (car
Sedan 4.94 49.7|1550 Principado de Sed;1562 Principado de Sed;1574 Principado de Sed
Ceuta -5.32 35.888|1550 Ceuta (P;1562 Ceuta (P;1574 Ceuta (P
Dege 98.58 31.81|1550 Kham;1562 Kham;1574 Kham
Limerick -8.6 52.65|1550 Reino da Irlanda;1562 Reino da Irlanda;1574 Reino da Irlanda
Galway -8.95 53.3|1550 Reino da Irlanda;1562 Reino da Irlanda;1574 Reino da Irlanda
Kunming 102.71 25.05|1550 Dinastia Ming;1562 Dinastia Ming;1574 Dinastia Ming
Guiyang 106.7 26.6|1550 Dinastia Ming;1562 Dinastia Ming;1574 Dinastia Ming
Guilin 110.28 25.28|1550 Dinastia Ming;1562 Dinastia Ming;1574 Dinastia Ming
Zhoushan 122.1 30.05|1550 Dinastia Ming;1562 Dinastia Ming;1574 Dinastia Ming
Xiamen_45 118.1 24.5|1550 Dinastia Ming;1562 Dinastia Ming;1574 Dinastia Ming
Santa_Cruz_45 -64.75 17.73|1550 None;1562 None;1574 None
Xiamen 118.1 24.47|1550 Dinastia Ming;1562 Dinastia Ming;1574 Dinastia Ming
Raigad 73.44 18.23|1550 Sultanato de Ahmadnaga;1562 Sultanato de Ahmadnaga;1574 Sultanato de Ahmadnaga
Santa_Cruz -64.75 17.73|1550 None;1562 None;1574 None
Freiburg 7.85 48.0|1550 Monarquia;1562 Monarquia;1574 Monarquia
Tânger -5.81 35.78|1550 Tânger (Port;1562 Tânger (Port;1574 Tânger (Port
Porto_Longone 10.4 42.77|1550 Espanha;1562 Espanha;1574 Espanha
Bremen_Stade 9.47 53.6|1550 Príncipe-Arcebispado d;1562 Príncipe-Arcebispado d;1574 Príncipe-Arcebispado d
Nizhnekolymsk 160.9 68.5|1550 Povos da Sibéria (even;1562 Povos da Sibéria (even;1574 Povos da Sibéria (even
Xining 101.77 36.62|1550 Dinastia Ming;1562 Dinastia Ming;1574 Dinastia Ming
Golmud 94.9 36.4|1550 Kokonor (mongóis);1562 Kokonor (mongóis);1574 Kokonor (mongóis)
Castries -60.99 14.01|1550 Caribes;1562 Caribes;1574 Caribes
Richmond -77.44 37.54|1550 Povos algonquinos do l;1562 Povos algonquinos do l;1574 Povos algonquinos do l
Belize -88.2 17.5|1550 Vice-Reino da Nova Esp;1562 Vice-Reino da Nova Esp;1574 Vice-Reino da Nova Esp
Aberdeen -2.15 57.15|1550 Reino da Esc;1562 Reino da Esc;1574 Reino da Esc
Inverness -4.25 57.47|1550 Reino da Esc;1562 Reino da Esc;1574 Reino da Esc
Orange 4.81 44.14|1550 Principado de Or;1562 Principado de Or;1574 Principado de Or
Kharkiv 36.23 49.99|1550 Czarado;1562 Czarado;1574 Czarado
Copenhague_45 12.53 55.67|1550 Dinamarca-N;1562 Dinamarca-N;1574 Dinamarca-N
Malmö 13.05 55.58|1550 Dinamarca-N;1562 Dinamarca-N;1574 Dinamarca-N
Trondheim 10.4 63.4|1550 Dinamarca-N;1562 Dinamarca-N;1574 Dinamarca-N
Budapeste_45 19.04 47.5|1550 Império Oto;1562 Império Oto;1574 Império Oto
Bratislava_45 17.11 48.17|1550 Monarquia;1562 Monarquia;1574 Monarquia
Chita 113.5 52.05|1550 Transba;1562 Transba;1574 Transba
Nagapattinam 79.83 10.77|1550 Nagapattinam;1562 Nagapattinam;1574 Nagapattinam
Ha_Tinh 105.88 18.34|1550 Đại Việt (d;1562 Đại Việt (d;1574 Đại Việt (d
Nha_Trang 109.17 12.25|1550 Champa (K;1562 Champa (K;1574 Champa (K
Cidade_do_Cabo 18.45 -33.95|1550 Povos cois;1562 Povos cois;1574 Povos cois
Kingston_Jamaica -76.8 18.02|1550 Jamaica (Es;1562 Jamaica (Es;1574 Jamaica (Es
Paramaribo -55.2 5.82|1550 Povos da Gui;1562 Povos da Gui;1574 Povos da Gui
Erie_PA -80.08 42.1|1550 Eries;1562 Eries;1574 Eries
Melilla -2.945 35.285|1550 Espanha;1562 Espanha;1574 Espanha
Philippeville 4.54 50.2|1550 Países Baixos dos;1554 Países Baixos dos;1555 Países Baixos Esp;1574 Países Baixos Esp
Mariembourg 4.52 50.1|1550 Países Baixos dos;1554 Países Baixos dos;1555 Países Baixos Esp;1574 Países Baixos Esp
Nerchinsk 116.55 51.98|1550 Transbai;1562 Transbai;1574 Transbai
Caiena -52.33 4.92|1550 Povos da Gui;1562 Povos da Gui;1574 Povos da Gui
Mortara 8.74 45.25|1550 Espanha;1562 Espanha;1574 Espanha
Perth -3.43 56.4|1550 Reino da Esc;1562 Reino da Esc;1574 Reino da Esc
Saint-Louis -16.5 16.03|1550 Povos e che;1562 Povos e che;1574 Povos e che
Budapeste 19.04 47.5|1550 Império Oto;1562 Império Oto;1574 Império Oto
Komárno 18.13 47.76|1550 Monarquia;1562 Monarquia;1574 Monarquia
Belgrado 20.46 44.8|1550 Império Oto;1562 Império Oto;1574 Império Oto
Skradin 15.93 43.82|1550 Império Oto;1562 Império Oto;1574 Império Oto
Zadar 15.23 44.12|1550 República de V;1562 República de V;1574 República de V
Heraclião 25.13 35.33|1550 República de V;1562 República de V;1574 República de V
Chania 24.02 35.5|1550 Império Oto;1562 Império Oto;1574 Império Oto
Dinant 4.92 50.255|1550 Principado-Bispado de L;1562 Principado-Bispado de L;1574 Principado-Bispado de L
Estrasburgo 7.75 48.58|1550 Cidade Livre;1562 Cidade Livre;1574 Cidade Livre
Zweibrücken 7.36 49.25|1550 Ducado do Pal;1562 Ducado do Pal;1574 Ducado do Pal
Halle 11.97 51.48|1550 Arcebispado;1562 Arcebispado;1574 Arcebispado
Brunsvique 10.52 52.27|1550 Cidade de B;1562 Cidade de B;1574 Cidade de B
Oldenburg 8.21 53.14|1550 Condado de Old;1562 Condado de Old;1574 Condado de Old
Neuburg 11.18 48.73|1550 Ducado do Palatinado-Neu;1562 Ducado do Palatinado-Neu;1574 Ducado do Palatinado-Neu
Khotyn 26.49 48.51|1550 Principado da Mol;1562 Principado da Mol;1574 Principado da Mol
Hualien 121.55 23.98|1550 Povos indígenas de T;1562 Povos indígenas de T;1574 Povos indígenas de T
Kashgar 75.99 39.47|1550 Canato de Y;1562 Canato de Y;1574 Canato de Y
Hami 93.5 42.8|1550 Canato de Y;1562 Canato de Y;1574 Canato de Y
Chittagong 91.83 22.35|1550 Reino de Mrauk;1562 Reino de Mrauk;1574 Reino de Mrauk
Mumbai 72.88 19.07|1550 Província do Norte;1562 Província do Norte;1574 Província do Norte
Cochim 76.26 9.95|1550 Praças port;1562 Praças port;1574 Praças port
Quilon 76.6 8.9|1550 Praças port;1562 Praças port;1574 Praças port
Padang 100.4 -0.93|1550 Sultanato de Ac;1562 Sultanato de Ac;1574 Sultanato de Ac
Guam 144.79 13.45|1550 Guam (c;1562 Guam (c;1574 Guam (c
Filadélfia -75.17 39.98|1550 Lenapes;1562 Lenapes;1574 Lenapes
Colônia_do_Sacramento -57.75 -34.42|1550 Vice-Reino do P;1562 Vice-Reino do P;1574 Vice-Reino do P
Cafayate -65.98 -26.07|1550 Vales;1562 Vales;1574 Vales
Ayawaso -0.28 5.68|1550 Reino de Acra;1562 Reino de Acra;1574 Reino de Acra
Pungo_Andongo 15.58 -9.67|1550 Reino do Nd;1562 Reino do Nd;1574 Reino do Nd
Bulawayo 28.58 -20.15|1550 Reino de Butua;1562 Reino de Butua;1574 Reino de Butua
Pristina 21.17 42.66|1550 Império Otomano;1562 Império Otomano;1574 Império Otomano
Podgorica 19.26 42.44|1550 Império Otomano;1562 Império Otomano;1574 Império Otomano
Bratislava_44 17.11 48.15|1550 Monarquia;1562 Monarquia;1574 Monarquia
São_Tomé_de_Meliapor 80.25 13.02|1550 São Tomé de Meliapor (Portugal;1562 São Tomé de Meliapor (Portugal;1574 São Tomé de Meliapor (Portugal
Sarajevo 18.41 43.86|1550 Império Oto;1562 Império Oto;1574 Império Oto
Zagreb 15.98 45.81|1550 Monarquia;1562 Monarquia;1574 Monarquia
Mostar 17.81 43.34|1550 Império Oto;1562 Império Oto;1574 Império Oto
Split 16.45 43.52|1550 República de Ven;1562 República de Ven;1574 República de Ven
Dubrovnik 18.1 42.65|1550 República de Rag;1562 República de Rag;1574 República de Rag
Lefkada 20.7 38.75|1550 Império Oto;1562 Império Oto;1574 Império Oto
Corfu 19.9 39.6|1550 República de Ven;1562 República de Ven;1574 República de Ven
Tessalônica 22.95 40.65|1550 Império Oto;1562 Império Oto;1574 Império Oto
Iași 27.59 47.16|1550 Principado da Mol;1562 Principado da Mol;1574 Principado da Mol
Bucareste 26.1 44.43|1550 Principado da Val;1562 Principado da Val;1574 Principado da Val
Abakan 91.4 53.7|1550 Quirguizes;1562 Quirguizes;1574 Quirguizes
Urga 106.9 47.92|1550 Mongóis;1562 Mongóis;1574 Mongóis
Milão 9.19 45.46|1550 Espanha;1562 Espanha;1574 Espanha
Gênova 8.93 44.41|1550 República de Gên;1562 República de Gên;1574 República de Gên
Madri -3.7 40.42|1550 Espanha;1562 Espanha;1574 Espanha
Isfahan 51.67 32.65|1550 Pérsia;1562 Pérsia;1574 Pérsia
Saigon 106.7 10.78|1550 Reino do Camb;1562 Reino do Camb;1574 Reino do Camb
Nojpetén -89.89 16.93|1550 Reino Itzá;1562 Reino Itzá;1574 Reino Itzá
Havana -82.38 23.13|1550 Cuba/Capitania;1562 Cuba/Capitania;1574 Cuba/Capitania
Lima -77.03 -12.05|1550 Vice-Reino do Pe;1562 Vice-Reino do Pe;1574 Vice-Reino do Pe
Santiago -70.65 -33.45|1550 Capitania-Geral do Ch;1562 Capitania-Geral do Ch;1574 Capitania-Geral do Ch
Hotin 26.49 48.51|1550 Principado da Moldávia;1562 Principado da Moldávia;1574 Principado da Moldávia
Lêucade 20.7 38.83|1550 Império Oto;1562 Império Oto;1574 Império Oto
Machilipatnam 81.14 16.19|1550 Sultanato de Gol;1562 Sultanato de Gol;1574 Sultanato de Gol
Hyderabad_Decão 78.47 17.38|1550 Sultanato de Gol;1562 Sultanato de Gol;1574 Sultanato de Gol
Petropavlovsk-Kamchatski 158.65 53.02|1550 Itelmenes;1562 Itelmenes;1574 Itelmenes
Bencoolen 102.26 -3.8|1550 Sumatra;1562 Sumatra;1574 Sumatra
Lexington -84.5 38.04|1550 Vale do Ohio;1562 Vale do Ohio;1574 Vale do Ohio
Columbus -83.0 39.96|1550 Vale do Ohio;1562 Vale do Ohio;1574 Vale do Ohio
Alessandria 8.61 44.91|1550 Espanha;1562 Espanha;1574 Espanha
Barcelonnette 6.65 44.39|1550 Ducado de Sab;1562 Ducado de Sab;1574 Ducado de Sab
Finale 8.34 44.17|1550 Espanha;1562 Espanha;1574 Espanha
Cagliari 9.11 39.22|1550 Espanha;1562 Espanha;1574 Espanha
Palermo 13.36 38.12|1550 Espanha;1562 Espanha;1574 Espanha
Merano 11.16 46.67|1550 Monarquia;1562 Monarquia;1574 Monarquia
Liège 5.57 50.64|1550 Principado-Bispado de Liège;1562 Principado-Bispado de Liège;1574 Principado-Bispado de Liège
Celle 10.08 52.62|1550 Principado de Lun;1562 Principado de Lun;1574 Principado de Lun
Kiel 10.13 54.32|1550 Ducado de Hol;1562 Ducado de Hol;1574 Ducado de Hol
Quedlinburg 11.15 51.79|1550 Estados men;1562 Estados men;1574 Estados men
Nordhausen 10.79 51.5|1550 Estados men;1562 Estados men;1574 Estados men
Neuchâtel 6.93 47.0|1550 Principado de Neu;1562 Principado de Neu;1574 Principado de Neu
Mahón 4.26 39.88|1550 Espanha;1562 Espanha;1574 Espanha
Vyborg 28.73 60.71|1550 Suécia;1562 Suécia;1574 Suécia
Turku 22.27 60.45|1550 Suécia;1562 Suécia;1574 Suécia
Estocolmo 18.07 59.33|1550 Suécia;1562 Suécia;1574 Suécia
Luang_Prabang 102.14 19.89|1550 Reino de Lan;1562 Reino de Lan;1574 Reino de Lan
Paramushir 155.8 50.35|1550 Ainus;1562 Ainus;1574 Ainus
Simushir 152.0 47.0|1550 Ainus;1562 Ainus;1574 Ainus
Kunashir 145.9 44.15|1550 Ainus;1562 Ainus;1574 Ainus
Novara 8.62 45.45|1550 Espanha;1562 Espanha;1574 Espanha
Vigevano 8.86 45.32|1550 Espanha;1562 Espanha;1574 Espanha
Sassari 8.56 40.73|1550 Espanha;1562 Espanha;1574 Espanha
Bari 16.87 41.1|1550 Espanha;1562 Espanha;1574 Espanha
Orbetello 11.21 42.46|1550 Espanha;1562 Espanha;1574 Espanha
Helsinque 24.94 60.17|1550 Suécia;1562 Suécia;1574 Suécia
Savonlinna 28.88 61.87|1550 Suécia;1562 Suécia;1574 Suécia
Kythira 23.0 36.2|1550 República de Ven;1562 República de Ven;1574 República de Ven
Nassau -77.35 25.06|1550 Bahamas;1562 Bahamas;1574 Bahamas
Ha_Tien 104.49 10.38|1550 Reino do Cam;1562 Reino do Cam;1574 Reino do Cam
Champasak 105.87 14.89|1550 Reino de Lan;1562 Reino de Lan;1574 Reino de Lan
Anadyr 177.0 64.8|1550 Chukotka;1562 Chukotka;1574 Chukotka
Barnaul 83.77 53.35|1550 Altai;1562 Altai;1574 Altai
Iqaluit -68.52 63.75|1550 Inuítes;1562 Inuítes;1574 Inuítes
Kuujjuaq -68.4 58.1|1550 Innus;1562 Innus;1574 Innus
Parma 10.33 44.8|1550 Ducado de Parma (Far;1562 Ducado de Parma (Far;1574 Ducado de Parma (Far
Corte 9.15 42.31|1550 República de Gên;1562 República de Gên;1574 República de Gên
Hanau 8.92 50.13|1550 Condado de Han;1562 Condado de Han;1574 Condado de Han
Kragujevac 20.92 44.02|1550 Império Oto;1562 Império Oto;1574 Império Oto
Craiova 23.8 44.32|1550 Principado da Val;1562 Principado da Val;1574 Principado da Val
Imotski 17.21 43.45|1550 Império Oto;1562 Império Oto;1574 Império Oto
San_Sebastián -1.98 43.32|1550 Reino da Esp/Espanha;1562 Reino da Esp/Espanha;1574 Reino da Esp/Espanha
Rasht 49.58 37.28|1550 Pérsia;1562 Pérsia;1574 Pérsia
Shiraz 52.54 29.6|1550 Pérsia;1562 Pérsia;1574 Pérsia
Teerã 51.40 35.69|1550 Pérsia;1562 Pérsia;1574 Pérsia
Kerman 57.08 30.28|1550 Pérsia;1562 Pérsia;1574 Pérsia
Gorgan 54.44 36.84|1550 Pérsia;1562 Pérsia;1574 Pérsia
Trivandrum 76.94 8.52|1550 Reino de Ven;1562 Reino de Ven;1574 Reino de Ven
Sambalpur 83.97 21.47|1550 Reino de Sam;1562 Reino de Sam;1574 Reino de Sam
Balangir 83.49 20.72|1550 Reino de Sam;1562 Reino de Sam;1574 Reino de Sam
Bhawanipatna 83.16 19.91|1550 Reino de Kal;1562 Reino de Kal;1574 Reino de Kal
Petropavl 69.15 54.0|1550 Canato Caz/Czar;1562 Canato Caz/Czar;1574 Canato Caz/Czar
Aktobe 57.2 50.28|1550 Canato Caz;1562 Canato Caz;1574 Canato Caz
Siak 102.05 0.8|1550 Sultanato de Joh;1562 Sultanato de Joh;1574 Sultanato de Joh
Vĩnh_Long 105.97 10.25|1550 Reino do Cam;1562 Reino do Cam;1574 Reino do Cam
Cần_Thơ 105.78 10.04|1550 Reino do Cam;1562 Reino do Cam;1574 Reino do Cam
Ouidah 2.09 6.4|1550 Reino de Uid;1562 Reino de Uid;1574 Reino de Uid
Allada 2.15 6.66|1550 Reino de All;1562 Reino de All;1574 Reino de All
Nsawam -0.35 5.81|1550 Reino de Akw;1562 Reino de Akw;1574 Reino de Akw
Labé -12.28 11.32|1550 Povos;1562 Povos;1574 Povos
Tiberíades 35.53 32.79|1550 Império Oto;1562 Império Oto;1574 Império Oto
Riad 46.72 24.63|1550 Tribos;1562 Tribos;1574 Tribos
Natchez -91.4 31.56|1550 Natchez;1562 Natchez;1574 Natchez
Bogotá -74.08 4.61|1550 Vice-Reino do Peru;1562 Vice-Reino do Peru;1574 Vice-Reino do Peru
Caracas -66.9 10.48|1550 Províncias da V;1562 Províncias da V;1574 Províncias da V
Assunção -57.6 -25.3|1550 Vice-Reino do Peru;1562 Vice-Reino do Peru;1574 Vice-Reino do Peru
Rosário -60.65 -32.95|1550 Vice-Reino do Peru;1562 Vice-Reino do Peru;1574 Vice-Reino do Peru
Vila_Boa_de_Goiás -50.14 -15.93|1550 Povos;1562 Povos;1574 Povos
Nuuk -51.74 64.18|1550 Groenlândia (in;1562 Groenlândia (in;1574 Groenlândia (in
Brod 18.0 45.1|1550 Império Oto/Monarquia;1562 Império Oto/Monarquia;1574 Império Oto/Monarquia
Orenburg 55.1 51.77|1550 Czarado;1562 Czarado;1574 Czarado
Swellendam 20.44 -34.02|1550 Povos coi;1562 Povos coi;1574 Povos coi
Dresden 13.74 51.05|1550 Eleitorado da Sax;1562 Eleitorado da Sax;1574 Eleitorado da Sax
Bakhchysarai 33.86 44.75|1550 Canato da Crim;1562 Canato da Crim;1574 Canato da Crim
Merv 61.83 37.6|1550 Pérsia/Tribos;1562 Pérsia/Tribos;1574 Pérsia/Tribos
Thane 72.97 19.2|1550 Província do N;1562 Província do N;1574 Província do N
Bassein 72.83 19.37|1550 Província do N;1562 Província do N;1574 Província do N
Nagpur 79.09 21.15|1550 Reino de Deo;1562 Reino de Deo;1574 Reino de Deo
Kottayam 76.52 9.59|1550 Principados do c;1562 Principados do c;1574 Principados do c
Katmandu 85.32 27.71|1550 Reinos Malla;1562 Reinos Malla;1574 Reinos Malla
Kirkuk 44.39 35.47|1550 Império Oto;1562 Império Oto;1574 Império Oto
Ras_al-Khaimah 55.96 25.78|1550 Xeicados;1562 Xeicados;1574 Xeicados
Acre 35.08 32.93|1550 Império Oto;1562 Império Oto;1574 Império Oto
Haifa 34.99 32.82|1550 Império Oto;1562 Império Oto;1574 Império Oto
Cairo 31.24 30.04|1550 Egito/Império Oto;1562 Egito/Império Oto;1574 Egito/Império Oto
Girga 31.89 26.34|1550 Egito/Império Oto;1562 Egito/Império Oto;1574 Egito/Império Oto
Bucara 64.42 39.77|1550 Canato de Buk;1562 Canato de Buk;1574 Canato de Buk
Kyzylorda 65.5 44.85|1550 Baixo Syr;1562 Baixo Syr;1574 Baixo Syr
Kuala_Selangor 101.28 3.33|1550 Sultanato de Joh;1562 Sultanato de Joh;1574 Sultanato de Joh
Kyebi -0.55 6.17|1550 Estados ak;1562 Estados ak;1574 Estados ak
Rio_Grande -52.1 -32.03|1550 Povos/Charrua/Minuano;1562 Povos/Charrua/Minuano;1574 Povos/Charrua/Minuano
Santo_Ângelo -54.26 -28.3|1550 Vice-Reino do Peru/Missões;1562 Vice-Reino do Peru/Missões;1574 Vice-Reino do Peru/Missões
Roatán -86.53 16.33|1550 Capitania-Geral da Gua;1562 Capitania-Geral da Gua;1574 Capitania-Geral da Gua
Nioro -9.59 15.23|1550 Povos/Tribos;1562 Povos/Tribos;1574 Povos/Tribos
Porto_Alegre -51.23 -30.03|1550 Povos;1562 Povos;1574 Povos
Baikonur 63.38 45.98|1550 Baixo Syr;1562 Baixo Syr;1574 Baixo Syr
Rivera -55.55 -30.9|1550 Vice-Reino do Peru/Povos;1562 Vice-Reino do Peru/Povos;1574 Vice-Reino do Peru/Povos
Masoller -55.19 -31.16|1550 Vice-Reino do Peru;1562 Vice-Reino do Peru;1574 Vice-Reino do Peru
Encarnação -55.87 -27.3|1550 Vice-Reino do Peru;1562 Vice-Reino do Peru;1574 Vice-Reino do Peru
Hetauda 85.03 27.43|1550 Reino de Makw;1562 Reino de Makw;1574 Reino de Makw
Syracuse -76.15 43.05|1550 Confederação Haud;1562 Confederação Haud;1574 Confederação Haud
Echota -84.2 35.5|1550 Nação Cher;1562 Nação Cher;1574 Nação Cher
Victoria_SC 55.45 -4.62|1550 */-;1562 */-;1574 */-
Port_Stanley -59.79 -51.52|1550 */-/Ilhas Mal;1562 */-/Ilhas Mal;1574 */-/Ilhas Mal
Mulhouse 7.34 47.75|1550 República de Mulhouse;1562 República de Mulhouse;1574 República de Mulhouse
Veneza 12.33 45.44|1550 República de Ven;1562 República de Ven;1574 República de Ven
Lucca 10.5 43.84|1550 República de Luc;1562 República de Luc;1574 República de Luc
Roma 12.48 41.89|1550 Estados Papais;1562 Estados Papais;1574 Estados Papais
La_Valletta 14.51 35.9|1550 Malta;1562 Malta;1574 Malta
Berna 7.45 46.95|1550 Antiga Conf;1562 Antiga Conf;1574 Antiga Conf
Genebra 6.14 46.2|1550 República de Gen;1562 República de Gen;1574 República de Gen
Salzburgo 13.04 47.8|1550 Principado-Arce;1562 Principado-Arce;1574 Principado-Arce
Münster 7.63 51.96|1550 Principado-Bispado de Mün;1562 Principado-Bispado de Mün;1574 Principado-Bispado de Mün
Stuttgart 9.18 48.78|1550 Ducado de Würt;1562 Ducado de Würt;1574 Ducado de Würt
Nuremberg 11.08 49.45|1550 Cidade Livre Imperial de Nur;1562 Cidade Livre Imperial de Nur;1574 Cidade Livre Imperial de Nur
Hamburgo 10.0 53.55|1550 Cidade Livre;1562 Cidade Livre;1574 Cidade Livre
Douglas -4.48 54.15|1550 Senhorio de Man;1562 Senhorio de Man;1574 Senhorio de Man
Cetinje 18.92 42.39|1550 Príncipe-Bispado de Mon;1562 Príncipe-Bispado de Mon;1574 Príncipe-Bispado de Mon
Kherson 32.61 46.64|1550 Canato da Cri/Sich/Império Oto;1562 Canato da Cri/Sich/Império Oto;1574 Canato da Cri/Sich/Império Oto
Istambul 28.98 41.01|1550 Império Oto;1562 Império Oto;1574 Império Oto
Melitopol 35.37 46.85|1550 Canato da Cri;1562 Canato da Cri;1574 Canato da Cri
Kutaisi 42.7 42.25|1550 Reino de Ime;1562 Reino de Ime;1574 Reino de Ime
Damasco 36.29 33.51|1550 Império Oto;1562 Império Oto;1574 Império Oto
Jerusalém 35.23 31.78|1550 Império Oto;1562 Império Oto;1574 Império Oto
Meca 39.82 21.42|1550 Xerifado de Meca;1562 Xerifado de Meca;1574 Xerifado de Meca
Leh 77.58 34.16|1550 Reino de Lad;1562 Reino de Lad;1574 Reino de Lad
Bhuj 69.67 23.25|1550 Reino de Kut;1562 Reino de Kut;1574 Reino de Kut
Ranchi 85.33 23.36|1550 Chefias;1562 Chefias;1574 Chefias
Jabalpur 79.95 23.17|1550 Reino de Gar;1562 Reino de Gar;1574 Reino de Gar
Jagdalpur 82.02 19.08|1550 Reino de Bas;1562 Reino de Bas;1574 Reino de Bas
Jumla 82.18 29.27|1550 Reinos Bai;1562 Reinos Bai;1574 Reinos Bai
Almora 79.66 29.6|1550 Reino de Kum;1562 Reino de Kum;1574 Reino de Kum
Imphal 93.94 24.81|1550 Reino de Man;1562 Reino de Man;1574 Reino de Man
Bangcoc 100.5 13.75|1550 Reino de Ayu;1562 Reino de Ayu;1574 Reino de Ayu
Patani 101.27 6.87|1550 Reino de Ayu/Sultanato de Pat;1562 Reino de Ayu/Sultanato de Pat;1574 Reino de Ayu/Sultanato de Pat
Phnom_Penh 104.92 11.56|1550 Reino do Cam;1562 Reino do Cam;1574 Reino do Cam
Penang 100.33 5.41|1550 Kedah;1562 Kedah;1574 Kedah
Banyuwangi 114.37 -8.22|1550 Reino de Bla;1562 Reino de Bla;1574 Reino de Bla
Jolo 121.0 6.05|1550 Sultanato de Sulu;1562 Sultanato de Sulu;1574 Sultanato de Sulu
Naha 127.68 26.21|1550 Reino de Ry/Reino das Ry/Ryukyu;1562 Reino de Ry/Reino das Ry/Ryukyu;1574 Reino de Ry/Reino das Ry/Ryukyu
El_Jadida -8.5 33.25|1550 Mazagão;1562 Mazagão;1574 Mazagão
Murzuq 13.92 25.92|1550 Fezzan;1562 Fezzan;1574 Fezzan
Sennar 33.57 13.55|1550 Sultanato Funje;1562 Sultanato Funje;1574 Sultanato Funje
El_Obeid 30.22 13.18|1550 Sultanato Fun;1562 Sultanato Fun;1574 Sultanato Fun
Gondar 37.46 12.6|1550 Abissínia;1562 Abissínia;1574 Abissínia
Kilwa 39.51 -8.96|1550 Sultanato de Kil;1562 Sultanato de Kil;1574 Sultanato de Kil
Quelimane 36.89 -17.88|1550 Moçambique/África Oriental Port;1562 Moçambique/África Oriental Port;1574 Moçambique/África Oriental Port
Oió 3.93 7.85|1550 Império de Oió;1562 Império de Oió;1574 Império de Oió
Kano 8.52 12.0|1550 Estados hau;1562 Estados hau;1574 Estados hau
Graaff-Reinet 24.53 -32.25|1550 Povos/Khoi/San;1562 Povos/Khoi/San;1574 Povos/Khoi/San
Antananarivo 47.52 -18.91|1550 Reino/Reinos de Ime;1562 Reino/Reinos de Ime;1574 Reino/Reinos de Ime
Chattanooga -85.31 35.05|1550 Reserva/Nação Che;1562 Reserva/Nação Che;1574 Reserva/Nação Che
San_Francisco -122.42 37.77|1550 */-;1562 */-;1574 */-
San_Diego -117.16 32.72|1550 */-;1562 */-;1574 */-
Guatemala -90.51 14.63|1550 Capitania-Geral da Gua;1562 Capitania-Geral da Gua;1574 Capitania-Geral da Gua
Kingston -76.79 17.97|1550 Jamaica/Índias Ocid;1562 Jamaica/Índias Ocid;1574 Jamaica/Índias Ocid
Santo_Domingo -69.9 18.48|1550 Santo Domingo (E;1562 Santo Domingo (E;1574 Santo Domingo (E
La_Paz -68.15 -16.5|1550 Vice-Reino do Peru;1562 Vice-Reino do Peru;1574 Vice-Reino do Peru
Potosí -65.75 -19.58|1550 Vice-Reino do Peru;1562 Vice-Reino do Peru;1574 Vice-Reino do Peru
Sydney 151.21 -33.87|1550 Povos;1562 Povos;1574 Povos
Alice_Springs 133.88 -23.7|1550 Arrernte;1562 Arrernte;1574 Arrernte
Auckland 174.76 -36.85|1550 Nova Zel;1562 Nova Zel;1574 Nova Zel
Honolulu -157.86 21.31|1550 Reino/Reinos/Ilhas Hav;1562 Reino/Reinos/Ilhas Hav;1574 Reino/Reinos/Ilhas Hav
Papeete -149.57 -17.54|1550 Taiti/Reino/Povos;1562 Taiti/Reino/Povos;1574 Taiti/Reino/Povos'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in re.split(r';(?! )',r):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q in('-','*None') if x in('*','-') else q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
