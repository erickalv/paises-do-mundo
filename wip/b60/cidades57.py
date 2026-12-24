"""Prova do bloco 1375-1399: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades57.py [b57-formas.json]"""
import json,re,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b57-formas.json')); S=[s for s in S if s['y0']<=1885]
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
T='''Paris 2.35 48.86|1375 Reino da Fra;1399 Reino da Fra
Bordeaux -.58 44.84|1375 Guiena;1399 Guiena
Évreux 1.15 49.02|1375 Normandia (Car;1377 Normandia (Car;1378 Reino da Fra
Cherbourg -1.62 49.63|1377 Normandia (Car;1378 Cherbourg (Ing;1392 Cherbourg (Ing;1393 Cherbourg (Nav;1399 Cherbourg (Nav
Brest -4.49 48.39|1375 Brest (Ing;1396 Brest (Ing;1397 Ducado da Bre
Rennes -1.68 48.11|1375 Bretanha (ocu;1378 Bretanha (ocu;1379 Ducado da Bre;1399 Ducado da Bre
Montpellier 3.88 43.61|1375 Montpellier (Nav;1377 Montpellier (Nav;1378 Reino da Fra
Arras 2.78 50.29|1375 Artois e;1381 Artois e;1382 Condado de Flandres;1383 Condado de Flandres;1384 Estado Borg
Gante 3.72 51.05|1375 Condado de Flandres;1383 Condado de Flandres;1384 Estado Borg;1399 Estado Borg
Dijon 5.04 47.32|1375 Estado Borg;1399 Estado Borg
Besançon_Dole 5.49 47.1|1375 Artois e;1382 Condado de Flandres;1384 Estado Borg
Luxemburgo 6.13 49.61|1375 Ducado de Luxemburgo (Venceslau I);1382 Ducado de Luxemburgo (Venceslau I);1383 Ducado de Luxemburgo (rei;1388 Ducado de Luxemburgo (Jobst
Bruxelas 4.35 50.85|1375 Ducado de Brab;1399 Ducado de Brab
Arnhem 5.91 51.98|1375 Ducado de Gueldres;1392 Ducado de Gueldres;1393 Ducados de Gueldres
Jülich 6.36 50.92|1375 Ducado de Jül;1392 Ducado de Jül;1393 Ducados de Gueldres
Praga 14.42 50.09|1375 Reino da Boêmia;1399 Reino da Boêmia
Görlitz 14.98 51.15|1376 Reino da Boêmia;1377 Ducado de Gör;1395 Ducado de Gör;1396 Reino da Boêmia
Brno 16.61 49.2|1375 Margraviato da Mor;1399 Margraviato da Mor
Viena 16.37 48.21|1375 Terras dos Hab;1379 Ducado da Áustria (Alberto III);1394 Ducado da Áustria (Alberto III);1395 Ducado da Áustria (Alberto IV
Graz 15.44 47.07|1375 Terras dos Hab;1379 Áustria Int;1385 Áustria Int;1386 Terras dos Hab
Innsbruck 11.39 47.27|1375 Terras dos Hab;1379 Áustria Int;1386 Terras dos Hab;1395 Tirol
Trieste 13.77 45.65|1375 República de Ven;1377 República de Ven;1378 Patriarcado;1381 Patriarcado;1382 Áustria Int
Sempach 8.19 47.14|1385 Áustria Int;1386 Antiga Conf
Glarus 9.07 47.04|1387 Terras dos Hab;1388 Antiga Conf
Erfurt_Gota 10.71 50.95|1375 Turíngia e;1381 Turíngia e;1382 Landgraviato da Tur
Meissen 13.47 51.16|1375 Turíngia e;1381 Turíngia e;1382 Margraviato de Mei
Munique 11.58 48.14|1375 Ducado da Baviera (Est;1391 Ducado da Baviera (Est
Lüneburg 10.41 53.25|1375 Lüneburg (dis;1387 Lüneburg (dis
Estocolmo 18.06 59.33|1375 Reino da Suécia;1388 Reino da Suécia;1389 Estocolmo (par;1394 Estocolmo (par;1395 Estocolmo (Liga;1397 Estocolmo (Liga;1398 Suécia (União
Visby 18.3 57.63|1375 Reino da Din;1393 Dinamarca-Nor;1394 Gotlândia (Irm;1397 Gotlândia (Irm;1398 Gotlândia (Ord
Malmö 13.0 55.6|1375 Castelos;1384 Castelos;1385 Dinamarca-Nor
Bergen 5.33 60.39|1375 Reino da Noruega (Haa;1379 Reino da Noruega (Haa
Lochmaben -3.44 55.13|1375 Reino da Ing;1383 Reino da Ing;1384 Reino da Esc
Milão 9.19 45.46|1375 Senhorio de Mil;1394 Senhorio de Mil;1395 Ducado de Mil
Verona 11.0 45.44|1375 Senhorio de Ver;1386 Senhorio de Ver;1387 Senhorio de Mil;1395 Ducado de Mil
Pádua 11.88 45.41|1387 Senhorio de Pád;1388 Senhorio de Mil;1389 Senhorio de Mil;1390 Senhorio de Pád
Treviso 12.24 45.67|1380 República de Ven;1381 Áustria Int;1383 Áustria Int;1384 Senhorio de Pád;1387 Senhorio de Pád;1388 República de Ven
Belluno 12.21 46.14|1375 Terras dos Hab;1385 Áustria Int;1386 Senhorio de Pád;1388 Senhorio de Mil;1399 Ducado de Mil
Pisa 10.4 43.72|1375 República de Pisa;1398 República de Pisa;1399 Ducado de Mil
Siena 11.33 43.32|1375 República de Siena;1398 República de Siena;1399 Ducado de Mil
Arezzo 11.88 43.46|1375 Comuna de Are;1383 Comuna de Are;1384 República de Flo
Perugia 12.39 43.11|1375 Comuna de Per;1391 Comuna de Per;1392 Estados Pap;1393 Perugia (Bio;1397 Perugia (Bio;1398 Estados Pap
Bolonha 11.34 44.49|1375 Estados Pap;1376 Comuna de Bol;1399 Comuna de Bol
Gênova 8.93 44.41|1375 República de Gên;1395 República de Gên;1396 Gênova (dom
Corte 9.15 42.31|1375 Córsega;1391 Córsega;1392 República de Gên;1394 Córsega;1399 Córsega
Nice 7.27 43.7|1375 Condado da Prov;1387 Provença;1388 Condado de Sab
Nápoles 14.25 40.85|1375 Reino de Nápoles (Joana;1380 Reino de Nápoles (Joana;1381 Reino de Nápoles (din;1386 Reino de Nápoles (din;1387 Reino de Nápoles (dis;1398 Reino de Nápoles (dis;1399 Reino de Nápoles (din
Palermo 13.36 38.12|1376 Reino da Sicília (Fre;1377 Reino da Sicília (qua;1391 Reino da Sicília (qua;1392 Reino da Sicília (Mar
Tarnovo 25.63 43.08|1375 Czarado da Bul;1392 Czarado da Bul;1393 Império Oto
Vidin 22.87 43.99|1375 Czarado de Vid;1395 Czarado de Vid;1396 Império Oto
Varna 27.91 43.21|1375 Despotado da Dob;1388 Despotado da Dob;1393 Império Oto
Sófia 23.32 42.7|1375 Czarado da Bul;1381 Czarado da Bul;1382 Império Oto
Skopje 21.43 42.0|1376 Reino de Pri;1377 Terras dos Bra;1391 Terras dos Bra;1392 Império Oto
Prilep 21.55 41.35|1375 Reino de Pri;1394 Reino de Pri;1395 Império Oto
Pristina 21.17 42.67|1375 Terras dos Bra;1395 Terras dos Bra
Kruševac 21.33 43.58|1375 Principado da Sérvia (Laz;1388 Principado da Sérvia (Laz;1389 Principado da Sérvia (Ste
Tessalônica 22.95 40.64|1375 Império Biz;1386 Império Biz;1387 Império Oto;1399 Império Oto
Serres 23.55 41.09|1382 Império Biz;1383 Império Oto
Lárissa 22.42 39.64|1375 Tessália;1392 Tessália;1393 Império Oto
Atenas 23.73 37.98|1375 Ducado de Atenas (Com;1387 Ducado de Atenas (Com;1388 Ducado de Atenas;1393 Ducado de Atenas;1395 República de Ven
Tebas 23.32 38.32|1378 Ducado de Atenas (Com;1379 Tebas (Com;1387 Tebas (Com;1388 Ducado de Atenas
Ioannina 20.85 39.66|1375 Despotado do Épiro (Tom;1383 Despotado do Épiro (Tom;1384 Despotado do Épiro (Esa
Corfu 19.88 39.6|1375 Reino de Nápoles;1385 Reino de Nápoles;1386 República de Ven
Constantinopla 28.95 41.02|1375 Império Biz;1399 Império Biz
Kütahya 29.98 39.42|1375 Beilhique de Ger;1380 Beilhique de Ger;1381 Império Oto
Konya 32.49 37.87|1375 Beilhique de Car;1396 Beilhique de Car;1397 Império Oto
Kayseri 35.48 38.72|1375 Sultanato de Ere;1380 Sultanato de Ere;1381 Sivas e;1397 Sivas e;1398 Império Oto
Kastamonu 33.78 41.38|1375 Beilhique de Can;1391 Beilhique de Can;1392 Império Oto
Lviv 24.03 49.84|1375 Rutênia (sob;1386 Rutênia (sob;1387 Reino da Pol
Smolensk 32.05 54.78|1375 Principado de Smo;1394 Principado de Smo;1395 Grão-Ducado da Lit
Nizhny_Novgorod 44.0 56.32|1375 Principado de Niz;1391 Principado de Niz;1392 Grão-Principado de Mos
Astracã_Sarai 47.0 47.2|1375 Horda;1380 Horda de Ouro;1399 Horda de Ouro
Azov 39.42 47.11|1375 Horda de Mam;1379 Horda de Mam;1380 Horda de Ouro
Urgench 59.14 42.33|1375 Corásmia;1387 Corásmia;1388 Império Tim
Herat 62.2 34.35|1375 Herat (din;1380 Herat (din;1381 Império Tim
Sabzevar 57.68 36.21|1375 Sarbad;1380 Sarbad;1381 Império Tim
Shiraz 52.53 29.61|1375 Fars, Is;1392 Fars, Is;1393 Império Tim
Tabriz 46.29 38.08|1375 Sultanato Jal;1385 Sultanato Jal;1386 Império Tim;1388 Qara Q;1391 Qara Q;1392 Império Tim
Bagdá 44.39 33.34|1375 Sultanato Jal;1392 Sultanato Jal;1393 Império Tim;1394 Sultanato Jal;1399 Sultanato Jal
Délhi 77.2 28.6|1375 Sultanato de Dél;1399 Sultanato de Dél
Madurai 78.12 9.92|1375 Sultanato de Mad;1377 Sultanato de Mad;1378 Império de Vij
Goa 73.9 15.4|1375 Sultanato Bah;1379 Sultanato Bah;1380 Império de Vij
Kaesong 126.55 37.97|1375 Reino de Goryeo;1391 Reino de Goryeo;1392 Reino de Jos
Kunming 102.72 25.04|1375 Yuan do Nor;1381 Yuan do Nor;1382 *
Yoshino 135.86 34.36|1375 Corte do Sul;1391 Corte do Sul;1392 *
Hanói 105.85 21.03|1375 Đại Việt (dinastia Tr;1399 Đại Việt (dinastia Tr
Vinh 105.68 18.67|1377 Đại Việt (dinastia Tr;1378 Champa;1389 Champa;1390 Đại Việt (dinastia Tr
Singapura 103.85 1.29|1375 Reino de Sin;1397 Reino de Sin;1398 Chefias mal
Marraquexe -8.0 31.63|1375 Marraquexe (Abd;1383 Marraquexe (Abd;1384 Sultanato Mer
Trípoli 13.18 32.89|1375 Trípoli (Banu;1399 Trípoli (Banu
Njimi_Mao 15.31 14.12|1379 Império de Kanem;1380 Kanem (bil;1399 Kanem (bil
Mbanza_Kongo 14.25 -6.27|1389 Chefias bac;1390 Reino do Con
Rouen 1.1 49.44|1375 Reino da Fra;1387 Reino da Fra;1399 Reino da Fra
Orléans 1.9 47.9|1375 Reino da Fra;1387 Reino da Fra;1399 Reino da Fra
Haia 4.31 52.08|1375 Holanda, Zelândia e Hainaut (W;1387 Holanda, Zelândia e Hainaut (W;1399 Holanda, Zelândia e Hainaut (W
Harlech -4.11 52.86|1375 Reino da Ing;1387 Reino da Ing;1399 Reino da Ing
Caernarfon -4.27 53.14|1375 Reino da Ing;1387 Reino da Ing;1399 Reino da Ing
Wittenberg 12.65 51.87|1375 Eleitorado da Sax;1387 Eleitorado da Sax;1399 Eleitorado da Sax
Dresden 13.74 51.05|1375 Margraviato de Mei;1387 Margraviato de Mei;1399 Margraviato de Mei
Kaunas 23.9 54.9|1375 Grão-Ducado da Lit;1387 Grão-Ducado da Lit;1399 Grão-Ducado da Lit
Udine 13.24 46.06|1375 Patriarcado de Aqu;1387 Patriarcado de Aqu;1399 Patriarcado de Aqu
Ceuta -5.31 35.89|1375 Sultanato Mer;1387 Sultanato Mer;1399 Sultanato Mer
Salônica 22.95 40.63|1375 Império Oto;1387 Império Oto;1399 Império Oto
Alepo 37.16 36.2|1375 Síria (camp;1387 Síria (camp;1399 Síria (camp
Samarcanda 66.97 39.65|1375 Império Timúrida (T;1387 Império Timúrida (T;1399 Império Timúrida (T
Malaca 102.25 2.2|1375 Chefias mal;1387 Chefias mal;1399 Chefias mal
Sukhothai 99.8 17.0|1375 Reino de Suk;1387 Reino de Suk;1399 Reino de Suk
Texcoco -98.88 19.51|1375 Acolhuacan;1387 Acolhuacan;1399 Acolhuacan
Pequim 116.4 39.9|1375 Dinastia Ming;1387 Dinastia Ming;1399 Dinastia Ming
Oristano 8.59 39.9|1375 Julgado;1387 Julgado;1399 Julgado
Sassari 8.56 40.73|1375 Julgado;1387 Julgado;1399 Julgado
Cagliari 9.12 39.22|1375 Coroa de Ara;1387 Coroa de Ara;1399 Coroa de Ara
Alghero 8.32 40.56|1375 Coroa de Ara;1387 Coroa de Ara;1399 Coroa de Ara
Reims 4.03 49.25|1375 França (Hen;1387 França (Hen;1399 França (Hen
Le_Mans .2 48.0|1375 França (Hen;1387 França (Hen;1399 França (Hen
Amiens 2.3 49.89|1375 França (Hen;1387 França (Hen;1399 França (Hen
Ingolstadt 11.42 48.76|1375 Ducado da Baviera-Ing;1387 Ducado da Baviera-Ing;1399 Ducado da Baviera-Ing
Bréscia 10.22 45.54|1375 Ducado de Milão;1387 Ducado de Milão;1399 Ducado de Milão
Ravena 12.2 44.42|1375 Senhorio de Rav;1387 Senhorio de Rav;1399 Senhorio de Rav
Mistra 22.37 37.07|1375 Despotado da Mor;1387 Despotado da Mor;1399 Despotado da Mor
Belgrado 20.46 44.82|1375 Despotado da Sér;1387 Despotado da Sér;1399 Despotado da Sér
Krujë 19.79 41.51|1375 Império Oto;1387 Império Oto;1399 Império Oto
İzmir 27.14 38.42|1375 Beilhique de Ayd;1387 Beilhique de Ayd;1399 Beilhique de Ayd
Cazã 49.1 55.79|1375 Horda de;1387 Horda de;1399 Horda de
Gdańsk 18.65 54.35|1375 Estado da Ord;1387 Estado da Ord;1399 Estado da Ord
Baçorá 47.8 30.48|1375 Jalaíridas;1387 Jalaíridas;1399 Jalaíridas
Multan 71.45 30.2|1375 Sultanato de Délhi (din;1387 Sultanato de Délhi (din;1399 Sultanato de Délhi (din
Cuttack 85.88 20.46|1375 Reino dos Gan;1387 Reino dos Gan;1399 Reino dos Gan
Jaffna 80.02 9.67|1375 Reino de Jaf;1387 Reino de Jaf;1399 Reino de Jaf
Mayapan -89.46 20.63|1375 Liga de May;1387 Liga de May;1399 Liga de May
Cusco -71.97 -13.52|1375 Reino de Cus;1387 Reino de Cus;1399 Reino de Cus
Calcídia 23.6 38.46|1375 República de Ven;1387 República de Ven;1399 República de Ven
Mitilene 26.55 39.1|1375 Senhorio de Les;1387 Senhorio de Les;1399 Senhorio de Les
Trebizonda 39.72 41.0|1375 Império de Tre;1387 Império de Tre;1399 Império de Tre
Sinope 35.08 41.97|1375 Beilhique de Can;1387 Beilhique de Can;1399 Beilhique de Can
Alanya 32.0 36.55|1375 Beilhique de Ala;1387 Beilhique de Ala;1399 Beilhique de Ala
Jajce 17.27 44.34|1375 Reino da Bós;1387 Reino da Bós;1399 Reino da Bós
Mostar 17.81 43.34|1375 Ducado de San;1387 Ducado de San;1399 Ducado de San
Caffa 35.38 45.03|1375 Gazária;1387 Gazária;1399 Gazária
Mangup 33.81 44.6|1375 Principado de The;1387 Principado de The;1399 Principado de The
Kilia 29.26 45.45|1375 Principado da Val;1387 Principado da Val;1399 Principado da Val
Yaroslavl 39.89 57.63|1375 Principado de Yar;1387 Principado de Yar;1399 Principado de Yar
Rostov 39.41 57.19|1375 Principado de Ros;1387 Principado de Ros;1399 Principado de Ros
Novgorod 31.27 58.52|1375 República de Nov;1387 República de Nov;1399 República de Nov
Chojnice 17.56 53.7|1375 Estado da Ord;1387 Estado da Ord;1399 Estado da Ord
Malbork 19.03 54.04|1375 Estado da Ord;1387 Estado da Ord;1399 Estado da Ord
Königsberg 20.51 54.71|1375 Estado da Ord;1387 Estado da Ord;1399 Estado da Ord
Celje 15.27 46.23|1375 Condado de Cil;1387 Condado de Cil;1399 Condado de Cil
Kiel 10.13 54.32|1375 Schleswig;1387 Schleswig;1399 Schleswig
Kirkwall -2.96 58.98|1375 Dinamarca;1387 Dinamarca;1399 Dinamarca
Berwick -2.01 55.77|1375 Reino da Ing;1387 Reino da Ing;1399 Reino da Ing
Bayonne -1.47 43.49|1375 Guiena;1387 Guiena;1399 Guiena
Auch .58 43.65|1375 Condado de Arm;1387 Condado de Arm;1399 Condado de Arm
Perpinhã 2.9 42.7|1375 Coroa de Ara;1387 Coroa de Ara;1399 Coroa de Ara
Barcelona 2.17 41.39|1375 Coroa de Ara;1387 Coroa de Ara;1399 Coroa de Ara
Gibraltar -5.35 36.14|1375 Emirado de Gra;1387 Emirado de Gra;1399 Emirado de Gra
Tânger -5.81 35.77|1375 Sultanato Mer;1387 Sultanato Mer;1399 Sultanato Mer
Fez -5.0 34.03|1375 Sultanato Mer;1387 Sultanato Mer;1399 Sultanato Mer
Cesena 12.24 44.14|1375 Senhorio de Ces;1387 Senhorio de Ces;1399 Senhorio de Ces
Famagusta 33.94 35.12|1375 Famagusta;1387 Famagusta;1399 Famagusta
Tbilisi 44.8 41.72|1375 Reino da Geó;1387 Reino da Geó;1399 Reino da Geó
Isfahan 51.67 32.65|1375 Pérsia cen;1387 Pérsia cen;1399 Pérsia cen
Junagadh 70.46 21.52|1375 Junagadh;1387 Junagadh;1399 Junagadh
Kandy 80.64 7.29|1375 Reino de Kot;1387 Reino de Kot;1399 Reino de Kot
Quy Nhơn 109.0 13.85|1375 Champa;1387 Champa;1399 Champa
Taizz 44.02 13.58|1375 Sultanato Ras;1387 Sultanato Ras;1399 Sultanato Ras
Tombuctu -3.0 16.77|1375 Tuaregues;1387 Tuaregues;1399 Tuaregues
Djenné -4.55 13.9|1375 Reino de Dje;1387 Reino de Dje;1399 Reino de Dje
Cairo 31.24 30.05|1375 Sultanato Mam;1387 Sultanato Mam;1399 Sultanato Mam
Tlaxcala -98.24 19.32|1375 Tlax;1387 Tlax;1399 Tlax
Breslávia 17.03 51.11|1375 Reino da Boêmia;1387 Reino da Boêmia;1399 Reino da Boêmia
Nancy 6.18 48.69|1375 Ducado da Lorena;1387 Ducado da Lorena;1399 Ducado da Lorena
Toro -5.39 41.52|1375 Coroa de Castela;1387 Coroa de Castela;1399 Coroa de Castela
Nicósia 33.36 35.17|1375 *Reino de Chipre (Lusignan);1387 *Reino de Chipre (Lusignan);1399 *Reino de Chipre (Lusignan)
Vijaya 109.05 13.9|1375 Champa;1387 Champa;1399 Champa
Taraz 71.4 42.9|1375 Mogulistão;1387 Mogulistão;1399 Mogulistão
Oujda -1.9 34.68|1375 Sultanato Merínida;1387 Sultanato Merínida;1399 Sultanato Merínida
Zaqatala 46.65 41.62|1375 Reino da Geórgia;1387 Reino da Geórgia;1399 Reino da Geórgia
Cherdyn 56.48 60.4|1375 Grande Perm;1387 Grande Perm;1399 Grande Perm
Sudak 34.97 44.85|1375 Gazária (colônias genovesas);1387 Gazária (colônias genovesas);1399 Gazária (colônias genovesas)
Balaklava 33.6 44.52|1375 Gazária (colônias genovesas);1387 Gazária (colônias genovesas);1399 Gazária (colônias genovesas)
Kerch 36.47 45.35|1375 Gazária (colônias genovesas);1387 Gazária (colônias genovesas);1399 Gazária (colônias genovesas)
Merv 62.0 37.66|1375 Sultanato Tim;1387 Sultanato Tim;1399 Sultanato Tim
Veliky_Ustyug 46.3 60.76|1375 Ustyug (Dmitri Shemyaka);1387 Ustyug (Dmitri Shemyaka);1399 Ustyug (Dmitri Shemyaka)
Kandahar 65.71 31.61|1375 Sultanato Timúrida de Herat;1387 Sultanato Timúrida de Herat;1399 Sultanato Timúrida de Herat
Bukhara 64.42 39.77|1375 Samarcanda (timúrida Abdullah);1387 Samarcanda (timúrida Abdullah);1399 Samarcanda (timúrida Abdullah)
Tasquente 69.28 41.31|1375 Samarcanda (timúrida Abdullah);1387 Samarcanda (timúrida Abdullah);1399 Samarcanda (timúrida Abdullah)
Hami 93.51 42.83|1375 Mogulistão;1387 Mogulistão;1399 Mogulistão
Tashkent 69.25 41.3|1375 Samarcanda (timúrida Abdullah);1387 Samarcanda (timúrida Abdullah);1399 Samarcanda (timúrida Abdullah)
Bucara 64.42 39.77|1375 Samarcanda (timúrida Abdullah);1387 Samarcanda (timúrida Abdullah);1399 Samarcanda (timúrida Abdullah)
Yverdon 6.64 46.78|1375 Ducado de Saboia;1387 Ducado de Saboia;1399 Ducado de Saboia
Venlo 6.17 51.37|1375 Estado Borgonhês (Filipe, o Bom);1387 Estado Borgonhês (Filipe, o Bom);1399 Estado Borgonhês (Filipe, o Bom)
Bautzen 14.42 51.18|1375 Reino da Boêmia;1387 Reino da Boêmia;1399 Reino da Boêmia
Demak 110.64 -6.89|1375 Império Majapahit;1387 Império Majapahit;1399 Império Majapahit
Antuérpia 4.4 51.22|1375 Estado Borgonhês (Filipe, o Bom);1387 Estado Borgonhês (Filipe, o Bom);1399 Estado Borgonhês (Filipe, o Bom)
Cambrai 3.24 50.18|1375 Estado Borgonhês (Filipe, o Bom);1387 Estado Borgonhês (Filipe, o Bom);1399 Estado Borgonhês (Filipe, o Bom)
Lille 3.06 50.63|1375 Estado Borgonhês (Filipe, o Bom);1387 Estado Borgonhês (Filipe, o Bom);1399 Estado Borgonhês (Filipe, o Bom)
Breda_NL 4.78 51.59|1375 Estado Borgonhês (Filipe, o Bom);1387 Estado Borgonhês (Filipe, o Bom);1399 Estado Borgonhês (Filipe, o Bom)
Amsterdã 4.9 52.37|1375 Estado Borgonhês (Filipe, o Bom);1387 Estado Borgonhês (Filipe, o Bom);1399 Estado Borgonhês (Filipe, o Bom)
Semarang 110.42 -7.1|1375 Império Majapahit;1387 Império Majapahit;1399 Império Majapahit
Bergen_op_Zoom 4.29 51.49|1375 Estado Borgonhês (Filipe, o Bom);1387 Estado Borgonhês (Filipe, o Bom);1399 Estado Borgonhês (Filipe, o Bom)
Yogyakarta 110.36 -7.8|1375 Império Majapahit;1387 Império Majapahit;1399 Império Majapahit
Bois-le-Duc 5.3 51.69|1375 Estado Borgonhês (Filipe, o Bom);1387 Estado Borgonhês (Filipe, o Bom);1399 Estado Borgonhês (Filipe, o Bom)
Montmédy 5.37 49.52|1375 Estado Borgonhês (Filipe, o Bom);1387 Estado Borgonhês (Filipe, o Bom);1399 Estado Borgonhês (Filipe, o Bom)
Ypres 2.88 50.85|1375 Estado Borgonhês (Filipe, o Bom);1387 Estado Borgonhês (Filipe, o Bom);1399 Estado Borgonhês (Filipe, o Bom)
Odawara 139.15 35.26|1375 *Japão (xogunato Ashikaga);1387 *Japão (xogunato Ashikaga);1399 *Japão (xogunato Ashikaga)
Van 43.38 38.5|1375 Qara Qoyunlu (Ovelha Negra);1387 Qara Qoyunlu (Ovelha Negra);1399 Qara Qoyunlu (Ovelha Negra)
Mashhad 59.6 36.3|1375 Sultanato Tim;1387 Sultanato Tim;1399 Sultanato Tim
Erevan 44.51 40.18|1375 Qara Qoyunlu (Ovelha Negra);1387 Qara Qoyunlu (Ovelha Negra);1399 Qara Qoyunlu (Ovelha Negra)
Cabul 69.17 34.53|1375 Sultanato Timúrida de Herat;1387 Sultanato Timúrida de Herat;1399 Sultanato Timúrida de Herat
Balkh 66.9 36.76|1375 Sultanato Tim;1387 Sultanato Tim;1399 Sultanato Tim
Samarkand 66.96 39.65|1375 Samarcanda;1387 Samarcanda;1399 Samarcanda
Andijan 72.34 40.78|1375 Samarcanda (timúrida Abdullah);1387 Samarcanda (timúrida Abdullah);1399 Samarcanda (timúrida Abdullah)
Áden 45.03 12.79|1375 Sultanato Rassúlida do Iêmen;1387 Sultanato Rassúlida do Iêmen;1399 Sultanato Rassúlida do Iêmen
Zabid 43.32 14.2|1375 Sultanato Rassúlida do Iêmen;1387 Sultanato Rassúlida do Iêmen;1399 Sultanato Rassúlida do Iêmen
Aden 45.03 12.79|1375 Sultanato Rassúlida do Iêmen;1387 Sultanato Rassúlida do Iêmen;1399 Sultanato Rassúlida do Iêmen
Moca 43.25 13.32|1375 Sultanato Rassúlida do Iêmen;1387 Sultanato Rassúlida do Iêmen;1399 Sultanato Rassúlida do Iêmen
Kirkuk 44.39 35.47|1375 Qara Qoyunlu (Ovelha Negra);1387 Qara Qoyunlu (Ovelha Negra);1399 Qara Qoyunlu (Ovelha Negra)
Erivã 44.51 40.18|1375 Qara Qoyunlu (Ovelha Negra);1387 Qara Qoyunlu (Ovelha Negra);1399 Qara Qoyunlu (Ovelha Negra)
Kapan 46.41 39.2|1375 Qara Qoyunlu (Ovelha Negra);1387 Qara Qoyunlu (Ovelha Negra);1399 Qara Qoyunlu (Ovelha Negra)
Tóquio 139.69 35.69|1375 *Japão (xogunato Ashikaga);1387 *Japão (xogunato Ashikaga);1399 *Japão (xogunato Ashikaga)
Ardabil 48.29 38.25|1375 Qara Qoyunlu (Ovelha Negra);1387 Qara Qoyunlu (Ovelha Negra);1399 Qara Qoyunlu (Ovelha Negra)
Klaipėda 21.13 55.71|1375 Estado da Ordem Teutônica;1387 Estado da Ordem Teutônica;1399 Estado da Ordem Teutônica
Teerã 51.40 35.69|1375 Pérsia central (timúrida Muhammad);1387 Pérsia central (timúrida Muhammad);1399 Pérsia central (timúrida Muhammad)
Kerman 57.08 30.28|1375 Pérsia central (timúrida Muhammad);1387 Pérsia central (timúrida Muhammad);1399 Pérsia central (timúrida Muhammad)
Gorgan 54.44 36.84|1375 Sultanato Timúrida de Herat;1387 Sultanato Timúrida de Herat;1399 Sultanato Timúrida de Herat
Hetauda 85.03 27.43|1375 Chefias do Terai central (Nepal);1387 Chefias do Terai central (Nepal);1399 Chefias do Terai central (Nepal)
Saluzzo 7.49 44.65|1375 Marquesado de Sal;1387 Marquesado de Sal;1399 Marquesado de Sal
Shaki 47.17 41.2|1375 Shaki (senhores locais);1387 Shaki (senhores locais);1399 Shaki (senhores locais)
Kediri 112.01 -7.82|1375 Império Majapahit;1387 Império Majapahit;1399 Império Majapahit
Arzila -6.03 35.46|1375 Sultanato Merínida;1387 Sultanato Merínida;1399 Sultanato Merínida
Gifu 136.76 35.42|1375 *Japão (xogunato Ashikaga);1387 *Japão (xogunato Ashikaga);1399 *Japão (xogunato Ashikaga)
Bharatpur 77.49 27.22|1375 Sultanato de Délhi (dinastia Sayyid);1387 Sultanato de Délhi (dinastia Sayyid);1399 Sultanato de Délhi (dinastia Sayyid)
Delhi 77.21 28.65|1375 Sultanato de Délhi (dinastia Sayyid);1387 Sultanato de Délhi (dinastia Sayyid);1399 Sultanato de Délhi (dinastia Sayyid)
Agra 78.02 27.18|1375 Sultanato de Délhi (dinastia Sayyid);1387 Sultanato de Délhi (dinastia Sayyid);1399 Sultanato de Délhi (dinastia Sayyid)
Bareilly 79.42 28.36|1375 Sultanato de Délhi (dinastia Sayyid);1387 Sultanato de Délhi (dinastia Sayyid);1399 Sultanato de Délhi (dinastia Sayyid)
Rampur 79.03 28.81|1375 Sultanato de Délhi (dinastia Sayyid);1387 Sultanato de Délhi (dinastia Sayyid);1399 Sultanato de Délhi (dinastia Sayyid)
Patiala 76.39 30.34|1375 Punjab (Bahlul Lodi);1387 Punjab (Bahlul Lodi);1399 Punjab (Bahlul Lodi)
Surabaya 112.74 -7.26|1375 Império Majapahit;1387 Império Majapahit;1399 Império Majapahit
Pilsen 13.38 49.75|1375 Reino da Boêmia;1387 Reino da Boêmia;1399 Reino da Boêmia
Salé -6.8 34.04|1375 Sultanato Merínida;1387 Sultanato Merínida;1399 Sultanato Merínida
Tétouan -5.4 35.55|1375 Sultanato Merínida;1387 Sultanato Merínida;1399 Sultanato Merínida
Rabat -6.83 34.0|1375 Sultanato Merínida;1387 Sultanato Merínida;1399 Sultanato Merínida
Mehdia -6.65 34.26|1375 Sultanato Merínida;1387 Sultanato Merínida;1399 Sultanato Merínida
Malang 112.63 -7.98|1375 Império Majapahit;1387 Império Majapahit;1399 Império Majapahit
Surabaia 112.7 -7.3|1375 Império Majapahit;1387 Império Majapahit;1399 Império Majapahit
Kulmbach 11.45 50.11|1375 Margraviato de Brandemburgo-Kulm;1387 Margraviato de Brandemburgo-Kulm;1399 Margraviato de Brandemburgo-Kulm
Kyoto 135.77 35.01|1375 *Japão (xogunato Ashikaga);1387 *Japão (xogunato Ashikaga);1399 *Japão (xogunato Ashikaga)
Yamaguchi 131.47 34.18|1375 *Japão (xogunato Ashikaga);1387 *Japão (xogunato Ashikaga);1399 *Japão (xogunato Ashikaga)
Nagoya 136.9 35.18|1375 *Japão (xogunato Ashikaga);1387 *Japão (xogunato Ashikaga);1399 *Japão (xogunato Ashikaga)
Fukui 136.22 36.06|1375 *Japão (xogunato Ashikaga);1387 *Japão (xogunato Ashikaga);1399 *Japão (xogunato Ashikaga)
Shizuoka 138.38 34.98|1375 *Japão (xogunato Ashikaga);1387 *Japão (xogunato Ashikaga);1399 *Japão (xogunato Ashikaga)
Matsue 133.05 35.47|1375 *Japão (xogunato Ashikaga);1387 *Japão (xogunato Ashikaga);1399 *Japão (xogunato Ashikaga)
Moers 6.63 51.45|1375 Condado de Moers;1387 Condado de Moers;1399 Condado de Moers
Quioto 135.77 35.01|1375 *Japão (xogunato Ashikaga);1387 *Japão (xogunato Ashikaga);1399 *Japão (xogunato Ashikaga)
Bayreuth 11.58 49.95|1375 Margraviato de Brandemburgo-Kulmbach;1387 Margraviato de Brandemburgo-Kulmbach;1399 Margraviato de Brandemburgo-Kulmbach
Elbląg 19.4 54.15|1375 Estado da Ordem Teutônica;1387 Estado da Ordem Teutônica;1399 Estado da Ordem Teutônica
Tobolsk 68.25 58.2|1375 Canato de Tiumen (Abu'l-Khayr);1387 Canato de Tiumen (Abu'l-Khayr);1399 Canato de Tiumen (Abu'l-Khayr)
Kagoshima 130.56 31.6|1375 *Japão (xogunato Ashikaga);1387 *Japão (xogunato Ashikaga);1399 *Japão (xogunato Ashikaga)
Timbuctu -3.0 16.77|1375 Tuaregues;1387 Tuaregues;1399 Tuaregues
Emden 7.21 53.37|1375 Frísia Oriental (casa Cirksena);1387 Frísia Oriental (casa Cirksena);1399 Frísia Oriental (casa Cirksena)
Inverness -4.25 57.47|1375 Senhorio das Ilhas (MacDonald);1387 Senhorio das Ilhas (MacDonald);1399 Senhorio das Ilhas (MacDonald)
Nha_Trang 109.17 12.25|1375 Champa;1387 Champa;1399 Champa
Chittagong 91.83 22.35|1375 Sultanato de Bengala (dinastia Ilyas Sha;1387 Sultanato de Bengala (dinastia Ilyas Sha;1399 Sultanato de Bengala (dinastia Ilyas Sha
Podgorica 19.26 42.44|1375 Despotado da Sérvia;1387 Despotado da Sérvia;1399 Despotado da Sérvia
Sarajevo 18.41 43.86|1375 Reino da Bósnia;1387 Reino da Bósnia;1399 Reino da Bósnia
Vyborg 28.73 60.71|1375 Reino da Suécia (Carlos Knutsson);1387 Reino da Suécia (Carlos Knutsson);1399 Reino da Suécia (Carlos Knutsson)
Turku 22.27 60.45|1375 Reino da Suécia (Carlos Knutsson);1387 Reino da Suécia (Carlos Knutsson);1399 Reino da Suécia (Carlos Knutsson)
Helsinque 24.94 60.17|1375 Reino da Suécia (Carlos Knutsson);1387 Reino da Suécia (Carlos Knutsson);1399 Reino da Suécia (Carlos Knutsson)
Savonlinna 28.88 61.87|1375 Reino da Suécia (Carlos Knutsson);1387 Reino da Suécia (Carlos Knutsson);1399 Reino da Suécia (Carlos Knutsson)
Kragujevac 20.92 44.02|1375 Despotado da Sérvia;1387 Despotado da Sérvia;1399 Despotado da Sérvia
Petropavl 69.15 54.0|1375 Canato Uzbeque (Abu'l-Khayr);1387 Canato Uzbeque (Abu'l-Khayr);1399 Canato Uzbeque (Abu'l-Khayr)
Aktobe 57.2 50.28|1375 Canato Uzbeque (Abu'l-Khayr);1387 Canato Uzbeque (Abu'l-Khayr);1399 Canato Uzbeque (Abu'l-Khayr)
Kyzylorda 65.5 44.85|1375 Canato Uzbeque (Abu'l-Khayr);1387 Canato Uzbeque (Abu'l-Khayr);1399 Canato Uzbeque (Abu'l-Khayr)
Baikonur 63.38 45.98|1375 Canato Uzbeque (Abu'l-Khayr);1387 Canato Uzbeque (Abu'l-Khayr);1399 Canato Uzbeque (Abu'l-Khayr)
Istambul 28.98 41.01|1375 Império Bizantino;1387 Império Bizantino;1399 Império Bizantino
Kutaisi 42.7 42.25|1375 Reino da Geórgia;1387 Reino da Geórgia;1399 Reino da Geórgia
Jolo 121.0 6.05|1375 *Reinos e sultanatos locais;1387 *Reinos e sultanatos locais;1399 *Reinos e sultanatos locais
Tver 35.9 56.86|1375 Grão-Principado de Tve;1387 Grão-Principado de Tve;1399 Grão-Principado de Tve
Vyatka 49.66 58.6|1375 Terra de Vya;1387 Terra de Vya;1399 Terra de Vya
Pskov 28.33 57.82|1375 República de Psk;1387 República de Psk;1399 República de Psk
Riazã 39.72 54.62|1375 Grão-Principado de Ria;1387 Grão-Principado de Ria;1399 Grão-Principado de Ria
Moscou 37.62 55.75|1375 Grão-Principado de Mos;1387 Grão-Principado de Mos;1399 Grão-Principado de Mos
Akkerman 30.35 46.2|1375 Principado da Mol;1387 Principado da Mol;1399 Principado da Mol
Lienz 12.77 46.83|1375 Condado de Gor;1387 Condado de Gor;1399 Condado de Gor
Buda 19.04 47.5|1375 Reino da Hun;1387 Reino da Hun;1399 Reino da Hun
Stuttgart 9.18 48.78|1375 Condado de Wür;1387 Condado de Wür;1399 Condado de Wür
Islay -6.2 55.75|1375 Senhorio das;1387 Senhorio das;1399 Senhorio das
Besançon 6.2 47.0|1375 Estado Bor;1387 Estado Bor;1399 Estado Bor
Aix 5.45 43.53|1375 Condado da Pro;1387 Condado da Pro;1399 Condado da Pro
Burgos -3.7 42.34|1375 Coroa de Cas;1387 Coroa de Cas;1399 Coroa de Cas
Saragoça -0.88 41.65|1375 Coroa de Ara;1387 Coroa de Ara;1399 Coroa de Ara
Granada -3.6 37.18|1375 Emirado de Gra;1387 Emirado de Gra;1399 Emirado de Gra
Málaga -4.42 36.72|1375 Emirado de Gra;1387 Emirado de Gra;1399 Emirado de Gra
Las Palmas -15.45 28.1|1375 Canárias (gua;1387 Canárias (gua;1399 Canárias (gua
Tenerife -16.55 28.35|1375 Canárias (gua;1387 Canárias (gua;1399 Canárias (gua
Cremona 10.02 45.13|1375 Ducado de Milão (Sfo;1387 Ducado de Milão (Sfo;1399 Ducado de Milão (Sfo
Rovigo 11.79 45.07|1375 Ducado de;1387 Ducado de;1399 Ducado de
Rimini 12.57 44.06|1375 Senhorio de Rim;1387 Senhorio de Rim;1399 Senhorio de Rim
Forlì 12.04 44.22|1375 Forlì;1387 Forlì;1399 Forlì
Otranto 18.49 40.15|1375 Reino de Náp;1387 Reino de Náp;1399 Reino de Náp
Rodes 28.22 36.43|1375 Rodes;1387 Rodes;1399 Rodes
Lepanto 21.83 38.39|1375 República de Ven;1387 República de Ven;1399 República de Ven
Modon 21.7 36.85|1375 República de Ven;1387 República de Ven;1399 República de Ven
Cefalônia 20.55 38.2|1375 Condado Pal;1387 Condado Pal;1399 Condado Pal
Shkodër 19.51 42.07|1375 República de Ven;1387 República de Ven;1399 República de Ven
Cetinje 18.92 42.39|1375 Principado da Zet;1387 Principado da Zet;1399 Principado da Zet
Damasco 36.29 33.51|1375 Sultanato Mam;1387 Sultanato Mam;1399 Sultanato Mam
Kashgar 75.99 39.47|1375 Mogul;1387 Mogul;1399 Mogul
Jaunpur 82.68 25.75|1375 Sultanato de Jau;1387 Sultanato de Jau;1399 Sultanato de Jau
Bidar 77.52 17.91|1375 Sultanato Bah;1387 Sultanato Bah;1399 Sultanato Bah
Champaner 73.53 22.48|1375 Reino de Cham;1387 Reino de Cham;1399 Reino de Cham
Catmandu 85.32 27.71|1375 Reino Mal;1387 Reino Mal;1399 Reino Mal
Songhai 0.04 16.27|1375 Império Son;1387 Império Son;1399 Império Son
Tenochtitlán -99.13 19.43|1375 Império Ast;1387 Império Ast;1399 Império Ast
Almaty 76.9 43.25|1375 Mogulistão;1387 Mogulistão;1399 Mogulistão
Bishkek 74.6 42.87|1375 Mogulistão;1387 Mogulistão;1399 Mogulistão
Yining 81.3 43.9|1375 Mogulistão;1387 Mogulistão;1399 Mogulistão
Derbent 48.29 42.06|1375 Xirvan;1387 Xirvan;1399 Xirvan
Leeuwarden 5.8 53.2|1375 Frísia (com;1387 Frísia (com;1399 Frísia (com
Cetinje 18.92 42.39|1375 Principado da Zeta;1387 Principado da Zeta;1399 Principado da Zeta
Samarinda 117.1 -0.5|1375 Reino de Kutai;1387 Reino de Kutai;1399 Reino de Kutai
Vladikavkaz 44.68 43.02|1375 Ossétia;1387 Ossétia;1399 Ossétia
Makhachkala 47.4 42.98|1375 Chechênia e Dag;1387 Chechênia e Dag;1399 Chechênia e Dag
Chania 24.02 35.5|1375 República de Veneza;1387 República de Veneza;1399 República de Veneza
Heraklion 25.14 35.33|1375 República de Veneza;1387 República de Veneza;1399 República de Veneza
Marib 45.32 15.46|1375 Tribos árabes;1387 Tribos árabes;1399 Tribos árabes
Voznesensk 31.33 47.57|1375 Campos Selvagens;1387 Campos Selvagens;1399 Campos Selvagens
Artvin 41.82 41.18|1375 Atabegado de Samtskhe;1387 Atabegado de Samtskhe;1399 Atabegado de Samtskhe
Batumi 41.68 41.62|1375 Principado da Gúria;1387 Principado da Gúria;1399 Principado da Gúria
Perm 56.25 58.0|1375 Bashkíria;1387 Bashkíria;1399 Bashkíria
Taghaza -5.0 23.6|1375 Tribos mouras;1387 Tribos mouras;1399 Tribos mouras
Finale 8.34 44.17|1375 Marquesado de Finale;1387 Marquesado de Finale;1399 Marquesado de Finale
Stavropol 42.0 45.05|1375 Grande Horda;1387 Grande Horda;1399 Grande Horda
Bela 66.3 26.23|1375 Chefias brahuis;1387 Chefias brahuis;1399 Chefias brahuis
Messina 15.55 38.19|1375 Coroa de Ara;1387 Coroa de Ara;1399 Coroa de Ara
Trapani 12.55 38.0|1375 Coroa de Ara;1387 Coroa de Ara;1399 Coroa de Ara
Bakhchisarai 33.86 44.75|1375 Canato da Cri;1387 Canato da Cri;1399 Canato da Cri
Budva 18.86 42.3|1375 República de Ven;1387 República de Ven;1399 República de Ven
Pau -0.37 43.3|1375 Béarn;1387 Béarn;1399 Béarn
Saint-Jean-Pied-de-Port -1.24 43.16|1375 Reino de Navarra;1387 Reino de Navarra;1399 Reino de Navarra
Brindisi 17.94 40.63|1375 Reino de Nápoles (dinastia de Aragão);1387 Reino de Nápoles (dinastia de Aragão);1399 Reino de Nápoles (dinastia de Aragão)
Patna 85.14 25.59|1375 Sultanato de Jaunpur (Sharqi);1387 Sultanato de Jaunpur (Sharqi);1399 Sultanato de Jaunpur (Sharqi)
Guwahati 91.74 26.14|1375 Reino de Kamata (Khen);1387 Reino de Kamata (Khen);1399 Reino de Kamata (Khen)
Kharkiv 36.23 49.99|1375 Grão-Ducado da Lituânia;1387 Grão-Ducado da Lituânia;1399 Grão-Ducado da Lituânia
Mortara 8.74 45.25|1375 Ducado de Milão (Sforza);1387 Ducado de Milão (Sforza);1399 Ducado de Milão (Sforza)
Alessandria 8.61 44.91|1375 Ducado de Milão (Sforza);1387 Ducado de Milão (Sforza);1399 Ducado de Milão (Sforza)
Novara 8.62 45.45|1375 Ducado de Milão (Sforza);1387 Ducado de Milão (Sforza);1399 Ducado de Milão (Sforza)
Vigevano 8.86 45.32|1375 Ducado de Milão (Sforza);1387 Ducado de Milão (Sforza);1399 Ducado de Milão (Sforza)
Cooch_Behar 89.45 26.32|1375 Reino de Kamata (Khen);1387 Reino de Kamata (Khen);1399 Reino de Kamata (Khen)
Sondrio 9.87 46.17|1375 Ducado de Milão (Sforza);1387 Ducado de Milão (Sforza);1399 Ducado de Milão (Sforza)
Hyderabad 78.47 17.38|1375 Sultanato Bahmânida;1387 Sultanato Bahmânida;1399 Sultanato Bahmânida
Hyderabad_Decão 78.47 17.38|1375 Sultanato Bahmânida;1387 Sultanato Bahmânida;1399 Sultanato Bahmânida
Bari 16.87 41.1|1375 Reino de Nápoles (dinastia de Aragão);1387 Reino de Nápoles (dinastia de Aragão);1399 Reino de Nápoles (dinastia de Aragão)
La_Valletta 14.43 35.89|1375 Coroa de Aragão;1387 Coroa de Aragão;1399 Coroa de Aragão
Weimar 11.33 50.98|1375 Landgraviato da Turíngia (Guilherme III);1387 Landgraviato da Turíngia (Guilherme III);1399 Landgraviato da Turíngia (Guilherme III)
Dhaka 90.41 23.81|1375 Sultanato de Bengala (dinastia Ilyas Sha;1387 Sultanato de Bengala (dinastia Ilyas Sha;1399 Sultanato de Bengala (dinastia Ilyas Sha
Dhaka_Gaur 88.14 25.0|1375 Sultanato de Bengala (dinastia Ilyas Sha;1387 Sultanato de Bengala (dinastia Ilyas Sha;1399 Sultanato de Bengala (dinastia Ilyas Sha
Daca 90.41 23.81|1375 Sultanato de Bengala (dinastia Ilyas Sha;1387 Sultanato de Bengala (dinastia Ilyas Sha;1399 Sultanato de Bengala (dinastia Ilyas Sha
Hooghly 88.39 22.9|1375 Sultanato de Bengala (dinastia Ilyas Sha;1387 Sultanato de Bengala (dinastia Ilyas Sha;1399 Sultanato de Bengala (dinastia Ilyas Sha
Prome 95.22 18.82|1375 Reino de Ava;1387 Reino de Ava;1399 Reino de Ava
Murshidabad 88.27 24.18|1375 Sultanato de Bengala (dinastia Ilyas Sha;1387 Sultanato de Bengala (dinastia Ilyas Sha;1399 Sultanato de Bengala (dinastia Ilyas Sha
Midnapore 87.32 22.42|1375 Sultanato de Bengala (dinastia Ilyas Sha;1387 Sultanato de Bengala (dinastia Ilyas Sha;1399 Sultanato de Bengala (dinastia Ilyas Sha
Altenburg 12.43 50.99|1375 Landgraviato da Turíngia (Guilherme III);1387 Landgraviato da Turíngia (Guilherme III);1399 Landgraviato da Turíngia (Guilherme III)
Gota 10.7 50.95|1375 Landgraviato da Turíngia (Guilherme III);1387 Landgraviato da Turíngia (Guilherme III);1399 Landgraviato da Turíngia (Guilherme III)
Farrukhabad 79.58 27.40|1375 Sultanato de Jaunpur (Sharqi);1387 Sultanato de Jaunpur (Sharqi);1399 Sultanato de Jaunpur (Sharqi)
Lucknow 80.95 26.85|1375 Sultanato de Jaunpur (Sharqi);1387 Sultanato de Jaunpur (Sharqi);1399 Sultanato de Jaunpur (Sharqi)
Benares 82.97 25.32|1375 Sultanato de Jaunpur (Sharqi);1387 Sultanato de Jaunpur (Sharqi);1399 Sultanato de Jaunpur (Sharqi)
Varanasi 83.0 25.32|1375 Sultanato de Jaunpur (Sharqi);1387 Sultanato de Jaunpur (Sharqi);1399 Sultanato de Jaunpur (Sharqi)
Dorogobuzh 33.3 54.91|1375 Grão-Ducado da Lituânia;1387 Grão-Ducado da Lituânia;1399 Grão-Ducado da Lituânia
Starodub 32.77 52.59|1375 Grão-Ducado da Lituânia;1387 Grão-Ducado da Lituânia;1399 Grão-Ducado da Lituânia
Baturyn 32.88 51.34|1375 Grão-Ducado da Lituânia;1387 Grão-Ducado da Lituânia;1399 Grão-Ducado da Lituânia
Hlukhiv 33.91 51.68|1375 Grão-Ducado da Lituânia;1387 Grão-Ducado da Lituânia;1399 Grão-Ducado da Lituânia
São_Petersburgo 30.35 59.93|1375 República de Novgorod;1387 República de Novgorod;1399 República de Novgorod
Freiburg 7.85 48.0|1375 Tirol e Áustria Anterior (Sigismundo);1387 Tirol e Áustria Anterior (Sigismundo);1399 Tirol e Áustria Anterior (Sigismundo)
Merano 11.16 46.67|1375 Tirol e Áustria Anterior (Sigismundo);1387 Tirol e Áustria Anterior (Sigismundo);1399 Tirol e Áustria Anterior (Sigismundo)
Ahmadnagar 74.74 19.1|1375 Sultanato Bahmânida;1387 Sultanato Bahmânida;1399 Sultanato Bahmânida
Kuwait 47.98 29.37|1375 Costa do Cuaite (tribos árabes);1387 Costa do Cuaite (tribos árabes);1399 Costa do Cuaite (tribos árabes)
Port_of_Spain -61.51 10.65|1375 Povos indígenas;1387 Povos indígenas;1399 Povos indígenas
Daulatabad 75.21 19.94|1375 Sultanato Bahmânida;1387 Sultanato Bahmânida;1399 Sultanato Bahmânida
Cirebon 108.56 -6.71|1375 Reino da Sunda (Pajajaran);1387 Reino da Sunda (Pajajaran);1399 Reino da Sunda (Pajajaran)
Port-de-Paix -72.83 19.92|1375 Hispaniola (cacicados taínos);1387 Hispaniola (cacicados taínos);1399 Hispaniola (cacicados taínos)
Cap-Haïtien -72.2 19.76|1375 Hispaniola (cacicados taínos);1387 Hispaniola (cacicados taínos);1399 Hispaniola (cacicados taínos)
Porto_Príncipe -72.34 18.54|1375 Hispaniola (cacicados taínos);1387 Hispaniola (cacicados taínos);1399 Hispaniola (cacicados taínos)
Pune 73.86 18.52|1375 Sultanato Bahmânida;1387 Sultanato Bahmânida;1399 Sultanato Bahmânida
Nashik 73.79 20.0|1375 Sultanato Bahmânida;1387 Sultanato Bahmânida;1399 Sultanato Bahmânida
Raigad 73.44 18.23|1375 Sultanato Bahmânida;1387 Sultanato Bahmânida;1399 Sultanato Bahmânida
Porto_Longone 10.4 42.77|1375 Coroa de Aragão;1387 Coroa de Aragão;1399 Coroa de Aragão
Golmud 94.9 36.4|1375 Kokonor (tibetanos e mongóis locais);1387 Kokonor (tibetanos e mongóis locais);1399 Kokonor (tibetanos e mongóis locais)
Lefkada 20.7 38.75|1375 Condado Palatino de Cefalônia e Zacinto ;1387 Condado Palatino de Cefalônia e Zacinto ;1399 Condado Palatino de Cefalônia e Zacinto 
Urga 106.9 47.92|1375 Yuan do Norte (mongóis do norte);1387 Yuan do Norte (mongóis do norte);1399 Yuan do Norte (mongóis do norte)
Madri -3.7 40.42|1375 Coroa de Castela;1387 Coroa de Castela;1399 Coroa de Castela
Lêucade 20.7 38.83|1375 Condado Palatino de Cefalônia e Zacinto ;1387 Condado Palatino de Cefalônia e Zacinto ;1399 Condado Palatino de Cefalônia e Zacinto 
Mahón 4.26 39.88|1375 Coroa de Aragão;1387 Coroa de Aragão;1399 Coroa de Aragão
Orbetello 11.21 42.46|1375 Coroa de Aragão;1387 Coroa de Aragão;1399 Coroa de Aragão
Imotski 17.21 43.45|1375 Reino da Hungria;1387 Reino da Hungria;1399 Reino da Hungria
San_Sebastián -1.98 43.32|1375 Coroa de Castela;1387 Coroa de Castela;1399 Coroa de Castela
Sambalpur 83.97 21.47|1375 Reino de Patna (chauhans);1387 Reino de Patna (chauhans);1399 Reino de Patna (chauhans)
Balangir 83.49 20.72|1375 Reino de Patna (chauhans);1387 Reino de Patna (chauhans);1399 Reino de Patna (chauhans)
Nsawam -0.35 5.81|1375 Acãs de Akwamu (chefias);1387 Acãs de Akwamu (chefias);1399 Acãs de Akwamu (chefias)
Nagpur 79.09 21.15|1375 Chefias gonds de Deogarh;1387 Chefias gonds de Deogarh;1399 Chefias gonds de Deogarh
Katmandu 85.32 27.71|1375 Reino Malla (Yaksha Malla);1387 Reino Malla (Yaksha Malla);1399 Reino Malla (Yaksha Malla)
Kherson 32.61 46.64|1375 Campos Selvagens (estepe);1387 Campos Selvagens (estepe);1399 Campos Selvagens (estepe)
Santo_Domingo -69.9 18.48|1375 Hispaniola (cacicados taínos);1387 Hispaniola (cacicados taínos);1399 Hispaniola (cacicados taínos)
Varsóvia 21.01 52.23|1375 Ducado da Mas;1387 Ducado da Mas;1399 Ducado da Mas
Durazzo 19.46 41.33|1375 República de Ven;1387 República de Ven;1399 República de Ven
Parma 10.33 44.8|1375 Ducado de Milão;1387 Ducado de Milão;1399 Ducado de Milão
Faenza 11.88 44.29|1375 Faenza;1387 Faenza;1399 Faenza
Módena 10.93 44.65|1375 Ducado de;1387 Ducado de;1399 Ducado de
Pamplona -1.64 42.81|1375 Reino de Nav;1387 Reino de Nav;1399 Reino de Nav
Tournai 3.39 50.61|1375 Reino da França;1387 Reino da França;1399 Reino da França
Groninga 6.57 53.22|1375 Groninga e;1387 Groninga e;1399 Groninga e
Utrecht 5.12 52.09|1375 Principado-Bispado de Utr;1387 Principado-Bispado de Utr;1399 Principado-Bispado de Utr
Basileia 7.59 47.55|1375 Cidade Livre;1387 Cidade Livre;1399 Cidade Livre
Lugano 8.95 46.01|1375 Ducado de Milão;1387 Ducado de Milão;1399 Ducado de Milão
Landshut 12.15 48.54|1375 Ducado da Baviera-Lan;1387 Ducado da Baviera-Lan;1399 Ducado da Baviera-Lan
Kufstein 12.17 47.58|1375 Ducado da Baviera-Lan;1387 Ducado da Baviera-Lan;1399 Ducado da Baviera-Lan
Cleves 6.14 51.79|1375 Ducado de Cle;1387 Ducado de Cle;1399 Ducado de Cle
Düsseldorf 6.78 51.23|1375 Ducados de Jülich e;1387 Ducados de Jülich e;1399 Ducados de Jülich e
Marrakech -7.99 31.63|1375 Emirado de Mar;1387 Emirado de Mar;1399 Emirado de Mar
Orã -0.64 35.7|1375 Reino Zia;1387 Reino Zia;1399 Reino Zia
Bugia 5.07 36.75|1375 Reino Haf;1387 Reino Haf;1399 Reino Haf
Argel 3.02 36.72|1375 Argel (Tha;1387 Argel (Tha;1399 Argel (Tha
Tlemcen -1.31 34.88|1375 Reino Zia;1387 Reino Zia;1399 Reino Zia
Constantina 6.61 36.36|1375 Reino Haf;1387 Reino Haf;1399 Reino Haf
Túnis 10.1 36.78|1375 Reino Haf;1387 Reino Haf;1399 Reino Haf
Meca 39.83 21.42|1375 Xerifado de Meca (vas;1387 Xerifado de Meca (vas;1399 Xerifado de Meca (vas
Maraş 36.93 37.58|1375 Beilhique de Dul;1387 Beilhique de Dul;1399 Beilhique de Dul
Adana 35.32 37.0|1375 Beilhique de Ram;1387 Beilhique de Ram;1399 Beilhique de Ram
Diyarbakır 40.24 37.91|1375 Confederação Aq;1387 Confederação Aq;1399 Confederação Aq
Sari 53.06 36.57|1375 Principados do Cás;1387 Principados do Cás;1399 Principados do Cás
Turfan 89.18 42.95|1375 Mogulistão;1387 Mogulistão;1399 Mogulistão
Astracã 48.03 46.35|1375 Grande Horda;1387 Grande Horda;1399 Grande Horda
Gwalior 78.18 26.22|1375 Reino de Gwa;1387 Reino de Gwa;1399 Reino de Gwa
Chanderi 78.14 24.71|1375 Sultanato de Mal;1387 Sultanato de Mal;1399 Sultanato de Mal
Mandu 75.4 22.36|1375 Sultanato de Mal;1387 Sultanato de Mal;1399 Sultanato de Mal
Thatta 67.92 24.75|1375 Sind (dinastia Sam;1387 Sind (dinastia Sam;1399 Sind (dinastia Sam
Golconda 78.4 17.38|1375 Sultanato Bah;1387 Sultanato Bah;1399 Sultanato Bah
Sadiya 95.67 27.83|1375 Reino Chu;1387 Reino Chu;1399 Reino Chu
Kalutara 79.96 6.58|1375 Reino de Kotte;1387 Reino de Kotte;1399 Reino de Kotte
Ratnapura 80.4 6.68|1375 Reino de Kotte;1387 Reino de Kotte;1399 Reino de Kotte
Toungoo 96.43 18.94|1375 Reino de Ava;1387 Reino de Ava;1399 Reino de Ava
Pegu 96.48 17.34|1375 Reino de Han;1387 Reino de Han;1399 Reino de Han
Johor Bahru 103.74 1.5|1375 Sultanato de Mal;1387 Sultanato de Mal;1399 Sultanato de Mal
Pasai 97.15 5.1|1375 Reinos do nor;1387 Reinos do nor;1399 Reinos do nor
Muscat 58.55 23.55|1375 Reino de Orm;1387 Reino de Orm;1399 Reino de Orm
Manama 50.55 26.15|1375 Bahrein (Sul;1387 Bahrein (Sul;1399 Bahrein (Sul
Saná 44.2 15.35|1375 Imamato;1387 Imamato;1399 Imamato
Soba 32.68 15.52|1375 Reino de Aló;1387 Reino de Aló;1399 Reino de Aló
Tenochtitlan -99.13 19.43|1375 Império Ast;1387 Império Ast;1399 Império Ast
Tzintzuntzan -101.58 19.63|1375 Reino Pur;1387 Reino Pur;1399 Reino Pur
Mérida (T'hó) -89.62 20.97|1375 Chakán;1387 Chakán;1399 Chakán
Chichén -88.57 20.68|1375 Cupul;1387 Cupul;1399 Cupul
Chetumal -88.3 18.5|1375 Chetumal;1387 Chetumal;1399 Chetumal
Quito -78.51 -0.22|1375 Império Inca;1387 Império Inca;1399 Império Inca
Lima -77.03 -12.05|1375 Império Inca;1387 Império Inca;1399 Império Inca
Camerino 13.07 43.14|1375 Senhorio de Camerino;1387 Senhorio de Camerino;1399 Senhorio de Camerino
Raigama 80.1 6.7|1375 Reino de Kotte;1387 Reino de Kotte;1399 Reino de Kotte
Cidade_do_México -99.13 19.43|1375 Império Asteca;1387 Império Asteca;1399 Império Asteca
Guatemala -90.73 14.56|1375 América Central (estados maias e outros ;1387 América Central (estados maias e outros ;1399 América Central (estados maias e outros 
Santa_Marta -74.2 11.23|1375 Kogui/Kaggabba;1387 Kogui/Kaggabba;1399 Kogui/Kaggabba
Panamá -79.52 8.98|1375 Povos indígenas;1387 Povos indígenas;1399 Povos indígenas
Taungu 96.43 18.94|1375 Reino de Ava;1387 Reino de Ava;1399 Reino de Ava
Agadir -9.55 30.42|1375 Chefias do Sus;1387 Chefias do Sus;1399 Chefias do Sus
Sana 44.21 15.35|1375 Imamato zaidita do Iêmen;1387 Imamato zaidita do Iêmen;1399 Imamato zaidita do Iêmen
Providência -81.37 13.35|1375 Muíscas e outros povos indígenas;1387 Muíscas e outros povos indígenas;1399 Muíscas e outros povos indígenas
Siak 102.05 0.8|1375 Sultanato de Malaca;1387 Sultanato de Malaca;1399 Sultanato de Malaca
Orenburg 55.1 51.77|1375 Grande Horda Nogai;1387 Grande Horda Nogai;1399 Grande Horda Nogai
Kuala_Selangor 101.28 3.33|1375 Sultanato de Malaca;1387 Sultanato de Malaca;1399 Sultanato de Malaca
Roatán -86.53 16.33|1375 América Central (estados maias e outros ;1387 América Central (estados maias e outros ;1399 América Central (estados maias e outros 
Bejaia 5.07 36.75|1375 Reino Haféssida de Túnis;1387 Reino Haféssida de Túnis;1399 Reino Haféssida de Túnis
Galle 80.22 6.06|1375 Reino de Kotte;1387 Reino de Kotte;1399 Reino de Kotte
Hyderabad-Sind 68.37 25.39|1375 Sind (dinastia Samma);1387 Sind (dinastia Samma);1399 Sind (dinastia Samma)
Ormuz 56.46 27.09|1375 Reino de Ormuz;1387 Reino de Ormuz;1399 Reino de Ormuz
Mossuril 40.6 -14.95|1375 Povos bantos;1387 Povos bantos;1399 Povos bantos
Marraquexe_45 -7.99 31.63|1375 Emirado de Marraquexe (Hintata);1387 Emirado de Marraquexe (Hintata);1399 Emirado de Marraquexe (Hintata)
Sulzbach 11.75 49.5|1375 Ducado da Baviera-Landshut;1387 Ducado da Baviera-Landshut;1399 Ducado da Baviera-Landshut
Elista 44.27 46.31|1375 Grande Horda;1387 Grande Horda;1399 Grande Horda
Mascate 58.55 23.6|1375 Reino de Ormuz;1387 Reino de Ormuz;1399 Reino de Ormuz
Kingston_Jamaica -76.8 18.02|1375 Jamaica (taínos);1387 Jamaica (taínos);1399 Jamaica (taínos)
Skradin 15.93 43.82|1375 Reino da Hungria;1387 Reino da Hungria;1399 Reino da Hungria
Neuburg 11.18 48.73|1375 Ducado da Baviera-Landshut;1387 Ducado da Baviera-Landshut;1399 Ducado da Baviera-Landshut
Cochim 76.26 9.95|1375 Reino de Cochim;1387 Reino de Cochim;1399 Reino de Cochim
Quilon 76.6 8.9|1375 Principados do centro do Kerala (Kayamku;1387 Principados do centro do Kerala (Kayamku;1399 Principados do centro do Kerala (Kayamku
Pungo_Andongo 15.58 -9.67|1375 Povos bantos;1387 Povos bantos;1399 Povos bantos
São_Tomé_de_Meliapor 80.25 13.02|1375 Império de Vijayanagara;1387 Império de Vijayanagara;1399 Império de Vijayanagara
Nojpetén -89.89 16.93|1375 América Central (estados maias e outros ;1387 América Central (estados maias e outros ;1399 América Central (estados maias e outros 
Machilipatnam 81.14 16.19|1375 Reino de Orissa (Gajapati);1387 Reino de Orissa (Gajapati);1399 Reino de Orissa (Gajapati)
Rasht 49.58 37.28|1375 Principados do Cáspio (Gilan e Mazandara;1387 Principados do Cáspio (Gilan e Mazandara;1399 Principados do Cáspio (Gilan e Mazandara
Ouidah 2.09 6.4|1375 Chefias huedás (Savi);1387 Chefias huedás (Savi);1399 Chefias huedás (Savi)
Tiberíades 35.53 32.79|1375 Sultanato Mameluco;1387 Sultanato Mameluco;1399 Sultanato Mameluco
Acre 35.08 32.93|1375 Sultanato Mameluco;1387 Sultanato Mameluco;1399 Sultanato Mameluco
Haifa 34.99 32.82|1375 Sultanato Mameluco;1387 Sultanato Mameluco;1399 Sultanato Mameluco
Girga 31.89 26.34|1375 Sultanato Mameluco;1387 Sultanato Mameluco;1399 Sultanato Mameluco
Mulhouse 7.34 47.75|1375 Cidade Livre Imperial de Mulhouse;1387 Cidade Livre Imperial de Mulhouse;1399 Cidade Livre Imperial de Mulhouse
El_Jadida -8.5 33.25|1375 Emirado de Marraquexe (Hintata);1387 Emirado de Marraquexe (Hintata);1399 Emirado de Marraquexe (Hintata)
Sennar 33.57 13.55|1375 Reino de Alódia (Soba);1387 Reino de Alódia (Soba);1399 Reino de Alódia (Soba)
El_Obeid 30.22 13.18|1375 Reino de Alódia (Soba);1387 Reino de Alódia (Soba);1399 Reino de Alódia (Soba)
Bratislava 17.11 48.15|1375 Reino da Hun;1387 Reino da Hun;1399 Reino da Hun
Cluj 23.6 46.77|1375 Reino da Hun;1387 Reino da Hun;1399 Reino da Hun
Zagreb 15.98 45.81|1375 Reino da Hun;1387 Reino da Hun;1399 Reino da Hun
Bender 29.48 46.83|1375 Principado da Mol;1387 Principado da Mol;1399 Principado da Mol
Náuplia 22.8 37.57|1375 República de Ven;1387 República de Ven;1399 República de Ven
Naxos 25.45 37.07|1375 Ducado de Naxos;1387 Ducado de Naxos;1399 Ducado de Naxos
Florença 11.26 43.77|1375 República de Flo;1387 República de Flo;1399 República de Flo
Casale 8.45 45.13|1375 Marquesado de Mon;1387 Marquesado de Mon;1399 Marquesado de Mon
Mântua 10.79 45.16|1375 Marquesado de Mân;1387 Marquesado de Mân;1399 Marquesado de Mân
Chambéry 5.92 45.57|1375 Ducado de Sab;1387 Ducado de Sab;1399 Ducado de Sab
Lausanne 6.63 46.52|1375 Principado-Bispado de Lau;1387 Principado-Bispado de Lau;1399 Principado-Bispado de Lau
Genebra 6.14 46.2|1375 Principado-Bispado de Gen;1387 Principado-Bispado de Gen;1399 Principado-Bispado de Gen
Nantes -1.55 47.22|1375 Ducado da Bre;1387 Ducado da Bre;1399 Ducado da Bre
Constança 9.18 47.685|1375 Cidade Livre Imperial de Con;1387 Cidade Livre Imperial de Con;1399 Cidade Livre Imperial de Con
Dublin -6.26 53.35|1375 Senhorio da Irl;1387 Senhorio da Irl;1399 Senhorio da Irl
Shamakhi 48.64 40.63|1375 Xirvan;1387 Xirvan;1399 Xirvan
Gaur 88.13 24.87|1375 Sultanato de Bengala;1387 Sultanato de Bengala;1399 Sultanato de Bengala
Hampi 76.46 15.34|1375 Império de Vij;1387 Império de Vij;1399 Império de Vij
Ava 95.98 21.86|1375 Reino de Ava;1387 Reino de Ava;1399 Reino de Ava
Montevidéu -56.1 -34.7|1375 Charruas;1387 Charruas;1399 Charruas
Corrientes -58.7 -27.6|1375 Charruas;1387 Charruas;1399 Charruas
Salto -57.5 -31.4|1375 Charruas;1387 Charruas;1399 Charruas
Pinerolo 7.33 44.88|1375 Ducado de Saboia;1387 Ducado de Saboia;1399 Ducado de Saboia
Gex 6.06 46.33|1375 Ducado de Saboia;1387 Ducado de Saboia;1399 Ducado de Saboia
Thonon 6.48 46.37|1375 Ducado de Saboia;1387 Ducado de Saboia;1399 Ducado de Saboia
Szigetvár 17.8 46.05|1375 Reino da Hungria;1387 Reino da Hungria;1399 Reino da Hungria
Bago 96.48 17.34|1375 Reino de Hanthawaddy (Pegu);1387 Reino de Hanthawaddy (Pegu);1399 Reino de Hanthawaddy (Pegu)
La_Goleta 10.305 36.818|1375 Reino Haféssida de Túnis;1387 Reino Haféssida de Túnis;1399 Reino Haféssida de Túnis
Vilcabamba -73.2 -12.9|1375 Império Inca;1387 Império Inca;1399 Império Inca
Salvador -38.5 -12.97|1375 Povos indígenas;1387 Povos indígenas;1399 Povos indígenas
Bourg 5.23 46.2|1375 Ducado de Saboia;1387 Ducado de Saboia;1399 Ducado de Saboia
Fiľakovo 19.82 48.27|1375 Reino da Hungria;1387 Reino da Hungria;1399 Reino da Hungria
Bourg-en-Bresse 5.23 46.2|1375 Ducado de Saboia;1387 Ducado de Saboia;1399 Ducado de Saboia
Brașov 25.6 45.65|1375 Reino da Hungria;1387 Reino da Hungria;1399 Reino da Hungria
Yangon 96.15 16.8|1375 Reino de Hanthawaddy (Pegu);1387 Reino de Hanthawaddy (Pegu);1399 Reino de Hanthawaddy (Pegu)
Lučenec_Sul 19.66 48.2|1375 Reino da Hungria;1387 Reino da Hungria;1399 Reino da Hungria
Košice 21.26 48.72|1375 Reino da Hungria;1387 Reino da Hungria;1399 Reino da Hungria
Palmares -36.05 -9.17|1375 Povos indígenas;1387 Povos indígenas;1399 Povos indígenas
Jacarta 106.83 -6.18|1375 Reino da Sunda (Pajajaran);1387 Reino da Sunda (Pajajaran);1399 Reino da Sunda (Pajajaran)
Karlsruhe 8.4 49.01|1375 Margraviato de Baden;1387 Margraviato de Baden;1399 Margraviato de Baden
Kassa_Košice 21.26 48.72|1375 Reino da Hungria;1387 Reino da Hungria;1399 Reino da Hungria
Satu_Mare 22.88 47.79|1375 Reino da Hungria;1387 Reino da Hungria;1399 Reino da Hungria
Fenestrelle 7.05 45.04|1375 Ducado de Saboia;1387 Ducado de Saboia;1399 Ducado de Saboia
Lugoj 21.9 45.69|1375 Reino da Hungria;1387 Reino da Hungria;1399 Reino da Hungria
Debrecen 21.63 47.53|1375 Reino da Hungria;1387 Reino da Hungria;1399 Reino da Hungria
Bahawalpur 71.68 29.4|1375 Sultanato de Multan (Langah);1387 Sultanato de Multan (Langah);1399 Sultanato de Multan (Langah)
Ujjain 75.77 23.18|1375 Sultanato de Malwa;1387 Sultanato de Malwa;1399 Sultanato de Malwa
Serang 106.15 -6.15|1375 Reino da Sunda (Pajajaran);1387 Reino da Sunda (Pajajaran);1399 Reino da Sunda (Pajajaran)
Nagykanizsa 16.99 46.45|1375 Reino da Hungria;1387 Reino da Hungria;1399 Reino da Hungria
Vác 19.13 47.78|1375 Reino da Hungria;1387 Reino da Hungria;1399 Reino da Hungria
Şamaxı 48.64 40.63|1375 Xirvan (xirvanxás);1387 Xirvan (xirvanxás);1399 Xirvan (xirvanxás)
Rastatt 8.2 48.86|1375 Margraviato de Baden;1387 Margraviato de Baden;1399 Margraviato de Baden
Cao_Bằng 106.26 22.67|1375 Đại Việt (dinastia Lê);1387 Đại Việt (dinastia Lê);1399 Đại Việt (dinastia Lê)
Hue 107.59 16.46|1375 Đại Việt (dinastia Lê);1387 Đại Việt (dinastia Lê);1399 Đại Việt (dinastia Lê)
Kinsale -8.52 51.71|1375 Senhorio da Irlanda (Inglaterra);1387 Senhorio da Irlanda (Inglaterra);1399 Senhorio da Irlanda (Inglaterra)
Nijni_Novgorod 44.0 56.33|1375 Grão-Principado de Moscou;1387 Grão-Principado de Moscou;1399 Grão-Principado de Moscou
Budapeste_46 19.04 47.5|1375 Reino da Hungria;1387 Reino da Hungria;1399 Reino da Hungria
Székesfehérvár 18.41 47.19|1375 Reino da Hungria;1387 Reino da Hungria;1399 Reino da Hungria
Recife -34.93 -8.06|1375 Povos indígenas;1387 Povos indígenas;1399 Povos indígenas
Stralsund 13.08 54.31|1375 Ducado da Pomerânia;1387 Ducado da Pomerânia;1399 Ducado da Pomerânia
Szczecin 14.55 53.43|1375 Ducado da Pomerânia;1387 Ducado da Pomerânia;1399 Ducado da Pomerânia
Kołobrzeg 15.6 54.15|1375 Ducado da Pomerânia;1387 Ducado da Pomerânia;1399 Ducado da Pomerânia
Lębork 17.75 54.54|1375 Ducado da Pomerânia;1387 Ducado da Pomerânia;1399 Ducado da Pomerânia
Gryfino_leste 14.6 53.25|1375 Ducado da Pomerânia;1387 Ducado da Pomerânia;1399 Ducado da Pomerânia
Sedan 4.94 49.7|1375 Senhorio de Sedan;1387 Senhorio de Sedan;1399 Senhorio de Sedan
Limerick -8.6 52.65|1375 Senhorio da Irlanda (Inglaterra);1387 Senhorio da Irlanda (Inglaterra);1399 Senhorio da Irlanda (Inglaterra)
Galway -8.95 53.3|1375 Senhorio da Irlanda (Inglaterra);1387 Senhorio da Irlanda (Inglaterra);1399 Senhorio da Irlanda (Inglaterra)
Belize -88.2 17.5|1375 Dzuluinicob (província maia);1387 Dzuluinicob (província maia);1399 Dzuluinicob (província maia)
Budapeste_45 19.04 47.5|1375 Reino da Hungria;1387 Reino da Hungria;1399 Reino da Hungria
Bratislava_45 17.11 48.17|1375 Reino da Hungria;1387 Reino da Hungria;1399 Reino da Hungria
Nagapattinam 79.83 10.77|1375 Império de Vijayanagara;1387 Império de Vijayanagara;1399 Império de Vijayanagara
Philippeville 4.54 50.2|1375 Principado-Bispado de Liège;1387 Principado-Bispado de Liège;1399 Principado-Bispado de Liège
Mariembourg 4.52 50.1|1375 Principado-Bispado de Liège;1387 Principado-Bispado de Liège;1399 Principado-Bispado de Liège
Budapeste 19.04 47.5|1375 Reino da Hungria;1387 Reino da Hungria;1399 Reino da Hungria
Komárno 18.13 47.76|1375 Reino da Hungria;1387 Reino da Hungria;1399 Reino da Hungria
Mumbai 72.88 19.07|1375 Sultanato de Guzerate;1387 Sultanato de Guzerate;1399 Sultanato de Guzerate
Padang 100.4 -0.93|1375 Reino de Pagaruyung (Minangkabau);1387 Reino de Pagaruyung (Minangkabau);1399 Reino de Pagaruyung (Minangkabau)
Colônia_do_Sacramento -57.75 -34.42|1375 Charruas, chanás e guaranis;1387 Charruas, chanás e guaranis;1399 Charruas, chanás e guaranis
Bratislava_44 17.11 48.15|1375 Reino da Hungria;1387 Reino da Hungria;1399 Reino da Hungria
Neuchâtel 6.93 47.0|1375 Condado de Neuchâtel;1387 Condado de Neuchâtel;1399 Condado de Neuchâtel
Caracas -66.9 10.48|1375 Povos indígenas;1387 Povos indígenas;1399 Povos indígenas
Rosário -60.65 -32.95|1375 Puelmapu (mapuches, ranqueles e tehuelch;1387 Puelmapu (mapuches, ranqueles e tehuelch;1399 Puelmapu (mapuches, ranqueles e tehuelch
Brod 18.0 45.1|1375 Reino da Hungria;1387 Reino da Hungria;1399 Reino da Hungria
Thane 72.97 19.2|1375 Sultanato de Guzerate;1387 Sultanato de Guzerate;1399 Sultanato de Guzerate
Bassein 72.83 19.37|1375 Sultanato de Guzerate;1387 Sultanato de Guzerate;1399 Sultanato de Guzerate
Santo_Ângelo -54.26 -28.3|1375 Charruas, chanás e guaranis;1387 Charruas, chanás e guaranis;1399 Charruas, chanás e guaranis
Rivera -55.55 -30.9|1375 Charruas, chanás e guaranis;1387 Charruas, chanás e guaranis;1399 Charruas, chanás e guaranis
Masoller -55.19 -31.16|1375 Charruas, chanás e guaranis;1387 Charruas, chanás e guaranis;1399 Charruas, chanás e guaranis
Encarnação -55.87 -27.3|1375 Mbya;1387 Mbya;1399 Mbya
Gondar 37.46 12.6|1375 Abissínia;1387 Abissínia;1399 Abissínia
Quelimane 36.89 -17.88|1375 Povos bantos;1387 Povos bantos;1399 Povos bantos
Antananarivo 47.52 -18.91|1375 Chefias merinas;1387 Chefias merinas;1399 Chefias merinas
La_Paz -68.15 -16.5|1375 Império Inca;1387 Império Inca;1399 Império Inca
Tartu 26.72 58.38|1375 Bispado de Dor;1387 Bispado de Dor;1399 Bispado de Dor
Cēsis 25.27 57.31|1375 Livônia (Ordem;1387 Livônia (Ordem;1399 Livônia (Ordem
Riga 24.11 56.95|1375 Livônia (Ordem/Arcebispado de Riga;1387 Livônia (Ordem/Arcebispado de Riga;1399 Livônia (Ordem/Arcebispado de Riga
Tallinn 24.75 59.44|1375 Livônia (Ordem;1387 Livônia (Ordem;1399 Livônia (Ordem
Kuressaare 22.49 58.25|1375 Bispado de Ösel;1387 Bispado de Ösel;1399 Bispado de Ösel
Jelgava 23.72 56.65|1375 Livônia (Ordem;1387 Livônia (Ordem;1399 Livônia (Ordem
Vilnius 25.28 54.69|1375 Grão-Ducado da Lit;1387 Grão-Ducado da Lit;1399 Grão-Ducado da Lit
Cracóvia 19.94 50.06|1375 Reino da Pol;1387 Reino da Pol;1399 Reino da Pol
Kazan 49.12 55.79|1375 Canato de Caz;1387 Canato de Caz;1399 Canato de Caz
Ufa 55.97 54.74|1375 Bashk;1387 Bashk;1399 Bashk
Dithmarschen_Heide 9.1 54.2|1375 República de Dith;1387 República de Dith;1399 República de Dith
Kassel 9.48 51.31|1375 Landgraviato de Hesse;1387 Landgraviato de Hesse;1399 Landgraviato de Hesse
Jever 7.9 53.57|1375 Senhorio de Jever;1387 Senhorio de Jever;1399 Senhorio de Jever
Schwerin 11.41 53.63|1375 Ducado de Mecklemburgo;1387 Ducado de Mecklemburgo;1399 Ducado de Mecklemburgo
Metz 6.18 49.12|1375 Bispados de Metz;1387 Bispados de Metz;1399 Bispados de Metz
Calais 1.86 50.95|1375 Pale de Cal;1387 Pale de Cal;1399 Pale de Cal
Montalcino 11.49 43.06|1375 República de Siena;1387 República de Siena;1399 República de Siena
Quios 26.1 38.37|1375 Quios;1387 Quios;1399 Quios
Ulcinj 19.21 41.93|1375 República de Ven;1387 República de Ven;1399 República de Ven
Lisboa -9.14 38.71|1375 Reino de Portugal;1387 Reino de Portugal;1399 Reino de Portugal
Ahmedabad 72.58 23.02|1375 Sultanato de Guz;1387 Sultanato de Guz;1399 Sultanato de Guz
Colombo 79.86 6.93|1375 Reino de Kotte/Ceilão;1387 Reino de Kotte/Ceilão;1399 Reino de Kotte/Ceilão
Kotte 79.9 6.89|1375 Reino de Kotte;1387 Reino de Kotte;1399 Reino de Kotte
Mrauk-U 93.19 20.59|1375 Reino de Mrauk;1387 Reino de Mrauk;1399 Reino de Mrauk
Chiang_Mai 98.98 18.79|1375 Reino de Lan Na;1387 Reino de Lan Na;1399 Reino de Lan Na
Ayutthaya 100.57 14.35|1375 Reino de Ayutthaya (Sião);1387 Reino de Ayutthaya (Sião);1399 Reino de Ayutthaya (Sião)
Vientiane 102.6 17.97|1375 Reino de Lan Xang;1387 Reino de Lan Xang;1399 Reino de Lan Xang
Mombaça 39.60 -3.95|1375 Sultanato de Mom;1387 Sultanato de Mom;1399 Sultanato de Mom
Harar 42.12 9.31|1375 Sultanato de Adal;1387 Sultanato de Adal;1399 Sultanato de Adal
Gao -0.04 16.27|1375 Império Songai;1387 Império Songai;1399 Império Songai
Temuco -72.6 -38.74|1375 Wallmapu;1387 Wallmapu;1399 Wallmapu
Ehrenbreitstein 7.615 50.365|1375 Eleitorado de Tré;1387 Eleitorado de Tré;1399 Eleitorado de Tré
Reval 24.75 59.44|1375 Livônia (Ordem Teutônica);1387 Livônia (Ordem Teutônica);1399 Livônia (Ordem Teutônica)
Põltsamaa 25.97 58.65|1375 Livônia (Ordem Teutônica);1387 Livônia (Ordem Teutônica);1399 Livônia (Ordem Teutônica)
Udaipur 73.71 24.58|1375 Reinos rajputes (Mewar, Marwar, Amber e ;1387 Reinos rajputes (Mewar, Marwar, Amber e ;1399 Reinos rajputes (Mewar, Marwar, Amber e 
Angol -72.7 -37.8|1375 Wallmapu (mapuches independentes);1387 Wallmapu (mapuches independentes);1399 Wallmapu (mapuches independentes)
Viljandi 25.6 58.36|1375 Livônia (Ordem Teutônica);1387 Livônia (Ordem Teutônica);1399 Livônia (Ordem Teutônica)
Pärnu 24.5 58.39|1375 Bispado de Ösel-Wiek;1387 Bispado de Ösel-Wiek;1399 Bispado de Ösel-Wiek
Amboina 128.18 -3.7|1375 Molucas (Ternate, Tidore e outros);1387 Molucas (Ternate, Tidore e outros);1399 Molucas (Ternate, Tidore e outros)
Mergui 98.6 12.44|1375 Reino de Ayutthaya (Sião);1387 Reino de Ayutthaya (Sião);1399 Reino de Ayutthaya (Sião)
Osorno -73.14 -40.57|1375 Wallmapu (mapuches independentes);1387 Wallmapu (mapuches independentes);1399 Wallmapu (mapuches independentes)
Mirandola 11.07 44.89|1375 Condado de Mirandola;1387 Condado de Mirandola;1399 Condado de Mirandola
Savanur 75.33 14.97|1375 Império de Vijayanagara;1387 Império de Vijayanagara;1399 Império de Vijayanagara
Lassa 91.1 29.65|1375 Tibete (Rinpungpa);1387 Tibete (Rinpungpa);1399 Tibete (Rinpungpa)
Gingee 79.42 12.25|1375 Império de Vijayanagara;1387 Império de Vijayanagara;1399 Império de Vijayanagara
Vellore 79.13 12.92|1375 Império de Vijayanagara;1387 Império de Vijayanagara;1399 Império de Vijayanagara
Lhasa 91.1 29.65|1375 Tibete (Rinpungpa);1387 Tibete (Rinpungpa);1399 Tibete (Rinpungpa)
Vinnytsia 28.47 49.23|1375 Grão-Ducado da Lituânia;1387 Grão-Ducado da Lituânia;1399 Grão-Ducado da Lituânia
Kolar 78.13 13.14|1375 Império de Vijayanagara;1387 Império de Vijayanagara;1399 Império de Vijayanagara
Pereiaslav 31.45 50.07|1375 Grão-Ducado da Lituânia;1387 Grão-Ducado da Lituânia;1399 Grão-Ducado da Lituânia
Chyhyryn 32.66 49.08|1375 Grão-Ducado da Lituânia;1387 Grão-Ducado da Lituânia;1399 Grão-Ducado da Lituânia
Bratslav 28.94 48.82|1375 Grão-Ducado da Lituânia;1387 Grão-Ducado da Lituânia;1399 Grão-Ducado da Lituânia
Bila_Tserkva 30.11 49.8|1375 Grão-Ducado da Lituânia;1387 Grão-Ducado da Lituânia;1399 Grão-Ducado da Lituânia
Kyiv 30.52 50.45|1375 Grão-Ducado da Lituânia;1387 Grão-Ducado da Lituânia;1399 Grão-Ducado da Lituânia
Poltava 34.55 49.59|1375 Grão-Ducado da Lituânia;1387 Grão-Ducado da Lituânia;1399 Grão-Ducado da Lituânia
Madras 80.27 13.08|1375 Império de Vijayanagara;1387 Império de Vijayanagara;1399 Império de Vijayanagara
Gurramkonda 78.58 13.78|1375 Império de Vijayanagara;1387 Império de Vijayanagara;1399 Império de Vijayanagara
Kadapa 78.82 14.47|1375 Império de Vijayanagara;1387 Império de Vijayanagara;1399 Império de Vijayanagara
Arcot 79.33 12.9|1375 Império de Vijayanagara;1387 Império de Vijayanagara;1399 Império de Vijayanagara
Mangalore 74.86 12.88|1375 Império de Vijayanagara;1387 Império de Vijayanagara;1399 Império de Vijayanagara
Minsk 27.57 53.9|1375 Grão-Ducado da Lituânia;1387 Grão-Ducado da Lituânia;1399 Grão-Ducado da Lituânia
Thanjavur 79.13 10.79|1375 Império de Vijayanagara;1387 Império de Vijayanagara;1399 Império de Vijayanagara
Hofuf 49.58 25.38|1375 Tribos árabes;1387 Tribos árabes;1399 Tribos árabes
Ramanathapuram 78.83 9.37|1375 Império de Vijayanagara;1387 Império de Vijayanagara;1399 Império de Vijayanagara
Nikopol 34.4 47.57|1375 Campos Selvagens (estepe);1387 Campos Selvagens (estepe);1399 Campos Selvagens (estepe)
Surat 72.83 21.2|1375 Sultanato de Guzerate;1387 Sultanato de Guzerate;1399 Sultanato de Guzerate
Bharuch 72.99 21.7|1375 Sultanato de Guzerate;1387 Sultanato de Guzerate;1399 Sultanato de Guzerate
Savannah -81.09 32.08|1375 Chefias mississipianas (Coosa e outras);1387 Chefias mississipianas (Coosa e outras);1399 Chefias mississipianas (Coosa e outras)
Pensacola -87.2 30.42|1375 None;1387 None;1399 None
Rajpipla 73.5 21.87|1375 Sultanato de Guzerate;1387 Sultanato de Guzerate;1399 Sultanato de Guzerate
Jaipur 75.79 26.91|1375 Reinos rajputes (Mewar, Marwar, Amber e ;1387 Reinos rajputes (Mewar, Marwar, Amber e ;1399 Reinos rajputes (Mewar, Marwar, Amber e 
Tiruchirappalli 78.7 10.8|1375 Império de Vijayanagara;1387 Império de Vijayanagara;1399 Império de Vijayanagara
Karikal 79.83 10.92|1375 Império de Vijayanagara;1387 Império de Vijayanagara;1399 Império de Vijayanagara
Mysore 76.64 12.3|1375 Império de Vijayanagara;1387 Império de Vijayanagara;1399 Império de Vijayanagara
Bednur 75.03 13.82|1375 Império de Vijayanagara;1387 Império de Vijayanagara;1399 Império de Vijayanagara
Gorkha 84.63 28.0|1375 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1387 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1399 Reinos Chaubisi (Lamjung, Tanahun, Palpa
Chitradurga 76.4 14.23|1375 Império de Vijayanagara;1387 Império de Vijayanagara;1399 Império de Vijayanagara
Montgomery -86.3 32.38|1375 Chefias mississipianas (Coosa e outras);1387 Chefias mississipianas (Coosa e outras);1399 Chefias mississipianas (Coosa e outras)
Mendoza -68.84 -32.89|1375 Puelmapu (mapuches, ranqueles e tehuelch;1387 Puelmapu (mapuches, ranqueles e tehuelch;1399 Puelmapu (mapuches, ranqueles e tehuelch
Ferrara 11.62 44.84|1375 Ducado de Ferrara;1387 Ducado de Ferrara;1399 Ducado de Ferrara
Akhaltsikhe 42.98 41.64|1375 Atabegado;1387 Atabegado;1399 Atabegado
Burhanpur 76.23 21.31|1375 Sultanato de Kha;1387 Sultanato de Kha;1399 Sultanato de Kha
Huế 107.59 16.46|1375 Đại Việt (din;1387 Đại Việt (din;1399 Đại Việt (din
Luanda 13.24 -8.84|1375 Reino do Congo;1387 Reino do Congo;1399 Reino do Congo
San_Luis_Potosí -100.98 22.15|1375 Grande Chich;1387 Grande Chich;1399 Grande Chich
Aquisgrano_Rheinberg 6.6 51.55|1375 Eleitorado de Col;1387 Eleitorado de Col;1399 Eleitorado de Col
Göttingen 9.93 51.53|1375 Principado de Cal;1387 Principado de Cal;1399 Principado de Cal
Osterode 10.25 51.73|1375 Principado de Gru;1387 Principado de Gru;1399 Principado de Gru
Rheinberg 6.6 51.55|1375 Eleitorado de Colônia;1387 Eleitorado de Colônia;1399 Eleitorado de Colônia
Hetu_Ala 124.87 41.7|1375 Tribos jurchéns;1387 Tribos jurchéns;1399 Tribos jurchéns
Hanôver 9.73 52.37|1375 Principado de Calenberg-Göttingen;1387 Principado de Calenberg-Göttingen;1399 Principado de Calenberg-Göttingen
Bogor 106.8 -6.6|1375 Reino da Sunda (Pajajaran);1387 Reino da Sunda (Pajajaran);1399 Reino da Sunda (Pajajaran)
Olivença -7.1 38.68|1375 Reino de Portugal;1387 Reino de Portugal;1399 Reino de Portugal
Fort-Dauphin 46.98 -25.0|1375 Povos e chefias de Madagascar;1387 Povos e chefias de Madagascar;1399 Povos e chefias de Madagascar
Santa_Fé -105.94 35.69|1375 Pewa;1387 Pewa;1399 Pewa
Québec -71.21 46.81|1375 Caçadores-coletores da floresta subártic;1387 Caçadores-coletores da floresta subártic;1399 Caçadores-coletores da floresta subártic
Kumasi -1.62 6.69|1375 Estados acãs do interior;1387 Estados acãs do interior;1399 Estados acãs do interior
El_Fasher 25.35 13.63|1375 Reino Tunjur (Darfur);1387 Reino Tunjur (Darfur);1399 Reino Tunjur (Darfur)
Abomei 1.99 7.19|1375 Chefias do planalto de Abomé;1387 Chefias do planalto de Abomé;1399 Chefias do planalto de Abomé
Edimburgo -3.19 55.95|1375 Reino da Esc;1387 Reino da Esc;1399 Reino da Esc
Londres -0.13 51.5|1375 Reino da Ing;1387 Reino da Ing;1399 Reino da Ing
Vercelli 8.42 45.32|1375 Ducado de Sab;1387 Ducado de Sab;1399 Ducado de Sab
Heidelberg 8.69 49.41|1375 Eleitorado do Pal;1387 Eleitorado do Pal;1399 Eleitorado do Pal
Donauwörth 10.78 48.72|1375 Cidade Livre de Don;1387 Cidade Livre de Don;1399 Cidade Livre de Don
Asirgarh 76.29 21.47|1375 Sultanato de Kha;1387 Sultanato de Kha;1399 Sultanato de Kha
Agartala 91.28 23.83|1375 Reino de Trip;1387 Reino de Trip;1399 Reino de Trip
Shigatse 88.88 29.27|1375 Tibete;1387 Tibete;1399 Tibete
Shenyang 123.43 41.8|1375 Dinastia Ming;1387 Dinastia Ming;1399 Dinastia Ming
Tainan 120.2 23.0|1375 Povos indígenas de T/Povos aborígenes;1387 Povos indígenas de T/Povos aborígenes;1399 Povos indígenas de T/Povos aborígenes
Benguela 13.4 -12.58|1375 Povos bantos;1387 Povos bantos;1399 Povos bantos
Arguim -16.45 20.6|1375 Arguim (P;1387 Arguim (P;1399 Arguim (P
Yeniseysk 92.17 58.45|1375 Povos da Sibéria (evenques, iacutos, sam;1387 Povos da Sibéria (evenques, iacutos, sam;1399 Povos da Sibéria (evenques, iacutos, sam
Annapolis_Royal -65.4 44.75|1375 Mi'kma'ki (mi'kmaq);1387 Mi'kma'ki (mi'kmaq);1399 Mi'kma'ki (mi'kmaq)
Port_Royal_Acádia -65.5 44.75|1375 Mi'kma'ki (mi'kmaq);1387 Mi'kma'ki (mi'kmaq);1399 Mi'kma'ki (mi'kmaq)
Port_Royal -65.5 44.75|1375 Mi'kma'ki (mi'kmaq);1387 Mi'kma'ki (mi'kmaq);1399 Mi'kma'ki (mi'kmaq)
Berlim 13.4 52.52|1375 Eleitorado de Brandemburgo;1387 Eleitorado de Brandemburgo;1399 Eleitorado de Brandemburgo
Georgetown -58.16 6.81|1375 Povos indígenas;1387 Povos indígenas;1399 Povos indígenas
Fushun 123.92 41.87|1375 Dinastia Ming;1387 Dinastia Ming;1399 Dinastia Ming
Bone 120.25 -4.54|1375 Reino de Bone;1387 Reino de Bone;1399 Reino de Bone
Frankenthal 8.35 49.53|1375 Eleitorado do Pal;1387 Eleitorado do Pal;1399 Eleitorado do Pal
Amberg 11.86 49.44|1375 Eleitorado do Palatinado;1387 Eleitorado do Palatinado;1399 Eleitorado do Palatinado
Mogúncia 8.27 50.0|1375 Eleitorado de Mog;1387 Eleitorado de Mog;1399 Eleitorado de Mog
Würzburg 9.93 49.79|1375 Principado-Bispado de W;1387 Principado-Bispado de W;1399 Principado-Bispado de W
Magdeburgo 11.63 52.13|1375 Arcebispado de Mag;1387 Arcebispado de Mag;1399 Arcebispado de Mag
Wismar 11.46 53.89|1375 Ducado de Meck;1387 Ducado de Meck;1399 Ducado de Meck
Güstrow 12.18 53.8|1375 Ducado de Meck;1387 Ducado de Meck;1399 Ducado de Meck
Bremervörde 9.14 53.48|1375 Príncipe-Arc;1387 Príncipe-Arc;1399 Príncipe-Arc
Aarhus 10.15 56.16|1375 Dinamarca-N;1387 Dinamarca-N;1399 Dinamarca-N
La_Rochelle -1.15 46.16|1375 Reino da França;1387 Reino da França;1399 Reino da França
Tsaparang 79.67 31.48|1375 Reino de Guge;1387 Reino de Guge;1399 Reino de Guge
Kaiyuan 124.04 42.54|1375 Dinastia Ming;1387 Dinastia Ming;1399 Dinastia Ming
Jinzhou 121.13 41.1|1375 Dinastia Ming;1387 Dinastia Ming;1399 Dinastia Ming
Keelung 121.74 25.13|1375 Povos indígenas de T/Povos aborígenes;1387 Povos indígenas de T/Povos aborígenes;1399 Povos indígenas de T/Povos aborígenes
Ilha_de_Moçambique 40.72 -15.03|1375 *;1387 *;1399 *
Plymouth_MA -70.67 41.96|1375 Povos algonquinos do litoral (powhatans,;1387 Povos algonquinos do litoral (powhatans,;1399 Povos algonquinos do litoral (powhatans,
Boston -71.06 42.36|1375 Povos algonquinos do litoral (powhatans,;1387 Povos algonquinos do litoral (powhatans,;1399 Povos algonquinos do litoral (powhatans,
Nova_Amsterdã -73.98 40.75|1375 Lenapes;1387 Lenapes;1399 Lenapes
Yakutsk 129.73 62.03|1375 Povos da Sibéria (evenques, iacutos, sam;1387 Povos da Sibéria (evenques, iacutos, sam;1399 Povos da Sibéria (evenques, iacutos, sam
Landau 8.12 49.2|1375 Cidade Livre de Land;1387 Cidade Livre de Land;1399 Cidade Livre de Land
Quilengues 14.08 -14.08|1375 Povos bantos;1387 Povos bantos;1399 Povos bantos
Caconda 15.06 -13.74|1375 Povos bantos;1387 Povos bantos;1399 Povos bantos
Colmar 7.36 48.08|1375 Alsácia (bispado de Estrasburgo, Décapol;1387 Alsácia (bispado de Estrasburgo, Décapol;1399 Alsácia (bispado de Estrasburgo, Décapol
Philippsburg 8.45 49.23|1375 Principado-Bispado de Esp;1387 Principado-Bispado de Esp;1399 Principado-Bispado de Esp
Tobago -60.7 11.23|1375 Tobago (caribes);1387 Tobago (caribes);1399 Tobago (caribes)
Erfurt 11.03 50.98|1375 Cidade de E;1387 Cidade de E;1399 Cidade de E
Mannheim 8.47 49.49|1375 Eleitorado do Palatinado;1387 Eleitorado do Palatinado;1399 Eleitorado do Palatinado
Saarbrücken 7.0 49.24|1375 Condados de Nassau;1387 Condados de Nassau;1399 Condados de Nassau
Nova_York -73.95 40.72|1375 Lenapes;1387 Lenapes;1399 Lenapes
Braunau 13.04 48.26|1375 Ducado da Baviera;1387 Ducado da Baviera;1399 Ducado da Baviera
Montreal_ -73.6 45.5|1375 Caçadores-coletores da floresta subártic;1387 Caçadores-coletores da floresta subártic;1399 Caçadores-coletores da floresta subártic
Frankfurt 8.68 50.11|1375 Cidade Livre;1387 Cidade Livre;1399 Cidade Livre
Urumqi 87.6 43.8|1375 Oirates (dörbetes, torgutes, khoshut e z;1387 Oirates (dörbetes, torgutes, khoshut e z;1399 Oirates (dörbetes, torgutes, khoshut e z
Montreal -73.57 45.5|1375 Caçadores-coletores da floresta subártic;1387 Caçadores-coletores da floresta subártic;1399 Caçadores-coletores da floresta subártic
Pointe-à-Pitre -61.53 16.24|1375 Caribes;1387 Caribes;1399 Caribes
Kinmen 118.37 24.45|1375 Dinastia Ming;1387 Dinastia Ming;1399 Dinastia Ming
Hong_Kong 114.15 22.35|1375 Dinastia Ming;1387 Dinastia Ming;1399 Dinastia Ming
Palembang 104.75 -2.98|1375 Reino de Palembang;1387 Reino de Palembang;1399 Reino de Palembang
Guastalla 10.65 44.92|1375 Condado de Gua;1387 Condado de Gua;1399 Condado de Gua
Halberstadt 11.05 51.9|1375 Principado-Bispado de Halb;1387 Principado-Bispado de Halb;1399 Principado-Bispado de Halb
Dege 98.58 31.81|1375 Kham;1387 Kham;1399 Kham
Guiyang 106.7 26.6|1375 Dinastia Ming;1387 Dinastia Ming;1399 Dinastia Ming
Guilin 110.28 25.28|1375 Dinastia Ming;1387 Dinastia Ming;1399 Dinastia Ming
Zhoushan 122.1 30.05|1375 Dinastia Ming;1387 Dinastia Ming;1399 Dinastia Ming
Xiamen_45 118.1 24.5|1375 Dinastia Ming;1387 Dinastia Ming;1399 Dinastia Ming
Santa_Cruz_45 -64.75 17.73|1375 None;1387 None;1399 None
Xiamen 118.1 24.47|1375 Dinastia Ming;1387 Dinastia Ming;1399 Dinastia Ming
Santa_Cruz -64.75 17.73|1375 None;1387 None;1399 None
Bremen_Stade 9.47 53.6|1375 Príncipe-Arcebispado d;1387 Príncipe-Arcebispado d;1399 Príncipe-Arcebispado d
Nizhnekolymsk 160.9 68.5|1375 Povos da Sibéria (even;1387 Povos da Sibéria (even;1399 Povos da Sibéria (even
Xining 101.77 36.62|1375 Dinastia Ming;1387 Dinastia Ming;1399 Dinastia Ming
Castries -60.99 14.01|1375 Caribes;1387 Caribes;1399 Caribes
Richmond -77.44 37.54|1375 Povos algonquinos do l;1387 Povos algonquinos do l;1399 Povos algonquinos do l
Aberdeen -2.15 57.15|1375 Reino da Esc;1387 Reino da Esc;1399 Reino da Esc
Orange 4.81 44.14|1375 Principado de Or;1387 Principado de Or;1399 Principado de Or
Copenhague_45 12.53 55.67|1375 Dinamarca-N;1387 Dinamarca-N;1399 Dinamarca-N
Trondheim 10.4 63.4|1375 Dinamarca-N;1387 Dinamarca-N;1399 Dinamarca-N
Chita 113.5 52.05|1375 Transba;1387 Transba;1399 Transba
Ha_Tinh 105.88 18.34|1375 Đại Việt (d;1387 Đại Việt (d;1399 Đại Việt (d
Cidade_do_Cabo 18.45 -33.95|1375 Povos cois;1387 Povos cois;1399 Povos cois
Paramaribo -55.2 5.82|1375 Povos da Gui;1387 Povos da Gui;1399 Povos da Gui
Erie_PA -80.08 42.1|1375 Eries;1387 Eries;1399 Eries
Nerchinsk 116.55 51.98|1375 Transbai;1387 Transbai;1399 Transbai
Caiena -52.33 4.92|1375 Povos da Gui;1387 Povos da Gui;1399 Povos da Gui
Perth -3.43 56.4|1375 Reino da Esc;1387 Reino da Esc;1399 Reino da Esc
Saint-Louis -16.5 16.03|1375 Povos e che;1387 Povos e che;1399 Povos e che
Heraclião 25.13 35.33|1375 República de V;1387 República de V;1399 República de V
Dinant 4.92 50.255|1375 Principado-Bispado de L;1387 Principado-Bispado de L;1399 Principado-Bispado de L
Estrasburgo 7.75 48.58|1375 Cidade Livre;1387 Cidade Livre;1399 Cidade Livre
Zweibrücken 7.36 49.25|1375 Ducado do Pal;1387 Ducado do Pal;1399 Ducado do Pal
Halle 11.97 51.48|1375 Arcebispado;1387 Arcebispado;1399 Arcebispado
Brunsvique 10.52 52.27|1375 Cidade de B;1387 Cidade de B;1399 Cidade de B
Oldenburg 8.21 53.14|1375 Condado de Old;1387 Condado de Old;1399 Condado de Old
Khotyn 26.49 48.51|1375 Principado da Mol;1387 Principado da Mol;1399 Principado da Mol
Hualien 121.55 23.98|1375 Povos indígenas de T;1387 Povos indígenas de T;1399 Povos indígenas de T
Guam 144.79 13.45|1375 Guam (c;1387 Guam (c;1399 Guam (c
Filadélfia -75.17 39.98|1375 Lenapes;1387 Lenapes;1399 Lenapes
Cafayate -65.98 -26.07|1375 Vales;1387 Vales;1399 Vales
Ayawaso -0.28 5.68|1375 Reino de Acra;1387 Reino de Acra;1399 Reino de Acra
Bulawayo 28.58 -20.15|1375 Reino de Butua;1387 Reino de Butua;1399 Reino de Butua
Dubrovnik 18.1 42.65|1375 República de Rag;1387 República de Rag;1399 República de Rag
Iași 27.59 47.16|1375 Principado da Mol;1387 Principado da Mol;1399 Principado da Mol
Bucareste 26.1 44.43|1375 Principado da Val;1387 Principado da Val;1399 Principado da Val
Abakan 91.4 53.7|1375 Quirguizes;1387 Quirguizes;1399 Quirguizes
Saigon 106.7 10.78|1375 Reino do Camb;1387 Reino do Camb;1399 Reino do Camb
Havana -82.38 23.13|1375 Cuba/Capitania;1387 Cuba/Capitania;1399 Cuba/Capitania
Hotin 26.49 48.51|1375 Principado da Moldávia;1387 Principado da Moldávia;1399 Principado da Moldávia
Petropavlovsk-Kamchatski 158.65 53.02|1375 Itelmenes;1387 Itelmenes;1399 Itelmenes
Bencoolen 102.26 -3.8|1375 Sumatra;1387 Sumatra;1399 Sumatra
Lexington -84.5 38.04|1375 Vale do Ohio;1387 Vale do Ohio;1399 Vale do Ohio
Columbus -83.0 39.96|1375 Vale do Ohio;1387 Vale do Ohio;1399 Vale do Ohio
Barcelonnette 6.65 44.39|1375 Ducado de Sab;1387 Ducado de Sab;1399 Ducado de Sab
Liège 5.57 50.64|1375 Principado-Bispado de Liège;1387 Principado-Bispado de Liège;1399 Principado-Bispado de Liège
Celle 10.08 52.62|1375 Principado de Lun;1387 Principado de Lun;1399 Principado de Lun
Quedlinburg 11.15 51.79|1375 Estados men;1387 Estados men;1399 Estados men
Nordhausen 10.79 51.5|1375 Estados men;1387 Estados men;1399 Estados men
Luang_Prabang 102.14 19.89|1375 Reino de Lan;1387 Reino de Lan;1399 Reino de Lan
Paramushir 155.8 50.35|1375 Ainus;1387 Ainus;1399 Ainus
Simushir 152.0 47.0|1375 Ainus;1387 Ainus;1399 Ainus
Kunashir 145.9 44.15|1375 Ainus;1387 Ainus;1399 Ainus
Kythira 23.0 36.2|1375 República de Ven;1387 República de Ven;1399 República de Ven
Nassau -77.35 25.06|1375 Bahamas;1387 Bahamas;1399 Bahamas
Ha_Tien 104.49 10.38|1375 Reino do Cam;1387 Reino do Cam;1399 Reino do Cam
Champasak 105.87 14.89|1375 Reino de Lan;1387 Reino de Lan;1399 Reino de Lan
Anadyr 177.0 64.8|1375 Chukotka;1387 Chukotka;1399 Chukotka
Barnaul 83.77 53.35|1375 Altai;1387 Altai;1399 Altai
Iqaluit -68.52 63.75|1375 Inuítes;1387 Inuítes;1399 Inuítes
Kuujjuaq -68.4 58.1|1375 Innus;1387 Innus;1399 Innus
Hanau 8.92 50.13|1375 Condado de Han;1387 Condado de Han;1399 Condado de Han
Craiova 23.8 44.32|1375 Principado da Val;1387 Principado da Val;1399 Principado da Val
Trivandrum 76.94 8.52|1375 Reino de Ven;1387 Reino de Ven;1399 Reino de Ven
Bhawanipatna 83.16 19.91|1375 Reino de Kal;1387 Reino de Kal;1399 Reino de Kal
Vĩnh_Long 105.97 10.25|1375 Reino do Cam;1387 Reino do Cam;1399 Reino do Cam
Cần_Thơ 105.78 10.04|1375 Reino do Cam;1387 Reino do Cam;1399 Reino do Cam
Allada 2.15 6.66|1375 Reino de All;1387 Reino de All;1399 Reino de All
Labé -12.28 11.32|1375 Povos;1387 Povos;1399 Povos
Riad 46.72 24.63|1375 Tribos;1387 Tribos;1399 Tribos
Natchez -91.4 31.56|1375 Natchez;1387 Natchez;1399 Natchez
Vila_Boa_de_Goiás -50.14 -15.93|1375 Povos;1387 Povos;1399 Povos
Nuuk -51.74 64.18|1375 Groenlândia (in;1387 Groenlândia (in;1399 Groenlândia (in
Swellendam 20.44 -34.02|1375 Povos coi;1387 Povos coi;1399 Povos coi
Bakhchysarai 33.86 44.75|1375 Canato da Crim;1387 Canato da Crim;1399 Canato da Crim
Kottayam 76.52 9.59|1375 Principados do c;1387 Principados do c;1399 Principados do c
Ras_al-Khaimah 55.96 25.78|1375 Xeicados;1387 Xeicados;1399 Xeicados
Kyebi -0.55 6.17|1375 Estados ak;1387 Estados ak;1399 Estados ak
Rio_Grande -52.1 -32.03|1375 Povos/Charrua/Minuano;1387 Povos/Charrua/Minuano;1399 Povos/Charrua/Minuano
Nioro -9.59 15.23|1375 Povos/Tribos;1387 Povos/Tribos;1399 Povos/Tribos
Porto_Alegre -51.23 -30.03|1375 Povos;1387 Povos;1399 Povos
Syracuse -76.15 43.05|1375 Confederação Haud;1387 Confederação Haud;1399 Confederação Haud
Echota -84.2 35.5|1375 Nação Cher;1387 Nação Cher;1399 Nação Cher
Victoria_SC 55.45 -4.62|1375 */-;1387 */-;1399 */-
Port_Stanley -59.79 -51.52|1375 */-/Ilhas Mal;1387 */-/Ilhas Mal;1399 */-/Ilhas Mal
Veneza 12.33 45.44|1375 República de Ven;1387 República de Ven;1399 República de Ven
Lucca 10.5 43.84|1375 República de Luc;1387 República de Luc;1399 República de Luc
Roma 12.48 41.89|1375 Estados Papais;1387 Estados Papais;1399 Estados Papais
Berna 7.45 46.95|1375 Antiga Conf;1387 Antiga Conf;1399 Antiga Conf
Salzburgo 13.04 47.8|1375 Principado-Arce;1387 Principado-Arce;1399 Principado-Arce
Nuremberg 11.08 49.45|1375 Cidade Livre Imperial de Nur;1387 Cidade Livre Imperial de Nur;1399 Cidade Livre Imperial de Nur
Hamburgo 10.0 53.55|1375 Cidade Livre;1387 Cidade Livre;1399 Cidade Livre
Douglas -4.48 54.15|1375 Senhorio de Man;1387 Senhorio de Man;1399 Senhorio de Man
Melitopol 35.37 46.85|1375 Canato da Cri;1387 Canato da Cri;1399 Canato da Cri
Leh 77.58 34.16|1375 Reino de Lad;1387 Reino de Lad;1399 Reino de Lad
Bhuj 69.67 23.25|1375 Reino de Kut;1387 Reino de Kut;1399 Reino de Kut
Ranchi 85.33 23.36|1375 Chefias;1387 Chefias;1399 Chefias
Jabalpur 79.95 23.17|1375 Reino de Gar;1387 Reino de Gar;1399 Reino de Gar
Jagdalpur 82.02 19.08|1375 Reino de Bas;1387 Reino de Bas;1399 Reino de Bas
Jumla 82.18 29.27|1375 Reinos Bai;1387 Reinos Bai;1399 Reinos Bai
Almora 79.66 29.6|1375 Reino de Kum;1387 Reino de Kum;1399 Reino de Kum
Imphal 93.94 24.81|1375 Reino de Man;1387 Reino de Man;1399 Reino de Man
Bangcoc 100.5 13.75|1375 Reino de Ayu;1387 Reino de Ayu;1399 Reino de Ayu
Patani 101.27 6.87|1375 Reino de Ayu/Sultanato de Pat;1387 Reino de Ayu/Sultanato de Pat;1399 Reino de Ayu/Sultanato de Pat
Phnom_Penh 104.92 11.56|1375 Reino do Cam;1387 Reino do Cam;1399 Reino do Cam
Penang 100.33 5.41|1375 Kedah;1387 Kedah;1399 Kedah
Banyuwangi 114.37 -8.22|1375 Reino de Bla;1387 Reino de Bla;1399 Reino de Bla
Naha 127.68 26.21|1375 Reino de Ry/Reino das Ry/Ryukyu;1387 Reino de Ry/Reino das Ry/Ryukyu;1399 Reino de Ry/Reino das Ry/Ryukyu
Murzuq 13.92 25.92|1375 Fezzan;1387 Fezzan;1399 Fezzan
Kilwa 39.51 -8.96|1375 Sultanato de Kil;1387 Sultanato de Kil;1399 Sultanato de Kil
Oió 3.93 7.85|1375 Império de Oió;1387 Império de Oió;1399 Império de Oió
Kano 8.52 12.0|1375 Estados hau;1387 Estados hau;1399 Estados hau
Graaff-Reinet 24.53 -32.25|1375 Povos/Khoi/San;1387 Povos/Khoi/San;1399 Povos/Khoi/San
Chattanooga -85.31 35.05|1375 Reserva/Nação Che;1387 Reserva/Nação Che;1399 Reserva/Nação Che
San_Francisco -122.42 37.77|1375 */-;1387 */-;1399 */-
San_Diego -117.16 32.72|1375 */-;1387 */-;1399 */-
Kingston -76.79 17.97|1375 Jamaica/Índias Ocid;1387 Jamaica/Índias Ocid;1399 Jamaica/Índias Ocid
Sydney 151.21 -33.87|1375 Povos;1387 Povos;1399 Povos
Alice_Springs 133.88 -23.7|1375 Arrernte;1387 Arrernte;1399 Arrernte
Auckland 174.76 -36.85|1375 Nova Zel;1387 Nova Zel;1399 Nova Zel
Honolulu -157.86 21.31|1375 Reino/Reinos/Ilhas Hav;1387 Reino/Reinos/Ilhas Hav;1399 Reino/Reinos/Ilhas Hav
Papeete -149.57 -17.54|1375 Taiti/Reino/Povos;1387 Taiti/Reino/Povos;1399 Taiti/Reino/Povos'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in re.split(r';(?! )',r):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q in('-','*None') if x in('*','-') else q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
