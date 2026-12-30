"""Prova do bloco 1325-1349: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades59.py [b59-formas.json]"""
import json,re,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b59-formas.json')); S=[s for s in S if s['y0']<=1885]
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
T='''Paris 2.35 48.86|1325 Reino da Fra;1349 Reino da Fra
Bordeaux -.58 44.84|1325 Guiena;1349 Guiena
Bergerac .48 44.85|1344 Reino da Fra;1345 Guiena
Calais 1.86 50.95|1325 Reino da Fra;1346 Reino da Fra;1347 Pale de Cal
Abbeville 1.83 50.1|1325 Ponthieu;1336 Ponthieu;1337 Reino da Fra
Évreux 1.15 49.02|1348 Reino da Fra;1349 Normandia (Car
Dijon 5.04 47.32|1329 Ducado da Borg;1330 Borgonha, Art;1349 Borgonha, Art
Arras 2.78 50.29|1328 Artois (M;1329 Artois e;1330 Borgonha, Art
Dole 5.49 47.1|1328 Franco-Con;1330 Borgonha, Art
Gante 3.72 51.05|1337 Condado de Flandres;1338 Flandres (Gante;1344 Flandres (Gante;1346 Condado de Flandres (Luís de
Rennes -1.68 48.11|1340 Ducado da Bre;1341 Bretanha (dis
Grenoble 5.72 45.19|1332 Delfinado (Gui;1333 Delfinado (Hum;1349 Delfinado (her
Perpignan 2.9 42.7|1325 Reino de Maiorca;1343 Reino de Maiorca;1344 Coroa de Ara
Palma 2.98 39.6|1342 Reino de Maiorca;1343 Coroa de Ara
Montpellier 3.88 43.61|1348 Reino de Maiorca;1349 Reino da Fra
Avinhão 4.81 43.95|1347 Condado da Pro
Luxemburgo 6.13 49.61|1345 Condado de Luxemburgo (Jo;1346 Condado de Luxemburgo (Car
Wrocław 17.03 51.1|1326 Ducados da Sil;1327 Reino da Boêmia
Legnica 16.16 51.2|1328 Ducados da Sil;1329 Reino da Boêmia
Innsbruck 11.39 47.27|1334 Tirol, Car;1335 Condado do Tirol (Margarida e J;1341 Condado do Tirol (Margarida e os
Klagenfurt 14.3 46.63|1334 Tirol, Car;1335 Terras dos Habsburgo (Alberto II e;1339 Terras dos Habsburgo (Alberto II)
Viena 16.37 48.21|1329 Terras dos Habsburgo (Fred;1330 Terras dos Habsburgo (Alberto II e;1349 Terras dos Habsburgo (Alberto II)
Lucerna 8.2 47.03|1331 Terras dos Hab;1332 Antiga Conf
Munique 11.57 48.14|1339 Alta Baviera (Luís IV);1341 Ducado da Baviera (Luís IV);1348 Ducado da Baviera (fil;1349 Alta Baviera (Luís V
Landshut 12.15 48.54|1339 Baixa Bav;1341 Ducado da Baviera (Luís IV);1349 Ducado da Baviera (Est
Heidelberg 8.7 49.4|1328 Alta Baviera
Tallinn 24.75 59.4|1345 Estônia (Din
Lund 13.19 55.7|1331 Reino da Dinamarca;1332 Reino da Suécia
Copenhague 12.4 55.68|1331 Reino da Dinamarca;1332 Dinamarca (con;1339 Dinamarca (con;1340 Reino da Dinamarca
Edimburgo -3.2 55.93|1333 Reino da Esc;1334 Sul da Esc;1340 Sul da Esc;1341 Reino da Esc
Bolonha 11.34 44.49|1326 Comuna de Bol;1327 Estados Papais;1334 Comuna de Bol;1337 Senhorio de Bol;1349 Senhorio de Bol
Milão 9.19 45.46|1325 Senhorio de Milão;1349 Senhorio de Milão
Bréscia 10.22 45.54|1331 Comuna de Bré;1332 Senhorio de Ver;1337 Senhorio de Milão
Parma 10.33 44.8|1330 Estados Papais;1331 Parma, Mó;1333 Senhorio de Parma (R;1335 Senhorio de Ver;1341 Senhorio de Parma (da;1346 Senhorio de Milão
Pádua 11.88 45.41|1327 Senhorio de Pádua;1328 Senhorio de Ver;1336 Senhorio de Ver;1337 Senhorio de Pádua
Treviso 12.25 45.67|1328 Senhorio de Tre;1329 Senhorio de Ver;1339 República de Ven
Lucca 10.5 43.84|1327 Senhorio de Lucca (Cas;1328 Senhorio de Lucca (Spi;1335 Senhorio de Ver;1341 República de Flo;1342 República de Pisa
Arezzo 11.88 43.46|1336 Senhorio de Are;1337 República de Flo;1343 Comuna de Are
Nápoles 14.25 40.85|1342 Reino de Nápoles (Ro;1343 Reino de Nápoles (Jo;1347 Reino de Nápoles (dis
Palermo 13.36 38.12|1336 Reino da Sicília (Fre;1337 Reino da Sicília (Pe;1342 Reino da Sicília (Lu
Algeciras -5.46 36.13|1328 Emirado de Gra;1329 Sultanato Mer;1343 Sultanato Mer;1344 Coroa de Cas
Zadar 15.23 44.12|1344 República de Ven;1346 República de Ven
Mostar 17.81 43.34|1325 Reino da Sér;1326 Banato da Bós
Skopje 21.43 42.0|1345 Reino da Sér;1346 Império Sér
Ohrid 20.8 41.12|1333 Império Biz;1334 Reino da Sér
Serres 23.55 41.09|1344 Império Biz;1345 Reino da Sér
Lárissa 22.42 39.64|1332 Tessália (Gab;1333 Império Biz;1348 Império Sér
Ioannina 20.85 39.66|1336 Despotado do Ép;1337 Império Biz;1348 Império Sér
Tarnovo 25.63 43.08|1329 Império Búlgaro (Mig;1330 Império Búlgaro (João Est;1331 Império Búlgaro (João Ale
Plovdiv 24.75 42.15|1343 Império Biz;1344 Império Búl
Bursa 29.06 40.18|1325 Império Biz;1326 Império Oto
Niceia 29.72 40.43|1330 Império Biz;1331 Império Oto
Nicomédia 29.92 40.77|1336 Império Biz;1337 Império Oto
Sivas 37.02 39.75|1335 Ilcanato;1336 Sultanato de Ere
Lviv 24.03 49.84|1339 Galícia e Vol;1340 Galícia (Dm;1348 Galícia (Dm;1349 Reino da Pol
Volodymyr 24.32 50.85|1339 Galícia e Vol;1340 Grão-Ducado da Lit
Włocławek 19.07 52.65|1331 Reino da Pol;1332 Estado da Ordem;1342 Estado da Ordem;1343 Reino da Pol
Tabriz 46.29 38.08|1335 Ilcanato;1336 Sultanato Jal;1338 Emirado dos Cho
Bagdá 44.39 33.34|1335 Ilcanato;1336 Sultanato Jal;1349 Sultanato Jal
Shiraz 52.53 29.61|1335 Ilcanato;1336 Fars (Inj;1343 Fars e Isf
Samarcanda 66.97 39.65|1346 Canato de Cha;1347 Ulus Cha
Délhi 77.2 28.6|1325 Sultanato de Dél;1349 Sultanato de Dél
Madurai 78.12 9.92|1334 Sultanato de Dél;1335 Sultanato de Mad
Warangal 79.6 17.97|1335 Sultanato de Dél;1336 Naiaques
Daulatabad 75.21 19.94|1346 Sultanato de Dél;1347 Sultanato Bah
Halebidu 75.99 13.2|1342 Reino Hoy;1343 Império de Vij
Srinagar 74.8 34.09|1338 Reino da Cax;1339 Sultanato da Cax
Kandy 80.64 7.29|1340 Reino de Kur;1341 Reino de Gam
Quioto 135.77 35.0|1332 Xogunato Kam;1333 Japão (Res;1336 Xogunato Ash
Pequim 116.4 39.9|1325 Império Yuan;1349 Império Yuan
Tlemcen -1.32 34.88|1336 Reino Zian;1337 Sultanato Mer;1347 Sultanato Mer;1348 Reino Zian
Túnis 10.05 36.75|1346 Reino Haf;1347 Sultanato Mer;1348 Sultanato Mer;1349 Reino Haf
Harar 42.12 9.31|1331 Sultanato de Ifat;1332 Sultanato de Ifat (tri
Cairo 31.24 30.04|1325 Sultanato Mam;1349 Sultanato Mam
Płock 19.7 52.55|1325 Ducado da Mas;1349 Ducado da Mas
Lausana_Moudon 6.8 46.67|1325 Baronia de Vaud;1337 Baronia de Vaud;1349 Baronia de Vaud
Bruxelas 4.35 50.85|1325 Ducado de Brabante (Jo;1337 Ducado de Brabante (Jo;1349 Ducado de Brabante (Jo
Berlim 13.4 52.52|1325 Marca de Brandemburgo (Wit;1337 Marca de Brandemburgo (Wit;1349 Marca de Brandemburgo (Wit
Świdnica 16.49 50.84|1325 Ducado de Świd;1337 Ducado de Świd;1349 Ducado de Świd
Freiburg 7.85 48.0|1325 Condado de Fre;1337 Condado de Fre;1349 Condado de Fre
Zurique 8.65 47.4|1325 Cidade Livre;1337 Cidade Livre;1349 Cidade Livre
Lüneburg 10.41 53.25|1325 Principado de Lün;1337 Principado de Lün;1349 Principado de Lün
Schwerin 11.41 53.63|1325 Condado de Schw;1337 Condado de Schw;1349 Condado de Schw
Arnsberg 8.08 51.4|1325 Condado de Arn;1337 Condado de Arn;1349 Condado de Arn
Estocolmo 17.9 59.4|1325 Reino da Suécia (Mag;1337 Reino da Suécia (Mag;1349 Reino da Suécia (Mag
Bergen 5.33 60.39|1325 Reino da Noruega (Mag;1337 Reino da Noruega (Mag;1349 Reino da Noruega (Mag
Visby 18.3 57.63|1325 Reino da Suécia;1337 Reino da Suécia;1349 Reino da Suécia
Gênova 8.93 44.41|1325 República de Gên;1337 República de Gên;1349 República de Gên
Pavia 9.16 45.19|1325 Pavia;1337 Pavia;1349 Pavia
Forlì 12.04 44.22|1325 Forlì;1337 Forlì;1349 Forlì
Viterbo 12.11 42.42|1325 Viterbo e;1337 Viterbo e;1349 Viterbo e
Volterra 10.86 43.4|1325 Comuna de Vol;1337 Comuna de Vol;1349 Comuna de Vol
Trieste 13.77 45.65|1325 Comuna de Tri;1337 Comuna de Tri;1349 Comuna de Tri
Barcelona 2.17 41.39|1325 Coroa de Ara;1337 Coroa de Ara;1349 Coroa de Ara
Sevilha -5.98 37.39|1325 Coroa de Cas;1337 Coroa de Cas;1349 Coroa de Cas
Ronda -5.17 36.74|1325 Sultanato Mer;1337 Sultanato Mer;1349 Sultanato Mer
Vidin 22.87 43.99|1325 Império Búl;1337 Império Búl;1349 Império Búl
Belgrado_Kragujevac 20.92 44.01|1325 Império Sér;1337 Império Sér;1349 Império Sér
Durrës 19.45 41.32|1325 Durazzo;1337 Durazzo;1349 Durazzo
Vlorë 19.49 40.47|1325 Império Sér;1337 Império Sér;1349 Império Sér
Edirne 26.55 41.68|1325 Império Biz;1337 Império Biz;1349 Império Biz
Sarajevo 18.41 43.86|1325 Banato da Bós;1337 Banato da Bós;1349 Banato da Bós
Bucareste 26.1 44.43|1325 Principado da Val;1337 Principado da Val;1349 Principado da Val
Suceava 26.25 47.65|1325 Moldávia (mar;1337 Moldávia (mar;1349 Moldávia (mar
Kiev 30.52 50.45|1325 Principado de Kie;1337 Principado de Kie;1349 Principado de Kie
Chernihiv 31.29 51.5|1325 Chernigov;1337 Chernigov;1349 Chernigov
Briansk 34.36 53.24|1325 Principado de Bri;1337 Principado de Bri;1349 Principado de Bri
Moscou 37.62 55.75|1325 Grão-Principado de Mos;1337 Grão-Principado de Mos;1349 Grão-Principado de Mos
Sarai 47.0 47.2|1325 Horda de Ouro;1337 Horda de Ouro;1349 Horda de Ouro
Azov 39.42 47.11|1325 Horda de Ouro;1337 Horda de Ouro;1349 Horda de Ouro
Urgench 59.14 42.33|1325 Horda de Ouro;1337 Horda de Ouro;1349 Horda de Ouro
Constantinopla 28.95 41.02|1325 Império Biz;1337 Império Biz;1349 Império Biz
Ancara 32.86 39.93|1325 Sultanato de Ere;1337 Sultanato de Ere;1349 Sultanato de Ere
Sis_Kozan 35.81 37.45|1325 Reino Armênio;1337 Reino Armênio;1349 Reino Armênio
Kerman 57.08 30.28|1325 Yazd e;1337 Yazd e;1349 Yazd e
Gorgan 54.43 36.84|1325 Khorasan;1337 Khorasan;1349 Khorasan
Sonargaon_Daca 90.4 23.75|1325 Bengala ori;1337 Bengala ori;1349 Bengala ori
Pandua_Gaur 88.13 24.95|1325 Bengala oci;1337 Bengala oci;1349 Bengala oci
Kanchipuram 79.7 12.83|1325 Tondaim;1337 Tondaim;1349 Tondaim
Thatta 67.92 24.75|1325 Sind (din;1337 Sind (din;1349 Sind (din
Ayutthaya_Suphan 100.12 14.47|1325 Reino de Sup;1337 Reino de Sup;1349 Reino de Sup
Lopburi 100.65 14.8|1325 Reino de Lav;1337 Reino de Lav;1349 Reino de Lav
Pinya_Ava 96.0 21.75|1325 Reino de Pin;1337 Reino de Pin;1349 Reino de Pin
Monywa 95.14 22.11|1325 Reino de Sag;1337 Reino de Sag;1349 Reino de Sag
Xian 108.94 34.27|1325 Império Yuan;1337 Império Yuan;1349 Império Yuan
Lhasa 91.1 29.65|1325 Tibete (Sak;1337 Tibete (Sak;1349 Tibete (Sak
Kaesong 126.55 37.97|1325 Reino de Goryeo;1337 Reino de Goryeo;1349 Reino de Goryeo
Hamhung 127.54 39.92|1325 Império Yuan;1337 Império Yuan;1349 Império Yuan
Fez -5.0 34.03|1325 Sultanato Mer;1337 Sultanato Mer;1349 Sultanato Mer
Trípoli 13.18 32.85|1325 Trípoli (Banu Th;1337 Trípoli (Banu Th;1349 Trípoli (Banu Th
Dongola 30.48 19.17|1325 Makúria;1337 Makúria;1349 Makúria
Timbuctu -3.0 16.77|1325 Império do Mali;1337 Império do Mali;1349 Império do Mali
Tenochtitlan -99.13 19.43|1325 *;1337 *;1349 *
Kunming 102.71 25.04|1325 Império Yuan;1337 Império Yuan;1349 Império Yuan
Brest -4.49 48.39|1325 Brest (Ing;1337 Brest (Ing;1349 Brest (Ing
Besançon_Dole 5.49 47.1|1325 Artois e;1337 Artois e;1349 Artois e
Arnhem 5.91 51.98|1325 Ducado de Gueldres;1337 Ducado de Gueldres;1349 Ducado de Gueldres
Jülich 6.36 50.92|1325 Ducado de Jül;1337 Ducado de Jül;1349 Ducado de Jül
Praga 14.42 50.09|1325 Reino da Boêmia;1337 Reino da Boêmia;1349 Reino da Boêmia
Brno 16.61 49.2|1325 Margraviato da Mor;1337 Margraviato da Mor;1349 Margraviato da Mor
Graz 15.44 47.07|1325 Terras dos Hab;1337 Terras dos Hab;1349 Terras dos Hab
Erfurt_Gota 10.71 50.95|1325 Turíngia e;1337 Turíngia e;1349 Turíngia e
Meissen 13.47 51.16|1325 Turíngia e;1337 Turíngia e;1349 Turíngia e
Malmö 13.0 55.6|1325 Castelos;1337 Castelos;1349 Castelos
Lochmaben -3.44 55.13|1325 Reino da Ing;1337 Reino da Ing;1349 Reino da Ing
Verona 11.0 45.44|1325 Senhorio de Ver;1337 Senhorio de Ver;1349 Senhorio de Ver
Belluno 12.21 46.14|1325 Terras dos Hab;1337 Terras dos Hab;1349 Terras dos Hab
Pisa 10.4 43.72|1325 República de Pisa;1337 República de Pisa;1349 República de Pisa
Siena 11.33 43.32|1325 República de Siena;1337 República de Siena;1349 República de Siena
Perugia 12.39 43.11|1325 Comuna de Per;1337 Comuna de Per;1349 Comuna de Per
Corte 9.15 42.31|1325 Córsega;1337 Córsega;1349 Córsega
Nice 7.27 43.7|1325 Condado da Prov;1337 Condado da Prov;1349 Condado da Prov
Varna 27.91 43.21|1325 Despotado da Dob;1337 Despotado da Dob;1349 Despotado da Dob
Sófia 23.32 42.7|1325 Czarado da Bul;1337 Czarado da Bul;1349 Czarado da Bul
Prilep 21.55 41.35|1325 Reino de Pri;1337 Reino de Pri;1349 Reino de Pri
Pristina 21.17 42.67|1325 Terras dos Bra;1337 Terras dos Bra;1349 Terras dos Bra
Kruševac 21.33 43.58|1325 Principado da Sérvia (Laz;1337 Principado da Sérvia (Laz;1349 Principado da Sérvia (Laz
Tessalônica 22.95 40.64|1325 Império Biz;1337 Império Biz;1349 Império Biz
Atenas 23.73 37.98|1325 Ducado de Atenas (Com;1337 Ducado de Atenas (Com;1349 Ducado de Atenas (Com
Corfu 19.88 39.6|1325 Reino de Nápoles;1337 Reino de Nápoles;1349 Reino de Nápoles
Kütahya 29.98 39.42|1325 Beilhique de Ger;1337 Beilhique de Ger;1349 Beilhique de Ger
Konya 32.49 37.87|1325 Beilhique de Car;1337 Beilhique de Car;1349 Beilhique de Car
Kayseri 35.48 38.72|1325 Sultanato de Ere;1337 Sultanato de Ere;1349 Sultanato de Ere
Kastamonu 33.78 41.38|1325 Beilhique de Can;1337 Beilhique de Can;1349 Beilhique de Can
Smolensk 32.05 54.78|1325 Principado de Smo;1337 Principado de Smo;1349 Principado de Smo
Nizhny_Novgorod 44.0 56.32|1325 Principado de Niz;1337 Principado de Niz;1349 Principado de Niz
Astracã_Sarai 47.0 47.2|1325 Horda;1337 Horda;1349 Horda
Herat 62.2 34.35|1325 Herat (din;1337 Herat (din;1349 Herat (din
Sabzevar 57.68 36.21|1325 Sarbad;1337 Sarbad;1349 Sarbad
Goa 73.9 15.4|1325 Sultanato Bah;1337 Sultanato Bah;1349 Sultanato Bah
Yoshino 135.86 34.36|1325 Corte do Sul;1337 Corte do Sul;1349 Corte do Sul
Hanói 105.85 21.03|1325 Đại Việt (dinastia Tr;1337 Đại Việt (dinastia Tr;1349 Đại Việt (dinastia Tr
Singapura 103.85 1.29|1325 Reino de Sin;1337 Reino de Sin;1349 Reino de Sin
Marraquexe -8.0 31.63|1325 Marraquexe (Abd;1337 Marraquexe (Abd;1349 Marraquexe (Abd
Rouen 1.1 49.44|1325 Reino da Fra;1337 Reino da Fra;1349 Reino da Fra
Orléans 1.9 47.9|1325 Reino da Fra;1337 Reino da Fra;1349 Reino da Fra
Haia 4.31 52.08|1325 Holanda, Zelândia e Hainaut (W;1337 Holanda, Zelândia e Hainaut (W;1349 Holanda, Zelândia e Hainaut (W
Harlech -4.11 52.86|1325 Reino da Ing;1337 Reino da Ing;1349 Reino da Ing
Caernarfon -4.27 53.14|1325 Reino da Ing;1337 Reino da Ing;1349 Reino da Ing
Wittenberg 12.65 51.87|1325 Eleitorado da Sax;1337 Eleitorado da Sax;1349 Eleitorado da Sax
Dresden 13.74 51.05|1325 Margraviato de Mei;1337 Margraviato de Mei;1349 Margraviato de Mei
Kaunas 23.9 54.9|1325 Grão-Ducado da Lit;1337 Grão-Ducado da Lit;1349 Grão-Ducado da Lit
Udine 13.24 46.06|1325 Patriarcado de Aqu;1337 Patriarcado de Aqu;1349 Patriarcado de Aqu
Ceuta -5.31 35.89|1325 Sultanato Mer;1337 Sultanato Mer;1349 Sultanato Mer
Salônica 22.95 40.63|1325 Império Oto;1337 Império Oto;1349 Império Oto
Alepo 37.16 36.2|1325 Síria (camp;1337 Síria (camp;1349 Síria (camp
Malaca 102.25 2.2|1325 Chefias mal;1337 Chefias mal;1349 Chefias mal
Sukhothai 99.8 17.0|1325 Reino de Suk;1337 Reino de Suk;1349 Reino de Suk
Texcoco -98.88 19.51|1325 Acolhuacan;1337 Acolhuacan;1349 Acolhuacan
Oristano 8.59 39.9|1325 Julgado;1337 Julgado;1349 Julgado
Sassari 8.56 40.73|1325 Julgado;1337 Julgado;1349 Julgado
Cagliari 9.12 39.22|1325 Coroa de Ara;1337 Coroa de Ara;1349 Coroa de Ara
Alghero 8.32 40.56|1325 Coroa de Ara;1337 Coroa de Ara;1349 Coroa de Ara
Reims 4.03 49.25|1325 França (Hen;1337 França (Hen;1349 França (Hen
Le_Mans .2 48.0|1325 França (Hen;1337 França (Hen;1349 França (Hen
Amiens 2.3 49.89|1325 França (Hen;1337 França (Hen;1349 França (Hen
Ingolstadt 11.42 48.76|1325 Ducado da Baviera-Ing;1337 Ducado da Baviera-Ing;1349 Ducado da Baviera-Ing
Ravena 12.2 44.42|1325 Senhorio de Rav;1337 Senhorio de Rav;1349 Senhorio de Rav
Mistra 22.37 37.07|1325 Despotado da Mor;1337 Despotado da Mor;1349 Despotado da Mor
Belgrado 20.46 44.82|1325 Despotado da Sér;1337 Despotado da Sér;1349 Despotado da Sér
Krujë 19.79 41.51|1325 Império Oto;1337 Império Oto;1349 Império Oto
İzmir 27.14 38.42|1325 Beilhique de Ayd;1337 Beilhique de Ayd;1349 Beilhique de Ayd
Cazã 49.1 55.79|1325 Horda de;1337 Horda de;1349 Horda de
Gdańsk 18.65 54.35|1325 Estado da Ord;1337 Estado da Ord;1349 Estado da Ord
Baçorá 47.8 30.48|1325 Jalaíridas;1337 Jalaíridas;1349 Jalaíridas
Multan 71.45 30.2|1325 Sultanato de Délhi (din;1337 Sultanato de Délhi (din;1349 Sultanato de Délhi (din
Cuttack 85.88 20.46|1325 Reino dos Gan;1337 Reino dos Gan;1349 Reino dos Gan
Jaffna 80.02 9.67|1325 Reino de Jaf;1337 Reino de Jaf;1349 Reino de Jaf
Mayapan -89.46 20.63|1325 Liga de May;1337 Liga de May;1349 Liga de May
Cusco -71.97 -13.52|1325 Reino de Cus;1337 Reino de Cus;1349 Reino de Cus
Calcídia 23.6 38.46|1325 República de Ven;1337 República de Ven;1349 República de Ven
Mitilene 26.55 39.1|1325 Senhorio de Les;1337 Senhorio de Les;1349 Senhorio de Les
Trebizonda 39.72 41.0|1325 Império de Tre;1337 Império de Tre;1349 Império de Tre
Sinope 35.08 41.97|1325 Beilhique de Can;1337 Beilhique de Can;1349 Beilhique de Can
Alanya 32.0 36.55|1325 Beilhique de Ala;1337 Beilhique de Ala;1349 Beilhique de Ala
Jajce 17.27 44.34|1325 Reino da Bós;1337 Reino da Bós;1349 Reino da Bós
Caffa 35.38 45.03|1325 Gazária;1337 Gazária;1349 Gazária
Mangup 33.81 44.6|1325 Principado de The;1337 Principado de The;1349 Principado de The
Kilia 29.26 45.45|1325 Principado da Val;1337 Principado da Val;1349 Principado da Val
Yaroslavl 39.89 57.63|1325 Principado de Yar;1337 Principado de Yar;1349 Principado de Yar
Rostov 39.41 57.19|1325 Principado de Ros;1337 Principado de Ros;1349 Principado de Ros
Novgorod 31.27 58.52|1325 República de Nov;1337 República de Nov;1349 República de Nov
Chojnice 17.56 53.7|1325 Estado da Ord;1337 Estado da Ord;1349 Estado da Ord
Malbork 19.03 54.04|1325 Estado da Ord;1337 Estado da Ord;1349 Estado da Ord
Königsberg 20.51 54.71|1325 Estado da Ord;1337 Estado da Ord;1349 Estado da Ord
Celje 15.27 46.23|1325 Condado de Cil;1337 Condado de Cil;1349 Condado de Cil
Kiel 10.13 54.32|1325 Schleswig;1337 Schleswig;1349 Schleswig
Kirkwall -2.96 58.98|1325 Dinamarca;1337 Dinamarca;1349 Dinamarca
Berwick -2.01 55.77|1325 Reino da Ing;1337 Reino da Ing;1349 Reino da Ing
Bayonne -1.47 43.49|1325 Guiena;1337 Guiena;1349 Guiena
Auch .58 43.65|1325 Condado de Arm;1337 Condado de Arm;1349 Condado de Arm
Perpinhã 2.9 42.7|1325 Coroa de Ara;1337 Coroa de Ara;1349 Coroa de Ara
Gibraltar -5.35 36.14|1325 Emirado de Gra;1337 Emirado de Gra;1349 Emirado de Gra
Tânger -5.81 35.77|1325 Sultanato Mer;1337 Sultanato Mer;1349 Sultanato Mer
Cesena 12.24 44.14|1325 Senhorio de Ces;1337 Senhorio de Ces;1349 Senhorio de Ces
Famagusta 33.94 35.12|1325 Famagusta;1337 Famagusta;1349 Famagusta
Tbilisi 44.8 41.72|1325 Reino da Geó;1337 Reino da Geó;1349 Reino da Geó
Junagadh 70.46 21.52|1325 Junagadh;1337 Junagadh;1349 Junagadh
Quy Nhơn 109.0 13.85|1325 Champa;1337 Champa;1349 Champa
Taizz 44.02 13.58|1325 Sultanato Ras;1337 Sultanato Ras;1349 Sultanato Ras
Tombuctu -3.0 16.77|1325 Tuaregues;1337 Tuaregues;1349 Tuaregues
Djenné -4.55 13.9|1325 Reino de Dje;1337 Reino de Dje;1349 Reino de Dje
Tlaxcala -98.24 19.32|1325 Tlax;1337 Tlax;1349 Tlax
Breslávia 17.03 51.11|1325 Reino da Boêmia;1337 Reino da Boêmia;1349 Reino da Boêmia
Nancy 6.18 48.69|1325 Ducado da Lorena;1337 Ducado da Lorena;1349 Ducado da Lorena
Toro -5.39 41.52|1325 Coroa de Castela;1337 Coroa de Castela;1349 Coroa de Castela
Nicósia 33.36 35.17|1325 *Reino de Chipre (Lusignan);1337 *Reino de Chipre (Lusignan);1349 *Reino de Chipre (Lusignan)
Vijaya 109.05 13.9|1325 Champa;1337 Champa;1349 Champa
Taraz 71.4 42.9|1325 Mogulistão;1337 Mogulistão;1349 Mogulistão
Oujda -1.9 34.68|1325 Sultanato Merínida;1337 Sultanato Merínida;1349 Sultanato Merínida
Zaqatala 46.65 41.62|1325 Reino da Geórgia;1337 Reino da Geórgia;1349 Reino da Geórgia
Cherdyn 56.48 60.4|1325 Grande Perm;1337 Grande Perm;1349 Grande Perm
Sudak 34.97 44.85|1325 Gazária (colônias genovesas);1337 Gazária (colônias genovesas);1349 Gazária (colônias genovesas)
Balaklava 33.6 44.52|1325 Gazária (colônias genovesas);1337 Gazária (colônias genovesas);1349 Gazária (colônias genovesas)
Kerch 36.47 45.35|1325 Gazária (colônias genovesas);1337 Gazária (colônias genovesas);1349 Gazária (colônias genovesas)
Merv 62.0 37.66|1325 Sultanato Tim;1337 Sultanato Tim;1349 Sultanato Tim
Veliky_Ustyug 46.3 60.76|1325 Ustyug (Dmitri Shemyaka);1337 Ustyug (Dmitri Shemyaka);1349 Ustyug (Dmitri Shemyaka)
Kandahar 65.71 31.61|1325 Sultanato Timúrida de Herat;1337 Sultanato Timúrida de Herat;1349 Sultanato Timúrida de Herat
Bukhara 64.42 39.77|1325 Samarcanda (timúrida Abdullah);1337 Samarcanda (timúrida Abdullah);1349 Samarcanda (timúrida Abdullah)
Tasquente 69.28 41.31|1325 Samarcanda (timúrida Abdullah);1337 Samarcanda (timúrida Abdullah);1349 Samarcanda (timúrida Abdullah)
Hami 93.51 42.83|1325 Mogulistão;1337 Mogulistão;1349 Mogulistão
Tashkent 69.25 41.3|1325 Samarcanda (timúrida Abdullah);1337 Samarcanda (timúrida Abdullah);1349 Samarcanda (timúrida Abdullah)
Bucara 64.42 39.77|1325 Samarcanda (timúrida Abdullah);1337 Samarcanda (timúrida Abdullah);1349 Samarcanda (timúrida Abdullah)
Yverdon 6.64 46.78|1325 Ducado de Saboia;1337 Ducado de Saboia;1349 Ducado de Saboia
Venlo 6.17 51.37|1325 Estado Borgonhês (Filipe, o Bom);1337 Estado Borgonhês (Filipe, o Bom);1349 Estado Borgonhês (Filipe, o Bom)
Bautzen 14.42 51.18|1325 Reino da Boêmia;1337 Reino da Boêmia;1349 Reino da Boêmia
Demak 110.64 -6.89|1325 Império Majapahit;1337 Império Majapahit;1349 Império Majapahit
Antuérpia 4.4 51.22|1325 Estado Borgonhês (Filipe, o Bom);1337 Estado Borgonhês (Filipe, o Bom);1349 Estado Borgonhês (Filipe, o Bom)
Cambrai 3.24 50.18|1325 Estado Borgonhês (Filipe, o Bom);1337 Estado Borgonhês (Filipe, o Bom);1349 Estado Borgonhês (Filipe, o Bom)
Lille 3.06 50.63|1325 Estado Borgonhês (Filipe, o Bom);1337 Estado Borgonhês (Filipe, o Bom);1349 Estado Borgonhês (Filipe, o Bom)
Breda_NL 4.78 51.59|1325 Estado Borgonhês (Filipe, o Bom);1337 Estado Borgonhês (Filipe, o Bom);1349 Estado Borgonhês (Filipe, o Bom)
Amsterdã 4.9 52.37|1325 Estado Borgonhês (Filipe, o Bom);1337 Estado Borgonhês (Filipe, o Bom);1349 Estado Borgonhês (Filipe, o Bom)
Semarang 110.42 -7.1|1325 Império Majapahit;1337 Império Majapahit;1349 Império Majapahit
Bergen_op_Zoom 4.29 51.49|1325 Estado Borgonhês (Filipe, o Bom);1337 Estado Borgonhês (Filipe, o Bom);1349 Estado Borgonhês (Filipe, o Bom)
Yogyakarta 110.36 -7.8|1325 Império Majapahit;1337 Império Majapahit;1349 Império Majapahit
Bois-le-Duc 5.3 51.69|1325 Estado Borgonhês (Filipe, o Bom);1337 Estado Borgonhês (Filipe, o Bom);1349 Estado Borgonhês (Filipe, o Bom)
Montmédy 5.37 49.52|1325 Estado Borgonhês (Filipe, o Bom);1337 Estado Borgonhês (Filipe, o Bom);1349 Estado Borgonhês (Filipe, o Bom)
Ypres 2.88 50.85|1325 Estado Borgonhês (Filipe, o Bom);1337 Estado Borgonhês (Filipe, o Bom);1349 Estado Borgonhês (Filipe, o Bom)
Odawara 139.15 35.26|1325 *Japão (xogunato Ashikaga);1337 *Japão (xogunato Ashikaga);1349 *Japão (xogunato Ashikaga)
Van 43.38 38.5|1325 Qara Qoyunlu (Ovelha Negra);1337 Qara Qoyunlu (Ovelha Negra);1349 Qara Qoyunlu (Ovelha Negra)
Mashhad 59.6 36.3|1325 Sultanato Tim;1337 Sultanato Tim;1349 Sultanato Tim
Erevan 44.51 40.18|1325 Qara Qoyunlu (Ovelha Negra);1337 Qara Qoyunlu (Ovelha Negra);1349 Qara Qoyunlu (Ovelha Negra)
Cabul 69.17 34.53|1325 Sultanato Timúrida de Herat;1337 Sultanato Timúrida de Herat;1349 Sultanato Timúrida de Herat
Balkh 66.9 36.76|1325 Sultanato Tim;1337 Sultanato Tim;1349 Sultanato Tim
Samarkand 66.96 39.65|1325 Samarcanda;1337 Samarcanda;1349 Samarcanda
Andijan 72.34 40.78|1325 Samarcanda (timúrida Abdullah);1337 Samarcanda (timúrida Abdullah);1349 Samarcanda (timúrida Abdullah)
Áden 45.03 12.79|1325 Sultanato Rassúlida do Iêmen;1337 Sultanato Rassúlida do Iêmen;1349 Sultanato Rassúlida do Iêmen
Zabid 43.32 14.2|1325 Sultanato Rassúlida do Iêmen;1337 Sultanato Rassúlida do Iêmen;1349 Sultanato Rassúlida do Iêmen
Aden 45.03 12.79|1325 Sultanato Rassúlida do Iêmen;1337 Sultanato Rassúlida do Iêmen;1349 Sultanato Rassúlida do Iêmen
Moca 43.25 13.32|1325 Sultanato Rassúlida do Iêmen;1337 Sultanato Rassúlida do Iêmen;1349 Sultanato Rassúlida do Iêmen
Kirkuk 44.39 35.47|1325 Qara Qoyunlu (Ovelha Negra);1337 Qara Qoyunlu (Ovelha Negra);1349 Qara Qoyunlu (Ovelha Negra)
Erivã 44.51 40.18|1325 Qara Qoyunlu (Ovelha Negra);1337 Qara Qoyunlu (Ovelha Negra);1349 Qara Qoyunlu (Ovelha Negra)
Kapan 46.41 39.2|1325 Qara Qoyunlu (Ovelha Negra);1337 Qara Qoyunlu (Ovelha Negra);1349 Qara Qoyunlu (Ovelha Negra)
Tóquio 139.69 35.69|1325 *Japão (xogunato Ashikaga);1337 *Japão (xogunato Ashikaga);1349 *Japão (xogunato Ashikaga)
Ardabil 48.29 38.25|1325 Qara Qoyunlu (Ovelha Negra);1337 Qara Qoyunlu (Ovelha Negra);1349 Qara Qoyunlu (Ovelha Negra)
Klaipėda 21.13 55.71|1325 Estado da Ordem Teutônica;1337 Estado da Ordem Teutônica;1349 Estado da Ordem Teutônica
Teerã 51.40 35.69|1325 Pérsia central (timúrida Muhammad);1337 Pérsia central (timúrida Muhammad);1349 Pérsia central (timúrida Muhammad)
Hetauda 85.03 27.43|1325 Chefias do Terai central (Nepal);1337 Chefias do Terai central (Nepal);1349 Chefias do Terai central (Nepal)
Saluzzo 7.49 44.65|1325 Marquesado de Sal;1337 Marquesado de Sal;1349 Marquesado de Sal
Shaki 47.17 41.2|1325 Shaki (senhores locais);1337 Shaki (senhores locais);1349 Shaki (senhores locais)
Kediri 112.01 -7.82|1325 Império Majapahit;1337 Império Majapahit;1349 Império Majapahit
Arzila -6.03 35.46|1325 Sultanato Merínida;1337 Sultanato Merínida;1349 Sultanato Merínida
Gifu 136.76 35.42|1325 *Japão (xogunato Ashikaga);1337 *Japão (xogunato Ashikaga);1349 *Japão (xogunato Ashikaga)
Bharatpur 77.49 27.22|1325 Sultanato de Délhi (dinastia Sayyid);1337 Sultanato de Délhi (dinastia Sayyid);1349 Sultanato de Délhi (dinastia Sayyid)
Delhi 77.21 28.65|1325 Sultanato de Délhi (dinastia Sayyid);1337 Sultanato de Délhi (dinastia Sayyid);1349 Sultanato de Délhi (dinastia Sayyid)
Agra 78.02 27.18|1325 Sultanato de Délhi (dinastia Sayyid);1337 Sultanato de Délhi (dinastia Sayyid);1349 Sultanato de Délhi (dinastia Sayyid)
Bareilly 79.42 28.36|1325 Sultanato de Délhi (dinastia Sayyid);1337 Sultanato de Délhi (dinastia Sayyid);1349 Sultanato de Délhi (dinastia Sayyid)
Rampur 79.03 28.81|1325 Sultanato de Délhi (dinastia Sayyid);1337 Sultanato de Délhi (dinastia Sayyid);1349 Sultanato de Délhi (dinastia Sayyid)
Patiala 76.39 30.34|1325 Punjab (Bahlul Lodi);1337 Punjab (Bahlul Lodi);1349 Punjab (Bahlul Lodi)
Surabaya 112.74 -7.26|1325 Império Majapahit;1337 Império Majapahit;1349 Império Majapahit
Pilsen 13.38 49.75|1325 Reino da Boêmia;1337 Reino da Boêmia;1349 Reino da Boêmia
Salé -6.8 34.04|1325 Sultanato Merínida;1337 Sultanato Merínida;1349 Sultanato Merínida
Tétouan -5.4 35.55|1325 Sultanato Merínida;1337 Sultanato Merínida;1349 Sultanato Merínida
Rabat -6.83 34.0|1325 Sultanato Merínida;1337 Sultanato Merínida;1349 Sultanato Merínida
Mehdia -6.65 34.26|1325 Sultanato Merínida;1337 Sultanato Merínida;1349 Sultanato Merínida
Malang 112.63 -7.98|1325 Império Majapahit;1337 Império Majapahit;1349 Império Majapahit
Surabaia 112.7 -7.3|1325 Império Majapahit;1337 Império Majapahit;1349 Império Majapahit
Kulmbach 11.45 50.11|1325 Margraviato de Brandemburgo-Kulm;1337 Margraviato de Brandemburgo-Kulm;1349 Margraviato de Brandemburgo-Kulm
Kyoto 135.77 35.01|1325 *Japão (xogunato Ashikaga);1337 *Japão (xogunato Ashikaga);1349 *Japão (xogunato Ashikaga)
Yamaguchi 131.47 34.18|1325 *Japão (xogunato Ashikaga);1337 *Japão (xogunato Ashikaga);1349 *Japão (xogunato Ashikaga)
Nagoya 136.9 35.18|1325 *Japão (xogunato Ashikaga);1337 *Japão (xogunato Ashikaga);1349 *Japão (xogunato Ashikaga)
Fukui 136.22 36.06|1325 *Japão (xogunato Ashikaga);1337 *Japão (xogunato Ashikaga);1349 *Japão (xogunato Ashikaga)
Shizuoka 138.38 34.98|1325 *Japão (xogunato Ashikaga);1337 *Japão (xogunato Ashikaga);1349 *Japão (xogunato Ashikaga)
Matsue 133.05 35.47|1325 *Japão (xogunato Ashikaga);1337 *Japão (xogunato Ashikaga);1349 *Japão (xogunato Ashikaga)
Moers 6.63 51.45|1325 Condado de Moers;1337 Condado de Moers;1349 Condado de Moers
Bayreuth 11.58 49.95|1325 Margraviato de Brandemburgo-Kulmbach;1337 Margraviato de Brandemburgo-Kulmbach;1349 Margraviato de Brandemburgo-Kulmbach
Elbląg 19.4 54.15|1325 Estado da Ordem Teutônica;1337 Estado da Ordem Teutônica;1349 Estado da Ordem Teutônica
Tobolsk 68.25 58.2|1325 Canato de Tiumen (Abu'l-Khayr);1337 Canato de Tiumen (Abu'l-Khayr);1349 Canato de Tiumen (Abu'l-Khayr)
Kagoshima 130.56 31.6|1325 *Japão (xogunato Ashikaga);1337 *Japão (xogunato Ashikaga);1349 *Japão (xogunato Ashikaga)
Emden 7.21 53.37|1325 Frísia Oriental (casa Cirksena);1337 Frísia Oriental (casa Cirksena);1349 Frísia Oriental (casa Cirksena)
Inverness -4.25 57.47|1325 Senhorio das Ilhas (MacDonald);1337 Senhorio das Ilhas (MacDonald);1349 Senhorio das Ilhas (MacDonald)
Nha_Trang 109.17 12.25|1325 Champa;1337 Champa;1349 Champa
Chittagong 91.83 22.35|1325 Sultanato de Bengala (dinastia Ilyas Sha;1337 Sultanato de Bengala (dinastia Ilyas Sha;1349 Sultanato de Bengala (dinastia Ilyas Sha
Podgorica 19.26 42.44|1325 Despotado da Sérvia;1337 Despotado da Sérvia;1349 Despotado da Sérvia
Vyborg 28.73 60.71|1325 Reino da Suécia (Carlos Knutsson);1337 Reino da Suécia (Carlos Knutsson);1349 Reino da Suécia (Carlos Knutsson)
Turku 22.27 60.45|1325 Reino da Suécia (Carlos Knutsson);1337 Reino da Suécia (Carlos Knutsson);1349 Reino da Suécia (Carlos Knutsson)
Helsinque 24.94 60.17|1325 Reino da Suécia (Carlos Knutsson);1337 Reino da Suécia (Carlos Knutsson);1349 Reino da Suécia (Carlos Knutsson)
Savonlinna 28.88 61.87|1325 Reino da Suécia (Carlos Knutsson);1337 Reino da Suécia (Carlos Knutsson);1349 Reino da Suécia (Carlos Knutsson)
Kragujevac 20.92 44.02|1325 Despotado da Sérvia;1337 Despotado da Sérvia;1349 Despotado da Sérvia
Petropavl 69.15 54.0|1325 Canato Uzbeque (Abu'l-Khayr);1337 Canato Uzbeque (Abu'l-Khayr);1349 Canato Uzbeque (Abu'l-Khayr)
Aktobe 57.2 50.28|1325 Canato Uzbeque (Abu'l-Khayr);1337 Canato Uzbeque (Abu'l-Khayr);1349 Canato Uzbeque (Abu'l-Khayr)
Kyzylorda 65.5 44.85|1325 Canato Uzbeque (Abu'l-Khayr);1337 Canato Uzbeque (Abu'l-Khayr);1349 Canato Uzbeque (Abu'l-Khayr)
Baikonur 63.38 45.98|1325 Canato Uzbeque (Abu'l-Khayr);1337 Canato Uzbeque (Abu'l-Khayr);1349 Canato Uzbeque (Abu'l-Khayr)
Istambul 28.98 41.01|1325 Império Bizantino;1337 Império Bizantino;1349 Império Bizantino
Kutaisi 42.7 42.25|1325 Reino da Geórgia;1337 Reino da Geórgia;1349 Reino da Geórgia
Jolo 121.0 6.05|1325 *Reinos e sultanatos locais;1337 *Reinos e sultanatos locais;1349 *Reinos e sultanatos locais
Tver 35.9 56.86|1325 Grão-Principado de Tve;1337 Grão-Principado de Tve;1349 Grão-Principado de Tve
Vyatka 49.66 58.6|1325 Terra de Vya;1337 Terra de Vya;1349 Terra de Vya
Pskov 28.33 57.82|1325 República de Psk;1337 República de Psk;1349 República de Psk
Riazã 39.72 54.62|1325 Grão-Principado de Ria;1337 Grão-Principado de Ria;1349 Grão-Principado de Ria
Akkerman 30.35 46.2|1325 Principado da Mol;1337 Principado da Mol;1349 Principado da Mol
Lienz 12.77 46.83|1325 Condado de Gor;1337 Condado de Gor;1349 Condado de Gor
Buda 19.04 47.5|1325 Reino da Hun;1337 Reino da Hun;1349 Reino da Hun
Stuttgart 9.18 48.78|1325 Condado de Wür;1337 Condado de Wür;1349 Condado de Wür
Islay -6.2 55.75|1325 Senhorio das;1337 Senhorio das;1349 Senhorio das
Besançon 6.2 47.0|1325 Estado Bor;1337 Estado Bor;1349 Estado Bor
Aix 5.45 43.53|1325 Condado da Pro;1337 Condado da Pro;1349 Condado da Pro
Burgos -3.7 42.34|1325 Coroa de Cas;1337 Coroa de Cas;1349 Coroa de Cas
Saragoça -0.88 41.65|1325 Coroa de Ara;1337 Coroa de Ara;1349 Coroa de Ara
Granada -3.6 37.18|1325 Emirado de Gra;1337 Emirado de Gra;1349 Emirado de Gra
Málaga -4.42 36.72|1325 Emirado de Gra;1337 Emirado de Gra;1349 Emirado de Gra
Las Palmas -15.45 28.1|1325 Canárias (gua;1337 Canárias (gua;1349 Canárias (gua
Tenerife -16.55 28.35|1325 Canárias (gua;1337 Canárias (gua;1349 Canárias (gua
Cremona 10.02 45.13|1325 Ducado de Milão (Sfo;1337 Ducado de Milão (Sfo;1349 Ducado de Milão (Sfo
Rovigo 11.79 45.07|1325 Ducado de;1337 Ducado de;1349 Ducado de
Rimini 12.57 44.06|1325 Senhorio de Rim;1337 Senhorio de Rim;1349 Senhorio de Rim
Otranto 18.49 40.15|1325 Reino de Náp;1337 Reino de Náp;1349 Reino de Náp
Rodes 28.22 36.43|1325 Rodes;1337 Rodes;1349 Rodes
Lepanto 21.83 38.39|1325 República de Ven;1337 República de Ven;1349 República de Ven
Modon 21.7 36.85|1325 República de Ven;1337 República de Ven;1349 República de Ven
Cefalônia 20.55 38.2|1325 Condado Pal;1337 Condado Pal;1349 Condado Pal
Shkodër 19.51 42.07|1325 República de Ven;1337 República de Ven;1349 República de Ven
Cetinje 18.92 42.39|1325 Principado da Zet;1337 Principado da Zet;1349 Principado da Zet
Damasco 36.29 33.51|1325 Sultanato Mam;1337 Sultanato Mam;1349 Sultanato Mam
Kashgar 75.99 39.47|1325 Mogul;1337 Mogul;1349 Mogul
Jaunpur 82.68 25.75|1325 Sultanato de Jau;1337 Sultanato de Jau;1349 Sultanato de Jau
Bidar 77.52 17.91|1325 Sultanato Bah;1337 Sultanato Bah;1349 Sultanato Bah
Champaner 73.53 22.48|1325 Reino de Cham;1337 Reino de Cham;1349 Reino de Cham
Catmandu 85.32 27.71|1325 Reino Mal;1337 Reino Mal;1349 Reino Mal
Songhai 0.04 16.27|1325 Império Son;1337 Império Son;1349 Império Son
Tenochtitlán -99.13 19.43|1325 Império Ast;1337 Império Ast;1349 Império Ast
Almaty 76.9 43.25|1325 Mogulistão;1337 Mogulistão;1349 Mogulistão
Bishkek 74.6 42.87|1325 Mogulistão;1337 Mogulistão;1349 Mogulistão
Yining 81.3 43.9|1325 Mogulistão;1337 Mogulistão;1349 Mogulistão
Derbent 48.29 42.06|1325 Xirvan;1337 Xirvan;1349 Xirvan
Leeuwarden 5.8 53.2|1325 Frísia (com;1337 Frísia (com;1349 Frísia (com
Cetinje 18.92 42.39|1325 Principado da Zeta;1337 Principado da Zeta;1349 Principado da Zeta
Samarinda 117.1 -0.5|1325 Reino de Kutai;1337 Reino de Kutai;1349 Reino de Kutai
Vladikavkaz 44.68 43.02|1325 Ossétia;1337 Ossétia;1349 Ossétia
Makhachkala 47.4 42.98|1325 Chechênia e Dag;1337 Chechênia e Dag;1349 Chechênia e Dag
Chania 24.02 35.5|1325 República de Veneza;1337 República de Veneza;1349 República de Veneza
Heraklion 25.14 35.33|1325 República de Veneza;1337 República de Veneza;1349 República de Veneza
Marib 45.32 15.46|1325 Tribos árabes;1337 Tribos árabes;1349 Tribos árabes
Voznesensk 31.33 47.57|1325 Campos Selvagens;1337 Campos Selvagens;1349 Campos Selvagens
Artvin 41.82 41.18|1325 Atabegado de Samtskhe;1337 Atabegado de Samtskhe;1349 Atabegado de Samtskhe
Batumi 41.68 41.62|1325 Principado da Gúria;1337 Principado da Gúria;1349 Principado da Gúria
Perm 56.25 58.0|1325 Bashkíria;1337 Bashkíria;1349 Bashkíria
Taghaza -5.0 23.6|1325 Tribos mouras;1337 Tribos mouras;1349 Tribos mouras
Finale 8.34 44.17|1325 Marquesado de Finale;1337 Marquesado de Finale;1349 Marquesado de Finale
Stavropol 42.0 45.05|1325 Grande Horda;1337 Grande Horda;1349 Grande Horda
Bela 66.3 26.23|1325 Chefias brahuis;1337 Chefias brahuis;1349 Chefias brahuis
Messina 15.55 38.19|1325 Coroa de Ara;1337 Coroa de Ara;1349 Coroa de Ara
Trapani 12.55 38.0|1325 Coroa de Ara;1337 Coroa de Ara;1349 Coroa de Ara
Bakhchisarai 33.86 44.75|1325 Canato da Cri;1337 Canato da Cri;1349 Canato da Cri
Budva 18.86 42.3|1325 República de Ven;1337 República de Ven;1349 República de Ven
Pau -0.37 43.3|1325 Béarn;1337 Béarn;1349 Béarn
Saint-Jean-Pied-de-Port -1.24 43.16|1325 Reino de Navarra;1337 Reino de Navarra;1349 Reino de Navarra
Brindisi 17.94 40.63|1325 Reino de Nápoles (dinastia de Aragão);1337 Reino de Nápoles (dinastia de Aragão);1349 Reino de Nápoles (dinastia de Aragão)
Patna 85.14 25.59|1325 Sultanato de Jaunpur (Sharqi);1337 Sultanato de Jaunpur (Sharqi);1349 Sultanato de Jaunpur (Sharqi)
Guwahati 91.74 26.14|1325 Reino de Kamata (Khen);1337 Reino de Kamata (Khen);1349 Reino de Kamata (Khen)
Kharkiv 36.23 49.99|1325 Grão-Ducado da Lituânia;1337 Grão-Ducado da Lituânia;1349 Grão-Ducado da Lituânia
Mortara 8.74 45.25|1325 Ducado de Milão (Sforza);1337 Ducado de Milão (Sforza);1349 Ducado de Milão (Sforza)
Alessandria 8.61 44.91|1325 Ducado de Milão (Sforza);1337 Ducado de Milão (Sforza);1349 Ducado de Milão (Sforza)
Novara 8.62 45.45|1325 Ducado de Milão (Sforza);1337 Ducado de Milão (Sforza);1349 Ducado de Milão (Sforza)
Vigevano 8.86 45.32|1325 Ducado de Milão (Sforza);1337 Ducado de Milão (Sforza);1349 Ducado de Milão (Sforza)
Cooch_Behar 89.45 26.32|1325 Reino de Kamata (Khen);1337 Reino de Kamata (Khen);1349 Reino de Kamata (Khen)
Sondrio 9.87 46.17|1325 Ducado de Milão (Sforza);1337 Ducado de Milão (Sforza);1349 Ducado de Milão (Sforza)
Hyderabad 78.47 17.38|1325 Sultanato Bahmânida;1337 Sultanato Bahmânida;1349 Sultanato Bahmânida
Hyderabad_Decão 78.47 17.38|1325 Sultanato Bahmânida;1337 Sultanato Bahmânida;1349 Sultanato Bahmânida
Bari 16.87 41.1|1325 Reino de Nápoles (dinastia de Aragão);1337 Reino de Nápoles (dinastia de Aragão);1349 Reino de Nápoles (dinastia de Aragão)
La_Valletta 14.43 35.89|1325 Coroa de Aragão;1337 Coroa de Aragão;1349 Coroa de Aragão
Weimar 11.33 50.98|1325 Landgraviato da Turíngia (Guilherme III);1337 Landgraviato da Turíngia (Guilherme III);1349 Landgraviato da Turíngia (Guilherme III)
Dhaka 90.41 23.81|1325 Sultanato de Bengala (dinastia Ilyas Sha;1337 Sultanato de Bengala (dinastia Ilyas Sha;1349 Sultanato de Bengala (dinastia Ilyas Sha
Dhaka_Gaur 88.14 25.0|1325 Sultanato de Bengala (dinastia Ilyas Sha;1337 Sultanato de Bengala (dinastia Ilyas Sha;1349 Sultanato de Bengala (dinastia Ilyas Sha
Daca 90.41 23.81|1325 Sultanato de Bengala (dinastia Ilyas Sha;1337 Sultanato de Bengala (dinastia Ilyas Sha;1349 Sultanato de Bengala (dinastia Ilyas Sha
Hooghly 88.39 22.9|1325 Sultanato de Bengala (dinastia Ilyas Sha;1337 Sultanato de Bengala (dinastia Ilyas Sha;1349 Sultanato de Bengala (dinastia Ilyas Sha
Prome 95.22 18.82|1325 Reino de Ava;1337 Reino de Ava;1349 Reino de Ava
Murshidabad 88.27 24.18|1325 Sultanato de Bengala (dinastia Ilyas Sha;1337 Sultanato de Bengala (dinastia Ilyas Sha;1349 Sultanato de Bengala (dinastia Ilyas Sha
Midnapore 87.32 22.42|1325 Sultanato de Bengala (dinastia Ilyas Sha;1337 Sultanato de Bengala (dinastia Ilyas Sha;1349 Sultanato de Bengala (dinastia Ilyas Sha
Altenburg 12.43 50.99|1325 Landgraviato da Turíngia (Guilherme III);1337 Landgraviato da Turíngia (Guilherme III);1349 Landgraviato da Turíngia (Guilherme III)
Gota 10.7 50.95|1325 Landgraviato da Turíngia (Guilherme III);1337 Landgraviato da Turíngia (Guilherme III);1349 Landgraviato da Turíngia (Guilherme III)
Farrukhabad 79.58 27.40|1325 Sultanato de Jaunpur (Sharqi);1337 Sultanato de Jaunpur (Sharqi);1349 Sultanato de Jaunpur (Sharqi)
Lucknow 80.95 26.85|1325 Sultanato de Jaunpur (Sharqi);1337 Sultanato de Jaunpur (Sharqi);1349 Sultanato de Jaunpur (Sharqi)
Benares 82.97 25.32|1325 Sultanato de Jaunpur (Sharqi);1337 Sultanato de Jaunpur (Sharqi);1349 Sultanato de Jaunpur (Sharqi)
Varanasi 83.0 25.32|1325 Sultanato de Jaunpur (Sharqi);1337 Sultanato de Jaunpur (Sharqi);1349 Sultanato de Jaunpur (Sharqi)
Dorogobuzh 33.3 54.91|1325 Grão-Ducado da Lituânia;1337 Grão-Ducado da Lituânia;1349 Grão-Ducado da Lituânia
Starodub 32.77 52.59|1325 Grão-Ducado da Lituânia;1337 Grão-Ducado da Lituânia;1349 Grão-Ducado da Lituânia
Baturyn 32.88 51.34|1325 Grão-Ducado da Lituânia;1337 Grão-Ducado da Lituânia;1349 Grão-Ducado da Lituânia
Hlukhiv 33.91 51.68|1325 Grão-Ducado da Lituânia;1337 Grão-Ducado da Lituânia;1349 Grão-Ducado da Lituânia
São_Petersburgo 30.35 59.93|1325 República de Novgorod;1337 República de Novgorod;1349 República de Novgorod
Merano 11.16 46.67|1325 Tirol e Áustria Anterior (Sigismundo);1337 Tirol e Áustria Anterior (Sigismundo);1349 Tirol e Áustria Anterior (Sigismundo)
Ahmadnagar 74.74 19.1|1325 Sultanato Bahmânida;1337 Sultanato Bahmânida;1349 Sultanato Bahmânida
Kuwait 47.98 29.37|1325 Costa do Cuaite (tribos árabes);1337 Costa do Cuaite (tribos árabes);1349 Costa do Cuaite (tribos árabes)
Port_of_Spain -61.51 10.65|1325 Povos indígenas;1337 Povos indígenas;1349 Povos indígenas
Cirebon 108.56 -6.71|1325 Reino da Sunda (Pajajaran);1337 Reino da Sunda (Pajajaran);1349 Reino da Sunda (Pajajaran)
Port-de-Paix -72.83 19.92|1325 Hispaniola (cacicados taínos);1337 Hispaniola (cacicados taínos);1349 Hispaniola (cacicados taínos)
Cap-Haïtien -72.2 19.76|1325 Hispaniola (cacicados taínos);1337 Hispaniola (cacicados taínos);1349 Hispaniola (cacicados taínos)
Porto_Príncipe -72.34 18.54|1325 Hispaniola (cacicados taínos);1337 Hispaniola (cacicados taínos);1349 Hispaniola (cacicados taínos)
Pune 73.86 18.52|1325 Sultanato Bahmânida;1337 Sultanato Bahmânida;1349 Sultanato Bahmânida
Nashik 73.79 20.0|1325 Sultanato Bahmânida;1337 Sultanato Bahmânida;1349 Sultanato Bahmânida
Raigad 73.44 18.23|1325 Sultanato Bahmânida;1337 Sultanato Bahmânida;1349 Sultanato Bahmânida
Porto_Longone 10.4 42.77|1325 Coroa de Aragão;1337 Coroa de Aragão;1349 Coroa de Aragão
Golmud 94.9 36.4|1325 Kokonor (tibetanos e mongóis locais);1337 Kokonor (tibetanos e mongóis locais);1349 Kokonor (tibetanos e mongóis locais)
Lefkada 20.7 38.75|1325 Condado Palatino de Cefalônia e Zacinto ;1337 Condado Palatino de Cefalônia e Zacinto ;1349 Condado Palatino de Cefalônia e Zacinto 
Urga 106.9 47.92|1325 Yuan do Norte (mongóis do norte);1337 Yuan do Norte (mongóis do norte);1349 Yuan do Norte (mongóis do norte)
Madri -3.7 40.42|1325 Coroa de Castela;1337 Coroa de Castela;1349 Coroa de Castela
Lêucade 20.7 38.83|1325 Condado Palatino de Cefalônia e Zacinto ;1337 Condado Palatino de Cefalônia e Zacinto ;1349 Condado Palatino de Cefalônia e Zacinto 
Mahón 4.26 39.88|1325 Coroa de Aragão;1337 Coroa de Aragão;1349 Coroa de Aragão
Orbetello 11.21 42.46|1325 Coroa de Aragão;1337 Coroa de Aragão;1349 Coroa de Aragão
Imotski 17.21 43.45|1325 Reino da Hungria;1337 Reino da Hungria;1349 Reino da Hungria
San_Sebastián -1.98 43.32|1325 Coroa de Castela;1337 Coroa de Castela;1349 Coroa de Castela
Sambalpur 83.97 21.47|1325 Reino de Patna (chauhans);1337 Reino de Patna (chauhans);1349 Reino de Patna (chauhans)
Balangir 83.49 20.72|1325 Reino de Patna (chauhans);1337 Reino de Patna (chauhans);1349 Reino de Patna (chauhans)
Nsawam -0.35 5.81|1325 Acãs de Akwamu (chefias);1337 Acãs de Akwamu (chefias);1349 Acãs de Akwamu (chefias)
Nagpur 79.09 21.15|1325 Chefias gonds de Deogarh;1337 Chefias gonds de Deogarh;1349 Chefias gonds de Deogarh
Katmandu 85.32 27.71|1325 Reino Malla (Yaksha Malla);1337 Reino Malla (Yaksha Malla);1349 Reino Malla (Yaksha Malla)
Kherson 32.61 46.64|1325 Campos Selvagens (estepe);1337 Campos Selvagens (estepe);1349 Campos Selvagens (estepe)
Santo_Domingo -69.9 18.48|1325 Hispaniola (cacicados taínos);1337 Hispaniola (cacicados taínos);1349 Hispaniola (cacicados taínos)
Varsóvia 21.01 52.23|1325 Ducado da Mas;1337 Ducado da Mas;1349 Ducado da Mas
Durazzo 19.46 41.33|1325 República de Ven;1337 República de Ven;1349 República de Ven
Faenza 11.88 44.29|1325 Faenza;1337 Faenza;1349 Faenza
Módena 10.93 44.65|1325 Ducado de;1337 Ducado de;1349 Ducado de
Pamplona -1.64 42.81|1325 Reino de Nav;1337 Reino de Nav;1349 Reino de Nav
Tournai 3.39 50.61|1325 Reino da França;1337 Reino da França;1349 Reino da França
Groninga 6.57 53.22|1325 Groninga e;1337 Groninga e;1349 Groninga e
Utrecht 5.12 52.09|1325 Principado-Bispado de Utr;1337 Principado-Bispado de Utr;1349 Principado-Bispado de Utr
Basileia 7.59 47.55|1325 Cidade Livre;1337 Cidade Livre;1349 Cidade Livre
Lugano 8.95 46.01|1325 Ducado de Milão;1337 Ducado de Milão;1349 Ducado de Milão
Kufstein 12.17 47.58|1325 Ducado da Baviera-Lan;1337 Ducado da Baviera-Lan;1349 Ducado da Baviera-Lan
Cleves 6.14 51.79|1325 Ducado de Cle;1337 Ducado de Cle;1349 Ducado de Cle
Düsseldorf 6.78 51.23|1325 Ducados de Jülich e;1337 Ducados de Jülich e;1349 Ducados de Jülich e
Marrakech -7.99 31.63|1325 Emirado de Mar;1337 Emirado de Mar;1349 Emirado de Mar
Orã -0.64 35.7|1325 Reino Zia;1337 Reino Zia;1349 Reino Zia
Bugia 5.07 36.75|1325 Reino Haf;1337 Reino Haf;1349 Reino Haf
Argel 3.02 36.72|1325 Argel (Tha;1337 Argel (Tha;1349 Argel (Tha
Constantina 6.61 36.36|1325 Reino Haf;1337 Reino Haf;1349 Reino Haf
Meca 39.83 21.42|1325 Xerifado de Meca (vas;1337 Xerifado de Meca (vas;1349 Xerifado de Meca (vas
Maraş 36.93 37.58|1325 Beilhique de Dul;1337 Beilhique de Dul;1349 Beilhique de Dul
Adana 35.32 37.0|1325 Beilhique de Ram;1337 Beilhique de Ram;1349 Beilhique de Ram
Diyarbakır 40.24 37.91|1325 Confederação Aq;1337 Confederação Aq;1349 Confederação Aq
Sari 53.06 36.57|1325 Principados do Cás;1337 Principados do Cás;1349 Principados do Cás
Turfan 89.18 42.95|1325 Mogulistão;1337 Mogulistão;1349 Mogulistão
Astracã 48.03 46.35|1325 Grande Horda;1337 Grande Horda;1349 Grande Horda
Gwalior 78.18 26.22|1325 Reino de Gwa;1337 Reino de Gwa;1349 Reino de Gwa
Chanderi 78.14 24.71|1325 Sultanato de Mal;1337 Sultanato de Mal;1349 Sultanato de Mal
Mandu 75.4 22.36|1325 Sultanato de Mal;1337 Sultanato de Mal;1349 Sultanato de Mal
Golconda 78.4 17.38|1325 Sultanato Bah;1337 Sultanato Bah;1349 Sultanato Bah
Sadiya 95.67 27.83|1325 Reino Chu;1337 Reino Chu;1349 Reino Chu
Kalutara 79.96 6.58|1325 Reino de Kotte;1337 Reino de Kotte;1349 Reino de Kotte
Ratnapura 80.4 6.68|1325 Reino de Kotte;1337 Reino de Kotte;1349 Reino de Kotte
Toungoo 96.43 18.94|1325 Reino de Ava;1337 Reino de Ava;1349 Reino de Ava
Pegu 96.48 17.34|1325 Reino de Han;1337 Reino de Han;1349 Reino de Han
Johor Bahru 103.74 1.5|1325 Sultanato de Mal;1337 Sultanato de Mal;1349 Sultanato de Mal
Pasai 97.15 5.1|1325 Reinos do nor;1337 Reinos do nor;1349 Reinos do nor
Muscat 58.55 23.55|1325 Reino de Orm;1337 Reino de Orm;1349 Reino de Orm
Manama 50.55 26.15|1325 Bahrein (Sul;1337 Bahrein (Sul;1349 Bahrein (Sul
Saná 44.2 15.35|1325 Imamato;1337 Imamato;1349 Imamato
Soba 32.68 15.52|1325 Reino de Aló;1337 Reino de Aló;1349 Reino de Aló
Tzintzuntzan -101.58 19.63|1325 Reino Pur;1337 Reino Pur;1349 Reino Pur
Mérida (T'hó) -89.62 20.97|1325 Chakán;1337 Chakán;1349 Chakán
Chichén -88.57 20.68|1325 Cupul;1337 Cupul;1349 Cupul
Chetumal -88.3 18.5|1325 Chetumal;1337 Chetumal;1349 Chetumal
Quito -78.51 -0.22|1325 Império Inca;1337 Império Inca;1349 Império Inca
Lima -77.03 -12.05|1325 Império Inca;1337 Império Inca;1349 Império Inca
Camerino 13.07 43.14|1325 Senhorio de Camerino;1337 Senhorio de Camerino;1349 Senhorio de Camerino
Raigama 80.1 6.7|1325 Reino de Kotte;1337 Reino de Kotte;1349 Reino de Kotte
Cidade_do_México -99.13 19.43|1325 Império Asteca;1337 Império Asteca;1349 Império Asteca
Guatemala -90.73 14.56|1325 América Central (estados maias e outros ;1337 América Central (estados maias e outros ;1349 América Central (estados maias e outros 
Santa_Marta -74.2 11.23|1325 Kogui/Kaggabba;1337 Kogui/Kaggabba;1349 Kogui/Kaggabba
Panamá -79.52 8.98|1325 Povos indígenas;1337 Povos indígenas;1349 Povos indígenas
Taungu 96.43 18.94|1325 Reino de Ava;1337 Reino de Ava;1349 Reino de Ava
Agadir -9.55 30.42|1325 Chefias do Sus;1337 Chefias do Sus;1349 Chefias do Sus
Sana 44.21 15.35|1325 Imamato zaidita do Iêmen;1337 Imamato zaidita do Iêmen;1349 Imamato zaidita do Iêmen
Providência -81.37 13.35|1325 Muíscas e outros povos indígenas;1337 Muíscas e outros povos indígenas;1349 Muíscas e outros povos indígenas
Siak 102.05 0.8|1325 Sultanato de Malaca;1337 Sultanato de Malaca;1349 Sultanato de Malaca
Orenburg 55.1 51.77|1325 Grande Horda Nogai;1337 Grande Horda Nogai;1349 Grande Horda Nogai
Kuala_Selangor 101.28 3.33|1325 Sultanato de Malaca;1337 Sultanato de Malaca;1349 Sultanato de Malaca
Roatán -86.53 16.33|1325 América Central (estados maias e outros ;1337 América Central (estados maias e outros ;1349 América Central (estados maias e outros 
Bejaia 5.07 36.75|1325 Reino Haféssida de Túnis;1337 Reino Haféssida de Túnis;1349 Reino Haféssida de Túnis
Galle 80.22 6.06|1325 Reino de Kotte;1337 Reino de Kotte;1349 Reino de Kotte
Hyderabad-Sind 68.37 25.39|1325 Sind (dinastia Samma);1337 Sind (dinastia Samma);1349 Sind (dinastia Samma)
Ormuz 56.46 27.09|1325 Reino de Ormuz;1337 Reino de Ormuz;1349 Reino de Ormuz
Mossuril 40.6 -14.95|1325 Povos bantos;1337 Povos bantos;1349 Povos bantos
Marraquexe_45 -7.99 31.63|1325 Emirado de Marraquexe (Hintata);1337 Emirado de Marraquexe (Hintata);1349 Emirado de Marraquexe (Hintata)
Sulzbach 11.75 49.5|1325 Ducado da Baviera-Landshut;1337 Ducado da Baviera-Landshut;1349 Ducado da Baviera-Landshut
Elista 44.27 46.31|1325 Grande Horda;1337 Grande Horda;1349 Grande Horda
Mascate 58.55 23.6|1325 Reino de Ormuz;1337 Reino de Ormuz;1349 Reino de Ormuz
Kingston_Jamaica -76.8 18.02|1325 Jamaica (taínos);1337 Jamaica (taínos);1349 Jamaica (taínos)
Skradin 15.93 43.82|1325 Reino da Hungria;1337 Reino da Hungria;1349 Reino da Hungria
Neuburg 11.18 48.73|1325 Ducado da Baviera-Landshut;1337 Ducado da Baviera-Landshut;1349 Ducado da Baviera-Landshut
Cochim 76.26 9.95|1325 Reino de Cochim;1337 Reino de Cochim;1349 Reino de Cochim
Quilon 76.6 8.9|1325 Principados do centro do Kerala (Kayamku;1337 Principados do centro do Kerala (Kayamku;1349 Principados do centro do Kerala (Kayamku
Pungo_Andongo 15.58 -9.67|1325 Povos bantos;1337 Povos bantos;1349 Povos bantos
São_Tomé_de_Meliapor 80.25 13.02|1325 Império de Vijayanagara;1337 Império de Vijayanagara;1349 Império de Vijayanagara
Nojpetén -89.89 16.93|1325 América Central (estados maias e outros ;1337 América Central (estados maias e outros ;1349 América Central (estados maias e outros 
Machilipatnam 81.14 16.19|1325 Reino de Orissa (Gajapati);1337 Reino de Orissa (Gajapati);1349 Reino de Orissa (Gajapati)
Rasht 49.58 37.28|1325 Principados do Cáspio (Gilan e Mazandara;1337 Principados do Cáspio (Gilan e Mazandara;1349 Principados do Cáspio (Gilan e Mazandara
Ouidah 2.09 6.4|1325 Chefias huedás (Savi);1337 Chefias huedás (Savi);1349 Chefias huedás (Savi)
Tiberíades 35.53 32.79|1325 Sultanato Mameluco;1337 Sultanato Mameluco;1349 Sultanato Mameluco
Acre 35.08 32.93|1325 Sultanato Mameluco;1337 Sultanato Mameluco;1349 Sultanato Mameluco
Haifa 34.99 32.82|1325 Sultanato Mameluco;1337 Sultanato Mameluco;1349 Sultanato Mameluco
Girga 31.89 26.34|1325 Sultanato Mameluco;1337 Sultanato Mameluco;1349 Sultanato Mameluco
Mulhouse 7.34 47.75|1325 Cidade Livre Imperial de Mulhouse;1337 Cidade Livre Imperial de Mulhouse;1349 Cidade Livre Imperial de Mulhouse
El_Jadida -8.5 33.25|1325 Emirado de Marraquexe (Hintata);1337 Emirado de Marraquexe (Hintata);1349 Emirado de Marraquexe (Hintata)
Sennar 33.57 13.55|1325 Reino de Alódia (Soba);1337 Reino de Alódia (Soba);1349 Reino de Alódia (Soba)
El_Obeid 30.22 13.18|1325 Reino de Alódia (Soba);1337 Reino de Alódia (Soba);1349 Reino de Alódia (Soba)
Bratislava 17.11 48.15|1325 Reino da Hun;1337 Reino da Hun;1349 Reino da Hun
Cluj 23.6 46.77|1325 Reino da Hun;1337 Reino da Hun;1349 Reino da Hun
Zagreb 15.98 45.81|1325 Reino da Hun;1337 Reino da Hun;1349 Reino da Hun
Bender 29.48 46.83|1325 Principado da Mol;1337 Principado da Mol;1349 Principado da Mol
Náuplia 22.8 37.57|1325 República de Ven;1337 República de Ven;1349 República de Ven
Naxos 25.45 37.07|1325 Ducado de Naxos;1337 Ducado de Naxos;1349 Ducado de Naxos
Florença 11.26 43.77|1325 República de Flo;1337 República de Flo;1349 República de Flo
Casale 8.45 45.13|1325 Marquesado de Mon;1337 Marquesado de Mon;1349 Marquesado de Mon
Mântua 10.79 45.16|1325 Marquesado de Mân;1337 Marquesado de Mân;1349 Marquesado de Mân
Chambéry 5.92 45.57|1325 Ducado de Sab;1337 Ducado de Sab;1349 Ducado de Sab
Lausanne 6.63 46.52|1325 Principado-Bispado de Lau;1337 Principado-Bispado de Lau;1349 Principado-Bispado de Lau
Genebra 6.14 46.2|1325 Principado-Bispado de Gen;1337 Principado-Bispado de Gen;1349 Principado-Bispado de Gen
Nantes -1.55 47.22|1325 Ducado da Bre;1337 Ducado da Bre;1349 Ducado da Bre
Constança 9.18 47.685|1325 Cidade Livre Imperial de Con;1337 Cidade Livre Imperial de Con;1349 Cidade Livre Imperial de Con
Dublin -6.26 53.35|1325 Senhorio da Irl;1337 Senhorio da Irl;1349 Senhorio da Irl
Shamakhi 48.64 40.63|1325 Xirvan;1337 Xirvan;1349 Xirvan
Gaur 88.13 24.87|1325 Sultanato de Bengala;1337 Sultanato de Bengala;1349 Sultanato de Bengala
Hampi 76.46 15.34|1325 Império de Vij;1337 Império de Vij;1349 Império de Vij
Ava 95.98 21.86|1325 Reino de Ava;1337 Reino de Ava;1349 Reino de Ava
Montevidéu -56.1 -34.7|1325 Charruas;1337 Charruas;1349 Charruas
Corrientes -58.7 -27.6|1325 Charruas;1337 Charruas;1349 Charruas
Salto -57.5 -31.4|1325 Charruas;1337 Charruas;1349 Charruas
Pinerolo 7.33 44.88|1325 Ducado de Saboia;1337 Ducado de Saboia;1349 Ducado de Saboia
Gex 6.06 46.33|1325 Ducado de Saboia;1337 Ducado de Saboia;1349 Ducado de Saboia
Thonon 6.48 46.37|1325 Ducado de Saboia;1337 Ducado de Saboia;1349 Ducado de Saboia
Szigetvár 17.8 46.05|1325 Reino da Hungria;1337 Reino da Hungria;1349 Reino da Hungria
Bago 96.48 17.34|1325 Reino de Hanthawaddy (Pegu);1337 Reino de Hanthawaddy (Pegu);1349 Reino de Hanthawaddy (Pegu)
La_Goleta 10.305 36.818|1325 Reino Haféssida de Túnis;1337 Reino Haféssida de Túnis;1349 Reino Haféssida de Túnis
Vilcabamba -73.2 -12.9|1325 Império Inca;1337 Império Inca;1349 Império Inca
Salvador -38.5 -12.97|1325 Povos indígenas;1337 Povos indígenas;1349 Povos indígenas
Bourg 5.23 46.2|1325 Ducado de Saboia;1337 Ducado de Saboia;1349 Ducado de Saboia
Fiľakovo 19.82 48.27|1325 Reino da Hungria;1337 Reino da Hungria;1349 Reino da Hungria
Bourg-en-Bresse 5.23 46.2|1325 Ducado de Saboia;1337 Ducado de Saboia;1349 Ducado de Saboia
Brașov 25.6 45.65|1325 Reino da Hungria;1337 Reino da Hungria;1349 Reino da Hungria
Yangon 96.15 16.8|1325 Reino de Hanthawaddy (Pegu);1337 Reino de Hanthawaddy (Pegu);1349 Reino de Hanthawaddy (Pegu)
Lučenec_Sul 19.66 48.2|1325 Reino da Hungria;1337 Reino da Hungria;1349 Reino da Hungria
Košice 21.26 48.72|1325 Reino da Hungria;1337 Reino da Hungria;1349 Reino da Hungria
Palmares -36.05 -9.17|1325 Povos indígenas;1337 Povos indígenas;1349 Povos indígenas
Jacarta 106.83 -6.18|1325 Reino da Sunda (Pajajaran);1337 Reino da Sunda (Pajajaran);1349 Reino da Sunda (Pajajaran)
Karlsruhe 8.4 49.01|1325 Margraviato de Baden;1337 Margraviato de Baden;1349 Margraviato de Baden
Kassa_Košice 21.26 48.72|1325 Reino da Hungria;1337 Reino da Hungria;1349 Reino da Hungria
Satu_Mare 22.88 47.79|1325 Reino da Hungria;1337 Reino da Hungria;1349 Reino da Hungria
Fenestrelle 7.05 45.04|1325 Ducado de Saboia;1337 Ducado de Saboia;1349 Ducado de Saboia
Lugoj 21.9 45.69|1325 Reino da Hungria;1337 Reino da Hungria;1349 Reino da Hungria
Debrecen 21.63 47.53|1325 Reino da Hungria;1337 Reino da Hungria;1349 Reino da Hungria
Bahawalpur 71.68 29.4|1325 Sultanato de Multan (Langah);1337 Sultanato de Multan (Langah);1349 Sultanato de Multan (Langah)
Ujjain 75.77 23.18|1325 Sultanato de Malwa;1337 Sultanato de Malwa;1349 Sultanato de Malwa
Serang 106.15 -6.15|1325 Reino da Sunda (Pajajaran);1337 Reino da Sunda (Pajajaran);1349 Reino da Sunda (Pajajaran)
Nagykanizsa 16.99 46.45|1325 Reino da Hungria;1337 Reino da Hungria;1349 Reino da Hungria
Vác 19.13 47.78|1325 Reino da Hungria;1337 Reino da Hungria;1349 Reino da Hungria
Şamaxı 48.64 40.63|1325 Xirvan (xirvanxás);1337 Xirvan (xirvanxás);1349 Xirvan (xirvanxás)
Rastatt 8.2 48.86|1325 Margraviato de Baden;1337 Margraviato de Baden;1349 Margraviato de Baden
Cao_Bằng 106.26 22.67|1325 Đại Việt (dinastia Lê);1337 Đại Việt (dinastia Lê);1349 Đại Việt (dinastia Lê)
Hue 107.59 16.46|1325 Đại Việt (dinastia Lê);1337 Đại Việt (dinastia Lê);1349 Đại Việt (dinastia Lê)
Kinsale -8.52 51.71|1325 Senhorio da Irlanda (Inglaterra);1337 Senhorio da Irlanda (Inglaterra);1349 Senhorio da Irlanda (Inglaterra)
Nijni_Novgorod 44.0 56.33|1325 Grão-Principado de Moscou;1337 Grão-Principado de Moscou;1349 Grão-Principado de Moscou
Budapeste_46 19.04 47.5|1325 Reino da Hungria;1337 Reino da Hungria;1349 Reino da Hungria
Székesfehérvár 18.41 47.19|1325 Reino da Hungria;1337 Reino da Hungria;1349 Reino da Hungria
Recife -34.93 -8.06|1325 Povos indígenas;1337 Povos indígenas;1349 Povos indígenas
Stralsund 13.08 54.31|1325 Ducado da Pomerânia;1337 Ducado da Pomerânia;1349 Ducado da Pomerânia
Szczecin 14.55 53.43|1325 Ducado da Pomerânia;1337 Ducado da Pomerânia;1349 Ducado da Pomerânia
Kołobrzeg 15.6 54.15|1325 Ducado da Pomerânia;1337 Ducado da Pomerânia;1349 Ducado da Pomerânia
Lębork 17.75 54.54|1325 Ducado da Pomerânia;1337 Ducado da Pomerânia;1349 Ducado da Pomerânia
Gryfino_leste 14.6 53.25|1325 Ducado da Pomerânia;1337 Ducado da Pomerânia;1349 Ducado da Pomerânia
Sedan 4.94 49.7|1325 Senhorio de Sedan;1337 Senhorio de Sedan;1349 Senhorio de Sedan
Limerick -8.6 52.65|1325 Senhorio da Irlanda (Inglaterra);1337 Senhorio da Irlanda (Inglaterra);1349 Senhorio da Irlanda (Inglaterra)
Galway -8.95 53.3|1325 Senhorio da Irlanda (Inglaterra);1337 Senhorio da Irlanda (Inglaterra);1349 Senhorio da Irlanda (Inglaterra)
Belize -88.2 17.5|1325 Dzuluinicob (província maia);1337 Dzuluinicob (província maia);1349 Dzuluinicob (província maia)
Budapeste_45 19.04 47.5|1325 Reino da Hungria;1337 Reino da Hungria;1349 Reino da Hungria
Bratislava_45 17.11 48.17|1325 Reino da Hungria;1337 Reino da Hungria;1349 Reino da Hungria
Nagapattinam 79.83 10.77|1325 Império de Vijayanagara;1337 Império de Vijayanagara;1349 Império de Vijayanagara
Philippeville 4.54 50.2|1325 Principado-Bispado de Liège;1337 Principado-Bispado de Liège;1349 Principado-Bispado de Liège
Mariembourg 4.52 50.1|1325 Principado-Bispado de Liège;1337 Principado-Bispado de Liège;1349 Principado-Bispado de Liège
Budapeste 19.04 47.5|1325 Reino da Hungria;1337 Reino da Hungria;1349 Reino da Hungria
Komárno 18.13 47.76|1325 Reino da Hungria;1337 Reino da Hungria;1349 Reino da Hungria
Mumbai 72.88 19.07|1325 Sultanato de Guzerate;1337 Sultanato de Guzerate;1349 Sultanato de Guzerate
Padang 100.4 -0.93|1325 Reino de Pagaruyung (Minangkabau);1337 Reino de Pagaruyung (Minangkabau);1349 Reino de Pagaruyung (Minangkabau)
Colônia_do_Sacramento -57.75 -34.42|1325 Charruas, chanás e guaranis;1337 Charruas, chanás e guaranis;1349 Charruas, chanás e guaranis
Bratislava_44 17.11 48.15|1325 Reino da Hungria;1337 Reino da Hungria;1349 Reino da Hungria
Neuchâtel 6.93 47.0|1325 Condado de Neuchâtel;1337 Condado de Neuchâtel;1349 Condado de Neuchâtel
Caracas -66.9 10.48|1325 Povos indígenas;1337 Povos indígenas;1349 Povos indígenas
Rosário -60.65 -32.95|1325 Puelmapu (mapuches, ranqueles e tehuelch;1337 Puelmapu (mapuches, ranqueles e tehuelch;1349 Puelmapu (mapuches, ranqueles e tehuelch
Brod 18.0 45.1|1325 Reino da Hungria;1337 Reino da Hungria;1349 Reino da Hungria
Thane 72.97 19.2|1325 Sultanato de Guzerate;1337 Sultanato de Guzerate;1349 Sultanato de Guzerate
Bassein 72.83 19.37|1325 Sultanato de Guzerate;1337 Sultanato de Guzerate;1349 Sultanato de Guzerate
Santo_Ângelo -54.26 -28.3|1325 Charruas, chanás e guaranis;1337 Charruas, chanás e guaranis;1349 Charruas, chanás e guaranis
Rivera -55.55 -30.9|1325 Charruas, chanás e guaranis;1337 Charruas, chanás e guaranis;1349 Charruas, chanás e guaranis
Masoller -55.19 -31.16|1325 Charruas, chanás e guaranis;1337 Charruas, chanás e guaranis;1349 Charruas, chanás e guaranis
Encarnação -55.87 -27.3|1325 Mbya;1337 Mbya;1349 Mbya
Gondar 37.46 12.6|1325 Abissínia;1337 Abissínia;1349 Abissínia
Quelimane 36.89 -17.88|1325 Povos bantos;1337 Povos bantos;1349 Povos bantos
Antananarivo 47.52 -18.91|1325 Chefias merinas;1337 Chefias merinas;1349 Chefias merinas
La_Paz -68.15 -16.5|1325 Império Inca;1337 Império Inca;1349 Império Inca
Tartu 26.72 58.38|1325 Bispado de Dor;1337 Bispado de Dor;1349 Bispado de Dor
Cēsis 25.27 57.31|1325 Livônia (Ordem;1337 Livônia (Ordem;1349 Livônia (Ordem
Riga 24.11 56.95|1325 Livônia (Ordem/Arcebispado de Riga;1337 Livônia (Ordem/Arcebispado de Riga;1349 Livônia (Ordem/Arcebispado de Riga
Kuressaare 22.49 58.25|1325 Bispado de Ösel;1337 Bispado de Ösel;1349 Bispado de Ösel
Jelgava 23.72 56.65|1325 Livônia (Ordem;1337 Livônia (Ordem;1349 Livônia (Ordem
Vilnius 25.28 54.69|1325 Grão-Ducado da Lit;1337 Grão-Ducado da Lit;1349 Grão-Ducado da Lit
Cracóvia 19.94 50.06|1325 Reino da Pol;1337 Reino da Pol;1349 Reino da Pol
Kazan 49.12 55.79|1325 Canato de Caz;1337 Canato de Caz;1349 Canato de Caz
Ufa 55.97 54.74|1325 Bashk;1337 Bashk;1349 Bashk
Dithmarschen_Heide 9.1 54.2|1325 República de Dith;1337 República de Dith;1349 República de Dith
Kassel 9.48 51.31|1325 Landgraviato de Hesse;1337 Landgraviato de Hesse;1349 Landgraviato de Hesse
Jever 7.9 53.57|1325 Senhorio de Jever;1337 Senhorio de Jever;1349 Senhorio de Jever
Metz 6.18 49.12|1325 Bispados de Metz;1337 Bispados de Metz;1349 Bispados de Metz
Montalcino 11.49 43.06|1325 República de Siena;1337 República de Siena;1349 República de Siena
Quios 26.1 38.37|1325 Quios;1337 Quios;1349 Quios
Ulcinj 19.21 41.93|1325 República de Ven;1337 República de Ven;1349 República de Ven
Lisboa -9.14 38.71|1325 Reino de Portugal;1337 Reino de Portugal;1349 Reino de Portugal
Ahmedabad 72.58 23.02|1325 Sultanato de Guz;1337 Sultanato de Guz;1349 Sultanato de Guz
Colombo 79.86 6.93|1325 Reino de Kotte/Ceilão;1337 Reino de Kotte/Ceilão;1349 Reino de Kotte/Ceilão
Kotte 79.9 6.89|1325 Reino de Kotte;1337 Reino de Kotte;1349 Reino de Kotte
Mrauk-U 93.19 20.59|1325 Reino de Mrauk;1337 Reino de Mrauk;1349 Reino de Mrauk
Chiang_Mai 98.98 18.79|1325 Reino de Lan Na;1337 Reino de Lan Na;1349 Reino de Lan Na
Ayutthaya 100.57 14.35|1325 Reino de Ayutthaya (Sião);1337 Reino de Ayutthaya (Sião);1349 Reino de Ayutthaya (Sião)
Vientiane 102.6 17.97|1325 Reino de Lan Xang;1337 Reino de Lan Xang;1349 Reino de Lan Xang
Mombaça 39.60 -3.95|1325 Sultanato de Mom;1337 Sultanato de Mom;1349 Sultanato de Mom
Gao -0.04 16.27|1325 Império Songai;1337 Império Songai;1349 Império Songai
Temuco -72.6 -38.74|1325 Wallmapu;1337 Wallmapu;1349 Wallmapu
Ehrenbreitstein 7.615 50.365|1325 Eleitorado de Tré;1337 Eleitorado de Tré;1349 Eleitorado de Tré
Reval 24.75 59.44|1325 Livônia (Ordem Teutônica);1337 Livônia (Ordem Teutônica);1349 Livônia (Ordem Teutônica)
Põltsamaa 25.97 58.65|1325 Livônia (Ordem Teutônica);1337 Livônia (Ordem Teutônica);1349 Livônia (Ordem Teutônica)
Udaipur 73.71 24.58|1325 Reinos rajputes (Mewar, Marwar, Amber e ;1337 Reinos rajputes (Mewar, Marwar, Amber e ;1349 Reinos rajputes (Mewar, Marwar, Amber e 
Angol -72.7 -37.8|1325 Wallmapu (mapuches independentes);1337 Wallmapu (mapuches independentes);1349 Wallmapu (mapuches independentes)
Viljandi 25.6 58.36|1325 Livônia (Ordem Teutônica);1337 Livônia (Ordem Teutônica);1349 Livônia (Ordem Teutônica)
Pärnu 24.5 58.39|1325 Bispado de Ösel-Wiek;1337 Bispado de Ösel-Wiek;1349 Bispado de Ösel-Wiek
Amboina 128.18 -3.7|1325 Molucas (Ternate, Tidore e outros);1337 Molucas (Ternate, Tidore e outros);1349 Molucas (Ternate, Tidore e outros)
Mergui 98.6 12.44|1325 Reino de Ayutthaya (Sião);1337 Reino de Ayutthaya (Sião);1349 Reino de Ayutthaya (Sião)
Osorno -73.14 -40.57|1325 Wallmapu (mapuches independentes);1337 Wallmapu (mapuches independentes);1349 Wallmapu (mapuches independentes)
Mirandola 11.07 44.89|1325 Condado de Mirandola;1337 Condado de Mirandola;1349 Condado de Mirandola
Savanur 75.33 14.97|1325 Império de Vijayanagara;1337 Império de Vijayanagara;1349 Império de Vijayanagara
Lassa 91.1 29.65|1325 Tibete (Rinpungpa);1337 Tibete (Rinpungpa);1349 Tibete (Rinpungpa)
Gingee 79.42 12.25|1325 Império de Vijayanagara;1337 Império de Vijayanagara;1349 Império de Vijayanagara
Vellore 79.13 12.92|1325 Império de Vijayanagara;1337 Império de Vijayanagara;1349 Império de Vijayanagara
Vinnytsia 28.47 49.23|1325 Grão-Ducado da Lituânia;1337 Grão-Ducado da Lituânia;1349 Grão-Ducado da Lituânia
Kolar 78.13 13.14|1325 Império de Vijayanagara;1337 Império de Vijayanagara;1349 Império de Vijayanagara
Pereiaslav 31.45 50.07|1325 Grão-Ducado da Lituânia;1337 Grão-Ducado da Lituânia;1349 Grão-Ducado da Lituânia
Chyhyryn 32.66 49.08|1325 Grão-Ducado da Lituânia;1337 Grão-Ducado da Lituânia;1349 Grão-Ducado da Lituânia
Bratslav 28.94 48.82|1325 Grão-Ducado da Lituânia;1337 Grão-Ducado da Lituânia;1349 Grão-Ducado da Lituânia
Bila_Tserkva 30.11 49.8|1325 Grão-Ducado da Lituânia;1337 Grão-Ducado da Lituânia;1349 Grão-Ducado da Lituânia
Kyiv 30.52 50.45|1325 Grão-Ducado da Lituânia;1337 Grão-Ducado da Lituânia;1349 Grão-Ducado da Lituânia
Poltava 34.55 49.59|1325 Grão-Ducado da Lituânia;1337 Grão-Ducado da Lituânia;1349 Grão-Ducado da Lituânia
Madras 80.27 13.08|1325 Império de Vijayanagara;1337 Império de Vijayanagara;1349 Império de Vijayanagara
Gurramkonda 78.58 13.78|1325 Império de Vijayanagara;1337 Império de Vijayanagara;1349 Império de Vijayanagara
Kadapa 78.82 14.47|1325 Império de Vijayanagara;1337 Império de Vijayanagara;1349 Império de Vijayanagara
Arcot 79.33 12.9|1325 Império de Vijayanagara;1337 Império de Vijayanagara;1349 Império de Vijayanagara
Mangalore 74.86 12.88|1325 Império de Vijayanagara;1337 Império de Vijayanagara;1349 Império de Vijayanagara
Minsk 27.57 53.9|1325 Grão-Ducado da Lituânia;1337 Grão-Ducado da Lituânia;1349 Grão-Ducado da Lituânia
Thanjavur 79.13 10.79|1325 Império de Vijayanagara;1337 Império de Vijayanagara;1349 Império de Vijayanagara
Hofuf 49.58 25.38|1325 Tribos árabes;1337 Tribos árabes;1349 Tribos árabes
Ramanathapuram 78.83 9.37|1325 Império de Vijayanagara;1337 Império de Vijayanagara;1349 Império de Vijayanagara
Nikopol 34.4 47.57|1325 Campos Selvagens (estepe);1337 Campos Selvagens (estepe);1349 Campos Selvagens (estepe)
Surat 72.83 21.2|1325 Sultanato de Guzerate;1337 Sultanato de Guzerate;1349 Sultanato de Guzerate
Bharuch 72.99 21.7|1325 Sultanato de Guzerate;1337 Sultanato de Guzerate;1349 Sultanato de Guzerate
Savannah -81.09 32.08|1325 Chefias mississipianas (Coosa e outras);1337 Chefias mississipianas (Coosa e outras);1349 Chefias mississipianas (Coosa e outras)
Pensacola -87.2 30.42|1325 None;1337 None;1349 None
Rajpipla 73.5 21.87|1325 Sultanato de Guzerate;1337 Sultanato de Guzerate;1349 Sultanato de Guzerate
Jaipur 75.79 26.91|1325 Reinos rajputes (Mewar, Marwar, Amber e ;1337 Reinos rajputes (Mewar, Marwar, Amber e ;1349 Reinos rajputes (Mewar, Marwar, Amber e 
Tiruchirappalli 78.7 10.8|1325 Império de Vijayanagara;1337 Império de Vijayanagara;1349 Império de Vijayanagara
Karikal 79.83 10.92|1325 Império de Vijayanagara;1337 Império de Vijayanagara;1349 Império de Vijayanagara
Mysore 76.64 12.3|1325 Império de Vijayanagara;1337 Império de Vijayanagara;1349 Império de Vijayanagara
Bednur 75.03 13.82|1325 Império de Vijayanagara;1337 Império de Vijayanagara;1349 Império de Vijayanagara
Gorkha 84.63 28.0|1325 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1337 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1349 Reinos Chaubisi (Lamjung, Tanahun, Palpa
Chitradurga 76.4 14.23|1325 Império de Vijayanagara;1337 Império de Vijayanagara;1349 Império de Vijayanagara
Montgomery -86.3 32.38|1325 Chefias mississipianas (Coosa e outras);1337 Chefias mississipianas (Coosa e outras);1349 Chefias mississipianas (Coosa e outras)
Mendoza -68.84 -32.89|1325 Puelmapu (mapuches, ranqueles e tehuelch;1337 Puelmapu (mapuches, ranqueles e tehuelch;1349 Puelmapu (mapuches, ranqueles e tehuelch
Ferrara 11.62 44.84|1325 Ducado de Ferrara;1337 Ducado de Ferrara;1349 Ducado de Ferrara
Akhaltsikhe 42.98 41.64|1325 Atabegado;1337 Atabegado;1349 Atabegado
Burhanpur 76.23 21.31|1325 Sultanato de Kha;1337 Sultanato de Kha;1349 Sultanato de Kha
Huế 107.59 16.46|1325 Đại Việt (din;1337 Đại Việt (din;1349 Đại Việt (din
Luanda 13.24 -8.84|1325 Reino do Congo;1337 Reino do Congo;1349 Reino do Congo
San_Luis_Potosí -100.98 22.15|1325 Grande Chich;1337 Grande Chich;1349 Grande Chich
Aquisgrano_Rheinberg 6.6 51.55|1325 Eleitorado de Col;1337 Eleitorado de Col;1349 Eleitorado de Col
Göttingen 9.93 51.53|1325 Principado de Cal;1337 Principado de Cal;1349 Principado de Cal
Osterode 10.25 51.73|1325 Principado de Gru;1337 Principado de Gru;1349 Principado de Gru
Rheinberg 6.6 51.55|1325 Eleitorado de Colônia;1337 Eleitorado de Colônia;1349 Eleitorado de Colônia
Hetu_Ala 124.87 41.7|1325 Tribos jurchéns;1337 Tribos jurchéns;1349 Tribos jurchéns
Hanôver 9.73 52.37|1325 Principado de Calenberg-Göttingen;1337 Principado de Calenberg-Göttingen;1349 Principado de Calenberg-Göttingen
Bogor 106.8 -6.6|1325 Reino da Sunda (Pajajaran);1337 Reino da Sunda (Pajajaran);1349 Reino da Sunda (Pajajaran)
Olivença -7.1 38.68|1325 Reino de Portugal;1337 Reino de Portugal;1349 Reino de Portugal
Fort-Dauphin 46.98 -25.0|1325 Povos e chefias de Madagascar;1337 Povos e chefias de Madagascar;1349 Povos e chefias de Madagascar
Santa_Fé -105.94 35.69|1325 Pewa;1337 Pewa;1349 Pewa
Québec -71.21 46.81|1325 Caçadores-coletores da floresta subártic;1337 Caçadores-coletores da floresta subártic;1349 Caçadores-coletores da floresta subártic
Kumasi -1.62 6.69|1325 Estados acãs do interior;1337 Estados acãs do interior;1349 Estados acãs do interior
El_Fasher 25.35 13.63|1325 Reino Tunjur (Darfur);1337 Reino Tunjur (Darfur);1349 Reino Tunjur (Darfur)
Abomei 1.99 7.19|1325 Chefias do planalto de Abomé;1337 Chefias do planalto de Abomé;1349 Chefias do planalto de Abomé
Londres -0.13 51.5|1325 Reino da Ing;1337 Reino da Ing;1349 Reino da Ing
Vercelli 8.42 45.32|1325 Ducado de Sab;1337 Ducado de Sab;1349 Ducado de Sab
Donauwörth 10.78 48.72|1325 Cidade Livre de Don;1337 Cidade Livre de Don;1349 Cidade Livre de Don
Asirgarh 76.29 21.47|1325 Sultanato de Kha;1337 Sultanato de Kha;1349 Sultanato de Kha
Agartala 91.28 23.83|1325 Reino de Trip;1337 Reino de Trip;1349 Reino de Trip
Shigatse 88.88 29.27|1325 Tibete;1337 Tibete;1349 Tibete
Shenyang 123.43 41.8|1325 Dinastia Ming;1337 Dinastia Ming;1349 Dinastia Ming
Tainan 120.2 23.0|1325 Povos indígenas de T/Povos aborígenes;1337 Povos indígenas de T/Povos aborígenes;1349 Povos indígenas de T/Povos aborígenes
Benguela 13.4 -12.58|1325 Povos bantos;1337 Povos bantos;1349 Povos bantos
Arguim -16.45 20.6|1325 Arguim (P;1337 Arguim (P;1349 Arguim (P
Yeniseysk 92.17 58.45|1325 Povos da Sibéria (evenques, iacutos, sam;1337 Povos da Sibéria (evenques, iacutos, sam;1349 Povos da Sibéria (evenques, iacutos, sam
Annapolis_Royal -65.4 44.75|1325 Mi'kma'ki (mi'kmaq);1337 Mi'kma'ki (mi'kmaq);1349 Mi'kma'ki (mi'kmaq)
Port_Royal_Acádia -65.5 44.75|1325 Mi'kma'ki (mi'kmaq);1337 Mi'kma'ki (mi'kmaq);1349 Mi'kma'ki (mi'kmaq)
Port_Royal -65.5 44.75|1325 Mi'kma'ki (mi'kmaq);1337 Mi'kma'ki (mi'kmaq);1349 Mi'kma'ki (mi'kmaq)
Georgetown -58.16 6.81|1325 Povos indígenas;1337 Povos indígenas;1349 Povos indígenas
Fushun 123.92 41.87|1325 Dinastia Ming;1337 Dinastia Ming;1349 Dinastia Ming
Bone 120.25 -4.54|1325 Reino de Bone;1337 Reino de Bone;1349 Reino de Bone
Frankenthal 8.35 49.53|1325 Eleitorado do Pal;1337 Eleitorado do Pal;1349 Eleitorado do Pal
Amberg 11.86 49.44|1325 Eleitorado do Palatinado;1337 Eleitorado do Palatinado;1349 Eleitorado do Palatinado
Mogúncia 8.27 50.0|1325 Eleitorado de Mog;1337 Eleitorado de Mog;1349 Eleitorado de Mog
Würzburg 9.93 49.79|1325 Principado-Bispado de W;1337 Principado-Bispado de W;1349 Principado-Bispado de W
Magdeburgo 11.63 52.13|1325 Arcebispado de Mag;1337 Arcebispado de Mag;1349 Arcebispado de Mag
Wismar 11.46 53.89|1325 Ducado de Meck;1337 Ducado de Meck;1349 Ducado de Meck
Güstrow 12.18 53.8|1325 Ducado de Meck;1337 Ducado de Meck;1349 Ducado de Meck
Bremervörde 9.14 53.48|1325 Príncipe-Arc;1337 Príncipe-Arc;1349 Príncipe-Arc
Aarhus 10.15 56.16|1325 Dinamarca-N;1337 Dinamarca-N;1349 Dinamarca-N
La_Rochelle -1.15 46.16|1325 Reino da França;1337 Reino da França;1349 Reino da França
Tsaparang 79.67 31.48|1325 Reino de Guge;1337 Reino de Guge;1349 Reino de Guge
Kaiyuan 124.04 42.54|1325 Dinastia Ming;1337 Dinastia Ming;1349 Dinastia Ming
Jinzhou 121.13 41.1|1325 Dinastia Ming;1337 Dinastia Ming;1349 Dinastia Ming
Keelung 121.74 25.13|1325 Povos indígenas de T/Povos aborígenes;1337 Povos indígenas de T/Povos aborígenes;1349 Povos indígenas de T/Povos aborígenes
Ilha_de_Moçambique 40.72 -15.03|1325 *;1337 *;1349 *
Plymouth_MA -70.67 41.96|1325 Povos algonquinos do litoral (powhatans,;1337 Povos algonquinos do litoral (powhatans,;1349 Povos algonquinos do litoral (powhatans,
Boston -71.06 42.36|1325 Povos algonquinos do litoral (powhatans,;1337 Povos algonquinos do litoral (powhatans,;1349 Povos algonquinos do litoral (powhatans,
Nova_Amsterdã -73.98 40.75|1325 Lenapes;1337 Lenapes;1349 Lenapes
Yakutsk 129.73 62.03|1325 Povos da Sibéria (evenques, iacutos, sam;1337 Povos da Sibéria (evenques, iacutos, sam;1349 Povos da Sibéria (evenques, iacutos, sam
Landau 8.12 49.2|1325 Cidade Livre de Land;1337 Cidade Livre de Land;1349 Cidade Livre de Land
Quilengues 14.08 -14.08|1325 Povos bantos;1337 Povos bantos;1349 Povos bantos
Caconda 15.06 -13.74|1325 Povos bantos;1337 Povos bantos;1349 Povos bantos
Colmar 7.36 48.08|1325 Alsácia (bispado de Estrasburgo, Décapol;1337 Alsácia (bispado de Estrasburgo, Décapol;1349 Alsácia (bispado de Estrasburgo, Décapol
Philippsburg 8.45 49.23|1325 Principado-Bispado de Esp;1337 Principado-Bispado de Esp;1349 Principado-Bispado de Esp
Tobago -60.7 11.23|1325 Tobago (caribes);1337 Tobago (caribes);1349 Tobago (caribes)
Erfurt 11.03 50.98|1325 Cidade de E;1337 Cidade de E;1349 Cidade de E
Mannheim 8.47 49.49|1325 Eleitorado do Palatinado;1337 Eleitorado do Palatinado;1349 Eleitorado do Palatinado
Saarbrücken 7.0 49.24|1325 Condados de Nassau;1337 Condados de Nassau;1349 Condados de Nassau
Nova_York -73.95 40.72|1325 Lenapes;1337 Lenapes;1349 Lenapes
Braunau 13.04 48.26|1325 Ducado da Baviera;1337 Ducado da Baviera;1349 Ducado da Baviera
Montreal_ -73.6 45.5|1325 Caçadores-coletores da floresta subártic;1337 Caçadores-coletores da floresta subártic;1349 Caçadores-coletores da floresta subártic
Frankfurt 8.68 50.11|1325 Cidade Livre;1337 Cidade Livre;1349 Cidade Livre
Urumqi 87.6 43.8|1325 Oirates (dörbetes, torgutes, khoshut e z;1337 Oirates (dörbetes, torgutes, khoshut e z;1349 Oirates (dörbetes, torgutes, khoshut e z
Montreal -73.57 45.5|1325 Caçadores-coletores da floresta subártic;1337 Caçadores-coletores da floresta subártic;1349 Caçadores-coletores da floresta subártic
Pointe-à-Pitre -61.53 16.24|1325 Caribes;1337 Caribes;1349 Caribes
Kinmen 118.37 24.45|1325 Dinastia Ming;1337 Dinastia Ming;1349 Dinastia Ming
Hong_Kong 114.15 22.35|1325 Dinastia Ming;1337 Dinastia Ming;1349 Dinastia Ming
Palembang 104.75 -2.98|1325 Reino de Palembang;1337 Reino de Palembang;1349 Reino de Palembang
Guastalla 10.65 44.92|1325 Condado de Gua;1337 Condado de Gua;1349 Condado de Gua
Halberstadt 11.05 51.9|1325 Principado-Bispado de Halb;1337 Principado-Bispado de Halb;1349 Principado-Bispado de Halb
Dege 98.58 31.81|1325 Kham;1337 Kham;1349 Kham
Guiyang 106.7 26.6|1325 Dinastia Ming;1337 Dinastia Ming;1349 Dinastia Ming
Guilin 110.28 25.28|1325 Dinastia Ming;1337 Dinastia Ming;1349 Dinastia Ming
Zhoushan 122.1 30.05|1325 Dinastia Ming;1337 Dinastia Ming;1349 Dinastia Ming
Xiamen_45 118.1 24.5|1325 Dinastia Ming;1337 Dinastia Ming;1349 Dinastia Ming
Santa_Cruz_45 -64.75 17.73|1325 None;1337 None;1349 None
Xiamen 118.1 24.47|1325 Dinastia Ming;1337 Dinastia Ming;1349 Dinastia Ming
Santa_Cruz -64.75 17.73|1325 None;1337 None;1349 None
Bremen_Stade 9.47 53.6|1325 Príncipe-Arcebispado d;1337 Príncipe-Arcebispado d;1349 Príncipe-Arcebispado d
Nizhnekolymsk 160.9 68.5|1325 Povos da Sibéria (even;1337 Povos da Sibéria (even;1349 Povos da Sibéria (even
Xining 101.77 36.62|1325 Dinastia Ming;1337 Dinastia Ming;1349 Dinastia Ming
Castries -60.99 14.01|1325 Caribes;1337 Caribes;1349 Caribes
Richmond -77.44 37.54|1325 Povos algonquinos do l;1337 Povos algonquinos do l;1349 Povos algonquinos do l
Aberdeen -2.15 57.15|1325 Reino da Esc;1337 Reino da Esc;1349 Reino da Esc
Orange 4.81 44.14|1325 Principado de Or;1337 Principado de Or;1349 Principado de Or
Copenhague_45 12.53 55.67|1325 Dinamarca-N;1337 Dinamarca-N;1349 Dinamarca-N
Trondheim 10.4 63.4|1325 Dinamarca-N;1337 Dinamarca-N;1349 Dinamarca-N
Chita 113.5 52.05|1325 Transba;1337 Transba;1349 Transba
Ha_Tinh 105.88 18.34|1325 Đại Việt (d;1337 Đại Việt (d;1349 Đại Việt (d
Cidade_do_Cabo 18.45 -33.95|1325 Povos cois;1337 Povos cois;1349 Povos cois
Paramaribo -55.2 5.82|1325 Povos da Gui;1337 Povos da Gui;1349 Povos da Gui
Erie_PA -80.08 42.1|1325 Eries;1337 Eries;1349 Eries
Nerchinsk 116.55 51.98|1325 Transbai;1337 Transbai;1349 Transbai
Caiena -52.33 4.92|1325 Povos da Gui;1337 Povos da Gui;1349 Povos da Gui
Perth -3.43 56.4|1325 Reino da Esc;1337 Reino da Esc;1349 Reino da Esc
Saint-Louis -16.5 16.03|1325 Povos e che;1337 Povos e che;1349 Povos e che
Heraclião 25.13 35.33|1325 República de V;1337 República de V;1349 República de V
Dinant 4.92 50.255|1325 Principado-Bispado de L;1337 Principado-Bispado de L;1349 Principado-Bispado de L
Estrasburgo 7.75 48.58|1325 Cidade Livre;1337 Cidade Livre;1349 Cidade Livre
Zweibrücken 7.36 49.25|1325 Ducado do Pal;1337 Ducado do Pal;1349 Ducado do Pal
Halle 11.97 51.48|1325 Arcebispado;1337 Arcebispado;1349 Arcebispado
Brunsvique 10.52 52.27|1325 Cidade de B;1337 Cidade de B;1349 Cidade de B
Oldenburg 8.21 53.14|1325 Condado de Old;1337 Condado de Old;1349 Condado de Old
Khotyn 26.49 48.51|1325 Principado da Mol;1337 Principado da Mol;1349 Principado da Mol
Hualien 121.55 23.98|1325 Povos indígenas de T;1337 Povos indígenas de T;1349 Povos indígenas de T
Guam 144.79 13.45|1325 Guam (c;1337 Guam (c;1349 Guam (c
Filadélfia -75.17 39.98|1325 Lenapes;1337 Lenapes;1349 Lenapes
Cafayate -65.98 -26.07|1325 Vales;1337 Vales;1349 Vales
Ayawaso -0.28 5.68|1325 Reino de Acra;1337 Reino de Acra;1349 Reino de Acra
Bulawayo 28.58 -20.15|1325 Reino de Butua;1337 Reino de Butua;1349 Reino de Butua
Dubrovnik 18.1 42.65|1325 República de Rag;1337 República de Rag;1349 República de Rag
Iași 27.59 47.16|1325 Principado da Mol;1337 Principado da Mol;1349 Principado da Mol
Abakan 91.4 53.7|1325 Quirguizes;1337 Quirguizes;1349 Quirguizes
Saigon 106.7 10.78|1325 Reino do Camb;1337 Reino do Camb;1349 Reino do Camb
Havana -82.38 23.13|1325 Cuba/Capitania;1337 Cuba/Capitania;1349 Cuba/Capitania
Hotin 26.49 48.51|1325 Principado da Moldávia;1337 Principado da Moldávia;1349 Principado da Moldávia
Petropavlovsk-Kamchatski 158.65 53.02|1325 Itelmenes;1337 Itelmenes;1349 Itelmenes
Bencoolen 102.26 -3.8|1325 Sumatra;1337 Sumatra;1349 Sumatra
Lexington -84.5 38.04|1325 Vale do Ohio;1337 Vale do Ohio;1349 Vale do Ohio
Columbus -83.0 39.96|1325 Vale do Ohio;1337 Vale do Ohio;1349 Vale do Ohio
Barcelonnette 6.65 44.39|1325 Ducado de Sab;1337 Ducado de Sab;1349 Ducado de Sab
Liège 5.57 50.64|1325 Principado-Bispado de Liège;1337 Principado-Bispado de Liège;1349 Principado-Bispado de Liège
Celle 10.08 52.62|1325 Principado de Lun;1337 Principado de Lun;1349 Principado de Lun
Quedlinburg 11.15 51.79|1325 Estados men;1337 Estados men;1349 Estados men
Nordhausen 10.79 51.5|1325 Estados men;1337 Estados men;1349 Estados men
Paramushir 155.8 50.35|1325 Ainus;1337 Ainus;1349 Ainus
Simushir 152.0 47.0|1325 Ainus;1337 Ainus;1349 Ainus
Kunashir 145.9 44.15|1325 Ainus;1337 Ainus;1349 Ainus
Kythira 23.0 36.2|1325 República de Ven;1337 República de Ven;1349 República de Ven
Nassau -77.35 25.06|1325 Bahamas;1337 Bahamas;1349 Bahamas
Ha_Tien 104.49 10.38|1325 Reino do Cam;1337 Reino do Cam;1349 Reino do Cam
Champasak 105.87 14.89|1325 Reino de Lan;1337 Reino de Lan;1349 Reino de Lan
Anadyr 177.0 64.8|1325 Chukotka;1337 Chukotka;1349 Chukotka
Barnaul 83.77 53.35|1325 Altai;1337 Altai;1349 Altai
Iqaluit -68.52 63.75|1325 Inuítes;1337 Inuítes;1349 Inuítes
Kuujjuaq -68.4 58.1|1325 Innus;1337 Innus;1349 Innus
Hanau 8.92 50.13|1325 Condado de Han;1337 Condado de Han;1349 Condado de Han
Craiova 23.8 44.32|1325 Principado da Val;1337 Principado da Val;1349 Principado da Val
Trivandrum 76.94 8.52|1325 Reino de Ven;1337 Reino de Ven;1349 Reino de Ven
Bhawanipatna 83.16 19.91|1325 Reino de Kal;1337 Reino de Kal;1349 Reino de Kal
Vĩnh_Long 105.97 10.25|1325 Reino do Cam;1337 Reino do Cam;1349 Reino do Cam
Cần_Thơ 105.78 10.04|1325 Reino do Cam;1337 Reino do Cam;1349 Reino do Cam
Allada 2.15 6.66|1325 Reino de All;1337 Reino de All;1349 Reino de All
Labé -12.28 11.32|1325 Povos;1337 Povos;1349 Povos
Riad 46.72 24.63|1325 Tribos;1337 Tribos;1349 Tribos
Natchez -91.4 31.56|1325 Natchez;1337 Natchez;1349 Natchez
Vila_Boa_de_Goiás -50.14 -15.93|1325 Povos;1337 Povos;1349 Povos
Nuuk -51.74 64.18|1325 Groenlândia (in;1337 Groenlândia (in;1349 Groenlândia (in
Swellendam 20.44 -34.02|1325 Povos coi;1337 Povos coi;1349 Povos coi
Bakhchysarai 33.86 44.75|1325 Canato da Crim;1337 Canato da Crim;1349 Canato da Crim
Kottayam 76.52 9.59|1325 Principados do c;1337 Principados do c;1349 Principados do c
Ras_al-Khaimah 55.96 25.78|1325 Xeicados;1337 Xeicados;1349 Xeicados
Kyebi -0.55 6.17|1325 Estados ak;1337 Estados ak;1349 Estados ak
Rio_Grande -52.1 -32.03|1325 Povos/Charrua/Minuano;1337 Povos/Charrua/Minuano;1349 Povos/Charrua/Minuano
Nioro -9.59 15.23|1325 Povos/Tribos;1337 Povos/Tribos;1349 Povos/Tribos
Porto_Alegre -51.23 -30.03|1325 Povos;1337 Povos;1349 Povos
Syracuse -76.15 43.05|1325 Confederação Haud;1337 Confederação Haud;1349 Confederação Haud
Echota -84.2 35.5|1325 Nação Cher;1337 Nação Cher;1349 Nação Cher
Victoria_SC 55.45 -4.62|1325 */-;1337 */-;1349 */-
Port_Stanley -59.79 -51.52|1325 */-/Ilhas Mal;1337 */-/Ilhas Mal;1349 */-/Ilhas Mal
Veneza 12.33 45.44|1325 República de Ven;1337 República de Ven;1349 República de Ven
Roma 12.48 41.89|1325 Estados Papais;1337 Estados Papais;1349 Estados Papais
Salzburgo 13.04 47.8|1325 Principado-Arce;1337 Principado-Arce;1349 Principado-Arce
Nuremberg 11.08 49.45|1325 Cidade Livre Imperial de Nur;1337 Cidade Livre Imperial de Nur;1349 Cidade Livre Imperial de Nur
Hamburgo 10.0 53.55|1325 Cidade Livre;1337 Cidade Livre;1349 Cidade Livre
Douglas -4.48 54.15|1325 Senhorio de Man;1337 Senhorio de Man;1349 Senhorio de Man
Melitopol 35.37 46.85|1325 Canato da Cri;1337 Canato da Cri;1349 Canato da Cri
Leh 77.58 34.16|1325 Reino de Lad;1337 Reino de Lad;1349 Reino de Lad
Bhuj 69.67 23.25|1325 Reino de Kut;1337 Reino de Kut;1349 Reino de Kut
Ranchi 85.33 23.36|1325 Chefias;1337 Chefias;1349 Chefias
Jabalpur 79.95 23.17|1325 Reino de Gar;1337 Reino de Gar;1349 Reino de Gar
Jagdalpur 82.02 19.08|1325 Reino de Bas;1337 Reino de Bas;1349 Reino de Bas
Jumla 82.18 29.27|1325 Reinos Bai;1337 Reinos Bai;1349 Reinos Bai
Almora 79.66 29.6|1325 Reino de Kum;1337 Reino de Kum;1349 Reino de Kum
Imphal 93.94 24.81|1325 Reino de Man;1337 Reino de Man;1349 Reino de Man
Bangcoc 100.5 13.75|1325 Reino de Ayu;1337 Reino de Ayu;1349 Reino de Ayu
Patani 101.27 6.87|1325 Reino de Ayu/Sultanato de Pat;1337 Reino de Ayu/Sultanato de Pat;1349 Reino de Ayu/Sultanato de Pat
Phnom_Penh 104.92 11.56|1325 Reino do Cam;1337 Reino do Cam;1349 Reino do Cam
Penang 100.33 5.41|1325 Kedah;1337 Kedah;1349 Kedah
Banyuwangi 114.37 -8.22|1325 Reino de Bla;1337 Reino de Bla;1349 Reino de Bla
Naha 127.68 26.21|1325 Reino de Ry/Reino das Ry/Ryukyu;1337 Reino de Ry/Reino das Ry/Ryukyu;1349 Reino de Ry/Reino das Ry/Ryukyu
Murzuq 13.92 25.92|1325 Fezzan;1337 Fezzan;1349 Fezzan
Kilwa 39.51 -8.96|1325 Sultanato de Kil;1337 Sultanato de Kil;1349 Sultanato de Kil
Oió 3.93 7.85|1325 Império de Oió;1337 Império de Oió;1349 Império de Oió
Kano 8.52 12.0|1325 Estados hau;1337 Estados hau;1349 Estados hau
Graaff-Reinet 24.53 -32.25|1325 Povos/Khoi/San;1337 Povos/Khoi/San;1349 Povos/Khoi/San
Chattanooga -85.31 35.05|1325 Reserva/Nação Che;1337 Reserva/Nação Che;1349 Reserva/Nação Che
San_Francisco -122.42 37.77|1325 */-;1337 */-;1349 */-
San_Diego -117.16 32.72|1325 */-;1337 */-;1349 */-
Kingston -76.79 17.97|1325 Jamaica/Índias Ocid;1337 Jamaica/Índias Ocid;1349 Jamaica/Índias Ocid
Sydney 151.21 -33.87|1325 Povos;1337 Povos;1349 Povos
Alice_Springs 133.88 -23.7|1325 Arrernte;1337 Arrernte;1349 Arrernte
Auckland 174.76 -36.85|1325 Nova Zel;1337 Nova Zel;1349 Nova Zel
Honolulu -157.86 21.31|1325 Reino/Reinos/Ilhas Hav;1337 Reino/Reinos/Ilhas Hav;1349 Reino/Reinos/Ilhas Hav
Papeete -149.57 -17.54|1325 Taiti/Reino/Povos;1337 Taiti/Reino/Povos;1349 Taiti/Reino/Povos'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in re.split(r';(?! )',r):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q in('-','*None') if x in('*','-') else q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
