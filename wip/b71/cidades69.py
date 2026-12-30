"""Prova do bloco 1075-1099: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades69.py [b69-formas.json]"""
import json,re,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b69-formas.json')); S=[s for s in S if s['y0']<=1885]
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
T='''Paris 2.35 48.86|1075 Reino da Fra;1099 Reino da Fra
Rouen 1.1 49.44|1086 Normandia (Guilherme I da;1087 Normandia (Rob;1095 Normandia (Rob;1096 Normandia (Guilherme II
Le_Mans .2 48.0|1086 Normandia (Gui;1089 Normandia (Rob;1090 Condado do Maine (Hug;1093 Condado do Maine (Eli;1098 Normandia (Guilherme II
Angers -.55 47.47|1075 Condado de Anjou (Fulco IV;1099 Condado de Anjou (Fulco IV
Bordeaux -.58 44.84|1085 Ducado da Aquitânia (Guilherme VIII;1086 Ducado da Aquitânia (Guilherme IX
Arras 2.77 50.29|1092 Condado de Flandres (Roberto I,;1093 Condado de Flandres (Roberto II
Rennes -1.68 48.11|1083 Ducado da Bretanha (Hoë;1084 Ducado da Bretanha (Ala
Toulouse 1.44 43.6|1093 Condado de Toulouse (Guilherme IV;1094 Condado de Toulouse (Rai;1098 Condado de Toulouse (Guilherme IX
Aix 5.45 43.53|1092 Condado da Provença (Ber;1093 Condado da Provença (Ger
Besançon 6.02 47.24|1086 Franco-Condado (Guilherme I,;1087 Franco-Condado (Rei;1097 Franco-Condado (Guilherme II
Londres -.12 51.5|1086 Reino da Inglaterra (Guilherme I);1087 Reino da Inglaterra (Guilherme II
Carlisle -2.94 54.89|1091 Reino da Esc;1092 Reino da Ing
Edimburgo -3.19 55.95|1075 Reino da Esc;1099 Reino da Esc
Elgin -3.32 57.62|1075 Moray;1099 Moray
Stornoway -6.38 58.21|1078 Reino das Ilhas;1079 Reino das Ilhas (God;1098 Reino das Ilhas (Mag
Dublin -6.3 53.35|1075 Reino de Dub
Caernarfon -4.27 53.14|1080 Gwynedd (Tra;1081 Reino da Ing;1094 Gwynedd (Gru
Carmarthen -4.31 51.86|1077 Deheubarth (Rhys ab;1092 Deheubarth (Rhys ap;1093 Reino da Ing
Cardiff -3.18 51.48|1092 Morgannwg;1093 Reino da Ing
Brecon -3.39 51.95|1092 Brycheiniog;1093 Reino da Ing
Munique 11.58 48.14|1076 Ducado da Baviera (Welf I);1077 Ducado da Baviera (rei;1096 Ducado da Baviera (Welf I)
Viena 16.37 48.21|1094 Marca da Áustria (Leopoldo II,;1095 Marca da Áustria (Leopoldo III
Graz 15.44 47.07|1081 Marca da Estíria (Ada;1082 Marca da Estíria (Ota
Meissen 13.47 51.16|1088 Marca de Meissen (Egb;1089 Marca de Meissen (con
Schwerin 11.41 53.63|1092 Obotritas (Kru;1093 Obotritas (Hen
Arkona 13.4 54.55|1075 Rügen;1099 Rügen
Praga 14.42 50.09|1075 Ducado da Boê;1099 Ducado da Boê
Cracóvia 19.94 50.06|1078 Polônia (Bol;1079 Polônia (Lad
Poznań 16.93 52.41|1078 Polônia (Bol;1099 Polônia (Lad
Gdańsk 18.65 54.35|1075 Pomerélia;1099 Pomerélia
Kiev 30.52 50.45|1076 Rus de Kiev (Sviatos;1077 Rus de Kiev (Izi;1078 Rus de Kiev (Vse;1093 Rus de Kiev (Sviatop
Pereiaslavl 31.45 50.07|1077 Terras de Vse;1078 Rus de Kiev (Vse;1093 Terras de Vla
Chernihiv 31.29 51.49|1076 Rus de Kiev (Sviatos;1077 Terras de Vse;1092 Rus de Kiev (Vse;1093 Terras de Vla;1094 Chernigov
Novgorod 31.28 58.52|1076 Rus de Kiev (Sviatos;1077 Rus de Kiev (Izi;1092 Rus de Kiev (Vse;1093 Terras de Vla
Volodymyr 24.32 50.85|1076 Rus de Kiev;1096 Rus de Kiev;1097 Volínia
Peremyshl 22.77 49.78|1084 Rus de Kiev;1085 Peremyshl
Polotsk 28.79 55.49|1075 Principado de Pol;1099 Principado de Pol
Palermo 13.36 38.12|1075 Condado da Sicília (Rogério I);1099 Condado da Sicília (Rogério I)
Trapani 12.51 38.02|1076 Trapani;1077 Condado da Sic
Siracusa 15.28 37.07|1085 Emirado de Sir;1086 Condado da Sic
Noto 15.07 36.89|1090 Emirado de Sir;1091 Condado da Sic
Agrigento 13.58 37.31|1086 Agrigento;1087 Condado da Sic
Malta 14.4 35.89|1090 Malta;1091 Condado da Sic
Salerno 14.77 40.68|1076 Principado de Sal;1077 Ducado da Apúlia (Rob;1085 Ducado da Apúlia (Rog
Taranto 17.23 40.47|1084 Ducado da Apúlia (Rob;1087 Ducado da Apúlia (Rog;1088 Principado de Tar
Cápua 14.21 41.11|1077 Principado de Cápua (Ricardo I);1078 Principado de Cápua (Jor;1099 Principado de Cápua (Ricardo II
Nápoles 14.25 40.85|1075 Ducado de Náp;1099 Ducado de Náp
Florença 11.25 43.77|1075 Toscana e Canossa (Bea;1076 Toscana e Canossa (Mat
Toledo -4.02 39.86|1084 Taifa de Tol;1085 Leão e Cas
Madri -3.7 40.42|1084 Taifa de Tol;1085 Leão e Cas
Sevilha -5.98 37.39|1090 Taifa de Sev;1091 Império Alm
Córdova -4.78 37.88|1077 Taifa de Tol;1078 Taifa de Sev;1091 Império Alm
Granada -3.6 37.18|1089 Taifa de Gra;1090 Império Alm
Málaga -4.42 36.72|1089 Taifa de Gra;1090 Império Alm
Almería -2.46 36.84|1090 Taifa de Alm;1091 Império Alm
Badajoz -6.97 38.88|1093 Taifa de Bad;1094 Império Alm
Múrcia -1.13 37.99|1077 Taifa de Múr;1078 Taifa de Sev;1091 Império Alm
Denia .11 38.84|1075 Taifa de Denia;1091 Taifa de Denia;1092 Império Alm
Valência -.38 39.47|1084 Taifa de Val;1091 Taifa de Val;1094 Senhorio de Valência (El;1099 Senhorio de Valência (Jim
Saragoça -.88 41.65|1075 Taifa de Sar;1099 Taifa de Sar
Lérida .63 41.61|1080 Taifa de Sar;1081 Taifa de Lér
Huesca -.41 42.14|1095 Taifa de Sar;1096 Aragão e Nav
Pamplona -1.64 42.81|1075 Reino de Pam;1076 Aragão e Navarra (San;1094 Aragão e Navarra (Ped
Palma 2.75 39.62|1075 Taifa de Den;1076 Taifa de Maiorca (Abd
Lisboa -9.14 38.72|1092 Taifa de Bad;1093 Leão e Cas;1094 Império Alm
Santarém -8.68 39.24|1092 Taifa de Bad;1093 Leão e Cas;1096 Condado Port
Coimbra -8.42 40.21|1095 Leão e Cas;1096 Condado Port
Zagreb 15.98 45.81|1090 Reino da Cro;1091 Reino da Hun
Nin 15.18 44.24|1088 Reino da Cro;1096 Reino da Cro;1097 Reino da Hun
Split 16.44 43.51|1075 Cidades da Dal;1099 Cidades da Dal
Podgorica 19.26 42.44|1080 Dóclea (Mih;1081 Dóclea (Con
Novi_Pazar 20.52 43.14|1082 Império Biz;1083 Reino da Sér
Durazzo 19.45 41.32|1081 Império Biz;1082 Ducado da Apú;1085 Império Biz
Atenas 23.73 37.98|1075 Império Biz;1099 Império Biz
Niceia 29.72 40.43|1077 Império Biz;1078 Sultanato de Rum;1096 Sultanato de Rum;1097 Império Biz
Esmirna 27.14 38.42|1080 Império Biz;1081 Esmirna;1097 Império Biz
Konya 32.48 37.87|1077 Império Biz;1078 Sultanato de Rum
Sivas 37.02 39.75|1085 Turcomanos;1086 Emirado Dan
Malatya 38.31 38.35|1086 Terras de Fil;1087 Melitene
Tarso 34.9 36.92|1083 Terras de Fil;1084 Sultanato de Rum;1097 Principado de Ant
Urfa 38.79 37.16|1076 Império Biz;1077 Terras de Fil;1087 Império Selj;1094 Edessa;1098 Condado de Ede
Antioquia 36.16 36.2|1077 Império Biz;1078 Terras de Fil;1084 Sultanato de Rum;1087 Império Selj;1098 Principado de Ant
Diyarbakir 40.23 37.91|1084 Emirado Mar;1085 Império Selj;1098 Amid
Trebizonda 39.72 41.0|1075 Império Biz;1099 Império Biz
Kars 43.1 40.6|1079 Reino da Geó;1080 Saltú
Ani 43.57 40.51|1075 Ani;1099 Ani
Telavi 45.47 41.92|1075 Reino da Caq;1099 Reino da Caq
Alepo 37.16 36.2|1079 Alepo (mir;1080 Alepo (uqá;1085 Alepo (gov;1095 Alepo (Rid
Damasco 36.3 33.51|1075 Califado Fat;1076 Damasco e Palestina (Ats;1079 Damasco e Palestina (Tut;1095 Emirado de Dam
Homs 36.72 34.73|1089 Homs (Kha;1090 Damasco e;1095 Homs (Jan
Trípoli_do_Líbano 35.85 34.44|1075 Trípoli;1099 Trípoli
Tiro 35.2 33.27|1088 Tiro;1089 Califado Fat
Acre 35.07 32.93|1078 Damasco e Palestina (Ats;1088 Damasco e Palestina (Tut;1089 Califado Fat
Jerusalém 35.23 31.78|1078 Damasco e Palestina (Ats;1079 Damasco e Palestina (Tut;1098 Califado Fat;1099 Reino de Jer
Ascalão 34.57 31.67|1075 Califado Fat;1099 Califado Fat
Cairo 31.24 30.05|1075 Califado Fat;1099 Califado Fat
Bagdá 44.37 33.31|1091 Império Seljúcida (Mal;1092 Império Seljúcida (Bar
Mosul 43.13 36.34|1095 Mosul (uqá;1096 Mosul (Ker
Isfahan 51.67 32.65|1091 Império Seljúcida (Mal;1092 Império Seljúcida (Bar
Merv 61.83 37.6|1091 Império Seljúcida (Mal;1092 Khorasan (Ars;1097 Khorasan (San
Urgench 59.15 42.3|1091 Império Seljúcida (Mal;1097 Corásmia
Alamut 50.59 36.44|1089 Império Selj;1090 Estado niz
Ghazni 68.42 33.55|1075 Império Gaz;1099 Império Gaz
Samarcanda 66.97 39.65|1088 Canato Caracânida Oci;1089 Canato Caracânida (vas
Kashgar 75.99 39.47|1075 Canato Car;1099 Canato Car
Lahore 74.34 31.55|1075 Império Gaz;1099 Império Gaz
Kannauj 79.9 27.0|1088 Kannauj;1089 Reino Gah
Benares 83.0 25.32|1088 Kalachuris;1089 Reino Gah
Malda 88.14 25.0|1081 Varendra;1082 Império Pala
Patna 85.14 25.59|1075 Império Pala;1099 Império Pala
Cuttack 85.88 20.46|1075 Utkala;1099 Utkala
Kalyani 77.0 17.87|1075 Império Chaluk;1099 Império Chaluk
Vijayawada 80.63 16.51|1075 Império Cho;1099 Império Cho
Thanjavur 79.13 10.79|1075 Império Cho;1099 Império Cho
Polonnaruwa 81.0 7.94|1075 Reino de Pol;1099 Reino de Pol
Pagan 94.86 21.17|1075 Reino de Pag;1099 Reino de Pag
Angkor 103.87 13.41|1075 Império Khm;1099 Império Khm
Hanói 105.85 21.03|1075 Đại Việt (dinastia Lý;1099 Đại Việt (dinastia Lý
Pequim 116.4 39.9|1075 Dinastia Liao;1099 Dinastia Liao
Kaifeng 114.35 34.8|1075 Dinastia Song;1099 Dinastia Song
Lanzhou 103.83 36.06|1080 Xia;1081 Dinastia Song
Yinchuan 106.23 38.48|1075 Xia;1099 Xia
Sanaa 44.2 15.36|1085 Reino Sulayhida (al;1086 Reino Sulayhida (rai;1098 Reino Sul;1099 Sanaa
Áden 45.03 12.8|1082 Reino Sul;1083 Áden
Marraquexe -8.0 31.63|1075 Império Alm;1099 Império Alm
Tânger -5.8 35.77|1076 Ceuta;1079 Império Alm
Ceuta -5.31 35.89|1082 Ceuta;1083 Império Alm
Tlemcen -1.32 34.88|1079 Tlemcen;1081 Império Alm
Argel 3.06 36.75|1081 Reino Ham;1082 Império Alm
Sfax 10.76 34.74|1075 Sfax;1098 Sfax
Mahdia 11.03 35.5|1075 Reino Zir;1099 Reino Zir
Koumbi_Saleh -7.97 15.77|1075 Império de Gana;1099 Império de Gana
Wigtown -4.6 54.88|1075 Galloway;1087 Galloway;1099 Galloway
Galway -8.9 53.3|1075 Reinos ga;1087 Reinos ga;1099 Reinos ga
Brandemburgo 12.55 52.41|1075 Hevélios;1087 Hevélios;1099 Hevélios
Szczecin 14.55 53.43|1075 Pomerânios;1087 Pomerânios;1099 Pomerânios
Veneza 12.33 45.44|1075 República de Ven;1087 República de Ven;1099 República de Ven
Barcelona 2.17 41.39|1075 Condado de Bar;1087 Condado de Bar;1099 Condado de Bar
Zadar 15.23 44.12|1075 Cidades da Dal;1087 Cidades da Dal;1099 Cidades da Dal
Pristina 21.16 42.66|1075 Império Biz;1087 Império Biz;1099 Império Biz
Harput 39.25 38.71|1075 Harput;1087 Harput;1099 Harput
Délhi 77.21 28.65|1075 Tomaras;1087 Tomaras;1099 Tomaras
Ujjain 75.78 23.18|1075 Reino Par;1087 Reino Par;1099 Reino Par
Daca 90.41 23.71|1075 Vanga;1087 Vanga;1099 Vanga
Kochi 76.3 9.97|1075 Reino Che;1087 Reino Che;1099 Reino Che
Surabaia 112.73 -7.25|1075 Reino de Jan;1087 Reino de Jan;1099 Reino de Jan
Taizz 44.02 13.58|1075 Reino Sul;1087 Reino Sul;1099 Reino Sul
Lalibela 39.04 12.03|1075 Reino da Eti;1087 Reino da Eti;1099 Reino da Eti
Banias 35.69 33.25|1075 Emirado de Dam;1087 Emirado de Dam;1099 Emirado de Dam
Multan 71.47 30.2|1075 Emirado de Mul;1087 Emirado de Mul;1099 Emirado de Mul
Taiyuan 112.55 37.87|1075 Dinastia Song;1087 Dinastia Song;1099 Dinastia Song
Hangzhou 120.16 30.25|1075 Dinastia Song;1087 Dinastia Song;1099 Dinastia Song
Gisors 1.78 49.28|1075 Normandia;1087 Normandia;1099 Normandia
Nicósia 33.36 35.17|1075 Império Biz;1087 Império Biz;1099 Império Biz
Tripuri 79.84 23.13|1075 Kalachuris de Tri;1087 Kalachuris de Tri;1099 Kalachuris de Tri
Hiraizumi 141.11 38.99|1075 Fujiwara;1087 Fujiwara;1099 Fujiwara
Divriği 38.12 39.37|1075 Mengujek;1087 Mengujek;1099 Mengujek
Évreux 1.15 49.02|1075 Império Ang;1087 Império Ang;1099 Império Ang
Copenhague 12.57 55.68|1075 Reino da Din;1087 Reino da Din;1099 Reino da Din
Burgos -3.7 42.34|1075 Reino de Castela;1087 Reino de Castela;1099 Reino de Castela
Vitória -2.67 42.85|1075 Reino de Navarra;1087 Reino de Navarra;1099 Reino de Navarra
Córdoba -4.78 37.89|1075 Califado Alm;1087 Califado Alm;1099 Califado Alm
Riga 24.11 56.95|1075 Livônios;1087 Livônios;1099 Livônios
Tartu 26.72 58.38|1075 Estonianos;1087 Estonianos;1099 Estonianos
Vilnius 25.28 54.69|1075 Lituânia (duq;1087 Lituânia (duq;1099 Lituânia (duq
Vladimir 40.41 56.13|1075 Grão-Principado de Mos;1087 Grão-Principado de Mos;1099 Grão-Principado de Mos
Bolgar 49.05 54.97|1075 Bulgária do Vol;1087 Bulgária do Vol;1099 Bulgária do Vol
Budapeste 19.04 47.5|1075 Reino da Hun;1087 Reino da Hun;1099 Reino da Hun
Varna 27.91 43.21|1075 Império Biz;1087 Império Biz;1099 Império Biz
Plovdiv 24.75 42.15|1075 Império Biz;1087 Império Biz;1099 Império Biz
Tessalônica 22.94 40.64|1075 Império Biz;1087 Império Biz;1099 Império Biz
Constantinopla 28.95 41.01|1075 Império Biz;1087 Império Biz;1099 Império Biz
Tabriz 46.29 38.08|1075 Atabeis;1087 Atabeis;1099 Atabeis
Patan 72.13 23.85|1075 Reino Sol;1087 Reino Sol;1099 Reino Sol
Halebidu 76.0 13.21|1075 Reino Hoy;1087 Reino Hoy;1099 Reino Hoy
Gaur 88.13 24.87|1075 Reino dos Sen;1087 Reino dos Sen;1099 Reino dos Sen
Dali 100.16 25.7|1075 Reino de Dali;1087 Reino de Dali;1099 Reino de Dali
Kediri 112.0 -7.82|1075 Reino de Ked;1087 Reino de Ked;1099 Reino de Ked
Verona 10.99 45.44|1075 Comuna de Verona;1087 Comuna de Verona;1099 Comuna de Verona
Kuressaare 22.49 58.25|1075 Saaremaa;1087 Saaremaa;1099 Saaremaa
Sarai 47.5 47.2|1075 Cumânia;1087 Cumânia;1099 Cumânia
Kaesong 126.55 37.97|1075 Reino de Gor;1087 Reino de Gor;1099 Reino de Gor
Trípoli 13.19 32.88|1075 Ifríquia;1087 Ifríquia;1099 Ifríquia
Faro -7.93 37.02|1075 Califado Alm;1087 Califado Alm;1099 Califado Alm
Kaliningrad 20.51 54.71|1075 Sambianos;1087 Sambianos;1099 Sambianos
Pyongyang 125.75 39.02|1075 Reino de Gor;1087 Reino de Gor;1099 Reino de Gor
Estocolmo 18.07 59.33|1075 Reino da Sué;1087 Reino da Sué;1099 Reino da Sué
Klagenfurt 14.31 46.62|1075 Caríntia e Car;1087 Caríntia e Car;1099 Caríntia e Car
Salônica 22.94 40.64|1075 Império de Nic;1087 Império de Nic;1099 Império de Nic
Ioannina 20.85 39.66|1075 Despotado do Épi;1087 Despotado do Épi;1099 Despotado do Épi
Tunes 10.17 36.8|1075 Reino Haf;1087 Reino Haf;1099 Reino Haf
Seul 126.98 37.57|1075 Goryeo;1087 Goryeo;1099 Goryeo
Dambadeniya 80.15 7.37|1075 Reino de Dam;1087 Reino de Dam;1099 Reino de Dam
Bagan 94.87 21.17|1075 Reino de Pag;1087 Reino de Pag;1099 Reino de Pag
Innsbruck 11.4 47.27|1075 Tirol (Mei;1087 Tirol (Mei;1099 Tirol (Mei
Fuzhou 119.3 26.08|1075 Dinastia Song;1087 Dinastia Song;1099 Dinastia Song
Warangal 79.6 17.97|1075 Reino Kak;1087 Reino Kak;1099 Reino Kak
Daulatabad 75.21 19.94|1075 Reino Yad;1087 Reino Yad;1099 Reino Yad
Trenčín 18.04 48.89|1075 Reino da Hun;1087 Reino da Hun;1099 Reino da Hun
Oristano 8.6 39.9|1075 Juizado de Arb;1087 Juizado de Arb;1099 Juizado de Arb
Calais 1.86 50.95|1075 Reino da Fra;1087 Reino da Fra;1099 Reino da Fra
Abbeville 1.83 50.1|1075 Ponthieu;1087 Ponthieu;1099 Ponthieu
Perpignan 2.9 42.7|1075 Reino de Maiorca;1087 Reino de Maiorca;1099 Reino de Maiorca
Mostar 17.81 43.34|1075 Reino da Sér;1087 Reino da Sér;1099 Reino da Sér
Bursa 29.06 40.18|1075 Império Biz;1087 Império Biz;1099 Império Biz
Lausana_Moudon 6.8 46.67|1075 Baronia de Vaud;1087 Baronia de Vaud;1099 Baronia de Vaud
Bruxelas 4.35 50.85|1075 Ducado de Brabante (Jo;1087 Ducado de Brabante (Jo;1099 Ducado de Brabante (Jo
Świdnica 16.49 50.84|1075 Ducado de Świd;1087 Ducado de Świd;1099 Ducado de Świd
Freiburg 7.85 48.0|1075 Condado de Fre;1087 Condado de Fre;1099 Condado de Fre
Zurique 8.65 47.4|1075 Cidade Livre;1087 Cidade Livre;1099 Cidade Livre
Lüneburg 10.41 53.25|1075 Principado de Lün;1087 Principado de Lün;1099 Principado de Lün
Arnsberg 8.08 51.4|1075 Condado de Arn;1087 Condado de Arn;1099 Condado de Arn
Bergen 5.33 60.39|1075 Reino da Noruega (Mag;1087 Reino da Noruega (Mag;1099 Reino da Noruega (Mag
Visby 18.3 57.63|1075 Reino da Suécia;1087 Reino da Suécia;1099 Reino da Suécia
Gênova 8.93 44.41|1075 República de Gên;1087 República de Gên;1099 República de Gên
Pavia 9.16 45.19|1075 Pavia;1087 Pavia;1099 Pavia
Forlì 12.04 44.22|1075 Forlì;1087 Forlì;1099 Forlì
Viterbo 12.11 42.42|1075 Viterbo e;1087 Viterbo e;1099 Viterbo e
Volterra 10.86 43.4|1075 Comuna de Vol;1087 Comuna de Vol;1099 Comuna de Vol
Trieste 13.77 45.65|1075 Comuna de Tri;1087 Comuna de Tri;1099 Comuna de Tri
Ronda -5.17 36.74|1075 Sultanato Mer;1087 Sultanato Mer;1099 Sultanato Mer
Vidin 22.87 43.99|1075 Império Búl;1087 Império Búl;1099 Império Búl
Belgrado_Kragujevac 20.92 44.01|1075 Império Sér;1087 Império Sér;1099 Império Sér
Vlorë 19.49 40.47|1075 Império Sér;1087 Império Sér;1099 Império Sér
Edirne 26.55 41.68|1075 Império Biz;1087 Império Biz;1099 Império Biz
Bucareste 26.1 44.43|1075 Principado da Val;1087 Principado da Val;1099 Principado da Val
Suceava 26.25 47.65|1075 Moldávia (mar;1087 Moldávia (mar;1099 Moldávia (mar
Briansk 34.36 53.24|1075 Principado de Bri;1087 Principado de Bri;1099 Principado de Bri
Moscou 37.62 55.75|1075 Grão-Principado de Mos;1087 Grão-Principado de Mos;1099 Grão-Principado de Mos
Azov 39.42 47.11|1075 Horda de Ouro;1087 Horda de Ouro;1099 Horda de Ouro
Sis_Kozan 35.81 37.45|1075 Reino Armênio;1087 Reino Armênio;1099 Reino Armênio
Gorgan 54.43 36.84|1075 Khorasan;1087 Khorasan;1099 Khorasan
Sonargaon_Daca 90.4 23.75|1075 Bengala ori;1087 Bengala ori;1099 Bengala ori
Pandua_Gaur 88.13 24.95|1075 Bengala oci;1087 Bengala oci;1099 Bengala oci
Kanchipuram 79.7 12.83|1075 Tondaim;1087 Tondaim;1099 Tondaim
Thatta 67.92 24.75|1075 Sind (din;1087 Sind (din;1099 Sind (din
Ayutthaya_Suphan 100.12 14.47|1075 Reino de Sup;1087 Reino de Sup;1099 Reino de Sup
Lopburi 100.65 14.8|1075 Reino de Lav;1087 Reino de Lav;1099 Reino de Lav
Pinya_Ava 96.0 21.75|1075 Reino de Pin;1087 Reino de Pin;1099 Reino de Pin
Monywa 95.14 22.11|1075 Reino de Sag;1087 Reino de Sag;1099 Reino de Sag
Lhasa 91.1 29.65|1075 Tibete (Sak;1087 Tibete (Sak;1099 Tibete (Sak
Hamhung 127.54 39.92|1075 Império Yuan;1087 Império Yuan;1099 Império Yuan
Dongola 30.48 19.17|1075 Makúria;1087 Makúria;1099 Makúria
Timbuctu -3.0 16.77|1075 Império do Mali;1087 Império do Mali;1099 Império do Mali
Tenochtitlan -99.13 19.43|1075 *;1087 *;1099 *
Kunming 102.71 25.04|1075 Império Yuan;1087 Império Yuan;1099 Império Yuan
Brest -4.49 48.39|1075 Brest (Ing;1087 Brest (Ing;1099 Brest (Ing
Besançon_Dole 5.49 47.1|1075 Artois e;1087 Artois e;1099 Artois e
Arnhem 5.91 51.98|1075 Ducado de Gueldres;1087 Ducado de Gueldres;1099 Ducado de Gueldres
Jülich 6.36 50.92|1075 Ducado de Jül;1087 Ducado de Jül;1099 Ducado de Jül
Brno 16.61 49.2|1075 Margraviato da Mor;1087 Margraviato da Mor;1099 Margraviato da Mor
Erfurt_Gota 10.71 50.95|1075 Turíngia e;1087 Turíngia e;1099 Turíngia e
Malmö 13.0 55.6|1075 Castelos;1087 Castelos;1099 Castelos
Lochmaben -3.44 55.13|1075 Reino da Ing;1087 Reino da Ing;1099 Reino da Ing
Belluno 12.21 46.14|1075 Terras dos Hab;1087 Terras dos Hab;1099 Terras dos Hab
Pisa 10.4 43.72|1075 República de Pisa;1087 República de Pisa;1099 República de Pisa
Siena 11.33 43.32|1075 República de Siena;1087 República de Siena;1099 República de Siena
Perugia 12.39 43.11|1075 Comuna de Per;1087 Comuna de Per;1099 Comuna de Per
Corte 9.15 42.31|1075 Córsega;1087 Córsega;1099 Córsega
Nice 7.27 43.7|1075 Condado da Prov;1087 Condado da Prov;1099 Condado da Prov
Sófia 23.32 42.7|1075 Czarado da Bul;1087 Czarado da Bul;1099 Czarado da Bul
Prilep 21.55 41.35|1075 Reino de Pri;1087 Reino de Pri;1099 Reino de Pri
Kruševac 21.33 43.58|1075 Principado da Sérvia (Laz;1087 Principado da Sérvia (Laz;1099 Principado da Sérvia (Laz
Corfu 19.88 39.6|1075 Reino de Nápoles;1087 Reino de Nápoles;1099 Reino de Nápoles
Smolensk 32.05 54.78|1075 Principado de Smo;1087 Principado de Smo;1099 Principado de Smo
Nizhny_Novgorod 44.0 56.32|1075 Principado de Niz;1087 Principado de Niz;1099 Principado de Niz
Astracã_Sarai 47.0 47.2|1075 Horda;1087 Horda;1099 Horda
Sabzevar 57.68 36.21|1075 Sarbad;1087 Sarbad;1099 Sarbad
Goa 73.9 15.4|1075 Sultanato Bah;1087 Sultanato Bah;1099 Sultanato Bah
Yoshino 135.86 34.36|1075 Corte do Sul;1087 Corte do Sul;1099 Corte do Sul
Singapura 103.85 1.29|1075 Reino de Sin;1087 Reino de Sin;1099 Reino de Sin
Orléans 1.9 47.9|1075 Reino da Fra;1087 Reino da Fra;1099 Reino da Fra
Haia 4.31 52.08|1075 Holanda, Zelândia e Hainaut (W;1087 Holanda, Zelândia e Hainaut (W;1099 Holanda, Zelândia e Hainaut (W
Harlech -4.11 52.86|1075 Reino da Ing;1087 Reino da Ing;1099 Reino da Ing
Wittenberg 12.65 51.87|1075 Eleitorado da Sax;1087 Eleitorado da Sax;1099 Eleitorado da Sax
Dresden 13.74 51.05|1075 Margraviato de Mei;1087 Margraviato de Mei;1099 Margraviato de Mei
Kaunas 23.9 54.9|1075 Grão-Ducado da Lit;1087 Grão-Ducado da Lit;1099 Grão-Ducado da Lit
Udine 13.24 46.06|1075 Patriarcado de Aqu;1087 Patriarcado de Aqu;1099 Patriarcado de Aqu
Malaca 102.25 2.2|1075 Chefias mal;1087 Chefias mal;1099 Chefias mal
Texcoco -98.88 19.51|1075 Acolhuacan;1087 Acolhuacan;1099 Acolhuacan
Sassari 8.56 40.73|1075 Julgado;1087 Julgado;1099 Julgado
Alghero 8.32 40.56|1075 Coroa de Ara;1087 Coroa de Ara;1099 Coroa de Ara
Reims 4.03 49.25|1075 França (Hen;1087 França (Hen;1099 França (Hen
Ingolstadt 11.42 48.76|1075 Ducado da Baviera-Ing;1087 Ducado da Baviera-Ing;1099 Ducado da Baviera-Ing
Ravena 12.2 44.42|1075 Senhorio de Rav;1087 Senhorio de Rav;1099 Senhorio de Rav
İzmir 27.14 38.42|1075 Beilhique de Ayd;1087 Beilhique de Ayd;1099 Beilhique de Ayd
Cazã 49.1 55.79|1075 Horda de;1087 Horda de;1099 Horda de
Baçorá 47.8 30.48|1075 Jalaíridas;1087 Jalaíridas;1099 Jalaíridas
Jaffna 80.02 9.67|1075 Reino de Jaf;1087 Reino de Jaf;1099 Reino de Jaf
Mayapan -89.46 20.63|1075 Liga de May;1087 Liga de May;1099 Liga de May
Cusco -71.97 -13.52|1075 Reino de Cus;1087 Reino de Cus;1099 Reino de Cus
Calcídia 23.6 38.46|1075 República de Ven;1087 República de Ven;1099 República de Ven
Mitilene 26.55 39.1|1075 Senhorio de Les;1087 Senhorio de Les;1099 Senhorio de Les
Sinope 35.08 41.97|1075 Beilhique de Can;1087 Beilhique de Can;1099 Beilhique de Can
Alanya 32.0 36.55|1075 Beilhique de Ala;1087 Beilhique de Ala;1099 Beilhique de Ala
Jajce 17.27 44.34|1075 Reino da Bós;1087 Reino da Bós;1099 Reino da Bós
Caffa 35.38 45.03|1075 Gazária;1087 Gazária;1099 Gazária
Mangup 33.81 44.6|1075 Principado de The;1087 Principado de The;1099 Principado de The
Kilia 29.26 45.45|1075 Principado da Val;1087 Principado da Val;1099 Principado da Val
Yaroslavl 39.89 57.63|1075 Principado de Yar;1087 Principado de Yar;1099 Principado de Yar
Rostov 39.41 57.19|1075 Principado de Ros;1087 Principado de Ros;1099 Principado de Ros
Chojnice 17.56 53.7|1075 Estado da Ord;1087 Estado da Ord;1099 Estado da Ord
Malbork 19.03 54.04|1075 Estado da Ord;1087 Estado da Ord;1099 Estado da Ord
Königsberg 20.51 54.71|1075 Estado da Ord;1087 Estado da Ord;1099 Estado da Ord
Celje 15.27 46.23|1075 Condado de Cil;1087 Condado de Cil;1099 Condado de Cil
Kiel 10.13 54.32|1075 Schleswig;1087 Schleswig;1099 Schleswig
Kirkwall -2.96 58.98|1075 Dinamarca;1087 Dinamarca;1099 Dinamarca
Bayonne -1.47 43.49|1075 Guiena;1087 Guiena;1099 Guiena
Auch .58 43.65|1075 Condado de Arm;1087 Condado de Arm;1099 Condado de Arm
Perpinhã 2.9 42.7|1075 Coroa de Ara;1087 Coroa de Ara;1099 Coroa de Ara
Cesena 12.24 44.14|1075 Senhorio de Ces;1087 Senhorio de Ces;1099 Senhorio de Ces
Famagusta 33.94 35.12|1075 Famagusta;1087 Famagusta;1099 Famagusta
Junagadh 70.46 21.52|1075 Junagadh;1087 Junagadh;1099 Junagadh
Quy Nhơn 109.0 13.85|1075 Champa;1087 Champa;1099 Champa
Tombuctu -3.0 16.77|1075 Tuaregues;1087 Tuaregues;1099 Tuaregues
Djenné -4.55 13.9|1075 Reino de Dje;1087 Reino de Dje;1099 Reino de Dje
Tlaxcala -98.24 19.32|1075 Tlax;1087 Tlax;1099 Tlax
Breslávia 17.03 51.11|1075 Reino da Boêmia;1087 Reino da Boêmia;1099 Reino da Boêmia
Nancy 6.18 48.69|1075 Ducado da Lorena;1087 Ducado da Lorena;1099 Ducado da Lorena
Toro -5.39 41.52|1075 Coroa de Castela;1087 Coroa de Castela;1099 Coroa de Castela
Taraz 71.4 42.9|1075 Mogulistão;1087 Mogulistão;1099 Mogulistão
Oujda -1.9 34.68|1075 Sultanato Merínida;1087 Sultanato Merínida;1099 Sultanato Merínida
Zaqatala 46.65 41.62|1075 Reino da Geórgia;1087 Reino da Geórgia;1099 Reino da Geórgia
Cherdyn 56.48 60.4|1075 Grande Perm;1087 Grande Perm;1099 Grande Perm
Sudak 34.97 44.85|1075 Gazária (colônias genovesas);1087 Gazária (colônias genovesas);1099 Gazária (colônias genovesas)
Balaklava 33.6 44.52|1075 Gazária (colônias genovesas);1087 Gazária (colônias genovesas);1099 Gazária (colônias genovesas)
Kerch 36.47 45.35|1075 Gazária (colônias genovesas);1087 Gazária (colônias genovesas);1099 Gazária (colônias genovesas)
Veliky_Ustyug 46.3 60.76|1075 Ustyug (Dmitri Shemyaka);1087 Ustyug (Dmitri Shemyaka);1099 Ustyug (Dmitri Shemyaka)
Kandahar 65.71 31.61|1075 Sultanato Timúrida de Herat;1087 Sultanato Timúrida de Herat;1099 Sultanato Timúrida de Herat
Bukhara 64.42 39.77|1075 Samarcanda (timúrida Abdullah);1087 Samarcanda (timúrida Abdullah);1099 Samarcanda (timúrida Abdullah)
Tasquente 69.28 41.31|1075 Samarcanda (timúrida Abdullah);1087 Samarcanda (timúrida Abdullah);1099 Samarcanda (timúrida Abdullah)
Hami 93.51 42.83|1075 Mogulistão;1087 Mogulistão;1099 Mogulistão
Tashkent 69.25 41.3|1075 Samarcanda (timúrida Abdullah);1087 Samarcanda (timúrida Abdullah);1099 Samarcanda (timúrida Abdullah)
Yverdon 6.64 46.78|1075 Ducado de Saboia;1087 Ducado de Saboia;1099 Ducado de Saboia
Venlo 6.17 51.37|1075 Estado Borgonhês (Filipe, o Bom);1087 Estado Borgonhês (Filipe, o Bom);1099 Estado Borgonhês (Filipe, o Bom)
Bautzen 14.42 51.18|1075 Reino da Boêmia;1087 Reino da Boêmia;1099 Reino da Boêmia
Demak 110.64 -6.89|1075 Império Majapahit;1087 Império Majapahit;1099 Império Majapahit
Antuérpia 4.4 51.22|1075 Estado Borgonhês (Filipe, o Bom);1087 Estado Borgonhês (Filipe, o Bom);1099 Estado Borgonhês (Filipe, o Bom)
Cambrai 3.24 50.18|1075 Estado Borgonhês (Filipe, o Bom);1087 Estado Borgonhês (Filipe, o Bom);1099 Estado Borgonhês (Filipe, o Bom)
Breda_NL 4.78 51.59|1075 Estado Borgonhês (Filipe, o Bom);1087 Estado Borgonhês (Filipe, o Bom);1099 Estado Borgonhês (Filipe, o Bom)
Amsterdã 4.9 52.37|1075 Estado Borgonhês (Filipe, o Bom);1087 Estado Borgonhês (Filipe, o Bom);1099 Estado Borgonhês (Filipe, o Bom)
Semarang 110.42 -7.1|1075 Império Majapahit;1087 Império Majapahit;1099 Império Majapahit
Bergen_op_Zoom 4.29 51.49|1075 Estado Borgonhês (Filipe, o Bom);1087 Estado Borgonhês (Filipe, o Bom);1099 Estado Borgonhês (Filipe, o Bom)
Yogyakarta 110.36 -7.8|1075 Império Majapahit;1087 Império Majapahit;1099 Império Majapahit
Bois-le-Duc 5.3 51.69|1075 Estado Borgonhês (Filipe, o Bom);1087 Estado Borgonhês (Filipe, o Bom);1099 Estado Borgonhês (Filipe, o Bom)
Montmédy 5.37 49.52|1075 Estado Borgonhês (Filipe, o Bom);1087 Estado Borgonhês (Filipe, o Bom);1099 Estado Borgonhês (Filipe, o Bom)
Ypres 2.88 50.85|1075 Estado Borgonhês (Filipe, o Bom);1087 Estado Borgonhês (Filipe, o Bom);1099 Estado Borgonhês (Filipe, o Bom)
Odawara 139.15 35.26|1075 *Japão (xogunato Ashikaga);1087 *Japão (xogunato Ashikaga);1099 *Japão (xogunato Ashikaga)
Van 43.38 38.5|1075 Qara Qoyunlu (Ovelha Negra);1087 Qara Qoyunlu (Ovelha Negra);1099 Qara Qoyunlu (Ovelha Negra)
Mashhad 59.6 36.3|1075 Sultanato Tim;1087 Sultanato Tim;1099 Sultanato Tim
Erevan 44.51 40.18|1075 Qara Qoyunlu (Ovelha Negra);1087 Qara Qoyunlu (Ovelha Negra);1099 Qara Qoyunlu (Ovelha Negra)
Cabul 69.17 34.53|1075 Sultanato Timúrida de Herat;1087 Sultanato Timúrida de Herat;1099 Sultanato Timúrida de Herat
Samarkand 66.96 39.65|1075 Samarcanda;1087 Samarcanda;1099 Samarcanda
Andijan 72.34 40.78|1075 Samarcanda (timúrida Abdullah);1087 Samarcanda (timúrida Abdullah);1099 Samarcanda (timúrida Abdullah)
Moca 43.25 13.32|1075 Sultanato Rassúlida do Iêmen;1087 Sultanato Rassúlida do Iêmen;1099 Sultanato Rassúlida do Iêmen
Kirkuk 44.39 35.47|1075 Qara Qoyunlu (Ovelha Negra);1087 Qara Qoyunlu (Ovelha Negra);1099 Qara Qoyunlu (Ovelha Negra)
Erivã 44.51 40.18|1075 Qara Qoyunlu (Ovelha Negra);1087 Qara Qoyunlu (Ovelha Negra);1099 Qara Qoyunlu (Ovelha Negra)
Kapan 46.41 39.2|1075 Qara Qoyunlu (Ovelha Negra);1087 Qara Qoyunlu (Ovelha Negra);1099 Qara Qoyunlu (Ovelha Negra)
Tóquio 139.69 35.69|1075 *Japão (xogunato Ashikaga);1087 *Japão (xogunato Ashikaga);1099 *Japão (xogunato Ashikaga)
Ardabil 48.29 38.25|1075 Qara Qoyunlu (Ovelha Negra);1087 Qara Qoyunlu (Ovelha Negra);1099 Qara Qoyunlu (Ovelha Negra)
Klaipėda 21.13 55.71|1075 Estado da Ordem Teutônica;1087 Estado da Ordem Teutônica;1099 Estado da Ordem Teutônica
Teerã 51.40 35.69|1075 Pérsia central (timúrida Muhammad);1087 Pérsia central (timúrida Muhammad);1099 Pérsia central (timúrida Muhammad)
Hetauda 85.03 27.43|1075 Chefias do Terai central (Nepal);1087 Chefias do Terai central (Nepal);1099 Chefias do Terai central (Nepal)
Saluzzo 7.49 44.65|1075 Marquesado de Sal;1087 Marquesado de Sal;1099 Marquesado de Sal
Shaki 47.17 41.2|1075 Shaki (senhores locais);1087 Shaki (senhores locais);1099 Shaki (senhores locais)
Arzila -6.03 35.46|1075 Sultanato Merínida;1087 Sultanato Merínida;1099 Sultanato Merínida
Gifu 136.76 35.42|1075 *Japão (xogunato Ashikaga);1087 *Japão (xogunato Ashikaga);1099 *Japão (xogunato Ashikaga)
Bharatpur 77.49 27.22|1075 Sultanato de Délhi (dinastia Sayyid);1087 Sultanato de Délhi (dinastia Sayyid);1099 Sultanato de Délhi (dinastia Sayyid)
Delhi 77.21 28.65|1075 Sultanato de Délhi (dinastia Sayyid);1087 Sultanato de Délhi (dinastia Sayyid);1099 Sultanato de Délhi (dinastia Sayyid)
Agra 78.02 27.18|1075 Sultanato de Délhi (dinastia Sayyid);1087 Sultanato de Délhi (dinastia Sayyid);1099 Sultanato de Délhi (dinastia Sayyid)
Bareilly 79.42 28.36|1075 Sultanato de Délhi (dinastia Sayyid);1087 Sultanato de Délhi (dinastia Sayyid);1099 Sultanato de Délhi (dinastia Sayyid)
Rampur 79.03 28.81|1075 Sultanato de Délhi (dinastia Sayyid);1087 Sultanato de Délhi (dinastia Sayyid);1099 Sultanato de Délhi (dinastia Sayyid)
Patiala 76.39 30.34|1075 Punjab (Bahlul Lodi);1087 Punjab (Bahlul Lodi);1099 Punjab (Bahlul Lodi)
Surabaya 112.74 -7.26|1075 Império Majapahit;1087 Império Majapahit;1099 Império Majapahit
Pilsen 13.38 49.75|1075 Reino da Boêmia;1087 Reino da Boêmia;1099 Reino da Boêmia
Salé -6.8 34.04|1075 Sultanato Merínida;1087 Sultanato Merínida;1099 Sultanato Merínida
Tétouan -5.4 35.55|1075 Sultanato Merínida;1087 Sultanato Merínida;1099 Sultanato Merínida
Rabat -6.83 34.0|1075 Sultanato Merínida;1087 Sultanato Merínida;1099 Sultanato Merínida
Mehdia -6.65 34.26|1075 Sultanato Merínida;1087 Sultanato Merínida;1099 Sultanato Merínida
Malang 112.63 -7.98|1075 Império Majapahit;1087 Império Majapahit;1099 Império Majapahit
Kulmbach 11.45 50.11|1075 Margraviato de Brandemburgo-Kulm;1087 Margraviato de Brandemburgo-Kulm;1099 Margraviato de Brandemburgo-Kulm
Kyoto 135.77 35.01|1075 *Japão (xogunato Ashikaga);1087 *Japão (xogunato Ashikaga);1099 *Japão (xogunato Ashikaga)
Yamaguchi 131.47 34.18|1075 *Japão (xogunato Ashikaga);1087 *Japão (xogunato Ashikaga);1099 *Japão (xogunato Ashikaga)
Nagoya 136.9 35.18|1075 *Japão (xogunato Ashikaga);1087 *Japão (xogunato Ashikaga);1099 *Japão (xogunato Ashikaga)
Fukui 136.22 36.06|1075 *Japão (xogunato Ashikaga);1087 *Japão (xogunato Ashikaga);1099 *Japão (xogunato Ashikaga)
Shizuoka 138.38 34.98|1075 *Japão (xogunato Ashikaga);1087 *Japão (xogunato Ashikaga);1099 *Japão (xogunato Ashikaga)
Matsue 133.05 35.47|1075 *Japão (xogunato Ashikaga);1087 *Japão (xogunato Ashikaga);1099 *Japão (xogunato Ashikaga)
Moers 6.63 51.45|1075 Condado de Moers;1087 Condado de Moers;1099 Condado de Moers
Bayreuth 11.58 49.95|1075 Margraviato de Brandemburgo-Kulmbach;1087 Margraviato de Brandemburgo-Kulmbach;1099 Margraviato de Brandemburgo-Kulmbach
Elbląg 19.4 54.15|1075 Estado da Ordem Teutônica;1087 Estado da Ordem Teutônica;1099 Estado da Ordem Teutônica
Tobolsk 68.25 58.2|1075 Canato de Tiumen (Abu'l-Khayr);1087 Canato de Tiumen (Abu'l-Khayr);1099 Canato de Tiumen (Abu'l-Khayr)
Kagoshima 130.56 31.6|1075 *Japão (xogunato Ashikaga);1087 *Japão (xogunato Ashikaga);1099 *Japão (xogunato Ashikaga)
Emden 7.21 53.37|1075 Frísia Oriental (casa Cirksena);1087 Frísia Oriental (casa Cirksena);1099 Frísia Oriental (casa Cirksena)
Inverness -4.25 57.47|1075 Senhorio das Ilhas (MacDonald);1087 Senhorio das Ilhas (MacDonald);1099 Senhorio das Ilhas (MacDonald)
Nha_Trang 109.17 12.25|1075 Champa;1087 Champa;1099 Champa
Chittagong 91.83 22.35|1075 Sultanato de Bengala (dinastia Ilyas Sha;1087 Sultanato de Bengala (dinastia Ilyas Sha;1099 Sultanato de Bengala (dinastia Ilyas Sha
Turku 22.27 60.45|1075 Reino da Suécia (Carlos Knutsson);1087 Reino da Suécia (Carlos Knutsson);1099 Reino da Suécia (Carlos Knutsson)
Helsinque 24.94 60.17|1075 Reino da Suécia (Carlos Knutsson);1087 Reino da Suécia (Carlos Knutsson);1099 Reino da Suécia (Carlos Knutsson)
Savonlinna 28.88 61.87|1075 Reino da Suécia (Carlos Knutsson);1087 Reino da Suécia (Carlos Knutsson);1099 Reino da Suécia (Carlos Knutsson)
Kragujevac 20.92 44.02|1075 Despotado da Sérvia;1087 Despotado da Sérvia;1099 Despotado da Sérvia
Petropavl 69.15 54.0|1075 Canato Uzbeque (Abu'l-Khayr);1087 Canato Uzbeque (Abu'l-Khayr);1099 Canato Uzbeque (Abu'l-Khayr)
Aktobe 57.2 50.28|1075 Canato Uzbeque (Abu'l-Khayr);1087 Canato Uzbeque (Abu'l-Khayr);1099 Canato Uzbeque (Abu'l-Khayr)
Kyzylorda 65.5 44.85|1075 Canato Uzbeque (Abu'l-Khayr);1087 Canato Uzbeque (Abu'l-Khayr);1099 Canato Uzbeque (Abu'l-Khayr)
Baikonur 63.38 45.98|1075 Canato Uzbeque (Abu'l-Khayr);1087 Canato Uzbeque (Abu'l-Khayr);1099 Canato Uzbeque (Abu'l-Khayr)
Istambul 28.98 41.01|1075 Império Bizantino;1087 Império Bizantino;1099 Império Bizantino
Kutaisi 42.7 42.25|1075 Reino da Geórgia;1087 Reino da Geórgia;1099 Reino da Geórgia
Jolo 121.0 6.05|1075 *Reinos e sultanatos locais;1087 *Reinos e sultanatos locais;1099 *Reinos e sultanatos locais
Vyatka 49.66 58.6|1075 Terra de Vya;1087 Terra de Vya;1099 Terra de Vya
Pskov 28.33 57.82|1075 República de Psk;1087 República de Psk;1099 República de Psk
Akkerman 30.35 46.2|1075 Principado da Mol;1087 Principado da Mol;1099 Principado da Mol
Lienz 12.77 46.83|1075 Condado de Gor;1087 Condado de Gor;1099 Condado de Gor
Buda 19.04 47.5|1075 Reino da Hun;1087 Reino da Hun;1099 Reino da Hun
Stuttgart 9.18 48.78|1075 Condado de Wür;1087 Condado de Wür;1099 Condado de Wür
Islay -6.2 55.75|1075 Senhorio das;1087 Senhorio das;1099 Senhorio das
Las Palmas -15.45 28.1|1075 Canárias (gua;1087 Canárias (gua;1099 Canárias (gua
Tenerife -16.55 28.35|1075 Canárias (gua;1087 Canárias (gua;1099 Canárias (gua
Cremona 10.02 45.13|1075 Ducado de Milão (Sfo;1087 Ducado de Milão (Sfo;1099 Ducado de Milão (Sfo
Rovigo 11.79 45.07|1075 Ducado de;1087 Ducado de;1099 Ducado de
Rimini 12.57 44.06|1075 Senhorio de Rim;1087 Senhorio de Rim;1099 Senhorio de Rim
Otranto 18.49 40.15|1075 Reino de Náp;1087 Reino de Náp;1099 Reino de Náp
Lepanto 21.83 38.39|1075 República de Ven;1087 República de Ven;1099 República de Ven
Modon 21.7 36.85|1075 República de Ven;1087 República de Ven;1099 República de Ven
Cefalônia 20.55 38.2|1075 Condado Pal;1087 Condado Pal;1099 Condado Pal
Shkodër 19.51 42.07|1075 República de Ven;1087 República de Ven;1099 República de Ven
Cetinje 18.92 42.39|1075 Principado da Zet;1087 Principado da Zet;1099 Principado da Zet
Jaunpur 82.68 25.75|1075 Sultanato de Jau;1087 Sultanato de Jau;1099 Sultanato de Jau
Bidar 77.52 17.91|1075 Sultanato Bah;1087 Sultanato Bah;1099 Sultanato Bah
Champaner 73.53 22.48|1075 Reino de Cham;1087 Reino de Cham;1099 Reino de Cham
Catmandu 85.32 27.71|1075 Reino Mal;1087 Reino Mal;1099 Reino Mal
Songhai 0.04 16.27|1075 Império Son;1087 Império Son;1099 Império Son
Tenochtitlán -99.13 19.43|1075 Império Ast;1087 Império Ast;1099 Império Ast
Yining 81.3 43.9|1075 Mogulistão;1087 Mogulistão;1099 Mogulistão
Derbent 48.29 42.06|1075 Xirvan;1087 Xirvan;1099 Xirvan
Leeuwarden 5.8 53.2|1075 Frísia (com;1087 Frísia (com;1099 Frísia (com
Cetinje 18.92 42.39|1075 Principado da Zeta;1087 Principado da Zeta;1099 Principado da Zeta
Samarinda 117.1 -0.5|1075 Reino de Kutai;1087 Reino de Kutai;1099 Reino de Kutai
Vladikavkaz 44.68 43.02|1075 Ossétia;1087 Ossétia;1099 Ossétia
Makhachkala 47.4 42.98|1075 Chechênia e Dag;1087 Chechênia e Dag;1099 Chechênia e Dag
Chania 24.02 35.5|1075 República de Veneza;1087 República de Veneza;1099 República de Veneza
Heraklion 25.14 35.33|1075 República de Veneza;1087 República de Veneza;1099 República de Veneza
Marib 45.32 15.46|1075 Tribos árabes;1087 Tribos árabes;1099 Tribos árabes
Voznesensk 31.33 47.57|1075 Campos Selvagens;1087 Campos Selvagens;1099 Campos Selvagens
Artvin 41.82 41.18|1075 Atabegado de Samtskhe;1087 Atabegado de Samtskhe;1099 Atabegado de Samtskhe
Batumi 41.68 41.62|1075 Principado da Gúria;1087 Principado da Gúria;1099 Principado da Gúria
Perm 56.25 58.0|1075 Bashkíria;1087 Bashkíria;1099 Bashkíria
Taghaza -5.0 23.6|1075 Tribos mouras;1087 Tribos mouras;1099 Tribos mouras
Finale 8.34 44.17|1075 Marquesado de Finale;1087 Marquesado de Finale;1099 Marquesado de Finale
Stavropol 42.0 45.05|1075 Grande Horda;1087 Grande Horda;1099 Grande Horda
Bela 66.3 26.23|1075 Chefias brahuis;1087 Chefias brahuis;1099 Chefias brahuis
Messina 15.55 38.19|1075 Coroa de Ara;1087 Coroa de Ara;1099 Coroa de Ara
Bakhchisarai 33.86 44.75|1075 Canato da Cri;1087 Canato da Cri;1099 Canato da Cri
Budva 18.86 42.3|1075 República de Ven;1087 República de Ven;1099 República de Ven
Pau -0.37 43.3|1075 Béarn;1087 Béarn;1099 Béarn
Saint-Jean-Pied-de-Port -1.24 43.16|1075 Reino de Navarra;1087 Reino de Navarra;1099 Reino de Navarra
Brindisi 17.94 40.63|1075 Reino de Nápoles (dinastia de Aragão);1087 Reino de Nápoles (dinastia de Aragão);1099 Reino de Nápoles (dinastia de Aragão)
Guwahati 91.74 26.14|1075 Reino de Kamata (Khen);1087 Reino de Kamata (Khen);1099 Reino de Kamata (Khen)
Mortara 8.74 45.25|1075 Ducado de Milão (Sforza);1087 Ducado de Milão (Sforza);1099 Ducado de Milão (Sforza)
Alessandria 8.61 44.91|1075 Ducado de Milão (Sforza);1087 Ducado de Milão (Sforza);1099 Ducado de Milão (Sforza)
Novara 8.62 45.45|1075 Ducado de Milão (Sforza);1087 Ducado de Milão (Sforza);1099 Ducado de Milão (Sforza)
Vigevano 8.86 45.32|1075 Ducado de Milão (Sforza);1087 Ducado de Milão (Sforza);1099 Ducado de Milão (Sforza)
Cooch_Behar 89.45 26.32|1075 Reino de Kamata (Khen);1087 Reino de Kamata (Khen);1099 Reino de Kamata (Khen)
Sondrio 9.87 46.17|1075 Ducado de Milão (Sforza);1087 Ducado de Milão (Sforza);1099 Ducado de Milão (Sforza)
Hyderabad 78.47 17.38|1075 Sultanato Bahmânida;1087 Sultanato Bahmânida;1099 Sultanato Bahmânida
Hyderabad_Decão 78.47 17.38|1075 Sultanato Bahmânida;1087 Sultanato Bahmânida;1099 Sultanato Bahmânida
La_Valletta 14.43 35.89|1075 Coroa de Aragão;1087 Coroa de Aragão;1099 Coroa de Aragão
Weimar 11.33 50.98|1075 Landgraviato da Turíngia (Guilherme III);1087 Landgraviato da Turíngia (Guilherme III);1099 Landgraviato da Turíngia (Guilherme III)
Dhaka_Gaur 88.14 25.0|1075 Sultanato de Bengala (dinastia Ilyas Sha;1087 Sultanato de Bengala (dinastia Ilyas Sha;1099 Sultanato de Bengala (dinastia Ilyas Sha
Hooghly 88.39 22.9|1075 Sultanato de Bengala (dinastia Ilyas Sha;1087 Sultanato de Bengala (dinastia Ilyas Sha;1099 Sultanato de Bengala (dinastia Ilyas Sha
Prome 95.22 18.82|1075 Reino de Ava;1087 Reino de Ava;1099 Reino de Ava
Murshidabad 88.27 24.18|1075 Sultanato de Bengala (dinastia Ilyas Sha;1087 Sultanato de Bengala (dinastia Ilyas Sha;1099 Sultanato de Bengala (dinastia Ilyas Sha
Midnapore 87.32 22.42|1075 Sultanato de Bengala (dinastia Ilyas Sha;1087 Sultanato de Bengala (dinastia Ilyas Sha;1099 Sultanato de Bengala (dinastia Ilyas Sha
Altenburg 12.43 50.99|1075 Landgraviato da Turíngia (Guilherme III);1087 Landgraviato da Turíngia (Guilherme III);1099 Landgraviato da Turíngia (Guilherme III)
Gota 10.7 50.95|1075 Landgraviato da Turíngia (Guilherme III);1087 Landgraviato da Turíngia (Guilherme III);1099 Landgraviato da Turíngia (Guilherme III)
Farrukhabad 79.58 27.40|1075 Sultanato de Jaunpur (Sharqi);1087 Sultanato de Jaunpur (Sharqi);1099 Sultanato de Jaunpur (Sharqi)
Lucknow 80.95 26.85|1075 Sultanato de Jaunpur (Sharqi);1087 Sultanato de Jaunpur (Sharqi);1099 Sultanato de Jaunpur (Sharqi)
Varanasi 83.0 25.32|1075 Sultanato de Jaunpur (Sharqi);1087 Sultanato de Jaunpur (Sharqi);1099 Sultanato de Jaunpur (Sharqi)
Dorogobuzh 33.3 54.91|1075 Grão-Ducado da Lituânia;1087 Grão-Ducado da Lituânia;1099 Grão-Ducado da Lituânia
Starodub 32.77 52.59|1075 Grão-Ducado da Lituânia;1087 Grão-Ducado da Lituânia;1099 Grão-Ducado da Lituânia
Baturyn 32.88 51.34|1075 Grão-Ducado da Lituânia;1087 Grão-Ducado da Lituânia;1099 Grão-Ducado da Lituânia
Hlukhiv 33.91 51.68|1075 Grão-Ducado da Lituânia;1087 Grão-Ducado da Lituânia;1099 Grão-Ducado da Lituânia
São_Petersburgo 30.35 59.93|1075 República de Novgorod;1087 República de Novgorod;1099 República de Novgorod
Merano 11.16 46.67|1075 Tirol e Áustria Anterior (Sigismundo);1087 Tirol e Áustria Anterior (Sigismundo);1099 Tirol e Áustria Anterior (Sigismundo)
Ahmadnagar 74.74 19.1|1075 Sultanato Bahmânida;1087 Sultanato Bahmânida;1099 Sultanato Bahmânida
Kuwait 47.98 29.37|1075 Costa do Cuaite (tribos árabes);1087 Costa do Cuaite (tribos árabes);1099 Costa do Cuaite (tribos árabes)
Port_of_Spain -61.51 10.65|1075 Povos indígenas;1087 Povos indígenas;1099 Povos indígenas
Cirebon 108.56 -6.71|1075 Reino da Sunda (Pajajaran);1087 Reino da Sunda (Pajajaran);1099 Reino da Sunda (Pajajaran)
Port-de-Paix -72.83 19.92|1075 Hispaniola (cacicados taínos);1087 Hispaniola (cacicados taínos);1099 Hispaniola (cacicados taínos)
Cap-Haïtien -72.2 19.76|1075 Hispaniola (cacicados taínos);1087 Hispaniola (cacicados taínos);1099 Hispaniola (cacicados taínos)
Porto_Príncipe -72.34 18.54|1075 Hispaniola (cacicados taínos);1087 Hispaniola (cacicados taínos);1099 Hispaniola (cacicados taínos)
Pune 73.86 18.52|1075 Sultanato Bahmânida;1087 Sultanato Bahmânida;1099 Sultanato Bahmânida
Nashik 73.79 20.0|1075 Sultanato Bahmânida;1087 Sultanato Bahmânida;1099 Sultanato Bahmânida
Raigad 73.44 18.23|1075 Sultanato Bahmânida;1087 Sultanato Bahmânida;1099 Sultanato Bahmânida
Porto_Longone 10.4 42.77|1075 Coroa de Aragão;1087 Coroa de Aragão;1099 Coroa de Aragão
Golmud 94.9 36.4|1075 Kokonor (tibetanos e mongóis locais);1087 Kokonor (tibetanos e mongóis locais);1099 Kokonor (tibetanos e mongóis locais)
Lefkada 20.7 38.75|1075 Condado Palatino de Cefalônia e Zacinto ;1087 Condado Palatino de Cefalônia e Zacinto ;1099 Condado Palatino de Cefalônia e Zacinto 
Urga 106.9 47.92|1075 Yuan do Norte (mongóis do norte);1087 Yuan do Norte (mongóis do norte);1099 Yuan do Norte (mongóis do norte)
Lêucade 20.7 38.83|1075 Condado Palatino de Cefalônia e Zacinto ;1087 Condado Palatino de Cefalônia e Zacinto ;1099 Condado Palatino de Cefalônia e Zacinto 
Mahón 4.26 39.88|1075 Coroa de Aragão;1087 Coroa de Aragão;1099 Coroa de Aragão
Orbetello 11.21 42.46|1075 Coroa de Aragão;1087 Coroa de Aragão;1099 Coroa de Aragão
Imotski 17.21 43.45|1075 Reino da Hungria;1087 Reino da Hungria;1099 Reino da Hungria
San_Sebastián -1.98 43.32|1075 Coroa de Castela;1087 Coroa de Castela;1099 Coroa de Castela
Sambalpur 83.97 21.47|1075 Reino de Patna (chauhans);1087 Reino de Patna (chauhans);1099 Reino de Patna (chauhans)
Balangir 83.49 20.72|1075 Reino de Patna (chauhans);1087 Reino de Patna (chauhans);1099 Reino de Patna (chauhans)
Nsawam -0.35 5.81|1075 Acãs de Akwamu (chefias);1087 Acãs de Akwamu (chefias);1099 Acãs de Akwamu (chefias)
Nagpur 79.09 21.15|1075 Chefias gonds de Deogarh;1087 Chefias gonds de Deogarh;1099 Chefias gonds de Deogarh
Katmandu 85.32 27.71|1075 Reino Malla (Yaksha Malla);1087 Reino Malla (Yaksha Malla);1099 Reino Malla (Yaksha Malla)
Kherson 32.61 46.64|1075 Campos Selvagens (estepe);1087 Campos Selvagens (estepe);1099 Campos Selvagens (estepe)
Santo_Domingo -69.9 18.48|1075 Hispaniola (cacicados taínos);1087 Hispaniola (cacicados taínos);1099 Hispaniola (cacicados taínos)
Varsóvia 21.01 52.23|1075 Ducado da Mas;1087 Ducado da Mas;1099 Ducado da Mas
Faenza 11.88 44.29|1075 Faenza;1087 Faenza;1099 Faenza
Módena 10.93 44.65|1075 Ducado de;1087 Ducado de;1099 Ducado de
Tournai 3.39 50.61|1075 Reino da França;1087 Reino da França;1099 Reino da França
Groninga 6.57 53.22|1075 Groninga e;1087 Groninga e;1099 Groninga e
Utrecht 5.12 52.09|1075 Principado-Bispado de Utr;1087 Principado-Bispado de Utr;1099 Principado-Bispado de Utr
Basileia 7.59 47.55|1075 Cidade Livre;1087 Cidade Livre;1099 Cidade Livre
Lugano 8.95 46.01|1075 Ducado de Milão;1087 Ducado de Milão;1099 Ducado de Milão
Kufstein 12.17 47.58|1075 Ducado da Baviera-Lan;1087 Ducado da Baviera-Lan;1099 Ducado da Baviera-Lan
Cleves 6.14 51.79|1075 Ducado de Cle;1087 Ducado de Cle;1099 Ducado de Cle
Düsseldorf 6.78 51.23|1075 Ducados de Jülich e;1087 Ducados de Jülich e;1099 Ducados de Jülich e
Marrakech -7.99 31.63|1075 Emirado de Mar;1087 Emirado de Mar;1099 Emirado de Mar
Orã -0.64 35.7|1075 Reino Zia;1087 Reino Zia;1099 Reino Zia
Constantina 6.61 36.36|1075 Reino Haf;1087 Reino Haf;1099 Reino Haf
Meca 39.83 21.42|1075 Xerifado de Meca (vas;1087 Xerifado de Meca (vas;1099 Xerifado de Meca (vas
Maraş 36.93 37.58|1075 Beilhique de Dul;1087 Beilhique de Dul;1099 Beilhique de Dul
Astracã 48.03 46.35|1075 Grande Horda;1087 Grande Horda;1099 Grande Horda
Chanderi 78.14 24.71|1075 Sultanato de Mal;1087 Sultanato de Mal;1099 Sultanato de Mal
Mandu 75.4 22.36|1075 Sultanato de Mal;1087 Sultanato de Mal;1099 Sultanato de Mal
Golconda 78.4 17.38|1075 Sultanato Bah;1087 Sultanato Bah;1099 Sultanato Bah
Sadiya 95.67 27.83|1075 Reino Chu;1087 Reino Chu;1099 Reino Chu
Kalutara 79.96 6.58|1075 Reino de Kotte;1087 Reino de Kotte;1099 Reino de Kotte
Ratnapura 80.4 6.68|1075 Reino de Kotte;1087 Reino de Kotte;1099 Reino de Kotte
Toungoo 96.43 18.94|1075 Reino de Ava;1087 Reino de Ava;1099 Reino de Ava
Pegu 96.48 17.34|1075 Reino de Han;1087 Reino de Han;1099 Reino de Han
Johor Bahru 103.74 1.5|1075 Sultanato de Mal;1087 Sultanato de Mal;1099 Sultanato de Mal
Pasai 97.15 5.1|1075 Reinos do nor;1087 Reinos do nor;1099 Reinos do nor
Muscat 58.55 23.55|1075 Reino de Orm;1087 Reino de Orm;1099 Reino de Orm
Manama 50.55 26.15|1075 Bahrein (Sul;1087 Bahrein (Sul;1099 Bahrein (Sul
Saná 44.2 15.35|1075 Imamato;1087 Imamato;1099 Imamato
Soba 32.68 15.52|1075 Reino de Aló;1087 Reino de Aló;1099 Reino de Aló
Tzintzuntzan -101.58 19.63|1075 Reino Pur;1087 Reino Pur;1099 Reino Pur
Mérida (T'hó) -89.62 20.97|1075 Chakán;1087 Chakán;1099 Chakán
Chichén -88.57 20.68|1075 Cupul;1087 Cupul;1099 Cupul
Chetumal -88.3 18.5|1075 Chetumal;1087 Chetumal;1099 Chetumal
Quito -78.51 -0.22|1075 Império Inca;1087 Império Inca;1099 Império Inca
Lima -77.03 -12.05|1075 Império Inca;1087 Império Inca;1099 Império Inca
Camerino 13.07 43.14|1075 Senhorio de Camerino;1087 Senhorio de Camerino;1099 Senhorio de Camerino
Raigama 80.1 6.7|1075 Reino de Kotte;1087 Reino de Kotte;1099 Reino de Kotte
Cidade_do_México -99.13 19.43|1075 Império Asteca;1087 Império Asteca;1099 Império Asteca
Guatemala -90.73 14.56|1075 América Central (estados maias e outros ;1087 América Central (estados maias e outros ;1099 América Central (estados maias e outros 
Santa_Marta -74.2 11.23|1075 Kogui/Kaggabba;1087 Kogui/Kaggabba;1099 Kogui/Kaggabba
Panamá -79.52 8.98|1075 Povos indígenas;1087 Povos indígenas;1099 Povos indígenas
Taungu 96.43 18.94|1075 Reino de Ava;1087 Reino de Ava;1099 Reino de Ava
Agadir -9.55 30.42|1075 Chefias do Sus;1087 Chefias do Sus;1099 Chefias do Sus
Sana 44.21 15.35|1075 Imamato zaidita do Iêmen;1087 Imamato zaidita do Iêmen;1099 Imamato zaidita do Iêmen
Providência -81.37 13.35|1075 Muíscas e outros povos indígenas;1087 Muíscas e outros povos indígenas;1099 Muíscas e outros povos indígenas
Siak 102.05 0.8|1075 Sultanato de Malaca;1087 Sultanato de Malaca;1099 Sultanato de Malaca
Orenburg 55.1 51.77|1075 Grande Horda Nogai;1087 Grande Horda Nogai;1099 Grande Horda Nogai
Kuala_Selangor 101.28 3.33|1075 Sultanato de Malaca;1087 Sultanato de Malaca;1099 Sultanato de Malaca
Roatán -86.53 16.33|1075 América Central (estados maias e outros ;1087 América Central (estados maias e outros ;1099 América Central (estados maias e outros 
Bejaia 5.07 36.75|1075 Reino Haféssida de Túnis;1087 Reino Haféssida de Túnis;1099 Reino Haféssida de Túnis
Galle 80.22 6.06|1075 Reino de Kotte;1087 Reino de Kotte;1099 Reino de Kotte
Hyderabad-Sind 68.37 25.39|1075 Sind (dinastia Samma);1087 Sind (dinastia Samma);1099 Sind (dinastia Samma)
Ormuz 56.46 27.09|1075 Reino de Ormuz;1087 Reino de Ormuz;1099 Reino de Ormuz
Mossuril 40.6 -14.95|1075 Povos bantos;1087 Povos bantos;1099 Povos bantos
Marraquexe_45 -7.99 31.63|1075 Emirado de Marraquexe (Hintata);1087 Emirado de Marraquexe (Hintata);1099 Emirado de Marraquexe (Hintata)
Sulzbach 11.75 49.5|1075 Ducado da Baviera-Landshut;1087 Ducado da Baviera-Landshut;1099 Ducado da Baviera-Landshut
Elista 44.27 46.31|1075 Grande Horda;1087 Grande Horda;1099 Grande Horda
Mascate 58.55 23.6|1075 Reino de Ormuz;1087 Reino de Ormuz;1099 Reino de Ormuz
Kingston_Jamaica -76.8 18.02|1075 Jamaica (taínos);1087 Jamaica (taínos);1099 Jamaica (taínos)
Skradin 15.93 43.82|1075 Reino da Hungria;1087 Reino da Hungria;1099 Reino da Hungria
Neuburg 11.18 48.73|1075 Ducado da Baviera-Landshut;1087 Ducado da Baviera-Landshut;1099 Ducado da Baviera-Landshut
Cochim 76.26 9.95|1075 Reino de Cochim;1087 Reino de Cochim;1099 Reino de Cochim
Quilon 76.6 8.9|1075 Principados do centro do Kerala (Kayamku;1087 Principados do centro do Kerala (Kayamku;1099 Principados do centro do Kerala (Kayamku
Pungo_Andongo 15.58 -9.67|1075 Povos bantos;1087 Povos bantos;1099 Povos bantos
São_Tomé_de_Meliapor 80.25 13.02|1075 Império de Vijayanagara;1087 Império de Vijayanagara;1099 Império de Vijayanagara
Nojpetén -89.89 16.93|1075 América Central (estados maias e outros ;1087 América Central (estados maias e outros ;1099 América Central (estados maias e outros 
Machilipatnam 81.14 16.19|1075 Reino de Orissa (Gajapati);1087 Reino de Orissa (Gajapati);1099 Reino de Orissa (Gajapati)
Rasht 49.58 37.28|1075 Principados do Cáspio (Gilan e Mazandara;1087 Principados do Cáspio (Gilan e Mazandara;1099 Principados do Cáspio (Gilan e Mazandara
Ouidah 2.09 6.4|1075 Chefias huedás (Savi);1087 Chefias huedás (Savi);1099 Chefias huedás (Savi)
Tiberíades 35.53 32.79|1075 Sultanato Mameluco;1087 Sultanato Mameluco;1099 Sultanato Mameluco
Haifa 34.99 32.82|1075 Sultanato Mameluco;1087 Sultanato Mameluco;1099 Sultanato Mameluco
Girga 31.89 26.34|1075 Sultanato Mameluco;1087 Sultanato Mameluco;1099 Sultanato Mameluco
Mulhouse 7.34 47.75|1075 Cidade Livre Imperial de Mulhouse;1087 Cidade Livre Imperial de Mulhouse;1099 Cidade Livre Imperial de Mulhouse
El_Jadida -8.5 33.25|1075 Emirado de Marraquexe (Hintata);1087 Emirado de Marraquexe (Hintata);1099 Emirado de Marraquexe (Hintata)
Sennar 33.57 13.55|1075 Reino de Alódia (Soba);1087 Reino de Alódia (Soba);1099 Reino de Alódia (Soba)
El_Obeid 30.22 13.18|1075 Reino de Alódia (Soba);1087 Reino de Alódia (Soba);1099 Reino de Alódia (Soba)
Bratislava 17.11 48.15|1075 Reino da Hun;1087 Reino da Hun;1099 Reino da Hun
Bender 29.48 46.83|1075 Principado da Mol;1087 Principado da Mol;1099 Principado da Mol
Náuplia 22.8 37.57|1075 República de Ven;1087 República de Ven;1099 República de Ven
Naxos 25.45 37.07|1075 Ducado de Naxos;1087 Ducado de Naxos;1099 Ducado de Naxos
Casale 8.45 45.13|1075 Marquesado de Mon;1087 Marquesado de Mon;1099 Marquesado de Mon
Mântua 10.79 45.16|1075 Marquesado de Mân;1087 Marquesado de Mân;1099 Marquesado de Mân
Chambéry 5.92 45.57|1075 Ducado de Sab;1087 Ducado de Sab;1099 Ducado de Sab
Lausanne 6.63 46.52|1075 Principado-Bispado de Lau;1087 Principado-Bispado de Lau;1099 Principado-Bispado de Lau
Genebra 6.14 46.2|1075 Principado-Bispado de Gen;1087 Principado-Bispado de Gen;1099 Principado-Bispado de Gen
Nantes -1.55 47.22|1075 Ducado da Bre;1087 Ducado da Bre;1099 Ducado da Bre
Constança 9.18 47.685|1075 Cidade Livre Imperial de Con;1087 Cidade Livre Imperial de Con;1099 Cidade Livre Imperial de Con
Shamakhi 48.64 40.63|1075 Xirvan;1087 Xirvan;1099 Xirvan
Hampi 76.46 15.34|1075 Império de Vij;1087 Império de Vij;1099 Império de Vij
Ava 95.98 21.86|1075 Reino de Ava;1087 Reino de Ava;1099 Reino de Ava
Montevidéu -56.1 -34.7|1075 Charruas;1087 Charruas;1099 Charruas
Corrientes -58.7 -27.6|1075 Charruas;1087 Charruas;1099 Charruas
Salto -57.5 -31.4|1075 Charruas;1087 Charruas;1099 Charruas
Pinerolo 7.33 44.88|1075 Ducado de Saboia;1087 Ducado de Saboia;1099 Ducado de Saboia
Gex 6.06 46.33|1075 Ducado de Saboia;1087 Ducado de Saboia;1099 Ducado de Saboia
Thonon 6.48 46.37|1075 Ducado de Saboia;1087 Ducado de Saboia;1099 Ducado de Saboia
Szigetvár 17.8 46.05|1075 Reino da Hungria;1087 Reino da Hungria;1099 Reino da Hungria
La_Goleta 10.305 36.818|1075 Reino Haféssida de Túnis;1087 Reino Haféssida de Túnis;1099 Reino Haféssida de Túnis
Vilcabamba -73.2 -12.9|1075 Império Inca;1087 Império Inca;1099 Império Inca
Salvador -38.5 -12.97|1075 Povos indígenas;1087 Povos indígenas;1099 Povos indígenas
Bourg 5.23 46.2|1075 Ducado de Saboia;1087 Ducado de Saboia;1099 Ducado de Saboia
Fiľakovo 19.82 48.27|1075 Reino da Hungria;1087 Reino da Hungria;1099 Reino da Hungria
Bourg-en-Bresse 5.23 46.2|1075 Ducado de Saboia;1087 Ducado de Saboia;1099 Ducado de Saboia
Brașov 25.6 45.65|1075 Reino da Hungria;1087 Reino da Hungria;1099 Reino da Hungria
Yangon 96.15 16.8|1075 Reino de Hanthawaddy (Pegu);1087 Reino de Hanthawaddy (Pegu);1099 Reino de Hanthawaddy (Pegu)
Lučenec_Sul 19.66 48.2|1075 Reino da Hungria;1087 Reino da Hungria;1099 Reino da Hungria
Košice 21.26 48.72|1075 Reino da Hungria;1087 Reino da Hungria;1099 Reino da Hungria
Palmares -36.05 -9.17|1075 Povos indígenas;1087 Povos indígenas;1099 Povos indígenas
Jacarta 106.83 -6.18|1075 Reino da Sunda (Pajajaran);1087 Reino da Sunda (Pajajaran);1099 Reino da Sunda (Pajajaran)
Karlsruhe 8.4 49.01|1075 Margraviato de Baden;1087 Margraviato de Baden;1099 Margraviato de Baden
Kassa_Košice 21.26 48.72|1075 Reino da Hungria;1087 Reino da Hungria;1099 Reino da Hungria
Satu_Mare 22.88 47.79|1075 Reino da Hungria;1087 Reino da Hungria;1099 Reino da Hungria
Fenestrelle 7.05 45.04|1075 Ducado de Saboia;1087 Ducado de Saboia;1099 Ducado de Saboia
Lugoj 21.9 45.69|1075 Reino da Hungria;1087 Reino da Hungria;1099 Reino da Hungria
Debrecen 21.63 47.53|1075 Reino da Hungria;1087 Reino da Hungria;1099 Reino da Hungria
Bahawalpur 71.68 29.4|1075 Sultanato de Multan (Langah);1087 Sultanato de Multan (Langah);1099 Sultanato de Multan (Langah)
Serang 106.15 -6.15|1075 Reino da Sunda (Pajajaran);1087 Reino da Sunda (Pajajaran);1099 Reino da Sunda (Pajajaran)
Nagykanizsa 16.99 46.45|1075 Reino da Hungria;1087 Reino da Hungria;1099 Reino da Hungria
Vác 19.13 47.78|1075 Reino da Hungria;1087 Reino da Hungria;1099 Reino da Hungria
Şamaxı 48.64 40.63|1075 Xirvan (xirvanxás);1087 Xirvan (xirvanxás);1099 Xirvan (xirvanxás)
Rastatt 8.2 48.86|1075 Margraviato de Baden;1087 Margraviato de Baden;1099 Margraviato de Baden
Cao_Bằng 106.26 22.67|1075 Đại Việt (dinastia Lê);1087 Đại Việt (dinastia Lê);1099 Đại Việt (dinastia Lê)
Hue 107.59 16.46|1075 Đại Việt (dinastia Lê);1087 Đại Việt (dinastia Lê);1099 Đại Việt (dinastia Lê)
Kinsale -8.52 51.71|1075 Senhorio da Irlanda (Inglaterra);1087 Senhorio da Irlanda (Inglaterra);1099 Senhorio da Irlanda (Inglaterra)
Nijni_Novgorod 44.0 56.33|1075 Grão-Principado de Moscou;1087 Grão-Principado de Moscou;1099 Grão-Principado de Moscou
Budapeste_46 19.04 47.5|1075 Reino da Hungria;1087 Reino da Hungria;1099 Reino da Hungria
Recife -34.93 -8.06|1075 Povos indígenas;1087 Povos indígenas;1099 Povos indígenas
Stralsund 13.08 54.31|1075 Ducado da Pomerânia;1087 Ducado da Pomerânia;1099 Ducado da Pomerânia
Kołobrzeg 15.6 54.15|1075 Ducado da Pomerânia;1087 Ducado da Pomerânia;1099 Ducado da Pomerânia
Lębork 17.75 54.54|1075 Ducado da Pomerânia;1087 Ducado da Pomerânia;1099 Ducado da Pomerânia
Gryfino_leste 14.6 53.25|1075 Ducado da Pomerânia;1087 Ducado da Pomerânia;1099 Ducado da Pomerânia
Sedan 4.94 49.7|1075 Senhorio de Sedan;1087 Senhorio de Sedan;1099 Senhorio de Sedan
Limerick -8.6 52.65|1075 Senhorio da Irlanda (Inglaterra);1087 Senhorio da Irlanda (Inglaterra);1099 Senhorio da Irlanda (Inglaterra)
Belize -88.2 17.5|1075 Dzuluinicob (província maia);1087 Dzuluinicob (província maia);1099 Dzuluinicob (província maia)
Budapeste_45 19.04 47.5|1075 Reino da Hungria;1087 Reino da Hungria;1099 Reino da Hungria
Bratislava_45 17.11 48.17|1075 Reino da Hungria;1087 Reino da Hungria;1099 Reino da Hungria
Nagapattinam 79.83 10.77|1075 Império de Vijayanagara;1087 Império de Vijayanagara;1099 Império de Vijayanagara
Philippeville 4.54 50.2|1075 Principado-Bispado de Liège;1087 Principado-Bispado de Liège;1099 Principado-Bispado de Liège
Mariembourg 4.52 50.1|1075 Principado-Bispado de Liège;1087 Principado-Bispado de Liège;1099 Principado-Bispado de Liège
Komárno 18.13 47.76|1075 Reino da Hungria;1087 Reino da Hungria;1099 Reino da Hungria
Mumbai 72.88 19.07|1075 Sultanato de Guzerate;1087 Sultanato de Guzerate;1099 Sultanato de Guzerate
Padang 100.4 -0.93|1075 Reino de Pagaruyung (Minangkabau);1087 Reino de Pagaruyung (Minangkabau);1099 Reino de Pagaruyung (Minangkabau)
Colônia_do_Sacramento -57.75 -34.42|1075 Charruas, chanás e guaranis;1087 Charruas, chanás e guaranis;1099 Charruas, chanás e guaranis
Bratislava_44 17.11 48.15|1075 Reino da Hungria;1087 Reino da Hungria;1099 Reino da Hungria
Neuchâtel 6.93 47.0|1075 Condado de Neuchâtel;1087 Condado de Neuchâtel;1099 Condado de Neuchâtel
Caracas -66.9 10.48|1075 Povos indígenas;1087 Povos indígenas;1099 Povos indígenas
Rosário -60.65 -32.95|1075 Puelmapu (mapuches, ranqueles e tehuelch;1087 Puelmapu (mapuches, ranqueles e tehuelch;1099 Puelmapu (mapuches, ranqueles e tehuelch
Brod 18.0 45.1|1075 Reino da Hungria;1087 Reino da Hungria;1099 Reino da Hungria
Thane 72.97 19.2|1075 Sultanato de Guzerate;1087 Sultanato de Guzerate;1099 Sultanato de Guzerate
Bassein 72.83 19.37|1075 Sultanato de Guzerate;1087 Sultanato de Guzerate;1099 Sultanato de Guzerate
Santo_Ângelo -54.26 -28.3|1075 Charruas, chanás e guaranis;1087 Charruas, chanás e guaranis;1099 Charruas, chanás e guaranis
Rivera -55.55 -30.9|1075 Charruas, chanás e guaranis;1087 Charruas, chanás e guaranis;1099 Charruas, chanás e guaranis
Masoller -55.19 -31.16|1075 Charruas, chanás e guaranis;1087 Charruas, chanás e guaranis;1099 Charruas, chanás e guaranis
Encarnação -55.87 -27.3|1075 Mbya;1087 Mbya;1099 Mbya
Gondar 37.46 12.6|1075 Abissínia;1087 Abissínia;1099 Abissínia
Quelimane 36.89 -17.88|1075 Povos bantos;1087 Povos bantos;1099 Povos bantos
Antananarivo 47.52 -18.91|1075 Chefias merinas;1087 Chefias merinas;1099 Chefias merinas
La_Paz -68.15 -16.5|1075 Império Inca;1087 Império Inca;1099 Império Inca
Cēsis 25.27 57.31|1075 Livônia (Ordem;1087 Livônia (Ordem;1099 Livônia (Ordem
Jelgava 23.72 56.65|1075 Livônia (Ordem;1087 Livônia (Ordem;1099 Livônia (Ordem
Kazan 49.12 55.79|1075 Canato de Caz;1087 Canato de Caz;1099 Canato de Caz
Ufa 55.97 54.74|1075 Bashk;1087 Bashk;1099 Bashk
Dithmarschen_Heide 9.1 54.2|1075 República de Dith;1087 República de Dith;1099 República de Dith
Kassel 9.48 51.31|1075 Landgraviato de Hesse;1087 Landgraviato de Hesse;1099 Landgraviato de Hesse
Jever 7.9 53.57|1075 Senhorio de Jever;1087 Senhorio de Jever;1099 Senhorio de Jever
Metz 6.18 49.12|1075 Bispados de Metz;1087 Bispados de Metz;1099 Bispados de Metz
Montalcino 11.49 43.06|1075 República de Siena;1087 República de Siena;1099 República de Siena
Quios 26.1 38.37|1075 Quios;1087 Quios;1099 Quios
Ulcinj 19.21 41.93|1075 República de Ven;1087 República de Ven;1099 República de Ven
Colombo 79.86 6.93|1075 Reino de Kotte/Ceilão;1087 Reino de Kotte/Ceilão;1099 Reino de Kotte/Ceilão
Kotte 79.9 6.89|1075 Reino de Kotte;1087 Reino de Kotte;1099 Reino de Kotte
Mrauk-U 93.19 20.59|1075 Reino de Mrauk;1087 Reino de Mrauk;1099 Reino de Mrauk
Chiang_Mai 98.98 18.79|1075 Reino de Lan Na;1087 Reino de Lan Na;1099 Reino de Lan Na
Ayutthaya 100.57 14.35|1075 Reino de Ayutthaya (Sião);1087 Reino de Ayutthaya (Sião);1099 Reino de Ayutthaya (Sião)
Vientiane 102.6 17.97|1075 Reino de Lan Xang;1087 Reino de Lan Xang;1099 Reino de Lan Xang
Mombaça 39.60 -3.95|1075 Sultanato de Mom;1087 Sultanato de Mom;1099 Sultanato de Mom
Gao -0.04 16.27|1075 Império Songai;1087 Império Songai;1099 Império Songai
Temuco -72.6 -38.74|1075 Wallmapu;1087 Wallmapu;1099 Wallmapu
Ehrenbreitstein 7.615 50.365|1075 Eleitorado de Tré;1087 Eleitorado de Tré;1099 Eleitorado de Tré
Reval 24.75 59.44|1075 Livônia (Ordem Teutônica);1087 Livônia (Ordem Teutônica);1099 Livônia (Ordem Teutônica)
Põltsamaa 25.97 58.65|1075 Livônia (Ordem Teutônica);1087 Livônia (Ordem Teutônica);1099 Livônia (Ordem Teutônica)
Udaipur 73.71 24.58|1075 Reinos rajputes (Mewar, Marwar, Amber e ;1087 Reinos rajputes (Mewar, Marwar, Amber e ;1099 Reinos rajputes (Mewar, Marwar, Amber e 
Angol -72.7 -37.8|1075 Wallmapu (mapuches independentes);1087 Wallmapu (mapuches independentes);1099 Wallmapu (mapuches independentes)
Pärnu 24.5 58.39|1075 Bispado de Ösel-Wiek;1087 Bispado de Ösel-Wiek;1099 Bispado de Ösel-Wiek
Amboina 128.18 -3.7|1075 Molucas (Ternate, Tidore e outros);1087 Molucas (Ternate, Tidore e outros);1099 Molucas (Ternate, Tidore e outros)
Mergui 98.6 12.44|1075 Reino de Ayutthaya (Sião);1087 Reino de Ayutthaya (Sião);1099 Reino de Ayutthaya (Sião)
Osorno -73.14 -40.57|1075 Wallmapu (mapuches independentes);1087 Wallmapu (mapuches independentes);1099 Wallmapu (mapuches independentes)
Mirandola 11.07 44.89|1075 Condado de Mirandola;1087 Condado de Mirandola;1099 Condado de Mirandola
Savanur 75.33 14.97|1075 Império de Vijayanagara;1087 Império de Vijayanagara;1099 Império de Vijayanagara
Lassa 91.1 29.65|1075 Tibete (Rinpungpa);1087 Tibete (Rinpungpa);1099 Tibete (Rinpungpa)
Gingee 79.42 12.25|1075 Império de Vijayanagara;1087 Império de Vijayanagara;1099 Império de Vijayanagara
Vellore 79.13 12.92|1075 Império de Vijayanagara;1087 Império de Vijayanagara;1099 Império de Vijayanagara
Vinnytsia 28.47 49.23|1075 Grão-Ducado da Lituânia;1087 Grão-Ducado da Lituânia;1099 Grão-Ducado da Lituânia
Kolar 78.13 13.14|1075 Império de Vijayanagara;1087 Império de Vijayanagara;1099 Império de Vijayanagara
Chyhyryn 32.66 49.08|1075 Grão-Ducado da Lituânia;1087 Grão-Ducado da Lituânia;1099 Grão-Ducado da Lituânia
Bratslav 28.94 48.82|1075 Grão-Ducado da Lituânia;1087 Grão-Ducado da Lituânia;1099 Grão-Ducado da Lituânia
Bila_Tserkva 30.11 49.8|1075 Grão-Ducado da Lituânia;1087 Grão-Ducado da Lituânia;1099 Grão-Ducado da Lituânia
Kyiv 30.52 50.45|1075 Grão-Ducado da Lituânia;1087 Grão-Ducado da Lituânia;1099 Grão-Ducado da Lituânia
Poltava 34.55 49.59|1075 Grão-Ducado da Lituânia;1087 Grão-Ducado da Lituânia;1099 Grão-Ducado da Lituânia
Madras 80.27 13.08|1075 Império de Vijayanagara;1087 Império de Vijayanagara;1099 Império de Vijayanagara
Gurramkonda 78.58 13.78|1075 Império de Vijayanagara;1087 Império de Vijayanagara;1099 Império de Vijayanagara
Kadapa 78.82 14.47|1075 Império de Vijayanagara;1087 Império de Vijayanagara;1099 Império de Vijayanagara
Arcot 79.33 12.9|1075 Império de Vijayanagara;1087 Império de Vijayanagara;1099 Império de Vijayanagara
Mangalore 74.86 12.88|1075 Império de Vijayanagara;1087 Império de Vijayanagara;1099 Império de Vijayanagara
Hofuf 49.58 25.38|1075 Tribos árabes;1087 Tribos árabes;1099 Tribos árabes
Ramanathapuram 78.83 9.37|1075 Império de Vijayanagara;1087 Império de Vijayanagara;1099 Império de Vijayanagara
Nikopol 34.4 47.57|1075 Campos Selvagens (estepe);1087 Campos Selvagens (estepe);1099 Campos Selvagens (estepe)
Surat 72.83 21.2|1075 Sultanato de Guzerate;1087 Sultanato de Guzerate;1099 Sultanato de Guzerate
Bharuch 72.99 21.7|1075 Sultanato de Guzerate;1087 Sultanato de Guzerate;1099 Sultanato de Guzerate
Savannah -81.09 32.08|1075 Chefias mississipianas (Coosa e outras);1087 Chefias mississipianas (Coosa e outras);1099 Chefias mississipianas (Coosa e outras)
Pensacola -87.2 30.42|1075 None;1087 None;1099 None
Rajpipla 73.5 21.87|1075 Sultanato de Guzerate;1087 Sultanato de Guzerate;1099 Sultanato de Guzerate
Jaipur 75.79 26.91|1075 Reinos rajputes (Mewar, Marwar, Amber e ;1087 Reinos rajputes (Mewar, Marwar, Amber e ;1099 Reinos rajputes (Mewar, Marwar, Amber e 
Tiruchirappalli 78.7 10.8|1075 Império de Vijayanagara;1087 Império de Vijayanagara;1099 Império de Vijayanagara
Karikal 79.83 10.92|1075 Império de Vijayanagara;1087 Império de Vijayanagara;1099 Império de Vijayanagara
Mysore 76.64 12.3|1075 Império de Vijayanagara;1087 Império de Vijayanagara;1099 Império de Vijayanagara
Bednur 75.03 13.82|1075 Império de Vijayanagara;1087 Império de Vijayanagara;1099 Império de Vijayanagara
Gorkha 84.63 28.0|1075 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1087 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1099 Reinos Chaubisi (Lamjung, Tanahun, Palpa
Chitradurga 76.4 14.23|1075 Império de Vijayanagara;1087 Império de Vijayanagara;1099 Império de Vijayanagara
Montgomery -86.3 32.38|1075 Chefias mississipianas (Coosa e outras);1087 Chefias mississipianas (Coosa e outras);1099 Chefias mississipianas (Coosa e outras)
Mendoza -68.84 -32.89|1075 Puelmapu (mapuches, ranqueles e tehuelch;1087 Puelmapu (mapuches, ranqueles e tehuelch;1099 Puelmapu (mapuches, ranqueles e tehuelch
Akhaltsikhe 42.98 41.64|1075 Atabegado;1087 Atabegado;1099 Atabegado
Burhanpur 76.23 21.31|1075 Sultanato de Kha;1087 Sultanato de Kha;1099 Sultanato de Kha
Luanda 13.24 -8.84|1075 Reino do Congo;1087 Reino do Congo;1099 Reino do Congo
San_Luis_Potosí -100.98 22.15|1075 Grande Chich;1087 Grande Chich;1099 Grande Chich
Aquisgrano_Rheinberg 6.6 51.55|1075 Eleitorado de Col;1087 Eleitorado de Col;1099 Eleitorado de Col
Göttingen 9.93 51.53|1075 Principado de Cal;1087 Principado de Cal;1099 Principado de Cal
Osterode 10.25 51.73|1075 Principado de Gru;1087 Principado de Gru;1099 Principado de Gru
Rheinberg 6.6 51.55|1075 Eleitorado de Colônia;1087 Eleitorado de Colônia;1099 Eleitorado de Colônia
Hetu_Ala 124.87 41.7|1075 Tribos jurchéns;1087 Tribos jurchéns;1099 Tribos jurchéns
Hanôver 9.73 52.37|1075 Principado de Calenberg-Göttingen;1087 Principado de Calenberg-Göttingen;1099 Principado de Calenberg-Göttingen
Bogor 106.8 -6.6|1075 Reino da Sunda (Pajajaran);1087 Reino da Sunda (Pajajaran);1099 Reino da Sunda (Pajajaran)
Olivença -7.1 38.68|1075 Reino de Portugal;1087 Reino de Portugal;1099 Reino de Portugal
Fort-Dauphin 46.98 -25.0|1075 Povos e chefias de Madagascar;1087 Povos e chefias de Madagascar;1099 Povos e chefias de Madagascar
Santa_Fé -105.94 35.69|1075 Pewa;1087 Pewa;1099 Pewa
Québec -71.21 46.81|1075 Caçadores-coletores da floresta subártic;1087 Caçadores-coletores da floresta subártic;1099 Caçadores-coletores da floresta subártic
Kumasi -1.62 6.69|1075 Estados acãs do interior;1087 Estados acãs do interior;1099 Estados acãs do interior
El_Fasher 25.35 13.63|1075 Reino Tunjur (Darfur);1087 Reino Tunjur (Darfur);1099 Reino Tunjur (Darfur)
Abomei 1.99 7.19|1075 Chefias do planalto de Abomé;1087 Chefias do planalto de Abomé;1099 Chefias do planalto de Abomé
Vercelli 8.42 45.32|1075 Ducado de Sab;1087 Ducado de Sab;1099 Ducado de Sab
Donauwörth 10.78 48.72|1075 Cidade Livre de Don;1087 Cidade Livre de Don;1099 Cidade Livre de Don
Asirgarh 76.29 21.47|1075 Sultanato de Kha;1087 Sultanato de Kha;1099 Sultanato de Kha
Agartala 91.28 23.83|1075 Reino de Trip;1087 Reino de Trip;1099 Reino de Trip
Shigatse 88.88 29.27|1075 Tibete;1087 Tibete;1099 Tibete
Tainan 120.2 23.0|1075 Povos indígenas de T/Povos aborígenes;1087 Povos indígenas de T/Povos aborígenes;1099 Povos indígenas de T/Povos aborígenes
Benguela 13.4 -12.58|1075 Povos bantos;1087 Povos bantos;1099 Povos bantos
Arguim -16.45 20.6|1075 Arguim (P;1087 Arguim (P;1099 Arguim (P
Yeniseysk 92.17 58.45|1075 Povos da Sibéria (evenques, iacutos, sam;1087 Povos da Sibéria (evenques, iacutos, sam;1099 Povos da Sibéria (evenques, iacutos, sam
Annapolis_Royal -65.4 44.75|1075 Mi'kma'ki (mi'kmaq);1087 Mi'kma'ki (mi'kmaq);1099 Mi'kma'ki (mi'kmaq)
Port_Royal_Acádia -65.5 44.75|1075 Mi'kma'ki (mi'kmaq);1087 Mi'kma'ki (mi'kmaq);1099 Mi'kma'ki (mi'kmaq)
Port_Royal -65.5 44.75|1075 Mi'kma'ki (mi'kmaq);1087 Mi'kma'ki (mi'kmaq);1099 Mi'kma'ki (mi'kmaq)
Georgetown -58.16 6.81|1075 Povos indígenas;1087 Povos indígenas;1099 Povos indígenas
Fushun 123.92 41.87|1075 Dinastia Ming;1087 Dinastia Ming;1099 Dinastia Ming
Bone 120.25 -4.54|1075 Reino de Bone;1087 Reino de Bone;1099 Reino de Bone
Frankenthal 8.35 49.53|1075 Eleitorado do Pal;1087 Eleitorado do Pal;1099 Eleitorado do Pal
Amberg 11.86 49.44|1075 Eleitorado do Palatinado;1087 Eleitorado do Palatinado;1099 Eleitorado do Palatinado
Mogúncia 8.27 50.0|1075 Eleitorado de Mog;1087 Eleitorado de Mog;1099 Eleitorado de Mog
Würzburg 9.93 49.79|1075 Principado-Bispado de W;1087 Principado-Bispado de W;1099 Principado-Bispado de W
Magdeburgo 11.63 52.13|1075 Arcebispado de Mag;1087 Arcebispado de Mag;1099 Arcebispado de Mag
Wismar 11.46 53.89|1075 Ducado de Meck;1087 Ducado de Meck;1099 Ducado de Meck
Güstrow 12.18 53.8|1075 Ducado de Meck;1087 Ducado de Meck;1099 Ducado de Meck
Bremervörde 9.14 53.48|1075 Príncipe-Arc;1087 Príncipe-Arc;1099 Príncipe-Arc
Aarhus 10.15 56.16|1075 Dinamarca-N;1087 Dinamarca-N;1099 Dinamarca-N
Tsaparang 79.67 31.48|1075 Reino de Guge;1087 Reino de Guge;1099 Reino de Guge
Kaiyuan 124.04 42.54|1075 Dinastia Ming;1087 Dinastia Ming;1099 Dinastia Ming
Jinzhou 121.13 41.1|1075 Dinastia Ming;1087 Dinastia Ming;1099 Dinastia Ming
Keelung 121.74 25.13|1075 Povos indígenas de T/Povos aborígenes;1087 Povos indígenas de T/Povos aborígenes;1099 Povos indígenas de T/Povos aborígenes
Ilha_de_Moçambique 40.72 -15.03|1075 *;1087 *;1099 *
Plymouth_MA -70.67 41.96|1075 Povos algonquinos do litoral (powhatans,;1087 Povos algonquinos do litoral (powhatans,;1099 Povos algonquinos do litoral (powhatans,
Boston -71.06 42.36|1075 Povos algonquinos do litoral (powhatans,;1087 Povos algonquinos do litoral (powhatans,;1099 Povos algonquinos do litoral (powhatans,
Nova_Amsterdã -73.98 40.75|1075 Lenapes;1087 Lenapes;1099 Lenapes
Yakutsk 129.73 62.03|1075 Povos da Sibéria (evenques, iacutos, sam;1087 Povos da Sibéria (evenques, iacutos, sam;1099 Povos da Sibéria (evenques, iacutos, sam
Landau 8.12 49.2|1075 Cidade Livre de Land;1087 Cidade Livre de Land;1099 Cidade Livre de Land
Quilengues 14.08 -14.08|1075 Povos bantos;1087 Povos bantos;1099 Povos bantos
Caconda 15.06 -13.74|1075 Povos bantos;1087 Povos bantos;1099 Povos bantos
Colmar 7.36 48.08|1075 Alsácia (bispado de Estrasburgo, Décapol;1087 Alsácia (bispado de Estrasburgo, Décapol;1099 Alsácia (bispado de Estrasburgo, Décapol
Philippsburg 8.45 49.23|1075 Principado-Bispado de Esp;1087 Principado-Bispado de Esp;1099 Principado-Bispado de Esp
Tobago -60.7 11.23|1075 Tobago (caribes);1087 Tobago (caribes);1099 Tobago (caribes)
Erfurt 11.03 50.98|1075 Cidade de E;1087 Cidade de E;1099 Cidade de E
Mannheim 8.47 49.49|1075 Eleitorado do Palatinado;1087 Eleitorado do Palatinado;1099 Eleitorado do Palatinado
Saarbrücken 7.0 49.24|1075 Condados de Nassau;1087 Condados de Nassau;1099 Condados de Nassau
Nova_York -73.95 40.72|1075 Lenapes;1087 Lenapes;1099 Lenapes
Braunau 13.04 48.26|1075 Ducado da Baviera;1087 Ducado da Baviera;1099 Ducado da Baviera
Montreal_ -73.6 45.5|1075 Caçadores-coletores da floresta subártic;1087 Caçadores-coletores da floresta subártic;1099 Caçadores-coletores da floresta subártic
Frankfurt 8.68 50.11|1075 Cidade Livre;1087 Cidade Livre;1099 Cidade Livre
Urumqi 87.6 43.8|1075 Oirates (dörbetes, torgutes, khoshut e z;1087 Oirates (dörbetes, torgutes, khoshut e z;1099 Oirates (dörbetes, torgutes, khoshut e z
Montreal -73.57 45.5|1075 Caçadores-coletores da floresta subártic;1087 Caçadores-coletores da floresta subártic;1099 Caçadores-coletores da floresta subártic
Pointe-à-Pitre -61.53 16.24|1075 Caribes;1087 Caribes;1099 Caribes
Kinmen 118.37 24.45|1075 Dinastia Ming;1087 Dinastia Ming;1099 Dinastia Ming
Hong_Kong 114.15 22.35|1075 Dinastia Ming;1087 Dinastia Ming;1099 Dinastia Ming
Palembang 104.75 -2.98|1075 Reino de Palembang;1087 Reino de Palembang;1099 Reino de Palembang
Guastalla 10.65 44.92|1075 Condado de Gua;1087 Condado de Gua;1099 Condado de Gua
Halberstadt 11.05 51.9|1075 Principado-Bispado de Halb;1087 Principado-Bispado de Halb;1099 Principado-Bispado de Halb
Dege 98.58 31.81|1075 Kham;1087 Kham;1099 Kham
Guiyang 106.7 26.6|1075 Dinastia Ming;1087 Dinastia Ming;1099 Dinastia Ming
Guilin 110.28 25.28|1075 Dinastia Ming;1087 Dinastia Ming;1099 Dinastia Ming
Zhoushan 122.1 30.05|1075 Dinastia Ming;1087 Dinastia Ming;1099 Dinastia Ming
Xiamen_45 118.1 24.5|1075 Dinastia Ming;1087 Dinastia Ming;1099 Dinastia Ming
Santa_Cruz_45 -64.75 17.73|1075 None;1087 None;1099 None
Xiamen 118.1 24.47|1075 Dinastia Ming;1087 Dinastia Ming;1099 Dinastia Ming
Santa_Cruz -64.75 17.73|1075 None;1087 None;1099 None
Bremen_Stade 9.47 53.6|1075 Príncipe-Arcebispado d;1087 Príncipe-Arcebispado d;1099 Príncipe-Arcebispado d
Nizhnekolymsk 160.9 68.5|1075 Povos da Sibéria (even;1087 Povos da Sibéria (even;1099 Povos da Sibéria (even
Castries -60.99 14.01|1075 Caribes;1087 Caribes;1099 Caribes
Richmond -77.44 37.54|1075 Povos algonquinos do l;1087 Povos algonquinos do l;1099 Povos algonquinos do l
Aberdeen -2.15 57.15|1075 Reino da Esc;1087 Reino da Esc;1099 Reino da Esc
Orange 4.81 44.14|1075 Principado de Or;1087 Principado de Or;1099 Principado de Or
Copenhague_45 12.53 55.67|1075 Dinamarca-N;1087 Dinamarca-N;1099 Dinamarca-N
Trondheim 10.4 63.4|1075 Dinamarca-N;1087 Dinamarca-N;1099 Dinamarca-N
Chita 113.5 52.05|1075 Transba;1087 Transba;1099 Transba
Ha_Tinh 105.88 18.34|1075 Đại Việt (d;1087 Đại Việt (d;1099 Đại Việt (d
Cidade_do_Cabo 18.45 -33.95|1075 Povos cois;1087 Povos cois;1099 Povos cois
Paramaribo -55.2 5.82|1075 Povos da Gui;1087 Povos da Gui;1099 Povos da Gui
Erie_PA -80.08 42.1|1075 Eries;1087 Eries;1099 Eries
Nerchinsk 116.55 51.98|1075 Transbai;1087 Transbai;1099 Transbai
Caiena -52.33 4.92|1075 Povos da Gui;1087 Povos da Gui;1099 Povos da Gui
Saint-Louis -16.5 16.03|1075 Povos e che;1087 Povos e che;1099 Povos e che
Dinant 4.92 50.255|1075 Principado-Bispado de L;1087 Principado-Bispado de L;1099 Principado-Bispado de L
Estrasburgo 7.75 48.58|1075 Cidade Livre;1087 Cidade Livre;1099 Cidade Livre
Zweibrücken 7.36 49.25|1075 Ducado do Pal;1087 Ducado do Pal;1099 Ducado do Pal
Halle 11.97 51.48|1075 Arcebispado;1087 Arcebispado;1099 Arcebispado
Brunsvique 10.52 52.27|1075 Cidade de B;1087 Cidade de B;1099 Cidade de B
Oldenburg 8.21 53.14|1075 Condado de Old;1087 Condado de Old;1099 Condado de Old
Khotyn 26.49 48.51|1075 Principado da Mol;1087 Principado da Mol;1099 Principado da Mol
Hualien 121.55 23.98|1075 Povos indígenas de T;1087 Povos indígenas de T;1099 Povos indígenas de T
Guam 144.79 13.45|1075 Guam (c;1087 Guam (c;1099 Guam (c
Filadélfia -75.17 39.98|1075 Lenapes;1087 Lenapes;1099 Lenapes
Cafayate -65.98 -26.07|1075 Vales;1087 Vales;1099 Vales
Ayawaso -0.28 5.68|1075 Reino de Acra;1087 Reino de Acra;1099 Reino de Acra
Bulawayo 28.58 -20.15|1075 Reino de Butua;1087 Reino de Butua;1099 Reino de Butua
Dubrovnik 18.1 42.65|1075 República de Rag;1087 República de Rag;1099 República de Rag
Iași 27.59 47.16|1075 Principado da Mol;1087 Principado da Mol;1099 Principado da Mol
Abakan 91.4 53.7|1075 Quirguizes;1087 Quirguizes;1099 Quirguizes
Saigon 106.7 10.78|1075 Reino do Camb;1087 Reino do Camb;1099 Reino do Camb
Havana -82.38 23.13|1075 Cuba/Capitania;1087 Cuba/Capitania;1099 Cuba/Capitania
Hotin 26.49 48.51|1075 Principado da Moldávia;1087 Principado da Moldávia;1099 Principado da Moldávia
Petropavlovsk-Kamchatski 158.65 53.02|1075 Itelmenes;1087 Itelmenes;1099 Itelmenes
Bencoolen 102.26 -3.8|1075 Sumatra;1087 Sumatra;1099 Sumatra
Lexington -84.5 38.04|1075 Vale do Ohio;1087 Vale do Ohio;1099 Vale do Ohio
Columbus -83.0 39.96|1075 Vale do Ohio;1087 Vale do Ohio;1099 Vale do Ohio
Barcelonnette 6.65 44.39|1075 Ducado de Sab;1087 Ducado de Sab;1099 Ducado de Sab
Liège 5.57 50.64|1075 Principado-Bispado de Liège;1087 Principado-Bispado de Liège;1099 Principado-Bispado de Liège
Celle 10.08 52.62|1075 Principado de Lun;1087 Principado de Lun;1099 Principado de Lun
Quedlinburg 11.15 51.79|1075 Estados men;1087 Estados men;1099 Estados men
Nordhausen 10.79 51.5|1075 Estados men;1087 Estados men;1099 Estados men
Paramushir 155.8 50.35|1075 Ainus;1087 Ainus;1099 Ainus
Simushir 152.0 47.0|1075 Ainus;1087 Ainus;1099 Ainus
Kunashir 145.9 44.15|1075 Ainus;1087 Ainus;1099 Ainus
Kythira 23.0 36.2|1075 República de Ven;1087 República de Ven;1099 República de Ven
Nassau -77.35 25.06|1075 Bahamas;1087 Bahamas;1099 Bahamas
Ha_Tien 104.49 10.38|1075 Reino do Cam;1087 Reino do Cam;1099 Reino do Cam
Champasak 105.87 14.89|1075 Reino de Lan;1087 Reino de Lan;1099 Reino de Lan
Anadyr 177.0 64.8|1075 Chukotka;1087 Chukotka;1099 Chukotka
Barnaul 83.77 53.35|1075 Altai;1087 Altai;1099 Altai
Iqaluit -68.52 63.75|1075 Inuítes;1087 Inuítes;1099 Inuítes
Kuujjuaq -68.4 58.1|1075 Innus;1087 Innus;1099 Innus
Hanau 8.92 50.13|1075 Condado de Han;1087 Condado de Han;1099 Condado de Han
Craiova 23.8 44.32|1075 Principado da Val;1087 Principado da Val;1099 Principado da Val
Trivandrum 76.94 8.52|1075 Reino de Ven;1087 Reino de Ven;1099 Reino de Ven
Bhawanipatna 83.16 19.91|1075 Reino de Kal;1087 Reino de Kal;1099 Reino de Kal
Vĩnh_Long 105.97 10.25|1075 Reino do Cam;1087 Reino do Cam;1099 Reino do Cam
Cần_Thơ 105.78 10.04|1075 Reino do Cam;1087 Reino do Cam;1099 Reino do Cam
Allada 2.15 6.66|1075 Reino de All;1087 Reino de All;1099 Reino de All
Labé -12.28 11.32|1075 Povos;1087 Povos;1099 Povos
Riad 46.72 24.63|1075 Tribos;1087 Tribos;1099 Tribos
Natchez -91.4 31.56|1075 Natchez;1087 Natchez;1099 Natchez
Vila_Boa_de_Goiás -50.14 -15.93|1075 Povos;1087 Povos;1099 Povos
Nuuk -51.74 64.18|1075 Groenlândia (in;1087 Groenlândia (in;1099 Groenlândia (in
Swellendam 20.44 -34.02|1075 Povos coi;1087 Povos coi;1099 Povos coi
Bakhchysarai 33.86 44.75|1075 Canato da Crim;1087 Canato da Crim;1099 Canato da Crim
Kottayam 76.52 9.59|1075 Principados do c;1087 Principados do c;1099 Principados do c
Ras_al-Khaimah 55.96 25.78|1075 Xeicados;1087 Xeicados;1099 Xeicados
Kyebi -0.55 6.17|1075 Estados ak;1087 Estados ak;1099 Estados ak
Rio_Grande -52.1 -32.03|1075 Povos/Charrua/Minuano;1087 Povos/Charrua/Minuano;1099 Povos/Charrua/Minuano
Nioro -9.59 15.23|1075 Povos/Tribos;1087 Povos/Tribos;1099 Povos/Tribos
Porto_Alegre -51.23 -30.03|1075 Povos;1087 Povos;1099 Povos
Syracuse -76.15 43.05|1075 Confederação Haud;1087 Confederação Haud;1099 Confederação Haud
Echota -84.2 35.5|1075 Nação Cher;1087 Nação Cher;1099 Nação Cher
Victoria_SC 55.45 -4.62|1075 */-;1087 */-;1099 */-
Port_Stanley -59.79 -51.52|1075 */-/Ilhas Mal;1087 */-/Ilhas Mal;1099 */-/Ilhas Mal
Roma 12.48 41.89|1075 Estados Papais;1087 Estados Papais;1099 Estados Papais
Salzburgo 13.04 47.8|1075 Principado-Arce;1087 Principado-Arce;1099 Principado-Arce
Nuremberg 11.08 49.45|1075 Cidade Livre Imperial de Nur;1087 Cidade Livre Imperial de Nur;1099 Cidade Livre Imperial de Nur
Hamburgo 10.0 53.55|1075 Cidade Livre;1087 Cidade Livre;1099 Cidade Livre
Melitopol 35.37 46.85|1075 Canato da Cri;1087 Canato da Cri;1099 Canato da Cri
Leh 77.58 34.16|1075 Reino de Lad;1087 Reino de Lad;1099 Reino de Lad
Bhuj 69.67 23.25|1075 Reino de Kut;1087 Reino de Kut;1099 Reino de Kut
Ranchi 85.33 23.36|1075 Chefias;1087 Chefias;1099 Chefias
Jabalpur 79.95 23.17|1075 Reino de Gar;1087 Reino de Gar;1099 Reino de Gar
Jagdalpur 82.02 19.08|1075 Reino de Bas;1087 Reino de Bas;1099 Reino de Bas
Jumla 82.18 29.27|1075 Reinos Bai;1087 Reinos Bai;1099 Reinos Bai
Almora 79.66 29.6|1075 Reino de Kum;1087 Reino de Kum;1099 Reino de Kum
Imphal 93.94 24.81|1075 Reino de Man;1087 Reino de Man;1099 Reino de Man
Bangcoc 100.5 13.75|1075 Reino de Ayu;1087 Reino de Ayu;1099 Reino de Ayu
Patani 101.27 6.87|1075 Reino de Ayu/Sultanato de Pat;1087 Reino de Ayu/Sultanato de Pat;1099 Reino de Ayu/Sultanato de Pat
Phnom_Penh 104.92 11.56|1075 Reino do Cam;1087 Reino do Cam;1099 Reino do Cam
Penang 100.33 5.41|1075 Kedah;1087 Kedah;1099 Kedah
Banyuwangi 114.37 -8.22|1075 Reino de Bla;1087 Reino de Bla;1099 Reino de Bla
Naha 127.68 26.21|1075 Reino de Ry/Reino das Ry/Ryukyu;1087 Reino de Ry/Reino das Ry/Ryukyu;1099 Reino de Ry/Reino das Ry/Ryukyu
Murzuq 13.92 25.92|1075 Fezzan;1087 Fezzan;1099 Fezzan
Kilwa 39.51 -8.96|1075 Sultanato de Kil;1087 Sultanato de Kil;1099 Sultanato de Kil
Oió 3.93 7.85|1075 Império de Oió;1087 Império de Oió;1099 Império de Oió
Kano 8.52 12.0|1075 Estados hau;1087 Estados hau;1099 Estados hau
Graaff-Reinet 24.53 -32.25|1075 Povos/Khoi/San;1087 Povos/Khoi/San;1099 Povos/Khoi/San
Chattanooga -85.31 35.05|1075 Reserva/Nação Che;1087 Reserva/Nação Che;1099 Reserva/Nação Che
San_Francisco -122.42 37.77|1075 */-;1087 */-;1099 */-
San_Diego -117.16 32.72|1075 */-;1087 */-;1099 */-
Kingston -76.79 17.97|1075 Jamaica/Índias Ocid;1087 Jamaica/Índias Ocid;1099 Jamaica/Índias Ocid
Sydney 151.21 -33.87|1075 Povos;1087 Povos;1099 Povos
Alice_Springs 133.88 -23.7|1075 Arrernte;1087 Arrernte;1099 Arrernte
Auckland 174.76 -36.85|1075 Nova Zel;1087 Nova Zel;1099 Nova Zel
Honolulu -157.86 21.31|1075 Reino/Reinos/Ilhas Hav;1087 Reino/Reinos/Ilhas Hav;1099 Reino/Reinos/Ilhas Hav
Papeete -149.57 -17.54|1075 Taiti/Reino/Povos;1087 Taiti/Reino/Povos;1099 Taiti/Reino/Povos'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in re.split(r';(?! )',r):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q in('-','*None') if x in('*','-') else q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
