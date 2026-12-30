"""Prova do bloco 1050-1074: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades70.py [b70-formas.json]"""
import json,re,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b70-formas.json')); S=[s for s in S if s['y0']<=1885]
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
T='''Paris 2.35 48.86|1050 Reino da Fra;1074 Reino da Fra
Rouen 1.1 49.44|1065 Ducado da Normandia (Gui;1066 Normandia (Guilherme I da
Le_Mans .2 48.0|1050 Condado do Maine (Hug;1051 Condado do Maine (Her;1062 Ducado da Normandia (Gui;1068 Normandia (Gui;1069 Condado do Maine (rev;1073 Normandia (Gui
Angers -.55 47.47|1059 Condado de Anjou (Godofredo M;1060 Condado de Anjou (Godofredo III;1068 Condado de Anjou (Fulco
Poitiers .34 46.58|1057 Ducado da Aquitânia (Guilherme VII);1058 Ducado da Aquitânia (Guilherme VIII
Arras 2.77 50.29|1066 Condado de Flandres (Balduíno V);1067 Condado de Flandres (Balduíno VI);1070 Condado de Flandres (Arn;1071 Condado de Flandres (Rob
Rennes -1.68 48.11|1065 Ducado da Bretanha (Con;1066 Ducado da Bretanha (Hoë
Toulouse 1.44 43.6|1059 Condado de Toulouse (Pons;1060 Condado de Toulouse (Gui
Aix 5.45 43.53|1050 Condado da Provença (Ful;1051 Condado da Provença (God;1062 Condado da Provença (Ber
Besançon 6.02 47.24|1056 Franco-Condado (Rei;1057 Franco-Condado (Gui
Dijon 5.04 47.32|1050 Ducado da Borgonha (Rob;1074 Ducado da Borgonha (Rob
Londres -.12 51.5|1065 Reino da Inglaterra (Edu;1066 Reino da Inglaterra (Guilherme I
Edimburgo -3.19 55.95|1050 Reino da Esc;1074 Reino da Esc
Dublin -6.3 53.35|1050 Reino de Dub;1074 Reino de Dub
Caernarfon -4.27 53.14|1054 Gwynedd e Powys (Gru;1055 País de Gal;1063 Gwynedd e Powys (Ble
Carmarthen -4.31 51.86|1054 Deheubarth (Gru;1055 País de Gal;1063 Deheubarth (Mar;1072 Deheubarth (Rhys ab
Munique 11.58 48.14|1052 Ducado da Baviera (Conrado I);1053 Ducado da Baviera (rei;1054 Ducado da Baviera (Conrado II;1055 Ducado da Baviera (rei;1061 Ducado da Baviera (Oto;1070 Ducado da Baviera (Wel
Viena 16.37 48.21|1054 Marca da Áustria (Ada;1055 Marca da Áustria (Ern
Graz 15.44 47.07|1055 Marca da Estíria (Arn;1056 Marca da Estíria (Ota
Meissen 13.47 51.16|1061 Marca de Meissen (Gui;1062 Marca de Meissen (Oto;1067 Marca de Meissen (Egberto I);1068 Marca de Meissen (Egberto II
Schwerin 11.41 53.63|1065 Obotritas (Got;1066 Obotritas (Kru
Praga 14.42 50.09|1050 Ducado da Boê;1074 Ducado da Boê
Cracóvia 19.94 50.06|1057 Polônia (Cas;1058 Polônia (Bol
Kiev 30.52 50.45|1053 Rus de Kiev (Yar;1054 Rus de Kiev (Izi;1068 Rus de Kiev (Vses;1069 Rus de Kiev (Izi;1073 Rus de Kiev (Sviat
Chernihiv 31.29 51.49|1053 Rus de Kiev (Yar;1054 Terras de Svi;1073 Rus de Kiev (Sviat
Pereiaslavl 31.45 50.07|1053 Rus de Kiev (Yar;1054 Terras de Vse;1074 Terras de Vse
Smolensk 32.05 54.78|1053 Rus de Kiev (Yar;1054 Smolensk (Vya;1057 Smolensk (Igo;1060 Smolensk (div
Novgorod 31.28 58.52|1053 Rus de Kiev (Yar;1054 Rus de Kiev (Izi;1068 Rus de Kiev (Izi;1073 Rus de Kiev (Sviat
Polotsk 28.79 55.49|1050 Principado de Pol;1069 Polotsk (fil;1071 Principado de Pol
Palermo 13.36 38.12|1071 Palermo;1072 Condado da Sic
Trapani 12.51 38.02|1050 Trapani e Maz;1071 Trapani e Maz;1072 Trapani
Messina 15.55 38.19|1060 Siracusa e Catânia (Ibn;1061 Normandos na Sic;1071 Condado da Sic
Catânia 15.09 37.5|1061 Siracusa e Catânia (Ibn;1062 Siracusa e Catânia (emi;1071 Condado da Sic
Agrigento 13.58 37.31|1064 Agrigento e Enna (Ibn;1065 Agrigento e Enna (emi
Bari 16.87 41.12|1070 Império Biz;1071 Ducado da Apú
Taranto 17.23 40.47|1062 Império Biz;1063 Ducado da Apú
Otranto 18.49 40.15|1067 Império Biz;1068 Ducado da Apú
Reggio 15.65 38.11|1059 Império Biz;1060 Ducado da Apú
Melfi 15.65 41.0|1050 Condado da Apúlia (Dro;1051 Condado da Apúlia (Hun;1057 Condado da Apúlia (Rob;1059 Ducado da Apú
Salerno 14.77 40.68|1051 Principado de Salerno (Gua;1052 Principado de Salerno (Gis
Cápua 14.21 41.11|1057 Principado de Cápua (lom;1058 Principado de Cápua (Ricardo I
Amalfi 14.6 40.63|1051 Principado de Salerno (Gua;1052 Ducado de Ama;1072 Ducado de Ama;1073 Ducado da Apú
Florença 11.25 43.77|1051 Toscana e Canossa (Bon;1052 Toscana e Canossa (Beatriz);1054 Toscana e Canossa (Beatriz e God;1069 Toscana e Canossa (Beatriz e Mat
Leão -5.57 42.6|1064 Leão e Castela (Fer;1065 Reino de Leão;1072 Leão e Castela (Afo
Burgos -3.7 42.34|1050 Leão e Castela (Fer;1065 Reino de Castela;1072 Leão e Castela (Afo
Santiago -8.54 42.88|1064 Leão e Castela (Fer;1065 Reino da Gal;1071 Reino de Leão;1072 Leão e Castela (Afo
Braga -8.43 41.55|1064 Leão e Castela (Fer;1065 Reino da Gal;1071 Reino de Leão;1072 Leão e Castela (Afo
Coimbra -8.42 40.21|1063 Taifa de Bad;1064 Leão e Castela (Fer
Pamplona -1.64 42.81|1053 Reino de Pamplona (Gar;1054 Reino de Pamplona (San
Jaca -.55 42.57|1062 Reino de Aragão (Ram;1063 Reino de Aragão (San
Toledo -4.02 39.86|1050 Taifa de Tol;1074 Taifa de Tol
Valência -.38 39.47|1064 Taifa de Val;1065 Valência (sob
Córdova -4.78 37.88|1069 Taifa de Cór;1070 Taifa de Sev
Málaga -4.42 36.72|1056 Taifa de Mál;1057 Taifa de Gra
Algeciras -5.45 36.13|1054 Taifa de Alg;1055 Taifa de Sev
Carmona -5.65 37.47|1066 Taifa de Car;1067 Taifa de Sev
Ronda -5.17 36.74|1064 Taifa de Ron;1065 Taifa de Sev
Silves -8.44 37.19|1062 Taifa de Sil;1063 Taifa de Sev
Tortosa .52 40.81|1059 Taifa de Tor;1060 Taifa de Sar
Sevilha -5.98 37.39|1068 Taifa de Sevilha (al-Mu'ta;1069 Taifa de Sevilha (al-Mu'tam
Ceuta -5.31 35.89|1060 Ceuta e Tânger (ham;1061 Ceuta e Tânger (Suq
Marraquexe -8.0 31.63|1071 Império Alm
Fez -5.0 34.04|1050 Fez
Sijilmassa -4.28 31.28|1053 Sijilmassa;1055 Almorávidas
Cairuão 10.1 35.68|1050 Reino Zir
Mahdia 11.03 35.5|1050 Reino Zir;1074 Reino Zir
Nin 15.18 44.24|1057 Reino da Croácia (Est;1058 Reino da Croácia (Pet
Belgrado 20.47 44.8|1050 Império Biz;1074 Império Biz
Atenas 23.73 37.98|1050 Império Biz;1074 Império Biz
Konya 32.48 37.87|1050 Império Biz;1074 Império Biz
Antioquia 36.16 36.2|1050 Império Biz;1074 Império Biz
Ani 43.57 40.51|1050 Império Biz;1063 Império Biz
Kars 43.1 40.6|1064 Reino de Kars
Alepo 37.16 36.2|1057 Alepo (mir;1058 Alepo (fat;1060 Alepo (mir
Damasco 36.3 33.51|1050 Califado Fat;1074 Califado Fat
Jerusalém 35.23 31.78|1070 Califado Fat;1073 Damasco e Pal
Ramla 34.87 31.93|1070 Califado Fat;1071 Damasco e Pal
Trípoli_do_Líbano 35.85 34.44|1064 Califado Fat;1065 Trípoli
Tiro 35.2 33.27|1069 Califado Fat;1070 Tiro
Cairo 31.24 30.05|1050 Califado Fat;1074 Califado Fat
Bagdá 44.37 33.31|1054 Emirado Búy;1055 Império Seljúcida (Tug;1058 Bagdá (al;1059 Império Seljúcida (Tug;1063 Império Seljúcida (Alp;1072 Império Seljúcida (Mal
Shiraz 52.53 29.61|1055 Fars (bú;1061 Fars (bú;1062 Fars (Fad
Isfahan 51.67 32.65|1050 Isfahan e Yazd;1051 Império Seljúcida (Tug
Tabriz 46.3 38.08|1050 Azerbaijão (rau;1069 Azerbaijão (rau;1071 Império Seljúcida (Alp
Merv 61.83 37.6|1058 Khorasan (Cha;1059 Khorasan (Alp;1063 Império Seljúcida (Alp
Ghazni 68.42 33.55|1050 Império Gaz;1074 Império Gaz
Kalyani 77.0 17.87|1050 Império Chaluk;1074 Império Chaluk
Rajahmundry 81.78 17.0|1050 Vengi (Raj;1060 Vengi (Raj;1061 Vengi (Vij
Thanjavur 79.13 10.79|1050 Império Cho;1074 Império Cho
Polonnaruwa 81.0 7.94|1050 Império Cho;1069 Império Cho;1070 Reino de Pol
Pagan 94.86 21.17|1050 Reino de Pag;1074 Reino de Pag
Thaton 97.37 16.92|1056 Mons;1057 Reino de Pag
Angkor 103.87 13.41|1050 Império Khm;1074 Império Khm
Hanói 105.85 21.03|1050 Đại Việt (dinastia Lý;1074 Đại Việt (dinastia Lý
Nanning 108.32 22.82|1051 Dinastia Song;1052 Reino do Gra;1053 Dinastia Song
Kaifeng 114.35 34.8|1050 Dinastia Song;1074 Dinastia Song
Hezhou 103.2 35.6|1072 Tsongkha;1073 Dinastia Song
Lintao 103.86 35.38|1071 Tsongkha;1072 Dinastia Song
Yinchuan 106.23 38.48|1050 Xia;1074 Xia
Pequim 116.4 39.9|1050 Dinastia Liao;1074 Dinastia Liao
Sanaa 44.2 15.36|1063 Reino Sulayhida (Ali;1067 Reino Sulayhida (al
Elgin -3.32 57.62|1050 Moray;1062 Moray;1074 Moray
Arkona 13.4 54.55|1050 Rügen;1062 Rügen;1074 Rügen
Gdańsk 18.65 54.35|1050 Pomerélia;1062 Pomerélia;1074 Pomerélia
Nápoles 14.25 40.85|1050 Ducado de Náp;1062 Ducado de Náp;1074 Ducado de Náp
Denia .11 38.84|1050 Taifa de Denia;1062 Taifa de Denia;1074 Taifa de Denia
Saragoça -.88 41.65|1050 Taifa de Sar;1062 Taifa de Sar;1074 Taifa de Sar
Palma 2.75 39.62|1050 Taifa de Den;1062 Taifa de Den;1074 Taifa de Den
Split 16.44 43.51|1050 Cidades da Dal;1062 Cidades da Dal;1074 Cidades da Dal
Trebizonda 39.72 41.0|1050 Império Biz;1062 Império Biz;1074 Império Biz
Telavi 45.47 41.92|1050 Reino da Caq;1062 Reino da Caq;1074 Reino da Caq
Ascalão 34.57 31.67|1050 Califado Fat;1062 Califado Fat;1074 Califado Fat
Kashgar 75.99 39.47|1050 Canato Car;1062 Canato Car;1074 Canato Car
Lahore 74.34 31.55|1050 Império Gaz;1062 Império Gaz;1074 Império Gaz
Patna 85.14 25.59|1050 Império Pala;1062 Império Pala;1074 Império Pala
Cuttack 85.88 20.46|1050 Utkala;1062 Utkala;1074 Utkala
Vijayawada 80.63 16.51|1050 Império Cho;1062 Império Cho;1074 Império Cho
Sfax 10.76 34.74|1050 Sfax;1062 Sfax;1074 Sfax
Koumbi_Saleh -7.97 15.77|1050 Império de Gana;1062 Império de Gana;1074 Império de Gana
Wigtown -4.6 54.88|1050 Galloway;1062 Galloway;1074 Galloway
Galway -8.9 53.3|1050 Reinos ga;1062 Reinos ga;1074 Reinos ga
Brandemburgo 12.55 52.41|1050 Hevélios;1062 Hevélios;1074 Hevélios
Szczecin 14.55 53.43|1050 Pomerânios;1062 Pomerânios;1074 Pomerânios
Veneza 12.33 45.44|1050 República de Ven;1062 República de Ven;1074 República de Ven
Barcelona 2.17 41.39|1050 Condado de Bar;1062 Condado de Bar;1074 Condado de Bar
Zadar 15.23 44.12|1050 Cidades da Dal;1062 Cidades da Dal;1074 Cidades da Dal
Pristina 21.16 42.66|1050 Império Biz;1062 Império Biz;1074 Império Biz
Harput 39.25 38.71|1050 Harput;1062 Harput;1074 Harput
Délhi 77.21 28.65|1050 Tomaras;1062 Tomaras;1074 Tomaras
Ujjain 75.78 23.18|1050 Reino Par;1062 Reino Par;1074 Reino Par
Daca 90.41 23.71|1050 Vanga;1062 Vanga;1074 Vanga
Kochi 76.3 9.97|1050 Reino Che;1062 Reino Che;1074 Reino Che
Surabaia 112.73 -7.25|1050 Reino de Jan;1062 Reino de Jan;1074 Reino de Jan
Taizz 44.02 13.58|1050 Reino Sul;1062 Reino Sul;1074 Reino Sul
Lalibela 39.04 12.03|1050 Reino da Eti;1062 Reino da Eti;1074 Reino da Eti
Banias 35.69 33.25|1050 Emirado de Dam;1062 Emirado de Dam;1074 Emirado de Dam
Multan 71.47 30.2|1050 Emirado de Mul;1062 Emirado de Mul;1074 Emirado de Mul
Taiyuan 112.55 37.87|1050 Dinastia Song;1062 Dinastia Song;1074 Dinastia Song
Hangzhou 120.16 30.25|1050 Dinastia Song;1062 Dinastia Song;1074 Dinastia Song
Gisors 1.78 49.28|1050 Normandia;1062 Normandia;1074 Normandia
Nicósia 33.36 35.17|1050 Império Biz;1062 Império Biz;1074 Império Biz
Tripuri 79.84 23.13|1050 Kalachuris de Tri;1062 Kalachuris de Tri;1074 Kalachuris de Tri
Hiraizumi 141.11 38.99|1050 Fujiwara;1062 Fujiwara;1074 Fujiwara
Divriği 38.12 39.37|1050 Mengujek;1062 Mengujek;1074 Mengujek
Évreux 1.15 49.02|1050 Império Ang;1062 Império Ang;1074 Império Ang
Copenhague 12.57 55.68|1050 Reino da Din;1062 Reino da Din;1074 Reino da Din
Vitória -2.67 42.85|1050 Reino de Navarra;1062 Reino de Navarra;1074 Reino de Navarra
Córdoba -4.78 37.89|1050 Califado Alm;1062 Califado Alm;1074 Califado Alm
Riga 24.11 56.95|1050 Livônios;1062 Livônios;1074 Livônios
Tartu 26.72 58.38|1050 Estonianos;1062 Estonianos;1074 Estonianos
Vilnius 25.28 54.69|1050 Lituânia (duq;1062 Lituânia (duq;1074 Lituânia (duq
Vladimir 40.41 56.13|1050 Grão-Principado de Mos;1062 Grão-Principado de Mos;1074 Grão-Principado de Mos
Bolgar 49.05 54.97|1050 Bulgária do Vol;1062 Bulgária do Vol;1074 Bulgária do Vol
Budapeste 19.04 47.5|1050 Reino da Hun;1062 Reino da Hun;1074 Reino da Hun
Varna 27.91 43.21|1050 Império Biz;1062 Império Biz;1074 Império Biz
Plovdiv 24.75 42.15|1050 Império Biz;1062 Império Biz;1074 Império Biz
Tessalônica 22.94 40.64|1050 Império Biz;1062 Império Biz;1074 Império Biz
Constantinopla 28.95 41.01|1050 Império Biz;1062 Império Biz;1074 Império Biz
Patan 72.13 23.85|1050 Reino Sol;1062 Reino Sol;1074 Reino Sol
Halebidu 76.0 13.21|1050 Reino Hoy;1062 Reino Hoy;1074 Reino Hoy
Gaur 88.13 24.87|1050 Reino dos Sen;1062 Reino dos Sen;1074 Reino dos Sen
Dali 100.16 25.7|1050 Reino de Dali;1062 Reino de Dali;1074 Reino de Dali
Kediri 112.0 -7.82|1050 Reino de Ked;1062 Reino de Ked;1074 Reino de Ked
Verona 10.99 45.44|1050 Comuna de Verona;1062 Comuna de Verona;1074 Comuna de Verona
Kuressaare 22.49 58.25|1050 Saaremaa;1062 Saaremaa;1074 Saaremaa
Sarai 47.5 47.2|1050 Cumânia;1062 Cumânia;1074 Cumânia
Kaesong 126.55 37.97|1050 Reino de Gor;1062 Reino de Gor;1074 Reino de Gor
Trípoli 13.19 32.88|1050 Ifríquia;1062 Ifríquia;1074 Ifríquia
Faro -7.93 37.02|1050 Califado Alm;1062 Califado Alm;1074 Califado Alm
Kaliningrad 20.51 54.71|1050 Sambianos;1062 Sambianos;1074 Sambianos
Pyongyang 125.75 39.02|1050 Reino de Gor;1062 Reino de Gor;1074 Reino de Gor
Estocolmo 18.07 59.33|1050 Reino da Sué;1062 Reino da Sué;1074 Reino da Sué
Klagenfurt 14.31 46.62|1050 Caríntia e Car;1062 Caríntia e Car;1074 Caríntia e Car
Salônica 22.94 40.64|1050 Império de Nic;1062 Império de Nic;1074 Império de Nic
Ioannina 20.85 39.66|1050 Despotado do Épi;1062 Despotado do Épi;1074 Despotado do Épi
Tunes 10.17 36.8|1050 Reino Haf;1062 Reino Haf;1074 Reino Haf
Seul 126.98 37.57|1050 Goryeo;1062 Goryeo;1074 Goryeo
Dambadeniya 80.15 7.37|1050 Reino de Dam;1062 Reino de Dam;1074 Reino de Dam
Bagan 94.87 21.17|1050 Reino de Pag;1062 Reino de Pag;1074 Reino de Pag
Innsbruck 11.4 47.27|1050 Tirol (Mei;1062 Tirol (Mei;1074 Tirol (Mei
Fuzhou 119.3 26.08|1050 Dinastia Song;1062 Dinastia Song;1074 Dinastia Song
Warangal 79.6 17.97|1050 Reino Kak;1062 Reino Kak;1074 Reino Kak
Daulatabad 75.21 19.94|1050 Reino Yad;1062 Reino Yad;1074 Reino Yad
Trenčín 18.04 48.89|1050 Reino da Hun;1062 Reino da Hun;1074 Reino da Hun
Oristano 8.6 39.9|1050 Juizado de Arb;1062 Juizado de Arb;1074 Juizado de Arb
Calais 1.86 50.95|1050 Reino da Fra;1062 Reino da Fra;1074 Reino da Fra
Abbeville 1.83 50.1|1050 Ponthieu;1062 Ponthieu;1074 Ponthieu
Perpignan 2.9 42.7|1050 Reino de Maiorca;1062 Reino de Maiorca;1074 Reino de Maiorca
Mostar 17.81 43.34|1050 Reino da Sér;1062 Reino da Sér;1074 Reino da Sér
Bursa 29.06 40.18|1050 Império Biz;1062 Império Biz;1074 Império Biz
Lausana_Moudon 6.8 46.67|1050 Baronia de Vaud;1062 Baronia de Vaud;1074 Baronia de Vaud
Bruxelas 4.35 50.85|1050 Ducado de Brabante (Jo;1062 Ducado de Brabante (Jo;1074 Ducado de Brabante (Jo
Świdnica 16.49 50.84|1050 Ducado de Świd;1062 Ducado de Świd;1074 Ducado de Świd
Freiburg 7.85 48.0|1050 Condado de Fre;1062 Condado de Fre;1074 Condado de Fre
Zurique 8.65 47.4|1050 Cidade Livre;1062 Cidade Livre;1074 Cidade Livre
Lüneburg 10.41 53.25|1050 Principado de Lün;1062 Principado de Lün;1074 Principado de Lün
Arnsberg 8.08 51.4|1050 Condado de Arn;1062 Condado de Arn;1074 Condado de Arn
Bergen 5.33 60.39|1050 Reino da Noruega (Mag;1062 Reino da Noruega (Mag;1074 Reino da Noruega (Mag
Visby 18.3 57.63|1050 Reino da Suécia;1062 Reino da Suécia;1074 Reino da Suécia
Gênova 8.93 44.41|1050 República de Gên;1062 República de Gên;1074 República de Gên
Pavia 9.16 45.19|1050 Pavia;1062 Pavia;1074 Pavia
Forlì 12.04 44.22|1050 Forlì;1062 Forlì;1074 Forlì
Viterbo 12.11 42.42|1050 Viterbo e;1062 Viterbo e;1074 Viterbo e
Volterra 10.86 43.4|1050 Comuna de Vol;1062 Comuna de Vol;1074 Comuna de Vol
Trieste 13.77 45.65|1050 Comuna de Tri;1062 Comuna de Tri;1074 Comuna de Tri
Vidin 22.87 43.99|1050 Império Búl;1062 Império Búl;1074 Império Búl
Belgrado_Kragujevac 20.92 44.01|1050 Império Sér;1062 Império Sér;1074 Império Sér
Vlorë 19.49 40.47|1050 Império Sér;1062 Império Sér;1074 Império Sér
Edirne 26.55 41.68|1050 Império Biz;1062 Império Biz;1074 Império Biz
Bucareste 26.1 44.43|1050 Principado da Val;1062 Principado da Val;1074 Principado da Val
Suceava 26.25 47.65|1050 Moldávia (mar;1062 Moldávia (mar;1074 Moldávia (mar
Briansk 34.36 53.24|1050 Principado de Bri;1062 Principado de Bri;1074 Principado de Bri
Moscou 37.62 55.75|1050 Grão-Principado de Mos;1062 Grão-Principado de Mos;1074 Grão-Principado de Mos
Azov 39.42 47.11|1050 Horda de Ouro;1062 Horda de Ouro;1074 Horda de Ouro
Sis_Kozan 35.81 37.45|1050 Reino Armênio;1062 Reino Armênio;1074 Reino Armênio
Gorgan 54.43 36.84|1050 Khorasan;1062 Khorasan;1074 Khorasan
Sonargaon_Daca 90.4 23.75|1050 Bengala ori;1062 Bengala ori;1074 Bengala ori
Pandua_Gaur 88.13 24.95|1050 Bengala oci;1062 Bengala oci;1074 Bengala oci
Kanchipuram 79.7 12.83|1050 Tondaim;1062 Tondaim;1074 Tondaim
Thatta 67.92 24.75|1050 Sind (din;1062 Sind (din;1074 Sind (din
Ayutthaya_Suphan 100.12 14.47|1050 Reino de Sup;1062 Reino de Sup;1074 Reino de Sup
Lopburi 100.65 14.8|1050 Reino de Lav;1062 Reino de Lav;1074 Reino de Lav
Pinya_Ava 96.0 21.75|1050 Reino de Pin;1062 Reino de Pin;1074 Reino de Pin
Monywa 95.14 22.11|1050 Reino de Sag;1062 Reino de Sag;1074 Reino de Sag
Lhasa 91.1 29.65|1050 Tibete (Sak;1062 Tibete (Sak;1074 Tibete (Sak
Hamhung 127.54 39.92|1050 Império Yuan;1062 Império Yuan;1074 Império Yuan
Dongola 30.48 19.17|1050 Makúria;1062 Makúria;1074 Makúria
Timbuctu -3.0 16.77|1050 Império do Mali;1062 Império do Mali;1074 Império do Mali
Tenochtitlan -99.13 19.43|1050 *;1062 *;1074 *
Kunming 102.71 25.04|1050 Império Yuan;1062 Império Yuan;1074 Império Yuan
Brest -4.49 48.39|1050 Brest (Ing;1062 Brest (Ing;1074 Brest (Ing
Besançon_Dole 5.49 47.1|1050 Artois e;1062 Artois e;1074 Artois e
Arnhem 5.91 51.98|1050 Ducado de Gueldres;1062 Ducado de Gueldres;1074 Ducado de Gueldres
Jülich 6.36 50.92|1050 Ducado de Jül;1062 Ducado de Jül;1074 Ducado de Jül
Brno 16.61 49.2|1050 Margraviato da Mor;1062 Margraviato da Mor;1074 Margraviato da Mor
Erfurt_Gota 10.71 50.95|1050 Turíngia e;1062 Turíngia e;1074 Turíngia e
Malmö 13.0 55.6|1050 Castelos;1062 Castelos;1074 Castelos
Lochmaben -3.44 55.13|1050 Reino da Ing;1062 Reino da Ing;1074 Reino da Ing
Belluno 12.21 46.14|1050 Terras dos Hab;1062 Terras dos Hab;1074 Terras dos Hab
Pisa 10.4 43.72|1050 República de Pisa;1062 República de Pisa;1074 República de Pisa
Siena 11.33 43.32|1050 República de Siena;1062 República de Siena;1074 República de Siena
Perugia 12.39 43.11|1050 Comuna de Per;1062 Comuna de Per;1074 Comuna de Per
Corte 9.15 42.31|1050 Córsega;1062 Córsega;1074 Córsega
Nice 7.27 43.7|1050 Condado da Prov;1062 Condado da Prov;1074 Condado da Prov
Sófia 23.32 42.7|1050 Czarado da Bul;1062 Czarado da Bul;1074 Czarado da Bul
Prilep 21.55 41.35|1050 Reino de Pri;1062 Reino de Pri;1074 Reino de Pri
Kruševac 21.33 43.58|1050 Principado da Sérvia (Laz;1062 Principado da Sérvia (Laz;1074 Principado da Sérvia (Laz
Corfu 19.88 39.6|1050 Reino de Nápoles;1062 Reino de Nápoles;1074 Reino de Nápoles
Nizhny_Novgorod 44.0 56.32|1050 Principado de Niz;1062 Principado de Niz;1074 Principado de Niz
Astracã_Sarai 47.0 47.2|1050 Horda;1062 Horda;1074 Horda
Sabzevar 57.68 36.21|1050 Sarbad;1062 Sarbad;1074 Sarbad
Goa 73.9 15.4|1050 Sultanato Bah;1062 Sultanato Bah;1074 Sultanato Bah
Yoshino 135.86 34.36|1050 Corte do Sul;1062 Corte do Sul;1074 Corte do Sul
Singapura 103.85 1.29|1050 Reino de Sin;1062 Reino de Sin;1074 Reino de Sin
Orléans 1.9 47.9|1050 Reino da Fra;1062 Reino da Fra;1074 Reino da Fra
Haia 4.31 52.08|1050 Holanda, Zelândia e Hainaut (W;1062 Holanda, Zelândia e Hainaut (W;1074 Holanda, Zelândia e Hainaut (W
Harlech -4.11 52.86|1050 Reino da Ing;1062 Reino da Ing;1074 Reino da Ing
Wittenberg 12.65 51.87|1050 Eleitorado da Sax;1062 Eleitorado da Sax;1074 Eleitorado da Sax
Dresden 13.74 51.05|1050 Margraviato de Mei;1062 Margraviato de Mei;1074 Margraviato de Mei
Kaunas 23.9 54.9|1050 Grão-Ducado da Lit;1062 Grão-Ducado da Lit;1074 Grão-Ducado da Lit
Udine 13.24 46.06|1050 Patriarcado de Aqu;1062 Patriarcado de Aqu;1074 Patriarcado de Aqu
Malaca 102.25 2.2|1050 Chefias mal;1062 Chefias mal;1074 Chefias mal
Texcoco -98.88 19.51|1050 Acolhuacan;1062 Acolhuacan;1074 Acolhuacan
Sassari 8.56 40.73|1050 Julgado;1062 Julgado;1074 Julgado
Alghero 8.32 40.56|1050 Coroa de Ara;1062 Coroa de Ara;1074 Coroa de Ara
Reims 4.03 49.25|1050 França (Hen;1062 França (Hen;1074 França (Hen
Ingolstadt 11.42 48.76|1050 Ducado da Baviera-Ing;1062 Ducado da Baviera-Ing;1074 Ducado da Baviera-Ing
Ravena 12.2 44.42|1050 Senhorio de Rav;1062 Senhorio de Rav;1074 Senhorio de Rav
İzmir 27.14 38.42|1050 Beilhique de Ayd;1062 Beilhique de Ayd;1074 Beilhique de Ayd
Cazã 49.1 55.79|1050 Horda de;1062 Horda de;1074 Horda de
Baçorá 47.8 30.48|1050 Jalaíridas;1062 Jalaíridas;1074 Jalaíridas
Jaffna 80.02 9.67|1050 Reino de Jaf;1062 Reino de Jaf;1074 Reino de Jaf
Mayapan -89.46 20.63|1050 Liga de May;1062 Liga de May;1074 Liga de May
Cusco -71.97 -13.52|1050 Reino de Cus;1062 Reino de Cus;1074 Reino de Cus
Calcídia 23.6 38.46|1050 República de Ven;1062 República de Ven;1074 República de Ven
Mitilene 26.55 39.1|1050 Senhorio de Les;1062 Senhorio de Les;1074 Senhorio de Les
Sinope 35.08 41.97|1050 Beilhique de Can;1062 Beilhique de Can;1074 Beilhique de Can
Alanya 32.0 36.55|1050 Beilhique de Ala;1062 Beilhique de Ala;1074 Beilhique de Ala
Jajce 17.27 44.34|1050 Reino da Bós;1062 Reino da Bós;1074 Reino da Bós
Caffa 35.38 45.03|1050 Gazária;1062 Gazária;1074 Gazária
Mangup 33.81 44.6|1050 Principado de The;1062 Principado de The;1074 Principado de The
Kilia 29.26 45.45|1050 Principado da Val;1062 Principado da Val;1074 Principado da Val
Yaroslavl 39.89 57.63|1050 Principado de Yar;1062 Principado de Yar;1074 Principado de Yar
Rostov 39.41 57.19|1050 Principado de Ros;1062 Principado de Ros;1074 Principado de Ros
Chojnice 17.56 53.7|1050 Estado da Ord;1062 Estado da Ord;1074 Estado da Ord
Malbork 19.03 54.04|1050 Estado da Ord;1062 Estado da Ord;1074 Estado da Ord
Königsberg 20.51 54.71|1050 Estado da Ord;1062 Estado da Ord;1074 Estado da Ord
Celje 15.27 46.23|1050 Condado de Cil;1062 Condado de Cil;1074 Condado de Cil
Kiel 10.13 54.32|1050 Schleswig;1062 Schleswig;1074 Schleswig
Kirkwall -2.96 58.98|1050 Dinamarca;1062 Dinamarca;1074 Dinamarca
Bayonne -1.47 43.49|1050 Guiena;1062 Guiena;1074 Guiena
Auch .58 43.65|1050 Condado de Arm;1062 Condado de Arm;1074 Condado de Arm
Perpinhã 2.9 42.7|1050 Coroa de Ara;1062 Coroa de Ara;1074 Coroa de Ara
Cesena 12.24 44.14|1050 Senhorio de Ces;1062 Senhorio de Ces;1074 Senhorio de Ces
Famagusta 33.94 35.12|1050 Famagusta;1062 Famagusta;1074 Famagusta
Junagadh 70.46 21.52|1050 Junagadh;1062 Junagadh;1074 Junagadh
Quy Nhơn 109.0 13.85|1050 Champa;1062 Champa;1074 Champa
Tombuctu -3.0 16.77|1050 Tuaregues;1062 Tuaregues;1074 Tuaregues
Djenné -4.55 13.9|1050 Reino de Dje;1062 Reino de Dje;1074 Reino de Dje
Tlaxcala -98.24 19.32|1050 Tlax;1062 Tlax;1074 Tlax
Breslávia 17.03 51.11|1050 Reino da Boêmia;1062 Reino da Boêmia;1074 Reino da Boêmia
Nancy 6.18 48.69|1050 Ducado da Lorena;1062 Ducado da Lorena;1074 Ducado da Lorena
Toro -5.39 41.52|1050 Coroa de Castela;1062 Coroa de Castela;1074 Coroa de Castela
Taraz 71.4 42.9|1050 Mogulistão;1062 Mogulistão;1074 Mogulistão
Oujda -1.9 34.68|1050 Sultanato Merínida;1062 Sultanato Merínida;1074 Sultanato Merínida
Zaqatala 46.65 41.62|1050 Reino da Geórgia;1062 Reino da Geórgia;1074 Reino da Geórgia
Cherdyn 56.48 60.4|1050 Grande Perm;1062 Grande Perm;1074 Grande Perm
Sudak 34.97 44.85|1050 Gazária (colônias genovesas);1062 Gazária (colônias genovesas);1074 Gazária (colônias genovesas)
Balaklava 33.6 44.52|1050 Gazária (colônias genovesas);1062 Gazária (colônias genovesas);1074 Gazária (colônias genovesas)
Kerch 36.47 45.35|1050 Gazária (colônias genovesas);1062 Gazária (colônias genovesas);1074 Gazária (colônias genovesas)
Veliky_Ustyug 46.3 60.76|1050 Ustyug (Dmitri Shemyaka);1062 Ustyug (Dmitri Shemyaka);1074 Ustyug (Dmitri Shemyaka)
Kandahar 65.71 31.61|1050 Sultanato Timúrida de Herat;1062 Sultanato Timúrida de Herat;1074 Sultanato Timúrida de Herat
Bukhara 64.42 39.77|1050 Samarcanda (timúrida Abdullah);1062 Samarcanda (timúrida Abdullah);1074 Samarcanda (timúrida Abdullah)
Tasquente 69.28 41.31|1050 Samarcanda (timúrida Abdullah);1062 Samarcanda (timúrida Abdullah);1074 Samarcanda (timúrida Abdullah)
Hami 93.51 42.83|1050 Mogulistão;1062 Mogulistão;1074 Mogulistão
Tashkent 69.25 41.3|1050 Samarcanda (timúrida Abdullah);1062 Samarcanda (timúrida Abdullah);1074 Samarcanda (timúrida Abdullah)
Yverdon 6.64 46.78|1050 Ducado de Saboia;1062 Ducado de Saboia;1074 Ducado de Saboia
Venlo 6.17 51.37|1050 Estado Borgonhês (Filipe, o Bom);1062 Estado Borgonhês (Filipe, o Bom);1074 Estado Borgonhês (Filipe, o Bom)
Bautzen 14.42 51.18|1050 Reino da Boêmia;1062 Reino da Boêmia;1074 Reino da Boêmia
Demak 110.64 -6.89|1050 Império Majapahit;1062 Império Majapahit;1074 Império Majapahit
Antuérpia 4.4 51.22|1050 Estado Borgonhês (Filipe, o Bom);1062 Estado Borgonhês (Filipe, o Bom);1074 Estado Borgonhês (Filipe, o Bom)
Cambrai 3.24 50.18|1050 Estado Borgonhês (Filipe, o Bom);1062 Estado Borgonhês (Filipe, o Bom);1074 Estado Borgonhês (Filipe, o Bom)
Breda_NL 4.78 51.59|1050 Estado Borgonhês (Filipe, o Bom);1062 Estado Borgonhês (Filipe, o Bom);1074 Estado Borgonhês (Filipe, o Bom)
Amsterdã 4.9 52.37|1050 Estado Borgonhês (Filipe, o Bom);1062 Estado Borgonhês (Filipe, o Bom);1074 Estado Borgonhês (Filipe, o Bom)
Semarang 110.42 -7.1|1050 Império Majapahit;1062 Império Majapahit;1074 Império Majapahit
Bergen_op_Zoom 4.29 51.49|1050 Estado Borgonhês (Filipe, o Bom);1062 Estado Borgonhês (Filipe, o Bom);1074 Estado Borgonhês (Filipe, o Bom)
Yogyakarta 110.36 -7.8|1050 Império Majapahit;1062 Império Majapahit;1074 Império Majapahit
Bois-le-Duc 5.3 51.69|1050 Estado Borgonhês (Filipe, o Bom);1062 Estado Borgonhês (Filipe, o Bom);1074 Estado Borgonhês (Filipe, o Bom)
Montmédy 5.37 49.52|1050 Estado Borgonhês (Filipe, o Bom);1062 Estado Borgonhês (Filipe, o Bom);1074 Estado Borgonhês (Filipe, o Bom)
Ypres 2.88 50.85|1050 Estado Borgonhês (Filipe, o Bom);1062 Estado Borgonhês (Filipe, o Bom);1074 Estado Borgonhês (Filipe, o Bom)
Odawara 139.15 35.26|1050 *Japão (xogunato Ashikaga);1062 *Japão (xogunato Ashikaga);1074 *Japão (xogunato Ashikaga)
Van 43.38 38.5|1050 Qara Qoyunlu (Ovelha Negra);1062 Qara Qoyunlu (Ovelha Negra);1074 Qara Qoyunlu (Ovelha Negra)
Mashhad 59.6 36.3|1050 Sultanato Tim;1062 Sultanato Tim;1074 Sultanato Tim
Erevan 44.51 40.18|1050 Qara Qoyunlu (Ovelha Negra);1062 Qara Qoyunlu (Ovelha Negra);1074 Qara Qoyunlu (Ovelha Negra)
Cabul 69.17 34.53|1050 Sultanato Timúrida de Herat;1062 Sultanato Timúrida de Herat;1074 Sultanato Timúrida de Herat
Samarkand 66.96 39.65|1050 Samarcanda;1062 Samarcanda;1074 Samarcanda
Andijan 72.34 40.78|1050 Samarcanda (timúrida Abdullah);1062 Samarcanda (timúrida Abdullah);1074 Samarcanda (timúrida Abdullah)
Moca 43.25 13.32|1050 Sultanato Rassúlida do Iêmen;1062 Sultanato Rassúlida do Iêmen;1074 Sultanato Rassúlida do Iêmen
Kirkuk 44.39 35.47|1050 Qara Qoyunlu (Ovelha Negra);1062 Qara Qoyunlu (Ovelha Negra);1074 Qara Qoyunlu (Ovelha Negra)
Erivã 44.51 40.18|1050 Qara Qoyunlu (Ovelha Negra);1062 Qara Qoyunlu (Ovelha Negra);1074 Qara Qoyunlu (Ovelha Negra)
Kapan 46.41 39.2|1050 Qara Qoyunlu (Ovelha Negra);1062 Qara Qoyunlu (Ovelha Negra);1074 Qara Qoyunlu (Ovelha Negra)
Tóquio 139.69 35.69|1050 *Japão (xogunato Ashikaga);1062 *Japão (xogunato Ashikaga);1074 *Japão (xogunato Ashikaga)
Ardabil 48.29 38.25|1050 Qara Qoyunlu (Ovelha Negra);1062 Qara Qoyunlu (Ovelha Negra);1074 Qara Qoyunlu (Ovelha Negra)
Klaipėda 21.13 55.71|1050 Estado da Ordem Teutônica;1062 Estado da Ordem Teutônica;1074 Estado da Ordem Teutônica
Teerã 51.40 35.69|1050 Pérsia central (timúrida Muhammad);1062 Pérsia central (timúrida Muhammad);1074 Pérsia central (timúrida Muhammad)
Hetauda 85.03 27.43|1050 Chefias do Terai central (Nepal);1062 Chefias do Terai central (Nepal);1074 Chefias do Terai central (Nepal)
Saluzzo 7.49 44.65|1050 Marquesado de Sal;1062 Marquesado de Sal;1074 Marquesado de Sal
Shaki 47.17 41.2|1050 Shaki (senhores locais);1062 Shaki (senhores locais);1074 Shaki (senhores locais)
Arzila -6.03 35.46|1050 Sultanato Merínida;1062 Sultanato Merínida;1074 Sultanato Merínida
Gifu 136.76 35.42|1050 *Japão (xogunato Ashikaga);1062 *Japão (xogunato Ashikaga);1074 *Japão (xogunato Ashikaga)
Bharatpur 77.49 27.22|1050 Sultanato de Délhi (dinastia Sayyid);1062 Sultanato de Délhi (dinastia Sayyid);1074 Sultanato de Délhi (dinastia Sayyid)
Delhi 77.21 28.65|1050 Sultanato de Délhi (dinastia Sayyid);1062 Sultanato de Délhi (dinastia Sayyid);1074 Sultanato de Délhi (dinastia Sayyid)
Agra 78.02 27.18|1050 Sultanato de Délhi (dinastia Sayyid);1062 Sultanato de Délhi (dinastia Sayyid);1074 Sultanato de Délhi (dinastia Sayyid)
Bareilly 79.42 28.36|1050 Sultanato de Délhi (dinastia Sayyid);1062 Sultanato de Délhi (dinastia Sayyid);1074 Sultanato de Délhi (dinastia Sayyid)
Rampur 79.03 28.81|1050 Sultanato de Délhi (dinastia Sayyid);1062 Sultanato de Délhi (dinastia Sayyid);1074 Sultanato de Délhi (dinastia Sayyid)
Patiala 76.39 30.34|1050 Punjab (Bahlul Lodi);1062 Punjab (Bahlul Lodi);1074 Punjab (Bahlul Lodi)
Surabaya 112.74 -7.26|1050 Império Majapahit;1062 Império Majapahit;1074 Império Majapahit
Pilsen 13.38 49.75|1050 Reino da Boêmia;1062 Reino da Boêmia;1074 Reino da Boêmia
Salé -6.8 34.04|1050 Sultanato Merínida;1062 Sultanato Merínida;1074 Sultanato Merínida
Tétouan -5.4 35.55|1050 Sultanato Merínida;1062 Sultanato Merínida;1074 Sultanato Merínida
Rabat -6.83 34.0|1050 Sultanato Merínida;1062 Sultanato Merínida;1074 Sultanato Merínida
Mehdia -6.65 34.26|1050 Sultanato Merínida;1062 Sultanato Merínida;1074 Sultanato Merínida
Malang 112.63 -7.98|1050 Império Majapahit;1062 Império Majapahit;1074 Império Majapahit
Kulmbach 11.45 50.11|1050 Margraviato de Brandemburgo-Kulm;1062 Margraviato de Brandemburgo-Kulm;1074 Margraviato de Brandemburgo-Kulm
Kyoto 135.77 35.01|1050 *Japão (xogunato Ashikaga);1062 *Japão (xogunato Ashikaga);1074 *Japão (xogunato Ashikaga)
Yamaguchi 131.47 34.18|1050 *Japão (xogunato Ashikaga);1062 *Japão (xogunato Ashikaga);1074 *Japão (xogunato Ashikaga)
Nagoya 136.9 35.18|1050 *Japão (xogunato Ashikaga);1062 *Japão (xogunato Ashikaga);1074 *Japão (xogunato Ashikaga)
Fukui 136.22 36.06|1050 *Japão (xogunato Ashikaga);1062 *Japão (xogunato Ashikaga);1074 *Japão (xogunato Ashikaga)
Shizuoka 138.38 34.98|1050 *Japão (xogunato Ashikaga);1062 *Japão (xogunato Ashikaga);1074 *Japão (xogunato Ashikaga)
Matsue 133.05 35.47|1050 *Japão (xogunato Ashikaga);1062 *Japão (xogunato Ashikaga);1074 *Japão (xogunato Ashikaga)
Moers 6.63 51.45|1050 Condado de Moers;1062 Condado de Moers;1074 Condado de Moers
Bayreuth 11.58 49.95|1050 Margraviato de Brandemburgo-Kulmbach;1062 Margraviato de Brandemburgo-Kulmbach;1074 Margraviato de Brandemburgo-Kulmbach
Elbląg 19.4 54.15|1050 Estado da Ordem Teutônica;1062 Estado da Ordem Teutônica;1074 Estado da Ordem Teutônica
Tobolsk 68.25 58.2|1050 Canato de Tiumen (Abu'l-Khayr);1062 Canato de Tiumen (Abu'l-Khayr);1074 Canato de Tiumen (Abu'l-Khayr)
Kagoshima 130.56 31.6|1050 *Japão (xogunato Ashikaga);1062 *Japão (xogunato Ashikaga);1074 *Japão (xogunato Ashikaga)
Emden 7.21 53.37|1050 Frísia Oriental (casa Cirksena);1062 Frísia Oriental (casa Cirksena);1074 Frísia Oriental (casa Cirksena)
Inverness -4.25 57.47|1050 Senhorio das Ilhas (MacDonald);1062 Senhorio das Ilhas (MacDonald);1074 Senhorio das Ilhas (MacDonald)
Nha_Trang 109.17 12.25|1050 Champa;1062 Champa;1074 Champa
Chittagong 91.83 22.35|1050 Sultanato de Bengala (dinastia Ilyas Sha;1062 Sultanato de Bengala (dinastia Ilyas Sha;1074 Sultanato de Bengala (dinastia Ilyas Sha
Turku 22.27 60.45|1050 Reino da Suécia (Carlos Knutsson);1062 Reino da Suécia (Carlos Knutsson);1074 Reino da Suécia (Carlos Knutsson)
Helsinque 24.94 60.17|1050 Reino da Suécia (Carlos Knutsson);1062 Reino da Suécia (Carlos Knutsson);1074 Reino da Suécia (Carlos Knutsson)
Savonlinna 28.88 61.87|1050 Reino da Suécia (Carlos Knutsson);1062 Reino da Suécia (Carlos Knutsson);1074 Reino da Suécia (Carlos Knutsson)
Kragujevac 20.92 44.02|1050 Despotado da Sérvia;1062 Despotado da Sérvia;1074 Despotado da Sérvia
Petropavl 69.15 54.0|1050 Canato Uzbeque (Abu'l-Khayr);1062 Canato Uzbeque (Abu'l-Khayr);1074 Canato Uzbeque (Abu'l-Khayr)
Aktobe 57.2 50.28|1050 Canato Uzbeque (Abu'l-Khayr);1062 Canato Uzbeque (Abu'l-Khayr);1074 Canato Uzbeque (Abu'l-Khayr)
Kyzylorda 65.5 44.85|1050 Canato Uzbeque (Abu'l-Khayr);1062 Canato Uzbeque (Abu'l-Khayr);1074 Canato Uzbeque (Abu'l-Khayr)
Baikonur 63.38 45.98|1050 Canato Uzbeque (Abu'l-Khayr);1062 Canato Uzbeque (Abu'l-Khayr);1074 Canato Uzbeque (Abu'l-Khayr)
Istambul 28.98 41.01|1050 Império Bizantino;1062 Império Bizantino;1074 Império Bizantino
Kutaisi 42.7 42.25|1050 Reino da Geórgia;1062 Reino da Geórgia;1074 Reino da Geórgia
Jolo 121.0 6.05|1050 *Reinos e sultanatos locais;1062 *Reinos e sultanatos locais;1074 *Reinos e sultanatos locais
Vyatka 49.66 58.6|1050 Terra de Vya;1062 Terra de Vya;1074 Terra de Vya
Pskov 28.33 57.82|1050 República de Psk;1062 República de Psk;1074 República de Psk
Akkerman 30.35 46.2|1050 Principado da Mol;1062 Principado da Mol;1074 Principado da Mol
Lienz 12.77 46.83|1050 Condado de Gor;1062 Condado de Gor;1074 Condado de Gor
Buda 19.04 47.5|1050 Reino da Hun;1062 Reino da Hun;1074 Reino da Hun
Stuttgart 9.18 48.78|1050 Condado de Wür;1062 Condado de Wür;1074 Condado de Wür
Islay -6.2 55.75|1050 Senhorio das;1062 Senhorio das;1074 Senhorio das
Las Palmas -15.45 28.1|1050 Canárias (gua;1062 Canárias (gua;1074 Canárias (gua
Tenerife -16.55 28.35|1050 Canárias (gua;1062 Canárias (gua;1074 Canárias (gua
Cremona 10.02 45.13|1050 Ducado de Milão (Sfo;1062 Ducado de Milão (Sfo;1074 Ducado de Milão (Sfo
Rovigo 11.79 45.07|1050 Ducado de;1062 Ducado de;1074 Ducado de
Rimini 12.57 44.06|1050 Senhorio de Rim;1062 Senhorio de Rim;1074 Senhorio de Rim
Lepanto 21.83 38.39|1050 República de Ven;1062 República de Ven;1074 República de Ven
Modon 21.7 36.85|1050 República de Ven;1062 República de Ven;1074 República de Ven
Cefalônia 20.55 38.2|1050 Condado Pal;1062 Condado Pal;1074 Condado Pal
Shkodër 19.51 42.07|1050 República de Ven;1062 República de Ven;1074 República de Ven
Cetinje 18.92 42.39|1050 Principado da Zet;1062 Principado da Zet;1074 Principado da Zet
Jaunpur 82.68 25.75|1050 Sultanato de Jau;1062 Sultanato de Jau;1074 Sultanato de Jau
Bidar 77.52 17.91|1050 Sultanato Bah;1062 Sultanato Bah;1074 Sultanato Bah
Champaner 73.53 22.48|1050 Reino de Cham;1062 Reino de Cham;1074 Reino de Cham
Catmandu 85.32 27.71|1050 Reino Mal;1062 Reino Mal;1074 Reino Mal
Songhai 0.04 16.27|1050 Império Son;1062 Império Son;1074 Império Son
Tenochtitlán -99.13 19.43|1050 Império Ast;1062 Império Ast;1074 Império Ast
Yining 81.3 43.9|1050 Mogulistão;1062 Mogulistão;1074 Mogulistão
Derbent 48.29 42.06|1050 Xirvan;1062 Xirvan;1074 Xirvan
Leeuwarden 5.8 53.2|1050 Frísia (com;1062 Frísia (com;1074 Frísia (com
Cetinje 18.92 42.39|1050 Principado da Zeta;1062 Principado da Zeta;1074 Principado da Zeta
Samarinda 117.1 -0.5|1050 Reino de Kutai;1062 Reino de Kutai;1074 Reino de Kutai
Vladikavkaz 44.68 43.02|1050 Ossétia;1062 Ossétia;1074 Ossétia
Makhachkala 47.4 42.98|1050 Chechênia e Dag;1062 Chechênia e Dag;1074 Chechênia e Dag
Chania 24.02 35.5|1050 República de Veneza;1062 República de Veneza;1074 República de Veneza
Heraklion 25.14 35.33|1050 República de Veneza;1062 República de Veneza;1074 República de Veneza
Marib 45.32 15.46|1050 Tribos árabes;1062 Tribos árabes;1074 Tribos árabes
Voznesensk 31.33 47.57|1050 Campos Selvagens;1062 Campos Selvagens;1074 Campos Selvagens
Artvin 41.82 41.18|1050 Atabegado de Samtskhe;1062 Atabegado de Samtskhe;1074 Atabegado de Samtskhe
Batumi 41.68 41.62|1050 Principado da Gúria;1062 Principado da Gúria;1074 Principado da Gúria
Perm 56.25 58.0|1050 Bashkíria;1062 Bashkíria;1074 Bashkíria
Taghaza -5.0 23.6|1050 Tribos mouras;1062 Tribos mouras;1074 Tribos mouras
Finale 8.34 44.17|1050 Marquesado de Finale;1062 Marquesado de Finale;1074 Marquesado de Finale
Stavropol 42.0 45.05|1050 Grande Horda;1062 Grande Horda;1074 Grande Horda
Bela 66.3 26.23|1050 Chefias brahuis;1062 Chefias brahuis;1074 Chefias brahuis
Bakhchisarai 33.86 44.75|1050 Canato da Cri;1062 Canato da Cri;1074 Canato da Cri
Budva 18.86 42.3|1050 República de Ven;1062 República de Ven;1074 República de Ven
Pau -0.37 43.3|1050 Béarn;1062 Béarn;1074 Béarn
Saint-Jean-Pied-de-Port -1.24 43.16|1050 Reino de Navarra;1062 Reino de Navarra;1074 Reino de Navarra
Brindisi 17.94 40.63|1050 Reino de Nápoles (dinastia de Aragão);1062 Reino de Nápoles (dinastia de Aragão);1074 Reino de Nápoles (dinastia de Aragão)
Guwahati 91.74 26.14|1050 Reino de Kamata (Khen);1062 Reino de Kamata (Khen);1074 Reino de Kamata (Khen)
Mortara 8.74 45.25|1050 Ducado de Milão (Sforza);1062 Ducado de Milão (Sforza);1074 Ducado de Milão (Sforza)
Alessandria 8.61 44.91|1050 Ducado de Milão (Sforza);1062 Ducado de Milão (Sforza);1074 Ducado de Milão (Sforza)
Novara 8.62 45.45|1050 Ducado de Milão (Sforza);1062 Ducado de Milão (Sforza);1074 Ducado de Milão (Sforza)
Vigevano 8.86 45.32|1050 Ducado de Milão (Sforza);1062 Ducado de Milão (Sforza);1074 Ducado de Milão (Sforza)
Cooch_Behar 89.45 26.32|1050 Reino de Kamata (Khen);1062 Reino de Kamata (Khen);1074 Reino de Kamata (Khen)
Sondrio 9.87 46.17|1050 Ducado de Milão (Sforza);1062 Ducado de Milão (Sforza);1074 Ducado de Milão (Sforza)
Hyderabad 78.47 17.38|1050 Sultanato Bahmânida;1062 Sultanato Bahmânida;1074 Sultanato Bahmânida
Hyderabad_Decão 78.47 17.38|1050 Sultanato Bahmânida;1062 Sultanato Bahmânida;1074 Sultanato Bahmânida
La_Valletta 14.43 35.89|1050 Coroa de Aragão;1062 Coroa de Aragão;1074 Coroa de Aragão
Weimar 11.33 50.98|1050 Landgraviato da Turíngia (Guilherme III);1062 Landgraviato da Turíngia (Guilherme III);1074 Landgraviato da Turíngia (Guilherme III)
Dhaka_Gaur 88.14 25.0|1050 Sultanato de Bengala (dinastia Ilyas Sha;1062 Sultanato de Bengala (dinastia Ilyas Sha;1074 Sultanato de Bengala (dinastia Ilyas Sha
Hooghly 88.39 22.9|1050 Sultanato de Bengala (dinastia Ilyas Sha;1062 Sultanato de Bengala (dinastia Ilyas Sha;1074 Sultanato de Bengala (dinastia Ilyas Sha
Prome 95.22 18.82|1050 Reino de Ava;1062 Reino de Ava;1074 Reino de Ava
Murshidabad 88.27 24.18|1050 Sultanato de Bengala (dinastia Ilyas Sha;1062 Sultanato de Bengala (dinastia Ilyas Sha;1074 Sultanato de Bengala (dinastia Ilyas Sha
Midnapore 87.32 22.42|1050 Sultanato de Bengala (dinastia Ilyas Sha;1062 Sultanato de Bengala (dinastia Ilyas Sha;1074 Sultanato de Bengala (dinastia Ilyas Sha
Altenburg 12.43 50.99|1050 Landgraviato da Turíngia (Guilherme III);1062 Landgraviato da Turíngia (Guilherme III);1074 Landgraviato da Turíngia (Guilherme III)
Gota 10.7 50.95|1050 Landgraviato da Turíngia (Guilherme III);1062 Landgraviato da Turíngia (Guilherme III);1074 Landgraviato da Turíngia (Guilherme III)
Farrukhabad 79.58 27.40|1050 Sultanato de Jaunpur (Sharqi);1062 Sultanato de Jaunpur (Sharqi);1074 Sultanato de Jaunpur (Sharqi)
Lucknow 80.95 26.85|1050 Sultanato de Jaunpur (Sharqi);1062 Sultanato de Jaunpur (Sharqi);1074 Sultanato de Jaunpur (Sharqi)
Varanasi 83.0 25.32|1050 Sultanato de Jaunpur (Sharqi);1062 Sultanato de Jaunpur (Sharqi);1074 Sultanato de Jaunpur (Sharqi)
Dorogobuzh 33.3 54.91|1050 Grão-Ducado da Lituânia;1062 Grão-Ducado da Lituânia;1074 Grão-Ducado da Lituânia
Starodub 32.77 52.59|1050 Grão-Ducado da Lituânia;1062 Grão-Ducado da Lituânia;1074 Grão-Ducado da Lituânia
Baturyn 32.88 51.34|1050 Grão-Ducado da Lituânia;1062 Grão-Ducado da Lituânia;1074 Grão-Ducado da Lituânia
Hlukhiv 33.91 51.68|1050 Grão-Ducado da Lituânia;1062 Grão-Ducado da Lituânia;1074 Grão-Ducado da Lituânia
São_Petersburgo 30.35 59.93|1050 República de Novgorod;1062 República de Novgorod;1074 República de Novgorod
Merano 11.16 46.67|1050 Tirol e Áustria Anterior (Sigismundo);1062 Tirol e Áustria Anterior (Sigismundo);1074 Tirol e Áustria Anterior (Sigismundo)
Ahmadnagar 74.74 19.1|1050 Sultanato Bahmânida;1062 Sultanato Bahmânida;1074 Sultanato Bahmânida
Kuwait 47.98 29.37|1050 Costa do Cuaite (tribos árabes);1062 Costa do Cuaite (tribos árabes);1074 Costa do Cuaite (tribos árabes)
Port_of_Spain -61.51 10.65|1050 Povos indígenas;1062 Povos indígenas;1074 Povos indígenas
Cirebon 108.56 -6.71|1050 Reino da Sunda (Pajajaran);1062 Reino da Sunda (Pajajaran);1074 Reino da Sunda (Pajajaran)
Port-de-Paix -72.83 19.92|1050 Hispaniola (cacicados taínos);1062 Hispaniola (cacicados taínos);1074 Hispaniola (cacicados taínos)
Cap-Haïtien -72.2 19.76|1050 Hispaniola (cacicados taínos);1062 Hispaniola (cacicados taínos);1074 Hispaniola (cacicados taínos)
Porto_Príncipe -72.34 18.54|1050 Hispaniola (cacicados taínos);1062 Hispaniola (cacicados taínos);1074 Hispaniola (cacicados taínos)
Pune 73.86 18.52|1050 Sultanato Bahmânida;1062 Sultanato Bahmânida;1074 Sultanato Bahmânida
Nashik 73.79 20.0|1050 Sultanato Bahmânida;1062 Sultanato Bahmânida;1074 Sultanato Bahmânida
Raigad 73.44 18.23|1050 Sultanato Bahmânida;1062 Sultanato Bahmânida;1074 Sultanato Bahmânida
Porto_Longone 10.4 42.77|1050 Coroa de Aragão;1062 Coroa de Aragão;1074 Coroa de Aragão
Golmud 94.9 36.4|1050 Kokonor (tibetanos e mongóis locais);1062 Kokonor (tibetanos e mongóis locais);1074 Kokonor (tibetanos e mongóis locais)
Lefkada 20.7 38.75|1050 Condado Palatino de Cefalônia e Zacinto ;1062 Condado Palatino de Cefalônia e Zacinto ;1074 Condado Palatino de Cefalônia e Zacinto 
Urga 106.9 47.92|1050 Yuan do Norte (mongóis do norte);1062 Yuan do Norte (mongóis do norte);1074 Yuan do Norte (mongóis do norte)
Lêucade 20.7 38.83|1050 Condado Palatino de Cefalônia e Zacinto ;1062 Condado Palatino de Cefalônia e Zacinto ;1074 Condado Palatino de Cefalônia e Zacinto 
Mahón 4.26 39.88|1050 Coroa de Aragão;1062 Coroa de Aragão;1074 Coroa de Aragão
Orbetello 11.21 42.46|1050 Coroa de Aragão;1062 Coroa de Aragão;1074 Coroa de Aragão
Imotski 17.21 43.45|1050 Reino da Hungria;1062 Reino da Hungria;1074 Reino da Hungria
San_Sebastián -1.98 43.32|1050 Coroa de Castela;1062 Coroa de Castela;1074 Coroa de Castela
Sambalpur 83.97 21.47|1050 Reino de Patna (chauhans);1062 Reino de Patna (chauhans);1074 Reino de Patna (chauhans)
Balangir 83.49 20.72|1050 Reino de Patna (chauhans);1062 Reino de Patna (chauhans);1074 Reino de Patna (chauhans)
Nsawam -0.35 5.81|1050 Acãs de Akwamu (chefias);1062 Acãs de Akwamu (chefias);1074 Acãs de Akwamu (chefias)
Nagpur 79.09 21.15|1050 Chefias gonds de Deogarh;1062 Chefias gonds de Deogarh;1074 Chefias gonds de Deogarh
Katmandu 85.32 27.71|1050 Reino Malla (Yaksha Malla);1062 Reino Malla (Yaksha Malla);1074 Reino Malla (Yaksha Malla)
Kherson 32.61 46.64|1050 Campos Selvagens (estepe);1062 Campos Selvagens (estepe);1074 Campos Selvagens (estepe)
Santo_Domingo -69.9 18.48|1050 Hispaniola (cacicados taínos);1062 Hispaniola (cacicados taínos);1074 Hispaniola (cacicados taínos)
Varsóvia 21.01 52.23|1050 Ducado da Mas;1062 Ducado da Mas;1074 Ducado da Mas
Faenza 11.88 44.29|1050 Faenza;1062 Faenza;1074 Faenza
Módena 10.93 44.65|1050 Ducado de;1062 Ducado de;1074 Ducado de
Tournai 3.39 50.61|1050 Reino da França;1062 Reino da França;1074 Reino da França
Groninga 6.57 53.22|1050 Groninga e;1062 Groninga e;1074 Groninga e
Utrecht 5.12 52.09|1050 Principado-Bispado de Utr;1062 Principado-Bispado de Utr;1074 Principado-Bispado de Utr
Basileia 7.59 47.55|1050 Cidade Livre;1062 Cidade Livre;1074 Cidade Livre
Lugano 8.95 46.01|1050 Ducado de Milão;1062 Ducado de Milão;1074 Ducado de Milão
Kufstein 12.17 47.58|1050 Ducado da Baviera-Lan;1062 Ducado da Baviera-Lan;1074 Ducado da Baviera-Lan
Cleves 6.14 51.79|1050 Ducado de Cle;1062 Ducado de Cle;1074 Ducado de Cle
Düsseldorf 6.78 51.23|1050 Ducados de Jülich e;1062 Ducados de Jülich e;1074 Ducados de Jülich e
Marrakech -7.99 31.63|1050 Emirado de Mar;1062 Emirado de Mar;1074 Emirado de Mar
Orã -0.64 35.7|1050 Reino Zia;1062 Reino Zia;1074 Reino Zia
Constantina 6.61 36.36|1050 Reino Haf;1062 Reino Haf;1074 Reino Haf
Meca 39.83 21.42|1050 Xerifado de Meca (vas;1062 Xerifado de Meca (vas;1074 Xerifado de Meca (vas
Maraş 36.93 37.58|1050 Beilhique de Dul;1062 Beilhique de Dul;1074 Beilhique de Dul
Astracã 48.03 46.35|1050 Grande Horda;1062 Grande Horda;1074 Grande Horda
Chanderi 78.14 24.71|1050 Sultanato de Mal;1062 Sultanato de Mal;1074 Sultanato de Mal
Mandu 75.4 22.36|1050 Sultanato de Mal;1062 Sultanato de Mal;1074 Sultanato de Mal
Golconda 78.4 17.38|1050 Sultanato Bah;1062 Sultanato Bah;1074 Sultanato Bah
Sadiya 95.67 27.83|1050 Reino Chu;1062 Reino Chu;1074 Reino Chu
Kalutara 79.96 6.58|1050 Reino de Kotte;1062 Reino de Kotte;1074 Reino de Kotte
Ratnapura 80.4 6.68|1050 Reino de Kotte;1062 Reino de Kotte;1074 Reino de Kotte
Toungoo 96.43 18.94|1050 Reino de Ava;1062 Reino de Ava;1074 Reino de Ava
Pegu 96.48 17.34|1050 Reino de Han;1062 Reino de Han;1074 Reino de Han
Johor Bahru 103.74 1.5|1050 Sultanato de Mal;1062 Sultanato de Mal;1074 Sultanato de Mal
Pasai 97.15 5.1|1050 Reinos do nor;1062 Reinos do nor;1074 Reinos do nor
Muscat 58.55 23.55|1050 Reino de Orm;1062 Reino de Orm;1074 Reino de Orm
Manama 50.55 26.15|1050 Bahrein (Sul;1062 Bahrein (Sul;1074 Bahrein (Sul
Saná 44.2 15.35|1050 Imamato;1062 Imamato;1074 Imamato
Soba 32.68 15.52|1050 Reino de Aló;1062 Reino de Aló;1074 Reino de Aló
Tzintzuntzan -101.58 19.63|1050 Reino Pur;1062 Reino Pur;1074 Reino Pur
Mérida (T'hó) -89.62 20.97|1050 Chakán;1062 Chakán;1074 Chakán
Chichén -88.57 20.68|1050 Cupul;1062 Cupul;1074 Cupul
Chetumal -88.3 18.5|1050 Chetumal;1062 Chetumal;1074 Chetumal
Quito -78.51 -0.22|1050 Império Inca;1062 Império Inca;1074 Império Inca
Lima -77.03 -12.05|1050 Império Inca;1062 Império Inca;1074 Império Inca
Camerino 13.07 43.14|1050 Senhorio de Camerino;1062 Senhorio de Camerino;1074 Senhorio de Camerino
Raigama 80.1 6.7|1050 Reino de Kotte;1062 Reino de Kotte;1074 Reino de Kotte
Cidade_do_México -99.13 19.43|1050 Império Asteca;1062 Império Asteca;1074 Império Asteca
Guatemala -90.73 14.56|1050 América Central (estados maias e outros ;1062 América Central (estados maias e outros ;1074 América Central (estados maias e outros 
Santa_Marta -74.2 11.23|1050 Kogui/Kaggabba;1062 Kogui/Kaggabba;1074 Kogui/Kaggabba
Panamá -79.52 8.98|1050 Povos indígenas;1062 Povos indígenas;1074 Povos indígenas
Taungu 96.43 18.94|1050 Reino de Ava;1062 Reino de Ava;1074 Reino de Ava
Agadir -9.55 30.42|1050 Chefias do Sus;1062 Chefias do Sus;1074 Chefias do Sus
Sana 44.21 15.35|1050 Imamato zaidita do Iêmen;1062 Imamato zaidita do Iêmen;1074 Imamato zaidita do Iêmen
Providência -81.37 13.35|1050 Muíscas e outros povos indígenas;1062 Muíscas e outros povos indígenas;1074 Muíscas e outros povos indígenas
Siak 102.05 0.8|1050 Sultanato de Malaca;1062 Sultanato de Malaca;1074 Sultanato de Malaca
Orenburg 55.1 51.77|1050 Grande Horda Nogai;1062 Grande Horda Nogai;1074 Grande Horda Nogai
Kuala_Selangor 101.28 3.33|1050 Sultanato de Malaca;1062 Sultanato de Malaca;1074 Sultanato de Malaca
Roatán -86.53 16.33|1050 América Central (estados maias e outros ;1062 América Central (estados maias e outros ;1074 América Central (estados maias e outros 
Bejaia 5.07 36.75|1050 Reino Haféssida de Túnis;1062 Reino Haféssida de Túnis;1074 Reino Haféssida de Túnis
Galle 80.22 6.06|1050 Reino de Kotte;1062 Reino de Kotte;1074 Reino de Kotte
Hyderabad-Sind 68.37 25.39|1050 Sind (dinastia Samma);1062 Sind (dinastia Samma);1074 Sind (dinastia Samma)
Ormuz 56.46 27.09|1050 Reino de Ormuz;1062 Reino de Ormuz;1074 Reino de Ormuz
Mossuril 40.6 -14.95|1050 Povos bantos;1062 Povos bantos;1074 Povos bantos
Marraquexe_45 -7.99 31.63|1050 Emirado de Marraquexe (Hintata);1062 Emirado de Marraquexe (Hintata);1074 Emirado de Marraquexe (Hintata)
Sulzbach 11.75 49.5|1050 Ducado da Baviera-Landshut;1062 Ducado da Baviera-Landshut;1074 Ducado da Baviera-Landshut
Elista 44.27 46.31|1050 Grande Horda;1062 Grande Horda;1074 Grande Horda
Mascate 58.55 23.6|1050 Reino de Ormuz;1062 Reino de Ormuz;1074 Reino de Ormuz
Kingston_Jamaica -76.8 18.02|1050 Jamaica (taínos);1062 Jamaica (taínos);1074 Jamaica (taínos)
Skradin 15.93 43.82|1050 Reino da Hungria;1062 Reino da Hungria;1074 Reino da Hungria
Neuburg 11.18 48.73|1050 Ducado da Baviera-Landshut;1062 Ducado da Baviera-Landshut;1074 Ducado da Baviera-Landshut
Cochim 76.26 9.95|1050 Reino de Cochim;1062 Reino de Cochim;1074 Reino de Cochim
Quilon 76.6 8.9|1050 Principados do centro do Kerala (Kayamku;1062 Principados do centro do Kerala (Kayamku;1074 Principados do centro do Kerala (Kayamku
Pungo_Andongo 15.58 -9.67|1050 Povos bantos;1062 Povos bantos;1074 Povos bantos
São_Tomé_de_Meliapor 80.25 13.02|1050 Império de Vijayanagara;1062 Império de Vijayanagara;1074 Império de Vijayanagara
Nojpetén -89.89 16.93|1050 América Central (estados maias e outros ;1062 América Central (estados maias e outros ;1074 América Central (estados maias e outros 
Machilipatnam 81.14 16.19|1050 Reino de Orissa (Gajapati);1062 Reino de Orissa (Gajapati);1074 Reino de Orissa (Gajapati)
Rasht 49.58 37.28|1050 Principados do Cáspio (Gilan e Mazandara;1062 Principados do Cáspio (Gilan e Mazandara;1074 Principados do Cáspio (Gilan e Mazandara
Ouidah 2.09 6.4|1050 Chefias huedás (Savi);1062 Chefias huedás (Savi);1074 Chefias huedás (Savi)
Tiberíades 35.53 32.79|1050 Sultanato Mameluco;1062 Sultanato Mameluco;1074 Sultanato Mameluco
Haifa 34.99 32.82|1050 Sultanato Mameluco;1062 Sultanato Mameluco;1074 Sultanato Mameluco
Girga 31.89 26.34|1050 Sultanato Mameluco;1062 Sultanato Mameluco;1074 Sultanato Mameluco
Mulhouse 7.34 47.75|1050 Cidade Livre Imperial de Mulhouse;1062 Cidade Livre Imperial de Mulhouse;1074 Cidade Livre Imperial de Mulhouse
El_Jadida -8.5 33.25|1050 Emirado de Marraquexe (Hintata);1062 Emirado de Marraquexe (Hintata);1074 Emirado de Marraquexe (Hintata)
Sennar 33.57 13.55|1050 Reino de Alódia (Soba);1062 Reino de Alódia (Soba);1074 Reino de Alódia (Soba)
El_Obeid 30.22 13.18|1050 Reino de Alódia (Soba);1062 Reino de Alódia (Soba);1074 Reino de Alódia (Soba)
Bratislava 17.11 48.15|1050 Reino da Hun;1062 Reino da Hun;1074 Reino da Hun
Bender 29.48 46.83|1050 Principado da Mol;1062 Principado da Mol;1074 Principado da Mol
Náuplia 22.8 37.57|1050 República de Ven;1062 República de Ven;1074 República de Ven
Naxos 25.45 37.07|1050 Ducado de Naxos;1062 Ducado de Naxos;1074 Ducado de Naxos
Casale 8.45 45.13|1050 Marquesado de Mon;1062 Marquesado de Mon;1074 Marquesado de Mon
Mântua 10.79 45.16|1050 Marquesado de Mân;1062 Marquesado de Mân;1074 Marquesado de Mân
Chambéry 5.92 45.57|1050 Ducado de Sab;1062 Ducado de Sab;1074 Ducado de Sab
Lausanne 6.63 46.52|1050 Principado-Bispado de Lau;1062 Principado-Bispado de Lau;1074 Principado-Bispado de Lau
Genebra 6.14 46.2|1050 Principado-Bispado de Gen;1062 Principado-Bispado de Gen;1074 Principado-Bispado de Gen
Nantes -1.55 47.22|1050 Ducado da Bre;1062 Ducado da Bre;1074 Ducado da Bre
Constança 9.18 47.685|1050 Cidade Livre Imperial de Con;1062 Cidade Livre Imperial de Con;1074 Cidade Livre Imperial de Con
Shamakhi 48.64 40.63|1050 Xirvan;1062 Xirvan;1074 Xirvan
Hampi 76.46 15.34|1050 Império de Vij;1062 Império de Vij;1074 Império de Vij
Ava 95.98 21.86|1050 Reino de Ava;1062 Reino de Ava;1074 Reino de Ava
Montevidéu -56.1 -34.7|1050 Charruas;1062 Charruas;1074 Charruas
Corrientes -58.7 -27.6|1050 Charruas;1062 Charruas;1074 Charruas
Salto -57.5 -31.4|1050 Charruas;1062 Charruas;1074 Charruas
Pinerolo 7.33 44.88|1050 Ducado de Saboia;1062 Ducado de Saboia;1074 Ducado de Saboia
Gex 6.06 46.33|1050 Ducado de Saboia;1062 Ducado de Saboia;1074 Ducado de Saboia
Thonon 6.48 46.37|1050 Ducado de Saboia;1062 Ducado de Saboia;1074 Ducado de Saboia
Szigetvár 17.8 46.05|1050 Reino da Hungria;1062 Reino da Hungria;1074 Reino da Hungria
La_Goleta 10.305 36.818|1050 Reino Haféssida de Túnis;1062 Reino Haféssida de Túnis;1074 Reino Haféssida de Túnis
Vilcabamba -73.2 -12.9|1050 Império Inca;1062 Império Inca;1074 Império Inca
Salvador -38.5 -12.97|1050 Povos indígenas;1062 Povos indígenas;1074 Povos indígenas
Bourg 5.23 46.2|1050 Ducado de Saboia;1062 Ducado de Saboia;1074 Ducado de Saboia
Fiľakovo 19.82 48.27|1050 Reino da Hungria;1062 Reino da Hungria;1074 Reino da Hungria
Bourg-en-Bresse 5.23 46.2|1050 Ducado de Saboia;1062 Ducado de Saboia;1074 Ducado de Saboia
Brașov 25.6 45.65|1050 Reino da Hungria;1062 Reino da Hungria;1074 Reino da Hungria
Yangon 96.15 16.8|1050 Reino de Hanthawaddy (Pegu);1062 Reino de Hanthawaddy (Pegu);1074 Reino de Hanthawaddy (Pegu)
Lučenec_Sul 19.66 48.2|1050 Reino da Hungria;1062 Reino da Hungria;1074 Reino da Hungria
Košice 21.26 48.72|1050 Reino da Hungria;1062 Reino da Hungria;1074 Reino da Hungria
Palmares -36.05 -9.17|1050 Povos indígenas;1062 Povos indígenas;1074 Povos indígenas
Jacarta 106.83 -6.18|1050 Reino da Sunda (Pajajaran);1062 Reino da Sunda (Pajajaran);1074 Reino da Sunda (Pajajaran)
Karlsruhe 8.4 49.01|1050 Margraviato de Baden;1062 Margraviato de Baden;1074 Margraviato de Baden
Kassa_Košice 21.26 48.72|1050 Reino da Hungria;1062 Reino da Hungria;1074 Reino da Hungria
Satu_Mare 22.88 47.79|1050 Reino da Hungria;1062 Reino da Hungria;1074 Reino da Hungria
Fenestrelle 7.05 45.04|1050 Ducado de Saboia;1062 Ducado de Saboia;1074 Ducado de Saboia
Lugoj 21.9 45.69|1050 Reino da Hungria;1062 Reino da Hungria;1074 Reino da Hungria
Debrecen 21.63 47.53|1050 Reino da Hungria;1062 Reino da Hungria;1074 Reino da Hungria
Bahawalpur 71.68 29.4|1050 Sultanato de Multan (Langah);1062 Sultanato de Multan (Langah);1074 Sultanato de Multan (Langah)
Serang 106.15 -6.15|1050 Reino da Sunda (Pajajaran);1062 Reino da Sunda (Pajajaran);1074 Reino da Sunda (Pajajaran)
Nagykanizsa 16.99 46.45|1050 Reino da Hungria;1062 Reino da Hungria;1074 Reino da Hungria
Vác 19.13 47.78|1050 Reino da Hungria;1062 Reino da Hungria;1074 Reino da Hungria
Şamaxı 48.64 40.63|1050 Xirvan (xirvanxás);1062 Xirvan (xirvanxás);1074 Xirvan (xirvanxás)
Rastatt 8.2 48.86|1050 Margraviato de Baden;1062 Margraviato de Baden;1074 Margraviato de Baden
Cao_Bằng 106.26 22.67|1050 Đại Việt (dinastia Lê);1062 Đại Việt (dinastia Lê);1074 Đại Việt (dinastia Lê)
Hue 107.59 16.46|1050 Đại Việt (dinastia Lê);1062 Đại Việt (dinastia Lê);1074 Đại Việt (dinastia Lê)
Kinsale -8.52 51.71|1050 Senhorio da Irlanda (Inglaterra);1062 Senhorio da Irlanda (Inglaterra);1074 Senhorio da Irlanda (Inglaterra)
Nijni_Novgorod 44.0 56.33|1050 Grão-Principado de Moscou;1062 Grão-Principado de Moscou;1074 Grão-Principado de Moscou
Budapeste_46 19.04 47.5|1050 Reino da Hungria;1062 Reino da Hungria;1074 Reino da Hungria
Recife -34.93 -8.06|1050 Povos indígenas;1062 Povos indígenas;1074 Povos indígenas
Stralsund 13.08 54.31|1050 Ducado da Pomerânia;1062 Ducado da Pomerânia;1074 Ducado da Pomerânia
Kołobrzeg 15.6 54.15|1050 Ducado da Pomerânia;1062 Ducado da Pomerânia;1074 Ducado da Pomerânia
Lębork 17.75 54.54|1050 Ducado da Pomerânia;1062 Ducado da Pomerânia;1074 Ducado da Pomerânia
Gryfino_leste 14.6 53.25|1050 Ducado da Pomerânia;1062 Ducado da Pomerânia;1074 Ducado da Pomerânia
Sedan 4.94 49.7|1050 Senhorio de Sedan;1062 Senhorio de Sedan;1074 Senhorio de Sedan
Limerick -8.6 52.65|1050 Senhorio da Irlanda (Inglaterra);1062 Senhorio da Irlanda (Inglaterra);1074 Senhorio da Irlanda (Inglaterra)
Belize -88.2 17.5|1050 Dzuluinicob (província maia);1062 Dzuluinicob (província maia);1074 Dzuluinicob (província maia)
Budapeste_45 19.04 47.5|1050 Reino da Hungria;1062 Reino da Hungria;1074 Reino da Hungria
Bratislava_45 17.11 48.17|1050 Reino da Hungria;1062 Reino da Hungria;1074 Reino da Hungria
Nagapattinam 79.83 10.77|1050 Império de Vijayanagara;1062 Império de Vijayanagara;1074 Império de Vijayanagara
Philippeville 4.54 50.2|1050 Principado-Bispado de Liège;1062 Principado-Bispado de Liège;1074 Principado-Bispado de Liège
Mariembourg 4.52 50.1|1050 Principado-Bispado de Liège;1062 Principado-Bispado de Liège;1074 Principado-Bispado de Liège
Komárno 18.13 47.76|1050 Reino da Hungria;1062 Reino da Hungria;1074 Reino da Hungria
Mumbai 72.88 19.07|1050 Sultanato de Guzerate;1062 Sultanato de Guzerate;1074 Sultanato de Guzerate
Padang 100.4 -0.93|1050 Reino de Pagaruyung (Minangkabau);1062 Reino de Pagaruyung (Minangkabau);1074 Reino de Pagaruyung (Minangkabau)
Colônia_do_Sacramento -57.75 -34.42|1050 Charruas, chanás e guaranis;1062 Charruas, chanás e guaranis;1074 Charruas, chanás e guaranis
Bratislava_44 17.11 48.15|1050 Reino da Hungria;1062 Reino da Hungria;1074 Reino da Hungria
Neuchâtel 6.93 47.0|1050 Condado de Neuchâtel;1062 Condado de Neuchâtel;1074 Condado de Neuchâtel
Caracas -66.9 10.48|1050 Povos indígenas;1062 Povos indígenas;1074 Povos indígenas
Rosário -60.65 -32.95|1050 Puelmapu (mapuches, ranqueles e tehuelch;1062 Puelmapu (mapuches, ranqueles e tehuelch;1074 Puelmapu (mapuches, ranqueles e tehuelch
Brod 18.0 45.1|1050 Reino da Hungria;1062 Reino da Hungria;1074 Reino da Hungria
Thane 72.97 19.2|1050 Sultanato de Guzerate;1062 Sultanato de Guzerate;1074 Sultanato de Guzerate
Bassein 72.83 19.37|1050 Sultanato de Guzerate;1062 Sultanato de Guzerate;1074 Sultanato de Guzerate
Santo_Ângelo -54.26 -28.3|1050 Charruas, chanás e guaranis;1062 Charruas, chanás e guaranis;1074 Charruas, chanás e guaranis
Rivera -55.55 -30.9|1050 Charruas, chanás e guaranis;1062 Charruas, chanás e guaranis;1074 Charruas, chanás e guaranis
Masoller -55.19 -31.16|1050 Charruas, chanás e guaranis;1062 Charruas, chanás e guaranis;1074 Charruas, chanás e guaranis
Encarnação -55.87 -27.3|1050 Mbya;1062 Mbya;1074 Mbya
Gondar 37.46 12.6|1050 Abissínia;1062 Abissínia;1074 Abissínia
Quelimane 36.89 -17.88|1050 Povos bantos;1062 Povos bantos;1074 Povos bantos
Antananarivo 47.52 -18.91|1050 Chefias merinas;1062 Chefias merinas;1074 Chefias merinas
La_Paz -68.15 -16.5|1050 Império Inca;1062 Império Inca;1074 Império Inca
Cēsis 25.27 57.31|1050 Livônia (Ordem;1062 Livônia (Ordem;1074 Livônia (Ordem
Jelgava 23.72 56.65|1050 Livônia (Ordem;1062 Livônia (Ordem;1074 Livônia (Ordem
Kazan 49.12 55.79|1050 Canato de Caz;1062 Canato de Caz;1074 Canato de Caz
Ufa 55.97 54.74|1050 Bashk;1062 Bashk;1074 Bashk
Dithmarschen_Heide 9.1 54.2|1050 República de Dith;1062 República de Dith;1074 República de Dith
Kassel 9.48 51.31|1050 Landgraviato de Hesse;1062 Landgraviato de Hesse;1074 Landgraviato de Hesse
Jever 7.9 53.57|1050 Senhorio de Jever;1062 Senhorio de Jever;1074 Senhorio de Jever
Metz 6.18 49.12|1050 Bispados de Metz;1062 Bispados de Metz;1074 Bispados de Metz
Montalcino 11.49 43.06|1050 República de Siena;1062 República de Siena;1074 República de Siena
Quios 26.1 38.37|1050 Quios;1062 Quios;1074 Quios
Ulcinj 19.21 41.93|1050 República de Ven;1062 República de Ven;1074 República de Ven
Colombo 79.86 6.93|1050 Reino de Kotte/Ceilão;1062 Reino de Kotte/Ceilão;1074 Reino de Kotte/Ceilão
Kotte 79.9 6.89|1050 Reino de Kotte;1062 Reino de Kotte;1074 Reino de Kotte
Mrauk-U 93.19 20.59|1050 Reino de Mrauk;1062 Reino de Mrauk;1074 Reino de Mrauk
Chiang_Mai 98.98 18.79|1050 Reino de Lan Na;1062 Reino de Lan Na;1074 Reino de Lan Na
Ayutthaya 100.57 14.35|1050 Reino de Ayutthaya (Sião);1062 Reino de Ayutthaya (Sião);1074 Reino de Ayutthaya (Sião)
Vientiane 102.6 17.97|1050 Reino de Lan Xang;1062 Reino de Lan Xang;1074 Reino de Lan Xang
Mombaça 39.60 -3.95|1050 Sultanato de Mom;1062 Sultanato de Mom;1074 Sultanato de Mom
Gao -0.04 16.27|1050 Império Songai;1062 Império Songai;1074 Império Songai
Temuco -72.6 -38.74|1050 Wallmapu;1062 Wallmapu;1074 Wallmapu
Ehrenbreitstein 7.615 50.365|1050 Eleitorado de Tré;1062 Eleitorado de Tré;1074 Eleitorado de Tré
Reval 24.75 59.44|1050 Livônia (Ordem Teutônica);1062 Livônia (Ordem Teutônica);1074 Livônia (Ordem Teutônica)
Põltsamaa 25.97 58.65|1050 Livônia (Ordem Teutônica);1062 Livônia (Ordem Teutônica);1074 Livônia (Ordem Teutônica)
Udaipur 73.71 24.58|1050 Reinos rajputes (Mewar, Marwar, Amber e ;1062 Reinos rajputes (Mewar, Marwar, Amber e ;1074 Reinos rajputes (Mewar, Marwar, Amber e 
Angol -72.7 -37.8|1050 Wallmapu (mapuches independentes);1062 Wallmapu (mapuches independentes);1074 Wallmapu (mapuches independentes)
Pärnu 24.5 58.39|1050 Bispado de Ösel-Wiek;1062 Bispado de Ösel-Wiek;1074 Bispado de Ösel-Wiek
Amboina 128.18 -3.7|1050 Molucas (Ternate, Tidore e outros);1062 Molucas (Ternate, Tidore e outros);1074 Molucas (Ternate, Tidore e outros)
Mergui 98.6 12.44|1050 Reino de Ayutthaya (Sião);1062 Reino de Ayutthaya (Sião);1074 Reino de Ayutthaya (Sião)
Osorno -73.14 -40.57|1050 Wallmapu (mapuches independentes);1062 Wallmapu (mapuches independentes);1074 Wallmapu (mapuches independentes)
Mirandola 11.07 44.89|1050 Condado de Mirandola;1062 Condado de Mirandola;1074 Condado de Mirandola
Savanur 75.33 14.97|1050 Império de Vijayanagara;1062 Império de Vijayanagara;1074 Império de Vijayanagara
Lassa 91.1 29.65|1050 Tibete (Rinpungpa);1062 Tibete (Rinpungpa);1074 Tibete (Rinpungpa)
Gingee 79.42 12.25|1050 Império de Vijayanagara;1062 Império de Vijayanagara;1074 Império de Vijayanagara
Vellore 79.13 12.92|1050 Império de Vijayanagara;1062 Império de Vijayanagara;1074 Império de Vijayanagara
Vinnytsia 28.47 49.23|1050 Grão-Ducado da Lituânia;1062 Grão-Ducado da Lituânia;1074 Grão-Ducado da Lituânia
Kolar 78.13 13.14|1050 Império de Vijayanagara;1062 Império de Vijayanagara;1074 Império de Vijayanagara
Chyhyryn 32.66 49.08|1050 Grão-Ducado da Lituânia;1062 Grão-Ducado da Lituânia;1074 Grão-Ducado da Lituânia
Bratslav 28.94 48.82|1050 Grão-Ducado da Lituânia;1062 Grão-Ducado da Lituânia;1074 Grão-Ducado da Lituânia
Bila_Tserkva 30.11 49.8|1050 Grão-Ducado da Lituânia;1062 Grão-Ducado da Lituânia;1074 Grão-Ducado da Lituânia
Kyiv 30.52 50.45|1050 Grão-Ducado da Lituânia;1062 Grão-Ducado da Lituânia;1074 Grão-Ducado da Lituânia
Poltava 34.55 49.59|1050 Grão-Ducado da Lituânia;1062 Grão-Ducado da Lituânia;1074 Grão-Ducado da Lituânia
Madras 80.27 13.08|1050 Império de Vijayanagara;1062 Império de Vijayanagara;1074 Império de Vijayanagara
Gurramkonda 78.58 13.78|1050 Império de Vijayanagara;1062 Império de Vijayanagara;1074 Império de Vijayanagara
Kadapa 78.82 14.47|1050 Império de Vijayanagara;1062 Império de Vijayanagara;1074 Império de Vijayanagara
Arcot 79.33 12.9|1050 Império de Vijayanagara;1062 Império de Vijayanagara;1074 Império de Vijayanagara
Mangalore 74.86 12.88|1050 Império de Vijayanagara;1062 Império de Vijayanagara;1074 Império de Vijayanagara
Hofuf 49.58 25.38|1050 Tribos árabes;1062 Tribos árabes;1074 Tribos árabes
Ramanathapuram 78.83 9.37|1050 Império de Vijayanagara;1062 Império de Vijayanagara;1074 Império de Vijayanagara
Nikopol 34.4 47.57|1050 Campos Selvagens (estepe);1062 Campos Selvagens (estepe);1074 Campos Selvagens (estepe)
Surat 72.83 21.2|1050 Sultanato de Guzerate;1062 Sultanato de Guzerate;1074 Sultanato de Guzerate
Bharuch 72.99 21.7|1050 Sultanato de Guzerate;1062 Sultanato de Guzerate;1074 Sultanato de Guzerate
Savannah -81.09 32.08|1050 Chefias mississipianas (Coosa e outras);1062 Chefias mississipianas (Coosa e outras);1074 Chefias mississipianas (Coosa e outras)
Pensacola -87.2 30.42|1050 None;1062 None;1074 None
Rajpipla 73.5 21.87|1050 Sultanato de Guzerate;1062 Sultanato de Guzerate;1074 Sultanato de Guzerate
Jaipur 75.79 26.91|1050 Reinos rajputes (Mewar, Marwar, Amber e ;1062 Reinos rajputes (Mewar, Marwar, Amber e ;1074 Reinos rajputes (Mewar, Marwar, Amber e 
Tiruchirappalli 78.7 10.8|1050 Império de Vijayanagara;1062 Império de Vijayanagara;1074 Império de Vijayanagara
Karikal 79.83 10.92|1050 Império de Vijayanagara;1062 Império de Vijayanagara;1074 Império de Vijayanagara
Mysore 76.64 12.3|1050 Império de Vijayanagara;1062 Império de Vijayanagara;1074 Império de Vijayanagara
Bednur 75.03 13.82|1050 Império de Vijayanagara;1062 Império de Vijayanagara;1074 Império de Vijayanagara
Gorkha 84.63 28.0|1050 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1062 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1074 Reinos Chaubisi (Lamjung, Tanahun, Palpa
Chitradurga 76.4 14.23|1050 Império de Vijayanagara;1062 Império de Vijayanagara;1074 Império de Vijayanagara
Montgomery -86.3 32.38|1050 Chefias mississipianas (Coosa e outras);1062 Chefias mississipianas (Coosa e outras);1074 Chefias mississipianas (Coosa e outras)
Mendoza -68.84 -32.89|1050 Puelmapu (mapuches, ranqueles e tehuelch;1062 Puelmapu (mapuches, ranqueles e tehuelch;1074 Puelmapu (mapuches, ranqueles e tehuelch
Akhaltsikhe 42.98 41.64|1050 Atabegado;1062 Atabegado;1074 Atabegado
Burhanpur 76.23 21.31|1050 Sultanato de Kha;1062 Sultanato de Kha;1074 Sultanato de Kha
Luanda 13.24 -8.84|1050 Reino do Congo;1062 Reino do Congo;1074 Reino do Congo
San_Luis_Potosí -100.98 22.15|1050 Grande Chich;1062 Grande Chich;1074 Grande Chich
Aquisgrano_Rheinberg 6.6 51.55|1050 Eleitorado de Col;1062 Eleitorado de Col;1074 Eleitorado de Col
Göttingen 9.93 51.53|1050 Principado de Cal;1062 Principado de Cal;1074 Principado de Cal
Osterode 10.25 51.73|1050 Principado de Gru;1062 Principado de Gru;1074 Principado de Gru
Rheinberg 6.6 51.55|1050 Eleitorado de Colônia;1062 Eleitorado de Colônia;1074 Eleitorado de Colônia
Hetu_Ala 124.87 41.7|1050 Tribos jurchéns;1062 Tribos jurchéns;1074 Tribos jurchéns
Hanôver 9.73 52.37|1050 Principado de Calenberg-Göttingen;1062 Principado de Calenberg-Göttingen;1074 Principado de Calenberg-Göttingen
Bogor 106.8 -6.6|1050 Reino da Sunda (Pajajaran);1062 Reino da Sunda (Pajajaran);1074 Reino da Sunda (Pajajaran)
Olivença -7.1 38.68|1050 Reino de Portugal;1062 Reino de Portugal;1074 Reino de Portugal
Fort-Dauphin 46.98 -25.0|1050 Povos e chefias de Madagascar;1062 Povos e chefias de Madagascar;1074 Povos e chefias de Madagascar
Santa_Fé -105.94 35.69|1050 Pewa;1062 Pewa;1074 Pewa
Québec -71.21 46.81|1050 Caçadores-coletores da floresta subártic;1062 Caçadores-coletores da floresta subártic;1074 Caçadores-coletores da floresta subártic
Kumasi -1.62 6.69|1050 Estados acãs do interior;1062 Estados acãs do interior;1074 Estados acãs do interior
El_Fasher 25.35 13.63|1050 Reino Tunjur (Darfur);1062 Reino Tunjur (Darfur);1074 Reino Tunjur (Darfur)
Abomei 1.99 7.19|1050 Chefias do planalto de Abomé;1062 Chefias do planalto de Abomé;1074 Chefias do planalto de Abomé
Vercelli 8.42 45.32|1050 Ducado de Sab;1062 Ducado de Sab;1074 Ducado de Sab
Donauwörth 10.78 48.72|1050 Cidade Livre de Don;1062 Cidade Livre de Don;1074 Cidade Livre de Don
Asirgarh 76.29 21.47|1050 Sultanato de Kha;1062 Sultanato de Kha;1074 Sultanato de Kha
Agartala 91.28 23.83|1050 Reino de Trip;1062 Reino de Trip;1074 Reino de Trip
Shigatse 88.88 29.27|1050 Tibete;1062 Tibete;1074 Tibete
Tainan 120.2 23.0|1050 Povos indígenas de T/Povos aborígenes;1062 Povos indígenas de T/Povos aborígenes;1074 Povos indígenas de T/Povos aborígenes
Benguela 13.4 -12.58|1050 Povos bantos;1062 Povos bantos;1074 Povos bantos
Arguim -16.45 20.6|1050 Arguim (P;1062 Arguim (P;1074 Arguim (P
Yeniseysk 92.17 58.45|1050 Povos da Sibéria (evenques, iacutos, sam;1062 Povos da Sibéria (evenques, iacutos, sam;1074 Povos da Sibéria (evenques, iacutos, sam
Annapolis_Royal -65.4 44.75|1050 Mi'kma'ki (mi'kmaq);1062 Mi'kma'ki (mi'kmaq);1074 Mi'kma'ki (mi'kmaq)
Port_Royal_Acádia -65.5 44.75|1050 Mi'kma'ki (mi'kmaq);1062 Mi'kma'ki (mi'kmaq);1074 Mi'kma'ki (mi'kmaq)
Port_Royal -65.5 44.75|1050 Mi'kma'ki (mi'kmaq);1062 Mi'kma'ki (mi'kmaq);1074 Mi'kma'ki (mi'kmaq)
Georgetown -58.16 6.81|1050 Povos indígenas;1062 Povos indígenas;1074 Povos indígenas
Fushun 123.92 41.87|1050 Dinastia Ming;1062 Dinastia Ming;1074 Dinastia Ming
Bone 120.25 -4.54|1050 Reino de Bone;1062 Reino de Bone;1074 Reino de Bone
Frankenthal 8.35 49.53|1050 Eleitorado do Pal;1062 Eleitorado do Pal;1074 Eleitorado do Pal
Amberg 11.86 49.44|1050 Eleitorado do Palatinado;1062 Eleitorado do Palatinado;1074 Eleitorado do Palatinado
Mogúncia 8.27 50.0|1050 Eleitorado de Mog;1062 Eleitorado de Mog;1074 Eleitorado de Mog
Würzburg 9.93 49.79|1050 Principado-Bispado de W;1062 Principado-Bispado de W;1074 Principado-Bispado de W
Magdeburgo 11.63 52.13|1050 Arcebispado de Mag;1062 Arcebispado de Mag;1074 Arcebispado de Mag
Wismar 11.46 53.89|1050 Ducado de Meck;1062 Ducado de Meck;1074 Ducado de Meck
Güstrow 12.18 53.8|1050 Ducado de Meck;1062 Ducado de Meck;1074 Ducado de Meck
Bremervörde 9.14 53.48|1050 Príncipe-Arc;1062 Príncipe-Arc;1074 Príncipe-Arc
Aarhus 10.15 56.16|1050 Dinamarca-N;1062 Dinamarca-N;1074 Dinamarca-N
Tsaparang 79.67 31.48|1050 Reino de Guge;1062 Reino de Guge;1074 Reino de Guge
Kaiyuan 124.04 42.54|1050 Dinastia Ming;1062 Dinastia Ming;1074 Dinastia Ming
Jinzhou 121.13 41.1|1050 Dinastia Ming;1062 Dinastia Ming;1074 Dinastia Ming
Keelung 121.74 25.13|1050 Povos indígenas de T/Povos aborígenes;1062 Povos indígenas de T/Povos aborígenes;1074 Povos indígenas de T/Povos aborígenes
Ilha_de_Moçambique 40.72 -15.03|1050 *;1062 *;1074 *
Plymouth_MA -70.67 41.96|1050 Povos algonquinos do litoral (powhatans,;1062 Povos algonquinos do litoral (powhatans,;1074 Povos algonquinos do litoral (powhatans,
Boston -71.06 42.36|1050 Povos algonquinos do litoral (powhatans,;1062 Povos algonquinos do litoral (powhatans,;1074 Povos algonquinos do litoral (powhatans,
Nova_Amsterdã -73.98 40.75|1050 Lenapes;1062 Lenapes;1074 Lenapes
Yakutsk 129.73 62.03|1050 Povos da Sibéria (evenques, iacutos, sam;1062 Povos da Sibéria (evenques, iacutos, sam;1074 Povos da Sibéria (evenques, iacutos, sam
Landau 8.12 49.2|1050 Cidade Livre de Land;1062 Cidade Livre de Land;1074 Cidade Livre de Land
Quilengues 14.08 -14.08|1050 Povos bantos;1062 Povos bantos;1074 Povos bantos
Caconda 15.06 -13.74|1050 Povos bantos;1062 Povos bantos;1074 Povos bantos
Colmar 7.36 48.08|1050 Alsácia (bispado de Estrasburgo, Décapol;1062 Alsácia (bispado de Estrasburgo, Décapol;1074 Alsácia (bispado de Estrasburgo, Décapol
Philippsburg 8.45 49.23|1050 Principado-Bispado de Esp;1062 Principado-Bispado de Esp;1074 Principado-Bispado de Esp
Tobago -60.7 11.23|1050 Tobago (caribes);1062 Tobago (caribes);1074 Tobago (caribes)
Erfurt 11.03 50.98|1050 Cidade de E;1062 Cidade de E;1074 Cidade de E
Mannheim 8.47 49.49|1050 Eleitorado do Palatinado;1062 Eleitorado do Palatinado;1074 Eleitorado do Palatinado
Saarbrücken 7.0 49.24|1050 Condados de Nassau;1062 Condados de Nassau;1074 Condados de Nassau
Nova_York -73.95 40.72|1050 Lenapes;1062 Lenapes;1074 Lenapes
Braunau 13.04 48.26|1050 Ducado da Baviera;1062 Ducado da Baviera;1074 Ducado da Baviera
Montreal_ -73.6 45.5|1050 Caçadores-coletores da floresta subártic;1062 Caçadores-coletores da floresta subártic;1074 Caçadores-coletores da floresta subártic
Frankfurt 8.68 50.11|1050 Cidade Livre;1062 Cidade Livre;1074 Cidade Livre
Urumqi 87.6 43.8|1050 Oirates (dörbetes, torgutes, khoshut e z;1062 Oirates (dörbetes, torgutes, khoshut e z;1074 Oirates (dörbetes, torgutes, khoshut e z
Montreal -73.57 45.5|1050 Caçadores-coletores da floresta subártic;1062 Caçadores-coletores da floresta subártic;1074 Caçadores-coletores da floresta subártic
Pointe-à-Pitre -61.53 16.24|1050 Caribes;1062 Caribes;1074 Caribes
Kinmen 118.37 24.45|1050 Dinastia Ming;1062 Dinastia Ming;1074 Dinastia Ming
Hong_Kong 114.15 22.35|1050 Dinastia Ming;1062 Dinastia Ming;1074 Dinastia Ming
Palembang 104.75 -2.98|1050 Reino de Palembang;1062 Reino de Palembang;1074 Reino de Palembang
Guastalla 10.65 44.92|1050 Condado de Gua;1062 Condado de Gua;1074 Condado de Gua
Halberstadt 11.05 51.9|1050 Principado-Bispado de Halb;1062 Principado-Bispado de Halb;1074 Principado-Bispado de Halb
Dege 98.58 31.81|1050 Kham;1062 Kham;1074 Kham
Guiyang 106.7 26.6|1050 Dinastia Ming;1062 Dinastia Ming;1074 Dinastia Ming
Guilin 110.28 25.28|1050 Dinastia Ming;1062 Dinastia Ming;1074 Dinastia Ming
Zhoushan 122.1 30.05|1050 Dinastia Ming;1062 Dinastia Ming;1074 Dinastia Ming
Xiamen_45 118.1 24.5|1050 Dinastia Ming;1062 Dinastia Ming;1074 Dinastia Ming
Santa_Cruz_45 -64.75 17.73|1050 None;1062 None;1074 None
Xiamen 118.1 24.47|1050 Dinastia Ming;1062 Dinastia Ming;1074 Dinastia Ming
Santa_Cruz -64.75 17.73|1050 None;1062 None;1074 None
Bremen_Stade 9.47 53.6|1050 Príncipe-Arcebispado d;1062 Príncipe-Arcebispado d;1074 Príncipe-Arcebispado d
Nizhnekolymsk 160.9 68.5|1050 Povos da Sibéria (even;1062 Povos da Sibéria (even;1074 Povos da Sibéria (even
Castries -60.99 14.01|1050 Caribes;1062 Caribes;1074 Caribes
Richmond -77.44 37.54|1050 Povos algonquinos do l;1062 Povos algonquinos do l;1074 Povos algonquinos do l
Aberdeen -2.15 57.15|1050 Reino da Esc;1062 Reino da Esc;1074 Reino da Esc
Orange 4.81 44.14|1050 Principado de Or;1062 Principado de Or;1074 Principado de Or
Copenhague_45 12.53 55.67|1050 Dinamarca-N;1062 Dinamarca-N;1074 Dinamarca-N
Trondheim 10.4 63.4|1050 Dinamarca-N;1062 Dinamarca-N;1074 Dinamarca-N
Chita 113.5 52.05|1050 Transba;1062 Transba;1074 Transba
Ha_Tinh 105.88 18.34|1050 Đại Việt (d;1062 Đại Việt (d;1074 Đại Việt (d
Cidade_do_Cabo 18.45 -33.95|1050 Povos cois;1062 Povos cois;1074 Povos cois
Paramaribo -55.2 5.82|1050 Povos da Gui;1062 Povos da Gui;1074 Povos da Gui
Erie_PA -80.08 42.1|1050 Eries;1062 Eries;1074 Eries
Nerchinsk 116.55 51.98|1050 Transbai;1062 Transbai;1074 Transbai
Caiena -52.33 4.92|1050 Povos da Gui;1062 Povos da Gui;1074 Povos da Gui
Saint-Louis -16.5 16.03|1050 Povos e che;1062 Povos e che;1074 Povos e che
Dinant 4.92 50.255|1050 Principado-Bispado de L;1062 Principado-Bispado de L;1074 Principado-Bispado de L
Estrasburgo 7.75 48.58|1050 Cidade Livre;1062 Cidade Livre;1074 Cidade Livre
Zweibrücken 7.36 49.25|1050 Ducado do Pal;1062 Ducado do Pal;1074 Ducado do Pal
Halle 11.97 51.48|1050 Arcebispado;1062 Arcebispado;1074 Arcebispado
Brunsvique 10.52 52.27|1050 Cidade de B;1062 Cidade de B;1074 Cidade de B
Oldenburg 8.21 53.14|1050 Condado de Old;1062 Condado de Old;1074 Condado de Old
Khotyn 26.49 48.51|1050 Principado da Mol;1062 Principado da Mol;1074 Principado da Mol
Hualien 121.55 23.98|1050 Povos indígenas de T;1062 Povos indígenas de T;1074 Povos indígenas de T
Guam 144.79 13.45|1050 Guam (c;1062 Guam (c;1074 Guam (c
Filadélfia -75.17 39.98|1050 Lenapes;1062 Lenapes;1074 Lenapes
Cafayate -65.98 -26.07|1050 Vales;1062 Vales;1074 Vales
Ayawaso -0.28 5.68|1050 Reino de Acra;1062 Reino de Acra;1074 Reino de Acra
Bulawayo 28.58 -20.15|1050 Reino de Butua;1062 Reino de Butua;1074 Reino de Butua
Dubrovnik 18.1 42.65|1050 República de Rag;1062 República de Rag;1074 República de Rag
Iași 27.59 47.16|1050 Principado da Mol;1062 Principado da Mol;1074 Principado da Mol
Abakan 91.4 53.7|1050 Quirguizes;1062 Quirguizes;1074 Quirguizes
Saigon 106.7 10.78|1050 Reino do Camb;1062 Reino do Camb;1074 Reino do Camb
Havana -82.38 23.13|1050 Cuba/Capitania;1062 Cuba/Capitania;1074 Cuba/Capitania
Hotin 26.49 48.51|1050 Principado da Moldávia;1062 Principado da Moldávia;1074 Principado da Moldávia
Petropavlovsk-Kamchatski 158.65 53.02|1050 Itelmenes;1062 Itelmenes;1074 Itelmenes
Bencoolen 102.26 -3.8|1050 Sumatra;1062 Sumatra;1074 Sumatra
Lexington -84.5 38.04|1050 Vale do Ohio;1062 Vale do Ohio;1074 Vale do Ohio
Columbus -83.0 39.96|1050 Vale do Ohio;1062 Vale do Ohio;1074 Vale do Ohio
Barcelonnette 6.65 44.39|1050 Ducado de Sab;1062 Ducado de Sab;1074 Ducado de Sab
Liège 5.57 50.64|1050 Principado-Bispado de Liège;1062 Principado-Bispado de Liège;1074 Principado-Bispado de Liège
Celle 10.08 52.62|1050 Principado de Lun;1062 Principado de Lun;1074 Principado de Lun
Quedlinburg 11.15 51.79|1050 Estados men;1062 Estados men;1074 Estados men
Nordhausen 10.79 51.5|1050 Estados men;1062 Estados men;1074 Estados men
Paramushir 155.8 50.35|1050 Ainus;1062 Ainus;1074 Ainus
Simushir 152.0 47.0|1050 Ainus;1062 Ainus;1074 Ainus
Kunashir 145.9 44.15|1050 Ainus;1062 Ainus;1074 Ainus
Kythira 23.0 36.2|1050 República de Ven;1062 República de Ven;1074 República de Ven
Nassau -77.35 25.06|1050 Bahamas;1062 Bahamas;1074 Bahamas
Ha_Tien 104.49 10.38|1050 Reino do Cam;1062 Reino do Cam;1074 Reino do Cam
Champasak 105.87 14.89|1050 Reino de Lan;1062 Reino de Lan;1074 Reino de Lan
Anadyr 177.0 64.8|1050 Chukotka;1062 Chukotka;1074 Chukotka
Barnaul 83.77 53.35|1050 Altai;1062 Altai;1074 Altai
Iqaluit -68.52 63.75|1050 Inuítes;1062 Inuítes;1074 Inuítes
Kuujjuaq -68.4 58.1|1050 Innus;1062 Innus;1074 Innus
Hanau 8.92 50.13|1050 Condado de Han;1062 Condado de Han;1074 Condado de Han
Craiova 23.8 44.32|1050 Principado da Val;1062 Principado da Val;1074 Principado da Val
Trivandrum 76.94 8.52|1050 Reino de Ven;1062 Reino de Ven;1074 Reino de Ven
Bhawanipatna 83.16 19.91|1050 Reino de Kal;1062 Reino de Kal;1074 Reino de Kal
Vĩnh_Long 105.97 10.25|1050 Reino do Cam;1062 Reino do Cam;1074 Reino do Cam
Cần_Thơ 105.78 10.04|1050 Reino do Cam;1062 Reino do Cam;1074 Reino do Cam
Allada 2.15 6.66|1050 Reino de All;1062 Reino de All;1074 Reino de All
Labé -12.28 11.32|1050 Povos;1062 Povos;1074 Povos
Riad 46.72 24.63|1050 Tribos;1062 Tribos;1074 Tribos
Natchez -91.4 31.56|1050 Natchez;1062 Natchez;1074 Natchez
Vila_Boa_de_Goiás -50.14 -15.93|1050 Povos;1062 Povos;1074 Povos
Nuuk -51.74 64.18|1050 Groenlândia (in;1062 Groenlândia (in;1074 Groenlândia (in
Swellendam 20.44 -34.02|1050 Povos coi;1062 Povos coi;1074 Povos coi
Bakhchysarai 33.86 44.75|1050 Canato da Crim;1062 Canato da Crim;1074 Canato da Crim
Kottayam 76.52 9.59|1050 Principados do c;1062 Principados do c;1074 Principados do c
Ras_al-Khaimah 55.96 25.78|1050 Xeicados;1062 Xeicados;1074 Xeicados
Kyebi -0.55 6.17|1050 Estados ak;1062 Estados ak;1074 Estados ak
Rio_Grande -52.1 -32.03|1050 Povos/Charrua/Minuano;1062 Povos/Charrua/Minuano;1074 Povos/Charrua/Minuano
Nioro -9.59 15.23|1050 Povos/Tribos;1062 Povos/Tribos;1074 Povos/Tribos
Porto_Alegre -51.23 -30.03|1050 Povos;1062 Povos;1074 Povos
Syracuse -76.15 43.05|1050 Confederação Haud;1062 Confederação Haud;1074 Confederação Haud
Echota -84.2 35.5|1050 Nação Cher;1062 Nação Cher;1074 Nação Cher
Victoria_SC 55.45 -4.62|1050 */-;1062 */-;1074 */-
Port_Stanley -59.79 -51.52|1050 */-/Ilhas Mal;1062 */-/Ilhas Mal;1074 */-/Ilhas Mal
Roma 12.48 41.89|1050 Estados Papais;1062 Estados Papais;1074 Estados Papais
Salzburgo 13.04 47.8|1050 Principado-Arce;1062 Principado-Arce;1074 Principado-Arce
Nuremberg 11.08 49.45|1050 Cidade Livre Imperial de Nur;1062 Cidade Livre Imperial de Nur;1074 Cidade Livre Imperial de Nur
Hamburgo 10.0 53.55|1050 Cidade Livre;1062 Cidade Livre;1074 Cidade Livre
Melitopol 35.37 46.85|1050 Canato da Cri;1062 Canato da Cri;1074 Canato da Cri
Leh 77.58 34.16|1050 Reino de Lad;1062 Reino de Lad;1074 Reino de Lad
Bhuj 69.67 23.25|1050 Reino de Kut;1062 Reino de Kut;1074 Reino de Kut
Ranchi 85.33 23.36|1050 Chefias;1062 Chefias;1074 Chefias
Jabalpur 79.95 23.17|1050 Reino de Gar;1062 Reino de Gar;1074 Reino de Gar
Jagdalpur 82.02 19.08|1050 Reino de Bas;1062 Reino de Bas;1074 Reino de Bas
Jumla 82.18 29.27|1050 Reinos Bai;1062 Reinos Bai;1074 Reinos Bai
Almora 79.66 29.6|1050 Reino de Kum;1062 Reino de Kum;1074 Reino de Kum
Imphal 93.94 24.81|1050 Reino de Man;1062 Reino de Man;1074 Reino de Man
Bangcoc 100.5 13.75|1050 Reino de Ayu;1062 Reino de Ayu;1074 Reino de Ayu
Patani 101.27 6.87|1050 Reino de Ayu/Sultanato de Pat;1062 Reino de Ayu/Sultanato de Pat;1074 Reino de Ayu/Sultanato de Pat
Phnom_Penh 104.92 11.56|1050 Reino do Cam;1062 Reino do Cam;1074 Reino do Cam
Penang 100.33 5.41|1050 Kedah;1062 Kedah;1074 Kedah
Banyuwangi 114.37 -8.22|1050 Reino de Bla;1062 Reino de Bla;1074 Reino de Bla
Naha 127.68 26.21|1050 Reino de Ry/Reino das Ry/Ryukyu;1062 Reino de Ry/Reino das Ry/Ryukyu;1074 Reino de Ry/Reino das Ry/Ryukyu
Murzuq 13.92 25.92|1050 Fezzan;1062 Fezzan;1074 Fezzan
Kilwa 39.51 -8.96|1050 Sultanato de Kil;1062 Sultanato de Kil;1074 Sultanato de Kil
Oió 3.93 7.85|1050 Império de Oió;1062 Império de Oió;1074 Império de Oió
Kano 8.52 12.0|1050 Estados hau;1062 Estados hau;1074 Estados hau
Graaff-Reinet 24.53 -32.25|1050 Povos/Khoi/San;1062 Povos/Khoi/San;1074 Povos/Khoi/San
Chattanooga -85.31 35.05|1050 Reserva/Nação Che;1062 Reserva/Nação Che;1074 Reserva/Nação Che
San_Francisco -122.42 37.77|1050 */-;1062 */-;1074 */-
San_Diego -117.16 32.72|1050 */-;1062 */-;1074 */-
Kingston -76.79 17.97|1050 Jamaica/Índias Ocid;1062 Jamaica/Índias Ocid;1074 Jamaica/Índias Ocid
Sydney 151.21 -33.87|1050 Povos;1062 Povos;1074 Povos
Alice_Springs 133.88 -23.7|1050 Arrernte;1062 Arrernte;1074 Arrernte
Auckland 174.76 -36.85|1050 Nova Zel;1062 Nova Zel;1074 Nova Zel
Honolulu -157.86 21.31|1050 Reino/Reinos/Ilhas Hav;1062 Reino/Reinos/Ilhas Hav;1074 Reino/Reinos/Ilhas Hav
Papeete -149.57 -17.54|1050 Taiti/Reino/Povos;1062 Taiti/Reino/Povos;1074 Taiti/Reino/Povos'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in re.split(r';(?! )',r):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q in('-','*None') if x in('*','-') else q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
