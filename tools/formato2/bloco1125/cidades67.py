"""Prova do bloco 1125-1149: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades67.py [b67-formas.json]"""
import json,re,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b67-formas.json')); S=[s for s in S if s['y0']<=1885]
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
T='''Paris 2.35 48.86|1125 Reino da Fra;1149 Reino da Fra
Rouen 1.1 49.44|1134 Normandia (Hen;1135 Normandia (Est;1144 Normandia e Anj
Caen -.36 49.18|1137 Normandia (Est;1138 Condado de Anjou (Geo
Angers -.55 47.47|1128 Condado de Anjou (Ful;1129 Condado de Anjou (Geo;1144 Normandia e Anj
Bordeaux -.58 44.84|1126 Ducado da Aquitânia (Guilherme IX;1127 Ducado da Aquitânia (Guilherme X;1137 Reino da Fra
Arras 2.77 50.29|1126 Condado de Flandres (Car;1127 Condado de Flandres (Gui;1128 Condado de Flandres (Teo
Rennes -1.68 48.11|1147 Ducado da Bretanha (Con
Toulouse 1.44 43.6|1147 Condado de Toulouse (Afo;1148 Condado de Toulouse (Rai
Aix 5.45 43.53|1130 Condado da Provença (Rai;1131 Condado da Provença (Ber;1144 Condado da Provença (Rai
Besançon 6.02 47.24|1126 Franco-Condado (Gui;1127 Franco-Condado (Rei;1148 Franco-Condado (Bea
Londres -.12 51.5|1134 Reino da Inglaterra (Hen;1135 Reino da Ing
Carlisle -2.94 54.89|1135 Reino da Ing;1136 Reino da Esc
Newcastle_norte -1.9 55.3|1138 Reino da Ing;1139 Reino da Esc
Elgin -3.32 57.62|1129 Moray;1130 Reino da Esc
Wigtown -4.6 54.88|1125 Galloway;1149 Galloway
Dublin -6.3 53.35|1125 Reino de Dub;1149 Reino de Dub
Galway -8.9 53.3|1125 Reinos ga;1149 Reinos ga
Caernarfon -4.27 53.14|1136 Gwynedd (Gru;1137 Gwynedd (Owa
Aberystwyth -4.08 52.41|1135 Reino da Ing;1136 Gwynedd
Carmarthen -4.31 51.86|1145 Reino da Ing;1146 Deheubarth
Munique 11.58 48.14|1125 Ducado da Baviera (Henrique, o N;1126 Ducado da Baviera (Henrique, o S;1138 Ducado da Baviera (Leo;1141 Ducado da Baviera (rei;1143 Ducado da Baviera (Henrique J
Viena 16.37 48.21|1135 Marca da Áustria (Leopoldo III;1136 Marca da Áustria (Leopoldo IV;1141 Marca da Áustria (Hen
Graz 15.44 47.07|1128 Marca da Estíria (Leo;1129 Marca da Estíria (Ota
Brandemburgo 12.55 52.41|1126 Hevélios;1149 Hevélios (Pri
Schwerin 11.41 53.63|1126 Obotritas (Hen;1127 Obotritas;1131 Obotritas (Nik
Oldenburg_Holstein 10.88 54.29|1130 Obotritas;1131 Vágria;1138 Schleswig e Hol
Arkona 13.4 54.55|1125 Rügen;1149 Rügen
Praga 14.42 50.09|1125 Ducado da Boê;1149 Ducado da Boê
Wrocław 17.03 51.11|1137 Polônia (Boleslau III;1138 Polônia (Lad;1146 Polônia (Boleslau IV
Cracóvia 19.94 50.06|1137 Polônia (Boleslau III;1138 Polônia (Lad;1146 Polônia (Boleslau IV
Płock 19.71 52.55|1137 Polônia (Boleslau III;1138 Mazóvia;1146 Polônia (Boleslau IV
Poznań 16.93 52.41|1137 Polônia (Boleslau III;1138 Grande Polônia
Gdańsk 18.65 54.35|1137 Polônia (Boleslau III;1138 Pomerélia
Kiev 30.52 50.45|1131 Rus de Kiev;1132 Principado de Kie
Novgorod 31.28 58.52|1131 Rus de Kiev;1132 Novgorod (prí;1136 República de Nov
Suzdal 40.45 56.42|1131 Rus de Kiev;1132 Rostov e Suz
Polotsk 28.79 55.49|1128 Principado de Pol;1129 Rus de Kiev;1132 Principado de Pol
Chernihiv 31.29 51.49|1125 Chernigov;1149 Chernigov
Halych 24.73 49.12|1140 Peremyshl;1141 Galícia (Vol
Palermo 13.36 38.12|1126 Condado da Sic;1127 Sicília e Apú;1130 Reino da Sicília (Rog
Salerno 14.77 40.68|1126 Ducado da Apú;1127 Sicília e Apú;1130 Reino da Sicília (Rog
Bari 16.87 41.12|1131 Bari;1132 Reino da Sicília (Rog
Cápua 14.21 41.11|1133 Principado de Cáp;1134 Reino da Sicília (Rog
Nápoles 14.25 40.85|1136 Ducado de Náp;1137 Reino da Sicília (Rog
Chieti 14.17 42.35|1139 Abruzos;1140 Reino da Sicília (Rog
Toledo -4.02 39.86|1125 Leão e Castela (Urr;1126 Leão e Castela (Afo
Saragoça -.88 41.65|1133 Aragão e Nav;1134 Leão e Castela (Afo;1136 Reino de Ara;1137 Coroa de Ara
Pamplona -1.64 42.81|1133 Aragão e Nav;1134 Reino de Pam
Barcelona 2.17 41.39|1136 Condado de Bar;1137 Coroa de Ara
Tortosa .52 40.81|1142 Império Almorávida (Ali;1147 Valência;1148 Coroa de Ara
Lérida .63 41.61|1148 Lérida;1149 Coroa de Ara
Almería -2.46 36.84|1142 Império Almorávida (Ali;1146 Império Almorávida (Tas;1147 Leão e Cas
Sevilha -5.98 37.39|1146 Império Almorávida (Tas;1147 Califado Alm
Córdova -4.78 37.88|1147 Império Almorávida (Tas;1148 Califado Alm
Málaga -4.42 36.72|1144 Império Almorávida (Tas;1145 Málaga
Valência -.38 39.47|1144 Império Almorávida (Tas;1145 Valência;1147 Múrcia
Lisboa -9.14 38.72|1142 Império Almorávida (Ali;1146 Império Almorávida (Tas;1147 Reino de Por
Mértola -7.66 37.64|1143 Império Almorávida (Tas;1144 Mértola;1145 Badajoz;1146 Mértola
Coimbra -8.42 40.21|1127 Condado Portucalense (Ter;1128 Condado Portucalense (Afo;1139 Reino de Por
Zagreb 15.98 45.81|1125 Reino da Hun;1149 Reino da Hun
Split 16.44 43.51|1132 República de Ven;1133 Reino da Hun
Zadar 15.23 44.12|1125 República de Ven;1149 República de Ven
Sarajevo 18.42 43.85|1136 Bósnia;1137 Reino da Hun
Podgorica 19.26 42.44|1145 Dóclea;1146 Principado da Dóc;1149 Reino da Sér
Atenas 23.73 37.98|1125 Império Biz;1149 Império Biz
Konya 32.48 37.87|1125 Sultanato de Rum;1149 Sultanato de Rum
Ancara 32.86 39.93|1126 Sultanato de Rum;1127 Emirado Dan;1143 Sultanato de Rum
Sivas 37.02 39.75|1133 Emirado Danismêndida (Emi;1134 Emirado Danismêndida (Meh;1142 Danismêndidas de Siv
Malatya 38.31 38.35|1141 Emirado Danismêndida (Meh;1142 Danismêndidas de Mal
Adana 35.32 37.0|1131 Principado de Ant;1132 Armênios;1137 Império Biz
Urfa 38.79 37.16|1130 Condado de Edessa (Joscelino I;1131 Condado de Edessa (Joscelino II;1144 Império Zênguida (Ima;1146 Império Zênguida (Nur
Trebizonda 39.72 41.0|1125 Império Biz;1126 Trebizonda;1140 Império Biz
Ani 43.57 40.51|1125 Reino da Geó;1126 Ani
Tbilisi 44.8 41.7|1125 Reino da Geó;1149 Reino da Geó
Alepo 37.16 36.2|1127 Alepo;1128 Império Zênguida (Ima;1146 Império Zênguida (Nur
Damasco 36.3 33.51|1125 Emirado de Dam;1149 Emirado de Dam
Homs 36.72 34.73|1137 Emirado de Dam;1138 Império Zênguida (Ima;1146 Império Zênguida (Nur
Hama 36.75 35.13|1129 Emirado de Dam;1130 Império Zên;1133 Emirado de Dam;1135 Império Zên
Banias 35.69 33.25|1125 Emirado de Dam;1126 Nizaris;1129 Reino de Jer;1132 Emirado de Dam;1140 Reino de Jer
Cairo 31.24 30.05|1125 Califado Fat;1149 Califado Fat
Jerusalém 35.23 31.78|1125 Reino de Jer;1149 Reino de Jer
Ascalão 34.57 31.67|1125 Califado Fat;1149 Califado Fat
Bagdá 44.37 33.31|1125 Sultanato Sel;1149 Sultanato Sel
Mosul 43.13 36.34|1126 Mosul (Aqs;1127 Império Zênguida (Ima;1146 Mosul (zên
Shiraz 52.53 29.6|1147 Sultanato Sel;1148 Fars
Isfahan 51.67 32.65|1125 Sultanato Sel;1149 Sultanato Sel
Merv 61.83 37.6|1125 Grande Império Sel;1149 Grande Império Sel
Ghazni 68.42 33.55|1147 Império Gaz;1148 Reino Ghú;1149 Império Gaz
Samarcanda 66.97 39.65|1140 Canato Caracânida (vassalo sel;1141 Canato Caracânida (vassalo dos
Urgench 59.15 42.3|1126 Corásmia (Qut;1127 Corásmia (Ats
Kashgar 75.99 39.47|1133 Canato Car;1134 Kara Khi
Bishkek 74.6 42.87|1133 Canato Car;1134 Kara Khi
Lahore 74.34 31.55|1125 Império Gaz;1149 Império Gaz
Multan 71.47 30.2|1125 Emirado de Mul;1149 Emirado de Mul
Délhi 77.21 28.65|1125 Tomaras;1149 Tomaras
Ujjain 75.78 23.18|1135 Reino Par;1136 Reino Sol;1144 Reino Par
Malda 88.14 25.0|1125 Império Pala;1149 Império Pala
Daca 90.41 23.71|1125 Vanga;1149 Vanga
Kalyani 77.0 17.87|1125 Império Chaluk;1149 Império Chaluk
Vijayawada 80.63 16.51|1131 Vengi;1132 Chodas
Thanjavur 79.13 10.79|1125 Império Cho;1149 Império Cho
Polonnaruwa 81.0 7.94|1131 Reino de Polonnaruwa (Vik;1132 Reino de Polonnaruwa (Gaj
Pagan 94.86 21.17|1125 Reino de Pag;1149 Reino de Pag
Angkor 103.87 13.41|1125 Império Khm;1149 Império Khm
Vijaya 109.1 13.92|1144 Champa;1145 Champa (ocu;1149 Champa
Hanói 105.85 21.03|1125 Đại Việt (dinastia Lý;1149 Đại Việt (dinastia Lý
Pequim 116.4 39.9|1125 Dinastia Song;1126 Dinastia Jin;1149 Dinastia Jin
Taiyuan 112.55 37.87|1125 Dinastia Song;1126 Dinastia Jin
Kaifeng 114.35 34.8|1129 Dinastia Song;1130 Da Qi;1137 Dinastia Jin;1139 Dinastia Song;1140 Dinastia Jin
Jinan 117.0 36.65|1127 Dinastia Song;1128 Dinastia Jin;1130 Da Qi;1137 Dinastia Jin
Xian 108.94 34.26|1129 Dinastia Song;1130 Dinastia Jin;1131 Da Qi;1137 Dinastia Jin;1139 Dinastia Song;1140 Dinastia Jin
Hangzhou 120.16 30.25|1125 Dinastia Song;1149 Dinastia Song
Xining 101.77 36.62|1130 Dinastia Song;1131 Dinastia Jin;1136 Xia
Sanaa 44.2 15.36|1125 Sanaa (ham;1149 Sanaa (ham
Taizz 44.02 13.58|1137 Reino Sul;1138 Áden
Marraquexe -8.0 31.63|1142 Império Almorávida (Ali;1146 Império Almorávida (Tas;1147 Califado Alm
Tinmel -8.23 30.98|1129 Almóadas;1130 Califado Alm
Fez -5.0 34.03|1145 Império Alm;1146 Califado Alm
Argel 3.06 36.75|1144 Império Alm;1145 Reino Ham
Túnis 10.17 36.8|1127 Túnis;1128 Reino Ham;1149 Túnis
Mahdia 11.03 35.5|1147 Reino Zir;1148 Reino da África
Djerba 10.86 33.87|1134 Reino Zir;1135 Reino da África
Trípoli_da_Líbia 13.19 32.89|1145 Trípoli;1146 Reino da África
Lalibela 39.04 12.03|1136 Reino da Eti;1137 Reino Zag
Koumbi_Saleh -7.97 15.77|1125 Império de Gana;1149 Império de Gana
Gisors 1.78 49.28|1125 Normandia;1137 Normandia;1149 Normandia
Edimburgo -3.2 55.93|1125 Reino da Esc;1137 Reino da Esc;1149 Reino da Esc
Nicósia 33.36 35.17|1125 Império Biz;1137 Império Biz;1149 Império Biz
Ajmer 74.64 26.45|1125 Reino Cha;1137 Reino Cha;1149 Reino Cha
Tripuri 79.84 23.13|1125 Kalachuris de Tri;1137 Kalachuris de Tri;1149 Kalachuris de Tri
Hiraizumi 141.11 38.99|1125 Fujiwara;1137 Fujiwara;1149 Fujiwara
Divriği 38.12 39.37|1125 Mengujek;1137 Mengujek;1149 Mengujek
Évreux 1.15 49.02|1125 Império Ang;1137 Império Ang;1149 Império Ang
Copenhague 12.57 55.68|1125 Reino da Din;1137 Reino da Din;1149 Reino da Din
Burgos -3.7 42.34|1125 Reino de Castela;1137 Reino de Castela;1149 Reino de Castela
Vitória -2.67 42.85|1125 Reino de Navarra;1137 Reino de Navarra;1149 Reino de Navarra
Córdoba -4.78 37.89|1125 Califado Alm;1137 Califado Alm;1149 Califado Alm
Palma 2.65 39.57|1125 Ilhas Bal;1137 Ilhas Bal;1149 Ilhas Bal
Riga 24.11 56.95|1125 Livônios;1137 Livônios;1149 Livônios
Tartu 26.72 58.38|1125 Estonianos;1137 Estonianos;1149 Estonianos
Vilnius 25.28 54.69|1125 Lituânia (duq;1137 Lituânia (duq;1149 Lituânia (duq
Vladimir 40.41 56.13|1125 Grão-Principado de Mos;1137 Grão-Principado de Mos;1149 Grão-Principado de Mos
Bolgar 49.05 54.97|1125 Bulgária do Vol;1137 Bulgária do Vol;1149 Bulgária do Vol
Budapeste 19.04 47.5|1125 Reino da Hun;1137 Reino da Hun;1149 Reino da Hun
Varna 27.91 43.21|1125 Império Biz;1137 Império Biz;1149 Império Biz
Plovdiv 24.75 42.15|1125 Império Biz;1137 Império Biz;1149 Império Biz
Tessalônica 22.94 40.64|1125 Império Biz;1137 Império Biz;1149 Império Biz
Constantinopla 28.95 41.01|1125 Império Biz;1137 Império Biz;1149 Império Biz
Tabriz 46.29 38.08|1125 Atabeis;1137 Atabeis;1149 Atabeis
Trípoli_do_Líbano 35.85 34.44|1125 Condado de Trí;1137 Condado de Trí;1149 Condado de Trí
Antioquia 36.16 36.2|1125 Principado de Ant;1137 Principado de Ant;1149 Principado de Ant
Kannauj 79.92 27.05|1125 Reino Gah;1137 Reino Gah;1149 Reino Gah
Patan 72.13 23.85|1125 Reino Sol;1137 Reino Sol;1149 Reino Sol
Halebidu 76.0 13.21|1125 Reino Hoy;1137 Reino Hoy;1149 Reino Hoy
Gaur 88.13 24.87|1125 Reino dos Sen;1137 Reino dos Sen;1149 Reino dos Sen
Yinchuan 106.23 38.49|1125 Xia Oci;1137 Xia Oci;1149 Xia Oci
Dali 100.16 25.7|1125 Reino de Dali;1137 Reino de Dali;1149 Reino de Dali
Kediri 112.0 -7.82|1125 Reino de Ked;1137 Reino de Ked;1149 Reino de Ked
Verona 10.99 45.44|1125 Comuna de Verona;1137 Comuna de Verona;1149 Comuna de Verona
Kuressaare 22.49 58.25|1125 Saaremaa;1137 Saaremaa;1149 Saaremaa
Sarai 47.5 47.2|1125 Cumânia;1137 Cumânia;1149 Cumânia
Kaesong 126.55 37.97|1125 Reino de Gor;1137 Reino de Gor;1149 Reino de Gor
Trípoli 13.19 32.88|1125 Ifríquia;1137 Ifríquia;1149 Ifríquia
Faro -7.93 37.02|1125 Califado Alm;1137 Califado Alm;1149 Califado Alm
Kaliningrad 20.51 54.71|1125 Sambianos;1137 Sambianos;1149 Sambianos
Alamut 50.59 36.44|1125 Estado niz;1137 Estado niz;1149 Estado niz
Pyongyang 125.75 39.02|1125 Reino de Gor;1137 Reino de Gor;1149 Reino de Gor
Estocolmo 18.07 59.33|1125 Reino da Sué;1137 Reino da Sué;1149 Reino da Sué
Klagenfurt 14.31 46.62|1125 Caríntia e Car;1137 Caríntia e Car;1149 Caríntia e Car
Salônica 22.94 40.64|1125 Império de Nic;1137 Império de Nic;1149 Império de Nic
Ioannina 20.85 39.66|1125 Despotado do Épi;1137 Despotado do Épi;1149 Despotado do Épi
Ceuta -5.32 35.89|1125 Ceuta e Tân;1137 Ceuta e Tân;1149 Ceuta e Tân
Tunes 10.17 36.8|1125 Reino Haf;1137 Reino Haf;1149 Reino Haf
Seul 126.98 37.57|1125 Goryeo;1137 Goryeo;1149 Goryeo
Dambadeniya 80.15 7.37|1125 Reino de Dam;1137 Reino de Dam;1149 Reino de Dam
Bagan 94.87 21.17|1125 Reino de Pag;1137 Reino de Pag;1149 Reino de Pag
Innsbruck 11.4 47.27|1125 Tirol (Mei;1137 Tirol (Mei;1149 Tirol (Mei
Fuzhou 119.3 26.08|1125 Dinastia Song;1137 Dinastia Song;1149 Dinastia Song
Warangal 79.6 17.97|1125 Reino Kak;1137 Reino Kak;1149 Reino Kak
Daulatabad 75.21 19.94|1125 Reino Yad;1137 Reino Yad;1149 Reino Yad
Trenčín 18.04 48.89|1125 Reino da Hun;1137 Reino da Hun;1149 Reino da Hun
Oristano 8.6 39.9|1125 Juizado de Arb;1137 Juizado de Arb;1149 Juizado de Arb
Calais 1.86 50.95|1125 Reino da Fra;1137 Reino da Fra;1149 Reino da Fra
Abbeville 1.83 50.1|1125 Ponthieu;1137 Ponthieu;1149 Ponthieu
Perpignan 2.9 42.7|1125 Reino de Maiorca;1137 Reino de Maiorca;1149 Reino de Maiorca
Mostar 17.81 43.34|1125 Reino da Sér;1137 Reino da Sér;1149 Reino da Sér
Bursa 29.06 40.18|1125 Império Biz;1137 Império Biz;1149 Império Biz
Lausana_Moudon 6.8 46.67|1125 Baronia de Vaud;1137 Baronia de Vaud;1149 Baronia de Vaud
Bruxelas 4.35 50.85|1125 Ducado de Brabante (Jo;1137 Ducado de Brabante (Jo;1149 Ducado de Brabante (Jo
Świdnica 16.49 50.84|1125 Ducado de Świd;1137 Ducado de Świd;1149 Ducado de Świd
Freiburg 7.85 48.0|1125 Condado de Fre;1137 Condado de Fre;1149 Condado de Fre
Zurique 8.65 47.4|1125 Cidade Livre;1137 Cidade Livre;1149 Cidade Livre
Lüneburg 10.41 53.25|1125 Principado de Lün;1137 Principado de Lün;1149 Principado de Lün
Arnsberg 8.08 51.4|1125 Condado de Arn;1137 Condado de Arn;1149 Condado de Arn
Bergen 5.33 60.39|1125 Reino da Noruega (Mag;1137 Reino da Noruega (Mag;1149 Reino da Noruega (Mag
Visby 18.3 57.63|1125 Reino da Suécia;1137 Reino da Suécia;1149 Reino da Suécia
Gênova 8.93 44.41|1125 República de Gên;1137 República de Gên;1149 República de Gên
Pavia 9.16 45.19|1125 Pavia;1137 Pavia;1149 Pavia
Forlì 12.04 44.22|1125 Forlì;1137 Forlì;1149 Forlì
Viterbo 12.11 42.42|1125 Viterbo e;1137 Viterbo e;1149 Viterbo e
Volterra 10.86 43.4|1125 Comuna de Vol;1137 Comuna de Vol;1149 Comuna de Vol
Trieste 13.77 45.65|1125 Comuna de Tri;1137 Comuna de Tri;1149 Comuna de Tri
Ronda -5.17 36.74|1125 Sultanato Mer;1137 Sultanato Mer;1149 Sultanato Mer
Vidin 22.87 43.99|1125 Império Búl;1137 Império Búl;1149 Império Búl
Belgrado_Kragujevac 20.92 44.01|1125 Império Sér;1137 Império Sér;1149 Império Sér
Vlorë 19.49 40.47|1125 Império Sér;1137 Império Sér;1149 Império Sér
Edirne 26.55 41.68|1125 Império Biz;1137 Império Biz;1149 Império Biz
Bucareste 26.1 44.43|1125 Principado da Val;1137 Principado da Val;1149 Principado da Val
Suceava 26.25 47.65|1125 Moldávia (mar;1137 Moldávia (mar;1149 Moldávia (mar
Briansk 34.36 53.24|1125 Principado de Bri;1137 Principado de Bri;1149 Principado de Bri
Moscou 37.62 55.75|1125 Grão-Principado de Mos;1137 Grão-Principado de Mos;1149 Grão-Principado de Mos
Azov 39.42 47.11|1125 Horda de Ouro;1137 Horda de Ouro;1149 Horda de Ouro
Sis_Kozan 35.81 37.45|1125 Reino Armênio;1137 Reino Armênio;1149 Reino Armênio
Gorgan 54.43 36.84|1125 Khorasan;1137 Khorasan;1149 Khorasan
Sonargaon_Daca 90.4 23.75|1125 Bengala ori;1137 Bengala ori;1149 Bengala ori
Pandua_Gaur 88.13 24.95|1125 Bengala oci;1137 Bengala oci;1149 Bengala oci
Kanchipuram 79.7 12.83|1125 Tondaim;1137 Tondaim;1149 Tondaim
Thatta 67.92 24.75|1125 Sind (din;1137 Sind (din;1149 Sind (din
Ayutthaya_Suphan 100.12 14.47|1125 Reino de Sup;1137 Reino de Sup;1149 Reino de Sup
Lopburi 100.65 14.8|1125 Reino de Lav;1137 Reino de Lav;1149 Reino de Lav
Pinya_Ava 96.0 21.75|1125 Reino de Pin;1137 Reino de Pin;1149 Reino de Pin
Monywa 95.14 22.11|1125 Reino de Sag;1137 Reino de Sag;1149 Reino de Sag
Lhasa 91.1 29.65|1125 Tibete (Sak;1137 Tibete (Sak;1149 Tibete (Sak
Hamhung 127.54 39.92|1125 Império Yuan;1137 Império Yuan;1149 Império Yuan
Dongola 30.48 19.17|1125 Makúria;1137 Makúria;1149 Makúria
Timbuctu -3.0 16.77|1125 Império do Mali;1137 Império do Mali;1149 Império do Mali
Tenochtitlan -99.13 19.43|1125 *;1137 *;1149 *
Kunming 102.71 25.04|1125 Império Yuan;1137 Império Yuan;1149 Império Yuan
Brest -4.49 48.39|1125 Brest (Ing;1137 Brest (Ing;1149 Brest (Ing
Besançon_Dole 5.49 47.1|1125 Artois e;1137 Artois e;1149 Artois e
Arnhem 5.91 51.98|1125 Ducado de Gueldres;1137 Ducado de Gueldres;1149 Ducado de Gueldres
Jülich 6.36 50.92|1125 Ducado de Jül;1137 Ducado de Jül;1149 Ducado de Jül
Brno 16.61 49.2|1125 Margraviato da Mor;1137 Margraviato da Mor;1149 Margraviato da Mor
Erfurt_Gota 10.71 50.95|1125 Turíngia e;1137 Turíngia e;1149 Turíngia e
Malmö 13.0 55.6|1125 Castelos;1137 Castelos;1149 Castelos
Lochmaben -3.44 55.13|1125 Reino da Ing;1137 Reino da Ing;1149 Reino da Ing
Belluno 12.21 46.14|1125 Terras dos Hab;1137 Terras dos Hab;1149 Terras dos Hab
Pisa 10.4 43.72|1125 República de Pisa;1137 República de Pisa;1149 República de Pisa
Siena 11.33 43.32|1125 República de Siena;1137 República de Siena;1149 República de Siena
Perugia 12.39 43.11|1125 Comuna de Per;1137 Comuna de Per;1149 Comuna de Per
Corte 9.15 42.31|1125 Córsega;1137 Córsega;1149 Córsega
Nice 7.27 43.7|1125 Condado da Prov;1137 Condado da Prov;1149 Condado da Prov
Sófia 23.32 42.7|1125 Czarado da Bul;1137 Czarado da Bul;1149 Czarado da Bul
Prilep 21.55 41.35|1125 Reino de Pri;1137 Reino de Pri;1149 Reino de Pri
Kruševac 21.33 43.58|1125 Principado da Sérvia (Laz;1137 Principado da Sérvia (Laz;1149 Principado da Sérvia (Laz
Corfu 19.88 39.6|1125 Reino de Nápoles;1137 Reino de Nápoles;1149 Reino de Nápoles
Smolensk 32.05 54.78|1125 Principado de Smo;1137 Principado de Smo;1149 Principado de Smo
Nizhny_Novgorod 44.0 56.32|1125 Principado de Niz;1137 Principado de Niz;1149 Principado de Niz
Astracã_Sarai 47.0 47.2|1125 Horda;1137 Horda;1149 Horda
Sabzevar 57.68 36.21|1125 Sarbad;1137 Sarbad;1149 Sarbad
Goa 73.9 15.4|1125 Sultanato Bah;1137 Sultanato Bah;1149 Sultanato Bah
Yoshino 135.86 34.36|1125 Corte do Sul;1137 Corte do Sul;1149 Corte do Sul
Singapura 103.85 1.29|1125 Reino de Sin;1137 Reino de Sin;1149 Reino de Sin
Orléans 1.9 47.9|1125 Reino da Fra;1137 Reino da Fra;1149 Reino da Fra
Haia 4.31 52.08|1125 Holanda, Zelândia e Hainaut (W;1137 Holanda, Zelândia e Hainaut (W;1149 Holanda, Zelândia e Hainaut (W
Harlech -4.11 52.86|1125 Reino da Ing;1137 Reino da Ing;1149 Reino da Ing
Wittenberg 12.65 51.87|1125 Eleitorado da Sax;1137 Eleitorado da Sax;1149 Eleitorado da Sax
Dresden 13.74 51.05|1125 Margraviato de Mei;1137 Margraviato de Mei;1149 Margraviato de Mei
Kaunas 23.9 54.9|1125 Grão-Ducado da Lit;1137 Grão-Ducado da Lit;1149 Grão-Ducado da Lit
Udine 13.24 46.06|1125 Patriarcado de Aqu;1137 Patriarcado de Aqu;1149 Patriarcado de Aqu
Malaca 102.25 2.2|1125 Chefias mal;1137 Chefias mal;1149 Chefias mal
Texcoco -98.88 19.51|1125 Acolhuacan;1137 Acolhuacan;1149 Acolhuacan
Sassari 8.56 40.73|1125 Julgado;1137 Julgado;1149 Julgado
Alghero 8.32 40.56|1125 Coroa de Ara;1137 Coroa de Ara;1149 Coroa de Ara
Reims 4.03 49.25|1125 França (Hen;1137 França (Hen;1149 França (Hen
Le_Mans .2 48.0|1125 França (Hen;1137 França (Hen;1149 França (Hen
Ingolstadt 11.42 48.76|1125 Ducado da Baviera-Ing;1137 Ducado da Baviera-Ing;1149 Ducado da Baviera-Ing
Ravena 12.2 44.42|1125 Senhorio de Rav;1137 Senhorio de Rav;1149 Senhorio de Rav
İzmir 27.14 38.42|1125 Beilhique de Ayd;1137 Beilhique de Ayd;1149 Beilhique de Ayd
Cazã 49.1 55.79|1125 Horda de;1137 Horda de;1149 Horda de
Baçorá 47.8 30.48|1125 Jalaíridas;1137 Jalaíridas;1149 Jalaíridas
Cuttack 85.88 20.46|1125 Reino dos Gan;1137 Reino dos Gan;1149 Reino dos Gan
Jaffna 80.02 9.67|1125 Reino de Jaf;1137 Reino de Jaf;1149 Reino de Jaf
Mayapan -89.46 20.63|1125 Liga de May;1137 Liga de May;1149 Liga de May
Cusco -71.97 -13.52|1125 Reino de Cus;1137 Reino de Cus;1149 Reino de Cus
Calcídia 23.6 38.46|1125 República de Ven;1137 República de Ven;1149 República de Ven
Mitilene 26.55 39.1|1125 Senhorio de Les;1137 Senhorio de Les;1149 Senhorio de Les
Sinope 35.08 41.97|1125 Beilhique de Can;1137 Beilhique de Can;1149 Beilhique de Can
Alanya 32.0 36.55|1125 Beilhique de Ala;1137 Beilhique de Ala;1149 Beilhique de Ala
Jajce 17.27 44.34|1125 Reino da Bós;1137 Reino da Bós;1149 Reino da Bós
Caffa 35.38 45.03|1125 Gazária;1137 Gazária;1149 Gazária
Mangup 33.81 44.6|1125 Principado de The;1137 Principado de The;1149 Principado de The
Kilia 29.26 45.45|1125 Principado da Val;1137 Principado da Val;1149 Principado da Val
Yaroslavl 39.89 57.63|1125 Principado de Yar;1137 Principado de Yar;1149 Principado de Yar
Rostov 39.41 57.19|1125 Principado de Ros;1137 Principado de Ros;1149 Principado de Ros
Chojnice 17.56 53.7|1125 Estado da Ord;1137 Estado da Ord;1149 Estado da Ord
Malbork 19.03 54.04|1125 Estado da Ord;1137 Estado da Ord;1149 Estado da Ord
Königsberg 20.51 54.71|1125 Estado da Ord;1137 Estado da Ord;1149 Estado da Ord
Celje 15.27 46.23|1125 Condado de Cil;1137 Condado de Cil;1149 Condado de Cil
Kiel 10.13 54.32|1125 Schleswig;1137 Schleswig;1149 Schleswig
Kirkwall -2.96 58.98|1125 Dinamarca;1137 Dinamarca;1149 Dinamarca
Bayonne -1.47 43.49|1125 Guiena;1137 Guiena;1149 Guiena
Auch .58 43.65|1125 Condado de Arm;1137 Condado de Arm;1149 Condado de Arm
Perpinhã 2.9 42.7|1125 Coroa de Ara;1137 Coroa de Ara;1149 Coroa de Ara
Tânger -5.81 35.77|1125 Sultanato Mer;1137 Sultanato Mer;1149 Sultanato Mer
Cesena 12.24 44.14|1125 Senhorio de Ces;1137 Senhorio de Ces;1149 Senhorio de Ces
Famagusta 33.94 35.12|1125 Famagusta;1137 Famagusta;1149 Famagusta
Junagadh 70.46 21.52|1125 Junagadh;1137 Junagadh;1149 Junagadh
Quy Nhơn 109.0 13.85|1125 Champa;1137 Champa;1149 Champa
Tombuctu -3.0 16.77|1125 Tuaregues;1137 Tuaregues;1149 Tuaregues
Djenné -4.55 13.9|1125 Reino de Dje;1137 Reino de Dje;1149 Reino de Dje
Tlaxcala -98.24 19.32|1125 Tlax;1137 Tlax;1149 Tlax
Breslávia 17.03 51.11|1125 Reino da Boêmia;1137 Reino da Boêmia;1149 Reino da Boêmia
Nancy 6.18 48.69|1125 Ducado da Lorena;1137 Ducado da Lorena;1149 Ducado da Lorena
Toro -5.39 41.52|1125 Coroa de Castela;1137 Coroa de Castela;1149 Coroa de Castela
Taraz 71.4 42.9|1125 Mogulistão;1137 Mogulistão;1149 Mogulistão
Oujda -1.9 34.68|1125 Sultanato Merínida;1137 Sultanato Merínida;1149 Sultanato Merínida
Zaqatala 46.65 41.62|1125 Reino da Geórgia;1137 Reino da Geórgia;1149 Reino da Geórgia
Cherdyn 56.48 60.4|1125 Grande Perm;1137 Grande Perm;1149 Grande Perm
Sudak 34.97 44.85|1125 Gazária (colônias genovesas);1137 Gazária (colônias genovesas);1149 Gazária (colônias genovesas)
Balaklava 33.6 44.52|1125 Gazária (colônias genovesas);1137 Gazária (colônias genovesas);1149 Gazária (colônias genovesas)
Kerch 36.47 45.35|1125 Gazária (colônias genovesas);1137 Gazária (colônias genovesas);1149 Gazária (colônias genovesas)
Veliky_Ustyug 46.3 60.76|1125 Ustyug (Dmitri Shemyaka);1137 Ustyug (Dmitri Shemyaka);1149 Ustyug (Dmitri Shemyaka)
Kandahar 65.71 31.61|1125 Sultanato Timúrida de Herat;1137 Sultanato Timúrida de Herat;1149 Sultanato Timúrida de Herat
Bukhara 64.42 39.77|1125 Samarcanda (timúrida Abdullah);1137 Samarcanda (timúrida Abdullah);1149 Samarcanda (timúrida Abdullah)
Tasquente 69.28 41.31|1125 Samarcanda (timúrida Abdullah);1137 Samarcanda (timúrida Abdullah);1149 Samarcanda (timúrida Abdullah)
Hami 93.51 42.83|1125 Mogulistão;1137 Mogulistão;1149 Mogulistão
Tashkent 69.25 41.3|1125 Samarcanda (timúrida Abdullah);1137 Samarcanda (timúrida Abdullah);1149 Samarcanda (timúrida Abdullah)
Yverdon 6.64 46.78|1125 Ducado de Saboia;1137 Ducado de Saboia;1149 Ducado de Saboia
Venlo 6.17 51.37|1125 Estado Borgonhês (Filipe, o Bom);1137 Estado Borgonhês (Filipe, o Bom);1149 Estado Borgonhês (Filipe, o Bom)
Bautzen 14.42 51.18|1125 Reino da Boêmia;1137 Reino da Boêmia;1149 Reino da Boêmia
Demak 110.64 -6.89|1125 Império Majapahit;1137 Império Majapahit;1149 Império Majapahit
Antuérpia 4.4 51.22|1125 Estado Borgonhês (Filipe, o Bom);1137 Estado Borgonhês (Filipe, o Bom);1149 Estado Borgonhês (Filipe, o Bom)
Cambrai 3.24 50.18|1125 Estado Borgonhês (Filipe, o Bom);1137 Estado Borgonhês (Filipe, o Bom);1149 Estado Borgonhês (Filipe, o Bom)
Breda_NL 4.78 51.59|1125 Estado Borgonhês (Filipe, o Bom);1137 Estado Borgonhês (Filipe, o Bom);1149 Estado Borgonhês (Filipe, o Bom)
Amsterdã 4.9 52.37|1125 Estado Borgonhês (Filipe, o Bom);1137 Estado Borgonhês (Filipe, o Bom);1149 Estado Borgonhês (Filipe, o Bom)
Semarang 110.42 -7.1|1125 Império Majapahit;1137 Império Majapahit;1149 Império Majapahit
Bergen_op_Zoom 4.29 51.49|1125 Estado Borgonhês (Filipe, o Bom);1137 Estado Borgonhês (Filipe, o Bom);1149 Estado Borgonhês (Filipe, o Bom)
Yogyakarta 110.36 -7.8|1125 Império Majapahit;1137 Império Majapahit;1149 Império Majapahit
Bois-le-Duc 5.3 51.69|1125 Estado Borgonhês (Filipe, o Bom);1137 Estado Borgonhês (Filipe, o Bom);1149 Estado Borgonhês (Filipe, o Bom)
Montmédy 5.37 49.52|1125 Estado Borgonhês (Filipe, o Bom);1137 Estado Borgonhês (Filipe, o Bom);1149 Estado Borgonhês (Filipe, o Bom)
Ypres 2.88 50.85|1125 Estado Borgonhês (Filipe, o Bom);1137 Estado Borgonhês (Filipe, o Bom);1149 Estado Borgonhês (Filipe, o Bom)
Odawara 139.15 35.26|1125 *Japão (xogunato Ashikaga);1137 *Japão (xogunato Ashikaga);1149 *Japão (xogunato Ashikaga)
Van 43.38 38.5|1125 Qara Qoyunlu (Ovelha Negra);1137 Qara Qoyunlu (Ovelha Negra);1149 Qara Qoyunlu (Ovelha Negra)
Mashhad 59.6 36.3|1125 Sultanato Tim;1137 Sultanato Tim;1149 Sultanato Tim
Erevan 44.51 40.18|1125 Qara Qoyunlu (Ovelha Negra);1137 Qara Qoyunlu (Ovelha Negra);1149 Qara Qoyunlu (Ovelha Negra)
Cabul 69.17 34.53|1125 Sultanato Timúrida de Herat;1137 Sultanato Timúrida de Herat;1149 Sultanato Timúrida de Herat
Samarkand 66.96 39.65|1125 Samarcanda;1137 Samarcanda;1149 Samarcanda
Andijan 72.34 40.78|1125 Samarcanda (timúrida Abdullah);1137 Samarcanda (timúrida Abdullah);1149 Samarcanda (timúrida Abdullah)
Áden 45.03 12.79|1125 Sultanato Rassúlida do Iêmen;1137 Sultanato Rassúlida do Iêmen;1149 Sultanato Rassúlida do Iêmen
Moca 43.25 13.32|1125 Sultanato Rassúlida do Iêmen;1137 Sultanato Rassúlida do Iêmen;1149 Sultanato Rassúlida do Iêmen
Kirkuk 44.39 35.47|1125 Qara Qoyunlu (Ovelha Negra);1137 Qara Qoyunlu (Ovelha Negra);1149 Qara Qoyunlu (Ovelha Negra)
Erivã 44.51 40.18|1125 Qara Qoyunlu (Ovelha Negra);1137 Qara Qoyunlu (Ovelha Negra);1149 Qara Qoyunlu (Ovelha Negra)
Kapan 46.41 39.2|1125 Qara Qoyunlu (Ovelha Negra);1137 Qara Qoyunlu (Ovelha Negra);1149 Qara Qoyunlu (Ovelha Negra)
Tóquio 139.69 35.69|1125 *Japão (xogunato Ashikaga);1137 *Japão (xogunato Ashikaga);1149 *Japão (xogunato Ashikaga)
Ardabil 48.29 38.25|1125 Qara Qoyunlu (Ovelha Negra);1137 Qara Qoyunlu (Ovelha Negra);1149 Qara Qoyunlu (Ovelha Negra)
Klaipėda 21.13 55.71|1125 Estado da Ordem Teutônica;1137 Estado da Ordem Teutônica;1149 Estado da Ordem Teutônica
Teerã 51.40 35.69|1125 Pérsia central (timúrida Muhammad);1137 Pérsia central (timúrida Muhammad);1149 Pérsia central (timúrida Muhammad)
Hetauda 85.03 27.43|1125 Chefias do Terai central (Nepal);1137 Chefias do Terai central (Nepal);1149 Chefias do Terai central (Nepal)
Saluzzo 7.49 44.65|1125 Marquesado de Sal;1137 Marquesado de Sal;1149 Marquesado de Sal
Shaki 47.17 41.2|1125 Shaki (senhores locais);1137 Shaki (senhores locais);1149 Shaki (senhores locais)
Arzila -6.03 35.46|1125 Sultanato Merínida;1137 Sultanato Merínida;1149 Sultanato Merínida
Gifu 136.76 35.42|1125 *Japão (xogunato Ashikaga);1137 *Japão (xogunato Ashikaga);1149 *Japão (xogunato Ashikaga)
Bharatpur 77.49 27.22|1125 Sultanato de Délhi (dinastia Sayyid);1137 Sultanato de Délhi (dinastia Sayyid);1149 Sultanato de Délhi (dinastia Sayyid)
Delhi 77.21 28.65|1125 Sultanato de Délhi (dinastia Sayyid);1137 Sultanato de Délhi (dinastia Sayyid);1149 Sultanato de Délhi (dinastia Sayyid)
Agra 78.02 27.18|1125 Sultanato de Délhi (dinastia Sayyid);1137 Sultanato de Délhi (dinastia Sayyid);1149 Sultanato de Délhi (dinastia Sayyid)
Bareilly 79.42 28.36|1125 Sultanato de Délhi (dinastia Sayyid);1137 Sultanato de Délhi (dinastia Sayyid);1149 Sultanato de Délhi (dinastia Sayyid)
Rampur 79.03 28.81|1125 Sultanato de Délhi (dinastia Sayyid);1137 Sultanato de Délhi (dinastia Sayyid);1149 Sultanato de Délhi (dinastia Sayyid)
Patiala 76.39 30.34|1125 Punjab (Bahlul Lodi);1137 Punjab (Bahlul Lodi);1149 Punjab (Bahlul Lodi)
Surabaya 112.74 -7.26|1125 Império Majapahit;1137 Império Majapahit;1149 Império Majapahit
Pilsen 13.38 49.75|1125 Reino da Boêmia;1137 Reino da Boêmia;1149 Reino da Boêmia
Salé -6.8 34.04|1125 Sultanato Merínida;1137 Sultanato Merínida;1149 Sultanato Merínida
Tétouan -5.4 35.55|1125 Sultanato Merínida;1137 Sultanato Merínida;1149 Sultanato Merínida
Rabat -6.83 34.0|1125 Sultanato Merínida;1137 Sultanato Merínida;1149 Sultanato Merínida
Mehdia -6.65 34.26|1125 Sultanato Merínida;1137 Sultanato Merínida;1149 Sultanato Merínida
Malang 112.63 -7.98|1125 Império Majapahit;1137 Império Majapahit;1149 Império Majapahit
Surabaia 112.7 -7.3|1125 Império Majapahit;1137 Império Majapahit;1149 Império Majapahit
Kulmbach 11.45 50.11|1125 Margraviato de Brandemburgo-Kulm;1137 Margraviato de Brandemburgo-Kulm;1149 Margraviato de Brandemburgo-Kulm
Kyoto 135.77 35.01|1125 *Japão (xogunato Ashikaga);1137 *Japão (xogunato Ashikaga);1149 *Japão (xogunato Ashikaga)
Yamaguchi 131.47 34.18|1125 *Japão (xogunato Ashikaga);1137 *Japão (xogunato Ashikaga);1149 *Japão (xogunato Ashikaga)
Nagoya 136.9 35.18|1125 *Japão (xogunato Ashikaga);1137 *Japão (xogunato Ashikaga);1149 *Japão (xogunato Ashikaga)
Fukui 136.22 36.06|1125 *Japão (xogunato Ashikaga);1137 *Japão (xogunato Ashikaga);1149 *Japão (xogunato Ashikaga)
Shizuoka 138.38 34.98|1125 *Japão (xogunato Ashikaga);1137 *Japão (xogunato Ashikaga);1149 *Japão (xogunato Ashikaga)
Matsue 133.05 35.47|1125 *Japão (xogunato Ashikaga);1137 *Japão (xogunato Ashikaga);1149 *Japão (xogunato Ashikaga)
Moers 6.63 51.45|1125 Condado de Moers;1137 Condado de Moers;1149 Condado de Moers
Bayreuth 11.58 49.95|1125 Margraviato de Brandemburgo-Kulmbach;1137 Margraviato de Brandemburgo-Kulmbach;1149 Margraviato de Brandemburgo-Kulmbach
Elbląg 19.4 54.15|1125 Estado da Ordem Teutônica;1137 Estado da Ordem Teutônica;1149 Estado da Ordem Teutônica
Tobolsk 68.25 58.2|1125 Canato de Tiumen (Abu'l-Khayr);1137 Canato de Tiumen (Abu'l-Khayr);1149 Canato de Tiumen (Abu'l-Khayr)
Kagoshima 130.56 31.6|1125 *Japão (xogunato Ashikaga);1137 *Japão (xogunato Ashikaga);1149 *Japão (xogunato Ashikaga)
Emden 7.21 53.37|1125 Frísia Oriental (casa Cirksena);1137 Frísia Oriental (casa Cirksena);1149 Frísia Oriental (casa Cirksena)
Inverness -4.25 57.47|1125 Senhorio das Ilhas (MacDonald);1137 Senhorio das Ilhas (MacDonald);1149 Senhorio das Ilhas (MacDonald)
Nha_Trang 109.17 12.25|1125 Champa;1137 Champa;1149 Champa
Chittagong 91.83 22.35|1125 Sultanato de Bengala (dinastia Ilyas Sha;1137 Sultanato de Bengala (dinastia Ilyas Sha;1149 Sultanato de Bengala (dinastia Ilyas Sha
Turku 22.27 60.45|1125 Reino da Suécia (Carlos Knutsson);1137 Reino da Suécia (Carlos Knutsson);1149 Reino da Suécia (Carlos Knutsson)
Helsinque 24.94 60.17|1125 Reino da Suécia (Carlos Knutsson);1137 Reino da Suécia (Carlos Knutsson);1149 Reino da Suécia (Carlos Knutsson)
Savonlinna 28.88 61.87|1125 Reino da Suécia (Carlos Knutsson);1137 Reino da Suécia (Carlos Knutsson);1149 Reino da Suécia (Carlos Knutsson)
Kragujevac 20.92 44.02|1125 Despotado da Sérvia;1137 Despotado da Sérvia;1149 Despotado da Sérvia
Petropavl 69.15 54.0|1125 Canato Uzbeque (Abu'l-Khayr);1137 Canato Uzbeque (Abu'l-Khayr);1149 Canato Uzbeque (Abu'l-Khayr)
Aktobe 57.2 50.28|1125 Canato Uzbeque (Abu'l-Khayr);1137 Canato Uzbeque (Abu'l-Khayr);1149 Canato Uzbeque (Abu'l-Khayr)
Kyzylorda 65.5 44.85|1125 Canato Uzbeque (Abu'l-Khayr);1137 Canato Uzbeque (Abu'l-Khayr);1149 Canato Uzbeque (Abu'l-Khayr)
Baikonur 63.38 45.98|1125 Canato Uzbeque (Abu'l-Khayr);1137 Canato Uzbeque (Abu'l-Khayr);1149 Canato Uzbeque (Abu'l-Khayr)
Istambul 28.98 41.01|1125 Império Bizantino;1137 Império Bizantino;1149 Império Bizantino
Kutaisi 42.7 42.25|1125 Reino da Geórgia;1137 Reino da Geórgia;1149 Reino da Geórgia
Jolo 121.0 6.05|1125 *Reinos e sultanatos locais;1137 *Reinos e sultanatos locais;1149 *Reinos e sultanatos locais
Vyatka 49.66 58.6|1125 Terra de Vya;1137 Terra de Vya;1149 Terra de Vya
Pskov 28.33 57.82|1125 República de Psk;1137 República de Psk;1149 República de Psk
Akkerman 30.35 46.2|1125 Principado da Mol;1137 Principado da Mol;1149 Principado da Mol
Lienz 12.77 46.83|1125 Condado de Gor;1137 Condado de Gor;1149 Condado de Gor
Buda 19.04 47.5|1125 Reino da Hun;1137 Reino da Hun;1149 Reino da Hun
Stuttgart 9.18 48.78|1125 Condado de Wür;1137 Condado de Wür;1149 Condado de Wür
Islay -6.2 55.75|1125 Senhorio das;1137 Senhorio das;1149 Senhorio das
Las Palmas -15.45 28.1|1125 Canárias (gua;1137 Canárias (gua;1149 Canárias (gua
Tenerife -16.55 28.35|1125 Canárias (gua;1137 Canárias (gua;1149 Canárias (gua
Cremona 10.02 45.13|1125 Ducado de Milão (Sfo;1137 Ducado de Milão (Sfo;1149 Ducado de Milão (Sfo
Rovigo 11.79 45.07|1125 Ducado de;1137 Ducado de;1149 Ducado de
Rimini 12.57 44.06|1125 Senhorio de Rim;1137 Senhorio de Rim;1149 Senhorio de Rim
Otranto 18.49 40.15|1125 Reino de Náp;1137 Reino de Náp;1149 Reino de Náp
Lepanto 21.83 38.39|1125 República de Ven;1137 República de Ven;1149 República de Ven
Modon 21.7 36.85|1125 República de Ven;1137 República de Ven;1149 República de Ven
Cefalônia 20.55 38.2|1125 Condado Pal;1137 Condado Pal;1149 Condado Pal
Shkodër 19.51 42.07|1125 República de Ven;1137 República de Ven;1149 República de Ven
Cetinje 18.92 42.39|1125 Principado da Zet;1137 Principado da Zet;1149 Principado da Zet
Jaunpur 82.68 25.75|1125 Sultanato de Jau;1137 Sultanato de Jau;1149 Sultanato de Jau
Bidar 77.52 17.91|1125 Sultanato Bah;1137 Sultanato Bah;1149 Sultanato Bah
Champaner 73.53 22.48|1125 Reino de Cham;1137 Reino de Cham;1149 Reino de Cham
Catmandu 85.32 27.71|1125 Reino Mal;1137 Reino Mal;1149 Reino Mal
Songhai 0.04 16.27|1125 Império Son;1137 Império Son;1149 Império Son
Tenochtitlán -99.13 19.43|1125 Império Ast;1137 Império Ast;1149 Império Ast
Yining 81.3 43.9|1125 Mogulistão;1137 Mogulistão;1149 Mogulistão
Derbent 48.29 42.06|1125 Xirvan;1137 Xirvan;1149 Xirvan
Leeuwarden 5.8 53.2|1125 Frísia (com;1137 Frísia (com;1149 Frísia (com
Cetinje 18.92 42.39|1125 Principado da Zeta;1137 Principado da Zeta;1149 Principado da Zeta
Samarinda 117.1 -0.5|1125 Reino de Kutai;1137 Reino de Kutai;1149 Reino de Kutai
Vladikavkaz 44.68 43.02|1125 Ossétia;1137 Ossétia;1149 Ossétia
Makhachkala 47.4 42.98|1125 Chechênia e Dag;1137 Chechênia e Dag;1149 Chechênia e Dag
Chania 24.02 35.5|1125 República de Veneza;1137 República de Veneza;1149 República de Veneza
Heraklion 25.14 35.33|1125 República de Veneza;1137 República de Veneza;1149 República de Veneza
Marib 45.32 15.46|1125 Tribos árabes;1137 Tribos árabes;1149 Tribos árabes
Voznesensk 31.33 47.57|1125 Campos Selvagens;1137 Campos Selvagens;1149 Campos Selvagens
Artvin 41.82 41.18|1125 Atabegado de Samtskhe;1137 Atabegado de Samtskhe;1149 Atabegado de Samtskhe
Batumi 41.68 41.62|1125 Principado da Gúria;1137 Principado da Gúria;1149 Principado da Gúria
Perm 56.25 58.0|1125 Bashkíria;1137 Bashkíria;1149 Bashkíria
Taghaza -5.0 23.6|1125 Tribos mouras;1137 Tribos mouras;1149 Tribos mouras
Finale 8.34 44.17|1125 Marquesado de Finale;1137 Marquesado de Finale;1149 Marquesado de Finale
Stavropol 42.0 45.05|1125 Grande Horda;1137 Grande Horda;1149 Grande Horda
Bela 66.3 26.23|1125 Chefias brahuis;1137 Chefias brahuis;1149 Chefias brahuis
Messina 15.55 38.19|1125 Coroa de Ara;1137 Coroa de Ara;1149 Coroa de Ara
Trapani 12.55 38.0|1125 Coroa de Ara;1137 Coroa de Ara;1149 Coroa de Ara
Bakhchisarai 33.86 44.75|1125 Canato da Cri;1137 Canato da Cri;1149 Canato da Cri
Budva 18.86 42.3|1125 República de Ven;1137 República de Ven;1149 República de Ven
Pau -0.37 43.3|1125 Béarn;1137 Béarn;1149 Béarn
Saint-Jean-Pied-de-Port -1.24 43.16|1125 Reino de Navarra;1137 Reino de Navarra;1149 Reino de Navarra
Brindisi 17.94 40.63|1125 Reino de Nápoles (dinastia de Aragão);1137 Reino de Nápoles (dinastia de Aragão);1149 Reino de Nápoles (dinastia de Aragão)
Guwahati 91.74 26.14|1125 Reino de Kamata (Khen);1137 Reino de Kamata (Khen);1149 Reino de Kamata (Khen)
Mortara 8.74 45.25|1125 Ducado de Milão (Sforza);1137 Ducado de Milão (Sforza);1149 Ducado de Milão (Sforza)
Alessandria 8.61 44.91|1125 Ducado de Milão (Sforza);1137 Ducado de Milão (Sforza);1149 Ducado de Milão (Sforza)
Novara 8.62 45.45|1125 Ducado de Milão (Sforza);1137 Ducado de Milão (Sforza);1149 Ducado de Milão (Sforza)
Vigevano 8.86 45.32|1125 Ducado de Milão (Sforza);1137 Ducado de Milão (Sforza);1149 Ducado de Milão (Sforza)
Cooch_Behar 89.45 26.32|1125 Reino de Kamata (Khen);1137 Reino de Kamata (Khen);1149 Reino de Kamata (Khen)
Sondrio 9.87 46.17|1125 Ducado de Milão (Sforza);1137 Ducado de Milão (Sforza);1149 Ducado de Milão (Sforza)
Hyderabad 78.47 17.38|1125 Sultanato Bahmânida;1137 Sultanato Bahmânida;1149 Sultanato Bahmânida
Hyderabad_Decão 78.47 17.38|1125 Sultanato Bahmânida;1137 Sultanato Bahmânida;1149 Sultanato Bahmânida
La_Valletta 14.43 35.89|1125 Coroa de Aragão;1137 Coroa de Aragão;1149 Coroa de Aragão
Weimar 11.33 50.98|1125 Landgraviato da Turíngia (Guilherme III);1137 Landgraviato da Turíngia (Guilherme III);1149 Landgraviato da Turíngia (Guilherme III)
Dhaka_Gaur 88.14 25.0|1125 Sultanato de Bengala (dinastia Ilyas Sha;1137 Sultanato de Bengala (dinastia Ilyas Sha;1149 Sultanato de Bengala (dinastia Ilyas Sha
Hooghly 88.39 22.9|1125 Sultanato de Bengala (dinastia Ilyas Sha;1137 Sultanato de Bengala (dinastia Ilyas Sha;1149 Sultanato de Bengala (dinastia Ilyas Sha
Prome 95.22 18.82|1125 Reino de Ava;1137 Reino de Ava;1149 Reino de Ava
Murshidabad 88.27 24.18|1125 Sultanato de Bengala (dinastia Ilyas Sha;1137 Sultanato de Bengala (dinastia Ilyas Sha;1149 Sultanato de Bengala (dinastia Ilyas Sha
Midnapore 87.32 22.42|1125 Sultanato de Bengala (dinastia Ilyas Sha;1137 Sultanato de Bengala (dinastia Ilyas Sha;1149 Sultanato de Bengala (dinastia Ilyas Sha
Altenburg 12.43 50.99|1125 Landgraviato da Turíngia (Guilherme III);1137 Landgraviato da Turíngia (Guilherme III);1149 Landgraviato da Turíngia (Guilherme III)
Gota 10.7 50.95|1125 Landgraviato da Turíngia (Guilherme III);1137 Landgraviato da Turíngia (Guilherme III);1149 Landgraviato da Turíngia (Guilherme III)
Farrukhabad 79.58 27.40|1125 Sultanato de Jaunpur (Sharqi);1137 Sultanato de Jaunpur (Sharqi);1149 Sultanato de Jaunpur (Sharqi)
Lucknow 80.95 26.85|1125 Sultanato de Jaunpur (Sharqi);1137 Sultanato de Jaunpur (Sharqi);1149 Sultanato de Jaunpur (Sharqi)
Varanasi 83.0 25.32|1125 Sultanato de Jaunpur (Sharqi);1137 Sultanato de Jaunpur (Sharqi);1149 Sultanato de Jaunpur (Sharqi)
Dorogobuzh 33.3 54.91|1125 Grão-Ducado da Lituânia;1137 Grão-Ducado da Lituânia;1149 Grão-Ducado da Lituânia
Starodub 32.77 52.59|1125 Grão-Ducado da Lituânia;1137 Grão-Ducado da Lituânia;1149 Grão-Ducado da Lituânia
Baturyn 32.88 51.34|1125 Grão-Ducado da Lituânia;1137 Grão-Ducado da Lituânia;1149 Grão-Ducado da Lituânia
Hlukhiv 33.91 51.68|1125 Grão-Ducado da Lituânia;1137 Grão-Ducado da Lituânia;1149 Grão-Ducado da Lituânia
São_Petersburgo 30.35 59.93|1125 República de Novgorod;1137 República de Novgorod;1149 República de Novgorod
Merano 11.16 46.67|1125 Tirol e Áustria Anterior (Sigismundo);1137 Tirol e Áustria Anterior (Sigismundo);1149 Tirol e Áustria Anterior (Sigismundo)
Ahmadnagar 74.74 19.1|1125 Sultanato Bahmânida;1137 Sultanato Bahmânida;1149 Sultanato Bahmânida
Kuwait 47.98 29.37|1125 Costa do Cuaite (tribos árabes);1137 Costa do Cuaite (tribos árabes);1149 Costa do Cuaite (tribos árabes)
Port_of_Spain -61.51 10.65|1125 Povos indígenas;1137 Povos indígenas;1149 Povos indígenas
Cirebon 108.56 -6.71|1125 Reino da Sunda (Pajajaran);1137 Reino da Sunda (Pajajaran);1149 Reino da Sunda (Pajajaran)
Port-de-Paix -72.83 19.92|1125 Hispaniola (cacicados taínos);1137 Hispaniola (cacicados taínos);1149 Hispaniola (cacicados taínos)
Cap-Haïtien -72.2 19.76|1125 Hispaniola (cacicados taínos);1137 Hispaniola (cacicados taínos);1149 Hispaniola (cacicados taínos)
Porto_Príncipe -72.34 18.54|1125 Hispaniola (cacicados taínos);1137 Hispaniola (cacicados taínos);1149 Hispaniola (cacicados taínos)
Pune 73.86 18.52|1125 Sultanato Bahmânida;1137 Sultanato Bahmânida;1149 Sultanato Bahmânida
Nashik 73.79 20.0|1125 Sultanato Bahmânida;1137 Sultanato Bahmânida;1149 Sultanato Bahmânida
Raigad 73.44 18.23|1125 Sultanato Bahmânida;1137 Sultanato Bahmânida;1149 Sultanato Bahmânida
Porto_Longone 10.4 42.77|1125 Coroa de Aragão;1137 Coroa de Aragão;1149 Coroa de Aragão
Golmud 94.9 36.4|1125 Kokonor (tibetanos e mongóis locais);1137 Kokonor (tibetanos e mongóis locais);1149 Kokonor (tibetanos e mongóis locais)
Lefkada 20.7 38.75|1125 Condado Palatino de Cefalônia e Zacinto ;1137 Condado Palatino de Cefalônia e Zacinto ;1149 Condado Palatino de Cefalônia e Zacinto 
Urga 106.9 47.92|1125 Yuan do Norte (mongóis do norte);1137 Yuan do Norte (mongóis do norte);1149 Yuan do Norte (mongóis do norte)
Madri -3.7 40.42|1125 Coroa de Castela;1137 Coroa de Castela;1149 Coroa de Castela
Lêucade 20.7 38.83|1125 Condado Palatino de Cefalônia e Zacinto ;1137 Condado Palatino de Cefalônia e Zacinto ;1149 Condado Palatino de Cefalônia e Zacinto 
Mahón 4.26 39.88|1125 Coroa de Aragão;1137 Coroa de Aragão;1149 Coroa de Aragão
Orbetello 11.21 42.46|1125 Coroa de Aragão;1137 Coroa de Aragão;1149 Coroa de Aragão
Imotski 17.21 43.45|1125 Reino da Hungria;1137 Reino da Hungria;1149 Reino da Hungria
San_Sebastián -1.98 43.32|1125 Coroa de Castela;1137 Coroa de Castela;1149 Coroa de Castela
Sambalpur 83.97 21.47|1125 Reino de Patna (chauhans);1137 Reino de Patna (chauhans);1149 Reino de Patna (chauhans)
Balangir 83.49 20.72|1125 Reino de Patna (chauhans);1137 Reino de Patna (chauhans);1149 Reino de Patna (chauhans)
Nsawam -0.35 5.81|1125 Acãs de Akwamu (chefias);1137 Acãs de Akwamu (chefias);1149 Acãs de Akwamu (chefias)
Nagpur 79.09 21.15|1125 Chefias gonds de Deogarh;1137 Chefias gonds de Deogarh;1149 Chefias gonds de Deogarh
Katmandu 85.32 27.71|1125 Reino Malla (Yaksha Malla);1137 Reino Malla (Yaksha Malla);1149 Reino Malla (Yaksha Malla)
Kherson 32.61 46.64|1125 Campos Selvagens (estepe);1137 Campos Selvagens (estepe);1149 Campos Selvagens (estepe)
Santo_Domingo -69.9 18.48|1125 Hispaniola (cacicados taínos);1137 Hispaniola (cacicados taínos);1149 Hispaniola (cacicados taínos)
Varsóvia 21.01 52.23|1125 Ducado da Mas;1137 Ducado da Mas;1149 Ducado da Mas
Durazzo 19.46 41.33|1125 República de Ven;1137 República de Ven;1149 República de Ven
Faenza 11.88 44.29|1125 Faenza;1137 Faenza;1149 Faenza
Módena 10.93 44.65|1125 Ducado de;1137 Ducado de;1149 Ducado de
Tournai 3.39 50.61|1125 Reino da França;1137 Reino da França;1149 Reino da França
Groninga 6.57 53.22|1125 Groninga e;1137 Groninga e;1149 Groninga e
Utrecht 5.12 52.09|1125 Principado-Bispado de Utr;1137 Principado-Bispado de Utr;1149 Principado-Bispado de Utr
Basileia 7.59 47.55|1125 Cidade Livre;1137 Cidade Livre;1149 Cidade Livre
Lugano 8.95 46.01|1125 Ducado de Milão;1137 Ducado de Milão;1149 Ducado de Milão
Kufstein 12.17 47.58|1125 Ducado da Baviera-Lan;1137 Ducado da Baviera-Lan;1149 Ducado da Baviera-Lan
Cleves 6.14 51.79|1125 Ducado de Cle;1137 Ducado de Cle;1149 Ducado de Cle
Düsseldorf 6.78 51.23|1125 Ducados de Jülich e;1137 Ducados de Jülich e;1149 Ducados de Jülich e
Marrakech -7.99 31.63|1125 Emirado de Mar;1137 Emirado de Mar;1149 Emirado de Mar
Orã -0.64 35.7|1125 Reino Zia;1137 Reino Zia;1149 Reino Zia
Constantina 6.61 36.36|1125 Reino Haf;1137 Reino Haf;1149 Reino Haf
Meca 39.83 21.42|1125 Xerifado de Meca (vas;1137 Xerifado de Meca (vas;1149 Xerifado de Meca (vas
Maraş 36.93 37.58|1125 Beilhique de Dul;1137 Beilhique de Dul;1149 Beilhique de Dul
Astracã 48.03 46.35|1125 Grande Horda;1137 Grande Horda;1149 Grande Horda
Chanderi 78.14 24.71|1125 Sultanato de Mal;1137 Sultanato de Mal;1149 Sultanato de Mal
Mandu 75.4 22.36|1125 Sultanato de Mal;1137 Sultanato de Mal;1149 Sultanato de Mal
Golconda 78.4 17.38|1125 Sultanato Bah;1137 Sultanato Bah;1149 Sultanato Bah
Sadiya 95.67 27.83|1125 Reino Chu;1137 Reino Chu;1149 Reino Chu
Kalutara 79.96 6.58|1125 Reino de Kotte;1137 Reino de Kotte;1149 Reino de Kotte
Ratnapura 80.4 6.68|1125 Reino de Kotte;1137 Reino de Kotte;1149 Reino de Kotte
Toungoo 96.43 18.94|1125 Reino de Ava;1137 Reino de Ava;1149 Reino de Ava
Pegu 96.48 17.34|1125 Reino de Han;1137 Reino de Han;1149 Reino de Han
Johor Bahru 103.74 1.5|1125 Sultanato de Mal;1137 Sultanato de Mal;1149 Sultanato de Mal
Pasai 97.15 5.1|1125 Reinos do nor;1137 Reinos do nor;1149 Reinos do nor
Muscat 58.55 23.55|1125 Reino de Orm;1137 Reino de Orm;1149 Reino de Orm
Manama 50.55 26.15|1125 Bahrein (Sul;1137 Bahrein (Sul;1149 Bahrein (Sul
Saná 44.2 15.35|1125 Imamato;1137 Imamato;1149 Imamato
Soba 32.68 15.52|1125 Reino de Aló;1137 Reino de Aló;1149 Reino de Aló
Tzintzuntzan -101.58 19.63|1125 Reino Pur;1137 Reino Pur;1149 Reino Pur
Mérida (T'hó) -89.62 20.97|1125 Chakán;1137 Chakán;1149 Chakán
Chichén -88.57 20.68|1125 Cupul;1137 Cupul;1149 Cupul
Chetumal -88.3 18.5|1125 Chetumal;1137 Chetumal;1149 Chetumal
Quito -78.51 -0.22|1125 Império Inca;1137 Império Inca;1149 Império Inca
Lima -77.03 -12.05|1125 Império Inca;1137 Império Inca;1149 Império Inca
Camerino 13.07 43.14|1125 Senhorio de Camerino;1137 Senhorio de Camerino;1149 Senhorio de Camerino
Raigama 80.1 6.7|1125 Reino de Kotte;1137 Reino de Kotte;1149 Reino de Kotte
Cidade_do_México -99.13 19.43|1125 Império Asteca;1137 Império Asteca;1149 Império Asteca
Guatemala -90.73 14.56|1125 América Central (estados maias e outros ;1137 América Central (estados maias e outros ;1149 América Central (estados maias e outros 
Santa_Marta -74.2 11.23|1125 Kogui/Kaggabba;1137 Kogui/Kaggabba;1149 Kogui/Kaggabba
Panamá -79.52 8.98|1125 Povos indígenas;1137 Povos indígenas;1149 Povos indígenas
Taungu 96.43 18.94|1125 Reino de Ava;1137 Reino de Ava;1149 Reino de Ava
Agadir -9.55 30.42|1125 Chefias do Sus;1137 Chefias do Sus;1149 Chefias do Sus
Sana 44.21 15.35|1125 Imamato zaidita do Iêmen;1137 Imamato zaidita do Iêmen;1149 Imamato zaidita do Iêmen
Providência -81.37 13.35|1125 Muíscas e outros povos indígenas;1137 Muíscas e outros povos indígenas;1149 Muíscas e outros povos indígenas
Siak 102.05 0.8|1125 Sultanato de Malaca;1137 Sultanato de Malaca;1149 Sultanato de Malaca
Orenburg 55.1 51.77|1125 Grande Horda Nogai;1137 Grande Horda Nogai;1149 Grande Horda Nogai
Kuala_Selangor 101.28 3.33|1125 Sultanato de Malaca;1137 Sultanato de Malaca;1149 Sultanato de Malaca
Roatán -86.53 16.33|1125 América Central (estados maias e outros ;1137 América Central (estados maias e outros ;1149 América Central (estados maias e outros 
Bejaia 5.07 36.75|1125 Reino Haféssida de Túnis;1137 Reino Haféssida de Túnis;1149 Reino Haféssida de Túnis
Galle 80.22 6.06|1125 Reino de Kotte;1137 Reino de Kotte;1149 Reino de Kotte
Hyderabad-Sind 68.37 25.39|1125 Sind (dinastia Samma);1137 Sind (dinastia Samma);1149 Sind (dinastia Samma)
Ormuz 56.46 27.09|1125 Reino de Ormuz;1137 Reino de Ormuz;1149 Reino de Ormuz
Mossuril 40.6 -14.95|1125 Povos bantos;1137 Povos bantos;1149 Povos bantos
Marraquexe_45 -7.99 31.63|1125 Emirado de Marraquexe (Hintata);1137 Emirado de Marraquexe (Hintata);1149 Emirado de Marraquexe (Hintata)
Sulzbach 11.75 49.5|1125 Ducado da Baviera-Landshut;1137 Ducado da Baviera-Landshut;1149 Ducado da Baviera-Landshut
Elista 44.27 46.31|1125 Grande Horda;1137 Grande Horda;1149 Grande Horda
Mascate 58.55 23.6|1125 Reino de Ormuz;1137 Reino de Ormuz;1149 Reino de Ormuz
Kingston_Jamaica -76.8 18.02|1125 Jamaica (taínos);1137 Jamaica (taínos);1149 Jamaica (taínos)
Skradin 15.93 43.82|1125 Reino da Hungria;1137 Reino da Hungria;1149 Reino da Hungria
Neuburg 11.18 48.73|1125 Ducado da Baviera-Landshut;1137 Ducado da Baviera-Landshut;1149 Ducado da Baviera-Landshut
Cochim 76.26 9.95|1125 Reino de Cochim;1137 Reino de Cochim;1149 Reino de Cochim
Quilon 76.6 8.9|1125 Principados do centro do Kerala (Kayamku;1137 Principados do centro do Kerala (Kayamku;1149 Principados do centro do Kerala (Kayamku
Pungo_Andongo 15.58 -9.67|1125 Povos bantos;1137 Povos bantos;1149 Povos bantos
São_Tomé_de_Meliapor 80.25 13.02|1125 Império de Vijayanagara;1137 Império de Vijayanagara;1149 Império de Vijayanagara
Nojpetén -89.89 16.93|1125 América Central (estados maias e outros ;1137 América Central (estados maias e outros ;1149 América Central (estados maias e outros 
Machilipatnam 81.14 16.19|1125 Reino de Orissa (Gajapati);1137 Reino de Orissa (Gajapati);1149 Reino de Orissa (Gajapati)
Rasht 49.58 37.28|1125 Principados do Cáspio (Gilan e Mazandara;1137 Principados do Cáspio (Gilan e Mazandara;1149 Principados do Cáspio (Gilan e Mazandara
Ouidah 2.09 6.4|1125 Chefias huedás (Savi);1137 Chefias huedás (Savi);1149 Chefias huedás (Savi)
Tiberíades 35.53 32.79|1125 Sultanato Mameluco;1137 Sultanato Mameluco;1149 Sultanato Mameluco
Haifa 34.99 32.82|1125 Sultanato Mameluco;1137 Sultanato Mameluco;1149 Sultanato Mameluco
Girga 31.89 26.34|1125 Sultanato Mameluco;1137 Sultanato Mameluco;1149 Sultanato Mameluco
Mulhouse 7.34 47.75|1125 Cidade Livre Imperial de Mulhouse;1137 Cidade Livre Imperial de Mulhouse;1149 Cidade Livre Imperial de Mulhouse
El_Jadida -8.5 33.25|1125 Emirado de Marraquexe (Hintata);1137 Emirado de Marraquexe (Hintata);1149 Emirado de Marraquexe (Hintata)
Sennar 33.57 13.55|1125 Reino de Alódia (Soba);1137 Reino de Alódia (Soba);1149 Reino de Alódia (Soba)
El_Obeid 30.22 13.18|1125 Reino de Alódia (Soba);1137 Reino de Alódia (Soba);1149 Reino de Alódia (Soba)
Bratislava 17.11 48.15|1125 Reino da Hun;1137 Reino da Hun;1149 Reino da Hun
Bender 29.48 46.83|1125 Principado da Mol;1137 Principado da Mol;1149 Principado da Mol
Náuplia 22.8 37.57|1125 República de Ven;1137 República de Ven;1149 República de Ven
Naxos 25.45 37.07|1125 Ducado de Naxos;1137 Ducado de Naxos;1149 Ducado de Naxos
Florença 11.26 43.77|1125 República de Flo;1137 República de Flo;1149 República de Flo
Casale 8.45 45.13|1125 Marquesado de Mon;1137 Marquesado de Mon;1149 Marquesado de Mon
Mântua 10.79 45.16|1125 Marquesado de Mân;1137 Marquesado de Mân;1149 Marquesado de Mân
Chambéry 5.92 45.57|1125 Ducado de Sab;1137 Ducado de Sab;1149 Ducado de Sab
Lausanne 6.63 46.52|1125 Principado-Bispado de Lau;1137 Principado-Bispado de Lau;1149 Principado-Bispado de Lau
Genebra 6.14 46.2|1125 Principado-Bispado de Gen;1137 Principado-Bispado de Gen;1149 Principado-Bispado de Gen
Nantes -1.55 47.22|1125 Ducado da Bre;1137 Ducado da Bre;1149 Ducado da Bre
Constança 9.18 47.685|1125 Cidade Livre Imperial de Con;1137 Cidade Livre Imperial de Con;1149 Cidade Livre Imperial de Con
Shamakhi 48.64 40.63|1125 Xirvan;1137 Xirvan;1149 Xirvan
Hampi 76.46 15.34|1125 Império de Vij;1137 Império de Vij;1149 Império de Vij
Ava 95.98 21.86|1125 Reino de Ava;1137 Reino de Ava;1149 Reino de Ava
Montevidéu -56.1 -34.7|1125 Charruas;1137 Charruas;1149 Charruas
Corrientes -58.7 -27.6|1125 Charruas;1137 Charruas;1149 Charruas
Salto -57.5 -31.4|1125 Charruas;1137 Charruas;1149 Charruas
Pinerolo 7.33 44.88|1125 Ducado de Saboia;1137 Ducado de Saboia;1149 Ducado de Saboia
Gex 6.06 46.33|1125 Ducado de Saboia;1137 Ducado de Saboia;1149 Ducado de Saboia
Thonon 6.48 46.37|1125 Ducado de Saboia;1137 Ducado de Saboia;1149 Ducado de Saboia
Szigetvár 17.8 46.05|1125 Reino da Hungria;1137 Reino da Hungria;1149 Reino da Hungria
La_Goleta 10.305 36.818|1125 Reino Haféssida de Túnis;1137 Reino Haféssida de Túnis;1149 Reino Haféssida de Túnis
Vilcabamba -73.2 -12.9|1125 Império Inca;1137 Império Inca;1149 Império Inca
Salvador -38.5 -12.97|1125 Povos indígenas;1137 Povos indígenas;1149 Povos indígenas
Bourg 5.23 46.2|1125 Ducado de Saboia;1137 Ducado de Saboia;1149 Ducado de Saboia
Fiľakovo 19.82 48.27|1125 Reino da Hungria;1137 Reino da Hungria;1149 Reino da Hungria
Bourg-en-Bresse 5.23 46.2|1125 Ducado de Saboia;1137 Ducado de Saboia;1149 Ducado de Saboia
Brașov 25.6 45.65|1125 Reino da Hungria;1137 Reino da Hungria;1149 Reino da Hungria
Yangon 96.15 16.8|1125 Reino de Hanthawaddy (Pegu);1137 Reino de Hanthawaddy (Pegu);1149 Reino de Hanthawaddy (Pegu)
Lučenec_Sul 19.66 48.2|1125 Reino da Hungria;1137 Reino da Hungria;1149 Reino da Hungria
Košice 21.26 48.72|1125 Reino da Hungria;1137 Reino da Hungria;1149 Reino da Hungria
Palmares -36.05 -9.17|1125 Povos indígenas;1137 Povos indígenas;1149 Povos indígenas
Jacarta 106.83 -6.18|1125 Reino da Sunda (Pajajaran);1137 Reino da Sunda (Pajajaran);1149 Reino da Sunda (Pajajaran)
Karlsruhe 8.4 49.01|1125 Margraviato de Baden;1137 Margraviato de Baden;1149 Margraviato de Baden
Kassa_Košice 21.26 48.72|1125 Reino da Hungria;1137 Reino da Hungria;1149 Reino da Hungria
Satu_Mare 22.88 47.79|1125 Reino da Hungria;1137 Reino da Hungria;1149 Reino da Hungria
Fenestrelle 7.05 45.04|1125 Ducado de Saboia;1137 Ducado de Saboia;1149 Ducado de Saboia
Lugoj 21.9 45.69|1125 Reino da Hungria;1137 Reino da Hungria;1149 Reino da Hungria
Debrecen 21.63 47.53|1125 Reino da Hungria;1137 Reino da Hungria;1149 Reino da Hungria
Bahawalpur 71.68 29.4|1125 Sultanato de Multan (Langah);1137 Sultanato de Multan (Langah);1149 Sultanato de Multan (Langah)
Serang 106.15 -6.15|1125 Reino da Sunda (Pajajaran);1137 Reino da Sunda (Pajajaran);1149 Reino da Sunda (Pajajaran)
Nagykanizsa 16.99 46.45|1125 Reino da Hungria;1137 Reino da Hungria;1149 Reino da Hungria
Vác 19.13 47.78|1125 Reino da Hungria;1137 Reino da Hungria;1149 Reino da Hungria
Şamaxı 48.64 40.63|1125 Xirvan (xirvanxás);1137 Xirvan (xirvanxás);1149 Xirvan (xirvanxás)
Rastatt 8.2 48.86|1125 Margraviato de Baden;1137 Margraviato de Baden;1149 Margraviato de Baden
Cao_Bằng 106.26 22.67|1125 Đại Việt (dinastia Lê);1137 Đại Việt (dinastia Lê);1149 Đại Việt (dinastia Lê)
Hue 107.59 16.46|1125 Đại Việt (dinastia Lê);1137 Đại Việt (dinastia Lê);1149 Đại Việt (dinastia Lê)
Kinsale -8.52 51.71|1125 Senhorio da Irlanda (Inglaterra);1137 Senhorio da Irlanda (Inglaterra);1149 Senhorio da Irlanda (Inglaterra)
Nijni_Novgorod 44.0 56.33|1125 Grão-Principado de Moscou;1137 Grão-Principado de Moscou;1149 Grão-Principado de Moscou
Budapeste_46 19.04 47.5|1125 Reino da Hungria;1137 Reino da Hungria;1149 Reino da Hungria
Recife -34.93 -8.06|1125 Povos indígenas;1137 Povos indígenas;1149 Povos indígenas
Stralsund 13.08 54.31|1125 Ducado da Pomerânia;1137 Ducado da Pomerânia;1149 Ducado da Pomerânia
Szczecin 14.55 53.43|1125 Ducado da Pomerânia;1137 Ducado da Pomerânia;1149 Ducado da Pomerânia
Kołobrzeg 15.6 54.15|1125 Ducado da Pomerânia;1137 Ducado da Pomerânia;1149 Ducado da Pomerânia
Lębork 17.75 54.54|1125 Ducado da Pomerânia;1137 Ducado da Pomerânia;1149 Ducado da Pomerânia
Gryfino_leste 14.6 53.25|1125 Ducado da Pomerânia;1137 Ducado da Pomerânia;1149 Ducado da Pomerânia
Sedan 4.94 49.7|1125 Senhorio de Sedan;1137 Senhorio de Sedan;1149 Senhorio de Sedan
Limerick -8.6 52.65|1125 Senhorio da Irlanda (Inglaterra);1137 Senhorio da Irlanda (Inglaterra);1149 Senhorio da Irlanda (Inglaterra)
Belize -88.2 17.5|1125 Dzuluinicob (província maia);1137 Dzuluinicob (província maia);1149 Dzuluinicob (província maia)
Budapeste_45 19.04 47.5|1125 Reino da Hungria;1137 Reino da Hungria;1149 Reino da Hungria
Bratislava_45 17.11 48.17|1125 Reino da Hungria;1137 Reino da Hungria;1149 Reino da Hungria
Nagapattinam 79.83 10.77|1125 Império de Vijayanagara;1137 Império de Vijayanagara;1149 Império de Vijayanagara
Philippeville 4.54 50.2|1125 Principado-Bispado de Liège;1137 Principado-Bispado de Liège;1149 Principado-Bispado de Liège
Mariembourg 4.52 50.1|1125 Principado-Bispado de Liège;1137 Principado-Bispado de Liège;1149 Principado-Bispado de Liège
Komárno 18.13 47.76|1125 Reino da Hungria;1137 Reino da Hungria;1149 Reino da Hungria
Mumbai 72.88 19.07|1125 Sultanato de Guzerate;1137 Sultanato de Guzerate;1149 Sultanato de Guzerate
Padang 100.4 -0.93|1125 Reino de Pagaruyung (Minangkabau);1137 Reino de Pagaruyung (Minangkabau);1149 Reino de Pagaruyung (Minangkabau)
Colônia_do_Sacramento -57.75 -34.42|1125 Charruas, chanás e guaranis;1137 Charruas, chanás e guaranis;1149 Charruas, chanás e guaranis
Bratislava_44 17.11 48.15|1125 Reino da Hungria;1137 Reino da Hungria;1149 Reino da Hungria
Neuchâtel 6.93 47.0|1125 Condado de Neuchâtel;1137 Condado de Neuchâtel;1149 Condado de Neuchâtel
Caracas -66.9 10.48|1125 Povos indígenas;1137 Povos indígenas;1149 Povos indígenas
Rosário -60.65 -32.95|1125 Puelmapu (mapuches, ranqueles e tehuelch;1137 Puelmapu (mapuches, ranqueles e tehuelch;1149 Puelmapu (mapuches, ranqueles e tehuelch
Brod 18.0 45.1|1125 Reino da Hungria;1137 Reino da Hungria;1149 Reino da Hungria
Thane 72.97 19.2|1125 Sultanato de Guzerate;1137 Sultanato de Guzerate;1149 Sultanato de Guzerate
Bassein 72.83 19.37|1125 Sultanato de Guzerate;1137 Sultanato de Guzerate;1149 Sultanato de Guzerate
Santo_Ângelo -54.26 -28.3|1125 Charruas, chanás e guaranis;1137 Charruas, chanás e guaranis;1149 Charruas, chanás e guaranis
Rivera -55.55 -30.9|1125 Charruas, chanás e guaranis;1137 Charruas, chanás e guaranis;1149 Charruas, chanás e guaranis
Masoller -55.19 -31.16|1125 Charruas, chanás e guaranis;1137 Charruas, chanás e guaranis;1149 Charruas, chanás e guaranis
Encarnação -55.87 -27.3|1125 Mbya;1137 Mbya;1149 Mbya
Gondar 37.46 12.6|1125 Abissínia;1137 Abissínia;1149 Abissínia
Quelimane 36.89 -17.88|1125 Povos bantos;1137 Povos bantos;1149 Povos bantos
Antananarivo 47.52 -18.91|1125 Chefias merinas;1137 Chefias merinas;1149 Chefias merinas
La_Paz -68.15 -16.5|1125 Império Inca;1137 Império Inca;1149 Império Inca
Cēsis 25.27 57.31|1125 Livônia (Ordem;1137 Livônia (Ordem;1149 Livônia (Ordem
Jelgava 23.72 56.65|1125 Livônia (Ordem;1137 Livônia (Ordem;1149 Livônia (Ordem
Kazan 49.12 55.79|1125 Canato de Caz;1137 Canato de Caz;1149 Canato de Caz
Ufa 55.97 54.74|1125 Bashk;1137 Bashk;1149 Bashk
Dithmarschen_Heide 9.1 54.2|1125 República de Dith;1137 República de Dith;1149 República de Dith
Kassel 9.48 51.31|1125 Landgraviato de Hesse;1137 Landgraviato de Hesse;1149 Landgraviato de Hesse
Jever 7.9 53.57|1125 Senhorio de Jever;1137 Senhorio de Jever;1149 Senhorio de Jever
Metz 6.18 49.12|1125 Bispados de Metz;1137 Bispados de Metz;1149 Bispados de Metz
Montalcino 11.49 43.06|1125 República de Siena;1137 República de Siena;1149 República de Siena
Quios 26.1 38.37|1125 Quios;1137 Quios;1149 Quios
Ulcinj 19.21 41.93|1125 República de Ven;1137 República de Ven;1149 República de Ven
Colombo 79.86 6.93|1125 Reino de Kotte/Ceilão;1137 Reino de Kotte/Ceilão;1149 Reino de Kotte/Ceilão
Kotte 79.9 6.89|1125 Reino de Kotte;1137 Reino de Kotte;1149 Reino de Kotte
Mrauk-U 93.19 20.59|1125 Reino de Mrauk;1137 Reino de Mrauk;1149 Reino de Mrauk
Chiang_Mai 98.98 18.79|1125 Reino de Lan Na;1137 Reino de Lan Na;1149 Reino de Lan Na
Ayutthaya 100.57 14.35|1125 Reino de Ayutthaya (Sião);1137 Reino de Ayutthaya (Sião);1149 Reino de Ayutthaya (Sião)
Vientiane 102.6 17.97|1125 Reino de Lan Xang;1137 Reino de Lan Xang;1149 Reino de Lan Xang
Mombaça 39.60 -3.95|1125 Sultanato de Mom;1137 Sultanato de Mom;1149 Sultanato de Mom
Gao -0.04 16.27|1125 Império Songai;1137 Império Songai;1149 Império Songai
Temuco -72.6 -38.74|1125 Wallmapu;1137 Wallmapu;1149 Wallmapu
Ehrenbreitstein 7.615 50.365|1125 Eleitorado de Tré;1137 Eleitorado de Tré;1149 Eleitorado de Tré
Reval 24.75 59.44|1125 Livônia (Ordem Teutônica);1137 Livônia (Ordem Teutônica);1149 Livônia (Ordem Teutônica)
Põltsamaa 25.97 58.65|1125 Livônia (Ordem Teutônica);1137 Livônia (Ordem Teutônica);1149 Livônia (Ordem Teutônica)
Udaipur 73.71 24.58|1125 Reinos rajputes (Mewar, Marwar, Amber e ;1137 Reinos rajputes (Mewar, Marwar, Amber e ;1149 Reinos rajputes (Mewar, Marwar, Amber e 
Angol -72.7 -37.8|1125 Wallmapu (mapuches independentes);1137 Wallmapu (mapuches independentes);1149 Wallmapu (mapuches independentes)
Pärnu 24.5 58.39|1125 Bispado de Ösel-Wiek;1137 Bispado de Ösel-Wiek;1149 Bispado de Ösel-Wiek
Amboina 128.18 -3.7|1125 Molucas (Ternate, Tidore e outros);1137 Molucas (Ternate, Tidore e outros);1149 Molucas (Ternate, Tidore e outros)
Mergui 98.6 12.44|1125 Reino de Ayutthaya (Sião);1137 Reino de Ayutthaya (Sião);1149 Reino de Ayutthaya (Sião)
Osorno -73.14 -40.57|1125 Wallmapu (mapuches independentes);1137 Wallmapu (mapuches independentes);1149 Wallmapu (mapuches independentes)
Mirandola 11.07 44.89|1125 Condado de Mirandola;1137 Condado de Mirandola;1149 Condado de Mirandola
Savanur 75.33 14.97|1125 Império de Vijayanagara;1137 Império de Vijayanagara;1149 Império de Vijayanagara
Lassa 91.1 29.65|1125 Tibete (Rinpungpa);1137 Tibete (Rinpungpa);1149 Tibete (Rinpungpa)
Gingee 79.42 12.25|1125 Império de Vijayanagara;1137 Império de Vijayanagara;1149 Império de Vijayanagara
Vellore 79.13 12.92|1125 Império de Vijayanagara;1137 Império de Vijayanagara;1149 Império de Vijayanagara
Vinnytsia 28.47 49.23|1125 Grão-Ducado da Lituânia;1137 Grão-Ducado da Lituânia;1149 Grão-Ducado da Lituânia
Kolar 78.13 13.14|1125 Império de Vijayanagara;1137 Império de Vijayanagara;1149 Império de Vijayanagara
Chyhyryn 32.66 49.08|1125 Grão-Ducado da Lituânia;1137 Grão-Ducado da Lituânia;1149 Grão-Ducado da Lituânia
Bratslav 28.94 48.82|1125 Grão-Ducado da Lituânia;1137 Grão-Ducado da Lituânia;1149 Grão-Ducado da Lituânia
Bila_Tserkva 30.11 49.8|1125 Grão-Ducado da Lituânia;1137 Grão-Ducado da Lituânia;1149 Grão-Ducado da Lituânia
Kyiv 30.52 50.45|1125 Grão-Ducado da Lituânia;1137 Grão-Ducado da Lituânia;1149 Grão-Ducado da Lituânia
Poltava 34.55 49.59|1125 Grão-Ducado da Lituânia;1137 Grão-Ducado da Lituânia;1149 Grão-Ducado da Lituânia
Madras 80.27 13.08|1125 Império de Vijayanagara;1137 Império de Vijayanagara;1149 Império de Vijayanagara
Gurramkonda 78.58 13.78|1125 Império de Vijayanagara;1137 Império de Vijayanagara;1149 Império de Vijayanagara
Kadapa 78.82 14.47|1125 Império de Vijayanagara;1137 Império de Vijayanagara;1149 Império de Vijayanagara
Arcot 79.33 12.9|1125 Império de Vijayanagara;1137 Império de Vijayanagara;1149 Império de Vijayanagara
Mangalore 74.86 12.88|1125 Império de Vijayanagara;1137 Império de Vijayanagara;1149 Império de Vijayanagara
Minsk 27.57 53.9|1125 Grão-Ducado da Lituânia;1137 Grão-Ducado da Lituânia;1149 Grão-Ducado da Lituânia
Hofuf 49.58 25.38|1125 Tribos árabes;1137 Tribos árabes;1149 Tribos árabes
Ramanathapuram 78.83 9.37|1125 Império de Vijayanagara;1137 Império de Vijayanagara;1149 Império de Vijayanagara
Nikopol 34.4 47.57|1125 Campos Selvagens (estepe);1137 Campos Selvagens (estepe);1149 Campos Selvagens (estepe)
Surat 72.83 21.2|1125 Sultanato de Guzerate;1137 Sultanato de Guzerate;1149 Sultanato de Guzerate
Bharuch 72.99 21.7|1125 Sultanato de Guzerate;1137 Sultanato de Guzerate;1149 Sultanato de Guzerate
Savannah -81.09 32.08|1125 Chefias mississipianas (Coosa e outras);1137 Chefias mississipianas (Coosa e outras);1149 Chefias mississipianas (Coosa e outras)
Pensacola -87.2 30.42|1125 None;1137 None;1149 None
Rajpipla 73.5 21.87|1125 Sultanato de Guzerate;1137 Sultanato de Guzerate;1149 Sultanato de Guzerate
Jaipur 75.79 26.91|1125 Reinos rajputes (Mewar, Marwar, Amber e ;1137 Reinos rajputes (Mewar, Marwar, Amber e ;1149 Reinos rajputes (Mewar, Marwar, Amber e 
Tiruchirappalli 78.7 10.8|1125 Império de Vijayanagara;1137 Império de Vijayanagara;1149 Império de Vijayanagara
Karikal 79.83 10.92|1125 Império de Vijayanagara;1137 Império de Vijayanagara;1149 Império de Vijayanagara
Mysore 76.64 12.3|1125 Império de Vijayanagara;1137 Império de Vijayanagara;1149 Império de Vijayanagara
Bednur 75.03 13.82|1125 Império de Vijayanagara;1137 Império de Vijayanagara;1149 Império de Vijayanagara
Gorkha 84.63 28.0|1125 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1137 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1149 Reinos Chaubisi (Lamjung, Tanahun, Palpa
Chitradurga 76.4 14.23|1125 Império de Vijayanagara;1137 Império de Vijayanagara;1149 Império de Vijayanagara
Montgomery -86.3 32.38|1125 Chefias mississipianas (Coosa e outras);1137 Chefias mississipianas (Coosa e outras);1149 Chefias mississipianas (Coosa e outras)
Mendoza -68.84 -32.89|1125 Puelmapu (mapuches, ranqueles e tehuelch;1137 Puelmapu (mapuches, ranqueles e tehuelch;1149 Puelmapu (mapuches, ranqueles e tehuelch
Akhaltsikhe 42.98 41.64|1125 Atabegado;1137 Atabegado;1149 Atabegado
Burhanpur 76.23 21.31|1125 Sultanato de Kha;1137 Sultanato de Kha;1149 Sultanato de Kha
Luanda 13.24 -8.84|1125 Reino do Congo;1137 Reino do Congo;1149 Reino do Congo
San_Luis_Potosí -100.98 22.15|1125 Grande Chich;1137 Grande Chich;1149 Grande Chich
Aquisgrano_Rheinberg 6.6 51.55|1125 Eleitorado de Col;1137 Eleitorado de Col;1149 Eleitorado de Col
Göttingen 9.93 51.53|1125 Principado de Cal;1137 Principado de Cal;1149 Principado de Cal
Osterode 10.25 51.73|1125 Principado de Gru;1137 Principado de Gru;1149 Principado de Gru
Rheinberg 6.6 51.55|1125 Eleitorado de Colônia;1137 Eleitorado de Colônia;1149 Eleitorado de Colônia
Hetu_Ala 124.87 41.7|1125 Tribos jurchéns;1137 Tribos jurchéns;1149 Tribos jurchéns
Hanôver 9.73 52.37|1125 Principado de Calenberg-Göttingen;1137 Principado de Calenberg-Göttingen;1149 Principado de Calenberg-Göttingen
Bogor 106.8 -6.6|1125 Reino da Sunda (Pajajaran);1137 Reino da Sunda (Pajajaran);1149 Reino da Sunda (Pajajaran)
Olivença -7.1 38.68|1125 Reino de Portugal;1137 Reino de Portugal;1149 Reino de Portugal
Fort-Dauphin 46.98 -25.0|1125 Povos e chefias de Madagascar;1137 Povos e chefias de Madagascar;1149 Povos e chefias de Madagascar
Santa_Fé -105.94 35.69|1125 Pewa;1137 Pewa;1149 Pewa
Québec -71.21 46.81|1125 Caçadores-coletores da floresta subártic;1137 Caçadores-coletores da floresta subártic;1149 Caçadores-coletores da floresta subártic
Kumasi -1.62 6.69|1125 Estados acãs do interior;1137 Estados acãs do interior;1149 Estados acãs do interior
El_Fasher 25.35 13.63|1125 Reino Tunjur (Darfur);1137 Reino Tunjur (Darfur);1149 Reino Tunjur (Darfur)
Abomei 1.99 7.19|1125 Chefias do planalto de Abomé;1137 Chefias do planalto de Abomé;1149 Chefias do planalto de Abomé
Vercelli 8.42 45.32|1125 Ducado de Sab;1137 Ducado de Sab;1149 Ducado de Sab
Donauwörth 10.78 48.72|1125 Cidade Livre de Don;1137 Cidade Livre de Don;1149 Cidade Livre de Don
Asirgarh 76.29 21.47|1125 Sultanato de Kha;1137 Sultanato de Kha;1149 Sultanato de Kha
Agartala 91.28 23.83|1125 Reino de Trip;1137 Reino de Trip;1149 Reino de Trip
Shigatse 88.88 29.27|1125 Tibete;1137 Tibete;1149 Tibete
Shenyang 123.43 41.8|1125 Dinastia Ming;1137 Dinastia Ming;1149 Dinastia Ming
Tainan 120.2 23.0|1125 Povos indígenas de T/Povos aborígenes;1137 Povos indígenas de T/Povos aborígenes;1149 Povos indígenas de T/Povos aborígenes
Benguela 13.4 -12.58|1125 Povos bantos;1137 Povos bantos;1149 Povos bantos
Arguim -16.45 20.6|1125 Arguim (P;1137 Arguim (P;1149 Arguim (P
Yeniseysk 92.17 58.45|1125 Povos da Sibéria (evenques, iacutos, sam;1137 Povos da Sibéria (evenques, iacutos, sam;1149 Povos da Sibéria (evenques, iacutos, sam
Annapolis_Royal -65.4 44.75|1125 Mi'kma'ki (mi'kmaq);1137 Mi'kma'ki (mi'kmaq);1149 Mi'kma'ki (mi'kmaq)
Port_Royal_Acádia -65.5 44.75|1125 Mi'kma'ki (mi'kmaq);1137 Mi'kma'ki (mi'kmaq);1149 Mi'kma'ki (mi'kmaq)
Port_Royal -65.5 44.75|1125 Mi'kma'ki (mi'kmaq);1137 Mi'kma'ki (mi'kmaq);1149 Mi'kma'ki (mi'kmaq)
Georgetown -58.16 6.81|1125 Povos indígenas;1137 Povos indígenas;1149 Povos indígenas
Fushun 123.92 41.87|1125 Dinastia Ming;1137 Dinastia Ming;1149 Dinastia Ming
Bone 120.25 -4.54|1125 Reino de Bone;1137 Reino de Bone;1149 Reino de Bone
Frankenthal 8.35 49.53|1125 Eleitorado do Pal;1137 Eleitorado do Pal;1149 Eleitorado do Pal
Amberg 11.86 49.44|1125 Eleitorado do Palatinado;1137 Eleitorado do Palatinado;1149 Eleitorado do Palatinado
Mogúncia 8.27 50.0|1125 Eleitorado de Mog;1137 Eleitorado de Mog;1149 Eleitorado de Mog
Würzburg 9.93 49.79|1125 Principado-Bispado de W;1137 Principado-Bispado de W;1149 Principado-Bispado de W
Magdeburgo 11.63 52.13|1125 Arcebispado de Mag;1137 Arcebispado de Mag;1149 Arcebispado de Mag
Wismar 11.46 53.89|1125 Ducado de Meck;1137 Ducado de Meck;1149 Ducado de Meck
Güstrow 12.18 53.8|1125 Ducado de Meck;1137 Ducado de Meck;1149 Ducado de Meck
Bremervörde 9.14 53.48|1125 Príncipe-Arc;1137 Príncipe-Arc;1149 Príncipe-Arc
Aarhus 10.15 56.16|1125 Dinamarca-N;1137 Dinamarca-N;1149 Dinamarca-N
Tsaparang 79.67 31.48|1125 Reino de Guge;1137 Reino de Guge;1149 Reino de Guge
Kaiyuan 124.04 42.54|1125 Dinastia Ming;1137 Dinastia Ming;1149 Dinastia Ming
Jinzhou 121.13 41.1|1125 Dinastia Ming;1137 Dinastia Ming;1149 Dinastia Ming
Keelung 121.74 25.13|1125 Povos indígenas de T/Povos aborígenes;1137 Povos indígenas de T/Povos aborígenes;1149 Povos indígenas de T/Povos aborígenes
Ilha_de_Moçambique 40.72 -15.03|1125 *;1137 *;1149 *
Plymouth_MA -70.67 41.96|1125 Povos algonquinos do litoral (powhatans,;1137 Povos algonquinos do litoral (powhatans,;1149 Povos algonquinos do litoral (powhatans,
Boston -71.06 42.36|1125 Povos algonquinos do litoral (powhatans,;1137 Povos algonquinos do litoral (powhatans,;1149 Povos algonquinos do litoral (powhatans,
Nova_Amsterdã -73.98 40.75|1125 Lenapes;1137 Lenapes;1149 Lenapes
Yakutsk 129.73 62.03|1125 Povos da Sibéria (evenques, iacutos, sam;1137 Povos da Sibéria (evenques, iacutos, sam;1149 Povos da Sibéria (evenques, iacutos, sam
Landau 8.12 49.2|1125 Cidade Livre de Land;1137 Cidade Livre de Land;1149 Cidade Livre de Land
Quilengues 14.08 -14.08|1125 Povos bantos;1137 Povos bantos;1149 Povos bantos
Caconda 15.06 -13.74|1125 Povos bantos;1137 Povos bantos;1149 Povos bantos
Colmar 7.36 48.08|1125 Alsácia (bispado de Estrasburgo, Décapol;1137 Alsácia (bispado de Estrasburgo, Décapol;1149 Alsácia (bispado de Estrasburgo, Décapol
Philippsburg 8.45 49.23|1125 Principado-Bispado de Esp;1137 Principado-Bispado de Esp;1149 Principado-Bispado de Esp
Tobago -60.7 11.23|1125 Tobago (caribes);1137 Tobago (caribes);1149 Tobago (caribes)
Erfurt 11.03 50.98|1125 Cidade de E;1137 Cidade de E;1149 Cidade de E
Mannheim 8.47 49.49|1125 Eleitorado do Palatinado;1137 Eleitorado do Palatinado;1149 Eleitorado do Palatinado
Saarbrücken 7.0 49.24|1125 Condados de Nassau;1137 Condados de Nassau;1149 Condados de Nassau
Nova_York -73.95 40.72|1125 Lenapes;1137 Lenapes;1149 Lenapes
Braunau 13.04 48.26|1125 Ducado da Baviera;1137 Ducado da Baviera;1149 Ducado da Baviera
Montreal_ -73.6 45.5|1125 Caçadores-coletores da floresta subártic;1137 Caçadores-coletores da floresta subártic;1149 Caçadores-coletores da floresta subártic
Frankfurt 8.68 50.11|1125 Cidade Livre;1137 Cidade Livre;1149 Cidade Livre
Urumqi 87.6 43.8|1125 Oirates (dörbetes, torgutes, khoshut e z;1137 Oirates (dörbetes, torgutes, khoshut e z;1149 Oirates (dörbetes, torgutes, khoshut e z
Montreal -73.57 45.5|1125 Caçadores-coletores da floresta subártic;1137 Caçadores-coletores da floresta subártic;1149 Caçadores-coletores da floresta subártic
Pointe-à-Pitre -61.53 16.24|1125 Caribes;1137 Caribes;1149 Caribes
Kinmen 118.37 24.45|1125 Dinastia Ming;1137 Dinastia Ming;1149 Dinastia Ming
Hong_Kong 114.15 22.35|1125 Dinastia Ming;1137 Dinastia Ming;1149 Dinastia Ming
Palembang 104.75 -2.98|1125 Reino de Palembang;1137 Reino de Palembang;1149 Reino de Palembang
Guastalla 10.65 44.92|1125 Condado de Gua;1137 Condado de Gua;1149 Condado de Gua
Halberstadt 11.05 51.9|1125 Principado-Bispado de Halb;1137 Principado-Bispado de Halb;1149 Principado-Bispado de Halb
Dege 98.58 31.81|1125 Kham;1137 Kham;1149 Kham
Guiyang 106.7 26.6|1125 Dinastia Ming;1137 Dinastia Ming;1149 Dinastia Ming
Guilin 110.28 25.28|1125 Dinastia Ming;1137 Dinastia Ming;1149 Dinastia Ming
Zhoushan 122.1 30.05|1125 Dinastia Ming;1137 Dinastia Ming;1149 Dinastia Ming
Xiamen_45 118.1 24.5|1125 Dinastia Ming;1137 Dinastia Ming;1149 Dinastia Ming
Santa_Cruz_45 -64.75 17.73|1125 None;1137 None;1149 None
Xiamen 118.1 24.47|1125 Dinastia Ming;1137 Dinastia Ming;1149 Dinastia Ming
Santa_Cruz -64.75 17.73|1125 None;1137 None;1149 None
Bremen_Stade 9.47 53.6|1125 Príncipe-Arcebispado d;1137 Príncipe-Arcebispado d;1149 Príncipe-Arcebispado d
Nizhnekolymsk 160.9 68.5|1125 Povos da Sibéria (even;1137 Povos da Sibéria (even;1149 Povos da Sibéria (even
Castries -60.99 14.01|1125 Caribes;1137 Caribes;1149 Caribes
Richmond -77.44 37.54|1125 Povos algonquinos do l;1137 Povos algonquinos do l;1149 Povos algonquinos do l
Aberdeen -2.15 57.15|1125 Reino da Esc;1137 Reino da Esc;1149 Reino da Esc
Orange 4.81 44.14|1125 Principado de Or;1137 Principado de Or;1149 Principado de Or
Copenhague_45 12.53 55.67|1125 Dinamarca-N;1137 Dinamarca-N;1149 Dinamarca-N
Trondheim 10.4 63.4|1125 Dinamarca-N;1137 Dinamarca-N;1149 Dinamarca-N
Chita 113.5 52.05|1125 Transba;1137 Transba;1149 Transba
Ha_Tinh 105.88 18.34|1125 Đại Việt (d;1137 Đại Việt (d;1149 Đại Việt (d
Cidade_do_Cabo 18.45 -33.95|1125 Povos cois;1137 Povos cois;1149 Povos cois
Paramaribo -55.2 5.82|1125 Povos da Gui;1137 Povos da Gui;1149 Povos da Gui
Erie_PA -80.08 42.1|1125 Eries;1137 Eries;1149 Eries
Nerchinsk 116.55 51.98|1125 Transbai;1137 Transbai;1149 Transbai
Caiena -52.33 4.92|1125 Povos da Gui;1137 Povos da Gui;1149 Povos da Gui
Saint-Louis -16.5 16.03|1125 Povos e che;1137 Povos e che;1149 Povos e che
Dinant 4.92 50.255|1125 Principado-Bispado de L;1137 Principado-Bispado de L;1149 Principado-Bispado de L
Estrasburgo 7.75 48.58|1125 Cidade Livre;1137 Cidade Livre;1149 Cidade Livre
Zweibrücken 7.36 49.25|1125 Ducado do Pal;1137 Ducado do Pal;1149 Ducado do Pal
Halle 11.97 51.48|1125 Arcebispado;1137 Arcebispado;1149 Arcebispado
Brunsvique 10.52 52.27|1125 Cidade de B;1137 Cidade de B;1149 Cidade de B
Oldenburg 8.21 53.14|1125 Condado de Old;1137 Condado de Old;1149 Condado de Old
Khotyn 26.49 48.51|1125 Principado da Mol;1137 Principado da Mol;1149 Principado da Mol
Hualien 121.55 23.98|1125 Povos indígenas de T;1137 Povos indígenas de T;1149 Povos indígenas de T
Guam 144.79 13.45|1125 Guam (c;1137 Guam (c;1149 Guam (c
Filadélfia -75.17 39.98|1125 Lenapes;1137 Lenapes;1149 Lenapes
Cafayate -65.98 -26.07|1125 Vales;1137 Vales;1149 Vales
Ayawaso -0.28 5.68|1125 Reino de Acra;1137 Reino de Acra;1149 Reino de Acra
Bulawayo 28.58 -20.15|1125 Reino de Butua;1137 Reino de Butua;1149 Reino de Butua
Dubrovnik 18.1 42.65|1125 República de Rag;1137 República de Rag;1149 República de Rag
Iași 27.59 47.16|1125 Principado da Mol;1137 Principado da Mol;1149 Principado da Mol
Abakan 91.4 53.7|1125 Quirguizes;1137 Quirguizes;1149 Quirguizes
Saigon 106.7 10.78|1125 Reino do Camb;1137 Reino do Camb;1149 Reino do Camb
Havana -82.38 23.13|1125 Cuba/Capitania;1137 Cuba/Capitania;1149 Cuba/Capitania
Hotin 26.49 48.51|1125 Principado da Moldávia;1137 Principado da Moldávia;1149 Principado da Moldávia
Petropavlovsk-Kamchatski 158.65 53.02|1125 Itelmenes;1137 Itelmenes;1149 Itelmenes
Bencoolen 102.26 -3.8|1125 Sumatra;1137 Sumatra;1149 Sumatra
Lexington -84.5 38.04|1125 Vale do Ohio;1137 Vale do Ohio;1149 Vale do Ohio
Columbus -83.0 39.96|1125 Vale do Ohio;1137 Vale do Ohio;1149 Vale do Ohio
Barcelonnette 6.65 44.39|1125 Ducado de Sab;1137 Ducado de Sab;1149 Ducado de Sab
Liège 5.57 50.64|1125 Principado-Bispado de Liège;1137 Principado-Bispado de Liège;1149 Principado-Bispado de Liège
Celle 10.08 52.62|1125 Principado de Lun;1137 Principado de Lun;1149 Principado de Lun
Quedlinburg 11.15 51.79|1125 Estados men;1137 Estados men;1149 Estados men
Nordhausen 10.79 51.5|1125 Estados men;1137 Estados men;1149 Estados men
Paramushir 155.8 50.35|1125 Ainus;1137 Ainus;1149 Ainus
Simushir 152.0 47.0|1125 Ainus;1137 Ainus;1149 Ainus
Kunashir 145.9 44.15|1125 Ainus;1137 Ainus;1149 Ainus
Kythira 23.0 36.2|1125 República de Ven;1137 República de Ven;1149 República de Ven
Nassau -77.35 25.06|1125 Bahamas;1137 Bahamas;1149 Bahamas
Ha_Tien 104.49 10.38|1125 Reino do Cam;1137 Reino do Cam;1149 Reino do Cam
Champasak 105.87 14.89|1125 Reino de Lan;1137 Reino de Lan;1149 Reino de Lan
Anadyr 177.0 64.8|1125 Chukotka;1137 Chukotka;1149 Chukotka
Barnaul 83.77 53.35|1125 Altai;1137 Altai;1149 Altai
Iqaluit -68.52 63.75|1125 Inuítes;1137 Inuítes;1149 Inuítes
Kuujjuaq -68.4 58.1|1125 Innus;1137 Innus;1149 Innus
Hanau 8.92 50.13|1125 Condado de Han;1137 Condado de Han;1149 Condado de Han
Craiova 23.8 44.32|1125 Principado da Val;1137 Principado da Val;1149 Principado da Val
Trivandrum 76.94 8.52|1125 Reino de Ven;1137 Reino de Ven;1149 Reino de Ven
Bhawanipatna 83.16 19.91|1125 Reino de Kal;1137 Reino de Kal;1149 Reino de Kal
Vĩnh_Long 105.97 10.25|1125 Reino do Cam;1137 Reino do Cam;1149 Reino do Cam
Cần_Thơ 105.78 10.04|1125 Reino do Cam;1137 Reino do Cam;1149 Reino do Cam
Allada 2.15 6.66|1125 Reino de All;1137 Reino de All;1149 Reino de All
Labé -12.28 11.32|1125 Povos;1137 Povos;1149 Povos
Riad 46.72 24.63|1125 Tribos;1137 Tribos;1149 Tribos
Natchez -91.4 31.56|1125 Natchez;1137 Natchez;1149 Natchez
Vila_Boa_de_Goiás -50.14 -15.93|1125 Povos;1137 Povos;1149 Povos
Nuuk -51.74 64.18|1125 Groenlândia (in;1137 Groenlândia (in;1149 Groenlândia (in
Swellendam 20.44 -34.02|1125 Povos coi;1137 Povos coi;1149 Povos coi
Bakhchysarai 33.86 44.75|1125 Canato da Crim;1137 Canato da Crim;1149 Canato da Crim
Kottayam 76.52 9.59|1125 Principados do c;1137 Principados do c;1149 Principados do c
Ras_al-Khaimah 55.96 25.78|1125 Xeicados;1137 Xeicados;1149 Xeicados
Kyebi -0.55 6.17|1125 Estados ak;1137 Estados ak;1149 Estados ak
Rio_Grande -52.1 -32.03|1125 Povos/Charrua/Minuano;1137 Povos/Charrua/Minuano;1149 Povos/Charrua/Minuano
Nioro -9.59 15.23|1125 Povos/Tribos;1137 Povos/Tribos;1149 Povos/Tribos
Porto_Alegre -51.23 -30.03|1125 Povos;1137 Povos;1149 Povos
Syracuse -76.15 43.05|1125 Confederação Haud;1137 Confederação Haud;1149 Confederação Haud
Echota -84.2 35.5|1125 Nação Cher;1137 Nação Cher;1149 Nação Cher
Victoria_SC 55.45 -4.62|1125 */-;1137 */-;1149 */-
Port_Stanley -59.79 -51.52|1125 */-/Ilhas Mal;1137 */-/Ilhas Mal;1149 */-/Ilhas Mal
Veneza 12.33 45.44|1125 República de Ven;1137 República de Ven;1149 República de Ven
Roma 12.48 41.89|1125 Estados Papais;1137 Estados Papais;1149 Estados Papais
Salzburgo 13.04 47.8|1125 Principado-Arce;1137 Principado-Arce;1149 Principado-Arce
Nuremberg 11.08 49.45|1125 Cidade Livre Imperial de Nur;1137 Cidade Livre Imperial de Nur;1149 Cidade Livre Imperial de Nur
Hamburgo 10.0 53.55|1125 Cidade Livre;1137 Cidade Livre;1149 Cidade Livre
Melitopol 35.37 46.85|1125 Canato da Cri;1137 Canato da Cri;1149 Canato da Cri
Leh 77.58 34.16|1125 Reino de Lad;1137 Reino de Lad;1149 Reino de Lad
Bhuj 69.67 23.25|1125 Reino de Kut;1137 Reino de Kut;1149 Reino de Kut
Ranchi 85.33 23.36|1125 Chefias;1137 Chefias;1149 Chefias
Jabalpur 79.95 23.17|1125 Reino de Gar;1137 Reino de Gar;1149 Reino de Gar
Jagdalpur 82.02 19.08|1125 Reino de Bas;1137 Reino de Bas;1149 Reino de Bas
Jumla 82.18 29.27|1125 Reinos Bai;1137 Reinos Bai;1149 Reinos Bai
Almora 79.66 29.6|1125 Reino de Kum;1137 Reino de Kum;1149 Reino de Kum
Imphal 93.94 24.81|1125 Reino de Man;1137 Reino de Man;1149 Reino de Man
Bangcoc 100.5 13.75|1125 Reino de Ayu;1137 Reino de Ayu;1149 Reino de Ayu
Patani 101.27 6.87|1125 Reino de Ayu/Sultanato de Pat;1137 Reino de Ayu/Sultanato de Pat;1149 Reino de Ayu/Sultanato de Pat
Phnom_Penh 104.92 11.56|1125 Reino do Cam;1137 Reino do Cam;1149 Reino do Cam
Penang 100.33 5.41|1125 Kedah;1137 Kedah;1149 Kedah
Banyuwangi 114.37 -8.22|1125 Reino de Bla;1137 Reino de Bla;1149 Reino de Bla
Naha 127.68 26.21|1125 Reino de Ry/Reino das Ry/Ryukyu;1137 Reino de Ry/Reino das Ry/Ryukyu;1149 Reino de Ry/Reino das Ry/Ryukyu
Murzuq 13.92 25.92|1125 Fezzan;1137 Fezzan;1149 Fezzan
Kilwa 39.51 -8.96|1125 Sultanato de Kil;1137 Sultanato de Kil;1149 Sultanato de Kil
Oió 3.93 7.85|1125 Império de Oió;1137 Império de Oió;1149 Império de Oió
Kano 8.52 12.0|1125 Estados hau;1137 Estados hau;1149 Estados hau
Graaff-Reinet 24.53 -32.25|1125 Povos/Khoi/San;1137 Povos/Khoi/San;1149 Povos/Khoi/San
Chattanooga -85.31 35.05|1125 Reserva/Nação Che;1137 Reserva/Nação Che;1149 Reserva/Nação Che
San_Francisco -122.42 37.77|1125 */-;1137 */-;1149 */-
San_Diego -117.16 32.72|1125 */-;1137 */-;1149 */-
Kingston -76.79 17.97|1125 Jamaica/Índias Ocid;1137 Jamaica/Índias Ocid;1149 Jamaica/Índias Ocid
Sydney 151.21 -33.87|1125 Povos;1137 Povos;1149 Povos
Alice_Springs 133.88 -23.7|1125 Arrernte;1137 Arrernte;1149 Arrernte
Auckland 174.76 -36.85|1125 Nova Zel;1137 Nova Zel;1149 Nova Zel
Honolulu -157.86 21.31|1125 Reino/Reinos/Ilhas Hav;1137 Reino/Reinos/Ilhas Hav;1149 Reino/Reinos/Ilhas Hav
Papeete -149.57 -17.54|1125 Taiti/Reino/Povos;1137 Taiti/Reino/Povos;1149 Taiti/Reino/Povos'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in re.split(r';(?! )',r):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q in('-','*None') if x in('*','-') else q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
