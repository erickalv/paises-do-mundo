"""Prova do bloco 1400-1424: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades56.py [b56-formas.json]"""
import json,re,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b56-formas.json')); S=[s for s in S if s['y0']<=1885]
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
T='''Paris 2.35 48.86|1400 Reino da Fra;1419 Reino da Fra;1420 França (Car;1421 França (Car;1422 França (Hen;1424 França (Hen
Rouen 1.1 49.44|1400 Reino da Fra;1418 Reino da Fra;1419 Normandia;1420 França (Car;1424 França (Hen
Caen -.37 49.18|1416 Reino da Fra;1417 Normandia;1419 Normandia
Harfleur .198 49.507|1414 Reino da Fra;1415 Normandia
Orléans 1.9 47.9|1400 Reino da Fra;1424 Reino da Fra
Bordeaux -.58 44.84|1400 Guiena;1424 Guiena
Dijon 5.04 47.32|1400 Estado Borgonhês (Filipe, o O;1403 Estado Borgonhês (Filipe, o O;1404 Estado Borgonhês (Joã;1418 Estado Borgonhês (Joã;1419 Estado Borgonhês (Filipe, o B
Haia 4.31 52.08|1400 Holanda, Zelândia e Hainaut (W;1416 Holanda, Zelândia e Hainaut (W;1419 Holanda e Z;1424 Holanda e Z
Mons 3.95 50.45|1416 Holanda, Zelândia e Hainaut (W;1420 Condado de Hai
Harlech -4.11 52.86|1400 Reino da Ing;1403 Reino da Ing;1404 Gales;1408 Gales;1409 Reino da Ing
Caernarfon -4.27 53.14|1400 Reino da Ing;1404 Reino da Ing;1424 Reino da Ing
Praga 14.42 50.09|1400 Reino da Boêmia (din;1419 Reino da Boêmia (din;1420 Boêmia (hus
Brno 16.61 49.2|1400 Margraviato da Mor;1410 Margraviato da Mor;1411 Reino da Boêmia;1420 Morávia (S;1422 Morávia (S;1423 Ducado da Áus
Viena 16.37 48.21|1400 Ducado da Áus;1424 Ducado da Áus
Wittenberg 12.65 51.87|1400 Eleitorado da Sax;1422 Eleitorado da Sax
Dresden 13.74 51.05|1400 Margraviato de Mei;1422 Margraviato de Mei;1423 Eleitorado da Sax
Estocolmo 18.07 59.33|1400 Suécia (União de Kalmar, sob M;1411 Suécia (União de Kalmar, sob M;1412 Suécia (União de Kalmar, sob É
Visby 18.3 57.63|1400 Gotlândia (O;1407 Gotlândia (O
Smolensk 32.05 54.78|1400 Grão-Ducado da Lit;1401 Principado de Smo;1403 Principado de Smo;1404 Grão-Ducado da Lit
Kaunas 23.9 54.9|1400 Grão-Ducado da Lit;1424 Grão-Ducado da Lit
Milão 9.19 45.46|1400 Ducado de Milão;1424 Ducado de Milão
Verona 10.99 45.44|1400 Ducado de Milão;1403 Ducado de Milão;1404 Senhorio de Pád;1405 República de Ven
Pádua 11.87 45.41|1400 Senhorio de Pád;1404 Senhorio de Pád;1405 República de Ven
Udine 13.24 46.06|1400 Patriarcado de Aqu;1419 Patriarcado de Aqu;1420 República de Ven
Pisa 10.4 43.72|1401 Ducado de Milão;1402 Senhorio de Pis;1404 Senhorio de Pis;1406 República de Flo
Siena 11.33 43.32|1400 Ducado de Milão;1403 Ducado de Milão;1404 República de Sie
Perugia 12.39 43.11|1400 Ducado de Milão;1408 Roma e Úmb;1413 Roma e Úmb;1416 Perugia (Bra;1423 Perugia (Bra;1424 Estados Pap
Gênova 8.93 44.41|1400 Gênova (domínio fr;1408 Gênova (domínio fr;1409 Gênova (sob o m;1412 Gênova (sob o m;1413 República de Gên;1420 República de Gên;1421 Gênova (sob o d
Palermo 13.36 38.12|1400 Reino da Sic;1408 Reino da Sic;1409 Coroa de Ara
Ceuta -5.31 35.89|1400 Sultanato Mer;1414 Sultanato Mer;1415 Ceuta
Constantinopla 28.97 41.01|1400 Império Biz;1424 Império Biz
Salônica 22.95 40.63|1400 Império Oto;1402 Império Oto;1403 Império Biz;1422 Império Biz;1423 República de Ven
Edirne 26.55 41.67|1401 Império Oto;1402 Império Otomano (S;1410 Império Otomano (S;1411 Império Otomano (M;1412 Império Otomano (M;1413 Império Oto
Bursa 29.06 40.19|1401 Império Oto;1402 Império Otomano (İ;1403 Império Otomano (Me;1404 Império Otomano (S;1409 Império Otomano (S;1410 Império Otomano (Me;1413 Império Oto
Zadar 15.23 44.12|1402 Reino da Hun;1403 Dalmácia;1408 Dalmácia;1409 República de Ven
Split 16.44 43.51|1403 Split;1412 Split;1413 Reino da Hun;1419 Reino da Hun;1420 República de Ven
Kotor 18.77 42.42|1419 Cattaro;1420 República de Ven
Tabriz 46.29 38.08|1400 Império Timúrida (T;1404 Império Timúrida (T;1424 Qara
Alepo 37.16 36.2|1400 Síria (camp;1401 Sultanato Mam
Shiraz 52.53 29.61|1404 Império Timúrida (T;1406 Fars;1413 Fars;1415 Império Timúrida (S
Samarcanda 66.97 39.65|1400 Império Timúrida (T;1404 Império Timúrida (T;1405 Samarcanda (K;1408 Samarcanda (K
Bagdá 44.38 33.33|1424 Qara
Délhi 77.21 28.65|1400 Sultanato de Délhi (dinastia T;1413 Sultanato de Délhi (dinastia T;1414 Sultanato de Délhi (dinastia S;1424 Sultanato de Délhi (dinastia S
Lahore 74.34 31.55|1401 Punjab;1413 Punjab
Hanói 105.84 21.03|1400 Đại Ngu;1406 Đại Ngu;1407 Jiaozhi;1424 Jiaozhi
Malaca 102.25 2.2|1400 Chefias mal;1402 Reino de Mal;1413 Reino de Mal;1414 Sultanato de Mal
Sukhothai 99.8 17.0|1400 Reino de Suk;1411 Reino de Suk;1412 Reino de Suk
Texcoco -98.88 19.51|1400 Acolhuacan;1417 Acolhuacan;1418 Império Tep
Pequim 116.4 39.9|1400 Dinastia Ming;1424 Dinastia Ming
Oristano 8.59 39.9|1400 Julgado;1408 Julgado;1410 Coroa de Ara
Sassari 8.56 40.73|1400 Julgado;1419 Julgado;1420 Coroa de Ara
Cagliari 9.12 39.22|1400 Coroa de Ara;1424 Coroa de Ara
Alghero 8.32 40.56|1400 Coroa de Ara
Reims 4.03 49.25|1400 França (Hen;1412 França (Hen;1424 França (Hen
Le_Mans .2 48.0|1400 França (Hen;1412 França (Hen;1424 França (Hen
Amiens 2.3 49.89|1400 França (Hen;1412 França (Hen;1424 França (Hen
Bruxelas 4.35 50.85|1400 Ducado de Bra;1412 Ducado de Bra;1424 Ducado de Bra
Luxemburgo 6.13 49.61|1400 Ducado de Lux;1412 Ducado de Lux;1424 Ducado de Lux
Innsbruck 11.39 47.27|1400 Tirol;1412 Tirol;1424 Tirol
Ingolstadt 11.42 48.76|1400 Ducado da Baviera-Ing;1412 Ducado da Baviera-Ing;1424 Ducado da Baviera-Ing
Bréscia 10.22 45.54|1400 Ducado de Milão;1412 Ducado de Milão;1424 Ducado de Milão
Ravena 12.2 44.42|1400 Senhorio de Rav;1412 Senhorio de Rav;1424 Senhorio de Rav
Nápoles 14.25 40.85|1400 Reino de Nápoles (dinastia de Anj;1412 Reino de Nápoles (dinastia de Anj;1424 Reino de Nápoles (dinastia de Anj
Ioannina 20.85 39.66|1400 Despotado do;1412 Despotado do;1424 Despotado do
Mistra 22.37 37.07|1400 Despotado da Mor;1412 Despotado da Mor;1424 Despotado da Mor
Belgrado 20.46 44.82|1400 Despotado da Sér;1412 Despotado da Sér;1424 Despotado da Sér
Krujë 19.79 41.51|1400 Império Oto;1412 Império Oto;1424 Império Oto
İzmir 27.14 38.42|1400 Beilhique de Ayd;1412 Beilhique de Ayd;1424 Beilhique de Ayd
Kütahya 29.98 39.42|1400 Beilhique de Ger;1412 Beilhique de Ger;1424 Beilhique de Ger
Konya 32.48 37.87|1400 Beilhique de Car;1412 Beilhique de Car;1424 Beilhique de Car
Cazã 49.1 55.79|1400 Horda de;1412 Horda de;1424 Horda de
Gdańsk 18.65 54.35|1400 Estado da Ord;1412 Estado da Ord;1424 Estado da Ord
Herat 62.2 34.35|1400 Império Tim;1412 Império Tim;1424 Império Tim
Baçorá 47.8 30.48|1400 Jalaíridas;1412 Jalaíridas;1424 Jalaíridas
Multan 71.45 30.2|1400 Sultanato de Délhi (din;1412 Sultanato de Délhi (din;1424 Sultanato de Délhi (din
Cuttack 85.88 20.46|1400 Reino dos Gan;1412 Reino dos Gan;1424 Reino dos Gan
Jaffna 80.02 9.67|1400 Reino de Jaf;1412 Reino de Jaf;1424 Reino de Jaf
Mayapan -89.46 20.63|1400 Liga de May;1412 Liga de May;1424 Liga de May
Cusco -71.97 -13.52|1400 Reino de Cus;1412 Reino de Cus;1424 Reino de Cus
Atenas 23.73 37.98|1400 Ducado de Ate;1412 Ducado de Ate;1424 Ducado de Ate
Calcídia 23.6 38.46|1400 República de Ven;1412 República de Ven;1424 República de Ven
Mitilene 26.55 39.1|1400 Senhorio de Les;1412 Senhorio de Les;1424 Senhorio de Les
Trebizonda 39.72 41.0|1400 Império de Tre;1412 Império de Tre;1424 Império de Tre
Sinope 35.08 41.97|1400 Beilhique de Can;1412 Beilhique de Can;1424 Beilhique de Can
Alanya 32.0 36.55|1400 Beilhique de Ala;1412 Beilhique de Ala;1424 Beilhique de Ala
Pristina 21.16 42.66|1400 Despotado da Sér;1412 Despotado da Sér;1424 Despotado da Sér
Jajce 17.27 44.34|1400 Reino da Bós;1412 Reino da Bós;1424 Reino da Bós
Mostar 17.81 43.34|1400 Ducado de San;1412 Ducado de San;1424 Ducado de San
Caffa 35.38 45.03|1400 Gazária;1412 Gazária;1424 Gazária
Mangup 33.81 44.6|1400 Principado de The;1412 Principado de The;1424 Principado de The
Kilia 29.26 45.45|1400 Principado da Val;1412 Principado da Val;1424 Principado da Val
Yaroslavl 39.89 57.63|1400 Principado de Yar;1412 Principado de Yar;1424 Principado de Yar
Rostov 39.41 57.19|1400 Principado de Ros;1412 Principado de Ros;1424 Principado de Ros
Novgorod 31.27 58.52|1400 República de Nov;1412 República de Nov;1424 República de Nov
Chojnice 17.56 53.7|1400 Estado da Ord;1412 Estado da Ord;1424 Estado da Ord
Malbork 19.03 54.04|1400 Estado da Ord;1412 Estado da Ord;1424 Estado da Ord
Königsberg 20.51 54.71|1400 Estado da Ord;1412 Estado da Ord;1424 Estado da Ord
Celje 15.27 46.23|1400 Condado de Cil;1412 Condado de Cil;1424 Condado de Cil
Kiel 10.13 54.32|1400 Schleswig;1412 Schleswig;1424 Schleswig
Kirkwall -2.96 58.98|1400 Dinamarca;1412 Dinamarca;1424 Dinamarca
Berwick -2.01 55.77|1400 Reino da Ing;1412 Reino da Ing;1424 Reino da Ing
Bayonne -1.47 43.49|1400 Guiena;1412 Guiena;1424 Guiena
Arnhem 5.91 51.98|1400 Ducado de Gue;1412 Ducado de Gue;1424 Ducado de Gue
Auch .58 43.65|1400 Condado de Arm;1412 Condado de Arm;1424 Condado de Arm
Perpinhã 2.9 42.7|1400 Coroa de Ara;1412 Coroa de Ara;1424 Coroa de Ara
Barcelona 2.17 41.39|1400 Coroa de Ara;1412 Coroa de Ara;1424 Coroa de Ara
Gibraltar -5.35 36.14|1400 Emirado de Gra;1412 Emirado de Gra;1424 Emirado de Gra
Tânger -5.81 35.77|1400 Sultanato Mer;1412 Sultanato Mer;1424 Sultanato Mer
Fez -5.0 34.03|1400 Sultanato Mer;1412 Sultanato Mer;1424 Sultanato Mer
Cesena 12.24 44.14|1400 Senhorio de Ces;1412 Senhorio de Ces;1424 Senhorio de Ces
Famagusta 33.94 35.12|1400 Famagusta;1412 Famagusta;1424 Famagusta
Tbilisi 44.8 41.72|1400 Reino da Geó;1412 Reino da Geó;1424 Reino da Geó
Isfahan 51.67 32.65|1400 Pérsia cen;1412 Pérsia cen;1424 Pérsia cen
Junagadh 70.46 21.52|1400 Junagadh;1412 Junagadh;1424 Junagadh
Kandy 80.64 7.29|1400 Reino de Kot;1412 Reino de Kot;1424 Reino de Kot
Quy Nhơn 109.0 13.85|1400 Champa;1412 Champa;1424 Champa
Taizz 44.02 13.58|1400 Sultanato Ras;1412 Sultanato Ras;1424 Sultanato Ras
Tombuctu -3.0 16.77|1400 Tuaregues;1412 Tuaregues;1424 Tuaregues
Djenné -4.55 13.9|1400 Reino de Dje;1412 Reino de Dje;1424 Reino de Dje
Cairo 31.24 30.05|1400 Sultanato Mam;1412 Sultanato Mam;1424 Sultanato Mam
Tlaxcala -98.24 19.32|1400 Tlax;1412 Tlax;1424 Tlax
Breslávia 17.03 51.11|1400 Reino da Boêmia;1412 Reino da Boêmia;1424 Reino da Boêmia
Nancy 6.18 48.69|1400 Ducado da Lorena;1412 Ducado da Lorena;1424 Ducado da Lorena
Toro -5.39 41.52|1400 Coroa de Castela;1412 Coroa de Castela;1424 Coroa de Castela
Nicósia 33.36 35.17|1400 *Reino de Chipre (Lusignan);1412 *Reino de Chipre (Lusignan);1424 *Reino de Chipre (Lusignan)
Vijaya 109.05 13.9|1400 Champa;1412 Champa;1424 Champa
Taraz 71.4 42.9|1400 Mogulistão;1412 Mogulistão;1424 Mogulistão
Oujda -1.9 34.68|1400 Sultanato Merínida;1412 Sultanato Merínida;1424 Sultanato Merínida
Zaqatala 46.65 41.62|1400 Reino da Geórgia;1412 Reino da Geórgia;1424 Reino da Geórgia
Cherdyn 56.48 60.4|1400 Grande Perm;1412 Grande Perm;1424 Grande Perm
Sudak 34.97 44.85|1400 Gazária (colônias genovesas);1412 Gazária (colônias genovesas);1424 Gazária (colônias genovesas)
Balaklava 33.6 44.52|1400 Gazária (colônias genovesas);1412 Gazária (colônias genovesas);1424 Gazária (colônias genovesas)
Kerch 36.47 45.35|1400 Gazária (colônias genovesas);1412 Gazária (colônias genovesas);1424 Gazária (colônias genovesas)
Merv 62.0 37.66|1400 Sultanato Tim;1412 Sultanato Tim;1424 Sultanato Tim
Veliky_Ustyug 46.3 60.76|1400 Ustyug (Dmitri Shemyaka);1412 Ustyug (Dmitri Shemyaka);1424 Ustyug (Dmitri Shemyaka)
Kandahar 65.71 31.61|1400 Sultanato Timúrida de Herat;1412 Sultanato Timúrida de Herat;1424 Sultanato Timúrida de Herat
Bukhara 64.42 39.77|1400 Samarcanda (timúrida Abdullah);1412 Samarcanda (timúrida Abdullah);1424 Samarcanda (timúrida Abdullah)
Tasquente 69.28 41.31|1400 Samarcanda (timúrida Abdullah);1412 Samarcanda (timúrida Abdullah);1424 Samarcanda (timúrida Abdullah)
Hami 93.51 42.83|1400 Mogulistão;1412 Mogulistão;1424 Mogulistão
Goa 73.9 15.49|1400 Império de Vijayanagara;1412 Império de Vijayanagara;1424 Império de Vijayanagara
Tashkent 69.25 41.3|1400 Samarcanda (timúrida Abdullah);1412 Samarcanda (timúrida Abdullah);1424 Samarcanda (timúrida Abdullah)
Corte 9.15 42.31|1400 República de Gênova;1412 República de Gênova;1424 República de Gênova
Bucara 64.42 39.77|1400 Samarcanda (timúrida Abdullah);1412 Samarcanda (timúrida Abdullah);1424 Samarcanda (timúrida Abdullah)
Yverdon 6.64 46.78|1400 Ducado de Saboia;1412 Ducado de Saboia;1424 Ducado de Saboia
Venlo 6.17 51.37|1400 Estado Borgonhês (Filipe, o Bom);1412 Estado Borgonhês (Filipe, o Bom);1424 Estado Borgonhês (Filipe, o Bom)
Bautzen 14.42 51.18|1400 Reino da Boêmia;1412 Reino da Boêmia;1424 Reino da Boêmia
Demak 110.64 -6.89|1400 Império Majapahit;1412 Império Majapahit;1424 Império Majapahit
Antuérpia 4.4 51.22|1400 Estado Borgonhês (Filipe, o Bom);1412 Estado Borgonhês (Filipe, o Bom);1424 Estado Borgonhês (Filipe, o Bom)
Cambrai 3.24 50.18|1400 Estado Borgonhês (Filipe, o Bom);1412 Estado Borgonhês (Filipe, o Bom);1424 Estado Borgonhês (Filipe, o Bom)
Lille 3.06 50.63|1400 Estado Borgonhês (Filipe, o Bom);1412 Estado Borgonhês (Filipe, o Bom);1424 Estado Borgonhês (Filipe, o Bom)
Breda_NL 4.78 51.59|1400 Estado Borgonhês (Filipe, o Bom);1412 Estado Borgonhês (Filipe, o Bom);1424 Estado Borgonhês (Filipe, o Bom)
Amsterdã 4.9 52.37|1400 Estado Borgonhês (Filipe, o Bom);1412 Estado Borgonhês (Filipe, o Bom);1424 Estado Borgonhês (Filipe, o Bom)
Semarang 110.42 -7.1|1400 Império Majapahit;1412 Império Majapahit;1424 Império Majapahit
Bergen_op_Zoom 4.29 51.49|1400 Estado Borgonhês (Filipe, o Bom);1412 Estado Borgonhês (Filipe, o Bom);1424 Estado Borgonhês (Filipe, o Bom)
Yogyakarta 110.36 -7.8|1400 Império Majapahit;1412 Império Majapahit;1424 Império Majapahit
Bois-le-Duc 5.3 51.69|1400 Estado Borgonhês (Filipe, o Bom);1412 Estado Borgonhês (Filipe, o Bom);1424 Estado Borgonhês (Filipe, o Bom)
Montmédy 5.37 49.52|1400 Estado Borgonhês (Filipe, o Bom);1412 Estado Borgonhês (Filipe, o Bom);1424 Estado Borgonhês (Filipe, o Bom)
Ypres 2.88 50.85|1400 Estado Borgonhês (Filipe, o Bom);1412 Estado Borgonhês (Filipe, o Bom);1424 Estado Borgonhês (Filipe, o Bom)
Odawara 139.15 35.26|1400 *Japão (xogunato Ashikaga);1412 *Japão (xogunato Ashikaga);1424 *Japão (xogunato Ashikaga)
Van 43.38 38.5|1400 Qara Qoyunlu (Ovelha Negra);1412 Qara Qoyunlu (Ovelha Negra);1424 Qara Qoyunlu (Ovelha Negra)
Mashhad 59.6 36.3|1400 Sultanato Tim;1412 Sultanato Tim;1424 Sultanato Tim
Erevan 44.51 40.18|1400 Qara Qoyunlu (Ovelha Negra);1412 Qara Qoyunlu (Ovelha Negra);1424 Qara Qoyunlu (Ovelha Negra)
Cabul 69.17 34.53|1400 Sultanato Timúrida de Herat;1412 Sultanato Timúrida de Herat;1424 Sultanato Timúrida de Herat
Balkh 66.9 36.76|1400 Sultanato Tim;1412 Sultanato Tim;1424 Sultanato Tim
Samarkand 66.96 39.65|1400 Samarcanda;1412 Samarcanda;1424 Samarcanda
Andijan 72.34 40.78|1400 Samarcanda (timúrida Abdullah);1412 Samarcanda (timúrida Abdullah);1424 Samarcanda (timúrida Abdullah)
Áden 45.03 12.79|1400 Sultanato Rassúlida do Iêmen;1412 Sultanato Rassúlida do Iêmen;1424 Sultanato Rassúlida do Iêmen
Zabid 43.32 14.2|1400 Sultanato Rassúlida do Iêmen;1412 Sultanato Rassúlida do Iêmen;1424 Sultanato Rassúlida do Iêmen
Aden 45.03 12.79|1400 Sultanato Rassúlida do Iêmen;1412 Sultanato Rassúlida do Iêmen;1424 Sultanato Rassúlida do Iêmen
Moca 43.25 13.32|1400 Sultanato Rassúlida do Iêmen;1412 Sultanato Rassúlida do Iêmen;1424 Sultanato Rassúlida do Iêmen
Kirkuk 44.39 35.47|1400 Qara Qoyunlu (Ovelha Negra);1412 Qara Qoyunlu (Ovelha Negra);1424 Qara Qoyunlu (Ovelha Negra)
Erivã 44.51 40.18|1400 Qara Qoyunlu (Ovelha Negra);1412 Qara Qoyunlu (Ovelha Negra);1424 Qara Qoyunlu (Ovelha Negra)
Kapan 46.41 39.2|1400 Qara Qoyunlu (Ovelha Negra);1412 Qara Qoyunlu (Ovelha Negra);1424 Qara Qoyunlu (Ovelha Negra)
Tóquio 139.69 35.69|1400 *Japão (xogunato Ashikaga);1412 *Japão (xogunato Ashikaga);1424 *Japão (xogunato Ashikaga)
Ardabil 48.29 38.25|1400 Qara Qoyunlu (Ovelha Negra);1412 Qara Qoyunlu (Ovelha Negra);1424 Qara Qoyunlu (Ovelha Negra)
Klaipėda 21.13 55.71|1400 Estado da Ordem Teutônica;1412 Estado da Ordem Teutônica;1424 Estado da Ordem Teutônica
Teerã 51.40 35.69|1400 Pérsia central (timúrida Muhammad);1412 Pérsia central (timúrida Muhammad);1424 Pérsia central (timúrida Muhammad)
Kerman 57.08 30.28|1400 Pérsia central (timúrida Muhammad);1412 Pérsia central (timúrida Muhammad);1424 Pérsia central (timúrida Muhammad)
Gorgan 54.44 36.84|1400 Sultanato Timúrida de Herat;1412 Sultanato Timúrida de Herat;1424 Sultanato Timúrida de Herat
Hetauda 85.03 27.43|1400 Chefias do Terai central (Nepal);1412 Chefias do Terai central (Nepal);1424 Chefias do Terai central (Nepal)
Saluzzo 7.49 44.65|1400 Marquesado de Sal;1412 Marquesado de Sal;1424 Marquesado de Sal
Shaki 47.17 41.2|1400 Shaki (senhores locais);1412 Shaki (senhores locais);1424 Shaki (senhores locais)
Kediri 112.01 -7.82|1400 Império Majapahit;1412 Império Majapahit;1424 Império Majapahit
Arzila -6.03 35.46|1400 Sultanato Merínida;1412 Sultanato Merínida;1424 Sultanato Merínida
Gifu 136.76 35.42|1400 *Japão (xogunato Ashikaga);1412 *Japão (xogunato Ashikaga);1424 *Japão (xogunato Ashikaga)
Bharatpur 77.49 27.22|1400 Sultanato de Délhi (dinastia Sayyid);1412 Sultanato de Délhi (dinastia Sayyid);1424 Sultanato de Délhi (dinastia Sayyid)
Delhi 77.21 28.65|1400 Sultanato de Délhi (dinastia Sayyid);1412 Sultanato de Délhi (dinastia Sayyid);1424 Sultanato de Délhi (dinastia Sayyid)
Agra 78.02 27.18|1400 Sultanato de Délhi (dinastia Sayyid);1412 Sultanato de Délhi (dinastia Sayyid);1424 Sultanato de Délhi (dinastia Sayyid)
Bareilly 79.42 28.36|1400 Sultanato de Délhi (dinastia Sayyid);1412 Sultanato de Délhi (dinastia Sayyid);1424 Sultanato de Délhi (dinastia Sayyid)
Rampur 79.03 28.81|1400 Sultanato de Délhi (dinastia Sayyid);1412 Sultanato de Délhi (dinastia Sayyid);1424 Sultanato de Délhi (dinastia Sayyid)
Patiala 76.39 30.34|1400 Punjab (Bahlul Lodi);1412 Punjab (Bahlul Lodi);1424 Punjab (Bahlul Lodi)
Surabaya 112.74 -7.26|1400 Império Majapahit;1412 Império Majapahit;1424 Império Majapahit
Pilsen 13.38 49.75|1400 Reino da Boêmia;1412 Reino da Boêmia;1424 Reino da Boêmia
Salé -6.8 34.04|1400 Sultanato Merínida;1412 Sultanato Merínida;1424 Sultanato Merínida
Tétouan -5.4 35.55|1400 Sultanato Merínida;1412 Sultanato Merínida;1424 Sultanato Merínida
Rabat -6.83 34.0|1400 Sultanato Merínida;1412 Sultanato Merínida;1424 Sultanato Merínida
Mehdia -6.65 34.26|1400 Sultanato Merínida;1412 Sultanato Merínida;1424 Sultanato Merínida
Malang 112.63 -7.98|1400 Império Majapahit;1412 Império Majapahit;1424 Império Majapahit
Surabaia 112.7 -7.3|1400 Império Majapahit;1412 Império Majapahit;1424 Império Majapahit
Kulmbach 11.45 50.11|1400 Margraviato de Brandemburgo-Kulm;1412 Margraviato de Brandemburgo-Kulm;1424 Margraviato de Brandemburgo-Kulm
Kyoto 135.77 35.01|1400 *Japão (xogunato Ashikaga);1412 *Japão (xogunato Ashikaga);1424 *Japão (xogunato Ashikaga)
Yamaguchi 131.47 34.18|1400 *Japão (xogunato Ashikaga);1412 *Japão (xogunato Ashikaga);1424 *Japão (xogunato Ashikaga)
Nagoya 136.9 35.18|1400 *Japão (xogunato Ashikaga);1412 *Japão (xogunato Ashikaga);1424 *Japão (xogunato Ashikaga)
Fukui 136.22 36.06|1400 *Japão (xogunato Ashikaga);1412 *Japão (xogunato Ashikaga);1424 *Japão (xogunato Ashikaga)
Shizuoka 138.38 34.98|1400 *Japão (xogunato Ashikaga);1412 *Japão (xogunato Ashikaga);1424 *Japão (xogunato Ashikaga)
Matsue 133.05 35.47|1400 *Japão (xogunato Ashikaga);1412 *Japão (xogunato Ashikaga);1424 *Japão (xogunato Ashikaga)
Moers 6.63 51.45|1400 Condado de Moers;1412 Condado de Moers;1424 Condado de Moers
Quioto 135.77 35.01|1400 *Japão (xogunato Ashikaga);1412 *Japão (xogunato Ashikaga);1424 *Japão (xogunato Ashikaga)
Bayreuth 11.58 49.95|1400 Margraviato de Brandemburgo-Kulmbach;1412 Margraviato de Brandemburgo-Kulmbach;1424 Margraviato de Brandemburgo-Kulmbach
Elbląg 19.4 54.15|1400 Estado da Ordem Teutônica;1412 Estado da Ordem Teutônica;1424 Estado da Ordem Teutônica
Tobolsk 68.25 58.2|1400 Canato de Tiumen (Abu'l-Khayr);1412 Canato de Tiumen (Abu'l-Khayr);1424 Canato de Tiumen (Abu'l-Khayr)
Kagoshima 130.56 31.6|1400 *Japão (xogunato Ashikaga);1412 *Japão (xogunato Ashikaga);1424 *Japão (xogunato Ashikaga)
Timbuctu -3.0 16.77|1400 Tuaregues;1412 Tuaregues;1424 Tuaregues
Azov 39.42 47.11|1400 Tana (colônias de Veneza e Gênova);1412 Tana (colônias de Veneza e Gênova);1424 Tana (colônias de Veneza e Gênova)
Emden 7.21 53.37|1400 Frísia Oriental (casa Cirksena);1412 Frísia Oriental (casa Cirksena);1424 Frísia Oriental (casa Cirksena)
Inverness -4.25 57.47|1400 Senhorio das Ilhas (MacDonald);1412 Senhorio das Ilhas (MacDonald);1424 Senhorio das Ilhas (MacDonald)
Nha_Trang 109.17 12.25|1400 Champa;1412 Champa;1424 Champa
Chittagong 91.83 22.35|1400 Sultanato de Bengala (dinastia Ilyas Sha;1412 Sultanato de Bengala (dinastia Ilyas Sha;1424 Sultanato de Bengala (dinastia Ilyas Sha
Podgorica 19.26 42.44|1400 Despotado da Sérvia;1412 Despotado da Sérvia;1424 Despotado da Sérvia
Sarajevo 18.41 43.86|1400 Reino da Bósnia;1412 Reino da Bósnia;1424 Reino da Bósnia
Vyborg 28.73 60.71|1400 Reino da Suécia (Carlos Knutsson);1412 Reino da Suécia (Carlos Knutsson);1424 Reino da Suécia (Carlos Knutsson)
Turku 22.27 60.45|1400 Reino da Suécia (Carlos Knutsson);1412 Reino da Suécia (Carlos Knutsson);1424 Reino da Suécia (Carlos Knutsson)
Helsinque 24.94 60.17|1400 Reino da Suécia (Carlos Knutsson);1412 Reino da Suécia (Carlos Knutsson);1424 Reino da Suécia (Carlos Knutsson)
Savonlinna 28.88 61.87|1400 Reino da Suécia (Carlos Knutsson);1412 Reino da Suécia (Carlos Knutsson);1424 Reino da Suécia (Carlos Knutsson)
Kragujevac 20.92 44.02|1400 Despotado da Sérvia;1412 Despotado da Sérvia;1424 Despotado da Sérvia
Petropavl 69.15 54.0|1400 Canato Uzbeque (Abu'l-Khayr);1412 Canato Uzbeque (Abu'l-Khayr);1424 Canato Uzbeque (Abu'l-Khayr)
Aktobe 57.2 50.28|1400 Canato Uzbeque (Abu'l-Khayr);1412 Canato Uzbeque (Abu'l-Khayr);1424 Canato Uzbeque (Abu'l-Khayr)
Kyzylorda 65.5 44.85|1400 Canato Uzbeque (Abu'l-Khayr);1412 Canato Uzbeque (Abu'l-Khayr);1424 Canato Uzbeque (Abu'l-Khayr)
Baikonur 63.38 45.98|1400 Canato Uzbeque (Abu'l-Khayr);1412 Canato Uzbeque (Abu'l-Khayr);1424 Canato Uzbeque (Abu'l-Khayr)
Istambul 28.98 41.01|1400 Império Bizantino;1412 Império Bizantino;1424 Império Bizantino
Kutaisi 42.7 42.25|1400 Reino da Geórgia;1412 Reino da Geórgia;1424 Reino da Geórgia
Jolo 121.0 6.05|1400 *Reinos e sultanatos locais;1412 *Reinos e sultanatos locais;1424 *Reinos e sultanatos locais
Tver 35.9 56.86|1400 Grão-Principado de Tve;1412 Grão-Principado de Tve;1424 Grão-Principado de Tve
Vyatka 49.66 58.6|1400 Terra de Vya;1412 Terra de Vya;1424 Terra de Vya
Pskov 28.33 57.82|1400 República de Psk;1412 República de Psk;1424 República de Psk
Riazã 39.72 54.62|1400 Grão-Principado de Ria;1412 Grão-Principado de Ria;1424 Grão-Principado de Ria
Moscou 37.62 55.75|1400 Grão-Principado de Mos;1412 Grão-Principado de Mos;1424 Grão-Principado de Mos
Akkerman 30.35 46.2|1400 Principado da Mol;1412 Principado da Mol;1424 Principado da Mol
Graz 15.44 47.07|1400 Terras dos Hab;1412 Terras dos Hab;1424 Terras dos Hab
Lienz 12.77 46.83|1400 Condado de Gor;1412 Condado de Gor;1424 Condado de Gor
Buda 19.04 47.5|1400 Reino da Hun;1412 Reino da Hun;1424 Reino da Hun
Stuttgart 9.18 48.78|1400 Condado de Wür;1412 Condado de Wür;1424 Condado de Wür
Islay -6.2 55.75|1400 Senhorio das;1412 Senhorio das;1424 Senhorio das
Besançon 6.2 47.0|1400 Estado Bor;1412 Estado Bor;1424 Estado Bor
Arras 2.78 50.29|1400 Estado Bor;1412 Estado Bor;1424 Estado Bor
Rennes -1.68 48.11|1400 Ducado da Bre;1412 Ducado da Bre;1424 Ducado da Bre
Aix 5.45 43.53|1400 Condado da Pro;1412 Condado da Pro;1424 Condado da Pro
Burgos -3.7 42.34|1400 Coroa de Cas;1412 Coroa de Cas;1424 Coroa de Cas
Saragoça -0.88 41.65|1400 Coroa de Ara;1412 Coroa de Ara;1424 Coroa de Ara
Granada -3.6 37.18|1400 Emirado de Gra;1412 Emirado de Gra;1424 Emirado de Gra
Málaga -4.42 36.72|1400 Emirado de Gra;1412 Emirado de Gra;1424 Emirado de Gra
Las Palmas -15.45 28.1|1400 Canárias (gua;1412 Canárias (gua;1424 Canárias (gua
Tenerife -16.55 28.35|1400 Canárias (gua;1412 Canárias (gua;1424 Canárias (gua
Cremona 10.02 45.13|1400 Ducado de Milão (Sfo;1412 Ducado de Milão (Sfo;1424 Ducado de Milão (Sfo
Rovigo 11.79 45.07|1400 Ducado de;1412 Ducado de;1424 Ducado de
Rimini 12.57 44.06|1400 Senhorio de Rim;1412 Senhorio de Rim;1424 Senhorio de Rim
Forlì 12.04 44.22|1400 Forlì;1412 Forlì;1424 Forlì
Otranto 18.49 40.15|1400 Reino de Náp;1412 Reino de Náp;1424 Reino de Náp
Rodes 28.22 36.43|1400 Rodes;1412 Rodes;1424 Rodes
Lepanto 21.83 38.39|1400 República de Ven;1412 República de Ven;1424 República de Ven
Modon 21.7 36.85|1400 República de Ven;1412 República de Ven;1424 República de Ven
Cefalônia 20.55 38.2|1400 Condado Pal;1412 Condado Pal;1424 Condado Pal
Shkodër 19.51 42.07|1400 República de Ven;1412 República de Ven;1424 República de Ven
Cetinje 18.92 42.39|1400 Principado da Zet;1412 Principado da Zet;1424 Principado da Zet
Damasco 36.29 33.51|1400 Sultanato Mam;1412 Sultanato Mam;1424 Sultanato Mam
Kashgar 75.99 39.47|1400 Mogul;1412 Mogul;1424 Mogul
Jaunpur 82.68 25.75|1400 Sultanato de Jau;1412 Sultanato de Jau;1424 Sultanato de Jau
Bidar 77.52 17.91|1400 Sultanato Bah;1412 Sultanato Bah;1424 Sultanato Bah
Champaner 73.53 22.48|1400 Reino de Cham;1412 Reino de Cham;1424 Reino de Cham
Catmandu 85.32 27.71|1400 Reino Mal;1412 Reino Mal;1424 Reino Mal
Songhai 0.04 16.27|1400 Império Son;1412 Império Son;1424 Império Son
Tenochtitlán -99.13 19.43|1400 Império Ast;1412 Império Ast;1424 Império Ast
Almaty 76.9 43.25|1400 Mogulistão;1412 Mogulistão;1424 Mogulistão
Bishkek 74.6 42.87|1400 Mogulistão;1412 Mogulistão;1424 Mogulistão
Yining 81.3 43.9|1400 Mogulistão;1412 Mogulistão;1424 Mogulistão
Derbent 48.29 42.06|1400 Xirvan;1412 Xirvan;1424 Xirvan
Leeuwarden 5.8 53.2|1400 Frísia (com;1412 Frísia (com;1424 Frísia (com
Cetinje 18.92 42.39|1400 Principado da Zeta;1412 Principado da Zeta;1424 Principado da Zeta
Samarinda 117.1 -0.5|1400 Reino de Kutai;1412 Reino de Kutai;1424 Reino de Kutai
Vladikavkaz 44.68 43.02|1400 Ossétia;1412 Ossétia;1424 Ossétia
Makhachkala 47.4 42.98|1400 Chechênia e Dag;1412 Chechênia e Dag;1424 Chechênia e Dag
Chania 24.02 35.5|1400 República de Veneza;1412 República de Veneza;1424 República de Veneza
Heraklion 25.14 35.33|1400 República de Veneza;1412 República de Veneza;1424 República de Veneza
Marib 45.32 15.46|1400 Tribos árabes;1412 Tribos árabes;1424 Tribos árabes
Voznesensk 31.33 47.57|1400 Campos Selvagens;1412 Campos Selvagens;1424 Campos Selvagens
Artvin 41.82 41.18|1400 Atabegado de Samtskhe;1412 Atabegado de Samtskhe;1424 Atabegado de Samtskhe
Batumi 41.68 41.62|1400 Principado da Gúria;1412 Principado da Gúria;1424 Principado da Gúria
Perm 56.25 58.0|1400 Bashkíria;1412 Bashkíria;1424 Bashkíria
Taghaza -5.0 23.6|1400 Tribos mouras;1412 Tribos mouras;1424 Tribos mouras
Finale 8.34 44.17|1400 Marquesado de Finale;1412 Marquesado de Finale;1424 Marquesado de Finale
Stavropol 42.0 45.05|1400 Grande Horda;1412 Grande Horda;1424 Grande Horda
Bela 66.3 26.23|1400 Chefias brahuis;1412 Chefias brahuis;1424 Chefias brahuis
Messina 15.55 38.19|1400 Coroa de Ara;1412 Coroa de Ara;1424 Coroa de Ara
Trapani 12.55 38.0|1400 Coroa de Ara;1412 Coroa de Ara;1424 Coroa de Ara
Bakhchisarai 33.86 44.75|1400 Canato da Cri;1412 Canato da Cri;1424 Canato da Cri
Budva 18.86 42.3|1400 República de Ven;1412 República de Ven;1424 República de Ven
Pau -0.37 43.3|1400 Béarn;1412 Béarn;1424 Béarn
Saint-Jean-Pied-de-Port -1.24 43.16|1400 Reino de Navarra;1412 Reino de Navarra;1424 Reino de Navarra
Brindisi 17.94 40.63|1400 Reino de Nápoles (dinastia de Aragão);1412 Reino de Nápoles (dinastia de Aragão);1424 Reino de Nápoles (dinastia de Aragão)
Patna 85.14 25.59|1400 Sultanato de Jaunpur (Sharqi);1412 Sultanato de Jaunpur (Sharqi);1424 Sultanato de Jaunpur (Sharqi)
Guwahati 91.74 26.14|1400 Reino de Kamata (Khen);1412 Reino de Kamata (Khen);1424 Reino de Kamata (Khen)
Kharkiv 36.23 49.99|1400 Grão-Ducado da Lituânia;1412 Grão-Ducado da Lituânia;1424 Grão-Ducado da Lituânia
Mortara 8.74 45.25|1400 Ducado de Milão (Sforza);1412 Ducado de Milão (Sforza);1424 Ducado de Milão (Sforza)
Alessandria 8.61 44.91|1400 Ducado de Milão (Sforza);1412 Ducado de Milão (Sforza);1424 Ducado de Milão (Sforza)
Novara 8.62 45.45|1400 Ducado de Milão (Sforza);1412 Ducado de Milão (Sforza);1424 Ducado de Milão (Sforza)
Vigevano 8.86 45.32|1400 Ducado de Milão (Sforza);1412 Ducado de Milão (Sforza);1424 Ducado de Milão (Sforza)
Cooch_Behar 89.45 26.32|1400 Reino de Kamata (Khen);1412 Reino de Kamata (Khen);1424 Reino de Kamata (Khen)
Sondrio 9.87 46.17|1400 Ducado de Milão (Sforza);1412 Ducado de Milão (Sforza);1424 Ducado de Milão (Sforza)
Hyderabad 78.47 17.38|1400 Sultanato Bahmânida;1412 Sultanato Bahmânida;1424 Sultanato Bahmânida
Hyderabad_Decão 78.47 17.38|1400 Sultanato Bahmânida;1412 Sultanato Bahmânida;1424 Sultanato Bahmânida
Bari 16.87 41.1|1400 Reino de Nápoles (dinastia de Aragão);1412 Reino de Nápoles (dinastia de Aragão);1424 Reino de Nápoles (dinastia de Aragão)
La_Valletta 14.43 35.89|1400 Coroa de Aragão;1412 Coroa de Aragão;1424 Coroa de Aragão
Weimar 11.33 50.98|1400 Landgraviato da Turíngia (Guilherme III);1412 Landgraviato da Turíngia (Guilherme III);1424 Landgraviato da Turíngia (Guilherme III)
Dhaka 90.41 23.81|1400 Sultanato de Bengala (dinastia Ilyas Sha;1412 Sultanato de Bengala (dinastia Ilyas Sha;1424 Sultanato de Bengala (dinastia Ilyas Sha
Dhaka_Gaur 88.14 25.0|1400 Sultanato de Bengala (dinastia Ilyas Sha;1412 Sultanato de Bengala (dinastia Ilyas Sha;1424 Sultanato de Bengala (dinastia Ilyas Sha
Daca 90.41 23.81|1400 Sultanato de Bengala (dinastia Ilyas Sha;1412 Sultanato de Bengala (dinastia Ilyas Sha;1424 Sultanato de Bengala (dinastia Ilyas Sha
Hooghly 88.39 22.9|1400 Sultanato de Bengala (dinastia Ilyas Sha;1412 Sultanato de Bengala (dinastia Ilyas Sha;1424 Sultanato de Bengala (dinastia Ilyas Sha
Prome 95.22 18.82|1400 Reino de Ava;1412 Reino de Ava;1424 Reino de Ava
Murshidabad 88.27 24.18|1400 Sultanato de Bengala (dinastia Ilyas Sha;1412 Sultanato de Bengala (dinastia Ilyas Sha;1424 Sultanato de Bengala (dinastia Ilyas Sha
Midnapore 87.32 22.42|1400 Sultanato de Bengala (dinastia Ilyas Sha;1412 Sultanato de Bengala (dinastia Ilyas Sha;1424 Sultanato de Bengala (dinastia Ilyas Sha
Altenburg 12.43 50.99|1400 Landgraviato da Turíngia (Guilherme III);1412 Landgraviato da Turíngia (Guilherme III);1424 Landgraviato da Turíngia (Guilherme III)
Gota 10.7 50.95|1400 Landgraviato da Turíngia (Guilherme III);1412 Landgraviato da Turíngia (Guilherme III);1424 Landgraviato da Turíngia (Guilherme III)
Farrukhabad 79.58 27.40|1400 Sultanato de Jaunpur (Sharqi);1412 Sultanato de Jaunpur (Sharqi);1424 Sultanato de Jaunpur (Sharqi)
Lucknow 80.95 26.85|1400 Sultanato de Jaunpur (Sharqi);1412 Sultanato de Jaunpur (Sharqi);1424 Sultanato de Jaunpur (Sharqi)
Benares 82.97 25.32|1400 Sultanato de Jaunpur (Sharqi);1412 Sultanato de Jaunpur (Sharqi);1424 Sultanato de Jaunpur (Sharqi)
Varanasi 83.0 25.32|1400 Sultanato de Jaunpur (Sharqi);1412 Sultanato de Jaunpur (Sharqi);1424 Sultanato de Jaunpur (Sharqi)
Dorogobuzh 33.3 54.91|1400 Grão-Ducado da Lituânia;1412 Grão-Ducado da Lituânia;1424 Grão-Ducado da Lituânia
Starodub 32.77 52.59|1400 Grão-Ducado da Lituânia;1412 Grão-Ducado da Lituânia;1424 Grão-Ducado da Lituânia
Baturyn 32.88 51.34|1400 Grão-Ducado da Lituânia;1412 Grão-Ducado da Lituânia;1424 Grão-Ducado da Lituânia
Hlukhiv 33.91 51.68|1400 Grão-Ducado da Lituânia;1412 Grão-Ducado da Lituânia;1424 Grão-Ducado da Lituânia
São_Petersburgo 30.35 59.93|1400 República de Novgorod;1412 República de Novgorod;1424 República de Novgorod
Freiburg 7.85 48.0|1400 Tirol e Áustria Anterior (Sigismundo);1412 Tirol e Áustria Anterior (Sigismundo);1424 Tirol e Áustria Anterior (Sigismundo)
Merano 11.16 46.67|1400 Tirol e Áustria Anterior (Sigismundo);1412 Tirol e Áustria Anterior (Sigismundo);1424 Tirol e Áustria Anterior (Sigismundo)
Ahmadnagar 74.74 19.1|1400 Sultanato Bahmânida;1412 Sultanato Bahmânida;1424 Sultanato Bahmânida
Kuwait 47.98 29.37|1400 Costa do Cuaite (tribos árabes);1412 Costa do Cuaite (tribos árabes);1424 Costa do Cuaite (tribos árabes)
Port_of_Spain -61.51 10.65|1400 Povos indígenas;1412 Povos indígenas;1424 Povos indígenas
Daulatabad 75.21 19.94|1400 Sultanato Bahmânida;1412 Sultanato Bahmânida;1424 Sultanato Bahmânida
Cirebon 108.56 -6.71|1400 Reino da Sunda (Pajajaran);1412 Reino da Sunda (Pajajaran);1424 Reino da Sunda (Pajajaran)
Port-de-Paix -72.83 19.92|1400 Hispaniola (cacicados taínos);1412 Hispaniola (cacicados taínos);1424 Hispaniola (cacicados taínos)
Cap-Haïtien -72.2 19.76|1400 Hispaniola (cacicados taínos);1412 Hispaniola (cacicados taínos);1424 Hispaniola (cacicados taínos)
Porto_Príncipe -72.34 18.54|1400 Hispaniola (cacicados taínos);1412 Hispaniola (cacicados taínos);1424 Hispaniola (cacicados taínos)
Pune 73.86 18.52|1400 Sultanato Bahmânida;1412 Sultanato Bahmânida;1424 Sultanato Bahmânida
Nashik 73.79 20.0|1400 Sultanato Bahmânida;1412 Sultanato Bahmânida;1424 Sultanato Bahmânida
Raigad 73.44 18.23|1400 Sultanato Bahmânida;1412 Sultanato Bahmânida;1424 Sultanato Bahmânida
Porto_Longone 10.4 42.77|1400 Coroa de Aragão;1412 Coroa de Aragão;1424 Coroa de Aragão
Golmud 94.9 36.4|1400 Kokonor (tibetanos e mongóis locais);1412 Kokonor (tibetanos e mongóis locais);1424 Kokonor (tibetanos e mongóis locais)
Lefkada 20.7 38.75|1400 Condado Palatino de Cefalônia e Zacinto ;1412 Condado Palatino de Cefalônia e Zacinto ;1424 Condado Palatino de Cefalônia e Zacinto 
Urga 106.9 47.92|1400 Yuan do Norte (mongóis do norte);1412 Yuan do Norte (mongóis do norte);1424 Yuan do Norte (mongóis do norte)
Madri -3.7 40.42|1400 Coroa de Castela;1412 Coroa de Castela;1424 Coroa de Castela
Lêucade 20.7 38.83|1400 Condado Palatino de Cefalônia e Zacinto ;1412 Condado Palatino de Cefalônia e Zacinto ;1424 Condado Palatino de Cefalônia e Zacinto 
Mahón 4.26 39.88|1400 Coroa de Aragão;1412 Coroa de Aragão;1424 Coroa de Aragão
Orbetello 11.21 42.46|1400 Coroa de Aragão;1412 Coroa de Aragão;1424 Coroa de Aragão
Imotski 17.21 43.45|1400 Reino da Hungria;1412 Reino da Hungria;1424 Reino da Hungria
San_Sebastián -1.98 43.32|1400 Coroa de Castela;1412 Coroa de Castela;1424 Coroa de Castela
Sambalpur 83.97 21.47|1400 Reino de Patna (chauhans);1412 Reino de Patna (chauhans);1424 Reino de Patna (chauhans)
Balangir 83.49 20.72|1400 Reino de Patna (chauhans);1412 Reino de Patna (chauhans);1424 Reino de Patna (chauhans)
Nsawam -0.35 5.81|1400 Acãs de Akwamu (chefias);1412 Acãs de Akwamu (chefias);1424 Acãs de Akwamu (chefias)
Nagpur 79.09 21.15|1400 Chefias gonds de Deogarh;1412 Chefias gonds de Deogarh;1424 Chefias gonds de Deogarh
Katmandu 85.32 27.71|1400 Reino Malla (Yaksha Malla);1412 Reino Malla (Yaksha Malla);1424 Reino Malla (Yaksha Malla)
Kherson 32.61 46.64|1400 Campos Selvagens (estepe);1412 Campos Selvagens (estepe);1424 Campos Selvagens (estepe)
Santo_Domingo -69.9 18.48|1400 Hispaniola (cacicados taínos);1412 Hispaniola (cacicados taínos);1424 Hispaniola (cacicados taínos)
Varsóvia 21.01 52.23|1400 Ducado da Mas;1412 Ducado da Mas;1424 Ducado da Mas
Durazzo 19.46 41.33|1400 República de Ven;1412 República de Ven;1424 República de Ven
Parma 10.33 44.8|1400 Ducado de Milão;1412 Ducado de Milão;1424 Ducado de Milão
Faenza 11.88 44.29|1400 Faenza;1412 Faenza;1424 Faenza
Bolonha 11.34 44.49|1400 Bolonha;1412 Bolonha;1424 Bolonha
Módena 10.93 44.65|1400 Ducado de;1412 Ducado de;1424 Ducado de
Pamplona -1.64 42.81|1400 Reino de Nav;1412 Reino de Nav;1424 Reino de Nav
Tournai 3.39 50.61|1400 Reino da França;1412 Reino da França;1424 Reino da França
Groninga 6.57 53.22|1400 Groninga e;1412 Groninga e;1424 Groninga e
Utrecht 5.12 52.09|1400 Principado-Bispado de Utr;1412 Principado-Bispado de Utr;1424 Principado-Bispado de Utr
Basileia 7.59 47.55|1400 Cidade Livre;1412 Cidade Livre;1424 Cidade Livre
Lugano 8.95 46.01|1400 Ducado de Milão;1412 Ducado de Milão;1424 Ducado de Milão
Landshut 12.15 48.54|1400 Ducado da Baviera-Lan;1412 Ducado da Baviera-Lan;1424 Ducado da Baviera-Lan
Munique 11.58 48.14|1400 Ducado da Baviera-Mun;1412 Ducado da Baviera-Mun;1424 Ducado da Baviera-Mun
Kufstein 12.17 47.58|1400 Ducado da Baviera-Lan;1412 Ducado da Baviera-Lan;1424 Ducado da Baviera-Lan
Cleves 6.14 51.79|1400 Ducado de Cle;1412 Ducado de Cle;1424 Ducado de Cle
Düsseldorf 6.78 51.23|1400 Ducados de Jülich e;1412 Ducados de Jülich e;1424 Ducados de Jülich e
Marrakech -7.99 31.63|1400 Emirado de Mar;1412 Emirado de Mar;1424 Emirado de Mar
Orã -0.64 35.7|1400 Reino Zia;1412 Reino Zia;1424 Reino Zia
Bugia 5.07 36.75|1400 Reino Haf;1412 Reino Haf;1424 Reino Haf
Argel 3.02 36.72|1400 Argel (Tha;1412 Argel (Tha;1424 Argel (Tha
Tlemcen -1.31 34.88|1400 Reino Zia;1412 Reino Zia;1424 Reino Zia
Constantina 6.61 36.36|1400 Reino Haf;1412 Reino Haf;1424 Reino Haf
Túnis 10.1 36.78|1400 Reino Haf;1412 Reino Haf;1424 Reino Haf
Meca 39.83 21.42|1400 Xerifado de Meca (vas;1412 Xerifado de Meca (vas;1424 Xerifado de Meca (vas
Maraş 36.93 37.58|1400 Beilhique de Dul;1412 Beilhique de Dul;1424 Beilhique de Dul
Adana 35.32 37.0|1400 Beilhique de Ram;1412 Beilhique de Ram;1424 Beilhique de Ram
Diyarbakır 40.24 37.91|1400 Confederação Aq;1412 Confederação Aq;1424 Confederação Aq
Sari 53.06 36.57|1400 Principados do Cás;1412 Principados do Cás;1424 Principados do Cás
Turfan 89.18 42.95|1400 Mogulistão;1412 Mogulistão;1424 Mogulistão
Astracã 48.03 46.35|1400 Grande Horda;1412 Grande Horda;1424 Grande Horda
Gwalior 78.18 26.22|1400 Reino de Gwa;1412 Reino de Gwa;1424 Reino de Gwa
Chanderi 78.14 24.71|1400 Sultanato de Mal;1412 Sultanato de Mal;1424 Sultanato de Mal
Mandu 75.4 22.36|1400 Sultanato de Mal;1412 Sultanato de Mal;1424 Sultanato de Mal
Thatta 67.92 24.75|1400 Sind (dinastia Sam;1412 Sind (dinastia Sam;1424 Sind (dinastia Sam
Golconda 78.4 17.38|1400 Sultanato Bah;1412 Sultanato Bah;1424 Sultanato Bah
Sadiya 95.67 27.83|1400 Reino Chu;1412 Reino Chu;1424 Reino Chu
Kalutara 79.96 6.58|1400 Reino de Kotte;1412 Reino de Kotte;1424 Reino de Kotte
Ratnapura 80.4 6.68|1400 Reino de Kotte;1412 Reino de Kotte;1424 Reino de Kotte
Toungoo 96.43 18.94|1400 Reino de Ava;1412 Reino de Ava;1424 Reino de Ava
Pegu 96.48 17.34|1400 Reino de Han;1412 Reino de Han;1424 Reino de Han
Johor Bahru 103.74 1.5|1400 Sultanato de Mal;1412 Sultanato de Mal;1424 Sultanato de Mal
Pasai 97.15 5.1|1400 Reinos do nor;1412 Reinos do nor;1424 Reinos do nor
Muscat 58.55 23.55|1400 Reino de Orm;1412 Reino de Orm;1424 Reino de Orm
Manama 50.55 26.15|1400 Bahrein (Sul;1412 Bahrein (Sul;1424 Bahrein (Sul
Saná 44.2 15.35|1400 Imamato;1412 Imamato;1424 Imamato
Soba 32.68 15.52|1400 Reino de Aló;1412 Reino de Aló;1424 Reino de Aló
Tenochtitlan -99.13 19.43|1400 Império Ast;1412 Império Ast;1424 Império Ast
Tzintzuntzan -101.58 19.63|1400 Reino Pur;1412 Reino Pur;1424 Reino Pur
Mérida (T'hó) -89.62 20.97|1400 Chakán;1412 Chakán;1424 Chakán
Chichén -88.57 20.68|1400 Cupul;1412 Cupul;1424 Cupul
Chetumal -88.3 18.5|1400 Chetumal;1412 Chetumal;1424 Chetumal
Quito -78.51 -0.22|1400 Império Inca;1412 Império Inca;1424 Império Inca
Lima -77.03 -12.05|1400 Império Inca;1412 Império Inca;1424 Império Inca
Camerino 13.07 43.14|1400 Senhorio de Camerino;1412 Senhorio de Camerino;1424 Senhorio de Camerino
Raigama 80.1 6.7|1400 Reino de Kotte;1412 Reino de Kotte;1424 Reino de Kotte
Marraquexe -7.99 31.63|1400 Emirado de Marraquexe (Hintata);1412 Emirado de Marraquexe (Hintata);1424 Emirado de Marraquexe (Hintata)
Cidade_do_México -99.13 19.43|1400 Império Asteca;1412 Império Asteca;1424 Império Asteca
Guatemala -90.73 14.56|1400 América Central (estados maias e outros ;1412 América Central (estados maias e outros ;1424 América Central (estados maias e outros 
Santa_Marta -74.2 11.23|1400 Kogui/Kaggabba;1412 Kogui/Kaggabba;1424 Kogui/Kaggabba
Panamá -79.52 8.98|1400 Povos indígenas;1412 Povos indígenas;1424 Povos indígenas
Taungu 96.43 18.94|1400 Reino de Ava;1412 Reino de Ava;1424 Reino de Ava
Agadir -9.55 30.42|1400 Chefias do Sus;1412 Chefias do Sus;1424 Chefias do Sus
Sana 44.21 15.35|1400 Imamato zaidita do Iêmen;1412 Imamato zaidita do Iêmen;1424 Imamato zaidita do Iêmen
Providência -81.37 13.35|1400 Muíscas e outros povos indígenas;1412 Muíscas e outros povos indígenas;1424 Muíscas e outros povos indígenas
Siak 102.05 0.8|1400 Sultanato de Malaca;1412 Sultanato de Malaca;1424 Sultanato de Malaca
Orenburg 55.1 51.77|1400 Grande Horda Nogai;1412 Grande Horda Nogai;1424 Grande Horda Nogai
Kuala_Selangor 101.28 3.33|1400 Sultanato de Malaca;1412 Sultanato de Malaca;1424 Sultanato de Malaca
Roatán -86.53 16.33|1400 América Central (estados maias e outros ;1412 América Central (estados maias e outros ;1424 América Central (estados maias e outros 
Bejaia 5.07 36.75|1400 Reino Haféssida de Túnis;1412 Reino Haféssida de Túnis;1424 Reino Haféssida de Túnis
Galle 80.22 6.06|1400 Reino de Kotte;1412 Reino de Kotte;1424 Reino de Kotte
Hyderabad-Sind 68.37 25.39|1400 Sind (dinastia Samma);1412 Sind (dinastia Samma);1424 Sind (dinastia Samma)
Ormuz 56.46 27.09|1400 Reino de Ormuz;1412 Reino de Ormuz;1424 Reino de Ormuz
Mossuril 40.6 -14.95|1400 Povos bantos;1412 Povos bantos;1424 Povos bantos
Marraquexe_45 -7.99 31.63|1400 Emirado de Marraquexe (Hintata);1412 Emirado de Marraquexe (Hintata);1424 Emirado de Marraquexe (Hintata)
Sulzbach 11.75 49.5|1400 Ducado da Baviera-Landshut;1412 Ducado da Baviera-Landshut;1424 Ducado da Baviera-Landshut
Elista 44.27 46.31|1400 Grande Horda;1412 Grande Horda;1424 Grande Horda
Mascate 58.55 23.6|1400 Reino de Ormuz;1412 Reino de Ormuz;1424 Reino de Ormuz
Kingston_Jamaica -76.8 18.02|1400 Jamaica (taínos);1412 Jamaica (taínos);1424 Jamaica (taínos)
Skradin 15.93 43.82|1400 Reino da Hungria;1412 Reino da Hungria;1424 Reino da Hungria
Neuburg 11.18 48.73|1400 Ducado da Baviera-Landshut;1412 Ducado da Baviera-Landshut;1424 Ducado da Baviera-Landshut
Cochim 76.26 9.95|1400 Reino de Cochim;1412 Reino de Cochim;1424 Reino de Cochim
Quilon 76.6 8.9|1400 Principados do centro do Kerala (Kayamku;1412 Principados do centro do Kerala (Kayamku;1424 Principados do centro do Kerala (Kayamku
Pungo_Andongo 15.58 -9.67|1400 Povos bantos;1412 Povos bantos;1424 Povos bantos
São_Tomé_de_Meliapor 80.25 13.02|1400 Império de Vijayanagara;1412 Império de Vijayanagara;1424 Império de Vijayanagara
Nojpetén -89.89 16.93|1400 América Central (estados maias e outros ;1412 América Central (estados maias e outros ;1424 América Central (estados maias e outros 
Machilipatnam 81.14 16.19|1400 Reino de Orissa (Gajapati);1412 Reino de Orissa (Gajapati);1424 Reino de Orissa (Gajapati)
Rasht 49.58 37.28|1400 Principados do Cáspio (Gilan e Mazandara;1412 Principados do Cáspio (Gilan e Mazandara;1424 Principados do Cáspio (Gilan e Mazandara
Ouidah 2.09 6.4|1400 Chefias huedás (Savi);1412 Chefias huedás (Savi);1424 Chefias huedás (Savi)
Tiberíades 35.53 32.79|1400 Sultanato Mameluco;1412 Sultanato Mameluco;1424 Sultanato Mameluco
Acre 35.08 32.93|1400 Sultanato Mameluco;1412 Sultanato Mameluco;1424 Sultanato Mameluco
Haifa 34.99 32.82|1400 Sultanato Mameluco;1412 Sultanato Mameluco;1424 Sultanato Mameluco
Girga 31.89 26.34|1400 Sultanato Mameluco;1412 Sultanato Mameluco;1424 Sultanato Mameluco
Mulhouse 7.34 47.75|1400 Cidade Livre Imperial de Mulhouse;1412 Cidade Livre Imperial de Mulhouse;1424 Cidade Livre Imperial de Mulhouse
El_Jadida -8.5 33.25|1400 Emirado de Marraquexe (Hintata);1412 Emirado de Marraquexe (Hintata);1424 Emirado de Marraquexe (Hintata)
Sennar 33.57 13.55|1400 Reino de Alódia (Soba);1412 Reino de Alódia (Soba);1424 Reino de Alódia (Soba)
El_Obeid 30.22 13.18|1400 Reino de Alódia (Soba);1412 Reino de Alódia (Soba);1424 Reino de Alódia (Soba)
Bratislava 17.11 48.15|1400 Reino da Hun;1412 Reino da Hun;1424 Reino da Hun
Cluj 23.6 46.77|1400 Reino da Hun;1412 Reino da Hun;1424 Reino da Hun
Zagreb 15.98 45.81|1400 Reino da Hun;1412 Reino da Hun;1424 Reino da Hun
Bender 29.48 46.83|1400 Principado da Mol;1412 Principado da Mol;1424 Principado da Mol
Náuplia 22.8 37.57|1400 República de Ven;1412 República de Ven;1424 República de Ven
Naxos 25.45 37.07|1400 Ducado de Naxos;1412 Ducado de Naxos;1424 Ducado de Naxos
Florença 11.26 43.77|1400 República de Flo;1412 República de Flo;1424 República de Flo
Casale 8.45 45.13|1400 Marquesado de Mon;1412 Marquesado de Mon;1424 Marquesado de Mon
Mântua 10.79 45.16|1400 Marquesado de Mân;1412 Marquesado de Mân;1424 Marquesado de Mân
Chambéry 5.92 45.57|1400 Ducado de Sab;1412 Ducado de Sab;1424 Ducado de Sab
Lausanne 6.63 46.52|1400 Principado-Bispado de Lau;1412 Principado-Bispado de Lau;1424 Principado-Bispado de Lau
Genebra 6.14 46.2|1400 Principado-Bispado de Gen;1412 Principado-Bispado de Gen;1424 Principado-Bispado de Gen
Nantes -1.55 47.22|1400 Ducado da Bre;1412 Ducado da Bre;1424 Ducado da Bre
Constança 9.18 47.685|1400 Cidade Livre Imperial de Con;1412 Cidade Livre Imperial de Con;1424 Cidade Livre Imperial de Con
Dublin -6.26 53.35|1400 Senhorio da Irl;1412 Senhorio da Irl;1424 Senhorio da Irl
Shamakhi 48.64 40.63|1400 Xirvan;1412 Xirvan;1424 Xirvan
Gaur 88.13 24.87|1400 Sultanato de Bengala;1412 Sultanato de Bengala;1424 Sultanato de Bengala
Hampi 76.46 15.34|1400 Império de Vij;1412 Império de Vij;1424 Império de Vij
Ava 95.98 21.86|1400 Reino de Ava;1412 Reino de Ava;1424 Reino de Ava
Montevidéu -56.1 -34.7|1400 Charruas;1412 Charruas;1424 Charruas
Corrientes -58.7 -27.6|1400 Charruas;1412 Charruas;1424 Charruas
Salto -57.5 -31.4|1400 Charruas;1412 Charruas;1424 Charruas
Pinerolo 7.33 44.88|1400 Ducado de Saboia;1412 Ducado de Saboia;1424 Ducado de Saboia
Gex 6.06 46.33|1400 Ducado de Saboia;1412 Ducado de Saboia;1424 Ducado de Saboia
Thonon 6.48 46.37|1400 Ducado de Saboia;1412 Ducado de Saboia;1424 Ducado de Saboia
Szigetvár 17.8 46.05|1400 Reino da Hungria;1412 Reino da Hungria;1424 Reino da Hungria
Bago 96.48 17.34|1400 Reino de Hanthawaddy (Pegu);1412 Reino de Hanthawaddy (Pegu);1424 Reino de Hanthawaddy (Pegu)
La_Goleta 10.305 36.818|1400 Reino Haféssida de Túnis;1412 Reino Haféssida de Túnis;1424 Reino Haféssida de Túnis
Vilcabamba -73.2 -12.9|1400 Império Inca;1412 Império Inca;1424 Império Inca
Salvador -38.5 -12.97|1400 Povos indígenas;1412 Povos indígenas;1424 Povos indígenas
Bourg 5.23 46.2|1400 Ducado de Saboia;1412 Ducado de Saboia;1424 Ducado de Saboia
Fiľakovo 19.82 48.27|1400 Reino da Hungria;1412 Reino da Hungria;1424 Reino da Hungria
Bourg-en-Bresse 5.23 46.2|1400 Ducado de Saboia;1412 Ducado de Saboia;1424 Ducado de Saboia
Brașov 25.6 45.65|1400 Reino da Hungria;1412 Reino da Hungria;1424 Reino da Hungria
Yangon 96.15 16.8|1400 Reino de Hanthawaddy (Pegu);1412 Reino de Hanthawaddy (Pegu);1424 Reino de Hanthawaddy (Pegu)
Lučenec_Sul 19.66 48.2|1400 Reino da Hungria;1412 Reino da Hungria;1424 Reino da Hungria
Košice 21.26 48.72|1400 Reino da Hungria;1412 Reino da Hungria;1424 Reino da Hungria
Palmares -36.05 -9.17|1400 Povos indígenas;1412 Povos indígenas;1424 Povos indígenas
Jacarta 106.83 -6.18|1400 Reino da Sunda (Pajajaran);1412 Reino da Sunda (Pajajaran);1424 Reino da Sunda (Pajajaran)
Karlsruhe 8.4 49.01|1400 Margraviato de Baden;1412 Margraviato de Baden;1424 Margraviato de Baden
Kassa_Košice 21.26 48.72|1400 Reino da Hungria;1412 Reino da Hungria;1424 Reino da Hungria
Satu_Mare 22.88 47.79|1400 Reino da Hungria;1412 Reino da Hungria;1424 Reino da Hungria
Fenestrelle 7.05 45.04|1400 Ducado de Saboia;1412 Ducado de Saboia;1424 Ducado de Saboia
Lugoj 21.9 45.69|1400 Reino da Hungria;1412 Reino da Hungria;1424 Reino da Hungria
Debrecen 21.63 47.53|1400 Reino da Hungria;1412 Reino da Hungria;1424 Reino da Hungria
Bahawalpur 71.68 29.4|1400 Sultanato de Multan (Langah);1412 Sultanato de Multan (Langah);1424 Sultanato de Multan (Langah)
Ujjain 75.77 23.18|1400 Sultanato de Malwa;1412 Sultanato de Malwa;1424 Sultanato de Malwa
Serang 106.15 -6.15|1400 Reino da Sunda (Pajajaran);1412 Reino da Sunda (Pajajaran);1424 Reino da Sunda (Pajajaran)
Nagykanizsa 16.99 46.45|1400 Reino da Hungria;1412 Reino da Hungria;1424 Reino da Hungria
Vác 19.13 47.78|1400 Reino da Hungria;1412 Reino da Hungria;1424 Reino da Hungria
Şamaxı 48.64 40.63|1400 Xirvan (xirvanxás);1412 Xirvan (xirvanxás);1424 Xirvan (xirvanxás)
Rastatt 8.2 48.86|1400 Margraviato de Baden;1412 Margraviato de Baden;1424 Margraviato de Baden
Cao_Bằng 106.26 22.67|1400 Đại Việt (dinastia Lê);1412 Đại Việt (dinastia Lê);1424 Đại Việt (dinastia Lê)
Hue 107.59 16.46|1400 Đại Việt (dinastia Lê);1412 Đại Việt (dinastia Lê);1424 Đại Việt (dinastia Lê)
Kinsale -8.52 51.71|1400 Senhorio da Irlanda (Inglaterra);1412 Senhorio da Irlanda (Inglaterra);1424 Senhorio da Irlanda (Inglaterra)
Nijni_Novgorod 44.0 56.33|1400 Grão-Principado de Moscou;1412 Grão-Principado de Moscou;1424 Grão-Principado de Moscou
Budapeste_46 19.04 47.5|1400 Reino da Hungria;1412 Reino da Hungria;1424 Reino da Hungria
Székesfehérvár 18.41 47.19|1400 Reino da Hungria;1412 Reino da Hungria;1424 Reino da Hungria
Recife -34.93 -8.06|1400 Povos indígenas;1412 Povos indígenas;1424 Povos indígenas
Stralsund 13.08 54.31|1400 Ducado da Pomerânia;1412 Ducado da Pomerânia;1424 Ducado da Pomerânia
Szczecin 14.55 53.43|1400 Ducado da Pomerânia;1412 Ducado da Pomerânia;1424 Ducado da Pomerânia
Kołobrzeg 15.6 54.15|1400 Ducado da Pomerânia;1412 Ducado da Pomerânia;1424 Ducado da Pomerânia
Lębork 17.75 54.54|1400 Ducado da Pomerânia;1412 Ducado da Pomerânia;1424 Ducado da Pomerânia
Gryfino_leste 14.6 53.25|1400 Ducado da Pomerânia;1412 Ducado da Pomerânia;1424 Ducado da Pomerânia
Sedan 4.94 49.7|1400 Senhorio de Sedan;1412 Senhorio de Sedan;1424 Senhorio de Sedan
Limerick -8.6 52.65|1400 Senhorio da Irlanda (Inglaterra);1412 Senhorio da Irlanda (Inglaterra);1424 Senhorio da Irlanda (Inglaterra)
Galway -8.95 53.3|1400 Senhorio da Irlanda (Inglaterra);1412 Senhorio da Irlanda (Inglaterra);1424 Senhorio da Irlanda (Inglaterra)
Belize -88.2 17.5|1400 Dzuluinicob (província maia);1412 Dzuluinicob (província maia);1424 Dzuluinicob (província maia)
Budapeste_45 19.04 47.5|1400 Reino da Hungria;1412 Reino da Hungria;1424 Reino da Hungria
Bratislava_45 17.11 48.17|1400 Reino da Hungria;1412 Reino da Hungria;1424 Reino da Hungria
Nagapattinam 79.83 10.77|1400 Império de Vijayanagara;1412 Império de Vijayanagara;1424 Império de Vijayanagara
Philippeville 4.54 50.2|1400 Principado-Bispado de Liège;1412 Principado-Bispado de Liège;1424 Principado-Bispado de Liège
Mariembourg 4.52 50.1|1400 Principado-Bispado de Liège;1412 Principado-Bispado de Liège;1424 Principado-Bispado de Liège
Budapeste 19.04 47.5|1400 Reino da Hungria;1412 Reino da Hungria;1424 Reino da Hungria
Komárno 18.13 47.76|1400 Reino da Hungria;1412 Reino da Hungria;1424 Reino da Hungria
Mumbai 72.88 19.07|1400 Sultanato de Guzerate;1412 Sultanato de Guzerate;1424 Sultanato de Guzerate
Padang 100.4 -0.93|1400 Reino de Pagaruyung (Minangkabau);1412 Reino de Pagaruyung (Minangkabau);1424 Reino de Pagaruyung (Minangkabau)
Colônia_do_Sacramento -57.75 -34.42|1400 Charruas, chanás e guaranis;1412 Charruas, chanás e guaranis;1424 Charruas, chanás e guaranis
Bratislava_44 17.11 48.15|1400 Reino da Hungria;1412 Reino da Hungria;1424 Reino da Hungria
Neuchâtel 6.93 47.0|1400 Condado de Neuchâtel;1412 Condado de Neuchâtel;1424 Condado de Neuchâtel
Caracas -66.9 10.48|1400 Povos indígenas;1412 Povos indígenas;1424 Povos indígenas
Rosário -60.65 -32.95|1400 Puelmapu (mapuches, ranqueles e tehuelch;1412 Puelmapu (mapuches, ranqueles e tehuelch;1424 Puelmapu (mapuches, ranqueles e tehuelch
Brod 18.0 45.1|1400 Reino da Hungria;1412 Reino da Hungria;1424 Reino da Hungria
Thane 72.97 19.2|1400 Sultanato de Guzerate;1412 Sultanato de Guzerate;1424 Sultanato de Guzerate
Bassein 72.83 19.37|1400 Sultanato de Guzerate;1412 Sultanato de Guzerate;1424 Sultanato de Guzerate
Santo_Ângelo -54.26 -28.3|1400 Charruas, chanás e guaranis;1412 Charruas, chanás e guaranis;1424 Charruas, chanás e guaranis
Rivera -55.55 -30.9|1400 Charruas, chanás e guaranis;1412 Charruas, chanás e guaranis;1424 Charruas, chanás e guaranis
Masoller -55.19 -31.16|1400 Charruas, chanás e guaranis;1412 Charruas, chanás e guaranis;1424 Charruas, chanás e guaranis
Encarnação -55.87 -27.3|1400 Mbya;1412 Mbya;1424 Mbya
Gondar 37.46 12.6|1400 Abissínia;1412 Abissínia;1424 Abissínia
Quelimane 36.89 -17.88|1400 Povos bantos;1412 Povos bantos;1424 Povos bantos
Antananarivo 47.52 -18.91|1400 Chefias merinas;1412 Chefias merinas;1424 Chefias merinas
La_Paz -68.15 -16.5|1400 Império Inca;1412 Império Inca;1424 Império Inca
Tartu 26.72 58.38|1400 Bispado de Dor;1412 Bispado de Dor;1424 Bispado de Dor
Cēsis 25.27 57.31|1400 Livônia (Ordem;1412 Livônia (Ordem;1424 Livônia (Ordem
Riga 24.11 56.95|1400 Livônia (Ordem/Arcebispado de Riga;1412 Livônia (Ordem/Arcebispado de Riga;1424 Livônia (Ordem/Arcebispado de Riga
Tallinn 24.75 59.44|1400 Livônia (Ordem;1412 Livônia (Ordem;1424 Livônia (Ordem
Kuressaare 22.49 58.25|1400 Bispado de Ösel;1412 Bispado de Ösel;1424 Bispado de Ösel
Jelgava 23.72 56.65|1400 Livônia (Ordem;1412 Livônia (Ordem;1424 Livônia (Ordem
Vilnius 25.28 54.69|1400 Grão-Ducado da Lit;1412 Grão-Ducado da Lit;1424 Grão-Ducado da Lit
Cracóvia 19.94 50.06|1400 Reino da Pol;1412 Reino da Pol;1424 Reino da Pol
Lviv 24.03 49.84|1400 Reino da Pol;1412 Reino da Pol;1424 Reino da Pol
Kazan 49.12 55.79|1400 Canato de Caz;1412 Canato de Caz;1424 Canato de Caz
Ufa 55.97 54.74|1400 Bashk;1412 Bashk;1424 Bashk
Dithmarschen_Heide 9.1 54.2|1400 República de Dith;1412 República de Dith;1424 República de Dith
Kassel 9.48 51.31|1400 Landgraviato de Hesse;1412 Landgraviato de Hesse;1424 Landgraviato de Hesse
Jever 7.9 53.57|1400 Senhorio de Jever;1412 Senhorio de Jever;1424 Senhorio de Jever
Schwerin 11.41 53.63|1400 Ducado de Mecklemburgo;1412 Ducado de Mecklemburgo;1424 Ducado de Mecklemburgo
Metz 6.18 49.12|1400 Bispados de Metz;1412 Bispados de Metz;1424 Bispados de Metz
Calais 1.86 50.95|1400 Pale de Cal;1412 Pale de Cal;1424 Pale de Cal
Montalcino 11.49 43.06|1400 República de Siena;1412 República de Siena;1424 República de Siena
Quios 26.1 38.37|1400 Quios;1412 Quios;1424 Quios
Ulcinj 19.21 41.93|1400 República de Ven;1412 República de Ven;1424 República de Ven
Lisboa -9.14 38.71|1400 Reino de Portugal;1412 Reino de Portugal;1424 Reino de Portugal
Ahmedabad 72.58 23.02|1400 Sultanato de Guz;1412 Sultanato de Guz;1424 Sultanato de Guz
Madurai 78.12 9.93|1400 Império de Vij;1412 Império de Vij;1424 Império de Vij
Colombo 79.86 6.93|1400 Reino de Kotte/Ceilão;1412 Reino de Kotte/Ceilão;1424 Reino de Kotte/Ceilão
Kotte 79.9 6.89|1400 Reino de Kotte;1412 Reino de Kotte;1424 Reino de Kotte
Mrauk-U 93.19 20.59|1400 Reino de Mrauk;1412 Reino de Mrauk;1424 Reino de Mrauk
Chiang_Mai 98.98 18.79|1400 Reino de Lan Na;1412 Reino de Lan Na;1424 Reino de Lan Na
Ayutthaya 100.57 14.35|1400 Reino de Ayutthaya (Sião);1412 Reino de Ayutthaya (Sião);1424 Reino de Ayutthaya (Sião)
Vientiane 102.6 17.97|1400 Reino de Lan Xang;1412 Reino de Lan Xang;1424 Reino de Lan Xang
Mombaça 39.60 -3.95|1400 Sultanato de Mom;1412 Sultanato de Mom;1424 Sultanato de Mom
Harar 42.12 9.31|1400 Sultanato de Adal;1412 Sultanato de Adal;1424 Sultanato de Adal
Gao -0.04 16.27|1400 Império Songai;1412 Império Songai;1424 Império Songai
Temuco -72.6 -38.74|1400 Wallmapu;1412 Wallmapu;1424 Wallmapu
Ehrenbreitstein 7.615 50.365|1400 Eleitorado de Tré;1412 Eleitorado de Tré;1424 Eleitorado de Tré
Reval 24.75 59.44|1400 Livônia (Ordem Teutônica);1412 Livônia (Ordem Teutônica);1424 Livônia (Ordem Teutônica)
Põltsamaa 25.97 58.65|1400 Livônia (Ordem Teutônica);1412 Livônia (Ordem Teutônica);1424 Livônia (Ordem Teutônica)
Udaipur 73.71 24.58|1400 Reinos rajputes (Mewar, Marwar, Amber e ;1412 Reinos rajputes (Mewar, Marwar, Amber e ;1424 Reinos rajputes (Mewar, Marwar, Amber e 
Angol -72.7 -37.8|1400 Wallmapu (mapuches independentes);1412 Wallmapu (mapuches independentes);1424 Wallmapu (mapuches independentes)
Viljandi 25.6 58.36|1400 Livônia (Ordem Teutônica);1412 Livônia (Ordem Teutônica);1424 Livônia (Ordem Teutônica)
Pärnu 24.5 58.39|1400 Bispado de Ösel-Wiek;1412 Bispado de Ösel-Wiek;1424 Bispado de Ösel-Wiek
Amboina 128.18 -3.7|1400 Molucas (Ternate, Tidore e outros);1412 Molucas (Ternate, Tidore e outros);1424 Molucas (Ternate, Tidore e outros)
Mergui 98.6 12.44|1400 Reino de Ayutthaya (Sião);1412 Reino de Ayutthaya (Sião);1424 Reino de Ayutthaya (Sião)
Osorno -73.14 -40.57|1400 Wallmapu (mapuches independentes);1412 Wallmapu (mapuches independentes);1424 Wallmapu (mapuches independentes)
Mirandola 11.07 44.89|1400 Condado de Mirandola;1412 Condado de Mirandola;1424 Condado de Mirandola
Savanur 75.33 14.97|1400 Império de Vijayanagara;1412 Império de Vijayanagara;1424 Império de Vijayanagara
Lassa 91.1 29.65|1400 Tibete (Rinpungpa);1412 Tibete (Rinpungpa);1424 Tibete (Rinpungpa)
Gingee 79.42 12.25|1400 Império de Vijayanagara;1412 Império de Vijayanagara;1424 Império de Vijayanagara
Vellore 79.13 12.92|1400 Império de Vijayanagara;1412 Império de Vijayanagara;1424 Império de Vijayanagara
Lhasa 91.1 29.65|1400 Tibete (Rinpungpa);1412 Tibete (Rinpungpa);1424 Tibete (Rinpungpa)
Vinnytsia 28.47 49.23|1400 Grão-Ducado da Lituânia;1412 Grão-Ducado da Lituânia;1424 Grão-Ducado da Lituânia
Kolar 78.13 13.14|1400 Império de Vijayanagara;1412 Império de Vijayanagara;1424 Império de Vijayanagara
Pereiaslav 31.45 50.07|1400 Grão-Ducado da Lituânia;1412 Grão-Ducado da Lituânia;1424 Grão-Ducado da Lituânia
Chyhyryn 32.66 49.08|1400 Grão-Ducado da Lituânia;1412 Grão-Ducado da Lituânia;1424 Grão-Ducado da Lituânia
Bratslav 28.94 48.82|1400 Grão-Ducado da Lituânia;1412 Grão-Ducado da Lituânia;1424 Grão-Ducado da Lituânia
Bila_Tserkva 30.11 49.8|1400 Grão-Ducado da Lituânia;1412 Grão-Ducado da Lituânia;1424 Grão-Ducado da Lituânia
Kyiv 30.52 50.45|1400 Grão-Ducado da Lituânia;1412 Grão-Ducado da Lituânia;1424 Grão-Ducado da Lituânia
Poltava 34.55 49.59|1400 Grão-Ducado da Lituânia;1412 Grão-Ducado da Lituânia;1424 Grão-Ducado da Lituânia
Madras 80.27 13.08|1400 Império de Vijayanagara;1412 Império de Vijayanagara;1424 Império de Vijayanagara
Gurramkonda 78.58 13.78|1400 Império de Vijayanagara;1412 Império de Vijayanagara;1424 Império de Vijayanagara
Kadapa 78.82 14.47|1400 Império de Vijayanagara;1412 Império de Vijayanagara;1424 Império de Vijayanagara
Arcot 79.33 12.9|1400 Império de Vijayanagara;1412 Império de Vijayanagara;1424 Império de Vijayanagara
Mangalore 74.86 12.88|1400 Império de Vijayanagara;1412 Império de Vijayanagara;1424 Império de Vijayanagara
Minsk 27.57 53.9|1400 Grão-Ducado da Lituânia;1412 Grão-Ducado da Lituânia;1424 Grão-Ducado da Lituânia
Thanjavur 79.13 10.79|1400 Império de Vijayanagara;1412 Império de Vijayanagara;1424 Império de Vijayanagara
Hofuf 49.58 25.38|1400 Tribos árabes;1412 Tribos árabes;1424 Tribos árabes
Ramanathapuram 78.83 9.37|1400 Império de Vijayanagara;1412 Império de Vijayanagara;1424 Império de Vijayanagara
Nikopol 34.4 47.57|1400 Campos Selvagens (estepe);1412 Campos Selvagens (estepe);1424 Campos Selvagens (estepe)
Surat 72.83 21.2|1400 Sultanato de Guzerate;1412 Sultanato de Guzerate;1424 Sultanato de Guzerate
Bharuch 72.99 21.7|1400 Sultanato de Guzerate;1412 Sultanato de Guzerate;1424 Sultanato de Guzerate
Savannah -81.09 32.08|1400 Chefias mississipianas (Coosa e outras);1412 Chefias mississipianas (Coosa e outras);1424 Chefias mississipianas (Coosa e outras)
Pensacola -87.2 30.42|1400 None;1412 None;1424 None
Rajpipla 73.5 21.87|1400 Sultanato de Guzerate;1412 Sultanato de Guzerate;1424 Sultanato de Guzerate
Jaipur 75.79 26.91|1400 Reinos rajputes (Mewar, Marwar, Amber e ;1412 Reinos rajputes (Mewar, Marwar, Amber e ;1424 Reinos rajputes (Mewar, Marwar, Amber e 
Tiruchirappalli 78.7 10.8|1400 Império de Vijayanagara;1412 Império de Vijayanagara;1424 Império de Vijayanagara
Karikal 79.83 10.92|1400 Império de Vijayanagara;1412 Império de Vijayanagara;1424 Império de Vijayanagara
Mysore 76.64 12.3|1400 Império de Vijayanagara;1412 Império de Vijayanagara;1424 Império de Vijayanagara
Bednur 75.03 13.82|1400 Império de Vijayanagara;1412 Império de Vijayanagara;1424 Império de Vijayanagara
Gorkha 84.63 28.0|1400 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1412 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1424 Reinos Chaubisi (Lamjung, Tanahun, Palpa
Chitradurga 76.4 14.23|1400 Império de Vijayanagara;1412 Império de Vijayanagara;1424 Império de Vijayanagara
Montgomery -86.3 32.38|1400 Chefias mississipianas (Coosa e outras);1412 Chefias mississipianas (Coosa e outras);1424 Chefias mississipianas (Coosa e outras)
Mendoza -68.84 -32.89|1400 Puelmapu (mapuches, ranqueles e tehuelch;1412 Puelmapu (mapuches, ranqueles e tehuelch;1424 Puelmapu (mapuches, ranqueles e tehuelch
Ferrara 11.62 44.84|1400 Ducado de Ferrara;1412 Ducado de Ferrara;1424 Ducado de Ferrara
Akhaltsikhe 42.98 41.64|1400 Atabegado;1412 Atabegado;1424 Atabegado
Burhanpur 76.23 21.31|1400 Sultanato de Kha;1412 Sultanato de Kha;1424 Sultanato de Kha
Huế 107.59 16.46|1400 Đại Việt (din;1412 Đại Việt (din;1424 Đại Việt (din
Luanda 13.24 -8.84|1400 Reino do Congo;1412 Reino do Congo;1424 Reino do Congo
San_Luis_Potosí -100.98 22.15|1400 Grande Chich;1412 Grande Chich;1424 Grande Chich
Aquisgrano_Rheinberg 6.6 51.55|1400 Eleitorado de Col;1412 Eleitorado de Col;1424 Eleitorado de Col
Göttingen 9.93 51.53|1400 Principado de Cal;1412 Principado de Cal;1424 Principado de Cal
Osterode 10.25 51.73|1400 Principado de Gru;1412 Principado de Gru;1424 Principado de Gru
Rheinberg 6.6 51.55|1400 Eleitorado de Colônia;1412 Eleitorado de Colônia;1424 Eleitorado de Colônia
Hetu_Ala 124.87 41.7|1400 Tribos jurchéns;1412 Tribos jurchéns;1424 Tribos jurchéns
Hanôver 9.73 52.37|1400 Principado de Calenberg-Göttingen;1412 Principado de Calenberg-Göttingen;1424 Principado de Calenberg-Göttingen
Bogor 106.8 -6.6|1400 Reino da Sunda (Pajajaran);1412 Reino da Sunda (Pajajaran);1424 Reino da Sunda (Pajajaran)
Olivença -7.1 38.68|1400 Reino de Portugal;1412 Reino de Portugal;1424 Reino de Portugal
Fort-Dauphin 46.98 -25.0|1400 Povos e chefias de Madagascar;1412 Povos e chefias de Madagascar;1424 Povos e chefias de Madagascar
Santa_Fé -105.94 35.69|1400 Pewa;1412 Pewa;1424 Pewa
Québec -71.21 46.81|1400 Caçadores-coletores da floresta subártic;1412 Caçadores-coletores da floresta subártic;1424 Caçadores-coletores da floresta subártic
Kumasi -1.62 6.69|1400 Estados acãs do interior;1412 Estados acãs do interior;1424 Estados acãs do interior
El_Fasher 25.35 13.63|1400 Reino Tunjur (Darfur);1412 Reino Tunjur (Darfur);1424 Reino Tunjur (Darfur)
Abomei 1.99 7.19|1400 Chefias do planalto de Abomé;1412 Chefias do planalto de Abomé;1424 Chefias do planalto de Abomé
Edimburgo -3.19 55.95|1400 Reino da Esc;1412 Reino da Esc;1424 Reino da Esc
Londres -0.13 51.5|1400 Reino da Ing;1412 Reino da Ing;1424 Reino da Ing
Vercelli 8.42 45.32|1400 Ducado de Sab;1412 Ducado de Sab;1424 Ducado de Sab
Heidelberg 8.69 49.41|1400 Eleitorado do Pal;1412 Eleitorado do Pal;1424 Eleitorado do Pal
Donauwörth 10.78 48.72|1400 Cidade Livre de Don;1412 Cidade Livre de Don;1424 Cidade Livre de Don
Asirgarh 76.29 21.47|1400 Sultanato de Kha;1412 Sultanato de Kha;1424 Sultanato de Kha
Agartala 91.28 23.83|1400 Reino de Trip;1412 Reino de Trip;1424 Reino de Trip
Shigatse 88.88 29.27|1400 Tibete;1412 Tibete;1424 Tibete
Shenyang 123.43 41.8|1400 Dinastia Ming;1412 Dinastia Ming;1424 Dinastia Ming
Tainan 120.2 23.0|1400 Povos indígenas de T/Povos aborígenes;1412 Povos indígenas de T/Povos aborígenes;1424 Povos indígenas de T/Povos aborígenes
Benguela 13.4 -12.58|1400 Povos bantos;1412 Povos bantos;1424 Povos bantos
Arguim -16.45 20.6|1400 Arguim (P;1412 Arguim (P;1424 Arguim (P
Yeniseysk 92.17 58.45|1400 Povos da Sibéria (evenques, iacutos, sam;1412 Povos da Sibéria (evenques, iacutos, sam;1424 Povos da Sibéria (evenques, iacutos, sam
Annapolis_Royal -65.4 44.75|1400 Mi'kma'ki (mi'kmaq);1412 Mi'kma'ki (mi'kmaq);1424 Mi'kma'ki (mi'kmaq)
Port_Royal_Acádia -65.5 44.75|1400 Mi'kma'ki (mi'kmaq);1412 Mi'kma'ki (mi'kmaq);1424 Mi'kma'ki (mi'kmaq)
Port_Royal -65.5 44.75|1400 Mi'kma'ki (mi'kmaq);1412 Mi'kma'ki (mi'kmaq);1424 Mi'kma'ki (mi'kmaq)
Berlim 13.4 52.52|1400 Eleitorado de Brandemburgo;1412 Eleitorado de Brandemburgo;1424 Eleitorado de Brandemburgo
Georgetown -58.16 6.81|1400 Povos indígenas;1412 Povos indígenas;1424 Povos indígenas
Fushun 123.92 41.87|1400 Dinastia Ming;1412 Dinastia Ming;1424 Dinastia Ming
Bone 120.25 -4.54|1400 Reino de Bone;1412 Reino de Bone;1424 Reino de Bone
Frankenthal 8.35 49.53|1400 Eleitorado do Pal;1412 Eleitorado do Pal;1424 Eleitorado do Pal
Amberg 11.86 49.44|1400 Eleitorado do Palatinado;1412 Eleitorado do Palatinado;1424 Eleitorado do Palatinado
Mogúncia 8.27 50.0|1400 Eleitorado de Mog;1412 Eleitorado de Mog;1424 Eleitorado de Mog
Würzburg 9.93 49.79|1400 Principado-Bispado de W;1412 Principado-Bispado de W;1424 Principado-Bispado de W
Magdeburgo 11.63 52.13|1400 Arcebispado de Mag;1412 Arcebispado de Mag;1424 Arcebispado de Mag
Wismar 11.46 53.89|1400 Ducado de Meck;1412 Ducado de Meck;1424 Ducado de Meck
Güstrow 12.18 53.8|1400 Ducado de Meck;1412 Ducado de Meck;1424 Ducado de Meck
Bremervörde 9.14 53.48|1400 Príncipe-Arc;1412 Príncipe-Arc;1424 Príncipe-Arc
Aarhus 10.15 56.16|1400 Dinamarca-N;1412 Dinamarca-N;1424 Dinamarca-N
La_Rochelle -1.15 46.16|1400 Reino da França;1412 Reino da França;1424 Reino da França
Tsaparang 79.67 31.48|1400 Reino de Guge;1412 Reino de Guge;1424 Reino de Guge
Kaiyuan 124.04 42.54|1400 Dinastia Ming;1412 Dinastia Ming;1424 Dinastia Ming
Jinzhou 121.13 41.1|1400 Dinastia Ming;1412 Dinastia Ming;1424 Dinastia Ming
Keelung 121.74 25.13|1400 Povos indígenas de T/Povos aborígenes;1412 Povos indígenas de T/Povos aborígenes;1424 Povos indígenas de T/Povos aborígenes
Ilha_de_Moçambique 40.72 -15.03|1400 *;1412 *;1424 *
Plymouth_MA -70.67 41.96|1400 Povos algonquinos do litoral (powhatans,;1412 Povos algonquinos do litoral (powhatans,;1424 Povos algonquinos do litoral (powhatans,
Boston -71.06 42.36|1400 Povos algonquinos do litoral (powhatans,;1412 Povos algonquinos do litoral (powhatans,;1424 Povos algonquinos do litoral (powhatans,
Nova_Amsterdã -73.98 40.75|1400 Lenapes;1412 Lenapes;1424 Lenapes
Yakutsk 129.73 62.03|1400 Povos da Sibéria (evenques, iacutos, sam;1412 Povos da Sibéria (evenques, iacutos, sam;1424 Povos da Sibéria (evenques, iacutos, sam
Landau 8.12 49.2|1400 Cidade Livre de Land;1412 Cidade Livre de Land;1424 Cidade Livre de Land
Quilengues 14.08 -14.08|1400 Povos bantos;1412 Povos bantos;1424 Povos bantos
Caconda 15.06 -13.74|1400 Povos bantos;1412 Povos bantos;1424 Povos bantos
Colmar 7.36 48.08|1400 Alsácia (bispado de Estrasburgo, Décapol;1412 Alsácia (bispado de Estrasburgo, Décapol;1424 Alsácia (bispado de Estrasburgo, Décapol
Philippsburg 8.45 49.23|1400 Principado-Bispado de Esp;1412 Principado-Bispado de Esp;1424 Principado-Bispado de Esp
Tobago -60.7 11.23|1400 Tobago (caribes);1412 Tobago (caribes);1424 Tobago (caribes)
Erfurt 11.03 50.98|1400 Cidade de E;1412 Cidade de E;1424 Cidade de E
Mannheim 8.47 49.49|1400 Eleitorado do Palatinado;1412 Eleitorado do Palatinado;1424 Eleitorado do Palatinado
Saarbrücken 7.0 49.24|1400 Condados de Nassau;1412 Condados de Nassau;1424 Condados de Nassau
Nova_York -73.95 40.72|1400 Lenapes;1412 Lenapes;1424 Lenapes
Braunau 13.04 48.26|1400 Ducado da Baviera;1412 Ducado da Baviera;1424 Ducado da Baviera
Montreal_ -73.6 45.5|1400 Caçadores-coletores da floresta subártic;1412 Caçadores-coletores da floresta subártic;1424 Caçadores-coletores da floresta subártic
Frankfurt 8.68 50.11|1400 Cidade Livre;1412 Cidade Livre;1424 Cidade Livre
Urumqi 87.6 43.8|1400 Oirates (dörbetes, torgutes, khoshut e z;1412 Oirates (dörbetes, torgutes, khoshut e z;1424 Oirates (dörbetes, torgutes, khoshut e z
Montreal -73.57 45.5|1400 Caçadores-coletores da floresta subártic;1412 Caçadores-coletores da floresta subártic;1424 Caçadores-coletores da floresta subártic
Pointe-à-Pitre -61.53 16.24|1400 Caribes;1412 Caribes;1424 Caribes
Kinmen 118.37 24.45|1400 Dinastia Ming;1412 Dinastia Ming;1424 Dinastia Ming
Hong_Kong 114.15 22.35|1400 Dinastia Ming;1412 Dinastia Ming;1424 Dinastia Ming
Palembang 104.75 -2.98|1400 Reino de Palembang;1412 Reino de Palembang;1424 Reino de Palembang
Guastalla 10.65 44.92|1400 Condado de Gua;1412 Condado de Gua;1424 Condado de Gua
Halberstadt 11.05 51.9|1400 Principado-Bispado de Halb;1412 Principado-Bispado de Halb;1424 Principado-Bispado de Halb
Dege 98.58 31.81|1400 Kham;1412 Kham;1424 Kham
Kunming 102.71 25.05|1400 Dinastia Ming;1412 Dinastia Ming;1424 Dinastia Ming
Guiyang 106.7 26.6|1400 Dinastia Ming;1412 Dinastia Ming;1424 Dinastia Ming
Guilin 110.28 25.28|1400 Dinastia Ming;1412 Dinastia Ming;1424 Dinastia Ming
Zhoushan 122.1 30.05|1400 Dinastia Ming;1412 Dinastia Ming;1424 Dinastia Ming
Xiamen_45 118.1 24.5|1400 Dinastia Ming;1412 Dinastia Ming;1424 Dinastia Ming
Santa_Cruz_45 -64.75 17.73|1400 None;1412 None;1424 None
Xiamen 118.1 24.47|1400 Dinastia Ming;1412 Dinastia Ming;1424 Dinastia Ming
Santa_Cruz -64.75 17.73|1400 None;1412 None;1424 None
Bremen_Stade 9.47 53.6|1400 Príncipe-Arcebispado d;1412 Príncipe-Arcebispado d;1424 Príncipe-Arcebispado d
Nizhnekolymsk 160.9 68.5|1400 Povos da Sibéria (even;1412 Povos da Sibéria (even;1424 Povos da Sibéria (even
Xining 101.77 36.62|1400 Dinastia Ming;1412 Dinastia Ming;1424 Dinastia Ming
Castries -60.99 14.01|1400 Caribes;1412 Caribes;1424 Caribes
Richmond -77.44 37.54|1400 Povos algonquinos do l;1412 Povos algonquinos do l;1424 Povos algonquinos do l
Aberdeen -2.15 57.15|1400 Reino da Esc;1412 Reino da Esc;1424 Reino da Esc
Orange 4.81 44.14|1400 Principado de Or;1412 Principado de Or;1424 Principado de Or
Copenhague_45 12.53 55.67|1400 Dinamarca-N;1412 Dinamarca-N;1424 Dinamarca-N
Malmö 13.05 55.58|1400 Dinamarca-N;1412 Dinamarca-N;1424 Dinamarca-N
Trondheim 10.4 63.4|1400 Dinamarca-N;1412 Dinamarca-N;1424 Dinamarca-N
Chita 113.5 52.05|1400 Transba;1412 Transba;1424 Transba
Ha_Tinh 105.88 18.34|1400 Đại Việt (d;1412 Đại Việt (d;1424 Đại Việt (d
Cidade_do_Cabo 18.45 -33.95|1400 Povos cois;1412 Povos cois;1424 Povos cois
Paramaribo -55.2 5.82|1400 Povos da Gui;1412 Povos da Gui;1424 Povos da Gui
Erie_PA -80.08 42.1|1400 Eries;1412 Eries;1424 Eries
Nerchinsk 116.55 51.98|1400 Transbai;1412 Transbai;1424 Transbai
Caiena -52.33 4.92|1400 Povos da Gui;1412 Povos da Gui;1424 Povos da Gui
Perth -3.43 56.4|1400 Reino da Esc;1412 Reino da Esc;1424 Reino da Esc
Saint-Louis -16.5 16.03|1400 Povos e che;1412 Povos e che;1424 Povos e che
Heraclião 25.13 35.33|1400 República de V;1412 República de V;1424 República de V
Dinant 4.92 50.255|1400 Principado-Bispado de L;1412 Principado-Bispado de L;1424 Principado-Bispado de L
Estrasburgo 7.75 48.58|1400 Cidade Livre;1412 Cidade Livre;1424 Cidade Livre
Zweibrücken 7.36 49.25|1400 Ducado do Pal;1412 Ducado do Pal;1424 Ducado do Pal
Halle 11.97 51.48|1400 Arcebispado;1412 Arcebispado;1424 Arcebispado
Brunsvique 10.52 52.27|1400 Cidade de B;1412 Cidade de B;1424 Cidade de B
Oldenburg 8.21 53.14|1400 Condado de Old;1412 Condado de Old;1424 Condado de Old
Khotyn 26.49 48.51|1400 Principado da Mol;1412 Principado da Mol;1424 Principado da Mol
Hualien 121.55 23.98|1400 Povos indígenas de T;1412 Povos indígenas de T;1424 Povos indígenas de T
Guam 144.79 13.45|1400 Guam (c;1412 Guam (c;1424 Guam (c
Filadélfia -75.17 39.98|1400 Lenapes;1412 Lenapes;1424 Lenapes
Cafayate -65.98 -26.07|1400 Vales;1412 Vales;1424 Vales
Ayawaso -0.28 5.68|1400 Reino de Acra;1412 Reino de Acra;1424 Reino de Acra
Bulawayo 28.58 -20.15|1400 Reino de Butua;1412 Reino de Butua;1424 Reino de Butua
Dubrovnik 18.1 42.65|1400 República de Rag;1412 República de Rag;1424 República de Rag
Corfu 19.9 39.6|1400 República de Ven;1412 República de Ven;1424 República de Ven
Tessalônica 22.95 40.65|1400 Império Oto;1412 Império Oto;1424 Império Oto
Iași 27.59 47.16|1400 Principado da Mol;1412 Principado da Mol;1424 Principado da Mol
Bucareste 26.1 44.43|1400 Principado da Val;1412 Principado da Val;1424 Principado da Val
Abakan 91.4 53.7|1400 Quirguizes;1412 Quirguizes;1424 Quirguizes
Saigon 106.7 10.78|1400 Reino do Camb;1412 Reino do Camb;1424 Reino do Camb
Havana -82.38 23.13|1400 Cuba/Capitania;1412 Cuba/Capitania;1424 Cuba/Capitania
Hotin 26.49 48.51|1400 Principado da Moldávia;1412 Principado da Moldávia;1424 Principado da Moldávia
Petropavlovsk-Kamchatski 158.65 53.02|1400 Itelmenes;1412 Itelmenes;1424 Itelmenes
Bencoolen 102.26 -3.8|1400 Sumatra;1412 Sumatra;1424 Sumatra
Lexington -84.5 38.04|1400 Vale do Ohio;1412 Vale do Ohio;1424 Vale do Ohio
Columbus -83.0 39.96|1400 Vale do Ohio;1412 Vale do Ohio;1424 Vale do Ohio
Barcelonnette 6.65 44.39|1400 Ducado de Sab;1412 Ducado de Sab;1424 Ducado de Sab
Liège 5.57 50.64|1400 Principado-Bispado de Liège;1412 Principado-Bispado de Liège;1424 Principado-Bispado de Liège
Celle 10.08 52.62|1400 Principado de Lun;1412 Principado de Lun;1424 Principado de Lun
Quedlinburg 11.15 51.79|1400 Estados men;1412 Estados men;1424 Estados men
Nordhausen 10.79 51.5|1400 Estados men;1412 Estados men;1424 Estados men
Luang_Prabang 102.14 19.89|1400 Reino de Lan;1412 Reino de Lan;1424 Reino de Lan
Paramushir 155.8 50.35|1400 Ainus;1412 Ainus;1424 Ainus
Simushir 152.0 47.0|1400 Ainus;1412 Ainus;1424 Ainus
Kunashir 145.9 44.15|1400 Ainus;1412 Ainus;1424 Ainus
Kythira 23.0 36.2|1400 República de Ven;1412 República de Ven;1424 República de Ven
Nassau -77.35 25.06|1400 Bahamas;1412 Bahamas;1424 Bahamas
Ha_Tien 104.49 10.38|1400 Reino do Cam;1412 Reino do Cam;1424 Reino do Cam
Champasak 105.87 14.89|1400 Reino de Lan;1412 Reino de Lan;1424 Reino de Lan
Anadyr 177.0 64.8|1400 Chukotka;1412 Chukotka;1424 Chukotka
Barnaul 83.77 53.35|1400 Altai;1412 Altai;1424 Altai
Iqaluit -68.52 63.75|1400 Inuítes;1412 Inuítes;1424 Inuítes
Kuujjuaq -68.4 58.1|1400 Innus;1412 Innus;1424 Innus
Hanau 8.92 50.13|1400 Condado de Han;1412 Condado de Han;1424 Condado de Han
Craiova 23.8 44.32|1400 Principado da Val;1412 Principado da Val;1424 Principado da Val
Trivandrum 76.94 8.52|1400 Reino de Ven;1412 Reino de Ven;1424 Reino de Ven
Bhawanipatna 83.16 19.91|1400 Reino de Kal;1412 Reino de Kal;1424 Reino de Kal
Vĩnh_Long 105.97 10.25|1400 Reino do Cam;1412 Reino do Cam;1424 Reino do Cam
Cần_Thơ 105.78 10.04|1400 Reino do Cam;1412 Reino do Cam;1424 Reino do Cam
Allada 2.15 6.66|1400 Reino de All;1412 Reino de All;1424 Reino de All
Labé -12.28 11.32|1400 Povos;1412 Povos;1424 Povos
Riad 46.72 24.63|1400 Tribos;1412 Tribos;1424 Tribos
Natchez -91.4 31.56|1400 Natchez;1412 Natchez;1424 Natchez
Vila_Boa_de_Goiás -50.14 -15.93|1400 Povos;1412 Povos;1424 Povos
Nuuk -51.74 64.18|1400 Groenlândia (in;1412 Groenlândia (in;1424 Groenlândia (in
Swellendam 20.44 -34.02|1400 Povos coi;1412 Povos coi;1424 Povos coi
Bakhchysarai 33.86 44.75|1400 Canato da Crim;1412 Canato da Crim;1424 Canato da Crim
Kottayam 76.52 9.59|1400 Principados do c;1412 Principados do c;1424 Principados do c
Ras_al-Khaimah 55.96 25.78|1400 Xeicados;1412 Xeicados;1424 Xeicados
Kyebi -0.55 6.17|1400 Estados ak;1412 Estados ak;1424 Estados ak
Rio_Grande -52.1 -32.03|1400 Povos/Charrua/Minuano;1412 Povos/Charrua/Minuano;1424 Povos/Charrua/Minuano
Nioro -9.59 15.23|1400 Povos/Tribos;1412 Povos/Tribos;1424 Povos/Tribos
Porto_Alegre -51.23 -30.03|1400 Povos;1412 Povos;1424 Povos
Syracuse -76.15 43.05|1400 Confederação Haud;1412 Confederação Haud;1424 Confederação Haud
Echota -84.2 35.5|1400 Nação Cher;1412 Nação Cher;1424 Nação Cher
Victoria_SC 55.45 -4.62|1400 */-;1412 */-;1424 */-
Port_Stanley -59.79 -51.52|1400 */-/Ilhas Mal;1412 */-/Ilhas Mal;1424 */-/Ilhas Mal
Veneza 12.33 45.44|1400 República de Ven;1412 República de Ven;1424 República de Ven
Lucca 10.5 43.84|1400 República de Luc;1412 República de Luc;1424 República de Luc
Roma 12.48 41.89|1400 Estados Papais;1412 Estados Papais;1424 Estados Papais
Berna 7.45 46.95|1400 Antiga Conf;1412 Antiga Conf;1424 Antiga Conf
Salzburgo 13.04 47.8|1400 Principado-Arce;1412 Principado-Arce;1424 Principado-Arce
Nuremberg 11.08 49.45|1400 Cidade Livre Imperial de Nur;1412 Cidade Livre Imperial de Nur;1424 Cidade Livre Imperial de Nur
Hamburgo 10.0 53.55|1400 Cidade Livre;1412 Cidade Livre;1424 Cidade Livre
Douglas -4.48 54.15|1400 Senhorio de Man;1412 Senhorio de Man;1424 Senhorio de Man
Melitopol 35.37 46.85|1400 Canato da Cri;1412 Canato da Cri;1424 Canato da Cri
Leh 77.58 34.16|1400 Reino de Lad;1412 Reino de Lad;1424 Reino de Lad
Bhuj 69.67 23.25|1400 Reino de Kut;1412 Reino de Kut;1424 Reino de Kut
Ranchi 85.33 23.36|1400 Chefias;1412 Chefias;1424 Chefias
Jabalpur 79.95 23.17|1400 Reino de Gar;1412 Reino de Gar;1424 Reino de Gar
Jagdalpur 82.02 19.08|1400 Reino de Bas;1412 Reino de Bas;1424 Reino de Bas
Jumla 82.18 29.27|1400 Reinos Bai;1412 Reinos Bai;1424 Reinos Bai
Almora 79.66 29.6|1400 Reino de Kum;1412 Reino de Kum;1424 Reino de Kum
Imphal 93.94 24.81|1400 Reino de Man;1412 Reino de Man;1424 Reino de Man
Bangcoc 100.5 13.75|1400 Reino de Ayu;1412 Reino de Ayu;1424 Reino de Ayu
Patani 101.27 6.87|1400 Reino de Ayu/Sultanato de Pat;1412 Reino de Ayu/Sultanato de Pat;1424 Reino de Ayu/Sultanato de Pat
Phnom_Penh 104.92 11.56|1400 Reino do Cam;1412 Reino do Cam;1424 Reino do Cam
Penang 100.33 5.41|1400 Kedah;1412 Kedah;1424 Kedah
Banyuwangi 114.37 -8.22|1400 Reino de Bla;1412 Reino de Bla;1424 Reino de Bla
Naha 127.68 26.21|1400 Reino de Ry/Reino das Ry/Ryukyu;1412 Reino de Ry/Reino das Ry/Ryukyu;1424 Reino de Ry/Reino das Ry/Ryukyu
Murzuq 13.92 25.92|1400 Fezzan;1412 Fezzan;1424 Fezzan
Kilwa 39.51 -8.96|1400 Sultanato de Kil;1412 Sultanato de Kil;1424 Sultanato de Kil
Oió 3.93 7.85|1400 Império de Oió;1412 Império de Oió;1424 Império de Oió
Kano 8.52 12.0|1400 Estados hau;1412 Estados hau;1424 Estados hau
Graaff-Reinet 24.53 -32.25|1400 Povos/Khoi/San;1412 Povos/Khoi/San;1424 Povos/Khoi/San
Chattanooga -85.31 35.05|1400 Reserva/Nação Che;1412 Reserva/Nação Che;1424 Reserva/Nação Che
San_Francisco -122.42 37.77|1400 */-;1412 */-;1424 */-
San_Diego -117.16 32.72|1400 */-;1412 */-;1424 */-
Kingston -76.79 17.97|1400 Jamaica/Índias Ocid;1412 Jamaica/Índias Ocid;1424 Jamaica/Índias Ocid
Sydney 151.21 -33.87|1400 Povos;1412 Povos;1424 Povos
Alice_Springs 133.88 -23.7|1400 Arrernte;1412 Arrernte;1424 Arrernte
Auckland 174.76 -36.85|1400 Nova Zel;1412 Nova Zel;1424 Nova Zel
Honolulu -157.86 21.31|1400 Reino/Reinos/Ilhas Hav;1412 Reino/Reinos/Ilhas Hav;1424 Reino/Reinos/Ilhas Hav
Papeete -149.57 -17.54|1400 Taiti/Reino/Povos;1412 Taiti/Reino/Povos;1424 Taiti/Reino/Povos'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in re.split(r';(?! )',r):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q in('-','*None') if x in('*','-') else q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
