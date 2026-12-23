"""Prova do bloco 1475-1499: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades53.py [b53-formas.json]"""
import json,re,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b53-formas.json')); S=[s for s in S if s['y0']<=1885]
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
T='''Novgorod 31.27 58.52|1475 República de Nov;1477 República de Nov;1478 Grão-Principado de Mos
Tver 35.9 56.86|1475 Grão-Principado de Tve;1484 Grão-Principado de Tve;1485 Grão-Principado de Mos
Vyatka 49.66 58.6|1475 Terra de Vya;1488 Terra de Vya;1489 Grão-Principado de Mos
Pskov 28.33 57.82|1475 República de Psk;1499 República de Psk
Riazã 39.72 54.62|1475 Grão-Principado de Ria;1499 Grão-Principado de Ria
Moscou 37.62 55.75|1475 Grão-Principado de Mos;1499 Grão-Principado de Mos
Smolensk 32.05 54.78|1475 Grão-Ducado da Lit;1499 Grão-Ducado da Lit
Kiev 30.52 50.45|1475 Grão-Ducado da Lit;1499 Grão-Ducado da Lit
Akkerman 30.35 46.2|1475 Principado da Mol;1483 Principado da Mol;1484 Império Otomano
Kilia 29.26 45.45|1483 Principado da Mol;1484 Império Otomano
Praga 14.42 50.09|1475 Reino da Boê;1499 Reino da Boê
Brno 16.61 49.2|1475 Morávia;1489 Morávia;1490 Reino da Boê
Breslávia 17.03 51.11|1475 Morávia;1489 Morávia;1490 Reino da Boê
Viena 16.37 48.21|1475 Terras dos Hab;1484 Terras dos Hab;1485 Baixa Áustria;1489 Baixa Áustria;1490 Terras dos Hab
Innsbruck 11.39 47.27|1475 Tirol;1489 Tirol;1490 Terras dos Hab
Graz 15.44 47.07|1475 Terras dos Hab;1499 Terras dos Hab
Lienz 12.77 46.83|1475 Condado de Gor;1499 Condado de Gor
Buda 19.04 47.5|1475 Reino da Hun;1499 Reino da Hun
Stuttgart 9.18 48.78|1475 Condado de Wür;1494 Condado de Wür;1495 Ducado de Wür
Dresden 13.74 51.05|1475 Saxônia (Ern;1484 Saxônia (Ern;1485 Ducado da Sax
Wittenberg 12.65 51.87|1484 Saxônia (Ern;1485 Eleitorado da Sax
Estocolmo 18.07 59.33|1475 Suécia;1496 Suécia;1499 Suécia
Berwick -2.01 55.77|1475 Reino da Esc;1481 Reino da Esc;1482 Reino da Ing
Islay -6.2 55.75|1475 Senhorio das;1492 Senhorio das;1493 Reino da Esc
Dijon 5.04 47.32|1475 Estado Bor;1476 Estado Bor;1477 Reino da França
Besançon 6.2 47.0|1475 Estado Bor;1477 Franco;1479 Franco-Condado (oc;1492 Franco-Condado (oc
Bruxelas 4.35 50.85|1475 Estado Bor;1477 Países Baixos Bor;1481 Países Baixos Bor;1482 Países Baixos dos;1499 Países Baixos dos
Arnhem 5.91 51.98|1475 Estado Bor;1477 Ducado de Gue;1480 Ducado de Gue;1481 Países Baixos Bor;1482 Países Baixos dos;1491 Países Baixos dos;1492 Ducado de Gue
Nancy 6.18 48.69|1475 Lorena (oc;1476 Ducado;1499 Ducado
Arras 2.78 50.29|1475 Estado Bor;1477 Reino da França;1491 Reino da França
Amiens 2.3 49.89|1475 Estado Bor;1477 Reino da França
Rennes -1.68 48.11|1475 Ducado da Bre;1490 Ducado da Bre
Aix 5.45 43.53|1475 Condado da Pro;1480 Condado da Pro;1481 Reino da França
Perpinhã 2.9 42.7|1475 Reino da França;1492 Reino da França;1493 Espanha
Burgos -3.7 42.34|1475 Coroa de Cas;1478 Coroa de Cas;1479 Espanha
Saragoça -0.88 41.65|1475 Coroa de Ara;1478 Coroa de Ara;1479 Espanha
Palermo 13.36 38.12|1475 Coroa de Ara;1479 Espanha
Toro -5.39 41.52|1475 Toro e Zam;1476 Coroa de Cas
Granada -3.6 37.18|1475 Emirado de Gra;1491 Emirado de Gra;1492 Espanha
Málaga -4.42 36.72|1475 Emirado de Gra;1486 Emirado de Gra;1487 Espanha
Ronda -5.16 36.74|1484 Emirado de Gra;1485 Espanha
Alhama -3.99 37.0|1481 Emirado de Gra;1482 Espanha
Almería -2.46 36.84|1488 Emirado de Gra;1489 Espanha
Las Palmas -15.45 28.1|1475 Canárias (gua;1482 Canárias (gua;1483 Espanha
Tenerife -16.55 28.35|1475 Canárias (gua;1495 Canárias (gua;1496 Espanha
Melilla -2.95 35.29|1496 Reino O;1497 Reino Oatácida de Fez
Milão 9.19 45.46|1475 Ducado de Milão (Sfo;1498 Ducado de Milão (Sfo;1499 Ducado de Milão (sob
Cremona 10.02 45.13|1475 Ducado de Milão (Sfo;1498 Ducado de Milão (Sfo;1499 República de Ven
Gênova 8.93 44.41|1475 Gênova (sob o du;1478 República de Gên;1487 República de Gên;1488 Gênova (sob o du;1499 Gênova (dom
Pisa 10.4 43.72|1475 República de Flo;1493 República de Flo;1494 República de Pis;1499 República de Pis
Rovigo 11.79 45.07|1475 Ducado de;1481 Ducado de;1482 República de Ven
Rimini 12.57 44.06|1475 Senhorio de Rim;1499 Senhorio de Rim
Forlì 12.04 44.22|1475 Forlì;1480 Imola e;1498 Imola e;1499 Ducado da Rom
Nápoles 14.25 40.85|1475 Reino de Náp;1494 Reino de Náp;1499 Reino de Náp
Otranto 18.49 40.15|1475 Reino de Náp;1480 Império Oto;1481 Reino de Náp;1496 República de Ven
Nicósia 33.36 35.17|1475 Reino de Chipre (Veneza);1488 Reino de Chipre (Veneza);1489 Reino de Chipre (Veneza)
Rodes 28.22 36.43|1475 Rodes;1499 Rodes
Lepanto 21.83 38.39|1475 República de Ven;1498 República de Ven;1499 Império Oto
Modon 21.7 36.85|1475 República de Ven;1499 República de Ven
Cefalônia 20.55 38.2|1475 Condado Pal;1478 Condado Pal;1479 Império Oto;1499 Império Oto
Zacinto 20.85 37.78|1478 Condado Pal;1479 Império Oto;1483 República de Ven
Shkodër 19.51 42.07|1475 República de Ven;1478 República de Ven;1479 Império Oto
Krujë 19.79 41.51|1477 República de Ven;1478 Império Oto
Cetinje 18.92 42.39|1475 Principado da Zet;1495 Principado da Zet;1496 Império Oto
Belgrado 20.46 44.82|1475 Reino da Hun;1499 Reino da Hun
Constantinopla 28.97 41.01|1475 Império Oto;1499 Império Oto
Caffa 35.38 45.03|1475 Império Oto;1499 Império Oto
Tabriz 46.29 38.08|1475 Confederação Aq Qoyunlu;1499 Confederação Aq Qoyunlu
Herat 62.2 34.35|1475 Sultanato Timúrida de Herat;1499 Sultanato Timúrida de Herat
Samarcanda 66.97 39.65|1475 Samarcanda;1499 Samarcanda
Cairo 31.24 30.05|1475 Sultanato Mam;1499 Sultanato Mam
Damasco 36.29 33.51|1475 Sultanato Mam;1499 Sultanato Mam
Kashgar 75.99 39.47|1475 Mogul;1479 Mogul;1480 Kashgar
Délhi 77.21 28.65|1475 Sultanato de Dél;1499 Sultanato de Dél
Jaunpur 82.68 25.75|1475 Sultanato de Jau;1478 Sultanato de Jau;1480 Sultanato de Dél
Bidar 77.52 17.91|1475 Sultanato Bah;1489 Sultanato Bah;1490 Sultanato Bah
Champaner 73.53 22.48|1475 Reino de Cham;1483 Reino de Cham;1484 Sultanato de Guzerate
Catmandu 85.32 27.71|1475 Reino Mal;1481 Reino Mal;1482 Reinos Mal
Pequim 116.4 39.9|1475 Dinastia Ming;1499 Dinastia Ming
Vijaya 109.05 13.9|1475 Đại;1499 Đại
Fez -5.0 34.03|1475 Reino O;1499 Reino O
Ceuta -5.31 35.89|1475 Ceuta (Portugal);1499 Ceuta (Portugal)
Songhai 0.04 16.27|1475 Império Son;1499 Império Son
Tenochtitlán -99.13 19.43|1475 Império Ast;1499 Império Ast
Tlaxcala -98.24 19.32|1475 Tlax;1499 Tlax
Cusco -71.97 -13.52|1475 Império Inc;1499 Império Inc
Almaty 76.9 43.25|1475 Mogulistão;1487 Tasquente;1503 Mogulistão;1511 Canato Cazaque;1680 Canato Cazaque;1681 Canato Zungar
Bishkek 74.6 42.87|1475 Mogulistão;1511 Quirguizes do norte;1684 Quirguizes do norte;1685 Canato Zungar
Taraz 71.4 42.9|1475 Canato Cazaque;1684 Canato Cazaque;1685 Canato Zungar
Yining 81.3 43.9|1475 Mogulistão;1510 Mogulistão;1511 Oirates
Oujda -1.9 34.68|1475 Reino Oatácida;1548 Reino Oatácida;1549 Sultanato Saadiano
Derbent 48.29 42.06|1475 Xirvan;1508 Xirvan;1509 Pérsia
Leeuwarden 5.8 53.2|1475 Frísia (com;1497 Frísia (com;1498 Frísia (gov
Zaqatala 46.65 41.62|1475 Reinos de Kartli;1615 Reinos de Kartli;1616 Comunidades livres
Cetinje 18.92 42.39|1475 Principado da Zeta;1495 Principado da Zeta;1496 Império Otomano;1516 Príncipe-Bispado
Samarinda 117.1 -0.5|1475 Reino de Kutai;1574 Reino de Kutai;1575 Sultanato de Kutai
Vladikavkaz 44.68 43.02|1475 Ossétia;1773 Ossétia;1774 Império Russo
Makhachkala 47.4 42.98|1475 Chechênia e Dag;1700 Chechênia e Dag;1812 Chechênia e Dag;1813 Império Russo
Chania 24.02 35.5|1475 República de Veneza;1644 República de Veneza;1645 Império Otomano
Heraklion 25.14 35.33|1475 República de Veneza;1668 República de Veneza;1669 Império Otomano
Marib 45.32 15.46|1475 Tribos árabes;1546 Tribos árabes;1547 Império Otomano
Voznesensk 31.33 47.57|1475 Campos Selvagens;1491 Campos Selvagens;1492 Canato da Crimeia;1537 Canato da Crimeia;1538 Império Otomano
Artvin 41.82 41.18|1475 Atabegado de Samtskhe;1550 Atabegado de Samtskhe;1551 Império Otomano
Batumi 41.68 41.62|1475 Principado da Gúria;1546 Principado da Gúria;1547 Império Otomano
Perm 56.25 58.0|1475 Bashkíria;1556 Bashkíria;1557 Czarado da Rússia
Cherdyn 56.48 60.4|1475 Grão-Principado de Moscou
Taghaza -5.0 23.6|1475 Tribos mouras;1492 Tribos mouras;1493 Império Songai
Finale 8.34 44.17|1475 Marquesado de Finale;1601 Marquesado de Finale;1602 Espanha
Stavropol 42.0 45.05|1475 Grande Horda;1501 Grande Horda;1502 Grande Horda Nogai
Bela 66.3 26.23|1475 Chefias brahuis;1591 Chefias brahuis;1592 Império Mogol
Messina 15.55 38.19|1475 Coroa de Ara;1478 Coroa de Ara;1499 Espanha
Trapani 12.55 38.0|1475 Coroa de Ara;1499 Espanha
Sudak 34.97 44.85|1475 Império Oto;1499 Império Oto
Balaklava 33.6 44.52|1475 Império Oto;1499 Império Oto
Kerch 36.47 45.35|1475 Império Oto;1499 Império Oto
Bakhchisarai 33.86 44.75|1475 Canato da Cri;1499 Canato da Cri
Ronda -5.16 36.74|1484 Emirado de Gra;1485 Espanha
Vélez-Málaga -4.1 36.78|1486 Emirado de Gra;1487 Espanha
Almería -2.46 36.84|1488 Emirado de Gra;1489 Espanha
Budva 18.86 42.3|1475 República de Ven;1499 República de Ven
Merv 62.0 37.66|1475 Sultanato Tim;1499 Sultanato Tim
Pau -0.37 43.3|1475 Béarn;1499 Béarn
Saint-Jean-Pied-de-Port -1.24 43.16|1475 Reino de Navarra;1499 Reino de Navarra
Veliky_Ustyug 46.3 60.76|1475 Grão-Principado de Mos;1499 Grão-Principado de Mos
Brindisi 17.94 40.63|1475 Reino de Nápoles (dinastia de Aragão);1487 Reino de Nápoles (dinastia de Aragão);1499 República de Ven
Kandahar 65.71 31.61|1475 Sultanato Timúrida de Herat;1487 Sultanato Timúrida de Herat;1499 Cabul e Kan
Bukhara 64.42 39.77|1475 Samarcanda (timúridas);1487 Samarcanda (timúridas);1499 Samarcanda (timúridas)
Tasquente 69.28 41.31|1475 Fergana (timúridas);1487 Tasquente;1499 Tasquente
Hami 93.51 42.83|1475 Mogulistão (Yunus Khan);1487 Hami;1499 Hami
Goa 73.9 15.49|1475 Sultanato Bahmânida;1487 Sultanato Bahmânida;1499 Sultanato de Bij
Patna 85.14 25.59|1475 Sultanato de Jaunpur (Sharqi);1487 Sultanato de Jaunpur (Sharqi);1499 Sultanato de Dél
Guwahati 91.74 26.14|1475 Reino de Kamata (Khen);1487 Reino de Kamata (Khen);1499 Sultanato de Bengala (dinastia Hussain S
Kharkiv 36.23 49.99|1475 Grão-Ducado da Lituânia;1487 Grão-Ducado da Lituânia;1499 Grão-Ducado da Lituânia
Mortara 8.74 45.25|1475 Ducado de Milão (Sforza);1487 Ducado de Milão (Sforza);1499 Ducado de Milão (sob a França)
Alessandria 8.61 44.91|1475 Ducado de Milão (Sforza);1487 Ducado de Milão (Sforza);1499 Ducado de Milão (sob a França)
Novara 8.62 45.45|1475 Ducado de Milão (Sforza);1487 Ducado de Milão (Sforza);1499 Ducado de Milão (sob a França)
Vigevano 8.86 45.32|1475 Ducado de Milão (Sforza);1487 Ducado de Milão (Sforza);1499 Ducado de Milão (sob a França)
Tashkent 69.25 41.3|1475 Fergana (timúridas);1487 Tasquente (cã Mahmud, mogóis);1499 Tasquente (cã Mahmud, mogóis)
Cooch_Behar 89.45 26.32|1475 Reino de Kamata (Khen);1487 Reino de Kamata (Khen);1499 Sultanato de Bengala (dinastia Hussain S
Sondrio 9.87 46.17|1475 Ducado de Milão (Sforza);1487 Ducado de Milão (Sforza);1499 Ducado de Milão (sob a França)
Hyderabad 78.47 17.38|1475 Sultanato Bahmânida;1487 Sultanato Bahmânida;1499 Sultanato Bahmânida (nominal)
Hyderabad_Decão 78.47 17.38|1475 Sultanato Bahmânida;1487 Sultanato Bahmânida;1499 Sultanato Bahmânida (nominal)
Kiel 10.13 54.32|1475 Ducado de Holstein (Dinamarca);1487 Ducado de Holstein (Dinamarca);1499 Schleswig e Holstein (parte de Frederico
Bari 16.87 41.1|1475 Reino de Nápoles (dinastia de Aragão);1487 Reino de Nápoles (dinastia de Aragão);1499 Reino de Nápoles (Frederico de Aragão)
Corte 9.15 42.31|1475 Gênova (sob o duque de Milão);1487 República de Gênova;1499 Gênova (domínio francês)
Bucara 64.42 39.77|1475 Samarcanda (timúridas);1487 Samarcanda (timúridas);1499 Samarcanda (timúridas)
La_Valletta 14.43 35.89|1475 Coroa de Aragão;1487 Espanha;1499 Espanha
Yverdon 6.64 46.78|1475 Vaud (ocupação suíça);1487 Ducado de Sab;1499 Ducado de Sab
Weimar 11.33 50.98|1475 Landgraviato da Turíngia (Guilherme III);1487 Eleitorado da Saxônia (ramo;1499 Eleitorado da Saxônia (ramo
Dhaka 90.41 23.81|1475 Sultanato de Bengala (dinastia Ilyas Sha;1487 Sultanato de Bengala (sultões habshis);1499 Sultanato de Bengala (dinastia Hussain S
Dhaka_Gaur 88.14 25.0|1475 Sultanato de Bengala (dinastia Ilyas Sha;1487 Sultanato de Bengala (sultões habshis);1499 Sultanato de Bengala (dinastia Hussain S
Daca 90.41 23.81|1475 Sultanato de Bengala (dinastia Ilyas Sha;1487 Sultanato de Bengala (sultões habshis);1499 Sultanato de Bengala (dinastia Hussain S
Hooghly 88.39 22.9|1475 Sultanato de Bengala (dinastia Ilyas Sha;1487 Sultanato de Bengala (sultões habshis);1499 Sultanato de Bengala (dinastia Hussain S
Prome 95.22 18.82|1475 Reino de Ava;1487 Reino de Prome;1499 Reino de Prome
Murshidabad 88.27 24.18|1475 Sultanato de Bengala (dinastia Ilyas Sha;1487 Sultanato de Bengala (sultões habshis);1499 Sultanato de Bengala (dinastia Hussain S
Midnapore 87.32 22.42|1475 Sultanato de Bengala (dinastia Ilyas Sha;1487 Sultanato de Bengala (sultões habshis);1499 Sultanato de Bengala (dinastia Hussain S
Altenburg 12.43 50.99|1475 Landgraviato da Turíngia (Guilherme III);1487 Eleitorado da Saxônia (ramo ernestino);1499 Eleitorado da Saxônia (ramo ernestino)
Venlo 6.17 51.37|1475 Estado Borgonhês (Carlos, o Temerário);1487 Países Baixos dos Habsburgo;1499 Ducado de Gueldres
Gota 10.7 50.95|1475 Landgraviato da Turíngia (Guilherme III);1487 Eleitorado da Saxônia (ramo ernestino);1499 Eleitorado da Saxônia (ramo ernestino)
Farrukhabad 79.58 27.40|1475 Sultanato de Jaunpur (Sharqi);1487 Sultanato de Délhi (dinastia Lodi);1499 Sultanato de Délhi (dinastia Lodi)
Lucknow 80.95 26.85|1475 Sultanato de Jaunpur (Sharqi);1487 Sultanato de Délhi (dinastia Lodi);1499 Sultanato de Délhi (dinastia Lodi)
Benares 82.97 25.32|1475 Sultanato de Jaunpur (Sharqi);1487 Sultanato de Délhi (dinastia Lodi);1499 Sultanato de Délhi (dinastia Lodi)
Varanasi 83.0 25.32|1475 Sultanato de Jaunpur (Sharqi);1487 Sultanato de Délhi (dinastia Lodi);1499 Sultanato de Délhi (dinastia Lodi)
Dorogobuzh 33.3 54.91|1475 Grão-Ducado da Lituânia;1487 Grão-Ducado da Lituânia;1499 Grão-Ducado da Lituânia
Starodub 32.77 52.59|1475 Grão-Ducado da Lituânia;1487 Grão-Ducado da Lituânia;1499 Grão-Ducado da Lituânia
Baturyn 32.88 51.34|1475 Grão-Ducado da Lituânia;1487 Grão-Ducado da Lituânia;1499 Grão-Ducado da Lituânia
Hlukhiv 33.91 51.68|1475 Grão-Ducado da Lituânia;1487 Grão-Ducado da Lituânia;1499 Grão-Ducado da Lituânia
São_Petersburgo 30.35 59.93|1475 República de Novgorod;1487 Grão-Principado de Moscou;1499 Grão-Principado de Moscou
Bautzen 14.42 51.18|1475 Morávia, Silésia e Lusácia (Matias Corvi;1487 Morávia, Silésia e Lusácia (Matias Corvi;1499 Reino da Boêmia (Jagelões)
Freiburg 7.85 48.0|1475 Tirol e Áustria Anterior (Sigismundo);1487 Tirol e Áustria Anterior (Sigismundo);1499 Terras dos Habsburgo (Áustria)
Merano 11.16 46.67|1475 Tirol e Áustria Anterior (Sigismundo);1487 Tirol e Áustria Anterior (Sigismundo);1499 Terras dos Habsburgo (Áustria)
Demak 110.64 -6.89|1475 Majapahit (Daha);1487 Sultanato de Dem;1499 Sultanato de Dem
Antuérpia 4.4 51.22|1475 Estado Borgonhês (Carlos, o Temerário);1487 Países Baixos dos Habsburgo;1499 Países Baixos dos Habsburgo
Cambrai 3.24 50.18|1475 Estado Borgonhês (Carlos, o Temerário);1487 Países Baixos dos Habsburgo;1499 Países Baixos dos Habsburgo
Lille 3.06 50.63|1475 Estado Borgonhês (Carlos, o Temerário);1487 Países Baixos dos Habsburgo;1499 Países Baixos dos Habsburgo
Breda_NL 4.78 51.59|1475 Estado Borgonhês (Carlos, o Temerário);1487 Países Baixos dos Habsburgo;1499 Países Baixos dos Habsburgo
Amsterdã 4.9 52.37|1475 Estado Borgonhês (Carlos, o Temerário);1487 Países Baixos dos Habsburgo;1499 Países Baixos dos Habsburgo
Semarang 110.42 -7.1|1475 Majapahit (Daha);1487 Sultanato de Demak;1499 Sultanato de Demak
Bergen_op_Zoom 4.29 51.49|1475 Estado Borgonhês (Carlos, o Temerário);1487 Países Baixos dos Habsburgo;1499 Países Baixos dos Habsburgo
Yogyakarta 110.36 -7.8|1475 Majapahit (Daha);1487 Sultanato de Demak;1499 Sultanato de Demak
Bois-le-Duc 5.3 51.69|1475 Estado Borgonhês (Carlos, o Temerário);1487 Países Baixos dos Habsburgo;1499 Países Baixos dos Habsburgo
Montmédy 5.37 49.52|1475 Estado Borgonhês (Carlos, o Temerário);1487 Países Baixos dos Habsburgo;1499 Países Baixos dos Habsburgo
Ypres 2.88 50.85|1475 Estado Borgonhês (Carlos, o Temerário);1487 Países Baixos dos Habsburgo;1499 Países Baixos dos Habsburgo
Luxemburgo 6.13 49.61|1475 Estado Borgonhês (Carlos, o Temerário);1487 Países Baixos dos Habsburgo;1499 Países Baixos dos Habsburgo
Odawara 139.15 35.26|1475 Outros domínios do Japão (período Sengok;1487 Outros domínios do Japão (período Sengok;1499 Clã Hōjō
Ahmadnagar 74.74 19.1|1475 Sultanato Bahmânida;1487 Sultanato Bahmânida;1499 Sultanato de Ahmadnagar
Kuwait 47.98 29.37|1475 Costa do Cuaite (tribos árabes);1487 Costa do Cuaite (tribos árabes);1499 Costa do Cuaite (tribos árabes)
Port_of_Spain -61.51 10.65|1475 Povos indígenas;1487 Povos indígenas;1499 Trinidad (povos indígenas
Barcelona 2.15 41.4|1475 Coroa de Aragão;1487 Espanha;1499 Espanha
Daulatabad 75.21 19.94|1475 Sultanato Bahmânida;1487 Sultanato Bahmânida;1499 Sultanato de Ahm
Cirebon 108.56 -6.71|1475 Reino da Sunda (Pajajaran);1487 Sultanato de Cir;1499 Sultanato de Cir
Port-de-Paix -72.83 19.92|1475 Hispaniola (cacicados taínos);1487 Hispaniola (cacicados taínos);1499 Santo Domingo (Espanha)
Cap-Haïtien -72.2 19.76|1475 Hispaniola (cacicados taínos);1487 Hispaniola (cacicados taínos);1499 Santo Domingo (Espanha)
Porto_Príncipe -72.34 18.54|1475 Hispaniola (cacicados taínos);1487 Hispaniola (cacicados taínos);1499 Santo Domingo (Espanha)
Pune 73.86 18.52|1475 Sultanato Bahmânida;1487 Sultanato Bahmânida;1499 Sultanato de Ahm
Nashik 73.79 20.0|1475 Sultanato Bahmânida;1487 Sultanato Bahmânida;1499 Sultanato de Ahm
Raigad 73.44 18.23|1475 Sultanato Bahmânida;1487 Sultanato Bahmânida;1499 Sultanato de Ahmadnaga
Porto_Longone 10.4 42.77|1475 Coroa de Aragão;1487 Espanha;1499 Espanha
Golmud 94.9 36.4|1475 Kokonor (tibetanos e mongóis locais);1487 Kokonor (tibetanos e mongóis locais);1499 Kokonor (tibetanos e mongóis locais)
Lefkada 20.7 38.75|1475 Condado Palatino de Cefalônia e Zacinto ;1487 Império Oto;1499 Império Oto
Urga 106.9 47.92|1475 Yuan do Norte (mongóis do norte);1487 Yuan do Norte (mongóis do norte);1499 Yuan do Norte (mongóis do norte)
Madri -3.7 40.42|1475 Coroa de Castela;1487 Espanha;1499 Espanha
Lêucade 20.7 38.83|1475 Condado Palatino de Cefalônia e Zacinto ;1487 Império Oto;1499 Império Oto
Cagliari 9.11 39.22|1475 Coroa de Aragão;1487 Espanha;1499 Espanha
Mahón 4.26 39.88|1475 Coroa de Aragão;1487 Espanha;1499 Espanha
Sassari 8.56 40.73|1475 Coroa de Aragão;1487 Espanha;1499 Espanha
Orbetello 11.21 42.46|1475 Coroa de Aragão;1487 Espanha;1499 Espanha
Imotski 17.21 43.45|1475 Reino da Hungria;1487 Reino da Hungria;1499 Império Oto
San_Sebastián -1.98 43.32|1475 Coroa de Castela;1487 Reino da Esp/Espanha;1499 Reino da Esp/Espanha
Sambalpur 83.97 21.47|1475 Reino de Patna (chauhans);1487 Reino de Patna (chauhans);1499 Reino de Patna (chauhans)
Balangir 83.49 20.72|1475 Reino de Patna (chauhans);1487 Reino de Patna (chauhans);1499 Reino de Patna (chauhans)
Nsawam -0.35 5.81|1475 Acãs de Akwamu (chefias);1487 Acãs de Akwamu (chefias);1499 Acãs de Akwamu (chefias)
Nagpur 79.09 21.15|1475 Chefias gonds de Deogarh;1487 Chefias gonds de Deogarh;1499 Chefias gonds de Deogarh
Katmandu 85.32 27.71|1475 Reino Malla (Yaksha Malla);1487 Reinos Malla;1499 Reinos Malla
Kherson 32.61 46.64|1475 Campos Selvagens (estepe);1487 Campos Selvagens (estepe);1499 Canato da Cri/Sich/Império Oto
Santo_Domingo -69.9 18.48|1475 Hispaniola (cacicados taínos);1487 Hispaniola (cacicados taínos);1499 Santo Domingo (E
Königsberg 20.51 54.71|1475 Estado da Ordem;1487 Estado da Ordem;1499 Estado da Ordem
Varsóvia 21.01 52.23|1475 Ducado da Mas;1487 Ducado da Mas;1499 Ducado da Mas
Durazzo 19.46 41.33|1475 República de Ven;1487 República de Ven;1499 República de Ven
Parma 10.33 44.8|1475 Ducado de Milão;1487 Ducado de Milão;1499 Ducado de Milão
Pádua 11.88 45.41|1475 República de Ven;1487 República de Ven;1499 República de Ven
Faenza 11.88 44.29|1475 Faenza;1487 Faenza;1499 Faenza
Ravena 12.2 44.42|1475 República de Ven;1487 República de Ven;1499 República de Ven
Bolonha 11.34 44.49|1475 Bolonha;1487 Bolonha;1499 Bolonha
Módena 10.93 44.65|1475 Ducado de;1487 Ducado de;1499 Ducado de
Pamplona -1.64 42.81|1475 Reino de Nav;1487 Reino de Nav;1499 Reino de Nav
Tournai 3.39 50.61|1475 Reino da França;1487 Reino da França;1499 Reino da França
Groninga 6.57 53.22|1475 Groninga e;1487 Groninga e;1499 Groninga e
Utrecht 5.12 52.09|1475 Principado-Bispado de Utr;1487 Principado-Bispado de Utr;1499 Principado-Bispado de Utr
Basileia 7.59 47.55|1475 Cidade Livre;1487 Cidade Livre;1499 Cidade Livre
Lugano 8.95 46.01|1475 Ducado de Milão;1487 Ducado de Milão;1499 Ducado de Milão
Landshut 12.15 48.54|1475 Ducado da Baviera-Lan;1487 Ducado da Baviera-Lan;1499 Ducado da Baviera-Lan
Munique 11.58 48.14|1475 Ducado da Baviera-Mun;1487 Ducado da Baviera-Mun;1499 Ducado da Baviera-Mun
Kufstein 12.17 47.58|1475 Ducado da Baviera-Lan;1487 Ducado da Baviera-Lan;1499 Ducado da Baviera-Lan
Cleves 6.14 51.79|1475 Ducado de Cle;1487 Ducado de Cle;1499 Ducado de Cle
Düsseldorf 6.78 51.23|1475 Ducados de Jülich e;1487 Ducados de Jülich e;1499 Ducados de Jülich e
Marrakech -7.99 31.63|1475 Emirado de Mar;1487 Emirado de Mar;1499 Emirado de Mar
Orã -0.64 35.7|1475 Reino Zia;1487 Reino Zia;1499 Reino Zia
Bugia 5.07 36.75|1475 Reino Haf;1487 Reino Haf;1499 Reino Haf
Argel 3.02 36.72|1475 Argel (Tha;1487 Argel (Tha;1499 Argel (Tha
Tlemcen -1.31 34.88|1475 Reino Zia;1487 Reino Zia;1499 Reino Zia
Constantina 6.61 36.36|1475 Reino Haf;1487 Reino Haf;1499 Reino Haf
Túnis 10.1 36.78|1475 Reino Haf;1487 Reino Haf;1499 Reino Haf
Meca 39.83 21.42|1475 Xerifado de Meca (vas;1487 Xerifado de Meca (vas;1499 Xerifado de Meca (vas
Maraş 36.93 37.58|1475 Beilhique de Dul;1487 Beilhique de Dul;1499 Beilhique de Dul
Adana 35.32 37.0|1475 Beilhique de Ram;1487 Beilhique de Ram;1499 Beilhique de Ram
Diyarbakır 40.24 37.91|1475 Confederação Aq;1487 Confederação Aq;1499 Confederação Aq
Van 43.38 38.5|1475 Confederação Aq;1487 Confederação Aq;1499 Confederação Aq
Isfahan 51.67 32.65|1475 Confederação Aq;1487 Confederação Aq;1499 Confederação Aq
Sari 53.06 36.57|1475 Principados do Cás;1487 Principados do Cás;1499 Principados do Cás
Mashhad 59.6 36.3|1475 Sultanato Tim;1487 Sultanato Tim;1499 Sultanato Tim
Bagdá 44.37 33.31|1475 Confederação Aq;1487 Confederação Aq;1499 Confederação Aq
Erevan 44.51 40.18|1475 Confederação Aq;1487 Confederação Aq;1499 Confederação Aq
Cabul 69.17 34.53|1475 Cabul;1487 Cabul;1499 Cabul
Balkh 66.9 36.76|1475 Sultanato Tim;1487 Sultanato Tim;1499 Sultanato Tim
Samarkand 66.96 39.65|1475 Samarcanda;1487 Samarcanda;1499 Samarcanda
Andijan 72.34 40.78|1475 Fergana;1487 Fergana;1499 Fergana
Turfan 89.18 42.95|1475 Mogulistão;1487 Mogulistão;1499 Mogulistão
Astracã 48.03 46.35|1475 Grande Horda;1487 Grande Horda;1499 Grande Horda
Gwalior 78.18 26.22|1475 Reino de Gwa;1487 Reino de Gwa;1499 Reino de Gwa
Chanderi 78.14 24.71|1475 Sultanato de Mal;1487 Sultanato de Mal;1499 Sultanato de Mal
Mandu 75.4 22.36|1475 Sultanato de Mal;1487 Sultanato de Mal;1499 Sultanato de Mal
Thatta 67.92 24.75|1475 Sind (dinastia Sam;1487 Sind (dinastia Sam;1499 Sind (dinastia Sam
Golconda 78.4 17.38|1475 Sultanato Bah;1487 Sultanato Bah;1499 Sultanato Bah
Sadiya 95.67 27.83|1475 Reino Chu;1487 Reino Chu;1499 Reino Chu
Kandy 80.63 7.29|1475 Reino de Kan;1487 Reino de Kan;1499 Reino de Kan
Kalutara 79.96 6.58|1475 Reino de Kotte;1487 Reino de Kotte;1499 Reino de Kotte
Ratnapura 80.4 6.68|1475 Reino de Kotte;1487 Reino de Kotte;1499 Reino de Kotte
Toungoo 96.43 18.94|1475 Reino de Ava;1487 Reino de Ava;1499 Reino de Ava
Pegu 96.48 17.34|1475 Reino de Han;1487 Reino de Han;1499 Reino de Han
Malaca 102.25 2.2|1475 Sultanato de Mal;1487 Sultanato de Mal;1499 Sultanato de Mal
Johor Bahru 103.74 1.5|1475 Sultanato de Mal;1487 Sultanato de Mal;1499 Sultanato de Mal
Pasai 97.15 5.1|1475 Reinos do nor;1487 Reinos do nor;1499 Reinos do nor
Hanói 105.85 21.03|1475 Đại Việt (dinastia Lê);1487 Đại Việt (dinastia Lê);1499 Đại Việt (dinastia Lê)
Muscat 58.55 23.55|1475 Reino de Orm;1487 Reino de Orm;1499 Reino de Orm
Manama 50.55 26.15|1475 Bahrein (Sul;1487 Bahrein (Sul;1499 Bahrein (Sul
Áden 45.03 12.79|1475 Sultanato Taí;1487 Sultanato Taí;1499 Sultanato Taí
Saná 44.2 15.35|1475 Imamato;1487 Imamato;1499 Imamato
Soba 32.68 15.52|1475 Reino de Aló;1487 Reino de Aló;1499 Reino de Aló
Tenochtitlan -99.13 19.43|1475 Império Ast;1487 Império Ast;1499 Império Ast
Tzintzuntzan -101.58 19.63|1475 Reino Pur;1487 Reino Pur;1499 Reino Pur
Mérida (T'hó) -89.62 20.97|1475 Chakán;1487 Chakán;1499 Chakán
Chichén -88.57 20.68|1475 Cupul;1487 Cupul;1499 Cupul
Chetumal -88.3 18.5|1475 Chetumal;1487 Chetumal;1499 Chetumal
Quito -78.51 -0.22|1475 Império Inca;1487 Império Inca;1499 Império Inca
Lima -77.03 -12.05|1475 Império Inca;1487 Império Inca;1499 Império Inca
Camerino 13.07 43.14|1475 Senhorio de Camerino;1487 Senhorio de Camerino;1499 Senhorio de Camerino
Baçorá 47.78 30.51|1475 Emirado de Baç;1487 Emirado de Baç;1499 Emirado de Baç
Raigama 80.1 6.7|1475 Reino de Kotte;1487 Reino de Kotte;1499 Reino de Kotte
Marraquexe -7.99 31.63|1475 Emirado de Marraquexe (Hintata);1487 Emirado de Marraquexe (Hintata);1499 Emirado de Marraquexe (Hintata)
Zabid 43.32 14.2|1475 Sultanato Taírida do Iêmen;1487 Sultanato Taírida do Iêmen;1499 Sultanato Taírida do Iêmen
Cidade_do_México -99.13 19.43|1475 Império Asteca;1487 Império Asteca;1499 Império Asteca
Guatemala -90.73 14.56|1475 América Central (estados maias e outros ;1487 América Central (estados maias e outros ;1499 América Central (estados maias e outros 
Santa_Marta -74.2 11.23|1475 Kogui/Kaggabba;1487 Kogui/Kaggabba;1499 Kogui/Kaggabba
Panamá -79.52 8.98|1475 Povos indígenas;1487 Povos indígenas;1499 Povos indígenas
Taungu 96.43 18.94|1475 Reino de Ava;1487 Reino de Ava;1499 Reino de Ava
Agadir -9.55 30.42|1475 Chefias do Sus;1487 Chefias do Sus;1499 Chefias do Sus
Sana 44.21 15.35|1475 Imamato zaidita do Iêmen;1487 Imamato zaidita do Iêmen;1499 Imamato zaidita do Iêmen
Providência -81.37 13.35|1475 Muíscas e outros povos indígenas;1487 Muíscas e outros povos indígenas;1499 Muíscas e outros povos indígenas
Aden 45.03 12.79|1475 Sultanato Taírida do Iêmen;1487 Sultanato Taírida do Iêmen;1499 Sultanato Taírida do Iêmen
Moca 43.25 13.32|1475 Sultanato Taírida do Iêmen;1487 Sultanato Taírida do Iêmen;1499 Sultanato Taírida do Iêmen
Siak 102.05 0.8|1475 Sultanato de Malaca;1487 Sultanato de Malaca;1499 Sultanato de Malaca
Orenburg 55.1 51.77|1475 Grande Horda Nogai;1487 Grande Horda Nogai;1499 Grande Horda Nogai
Kirkuk 44.39 35.47|1475 Confederação Aq Qoyunlu;1487 Confederação Aq Qoyunlu;1499 Confederação Aq Qoyunlu
Kuala_Selangor 101.28 3.33|1475 Sultanato de Malaca;1487 Sultanato de Malaca;1499 Sultanato de Malaca
Roatán -86.53 16.33|1475 América Central (estados maias e outros ;1487 América Central (estados maias e outros ;1499 América Central (estados maias e outros 
Bejaia 5.07 36.75|1475 Reino Haféssida de Túnis;1487 Reino Haféssida de Túnis;1499 Reino Haféssida de Túnis
Galle 80.22 6.06|1475 Reino de Kotte;1487 Reino de Kotte;1499 Reino de Kotte
Hyderabad-Sind 68.37 25.39|1475 Sind (dinastia Samma);1487 Sind (dinastia Samma);1499 Sind (dinastia Samma)
Erivã 44.51 40.18|1475 Confederação Aq Qoyunlu;1487 Confederação Aq Qoyunlu;1499 Confederação Aq Qoyunlu
Kapan 46.41 39.2|1475 Confederação Aq Qoyunlu;1487 Confederação Aq Qoyunlu;1499 Confederação Aq Qoyunlu
Tóquio 139.69 35.69|1475 Outros domínios do Japão (período Sengok;1487 Outros domínios do Japão (período Sengok;1499 Outros domínios do Japão (período Sengok
Ardabil 48.29 38.25|1475 Confederação Aq Qoyunlu;1487 Confederação Aq Qoyunlu;1499 Confederação Aq Qoyunlu
Ormuz 56.46 27.09|1475 Reino de Ormuz;1487 Reino de Ormuz;1499 Reino de Ormuz
Mossuril 40.6 -14.95|1475 Povos bantos;1487 Povos bantos;1499 Povos bantos
Marraquexe_45 -7.99 31.63|1475 Emirado de Marraquexe (Hintata);1487 Emirado de Marraquexe (Hintata);1499 Emirado de Marraquexe (Hintata)
Sulzbach 11.75 49.5|1475 Ducado da Baviera-Landshut;1487 Ducado da Baviera-Landshut;1499 Ducado da Baviera-Landshut
Klaipėda 21.13 55.71|1475 Estado da Ordem Teutônica (vassalo da Po;1487 Estado da Ordem Teutônica (vassalo da Po;1499 Estado da Ordem Teutônica (vassalo da Po
Elista 44.27 46.31|1475 Grande Horda;1487 Grande Horda;1499 Grande Horda
Mascate 58.55 23.6|1475 Reino de Ormuz;1487 Reino de Ormuz;1499 Reino de Ormuz
Kingston_Jamaica -76.8 18.02|1475 Jamaica (taínos);1487 Jamaica (taínos);1499 Jamaica (taínos)
Skradin 15.93 43.82|1475 Reino da Hungria;1487 Reino da Hungria;1499 Reino da Hungria
Neuburg 11.18 48.73|1475 Ducado da Baviera-Landshut;1487 Ducado da Baviera-Landshut;1499 Ducado da Baviera-Landshut
Cochim 76.26 9.95|1475 Reino de Cochim;1487 Reino de Cochim;1499 Reino de Cochim
Quilon 76.6 8.9|1475 Principados do centro do Kerala (Kayamku;1487 Principados do centro do Kerala (Kayamku;1499 Principados do centro do Kerala (Kayamku
Pungo_Andongo 15.58 -9.67|1475 Povos bantos;1487 Povos bantos;1499 Povos bantos
São_Tomé_de_Meliapor 80.25 13.02|1475 Império de Vijayanagara;1487 Império de Vijayanagara;1499 Império de Vijayanagara
Nojpetén -89.89 16.93|1475 América Central (estados maias e outros ;1487 América Central (estados maias e outros ;1499 América Central (estados maias e outros 
Machilipatnam 81.14 16.19|1475 Reino de Orissa (Gajapati);1487 Reino de Orissa (Gajapati);1499 Reino de Orissa (Gajapati)
Rasht 49.58 37.28|1475 Principados do Cáspio (Gilan e Mazandara;1487 Principados do Cáspio (Gilan e Mazandara;1499 Principados do Cáspio (Gilan e Mazandara
Shiraz 52.54 29.6|1475 Confederação Aq Qoyunlu;1487 Confederação Aq Qoyunlu;1499 Confederação Aq Qoyunlu
Teerã 51.40 35.69|1475 Confederação Aq Qoyunlu;1487 Confederação Aq Qoyunlu;1499 Confederação Aq Qoyunlu
Kerman 57.08 30.28|1475 Confederação Aq Qoyunlu;1487 Confederação Aq Qoyunlu;1499 Confederação Aq Qoyunlu
Gorgan 54.44 36.84|1475 Sultanato Timúrida de Herat;1487 Sultanato Timúrida de Herat;1499 Sultanato Timúrida de Herat
Ouidah 2.09 6.4|1475 Chefias huedás (Savi);1487 Chefias huedás (Savi);1499 Chefias huedás (Savi)
Tiberíades 35.53 32.79|1475 Sultanato Mameluco;1487 Sultanato Mameluco;1499 Sultanato Mameluco
Acre 35.08 32.93|1475 Sultanato Mameluco;1487 Sultanato Mameluco;1499 Sultanato Mameluco
Haifa 34.99 32.82|1475 Sultanato Mameluco;1487 Sultanato Mameluco;1499 Sultanato Mameluco
Girga 31.89 26.34|1475 Sultanato Mameluco;1487 Sultanato Mameluco;1499 Sultanato Mameluco
Hetauda 85.03 27.43|1475 Reino dos Sen (Palpa e Makwanpur);1487 Reino dos Sen (Palpa e Makwanpur);1499 Reino dos Sen (Palpa e Makwanpur)
Mulhouse 7.34 47.75|1475 Cidade Livre Imperial de Mulhouse;1487 Cidade Livre Imperial de Mulhouse;1499 Cidade Livre Imperial de Mulhouse
El_Jadida -8.5 33.25|1475 Emirado de Marraquexe (Hintata);1487 Emirado de Marraquexe (Hintata);1499 Emirado de Marraquexe (Hintata)
Sennar 33.57 13.55|1475 Reino de Alódia (Soba);1487 Reino de Alódia (Soba);1499 Reino de Alódia (Soba)
El_Obeid 30.22 13.18|1475 Reino de Alódia (Soba);1487 Reino de Alódia (Soba);1499 Reino de Alódia (Soba)
Bratislava 17.11 48.15|1475 Reino da Hun;1487 Reino da Hun;1499 Reino da Hun
Cluj 23.6 46.77|1475 Reino da Hun;1487 Reino da Hun;1499 Reino da Hun
Zagreb 15.98 45.81|1475 Reino da Hun;1487 Reino da Hun;1499 Reino da Hun
Bender 29.48 46.83|1475 Principado da Mol;1487 Principado da Mol;1499 Principado da Mol
Náuplia 22.8 37.57|1475 República de Ven;1487 República de Ven;1499 República de Ven
Naxos 25.45 37.07|1475 Ducado de Naxos;1487 Ducado de Naxos;1499 Ducado de Naxos
Florença 11.26 43.77|1475 República de Flo;1487 República de Flo;1499 República de Flo
Saluzzo 7.49 44.65|1475 Marquesado de Sal;1487 Marquesado de Sal;1499 Marquesado de Sal
Casale 8.45 45.13|1475 Marquesado de Mon;1487 Marquesado de Mon;1499 Marquesado de Mon
Mântua 10.79 45.16|1475 Marquesado de Mân;1487 Marquesado de Mân;1499 Marquesado de Mân
Chambéry 5.92 45.57|1475 Ducado de Sab;1487 Ducado de Sab;1499 Ducado de Sab
Lausanne 6.63 46.52|1475 Principado-Bispado de Lau;1487 Principado-Bispado de Lau;1499 Principado-Bispado de Lau
Genebra 6.14 46.2|1475 Principado-Bispado de Gen;1487 Principado-Bispado de Gen;1499 Principado-Bispado de Gen
Nantes -1.55 47.22|1475 Ducado da Bre;1487 Ducado da Bre;1499 Ducado da Bre
Constança 9.18 47.685|1475 Cidade Livre Imperial de Con;1487 Cidade Livre Imperial de Con;1499 Cidade Livre Imperial de Con
Dublin -6.26 53.35|1475 Senhorio da Irl;1487 Senhorio da Irl;1499 Senhorio da Irl
Shamakhi 48.64 40.63|1475 Xirvan;1487 Xirvan;1499 Xirvan
Shaki 47.17 41.2|1475 Canato de Sha;1487 Canato de Sha;1499 Canato de Sha
Multan 71.47 30.2|1475 Sultanato de Mul;1487 Sultanato de Mul;1499 Sultanato de Mul
Gaur 88.13 24.87|1475 Sultanato de Bengala;1487 Sultanato de Bengala;1499 Sultanato de Bengala
Hampi 76.46 15.34|1475 Império de Vij;1487 Império de Vij;1499 Império de Vij
Ava 95.98 21.86|1475 Reino de Ava;1487 Reino de Ava;1499 Reino de Ava
Kediri 112.01 -7.82|1475 Majapahit;1487 Majapahit;1499 Majapahit
Arzila -6.03 35.46|1475 Arzila;1487 Arzila;1499 Arzila
Montevidéu -56.1 -34.7|1475 Charruas;1487 Charruas;1499 Charruas
Corrientes -58.7 -27.6|1475 Charruas;1487 Charruas;1499 Charruas
Salto -57.5 -31.4|1475 Charruas;1487 Charruas;1499 Charruas
Pinerolo 7.33 44.88|1475 Ducado de Saboia;1487 Ducado de Saboia;1499 Ducado de Saboia
Gex 6.06 46.33|1475 Ducado de Saboia;1487 Ducado de Saboia;1499 Ducado de Saboia
Thonon 6.48 46.37|1475 Ducado de Saboia;1487 Ducado de Saboia;1499 Ducado de Saboia
Szigetvár 17.8 46.05|1475 Reino da Hungria;1487 Reino da Hungria;1499 Reino da Hungria
Lahore 74.34 31.55|1475 Sultanato de Délhi (dinastia Lodi);1487 Sultanato de Délhi (dinastia Lodi);1499 Sultanato de Délhi (dinastia Lodi)
Bago 96.48 17.34|1475 Reino de Hanthawaddy (Pegu);1487 Reino de Hanthawaddy (Pegu);1499 Reino de Hanthawaddy (Pegu)
Gifu 136.76 35.42|1475 Outros domínios do Japão (período Sengok;1487 Outros domínios do Japão (período Sengok;1499 Outros domínios do Japão (período Sengok
La_Goleta 10.305 36.818|1475 Reino Haféssida de Túnis;1487 Reino Haféssida de Túnis;1499 Reino Haféssida de Túnis
Vilcabamba -73.2 -12.9|1475 Império Inca;1487 Império Inca;1499 Império Inca
Salvador -38.5 -12.97|1475 Povos indígenas;1487 Povos indígenas;1499 Povos indígenas
Bourg 5.23 46.2|1475 Ducado de Saboia;1487 Ducado de Saboia;1499 Ducado de Saboia
Fiľakovo 19.82 48.27|1475 Reino da Hungria;1487 Reino da Hungria;1499 Reino da Hungria
Bourg-en-Bresse 5.23 46.2|1475 Ducado de Saboia;1487 Ducado de Saboia;1499 Ducado de Saboia
Brașov 25.6 45.65|1475 Reino da Hungria;1487 Reino da Hungria;1499 Reino da Hungria
Yangon 96.15 16.8|1475 Reino de Hanthawaddy (Pegu);1487 Reino de Hanthawaddy (Pegu);1499 Reino de Hanthawaddy (Pegu)
Lučenec_Sul 19.66 48.2|1475 Reino da Hungria;1487 Reino da Hungria;1499 Reino da Hungria
Košice 21.26 48.72|1475 Reino da Hungria;1487 Reino da Hungria;1499 Reino da Hungria
Palmares -36.05 -9.17|1475 Povos indígenas;1487 Povos indígenas;1499 Povos indígenas
Jacarta 106.83 -6.18|1475 Reino da Sunda (Pajajaran);1487 Reino da Sunda (Pajajaran);1499 Reino da Sunda (Pajajaran)
Karlsruhe 8.4 49.01|1475 Margraviato de Baden;1487 Margraviato de Baden;1499 Margraviato de Baden
Kassa_Košice 21.26 48.72|1475 Reino da Hungria;1487 Reino da Hungria;1499 Reino da Hungria
Satu_Mare 22.88 47.79|1475 Reino da Hungria;1487 Reino da Hungria;1499 Reino da Hungria
Fenestrelle 7.05 45.04|1475 Ducado de Saboia;1487 Ducado de Saboia;1499 Ducado de Saboia
Lugoj 21.9 45.69|1475 Reino da Hungria;1487 Reino da Hungria;1499 Reino da Hungria
Debrecen 21.63 47.53|1475 Reino da Hungria;1487 Reino da Hungria;1499 Reino da Hungria
Bharatpur 77.49 27.22|1475 Sultanato de Délhi (dinastia Lodi);1487 Sultanato de Délhi (dinastia Lodi);1499 Sultanato de Délhi (dinastia Lodi)
Bahawalpur 71.68 29.4|1475 Sultanato de Multan (Langah);1487 Sultanato de Multan (Langah);1499 Sultanato de Multan (Langah)
Delhi 77.21 28.65|1475 Sultanato de Délhi (dinastia Lodi);1487 Sultanato de Délhi (dinastia Lodi);1499 Sultanato de Délhi (dinastia Lodi)
Agra 78.02 27.18|1475 Sultanato de Délhi (dinastia Lodi);1487 Sultanato de Délhi (dinastia Lodi);1499 Sultanato de Délhi (dinastia Lodi)
Ujjain 75.77 23.18|1475 Sultanato de Malwa;1487 Sultanato de Malwa;1499 Sultanato de Malwa
Bareilly 79.42 28.36|1475 Sultanato de Délhi (dinastia Lodi);1487 Sultanato de Délhi (dinastia Lodi);1499 Sultanato de Délhi (dinastia Lodi)
Serang 106.15 -6.15|1475 Reino da Sunda (Pajajaran);1487 Reino da Sunda (Pajajaran);1499 Reino da Sunda (Pajajaran)
Rampur 79.03 28.81|1475 Sultanato de Délhi (dinastia Lodi);1487 Sultanato de Délhi (dinastia Lodi);1499 Sultanato de Délhi (dinastia Lodi)
Patiala 76.39 30.34|1475 Sultanato de Délhi (dinastia Lodi);1487 Sultanato de Délhi (dinastia Lodi);1499 Sultanato de Délhi (dinastia Lodi)
Nagykanizsa 16.99 46.45|1475 Reino da Hungria;1487 Reino da Hungria;1499 Reino da Hungria
Vác 19.13 47.78|1475 Reino da Hungria;1487 Reino da Hungria;1499 Reino da Hungria
Şamaxı 48.64 40.63|1475 Xirvan (xirvanxás);1487 Xirvan (xirvanxás);1499 Xirvan (xirvanxás)
Rastatt 8.2 48.86|1475 Margraviato de Baden;1487 Margraviato de Baden;1499 Margraviato de Baden
Cao_Bằng 106.26 22.67|1475 Đại Việt (dinastia Lê);1487 Đại Việt (dinastia Lê);1499 Đại Việt (dinastia Lê)
Hue 107.59 16.46|1475 Đại Việt (dinastia Lê);1487 Đại Việt (dinastia Lê);1499 Đại Việt (dinastia Lê)
Kinsale -8.52 51.71|1475 Senhorio da Irlanda (Inglaterra);1487 Senhorio da Irlanda (Inglaterra);1499 Senhorio da Irlanda (Inglaterra)
Nijni_Novgorod 44.0 56.33|1475 Grão-Principado de Moscou;1487 Grão-Principado de Moscou;1499 Grão-Principado de Moscou
Budapeste_46 19.04 47.5|1475 Reino da Hungria;1487 Reino da Hungria;1499 Reino da Hungria
Székesfehérvár 18.41 47.19|1475 Reino da Hungria;1487 Reino da Hungria;1499 Reino da Hungria
Surabaya 112.74 -7.26|1475 Majapahit (Daha);1487 Majapahit (Daha);1499 Majapahit (Daha)
Recife -34.93 -8.06|1475 Povos indígenas;1487 Povos indígenas;1499 Povos indígenas
Pilsen 13.38 49.75|1475 Reino da Boêmia (Jagelões);1487 Reino da Boêmia (Jagelões);1499 Reino da Boêmia (Jagelões)
Salé -6.8 34.04|1475 Reino Oatácida de Fez;1487 Reino Oatácida de Fez;1499 Reino Oatácida de Fez
Tétouan -5.4 35.55|1475 Reino Oatácida de Fez;1487 Reino Oatácida de Fez;1499 Reino Oatácida de Fez
Rabat -6.83 34.0|1475 Reino Oatácida de Fez;1487 Reino Oatácida de Fez;1499 Reino Oatácida de Fez
Mehdia -6.65 34.26|1475 Reino Oatácida de Fez;1487 Reino Oatácida de Fez;1499 Reino Oatácida de Fez
Malang 112.63 -7.98|1475 Majapahit (Daha);1487 Majapahit (Daha);1499 Majapahit (Daha)
Linz 14.29 48.31|1475 Terras dos Habsburgo (Áustria);1487 Terras dos Habsburgo (Áustria);1499 Terras dos Habsburgo (Áustria)
Stralsund 13.08 54.31|1475 Ducado da Pomerânia;1487 Ducado da Pomerânia;1499 Ducado da Pomerânia
Szczecin 14.55 53.43|1475 Ducado da Pomerânia;1487 Ducado da Pomerânia;1499 Ducado da Pomerânia
Kołobrzeg 15.6 54.15|1475 Ducado da Pomerânia;1487 Ducado da Pomerânia;1499 Ducado da Pomerânia
Lębork 17.75 54.54|1475 Ducado da Pomerânia;1487 Ducado da Pomerânia;1499 Ducado da Pomerânia
Gryfino_leste 14.6 53.25|1475 Ducado da Pomerânia;1487 Ducado da Pomerânia;1499 Ducado da Pomerânia
Surabaia 112.7 -7.3|1475 Majapahit (Daha);1487 Majapahit (Daha);1499 Majapahit (Daha)
Sedan 4.94 49.7|1475 Senhorio de Sedan;1487 Senhorio de Sedan;1499 Senhorio de Sedan
Limerick -8.6 52.65|1475 Senhorio da Irlanda (Inglaterra);1487 Senhorio da Irlanda (Inglaterra);1499 Senhorio da Irlanda (Inglaterra)
Galway -8.95 53.3|1475 Senhorio da Irlanda (Inglaterra);1487 Senhorio da Irlanda (Inglaterra);1499 Senhorio da Irlanda (Inglaterra)
Belize -88.2 17.5|1475 Dzuluinicob (província maia);1487 Dzuluinicob (província maia);1499 Dzuluinicob (província maia)
Budapeste_45 19.04 47.5|1475 Reino da Hungria;1487 Reino da Hungria;1499 Reino da Hungria
Bratislava_45 17.11 48.17|1475 Reino da Hungria;1487 Reino da Hungria;1499 Reino da Hungria
Nagapattinam 79.83 10.77|1475 Império de Vijayanagara;1487 Império de Vijayanagara;1499 Império de Vijayanagara
Philippeville 4.54 50.2|1475 Principado-Bispado de Liège;1487 Principado-Bispado de Liège;1499 Principado-Bispado de Liège
Mariembourg 4.52 50.1|1475 Principado-Bispado de Liège;1487 Principado-Bispado de Liège;1499 Principado-Bispado de Liège
Budapeste 19.04 47.5|1475 Reino da Hungria;1487 Reino da Hungria;1499 Reino da Hungria
Komárno 18.13 47.76|1475 Reino da Hungria;1487 Reino da Hungria;1499 Reino da Hungria
Mumbai 72.88 19.07|1475 Sultanato de Guzerate;1487 Sultanato de Guzerate;1499 Sultanato de Guzerate
Padang 100.4 -0.93|1475 Reino de Pagaruyung (Minangkabau);1487 Reino de Pagaruyung (Minangkabau);1499 Reino de Pagaruyung (Minangkabau)
Colônia_do_Sacramento -57.75 -34.42|1475 Charruas, chanás e guaranis;1487 Charruas, chanás e guaranis;1499 Charruas, chanás e guaranis
Bratislava_44 17.11 48.15|1475 Reino da Hungria;1487 Reino da Hungria;1499 Reino da Hungria
Neuchâtel 6.93 47.0|1475 Condado de Neuchâtel;1487 Condado de Neuchâtel;1499 Condado de Neuchâtel
Caracas -66.9 10.48|1475 Povos indígenas;1487 Povos indígenas;1499 Povos indígenas
Rosário -60.65 -32.95|1475 Puelmapu (mapuches, ranqueles e tehuelch;1487 Puelmapu (mapuches, ranqueles e tehuelch;1499 Puelmapu (mapuches, ranqueles e tehuelch
Brod 18.0 45.1|1475 Reino da Hungria;1487 Reino da Hungria;1499 Reino da Hungria
Thane 72.97 19.2|1475 Sultanato de Guzerate;1487 Sultanato de Guzerate;1499 Sultanato de Guzerate
Bassein 72.83 19.37|1475 Sultanato de Guzerate;1487 Sultanato de Guzerate;1499 Sultanato de Guzerate
Santo_Ângelo -54.26 -28.3|1475 Charruas, chanás e guaranis;1487 Charruas, chanás e guaranis;1499 Charruas, chanás e guaranis
Rivera -55.55 -30.9|1475 Charruas, chanás e guaranis;1487 Charruas, chanás e guaranis;1499 Charruas, chanás e guaranis
Masoller -55.19 -31.16|1475 Charruas, chanás e guaranis;1487 Charruas, chanás e guaranis;1499 Charruas, chanás e guaranis
Encarnação -55.87 -27.3|1475 Mbya;1487 Mbya;1499 Mbya
Gondar 37.46 12.6|1475 Abissínia;1487 Abissínia;1499 Abissínia
Quelimane 36.89 -17.88|1475 Povos bantos;1487 Povos bantos;1499 Povos bantos
Antananarivo 47.52 -18.91|1475 Chefias merinas;1487 Chefias merinas;1499 Chefias merinas
La_Paz -68.15 -16.5|1475 Império Inca;1487 Império Inca;1499 Império Inca
Tartu 26.72 58.38|1475 Bispado de Dor;1487 Bispado de Dor;1499 Bispado de Dor
Cēsis 25.27 57.31|1475 Livônia (Ordem;1487 Livônia (Ordem;1499 Livônia (Ordem
Riga 24.11 56.95|1475 Livônia (Ordem/Arcebispado de Riga;1487 Livônia (Ordem/Arcebispado de Riga;1499 Livônia (Ordem/Arcebispado de Riga
Tallinn 24.75 59.44|1475 Livônia (Ordem;1487 Livônia (Ordem;1499 Livônia (Ordem
Kuressaare 22.49 58.25|1475 Bispado de Ösel;1487 Bispado de Ösel;1499 Bispado de Ösel
Jelgava 23.72 56.65|1475 Livônia (Ordem;1487 Livônia (Ordem;1499 Livônia (Ordem
Vilnius 25.28 54.69|1475 Grão-Ducado da Lit;1487 Grão-Ducado da Lit;1499 Grão-Ducado da Lit
Cracóvia 19.94 50.06|1475 Reino da Pol;1487 Reino da Pol;1499 Reino da Pol
Lviv 24.03 49.84|1475 Reino da Pol;1487 Reino da Pol;1499 Reino da Pol
Polotsk 28.79 55.49|1475 Grão-Ducado da Lit;1487 Grão-Ducado da Lit;1499 Grão-Ducado da Lit
Kazan 49.12 55.79|1475 Canato de Caz;1487 Canato de Caz;1499 Canato de Caz
Ufa 55.97 54.74|1475 Bashk;1487 Bashk;1499 Bashk
Dithmarschen_Heide 9.1 54.2|1475 República de Dith;1487 República de Dith;1499 República de Dith
Kassel 9.48 51.31|1475 Landgraviato de Hesse;1487 Landgraviato de Hesse;1499 Landgraviato de Hesse
Kulmbach 11.45 50.11|1475 Margraviato de Brandemburgo-Kulm;1487 Margraviato de Brandemburgo-Kulm;1499 Margraviato de Brandemburgo-Kulm
Jever 7.9 53.57|1475 Senhorio de Jever;1487 Senhorio de Jever;1499 Senhorio de Jever
Schwerin 11.41 53.63|1475 Ducado de Mecklemburgo;1487 Ducado de Mecklemburgo;1499 Ducado de Mecklemburgo
Metz 6.18 49.12|1475 Bispados de Metz;1487 Bispados de Metz;1499 Bispados de Metz
Calais 1.86 50.95|1475 Pale de Cal;1487 Pale de Cal;1499 Pale de Cal
Siena 11.33 43.32|1475 República de Siena;1487 República de Siena;1499 República de Siena
Montalcino 11.49 43.06|1475 República de Siena;1487 República de Siena;1499 República de Siena
Quios 26.1 38.37|1475 Quios;1487 Quios;1499 Quios
Ulcinj 19.21 41.93|1475 República de Ven;1487 República de Ven;1499 República de Ven
Lisboa -9.14 38.71|1475 Reino de Portugal;1487 Reino de Portugal;1499 Reino de Portugal
Tbilisi 44.8 41.72|1475 Reinos de Kartli e Kakheti;1487 Reinos de Kartli e Kakheti;1499 Reinos de Kartli e Kakheti
Ahmedabad 72.58 23.02|1475 Sultanato de Guz;1487 Sultanato de Guz;1499 Sultanato de Guz
Cuttack 85.88 20.46|1475 Reino de Orissa;1487 Reino de Orissa;1499 Reino de Orissa
Madurai 78.12 9.93|1475 Império de Vij;1487 Império de Vij;1499 Império de Vij
Colombo 79.86 6.93|1475 Reino de Kotte/Ceilão;1487 Reino de Kotte/Ceilão;1499 Reino de Kotte/Ceilão
Kotte 79.9 6.89|1475 Reino de Kotte;1487 Reino de Kotte;1499 Reino de Kotte
Jaffna 80.02 9.67|1475 Reino de Jaffna;1487 Reino de Jaffna;1499 Reino de Jaffna
Mrauk-U 93.19 20.59|1475 Reino de Mrauk;1487 Reino de Mrauk;1499 Reino de Mrauk
Chiang_Mai 98.98 18.79|1475 Reino de Lan Na;1487 Reino de Lan Na;1499 Reino de Lan Na
Ayutthaya 100.57 14.35|1475 Reino de Ayutthaya (Sião);1487 Reino de Ayutthaya (Sião);1499 Reino de Ayutthaya (Sião)
Vientiane 102.6 17.97|1475 Reino de Lan Xang;1487 Reino de Lan Xang;1499 Reino de Lan Xang
Kyoto 135.77 35.01|1475 Clã Miy/Outros;1487 Clã Miy/Outros;1499 Clã Miy/Outros
Yamaguchi 131.47 34.18|1475 Clã Ōuchi;1487 Clã Ōuchi;1499 Clã Ōuchi
Nagoya 136.9 35.18|1475 Clã Oda;1487 Clã Oda;1499 Clã Oda
Fukui 136.22 36.06|1475 Clã Asa;1487 Clã Asa;1499 Clã Asa
Shizuoka 138.38 34.98|1475 Clã Ima;1487 Clã Ima;1499 Clã Ima
Matsue 133.05 35.47|1475 Clã Ama;1487 Clã Ama;1499 Clã Ama
Mombaça 39.60 -3.95|1475 Sultanato de Mom;1487 Sultanato de Mom;1499 Sultanato de Mom
Harar 42.12 9.31|1475 Sultanato de Adal;1487 Sultanato de Adal;1499 Sultanato de Adal
Gao -0.04 16.27|1475 Império Songai;1487 Império Songai;1499 Império Songai
Temuco -72.6 -38.74|1475 Wallmapu;1487 Wallmapu;1499 Wallmapu
Moers 6.63 51.45|1475 Condado de Moers (N;1487 Condado de Moers (N;1499 Condado de Moers (N
Ehrenbreitstein 7.615 50.365|1475 Eleitorado de Tré;1487 Eleitorado de Tré;1499 Eleitorado de Tré
Reval 24.75 59.44|1475 Livônia (Ordem Teutônica);1487 Livônia (Ordem Teutônica);1499 Livônia (Ordem Teutônica)
Põltsamaa 25.97 58.65|1475 Livônia (Ordem Teutônica);1487 Livônia (Ordem Teutônica);1499 Livônia (Ordem Teutônica)
Junagadh 70.46 21.52|1475 Sultanato de Guzerate;1487 Sultanato de Guzerate;1499 Sultanato de Guzerate
Udaipur 73.71 24.58|1475 Reinos rajputes (Mewar, Marwar, Amber e ;1487 Reinos rajputes (Mewar, Marwar, Amber e ;1499 Reinos rajputes (Mewar, Marwar, Amber e 
Quioto 135.77 35.01|1475 Outros domínios do Japão (período Sengok;1487 Outros domínios do Japão (período Sengok;1499 Outros domínios do Japão (período Sengok
Angol -72.7 -37.8|1475 Wallmapu (mapuches independentes);1487 Wallmapu (mapuches independentes);1499 Wallmapu (mapuches independentes)
Viljandi 25.6 58.36|1475 Livônia (Ordem Teutônica);1487 Livônia (Ordem Teutônica);1499 Livônia (Ordem Teutônica)
Pärnu 24.5 58.39|1475 Bispado de Ösel-Wiek;1487 Bispado de Ösel-Wiek;1499 Bispado de Ösel-Wiek
Amboina 128.18 -3.7|1475 Molucas (Ternate, Tidore e outros);1487 Molucas (Ternate, Tidore e outros);1499 Molucas (Ternate, Tidore e outros)
Mergui 98.6 12.44|1475 Reino de Ayutthaya (Sião);1487 Reino de Ayutthaya (Sião);1499 Reino de Ayutthaya (Sião)
Bayreuth 11.58 49.95|1475 Margraviato de Brandemburgo-Kulmbach;1487 Margraviato de Brandemburgo-Kulmbach;1499 Margraviato de Brandemburgo-Kulmbach
Gdańsk 18.65 54.35|1475 Reino da Polônia;1487 Reino da Polônia;1499 Reino da Polônia
Osorno -73.14 -40.57|1475 Wallmapu (mapuches independentes);1487 Wallmapu (mapuches independentes);1499 Wallmapu (mapuches independentes)
Mirandola 11.07 44.89|1475 Condado de Mirandola;1487 Condado de Mirandola;1499 Condado de Mirandola
Elbląg 19.4 54.15|1475 Reino da Polônia;1487 Reino da Polônia;1499 Reino da Polônia
Savanur 75.33 14.97|1475 Império de Vijayanagara;1487 Império de Vijayanagara;1499 Império de Vijayanagara
Lassa 91.1 29.65|1475 Tibete (Rinpungpa);1487 Tibete (Rinpungpa);1499 Tibete (Rinpungpa)
Gingee 79.42 12.25|1475 Império de Vijayanagara;1487 Império de Vijayanagara;1499 Império de Vijayanagara
Vellore 79.13 12.92|1475 Império de Vijayanagara;1487 Império de Vijayanagara;1499 Império de Vijayanagara
Lhasa 91.1 29.65|1475 Tibete (Rinpungpa);1487 Tibete (Rinpungpa);1499 Tibete (Rinpungpa)
Vinnytsia 28.47 49.23|1475 Grão-Ducado da Lituânia;1487 Grão-Ducado da Lituânia;1499 Grão-Ducado da Lituânia
Kolar 78.13 13.14|1475 Império de Vijayanagara;1487 Império de Vijayanagara;1499 Império de Vijayanagara
Pereiaslav 31.45 50.07|1475 Grão-Ducado da Lituânia;1487 Grão-Ducado da Lituânia;1499 Grão-Ducado da Lituânia
Chyhyryn 32.66 49.08|1475 Grão-Ducado da Lituânia;1487 Grão-Ducado da Lituânia;1499 Grão-Ducado da Lituânia
Bratslav 28.94 48.82|1475 Grão-Ducado da Lituânia;1487 Grão-Ducado da Lituânia;1499 Grão-Ducado da Lituânia
Bila_Tserkva 30.11 49.8|1475 Grão-Ducado da Lituânia;1487 Grão-Ducado da Lituânia;1499 Grão-Ducado da Lituânia
Kyiv 30.52 50.45|1475 Grão-Ducado da Lituânia;1487 Grão-Ducado da Lituânia;1499 Grão-Ducado da Lituânia
Poltava 34.55 49.59|1475 Grão-Ducado da Lituânia;1487 Grão-Ducado da Lituânia;1499 Grão-Ducado da Lituânia
Madras 80.27 13.08|1475 Império de Vijayanagara;1487 Império de Vijayanagara;1499 Império de Vijayanagara
Gurramkonda 78.58 13.78|1475 Império de Vijayanagara;1487 Império de Vijayanagara;1499 Império de Vijayanagara
Kadapa 78.82 14.47|1475 Império de Vijayanagara;1487 Império de Vijayanagara;1499 Império de Vijayanagara
Arcot 79.33 12.9|1475 Império de Vijayanagara;1487 Império de Vijayanagara;1499 Império de Vijayanagara
Mangalore 74.86 12.88|1475 Império de Vijayanagara;1487 Império de Vijayanagara;1499 Império de Vijayanagara
Minsk 27.57 53.9|1475 Grão-Ducado da Lituânia;1487 Grão-Ducado da Lituânia;1499 Grão-Ducado da Lituânia
Thanjavur 79.13 10.79|1475 Império de Vijayanagara;1487 Império de Vijayanagara;1499 Império de Vijayanagara
Hofuf 49.58 25.38|1475 Tribos árabes;1487 Tribos árabes;1499 Tribos árabes
Ramanathapuram 78.83 9.37|1475 Império de Vijayanagara;1487 Império de Vijayanagara;1499 Império de Vijayanagara
Nikopol 34.4 47.57|1475 Campos Selvagens (estepe);1487 Campos Selvagens (estepe);1499 Campos Selvagens (estepe)
Surat 72.83 21.2|1475 Sultanato de Guzerate;1487 Sultanato de Guzerate;1499 Sultanato de Guzerate
Bharuch 72.99 21.7|1475 Sultanato de Guzerate;1487 Sultanato de Guzerate;1499 Sultanato de Guzerate
Savannah -81.09 32.08|1475 Chefias mississipianas (Coosa e outras);1487 Chefias mississipianas (Coosa e outras);1499 Chefias mississipianas (Coosa e outras)
Pensacola -87.2 30.42|1475 None;1487 None;1499 None
Rajpipla 73.5 21.87|1475 Sultanato de Guzerate;1487 Sultanato de Guzerate;1499 Sultanato de Guzerate
Jaipur 75.79 26.91|1475 Reinos rajputes (Mewar, Marwar, Amber e ;1487 Reinos rajputes (Mewar, Marwar, Amber e ;1499 Reinos rajputes (Mewar, Marwar, Amber e 
Tiruchirappalli 78.7 10.8|1475 Império de Vijayanagara;1487 Império de Vijayanagara;1499 Império de Vijayanagara
Karikal 79.83 10.92|1475 Império de Vijayanagara;1487 Império de Vijayanagara;1499 Império de Vijayanagara
Mysore 76.64 12.3|1475 Império de Vijayanagara;1487 Império de Vijayanagara;1499 Império de Vijayanagara
Bednur 75.03 13.82|1475 Império de Vijayanagara;1487 Império de Vijayanagara;1499 Império de Vijayanagara
Gorkha 84.63 28.0|1475 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1487 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1499 Reinos Chaubisi (Lamjung, Tanahun, Palpa
Chitradurga 76.4 14.23|1475 Império de Vijayanagara;1487 Império de Vijayanagara;1499 Império de Vijayanagara
Montgomery -86.3 32.38|1475 Chefias mississipianas (Coosa e outras);1487 Chefias mississipianas (Coosa e outras);1499 Chefias mississipianas (Coosa e outras)
Mendoza -68.84 -32.89|1475 Puelmapu (mapuches, ranqueles e tehuelch;1487 Puelmapu (mapuches, ranqueles e tehuelch;1499 Puelmapu (mapuches, ranqueles e tehuelch
Ferrara 11.62 44.84|1475 Ducado de Ferrara;1487 Ducado de Ferrara;1499 Ducado de Ferrara
Tobolsk 68.25 58.2|1475 Canato de Sibir;1487 Canato de Sibir;1499 Canato de Sibir
Akhaltsikhe 42.98 41.64|1475 Atabegado;1487 Atabegado;1499 Atabegado
Burhanpur 76.23 21.31|1475 Sultanato de Kha;1487 Sultanato de Kha;1499 Sultanato de Kha
Huế 107.59 16.46|1475 Đại Việt (din;1487 Đại Việt (din;1499 Đại Việt (din
Kagoshima 130.56 31.6|1475 Clã Shimazu;1487 Clã Shimazu;1499 Clã Shimazu
Timbuctu -3.0 16.77|1475 Império Songai;1487 Império Songai;1499 Império Songai
Luanda 13.24 -8.84|1475 Reino do Congo;1487 Reino do Congo;1499 Reino do Congo
San_Luis_Potosí -100.98 22.15|1475 Grande Chich;1487 Grande Chich;1499 Grande Chich
Aquisgrano_Rheinberg 6.6 51.55|1475 Eleitorado de Col;1487 Eleitorado de Col;1499 Eleitorado de Col
Göttingen 9.93 51.53|1475 Principado de Cal;1487 Principado de Cal;1499 Principado de Cal
Osterode 10.25 51.73|1475 Principado de Gru;1487 Principado de Gru;1499 Principado de Gru
Rheinberg 6.6 51.55|1475 Eleitorado de Colônia;1487 Eleitorado de Colônia;1499 Eleitorado de Colônia
Hetu_Ala 124.87 41.7|1475 Tribos jurchéns;1487 Tribos jurchéns;1499 Tribos jurchéns
Hanôver 9.73 52.37|1475 Principado de Calenberg-Göttingen;1487 Principado de Calenberg-Göttingen;1499 Principado de Calenberg-Göttingen
Bogor 106.8 -6.6|1475 Reino da Sunda (Pajajaran);1487 Reino da Sunda (Pajajaran);1499 Reino da Sunda (Pajajaran)
Olivença -7.1 38.68|1475 Reino de Portugal;1487 Reino de Portugal;1499 Reino de Portugal
Fort-Dauphin 46.98 -25.0|1475 Povos e chefias de Madagascar;1487 Povos e chefias de Madagascar;1499 Povos e chefias de Madagascar
Santa_Fé -105.94 35.69|1475 Pewa;1487 Pewa;1499 Pewa
Québec -71.21 46.81|1475 Caçadores-coletores da floresta subártic;1487 Caçadores-coletores da floresta subártic;1499 Caçadores-coletores da floresta subártic
Kumasi -1.62 6.69|1475 Estados acãs do interior;1487 Estados acãs do interior;1499 Estados acãs do interior
El_Fasher 25.35 13.63|1475 Reino Tunjur (Darfur);1487 Reino Tunjur (Darfur);1499 Reino Tunjur (Darfur)
Abomei 1.99 7.19|1475 Chefias do planalto de Abomé;1487 Chefias do planalto de Abomé;1499 Chefias do planalto de Abomé
Edimburgo -3.19 55.95|1475 Reino da Esc;1487 Reino da Esc;1499 Reino da Esc
Londres -0.13 51.5|1475 Reino da Ing;1487 Reino da Ing;1499 Reino da Ing
Vercelli 8.42 45.32|1475 Ducado de Sab;1487 Ducado de Sab;1499 Ducado de Sab
Visby 18.3 57.63|1475 Dinamarca-N;1487 Dinamarca-N;1499 Dinamarca-N
Heidelberg 8.69 49.41|1475 Eleitorado do Pal;1487 Eleitorado do Pal;1499 Eleitorado do Pal
Donauwörth 10.78 48.72|1475 Cidade Livre de Don;1487 Cidade Livre de Don;1499 Cidade Livre de Don
Asirgarh 76.29 21.47|1475 Sultanato de Kha;1487 Sultanato de Kha;1499 Sultanato de Kha
Agartala 91.28 23.83|1475 Reino de Trip;1487 Reino de Trip;1499 Reino de Trip
Shigatse 88.88 29.27|1475 Tibete;1487 Tibete;1499 Tibete
Shenyang 123.43 41.8|1475 Dinastia Ming;1487 Dinastia Ming;1499 Dinastia Ming
Tainan 120.2 23.0|1475 Povos indígenas de T/Povos aborígenes;1487 Povos indígenas de T/Povos aborígenes;1499 Povos indígenas de T/Povos aborígenes
Benguela 13.4 -12.58|1475 Povos bantos;1487 Povos bantos;1499 Povos bantos
Arguim -16.45 20.6|1475 Arguim (P;1487 Arguim (P;1499 Arguim (P
Yeniseysk 92.17 58.45|1475 Povos da Sibéria (evenques, iacutos, sam;1487 Povos da Sibéria (evenques, iacutos, sam;1499 Povos da Sibéria (evenques, iacutos, sam
Annapolis_Royal -65.4 44.75|1475 Mi'kma'ki (mi'kmaq);1487 Mi'kma'ki (mi'kmaq);1499 Mi'kma'ki (mi'kmaq)
Port_Royal_Acádia -65.5 44.75|1475 Mi'kma'ki (mi'kmaq);1487 Mi'kma'ki (mi'kmaq);1499 Mi'kma'ki (mi'kmaq)
Port_Royal -65.5 44.75|1475 Mi'kma'ki (mi'kmaq);1487 Mi'kma'ki (mi'kmaq);1499 Mi'kma'ki (mi'kmaq)
Berlim 13.4 52.52|1475 Eleitorado de Brandemburgo;1487 Eleitorado de Brandemburgo;1499 Eleitorado de Brandemburgo
Georgetown -58.16 6.81|1475 Povos indígenas;1487 Povos indígenas;1499 Povos indígenas
Fushun 123.92 41.87|1475 Dinastia Ming;1487 Dinastia Ming;1499 Dinastia Ming
Bone 120.25 -4.54|1475 Reino de Bone;1487 Reino de Bone;1499 Reino de Bone
Frankenthal 8.35 49.53|1475 Eleitorado do Pal;1487 Eleitorado do Pal;1499 Eleitorado do Pal
Amberg 11.86 49.44|1475 Eleitorado do Palatinado;1487 Eleitorado do Palatinado;1499 Eleitorado do Palatinado
Mogúncia 8.27 50.0|1475 Eleitorado de Mog;1487 Eleitorado de Mog;1499 Eleitorado de Mog
Würzburg 9.93 49.79|1475 Principado-Bispado de W;1487 Principado-Bispado de W;1499 Principado-Bispado de W
Magdeburgo 11.63 52.13|1475 Arcebispado de Mag;1487 Arcebispado de Mag;1499 Arcebispado de Mag
Wismar 11.46 53.89|1475 Ducado de Meck;1487 Ducado de Meck;1499 Ducado de Meck
Güstrow 12.18 53.8|1475 Ducado de Meck;1487 Ducado de Meck;1499 Ducado de Meck
Bremervörde 9.14 53.48|1475 Príncipe-Arc;1487 Príncipe-Arc;1499 Príncipe-Arc
Aarhus 10.15 56.16|1475 Dinamarca-N;1487 Dinamarca-N;1499 Dinamarca-N
La_Rochelle -1.15 46.16|1475 Reino da França;1487 Reino da França;1499 Reino da França
Tsaparang 79.67 31.48|1475 Reino de Guge;1487 Reino de Guge;1499 Reino de Guge
Kaiyuan 124.04 42.54|1475 Dinastia Ming;1487 Dinastia Ming;1499 Dinastia Ming
Jinzhou 121.13 41.1|1475 Dinastia Ming;1487 Dinastia Ming;1499 Dinastia Ming
Keelung 121.74 25.13|1475 Povos indígenas de T/Povos aborígenes;1487 Povos indígenas de T/Povos aborígenes;1499 Povos indígenas de T/Povos aborígenes
Ilha_de_Moçambique 40.72 -15.03|1475 *;1487 *;1499 *
Plymouth_MA -70.67 41.96|1475 Povos algonquinos do litoral (powhatans,;1487 Povos algonquinos do litoral (powhatans,;1499 Povos algonquinos do litoral (powhatans,
Boston -71.06 42.36|1475 Povos algonquinos do litoral (powhatans,;1487 Povos algonquinos do litoral (powhatans,;1499 Povos algonquinos do litoral (powhatans,
Nova_Amsterdã -73.98 40.75|1475 Lenapes;1487 Lenapes;1499 Lenapes
Yakutsk 129.73 62.03|1475 Povos da Sibéria (evenques, iacutos, sam;1487 Povos da Sibéria (evenques, iacutos, sam;1499 Povos da Sibéria (evenques, iacutos, sam
Azov 39.42 47.11|1475 Azov (fort;1487 Azov (fort;1499 Azov (fort
Landau 8.12 49.2|1475 Cidade Livre de Land;1487 Cidade Livre de Land;1499 Cidade Livre de Land
Quilengues 14.08 -14.08|1475 Povos bantos;1487 Povos bantos;1499 Povos bantos
Caconda 15.06 -13.74|1475 Povos bantos;1487 Povos bantos;1499 Povos bantos
Colmar 7.36 48.08|1475 Alsácia (bispado de Estrasburgo, Décapol;1487 Alsácia (bispado de Estrasburgo, Décapol;1499 Alsácia (bispado de Estrasburgo, Décapol
Philippsburg 8.45 49.23|1475 Principado-Bispado de Esp;1487 Principado-Bispado de Esp;1499 Principado-Bispado de Esp
Tobago -60.7 11.23|1475 Tobago (caribes);1487 Tobago (caribes);1499 Tobago (caribes)
Erfurt 11.03 50.98|1475 Cidade de E;1487 Cidade de E;1499 Cidade de E
Mannheim 8.47 49.49|1475 Eleitorado do Palatinado;1487 Eleitorado do Palatinado;1499 Eleitorado do Palatinado
Saarbrücken 7.0 49.24|1475 Condados de Nassau;1487 Condados de Nassau;1499 Condados de Nassau
Nova_York -73.95 40.72|1475 Lenapes;1487 Lenapes;1499 Lenapes
Braunau 13.04 48.26|1475 Ducado da Baviera;1487 Ducado da Baviera;1499 Ducado da Baviera
Montreal_ -73.6 45.5|1475 Caçadores-coletores da floresta subártic;1487 Caçadores-coletores da floresta subártic;1499 Caçadores-coletores da floresta subártic
Emden 7.21 53.37|1475 Condado da Frísia Oriental;1487 Condado da Frísia Oriental;1499 Condado da Frísia Oriental
Frankfurt 8.68 50.11|1475 Cidade Livre;1487 Cidade Livre;1499 Cidade Livre
Urumqi 87.6 43.8|1475 Oirates (dörbetes, torgutes, khoshut e z;1487 Oirates (dörbetes, torgutes, khoshut e z;1499 Oirates (dörbetes, torgutes, khoshut e z
Montreal -73.57 45.5|1475 Caçadores-coletores da floresta subártic;1487 Caçadores-coletores da floresta subártic;1499 Caçadores-coletores da floresta subártic
Pointe-à-Pitre -61.53 16.24|1475 Caribes;1487 Caribes;1499 Caribes
Kinmen 118.37 24.45|1475 Dinastia Ming;1487 Dinastia Ming;1499 Dinastia Ming
Hong_Kong 114.15 22.35|1475 Dinastia Ming;1487 Dinastia Ming;1499 Dinastia Ming
Palembang 104.75 -2.98|1475 Reino de Palembang;1487 Reino de Palembang;1499 Reino de Palembang
Guastalla 10.65 44.92|1475 Condado de Gua;1487 Condado de Gua;1499 Condado de Gua
Halberstadt 11.05 51.9|1475 Principado-Bispado de Halb;1487 Principado-Bispado de Halb;1499 Principado-Bispado de Halb
Dege 98.58 31.81|1475 Kham;1487 Kham;1499 Kham
Kunming 102.71 25.05|1475 Dinastia Ming;1487 Dinastia Ming;1499 Dinastia Ming
Guiyang 106.7 26.6|1475 Dinastia Ming;1487 Dinastia Ming;1499 Dinastia Ming
Guilin 110.28 25.28|1475 Dinastia Ming;1487 Dinastia Ming;1499 Dinastia Ming
Zhoushan 122.1 30.05|1475 Dinastia Ming;1487 Dinastia Ming;1499 Dinastia Ming
Xiamen_45 118.1 24.5|1475 Dinastia Ming;1487 Dinastia Ming;1499 Dinastia Ming
Santa_Cruz_45 -64.75 17.73|1475 None;1487 None;1499 None
Xiamen 118.1 24.47|1475 Dinastia Ming;1487 Dinastia Ming;1499 Dinastia Ming
Santa_Cruz -64.75 17.73|1475 None;1487 None;1499 None
Tânger -5.81 35.78|1475 Tânger (Port;1487 Tânger (Port;1499 Tânger (Port
Bremen_Stade 9.47 53.6|1475 Príncipe-Arcebispado d;1487 Príncipe-Arcebispado d;1499 Príncipe-Arcebispado d
Nizhnekolymsk 160.9 68.5|1475 Povos da Sibéria (even;1487 Povos da Sibéria (even;1499 Povos da Sibéria (even
Xining 101.77 36.62|1475 Dinastia Ming;1487 Dinastia Ming;1499 Dinastia Ming
Castries -60.99 14.01|1475 Caribes;1487 Caribes;1499 Caribes
Richmond -77.44 37.54|1475 Povos algonquinos do l;1487 Povos algonquinos do l;1499 Povos algonquinos do l
Aberdeen -2.15 57.15|1475 Reino da Esc;1487 Reino da Esc;1499 Reino da Esc
Inverness -4.25 57.47|1475 Reino da Esc;1487 Reino da Esc;1499 Reino da Esc
Orange 4.81 44.14|1475 Principado de Or;1487 Principado de Or;1499 Principado de Or
Copenhague_45 12.53 55.67|1475 Dinamarca-N;1487 Dinamarca-N;1499 Dinamarca-N
Malmö 13.05 55.58|1475 Dinamarca-N;1487 Dinamarca-N;1499 Dinamarca-N
Trondheim 10.4 63.4|1475 Dinamarca-N;1487 Dinamarca-N;1499 Dinamarca-N
Chita 113.5 52.05|1475 Transba;1487 Transba;1499 Transba
Ha_Tinh 105.88 18.34|1475 Đại Việt (d;1487 Đại Việt (d;1499 Đại Việt (d
Nha_Trang 109.17 12.25|1475 Champa (K;1487 Champa (K;1499 Champa (K
Cidade_do_Cabo 18.45 -33.95|1475 Povos cois;1487 Povos cois;1499 Povos cois
Paramaribo -55.2 5.82|1475 Povos da Gui;1487 Povos da Gui;1499 Povos da Gui
Erie_PA -80.08 42.1|1475 Eries;1487 Eries;1499 Eries
Nerchinsk 116.55 51.98|1475 Transbai;1487 Transbai;1499 Transbai
Caiena -52.33 4.92|1475 Povos da Gui;1487 Povos da Gui;1499 Povos da Gui
Perth -3.43 56.4|1475 Reino da Esc;1487 Reino da Esc;1499 Reino da Esc
Saint-Louis -16.5 16.03|1475 Povos e che;1487 Povos e che;1499 Povos e che
Zadar 15.23 44.12|1475 República de V;1487 República de V;1499 República de V
Heraclião 25.13 35.33|1475 República de V;1487 República de V;1499 República de V
Dinant 4.92 50.255|1475 Principado-Bispado de L;1487 Principado-Bispado de L;1499 Principado-Bispado de L
Estrasburgo 7.75 48.58|1475 Cidade Livre;1487 Cidade Livre;1499 Cidade Livre
Zweibrücken 7.36 49.25|1475 Ducado do Pal;1487 Ducado do Pal;1499 Ducado do Pal
Halle 11.97 51.48|1475 Arcebispado;1487 Arcebispado;1499 Arcebispado
Brunsvique 10.52 52.27|1475 Cidade de B;1487 Cidade de B;1499 Cidade de B
Oldenburg 8.21 53.14|1475 Condado de Old;1487 Condado de Old;1499 Condado de Old
Khotyn 26.49 48.51|1475 Principado da Mol;1487 Principado da Mol;1499 Principado da Mol
Hualien 121.55 23.98|1475 Povos indígenas de T;1487 Povos indígenas de T;1499 Povos indígenas de T
Chittagong 91.83 22.35|1475 Reino de Mrauk;1487 Reino de Mrauk;1499 Reino de Mrauk
Guam 144.79 13.45|1475 Guam (c;1487 Guam (c;1499 Guam (c
Filadélfia -75.17 39.98|1475 Lenapes;1487 Lenapes;1499 Lenapes
Cafayate -65.98 -26.07|1475 Vales;1487 Vales;1499 Vales
Ayawaso -0.28 5.68|1475 Reino de Acra;1487 Reino de Acra;1499 Reino de Acra
Bulawayo 28.58 -20.15|1475 Reino de Butua;1487 Reino de Butua;1499 Reino de Butua
Pristina 21.17 42.66|1475 Império Otomano;1487 Império Otomano;1499 Império Otomano
Podgorica 19.26 42.44|1475 Império Otomano;1487 Império Otomano;1499 Império Otomano
Sarajevo 18.41 43.86|1475 Império Oto;1487 Império Oto;1499 Império Oto
Mostar 17.81 43.34|1475 Império Oto;1487 Império Oto;1499 Império Oto
Split 16.45 43.52|1475 República de Ven;1487 República de Ven;1499 República de Ven
Dubrovnik 18.1 42.65|1475 República de Rag;1487 República de Rag;1499 República de Rag
Corfu 19.9 39.6|1475 República de Ven;1487 República de Ven;1499 República de Ven
Tessalônica 22.95 40.65|1475 Império Oto;1487 Império Oto;1499 Império Oto
Iași 27.59 47.16|1475 Principado da Mol;1487 Principado da Mol;1499 Principado da Mol
Bucareste 26.1 44.43|1475 Principado da Val;1487 Principado da Val;1499 Principado da Val
Abakan 91.4 53.7|1475 Quirguizes;1487 Quirguizes;1499 Quirguizes
Saigon 106.7 10.78|1475 Reino do Camb;1487 Reino do Camb;1499 Reino do Camb
Havana -82.38 23.13|1475 Cuba/Capitania;1487 Cuba/Capitania;1499 Cuba/Capitania
Hotin 26.49 48.51|1475 Principado da Moldávia;1487 Principado da Moldávia;1499 Principado da Moldávia
Petropavlovsk-Kamchatski 158.65 53.02|1475 Itelmenes;1487 Itelmenes;1499 Itelmenes
Bencoolen 102.26 -3.8|1475 Sumatra;1487 Sumatra;1499 Sumatra
Lexington -84.5 38.04|1475 Vale do Ohio;1487 Vale do Ohio;1499 Vale do Ohio
Columbus -83.0 39.96|1475 Vale do Ohio;1487 Vale do Ohio;1499 Vale do Ohio
Barcelonnette 6.65 44.39|1475 Ducado de Sab;1487 Ducado de Sab;1499 Ducado de Sab
Liège 5.57 50.64|1475 Principado-Bispado de Liège;1487 Principado-Bispado de Liège;1499 Principado-Bispado de Liège
Celle 10.08 52.62|1475 Principado de Lun;1487 Principado de Lun;1499 Principado de Lun
Quedlinburg 11.15 51.79|1475 Estados men;1487 Estados men;1499 Estados men
Nordhausen 10.79 51.5|1475 Estados men;1487 Estados men;1499 Estados men
Vyborg 28.73 60.71|1475 Suécia;1487 Suécia;1499 Suécia
Turku 22.27 60.45|1475 Suécia;1487 Suécia;1499 Suécia
Luang_Prabang 102.14 19.89|1475 Reino de Lan;1487 Reino de Lan;1499 Reino de Lan
Paramushir 155.8 50.35|1475 Ainus;1487 Ainus;1499 Ainus
Simushir 152.0 47.0|1475 Ainus;1487 Ainus;1499 Ainus
Kunashir 145.9 44.15|1475 Ainus;1487 Ainus;1499 Ainus
Helsinque 24.94 60.17|1475 Suécia;1487 Suécia;1499 Suécia
Savonlinna 28.88 61.87|1475 Suécia;1487 Suécia;1499 Suécia
Kythira 23.0 36.2|1475 República de Ven;1487 República de Ven;1499 República de Ven
Nassau -77.35 25.06|1475 Bahamas;1487 Bahamas;1499 Bahamas
Ha_Tien 104.49 10.38|1475 Reino do Cam;1487 Reino do Cam;1499 Reino do Cam
Champasak 105.87 14.89|1475 Reino de Lan;1487 Reino de Lan;1499 Reino de Lan
Anadyr 177.0 64.8|1475 Chukotka;1487 Chukotka;1499 Chukotka
Barnaul 83.77 53.35|1475 Altai;1487 Altai;1499 Altai
Iqaluit -68.52 63.75|1475 Inuítes;1487 Inuítes;1499 Inuítes
Kuujjuaq -68.4 58.1|1475 Innus;1487 Innus;1499 Innus
Hanau 8.92 50.13|1475 Condado de Han;1487 Condado de Han;1499 Condado de Han
Kragujevac 20.92 44.02|1475 Império Oto;1487 Império Oto;1499 Império Oto
Craiova 23.8 44.32|1475 Principado da Val;1487 Principado da Val;1499 Principado da Val
Trivandrum 76.94 8.52|1475 Reino de Ven;1487 Reino de Ven;1499 Reino de Ven
Bhawanipatna 83.16 19.91|1475 Reino de Kal;1487 Reino de Kal;1499 Reino de Kal
Petropavl 69.15 54.0|1475 Canato Caz/Czar;1487 Canato Caz/Czar;1499 Canato Caz/Czar
Aktobe 57.2 50.28|1475 Canato Caz;1487 Canato Caz;1499 Canato Caz
Vĩnh_Long 105.97 10.25|1475 Reino do Cam;1487 Reino do Cam;1499 Reino do Cam
Cần_Thơ 105.78 10.04|1475 Reino do Cam;1487 Reino do Cam;1499 Reino do Cam
Allada 2.15 6.66|1475 Reino de All;1487 Reino de All;1499 Reino de All
Labé -12.28 11.32|1475 Povos;1487 Povos;1499 Povos
Riad 46.72 24.63|1475 Tribos;1487 Tribos;1499 Tribos
Natchez -91.4 31.56|1475 Natchez;1487 Natchez;1499 Natchez
Vila_Boa_de_Goiás -50.14 -15.93|1475 Povos;1487 Povos;1499 Povos
Nuuk -51.74 64.18|1475 Groenlândia (in;1487 Groenlândia (in;1499 Groenlândia (in
Swellendam 20.44 -34.02|1475 Povos coi;1487 Povos coi;1499 Povos coi
Bakhchysarai 33.86 44.75|1475 Canato da Crim;1487 Canato da Crim;1499 Canato da Crim
Kottayam 76.52 9.59|1475 Principados do c;1487 Principados do c;1499 Principados do c
Ras_al-Khaimah 55.96 25.78|1475 Xeicados;1487 Xeicados;1499 Xeicados
Kyzylorda 65.5 44.85|1475 Baixo Syr;1487 Baixo Syr;1499 Baixo Syr
Kyebi -0.55 6.17|1475 Estados ak;1487 Estados ak;1499 Estados ak
Rio_Grande -52.1 -32.03|1475 Povos/Charrua/Minuano;1487 Povos/Charrua/Minuano;1499 Povos/Charrua/Minuano
Nioro -9.59 15.23|1475 Povos/Tribos;1487 Povos/Tribos;1499 Povos/Tribos
Porto_Alegre -51.23 -30.03|1475 Povos;1487 Povos;1499 Povos
Baikonur 63.38 45.98|1475 Baixo Syr;1487 Baixo Syr;1499 Baixo Syr
Syracuse -76.15 43.05|1475 Confederação Haud;1487 Confederação Haud;1499 Confederação Haud
Echota -84.2 35.5|1475 Nação Cher;1487 Nação Cher;1499 Nação Cher
Victoria_SC 55.45 -4.62|1475 */-;1487 */-;1499 */-
Port_Stanley -59.79 -51.52|1475 */-/Ilhas Mal;1487 */-/Ilhas Mal;1499 */-/Ilhas Mal
Veneza 12.33 45.44|1475 República de Ven;1487 República de Ven;1499 República de Ven
Lucca 10.5 43.84|1475 República de Luc;1487 República de Luc;1499 República de Luc
Roma 12.48 41.89|1475 Estados Papais;1487 Estados Papais;1499 Estados Papais
Berna 7.45 46.95|1475 Antiga Conf;1487 Antiga Conf;1499 Antiga Conf
Salzburgo 13.04 47.8|1475 Principado-Arce;1487 Principado-Arce;1499 Principado-Arce
Nuremberg 11.08 49.45|1475 Cidade Livre Imperial de Nur;1487 Cidade Livre Imperial de Nur;1499 Cidade Livre Imperial de Nur
Hamburgo 10.0 53.55|1475 Cidade Livre;1487 Cidade Livre;1499 Cidade Livre
Douglas -4.48 54.15|1475 Senhorio de Man;1487 Senhorio de Man;1499 Senhorio de Man
Istambul 28.98 41.01|1475 Império Oto;1487 Império Oto;1499 Império Oto
Melitopol 35.37 46.85|1475 Canato da Cri;1487 Canato da Cri;1499 Canato da Cri
Kutaisi 42.7 42.25|1475 Reino de Ime;1487 Reino de Ime;1499 Reino de Ime
Leh 77.58 34.16|1475 Reino de Lad;1487 Reino de Lad;1499 Reino de Lad
Bhuj 69.67 23.25|1475 Reino de Kut;1487 Reino de Kut;1499 Reino de Kut
Ranchi 85.33 23.36|1475 Chefias;1487 Chefias;1499 Chefias
Jabalpur 79.95 23.17|1475 Reino de Gar;1487 Reino de Gar;1499 Reino de Gar
Jagdalpur 82.02 19.08|1475 Reino de Bas;1487 Reino de Bas;1499 Reino de Bas
Jumla 82.18 29.27|1475 Reinos Bai;1487 Reinos Bai;1499 Reinos Bai
Almora 79.66 29.6|1475 Reino de Kum;1487 Reino de Kum;1499 Reino de Kum
Imphal 93.94 24.81|1475 Reino de Man;1487 Reino de Man;1499 Reino de Man
Bangcoc 100.5 13.75|1475 Reino de Ayu;1487 Reino de Ayu;1499 Reino de Ayu
Patani 101.27 6.87|1475 Reino de Ayu/Sultanato de Pat;1487 Reino de Ayu/Sultanato de Pat;1499 Reino de Ayu/Sultanato de Pat
Phnom_Penh 104.92 11.56|1475 Reino do Cam;1487 Reino do Cam;1499 Reino do Cam
Penang 100.33 5.41|1475 Kedah;1487 Kedah;1499 Kedah
Banyuwangi 114.37 -8.22|1475 Reino de Bla;1487 Reino de Bla;1499 Reino de Bla
Jolo 121.0 6.05|1475 Sultanato de Sulu;1487 Sultanato de Sulu;1499 Sultanato de Sulu
Naha 127.68 26.21|1475 Reino de Ry/Reino das Ry/Ryukyu;1487 Reino de Ry/Reino das Ry/Ryukyu;1499 Reino de Ry/Reino das Ry/Ryukyu
Murzuq 13.92 25.92|1475 Fezzan;1487 Fezzan;1499 Fezzan
Kilwa 39.51 -8.96|1475 Sultanato de Kil;1487 Sultanato de Kil;1499 Sultanato de Kil
Oió 3.93 7.85|1475 Império de Oió;1487 Império de Oió;1499 Império de Oió
Kano 8.52 12.0|1475 Estados hau;1487 Estados hau;1499 Estados hau
Graaff-Reinet 24.53 -32.25|1475 Povos/Khoi/San;1487 Povos/Khoi/San;1499 Povos/Khoi/San
Chattanooga -85.31 35.05|1475 Reserva/Nação Che;1487 Reserva/Nação Che;1499 Reserva/Nação Che
San_Francisco -122.42 37.77|1475 */-;1487 */-;1499 */-
San_Diego -117.16 32.72|1475 */-;1487 */-;1499 */-
Kingston -76.79 17.97|1475 Jamaica/Índias Ocid;1487 Jamaica/Índias Ocid;1499 Jamaica/Índias Ocid
Sydney 151.21 -33.87|1475 Povos;1487 Povos;1499 Povos
Alice_Springs 133.88 -23.7|1475 Arrernte;1487 Arrernte;1499 Arrernte
Auckland 174.76 -36.85|1475 Nova Zel;1487 Nova Zel;1499 Nova Zel
Honolulu -157.86 21.31|1475 Reino/Reinos/Ilhas Hav;1487 Reino/Reinos/Ilhas Hav;1499 Reino/Reinos/Ilhas Hav
Papeete -149.57 -17.54|1475 Taiti/Reino/Povos;1487 Taiti/Reino/Povos;1499 Taiti/Reino/Povos'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in re.split(r';(?! )',r):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q in('-','*None') if x in('*','-') else q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
