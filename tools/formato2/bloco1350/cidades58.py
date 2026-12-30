"""Prova do bloco 1350-1374: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades58.py [b58-formas.json]"""
import json,re,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b58-formas.json')); S=[s for s in S if s['y0']<=1885]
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
T='''Paris 2.35 48.86|1350 Reino da Fra;1374 Reino da Fra
Bordeaux -.58 44.84|1350 Guiena;1361 Guiena;1362 Principado da Aqu;1371 Principado da Aqu;1372 Guiena
Limoges 1.26 45.83|1360 Reino da Fra;1362 Principado da Aqu;1370 Principado da Aqu;1371 Reino da Fra
Montauban 1.35 44.02|1360 Reino da Fra;1363 Principado da Aqu;1368 Principado da Aqu;1369 Reino da Fra
Poitiers .34 46.58|1360 Reino da Fra;1362 Principado da Aqu;1371 Principado da Aqu;1372 Reino da Fra
Calais 1.86 50.95|1350 Pale de Cal;1374 Pale de Cal
Évreux 1.15 49.02|1350 Normandia (Car;1374 Normandia (Car
Dijon 5.04 47.32|1350 Borgonha, Art;1360 Borgonha, Art;1361 Reino da Fra;1362 Reino da Fra;1363 Estado Borg
Arras 2.78 50.29|1350 Borgonha, Art;1360 Borgonha, Art;1361 Artois e;1374 Artois e
Dole 5.49 47.1|1350 Borgonha, Art;1361 Artois e
Gante 3.72 51.05|1350 Condado de Flandres;1374 Condado de Flandres
Rennes -1.68 48.11|1350 Bretanha (dis;1363 Bretanha (dis;1364 Ducado da Bre;1372 Ducado da Bre;1373 Bretanha (ocu
Grenoble 5.72 45.19|1350 Reino da Fra;1374 Reino da Fra
Lausana_Moudon 6.8 46.67|1350 Baronia de Vaud;1358 Baronia de Vaud;1359 Condado de Sab
Bruxelas 4.35 50.85|1350 Ducado de Brabante (Jo;1354 Ducado de Brabante (Jo;1355 Ducado de Brabante
Luxemburgo 6.13 49.61|1350 Condado de Luxemburgo (Car;1352 Condado de Luxemburgo (Car;1354 Ducado de Luxemburgo (Ven
Berlim 13.4 52.52|1350 Marca de Brandemburgo (Wit;1372 Marca de Brandemburgo (Wit
Świdnica 16.49 50.84|1350 Ducado de Świd;1367 Ducado de Świd;1368 Reino da Boêmia
Innsbruck 11.39 47.27|1350 Condado do Tirol (Mar;1362 Condado do Tirol (Mar;1363 Terras dos Habsburgo (Rod;1365 Terras dos Hab
Viena 16.37 48.21|1350 Terras dos Habsburgo (Alberto II);1357 Terras dos Habsburgo (Alberto II);1358 Terras dos Habsburgo (Rod;1364 Terras dos Habsburgo (Rod;1365 Terras dos Habsburgo (Alberto III
Freiburg 7.85 48.0|1350 Condado de Fre;1367 Condado de Fre;1368 Terras dos Hab
Zurique 8.65 47.4|1350 Cidade Livre;1351 Antiga Conf
Berna 7.44 46.95|1352 Cidade Livre;1353 Antiga Conf
Lüneburg 10.41 53.25|1350 Principado de Lün;1368 Principado de Lün;1369 Lüneburg (dis
Schwerin 11.41 53.63|1350 Condado de Schw;1357 Condado de Schw;1358 Ducado de Meck
Arnsberg 8.08 51.4|1350 Condado de Arn;1367 Condado de Arn;1368 Eleitorado
Estocolmo 17.9 59.4|1350 Reino da Suécia (Mag;1363 Reino da Suécia (Mag;1364 Reino da Suécia (Alb
Bergen 5.33 60.39|1350 Reino da Noruega (Mag;1354 Reino da Noruega (Mag;1355 Reino da Noruega (Haa
Lund 13.19 55.7|1350 Reino da Suécia;1359 Reino da Suécia;1360 Reino da Din
Visby 18.3 57.63|1350 Reino da Suécia;1360 Reino da Suécia;1361 Reino da Din
Bolonha 11.34 44.49|1350 Senhorio de Mil;1354 Senhorio de Mil;1355 Bolonha (Gio;1359 Bolonha (Gio;1360 Estados Pap
Gênova 8.93 44.41|1350 República de Gên;1353 Gênova (dom;1355 Gênova (dom;1356 República de Gên
Pavia 9.16 45.19|1350 Pavia;1358 Pavia;1359 Senhorio de Mil
Forlì 12.04 44.22|1350 Forlì;1358 Forlì;1359 Estados Pap
Viterbo 12.11 42.42|1350 Viterbo e;1353 Viterbo e;1354 Estados Pap
Volterra 10.86 43.4|1350 Comuna de Vol;1360 Comuna de Vol;1361 República de Flo
Lucca 10.5 43.84|1350 República de Pisa;1368 República de Pisa;1369 República de Luc
Trieste 13.77 45.65|1350 Comuna de Tri;1368 Comuna de Tri;1369 República de Ven
Nápoles 14.25 40.85|1350 Reino de Nápoles (dis;1351 Reino de Nápoles (dis;1352 Reino de Nápoles (Joa
Palermo 13.36 38.12|1350 Reino da Sicília (Lu;1354 Reino da Sicília (Lu;1355 Reino da Sicília (Fre
Barcelona 2.17 41.39|1350 Coroa de Ara;1374 Coroa de Ara
Sevilha -5.98 37.39|1350 Coroa de Cas;1365 Coroa de Cas;1366 Coroa de Castela (dis;1368 Coroa de Castela (dis;1369 Coroa de Cas
Algeciras -5.46 36.13|1350 Coroa de Cas;1368 Coroa de Cas;1369 Emirado de Gra
Ronda -5.17 36.74|1350 Sultanato Mer;1360 Sultanato Mer;1361 Emirado de Gra
Calatayud -1.64 41.35|1361 Coroa de Ara;1362 Aragão (ocu;1365 Aragão (ocu;1366 Coroa de Ara
Zadar 15.23 44.12|1350 República de Ven;1356 República de Ven;1357 Reino da Hun
Tarnovo 25.63 43.08|1350 Império Búl;1370 Império Búl;1371 Czarado da Bul
Vidin 22.87 43.99|1350 Império Búl;1355 Império Búl;1356 Czarado de Vid;1364 Czarado de Vid;1365 Banato de Vid;1368 Banato de Vid;1369 Czarado de Vid
Plovdiv 24.75 42.15|1350 Império Búl;1363 Império Búl;1364 Império Oto
Skopje 21.43 42.0|1350 Império Sér;1364 Império Sér;1365 Reino de Pri;1374 Reino de Pri
Belgrado_Kragujevac 20.92 44.01|1350 Império Sér;1370 Império Sér;1371 Principado da Sér
Užice 19.85 43.86|1366 Império Sér;1367 Terras de Nik;1372 Terras de Nik;1373 Principado da Sér
Serres 23.55 41.09|1350 Império Sér;1355 Império Sér;1356 Serres;1370 Serres;1371 Império Biz
Lárissa 22.42 39.64|1350 Império Sér;1356 Épiro e;1358 Épiro e;1359 Épiro e;1366 Tessália;1374 Tessália
Ioannina 20.85 39.66|1350 Império Sér;1356 Épiro e;1365 Épiro e;1366 Despotado do Épiro (Tom
Durrës 19.45 41.32|1350 Durazzo;1367 Durazzo;1368 Principado da Alb
Vlorë 19.49 40.47|1350 Império Sér;1356 Principado de Val;1371 Principado de Val
Gallipoli 26.67 40.41|1353 Império Biz;1354 Império Oto;1365 Império Oto;1366 Império Biz
Edirne 26.55 41.68|1350 Império Biz;1368 Império Biz;1369 Império Oto
Sarajevo 18.41 43.86|1350 Banato da Bós;1374 Banato da Bós
Bucareste 26.1 44.43|1350 Principado da Val;1374 Principado da Val
Suceava 26.25 47.65|1350 Moldávia (mar;1362 Moldávia (mar;1363 Principado da Mol
Lviv 24.03 49.84|1350 Reino da Pol;1371 Reino da Pol;1372 Rutênia (sob
Volodymyr 24.32 50.85|1350 Grão-Ducado da Lit;1365 Grão-Ducado da Lit;1366 Reino da Pol;1370 Grão-Ducado da Lit
Kiev 30.52 50.45|1350 Principado de Kie;1361 Principado de Kie;1362 Grão-Ducado da Lit
Chernihiv 31.29 51.5|1350 Chernigov;1361 Chernigov;1362 Grão-Ducado da Lit
Briansk 34.36 53.24|1350 Principado de Bri;1356 Principado de Bri;1357 Grão-Ducado da Lit
Moscou 37.62 55.75|1350 Grão-Principado de Mos;1374 Grão-Principado de Mos
Sarai 47.0 47.2|1350 Horda de Ouro;1360 Horda de Ouro;1361 Horda de Ouro (cãs
Azov 39.42 47.11|1350 Horda de Ouro;1360 Horda de Ouro;1361 Horda de Mam
Urgench 59.14 42.33|1350 Horda de Ouro;1360 Horda de Ouro;1361 Corásmia
Constantinopla 28.95 41.02|1350 Império Biz;1374 Império Biz
Ancara 32.86 39.93|1350 Sultanato de Ere;1355 Sultanato de Ere;1356 Império Oto
Antália 30.7 36.9|1360 Beilhique de Tek;1361 Antália (Chi;1372 Antália (Chi;1373 Beilhique de Tek
Sis_Kozan 35.81 37.45|1350 Reino Armênio;1374 Reino Armênio
Tabriz 46.29 38.08|1350 Emirado dos Cho;1356 Emirado dos Cho;1357 Horda de Ouro;1358 Sultanato Jal
Bagdá 44.39 33.34|1350 Sultanato Jal;1374 Sultanato Jal
Shiraz 52.53 29.61|1350 Fars e Isf;1352 Fars e Isf;1353 Fars e Ker;1357 Fars, Is
Isfahan 51.67 32.65|1356 Fars e Isf;1357 Fars, Is
Kerman 57.08 30.28|1350 Yazd e;1353 Fars e Ker;1357 Fars, Is
Gorgan 54.43 36.84|1350 Khorasan;1352 Khorasan;1353 Sarbad;1356 Astarabad
Samarcanda 66.97 39.65|1350 Ulus Cha;1360 Ulus Cha;1361 Transox;1363 Transox;1364 Ulus Cha;1369 Ulus Cha;1370 Império Tim
Délhi 77.2 28.6|1350 Sultanato de Dél;1374 Sultanato de Dél
Sonargaon_Daca 90.4 23.75|1350 Bengala ori;1351 Bengala ori;1352 Sultanato de Ben
Pandua_Gaur 88.13 24.95|1350 Bengala oci;1352 Sultanato de Ben
Warangal 79.6 17.97|1350 Naiaques;1367 Naiaques
Kanchipuram 79.7 12.83|1350 Tondaim;1362 Tondaim;1363 Império de Vij
Madurai 78.12 9.92|1350 Sultanato de Mad;1374 Sultanato de Mad
Thatta 67.92 24.75|1350 Sind (din;1351 Sind (dinastia Samm
Ayutthaya_Suphan 100.12 14.47|1350 Reino de Sup;1351 Reino de Ayu
Lopburi 100.65 14.8|1350 Reino de Lav;1351 Reino de Ayu
Luang_Prabang 102.14 19.89|1352 Principados lao;1353 Reino de Lan X
Angkor 103.87 13.41|1352 Reino do Cam;1353 Angkor;1356 Angkor;1357 Reino do Cam
Pinya_Ava 96.0 21.75|1350 Reino de Pin;1363 Reino de Pin;1365 Reino de Ava
Monywa 95.14 22.11|1350 Reino de Sag;1363 Reino de Sag
Pequim 116.4 39.9|1350 Império Yuan;1367 Império Yuan;1368 *
Nanquim 118.8 32.06|1355 Império Yuan;1356 Domínio de Zhu;1363 Domínio de Zhu;1364 Reino de Wu (Zhu;1367 Reino de Wu (Zhu;1368 *
Suzhou 120.6 31.3|1355 Império Yuan;1356 Grande Zhou;1357 Domínio de Zhang;1363 Reino de Wu (Zhang;1366 Reino de Wu (Zhang;1367 Reino de Wu (Zhu
Ningbo 121.55 29.87|1355 Império Yuan;1356 Domínio de Fang;1366 Domínio de Fang
Wuhan 114.3 30.6|1354 Império Yuan;1355 Tianwan;1359 Tianwan;1360 Chen Han;1363 Chen Han;1364 Reino de Wu (Zhu
Chengdu 104.07 30.67|1359 Império Yuan;1360 Ming Xia;1370 Ming Xia;1371 *
Xian 108.94 34.27|1350 Império Yuan;1367 Império Yuan
Lhasa 91.1 29.65|1350 Tibete (Sak;1353 Tibete (Sak;1354 Tibete
Kaesong 126.55 37.97|1350 Reino de Goryeo;1374 Reino de Goryeo
Hamhung 127.54 39.92|1350 Império Yuan;1355 Império Yuan;1356 Reino de Goryeo
Fukuoka 130.4 33.55|1361 Corte do Sul (Kyu;1371 Corte do Sul (Kyu
Tlemcen -1.32 34.88|1351 Reino Zian;1352 Sultanato Mer;1358 Sultanato Mer;1359 Reino Zian;1370 Sultanato Mer;1371 Sultanato Mer;1372 Reino Zian
Túnis 10.05 36.75|1356 Reino Haf;1357 Sultanato Mer;1358 Reino Haf
Fez -5.0 34.03|1350 Sultanato Mer;1374 Sultanato Mer
Trípoli 13.18 32.85|1350 Trípoli (Banu Th;1354 Trípoli (Banu Th;1355 Trípoli (Banu Mak;1368 Trípoli (Banu Mak;1369 Trípoli (Banu Th
Dongola 30.48 19.17|1350 Makúria;1364 Makúria
Timbuctu -3.0 16.77|1350 Império do Mali;1374 Império do Mali
Cairo 31.24 30.04|1350 Sultanato Mam;1374 Sultanato Mam
Tenochtitlan -99.13 19.43|1350 *;1374 *
Kunming 102.71 25.04|1350 Império Yuan;1367 Império Yuan;1368 Yuan do Norte (p
Brest -4.49 48.39|1350 Brest (Ing;1362 Brest (Ing;1374 Brest (Ing
Montpellier 3.88 43.61|1350 Montpellier (Nav;1362 Montpellier (Nav;1374 Montpellier (Nav
Besançon_Dole 5.49 47.1|1350 Artois e;1362 Artois e;1374 Artois e
Arnhem 5.91 51.98|1350 Ducado de Gueldres;1362 Ducado de Gueldres;1374 Ducado de Gueldres
Jülich 6.36 50.92|1350 Ducado de Jül;1362 Ducado de Jül;1374 Ducado de Jül
Praga 14.42 50.09|1350 Reino da Boêmia;1362 Reino da Boêmia;1374 Reino da Boêmia
Brno 16.61 49.2|1350 Margraviato da Mor;1362 Margraviato da Mor;1374 Margraviato da Mor
Graz 15.44 47.07|1350 Terras dos Hab;1362 Terras dos Hab;1374 Terras dos Hab
Erfurt_Gota 10.71 50.95|1350 Turíngia e;1362 Turíngia e;1374 Turíngia e
Meissen 13.47 51.16|1350 Turíngia e;1362 Turíngia e;1374 Turíngia e
Munique 11.58 48.14|1350 Ducado da Baviera (Est;1362 Ducado da Baviera (Est;1374 Ducado da Baviera (Est
Malmö 13.0 55.6|1350 Castelos;1362 Castelos;1374 Castelos
Lochmaben -3.44 55.13|1350 Reino da Ing;1362 Reino da Ing;1374 Reino da Ing
Milão 9.19 45.46|1350 Senhorio de Mil;1362 Senhorio de Mil;1374 Senhorio de Mil
Verona 11.0 45.44|1350 Senhorio de Ver;1362 Senhorio de Ver;1374 Senhorio de Ver
Belluno 12.21 46.14|1350 Terras dos Hab;1362 Terras dos Hab;1374 Terras dos Hab
Pisa 10.4 43.72|1350 República de Pisa;1362 República de Pisa;1374 República de Pisa
Siena 11.33 43.32|1350 República de Siena;1362 República de Siena;1374 República de Siena
Arezzo 11.88 43.46|1350 Comuna de Are;1362 Comuna de Are;1374 Comuna de Are
Perugia 12.39 43.11|1350 Comuna de Per;1362 Comuna de Per;1374 Comuna de Per
Corte 9.15 42.31|1350 Córsega;1362 Córsega;1374 Córsega
Nice 7.27 43.7|1350 Condado da Prov;1362 Condado da Prov;1374 Condado da Prov
Varna 27.91 43.21|1350 Despotado da Dob;1362 Despotado da Dob;1374 Despotado da Dob
Sófia 23.32 42.7|1350 Czarado da Bul;1362 Czarado da Bul;1374 Czarado da Bul
Prilep 21.55 41.35|1350 Reino de Pri;1362 Reino de Pri;1374 Reino de Pri
Pristina 21.17 42.67|1350 Terras dos Bra;1362 Terras dos Bra;1374 Terras dos Bra
Kruševac 21.33 43.58|1350 Principado da Sérvia (Laz;1362 Principado da Sérvia (Laz;1374 Principado da Sérvia (Laz
Tessalônica 22.95 40.64|1350 Império Biz;1362 Império Biz;1374 Império Biz
Atenas 23.73 37.98|1350 Ducado de Atenas (Com;1362 Ducado de Atenas (Com;1374 Ducado de Atenas (Com
Corfu 19.88 39.6|1350 Reino de Nápoles;1362 Reino de Nápoles;1374 Reino de Nápoles
Kütahya 29.98 39.42|1350 Beilhique de Ger;1362 Beilhique de Ger;1374 Beilhique de Ger
Konya 32.49 37.87|1350 Beilhique de Car;1362 Beilhique de Car;1374 Beilhique de Car
Kayseri 35.48 38.72|1350 Sultanato de Ere;1362 Sultanato de Ere;1374 Sultanato de Ere
Kastamonu 33.78 41.38|1350 Beilhique de Can;1362 Beilhique de Can;1374 Beilhique de Can
Smolensk 32.05 54.78|1350 Principado de Smo;1362 Principado de Smo;1374 Principado de Smo
Nizhny_Novgorod 44.0 56.32|1350 Principado de Niz;1362 Principado de Niz;1374 Principado de Niz
Astracã_Sarai 47.0 47.2|1350 Horda;1362 Horda;1374 Horda
Herat 62.2 34.35|1350 Herat (din;1362 Herat (din;1374 Herat (din
Sabzevar 57.68 36.21|1350 Sarbad;1362 Sarbad;1374 Sarbad
Goa 73.9 15.4|1350 Sultanato Bah;1362 Sultanato Bah;1374 Sultanato Bah
Yoshino 135.86 34.36|1350 Corte do Sul;1362 Corte do Sul;1374 Corte do Sul
Hanói 105.85 21.03|1350 Đại Việt (dinastia Tr;1362 Đại Việt (dinastia Tr;1374 Đại Việt (dinastia Tr
Singapura 103.85 1.29|1350 Reino de Sin;1362 Reino de Sin;1374 Reino de Sin
Marraquexe -8.0 31.63|1350 Marraquexe (Abd;1362 Marraquexe (Abd;1374 Marraquexe (Abd
Rouen 1.1 49.44|1350 Reino da Fra;1362 Reino da Fra;1374 Reino da Fra
Orléans 1.9 47.9|1350 Reino da Fra;1362 Reino da Fra;1374 Reino da Fra
Haia 4.31 52.08|1350 Holanda, Zelândia e Hainaut (W;1362 Holanda, Zelândia e Hainaut (W;1374 Holanda, Zelândia e Hainaut (W
Harlech -4.11 52.86|1350 Reino da Ing;1362 Reino da Ing;1374 Reino da Ing
Caernarfon -4.27 53.14|1350 Reino da Ing;1362 Reino da Ing;1374 Reino da Ing
Wittenberg 12.65 51.87|1350 Eleitorado da Sax;1362 Eleitorado da Sax;1374 Eleitorado da Sax
Dresden 13.74 51.05|1350 Margraviato de Mei;1362 Margraviato de Mei;1374 Margraviato de Mei
Kaunas 23.9 54.9|1350 Grão-Ducado da Lit;1362 Grão-Ducado da Lit;1374 Grão-Ducado da Lit
Udine 13.24 46.06|1350 Patriarcado de Aqu;1362 Patriarcado de Aqu;1374 Patriarcado de Aqu
Ceuta -5.31 35.89|1350 Sultanato Mer;1362 Sultanato Mer;1374 Sultanato Mer
Salônica 22.95 40.63|1350 Império Oto;1362 Império Oto;1374 Império Oto
Alepo 37.16 36.2|1350 Síria (camp;1362 Síria (camp;1374 Síria (camp
Malaca 102.25 2.2|1350 Chefias mal;1362 Chefias mal;1374 Chefias mal
Sukhothai 99.8 17.0|1350 Reino de Suk;1362 Reino de Suk;1374 Reino de Suk
Texcoco -98.88 19.51|1350 Acolhuacan;1362 Acolhuacan;1374 Acolhuacan
Oristano 8.59 39.9|1350 Julgado;1362 Julgado;1374 Julgado
Sassari 8.56 40.73|1350 Julgado;1362 Julgado;1374 Julgado
Cagliari 9.12 39.22|1350 Coroa de Ara;1362 Coroa de Ara;1374 Coroa de Ara
Alghero 8.32 40.56|1350 Coroa de Ara;1362 Coroa de Ara;1374 Coroa de Ara
Reims 4.03 49.25|1350 França (Hen;1362 França (Hen;1374 França (Hen
Le_Mans .2 48.0|1350 França (Hen;1362 França (Hen;1374 França (Hen
Amiens 2.3 49.89|1350 França (Hen;1362 França (Hen;1374 França (Hen
Ingolstadt 11.42 48.76|1350 Ducado da Baviera-Ing;1362 Ducado da Baviera-Ing;1374 Ducado da Baviera-Ing
Bréscia 10.22 45.54|1350 Ducado de Milão;1362 Ducado de Milão;1374 Ducado de Milão
Ravena 12.2 44.42|1350 Senhorio de Rav;1362 Senhorio de Rav;1374 Senhorio de Rav
Mistra 22.37 37.07|1350 Despotado da Mor;1362 Despotado da Mor;1374 Despotado da Mor
Belgrado 20.46 44.82|1350 Despotado da Sér;1362 Despotado da Sér;1374 Despotado da Sér
Krujë 19.79 41.51|1350 Império Oto;1362 Império Oto;1374 Império Oto
İzmir 27.14 38.42|1350 Beilhique de Ayd;1362 Beilhique de Ayd;1374 Beilhique de Ayd
Cazã 49.1 55.79|1350 Horda de;1362 Horda de;1374 Horda de
Gdańsk 18.65 54.35|1350 Estado da Ord;1362 Estado da Ord;1374 Estado da Ord
Baçorá 47.8 30.48|1350 Jalaíridas;1362 Jalaíridas;1374 Jalaíridas
Multan 71.45 30.2|1350 Sultanato de Délhi (din;1362 Sultanato de Délhi (din;1374 Sultanato de Délhi (din
Cuttack 85.88 20.46|1350 Reino dos Gan;1362 Reino dos Gan;1374 Reino dos Gan
Jaffna 80.02 9.67|1350 Reino de Jaf;1362 Reino de Jaf;1374 Reino de Jaf
Mayapan -89.46 20.63|1350 Liga de May;1362 Liga de May;1374 Liga de May
Cusco -71.97 -13.52|1350 Reino de Cus;1362 Reino de Cus;1374 Reino de Cus
Calcídia 23.6 38.46|1350 República de Ven;1362 República de Ven;1374 República de Ven
Mitilene 26.55 39.1|1350 Senhorio de Les;1362 Senhorio de Les;1374 Senhorio de Les
Trebizonda 39.72 41.0|1350 Império de Tre;1362 Império de Tre;1374 Império de Tre
Sinope 35.08 41.97|1350 Beilhique de Can;1362 Beilhique de Can;1374 Beilhique de Can
Alanya 32.0 36.55|1350 Beilhique de Ala;1362 Beilhique de Ala;1374 Beilhique de Ala
Jajce 17.27 44.34|1350 Reino da Bós;1362 Reino da Bós;1374 Reino da Bós
Mostar 17.81 43.34|1350 Ducado de San;1362 Ducado de San;1374 Ducado de San
Caffa 35.38 45.03|1350 Gazária;1362 Gazária;1374 Gazária
Mangup 33.81 44.6|1350 Principado de The;1362 Principado de The;1374 Principado de The
Kilia 29.26 45.45|1350 Principado da Val;1362 Principado da Val;1374 Principado da Val
Yaroslavl 39.89 57.63|1350 Principado de Yar;1362 Principado de Yar;1374 Principado de Yar
Rostov 39.41 57.19|1350 Principado de Ros;1362 Principado de Ros;1374 Principado de Ros
Novgorod 31.27 58.52|1350 República de Nov;1362 República de Nov;1374 República de Nov
Chojnice 17.56 53.7|1350 Estado da Ord;1362 Estado da Ord;1374 Estado da Ord
Malbork 19.03 54.04|1350 Estado da Ord;1362 Estado da Ord;1374 Estado da Ord
Königsberg 20.51 54.71|1350 Estado da Ord;1362 Estado da Ord;1374 Estado da Ord
Celje 15.27 46.23|1350 Condado de Cil;1362 Condado de Cil;1374 Condado de Cil
Kiel 10.13 54.32|1350 Schleswig;1362 Schleswig;1374 Schleswig
Kirkwall -2.96 58.98|1350 Dinamarca;1362 Dinamarca;1374 Dinamarca
Berwick -2.01 55.77|1350 Reino da Ing;1362 Reino da Ing;1374 Reino da Ing
Bayonne -1.47 43.49|1350 Guiena;1362 Guiena;1374 Guiena
Auch .58 43.65|1350 Condado de Arm;1362 Condado de Arm;1374 Condado de Arm
Perpinhã 2.9 42.7|1350 Coroa de Ara;1362 Coroa de Ara;1374 Coroa de Ara
Gibraltar -5.35 36.14|1350 Emirado de Gra;1362 Emirado de Gra;1374 Emirado de Gra
Tânger -5.81 35.77|1350 Sultanato Mer;1362 Sultanato Mer;1374 Sultanato Mer
Cesena 12.24 44.14|1350 Senhorio de Ces;1362 Senhorio de Ces;1374 Senhorio de Ces
Famagusta 33.94 35.12|1350 Famagusta;1362 Famagusta;1374 Famagusta
Tbilisi 44.8 41.72|1350 Reino da Geó;1362 Reino da Geó;1374 Reino da Geó
Junagadh 70.46 21.52|1350 Junagadh;1362 Junagadh;1374 Junagadh
Kandy 80.64 7.29|1350 Reino de Kot;1362 Reino de Kot;1374 Reino de Kot
Quy Nhơn 109.0 13.85|1350 Champa;1362 Champa;1374 Champa
Taizz 44.02 13.58|1350 Sultanato Ras;1362 Sultanato Ras;1374 Sultanato Ras
Tombuctu -3.0 16.77|1350 Tuaregues;1362 Tuaregues;1374 Tuaregues
Djenné -4.55 13.9|1350 Reino de Dje;1362 Reino de Dje;1374 Reino de Dje
Tlaxcala -98.24 19.32|1350 Tlax;1362 Tlax;1374 Tlax
Breslávia 17.03 51.11|1350 Reino da Boêmia;1362 Reino da Boêmia;1374 Reino da Boêmia
Nancy 6.18 48.69|1350 Ducado da Lorena;1362 Ducado da Lorena;1374 Ducado da Lorena
Toro -5.39 41.52|1350 Coroa de Castela;1362 Coroa de Castela;1374 Coroa de Castela
Nicósia 33.36 35.17|1350 *Reino de Chipre (Lusignan);1362 *Reino de Chipre (Lusignan);1374 *Reino de Chipre (Lusignan)
Vijaya 109.05 13.9|1350 Champa;1362 Champa;1374 Champa
Taraz 71.4 42.9|1350 Mogulistão;1362 Mogulistão;1374 Mogulistão
Oujda -1.9 34.68|1350 Sultanato Merínida;1362 Sultanato Merínida;1374 Sultanato Merínida
Zaqatala 46.65 41.62|1350 Reino da Geórgia;1362 Reino da Geórgia;1374 Reino da Geórgia
Cherdyn 56.48 60.4|1350 Grande Perm;1362 Grande Perm;1374 Grande Perm
Sudak 34.97 44.85|1350 Gazária (colônias genovesas);1362 Gazária (colônias genovesas);1374 Gazária (colônias genovesas)
Balaklava 33.6 44.52|1350 Gazária (colônias genovesas);1362 Gazária (colônias genovesas);1374 Gazária (colônias genovesas)
Kerch 36.47 45.35|1350 Gazária (colônias genovesas);1362 Gazária (colônias genovesas);1374 Gazária (colônias genovesas)
Merv 62.0 37.66|1350 Sultanato Tim;1362 Sultanato Tim;1374 Sultanato Tim
Veliky_Ustyug 46.3 60.76|1350 Ustyug (Dmitri Shemyaka);1362 Ustyug (Dmitri Shemyaka);1374 Ustyug (Dmitri Shemyaka)
Kandahar 65.71 31.61|1350 Sultanato Timúrida de Herat;1362 Sultanato Timúrida de Herat;1374 Sultanato Timúrida de Herat
Bukhara 64.42 39.77|1350 Samarcanda (timúrida Abdullah);1362 Samarcanda (timúrida Abdullah);1374 Samarcanda (timúrida Abdullah)
Tasquente 69.28 41.31|1350 Samarcanda (timúrida Abdullah);1362 Samarcanda (timúrida Abdullah);1374 Samarcanda (timúrida Abdullah)
Hami 93.51 42.83|1350 Mogulistão;1362 Mogulistão;1374 Mogulistão
Tashkent 69.25 41.3|1350 Samarcanda (timúrida Abdullah);1362 Samarcanda (timúrida Abdullah);1374 Samarcanda (timúrida Abdullah)
Bucara 64.42 39.77|1350 Samarcanda (timúrida Abdullah);1362 Samarcanda (timúrida Abdullah);1374 Samarcanda (timúrida Abdullah)
Yverdon 6.64 46.78|1350 Ducado de Saboia;1362 Ducado de Saboia;1374 Ducado de Saboia
Venlo 6.17 51.37|1350 Estado Borgonhês (Filipe, o Bom);1362 Estado Borgonhês (Filipe, o Bom);1374 Estado Borgonhês (Filipe, o Bom)
Bautzen 14.42 51.18|1350 Reino da Boêmia;1362 Reino da Boêmia;1374 Reino da Boêmia
Demak 110.64 -6.89|1350 Império Majapahit;1362 Império Majapahit;1374 Império Majapahit
Antuérpia 4.4 51.22|1350 Estado Borgonhês (Filipe, o Bom);1362 Estado Borgonhês (Filipe, o Bom);1374 Estado Borgonhês (Filipe, o Bom)
Cambrai 3.24 50.18|1350 Estado Borgonhês (Filipe, o Bom);1362 Estado Borgonhês (Filipe, o Bom);1374 Estado Borgonhês (Filipe, o Bom)
Lille 3.06 50.63|1350 Estado Borgonhês (Filipe, o Bom);1362 Estado Borgonhês (Filipe, o Bom);1374 Estado Borgonhês (Filipe, o Bom)
Breda_NL 4.78 51.59|1350 Estado Borgonhês (Filipe, o Bom);1362 Estado Borgonhês (Filipe, o Bom);1374 Estado Borgonhês (Filipe, o Bom)
Amsterdã 4.9 52.37|1350 Estado Borgonhês (Filipe, o Bom);1362 Estado Borgonhês (Filipe, o Bom);1374 Estado Borgonhês (Filipe, o Bom)
Semarang 110.42 -7.1|1350 Império Majapahit;1362 Império Majapahit;1374 Império Majapahit
Bergen_op_Zoom 4.29 51.49|1350 Estado Borgonhês (Filipe, o Bom);1362 Estado Borgonhês (Filipe, o Bom);1374 Estado Borgonhês (Filipe, o Bom)
Yogyakarta 110.36 -7.8|1350 Império Majapahit;1362 Império Majapahit;1374 Império Majapahit
Bois-le-Duc 5.3 51.69|1350 Estado Borgonhês (Filipe, o Bom);1362 Estado Borgonhês (Filipe, o Bom);1374 Estado Borgonhês (Filipe, o Bom)
Montmédy 5.37 49.52|1350 Estado Borgonhês (Filipe, o Bom);1362 Estado Borgonhês (Filipe, o Bom);1374 Estado Borgonhês (Filipe, o Bom)
Ypres 2.88 50.85|1350 Estado Borgonhês (Filipe, o Bom);1362 Estado Borgonhês (Filipe, o Bom);1374 Estado Borgonhês (Filipe, o Bom)
Odawara 139.15 35.26|1350 *Japão (xogunato Ashikaga);1362 *Japão (xogunato Ashikaga);1374 *Japão (xogunato Ashikaga)
Van 43.38 38.5|1350 Qara Qoyunlu (Ovelha Negra);1362 Qara Qoyunlu (Ovelha Negra);1374 Qara Qoyunlu (Ovelha Negra)
Mashhad 59.6 36.3|1350 Sultanato Tim;1362 Sultanato Tim;1374 Sultanato Tim
Erevan 44.51 40.18|1350 Qara Qoyunlu (Ovelha Negra);1362 Qara Qoyunlu (Ovelha Negra);1374 Qara Qoyunlu (Ovelha Negra)
Cabul 69.17 34.53|1350 Sultanato Timúrida de Herat;1362 Sultanato Timúrida de Herat;1374 Sultanato Timúrida de Herat
Balkh 66.9 36.76|1350 Sultanato Tim;1362 Sultanato Tim;1374 Sultanato Tim
Samarkand 66.96 39.65|1350 Samarcanda;1362 Samarcanda;1374 Samarcanda
Andijan 72.34 40.78|1350 Samarcanda (timúrida Abdullah);1362 Samarcanda (timúrida Abdullah);1374 Samarcanda (timúrida Abdullah)
Áden 45.03 12.79|1350 Sultanato Rassúlida do Iêmen;1362 Sultanato Rassúlida do Iêmen;1374 Sultanato Rassúlida do Iêmen
Zabid 43.32 14.2|1350 Sultanato Rassúlida do Iêmen;1362 Sultanato Rassúlida do Iêmen;1374 Sultanato Rassúlida do Iêmen
Aden 45.03 12.79|1350 Sultanato Rassúlida do Iêmen;1362 Sultanato Rassúlida do Iêmen;1374 Sultanato Rassúlida do Iêmen
Moca 43.25 13.32|1350 Sultanato Rassúlida do Iêmen;1362 Sultanato Rassúlida do Iêmen;1374 Sultanato Rassúlida do Iêmen
Kirkuk 44.39 35.47|1350 Qara Qoyunlu (Ovelha Negra);1362 Qara Qoyunlu (Ovelha Negra);1374 Qara Qoyunlu (Ovelha Negra)
Erivã 44.51 40.18|1350 Qara Qoyunlu (Ovelha Negra);1362 Qara Qoyunlu (Ovelha Negra);1374 Qara Qoyunlu (Ovelha Negra)
Kapan 46.41 39.2|1350 Qara Qoyunlu (Ovelha Negra);1362 Qara Qoyunlu (Ovelha Negra);1374 Qara Qoyunlu (Ovelha Negra)
Tóquio 139.69 35.69|1350 *Japão (xogunato Ashikaga);1362 *Japão (xogunato Ashikaga);1374 *Japão (xogunato Ashikaga)
Ardabil 48.29 38.25|1350 Qara Qoyunlu (Ovelha Negra);1362 Qara Qoyunlu (Ovelha Negra);1374 Qara Qoyunlu (Ovelha Negra)
Klaipėda 21.13 55.71|1350 Estado da Ordem Teutônica;1362 Estado da Ordem Teutônica;1374 Estado da Ordem Teutônica
Teerã 51.40 35.69|1350 Pérsia central (timúrida Muhammad);1362 Pérsia central (timúrida Muhammad);1374 Pérsia central (timúrida Muhammad)
Hetauda 85.03 27.43|1350 Chefias do Terai central (Nepal);1362 Chefias do Terai central (Nepal);1374 Chefias do Terai central (Nepal)
Saluzzo 7.49 44.65|1350 Marquesado de Sal;1362 Marquesado de Sal;1374 Marquesado de Sal
Shaki 47.17 41.2|1350 Shaki (senhores locais);1362 Shaki (senhores locais);1374 Shaki (senhores locais)
Kediri 112.01 -7.82|1350 Império Majapahit;1362 Império Majapahit;1374 Império Majapahit
Arzila -6.03 35.46|1350 Sultanato Merínida;1362 Sultanato Merínida;1374 Sultanato Merínida
Gifu 136.76 35.42|1350 *Japão (xogunato Ashikaga);1362 *Japão (xogunato Ashikaga);1374 *Japão (xogunato Ashikaga)
Bharatpur 77.49 27.22|1350 Sultanato de Délhi (dinastia Sayyid);1362 Sultanato de Délhi (dinastia Sayyid);1374 Sultanato de Délhi (dinastia Sayyid)
Delhi 77.21 28.65|1350 Sultanato de Délhi (dinastia Sayyid);1362 Sultanato de Délhi (dinastia Sayyid);1374 Sultanato de Délhi (dinastia Sayyid)
Agra 78.02 27.18|1350 Sultanato de Délhi (dinastia Sayyid);1362 Sultanato de Délhi (dinastia Sayyid);1374 Sultanato de Délhi (dinastia Sayyid)
Bareilly 79.42 28.36|1350 Sultanato de Délhi (dinastia Sayyid);1362 Sultanato de Délhi (dinastia Sayyid);1374 Sultanato de Délhi (dinastia Sayyid)
Rampur 79.03 28.81|1350 Sultanato de Délhi (dinastia Sayyid);1362 Sultanato de Délhi (dinastia Sayyid);1374 Sultanato de Délhi (dinastia Sayyid)
Patiala 76.39 30.34|1350 Punjab (Bahlul Lodi);1362 Punjab (Bahlul Lodi);1374 Punjab (Bahlul Lodi)
Surabaya 112.74 -7.26|1350 Império Majapahit;1362 Império Majapahit;1374 Império Majapahit
Pilsen 13.38 49.75|1350 Reino da Boêmia;1362 Reino da Boêmia;1374 Reino da Boêmia
Salé -6.8 34.04|1350 Sultanato Merínida;1362 Sultanato Merínida;1374 Sultanato Merínida
Tétouan -5.4 35.55|1350 Sultanato Merínida;1362 Sultanato Merínida;1374 Sultanato Merínida
Rabat -6.83 34.0|1350 Sultanato Merínida;1362 Sultanato Merínida;1374 Sultanato Merínida
Mehdia -6.65 34.26|1350 Sultanato Merínida;1362 Sultanato Merínida;1374 Sultanato Merínida
Malang 112.63 -7.98|1350 Império Majapahit;1362 Império Majapahit;1374 Império Majapahit
Surabaia 112.7 -7.3|1350 Império Majapahit;1362 Império Majapahit;1374 Império Majapahit
Kulmbach 11.45 50.11|1350 Margraviato de Brandemburgo-Kulm;1362 Margraviato de Brandemburgo-Kulm;1374 Margraviato de Brandemburgo-Kulm
Kyoto 135.77 35.01|1350 *Japão (xogunato Ashikaga);1362 *Japão (xogunato Ashikaga);1374 *Japão (xogunato Ashikaga)
Yamaguchi 131.47 34.18|1350 *Japão (xogunato Ashikaga);1362 *Japão (xogunato Ashikaga);1374 *Japão (xogunato Ashikaga)
Nagoya 136.9 35.18|1350 *Japão (xogunato Ashikaga);1362 *Japão (xogunato Ashikaga);1374 *Japão (xogunato Ashikaga)
Fukui 136.22 36.06|1350 *Japão (xogunato Ashikaga);1362 *Japão (xogunato Ashikaga);1374 *Japão (xogunato Ashikaga)
Shizuoka 138.38 34.98|1350 *Japão (xogunato Ashikaga);1362 *Japão (xogunato Ashikaga);1374 *Japão (xogunato Ashikaga)
Matsue 133.05 35.47|1350 *Japão (xogunato Ashikaga);1362 *Japão (xogunato Ashikaga);1374 *Japão (xogunato Ashikaga)
Moers 6.63 51.45|1350 Condado de Moers;1362 Condado de Moers;1374 Condado de Moers
Quioto 135.77 35.01|1350 *Japão (xogunato Ashikaga);1362 *Japão (xogunato Ashikaga);1374 *Japão (xogunato Ashikaga)
Bayreuth 11.58 49.95|1350 Margraviato de Brandemburgo-Kulmbach;1362 Margraviato de Brandemburgo-Kulmbach;1374 Margraviato de Brandemburgo-Kulmbach
Elbląg 19.4 54.15|1350 Estado da Ordem Teutônica;1362 Estado da Ordem Teutônica;1374 Estado da Ordem Teutônica
Tobolsk 68.25 58.2|1350 Canato de Tiumen (Abu'l-Khayr);1362 Canato de Tiumen (Abu'l-Khayr);1374 Canato de Tiumen (Abu'l-Khayr)
Kagoshima 130.56 31.6|1350 *Japão (xogunato Ashikaga);1362 *Japão (xogunato Ashikaga);1374 *Japão (xogunato Ashikaga)
Emden 7.21 53.37|1350 Frísia Oriental (casa Cirksena);1362 Frísia Oriental (casa Cirksena);1374 Frísia Oriental (casa Cirksena)
Inverness -4.25 57.47|1350 Senhorio das Ilhas (MacDonald);1362 Senhorio das Ilhas (MacDonald);1374 Senhorio das Ilhas (MacDonald)
Nha_Trang 109.17 12.25|1350 Champa;1362 Champa;1374 Champa
Chittagong 91.83 22.35|1350 Sultanato de Bengala (dinastia Ilyas Sha;1362 Sultanato de Bengala (dinastia Ilyas Sha;1374 Sultanato de Bengala (dinastia Ilyas Sha
Podgorica 19.26 42.44|1350 Despotado da Sérvia;1362 Despotado da Sérvia;1374 Despotado da Sérvia
Vyborg 28.73 60.71|1350 Reino da Suécia (Carlos Knutsson);1362 Reino da Suécia (Carlos Knutsson);1374 Reino da Suécia (Carlos Knutsson)
Turku 22.27 60.45|1350 Reino da Suécia (Carlos Knutsson);1362 Reino da Suécia (Carlos Knutsson);1374 Reino da Suécia (Carlos Knutsson)
Helsinque 24.94 60.17|1350 Reino da Suécia (Carlos Knutsson);1362 Reino da Suécia (Carlos Knutsson);1374 Reino da Suécia (Carlos Knutsson)
Savonlinna 28.88 61.87|1350 Reino da Suécia (Carlos Knutsson);1362 Reino da Suécia (Carlos Knutsson);1374 Reino da Suécia (Carlos Knutsson)
Kragujevac 20.92 44.02|1350 Despotado da Sérvia;1362 Despotado da Sérvia;1374 Despotado da Sérvia
Petropavl 69.15 54.0|1350 Canato Uzbeque (Abu'l-Khayr);1362 Canato Uzbeque (Abu'l-Khayr);1374 Canato Uzbeque (Abu'l-Khayr)
Aktobe 57.2 50.28|1350 Canato Uzbeque (Abu'l-Khayr);1362 Canato Uzbeque (Abu'l-Khayr);1374 Canato Uzbeque (Abu'l-Khayr)
Kyzylorda 65.5 44.85|1350 Canato Uzbeque (Abu'l-Khayr);1362 Canato Uzbeque (Abu'l-Khayr);1374 Canato Uzbeque (Abu'l-Khayr)
Baikonur 63.38 45.98|1350 Canato Uzbeque (Abu'l-Khayr);1362 Canato Uzbeque (Abu'l-Khayr);1374 Canato Uzbeque (Abu'l-Khayr)
Istambul 28.98 41.01|1350 Império Bizantino;1362 Império Bizantino;1374 Império Bizantino
Kutaisi 42.7 42.25|1350 Reino da Geórgia;1362 Reino da Geórgia;1374 Reino da Geórgia
Jolo 121.0 6.05|1350 *Reinos e sultanatos locais;1362 *Reinos e sultanatos locais;1374 *Reinos e sultanatos locais
Tver 35.9 56.86|1350 Grão-Principado de Tve;1362 Grão-Principado de Tve;1374 Grão-Principado de Tve
Vyatka 49.66 58.6|1350 Terra de Vya;1362 Terra de Vya;1374 Terra de Vya
Pskov 28.33 57.82|1350 República de Psk;1362 República de Psk;1374 República de Psk
Riazã 39.72 54.62|1350 Grão-Principado de Ria;1362 Grão-Principado de Ria;1374 Grão-Principado de Ria
Akkerman 30.35 46.2|1350 Principado da Mol;1362 Principado da Mol;1374 Principado da Mol
Lienz 12.77 46.83|1350 Condado de Gor;1362 Condado de Gor;1374 Condado de Gor
Buda 19.04 47.5|1350 Reino da Hun;1362 Reino da Hun;1374 Reino da Hun
Stuttgart 9.18 48.78|1350 Condado de Wür;1362 Condado de Wür;1374 Condado de Wür
Islay -6.2 55.75|1350 Senhorio das;1362 Senhorio das;1374 Senhorio das
Besançon 6.2 47.0|1350 Estado Bor;1362 Estado Bor;1374 Estado Bor
Aix 5.45 43.53|1350 Condado da Pro;1362 Condado da Pro;1374 Condado da Pro
Burgos -3.7 42.34|1350 Coroa de Cas;1362 Coroa de Cas;1374 Coroa de Cas
Saragoça -0.88 41.65|1350 Coroa de Ara;1362 Coroa de Ara;1374 Coroa de Ara
Granada -3.6 37.18|1350 Emirado de Gra;1362 Emirado de Gra;1374 Emirado de Gra
Málaga -4.42 36.72|1350 Emirado de Gra;1362 Emirado de Gra;1374 Emirado de Gra
Las Palmas -15.45 28.1|1350 Canárias (gua;1362 Canárias (gua;1374 Canárias (gua
Tenerife -16.55 28.35|1350 Canárias (gua;1362 Canárias (gua;1374 Canárias (gua
Cremona 10.02 45.13|1350 Ducado de Milão (Sfo;1362 Ducado de Milão (Sfo;1374 Ducado de Milão (Sfo
Rovigo 11.79 45.07|1350 Ducado de;1362 Ducado de;1374 Ducado de
Rimini 12.57 44.06|1350 Senhorio de Rim;1362 Senhorio de Rim;1374 Senhorio de Rim
Otranto 18.49 40.15|1350 Reino de Náp;1362 Reino de Náp;1374 Reino de Náp
Rodes 28.22 36.43|1350 Rodes;1362 Rodes;1374 Rodes
Lepanto 21.83 38.39|1350 República de Ven;1362 República de Ven;1374 República de Ven
Modon 21.7 36.85|1350 República de Ven;1362 República de Ven;1374 República de Ven
Cefalônia 20.55 38.2|1350 Condado Pal;1362 Condado Pal;1374 Condado Pal
Shkodër 19.51 42.07|1350 República de Ven;1362 República de Ven;1374 República de Ven
Cetinje 18.92 42.39|1350 Principado da Zet;1362 Principado da Zet;1374 Principado da Zet
Damasco 36.29 33.51|1350 Sultanato Mam;1362 Sultanato Mam;1374 Sultanato Mam
Kashgar 75.99 39.47|1350 Mogul;1362 Mogul;1374 Mogul
Jaunpur 82.68 25.75|1350 Sultanato de Jau;1362 Sultanato de Jau;1374 Sultanato de Jau
Bidar 77.52 17.91|1350 Sultanato Bah;1362 Sultanato Bah;1374 Sultanato Bah
Champaner 73.53 22.48|1350 Reino de Cham;1362 Reino de Cham;1374 Reino de Cham
Catmandu 85.32 27.71|1350 Reino Mal;1362 Reino Mal;1374 Reino Mal
Songhai 0.04 16.27|1350 Império Son;1362 Império Son;1374 Império Son
Tenochtitlán -99.13 19.43|1350 Império Ast;1362 Império Ast;1374 Império Ast
Almaty 76.9 43.25|1350 Mogulistão;1362 Mogulistão;1374 Mogulistão
Bishkek 74.6 42.87|1350 Mogulistão;1362 Mogulistão;1374 Mogulistão
Yining 81.3 43.9|1350 Mogulistão;1362 Mogulistão;1374 Mogulistão
Derbent 48.29 42.06|1350 Xirvan;1362 Xirvan;1374 Xirvan
Leeuwarden 5.8 53.2|1350 Frísia (com;1362 Frísia (com;1374 Frísia (com
Cetinje 18.92 42.39|1350 Principado da Zeta;1362 Principado da Zeta;1374 Principado da Zeta
Samarinda 117.1 -0.5|1350 Reino de Kutai;1362 Reino de Kutai;1374 Reino de Kutai
Vladikavkaz 44.68 43.02|1350 Ossétia;1362 Ossétia;1374 Ossétia
Makhachkala 47.4 42.98|1350 Chechênia e Dag;1362 Chechênia e Dag;1374 Chechênia e Dag
Chania 24.02 35.5|1350 República de Veneza;1362 República de Veneza;1374 República de Veneza
Heraklion 25.14 35.33|1350 República de Veneza;1362 República de Veneza;1374 República de Veneza
Marib 45.32 15.46|1350 Tribos árabes;1362 Tribos árabes;1374 Tribos árabes
Voznesensk 31.33 47.57|1350 Campos Selvagens;1362 Campos Selvagens;1374 Campos Selvagens
Artvin 41.82 41.18|1350 Atabegado de Samtskhe;1362 Atabegado de Samtskhe;1374 Atabegado de Samtskhe
Batumi 41.68 41.62|1350 Principado da Gúria;1362 Principado da Gúria;1374 Principado da Gúria
Perm 56.25 58.0|1350 Bashkíria;1362 Bashkíria;1374 Bashkíria
Taghaza -5.0 23.6|1350 Tribos mouras;1362 Tribos mouras;1374 Tribos mouras
Finale 8.34 44.17|1350 Marquesado de Finale;1362 Marquesado de Finale;1374 Marquesado de Finale
Stavropol 42.0 45.05|1350 Grande Horda;1362 Grande Horda;1374 Grande Horda
Bela 66.3 26.23|1350 Chefias brahuis;1362 Chefias brahuis;1374 Chefias brahuis
Messina 15.55 38.19|1350 Coroa de Ara;1362 Coroa de Ara;1374 Coroa de Ara
Trapani 12.55 38.0|1350 Coroa de Ara;1362 Coroa de Ara;1374 Coroa de Ara
Bakhchisarai 33.86 44.75|1350 Canato da Cri;1362 Canato da Cri;1374 Canato da Cri
Budva 18.86 42.3|1350 República de Ven;1362 República de Ven;1374 República de Ven
Pau -0.37 43.3|1350 Béarn;1362 Béarn;1374 Béarn
Saint-Jean-Pied-de-Port -1.24 43.16|1350 Reino de Navarra;1362 Reino de Navarra;1374 Reino de Navarra
Brindisi 17.94 40.63|1350 Reino de Nápoles (dinastia de Aragão);1362 Reino de Nápoles (dinastia de Aragão);1374 Reino de Nápoles (dinastia de Aragão)
Patna 85.14 25.59|1350 Sultanato de Jaunpur (Sharqi);1362 Sultanato de Jaunpur (Sharqi);1374 Sultanato de Jaunpur (Sharqi)
Guwahati 91.74 26.14|1350 Reino de Kamata (Khen);1362 Reino de Kamata (Khen);1374 Reino de Kamata (Khen)
Kharkiv 36.23 49.99|1350 Grão-Ducado da Lituânia;1362 Grão-Ducado da Lituânia;1374 Grão-Ducado da Lituânia
Mortara 8.74 45.25|1350 Ducado de Milão (Sforza);1362 Ducado de Milão (Sforza);1374 Ducado de Milão (Sforza)
Alessandria 8.61 44.91|1350 Ducado de Milão (Sforza);1362 Ducado de Milão (Sforza);1374 Ducado de Milão (Sforza)
Novara 8.62 45.45|1350 Ducado de Milão (Sforza);1362 Ducado de Milão (Sforza);1374 Ducado de Milão (Sforza)
Vigevano 8.86 45.32|1350 Ducado de Milão (Sforza);1362 Ducado de Milão (Sforza);1374 Ducado de Milão (Sforza)
Cooch_Behar 89.45 26.32|1350 Reino de Kamata (Khen);1362 Reino de Kamata (Khen);1374 Reino de Kamata (Khen)
Sondrio 9.87 46.17|1350 Ducado de Milão (Sforza);1362 Ducado de Milão (Sforza);1374 Ducado de Milão (Sforza)
Hyderabad 78.47 17.38|1350 Sultanato Bahmânida;1362 Sultanato Bahmânida;1374 Sultanato Bahmânida
Hyderabad_Decão 78.47 17.38|1350 Sultanato Bahmânida;1362 Sultanato Bahmânida;1374 Sultanato Bahmânida
Bari 16.87 41.1|1350 Reino de Nápoles (dinastia de Aragão);1362 Reino de Nápoles (dinastia de Aragão);1374 Reino de Nápoles (dinastia de Aragão)
La_Valletta 14.43 35.89|1350 Coroa de Aragão;1362 Coroa de Aragão;1374 Coroa de Aragão
Weimar 11.33 50.98|1350 Landgraviato da Turíngia (Guilherme III);1362 Landgraviato da Turíngia (Guilherme III);1374 Landgraviato da Turíngia (Guilherme III)
Dhaka 90.41 23.81|1350 Sultanato de Bengala (dinastia Ilyas Sha;1362 Sultanato de Bengala (dinastia Ilyas Sha;1374 Sultanato de Bengala (dinastia Ilyas Sha
Dhaka_Gaur 88.14 25.0|1350 Sultanato de Bengala (dinastia Ilyas Sha;1362 Sultanato de Bengala (dinastia Ilyas Sha;1374 Sultanato de Bengala (dinastia Ilyas Sha
Daca 90.41 23.81|1350 Sultanato de Bengala (dinastia Ilyas Sha;1362 Sultanato de Bengala (dinastia Ilyas Sha;1374 Sultanato de Bengala (dinastia Ilyas Sha
Hooghly 88.39 22.9|1350 Sultanato de Bengala (dinastia Ilyas Sha;1362 Sultanato de Bengala (dinastia Ilyas Sha;1374 Sultanato de Bengala (dinastia Ilyas Sha
Prome 95.22 18.82|1350 Reino de Ava;1362 Reino de Ava;1374 Reino de Ava
Murshidabad 88.27 24.18|1350 Sultanato de Bengala (dinastia Ilyas Sha;1362 Sultanato de Bengala (dinastia Ilyas Sha;1374 Sultanato de Bengala (dinastia Ilyas Sha
Midnapore 87.32 22.42|1350 Sultanato de Bengala (dinastia Ilyas Sha;1362 Sultanato de Bengala (dinastia Ilyas Sha;1374 Sultanato de Bengala (dinastia Ilyas Sha
Altenburg 12.43 50.99|1350 Landgraviato da Turíngia (Guilherme III);1362 Landgraviato da Turíngia (Guilherme III);1374 Landgraviato da Turíngia (Guilherme III)
Gota 10.7 50.95|1350 Landgraviato da Turíngia (Guilherme III);1362 Landgraviato da Turíngia (Guilherme III);1374 Landgraviato da Turíngia (Guilherme III)
Farrukhabad 79.58 27.40|1350 Sultanato de Jaunpur (Sharqi);1362 Sultanato de Jaunpur (Sharqi);1374 Sultanato de Jaunpur (Sharqi)
Lucknow 80.95 26.85|1350 Sultanato de Jaunpur (Sharqi);1362 Sultanato de Jaunpur (Sharqi);1374 Sultanato de Jaunpur (Sharqi)
Benares 82.97 25.32|1350 Sultanato de Jaunpur (Sharqi);1362 Sultanato de Jaunpur (Sharqi);1374 Sultanato de Jaunpur (Sharqi)
Varanasi 83.0 25.32|1350 Sultanato de Jaunpur (Sharqi);1362 Sultanato de Jaunpur (Sharqi);1374 Sultanato de Jaunpur (Sharqi)
Dorogobuzh 33.3 54.91|1350 Grão-Ducado da Lituânia;1362 Grão-Ducado da Lituânia;1374 Grão-Ducado da Lituânia
Starodub 32.77 52.59|1350 Grão-Ducado da Lituânia;1362 Grão-Ducado da Lituânia;1374 Grão-Ducado da Lituânia
Baturyn 32.88 51.34|1350 Grão-Ducado da Lituânia;1362 Grão-Ducado da Lituânia;1374 Grão-Ducado da Lituânia
Hlukhiv 33.91 51.68|1350 Grão-Ducado da Lituânia;1362 Grão-Ducado da Lituânia;1374 Grão-Ducado da Lituânia
São_Petersburgo 30.35 59.93|1350 República de Novgorod;1362 República de Novgorod;1374 República de Novgorod
Merano 11.16 46.67|1350 Tirol e Áustria Anterior (Sigismundo);1362 Tirol e Áustria Anterior (Sigismundo);1374 Tirol e Áustria Anterior (Sigismundo)
Ahmadnagar 74.74 19.1|1350 Sultanato Bahmânida;1362 Sultanato Bahmânida;1374 Sultanato Bahmânida
Kuwait 47.98 29.37|1350 Costa do Cuaite (tribos árabes);1362 Costa do Cuaite (tribos árabes);1374 Costa do Cuaite (tribos árabes)
Port_of_Spain -61.51 10.65|1350 Povos indígenas;1362 Povos indígenas;1374 Povos indígenas
Daulatabad 75.21 19.94|1350 Sultanato Bahmânida;1362 Sultanato Bahmânida;1374 Sultanato Bahmânida
Cirebon 108.56 -6.71|1350 Reino da Sunda (Pajajaran);1362 Reino da Sunda (Pajajaran);1374 Reino da Sunda (Pajajaran)
Port-de-Paix -72.83 19.92|1350 Hispaniola (cacicados taínos);1362 Hispaniola (cacicados taínos);1374 Hispaniola (cacicados taínos)
Cap-Haïtien -72.2 19.76|1350 Hispaniola (cacicados taínos);1362 Hispaniola (cacicados taínos);1374 Hispaniola (cacicados taínos)
Porto_Príncipe -72.34 18.54|1350 Hispaniola (cacicados taínos);1362 Hispaniola (cacicados taínos);1374 Hispaniola (cacicados taínos)
Pune 73.86 18.52|1350 Sultanato Bahmânida;1362 Sultanato Bahmânida;1374 Sultanato Bahmânida
Nashik 73.79 20.0|1350 Sultanato Bahmânida;1362 Sultanato Bahmânida;1374 Sultanato Bahmânida
Raigad 73.44 18.23|1350 Sultanato Bahmânida;1362 Sultanato Bahmânida;1374 Sultanato Bahmânida
Porto_Longone 10.4 42.77|1350 Coroa de Aragão;1362 Coroa de Aragão;1374 Coroa de Aragão
Golmud 94.9 36.4|1350 Kokonor (tibetanos e mongóis locais);1362 Kokonor (tibetanos e mongóis locais);1374 Kokonor (tibetanos e mongóis locais)
Lefkada 20.7 38.75|1350 Condado Palatino de Cefalônia e Zacinto ;1362 Condado Palatino de Cefalônia e Zacinto ;1374 Condado Palatino de Cefalônia e Zacinto 
Urga 106.9 47.92|1350 Yuan do Norte (mongóis do norte);1362 Yuan do Norte (mongóis do norte);1374 Yuan do Norte (mongóis do norte)
Madri -3.7 40.42|1350 Coroa de Castela;1362 Coroa de Castela;1374 Coroa de Castela
Lêucade 20.7 38.83|1350 Condado Palatino de Cefalônia e Zacinto ;1362 Condado Palatino de Cefalônia e Zacinto ;1374 Condado Palatino de Cefalônia e Zacinto 
Mahón 4.26 39.88|1350 Coroa de Aragão;1362 Coroa de Aragão;1374 Coroa de Aragão
Orbetello 11.21 42.46|1350 Coroa de Aragão;1362 Coroa de Aragão;1374 Coroa de Aragão
Imotski 17.21 43.45|1350 Reino da Hungria;1362 Reino da Hungria;1374 Reino da Hungria
San_Sebastián -1.98 43.32|1350 Coroa de Castela;1362 Coroa de Castela;1374 Coroa de Castela
Sambalpur 83.97 21.47|1350 Reino de Patna (chauhans);1362 Reino de Patna (chauhans);1374 Reino de Patna (chauhans)
Balangir 83.49 20.72|1350 Reino de Patna (chauhans);1362 Reino de Patna (chauhans);1374 Reino de Patna (chauhans)
Nsawam -0.35 5.81|1350 Acãs de Akwamu (chefias);1362 Acãs de Akwamu (chefias);1374 Acãs de Akwamu (chefias)
Nagpur 79.09 21.15|1350 Chefias gonds de Deogarh;1362 Chefias gonds de Deogarh;1374 Chefias gonds de Deogarh
Katmandu 85.32 27.71|1350 Reino Malla (Yaksha Malla);1362 Reino Malla (Yaksha Malla);1374 Reino Malla (Yaksha Malla)
Kherson 32.61 46.64|1350 Campos Selvagens (estepe);1362 Campos Selvagens (estepe);1374 Campos Selvagens (estepe)
Santo_Domingo -69.9 18.48|1350 Hispaniola (cacicados taínos);1362 Hispaniola (cacicados taínos);1374 Hispaniola (cacicados taínos)
Varsóvia 21.01 52.23|1350 Ducado da Mas;1362 Ducado da Mas;1374 Ducado da Mas
Durazzo 19.46 41.33|1350 República de Ven;1362 República de Ven;1374 República de Ven
Parma 10.33 44.8|1350 Ducado de Milão;1362 Ducado de Milão;1374 Ducado de Milão
Faenza 11.88 44.29|1350 Faenza;1362 Faenza;1374 Faenza
Módena 10.93 44.65|1350 Ducado de;1362 Ducado de;1374 Ducado de
Pamplona -1.64 42.81|1350 Reino de Nav;1362 Reino de Nav;1374 Reino de Nav
Tournai 3.39 50.61|1350 Reino da França;1362 Reino da França;1374 Reino da França
Groninga 6.57 53.22|1350 Groninga e;1362 Groninga e;1374 Groninga e
Utrecht 5.12 52.09|1350 Principado-Bispado de Utr;1362 Principado-Bispado de Utr;1374 Principado-Bispado de Utr
Basileia 7.59 47.55|1350 Cidade Livre;1362 Cidade Livre;1374 Cidade Livre
Lugano 8.95 46.01|1350 Ducado de Milão;1362 Ducado de Milão;1374 Ducado de Milão
Landshut 12.15 48.54|1350 Ducado da Baviera-Lan;1362 Ducado da Baviera-Lan;1374 Ducado da Baviera-Lan
Kufstein 12.17 47.58|1350 Ducado da Baviera-Lan;1362 Ducado da Baviera-Lan;1374 Ducado da Baviera-Lan
Cleves 6.14 51.79|1350 Ducado de Cle;1362 Ducado de Cle;1374 Ducado de Cle
Düsseldorf 6.78 51.23|1350 Ducados de Jülich e;1362 Ducados de Jülich e;1374 Ducados de Jülich e
Marrakech -7.99 31.63|1350 Emirado de Mar;1362 Emirado de Mar;1374 Emirado de Mar
Orã -0.64 35.7|1350 Reino Zia;1362 Reino Zia;1374 Reino Zia
Bugia 5.07 36.75|1350 Reino Haf;1362 Reino Haf;1374 Reino Haf
Argel 3.02 36.72|1350 Argel (Tha;1362 Argel (Tha;1374 Argel (Tha
Constantina 6.61 36.36|1350 Reino Haf;1362 Reino Haf;1374 Reino Haf
Meca 39.83 21.42|1350 Xerifado de Meca (vas;1362 Xerifado de Meca (vas;1374 Xerifado de Meca (vas
Maraş 36.93 37.58|1350 Beilhique de Dul;1362 Beilhique de Dul;1374 Beilhique de Dul
Adana 35.32 37.0|1350 Beilhique de Ram;1362 Beilhique de Ram;1374 Beilhique de Ram
Diyarbakır 40.24 37.91|1350 Confederação Aq;1362 Confederação Aq;1374 Confederação Aq
Sari 53.06 36.57|1350 Principados do Cás;1362 Principados do Cás;1374 Principados do Cás
Turfan 89.18 42.95|1350 Mogulistão;1362 Mogulistão;1374 Mogulistão
Astracã 48.03 46.35|1350 Grande Horda;1362 Grande Horda;1374 Grande Horda
Gwalior 78.18 26.22|1350 Reino de Gwa;1362 Reino de Gwa;1374 Reino de Gwa
Chanderi 78.14 24.71|1350 Sultanato de Mal;1362 Sultanato de Mal;1374 Sultanato de Mal
Mandu 75.4 22.36|1350 Sultanato de Mal;1362 Sultanato de Mal;1374 Sultanato de Mal
Golconda 78.4 17.38|1350 Sultanato Bah;1362 Sultanato Bah;1374 Sultanato Bah
Sadiya 95.67 27.83|1350 Reino Chu;1362 Reino Chu;1374 Reino Chu
Kalutara 79.96 6.58|1350 Reino de Kotte;1362 Reino de Kotte;1374 Reino de Kotte
Ratnapura 80.4 6.68|1350 Reino de Kotte;1362 Reino de Kotte;1374 Reino de Kotte
Toungoo 96.43 18.94|1350 Reino de Ava;1362 Reino de Ava;1374 Reino de Ava
Pegu 96.48 17.34|1350 Reino de Han;1362 Reino de Han;1374 Reino de Han
Johor Bahru 103.74 1.5|1350 Sultanato de Mal;1362 Sultanato de Mal;1374 Sultanato de Mal
Pasai 97.15 5.1|1350 Reinos do nor;1362 Reinos do nor;1374 Reinos do nor
Muscat 58.55 23.55|1350 Reino de Orm;1362 Reino de Orm;1374 Reino de Orm
Manama 50.55 26.15|1350 Bahrein (Sul;1362 Bahrein (Sul;1374 Bahrein (Sul
Saná 44.2 15.35|1350 Imamato;1362 Imamato;1374 Imamato
Soba 32.68 15.52|1350 Reino de Aló;1362 Reino de Aló;1374 Reino de Aló
Tzintzuntzan -101.58 19.63|1350 Reino Pur;1362 Reino Pur;1374 Reino Pur
Mérida (T'hó) -89.62 20.97|1350 Chakán;1362 Chakán;1374 Chakán
Chichén -88.57 20.68|1350 Cupul;1362 Cupul;1374 Cupul
Chetumal -88.3 18.5|1350 Chetumal;1362 Chetumal;1374 Chetumal
Quito -78.51 -0.22|1350 Império Inca;1362 Império Inca;1374 Império Inca
Lima -77.03 -12.05|1350 Império Inca;1362 Império Inca;1374 Império Inca
Camerino 13.07 43.14|1350 Senhorio de Camerino;1362 Senhorio de Camerino;1374 Senhorio de Camerino
Raigama 80.1 6.7|1350 Reino de Kotte;1362 Reino de Kotte;1374 Reino de Kotte
Cidade_do_México -99.13 19.43|1350 Império Asteca;1362 Império Asteca;1374 Império Asteca
Guatemala -90.73 14.56|1350 América Central (estados maias e outros ;1362 América Central (estados maias e outros ;1374 América Central (estados maias e outros 
Santa_Marta -74.2 11.23|1350 Kogui/Kaggabba;1362 Kogui/Kaggabba;1374 Kogui/Kaggabba
Panamá -79.52 8.98|1350 Povos indígenas;1362 Povos indígenas;1374 Povos indígenas
Taungu 96.43 18.94|1350 Reino de Ava;1362 Reino de Ava;1374 Reino de Ava
Agadir -9.55 30.42|1350 Chefias do Sus;1362 Chefias do Sus;1374 Chefias do Sus
Sana 44.21 15.35|1350 Imamato zaidita do Iêmen;1362 Imamato zaidita do Iêmen;1374 Imamato zaidita do Iêmen
Providência -81.37 13.35|1350 Muíscas e outros povos indígenas;1362 Muíscas e outros povos indígenas;1374 Muíscas e outros povos indígenas
Siak 102.05 0.8|1350 Sultanato de Malaca;1362 Sultanato de Malaca;1374 Sultanato de Malaca
Orenburg 55.1 51.77|1350 Grande Horda Nogai;1362 Grande Horda Nogai;1374 Grande Horda Nogai
Kuala_Selangor 101.28 3.33|1350 Sultanato de Malaca;1362 Sultanato de Malaca;1374 Sultanato de Malaca
Roatán -86.53 16.33|1350 América Central (estados maias e outros ;1362 América Central (estados maias e outros ;1374 América Central (estados maias e outros 
Bejaia 5.07 36.75|1350 Reino Haféssida de Túnis;1362 Reino Haféssida de Túnis;1374 Reino Haféssida de Túnis
Galle 80.22 6.06|1350 Reino de Kotte;1362 Reino de Kotte;1374 Reino de Kotte
Hyderabad-Sind 68.37 25.39|1350 Sind (dinastia Samma);1362 Sind (dinastia Samma);1374 Sind (dinastia Samma)
Ormuz 56.46 27.09|1350 Reino de Ormuz;1362 Reino de Ormuz;1374 Reino de Ormuz
Mossuril 40.6 -14.95|1350 Povos bantos;1362 Povos bantos;1374 Povos bantos
Marraquexe_45 -7.99 31.63|1350 Emirado de Marraquexe (Hintata);1362 Emirado de Marraquexe (Hintata);1374 Emirado de Marraquexe (Hintata)
Sulzbach 11.75 49.5|1350 Ducado da Baviera-Landshut;1362 Ducado da Baviera-Landshut;1374 Ducado da Baviera-Landshut
Elista 44.27 46.31|1350 Grande Horda;1362 Grande Horda;1374 Grande Horda
Mascate 58.55 23.6|1350 Reino de Ormuz;1362 Reino de Ormuz;1374 Reino de Ormuz
Kingston_Jamaica -76.8 18.02|1350 Jamaica (taínos);1362 Jamaica (taínos);1374 Jamaica (taínos)
Skradin 15.93 43.82|1350 Reino da Hungria;1362 Reino da Hungria;1374 Reino da Hungria
Neuburg 11.18 48.73|1350 Ducado da Baviera-Landshut;1362 Ducado da Baviera-Landshut;1374 Ducado da Baviera-Landshut
Cochim 76.26 9.95|1350 Reino de Cochim;1362 Reino de Cochim;1374 Reino de Cochim
Quilon 76.6 8.9|1350 Principados do centro do Kerala (Kayamku;1362 Principados do centro do Kerala (Kayamku;1374 Principados do centro do Kerala (Kayamku
Pungo_Andongo 15.58 -9.67|1350 Povos bantos;1362 Povos bantos;1374 Povos bantos
São_Tomé_de_Meliapor 80.25 13.02|1350 Império de Vijayanagara;1362 Império de Vijayanagara;1374 Império de Vijayanagara
Nojpetén -89.89 16.93|1350 América Central (estados maias e outros ;1362 América Central (estados maias e outros ;1374 América Central (estados maias e outros 
Machilipatnam 81.14 16.19|1350 Reino de Orissa (Gajapati);1362 Reino de Orissa (Gajapati);1374 Reino de Orissa (Gajapati)
Rasht 49.58 37.28|1350 Principados do Cáspio (Gilan e Mazandara;1362 Principados do Cáspio (Gilan e Mazandara;1374 Principados do Cáspio (Gilan e Mazandara
Ouidah 2.09 6.4|1350 Chefias huedás (Savi);1362 Chefias huedás (Savi);1374 Chefias huedás (Savi)
Tiberíades 35.53 32.79|1350 Sultanato Mameluco;1362 Sultanato Mameluco;1374 Sultanato Mameluco
Acre 35.08 32.93|1350 Sultanato Mameluco;1362 Sultanato Mameluco;1374 Sultanato Mameluco
Haifa 34.99 32.82|1350 Sultanato Mameluco;1362 Sultanato Mameluco;1374 Sultanato Mameluco
Girga 31.89 26.34|1350 Sultanato Mameluco;1362 Sultanato Mameluco;1374 Sultanato Mameluco
Mulhouse 7.34 47.75|1350 Cidade Livre Imperial de Mulhouse;1362 Cidade Livre Imperial de Mulhouse;1374 Cidade Livre Imperial de Mulhouse
El_Jadida -8.5 33.25|1350 Emirado de Marraquexe (Hintata);1362 Emirado de Marraquexe (Hintata);1374 Emirado de Marraquexe (Hintata)
Sennar 33.57 13.55|1350 Reino de Alódia (Soba);1362 Reino de Alódia (Soba);1374 Reino de Alódia (Soba)
El_Obeid 30.22 13.18|1350 Reino de Alódia (Soba);1362 Reino de Alódia (Soba);1374 Reino de Alódia (Soba)
Bratislava 17.11 48.15|1350 Reino da Hun;1362 Reino da Hun;1374 Reino da Hun
Cluj 23.6 46.77|1350 Reino da Hun;1362 Reino da Hun;1374 Reino da Hun
Zagreb 15.98 45.81|1350 Reino da Hun;1362 Reino da Hun;1374 Reino da Hun
Bender 29.48 46.83|1350 Principado da Mol;1362 Principado da Mol;1374 Principado da Mol
Náuplia 22.8 37.57|1350 República de Ven;1362 República de Ven;1374 República de Ven
Naxos 25.45 37.07|1350 Ducado de Naxos;1362 Ducado de Naxos;1374 Ducado de Naxos
Florença 11.26 43.77|1350 República de Flo;1362 República de Flo;1374 República de Flo
Casale 8.45 45.13|1350 Marquesado de Mon;1362 Marquesado de Mon;1374 Marquesado de Mon
Mântua 10.79 45.16|1350 Marquesado de Mân;1362 Marquesado de Mân;1374 Marquesado de Mân
Chambéry 5.92 45.57|1350 Ducado de Sab;1362 Ducado de Sab;1374 Ducado de Sab
Lausanne 6.63 46.52|1350 Principado-Bispado de Lau;1362 Principado-Bispado de Lau;1374 Principado-Bispado de Lau
Genebra 6.14 46.2|1350 Principado-Bispado de Gen;1362 Principado-Bispado de Gen;1374 Principado-Bispado de Gen
Nantes -1.55 47.22|1350 Ducado da Bre;1362 Ducado da Bre;1374 Ducado da Bre
Constança 9.18 47.685|1350 Cidade Livre Imperial de Con;1362 Cidade Livre Imperial de Con;1374 Cidade Livre Imperial de Con
Dublin -6.26 53.35|1350 Senhorio da Irl;1362 Senhorio da Irl;1374 Senhorio da Irl
Shamakhi 48.64 40.63|1350 Xirvan;1362 Xirvan;1374 Xirvan
Gaur 88.13 24.87|1350 Sultanato de Bengala;1362 Sultanato de Bengala;1374 Sultanato de Bengala
Hampi 76.46 15.34|1350 Império de Vij;1362 Império de Vij;1374 Império de Vij
Ava 95.98 21.86|1350 Reino de Ava;1362 Reino de Ava;1374 Reino de Ava
Montevidéu -56.1 -34.7|1350 Charruas;1362 Charruas;1374 Charruas
Corrientes -58.7 -27.6|1350 Charruas;1362 Charruas;1374 Charruas
Salto -57.5 -31.4|1350 Charruas;1362 Charruas;1374 Charruas
Pinerolo 7.33 44.88|1350 Ducado de Saboia;1362 Ducado de Saboia;1374 Ducado de Saboia
Gex 6.06 46.33|1350 Ducado de Saboia;1362 Ducado de Saboia;1374 Ducado de Saboia
Thonon 6.48 46.37|1350 Ducado de Saboia;1362 Ducado de Saboia;1374 Ducado de Saboia
Szigetvár 17.8 46.05|1350 Reino da Hungria;1362 Reino da Hungria;1374 Reino da Hungria
Bago 96.48 17.34|1350 Reino de Hanthawaddy (Pegu);1362 Reino de Hanthawaddy (Pegu);1374 Reino de Hanthawaddy (Pegu)
La_Goleta 10.305 36.818|1350 Reino Haféssida de Túnis;1362 Reino Haféssida de Túnis;1374 Reino Haféssida de Túnis
Vilcabamba -73.2 -12.9|1350 Império Inca;1362 Império Inca;1374 Império Inca
Salvador -38.5 -12.97|1350 Povos indígenas;1362 Povos indígenas;1374 Povos indígenas
Bourg 5.23 46.2|1350 Ducado de Saboia;1362 Ducado de Saboia;1374 Ducado de Saboia
Fiľakovo 19.82 48.27|1350 Reino da Hungria;1362 Reino da Hungria;1374 Reino da Hungria
Bourg-en-Bresse 5.23 46.2|1350 Ducado de Saboia;1362 Ducado de Saboia;1374 Ducado de Saboia
Brașov 25.6 45.65|1350 Reino da Hungria;1362 Reino da Hungria;1374 Reino da Hungria
Yangon 96.15 16.8|1350 Reino de Hanthawaddy (Pegu);1362 Reino de Hanthawaddy (Pegu);1374 Reino de Hanthawaddy (Pegu)
Lučenec_Sul 19.66 48.2|1350 Reino da Hungria;1362 Reino da Hungria;1374 Reino da Hungria
Košice 21.26 48.72|1350 Reino da Hungria;1362 Reino da Hungria;1374 Reino da Hungria
Palmares -36.05 -9.17|1350 Povos indígenas;1362 Povos indígenas;1374 Povos indígenas
Jacarta 106.83 -6.18|1350 Reino da Sunda (Pajajaran);1362 Reino da Sunda (Pajajaran);1374 Reino da Sunda (Pajajaran)
Karlsruhe 8.4 49.01|1350 Margraviato de Baden;1362 Margraviato de Baden;1374 Margraviato de Baden
Kassa_Košice 21.26 48.72|1350 Reino da Hungria;1362 Reino da Hungria;1374 Reino da Hungria
Satu_Mare 22.88 47.79|1350 Reino da Hungria;1362 Reino da Hungria;1374 Reino da Hungria
Fenestrelle 7.05 45.04|1350 Ducado de Saboia;1362 Ducado de Saboia;1374 Ducado de Saboia
Lugoj 21.9 45.69|1350 Reino da Hungria;1362 Reino da Hungria;1374 Reino da Hungria
Debrecen 21.63 47.53|1350 Reino da Hungria;1362 Reino da Hungria;1374 Reino da Hungria
Bahawalpur 71.68 29.4|1350 Sultanato de Multan (Langah);1362 Sultanato de Multan (Langah);1374 Sultanato de Multan (Langah)
Ujjain 75.77 23.18|1350 Sultanato de Malwa;1362 Sultanato de Malwa;1374 Sultanato de Malwa
Serang 106.15 -6.15|1350 Reino da Sunda (Pajajaran);1362 Reino da Sunda (Pajajaran);1374 Reino da Sunda (Pajajaran)
Nagykanizsa 16.99 46.45|1350 Reino da Hungria;1362 Reino da Hungria;1374 Reino da Hungria
Vác 19.13 47.78|1350 Reino da Hungria;1362 Reino da Hungria;1374 Reino da Hungria
Şamaxı 48.64 40.63|1350 Xirvan (xirvanxás);1362 Xirvan (xirvanxás);1374 Xirvan (xirvanxás)
Rastatt 8.2 48.86|1350 Margraviato de Baden;1362 Margraviato de Baden;1374 Margraviato de Baden
Cao_Bằng 106.26 22.67|1350 Đại Việt (dinastia Lê);1362 Đại Việt (dinastia Lê);1374 Đại Việt (dinastia Lê)
Hue 107.59 16.46|1350 Đại Việt (dinastia Lê);1362 Đại Việt (dinastia Lê);1374 Đại Việt (dinastia Lê)
Kinsale -8.52 51.71|1350 Senhorio da Irlanda (Inglaterra);1362 Senhorio da Irlanda (Inglaterra);1374 Senhorio da Irlanda (Inglaterra)
Nijni_Novgorod 44.0 56.33|1350 Grão-Principado de Moscou;1362 Grão-Principado de Moscou;1374 Grão-Principado de Moscou
Budapeste_46 19.04 47.5|1350 Reino da Hungria;1362 Reino da Hungria;1374 Reino da Hungria
Székesfehérvár 18.41 47.19|1350 Reino da Hungria;1362 Reino da Hungria;1374 Reino da Hungria
Recife -34.93 -8.06|1350 Povos indígenas;1362 Povos indígenas;1374 Povos indígenas
Stralsund 13.08 54.31|1350 Ducado da Pomerânia;1362 Ducado da Pomerânia;1374 Ducado da Pomerânia
Szczecin 14.55 53.43|1350 Ducado da Pomerânia;1362 Ducado da Pomerânia;1374 Ducado da Pomerânia
Kołobrzeg 15.6 54.15|1350 Ducado da Pomerânia;1362 Ducado da Pomerânia;1374 Ducado da Pomerânia
Lębork 17.75 54.54|1350 Ducado da Pomerânia;1362 Ducado da Pomerânia;1374 Ducado da Pomerânia
Gryfino_leste 14.6 53.25|1350 Ducado da Pomerânia;1362 Ducado da Pomerânia;1374 Ducado da Pomerânia
Sedan 4.94 49.7|1350 Senhorio de Sedan;1362 Senhorio de Sedan;1374 Senhorio de Sedan
Limerick -8.6 52.65|1350 Senhorio da Irlanda (Inglaterra);1362 Senhorio da Irlanda (Inglaterra);1374 Senhorio da Irlanda (Inglaterra)
Galway -8.95 53.3|1350 Senhorio da Irlanda (Inglaterra);1362 Senhorio da Irlanda (Inglaterra);1374 Senhorio da Irlanda (Inglaterra)
Belize -88.2 17.5|1350 Dzuluinicob (província maia);1362 Dzuluinicob (província maia);1374 Dzuluinicob (província maia)
Budapeste_45 19.04 47.5|1350 Reino da Hungria;1362 Reino da Hungria;1374 Reino da Hungria
Bratislava_45 17.11 48.17|1350 Reino da Hungria;1362 Reino da Hungria;1374 Reino da Hungria
Nagapattinam 79.83 10.77|1350 Império de Vijayanagara;1362 Império de Vijayanagara;1374 Império de Vijayanagara
Philippeville 4.54 50.2|1350 Principado-Bispado de Liège;1362 Principado-Bispado de Liège;1374 Principado-Bispado de Liège
Mariembourg 4.52 50.1|1350 Principado-Bispado de Liège;1362 Principado-Bispado de Liège;1374 Principado-Bispado de Liège
Budapeste 19.04 47.5|1350 Reino da Hungria;1362 Reino da Hungria;1374 Reino da Hungria
Komárno 18.13 47.76|1350 Reino da Hungria;1362 Reino da Hungria;1374 Reino da Hungria
Mumbai 72.88 19.07|1350 Sultanato de Guzerate;1362 Sultanato de Guzerate;1374 Sultanato de Guzerate
Padang 100.4 -0.93|1350 Reino de Pagaruyung (Minangkabau);1362 Reino de Pagaruyung (Minangkabau);1374 Reino de Pagaruyung (Minangkabau)
Colônia_do_Sacramento -57.75 -34.42|1350 Charruas, chanás e guaranis;1362 Charruas, chanás e guaranis;1374 Charruas, chanás e guaranis
Bratislava_44 17.11 48.15|1350 Reino da Hungria;1362 Reino da Hungria;1374 Reino da Hungria
Neuchâtel 6.93 47.0|1350 Condado de Neuchâtel;1362 Condado de Neuchâtel;1374 Condado de Neuchâtel
Caracas -66.9 10.48|1350 Povos indígenas;1362 Povos indígenas;1374 Povos indígenas
Rosário -60.65 -32.95|1350 Puelmapu (mapuches, ranqueles e tehuelch;1362 Puelmapu (mapuches, ranqueles e tehuelch;1374 Puelmapu (mapuches, ranqueles e tehuelch
Brod 18.0 45.1|1350 Reino da Hungria;1362 Reino da Hungria;1374 Reino da Hungria
Thane 72.97 19.2|1350 Sultanato de Guzerate;1362 Sultanato de Guzerate;1374 Sultanato de Guzerate
Bassein 72.83 19.37|1350 Sultanato de Guzerate;1362 Sultanato de Guzerate;1374 Sultanato de Guzerate
Santo_Ângelo -54.26 -28.3|1350 Charruas, chanás e guaranis;1362 Charruas, chanás e guaranis;1374 Charruas, chanás e guaranis
Rivera -55.55 -30.9|1350 Charruas, chanás e guaranis;1362 Charruas, chanás e guaranis;1374 Charruas, chanás e guaranis
Masoller -55.19 -31.16|1350 Charruas, chanás e guaranis;1362 Charruas, chanás e guaranis;1374 Charruas, chanás e guaranis
Encarnação -55.87 -27.3|1350 Mbya;1362 Mbya;1374 Mbya
Gondar 37.46 12.6|1350 Abissínia;1362 Abissínia;1374 Abissínia
Quelimane 36.89 -17.88|1350 Povos bantos;1362 Povos bantos;1374 Povos bantos
Antananarivo 47.52 -18.91|1350 Chefias merinas;1362 Chefias merinas;1374 Chefias merinas
La_Paz -68.15 -16.5|1350 Império Inca;1362 Império Inca;1374 Império Inca
Tartu 26.72 58.38|1350 Bispado de Dor;1362 Bispado de Dor;1374 Bispado de Dor
Cēsis 25.27 57.31|1350 Livônia (Ordem;1362 Livônia (Ordem;1374 Livônia (Ordem
Riga 24.11 56.95|1350 Livônia (Ordem/Arcebispado de Riga;1362 Livônia (Ordem/Arcebispado de Riga;1374 Livônia (Ordem/Arcebispado de Riga
Tallinn 24.75 59.44|1350 Livônia (Ordem;1362 Livônia (Ordem;1374 Livônia (Ordem
Kuressaare 22.49 58.25|1350 Bispado de Ösel;1362 Bispado de Ösel;1374 Bispado de Ösel
Jelgava 23.72 56.65|1350 Livônia (Ordem;1362 Livônia (Ordem;1374 Livônia (Ordem
Vilnius 25.28 54.69|1350 Grão-Ducado da Lit;1362 Grão-Ducado da Lit;1374 Grão-Ducado da Lit
Cracóvia 19.94 50.06|1350 Reino da Pol;1362 Reino da Pol;1374 Reino da Pol
Kazan 49.12 55.79|1350 Canato de Caz;1362 Canato de Caz;1374 Canato de Caz
Ufa 55.97 54.74|1350 Bashk;1362 Bashk;1374 Bashk
Dithmarschen_Heide 9.1 54.2|1350 República de Dith;1362 República de Dith;1374 República de Dith
Kassel 9.48 51.31|1350 Landgraviato de Hesse;1362 Landgraviato de Hesse;1374 Landgraviato de Hesse
Jever 7.9 53.57|1350 Senhorio de Jever;1362 Senhorio de Jever;1374 Senhorio de Jever
Metz 6.18 49.12|1350 Bispados de Metz;1362 Bispados de Metz;1374 Bispados de Metz
Montalcino 11.49 43.06|1350 República de Siena;1362 República de Siena;1374 República de Siena
Quios 26.1 38.37|1350 Quios;1362 Quios;1374 Quios
Ulcinj 19.21 41.93|1350 República de Ven;1362 República de Ven;1374 República de Ven
Lisboa -9.14 38.71|1350 Reino de Portugal;1362 Reino de Portugal;1374 Reino de Portugal
Ahmedabad 72.58 23.02|1350 Sultanato de Guz;1362 Sultanato de Guz;1374 Sultanato de Guz
Colombo 79.86 6.93|1350 Reino de Kotte/Ceilão;1362 Reino de Kotte/Ceilão;1374 Reino de Kotte/Ceilão
Kotte 79.9 6.89|1350 Reino de Kotte;1362 Reino de Kotte;1374 Reino de Kotte
Mrauk-U 93.19 20.59|1350 Reino de Mrauk;1362 Reino de Mrauk;1374 Reino de Mrauk
Chiang_Mai 98.98 18.79|1350 Reino de Lan Na;1362 Reino de Lan Na;1374 Reino de Lan Na
Ayutthaya 100.57 14.35|1350 Reino de Ayutthaya (Sião);1362 Reino de Ayutthaya (Sião);1374 Reino de Ayutthaya (Sião)
Vientiane 102.6 17.97|1350 Reino de Lan Xang;1362 Reino de Lan Xang;1374 Reino de Lan Xang
Mombaça 39.60 -3.95|1350 Sultanato de Mom;1362 Sultanato de Mom;1374 Sultanato de Mom
Harar 42.12 9.31|1350 Sultanato de Adal;1362 Sultanato de Adal;1374 Sultanato de Adal
Gao -0.04 16.27|1350 Império Songai;1362 Império Songai;1374 Império Songai
Temuco -72.6 -38.74|1350 Wallmapu;1362 Wallmapu;1374 Wallmapu
Ehrenbreitstein 7.615 50.365|1350 Eleitorado de Tré;1362 Eleitorado de Tré;1374 Eleitorado de Tré
Reval 24.75 59.44|1350 Livônia (Ordem Teutônica);1362 Livônia (Ordem Teutônica);1374 Livônia (Ordem Teutônica)
Põltsamaa 25.97 58.65|1350 Livônia (Ordem Teutônica);1362 Livônia (Ordem Teutônica);1374 Livônia (Ordem Teutônica)
Udaipur 73.71 24.58|1350 Reinos rajputes (Mewar, Marwar, Amber e ;1362 Reinos rajputes (Mewar, Marwar, Amber e ;1374 Reinos rajputes (Mewar, Marwar, Amber e 
Angol -72.7 -37.8|1350 Wallmapu (mapuches independentes);1362 Wallmapu (mapuches independentes);1374 Wallmapu (mapuches independentes)
Viljandi 25.6 58.36|1350 Livônia (Ordem Teutônica);1362 Livônia (Ordem Teutônica);1374 Livônia (Ordem Teutônica)
Pärnu 24.5 58.39|1350 Bispado de Ösel-Wiek;1362 Bispado de Ösel-Wiek;1374 Bispado de Ösel-Wiek
Amboina 128.18 -3.7|1350 Molucas (Ternate, Tidore e outros);1362 Molucas (Ternate, Tidore e outros);1374 Molucas (Ternate, Tidore e outros)
Mergui 98.6 12.44|1350 Reino de Ayutthaya (Sião);1362 Reino de Ayutthaya (Sião);1374 Reino de Ayutthaya (Sião)
Osorno -73.14 -40.57|1350 Wallmapu (mapuches independentes);1362 Wallmapu (mapuches independentes);1374 Wallmapu (mapuches independentes)
Mirandola 11.07 44.89|1350 Condado de Mirandola;1362 Condado de Mirandola;1374 Condado de Mirandola
Savanur 75.33 14.97|1350 Império de Vijayanagara;1362 Império de Vijayanagara;1374 Império de Vijayanagara
Lassa 91.1 29.65|1350 Tibete (Rinpungpa);1362 Tibete (Rinpungpa);1374 Tibete (Rinpungpa)
Gingee 79.42 12.25|1350 Império de Vijayanagara;1362 Império de Vijayanagara;1374 Império de Vijayanagara
Vellore 79.13 12.92|1350 Império de Vijayanagara;1362 Império de Vijayanagara;1374 Império de Vijayanagara
Vinnytsia 28.47 49.23|1350 Grão-Ducado da Lituânia;1362 Grão-Ducado da Lituânia;1374 Grão-Ducado da Lituânia
Kolar 78.13 13.14|1350 Império de Vijayanagara;1362 Império de Vijayanagara;1374 Império de Vijayanagara
Pereiaslav 31.45 50.07|1350 Grão-Ducado da Lituânia;1362 Grão-Ducado da Lituânia;1374 Grão-Ducado da Lituânia
Chyhyryn 32.66 49.08|1350 Grão-Ducado da Lituânia;1362 Grão-Ducado da Lituânia;1374 Grão-Ducado da Lituânia
Bratslav 28.94 48.82|1350 Grão-Ducado da Lituânia;1362 Grão-Ducado da Lituânia;1374 Grão-Ducado da Lituânia
Bila_Tserkva 30.11 49.8|1350 Grão-Ducado da Lituânia;1362 Grão-Ducado da Lituânia;1374 Grão-Ducado da Lituânia
Kyiv 30.52 50.45|1350 Grão-Ducado da Lituânia;1362 Grão-Ducado da Lituânia;1374 Grão-Ducado da Lituânia
Poltava 34.55 49.59|1350 Grão-Ducado da Lituânia;1362 Grão-Ducado da Lituânia;1374 Grão-Ducado da Lituânia
Madras 80.27 13.08|1350 Império de Vijayanagara;1362 Império de Vijayanagara;1374 Império de Vijayanagara
Gurramkonda 78.58 13.78|1350 Império de Vijayanagara;1362 Império de Vijayanagara;1374 Império de Vijayanagara
Kadapa 78.82 14.47|1350 Império de Vijayanagara;1362 Império de Vijayanagara;1374 Império de Vijayanagara
Arcot 79.33 12.9|1350 Império de Vijayanagara;1362 Império de Vijayanagara;1374 Império de Vijayanagara
Mangalore 74.86 12.88|1350 Império de Vijayanagara;1362 Império de Vijayanagara;1374 Império de Vijayanagara
Minsk 27.57 53.9|1350 Grão-Ducado da Lituânia;1362 Grão-Ducado da Lituânia;1374 Grão-Ducado da Lituânia
Thanjavur 79.13 10.79|1350 Império de Vijayanagara;1362 Império de Vijayanagara;1374 Império de Vijayanagara
Hofuf 49.58 25.38|1350 Tribos árabes;1362 Tribos árabes;1374 Tribos árabes
Ramanathapuram 78.83 9.37|1350 Império de Vijayanagara;1362 Império de Vijayanagara;1374 Império de Vijayanagara
Nikopol 34.4 47.57|1350 Campos Selvagens (estepe);1362 Campos Selvagens (estepe);1374 Campos Selvagens (estepe)
Surat 72.83 21.2|1350 Sultanato de Guzerate;1362 Sultanato de Guzerate;1374 Sultanato de Guzerate
Bharuch 72.99 21.7|1350 Sultanato de Guzerate;1362 Sultanato de Guzerate;1374 Sultanato de Guzerate
Savannah -81.09 32.08|1350 Chefias mississipianas (Coosa e outras);1362 Chefias mississipianas (Coosa e outras);1374 Chefias mississipianas (Coosa e outras)
Pensacola -87.2 30.42|1350 None;1362 None;1374 None
Rajpipla 73.5 21.87|1350 Sultanato de Guzerate;1362 Sultanato de Guzerate;1374 Sultanato de Guzerate
Jaipur 75.79 26.91|1350 Reinos rajputes (Mewar, Marwar, Amber e ;1362 Reinos rajputes (Mewar, Marwar, Amber e ;1374 Reinos rajputes (Mewar, Marwar, Amber e 
Tiruchirappalli 78.7 10.8|1350 Império de Vijayanagara;1362 Império de Vijayanagara;1374 Império de Vijayanagara
Karikal 79.83 10.92|1350 Império de Vijayanagara;1362 Império de Vijayanagara;1374 Império de Vijayanagara
Mysore 76.64 12.3|1350 Império de Vijayanagara;1362 Império de Vijayanagara;1374 Império de Vijayanagara
Bednur 75.03 13.82|1350 Império de Vijayanagara;1362 Império de Vijayanagara;1374 Império de Vijayanagara
Gorkha 84.63 28.0|1350 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1362 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1374 Reinos Chaubisi (Lamjung, Tanahun, Palpa
Chitradurga 76.4 14.23|1350 Império de Vijayanagara;1362 Império de Vijayanagara;1374 Império de Vijayanagara
Montgomery -86.3 32.38|1350 Chefias mississipianas (Coosa e outras);1362 Chefias mississipianas (Coosa e outras);1374 Chefias mississipianas (Coosa e outras)
Mendoza -68.84 -32.89|1350 Puelmapu (mapuches, ranqueles e tehuelch;1362 Puelmapu (mapuches, ranqueles e tehuelch;1374 Puelmapu (mapuches, ranqueles e tehuelch
Ferrara 11.62 44.84|1350 Ducado de Ferrara;1362 Ducado de Ferrara;1374 Ducado de Ferrara
Akhaltsikhe 42.98 41.64|1350 Atabegado;1362 Atabegado;1374 Atabegado
Burhanpur 76.23 21.31|1350 Sultanato de Kha;1362 Sultanato de Kha;1374 Sultanato de Kha
Huế 107.59 16.46|1350 Đại Việt (din;1362 Đại Việt (din;1374 Đại Việt (din
Luanda 13.24 -8.84|1350 Reino do Congo;1362 Reino do Congo;1374 Reino do Congo
San_Luis_Potosí -100.98 22.15|1350 Grande Chich;1362 Grande Chich;1374 Grande Chich
Aquisgrano_Rheinberg 6.6 51.55|1350 Eleitorado de Col;1362 Eleitorado de Col;1374 Eleitorado de Col
Göttingen 9.93 51.53|1350 Principado de Cal;1362 Principado de Cal;1374 Principado de Cal
Osterode 10.25 51.73|1350 Principado de Gru;1362 Principado de Gru;1374 Principado de Gru
Rheinberg 6.6 51.55|1350 Eleitorado de Colônia;1362 Eleitorado de Colônia;1374 Eleitorado de Colônia
Hetu_Ala 124.87 41.7|1350 Tribos jurchéns;1362 Tribos jurchéns;1374 Tribos jurchéns
Hanôver 9.73 52.37|1350 Principado de Calenberg-Göttingen;1362 Principado de Calenberg-Göttingen;1374 Principado de Calenberg-Göttingen
Bogor 106.8 -6.6|1350 Reino da Sunda (Pajajaran);1362 Reino da Sunda (Pajajaran);1374 Reino da Sunda (Pajajaran)
Olivença -7.1 38.68|1350 Reino de Portugal;1362 Reino de Portugal;1374 Reino de Portugal
Fort-Dauphin 46.98 -25.0|1350 Povos e chefias de Madagascar;1362 Povos e chefias de Madagascar;1374 Povos e chefias de Madagascar
Santa_Fé -105.94 35.69|1350 Pewa;1362 Pewa;1374 Pewa
Québec -71.21 46.81|1350 Caçadores-coletores da floresta subártic;1362 Caçadores-coletores da floresta subártic;1374 Caçadores-coletores da floresta subártic
Kumasi -1.62 6.69|1350 Estados acãs do interior;1362 Estados acãs do interior;1374 Estados acãs do interior
El_Fasher 25.35 13.63|1350 Reino Tunjur (Darfur);1362 Reino Tunjur (Darfur);1374 Reino Tunjur (Darfur)
Abomei 1.99 7.19|1350 Chefias do planalto de Abomé;1362 Chefias do planalto de Abomé;1374 Chefias do planalto de Abomé
Edimburgo -3.19 55.95|1350 Reino da Esc;1362 Reino da Esc;1374 Reino da Esc
Londres -0.13 51.5|1350 Reino da Ing;1362 Reino da Ing;1374 Reino da Ing
Vercelli 8.42 45.32|1350 Ducado de Sab;1362 Ducado de Sab;1374 Ducado de Sab
Heidelberg 8.69 49.41|1350 Eleitorado do Pal;1362 Eleitorado do Pal;1374 Eleitorado do Pal
Donauwörth 10.78 48.72|1350 Cidade Livre de Don;1362 Cidade Livre de Don;1374 Cidade Livre de Don
Asirgarh 76.29 21.47|1350 Sultanato de Kha;1362 Sultanato de Kha;1374 Sultanato de Kha
Agartala 91.28 23.83|1350 Reino de Trip;1362 Reino de Trip;1374 Reino de Trip
Shigatse 88.88 29.27|1350 Tibete;1362 Tibete;1374 Tibete
Shenyang 123.43 41.8|1350 Dinastia Ming;1362 Dinastia Ming;1374 Dinastia Ming
Tainan 120.2 23.0|1350 Povos indígenas de T/Povos aborígenes;1362 Povos indígenas de T/Povos aborígenes;1374 Povos indígenas de T/Povos aborígenes
Benguela 13.4 -12.58|1350 Povos bantos;1362 Povos bantos;1374 Povos bantos
Arguim -16.45 20.6|1350 Arguim (P;1362 Arguim (P;1374 Arguim (P
Yeniseysk 92.17 58.45|1350 Povos da Sibéria (evenques, iacutos, sam;1362 Povos da Sibéria (evenques, iacutos, sam;1374 Povos da Sibéria (evenques, iacutos, sam
Annapolis_Royal -65.4 44.75|1350 Mi'kma'ki (mi'kmaq);1362 Mi'kma'ki (mi'kmaq);1374 Mi'kma'ki (mi'kmaq)
Port_Royal_Acádia -65.5 44.75|1350 Mi'kma'ki (mi'kmaq);1362 Mi'kma'ki (mi'kmaq);1374 Mi'kma'ki (mi'kmaq)
Port_Royal -65.5 44.75|1350 Mi'kma'ki (mi'kmaq);1362 Mi'kma'ki (mi'kmaq);1374 Mi'kma'ki (mi'kmaq)
Georgetown -58.16 6.81|1350 Povos indígenas;1362 Povos indígenas;1374 Povos indígenas
Fushun 123.92 41.87|1350 Dinastia Ming;1362 Dinastia Ming;1374 Dinastia Ming
Bone 120.25 -4.54|1350 Reino de Bone;1362 Reino de Bone;1374 Reino de Bone
Frankenthal 8.35 49.53|1350 Eleitorado do Pal;1362 Eleitorado do Pal;1374 Eleitorado do Pal
Amberg 11.86 49.44|1350 Eleitorado do Palatinado;1362 Eleitorado do Palatinado;1374 Eleitorado do Palatinado
Mogúncia 8.27 50.0|1350 Eleitorado de Mog;1362 Eleitorado de Mog;1374 Eleitorado de Mog
Würzburg 9.93 49.79|1350 Principado-Bispado de W;1362 Principado-Bispado de W;1374 Principado-Bispado de W
Magdeburgo 11.63 52.13|1350 Arcebispado de Mag;1362 Arcebispado de Mag;1374 Arcebispado de Mag
Wismar 11.46 53.89|1350 Ducado de Meck;1362 Ducado de Meck;1374 Ducado de Meck
Güstrow 12.18 53.8|1350 Ducado de Meck;1362 Ducado de Meck;1374 Ducado de Meck
Bremervörde 9.14 53.48|1350 Príncipe-Arc;1362 Príncipe-Arc;1374 Príncipe-Arc
Aarhus 10.15 56.16|1350 Dinamarca-N;1362 Dinamarca-N;1374 Dinamarca-N
La_Rochelle -1.15 46.16|1350 Reino da França;1362 Reino da França;1374 Reino da França
Tsaparang 79.67 31.48|1350 Reino de Guge;1362 Reino de Guge;1374 Reino de Guge
Kaiyuan 124.04 42.54|1350 Dinastia Ming;1362 Dinastia Ming;1374 Dinastia Ming
Jinzhou 121.13 41.1|1350 Dinastia Ming;1362 Dinastia Ming;1374 Dinastia Ming
Keelung 121.74 25.13|1350 Povos indígenas de T/Povos aborígenes;1362 Povos indígenas de T/Povos aborígenes;1374 Povos indígenas de T/Povos aborígenes
Ilha_de_Moçambique 40.72 -15.03|1350 *;1362 *;1374 *
Plymouth_MA -70.67 41.96|1350 Povos algonquinos do litoral (powhatans,;1362 Povos algonquinos do litoral (powhatans,;1374 Povos algonquinos do litoral (powhatans,
Boston -71.06 42.36|1350 Povos algonquinos do litoral (powhatans,;1362 Povos algonquinos do litoral (powhatans,;1374 Povos algonquinos do litoral (powhatans,
Nova_Amsterdã -73.98 40.75|1350 Lenapes;1362 Lenapes;1374 Lenapes
Yakutsk 129.73 62.03|1350 Povos da Sibéria (evenques, iacutos, sam;1362 Povos da Sibéria (evenques, iacutos, sam;1374 Povos da Sibéria (evenques, iacutos, sam
Landau 8.12 49.2|1350 Cidade Livre de Land;1362 Cidade Livre de Land;1374 Cidade Livre de Land
Quilengues 14.08 -14.08|1350 Povos bantos;1362 Povos bantos;1374 Povos bantos
Caconda 15.06 -13.74|1350 Povos bantos;1362 Povos bantos;1374 Povos bantos
Colmar 7.36 48.08|1350 Alsácia (bispado de Estrasburgo, Décapol;1362 Alsácia (bispado de Estrasburgo, Décapol;1374 Alsácia (bispado de Estrasburgo, Décapol
Philippsburg 8.45 49.23|1350 Principado-Bispado de Esp;1362 Principado-Bispado de Esp;1374 Principado-Bispado de Esp
Tobago -60.7 11.23|1350 Tobago (caribes);1362 Tobago (caribes);1374 Tobago (caribes)
Erfurt 11.03 50.98|1350 Cidade de E;1362 Cidade de E;1374 Cidade de E
Mannheim 8.47 49.49|1350 Eleitorado do Palatinado;1362 Eleitorado do Palatinado;1374 Eleitorado do Palatinado
Saarbrücken 7.0 49.24|1350 Condados de Nassau;1362 Condados de Nassau;1374 Condados de Nassau
Nova_York -73.95 40.72|1350 Lenapes;1362 Lenapes;1374 Lenapes
Braunau 13.04 48.26|1350 Ducado da Baviera;1362 Ducado da Baviera;1374 Ducado da Baviera
Montreal_ -73.6 45.5|1350 Caçadores-coletores da floresta subártic;1362 Caçadores-coletores da floresta subártic;1374 Caçadores-coletores da floresta subártic
Frankfurt 8.68 50.11|1350 Cidade Livre;1362 Cidade Livre;1374 Cidade Livre
Urumqi 87.6 43.8|1350 Oirates (dörbetes, torgutes, khoshut e z;1362 Oirates (dörbetes, torgutes, khoshut e z;1374 Oirates (dörbetes, torgutes, khoshut e z
Montreal -73.57 45.5|1350 Caçadores-coletores da floresta subártic;1362 Caçadores-coletores da floresta subártic;1374 Caçadores-coletores da floresta subártic
Pointe-à-Pitre -61.53 16.24|1350 Caribes;1362 Caribes;1374 Caribes
Kinmen 118.37 24.45|1350 Dinastia Ming;1362 Dinastia Ming;1374 Dinastia Ming
Hong_Kong 114.15 22.35|1350 Dinastia Ming;1362 Dinastia Ming;1374 Dinastia Ming
Palembang 104.75 -2.98|1350 Reino de Palembang;1362 Reino de Palembang;1374 Reino de Palembang
Guastalla 10.65 44.92|1350 Condado de Gua;1362 Condado de Gua;1374 Condado de Gua
Halberstadt 11.05 51.9|1350 Principado-Bispado de Halb;1362 Principado-Bispado de Halb;1374 Principado-Bispado de Halb
Dege 98.58 31.81|1350 Kham;1362 Kham;1374 Kham
Guiyang 106.7 26.6|1350 Dinastia Ming;1362 Dinastia Ming;1374 Dinastia Ming
Guilin 110.28 25.28|1350 Dinastia Ming;1362 Dinastia Ming;1374 Dinastia Ming
Zhoushan 122.1 30.05|1350 Dinastia Ming;1362 Dinastia Ming;1374 Dinastia Ming
Xiamen_45 118.1 24.5|1350 Dinastia Ming;1362 Dinastia Ming;1374 Dinastia Ming
Santa_Cruz_45 -64.75 17.73|1350 None;1362 None;1374 None
Xiamen 118.1 24.47|1350 Dinastia Ming;1362 Dinastia Ming;1374 Dinastia Ming
Santa_Cruz -64.75 17.73|1350 None;1362 None;1374 None
Bremen_Stade 9.47 53.6|1350 Príncipe-Arcebispado d;1362 Príncipe-Arcebispado d;1374 Príncipe-Arcebispado d
Nizhnekolymsk 160.9 68.5|1350 Povos da Sibéria (even;1362 Povos da Sibéria (even;1374 Povos da Sibéria (even
Xining 101.77 36.62|1350 Dinastia Ming;1362 Dinastia Ming;1374 Dinastia Ming
Castries -60.99 14.01|1350 Caribes;1362 Caribes;1374 Caribes
Richmond -77.44 37.54|1350 Povos algonquinos do l;1362 Povos algonquinos do l;1374 Povos algonquinos do l
Aberdeen -2.15 57.15|1350 Reino da Esc;1362 Reino da Esc;1374 Reino da Esc
Orange 4.81 44.14|1350 Principado de Or;1362 Principado de Or;1374 Principado de Or
Copenhague_45 12.53 55.67|1350 Dinamarca-N;1362 Dinamarca-N;1374 Dinamarca-N
Trondheim 10.4 63.4|1350 Dinamarca-N;1362 Dinamarca-N;1374 Dinamarca-N
Chita 113.5 52.05|1350 Transba;1362 Transba;1374 Transba
Ha_Tinh 105.88 18.34|1350 Đại Việt (d;1362 Đại Việt (d;1374 Đại Việt (d
Cidade_do_Cabo 18.45 -33.95|1350 Povos cois;1362 Povos cois;1374 Povos cois
Paramaribo -55.2 5.82|1350 Povos da Gui;1362 Povos da Gui;1374 Povos da Gui
Erie_PA -80.08 42.1|1350 Eries;1362 Eries;1374 Eries
Nerchinsk 116.55 51.98|1350 Transbai;1362 Transbai;1374 Transbai
Caiena -52.33 4.92|1350 Povos da Gui;1362 Povos da Gui;1374 Povos da Gui
Perth -3.43 56.4|1350 Reino da Esc;1362 Reino da Esc;1374 Reino da Esc
Saint-Louis -16.5 16.03|1350 Povos e che;1362 Povos e che;1374 Povos e che
Heraclião 25.13 35.33|1350 República de V;1362 República de V;1374 República de V
Dinant 4.92 50.255|1350 Principado-Bispado de L;1362 Principado-Bispado de L;1374 Principado-Bispado de L
Estrasburgo 7.75 48.58|1350 Cidade Livre;1362 Cidade Livre;1374 Cidade Livre
Zweibrücken 7.36 49.25|1350 Ducado do Pal;1362 Ducado do Pal;1374 Ducado do Pal
Halle 11.97 51.48|1350 Arcebispado;1362 Arcebispado;1374 Arcebispado
Brunsvique 10.52 52.27|1350 Cidade de B;1362 Cidade de B;1374 Cidade de B
Oldenburg 8.21 53.14|1350 Condado de Old;1362 Condado de Old;1374 Condado de Old
Khotyn 26.49 48.51|1350 Principado da Mol;1362 Principado da Mol;1374 Principado da Mol
Hualien 121.55 23.98|1350 Povos indígenas de T;1362 Povos indígenas de T;1374 Povos indígenas de T
Guam 144.79 13.45|1350 Guam (c;1362 Guam (c;1374 Guam (c
Filadélfia -75.17 39.98|1350 Lenapes;1362 Lenapes;1374 Lenapes
Cafayate -65.98 -26.07|1350 Vales;1362 Vales;1374 Vales
Ayawaso -0.28 5.68|1350 Reino de Acra;1362 Reino de Acra;1374 Reino de Acra
Bulawayo 28.58 -20.15|1350 Reino de Butua;1362 Reino de Butua;1374 Reino de Butua
Dubrovnik 18.1 42.65|1350 República de Rag;1362 República de Rag;1374 República de Rag
Iași 27.59 47.16|1350 Principado da Mol;1362 Principado da Mol;1374 Principado da Mol
Abakan 91.4 53.7|1350 Quirguizes;1362 Quirguizes;1374 Quirguizes
Saigon 106.7 10.78|1350 Reino do Camb;1362 Reino do Camb;1374 Reino do Camb
Havana -82.38 23.13|1350 Cuba/Capitania;1362 Cuba/Capitania;1374 Cuba/Capitania
Hotin 26.49 48.51|1350 Principado da Moldávia;1362 Principado da Moldávia;1374 Principado da Moldávia
Petropavlovsk-Kamchatski 158.65 53.02|1350 Itelmenes;1362 Itelmenes;1374 Itelmenes
Bencoolen 102.26 -3.8|1350 Sumatra;1362 Sumatra;1374 Sumatra
Lexington -84.5 38.04|1350 Vale do Ohio;1362 Vale do Ohio;1374 Vale do Ohio
Columbus -83.0 39.96|1350 Vale do Ohio;1362 Vale do Ohio;1374 Vale do Ohio
Barcelonnette 6.65 44.39|1350 Ducado de Sab;1362 Ducado de Sab;1374 Ducado de Sab
Liège 5.57 50.64|1350 Principado-Bispado de Liège;1362 Principado-Bispado de Liège;1374 Principado-Bispado de Liège
Celle 10.08 52.62|1350 Principado de Lun;1362 Principado de Lun;1374 Principado de Lun
Quedlinburg 11.15 51.79|1350 Estados men;1362 Estados men;1374 Estados men
Nordhausen 10.79 51.5|1350 Estados men;1362 Estados men;1374 Estados men
Paramushir 155.8 50.35|1350 Ainus;1362 Ainus;1374 Ainus
Simushir 152.0 47.0|1350 Ainus;1362 Ainus;1374 Ainus
Kunashir 145.9 44.15|1350 Ainus;1362 Ainus;1374 Ainus
Kythira 23.0 36.2|1350 República de Ven;1362 República de Ven;1374 República de Ven
Nassau -77.35 25.06|1350 Bahamas;1362 Bahamas;1374 Bahamas
Ha_Tien 104.49 10.38|1350 Reino do Cam;1362 Reino do Cam;1374 Reino do Cam
Champasak 105.87 14.89|1350 Reino de Lan;1362 Reino de Lan;1374 Reino de Lan
Anadyr 177.0 64.8|1350 Chukotka;1362 Chukotka;1374 Chukotka
Barnaul 83.77 53.35|1350 Altai;1362 Altai;1374 Altai
Iqaluit -68.52 63.75|1350 Inuítes;1362 Inuítes;1374 Inuítes
Kuujjuaq -68.4 58.1|1350 Innus;1362 Innus;1374 Innus
Hanau 8.92 50.13|1350 Condado de Han;1362 Condado de Han;1374 Condado de Han
Craiova 23.8 44.32|1350 Principado da Val;1362 Principado da Val;1374 Principado da Val
Trivandrum 76.94 8.52|1350 Reino de Ven;1362 Reino de Ven;1374 Reino de Ven
Bhawanipatna 83.16 19.91|1350 Reino de Kal;1362 Reino de Kal;1374 Reino de Kal
Vĩnh_Long 105.97 10.25|1350 Reino do Cam;1362 Reino do Cam;1374 Reino do Cam
Cần_Thơ 105.78 10.04|1350 Reino do Cam;1362 Reino do Cam;1374 Reino do Cam
Allada 2.15 6.66|1350 Reino de All;1362 Reino de All;1374 Reino de All
Labé -12.28 11.32|1350 Povos;1362 Povos;1374 Povos
Riad 46.72 24.63|1350 Tribos;1362 Tribos;1374 Tribos
Natchez -91.4 31.56|1350 Natchez;1362 Natchez;1374 Natchez
Vila_Boa_de_Goiás -50.14 -15.93|1350 Povos;1362 Povos;1374 Povos
Nuuk -51.74 64.18|1350 Groenlândia (in;1362 Groenlândia (in;1374 Groenlândia (in
Swellendam 20.44 -34.02|1350 Povos coi;1362 Povos coi;1374 Povos coi
Bakhchysarai 33.86 44.75|1350 Canato da Crim;1362 Canato da Crim;1374 Canato da Crim
Kottayam 76.52 9.59|1350 Principados do c;1362 Principados do c;1374 Principados do c
Ras_al-Khaimah 55.96 25.78|1350 Xeicados;1362 Xeicados;1374 Xeicados
Kyebi -0.55 6.17|1350 Estados ak;1362 Estados ak;1374 Estados ak
Rio_Grande -52.1 -32.03|1350 Povos/Charrua/Minuano;1362 Povos/Charrua/Minuano;1374 Povos/Charrua/Minuano
Nioro -9.59 15.23|1350 Povos/Tribos;1362 Povos/Tribos;1374 Povos/Tribos
Porto_Alegre -51.23 -30.03|1350 Povos;1362 Povos;1374 Povos
Syracuse -76.15 43.05|1350 Confederação Haud;1362 Confederação Haud;1374 Confederação Haud
Echota -84.2 35.5|1350 Nação Cher;1362 Nação Cher;1374 Nação Cher
Victoria_SC 55.45 -4.62|1350 */-;1362 */-;1374 */-
Port_Stanley -59.79 -51.52|1350 */-/Ilhas Mal;1362 */-/Ilhas Mal;1374 */-/Ilhas Mal
Veneza 12.33 45.44|1350 República de Ven;1362 República de Ven;1374 República de Ven
Roma 12.48 41.89|1350 Estados Papais;1362 Estados Papais;1374 Estados Papais
Salzburgo 13.04 47.8|1350 Principado-Arce;1362 Principado-Arce;1374 Principado-Arce
Nuremberg 11.08 49.45|1350 Cidade Livre Imperial de Nur;1362 Cidade Livre Imperial de Nur;1374 Cidade Livre Imperial de Nur
Hamburgo 10.0 53.55|1350 Cidade Livre;1362 Cidade Livre;1374 Cidade Livre
Douglas -4.48 54.15|1350 Senhorio de Man;1362 Senhorio de Man;1374 Senhorio de Man
Melitopol 35.37 46.85|1350 Canato da Cri;1362 Canato da Cri;1374 Canato da Cri
Leh 77.58 34.16|1350 Reino de Lad;1362 Reino de Lad;1374 Reino de Lad
Bhuj 69.67 23.25|1350 Reino de Kut;1362 Reino de Kut;1374 Reino de Kut
Ranchi 85.33 23.36|1350 Chefias;1362 Chefias;1374 Chefias
Jabalpur 79.95 23.17|1350 Reino de Gar;1362 Reino de Gar;1374 Reino de Gar
Jagdalpur 82.02 19.08|1350 Reino de Bas;1362 Reino de Bas;1374 Reino de Bas
Jumla 82.18 29.27|1350 Reinos Bai;1362 Reinos Bai;1374 Reinos Bai
Almora 79.66 29.6|1350 Reino de Kum;1362 Reino de Kum;1374 Reino de Kum
Imphal 93.94 24.81|1350 Reino de Man;1362 Reino de Man;1374 Reino de Man
Bangcoc 100.5 13.75|1350 Reino de Ayu;1362 Reino de Ayu;1374 Reino de Ayu
Patani 101.27 6.87|1350 Reino de Ayu/Sultanato de Pat;1362 Reino de Ayu/Sultanato de Pat;1374 Reino de Ayu/Sultanato de Pat
Phnom_Penh 104.92 11.56|1350 Reino do Cam;1362 Reino do Cam;1374 Reino do Cam
Penang 100.33 5.41|1350 Kedah;1362 Kedah;1374 Kedah
Banyuwangi 114.37 -8.22|1350 Reino de Bla;1362 Reino de Bla;1374 Reino de Bla
Naha 127.68 26.21|1350 Reino de Ry/Reino das Ry/Ryukyu;1362 Reino de Ry/Reino das Ry/Ryukyu;1374 Reino de Ry/Reino das Ry/Ryukyu
Murzuq 13.92 25.92|1350 Fezzan;1362 Fezzan;1374 Fezzan
Kilwa 39.51 -8.96|1350 Sultanato de Kil;1362 Sultanato de Kil;1374 Sultanato de Kil
Oió 3.93 7.85|1350 Império de Oió;1362 Império de Oió;1374 Império de Oió
Kano 8.52 12.0|1350 Estados hau;1362 Estados hau;1374 Estados hau
Graaff-Reinet 24.53 -32.25|1350 Povos/Khoi/San;1362 Povos/Khoi/San;1374 Povos/Khoi/San
Chattanooga -85.31 35.05|1350 Reserva/Nação Che;1362 Reserva/Nação Che;1374 Reserva/Nação Che
San_Francisco -122.42 37.77|1350 */-;1362 */-;1374 */-
San_Diego -117.16 32.72|1350 */-;1362 */-;1374 */-
Kingston -76.79 17.97|1350 Jamaica/Índias Ocid;1362 Jamaica/Índias Ocid;1374 Jamaica/Índias Ocid
Sydney 151.21 -33.87|1350 Povos;1362 Povos;1374 Povos
Alice_Springs 133.88 -23.7|1350 Arrernte;1362 Arrernte;1374 Arrernte
Auckland 174.76 -36.85|1350 Nova Zel;1362 Nova Zel;1374 Nova Zel
Honolulu -157.86 21.31|1350 Reino/Reinos/Ilhas Hav;1362 Reino/Reinos/Ilhas Hav;1374 Reino/Reinos/Ilhas Hav
Papeete -149.57 -17.54|1350 Taiti/Reino/Povos;1362 Taiti/Reino/Povos;1374 Taiti/Reino/Povos'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in re.split(r';(?! )',r):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q in('-','*None') if x in('*','-') else q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
