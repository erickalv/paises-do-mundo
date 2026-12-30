"""Prova do bloco 1100-1124: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades68.py [b68-formas.json]"""
import json,re,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b68-formas.json')); S=[s for s in S if s['y0']<=1885]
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
T='''Paris 2.35 48.86|1100 Reino da Fra;1124 Reino da Fra
Rouen 1.1 49.44|1104 Normandia (Rob;1106 Normandia (Hen;1124 Normandia (Hen
Le_Mans .2 48.0|1109 Condado do Maine (Eli;1110 Condado de Anjou (Fulco V
Angers -.55 47.47|1108 Condado de Anjou (Fulco IV;1109 Condado de Anjou (Fulco V;1124 Condado de Anjou (Fulco V
Bordeaux -.58 44.84|1100 Ducado da Aquitânia (Guilherme IX;1124 Ducado da Aquitânia (Guilherme IX
Arras 2.77 50.29|1110 Condado de Flandres (Rob;1111 Condado de Flandres (Bal;1118 Condado de Flandres (Bal;1119 Condado de Flandres (Car
Rennes -1.68 48.11|1111 Ducado da Bretanha (Ala;1112 Ducado da Bretanha (Con
Toulouse 1.44 43.6|1107 Condado de Toulouse (Ber;1112 Condado de Toulouse (Afo;1114 Condado de Toulouse (Gui;1124 Condado de Toulouse (Afo
Aix 5.45 43.53|1111 Condado da Provença (Ger;1112 Condado da Provença (Rai
Besançon 6.02 47.24|1100 Franco-Condado (Gui;1124 Franco-Condado (Gui
Londres -.12 51.5|1100 Reino da Inglaterra (Hen;1124 Reino da Inglaterra (Hen
Carlisle -2.94 54.89|1100 Reino da Ing;1124 Reino da Ing
Edimburgo -3.19 55.95|1100 Reino da Esc;1124 Reino da Esc
Elgin -3.32 57.62|1100 Moray;1124 Moray
Wigtown -4.6 54.88|1100 Galloway;1124 Galloway
Stornoway -6.38 58.21|1102 Reino das Ilhas (Mag;1103 Reino das Ilhas;1124 Reino das Ilhas
Dublin -6.3 53.35|1124 Reino de Dub
Galway -8.9 53.3|1100 Reinos ga;1124 Reinos ga
Caernarfon -4.27 53.14|1100 Gwynedd (Gru;1124 Gwynedd (Gru
Munique 11.58 48.14|1100 Ducado da Baviera (Welf I);1101 Ducado da Baviera (Welf II;1119 Ducado da Baviera (Welf II;1120 Ducado da Baviera (Hen
Viena 16.37 48.21|1100 Marca da Áustria (Leopoldo III;1124 Marca da Áustria (Leopoldo III
Graz 15.44 47.07|1121 Marca da Estíria (Ota;1122 Marca da Estíria (Leo
Meissen 13.47 51.16|1122 Marca de Meissen (con;1123 Marca de Meissen (Con
Brandemburgo 12.55 52.41|1100 Hevélios;1124 Hevélios
Schwerin 11.41 53.63|1100 Obotritas (Hen;1124 Obotritas (Hen
Arkona 13.4 54.55|1100 Rügen;1124 Rügen
Praga 14.42 50.09|1100 Ducado da Boê;1124 Ducado da Boê
Cracóvia 19.94 50.06|1101 Polônia (Lad;1102 Polônia (Bol;1124 Polônia (Bol
Poznań 16.93 52.41|1101 Polônia (Lad;1102 Grande Polônia;1105 Grande Polônia;1107 Polônia (Bol
Szczecin 14.55 53.43|1100 Pomerânios;1124 Ducado da Pom
Gdańsk 18.65 54.35|1100 Pomerélia;1120 Polônia (Bol
Kiev 30.52 50.45|1112 Rus de Kiev (Svi;1113 Rus de Kiev (Vla;1124 Rus de Kiev (Vla
Pereiaslavl 31.45 50.07|1112 Terras de Vlad;1113 Rus de Kiev (Vla
Novgorod 31.28 58.52|1112 Terras de Vlad;1113 Rus de Kiev (Vla
Volodymyr 24.32 50.85|1100 Rus de Kiev (Svi;1112 Rus de Kiev (Svi;1119 Rus de Kiev (Vla
Polotsk 28.79 55.49|1100 Principado de Pol;1124 Principado de Pol
Minsk 27.56 53.9|1101 Principado de Min;1118 Principado de Min;1119 Rus de Kiev (Vla
Chernihiv 31.29 51.49|1100 Chernigov;1124 Chernigov
Peremyshl 22.77 49.78|1100 Peremyshl;1124 Peremyshl
Palermo 13.36 38.12|1100 Condado da Sicília (Rogério I);1101 Condado da Sicília (Sim;1104 Condado da Sicília (Sim;1105 Condado da Sicília (Rogério II
Salerno 14.77 40.68|1110 Ducado da Apúlia (Rog;1111 Ducado da Apúlia (Gui
Taranto 17.23 40.47|1110 Principado de Taranto (Boemundo I);1111 Principado de Taranto (Boemundo II
Bari 16.87 41.12|1110 Principado de Tar;1118 Bari
Cápua 14.21 41.11|1105 Principado de Cápua (Ric;1106 Principado de Cápua (Rob;1120 Principado de Cápua (Jor
Nápoles 14.25 40.85|1100 Ducado de Náp;1124 Ducado de Náp
Florença 11.25 43.77|1100 Toscana e Can;1114 Toscana e Can;1115 República de Flor
Veneza 12.33 45.44|1100 República de Ven;1124 República de Ven
Toledo -4.02 39.86|1108 Leão e Castela (Afo;1109 Leão e Castela (Urr
Saragoça -.88 41.65|1109 Taifa de Sar;1110 Império Almorávida (Ali;1118 Aragão e Nav
Pamplona -1.64 42.81|1103 Aragão e Navarra (Ped;1104 Aragão e Navarra (Afo
Barcelona 2.17 41.39|1100 Condado de Bar;1124 Condado de Bar
Lérida .63 41.61|1101 Taifa de Lér;1102 Império Alm
Valência -.38 39.47|1101 Senhorio de Val;1102 Império Alm
Albarracín -1.44 40.41|1103 Taifa de Alb;1104 Império Alm
Alpuente -1.01 39.88|1105 Taifa de Alp;1106 Império Alm
Palma 2.75 39.62|1113 Taifa de Mai;1116 Império Alm
Sevilha -5.98 37.39|1105 Império Almorávida (Yus;1106 Império Almorávida (Ali
Lisboa -9.14 38.72|1100 Império Alm;1124 Império Alm
Santarém -8.68 39.24|1110 Condado Port;1111 Império Alm
Coimbra -8.42 40.21|1111 Condado Portucalense (Hen;1112 Condado Portucalense (Ter
Zagreb 15.98 45.81|1100 Reino da Hun;1124 Reino da Hun
Split 16.44 43.51|1100 Cidades da Dal;1105 Reino da Hun
Zadar 15.23 44.12|1100 Cidades da Dal;1105 Reino da Hun;1118 República de Ven
Podgorica 19.26 42.44|1100 Dóclea (Con;1102 Dóclea (suc
Pristina 21.16 42.66|1100 Império Biz;1124 Império Biz
Novi_Pazar 20.52 43.14|1101 Reino da Sér;1124 Reino da Sér
Atenas 23.73 37.98|1100 Império Biz;1124 Império Biz
Konya 32.48 37.87|1100 Sultanato de Rum;1124 Sultanato de Rum
Sivas 37.02 39.75|1103 Emirado Danismêndida (Dan;1104 Emirado Danismêndida (Emi
Malatya 38.31 38.35|1100 Melitene
Harput 39.25 38.71|1100 Harput
Kaysun 37.86 37.58|1111 Kaysun;1118 Condado de Ede
Urfa 38.79 37.16|1117 Condado de Edessa (Bal;1119 Condado de Edessa (Jos
Antioquia 36.16 36.2|1100 Principado de Ant;1124 Principado de Ant
Trebizonda 39.72 41.0|1100 Império Biz;1124 Império Biz
Telavi 45.47 41.92|1103 Reino da Caq;1104 Reino da Geó
Lori 44.43 41.0|1117 Reino de Tash;1118 Reino da Geó
Tbilisi 44.8 41.7|1121 Tbilisi;1122 Reino da Geó
Alepo 37.16 36.2|1112 Alepo (Rid;1113 Alepo (fil;1118 Alepo (art
Damasco 36.3 33.51|1103 Emirado de Damasco (Duq;1104 Emirado de Damasco (bú
Homs 36.72 34.73|1102 Homs;1103 Emirado de Dam
Trípoli_do_Líbano 35.85 34.44|1108 Trípoli (Ban;1109 Condado de Trí
Acre 35.07 32.93|1103 Califado Fat;1104 Reino de Jer
Beirute 35.5 33.89|1109 Califado Fat;1110 Reino de Jer
Tiro 35.2 33.27|1123 Califado Fat;1124 Reino de Jer
Jerusalém 35.23 31.78|1100 Reino de Jer;1124 Reino de Jer
Ascalão 34.57 31.67|1100 Califado Fat;1124 Califado Fat
Cairo 31.24 30.05|1100 Califado Fat;1124 Califado Fat
Hillah 44.43 32.48|1107 Hillah
Bagdá 44.37 33.31|1104 Império Seljúcida (Bar;1105 Império Seljúcida (Muh;1118 Sultanato Sel
Mosul 43.13 36.34|1101 Mosul (Ker;1102 Mosul (Jik;1106 Mosul (Jaw;1108 Mosul (Maw;1113 Mosul (gov
Isfahan 51.67 32.65|1104 Império Seljúcida (Bar;1117 Império Seljúcida (Muh;1118 Sultanato Sel
Merv 61.83 37.6|1117 Khorasan;1118 Grande Império Sel
Ghazni 68.42 33.55|1100 Império Gaz;1124 Império Gaz
Samarcanda 66.97 39.65|1100 Canato Car;1124 Canato Car
Urgench 59.15 42.3|1100 Corásmia (Qut;1124 Corásmia (Qut
Kashgar 75.99 39.47|1100 Canato Car;1124 Canato Car
Lahore 74.34 31.55|1100 Império Gaz;1124 Império Gaz
Délhi 77.21 28.65|1100 Tomaras;1124 Tomaras
Ajmer 74.64 26.45|1112 Reino Chahamana de Sak;1113 Reino Chahamana de Ajm
Ujjain 75.78 23.18|1100 Reino Par;1124 Reino Par
Malda 88.14 25.0|1100 Império Pala;1124 Império Pala
Daca 90.41 23.71|1100 Vanga;1124 Vanga
Cuttack 85.88 20.46|1100 Utkala;1114 Reino dos Gan
Kalyani 77.0 17.87|1100 Império Chaluk;1124 Império Chaluk
Vijayawada 80.63 16.51|1117 Império Cho;1124 Vengi
Kochi 76.3 9.97|1100 Reino Che;1121 Reino Che
Thanjavur 79.13 10.79|1100 Império Cho;1124 Império Cho
Polonnaruwa 81.0 7.94|1109 Reino de Polonnaruwa (Vij;1111 Reino de Polonnaruwa (Vik
Pagan 94.86 21.17|1100 Reino de Pag;1124 Reino de Pag
Angkor 103.87 13.41|1100 Império Khm;1124 Império Khm
Hanói 105.85 21.03|1100 Đại Việt (dinastia Lý;1124 Đại Việt (dinastia Lý
Surabaia 112.73 -7.25|1100 Reino de Jan;1124 Reino de Jan
Pequim 116.4 39.9|1121 Dinastia Liao;1122 Liao do Norte;1123 Dinastia Song
Harbin 126.6 45.75|1114 Jurch;1115 Dinastia Jin
Shenyang 123.43 41.8|1115 Dinastia Liao;1116 Dinastia Jin
Datong 113.3 40.08|1121 Dinastia Liao;1122 Dinastia Jin
Kaifeng 114.35 34.8|1100 Dinastia Song;1124 Dinastia Song
Xining 101.77 36.62|1103 Tsongkha;1104 Dinastia Song
Yinchuan 106.23 38.48|1100 Xia;1124 Xia
Sanaa 44.2 15.36|1100 Sanaa (ham;1124 Sanaa (ham
Taizz 44.02 13.58|1100 Reino Sul;1124 Reino Sul
Marraquexe -8.0 31.63|1105 Império Almorávida (Yus;1124 Império Almorávida (Ali
Tinmel -8.23 30.98|1122 Império Alm;1124 Almóadas
Mahdia 11.03 35.5|1100 Reino Zir;1124 Reino Zir
Lalibela 39.04 12.03|1100 Reino da Eti;1124 Reino da Eti
Koumbi_Saleh -7.97 15.77|1100 Império de Gana;1124 Império de Gana
Ani 43.57 40.51|1100 Reino da Geó;1112 Reino da Geó;1124 Reino da Geó
Banias 35.69 33.25|1100 Emirado de Dam;1112 Emirado de Dam;1124 Emirado de Dam
Multan 71.47 30.2|1100 Emirado de Mul;1112 Emirado de Mul;1124 Emirado de Mul
Taiyuan 112.55 37.87|1100 Dinastia Song;1112 Dinastia Song;1124 Dinastia Song
Hangzhou 120.16 30.25|1100 Dinastia Song;1112 Dinastia Song;1124 Dinastia Song
Gisors 1.78 49.28|1100 Normandia;1112 Normandia;1124 Normandia
Nicósia 33.36 35.17|1100 Império Biz;1112 Império Biz;1124 Império Biz
Tripuri 79.84 23.13|1100 Kalachuris de Tri;1112 Kalachuris de Tri;1124 Kalachuris de Tri
Hiraizumi 141.11 38.99|1100 Fujiwara;1112 Fujiwara;1124 Fujiwara
Divriği 38.12 39.37|1100 Mengujek;1112 Mengujek;1124 Mengujek
Évreux 1.15 49.02|1100 Império Ang;1112 Império Ang;1124 Império Ang
Copenhague 12.57 55.68|1100 Reino da Din;1112 Reino da Din;1124 Reino da Din
Burgos -3.7 42.34|1100 Reino de Castela;1112 Reino de Castela;1124 Reino de Castela
Vitória -2.67 42.85|1100 Reino de Navarra;1112 Reino de Navarra;1124 Reino de Navarra
Córdoba -4.78 37.89|1100 Califado Alm;1112 Califado Alm;1124 Califado Alm
Riga 24.11 56.95|1100 Livônios;1112 Livônios;1124 Livônios
Tartu 26.72 58.38|1100 Estonianos;1112 Estonianos;1124 Estonianos
Vilnius 25.28 54.69|1100 Lituânia (duq;1112 Lituânia (duq;1124 Lituânia (duq
Vladimir 40.41 56.13|1100 Grão-Principado de Mos;1112 Grão-Principado de Mos;1124 Grão-Principado de Mos
Bolgar 49.05 54.97|1100 Bulgária do Vol;1112 Bulgária do Vol;1124 Bulgária do Vol
Budapeste 19.04 47.5|1100 Reino da Hun;1112 Reino da Hun;1124 Reino da Hun
Varna 27.91 43.21|1100 Império Biz;1112 Império Biz;1124 Império Biz
Plovdiv 24.75 42.15|1100 Império Biz;1112 Império Biz;1124 Império Biz
Tessalônica 22.94 40.64|1100 Império Biz;1112 Império Biz;1124 Império Biz
Constantinopla 28.95 41.01|1100 Império Biz;1112 Império Biz;1124 Império Biz
Tabriz 46.29 38.08|1100 Atabeis;1112 Atabeis;1124 Atabeis
Kannauj 79.92 27.05|1100 Reino Gah;1112 Reino Gah;1124 Reino Gah
Patan 72.13 23.85|1100 Reino Sol;1112 Reino Sol;1124 Reino Sol
Halebidu 76.0 13.21|1100 Reino Hoy;1112 Reino Hoy;1124 Reino Hoy
Gaur 88.13 24.87|1100 Reino dos Sen;1112 Reino dos Sen;1124 Reino dos Sen
Dali 100.16 25.7|1100 Reino de Dali;1112 Reino de Dali;1124 Reino de Dali
Kediri 112.0 -7.82|1100 Reino de Ked;1112 Reino de Ked;1124 Reino de Ked
Verona 10.99 45.44|1100 Comuna de Verona;1112 Comuna de Verona;1124 Comuna de Verona
Kuressaare 22.49 58.25|1100 Saaremaa;1112 Saaremaa;1124 Saaremaa
Sarai 47.5 47.2|1100 Cumânia;1112 Cumânia;1124 Cumânia
Kaesong 126.55 37.97|1100 Reino de Gor;1112 Reino de Gor;1124 Reino de Gor
Trípoli 13.19 32.88|1100 Ifríquia;1112 Ifríquia;1124 Ifríquia
Faro -7.93 37.02|1100 Califado Alm;1112 Califado Alm;1124 Califado Alm
Kaliningrad 20.51 54.71|1100 Sambianos;1112 Sambianos;1124 Sambianos
Alamut 50.59 36.44|1100 Estado niz;1112 Estado niz;1124 Estado niz
Pyongyang 125.75 39.02|1100 Reino de Gor;1112 Reino de Gor;1124 Reino de Gor
Estocolmo 18.07 59.33|1100 Reino da Sué;1112 Reino da Sué;1124 Reino da Sué
Klagenfurt 14.31 46.62|1100 Caríntia e Car;1112 Caríntia e Car;1124 Caríntia e Car
Salônica 22.94 40.64|1100 Império de Nic;1112 Império de Nic;1124 Império de Nic
Ioannina 20.85 39.66|1100 Despotado do Épi;1112 Despotado do Épi;1124 Despotado do Épi
Ceuta -5.32 35.89|1100 Ceuta e Tân;1112 Ceuta e Tân;1124 Ceuta e Tân
Tunes 10.17 36.8|1100 Reino Haf;1112 Reino Haf;1124 Reino Haf
Seul 126.98 37.57|1100 Goryeo;1112 Goryeo;1124 Goryeo
Dambadeniya 80.15 7.37|1100 Reino de Dam;1112 Reino de Dam;1124 Reino de Dam
Bagan 94.87 21.17|1100 Reino de Pag;1112 Reino de Pag;1124 Reino de Pag
Innsbruck 11.4 47.27|1100 Tirol (Mei;1112 Tirol (Mei;1124 Tirol (Mei
Fuzhou 119.3 26.08|1100 Dinastia Song;1112 Dinastia Song;1124 Dinastia Song
Warangal 79.6 17.97|1100 Reino Kak;1112 Reino Kak;1124 Reino Kak
Daulatabad 75.21 19.94|1100 Reino Yad;1112 Reino Yad;1124 Reino Yad
Trenčín 18.04 48.89|1100 Reino da Hun;1112 Reino da Hun;1124 Reino da Hun
Oristano 8.6 39.9|1100 Juizado de Arb;1112 Juizado de Arb;1124 Juizado de Arb
Calais 1.86 50.95|1100 Reino da Fra;1112 Reino da Fra;1124 Reino da Fra
Abbeville 1.83 50.1|1100 Ponthieu;1112 Ponthieu;1124 Ponthieu
Perpignan 2.9 42.7|1100 Reino de Maiorca;1112 Reino de Maiorca;1124 Reino de Maiorca
Mostar 17.81 43.34|1100 Reino da Sér;1112 Reino da Sér;1124 Reino da Sér
Bursa 29.06 40.18|1100 Império Biz;1112 Império Biz;1124 Império Biz
Lausana_Moudon 6.8 46.67|1100 Baronia de Vaud;1112 Baronia de Vaud;1124 Baronia de Vaud
Bruxelas 4.35 50.85|1100 Ducado de Brabante (Jo;1112 Ducado de Brabante (Jo;1124 Ducado de Brabante (Jo
Świdnica 16.49 50.84|1100 Ducado de Świd;1112 Ducado de Świd;1124 Ducado de Świd
Freiburg 7.85 48.0|1100 Condado de Fre;1112 Condado de Fre;1124 Condado de Fre
Zurique 8.65 47.4|1100 Cidade Livre;1112 Cidade Livre;1124 Cidade Livre
Lüneburg 10.41 53.25|1100 Principado de Lün;1112 Principado de Lün;1124 Principado de Lün
Arnsberg 8.08 51.4|1100 Condado de Arn;1112 Condado de Arn;1124 Condado de Arn
Bergen 5.33 60.39|1100 Reino da Noruega (Mag;1112 Reino da Noruega (Mag;1124 Reino da Noruega (Mag
Visby 18.3 57.63|1100 Reino da Suécia;1112 Reino da Suécia;1124 Reino da Suécia
Gênova 8.93 44.41|1100 República de Gên;1112 República de Gên;1124 República de Gên
Pavia 9.16 45.19|1100 Pavia;1112 Pavia;1124 Pavia
Forlì 12.04 44.22|1100 Forlì;1112 Forlì;1124 Forlì
Viterbo 12.11 42.42|1100 Viterbo e;1112 Viterbo e;1124 Viterbo e
Volterra 10.86 43.4|1100 Comuna de Vol;1112 Comuna de Vol;1124 Comuna de Vol
Trieste 13.77 45.65|1100 Comuna de Tri;1112 Comuna de Tri;1124 Comuna de Tri
Ronda -5.17 36.74|1100 Sultanato Mer;1112 Sultanato Mer;1124 Sultanato Mer
Vidin 22.87 43.99|1100 Império Búl;1112 Império Búl;1124 Império Búl
Belgrado_Kragujevac 20.92 44.01|1100 Império Sér;1112 Império Sér;1124 Império Sér
Vlorë 19.49 40.47|1100 Império Sér;1112 Império Sér;1124 Império Sér
Edirne 26.55 41.68|1100 Império Biz;1112 Império Biz;1124 Império Biz
Bucareste 26.1 44.43|1100 Principado da Val;1112 Principado da Val;1124 Principado da Val
Suceava 26.25 47.65|1100 Moldávia (mar;1112 Moldávia (mar;1124 Moldávia (mar
Briansk 34.36 53.24|1100 Principado de Bri;1112 Principado de Bri;1124 Principado de Bri
Moscou 37.62 55.75|1100 Grão-Principado de Mos;1112 Grão-Principado de Mos;1124 Grão-Principado de Mos
Azov 39.42 47.11|1100 Horda de Ouro;1112 Horda de Ouro;1124 Horda de Ouro
Sis_Kozan 35.81 37.45|1100 Reino Armênio;1112 Reino Armênio;1124 Reino Armênio
Gorgan 54.43 36.84|1100 Khorasan;1112 Khorasan;1124 Khorasan
Sonargaon_Daca 90.4 23.75|1100 Bengala ori;1112 Bengala ori;1124 Bengala ori
Pandua_Gaur 88.13 24.95|1100 Bengala oci;1112 Bengala oci;1124 Bengala oci
Kanchipuram 79.7 12.83|1100 Tondaim;1112 Tondaim;1124 Tondaim
Thatta 67.92 24.75|1100 Sind (din;1112 Sind (din;1124 Sind (din
Ayutthaya_Suphan 100.12 14.47|1100 Reino de Sup;1112 Reino de Sup;1124 Reino de Sup
Lopburi 100.65 14.8|1100 Reino de Lav;1112 Reino de Lav;1124 Reino de Lav
Pinya_Ava 96.0 21.75|1100 Reino de Pin;1112 Reino de Pin;1124 Reino de Pin
Monywa 95.14 22.11|1100 Reino de Sag;1112 Reino de Sag;1124 Reino de Sag
Lhasa 91.1 29.65|1100 Tibete (Sak;1112 Tibete (Sak;1124 Tibete (Sak
Hamhung 127.54 39.92|1100 Império Yuan;1112 Império Yuan;1124 Império Yuan
Dongola 30.48 19.17|1100 Makúria;1112 Makúria;1124 Makúria
Timbuctu -3.0 16.77|1100 Império do Mali;1112 Império do Mali;1124 Império do Mali
Tenochtitlan -99.13 19.43|1100 *;1112 *;1124 *
Kunming 102.71 25.04|1100 Império Yuan;1112 Império Yuan;1124 Império Yuan
Brest -4.49 48.39|1100 Brest (Ing;1112 Brest (Ing;1124 Brest (Ing
Besançon_Dole 5.49 47.1|1100 Artois e;1112 Artois e;1124 Artois e
Arnhem 5.91 51.98|1100 Ducado de Gueldres;1112 Ducado de Gueldres;1124 Ducado de Gueldres
Jülich 6.36 50.92|1100 Ducado de Jül;1112 Ducado de Jül;1124 Ducado de Jül
Brno 16.61 49.2|1100 Margraviato da Mor;1112 Margraviato da Mor;1124 Margraviato da Mor
Erfurt_Gota 10.71 50.95|1100 Turíngia e;1112 Turíngia e;1124 Turíngia e
Malmö 13.0 55.6|1100 Castelos;1112 Castelos;1124 Castelos
Lochmaben -3.44 55.13|1100 Reino da Ing;1112 Reino da Ing;1124 Reino da Ing
Belluno 12.21 46.14|1100 Terras dos Hab;1112 Terras dos Hab;1124 Terras dos Hab
Pisa 10.4 43.72|1100 República de Pisa;1112 República de Pisa;1124 República de Pisa
Siena 11.33 43.32|1100 República de Siena;1112 República de Siena;1124 República de Siena
Perugia 12.39 43.11|1100 Comuna de Per;1112 Comuna de Per;1124 Comuna de Per
Corte 9.15 42.31|1100 Córsega;1112 Córsega;1124 Córsega
Nice 7.27 43.7|1100 Condado da Prov;1112 Condado da Prov;1124 Condado da Prov
Sófia 23.32 42.7|1100 Czarado da Bul;1112 Czarado da Bul;1124 Czarado da Bul
Prilep 21.55 41.35|1100 Reino de Pri;1112 Reino de Pri;1124 Reino de Pri
Kruševac 21.33 43.58|1100 Principado da Sérvia (Laz;1112 Principado da Sérvia (Laz;1124 Principado da Sérvia (Laz
Corfu 19.88 39.6|1100 Reino de Nápoles;1112 Reino de Nápoles;1124 Reino de Nápoles
Smolensk 32.05 54.78|1100 Principado de Smo;1112 Principado de Smo;1124 Principado de Smo
Nizhny_Novgorod 44.0 56.32|1100 Principado de Niz;1112 Principado de Niz;1124 Principado de Niz
Astracã_Sarai 47.0 47.2|1100 Horda;1112 Horda;1124 Horda
Sabzevar 57.68 36.21|1100 Sarbad;1112 Sarbad;1124 Sarbad
Goa 73.9 15.4|1100 Sultanato Bah;1112 Sultanato Bah;1124 Sultanato Bah
Yoshino 135.86 34.36|1100 Corte do Sul;1112 Corte do Sul;1124 Corte do Sul
Singapura 103.85 1.29|1100 Reino de Sin;1112 Reino de Sin;1124 Reino de Sin
Orléans 1.9 47.9|1100 Reino da Fra;1112 Reino da Fra;1124 Reino da Fra
Haia 4.31 52.08|1100 Holanda, Zelândia e Hainaut (W;1112 Holanda, Zelândia e Hainaut (W;1124 Holanda, Zelândia e Hainaut (W
Harlech -4.11 52.86|1100 Reino da Ing;1112 Reino da Ing;1124 Reino da Ing
Wittenberg 12.65 51.87|1100 Eleitorado da Sax;1112 Eleitorado da Sax;1124 Eleitorado da Sax
Dresden 13.74 51.05|1100 Margraviato de Mei;1112 Margraviato de Mei;1124 Margraviato de Mei
Kaunas 23.9 54.9|1100 Grão-Ducado da Lit;1112 Grão-Ducado da Lit;1124 Grão-Ducado da Lit
Udine 13.24 46.06|1100 Patriarcado de Aqu;1112 Patriarcado de Aqu;1124 Patriarcado de Aqu
Malaca 102.25 2.2|1100 Chefias mal;1112 Chefias mal;1124 Chefias mal
Texcoco -98.88 19.51|1100 Acolhuacan;1112 Acolhuacan;1124 Acolhuacan
Sassari 8.56 40.73|1100 Julgado;1112 Julgado;1124 Julgado
Alghero 8.32 40.56|1100 Coroa de Ara;1112 Coroa de Ara;1124 Coroa de Ara
Reims 4.03 49.25|1100 França (Hen;1112 França (Hen;1124 França (Hen
Ingolstadt 11.42 48.76|1100 Ducado da Baviera-Ing;1112 Ducado da Baviera-Ing;1124 Ducado da Baviera-Ing
Ravena 12.2 44.42|1100 Senhorio de Rav;1112 Senhorio de Rav;1124 Senhorio de Rav
İzmir 27.14 38.42|1100 Beilhique de Ayd;1112 Beilhique de Ayd;1124 Beilhique de Ayd
Cazã 49.1 55.79|1100 Horda de;1112 Horda de;1124 Horda de
Baçorá 47.8 30.48|1100 Jalaíridas;1112 Jalaíridas;1124 Jalaíridas
Jaffna 80.02 9.67|1100 Reino de Jaf;1112 Reino de Jaf;1124 Reino de Jaf
Mayapan -89.46 20.63|1100 Liga de May;1112 Liga de May;1124 Liga de May
Cusco -71.97 -13.52|1100 Reino de Cus;1112 Reino de Cus;1124 Reino de Cus
Calcídia 23.6 38.46|1100 República de Ven;1112 República de Ven;1124 República de Ven
Mitilene 26.55 39.1|1100 Senhorio de Les;1112 Senhorio de Les;1124 Senhorio de Les
Sinope 35.08 41.97|1100 Beilhique de Can;1112 Beilhique de Can;1124 Beilhique de Can
Alanya 32.0 36.55|1100 Beilhique de Ala;1112 Beilhique de Ala;1124 Beilhique de Ala
Jajce 17.27 44.34|1100 Reino da Bós;1112 Reino da Bós;1124 Reino da Bós
Caffa 35.38 45.03|1100 Gazária;1112 Gazária;1124 Gazária
Mangup 33.81 44.6|1100 Principado de The;1112 Principado de The;1124 Principado de The
Kilia 29.26 45.45|1100 Principado da Val;1112 Principado da Val;1124 Principado da Val
Yaroslavl 39.89 57.63|1100 Principado de Yar;1112 Principado de Yar;1124 Principado de Yar
Rostov 39.41 57.19|1100 Principado de Ros;1112 Principado de Ros;1124 Principado de Ros
Chojnice 17.56 53.7|1100 Estado da Ord;1112 Estado da Ord;1124 Estado da Ord
Malbork 19.03 54.04|1100 Estado da Ord;1112 Estado da Ord;1124 Estado da Ord
Königsberg 20.51 54.71|1100 Estado da Ord;1112 Estado da Ord;1124 Estado da Ord
Celje 15.27 46.23|1100 Condado de Cil;1112 Condado de Cil;1124 Condado de Cil
Kiel 10.13 54.32|1100 Schleswig;1112 Schleswig;1124 Schleswig
Kirkwall -2.96 58.98|1100 Dinamarca;1112 Dinamarca;1124 Dinamarca
Bayonne -1.47 43.49|1100 Guiena;1112 Guiena;1124 Guiena
Auch .58 43.65|1100 Condado de Arm;1112 Condado de Arm;1124 Condado de Arm
Perpinhã 2.9 42.7|1100 Coroa de Ara;1112 Coroa de Ara;1124 Coroa de Ara
Tânger -5.81 35.77|1100 Sultanato Mer;1112 Sultanato Mer;1124 Sultanato Mer
Cesena 12.24 44.14|1100 Senhorio de Ces;1112 Senhorio de Ces;1124 Senhorio de Ces
Famagusta 33.94 35.12|1100 Famagusta;1112 Famagusta;1124 Famagusta
Junagadh 70.46 21.52|1100 Junagadh;1112 Junagadh;1124 Junagadh
Quy Nhơn 109.0 13.85|1100 Champa;1112 Champa;1124 Champa
Tombuctu -3.0 16.77|1100 Tuaregues;1112 Tuaregues;1124 Tuaregues
Djenné -4.55 13.9|1100 Reino de Dje;1112 Reino de Dje;1124 Reino de Dje
Tlaxcala -98.24 19.32|1100 Tlax;1112 Tlax;1124 Tlax
Breslávia 17.03 51.11|1100 Reino da Boêmia;1112 Reino da Boêmia;1124 Reino da Boêmia
Nancy 6.18 48.69|1100 Ducado da Lorena;1112 Ducado da Lorena;1124 Ducado da Lorena
Toro -5.39 41.52|1100 Coroa de Castela;1112 Coroa de Castela;1124 Coroa de Castela
Taraz 71.4 42.9|1100 Mogulistão;1112 Mogulistão;1124 Mogulistão
Oujda -1.9 34.68|1100 Sultanato Merínida;1112 Sultanato Merínida;1124 Sultanato Merínida
Zaqatala 46.65 41.62|1100 Reino da Geórgia;1112 Reino da Geórgia;1124 Reino da Geórgia
Cherdyn 56.48 60.4|1100 Grande Perm;1112 Grande Perm;1124 Grande Perm
Sudak 34.97 44.85|1100 Gazária (colônias genovesas);1112 Gazária (colônias genovesas);1124 Gazária (colônias genovesas)
Balaklava 33.6 44.52|1100 Gazária (colônias genovesas);1112 Gazária (colônias genovesas);1124 Gazária (colônias genovesas)
Kerch 36.47 45.35|1100 Gazária (colônias genovesas);1112 Gazária (colônias genovesas);1124 Gazária (colônias genovesas)
Veliky_Ustyug 46.3 60.76|1100 Ustyug (Dmitri Shemyaka);1112 Ustyug (Dmitri Shemyaka);1124 Ustyug (Dmitri Shemyaka)
Kandahar 65.71 31.61|1100 Sultanato Timúrida de Herat;1112 Sultanato Timúrida de Herat;1124 Sultanato Timúrida de Herat
Bukhara 64.42 39.77|1100 Samarcanda (timúrida Abdullah);1112 Samarcanda (timúrida Abdullah);1124 Samarcanda (timúrida Abdullah)
Tasquente 69.28 41.31|1100 Samarcanda (timúrida Abdullah);1112 Samarcanda (timúrida Abdullah);1124 Samarcanda (timúrida Abdullah)
Hami 93.51 42.83|1100 Mogulistão;1112 Mogulistão;1124 Mogulistão
Tashkent 69.25 41.3|1100 Samarcanda (timúrida Abdullah);1112 Samarcanda (timúrida Abdullah);1124 Samarcanda (timúrida Abdullah)
Yverdon 6.64 46.78|1100 Ducado de Saboia;1112 Ducado de Saboia;1124 Ducado de Saboia
Venlo 6.17 51.37|1100 Estado Borgonhês (Filipe, o Bom);1112 Estado Borgonhês (Filipe, o Bom);1124 Estado Borgonhês (Filipe, o Bom)
Bautzen 14.42 51.18|1100 Reino da Boêmia;1112 Reino da Boêmia;1124 Reino da Boêmia
Demak 110.64 -6.89|1100 Império Majapahit;1112 Império Majapahit;1124 Império Majapahit
Antuérpia 4.4 51.22|1100 Estado Borgonhês (Filipe, o Bom);1112 Estado Borgonhês (Filipe, o Bom);1124 Estado Borgonhês (Filipe, o Bom)
Cambrai 3.24 50.18|1100 Estado Borgonhês (Filipe, o Bom);1112 Estado Borgonhês (Filipe, o Bom);1124 Estado Borgonhês (Filipe, o Bom)
Breda_NL 4.78 51.59|1100 Estado Borgonhês (Filipe, o Bom);1112 Estado Borgonhês (Filipe, o Bom);1124 Estado Borgonhês (Filipe, o Bom)
Amsterdã 4.9 52.37|1100 Estado Borgonhês (Filipe, o Bom);1112 Estado Borgonhês (Filipe, o Bom);1124 Estado Borgonhês (Filipe, o Bom)
Semarang 110.42 -7.1|1100 Império Majapahit;1112 Império Majapahit;1124 Império Majapahit
Bergen_op_Zoom 4.29 51.49|1100 Estado Borgonhês (Filipe, o Bom);1112 Estado Borgonhês (Filipe, o Bom);1124 Estado Borgonhês (Filipe, o Bom)
Yogyakarta 110.36 -7.8|1100 Império Majapahit;1112 Império Majapahit;1124 Império Majapahit
Bois-le-Duc 5.3 51.69|1100 Estado Borgonhês (Filipe, o Bom);1112 Estado Borgonhês (Filipe, o Bom);1124 Estado Borgonhês (Filipe, o Bom)
Montmédy 5.37 49.52|1100 Estado Borgonhês (Filipe, o Bom);1112 Estado Borgonhês (Filipe, o Bom);1124 Estado Borgonhês (Filipe, o Bom)
Ypres 2.88 50.85|1100 Estado Borgonhês (Filipe, o Bom);1112 Estado Borgonhês (Filipe, o Bom);1124 Estado Borgonhês (Filipe, o Bom)
Odawara 139.15 35.26|1100 *Japão (xogunato Ashikaga);1112 *Japão (xogunato Ashikaga);1124 *Japão (xogunato Ashikaga)
Van 43.38 38.5|1100 Qara Qoyunlu (Ovelha Negra);1112 Qara Qoyunlu (Ovelha Negra);1124 Qara Qoyunlu (Ovelha Negra)
Mashhad 59.6 36.3|1100 Sultanato Tim;1112 Sultanato Tim;1124 Sultanato Tim
Erevan 44.51 40.18|1100 Qara Qoyunlu (Ovelha Negra);1112 Qara Qoyunlu (Ovelha Negra);1124 Qara Qoyunlu (Ovelha Negra)
Cabul 69.17 34.53|1100 Sultanato Timúrida de Herat;1112 Sultanato Timúrida de Herat;1124 Sultanato Timúrida de Herat
Samarkand 66.96 39.65|1100 Samarcanda;1112 Samarcanda;1124 Samarcanda
Andijan 72.34 40.78|1100 Samarcanda (timúrida Abdullah);1112 Samarcanda (timúrida Abdullah);1124 Samarcanda (timúrida Abdullah)
Áden 45.03 12.79|1100 Sultanato Rassúlida do Iêmen;1112 Sultanato Rassúlida do Iêmen;1124 Sultanato Rassúlida do Iêmen
Moca 43.25 13.32|1100 Sultanato Rassúlida do Iêmen;1112 Sultanato Rassúlida do Iêmen;1124 Sultanato Rassúlida do Iêmen
Kirkuk 44.39 35.47|1100 Qara Qoyunlu (Ovelha Negra);1112 Qara Qoyunlu (Ovelha Negra);1124 Qara Qoyunlu (Ovelha Negra)
Erivã 44.51 40.18|1100 Qara Qoyunlu (Ovelha Negra);1112 Qara Qoyunlu (Ovelha Negra);1124 Qara Qoyunlu (Ovelha Negra)
Kapan 46.41 39.2|1100 Qara Qoyunlu (Ovelha Negra);1112 Qara Qoyunlu (Ovelha Negra);1124 Qara Qoyunlu (Ovelha Negra)
Tóquio 139.69 35.69|1100 *Japão (xogunato Ashikaga);1112 *Japão (xogunato Ashikaga);1124 *Japão (xogunato Ashikaga)
Ardabil 48.29 38.25|1100 Qara Qoyunlu (Ovelha Negra);1112 Qara Qoyunlu (Ovelha Negra);1124 Qara Qoyunlu (Ovelha Negra)
Klaipėda 21.13 55.71|1100 Estado da Ordem Teutônica;1112 Estado da Ordem Teutônica;1124 Estado da Ordem Teutônica
Teerã 51.40 35.69|1100 Pérsia central (timúrida Muhammad);1112 Pérsia central (timúrida Muhammad);1124 Pérsia central (timúrida Muhammad)
Hetauda 85.03 27.43|1100 Chefias do Terai central (Nepal);1112 Chefias do Terai central (Nepal);1124 Chefias do Terai central (Nepal)
Saluzzo 7.49 44.65|1100 Marquesado de Sal;1112 Marquesado de Sal;1124 Marquesado de Sal
Shaki 47.17 41.2|1100 Shaki (senhores locais);1112 Shaki (senhores locais);1124 Shaki (senhores locais)
Arzila -6.03 35.46|1100 Sultanato Merínida;1112 Sultanato Merínida;1124 Sultanato Merínida
Gifu 136.76 35.42|1100 *Japão (xogunato Ashikaga);1112 *Japão (xogunato Ashikaga);1124 *Japão (xogunato Ashikaga)
Bharatpur 77.49 27.22|1100 Sultanato de Délhi (dinastia Sayyid);1112 Sultanato de Délhi (dinastia Sayyid);1124 Sultanato de Délhi (dinastia Sayyid)
Delhi 77.21 28.65|1100 Sultanato de Délhi (dinastia Sayyid);1112 Sultanato de Délhi (dinastia Sayyid);1124 Sultanato de Délhi (dinastia Sayyid)
Agra 78.02 27.18|1100 Sultanato de Délhi (dinastia Sayyid);1112 Sultanato de Délhi (dinastia Sayyid);1124 Sultanato de Délhi (dinastia Sayyid)
Bareilly 79.42 28.36|1100 Sultanato de Délhi (dinastia Sayyid);1112 Sultanato de Délhi (dinastia Sayyid);1124 Sultanato de Délhi (dinastia Sayyid)
Rampur 79.03 28.81|1100 Sultanato de Délhi (dinastia Sayyid);1112 Sultanato de Délhi (dinastia Sayyid);1124 Sultanato de Délhi (dinastia Sayyid)
Patiala 76.39 30.34|1100 Punjab (Bahlul Lodi);1112 Punjab (Bahlul Lodi);1124 Punjab (Bahlul Lodi)
Surabaya 112.74 -7.26|1100 Império Majapahit;1112 Império Majapahit;1124 Império Majapahit
Pilsen 13.38 49.75|1100 Reino da Boêmia;1112 Reino da Boêmia;1124 Reino da Boêmia
Salé -6.8 34.04|1100 Sultanato Merínida;1112 Sultanato Merínida;1124 Sultanato Merínida
Tétouan -5.4 35.55|1100 Sultanato Merínida;1112 Sultanato Merínida;1124 Sultanato Merínida
Rabat -6.83 34.0|1100 Sultanato Merínida;1112 Sultanato Merínida;1124 Sultanato Merínida
Mehdia -6.65 34.26|1100 Sultanato Merínida;1112 Sultanato Merínida;1124 Sultanato Merínida
Malang 112.63 -7.98|1100 Império Majapahit;1112 Império Majapahit;1124 Império Majapahit
Kulmbach 11.45 50.11|1100 Margraviato de Brandemburgo-Kulm;1112 Margraviato de Brandemburgo-Kulm;1124 Margraviato de Brandemburgo-Kulm
Kyoto 135.77 35.01|1100 *Japão (xogunato Ashikaga);1112 *Japão (xogunato Ashikaga);1124 *Japão (xogunato Ashikaga)
Yamaguchi 131.47 34.18|1100 *Japão (xogunato Ashikaga);1112 *Japão (xogunato Ashikaga);1124 *Japão (xogunato Ashikaga)
Nagoya 136.9 35.18|1100 *Japão (xogunato Ashikaga);1112 *Japão (xogunato Ashikaga);1124 *Japão (xogunato Ashikaga)
Fukui 136.22 36.06|1100 *Japão (xogunato Ashikaga);1112 *Japão (xogunato Ashikaga);1124 *Japão (xogunato Ashikaga)
Shizuoka 138.38 34.98|1100 *Japão (xogunato Ashikaga);1112 *Japão (xogunato Ashikaga);1124 *Japão (xogunato Ashikaga)
Matsue 133.05 35.47|1100 *Japão (xogunato Ashikaga);1112 *Japão (xogunato Ashikaga);1124 *Japão (xogunato Ashikaga)
Moers 6.63 51.45|1100 Condado de Moers;1112 Condado de Moers;1124 Condado de Moers
Bayreuth 11.58 49.95|1100 Margraviato de Brandemburgo-Kulmbach;1112 Margraviato de Brandemburgo-Kulmbach;1124 Margraviato de Brandemburgo-Kulmbach
Elbląg 19.4 54.15|1100 Estado da Ordem Teutônica;1112 Estado da Ordem Teutônica;1124 Estado da Ordem Teutônica
Tobolsk 68.25 58.2|1100 Canato de Tiumen (Abu'l-Khayr);1112 Canato de Tiumen (Abu'l-Khayr);1124 Canato de Tiumen (Abu'l-Khayr)
Kagoshima 130.56 31.6|1100 *Japão (xogunato Ashikaga);1112 *Japão (xogunato Ashikaga);1124 *Japão (xogunato Ashikaga)
Emden 7.21 53.37|1100 Frísia Oriental (casa Cirksena);1112 Frísia Oriental (casa Cirksena);1124 Frísia Oriental (casa Cirksena)
Inverness -4.25 57.47|1100 Senhorio das Ilhas (MacDonald);1112 Senhorio das Ilhas (MacDonald);1124 Senhorio das Ilhas (MacDonald)
Nha_Trang 109.17 12.25|1100 Champa;1112 Champa;1124 Champa
Chittagong 91.83 22.35|1100 Sultanato de Bengala (dinastia Ilyas Sha;1112 Sultanato de Bengala (dinastia Ilyas Sha;1124 Sultanato de Bengala (dinastia Ilyas Sha
Turku 22.27 60.45|1100 Reino da Suécia (Carlos Knutsson);1112 Reino da Suécia (Carlos Knutsson);1124 Reino da Suécia (Carlos Knutsson)
Helsinque 24.94 60.17|1100 Reino da Suécia (Carlos Knutsson);1112 Reino da Suécia (Carlos Knutsson);1124 Reino da Suécia (Carlos Knutsson)
Savonlinna 28.88 61.87|1100 Reino da Suécia (Carlos Knutsson);1112 Reino da Suécia (Carlos Knutsson);1124 Reino da Suécia (Carlos Knutsson)
Kragujevac 20.92 44.02|1100 Despotado da Sérvia;1112 Despotado da Sérvia;1124 Despotado da Sérvia
Petropavl 69.15 54.0|1100 Canato Uzbeque (Abu'l-Khayr);1112 Canato Uzbeque (Abu'l-Khayr);1124 Canato Uzbeque (Abu'l-Khayr)
Aktobe 57.2 50.28|1100 Canato Uzbeque (Abu'l-Khayr);1112 Canato Uzbeque (Abu'l-Khayr);1124 Canato Uzbeque (Abu'l-Khayr)
Kyzylorda 65.5 44.85|1100 Canato Uzbeque (Abu'l-Khayr);1112 Canato Uzbeque (Abu'l-Khayr);1124 Canato Uzbeque (Abu'l-Khayr)
Baikonur 63.38 45.98|1100 Canato Uzbeque (Abu'l-Khayr);1112 Canato Uzbeque (Abu'l-Khayr);1124 Canato Uzbeque (Abu'l-Khayr)
Istambul 28.98 41.01|1100 Império Bizantino;1112 Império Bizantino;1124 Império Bizantino
Kutaisi 42.7 42.25|1100 Reino da Geórgia;1112 Reino da Geórgia;1124 Reino da Geórgia
Jolo 121.0 6.05|1100 *Reinos e sultanatos locais;1112 *Reinos e sultanatos locais;1124 *Reinos e sultanatos locais
Vyatka 49.66 58.6|1100 Terra de Vya;1112 Terra de Vya;1124 Terra de Vya
Pskov 28.33 57.82|1100 República de Psk;1112 República de Psk;1124 República de Psk
Akkerman 30.35 46.2|1100 Principado da Mol;1112 Principado da Mol;1124 Principado da Mol
Lienz 12.77 46.83|1100 Condado de Gor;1112 Condado de Gor;1124 Condado de Gor
Buda 19.04 47.5|1100 Reino da Hun;1112 Reino da Hun;1124 Reino da Hun
Stuttgart 9.18 48.78|1100 Condado de Wür;1112 Condado de Wür;1124 Condado de Wür
Islay -6.2 55.75|1100 Senhorio das;1112 Senhorio das;1124 Senhorio das
Las Palmas -15.45 28.1|1100 Canárias (gua;1112 Canárias (gua;1124 Canárias (gua
Tenerife -16.55 28.35|1100 Canárias (gua;1112 Canárias (gua;1124 Canárias (gua
Cremona 10.02 45.13|1100 Ducado de Milão (Sfo;1112 Ducado de Milão (Sfo;1124 Ducado de Milão (Sfo
Rovigo 11.79 45.07|1100 Ducado de;1112 Ducado de;1124 Ducado de
Rimini 12.57 44.06|1100 Senhorio de Rim;1112 Senhorio de Rim;1124 Senhorio de Rim
Otranto 18.49 40.15|1100 Reino de Náp;1112 Reino de Náp;1124 Reino de Náp
Lepanto 21.83 38.39|1100 República de Ven;1112 República de Ven;1124 República de Ven
Modon 21.7 36.85|1100 República de Ven;1112 República de Ven;1124 República de Ven
Cefalônia 20.55 38.2|1100 Condado Pal;1112 Condado Pal;1124 Condado Pal
Shkodër 19.51 42.07|1100 República de Ven;1112 República de Ven;1124 República de Ven
Cetinje 18.92 42.39|1100 Principado da Zet;1112 Principado da Zet;1124 Principado da Zet
Jaunpur 82.68 25.75|1100 Sultanato de Jau;1112 Sultanato de Jau;1124 Sultanato de Jau
Bidar 77.52 17.91|1100 Sultanato Bah;1112 Sultanato Bah;1124 Sultanato Bah
Champaner 73.53 22.48|1100 Reino de Cham;1112 Reino de Cham;1124 Reino de Cham
Catmandu 85.32 27.71|1100 Reino Mal;1112 Reino Mal;1124 Reino Mal
Songhai 0.04 16.27|1100 Império Son;1112 Império Son;1124 Império Son
Tenochtitlán -99.13 19.43|1100 Império Ast;1112 Império Ast;1124 Império Ast
Yining 81.3 43.9|1100 Mogulistão;1112 Mogulistão;1124 Mogulistão
Derbent 48.29 42.06|1100 Xirvan;1112 Xirvan;1124 Xirvan
Leeuwarden 5.8 53.2|1100 Frísia (com;1112 Frísia (com;1124 Frísia (com
Cetinje 18.92 42.39|1100 Principado da Zeta;1112 Principado da Zeta;1124 Principado da Zeta
Samarinda 117.1 -0.5|1100 Reino de Kutai;1112 Reino de Kutai;1124 Reino de Kutai
Vladikavkaz 44.68 43.02|1100 Ossétia;1112 Ossétia;1124 Ossétia
Makhachkala 47.4 42.98|1100 Chechênia e Dag;1112 Chechênia e Dag;1124 Chechênia e Dag
Chania 24.02 35.5|1100 República de Veneza;1112 República de Veneza;1124 República de Veneza
Heraklion 25.14 35.33|1100 República de Veneza;1112 República de Veneza;1124 República de Veneza
Marib 45.32 15.46|1100 Tribos árabes;1112 Tribos árabes;1124 Tribos árabes
Voznesensk 31.33 47.57|1100 Campos Selvagens;1112 Campos Selvagens;1124 Campos Selvagens
Artvin 41.82 41.18|1100 Atabegado de Samtskhe;1112 Atabegado de Samtskhe;1124 Atabegado de Samtskhe
Batumi 41.68 41.62|1100 Principado da Gúria;1112 Principado da Gúria;1124 Principado da Gúria
Perm 56.25 58.0|1100 Bashkíria;1112 Bashkíria;1124 Bashkíria
Taghaza -5.0 23.6|1100 Tribos mouras;1112 Tribos mouras;1124 Tribos mouras
Finale 8.34 44.17|1100 Marquesado de Finale;1112 Marquesado de Finale;1124 Marquesado de Finale
Stavropol 42.0 45.05|1100 Grande Horda;1112 Grande Horda;1124 Grande Horda
Bela 66.3 26.23|1100 Chefias brahuis;1112 Chefias brahuis;1124 Chefias brahuis
Messina 15.55 38.19|1100 Coroa de Ara;1112 Coroa de Ara;1124 Coroa de Ara
Trapani 12.55 38.0|1100 Coroa de Ara;1112 Coroa de Ara;1124 Coroa de Ara
Bakhchisarai 33.86 44.75|1100 Canato da Cri;1112 Canato da Cri;1124 Canato da Cri
Budva 18.86 42.3|1100 República de Ven;1112 República de Ven;1124 República de Ven
Pau -0.37 43.3|1100 Béarn;1112 Béarn;1124 Béarn
Saint-Jean-Pied-de-Port -1.24 43.16|1100 Reino de Navarra;1112 Reino de Navarra;1124 Reino de Navarra
Brindisi 17.94 40.63|1100 Reino de Nápoles (dinastia de Aragão);1112 Reino de Nápoles (dinastia de Aragão);1124 Reino de Nápoles (dinastia de Aragão)
Guwahati 91.74 26.14|1100 Reino de Kamata (Khen);1112 Reino de Kamata (Khen);1124 Reino de Kamata (Khen)
Mortara 8.74 45.25|1100 Ducado de Milão (Sforza);1112 Ducado de Milão (Sforza);1124 Ducado de Milão (Sforza)
Alessandria 8.61 44.91|1100 Ducado de Milão (Sforza);1112 Ducado de Milão (Sforza);1124 Ducado de Milão (Sforza)
Novara 8.62 45.45|1100 Ducado de Milão (Sforza);1112 Ducado de Milão (Sforza);1124 Ducado de Milão (Sforza)
Vigevano 8.86 45.32|1100 Ducado de Milão (Sforza);1112 Ducado de Milão (Sforza);1124 Ducado de Milão (Sforza)
Cooch_Behar 89.45 26.32|1100 Reino de Kamata (Khen);1112 Reino de Kamata (Khen);1124 Reino de Kamata (Khen)
Sondrio 9.87 46.17|1100 Ducado de Milão (Sforza);1112 Ducado de Milão (Sforza);1124 Ducado de Milão (Sforza)
Hyderabad 78.47 17.38|1100 Sultanato Bahmânida;1112 Sultanato Bahmânida;1124 Sultanato Bahmânida
Hyderabad_Decão 78.47 17.38|1100 Sultanato Bahmânida;1112 Sultanato Bahmânida;1124 Sultanato Bahmânida
La_Valletta 14.43 35.89|1100 Coroa de Aragão;1112 Coroa de Aragão;1124 Coroa de Aragão
Weimar 11.33 50.98|1100 Landgraviato da Turíngia (Guilherme III);1112 Landgraviato da Turíngia (Guilherme III);1124 Landgraviato da Turíngia (Guilherme III)
Dhaka_Gaur 88.14 25.0|1100 Sultanato de Bengala (dinastia Ilyas Sha;1112 Sultanato de Bengala (dinastia Ilyas Sha;1124 Sultanato de Bengala (dinastia Ilyas Sha
Hooghly 88.39 22.9|1100 Sultanato de Bengala (dinastia Ilyas Sha;1112 Sultanato de Bengala (dinastia Ilyas Sha;1124 Sultanato de Bengala (dinastia Ilyas Sha
Prome 95.22 18.82|1100 Reino de Ava;1112 Reino de Ava;1124 Reino de Ava
Murshidabad 88.27 24.18|1100 Sultanato de Bengala (dinastia Ilyas Sha;1112 Sultanato de Bengala (dinastia Ilyas Sha;1124 Sultanato de Bengala (dinastia Ilyas Sha
Midnapore 87.32 22.42|1100 Sultanato de Bengala (dinastia Ilyas Sha;1112 Sultanato de Bengala (dinastia Ilyas Sha;1124 Sultanato de Bengala (dinastia Ilyas Sha
Altenburg 12.43 50.99|1100 Landgraviato da Turíngia (Guilherme III);1112 Landgraviato da Turíngia (Guilherme III);1124 Landgraviato da Turíngia (Guilherme III)
Gota 10.7 50.95|1100 Landgraviato da Turíngia (Guilherme III);1112 Landgraviato da Turíngia (Guilherme III);1124 Landgraviato da Turíngia (Guilherme III)
Farrukhabad 79.58 27.40|1100 Sultanato de Jaunpur (Sharqi);1112 Sultanato de Jaunpur (Sharqi);1124 Sultanato de Jaunpur (Sharqi)
Lucknow 80.95 26.85|1100 Sultanato de Jaunpur (Sharqi);1112 Sultanato de Jaunpur (Sharqi);1124 Sultanato de Jaunpur (Sharqi)
Varanasi 83.0 25.32|1100 Sultanato de Jaunpur (Sharqi);1112 Sultanato de Jaunpur (Sharqi);1124 Sultanato de Jaunpur (Sharqi)
Dorogobuzh 33.3 54.91|1100 Grão-Ducado da Lituânia;1112 Grão-Ducado da Lituânia;1124 Grão-Ducado da Lituânia
Starodub 32.77 52.59|1100 Grão-Ducado da Lituânia;1112 Grão-Ducado da Lituânia;1124 Grão-Ducado da Lituânia
Baturyn 32.88 51.34|1100 Grão-Ducado da Lituânia;1112 Grão-Ducado da Lituânia;1124 Grão-Ducado da Lituânia
Hlukhiv 33.91 51.68|1100 Grão-Ducado da Lituânia;1112 Grão-Ducado da Lituânia;1124 Grão-Ducado da Lituânia
São_Petersburgo 30.35 59.93|1100 República de Novgorod;1112 República de Novgorod;1124 República de Novgorod
Merano 11.16 46.67|1100 Tirol e Áustria Anterior (Sigismundo);1112 Tirol e Áustria Anterior (Sigismundo);1124 Tirol e Áustria Anterior (Sigismundo)
Ahmadnagar 74.74 19.1|1100 Sultanato Bahmânida;1112 Sultanato Bahmânida;1124 Sultanato Bahmânida
Kuwait 47.98 29.37|1100 Costa do Cuaite (tribos árabes);1112 Costa do Cuaite (tribos árabes);1124 Costa do Cuaite (tribos árabes)
Port_of_Spain -61.51 10.65|1100 Povos indígenas;1112 Povos indígenas;1124 Povos indígenas
Cirebon 108.56 -6.71|1100 Reino da Sunda (Pajajaran);1112 Reino da Sunda (Pajajaran);1124 Reino da Sunda (Pajajaran)
Port-de-Paix -72.83 19.92|1100 Hispaniola (cacicados taínos);1112 Hispaniola (cacicados taínos);1124 Hispaniola (cacicados taínos)
Cap-Haïtien -72.2 19.76|1100 Hispaniola (cacicados taínos);1112 Hispaniola (cacicados taínos);1124 Hispaniola (cacicados taínos)
Porto_Príncipe -72.34 18.54|1100 Hispaniola (cacicados taínos);1112 Hispaniola (cacicados taínos);1124 Hispaniola (cacicados taínos)
Pune 73.86 18.52|1100 Sultanato Bahmânida;1112 Sultanato Bahmânida;1124 Sultanato Bahmânida
Nashik 73.79 20.0|1100 Sultanato Bahmânida;1112 Sultanato Bahmânida;1124 Sultanato Bahmânida
Raigad 73.44 18.23|1100 Sultanato Bahmânida;1112 Sultanato Bahmânida;1124 Sultanato Bahmânida
Porto_Longone 10.4 42.77|1100 Coroa de Aragão;1112 Coroa de Aragão;1124 Coroa de Aragão
Golmud 94.9 36.4|1100 Kokonor (tibetanos e mongóis locais);1112 Kokonor (tibetanos e mongóis locais);1124 Kokonor (tibetanos e mongóis locais)
Lefkada 20.7 38.75|1100 Condado Palatino de Cefalônia e Zacinto ;1112 Condado Palatino de Cefalônia e Zacinto ;1124 Condado Palatino de Cefalônia e Zacinto 
Urga 106.9 47.92|1100 Yuan do Norte (mongóis do norte);1112 Yuan do Norte (mongóis do norte);1124 Yuan do Norte (mongóis do norte)
Madri -3.7 40.42|1100 Coroa de Castela;1112 Coroa de Castela;1124 Coroa de Castela
Lêucade 20.7 38.83|1100 Condado Palatino de Cefalônia e Zacinto ;1112 Condado Palatino de Cefalônia e Zacinto ;1124 Condado Palatino de Cefalônia e Zacinto 
Mahón 4.26 39.88|1100 Coroa de Aragão;1112 Coroa de Aragão;1124 Coroa de Aragão
Orbetello 11.21 42.46|1100 Coroa de Aragão;1112 Coroa de Aragão;1124 Coroa de Aragão
Imotski 17.21 43.45|1100 Reino da Hungria;1112 Reino da Hungria;1124 Reino da Hungria
San_Sebastián -1.98 43.32|1100 Coroa de Castela;1112 Coroa de Castela;1124 Coroa de Castela
Sambalpur 83.97 21.47|1100 Reino de Patna (chauhans);1112 Reino de Patna (chauhans);1124 Reino de Patna (chauhans)
Balangir 83.49 20.72|1100 Reino de Patna (chauhans);1112 Reino de Patna (chauhans);1124 Reino de Patna (chauhans)
Nsawam -0.35 5.81|1100 Acãs de Akwamu (chefias);1112 Acãs de Akwamu (chefias);1124 Acãs de Akwamu (chefias)
Nagpur 79.09 21.15|1100 Chefias gonds de Deogarh;1112 Chefias gonds de Deogarh;1124 Chefias gonds de Deogarh
Katmandu 85.32 27.71|1100 Reino Malla (Yaksha Malla);1112 Reino Malla (Yaksha Malla);1124 Reino Malla (Yaksha Malla)
Kherson 32.61 46.64|1100 Campos Selvagens (estepe);1112 Campos Selvagens (estepe);1124 Campos Selvagens (estepe)
Santo_Domingo -69.9 18.48|1100 Hispaniola (cacicados taínos);1112 Hispaniola (cacicados taínos);1124 Hispaniola (cacicados taínos)
Varsóvia 21.01 52.23|1100 Ducado da Mas;1112 Ducado da Mas;1124 Ducado da Mas
Durazzo 19.46 41.33|1100 República de Ven;1112 República de Ven;1124 República de Ven
Faenza 11.88 44.29|1100 Faenza;1112 Faenza;1124 Faenza
Módena 10.93 44.65|1100 Ducado de;1112 Ducado de;1124 Ducado de
Tournai 3.39 50.61|1100 Reino da França;1112 Reino da França;1124 Reino da França
Groninga 6.57 53.22|1100 Groninga e;1112 Groninga e;1124 Groninga e
Utrecht 5.12 52.09|1100 Principado-Bispado de Utr;1112 Principado-Bispado de Utr;1124 Principado-Bispado de Utr
Basileia 7.59 47.55|1100 Cidade Livre;1112 Cidade Livre;1124 Cidade Livre
Lugano 8.95 46.01|1100 Ducado de Milão;1112 Ducado de Milão;1124 Ducado de Milão
Kufstein 12.17 47.58|1100 Ducado da Baviera-Lan;1112 Ducado da Baviera-Lan;1124 Ducado da Baviera-Lan
Cleves 6.14 51.79|1100 Ducado de Cle;1112 Ducado de Cle;1124 Ducado de Cle
Düsseldorf 6.78 51.23|1100 Ducados de Jülich e;1112 Ducados de Jülich e;1124 Ducados de Jülich e
Marrakech -7.99 31.63|1100 Emirado de Mar;1112 Emirado de Mar;1124 Emirado de Mar
Orã -0.64 35.7|1100 Reino Zia;1112 Reino Zia;1124 Reino Zia
Constantina 6.61 36.36|1100 Reino Haf;1112 Reino Haf;1124 Reino Haf
Meca 39.83 21.42|1100 Xerifado de Meca (vas;1112 Xerifado de Meca (vas;1124 Xerifado de Meca (vas
Maraş 36.93 37.58|1100 Beilhique de Dul;1112 Beilhique de Dul;1124 Beilhique de Dul
Astracã 48.03 46.35|1100 Grande Horda;1112 Grande Horda;1124 Grande Horda
Chanderi 78.14 24.71|1100 Sultanato de Mal;1112 Sultanato de Mal;1124 Sultanato de Mal
Mandu 75.4 22.36|1100 Sultanato de Mal;1112 Sultanato de Mal;1124 Sultanato de Mal
Golconda 78.4 17.38|1100 Sultanato Bah;1112 Sultanato Bah;1124 Sultanato Bah
Sadiya 95.67 27.83|1100 Reino Chu;1112 Reino Chu;1124 Reino Chu
Kalutara 79.96 6.58|1100 Reino de Kotte;1112 Reino de Kotte;1124 Reino de Kotte
Ratnapura 80.4 6.68|1100 Reino de Kotte;1112 Reino de Kotte;1124 Reino de Kotte
Toungoo 96.43 18.94|1100 Reino de Ava;1112 Reino de Ava;1124 Reino de Ava
Pegu 96.48 17.34|1100 Reino de Han;1112 Reino de Han;1124 Reino de Han
Johor Bahru 103.74 1.5|1100 Sultanato de Mal;1112 Sultanato de Mal;1124 Sultanato de Mal
Pasai 97.15 5.1|1100 Reinos do nor;1112 Reinos do nor;1124 Reinos do nor
Muscat 58.55 23.55|1100 Reino de Orm;1112 Reino de Orm;1124 Reino de Orm
Manama 50.55 26.15|1100 Bahrein (Sul;1112 Bahrein (Sul;1124 Bahrein (Sul
Saná 44.2 15.35|1100 Imamato;1112 Imamato;1124 Imamato
Soba 32.68 15.52|1100 Reino de Aló;1112 Reino de Aló;1124 Reino de Aló
Tzintzuntzan -101.58 19.63|1100 Reino Pur;1112 Reino Pur;1124 Reino Pur
Mérida (T'hó) -89.62 20.97|1100 Chakán;1112 Chakán;1124 Chakán
Chichén -88.57 20.68|1100 Cupul;1112 Cupul;1124 Cupul
Chetumal -88.3 18.5|1100 Chetumal;1112 Chetumal;1124 Chetumal
Quito -78.51 -0.22|1100 Império Inca;1112 Império Inca;1124 Império Inca
Lima -77.03 -12.05|1100 Império Inca;1112 Império Inca;1124 Império Inca
Camerino 13.07 43.14|1100 Senhorio de Camerino;1112 Senhorio de Camerino;1124 Senhorio de Camerino
Raigama 80.1 6.7|1100 Reino de Kotte;1112 Reino de Kotte;1124 Reino de Kotte
Cidade_do_México -99.13 19.43|1100 Império Asteca;1112 Império Asteca;1124 Império Asteca
Guatemala -90.73 14.56|1100 América Central (estados maias e outros ;1112 América Central (estados maias e outros ;1124 América Central (estados maias e outros 
Santa_Marta -74.2 11.23|1100 Kogui/Kaggabba;1112 Kogui/Kaggabba;1124 Kogui/Kaggabba
Panamá -79.52 8.98|1100 Povos indígenas;1112 Povos indígenas;1124 Povos indígenas
Taungu 96.43 18.94|1100 Reino de Ava;1112 Reino de Ava;1124 Reino de Ava
Agadir -9.55 30.42|1100 Chefias do Sus;1112 Chefias do Sus;1124 Chefias do Sus
Sana 44.21 15.35|1100 Imamato zaidita do Iêmen;1112 Imamato zaidita do Iêmen;1124 Imamato zaidita do Iêmen
Providência -81.37 13.35|1100 Muíscas e outros povos indígenas;1112 Muíscas e outros povos indígenas;1124 Muíscas e outros povos indígenas
Siak 102.05 0.8|1100 Sultanato de Malaca;1112 Sultanato de Malaca;1124 Sultanato de Malaca
Orenburg 55.1 51.77|1100 Grande Horda Nogai;1112 Grande Horda Nogai;1124 Grande Horda Nogai
Kuala_Selangor 101.28 3.33|1100 Sultanato de Malaca;1112 Sultanato de Malaca;1124 Sultanato de Malaca
Roatán -86.53 16.33|1100 América Central (estados maias e outros ;1112 América Central (estados maias e outros ;1124 América Central (estados maias e outros 
Bejaia 5.07 36.75|1100 Reino Haféssida de Túnis;1112 Reino Haféssida de Túnis;1124 Reino Haféssida de Túnis
Galle 80.22 6.06|1100 Reino de Kotte;1112 Reino de Kotte;1124 Reino de Kotte
Hyderabad-Sind 68.37 25.39|1100 Sind (dinastia Samma);1112 Sind (dinastia Samma);1124 Sind (dinastia Samma)
Ormuz 56.46 27.09|1100 Reino de Ormuz;1112 Reino de Ormuz;1124 Reino de Ormuz
Mossuril 40.6 -14.95|1100 Povos bantos;1112 Povos bantos;1124 Povos bantos
Marraquexe_45 -7.99 31.63|1100 Emirado de Marraquexe (Hintata);1112 Emirado de Marraquexe (Hintata);1124 Emirado de Marraquexe (Hintata)
Sulzbach 11.75 49.5|1100 Ducado da Baviera-Landshut;1112 Ducado da Baviera-Landshut;1124 Ducado da Baviera-Landshut
Elista 44.27 46.31|1100 Grande Horda;1112 Grande Horda;1124 Grande Horda
Mascate 58.55 23.6|1100 Reino de Ormuz;1112 Reino de Ormuz;1124 Reino de Ormuz
Kingston_Jamaica -76.8 18.02|1100 Jamaica (taínos);1112 Jamaica (taínos);1124 Jamaica (taínos)
Skradin 15.93 43.82|1100 Reino da Hungria;1112 Reino da Hungria;1124 Reino da Hungria
Neuburg 11.18 48.73|1100 Ducado da Baviera-Landshut;1112 Ducado da Baviera-Landshut;1124 Ducado da Baviera-Landshut
Cochim 76.26 9.95|1100 Reino de Cochim;1112 Reino de Cochim;1124 Reino de Cochim
Quilon 76.6 8.9|1100 Principados do centro do Kerala (Kayamku;1112 Principados do centro do Kerala (Kayamku;1124 Principados do centro do Kerala (Kayamku
Pungo_Andongo 15.58 -9.67|1100 Povos bantos;1112 Povos bantos;1124 Povos bantos
São_Tomé_de_Meliapor 80.25 13.02|1100 Império de Vijayanagara;1112 Império de Vijayanagara;1124 Império de Vijayanagara
Nojpetén -89.89 16.93|1100 América Central (estados maias e outros ;1112 América Central (estados maias e outros ;1124 América Central (estados maias e outros 
Machilipatnam 81.14 16.19|1100 Reino de Orissa (Gajapati);1112 Reino de Orissa (Gajapati);1124 Reino de Orissa (Gajapati)
Rasht 49.58 37.28|1100 Principados do Cáspio (Gilan e Mazandara;1112 Principados do Cáspio (Gilan e Mazandara;1124 Principados do Cáspio (Gilan e Mazandara
Ouidah 2.09 6.4|1100 Chefias huedás (Savi);1112 Chefias huedás (Savi);1124 Chefias huedás (Savi)
Tiberíades 35.53 32.79|1100 Sultanato Mameluco;1112 Sultanato Mameluco;1124 Sultanato Mameluco
Haifa 34.99 32.82|1100 Sultanato Mameluco;1112 Sultanato Mameluco;1124 Sultanato Mameluco
Girga 31.89 26.34|1100 Sultanato Mameluco;1112 Sultanato Mameluco;1124 Sultanato Mameluco
Mulhouse 7.34 47.75|1100 Cidade Livre Imperial de Mulhouse;1112 Cidade Livre Imperial de Mulhouse;1124 Cidade Livre Imperial de Mulhouse
El_Jadida -8.5 33.25|1100 Emirado de Marraquexe (Hintata);1112 Emirado de Marraquexe (Hintata);1124 Emirado de Marraquexe (Hintata)
Sennar 33.57 13.55|1100 Reino de Alódia (Soba);1112 Reino de Alódia (Soba);1124 Reino de Alódia (Soba)
El_Obeid 30.22 13.18|1100 Reino de Alódia (Soba);1112 Reino de Alódia (Soba);1124 Reino de Alódia (Soba)
Bratislava 17.11 48.15|1100 Reino da Hun;1112 Reino da Hun;1124 Reino da Hun
Bender 29.48 46.83|1100 Principado da Mol;1112 Principado da Mol;1124 Principado da Mol
Náuplia 22.8 37.57|1100 República de Ven;1112 República de Ven;1124 República de Ven
Naxos 25.45 37.07|1100 Ducado de Naxos;1112 Ducado de Naxos;1124 Ducado de Naxos
Casale 8.45 45.13|1100 Marquesado de Mon;1112 Marquesado de Mon;1124 Marquesado de Mon
Mântua 10.79 45.16|1100 Marquesado de Mân;1112 Marquesado de Mân;1124 Marquesado de Mân
Chambéry 5.92 45.57|1100 Ducado de Sab;1112 Ducado de Sab;1124 Ducado de Sab
Lausanne 6.63 46.52|1100 Principado-Bispado de Lau;1112 Principado-Bispado de Lau;1124 Principado-Bispado de Lau
Genebra 6.14 46.2|1100 Principado-Bispado de Gen;1112 Principado-Bispado de Gen;1124 Principado-Bispado de Gen
Nantes -1.55 47.22|1100 Ducado da Bre;1112 Ducado da Bre;1124 Ducado da Bre
Constança 9.18 47.685|1100 Cidade Livre Imperial de Con;1112 Cidade Livre Imperial de Con;1124 Cidade Livre Imperial de Con
Shamakhi 48.64 40.63|1100 Xirvan;1112 Xirvan;1124 Xirvan
Hampi 76.46 15.34|1100 Império de Vij;1112 Império de Vij;1124 Império de Vij
Ava 95.98 21.86|1100 Reino de Ava;1112 Reino de Ava;1124 Reino de Ava
Montevidéu -56.1 -34.7|1100 Charruas;1112 Charruas;1124 Charruas
Corrientes -58.7 -27.6|1100 Charruas;1112 Charruas;1124 Charruas
Salto -57.5 -31.4|1100 Charruas;1112 Charruas;1124 Charruas
Pinerolo 7.33 44.88|1100 Ducado de Saboia;1112 Ducado de Saboia;1124 Ducado de Saboia
Gex 6.06 46.33|1100 Ducado de Saboia;1112 Ducado de Saboia;1124 Ducado de Saboia
Thonon 6.48 46.37|1100 Ducado de Saboia;1112 Ducado de Saboia;1124 Ducado de Saboia
Szigetvár 17.8 46.05|1100 Reino da Hungria;1112 Reino da Hungria;1124 Reino da Hungria
La_Goleta 10.305 36.818|1100 Reino Haféssida de Túnis;1112 Reino Haféssida de Túnis;1124 Reino Haféssida de Túnis
Vilcabamba -73.2 -12.9|1100 Império Inca;1112 Império Inca;1124 Império Inca
Salvador -38.5 -12.97|1100 Povos indígenas;1112 Povos indígenas;1124 Povos indígenas
Bourg 5.23 46.2|1100 Ducado de Saboia;1112 Ducado de Saboia;1124 Ducado de Saboia
Fiľakovo 19.82 48.27|1100 Reino da Hungria;1112 Reino da Hungria;1124 Reino da Hungria
Bourg-en-Bresse 5.23 46.2|1100 Ducado de Saboia;1112 Ducado de Saboia;1124 Ducado de Saboia
Brașov 25.6 45.65|1100 Reino da Hungria;1112 Reino da Hungria;1124 Reino da Hungria
Yangon 96.15 16.8|1100 Reino de Hanthawaddy (Pegu);1112 Reino de Hanthawaddy (Pegu);1124 Reino de Hanthawaddy (Pegu)
Lučenec_Sul 19.66 48.2|1100 Reino da Hungria;1112 Reino da Hungria;1124 Reino da Hungria
Košice 21.26 48.72|1100 Reino da Hungria;1112 Reino da Hungria;1124 Reino da Hungria
Palmares -36.05 -9.17|1100 Povos indígenas;1112 Povos indígenas;1124 Povos indígenas
Jacarta 106.83 -6.18|1100 Reino da Sunda (Pajajaran);1112 Reino da Sunda (Pajajaran);1124 Reino da Sunda (Pajajaran)
Karlsruhe 8.4 49.01|1100 Margraviato de Baden;1112 Margraviato de Baden;1124 Margraviato de Baden
Kassa_Košice 21.26 48.72|1100 Reino da Hungria;1112 Reino da Hungria;1124 Reino da Hungria
Satu_Mare 22.88 47.79|1100 Reino da Hungria;1112 Reino da Hungria;1124 Reino da Hungria
Fenestrelle 7.05 45.04|1100 Ducado de Saboia;1112 Ducado de Saboia;1124 Ducado de Saboia
Lugoj 21.9 45.69|1100 Reino da Hungria;1112 Reino da Hungria;1124 Reino da Hungria
Debrecen 21.63 47.53|1100 Reino da Hungria;1112 Reino da Hungria;1124 Reino da Hungria
Bahawalpur 71.68 29.4|1100 Sultanato de Multan (Langah);1112 Sultanato de Multan (Langah);1124 Sultanato de Multan (Langah)
Serang 106.15 -6.15|1100 Reino da Sunda (Pajajaran);1112 Reino da Sunda (Pajajaran);1124 Reino da Sunda (Pajajaran)
Nagykanizsa 16.99 46.45|1100 Reino da Hungria;1112 Reino da Hungria;1124 Reino da Hungria
Vác 19.13 47.78|1100 Reino da Hungria;1112 Reino da Hungria;1124 Reino da Hungria
Şamaxı 48.64 40.63|1100 Xirvan (xirvanxás);1112 Xirvan (xirvanxás);1124 Xirvan (xirvanxás)
Rastatt 8.2 48.86|1100 Margraviato de Baden;1112 Margraviato de Baden;1124 Margraviato de Baden
Cao_Bằng 106.26 22.67|1100 Đại Việt (dinastia Lê);1112 Đại Việt (dinastia Lê);1124 Đại Việt (dinastia Lê)
Hue 107.59 16.46|1100 Đại Việt (dinastia Lê);1112 Đại Việt (dinastia Lê);1124 Đại Việt (dinastia Lê)
Kinsale -8.52 51.71|1100 Senhorio da Irlanda (Inglaterra);1112 Senhorio da Irlanda (Inglaterra);1124 Senhorio da Irlanda (Inglaterra)
Nijni_Novgorod 44.0 56.33|1100 Grão-Principado de Moscou;1112 Grão-Principado de Moscou;1124 Grão-Principado de Moscou
Budapeste_46 19.04 47.5|1100 Reino da Hungria;1112 Reino da Hungria;1124 Reino da Hungria
Recife -34.93 -8.06|1100 Povos indígenas;1112 Povos indígenas;1124 Povos indígenas
Stralsund 13.08 54.31|1100 Ducado da Pomerânia;1112 Ducado da Pomerânia;1124 Ducado da Pomerânia
Kołobrzeg 15.6 54.15|1100 Ducado da Pomerânia;1112 Ducado da Pomerânia;1124 Ducado da Pomerânia
Lębork 17.75 54.54|1100 Ducado da Pomerânia;1112 Ducado da Pomerânia;1124 Ducado da Pomerânia
Gryfino_leste 14.6 53.25|1100 Ducado da Pomerânia;1112 Ducado da Pomerânia;1124 Ducado da Pomerânia
Sedan 4.94 49.7|1100 Senhorio de Sedan;1112 Senhorio de Sedan;1124 Senhorio de Sedan
Limerick -8.6 52.65|1100 Senhorio da Irlanda (Inglaterra);1112 Senhorio da Irlanda (Inglaterra);1124 Senhorio da Irlanda (Inglaterra)
Belize -88.2 17.5|1100 Dzuluinicob (província maia);1112 Dzuluinicob (província maia);1124 Dzuluinicob (província maia)
Budapeste_45 19.04 47.5|1100 Reino da Hungria;1112 Reino da Hungria;1124 Reino da Hungria
Bratislava_45 17.11 48.17|1100 Reino da Hungria;1112 Reino da Hungria;1124 Reino da Hungria
Nagapattinam 79.83 10.77|1100 Império de Vijayanagara;1112 Império de Vijayanagara;1124 Império de Vijayanagara
Philippeville 4.54 50.2|1100 Principado-Bispado de Liège;1112 Principado-Bispado de Liège;1124 Principado-Bispado de Liège
Mariembourg 4.52 50.1|1100 Principado-Bispado de Liège;1112 Principado-Bispado de Liège;1124 Principado-Bispado de Liège
Komárno 18.13 47.76|1100 Reino da Hungria;1112 Reino da Hungria;1124 Reino da Hungria
Mumbai 72.88 19.07|1100 Sultanato de Guzerate;1112 Sultanato de Guzerate;1124 Sultanato de Guzerate
Padang 100.4 -0.93|1100 Reino de Pagaruyung (Minangkabau);1112 Reino de Pagaruyung (Minangkabau);1124 Reino de Pagaruyung (Minangkabau)
Colônia_do_Sacramento -57.75 -34.42|1100 Charruas, chanás e guaranis;1112 Charruas, chanás e guaranis;1124 Charruas, chanás e guaranis
Bratislava_44 17.11 48.15|1100 Reino da Hungria;1112 Reino da Hungria;1124 Reino da Hungria
Neuchâtel 6.93 47.0|1100 Condado de Neuchâtel;1112 Condado de Neuchâtel;1124 Condado de Neuchâtel
Caracas -66.9 10.48|1100 Povos indígenas;1112 Povos indígenas;1124 Povos indígenas
Rosário -60.65 -32.95|1100 Puelmapu (mapuches, ranqueles e tehuelch;1112 Puelmapu (mapuches, ranqueles e tehuelch;1124 Puelmapu (mapuches, ranqueles e tehuelch
Brod 18.0 45.1|1100 Reino da Hungria;1112 Reino da Hungria;1124 Reino da Hungria
Thane 72.97 19.2|1100 Sultanato de Guzerate;1112 Sultanato de Guzerate;1124 Sultanato de Guzerate
Bassein 72.83 19.37|1100 Sultanato de Guzerate;1112 Sultanato de Guzerate;1124 Sultanato de Guzerate
Santo_Ângelo -54.26 -28.3|1100 Charruas, chanás e guaranis;1112 Charruas, chanás e guaranis;1124 Charruas, chanás e guaranis
Rivera -55.55 -30.9|1100 Charruas, chanás e guaranis;1112 Charruas, chanás e guaranis;1124 Charruas, chanás e guaranis
Masoller -55.19 -31.16|1100 Charruas, chanás e guaranis;1112 Charruas, chanás e guaranis;1124 Charruas, chanás e guaranis
Encarnação -55.87 -27.3|1100 Mbya;1112 Mbya;1124 Mbya
Gondar 37.46 12.6|1100 Abissínia;1112 Abissínia;1124 Abissínia
Quelimane 36.89 -17.88|1100 Povos bantos;1112 Povos bantos;1124 Povos bantos
Antananarivo 47.52 -18.91|1100 Chefias merinas;1112 Chefias merinas;1124 Chefias merinas
La_Paz -68.15 -16.5|1100 Império Inca;1112 Império Inca;1124 Império Inca
Cēsis 25.27 57.31|1100 Livônia (Ordem;1112 Livônia (Ordem;1124 Livônia (Ordem
Jelgava 23.72 56.65|1100 Livônia (Ordem;1112 Livônia (Ordem;1124 Livônia (Ordem
Kazan 49.12 55.79|1100 Canato de Caz;1112 Canato de Caz;1124 Canato de Caz
Ufa 55.97 54.74|1100 Bashk;1112 Bashk;1124 Bashk
Dithmarschen_Heide 9.1 54.2|1100 República de Dith;1112 República de Dith;1124 República de Dith
Kassel 9.48 51.31|1100 Landgraviato de Hesse;1112 Landgraviato de Hesse;1124 Landgraviato de Hesse
Jever 7.9 53.57|1100 Senhorio de Jever;1112 Senhorio de Jever;1124 Senhorio de Jever
Metz 6.18 49.12|1100 Bispados de Metz;1112 Bispados de Metz;1124 Bispados de Metz
Montalcino 11.49 43.06|1100 República de Siena;1112 República de Siena;1124 República de Siena
Quios 26.1 38.37|1100 Quios;1112 Quios;1124 Quios
Ulcinj 19.21 41.93|1100 República de Ven;1112 República de Ven;1124 República de Ven
Colombo 79.86 6.93|1100 Reino de Kotte/Ceilão;1112 Reino de Kotte/Ceilão;1124 Reino de Kotte/Ceilão
Kotte 79.9 6.89|1100 Reino de Kotte;1112 Reino de Kotte;1124 Reino de Kotte
Mrauk-U 93.19 20.59|1100 Reino de Mrauk;1112 Reino de Mrauk;1124 Reino de Mrauk
Chiang_Mai 98.98 18.79|1100 Reino de Lan Na;1112 Reino de Lan Na;1124 Reino de Lan Na
Ayutthaya 100.57 14.35|1100 Reino de Ayutthaya (Sião);1112 Reino de Ayutthaya (Sião);1124 Reino de Ayutthaya (Sião)
Vientiane 102.6 17.97|1100 Reino de Lan Xang;1112 Reino de Lan Xang;1124 Reino de Lan Xang
Mombaça 39.60 -3.95|1100 Sultanato de Mom;1112 Sultanato de Mom;1124 Sultanato de Mom
Gao -0.04 16.27|1100 Império Songai;1112 Império Songai;1124 Império Songai
Temuco -72.6 -38.74|1100 Wallmapu;1112 Wallmapu;1124 Wallmapu
Ehrenbreitstein 7.615 50.365|1100 Eleitorado de Tré;1112 Eleitorado de Tré;1124 Eleitorado de Tré
Reval 24.75 59.44|1100 Livônia (Ordem Teutônica);1112 Livônia (Ordem Teutônica);1124 Livônia (Ordem Teutônica)
Põltsamaa 25.97 58.65|1100 Livônia (Ordem Teutônica);1112 Livônia (Ordem Teutônica);1124 Livônia (Ordem Teutônica)
Udaipur 73.71 24.58|1100 Reinos rajputes (Mewar, Marwar, Amber e ;1112 Reinos rajputes (Mewar, Marwar, Amber e ;1124 Reinos rajputes (Mewar, Marwar, Amber e 
Angol -72.7 -37.8|1100 Wallmapu (mapuches independentes);1112 Wallmapu (mapuches independentes);1124 Wallmapu (mapuches independentes)
Pärnu 24.5 58.39|1100 Bispado de Ösel-Wiek;1112 Bispado de Ösel-Wiek;1124 Bispado de Ösel-Wiek
Amboina 128.18 -3.7|1100 Molucas (Ternate, Tidore e outros);1112 Molucas (Ternate, Tidore e outros);1124 Molucas (Ternate, Tidore e outros)
Mergui 98.6 12.44|1100 Reino de Ayutthaya (Sião);1112 Reino de Ayutthaya (Sião);1124 Reino de Ayutthaya (Sião)
Osorno -73.14 -40.57|1100 Wallmapu (mapuches independentes);1112 Wallmapu (mapuches independentes);1124 Wallmapu (mapuches independentes)
Mirandola 11.07 44.89|1100 Condado de Mirandola;1112 Condado de Mirandola;1124 Condado de Mirandola
Savanur 75.33 14.97|1100 Império de Vijayanagara;1112 Império de Vijayanagara;1124 Império de Vijayanagara
Lassa 91.1 29.65|1100 Tibete (Rinpungpa);1112 Tibete (Rinpungpa);1124 Tibete (Rinpungpa)
Gingee 79.42 12.25|1100 Império de Vijayanagara;1112 Império de Vijayanagara;1124 Império de Vijayanagara
Vellore 79.13 12.92|1100 Império de Vijayanagara;1112 Império de Vijayanagara;1124 Império de Vijayanagara
Vinnytsia 28.47 49.23|1100 Grão-Ducado da Lituânia;1112 Grão-Ducado da Lituânia;1124 Grão-Ducado da Lituânia
Kolar 78.13 13.14|1100 Império de Vijayanagara;1112 Império de Vijayanagara;1124 Império de Vijayanagara
Chyhyryn 32.66 49.08|1100 Grão-Ducado da Lituânia;1112 Grão-Ducado da Lituânia;1124 Grão-Ducado da Lituânia
Bratslav 28.94 48.82|1100 Grão-Ducado da Lituânia;1112 Grão-Ducado da Lituânia;1124 Grão-Ducado da Lituânia
Bila_Tserkva 30.11 49.8|1100 Grão-Ducado da Lituânia;1112 Grão-Ducado da Lituânia;1124 Grão-Ducado da Lituânia
Kyiv 30.52 50.45|1100 Grão-Ducado da Lituânia;1112 Grão-Ducado da Lituânia;1124 Grão-Ducado da Lituânia
Poltava 34.55 49.59|1100 Grão-Ducado da Lituânia;1112 Grão-Ducado da Lituânia;1124 Grão-Ducado da Lituânia
Madras 80.27 13.08|1100 Império de Vijayanagara;1112 Império de Vijayanagara;1124 Império de Vijayanagara
Gurramkonda 78.58 13.78|1100 Império de Vijayanagara;1112 Império de Vijayanagara;1124 Império de Vijayanagara
Kadapa 78.82 14.47|1100 Império de Vijayanagara;1112 Império de Vijayanagara;1124 Império de Vijayanagara
Arcot 79.33 12.9|1100 Império de Vijayanagara;1112 Império de Vijayanagara;1124 Império de Vijayanagara
Mangalore 74.86 12.88|1100 Império de Vijayanagara;1112 Império de Vijayanagara;1124 Império de Vijayanagara
Hofuf 49.58 25.38|1100 Tribos árabes;1112 Tribos árabes;1124 Tribos árabes
Ramanathapuram 78.83 9.37|1100 Império de Vijayanagara;1112 Império de Vijayanagara;1124 Império de Vijayanagara
Nikopol 34.4 47.57|1100 Campos Selvagens (estepe);1112 Campos Selvagens (estepe);1124 Campos Selvagens (estepe)
Surat 72.83 21.2|1100 Sultanato de Guzerate;1112 Sultanato de Guzerate;1124 Sultanato de Guzerate
Bharuch 72.99 21.7|1100 Sultanato de Guzerate;1112 Sultanato de Guzerate;1124 Sultanato de Guzerate
Savannah -81.09 32.08|1100 Chefias mississipianas (Coosa e outras);1112 Chefias mississipianas (Coosa e outras);1124 Chefias mississipianas (Coosa e outras)
Pensacola -87.2 30.42|1100 None;1112 None;1124 None
Rajpipla 73.5 21.87|1100 Sultanato de Guzerate;1112 Sultanato de Guzerate;1124 Sultanato de Guzerate
Jaipur 75.79 26.91|1100 Reinos rajputes (Mewar, Marwar, Amber e ;1112 Reinos rajputes (Mewar, Marwar, Amber e ;1124 Reinos rajputes (Mewar, Marwar, Amber e 
Tiruchirappalli 78.7 10.8|1100 Império de Vijayanagara;1112 Império de Vijayanagara;1124 Império de Vijayanagara
Karikal 79.83 10.92|1100 Império de Vijayanagara;1112 Império de Vijayanagara;1124 Império de Vijayanagara
Mysore 76.64 12.3|1100 Império de Vijayanagara;1112 Império de Vijayanagara;1124 Império de Vijayanagara
Bednur 75.03 13.82|1100 Império de Vijayanagara;1112 Império de Vijayanagara;1124 Império de Vijayanagara
Gorkha 84.63 28.0|1100 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1112 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1124 Reinos Chaubisi (Lamjung, Tanahun, Palpa
Chitradurga 76.4 14.23|1100 Império de Vijayanagara;1112 Império de Vijayanagara;1124 Império de Vijayanagara
Montgomery -86.3 32.38|1100 Chefias mississipianas (Coosa e outras);1112 Chefias mississipianas (Coosa e outras);1124 Chefias mississipianas (Coosa e outras)
Mendoza -68.84 -32.89|1100 Puelmapu (mapuches, ranqueles e tehuelch;1112 Puelmapu (mapuches, ranqueles e tehuelch;1124 Puelmapu (mapuches, ranqueles e tehuelch
Akhaltsikhe 42.98 41.64|1100 Atabegado;1112 Atabegado;1124 Atabegado
Burhanpur 76.23 21.31|1100 Sultanato de Kha;1112 Sultanato de Kha;1124 Sultanato de Kha
Luanda 13.24 -8.84|1100 Reino do Congo;1112 Reino do Congo;1124 Reino do Congo
San_Luis_Potosí -100.98 22.15|1100 Grande Chich;1112 Grande Chich;1124 Grande Chich
Aquisgrano_Rheinberg 6.6 51.55|1100 Eleitorado de Col;1112 Eleitorado de Col;1124 Eleitorado de Col
Göttingen 9.93 51.53|1100 Principado de Cal;1112 Principado de Cal;1124 Principado de Cal
Osterode 10.25 51.73|1100 Principado de Gru;1112 Principado de Gru;1124 Principado de Gru
Rheinberg 6.6 51.55|1100 Eleitorado de Colônia;1112 Eleitorado de Colônia;1124 Eleitorado de Colônia
Hetu_Ala 124.87 41.7|1100 Tribos jurchéns;1112 Tribos jurchéns;1124 Tribos jurchéns
Hanôver 9.73 52.37|1100 Principado de Calenberg-Göttingen;1112 Principado de Calenberg-Göttingen;1124 Principado de Calenberg-Göttingen
Bogor 106.8 -6.6|1100 Reino da Sunda (Pajajaran);1112 Reino da Sunda (Pajajaran);1124 Reino da Sunda (Pajajaran)
Olivença -7.1 38.68|1100 Reino de Portugal;1112 Reino de Portugal;1124 Reino de Portugal
Fort-Dauphin 46.98 -25.0|1100 Povos e chefias de Madagascar;1112 Povos e chefias de Madagascar;1124 Povos e chefias de Madagascar
Santa_Fé -105.94 35.69|1100 Pewa;1112 Pewa;1124 Pewa
Québec -71.21 46.81|1100 Caçadores-coletores da floresta subártic;1112 Caçadores-coletores da floresta subártic;1124 Caçadores-coletores da floresta subártic
Kumasi -1.62 6.69|1100 Estados acãs do interior;1112 Estados acãs do interior;1124 Estados acãs do interior
El_Fasher 25.35 13.63|1100 Reino Tunjur (Darfur);1112 Reino Tunjur (Darfur);1124 Reino Tunjur (Darfur)
Abomei 1.99 7.19|1100 Chefias do planalto de Abomé;1112 Chefias do planalto de Abomé;1124 Chefias do planalto de Abomé
Vercelli 8.42 45.32|1100 Ducado de Sab;1112 Ducado de Sab;1124 Ducado de Sab
Donauwörth 10.78 48.72|1100 Cidade Livre de Don;1112 Cidade Livre de Don;1124 Cidade Livre de Don
Asirgarh 76.29 21.47|1100 Sultanato de Kha;1112 Sultanato de Kha;1124 Sultanato de Kha
Agartala 91.28 23.83|1100 Reino de Trip;1112 Reino de Trip;1124 Reino de Trip
Shigatse 88.88 29.27|1100 Tibete;1112 Tibete;1124 Tibete
Tainan 120.2 23.0|1100 Povos indígenas de T/Povos aborígenes;1112 Povos indígenas de T/Povos aborígenes;1124 Povos indígenas de T/Povos aborígenes
Benguela 13.4 -12.58|1100 Povos bantos;1112 Povos bantos;1124 Povos bantos
Arguim -16.45 20.6|1100 Arguim (P;1112 Arguim (P;1124 Arguim (P
Yeniseysk 92.17 58.45|1100 Povos da Sibéria (evenques, iacutos, sam;1112 Povos da Sibéria (evenques, iacutos, sam;1124 Povos da Sibéria (evenques, iacutos, sam
Annapolis_Royal -65.4 44.75|1100 Mi'kma'ki (mi'kmaq);1112 Mi'kma'ki (mi'kmaq);1124 Mi'kma'ki (mi'kmaq)
Port_Royal_Acádia -65.5 44.75|1100 Mi'kma'ki (mi'kmaq);1112 Mi'kma'ki (mi'kmaq);1124 Mi'kma'ki (mi'kmaq)
Port_Royal -65.5 44.75|1100 Mi'kma'ki (mi'kmaq);1112 Mi'kma'ki (mi'kmaq);1124 Mi'kma'ki (mi'kmaq)
Georgetown -58.16 6.81|1100 Povos indígenas;1112 Povos indígenas;1124 Povos indígenas
Fushun 123.92 41.87|1100 Dinastia Ming;1112 Dinastia Ming;1124 Dinastia Ming
Bone 120.25 -4.54|1100 Reino de Bone;1112 Reino de Bone;1124 Reino de Bone
Frankenthal 8.35 49.53|1100 Eleitorado do Pal;1112 Eleitorado do Pal;1124 Eleitorado do Pal
Amberg 11.86 49.44|1100 Eleitorado do Palatinado;1112 Eleitorado do Palatinado;1124 Eleitorado do Palatinado
Mogúncia 8.27 50.0|1100 Eleitorado de Mog;1112 Eleitorado de Mog;1124 Eleitorado de Mog
Würzburg 9.93 49.79|1100 Principado-Bispado de W;1112 Principado-Bispado de W;1124 Principado-Bispado de W
Magdeburgo 11.63 52.13|1100 Arcebispado de Mag;1112 Arcebispado de Mag;1124 Arcebispado de Mag
Wismar 11.46 53.89|1100 Ducado de Meck;1112 Ducado de Meck;1124 Ducado de Meck
Güstrow 12.18 53.8|1100 Ducado de Meck;1112 Ducado de Meck;1124 Ducado de Meck
Bremervörde 9.14 53.48|1100 Príncipe-Arc;1112 Príncipe-Arc;1124 Príncipe-Arc
Aarhus 10.15 56.16|1100 Dinamarca-N;1112 Dinamarca-N;1124 Dinamarca-N
Tsaparang 79.67 31.48|1100 Reino de Guge;1112 Reino de Guge;1124 Reino de Guge
Kaiyuan 124.04 42.54|1100 Dinastia Ming;1112 Dinastia Ming;1124 Dinastia Ming
Jinzhou 121.13 41.1|1100 Dinastia Ming;1112 Dinastia Ming;1124 Dinastia Ming
Keelung 121.74 25.13|1100 Povos indígenas de T/Povos aborígenes;1112 Povos indígenas de T/Povos aborígenes;1124 Povos indígenas de T/Povos aborígenes
Ilha_de_Moçambique 40.72 -15.03|1100 *;1112 *;1124 *
Plymouth_MA -70.67 41.96|1100 Povos algonquinos do litoral (powhatans,;1112 Povos algonquinos do litoral (powhatans,;1124 Povos algonquinos do litoral (powhatans,
Boston -71.06 42.36|1100 Povos algonquinos do litoral (powhatans,;1112 Povos algonquinos do litoral (powhatans,;1124 Povos algonquinos do litoral (powhatans,
Nova_Amsterdã -73.98 40.75|1100 Lenapes;1112 Lenapes;1124 Lenapes
Yakutsk 129.73 62.03|1100 Povos da Sibéria (evenques, iacutos, sam;1112 Povos da Sibéria (evenques, iacutos, sam;1124 Povos da Sibéria (evenques, iacutos, sam
Landau 8.12 49.2|1100 Cidade Livre de Land;1112 Cidade Livre de Land;1124 Cidade Livre de Land
Quilengues 14.08 -14.08|1100 Povos bantos;1112 Povos bantos;1124 Povos bantos
Caconda 15.06 -13.74|1100 Povos bantos;1112 Povos bantos;1124 Povos bantos
Colmar 7.36 48.08|1100 Alsácia (bispado de Estrasburgo, Décapol;1112 Alsácia (bispado de Estrasburgo, Décapol;1124 Alsácia (bispado de Estrasburgo, Décapol
Philippsburg 8.45 49.23|1100 Principado-Bispado de Esp;1112 Principado-Bispado de Esp;1124 Principado-Bispado de Esp
Tobago -60.7 11.23|1100 Tobago (caribes);1112 Tobago (caribes);1124 Tobago (caribes)
Erfurt 11.03 50.98|1100 Cidade de E;1112 Cidade de E;1124 Cidade de E
Mannheim 8.47 49.49|1100 Eleitorado do Palatinado;1112 Eleitorado do Palatinado;1124 Eleitorado do Palatinado
Saarbrücken 7.0 49.24|1100 Condados de Nassau;1112 Condados de Nassau;1124 Condados de Nassau
Nova_York -73.95 40.72|1100 Lenapes;1112 Lenapes;1124 Lenapes
Braunau 13.04 48.26|1100 Ducado da Baviera;1112 Ducado da Baviera;1124 Ducado da Baviera
Montreal_ -73.6 45.5|1100 Caçadores-coletores da floresta subártic;1112 Caçadores-coletores da floresta subártic;1124 Caçadores-coletores da floresta subártic
Frankfurt 8.68 50.11|1100 Cidade Livre;1112 Cidade Livre;1124 Cidade Livre
Urumqi 87.6 43.8|1100 Oirates (dörbetes, torgutes, khoshut e z;1112 Oirates (dörbetes, torgutes, khoshut e z;1124 Oirates (dörbetes, torgutes, khoshut e z
Montreal -73.57 45.5|1100 Caçadores-coletores da floresta subártic;1112 Caçadores-coletores da floresta subártic;1124 Caçadores-coletores da floresta subártic
Pointe-à-Pitre -61.53 16.24|1100 Caribes;1112 Caribes;1124 Caribes
Kinmen 118.37 24.45|1100 Dinastia Ming;1112 Dinastia Ming;1124 Dinastia Ming
Hong_Kong 114.15 22.35|1100 Dinastia Ming;1112 Dinastia Ming;1124 Dinastia Ming
Palembang 104.75 -2.98|1100 Reino de Palembang;1112 Reino de Palembang;1124 Reino de Palembang
Guastalla 10.65 44.92|1100 Condado de Gua;1112 Condado de Gua;1124 Condado de Gua
Halberstadt 11.05 51.9|1100 Principado-Bispado de Halb;1112 Principado-Bispado de Halb;1124 Principado-Bispado de Halb
Dege 98.58 31.81|1100 Kham;1112 Kham;1124 Kham
Guiyang 106.7 26.6|1100 Dinastia Ming;1112 Dinastia Ming;1124 Dinastia Ming
Guilin 110.28 25.28|1100 Dinastia Ming;1112 Dinastia Ming;1124 Dinastia Ming
Zhoushan 122.1 30.05|1100 Dinastia Ming;1112 Dinastia Ming;1124 Dinastia Ming
Xiamen_45 118.1 24.5|1100 Dinastia Ming;1112 Dinastia Ming;1124 Dinastia Ming
Santa_Cruz_45 -64.75 17.73|1100 None;1112 None;1124 None
Xiamen 118.1 24.47|1100 Dinastia Ming;1112 Dinastia Ming;1124 Dinastia Ming
Santa_Cruz -64.75 17.73|1100 None;1112 None;1124 None
Bremen_Stade 9.47 53.6|1100 Príncipe-Arcebispado d;1112 Príncipe-Arcebispado d;1124 Príncipe-Arcebispado d
Nizhnekolymsk 160.9 68.5|1100 Povos da Sibéria (even;1112 Povos da Sibéria (even;1124 Povos da Sibéria (even
Castries -60.99 14.01|1100 Caribes;1112 Caribes;1124 Caribes
Richmond -77.44 37.54|1100 Povos algonquinos do l;1112 Povos algonquinos do l;1124 Povos algonquinos do l
Aberdeen -2.15 57.15|1100 Reino da Esc;1112 Reino da Esc;1124 Reino da Esc
Orange 4.81 44.14|1100 Principado de Or;1112 Principado de Or;1124 Principado de Or
Copenhague_45 12.53 55.67|1100 Dinamarca-N;1112 Dinamarca-N;1124 Dinamarca-N
Trondheim 10.4 63.4|1100 Dinamarca-N;1112 Dinamarca-N;1124 Dinamarca-N
Chita 113.5 52.05|1100 Transba;1112 Transba;1124 Transba
Ha_Tinh 105.88 18.34|1100 Đại Việt (d;1112 Đại Việt (d;1124 Đại Việt (d
Cidade_do_Cabo 18.45 -33.95|1100 Povos cois;1112 Povos cois;1124 Povos cois
Paramaribo -55.2 5.82|1100 Povos da Gui;1112 Povos da Gui;1124 Povos da Gui
Erie_PA -80.08 42.1|1100 Eries;1112 Eries;1124 Eries
Nerchinsk 116.55 51.98|1100 Transbai;1112 Transbai;1124 Transbai
Caiena -52.33 4.92|1100 Povos da Gui;1112 Povos da Gui;1124 Povos da Gui
Saint-Louis -16.5 16.03|1100 Povos e che;1112 Povos e che;1124 Povos e che
Dinant 4.92 50.255|1100 Principado-Bispado de L;1112 Principado-Bispado de L;1124 Principado-Bispado de L
Estrasburgo 7.75 48.58|1100 Cidade Livre;1112 Cidade Livre;1124 Cidade Livre
Zweibrücken 7.36 49.25|1100 Ducado do Pal;1112 Ducado do Pal;1124 Ducado do Pal
Halle 11.97 51.48|1100 Arcebispado;1112 Arcebispado;1124 Arcebispado
Brunsvique 10.52 52.27|1100 Cidade de B;1112 Cidade de B;1124 Cidade de B
Oldenburg 8.21 53.14|1100 Condado de Old;1112 Condado de Old;1124 Condado de Old
Khotyn 26.49 48.51|1100 Principado da Mol;1112 Principado da Mol;1124 Principado da Mol
Hualien 121.55 23.98|1100 Povos indígenas de T;1112 Povos indígenas de T;1124 Povos indígenas de T
Guam 144.79 13.45|1100 Guam (c;1112 Guam (c;1124 Guam (c
Filadélfia -75.17 39.98|1100 Lenapes;1112 Lenapes;1124 Lenapes
Cafayate -65.98 -26.07|1100 Vales;1112 Vales;1124 Vales
Ayawaso -0.28 5.68|1100 Reino de Acra;1112 Reino de Acra;1124 Reino de Acra
Bulawayo 28.58 -20.15|1100 Reino de Butua;1112 Reino de Butua;1124 Reino de Butua
Dubrovnik 18.1 42.65|1100 República de Rag;1112 República de Rag;1124 República de Rag
Iași 27.59 47.16|1100 Principado da Mol;1112 Principado da Mol;1124 Principado da Mol
Abakan 91.4 53.7|1100 Quirguizes;1112 Quirguizes;1124 Quirguizes
Saigon 106.7 10.78|1100 Reino do Camb;1112 Reino do Camb;1124 Reino do Camb
Havana -82.38 23.13|1100 Cuba/Capitania;1112 Cuba/Capitania;1124 Cuba/Capitania
Hotin 26.49 48.51|1100 Principado da Moldávia;1112 Principado da Moldávia;1124 Principado da Moldávia
Petropavlovsk-Kamchatski 158.65 53.02|1100 Itelmenes;1112 Itelmenes;1124 Itelmenes
Bencoolen 102.26 -3.8|1100 Sumatra;1112 Sumatra;1124 Sumatra
Lexington -84.5 38.04|1100 Vale do Ohio;1112 Vale do Ohio;1124 Vale do Ohio
Columbus -83.0 39.96|1100 Vale do Ohio;1112 Vale do Ohio;1124 Vale do Ohio
Barcelonnette 6.65 44.39|1100 Ducado de Sab;1112 Ducado de Sab;1124 Ducado de Sab
Liège 5.57 50.64|1100 Principado-Bispado de Liège;1112 Principado-Bispado de Liège;1124 Principado-Bispado de Liège
Celle 10.08 52.62|1100 Principado de Lun;1112 Principado de Lun;1124 Principado de Lun
Quedlinburg 11.15 51.79|1100 Estados men;1112 Estados men;1124 Estados men
Nordhausen 10.79 51.5|1100 Estados men;1112 Estados men;1124 Estados men
Paramushir 155.8 50.35|1100 Ainus;1112 Ainus;1124 Ainus
Simushir 152.0 47.0|1100 Ainus;1112 Ainus;1124 Ainus
Kunashir 145.9 44.15|1100 Ainus;1112 Ainus;1124 Ainus
Kythira 23.0 36.2|1100 República de Ven;1112 República de Ven;1124 República de Ven
Nassau -77.35 25.06|1100 Bahamas;1112 Bahamas;1124 Bahamas
Ha_Tien 104.49 10.38|1100 Reino do Cam;1112 Reino do Cam;1124 Reino do Cam
Champasak 105.87 14.89|1100 Reino de Lan;1112 Reino de Lan;1124 Reino de Lan
Anadyr 177.0 64.8|1100 Chukotka;1112 Chukotka;1124 Chukotka
Barnaul 83.77 53.35|1100 Altai;1112 Altai;1124 Altai
Iqaluit -68.52 63.75|1100 Inuítes;1112 Inuítes;1124 Inuítes
Kuujjuaq -68.4 58.1|1100 Innus;1112 Innus;1124 Innus
Hanau 8.92 50.13|1100 Condado de Han;1112 Condado de Han;1124 Condado de Han
Craiova 23.8 44.32|1100 Principado da Val;1112 Principado da Val;1124 Principado da Val
Trivandrum 76.94 8.52|1100 Reino de Ven;1112 Reino de Ven;1124 Reino de Ven
Bhawanipatna 83.16 19.91|1100 Reino de Kal;1112 Reino de Kal;1124 Reino de Kal
Vĩnh_Long 105.97 10.25|1100 Reino do Cam;1112 Reino do Cam;1124 Reino do Cam
Cần_Thơ 105.78 10.04|1100 Reino do Cam;1112 Reino do Cam;1124 Reino do Cam
Allada 2.15 6.66|1100 Reino de All;1112 Reino de All;1124 Reino de All
Labé -12.28 11.32|1100 Povos;1112 Povos;1124 Povos
Riad 46.72 24.63|1100 Tribos;1112 Tribos;1124 Tribos
Natchez -91.4 31.56|1100 Natchez;1112 Natchez;1124 Natchez
Vila_Boa_de_Goiás -50.14 -15.93|1100 Povos;1112 Povos;1124 Povos
Nuuk -51.74 64.18|1100 Groenlândia (in;1112 Groenlândia (in;1124 Groenlândia (in
Swellendam 20.44 -34.02|1100 Povos coi;1112 Povos coi;1124 Povos coi
Bakhchysarai 33.86 44.75|1100 Canato da Crim;1112 Canato da Crim;1124 Canato da Crim
Kottayam 76.52 9.59|1100 Principados do c;1112 Principados do c;1124 Principados do c
Ras_al-Khaimah 55.96 25.78|1100 Xeicados;1112 Xeicados;1124 Xeicados
Kyebi -0.55 6.17|1100 Estados ak;1112 Estados ak;1124 Estados ak
Rio_Grande -52.1 -32.03|1100 Povos/Charrua/Minuano;1112 Povos/Charrua/Minuano;1124 Povos/Charrua/Minuano
Nioro -9.59 15.23|1100 Povos/Tribos;1112 Povos/Tribos;1124 Povos/Tribos
Porto_Alegre -51.23 -30.03|1100 Povos;1112 Povos;1124 Povos
Syracuse -76.15 43.05|1100 Confederação Haud;1112 Confederação Haud;1124 Confederação Haud
Echota -84.2 35.5|1100 Nação Cher;1112 Nação Cher;1124 Nação Cher
Victoria_SC 55.45 -4.62|1100 */-;1112 */-;1124 */-
Port_Stanley -59.79 -51.52|1100 */-/Ilhas Mal;1112 */-/Ilhas Mal;1124 */-/Ilhas Mal
Roma 12.48 41.89|1100 Estados Papais;1112 Estados Papais;1124 Estados Papais
Salzburgo 13.04 47.8|1100 Principado-Arce;1112 Principado-Arce;1124 Principado-Arce
Nuremberg 11.08 49.45|1100 Cidade Livre Imperial de Nur;1112 Cidade Livre Imperial de Nur;1124 Cidade Livre Imperial de Nur
Hamburgo 10.0 53.55|1100 Cidade Livre;1112 Cidade Livre;1124 Cidade Livre
Melitopol 35.37 46.85|1100 Canato da Cri;1112 Canato da Cri;1124 Canato da Cri
Leh 77.58 34.16|1100 Reino de Lad;1112 Reino de Lad;1124 Reino de Lad
Bhuj 69.67 23.25|1100 Reino de Kut;1112 Reino de Kut;1124 Reino de Kut
Ranchi 85.33 23.36|1100 Chefias;1112 Chefias;1124 Chefias
Jabalpur 79.95 23.17|1100 Reino de Gar;1112 Reino de Gar;1124 Reino de Gar
Jagdalpur 82.02 19.08|1100 Reino de Bas;1112 Reino de Bas;1124 Reino de Bas
Jumla 82.18 29.27|1100 Reinos Bai;1112 Reinos Bai;1124 Reinos Bai
Almora 79.66 29.6|1100 Reino de Kum;1112 Reino de Kum;1124 Reino de Kum
Imphal 93.94 24.81|1100 Reino de Man;1112 Reino de Man;1124 Reino de Man
Bangcoc 100.5 13.75|1100 Reino de Ayu;1112 Reino de Ayu;1124 Reino de Ayu
Patani 101.27 6.87|1100 Reino de Ayu/Sultanato de Pat;1112 Reino de Ayu/Sultanato de Pat;1124 Reino de Ayu/Sultanato de Pat
Phnom_Penh 104.92 11.56|1100 Reino do Cam;1112 Reino do Cam;1124 Reino do Cam
Penang 100.33 5.41|1100 Kedah;1112 Kedah;1124 Kedah
Banyuwangi 114.37 -8.22|1100 Reino de Bla;1112 Reino de Bla;1124 Reino de Bla
Naha 127.68 26.21|1100 Reino de Ry/Reino das Ry/Ryukyu;1112 Reino de Ry/Reino das Ry/Ryukyu;1124 Reino de Ry/Reino das Ry/Ryukyu
Murzuq 13.92 25.92|1100 Fezzan;1112 Fezzan;1124 Fezzan
Kilwa 39.51 -8.96|1100 Sultanato de Kil;1112 Sultanato de Kil;1124 Sultanato de Kil
Oió 3.93 7.85|1100 Império de Oió;1112 Império de Oió;1124 Império de Oió
Kano 8.52 12.0|1100 Estados hau;1112 Estados hau;1124 Estados hau
Graaff-Reinet 24.53 -32.25|1100 Povos/Khoi/San;1112 Povos/Khoi/San;1124 Povos/Khoi/San
Chattanooga -85.31 35.05|1100 Reserva/Nação Che;1112 Reserva/Nação Che;1124 Reserva/Nação Che
San_Francisco -122.42 37.77|1100 */-;1112 */-;1124 */-
San_Diego -117.16 32.72|1100 */-;1112 */-;1124 */-
Kingston -76.79 17.97|1100 Jamaica/Índias Ocid;1112 Jamaica/Índias Ocid;1124 Jamaica/Índias Ocid
Sydney 151.21 -33.87|1100 Povos;1112 Povos;1124 Povos
Alice_Springs 133.88 -23.7|1100 Arrernte;1112 Arrernte;1124 Arrernte
Auckland 174.76 -36.85|1100 Nova Zel;1112 Nova Zel;1124 Nova Zel
Honolulu -157.86 21.31|1100 Reino/Reinos/Ilhas Hav;1112 Reino/Reinos/Ilhas Hav;1124 Reino/Reinos/Ilhas Hav
Papeete -149.57 -17.54|1100 Taiti/Reino/Povos;1112 Taiti/Reino/Povos;1124 Taiti/Reino/Povos'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in re.split(r';(?! )',r):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q in('-','*None') if x in('*','-') else q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
