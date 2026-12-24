"""Prova do bloco 1175-1199: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades65.py [b65-formas.json]"""
import json,re,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b65-formas.json')); S=[s for s in S if s['y0']<=1885]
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
T='''Paris 2.35 48.86|1175 Reino da Fra;1199 Reino da Fra
Rouen 1.1 49.44|1188 Império Angevino (Hen;1189 Império Angevino (Ric;1199 Império Angevino (Joã
Évreux 1.15 49.02|1175 Império Ang;1199 Império Ang
Bordeaux -.58 44.84|1175 Império Ang;1199 Império Ang
Amiens 2.3 49.89|1184 Condado de Fla;1185 Reino da Fra
Arras 2.77 50.29|1190 Condado de Fla;1191 Reino da Fra
Gent 3.72 51.05|1190 Condado de Flandres (Fil;1191 Condado de Flandres (Balduíno VIII;1194 Condado de Flandres (Balduíno IX
Rennes -1.68 48.11|1180 Ducado da Bretanha (sob;1181 Ducado da Bretanha (God;1186 Ducado da Bretanha (Con;1196 Ducado da Bretanha (Art
Toulouse 1.44 43.6|1193 Condado de Toulouse (Raimundo V);1194 Condado de Toulouse (Raimundo VI)
Aix 5.45 43.53|1180 Condado da Provença (Rai;1181 Condado da Provença (San;1185 Condado da Provença (Afo
Londres -.12 51.5|1175 Reino da Ing;1199 Reino da Ing
Edimburgo -3.2 55.93|1175 Reino da Esc;1199 Reino da Esc
Rhuddlan -3.46 53.29|1194 Gwynedd do les;1195 Gwynedd (Lly
Caernarfon -4.27 53.14|1189 Gwynedd do oeste (Rho;1190 Gwynedd do oeste (fil
Welshpool -3.15 52.66|1194 Powys (Owa;1195 Powys (Gwe
Aberystwyth -4.08 52.41|1196 Deheubarth (Rhy;1197 Deheubarth (fil
Munique 11.58 48.14|1179 Ducado da Baviera (Hen;1180 Ducado da Baviera (Otã;1183 Ducado da Baviera (Luí
Viena 16.37 48.21|1176 Ducado da Áustria (Hen;1177 Ducado da Áustria (Leo;1192 Áustria e Est;1194 Ducado da Áustria (Fre;1198 Áustria e Est
Graz 15.44 47.07|1179 Marca da Est;1180 Ducado da Estíria (Ota;1192 Áustria e Est;1194 Ducado da Estíria (Leo;1198 Áustria e Est
Praga 14.42 50.09|1197 Ducado da Boê;1198 Reino da Boê
Meissen 13.47 51.16|1189 Marca de Meissen (Otã;1190 Marca de Meissen (Alb;1195 Marca de Meissen (sob;1198 Marca de Meissen (Die
Besançon 6.02 47.24|1189 Franco-Condado (Fre;1190 Franco-Condado (Otã
Copenhague 12.57 55.68|1175 Reino da Din;1199 Reino da Din
Östersund 14.64 63.18|1177 Jämtland;1178 Reino da Nor
Palermo 13.36 38.12|1188 Reino da Sicília (Gui;1189 Reino da Sicília (Tan;1194 Reino da Sicília (Hen;1197 Reino da Sicília (Con;1198 Reino da Sicília (Fre
Leão -5.57 42.6|1175 Reino de Leão;1199 Reino de Leão
Burgos -3.7 42.34|1175 Reino de Castela;1199 Reino de Castela
Vitória -2.67 42.85|1175 Reino de Navarra;1199 Reino de Navarra
Cuenca -2.14 40.07|1176 Califado Alm;1177 Reino de Castela
Ciudad_Real -3.93 38.99|1194 Reino de Castela;1195 Califado Alm
Córdoba -4.78 37.89|1175 Califado Alm;1199 Califado Alm
Palma 2.65 39.57|1175 Ilhas Bal;1199 Ilhas Bal
Lisboa -9.14 38.72|1175 Reino de Portugal;1199 Reino de Portugal
Alcácer -8.51 38.37|1190 Reino de Portugal;1191 Califado Alm
Silves -8.44 37.19|1188 Califado Alm;1189 Reino de Portugal;1191 Califado Alm
Riga 24.11 56.95|1175 Livônios;1199 Livônios
Tartu 26.72 58.38|1175 Estonianos;1199 Estonianos
Cracóvia 19.94 50.06|1176 Cracóvia e Grande;1177 Polônia (Cas;1194 Cracóvia e San;1198 Cracóvia e Grande
Sandomierz 21.75 50.68|1176 Sandomierz (Cas;1177 Polônia (Cas;1194 Cracóvia e San;1198 Sandomierz e Maz
Płock 19.7 52.55|1185 Mazóvia e Cuj;1186 Polônia (Cas;1194 Cracóvia e San;1198 Sandomierz e Maz
Poznań 16.93 52.41|1176 Cracóvia e Grande;1177 Grande Polônia (Odo;1182 Grande Polônia (Mie;1198 Cracóvia e Grande
Gdańsk 18.65 54.35|1175 Pomerélia;1199 Pomerélia
Vilnius 25.28 54.69|1175 Lituânia (duq;1199 Lituânia (duq
Kiev 30.52 50.45|1175 Principado de Kiev;1199 Principado de Kiev
Halych 24.7 49.0|1186 Galícia (Yar;1187 Galícia (Vla;1188 Galícia (ocu;1189 Galícia (Vla;1199 Galícia e Vol
Volodymyr 24.32 50.85|1198 Volínia (Rom;1199 Galícia e Vol
Vladimir 40.41 56.13|1175 Grão-Principado de Mos;1199 Grão-Principado de Mos
Novgorod 31.27 58.52|1175 República de Nov;1199 República de Nov
Bolgar 49.05 54.97|1175 Bulgária do Vol;1199 Bulgária do Vol
Budapeste 19.04 47.5|1175 Reino da Hun;1199 Reino da Hun
Zadar 15.24 44.12|1180 República de Ven;1181 Reino da Hun
Split 16.44 43.51|1180 Império Biz;1181 Reino da Hun
Sarajevo 18.41 43.86|1179 Império Biz;1180 Banato da Bós
Belgrado 20.46 44.8|1181 Império Biz;1182 Reino da Hun;1185 Império Biz
Kotor 18.77 42.42|1185 Principado da Dóc;1186 Reino da Sér
Pristina 21.16 42.66|1182 Império Biz;1183 Reino da Sér
Niš 21.9 43.32|1182 Império Biz;1183 Reino da Sér;1190 Império Biz
Krujë 19.79 41.51|1189 Império Biz;1190 Principado de Arb
Durrës 19.45 41.32|1184 Império Biz;1185 Reino da Sicília;1186 Império Biz
Tarnovo 25.62 43.08|1184 Império Biz;1185 Império Búlgaro (Pedro e;1196 Império Búlgaro (Pedro);1197 Império Búlgaro (Kal
Varna 27.91 43.21|1175 Império Biz;1199 Império Biz
Sofia 23.32 42.7|1194 Império Biz;1195 Império Búl
Plovdiv 24.75 42.15|1175 Império Biz;1199 Império Biz
Prosek 22.2 41.4|1196 Império Biz;1197 Prosek
Tessalônica 22.94 40.64|1175 Império Biz;1199 Império Biz
Atenas 23.73 37.98|1175 Império Biz;1199 Império Biz
Constantinopla 28.95 41.01|1175 Império Biz;1199 Império Biz
Argostoli 20.5 38.2|1184 Império Biz;1185 Cefalônia e Zac
Nicósia 33.36 35.17|1184 Império Biz;1185 Chipre (Isa;1191 Chipre (Ord;1192 Senhorio de Chi;1197 Reino de Chi
Trebizonda 39.72 41.0|1175 Império Biz;1199 Império Biz
Konya 32.48 37.87|1175 Sultanato de Rum;1199 Sultanato de Rum
Eskişehir 30.52 39.78|1181 Império Biz;1182 Sultanato de Rum
Malatya 38.31 38.35|1177 Danismêndidas;1178 Sultanato de Rum
Tarsus 34.9 36.92|1182 Império Biz;1183 Principado Arm
Diyarbakır 40.23 37.91|1182 Amid;1183 Artúquidas
Urfa 38.79 37.16|1181 Mosul;1182 Sultanato Aiúbida (Sal;1193 Sultanato Aiúbida (Al-A
Ani 43.57 40.51|1198 Ani;1199 Reino da Geó
Tbilisi 44.8 41.7|1175 Reino da Geó;1199 Reino da Geó
Tabriz 46.29 38.08|1175 Atabeis;1199 Atabeis
Alepo 37.16 36.2|1182 Alepo (zên;1183 Sultanato Aiúbida (Sal;1193 Aiúbidas de Alepo
Damasco 36.3 33.51|1192 Sultanato Aiúbida (Sal;1193 Aiúbidas de Damasco (Al-Afd;1196 Sultanato Aiúbida (Al-A
Cairo 31.24 30.05|1192 Sultanato Aiúbida (Sal;1193 Egito aiúbida (Al-Az;1198 Egito aiúbida (Al-Ma
Jerusalém 35.23 31.78|1186 Reino de Jer;1187 Sultanato Aiúbida (Sal;1193 Aiúbidas de Damasco;1196 Sultanato Aiúbida (Al-A
Acre 35.08 32.93|1186 Reino de Jer;1187 Sultanato Aiúbida (Sal;1191 Reino de Jer
Tiro 35.2 33.27|1186 Reino de Jer;1187 Reino de Jer;1199 Reino de Jer
Beirute 35.5 33.89|1186 Reino de Jer;1187 Sultanato Aiúbida (Sal;1193 Beirute;1197 Reino de Jer
Jafa 34.76 32.05|1186 Reino de Jer;1187 Sultanato Aiúbida (Sal;1191 Reino de Jer;1197 Sultanato Aiúbida (Al-A
Trípoli_do_Líbano 35.85 34.44|1175 Condado de Trí;1199 Condado de Trí
Antioquia 36.16 36.2|1175 Principado de Ant;1199 Principado de Ant
Latakia 35.79 35.52|1187 Principado de Ant;1188 Sultanato Aiúbida (Sal
Bagdá 44.37 33.31|1175 Califado Abá;1199 Califado Abá
Mosul 43.13 36.34|1175 Mosul;1199 Mosul
Hamadan 48.51 34.8|1190 Sultanato Seljúcida do Iraque (sob;1191 Sultanato Seljúcida do Iraque (Tug;1194 Império Cor;1195 Califado Abá;1196 Império Cor
Isfahan 51.67 32.65|1193 Sultanato Seljúcida do Ira;1194 Império Cor
Shiraz 52.53 29.6|1175 Fars;1199 Fars
Kerman 57.08 30.28|1186 Sultanato Seljúcida de Ker;1187 Kerman (ogu
Nishapur 58.8 36.21|1186 Emirado de Nis;1187 Império Cor
Merv 61.83 37.6|1180 Oguzes;1181 Khorasan;1193 Império Cor
Herat 62.2 34.35|1175 Império Ghú;1199 Império Ghú
Balkh 66.9 36.75|1197 Balkh;1198 Império Ghú
Samarcanda 66.97 39.65|1175 Canato Car;1199 Canato Car
Urgench 59.15 42.3|1175 Império Cor;1199 Império Cor
Kashgar 75.99 39.47|1175 Kara Khi;1199 Kara Khi
Lahore 74.34 31.55|1185 Reino Gaz;1186 Império Ghú
Peshawar 71.58 34.01|1178 Reino Gaz;1179 Império Ghú
Multan 71.47 30.2|1175 Império Ghú;1199 Império Ghú
Délhi 77.21 28.65|1192 Reino Cha;1193 Império Ghú
Ajmer 74.64 26.45|1191 Reino Cha
Kannauj 79.92 27.05|1175 Reino Gah
Benares 83.0 25.32|1193 Reino Gah;1194 Império Ghú
Gwalior 78.18 26.22|1195 Kachchh;1196 Império Ghú
Patan 72.13 23.85|1175 Reino Sol;1199 Reino Sol
Kalyani 77.0 17.87|1183 Kalachuris;1184 Chalukyas
Devagiri 75.2 19.94|1186 Reino Seu;1187 Reino Yad;1199 Reino Yad
Halebidu 76.0 13.21|1175 Reino Hoy;1199 Reino Hoy
Thanjavur 79.13 10.79|1175 Império Cho;1199 Império Cho
Gaur 88.13 24.87|1175 Reino dos Sen;1199 Reino dos Sen
Polonnaruwa 81.0 7.94|1175 Reino de Pol;1199 Reino de Pol
Pagan 94.86 21.17|1175 Reino de Pag;1199 Reino de Pag
Angkor 103.87 13.41|1175 Império Khm;1199 Império Khm
Vijaya 109.08 13.93|1189 Champa;1190 Champa (ocu;1192 Champa
Hanói 105.85 21.03|1175 Đại Việt (dinastia Lý;1199 Đại Việt (dinastia Lý
Hangzhou 120.16 30.25|1175 Dinastia Song;1199 Dinastia Song
Pequim 116.4 39.9|1175 Dinastia Jin;1199 Dinastia Jin
Yinchuan 106.23 38.49|1175 Xia Oci;1199 Xia Oci
Dali 100.16 25.7|1175 Reino de Dali;1199 Reino de Dali
Hiraizumi 141.11 38.99|1188 Fujiwara
Kediri 112.0 -7.82|1175 Reino de Ked;1199 Reino de Ked
Marraquexe -8.0 31.63|1175 Califado Alm;1199 Califado Alm
Túnis 10.17 36.8|1175 Califado Alm;1199 Califado Alm
Bugia 5.08 36.75|1183 Califado Alm;1184 Banu Gha;1185 Califado Alm
Trípoli_da_Líbia 13.19 32.89|1175 Trípoli e Gab;1194 Trípoli e Gab;1195 Ifríquia
Aden 45.03 12.8|1180 Iêmen aiúbida (Tur;1181 Iêmen aiúbida (Tug;1197 Iêmen aiúbida (Al-M
Lalibela 39.04 12.03|1175 Reino Zagwe;1199 Reino Zagwe
Koumbi_Saleh -7.97 15.77|1175 Império de Gana;1199 Império de Gana
Divriği 38.12 39.37|1175 Mengujek;1199 Mengujek
Verona 10.99 45.44|1175 Comuna de Verona;1187 Comuna de Verona;1199 Comuna de Verona
Valência -.38 39.47|1175 Califado Alm;1187 Califado Alm;1199 Califado Alm
Kuressaare 22.49 58.25|1175 Saaremaa;1187 Saaremaa;1199 Saaremaa
Sarai 47.5 47.2|1175 Cumânia;1187 Cumânia;1199 Cumânia
Kaifeng 114.3 34.8|1175 Dinastia Jin;1187 Dinastia Jin;1199 Dinastia Jin
Kaesong 126.55 37.97|1175 Reino de Gor;1187 Reino de Gor;1199 Reino de Gor
Fez -5.0 34.03|1175 Califado Alm;1187 Califado Alm;1199 Califado Alm
Trípoli 13.19 32.88|1175 Ifríquia;1187 Ifríquia;1199 Ifríquia
Faro -7.93 37.02|1175 Califado Alm;1187 Califado Alm;1199 Califado Alm
Kaliningrad 20.51 54.71|1175 Sambianos;1187 Sambianos;1199 Sambianos
Alamut 50.59 36.44|1175 Estado niz;1187 Estado niz;1199 Estado niz
Pyongyang 125.75 39.02|1175 Reino de Gor;1187 Reino de Gor;1199 Reino de Gor
Estocolmo 18.07 59.33|1175 Reino da Sué;1187 Reino da Sué;1199 Reino da Sué
Klagenfurt 14.31 46.62|1175 Caríntia e Car;1187 Caríntia e Car;1199 Caríntia e Car
Salônica 22.94 40.64|1175 Império de Nic;1187 Império de Nic;1199 Império de Nic
Ioannina 20.85 39.66|1175 Despotado do Épi;1187 Despotado do Épi;1199 Despotado do Épi
Ceuta -5.32 35.89|1175 Ceuta e Tân;1187 Ceuta e Tân;1199 Ceuta e Tân
Tunes 10.17 36.8|1175 Reino Haf;1187 Reino Haf;1199 Reino Haf
Seul 126.98 37.57|1175 Goryeo;1187 Goryeo;1199 Goryeo
Dambadeniya 80.15 7.37|1175 Reino de Dam;1187 Reino de Dam;1199 Reino de Dam
Bagan 94.87 21.17|1175 Reino de Pag;1187 Reino de Pag;1199 Reino de Pag
Innsbruck 11.4 47.27|1175 Tirol (Mei;1187 Tirol (Mei;1199 Tirol (Mei
Fuzhou 119.3 26.08|1175 Dinastia Song;1187 Dinastia Song;1199 Dinastia Song
Warangal 79.6 17.97|1175 Reino Kak;1187 Reino Kak;1199 Reino Kak
Daulatabad 75.21 19.94|1175 Reino Yad;1187 Reino Yad;1199 Reino Yad
Dublin -6.26 53.35|1175 Reino da Ing;1187 Reino da Ing;1199 Reino da Ing
Trenčín 18.04 48.89|1175 Reino da Hun;1187 Reino da Hun;1199 Reino da Hun
Oristano 8.6 39.9|1175 Juizado de Arb;1187 Juizado de Arb;1199 Juizado de Arb
Calais 1.86 50.95|1175 Reino da Fra;1187 Reino da Fra;1199 Reino da Fra
Abbeville 1.83 50.1|1175 Ponthieu;1187 Ponthieu;1199 Ponthieu
Perpignan 2.9 42.7|1175 Reino de Maiorca;1187 Reino de Maiorca;1199 Reino de Maiorca
Mostar 17.81 43.34|1175 Reino da Sér;1187 Reino da Sér;1199 Reino da Sér
Bursa 29.06 40.18|1175 Império Biz;1187 Império Biz;1199 Império Biz
Lausana_Moudon 6.8 46.67|1175 Baronia de Vaud;1187 Baronia de Vaud;1199 Baronia de Vaud
Bruxelas 4.35 50.85|1175 Ducado de Brabante (Jo;1187 Ducado de Brabante (Jo;1199 Ducado de Brabante (Jo
Świdnica 16.49 50.84|1175 Ducado de Świd;1187 Ducado de Świd;1199 Ducado de Świd
Freiburg 7.85 48.0|1175 Condado de Fre;1187 Condado de Fre;1199 Condado de Fre
Zurique 8.65 47.4|1175 Cidade Livre;1187 Cidade Livre;1199 Cidade Livre
Lüneburg 10.41 53.25|1175 Principado de Lün;1187 Principado de Lün;1199 Principado de Lün
Schwerin 11.41 53.63|1175 Condado de Schw;1187 Condado de Schw;1199 Condado de Schw
Arnsberg 8.08 51.4|1175 Condado de Arn;1187 Condado de Arn;1199 Condado de Arn
Bergen 5.33 60.39|1175 Reino da Noruega (Mag;1187 Reino da Noruega (Mag;1199 Reino da Noruega (Mag
Visby 18.3 57.63|1175 Reino da Suécia;1187 Reino da Suécia;1199 Reino da Suécia
Gênova 8.93 44.41|1175 República de Gên;1187 República de Gên;1199 República de Gên
Pavia 9.16 45.19|1175 Pavia;1187 Pavia;1199 Pavia
Forlì 12.04 44.22|1175 Forlì;1187 Forlì;1199 Forlì
Viterbo 12.11 42.42|1175 Viterbo e;1187 Viterbo e;1199 Viterbo e
Volterra 10.86 43.4|1175 Comuna de Vol;1187 Comuna de Vol;1199 Comuna de Vol
Trieste 13.77 45.65|1175 Comuna de Tri;1187 Comuna de Tri;1199 Comuna de Tri
Barcelona 2.17 41.39|1175 Coroa de Ara;1187 Coroa de Ara;1199 Coroa de Ara
Ronda -5.17 36.74|1175 Sultanato Mer;1187 Sultanato Mer;1199 Sultanato Mer
Vidin 22.87 43.99|1175 Império Búl;1187 Império Búl;1199 Império Búl
Belgrado_Kragujevac 20.92 44.01|1175 Império Sér;1187 Império Sér;1199 Império Sér
Vlorë 19.49 40.47|1175 Império Sér;1187 Império Sér;1199 Império Sér
Edirne 26.55 41.68|1175 Império Biz;1187 Império Biz;1199 Império Biz
Bucareste 26.1 44.43|1175 Principado da Val;1187 Principado da Val;1199 Principado da Val
Suceava 26.25 47.65|1175 Moldávia (mar;1187 Moldávia (mar;1199 Moldávia (mar
Chernihiv 31.29 51.5|1175 Chernigov;1187 Chernigov;1199 Chernigov
Briansk 34.36 53.24|1175 Principado de Bri;1187 Principado de Bri;1199 Principado de Bri
Moscou 37.62 55.75|1175 Grão-Principado de Mos;1187 Grão-Principado de Mos;1199 Grão-Principado de Mos
Azov 39.42 47.11|1175 Horda de Ouro;1187 Horda de Ouro;1199 Horda de Ouro
Ancara 32.86 39.93|1175 Sultanato de Ere;1187 Sultanato de Ere;1199 Sultanato de Ere
Sis_Kozan 35.81 37.45|1175 Reino Armênio;1187 Reino Armênio;1199 Reino Armênio
Gorgan 54.43 36.84|1175 Khorasan;1187 Khorasan;1199 Khorasan
Sonargaon_Daca 90.4 23.75|1175 Bengala ori;1187 Bengala ori;1199 Bengala ori
Pandua_Gaur 88.13 24.95|1175 Bengala oci;1187 Bengala oci;1199 Bengala oci
Kanchipuram 79.7 12.83|1175 Tondaim;1187 Tondaim;1199 Tondaim
Thatta 67.92 24.75|1175 Sind (din;1187 Sind (din;1199 Sind (din
Ayutthaya_Suphan 100.12 14.47|1175 Reino de Sup;1187 Reino de Sup;1199 Reino de Sup
Lopburi 100.65 14.8|1175 Reino de Lav;1187 Reino de Lav;1199 Reino de Lav
Pinya_Ava 96.0 21.75|1175 Reino de Pin;1187 Reino de Pin;1199 Reino de Pin
Monywa 95.14 22.11|1175 Reino de Sag;1187 Reino de Sag;1199 Reino de Sag
Lhasa 91.1 29.65|1175 Tibete (Sak;1187 Tibete (Sak;1199 Tibete (Sak
Hamhung 127.54 39.92|1175 Império Yuan;1187 Império Yuan;1199 Império Yuan
Dongola 30.48 19.17|1175 Makúria;1187 Makúria;1199 Makúria
Timbuctu -3.0 16.77|1175 Império do Mali;1187 Império do Mali;1199 Império do Mali
Tenochtitlan -99.13 19.43|1175 *;1187 *;1199 *
Kunming 102.71 25.04|1175 Império Yuan;1187 Império Yuan;1199 Império Yuan
Brest -4.49 48.39|1175 Brest (Ing;1187 Brest (Ing;1199 Brest (Ing
Besançon_Dole 5.49 47.1|1175 Artois e;1187 Artois e;1199 Artois e
Arnhem 5.91 51.98|1175 Ducado de Gueldres;1187 Ducado de Gueldres;1199 Ducado de Gueldres
Jülich 6.36 50.92|1175 Ducado de Jül;1187 Ducado de Jül;1199 Ducado de Jül
Brno 16.61 49.2|1175 Margraviato da Mor;1187 Margraviato da Mor;1199 Margraviato da Mor
Erfurt_Gota 10.71 50.95|1175 Turíngia e;1187 Turíngia e;1199 Turíngia e
Malmö 13.0 55.6|1175 Castelos;1187 Castelos;1199 Castelos
Lochmaben -3.44 55.13|1175 Reino da Ing;1187 Reino da Ing;1199 Reino da Ing
Belluno 12.21 46.14|1175 Terras dos Hab;1187 Terras dos Hab;1199 Terras dos Hab
Pisa 10.4 43.72|1175 República de Pisa;1187 República de Pisa;1199 República de Pisa
Siena 11.33 43.32|1175 República de Siena;1187 República de Siena;1199 República de Siena
Perugia 12.39 43.11|1175 Comuna de Per;1187 Comuna de Per;1199 Comuna de Per
Corte 9.15 42.31|1175 Córsega;1187 Córsega;1199 Córsega
Nice 7.27 43.7|1175 Condado da Prov;1187 Condado da Prov;1199 Condado da Prov
Sófia 23.32 42.7|1175 Czarado da Bul;1187 Czarado da Bul;1199 Czarado da Bul
Prilep 21.55 41.35|1175 Reino de Pri;1187 Reino de Pri;1199 Reino de Pri
Kruševac 21.33 43.58|1175 Principado da Sérvia (Laz;1187 Principado da Sérvia (Laz;1199 Principado da Sérvia (Laz
Corfu 19.88 39.6|1175 Reino de Nápoles;1187 Reino de Nápoles;1199 Reino de Nápoles
Kayseri 35.48 38.72|1175 Sultanato de Ere;1187 Sultanato de Ere;1199 Sultanato de Ere
Smolensk 32.05 54.78|1175 Principado de Smo;1187 Principado de Smo;1199 Principado de Smo
Nizhny_Novgorod 44.0 56.32|1175 Principado de Niz;1187 Principado de Niz;1199 Principado de Niz
Astracã_Sarai 47.0 47.2|1175 Horda;1187 Horda;1199 Horda
Sabzevar 57.68 36.21|1175 Sarbad;1187 Sarbad;1199 Sarbad
Goa 73.9 15.4|1175 Sultanato Bah;1187 Sultanato Bah;1199 Sultanato Bah
Yoshino 135.86 34.36|1175 Corte do Sul;1187 Corte do Sul;1199 Corte do Sul
Singapura 103.85 1.29|1175 Reino de Sin;1187 Reino de Sin;1199 Reino de Sin
Orléans 1.9 47.9|1175 Reino da Fra;1187 Reino da Fra;1199 Reino da Fra
Haia 4.31 52.08|1175 Holanda, Zelândia e Hainaut (W;1187 Holanda, Zelândia e Hainaut (W;1199 Holanda, Zelândia e Hainaut (W
Harlech -4.11 52.86|1175 Reino da Ing;1187 Reino da Ing;1199 Reino da Ing
Wittenberg 12.65 51.87|1175 Eleitorado da Sax;1187 Eleitorado da Sax;1199 Eleitorado da Sax
Dresden 13.74 51.05|1175 Margraviato de Mei;1187 Margraviato de Mei;1199 Margraviato de Mei
Kaunas 23.9 54.9|1175 Grão-Ducado da Lit;1187 Grão-Ducado da Lit;1199 Grão-Ducado da Lit
Udine 13.24 46.06|1175 Patriarcado de Aqu;1187 Patriarcado de Aqu;1199 Patriarcado de Aqu
Malaca 102.25 2.2|1175 Chefias mal;1187 Chefias mal;1199 Chefias mal
Texcoco -98.88 19.51|1175 Acolhuacan;1187 Acolhuacan;1199 Acolhuacan
Sassari 8.56 40.73|1175 Julgado;1187 Julgado;1199 Julgado
Alghero 8.32 40.56|1175 Coroa de Ara;1187 Coroa de Ara;1199 Coroa de Ara
Reims 4.03 49.25|1175 França (Hen;1187 França (Hen;1199 França (Hen
Le_Mans .2 48.0|1175 França (Hen;1187 França (Hen;1199 França (Hen
Ingolstadt 11.42 48.76|1175 Ducado da Baviera-Ing;1187 Ducado da Baviera-Ing;1199 Ducado da Baviera-Ing
Ravena 12.2 44.42|1175 Senhorio de Rav;1187 Senhorio de Rav;1199 Senhorio de Rav
İzmir 27.14 38.42|1175 Beilhique de Ayd;1187 Beilhique de Ayd;1199 Beilhique de Ayd
Cazã 49.1 55.79|1175 Horda de;1187 Horda de;1199 Horda de
Baçorá 47.8 30.48|1175 Jalaíridas;1187 Jalaíridas;1199 Jalaíridas
Cuttack 85.88 20.46|1175 Reino dos Gan;1187 Reino dos Gan;1199 Reino dos Gan
Jaffna 80.02 9.67|1175 Reino de Jaf;1187 Reino de Jaf;1199 Reino de Jaf
Mayapan -89.46 20.63|1175 Liga de May;1187 Liga de May;1199 Liga de May
Cusco -71.97 -13.52|1175 Reino de Cus;1187 Reino de Cus;1199 Reino de Cus
Calcídia 23.6 38.46|1175 República de Ven;1187 República de Ven;1199 República de Ven
Mitilene 26.55 39.1|1175 Senhorio de Les;1187 Senhorio de Les;1199 Senhorio de Les
Sinope 35.08 41.97|1175 Beilhique de Can;1187 Beilhique de Can;1199 Beilhique de Can
Alanya 32.0 36.55|1175 Beilhique de Ala;1187 Beilhique de Ala;1199 Beilhique de Ala
Jajce 17.27 44.34|1175 Reino da Bós;1187 Reino da Bós;1199 Reino da Bós
Caffa 35.38 45.03|1175 Gazária;1187 Gazária;1199 Gazária
Mangup 33.81 44.6|1175 Principado de The;1187 Principado de The;1199 Principado de The
Kilia 29.26 45.45|1175 Principado da Val;1187 Principado da Val;1199 Principado da Val
Yaroslavl 39.89 57.63|1175 Principado de Yar;1187 Principado de Yar;1199 Principado de Yar
Rostov 39.41 57.19|1175 Principado de Ros;1187 Principado de Ros;1199 Principado de Ros
Chojnice 17.56 53.7|1175 Estado da Ord;1187 Estado da Ord;1199 Estado da Ord
Malbork 19.03 54.04|1175 Estado da Ord;1187 Estado da Ord;1199 Estado da Ord
Königsberg 20.51 54.71|1175 Estado da Ord;1187 Estado da Ord;1199 Estado da Ord
Celje 15.27 46.23|1175 Condado de Cil;1187 Condado de Cil;1199 Condado de Cil
Kiel 10.13 54.32|1175 Schleswig;1187 Schleswig;1199 Schleswig
Kirkwall -2.96 58.98|1175 Dinamarca;1187 Dinamarca;1199 Dinamarca
Bayonne -1.47 43.49|1175 Guiena;1187 Guiena;1199 Guiena
Auch .58 43.65|1175 Condado de Arm;1187 Condado de Arm;1199 Condado de Arm
Perpinhã 2.9 42.7|1175 Coroa de Ara;1187 Coroa de Ara;1199 Coroa de Ara
Tânger -5.81 35.77|1175 Sultanato Mer;1187 Sultanato Mer;1199 Sultanato Mer
Cesena 12.24 44.14|1175 Senhorio de Ces;1187 Senhorio de Ces;1199 Senhorio de Ces
Famagusta 33.94 35.12|1175 Famagusta;1187 Famagusta;1199 Famagusta
Junagadh 70.46 21.52|1175 Junagadh;1187 Junagadh;1199 Junagadh
Quy Nhơn 109.0 13.85|1175 Champa;1187 Champa;1199 Champa
Taizz 44.02 13.58|1175 Sultanato Ras;1187 Sultanato Ras;1199 Sultanato Ras
Tombuctu -3.0 16.77|1175 Tuaregues;1187 Tuaregues;1199 Tuaregues
Djenné -4.55 13.9|1175 Reino de Dje;1187 Reino de Dje;1199 Reino de Dje
Tlaxcala -98.24 19.32|1175 Tlax;1187 Tlax;1199 Tlax
Breslávia 17.03 51.11|1175 Reino da Boêmia;1187 Reino da Boêmia;1199 Reino da Boêmia
Nancy 6.18 48.69|1175 Ducado da Lorena;1187 Ducado da Lorena;1199 Ducado da Lorena
Toro -5.39 41.52|1175 Coroa de Castela;1187 Coroa de Castela;1199 Coroa de Castela
Taraz 71.4 42.9|1175 Mogulistão;1187 Mogulistão;1199 Mogulistão
Oujda -1.9 34.68|1175 Sultanato Merínida;1187 Sultanato Merínida;1199 Sultanato Merínida
Zaqatala 46.65 41.62|1175 Reino da Geórgia;1187 Reino da Geórgia;1199 Reino da Geórgia
Cherdyn 56.48 60.4|1175 Grande Perm;1187 Grande Perm;1199 Grande Perm
Sudak 34.97 44.85|1175 Gazária (colônias genovesas);1187 Gazária (colônias genovesas);1199 Gazária (colônias genovesas)
Balaklava 33.6 44.52|1175 Gazária (colônias genovesas);1187 Gazária (colônias genovesas);1199 Gazária (colônias genovesas)
Kerch 36.47 45.35|1175 Gazária (colônias genovesas);1187 Gazária (colônias genovesas);1199 Gazária (colônias genovesas)
Veliky_Ustyug 46.3 60.76|1175 Ustyug (Dmitri Shemyaka);1187 Ustyug (Dmitri Shemyaka);1199 Ustyug (Dmitri Shemyaka)
Kandahar 65.71 31.61|1175 Sultanato Timúrida de Herat;1187 Sultanato Timúrida de Herat;1199 Sultanato Timúrida de Herat
Bukhara 64.42 39.77|1175 Samarcanda (timúrida Abdullah);1187 Samarcanda (timúrida Abdullah);1199 Samarcanda (timúrida Abdullah)
Tasquente 69.28 41.31|1175 Samarcanda (timúrida Abdullah);1187 Samarcanda (timúrida Abdullah);1199 Samarcanda (timúrida Abdullah)
Hami 93.51 42.83|1175 Mogulistão;1187 Mogulistão;1199 Mogulistão
Tashkent 69.25 41.3|1175 Samarcanda (timúrida Abdullah);1187 Samarcanda (timúrida Abdullah);1199 Samarcanda (timúrida Abdullah)
Yverdon 6.64 46.78|1175 Ducado de Saboia;1187 Ducado de Saboia;1199 Ducado de Saboia
Venlo 6.17 51.37|1175 Estado Borgonhês (Filipe, o Bom);1187 Estado Borgonhês (Filipe, o Bom);1199 Estado Borgonhês (Filipe, o Bom)
Bautzen 14.42 51.18|1175 Reino da Boêmia;1187 Reino da Boêmia;1199 Reino da Boêmia
Demak 110.64 -6.89|1175 Império Majapahit;1187 Império Majapahit;1199 Império Majapahit
Antuérpia 4.4 51.22|1175 Estado Borgonhês (Filipe, o Bom);1187 Estado Borgonhês (Filipe, o Bom);1199 Estado Borgonhês (Filipe, o Bom)
Cambrai 3.24 50.18|1175 Estado Borgonhês (Filipe, o Bom);1187 Estado Borgonhês (Filipe, o Bom);1199 Estado Borgonhês (Filipe, o Bom)
Breda_NL 4.78 51.59|1175 Estado Borgonhês (Filipe, o Bom);1187 Estado Borgonhês (Filipe, o Bom);1199 Estado Borgonhês (Filipe, o Bom)
Amsterdã 4.9 52.37|1175 Estado Borgonhês (Filipe, o Bom);1187 Estado Borgonhês (Filipe, o Bom);1199 Estado Borgonhês (Filipe, o Bom)
Semarang 110.42 -7.1|1175 Império Majapahit;1187 Império Majapahit;1199 Império Majapahit
Bergen_op_Zoom 4.29 51.49|1175 Estado Borgonhês (Filipe, o Bom);1187 Estado Borgonhês (Filipe, o Bom);1199 Estado Borgonhês (Filipe, o Bom)
Yogyakarta 110.36 -7.8|1175 Império Majapahit;1187 Império Majapahit;1199 Império Majapahit
Bois-le-Duc 5.3 51.69|1175 Estado Borgonhês (Filipe, o Bom);1187 Estado Borgonhês (Filipe, o Bom);1199 Estado Borgonhês (Filipe, o Bom)
Montmédy 5.37 49.52|1175 Estado Borgonhês (Filipe, o Bom);1187 Estado Borgonhês (Filipe, o Bom);1199 Estado Borgonhês (Filipe, o Bom)
Ypres 2.88 50.85|1175 Estado Borgonhês (Filipe, o Bom);1187 Estado Borgonhês (Filipe, o Bom);1199 Estado Borgonhês (Filipe, o Bom)
Odawara 139.15 35.26|1175 *Japão (xogunato Ashikaga);1187 *Japão (xogunato Ashikaga);1199 *Japão (xogunato Ashikaga)
Van 43.38 38.5|1175 Qara Qoyunlu (Ovelha Negra);1187 Qara Qoyunlu (Ovelha Negra);1199 Qara Qoyunlu (Ovelha Negra)
Mashhad 59.6 36.3|1175 Sultanato Tim;1187 Sultanato Tim;1199 Sultanato Tim
Erevan 44.51 40.18|1175 Qara Qoyunlu (Ovelha Negra);1187 Qara Qoyunlu (Ovelha Negra);1199 Qara Qoyunlu (Ovelha Negra)
Cabul 69.17 34.53|1175 Sultanato Timúrida de Herat;1187 Sultanato Timúrida de Herat;1199 Sultanato Timúrida de Herat
Samarkand 66.96 39.65|1175 Samarcanda;1187 Samarcanda;1199 Samarcanda
Andijan 72.34 40.78|1175 Samarcanda (timúrida Abdullah);1187 Samarcanda (timúrida Abdullah);1199 Samarcanda (timúrida Abdullah)
Áden 45.03 12.79|1175 Sultanato Rassúlida do Iêmen;1187 Sultanato Rassúlida do Iêmen;1199 Sultanato Rassúlida do Iêmen
Zabid 43.32 14.2|1175 Sultanato Rassúlida do Iêmen;1187 Sultanato Rassúlida do Iêmen;1199 Sultanato Rassúlida do Iêmen
Moca 43.25 13.32|1175 Sultanato Rassúlida do Iêmen;1187 Sultanato Rassúlida do Iêmen;1199 Sultanato Rassúlida do Iêmen
Kirkuk 44.39 35.47|1175 Qara Qoyunlu (Ovelha Negra);1187 Qara Qoyunlu (Ovelha Negra);1199 Qara Qoyunlu (Ovelha Negra)
Erivã 44.51 40.18|1175 Qara Qoyunlu (Ovelha Negra);1187 Qara Qoyunlu (Ovelha Negra);1199 Qara Qoyunlu (Ovelha Negra)
Kapan 46.41 39.2|1175 Qara Qoyunlu (Ovelha Negra);1187 Qara Qoyunlu (Ovelha Negra);1199 Qara Qoyunlu (Ovelha Negra)
Tóquio 139.69 35.69|1175 *Japão (xogunato Ashikaga);1187 *Japão (xogunato Ashikaga);1199 *Japão (xogunato Ashikaga)
Ardabil 48.29 38.25|1175 Qara Qoyunlu (Ovelha Negra);1187 Qara Qoyunlu (Ovelha Negra);1199 Qara Qoyunlu (Ovelha Negra)
Klaipėda 21.13 55.71|1175 Estado da Ordem Teutônica;1187 Estado da Ordem Teutônica;1199 Estado da Ordem Teutônica
Teerã 51.40 35.69|1175 Pérsia central (timúrida Muhammad);1187 Pérsia central (timúrida Muhammad);1199 Pérsia central (timúrida Muhammad)
Hetauda 85.03 27.43|1175 Chefias do Terai central (Nepal);1187 Chefias do Terai central (Nepal);1199 Chefias do Terai central (Nepal)
Saluzzo 7.49 44.65|1175 Marquesado de Sal;1187 Marquesado de Sal;1199 Marquesado de Sal
Shaki 47.17 41.2|1175 Shaki (senhores locais);1187 Shaki (senhores locais);1199 Shaki (senhores locais)
Arzila -6.03 35.46|1175 Sultanato Merínida;1187 Sultanato Merínida;1199 Sultanato Merínida
Gifu 136.76 35.42|1175 *Japão (xogunato Ashikaga);1187 *Japão (xogunato Ashikaga);1199 *Japão (xogunato Ashikaga)
Bharatpur 77.49 27.22|1175 Sultanato de Délhi (dinastia Sayyid);1187 Sultanato de Délhi (dinastia Sayyid);1199 Sultanato de Délhi (dinastia Sayyid)
Delhi 77.21 28.65|1175 Sultanato de Délhi (dinastia Sayyid);1187 Sultanato de Délhi (dinastia Sayyid);1199 Sultanato de Délhi (dinastia Sayyid)
Agra 78.02 27.18|1175 Sultanato de Délhi (dinastia Sayyid);1187 Sultanato de Délhi (dinastia Sayyid);1199 Sultanato de Délhi (dinastia Sayyid)
Bareilly 79.42 28.36|1175 Sultanato de Délhi (dinastia Sayyid);1187 Sultanato de Délhi (dinastia Sayyid);1199 Sultanato de Délhi (dinastia Sayyid)
Rampur 79.03 28.81|1175 Sultanato de Délhi (dinastia Sayyid);1187 Sultanato de Délhi (dinastia Sayyid);1199 Sultanato de Délhi (dinastia Sayyid)
Patiala 76.39 30.34|1175 Punjab (Bahlul Lodi);1187 Punjab (Bahlul Lodi);1199 Punjab (Bahlul Lodi)
Surabaya 112.74 -7.26|1175 Império Majapahit;1187 Império Majapahit;1199 Império Majapahit
Pilsen 13.38 49.75|1175 Reino da Boêmia;1187 Reino da Boêmia;1199 Reino da Boêmia
Salé -6.8 34.04|1175 Sultanato Merínida;1187 Sultanato Merínida;1199 Sultanato Merínida
Tétouan -5.4 35.55|1175 Sultanato Merínida;1187 Sultanato Merínida;1199 Sultanato Merínida
Rabat -6.83 34.0|1175 Sultanato Merínida;1187 Sultanato Merínida;1199 Sultanato Merínida
Mehdia -6.65 34.26|1175 Sultanato Merínida;1187 Sultanato Merínida;1199 Sultanato Merínida
Malang 112.63 -7.98|1175 Império Majapahit;1187 Império Majapahit;1199 Império Majapahit
Surabaia 112.7 -7.3|1175 Império Majapahit;1187 Império Majapahit;1199 Império Majapahit
Kulmbach 11.45 50.11|1175 Margraviato de Brandemburgo-Kulm;1187 Margraviato de Brandemburgo-Kulm;1199 Margraviato de Brandemburgo-Kulm
Kyoto 135.77 35.01|1175 *Japão (xogunato Ashikaga);1187 *Japão (xogunato Ashikaga);1199 *Japão (xogunato Ashikaga)
Yamaguchi 131.47 34.18|1175 *Japão (xogunato Ashikaga);1187 *Japão (xogunato Ashikaga);1199 *Japão (xogunato Ashikaga)
Nagoya 136.9 35.18|1175 *Japão (xogunato Ashikaga);1187 *Japão (xogunato Ashikaga);1199 *Japão (xogunato Ashikaga)
Fukui 136.22 36.06|1175 *Japão (xogunato Ashikaga);1187 *Japão (xogunato Ashikaga);1199 *Japão (xogunato Ashikaga)
Shizuoka 138.38 34.98|1175 *Japão (xogunato Ashikaga);1187 *Japão (xogunato Ashikaga);1199 *Japão (xogunato Ashikaga)
Matsue 133.05 35.47|1175 *Japão (xogunato Ashikaga);1187 *Japão (xogunato Ashikaga);1199 *Japão (xogunato Ashikaga)
Moers 6.63 51.45|1175 Condado de Moers;1187 Condado de Moers;1199 Condado de Moers
Bayreuth 11.58 49.95|1175 Margraviato de Brandemburgo-Kulmbach;1187 Margraviato de Brandemburgo-Kulmbach;1199 Margraviato de Brandemburgo-Kulmbach
Elbląg 19.4 54.15|1175 Estado da Ordem Teutônica;1187 Estado da Ordem Teutônica;1199 Estado da Ordem Teutônica
Tobolsk 68.25 58.2|1175 Canato de Tiumen (Abu'l-Khayr);1187 Canato de Tiumen (Abu'l-Khayr);1199 Canato de Tiumen (Abu'l-Khayr)
Kagoshima 130.56 31.6|1175 *Japão (xogunato Ashikaga);1187 *Japão (xogunato Ashikaga);1199 *Japão (xogunato Ashikaga)
Emden 7.21 53.37|1175 Frísia Oriental (casa Cirksena);1187 Frísia Oriental (casa Cirksena);1199 Frísia Oriental (casa Cirksena)
Inverness -4.25 57.47|1175 Senhorio das Ilhas (MacDonald);1187 Senhorio das Ilhas (MacDonald);1199 Senhorio das Ilhas (MacDonald)
Nha_Trang 109.17 12.25|1175 Champa;1187 Champa;1199 Champa
Chittagong 91.83 22.35|1175 Sultanato de Bengala (dinastia Ilyas Sha;1187 Sultanato de Bengala (dinastia Ilyas Sha;1199 Sultanato de Bengala (dinastia Ilyas Sha
Podgorica 19.26 42.44|1175 Despotado da Sérvia;1187 Despotado da Sérvia;1199 Despotado da Sérvia
Turku 22.27 60.45|1175 Reino da Suécia (Carlos Knutsson);1187 Reino da Suécia (Carlos Knutsson);1199 Reino da Suécia (Carlos Knutsson)
Helsinque 24.94 60.17|1175 Reino da Suécia (Carlos Knutsson);1187 Reino da Suécia (Carlos Knutsson);1199 Reino da Suécia (Carlos Knutsson)
Savonlinna 28.88 61.87|1175 Reino da Suécia (Carlos Knutsson);1187 Reino da Suécia (Carlos Knutsson);1199 Reino da Suécia (Carlos Knutsson)
Kragujevac 20.92 44.02|1175 Despotado da Sérvia;1187 Despotado da Sérvia;1199 Despotado da Sérvia
Petropavl 69.15 54.0|1175 Canato Uzbeque (Abu'l-Khayr);1187 Canato Uzbeque (Abu'l-Khayr);1199 Canato Uzbeque (Abu'l-Khayr)
Aktobe 57.2 50.28|1175 Canato Uzbeque (Abu'l-Khayr);1187 Canato Uzbeque (Abu'l-Khayr);1199 Canato Uzbeque (Abu'l-Khayr)
Kyzylorda 65.5 44.85|1175 Canato Uzbeque (Abu'l-Khayr);1187 Canato Uzbeque (Abu'l-Khayr);1199 Canato Uzbeque (Abu'l-Khayr)
Baikonur 63.38 45.98|1175 Canato Uzbeque (Abu'l-Khayr);1187 Canato Uzbeque (Abu'l-Khayr);1199 Canato Uzbeque (Abu'l-Khayr)
Istambul 28.98 41.01|1175 Império Bizantino;1187 Império Bizantino;1199 Império Bizantino
Kutaisi 42.7 42.25|1175 Reino da Geórgia;1187 Reino da Geórgia;1199 Reino da Geórgia
Jolo 121.0 6.05|1175 *Reinos e sultanatos locais;1187 *Reinos e sultanatos locais;1199 *Reinos e sultanatos locais
Vyatka 49.66 58.6|1175 Terra de Vya;1187 Terra de Vya;1199 Terra de Vya
Pskov 28.33 57.82|1175 República de Psk;1187 República de Psk;1199 República de Psk
Akkerman 30.35 46.2|1175 Principado da Mol;1187 Principado da Mol;1199 Principado da Mol
Lienz 12.77 46.83|1175 Condado de Gor;1187 Condado de Gor;1199 Condado de Gor
Buda 19.04 47.5|1175 Reino da Hun;1187 Reino da Hun;1199 Reino da Hun
Stuttgart 9.18 48.78|1175 Condado de Wür;1187 Condado de Wür;1199 Condado de Wür
Islay -6.2 55.75|1175 Senhorio das;1187 Senhorio das;1199 Senhorio das
Saragoça -0.88 41.65|1175 Coroa de Ara;1187 Coroa de Ara;1199 Coroa de Ara
Málaga -4.42 36.72|1175 Emirado de Gra;1187 Emirado de Gra;1199 Emirado de Gra
Las Palmas -15.45 28.1|1175 Canárias (gua;1187 Canárias (gua;1199 Canárias (gua
Tenerife -16.55 28.35|1175 Canárias (gua;1187 Canárias (gua;1199 Canárias (gua
Cremona 10.02 45.13|1175 Ducado de Milão (Sfo;1187 Ducado de Milão (Sfo;1199 Ducado de Milão (Sfo
Rovigo 11.79 45.07|1175 Ducado de;1187 Ducado de;1199 Ducado de
Rimini 12.57 44.06|1175 Senhorio de Rim;1187 Senhorio de Rim;1199 Senhorio de Rim
Otranto 18.49 40.15|1175 Reino de Náp;1187 Reino de Náp;1199 Reino de Náp
Lepanto 21.83 38.39|1175 República de Ven;1187 República de Ven;1199 República de Ven
Modon 21.7 36.85|1175 República de Ven;1187 República de Ven;1199 República de Ven
Cefalônia 20.55 38.2|1175 Condado Pal;1187 Condado Pal;1199 Condado Pal
Shkodër 19.51 42.07|1175 República de Ven;1187 República de Ven;1199 República de Ven
Cetinje 18.92 42.39|1175 Principado da Zet;1187 Principado da Zet;1199 Principado da Zet
Jaunpur 82.68 25.75|1175 Sultanato de Jau;1187 Sultanato de Jau;1199 Sultanato de Jau
Bidar 77.52 17.91|1175 Sultanato Bah;1187 Sultanato Bah;1199 Sultanato Bah
Champaner 73.53 22.48|1175 Reino de Cham;1187 Reino de Cham;1199 Reino de Cham
Catmandu 85.32 27.71|1175 Reino Mal;1187 Reino Mal;1199 Reino Mal
Songhai 0.04 16.27|1175 Império Son;1187 Império Son;1199 Império Son
Tenochtitlán -99.13 19.43|1175 Império Ast;1187 Império Ast;1199 Império Ast
Bishkek 74.6 42.87|1175 Mogulistão;1187 Mogulistão;1199 Mogulistão
Yining 81.3 43.9|1175 Mogulistão;1187 Mogulistão;1199 Mogulistão
Derbent 48.29 42.06|1175 Xirvan;1187 Xirvan;1199 Xirvan
Leeuwarden 5.8 53.2|1175 Frísia (com;1187 Frísia (com;1199 Frísia (com
Cetinje 18.92 42.39|1175 Principado da Zeta;1187 Principado da Zeta;1199 Principado da Zeta
Samarinda 117.1 -0.5|1175 Reino de Kutai;1187 Reino de Kutai;1199 Reino de Kutai
Vladikavkaz 44.68 43.02|1175 Ossétia;1187 Ossétia;1199 Ossétia
Makhachkala 47.4 42.98|1175 Chechênia e Dag;1187 Chechênia e Dag;1199 Chechênia e Dag
Chania 24.02 35.5|1175 República de Veneza;1187 República de Veneza;1199 República de Veneza
Heraklion 25.14 35.33|1175 República de Veneza;1187 República de Veneza;1199 República de Veneza
Marib 45.32 15.46|1175 Tribos árabes;1187 Tribos árabes;1199 Tribos árabes
Voznesensk 31.33 47.57|1175 Campos Selvagens;1187 Campos Selvagens;1199 Campos Selvagens
Artvin 41.82 41.18|1175 Atabegado de Samtskhe;1187 Atabegado de Samtskhe;1199 Atabegado de Samtskhe
Batumi 41.68 41.62|1175 Principado da Gúria;1187 Principado da Gúria;1199 Principado da Gúria
Perm 56.25 58.0|1175 Bashkíria;1187 Bashkíria;1199 Bashkíria
Taghaza -5.0 23.6|1175 Tribos mouras;1187 Tribos mouras;1199 Tribos mouras
Finale 8.34 44.17|1175 Marquesado de Finale;1187 Marquesado de Finale;1199 Marquesado de Finale
Stavropol 42.0 45.05|1175 Grande Horda;1187 Grande Horda;1199 Grande Horda
Bela 66.3 26.23|1175 Chefias brahuis;1187 Chefias brahuis;1199 Chefias brahuis
Messina 15.55 38.19|1175 Coroa de Ara;1187 Coroa de Ara;1199 Coroa de Ara
Trapani 12.55 38.0|1175 Coroa de Ara;1187 Coroa de Ara;1199 Coroa de Ara
Bakhchisarai 33.86 44.75|1175 Canato da Cri;1187 Canato da Cri;1199 Canato da Cri
Budva 18.86 42.3|1175 República de Ven;1187 República de Ven;1199 República de Ven
Pau -0.37 43.3|1175 Béarn;1187 Béarn;1199 Béarn
Saint-Jean-Pied-de-Port -1.24 43.16|1175 Reino de Navarra;1187 Reino de Navarra;1199 Reino de Navarra
Brindisi 17.94 40.63|1175 Reino de Nápoles (dinastia de Aragão);1187 Reino de Nápoles (dinastia de Aragão);1199 Reino de Nápoles (dinastia de Aragão)
Patna 85.14 25.59|1175 Sultanato de Jaunpur (Sharqi);1187 Sultanato de Jaunpur (Sharqi);1199 Sultanato de Jaunpur (Sharqi)
Guwahati 91.74 26.14|1175 Reino de Kamata (Khen);1187 Reino de Kamata (Khen);1199 Reino de Kamata (Khen)
Mortara 8.74 45.25|1175 Ducado de Milão (Sforza);1187 Ducado de Milão (Sforza);1199 Ducado de Milão (Sforza)
Alessandria 8.61 44.91|1175 Ducado de Milão (Sforza);1187 Ducado de Milão (Sforza);1199 Ducado de Milão (Sforza)
Novara 8.62 45.45|1175 Ducado de Milão (Sforza);1187 Ducado de Milão (Sforza);1199 Ducado de Milão (Sforza)
Vigevano 8.86 45.32|1175 Ducado de Milão (Sforza);1187 Ducado de Milão (Sforza);1199 Ducado de Milão (Sforza)
Cooch_Behar 89.45 26.32|1175 Reino de Kamata (Khen);1187 Reino de Kamata (Khen);1199 Reino de Kamata (Khen)
Sondrio 9.87 46.17|1175 Ducado de Milão (Sforza);1187 Ducado de Milão (Sforza);1199 Ducado de Milão (Sforza)
Hyderabad 78.47 17.38|1175 Sultanato Bahmânida;1187 Sultanato Bahmânida;1199 Sultanato Bahmânida
Hyderabad_Decão 78.47 17.38|1175 Sultanato Bahmânida;1187 Sultanato Bahmânida;1199 Sultanato Bahmânida
Bari 16.87 41.1|1175 Reino de Nápoles (dinastia de Aragão);1187 Reino de Nápoles (dinastia de Aragão);1199 Reino de Nápoles (dinastia de Aragão)
La_Valletta 14.43 35.89|1175 Coroa de Aragão;1187 Coroa de Aragão;1199 Coroa de Aragão
Weimar 11.33 50.98|1175 Landgraviato da Turíngia (Guilherme III);1187 Landgraviato da Turíngia (Guilherme III);1199 Landgraviato da Turíngia (Guilherme III)
Dhaka_Gaur 88.14 25.0|1175 Sultanato de Bengala (dinastia Ilyas Sha;1187 Sultanato de Bengala (dinastia Ilyas Sha;1199 Sultanato de Bengala (dinastia Ilyas Sha
Daca 90.41 23.81|1175 Sultanato de Bengala (dinastia Ilyas Sha;1187 Sultanato de Bengala (dinastia Ilyas Sha;1199 Sultanato de Bengala (dinastia Ilyas Sha
Hooghly 88.39 22.9|1175 Sultanato de Bengala (dinastia Ilyas Sha;1187 Sultanato de Bengala (dinastia Ilyas Sha;1199 Sultanato de Bengala (dinastia Ilyas Sha
Prome 95.22 18.82|1175 Reino de Ava;1187 Reino de Ava;1199 Reino de Ava
Murshidabad 88.27 24.18|1175 Sultanato de Bengala (dinastia Ilyas Sha;1187 Sultanato de Bengala (dinastia Ilyas Sha;1199 Sultanato de Bengala (dinastia Ilyas Sha
Midnapore 87.32 22.42|1175 Sultanato de Bengala (dinastia Ilyas Sha;1187 Sultanato de Bengala (dinastia Ilyas Sha;1199 Sultanato de Bengala (dinastia Ilyas Sha
Altenburg 12.43 50.99|1175 Landgraviato da Turíngia (Guilherme III);1187 Landgraviato da Turíngia (Guilherme III);1199 Landgraviato da Turíngia (Guilherme III)
Gota 10.7 50.95|1175 Landgraviato da Turíngia (Guilherme III);1187 Landgraviato da Turíngia (Guilherme III);1199 Landgraviato da Turíngia (Guilherme III)
Farrukhabad 79.58 27.40|1175 Sultanato de Jaunpur (Sharqi);1187 Sultanato de Jaunpur (Sharqi);1199 Sultanato de Jaunpur (Sharqi)
Lucknow 80.95 26.85|1175 Sultanato de Jaunpur (Sharqi);1187 Sultanato de Jaunpur (Sharqi);1199 Sultanato de Jaunpur (Sharqi)
Varanasi 83.0 25.32|1175 Sultanato de Jaunpur (Sharqi);1187 Sultanato de Jaunpur (Sharqi);1199 Sultanato de Jaunpur (Sharqi)
Dorogobuzh 33.3 54.91|1175 Grão-Ducado da Lituânia;1187 Grão-Ducado da Lituânia;1199 Grão-Ducado da Lituânia
Starodub 32.77 52.59|1175 Grão-Ducado da Lituânia;1187 Grão-Ducado da Lituânia;1199 Grão-Ducado da Lituânia
Baturyn 32.88 51.34|1175 Grão-Ducado da Lituânia;1187 Grão-Ducado da Lituânia;1199 Grão-Ducado da Lituânia
Hlukhiv 33.91 51.68|1175 Grão-Ducado da Lituânia;1187 Grão-Ducado da Lituânia;1199 Grão-Ducado da Lituânia
São_Petersburgo 30.35 59.93|1175 República de Novgorod;1187 República de Novgorod;1199 República de Novgorod
Merano 11.16 46.67|1175 Tirol e Áustria Anterior (Sigismundo);1187 Tirol e Áustria Anterior (Sigismundo);1199 Tirol e Áustria Anterior (Sigismundo)
Ahmadnagar 74.74 19.1|1175 Sultanato Bahmânida;1187 Sultanato Bahmânida;1199 Sultanato Bahmânida
Kuwait 47.98 29.37|1175 Costa do Cuaite (tribos árabes);1187 Costa do Cuaite (tribos árabes);1199 Costa do Cuaite (tribos árabes)
Port_of_Spain -61.51 10.65|1175 Povos indígenas;1187 Povos indígenas;1199 Povos indígenas
Cirebon 108.56 -6.71|1175 Reino da Sunda (Pajajaran);1187 Reino da Sunda (Pajajaran);1199 Reino da Sunda (Pajajaran)
Port-de-Paix -72.83 19.92|1175 Hispaniola (cacicados taínos);1187 Hispaniola (cacicados taínos);1199 Hispaniola (cacicados taínos)
Cap-Haïtien -72.2 19.76|1175 Hispaniola (cacicados taínos);1187 Hispaniola (cacicados taínos);1199 Hispaniola (cacicados taínos)
Porto_Príncipe -72.34 18.54|1175 Hispaniola (cacicados taínos);1187 Hispaniola (cacicados taínos);1199 Hispaniola (cacicados taínos)
Pune 73.86 18.52|1175 Sultanato Bahmânida;1187 Sultanato Bahmânida;1199 Sultanato Bahmânida
Nashik 73.79 20.0|1175 Sultanato Bahmânida;1187 Sultanato Bahmânida;1199 Sultanato Bahmânida
Raigad 73.44 18.23|1175 Sultanato Bahmânida;1187 Sultanato Bahmânida;1199 Sultanato Bahmânida
Porto_Longone 10.4 42.77|1175 Coroa de Aragão;1187 Coroa de Aragão;1199 Coroa de Aragão
Golmud 94.9 36.4|1175 Kokonor (tibetanos e mongóis locais);1187 Kokonor (tibetanos e mongóis locais);1199 Kokonor (tibetanos e mongóis locais)
Lefkada 20.7 38.75|1175 Condado Palatino de Cefalônia e Zacinto ;1187 Condado Palatino de Cefalônia e Zacinto ;1199 Condado Palatino de Cefalônia e Zacinto 
Urga 106.9 47.92|1175 Yuan do Norte (mongóis do norte);1187 Yuan do Norte (mongóis do norte);1199 Yuan do Norte (mongóis do norte)
Madri -3.7 40.42|1175 Coroa de Castela;1187 Coroa de Castela;1199 Coroa de Castela
Lêucade 20.7 38.83|1175 Condado Palatino de Cefalônia e Zacinto ;1187 Condado Palatino de Cefalônia e Zacinto ;1199 Condado Palatino de Cefalônia e Zacinto 
Mahón 4.26 39.88|1175 Coroa de Aragão;1187 Coroa de Aragão;1199 Coroa de Aragão
Orbetello 11.21 42.46|1175 Coroa de Aragão;1187 Coroa de Aragão;1199 Coroa de Aragão
Imotski 17.21 43.45|1175 Reino da Hungria;1187 Reino da Hungria;1199 Reino da Hungria
San_Sebastián -1.98 43.32|1175 Coroa de Castela;1187 Coroa de Castela;1199 Coroa de Castela
Sambalpur 83.97 21.47|1175 Reino de Patna (chauhans);1187 Reino de Patna (chauhans);1199 Reino de Patna (chauhans)
Balangir 83.49 20.72|1175 Reino de Patna (chauhans);1187 Reino de Patna (chauhans);1199 Reino de Patna (chauhans)
Nsawam -0.35 5.81|1175 Acãs de Akwamu (chefias);1187 Acãs de Akwamu (chefias);1199 Acãs de Akwamu (chefias)
Nagpur 79.09 21.15|1175 Chefias gonds de Deogarh;1187 Chefias gonds de Deogarh;1199 Chefias gonds de Deogarh
Katmandu 85.32 27.71|1175 Reino Malla (Yaksha Malla);1187 Reino Malla (Yaksha Malla);1199 Reino Malla (Yaksha Malla)
Kherson 32.61 46.64|1175 Campos Selvagens (estepe);1187 Campos Selvagens (estepe);1199 Campos Selvagens (estepe)
Santo_Domingo -69.9 18.48|1175 Hispaniola (cacicados taínos);1187 Hispaniola (cacicados taínos);1199 Hispaniola (cacicados taínos)
Varsóvia 21.01 52.23|1175 Ducado da Mas;1187 Ducado da Mas;1199 Ducado da Mas
Durazzo 19.46 41.33|1175 República de Ven;1187 República de Ven;1199 República de Ven
Faenza 11.88 44.29|1175 Faenza;1187 Faenza;1199 Faenza
Módena 10.93 44.65|1175 Ducado de;1187 Ducado de;1199 Ducado de
Pamplona -1.64 42.81|1175 Reino de Nav;1187 Reino de Nav;1199 Reino de Nav
Tournai 3.39 50.61|1175 Reino da França;1187 Reino da França;1199 Reino da França
Groninga 6.57 53.22|1175 Groninga e;1187 Groninga e;1199 Groninga e
Utrecht 5.12 52.09|1175 Principado-Bispado de Utr;1187 Principado-Bispado de Utr;1199 Principado-Bispado de Utr
Basileia 7.59 47.55|1175 Cidade Livre;1187 Cidade Livre;1199 Cidade Livre
Lugano 8.95 46.01|1175 Ducado de Milão;1187 Ducado de Milão;1199 Ducado de Milão
Kufstein 12.17 47.58|1175 Ducado da Baviera-Lan;1187 Ducado da Baviera-Lan;1199 Ducado da Baviera-Lan
Cleves 6.14 51.79|1175 Ducado de Cle;1187 Ducado de Cle;1199 Ducado de Cle
Düsseldorf 6.78 51.23|1175 Ducados de Jülich e;1187 Ducados de Jülich e;1199 Ducados de Jülich e
Marrakech -7.99 31.63|1175 Emirado de Mar;1187 Emirado de Mar;1199 Emirado de Mar
Orã -0.64 35.7|1175 Reino Zia;1187 Reino Zia;1199 Reino Zia
Constantina 6.61 36.36|1175 Reino Haf;1187 Reino Haf;1199 Reino Haf
Meca 39.83 21.42|1175 Xerifado de Meca (vas;1187 Xerifado de Meca (vas;1199 Xerifado de Meca (vas
Maraş 36.93 37.58|1175 Beilhique de Dul;1187 Beilhique de Dul;1199 Beilhique de Dul
Adana 35.32 37.0|1175 Beilhique de Ram;1187 Beilhique de Ram;1199 Beilhique de Ram
Astracã 48.03 46.35|1175 Grande Horda;1187 Grande Horda;1199 Grande Horda
Chanderi 78.14 24.71|1175 Sultanato de Mal;1187 Sultanato de Mal;1199 Sultanato de Mal
Mandu 75.4 22.36|1175 Sultanato de Mal;1187 Sultanato de Mal;1199 Sultanato de Mal
Golconda 78.4 17.38|1175 Sultanato Bah;1187 Sultanato Bah;1199 Sultanato Bah
Sadiya 95.67 27.83|1175 Reino Chu;1187 Reino Chu;1199 Reino Chu
Kalutara 79.96 6.58|1175 Reino de Kotte;1187 Reino de Kotte;1199 Reino de Kotte
Ratnapura 80.4 6.68|1175 Reino de Kotte;1187 Reino de Kotte;1199 Reino de Kotte
Toungoo 96.43 18.94|1175 Reino de Ava;1187 Reino de Ava;1199 Reino de Ava
Pegu 96.48 17.34|1175 Reino de Han;1187 Reino de Han;1199 Reino de Han
Johor Bahru 103.74 1.5|1175 Sultanato de Mal;1187 Sultanato de Mal;1199 Sultanato de Mal
Pasai 97.15 5.1|1175 Reinos do nor;1187 Reinos do nor;1199 Reinos do nor
Muscat 58.55 23.55|1175 Reino de Orm;1187 Reino de Orm;1199 Reino de Orm
Manama 50.55 26.15|1175 Bahrein (Sul;1187 Bahrein (Sul;1199 Bahrein (Sul
Saná 44.2 15.35|1175 Imamato;1187 Imamato;1199 Imamato
Soba 32.68 15.52|1175 Reino de Aló;1187 Reino de Aló;1199 Reino de Aló
Tzintzuntzan -101.58 19.63|1175 Reino Pur;1187 Reino Pur;1199 Reino Pur
Mérida (T'hó) -89.62 20.97|1175 Chakán;1187 Chakán;1199 Chakán
Chichén -88.57 20.68|1175 Cupul;1187 Cupul;1199 Cupul
Chetumal -88.3 18.5|1175 Chetumal;1187 Chetumal;1199 Chetumal
Quito -78.51 -0.22|1175 Império Inca;1187 Império Inca;1199 Império Inca
Lima -77.03 -12.05|1175 Império Inca;1187 Império Inca;1199 Império Inca
Camerino 13.07 43.14|1175 Senhorio de Camerino;1187 Senhorio de Camerino;1199 Senhorio de Camerino
Raigama 80.1 6.7|1175 Reino de Kotte;1187 Reino de Kotte;1199 Reino de Kotte
Cidade_do_México -99.13 19.43|1175 Império Asteca;1187 Império Asteca;1199 Império Asteca
Guatemala -90.73 14.56|1175 América Central (estados maias e outros ;1187 América Central (estados maias e outros ;1199 América Central (estados maias e outros 
Santa_Marta -74.2 11.23|1175 Kogui/Kaggabba;1187 Kogui/Kaggabba;1199 Kogui/Kaggabba
Panamá -79.52 8.98|1175 Povos indígenas;1187 Povos indígenas;1199 Povos indígenas
Taungu 96.43 18.94|1175 Reino de Ava;1187 Reino de Ava;1199 Reino de Ava
Agadir -9.55 30.42|1175 Chefias do Sus;1187 Chefias do Sus;1199 Chefias do Sus
Sana 44.21 15.35|1175 Imamato zaidita do Iêmen;1187 Imamato zaidita do Iêmen;1199 Imamato zaidita do Iêmen
Providência -81.37 13.35|1175 Muíscas e outros povos indígenas;1187 Muíscas e outros povos indígenas;1199 Muíscas e outros povos indígenas
Siak 102.05 0.8|1175 Sultanato de Malaca;1187 Sultanato de Malaca;1199 Sultanato de Malaca
Orenburg 55.1 51.77|1175 Grande Horda Nogai;1187 Grande Horda Nogai;1199 Grande Horda Nogai
Kuala_Selangor 101.28 3.33|1175 Sultanato de Malaca;1187 Sultanato de Malaca;1199 Sultanato de Malaca
Roatán -86.53 16.33|1175 América Central (estados maias e outros ;1187 América Central (estados maias e outros ;1199 América Central (estados maias e outros 
Bejaia 5.07 36.75|1175 Reino Haféssida de Túnis;1187 Reino Haféssida de Túnis;1199 Reino Haféssida de Túnis
Galle 80.22 6.06|1175 Reino de Kotte;1187 Reino de Kotte;1199 Reino de Kotte
Hyderabad-Sind 68.37 25.39|1175 Sind (dinastia Samma);1187 Sind (dinastia Samma);1199 Sind (dinastia Samma)
Ormuz 56.46 27.09|1175 Reino de Ormuz;1187 Reino de Ormuz;1199 Reino de Ormuz
Mossuril 40.6 -14.95|1175 Povos bantos;1187 Povos bantos;1199 Povos bantos
Marraquexe_45 -7.99 31.63|1175 Emirado de Marraquexe (Hintata);1187 Emirado de Marraquexe (Hintata);1199 Emirado de Marraquexe (Hintata)
Sulzbach 11.75 49.5|1175 Ducado da Baviera-Landshut;1187 Ducado da Baviera-Landshut;1199 Ducado da Baviera-Landshut
Elista 44.27 46.31|1175 Grande Horda;1187 Grande Horda;1199 Grande Horda
Mascate 58.55 23.6|1175 Reino de Ormuz;1187 Reino de Ormuz;1199 Reino de Ormuz
Kingston_Jamaica -76.8 18.02|1175 Jamaica (taínos);1187 Jamaica (taínos);1199 Jamaica (taínos)
Skradin 15.93 43.82|1175 Reino da Hungria;1187 Reino da Hungria;1199 Reino da Hungria
Neuburg 11.18 48.73|1175 Ducado da Baviera-Landshut;1187 Ducado da Baviera-Landshut;1199 Ducado da Baviera-Landshut
Cochim 76.26 9.95|1175 Reino de Cochim;1187 Reino de Cochim;1199 Reino de Cochim
Quilon 76.6 8.9|1175 Principados do centro do Kerala (Kayamku;1187 Principados do centro do Kerala (Kayamku;1199 Principados do centro do Kerala (Kayamku
Pungo_Andongo 15.58 -9.67|1175 Povos bantos;1187 Povos bantos;1199 Povos bantos
São_Tomé_de_Meliapor 80.25 13.02|1175 Império de Vijayanagara;1187 Império de Vijayanagara;1199 Império de Vijayanagara
Nojpetén -89.89 16.93|1175 América Central (estados maias e outros ;1187 América Central (estados maias e outros ;1199 América Central (estados maias e outros 
Machilipatnam 81.14 16.19|1175 Reino de Orissa (Gajapati);1187 Reino de Orissa (Gajapati);1199 Reino de Orissa (Gajapati)
Rasht 49.58 37.28|1175 Principados do Cáspio (Gilan e Mazandara;1187 Principados do Cáspio (Gilan e Mazandara;1199 Principados do Cáspio (Gilan e Mazandara
Ouidah 2.09 6.4|1175 Chefias huedás (Savi);1187 Chefias huedás (Savi);1199 Chefias huedás (Savi)
Tiberíades 35.53 32.79|1175 Sultanato Mameluco;1187 Sultanato Mameluco;1199 Sultanato Mameluco
Haifa 34.99 32.82|1175 Sultanato Mameluco;1187 Sultanato Mameluco;1199 Sultanato Mameluco
Girga 31.89 26.34|1175 Sultanato Mameluco;1187 Sultanato Mameluco;1199 Sultanato Mameluco
Mulhouse 7.34 47.75|1175 Cidade Livre Imperial de Mulhouse;1187 Cidade Livre Imperial de Mulhouse;1199 Cidade Livre Imperial de Mulhouse
El_Jadida -8.5 33.25|1175 Emirado de Marraquexe (Hintata);1187 Emirado de Marraquexe (Hintata);1199 Emirado de Marraquexe (Hintata)
Sennar 33.57 13.55|1175 Reino de Alódia (Soba);1187 Reino de Alódia (Soba);1199 Reino de Alódia (Soba)
El_Obeid 30.22 13.18|1175 Reino de Alódia (Soba);1187 Reino de Alódia (Soba);1199 Reino de Alódia (Soba)
Bratislava 17.11 48.15|1175 Reino da Hun;1187 Reino da Hun;1199 Reino da Hun
Zagreb 15.98 45.81|1175 Reino da Hun;1187 Reino da Hun;1199 Reino da Hun
Bender 29.48 46.83|1175 Principado da Mol;1187 Principado da Mol;1199 Principado da Mol
Náuplia 22.8 37.57|1175 República de Ven;1187 República de Ven;1199 República de Ven
Naxos 25.45 37.07|1175 Ducado de Naxos;1187 Ducado de Naxos;1199 Ducado de Naxos
Florença 11.26 43.77|1175 República de Flo;1187 República de Flo;1199 República de Flo
Casale 8.45 45.13|1175 Marquesado de Mon;1187 Marquesado de Mon;1199 Marquesado de Mon
Mântua 10.79 45.16|1175 Marquesado de Mân;1187 Marquesado de Mân;1199 Marquesado de Mân
Chambéry 5.92 45.57|1175 Ducado de Sab;1187 Ducado de Sab;1199 Ducado de Sab
Lausanne 6.63 46.52|1175 Principado-Bispado de Lau;1187 Principado-Bispado de Lau;1199 Principado-Bispado de Lau
Genebra 6.14 46.2|1175 Principado-Bispado de Gen;1187 Principado-Bispado de Gen;1199 Principado-Bispado de Gen
Nantes -1.55 47.22|1175 Ducado da Bre;1187 Ducado da Bre;1199 Ducado da Bre
Constança 9.18 47.685|1175 Cidade Livre Imperial de Con;1187 Cidade Livre Imperial de Con;1199 Cidade Livre Imperial de Con
Shamakhi 48.64 40.63|1175 Xirvan;1187 Xirvan;1199 Xirvan
Hampi 76.46 15.34|1175 Império de Vij;1187 Império de Vij;1199 Império de Vij
Ava 95.98 21.86|1175 Reino de Ava;1187 Reino de Ava;1199 Reino de Ava
Montevidéu -56.1 -34.7|1175 Charruas;1187 Charruas;1199 Charruas
Corrientes -58.7 -27.6|1175 Charruas;1187 Charruas;1199 Charruas
Salto -57.5 -31.4|1175 Charruas;1187 Charruas;1199 Charruas
Pinerolo 7.33 44.88|1175 Ducado de Saboia;1187 Ducado de Saboia;1199 Ducado de Saboia
Gex 6.06 46.33|1175 Ducado de Saboia;1187 Ducado de Saboia;1199 Ducado de Saboia
Thonon 6.48 46.37|1175 Ducado de Saboia;1187 Ducado de Saboia;1199 Ducado de Saboia
Szigetvár 17.8 46.05|1175 Reino da Hungria;1187 Reino da Hungria;1199 Reino da Hungria
La_Goleta 10.305 36.818|1175 Reino Haféssida de Túnis;1187 Reino Haféssida de Túnis;1199 Reino Haféssida de Túnis
Vilcabamba -73.2 -12.9|1175 Império Inca;1187 Império Inca;1199 Império Inca
Salvador -38.5 -12.97|1175 Povos indígenas;1187 Povos indígenas;1199 Povos indígenas
Bourg 5.23 46.2|1175 Ducado de Saboia;1187 Ducado de Saboia;1199 Ducado de Saboia
Fiľakovo 19.82 48.27|1175 Reino da Hungria;1187 Reino da Hungria;1199 Reino da Hungria
Bourg-en-Bresse 5.23 46.2|1175 Ducado de Saboia;1187 Ducado de Saboia;1199 Ducado de Saboia
Brașov 25.6 45.65|1175 Reino da Hungria;1187 Reino da Hungria;1199 Reino da Hungria
Yangon 96.15 16.8|1175 Reino de Hanthawaddy (Pegu);1187 Reino de Hanthawaddy (Pegu);1199 Reino de Hanthawaddy (Pegu)
Lučenec_Sul 19.66 48.2|1175 Reino da Hungria;1187 Reino da Hungria;1199 Reino da Hungria
Košice 21.26 48.72|1175 Reino da Hungria;1187 Reino da Hungria;1199 Reino da Hungria
Palmares -36.05 -9.17|1175 Povos indígenas;1187 Povos indígenas;1199 Povos indígenas
Jacarta 106.83 -6.18|1175 Reino da Sunda (Pajajaran);1187 Reino da Sunda (Pajajaran);1199 Reino da Sunda (Pajajaran)
Karlsruhe 8.4 49.01|1175 Margraviato de Baden;1187 Margraviato de Baden;1199 Margraviato de Baden
Kassa_Košice 21.26 48.72|1175 Reino da Hungria;1187 Reino da Hungria;1199 Reino da Hungria
Satu_Mare 22.88 47.79|1175 Reino da Hungria;1187 Reino da Hungria;1199 Reino da Hungria
Fenestrelle 7.05 45.04|1175 Ducado de Saboia;1187 Ducado de Saboia;1199 Ducado de Saboia
Lugoj 21.9 45.69|1175 Reino da Hungria;1187 Reino da Hungria;1199 Reino da Hungria
Debrecen 21.63 47.53|1175 Reino da Hungria;1187 Reino da Hungria;1199 Reino da Hungria
Bahawalpur 71.68 29.4|1175 Sultanato de Multan (Langah);1187 Sultanato de Multan (Langah);1199 Sultanato de Multan (Langah)
Serang 106.15 -6.15|1175 Reino da Sunda (Pajajaran);1187 Reino da Sunda (Pajajaran);1199 Reino da Sunda (Pajajaran)
Nagykanizsa 16.99 46.45|1175 Reino da Hungria;1187 Reino da Hungria;1199 Reino da Hungria
Vác 19.13 47.78|1175 Reino da Hungria;1187 Reino da Hungria;1199 Reino da Hungria
Şamaxı 48.64 40.63|1175 Xirvan (xirvanxás);1187 Xirvan (xirvanxás);1199 Xirvan (xirvanxás)
Rastatt 8.2 48.86|1175 Margraviato de Baden;1187 Margraviato de Baden;1199 Margraviato de Baden
Cao_Bằng 106.26 22.67|1175 Đại Việt (dinastia Lê);1187 Đại Việt (dinastia Lê);1199 Đại Việt (dinastia Lê)
Hue 107.59 16.46|1175 Đại Việt (dinastia Lê);1187 Đại Việt (dinastia Lê);1199 Đại Việt (dinastia Lê)
Kinsale -8.52 51.71|1175 Senhorio da Irlanda (Inglaterra);1187 Senhorio da Irlanda (Inglaterra);1199 Senhorio da Irlanda (Inglaterra)
Nijni_Novgorod 44.0 56.33|1175 Grão-Principado de Moscou;1187 Grão-Principado de Moscou;1199 Grão-Principado de Moscou
Budapeste_46 19.04 47.5|1175 Reino da Hungria;1187 Reino da Hungria;1199 Reino da Hungria
Recife -34.93 -8.06|1175 Povos indígenas;1187 Povos indígenas;1199 Povos indígenas
Stralsund 13.08 54.31|1175 Ducado da Pomerânia;1187 Ducado da Pomerânia;1199 Ducado da Pomerânia
Szczecin 14.55 53.43|1175 Ducado da Pomerânia;1187 Ducado da Pomerânia;1199 Ducado da Pomerânia
Kołobrzeg 15.6 54.15|1175 Ducado da Pomerânia;1187 Ducado da Pomerânia;1199 Ducado da Pomerânia
Lębork 17.75 54.54|1175 Ducado da Pomerânia;1187 Ducado da Pomerânia;1199 Ducado da Pomerânia
Gryfino_leste 14.6 53.25|1175 Ducado da Pomerânia;1187 Ducado da Pomerânia;1199 Ducado da Pomerânia
Sedan 4.94 49.7|1175 Senhorio de Sedan;1187 Senhorio de Sedan;1199 Senhorio de Sedan
Limerick -8.6 52.65|1175 Senhorio da Irlanda (Inglaterra);1187 Senhorio da Irlanda (Inglaterra);1199 Senhorio da Irlanda (Inglaterra)
Galway -8.95 53.3|1175 Senhorio da Irlanda (Inglaterra);1187 Senhorio da Irlanda (Inglaterra);1199 Senhorio da Irlanda (Inglaterra)
Belize -88.2 17.5|1175 Dzuluinicob (província maia);1187 Dzuluinicob (província maia);1199 Dzuluinicob (província maia)
Budapeste_45 19.04 47.5|1175 Reino da Hungria;1187 Reino da Hungria;1199 Reino da Hungria
Bratislava_45 17.11 48.17|1175 Reino da Hungria;1187 Reino da Hungria;1199 Reino da Hungria
Nagapattinam 79.83 10.77|1175 Império de Vijayanagara;1187 Império de Vijayanagara;1199 Império de Vijayanagara
Philippeville 4.54 50.2|1175 Principado-Bispado de Liège;1187 Principado-Bispado de Liège;1199 Principado-Bispado de Liège
Mariembourg 4.52 50.1|1175 Principado-Bispado de Liège;1187 Principado-Bispado de Liège;1199 Principado-Bispado de Liège
Komárno 18.13 47.76|1175 Reino da Hungria;1187 Reino da Hungria;1199 Reino da Hungria
Mumbai 72.88 19.07|1175 Sultanato de Guzerate;1187 Sultanato de Guzerate;1199 Sultanato de Guzerate
Padang 100.4 -0.93|1175 Reino de Pagaruyung (Minangkabau);1187 Reino de Pagaruyung (Minangkabau);1199 Reino de Pagaruyung (Minangkabau)
Colônia_do_Sacramento -57.75 -34.42|1175 Charruas, chanás e guaranis;1187 Charruas, chanás e guaranis;1199 Charruas, chanás e guaranis
Bratislava_44 17.11 48.15|1175 Reino da Hungria;1187 Reino da Hungria;1199 Reino da Hungria
Neuchâtel 6.93 47.0|1175 Condado de Neuchâtel;1187 Condado de Neuchâtel;1199 Condado de Neuchâtel
Caracas -66.9 10.48|1175 Povos indígenas;1187 Povos indígenas;1199 Povos indígenas
Rosário -60.65 -32.95|1175 Puelmapu (mapuches, ranqueles e tehuelch;1187 Puelmapu (mapuches, ranqueles e tehuelch;1199 Puelmapu (mapuches, ranqueles e tehuelch
Brod 18.0 45.1|1175 Reino da Hungria;1187 Reino da Hungria;1199 Reino da Hungria
Thane 72.97 19.2|1175 Sultanato de Guzerate;1187 Sultanato de Guzerate;1199 Sultanato de Guzerate
Bassein 72.83 19.37|1175 Sultanato de Guzerate;1187 Sultanato de Guzerate;1199 Sultanato de Guzerate
Santo_Ângelo -54.26 -28.3|1175 Charruas, chanás e guaranis;1187 Charruas, chanás e guaranis;1199 Charruas, chanás e guaranis
Rivera -55.55 -30.9|1175 Charruas, chanás e guaranis;1187 Charruas, chanás e guaranis;1199 Charruas, chanás e guaranis
Masoller -55.19 -31.16|1175 Charruas, chanás e guaranis;1187 Charruas, chanás e guaranis;1199 Charruas, chanás e guaranis
Encarnação -55.87 -27.3|1175 Mbya;1187 Mbya;1199 Mbya
Gondar 37.46 12.6|1175 Abissínia;1187 Abissínia;1199 Abissínia
Quelimane 36.89 -17.88|1175 Povos bantos;1187 Povos bantos;1199 Povos bantos
Antananarivo 47.52 -18.91|1175 Chefias merinas;1187 Chefias merinas;1199 Chefias merinas
La_Paz -68.15 -16.5|1175 Império Inca;1187 Império Inca;1199 Império Inca
Cēsis 25.27 57.31|1175 Livônia (Ordem;1187 Livônia (Ordem;1199 Livônia (Ordem
Jelgava 23.72 56.65|1175 Livônia (Ordem;1187 Livônia (Ordem;1199 Livônia (Ordem
Kazan 49.12 55.79|1175 Canato de Caz;1187 Canato de Caz;1199 Canato de Caz
Ufa 55.97 54.74|1175 Bashk;1187 Bashk;1199 Bashk
Dithmarschen_Heide 9.1 54.2|1175 República de Dith;1187 República de Dith;1199 República de Dith
Kassel 9.48 51.31|1175 Landgraviato de Hesse;1187 Landgraviato de Hesse;1199 Landgraviato de Hesse
Jever 7.9 53.57|1175 Senhorio de Jever;1187 Senhorio de Jever;1199 Senhorio de Jever
Metz 6.18 49.12|1175 Bispados de Metz;1187 Bispados de Metz;1199 Bispados de Metz
Montalcino 11.49 43.06|1175 República de Siena;1187 República de Siena;1199 República de Siena
Quios 26.1 38.37|1175 Quios;1187 Quios;1199 Quios
Ulcinj 19.21 41.93|1175 República de Ven;1187 República de Ven;1199 República de Ven
Colombo 79.86 6.93|1175 Reino de Kotte/Ceilão;1187 Reino de Kotte/Ceilão;1199 Reino de Kotte/Ceilão
Kotte 79.9 6.89|1175 Reino de Kotte;1187 Reino de Kotte;1199 Reino de Kotte
Mrauk-U 93.19 20.59|1175 Reino de Mrauk;1187 Reino de Mrauk;1199 Reino de Mrauk
Chiang_Mai 98.98 18.79|1175 Reino de Lan Na;1187 Reino de Lan Na;1199 Reino de Lan Na
Ayutthaya 100.57 14.35|1175 Reino de Ayutthaya (Sião);1187 Reino de Ayutthaya (Sião);1199 Reino de Ayutthaya (Sião)
Vientiane 102.6 17.97|1175 Reino de Lan Xang;1187 Reino de Lan Xang;1199 Reino de Lan Xang
Mombaça 39.60 -3.95|1175 Sultanato de Mom;1187 Sultanato de Mom;1199 Sultanato de Mom
Gao -0.04 16.27|1175 Império Songai;1187 Império Songai;1199 Império Songai
Temuco -72.6 -38.74|1175 Wallmapu;1187 Wallmapu;1199 Wallmapu
Ehrenbreitstein 7.615 50.365|1175 Eleitorado de Tré;1187 Eleitorado de Tré;1199 Eleitorado de Tré
Reval 24.75 59.44|1175 Livônia (Ordem Teutônica);1187 Livônia (Ordem Teutônica);1199 Livônia (Ordem Teutônica)
Põltsamaa 25.97 58.65|1175 Livônia (Ordem Teutônica);1187 Livônia (Ordem Teutônica);1199 Livônia (Ordem Teutônica)
Udaipur 73.71 24.58|1175 Reinos rajputes (Mewar, Marwar, Amber e ;1187 Reinos rajputes (Mewar, Marwar, Amber e ;1199 Reinos rajputes (Mewar, Marwar, Amber e 
Angol -72.7 -37.8|1175 Wallmapu (mapuches independentes);1187 Wallmapu (mapuches independentes);1199 Wallmapu (mapuches independentes)
Pärnu 24.5 58.39|1175 Bispado de Ösel-Wiek;1187 Bispado de Ösel-Wiek;1199 Bispado de Ösel-Wiek
Amboina 128.18 -3.7|1175 Molucas (Ternate, Tidore e outros);1187 Molucas (Ternate, Tidore e outros);1199 Molucas (Ternate, Tidore e outros)
Mergui 98.6 12.44|1175 Reino de Ayutthaya (Sião);1187 Reino de Ayutthaya (Sião);1199 Reino de Ayutthaya (Sião)
Osorno -73.14 -40.57|1175 Wallmapu (mapuches independentes);1187 Wallmapu (mapuches independentes);1199 Wallmapu (mapuches independentes)
Mirandola 11.07 44.89|1175 Condado de Mirandola;1187 Condado de Mirandola;1199 Condado de Mirandola
Savanur 75.33 14.97|1175 Império de Vijayanagara;1187 Império de Vijayanagara;1199 Império de Vijayanagara
Lassa 91.1 29.65|1175 Tibete (Rinpungpa);1187 Tibete (Rinpungpa);1199 Tibete (Rinpungpa)
Gingee 79.42 12.25|1175 Império de Vijayanagara;1187 Império de Vijayanagara;1199 Império de Vijayanagara
Vellore 79.13 12.92|1175 Império de Vijayanagara;1187 Império de Vijayanagara;1199 Império de Vijayanagara
Vinnytsia 28.47 49.23|1175 Grão-Ducado da Lituânia;1187 Grão-Ducado da Lituânia;1199 Grão-Ducado da Lituânia
Kolar 78.13 13.14|1175 Império de Vijayanagara;1187 Império de Vijayanagara;1199 Império de Vijayanagara
Chyhyryn 32.66 49.08|1175 Grão-Ducado da Lituânia;1187 Grão-Ducado da Lituânia;1199 Grão-Ducado da Lituânia
Bratslav 28.94 48.82|1175 Grão-Ducado da Lituânia;1187 Grão-Ducado da Lituânia;1199 Grão-Ducado da Lituânia
Bila_Tserkva 30.11 49.8|1175 Grão-Ducado da Lituânia;1187 Grão-Ducado da Lituânia;1199 Grão-Ducado da Lituânia
Kyiv 30.52 50.45|1175 Grão-Ducado da Lituânia;1187 Grão-Ducado da Lituânia;1199 Grão-Ducado da Lituânia
Poltava 34.55 49.59|1175 Grão-Ducado da Lituânia;1187 Grão-Ducado da Lituânia;1199 Grão-Ducado da Lituânia
Madras 80.27 13.08|1175 Império de Vijayanagara;1187 Império de Vijayanagara;1199 Império de Vijayanagara
Gurramkonda 78.58 13.78|1175 Império de Vijayanagara;1187 Império de Vijayanagara;1199 Império de Vijayanagara
Kadapa 78.82 14.47|1175 Império de Vijayanagara;1187 Império de Vijayanagara;1199 Império de Vijayanagara
Arcot 79.33 12.9|1175 Império de Vijayanagara;1187 Império de Vijayanagara;1199 Império de Vijayanagara
Mangalore 74.86 12.88|1175 Império de Vijayanagara;1187 Império de Vijayanagara;1199 Império de Vijayanagara
Minsk 27.57 53.9|1175 Grão-Ducado da Lituânia;1187 Grão-Ducado da Lituânia;1199 Grão-Ducado da Lituânia
Hofuf 49.58 25.38|1175 Tribos árabes;1187 Tribos árabes;1199 Tribos árabes
Ramanathapuram 78.83 9.37|1175 Império de Vijayanagara;1187 Império de Vijayanagara;1199 Império de Vijayanagara
Nikopol 34.4 47.57|1175 Campos Selvagens (estepe);1187 Campos Selvagens (estepe);1199 Campos Selvagens (estepe)
Surat 72.83 21.2|1175 Sultanato de Guzerate;1187 Sultanato de Guzerate;1199 Sultanato de Guzerate
Bharuch 72.99 21.7|1175 Sultanato de Guzerate;1187 Sultanato de Guzerate;1199 Sultanato de Guzerate
Savannah -81.09 32.08|1175 Chefias mississipianas (Coosa e outras);1187 Chefias mississipianas (Coosa e outras);1199 Chefias mississipianas (Coosa e outras)
Pensacola -87.2 30.42|1175 None;1187 None;1199 None
Rajpipla 73.5 21.87|1175 Sultanato de Guzerate;1187 Sultanato de Guzerate;1199 Sultanato de Guzerate
Jaipur 75.79 26.91|1175 Reinos rajputes (Mewar, Marwar, Amber e ;1187 Reinos rajputes (Mewar, Marwar, Amber e ;1199 Reinos rajputes (Mewar, Marwar, Amber e 
Tiruchirappalli 78.7 10.8|1175 Império de Vijayanagara;1187 Império de Vijayanagara;1199 Império de Vijayanagara
Karikal 79.83 10.92|1175 Império de Vijayanagara;1187 Império de Vijayanagara;1199 Império de Vijayanagara
Mysore 76.64 12.3|1175 Império de Vijayanagara;1187 Império de Vijayanagara;1199 Império de Vijayanagara
Bednur 75.03 13.82|1175 Império de Vijayanagara;1187 Império de Vijayanagara;1199 Império de Vijayanagara
Gorkha 84.63 28.0|1175 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1187 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1199 Reinos Chaubisi (Lamjung, Tanahun, Palpa
Chitradurga 76.4 14.23|1175 Império de Vijayanagara;1187 Império de Vijayanagara;1199 Império de Vijayanagara
Montgomery -86.3 32.38|1175 Chefias mississipianas (Coosa e outras);1187 Chefias mississipianas (Coosa e outras);1199 Chefias mississipianas (Coosa e outras)
Mendoza -68.84 -32.89|1175 Puelmapu (mapuches, ranqueles e tehuelch;1187 Puelmapu (mapuches, ranqueles e tehuelch;1199 Puelmapu (mapuches, ranqueles e tehuelch
Akhaltsikhe 42.98 41.64|1175 Atabegado;1187 Atabegado;1199 Atabegado
Burhanpur 76.23 21.31|1175 Sultanato de Kha;1187 Sultanato de Kha;1199 Sultanato de Kha
Luanda 13.24 -8.84|1175 Reino do Congo;1187 Reino do Congo;1199 Reino do Congo
San_Luis_Potosí -100.98 22.15|1175 Grande Chich;1187 Grande Chich;1199 Grande Chich
Aquisgrano_Rheinberg 6.6 51.55|1175 Eleitorado de Col;1187 Eleitorado de Col;1199 Eleitorado de Col
Göttingen 9.93 51.53|1175 Principado de Cal;1187 Principado de Cal;1199 Principado de Cal
Osterode 10.25 51.73|1175 Principado de Gru;1187 Principado de Gru;1199 Principado de Gru
Rheinberg 6.6 51.55|1175 Eleitorado de Colônia;1187 Eleitorado de Colônia;1199 Eleitorado de Colônia
Hetu_Ala 124.87 41.7|1175 Tribos jurchéns;1187 Tribos jurchéns;1199 Tribos jurchéns
Hanôver 9.73 52.37|1175 Principado de Calenberg-Göttingen;1187 Principado de Calenberg-Göttingen;1199 Principado de Calenberg-Göttingen
Bogor 106.8 -6.6|1175 Reino da Sunda (Pajajaran);1187 Reino da Sunda (Pajajaran);1199 Reino da Sunda (Pajajaran)
Olivença -7.1 38.68|1175 Reino de Portugal;1187 Reino de Portugal;1199 Reino de Portugal
Fort-Dauphin 46.98 -25.0|1175 Povos e chefias de Madagascar;1187 Povos e chefias de Madagascar;1199 Povos e chefias de Madagascar
Santa_Fé -105.94 35.69|1175 Pewa;1187 Pewa;1199 Pewa
Québec -71.21 46.81|1175 Caçadores-coletores da floresta subártic;1187 Caçadores-coletores da floresta subártic;1199 Caçadores-coletores da floresta subártic
Kumasi -1.62 6.69|1175 Estados acãs do interior;1187 Estados acãs do interior;1199 Estados acãs do interior
El_Fasher 25.35 13.63|1175 Reino Tunjur (Darfur);1187 Reino Tunjur (Darfur);1199 Reino Tunjur (Darfur)
Abomei 1.99 7.19|1175 Chefias do planalto de Abomé;1187 Chefias do planalto de Abomé;1199 Chefias do planalto de Abomé
Vercelli 8.42 45.32|1175 Ducado de Sab;1187 Ducado de Sab;1199 Ducado de Sab
Donauwörth 10.78 48.72|1175 Cidade Livre de Don;1187 Cidade Livre de Don;1199 Cidade Livre de Don
Asirgarh 76.29 21.47|1175 Sultanato de Kha;1187 Sultanato de Kha;1199 Sultanato de Kha
Agartala 91.28 23.83|1175 Reino de Trip;1187 Reino de Trip;1199 Reino de Trip
Shigatse 88.88 29.27|1175 Tibete;1187 Tibete;1199 Tibete
Shenyang 123.43 41.8|1175 Dinastia Ming;1187 Dinastia Ming;1199 Dinastia Ming
Tainan 120.2 23.0|1175 Povos indígenas de T/Povos aborígenes;1187 Povos indígenas de T/Povos aborígenes;1199 Povos indígenas de T/Povos aborígenes
Benguela 13.4 -12.58|1175 Povos bantos;1187 Povos bantos;1199 Povos bantos
Arguim -16.45 20.6|1175 Arguim (P;1187 Arguim (P;1199 Arguim (P
Yeniseysk 92.17 58.45|1175 Povos da Sibéria (evenques, iacutos, sam;1187 Povos da Sibéria (evenques, iacutos, sam;1199 Povos da Sibéria (evenques, iacutos, sam
Annapolis_Royal -65.4 44.75|1175 Mi'kma'ki (mi'kmaq);1187 Mi'kma'ki (mi'kmaq);1199 Mi'kma'ki (mi'kmaq)
Port_Royal_Acádia -65.5 44.75|1175 Mi'kma'ki (mi'kmaq);1187 Mi'kma'ki (mi'kmaq);1199 Mi'kma'ki (mi'kmaq)
Port_Royal -65.5 44.75|1175 Mi'kma'ki (mi'kmaq);1187 Mi'kma'ki (mi'kmaq);1199 Mi'kma'ki (mi'kmaq)
Georgetown -58.16 6.81|1175 Povos indígenas;1187 Povos indígenas;1199 Povos indígenas
Fushun 123.92 41.87|1175 Dinastia Ming;1187 Dinastia Ming;1199 Dinastia Ming
Bone 120.25 -4.54|1175 Reino de Bone;1187 Reino de Bone;1199 Reino de Bone
Frankenthal 8.35 49.53|1175 Eleitorado do Pal;1187 Eleitorado do Pal;1199 Eleitorado do Pal
Amberg 11.86 49.44|1175 Eleitorado do Palatinado;1187 Eleitorado do Palatinado;1199 Eleitorado do Palatinado
Mogúncia 8.27 50.0|1175 Eleitorado de Mog;1187 Eleitorado de Mog;1199 Eleitorado de Mog
Würzburg 9.93 49.79|1175 Principado-Bispado de W;1187 Principado-Bispado de W;1199 Principado-Bispado de W
Magdeburgo 11.63 52.13|1175 Arcebispado de Mag;1187 Arcebispado de Mag;1199 Arcebispado de Mag
Wismar 11.46 53.89|1175 Ducado de Meck;1187 Ducado de Meck;1199 Ducado de Meck
Güstrow 12.18 53.8|1175 Ducado de Meck;1187 Ducado de Meck;1199 Ducado de Meck
Bremervörde 9.14 53.48|1175 Príncipe-Arc;1187 Príncipe-Arc;1199 Príncipe-Arc
Aarhus 10.15 56.16|1175 Dinamarca-N;1187 Dinamarca-N;1199 Dinamarca-N
Tsaparang 79.67 31.48|1175 Reino de Guge;1187 Reino de Guge;1199 Reino de Guge
Kaiyuan 124.04 42.54|1175 Dinastia Ming;1187 Dinastia Ming;1199 Dinastia Ming
Jinzhou 121.13 41.1|1175 Dinastia Ming;1187 Dinastia Ming;1199 Dinastia Ming
Keelung 121.74 25.13|1175 Povos indígenas de T/Povos aborígenes;1187 Povos indígenas de T/Povos aborígenes;1199 Povos indígenas de T/Povos aborígenes
Ilha_de_Moçambique 40.72 -15.03|1175 *;1187 *;1199 *
Plymouth_MA -70.67 41.96|1175 Povos algonquinos do litoral (powhatans,;1187 Povos algonquinos do litoral (powhatans,;1199 Povos algonquinos do litoral (powhatans,
Boston -71.06 42.36|1175 Povos algonquinos do litoral (powhatans,;1187 Povos algonquinos do litoral (powhatans,;1199 Povos algonquinos do litoral (powhatans,
Nova_Amsterdã -73.98 40.75|1175 Lenapes;1187 Lenapes;1199 Lenapes
Yakutsk 129.73 62.03|1175 Povos da Sibéria (evenques, iacutos, sam;1187 Povos da Sibéria (evenques, iacutos, sam;1199 Povos da Sibéria (evenques, iacutos, sam
Landau 8.12 49.2|1175 Cidade Livre de Land;1187 Cidade Livre de Land;1199 Cidade Livre de Land
Quilengues 14.08 -14.08|1175 Povos bantos;1187 Povos bantos;1199 Povos bantos
Caconda 15.06 -13.74|1175 Povos bantos;1187 Povos bantos;1199 Povos bantos
Colmar 7.36 48.08|1175 Alsácia (bispado de Estrasburgo, Décapol;1187 Alsácia (bispado de Estrasburgo, Décapol;1199 Alsácia (bispado de Estrasburgo, Décapol
Philippsburg 8.45 49.23|1175 Principado-Bispado de Esp;1187 Principado-Bispado de Esp;1199 Principado-Bispado de Esp
Tobago -60.7 11.23|1175 Tobago (caribes);1187 Tobago (caribes);1199 Tobago (caribes)
Erfurt 11.03 50.98|1175 Cidade de E;1187 Cidade de E;1199 Cidade de E
Mannheim 8.47 49.49|1175 Eleitorado do Palatinado;1187 Eleitorado do Palatinado;1199 Eleitorado do Palatinado
Saarbrücken 7.0 49.24|1175 Condados de Nassau;1187 Condados de Nassau;1199 Condados de Nassau
Nova_York -73.95 40.72|1175 Lenapes;1187 Lenapes;1199 Lenapes
Braunau 13.04 48.26|1175 Ducado da Baviera;1187 Ducado da Baviera;1199 Ducado da Baviera
Montreal_ -73.6 45.5|1175 Caçadores-coletores da floresta subártic;1187 Caçadores-coletores da floresta subártic;1199 Caçadores-coletores da floresta subártic
Frankfurt 8.68 50.11|1175 Cidade Livre;1187 Cidade Livre;1199 Cidade Livre
Urumqi 87.6 43.8|1175 Oirates (dörbetes, torgutes, khoshut e z;1187 Oirates (dörbetes, torgutes, khoshut e z;1199 Oirates (dörbetes, torgutes, khoshut e z
Montreal -73.57 45.5|1175 Caçadores-coletores da floresta subártic;1187 Caçadores-coletores da floresta subártic;1199 Caçadores-coletores da floresta subártic
Pointe-à-Pitre -61.53 16.24|1175 Caribes;1187 Caribes;1199 Caribes
Kinmen 118.37 24.45|1175 Dinastia Ming;1187 Dinastia Ming;1199 Dinastia Ming
Hong_Kong 114.15 22.35|1175 Dinastia Ming;1187 Dinastia Ming;1199 Dinastia Ming
Palembang 104.75 -2.98|1175 Reino de Palembang;1187 Reino de Palembang;1199 Reino de Palembang
Guastalla 10.65 44.92|1175 Condado de Gua;1187 Condado de Gua;1199 Condado de Gua
Halberstadt 11.05 51.9|1175 Principado-Bispado de Halb;1187 Principado-Bispado de Halb;1199 Principado-Bispado de Halb
Dege 98.58 31.81|1175 Kham;1187 Kham;1199 Kham
Guiyang 106.7 26.6|1175 Dinastia Ming;1187 Dinastia Ming;1199 Dinastia Ming
Guilin 110.28 25.28|1175 Dinastia Ming;1187 Dinastia Ming;1199 Dinastia Ming
Zhoushan 122.1 30.05|1175 Dinastia Ming;1187 Dinastia Ming;1199 Dinastia Ming
Xiamen_45 118.1 24.5|1175 Dinastia Ming;1187 Dinastia Ming;1199 Dinastia Ming
Santa_Cruz_45 -64.75 17.73|1175 None;1187 None;1199 None
Xiamen 118.1 24.47|1175 Dinastia Ming;1187 Dinastia Ming;1199 Dinastia Ming
Santa_Cruz -64.75 17.73|1175 None;1187 None;1199 None
Bremen_Stade 9.47 53.6|1175 Príncipe-Arcebispado d;1187 Príncipe-Arcebispado d;1199 Príncipe-Arcebispado d
Nizhnekolymsk 160.9 68.5|1175 Povos da Sibéria (even;1187 Povos da Sibéria (even;1199 Povos da Sibéria (even
Xining 101.77 36.62|1175 Dinastia Ming;1187 Dinastia Ming;1199 Dinastia Ming
Castries -60.99 14.01|1175 Caribes;1187 Caribes;1199 Caribes
Richmond -77.44 37.54|1175 Povos algonquinos do l;1187 Povos algonquinos do l;1199 Povos algonquinos do l
Aberdeen -2.15 57.15|1175 Reino da Esc;1187 Reino da Esc;1199 Reino da Esc
Orange 4.81 44.14|1175 Principado de Or;1187 Principado de Or;1199 Principado de Or
Copenhague_45 12.53 55.67|1175 Dinamarca-N;1187 Dinamarca-N;1199 Dinamarca-N
Trondheim 10.4 63.4|1175 Dinamarca-N;1187 Dinamarca-N;1199 Dinamarca-N
Chita 113.5 52.05|1175 Transba;1187 Transba;1199 Transba
Ha_Tinh 105.88 18.34|1175 Đại Việt (d;1187 Đại Việt (d;1199 Đại Việt (d
Cidade_do_Cabo 18.45 -33.95|1175 Povos cois;1187 Povos cois;1199 Povos cois
Paramaribo -55.2 5.82|1175 Povos da Gui;1187 Povos da Gui;1199 Povos da Gui
Erie_PA -80.08 42.1|1175 Eries;1187 Eries;1199 Eries
Nerchinsk 116.55 51.98|1175 Transbai;1187 Transbai;1199 Transbai
Caiena -52.33 4.92|1175 Povos da Gui;1187 Povos da Gui;1199 Povos da Gui
Saint-Louis -16.5 16.03|1175 Povos e che;1187 Povos e che;1199 Povos e che
Dinant 4.92 50.255|1175 Principado-Bispado de L;1187 Principado-Bispado de L;1199 Principado-Bispado de L
Estrasburgo 7.75 48.58|1175 Cidade Livre;1187 Cidade Livre;1199 Cidade Livre
Zweibrücken 7.36 49.25|1175 Ducado do Pal;1187 Ducado do Pal;1199 Ducado do Pal
Halle 11.97 51.48|1175 Arcebispado;1187 Arcebispado;1199 Arcebispado
Brunsvique 10.52 52.27|1175 Cidade de B;1187 Cidade de B;1199 Cidade de B
Oldenburg 8.21 53.14|1175 Condado de Old;1187 Condado de Old;1199 Condado de Old
Khotyn 26.49 48.51|1175 Principado da Mol;1187 Principado da Mol;1199 Principado da Mol
Hualien 121.55 23.98|1175 Povos indígenas de T;1187 Povos indígenas de T;1199 Povos indígenas de T
Guam 144.79 13.45|1175 Guam (c;1187 Guam (c;1199 Guam (c
Filadélfia -75.17 39.98|1175 Lenapes;1187 Lenapes;1199 Lenapes
Cafayate -65.98 -26.07|1175 Vales;1187 Vales;1199 Vales
Ayawaso -0.28 5.68|1175 Reino de Acra;1187 Reino de Acra;1199 Reino de Acra
Bulawayo 28.58 -20.15|1175 Reino de Butua;1187 Reino de Butua;1199 Reino de Butua
Dubrovnik 18.1 42.65|1175 República de Rag;1187 República de Rag;1199 República de Rag
Iași 27.59 47.16|1175 Principado da Mol;1187 Principado da Mol;1199 Principado da Mol
Abakan 91.4 53.7|1175 Quirguizes;1187 Quirguizes;1199 Quirguizes
Saigon 106.7 10.78|1175 Reino do Camb;1187 Reino do Camb;1199 Reino do Camb
Havana -82.38 23.13|1175 Cuba/Capitania;1187 Cuba/Capitania;1199 Cuba/Capitania
Hotin 26.49 48.51|1175 Principado da Moldávia;1187 Principado da Moldávia;1199 Principado da Moldávia
Petropavlovsk-Kamchatski 158.65 53.02|1175 Itelmenes;1187 Itelmenes;1199 Itelmenes
Bencoolen 102.26 -3.8|1175 Sumatra;1187 Sumatra;1199 Sumatra
Lexington -84.5 38.04|1175 Vale do Ohio;1187 Vale do Ohio;1199 Vale do Ohio
Columbus -83.0 39.96|1175 Vale do Ohio;1187 Vale do Ohio;1199 Vale do Ohio
Barcelonnette 6.65 44.39|1175 Ducado de Sab;1187 Ducado de Sab;1199 Ducado de Sab
Liège 5.57 50.64|1175 Principado-Bispado de Liège;1187 Principado-Bispado de Liège;1199 Principado-Bispado de Liège
Celle 10.08 52.62|1175 Principado de Lun;1187 Principado de Lun;1199 Principado de Lun
Quedlinburg 11.15 51.79|1175 Estados men;1187 Estados men;1199 Estados men
Nordhausen 10.79 51.5|1175 Estados men;1187 Estados men;1199 Estados men
Paramushir 155.8 50.35|1175 Ainus;1187 Ainus;1199 Ainus
Simushir 152.0 47.0|1175 Ainus;1187 Ainus;1199 Ainus
Kunashir 145.9 44.15|1175 Ainus;1187 Ainus;1199 Ainus
Kythira 23.0 36.2|1175 República de Ven;1187 República de Ven;1199 República de Ven
Nassau -77.35 25.06|1175 Bahamas;1187 Bahamas;1199 Bahamas
Ha_Tien 104.49 10.38|1175 Reino do Cam;1187 Reino do Cam;1199 Reino do Cam
Champasak 105.87 14.89|1175 Reino de Lan;1187 Reino de Lan;1199 Reino de Lan
Anadyr 177.0 64.8|1175 Chukotka;1187 Chukotka;1199 Chukotka
Barnaul 83.77 53.35|1175 Altai;1187 Altai;1199 Altai
Iqaluit -68.52 63.75|1175 Inuítes;1187 Inuítes;1199 Inuítes
Kuujjuaq -68.4 58.1|1175 Innus;1187 Innus;1199 Innus
Hanau 8.92 50.13|1175 Condado de Han;1187 Condado de Han;1199 Condado de Han
Craiova 23.8 44.32|1175 Principado da Val;1187 Principado da Val;1199 Principado da Val
Trivandrum 76.94 8.52|1175 Reino de Ven;1187 Reino de Ven;1199 Reino de Ven
Bhawanipatna 83.16 19.91|1175 Reino de Kal;1187 Reino de Kal;1199 Reino de Kal
Vĩnh_Long 105.97 10.25|1175 Reino do Cam;1187 Reino do Cam;1199 Reino do Cam
Cần_Thơ 105.78 10.04|1175 Reino do Cam;1187 Reino do Cam;1199 Reino do Cam
Allada 2.15 6.66|1175 Reino de All;1187 Reino de All;1199 Reino de All
Labé -12.28 11.32|1175 Povos;1187 Povos;1199 Povos
Riad 46.72 24.63|1175 Tribos;1187 Tribos;1199 Tribos
Natchez -91.4 31.56|1175 Natchez;1187 Natchez;1199 Natchez
Vila_Boa_de_Goiás -50.14 -15.93|1175 Povos;1187 Povos;1199 Povos
Nuuk -51.74 64.18|1175 Groenlândia (in;1187 Groenlândia (in;1199 Groenlândia (in
Swellendam 20.44 -34.02|1175 Povos coi;1187 Povos coi;1199 Povos coi
Bakhchysarai 33.86 44.75|1175 Canato da Crim;1187 Canato da Crim;1199 Canato da Crim
Kottayam 76.52 9.59|1175 Principados do c;1187 Principados do c;1199 Principados do c
Ras_al-Khaimah 55.96 25.78|1175 Xeicados;1187 Xeicados;1199 Xeicados
Kyebi -0.55 6.17|1175 Estados ak;1187 Estados ak;1199 Estados ak
Rio_Grande -52.1 -32.03|1175 Povos/Charrua/Minuano;1187 Povos/Charrua/Minuano;1199 Povos/Charrua/Minuano
Nioro -9.59 15.23|1175 Povos/Tribos;1187 Povos/Tribos;1199 Povos/Tribos
Porto_Alegre -51.23 -30.03|1175 Povos;1187 Povos;1199 Povos
Syracuse -76.15 43.05|1175 Confederação Haud;1187 Confederação Haud;1199 Confederação Haud
Echota -84.2 35.5|1175 Nação Cher;1187 Nação Cher;1199 Nação Cher
Victoria_SC 55.45 -4.62|1175 */-;1187 */-;1199 */-
Port_Stanley -59.79 -51.52|1175 */-/Ilhas Mal;1187 */-/Ilhas Mal;1199 */-/Ilhas Mal
Veneza 12.33 45.44|1175 República de Ven;1187 República de Ven;1199 República de Ven
Roma 12.48 41.89|1175 Estados Papais;1187 Estados Papais;1199 Estados Papais
Salzburgo 13.04 47.8|1175 Principado-Arce;1187 Principado-Arce;1199 Principado-Arce
Nuremberg 11.08 49.45|1175 Cidade Livre Imperial de Nur;1187 Cidade Livre Imperial de Nur;1199 Cidade Livre Imperial de Nur
Hamburgo 10.0 53.55|1175 Cidade Livre;1187 Cidade Livre;1199 Cidade Livre
Melitopol 35.37 46.85|1175 Canato da Cri;1187 Canato da Cri;1199 Canato da Cri
Leh 77.58 34.16|1175 Reino de Lad;1187 Reino de Lad;1199 Reino de Lad
Bhuj 69.67 23.25|1175 Reino de Kut;1187 Reino de Kut;1199 Reino de Kut
Ranchi 85.33 23.36|1175 Chefias;1187 Chefias;1199 Chefias
Jabalpur 79.95 23.17|1175 Reino de Gar;1187 Reino de Gar;1199 Reino de Gar
Jagdalpur 82.02 19.08|1175 Reino de Bas;1187 Reino de Bas;1199 Reino de Bas
Jumla 82.18 29.27|1175 Reinos Bai;1187 Reinos Bai;1199 Reinos Bai
Almora 79.66 29.6|1175 Reino de Kum;1187 Reino de Kum;1199 Reino de Kum
Imphal 93.94 24.81|1175 Reino de Man;1187 Reino de Man;1199 Reino de Man
Bangcoc 100.5 13.75|1175 Reino de Ayu;1187 Reino de Ayu;1199 Reino de Ayu
Patani 101.27 6.87|1175 Reino de Ayu/Sultanato de Pat;1187 Reino de Ayu/Sultanato de Pat;1199 Reino de Ayu/Sultanato de Pat
Phnom_Penh 104.92 11.56|1175 Reino do Cam;1187 Reino do Cam;1199 Reino do Cam
Penang 100.33 5.41|1175 Kedah;1187 Kedah;1199 Kedah
Banyuwangi 114.37 -8.22|1175 Reino de Bla;1187 Reino de Bla;1199 Reino de Bla
Naha 127.68 26.21|1175 Reino de Ry/Reino das Ry/Ryukyu;1187 Reino de Ry/Reino das Ry/Ryukyu;1199 Reino de Ry/Reino das Ry/Ryukyu
Murzuq 13.92 25.92|1175 Fezzan;1187 Fezzan;1199 Fezzan
Kilwa 39.51 -8.96|1175 Sultanato de Kil;1187 Sultanato de Kil;1199 Sultanato de Kil
Oió 3.93 7.85|1175 Império de Oió;1187 Império de Oió;1199 Império de Oió
Kano 8.52 12.0|1175 Estados hau;1187 Estados hau;1199 Estados hau
Graaff-Reinet 24.53 -32.25|1175 Povos/Khoi/San;1187 Povos/Khoi/San;1199 Povos/Khoi/San
Chattanooga -85.31 35.05|1175 Reserva/Nação Che;1187 Reserva/Nação Che;1199 Reserva/Nação Che
San_Francisco -122.42 37.77|1175 */-;1187 */-;1199 */-
San_Diego -117.16 32.72|1175 */-;1187 */-;1199 */-
Kingston -76.79 17.97|1175 Jamaica/Índias Ocid;1187 Jamaica/Índias Ocid;1199 Jamaica/Índias Ocid
Sydney 151.21 -33.87|1175 Povos;1187 Povos;1199 Povos
Alice_Springs 133.88 -23.7|1175 Arrernte;1187 Arrernte;1199 Arrernte
Auckland 174.76 -36.85|1175 Nova Zel;1187 Nova Zel;1199 Nova Zel
Honolulu -157.86 21.31|1175 Reino/Reinos/Ilhas Hav;1187 Reino/Reinos/Ilhas Hav;1199 Reino/Reinos/Ilhas Hav
Papeete -149.57 -17.54|1175 Taiti/Reino/Povos;1187 Taiti/Reino/Povos;1199 Taiti/Reino/Povos'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in re.split(r';(?! )',r):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q in('-','*None') if x in('*','-') else q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
