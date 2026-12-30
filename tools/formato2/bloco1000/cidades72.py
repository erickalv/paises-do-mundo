"""Prova do bloco 1000-1024: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades72.py [b72-formas.json]"""
import json,re,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b72-formas.json')); S=[s for s in S if s['y0']<=1885]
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
T='''Paris 2.35 48.86|1000 Reino da Fra;1024 Reino da Fra
Rouen 1.1 49.44|1000 Ducado da Normandia (Ricardo II);1024 Ducado da Normandia (Ricardo II)
Le_Mans .2 48.0|1014 Condado do Maine (Hugo;1015 Condado do Maine (Her
Angers -.55 47.47|1000 Condado de Anjou (Fulco III;1024 Condado de Anjou (Fulco III
Poitiers .34 46.58|1000 Ducado da Aquitânia (Guilherme V);1024 Ducado da Aquitânia (Guilherme V)
Bordeaux -.58 44.84|1008 Ducado da Gasconha (Ber;1009 Ducado da Gasconha (San
Bruges 3.22 51.21|1000 Condado de Flandres (Balduíno IV);1024 Condado de Flandres (Balduíno IV)
Rennes -1.68 48.11|1007 Ducado da Bretanha (God;1008 Ducado da Bretanha (Ala
Dijon 5.04 47.32|1001 Ducado da Borgonha (Hen;1002 Ducado da Borgonha (dis;1005 Ducado da Borgonha (rei;1015 Ducado da Borgonha (rei;1016 Ducado da Borgonha (Hen
Besançon 6.02 47.24|1000 Franco-Condado (Otã;1024 Franco-Condado (Otã
Aix 5.45 43.53|1018 Condado da Provença (Gui;1019 Condado da Provença (Ful
Lausanne 6.63 46.52|1000 Reino da Borgonha (Rod;1010 Reino da Borgonha (Rod;1011 Principado-Bispado de Lau
Londres -.12 51.5|1012 Reino da Inglaterra (Ete;1013 Reino da Inglaterra (Sue;1014 Reino da Inglaterra (Ete;1016 Reino da Inglaterra (Can
York -1.08 53.96|1012 Reino da Inglaterra (Ete;1013 Reino da Inglaterra (Sue
Edimburgo -3.19 55.95|1000 Reino da Esc;1024 Reino da Esc
Kelso -2.43 55.6|1017 Reino da Ing;1018 Reino da Esc
Glasgow -4.25 55.86|1017 Reino de Str;1018 Reino da Esc
Dublin -6.3 53.35|1000 Reino de Dub;1024 Reino de Dub
Caernarfon -4.27 53.14|1004 Gwynedd (Cyn;1005 Gwynedd (Aed;1018 Gwynedd, Pow;1023 Gwynedd e Powys (Iago
Carmarthen -4.31 51.86|1017 Deheubarth e Powys (her;1018 Gwynedd, Pow;1023 Deheubarth e Powys (Rhy
Oslo 10.75 59.91|1015 Noruega (jar;1016 Reino da Nor
Roskilde 12.08 55.64|1000 Reino da Din;1024 Reino da Din
Munique 11.58 48.14|1001 Ducado da Baviera (Henrique IV;1002 Ducado da Baviera (rei;1004 Ducado da Baviera (Henrique V);1008 Ducado da Baviera (Henrique V);1009 Ducado da Baviera (rei;1017 Ducado da Baviera (Henrique V)
Viena 16.37 48.21|1024 Marca da Áustria (Ada
Meissen 13.47 51.16|1001 Marca de Meissen (Eca;1002 Marca de Meissen (Gun;1009 Marca de Meissen (Her
Bautzen 14.42 51.18|1001 Marca de Meissen;1002 Polônia (Bol;1007 Polônia (Bol;1024 Polônia (Bol
Schwerin 11.41 53.63|1017 Obotritas (Mst;1018 Obotritas (Udo
Praga 14.42 50.09|1002 Ducado da Boê;1003 Boêmia (ocu;1004 Ducado da Boê
Brno 16.61 49.2|1002 Ducado da Boê;1003 Polônia (Bol;1018 Polônia (Bol;1019 Ducado da Boê
Cracóvia 19.94 50.06|1000 Polônia (Bol;1024 Polônia (Bol
Kołobrzeg 15.58 54.18|1004 Polônia (Bol
Przemyśl 22.77 49.78|1017 Rus de Kiev (Yar;1018 Polônia (Bol
Budapeste 19.05 47.5|1000 Reino da Hun;1024 Reino da Hun
Alba_Iulia 23.58 46.07|1002 Transilvânia;1003 Reino da Hun
Kiev 30.52 50.45|1014 Rus de Kiev (Vla;1015 Rus de Kiev (Svi;1016 Rus de Kiev (Yar;1018 Rus de Kiev (Svi;1019 Rus de Kiev (Yar
Novgorod 31.28 58.52|1014 Rus de Kiev (Vla;1015 Novgorod;1018 Novgorod;1019 Rus de Kiev (Yar
Chernihiv 31.29 51.49|1023 Rus de Kiev (Yar;1024 Principado de Chernigov (Mst
Taman 36.72 45.28|1014 Rus de Kiev (Vla;1015 Tmutarakan;1024 Principado de Chernigov (Mst
Polotsk 28.79 55.49|1000 Principado de Pol;1024 Principado de Pol
Ohrid 20.8 41.11|1013 Império Búlgaro (Sam;1014 Império Búlgaro (Gav;1015 Império Búlgaro (Iva;1017 Império Búlgaro (Iva;1018 Império Biz
Sófia 23.32 42.7|1013 Império Búlgaro (Sam;1018 Império Biz
Skopje 21.43 42.0|1003 Império Búlgaro (Sam;1004 Império Biz
Vidin 22.88 43.99|1002 Império Búlgaro (Sam;1003 Império Biz
Atenas 23.73 37.98|1000 Império Biz;1024 Império Biz
Shkodër 19.51 42.07|1015 Dóclea (Jov
Nin 15.18 44.24|1000 Reino da Croácia (Kre;1024 Reino da Croácia (Kre
Zadar 15.23 44.12|1000 Cidades da Dal;1018 Cidades da Dal
Palermo 13.36 38.12|1000 Emirado da Sic;1024 Emirado da Sic
Bari 16.87 41.12|1008 Império Biz;1009 Bari;1010 Bari;1011 Império Biz
Salerno 14.77 40.68|1000 Principado de Salerno (Guaimar III);1024 Principado de Salerno (Guaimar III)
Cápua 14.21 41.11|1006 Principado de Cápua (Landolfo VII);1007 Principado de Cápua (Pandolfo II);1016 Principado de Cápua (Pandolfo IV);1022 Principado de Cápua (Pandolfo V)
Florença 11.25 43.77|1000 Marca da Toscana (Hugo;1001 Marca da Toscana (Bon;1012 Marca da Toscana (sem;1014 Marca da Toscana (Rai
Mântua 10.79 45.16|1011 Terras dos Canossa (Ted;1012 Terras dos Canossa (Bon
Pavia 9.16 45.19|1001 Sacro;1002 Reino da Itália (Ard;1003 Reino da Itália (Ard;1004 Sacro
Leão -5.57 42.6|1000 Reino de Leão (Afo;1024 Reino de Leão (Afo
Burgos -3.7 42.34|1016 Condado de Castela (San;1017 Condado de Castela (Gar
Pamplona -1.64 42.81|1003 Reino de Pamplona (Gar;1004 Reino de Pamplona (San
Barcelona 2.17 41.39|1000 Condado de Bar;1024 Condado de Bar
Córdova -4.78 37.88|1000 Califado de Cór;1024 Califado de Cór
Saragoça -.88 41.65|1012 Califado de Cór;1013 Taifa de Sar
Granada -3.6 37.18|1012 Califado de Cór;1013 Taifa de Gra
Toledo -4.02 39.86|1017 Califado de Cór;1018 Taifa de Tol
Sevilha -5.98 37.39|1022 Califado de Cór;1023 Taifa de Sev
Badajoz -6.97 38.88|1012 Califado de Cór;1013 Taifa de Bad
Lisboa -9.14 38.72|1000 Califado de Cór
Ceuta -5.31 35.89|1000 Califado de Cór
Cairuão 10.1 35.68|1000 Reino Zir;1024 Reino Zir
Argel 3.06 36.75|1013 Reino Zir;1014 Reino Ham
Cairo 31.24 30.05|1000 Califado Fat;1024 Califado Fat
Damasco 36.3 33.51|1000 Califado Fat;1024 Califado Fat
Alepo 37.16 36.2|1007 Alepo (Lu;1008 Alepo (Man;1016 Alepo (fat;1024 Alepo (fat
Antioquia 36.16 36.2|1000 Império Biz;1024 Império Biz
Ani 43.57 40.51|1000 Reino da Armênia;1024 Reino da Armênia
Van 43.38 38.5|1020 Reino de Vas;1021 Império Biz
Kutaisi 42.7 42.25|1007 Reino da Abe;1008 Reino da Geó;1024 Reino da Geó
Tbilisi 44.8 41.7|1000 Emirado de Tbi;1024 Emirado de Tbi
Bagdá 44.37 33.31|1011 Emirado Búyida (Bah;1012 Emirado Búyida (Sul;1021 Emirado Búyida do I
Shiraz 52.53 29.61|1011 Emirado Búyida (Bah;1012 Emirado Búyida (Sul;1021 Fars e Cuzistão (búyida Sul;1024 Fars e Cuzistão (búyida Abu
Kerman 57.08 30.28|1011 Emirado Búyida (Bah;1012 Kerman (bú
Ray 51.43 35.6|1000 Ray (bú;1024 Ray (bú
Hamadan 48.52 34.8|1022 Hamadan (bú;1024 Isfahan e Ham
Isfahan 51.67 32.65|1007 Ray (bú;1008 Isfahan e Ham
Zaranj 61.86 30.96|1001 Sistão (saf;1002 Império Gaz
Urgench 59.15 42.33|1016 Corásmia (Mam;1017 Corásmia (Alt
Samarcanda 66.97 39.65|1019 Canato Car;1020 Transoxiana (Ali
Kashgar 75.99 39.47|1000 Canato Car;1024 Canato Car
Khotan 79.92 37.11|1005 Reino de Kho;1006 Canato Car
Ghazni 68.42 33.55|1000 Império Gaz;1024 Império Gaz
Peshawar 71.52 34.01|1000 Reino Xahi;1001 Império Gaz
Lahore 74.34 31.56|1020 Reino Xahi;1021 Império Gaz
Multan 71.47 30.2|1009 Emirado de Mul;1010 Império Gaz
Srinagar 74.8 34.08|1000 Reino da Cax;1024 Reino da Cax
Thanjavur 79.13 10.79|1000 Império Cho;1024 Império Cho
Anuradhapura 80.4 8.33|1000 Império Cho;1024 Império Cho
Rajahmundry 81.78 17.0|1010 Vengi (Sha;1011 Vengi (Vim;1018 Vengi (Raj
Angkor 103.87 13.41|1000 Império Khm;1024 Império Khm
Hanói 105.85 21.03|1008 Đại Việt (dinastia Lê;1009 Đại Việt (dinastia Lý
Surabaya 112.6 -7.35|1015 Java (Reino de Med;1016 Java (rei;1018 Java (rei;1019 Reino de Kahu
Kaifeng 114.35 34.8|1000 Dinastia Song;1024 Dinastia Song
Yulin 109.73 38.29|1003 Tangutes de Dingnan (Li J;1004 Tangutes de Dingnan (Li D
Lingwu 106.33 38.1|1000 Dinastia Song;1002 Tangutes
Pequim 116.4 39.9|1000 Dinastia Liao;1024 Dinastia Liao
Zabid 43.32 14.2|1017 Zabid (ziy;1018 Zabid (reg;1022 Zabid (naj
Konya 32.48 37.87|1000 Império Biz;1012 Império Biz;1024 Império Biz
Mansura 68.78 25.88|1000 Mansura;1012 Mansura;1024 Mansura
Kannauj 79.92 27.06|1000 Reino Gur;1012 Reino Gur;1024 Reino Gur
Kalyani 77.0 17.87|1000 Império Chaluk;1012 Império Chaluk;1024 Império Chaluk
Pagan 94.86 21.17|1000 Reino de Pag;1012 Reino de Pag;1024 Reino de Pag
Trapani 12.51 38.02|1000 Trapani e Maz;1012 Trapani e Maz;1024 Trapani e Maz
Fez -5.0 34.04|1000 Fez;1012 Fez;1024 Fez
Mahdia 11.03 35.5|1000 Reino Zir;1012 Reino Zir;1024 Reino Zir
Tabriz 46.3 38.08|1000 Azerbaijão (rau;1012 Azerbaijão (rau;1024 Azerbaijão (rau
Polonnaruwa 81.0 7.94|1000 Império Cho;1012 Império Cho;1024 Império Cho
Elgin -3.32 57.62|1000 Moray;1012 Moray;1024 Moray
Arkona 13.4 54.55|1000 Rügen;1012 Rügen;1024 Rügen
Gdańsk 18.65 54.35|1000 Pomerélia;1012 Pomerélia;1024 Pomerélia
Nápoles 14.25 40.85|1000 Ducado de Náp;1012 Ducado de Náp;1024 Ducado de Náp
Denia .11 38.84|1000 Taifa de Denia;1012 Taifa de Denia;1024 Taifa de Denia
Palma 2.75 39.62|1000 Taifa de Den;1012 Taifa de Den;1024 Taifa de Den
Split 16.44 43.51|1000 Cidades da Dal;1012 Cidades da Dal;1024 Cidades da Dal
Trebizonda 39.72 41.0|1000 Império Biz;1012 Império Biz;1024 Império Biz
Telavi 45.47 41.92|1000 Reino da Caq;1012 Reino da Caq;1024 Reino da Caq
Ascalão 34.57 31.67|1000 Califado Fat;1012 Califado Fat;1024 Califado Fat
Patna 85.14 25.59|1000 Império Pala;1012 Império Pala;1024 Império Pala
Cuttack 85.88 20.46|1000 Utkala;1012 Utkala;1024 Utkala
Vijayawada 80.63 16.51|1000 Império Cho;1012 Império Cho;1024 Império Cho
Sfax 10.76 34.74|1000 Sfax;1012 Sfax;1024 Sfax
Koumbi_Saleh -7.97 15.77|1000 Império de Gana;1012 Império de Gana;1024 Império de Gana
Wigtown -4.6 54.88|1000 Galloway;1012 Galloway;1024 Galloway
Galway -8.9 53.3|1000 Reinos ga;1012 Reinos ga;1024 Reinos ga
Brandemburgo 12.55 52.41|1000 Hevélios;1012 Hevélios;1024 Hevélios
Szczecin 14.55 53.43|1000 Pomerânios;1012 Pomerânios;1024 Pomerânios
Veneza 12.33 45.44|1000 República de Ven;1012 República de Ven;1024 República de Ven
Pristina 21.16 42.66|1000 Império Biz;1012 Império Biz;1024 Império Biz
Harput 39.25 38.71|1000 Harput;1012 Harput;1024 Harput
Délhi 77.21 28.65|1000 Tomaras;1012 Tomaras;1024 Tomaras
Ujjain 75.78 23.18|1000 Reino Par;1012 Reino Par;1024 Reino Par
Daca 90.41 23.71|1000 Vanga;1012 Vanga;1024 Vanga
Kochi 76.3 9.97|1000 Reino Che;1012 Reino Che;1024 Reino Che
Surabaia 112.73 -7.25|1000 Reino de Jan;1012 Reino de Jan;1024 Reino de Jan
Taizz 44.02 13.58|1000 Reino Sul;1012 Reino Sul;1024 Reino Sul
Lalibela 39.04 12.03|1000 Reino da Eti;1012 Reino da Eti;1024 Reino da Eti
Banias 35.69 33.25|1000 Emirado de Dam;1012 Emirado de Dam;1024 Emirado de Dam
Taiyuan 112.55 37.87|1000 Dinastia Song;1012 Dinastia Song;1024 Dinastia Song
Hangzhou 120.16 30.25|1000 Dinastia Song;1012 Dinastia Song;1024 Dinastia Song
Gisors 1.78 49.28|1000 Normandia;1012 Normandia;1024 Normandia
Nicósia 33.36 35.17|1000 Império Biz;1012 Império Biz;1024 Império Biz
Tripuri 79.84 23.13|1000 Kalachuris de Tri;1012 Kalachuris de Tri;1024 Kalachuris de Tri
Hiraizumi 141.11 38.99|1000 Fujiwara;1012 Fujiwara;1024 Fujiwara
Divriği 38.12 39.37|1000 Mengujek;1012 Mengujek;1024 Mengujek
Évreux 1.15 49.02|1000 Império Ang;1012 Império Ang;1024 Império Ang
Copenhague 12.57 55.68|1000 Reino da Din;1012 Reino da Din;1024 Reino da Din
Vitória -2.67 42.85|1000 Reino de Navarra;1012 Reino de Navarra;1024 Reino de Navarra
Córdoba -4.78 37.89|1000 Califado Alm;1012 Califado Alm;1024 Califado Alm
Riga 24.11 56.95|1000 Livônios;1012 Livônios;1024 Livônios
Vilnius 25.28 54.69|1000 Lituânia (duq;1012 Lituânia (duq;1024 Lituânia (duq
Vladimir 40.41 56.13|1000 Grão-Principado de Mos;1012 Grão-Principado de Mos;1024 Grão-Principado de Mos
Bolgar 49.05 54.97|1000 Bulgária do Vol;1012 Bulgária do Vol;1024 Bulgária do Vol
Varna 27.91 43.21|1000 Império Biz;1012 Império Biz;1024 Império Biz
Plovdiv 24.75 42.15|1000 Império Biz;1012 Império Biz;1024 Império Biz
Tessalônica 22.94 40.64|1000 Império Biz;1012 Império Biz;1024 Império Biz
Constantinopla 28.95 41.01|1000 Império Biz;1012 Império Biz;1024 Império Biz
Patan 72.13 23.85|1000 Reino Sol;1012 Reino Sol;1024 Reino Sol
Halebidu 76.0 13.21|1000 Reino Hoy;1012 Reino Hoy;1024 Reino Hoy
Gaur 88.13 24.87|1000 Reino dos Sen;1012 Reino dos Sen;1024 Reino dos Sen
Dali 100.16 25.7|1000 Reino de Dali;1012 Reino de Dali;1024 Reino de Dali
Verona 10.99 45.44|1000 Comuna de Verona;1012 Comuna de Verona;1024 Comuna de Verona
Kuressaare 22.49 58.25|1000 Saaremaa;1012 Saaremaa;1024 Saaremaa
Sarai 47.5 47.2|1000 Cumânia;1012 Cumânia;1024 Cumânia
Kaesong 126.55 37.97|1000 Reino de Gor;1012 Reino de Gor;1024 Reino de Gor
Trípoli 13.19 32.88|1000 Ifríquia;1012 Ifríquia;1024 Ifríquia
Faro -7.93 37.02|1000 Califado Alm;1012 Califado Alm;1024 Califado Alm
Kaliningrad 20.51 54.71|1000 Sambianos;1012 Sambianos;1024 Sambianos
Pyongyang 125.75 39.02|1000 Reino de Gor;1012 Reino de Gor;1024 Reino de Gor
Estocolmo 18.07 59.33|1000 Reino da Sué;1012 Reino da Sué;1024 Reino da Sué
Klagenfurt 14.31 46.62|1000 Caríntia e Car;1012 Caríntia e Car;1024 Caríntia e Car
Salônica 22.94 40.64|1000 Império de Nic;1012 Império de Nic;1024 Império de Nic
Ioannina 20.85 39.66|1000 Despotado do Épi;1012 Despotado do Épi;1024 Despotado do Épi
Tunes 10.17 36.8|1000 Reino Haf;1012 Reino Haf;1024 Reino Haf
Seul 126.98 37.57|1000 Goryeo;1012 Goryeo;1024 Goryeo
Dambadeniya 80.15 7.37|1000 Reino de Dam;1012 Reino de Dam;1024 Reino de Dam
Bagan 94.87 21.17|1000 Reino de Pag;1012 Reino de Pag;1024 Reino de Pag
Innsbruck 11.4 47.27|1000 Tirol (Mei;1012 Tirol (Mei;1024 Tirol (Mei
Fuzhou 119.3 26.08|1000 Dinastia Song;1012 Dinastia Song;1024 Dinastia Song
Warangal 79.6 17.97|1000 Reino Kak;1012 Reino Kak;1024 Reino Kak
Daulatabad 75.21 19.94|1000 Reino Yad;1012 Reino Yad;1024 Reino Yad
Trenčín 18.04 48.89|1000 Reino da Hun;1012 Reino da Hun;1024 Reino da Hun
Oristano 8.6 39.9|1000 Juizado de Arb;1012 Juizado de Arb;1024 Juizado de Arb
Calais 1.86 50.95|1000 Reino da Fra;1012 Reino da Fra;1024 Reino da Fra
Abbeville 1.83 50.1|1000 Ponthieu;1012 Ponthieu;1024 Ponthieu
Perpignan 2.9 42.7|1000 Reino de Maiorca;1012 Reino de Maiorca;1024 Reino de Maiorca
Mostar 17.81 43.34|1000 Reino da Sér;1012 Reino da Sér;1024 Reino da Sér
Bursa 29.06 40.18|1000 Império Biz;1012 Império Biz;1024 Império Biz
Lausana_Moudon 6.8 46.67|1000 Baronia de Vaud;1012 Baronia de Vaud;1024 Baronia de Vaud
Bruxelas 4.35 50.85|1000 Ducado de Brabante (Jo;1012 Ducado de Brabante (Jo;1024 Ducado de Brabante (Jo
Świdnica 16.49 50.84|1000 Ducado de Świd;1012 Ducado de Świd;1024 Ducado de Świd
Freiburg 7.85 48.0|1000 Condado de Fre;1012 Condado de Fre;1024 Condado de Fre
Zurique 8.65 47.4|1000 Cidade Livre;1012 Cidade Livre;1024 Cidade Livre
Lüneburg 10.41 53.25|1000 Principado de Lün;1012 Principado de Lün;1024 Principado de Lün
Arnsberg 8.08 51.4|1000 Condado de Arn;1012 Condado de Arn;1024 Condado de Arn
Bergen 5.33 60.39|1000 Reino da Noruega (Mag;1012 Reino da Noruega (Mag;1024 Reino da Noruega (Mag
Visby 18.3 57.63|1000 Reino da Suécia;1012 Reino da Suécia;1024 Reino da Suécia
Gênova 8.93 44.41|1000 República de Gên;1012 República de Gên;1024 República de Gên
Forlì 12.04 44.22|1000 Forlì;1012 Forlì;1024 Forlì
Viterbo 12.11 42.42|1000 Viterbo e;1012 Viterbo e;1024 Viterbo e
Volterra 10.86 43.4|1000 Comuna de Vol;1012 Comuna de Vol;1024 Comuna de Vol
Trieste 13.77 45.65|1000 Comuna de Tri;1012 Comuna de Tri;1024 Comuna de Tri
Belgrado_Kragujevac 20.92 44.01|1000 Império Sér;1012 Império Sér;1024 Império Sér
Vlorë 19.49 40.47|1000 Império Sér;1012 Império Sér;1024 Império Sér
Edirne 26.55 41.68|1000 Império Biz;1012 Império Biz;1024 Império Biz
Bucareste 26.1 44.43|1000 Principado da Val;1012 Principado da Val;1024 Principado da Val
Suceava 26.25 47.65|1000 Moldávia (mar;1012 Moldávia (mar;1024 Moldávia (mar
Briansk 34.36 53.24|1000 Principado de Bri;1012 Principado de Bri;1024 Principado de Bri
Moscou 37.62 55.75|1000 Grão-Principado de Mos;1012 Grão-Principado de Mos;1024 Grão-Principado de Mos
Azov 39.42 47.11|1000 Horda de Ouro;1012 Horda de Ouro;1024 Horda de Ouro
Sis_Kozan 35.81 37.45|1000 Reino Armênio;1012 Reino Armênio;1024 Reino Armênio
Gorgan 54.43 36.84|1000 Khorasan;1012 Khorasan;1024 Khorasan
Sonargaon_Daca 90.4 23.75|1000 Bengala ori;1012 Bengala ori;1024 Bengala ori
Pandua_Gaur 88.13 24.95|1000 Bengala oci;1012 Bengala oci;1024 Bengala oci
Kanchipuram 79.7 12.83|1000 Tondaim;1012 Tondaim;1024 Tondaim
Thatta 67.92 24.75|1000 Sind (din;1012 Sind (din;1024 Sind (din
Ayutthaya_Suphan 100.12 14.47|1000 Reino de Sup;1012 Reino de Sup;1024 Reino de Sup
Lopburi 100.65 14.8|1000 Reino de Lav;1012 Reino de Lav;1024 Reino de Lav
Pinya_Ava 96.0 21.75|1000 Reino de Pin;1012 Reino de Pin;1024 Reino de Pin
Monywa 95.14 22.11|1000 Reino de Sag;1012 Reino de Sag;1024 Reino de Sag
Lhasa 91.1 29.65|1000 Tibete (Sak;1012 Tibete (Sak;1024 Tibete (Sak
Hamhung 127.54 39.92|1000 Império Yuan;1012 Império Yuan;1024 Império Yuan
Dongola 30.48 19.17|1000 Makúria;1012 Makúria;1024 Makúria
Timbuctu -3.0 16.77|1000 Império do Mali;1012 Império do Mali;1024 Império do Mali
Tenochtitlan -99.13 19.43|1000 *;1012 *;1024 *
Kunming 102.71 25.04|1000 Império Yuan;1012 Império Yuan;1024 Império Yuan
Brest -4.49 48.39|1000 Brest (Ing;1012 Brest (Ing;1024 Brest (Ing
Besançon_Dole 5.49 47.1|1000 Artois e;1012 Artois e;1024 Artois e
Arnhem 5.91 51.98|1000 Ducado de Gueldres;1012 Ducado de Gueldres;1024 Ducado de Gueldres
Jülich 6.36 50.92|1000 Ducado de Jül;1012 Ducado de Jül;1024 Ducado de Jül
Erfurt_Gota 10.71 50.95|1000 Turíngia e;1012 Turíngia e;1024 Turíngia e
Malmö 13.0 55.6|1000 Castelos;1012 Castelos;1024 Castelos
Lochmaben -3.44 55.13|1000 Reino da Ing;1012 Reino da Ing;1024 Reino da Ing
Belluno 12.21 46.14|1000 Terras dos Hab;1012 Terras dos Hab;1024 Terras dos Hab
Pisa 10.4 43.72|1000 República de Pisa;1012 República de Pisa;1024 República de Pisa
Siena 11.33 43.32|1000 República de Siena;1012 República de Siena;1024 República de Siena
Perugia 12.39 43.11|1000 Comuna de Per;1012 Comuna de Per;1024 Comuna de Per
Corte 9.15 42.31|1000 Córsega;1012 Córsega;1024 Córsega
Nice 7.27 43.7|1000 Condado da Prov;1012 Condado da Prov;1024 Condado da Prov
Prilep 21.55 41.35|1000 Reino de Pri;1012 Reino de Pri;1024 Reino de Pri
Kruševac 21.33 43.58|1000 Principado da Sérvia (Laz;1012 Principado da Sérvia (Laz;1024 Principado da Sérvia (Laz
Corfu 19.88 39.6|1000 Reino de Nápoles;1012 Reino de Nápoles;1024 Reino de Nápoles
Nizhny_Novgorod 44.0 56.32|1000 Principado de Niz;1012 Principado de Niz;1024 Principado de Niz
Astracã_Sarai 47.0 47.2|1000 Horda;1012 Horda;1024 Horda
Sabzevar 57.68 36.21|1000 Sarbad;1012 Sarbad;1024 Sarbad
Goa 73.9 15.4|1000 Sultanato Bah;1012 Sultanato Bah;1024 Sultanato Bah
Yoshino 135.86 34.36|1000 Corte do Sul;1012 Corte do Sul;1024 Corte do Sul
Singapura 103.85 1.29|1000 Reino de Sin;1012 Reino de Sin;1024 Reino de Sin
Orléans 1.9 47.9|1000 Reino da Fra;1012 Reino da Fra;1024 Reino da Fra
Haia 4.31 52.08|1000 Holanda, Zelândia e Hainaut (W;1012 Holanda, Zelândia e Hainaut (W;1024 Holanda, Zelândia e Hainaut (W
Harlech -4.11 52.86|1000 Reino da Ing;1012 Reino da Ing;1024 Reino da Ing
Wittenberg 12.65 51.87|1000 Eleitorado da Sax;1012 Eleitorado da Sax;1024 Eleitorado da Sax
Dresden 13.74 51.05|1000 Margraviato de Mei;1012 Margraviato de Mei;1024 Margraviato de Mei
Kaunas 23.9 54.9|1000 Grão-Ducado da Lit;1012 Grão-Ducado da Lit;1024 Grão-Ducado da Lit
Udine 13.24 46.06|1000 Patriarcado de Aqu;1012 Patriarcado de Aqu;1024 Patriarcado de Aqu
Malaca 102.25 2.2|1000 Chefias mal;1012 Chefias mal;1024 Chefias mal
Texcoco -98.88 19.51|1000 Acolhuacan;1012 Acolhuacan;1024 Acolhuacan
Sassari 8.56 40.73|1000 Julgado;1012 Julgado;1024 Julgado
Alghero 8.32 40.56|1000 Coroa de Ara;1012 Coroa de Ara;1024 Coroa de Ara
Reims 4.03 49.25|1000 França (Hen;1012 França (Hen;1024 França (Hen
Ingolstadt 11.42 48.76|1000 Ducado da Baviera-Ing;1012 Ducado da Baviera-Ing;1024 Ducado da Baviera-Ing
Ravena 12.2 44.42|1000 Senhorio de Rav;1012 Senhorio de Rav;1024 Senhorio de Rav
İzmir 27.14 38.42|1000 Beilhique de Ayd;1012 Beilhique de Ayd;1024 Beilhique de Ayd
Cazã 49.1 55.79|1000 Horda de;1012 Horda de;1024 Horda de
Baçorá 47.8 30.48|1000 Jalaíridas;1012 Jalaíridas;1024 Jalaíridas
Jaffna 80.02 9.67|1000 Reino de Jaf;1012 Reino de Jaf;1024 Reino de Jaf
Mayapan -89.46 20.63|1000 Liga de May;1012 Liga de May;1024 Liga de May
Cusco -71.97 -13.52|1000 Reino de Cus;1012 Reino de Cus;1024 Reino de Cus
Calcídia 23.6 38.46|1000 República de Ven;1012 República de Ven;1024 República de Ven
Mitilene 26.55 39.1|1000 Senhorio de Les;1012 Senhorio de Les;1024 Senhorio de Les
Sinope 35.08 41.97|1000 Beilhique de Can;1012 Beilhique de Can;1024 Beilhique de Can
Alanya 32.0 36.55|1000 Beilhique de Ala;1012 Beilhique de Ala;1024 Beilhique de Ala
Jajce 17.27 44.34|1000 Reino da Bós;1012 Reino da Bós;1024 Reino da Bós
Caffa 35.38 45.03|1000 Gazária;1012 Gazária;1024 Gazária
Mangup 33.81 44.6|1000 Principado de The;1012 Principado de The;1024 Principado de The
Kilia 29.26 45.45|1000 Principado da Val;1012 Principado da Val;1024 Principado da Val
Yaroslavl 39.89 57.63|1000 Principado de Yar;1012 Principado de Yar;1024 Principado de Yar
Rostov 39.41 57.19|1000 Principado de Ros;1012 Principado de Ros;1024 Principado de Ros
Chojnice 17.56 53.7|1000 Estado da Ord;1012 Estado da Ord;1024 Estado da Ord
Malbork 19.03 54.04|1000 Estado da Ord;1012 Estado da Ord;1024 Estado da Ord
Königsberg 20.51 54.71|1000 Estado da Ord;1012 Estado da Ord;1024 Estado da Ord
Celje 15.27 46.23|1000 Condado de Cil;1012 Condado de Cil;1024 Condado de Cil
Kiel 10.13 54.32|1000 Schleswig;1012 Schleswig;1024 Schleswig
Kirkwall -2.96 58.98|1000 Dinamarca;1012 Dinamarca;1024 Dinamarca
Bayonne -1.47 43.49|1000 Guiena;1012 Guiena;1024 Guiena
Auch .58 43.65|1000 Condado de Arm;1012 Condado de Arm;1024 Condado de Arm
Perpinhã 2.9 42.7|1000 Coroa de Ara;1012 Coroa de Ara;1024 Coroa de Ara
Cesena 12.24 44.14|1000 Senhorio de Ces;1012 Senhorio de Ces;1024 Senhorio de Ces
Famagusta 33.94 35.12|1000 Famagusta;1012 Famagusta;1024 Famagusta
Junagadh 70.46 21.52|1000 Junagadh;1012 Junagadh;1024 Junagadh
Quy Nhơn 109.0 13.85|1000 Champa;1012 Champa;1024 Champa
Tombuctu -3.0 16.77|1000 Tuaregues;1012 Tuaregues;1024 Tuaregues
Djenné -4.55 13.9|1000 Reino de Dje;1012 Reino de Dje;1024 Reino de Dje
Tlaxcala -98.24 19.32|1000 Tlax;1012 Tlax;1024 Tlax
Breslávia 17.03 51.11|1000 Reino da Boêmia;1012 Reino da Boêmia;1024 Reino da Boêmia
Nancy 6.18 48.69|1000 Ducado da Lorena;1012 Ducado da Lorena;1024 Ducado da Lorena
Toro -5.39 41.52|1000 Coroa de Castela;1012 Coroa de Castela;1024 Coroa de Castela
Taraz 71.4 42.9|1000 Mogulistão;1012 Mogulistão;1024 Mogulistão
Oujda -1.9 34.68|1000 Sultanato Merínida;1012 Sultanato Merínida;1024 Sultanato Merínida
Zaqatala 46.65 41.62|1000 Reino da Geórgia;1012 Reino da Geórgia;1024 Reino da Geórgia
Cherdyn 56.48 60.4|1000 Grande Perm;1012 Grande Perm;1024 Grande Perm
Sudak 34.97 44.85|1000 Gazária (colônias genovesas);1012 Gazária (colônias genovesas);1024 Gazária (colônias genovesas)
Balaklava 33.6 44.52|1000 Gazária (colônias genovesas);1012 Gazária (colônias genovesas);1024 Gazária (colônias genovesas)
Kerch 36.47 45.35|1000 Gazária (colônias genovesas);1012 Gazária (colônias genovesas);1024 Gazária (colônias genovesas)
Veliky_Ustyug 46.3 60.76|1000 Ustyug (Dmitri Shemyaka);1012 Ustyug (Dmitri Shemyaka);1024 Ustyug (Dmitri Shemyaka)
Kandahar 65.71 31.61|1000 Sultanato Timúrida de Herat;1012 Sultanato Timúrida de Herat;1024 Sultanato Timúrida de Herat
Bukhara 64.42 39.77|1000 Samarcanda (timúrida Abdullah);1012 Samarcanda (timúrida Abdullah);1024 Samarcanda (timúrida Abdullah)
Tasquente 69.28 41.31|1000 Samarcanda (timúrida Abdullah);1012 Samarcanda (timúrida Abdullah);1024 Samarcanda (timúrida Abdullah)
Hami 93.51 42.83|1000 Mogulistão;1012 Mogulistão;1024 Mogulistão
Tashkent 69.25 41.3|1000 Samarcanda (timúrida Abdullah);1012 Samarcanda (timúrida Abdullah);1024 Samarcanda (timúrida Abdullah)
Yverdon 6.64 46.78|1000 Ducado de Saboia;1012 Ducado de Saboia;1024 Ducado de Saboia
Venlo 6.17 51.37|1000 Estado Borgonhês (Filipe, o Bom);1012 Estado Borgonhês (Filipe, o Bom);1024 Estado Borgonhês (Filipe, o Bom)
Demak 110.64 -6.89|1000 Império Majapahit;1012 Império Majapahit;1024 Império Majapahit
Antuérpia 4.4 51.22|1000 Estado Borgonhês (Filipe, o Bom);1012 Estado Borgonhês (Filipe, o Bom);1024 Estado Borgonhês (Filipe, o Bom)
Cambrai 3.24 50.18|1000 Estado Borgonhês (Filipe, o Bom);1012 Estado Borgonhês (Filipe, o Bom);1024 Estado Borgonhês (Filipe, o Bom)
Breda_NL 4.78 51.59|1000 Estado Borgonhês (Filipe, o Bom);1012 Estado Borgonhês (Filipe, o Bom);1024 Estado Borgonhês (Filipe, o Bom)
Amsterdã 4.9 52.37|1000 Estado Borgonhês (Filipe, o Bom);1012 Estado Borgonhês (Filipe, o Bom);1024 Estado Borgonhês (Filipe, o Bom)
Semarang 110.42 -7.1|1000 Império Majapahit;1012 Império Majapahit;1024 Império Majapahit
Bergen_op_Zoom 4.29 51.49|1000 Estado Borgonhês (Filipe, o Bom);1012 Estado Borgonhês (Filipe, o Bom);1024 Estado Borgonhês (Filipe, o Bom)
Yogyakarta 110.36 -7.8|1000 Império Majapahit;1012 Império Majapahit;1024 Império Majapahit
Bois-le-Duc 5.3 51.69|1000 Estado Borgonhês (Filipe, o Bom);1012 Estado Borgonhês (Filipe, o Bom);1024 Estado Borgonhês (Filipe, o Bom)
Montmédy 5.37 49.52|1000 Estado Borgonhês (Filipe, o Bom);1012 Estado Borgonhês (Filipe, o Bom);1024 Estado Borgonhês (Filipe, o Bom)
Ypres 2.88 50.85|1000 Estado Borgonhês (Filipe, o Bom);1012 Estado Borgonhês (Filipe, o Bom);1024 Estado Borgonhês (Filipe, o Bom)
Odawara 139.15 35.26|1000 *Japão (xogunato Ashikaga);1012 *Japão (xogunato Ashikaga);1024 *Japão (xogunato Ashikaga)
Mashhad 59.6 36.3|1000 Sultanato Tim;1012 Sultanato Tim;1024 Sultanato Tim
Erevan 44.51 40.18|1000 Qara Qoyunlu (Ovelha Negra);1012 Qara Qoyunlu (Ovelha Negra);1024 Qara Qoyunlu (Ovelha Negra)
Cabul 69.17 34.53|1000 Sultanato Timúrida de Herat;1012 Sultanato Timúrida de Herat;1024 Sultanato Timúrida de Herat
Samarkand 66.96 39.65|1000 Samarcanda;1012 Samarcanda;1024 Samarcanda
Andijan 72.34 40.78|1000 Samarcanda (timúrida Abdullah);1012 Samarcanda (timúrida Abdullah);1024 Samarcanda (timúrida Abdullah)
Moca 43.25 13.32|1000 Sultanato Rassúlida do Iêmen;1012 Sultanato Rassúlida do Iêmen;1024 Sultanato Rassúlida do Iêmen
Kirkuk 44.39 35.47|1000 Qara Qoyunlu (Ovelha Negra);1012 Qara Qoyunlu (Ovelha Negra);1024 Qara Qoyunlu (Ovelha Negra)
Erivã 44.51 40.18|1000 Qara Qoyunlu (Ovelha Negra);1012 Qara Qoyunlu (Ovelha Negra);1024 Qara Qoyunlu (Ovelha Negra)
Kapan 46.41 39.2|1000 Qara Qoyunlu (Ovelha Negra);1012 Qara Qoyunlu (Ovelha Negra);1024 Qara Qoyunlu (Ovelha Negra)
Tóquio 139.69 35.69|1000 *Japão (xogunato Ashikaga);1012 *Japão (xogunato Ashikaga);1024 *Japão (xogunato Ashikaga)
Ardabil 48.29 38.25|1000 Qara Qoyunlu (Ovelha Negra);1012 Qara Qoyunlu (Ovelha Negra);1024 Qara Qoyunlu (Ovelha Negra)
Klaipėda 21.13 55.71|1000 Estado da Ordem Teutônica;1012 Estado da Ordem Teutônica;1024 Estado da Ordem Teutônica
Teerã 51.40 35.69|1000 Pérsia central (timúrida Muhammad);1012 Pérsia central (timúrida Muhammad);1024 Pérsia central (timúrida Muhammad)
Hetauda 85.03 27.43|1000 Chefias do Terai central (Nepal);1012 Chefias do Terai central (Nepal);1024 Chefias do Terai central (Nepal)
Saluzzo 7.49 44.65|1000 Marquesado de Sal;1012 Marquesado de Sal;1024 Marquesado de Sal
Shaki 47.17 41.2|1000 Shaki (senhores locais);1012 Shaki (senhores locais);1024 Shaki (senhores locais)
Arzila -6.03 35.46|1000 Sultanato Merínida;1012 Sultanato Merínida;1024 Sultanato Merínida
Gifu 136.76 35.42|1000 *Japão (xogunato Ashikaga);1012 *Japão (xogunato Ashikaga);1024 *Japão (xogunato Ashikaga)
Bharatpur 77.49 27.22|1000 Sultanato de Délhi (dinastia Sayyid);1012 Sultanato de Délhi (dinastia Sayyid);1024 Sultanato de Délhi (dinastia Sayyid)
Delhi 77.21 28.65|1000 Sultanato de Délhi (dinastia Sayyid);1012 Sultanato de Délhi (dinastia Sayyid);1024 Sultanato de Délhi (dinastia Sayyid)
Agra 78.02 27.18|1000 Sultanato de Délhi (dinastia Sayyid);1012 Sultanato de Délhi (dinastia Sayyid);1024 Sultanato de Délhi (dinastia Sayyid)
Bareilly 79.42 28.36|1000 Sultanato de Délhi (dinastia Sayyid);1012 Sultanato de Délhi (dinastia Sayyid);1024 Sultanato de Délhi (dinastia Sayyid)
Rampur 79.03 28.81|1000 Sultanato de Délhi (dinastia Sayyid);1012 Sultanato de Délhi (dinastia Sayyid);1024 Sultanato de Délhi (dinastia Sayyid)
Patiala 76.39 30.34|1000 Punjab (Bahlul Lodi);1012 Punjab (Bahlul Lodi);1024 Punjab (Bahlul Lodi)
Pilsen 13.38 49.75|1000 Reino da Boêmia;1012 Reino da Boêmia;1024 Reino da Boêmia
Salé -6.8 34.04|1000 Sultanato Merínida;1012 Sultanato Merínida;1024 Sultanato Merínida
Tétouan -5.4 35.55|1000 Sultanato Merínida;1012 Sultanato Merínida;1024 Sultanato Merínida
Rabat -6.83 34.0|1000 Sultanato Merínida;1012 Sultanato Merínida;1024 Sultanato Merínida
Mehdia -6.65 34.26|1000 Sultanato Merínida;1012 Sultanato Merínida;1024 Sultanato Merínida
Malang 112.63 -7.98|1000 Império Majapahit;1012 Império Majapahit;1024 Império Majapahit
Kulmbach 11.45 50.11|1000 Margraviato de Brandemburgo-Kulm;1012 Margraviato de Brandemburgo-Kulm;1024 Margraviato de Brandemburgo-Kulm
Kyoto 135.77 35.01|1000 *Japão (xogunato Ashikaga);1012 *Japão (xogunato Ashikaga);1024 *Japão (xogunato Ashikaga)
Yamaguchi 131.47 34.18|1000 *Japão (xogunato Ashikaga);1012 *Japão (xogunato Ashikaga);1024 *Japão (xogunato Ashikaga)
Nagoya 136.9 35.18|1000 *Japão (xogunato Ashikaga);1012 *Japão (xogunato Ashikaga);1024 *Japão (xogunato Ashikaga)
Fukui 136.22 36.06|1000 *Japão (xogunato Ashikaga);1012 *Japão (xogunato Ashikaga);1024 *Japão (xogunato Ashikaga)
Shizuoka 138.38 34.98|1000 *Japão (xogunato Ashikaga);1012 *Japão (xogunato Ashikaga);1024 *Japão (xogunato Ashikaga)
Matsue 133.05 35.47|1000 *Japão (xogunato Ashikaga);1012 *Japão (xogunato Ashikaga);1024 *Japão (xogunato Ashikaga)
Moers 6.63 51.45|1000 Condado de Moers;1012 Condado de Moers;1024 Condado de Moers
Bayreuth 11.58 49.95|1000 Margraviato de Brandemburgo-Kulmbach;1012 Margraviato de Brandemburgo-Kulmbach;1024 Margraviato de Brandemburgo-Kulmbach
Elbląg 19.4 54.15|1000 Estado da Ordem Teutônica;1012 Estado da Ordem Teutônica;1024 Estado da Ordem Teutônica
Tobolsk 68.25 58.2|1000 Canato de Tiumen (Abu'l-Khayr);1012 Canato de Tiumen (Abu'l-Khayr);1024 Canato de Tiumen (Abu'l-Khayr)
Kagoshima 130.56 31.6|1000 *Japão (xogunato Ashikaga);1012 *Japão (xogunato Ashikaga);1024 *Japão (xogunato Ashikaga)
Emden 7.21 53.37|1000 Frísia Oriental (casa Cirksena);1012 Frísia Oriental (casa Cirksena);1024 Frísia Oriental (casa Cirksena)
Inverness -4.25 57.47|1000 Senhorio das Ilhas (MacDonald);1012 Senhorio das Ilhas (MacDonald);1024 Senhorio das Ilhas (MacDonald)
Nha_Trang 109.17 12.25|1000 Champa;1012 Champa;1024 Champa
Chittagong 91.83 22.35|1000 Sultanato de Bengala (dinastia Ilyas Sha;1012 Sultanato de Bengala (dinastia Ilyas Sha;1024 Sultanato de Bengala (dinastia Ilyas Sha
Turku 22.27 60.45|1000 Reino da Suécia (Carlos Knutsson);1012 Reino da Suécia (Carlos Knutsson);1024 Reino da Suécia (Carlos Knutsson)
Helsinque 24.94 60.17|1000 Reino da Suécia (Carlos Knutsson);1012 Reino da Suécia (Carlos Knutsson);1024 Reino da Suécia (Carlos Knutsson)
Savonlinna 28.88 61.87|1000 Reino da Suécia (Carlos Knutsson);1012 Reino da Suécia (Carlos Knutsson);1024 Reino da Suécia (Carlos Knutsson)
Kragujevac 20.92 44.02|1000 Despotado da Sérvia;1012 Despotado da Sérvia;1024 Despotado da Sérvia
Petropavl 69.15 54.0|1000 Canato Uzbeque (Abu'l-Khayr);1012 Canato Uzbeque (Abu'l-Khayr);1024 Canato Uzbeque (Abu'l-Khayr)
Aktobe 57.2 50.28|1000 Canato Uzbeque (Abu'l-Khayr);1012 Canato Uzbeque (Abu'l-Khayr);1024 Canato Uzbeque (Abu'l-Khayr)
Kyzylorda 65.5 44.85|1000 Canato Uzbeque (Abu'l-Khayr);1012 Canato Uzbeque (Abu'l-Khayr);1024 Canato Uzbeque (Abu'l-Khayr)
Baikonur 63.38 45.98|1000 Canato Uzbeque (Abu'l-Khayr);1012 Canato Uzbeque (Abu'l-Khayr);1024 Canato Uzbeque (Abu'l-Khayr)
Istambul 28.98 41.01|1000 Império Bizantino;1012 Império Bizantino;1024 Império Bizantino
Jolo 121.0 6.05|1000 *Reinos e sultanatos locais;1012 *Reinos e sultanatos locais;1024 *Reinos e sultanatos locais
Vyatka 49.66 58.6|1000 Terra de Vya;1012 Terra de Vya;1024 Terra de Vya
Pskov 28.33 57.82|1000 República de Psk;1012 República de Psk;1024 República de Psk
Akkerman 30.35 46.2|1000 Principado da Mol;1012 Principado da Mol;1024 Principado da Mol
Lienz 12.77 46.83|1000 Condado de Gor;1012 Condado de Gor;1024 Condado de Gor
Buda 19.04 47.5|1000 Reino da Hun;1012 Reino da Hun;1024 Reino da Hun
Stuttgart 9.18 48.78|1000 Condado de Wür;1012 Condado de Wür;1024 Condado de Wür
Islay -6.2 55.75|1000 Senhorio das;1012 Senhorio das;1024 Senhorio das
Las Palmas -15.45 28.1|1000 Canárias (gua;1012 Canárias (gua;1024 Canárias (gua
Tenerife -16.55 28.35|1000 Canárias (gua;1012 Canárias (gua;1024 Canárias (gua
Cremona 10.02 45.13|1000 Ducado de Milão (Sfo;1012 Ducado de Milão (Sfo;1024 Ducado de Milão (Sfo
Rovigo 11.79 45.07|1000 Ducado de;1012 Ducado de;1024 Ducado de
Rimini 12.57 44.06|1000 Senhorio de Rim;1012 Senhorio de Rim;1024 Senhorio de Rim
Lepanto 21.83 38.39|1000 República de Ven;1012 República de Ven;1024 República de Ven
Modon 21.7 36.85|1000 República de Ven;1012 República de Ven;1024 República de Ven
Cefalônia 20.55 38.2|1000 Condado Pal;1012 Condado Pal;1024 Condado Pal
Cetinje 18.92 42.39|1000 Principado da Zet;1012 Principado da Zet;1024 Principado da Zet
Jaunpur 82.68 25.75|1000 Sultanato de Jau;1012 Sultanato de Jau;1024 Sultanato de Jau
Bidar 77.52 17.91|1000 Sultanato Bah;1012 Sultanato Bah;1024 Sultanato Bah
Champaner 73.53 22.48|1000 Reino de Cham;1012 Reino de Cham;1024 Reino de Cham
Catmandu 85.32 27.71|1000 Reino Mal;1012 Reino Mal;1024 Reino Mal
Songhai 0.04 16.27|1000 Império Son;1012 Império Son;1024 Império Son
Tenochtitlán -99.13 19.43|1000 Império Ast;1012 Império Ast;1024 Império Ast
Yining 81.3 43.9|1000 Mogulistão;1012 Mogulistão;1024 Mogulistão
Derbent 48.29 42.06|1000 Xirvan;1012 Xirvan;1024 Xirvan
Leeuwarden 5.8 53.2|1000 Frísia (com;1012 Frísia (com;1024 Frísia (com
Cetinje 18.92 42.39|1000 Principado da Zeta;1012 Principado da Zeta;1024 Principado da Zeta
Samarinda 117.1 -0.5|1000 Reino de Kutai;1012 Reino de Kutai;1024 Reino de Kutai
Vladikavkaz 44.68 43.02|1000 Ossétia;1012 Ossétia;1024 Ossétia
Makhachkala 47.4 42.98|1000 Chechênia e Dag;1012 Chechênia e Dag;1024 Chechênia e Dag
Chania 24.02 35.5|1000 República de Veneza;1012 República de Veneza;1024 República de Veneza
Heraklion 25.14 35.33|1000 República de Veneza;1012 República de Veneza;1024 República de Veneza
Marib 45.32 15.46|1000 Tribos árabes;1012 Tribos árabes;1024 Tribos árabes
Voznesensk 31.33 47.57|1000 Campos Selvagens;1012 Campos Selvagens;1024 Campos Selvagens
Artvin 41.82 41.18|1000 Atabegado de Samtskhe;1012 Atabegado de Samtskhe;1024 Atabegado de Samtskhe
Batumi 41.68 41.62|1000 Principado da Gúria;1012 Principado da Gúria;1024 Principado da Gúria
Perm 56.25 58.0|1000 Bashkíria;1012 Bashkíria;1024 Bashkíria
Taghaza -5.0 23.6|1000 Tribos mouras;1012 Tribos mouras;1024 Tribos mouras
Finale 8.34 44.17|1000 Marquesado de Finale;1012 Marquesado de Finale;1024 Marquesado de Finale
Stavropol 42.0 45.05|1000 Grande Horda;1012 Grande Horda;1024 Grande Horda
Bela 66.3 26.23|1000 Chefias brahuis;1012 Chefias brahuis;1024 Chefias brahuis
Bakhchisarai 33.86 44.75|1000 Canato da Cri;1012 Canato da Cri;1024 Canato da Cri
Budva 18.86 42.3|1000 República de Ven;1012 República de Ven;1024 República de Ven
Pau -0.37 43.3|1000 Béarn;1012 Béarn;1024 Béarn
Saint-Jean-Pied-de-Port -1.24 43.16|1000 Reino de Navarra;1012 Reino de Navarra;1024 Reino de Navarra
Brindisi 17.94 40.63|1000 Reino de Nápoles (dinastia de Aragão);1012 Reino de Nápoles (dinastia de Aragão);1024 Reino de Nápoles (dinastia de Aragão)
Guwahati 91.74 26.14|1000 Reino de Kamata (Khen);1012 Reino de Kamata (Khen);1024 Reino de Kamata (Khen)
Mortara 8.74 45.25|1000 Ducado de Milão (Sforza);1012 Ducado de Milão (Sforza);1024 Ducado de Milão (Sforza)
Alessandria 8.61 44.91|1000 Ducado de Milão (Sforza);1012 Ducado de Milão (Sforza);1024 Ducado de Milão (Sforza)
Novara 8.62 45.45|1000 Ducado de Milão (Sforza);1012 Ducado de Milão (Sforza);1024 Ducado de Milão (Sforza)
Vigevano 8.86 45.32|1000 Ducado de Milão (Sforza);1012 Ducado de Milão (Sforza);1024 Ducado de Milão (Sforza)
Cooch_Behar 89.45 26.32|1000 Reino de Kamata (Khen);1012 Reino de Kamata (Khen);1024 Reino de Kamata (Khen)
Sondrio 9.87 46.17|1000 Ducado de Milão (Sforza);1012 Ducado de Milão (Sforza);1024 Ducado de Milão (Sforza)
Hyderabad 78.47 17.38|1000 Sultanato Bahmânida;1012 Sultanato Bahmânida;1024 Sultanato Bahmânida
Hyderabad_Decão 78.47 17.38|1000 Sultanato Bahmânida;1012 Sultanato Bahmânida;1024 Sultanato Bahmânida
La_Valletta 14.43 35.89|1000 Coroa de Aragão;1012 Coroa de Aragão;1024 Coroa de Aragão
Weimar 11.33 50.98|1000 Landgraviato da Turíngia (Guilherme III);1012 Landgraviato da Turíngia (Guilherme III);1024 Landgraviato da Turíngia (Guilherme III)
Dhaka_Gaur 88.14 25.0|1000 Sultanato de Bengala (dinastia Ilyas Sha;1012 Sultanato de Bengala (dinastia Ilyas Sha;1024 Sultanato de Bengala (dinastia Ilyas Sha
Hooghly 88.39 22.9|1000 Sultanato de Bengala (dinastia Ilyas Sha;1012 Sultanato de Bengala (dinastia Ilyas Sha;1024 Sultanato de Bengala (dinastia Ilyas Sha
Prome 95.22 18.82|1000 Reino de Ava;1012 Reino de Ava;1024 Reino de Ava
Murshidabad 88.27 24.18|1000 Sultanato de Bengala (dinastia Ilyas Sha;1012 Sultanato de Bengala (dinastia Ilyas Sha;1024 Sultanato de Bengala (dinastia Ilyas Sha
Midnapore 87.32 22.42|1000 Sultanato de Bengala (dinastia Ilyas Sha;1012 Sultanato de Bengala (dinastia Ilyas Sha;1024 Sultanato de Bengala (dinastia Ilyas Sha
Altenburg 12.43 50.99|1000 Landgraviato da Turíngia (Guilherme III);1012 Landgraviato da Turíngia (Guilherme III);1024 Landgraviato da Turíngia (Guilherme III)
Gota 10.7 50.95|1000 Landgraviato da Turíngia (Guilherme III);1012 Landgraviato da Turíngia (Guilherme III);1024 Landgraviato da Turíngia (Guilherme III)
Farrukhabad 79.58 27.40|1000 Sultanato de Jaunpur (Sharqi);1012 Sultanato de Jaunpur (Sharqi);1024 Sultanato de Jaunpur (Sharqi)
Lucknow 80.95 26.85|1000 Sultanato de Jaunpur (Sharqi);1012 Sultanato de Jaunpur (Sharqi);1024 Sultanato de Jaunpur (Sharqi)
Varanasi 83.0 25.32|1000 Sultanato de Jaunpur (Sharqi);1012 Sultanato de Jaunpur (Sharqi);1024 Sultanato de Jaunpur (Sharqi)
Dorogobuzh 33.3 54.91|1000 Grão-Ducado da Lituânia;1012 Grão-Ducado da Lituânia;1024 Grão-Ducado da Lituânia
Starodub 32.77 52.59|1000 Grão-Ducado da Lituânia;1012 Grão-Ducado da Lituânia;1024 Grão-Ducado da Lituânia
Baturyn 32.88 51.34|1000 Grão-Ducado da Lituânia;1012 Grão-Ducado da Lituânia;1024 Grão-Ducado da Lituânia
Hlukhiv 33.91 51.68|1000 Grão-Ducado da Lituânia;1012 Grão-Ducado da Lituânia;1024 Grão-Ducado da Lituânia
São_Petersburgo 30.35 59.93|1000 República de Novgorod;1012 República de Novgorod;1024 República de Novgorod
Merano 11.16 46.67|1000 Tirol e Áustria Anterior (Sigismundo);1012 Tirol e Áustria Anterior (Sigismundo);1024 Tirol e Áustria Anterior (Sigismundo)
Ahmadnagar 74.74 19.1|1000 Sultanato Bahmânida;1012 Sultanato Bahmânida;1024 Sultanato Bahmânida
Kuwait 47.98 29.37|1000 Costa do Cuaite (tribos árabes);1012 Costa do Cuaite (tribos árabes);1024 Costa do Cuaite (tribos árabes)
Port_of_Spain -61.51 10.65|1000 Povos indígenas;1012 Povos indígenas;1024 Povos indígenas
Cirebon 108.56 -6.71|1000 Reino da Sunda (Pajajaran);1012 Reino da Sunda (Pajajaran);1024 Reino da Sunda (Pajajaran)
Port-de-Paix -72.83 19.92|1000 Hispaniola (cacicados taínos);1012 Hispaniola (cacicados taínos);1024 Hispaniola (cacicados taínos)
Cap-Haïtien -72.2 19.76|1000 Hispaniola (cacicados taínos);1012 Hispaniola (cacicados taínos);1024 Hispaniola (cacicados taínos)
Porto_Príncipe -72.34 18.54|1000 Hispaniola (cacicados taínos);1012 Hispaniola (cacicados taínos);1024 Hispaniola (cacicados taínos)
Pune 73.86 18.52|1000 Sultanato Bahmânida;1012 Sultanato Bahmânida;1024 Sultanato Bahmânida
Nashik 73.79 20.0|1000 Sultanato Bahmânida;1012 Sultanato Bahmânida;1024 Sultanato Bahmânida
Raigad 73.44 18.23|1000 Sultanato Bahmânida;1012 Sultanato Bahmânida;1024 Sultanato Bahmânida
Porto_Longone 10.4 42.77|1000 Coroa de Aragão;1012 Coroa de Aragão;1024 Coroa de Aragão
Golmud 94.9 36.4|1000 Kokonor (tibetanos e mongóis locais);1012 Kokonor (tibetanos e mongóis locais);1024 Kokonor (tibetanos e mongóis locais)
Lefkada 20.7 38.75|1000 Condado Palatino de Cefalônia e Zacinto ;1012 Condado Palatino de Cefalônia e Zacinto ;1024 Condado Palatino de Cefalônia e Zacinto 
Urga 106.9 47.92|1000 Yuan do Norte (mongóis do norte);1012 Yuan do Norte (mongóis do norte);1024 Yuan do Norte (mongóis do norte)
Lêucade 20.7 38.83|1000 Condado Palatino de Cefalônia e Zacinto ;1012 Condado Palatino de Cefalônia e Zacinto ;1024 Condado Palatino de Cefalônia e Zacinto 
Mahón 4.26 39.88|1000 Coroa de Aragão;1012 Coroa de Aragão;1024 Coroa de Aragão
Orbetello 11.21 42.46|1000 Coroa de Aragão;1012 Coroa de Aragão;1024 Coroa de Aragão
Imotski 17.21 43.45|1000 Reino da Hungria;1012 Reino da Hungria;1024 Reino da Hungria
San_Sebastián -1.98 43.32|1000 Coroa de Castela;1012 Coroa de Castela;1024 Coroa de Castela
Sambalpur 83.97 21.47|1000 Reino de Patna (chauhans);1012 Reino de Patna (chauhans);1024 Reino de Patna (chauhans)
Balangir 83.49 20.72|1000 Reino de Patna (chauhans);1012 Reino de Patna (chauhans);1024 Reino de Patna (chauhans)
Nsawam -0.35 5.81|1000 Acãs de Akwamu (chefias);1012 Acãs de Akwamu (chefias);1024 Acãs de Akwamu (chefias)
Nagpur 79.09 21.15|1000 Chefias gonds de Deogarh;1012 Chefias gonds de Deogarh;1024 Chefias gonds de Deogarh
Katmandu 85.32 27.71|1000 Reino Malla (Yaksha Malla);1012 Reino Malla (Yaksha Malla);1024 Reino Malla (Yaksha Malla)
Kherson 32.61 46.64|1000 Campos Selvagens (estepe);1012 Campos Selvagens (estepe);1024 Campos Selvagens (estepe)
Santo_Domingo -69.9 18.48|1000 Hispaniola (cacicados taínos);1012 Hispaniola (cacicados taínos);1024 Hispaniola (cacicados taínos)
Varsóvia 21.01 52.23|1000 Ducado da Mas;1012 Ducado da Mas;1024 Ducado da Mas
Faenza 11.88 44.29|1000 Faenza;1012 Faenza;1024 Faenza
Módena 10.93 44.65|1000 Ducado de;1012 Ducado de;1024 Ducado de
Tournai 3.39 50.61|1000 Reino da França;1012 Reino da França;1024 Reino da França
Groninga 6.57 53.22|1000 Groninga e;1012 Groninga e;1024 Groninga e
Utrecht 5.12 52.09|1000 Principado-Bispado de Utr;1012 Principado-Bispado de Utr;1024 Principado-Bispado de Utr
Basileia 7.59 47.55|1000 Cidade Livre;1012 Cidade Livre;1024 Cidade Livre
Lugano 8.95 46.01|1000 Ducado de Milão;1012 Ducado de Milão;1024 Ducado de Milão
Kufstein 12.17 47.58|1000 Ducado da Baviera-Lan;1012 Ducado da Baviera-Lan;1024 Ducado da Baviera-Lan
Cleves 6.14 51.79|1000 Ducado de Cle;1012 Ducado de Cle;1024 Ducado de Cle
Düsseldorf 6.78 51.23|1000 Ducados de Jülich e;1012 Ducados de Jülich e;1024 Ducados de Jülich e
Marrakech -7.99 31.63|1000 Emirado de Mar;1012 Emirado de Mar;1024 Emirado de Mar
Orã -0.64 35.7|1000 Reino Zia;1012 Reino Zia;1024 Reino Zia
Constantina 6.61 36.36|1000 Reino Haf;1012 Reino Haf;1024 Reino Haf
Meca 39.83 21.42|1000 Xerifado de Meca (vas;1012 Xerifado de Meca (vas;1024 Xerifado de Meca (vas
Maraş 36.93 37.58|1000 Beilhique de Dul;1012 Beilhique de Dul;1024 Beilhique de Dul
Astracã 48.03 46.35|1000 Grande Horda;1012 Grande Horda;1024 Grande Horda
Chanderi 78.14 24.71|1000 Sultanato de Mal;1012 Sultanato de Mal;1024 Sultanato de Mal
Mandu 75.4 22.36|1000 Sultanato de Mal;1012 Sultanato de Mal;1024 Sultanato de Mal
Golconda 78.4 17.38|1000 Sultanato Bah;1012 Sultanato Bah;1024 Sultanato Bah
Sadiya 95.67 27.83|1000 Reino Chu;1012 Reino Chu;1024 Reino Chu
Kalutara 79.96 6.58|1000 Reino de Kotte;1012 Reino de Kotte;1024 Reino de Kotte
Ratnapura 80.4 6.68|1000 Reino de Kotte;1012 Reino de Kotte;1024 Reino de Kotte
Toungoo 96.43 18.94|1000 Reino de Ava;1012 Reino de Ava;1024 Reino de Ava
Pegu 96.48 17.34|1000 Reino de Han;1012 Reino de Han;1024 Reino de Han
Johor Bahru 103.74 1.5|1000 Sultanato de Mal;1012 Sultanato de Mal;1024 Sultanato de Mal
Pasai 97.15 5.1|1000 Reinos do nor;1012 Reinos do nor;1024 Reinos do nor
Muscat 58.55 23.55|1000 Reino de Orm;1012 Reino de Orm;1024 Reino de Orm
Manama 50.55 26.15|1000 Bahrein (Sul;1012 Bahrein (Sul;1024 Bahrein (Sul
Saná 44.2 15.35|1000 Imamato;1012 Imamato;1024 Imamato
Soba 32.68 15.52|1000 Reino de Aló;1012 Reino de Aló;1024 Reino de Aló
Tzintzuntzan -101.58 19.63|1000 Reino Pur;1012 Reino Pur;1024 Reino Pur
Mérida (T'hó) -89.62 20.97|1000 Chakán;1012 Chakán;1024 Chakán
Chichén -88.57 20.68|1000 Cupul;1012 Cupul;1024 Cupul
Chetumal -88.3 18.5|1000 Chetumal;1012 Chetumal;1024 Chetumal
Quito -78.51 -0.22|1000 Império Inca;1012 Império Inca;1024 Império Inca
Lima -77.03 -12.05|1000 Império Inca;1012 Império Inca;1024 Império Inca
Camerino 13.07 43.14|1000 Senhorio de Camerino;1012 Senhorio de Camerino;1024 Senhorio de Camerino
Raigama 80.1 6.7|1000 Reino de Kotte;1012 Reino de Kotte;1024 Reino de Kotte
Cidade_do_México -99.13 19.43|1000 Império Asteca;1012 Império Asteca;1024 Império Asteca
Guatemala -90.73 14.56|1000 América Central (estados maias e outros ;1012 América Central (estados maias e outros ;1024 América Central (estados maias e outros 
Santa_Marta -74.2 11.23|1000 Kogui/Kaggabba;1012 Kogui/Kaggabba;1024 Kogui/Kaggabba
Panamá -79.52 8.98|1000 Povos indígenas;1012 Povos indígenas;1024 Povos indígenas
Taungu 96.43 18.94|1000 Reino de Ava;1012 Reino de Ava;1024 Reino de Ava
Agadir -9.55 30.42|1000 Chefias do Sus;1012 Chefias do Sus;1024 Chefias do Sus
Sana 44.21 15.35|1000 Imamato zaidita do Iêmen;1012 Imamato zaidita do Iêmen;1024 Imamato zaidita do Iêmen
Providência -81.37 13.35|1000 Muíscas e outros povos indígenas;1012 Muíscas e outros povos indígenas;1024 Muíscas e outros povos indígenas
Siak 102.05 0.8|1000 Sultanato de Malaca;1012 Sultanato de Malaca;1024 Sultanato de Malaca
Orenburg 55.1 51.77|1000 Grande Horda Nogai;1012 Grande Horda Nogai;1024 Grande Horda Nogai
Kuala_Selangor 101.28 3.33|1000 Sultanato de Malaca;1012 Sultanato de Malaca;1024 Sultanato de Malaca
Roatán -86.53 16.33|1000 América Central (estados maias e outros ;1012 América Central (estados maias e outros ;1024 América Central (estados maias e outros 
Bejaia 5.07 36.75|1000 Reino Haféssida de Túnis;1012 Reino Haféssida de Túnis;1024 Reino Haféssida de Túnis
Galle 80.22 6.06|1000 Reino de Kotte;1012 Reino de Kotte;1024 Reino de Kotte
Hyderabad-Sind 68.37 25.39|1000 Sind (dinastia Samma);1012 Sind (dinastia Samma);1024 Sind (dinastia Samma)
Ormuz 56.46 27.09|1000 Reino de Ormuz;1012 Reino de Ormuz;1024 Reino de Ormuz
Mossuril 40.6 -14.95|1000 Povos bantos;1012 Povos bantos;1024 Povos bantos
Marraquexe_45 -7.99 31.63|1000 Emirado de Marraquexe (Hintata);1012 Emirado de Marraquexe (Hintata);1024 Emirado de Marraquexe (Hintata)
Sulzbach 11.75 49.5|1000 Ducado da Baviera-Landshut;1012 Ducado da Baviera-Landshut;1024 Ducado da Baviera-Landshut
Elista 44.27 46.31|1000 Grande Horda;1012 Grande Horda;1024 Grande Horda
Mascate 58.55 23.6|1000 Reino de Ormuz;1012 Reino de Ormuz;1024 Reino de Ormuz
Kingston_Jamaica -76.8 18.02|1000 Jamaica (taínos);1012 Jamaica (taínos);1024 Jamaica (taínos)
Skradin 15.93 43.82|1000 Reino da Hungria;1012 Reino da Hungria;1024 Reino da Hungria
Neuburg 11.18 48.73|1000 Ducado da Baviera-Landshut;1012 Ducado da Baviera-Landshut;1024 Ducado da Baviera-Landshut
Cochim 76.26 9.95|1000 Reino de Cochim;1012 Reino de Cochim;1024 Reino de Cochim
Quilon 76.6 8.9|1000 Principados do centro do Kerala (Kayamku;1012 Principados do centro do Kerala (Kayamku;1024 Principados do centro do Kerala (Kayamku
Pungo_Andongo 15.58 -9.67|1000 Povos bantos;1012 Povos bantos;1024 Povos bantos
São_Tomé_de_Meliapor 80.25 13.02|1000 Império de Vijayanagara;1012 Império de Vijayanagara;1024 Império de Vijayanagara
Nojpetén -89.89 16.93|1000 América Central (estados maias e outros ;1012 América Central (estados maias e outros ;1024 América Central (estados maias e outros 
Machilipatnam 81.14 16.19|1000 Reino de Orissa (Gajapati);1012 Reino de Orissa (Gajapati);1024 Reino de Orissa (Gajapati)
Rasht 49.58 37.28|1000 Principados do Cáspio (Gilan e Mazandara;1012 Principados do Cáspio (Gilan e Mazandara;1024 Principados do Cáspio (Gilan e Mazandara
Ouidah 2.09 6.4|1000 Chefias huedás (Savi);1012 Chefias huedás (Savi);1024 Chefias huedás (Savi)
Tiberíades 35.53 32.79|1000 Sultanato Mameluco;1012 Sultanato Mameluco;1024 Sultanato Mameluco
Haifa 34.99 32.82|1000 Sultanato Mameluco;1012 Sultanato Mameluco;1024 Sultanato Mameluco
Girga 31.89 26.34|1000 Sultanato Mameluco;1012 Sultanato Mameluco;1024 Sultanato Mameluco
Mulhouse 7.34 47.75|1000 Cidade Livre Imperial de Mulhouse;1012 Cidade Livre Imperial de Mulhouse;1024 Cidade Livre Imperial de Mulhouse
El_Jadida -8.5 33.25|1000 Emirado de Marraquexe (Hintata);1012 Emirado de Marraquexe (Hintata);1024 Emirado de Marraquexe (Hintata)
Sennar 33.57 13.55|1000 Reino de Alódia (Soba);1012 Reino de Alódia (Soba);1024 Reino de Alódia (Soba)
El_Obeid 30.22 13.18|1000 Reino de Alódia (Soba);1012 Reino de Alódia (Soba);1024 Reino de Alódia (Soba)
Bratislava 17.11 48.15|1000 Reino da Hun;1012 Reino da Hun;1024 Reino da Hun
Bender 29.48 46.83|1000 Principado da Mol;1012 Principado da Mol;1024 Principado da Mol
Náuplia 22.8 37.57|1000 República de Ven;1012 República de Ven;1024 República de Ven
Naxos 25.45 37.07|1000 Ducado de Naxos;1012 Ducado de Naxos;1024 Ducado de Naxos
Casale 8.45 45.13|1000 Marquesado de Mon;1012 Marquesado de Mon;1024 Marquesado de Mon
Chambéry 5.92 45.57|1000 Ducado de Sab;1012 Ducado de Sab;1024 Ducado de Sab
Genebra 6.14 46.2|1000 Principado-Bispado de Gen;1012 Principado-Bispado de Gen;1024 Principado-Bispado de Gen
Nantes -1.55 47.22|1000 Ducado da Bre;1012 Ducado da Bre;1024 Ducado da Bre
Constança 9.18 47.685|1000 Cidade Livre Imperial de Con;1012 Cidade Livre Imperial de Con;1024 Cidade Livre Imperial de Con
Shamakhi 48.64 40.63|1000 Xirvan;1012 Xirvan;1024 Xirvan
Hampi 76.46 15.34|1000 Império de Vij;1012 Império de Vij;1024 Império de Vij
Ava 95.98 21.86|1000 Reino de Ava;1012 Reino de Ava;1024 Reino de Ava
Montevidéu -56.1 -34.7|1000 Charruas;1012 Charruas;1024 Charruas
Corrientes -58.7 -27.6|1000 Charruas;1012 Charruas;1024 Charruas
Salto -57.5 -31.4|1000 Charruas;1012 Charruas;1024 Charruas
Pinerolo 7.33 44.88|1000 Ducado de Saboia;1012 Ducado de Saboia;1024 Ducado de Saboia
Gex 6.06 46.33|1000 Ducado de Saboia;1012 Ducado de Saboia;1024 Ducado de Saboia
Thonon 6.48 46.37|1000 Ducado de Saboia;1012 Ducado de Saboia;1024 Ducado de Saboia
Szigetvár 17.8 46.05|1000 Reino da Hungria;1012 Reino da Hungria;1024 Reino da Hungria
La_Goleta 10.305 36.818|1000 Reino Haféssida de Túnis;1012 Reino Haféssida de Túnis;1024 Reino Haféssida de Túnis
Vilcabamba -73.2 -12.9|1000 Império Inca;1012 Império Inca;1024 Império Inca
Salvador -38.5 -12.97|1000 Povos indígenas;1012 Povos indígenas;1024 Povos indígenas
Bourg 5.23 46.2|1000 Ducado de Saboia;1012 Ducado de Saboia;1024 Ducado de Saboia
Fiľakovo 19.82 48.27|1000 Reino da Hungria;1012 Reino da Hungria;1024 Reino da Hungria
Bourg-en-Bresse 5.23 46.2|1000 Ducado de Saboia;1012 Ducado de Saboia;1024 Ducado de Saboia
Brașov 25.6 45.65|1000 Reino da Hungria;1012 Reino da Hungria;1024 Reino da Hungria
Yangon 96.15 16.8|1000 Reino de Hanthawaddy (Pegu);1012 Reino de Hanthawaddy (Pegu);1024 Reino de Hanthawaddy (Pegu)
Lučenec_Sul 19.66 48.2|1000 Reino da Hungria;1012 Reino da Hungria;1024 Reino da Hungria
Košice 21.26 48.72|1000 Reino da Hungria;1012 Reino da Hungria;1024 Reino da Hungria
Palmares -36.05 -9.17|1000 Povos indígenas;1012 Povos indígenas;1024 Povos indígenas
Jacarta 106.83 -6.18|1000 Reino da Sunda (Pajajaran);1012 Reino da Sunda (Pajajaran);1024 Reino da Sunda (Pajajaran)
Karlsruhe 8.4 49.01|1000 Margraviato de Baden;1012 Margraviato de Baden;1024 Margraviato de Baden
Kassa_Košice 21.26 48.72|1000 Reino da Hungria;1012 Reino da Hungria;1024 Reino da Hungria
Satu_Mare 22.88 47.79|1000 Reino da Hungria;1012 Reino da Hungria;1024 Reino da Hungria
Fenestrelle 7.05 45.04|1000 Ducado de Saboia;1012 Ducado de Saboia;1024 Ducado de Saboia
Lugoj 21.9 45.69|1000 Reino da Hungria;1012 Reino da Hungria;1024 Reino da Hungria
Debrecen 21.63 47.53|1000 Reino da Hungria;1012 Reino da Hungria;1024 Reino da Hungria
Bahawalpur 71.68 29.4|1000 Sultanato de Multan (Langah);1012 Sultanato de Multan (Langah);1024 Sultanato de Multan (Langah)
Serang 106.15 -6.15|1000 Reino da Sunda (Pajajaran);1012 Reino da Sunda (Pajajaran);1024 Reino da Sunda (Pajajaran)
Nagykanizsa 16.99 46.45|1000 Reino da Hungria;1012 Reino da Hungria;1024 Reino da Hungria
Vác 19.13 47.78|1000 Reino da Hungria;1012 Reino da Hungria;1024 Reino da Hungria
Şamaxı 48.64 40.63|1000 Xirvan (xirvanxás);1012 Xirvan (xirvanxás);1024 Xirvan (xirvanxás)
Rastatt 8.2 48.86|1000 Margraviato de Baden;1012 Margraviato de Baden;1024 Margraviato de Baden
Cao_Bằng 106.26 22.67|1000 Đại Việt (dinastia Lê);1012 Đại Việt (dinastia Lê);1024 Đại Việt (dinastia Lê)
Hue 107.59 16.46|1000 Đại Việt (dinastia Lê);1012 Đại Việt (dinastia Lê);1024 Đại Việt (dinastia Lê)
Kinsale -8.52 51.71|1000 Senhorio da Irlanda (Inglaterra);1012 Senhorio da Irlanda (Inglaterra);1024 Senhorio da Irlanda (Inglaterra)
Nijni_Novgorod 44.0 56.33|1000 Grão-Principado de Moscou;1012 Grão-Principado de Moscou;1024 Grão-Principado de Moscou
Budapeste_46 19.04 47.5|1000 Reino da Hungria;1012 Reino da Hungria;1024 Reino da Hungria
Recife -34.93 -8.06|1000 Povos indígenas;1012 Povos indígenas;1024 Povos indígenas
Stralsund 13.08 54.31|1000 Ducado da Pomerânia;1012 Ducado da Pomerânia;1024 Ducado da Pomerânia
Lębork 17.75 54.54|1000 Ducado da Pomerânia;1012 Ducado da Pomerânia;1024 Ducado da Pomerânia
Gryfino_leste 14.6 53.25|1000 Ducado da Pomerânia;1012 Ducado da Pomerânia;1024 Ducado da Pomerânia
Sedan 4.94 49.7|1000 Senhorio de Sedan;1012 Senhorio de Sedan;1024 Senhorio de Sedan
Limerick -8.6 52.65|1000 Senhorio da Irlanda (Inglaterra);1012 Senhorio da Irlanda (Inglaterra);1024 Senhorio da Irlanda (Inglaterra)
Belize -88.2 17.5|1000 Dzuluinicob (província maia);1012 Dzuluinicob (província maia);1024 Dzuluinicob (província maia)
Budapeste_45 19.04 47.5|1000 Reino da Hungria;1012 Reino da Hungria;1024 Reino da Hungria
Bratislava_45 17.11 48.17|1000 Reino da Hungria;1012 Reino da Hungria;1024 Reino da Hungria
Nagapattinam 79.83 10.77|1000 Império de Vijayanagara;1012 Império de Vijayanagara;1024 Império de Vijayanagara
Philippeville 4.54 50.2|1000 Principado-Bispado de Liège;1012 Principado-Bispado de Liège;1024 Principado-Bispado de Liège
Mariembourg 4.52 50.1|1000 Principado-Bispado de Liège;1012 Principado-Bispado de Liège;1024 Principado-Bispado de Liège
Komárno 18.13 47.76|1000 Reino da Hungria;1012 Reino da Hungria;1024 Reino da Hungria
Mumbai 72.88 19.07|1000 Sultanato de Guzerate;1012 Sultanato de Guzerate;1024 Sultanato de Guzerate
Padang 100.4 -0.93|1000 Reino de Pagaruyung (Minangkabau);1012 Reino de Pagaruyung (Minangkabau);1024 Reino de Pagaruyung (Minangkabau)
Colônia_do_Sacramento -57.75 -34.42|1000 Charruas, chanás e guaranis;1012 Charruas, chanás e guaranis;1024 Charruas, chanás e guaranis
Bratislava_44 17.11 48.15|1000 Reino da Hungria;1012 Reino da Hungria;1024 Reino da Hungria
Neuchâtel 6.93 47.0|1000 Condado de Neuchâtel;1012 Condado de Neuchâtel;1024 Condado de Neuchâtel
Caracas -66.9 10.48|1000 Povos indígenas;1012 Povos indígenas;1024 Povos indígenas
Rosário -60.65 -32.95|1000 Puelmapu (mapuches, ranqueles e tehuelch;1012 Puelmapu (mapuches, ranqueles e tehuelch;1024 Puelmapu (mapuches, ranqueles e tehuelch
Brod 18.0 45.1|1000 Reino da Hungria;1012 Reino da Hungria;1024 Reino da Hungria
Thane 72.97 19.2|1000 Sultanato de Guzerate;1012 Sultanato de Guzerate;1024 Sultanato de Guzerate
Bassein 72.83 19.37|1000 Sultanato de Guzerate;1012 Sultanato de Guzerate;1024 Sultanato de Guzerate
Santo_Ângelo -54.26 -28.3|1000 Charruas, chanás e guaranis;1012 Charruas, chanás e guaranis;1024 Charruas, chanás e guaranis
Rivera -55.55 -30.9|1000 Charruas, chanás e guaranis;1012 Charruas, chanás e guaranis;1024 Charruas, chanás e guaranis
Masoller -55.19 -31.16|1000 Charruas, chanás e guaranis;1012 Charruas, chanás e guaranis;1024 Charruas, chanás e guaranis
Encarnação -55.87 -27.3|1000 Mbya;1012 Mbya;1024 Mbya
Gondar 37.46 12.6|1000 Abissínia;1012 Abissínia;1024 Abissínia
Quelimane 36.89 -17.88|1000 Povos bantos;1012 Povos bantos;1024 Povos bantos
Antananarivo 47.52 -18.91|1000 Chefias merinas;1012 Chefias merinas;1024 Chefias merinas
La_Paz -68.15 -16.5|1000 Império Inca;1012 Império Inca;1024 Império Inca
Cēsis 25.27 57.31|1000 Livônia (Ordem;1012 Livônia (Ordem;1024 Livônia (Ordem
Jelgava 23.72 56.65|1000 Livônia (Ordem;1012 Livônia (Ordem;1024 Livônia (Ordem
Kazan 49.12 55.79|1000 Canato de Caz;1012 Canato de Caz;1024 Canato de Caz
Ufa 55.97 54.74|1000 Bashk;1012 Bashk;1024 Bashk
Dithmarschen_Heide 9.1 54.2|1000 República de Dith;1012 República de Dith;1024 República de Dith
Kassel 9.48 51.31|1000 Landgraviato de Hesse;1012 Landgraviato de Hesse;1024 Landgraviato de Hesse
Jever 7.9 53.57|1000 Senhorio de Jever;1012 Senhorio de Jever;1024 Senhorio de Jever
Metz 6.18 49.12|1000 Bispados de Metz;1012 Bispados de Metz;1024 Bispados de Metz
Montalcino 11.49 43.06|1000 República de Siena;1012 República de Siena;1024 República de Siena
Quios 26.1 38.37|1000 Quios;1012 Quios;1024 Quios
Ulcinj 19.21 41.93|1000 República de Ven;1012 República de Ven;1024 República de Ven
Colombo 79.86 6.93|1000 Reino de Kotte/Ceilão;1012 Reino de Kotte/Ceilão;1024 Reino de Kotte/Ceilão
Kotte 79.9 6.89|1000 Reino de Kotte;1012 Reino de Kotte;1024 Reino de Kotte
Mrauk-U 93.19 20.59|1000 Reino de Mrauk;1012 Reino de Mrauk;1024 Reino de Mrauk
Chiang_Mai 98.98 18.79|1000 Reino de Lan Na;1012 Reino de Lan Na;1024 Reino de Lan Na
Ayutthaya 100.57 14.35|1000 Reino de Ayutthaya (Sião);1012 Reino de Ayutthaya (Sião);1024 Reino de Ayutthaya (Sião)
Vientiane 102.6 17.97|1000 Reino de Lan Xang;1012 Reino de Lan Xang;1024 Reino de Lan Xang
Mombaça 39.60 -3.95|1000 Sultanato de Mom;1012 Sultanato de Mom;1024 Sultanato de Mom
Gao -0.04 16.27|1000 Império Songai;1012 Império Songai;1024 Império Songai
Temuco -72.6 -38.74|1000 Wallmapu;1012 Wallmapu;1024 Wallmapu
Ehrenbreitstein 7.615 50.365|1000 Eleitorado de Tré;1012 Eleitorado de Tré;1024 Eleitorado de Tré
Reval 24.75 59.44|1000 Livônia (Ordem Teutônica);1012 Livônia (Ordem Teutônica);1024 Livônia (Ordem Teutônica)
Põltsamaa 25.97 58.65|1000 Livônia (Ordem Teutônica);1012 Livônia (Ordem Teutônica);1024 Livônia (Ordem Teutônica)
Udaipur 73.71 24.58|1000 Reinos rajputes (Mewar, Marwar, Amber e ;1012 Reinos rajputes (Mewar, Marwar, Amber e ;1024 Reinos rajputes (Mewar, Marwar, Amber e 
Angol -72.7 -37.8|1000 Wallmapu (mapuches independentes);1012 Wallmapu (mapuches independentes);1024 Wallmapu (mapuches independentes)
Pärnu 24.5 58.39|1000 Bispado de Ösel-Wiek;1012 Bispado de Ösel-Wiek;1024 Bispado de Ösel-Wiek
Amboina 128.18 -3.7|1000 Molucas (Ternate, Tidore e outros);1012 Molucas (Ternate, Tidore e outros);1024 Molucas (Ternate, Tidore e outros)
Mergui 98.6 12.44|1000 Reino de Ayutthaya (Sião);1012 Reino de Ayutthaya (Sião);1024 Reino de Ayutthaya (Sião)
Osorno -73.14 -40.57|1000 Wallmapu (mapuches independentes);1012 Wallmapu (mapuches independentes);1024 Wallmapu (mapuches independentes)
Mirandola 11.07 44.89|1000 Condado de Mirandola;1012 Condado de Mirandola;1024 Condado de Mirandola
Savanur 75.33 14.97|1000 Império de Vijayanagara;1012 Império de Vijayanagara;1024 Império de Vijayanagara
Lassa 91.1 29.65|1000 Tibete (Rinpungpa);1012 Tibete (Rinpungpa);1024 Tibete (Rinpungpa)
Gingee 79.42 12.25|1000 Império de Vijayanagara;1012 Império de Vijayanagara;1024 Império de Vijayanagara
Vellore 79.13 12.92|1000 Império de Vijayanagara;1012 Império de Vijayanagara;1024 Império de Vijayanagara
Vinnytsia 28.47 49.23|1000 Grão-Ducado da Lituânia;1012 Grão-Ducado da Lituânia;1024 Grão-Ducado da Lituânia
Kolar 78.13 13.14|1000 Império de Vijayanagara;1012 Império de Vijayanagara;1024 Império de Vijayanagara
Chyhyryn 32.66 49.08|1000 Grão-Ducado da Lituânia;1012 Grão-Ducado da Lituânia;1024 Grão-Ducado da Lituânia
Bratslav 28.94 48.82|1000 Grão-Ducado da Lituânia;1012 Grão-Ducado da Lituânia;1024 Grão-Ducado da Lituânia
Bila_Tserkva 30.11 49.8|1000 Grão-Ducado da Lituânia;1012 Grão-Ducado da Lituânia;1024 Grão-Ducado da Lituânia
Kyiv 30.52 50.45|1000 Grão-Ducado da Lituânia;1012 Grão-Ducado da Lituânia;1024 Grão-Ducado da Lituânia
Poltava 34.55 49.59|1000 Grão-Ducado da Lituânia;1012 Grão-Ducado da Lituânia;1024 Grão-Ducado da Lituânia
Madras 80.27 13.08|1000 Império de Vijayanagara;1012 Império de Vijayanagara;1024 Império de Vijayanagara
Gurramkonda 78.58 13.78|1000 Império de Vijayanagara;1012 Império de Vijayanagara;1024 Império de Vijayanagara
Kadapa 78.82 14.47|1000 Império de Vijayanagara;1012 Império de Vijayanagara;1024 Império de Vijayanagara
Arcot 79.33 12.9|1000 Império de Vijayanagara;1012 Império de Vijayanagara;1024 Império de Vijayanagara
Mangalore 74.86 12.88|1000 Império de Vijayanagara;1012 Império de Vijayanagara;1024 Império de Vijayanagara
Hofuf 49.58 25.38|1000 Tribos árabes;1012 Tribos árabes;1024 Tribos árabes
Ramanathapuram 78.83 9.37|1000 Império de Vijayanagara;1012 Império de Vijayanagara;1024 Império de Vijayanagara
Nikopol 34.4 47.57|1000 Campos Selvagens (estepe);1012 Campos Selvagens (estepe);1024 Campos Selvagens (estepe)
Surat 72.83 21.2|1000 Sultanato de Guzerate;1012 Sultanato de Guzerate;1024 Sultanato de Guzerate
Bharuch 72.99 21.7|1000 Sultanato de Guzerate;1012 Sultanato de Guzerate;1024 Sultanato de Guzerate
Savannah -81.09 32.08|1000 Chefias mississipianas (Coosa e outras);1012 Chefias mississipianas (Coosa e outras);1024 Chefias mississipianas (Coosa e outras)
Pensacola -87.2 30.42|1000 None;1012 None;1024 None
Rajpipla 73.5 21.87|1000 Sultanato de Guzerate;1012 Sultanato de Guzerate;1024 Sultanato de Guzerate
Jaipur 75.79 26.91|1000 Reinos rajputes (Mewar, Marwar, Amber e ;1012 Reinos rajputes (Mewar, Marwar, Amber e ;1024 Reinos rajputes (Mewar, Marwar, Amber e 
Tiruchirappalli 78.7 10.8|1000 Império de Vijayanagara;1012 Império de Vijayanagara;1024 Império de Vijayanagara
Karikal 79.83 10.92|1000 Império de Vijayanagara;1012 Império de Vijayanagara;1024 Império de Vijayanagara
Mysore 76.64 12.3|1000 Império de Vijayanagara;1012 Império de Vijayanagara;1024 Império de Vijayanagara
Bednur 75.03 13.82|1000 Império de Vijayanagara;1012 Império de Vijayanagara;1024 Império de Vijayanagara
Gorkha 84.63 28.0|1000 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1012 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1024 Reinos Chaubisi (Lamjung, Tanahun, Palpa
Chitradurga 76.4 14.23|1000 Império de Vijayanagara;1012 Império de Vijayanagara;1024 Império de Vijayanagara
Montgomery -86.3 32.38|1000 Chefias mississipianas (Coosa e outras);1012 Chefias mississipianas (Coosa e outras);1024 Chefias mississipianas (Coosa e outras)
Mendoza -68.84 -32.89|1000 Puelmapu (mapuches, ranqueles e tehuelch;1012 Puelmapu (mapuches, ranqueles e tehuelch;1024 Puelmapu (mapuches, ranqueles e tehuelch
Akhaltsikhe 42.98 41.64|1000 Atabegado;1012 Atabegado;1024 Atabegado
Burhanpur 76.23 21.31|1000 Sultanato de Kha;1012 Sultanato de Kha;1024 Sultanato de Kha
Luanda 13.24 -8.84|1000 Reino do Congo;1012 Reino do Congo;1024 Reino do Congo
San_Luis_Potosí -100.98 22.15|1000 Grande Chich;1012 Grande Chich;1024 Grande Chich
Aquisgrano_Rheinberg 6.6 51.55|1000 Eleitorado de Col;1012 Eleitorado de Col;1024 Eleitorado de Col
Göttingen 9.93 51.53|1000 Principado de Cal;1012 Principado de Cal;1024 Principado de Cal
Osterode 10.25 51.73|1000 Principado de Gru;1012 Principado de Gru;1024 Principado de Gru
Rheinberg 6.6 51.55|1000 Eleitorado de Colônia;1012 Eleitorado de Colônia;1024 Eleitorado de Colônia
Hetu_Ala 124.87 41.7|1000 Tribos jurchéns;1012 Tribos jurchéns;1024 Tribos jurchéns
Hanôver 9.73 52.37|1000 Principado de Calenberg-Göttingen;1012 Principado de Calenberg-Göttingen;1024 Principado de Calenberg-Göttingen
Bogor 106.8 -6.6|1000 Reino da Sunda (Pajajaran);1012 Reino da Sunda (Pajajaran);1024 Reino da Sunda (Pajajaran)
Olivença -7.1 38.68|1000 Reino de Portugal;1012 Reino de Portugal;1024 Reino de Portugal
Fort-Dauphin 46.98 -25.0|1000 Povos e chefias de Madagascar;1012 Povos e chefias de Madagascar;1024 Povos e chefias de Madagascar
Santa_Fé -105.94 35.69|1000 Pewa;1012 Pewa;1024 Pewa
Québec -71.21 46.81|1000 Caçadores-coletores da floresta subártic;1012 Caçadores-coletores da floresta subártic;1024 Caçadores-coletores da floresta subártic
Kumasi -1.62 6.69|1000 Estados acãs do interior;1012 Estados acãs do interior;1024 Estados acãs do interior
El_Fasher 25.35 13.63|1000 Reino Tunjur (Darfur);1012 Reino Tunjur (Darfur);1024 Reino Tunjur (Darfur)
Abomei 1.99 7.19|1000 Chefias do planalto de Abomé;1012 Chefias do planalto de Abomé;1024 Chefias do planalto de Abomé
Vercelli 8.42 45.32|1000 Ducado de Sab;1012 Ducado de Sab;1024 Ducado de Sab
Donauwörth 10.78 48.72|1000 Cidade Livre de Don;1012 Cidade Livre de Don;1024 Cidade Livre de Don
Asirgarh 76.29 21.47|1000 Sultanato de Kha;1012 Sultanato de Kha;1024 Sultanato de Kha
Agartala 91.28 23.83|1000 Reino de Trip;1012 Reino de Trip;1024 Reino de Trip
Shigatse 88.88 29.27|1000 Tibete;1012 Tibete;1024 Tibete
Tainan 120.2 23.0|1000 Povos indígenas de T/Povos aborígenes;1012 Povos indígenas de T/Povos aborígenes;1024 Povos indígenas de T/Povos aborígenes
Benguela 13.4 -12.58|1000 Povos bantos;1012 Povos bantos;1024 Povos bantos
Arguim -16.45 20.6|1000 Arguim (P;1012 Arguim (P;1024 Arguim (P
Yeniseysk 92.17 58.45|1000 Povos da Sibéria (evenques, iacutos, sam;1012 Povos da Sibéria (evenques, iacutos, sam;1024 Povos da Sibéria (evenques, iacutos, sam
Annapolis_Royal -65.4 44.75|1000 Mi'kma'ki (mi'kmaq);1012 Mi'kma'ki (mi'kmaq);1024 Mi'kma'ki (mi'kmaq)
Port_Royal_Acádia -65.5 44.75|1000 Mi'kma'ki (mi'kmaq);1012 Mi'kma'ki (mi'kmaq);1024 Mi'kma'ki (mi'kmaq)
Port_Royal -65.5 44.75|1000 Mi'kma'ki (mi'kmaq);1012 Mi'kma'ki (mi'kmaq);1024 Mi'kma'ki (mi'kmaq)
Georgetown -58.16 6.81|1000 Povos indígenas;1012 Povos indígenas;1024 Povos indígenas
Fushun 123.92 41.87|1000 Dinastia Ming;1012 Dinastia Ming;1024 Dinastia Ming
Bone 120.25 -4.54|1000 Reino de Bone;1012 Reino de Bone;1024 Reino de Bone
Frankenthal 8.35 49.53|1000 Eleitorado do Pal;1012 Eleitorado do Pal;1024 Eleitorado do Pal
Amberg 11.86 49.44|1000 Eleitorado do Palatinado;1012 Eleitorado do Palatinado;1024 Eleitorado do Palatinado
Mogúncia 8.27 50.0|1000 Eleitorado de Mog;1012 Eleitorado de Mog;1024 Eleitorado de Mog
Würzburg 9.93 49.79|1000 Principado-Bispado de W;1012 Principado-Bispado de W;1024 Principado-Bispado de W
Magdeburgo 11.63 52.13|1000 Arcebispado de Mag;1012 Arcebispado de Mag;1024 Arcebispado de Mag
Wismar 11.46 53.89|1000 Ducado de Meck;1012 Ducado de Meck;1024 Ducado de Meck
Güstrow 12.18 53.8|1000 Ducado de Meck;1012 Ducado de Meck;1024 Ducado de Meck
Bremervörde 9.14 53.48|1000 Príncipe-Arc;1012 Príncipe-Arc;1024 Príncipe-Arc
Aarhus 10.15 56.16|1000 Dinamarca-N;1012 Dinamarca-N;1024 Dinamarca-N
Tsaparang 79.67 31.48|1000 Reino de Guge;1012 Reino de Guge;1024 Reino de Guge
Kaiyuan 124.04 42.54|1000 Dinastia Ming;1012 Dinastia Ming;1024 Dinastia Ming
Jinzhou 121.13 41.1|1000 Dinastia Ming;1012 Dinastia Ming;1024 Dinastia Ming
Keelung 121.74 25.13|1000 Povos indígenas de T/Povos aborígenes;1012 Povos indígenas de T/Povos aborígenes;1024 Povos indígenas de T/Povos aborígenes
Ilha_de_Moçambique 40.72 -15.03|1000 *;1012 *;1024 *
Plymouth_MA -70.67 41.96|1000 Povos algonquinos do litoral (powhatans,;1012 Povos algonquinos do litoral (powhatans,;1024 Povos algonquinos do litoral (powhatans,
Boston -71.06 42.36|1000 Povos algonquinos do litoral (powhatans,;1012 Povos algonquinos do litoral (powhatans,;1024 Povos algonquinos do litoral (powhatans,
Nova_Amsterdã -73.98 40.75|1000 Lenapes;1012 Lenapes;1024 Lenapes
Yakutsk 129.73 62.03|1000 Povos da Sibéria (evenques, iacutos, sam;1012 Povos da Sibéria (evenques, iacutos, sam;1024 Povos da Sibéria (evenques, iacutos, sam
Landau 8.12 49.2|1000 Cidade Livre de Land;1012 Cidade Livre de Land;1024 Cidade Livre de Land
Quilengues 14.08 -14.08|1000 Povos bantos;1012 Povos bantos;1024 Povos bantos
Caconda 15.06 -13.74|1000 Povos bantos;1012 Povos bantos;1024 Povos bantos
Colmar 7.36 48.08|1000 Alsácia (bispado de Estrasburgo, Décapol;1012 Alsácia (bispado de Estrasburgo, Décapol;1024 Alsácia (bispado de Estrasburgo, Décapol
Philippsburg 8.45 49.23|1000 Principado-Bispado de Esp;1012 Principado-Bispado de Esp;1024 Principado-Bispado de Esp
Tobago -60.7 11.23|1000 Tobago (caribes);1012 Tobago (caribes);1024 Tobago (caribes)
Erfurt 11.03 50.98|1000 Cidade de E;1012 Cidade de E;1024 Cidade de E
Mannheim 8.47 49.49|1000 Eleitorado do Palatinado;1012 Eleitorado do Palatinado;1024 Eleitorado do Palatinado
Saarbrücken 7.0 49.24|1000 Condados de Nassau;1012 Condados de Nassau;1024 Condados de Nassau
Nova_York -73.95 40.72|1000 Lenapes;1012 Lenapes;1024 Lenapes
Braunau 13.04 48.26|1000 Ducado da Baviera;1012 Ducado da Baviera;1024 Ducado da Baviera
Montreal_ -73.6 45.5|1000 Caçadores-coletores da floresta subártic;1012 Caçadores-coletores da floresta subártic;1024 Caçadores-coletores da floresta subártic
Frankfurt 8.68 50.11|1000 Cidade Livre;1012 Cidade Livre;1024 Cidade Livre
Urumqi 87.6 43.8|1000 Oirates (dörbetes, torgutes, khoshut e z;1012 Oirates (dörbetes, torgutes, khoshut e z;1024 Oirates (dörbetes, torgutes, khoshut e z
Montreal -73.57 45.5|1000 Caçadores-coletores da floresta subártic;1012 Caçadores-coletores da floresta subártic;1024 Caçadores-coletores da floresta subártic
Pointe-à-Pitre -61.53 16.24|1000 Caribes;1012 Caribes;1024 Caribes
Kinmen 118.37 24.45|1000 Dinastia Ming;1012 Dinastia Ming;1024 Dinastia Ming
Hong_Kong 114.15 22.35|1000 Dinastia Ming;1012 Dinastia Ming;1024 Dinastia Ming
Palembang 104.75 -2.98|1000 Reino de Palembang;1012 Reino de Palembang;1024 Reino de Palembang
Guastalla 10.65 44.92|1000 Condado de Gua;1012 Condado de Gua;1024 Condado de Gua
Halberstadt 11.05 51.9|1000 Principado-Bispado de Halb;1012 Principado-Bispado de Halb;1024 Principado-Bispado de Halb
Dege 98.58 31.81|1000 Kham;1012 Kham;1024 Kham
Guiyang 106.7 26.6|1000 Dinastia Ming;1012 Dinastia Ming;1024 Dinastia Ming
Guilin 110.28 25.28|1000 Dinastia Ming;1012 Dinastia Ming;1024 Dinastia Ming
Zhoushan 122.1 30.05|1000 Dinastia Ming;1012 Dinastia Ming;1024 Dinastia Ming
Xiamen_45 118.1 24.5|1000 Dinastia Ming;1012 Dinastia Ming;1024 Dinastia Ming
Santa_Cruz_45 -64.75 17.73|1000 None;1012 None;1024 None
Xiamen 118.1 24.47|1000 Dinastia Ming;1012 Dinastia Ming;1024 Dinastia Ming
Santa_Cruz -64.75 17.73|1000 None;1012 None;1024 None
Bremen_Stade 9.47 53.6|1000 Príncipe-Arcebispado d;1012 Príncipe-Arcebispado d;1024 Príncipe-Arcebispado d
Nizhnekolymsk 160.9 68.5|1000 Povos da Sibéria (even;1012 Povos da Sibéria (even;1024 Povos da Sibéria (even
Castries -60.99 14.01|1000 Caribes;1012 Caribes;1024 Caribes
Richmond -77.44 37.54|1000 Povos algonquinos do l;1012 Povos algonquinos do l;1024 Povos algonquinos do l
Aberdeen -2.15 57.15|1000 Reino da Esc;1012 Reino da Esc;1024 Reino da Esc
Orange 4.81 44.14|1000 Principado de Or;1012 Principado de Or;1024 Principado de Or
Copenhague_45 12.53 55.67|1000 Dinamarca-N;1012 Dinamarca-N;1024 Dinamarca-N
Trondheim 10.4 63.4|1000 Dinamarca-N;1012 Dinamarca-N;1024 Dinamarca-N
Chita 113.5 52.05|1000 Transba;1012 Transba;1024 Transba
Ha_Tinh 105.88 18.34|1000 Đại Việt (d;1012 Đại Việt (d;1024 Đại Việt (d
Cidade_do_Cabo 18.45 -33.95|1000 Povos cois;1012 Povos cois;1024 Povos cois
Paramaribo -55.2 5.82|1000 Povos da Gui;1012 Povos da Gui;1024 Povos da Gui
Erie_PA -80.08 42.1|1000 Eries;1012 Eries;1024 Eries
Nerchinsk 116.55 51.98|1000 Transbai;1012 Transbai;1024 Transbai
Caiena -52.33 4.92|1000 Povos da Gui;1012 Povos da Gui;1024 Povos da Gui
Saint-Louis -16.5 16.03|1000 Povos e che;1012 Povos e che;1024 Povos e che
Dinant 4.92 50.255|1000 Principado-Bispado de L;1012 Principado-Bispado de L;1024 Principado-Bispado de L
Estrasburgo 7.75 48.58|1000 Cidade Livre;1012 Cidade Livre;1024 Cidade Livre
Zweibrücken 7.36 49.25|1000 Ducado do Pal;1012 Ducado do Pal;1024 Ducado do Pal
Halle 11.97 51.48|1000 Arcebispado;1012 Arcebispado;1024 Arcebispado
Brunsvique 10.52 52.27|1000 Cidade de B;1012 Cidade de B;1024 Cidade de B
Oldenburg 8.21 53.14|1000 Condado de Old;1012 Condado de Old;1024 Condado de Old
Khotyn 26.49 48.51|1000 Principado da Mol;1012 Principado da Mol;1024 Principado da Mol
Hualien 121.55 23.98|1000 Povos indígenas de T;1012 Povos indígenas de T;1024 Povos indígenas de T
Guam 144.79 13.45|1000 Guam (c;1012 Guam (c;1024 Guam (c
Filadélfia -75.17 39.98|1000 Lenapes;1012 Lenapes;1024 Lenapes
Cafayate -65.98 -26.07|1000 Vales;1012 Vales;1024 Vales
Ayawaso -0.28 5.68|1000 Reino de Acra;1012 Reino de Acra;1024 Reino de Acra
Bulawayo 28.58 -20.15|1000 Reino de Butua;1012 Reino de Butua;1024 Reino de Butua
Dubrovnik 18.1 42.65|1000 República de Rag;1012 República de Rag;1024 República de Rag
Iași 27.59 47.16|1000 Principado da Mol;1012 Principado da Mol;1024 Principado da Mol
Abakan 91.4 53.7|1000 Quirguizes;1012 Quirguizes;1024 Quirguizes
Saigon 106.7 10.78|1000 Reino do Camb;1012 Reino do Camb;1024 Reino do Camb
Havana -82.38 23.13|1000 Cuba/Capitania;1012 Cuba/Capitania;1024 Cuba/Capitania
Hotin 26.49 48.51|1000 Principado da Moldávia;1012 Principado da Moldávia;1024 Principado da Moldávia
Petropavlovsk-Kamchatski 158.65 53.02|1000 Itelmenes;1012 Itelmenes;1024 Itelmenes
Bencoolen 102.26 -3.8|1000 Sumatra;1012 Sumatra;1024 Sumatra
Lexington -84.5 38.04|1000 Vale do Ohio;1012 Vale do Ohio;1024 Vale do Ohio
Columbus -83.0 39.96|1000 Vale do Ohio;1012 Vale do Ohio;1024 Vale do Ohio
Barcelonnette 6.65 44.39|1000 Ducado de Sab;1012 Ducado de Sab;1024 Ducado de Sab
Liège 5.57 50.64|1000 Principado-Bispado de Liège;1012 Principado-Bispado de Liège;1024 Principado-Bispado de Liège
Celle 10.08 52.62|1000 Principado de Lun;1012 Principado de Lun;1024 Principado de Lun
Quedlinburg 11.15 51.79|1000 Estados men;1012 Estados men;1024 Estados men
Nordhausen 10.79 51.5|1000 Estados men;1012 Estados men;1024 Estados men
Paramushir 155.8 50.35|1000 Ainus;1012 Ainus;1024 Ainus
Simushir 152.0 47.0|1000 Ainus;1012 Ainus;1024 Ainus
Kunashir 145.9 44.15|1000 Ainus;1012 Ainus;1024 Ainus
Kythira 23.0 36.2|1000 República de Ven;1012 República de Ven;1024 República de Ven
Nassau -77.35 25.06|1000 Bahamas;1012 Bahamas;1024 Bahamas
Ha_Tien 104.49 10.38|1000 Reino do Cam;1012 Reino do Cam;1024 Reino do Cam
Champasak 105.87 14.89|1000 Reino de Lan;1012 Reino de Lan;1024 Reino de Lan
Anadyr 177.0 64.8|1000 Chukotka;1012 Chukotka;1024 Chukotka
Barnaul 83.77 53.35|1000 Altai;1012 Altai;1024 Altai
Iqaluit -68.52 63.75|1000 Inuítes;1012 Inuítes;1024 Inuítes
Kuujjuaq -68.4 58.1|1000 Innus;1012 Innus;1024 Innus
Hanau 8.92 50.13|1000 Condado de Han;1012 Condado de Han;1024 Condado de Han
Craiova 23.8 44.32|1000 Principado da Val;1012 Principado da Val;1024 Principado da Val
Trivandrum 76.94 8.52|1000 Reino de Ven;1012 Reino de Ven;1024 Reino de Ven
Bhawanipatna 83.16 19.91|1000 Reino de Kal;1012 Reino de Kal;1024 Reino de Kal
Vĩnh_Long 105.97 10.25|1000 Reino do Cam;1012 Reino do Cam;1024 Reino do Cam
Cần_Thơ 105.78 10.04|1000 Reino do Cam;1012 Reino do Cam;1024 Reino do Cam
Allada 2.15 6.66|1000 Reino de All;1012 Reino de All;1024 Reino de All
Labé -12.28 11.32|1000 Povos;1012 Povos;1024 Povos
Riad 46.72 24.63|1000 Tribos;1012 Tribos;1024 Tribos
Natchez -91.4 31.56|1000 Natchez;1012 Natchez;1024 Natchez
Vila_Boa_de_Goiás -50.14 -15.93|1000 Povos;1012 Povos;1024 Povos
Nuuk -51.74 64.18|1000 Groenlândia (in;1012 Groenlândia (in;1024 Groenlândia (in
Swellendam 20.44 -34.02|1000 Povos coi;1012 Povos coi;1024 Povos coi
Bakhchysarai 33.86 44.75|1000 Canato da Crim;1012 Canato da Crim;1024 Canato da Crim
Kottayam 76.52 9.59|1000 Principados do c;1012 Principados do c;1024 Principados do c
Ras_al-Khaimah 55.96 25.78|1000 Xeicados;1012 Xeicados;1024 Xeicados
Kyebi -0.55 6.17|1000 Estados ak;1012 Estados ak;1024 Estados ak
Rio_Grande -52.1 -32.03|1000 Povos/Charrua/Minuano;1012 Povos/Charrua/Minuano;1024 Povos/Charrua/Minuano
Nioro -9.59 15.23|1000 Povos/Tribos;1012 Povos/Tribos;1024 Povos/Tribos
Porto_Alegre -51.23 -30.03|1000 Povos;1012 Povos;1024 Povos
Syracuse -76.15 43.05|1000 Confederação Haud;1012 Confederação Haud;1024 Confederação Haud
Echota -84.2 35.5|1000 Nação Cher;1012 Nação Cher;1024 Nação Cher
Victoria_SC 55.45 -4.62|1000 */-;1012 */-;1024 */-
Port_Stanley -59.79 -51.52|1000 */-/Ilhas Mal;1012 */-/Ilhas Mal;1024 */-/Ilhas Mal
Roma 12.48 41.89|1000 Estados Papais;1012 Estados Papais;1024 Estados Papais
Salzburgo 13.04 47.8|1000 Principado-Arce;1012 Principado-Arce;1024 Principado-Arce
Nuremberg 11.08 49.45|1000 Cidade Livre Imperial de Nur;1012 Cidade Livre Imperial de Nur;1024 Cidade Livre Imperial de Nur
Hamburgo 10.0 53.55|1000 Cidade Livre;1012 Cidade Livre;1024 Cidade Livre
Melitopol 35.37 46.85|1000 Canato da Cri;1012 Canato da Cri;1024 Canato da Cri
Leh 77.58 34.16|1000 Reino de Lad;1012 Reino de Lad;1024 Reino de Lad
Bhuj 69.67 23.25|1000 Reino de Kut;1012 Reino de Kut;1024 Reino de Kut
Ranchi 85.33 23.36|1000 Chefias;1012 Chefias;1024 Chefias
Jabalpur 79.95 23.17|1000 Reino de Gar;1012 Reino de Gar;1024 Reino de Gar
Jagdalpur 82.02 19.08|1000 Reino de Bas;1012 Reino de Bas;1024 Reino de Bas
Jumla 82.18 29.27|1000 Reinos Bai;1012 Reinos Bai;1024 Reinos Bai
Almora 79.66 29.6|1000 Reino de Kum;1012 Reino de Kum;1024 Reino de Kum
Imphal 93.94 24.81|1000 Reino de Man;1012 Reino de Man;1024 Reino de Man
Bangcoc 100.5 13.75|1000 Reino de Ayu;1012 Reino de Ayu;1024 Reino de Ayu
Patani 101.27 6.87|1000 Reino de Ayu/Sultanato de Pat;1012 Reino de Ayu/Sultanato de Pat;1024 Reino de Ayu/Sultanato de Pat
Phnom_Penh 104.92 11.56|1000 Reino do Cam;1012 Reino do Cam;1024 Reino do Cam
Penang 100.33 5.41|1000 Kedah;1012 Kedah;1024 Kedah
Banyuwangi 114.37 -8.22|1000 Reino de Bla;1012 Reino de Bla;1024 Reino de Bla
Naha 127.68 26.21|1000 Reino de Ry/Reino das Ry/Ryukyu;1012 Reino de Ry/Reino das Ry/Ryukyu;1024 Reino de Ry/Reino das Ry/Ryukyu
Murzuq 13.92 25.92|1000 Fezzan;1012 Fezzan;1024 Fezzan
Kilwa 39.51 -8.96|1000 Sultanato de Kil;1012 Sultanato de Kil;1024 Sultanato de Kil
Oió 3.93 7.85|1000 Império de Oió;1012 Império de Oió;1024 Império de Oió
Kano 8.52 12.0|1000 Estados hau;1012 Estados hau;1024 Estados hau
Graaff-Reinet 24.53 -32.25|1000 Povos/Khoi/San;1012 Povos/Khoi/San;1024 Povos/Khoi/San
Chattanooga -85.31 35.05|1000 Reserva/Nação Che;1012 Reserva/Nação Che;1024 Reserva/Nação Che
San_Francisco -122.42 37.77|1000 */-;1012 */-;1024 */-
San_Diego -117.16 32.72|1000 */-;1012 */-;1024 */-
Kingston -76.79 17.97|1000 Jamaica/Índias Ocid;1012 Jamaica/Índias Ocid;1024 Jamaica/Índias Ocid
Sydney 151.21 -33.87|1000 Povos;1012 Povos;1024 Povos
Alice_Springs 133.88 -23.7|1000 Arrernte;1012 Arrernte;1024 Arrernte
Auckland 174.76 -36.85|1000 Nova Zel;1012 Nova Zel;1024 Nova Zel
Honolulu -157.86 21.31|1000 Reino/Reinos/Ilhas Hav;1012 Reino/Reinos/Ilhas Hav;1024 Reino/Reinos/Ilhas Hav
Papeete -149.57 -17.54|1000 Taiti/Reino/Povos;1012 Taiti/Reino/Povos;1024 Taiti/Reino/Povos'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in re.split(r';(?! )',r):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q in('-','*None') if x in('*','-') else q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
