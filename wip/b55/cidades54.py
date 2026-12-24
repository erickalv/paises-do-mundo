"""Prova do bloco 1450-1474: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades54.py [b54-formas.json]"""
import json,re,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b54-formas.json')); S=[s for s in S if s['y0']<=1885]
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
T='''Constantinopla 28.97 41.01|1450 Império Bizantino;1452 Império Bizantino;1453 Império Otomano;1474 Império Otomano
Mistra 22.37 37.07|1450 Despotado da Mor;1459 Despotado da Mor;1460 Império Otomano
Monemvasia 23.04 36.69|1459 Despotado da Mor;1460 Estados Papais;1464 República de Ven
Atenas 23.73 37.98|1450 Ducado de Ate;1455 Ducado de Ate;1456 Império Otomano
Calcídia 23.6 38.46|1450 República de Ven;1469 República de Ven;1470 Império Otomano
Mitilene 26.55 39.1|1450 Senhorio de Les;1461 Senhorio de Les;1462 Império Otomano
Trebizonda 39.72 41.0|1450 Império de Tre;1460 Império de Tre;1461 Império Otomano
Sinope 35.08 41.97|1450 Beilhique de Can;1460 Beilhique de Can;1461 Império Otomano
Konya 32.48 37.87|1450 Beilhique de Car;1467 Beilhique de Car;1468 Império Otomano
Alanya 32.0 36.55|1450 Beilhique de Ala;1470 Beilhique de Ala;1471 Império Otomano
Smederevo 20.93 44.66|1450 Despotado da Sér;1458 Despotado da Sér;1459 Império Otomano
Pristina 21.16 42.66|1450 Despotado da Sér;1454 Despotado da Sér;1455 Império Otomano
Belgrado 20.46 44.82|1450 Reino da Hun;1474 Reino da Hun
Jajce 17.27 44.34|1450 Reino da Bós;1462 Reino da Bós;1463 Reino da Hun
Mostar 17.81 43.34|1450 Ducado de San;1465 Ducado de San;1466 Império Otomano
Krujë 19.79 41.51|1450 Liga de Lez;1467 Liga de Lez;1468 República de Ven
Caffa 35.38 45.03|1450 Gazária;1474 Gazária
Mangup 33.81 44.6|1450 Principado de The;1474 Principado de The
Kilia 29.26 45.45|1450 Principado da Val;1464 Principado da Val;1465 Principado da Mol
Yaroslavl 39.89 57.63|1450 Principado de Yar;1462 Principado de Yar;1463 Grão-Principado de Mos
Rostov 39.41 57.19|1450 Principado de Ros;1473 Principado de Ros;1474 Grão-Principado de Mos
Novgorod 31.27 58.52|1450 República de Nov;1474 República de Nov
Gdańsk 18.65 54.35|1450 Estado da Ord;1453 Estado da Ord;1454 Reino da Pol;1474 Reino da Pol
Chojnice 17.56 53.7|1450 Estado da Ord;1465 Estado da Ord;1466 Reino da Pol
Malbork 19.03 54.04|1450 Estado da Ord;1456 Estado da Ord;1459 Estado da Ord;1460 Reino da Pol
Königsberg 20.51 54.71|1450 Estado da Ord;1454 Reino da Pol;1455 Estado da Ord;1474 Estado da Ord
Brno 16.61 49.2|1450 Reino da Boê;1468 Reino da Boê;1469 Morávia
Viena 16.37 48.21|1450 Terras dos Hab;1452 Arquiducado da Áus;1456 Arquiducado da Áus;1457 Terras dos Hab;1462 Áustria (Alb;1463 Terras dos Hab
Linz 14.29 48.31|1457 Terras dos Hab;1458 Áustria (Alb;1462 Áustria (Alb;1463 Terras dos Hab
Celje 15.27 46.23|1450 Condado de Cil;1455 Condado de Cil;1456 Terras dos Hab
Kiel 10.13 54.32|1450 Schleswig;1458 Schleswig
Estocolmo 18.07 59.33|1450 Reino da Sué;1456 Reino da Sué;1457 Suécia (Uni;1463 Suécia (Uni;1464 Reino da Sué;1470 Suécia (Uni
Kirkwall -2.96 58.98|1450 Dinamarca;1467 Dinamarca;1468 Reino da Esc
Lerwick -1.15 60.15|1468 Dinamarca;1469 Reino da Esc
Berwick -2.01 55.77|1450 Reino da Ing;1460 Reino da Ing;1461 Reino da Esc
Bordeaux -.58 44.84|1450 Guiena;1451 Reino da Fra;1452 Guiena;1453 Reino da Fra
Bayonne -1.47 43.49|1450 Guiena;1451 Reino da Fra
Amiens 2.3 49.89|1450 Estado Bor;1462 Estado Bor;1463 Reino da Fra;1465 Estado Bor
Bruxelas 4.35 50.85|1450 Estado Bor;1466 Estado Borgonhês (Fil;1467 Estado Borgonhês (Car
Arnhem 5.91 51.98|1450 Ducado de Gue;1472 Ducado de Gue;1473 Estado Bor
Auch .58 43.65|1450 Condado de Arm;1472 Condado de Arm;1473 Reino da Fra
Perpinhã 2.9 42.7|1450 Coroa de Ara;1462 Coroa de Ara;1463 Reino da Fra;1472 Reino da Fra;1473 Coroa de Ara
Barcelona 2.17 41.39|1450 Coroa de Ara;1461 Coroa de Ara;1462 Principado da Cat;1471 Principado da Cat;1472 Coroa de Ara
Gibraltar -5.35 36.14|1450 Emirado de Gra;1461 Emirado de Gra;1462 Coroa de Cas
Tânger -5.81 35.77|1450 Sultanato Mer;1465 Reino de Fez;1470 Reino de Fez;1471 Tânger (Portugal)
Fez -5.0 34.03|1450 Sultanato Mer;1464 Sultanato Mer;1465 Reino de Fez;1471 Reino de Fez;1472 Reino O
Gênova 8.93 44.41|1450 República de Gên;1458 Gênova (dom;1461 República de Gên;1464 Gênova (sob o du
Milão 9.19 45.46|1450 Ducado de Milão;1474 Ducado de Milão
Cesena 12.24 44.14|1450 Senhorio de Ces;1464 Senhorio de Ces;1465 Estados Papais
Famagusta 33.94 35.12|1450 Famagusta;1463 Famagusta;1464 Reino de Chipre (Lusignan)
Tbilisi 44.8 41.72|1450 Reino da Geó;1465 Reino da Geó
Tabriz 46.29 38.08|1450 Qara;1467 Qara;1468 Confederação Aq Qoyunlu
Bagdá 44.36 33.31|1450 Qara;1468 Qara;1469 Confederação Aq Qoyunlu
Isfahan 51.67 32.65|1450 Pérsia cen;1451 Pérsia cen;1452 Qara;1468 Qara;1469 Confederação Aq Qoyunlu
Herat 62.2 34.35|1450 Sultanato Tim;1458 Sultanato Tim;1459 Império Tim;1468 Império Tim;1469 Sultanato Tim
Samarcanda 66.97 39.65|1450 Samarcanda (tim;1451 Império Tim;1468 Império Tim;1469 Samarcanda
Délhi 77.21 28.65|1450 Sultanato de Délhi (din;1451 Sultanato de Dél
Junagadh 70.46 21.52|1450 Junagadh;1469 Junagadh;1470 Sultanato de Guzerate
Jaffna 80.02 9.67|1450 Reino de Kot;1466 Reino de Kot;1467 Reino de Jaf
Kandy 80.64 7.29|1450 Reino de Kot;1468 Reino de Kot;1469 Reino de Kan
Quy Nhơn 109.0 13.85|1450 Champa;1470 Champa;1471 Đại
Taizz 44.02 13.58|1450 Sultanato Ras;1453 Sultanato Ras;1454 Sultanato Taí
Tombuctu -3.0 16.77|1450 Tuaregues;1467 Tuaregues;1468 Império Son
Djenné -4.55 13.9|1450 Reino de Dje;1472 Reino de Dje;1473 Império Son
Pequim 116.4 39.9|1450 Dinastia Ming;1474 Dinastia Ming
Cairo 31.24 30.05|1450 Sultanato Mam;1474 Sultanato Mam
Tlaxcala -98.24 19.32|1450 Tlax;1474 Tlax
Breslávia 17.03 51.11|1450 Reino da Boêmia;1462 Reino da Boêmia (Jorge de Poděbrady);1474 Morávia
Dresden 13.74 51.05|1450 Eleitorado da Saxônia;1462 Eleitorado da Saxônia;1474 Saxônia (Ern
Nancy 6.18 48.69|1450 Ducado da Lorena;1462 Ducado da Lorena;1474 Ducado da Lorena
Toro -5.39 41.52|1450 Coroa de Castela;1462 Coroa de Castela;1474 Coroa de Castela
Nicósia 33.36 35.17|1450 *Reino de Chipre (Lusignan);1462 *Reino de Chipre (Lusignan);1474 *Reino de Chipre (Lusignan, sob controle
Vijaya 109.05 13.9|1450 Champa;1462 Champa;1474 Đại
Taraz 71.4 42.9|1450 Mogulistão;1462 Mogulistão (Yunus Khan);1474 Canato Cazaque
Oujda -1.9 34.68|1450 Sultanato Merínida;1462 Sultanato Merínida;1474 Reino Oatácida
Zaqatala 46.65 41.62|1450 Reino da Geórgia;1462 Reino da Geórgia;1474 Reinos de Kartli
Cherdyn 56.48 60.4|1450 Grande Perm;1462 Grande Perm;1474 Grão-Principado de Moscou
Sudak 34.97 44.85|1450 Gazária (colônias genovesas);1462 Gazária (colônias genovesas);1474 Gazária (colônias genovesas)
Balaklava 33.6 44.52|1450 Gazária (colônias genovesas);1462 Gazária (colônias genovesas);1474 Gazária (colônias genovesas)
Kerch 36.47 45.35|1450 Gazária (colônias genovesas);1462 Gazária (colônias genovesas);1474 Gazária (colônias genovesas)
Merv 62.0 37.66|1450 Sultanato Tim;1462 Império Timúrida (Abu Said);1474 Sultanato Tim
Veliky_Ustyug 46.3 60.76|1450 Ustyug (Dmitri Shemyaka);1462 Grão-Principado de Mos;1474 Grão-Principado de Mos
Kandahar 65.71 31.61|1450 Sultanato Timúrida de Herat;1462 Império Timúrida (Abu Said);1474 Sultanato Timúrida de Herat
Bukhara 64.42 39.77|1450 Samarcanda (timúrida Abdullah);1462 Império Timúrida (Abu Said);1474 Samarcanda (timúridas)
Tasquente 69.28 41.31|1450 Samarcanda (timúrida Abdullah);1462 Império Timúrida (Abu Said);1474 Fergana (timúridas)
Hami 93.51 42.83|1450 Mogulistão;1462 Mogulistão (Yunus Khan);1474 Mogulistão (Yunus Khan)
Goa 73.9 15.49|1450 Império de Vijayanagara;1462 Império de Vijayanagara;1474 Sultanato Bahmânida
Tashkent 69.25 41.3|1450 Samarcanda (timúrida Abdullah);1462 Império Timúrida (Abu Said);1474 Fergana (timúridas)
Corte 9.15 42.31|1450 República de Gênova;1462 República de Gênova;1474 Gênova (sob o duque de Milão)
Bucara 64.42 39.77|1450 Samarcanda (timúrida Abdullah);1462 Império Timúrida (Abu Said);1474 Samarcanda (timúridas)
Yverdon 6.64 46.78|1450 Ducado de Saboia;1462 Ducado de Saboia;1474 Ducado de Saboia
Venlo 6.17 51.37|1450 Estado Borgonhês (Filipe, o Bom);1462 Estado Borgonhês (Filipe, o Bom);1474 Estado Borgonhês (Carlos, o Temerário)
Bautzen 14.42 51.18|1450 Reino da Boêmia;1462 Reino da Boêmia (Jorge de Poděbrady);1474 Morávia, Silésia e Lusácia (Matias Corvi
Demak 110.64 -6.89|1450 Império Majapahit;1462 Império Majapahit;1474 Império Majapahit
Antuérpia 4.4 51.22|1450 Estado Borgonhês (Filipe, o Bom);1462 Estado Borgonhês (Filipe, o Bom);1474 Estado Borgonhês (Carlos, o Temerário)
Cambrai 3.24 50.18|1450 Estado Borgonhês (Filipe, o Bom);1462 Estado Borgonhês (Filipe, o Bom);1474 Estado Borgonhês (Carlos, o Temerário)
Lille 3.06 50.63|1450 Estado Borgonhês (Filipe, o Bom);1462 Estado Borgonhês (Filipe, o Bom);1474 Estado Borgonhês (Carlos, o Temerário)
Breda_NL 4.78 51.59|1450 Estado Borgonhês (Filipe, o Bom);1462 Estado Borgonhês (Filipe, o Bom);1474 Estado Borgonhês (Carlos, o Temerário)
Amsterdã 4.9 52.37|1450 Estado Borgonhês (Filipe, o Bom);1462 Estado Borgonhês (Filipe, o Bom);1474 Estado Borgonhês (Carlos, o Temerário)
Semarang 110.42 -7.1|1450 Império Majapahit;1462 Império Majapahit;1474 Império Majapahit
Bergen_op_Zoom 4.29 51.49|1450 Estado Borgonhês (Filipe, o Bom);1462 Estado Borgonhês (Filipe, o Bom);1474 Estado Borgonhês (Carlos, o Temerário)
Yogyakarta 110.36 -7.8|1450 Império Majapahit;1462 Império Majapahit;1474 Império Majapahit
Bois-le-Duc 5.3 51.69|1450 Estado Borgonhês (Filipe, o Bom);1462 Estado Borgonhês (Filipe, o Bom);1474 Estado Borgonhês (Carlos, o Temerário)
Montmédy 5.37 49.52|1450 Estado Borgonhês (Filipe, o Bom);1462 Estado Borgonhês (Filipe, o Bom);1474 Estado Borgonhês (Carlos, o Temerário)
Ypres 2.88 50.85|1450 Estado Borgonhês (Filipe, o Bom);1462 Estado Borgonhês (Filipe, o Bom);1474 Estado Borgonhês (Carlos, o Temerário)
Luxemburgo 6.13 49.61|1450 Estado Borgonhês (Filipe, o Bom);1462 Estado Borgonhês (Filipe, o Bom);1474 Estado Borgonhês (Carlos, o Temerário)
Odawara 139.15 35.26|1450 *Japão (xogunato Ashikaga);1462 *Japão (xogunato Ashikaga);1474 Outros domínios do Japão (período Sengok
Van 43.38 38.5|1450 Qara Qoyunlu (Ovelha Negra);1462 Qara Qoyunlu (Ovelha Negra);1474 Confederação Aq
Mashhad 59.6 36.3|1450 Sultanato Tim;1462 Império Timúrida (Abu Said);1474 Sultanato Tim
Erevan 44.51 40.18|1450 Qara Qoyunlu (Ovelha Negra);1462 Qara Qoyunlu (Ovelha Negra);1474 Confederação Aq
Cabul 69.17 34.53|1450 Sultanato Timúrida de Herat;1462 Império Timúrida (Abu Said);1474 Cabul
Balkh 66.9 36.76|1450 Sultanato Tim;1462 Império Timúrida (Abu Said);1474 Sultanato Tim
Samarkand 66.96 39.65|1450 Samarcanda;1462 Império Timúrida (Abu Said);1474 Samarcanda
Andijan 72.34 40.78|1450 Samarcanda (timúrida Abdullah);1462 Império Timúrida (Abu Said);1474 Fergana
Áden 45.03 12.79|1450 Sultanato Rassúlida do Iêmen;1462 Sultanato Taí;1474 Sultanato Taí
Zabid 43.32 14.2|1450 Sultanato Rassúlida do Iêmen;1462 Sultanato Taírida do Iêmen;1474 Sultanato Taírida do Iêmen
Aden 45.03 12.79|1450 Sultanato Rassúlida do Iêmen;1462 Sultanato Taírida do Iêmen;1474 Sultanato Taírida do Iêmen
Moca 43.25 13.32|1450 Sultanato Rassúlida do Iêmen;1462 Sultanato Taírida do Iêmen;1474 Sultanato Taírida do Iêmen
Kirkuk 44.39 35.47|1450 Qara Qoyunlu (Ovelha Negra);1462 Qara Qoyunlu (Ovelha Negra);1474 Confederação Aq Qoyunlu
Erivã 44.51 40.18|1450 Qara Qoyunlu (Ovelha Negra);1462 Qara Qoyunlu (Ovelha Negra);1474 Confederação Aq Qoyunlu
Kapan 46.41 39.2|1450 Qara Qoyunlu (Ovelha Negra);1462 Qara Qoyunlu (Ovelha Negra);1474 Confederação Aq Qoyunlu
Tóquio 139.69 35.69|1450 *Japão (xogunato Ashikaga);1462 *Japão (xogunato Ashikaga);1474 Outros domínios do Japão (período Sengok
Ardabil 48.29 38.25|1450 Qara Qoyunlu (Ovelha Negra);1462 Qara Qoyunlu (Ovelha Negra);1474 Confederação Aq Qoyunlu
Klaipėda 21.13 55.71|1450 Estado da Ordem Teutônica;1462 Estado da Ordem Teutônica;1474 Estado da Ordem Teutônica (vassalo da Po
Shiraz 52.54 29.6|1450 Pérsia central (timúrida Muhammad);1462 Qara Qoyunlu (Ovelha Negra);1474 Confederação Aq Qoyunlu
Teerã 51.40 35.69|1450 Pérsia central (timúrida Muhammad);1462 Qara Qoyunlu (Ovelha Negra);1474 Confederação Aq Qoyunlu
Kerman 57.08 30.28|1450 Pérsia central (timúrida Muhammad);1462 Império Timúrida (Abu Said);1474 Confederação Aq Qoyunlu
Gorgan 54.44 36.84|1450 Sultanato Timúrida de Herat;1462 Império Timúrida (Abu Said);1474 Sultanato Timúrida de Herat
Hetauda 85.03 27.43|1450 Chefias do Terai central (Nepal);1462 Chefias do Terai central (Nepal);1474 Chefias do Terai central (Nepal)
Saluzzo 7.49 44.65|1450 Marquesado de Sal;1462 Marquesado de Sal;1474 Marquesado de Sal
Shaki 47.17 41.2|1450 Shaki (senhores locais);1462 Shaki (senhores locais);1474 Shaki (senhores locais)
Kediri 112.01 -7.82|1450 Império Majapahit;1462 Império Majapahit;1474 Império Majapahit
Arzila -6.03 35.46|1450 Sultanato Merínida;1462 Sultanato Merínida;1474 Arzila
Lahore 74.34 31.55|1450 Punjab (Bahlul Lodi);1462 Sultanato de Délhi (dinastia Lodi);1474 Sultanato de Délhi (dinastia Lodi)
Gifu 136.76 35.42|1450 *Japão (xogunato Ashikaga);1462 *Japão (xogunato Ashikaga);1474 Outros domínios do Japão (período Sengok
Bharatpur 77.49 27.22|1450 Sultanato de Délhi (dinastia Sayyid);1462 Sultanato de Délhi (dinastia Lodi);1474 Sultanato de Délhi (dinastia Lodi)
Delhi 77.21 28.65|1450 Sultanato de Délhi (dinastia Sayyid);1462 Sultanato de Délhi (dinastia Lodi);1474 Sultanato de Délhi (dinastia Lodi)
Agra 78.02 27.18|1450 Sultanato de Délhi (dinastia Sayyid);1462 Sultanato de Délhi (dinastia Lodi);1474 Sultanato de Délhi (dinastia Lodi)
Bareilly 79.42 28.36|1450 Sultanato de Délhi (dinastia Sayyid);1462 Sultanato de Délhi (dinastia Lodi);1474 Sultanato de Délhi (dinastia Lodi)
Rampur 79.03 28.81|1450 Sultanato de Délhi (dinastia Sayyid);1462 Sultanato de Délhi (dinastia Lodi);1474 Sultanato de Délhi (dinastia Lodi)
Patiala 76.39 30.34|1450 Punjab (Bahlul Lodi);1462 Sultanato de Délhi (dinastia Lodi);1474 Sultanato de Délhi (dinastia Lodi)
Surabaya 112.74 -7.26|1450 Império Majapahit;1462 Império Majapahit;1474 Império Majapahit
Pilsen 13.38 49.75|1450 Reino da Boêmia;1462 Reino da Boêmia (Jorge de Poděbrady);1474 Reino da Boêmia (Jagelões)
Salé -6.8 34.04|1450 Sultanato Merínida;1462 Sultanato Merínida;1474 Reino Oatácida de Fez
Tétouan -5.4 35.55|1450 Sultanato Merínida;1462 Sultanato Merínida;1474 Reino Oatácida de Fez
Rabat -6.83 34.0|1450 Sultanato Merínida;1462 Sultanato Merínida;1474 Reino Oatácida de Fez
Mehdia -6.65 34.26|1450 Sultanato Merínida;1462 Sultanato Merínida;1474 Reino Oatácida de Fez
Malang 112.63 -7.98|1450 Império Majapahit;1462 Império Majapahit;1474 Império Majapahit
Surabaia 112.7 -7.3|1450 Império Majapahit;1462 Império Majapahit;1474 Império Majapahit
Kulmbach 11.45 50.11|1450 Margraviato de Brandemburgo-Kulm;1462 Margraviato de Brandemburgo-Ansbach (com;1474 Margraviato de Brandemburgo-Ansbach (com
Kyoto 135.77 35.01|1450 *Japão (xogunato Ashikaga);1462 *Japão (xogunato Ashikaga);1474 Clã Miy/Outros
Yamaguchi 131.47 34.18|1450 *Japão (xogunato Ashikaga);1462 *Japão (xogunato Ashikaga);1474 Clã Ōuchi
Nagoya 136.9 35.18|1450 *Japão (xogunato Ashikaga);1462 *Japão (xogunato Ashikaga);1474 Clã Oda
Fukui 136.22 36.06|1450 *Japão (xogunato Ashikaga);1462 *Japão (xogunato Ashikaga);1474 Clã Asa
Shizuoka 138.38 34.98|1450 *Japão (xogunato Ashikaga);1462 *Japão (xogunato Ashikaga);1474 Clã Ima
Matsue 133.05 35.47|1450 *Japão (xogunato Ashikaga);1462 *Japão (xogunato Ashikaga);1474 Clã Ama
Moers 6.63 51.45|1450 Condado de Moers;1462 Condado de Moers;1474 Condado de Moers
Quioto 135.77 35.01|1450 *Japão (xogunato Ashikaga);1462 *Japão (xogunato Ashikaga);1474 Outros domínios do Japão (período Sengok
Bayreuth 11.58 49.95|1450 Margraviato de Brandemburgo-Kulmbach;1462 Margraviato de Brandemburgo-Ansbach (com;1474 Margraviato de Brandemburgo-Ansbach (com
Elbląg 19.4 54.15|1450 Estado da Ordem Teutônica;1462 Reino da Polônia;1474 Reino da Polônia
Tobolsk 68.25 58.2|1450 Canato de Tiumen (Abu'l-Khayr);1462 Canato de Tiumen (Abu'l-Khayr);1474 Canato de Sibir
Kagoshima 130.56 31.6|1450 *Japão (xogunato Ashikaga);1462 *Japão (xogunato Ashikaga);1474 Clã Shimazu
Timbuctu -3.0 16.77|1450 Tuaregues;1462 Tuaregues;1474 Império Songai
Azov 39.42 47.11|1450 Tana (colônias de Veneza e Gênova);1462 Tana (colônias de Veneza e Gênova);1474 Tana (colônias de Veneza e Gênova)
Emden 7.21 53.37|1450 Frísia Oriental (casa Cirksena);1462 Frísia Oriental (casa Cirksena);1474 Condado da Frísia Oriental
Inverness -4.25 57.47|1450 Senhorio das Ilhas (MacDonald);1462 Senhorio das Ilhas (MacDonald);1474 Senhorio das Ilhas (MacDonald)
Nha_Trang 109.17 12.25|1450 Champa;1462 Champa;1474 Champa (K
Chittagong 91.83 22.35|1450 Sultanato de Bengala (dinastia Ilyas Sha;1462 Reino de Mrauk;1474 Reino de Mrauk
Podgorica 19.26 42.44|1450 Despotado da Sérvia;1462 Principado da Zeta (Crnojević);1474 Império Otomano
Sarajevo 18.41 43.86|1450 Reino da Bósnia;1462 Império Oto;1474 Império Oto
Vyborg 28.73 60.71|1450 Reino da Suécia (Carlos Knutsson);1462 Suécia;1474 Suécia
Turku 22.27 60.45|1450 Reino da Suécia (Carlos Knutsson);1462 Suécia;1474 Suécia
Helsinque 24.94 60.17|1450 Reino da Suécia (Carlos Knutsson);1462 Suécia;1474 Suécia
Savonlinna 28.88 61.87|1450 Reino da Suécia (Carlos Knutsson);1462 Suécia;1474 Suécia
Kragujevac 20.92 44.02|1450 Despotado da Sérvia;1462 Império Oto;1474 Império Oto
Petropavl 69.15 54.0|1450 Canato Uzbeque (Abu'l-Khayr);1462 Canato Uzbeque (Abu'l-Khayr);1474 Canato Caz/Czar
Aktobe 57.2 50.28|1450 Canato Uzbeque (Abu'l-Khayr);1462 Canato Uzbeque (Abu'l-Khayr);1474 Canato Caz
Kyzylorda 65.5 44.85|1450 Canato Uzbeque (Abu'l-Khayr);1462 Canato Uzbeque (Abu'l-Khayr);1474 Baixo Syr
Baikonur 63.38 45.98|1450 Canato Uzbeque (Abu'l-Khayr);1462 Canato Uzbeque (Abu'l-Khayr);1474 Baixo Syr
Istambul 28.98 41.01|1450 Império Bizantino;1462 Império Oto;1474 Império Oto
Kutaisi 42.7 42.25|1450 Reino da Geórgia;1462 Reino da Geórgia;1474 Reino de Ime
Jolo 121.0 6.05|1450 *Reinos e sultanatos locais;1462 Sultanato de Sulu;1474 Sultanato de Sulu
Tver 35.9 56.86|1450 Grão-Principado de Tve;1462 Grão-Principado de Tve;1474 Grão-Principado de Tve
Vyatka 49.66 58.6|1450 Terra de Vya;1462 Terra de Vya;1474 Terra de Vya
Pskov 28.33 57.82|1450 República de Psk;1462 República de Psk;1474 República de Psk
Riazã 39.72 54.62|1450 Grão-Principado de Ria;1462 Grão-Principado de Ria;1474 Grão-Principado de Ria
Moscou 37.62 55.75|1450 Grão-Principado de Mos;1462 Grão-Principado de Mos;1474 Grão-Principado de Mos
Smolensk 32.05 54.78|1450 Grão-Ducado da Lit;1462 Grão-Ducado da Lit;1474 Grão-Ducado da Lit
Kiev 30.52 50.45|1450 Grão-Ducado da Lit;1462 Grão-Ducado da Lit;1474 Grão-Ducado da Lit
Akkerman 30.35 46.2|1450 Principado da Mol;1462 Principado da Mol;1474 Principado da Mol
Praga 14.42 50.09|1450 Reino da Boê;1462 Reino da Boê;1474 Reino da Boê
Innsbruck 11.39 47.27|1450 Tirol;1462 Tirol;1474 Tirol
Graz 15.44 47.07|1450 Terras dos Hab;1462 Terras dos Hab;1474 Terras dos Hab
Lienz 12.77 46.83|1450 Condado de Gor;1462 Condado de Gor;1474 Condado de Gor
Buda 19.04 47.5|1450 Reino da Hun;1462 Reino da Hun;1474 Reino da Hun
Stuttgart 9.18 48.78|1450 Condado de Wür;1462 Condado de Wür;1474 Condado de Wür
Islay -6.2 55.75|1450 Senhorio das;1462 Senhorio das;1474 Senhorio das
Dijon 5.04 47.32|1450 Estado Bor;1462 Estado Bor;1474 Estado Bor
Besançon 6.2 47.0|1450 Estado Bor;1462 Estado Bor;1474 Estado Bor
Arras 2.78 50.29|1450 Estado Bor;1462 Estado Bor;1474 Estado Bor
Rennes -1.68 48.11|1450 Ducado da Bre;1462 Ducado da Bre;1474 Ducado da Bre
Aix 5.45 43.53|1450 Condado da Pro;1462 Condado da Pro;1474 Condado da Pro
Burgos -3.7 42.34|1450 Coroa de Cas;1462 Coroa de Cas;1474 Coroa de Cas
Saragoça -0.88 41.65|1450 Coroa de Ara;1462 Coroa de Ara;1474 Coroa de Ara
Palermo 13.36 38.12|1450 Coroa de Ara;1462 Coroa de Ara;1474 Coroa de Ara
Granada -3.6 37.18|1450 Emirado de Gra;1462 Emirado de Gra;1474 Emirado de Gra
Málaga -4.42 36.72|1450 Emirado de Gra;1462 Emirado de Gra;1474 Emirado de Gra
Las Palmas -15.45 28.1|1450 Canárias (gua;1462 Canárias (gua;1474 Canárias (gua
Tenerife -16.55 28.35|1450 Canárias (gua;1462 Canárias (gua;1474 Canárias (gua
Cremona 10.02 45.13|1450 Ducado de Milão (Sfo;1462 Ducado de Milão (Sfo;1474 Ducado de Milão (Sfo
Pisa 10.4 43.72|1450 República de Flo;1462 República de Flo;1474 República de Flo
Rovigo 11.79 45.07|1450 Ducado de;1462 Ducado de;1474 Ducado de
Rimini 12.57 44.06|1450 Senhorio de Rim;1462 Senhorio de Rim;1474 Senhorio de Rim
Forlì 12.04 44.22|1450 Forlì;1462 Forlì;1474 Forlì
Nápoles 14.25 40.85|1450 Reino de Náp;1462 Reino de Náp;1474 Reino de Náp
Otranto 18.49 40.15|1450 Reino de Náp;1462 Reino de Náp;1474 Reino de Náp
Rodes 28.22 36.43|1450 Rodes;1462 Rodes;1474 Rodes
Lepanto 21.83 38.39|1450 República de Ven;1462 República de Ven;1474 República de Ven
Modon 21.7 36.85|1450 República de Ven;1462 República de Ven;1474 República de Ven
Cefalônia 20.55 38.2|1450 Condado Pal;1462 Condado Pal;1474 Condado Pal
Shkodër 19.51 42.07|1450 República de Ven;1462 República de Ven;1474 República de Ven
Cetinje 18.92 42.39|1450 Principado da Zet;1462 Principado da Zet;1474 Principado da Zet
Damasco 36.29 33.51|1450 Sultanato Mam;1462 Sultanato Mam;1474 Sultanato Mam
Kashgar 75.99 39.47|1450 Mogul;1462 Mogul;1474 Mogul
Jaunpur 82.68 25.75|1450 Sultanato de Jau;1462 Sultanato de Jau;1474 Sultanato de Jau
Bidar 77.52 17.91|1450 Sultanato Bah;1462 Sultanato Bah;1474 Sultanato Bah
Champaner 73.53 22.48|1450 Reino de Cham;1462 Reino de Cham;1474 Reino de Cham
Catmandu 85.32 27.71|1450 Reino Mal;1462 Reino Mal;1474 Reino Mal
Ceuta -5.31 35.89|1450 Ceuta (Portugal);1462 Ceuta (Portugal);1474 Ceuta (Portugal)
Songhai 0.04 16.27|1450 Império Son;1462 Império Son;1474 Império Son
Tenochtitlán -99.13 19.43|1450 Império Ast;1462 Império Ast;1474 Império Ast
Cusco -71.97 -13.52|1450 Império Inc;1462 Império Inc;1474 Império Inc
Almaty 76.9 43.25|1450 Mogulistão;1462 Mogulistão;1474 Mogulistão
Bishkek 74.6 42.87|1450 Mogulistão;1462 Mogulistão;1474 Mogulistão
Yining 81.3 43.9|1450 Mogulistão;1462 Mogulistão;1474 Mogulistão
Derbent 48.29 42.06|1450 Xirvan;1462 Xirvan;1474 Xirvan
Leeuwarden 5.8 53.2|1450 Frísia (com;1462 Frísia (com;1474 Frísia (com
Cetinje 18.92 42.39|1450 Principado da Zeta;1462 Principado da Zeta;1474 Principado da Zeta
Samarinda 117.1 -0.5|1450 Reino de Kutai;1462 Reino de Kutai;1474 Reino de Kutai
Vladikavkaz 44.68 43.02|1450 Ossétia;1462 Ossétia;1474 Ossétia
Makhachkala 47.4 42.98|1450 Chechênia e Dag;1462 Chechênia e Dag;1474 Chechênia e Dag
Chania 24.02 35.5|1450 República de Veneza;1462 República de Veneza;1474 República de Veneza
Heraklion 25.14 35.33|1450 República de Veneza;1462 República de Veneza;1474 República de Veneza
Marib 45.32 15.46|1450 Tribos árabes;1462 Tribos árabes;1474 Tribos árabes
Voznesensk 31.33 47.57|1450 Campos Selvagens;1462 Campos Selvagens;1474 Campos Selvagens
Artvin 41.82 41.18|1450 Atabegado de Samtskhe;1462 Atabegado de Samtskhe;1474 Atabegado de Samtskhe
Batumi 41.68 41.62|1450 Principado da Gúria;1462 Principado da Gúria;1474 Principado da Gúria
Perm 56.25 58.0|1450 Bashkíria;1462 Bashkíria;1474 Bashkíria
Taghaza -5.0 23.6|1450 Tribos mouras;1462 Tribos mouras;1474 Tribos mouras
Finale 8.34 44.17|1450 Marquesado de Finale;1462 Marquesado de Finale;1474 Marquesado de Finale
Stavropol 42.0 45.05|1450 Grande Horda;1462 Grande Horda;1474 Grande Horda
Bela 66.3 26.23|1450 Chefias brahuis;1462 Chefias brahuis;1474 Chefias brahuis
Messina 15.55 38.19|1450 Coroa de Ara;1462 Coroa de Ara;1474 Coroa de Ara
Trapani 12.55 38.0|1450 Coroa de Ara;1462 Coroa de Ara;1474 Coroa de Ara
Bakhchisarai 33.86 44.75|1450 Canato da Cri;1462 Canato da Cri;1474 Canato da Cri
Budva 18.86 42.3|1450 República de Ven;1462 República de Ven;1474 República de Ven
Pau -0.37 43.3|1450 Béarn;1462 Béarn;1474 Béarn
Saint-Jean-Pied-de-Port -1.24 43.16|1450 Reino de Navarra;1462 Reino de Navarra;1474 Reino de Navarra
Brindisi 17.94 40.63|1450 Reino de Nápoles (dinastia de Aragão);1462 Reino de Nápoles (dinastia de Aragão);1474 Reino de Nápoles (dinastia de Aragão)
Patna 85.14 25.59|1450 Sultanato de Jaunpur (Sharqi);1462 Sultanato de Jaunpur (Sharqi);1474 Sultanato de Jaunpur (Sharqi)
Guwahati 91.74 26.14|1450 Reino de Kamata (Khen);1462 Reino de Kamata (Khen);1474 Reino de Kamata (Khen)
Kharkiv 36.23 49.99|1450 Grão-Ducado da Lituânia;1462 Grão-Ducado da Lituânia;1474 Grão-Ducado da Lituânia
Mortara 8.74 45.25|1450 Ducado de Milão (Sforza);1462 Ducado de Milão (Sforza);1474 Ducado de Milão (Sforza)
Alessandria 8.61 44.91|1450 Ducado de Milão (Sforza);1462 Ducado de Milão (Sforza);1474 Ducado de Milão (Sforza)
Novara 8.62 45.45|1450 Ducado de Milão (Sforza);1462 Ducado de Milão (Sforza);1474 Ducado de Milão (Sforza)
Vigevano 8.86 45.32|1450 Ducado de Milão (Sforza);1462 Ducado de Milão (Sforza);1474 Ducado de Milão (Sforza)
Cooch_Behar 89.45 26.32|1450 Reino de Kamata (Khen);1462 Reino de Kamata (Khen);1474 Reino de Kamata (Khen)
Sondrio 9.87 46.17|1450 Ducado de Milão (Sforza);1462 Ducado de Milão (Sforza);1474 Ducado de Milão (Sforza)
Hyderabad 78.47 17.38|1450 Sultanato Bahmânida;1462 Sultanato Bahmânida;1474 Sultanato Bahmânida
Hyderabad_Decão 78.47 17.38|1450 Sultanato Bahmânida;1462 Sultanato Bahmânida;1474 Sultanato Bahmânida
Bari 16.87 41.1|1450 Reino de Nápoles (dinastia de Aragão);1462 Reino de Nápoles (dinastia de Aragão);1474 Reino de Nápoles (dinastia de Aragão)
La_Valletta 14.43 35.89|1450 Coroa de Aragão;1462 Coroa de Aragão;1474 Coroa de Aragão
Weimar 11.33 50.98|1450 Landgraviato da Turíngia (Guilherme III);1462 Landgraviato da Turíngia (Guilherme III);1474 Landgraviato da Turíngia (Guilherme III)
Dhaka 90.41 23.81|1450 Sultanato de Bengala (dinastia Ilyas Sha;1462 Sultanato de Bengala (dinastia Ilyas Sha;1474 Sultanato de Bengala (dinastia Ilyas Sha
Dhaka_Gaur 88.14 25.0|1450 Sultanato de Bengala (dinastia Ilyas Sha;1462 Sultanato de Bengala (dinastia Ilyas Sha;1474 Sultanato de Bengala (dinastia Ilyas Sha
Daca 90.41 23.81|1450 Sultanato de Bengala (dinastia Ilyas Sha;1462 Sultanato de Bengala (dinastia Ilyas Sha;1474 Sultanato de Bengala (dinastia Ilyas Sha
Hooghly 88.39 22.9|1450 Sultanato de Bengala (dinastia Ilyas Sha;1462 Sultanato de Bengala (dinastia Ilyas Sha;1474 Sultanato de Bengala (dinastia Ilyas Sha
Prome 95.22 18.82|1450 Reino de Ava;1462 Reino de Ava;1474 Reino de Ava
Murshidabad 88.27 24.18|1450 Sultanato de Bengala (dinastia Ilyas Sha;1462 Sultanato de Bengala (dinastia Ilyas Sha;1474 Sultanato de Bengala (dinastia Ilyas Sha
Midnapore 87.32 22.42|1450 Sultanato de Bengala (dinastia Ilyas Sha;1462 Sultanato de Bengala (dinastia Ilyas Sha;1474 Sultanato de Bengala (dinastia Ilyas Sha
Altenburg 12.43 50.99|1450 Landgraviato da Turíngia (Guilherme III);1462 Landgraviato da Turíngia (Guilherme III);1474 Landgraviato da Turíngia (Guilherme III)
Gota 10.7 50.95|1450 Landgraviato da Turíngia (Guilherme III);1462 Landgraviato da Turíngia (Guilherme III);1474 Landgraviato da Turíngia (Guilherme III)
Farrukhabad 79.58 27.40|1450 Sultanato de Jaunpur (Sharqi);1462 Sultanato de Jaunpur (Sharqi);1474 Sultanato de Jaunpur (Sharqi)
Lucknow 80.95 26.85|1450 Sultanato de Jaunpur (Sharqi);1462 Sultanato de Jaunpur (Sharqi);1474 Sultanato de Jaunpur (Sharqi)
Benares 82.97 25.32|1450 Sultanato de Jaunpur (Sharqi);1462 Sultanato de Jaunpur (Sharqi);1474 Sultanato de Jaunpur (Sharqi)
Varanasi 83.0 25.32|1450 Sultanato de Jaunpur (Sharqi);1462 Sultanato de Jaunpur (Sharqi);1474 Sultanato de Jaunpur (Sharqi)
Dorogobuzh 33.3 54.91|1450 Grão-Ducado da Lituânia;1462 Grão-Ducado da Lituânia;1474 Grão-Ducado da Lituânia
Starodub 32.77 52.59|1450 Grão-Ducado da Lituânia;1462 Grão-Ducado da Lituânia;1474 Grão-Ducado da Lituânia
Baturyn 32.88 51.34|1450 Grão-Ducado da Lituânia;1462 Grão-Ducado da Lituânia;1474 Grão-Ducado da Lituânia
Hlukhiv 33.91 51.68|1450 Grão-Ducado da Lituânia;1462 Grão-Ducado da Lituânia;1474 Grão-Ducado da Lituânia
São_Petersburgo 30.35 59.93|1450 República de Novgorod;1462 República de Novgorod;1474 República de Novgorod
Freiburg 7.85 48.0|1450 Tirol e Áustria Anterior (Sigismundo);1462 Tirol e Áustria Anterior (Sigismundo);1474 Tirol e Áustria Anterior (Sigismundo)
Merano 11.16 46.67|1450 Tirol e Áustria Anterior (Sigismundo);1462 Tirol e Áustria Anterior (Sigismundo);1474 Tirol e Áustria Anterior (Sigismundo)
Ahmadnagar 74.74 19.1|1450 Sultanato Bahmânida;1462 Sultanato Bahmânida;1474 Sultanato Bahmânida
Kuwait 47.98 29.37|1450 Costa do Cuaite (tribos árabes);1462 Costa do Cuaite (tribos árabes);1474 Costa do Cuaite (tribos árabes)
Port_of_Spain -61.51 10.65|1450 Povos indígenas;1462 Povos indígenas;1474 Povos indígenas
Daulatabad 75.21 19.94|1450 Sultanato Bahmânida;1462 Sultanato Bahmânida;1474 Sultanato Bahmânida
Cirebon 108.56 -6.71|1450 Reino da Sunda (Pajajaran);1462 Reino da Sunda (Pajajaran);1474 Reino da Sunda (Pajajaran)
Port-de-Paix -72.83 19.92|1450 Hispaniola (cacicados taínos);1462 Hispaniola (cacicados taínos);1474 Hispaniola (cacicados taínos)
Cap-Haïtien -72.2 19.76|1450 Hispaniola (cacicados taínos);1462 Hispaniola (cacicados taínos);1474 Hispaniola (cacicados taínos)
Porto_Príncipe -72.34 18.54|1450 Hispaniola (cacicados taínos);1462 Hispaniola (cacicados taínos);1474 Hispaniola (cacicados taínos)
Pune 73.86 18.52|1450 Sultanato Bahmânida;1462 Sultanato Bahmânida;1474 Sultanato Bahmânida
Nashik 73.79 20.0|1450 Sultanato Bahmânida;1462 Sultanato Bahmânida;1474 Sultanato Bahmânida
Raigad 73.44 18.23|1450 Sultanato Bahmânida;1462 Sultanato Bahmânida;1474 Sultanato Bahmânida
Porto_Longone 10.4 42.77|1450 Coroa de Aragão;1462 Coroa de Aragão;1474 Coroa de Aragão
Golmud 94.9 36.4|1450 Kokonor (tibetanos e mongóis locais);1462 Kokonor (tibetanos e mongóis locais);1474 Kokonor (tibetanos e mongóis locais)
Lefkada 20.7 38.75|1450 Condado Palatino de Cefalônia e Zacinto ;1462 Condado Palatino de Cefalônia e Zacinto ;1474 Condado Palatino de Cefalônia e Zacinto 
Urga 106.9 47.92|1450 Yuan do Norte (mongóis do norte);1462 Yuan do Norte (mongóis do norte);1474 Yuan do Norte (mongóis do norte)
Madri -3.7 40.42|1450 Coroa de Castela;1462 Coroa de Castela;1474 Coroa de Castela
Lêucade 20.7 38.83|1450 Condado Palatino de Cefalônia e Zacinto ;1462 Condado Palatino de Cefalônia e Zacinto ;1474 Condado Palatino de Cefalônia e Zacinto 
Cagliari 9.11 39.22|1450 Coroa de Aragão;1462 Coroa de Aragão;1474 Coroa de Aragão
Mahón 4.26 39.88|1450 Coroa de Aragão;1462 Coroa de Aragão;1474 Coroa de Aragão
Sassari 8.56 40.73|1450 Coroa de Aragão;1462 Coroa de Aragão;1474 Coroa de Aragão
Orbetello 11.21 42.46|1450 Coroa de Aragão;1462 Coroa de Aragão;1474 Coroa de Aragão
Imotski 17.21 43.45|1450 Reino da Hungria;1462 Reino da Hungria;1474 Reino da Hungria
San_Sebastián -1.98 43.32|1450 Coroa de Castela;1462 Coroa de Castela;1474 Coroa de Castela
Sambalpur 83.97 21.47|1450 Reino de Patna (chauhans);1462 Reino de Patna (chauhans);1474 Reino de Patna (chauhans)
Balangir 83.49 20.72|1450 Reino de Patna (chauhans);1462 Reino de Patna (chauhans);1474 Reino de Patna (chauhans)
Nsawam -0.35 5.81|1450 Acãs de Akwamu (chefias);1462 Acãs de Akwamu (chefias);1474 Acãs de Akwamu (chefias)
Nagpur 79.09 21.15|1450 Chefias gonds de Deogarh;1462 Chefias gonds de Deogarh;1474 Chefias gonds de Deogarh
Katmandu 85.32 27.71|1450 Reino Malla (Yaksha Malla);1462 Reino Malla (Yaksha Malla);1474 Reino Malla (Yaksha Malla)
Kherson 32.61 46.64|1450 Campos Selvagens (estepe);1462 Campos Selvagens (estepe);1474 Campos Selvagens (estepe)
Santo_Domingo -69.9 18.48|1450 Hispaniola (cacicados taínos);1462 Hispaniola (cacicados taínos);1474 Hispaniola (cacicados taínos)
Varsóvia 21.01 52.23|1450 Ducado da Mas;1462 Ducado da Mas;1474 Ducado da Mas
Durazzo 19.46 41.33|1450 República de Ven;1462 República de Ven;1474 República de Ven
Parma 10.33 44.8|1450 Ducado de Milão;1462 Ducado de Milão;1474 Ducado de Milão
Pádua 11.88 45.41|1450 República de Ven;1462 República de Ven;1474 República de Ven
Faenza 11.88 44.29|1450 Faenza;1462 Faenza;1474 Faenza
Ravena 12.2 44.42|1450 República de Ven;1462 República de Ven;1474 República de Ven
Bolonha 11.34 44.49|1450 Bolonha;1462 Bolonha;1474 Bolonha
Módena 10.93 44.65|1450 Ducado de;1462 Ducado de;1474 Ducado de
Pamplona -1.64 42.81|1450 Reino de Nav;1462 Reino de Nav;1474 Reino de Nav
Tournai 3.39 50.61|1450 Reino da França;1462 Reino da França;1474 Reino da França
Groninga 6.57 53.22|1450 Groninga e;1462 Groninga e;1474 Groninga e
Utrecht 5.12 52.09|1450 Principado-Bispado de Utr;1462 Principado-Bispado de Utr;1474 Principado-Bispado de Utr
Basileia 7.59 47.55|1450 Cidade Livre;1462 Cidade Livre;1474 Cidade Livre
Lugano 8.95 46.01|1450 Ducado de Milão;1462 Ducado de Milão;1474 Ducado de Milão
Landshut 12.15 48.54|1450 Ducado da Baviera-Lan;1462 Ducado da Baviera-Lan;1474 Ducado da Baviera-Lan
Munique 11.58 48.14|1450 Ducado da Baviera-Mun;1462 Ducado da Baviera-Mun;1474 Ducado da Baviera-Mun
Kufstein 12.17 47.58|1450 Ducado da Baviera-Lan;1462 Ducado da Baviera-Lan;1474 Ducado da Baviera-Lan
Cleves 6.14 51.79|1450 Ducado de Cle;1462 Ducado de Cle;1474 Ducado de Cle
Düsseldorf 6.78 51.23|1450 Ducados de Jülich e;1462 Ducados de Jülich e;1474 Ducados de Jülich e
Marrakech -7.99 31.63|1450 Emirado de Mar;1462 Emirado de Mar;1474 Emirado de Mar
Orã -0.64 35.7|1450 Reino Zia;1462 Reino Zia;1474 Reino Zia
Bugia 5.07 36.75|1450 Reino Haf;1462 Reino Haf;1474 Reino Haf
Argel 3.02 36.72|1450 Argel (Tha;1462 Argel (Tha;1474 Argel (Tha
Tlemcen -1.31 34.88|1450 Reino Zia;1462 Reino Zia;1474 Reino Zia
Constantina 6.61 36.36|1450 Reino Haf;1462 Reino Haf;1474 Reino Haf
Túnis 10.1 36.78|1450 Reino Haf;1462 Reino Haf;1474 Reino Haf
Meca 39.83 21.42|1450 Xerifado de Meca (vas;1462 Xerifado de Meca (vas;1474 Xerifado de Meca (vas
Maraş 36.93 37.58|1450 Beilhique de Dul;1462 Beilhique de Dul;1474 Beilhique de Dul
Adana 35.32 37.0|1450 Beilhique de Ram;1462 Beilhique de Ram;1474 Beilhique de Ram
Diyarbakır 40.24 37.91|1450 Confederação Aq;1462 Confederação Aq;1474 Confederação Aq
Sari 53.06 36.57|1450 Principados do Cás;1462 Principados do Cás;1474 Principados do Cás
Turfan 89.18 42.95|1450 Mogulistão;1462 Mogulistão;1474 Mogulistão
Astracã 48.03 46.35|1450 Grande Horda;1462 Grande Horda;1474 Grande Horda
Gwalior 78.18 26.22|1450 Reino de Gwa;1462 Reino de Gwa;1474 Reino de Gwa
Chanderi 78.14 24.71|1450 Sultanato de Mal;1462 Sultanato de Mal;1474 Sultanato de Mal
Mandu 75.4 22.36|1450 Sultanato de Mal;1462 Sultanato de Mal;1474 Sultanato de Mal
Thatta 67.92 24.75|1450 Sind (dinastia Sam;1462 Sind (dinastia Sam;1474 Sind (dinastia Sam
Golconda 78.4 17.38|1450 Sultanato Bah;1462 Sultanato Bah;1474 Sultanato Bah
Sadiya 95.67 27.83|1450 Reino Chu;1462 Reino Chu;1474 Reino Chu
Kalutara 79.96 6.58|1450 Reino de Kotte;1462 Reino de Kotte;1474 Reino de Kotte
Ratnapura 80.4 6.68|1450 Reino de Kotte;1462 Reino de Kotte;1474 Reino de Kotte
Toungoo 96.43 18.94|1450 Reino de Ava;1462 Reino de Ava;1474 Reino de Ava
Pegu 96.48 17.34|1450 Reino de Han;1462 Reino de Han;1474 Reino de Han
Malaca 102.25 2.2|1450 Sultanato de Mal;1462 Sultanato de Mal;1474 Sultanato de Mal
Johor Bahru 103.74 1.5|1450 Sultanato de Mal;1462 Sultanato de Mal;1474 Sultanato de Mal
Pasai 97.15 5.1|1450 Reinos do nor;1462 Reinos do nor;1474 Reinos do nor
Hanói 105.85 21.03|1450 Đại Việt (dinastia Lê);1462 Đại Việt (dinastia Lê);1474 Đại Việt (dinastia Lê)
Muscat 58.55 23.55|1450 Reino de Orm;1462 Reino de Orm;1474 Reino de Orm
Manama 50.55 26.15|1450 Bahrein (Sul;1462 Bahrein (Sul;1474 Bahrein (Sul
Saná 44.2 15.35|1450 Imamato;1462 Imamato;1474 Imamato
Soba 32.68 15.52|1450 Reino de Aló;1462 Reino de Aló;1474 Reino de Aló
Tenochtitlan -99.13 19.43|1450 Império Ast;1462 Império Ast;1474 Império Ast
Tzintzuntzan -101.58 19.63|1450 Reino Pur;1462 Reino Pur;1474 Reino Pur
Mérida (T'hó) -89.62 20.97|1450 Chakán;1462 Chakán;1474 Chakán
Chichén -88.57 20.68|1450 Cupul;1462 Cupul;1474 Cupul
Chetumal -88.3 18.5|1450 Chetumal;1462 Chetumal;1474 Chetumal
Quito -78.51 -0.22|1450 Império Inca;1462 Império Inca;1474 Império Inca
Lima -77.03 -12.05|1450 Império Inca;1462 Império Inca;1474 Império Inca
Camerino 13.07 43.14|1450 Senhorio de Camerino;1462 Senhorio de Camerino;1474 Senhorio de Camerino
Baçorá 47.78 30.51|1450 Emirado de Baç;1462 Emirado de Baç;1474 Emirado de Baç
Raigama 80.1 6.7|1450 Reino de Kotte;1462 Reino de Kotte;1474 Reino de Kotte
Marraquexe -7.99 31.63|1450 Emirado de Marraquexe (Hintata);1462 Emirado de Marraquexe (Hintata);1474 Emirado de Marraquexe (Hintata)
Cidade_do_México -99.13 19.43|1450 Império Asteca;1462 Império Asteca;1474 Império Asteca
Guatemala -90.73 14.56|1450 América Central (estados maias e outros ;1462 América Central (estados maias e outros ;1474 América Central (estados maias e outros 
Santa_Marta -74.2 11.23|1450 Kogui/Kaggabba;1462 Kogui/Kaggabba;1474 Kogui/Kaggabba
Panamá -79.52 8.98|1450 Povos indígenas;1462 Povos indígenas;1474 Povos indígenas
Taungu 96.43 18.94|1450 Reino de Ava;1462 Reino de Ava;1474 Reino de Ava
Agadir -9.55 30.42|1450 Chefias do Sus;1462 Chefias do Sus;1474 Chefias do Sus
Sana 44.21 15.35|1450 Imamato zaidita do Iêmen;1462 Imamato zaidita do Iêmen;1474 Imamato zaidita do Iêmen
Providência -81.37 13.35|1450 Muíscas e outros povos indígenas;1462 Muíscas e outros povos indígenas;1474 Muíscas e outros povos indígenas
Siak 102.05 0.8|1450 Sultanato de Malaca;1462 Sultanato de Malaca;1474 Sultanato de Malaca
Orenburg 55.1 51.77|1450 Grande Horda Nogai;1462 Grande Horda Nogai;1474 Grande Horda Nogai
Kuala_Selangor 101.28 3.33|1450 Sultanato de Malaca;1462 Sultanato de Malaca;1474 Sultanato de Malaca
Roatán -86.53 16.33|1450 América Central (estados maias e outros ;1462 América Central (estados maias e outros ;1474 América Central (estados maias e outros 
Bejaia 5.07 36.75|1450 Reino Haféssida de Túnis;1462 Reino Haféssida de Túnis;1474 Reino Haféssida de Túnis
Galle 80.22 6.06|1450 Reino de Kotte;1462 Reino de Kotte;1474 Reino de Kotte
Hyderabad-Sind 68.37 25.39|1450 Sind (dinastia Samma);1462 Sind (dinastia Samma);1474 Sind (dinastia Samma)
Ormuz 56.46 27.09|1450 Reino de Ormuz;1462 Reino de Ormuz;1474 Reino de Ormuz
Mossuril 40.6 -14.95|1450 Povos bantos;1462 Povos bantos;1474 Povos bantos
Marraquexe_45 -7.99 31.63|1450 Emirado de Marraquexe (Hintata);1462 Emirado de Marraquexe (Hintata);1474 Emirado de Marraquexe (Hintata)
Sulzbach 11.75 49.5|1450 Ducado da Baviera-Landshut;1462 Ducado da Baviera-Landshut;1474 Ducado da Baviera-Landshut
Elista 44.27 46.31|1450 Grande Horda;1462 Grande Horda;1474 Grande Horda
Mascate 58.55 23.6|1450 Reino de Ormuz;1462 Reino de Ormuz;1474 Reino de Ormuz
Kingston_Jamaica -76.8 18.02|1450 Jamaica (taínos);1462 Jamaica (taínos);1474 Jamaica (taínos)
Skradin 15.93 43.82|1450 Reino da Hungria;1462 Reino da Hungria;1474 Reino da Hungria
Neuburg 11.18 48.73|1450 Ducado da Baviera-Landshut;1462 Ducado da Baviera-Landshut;1474 Ducado da Baviera-Landshut
Cochim 76.26 9.95|1450 Reino de Cochim;1462 Reino de Cochim;1474 Reino de Cochim
Quilon 76.6 8.9|1450 Principados do centro do Kerala (Kayamku;1462 Principados do centro do Kerala (Kayamku;1474 Principados do centro do Kerala (Kayamku
Pungo_Andongo 15.58 -9.67|1450 Povos bantos;1462 Povos bantos;1474 Povos bantos
São_Tomé_de_Meliapor 80.25 13.02|1450 Império de Vijayanagara;1462 Império de Vijayanagara;1474 Império de Vijayanagara
Nojpetén -89.89 16.93|1450 América Central (estados maias e outros ;1462 América Central (estados maias e outros ;1474 América Central (estados maias e outros 
Machilipatnam 81.14 16.19|1450 Reino de Orissa (Gajapati);1462 Reino de Orissa (Gajapati);1474 Reino de Orissa (Gajapati)
Rasht 49.58 37.28|1450 Principados do Cáspio (Gilan e Mazandara;1462 Principados do Cáspio (Gilan e Mazandara;1474 Principados do Cáspio (Gilan e Mazandara
Ouidah 2.09 6.4|1450 Chefias huedás (Savi);1462 Chefias huedás (Savi);1474 Chefias huedás (Savi)
Tiberíades 35.53 32.79|1450 Sultanato Mameluco;1462 Sultanato Mameluco;1474 Sultanato Mameluco
Acre 35.08 32.93|1450 Sultanato Mameluco;1462 Sultanato Mameluco;1474 Sultanato Mameluco
Haifa 34.99 32.82|1450 Sultanato Mameluco;1462 Sultanato Mameluco;1474 Sultanato Mameluco
Girga 31.89 26.34|1450 Sultanato Mameluco;1462 Sultanato Mameluco;1474 Sultanato Mameluco
Mulhouse 7.34 47.75|1450 Cidade Livre Imperial de Mulhouse;1462 Cidade Livre Imperial de Mulhouse;1474 Cidade Livre Imperial de Mulhouse
El_Jadida -8.5 33.25|1450 Emirado de Marraquexe (Hintata);1462 Emirado de Marraquexe (Hintata);1474 Emirado de Marraquexe (Hintata)
Sennar 33.57 13.55|1450 Reino de Alódia (Soba);1462 Reino de Alódia (Soba);1474 Reino de Alódia (Soba)
El_Obeid 30.22 13.18|1450 Reino de Alódia (Soba);1462 Reino de Alódia (Soba);1474 Reino de Alódia (Soba)
Bratislava 17.11 48.15|1450 Reino da Hun;1462 Reino da Hun;1474 Reino da Hun
Cluj 23.6 46.77|1450 Reino da Hun;1462 Reino da Hun;1474 Reino da Hun
Zagreb 15.98 45.81|1450 Reino da Hun;1462 Reino da Hun;1474 Reino da Hun
Bender 29.48 46.83|1450 Principado da Mol;1462 Principado da Mol;1474 Principado da Mol
Náuplia 22.8 37.57|1450 República de Ven;1462 República de Ven;1474 República de Ven
Naxos 25.45 37.07|1450 Ducado de Naxos;1462 Ducado de Naxos;1474 Ducado de Naxos
Florença 11.26 43.77|1450 República de Flo;1462 República de Flo;1474 República de Flo
Casale 8.45 45.13|1450 Marquesado de Mon;1462 Marquesado de Mon;1474 Marquesado de Mon
Mântua 10.79 45.16|1450 Marquesado de Mân;1462 Marquesado de Mân;1474 Marquesado de Mân
Chambéry 5.92 45.57|1450 Ducado de Sab;1462 Ducado de Sab;1474 Ducado de Sab
Lausanne 6.63 46.52|1450 Principado-Bispado de Lau;1462 Principado-Bispado de Lau;1474 Principado-Bispado de Lau
Genebra 6.14 46.2|1450 Principado-Bispado de Gen;1462 Principado-Bispado de Gen;1474 Principado-Bispado de Gen
Nantes -1.55 47.22|1450 Ducado da Bre;1462 Ducado da Bre;1474 Ducado da Bre
Constança 9.18 47.685|1450 Cidade Livre Imperial de Con;1462 Cidade Livre Imperial de Con;1474 Cidade Livre Imperial de Con
Dublin -6.26 53.35|1450 Senhorio da Irl;1462 Senhorio da Irl;1474 Senhorio da Irl
Shamakhi 48.64 40.63|1450 Xirvan;1462 Xirvan;1474 Xirvan
Multan 71.47 30.2|1450 Sultanato de Mul;1462 Sultanato de Mul;1474 Sultanato de Mul
Gaur 88.13 24.87|1450 Sultanato de Bengala;1462 Sultanato de Bengala;1474 Sultanato de Bengala
Hampi 76.46 15.34|1450 Império de Vij;1462 Império de Vij;1474 Império de Vij
Ava 95.98 21.86|1450 Reino de Ava;1462 Reino de Ava;1474 Reino de Ava
Montevidéu -56.1 -34.7|1450 Charruas;1462 Charruas;1474 Charruas
Corrientes -58.7 -27.6|1450 Charruas;1462 Charruas;1474 Charruas
Salto -57.5 -31.4|1450 Charruas;1462 Charruas;1474 Charruas
Pinerolo 7.33 44.88|1450 Ducado de Saboia;1462 Ducado de Saboia;1474 Ducado de Saboia
Gex 6.06 46.33|1450 Ducado de Saboia;1462 Ducado de Saboia;1474 Ducado de Saboia
Thonon 6.48 46.37|1450 Ducado de Saboia;1462 Ducado de Saboia;1474 Ducado de Saboia
Szigetvár 17.8 46.05|1450 Reino da Hungria;1462 Reino da Hungria;1474 Reino da Hungria
Bago 96.48 17.34|1450 Reino de Hanthawaddy (Pegu);1462 Reino de Hanthawaddy (Pegu);1474 Reino de Hanthawaddy (Pegu)
La_Goleta 10.305 36.818|1450 Reino Haféssida de Túnis;1462 Reino Haféssida de Túnis;1474 Reino Haféssida de Túnis
Vilcabamba -73.2 -12.9|1450 Império Inca;1462 Império Inca;1474 Império Inca
Salvador -38.5 -12.97|1450 Povos indígenas;1462 Povos indígenas;1474 Povos indígenas
Bourg 5.23 46.2|1450 Ducado de Saboia;1462 Ducado de Saboia;1474 Ducado de Saboia
Fiľakovo 19.82 48.27|1450 Reino da Hungria;1462 Reino da Hungria;1474 Reino da Hungria
Bourg-en-Bresse 5.23 46.2|1450 Ducado de Saboia;1462 Ducado de Saboia;1474 Ducado de Saboia
Brașov 25.6 45.65|1450 Reino da Hungria;1462 Reino da Hungria;1474 Reino da Hungria
Yangon 96.15 16.8|1450 Reino de Hanthawaddy (Pegu);1462 Reino de Hanthawaddy (Pegu);1474 Reino de Hanthawaddy (Pegu)
Lučenec_Sul 19.66 48.2|1450 Reino da Hungria;1462 Reino da Hungria;1474 Reino da Hungria
Košice 21.26 48.72|1450 Reino da Hungria;1462 Reino da Hungria;1474 Reino da Hungria
Palmares -36.05 -9.17|1450 Povos indígenas;1462 Povos indígenas;1474 Povos indígenas
Jacarta 106.83 -6.18|1450 Reino da Sunda (Pajajaran);1462 Reino da Sunda (Pajajaran);1474 Reino da Sunda (Pajajaran)
Karlsruhe 8.4 49.01|1450 Margraviato de Baden;1462 Margraviato de Baden;1474 Margraviato de Baden
Kassa_Košice 21.26 48.72|1450 Reino da Hungria;1462 Reino da Hungria;1474 Reino da Hungria
Satu_Mare 22.88 47.79|1450 Reino da Hungria;1462 Reino da Hungria;1474 Reino da Hungria
Fenestrelle 7.05 45.04|1450 Ducado de Saboia;1462 Ducado de Saboia;1474 Ducado de Saboia
Lugoj 21.9 45.69|1450 Reino da Hungria;1462 Reino da Hungria;1474 Reino da Hungria
Debrecen 21.63 47.53|1450 Reino da Hungria;1462 Reino da Hungria;1474 Reino da Hungria
Bahawalpur 71.68 29.4|1450 Sultanato de Multan (Langah);1462 Sultanato de Multan (Langah);1474 Sultanato de Multan (Langah)
Ujjain 75.77 23.18|1450 Sultanato de Malwa;1462 Sultanato de Malwa;1474 Sultanato de Malwa
Serang 106.15 -6.15|1450 Reino da Sunda (Pajajaran);1462 Reino da Sunda (Pajajaran);1474 Reino da Sunda (Pajajaran)
Nagykanizsa 16.99 46.45|1450 Reino da Hungria;1462 Reino da Hungria;1474 Reino da Hungria
Vác 19.13 47.78|1450 Reino da Hungria;1462 Reino da Hungria;1474 Reino da Hungria
Şamaxı 48.64 40.63|1450 Xirvan (xirvanxás);1462 Xirvan (xirvanxás);1474 Xirvan (xirvanxás)
Rastatt 8.2 48.86|1450 Margraviato de Baden;1462 Margraviato de Baden;1474 Margraviato de Baden
Cao_Bằng 106.26 22.67|1450 Đại Việt (dinastia Lê);1462 Đại Việt (dinastia Lê);1474 Đại Việt (dinastia Lê)
Hue 107.59 16.46|1450 Đại Việt (dinastia Lê);1462 Đại Việt (dinastia Lê);1474 Đại Việt (dinastia Lê)
Kinsale -8.52 51.71|1450 Senhorio da Irlanda (Inglaterra);1462 Senhorio da Irlanda (Inglaterra);1474 Senhorio da Irlanda (Inglaterra)
Nijni_Novgorod 44.0 56.33|1450 Grão-Principado de Moscou;1462 Grão-Principado de Moscou;1474 Grão-Principado de Moscou
Budapeste_46 19.04 47.5|1450 Reino da Hungria;1462 Reino da Hungria;1474 Reino da Hungria
Székesfehérvár 18.41 47.19|1450 Reino da Hungria;1462 Reino da Hungria;1474 Reino da Hungria
Recife -34.93 -8.06|1450 Povos indígenas;1462 Povos indígenas;1474 Povos indígenas
Stralsund 13.08 54.31|1450 Ducado da Pomerânia;1462 Ducado da Pomerânia;1474 Ducado da Pomerânia
Szczecin 14.55 53.43|1450 Ducado da Pomerânia;1462 Ducado da Pomerânia;1474 Ducado da Pomerânia
Kołobrzeg 15.6 54.15|1450 Ducado da Pomerânia;1462 Ducado da Pomerânia;1474 Ducado da Pomerânia
Lębork 17.75 54.54|1450 Ducado da Pomerânia;1462 Ducado da Pomerânia;1474 Ducado da Pomerânia
Gryfino_leste 14.6 53.25|1450 Ducado da Pomerânia;1462 Ducado da Pomerânia;1474 Ducado da Pomerânia
Sedan 4.94 49.7|1450 Senhorio de Sedan;1462 Senhorio de Sedan;1474 Senhorio de Sedan
Limerick -8.6 52.65|1450 Senhorio da Irlanda (Inglaterra);1462 Senhorio da Irlanda (Inglaterra);1474 Senhorio da Irlanda (Inglaterra)
Galway -8.95 53.3|1450 Senhorio da Irlanda (Inglaterra);1462 Senhorio da Irlanda (Inglaterra);1474 Senhorio da Irlanda (Inglaterra)
Belize -88.2 17.5|1450 Dzuluinicob (província maia);1462 Dzuluinicob (província maia);1474 Dzuluinicob (província maia)
Budapeste_45 19.04 47.5|1450 Reino da Hungria;1462 Reino da Hungria;1474 Reino da Hungria
Bratislava_45 17.11 48.17|1450 Reino da Hungria;1462 Reino da Hungria;1474 Reino da Hungria
Nagapattinam 79.83 10.77|1450 Império de Vijayanagara;1462 Império de Vijayanagara;1474 Império de Vijayanagara
Philippeville 4.54 50.2|1450 Principado-Bispado de Liège;1462 Principado-Bispado de Liège;1474 Principado-Bispado de Liège
Mariembourg 4.52 50.1|1450 Principado-Bispado de Liège;1462 Principado-Bispado de Liège;1474 Principado-Bispado de Liège
Budapeste 19.04 47.5|1450 Reino da Hungria;1462 Reino da Hungria;1474 Reino da Hungria
Komárno 18.13 47.76|1450 Reino da Hungria;1462 Reino da Hungria;1474 Reino da Hungria
Mumbai 72.88 19.07|1450 Sultanato de Guzerate;1462 Sultanato de Guzerate;1474 Sultanato de Guzerate
Padang 100.4 -0.93|1450 Reino de Pagaruyung (Minangkabau);1462 Reino de Pagaruyung (Minangkabau);1474 Reino de Pagaruyung (Minangkabau)
Colônia_do_Sacramento -57.75 -34.42|1450 Charruas, chanás e guaranis;1462 Charruas, chanás e guaranis;1474 Charruas, chanás e guaranis
Bratislava_44 17.11 48.15|1450 Reino da Hungria;1462 Reino da Hungria;1474 Reino da Hungria
Neuchâtel 6.93 47.0|1450 Condado de Neuchâtel;1462 Condado de Neuchâtel;1474 Condado de Neuchâtel
Caracas -66.9 10.48|1450 Povos indígenas;1462 Povos indígenas;1474 Povos indígenas
Rosário -60.65 -32.95|1450 Puelmapu (mapuches, ranqueles e tehuelch;1462 Puelmapu (mapuches, ranqueles e tehuelch;1474 Puelmapu (mapuches, ranqueles e tehuelch
Brod 18.0 45.1|1450 Reino da Hungria;1462 Reino da Hungria;1474 Reino da Hungria
Thane 72.97 19.2|1450 Sultanato de Guzerate;1462 Sultanato de Guzerate;1474 Sultanato de Guzerate
Bassein 72.83 19.37|1450 Sultanato de Guzerate;1462 Sultanato de Guzerate;1474 Sultanato de Guzerate
Santo_Ângelo -54.26 -28.3|1450 Charruas, chanás e guaranis;1462 Charruas, chanás e guaranis;1474 Charruas, chanás e guaranis
Rivera -55.55 -30.9|1450 Charruas, chanás e guaranis;1462 Charruas, chanás e guaranis;1474 Charruas, chanás e guaranis
Masoller -55.19 -31.16|1450 Charruas, chanás e guaranis;1462 Charruas, chanás e guaranis;1474 Charruas, chanás e guaranis
Encarnação -55.87 -27.3|1450 Mbya;1462 Mbya;1474 Mbya
Gondar 37.46 12.6|1450 Abissínia;1462 Abissínia;1474 Abissínia
Quelimane 36.89 -17.88|1450 Povos bantos;1462 Povos bantos;1474 Povos bantos
Antananarivo 47.52 -18.91|1450 Chefias merinas;1462 Chefias merinas;1474 Chefias merinas
La_Paz -68.15 -16.5|1450 Império Inca;1462 Império Inca;1474 Império Inca
Tartu 26.72 58.38|1450 Bispado de Dor;1462 Bispado de Dor;1474 Bispado de Dor
Cēsis 25.27 57.31|1450 Livônia (Ordem;1462 Livônia (Ordem;1474 Livônia (Ordem
Riga 24.11 56.95|1450 Livônia (Ordem/Arcebispado de Riga;1462 Livônia (Ordem/Arcebispado de Riga;1474 Livônia (Ordem/Arcebispado de Riga
Tallinn 24.75 59.44|1450 Livônia (Ordem;1462 Livônia (Ordem;1474 Livônia (Ordem
Kuressaare 22.49 58.25|1450 Bispado de Ösel;1462 Bispado de Ösel;1474 Bispado de Ösel
Jelgava 23.72 56.65|1450 Livônia (Ordem;1462 Livônia (Ordem;1474 Livônia (Ordem
Vilnius 25.28 54.69|1450 Grão-Ducado da Lit;1462 Grão-Ducado da Lit;1474 Grão-Ducado da Lit
Cracóvia 19.94 50.06|1450 Reino da Pol;1462 Reino da Pol;1474 Reino da Pol
Lviv 24.03 49.84|1450 Reino da Pol;1462 Reino da Pol;1474 Reino da Pol
Polotsk 28.79 55.49|1450 Grão-Ducado da Lit;1462 Grão-Ducado da Lit;1474 Grão-Ducado da Lit
Kazan 49.12 55.79|1450 Canato de Caz;1462 Canato de Caz;1474 Canato de Caz
Ufa 55.97 54.74|1450 Bashk;1462 Bashk;1474 Bashk
Dithmarschen_Heide 9.1 54.2|1450 República de Dith;1462 República de Dith;1474 República de Dith
Kassel 9.48 51.31|1450 Landgraviato de Hesse;1462 Landgraviato de Hesse;1474 Landgraviato de Hesse
Jever 7.9 53.57|1450 Senhorio de Jever;1462 Senhorio de Jever;1474 Senhorio de Jever
Schwerin 11.41 53.63|1450 Ducado de Mecklemburgo;1462 Ducado de Mecklemburgo;1474 Ducado de Mecklemburgo
Metz 6.18 49.12|1450 Bispados de Metz;1462 Bispados de Metz;1474 Bispados de Metz
Calais 1.86 50.95|1450 Pale de Cal;1462 Pale de Cal;1474 Pale de Cal
Siena 11.33 43.32|1450 República de Siena;1462 República de Siena;1474 República de Siena
Montalcino 11.49 43.06|1450 República de Siena;1462 República de Siena;1474 República de Siena
Quios 26.1 38.37|1450 Quios;1462 Quios;1474 Quios
Ulcinj 19.21 41.93|1450 República de Ven;1462 República de Ven;1474 República de Ven
Lisboa -9.14 38.71|1450 Reino de Portugal;1462 Reino de Portugal;1474 Reino de Portugal
Ahmedabad 72.58 23.02|1450 Sultanato de Guz;1462 Sultanato de Guz;1474 Sultanato de Guz
Cuttack 85.88 20.46|1450 Reino de Orissa;1462 Reino de Orissa;1474 Reino de Orissa
Madurai 78.12 9.93|1450 Império de Vij;1462 Império de Vij;1474 Império de Vij
Colombo 79.86 6.93|1450 Reino de Kotte/Ceilão;1462 Reino de Kotte/Ceilão;1474 Reino de Kotte/Ceilão
Kotte 79.9 6.89|1450 Reino de Kotte;1462 Reino de Kotte;1474 Reino de Kotte
Mrauk-U 93.19 20.59|1450 Reino de Mrauk;1462 Reino de Mrauk;1474 Reino de Mrauk
Chiang_Mai 98.98 18.79|1450 Reino de Lan Na;1462 Reino de Lan Na;1474 Reino de Lan Na
Ayutthaya 100.57 14.35|1450 Reino de Ayutthaya (Sião);1462 Reino de Ayutthaya (Sião);1474 Reino de Ayutthaya (Sião)
Vientiane 102.6 17.97|1450 Reino de Lan Xang;1462 Reino de Lan Xang;1474 Reino de Lan Xang
Mombaça 39.60 -3.95|1450 Sultanato de Mom;1462 Sultanato de Mom;1474 Sultanato de Mom
Harar 42.12 9.31|1450 Sultanato de Adal;1462 Sultanato de Adal;1474 Sultanato de Adal
Gao -0.04 16.27|1450 Império Songai;1462 Império Songai;1474 Império Songai
Temuco -72.6 -38.74|1450 Wallmapu;1462 Wallmapu;1474 Wallmapu
Ehrenbreitstein 7.615 50.365|1450 Eleitorado de Tré;1462 Eleitorado de Tré;1474 Eleitorado de Tré
Reval 24.75 59.44|1450 Livônia (Ordem Teutônica);1462 Livônia (Ordem Teutônica);1474 Livônia (Ordem Teutônica)
Põltsamaa 25.97 58.65|1450 Livônia (Ordem Teutônica);1462 Livônia (Ordem Teutônica);1474 Livônia (Ordem Teutônica)
Udaipur 73.71 24.58|1450 Reinos rajputes (Mewar, Marwar, Amber e ;1462 Reinos rajputes (Mewar, Marwar, Amber e ;1474 Reinos rajputes (Mewar, Marwar, Amber e 
Angol -72.7 -37.8|1450 Wallmapu (mapuches independentes);1462 Wallmapu (mapuches independentes);1474 Wallmapu (mapuches independentes)
Viljandi 25.6 58.36|1450 Livônia (Ordem Teutônica);1462 Livônia (Ordem Teutônica);1474 Livônia (Ordem Teutônica)
Pärnu 24.5 58.39|1450 Bispado de Ösel-Wiek;1462 Bispado de Ösel-Wiek;1474 Bispado de Ösel-Wiek
Amboina 128.18 -3.7|1450 Molucas (Ternate, Tidore e outros);1462 Molucas (Ternate, Tidore e outros);1474 Molucas (Ternate, Tidore e outros)
Mergui 98.6 12.44|1450 Reino de Ayutthaya (Sião);1462 Reino de Ayutthaya (Sião);1474 Reino de Ayutthaya (Sião)
Osorno -73.14 -40.57|1450 Wallmapu (mapuches independentes);1462 Wallmapu (mapuches independentes);1474 Wallmapu (mapuches independentes)
Mirandola 11.07 44.89|1450 Condado de Mirandola;1462 Condado de Mirandola;1474 Condado de Mirandola
Savanur 75.33 14.97|1450 Império de Vijayanagara;1462 Império de Vijayanagara;1474 Império de Vijayanagara
Lassa 91.1 29.65|1450 Tibete (Rinpungpa);1462 Tibete (Rinpungpa);1474 Tibete (Rinpungpa)
Gingee 79.42 12.25|1450 Império de Vijayanagara;1462 Império de Vijayanagara;1474 Império de Vijayanagara
Vellore 79.13 12.92|1450 Império de Vijayanagara;1462 Império de Vijayanagara;1474 Império de Vijayanagara
Lhasa 91.1 29.65|1450 Tibete (Rinpungpa);1462 Tibete (Rinpungpa);1474 Tibete (Rinpungpa)
Vinnytsia 28.47 49.23|1450 Grão-Ducado da Lituânia;1462 Grão-Ducado da Lituânia;1474 Grão-Ducado da Lituânia
Kolar 78.13 13.14|1450 Império de Vijayanagara;1462 Império de Vijayanagara;1474 Império de Vijayanagara
Pereiaslav 31.45 50.07|1450 Grão-Ducado da Lituânia;1462 Grão-Ducado da Lituânia;1474 Grão-Ducado da Lituânia
Chyhyryn 32.66 49.08|1450 Grão-Ducado da Lituânia;1462 Grão-Ducado da Lituânia;1474 Grão-Ducado da Lituânia
Bratslav 28.94 48.82|1450 Grão-Ducado da Lituânia;1462 Grão-Ducado da Lituânia;1474 Grão-Ducado da Lituânia
Bila_Tserkva 30.11 49.8|1450 Grão-Ducado da Lituânia;1462 Grão-Ducado da Lituânia;1474 Grão-Ducado da Lituânia
Kyiv 30.52 50.45|1450 Grão-Ducado da Lituânia;1462 Grão-Ducado da Lituânia;1474 Grão-Ducado da Lituânia
Poltava 34.55 49.59|1450 Grão-Ducado da Lituânia;1462 Grão-Ducado da Lituânia;1474 Grão-Ducado da Lituânia
Madras 80.27 13.08|1450 Império de Vijayanagara;1462 Império de Vijayanagara;1474 Império de Vijayanagara
Gurramkonda 78.58 13.78|1450 Império de Vijayanagara;1462 Império de Vijayanagara;1474 Império de Vijayanagara
Kadapa 78.82 14.47|1450 Império de Vijayanagara;1462 Império de Vijayanagara;1474 Império de Vijayanagara
Arcot 79.33 12.9|1450 Império de Vijayanagara;1462 Império de Vijayanagara;1474 Império de Vijayanagara
Mangalore 74.86 12.88|1450 Império de Vijayanagara;1462 Império de Vijayanagara;1474 Império de Vijayanagara
Minsk 27.57 53.9|1450 Grão-Ducado da Lituânia;1462 Grão-Ducado da Lituânia;1474 Grão-Ducado da Lituânia
Thanjavur 79.13 10.79|1450 Império de Vijayanagara;1462 Império de Vijayanagara;1474 Império de Vijayanagara
Hofuf 49.58 25.38|1450 Tribos árabes;1462 Tribos árabes;1474 Tribos árabes
Ramanathapuram 78.83 9.37|1450 Império de Vijayanagara;1462 Império de Vijayanagara;1474 Império de Vijayanagara
Nikopol 34.4 47.57|1450 Campos Selvagens (estepe);1462 Campos Selvagens (estepe);1474 Campos Selvagens (estepe)
Surat 72.83 21.2|1450 Sultanato de Guzerate;1462 Sultanato de Guzerate;1474 Sultanato de Guzerate
Bharuch 72.99 21.7|1450 Sultanato de Guzerate;1462 Sultanato de Guzerate;1474 Sultanato de Guzerate
Savannah -81.09 32.08|1450 Chefias mississipianas (Coosa e outras);1462 Chefias mississipianas (Coosa e outras);1474 Chefias mississipianas (Coosa e outras)
Pensacola -87.2 30.42|1450 None;1462 None;1474 None
Rajpipla 73.5 21.87|1450 Sultanato de Guzerate;1462 Sultanato de Guzerate;1474 Sultanato de Guzerate
Jaipur 75.79 26.91|1450 Reinos rajputes (Mewar, Marwar, Amber e ;1462 Reinos rajputes (Mewar, Marwar, Amber e ;1474 Reinos rajputes (Mewar, Marwar, Amber e 
Tiruchirappalli 78.7 10.8|1450 Império de Vijayanagara;1462 Império de Vijayanagara;1474 Império de Vijayanagara
Karikal 79.83 10.92|1450 Império de Vijayanagara;1462 Império de Vijayanagara;1474 Império de Vijayanagara
Mysore 76.64 12.3|1450 Império de Vijayanagara;1462 Império de Vijayanagara;1474 Império de Vijayanagara
Bednur 75.03 13.82|1450 Império de Vijayanagara;1462 Império de Vijayanagara;1474 Império de Vijayanagara
Gorkha 84.63 28.0|1450 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1462 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1474 Reinos Chaubisi (Lamjung, Tanahun, Palpa
Chitradurga 76.4 14.23|1450 Império de Vijayanagara;1462 Império de Vijayanagara;1474 Império de Vijayanagara
Montgomery -86.3 32.38|1450 Chefias mississipianas (Coosa e outras);1462 Chefias mississipianas (Coosa e outras);1474 Chefias mississipianas (Coosa e outras)
Mendoza -68.84 -32.89|1450 Puelmapu (mapuches, ranqueles e tehuelch;1462 Puelmapu (mapuches, ranqueles e tehuelch;1474 Puelmapu (mapuches, ranqueles e tehuelch
Ferrara 11.62 44.84|1450 Ducado de Ferrara;1462 Ducado de Ferrara;1474 Ducado de Ferrara
Akhaltsikhe 42.98 41.64|1450 Atabegado;1462 Atabegado;1474 Atabegado
Burhanpur 76.23 21.31|1450 Sultanato de Kha;1462 Sultanato de Kha;1474 Sultanato de Kha
Huế 107.59 16.46|1450 Đại Việt (din;1462 Đại Việt (din;1474 Đại Việt (din
Luanda 13.24 -8.84|1450 Reino do Congo;1462 Reino do Congo;1474 Reino do Congo
San_Luis_Potosí -100.98 22.15|1450 Grande Chich;1462 Grande Chich;1474 Grande Chich
Aquisgrano_Rheinberg 6.6 51.55|1450 Eleitorado de Col;1462 Eleitorado de Col;1474 Eleitorado de Col
Göttingen 9.93 51.53|1450 Principado de Cal;1462 Principado de Cal;1474 Principado de Cal
Osterode 10.25 51.73|1450 Principado de Gru;1462 Principado de Gru;1474 Principado de Gru
Rheinberg 6.6 51.55|1450 Eleitorado de Colônia;1462 Eleitorado de Colônia;1474 Eleitorado de Colônia
Hetu_Ala 124.87 41.7|1450 Tribos jurchéns;1462 Tribos jurchéns;1474 Tribos jurchéns
Hanôver 9.73 52.37|1450 Principado de Calenberg-Göttingen;1462 Principado de Calenberg-Göttingen;1474 Principado de Calenberg-Göttingen
Bogor 106.8 -6.6|1450 Reino da Sunda (Pajajaran);1462 Reino da Sunda (Pajajaran);1474 Reino da Sunda (Pajajaran)
Olivença -7.1 38.68|1450 Reino de Portugal;1462 Reino de Portugal;1474 Reino de Portugal
Fort-Dauphin 46.98 -25.0|1450 Povos e chefias de Madagascar;1462 Povos e chefias de Madagascar;1474 Povos e chefias de Madagascar
Santa_Fé -105.94 35.69|1450 Pewa;1462 Pewa;1474 Pewa
Québec -71.21 46.81|1450 Caçadores-coletores da floresta subártic;1462 Caçadores-coletores da floresta subártic;1474 Caçadores-coletores da floresta subártic
Kumasi -1.62 6.69|1450 Estados acãs do interior;1462 Estados acãs do interior;1474 Estados acãs do interior
El_Fasher 25.35 13.63|1450 Reino Tunjur (Darfur);1462 Reino Tunjur (Darfur);1474 Reino Tunjur (Darfur)
Abomei 1.99 7.19|1450 Chefias do planalto de Abomé;1462 Chefias do planalto de Abomé;1474 Chefias do planalto de Abomé
Edimburgo -3.19 55.95|1450 Reino da Esc;1462 Reino da Esc;1474 Reino da Esc
Londres -0.13 51.5|1450 Reino da Ing;1462 Reino da Ing;1474 Reino da Ing
Vercelli 8.42 45.32|1450 Ducado de Sab;1462 Ducado de Sab;1474 Ducado de Sab
Visby 18.3 57.63|1450 Dinamarca-N;1462 Dinamarca-N;1474 Dinamarca-N
Heidelberg 8.69 49.41|1450 Eleitorado do Pal;1462 Eleitorado do Pal;1474 Eleitorado do Pal
Donauwörth 10.78 48.72|1450 Cidade Livre de Don;1462 Cidade Livre de Don;1474 Cidade Livre de Don
Asirgarh 76.29 21.47|1450 Sultanato de Kha;1462 Sultanato de Kha;1474 Sultanato de Kha
Agartala 91.28 23.83|1450 Reino de Trip;1462 Reino de Trip;1474 Reino de Trip
Shigatse 88.88 29.27|1450 Tibete;1462 Tibete;1474 Tibete
Shenyang 123.43 41.8|1450 Dinastia Ming;1462 Dinastia Ming;1474 Dinastia Ming
Tainan 120.2 23.0|1450 Povos indígenas de T/Povos aborígenes;1462 Povos indígenas de T/Povos aborígenes;1474 Povos indígenas de T/Povos aborígenes
Benguela 13.4 -12.58|1450 Povos bantos;1462 Povos bantos;1474 Povos bantos
Arguim -16.45 20.6|1450 Arguim (P;1462 Arguim (P;1474 Arguim (P
Yeniseysk 92.17 58.45|1450 Povos da Sibéria (evenques, iacutos, sam;1462 Povos da Sibéria (evenques, iacutos, sam;1474 Povos da Sibéria (evenques, iacutos, sam
Annapolis_Royal -65.4 44.75|1450 Mi'kma'ki (mi'kmaq);1462 Mi'kma'ki (mi'kmaq);1474 Mi'kma'ki (mi'kmaq)
Port_Royal_Acádia -65.5 44.75|1450 Mi'kma'ki (mi'kmaq);1462 Mi'kma'ki (mi'kmaq);1474 Mi'kma'ki (mi'kmaq)
Port_Royal -65.5 44.75|1450 Mi'kma'ki (mi'kmaq);1462 Mi'kma'ki (mi'kmaq);1474 Mi'kma'ki (mi'kmaq)
Berlim 13.4 52.52|1450 Eleitorado de Brandemburgo;1462 Eleitorado de Brandemburgo;1474 Eleitorado de Brandemburgo
Georgetown -58.16 6.81|1450 Povos indígenas;1462 Povos indígenas;1474 Povos indígenas
Fushun 123.92 41.87|1450 Dinastia Ming;1462 Dinastia Ming;1474 Dinastia Ming
Bone 120.25 -4.54|1450 Reino de Bone;1462 Reino de Bone;1474 Reino de Bone
Frankenthal 8.35 49.53|1450 Eleitorado do Pal;1462 Eleitorado do Pal;1474 Eleitorado do Pal
Amberg 11.86 49.44|1450 Eleitorado do Palatinado;1462 Eleitorado do Palatinado;1474 Eleitorado do Palatinado
Mogúncia 8.27 50.0|1450 Eleitorado de Mog;1462 Eleitorado de Mog;1474 Eleitorado de Mog
Würzburg 9.93 49.79|1450 Principado-Bispado de W;1462 Principado-Bispado de W;1474 Principado-Bispado de W
Magdeburgo 11.63 52.13|1450 Arcebispado de Mag;1462 Arcebispado de Mag;1474 Arcebispado de Mag
Wismar 11.46 53.89|1450 Ducado de Meck;1462 Ducado de Meck;1474 Ducado de Meck
Güstrow 12.18 53.8|1450 Ducado de Meck;1462 Ducado de Meck;1474 Ducado de Meck
Bremervörde 9.14 53.48|1450 Príncipe-Arc;1462 Príncipe-Arc;1474 Príncipe-Arc
Aarhus 10.15 56.16|1450 Dinamarca-N;1462 Dinamarca-N;1474 Dinamarca-N
La_Rochelle -1.15 46.16|1450 Reino da França;1462 Reino da França;1474 Reino da França
Tsaparang 79.67 31.48|1450 Reino de Guge;1462 Reino de Guge;1474 Reino de Guge
Kaiyuan 124.04 42.54|1450 Dinastia Ming;1462 Dinastia Ming;1474 Dinastia Ming
Jinzhou 121.13 41.1|1450 Dinastia Ming;1462 Dinastia Ming;1474 Dinastia Ming
Keelung 121.74 25.13|1450 Povos indígenas de T/Povos aborígenes;1462 Povos indígenas de T/Povos aborígenes;1474 Povos indígenas de T/Povos aborígenes
Ilha_de_Moçambique 40.72 -15.03|1450 *;1462 *;1474 *
Plymouth_MA -70.67 41.96|1450 Povos algonquinos do litoral (powhatans,;1462 Povos algonquinos do litoral (powhatans,;1474 Povos algonquinos do litoral (powhatans,
Boston -71.06 42.36|1450 Povos algonquinos do litoral (powhatans,;1462 Povos algonquinos do litoral (powhatans,;1474 Povos algonquinos do litoral (powhatans,
Nova_Amsterdã -73.98 40.75|1450 Lenapes;1462 Lenapes;1474 Lenapes
Yakutsk 129.73 62.03|1450 Povos da Sibéria (evenques, iacutos, sam;1462 Povos da Sibéria (evenques, iacutos, sam;1474 Povos da Sibéria (evenques, iacutos, sam
Landau 8.12 49.2|1450 Cidade Livre de Land;1462 Cidade Livre de Land;1474 Cidade Livre de Land
Quilengues 14.08 -14.08|1450 Povos bantos;1462 Povos bantos;1474 Povos bantos
Caconda 15.06 -13.74|1450 Povos bantos;1462 Povos bantos;1474 Povos bantos
Colmar 7.36 48.08|1450 Alsácia (bispado de Estrasburgo, Décapol;1462 Alsácia (bispado de Estrasburgo, Décapol;1474 Alsácia (bispado de Estrasburgo, Décapol
Philippsburg 8.45 49.23|1450 Principado-Bispado de Esp;1462 Principado-Bispado de Esp;1474 Principado-Bispado de Esp
Tobago -60.7 11.23|1450 Tobago (caribes);1462 Tobago (caribes);1474 Tobago (caribes)
Erfurt 11.03 50.98|1450 Cidade de E;1462 Cidade de E;1474 Cidade de E
Mannheim 8.47 49.49|1450 Eleitorado do Palatinado;1462 Eleitorado do Palatinado;1474 Eleitorado do Palatinado
Saarbrücken 7.0 49.24|1450 Condados de Nassau;1462 Condados de Nassau;1474 Condados de Nassau
Nova_York -73.95 40.72|1450 Lenapes;1462 Lenapes;1474 Lenapes
Braunau 13.04 48.26|1450 Ducado da Baviera;1462 Ducado da Baviera;1474 Ducado da Baviera
Montreal_ -73.6 45.5|1450 Caçadores-coletores da floresta subártic;1462 Caçadores-coletores da floresta subártic;1474 Caçadores-coletores da floresta subártic
Frankfurt 8.68 50.11|1450 Cidade Livre;1462 Cidade Livre;1474 Cidade Livre
Urumqi 87.6 43.8|1450 Oirates (dörbetes, torgutes, khoshut e z;1462 Oirates (dörbetes, torgutes, khoshut e z;1474 Oirates (dörbetes, torgutes, khoshut e z
Montreal -73.57 45.5|1450 Caçadores-coletores da floresta subártic;1462 Caçadores-coletores da floresta subártic;1474 Caçadores-coletores da floresta subártic
Pointe-à-Pitre -61.53 16.24|1450 Caribes;1462 Caribes;1474 Caribes
Kinmen 118.37 24.45|1450 Dinastia Ming;1462 Dinastia Ming;1474 Dinastia Ming
Hong_Kong 114.15 22.35|1450 Dinastia Ming;1462 Dinastia Ming;1474 Dinastia Ming
Palembang 104.75 -2.98|1450 Reino de Palembang;1462 Reino de Palembang;1474 Reino de Palembang
Guastalla 10.65 44.92|1450 Condado de Gua;1462 Condado de Gua;1474 Condado de Gua
Halberstadt 11.05 51.9|1450 Principado-Bispado de Halb;1462 Principado-Bispado de Halb;1474 Principado-Bispado de Halb
Dege 98.58 31.81|1450 Kham;1462 Kham;1474 Kham
Kunming 102.71 25.05|1450 Dinastia Ming;1462 Dinastia Ming;1474 Dinastia Ming
Guiyang 106.7 26.6|1450 Dinastia Ming;1462 Dinastia Ming;1474 Dinastia Ming
Guilin 110.28 25.28|1450 Dinastia Ming;1462 Dinastia Ming;1474 Dinastia Ming
Zhoushan 122.1 30.05|1450 Dinastia Ming;1462 Dinastia Ming;1474 Dinastia Ming
Xiamen_45 118.1 24.5|1450 Dinastia Ming;1462 Dinastia Ming;1474 Dinastia Ming
Santa_Cruz_45 -64.75 17.73|1450 None;1462 None;1474 None
Xiamen 118.1 24.47|1450 Dinastia Ming;1462 Dinastia Ming;1474 Dinastia Ming
Santa_Cruz -64.75 17.73|1450 None;1462 None;1474 None
Bremen_Stade 9.47 53.6|1450 Príncipe-Arcebispado d;1462 Príncipe-Arcebispado d;1474 Príncipe-Arcebispado d
Nizhnekolymsk 160.9 68.5|1450 Povos da Sibéria (even;1462 Povos da Sibéria (even;1474 Povos da Sibéria (even
Xining 101.77 36.62|1450 Dinastia Ming;1462 Dinastia Ming;1474 Dinastia Ming
Castries -60.99 14.01|1450 Caribes;1462 Caribes;1474 Caribes
Richmond -77.44 37.54|1450 Povos algonquinos do l;1462 Povos algonquinos do l;1474 Povos algonquinos do l
Aberdeen -2.15 57.15|1450 Reino da Esc;1462 Reino da Esc;1474 Reino da Esc
Orange 4.81 44.14|1450 Principado de Or;1462 Principado de Or;1474 Principado de Or
Copenhague_45 12.53 55.67|1450 Dinamarca-N;1462 Dinamarca-N;1474 Dinamarca-N
Malmö 13.05 55.58|1450 Dinamarca-N;1462 Dinamarca-N;1474 Dinamarca-N
Trondheim 10.4 63.4|1450 Dinamarca-N;1462 Dinamarca-N;1474 Dinamarca-N
Chita 113.5 52.05|1450 Transba;1462 Transba;1474 Transba
Ha_Tinh 105.88 18.34|1450 Đại Việt (d;1462 Đại Việt (d;1474 Đại Việt (d
Cidade_do_Cabo 18.45 -33.95|1450 Povos cois;1462 Povos cois;1474 Povos cois
Paramaribo -55.2 5.82|1450 Povos da Gui;1462 Povos da Gui;1474 Povos da Gui
Erie_PA -80.08 42.1|1450 Eries;1462 Eries;1474 Eries
Nerchinsk 116.55 51.98|1450 Transbai;1462 Transbai;1474 Transbai
Caiena -52.33 4.92|1450 Povos da Gui;1462 Povos da Gui;1474 Povos da Gui
Perth -3.43 56.4|1450 Reino da Esc;1462 Reino da Esc;1474 Reino da Esc
Saint-Louis -16.5 16.03|1450 Povos e che;1462 Povos e che;1474 Povos e che
Zadar 15.23 44.12|1450 República de V;1462 República de V;1474 República de V
Heraclião 25.13 35.33|1450 República de V;1462 República de V;1474 República de V
Dinant 4.92 50.255|1450 Principado-Bispado de L;1462 Principado-Bispado de L;1474 Principado-Bispado de L
Estrasburgo 7.75 48.58|1450 Cidade Livre;1462 Cidade Livre;1474 Cidade Livre
Zweibrücken 7.36 49.25|1450 Ducado do Pal;1462 Ducado do Pal;1474 Ducado do Pal
Halle 11.97 51.48|1450 Arcebispado;1462 Arcebispado;1474 Arcebispado
Brunsvique 10.52 52.27|1450 Cidade de B;1462 Cidade de B;1474 Cidade de B
Oldenburg 8.21 53.14|1450 Condado de Old;1462 Condado de Old;1474 Condado de Old
Khotyn 26.49 48.51|1450 Principado da Mol;1462 Principado da Mol;1474 Principado da Mol
Hualien 121.55 23.98|1450 Povos indígenas de T;1462 Povos indígenas de T;1474 Povos indígenas de T
Guam 144.79 13.45|1450 Guam (c;1462 Guam (c;1474 Guam (c
Filadélfia -75.17 39.98|1450 Lenapes;1462 Lenapes;1474 Lenapes
Cafayate -65.98 -26.07|1450 Vales;1462 Vales;1474 Vales
Ayawaso -0.28 5.68|1450 Reino de Acra;1462 Reino de Acra;1474 Reino de Acra
Bulawayo 28.58 -20.15|1450 Reino de Butua;1462 Reino de Butua;1474 Reino de Butua
Split 16.45 43.52|1450 República de Ven;1462 República de Ven;1474 República de Ven
Dubrovnik 18.1 42.65|1450 República de Rag;1462 República de Rag;1474 República de Rag
Corfu 19.9 39.6|1450 República de Ven;1462 República de Ven;1474 República de Ven
Tessalônica 22.95 40.65|1450 Império Oto;1462 Império Oto;1474 Império Oto
Iași 27.59 47.16|1450 Principado da Mol;1462 Principado da Mol;1474 Principado da Mol
Bucareste 26.1 44.43|1450 Principado da Val;1462 Principado da Val;1474 Principado da Val
Abakan 91.4 53.7|1450 Quirguizes;1462 Quirguizes;1474 Quirguizes
Saigon 106.7 10.78|1450 Reino do Camb;1462 Reino do Camb;1474 Reino do Camb
Havana -82.38 23.13|1450 Cuba/Capitania;1462 Cuba/Capitania;1474 Cuba/Capitania
Hotin 26.49 48.51|1450 Principado da Moldávia;1462 Principado da Moldávia;1474 Principado da Moldávia
Petropavlovsk-Kamchatski 158.65 53.02|1450 Itelmenes;1462 Itelmenes;1474 Itelmenes
Bencoolen 102.26 -3.8|1450 Sumatra;1462 Sumatra;1474 Sumatra
Lexington -84.5 38.04|1450 Vale do Ohio;1462 Vale do Ohio;1474 Vale do Ohio
Columbus -83.0 39.96|1450 Vale do Ohio;1462 Vale do Ohio;1474 Vale do Ohio
Barcelonnette 6.65 44.39|1450 Ducado de Sab;1462 Ducado de Sab;1474 Ducado de Sab
Liège 5.57 50.64|1450 Principado-Bispado de Liège;1462 Principado-Bispado de Liège;1474 Principado-Bispado de Liège
Celle 10.08 52.62|1450 Principado de Lun;1462 Principado de Lun;1474 Principado de Lun
Quedlinburg 11.15 51.79|1450 Estados men;1462 Estados men;1474 Estados men
Nordhausen 10.79 51.5|1450 Estados men;1462 Estados men;1474 Estados men
Luang_Prabang 102.14 19.89|1450 Reino de Lan;1462 Reino de Lan;1474 Reino de Lan
Paramushir 155.8 50.35|1450 Ainus;1462 Ainus;1474 Ainus
Simushir 152.0 47.0|1450 Ainus;1462 Ainus;1474 Ainus
Kunashir 145.9 44.15|1450 Ainus;1462 Ainus;1474 Ainus
Kythira 23.0 36.2|1450 República de Ven;1462 República de Ven;1474 República de Ven
Nassau -77.35 25.06|1450 Bahamas;1462 Bahamas;1474 Bahamas
Ha_Tien 104.49 10.38|1450 Reino do Cam;1462 Reino do Cam;1474 Reino do Cam
Champasak 105.87 14.89|1450 Reino de Lan;1462 Reino de Lan;1474 Reino de Lan
Anadyr 177.0 64.8|1450 Chukotka;1462 Chukotka;1474 Chukotka
Barnaul 83.77 53.35|1450 Altai;1462 Altai;1474 Altai
Iqaluit -68.52 63.75|1450 Inuítes;1462 Inuítes;1474 Inuítes
Kuujjuaq -68.4 58.1|1450 Innus;1462 Innus;1474 Innus
Hanau 8.92 50.13|1450 Condado de Han;1462 Condado de Han;1474 Condado de Han
Craiova 23.8 44.32|1450 Principado da Val;1462 Principado da Val;1474 Principado da Val
Trivandrum 76.94 8.52|1450 Reino de Ven;1462 Reino de Ven;1474 Reino de Ven
Bhawanipatna 83.16 19.91|1450 Reino de Kal;1462 Reino de Kal;1474 Reino de Kal
Vĩnh_Long 105.97 10.25|1450 Reino do Cam;1462 Reino do Cam;1474 Reino do Cam
Cần_Thơ 105.78 10.04|1450 Reino do Cam;1462 Reino do Cam;1474 Reino do Cam
Allada 2.15 6.66|1450 Reino de All;1462 Reino de All;1474 Reino de All
Labé -12.28 11.32|1450 Povos;1462 Povos;1474 Povos
Riad 46.72 24.63|1450 Tribos;1462 Tribos;1474 Tribos
Natchez -91.4 31.56|1450 Natchez;1462 Natchez;1474 Natchez
Vila_Boa_de_Goiás -50.14 -15.93|1450 Povos;1462 Povos;1474 Povos
Nuuk -51.74 64.18|1450 Groenlândia (in;1462 Groenlândia (in;1474 Groenlândia (in
Swellendam 20.44 -34.02|1450 Povos coi;1462 Povos coi;1474 Povos coi
Bakhchysarai 33.86 44.75|1450 Canato da Crim;1462 Canato da Crim;1474 Canato da Crim
Kottayam 76.52 9.59|1450 Principados do c;1462 Principados do c;1474 Principados do c
Ras_al-Khaimah 55.96 25.78|1450 Xeicados;1462 Xeicados;1474 Xeicados
Kyebi -0.55 6.17|1450 Estados ak;1462 Estados ak;1474 Estados ak
Rio_Grande -52.1 -32.03|1450 Povos/Charrua/Minuano;1462 Povos/Charrua/Minuano;1474 Povos/Charrua/Minuano
Nioro -9.59 15.23|1450 Povos/Tribos;1462 Povos/Tribos;1474 Povos/Tribos
Porto_Alegre -51.23 -30.03|1450 Povos;1462 Povos;1474 Povos
Syracuse -76.15 43.05|1450 Confederação Haud;1462 Confederação Haud;1474 Confederação Haud
Echota -84.2 35.5|1450 Nação Cher;1462 Nação Cher;1474 Nação Cher
Victoria_SC 55.45 -4.62|1450 */-;1462 */-;1474 */-
Port_Stanley -59.79 -51.52|1450 */-/Ilhas Mal;1462 */-/Ilhas Mal;1474 */-/Ilhas Mal
Veneza 12.33 45.44|1450 República de Ven;1462 República de Ven;1474 República de Ven
Lucca 10.5 43.84|1450 República de Luc;1462 República de Luc;1474 República de Luc
Roma 12.48 41.89|1450 Estados Papais;1462 Estados Papais;1474 Estados Papais
Berna 7.45 46.95|1450 Antiga Conf;1462 Antiga Conf;1474 Antiga Conf
Salzburgo 13.04 47.8|1450 Principado-Arce;1462 Principado-Arce;1474 Principado-Arce
Nuremberg 11.08 49.45|1450 Cidade Livre Imperial de Nur;1462 Cidade Livre Imperial de Nur;1474 Cidade Livre Imperial de Nur
Hamburgo 10.0 53.55|1450 Cidade Livre;1462 Cidade Livre;1474 Cidade Livre
Douglas -4.48 54.15|1450 Senhorio de Man;1462 Senhorio de Man;1474 Senhorio de Man
Melitopol 35.37 46.85|1450 Canato da Cri;1462 Canato da Cri;1474 Canato da Cri
Leh 77.58 34.16|1450 Reino de Lad;1462 Reino de Lad;1474 Reino de Lad
Bhuj 69.67 23.25|1450 Reino de Kut;1462 Reino de Kut;1474 Reino de Kut
Ranchi 85.33 23.36|1450 Chefias;1462 Chefias;1474 Chefias
Jabalpur 79.95 23.17|1450 Reino de Gar;1462 Reino de Gar;1474 Reino de Gar
Jagdalpur 82.02 19.08|1450 Reino de Bas;1462 Reino de Bas;1474 Reino de Bas
Jumla 82.18 29.27|1450 Reinos Bai;1462 Reinos Bai;1474 Reinos Bai
Almora 79.66 29.6|1450 Reino de Kum;1462 Reino de Kum;1474 Reino de Kum
Imphal 93.94 24.81|1450 Reino de Man;1462 Reino de Man;1474 Reino de Man
Bangcoc 100.5 13.75|1450 Reino de Ayu;1462 Reino de Ayu;1474 Reino de Ayu
Patani 101.27 6.87|1450 Reino de Ayu/Sultanato de Pat;1462 Reino de Ayu/Sultanato de Pat;1474 Reino de Ayu/Sultanato de Pat
Phnom_Penh 104.92 11.56|1450 Reino do Cam;1462 Reino do Cam;1474 Reino do Cam
Penang 100.33 5.41|1450 Kedah;1462 Kedah;1474 Kedah
Banyuwangi 114.37 -8.22|1450 Reino de Bla;1462 Reino de Bla;1474 Reino de Bla
Naha 127.68 26.21|1450 Reino de Ry/Reino das Ry/Ryukyu;1462 Reino de Ry/Reino das Ry/Ryukyu;1474 Reino de Ry/Reino das Ry/Ryukyu
Murzuq 13.92 25.92|1450 Fezzan;1462 Fezzan;1474 Fezzan
Kilwa 39.51 -8.96|1450 Sultanato de Kil;1462 Sultanato de Kil;1474 Sultanato de Kil
Oió 3.93 7.85|1450 Império de Oió;1462 Império de Oió;1474 Império de Oió
Kano 8.52 12.0|1450 Estados hau;1462 Estados hau;1474 Estados hau
Graaff-Reinet 24.53 -32.25|1450 Povos/Khoi/San;1462 Povos/Khoi/San;1474 Povos/Khoi/San
Chattanooga -85.31 35.05|1450 Reserva/Nação Che;1462 Reserva/Nação Che;1474 Reserva/Nação Che
San_Francisco -122.42 37.77|1450 */-;1462 */-;1474 */-
San_Diego -117.16 32.72|1450 */-;1462 */-;1474 */-
Kingston -76.79 17.97|1450 Jamaica/Índias Ocid;1462 Jamaica/Índias Ocid;1474 Jamaica/Índias Ocid
Sydney 151.21 -33.87|1450 Povos;1462 Povos;1474 Povos
Alice_Springs 133.88 -23.7|1450 Arrernte;1462 Arrernte;1474 Arrernte
Auckland 174.76 -36.85|1450 Nova Zel;1462 Nova Zel;1474 Nova Zel
Honolulu -157.86 21.31|1450 Reino/Reinos/Ilhas Hav;1462 Reino/Reinos/Ilhas Hav;1474 Reino/Reinos/Ilhas Hav
Papeete -149.57 -17.54|1450 Taiti/Reino/Povos;1462 Taiti/Reino/Povos;1474 Taiti/Reino/Povos'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in re.split(r';(?! )',r):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q in('-','*None') if x in('*','-') else q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
