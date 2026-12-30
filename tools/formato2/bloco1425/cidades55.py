"""Prova do bloco 1425-1449: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades55.py [b55-formas.json]"""
import json,re,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b55-formas.json')); S=[s for s in S if s['y0']<=1885]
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
T='''Paris 2.35 48.86|1425 França (Hen;1435 França (Hen;1436 Reino da Fra
Rouen 1.1 49.44|1425 França (Hen;1448 França (Hen;1449 Reino da Fra
Caen -.37 49.18|1425 França (Hen;1449 França (Hen
Reims 4.03 49.25|1425 França (Hen;1428 França (Hen;1429 Reino da Fra
Orléans 1.9 47.9|1425 Reino da Fra;1428 Reino da Fra;1449 Reino da Fra
Chartres 1.49 48.44|1431 França (Hen;1432 Reino da Fra
Meaux 2.88 48.96|1438 França (Hen;1439 Reino da Fra
Le_Mans .2 48.0|1425 França (Hen;1447 França (Hen;1448 Reino da Fra
Amiens 2.3 49.89|1425 França (Hen;1434 França (Hen;1435 Estado Bor
Bordeaux -.58 44.84|1425 Guiena;1449 Guiena
Dijon 5.04 47.32|1425 Estado Bor;1449 Estado Bor
Haia 4.31 52.08|1425 Holanda, Z;1432 Holanda, Z;1433 Estado Bor
Bruxelas 4.35 50.85|1425 Ducado de Bra;1429 Ducado de Bra;1430 Estado Bor
Namur 4.87 50.46|1428 Condado de Nam;1429 Estado Bor
Luxemburgo 6.13 49.61|1425 Ducado de Lux;1442 Ducado de Lux;1443 Estado Bor
Praga 14.42 50.09|1425 Boêmia (hus;1435 Boêmia (hus;1436 Reino da Boê
Brno 16.61 49.2|1425 Ducado da Áus;1435 Ducado da Áus;1436 Reino da Boê
Viena 16.37 48.21|1425 Ducado da Áus;1438 Ducado da Áus;1439 Terras dos Hab
Innsbruck 11.39 47.27|1425 Tirol;1438 Tirol;1439 Terras dos Hab;1446 Tirol
Ingolstadt 11.42 48.76|1425 Ducado da Baviera-Ing;1446 Ducado da Baviera-Ing;1447 Ducado da Baviera-Lan
Estocolmo 18.07 59.33|1425 Suécia (Uni;1434 Suécia (em;1440 Suécia (Uni;1448 Reino da Sué
Visby 18.3 57.63|1439 Gotlândia;1448 Gotlândia;1449 Dinamarca
Milão 9.19 45.46|1425 Ducado de Milão;1446 Ducado de Milão;1447 República Amb;1449 República Amb
Bréscia 10.22 45.54|1425 Ducado de Milão;1426 República de Ven
Bérgamo 9.67 45.7|1427 Ducado de Milão;1428 República de Ven
Ravena 12.2 44.42|1425 Senhorio de Rav;1440 Senhorio de Rav;1441 República de Ven
Gênova 8.93 44.41|1425 Gênova (sob o du;1434 Gênova (sob o du;1435 República de Gên
Nápoles 14.25 40.85|1425 Reino de Nápoles (dinastia de Anj;1435 Reino de Nápoles (dis;1442 Reino de Nápoles (dinastia de Ara
Constantinopla 28.97 41.01|1425 Império Biz;1449 Império Biz
Salônica 22.95 40.63|1425 República de Ven;1429 República de Ven;1430 Império Oto
Ioannina 20.85 39.66|1425 Despotado do;1429 Despotado do;1430 Império Oto
Arta 20.98 39.16|1448 Despotado do;1449 Império Oto
Mistra 22.37 37.07|1425 Despotado da Mor;1449 Despotado da Mor
Belgrado 20.46 44.82|1425 Despotado da Sér;1426 Despotado da Sér;1427 Reino da Hun
Smederevo 20.93 44.66|1438 Despotado da Sér;1439 Império Oto;1443 Império Oto;1444 Despotado da Sér
Krujë 19.79 41.51|1425 Império Oto;1442 Império Oto;1443 Liga de Lez
İzmir 27.14 38.42|1425 Beilhique de Ayd;1426 Império Oto
Kütahya 29.98 39.42|1425 Beilhique de Ger;1428 Beilhique de Ger;1429 Império Oto
Konya 32.48 37.87|1425 Beilhique de Car;1449 Beilhique de Car
Polotsk 28.77 55.49|1431 Grão-Ducado da Lit;1432 Lituânia (Š;1436 Lituânia (Š;1437 Grão-Ducado da Lit
Kiev 30.52 50.45|1432 Lituânia (Š;1437 Lituânia (Š;1438 Grão-Ducado da Lit
Cazã 49.1 55.79|1425 Horda de;1437 Horda de;1438 Canato de Caz
Simferopol 34.1 45.2|1440 Horda de;1441 Canato da Cri
Gdańsk 18.65 54.35|1425 Estado da Ord;1449 Estado da Ord
Tabriz 46.29 38.08|1425 Qara;1449 Qara
Shiraz 52.53 29.61|1425 Império Tim;1446 Império Tim;1447 Pérsia cen
Herat 62.2 34.35|1425 Império Tim;1446 Império Tim;1447 Sultanato Tim
Samarcanda 66.97 39.65|1425 Império Tim;1447 Samarcanda (Ulu;1449 Samarcanda (Ulu
Baçorá 47.8 30.48|1425 Jalaíridas;1431 Jalaíridas;1432 Qara
Délhi 77.21 28.65|1425 Sultanato de Délhi (din;1449 Sultanato de Délhi (din
Multan 71.45 30.2|1425 Sultanato de Délhi (din;1442 Sultanato de Délhi (din;1443 Sultanato de Mul
Cuttack 85.88 20.46|1425 Reino dos Gan;1433 Reino dos Gan;1434 Reino de Orissa
Jaffna 80.02 9.67|1425 Reino de Jaf;1448 Reino de Jaf;1449 Reino de Kot
Hanói 105.84 21.03|1425 Jiaozhi;1426 Jiaozhi;1427 Đại
Sukhothai 99.8 17.0|1425 Reino de Suk;1437 Reino de Suk;1438 Reino de Ayu
Mayapan -89.46 20.63|1425 Liga de May;1440 Liga de May
Cusco -71.97 -13.52|1425 Reino de Cus;1437 Reino de Cus;1438 Império Inc
Pequim 116.4 39.9|1425 Dinastia Ming;1449 Dinastia Ming
Atenas 23.73 37.98|1425 Ducado de Ate;1437 Ducado de Ate;1449 Ducado de Ate
Calcídia 23.6 38.46|1425 República de Ven;1437 República de Ven;1449 República de Ven
Mitilene 26.55 39.1|1425 Senhorio de Les;1437 Senhorio de Les;1449 Senhorio de Les
Trebizonda 39.72 41.0|1425 Império de Tre;1437 Império de Tre;1449 Império de Tre
Sinope 35.08 41.97|1425 Beilhique de Can;1437 Beilhique de Can;1449 Beilhique de Can
Alanya 32.0 36.55|1425 Beilhique de Ala;1437 Beilhique de Ala;1449 Beilhique de Ala
Pristina 21.16 42.66|1425 Despotado da Sér;1437 Despotado da Sér;1449 Despotado da Sér
Jajce 17.27 44.34|1425 Reino da Bós;1437 Reino da Bós;1449 Reino da Bós
Mostar 17.81 43.34|1425 Ducado de San;1437 Ducado de San;1449 Ducado de San
Caffa 35.38 45.03|1425 Gazária;1437 Gazária;1449 Gazária
Mangup 33.81 44.6|1425 Principado de The;1437 Principado de The;1449 Principado de The
Kilia 29.26 45.45|1425 Principado da Val;1437 Principado da Val;1449 Principado da Val
Yaroslavl 39.89 57.63|1425 Principado de Yar;1437 Principado de Yar;1449 Principado de Yar
Rostov 39.41 57.19|1425 Principado de Ros;1437 Principado de Ros;1449 Principado de Ros
Novgorod 31.27 58.52|1425 República de Nov;1437 República de Nov;1449 República de Nov
Chojnice 17.56 53.7|1425 Estado da Ord;1437 Estado da Ord;1449 Estado da Ord
Malbork 19.03 54.04|1425 Estado da Ord;1437 Estado da Ord;1449 Estado da Ord
Königsberg 20.51 54.71|1425 Estado da Ord;1437 Estado da Ord;1449 Estado da Ord
Celje 15.27 46.23|1425 Condado de Cil;1437 Condado de Cil;1449 Condado de Cil
Kiel 10.13 54.32|1425 Schleswig;1437 Schleswig;1449 Schleswig
Kirkwall -2.96 58.98|1425 Dinamarca;1437 Dinamarca;1449 Dinamarca
Berwick -2.01 55.77|1425 Reino da Ing;1437 Reino da Ing;1449 Reino da Ing
Bayonne -1.47 43.49|1425 Guiena;1437 Guiena;1449 Guiena
Arnhem 5.91 51.98|1425 Ducado de Gue;1437 Ducado de Gue;1449 Ducado de Gue
Auch .58 43.65|1425 Condado de Arm;1437 Condado de Arm;1449 Condado de Arm
Perpinhã 2.9 42.7|1425 Coroa de Ara;1437 Coroa de Ara;1449 Coroa de Ara
Barcelona 2.17 41.39|1425 Coroa de Ara;1437 Coroa de Ara;1449 Coroa de Ara
Gibraltar -5.35 36.14|1425 Emirado de Gra;1437 Emirado de Gra;1449 Emirado de Gra
Tânger -5.81 35.77|1425 Sultanato Mer;1437 Sultanato Mer;1449 Sultanato Mer
Fez -5.0 34.03|1425 Sultanato Mer;1437 Sultanato Mer;1449 Sultanato Mer
Cesena 12.24 44.14|1425 Senhorio de Ces;1437 Senhorio de Ces;1449 Senhorio de Ces
Famagusta 33.94 35.12|1425 Famagusta;1437 Famagusta;1449 Famagusta
Tbilisi 44.8 41.72|1425 Reino da Geó;1437 Reino da Geó;1449 Reino da Geó
Bagdá 44.36 33.31|1425 Qara;1437 Qara;1449 Qara
Isfahan 51.67 32.65|1425 Pérsia cen;1437 Pérsia cen;1449 Pérsia cen
Junagadh 70.46 21.52|1425 Junagadh;1437 Junagadh;1449 Junagadh
Kandy 80.64 7.29|1425 Reino de Kot;1437 Reino de Kot;1449 Reino de Kot
Quy Nhơn 109.0 13.85|1425 Champa;1437 Champa;1449 Champa
Taizz 44.02 13.58|1425 Sultanato Ras;1437 Sultanato Ras;1449 Sultanato Ras
Tombuctu -3.0 16.77|1425 Tuaregues;1437 Tuaregues;1449 Tuaregues
Djenné -4.55 13.9|1425 Reino de Dje;1437 Reino de Dje;1449 Reino de Dje
Cairo 31.24 30.05|1425 Sultanato Mam;1437 Sultanato Mam;1449 Sultanato Mam
Tlaxcala -98.24 19.32|1425 Tlax;1437 Tlax;1449 Tlax
Breslávia 17.03 51.11|1425 Reino da Boêmia;1437 Reino da Boêmia;1449 Reino da Boêmia
Dresden 13.74 51.05|1425 Eleitorado da Saxônia;1437 Eleitorado da Saxônia;1449 Eleitorado da Saxônia
Nancy 6.18 48.69|1425 Ducado da Lorena;1437 Ducado da Lorena;1449 Ducado da Lorena
Toro -5.39 41.52|1425 Coroa de Castela;1437 Coroa de Castela;1449 Coroa de Castela
Nicósia 33.36 35.17|1425 *Reino de Chipre (Lusignan);1437 *Reino de Chipre (Lusignan);1449 *Reino de Chipre (Lusignan)
Vijaya 109.05 13.9|1425 Champa;1437 Champa;1449 Champa
Taraz 71.4 42.9|1425 Mogulistão;1437 Mogulistão;1449 Mogulistão
Oujda -1.9 34.68|1425 Sultanato Merínida;1437 Sultanato Merínida;1449 Sultanato Merínida
Zaqatala 46.65 41.62|1425 Reino da Geórgia;1437 Reino da Geórgia;1449 Reino da Geórgia
Cherdyn 56.48 60.4|1425 Grande Perm;1437 Grande Perm;1449 Grande Perm
Sudak 34.97 44.85|1425 Gazária (colônias genovesas);1437 Gazária (colônias genovesas);1449 Gazária (colônias genovesas)
Balaklava 33.6 44.52|1425 Gazária (colônias genovesas);1437 Gazária (colônias genovesas);1449 Gazária (colônias genovesas)
Kerch 36.47 45.35|1425 Gazária (colônias genovesas);1437 Gazária (colônias genovesas);1449 Gazária (colônias genovesas)
Merv 62.0 37.66|1425 Sultanato Tim;1437 Sultanato Tim;1449 Sultanato Tim
Veliky_Ustyug 46.3 60.76|1425 Ustyug (Dmitri Shemyaka);1437 Ustyug (Dmitri Shemyaka);1449 Ustyug (Dmitri Shemyaka)
Kandahar 65.71 31.61|1425 Sultanato Timúrida de Herat;1437 Sultanato Timúrida de Herat;1449 Sultanato Timúrida de Herat
Bukhara 64.42 39.77|1425 Samarcanda (timúrida Abdullah);1437 Samarcanda (timúrida Abdullah);1449 Samarcanda (timúrida Abdullah)
Tasquente 69.28 41.31|1425 Samarcanda (timúrida Abdullah);1437 Samarcanda (timúrida Abdullah);1449 Samarcanda (timúrida Abdullah)
Hami 93.51 42.83|1425 Mogulistão;1437 Mogulistão;1449 Mogulistão
Goa 73.9 15.49|1425 Império de Vijayanagara;1437 Império de Vijayanagara;1449 Império de Vijayanagara
Tashkent 69.25 41.3|1425 Samarcanda (timúrida Abdullah);1437 Samarcanda (timúrida Abdullah);1449 Samarcanda (timúrida Abdullah)
Corte 9.15 42.31|1425 República de Gênova;1437 República de Gênova;1449 República de Gênova
Bucara 64.42 39.77|1425 Samarcanda (timúrida Abdullah);1437 Samarcanda (timúrida Abdullah);1449 Samarcanda (timúrida Abdullah)
Yverdon 6.64 46.78|1425 Ducado de Saboia;1437 Ducado de Saboia;1449 Ducado de Saboia
Venlo 6.17 51.37|1425 Estado Borgonhês (Filipe, o Bom);1437 Estado Borgonhês (Filipe, o Bom);1449 Estado Borgonhês (Filipe, o Bom)
Bautzen 14.42 51.18|1425 Reino da Boêmia;1437 Reino da Boêmia;1449 Reino da Boêmia
Demak 110.64 -6.89|1425 Império Majapahit;1437 Império Majapahit;1449 Império Majapahit
Antuérpia 4.4 51.22|1425 Estado Borgonhês (Filipe, o Bom);1437 Estado Borgonhês (Filipe, o Bom);1449 Estado Borgonhês (Filipe, o Bom)
Cambrai 3.24 50.18|1425 Estado Borgonhês (Filipe, o Bom);1437 Estado Borgonhês (Filipe, o Bom);1449 Estado Borgonhês (Filipe, o Bom)
Lille 3.06 50.63|1425 Estado Borgonhês (Filipe, o Bom);1437 Estado Borgonhês (Filipe, o Bom);1449 Estado Borgonhês (Filipe, o Bom)
Breda_NL 4.78 51.59|1425 Estado Borgonhês (Filipe, o Bom);1437 Estado Borgonhês (Filipe, o Bom);1449 Estado Borgonhês (Filipe, o Bom)
Amsterdã 4.9 52.37|1425 Estado Borgonhês (Filipe, o Bom);1437 Estado Borgonhês (Filipe, o Bom);1449 Estado Borgonhês (Filipe, o Bom)
Semarang 110.42 -7.1|1425 Império Majapahit;1437 Império Majapahit;1449 Império Majapahit
Bergen_op_Zoom 4.29 51.49|1425 Estado Borgonhês (Filipe, o Bom);1437 Estado Borgonhês (Filipe, o Bom);1449 Estado Borgonhês (Filipe, o Bom)
Yogyakarta 110.36 -7.8|1425 Império Majapahit;1437 Império Majapahit;1449 Império Majapahit
Bois-le-Duc 5.3 51.69|1425 Estado Borgonhês (Filipe, o Bom);1437 Estado Borgonhês (Filipe, o Bom);1449 Estado Borgonhês (Filipe, o Bom)
Montmédy 5.37 49.52|1425 Estado Borgonhês (Filipe, o Bom);1437 Estado Borgonhês (Filipe, o Bom);1449 Estado Borgonhês (Filipe, o Bom)
Ypres 2.88 50.85|1425 Estado Borgonhês (Filipe, o Bom);1437 Estado Borgonhês (Filipe, o Bom);1449 Estado Borgonhês (Filipe, o Bom)
Odawara 139.15 35.26|1425 *Japão (xogunato Ashikaga);1437 *Japão (xogunato Ashikaga);1449 *Japão (xogunato Ashikaga)
Van 43.38 38.5|1425 Qara Qoyunlu (Ovelha Negra);1437 Qara Qoyunlu (Ovelha Negra);1449 Qara Qoyunlu (Ovelha Negra)
Mashhad 59.6 36.3|1425 Sultanato Tim;1437 Sultanato Tim;1449 Sultanato Tim
Erevan 44.51 40.18|1425 Qara Qoyunlu (Ovelha Negra);1437 Qara Qoyunlu (Ovelha Negra);1449 Qara Qoyunlu (Ovelha Negra)
Cabul 69.17 34.53|1425 Sultanato Timúrida de Herat;1437 Sultanato Timúrida de Herat;1449 Sultanato Timúrida de Herat
Balkh 66.9 36.76|1425 Sultanato Tim;1437 Sultanato Tim;1449 Sultanato Tim
Samarkand 66.96 39.65|1425 Samarcanda;1437 Samarcanda;1449 Samarcanda
Andijan 72.34 40.78|1425 Samarcanda (timúrida Abdullah);1437 Samarcanda (timúrida Abdullah);1449 Samarcanda (timúrida Abdullah)
Áden 45.03 12.79|1425 Sultanato Rassúlida do Iêmen;1437 Sultanato Rassúlida do Iêmen;1449 Sultanato Rassúlida do Iêmen
Zabid 43.32 14.2|1425 Sultanato Rassúlida do Iêmen;1437 Sultanato Rassúlida do Iêmen;1449 Sultanato Rassúlida do Iêmen
Aden 45.03 12.79|1425 Sultanato Rassúlida do Iêmen;1437 Sultanato Rassúlida do Iêmen;1449 Sultanato Rassúlida do Iêmen
Moca 43.25 13.32|1425 Sultanato Rassúlida do Iêmen;1437 Sultanato Rassúlida do Iêmen;1449 Sultanato Rassúlida do Iêmen
Kirkuk 44.39 35.47|1425 Qara Qoyunlu (Ovelha Negra);1437 Qara Qoyunlu (Ovelha Negra);1449 Qara Qoyunlu (Ovelha Negra)
Erivã 44.51 40.18|1425 Qara Qoyunlu (Ovelha Negra);1437 Qara Qoyunlu (Ovelha Negra);1449 Qara Qoyunlu (Ovelha Negra)
Kapan 46.41 39.2|1425 Qara Qoyunlu (Ovelha Negra);1437 Qara Qoyunlu (Ovelha Negra);1449 Qara Qoyunlu (Ovelha Negra)
Tóquio 139.69 35.69|1425 *Japão (xogunato Ashikaga);1437 *Japão (xogunato Ashikaga);1449 *Japão (xogunato Ashikaga)
Ardabil 48.29 38.25|1425 Qara Qoyunlu (Ovelha Negra);1437 Qara Qoyunlu (Ovelha Negra);1449 Qara Qoyunlu (Ovelha Negra)
Klaipėda 21.13 55.71|1425 Estado da Ordem Teutônica;1437 Estado da Ordem Teutônica;1449 Estado da Ordem Teutônica
Teerã 51.40 35.69|1425 Pérsia central (timúrida Muhammad);1437 Pérsia central (timúrida Muhammad);1449 Pérsia central (timúrida Muhammad)
Kerman 57.08 30.28|1425 Pérsia central (timúrida Muhammad);1437 Pérsia central (timúrida Muhammad);1449 Pérsia central (timúrida Muhammad)
Gorgan 54.44 36.84|1425 Sultanato Timúrida de Herat;1437 Sultanato Timúrida de Herat;1449 Sultanato Timúrida de Herat
Hetauda 85.03 27.43|1425 Chefias do Terai central (Nepal);1437 Chefias do Terai central (Nepal);1449 Chefias do Terai central (Nepal)
Saluzzo 7.49 44.65|1425 Marquesado de Sal;1437 Marquesado de Sal;1449 Marquesado de Sal
Shaki 47.17 41.2|1425 Shaki (senhores locais);1437 Shaki (senhores locais);1449 Shaki (senhores locais)
Kediri 112.01 -7.82|1425 Império Majapahit;1437 Império Majapahit;1449 Império Majapahit
Arzila -6.03 35.46|1425 Sultanato Merínida;1437 Sultanato Merínida;1449 Sultanato Merínida
Lahore 74.34 31.55|1425 Punjab (Bahlul Lodi);1437 Punjab (Bahlul Lodi);1449 Punjab (Bahlul Lodi)
Gifu 136.76 35.42|1425 *Japão (xogunato Ashikaga);1437 *Japão (xogunato Ashikaga);1449 *Japão (xogunato Ashikaga)
Bharatpur 77.49 27.22|1425 Sultanato de Délhi (dinastia Sayyid);1437 Sultanato de Délhi (dinastia Sayyid);1449 Sultanato de Délhi (dinastia Sayyid)
Delhi 77.21 28.65|1425 Sultanato de Délhi (dinastia Sayyid);1437 Sultanato de Délhi (dinastia Sayyid);1449 Sultanato de Délhi (dinastia Sayyid)
Agra 78.02 27.18|1425 Sultanato de Délhi (dinastia Sayyid);1437 Sultanato de Délhi (dinastia Sayyid);1449 Sultanato de Délhi (dinastia Sayyid)
Bareilly 79.42 28.36|1425 Sultanato de Délhi (dinastia Sayyid);1437 Sultanato de Délhi (dinastia Sayyid);1449 Sultanato de Délhi (dinastia Sayyid)
Rampur 79.03 28.81|1425 Sultanato de Délhi (dinastia Sayyid);1437 Sultanato de Délhi (dinastia Sayyid);1449 Sultanato de Délhi (dinastia Sayyid)
Patiala 76.39 30.34|1425 Punjab (Bahlul Lodi);1437 Punjab (Bahlul Lodi);1449 Punjab (Bahlul Lodi)
Surabaya 112.74 -7.26|1425 Império Majapahit;1437 Império Majapahit;1449 Império Majapahit
Pilsen 13.38 49.75|1425 Reino da Boêmia;1437 Reino da Boêmia;1449 Reino da Boêmia
Salé -6.8 34.04|1425 Sultanato Merínida;1437 Sultanato Merínida;1449 Sultanato Merínida
Tétouan -5.4 35.55|1425 Sultanato Merínida;1437 Sultanato Merínida;1449 Sultanato Merínida
Rabat -6.83 34.0|1425 Sultanato Merínida;1437 Sultanato Merínida;1449 Sultanato Merínida
Mehdia -6.65 34.26|1425 Sultanato Merínida;1437 Sultanato Merínida;1449 Sultanato Merínida
Malang 112.63 -7.98|1425 Império Majapahit;1437 Império Majapahit;1449 Império Majapahit
Surabaia 112.7 -7.3|1425 Império Majapahit;1437 Império Majapahit;1449 Império Majapahit
Kulmbach 11.45 50.11|1425 Margraviato de Brandemburgo-Kulm;1437 Margraviato de Brandemburgo-Kulm;1449 Margraviato de Brandemburgo-Kulm
Kyoto 135.77 35.01|1425 *Japão (xogunato Ashikaga);1437 *Japão (xogunato Ashikaga);1449 *Japão (xogunato Ashikaga)
Yamaguchi 131.47 34.18|1425 *Japão (xogunato Ashikaga);1437 *Japão (xogunato Ashikaga);1449 *Japão (xogunato Ashikaga)
Nagoya 136.9 35.18|1425 *Japão (xogunato Ashikaga);1437 *Japão (xogunato Ashikaga);1449 *Japão (xogunato Ashikaga)
Fukui 136.22 36.06|1425 *Japão (xogunato Ashikaga);1437 *Japão (xogunato Ashikaga);1449 *Japão (xogunato Ashikaga)
Shizuoka 138.38 34.98|1425 *Japão (xogunato Ashikaga);1437 *Japão (xogunato Ashikaga);1449 *Japão (xogunato Ashikaga)
Matsue 133.05 35.47|1425 *Japão (xogunato Ashikaga);1437 *Japão (xogunato Ashikaga);1449 *Japão (xogunato Ashikaga)
Moers 6.63 51.45|1425 Condado de Moers;1437 Condado de Moers;1449 Condado de Moers
Quioto 135.77 35.01|1425 *Japão (xogunato Ashikaga);1437 *Japão (xogunato Ashikaga);1449 *Japão (xogunato Ashikaga)
Bayreuth 11.58 49.95|1425 Margraviato de Brandemburgo-Kulmbach;1437 Margraviato de Brandemburgo-Kulmbach;1449 Margraviato de Brandemburgo-Kulmbach
Elbląg 19.4 54.15|1425 Estado da Ordem Teutônica;1437 Estado da Ordem Teutônica;1449 Estado da Ordem Teutônica
Tobolsk 68.25 58.2|1425 Canato de Tiumen (Abu'l-Khayr);1437 Canato de Tiumen (Abu'l-Khayr);1449 Canato de Tiumen (Abu'l-Khayr)
Kagoshima 130.56 31.6|1425 *Japão (xogunato Ashikaga);1437 *Japão (xogunato Ashikaga);1449 *Japão (xogunato Ashikaga)
Timbuctu -3.0 16.77|1425 Tuaregues;1437 Tuaregues;1449 Tuaregues
Azov 39.42 47.11|1425 Tana (colônias de Veneza e Gênova);1437 Tana (colônias de Veneza e Gênova);1449 Tana (colônias de Veneza e Gênova)
Emden 7.21 53.37|1425 Frísia Oriental (casa Cirksena);1437 Frísia Oriental (casa Cirksena);1449 Frísia Oriental (casa Cirksena)
Inverness -4.25 57.47|1425 Senhorio das Ilhas (MacDonald);1437 Senhorio das Ilhas (MacDonald);1449 Senhorio das Ilhas (MacDonald)
Nha_Trang 109.17 12.25|1425 Champa;1437 Champa;1449 Champa
Chittagong 91.83 22.35|1425 Sultanato de Bengala (dinastia Ilyas Sha;1437 Sultanato de Bengala (dinastia Ilyas Sha;1449 Sultanato de Bengala (dinastia Ilyas Sha
Podgorica 19.26 42.44|1425 Despotado da Sérvia;1437 Despotado da Sérvia;1449 Despotado da Sérvia
Sarajevo 18.41 43.86|1425 Reino da Bósnia;1437 Reino da Bósnia;1449 Reino da Bósnia
Vyborg 28.73 60.71|1425 Reino da Suécia (Carlos Knutsson);1437 Reino da Suécia (Carlos Knutsson);1449 Reino da Suécia (Carlos Knutsson)
Turku 22.27 60.45|1425 Reino da Suécia (Carlos Knutsson);1437 Reino da Suécia (Carlos Knutsson);1449 Reino da Suécia (Carlos Knutsson)
Helsinque 24.94 60.17|1425 Reino da Suécia (Carlos Knutsson);1437 Reino da Suécia (Carlos Knutsson);1449 Reino da Suécia (Carlos Knutsson)
Savonlinna 28.88 61.87|1425 Reino da Suécia (Carlos Knutsson);1437 Reino da Suécia (Carlos Knutsson);1449 Reino da Suécia (Carlos Knutsson)
Kragujevac 20.92 44.02|1425 Despotado da Sérvia;1437 Despotado da Sérvia;1449 Despotado da Sérvia
Petropavl 69.15 54.0|1425 Canato Uzbeque (Abu'l-Khayr);1437 Canato Uzbeque (Abu'l-Khayr);1449 Canato Uzbeque (Abu'l-Khayr)
Aktobe 57.2 50.28|1425 Canato Uzbeque (Abu'l-Khayr);1437 Canato Uzbeque (Abu'l-Khayr);1449 Canato Uzbeque (Abu'l-Khayr)
Kyzylorda 65.5 44.85|1425 Canato Uzbeque (Abu'l-Khayr);1437 Canato Uzbeque (Abu'l-Khayr);1449 Canato Uzbeque (Abu'l-Khayr)
Baikonur 63.38 45.98|1425 Canato Uzbeque (Abu'l-Khayr);1437 Canato Uzbeque (Abu'l-Khayr);1449 Canato Uzbeque (Abu'l-Khayr)
Istambul 28.98 41.01|1425 Império Bizantino;1437 Império Bizantino;1449 Império Bizantino
Kutaisi 42.7 42.25|1425 Reino da Geórgia;1437 Reino da Geórgia;1449 Reino da Geórgia
Jolo 121.0 6.05|1425 *Reinos e sultanatos locais;1437 *Reinos e sultanatos locais;1449 *Reinos e sultanatos locais
Tver 35.9 56.86|1425 Grão-Principado de Tve;1437 Grão-Principado de Tve;1449 Grão-Principado de Tve
Vyatka 49.66 58.6|1425 Terra de Vya;1437 Terra de Vya;1449 Terra de Vya
Pskov 28.33 57.82|1425 República de Psk;1437 República de Psk;1449 República de Psk
Riazã 39.72 54.62|1425 Grão-Principado de Ria;1437 Grão-Principado de Ria;1449 Grão-Principado de Ria
Moscou 37.62 55.75|1425 Grão-Principado de Mos;1437 Grão-Principado de Mos;1449 Grão-Principado de Mos
Smolensk 32.05 54.78|1425 Grão-Ducado da Lit;1437 Grão-Ducado da Lit;1449 Grão-Ducado da Lit
Akkerman 30.35 46.2|1425 Principado da Mol;1437 Principado da Mol;1449 Principado da Mol
Graz 15.44 47.07|1425 Terras dos Hab;1437 Terras dos Hab;1449 Terras dos Hab
Lienz 12.77 46.83|1425 Condado de Gor;1437 Condado de Gor;1449 Condado de Gor
Buda 19.04 47.5|1425 Reino da Hun;1437 Reino da Hun;1449 Reino da Hun
Stuttgart 9.18 48.78|1425 Condado de Wür;1437 Condado de Wür;1449 Condado de Wür
Islay -6.2 55.75|1425 Senhorio das;1437 Senhorio das;1449 Senhorio das
Besançon 6.2 47.0|1425 Estado Bor;1437 Estado Bor;1449 Estado Bor
Arras 2.78 50.29|1425 Estado Bor;1437 Estado Bor;1449 Estado Bor
Rennes -1.68 48.11|1425 Ducado da Bre;1437 Ducado da Bre;1449 Ducado da Bre
Aix 5.45 43.53|1425 Condado da Pro;1437 Condado da Pro;1449 Condado da Pro
Burgos -3.7 42.34|1425 Coroa de Cas;1437 Coroa de Cas;1449 Coroa de Cas
Saragoça -0.88 41.65|1425 Coroa de Ara;1437 Coroa de Ara;1449 Coroa de Ara
Palermo 13.36 38.12|1425 Coroa de Ara;1437 Coroa de Ara;1449 Coroa de Ara
Granada -3.6 37.18|1425 Emirado de Gra;1437 Emirado de Gra;1449 Emirado de Gra
Málaga -4.42 36.72|1425 Emirado de Gra;1437 Emirado de Gra;1449 Emirado de Gra
Las Palmas -15.45 28.1|1425 Canárias (gua;1437 Canárias (gua;1449 Canárias (gua
Tenerife -16.55 28.35|1425 Canárias (gua;1437 Canárias (gua;1449 Canárias (gua
Cremona 10.02 45.13|1425 Ducado de Milão (Sfo;1437 Ducado de Milão (Sfo;1449 Ducado de Milão (Sfo
Pisa 10.4 43.72|1425 República de Flo;1437 República de Flo;1449 República de Flo
Rovigo 11.79 45.07|1425 Ducado de;1437 Ducado de;1449 Ducado de
Rimini 12.57 44.06|1425 Senhorio de Rim;1437 Senhorio de Rim;1449 Senhorio de Rim
Forlì 12.04 44.22|1425 Forlì;1437 Forlì;1449 Forlì
Otranto 18.49 40.15|1425 Reino de Náp;1437 Reino de Náp;1449 Reino de Náp
Rodes 28.22 36.43|1425 Rodes;1437 Rodes;1449 Rodes
Lepanto 21.83 38.39|1425 República de Ven;1437 República de Ven;1449 República de Ven
Modon 21.7 36.85|1425 República de Ven;1437 República de Ven;1449 República de Ven
Cefalônia 20.55 38.2|1425 Condado Pal;1437 Condado Pal;1449 Condado Pal
Shkodër 19.51 42.07|1425 República de Ven;1437 República de Ven;1449 República de Ven
Cetinje 18.92 42.39|1425 Principado da Zet;1437 Principado da Zet;1449 Principado da Zet
Damasco 36.29 33.51|1425 Sultanato Mam;1437 Sultanato Mam;1449 Sultanato Mam
Kashgar 75.99 39.47|1425 Mogul;1437 Mogul;1449 Mogul
Jaunpur 82.68 25.75|1425 Sultanato de Jau;1437 Sultanato de Jau;1449 Sultanato de Jau
Bidar 77.52 17.91|1425 Sultanato Bah;1437 Sultanato Bah;1449 Sultanato Bah
Champaner 73.53 22.48|1425 Reino de Cham;1437 Reino de Cham;1449 Reino de Cham
Catmandu 85.32 27.71|1425 Reino Mal;1437 Reino Mal;1449 Reino Mal
Ceuta -5.31 35.89|1425 Ceuta (Portugal);1437 Ceuta (Portugal);1449 Ceuta (Portugal)
Songhai 0.04 16.27|1425 Império Son;1437 Império Son;1449 Império Son
Tenochtitlán -99.13 19.43|1425 Império Ast;1437 Império Ast;1449 Império Ast
Almaty 76.9 43.25|1425 Mogulistão;1437 Mogulistão;1449 Mogulistão
Bishkek 74.6 42.87|1425 Mogulistão;1437 Mogulistão;1449 Mogulistão
Yining 81.3 43.9|1425 Mogulistão;1437 Mogulistão;1449 Mogulistão
Derbent 48.29 42.06|1425 Xirvan;1437 Xirvan;1449 Xirvan
Leeuwarden 5.8 53.2|1425 Frísia (com;1437 Frísia (com;1449 Frísia (com
Cetinje 18.92 42.39|1425 Principado da Zeta;1437 Principado da Zeta;1449 Principado da Zeta
Samarinda 117.1 -0.5|1425 Reino de Kutai;1437 Reino de Kutai;1449 Reino de Kutai
Vladikavkaz 44.68 43.02|1425 Ossétia;1437 Ossétia;1449 Ossétia
Makhachkala 47.4 42.98|1425 Chechênia e Dag;1437 Chechênia e Dag;1449 Chechênia e Dag
Chania 24.02 35.5|1425 República de Veneza;1437 República de Veneza;1449 República de Veneza
Heraklion 25.14 35.33|1425 República de Veneza;1437 República de Veneza;1449 República de Veneza
Marib 45.32 15.46|1425 Tribos árabes;1437 Tribos árabes;1449 Tribos árabes
Voznesensk 31.33 47.57|1425 Campos Selvagens;1437 Campos Selvagens;1449 Campos Selvagens
Artvin 41.82 41.18|1425 Atabegado de Samtskhe;1437 Atabegado de Samtskhe;1449 Atabegado de Samtskhe
Batumi 41.68 41.62|1425 Principado da Gúria;1437 Principado da Gúria;1449 Principado da Gúria
Perm 56.25 58.0|1425 Bashkíria;1437 Bashkíria;1449 Bashkíria
Taghaza -5.0 23.6|1425 Tribos mouras;1437 Tribos mouras;1449 Tribos mouras
Finale 8.34 44.17|1425 Marquesado de Finale;1437 Marquesado de Finale;1449 Marquesado de Finale
Stavropol 42.0 45.05|1425 Grande Horda;1437 Grande Horda;1449 Grande Horda
Bela 66.3 26.23|1425 Chefias brahuis;1437 Chefias brahuis;1449 Chefias brahuis
Messina 15.55 38.19|1425 Coroa de Ara;1437 Coroa de Ara;1449 Coroa de Ara
Trapani 12.55 38.0|1425 Coroa de Ara;1437 Coroa de Ara;1449 Coroa de Ara
Bakhchisarai 33.86 44.75|1425 Canato da Cri;1437 Canato da Cri;1449 Canato da Cri
Budva 18.86 42.3|1425 República de Ven;1437 República de Ven;1449 República de Ven
Pau -0.37 43.3|1425 Béarn;1437 Béarn;1449 Béarn
Saint-Jean-Pied-de-Port -1.24 43.16|1425 Reino de Navarra;1437 Reino de Navarra;1449 Reino de Navarra
Brindisi 17.94 40.63|1425 Reino de Nápoles (dinastia de Aragão);1437 Reino de Nápoles (dinastia de Aragão);1449 Reino de Nápoles (dinastia de Aragão)
Patna 85.14 25.59|1425 Sultanato de Jaunpur (Sharqi);1437 Sultanato de Jaunpur (Sharqi);1449 Sultanato de Jaunpur (Sharqi)
Guwahati 91.74 26.14|1425 Reino de Kamata (Khen);1437 Reino de Kamata (Khen);1449 Reino de Kamata (Khen)
Kharkiv 36.23 49.99|1425 Grão-Ducado da Lituânia;1437 Grão-Ducado da Lituânia;1449 Grão-Ducado da Lituânia
Mortara 8.74 45.25|1425 Ducado de Milão (Sforza);1437 Ducado de Milão (Sforza);1449 Ducado de Milão (Sforza)
Alessandria 8.61 44.91|1425 Ducado de Milão (Sforza);1437 Ducado de Milão (Sforza);1449 Ducado de Milão (Sforza)
Novara 8.62 45.45|1425 Ducado de Milão (Sforza);1437 Ducado de Milão (Sforza);1449 Ducado de Milão (Sforza)
Vigevano 8.86 45.32|1425 Ducado de Milão (Sforza);1437 Ducado de Milão (Sforza);1449 Ducado de Milão (Sforza)
Cooch_Behar 89.45 26.32|1425 Reino de Kamata (Khen);1437 Reino de Kamata (Khen);1449 Reino de Kamata (Khen)
Sondrio 9.87 46.17|1425 Ducado de Milão (Sforza);1437 Ducado de Milão (Sforza);1449 Ducado de Milão (Sforza)
Hyderabad 78.47 17.38|1425 Sultanato Bahmânida;1437 Sultanato Bahmânida;1449 Sultanato Bahmânida
Hyderabad_Decão 78.47 17.38|1425 Sultanato Bahmânida;1437 Sultanato Bahmânida;1449 Sultanato Bahmânida
Bari 16.87 41.1|1425 Reino de Nápoles (dinastia de Aragão);1437 Reino de Nápoles (dinastia de Aragão);1449 Reino de Nápoles (dinastia de Aragão)
La_Valletta 14.43 35.89|1425 Coroa de Aragão;1437 Coroa de Aragão;1449 Coroa de Aragão
Weimar 11.33 50.98|1425 Landgraviato da Turíngia (Guilherme III);1437 Landgraviato da Turíngia (Guilherme III);1449 Landgraviato da Turíngia (Guilherme III)
Dhaka 90.41 23.81|1425 Sultanato de Bengala (dinastia Ilyas Sha;1437 Sultanato de Bengala (dinastia Ilyas Sha;1449 Sultanato de Bengala (dinastia Ilyas Sha
Dhaka_Gaur 88.14 25.0|1425 Sultanato de Bengala (dinastia Ilyas Sha;1437 Sultanato de Bengala (dinastia Ilyas Sha;1449 Sultanato de Bengala (dinastia Ilyas Sha
Daca 90.41 23.81|1425 Sultanato de Bengala (dinastia Ilyas Sha;1437 Sultanato de Bengala (dinastia Ilyas Sha;1449 Sultanato de Bengala (dinastia Ilyas Sha
Hooghly 88.39 22.9|1425 Sultanato de Bengala (dinastia Ilyas Sha;1437 Sultanato de Bengala (dinastia Ilyas Sha;1449 Sultanato de Bengala (dinastia Ilyas Sha
Prome 95.22 18.82|1425 Reino de Ava;1437 Reino de Ava;1449 Reino de Ava
Murshidabad 88.27 24.18|1425 Sultanato de Bengala (dinastia Ilyas Sha;1437 Sultanato de Bengala (dinastia Ilyas Sha;1449 Sultanato de Bengala (dinastia Ilyas Sha
Midnapore 87.32 22.42|1425 Sultanato de Bengala (dinastia Ilyas Sha;1437 Sultanato de Bengala (dinastia Ilyas Sha;1449 Sultanato de Bengala (dinastia Ilyas Sha
Altenburg 12.43 50.99|1425 Landgraviato da Turíngia (Guilherme III);1437 Landgraviato da Turíngia (Guilherme III);1449 Landgraviato da Turíngia (Guilherme III)
Gota 10.7 50.95|1425 Landgraviato da Turíngia (Guilherme III);1437 Landgraviato da Turíngia (Guilherme III);1449 Landgraviato da Turíngia (Guilherme III)
Farrukhabad 79.58 27.40|1425 Sultanato de Jaunpur (Sharqi);1437 Sultanato de Jaunpur (Sharqi);1449 Sultanato de Jaunpur (Sharqi)
Lucknow 80.95 26.85|1425 Sultanato de Jaunpur (Sharqi);1437 Sultanato de Jaunpur (Sharqi);1449 Sultanato de Jaunpur (Sharqi)
Benares 82.97 25.32|1425 Sultanato de Jaunpur (Sharqi);1437 Sultanato de Jaunpur (Sharqi);1449 Sultanato de Jaunpur (Sharqi)
Varanasi 83.0 25.32|1425 Sultanato de Jaunpur (Sharqi);1437 Sultanato de Jaunpur (Sharqi);1449 Sultanato de Jaunpur (Sharqi)
Dorogobuzh 33.3 54.91|1425 Grão-Ducado da Lituânia;1437 Grão-Ducado da Lituânia;1449 Grão-Ducado da Lituânia
Starodub 32.77 52.59|1425 Grão-Ducado da Lituânia;1437 Grão-Ducado da Lituânia;1449 Grão-Ducado da Lituânia
Baturyn 32.88 51.34|1425 Grão-Ducado da Lituânia;1437 Grão-Ducado da Lituânia;1449 Grão-Ducado da Lituânia
Hlukhiv 33.91 51.68|1425 Grão-Ducado da Lituânia;1437 Grão-Ducado da Lituânia;1449 Grão-Ducado da Lituânia
São_Petersburgo 30.35 59.93|1425 República de Novgorod;1437 República de Novgorod;1449 República de Novgorod
Freiburg 7.85 48.0|1425 Tirol e Áustria Anterior (Sigismundo);1437 Tirol e Áustria Anterior (Sigismundo);1449 Tirol e Áustria Anterior (Sigismundo)
Merano 11.16 46.67|1425 Tirol e Áustria Anterior (Sigismundo);1437 Tirol e Áustria Anterior (Sigismundo);1449 Tirol e Áustria Anterior (Sigismundo)
Ahmadnagar 74.74 19.1|1425 Sultanato Bahmânida;1437 Sultanato Bahmânida;1449 Sultanato Bahmânida
Kuwait 47.98 29.37|1425 Costa do Cuaite (tribos árabes);1437 Costa do Cuaite (tribos árabes);1449 Costa do Cuaite (tribos árabes)
Port_of_Spain -61.51 10.65|1425 Povos indígenas;1437 Povos indígenas;1449 Povos indígenas
Daulatabad 75.21 19.94|1425 Sultanato Bahmânida;1437 Sultanato Bahmânida;1449 Sultanato Bahmânida
Cirebon 108.56 -6.71|1425 Reino da Sunda (Pajajaran);1437 Reino da Sunda (Pajajaran);1449 Reino da Sunda (Pajajaran)
Port-de-Paix -72.83 19.92|1425 Hispaniola (cacicados taínos);1437 Hispaniola (cacicados taínos);1449 Hispaniola (cacicados taínos)
Cap-Haïtien -72.2 19.76|1425 Hispaniola (cacicados taínos);1437 Hispaniola (cacicados taínos);1449 Hispaniola (cacicados taínos)
Porto_Príncipe -72.34 18.54|1425 Hispaniola (cacicados taínos);1437 Hispaniola (cacicados taínos);1449 Hispaniola (cacicados taínos)
Pune 73.86 18.52|1425 Sultanato Bahmânida;1437 Sultanato Bahmânida;1449 Sultanato Bahmânida
Nashik 73.79 20.0|1425 Sultanato Bahmânida;1437 Sultanato Bahmânida;1449 Sultanato Bahmânida
Raigad 73.44 18.23|1425 Sultanato Bahmânida;1437 Sultanato Bahmânida;1449 Sultanato Bahmânida
Porto_Longone 10.4 42.77|1425 Coroa de Aragão;1437 Coroa de Aragão;1449 Coroa de Aragão
Golmud 94.9 36.4|1425 Kokonor (tibetanos e mongóis locais);1437 Kokonor (tibetanos e mongóis locais);1449 Kokonor (tibetanos e mongóis locais)
Lefkada 20.7 38.75|1425 Condado Palatino de Cefalônia e Zacinto ;1437 Condado Palatino de Cefalônia e Zacinto ;1449 Condado Palatino de Cefalônia e Zacinto 
Urga 106.9 47.92|1425 Yuan do Norte (mongóis do norte);1437 Yuan do Norte (mongóis do norte);1449 Yuan do Norte (mongóis do norte)
Madri -3.7 40.42|1425 Coroa de Castela;1437 Coroa de Castela;1449 Coroa de Castela
Lêucade 20.7 38.83|1425 Condado Palatino de Cefalônia e Zacinto ;1437 Condado Palatino de Cefalônia e Zacinto ;1449 Condado Palatino de Cefalônia e Zacinto 
Cagliari 9.11 39.22|1425 Coroa de Aragão;1437 Coroa de Aragão;1449 Coroa de Aragão
Mahón 4.26 39.88|1425 Coroa de Aragão;1437 Coroa de Aragão;1449 Coroa de Aragão
Sassari 8.56 40.73|1425 Coroa de Aragão;1437 Coroa de Aragão;1449 Coroa de Aragão
Orbetello 11.21 42.46|1425 Coroa de Aragão;1437 Coroa de Aragão;1449 Coroa de Aragão
Imotski 17.21 43.45|1425 Reino da Hungria;1437 Reino da Hungria;1449 Reino da Hungria
San_Sebastián -1.98 43.32|1425 Coroa de Castela;1437 Coroa de Castela;1449 Coroa de Castela
Sambalpur 83.97 21.47|1425 Reino de Patna (chauhans);1437 Reino de Patna (chauhans);1449 Reino de Patna (chauhans)
Balangir 83.49 20.72|1425 Reino de Patna (chauhans);1437 Reino de Patna (chauhans);1449 Reino de Patna (chauhans)
Nsawam -0.35 5.81|1425 Acãs de Akwamu (chefias);1437 Acãs de Akwamu (chefias);1449 Acãs de Akwamu (chefias)
Nagpur 79.09 21.15|1425 Chefias gonds de Deogarh;1437 Chefias gonds de Deogarh;1449 Chefias gonds de Deogarh
Katmandu 85.32 27.71|1425 Reino Malla (Yaksha Malla);1437 Reino Malla (Yaksha Malla);1449 Reino Malla (Yaksha Malla)
Kherson 32.61 46.64|1425 Campos Selvagens (estepe);1437 Campos Selvagens (estepe);1449 Campos Selvagens (estepe)
Santo_Domingo -69.9 18.48|1425 Hispaniola (cacicados taínos);1437 Hispaniola (cacicados taínos);1449 Hispaniola (cacicados taínos)
Varsóvia 21.01 52.23|1425 Ducado da Mas;1437 Ducado da Mas;1449 Ducado da Mas
Durazzo 19.46 41.33|1425 República de Ven;1437 República de Ven;1449 República de Ven
Parma 10.33 44.8|1425 Ducado de Milão;1437 Ducado de Milão;1449 Ducado de Milão
Pádua 11.88 45.41|1425 República de Ven;1437 República de Ven;1449 República de Ven
Faenza 11.88 44.29|1425 Faenza;1437 Faenza;1449 Faenza
Bolonha 11.34 44.49|1425 Bolonha;1437 Bolonha;1449 Bolonha
Módena 10.93 44.65|1425 Ducado de;1437 Ducado de;1449 Ducado de
Pamplona -1.64 42.81|1425 Reino de Nav;1437 Reino de Nav;1449 Reino de Nav
Tournai 3.39 50.61|1425 Reino da França;1437 Reino da França;1449 Reino da França
Groninga 6.57 53.22|1425 Groninga e;1437 Groninga e;1449 Groninga e
Utrecht 5.12 52.09|1425 Principado-Bispado de Utr;1437 Principado-Bispado de Utr;1449 Principado-Bispado de Utr
Basileia 7.59 47.55|1425 Cidade Livre;1437 Cidade Livre;1449 Cidade Livre
Lugano 8.95 46.01|1425 Ducado de Milão;1437 Ducado de Milão;1449 Ducado de Milão
Landshut 12.15 48.54|1425 Ducado da Baviera-Lan;1437 Ducado da Baviera-Lan;1449 Ducado da Baviera-Lan
Munique 11.58 48.14|1425 Ducado da Baviera-Mun;1437 Ducado da Baviera-Mun;1449 Ducado da Baviera-Mun
Kufstein 12.17 47.58|1425 Ducado da Baviera-Lan;1437 Ducado da Baviera-Lan;1449 Ducado da Baviera-Lan
Cleves 6.14 51.79|1425 Ducado de Cle;1437 Ducado de Cle;1449 Ducado de Cle
Düsseldorf 6.78 51.23|1425 Ducados de Jülich e;1437 Ducados de Jülich e;1449 Ducados de Jülich e
Marrakech -7.99 31.63|1425 Emirado de Mar;1437 Emirado de Mar;1449 Emirado de Mar
Orã -0.64 35.7|1425 Reino Zia;1437 Reino Zia;1449 Reino Zia
Bugia 5.07 36.75|1425 Reino Haf;1437 Reino Haf;1449 Reino Haf
Argel 3.02 36.72|1425 Argel (Tha;1437 Argel (Tha;1449 Argel (Tha
Tlemcen -1.31 34.88|1425 Reino Zia;1437 Reino Zia;1449 Reino Zia
Constantina 6.61 36.36|1425 Reino Haf;1437 Reino Haf;1449 Reino Haf
Túnis 10.1 36.78|1425 Reino Haf;1437 Reino Haf;1449 Reino Haf
Meca 39.83 21.42|1425 Xerifado de Meca (vas;1437 Xerifado de Meca (vas;1449 Xerifado de Meca (vas
Maraş 36.93 37.58|1425 Beilhique de Dul;1437 Beilhique de Dul;1449 Beilhique de Dul
Adana 35.32 37.0|1425 Beilhique de Ram;1437 Beilhique de Ram;1449 Beilhique de Ram
Diyarbakır 40.24 37.91|1425 Confederação Aq;1437 Confederação Aq;1449 Confederação Aq
Sari 53.06 36.57|1425 Principados do Cás;1437 Principados do Cás;1449 Principados do Cás
Turfan 89.18 42.95|1425 Mogulistão;1437 Mogulistão;1449 Mogulistão
Astracã 48.03 46.35|1425 Grande Horda;1437 Grande Horda;1449 Grande Horda
Gwalior 78.18 26.22|1425 Reino de Gwa;1437 Reino de Gwa;1449 Reino de Gwa
Chanderi 78.14 24.71|1425 Sultanato de Mal;1437 Sultanato de Mal;1449 Sultanato de Mal
Mandu 75.4 22.36|1425 Sultanato de Mal;1437 Sultanato de Mal;1449 Sultanato de Mal
Thatta 67.92 24.75|1425 Sind (dinastia Sam;1437 Sind (dinastia Sam;1449 Sind (dinastia Sam
Golconda 78.4 17.38|1425 Sultanato Bah;1437 Sultanato Bah;1449 Sultanato Bah
Sadiya 95.67 27.83|1425 Reino Chu;1437 Reino Chu;1449 Reino Chu
Kalutara 79.96 6.58|1425 Reino de Kotte;1437 Reino de Kotte;1449 Reino de Kotte
Ratnapura 80.4 6.68|1425 Reino de Kotte;1437 Reino de Kotte;1449 Reino de Kotte
Toungoo 96.43 18.94|1425 Reino de Ava;1437 Reino de Ava;1449 Reino de Ava
Pegu 96.48 17.34|1425 Reino de Han;1437 Reino de Han;1449 Reino de Han
Malaca 102.25 2.2|1425 Sultanato de Mal;1437 Sultanato de Mal;1449 Sultanato de Mal
Johor Bahru 103.74 1.5|1425 Sultanato de Mal;1437 Sultanato de Mal;1449 Sultanato de Mal
Pasai 97.15 5.1|1425 Reinos do nor;1437 Reinos do nor;1449 Reinos do nor
Muscat 58.55 23.55|1425 Reino de Orm;1437 Reino de Orm;1449 Reino de Orm
Manama 50.55 26.15|1425 Bahrein (Sul;1437 Bahrein (Sul;1449 Bahrein (Sul
Saná 44.2 15.35|1425 Imamato;1437 Imamato;1449 Imamato
Soba 32.68 15.52|1425 Reino de Aló;1437 Reino de Aló;1449 Reino de Aló
Tenochtitlan -99.13 19.43|1425 Império Ast;1437 Império Ast;1449 Império Ast
Tzintzuntzan -101.58 19.63|1425 Reino Pur;1437 Reino Pur;1449 Reino Pur
Mérida (T'hó) -89.62 20.97|1425 Chakán;1437 Chakán;1449 Chakán
Chichén -88.57 20.68|1425 Cupul;1437 Cupul;1449 Cupul
Chetumal -88.3 18.5|1425 Chetumal;1437 Chetumal;1449 Chetumal
Quito -78.51 -0.22|1425 Império Inca;1437 Império Inca;1449 Império Inca
Lima -77.03 -12.05|1425 Império Inca;1437 Império Inca;1449 Império Inca
Camerino 13.07 43.14|1425 Senhorio de Camerino;1437 Senhorio de Camerino;1449 Senhorio de Camerino
Raigama 80.1 6.7|1425 Reino de Kotte;1437 Reino de Kotte;1449 Reino de Kotte
Marraquexe -7.99 31.63|1425 Emirado de Marraquexe (Hintata);1437 Emirado de Marraquexe (Hintata);1449 Emirado de Marraquexe (Hintata)
Cidade_do_México -99.13 19.43|1425 Império Asteca;1437 Império Asteca;1449 Império Asteca
Guatemala -90.73 14.56|1425 América Central (estados maias e outros ;1437 América Central (estados maias e outros ;1449 América Central (estados maias e outros 
Santa_Marta -74.2 11.23|1425 Kogui/Kaggabba;1437 Kogui/Kaggabba;1449 Kogui/Kaggabba
Panamá -79.52 8.98|1425 Povos indígenas;1437 Povos indígenas;1449 Povos indígenas
Taungu 96.43 18.94|1425 Reino de Ava;1437 Reino de Ava;1449 Reino de Ava
Agadir -9.55 30.42|1425 Chefias do Sus;1437 Chefias do Sus;1449 Chefias do Sus
Sana 44.21 15.35|1425 Imamato zaidita do Iêmen;1437 Imamato zaidita do Iêmen;1449 Imamato zaidita do Iêmen
Providência -81.37 13.35|1425 Muíscas e outros povos indígenas;1437 Muíscas e outros povos indígenas;1449 Muíscas e outros povos indígenas
Siak 102.05 0.8|1425 Sultanato de Malaca;1437 Sultanato de Malaca;1449 Sultanato de Malaca
Orenburg 55.1 51.77|1425 Grande Horda Nogai;1437 Grande Horda Nogai;1449 Grande Horda Nogai
Kuala_Selangor 101.28 3.33|1425 Sultanato de Malaca;1437 Sultanato de Malaca;1449 Sultanato de Malaca
Roatán -86.53 16.33|1425 América Central (estados maias e outros ;1437 América Central (estados maias e outros ;1449 América Central (estados maias e outros 
Bejaia 5.07 36.75|1425 Reino Haféssida de Túnis;1437 Reino Haféssida de Túnis;1449 Reino Haféssida de Túnis
Galle 80.22 6.06|1425 Reino de Kotte;1437 Reino de Kotte;1449 Reino de Kotte
Hyderabad-Sind 68.37 25.39|1425 Sind (dinastia Samma);1437 Sind (dinastia Samma);1449 Sind (dinastia Samma)
Ormuz 56.46 27.09|1425 Reino de Ormuz;1437 Reino de Ormuz;1449 Reino de Ormuz
Mossuril 40.6 -14.95|1425 Povos bantos;1437 Povos bantos;1449 Povos bantos
Marraquexe_45 -7.99 31.63|1425 Emirado de Marraquexe (Hintata);1437 Emirado de Marraquexe (Hintata);1449 Emirado de Marraquexe (Hintata)
Sulzbach 11.75 49.5|1425 Ducado da Baviera-Landshut;1437 Ducado da Baviera-Landshut;1449 Ducado da Baviera-Landshut
Elista 44.27 46.31|1425 Grande Horda;1437 Grande Horda;1449 Grande Horda
Mascate 58.55 23.6|1425 Reino de Ormuz;1437 Reino de Ormuz;1449 Reino de Ormuz
Kingston_Jamaica -76.8 18.02|1425 Jamaica (taínos);1437 Jamaica (taínos);1449 Jamaica (taínos)
Skradin 15.93 43.82|1425 Reino da Hungria;1437 Reino da Hungria;1449 Reino da Hungria
Neuburg 11.18 48.73|1425 Ducado da Baviera-Landshut;1437 Ducado da Baviera-Landshut;1449 Ducado da Baviera-Landshut
Cochim 76.26 9.95|1425 Reino de Cochim;1437 Reino de Cochim;1449 Reino de Cochim
Quilon 76.6 8.9|1425 Principados do centro do Kerala (Kayamku;1437 Principados do centro do Kerala (Kayamku;1449 Principados do centro do Kerala (Kayamku
Pungo_Andongo 15.58 -9.67|1425 Povos bantos;1437 Povos bantos;1449 Povos bantos
São_Tomé_de_Meliapor 80.25 13.02|1425 Império de Vijayanagara;1437 Império de Vijayanagara;1449 Império de Vijayanagara
Nojpetén -89.89 16.93|1425 América Central (estados maias e outros ;1437 América Central (estados maias e outros ;1449 América Central (estados maias e outros 
Machilipatnam 81.14 16.19|1425 Reino de Orissa (Gajapati);1437 Reino de Orissa (Gajapati);1449 Reino de Orissa (Gajapati)
Rasht 49.58 37.28|1425 Principados do Cáspio (Gilan e Mazandara;1437 Principados do Cáspio (Gilan e Mazandara;1449 Principados do Cáspio (Gilan e Mazandara
Ouidah 2.09 6.4|1425 Chefias huedás (Savi);1437 Chefias huedás (Savi);1449 Chefias huedás (Savi)
Tiberíades 35.53 32.79|1425 Sultanato Mameluco;1437 Sultanato Mameluco;1449 Sultanato Mameluco
Acre 35.08 32.93|1425 Sultanato Mameluco;1437 Sultanato Mameluco;1449 Sultanato Mameluco
Haifa 34.99 32.82|1425 Sultanato Mameluco;1437 Sultanato Mameluco;1449 Sultanato Mameluco
Girga 31.89 26.34|1425 Sultanato Mameluco;1437 Sultanato Mameluco;1449 Sultanato Mameluco
Mulhouse 7.34 47.75|1425 Cidade Livre Imperial de Mulhouse;1437 Cidade Livre Imperial de Mulhouse;1449 Cidade Livre Imperial de Mulhouse
El_Jadida -8.5 33.25|1425 Emirado de Marraquexe (Hintata);1437 Emirado de Marraquexe (Hintata);1449 Emirado de Marraquexe (Hintata)
Sennar 33.57 13.55|1425 Reino de Alódia (Soba);1437 Reino de Alódia (Soba);1449 Reino de Alódia (Soba)
El_Obeid 30.22 13.18|1425 Reino de Alódia (Soba);1437 Reino de Alódia (Soba);1449 Reino de Alódia (Soba)
Bratislava 17.11 48.15|1425 Reino da Hun;1437 Reino da Hun;1449 Reino da Hun
Cluj 23.6 46.77|1425 Reino da Hun;1437 Reino da Hun;1449 Reino da Hun
Zagreb 15.98 45.81|1425 Reino da Hun;1437 Reino da Hun;1449 Reino da Hun
Bender 29.48 46.83|1425 Principado da Mol;1437 Principado da Mol;1449 Principado da Mol
Náuplia 22.8 37.57|1425 República de Ven;1437 República de Ven;1449 República de Ven
Naxos 25.45 37.07|1425 Ducado de Naxos;1437 Ducado de Naxos;1449 Ducado de Naxos
Florença 11.26 43.77|1425 República de Flo;1437 República de Flo;1449 República de Flo
Casale 8.45 45.13|1425 Marquesado de Mon;1437 Marquesado de Mon;1449 Marquesado de Mon
Mântua 10.79 45.16|1425 Marquesado de Mân;1437 Marquesado de Mân;1449 Marquesado de Mân
Chambéry 5.92 45.57|1425 Ducado de Sab;1437 Ducado de Sab;1449 Ducado de Sab
Lausanne 6.63 46.52|1425 Principado-Bispado de Lau;1437 Principado-Bispado de Lau;1449 Principado-Bispado de Lau
Genebra 6.14 46.2|1425 Principado-Bispado de Gen;1437 Principado-Bispado de Gen;1449 Principado-Bispado de Gen
Nantes -1.55 47.22|1425 Ducado da Bre;1437 Ducado da Bre;1449 Ducado da Bre
Constança 9.18 47.685|1425 Cidade Livre Imperial de Con;1437 Cidade Livre Imperial de Con;1449 Cidade Livre Imperial de Con
Dublin -6.26 53.35|1425 Senhorio da Irl;1437 Senhorio da Irl;1449 Senhorio da Irl
Shamakhi 48.64 40.63|1425 Xirvan;1437 Xirvan;1449 Xirvan
Gaur 88.13 24.87|1425 Sultanato de Bengala;1437 Sultanato de Bengala;1449 Sultanato de Bengala
Hampi 76.46 15.34|1425 Império de Vij;1437 Império de Vij;1449 Império de Vij
Ava 95.98 21.86|1425 Reino de Ava;1437 Reino de Ava;1449 Reino de Ava
Montevidéu -56.1 -34.7|1425 Charruas;1437 Charruas;1449 Charruas
Corrientes -58.7 -27.6|1425 Charruas;1437 Charruas;1449 Charruas
Salto -57.5 -31.4|1425 Charruas;1437 Charruas;1449 Charruas
Pinerolo 7.33 44.88|1425 Ducado de Saboia;1437 Ducado de Saboia;1449 Ducado de Saboia
Gex 6.06 46.33|1425 Ducado de Saboia;1437 Ducado de Saboia;1449 Ducado de Saboia
Thonon 6.48 46.37|1425 Ducado de Saboia;1437 Ducado de Saboia;1449 Ducado de Saboia
Szigetvár 17.8 46.05|1425 Reino da Hungria;1437 Reino da Hungria;1449 Reino da Hungria
Bago 96.48 17.34|1425 Reino de Hanthawaddy (Pegu);1437 Reino de Hanthawaddy (Pegu);1449 Reino de Hanthawaddy (Pegu)
La_Goleta 10.305 36.818|1425 Reino Haféssida de Túnis;1437 Reino Haféssida de Túnis;1449 Reino Haféssida de Túnis
Vilcabamba -73.2 -12.9|1425 Império Inca;1437 Império Inca;1449 Império Inca
Salvador -38.5 -12.97|1425 Povos indígenas;1437 Povos indígenas;1449 Povos indígenas
Bourg 5.23 46.2|1425 Ducado de Saboia;1437 Ducado de Saboia;1449 Ducado de Saboia
Fiľakovo 19.82 48.27|1425 Reino da Hungria;1437 Reino da Hungria;1449 Reino da Hungria
Bourg-en-Bresse 5.23 46.2|1425 Ducado de Saboia;1437 Ducado de Saboia;1449 Ducado de Saboia
Brașov 25.6 45.65|1425 Reino da Hungria;1437 Reino da Hungria;1449 Reino da Hungria
Yangon 96.15 16.8|1425 Reino de Hanthawaddy (Pegu);1437 Reino de Hanthawaddy (Pegu);1449 Reino de Hanthawaddy (Pegu)
Lučenec_Sul 19.66 48.2|1425 Reino da Hungria;1437 Reino da Hungria;1449 Reino da Hungria
Košice 21.26 48.72|1425 Reino da Hungria;1437 Reino da Hungria;1449 Reino da Hungria
Palmares -36.05 -9.17|1425 Povos indígenas;1437 Povos indígenas;1449 Povos indígenas
Jacarta 106.83 -6.18|1425 Reino da Sunda (Pajajaran);1437 Reino da Sunda (Pajajaran);1449 Reino da Sunda (Pajajaran)
Karlsruhe 8.4 49.01|1425 Margraviato de Baden;1437 Margraviato de Baden;1449 Margraviato de Baden
Kassa_Košice 21.26 48.72|1425 Reino da Hungria;1437 Reino da Hungria;1449 Reino da Hungria
Satu_Mare 22.88 47.79|1425 Reino da Hungria;1437 Reino da Hungria;1449 Reino da Hungria
Fenestrelle 7.05 45.04|1425 Ducado de Saboia;1437 Ducado de Saboia;1449 Ducado de Saboia
Lugoj 21.9 45.69|1425 Reino da Hungria;1437 Reino da Hungria;1449 Reino da Hungria
Debrecen 21.63 47.53|1425 Reino da Hungria;1437 Reino da Hungria;1449 Reino da Hungria
Bahawalpur 71.68 29.4|1425 Sultanato de Multan (Langah);1437 Sultanato de Multan (Langah);1449 Sultanato de Multan (Langah)
Ujjain 75.77 23.18|1425 Sultanato de Malwa;1437 Sultanato de Malwa;1449 Sultanato de Malwa
Serang 106.15 -6.15|1425 Reino da Sunda (Pajajaran);1437 Reino da Sunda (Pajajaran);1449 Reino da Sunda (Pajajaran)
Nagykanizsa 16.99 46.45|1425 Reino da Hungria;1437 Reino da Hungria;1449 Reino da Hungria
Vác 19.13 47.78|1425 Reino da Hungria;1437 Reino da Hungria;1449 Reino da Hungria
Şamaxı 48.64 40.63|1425 Xirvan (xirvanxás);1437 Xirvan (xirvanxás);1449 Xirvan (xirvanxás)
Rastatt 8.2 48.86|1425 Margraviato de Baden;1437 Margraviato de Baden;1449 Margraviato de Baden
Cao_Bằng 106.26 22.67|1425 Đại Việt (dinastia Lê);1437 Đại Việt (dinastia Lê);1449 Đại Việt (dinastia Lê)
Hue 107.59 16.46|1425 Đại Việt (dinastia Lê);1437 Đại Việt (dinastia Lê);1449 Đại Việt (dinastia Lê)
Kinsale -8.52 51.71|1425 Senhorio da Irlanda (Inglaterra);1437 Senhorio da Irlanda (Inglaterra);1449 Senhorio da Irlanda (Inglaterra)
Nijni_Novgorod 44.0 56.33|1425 Grão-Principado de Moscou;1437 Grão-Principado de Moscou;1449 Grão-Principado de Moscou
Budapeste_46 19.04 47.5|1425 Reino da Hungria;1437 Reino da Hungria;1449 Reino da Hungria
Székesfehérvár 18.41 47.19|1425 Reino da Hungria;1437 Reino da Hungria;1449 Reino da Hungria
Recife -34.93 -8.06|1425 Povos indígenas;1437 Povos indígenas;1449 Povos indígenas
Stralsund 13.08 54.31|1425 Ducado da Pomerânia;1437 Ducado da Pomerânia;1449 Ducado da Pomerânia
Szczecin 14.55 53.43|1425 Ducado da Pomerânia;1437 Ducado da Pomerânia;1449 Ducado da Pomerânia
Kołobrzeg 15.6 54.15|1425 Ducado da Pomerânia;1437 Ducado da Pomerânia;1449 Ducado da Pomerânia
Lębork 17.75 54.54|1425 Ducado da Pomerânia;1437 Ducado da Pomerânia;1449 Ducado da Pomerânia
Gryfino_leste 14.6 53.25|1425 Ducado da Pomerânia;1437 Ducado da Pomerânia;1449 Ducado da Pomerânia
Sedan 4.94 49.7|1425 Senhorio de Sedan;1437 Senhorio de Sedan;1449 Senhorio de Sedan
Limerick -8.6 52.65|1425 Senhorio da Irlanda (Inglaterra);1437 Senhorio da Irlanda (Inglaterra);1449 Senhorio da Irlanda (Inglaterra)
Galway -8.95 53.3|1425 Senhorio da Irlanda (Inglaterra);1437 Senhorio da Irlanda (Inglaterra);1449 Senhorio da Irlanda (Inglaterra)
Belize -88.2 17.5|1425 Dzuluinicob (província maia);1437 Dzuluinicob (província maia);1449 Dzuluinicob (província maia)
Budapeste_45 19.04 47.5|1425 Reino da Hungria;1437 Reino da Hungria;1449 Reino da Hungria
Bratislava_45 17.11 48.17|1425 Reino da Hungria;1437 Reino da Hungria;1449 Reino da Hungria
Nagapattinam 79.83 10.77|1425 Império de Vijayanagara;1437 Império de Vijayanagara;1449 Império de Vijayanagara
Philippeville 4.54 50.2|1425 Principado-Bispado de Liège;1437 Principado-Bispado de Liège;1449 Principado-Bispado de Liège
Mariembourg 4.52 50.1|1425 Principado-Bispado de Liège;1437 Principado-Bispado de Liège;1449 Principado-Bispado de Liège
Budapeste 19.04 47.5|1425 Reino da Hungria;1437 Reino da Hungria;1449 Reino da Hungria
Komárno 18.13 47.76|1425 Reino da Hungria;1437 Reino da Hungria;1449 Reino da Hungria
Mumbai 72.88 19.07|1425 Sultanato de Guzerate;1437 Sultanato de Guzerate;1449 Sultanato de Guzerate
Padang 100.4 -0.93|1425 Reino de Pagaruyung (Minangkabau);1437 Reino de Pagaruyung (Minangkabau);1449 Reino de Pagaruyung (Minangkabau)
Colônia_do_Sacramento -57.75 -34.42|1425 Charruas, chanás e guaranis;1437 Charruas, chanás e guaranis;1449 Charruas, chanás e guaranis
Bratislava_44 17.11 48.15|1425 Reino da Hungria;1437 Reino da Hungria;1449 Reino da Hungria
Neuchâtel 6.93 47.0|1425 Condado de Neuchâtel;1437 Condado de Neuchâtel;1449 Condado de Neuchâtel
Caracas -66.9 10.48|1425 Povos indígenas;1437 Povos indígenas;1449 Povos indígenas
Rosário -60.65 -32.95|1425 Puelmapu (mapuches, ranqueles e tehuelch;1437 Puelmapu (mapuches, ranqueles e tehuelch;1449 Puelmapu (mapuches, ranqueles e tehuelch
Brod 18.0 45.1|1425 Reino da Hungria;1437 Reino da Hungria;1449 Reino da Hungria
Thane 72.97 19.2|1425 Sultanato de Guzerate;1437 Sultanato de Guzerate;1449 Sultanato de Guzerate
Bassein 72.83 19.37|1425 Sultanato de Guzerate;1437 Sultanato de Guzerate;1449 Sultanato de Guzerate
Santo_Ângelo -54.26 -28.3|1425 Charruas, chanás e guaranis;1437 Charruas, chanás e guaranis;1449 Charruas, chanás e guaranis
Rivera -55.55 -30.9|1425 Charruas, chanás e guaranis;1437 Charruas, chanás e guaranis;1449 Charruas, chanás e guaranis
Masoller -55.19 -31.16|1425 Charruas, chanás e guaranis;1437 Charruas, chanás e guaranis;1449 Charruas, chanás e guaranis
Encarnação -55.87 -27.3|1425 Mbya;1437 Mbya;1449 Mbya
Gondar 37.46 12.6|1425 Abissínia;1437 Abissínia;1449 Abissínia
Quelimane 36.89 -17.88|1425 Povos bantos;1437 Povos bantos;1449 Povos bantos
Antananarivo 47.52 -18.91|1425 Chefias merinas;1437 Chefias merinas;1449 Chefias merinas
La_Paz -68.15 -16.5|1425 Império Inca;1437 Império Inca;1449 Império Inca
Tartu 26.72 58.38|1425 Bispado de Dor;1437 Bispado de Dor;1449 Bispado de Dor
Cēsis 25.27 57.31|1425 Livônia (Ordem;1437 Livônia (Ordem;1449 Livônia (Ordem
Riga 24.11 56.95|1425 Livônia (Ordem/Arcebispado de Riga;1437 Livônia (Ordem/Arcebispado de Riga;1449 Livônia (Ordem/Arcebispado de Riga
Tallinn 24.75 59.44|1425 Livônia (Ordem;1437 Livônia (Ordem;1449 Livônia (Ordem
Kuressaare 22.49 58.25|1425 Bispado de Ösel;1437 Bispado de Ösel;1449 Bispado de Ösel
Jelgava 23.72 56.65|1425 Livônia (Ordem;1437 Livônia (Ordem;1449 Livônia (Ordem
Vilnius 25.28 54.69|1425 Grão-Ducado da Lit;1437 Grão-Ducado da Lit;1449 Grão-Ducado da Lit
Cracóvia 19.94 50.06|1425 Reino da Pol;1437 Reino da Pol;1449 Reino da Pol
Lviv 24.03 49.84|1425 Reino da Pol;1437 Reino da Pol;1449 Reino da Pol
Kazan 49.12 55.79|1425 Canato de Caz;1437 Canato de Caz;1449 Canato de Caz
Ufa 55.97 54.74|1425 Bashk;1437 Bashk;1449 Bashk
Dithmarschen_Heide 9.1 54.2|1425 República de Dith;1437 República de Dith;1449 República de Dith
Kassel 9.48 51.31|1425 Landgraviato de Hesse;1437 Landgraviato de Hesse;1449 Landgraviato de Hesse
Jever 7.9 53.57|1425 Senhorio de Jever;1437 Senhorio de Jever;1449 Senhorio de Jever
Schwerin 11.41 53.63|1425 Ducado de Mecklemburgo;1437 Ducado de Mecklemburgo;1449 Ducado de Mecklemburgo
Metz 6.18 49.12|1425 Bispados de Metz;1437 Bispados de Metz;1449 Bispados de Metz
Calais 1.86 50.95|1425 Pale de Cal;1437 Pale de Cal;1449 Pale de Cal
Siena 11.33 43.32|1425 República de Siena;1437 República de Siena;1449 República de Siena
Montalcino 11.49 43.06|1425 República de Siena;1437 República de Siena;1449 República de Siena
Quios 26.1 38.37|1425 Quios;1437 Quios;1449 Quios
Ulcinj 19.21 41.93|1425 República de Ven;1437 República de Ven;1449 República de Ven
Lisboa -9.14 38.71|1425 Reino de Portugal;1437 Reino de Portugal;1449 Reino de Portugal
Ahmedabad 72.58 23.02|1425 Sultanato de Guz;1437 Sultanato de Guz;1449 Sultanato de Guz
Madurai 78.12 9.93|1425 Império de Vij;1437 Império de Vij;1449 Império de Vij
Colombo 79.86 6.93|1425 Reino de Kotte/Ceilão;1437 Reino de Kotte/Ceilão;1449 Reino de Kotte/Ceilão
Kotte 79.9 6.89|1425 Reino de Kotte;1437 Reino de Kotte;1449 Reino de Kotte
Mrauk-U 93.19 20.59|1425 Reino de Mrauk;1437 Reino de Mrauk;1449 Reino de Mrauk
Chiang_Mai 98.98 18.79|1425 Reino de Lan Na;1437 Reino de Lan Na;1449 Reino de Lan Na
Ayutthaya 100.57 14.35|1425 Reino de Ayutthaya (Sião);1437 Reino de Ayutthaya (Sião);1449 Reino de Ayutthaya (Sião)
Vientiane 102.6 17.97|1425 Reino de Lan Xang;1437 Reino de Lan Xang;1449 Reino de Lan Xang
Mombaça 39.60 -3.95|1425 Sultanato de Mom;1437 Sultanato de Mom;1449 Sultanato de Mom
Harar 42.12 9.31|1425 Sultanato de Adal;1437 Sultanato de Adal;1449 Sultanato de Adal
Gao -0.04 16.27|1425 Império Songai;1437 Império Songai;1449 Império Songai
Temuco -72.6 -38.74|1425 Wallmapu;1437 Wallmapu;1449 Wallmapu
Ehrenbreitstein 7.615 50.365|1425 Eleitorado de Tré;1437 Eleitorado de Tré;1449 Eleitorado de Tré
Reval 24.75 59.44|1425 Livônia (Ordem Teutônica);1437 Livônia (Ordem Teutônica);1449 Livônia (Ordem Teutônica)
Põltsamaa 25.97 58.65|1425 Livônia (Ordem Teutônica);1437 Livônia (Ordem Teutônica);1449 Livônia (Ordem Teutônica)
Udaipur 73.71 24.58|1425 Reinos rajputes (Mewar, Marwar, Amber e ;1437 Reinos rajputes (Mewar, Marwar, Amber e ;1449 Reinos rajputes (Mewar, Marwar, Amber e 
Angol -72.7 -37.8|1425 Wallmapu (mapuches independentes);1437 Wallmapu (mapuches independentes);1449 Wallmapu (mapuches independentes)
Viljandi 25.6 58.36|1425 Livônia (Ordem Teutônica);1437 Livônia (Ordem Teutônica);1449 Livônia (Ordem Teutônica)
Pärnu 24.5 58.39|1425 Bispado de Ösel-Wiek;1437 Bispado de Ösel-Wiek;1449 Bispado de Ösel-Wiek
Amboina 128.18 -3.7|1425 Molucas (Ternate, Tidore e outros);1437 Molucas (Ternate, Tidore e outros);1449 Molucas (Ternate, Tidore e outros)
Mergui 98.6 12.44|1425 Reino de Ayutthaya (Sião);1437 Reino de Ayutthaya (Sião);1449 Reino de Ayutthaya (Sião)
Osorno -73.14 -40.57|1425 Wallmapu (mapuches independentes);1437 Wallmapu (mapuches independentes);1449 Wallmapu (mapuches independentes)
Mirandola 11.07 44.89|1425 Condado de Mirandola;1437 Condado de Mirandola;1449 Condado de Mirandola
Savanur 75.33 14.97|1425 Império de Vijayanagara;1437 Império de Vijayanagara;1449 Império de Vijayanagara
Lassa 91.1 29.65|1425 Tibete (Rinpungpa);1437 Tibete (Rinpungpa);1449 Tibete (Rinpungpa)
Gingee 79.42 12.25|1425 Império de Vijayanagara;1437 Império de Vijayanagara;1449 Império de Vijayanagara
Vellore 79.13 12.92|1425 Império de Vijayanagara;1437 Império de Vijayanagara;1449 Império de Vijayanagara
Lhasa 91.1 29.65|1425 Tibete (Rinpungpa);1437 Tibete (Rinpungpa);1449 Tibete (Rinpungpa)
Vinnytsia 28.47 49.23|1425 Grão-Ducado da Lituânia;1437 Grão-Ducado da Lituânia;1449 Grão-Ducado da Lituânia
Kolar 78.13 13.14|1425 Império de Vijayanagara;1437 Império de Vijayanagara;1449 Império de Vijayanagara
Pereiaslav 31.45 50.07|1425 Grão-Ducado da Lituânia;1437 Grão-Ducado da Lituânia;1449 Grão-Ducado da Lituânia
Chyhyryn 32.66 49.08|1425 Grão-Ducado da Lituânia;1437 Grão-Ducado da Lituânia;1449 Grão-Ducado da Lituânia
Bratslav 28.94 48.82|1425 Grão-Ducado da Lituânia;1437 Grão-Ducado da Lituânia;1449 Grão-Ducado da Lituânia
Bila_Tserkva 30.11 49.8|1425 Grão-Ducado da Lituânia;1437 Grão-Ducado da Lituânia;1449 Grão-Ducado da Lituânia
Kyiv 30.52 50.45|1425 Grão-Ducado da Lituânia;1437 Grão-Ducado da Lituânia;1449 Grão-Ducado da Lituânia
Poltava 34.55 49.59|1425 Grão-Ducado da Lituânia;1437 Grão-Ducado da Lituânia;1449 Grão-Ducado da Lituânia
Madras 80.27 13.08|1425 Império de Vijayanagara;1437 Império de Vijayanagara;1449 Império de Vijayanagara
Gurramkonda 78.58 13.78|1425 Império de Vijayanagara;1437 Império de Vijayanagara;1449 Império de Vijayanagara
Kadapa 78.82 14.47|1425 Império de Vijayanagara;1437 Império de Vijayanagara;1449 Império de Vijayanagara
Arcot 79.33 12.9|1425 Império de Vijayanagara;1437 Império de Vijayanagara;1449 Império de Vijayanagara
Mangalore 74.86 12.88|1425 Império de Vijayanagara;1437 Império de Vijayanagara;1449 Império de Vijayanagara
Minsk 27.57 53.9|1425 Grão-Ducado da Lituânia;1437 Grão-Ducado da Lituânia;1449 Grão-Ducado da Lituânia
Thanjavur 79.13 10.79|1425 Império de Vijayanagara;1437 Império de Vijayanagara;1449 Império de Vijayanagara
Hofuf 49.58 25.38|1425 Tribos árabes;1437 Tribos árabes;1449 Tribos árabes
Ramanathapuram 78.83 9.37|1425 Império de Vijayanagara;1437 Império de Vijayanagara;1449 Império de Vijayanagara
Nikopol 34.4 47.57|1425 Campos Selvagens (estepe);1437 Campos Selvagens (estepe);1449 Campos Selvagens (estepe)
Surat 72.83 21.2|1425 Sultanato de Guzerate;1437 Sultanato de Guzerate;1449 Sultanato de Guzerate
Bharuch 72.99 21.7|1425 Sultanato de Guzerate;1437 Sultanato de Guzerate;1449 Sultanato de Guzerate
Savannah -81.09 32.08|1425 Chefias mississipianas (Coosa e outras);1437 Chefias mississipianas (Coosa e outras);1449 Chefias mississipianas (Coosa e outras)
Pensacola -87.2 30.42|1425 None;1437 None;1449 None
Rajpipla 73.5 21.87|1425 Sultanato de Guzerate;1437 Sultanato de Guzerate;1449 Sultanato de Guzerate
Jaipur 75.79 26.91|1425 Reinos rajputes (Mewar, Marwar, Amber e ;1437 Reinos rajputes (Mewar, Marwar, Amber e ;1449 Reinos rajputes (Mewar, Marwar, Amber e 
Tiruchirappalli 78.7 10.8|1425 Império de Vijayanagara;1437 Império de Vijayanagara;1449 Império de Vijayanagara
Karikal 79.83 10.92|1425 Império de Vijayanagara;1437 Império de Vijayanagara;1449 Império de Vijayanagara
Mysore 76.64 12.3|1425 Império de Vijayanagara;1437 Império de Vijayanagara;1449 Império de Vijayanagara
Bednur 75.03 13.82|1425 Império de Vijayanagara;1437 Império de Vijayanagara;1449 Império de Vijayanagara
Gorkha 84.63 28.0|1425 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1437 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1449 Reinos Chaubisi (Lamjung, Tanahun, Palpa
Chitradurga 76.4 14.23|1425 Império de Vijayanagara;1437 Império de Vijayanagara;1449 Império de Vijayanagara
Montgomery -86.3 32.38|1425 Chefias mississipianas (Coosa e outras);1437 Chefias mississipianas (Coosa e outras);1449 Chefias mississipianas (Coosa e outras)
Mendoza -68.84 -32.89|1425 Puelmapu (mapuches, ranqueles e tehuelch;1437 Puelmapu (mapuches, ranqueles e tehuelch;1449 Puelmapu (mapuches, ranqueles e tehuelch
Ferrara 11.62 44.84|1425 Ducado de Ferrara;1437 Ducado de Ferrara;1449 Ducado de Ferrara
Akhaltsikhe 42.98 41.64|1425 Atabegado;1437 Atabegado;1449 Atabegado
Burhanpur 76.23 21.31|1425 Sultanato de Kha;1437 Sultanato de Kha;1449 Sultanato de Kha
Huế 107.59 16.46|1425 Đại Việt (din;1437 Đại Việt (din;1449 Đại Việt (din
Luanda 13.24 -8.84|1425 Reino do Congo;1437 Reino do Congo;1449 Reino do Congo
San_Luis_Potosí -100.98 22.15|1425 Grande Chich;1437 Grande Chich;1449 Grande Chich
Aquisgrano_Rheinberg 6.6 51.55|1425 Eleitorado de Col;1437 Eleitorado de Col;1449 Eleitorado de Col
Göttingen 9.93 51.53|1425 Principado de Cal;1437 Principado de Cal;1449 Principado de Cal
Osterode 10.25 51.73|1425 Principado de Gru;1437 Principado de Gru;1449 Principado de Gru
Rheinberg 6.6 51.55|1425 Eleitorado de Colônia;1437 Eleitorado de Colônia;1449 Eleitorado de Colônia
Hetu_Ala 124.87 41.7|1425 Tribos jurchéns;1437 Tribos jurchéns;1449 Tribos jurchéns
Hanôver 9.73 52.37|1425 Principado de Calenberg-Göttingen;1437 Principado de Calenberg-Göttingen;1449 Principado de Calenberg-Göttingen
Bogor 106.8 -6.6|1425 Reino da Sunda (Pajajaran);1437 Reino da Sunda (Pajajaran);1449 Reino da Sunda (Pajajaran)
Olivença -7.1 38.68|1425 Reino de Portugal;1437 Reino de Portugal;1449 Reino de Portugal
Fort-Dauphin 46.98 -25.0|1425 Povos e chefias de Madagascar;1437 Povos e chefias de Madagascar;1449 Povos e chefias de Madagascar
Santa_Fé -105.94 35.69|1425 Pewa;1437 Pewa;1449 Pewa
Québec -71.21 46.81|1425 Caçadores-coletores da floresta subártic;1437 Caçadores-coletores da floresta subártic;1449 Caçadores-coletores da floresta subártic
Kumasi -1.62 6.69|1425 Estados acãs do interior;1437 Estados acãs do interior;1449 Estados acãs do interior
El_Fasher 25.35 13.63|1425 Reino Tunjur (Darfur);1437 Reino Tunjur (Darfur);1449 Reino Tunjur (Darfur)
Abomei 1.99 7.19|1425 Chefias do planalto de Abomé;1437 Chefias do planalto de Abomé;1449 Chefias do planalto de Abomé
Edimburgo -3.19 55.95|1425 Reino da Esc;1437 Reino da Esc;1449 Reino da Esc
Londres -0.13 51.5|1425 Reino da Ing;1437 Reino da Ing;1449 Reino da Ing
Vercelli 8.42 45.32|1425 Ducado de Sab;1437 Ducado de Sab;1449 Ducado de Sab
Heidelberg 8.69 49.41|1425 Eleitorado do Pal;1437 Eleitorado do Pal;1449 Eleitorado do Pal
Donauwörth 10.78 48.72|1425 Cidade Livre de Don;1437 Cidade Livre de Don;1449 Cidade Livre de Don
Asirgarh 76.29 21.47|1425 Sultanato de Kha;1437 Sultanato de Kha;1449 Sultanato de Kha
Agartala 91.28 23.83|1425 Reino de Trip;1437 Reino de Trip;1449 Reino de Trip
Shigatse 88.88 29.27|1425 Tibete;1437 Tibete;1449 Tibete
Shenyang 123.43 41.8|1425 Dinastia Ming;1437 Dinastia Ming;1449 Dinastia Ming
Tainan 120.2 23.0|1425 Povos indígenas de T/Povos aborígenes;1437 Povos indígenas de T/Povos aborígenes;1449 Povos indígenas de T/Povos aborígenes
Benguela 13.4 -12.58|1425 Povos bantos;1437 Povos bantos;1449 Povos bantos
Arguim -16.45 20.6|1425 Arguim (P;1437 Arguim (P;1449 Arguim (P
Yeniseysk 92.17 58.45|1425 Povos da Sibéria (evenques, iacutos, sam;1437 Povos da Sibéria (evenques, iacutos, sam;1449 Povos da Sibéria (evenques, iacutos, sam
Annapolis_Royal -65.4 44.75|1425 Mi'kma'ki (mi'kmaq);1437 Mi'kma'ki (mi'kmaq);1449 Mi'kma'ki (mi'kmaq)
Port_Royal_Acádia -65.5 44.75|1425 Mi'kma'ki (mi'kmaq);1437 Mi'kma'ki (mi'kmaq);1449 Mi'kma'ki (mi'kmaq)
Port_Royal -65.5 44.75|1425 Mi'kma'ki (mi'kmaq);1437 Mi'kma'ki (mi'kmaq);1449 Mi'kma'ki (mi'kmaq)
Berlim 13.4 52.52|1425 Eleitorado de Brandemburgo;1437 Eleitorado de Brandemburgo;1449 Eleitorado de Brandemburgo
Georgetown -58.16 6.81|1425 Povos indígenas;1437 Povos indígenas;1449 Povos indígenas
Fushun 123.92 41.87|1425 Dinastia Ming;1437 Dinastia Ming;1449 Dinastia Ming
Bone 120.25 -4.54|1425 Reino de Bone;1437 Reino de Bone;1449 Reino de Bone
Frankenthal 8.35 49.53|1425 Eleitorado do Pal;1437 Eleitorado do Pal;1449 Eleitorado do Pal
Amberg 11.86 49.44|1425 Eleitorado do Palatinado;1437 Eleitorado do Palatinado;1449 Eleitorado do Palatinado
Mogúncia 8.27 50.0|1425 Eleitorado de Mog;1437 Eleitorado de Mog;1449 Eleitorado de Mog
Würzburg 9.93 49.79|1425 Principado-Bispado de W;1437 Principado-Bispado de W;1449 Principado-Bispado de W
Magdeburgo 11.63 52.13|1425 Arcebispado de Mag;1437 Arcebispado de Mag;1449 Arcebispado de Mag
Wismar 11.46 53.89|1425 Ducado de Meck;1437 Ducado de Meck;1449 Ducado de Meck
Güstrow 12.18 53.8|1425 Ducado de Meck;1437 Ducado de Meck;1449 Ducado de Meck
Bremervörde 9.14 53.48|1425 Príncipe-Arc;1437 Príncipe-Arc;1449 Príncipe-Arc
Aarhus 10.15 56.16|1425 Dinamarca-N;1437 Dinamarca-N;1449 Dinamarca-N
La_Rochelle -1.15 46.16|1425 Reino da França;1437 Reino da França;1449 Reino da França
Tsaparang 79.67 31.48|1425 Reino de Guge;1437 Reino de Guge;1449 Reino de Guge
Kaiyuan 124.04 42.54|1425 Dinastia Ming;1437 Dinastia Ming;1449 Dinastia Ming
Jinzhou 121.13 41.1|1425 Dinastia Ming;1437 Dinastia Ming;1449 Dinastia Ming
Keelung 121.74 25.13|1425 Povos indígenas de T/Povos aborígenes;1437 Povos indígenas de T/Povos aborígenes;1449 Povos indígenas de T/Povos aborígenes
Ilha_de_Moçambique 40.72 -15.03|1425 *;1437 *;1449 *
Plymouth_MA -70.67 41.96|1425 Povos algonquinos do litoral (powhatans,;1437 Povos algonquinos do litoral (powhatans,;1449 Povos algonquinos do litoral (powhatans,
Boston -71.06 42.36|1425 Povos algonquinos do litoral (powhatans,;1437 Povos algonquinos do litoral (powhatans,;1449 Povos algonquinos do litoral (powhatans,
Nova_Amsterdã -73.98 40.75|1425 Lenapes;1437 Lenapes;1449 Lenapes
Yakutsk 129.73 62.03|1425 Povos da Sibéria (evenques, iacutos, sam;1437 Povos da Sibéria (evenques, iacutos, sam;1449 Povos da Sibéria (evenques, iacutos, sam
Landau 8.12 49.2|1425 Cidade Livre de Land;1437 Cidade Livre de Land;1449 Cidade Livre de Land
Quilengues 14.08 -14.08|1425 Povos bantos;1437 Povos bantos;1449 Povos bantos
Caconda 15.06 -13.74|1425 Povos bantos;1437 Povos bantos;1449 Povos bantos
Colmar 7.36 48.08|1425 Alsácia (bispado de Estrasburgo, Décapol;1437 Alsácia (bispado de Estrasburgo, Décapol;1449 Alsácia (bispado de Estrasburgo, Décapol
Philippsburg 8.45 49.23|1425 Principado-Bispado de Esp;1437 Principado-Bispado de Esp;1449 Principado-Bispado de Esp
Tobago -60.7 11.23|1425 Tobago (caribes);1437 Tobago (caribes);1449 Tobago (caribes)
Erfurt 11.03 50.98|1425 Cidade de E;1437 Cidade de E;1449 Cidade de E
Mannheim 8.47 49.49|1425 Eleitorado do Palatinado;1437 Eleitorado do Palatinado;1449 Eleitorado do Palatinado
Saarbrücken 7.0 49.24|1425 Condados de Nassau;1437 Condados de Nassau;1449 Condados de Nassau
Nova_York -73.95 40.72|1425 Lenapes;1437 Lenapes;1449 Lenapes
Braunau 13.04 48.26|1425 Ducado da Baviera;1437 Ducado da Baviera;1449 Ducado da Baviera
Montreal_ -73.6 45.5|1425 Caçadores-coletores da floresta subártic;1437 Caçadores-coletores da floresta subártic;1449 Caçadores-coletores da floresta subártic
Frankfurt 8.68 50.11|1425 Cidade Livre;1437 Cidade Livre;1449 Cidade Livre
Urumqi 87.6 43.8|1425 Oirates (dörbetes, torgutes, khoshut e z;1437 Oirates (dörbetes, torgutes, khoshut e z;1449 Oirates (dörbetes, torgutes, khoshut e z
Montreal -73.57 45.5|1425 Caçadores-coletores da floresta subártic;1437 Caçadores-coletores da floresta subártic;1449 Caçadores-coletores da floresta subártic
Pointe-à-Pitre -61.53 16.24|1425 Caribes;1437 Caribes;1449 Caribes
Kinmen 118.37 24.45|1425 Dinastia Ming;1437 Dinastia Ming;1449 Dinastia Ming
Hong_Kong 114.15 22.35|1425 Dinastia Ming;1437 Dinastia Ming;1449 Dinastia Ming
Palembang 104.75 -2.98|1425 Reino de Palembang;1437 Reino de Palembang;1449 Reino de Palembang
Guastalla 10.65 44.92|1425 Condado de Gua;1437 Condado de Gua;1449 Condado de Gua
Halberstadt 11.05 51.9|1425 Principado-Bispado de Halb;1437 Principado-Bispado de Halb;1449 Principado-Bispado de Halb
Dege 98.58 31.81|1425 Kham;1437 Kham;1449 Kham
Kunming 102.71 25.05|1425 Dinastia Ming;1437 Dinastia Ming;1449 Dinastia Ming
Guiyang 106.7 26.6|1425 Dinastia Ming;1437 Dinastia Ming;1449 Dinastia Ming
Guilin 110.28 25.28|1425 Dinastia Ming;1437 Dinastia Ming;1449 Dinastia Ming
Zhoushan 122.1 30.05|1425 Dinastia Ming;1437 Dinastia Ming;1449 Dinastia Ming
Xiamen_45 118.1 24.5|1425 Dinastia Ming;1437 Dinastia Ming;1449 Dinastia Ming
Santa_Cruz_45 -64.75 17.73|1425 None;1437 None;1449 None
Xiamen 118.1 24.47|1425 Dinastia Ming;1437 Dinastia Ming;1449 Dinastia Ming
Santa_Cruz -64.75 17.73|1425 None;1437 None;1449 None
Bremen_Stade 9.47 53.6|1425 Príncipe-Arcebispado d;1437 Príncipe-Arcebispado d;1449 Príncipe-Arcebispado d
Nizhnekolymsk 160.9 68.5|1425 Povos da Sibéria (even;1437 Povos da Sibéria (even;1449 Povos da Sibéria (even
Xining 101.77 36.62|1425 Dinastia Ming;1437 Dinastia Ming;1449 Dinastia Ming
Castries -60.99 14.01|1425 Caribes;1437 Caribes;1449 Caribes
Richmond -77.44 37.54|1425 Povos algonquinos do l;1437 Povos algonquinos do l;1449 Povos algonquinos do l
Aberdeen -2.15 57.15|1425 Reino da Esc;1437 Reino da Esc;1449 Reino da Esc
Orange 4.81 44.14|1425 Principado de Or;1437 Principado de Or;1449 Principado de Or
Copenhague_45 12.53 55.67|1425 Dinamarca-N;1437 Dinamarca-N;1449 Dinamarca-N
Malmö 13.05 55.58|1425 Dinamarca-N;1437 Dinamarca-N;1449 Dinamarca-N
Trondheim 10.4 63.4|1425 Dinamarca-N;1437 Dinamarca-N;1449 Dinamarca-N
Chita 113.5 52.05|1425 Transba;1437 Transba;1449 Transba
Ha_Tinh 105.88 18.34|1425 Đại Việt (d;1437 Đại Việt (d;1449 Đại Việt (d
Cidade_do_Cabo 18.45 -33.95|1425 Povos cois;1437 Povos cois;1449 Povos cois
Paramaribo -55.2 5.82|1425 Povos da Gui;1437 Povos da Gui;1449 Povos da Gui
Erie_PA -80.08 42.1|1425 Eries;1437 Eries;1449 Eries
Nerchinsk 116.55 51.98|1425 Transbai;1437 Transbai;1449 Transbai
Caiena -52.33 4.92|1425 Povos da Gui;1437 Povos da Gui;1449 Povos da Gui
Perth -3.43 56.4|1425 Reino da Esc;1437 Reino da Esc;1449 Reino da Esc
Saint-Louis -16.5 16.03|1425 Povos e che;1437 Povos e che;1449 Povos e che
Zadar 15.23 44.12|1425 República de V;1437 República de V;1449 República de V
Heraclião 25.13 35.33|1425 República de V;1437 República de V;1449 República de V
Dinant 4.92 50.255|1425 Principado-Bispado de L;1437 Principado-Bispado de L;1449 Principado-Bispado de L
Estrasburgo 7.75 48.58|1425 Cidade Livre;1437 Cidade Livre;1449 Cidade Livre
Zweibrücken 7.36 49.25|1425 Ducado do Pal;1437 Ducado do Pal;1449 Ducado do Pal
Halle 11.97 51.48|1425 Arcebispado;1437 Arcebispado;1449 Arcebispado
Brunsvique 10.52 52.27|1425 Cidade de B;1437 Cidade de B;1449 Cidade de B
Oldenburg 8.21 53.14|1425 Condado de Old;1437 Condado de Old;1449 Condado de Old
Khotyn 26.49 48.51|1425 Principado da Mol;1437 Principado da Mol;1449 Principado da Mol
Hualien 121.55 23.98|1425 Povos indígenas de T;1437 Povos indígenas de T;1449 Povos indígenas de T
Guam 144.79 13.45|1425 Guam (c;1437 Guam (c;1449 Guam (c
Filadélfia -75.17 39.98|1425 Lenapes;1437 Lenapes;1449 Lenapes
Cafayate -65.98 -26.07|1425 Vales;1437 Vales;1449 Vales
Ayawaso -0.28 5.68|1425 Reino de Acra;1437 Reino de Acra;1449 Reino de Acra
Bulawayo 28.58 -20.15|1425 Reino de Butua;1437 Reino de Butua;1449 Reino de Butua
Split 16.45 43.52|1425 República de Ven;1437 República de Ven;1449 República de Ven
Dubrovnik 18.1 42.65|1425 República de Rag;1437 República de Rag;1449 República de Rag
Corfu 19.9 39.6|1425 República de Ven;1437 República de Ven;1449 República de Ven
Tessalônica 22.95 40.65|1425 Império Oto;1437 Império Oto;1449 Império Oto
Iași 27.59 47.16|1425 Principado da Mol;1437 Principado da Mol;1449 Principado da Mol
Bucareste 26.1 44.43|1425 Principado da Val;1437 Principado da Val;1449 Principado da Val
Abakan 91.4 53.7|1425 Quirguizes;1437 Quirguizes;1449 Quirguizes
Saigon 106.7 10.78|1425 Reino do Camb;1437 Reino do Camb;1449 Reino do Camb
Havana -82.38 23.13|1425 Cuba/Capitania;1437 Cuba/Capitania;1449 Cuba/Capitania
Hotin 26.49 48.51|1425 Principado da Moldávia;1437 Principado da Moldávia;1449 Principado da Moldávia
Petropavlovsk-Kamchatski 158.65 53.02|1425 Itelmenes;1437 Itelmenes;1449 Itelmenes
Bencoolen 102.26 -3.8|1425 Sumatra;1437 Sumatra;1449 Sumatra
Lexington -84.5 38.04|1425 Vale do Ohio;1437 Vale do Ohio;1449 Vale do Ohio
Columbus -83.0 39.96|1425 Vale do Ohio;1437 Vale do Ohio;1449 Vale do Ohio
Barcelonnette 6.65 44.39|1425 Ducado de Sab;1437 Ducado de Sab;1449 Ducado de Sab
Liège 5.57 50.64|1425 Principado-Bispado de Liège;1437 Principado-Bispado de Liège;1449 Principado-Bispado de Liège
Celle 10.08 52.62|1425 Principado de Lun;1437 Principado de Lun;1449 Principado de Lun
Quedlinburg 11.15 51.79|1425 Estados men;1437 Estados men;1449 Estados men
Nordhausen 10.79 51.5|1425 Estados men;1437 Estados men;1449 Estados men
Luang_Prabang 102.14 19.89|1425 Reino de Lan;1437 Reino de Lan;1449 Reino de Lan
Paramushir 155.8 50.35|1425 Ainus;1437 Ainus;1449 Ainus
Simushir 152.0 47.0|1425 Ainus;1437 Ainus;1449 Ainus
Kunashir 145.9 44.15|1425 Ainus;1437 Ainus;1449 Ainus
Kythira 23.0 36.2|1425 República de Ven;1437 República de Ven;1449 República de Ven
Nassau -77.35 25.06|1425 Bahamas;1437 Bahamas;1449 Bahamas
Ha_Tien 104.49 10.38|1425 Reino do Cam;1437 Reino do Cam;1449 Reino do Cam
Champasak 105.87 14.89|1425 Reino de Lan;1437 Reino de Lan;1449 Reino de Lan
Anadyr 177.0 64.8|1425 Chukotka;1437 Chukotka;1449 Chukotka
Barnaul 83.77 53.35|1425 Altai;1437 Altai;1449 Altai
Iqaluit -68.52 63.75|1425 Inuítes;1437 Inuítes;1449 Inuítes
Kuujjuaq -68.4 58.1|1425 Innus;1437 Innus;1449 Innus
Hanau 8.92 50.13|1425 Condado de Han;1437 Condado de Han;1449 Condado de Han
Craiova 23.8 44.32|1425 Principado da Val;1437 Principado da Val;1449 Principado da Val
Trivandrum 76.94 8.52|1425 Reino de Ven;1437 Reino de Ven;1449 Reino de Ven
Bhawanipatna 83.16 19.91|1425 Reino de Kal;1437 Reino de Kal;1449 Reino de Kal
Vĩnh_Long 105.97 10.25|1425 Reino do Cam;1437 Reino do Cam;1449 Reino do Cam
Cần_Thơ 105.78 10.04|1425 Reino do Cam;1437 Reino do Cam;1449 Reino do Cam
Allada 2.15 6.66|1425 Reino de All;1437 Reino de All;1449 Reino de All
Labé -12.28 11.32|1425 Povos;1437 Povos;1449 Povos
Riad 46.72 24.63|1425 Tribos;1437 Tribos;1449 Tribos
Natchez -91.4 31.56|1425 Natchez;1437 Natchez;1449 Natchez
Vila_Boa_de_Goiás -50.14 -15.93|1425 Povos;1437 Povos;1449 Povos
Nuuk -51.74 64.18|1425 Groenlândia (in;1437 Groenlândia (in;1449 Groenlândia (in
Swellendam 20.44 -34.02|1425 Povos coi;1437 Povos coi;1449 Povos coi
Bakhchysarai 33.86 44.75|1425 Canato da Crim;1437 Canato da Crim;1449 Canato da Crim
Kottayam 76.52 9.59|1425 Principados do c;1437 Principados do c;1449 Principados do c
Ras_al-Khaimah 55.96 25.78|1425 Xeicados;1437 Xeicados;1449 Xeicados
Kyebi -0.55 6.17|1425 Estados ak;1437 Estados ak;1449 Estados ak
Rio_Grande -52.1 -32.03|1425 Povos/Charrua/Minuano;1437 Povos/Charrua/Minuano;1449 Povos/Charrua/Minuano
Nioro -9.59 15.23|1425 Povos/Tribos;1437 Povos/Tribos;1449 Povos/Tribos
Porto_Alegre -51.23 -30.03|1425 Povos;1437 Povos;1449 Povos
Syracuse -76.15 43.05|1425 Confederação Haud;1437 Confederação Haud;1449 Confederação Haud
Echota -84.2 35.5|1425 Nação Cher;1437 Nação Cher;1449 Nação Cher
Victoria_SC 55.45 -4.62|1425 */-;1437 */-;1449 */-
Port_Stanley -59.79 -51.52|1425 */-/Ilhas Mal;1437 */-/Ilhas Mal;1449 */-/Ilhas Mal
Veneza 12.33 45.44|1425 República de Ven;1437 República de Ven;1449 República de Ven
Lucca 10.5 43.84|1425 República de Luc;1437 República de Luc;1449 República de Luc
Roma 12.48 41.89|1425 Estados Papais;1437 Estados Papais;1449 Estados Papais
Berna 7.45 46.95|1425 Antiga Conf;1437 Antiga Conf;1449 Antiga Conf
Salzburgo 13.04 47.8|1425 Principado-Arce;1437 Principado-Arce;1449 Principado-Arce
Nuremberg 11.08 49.45|1425 Cidade Livre Imperial de Nur;1437 Cidade Livre Imperial de Nur;1449 Cidade Livre Imperial de Nur
Hamburgo 10.0 53.55|1425 Cidade Livre;1437 Cidade Livre;1449 Cidade Livre
Douglas -4.48 54.15|1425 Senhorio de Man;1437 Senhorio de Man;1449 Senhorio de Man
Melitopol 35.37 46.85|1425 Canato da Cri;1437 Canato da Cri;1449 Canato da Cri
Leh 77.58 34.16|1425 Reino de Lad;1437 Reino de Lad;1449 Reino de Lad
Bhuj 69.67 23.25|1425 Reino de Kut;1437 Reino de Kut;1449 Reino de Kut
Ranchi 85.33 23.36|1425 Chefias;1437 Chefias;1449 Chefias
Jabalpur 79.95 23.17|1425 Reino de Gar;1437 Reino de Gar;1449 Reino de Gar
Jagdalpur 82.02 19.08|1425 Reino de Bas;1437 Reino de Bas;1449 Reino de Bas
Jumla 82.18 29.27|1425 Reinos Bai;1437 Reinos Bai;1449 Reinos Bai
Almora 79.66 29.6|1425 Reino de Kum;1437 Reino de Kum;1449 Reino de Kum
Imphal 93.94 24.81|1425 Reino de Man;1437 Reino de Man;1449 Reino de Man
Bangcoc 100.5 13.75|1425 Reino de Ayu;1437 Reino de Ayu;1449 Reino de Ayu
Patani 101.27 6.87|1425 Reino de Ayu/Sultanato de Pat;1437 Reino de Ayu/Sultanato de Pat;1449 Reino de Ayu/Sultanato de Pat
Phnom_Penh 104.92 11.56|1425 Reino do Cam;1437 Reino do Cam;1449 Reino do Cam
Penang 100.33 5.41|1425 Kedah;1437 Kedah;1449 Kedah
Banyuwangi 114.37 -8.22|1425 Reino de Bla;1437 Reino de Bla;1449 Reino de Bla
Naha 127.68 26.21|1425 Reino de Ry/Reino das Ry/Ryukyu;1437 Reino de Ry/Reino das Ry/Ryukyu;1449 Reino de Ry/Reino das Ry/Ryukyu
Murzuq 13.92 25.92|1425 Fezzan;1437 Fezzan;1449 Fezzan
Kilwa 39.51 -8.96|1425 Sultanato de Kil;1437 Sultanato de Kil;1449 Sultanato de Kil
Oió 3.93 7.85|1425 Império de Oió;1437 Império de Oió;1449 Império de Oió
Kano 8.52 12.0|1425 Estados hau;1437 Estados hau;1449 Estados hau
Graaff-Reinet 24.53 -32.25|1425 Povos/Khoi/San;1437 Povos/Khoi/San;1449 Povos/Khoi/San
Chattanooga -85.31 35.05|1425 Reserva/Nação Che;1437 Reserva/Nação Che;1449 Reserva/Nação Che
San_Francisco -122.42 37.77|1425 */-;1437 */-;1449 */-
San_Diego -117.16 32.72|1425 */-;1437 */-;1449 */-
Kingston -76.79 17.97|1425 Jamaica/Índias Ocid;1437 Jamaica/Índias Ocid;1449 Jamaica/Índias Ocid
Sydney 151.21 -33.87|1425 Povos;1437 Povos;1449 Povos
Alice_Springs 133.88 -23.7|1425 Arrernte;1437 Arrernte;1449 Arrernte
Auckland 174.76 -36.85|1425 Nova Zel;1437 Nova Zel;1449 Nova Zel
Honolulu -157.86 21.31|1425 Reino/Reinos/Ilhas Hav;1437 Reino/Reinos/Ilhas Hav;1449 Reino/Reinos/Ilhas Hav
Papeete -149.57 -17.54|1425 Taiti/Reino/Povos;1437 Taiti/Reino/Povos;1449 Taiti/Reino/Povos'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in re.split(r';(?! )',r):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q in('-','*None') if x in('*','-') else q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
