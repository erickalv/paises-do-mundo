"""Prova do bloco 1025-1049: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades71.py [b71-formas.json]"""
import json,re,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b71-formas.json')); S=[s for s in S if s['y0']<=1885]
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
T='''Paris 2.35 48.86|1025 Reino da Fra;1049 Reino da Fra
Rouen 1.1 49.44|1025 Ducado da Normandia (Ricardo II);1026 Ducado da Normandia (Ricardo III);1027 Ducado da Normandia (Rob;1035 Ducado da Normandia (Gui
Le_Mans .2 48.0|1025 Condado do Maine (Her;1049 Condado do Maine (Hug
Angers -.55 47.47|1039 Condado de Anjou (Fulco III;1040 Condado de Anjou (Godofredo M
Tours .69 47.39|1043 Condado de Blois;1044 Condado de Anjou (God
Poitiers .34 46.58|1029 Ducado da Aquitânia (Guilherme V);1030 Ducado da Aquitânia (Guilherme VI);1038 Ducado da Aquitânia (Odo;1039 Ducado da Aquitânia (Guilherme VII
Bordeaux -.58 44.84|1031 Ducado da Gasconha (San;1032 Ducado da Gasconha (Odo
Bruges 3.22 51.21|1034 Condado de Flandres (Balduíno IV);1035 Condado de Flandres (Balduíno V)
Rennes -1.68 48.11|1039 Ducado da Bretanha (Ala;1040 Ducado da Bretanha (Con
Toulouse 1.44 43.6|1036 Condado de Toulouse (Gui;1037 Condado de Toulouse (Pons
Dijon 5.04 47.32|1031 Ducado da Borgonha (Hen;1032 Ducado da Borgonha (Rob
Besançon 6.02 47.24|1025 Franco-Condado (Otã;1026 Franco-Condado (Rei
Lausanne 6.63 46.52|1025 Principado-Bispado de Lau
Londres -.12 51.5|1034 Reino da Inglaterra (Can;1035 Reino da Inglaterra (Haro;1040 Reino da Inglaterra (Hard;1042 Reino da Inglaterra (Edu
Edimburgo -3.19 55.95|1025 Reino da Esc;1049 Reino da Esc
Dublin -6.3 53.35|1025 Reino de Dub;1049 Reino de Dub
Caernarfon -4.27 53.14|1038 Gwynedd e Powys (Iago;1039 Gwynedd e Powys (Gru
Carmarthen -4.31 51.86|1032 Deheubarth e Powys (Rhy;1033 Deheubarth (Hywel;1044 Deheubarth (Gruffydd ap Ll;1047 Deheubarth (Gruffydd ap Rhy
Munique 11.58 48.14|1025 Ducado da Baviera (Henrique V);1026 Ducado da Baviera (rei;1027 Ducado da Baviera (Henrique VI,;1042 Ducado da Baviera (Henrique VII;1047 Ducado da Baviera (imp;1049 Ducado da Baviera (Conrado I)
Viena 16.37 48.21|1049 Marca da Áustria (Ada
Graz 15.44 47.07|1034 Marca da Estíria (Ada;1035 Marca da Estíria (Arn
Meissen 13.47 51.16|1037 Marca de Meissen (Her;1038 Marca de Meissen (Eca;1046 Marca de Meissen (Gui
Schwerin 11.41 53.63|1027 Obotritas (Udo;1028 Obotritas (Rat;1043 Obotritas (Got
Praga 14.42 50.09|1025 Ducado da Boê;1049 Ducado da Boê
Brno 16.61 49.2|1025 Ducado da Boê;1049 Ducado da Boê
Cracóvia 19.94 50.06|1030 Reino da Polônia (Mie;1031 Polônia (Bez;1032 Polônia (div;1033 Polônia (Mie;1034 Polônia (cri;1039 Polônia (Cas
Wrocław 17.03 51.11|1037 Polônia (cri;1038 Ducado da Boê;1049 Ducado da Boê
Płock 19.7 52.55|1037 Polônia (cri;1038 Mazóvia (Mie;1046 Mazóvia (Mie;1047 Polônia (Cas
Przemyśl 22.77 49.78|1030 Reino da Polônia (Mie;1031 Rus de Kiev
Budapeste 19.05 47.5|1025 Reino da Hun;1049 Reino da Hun
Kiev 30.52 50.45|1025 Rus de Kiev (Yar;1049 Rus de Kiev (Yar
Chernihiv 31.29 51.49|1025 Principado de Chernigov (Mst;1035 Principado de Chernigov (Mst;1036 Rus de Kiev (Yar
Novgorod 31.28 58.52|1025 Rus de Kiev (Yar;1049 Rus de Kiev (Yar
Tartu 26.72 58.38|1029 Eston;1030 Rus de Kiev (Yar
Polotsk 28.79 55.49|1025 Principado de Pol;1049 Principado de Pol
Palermo 13.36 38.12|1043 Emirado da Sic;1044 Palermo
Messina 15.55 38.19|1037 Emirado da Sic;1038 Império Biz;1041 Império Biz;1042 Emirado da Sic
Siracusa 15.29 37.07|1039 Emirado da Sic;1040 Império Biz;1041 Emirado da Sic
Bari 16.87 41.12|1025 Império Biz;1049 Império Biz
Melfi 15.65 41.0|1040 Império Biz;1041 Normandos de Mel;1042 Condado da Apúlia (Gui;1046 Condado da Apúlia (Dro
Salerno 14.77 40.68|1026 Principado de Salerno (Guaimar III);1027 Principado de Salerno (Guaimar IV
Cápua 14.21 41.11|1025 Principado de Cápua (Pandolfo V);1026 Principado de Cápua (Pandolfo IV);1038 Principado de Cápua (Gua;1047 Principado de Cápua
Amalfi 14.6 40.63|1038 Ducado de Ama;1039 Principado de Salerno (Gua
Florença 11.25 43.77|1026 Marca da Toscana (Rai;1027 Toscana e Canossa (Bon
Mântua 10.79 45.16|1026 Terras dos Canossa;1027 Toscana e Canossa (Bon
Leão -5.57 42.6|1027 Reino de Leão (Afo;1033 Reino de Leão (Ber;1034 Leão (tom;1035 Reino de Leão (Ber;1037 Leão e Castela (Fer
Burgos -3.7 42.34|1028 Condado de Castela (Gar;1029 Castela (Fer;1035 Condado de Castela (Fer;1037 Leão e Castela (Fer
Santiago -8.54 42.88|1027 Reino de Leão (Afo;1036 Reino de Leão (Ber;1037 Leão e Castela (Fer
Pamplona -1.64 42.81|1034 Reino de Pamplona (San;1035 Reino de Pamplona (Gar
Jaca -.55 42.57|1034 Reino de Pamplona (San;1035 Reino de Aragão (Ram
Aínsa .14 42.42|1034 Reino de Pamplona (San;1035 Sobrarbe;1042 Sobrarbe;1043 Reino de Aragão (Ram
Barcelona 2.17 41.39|1025 Condado de Bar;1049 Condado de Bar
Córdova -4.78 37.88|1030 Califado de Cór;1031 Taifa de Cór
Toledo -4.02 39.86|1042 Taifa de Toledo;1043 Taifa de Toledo (al
Sevilha -5.98 37.39|1041 Taifa de Sevilha (Abu;1042 Taifa de Sevilha (al-Mu'ta
Almería -2.46 36.84|1027 Taifa de Almería (Kha;1028 Taifa de Almería (Zuh;1038 Taifa de Val
Saragoça -.88 41.65|1038 Taifa de Saragoça (tuj;1039 Taifa de Saragoça (Ban
Mértola -7.66 37.64|1033 Taifa de Mér;1043 Taifa de Mér;1044 Taifa de Sev
Cairuão 10.1 35.68|1025 Reino Zir;1049 Reino Zir
Nin 15.18 44.24|1029 Reino da Croácia (Kre;1030 Reino da Croácia (Est
Skopje 21.43 42.0|1039 Império Biz;1040 Bulgária (rev;1041 Império Biz
Belgrado 20.46 44.82|1039 Império Biz;1040 Bulgária (rev;1041 Império Biz
Atenas 23.73 37.98|1025 Império Biz;1049 Império Biz
Konya 32.48 37.87|1025 Império Biz;1049 Império Biz
Antioquia 36.16 36.2|1025 Império Biz;1049 Império Biz
Edessa 38.79 37.16|1030 Harã e Ede;1031 Império Biz
Ani 43.57 40.51|1044 Reino da Armênia;1045 Império Biz
Tbilisi 44.8 41.7|1025 Emirado de Tbi;1049 Emirado de Tbi
Alepo 37.16 36.2|1025 Alepo (mir;1037 Alepo (mir;1038 Alepo (fat;1041 Alepo (fat;1042 Alepo (mir
Damasco 36.3 33.51|1025 Califado Fat;1049 Califado Fat
Cairo 31.24 30.05|1025 Califado Fat;1049 Califado Fat
Bagdá 44.37 33.31|1025 Emirado Búyida do I;1043 Emirado Búyida do I;1044 Emirado Búyida (Abu;1048 Emirado Búyida (al
Shiraz 52.53 29.61|1043 Fars e Cuz;1044 Emirado Búyida (Abu
Kerman 57.08 30.28|1027 Kerman (bú;1028 Fars e Cuz
Ray 51.43 35.6|1028 Ray (bú;1029 Império Gaz
Isfahan 51.67 32.65|1046 Isfahan e Ham;1047 Isfahan e Yaz
Merv 61.83 37.6|1037 Império Gaz;1040 Khorasan (Cha
Nishapur 58.8 36.21|1037 Império Gaz;1040 Império Selj
Urgench 59.15 42.33|1033 Corásmia (Alt;1034 Corásmia (Har;1041 Corásmia (Sha;1043 Império Selj
Samarcanda 66.97 39.65|1033 Transoxiana (Ali;1034 Transoxiana (fil;1040 Transoxiana (Bör
Kashgar 75.99 39.47|1025 Canato Car;1041 Canato Caracânida;1042 Canato Caracânida Ori
Ghazni 68.42 33.55|1025 Império Gaz;1049 Império Gaz
Lahore 74.34 31.56|1025 Império Gaz;1049 Império Gaz
Mansura 68.78 25.88|1025 Mansura
Kannauj 79.92 27.06|1025 Reino Gur
Kalyani 77.0 17.87|1025 Império Chaluk;1049 Império Chaluk
Thanjavur 79.13 10.79|1025 Império Cho;1049 Império Cho
Anuradhapura 80.4 8.33|1025 Império Cho;1049 Império Cho
Pagan 94.86 21.17|1025 Reino de Pag;1049 Reino de Pag
Angkor 103.87 13.41|1025 Império Khm;1049 Império Khm
Hanói 105.85 21.03|1025 Đại Việt (dinastia Lý;1049 Đại Việt (dinastia Lý
Kaifeng 114.35 34.8|1025 Dinastia Song;1049 Dinastia Song
Dunhuang 94.66 40.14|1035 Circuito de Gui;1036 Xia
Zhangye 100.45 38.93|1027 Reino Uigur de Gan;1028 Tang
Wuwei 102.64 37.93|1031 Liang;1032 Tang
Yinchuan 106.23 38.48|1037 Tang;1038 Xia
Pequim 116.4 39.9|1025 Dinastia Liao;1049 Dinastia Liao
Liaoyang 123.2 41.3|1028 Dinastia Liao;1029 Xingliao;1030 Dinastia Liao
Surabaya 112.6 -7.35|1041 Reino de Kahu;1042 Reino de Jan
Kediri 112.0 -7.82|1041 Reino de Kahu;1042 Reino de Ked
Aix 5.45 43.53|1025 Condado da Provença (Ful;1037 Condado da Provença (Ful;1049 Condado da Provença (Ful
Trapani 12.51 38.02|1025 Trapani e Maz;1037 Trapani e Maz;1049 Trapani e Maz
Fez -5.0 34.04|1025 Fez;1037 Fez;1049 Fez
Mahdia 11.03 35.5|1025 Reino Zir;1037 Reino Zir;1049 Reino Zir
Tabriz 46.3 38.08|1025 Azerbaijão (rau;1037 Azerbaijão (rau;1049 Azerbaijão (rau
Rajahmundry 81.78 17.0|1025 Vengi (Raj;1037 Vengi (Raj;1049 Vengi (Raj
Polonnaruwa 81.0 7.94|1025 Império Cho;1037 Império Cho;1049 Império Cho
Elgin -3.32 57.62|1025 Moray;1037 Moray;1049 Moray
Arkona 13.4 54.55|1025 Rügen;1037 Rügen;1049 Rügen
Gdańsk 18.65 54.35|1025 Pomerélia;1037 Pomerélia;1049 Pomerélia
Nápoles 14.25 40.85|1025 Ducado de Náp;1037 Ducado de Náp;1049 Ducado de Náp
Denia .11 38.84|1025 Taifa de Denia;1037 Taifa de Denia;1049 Taifa de Denia
Palma 2.75 39.62|1025 Taifa de Den;1037 Taifa de Den;1049 Taifa de Den
Split 16.44 43.51|1025 Cidades da Dal;1037 Cidades da Dal;1049 Cidades da Dal
Trebizonda 39.72 41.0|1025 Império Biz;1037 Império Biz;1049 Império Biz
Telavi 45.47 41.92|1025 Reino da Caq;1037 Reino da Caq;1049 Reino da Caq
Ascalão 34.57 31.67|1025 Califado Fat;1037 Califado Fat;1049 Califado Fat
Patna 85.14 25.59|1025 Império Pala;1037 Império Pala;1049 Império Pala
Cuttack 85.88 20.46|1025 Utkala;1037 Utkala;1049 Utkala
Vijayawada 80.63 16.51|1025 Império Cho;1037 Império Cho;1049 Império Cho
Sfax 10.76 34.74|1025 Sfax;1037 Sfax;1049 Sfax
Koumbi_Saleh -7.97 15.77|1025 Império de Gana;1037 Império de Gana;1049 Império de Gana
Wigtown -4.6 54.88|1025 Galloway;1037 Galloway;1049 Galloway
Galway -8.9 53.3|1025 Reinos ga;1037 Reinos ga;1049 Reinos ga
Brandemburgo 12.55 52.41|1025 Hevélios;1037 Hevélios;1049 Hevélios
Szczecin 14.55 53.43|1025 Pomerânios;1037 Pomerânios;1049 Pomerânios
Veneza 12.33 45.44|1025 República de Ven;1037 República de Ven;1049 República de Ven
Zadar 15.23 44.12|1025 Cidades da Dal;1037 Cidades da Dal;1049 Cidades da Dal
Pristina 21.16 42.66|1025 Império Biz;1037 Império Biz;1049 Império Biz
Harput 39.25 38.71|1025 Harput;1037 Harput;1049 Harput
Délhi 77.21 28.65|1025 Tomaras;1037 Tomaras;1049 Tomaras
Ujjain 75.78 23.18|1025 Reino Par;1037 Reino Par;1049 Reino Par
Daca 90.41 23.71|1025 Vanga;1037 Vanga;1049 Vanga
Kochi 76.3 9.97|1025 Reino Che;1037 Reino Che;1049 Reino Che
Surabaia 112.73 -7.25|1025 Reino de Jan;1037 Reino de Jan;1049 Reino de Jan
Taizz 44.02 13.58|1025 Reino Sul;1037 Reino Sul;1049 Reino Sul
Lalibela 39.04 12.03|1025 Reino da Eti;1037 Reino da Eti;1049 Reino da Eti
Banias 35.69 33.25|1025 Emirado de Dam;1037 Emirado de Dam;1049 Emirado de Dam
Multan 71.47 30.2|1025 Emirado de Mul;1037 Emirado de Mul;1049 Emirado de Mul
Taiyuan 112.55 37.87|1025 Dinastia Song;1037 Dinastia Song;1049 Dinastia Song
Hangzhou 120.16 30.25|1025 Dinastia Song;1037 Dinastia Song;1049 Dinastia Song
Gisors 1.78 49.28|1025 Normandia;1037 Normandia;1049 Normandia
Nicósia 33.36 35.17|1025 Império Biz;1037 Império Biz;1049 Império Biz
Tripuri 79.84 23.13|1025 Kalachuris de Tri;1037 Kalachuris de Tri;1049 Kalachuris de Tri
Hiraizumi 141.11 38.99|1025 Fujiwara;1037 Fujiwara;1049 Fujiwara
Divriği 38.12 39.37|1025 Mengujek;1037 Mengujek;1049 Mengujek
Évreux 1.15 49.02|1025 Império Ang;1037 Império Ang;1049 Império Ang
Copenhague 12.57 55.68|1025 Reino da Din;1037 Reino da Din;1049 Reino da Din
Vitória -2.67 42.85|1025 Reino de Navarra;1037 Reino de Navarra;1049 Reino de Navarra
Córdoba -4.78 37.89|1025 Califado Alm;1037 Califado Alm;1049 Califado Alm
Riga 24.11 56.95|1025 Livônios;1037 Livônios;1049 Livônios
Vilnius 25.28 54.69|1025 Lituânia (duq;1037 Lituânia (duq;1049 Lituânia (duq
Vladimir 40.41 56.13|1025 Grão-Principado de Mos;1037 Grão-Principado de Mos;1049 Grão-Principado de Mos
Bolgar 49.05 54.97|1025 Bulgária do Vol;1037 Bulgária do Vol;1049 Bulgária do Vol
Varna 27.91 43.21|1025 Império Biz;1037 Império Biz;1049 Império Biz
Plovdiv 24.75 42.15|1025 Império Biz;1037 Império Biz;1049 Império Biz
Tessalônica 22.94 40.64|1025 Império Biz;1037 Império Biz;1049 Império Biz
Constantinopla 28.95 41.01|1025 Império Biz;1037 Império Biz;1049 Império Biz
Patan 72.13 23.85|1025 Reino Sol;1037 Reino Sol;1049 Reino Sol
Halebidu 76.0 13.21|1025 Reino Hoy;1037 Reino Hoy;1049 Reino Hoy
Gaur 88.13 24.87|1025 Reino dos Sen;1037 Reino dos Sen;1049 Reino dos Sen
Dali 100.16 25.7|1025 Reino de Dali;1037 Reino de Dali;1049 Reino de Dali
Verona 10.99 45.44|1025 Comuna de Verona;1037 Comuna de Verona;1049 Comuna de Verona
Kuressaare 22.49 58.25|1025 Saaremaa;1037 Saaremaa;1049 Saaremaa
Sarai 47.5 47.2|1025 Cumânia;1037 Cumânia;1049 Cumânia
Kaesong 126.55 37.97|1025 Reino de Gor;1037 Reino de Gor;1049 Reino de Gor
Trípoli 13.19 32.88|1025 Ifríquia;1037 Ifríquia;1049 Ifríquia
Faro -7.93 37.02|1025 Califado Alm;1037 Califado Alm;1049 Califado Alm
Kaliningrad 20.51 54.71|1025 Sambianos;1037 Sambianos;1049 Sambianos
Pyongyang 125.75 39.02|1025 Reino de Gor;1037 Reino de Gor;1049 Reino de Gor
Estocolmo 18.07 59.33|1025 Reino da Sué;1037 Reino da Sué;1049 Reino da Sué
Klagenfurt 14.31 46.62|1025 Caríntia e Car;1037 Caríntia e Car;1049 Caríntia e Car
Salônica 22.94 40.64|1025 Império de Nic;1037 Império de Nic;1049 Império de Nic
Ioannina 20.85 39.66|1025 Despotado do Épi;1037 Despotado do Épi;1049 Despotado do Épi
Tunes 10.17 36.8|1025 Reino Haf;1037 Reino Haf;1049 Reino Haf
Seul 126.98 37.57|1025 Goryeo;1037 Goryeo;1049 Goryeo
Dambadeniya 80.15 7.37|1025 Reino de Dam;1037 Reino de Dam;1049 Reino de Dam
Bagan 94.87 21.17|1025 Reino de Pag;1037 Reino de Pag;1049 Reino de Pag
Innsbruck 11.4 47.27|1025 Tirol (Mei;1037 Tirol (Mei;1049 Tirol (Mei
Fuzhou 119.3 26.08|1025 Dinastia Song;1037 Dinastia Song;1049 Dinastia Song
Warangal 79.6 17.97|1025 Reino Kak;1037 Reino Kak;1049 Reino Kak
Daulatabad 75.21 19.94|1025 Reino Yad;1037 Reino Yad;1049 Reino Yad
Trenčín 18.04 48.89|1025 Reino da Hun;1037 Reino da Hun;1049 Reino da Hun
Oristano 8.6 39.9|1025 Juizado de Arb;1037 Juizado de Arb;1049 Juizado de Arb
Calais 1.86 50.95|1025 Reino da Fra;1037 Reino da Fra;1049 Reino da Fra
Abbeville 1.83 50.1|1025 Ponthieu;1037 Ponthieu;1049 Ponthieu
Perpignan 2.9 42.7|1025 Reino de Maiorca;1037 Reino de Maiorca;1049 Reino de Maiorca
Mostar 17.81 43.34|1025 Reino da Sér;1037 Reino da Sér;1049 Reino da Sér
Bursa 29.06 40.18|1025 Império Biz;1037 Império Biz;1049 Império Biz
Lausana_Moudon 6.8 46.67|1025 Baronia de Vaud;1037 Baronia de Vaud;1049 Baronia de Vaud
Bruxelas 4.35 50.85|1025 Ducado de Brabante (Jo;1037 Ducado de Brabante (Jo;1049 Ducado de Brabante (Jo
Świdnica 16.49 50.84|1025 Ducado de Świd;1037 Ducado de Świd;1049 Ducado de Świd
Freiburg 7.85 48.0|1025 Condado de Fre;1037 Condado de Fre;1049 Condado de Fre
Zurique 8.65 47.4|1025 Cidade Livre;1037 Cidade Livre;1049 Cidade Livre
Lüneburg 10.41 53.25|1025 Principado de Lün;1037 Principado de Lün;1049 Principado de Lün
Arnsberg 8.08 51.4|1025 Condado de Arn;1037 Condado de Arn;1049 Condado de Arn
Bergen 5.33 60.39|1025 Reino da Noruega (Mag;1037 Reino da Noruega (Mag;1049 Reino da Noruega (Mag
Visby 18.3 57.63|1025 Reino da Suécia;1037 Reino da Suécia;1049 Reino da Suécia
Gênova 8.93 44.41|1025 República de Gên;1037 República de Gên;1049 República de Gên
Pavia 9.16 45.19|1025 Pavia;1037 Pavia;1049 Pavia
Forlì 12.04 44.22|1025 Forlì;1037 Forlì;1049 Forlì
Viterbo 12.11 42.42|1025 Viterbo e;1037 Viterbo e;1049 Viterbo e
Volterra 10.86 43.4|1025 Comuna de Vol;1037 Comuna de Vol;1049 Comuna de Vol
Trieste 13.77 45.65|1025 Comuna de Tri;1037 Comuna de Tri;1049 Comuna de Tri
Vidin 22.87 43.99|1025 Império Búl;1037 Império Búl;1049 Império Búl
Belgrado_Kragujevac 20.92 44.01|1025 Império Sér;1037 Império Sér;1049 Império Sér
Vlorë 19.49 40.47|1025 Império Sér;1037 Império Sér;1049 Império Sér
Edirne 26.55 41.68|1025 Império Biz;1037 Império Biz;1049 Império Biz
Bucareste 26.1 44.43|1025 Principado da Val;1037 Principado da Val;1049 Principado da Val
Suceava 26.25 47.65|1025 Moldávia (mar;1037 Moldávia (mar;1049 Moldávia (mar
Briansk 34.36 53.24|1025 Principado de Bri;1037 Principado de Bri;1049 Principado de Bri
Moscou 37.62 55.75|1025 Grão-Principado de Mos;1037 Grão-Principado de Mos;1049 Grão-Principado de Mos
Azov 39.42 47.11|1025 Horda de Ouro;1037 Horda de Ouro;1049 Horda de Ouro
Sis_Kozan 35.81 37.45|1025 Reino Armênio;1037 Reino Armênio;1049 Reino Armênio
Gorgan 54.43 36.84|1025 Khorasan;1037 Khorasan;1049 Khorasan
Sonargaon_Daca 90.4 23.75|1025 Bengala ori;1037 Bengala ori;1049 Bengala ori
Pandua_Gaur 88.13 24.95|1025 Bengala oci;1037 Bengala oci;1049 Bengala oci
Kanchipuram 79.7 12.83|1025 Tondaim;1037 Tondaim;1049 Tondaim
Thatta 67.92 24.75|1025 Sind (din;1037 Sind (din;1049 Sind (din
Ayutthaya_Suphan 100.12 14.47|1025 Reino de Sup;1037 Reino de Sup;1049 Reino de Sup
Lopburi 100.65 14.8|1025 Reino de Lav;1037 Reino de Lav;1049 Reino de Lav
Pinya_Ava 96.0 21.75|1025 Reino de Pin;1037 Reino de Pin;1049 Reino de Pin
Monywa 95.14 22.11|1025 Reino de Sag;1037 Reino de Sag;1049 Reino de Sag
Lhasa 91.1 29.65|1025 Tibete (Sak;1037 Tibete (Sak;1049 Tibete (Sak
Hamhung 127.54 39.92|1025 Império Yuan;1037 Império Yuan;1049 Império Yuan
Dongola 30.48 19.17|1025 Makúria;1037 Makúria;1049 Makúria
Timbuctu -3.0 16.77|1025 Império do Mali;1037 Império do Mali;1049 Império do Mali
Tenochtitlan -99.13 19.43|1025 *;1037 *;1049 *
Kunming 102.71 25.04|1025 Império Yuan;1037 Império Yuan;1049 Império Yuan
Brest -4.49 48.39|1025 Brest (Ing;1037 Brest (Ing;1049 Brest (Ing
Besançon_Dole 5.49 47.1|1025 Artois e;1037 Artois e;1049 Artois e
Arnhem 5.91 51.98|1025 Ducado de Gueldres;1037 Ducado de Gueldres;1049 Ducado de Gueldres
Jülich 6.36 50.92|1025 Ducado de Jül;1037 Ducado de Jül;1049 Ducado de Jül
Erfurt_Gota 10.71 50.95|1025 Turíngia e;1037 Turíngia e;1049 Turíngia e
Malmö 13.0 55.6|1025 Castelos;1037 Castelos;1049 Castelos
Lochmaben -3.44 55.13|1025 Reino da Ing;1037 Reino da Ing;1049 Reino da Ing
Belluno 12.21 46.14|1025 Terras dos Hab;1037 Terras dos Hab;1049 Terras dos Hab
Pisa 10.4 43.72|1025 República de Pisa;1037 República de Pisa;1049 República de Pisa
Siena 11.33 43.32|1025 República de Siena;1037 República de Siena;1049 República de Siena
Perugia 12.39 43.11|1025 Comuna de Per;1037 Comuna de Per;1049 Comuna de Per
Corte 9.15 42.31|1025 Córsega;1037 Córsega;1049 Córsega
Nice 7.27 43.7|1025 Condado da Prov;1037 Condado da Prov;1049 Condado da Prov
Sófia 23.32 42.7|1025 Czarado da Bul;1037 Czarado da Bul;1049 Czarado da Bul
Prilep 21.55 41.35|1025 Reino de Pri;1037 Reino de Pri;1049 Reino de Pri
Kruševac 21.33 43.58|1025 Principado da Sérvia (Laz;1037 Principado da Sérvia (Laz;1049 Principado da Sérvia (Laz
Corfu 19.88 39.6|1025 Reino de Nápoles;1037 Reino de Nápoles;1049 Reino de Nápoles
Nizhny_Novgorod 44.0 56.32|1025 Principado de Niz;1037 Principado de Niz;1049 Principado de Niz
Astracã_Sarai 47.0 47.2|1025 Horda;1037 Horda;1049 Horda
Sabzevar 57.68 36.21|1025 Sarbad;1037 Sarbad;1049 Sarbad
Goa 73.9 15.4|1025 Sultanato Bah;1037 Sultanato Bah;1049 Sultanato Bah
Yoshino 135.86 34.36|1025 Corte do Sul;1037 Corte do Sul;1049 Corte do Sul
Singapura 103.85 1.29|1025 Reino de Sin;1037 Reino de Sin;1049 Reino de Sin
Orléans 1.9 47.9|1025 Reino da Fra;1037 Reino da Fra;1049 Reino da Fra
Haia 4.31 52.08|1025 Holanda, Zelândia e Hainaut (W;1037 Holanda, Zelândia e Hainaut (W;1049 Holanda, Zelândia e Hainaut (W
Harlech -4.11 52.86|1025 Reino da Ing;1037 Reino da Ing;1049 Reino da Ing
Wittenberg 12.65 51.87|1025 Eleitorado da Sax;1037 Eleitorado da Sax;1049 Eleitorado da Sax
Dresden 13.74 51.05|1025 Margraviato de Mei;1037 Margraviato de Mei;1049 Margraviato de Mei
Kaunas 23.9 54.9|1025 Grão-Ducado da Lit;1037 Grão-Ducado da Lit;1049 Grão-Ducado da Lit
Udine 13.24 46.06|1025 Patriarcado de Aqu;1037 Patriarcado de Aqu;1049 Patriarcado de Aqu
Malaca 102.25 2.2|1025 Chefias mal;1037 Chefias mal;1049 Chefias mal
Texcoco -98.88 19.51|1025 Acolhuacan;1037 Acolhuacan;1049 Acolhuacan
Sassari 8.56 40.73|1025 Julgado;1037 Julgado;1049 Julgado
Alghero 8.32 40.56|1025 Coroa de Ara;1037 Coroa de Ara;1049 Coroa de Ara
Reims 4.03 49.25|1025 França (Hen;1037 França (Hen;1049 França (Hen
Ingolstadt 11.42 48.76|1025 Ducado da Baviera-Ing;1037 Ducado da Baviera-Ing;1049 Ducado da Baviera-Ing
Ravena 12.2 44.42|1025 Senhorio de Rav;1037 Senhorio de Rav;1049 Senhorio de Rav
İzmir 27.14 38.42|1025 Beilhique de Ayd;1037 Beilhique de Ayd;1049 Beilhique de Ayd
Cazã 49.1 55.79|1025 Horda de;1037 Horda de;1049 Horda de
Baçorá 47.8 30.48|1025 Jalaíridas;1037 Jalaíridas;1049 Jalaíridas
Jaffna 80.02 9.67|1025 Reino de Jaf;1037 Reino de Jaf;1049 Reino de Jaf
Mayapan -89.46 20.63|1025 Liga de May;1037 Liga de May;1049 Liga de May
Cusco -71.97 -13.52|1025 Reino de Cus;1037 Reino de Cus;1049 Reino de Cus
Calcídia 23.6 38.46|1025 República de Ven;1037 República de Ven;1049 República de Ven
Mitilene 26.55 39.1|1025 Senhorio de Les;1037 Senhorio de Les;1049 Senhorio de Les
Sinope 35.08 41.97|1025 Beilhique de Can;1037 Beilhique de Can;1049 Beilhique de Can
Alanya 32.0 36.55|1025 Beilhique de Ala;1037 Beilhique de Ala;1049 Beilhique de Ala
Jajce 17.27 44.34|1025 Reino da Bós;1037 Reino da Bós;1049 Reino da Bós
Caffa 35.38 45.03|1025 Gazária;1037 Gazária;1049 Gazária
Mangup 33.81 44.6|1025 Principado de The;1037 Principado de The;1049 Principado de The
Kilia 29.26 45.45|1025 Principado da Val;1037 Principado da Val;1049 Principado da Val
Yaroslavl 39.89 57.63|1025 Principado de Yar;1037 Principado de Yar;1049 Principado de Yar
Rostov 39.41 57.19|1025 Principado de Ros;1037 Principado de Ros;1049 Principado de Ros
Chojnice 17.56 53.7|1025 Estado da Ord;1037 Estado da Ord;1049 Estado da Ord
Malbork 19.03 54.04|1025 Estado da Ord;1037 Estado da Ord;1049 Estado da Ord
Königsberg 20.51 54.71|1025 Estado da Ord;1037 Estado da Ord;1049 Estado da Ord
Celje 15.27 46.23|1025 Condado de Cil;1037 Condado de Cil;1049 Condado de Cil
Kiel 10.13 54.32|1025 Schleswig;1037 Schleswig;1049 Schleswig
Kirkwall -2.96 58.98|1025 Dinamarca;1037 Dinamarca;1049 Dinamarca
Bayonne -1.47 43.49|1025 Guiena;1037 Guiena;1049 Guiena
Auch .58 43.65|1025 Condado de Arm;1037 Condado de Arm;1049 Condado de Arm
Perpinhã 2.9 42.7|1025 Coroa de Ara;1037 Coroa de Ara;1049 Coroa de Ara
Cesena 12.24 44.14|1025 Senhorio de Ces;1037 Senhorio de Ces;1049 Senhorio de Ces
Famagusta 33.94 35.12|1025 Famagusta;1037 Famagusta;1049 Famagusta
Junagadh 70.46 21.52|1025 Junagadh;1037 Junagadh;1049 Junagadh
Quy Nhơn 109.0 13.85|1025 Champa;1037 Champa;1049 Champa
Tombuctu -3.0 16.77|1025 Tuaregues;1037 Tuaregues;1049 Tuaregues
Djenné -4.55 13.9|1025 Reino de Dje;1037 Reino de Dje;1049 Reino de Dje
Tlaxcala -98.24 19.32|1025 Tlax;1037 Tlax;1049 Tlax
Breslávia 17.03 51.11|1025 Reino da Boêmia;1037 Reino da Boêmia;1049 Reino da Boêmia
Nancy 6.18 48.69|1025 Ducado da Lorena;1037 Ducado da Lorena;1049 Ducado da Lorena
Toro -5.39 41.52|1025 Coroa de Castela;1037 Coroa de Castela;1049 Coroa de Castela
Taraz 71.4 42.9|1025 Mogulistão;1037 Mogulistão;1049 Mogulistão
Oujda -1.9 34.68|1025 Sultanato Merínida;1037 Sultanato Merínida;1049 Sultanato Merínida
Zaqatala 46.65 41.62|1025 Reino da Geórgia;1037 Reino da Geórgia;1049 Reino da Geórgia
Cherdyn 56.48 60.4|1025 Grande Perm;1037 Grande Perm;1049 Grande Perm
Sudak 34.97 44.85|1025 Gazária (colônias genovesas);1037 Gazária (colônias genovesas);1049 Gazária (colônias genovesas)
Balaklava 33.6 44.52|1025 Gazária (colônias genovesas);1037 Gazária (colônias genovesas);1049 Gazária (colônias genovesas)
Kerch 36.47 45.35|1025 Gazária (colônias genovesas);1037 Gazária (colônias genovesas);1049 Gazária (colônias genovesas)
Veliky_Ustyug 46.3 60.76|1025 Ustyug (Dmitri Shemyaka);1037 Ustyug (Dmitri Shemyaka);1049 Ustyug (Dmitri Shemyaka)
Kandahar 65.71 31.61|1025 Sultanato Timúrida de Herat;1037 Sultanato Timúrida de Herat;1049 Sultanato Timúrida de Herat
Bukhara 64.42 39.77|1025 Samarcanda (timúrida Abdullah);1037 Samarcanda (timúrida Abdullah);1049 Samarcanda (timúrida Abdullah)
Tasquente 69.28 41.31|1025 Samarcanda (timúrida Abdullah);1037 Samarcanda (timúrida Abdullah);1049 Samarcanda (timúrida Abdullah)
Hami 93.51 42.83|1025 Mogulistão;1037 Mogulistão;1049 Mogulistão
Tashkent 69.25 41.3|1025 Samarcanda (timúrida Abdullah);1037 Samarcanda (timúrida Abdullah);1049 Samarcanda (timúrida Abdullah)
Yverdon 6.64 46.78|1025 Ducado de Saboia;1037 Ducado de Saboia;1049 Ducado de Saboia
Venlo 6.17 51.37|1025 Estado Borgonhês (Filipe, o Bom);1037 Estado Borgonhês (Filipe, o Bom);1049 Estado Borgonhês (Filipe, o Bom)
Bautzen 14.42 51.18|1025 Reino da Boêmia;1037 Reino da Boêmia;1049 Reino da Boêmia
Demak 110.64 -6.89|1025 Império Majapahit;1037 Império Majapahit;1049 Império Majapahit
Antuérpia 4.4 51.22|1025 Estado Borgonhês (Filipe, o Bom);1037 Estado Borgonhês (Filipe, o Bom);1049 Estado Borgonhês (Filipe, o Bom)
Cambrai 3.24 50.18|1025 Estado Borgonhês (Filipe, o Bom);1037 Estado Borgonhês (Filipe, o Bom);1049 Estado Borgonhês (Filipe, o Bom)
Breda_NL 4.78 51.59|1025 Estado Borgonhês (Filipe, o Bom);1037 Estado Borgonhês (Filipe, o Bom);1049 Estado Borgonhês (Filipe, o Bom)
Amsterdã 4.9 52.37|1025 Estado Borgonhês (Filipe, o Bom);1037 Estado Borgonhês (Filipe, o Bom);1049 Estado Borgonhês (Filipe, o Bom)
Semarang 110.42 -7.1|1025 Império Majapahit;1037 Império Majapahit;1049 Império Majapahit
Bergen_op_Zoom 4.29 51.49|1025 Estado Borgonhês (Filipe, o Bom);1037 Estado Borgonhês (Filipe, o Bom);1049 Estado Borgonhês (Filipe, o Bom)
Yogyakarta 110.36 -7.8|1025 Império Majapahit;1037 Império Majapahit;1049 Império Majapahit
Bois-le-Duc 5.3 51.69|1025 Estado Borgonhês (Filipe, o Bom);1037 Estado Borgonhês (Filipe, o Bom);1049 Estado Borgonhês (Filipe, o Bom)
Montmédy 5.37 49.52|1025 Estado Borgonhês (Filipe, o Bom);1037 Estado Borgonhês (Filipe, o Bom);1049 Estado Borgonhês (Filipe, o Bom)
Ypres 2.88 50.85|1025 Estado Borgonhês (Filipe, o Bom);1037 Estado Borgonhês (Filipe, o Bom);1049 Estado Borgonhês (Filipe, o Bom)
Odawara 139.15 35.26|1025 *Japão (xogunato Ashikaga);1037 *Japão (xogunato Ashikaga);1049 *Japão (xogunato Ashikaga)
Van 43.38 38.5|1025 Qara Qoyunlu (Ovelha Negra);1037 Qara Qoyunlu (Ovelha Negra);1049 Qara Qoyunlu (Ovelha Negra)
Mashhad 59.6 36.3|1025 Sultanato Tim;1037 Sultanato Tim;1049 Sultanato Tim
Erevan 44.51 40.18|1025 Qara Qoyunlu (Ovelha Negra);1037 Qara Qoyunlu (Ovelha Negra);1049 Qara Qoyunlu (Ovelha Negra)
Cabul 69.17 34.53|1025 Sultanato Timúrida de Herat;1037 Sultanato Timúrida de Herat;1049 Sultanato Timúrida de Herat
Samarkand 66.96 39.65|1025 Samarcanda;1037 Samarcanda;1049 Samarcanda
Andijan 72.34 40.78|1025 Samarcanda (timúrida Abdullah);1037 Samarcanda (timúrida Abdullah);1049 Samarcanda (timúrida Abdullah)
Moca 43.25 13.32|1025 Sultanato Rassúlida do Iêmen;1037 Sultanato Rassúlida do Iêmen;1049 Sultanato Rassúlida do Iêmen
Kirkuk 44.39 35.47|1025 Qara Qoyunlu (Ovelha Negra);1037 Qara Qoyunlu (Ovelha Negra);1049 Qara Qoyunlu (Ovelha Negra)
Erivã 44.51 40.18|1025 Qara Qoyunlu (Ovelha Negra);1037 Qara Qoyunlu (Ovelha Negra);1049 Qara Qoyunlu (Ovelha Negra)
Kapan 46.41 39.2|1025 Qara Qoyunlu (Ovelha Negra);1037 Qara Qoyunlu (Ovelha Negra);1049 Qara Qoyunlu (Ovelha Negra)
Tóquio 139.69 35.69|1025 *Japão (xogunato Ashikaga);1037 *Japão (xogunato Ashikaga);1049 *Japão (xogunato Ashikaga)
Ardabil 48.29 38.25|1025 Qara Qoyunlu (Ovelha Negra);1037 Qara Qoyunlu (Ovelha Negra);1049 Qara Qoyunlu (Ovelha Negra)
Klaipėda 21.13 55.71|1025 Estado da Ordem Teutônica;1037 Estado da Ordem Teutônica;1049 Estado da Ordem Teutônica
Teerã 51.40 35.69|1025 Pérsia central (timúrida Muhammad);1037 Pérsia central (timúrida Muhammad);1049 Pérsia central (timúrida Muhammad)
Hetauda 85.03 27.43|1025 Chefias do Terai central (Nepal);1037 Chefias do Terai central (Nepal);1049 Chefias do Terai central (Nepal)
Saluzzo 7.49 44.65|1025 Marquesado de Sal;1037 Marquesado de Sal;1049 Marquesado de Sal
Shaki 47.17 41.2|1025 Shaki (senhores locais);1037 Shaki (senhores locais);1049 Shaki (senhores locais)
Arzila -6.03 35.46|1025 Sultanato Merínida;1037 Sultanato Merínida;1049 Sultanato Merínida
Gifu 136.76 35.42|1025 *Japão (xogunato Ashikaga);1037 *Japão (xogunato Ashikaga);1049 *Japão (xogunato Ashikaga)
Bharatpur 77.49 27.22|1025 Sultanato de Délhi (dinastia Sayyid);1037 Sultanato de Délhi (dinastia Sayyid);1049 Sultanato de Délhi (dinastia Sayyid)
Delhi 77.21 28.65|1025 Sultanato de Délhi (dinastia Sayyid);1037 Sultanato de Délhi (dinastia Sayyid);1049 Sultanato de Délhi (dinastia Sayyid)
Agra 78.02 27.18|1025 Sultanato de Délhi (dinastia Sayyid);1037 Sultanato de Délhi (dinastia Sayyid);1049 Sultanato de Délhi (dinastia Sayyid)
Bareilly 79.42 28.36|1025 Sultanato de Délhi (dinastia Sayyid);1037 Sultanato de Délhi (dinastia Sayyid);1049 Sultanato de Délhi (dinastia Sayyid)
Rampur 79.03 28.81|1025 Sultanato de Délhi (dinastia Sayyid);1037 Sultanato de Délhi (dinastia Sayyid);1049 Sultanato de Délhi (dinastia Sayyid)
Patiala 76.39 30.34|1025 Punjab (Bahlul Lodi);1037 Punjab (Bahlul Lodi);1049 Punjab (Bahlul Lodi)
Pilsen 13.38 49.75|1025 Reino da Boêmia;1037 Reino da Boêmia;1049 Reino da Boêmia
Salé -6.8 34.04|1025 Sultanato Merínida;1037 Sultanato Merínida;1049 Sultanato Merínida
Tétouan -5.4 35.55|1025 Sultanato Merínida;1037 Sultanato Merínida;1049 Sultanato Merínida
Rabat -6.83 34.0|1025 Sultanato Merínida;1037 Sultanato Merínida;1049 Sultanato Merínida
Mehdia -6.65 34.26|1025 Sultanato Merínida;1037 Sultanato Merínida;1049 Sultanato Merínida
Malang 112.63 -7.98|1025 Império Majapahit;1037 Império Majapahit;1049 Império Majapahit
Kulmbach 11.45 50.11|1025 Margraviato de Brandemburgo-Kulm;1037 Margraviato de Brandemburgo-Kulm;1049 Margraviato de Brandemburgo-Kulm
Kyoto 135.77 35.01|1025 *Japão (xogunato Ashikaga);1037 *Japão (xogunato Ashikaga);1049 *Japão (xogunato Ashikaga)
Yamaguchi 131.47 34.18|1025 *Japão (xogunato Ashikaga);1037 *Japão (xogunato Ashikaga);1049 *Japão (xogunato Ashikaga)
Nagoya 136.9 35.18|1025 *Japão (xogunato Ashikaga);1037 *Japão (xogunato Ashikaga);1049 *Japão (xogunato Ashikaga)
Fukui 136.22 36.06|1025 *Japão (xogunato Ashikaga);1037 *Japão (xogunato Ashikaga);1049 *Japão (xogunato Ashikaga)
Shizuoka 138.38 34.98|1025 *Japão (xogunato Ashikaga);1037 *Japão (xogunato Ashikaga);1049 *Japão (xogunato Ashikaga)
Matsue 133.05 35.47|1025 *Japão (xogunato Ashikaga);1037 *Japão (xogunato Ashikaga);1049 *Japão (xogunato Ashikaga)
Moers 6.63 51.45|1025 Condado de Moers;1037 Condado de Moers;1049 Condado de Moers
Bayreuth 11.58 49.95|1025 Margraviato de Brandemburgo-Kulmbach;1037 Margraviato de Brandemburgo-Kulmbach;1049 Margraviato de Brandemburgo-Kulmbach
Elbląg 19.4 54.15|1025 Estado da Ordem Teutônica;1037 Estado da Ordem Teutônica;1049 Estado da Ordem Teutônica
Tobolsk 68.25 58.2|1025 Canato de Tiumen (Abu'l-Khayr);1037 Canato de Tiumen (Abu'l-Khayr);1049 Canato de Tiumen (Abu'l-Khayr)
Kagoshima 130.56 31.6|1025 *Japão (xogunato Ashikaga);1037 *Japão (xogunato Ashikaga);1049 *Japão (xogunato Ashikaga)
Emden 7.21 53.37|1025 Frísia Oriental (casa Cirksena);1037 Frísia Oriental (casa Cirksena);1049 Frísia Oriental (casa Cirksena)
Inverness -4.25 57.47|1025 Senhorio das Ilhas (MacDonald);1037 Senhorio das Ilhas (MacDonald);1049 Senhorio das Ilhas (MacDonald)
Nha_Trang 109.17 12.25|1025 Champa;1037 Champa;1049 Champa
Chittagong 91.83 22.35|1025 Sultanato de Bengala (dinastia Ilyas Sha;1037 Sultanato de Bengala (dinastia Ilyas Sha;1049 Sultanato de Bengala (dinastia Ilyas Sha
Turku 22.27 60.45|1025 Reino da Suécia (Carlos Knutsson);1037 Reino da Suécia (Carlos Knutsson);1049 Reino da Suécia (Carlos Knutsson)
Helsinque 24.94 60.17|1025 Reino da Suécia (Carlos Knutsson);1037 Reino da Suécia (Carlos Knutsson);1049 Reino da Suécia (Carlos Knutsson)
Savonlinna 28.88 61.87|1025 Reino da Suécia (Carlos Knutsson);1037 Reino da Suécia (Carlos Knutsson);1049 Reino da Suécia (Carlos Knutsson)
Kragujevac 20.92 44.02|1025 Despotado da Sérvia;1037 Despotado da Sérvia;1049 Despotado da Sérvia
Petropavl 69.15 54.0|1025 Canato Uzbeque (Abu'l-Khayr);1037 Canato Uzbeque (Abu'l-Khayr);1049 Canato Uzbeque (Abu'l-Khayr)
Aktobe 57.2 50.28|1025 Canato Uzbeque (Abu'l-Khayr);1037 Canato Uzbeque (Abu'l-Khayr);1049 Canato Uzbeque (Abu'l-Khayr)
Kyzylorda 65.5 44.85|1025 Canato Uzbeque (Abu'l-Khayr);1037 Canato Uzbeque (Abu'l-Khayr);1049 Canato Uzbeque (Abu'l-Khayr)
Baikonur 63.38 45.98|1025 Canato Uzbeque (Abu'l-Khayr);1037 Canato Uzbeque (Abu'l-Khayr);1049 Canato Uzbeque (Abu'l-Khayr)
Istambul 28.98 41.01|1025 Império Bizantino;1037 Império Bizantino;1049 Império Bizantino
Kutaisi 42.7 42.25|1025 Reino da Geórgia;1037 Reino da Geórgia;1049 Reino da Geórgia
Jolo 121.0 6.05|1025 *Reinos e sultanatos locais;1037 *Reinos e sultanatos locais;1049 *Reinos e sultanatos locais
Vyatka 49.66 58.6|1025 Terra de Vya;1037 Terra de Vya;1049 Terra de Vya
Pskov 28.33 57.82|1025 República de Psk;1037 República de Psk;1049 República de Psk
Akkerman 30.35 46.2|1025 Principado da Mol;1037 Principado da Mol;1049 Principado da Mol
Lienz 12.77 46.83|1025 Condado de Gor;1037 Condado de Gor;1049 Condado de Gor
Buda 19.04 47.5|1025 Reino da Hun;1037 Reino da Hun;1049 Reino da Hun
Stuttgart 9.18 48.78|1025 Condado de Wür;1037 Condado de Wür;1049 Condado de Wür
Islay -6.2 55.75|1025 Senhorio das;1037 Senhorio das;1049 Senhorio das
Las Palmas -15.45 28.1|1025 Canárias (gua;1037 Canárias (gua;1049 Canárias (gua
Tenerife -16.55 28.35|1025 Canárias (gua;1037 Canárias (gua;1049 Canárias (gua
Cremona 10.02 45.13|1025 Ducado de Milão (Sfo;1037 Ducado de Milão (Sfo;1049 Ducado de Milão (Sfo
Rovigo 11.79 45.07|1025 Ducado de;1037 Ducado de;1049 Ducado de
Rimini 12.57 44.06|1025 Senhorio de Rim;1037 Senhorio de Rim;1049 Senhorio de Rim
Lepanto 21.83 38.39|1025 República de Ven;1037 República de Ven;1049 República de Ven
Modon 21.7 36.85|1025 República de Ven;1037 República de Ven;1049 República de Ven
Cefalônia 20.55 38.2|1025 Condado Pal;1037 Condado Pal;1049 Condado Pal
Shkodër 19.51 42.07|1025 República de Ven;1037 República de Ven;1049 República de Ven
Cetinje 18.92 42.39|1025 Principado da Zet;1037 Principado da Zet;1049 Principado da Zet
Jaunpur 82.68 25.75|1025 Sultanato de Jau;1037 Sultanato de Jau;1049 Sultanato de Jau
Bidar 77.52 17.91|1025 Sultanato Bah;1037 Sultanato Bah;1049 Sultanato Bah
Champaner 73.53 22.48|1025 Reino de Cham;1037 Reino de Cham;1049 Reino de Cham
Catmandu 85.32 27.71|1025 Reino Mal;1037 Reino Mal;1049 Reino Mal
Songhai 0.04 16.27|1025 Império Son;1037 Império Son;1049 Império Son
Tenochtitlán -99.13 19.43|1025 Império Ast;1037 Império Ast;1049 Império Ast
Yining 81.3 43.9|1025 Mogulistão;1037 Mogulistão;1049 Mogulistão
Derbent 48.29 42.06|1025 Xirvan;1037 Xirvan;1049 Xirvan
Leeuwarden 5.8 53.2|1025 Frísia (com;1037 Frísia (com;1049 Frísia (com
Cetinje 18.92 42.39|1025 Principado da Zeta;1037 Principado da Zeta;1049 Principado da Zeta
Samarinda 117.1 -0.5|1025 Reino de Kutai;1037 Reino de Kutai;1049 Reino de Kutai
Vladikavkaz 44.68 43.02|1025 Ossétia;1037 Ossétia;1049 Ossétia
Makhachkala 47.4 42.98|1025 Chechênia e Dag;1037 Chechênia e Dag;1049 Chechênia e Dag
Chania 24.02 35.5|1025 República de Veneza;1037 República de Veneza;1049 República de Veneza
Heraklion 25.14 35.33|1025 República de Veneza;1037 República de Veneza;1049 República de Veneza
Marib 45.32 15.46|1025 Tribos árabes;1037 Tribos árabes;1049 Tribos árabes
Voznesensk 31.33 47.57|1025 Campos Selvagens;1037 Campos Selvagens;1049 Campos Selvagens
Artvin 41.82 41.18|1025 Atabegado de Samtskhe;1037 Atabegado de Samtskhe;1049 Atabegado de Samtskhe
Batumi 41.68 41.62|1025 Principado da Gúria;1037 Principado da Gúria;1049 Principado da Gúria
Perm 56.25 58.0|1025 Bashkíria;1037 Bashkíria;1049 Bashkíria
Taghaza -5.0 23.6|1025 Tribos mouras;1037 Tribos mouras;1049 Tribos mouras
Finale 8.34 44.17|1025 Marquesado de Finale;1037 Marquesado de Finale;1049 Marquesado de Finale
Stavropol 42.0 45.05|1025 Grande Horda;1037 Grande Horda;1049 Grande Horda
Bela 66.3 26.23|1025 Chefias brahuis;1037 Chefias brahuis;1049 Chefias brahuis
Bakhchisarai 33.86 44.75|1025 Canato da Cri;1037 Canato da Cri;1049 Canato da Cri
Budva 18.86 42.3|1025 República de Ven;1037 República de Ven;1049 República de Ven
Pau -0.37 43.3|1025 Béarn;1037 Béarn;1049 Béarn
Saint-Jean-Pied-de-Port -1.24 43.16|1025 Reino de Navarra;1037 Reino de Navarra;1049 Reino de Navarra
Brindisi 17.94 40.63|1025 Reino de Nápoles (dinastia de Aragão);1037 Reino de Nápoles (dinastia de Aragão);1049 Reino de Nápoles (dinastia de Aragão)
Guwahati 91.74 26.14|1025 Reino de Kamata (Khen);1037 Reino de Kamata (Khen);1049 Reino de Kamata (Khen)
Mortara 8.74 45.25|1025 Ducado de Milão (Sforza);1037 Ducado de Milão (Sforza);1049 Ducado de Milão (Sforza)
Alessandria 8.61 44.91|1025 Ducado de Milão (Sforza);1037 Ducado de Milão (Sforza);1049 Ducado de Milão (Sforza)
Novara 8.62 45.45|1025 Ducado de Milão (Sforza);1037 Ducado de Milão (Sforza);1049 Ducado de Milão (Sforza)
Vigevano 8.86 45.32|1025 Ducado de Milão (Sforza);1037 Ducado de Milão (Sforza);1049 Ducado de Milão (Sforza)
Cooch_Behar 89.45 26.32|1025 Reino de Kamata (Khen);1037 Reino de Kamata (Khen);1049 Reino de Kamata (Khen)
Sondrio 9.87 46.17|1025 Ducado de Milão (Sforza);1037 Ducado de Milão (Sforza);1049 Ducado de Milão (Sforza)
Hyderabad 78.47 17.38|1025 Sultanato Bahmânida;1037 Sultanato Bahmânida;1049 Sultanato Bahmânida
Hyderabad_Decão 78.47 17.38|1025 Sultanato Bahmânida;1037 Sultanato Bahmânida;1049 Sultanato Bahmânida
La_Valletta 14.43 35.89|1025 Coroa de Aragão;1037 Coroa de Aragão;1049 Coroa de Aragão
Weimar 11.33 50.98|1025 Landgraviato da Turíngia (Guilherme III);1037 Landgraviato da Turíngia (Guilherme III);1049 Landgraviato da Turíngia (Guilherme III)
Dhaka_Gaur 88.14 25.0|1025 Sultanato de Bengala (dinastia Ilyas Sha;1037 Sultanato de Bengala (dinastia Ilyas Sha;1049 Sultanato de Bengala (dinastia Ilyas Sha
Hooghly 88.39 22.9|1025 Sultanato de Bengala (dinastia Ilyas Sha;1037 Sultanato de Bengala (dinastia Ilyas Sha;1049 Sultanato de Bengala (dinastia Ilyas Sha
Prome 95.22 18.82|1025 Reino de Ava;1037 Reino de Ava;1049 Reino de Ava
Murshidabad 88.27 24.18|1025 Sultanato de Bengala (dinastia Ilyas Sha;1037 Sultanato de Bengala (dinastia Ilyas Sha;1049 Sultanato de Bengala (dinastia Ilyas Sha
Midnapore 87.32 22.42|1025 Sultanato de Bengala (dinastia Ilyas Sha;1037 Sultanato de Bengala (dinastia Ilyas Sha;1049 Sultanato de Bengala (dinastia Ilyas Sha
Altenburg 12.43 50.99|1025 Landgraviato da Turíngia (Guilherme III);1037 Landgraviato da Turíngia (Guilherme III);1049 Landgraviato da Turíngia (Guilherme III)
Gota 10.7 50.95|1025 Landgraviato da Turíngia (Guilherme III);1037 Landgraviato da Turíngia (Guilherme III);1049 Landgraviato da Turíngia (Guilherme III)
Farrukhabad 79.58 27.40|1025 Sultanato de Jaunpur (Sharqi);1037 Sultanato de Jaunpur (Sharqi);1049 Sultanato de Jaunpur (Sharqi)
Lucknow 80.95 26.85|1025 Sultanato de Jaunpur (Sharqi);1037 Sultanato de Jaunpur (Sharqi);1049 Sultanato de Jaunpur (Sharqi)
Varanasi 83.0 25.32|1025 Sultanato de Jaunpur (Sharqi);1037 Sultanato de Jaunpur (Sharqi);1049 Sultanato de Jaunpur (Sharqi)
Dorogobuzh 33.3 54.91|1025 Grão-Ducado da Lituânia;1037 Grão-Ducado da Lituânia;1049 Grão-Ducado da Lituânia
Starodub 32.77 52.59|1025 Grão-Ducado da Lituânia;1037 Grão-Ducado da Lituânia;1049 Grão-Ducado da Lituânia
Baturyn 32.88 51.34|1025 Grão-Ducado da Lituânia;1037 Grão-Ducado da Lituânia;1049 Grão-Ducado da Lituânia
Hlukhiv 33.91 51.68|1025 Grão-Ducado da Lituânia;1037 Grão-Ducado da Lituânia;1049 Grão-Ducado da Lituânia
São_Petersburgo 30.35 59.93|1025 República de Novgorod;1037 República de Novgorod;1049 República de Novgorod
Merano 11.16 46.67|1025 Tirol e Áustria Anterior (Sigismundo);1037 Tirol e Áustria Anterior (Sigismundo);1049 Tirol e Áustria Anterior (Sigismundo)
Ahmadnagar 74.74 19.1|1025 Sultanato Bahmânida;1037 Sultanato Bahmânida;1049 Sultanato Bahmânida
Kuwait 47.98 29.37|1025 Costa do Cuaite (tribos árabes);1037 Costa do Cuaite (tribos árabes);1049 Costa do Cuaite (tribos árabes)
Port_of_Spain -61.51 10.65|1025 Povos indígenas;1037 Povos indígenas;1049 Povos indígenas
Cirebon 108.56 -6.71|1025 Reino da Sunda (Pajajaran);1037 Reino da Sunda (Pajajaran);1049 Reino da Sunda (Pajajaran)
Port-de-Paix -72.83 19.92|1025 Hispaniola (cacicados taínos);1037 Hispaniola (cacicados taínos);1049 Hispaniola (cacicados taínos)
Cap-Haïtien -72.2 19.76|1025 Hispaniola (cacicados taínos);1037 Hispaniola (cacicados taínos);1049 Hispaniola (cacicados taínos)
Porto_Príncipe -72.34 18.54|1025 Hispaniola (cacicados taínos);1037 Hispaniola (cacicados taínos);1049 Hispaniola (cacicados taínos)
Pune 73.86 18.52|1025 Sultanato Bahmânida;1037 Sultanato Bahmânida;1049 Sultanato Bahmânida
Nashik 73.79 20.0|1025 Sultanato Bahmânida;1037 Sultanato Bahmânida;1049 Sultanato Bahmânida
Raigad 73.44 18.23|1025 Sultanato Bahmânida;1037 Sultanato Bahmânida;1049 Sultanato Bahmânida
Porto_Longone 10.4 42.77|1025 Coroa de Aragão;1037 Coroa de Aragão;1049 Coroa de Aragão
Golmud 94.9 36.4|1025 Kokonor (tibetanos e mongóis locais);1037 Kokonor (tibetanos e mongóis locais);1049 Kokonor (tibetanos e mongóis locais)
Lefkada 20.7 38.75|1025 Condado Palatino de Cefalônia e Zacinto ;1037 Condado Palatino de Cefalônia e Zacinto ;1049 Condado Palatino de Cefalônia e Zacinto 
Urga 106.9 47.92|1025 Yuan do Norte (mongóis do norte);1037 Yuan do Norte (mongóis do norte);1049 Yuan do Norte (mongóis do norte)
Lêucade 20.7 38.83|1025 Condado Palatino de Cefalônia e Zacinto ;1037 Condado Palatino de Cefalônia e Zacinto ;1049 Condado Palatino de Cefalônia e Zacinto 
Mahón 4.26 39.88|1025 Coroa de Aragão;1037 Coroa de Aragão;1049 Coroa de Aragão
Orbetello 11.21 42.46|1025 Coroa de Aragão;1037 Coroa de Aragão;1049 Coroa de Aragão
Imotski 17.21 43.45|1025 Reino da Hungria;1037 Reino da Hungria;1049 Reino da Hungria
San_Sebastián -1.98 43.32|1025 Coroa de Castela;1037 Coroa de Castela;1049 Coroa de Castela
Sambalpur 83.97 21.47|1025 Reino de Patna (chauhans);1037 Reino de Patna (chauhans);1049 Reino de Patna (chauhans)
Balangir 83.49 20.72|1025 Reino de Patna (chauhans);1037 Reino de Patna (chauhans);1049 Reino de Patna (chauhans)
Nsawam -0.35 5.81|1025 Acãs de Akwamu (chefias);1037 Acãs de Akwamu (chefias);1049 Acãs de Akwamu (chefias)
Nagpur 79.09 21.15|1025 Chefias gonds de Deogarh;1037 Chefias gonds de Deogarh;1049 Chefias gonds de Deogarh
Katmandu 85.32 27.71|1025 Reino Malla (Yaksha Malla);1037 Reino Malla (Yaksha Malla);1049 Reino Malla (Yaksha Malla)
Kherson 32.61 46.64|1025 Campos Selvagens (estepe);1037 Campos Selvagens (estepe);1049 Campos Selvagens (estepe)
Santo_Domingo -69.9 18.48|1025 Hispaniola (cacicados taínos);1037 Hispaniola (cacicados taínos);1049 Hispaniola (cacicados taínos)
Varsóvia 21.01 52.23|1025 Ducado da Mas;1037 Ducado da Mas;1049 Ducado da Mas
Faenza 11.88 44.29|1025 Faenza;1037 Faenza;1049 Faenza
Módena 10.93 44.65|1025 Ducado de;1037 Ducado de;1049 Ducado de
Tournai 3.39 50.61|1025 Reino da França;1037 Reino da França;1049 Reino da França
Groninga 6.57 53.22|1025 Groninga e;1037 Groninga e;1049 Groninga e
Utrecht 5.12 52.09|1025 Principado-Bispado de Utr;1037 Principado-Bispado de Utr;1049 Principado-Bispado de Utr
Basileia 7.59 47.55|1025 Cidade Livre;1037 Cidade Livre;1049 Cidade Livre
Lugano 8.95 46.01|1025 Ducado de Milão;1037 Ducado de Milão;1049 Ducado de Milão
Kufstein 12.17 47.58|1025 Ducado da Baviera-Lan;1037 Ducado da Baviera-Lan;1049 Ducado da Baviera-Lan
Cleves 6.14 51.79|1025 Ducado de Cle;1037 Ducado de Cle;1049 Ducado de Cle
Düsseldorf 6.78 51.23|1025 Ducados de Jülich e;1037 Ducados de Jülich e;1049 Ducados de Jülich e
Marrakech -7.99 31.63|1025 Emirado de Mar;1037 Emirado de Mar;1049 Emirado de Mar
Orã -0.64 35.7|1025 Reino Zia;1037 Reino Zia;1049 Reino Zia
Constantina 6.61 36.36|1025 Reino Haf;1037 Reino Haf;1049 Reino Haf
Meca 39.83 21.42|1025 Xerifado de Meca (vas;1037 Xerifado de Meca (vas;1049 Xerifado de Meca (vas
Maraş 36.93 37.58|1025 Beilhique de Dul;1037 Beilhique de Dul;1049 Beilhique de Dul
Astracã 48.03 46.35|1025 Grande Horda;1037 Grande Horda;1049 Grande Horda
Chanderi 78.14 24.71|1025 Sultanato de Mal;1037 Sultanato de Mal;1049 Sultanato de Mal
Mandu 75.4 22.36|1025 Sultanato de Mal;1037 Sultanato de Mal;1049 Sultanato de Mal
Golconda 78.4 17.38|1025 Sultanato Bah;1037 Sultanato Bah;1049 Sultanato Bah
Sadiya 95.67 27.83|1025 Reino Chu;1037 Reino Chu;1049 Reino Chu
Kalutara 79.96 6.58|1025 Reino de Kotte;1037 Reino de Kotte;1049 Reino de Kotte
Ratnapura 80.4 6.68|1025 Reino de Kotte;1037 Reino de Kotte;1049 Reino de Kotte
Toungoo 96.43 18.94|1025 Reino de Ava;1037 Reino de Ava;1049 Reino de Ava
Pegu 96.48 17.34|1025 Reino de Han;1037 Reino de Han;1049 Reino de Han
Johor Bahru 103.74 1.5|1025 Sultanato de Mal;1037 Sultanato de Mal;1049 Sultanato de Mal
Pasai 97.15 5.1|1025 Reinos do nor;1037 Reinos do nor;1049 Reinos do nor
Muscat 58.55 23.55|1025 Reino de Orm;1037 Reino de Orm;1049 Reino de Orm
Manama 50.55 26.15|1025 Bahrein (Sul;1037 Bahrein (Sul;1049 Bahrein (Sul
Saná 44.2 15.35|1025 Imamato;1037 Imamato;1049 Imamato
Soba 32.68 15.52|1025 Reino de Aló;1037 Reino de Aló;1049 Reino de Aló
Tzintzuntzan -101.58 19.63|1025 Reino Pur;1037 Reino Pur;1049 Reino Pur
Mérida (T'hó) -89.62 20.97|1025 Chakán;1037 Chakán;1049 Chakán
Chichén -88.57 20.68|1025 Cupul;1037 Cupul;1049 Cupul
Chetumal -88.3 18.5|1025 Chetumal;1037 Chetumal;1049 Chetumal
Quito -78.51 -0.22|1025 Império Inca;1037 Império Inca;1049 Império Inca
Lima -77.03 -12.05|1025 Império Inca;1037 Império Inca;1049 Império Inca
Camerino 13.07 43.14|1025 Senhorio de Camerino;1037 Senhorio de Camerino;1049 Senhorio de Camerino
Raigama 80.1 6.7|1025 Reino de Kotte;1037 Reino de Kotte;1049 Reino de Kotte
Cidade_do_México -99.13 19.43|1025 Império Asteca;1037 Império Asteca;1049 Império Asteca
Guatemala -90.73 14.56|1025 América Central (estados maias e outros ;1037 América Central (estados maias e outros ;1049 América Central (estados maias e outros 
Santa_Marta -74.2 11.23|1025 Kogui/Kaggabba;1037 Kogui/Kaggabba;1049 Kogui/Kaggabba
Panamá -79.52 8.98|1025 Povos indígenas;1037 Povos indígenas;1049 Povos indígenas
Taungu 96.43 18.94|1025 Reino de Ava;1037 Reino de Ava;1049 Reino de Ava
Agadir -9.55 30.42|1025 Chefias do Sus;1037 Chefias do Sus;1049 Chefias do Sus
Sana 44.21 15.35|1025 Imamato zaidita do Iêmen;1037 Imamato zaidita do Iêmen;1049 Imamato zaidita do Iêmen
Providência -81.37 13.35|1025 Muíscas e outros povos indígenas;1037 Muíscas e outros povos indígenas;1049 Muíscas e outros povos indígenas
Siak 102.05 0.8|1025 Sultanato de Malaca;1037 Sultanato de Malaca;1049 Sultanato de Malaca
Orenburg 55.1 51.77|1025 Grande Horda Nogai;1037 Grande Horda Nogai;1049 Grande Horda Nogai
Kuala_Selangor 101.28 3.33|1025 Sultanato de Malaca;1037 Sultanato de Malaca;1049 Sultanato de Malaca
Roatán -86.53 16.33|1025 América Central (estados maias e outros ;1037 América Central (estados maias e outros ;1049 América Central (estados maias e outros 
Bejaia 5.07 36.75|1025 Reino Haféssida de Túnis;1037 Reino Haféssida de Túnis;1049 Reino Haféssida de Túnis
Galle 80.22 6.06|1025 Reino de Kotte;1037 Reino de Kotte;1049 Reino de Kotte
Hyderabad-Sind 68.37 25.39|1025 Sind (dinastia Samma);1037 Sind (dinastia Samma);1049 Sind (dinastia Samma)
Ormuz 56.46 27.09|1025 Reino de Ormuz;1037 Reino de Ormuz;1049 Reino de Ormuz
Mossuril 40.6 -14.95|1025 Povos bantos;1037 Povos bantos;1049 Povos bantos
Marraquexe_45 -7.99 31.63|1025 Emirado de Marraquexe (Hintata);1037 Emirado de Marraquexe (Hintata);1049 Emirado de Marraquexe (Hintata)
Sulzbach 11.75 49.5|1025 Ducado da Baviera-Landshut;1037 Ducado da Baviera-Landshut;1049 Ducado da Baviera-Landshut
Elista 44.27 46.31|1025 Grande Horda;1037 Grande Horda;1049 Grande Horda
Mascate 58.55 23.6|1025 Reino de Ormuz;1037 Reino de Ormuz;1049 Reino de Ormuz
Kingston_Jamaica -76.8 18.02|1025 Jamaica (taínos);1037 Jamaica (taínos);1049 Jamaica (taínos)
Skradin 15.93 43.82|1025 Reino da Hungria;1037 Reino da Hungria;1049 Reino da Hungria
Neuburg 11.18 48.73|1025 Ducado da Baviera-Landshut;1037 Ducado da Baviera-Landshut;1049 Ducado da Baviera-Landshut
Cochim 76.26 9.95|1025 Reino de Cochim;1037 Reino de Cochim;1049 Reino de Cochim
Quilon 76.6 8.9|1025 Principados do centro do Kerala (Kayamku;1037 Principados do centro do Kerala (Kayamku;1049 Principados do centro do Kerala (Kayamku
Pungo_Andongo 15.58 -9.67|1025 Povos bantos;1037 Povos bantos;1049 Povos bantos
São_Tomé_de_Meliapor 80.25 13.02|1025 Império de Vijayanagara;1037 Império de Vijayanagara;1049 Império de Vijayanagara
Nojpetén -89.89 16.93|1025 América Central (estados maias e outros ;1037 América Central (estados maias e outros ;1049 América Central (estados maias e outros 
Machilipatnam 81.14 16.19|1025 Reino de Orissa (Gajapati);1037 Reino de Orissa (Gajapati);1049 Reino de Orissa (Gajapati)
Rasht 49.58 37.28|1025 Principados do Cáspio (Gilan e Mazandara;1037 Principados do Cáspio (Gilan e Mazandara;1049 Principados do Cáspio (Gilan e Mazandara
Ouidah 2.09 6.4|1025 Chefias huedás (Savi);1037 Chefias huedás (Savi);1049 Chefias huedás (Savi)
Tiberíades 35.53 32.79|1025 Sultanato Mameluco;1037 Sultanato Mameluco;1049 Sultanato Mameluco
Haifa 34.99 32.82|1025 Sultanato Mameluco;1037 Sultanato Mameluco;1049 Sultanato Mameluco
Girga 31.89 26.34|1025 Sultanato Mameluco;1037 Sultanato Mameluco;1049 Sultanato Mameluco
Mulhouse 7.34 47.75|1025 Cidade Livre Imperial de Mulhouse;1037 Cidade Livre Imperial de Mulhouse;1049 Cidade Livre Imperial de Mulhouse
El_Jadida -8.5 33.25|1025 Emirado de Marraquexe (Hintata);1037 Emirado de Marraquexe (Hintata);1049 Emirado de Marraquexe (Hintata)
Sennar 33.57 13.55|1025 Reino de Alódia (Soba);1037 Reino de Alódia (Soba);1049 Reino de Alódia (Soba)
El_Obeid 30.22 13.18|1025 Reino de Alódia (Soba);1037 Reino de Alódia (Soba);1049 Reino de Alódia (Soba)
Bratislava 17.11 48.15|1025 Reino da Hun;1037 Reino da Hun;1049 Reino da Hun
Bender 29.48 46.83|1025 Principado da Mol;1037 Principado da Mol;1049 Principado da Mol
Náuplia 22.8 37.57|1025 República de Ven;1037 República de Ven;1049 República de Ven
Naxos 25.45 37.07|1025 Ducado de Naxos;1037 Ducado de Naxos;1049 Ducado de Naxos
Casale 8.45 45.13|1025 Marquesado de Mon;1037 Marquesado de Mon;1049 Marquesado de Mon
Chambéry 5.92 45.57|1025 Ducado de Sab;1037 Ducado de Sab;1049 Ducado de Sab
Genebra 6.14 46.2|1025 Principado-Bispado de Gen;1037 Principado-Bispado de Gen;1049 Principado-Bispado de Gen
Nantes -1.55 47.22|1025 Ducado da Bre;1037 Ducado da Bre;1049 Ducado da Bre
Constança 9.18 47.685|1025 Cidade Livre Imperial de Con;1037 Cidade Livre Imperial de Con;1049 Cidade Livre Imperial de Con
Shamakhi 48.64 40.63|1025 Xirvan;1037 Xirvan;1049 Xirvan
Hampi 76.46 15.34|1025 Império de Vij;1037 Império de Vij;1049 Império de Vij
Ava 95.98 21.86|1025 Reino de Ava;1037 Reino de Ava;1049 Reino de Ava
Montevidéu -56.1 -34.7|1025 Charruas;1037 Charruas;1049 Charruas
Corrientes -58.7 -27.6|1025 Charruas;1037 Charruas;1049 Charruas
Salto -57.5 -31.4|1025 Charruas;1037 Charruas;1049 Charruas
Pinerolo 7.33 44.88|1025 Ducado de Saboia;1037 Ducado de Saboia;1049 Ducado de Saboia
Gex 6.06 46.33|1025 Ducado de Saboia;1037 Ducado de Saboia;1049 Ducado de Saboia
Thonon 6.48 46.37|1025 Ducado de Saboia;1037 Ducado de Saboia;1049 Ducado de Saboia
Szigetvár 17.8 46.05|1025 Reino da Hungria;1037 Reino da Hungria;1049 Reino da Hungria
La_Goleta 10.305 36.818|1025 Reino Haféssida de Túnis;1037 Reino Haféssida de Túnis;1049 Reino Haféssida de Túnis
Vilcabamba -73.2 -12.9|1025 Império Inca;1037 Império Inca;1049 Império Inca
Salvador -38.5 -12.97|1025 Povos indígenas;1037 Povos indígenas;1049 Povos indígenas
Bourg 5.23 46.2|1025 Ducado de Saboia;1037 Ducado de Saboia;1049 Ducado de Saboia
Fiľakovo 19.82 48.27|1025 Reino da Hungria;1037 Reino da Hungria;1049 Reino da Hungria
Bourg-en-Bresse 5.23 46.2|1025 Ducado de Saboia;1037 Ducado de Saboia;1049 Ducado de Saboia
Brașov 25.6 45.65|1025 Reino da Hungria;1037 Reino da Hungria;1049 Reino da Hungria
Yangon 96.15 16.8|1025 Reino de Hanthawaddy (Pegu);1037 Reino de Hanthawaddy (Pegu);1049 Reino de Hanthawaddy (Pegu)
Lučenec_Sul 19.66 48.2|1025 Reino da Hungria;1037 Reino da Hungria;1049 Reino da Hungria
Košice 21.26 48.72|1025 Reino da Hungria;1037 Reino da Hungria;1049 Reino da Hungria
Palmares -36.05 -9.17|1025 Povos indígenas;1037 Povos indígenas;1049 Povos indígenas
Jacarta 106.83 -6.18|1025 Reino da Sunda (Pajajaran);1037 Reino da Sunda (Pajajaran);1049 Reino da Sunda (Pajajaran)
Karlsruhe 8.4 49.01|1025 Margraviato de Baden;1037 Margraviato de Baden;1049 Margraviato de Baden
Kassa_Košice 21.26 48.72|1025 Reino da Hungria;1037 Reino da Hungria;1049 Reino da Hungria
Satu_Mare 22.88 47.79|1025 Reino da Hungria;1037 Reino da Hungria;1049 Reino da Hungria
Fenestrelle 7.05 45.04|1025 Ducado de Saboia;1037 Ducado de Saboia;1049 Ducado de Saboia
Lugoj 21.9 45.69|1025 Reino da Hungria;1037 Reino da Hungria;1049 Reino da Hungria
Debrecen 21.63 47.53|1025 Reino da Hungria;1037 Reino da Hungria;1049 Reino da Hungria
Bahawalpur 71.68 29.4|1025 Sultanato de Multan (Langah);1037 Sultanato de Multan (Langah);1049 Sultanato de Multan (Langah)
Serang 106.15 -6.15|1025 Reino da Sunda (Pajajaran);1037 Reino da Sunda (Pajajaran);1049 Reino da Sunda (Pajajaran)
Nagykanizsa 16.99 46.45|1025 Reino da Hungria;1037 Reino da Hungria;1049 Reino da Hungria
Vác 19.13 47.78|1025 Reino da Hungria;1037 Reino da Hungria;1049 Reino da Hungria
Şamaxı 48.64 40.63|1025 Xirvan (xirvanxás);1037 Xirvan (xirvanxás);1049 Xirvan (xirvanxás)
Rastatt 8.2 48.86|1025 Margraviato de Baden;1037 Margraviato de Baden;1049 Margraviato de Baden
Cao_Bằng 106.26 22.67|1025 Đại Việt (dinastia Lê);1037 Đại Việt (dinastia Lê);1049 Đại Việt (dinastia Lê)
Hue 107.59 16.46|1025 Đại Việt (dinastia Lê);1037 Đại Việt (dinastia Lê);1049 Đại Việt (dinastia Lê)
Kinsale -8.52 51.71|1025 Senhorio da Irlanda (Inglaterra);1037 Senhorio da Irlanda (Inglaterra);1049 Senhorio da Irlanda (Inglaterra)
Nijni_Novgorod 44.0 56.33|1025 Grão-Principado de Moscou;1037 Grão-Principado de Moscou;1049 Grão-Principado de Moscou
Budapeste_46 19.04 47.5|1025 Reino da Hungria;1037 Reino da Hungria;1049 Reino da Hungria
Recife -34.93 -8.06|1025 Povos indígenas;1037 Povos indígenas;1049 Povos indígenas
Stralsund 13.08 54.31|1025 Ducado da Pomerânia;1037 Ducado da Pomerânia;1049 Ducado da Pomerânia
Kołobrzeg 15.6 54.15|1025 Ducado da Pomerânia;1037 Ducado da Pomerânia;1049 Ducado da Pomerânia
Lębork 17.75 54.54|1025 Ducado da Pomerânia;1037 Ducado da Pomerânia;1049 Ducado da Pomerânia
Gryfino_leste 14.6 53.25|1025 Ducado da Pomerânia;1037 Ducado da Pomerânia;1049 Ducado da Pomerânia
Sedan 4.94 49.7|1025 Senhorio de Sedan;1037 Senhorio de Sedan;1049 Senhorio de Sedan
Limerick -8.6 52.65|1025 Senhorio da Irlanda (Inglaterra);1037 Senhorio da Irlanda (Inglaterra);1049 Senhorio da Irlanda (Inglaterra)
Belize -88.2 17.5|1025 Dzuluinicob (província maia);1037 Dzuluinicob (província maia);1049 Dzuluinicob (província maia)
Budapeste_45 19.04 47.5|1025 Reino da Hungria;1037 Reino da Hungria;1049 Reino da Hungria
Bratislava_45 17.11 48.17|1025 Reino da Hungria;1037 Reino da Hungria;1049 Reino da Hungria
Nagapattinam 79.83 10.77|1025 Império de Vijayanagara;1037 Império de Vijayanagara;1049 Império de Vijayanagara
Philippeville 4.54 50.2|1025 Principado-Bispado de Liège;1037 Principado-Bispado de Liège;1049 Principado-Bispado de Liège
Mariembourg 4.52 50.1|1025 Principado-Bispado de Liège;1037 Principado-Bispado de Liège;1049 Principado-Bispado de Liège
Komárno 18.13 47.76|1025 Reino da Hungria;1037 Reino da Hungria;1049 Reino da Hungria
Mumbai 72.88 19.07|1025 Sultanato de Guzerate;1037 Sultanato de Guzerate;1049 Sultanato de Guzerate
Padang 100.4 -0.93|1025 Reino de Pagaruyung (Minangkabau);1037 Reino de Pagaruyung (Minangkabau);1049 Reino de Pagaruyung (Minangkabau)
Colônia_do_Sacramento -57.75 -34.42|1025 Charruas, chanás e guaranis;1037 Charruas, chanás e guaranis;1049 Charruas, chanás e guaranis
Bratislava_44 17.11 48.15|1025 Reino da Hungria;1037 Reino da Hungria;1049 Reino da Hungria
Neuchâtel 6.93 47.0|1025 Condado de Neuchâtel;1037 Condado de Neuchâtel;1049 Condado de Neuchâtel
Caracas -66.9 10.48|1025 Povos indígenas;1037 Povos indígenas;1049 Povos indígenas
Rosário -60.65 -32.95|1025 Puelmapu (mapuches, ranqueles e tehuelch;1037 Puelmapu (mapuches, ranqueles e tehuelch;1049 Puelmapu (mapuches, ranqueles e tehuelch
Brod 18.0 45.1|1025 Reino da Hungria;1037 Reino da Hungria;1049 Reino da Hungria
Thane 72.97 19.2|1025 Sultanato de Guzerate;1037 Sultanato de Guzerate;1049 Sultanato de Guzerate
Bassein 72.83 19.37|1025 Sultanato de Guzerate;1037 Sultanato de Guzerate;1049 Sultanato de Guzerate
Santo_Ângelo -54.26 -28.3|1025 Charruas, chanás e guaranis;1037 Charruas, chanás e guaranis;1049 Charruas, chanás e guaranis
Rivera -55.55 -30.9|1025 Charruas, chanás e guaranis;1037 Charruas, chanás e guaranis;1049 Charruas, chanás e guaranis
Masoller -55.19 -31.16|1025 Charruas, chanás e guaranis;1037 Charruas, chanás e guaranis;1049 Charruas, chanás e guaranis
Encarnação -55.87 -27.3|1025 Mbya;1037 Mbya;1049 Mbya
Gondar 37.46 12.6|1025 Abissínia;1037 Abissínia;1049 Abissínia
Quelimane 36.89 -17.88|1025 Povos bantos;1037 Povos bantos;1049 Povos bantos
Antananarivo 47.52 -18.91|1025 Chefias merinas;1037 Chefias merinas;1049 Chefias merinas
La_Paz -68.15 -16.5|1025 Império Inca;1037 Império Inca;1049 Império Inca
Cēsis 25.27 57.31|1025 Livônia (Ordem;1037 Livônia (Ordem;1049 Livônia (Ordem
Jelgava 23.72 56.65|1025 Livônia (Ordem;1037 Livônia (Ordem;1049 Livônia (Ordem
Kazan 49.12 55.79|1025 Canato de Caz;1037 Canato de Caz;1049 Canato de Caz
Ufa 55.97 54.74|1025 Bashk;1037 Bashk;1049 Bashk
Dithmarschen_Heide 9.1 54.2|1025 República de Dith;1037 República de Dith;1049 República de Dith
Kassel 9.48 51.31|1025 Landgraviato de Hesse;1037 Landgraviato de Hesse;1049 Landgraviato de Hesse
Jever 7.9 53.57|1025 Senhorio de Jever;1037 Senhorio de Jever;1049 Senhorio de Jever
Metz 6.18 49.12|1025 Bispados de Metz;1037 Bispados de Metz;1049 Bispados de Metz
Montalcino 11.49 43.06|1025 República de Siena;1037 República de Siena;1049 República de Siena
Quios 26.1 38.37|1025 Quios;1037 Quios;1049 Quios
Ulcinj 19.21 41.93|1025 República de Ven;1037 República de Ven;1049 República de Ven
Colombo 79.86 6.93|1025 Reino de Kotte/Ceilão;1037 Reino de Kotte/Ceilão;1049 Reino de Kotte/Ceilão
Kotte 79.9 6.89|1025 Reino de Kotte;1037 Reino de Kotte;1049 Reino de Kotte
Mrauk-U 93.19 20.59|1025 Reino de Mrauk;1037 Reino de Mrauk;1049 Reino de Mrauk
Chiang_Mai 98.98 18.79|1025 Reino de Lan Na;1037 Reino de Lan Na;1049 Reino de Lan Na
Ayutthaya 100.57 14.35|1025 Reino de Ayutthaya (Sião);1037 Reino de Ayutthaya (Sião);1049 Reino de Ayutthaya (Sião)
Vientiane 102.6 17.97|1025 Reino de Lan Xang;1037 Reino de Lan Xang;1049 Reino de Lan Xang
Mombaça 39.60 -3.95|1025 Sultanato de Mom;1037 Sultanato de Mom;1049 Sultanato de Mom
Gao -0.04 16.27|1025 Império Songai;1037 Império Songai;1049 Império Songai
Temuco -72.6 -38.74|1025 Wallmapu;1037 Wallmapu;1049 Wallmapu
Ehrenbreitstein 7.615 50.365|1025 Eleitorado de Tré;1037 Eleitorado de Tré;1049 Eleitorado de Tré
Reval 24.75 59.44|1025 Livônia (Ordem Teutônica);1037 Livônia (Ordem Teutônica);1049 Livônia (Ordem Teutônica)
Põltsamaa 25.97 58.65|1025 Livônia (Ordem Teutônica);1037 Livônia (Ordem Teutônica);1049 Livônia (Ordem Teutônica)
Udaipur 73.71 24.58|1025 Reinos rajputes (Mewar, Marwar, Amber e ;1037 Reinos rajputes (Mewar, Marwar, Amber e ;1049 Reinos rajputes (Mewar, Marwar, Amber e 
Angol -72.7 -37.8|1025 Wallmapu (mapuches independentes);1037 Wallmapu (mapuches independentes);1049 Wallmapu (mapuches independentes)
Pärnu 24.5 58.39|1025 Bispado de Ösel-Wiek;1037 Bispado de Ösel-Wiek;1049 Bispado de Ösel-Wiek
Amboina 128.18 -3.7|1025 Molucas (Ternate, Tidore e outros);1037 Molucas (Ternate, Tidore e outros);1049 Molucas (Ternate, Tidore e outros)
Mergui 98.6 12.44|1025 Reino de Ayutthaya (Sião);1037 Reino de Ayutthaya (Sião);1049 Reino de Ayutthaya (Sião)
Osorno -73.14 -40.57|1025 Wallmapu (mapuches independentes);1037 Wallmapu (mapuches independentes);1049 Wallmapu (mapuches independentes)
Mirandola 11.07 44.89|1025 Condado de Mirandola;1037 Condado de Mirandola;1049 Condado de Mirandola
Savanur 75.33 14.97|1025 Império de Vijayanagara;1037 Império de Vijayanagara;1049 Império de Vijayanagara
Lassa 91.1 29.65|1025 Tibete (Rinpungpa);1037 Tibete (Rinpungpa);1049 Tibete (Rinpungpa)
Gingee 79.42 12.25|1025 Império de Vijayanagara;1037 Império de Vijayanagara;1049 Império de Vijayanagara
Vellore 79.13 12.92|1025 Império de Vijayanagara;1037 Império de Vijayanagara;1049 Império de Vijayanagara
Vinnytsia 28.47 49.23|1025 Grão-Ducado da Lituânia;1037 Grão-Ducado da Lituânia;1049 Grão-Ducado da Lituânia
Kolar 78.13 13.14|1025 Império de Vijayanagara;1037 Império de Vijayanagara;1049 Império de Vijayanagara
Chyhyryn 32.66 49.08|1025 Grão-Ducado da Lituânia;1037 Grão-Ducado da Lituânia;1049 Grão-Ducado da Lituânia
Bratslav 28.94 48.82|1025 Grão-Ducado da Lituânia;1037 Grão-Ducado da Lituânia;1049 Grão-Ducado da Lituânia
Bila_Tserkva 30.11 49.8|1025 Grão-Ducado da Lituânia;1037 Grão-Ducado da Lituânia;1049 Grão-Ducado da Lituânia
Kyiv 30.52 50.45|1025 Grão-Ducado da Lituânia;1037 Grão-Ducado da Lituânia;1049 Grão-Ducado da Lituânia
Poltava 34.55 49.59|1025 Grão-Ducado da Lituânia;1037 Grão-Ducado da Lituânia;1049 Grão-Ducado da Lituânia
Madras 80.27 13.08|1025 Império de Vijayanagara;1037 Império de Vijayanagara;1049 Império de Vijayanagara
Gurramkonda 78.58 13.78|1025 Império de Vijayanagara;1037 Império de Vijayanagara;1049 Império de Vijayanagara
Kadapa 78.82 14.47|1025 Império de Vijayanagara;1037 Império de Vijayanagara;1049 Império de Vijayanagara
Arcot 79.33 12.9|1025 Império de Vijayanagara;1037 Império de Vijayanagara;1049 Império de Vijayanagara
Mangalore 74.86 12.88|1025 Império de Vijayanagara;1037 Império de Vijayanagara;1049 Império de Vijayanagara
Hofuf 49.58 25.38|1025 Tribos árabes;1037 Tribos árabes;1049 Tribos árabes
Ramanathapuram 78.83 9.37|1025 Império de Vijayanagara;1037 Império de Vijayanagara;1049 Império de Vijayanagara
Nikopol 34.4 47.57|1025 Campos Selvagens (estepe);1037 Campos Selvagens (estepe);1049 Campos Selvagens (estepe)
Surat 72.83 21.2|1025 Sultanato de Guzerate;1037 Sultanato de Guzerate;1049 Sultanato de Guzerate
Bharuch 72.99 21.7|1025 Sultanato de Guzerate;1037 Sultanato de Guzerate;1049 Sultanato de Guzerate
Savannah -81.09 32.08|1025 Chefias mississipianas (Coosa e outras);1037 Chefias mississipianas (Coosa e outras);1049 Chefias mississipianas (Coosa e outras)
Pensacola -87.2 30.42|1025 None;1037 None;1049 None
Rajpipla 73.5 21.87|1025 Sultanato de Guzerate;1037 Sultanato de Guzerate;1049 Sultanato de Guzerate
Jaipur 75.79 26.91|1025 Reinos rajputes (Mewar, Marwar, Amber e ;1037 Reinos rajputes (Mewar, Marwar, Amber e ;1049 Reinos rajputes (Mewar, Marwar, Amber e 
Tiruchirappalli 78.7 10.8|1025 Império de Vijayanagara;1037 Império de Vijayanagara;1049 Império de Vijayanagara
Karikal 79.83 10.92|1025 Império de Vijayanagara;1037 Império de Vijayanagara;1049 Império de Vijayanagara
Mysore 76.64 12.3|1025 Império de Vijayanagara;1037 Império de Vijayanagara;1049 Império de Vijayanagara
Bednur 75.03 13.82|1025 Império de Vijayanagara;1037 Império de Vijayanagara;1049 Império de Vijayanagara
Gorkha 84.63 28.0|1025 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1037 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1049 Reinos Chaubisi (Lamjung, Tanahun, Palpa
Chitradurga 76.4 14.23|1025 Império de Vijayanagara;1037 Império de Vijayanagara;1049 Império de Vijayanagara
Montgomery -86.3 32.38|1025 Chefias mississipianas (Coosa e outras);1037 Chefias mississipianas (Coosa e outras);1049 Chefias mississipianas (Coosa e outras)
Mendoza -68.84 -32.89|1025 Puelmapu (mapuches, ranqueles e tehuelch;1037 Puelmapu (mapuches, ranqueles e tehuelch;1049 Puelmapu (mapuches, ranqueles e tehuelch
Akhaltsikhe 42.98 41.64|1025 Atabegado;1037 Atabegado;1049 Atabegado
Burhanpur 76.23 21.31|1025 Sultanato de Kha;1037 Sultanato de Kha;1049 Sultanato de Kha
Luanda 13.24 -8.84|1025 Reino do Congo;1037 Reino do Congo;1049 Reino do Congo
San_Luis_Potosí -100.98 22.15|1025 Grande Chich;1037 Grande Chich;1049 Grande Chich
Aquisgrano_Rheinberg 6.6 51.55|1025 Eleitorado de Col;1037 Eleitorado de Col;1049 Eleitorado de Col
Göttingen 9.93 51.53|1025 Principado de Cal;1037 Principado de Cal;1049 Principado de Cal
Osterode 10.25 51.73|1025 Principado de Gru;1037 Principado de Gru;1049 Principado de Gru
Rheinberg 6.6 51.55|1025 Eleitorado de Colônia;1037 Eleitorado de Colônia;1049 Eleitorado de Colônia
Hetu_Ala 124.87 41.7|1025 Tribos jurchéns;1037 Tribos jurchéns;1049 Tribos jurchéns
Hanôver 9.73 52.37|1025 Principado de Calenberg-Göttingen;1037 Principado de Calenberg-Göttingen;1049 Principado de Calenberg-Göttingen
Bogor 106.8 -6.6|1025 Reino da Sunda (Pajajaran);1037 Reino da Sunda (Pajajaran);1049 Reino da Sunda (Pajajaran)
Olivença -7.1 38.68|1025 Reino de Portugal;1037 Reino de Portugal;1049 Reino de Portugal
Fort-Dauphin 46.98 -25.0|1025 Povos e chefias de Madagascar;1037 Povos e chefias de Madagascar;1049 Povos e chefias de Madagascar
Santa_Fé -105.94 35.69|1025 Pewa;1037 Pewa;1049 Pewa
Québec -71.21 46.81|1025 Caçadores-coletores da floresta subártic;1037 Caçadores-coletores da floresta subártic;1049 Caçadores-coletores da floresta subártic
Kumasi -1.62 6.69|1025 Estados acãs do interior;1037 Estados acãs do interior;1049 Estados acãs do interior
El_Fasher 25.35 13.63|1025 Reino Tunjur (Darfur);1037 Reino Tunjur (Darfur);1049 Reino Tunjur (Darfur)
Abomei 1.99 7.19|1025 Chefias do planalto de Abomé;1037 Chefias do planalto de Abomé;1049 Chefias do planalto de Abomé
Vercelli 8.42 45.32|1025 Ducado de Sab;1037 Ducado de Sab;1049 Ducado de Sab
Donauwörth 10.78 48.72|1025 Cidade Livre de Don;1037 Cidade Livre de Don;1049 Cidade Livre de Don
Asirgarh 76.29 21.47|1025 Sultanato de Kha;1037 Sultanato de Kha;1049 Sultanato de Kha
Agartala 91.28 23.83|1025 Reino de Trip;1037 Reino de Trip;1049 Reino de Trip
Shigatse 88.88 29.27|1025 Tibete;1037 Tibete;1049 Tibete
Tainan 120.2 23.0|1025 Povos indígenas de T/Povos aborígenes;1037 Povos indígenas de T/Povos aborígenes;1049 Povos indígenas de T/Povos aborígenes
Benguela 13.4 -12.58|1025 Povos bantos;1037 Povos bantos;1049 Povos bantos
Arguim -16.45 20.6|1025 Arguim (P;1037 Arguim (P;1049 Arguim (P
Yeniseysk 92.17 58.45|1025 Povos da Sibéria (evenques, iacutos, sam;1037 Povos da Sibéria (evenques, iacutos, sam;1049 Povos da Sibéria (evenques, iacutos, sam
Annapolis_Royal -65.4 44.75|1025 Mi'kma'ki (mi'kmaq);1037 Mi'kma'ki (mi'kmaq);1049 Mi'kma'ki (mi'kmaq)
Port_Royal_Acádia -65.5 44.75|1025 Mi'kma'ki (mi'kmaq);1037 Mi'kma'ki (mi'kmaq);1049 Mi'kma'ki (mi'kmaq)
Port_Royal -65.5 44.75|1025 Mi'kma'ki (mi'kmaq);1037 Mi'kma'ki (mi'kmaq);1049 Mi'kma'ki (mi'kmaq)
Georgetown -58.16 6.81|1025 Povos indígenas;1037 Povos indígenas;1049 Povos indígenas
Fushun 123.92 41.87|1025 Dinastia Ming;1037 Dinastia Ming;1049 Dinastia Ming
Bone 120.25 -4.54|1025 Reino de Bone;1037 Reino de Bone;1049 Reino de Bone
Frankenthal 8.35 49.53|1025 Eleitorado do Pal;1037 Eleitorado do Pal;1049 Eleitorado do Pal
Amberg 11.86 49.44|1025 Eleitorado do Palatinado;1037 Eleitorado do Palatinado;1049 Eleitorado do Palatinado
Mogúncia 8.27 50.0|1025 Eleitorado de Mog;1037 Eleitorado de Mog;1049 Eleitorado de Mog
Würzburg 9.93 49.79|1025 Principado-Bispado de W;1037 Principado-Bispado de W;1049 Principado-Bispado de W
Magdeburgo 11.63 52.13|1025 Arcebispado de Mag;1037 Arcebispado de Mag;1049 Arcebispado de Mag
Wismar 11.46 53.89|1025 Ducado de Meck;1037 Ducado de Meck;1049 Ducado de Meck
Güstrow 12.18 53.8|1025 Ducado de Meck;1037 Ducado de Meck;1049 Ducado de Meck
Bremervörde 9.14 53.48|1025 Príncipe-Arc;1037 Príncipe-Arc;1049 Príncipe-Arc
Aarhus 10.15 56.16|1025 Dinamarca-N;1037 Dinamarca-N;1049 Dinamarca-N
Tsaparang 79.67 31.48|1025 Reino de Guge;1037 Reino de Guge;1049 Reino de Guge
Kaiyuan 124.04 42.54|1025 Dinastia Ming;1037 Dinastia Ming;1049 Dinastia Ming
Jinzhou 121.13 41.1|1025 Dinastia Ming;1037 Dinastia Ming;1049 Dinastia Ming
Keelung 121.74 25.13|1025 Povos indígenas de T/Povos aborígenes;1037 Povos indígenas de T/Povos aborígenes;1049 Povos indígenas de T/Povos aborígenes
Ilha_de_Moçambique 40.72 -15.03|1025 *;1037 *;1049 *
Plymouth_MA -70.67 41.96|1025 Povos algonquinos do litoral (powhatans,;1037 Povos algonquinos do litoral (powhatans,;1049 Povos algonquinos do litoral (powhatans,
Boston -71.06 42.36|1025 Povos algonquinos do litoral (powhatans,;1037 Povos algonquinos do litoral (powhatans,;1049 Povos algonquinos do litoral (powhatans,
Nova_Amsterdã -73.98 40.75|1025 Lenapes;1037 Lenapes;1049 Lenapes
Yakutsk 129.73 62.03|1025 Povos da Sibéria (evenques, iacutos, sam;1037 Povos da Sibéria (evenques, iacutos, sam;1049 Povos da Sibéria (evenques, iacutos, sam
Landau 8.12 49.2|1025 Cidade Livre de Land;1037 Cidade Livre de Land;1049 Cidade Livre de Land
Quilengues 14.08 -14.08|1025 Povos bantos;1037 Povos bantos;1049 Povos bantos
Caconda 15.06 -13.74|1025 Povos bantos;1037 Povos bantos;1049 Povos bantos
Colmar 7.36 48.08|1025 Alsácia (bispado de Estrasburgo, Décapol;1037 Alsácia (bispado de Estrasburgo, Décapol;1049 Alsácia (bispado de Estrasburgo, Décapol
Philippsburg 8.45 49.23|1025 Principado-Bispado de Esp;1037 Principado-Bispado de Esp;1049 Principado-Bispado de Esp
Tobago -60.7 11.23|1025 Tobago (caribes);1037 Tobago (caribes);1049 Tobago (caribes)
Erfurt 11.03 50.98|1025 Cidade de E;1037 Cidade de E;1049 Cidade de E
Mannheim 8.47 49.49|1025 Eleitorado do Palatinado;1037 Eleitorado do Palatinado;1049 Eleitorado do Palatinado
Saarbrücken 7.0 49.24|1025 Condados de Nassau;1037 Condados de Nassau;1049 Condados de Nassau
Nova_York -73.95 40.72|1025 Lenapes;1037 Lenapes;1049 Lenapes
Braunau 13.04 48.26|1025 Ducado da Baviera;1037 Ducado da Baviera;1049 Ducado da Baviera
Montreal_ -73.6 45.5|1025 Caçadores-coletores da floresta subártic;1037 Caçadores-coletores da floresta subártic;1049 Caçadores-coletores da floresta subártic
Frankfurt 8.68 50.11|1025 Cidade Livre;1037 Cidade Livre;1049 Cidade Livre
Urumqi 87.6 43.8|1025 Oirates (dörbetes, torgutes, khoshut e z;1037 Oirates (dörbetes, torgutes, khoshut e z;1049 Oirates (dörbetes, torgutes, khoshut e z
Montreal -73.57 45.5|1025 Caçadores-coletores da floresta subártic;1037 Caçadores-coletores da floresta subártic;1049 Caçadores-coletores da floresta subártic
Pointe-à-Pitre -61.53 16.24|1025 Caribes;1037 Caribes;1049 Caribes
Kinmen 118.37 24.45|1025 Dinastia Ming;1037 Dinastia Ming;1049 Dinastia Ming
Hong_Kong 114.15 22.35|1025 Dinastia Ming;1037 Dinastia Ming;1049 Dinastia Ming
Palembang 104.75 -2.98|1025 Reino de Palembang;1037 Reino de Palembang;1049 Reino de Palembang
Guastalla 10.65 44.92|1025 Condado de Gua;1037 Condado de Gua;1049 Condado de Gua
Halberstadt 11.05 51.9|1025 Principado-Bispado de Halb;1037 Principado-Bispado de Halb;1049 Principado-Bispado de Halb
Dege 98.58 31.81|1025 Kham;1037 Kham;1049 Kham
Guiyang 106.7 26.6|1025 Dinastia Ming;1037 Dinastia Ming;1049 Dinastia Ming
Guilin 110.28 25.28|1025 Dinastia Ming;1037 Dinastia Ming;1049 Dinastia Ming
Zhoushan 122.1 30.05|1025 Dinastia Ming;1037 Dinastia Ming;1049 Dinastia Ming
Xiamen_45 118.1 24.5|1025 Dinastia Ming;1037 Dinastia Ming;1049 Dinastia Ming
Santa_Cruz_45 -64.75 17.73|1025 None;1037 None;1049 None
Xiamen 118.1 24.47|1025 Dinastia Ming;1037 Dinastia Ming;1049 Dinastia Ming
Santa_Cruz -64.75 17.73|1025 None;1037 None;1049 None
Bremen_Stade 9.47 53.6|1025 Príncipe-Arcebispado d;1037 Príncipe-Arcebispado d;1049 Príncipe-Arcebispado d
Nizhnekolymsk 160.9 68.5|1025 Povos da Sibéria (even;1037 Povos da Sibéria (even;1049 Povos da Sibéria (even
Castries -60.99 14.01|1025 Caribes;1037 Caribes;1049 Caribes
Richmond -77.44 37.54|1025 Povos algonquinos do l;1037 Povos algonquinos do l;1049 Povos algonquinos do l
Aberdeen -2.15 57.15|1025 Reino da Esc;1037 Reino da Esc;1049 Reino da Esc
Orange 4.81 44.14|1025 Principado de Or;1037 Principado de Or;1049 Principado de Or
Copenhague_45 12.53 55.67|1025 Dinamarca-N;1037 Dinamarca-N;1049 Dinamarca-N
Trondheim 10.4 63.4|1025 Dinamarca-N;1037 Dinamarca-N;1049 Dinamarca-N
Chita 113.5 52.05|1025 Transba;1037 Transba;1049 Transba
Ha_Tinh 105.88 18.34|1025 Đại Việt (d;1037 Đại Việt (d;1049 Đại Việt (d
Cidade_do_Cabo 18.45 -33.95|1025 Povos cois;1037 Povos cois;1049 Povos cois
Paramaribo -55.2 5.82|1025 Povos da Gui;1037 Povos da Gui;1049 Povos da Gui
Erie_PA -80.08 42.1|1025 Eries;1037 Eries;1049 Eries
Nerchinsk 116.55 51.98|1025 Transbai;1037 Transbai;1049 Transbai
Caiena -52.33 4.92|1025 Povos da Gui;1037 Povos da Gui;1049 Povos da Gui
Saint-Louis -16.5 16.03|1025 Povos e che;1037 Povos e che;1049 Povos e che
Dinant 4.92 50.255|1025 Principado-Bispado de L;1037 Principado-Bispado de L;1049 Principado-Bispado de L
Estrasburgo 7.75 48.58|1025 Cidade Livre;1037 Cidade Livre;1049 Cidade Livre
Zweibrücken 7.36 49.25|1025 Ducado do Pal;1037 Ducado do Pal;1049 Ducado do Pal
Halle 11.97 51.48|1025 Arcebispado;1037 Arcebispado;1049 Arcebispado
Brunsvique 10.52 52.27|1025 Cidade de B;1037 Cidade de B;1049 Cidade de B
Oldenburg 8.21 53.14|1025 Condado de Old;1037 Condado de Old;1049 Condado de Old
Khotyn 26.49 48.51|1025 Principado da Mol;1037 Principado da Mol;1049 Principado da Mol
Hualien 121.55 23.98|1025 Povos indígenas de T;1037 Povos indígenas de T;1049 Povos indígenas de T
Guam 144.79 13.45|1025 Guam (c;1037 Guam (c;1049 Guam (c
Filadélfia -75.17 39.98|1025 Lenapes;1037 Lenapes;1049 Lenapes
Cafayate -65.98 -26.07|1025 Vales;1037 Vales;1049 Vales
Ayawaso -0.28 5.68|1025 Reino de Acra;1037 Reino de Acra;1049 Reino de Acra
Bulawayo 28.58 -20.15|1025 Reino de Butua;1037 Reino de Butua;1049 Reino de Butua
Dubrovnik 18.1 42.65|1025 República de Rag;1037 República de Rag;1049 República de Rag
Iași 27.59 47.16|1025 Principado da Mol;1037 Principado da Mol;1049 Principado da Mol
Abakan 91.4 53.7|1025 Quirguizes;1037 Quirguizes;1049 Quirguizes
Saigon 106.7 10.78|1025 Reino do Camb;1037 Reino do Camb;1049 Reino do Camb
Havana -82.38 23.13|1025 Cuba/Capitania;1037 Cuba/Capitania;1049 Cuba/Capitania
Hotin 26.49 48.51|1025 Principado da Moldávia;1037 Principado da Moldávia;1049 Principado da Moldávia
Petropavlovsk-Kamchatski 158.65 53.02|1025 Itelmenes;1037 Itelmenes;1049 Itelmenes
Bencoolen 102.26 -3.8|1025 Sumatra;1037 Sumatra;1049 Sumatra
Lexington -84.5 38.04|1025 Vale do Ohio;1037 Vale do Ohio;1049 Vale do Ohio
Columbus -83.0 39.96|1025 Vale do Ohio;1037 Vale do Ohio;1049 Vale do Ohio
Barcelonnette 6.65 44.39|1025 Ducado de Sab;1037 Ducado de Sab;1049 Ducado de Sab
Liège 5.57 50.64|1025 Principado-Bispado de Liège;1037 Principado-Bispado de Liège;1049 Principado-Bispado de Liège
Celle 10.08 52.62|1025 Principado de Lun;1037 Principado de Lun;1049 Principado de Lun
Quedlinburg 11.15 51.79|1025 Estados men;1037 Estados men;1049 Estados men
Nordhausen 10.79 51.5|1025 Estados men;1037 Estados men;1049 Estados men
Paramushir 155.8 50.35|1025 Ainus;1037 Ainus;1049 Ainus
Simushir 152.0 47.0|1025 Ainus;1037 Ainus;1049 Ainus
Kunashir 145.9 44.15|1025 Ainus;1037 Ainus;1049 Ainus
Kythira 23.0 36.2|1025 República de Ven;1037 República de Ven;1049 República de Ven
Nassau -77.35 25.06|1025 Bahamas;1037 Bahamas;1049 Bahamas
Ha_Tien 104.49 10.38|1025 Reino do Cam;1037 Reino do Cam;1049 Reino do Cam
Champasak 105.87 14.89|1025 Reino de Lan;1037 Reino de Lan;1049 Reino de Lan
Anadyr 177.0 64.8|1025 Chukotka;1037 Chukotka;1049 Chukotka
Barnaul 83.77 53.35|1025 Altai;1037 Altai;1049 Altai
Iqaluit -68.52 63.75|1025 Inuítes;1037 Inuítes;1049 Inuítes
Kuujjuaq -68.4 58.1|1025 Innus;1037 Innus;1049 Innus
Hanau 8.92 50.13|1025 Condado de Han;1037 Condado de Han;1049 Condado de Han
Craiova 23.8 44.32|1025 Principado da Val;1037 Principado da Val;1049 Principado da Val
Trivandrum 76.94 8.52|1025 Reino de Ven;1037 Reino de Ven;1049 Reino de Ven
Bhawanipatna 83.16 19.91|1025 Reino de Kal;1037 Reino de Kal;1049 Reino de Kal
Vĩnh_Long 105.97 10.25|1025 Reino do Cam;1037 Reino do Cam;1049 Reino do Cam
Cần_Thơ 105.78 10.04|1025 Reino do Cam;1037 Reino do Cam;1049 Reino do Cam
Allada 2.15 6.66|1025 Reino de All;1037 Reino de All;1049 Reino de All
Labé -12.28 11.32|1025 Povos;1037 Povos;1049 Povos
Riad 46.72 24.63|1025 Tribos;1037 Tribos;1049 Tribos
Natchez -91.4 31.56|1025 Natchez;1037 Natchez;1049 Natchez
Vila_Boa_de_Goiás -50.14 -15.93|1025 Povos;1037 Povos;1049 Povos
Nuuk -51.74 64.18|1025 Groenlândia (in;1037 Groenlândia (in;1049 Groenlândia (in
Swellendam 20.44 -34.02|1025 Povos coi;1037 Povos coi;1049 Povos coi
Bakhchysarai 33.86 44.75|1025 Canato da Crim;1037 Canato da Crim;1049 Canato da Crim
Kottayam 76.52 9.59|1025 Principados do c;1037 Principados do c;1049 Principados do c
Ras_al-Khaimah 55.96 25.78|1025 Xeicados;1037 Xeicados;1049 Xeicados
Kyebi -0.55 6.17|1025 Estados ak;1037 Estados ak;1049 Estados ak
Rio_Grande -52.1 -32.03|1025 Povos/Charrua/Minuano;1037 Povos/Charrua/Minuano;1049 Povos/Charrua/Minuano
Nioro -9.59 15.23|1025 Povos/Tribos;1037 Povos/Tribos;1049 Povos/Tribos
Porto_Alegre -51.23 -30.03|1025 Povos;1037 Povos;1049 Povos
Syracuse -76.15 43.05|1025 Confederação Haud;1037 Confederação Haud;1049 Confederação Haud
Echota -84.2 35.5|1025 Nação Cher;1037 Nação Cher;1049 Nação Cher
Victoria_SC 55.45 -4.62|1025 */-;1037 */-;1049 */-
Port_Stanley -59.79 -51.52|1025 */-/Ilhas Mal;1037 */-/Ilhas Mal;1049 */-/Ilhas Mal
Roma 12.48 41.89|1025 Estados Papais;1037 Estados Papais;1049 Estados Papais
Salzburgo 13.04 47.8|1025 Principado-Arce;1037 Principado-Arce;1049 Principado-Arce
Nuremberg 11.08 49.45|1025 Cidade Livre Imperial de Nur;1037 Cidade Livre Imperial de Nur;1049 Cidade Livre Imperial de Nur
Hamburgo 10.0 53.55|1025 Cidade Livre;1037 Cidade Livre;1049 Cidade Livre
Melitopol 35.37 46.85|1025 Canato da Cri;1037 Canato da Cri;1049 Canato da Cri
Leh 77.58 34.16|1025 Reino de Lad;1037 Reino de Lad;1049 Reino de Lad
Bhuj 69.67 23.25|1025 Reino de Kut;1037 Reino de Kut;1049 Reino de Kut
Ranchi 85.33 23.36|1025 Chefias;1037 Chefias;1049 Chefias
Jabalpur 79.95 23.17|1025 Reino de Gar;1037 Reino de Gar;1049 Reino de Gar
Jagdalpur 82.02 19.08|1025 Reino de Bas;1037 Reino de Bas;1049 Reino de Bas
Jumla 82.18 29.27|1025 Reinos Bai;1037 Reinos Bai;1049 Reinos Bai
Almora 79.66 29.6|1025 Reino de Kum;1037 Reino de Kum;1049 Reino de Kum
Imphal 93.94 24.81|1025 Reino de Man;1037 Reino de Man;1049 Reino de Man
Bangcoc 100.5 13.75|1025 Reino de Ayu;1037 Reino de Ayu;1049 Reino de Ayu
Patani 101.27 6.87|1025 Reino de Ayu/Sultanato de Pat;1037 Reino de Ayu/Sultanato de Pat;1049 Reino de Ayu/Sultanato de Pat
Phnom_Penh 104.92 11.56|1025 Reino do Cam;1037 Reino do Cam;1049 Reino do Cam
Penang 100.33 5.41|1025 Kedah;1037 Kedah;1049 Kedah
Banyuwangi 114.37 -8.22|1025 Reino de Bla;1037 Reino de Bla;1049 Reino de Bla
Naha 127.68 26.21|1025 Reino de Ry/Reino das Ry/Ryukyu;1037 Reino de Ry/Reino das Ry/Ryukyu;1049 Reino de Ry/Reino das Ry/Ryukyu
Murzuq 13.92 25.92|1025 Fezzan;1037 Fezzan;1049 Fezzan
Kilwa 39.51 -8.96|1025 Sultanato de Kil;1037 Sultanato de Kil;1049 Sultanato de Kil
Oió 3.93 7.85|1025 Império de Oió;1037 Império de Oió;1049 Império de Oió
Kano 8.52 12.0|1025 Estados hau;1037 Estados hau;1049 Estados hau
Graaff-Reinet 24.53 -32.25|1025 Povos/Khoi/San;1037 Povos/Khoi/San;1049 Povos/Khoi/San
Chattanooga -85.31 35.05|1025 Reserva/Nação Che;1037 Reserva/Nação Che;1049 Reserva/Nação Che
San_Francisco -122.42 37.77|1025 */-;1037 */-;1049 */-
San_Diego -117.16 32.72|1025 */-;1037 */-;1049 */-
Kingston -76.79 17.97|1025 Jamaica/Índias Ocid;1037 Jamaica/Índias Ocid;1049 Jamaica/Índias Ocid
Sydney 151.21 -33.87|1025 Povos;1037 Povos;1049 Povos
Alice_Springs 133.88 -23.7|1025 Arrernte;1037 Arrernte;1049 Arrernte
Auckland 174.76 -36.85|1025 Nova Zel;1037 Nova Zel;1049 Nova Zel
Honolulu -157.86 21.31|1025 Reino/Reinos/Ilhas Hav;1037 Reino/Reinos/Ilhas Hav;1049 Reino/Reinos/Ilhas Hav
Papeete -149.57 -17.54|1025 Taiti/Reino/Povos;1037 Taiti/Reino/Povos;1049 Taiti/Reino/Povos'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in re.split(r';(?! )',r):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q in('-','*None') if x in('*','-') else q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
