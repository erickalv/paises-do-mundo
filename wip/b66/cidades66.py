"""Prova do bloco 1150-1174: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades66.py [b66-formas.json]"""
import json,re,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b66-formas.json')); S=[s for s in S if s['y0']<=1885]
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
T='''Paris 2.35 48.86|1150 Reino da Fra;1174 Reino da Fra
Rouen 1.1 49.44|1151 Normandia e Anj;1152 Normandia, Anj;1154 Império Ang
Gisors 1.78 49.28|1150 Normandia;1151 Reino da Fra;1160 Império Ang
Bordeaux -.58 44.84|1151 Reino da Fra;1152 Normandia, Anj;1154 Império Ang
Amiens 2.3 49.89|1166 Reino da Fra;1167 Condado de Fla
Arras 2.77 50.29|1167 Condado de Flandres (Teo;1168 Condado de Flandres (Fil
Rennes -1.68 48.11|1155 Ducado da Bretanha (Odo;1156 Ducado da Bretanha (Con;1166 Ducado da Bretanha (sob
Toulouse 1.44 43.6|1150 Condado de Toulouse (Raimundo V);1174 Condado de Toulouse (Raimundo V)
Aix 5.45 43.53|1165 Condado da Provença (Raimundo Berengário II);1166 Condado da Provença (Dul;1167 Condado da Provença (Afo;1173 Condado da Provença (Raimundo Berengário III)
Besançon 6.02 47.24|1155 Franco-Condado (Bea;1156 Franco-Condado (Fre
Londres -.12 51.5|1153 Reino da Inglaterra (Est;1154 Reino da Ing
Carlisle -2.94 54.89|1156 Reino da Esc;1157 Reino da Ing
Edimburgo -3.2 55.93|1150 Reino da Esc;1174 Reino da Esc
Dublin -6.3 53.35|1169 Reino de Dub;1170 Leinster
Galway -8.9 53.3|1150 Reinos ga;1174 Reinos ga
Caernarfon -4.27 53.14|1169 Gwynedd (Owa;1170 Gwynedd (fil;1174 Gwynedd (Daf
Rhuddlan -3.46 53.29|1156 Gwynedd (Owa;1157 Reino da Ing;1167 Gwynedd (Owa
Welshpool -3.15 52.66|1159 Powys (Mad;1160 Powys (Owa
Aberystwyth -4.08 52.41|1152 Gwynedd;1153 Deheubarth;1158 Reino da Ing;1164 Deheubarth
Munique 11.58 48.14|1155 Ducado da Baviera (Henrique J;1156 Ducado da Baviera (Henrique, o
Viena 16.37 48.21|1155 Marca da Áus;1156 Ducado da Áus
Graz 15.44 47.07|1163 Marca da Estíria (Otacar III);1164 Marca da Estíria (Otacar IV)
Praga 14.42 50.09|1157 Ducado da Boê;1158 Reino da Boê;1173 Ducado da Boê
Schwerin 11.41 53.63|1159 Obotritas;1160 Terras obo;1167 Mecklemburgo
Arkona 13.4 54.55|1167 Rügen
Wrocław 17.03 51.11|1162 Polônia (Bol
Cracóvia 19.94 50.06|1172 Polônia (Bol;1173 Cracóvia
Sandomierz 21.75 50.68|1165 Sandomierz (Hen;1166 Polônia (Bol;1173 Sandomierz (Cas
Poznań 16.93 52.41|1172 Grande Polônia;1173 Cracóvia
Halych 24.73 49.12|1152 Galícia (Vol;1153 Galícia (Yar
Kiev 30.52 50.45|1150 Principado de Kie;1174 Principado de Kie
Palermo 13.36 38.12|1153 Reino da Sicília (Rog;1154 Reino da Sicília (Guilherme I);1166 Reino da Sicília (Guilherme II)
Toledo -4.02 39.86|1156 Leão e Cas;1157 Reino de Cas
Leão -5.57 42.6|1156 Leão e Cas;1157 Reino de Leã
Logroño -2.45 42.46|1156 Leão e Cas;1157 Reino de Cas;1163 Reino de Nav
Pamplona -1.64 42.81|1161 Reino de Pam;1162 Reino de Nav
Granada -3.6 37.18|1154 Granada;1155 Califado Alm
Almería -2.46 36.84|1156 Leão e Cas;1157 Califado Alm
Múrcia -1.13 37.98|1171 Múrcia;1172 Califado Alm
Valência -.38 39.47|1170 Múrcia;1171 Califado Alm
Teruel -1.1 40.34|1170 Múrcia;1171 Coroa
Lisboa -9.14 38.72|1150 Reino de Por;1174 Reino de Por
Évora -7.91 38.57|1164 Califado Alm;1165 Reino de Por
Alcácer -8.51 38.37|1157 Califado Alm;1158 Reino de Por
Zagreb 15.98 45.81|1150 Reino da Hun;1174 Reino da Hun
Split 16.44 43.51|1164 Reino da Hun;1165 Império Biz
Zadar 15.23 44.12|1163 República de Ven;1164 Reino da Hun;1165 República de Ven
Sirmium 19.61 44.97|1163 Reino da Hun;1164 Império Biz;1166 Reino da Hun;1167 Império Biz
Atenas 23.73 37.98|1150 Império Biz;1174 Império Biz
Nicósia 33.36 35.17|1150 Império Biz;1174 Império Biz
Konya 32.48 37.87|1150 Sultanato de Rum;1174 Sultanato de Rum
Sivas 37.02 39.75|1173 Danismêndidas de Siv;1174 Sultanato de Rum
Kayseri 35.49 38.72|1168 Danismêndidas de Kay;1169 Sultanato de Rum
Tarsus 34.9 36.92|1151 Império Biz;1152 Principado Arm;1158 Império Biz
Urfa 38.79 37.16|1173 Império Zên;1174 Mosul
Ani 43.57 40.51|1160 Ani;1161 Reino da Geó;1164 Ani;1174 Reino da Geó
Tbilisi 44.8 41.7|1150 Reino da Geó;1174 Reino da Geó
Alepo 37.16 36.2|1173 Império Zên;1174 Alepo (zên
Damasco 36.3 33.51|1153 Emirado de Dam;1154 Império Zên;1174 Sultanato Aiú
Homs 36.72 34.73|1153 Império Zên;1174 Sultanato Aiú
Cairo 31.24 30.05|1170 Califado Fat;1171 Egito (Sal;1174 Sultanato Aiú
Jerusalém 35.23 31.78|1150 Reino de Jer;1174 Reino de Jer
Ascalão 34.57 31.67|1152 Califado Fat;1153 Reino de Jer
Bagdá 44.37 33.31|1151 Sultanato Sel;1152 Califado Abá
Mosul 43.13 36.34|1150 Mosul;1174 Mosul
Isfahan 51.67 32.65|1160 Sultanato Seljúcida do Iraque;1174 Sultanato Seljúcida do Iraque (sob
Nishapur 58.8 36.21|1152 Grande Império Sel;1153 Khorasan (Mah;1162 Emirado de Nis
Merv 61.83 37.6|1152 Grande Império Sel;1153 Oguzes;1156 Grande Império Sel;1157 Oguzes
Herat 62.2 34.35|1152 Grande Império Sel;1153 Herat (emi
Balkh 66.9 36.75|1152 Grande Império Sel;1153 Oguzes;1157 Khorasan (Mah;1162 Corásmia;1165 Balkh
Ghazni 68.42 33.55|1160 Império Gaz;1161 Oguzes;1173 Império Ghú
Samarcanda 66.97 39.65|1150 Canato Car;1174 Canato Car
Urgench 59.15 42.3|1155 Corásmia (Ats;1156 Corásmia (Il-;1172 Império Cor
Kashgar 75.99 39.47|1150 Kara Khi;1174 Kara Khi
Lahore 74.34 31.55|1150 Império Gaz;1174 Império Gaz
Délhi 77.21 28.65|1151 Tomaras;1152 Reino Cha
Ajmer 74.64 26.45|1150 Reino Cha;1174 Reino Cha
Patna 85.14 25.6|1161 Reino Pala;1162 Reino Gah
Ujjain 75.78 23.18|1150 Reino Sol;1174 Reino Sol
Kalyani 77.0 17.87|1156 Império Chaluk;1157 Kalachuris de Kal
Tripuri 79.84 23.13|1150 Kalachuris de Tri;1174 Kalachuris de Tri
Thanjavur 79.13 10.79|1150 Império Cho;1174 Império Cho
Polonnaruwa 81.0 7.94|1152 Reino de Polonnaruwa (Gaj;1153 Reino de Polonnaruwa (Par
Pagan 94.86 21.17|1150 Reino de Pag;1174 Reino de Pag
Angkor 103.87 13.41|1150 Império Khm;1174 Império Khm
Hanói 105.85 21.03|1150 Đại Việt (dinastia Lý;1174 Đại Việt (dinastia Lý
Hangzhou 120.16 30.25|1150 Dinastia Song;1174 Dinastia Song
Pequim 116.4 39.9|1150 Dinastia Jin;1174 Dinastia Jin
Hiraizumi 141.11 38.99|1150 Fujiwara;1174 Fujiwara
Sanaa 44.2 15.36|1173 Sanaa (ham;1174 Iêmen aiú
Zabid 43.32 14.19|1158 Zabid (naj;1159 Zabid (mah;1174 Iêmen aiú
Aden 45.03 12.8|1173 Áden;1174 Iêmen aiú
Marraquexe -8.0 31.63|1150 Califado Alm;1174 Califado Alm
Bugia 5.08 36.75|1151 Reino Ham;1152 Califado Alm
Túnis 10.17 36.8|1158 Túnis;1159 Califado Alm
Mahdia 11.03 35.5|1153 Reino da África (Rog;1154 Reino da África (Gui;1160 Califado Alm
Trípoli_da_Líbia 13.19 32.89|1153 Reino da África (Rog;1157 Reino da África (Gui;1158 Trípoli (Ban;1160 Califado Alm;1174 Trípoli e Gab
Lalibela 39.04 12.03|1150 Reino Zagwe;1174 Reino Zagwe
Koumbi_Saleh -7.97 15.77|1150 Império de Gana;1174 Império de Gana
Divriği 38.12 39.37|1150 Mengujek;1174 Mengujek
Multan 71.47 30.2|1150 Emirado de Multan;1174 Emirado de Multan
Évreux 1.15 49.02|1150 Império Ang;1162 Império Ang;1174 Império Ang
Copenhague 12.57 55.68|1150 Reino da Din;1162 Reino da Din;1174 Reino da Din
Burgos -3.7 42.34|1150 Reino de Castela;1162 Reino de Castela;1174 Reino de Castela
Vitória -2.67 42.85|1150 Reino de Navarra;1162 Reino de Navarra;1174 Reino de Navarra
Córdoba -4.78 37.89|1150 Califado Alm;1162 Califado Alm;1174 Califado Alm
Palma 2.65 39.57|1150 Ilhas Bal;1162 Ilhas Bal;1174 Ilhas Bal
Riga 24.11 56.95|1150 Livônios;1162 Livônios;1174 Livônios
Tartu 26.72 58.38|1150 Estonianos;1162 Estonianos;1174 Estonianos
Gdańsk 18.65 54.35|1150 Pomerélia;1162 Pomerélia;1174 Pomerélia
Vilnius 25.28 54.69|1150 Lituânia (duq;1162 Lituânia (duq;1174 Lituânia (duq
Vladimir 40.41 56.13|1150 Grão-Principado de Mos;1162 Grão-Principado de Mos;1174 Grão-Principado de Mos
Novgorod 31.27 58.52|1150 República de Nov;1162 República de Nov;1174 República de Nov
Bolgar 49.05 54.97|1150 Bulgária do Vol;1162 Bulgária do Vol;1174 Bulgária do Vol
Budapeste 19.04 47.5|1150 Reino da Hun;1162 Reino da Hun;1174 Reino da Hun
Varna 27.91 43.21|1150 Império Biz;1162 Império Biz;1174 Império Biz
Plovdiv 24.75 42.15|1150 Império Biz;1162 Império Biz;1174 Império Biz
Tessalônica 22.94 40.64|1150 Império Biz;1162 Império Biz;1174 Império Biz
Constantinopla 28.95 41.01|1150 Império Biz;1162 Império Biz;1174 Império Biz
Trebizonda 39.72 41.0|1150 Império Biz;1162 Império Biz;1174 Império Biz
Tabriz 46.29 38.08|1150 Atabeis;1162 Atabeis;1174 Atabeis
Trípoli_do_Líbano 35.85 34.44|1150 Condado de Trí;1162 Condado de Trí;1174 Condado de Trí
Antioquia 36.16 36.2|1150 Principado de Ant;1162 Principado de Ant;1174 Principado de Ant
Shiraz 52.53 29.6|1150 Fars;1162 Fars;1174 Fars
Kannauj 79.92 27.05|1150 Reino Gah;1162 Reino Gah;1174 Reino Gah
Patan 72.13 23.85|1150 Reino Sol;1162 Reino Sol;1174 Reino Sol
Halebidu 76.0 13.21|1150 Reino Hoy;1162 Reino Hoy;1174 Reino Hoy
Gaur 88.13 24.87|1150 Reino dos Sen;1162 Reino dos Sen;1174 Reino dos Sen
Yinchuan 106.23 38.49|1150 Xia Oci;1162 Xia Oci;1174 Xia Oci
Dali 100.16 25.7|1150 Reino de Dali;1162 Reino de Dali;1174 Reino de Dali
Kediri 112.0 -7.82|1150 Reino de Ked;1162 Reino de Ked;1174 Reino de Ked
Verona 10.99 45.44|1150 Comuna de Verona;1162 Comuna de Verona;1174 Comuna de Verona
Kuressaare 22.49 58.25|1150 Saaremaa;1162 Saaremaa;1174 Saaremaa
Sarai 47.5 47.2|1150 Cumânia;1162 Cumânia;1174 Cumânia
Kaifeng 114.3 34.8|1150 Dinastia Jin;1162 Dinastia Jin;1174 Dinastia Jin
Kaesong 126.55 37.97|1150 Reino de Gor;1162 Reino de Gor;1174 Reino de Gor
Fez -5.0 34.03|1150 Califado Alm;1162 Califado Alm;1174 Califado Alm
Trípoli 13.19 32.88|1150 Ifríquia;1162 Ifríquia;1174 Ifríquia
Faro -7.93 37.02|1150 Califado Alm;1162 Califado Alm;1174 Califado Alm
Kaliningrad 20.51 54.71|1150 Sambianos;1162 Sambianos;1174 Sambianos
Alamut 50.59 36.44|1150 Estado niz;1162 Estado niz;1174 Estado niz
Pyongyang 125.75 39.02|1150 Reino de Gor;1162 Reino de Gor;1174 Reino de Gor
Estocolmo 18.07 59.33|1150 Reino da Sué;1162 Reino da Sué;1174 Reino da Sué
Klagenfurt 14.31 46.62|1150 Caríntia e Car;1162 Caríntia e Car;1174 Caríntia e Car
Salônica 22.94 40.64|1150 Império de Nic;1162 Império de Nic;1174 Império de Nic
Ioannina 20.85 39.66|1150 Despotado do Épi;1162 Despotado do Épi;1174 Despotado do Épi
Ceuta -5.32 35.89|1150 Ceuta e Tân;1162 Ceuta e Tân;1174 Ceuta e Tân
Tunes 10.17 36.8|1150 Reino Haf;1162 Reino Haf;1174 Reino Haf
Seul 126.98 37.57|1150 Goryeo;1162 Goryeo;1174 Goryeo
Dambadeniya 80.15 7.37|1150 Reino de Dam;1162 Reino de Dam;1174 Reino de Dam
Bagan 94.87 21.17|1150 Reino de Pag;1162 Reino de Pag;1174 Reino de Pag
Innsbruck 11.4 47.27|1150 Tirol (Mei;1162 Tirol (Mei;1174 Tirol (Mei
Fuzhou 119.3 26.08|1150 Dinastia Song;1162 Dinastia Song;1174 Dinastia Song
Warangal 79.6 17.97|1150 Reino Kak;1162 Reino Kak;1174 Reino Kak
Daulatabad 75.21 19.94|1150 Reino Yad;1162 Reino Yad;1174 Reino Yad
Trenčín 18.04 48.89|1150 Reino da Hun;1162 Reino da Hun;1174 Reino da Hun
Oristano 8.6 39.9|1150 Juizado de Arb;1162 Juizado de Arb;1174 Juizado de Arb
Calais 1.86 50.95|1150 Reino da Fra;1162 Reino da Fra;1174 Reino da Fra
Abbeville 1.83 50.1|1150 Ponthieu;1162 Ponthieu;1174 Ponthieu
Perpignan 2.9 42.7|1150 Reino de Maiorca;1162 Reino de Maiorca;1174 Reino de Maiorca
Mostar 17.81 43.34|1150 Reino da Sér;1162 Reino da Sér;1174 Reino da Sér
Bursa 29.06 40.18|1150 Império Biz;1162 Império Biz;1174 Império Biz
Lausana_Moudon 6.8 46.67|1150 Baronia de Vaud;1162 Baronia de Vaud;1174 Baronia de Vaud
Bruxelas 4.35 50.85|1150 Ducado de Brabante (Jo;1162 Ducado de Brabante (Jo;1174 Ducado de Brabante (Jo
Świdnica 16.49 50.84|1150 Ducado de Świd;1162 Ducado de Świd;1174 Ducado de Świd
Freiburg 7.85 48.0|1150 Condado de Fre;1162 Condado de Fre;1174 Condado de Fre
Zurique 8.65 47.4|1150 Cidade Livre;1162 Cidade Livre;1174 Cidade Livre
Lüneburg 10.41 53.25|1150 Principado de Lün;1162 Principado de Lün;1174 Principado de Lün
Arnsberg 8.08 51.4|1150 Condado de Arn;1162 Condado de Arn;1174 Condado de Arn
Bergen 5.33 60.39|1150 Reino da Noruega (Mag;1162 Reino da Noruega (Mag;1174 Reino da Noruega (Mag
Visby 18.3 57.63|1150 Reino da Suécia;1162 Reino da Suécia;1174 Reino da Suécia
Gênova 8.93 44.41|1150 República de Gên;1162 República de Gên;1174 República de Gên
Pavia 9.16 45.19|1150 Pavia;1162 Pavia;1174 Pavia
Forlì 12.04 44.22|1150 Forlì;1162 Forlì;1174 Forlì
Viterbo 12.11 42.42|1150 Viterbo e;1162 Viterbo e;1174 Viterbo e
Volterra 10.86 43.4|1150 Comuna de Vol;1162 Comuna de Vol;1174 Comuna de Vol
Trieste 13.77 45.65|1150 Comuna de Tri;1162 Comuna de Tri;1174 Comuna de Tri
Barcelona 2.17 41.39|1150 Coroa de Ara;1162 Coroa de Ara;1174 Coroa de Ara
Ronda -5.17 36.74|1150 Sultanato Mer;1162 Sultanato Mer;1174 Sultanato Mer
Vidin 22.87 43.99|1150 Império Búl;1162 Império Búl;1174 Império Búl
Belgrado_Kragujevac 20.92 44.01|1150 Império Sér;1162 Império Sér;1174 Império Sér
Vlorë 19.49 40.47|1150 Império Sér;1162 Império Sér;1174 Império Sér
Edirne 26.55 41.68|1150 Império Biz;1162 Império Biz;1174 Império Biz
Bucareste 26.1 44.43|1150 Principado da Val;1162 Principado da Val;1174 Principado da Val
Suceava 26.25 47.65|1150 Moldávia (mar;1162 Moldávia (mar;1174 Moldávia (mar
Chernihiv 31.29 51.5|1150 Chernigov;1162 Chernigov;1174 Chernigov
Briansk 34.36 53.24|1150 Principado de Bri;1162 Principado de Bri;1174 Principado de Bri
Moscou 37.62 55.75|1150 Grão-Principado de Mos;1162 Grão-Principado de Mos;1174 Grão-Principado de Mos
Azov 39.42 47.11|1150 Horda de Ouro;1162 Horda de Ouro;1174 Horda de Ouro
Ancara 32.86 39.93|1150 Sultanato de Ere;1162 Sultanato de Ere;1174 Sultanato de Ere
Sis_Kozan 35.81 37.45|1150 Reino Armênio;1162 Reino Armênio;1174 Reino Armênio
Gorgan 54.43 36.84|1150 Khorasan;1162 Khorasan;1174 Khorasan
Sonargaon_Daca 90.4 23.75|1150 Bengala ori;1162 Bengala ori;1174 Bengala ori
Pandua_Gaur 88.13 24.95|1150 Bengala oci;1162 Bengala oci;1174 Bengala oci
Kanchipuram 79.7 12.83|1150 Tondaim;1162 Tondaim;1174 Tondaim
Thatta 67.92 24.75|1150 Sind (din;1162 Sind (din;1174 Sind (din
Ayutthaya_Suphan 100.12 14.47|1150 Reino de Sup;1162 Reino de Sup;1174 Reino de Sup
Lopburi 100.65 14.8|1150 Reino de Lav;1162 Reino de Lav;1174 Reino de Lav
Pinya_Ava 96.0 21.75|1150 Reino de Pin;1162 Reino de Pin;1174 Reino de Pin
Monywa 95.14 22.11|1150 Reino de Sag;1162 Reino de Sag;1174 Reino de Sag
Lhasa 91.1 29.65|1150 Tibete (Sak;1162 Tibete (Sak;1174 Tibete (Sak
Hamhung 127.54 39.92|1150 Império Yuan;1162 Império Yuan;1174 Império Yuan
Dongola 30.48 19.17|1150 Makúria;1162 Makúria;1174 Makúria
Timbuctu -3.0 16.77|1150 Império do Mali;1162 Império do Mali;1174 Império do Mali
Tenochtitlan -99.13 19.43|1150 *;1162 *;1174 *
Kunming 102.71 25.04|1150 Império Yuan;1162 Império Yuan;1174 Império Yuan
Brest -4.49 48.39|1150 Brest (Ing;1162 Brest (Ing;1174 Brest (Ing
Besançon_Dole 5.49 47.1|1150 Artois e;1162 Artois e;1174 Artois e
Arnhem 5.91 51.98|1150 Ducado de Gueldres;1162 Ducado de Gueldres;1174 Ducado de Gueldres
Jülich 6.36 50.92|1150 Ducado de Jül;1162 Ducado de Jül;1174 Ducado de Jül
Brno 16.61 49.2|1150 Margraviato da Mor;1162 Margraviato da Mor;1174 Margraviato da Mor
Erfurt_Gota 10.71 50.95|1150 Turíngia e;1162 Turíngia e;1174 Turíngia e
Malmö 13.0 55.6|1150 Castelos;1162 Castelos;1174 Castelos
Lochmaben -3.44 55.13|1150 Reino da Ing;1162 Reino da Ing;1174 Reino da Ing
Belluno 12.21 46.14|1150 Terras dos Hab;1162 Terras dos Hab;1174 Terras dos Hab
Pisa 10.4 43.72|1150 República de Pisa;1162 República de Pisa;1174 República de Pisa
Siena 11.33 43.32|1150 República de Siena;1162 República de Siena;1174 República de Siena
Perugia 12.39 43.11|1150 Comuna de Per;1162 Comuna de Per;1174 Comuna de Per
Corte 9.15 42.31|1150 Córsega;1162 Córsega;1174 Córsega
Nice 7.27 43.7|1150 Condado da Prov;1162 Condado da Prov;1174 Condado da Prov
Sófia 23.32 42.7|1150 Czarado da Bul;1162 Czarado da Bul;1174 Czarado da Bul
Prilep 21.55 41.35|1150 Reino de Pri;1162 Reino de Pri;1174 Reino de Pri
Kruševac 21.33 43.58|1150 Principado da Sérvia (Laz;1162 Principado da Sérvia (Laz;1174 Principado da Sérvia (Laz
Corfu 19.88 39.6|1150 Reino de Nápoles;1162 Reino de Nápoles;1174 Reino de Nápoles
Smolensk 32.05 54.78|1150 Principado de Smo;1162 Principado de Smo;1174 Principado de Smo
Nizhny_Novgorod 44.0 56.32|1150 Principado de Niz;1162 Principado de Niz;1174 Principado de Niz
Astracã_Sarai 47.0 47.2|1150 Horda;1162 Horda;1174 Horda
Sabzevar 57.68 36.21|1150 Sarbad;1162 Sarbad;1174 Sarbad
Goa 73.9 15.4|1150 Sultanato Bah;1162 Sultanato Bah;1174 Sultanato Bah
Yoshino 135.86 34.36|1150 Corte do Sul;1162 Corte do Sul;1174 Corte do Sul
Singapura 103.85 1.29|1150 Reino de Sin;1162 Reino de Sin;1174 Reino de Sin
Orléans 1.9 47.9|1150 Reino da Fra;1162 Reino da Fra;1174 Reino da Fra
Haia 4.31 52.08|1150 Holanda, Zelândia e Hainaut (W;1162 Holanda, Zelândia e Hainaut (W;1174 Holanda, Zelândia e Hainaut (W
Harlech -4.11 52.86|1150 Reino da Ing;1162 Reino da Ing;1174 Reino da Ing
Wittenberg 12.65 51.87|1150 Eleitorado da Sax;1162 Eleitorado da Sax;1174 Eleitorado da Sax
Dresden 13.74 51.05|1150 Margraviato de Mei;1162 Margraviato de Mei;1174 Margraviato de Mei
Kaunas 23.9 54.9|1150 Grão-Ducado da Lit;1162 Grão-Ducado da Lit;1174 Grão-Ducado da Lit
Udine 13.24 46.06|1150 Patriarcado de Aqu;1162 Patriarcado de Aqu;1174 Patriarcado de Aqu
Malaca 102.25 2.2|1150 Chefias mal;1162 Chefias mal;1174 Chefias mal
Texcoco -98.88 19.51|1150 Acolhuacan;1162 Acolhuacan;1174 Acolhuacan
Sassari 8.56 40.73|1150 Julgado;1162 Julgado;1174 Julgado
Alghero 8.32 40.56|1150 Coroa de Ara;1162 Coroa de Ara;1174 Coroa de Ara
Reims 4.03 49.25|1150 França (Hen;1162 França (Hen;1174 França (Hen
Le_Mans .2 48.0|1150 França (Hen;1162 França (Hen;1174 França (Hen
Ingolstadt 11.42 48.76|1150 Ducado da Baviera-Ing;1162 Ducado da Baviera-Ing;1174 Ducado da Baviera-Ing
Ravena 12.2 44.42|1150 Senhorio de Rav;1162 Senhorio de Rav;1174 Senhorio de Rav
İzmir 27.14 38.42|1150 Beilhique de Ayd;1162 Beilhique de Ayd;1174 Beilhique de Ayd
Cazã 49.1 55.79|1150 Horda de;1162 Horda de;1174 Horda de
Baçorá 47.8 30.48|1150 Jalaíridas;1162 Jalaíridas;1174 Jalaíridas
Cuttack 85.88 20.46|1150 Reino dos Gan;1162 Reino dos Gan;1174 Reino dos Gan
Jaffna 80.02 9.67|1150 Reino de Jaf;1162 Reino de Jaf;1174 Reino de Jaf
Mayapan -89.46 20.63|1150 Liga de May;1162 Liga de May;1174 Liga de May
Cusco -71.97 -13.52|1150 Reino de Cus;1162 Reino de Cus;1174 Reino de Cus
Calcídia 23.6 38.46|1150 República de Ven;1162 República de Ven;1174 República de Ven
Mitilene 26.55 39.1|1150 Senhorio de Les;1162 Senhorio de Les;1174 Senhorio de Les
Sinope 35.08 41.97|1150 Beilhique de Can;1162 Beilhique de Can;1174 Beilhique de Can
Alanya 32.0 36.55|1150 Beilhique de Ala;1162 Beilhique de Ala;1174 Beilhique de Ala
Jajce 17.27 44.34|1150 Reino da Bós;1162 Reino da Bós;1174 Reino da Bós
Caffa 35.38 45.03|1150 Gazária;1162 Gazária;1174 Gazária
Mangup 33.81 44.6|1150 Principado de The;1162 Principado de The;1174 Principado de The
Kilia 29.26 45.45|1150 Principado da Val;1162 Principado da Val;1174 Principado da Val
Yaroslavl 39.89 57.63|1150 Principado de Yar;1162 Principado de Yar;1174 Principado de Yar
Rostov 39.41 57.19|1150 Principado de Ros;1162 Principado de Ros;1174 Principado de Ros
Chojnice 17.56 53.7|1150 Estado da Ord;1162 Estado da Ord;1174 Estado da Ord
Malbork 19.03 54.04|1150 Estado da Ord;1162 Estado da Ord;1174 Estado da Ord
Königsberg 20.51 54.71|1150 Estado da Ord;1162 Estado da Ord;1174 Estado da Ord
Celje 15.27 46.23|1150 Condado de Cil;1162 Condado de Cil;1174 Condado de Cil
Kiel 10.13 54.32|1150 Schleswig;1162 Schleswig;1174 Schleswig
Kirkwall -2.96 58.98|1150 Dinamarca;1162 Dinamarca;1174 Dinamarca
Bayonne -1.47 43.49|1150 Guiena;1162 Guiena;1174 Guiena
Auch .58 43.65|1150 Condado de Arm;1162 Condado de Arm;1174 Condado de Arm
Perpinhã 2.9 42.7|1150 Coroa de Ara;1162 Coroa de Ara;1174 Coroa de Ara
Tânger -5.81 35.77|1150 Sultanato Mer;1162 Sultanato Mer;1174 Sultanato Mer
Cesena 12.24 44.14|1150 Senhorio de Ces;1162 Senhorio de Ces;1174 Senhorio de Ces
Famagusta 33.94 35.12|1150 Famagusta;1162 Famagusta;1174 Famagusta
Junagadh 70.46 21.52|1150 Junagadh;1162 Junagadh;1174 Junagadh
Quy Nhơn 109.0 13.85|1150 Champa;1162 Champa;1174 Champa
Taizz 44.02 13.58|1150 Sultanato Ras;1162 Sultanato Ras;1174 Sultanato Ras
Tombuctu -3.0 16.77|1150 Tuaregues;1162 Tuaregues;1174 Tuaregues
Djenné -4.55 13.9|1150 Reino de Dje;1162 Reino de Dje;1174 Reino de Dje
Tlaxcala -98.24 19.32|1150 Tlax;1162 Tlax;1174 Tlax
Breslávia 17.03 51.11|1150 Reino da Boêmia;1162 Reino da Boêmia;1174 Reino da Boêmia
Nancy 6.18 48.69|1150 Ducado da Lorena;1162 Ducado da Lorena;1174 Ducado da Lorena
Toro -5.39 41.52|1150 Coroa de Castela;1162 Coroa de Castela;1174 Coroa de Castela
Taraz 71.4 42.9|1150 Mogulistão;1162 Mogulistão;1174 Mogulistão
Oujda -1.9 34.68|1150 Sultanato Merínida;1162 Sultanato Merínida;1174 Sultanato Merínida
Zaqatala 46.65 41.62|1150 Reino da Geórgia;1162 Reino da Geórgia;1174 Reino da Geórgia
Cherdyn 56.48 60.4|1150 Grande Perm;1162 Grande Perm;1174 Grande Perm
Sudak 34.97 44.85|1150 Gazária (colônias genovesas);1162 Gazária (colônias genovesas);1174 Gazária (colônias genovesas)
Balaklava 33.6 44.52|1150 Gazária (colônias genovesas);1162 Gazária (colônias genovesas);1174 Gazária (colônias genovesas)
Kerch 36.47 45.35|1150 Gazária (colônias genovesas);1162 Gazária (colônias genovesas);1174 Gazária (colônias genovesas)
Veliky_Ustyug 46.3 60.76|1150 Ustyug (Dmitri Shemyaka);1162 Ustyug (Dmitri Shemyaka);1174 Ustyug (Dmitri Shemyaka)
Kandahar 65.71 31.61|1150 Sultanato Timúrida de Herat;1162 Sultanato Timúrida de Herat;1174 Sultanato Timúrida de Herat
Bukhara 64.42 39.77|1150 Samarcanda (timúrida Abdullah);1162 Samarcanda (timúrida Abdullah);1174 Samarcanda (timúrida Abdullah)
Tasquente 69.28 41.31|1150 Samarcanda (timúrida Abdullah);1162 Samarcanda (timúrida Abdullah);1174 Samarcanda (timúrida Abdullah)
Hami 93.51 42.83|1150 Mogulistão;1162 Mogulistão;1174 Mogulistão
Tashkent 69.25 41.3|1150 Samarcanda (timúrida Abdullah);1162 Samarcanda (timúrida Abdullah);1174 Samarcanda (timúrida Abdullah)
Yverdon 6.64 46.78|1150 Ducado de Saboia;1162 Ducado de Saboia;1174 Ducado de Saboia
Venlo 6.17 51.37|1150 Estado Borgonhês (Filipe, o Bom);1162 Estado Borgonhês (Filipe, o Bom);1174 Estado Borgonhês (Filipe, o Bom)
Bautzen 14.42 51.18|1150 Reino da Boêmia;1162 Reino da Boêmia;1174 Reino da Boêmia
Demak 110.64 -6.89|1150 Império Majapahit;1162 Império Majapahit;1174 Império Majapahit
Antuérpia 4.4 51.22|1150 Estado Borgonhês (Filipe, o Bom);1162 Estado Borgonhês (Filipe, o Bom);1174 Estado Borgonhês (Filipe, o Bom)
Cambrai 3.24 50.18|1150 Estado Borgonhês (Filipe, o Bom);1162 Estado Borgonhês (Filipe, o Bom);1174 Estado Borgonhês (Filipe, o Bom)
Breda_NL 4.78 51.59|1150 Estado Borgonhês (Filipe, o Bom);1162 Estado Borgonhês (Filipe, o Bom);1174 Estado Borgonhês (Filipe, o Bom)
Amsterdã 4.9 52.37|1150 Estado Borgonhês (Filipe, o Bom);1162 Estado Borgonhês (Filipe, o Bom);1174 Estado Borgonhês (Filipe, o Bom)
Semarang 110.42 -7.1|1150 Império Majapahit;1162 Império Majapahit;1174 Império Majapahit
Bergen_op_Zoom 4.29 51.49|1150 Estado Borgonhês (Filipe, o Bom);1162 Estado Borgonhês (Filipe, o Bom);1174 Estado Borgonhês (Filipe, o Bom)
Yogyakarta 110.36 -7.8|1150 Império Majapahit;1162 Império Majapahit;1174 Império Majapahit
Bois-le-Duc 5.3 51.69|1150 Estado Borgonhês (Filipe, o Bom);1162 Estado Borgonhês (Filipe, o Bom);1174 Estado Borgonhês (Filipe, o Bom)
Montmédy 5.37 49.52|1150 Estado Borgonhês (Filipe, o Bom);1162 Estado Borgonhês (Filipe, o Bom);1174 Estado Borgonhês (Filipe, o Bom)
Ypres 2.88 50.85|1150 Estado Borgonhês (Filipe, o Bom);1162 Estado Borgonhês (Filipe, o Bom);1174 Estado Borgonhês (Filipe, o Bom)
Odawara 139.15 35.26|1150 *Japão (xogunato Ashikaga);1162 *Japão (xogunato Ashikaga);1174 *Japão (xogunato Ashikaga)
Van 43.38 38.5|1150 Qara Qoyunlu (Ovelha Negra);1162 Qara Qoyunlu (Ovelha Negra);1174 Qara Qoyunlu (Ovelha Negra)
Mashhad 59.6 36.3|1150 Sultanato Tim;1162 Sultanato Tim;1174 Sultanato Tim
Erevan 44.51 40.18|1150 Qara Qoyunlu (Ovelha Negra);1162 Qara Qoyunlu (Ovelha Negra);1174 Qara Qoyunlu (Ovelha Negra)
Cabul 69.17 34.53|1150 Sultanato Timúrida de Herat;1162 Sultanato Timúrida de Herat;1174 Sultanato Timúrida de Herat
Samarkand 66.96 39.65|1150 Samarcanda;1162 Samarcanda;1174 Samarcanda
Andijan 72.34 40.78|1150 Samarcanda (timúrida Abdullah);1162 Samarcanda (timúrida Abdullah);1174 Samarcanda (timúrida Abdullah)
Áden 45.03 12.79|1150 Sultanato Rassúlida do Iêmen;1162 Sultanato Rassúlida do Iêmen;1174 Sultanato Rassúlida do Iêmen
Moca 43.25 13.32|1150 Sultanato Rassúlida do Iêmen;1162 Sultanato Rassúlida do Iêmen;1174 Sultanato Rassúlida do Iêmen
Kirkuk 44.39 35.47|1150 Qara Qoyunlu (Ovelha Negra);1162 Qara Qoyunlu (Ovelha Negra);1174 Qara Qoyunlu (Ovelha Negra)
Erivã 44.51 40.18|1150 Qara Qoyunlu (Ovelha Negra);1162 Qara Qoyunlu (Ovelha Negra);1174 Qara Qoyunlu (Ovelha Negra)
Kapan 46.41 39.2|1150 Qara Qoyunlu (Ovelha Negra);1162 Qara Qoyunlu (Ovelha Negra);1174 Qara Qoyunlu (Ovelha Negra)
Tóquio 139.69 35.69|1150 *Japão (xogunato Ashikaga);1162 *Japão (xogunato Ashikaga);1174 *Japão (xogunato Ashikaga)
Ardabil 48.29 38.25|1150 Qara Qoyunlu (Ovelha Negra);1162 Qara Qoyunlu (Ovelha Negra);1174 Qara Qoyunlu (Ovelha Negra)
Klaipėda 21.13 55.71|1150 Estado da Ordem Teutônica;1162 Estado da Ordem Teutônica;1174 Estado da Ordem Teutônica
Teerã 51.40 35.69|1150 Pérsia central (timúrida Muhammad);1162 Pérsia central (timúrida Muhammad);1174 Pérsia central (timúrida Muhammad)
Hetauda 85.03 27.43|1150 Chefias do Terai central (Nepal);1162 Chefias do Terai central (Nepal);1174 Chefias do Terai central (Nepal)
Saluzzo 7.49 44.65|1150 Marquesado de Sal;1162 Marquesado de Sal;1174 Marquesado de Sal
Shaki 47.17 41.2|1150 Shaki (senhores locais);1162 Shaki (senhores locais);1174 Shaki (senhores locais)
Arzila -6.03 35.46|1150 Sultanato Merínida;1162 Sultanato Merínida;1174 Sultanato Merínida
Gifu 136.76 35.42|1150 *Japão (xogunato Ashikaga);1162 *Japão (xogunato Ashikaga);1174 *Japão (xogunato Ashikaga)
Bharatpur 77.49 27.22|1150 Sultanato de Délhi (dinastia Sayyid);1162 Sultanato de Délhi (dinastia Sayyid);1174 Sultanato de Délhi (dinastia Sayyid)
Delhi 77.21 28.65|1150 Sultanato de Délhi (dinastia Sayyid);1162 Sultanato de Délhi (dinastia Sayyid);1174 Sultanato de Délhi (dinastia Sayyid)
Agra 78.02 27.18|1150 Sultanato de Délhi (dinastia Sayyid);1162 Sultanato de Délhi (dinastia Sayyid);1174 Sultanato de Délhi (dinastia Sayyid)
Bareilly 79.42 28.36|1150 Sultanato de Délhi (dinastia Sayyid);1162 Sultanato de Délhi (dinastia Sayyid);1174 Sultanato de Délhi (dinastia Sayyid)
Rampur 79.03 28.81|1150 Sultanato de Délhi (dinastia Sayyid);1162 Sultanato de Délhi (dinastia Sayyid);1174 Sultanato de Délhi (dinastia Sayyid)
Patiala 76.39 30.34|1150 Punjab (Bahlul Lodi);1162 Punjab (Bahlul Lodi);1174 Punjab (Bahlul Lodi)
Surabaya 112.74 -7.26|1150 Império Majapahit;1162 Império Majapahit;1174 Império Majapahit
Pilsen 13.38 49.75|1150 Reino da Boêmia;1162 Reino da Boêmia;1174 Reino da Boêmia
Salé -6.8 34.04|1150 Sultanato Merínida;1162 Sultanato Merínida;1174 Sultanato Merínida
Tétouan -5.4 35.55|1150 Sultanato Merínida;1162 Sultanato Merínida;1174 Sultanato Merínida
Rabat -6.83 34.0|1150 Sultanato Merínida;1162 Sultanato Merínida;1174 Sultanato Merínida
Mehdia -6.65 34.26|1150 Sultanato Merínida;1162 Sultanato Merínida;1174 Sultanato Merínida
Malang 112.63 -7.98|1150 Império Majapahit;1162 Império Majapahit;1174 Império Majapahit
Surabaia 112.7 -7.3|1150 Império Majapahit;1162 Império Majapahit;1174 Império Majapahit
Kulmbach 11.45 50.11|1150 Margraviato de Brandemburgo-Kulm;1162 Margraviato de Brandemburgo-Kulm;1174 Margraviato de Brandemburgo-Kulm
Kyoto 135.77 35.01|1150 *Japão (xogunato Ashikaga);1162 *Japão (xogunato Ashikaga);1174 *Japão (xogunato Ashikaga)
Yamaguchi 131.47 34.18|1150 *Japão (xogunato Ashikaga);1162 *Japão (xogunato Ashikaga);1174 *Japão (xogunato Ashikaga)
Nagoya 136.9 35.18|1150 *Japão (xogunato Ashikaga);1162 *Japão (xogunato Ashikaga);1174 *Japão (xogunato Ashikaga)
Fukui 136.22 36.06|1150 *Japão (xogunato Ashikaga);1162 *Japão (xogunato Ashikaga);1174 *Japão (xogunato Ashikaga)
Shizuoka 138.38 34.98|1150 *Japão (xogunato Ashikaga);1162 *Japão (xogunato Ashikaga);1174 *Japão (xogunato Ashikaga)
Matsue 133.05 35.47|1150 *Japão (xogunato Ashikaga);1162 *Japão (xogunato Ashikaga);1174 *Japão (xogunato Ashikaga)
Moers 6.63 51.45|1150 Condado de Moers;1162 Condado de Moers;1174 Condado de Moers
Bayreuth 11.58 49.95|1150 Margraviato de Brandemburgo-Kulmbach;1162 Margraviato de Brandemburgo-Kulmbach;1174 Margraviato de Brandemburgo-Kulmbach
Elbląg 19.4 54.15|1150 Estado da Ordem Teutônica;1162 Estado da Ordem Teutônica;1174 Estado da Ordem Teutônica
Tobolsk 68.25 58.2|1150 Canato de Tiumen (Abu'l-Khayr);1162 Canato de Tiumen (Abu'l-Khayr);1174 Canato de Tiumen (Abu'l-Khayr)
Kagoshima 130.56 31.6|1150 *Japão (xogunato Ashikaga);1162 *Japão (xogunato Ashikaga);1174 *Japão (xogunato Ashikaga)
Emden 7.21 53.37|1150 Frísia Oriental (casa Cirksena);1162 Frísia Oriental (casa Cirksena);1174 Frísia Oriental (casa Cirksena)
Inverness -4.25 57.47|1150 Senhorio das Ilhas (MacDonald);1162 Senhorio das Ilhas (MacDonald);1174 Senhorio das Ilhas (MacDonald)
Nha_Trang 109.17 12.25|1150 Champa;1162 Champa;1174 Champa
Chittagong 91.83 22.35|1150 Sultanato de Bengala (dinastia Ilyas Sha;1162 Sultanato de Bengala (dinastia Ilyas Sha;1174 Sultanato de Bengala (dinastia Ilyas Sha
Podgorica 19.26 42.44|1150 Despotado da Sérvia;1162 Despotado da Sérvia;1174 Despotado da Sérvia
Turku 22.27 60.45|1150 Reino da Suécia (Carlos Knutsson);1162 Reino da Suécia (Carlos Knutsson);1174 Reino da Suécia (Carlos Knutsson)
Helsinque 24.94 60.17|1150 Reino da Suécia (Carlos Knutsson);1162 Reino da Suécia (Carlos Knutsson);1174 Reino da Suécia (Carlos Knutsson)
Savonlinna 28.88 61.87|1150 Reino da Suécia (Carlos Knutsson);1162 Reino da Suécia (Carlos Knutsson);1174 Reino da Suécia (Carlos Knutsson)
Kragujevac 20.92 44.02|1150 Despotado da Sérvia;1162 Despotado da Sérvia;1174 Despotado da Sérvia
Petropavl 69.15 54.0|1150 Canato Uzbeque (Abu'l-Khayr);1162 Canato Uzbeque (Abu'l-Khayr);1174 Canato Uzbeque (Abu'l-Khayr)
Aktobe 57.2 50.28|1150 Canato Uzbeque (Abu'l-Khayr);1162 Canato Uzbeque (Abu'l-Khayr);1174 Canato Uzbeque (Abu'l-Khayr)
Kyzylorda 65.5 44.85|1150 Canato Uzbeque (Abu'l-Khayr);1162 Canato Uzbeque (Abu'l-Khayr);1174 Canato Uzbeque (Abu'l-Khayr)
Baikonur 63.38 45.98|1150 Canato Uzbeque (Abu'l-Khayr);1162 Canato Uzbeque (Abu'l-Khayr);1174 Canato Uzbeque (Abu'l-Khayr)
Istambul 28.98 41.01|1150 Império Bizantino;1162 Império Bizantino;1174 Império Bizantino
Kutaisi 42.7 42.25|1150 Reino da Geórgia;1162 Reino da Geórgia;1174 Reino da Geórgia
Jolo 121.0 6.05|1150 *Reinos e sultanatos locais;1162 *Reinos e sultanatos locais;1174 *Reinos e sultanatos locais
Vyatka 49.66 58.6|1150 Terra de Vya;1162 Terra de Vya;1174 Terra de Vya
Pskov 28.33 57.82|1150 República de Psk;1162 República de Psk;1174 República de Psk
Akkerman 30.35 46.2|1150 Principado da Mol;1162 Principado da Mol;1174 Principado da Mol
Lienz 12.77 46.83|1150 Condado de Gor;1162 Condado de Gor;1174 Condado de Gor
Buda 19.04 47.5|1150 Reino da Hun;1162 Reino da Hun;1174 Reino da Hun
Stuttgart 9.18 48.78|1150 Condado de Wür;1162 Condado de Wür;1174 Condado de Wür
Islay -6.2 55.75|1150 Senhorio das;1162 Senhorio das;1174 Senhorio das
Saragoça -0.88 41.65|1150 Coroa de Ara;1162 Coroa de Ara;1174 Coroa de Ara
Málaga -4.42 36.72|1150 Emirado de Gra;1162 Emirado de Gra;1174 Emirado de Gra
Las Palmas -15.45 28.1|1150 Canárias (gua;1162 Canárias (gua;1174 Canárias (gua
Tenerife -16.55 28.35|1150 Canárias (gua;1162 Canárias (gua;1174 Canárias (gua
Cremona 10.02 45.13|1150 Ducado de Milão (Sfo;1162 Ducado de Milão (Sfo;1174 Ducado de Milão (Sfo
Rovigo 11.79 45.07|1150 Ducado de;1162 Ducado de;1174 Ducado de
Rimini 12.57 44.06|1150 Senhorio de Rim;1162 Senhorio de Rim;1174 Senhorio de Rim
Otranto 18.49 40.15|1150 Reino de Náp;1162 Reino de Náp;1174 Reino de Náp
Lepanto 21.83 38.39|1150 República de Ven;1162 República de Ven;1174 República de Ven
Modon 21.7 36.85|1150 República de Ven;1162 República de Ven;1174 República de Ven
Cefalônia 20.55 38.2|1150 Condado Pal;1162 Condado Pal;1174 Condado Pal
Shkodër 19.51 42.07|1150 República de Ven;1162 República de Ven;1174 República de Ven
Cetinje 18.92 42.39|1150 Principado da Zet;1162 Principado da Zet;1174 Principado da Zet
Jaunpur 82.68 25.75|1150 Sultanato de Jau;1162 Sultanato de Jau;1174 Sultanato de Jau
Bidar 77.52 17.91|1150 Sultanato Bah;1162 Sultanato Bah;1174 Sultanato Bah
Champaner 73.53 22.48|1150 Reino de Cham;1162 Reino de Cham;1174 Reino de Cham
Catmandu 85.32 27.71|1150 Reino Mal;1162 Reino Mal;1174 Reino Mal
Songhai 0.04 16.27|1150 Império Son;1162 Império Son;1174 Império Son
Tenochtitlán -99.13 19.43|1150 Império Ast;1162 Império Ast;1174 Império Ast
Bishkek 74.6 42.87|1150 Mogulistão;1162 Mogulistão;1174 Mogulistão
Yining 81.3 43.9|1150 Mogulistão;1162 Mogulistão;1174 Mogulistão
Derbent 48.29 42.06|1150 Xirvan;1162 Xirvan;1174 Xirvan
Leeuwarden 5.8 53.2|1150 Frísia (com;1162 Frísia (com;1174 Frísia (com
Cetinje 18.92 42.39|1150 Principado da Zeta;1162 Principado da Zeta;1174 Principado da Zeta
Samarinda 117.1 -0.5|1150 Reino de Kutai;1162 Reino de Kutai;1174 Reino de Kutai
Vladikavkaz 44.68 43.02|1150 Ossétia;1162 Ossétia;1174 Ossétia
Makhachkala 47.4 42.98|1150 Chechênia e Dag;1162 Chechênia e Dag;1174 Chechênia e Dag
Chania 24.02 35.5|1150 República de Veneza;1162 República de Veneza;1174 República de Veneza
Heraklion 25.14 35.33|1150 República de Veneza;1162 República de Veneza;1174 República de Veneza
Marib 45.32 15.46|1150 Tribos árabes;1162 Tribos árabes;1174 Tribos árabes
Voznesensk 31.33 47.57|1150 Campos Selvagens;1162 Campos Selvagens;1174 Campos Selvagens
Artvin 41.82 41.18|1150 Atabegado de Samtskhe;1162 Atabegado de Samtskhe;1174 Atabegado de Samtskhe
Batumi 41.68 41.62|1150 Principado da Gúria;1162 Principado da Gúria;1174 Principado da Gúria
Perm 56.25 58.0|1150 Bashkíria;1162 Bashkíria;1174 Bashkíria
Taghaza -5.0 23.6|1150 Tribos mouras;1162 Tribos mouras;1174 Tribos mouras
Finale 8.34 44.17|1150 Marquesado de Finale;1162 Marquesado de Finale;1174 Marquesado de Finale
Stavropol 42.0 45.05|1150 Grande Horda;1162 Grande Horda;1174 Grande Horda
Bela 66.3 26.23|1150 Chefias brahuis;1162 Chefias brahuis;1174 Chefias brahuis
Messina 15.55 38.19|1150 Coroa de Ara;1162 Coroa de Ara;1174 Coroa de Ara
Trapani 12.55 38.0|1150 Coroa de Ara;1162 Coroa de Ara;1174 Coroa de Ara
Bakhchisarai 33.86 44.75|1150 Canato da Cri;1162 Canato da Cri;1174 Canato da Cri
Budva 18.86 42.3|1150 República de Ven;1162 República de Ven;1174 República de Ven
Pau -0.37 43.3|1150 Béarn;1162 Béarn;1174 Béarn
Saint-Jean-Pied-de-Port -1.24 43.16|1150 Reino de Navarra;1162 Reino de Navarra;1174 Reino de Navarra
Brindisi 17.94 40.63|1150 Reino de Nápoles (dinastia de Aragão);1162 Reino de Nápoles (dinastia de Aragão);1174 Reino de Nápoles (dinastia de Aragão)
Guwahati 91.74 26.14|1150 Reino de Kamata (Khen);1162 Reino de Kamata (Khen);1174 Reino de Kamata (Khen)
Mortara 8.74 45.25|1150 Ducado de Milão (Sforza);1162 Ducado de Milão (Sforza);1174 Ducado de Milão (Sforza)
Alessandria 8.61 44.91|1150 Ducado de Milão (Sforza);1162 Ducado de Milão (Sforza);1174 Ducado de Milão (Sforza)
Novara 8.62 45.45|1150 Ducado de Milão (Sforza);1162 Ducado de Milão (Sforza);1174 Ducado de Milão (Sforza)
Vigevano 8.86 45.32|1150 Ducado de Milão (Sforza);1162 Ducado de Milão (Sforza);1174 Ducado de Milão (Sforza)
Cooch_Behar 89.45 26.32|1150 Reino de Kamata (Khen);1162 Reino de Kamata (Khen);1174 Reino de Kamata (Khen)
Sondrio 9.87 46.17|1150 Ducado de Milão (Sforza);1162 Ducado de Milão (Sforza);1174 Ducado de Milão (Sforza)
Hyderabad 78.47 17.38|1150 Sultanato Bahmânida;1162 Sultanato Bahmânida;1174 Sultanato Bahmânida
Hyderabad_Decão 78.47 17.38|1150 Sultanato Bahmânida;1162 Sultanato Bahmânida;1174 Sultanato Bahmânida
Bari 16.87 41.1|1150 Reino de Nápoles (dinastia de Aragão);1162 Reino de Nápoles (dinastia de Aragão);1174 Reino de Nápoles (dinastia de Aragão)
La_Valletta 14.43 35.89|1150 Coroa de Aragão;1162 Coroa de Aragão;1174 Coroa de Aragão
Weimar 11.33 50.98|1150 Landgraviato da Turíngia (Guilherme III);1162 Landgraviato da Turíngia (Guilherme III);1174 Landgraviato da Turíngia (Guilherme III)
Dhaka_Gaur 88.14 25.0|1150 Sultanato de Bengala (dinastia Ilyas Sha;1162 Sultanato de Bengala (dinastia Ilyas Sha;1174 Sultanato de Bengala (dinastia Ilyas Sha
Daca 90.41 23.81|1150 Sultanato de Bengala (dinastia Ilyas Sha;1162 Sultanato de Bengala (dinastia Ilyas Sha;1174 Sultanato de Bengala (dinastia Ilyas Sha
Hooghly 88.39 22.9|1150 Sultanato de Bengala (dinastia Ilyas Sha;1162 Sultanato de Bengala (dinastia Ilyas Sha;1174 Sultanato de Bengala (dinastia Ilyas Sha
Prome 95.22 18.82|1150 Reino de Ava;1162 Reino de Ava;1174 Reino de Ava
Murshidabad 88.27 24.18|1150 Sultanato de Bengala (dinastia Ilyas Sha;1162 Sultanato de Bengala (dinastia Ilyas Sha;1174 Sultanato de Bengala (dinastia Ilyas Sha
Midnapore 87.32 22.42|1150 Sultanato de Bengala (dinastia Ilyas Sha;1162 Sultanato de Bengala (dinastia Ilyas Sha;1174 Sultanato de Bengala (dinastia Ilyas Sha
Altenburg 12.43 50.99|1150 Landgraviato da Turíngia (Guilherme III);1162 Landgraviato da Turíngia (Guilherme III);1174 Landgraviato da Turíngia (Guilherme III)
Gota 10.7 50.95|1150 Landgraviato da Turíngia (Guilherme III);1162 Landgraviato da Turíngia (Guilherme III);1174 Landgraviato da Turíngia (Guilherme III)
Farrukhabad 79.58 27.40|1150 Sultanato de Jaunpur (Sharqi);1162 Sultanato de Jaunpur (Sharqi);1174 Sultanato de Jaunpur (Sharqi)
Lucknow 80.95 26.85|1150 Sultanato de Jaunpur (Sharqi);1162 Sultanato de Jaunpur (Sharqi);1174 Sultanato de Jaunpur (Sharqi)
Varanasi 83.0 25.32|1150 Sultanato de Jaunpur (Sharqi);1162 Sultanato de Jaunpur (Sharqi);1174 Sultanato de Jaunpur (Sharqi)
Dorogobuzh 33.3 54.91|1150 Grão-Ducado da Lituânia;1162 Grão-Ducado da Lituânia;1174 Grão-Ducado da Lituânia
Starodub 32.77 52.59|1150 Grão-Ducado da Lituânia;1162 Grão-Ducado da Lituânia;1174 Grão-Ducado da Lituânia
Baturyn 32.88 51.34|1150 Grão-Ducado da Lituânia;1162 Grão-Ducado da Lituânia;1174 Grão-Ducado da Lituânia
Hlukhiv 33.91 51.68|1150 Grão-Ducado da Lituânia;1162 Grão-Ducado da Lituânia;1174 Grão-Ducado da Lituânia
São_Petersburgo 30.35 59.93|1150 República de Novgorod;1162 República de Novgorod;1174 República de Novgorod
Merano 11.16 46.67|1150 Tirol e Áustria Anterior (Sigismundo);1162 Tirol e Áustria Anterior (Sigismundo);1174 Tirol e Áustria Anterior (Sigismundo)
Ahmadnagar 74.74 19.1|1150 Sultanato Bahmânida;1162 Sultanato Bahmânida;1174 Sultanato Bahmânida
Kuwait 47.98 29.37|1150 Costa do Cuaite (tribos árabes);1162 Costa do Cuaite (tribos árabes);1174 Costa do Cuaite (tribos árabes)
Port_of_Spain -61.51 10.65|1150 Povos indígenas;1162 Povos indígenas;1174 Povos indígenas
Cirebon 108.56 -6.71|1150 Reino da Sunda (Pajajaran);1162 Reino da Sunda (Pajajaran);1174 Reino da Sunda (Pajajaran)
Port-de-Paix -72.83 19.92|1150 Hispaniola (cacicados taínos);1162 Hispaniola (cacicados taínos);1174 Hispaniola (cacicados taínos)
Cap-Haïtien -72.2 19.76|1150 Hispaniola (cacicados taínos);1162 Hispaniola (cacicados taínos);1174 Hispaniola (cacicados taínos)
Porto_Príncipe -72.34 18.54|1150 Hispaniola (cacicados taínos);1162 Hispaniola (cacicados taínos);1174 Hispaniola (cacicados taínos)
Pune 73.86 18.52|1150 Sultanato Bahmânida;1162 Sultanato Bahmânida;1174 Sultanato Bahmânida
Nashik 73.79 20.0|1150 Sultanato Bahmânida;1162 Sultanato Bahmânida;1174 Sultanato Bahmânida
Raigad 73.44 18.23|1150 Sultanato Bahmânida;1162 Sultanato Bahmânida;1174 Sultanato Bahmânida
Porto_Longone 10.4 42.77|1150 Coroa de Aragão;1162 Coroa de Aragão;1174 Coroa de Aragão
Golmud 94.9 36.4|1150 Kokonor (tibetanos e mongóis locais);1162 Kokonor (tibetanos e mongóis locais);1174 Kokonor (tibetanos e mongóis locais)
Lefkada 20.7 38.75|1150 Condado Palatino de Cefalônia e Zacinto ;1162 Condado Palatino de Cefalônia e Zacinto ;1174 Condado Palatino de Cefalônia e Zacinto 
Urga 106.9 47.92|1150 Yuan do Norte (mongóis do norte);1162 Yuan do Norte (mongóis do norte);1174 Yuan do Norte (mongóis do norte)
Madri -3.7 40.42|1150 Coroa de Castela;1162 Coroa de Castela;1174 Coroa de Castela
Lêucade 20.7 38.83|1150 Condado Palatino de Cefalônia e Zacinto ;1162 Condado Palatino de Cefalônia e Zacinto ;1174 Condado Palatino de Cefalônia e Zacinto 
Mahón 4.26 39.88|1150 Coroa de Aragão;1162 Coroa de Aragão;1174 Coroa de Aragão
Orbetello 11.21 42.46|1150 Coroa de Aragão;1162 Coroa de Aragão;1174 Coroa de Aragão
Imotski 17.21 43.45|1150 Reino da Hungria;1162 Reino da Hungria;1174 Reino da Hungria
San_Sebastián -1.98 43.32|1150 Coroa de Castela;1162 Coroa de Castela;1174 Coroa de Castela
Sambalpur 83.97 21.47|1150 Reino de Patna (chauhans);1162 Reino de Patna (chauhans);1174 Reino de Patna (chauhans)
Balangir 83.49 20.72|1150 Reino de Patna (chauhans);1162 Reino de Patna (chauhans);1174 Reino de Patna (chauhans)
Nsawam -0.35 5.81|1150 Acãs de Akwamu (chefias);1162 Acãs de Akwamu (chefias);1174 Acãs de Akwamu (chefias)
Nagpur 79.09 21.15|1150 Chefias gonds de Deogarh;1162 Chefias gonds de Deogarh;1174 Chefias gonds de Deogarh
Katmandu 85.32 27.71|1150 Reino Malla (Yaksha Malla);1162 Reino Malla (Yaksha Malla);1174 Reino Malla (Yaksha Malla)
Kherson 32.61 46.64|1150 Campos Selvagens (estepe);1162 Campos Selvagens (estepe);1174 Campos Selvagens (estepe)
Santo_Domingo -69.9 18.48|1150 Hispaniola (cacicados taínos);1162 Hispaniola (cacicados taínos);1174 Hispaniola (cacicados taínos)
Varsóvia 21.01 52.23|1150 Ducado da Mas;1162 Ducado da Mas;1174 Ducado da Mas
Durazzo 19.46 41.33|1150 República de Ven;1162 República de Ven;1174 República de Ven
Faenza 11.88 44.29|1150 Faenza;1162 Faenza;1174 Faenza
Módena 10.93 44.65|1150 Ducado de;1162 Ducado de;1174 Ducado de
Tournai 3.39 50.61|1150 Reino da França;1162 Reino da França;1174 Reino da França
Groninga 6.57 53.22|1150 Groninga e;1162 Groninga e;1174 Groninga e
Utrecht 5.12 52.09|1150 Principado-Bispado de Utr;1162 Principado-Bispado de Utr;1174 Principado-Bispado de Utr
Basileia 7.59 47.55|1150 Cidade Livre;1162 Cidade Livre;1174 Cidade Livre
Lugano 8.95 46.01|1150 Ducado de Milão;1162 Ducado de Milão;1174 Ducado de Milão
Kufstein 12.17 47.58|1150 Ducado da Baviera-Lan;1162 Ducado da Baviera-Lan;1174 Ducado da Baviera-Lan
Cleves 6.14 51.79|1150 Ducado de Cle;1162 Ducado de Cle;1174 Ducado de Cle
Düsseldorf 6.78 51.23|1150 Ducados de Jülich e;1162 Ducados de Jülich e;1174 Ducados de Jülich e
Marrakech -7.99 31.63|1150 Emirado de Mar;1162 Emirado de Mar;1174 Emirado de Mar
Orã -0.64 35.7|1150 Reino Zia;1162 Reino Zia;1174 Reino Zia
Constantina 6.61 36.36|1150 Reino Haf;1162 Reino Haf;1174 Reino Haf
Meca 39.83 21.42|1150 Xerifado de Meca (vas;1162 Xerifado de Meca (vas;1174 Xerifado de Meca (vas
Maraş 36.93 37.58|1150 Beilhique de Dul;1162 Beilhique de Dul;1174 Beilhique de Dul
Adana 35.32 37.0|1150 Beilhique de Ram;1162 Beilhique de Ram;1174 Beilhique de Ram
Astracã 48.03 46.35|1150 Grande Horda;1162 Grande Horda;1174 Grande Horda
Chanderi 78.14 24.71|1150 Sultanato de Mal;1162 Sultanato de Mal;1174 Sultanato de Mal
Mandu 75.4 22.36|1150 Sultanato de Mal;1162 Sultanato de Mal;1174 Sultanato de Mal
Golconda 78.4 17.38|1150 Sultanato Bah;1162 Sultanato Bah;1174 Sultanato Bah
Sadiya 95.67 27.83|1150 Reino Chu;1162 Reino Chu;1174 Reino Chu
Kalutara 79.96 6.58|1150 Reino de Kotte;1162 Reino de Kotte;1174 Reino de Kotte
Ratnapura 80.4 6.68|1150 Reino de Kotte;1162 Reino de Kotte;1174 Reino de Kotte
Toungoo 96.43 18.94|1150 Reino de Ava;1162 Reino de Ava;1174 Reino de Ava
Pegu 96.48 17.34|1150 Reino de Han;1162 Reino de Han;1174 Reino de Han
Johor Bahru 103.74 1.5|1150 Sultanato de Mal;1162 Sultanato de Mal;1174 Sultanato de Mal
Pasai 97.15 5.1|1150 Reinos do nor;1162 Reinos do nor;1174 Reinos do nor
Muscat 58.55 23.55|1150 Reino de Orm;1162 Reino de Orm;1174 Reino de Orm
Manama 50.55 26.15|1150 Bahrein (Sul;1162 Bahrein (Sul;1174 Bahrein (Sul
Saná 44.2 15.35|1150 Imamato;1162 Imamato;1174 Imamato
Soba 32.68 15.52|1150 Reino de Aló;1162 Reino de Aló;1174 Reino de Aló
Tzintzuntzan -101.58 19.63|1150 Reino Pur;1162 Reino Pur;1174 Reino Pur
Mérida (T'hó) -89.62 20.97|1150 Chakán;1162 Chakán;1174 Chakán
Chichén -88.57 20.68|1150 Cupul;1162 Cupul;1174 Cupul
Chetumal -88.3 18.5|1150 Chetumal;1162 Chetumal;1174 Chetumal
Quito -78.51 -0.22|1150 Império Inca;1162 Império Inca;1174 Império Inca
Lima -77.03 -12.05|1150 Império Inca;1162 Império Inca;1174 Império Inca
Camerino 13.07 43.14|1150 Senhorio de Camerino;1162 Senhorio de Camerino;1174 Senhorio de Camerino
Raigama 80.1 6.7|1150 Reino de Kotte;1162 Reino de Kotte;1174 Reino de Kotte
Cidade_do_México -99.13 19.43|1150 Império Asteca;1162 Império Asteca;1174 Império Asteca
Guatemala -90.73 14.56|1150 América Central (estados maias e outros ;1162 América Central (estados maias e outros ;1174 América Central (estados maias e outros 
Santa_Marta -74.2 11.23|1150 Kogui/Kaggabba;1162 Kogui/Kaggabba;1174 Kogui/Kaggabba
Panamá -79.52 8.98|1150 Povos indígenas;1162 Povos indígenas;1174 Povos indígenas
Taungu 96.43 18.94|1150 Reino de Ava;1162 Reino de Ava;1174 Reino de Ava
Agadir -9.55 30.42|1150 Chefias do Sus;1162 Chefias do Sus;1174 Chefias do Sus
Sana 44.21 15.35|1150 Imamato zaidita do Iêmen;1162 Imamato zaidita do Iêmen;1174 Imamato zaidita do Iêmen
Providência -81.37 13.35|1150 Muíscas e outros povos indígenas;1162 Muíscas e outros povos indígenas;1174 Muíscas e outros povos indígenas
Siak 102.05 0.8|1150 Sultanato de Malaca;1162 Sultanato de Malaca;1174 Sultanato de Malaca
Orenburg 55.1 51.77|1150 Grande Horda Nogai;1162 Grande Horda Nogai;1174 Grande Horda Nogai
Kuala_Selangor 101.28 3.33|1150 Sultanato de Malaca;1162 Sultanato de Malaca;1174 Sultanato de Malaca
Roatán -86.53 16.33|1150 América Central (estados maias e outros ;1162 América Central (estados maias e outros ;1174 América Central (estados maias e outros 
Bejaia 5.07 36.75|1150 Reino Haféssida de Túnis;1162 Reino Haféssida de Túnis;1174 Reino Haféssida de Túnis
Galle 80.22 6.06|1150 Reino de Kotte;1162 Reino de Kotte;1174 Reino de Kotte
Hyderabad-Sind 68.37 25.39|1150 Sind (dinastia Samma);1162 Sind (dinastia Samma);1174 Sind (dinastia Samma)
Ormuz 56.46 27.09|1150 Reino de Ormuz;1162 Reino de Ormuz;1174 Reino de Ormuz
Mossuril 40.6 -14.95|1150 Povos bantos;1162 Povos bantos;1174 Povos bantos
Marraquexe_45 -7.99 31.63|1150 Emirado de Marraquexe (Hintata);1162 Emirado de Marraquexe (Hintata);1174 Emirado de Marraquexe (Hintata)
Sulzbach 11.75 49.5|1150 Ducado da Baviera-Landshut;1162 Ducado da Baviera-Landshut;1174 Ducado da Baviera-Landshut
Elista 44.27 46.31|1150 Grande Horda;1162 Grande Horda;1174 Grande Horda
Mascate 58.55 23.6|1150 Reino de Ormuz;1162 Reino de Ormuz;1174 Reino de Ormuz
Kingston_Jamaica -76.8 18.02|1150 Jamaica (taínos);1162 Jamaica (taínos);1174 Jamaica (taínos)
Skradin 15.93 43.82|1150 Reino da Hungria;1162 Reino da Hungria;1174 Reino da Hungria
Neuburg 11.18 48.73|1150 Ducado da Baviera-Landshut;1162 Ducado da Baviera-Landshut;1174 Ducado da Baviera-Landshut
Cochim 76.26 9.95|1150 Reino de Cochim;1162 Reino de Cochim;1174 Reino de Cochim
Quilon 76.6 8.9|1150 Principados do centro do Kerala (Kayamku;1162 Principados do centro do Kerala (Kayamku;1174 Principados do centro do Kerala (Kayamku
Pungo_Andongo 15.58 -9.67|1150 Povos bantos;1162 Povos bantos;1174 Povos bantos
São_Tomé_de_Meliapor 80.25 13.02|1150 Império de Vijayanagara;1162 Império de Vijayanagara;1174 Império de Vijayanagara
Nojpetén -89.89 16.93|1150 América Central (estados maias e outros ;1162 América Central (estados maias e outros ;1174 América Central (estados maias e outros 
Machilipatnam 81.14 16.19|1150 Reino de Orissa (Gajapati);1162 Reino de Orissa (Gajapati);1174 Reino de Orissa (Gajapati)
Rasht 49.58 37.28|1150 Principados do Cáspio (Gilan e Mazandara;1162 Principados do Cáspio (Gilan e Mazandara;1174 Principados do Cáspio (Gilan e Mazandara
Ouidah 2.09 6.4|1150 Chefias huedás (Savi);1162 Chefias huedás (Savi);1174 Chefias huedás (Savi)
Tiberíades 35.53 32.79|1150 Sultanato Mameluco;1162 Sultanato Mameluco;1174 Sultanato Mameluco
Haifa 34.99 32.82|1150 Sultanato Mameluco;1162 Sultanato Mameluco;1174 Sultanato Mameluco
Girga 31.89 26.34|1150 Sultanato Mameluco;1162 Sultanato Mameluco;1174 Sultanato Mameluco
Mulhouse 7.34 47.75|1150 Cidade Livre Imperial de Mulhouse;1162 Cidade Livre Imperial de Mulhouse;1174 Cidade Livre Imperial de Mulhouse
El_Jadida -8.5 33.25|1150 Emirado de Marraquexe (Hintata);1162 Emirado de Marraquexe (Hintata);1174 Emirado de Marraquexe (Hintata)
Sennar 33.57 13.55|1150 Reino de Alódia (Soba);1162 Reino de Alódia (Soba);1174 Reino de Alódia (Soba)
El_Obeid 30.22 13.18|1150 Reino de Alódia (Soba);1162 Reino de Alódia (Soba);1174 Reino de Alódia (Soba)
Bratislava 17.11 48.15|1150 Reino da Hun;1162 Reino da Hun;1174 Reino da Hun
Bender 29.48 46.83|1150 Principado da Mol;1162 Principado da Mol;1174 Principado da Mol
Náuplia 22.8 37.57|1150 República de Ven;1162 República de Ven;1174 República de Ven
Naxos 25.45 37.07|1150 Ducado de Naxos;1162 Ducado de Naxos;1174 Ducado de Naxos
Florença 11.26 43.77|1150 República de Flo;1162 República de Flo;1174 República de Flo
Casale 8.45 45.13|1150 Marquesado de Mon;1162 Marquesado de Mon;1174 Marquesado de Mon
Mântua 10.79 45.16|1150 Marquesado de Mân;1162 Marquesado de Mân;1174 Marquesado de Mân
Chambéry 5.92 45.57|1150 Ducado de Sab;1162 Ducado de Sab;1174 Ducado de Sab
Lausanne 6.63 46.52|1150 Principado-Bispado de Lau;1162 Principado-Bispado de Lau;1174 Principado-Bispado de Lau
Genebra 6.14 46.2|1150 Principado-Bispado de Gen;1162 Principado-Bispado de Gen;1174 Principado-Bispado de Gen
Nantes -1.55 47.22|1150 Ducado da Bre;1162 Ducado da Bre;1174 Ducado da Bre
Constança 9.18 47.685|1150 Cidade Livre Imperial de Con;1162 Cidade Livre Imperial de Con;1174 Cidade Livre Imperial de Con
Shamakhi 48.64 40.63|1150 Xirvan;1162 Xirvan;1174 Xirvan
Hampi 76.46 15.34|1150 Império de Vij;1162 Império de Vij;1174 Império de Vij
Ava 95.98 21.86|1150 Reino de Ava;1162 Reino de Ava;1174 Reino de Ava
Montevidéu -56.1 -34.7|1150 Charruas;1162 Charruas;1174 Charruas
Corrientes -58.7 -27.6|1150 Charruas;1162 Charruas;1174 Charruas
Salto -57.5 -31.4|1150 Charruas;1162 Charruas;1174 Charruas
Pinerolo 7.33 44.88|1150 Ducado de Saboia;1162 Ducado de Saboia;1174 Ducado de Saboia
Gex 6.06 46.33|1150 Ducado de Saboia;1162 Ducado de Saboia;1174 Ducado de Saboia
Thonon 6.48 46.37|1150 Ducado de Saboia;1162 Ducado de Saboia;1174 Ducado de Saboia
Szigetvár 17.8 46.05|1150 Reino da Hungria;1162 Reino da Hungria;1174 Reino da Hungria
La_Goleta 10.305 36.818|1150 Reino Haféssida de Túnis;1162 Reino Haféssida de Túnis;1174 Reino Haféssida de Túnis
Vilcabamba -73.2 -12.9|1150 Império Inca;1162 Império Inca;1174 Império Inca
Salvador -38.5 -12.97|1150 Povos indígenas;1162 Povos indígenas;1174 Povos indígenas
Bourg 5.23 46.2|1150 Ducado de Saboia;1162 Ducado de Saboia;1174 Ducado de Saboia
Fiľakovo 19.82 48.27|1150 Reino da Hungria;1162 Reino da Hungria;1174 Reino da Hungria
Bourg-en-Bresse 5.23 46.2|1150 Ducado de Saboia;1162 Ducado de Saboia;1174 Ducado de Saboia
Brașov 25.6 45.65|1150 Reino da Hungria;1162 Reino da Hungria;1174 Reino da Hungria
Yangon 96.15 16.8|1150 Reino de Hanthawaddy (Pegu);1162 Reino de Hanthawaddy (Pegu);1174 Reino de Hanthawaddy (Pegu)
Lučenec_Sul 19.66 48.2|1150 Reino da Hungria;1162 Reino da Hungria;1174 Reino da Hungria
Košice 21.26 48.72|1150 Reino da Hungria;1162 Reino da Hungria;1174 Reino da Hungria
Palmares -36.05 -9.17|1150 Povos indígenas;1162 Povos indígenas;1174 Povos indígenas
Jacarta 106.83 -6.18|1150 Reino da Sunda (Pajajaran);1162 Reino da Sunda (Pajajaran);1174 Reino da Sunda (Pajajaran)
Karlsruhe 8.4 49.01|1150 Margraviato de Baden;1162 Margraviato de Baden;1174 Margraviato de Baden
Kassa_Košice 21.26 48.72|1150 Reino da Hungria;1162 Reino da Hungria;1174 Reino da Hungria
Satu_Mare 22.88 47.79|1150 Reino da Hungria;1162 Reino da Hungria;1174 Reino da Hungria
Fenestrelle 7.05 45.04|1150 Ducado de Saboia;1162 Ducado de Saboia;1174 Ducado de Saboia
Lugoj 21.9 45.69|1150 Reino da Hungria;1162 Reino da Hungria;1174 Reino da Hungria
Debrecen 21.63 47.53|1150 Reino da Hungria;1162 Reino da Hungria;1174 Reino da Hungria
Bahawalpur 71.68 29.4|1150 Sultanato de Multan (Langah);1162 Sultanato de Multan (Langah);1174 Sultanato de Multan (Langah)
Serang 106.15 -6.15|1150 Reino da Sunda (Pajajaran);1162 Reino da Sunda (Pajajaran);1174 Reino da Sunda (Pajajaran)
Nagykanizsa 16.99 46.45|1150 Reino da Hungria;1162 Reino da Hungria;1174 Reino da Hungria
Vác 19.13 47.78|1150 Reino da Hungria;1162 Reino da Hungria;1174 Reino da Hungria
Şamaxı 48.64 40.63|1150 Xirvan (xirvanxás);1162 Xirvan (xirvanxás);1174 Xirvan (xirvanxás)
Rastatt 8.2 48.86|1150 Margraviato de Baden;1162 Margraviato de Baden;1174 Margraviato de Baden
Cao_Bằng 106.26 22.67|1150 Đại Việt (dinastia Lê);1162 Đại Việt (dinastia Lê);1174 Đại Việt (dinastia Lê)
Hue 107.59 16.46|1150 Đại Việt (dinastia Lê);1162 Đại Việt (dinastia Lê);1174 Đại Việt (dinastia Lê)
Kinsale -8.52 51.71|1150 Senhorio da Irlanda (Inglaterra);1162 Senhorio da Irlanda (Inglaterra);1174 Senhorio da Irlanda (Inglaterra)
Nijni_Novgorod 44.0 56.33|1150 Grão-Principado de Moscou;1162 Grão-Principado de Moscou;1174 Grão-Principado de Moscou
Budapeste_46 19.04 47.5|1150 Reino da Hungria;1162 Reino da Hungria;1174 Reino da Hungria
Recife -34.93 -8.06|1150 Povos indígenas;1162 Povos indígenas;1174 Povos indígenas
Stralsund 13.08 54.31|1150 Ducado da Pomerânia;1162 Ducado da Pomerânia;1174 Ducado da Pomerânia
Szczecin 14.55 53.43|1150 Ducado da Pomerânia;1162 Ducado da Pomerânia;1174 Ducado da Pomerânia
Kołobrzeg 15.6 54.15|1150 Ducado da Pomerânia;1162 Ducado da Pomerânia;1174 Ducado da Pomerânia
Lębork 17.75 54.54|1150 Ducado da Pomerânia;1162 Ducado da Pomerânia;1174 Ducado da Pomerânia
Gryfino_leste 14.6 53.25|1150 Ducado da Pomerânia;1162 Ducado da Pomerânia;1174 Ducado da Pomerânia
Sedan 4.94 49.7|1150 Senhorio de Sedan;1162 Senhorio de Sedan;1174 Senhorio de Sedan
Limerick -8.6 52.65|1150 Senhorio da Irlanda (Inglaterra);1162 Senhorio da Irlanda (Inglaterra);1174 Senhorio da Irlanda (Inglaterra)
Belize -88.2 17.5|1150 Dzuluinicob (província maia);1162 Dzuluinicob (província maia);1174 Dzuluinicob (província maia)
Budapeste_45 19.04 47.5|1150 Reino da Hungria;1162 Reino da Hungria;1174 Reino da Hungria
Bratislava_45 17.11 48.17|1150 Reino da Hungria;1162 Reino da Hungria;1174 Reino da Hungria
Nagapattinam 79.83 10.77|1150 Império de Vijayanagara;1162 Império de Vijayanagara;1174 Império de Vijayanagara
Philippeville 4.54 50.2|1150 Principado-Bispado de Liège;1162 Principado-Bispado de Liège;1174 Principado-Bispado de Liège
Mariembourg 4.52 50.1|1150 Principado-Bispado de Liège;1162 Principado-Bispado de Liège;1174 Principado-Bispado de Liège
Komárno 18.13 47.76|1150 Reino da Hungria;1162 Reino da Hungria;1174 Reino da Hungria
Mumbai 72.88 19.07|1150 Sultanato de Guzerate;1162 Sultanato de Guzerate;1174 Sultanato de Guzerate
Padang 100.4 -0.93|1150 Reino de Pagaruyung (Minangkabau);1162 Reino de Pagaruyung (Minangkabau);1174 Reino de Pagaruyung (Minangkabau)
Colônia_do_Sacramento -57.75 -34.42|1150 Charruas, chanás e guaranis;1162 Charruas, chanás e guaranis;1174 Charruas, chanás e guaranis
Bratislava_44 17.11 48.15|1150 Reino da Hungria;1162 Reino da Hungria;1174 Reino da Hungria
Neuchâtel 6.93 47.0|1150 Condado de Neuchâtel;1162 Condado de Neuchâtel;1174 Condado de Neuchâtel
Caracas -66.9 10.48|1150 Povos indígenas;1162 Povos indígenas;1174 Povos indígenas
Rosário -60.65 -32.95|1150 Puelmapu (mapuches, ranqueles e tehuelch;1162 Puelmapu (mapuches, ranqueles e tehuelch;1174 Puelmapu (mapuches, ranqueles e tehuelch
Brod 18.0 45.1|1150 Reino da Hungria;1162 Reino da Hungria;1174 Reino da Hungria
Thane 72.97 19.2|1150 Sultanato de Guzerate;1162 Sultanato de Guzerate;1174 Sultanato de Guzerate
Bassein 72.83 19.37|1150 Sultanato de Guzerate;1162 Sultanato de Guzerate;1174 Sultanato de Guzerate
Santo_Ângelo -54.26 -28.3|1150 Charruas, chanás e guaranis;1162 Charruas, chanás e guaranis;1174 Charruas, chanás e guaranis
Rivera -55.55 -30.9|1150 Charruas, chanás e guaranis;1162 Charruas, chanás e guaranis;1174 Charruas, chanás e guaranis
Masoller -55.19 -31.16|1150 Charruas, chanás e guaranis;1162 Charruas, chanás e guaranis;1174 Charruas, chanás e guaranis
Encarnação -55.87 -27.3|1150 Mbya;1162 Mbya;1174 Mbya
Gondar 37.46 12.6|1150 Abissínia;1162 Abissínia;1174 Abissínia
Quelimane 36.89 -17.88|1150 Povos bantos;1162 Povos bantos;1174 Povos bantos
Antananarivo 47.52 -18.91|1150 Chefias merinas;1162 Chefias merinas;1174 Chefias merinas
La_Paz -68.15 -16.5|1150 Império Inca;1162 Império Inca;1174 Império Inca
Cēsis 25.27 57.31|1150 Livônia (Ordem;1162 Livônia (Ordem;1174 Livônia (Ordem
Jelgava 23.72 56.65|1150 Livônia (Ordem;1162 Livônia (Ordem;1174 Livônia (Ordem
Kazan 49.12 55.79|1150 Canato de Caz;1162 Canato de Caz;1174 Canato de Caz
Ufa 55.97 54.74|1150 Bashk;1162 Bashk;1174 Bashk
Dithmarschen_Heide 9.1 54.2|1150 República de Dith;1162 República de Dith;1174 República de Dith
Kassel 9.48 51.31|1150 Landgraviato de Hesse;1162 Landgraviato de Hesse;1174 Landgraviato de Hesse
Jever 7.9 53.57|1150 Senhorio de Jever;1162 Senhorio de Jever;1174 Senhorio de Jever
Metz 6.18 49.12|1150 Bispados de Metz;1162 Bispados de Metz;1174 Bispados de Metz
Montalcino 11.49 43.06|1150 República de Siena;1162 República de Siena;1174 República de Siena
Quios 26.1 38.37|1150 Quios;1162 Quios;1174 Quios
Ulcinj 19.21 41.93|1150 República de Ven;1162 República de Ven;1174 República de Ven
Colombo 79.86 6.93|1150 Reino de Kotte/Ceilão;1162 Reino de Kotte/Ceilão;1174 Reino de Kotte/Ceilão
Kotte 79.9 6.89|1150 Reino de Kotte;1162 Reino de Kotte;1174 Reino de Kotte
Mrauk-U 93.19 20.59|1150 Reino de Mrauk;1162 Reino de Mrauk;1174 Reino de Mrauk
Chiang_Mai 98.98 18.79|1150 Reino de Lan Na;1162 Reino de Lan Na;1174 Reino de Lan Na
Ayutthaya 100.57 14.35|1150 Reino de Ayutthaya (Sião);1162 Reino de Ayutthaya (Sião);1174 Reino de Ayutthaya (Sião)
Vientiane 102.6 17.97|1150 Reino de Lan Xang;1162 Reino de Lan Xang;1174 Reino de Lan Xang
Mombaça 39.60 -3.95|1150 Sultanato de Mom;1162 Sultanato de Mom;1174 Sultanato de Mom
Gao -0.04 16.27|1150 Império Songai;1162 Império Songai;1174 Império Songai
Temuco -72.6 -38.74|1150 Wallmapu;1162 Wallmapu;1174 Wallmapu
Ehrenbreitstein 7.615 50.365|1150 Eleitorado de Tré;1162 Eleitorado de Tré;1174 Eleitorado de Tré
Reval 24.75 59.44|1150 Livônia (Ordem Teutônica);1162 Livônia (Ordem Teutônica);1174 Livônia (Ordem Teutônica)
Põltsamaa 25.97 58.65|1150 Livônia (Ordem Teutônica);1162 Livônia (Ordem Teutônica);1174 Livônia (Ordem Teutônica)
Udaipur 73.71 24.58|1150 Reinos rajputes (Mewar, Marwar, Amber e ;1162 Reinos rajputes (Mewar, Marwar, Amber e ;1174 Reinos rajputes (Mewar, Marwar, Amber e 
Angol -72.7 -37.8|1150 Wallmapu (mapuches independentes);1162 Wallmapu (mapuches independentes);1174 Wallmapu (mapuches independentes)
Pärnu 24.5 58.39|1150 Bispado de Ösel-Wiek;1162 Bispado de Ösel-Wiek;1174 Bispado de Ösel-Wiek
Amboina 128.18 -3.7|1150 Molucas (Ternate, Tidore e outros);1162 Molucas (Ternate, Tidore e outros);1174 Molucas (Ternate, Tidore e outros)
Mergui 98.6 12.44|1150 Reino de Ayutthaya (Sião);1162 Reino de Ayutthaya (Sião);1174 Reino de Ayutthaya (Sião)
Osorno -73.14 -40.57|1150 Wallmapu (mapuches independentes);1162 Wallmapu (mapuches independentes);1174 Wallmapu (mapuches independentes)
Mirandola 11.07 44.89|1150 Condado de Mirandola;1162 Condado de Mirandola;1174 Condado de Mirandola
Savanur 75.33 14.97|1150 Império de Vijayanagara;1162 Império de Vijayanagara;1174 Império de Vijayanagara
Lassa 91.1 29.65|1150 Tibete (Rinpungpa);1162 Tibete (Rinpungpa);1174 Tibete (Rinpungpa)
Gingee 79.42 12.25|1150 Império de Vijayanagara;1162 Império de Vijayanagara;1174 Império de Vijayanagara
Vellore 79.13 12.92|1150 Império de Vijayanagara;1162 Império de Vijayanagara;1174 Império de Vijayanagara
Vinnytsia 28.47 49.23|1150 Grão-Ducado da Lituânia;1162 Grão-Ducado da Lituânia;1174 Grão-Ducado da Lituânia
Kolar 78.13 13.14|1150 Império de Vijayanagara;1162 Império de Vijayanagara;1174 Império de Vijayanagara
Chyhyryn 32.66 49.08|1150 Grão-Ducado da Lituânia;1162 Grão-Ducado da Lituânia;1174 Grão-Ducado da Lituânia
Bratslav 28.94 48.82|1150 Grão-Ducado da Lituânia;1162 Grão-Ducado da Lituânia;1174 Grão-Ducado da Lituânia
Bila_Tserkva 30.11 49.8|1150 Grão-Ducado da Lituânia;1162 Grão-Ducado da Lituânia;1174 Grão-Ducado da Lituânia
Kyiv 30.52 50.45|1150 Grão-Ducado da Lituânia;1162 Grão-Ducado da Lituânia;1174 Grão-Ducado da Lituânia
Poltava 34.55 49.59|1150 Grão-Ducado da Lituânia;1162 Grão-Ducado da Lituânia;1174 Grão-Ducado da Lituânia
Madras 80.27 13.08|1150 Império de Vijayanagara;1162 Império de Vijayanagara;1174 Império de Vijayanagara
Gurramkonda 78.58 13.78|1150 Império de Vijayanagara;1162 Império de Vijayanagara;1174 Império de Vijayanagara
Kadapa 78.82 14.47|1150 Império de Vijayanagara;1162 Império de Vijayanagara;1174 Império de Vijayanagara
Arcot 79.33 12.9|1150 Império de Vijayanagara;1162 Império de Vijayanagara;1174 Império de Vijayanagara
Mangalore 74.86 12.88|1150 Império de Vijayanagara;1162 Império de Vijayanagara;1174 Império de Vijayanagara
Minsk 27.57 53.9|1150 Grão-Ducado da Lituânia;1162 Grão-Ducado da Lituânia;1174 Grão-Ducado da Lituânia
Hofuf 49.58 25.38|1150 Tribos árabes;1162 Tribos árabes;1174 Tribos árabes
Ramanathapuram 78.83 9.37|1150 Império de Vijayanagara;1162 Império de Vijayanagara;1174 Império de Vijayanagara
Nikopol 34.4 47.57|1150 Campos Selvagens (estepe);1162 Campos Selvagens (estepe);1174 Campos Selvagens (estepe)
Surat 72.83 21.2|1150 Sultanato de Guzerate;1162 Sultanato de Guzerate;1174 Sultanato de Guzerate
Bharuch 72.99 21.7|1150 Sultanato de Guzerate;1162 Sultanato de Guzerate;1174 Sultanato de Guzerate
Savannah -81.09 32.08|1150 Chefias mississipianas (Coosa e outras);1162 Chefias mississipianas (Coosa e outras);1174 Chefias mississipianas (Coosa e outras)
Pensacola -87.2 30.42|1150 None;1162 None;1174 None
Rajpipla 73.5 21.87|1150 Sultanato de Guzerate;1162 Sultanato de Guzerate;1174 Sultanato de Guzerate
Jaipur 75.79 26.91|1150 Reinos rajputes (Mewar, Marwar, Amber e ;1162 Reinos rajputes (Mewar, Marwar, Amber e ;1174 Reinos rajputes (Mewar, Marwar, Amber e 
Tiruchirappalli 78.7 10.8|1150 Império de Vijayanagara;1162 Império de Vijayanagara;1174 Império de Vijayanagara
Karikal 79.83 10.92|1150 Império de Vijayanagara;1162 Império de Vijayanagara;1174 Império de Vijayanagara
Mysore 76.64 12.3|1150 Império de Vijayanagara;1162 Império de Vijayanagara;1174 Império de Vijayanagara
Bednur 75.03 13.82|1150 Império de Vijayanagara;1162 Império de Vijayanagara;1174 Império de Vijayanagara
Gorkha 84.63 28.0|1150 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1162 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1174 Reinos Chaubisi (Lamjung, Tanahun, Palpa
Chitradurga 76.4 14.23|1150 Império de Vijayanagara;1162 Império de Vijayanagara;1174 Império de Vijayanagara
Montgomery -86.3 32.38|1150 Chefias mississipianas (Coosa e outras);1162 Chefias mississipianas (Coosa e outras);1174 Chefias mississipianas (Coosa e outras)
Mendoza -68.84 -32.89|1150 Puelmapu (mapuches, ranqueles e tehuelch;1162 Puelmapu (mapuches, ranqueles e tehuelch;1174 Puelmapu (mapuches, ranqueles e tehuelch
Akhaltsikhe 42.98 41.64|1150 Atabegado;1162 Atabegado;1174 Atabegado
Burhanpur 76.23 21.31|1150 Sultanato de Kha;1162 Sultanato de Kha;1174 Sultanato de Kha
Luanda 13.24 -8.84|1150 Reino do Congo;1162 Reino do Congo;1174 Reino do Congo
San_Luis_Potosí -100.98 22.15|1150 Grande Chich;1162 Grande Chich;1174 Grande Chich
Aquisgrano_Rheinberg 6.6 51.55|1150 Eleitorado de Col;1162 Eleitorado de Col;1174 Eleitorado de Col
Göttingen 9.93 51.53|1150 Principado de Cal;1162 Principado de Cal;1174 Principado de Cal
Osterode 10.25 51.73|1150 Principado de Gru;1162 Principado de Gru;1174 Principado de Gru
Rheinberg 6.6 51.55|1150 Eleitorado de Colônia;1162 Eleitorado de Colônia;1174 Eleitorado de Colônia
Hetu_Ala 124.87 41.7|1150 Tribos jurchéns;1162 Tribos jurchéns;1174 Tribos jurchéns
Hanôver 9.73 52.37|1150 Principado de Calenberg-Göttingen;1162 Principado de Calenberg-Göttingen;1174 Principado de Calenberg-Göttingen
Bogor 106.8 -6.6|1150 Reino da Sunda (Pajajaran);1162 Reino da Sunda (Pajajaran);1174 Reino da Sunda (Pajajaran)
Olivença -7.1 38.68|1150 Reino de Portugal;1162 Reino de Portugal;1174 Reino de Portugal
Fort-Dauphin 46.98 -25.0|1150 Povos e chefias de Madagascar;1162 Povos e chefias de Madagascar;1174 Povos e chefias de Madagascar
Santa_Fé -105.94 35.69|1150 Pewa;1162 Pewa;1174 Pewa
Québec -71.21 46.81|1150 Caçadores-coletores da floresta subártic;1162 Caçadores-coletores da floresta subártic;1174 Caçadores-coletores da floresta subártic
Kumasi -1.62 6.69|1150 Estados acãs do interior;1162 Estados acãs do interior;1174 Estados acãs do interior
El_Fasher 25.35 13.63|1150 Reino Tunjur (Darfur);1162 Reino Tunjur (Darfur);1174 Reino Tunjur (Darfur)
Abomei 1.99 7.19|1150 Chefias do planalto de Abomé;1162 Chefias do planalto de Abomé;1174 Chefias do planalto de Abomé
Vercelli 8.42 45.32|1150 Ducado de Sab;1162 Ducado de Sab;1174 Ducado de Sab
Donauwörth 10.78 48.72|1150 Cidade Livre de Don;1162 Cidade Livre de Don;1174 Cidade Livre de Don
Asirgarh 76.29 21.47|1150 Sultanato de Kha;1162 Sultanato de Kha;1174 Sultanato de Kha
Agartala 91.28 23.83|1150 Reino de Trip;1162 Reino de Trip;1174 Reino de Trip
Shigatse 88.88 29.27|1150 Tibete;1162 Tibete;1174 Tibete
Shenyang 123.43 41.8|1150 Dinastia Ming;1162 Dinastia Ming;1174 Dinastia Ming
Tainan 120.2 23.0|1150 Povos indígenas de T/Povos aborígenes;1162 Povos indígenas de T/Povos aborígenes;1174 Povos indígenas de T/Povos aborígenes
Benguela 13.4 -12.58|1150 Povos bantos;1162 Povos bantos;1174 Povos bantos
Arguim -16.45 20.6|1150 Arguim (P;1162 Arguim (P;1174 Arguim (P
Yeniseysk 92.17 58.45|1150 Povos da Sibéria (evenques, iacutos, sam;1162 Povos da Sibéria (evenques, iacutos, sam;1174 Povos da Sibéria (evenques, iacutos, sam
Annapolis_Royal -65.4 44.75|1150 Mi'kma'ki (mi'kmaq);1162 Mi'kma'ki (mi'kmaq);1174 Mi'kma'ki (mi'kmaq)
Port_Royal_Acádia -65.5 44.75|1150 Mi'kma'ki (mi'kmaq);1162 Mi'kma'ki (mi'kmaq);1174 Mi'kma'ki (mi'kmaq)
Port_Royal -65.5 44.75|1150 Mi'kma'ki (mi'kmaq);1162 Mi'kma'ki (mi'kmaq);1174 Mi'kma'ki (mi'kmaq)
Georgetown -58.16 6.81|1150 Povos indígenas;1162 Povos indígenas;1174 Povos indígenas
Fushun 123.92 41.87|1150 Dinastia Ming;1162 Dinastia Ming;1174 Dinastia Ming
Bone 120.25 -4.54|1150 Reino de Bone;1162 Reino de Bone;1174 Reino de Bone
Frankenthal 8.35 49.53|1150 Eleitorado do Pal;1162 Eleitorado do Pal;1174 Eleitorado do Pal
Amberg 11.86 49.44|1150 Eleitorado do Palatinado;1162 Eleitorado do Palatinado;1174 Eleitorado do Palatinado
Mogúncia 8.27 50.0|1150 Eleitorado de Mog;1162 Eleitorado de Mog;1174 Eleitorado de Mog
Würzburg 9.93 49.79|1150 Principado-Bispado de W;1162 Principado-Bispado de W;1174 Principado-Bispado de W
Magdeburgo 11.63 52.13|1150 Arcebispado de Mag;1162 Arcebispado de Mag;1174 Arcebispado de Mag
Wismar 11.46 53.89|1150 Ducado de Meck;1162 Ducado de Meck;1174 Ducado de Meck
Güstrow 12.18 53.8|1150 Ducado de Meck;1162 Ducado de Meck;1174 Ducado de Meck
Bremervörde 9.14 53.48|1150 Príncipe-Arc;1162 Príncipe-Arc;1174 Príncipe-Arc
Aarhus 10.15 56.16|1150 Dinamarca-N;1162 Dinamarca-N;1174 Dinamarca-N
Tsaparang 79.67 31.48|1150 Reino de Guge;1162 Reino de Guge;1174 Reino de Guge
Kaiyuan 124.04 42.54|1150 Dinastia Ming;1162 Dinastia Ming;1174 Dinastia Ming
Jinzhou 121.13 41.1|1150 Dinastia Ming;1162 Dinastia Ming;1174 Dinastia Ming
Keelung 121.74 25.13|1150 Povos indígenas de T/Povos aborígenes;1162 Povos indígenas de T/Povos aborígenes;1174 Povos indígenas de T/Povos aborígenes
Ilha_de_Moçambique 40.72 -15.03|1150 *;1162 *;1174 *
Plymouth_MA -70.67 41.96|1150 Povos algonquinos do litoral (powhatans,;1162 Povos algonquinos do litoral (powhatans,;1174 Povos algonquinos do litoral (powhatans,
Boston -71.06 42.36|1150 Povos algonquinos do litoral (powhatans,;1162 Povos algonquinos do litoral (powhatans,;1174 Povos algonquinos do litoral (powhatans,
Nova_Amsterdã -73.98 40.75|1150 Lenapes;1162 Lenapes;1174 Lenapes
Yakutsk 129.73 62.03|1150 Povos da Sibéria (evenques, iacutos, sam;1162 Povos da Sibéria (evenques, iacutos, sam;1174 Povos da Sibéria (evenques, iacutos, sam
Landau 8.12 49.2|1150 Cidade Livre de Land;1162 Cidade Livre de Land;1174 Cidade Livre de Land
Quilengues 14.08 -14.08|1150 Povos bantos;1162 Povos bantos;1174 Povos bantos
Caconda 15.06 -13.74|1150 Povos bantos;1162 Povos bantos;1174 Povos bantos
Colmar 7.36 48.08|1150 Alsácia (bispado de Estrasburgo, Décapol;1162 Alsácia (bispado de Estrasburgo, Décapol;1174 Alsácia (bispado de Estrasburgo, Décapol
Philippsburg 8.45 49.23|1150 Principado-Bispado de Esp;1162 Principado-Bispado de Esp;1174 Principado-Bispado de Esp
Tobago -60.7 11.23|1150 Tobago (caribes);1162 Tobago (caribes);1174 Tobago (caribes)
Erfurt 11.03 50.98|1150 Cidade de E;1162 Cidade de E;1174 Cidade de E
Mannheim 8.47 49.49|1150 Eleitorado do Palatinado;1162 Eleitorado do Palatinado;1174 Eleitorado do Palatinado
Saarbrücken 7.0 49.24|1150 Condados de Nassau;1162 Condados de Nassau;1174 Condados de Nassau
Nova_York -73.95 40.72|1150 Lenapes;1162 Lenapes;1174 Lenapes
Braunau 13.04 48.26|1150 Ducado da Baviera;1162 Ducado da Baviera;1174 Ducado da Baviera
Montreal_ -73.6 45.5|1150 Caçadores-coletores da floresta subártic;1162 Caçadores-coletores da floresta subártic;1174 Caçadores-coletores da floresta subártic
Frankfurt 8.68 50.11|1150 Cidade Livre;1162 Cidade Livre;1174 Cidade Livre
Urumqi 87.6 43.8|1150 Oirates (dörbetes, torgutes, khoshut e z;1162 Oirates (dörbetes, torgutes, khoshut e z;1174 Oirates (dörbetes, torgutes, khoshut e z
Montreal -73.57 45.5|1150 Caçadores-coletores da floresta subártic;1162 Caçadores-coletores da floresta subártic;1174 Caçadores-coletores da floresta subártic
Pointe-à-Pitre -61.53 16.24|1150 Caribes;1162 Caribes;1174 Caribes
Kinmen 118.37 24.45|1150 Dinastia Ming;1162 Dinastia Ming;1174 Dinastia Ming
Hong_Kong 114.15 22.35|1150 Dinastia Ming;1162 Dinastia Ming;1174 Dinastia Ming
Palembang 104.75 -2.98|1150 Reino de Palembang;1162 Reino de Palembang;1174 Reino de Palembang
Guastalla 10.65 44.92|1150 Condado de Gua;1162 Condado de Gua;1174 Condado de Gua
Halberstadt 11.05 51.9|1150 Principado-Bispado de Halb;1162 Principado-Bispado de Halb;1174 Principado-Bispado de Halb
Dege 98.58 31.81|1150 Kham;1162 Kham;1174 Kham
Guiyang 106.7 26.6|1150 Dinastia Ming;1162 Dinastia Ming;1174 Dinastia Ming
Guilin 110.28 25.28|1150 Dinastia Ming;1162 Dinastia Ming;1174 Dinastia Ming
Zhoushan 122.1 30.05|1150 Dinastia Ming;1162 Dinastia Ming;1174 Dinastia Ming
Xiamen_45 118.1 24.5|1150 Dinastia Ming;1162 Dinastia Ming;1174 Dinastia Ming
Santa_Cruz_45 -64.75 17.73|1150 None;1162 None;1174 None
Xiamen 118.1 24.47|1150 Dinastia Ming;1162 Dinastia Ming;1174 Dinastia Ming
Santa_Cruz -64.75 17.73|1150 None;1162 None;1174 None
Bremen_Stade 9.47 53.6|1150 Príncipe-Arcebispado d;1162 Príncipe-Arcebispado d;1174 Príncipe-Arcebispado d
Nizhnekolymsk 160.9 68.5|1150 Povos da Sibéria (even;1162 Povos da Sibéria (even;1174 Povos da Sibéria (even
Xining 101.77 36.62|1150 Dinastia Ming;1162 Dinastia Ming;1174 Dinastia Ming
Castries -60.99 14.01|1150 Caribes;1162 Caribes;1174 Caribes
Richmond -77.44 37.54|1150 Povos algonquinos do l;1162 Povos algonquinos do l;1174 Povos algonquinos do l
Aberdeen -2.15 57.15|1150 Reino da Esc;1162 Reino da Esc;1174 Reino da Esc
Orange 4.81 44.14|1150 Principado de Or;1162 Principado de Or;1174 Principado de Or
Copenhague_45 12.53 55.67|1150 Dinamarca-N;1162 Dinamarca-N;1174 Dinamarca-N
Trondheim 10.4 63.4|1150 Dinamarca-N;1162 Dinamarca-N;1174 Dinamarca-N
Chita 113.5 52.05|1150 Transba;1162 Transba;1174 Transba
Ha_Tinh 105.88 18.34|1150 Đại Việt (d;1162 Đại Việt (d;1174 Đại Việt (d
Cidade_do_Cabo 18.45 -33.95|1150 Povos cois;1162 Povos cois;1174 Povos cois
Paramaribo -55.2 5.82|1150 Povos da Gui;1162 Povos da Gui;1174 Povos da Gui
Erie_PA -80.08 42.1|1150 Eries;1162 Eries;1174 Eries
Nerchinsk 116.55 51.98|1150 Transbai;1162 Transbai;1174 Transbai
Caiena -52.33 4.92|1150 Povos da Gui;1162 Povos da Gui;1174 Povos da Gui
Saint-Louis -16.5 16.03|1150 Povos e che;1162 Povos e che;1174 Povos e che
Dinant 4.92 50.255|1150 Principado-Bispado de L;1162 Principado-Bispado de L;1174 Principado-Bispado de L
Estrasburgo 7.75 48.58|1150 Cidade Livre;1162 Cidade Livre;1174 Cidade Livre
Zweibrücken 7.36 49.25|1150 Ducado do Pal;1162 Ducado do Pal;1174 Ducado do Pal
Halle 11.97 51.48|1150 Arcebispado;1162 Arcebispado;1174 Arcebispado
Brunsvique 10.52 52.27|1150 Cidade de B;1162 Cidade de B;1174 Cidade de B
Oldenburg 8.21 53.14|1150 Condado de Old;1162 Condado de Old;1174 Condado de Old
Khotyn 26.49 48.51|1150 Principado da Mol;1162 Principado da Mol;1174 Principado da Mol
Hualien 121.55 23.98|1150 Povos indígenas de T;1162 Povos indígenas de T;1174 Povos indígenas de T
Guam 144.79 13.45|1150 Guam (c;1162 Guam (c;1174 Guam (c
Filadélfia -75.17 39.98|1150 Lenapes;1162 Lenapes;1174 Lenapes
Cafayate -65.98 -26.07|1150 Vales;1162 Vales;1174 Vales
Ayawaso -0.28 5.68|1150 Reino de Acra;1162 Reino de Acra;1174 Reino de Acra
Bulawayo 28.58 -20.15|1150 Reino de Butua;1162 Reino de Butua;1174 Reino de Butua
Dubrovnik 18.1 42.65|1150 República de Rag;1162 República de Rag;1174 República de Rag
Iași 27.59 47.16|1150 Principado da Mol;1162 Principado da Mol;1174 Principado da Mol
Abakan 91.4 53.7|1150 Quirguizes;1162 Quirguizes;1174 Quirguizes
Saigon 106.7 10.78|1150 Reino do Camb;1162 Reino do Camb;1174 Reino do Camb
Havana -82.38 23.13|1150 Cuba/Capitania;1162 Cuba/Capitania;1174 Cuba/Capitania
Hotin 26.49 48.51|1150 Principado da Moldávia;1162 Principado da Moldávia;1174 Principado da Moldávia
Petropavlovsk-Kamchatski 158.65 53.02|1150 Itelmenes;1162 Itelmenes;1174 Itelmenes
Bencoolen 102.26 -3.8|1150 Sumatra;1162 Sumatra;1174 Sumatra
Lexington -84.5 38.04|1150 Vale do Ohio;1162 Vale do Ohio;1174 Vale do Ohio
Columbus -83.0 39.96|1150 Vale do Ohio;1162 Vale do Ohio;1174 Vale do Ohio
Barcelonnette 6.65 44.39|1150 Ducado de Sab;1162 Ducado de Sab;1174 Ducado de Sab
Liège 5.57 50.64|1150 Principado-Bispado de Liège;1162 Principado-Bispado de Liège;1174 Principado-Bispado de Liège
Celle 10.08 52.62|1150 Principado de Lun;1162 Principado de Lun;1174 Principado de Lun
Quedlinburg 11.15 51.79|1150 Estados men;1162 Estados men;1174 Estados men
Nordhausen 10.79 51.5|1150 Estados men;1162 Estados men;1174 Estados men
Paramushir 155.8 50.35|1150 Ainus;1162 Ainus;1174 Ainus
Simushir 152.0 47.0|1150 Ainus;1162 Ainus;1174 Ainus
Kunashir 145.9 44.15|1150 Ainus;1162 Ainus;1174 Ainus
Kythira 23.0 36.2|1150 República de Ven;1162 República de Ven;1174 República de Ven
Nassau -77.35 25.06|1150 Bahamas;1162 Bahamas;1174 Bahamas
Ha_Tien 104.49 10.38|1150 Reino do Cam;1162 Reino do Cam;1174 Reino do Cam
Champasak 105.87 14.89|1150 Reino de Lan;1162 Reino de Lan;1174 Reino de Lan
Anadyr 177.0 64.8|1150 Chukotka;1162 Chukotka;1174 Chukotka
Barnaul 83.77 53.35|1150 Altai;1162 Altai;1174 Altai
Iqaluit -68.52 63.75|1150 Inuítes;1162 Inuítes;1174 Inuítes
Kuujjuaq -68.4 58.1|1150 Innus;1162 Innus;1174 Innus
Hanau 8.92 50.13|1150 Condado de Han;1162 Condado de Han;1174 Condado de Han
Craiova 23.8 44.32|1150 Principado da Val;1162 Principado da Val;1174 Principado da Val
Trivandrum 76.94 8.52|1150 Reino de Ven;1162 Reino de Ven;1174 Reino de Ven
Bhawanipatna 83.16 19.91|1150 Reino de Kal;1162 Reino de Kal;1174 Reino de Kal
Vĩnh_Long 105.97 10.25|1150 Reino do Cam;1162 Reino do Cam;1174 Reino do Cam
Cần_Thơ 105.78 10.04|1150 Reino do Cam;1162 Reino do Cam;1174 Reino do Cam
Allada 2.15 6.66|1150 Reino de All;1162 Reino de All;1174 Reino de All
Labé -12.28 11.32|1150 Povos;1162 Povos;1174 Povos
Riad 46.72 24.63|1150 Tribos;1162 Tribos;1174 Tribos
Natchez -91.4 31.56|1150 Natchez;1162 Natchez;1174 Natchez
Vila_Boa_de_Goiás -50.14 -15.93|1150 Povos;1162 Povos;1174 Povos
Nuuk -51.74 64.18|1150 Groenlândia (in;1162 Groenlândia (in;1174 Groenlândia (in
Swellendam 20.44 -34.02|1150 Povos coi;1162 Povos coi;1174 Povos coi
Bakhchysarai 33.86 44.75|1150 Canato da Crim;1162 Canato da Crim;1174 Canato da Crim
Kottayam 76.52 9.59|1150 Principados do c;1162 Principados do c;1174 Principados do c
Ras_al-Khaimah 55.96 25.78|1150 Xeicados;1162 Xeicados;1174 Xeicados
Kyebi -0.55 6.17|1150 Estados ak;1162 Estados ak;1174 Estados ak
Rio_Grande -52.1 -32.03|1150 Povos/Charrua/Minuano;1162 Povos/Charrua/Minuano;1174 Povos/Charrua/Minuano
Nioro -9.59 15.23|1150 Povos/Tribos;1162 Povos/Tribos;1174 Povos/Tribos
Porto_Alegre -51.23 -30.03|1150 Povos;1162 Povos;1174 Povos
Syracuse -76.15 43.05|1150 Confederação Haud;1162 Confederação Haud;1174 Confederação Haud
Echota -84.2 35.5|1150 Nação Cher;1162 Nação Cher;1174 Nação Cher
Victoria_SC 55.45 -4.62|1150 */-;1162 */-;1174 */-
Port_Stanley -59.79 -51.52|1150 */-/Ilhas Mal;1162 */-/Ilhas Mal;1174 */-/Ilhas Mal
Veneza 12.33 45.44|1150 República de Ven;1162 República de Ven;1174 República de Ven
Roma 12.48 41.89|1150 Estados Papais;1162 Estados Papais;1174 Estados Papais
Salzburgo 13.04 47.8|1150 Principado-Arce;1162 Principado-Arce;1174 Principado-Arce
Nuremberg 11.08 49.45|1150 Cidade Livre Imperial de Nur;1162 Cidade Livre Imperial de Nur;1174 Cidade Livre Imperial de Nur
Hamburgo 10.0 53.55|1150 Cidade Livre;1162 Cidade Livre;1174 Cidade Livre
Melitopol 35.37 46.85|1150 Canato da Cri;1162 Canato da Cri;1174 Canato da Cri
Leh 77.58 34.16|1150 Reino de Lad;1162 Reino de Lad;1174 Reino de Lad
Bhuj 69.67 23.25|1150 Reino de Kut;1162 Reino de Kut;1174 Reino de Kut
Ranchi 85.33 23.36|1150 Chefias;1162 Chefias;1174 Chefias
Jabalpur 79.95 23.17|1150 Reino de Gar;1162 Reino de Gar;1174 Reino de Gar
Jagdalpur 82.02 19.08|1150 Reino de Bas;1162 Reino de Bas;1174 Reino de Bas
Jumla 82.18 29.27|1150 Reinos Bai;1162 Reinos Bai;1174 Reinos Bai
Almora 79.66 29.6|1150 Reino de Kum;1162 Reino de Kum;1174 Reino de Kum
Imphal 93.94 24.81|1150 Reino de Man;1162 Reino de Man;1174 Reino de Man
Bangcoc 100.5 13.75|1150 Reino de Ayu;1162 Reino de Ayu;1174 Reino de Ayu
Patani 101.27 6.87|1150 Reino de Ayu/Sultanato de Pat;1162 Reino de Ayu/Sultanato de Pat;1174 Reino de Ayu/Sultanato de Pat
Phnom_Penh 104.92 11.56|1150 Reino do Cam;1162 Reino do Cam;1174 Reino do Cam
Penang 100.33 5.41|1150 Kedah;1162 Kedah;1174 Kedah
Banyuwangi 114.37 -8.22|1150 Reino de Bla;1162 Reino de Bla;1174 Reino de Bla
Naha 127.68 26.21|1150 Reino de Ry/Reino das Ry/Ryukyu;1162 Reino de Ry/Reino das Ry/Ryukyu;1174 Reino de Ry/Reino das Ry/Ryukyu
Murzuq 13.92 25.92|1150 Fezzan;1162 Fezzan;1174 Fezzan
Kilwa 39.51 -8.96|1150 Sultanato de Kil;1162 Sultanato de Kil;1174 Sultanato de Kil
Oió 3.93 7.85|1150 Império de Oió;1162 Império de Oió;1174 Império de Oió
Kano 8.52 12.0|1150 Estados hau;1162 Estados hau;1174 Estados hau
Graaff-Reinet 24.53 -32.25|1150 Povos/Khoi/San;1162 Povos/Khoi/San;1174 Povos/Khoi/San
Chattanooga -85.31 35.05|1150 Reserva/Nação Che;1162 Reserva/Nação Che;1174 Reserva/Nação Che
San_Francisco -122.42 37.77|1150 */-;1162 */-;1174 */-
San_Diego -117.16 32.72|1150 */-;1162 */-;1174 */-
Kingston -76.79 17.97|1150 Jamaica/Índias Ocid;1162 Jamaica/Índias Ocid;1174 Jamaica/Índias Ocid
Sydney 151.21 -33.87|1150 Povos;1162 Povos;1174 Povos
Alice_Springs 133.88 -23.7|1150 Arrernte;1162 Arrernte;1174 Arrernte
Auckland 174.76 -36.85|1150 Nova Zel;1162 Nova Zel;1174 Nova Zel
Honolulu -157.86 21.31|1150 Reino/Reinos/Ilhas Hav;1162 Reino/Reinos/Ilhas Hav;1174 Reino/Reinos/Ilhas Hav
Papeete -149.57 -17.54|1150 Taiti/Reino/Povos;1162 Taiti/Reino/Povos;1174 Taiti/Reino/Povos'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in re.split(r';(?! )',r):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q in('-','*None') if x in('*','-') else q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
