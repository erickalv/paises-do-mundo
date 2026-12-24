"""Prova do bloco 1200-1224: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades64.py [b64-formas.json]"""
import json,re,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b64-formas.json')); S=[s for s in S if s['y0']<=1885]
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
T='''Paris 2.35 48.86|1200 Reino da Fra;1224 Reino da Fra
Rouen 1.1 49.44|1200 Império Ang;1203 Império Ang;1204 Reino da Fra
Angers -.55 47.47|1202 Império Ang;1203 Reino da Fra
Poitiers .34 46.58|1203 Império Ang;1204 Reino da Fra
La_Rochelle -1.12 46.18|1203 Império Ang;1204 Guiena (Ing;1223 Guiena (Ing;1224 Reino da Fra
Bordeaux -.58 44.84|1203 Império Ang;1204 Guiena (Ing;1224 Guiena (Ing
Toulouse 1.44 43.6|1200 Condado de Toulouse (Raimundo VI);1214 Condado de Toulouse (Raimundo VI);1215 Terras de Sim;1216 Terras de Sim;1217 Condado de Toulouse (Raimundo VI);1222 Condado de Toulouse (Raimundo VII)
Carcassonne 2.35 43.21|1208 Carcassonne e B;1209 Terras de Sim;1217 Terras de Sim;1218 Terras de Ama;1224 Carcassonne e B
Rennes -1.68 48.11|1202 Ducado da Bretanha (Art;1203 Ducado da Bretanha (Ali;1213 Ducado da Bretanha (Ped
Gent 3.72 51.05|1205 Condado de Flandres (Bal;1206 Condado de Flandres (Joa
Londres -.12 51.5|1200 Reino da Ing;1224 Reino da Ing
Edimburgo -3.2 55.93|1200 Reino da Esc;1224 Reino da Esc
Caernarfon -4.27 53.14|1200 Gwynedd (Lly;1224 Gwynedd (Lly
Welshpool -3.15 52.66|1207 Powys (Gwe;1208 Gwynedd (Lly;1210 Powys (Gwe;1216 Gwynedd (Lly
Aberystwyth -4.08 52.41|1207 Deheubarth;1208 Gwynedd (Lly;1211 Reino da Ing;1215 Gwynedd (Lly
Cardigan -4.66 52.08|1214 Reino da Ing;1215 Gwynedd (Lly;1223 Reino da Ing
Viena 16.37 48.21|1200 Áustria e Est;1224 Áustria e Est
Praga 14.42 50.09|1200 Reino da Boêmia (Ota;1224 Reino da Boêmia (Ota
Meissen 13.47 51.16|1220 Marca de Meissen (Die;1221 Marca de Meissen (Hen
Lübeck 10.69 53.87|1201 Holstein;1224 Holstein
Copenhague 12.57 55.68|1200 Reino da Din;1224 Reino da Din
Verona 10.99 45.44|1200 Comuna de Verona;1224 Comuna de Verona
Palermo 13.36 38.12|1200 Reino da Sicília (Fred;1224 Reino da Sicília (Fred
Leão -5.57 42.6|1200 Reino de Leão;1224 Reino de Leão
Burgos -3.7 42.34|1200 Reino de Castela;1224 Reino de Castela
Ciudad_Real -3.93 38.99|1211 Califado Alm;1212 Reino de Castela
Córdoba -4.78 37.89|1200 Califado Alm;1224 Califado Alm
Valência -.38 39.47|1200 Califado Alm;1224 Califado Alm
Palma 2.65 39.57|1202 Ilhas Bal;1203 Califado Alm
Lisboa -9.14 38.72|1200 Reino de Portugal;1224 Reino de Portugal
Alcácer -8.51 38.37|1216 Califado Alm;1217 Reino de Portugal
Riga 24.11 56.95|1200 Livônios;1201 Bispado da Liv;1202 Livônia
Koknese 25.42 56.64|1207 Principado de Kok;1208 Livônia
Tartu 26.72 58.38|1214 Estonianos;1215 Livônia;1223 Estonianos;1224 Livônia
Tallinn 24.75 59.44|1218 Estonianos;1219 Estônia (Din
Viljandi 25.59 58.36|1216 Estonianos;1217 Livônia
Kuressaare 22.49 58.25|1200 Saaremaa;1224 Saaremaa
Cracóvia 19.94 50.06|1201 Cracóvia e Grande;1202 Cracóvia (Lad;1206 Cracóvia e San;1210 Cracóvia (Mie;1211 Cracóvia e San
Płock 19.7 52.55|1204 Sandomierz e Maz;1205 Mazóvia e Cuj
Poznań 16.93 52.41|1201 Cracóvia e Grande;1202 Grande Pol
Kalisz 18.09 51.76|1206 Grande Pol;1207 Kalisz;1217 Grande Pol
Gdańsk 18.65 54.35|1206 Pomerélia (Sam;1207 Pomerélia (Mes;1220 Pomerélia (Swa
Vilnius 25.28 54.69|1200 Lituânia (duq;1224 Lituânia (duq
Kiev 30.52 50.45|1200 Principado de Kiev;1224 Principado de Kiev
Halych 24.7 49.0|1204 Galícia e Volínia (Rom;1205 Galícia e Volínia (Dan;1206 Galícia (prí;1210 Galícia (ocu;1211 Galícia (Dan;1212 Galícia (Mstislav, o M;1213 Galícia (Vol;1214 Reino da Gal;1221 Galícia (Mstislav, o A
Volodymyr 24.32 50.85|1204 Galícia e Vol;1206 Volínia (prí;1215 Volínia (Dan
Vladimir 40.41 56.13|1200 Grão-Principado de Mos;1224 Grão-Principado de Mos
Riazã 40.4 54.4|1207 Grão-Principado de Ri;1208 Riazã (ocu;1212 Grão-Principado de Ri
Novgorod 31.27 58.52|1200 República de Nov;1224 República de Nov
Bolgar 49.05 54.97|1200 Bulgária do Vol;1224 Bulgária do Vol
Sarai 47.5 47.2|1200 Cumânia;1224 Cumânia
Budapeste 19.04 47.5|1200 Reino da Hun;1224 Reino da Hun
Zadar 15.24 44.12|1201 Reino da Hun;1202 República de Ven
Niš 21.9 43.32|1202 Império Biz;1203 Império Búlgaro (Kal;1214 Reino da Sér
Tarnovo 25.62 43.08|1206 Império Búlgaro (Kal;1207 Império Búlgaro (Bor;1218 Império Búlgaro (Joã
Plovdiv 24.75 42.15|1203 Império Biz;1204 Ducado de Fil;1205 Império Búlgaro (Kal;1208 Ducado de Fil
Melnik 23.39 41.52|1207 Império Búlgaro (Bor;1208 Ródope;1224 Ródope
Skopje 21.43 42.0|1202 Império Biz;1203 Império Búlgaro (Kal;1208 Prosek;1215 Império Búlgaro (Bor;1216 Despotado do Épiro (Teo
Tessalônica 22.94 40.64|1203 Império Biz;1204 Reino de Tes;1223 Reino de Tes;1224 Despotado do Épiro (Teo
Serres 23.55 41.09|1203 Império Biz;1204 Reino de Tes;1221 Despotado do Épiro (Teo
Adrianópolis 26.55 41.68|1203 Império Biz;1204 Império Lat;1205 Adrian;1206 Império Lat
Constantinopla 28.95 41.01|1203 Império Biz;1204 Império Lat;1224 Império Lat
Arta 20.99 39.16|1204 Império Biz;1205 Despotado do Épiro (Mig;1215 Despotado do Épiro (Teo
Larissa 22.42 39.64|1203 Império Biz;1204 Reino de Tes;1212 Despotado do Épiro (Mig
Andravida 21.27 37.91|1203 Império Biz;1204 Moreia;1205 Principado da Acaia (Guilherme de C;1209 Principado da Acaia (Godofredo I)
Corinto 22.93 37.94|1202 Império Biz;1203 Corinto e;1209 Corinto (Teo;1210 Principado da Acaia
Heraclião 25.13 35.31|1203 Império Biz;1204 Creta (sen;1206 Creta (Enr;1211 República de Ven
Niceia 29.72 40.43|1203 Império Biz;1204 Império de Nic;1224 Império de Nic
Trebizonda 39.72 41.0|1203 Império Biz;1204 Império de Tre
Sinop 35.15 42.02|1203 Império Biz;1204 Império de Tre;1214 Sultanato de Rum
Antália 30.7 36.9|1203 Império Biz;1204 Antália (Ald;1207 Sultanato de Rum;1212 Antália (rev;1216 Sultanato de Rum
Konya 32.48 37.87|1200 Sultanato de Rum;1224 Sultanato de Rum
Erzurum 41.28 39.9|1201 Saltúquidas;1202 Erzurum (ramo
Kars 43.09 40.6|1205 Saltúquidas;1206 Reino da Geó
Ahlat 42.45 38.75|1206 Shah-Armens;1207 Sultanato Aiúbida (Al;1218 Aiúbidas da Jaz
Tbilisi 44.79 41.71|1200 Reino da Geó;1224 Reino da Geó
Yerevan 44.51 40.18|1202 Atabeis;1203 Reino da Geó
Alepo 37.16 36.2|1200 Aiúbidas de Ale;1224 Aiúbidas de Ale
Damasco 36.3 33.51|1200 Sultanato Aiúbida (Al;1217 Sultanato Aiúbida (Al;1218 Aiúbidas de Dam
Jerusalém 35.22 31.78|1200 Sultanato Aiúbida (Al;1218 Aiúbidas de Dam
Acre 35.08 32.93|1200 Reino de Jer;1224 Reino de Jer
Jafa 34.76 32.05|1203 Sultanato Aiúbida (Al;1204 Reino de Jer
Cairo 31.24 30.04|1200 Sultanato Aiúbida (Al;1217 Sultanato Aiúbida (Al;1218 Sultanato Aiúbida do E
Damieta 31.81 31.42|1218 Sultanato Aiúbida do E;1219 Damieta;1220 Damieta;1221 Sultanato Aiúbida do E
Bagdá 44.37 33.31|1200 Califado Abá;1224 Califado Abá
Mosul 43.13 36.34|1200 Mosul (zên;1224 Mosul (zên
Tabriz 46.29 38.08|1200 Atabeis;1224 Atabeis
Hamadan 48.51 34.8|1216 Atabeis;1217 Império Cor;1221 Império Corásmio (Ghi;1224 Império Corásmio (Jal
Sari 53.06 36.57|1209 Mazandarão;1210 Império Cor
Shiraz 52.54 29.6|1200 Fars (Sal;1224 Fars (Sal
Kerman 57.08 30.28|1209 Kerman (ogu;1210 Império Cor;1222 Kerman (Qut
Nishapur 58.8 36.21|1200 Império Cor;1201 Império Ghú;1203 Império Cor;1221 Império Mongol
Herat 62.2 34.35|1205 Império Ghú;1206 Império Cor;1221 Império Mongol
Ghazni 68.42 33.55|1205 Império Ghú;1206 Ghazni (Taj;1215 Império Cor;1221 Império Mongol;1224 Ghazni e Bam
Samarcanda 66.96 39.65|1211 Canato Car;1212 Império Cor;1220 Império Mongol
Bucara 64.42 39.77|1206 Canato Car;1207 Império Cor;1220 Império Mongol
Urgench 60.63 41.55|1200 Império Cor;1220 Império Cor;1221 Império Mongol
Tokmok 75.3 42.84|1210 Kara Khitai (Liao;1211 Kara Khitai (Kuc;1218 Império Mongol
Kashgar 75.99 39.47|1210 Kara Khitai (Liao;1217 Kara Khitai (Kuc;1218 Império Mongol
Turfan 89.18 42.95|1208 Reino Uigur de Qocho (vassalo dos Kar;1209 Reino Uigur de Qocho (vassalo dos mon
Karakorum 102.8 47.2|1205 Tribos da Mon;1206 Império Mongol
Pequim 116.4 39.9|1200 Dinastia Jin;1214 Dinastia Jin;1215 Império Mongol
Kaifeng 114.3 34.8|1200 Dinastia Jin;1224 Dinastia Jin
Yinchuan 106.27 38.47|1200 Xia Oci;1224 Xia Oci
Hangzhou 120.16 30.25|1200 Dinastia Song;1224 Dinastia Song
Dali 100.23 25.6|1200 Reino de Dali;1224 Reino de Dali
Kaesong 126.55 37.97|1200 Reino de Gor;1224 Reino de Gor
Délhi 77.2 28.6|1202 Império Ghú;1205 Império Ghú;1206 Sultanato de Délhi;1224 Sultanato de Délhi
Lahore 74.34 31.55|1205 Império Ghú;1206 Sultanato de Délhi;1210 Lahore, Mul;1217 Sultanato de Délhi
Multan 71.52 30.2|1205 Império Ghú;1210 Lahore, Mul;1217 Multan e Uch
Malda 88.13 25.0|1203 Reino dos Sena;1204 Lakhnauti (Bak;1206 Sultanato de Lakh
Dhaka 90.4 23.72|1203 Reino dos Sena;1204 Reino dos Sena (Vik
Madurai 78.12 9.93|1215 Reino Pandya (vas;1216 Reino Pandya de Mad
Thanjavur 79.14 10.79|1200 Império Chola;1224 Império Chola
Polonnaruwa 81.0 7.94|1214 Reino de Polonnaruwa;1215 Reino de Polonnaruwa (Kal
Hanói 105.83 21.03|1200 Đại Việt (dinastia L;1224 Đại Việt (dinastia L
Quy_Nhon 109.1 13.85|1202 Champa;1203 Champa (ocu;1220 Champa
Angkor 103.87 13.41|1200 Império Khm;1224 Império Khm
Kediri 112.0 -7.8|1221 Reino de Ked;1222 Reino de Sin
Fez -5.0 34.03|1200 Califado Alm;1224 Califado Alm
Túnis 10.17 36.81|1202 Califado Alm;1203 Ifríquia;1205 Ifríquia;1206 Califado Alm
Trípoli 13.19 32.88|1200 Ifríquia;1206 Califado Alm
Sanaa 44.2 15.35|1201 Iêmen aiúbida (Al-Mui;1202 Iêmen aiúbida (An-N;1215 Iêmen aiúbida (Al-Mas
Lalibela 39.04 12.03|1200 Reino Zag;1224 Reino Zag
Koumbi_Saleh -7.97 15.77|1202 Império de Gana;1203 Império Sos
Divriği 38.12 39.37|1200 Mengujek;1224 Mengujek
Faro -7.93 37.02|1200 Califado Alm;1212 Califado Alm;1224 Califado Alm
Kaliningrad 20.51 54.71|1200 Sambianos;1212 Sambianos;1224 Sambianos
Alamut 50.59 36.44|1200 Estado niz;1212 Estado niz;1224 Estado niz
Pyongyang 125.75 39.02|1200 Reino de Gor;1212 Reino de Gor;1224 Reino de Gor
Marraquexe -7.99 31.63|1200 Califado Alm;1212 Califado Alm;1224 Califado Alm
Estocolmo 18.07 59.33|1200 Reino da Sué;1212 Reino da Sué;1224 Reino da Sué
Klagenfurt 14.31 46.62|1200 Caríntia e Car;1212 Caríntia e Car;1224 Caríntia e Car
Salônica 22.94 40.64|1200 Império de Nic;1212 Império de Nic;1224 Império de Nic
Ioannina 20.85 39.66|1200 Despotado do Épi;1212 Despotado do Épi;1224 Despotado do Épi
Ceuta -5.32 35.89|1200 Ceuta e Tân;1212 Ceuta e Tân;1224 Ceuta e Tân
Tunes 10.17 36.8|1200 Reino Haf;1212 Reino Haf;1224 Reino Haf
Seul 126.98 37.57|1200 Goryeo;1212 Goryeo;1224 Goryeo
Dambadeniya 80.15 7.37|1200 Reino de Dam;1212 Reino de Dam;1224 Reino de Dam
Bagan 94.87 21.17|1200 Reino de Pag;1212 Reino de Pag;1224 Reino de Pag
Innsbruck 11.4 47.27|1200 Tirol (Mei;1212 Tirol (Mei;1224 Tirol (Mei
Fuzhou 119.3 26.08|1200 Dinastia Song;1212 Dinastia Song;1224 Dinastia Song
Warangal 79.6 17.97|1200 Reino Kak;1212 Reino Kak;1224 Reino Kak
Daulatabad 75.21 19.94|1200 Reino Yad;1212 Reino Yad;1224 Reino Yad
Dublin -6.26 53.35|1200 Reino da Ing;1212 Reino da Ing;1224 Reino da Ing
Trenčín 18.04 48.89|1200 Reino da Hun;1212 Reino da Hun;1224 Reino da Hun
Oristano 8.6 39.9|1200 Juizado de Arb;1212 Juizado de Arb;1224 Juizado de Arb
Calais 1.86 50.95|1200 Reino da Fra;1212 Reino da Fra;1224 Reino da Fra
Abbeville 1.83 50.1|1200 Ponthieu;1212 Ponthieu;1224 Ponthieu
Perpignan 2.9 42.7|1200 Reino de Maiorca;1212 Reino de Maiorca;1224 Reino de Maiorca
Mostar 17.81 43.34|1200 Reino da Sér;1212 Reino da Sér;1224 Reino da Sér
Bursa 29.06 40.18|1200 Império Biz;1212 Império Biz;1224 Império Biz
Lausana_Moudon 6.8 46.67|1200 Baronia de Vaud;1212 Baronia de Vaud;1224 Baronia de Vaud
Bruxelas 4.35 50.85|1200 Ducado de Brabante (Jo;1212 Ducado de Brabante (Jo;1224 Ducado de Brabante (Jo
Świdnica 16.49 50.84|1200 Ducado de Świd;1212 Ducado de Świd;1224 Ducado de Świd
Freiburg 7.85 48.0|1200 Condado de Fre;1212 Condado de Fre;1224 Condado de Fre
Zurique 8.65 47.4|1200 Cidade Livre;1212 Cidade Livre;1224 Cidade Livre
Lüneburg 10.41 53.25|1200 Principado de Lün;1212 Principado de Lün;1224 Principado de Lün
Schwerin 11.41 53.63|1200 Condado de Schw;1212 Condado de Schw;1224 Condado de Schw
Arnsberg 8.08 51.4|1200 Condado de Arn;1212 Condado de Arn;1224 Condado de Arn
Bergen 5.33 60.39|1200 Reino da Noruega (Mag;1212 Reino da Noruega (Mag;1224 Reino da Noruega (Mag
Visby 18.3 57.63|1200 Reino da Suécia;1212 Reino da Suécia;1224 Reino da Suécia
Gênova 8.93 44.41|1200 República de Gên;1212 República de Gên;1224 República de Gên
Pavia 9.16 45.19|1200 Pavia;1212 Pavia;1224 Pavia
Forlì 12.04 44.22|1200 Forlì;1212 Forlì;1224 Forlì
Viterbo 12.11 42.42|1200 Viterbo e;1212 Viterbo e;1224 Viterbo e
Volterra 10.86 43.4|1200 Comuna de Vol;1212 Comuna de Vol;1224 Comuna de Vol
Trieste 13.77 45.65|1200 Comuna de Tri;1212 Comuna de Tri;1224 Comuna de Tri
Barcelona 2.17 41.39|1200 Coroa de Ara;1212 Coroa de Ara;1224 Coroa de Ara
Ronda -5.17 36.74|1200 Sultanato Mer;1212 Sultanato Mer;1224 Sultanato Mer
Vidin 22.87 43.99|1200 Império Búl;1212 Império Búl;1224 Império Búl
Belgrado_Kragujevac 20.92 44.01|1200 Império Sér;1212 Império Sér;1224 Império Sér
Vlorë 19.49 40.47|1200 Império Sér;1212 Império Sér;1224 Império Sér
Edirne 26.55 41.68|1200 Império Biz;1212 Império Biz;1224 Império Biz
Bucareste 26.1 44.43|1200 Principado da Val;1212 Principado da Val;1224 Principado da Val
Suceava 26.25 47.65|1200 Moldávia (mar;1212 Moldávia (mar;1224 Moldávia (mar
Chernihiv 31.29 51.5|1200 Chernigov;1212 Chernigov;1224 Chernigov
Briansk 34.36 53.24|1200 Principado de Bri;1212 Principado de Bri;1224 Principado de Bri
Moscou 37.62 55.75|1200 Grão-Principado de Mos;1212 Grão-Principado de Mos;1224 Grão-Principado de Mos
Azov 39.42 47.11|1200 Horda de Ouro;1212 Horda de Ouro;1224 Horda de Ouro
Ancara 32.86 39.93|1200 Sultanato de Ere;1212 Sultanato de Ere;1224 Sultanato de Ere
Sis_Kozan 35.81 37.45|1200 Reino Armênio;1212 Reino Armênio;1224 Reino Armênio
Gorgan 54.43 36.84|1200 Khorasan;1212 Khorasan;1224 Khorasan
Sonargaon_Daca 90.4 23.75|1200 Bengala ori;1212 Bengala ori;1224 Bengala ori
Pandua_Gaur 88.13 24.95|1200 Bengala oci;1212 Bengala oci;1224 Bengala oci
Kanchipuram 79.7 12.83|1200 Tondaim;1212 Tondaim;1224 Tondaim
Thatta 67.92 24.75|1200 Sind (din;1212 Sind (din;1224 Sind (din
Ayutthaya_Suphan 100.12 14.47|1200 Reino de Sup;1212 Reino de Sup;1224 Reino de Sup
Lopburi 100.65 14.8|1200 Reino de Lav;1212 Reino de Lav;1224 Reino de Lav
Pinya_Ava 96.0 21.75|1200 Reino de Pin;1212 Reino de Pin;1224 Reino de Pin
Monywa 95.14 22.11|1200 Reino de Sag;1212 Reino de Sag;1224 Reino de Sag
Lhasa 91.1 29.65|1200 Tibete (Sak;1212 Tibete (Sak;1224 Tibete (Sak
Hamhung 127.54 39.92|1200 Império Yuan;1212 Império Yuan;1224 Império Yuan
Dongola 30.48 19.17|1200 Makúria;1212 Makúria;1224 Makúria
Timbuctu -3.0 16.77|1200 Império do Mali;1212 Império do Mali;1224 Império do Mali
Tenochtitlan -99.13 19.43|1200 *;1212 *;1224 *
Kunming 102.71 25.04|1200 Império Yuan;1212 Império Yuan;1224 Império Yuan
Brest -4.49 48.39|1200 Brest (Ing;1212 Brest (Ing;1224 Brest (Ing
Besançon_Dole 5.49 47.1|1200 Artois e;1212 Artois e;1224 Artois e
Arnhem 5.91 51.98|1200 Ducado de Gueldres;1212 Ducado de Gueldres;1224 Ducado de Gueldres
Jülich 6.36 50.92|1200 Ducado de Jül;1212 Ducado de Jül;1224 Ducado de Jül
Brno 16.61 49.2|1200 Margraviato da Mor;1212 Margraviato da Mor;1224 Margraviato da Mor
Erfurt_Gota 10.71 50.95|1200 Turíngia e;1212 Turíngia e;1224 Turíngia e
Malmö 13.0 55.6|1200 Castelos;1212 Castelos;1224 Castelos
Lochmaben -3.44 55.13|1200 Reino da Ing;1212 Reino da Ing;1224 Reino da Ing
Belluno 12.21 46.14|1200 Terras dos Hab;1212 Terras dos Hab;1224 Terras dos Hab
Pisa 10.4 43.72|1200 República de Pisa;1212 República de Pisa;1224 República de Pisa
Siena 11.33 43.32|1200 República de Siena;1212 República de Siena;1224 República de Siena
Perugia 12.39 43.11|1200 Comuna de Per;1212 Comuna de Per;1224 Comuna de Per
Corte 9.15 42.31|1200 Córsega;1212 Córsega;1224 Córsega
Nice 7.27 43.7|1200 Condado da Prov;1212 Condado da Prov;1224 Condado da Prov
Varna 27.91 43.21|1200 Despotado da Dob;1212 Despotado da Dob;1224 Despotado da Dob
Sófia 23.32 42.7|1200 Czarado da Bul;1212 Czarado da Bul;1224 Czarado da Bul
Prilep 21.55 41.35|1200 Reino de Pri;1212 Reino de Pri;1224 Reino de Pri
Pristina 21.17 42.67|1200 Terras dos Bra;1212 Terras dos Bra;1224 Terras dos Bra
Kruševac 21.33 43.58|1200 Principado da Sérvia (Laz;1212 Principado da Sérvia (Laz;1224 Principado da Sérvia (Laz
Corfu 19.88 39.6|1200 Reino de Nápoles;1212 Reino de Nápoles;1224 Reino de Nápoles
Kayseri 35.48 38.72|1200 Sultanato de Ere;1212 Sultanato de Ere;1224 Sultanato de Ere
Smolensk 32.05 54.78|1200 Principado de Smo;1212 Principado de Smo;1224 Principado de Smo
Nizhny_Novgorod 44.0 56.32|1200 Principado de Niz;1212 Principado de Niz;1224 Principado de Niz
Astracã_Sarai 47.0 47.2|1200 Horda;1212 Horda;1224 Horda
Sabzevar 57.68 36.21|1200 Sarbad;1212 Sarbad;1224 Sarbad
Goa 73.9 15.4|1200 Sultanato Bah;1212 Sultanato Bah;1224 Sultanato Bah
Yoshino 135.86 34.36|1200 Corte do Sul;1212 Corte do Sul;1224 Corte do Sul
Singapura 103.85 1.29|1200 Reino de Sin;1212 Reino de Sin;1224 Reino de Sin
Orléans 1.9 47.9|1200 Reino da Fra;1212 Reino da Fra;1224 Reino da Fra
Haia 4.31 52.08|1200 Holanda, Zelândia e Hainaut (W;1212 Holanda, Zelândia e Hainaut (W;1224 Holanda, Zelândia e Hainaut (W
Harlech -4.11 52.86|1200 Reino da Ing;1212 Reino da Ing;1224 Reino da Ing
Wittenberg 12.65 51.87|1200 Eleitorado da Sax;1212 Eleitorado da Sax;1224 Eleitorado da Sax
Dresden 13.74 51.05|1200 Margraviato de Mei;1212 Margraviato de Mei;1224 Margraviato de Mei
Kaunas 23.9 54.9|1200 Grão-Ducado da Lit;1212 Grão-Ducado da Lit;1224 Grão-Ducado da Lit
Udine 13.24 46.06|1200 Patriarcado de Aqu;1212 Patriarcado de Aqu;1224 Patriarcado de Aqu
Malaca 102.25 2.2|1200 Chefias mal;1212 Chefias mal;1224 Chefias mal
Texcoco -98.88 19.51|1200 Acolhuacan;1212 Acolhuacan;1224 Acolhuacan
Sassari 8.56 40.73|1200 Julgado;1212 Julgado;1224 Julgado
Alghero 8.32 40.56|1200 Coroa de Ara;1212 Coroa de Ara;1224 Coroa de Ara
Reims 4.03 49.25|1200 França (Hen;1212 França (Hen;1224 França (Hen
Le_Mans .2 48.0|1200 França (Hen;1212 França (Hen;1224 França (Hen
Amiens 2.3 49.89|1200 França (Hen;1212 França (Hen;1224 França (Hen
Ingolstadt 11.42 48.76|1200 Ducado da Baviera-Ing;1212 Ducado da Baviera-Ing;1224 Ducado da Baviera-Ing
Ravena 12.2 44.42|1200 Senhorio de Rav;1212 Senhorio de Rav;1224 Senhorio de Rav
Krujë 19.79 41.51|1200 Império Oto;1212 Império Oto;1224 Império Oto
İzmir 27.14 38.42|1200 Beilhique de Ayd;1212 Beilhique de Ayd;1224 Beilhique de Ayd
Cazã 49.1 55.79|1200 Horda de;1212 Horda de;1224 Horda de
Baçorá 47.8 30.48|1200 Jalaíridas;1212 Jalaíridas;1224 Jalaíridas
Cuttack 85.88 20.46|1200 Reino dos Gan;1212 Reino dos Gan;1224 Reino dos Gan
Jaffna 80.02 9.67|1200 Reino de Jaf;1212 Reino de Jaf;1224 Reino de Jaf
Mayapan -89.46 20.63|1200 Liga de May;1212 Liga de May;1224 Liga de May
Cusco -71.97 -13.52|1200 Reino de Cus;1212 Reino de Cus;1224 Reino de Cus
Calcídia 23.6 38.46|1200 República de Ven;1212 República de Ven;1224 República de Ven
Mitilene 26.55 39.1|1200 Senhorio de Les;1212 Senhorio de Les;1224 Senhorio de Les
Sinope 35.08 41.97|1200 Beilhique de Can;1212 Beilhique de Can;1224 Beilhique de Can
Alanya 32.0 36.55|1200 Beilhique de Ala;1212 Beilhique de Ala;1224 Beilhique de Ala
Jajce 17.27 44.34|1200 Reino da Bós;1212 Reino da Bós;1224 Reino da Bós
Caffa 35.38 45.03|1200 Gazária;1212 Gazária;1224 Gazária
Mangup 33.81 44.6|1200 Principado de The;1212 Principado de The;1224 Principado de The
Kilia 29.26 45.45|1200 Principado da Val;1212 Principado da Val;1224 Principado da Val
Yaroslavl 39.89 57.63|1200 Principado de Yar;1212 Principado de Yar;1224 Principado de Yar
Rostov 39.41 57.19|1200 Principado de Ros;1212 Principado de Ros;1224 Principado de Ros
Chojnice 17.56 53.7|1200 Estado da Ord;1212 Estado da Ord;1224 Estado da Ord
Malbork 19.03 54.04|1200 Estado da Ord;1212 Estado da Ord;1224 Estado da Ord
Königsberg 20.51 54.71|1200 Estado da Ord;1212 Estado da Ord;1224 Estado da Ord
Celje 15.27 46.23|1200 Condado de Cil;1212 Condado de Cil;1224 Condado de Cil
Kiel 10.13 54.32|1200 Schleswig;1212 Schleswig;1224 Schleswig
Kirkwall -2.96 58.98|1200 Dinamarca;1212 Dinamarca;1224 Dinamarca
Bayonne -1.47 43.49|1200 Guiena;1212 Guiena;1224 Guiena
Auch .58 43.65|1200 Condado de Arm;1212 Condado de Arm;1224 Condado de Arm
Perpinhã 2.9 42.7|1200 Coroa de Ara;1212 Coroa de Ara;1224 Coroa de Ara
Tânger -5.81 35.77|1200 Sultanato Mer;1212 Sultanato Mer;1224 Sultanato Mer
Cesena 12.24 44.14|1200 Senhorio de Ces;1212 Senhorio de Ces;1224 Senhorio de Ces
Famagusta 33.94 35.12|1200 Famagusta;1212 Famagusta;1224 Famagusta
Junagadh 70.46 21.52|1200 Junagadh;1212 Junagadh;1224 Junagadh
Quy Nhơn 109.0 13.85|1200 Champa;1212 Champa;1224 Champa
Taizz 44.02 13.58|1200 Sultanato Ras;1212 Sultanato Ras;1224 Sultanato Ras
Tombuctu -3.0 16.77|1200 Tuaregues;1212 Tuaregues;1224 Tuaregues
Djenné -4.55 13.9|1200 Reino de Dje;1212 Reino de Dje;1224 Reino de Dje
Tlaxcala -98.24 19.32|1200 Tlax;1212 Tlax;1224 Tlax
Breslávia 17.03 51.11|1200 Reino da Boêmia;1212 Reino da Boêmia;1224 Reino da Boêmia
Nancy 6.18 48.69|1200 Ducado da Lorena;1212 Ducado da Lorena;1224 Ducado da Lorena
Toro -5.39 41.52|1200 Coroa de Castela;1212 Coroa de Castela;1224 Coroa de Castela
Nicósia 33.36 35.17|1200 *Reino de Chipre (Lusignan);1212 *Reino de Chipre (Lusignan);1224 *Reino de Chipre (Lusignan)
Vijaya 109.05 13.9|1200 Champa;1212 Champa;1224 Champa
Taraz 71.4 42.9|1200 Mogulistão;1212 Mogulistão;1224 Mogulistão
Oujda -1.9 34.68|1200 Sultanato Merínida;1212 Sultanato Merínida;1224 Sultanato Merínida
Zaqatala 46.65 41.62|1200 Reino da Geórgia;1212 Reino da Geórgia;1224 Reino da Geórgia
Cherdyn 56.48 60.4|1200 Grande Perm;1212 Grande Perm;1224 Grande Perm
Sudak 34.97 44.85|1200 Gazária (colônias genovesas);1212 Gazária (colônias genovesas);1224 Gazária (colônias genovesas)
Balaklava 33.6 44.52|1200 Gazária (colônias genovesas);1212 Gazária (colônias genovesas);1224 Gazária (colônias genovesas)
Kerch 36.47 45.35|1200 Gazária (colônias genovesas);1212 Gazária (colônias genovesas);1224 Gazária (colônias genovesas)
Merv 62.0 37.66|1200 Sultanato Tim;1212 Sultanato Tim;1224 Sultanato Tim
Veliky_Ustyug 46.3 60.76|1200 Ustyug (Dmitri Shemyaka);1212 Ustyug (Dmitri Shemyaka);1224 Ustyug (Dmitri Shemyaka)
Kandahar 65.71 31.61|1200 Sultanato Timúrida de Herat;1212 Sultanato Timúrida de Herat;1224 Sultanato Timúrida de Herat
Bukhara 64.42 39.77|1200 Samarcanda (timúrida Abdullah);1212 Samarcanda (timúrida Abdullah);1224 Samarcanda (timúrida Abdullah)
Tasquente 69.28 41.31|1200 Samarcanda (timúrida Abdullah);1212 Samarcanda (timúrida Abdullah);1224 Samarcanda (timúrida Abdullah)
Hami 93.51 42.83|1200 Mogulistão;1212 Mogulistão;1224 Mogulistão
Tashkent 69.25 41.3|1200 Samarcanda (timúrida Abdullah);1212 Samarcanda (timúrida Abdullah);1224 Samarcanda (timúrida Abdullah)
Yverdon 6.64 46.78|1200 Ducado de Saboia;1212 Ducado de Saboia;1224 Ducado de Saboia
Venlo 6.17 51.37|1200 Estado Borgonhês (Filipe, o Bom);1212 Estado Borgonhês (Filipe, o Bom);1224 Estado Borgonhês (Filipe, o Bom)
Bautzen 14.42 51.18|1200 Reino da Boêmia;1212 Reino da Boêmia;1224 Reino da Boêmia
Demak 110.64 -6.89|1200 Império Majapahit;1212 Império Majapahit;1224 Império Majapahit
Antuérpia 4.4 51.22|1200 Estado Borgonhês (Filipe, o Bom);1212 Estado Borgonhês (Filipe, o Bom);1224 Estado Borgonhês (Filipe, o Bom)
Cambrai 3.24 50.18|1200 Estado Borgonhês (Filipe, o Bom);1212 Estado Borgonhês (Filipe, o Bom);1224 Estado Borgonhês (Filipe, o Bom)
Breda_NL 4.78 51.59|1200 Estado Borgonhês (Filipe, o Bom);1212 Estado Borgonhês (Filipe, o Bom);1224 Estado Borgonhês (Filipe, o Bom)
Amsterdã 4.9 52.37|1200 Estado Borgonhês (Filipe, o Bom);1212 Estado Borgonhês (Filipe, o Bom);1224 Estado Borgonhês (Filipe, o Bom)
Semarang 110.42 -7.1|1200 Império Majapahit;1212 Império Majapahit;1224 Império Majapahit
Bergen_op_Zoom 4.29 51.49|1200 Estado Borgonhês (Filipe, o Bom);1212 Estado Borgonhês (Filipe, o Bom);1224 Estado Borgonhês (Filipe, o Bom)
Yogyakarta 110.36 -7.8|1200 Império Majapahit;1212 Império Majapahit;1224 Império Majapahit
Bois-le-Duc 5.3 51.69|1200 Estado Borgonhês (Filipe, o Bom);1212 Estado Borgonhês (Filipe, o Bom);1224 Estado Borgonhês (Filipe, o Bom)
Montmédy 5.37 49.52|1200 Estado Borgonhês (Filipe, o Bom);1212 Estado Borgonhês (Filipe, o Bom);1224 Estado Borgonhês (Filipe, o Bom)
Ypres 2.88 50.85|1200 Estado Borgonhês (Filipe, o Bom);1212 Estado Borgonhês (Filipe, o Bom);1224 Estado Borgonhês (Filipe, o Bom)
Odawara 139.15 35.26|1200 *Japão (xogunato Ashikaga);1212 *Japão (xogunato Ashikaga);1224 *Japão (xogunato Ashikaga)
Van 43.38 38.5|1200 Qara Qoyunlu (Ovelha Negra);1212 Qara Qoyunlu (Ovelha Negra);1224 Qara Qoyunlu (Ovelha Negra)
Mashhad 59.6 36.3|1200 Sultanato Tim;1212 Sultanato Tim;1224 Sultanato Tim
Erevan 44.51 40.18|1200 Qara Qoyunlu (Ovelha Negra);1212 Qara Qoyunlu (Ovelha Negra);1224 Qara Qoyunlu (Ovelha Negra)
Cabul 69.17 34.53|1200 Sultanato Timúrida de Herat;1212 Sultanato Timúrida de Herat;1224 Sultanato Timúrida de Herat
Balkh 66.9 36.76|1200 Sultanato Tim;1212 Sultanato Tim;1224 Sultanato Tim
Samarkand 66.96 39.65|1200 Samarcanda;1212 Samarcanda;1224 Samarcanda
Andijan 72.34 40.78|1200 Samarcanda (timúrida Abdullah);1212 Samarcanda (timúrida Abdullah);1224 Samarcanda (timúrida Abdullah)
Áden 45.03 12.79|1200 Sultanato Rassúlida do Iêmen;1212 Sultanato Rassúlida do Iêmen;1224 Sultanato Rassúlida do Iêmen
Zabid 43.32 14.2|1200 Sultanato Rassúlida do Iêmen;1212 Sultanato Rassúlida do Iêmen;1224 Sultanato Rassúlida do Iêmen
Aden 45.03 12.79|1200 Sultanato Rassúlida do Iêmen;1212 Sultanato Rassúlida do Iêmen;1224 Sultanato Rassúlida do Iêmen
Moca 43.25 13.32|1200 Sultanato Rassúlida do Iêmen;1212 Sultanato Rassúlida do Iêmen;1224 Sultanato Rassúlida do Iêmen
Kirkuk 44.39 35.47|1200 Qara Qoyunlu (Ovelha Negra);1212 Qara Qoyunlu (Ovelha Negra);1224 Qara Qoyunlu (Ovelha Negra)
Erivã 44.51 40.18|1200 Qara Qoyunlu (Ovelha Negra);1212 Qara Qoyunlu (Ovelha Negra);1224 Qara Qoyunlu (Ovelha Negra)
Kapan 46.41 39.2|1200 Qara Qoyunlu (Ovelha Negra);1212 Qara Qoyunlu (Ovelha Negra);1224 Qara Qoyunlu (Ovelha Negra)
Tóquio 139.69 35.69|1200 *Japão (xogunato Ashikaga);1212 *Japão (xogunato Ashikaga);1224 *Japão (xogunato Ashikaga)
Ardabil 48.29 38.25|1200 Qara Qoyunlu (Ovelha Negra);1212 Qara Qoyunlu (Ovelha Negra);1224 Qara Qoyunlu (Ovelha Negra)
Klaipėda 21.13 55.71|1200 Estado da Ordem Teutônica;1212 Estado da Ordem Teutônica;1224 Estado da Ordem Teutônica
Teerã 51.40 35.69|1200 Pérsia central (timúrida Muhammad);1212 Pérsia central (timúrida Muhammad);1224 Pérsia central (timúrida Muhammad)
Hetauda 85.03 27.43|1200 Chefias do Terai central (Nepal);1212 Chefias do Terai central (Nepal);1224 Chefias do Terai central (Nepal)
Saluzzo 7.49 44.65|1200 Marquesado de Sal;1212 Marquesado de Sal;1224 Marquesado de Sal
Shaki 47.17 41.2|1200 Shaki (senhores locais);1212 Shaki (senhores locais);1224 Shaki (senhores locais)
Arzila -6.03 35.46|1200 Sultanato Merínida;1212 Sultanato Merínida;1224 Sultanato Merínida
Gifu 136.76 35.42|1200 *Japão (xogunato Ashikaga);1212 *Japão (xogunato Ashikaga);1224 *Japão (xogunato Ashikaga)
Bharatpur 77.49 27.22|1200 Sultanato de Délhi (dinastia Sayyid);1212 Sultanato de Délhi (dinastia Sayyid);1224 Sultanato de Délhi (dinastia Sayyid)
Delhi 77.21 28.65|1200 Sultanato de Délhi (dinastia Sayyid);1212 Sultanato de Délhi (dinastia Sayyid);1224 Sultanato de Délhi (dinastia Sayyid)
Agra 78.02 27.18|1200 Sultanato de Délhi (dinastia Sayyid);1212 Sultanato de Délhi (dinastia Sayyid);1224 Sultanato de Délhi (dinastia Sayyid)
Bareilly 79.42 28.36|1200 Sultanato de Délhi (dinastia Sayyid);1212 Sultanato de Délhi (dinastia Sayyid);1224 Sultanato de Délhi (dinastia Sayyid)
Rampur 79.03 28.81|1200 Sultanato de Délhi (dinastia Sayyid);1212 Sultanato de Délhi (dinastia Sayyid);1224 Sultanato de Délhi (dinastia Sayyid)
Patiala 76.39 30.34|1200 Punjab (Bahlul Lodi);1212 Punjab (Bahlul Lodi);1224 Punjab (Bahlul Lodi)
Surabaya 112.74 -7.26|1200 Império Majapahit;1212 Império Majapahit;1224 Império Majapahit
Pilsen 13.38 49.75|1200 Reino da Boêmia;1212 Reino da Boêmia;1224 Reino da Boêmia
Salé -6.8 34.04|1200 Sultanato Merínida;1212 Sultanato Merínida;1224 Sultanato Merínida
Tétouan -5.4 35.55|1200 Sultanato Merínida;1212 Sultanato Merínida;1224 Sultanato Merínida
Rabat -6.83 34.0|1200 Sultanato Merínida;1212 Sultanato Merínida;1224 Sultanato Merínida
Mehdia -6.65 34.26|1200 Sultanato Merínida;1212 Sultanato Merínida;1224 Sultanato Merínida
Malang 112.63 -7.98|1200 Império Majapahit;1212 Império Majapahit;1224 Império Majapahit
Surabaia 112.7 -7.3|1200 Império Majapahit;1212 Império Majapahit;1224 Império Majapahit
Kulmbach 11.45 50.11|1200 Margraviato de Brandemburgo-Kulm;1212 Margraviato de Brandemburgo-Kulm;1224 Margraviato de Brandemburgo-Kulm
Kyoto 135.77 35.01|1200 *Japão (xogunato Ashikaga);1212 *Japão (xogunato Ashikaga);1224 *Japão (xogunato Ashikaga)
Yamaguchi 131.47 34.18|1200 *Japão (xogunato Ashikaga);1212 *Japão (xogunato Ashikaga);1224 *Japão (xogunato Ashikaga)
Nagoya 136.9 35.18|1200 *Japão (xogunato Ashikaga);1212 *Japão (xogunato Ashikaga);1224 *Japão (xogunato Ashikaga)
Fukui 136.22 36.06|1200 *Japão (xogunato Ashikaga);1212 *Japão (xogunato Ashikaga);1224 *Japão (xogunato Ashikaga)
Shizuoka 138.38 34.98|1200 *Japão (xogunato Ashikaga);1212 *Japão (xogunato Ashikaga);1224 *Japão (xogunato Ashikaga)
Matsue 133.05 35.47|1200 *Japão (xogunato Ashikaga);1212 *Japão (xogunato Ashikaga);1224 *Japão (xogunato Ashikaga)
Moers 6.63 51.45|1200 Condado de Moers;1212 Condado de Moers;1224 Condado de Moers
Bayreuth 11.58 49.95|1200 Margraviato de Brandemburgo-Kulmbach;1212 Margraviato de Brandemburgo-Kulmbach;1224 Margraviato de Brandemburgo-Kulmbach
Elbląg 19.4 54.15|1200 Estado da Ordem Teutônica;1212 Estado da Ordem Teutônica;1224 Estado da Ordem Teutônica
Tobolsk 68.25 58.2|1200 Canato de Tiumen (Abu'l-Khayr);1212 Canato de Tiumen (Abu'l-Khayr);1224 Canato de Tiumen (Abu'l-Khayr)
Kagoshima 130.56 31.6|1200 *Japão (xogunato Ashikaga);1212 *Japão (xogunato Ashikaga);1224 *Japão (xogunato Ashikaga)
Emden 7.21 53.37|1200 Frísia Oriental (casa Cirksena);1212 Frísia Oriental (casa Cirksena);1224 Frísia Oriental (casa Cirksena)
Inverness -4.25 57.47|1200 Senhorio das Ilhas (MacDonald);1212 Senhorio das Ilhas (MacDonald);1224 Senhorio das Ilhas (MacDonald)
Nha_Trang 109.17 12.25|1200 Champa;1212 Champa;1224 Champa
Chittagong 91.83 22.35|1200 Sultanato de Bengala (dinastia Ilyas Sha;1212 Sultanato de Bengala (dinastia Ilyas Sha;1224 Sultanato de Bengala (dinastia Ilyas Sha
Podgorica 19.26 42.44|1200 Despotado da Sérvia;1212 Despotado da Sérvia;1224 Despotado da Sérvia
Turku 22.27 60.45|1200 Reino da Suécia (Carlos Knutsson);1212 Reino da Suécia (Carlos Knutsson);1224 Reino da Suécia (Carlos Knutsson)
Helsinque 24.94 60.17|1200 Reino da Suécia (Carlos Knutsson);1212 Reino da Suécia (Carlos Knutsson);1224 Reino da Suécia (Carlos Knutsson)
Savonlinna 28.88 61.87|1200 Reino da Suécia (Carlos Knutsson);1212 Reino da Suécia (Carlos Knutsson);1224 Reino da Suécia (Carlos Knutsson)
Kragujevac 20.92 44.02|1200 Despotado da Sérvia;1212 Despotado da Sérvia;1224 Despotado da Sérvia
Petropavl 69.15 54.0|1200 Canato Uzbeque (Abu'l-Khayr);1212 Canato Uzbeque (Abu'l-Khayr);1224 Canato Uzbeque (Abu'l-Khayr)
Aktobe 57.2 50.28|1200 Canato Uzbeque (Abu'l-Khayr);1212 Canato Uzbeque (Abu'l-Khayr);1224 Canato Uzbeque (Abu'l-Khayr)
Kyzylorda 65.5 44.85|1200 Canato Uzbeque (Abu'l-Khayr);1212 Canato Uzbeque (Abu'l-Khayr);1224 Canato Uzbeque (Abu'l-Khayr)
Baikonur 63.38 45.98|1200 Canato Uzbeque (Abu'l-Khayr);1212 Canato Uzbeque (Abu'l-Khayr);1224 Canato Uzbeque (Abu'l-Khayr)
Istambul 28.98 41.01|1200 Império Bizantino;1212 Império Bizantino;1224 Império Bizantino
Kutaisi 42.7 42.25|1200 Reino da Geórgia;1212 Reino da Geórgia;1224 Reino da Geórgia
Jolo 121.0 6.05|1200 *Reinos e sultanatos locais;1212 *Reinos e sultanatos locais;1224 *Reinos e sultanatos locais
Vyatka 49.66 58.6|1200 Terra de Vya;1212 Terra de Vya;1224 Terra de Vya
Pskov 28.33 57.82|1200 República de Psk;1212 República de Psk;1224 República de Psk
Akkerman 30.35 46.2|1200 Principado da Mol;1212 Principado da Mol;1224 Principado da Mol
Lienz 12.77 46.83|1200 Condado de Gor;1212 Condado de Gor;1224 Condado de Gor
Buda 19.04 47.5|1200 Reino da Hun;1212 Reino da Hun;1224 Reino da Hun
Stuttgart 9.18 48.78|1200 Condado de Wür;1212 Condado de Wür;1224 Condado de Wür
Islay -6.2 55.75|1200 Senhorio das;1212 Senhorio das;1224 Senhorio das
Aix 5.45 43.53|1200 Condado da Pro;1212 Condado da Pro;1224 Condado da Pro
Saragoça -0.88 41.65|1200 Coroa de Ara;1212 Coroa de Ara;1224 Coroa de Ara
Málaga -4.42 36.72|1200 Emirado de Gra;1212 Emirado de Gra;1224 Emirado de Gra
Las Palmas -15.45 28.1|1200 Canárias (gua;1212 Canárias (gua;1224 Canárias (gua
Tenerife -16.55 28.35|1200 Canárias (gua;1212 Canárias (gua;1224 Canárias (gua
Cremona 10.02 45.13|1200 Ducado de Milão (Sfo;1212 Ducado de Milão (Sfo;1224 Ducado de Milão (Sfo
Rovigo 11.79 45.07|1200 Ducado de;1212 Ducado de;1224 Ducado de
Rimini 12.57 44.06|1200 Senhorio de Rim;1212 Senhorio de Rim;1224 Senhorio de Rim
Otranto 18.49 40.15|1200 Reino de Náp;1212 Reino de Náp;1224 Reino de Náp
Lepanto 21.83 38.39|1200 República de Ven;1212 República de Ven;1224 República de Ven
Modon 21.7 36.85|1200 República de Ven;1212 República de Ven;1224 República de Ven
Cefalônia 20.55 38.2|1200 Condado Pal;1212 Condado Pal;1224 Condado Pal
Shkodër 19.51 42.07|1200 República de Ven;1212 República de Ven;1224 República de Ven
Cetinje 18.92 42.39|1200 Principado da Zet;1212 Principado da Zet;1224 Principado da Zet
Jaunpur 82.68 25.75|1200 Sultanato de Jau;1212 Sultanato de Jau;1224 Sultanato de Jau
Bidar 77.52 17.91|1200 Sultanato Bah;1212 Sultanato Bah;1224 Sultanato Bah
Champaner 73.53 22.48|1200 Reino de Cham;1212 Reino de Cham;1224 Reino de Cham
Catmandu 85.32 27.71|1200 Reino Mal;1212 Reino Mal;1224 Reino Mal
Songhai 0.04 16.27|1200 Império Son;1212 Império Son;1224 Império Son
Tenochtitlán -99.13 19.43|1200 Império Ast;1212 Império Ast;1224 Império Ast
Bishkek 74.6 42.87|1200 Mogulistão;1212 Mogulistão;1224 Mogulistão
Yining 81.3 43.9|1200 Mogulistão;1212 Mogulistão;1224 Mogulistão
Derbent 48.29 42.06|1200 Xirvan;1212 Xirvan;1224 Xirvan
Leeuwarden 5.8 53.2|1200 Frísia (com;1212 Frísia (com;1224 Frísia (com
Cetinje 18.92 42.39|1200 Principado da Zeta;1212 Principado da Zeta;1224 Principado da Zeta
Samarinda 117.1 -0.5|1200 Reino de Kutai;1212 Reino de Kutai;1224 Reino de Kutai
Vladikavkaz 44.68 43.02|1200 Ossétia;1212 Ossétia;1224 Ossétia
Makhachkala 47.4 42.98|1200 Chechênia e Dag;1212 Chechênia e Dag;1224 Chechênia e Dag
Chania 24.02 35.5|1200 República de Veneza;1212 República de Veneza;1224 República de Veneza
Heraklion 25.14 35.33|1200 República de Veneza;1212 República de Veneza;1224 República de Veneza
Marib 45.32 15.46|1200 Tribos árabes;1212 Tribos árabes;1224 Tribos árabes
Voznesensk 31.33 47.57|1200 Campos Selvagens;1212 Campos Selvagens;1224 Campos Selvagens
Artvin 41.82 41.18|1200 Atabegado de Samtskhe;1212 Atabegado de Samtskhe;1224 Atabegado de Samtskhe
Batumi 41.68 41.62|1200 Principado da Gúria;1212 Principado da Gúria;1224 Principado da Gúria
Perm 56.25 58.0|1200 Bashkíria;1212 Bashkíria;1224 Bashkíria
Taghaza -5.0 23.6|1200 Tribos mouras;1212 Tribos mouras;1224 Tribos mouras
Finale 8.34 44.17|1200 Marquesado de Finale;1212 Marquesado de Finale;1224 Marquesado de Finale
Stavropol 42.0 45.05|1200 Grande Horda;1212 Grande Horda;1224 Grande Horda
Bela 66.3 26.23|1200 Chefias brahuis;1212 Chefias brahuis;1224 Chefias brahuis
Messina 15.55 38.19|1200 Coroa de Ara;1212 Coroa de Ara;1224 Coroa de Ara
Trapani 12.55 38.0|1200 Coroa de Ara;1212 Coroa de Ara;1224 Coroa de Ara
Bakhchisarai 33.86 44.75|1200 Canato da Cri;1212 Canato da Cri;1224 Canato da Cri
Budva 18.86 42.3|1200 República de Ven;1212 República de Ven;1224 República de Ven
Pau -0.37 43.3|1200 Béarn;1212 Béarn;1224 Béarn
Saint-Jean-Pied-de-Port -1.24 43.16|1200 Reino de Navarra;1212 Reino de Navarra;1224 Reino de Navarra
Brindisi 17.94 40.63|1200 Reino de Nápoles (dinastia de Aragão);1212 Reino de Nápoles (dinastia de Aragão);1224 Reino de Nápoles (dinastia de Aragão)
Patna 85.14 25.59|1200 Sultanato de Jaunpur (Sharqi);1212 Sultanato de Jaunpur (Sharqi);1224 Sultanato de Jaunpur (Sharqi)
Guwahati 91.74 26.14|1200 Reino de Kamata (Khen);1212 Reino de Kamata (Khen);1224 Reino de Kamata (Khen)
Mortara 8.74 45.25|1200 Ducado de Milão (Sforza);1212 Ducado de Milão (Sforza);1224 Ducado de Milão (Sforza)
Alessandria 8.61 44.91|1200 Ducado de Milão (Sforza);1212 Ducado de Milão (Sforza);1224 Ducado de Milão (Sforza)
Novara 8.62 45.45|1200 Ducado de Milão (Sforza);1212 Ducado de Milão (Sforza);1224 Ducado de Milão (Sforza)
Vigevano 8.86 45.32|1200 Ducado de Milão (Sforza);1212 Ducado de Milão (Sforza);1224 Ducado de Milão (Sforza)
Cooch_Behar 89.45 26.32|1200 Reino de Kamata (Khen);1212 Reino de Kamata (Khen);1224 Reino de Kamata (Khen)
Sondrio 9.87 46.17|1200 Ducado de Milão (Sforza);1212 Ducado de Milão (Sforza);1224 Ducado de Milão (Sforza)
Hyderabad 78.47 17.38|1200 Sultanato Bahmânida;1212 Sultanato Bahmânida;1224 Sultanato Bahmânida
Hyderabad_Decão 78.47 17.38|1200 Sultanato Bahmânida;1212 Sultanato Bahmânida;1224 Sultanato Bahmânida
Bari 16.87 41.1|1200 Reino de Nápoles (dinastia de Aragão);1212 Reino de Nápoles (dinastia de Aragão);1224 Reino de Nápoles (dinastia de Aragão)
La_Valletta 14.43 35.89|1200 Coroa de Aragão;1212 Coroa de Aragão;1224 Coroa de Aragão
Weimar 11.33 50.98|1200 Landgraviato da Turíngia (Guilherme III);1212 Landgraviato da Turíngia (Guilherme III);1224 Landgraviato da Turíngia (Guilherme III)
Dhaka_Gaur 88.14 25.0|1200 Sultanato de Bengala (dinastia Ilyas Sha;1212 Sultanato de Bengala (dinastia Ilyas Sha;1224 Sultanato de Bengala (dinastia Ilyas Sha
Daca 90.41 23.81|1200 Sultanato de Bengala (dinastia Ilyas Sha;1212 Sultanato de Bengala (dinastia Ilyas Sha;1224 Sultanato de Bengala (dinastia Ilyas Sha
Hooghly 88.39 22.9|1200 Sultanato de Bengala (dinastia Ilyas Sha;1212 Sultanato de Bengala (dinastia Ilyas Sha;1224 Sultanato de Bengala (dinastia Ilyas Sha
Prome 95.22 18.82|1200 Reino de Ava;1212 Reino de Ava;1224 Reino de Ava
Murshidabad 88.27 24.18|1200 Sultanato de Bengala (dinastia Ilyas Sha;1212 Sultanato de Bengala (dinastia Ilyas Sha;1224 Sultanato de Bengala (dinastia Ilyas Sha
Midnapore 87.32 22.42|1200 Sultanato de Bengala (dinastia Ilyas Sha;1212 Sultanato de Bengala (dinastia Ilyas Sha;1224 Sultanato de Bengala (dinastia Ilyas Sha
Altenburg 12.43 50.99|1200 Landgraviato da Turíngia (Guilherme III);1212 Landgraviato da Turíngia (Guilherme III);1224 Landgraviato da Turíngia (Guilherme III)
Gota 10.7 50.95|1200 Landgraviato da Turíngia (Guilherme III);1212 Landgraviato da Turíngia (Guilherme III);1224 Landgraviato da Turíngia (Guilherme III)
Farrukhabad 79.58 27.40|1200 Sultanato de Jaunpur (Sharqi);1212 Sultanato de Jaunpur (Sharqi);1224 Sultanato de Jaunpur (Sharqi)
Lucknow 80.95 26.85|1200 Sultanato de Jaunpur (Sharqi);1212 Sultanato de Jaunpur (Sharqi);1224 Sultanato de Jaunpur (Sharqi)
Benares 82.97 25.32|1200 Sultanato de Jaunpur (Sharqi);1212 Sultanato de Jaunpur (Sharqi);1224 Sultanato de Jaunpur (Sharqi)
Varanasi 83.0 25.32|1200 Sultanato de Jaunpur (Sharqi);1212 Sultanato de Jaunpur (Sharqi);1224 Sultanato de Jaunpur (Sharqi)
Dorogobuzh 33.3 54.91|1200 Grão-Ducado da Lituânia;1212 Grão-Ducado da Lituânia;1224 Grão-Ducado da Lituânia
Starodub 32.77 52.59|1200 Grão-Ducado da Lituânia;1212 Grão-Ducado da Lituânia;1224 Grão-Ducado da Lituânia
Baturyn 32.88 51.34|1200 Grão-Ducado da Lituânia;1212 Grão-Ducado da Lituânia;1224 Grão-Ducado da Lituânia
Hlukhiv 33.91 51.68|1200 Grão-Ducado da Lituânia;1212 Grão-Ducado da Lituânia;1224 Grão-Ducado da Lituânia
São_Petersburgo 30.35 59.93|1200 República de Novgorod;1212 República de Novgorod;1224 República de Novgorod
Merano 11.16 46.67|1200 Tirol e Áustria Anterior (Sigismundo);1212 Tirol e Áustria Anterior (Sigismundo);1224 Tirol e Áustria Anterior (Sigismundo)
Ahmadnagar 74.74 19.1|1200 Sultanato Bahmânida;1212 Sultanato Bahmânida;1224 Sultanato Bahmânida
Kuwait 47.98 29.37|1200 Costa do Cuaite (tribos árabes);1212 Costa do Cuaite (tribos árabes);1224 Costa do Cuaite (tribos árabes)
Port_of_Spain -61.51 10.65|1200 Povos indígenas;1212 Povos indígenas;1224 Povos indígenas
Cirebon 108.56 -6.71|1200 Reino da Sunda (Pajajaran);1212 Reino da Sunda (Pajajaran);1224 Reino da Sunda (Pajajaran)
Port-de-Paix -72.83 19.92|1200 Hispaniola (cacicados taínos);1212 Hispaniola (cacicados taínos);1224 Hispaniola (cacicados taínos)
Cap-Haïtien -72.2 19.76|1200 Hispaniola (cacicados taínos);1212 Hispaniola (cacicados taínos);1224 Hispaniola (cacicados taínos)
Porto_Príncipe -72.34 18.54|1200 Hispaniola (cacicados taínos);1212 Hispaniola (cacicados taínos);1224 Hispaniola (cacicados taínos)
Pune 73.86 18.52|1200 Sultanato Bahmânida;1212 Sultanato Bahmânida;1224 Sultanato Bahmânida
Nashik 73.79 20.0|1200 Sultanato Bahmânida;1212 Sultanato Bahmânida;1224 Sultanato Bahmânida
Raigad 73.44 18.23|1200 Sultanato Bahmânida;1212 Sultanato Bahmânida;1224 Sultanato Bahmânida
Porto_Longone 10.4 42.77|1200 Coroa de Aragão;1212 Coroa de Aragão;1224 Coroa de Aragão
Golmud 94.9 36.4|1200 Kokonor (tibetanos e mongóis locais);1212 Kokonor (tibetanos e mongóis locais);1224 Kokonor (tibetanos e mongóis locais)
Lefkada 20.7 38.75|1200 Condado Palatino de Cefalônia e Zacinto ;1212 Condado Palatino de Cefalônia e Zacinto ;1224 Condado Palatino de Cefalônia e Zacinto 
Urga 106.9 47.92|1200 Yuan do Norte (mongóis do norte);1212 Yuan do Norte (mongóis do norte);1224 Yuan do Norte (mongóis do norte)
Madri -3.7 40.42|1200 Coroa de Castela;1212 Coroa de Castela;1224 Coroa de Castela
Lêucade 20.7 38.83|1200 Condado Palatino de Cefalônia e Zacinto ;1212 Condado Palatino de Cefalônia e Zacinto ;1224 Condado Palatino de Cefalônia e Zacinto 
Mahón 4.26 39.88|1200 Coroa de Aragão;1212 Coroa de Aragão;1224 Coroa de Aragão
Orbetello 11.21 42.46|1200 Coroa de Aragão;1212 Coroa de Aragão;1224 Coroa de Aragão
Imotski 17.21 43.45|1200 Reino da Hungria;1212 Reino da Hungria;1224 Reino da Hungria
San_Sebastián -1.98 43.32|1200 Coroa de Castela;1212 Coroa de Castela;1224 Coroa de Castela
Sambalpur 83.97 21.47|1200 Reino de Patna (chauhans);1212 Reino de Patna (chauhans);1224 Reino de Patna (chauhans)
Balangir 83.49 20.72|1200 Reino de Patna (chauhans);1212 Reino de Patna (chauhans);1224 Reino de Patna (chauhans)
Nsawam -0.35 5.81|1200 Acãs de Akwamu (chefias);1212 Acãs de Akwamu (chefias);1224 Acãs de Akwamu (chefias)
Nagpur 79.09 21.15|1200 Chefias gonds de Deogarh;1212 Chefias gonds de Deogarh;1224 Chefias gonds de Deogarh
Katmandu 85.32 27.71|1200 Reino Malla (Yaksha Malla);1212 Reino Malla (Yaksha Malla);1224 Reino Malla (Yaksha Malla)
Kherson 32.61 46.64|1200 Campos Selvagens (estepe);1212 Campos Selvagens (estepe);1224 Campos Selvagens (estepe)
Santo_Domingo -69.9 18.48|1200 Hispaniola (cacicados taínos);1212 Hispaniola (cacicados taínos);1224 Hispaniola (cacicados taínos)
Varsóvia 21.01 52.23|1200 Ducado da Mas;1212 Ducado da Mas;1224 Ducado da Mas
Durazzo 19.46 41.33|1200 República de Ven;1212 República de Ven;1224 República de Ven
Faenza 11.88 44.29|1200 Faenza;1212 Faenza;1224 Faenza
Módena 10.93 44.65|1200 Ducado de;1212 Ducado de;1224 Ducado de
Pamplona -1.64 42.81|1200 Reino de Nav;1212 Reino de Nav;1224 Reino de Nav
Tournai 3.39 50.61|1200 Reino da França;1212 Reino da França;1224 Reino da França
Groninga 6.57 53.22|1200 Groninga e;1212 Groninga e;1224 Groninga e
Utrecht 5.12 52.09|1200 Principado-Bispado de Utr;1212 Principado-Bispado de Utr;1224 Principado-Bispado de Utr
Basileia 7.59 47.55|1200 Cidade Livre;1212 Cidade Livre;1224 Cidade Livre
Lugano 8.95 46.01|1200 Ducado de Milão;1212 Ducado de Milão;1224 Ducado de Milão
Kufstein 12.17 47.58|1200 Ducado da Baviera-Lan;1212 Ducado da Baviera-Lan;1224 Ducado da Baviera-Lan
Cleves 6.14 51.79|1200 Ducado de Cle;1212 Ducado de Cle;1224 Ducado de Cle
Düsseldorf 6.78 51.23|1200 Ducados de Jülich e;1212 Ducados de Jülich e;1224 Ducados de Jülich e
Marrakech -7.99 31.63|1200 Emirado de Mar;1212 Emirado de Mar;1224 Emirado de Mar
Orã -0.64 35.7|1200 Reino Zia;1212 Reino Zia;1224 Reino Zia
Constantina 6.61 36.36|1200 Reino Haf;1212 Reino Haf;1224 Reino Haf
Meca 39.83 21.42|1200 Xerifado de Meca (vas;1212 Xerifado de Meca (vas;1224 Xerifado de Meca (vas
Maraş 36.93 37.58|1200 Beilhique de Dul;1212 Beilhique de Dul;1224 Beilhique de Dul
Adana 35.32 37.0|1200 Beilhique de Ram;1212 Beilhique de Ram;1224 Beilhique de Ram
Diyarbakır 40.24 37.91|1200 Confederação Aq;1212 Confederação Aq;1224 Confederação Aq
Astracã 48.03 46.35|1200 Grande Horda;1212 Grande Horda;1224 Grande Horda
Chanderi 78.14 24.71|1200 Sultanato de Mal;1212 Sultanato de Mal;1224 Sultanato de Mal
Mandu 75.4 22.36|1200 Sultanato de Mal;1212 Sultanato de Mal;1224 Sultanato de Mal
Golconda 78.4 17.38|1200 Sultanato Bah;1212 Sultanato Bah;1224 Sultanato Bah
Sadiya 95.67 27.83|1200 Reino Chu;1212 Reino Chu;1224 Reino Chu
Kalutara 79.96 6.58|1200 Reino de Kotte;1212 Reino de Kotte;1224 Reino de Kotte
Ratnapura 80.4 6.68|1200 Reino de Kotte;1212 Reino de Kotte;1224 Reino de Kotte
Toungoo 96.43 18.94|1200 Reino de Ava;1212 Reino de Ava;1224 Reino de Ava
Pegu 96.48 17.34|1200 Reino de Han;1212 Reino de Han;1224 Reino de Han
Johor Bahru 103.74 1.5|1200 Sultanato de Mal;1212 Sultanato de Mal;1224 Sultanato de Mal
Pasai 97.15 5.1|1200 Reinos do nor;1212 Reinos do nor;1224 Reinos do nor
Muscat 58.55 23.55|1200 Reino de Orm;1212 Reino de Orm;1224 Reino de Orm
Manama 50.55 26.15|1200 Bahrein (Sul;1212 Bahrein (Sul;1224 Bahrein (Sul
Saná 44.2 15.35|1200 Imamato;1212 Imamato;1224 Imamato
Soba 32.68 15.52|1200 Reino de Aló;1212 Reino de Aló;1224 Reino de Aló
Tzintzuntzan -101.58 19.63|1200 Reino Pur;1212 Reino Pur;1224 Reino Pur
Mérida (T'hó) -89.62 20.97|1200 Chakán;1212 Chakán;1224 Chakán
Chichén -88.57 20.68|1200 Cupul;1212 Cupul;1224 Cupul
Chetumal -88.3 18.5|1200 Chetumal;1212 Chetumal;1224 Chetumal
Quito -78.51 -0.22|1200 Império Inca;1212 Império Inca;1224 Império Inca
Lima -77.03 -12.05|1200 Império Inca;1212 Império Inca;1224 Império Inca
Camerino 13.07 43.14|1200 Senhorio de Camerino;1212 Senhorio de Camerino;1224 Senhorio de Camerino
Raigama 80.1 6.7|1200 Reino de Kotte;1212 Reino de Kotte;1224 Reino de Kotte
Cidade_do_México -99.13 19.43|1200 Império Asteca;1212 Império Asteca;1224 Império Asteca
Guatemala -90.73 14.56|1200 América Central (estados maias e outros ;1212 América Central (estados maias e outros ;1224 América Central (estados maias e outros 
Santa_Marta -74.2 11.23|1200 Kogui/Kaggabba;1212 Kogui/Kaggabba;1224 Kogui/Kaggabba
Panamá -79.52 8.98|1200 Povos indígenas;1212 Povos indígenas;1224 Povos indígenas
Taungu 96.43 18.94|1200 Reino de Ava;1212 Reino de Ava;1224 Reino de Ava
Agadir -9.55 30.42|1200 Chefias do Sus;1212 Chefias do Sus;1224 Chefias do Sus
Sana 44.21 15.35|1200 Imamato zaidita do Iêmen;1212 Imamato zaidita do Iêmen;1224 Imamato zaidita do Iêmen
Providência -81.37 13.35|1200 Muíscas e outros povos indígenas;1212 Muíscas e outros povos indígenas;1224 Muíscas e outros povos indígenas
Siak 102.05 0.8|1200 Sultanato de Malaca;1212 Sultanato de Malaca;1224 Sultanato de Malaca
Orenburg 55.1 51.77|1200 Grande Horda Nogai;1212 Grande Horda Nogai;1224 Grande Horda Nogai
Kuala_Selangor 101.28 3.33|1200 Sultanato de Malaca;1212 Sultanato de Malaca;1224 Sultanato de Malaca
Roatán -86.53 16.33|1200 América Central (estados maias e outros ;1212 América Central (estados maias e outros ;1224 América Central (estados maias e outros 
Bejaia 5.07 36.75|1200 Reino Haféssida de Túnis;1212 Reino Haféssida de Túnis;1224 Reino Haféssida de Túnis
Galle 80.22 6.06|1200 Reino de Kotte;1212 Reino de Kotte;1224 Reino de Kotte
Hyderabad-Sind 68.37 25.39|1200 Sind (dinastia Samma);1212 Sind (dinastia Samma);1224 Sind (dinastia Samma)
Ormuz 56.46 27.09|1200 Reino de Ormuz;1212 Reino de Ormuz;1224 Reino de Ormuz
Mossuril 40.6 -14.95|1200 Povos bantos;1212 Povos bantos;1224 Povos bantos
Marraquexe_45 -7.99 31.63|1200 Emirado de Marraquexe (Hintata);1212 Emirado de Marraquexe (Hintata);1224 Emirado de Marraquexe (Hintata)
Sulzbach 11.75 49.5|1200 Ducado da Baviera-Landshut;1212 Ducado da Baviera-Landshut;1224 Ducado da Baviera-Landshut
Elista 44.27 46.31|1200 Grande Horda;1212 Grande Horda;1224 Grande Horda
Mascate 58.55 23.6|1200 Reino de Ormuz;1212 Reino de Ormuz;1224 Reino de Ormuz
Kingston_Jamaica -76.8 18.02|1200 Jamaica (taínos);1212 Jamaica (taínos);1224 Jamaica (taínos)
Skradin 15.93 43.82|1200 Reino da Hungria;1212 Reino da Hungria;1224 Reino da Hungria
Neuburg 11.18 48.73|1200 Ducado da Baviera-Landshut;1212 Ducado da Baviera-Landshut;1224 Ducado da Baviera-Landshut
Cochim 76.26 9.95|1200 Reino de Cochim;1212 Reino de Cochim;1224 Reino de Cochim
Quilon 76.6 8.9|1200 Principados do centro do Kerala (Kayamku;1212 Principados do centro do Kerala (Kayamku;1224 Principados do centro do Kerala (Kayamku
Pungo_Andongo 15.58 -9.67|1200 Povos bantos;1212 Povos bantos;1224 Povos bantos
São_Tomé_de_Meliapor 80.25 13.02|1200 Império de Vijayanagara;1212 Império de Vijayanagara;1224 Império de Vijayanagara
Nojpetén -89.89 16.93|1200 América Central (estados maias e outros ;1212 América Central (estados maias e outros ;1224 América Central (estados maias e outros 
Machilipatnam 81.14 16.19|1200 Reino de Orissa (Gajapati);1212 Reino de Orissa (Gajapati);1224 Reino de Orissa (Gajapati)
Rasht 49.58 37.28|1200 Principados do Cáspio (Gilan e Mazandara;1212 Principados do Cáspio (Gilan e Mazandara;1224 Principados do Cáspio (Gilan e Mazandara
Ouidah 2.09 6.4|1200 Chefias huedás (Savi);1212 Chefias huedás (Savi);1224 Chefias huedás (Savi)
Tiberíades 35.53 32.79|1200 Sultanato Mameluco;1212 Sultanato Mameluco;1224 Sultanato Mameluco
Haifa 34.99 32.82|1200 Sultanato Mameluco;1212 Sultanato Mameluco;1224 Sultanato Mameluco
Girga 31.89 26.34|1200 Sultanato Mameluco;1212 Sultanato Mameluco;1224 Sultanato Mameluco
Mulhouse 7.34 47.75|1200 Cidade Livre Imperial de Mulhouse;1212 Cidade Livre Imperial de Mulhouse;1224 Cidade Livre Imperial de Mulhouse
El_Jadida -8.5 33.25|1200 Emirado de Marraquexe (Hintata);1212 Emirado de Marraquexe (Hintata);1224 Emirado de Marraquexe (Hintata)
Sennar 33.57 13.55|1200 Reino de Alódia (Soba);1212 Reino de Alódia (Soba);1224 Reino de Alódia (Soba)
El_Obeid 30.22 13.18|1200 Reino de Alódia (Soba);1212 Reino de Alódia (Soba);1224 Reino de Alódia (Soba)
Bratislava 17.11 48.15|1200 Reino da Hun;1212 Reino da Hun;1224 Reino da Hun
Zagreb 15.98 45.81|1200 Reino da Hun;1212 Reino da Hun;1224 Reino da Hun
Bender 29.48 46.83|1200 Principado da Mol;1212 Principado da Mol;1224 Principado da Mol
Náuplia 22.8 37.57|1200 República de Ven;1212 República de Ven;1224 República de Ven
Naxos 25.45 37.07|1200 Ducado de Naxos;1212 Ducado de Naxos;1224 Ducado de Naxos
Florença 11.26 43.77|1200 República de Flo;1212 República de Flo;1224 República de Flo
Casale 8.45 45.13|1200 Marquesado de Mon;1212 Marquesado de Mon;1224 Marquesado de Mon
Mântua 10.79 45.16|1200 Marquesado de Mân;1212 Marquesado de Mân;1224 Marquesado de Mân
Chambéry 5.92 45.57|1200 Ducado de Sab;1212 Ducado de Sab;1224 Ducado de Sab
Lausanne 6.63 46.52|1200 Principado-Bispado de Lau;1212 Principado-Bispado de Lau;1224 Principado-Bispado de Lau
Genebra 6.14 46.2|1200 Principado-Bispado de Gen;1212 Principado-Bispado de Gen;1224 Principado-Bispado de Gen
Nantes -1.55 47.22|1200 Ducado da Bre;1212 Ducado da Bre;1224 Ducado da Bre
Constança 9.18 47.685|1200 Cidade Livre Imperial de Con;1212 Cidade Livre Imperial de Con;1224 Cidade Livre Imperial de Con
Shamakhi 48.64 40.63|1200 Xirvan;1212 Xirvan;1224 Xirvan
Gaur 88.13 24.87|1200 Sultanato de Bengala;1212 Sultanato de Bengala;1224 Sultanato de Bengala
Hampi 76.46 15.34|1200 Império de Vij;1212 Império de Vij;1224 Império de Vij
Ava 95.98 21.86|1200 Reino de Ava;1212 Reino de Ava;1224 Reino de Ava
Montevidéu -56.1 -34.7|1200 Charruas;1212 Charruas;1224 Charruas
Corrientes -58.7 -27.6|1200 Charruas;1212 Charruas;1224 Charruas
Salto -57.5 -31.4|1200 Charruas;1212 Charruas;1224 Charruas
Pinerolo 7.33 44.88|1200 Ducado de Saboia;1212 Ducado de Saboia;1224 Ducado de Saboia
Gex 6.06 46.33|1200 Ducado de Saboia;1212 Ducado de Saboia;1224 Ducado de Saboia
Thonon 6.48 46.37|1200 Ducado de Saboia;1212 Ducado de Saboia;1224 Ducado de Saboia
Szigetvár 17.8 46.05|1200 Reino da Hungria;1212 Reino da Hungria;1224 Reino da Hungria
La_Goleta 10.305 36.818|1200 Reino Haféssida de Túnis;1212 Reino Haféssida de Túnis;1224 Reino Haféssida de Túnis
Vilcabamba -73.2 -12.9|1200 Império Inca;1212 Império Inca;1224 Império Inca
Salvador -38.5 -12.97|1200 Povos indígenas;1212 Povos indígenas;1224 Povos indígenas
Bourg 5.23 46.2|1200 Ducado de Saboia;1212 Ducado de Saboia;1224 Ducado de Saboia
Fiľakovo 19.82 48.27|1200 Reino da Hungria;1212 Reino da Hungria;1224 Reino da Hungria
Bourg-en-Bresse 5.23 46.2|1200 Ducado de Saboia;1212 Ducado de Saboia;1224 Ducado de Saboia
Brașov 25.6 45.65|1200 Reino da Hungria;1212 Reino da Hungria;1224 Reino da Hungria
Yangon 96.15 16.8|1200 Reino de Hanthawaddy (Pegu);1212 Reino de Hanthawaddy (Pegu);1224 Reino de Hanthawaddy (Pegu)
Lučenec_Sul 19.66 48.2|1200 Reino da Hungria;1212 Reino da Hungria;1224 Reino da Hungria
Košice 21.26 48.72|1200 Reino da Hungria;1212 Reino da Hungria;1224 Reino da Hungria
Palmares -36.05 -9.17|1200 Povos indígenas;1212 Povos indígenas;1224 Povos indígenas
Jacarta 106.83 -6.18|1200 Reino da Sunda (Pajajaran);1212 Reino da Sunda (Pajajaran);1224 Reino da Sunda (Pajajaran)
Karlsruhe 8.4 49.01|1200 Margraviato de Baden;1212 Margraviato de Baden;1224 Margraviato de Baden
Kassa_Košice 21.26 48.72|1200 Reino da Hungria;1212 Reino da Hungria;1224 Reino da Hungria
Satu_Mare 22.88 47.79|1200 Reino da Hungria;1212 Reino da Hungria;1224 Reino da Hungria
Fenestrelle 7.05 45.04|1200 Ducado de Saboia;1212 Ducado de Saboia;1224 Ducado de Saboia
Lugoj 21.9 45.69|1200 Reino da Hungria;1212 Reino da Hungria;1224 Reino da Hungria
Debrecen 21.63 47.53|1200 Reino da Hungria;1212 Reino da Hungria;1224 Reino da Hungria
Bahawalpur 71.68 29.4|1200 Sultanato de Multan (Langah);1212 Sultanato de Multan (Langah);1224 Sultanato de Multan (Langah)
Serang 106.15 -6.15|1200 Reino da Sunda (Pajajaran);1212 Reino da Sunda (Pajajaran);1224 Reino da Sunda (Pajajaran)
Nagykanizsa 16.99 46.45|1200 Reino da Hungria;1212 Reino da Hungria;1224 Reino da Hungria
Vác 19.13 47.78|1200 Reino da Hungria;1212 Reino da Hungria;1224 Reino da Hungria
Şamaxı 48.64 40.63|1200 Xirvan (xirvanxás);1212 Xirvan (xirvanxás);1224 Xirvan (xirvanxás)
Rastatt 8.2 48.86|1200 Margraviato de Baden;1212 Margraviato de Baden;1224 Margraviato de Baden
Cao_Bằng 106.26 22.67|1200 Đại Việt (dinastia Lê);1212 Đại Việt (dinastia Lê);1224 Đại Việt (dinastia Lê)
Hue 107.59 16.46|1200 Đại Việt (dinastia Lê);1212 Đại Việt (dinastia Lê);1224 Đại Việt (dinastia Lê)
Kinsale -8.52 51.71|1200 Senhorio da Irlanda (Inglaterra);1212 Senhorio da Irlanda (Inglaterra);1224 Senhorio da Irlanda (Inglaterra)
Nijni_Novgorod 44.0 56.33|1200 Grão-Principado de Moscou;1212 Grão-Principado de Moscou;1224 Grão-Principado de Moscou
Budapeste_46 19.04 47.5|1200 Reino da Hungria;1212 Reino da Hungria;1224 Reino da Hungria
Recife -34.93 -8.06|1200 Povos indígenas;1212 Povos indígenas;1224 Povos indígenas
Stralsund 13.08 54.31|1200 Ducado da Pomerânia;1212 Ducado da Pomerânia;1224 Ducado da Pomerânia
Szczecin 14.55 53.43|1200 Ducado da Pomerânia;1212 Ducado da Pomerânia;1224 Ducado da Pomerânia
Kołobrzeg 15.6 54.15|1200 Ducado da Pomerânia;1212 Ducado da Pomerânia;1224 Ducado da Pomerânia
Lębork 17.75 54.54|1200 Ducado da Pomerânia;1212 Ducado da Pomerânia;1224 Ducado da Pomerânia
Gryfino_leste 14.6 53.25|1200 Ducado da Pomerânia;1212 Ducado da Pomerânia;1224 Ducado da Pomerânia
Sedan 4.94 49.7|1200 Senhorio de Sedan;1212 Senhorio de Sedan;1224 Senhorio de Sedan
Limerick -8.6 52.65|1200 Senhorio da Irlanda (Inglaterra);1212 Senhorio da Irlanda (Inglaterra);1224 Senhorio da Irlanda (Inglaterra)
Galway -8.95 53.3|1200 Senhorio da Irlanda (Inglaterra);1212 Senhorio da Irlanda (Inglaterra);1224 Senhorio da Irlanda (Inglaterra)
Belize -88.2 17.5|1200 Dzuluinicob (província maia);1212 Dzuluinicob (província maia);1224 Dzuluinicob (província maia)
Budapeste_45 19.04 47.5|1200 Reino da Hungria;1212 Reino da Hungria;1224 Reino da Hungria
Bratislava_45 17.11 48.17|1200 Reino da Hungria;1212 Reino da Hungria;1224 Reino da Hungria
Nagapattinam 79.83 10.77|1200 Império de Vijayanagara;1212 Império de Vijayanagara;1224 Império de Vijayanagara
Philippeville 4.54 50.2|1200 Principado-Bispado de Liège;1212 Principado-Bispado de Liège;1224 Principado-Bispado de Liège
Mariembourg 4.52 50.1|1200 Principado-Bispado de Liège;1212 Principado-Bispado de Liège;1224 Principado-Bispado de Liège
Komárno 18.13 47.76|1200 Reino da Hungria;1212 Reino da Hungria;1224 Reino da Hungria
Mumbai 72.88 19.07|1200 Sultanato de Guzerate;1212 Sultanato de Guzerate;1224 Sultanato de Guzerate
Padang 100.4 -0.93|1200 Reino de Pagaruyung (Minangkabau);1212 Reino de Pagaruyung (Minangkabau);1224 Reino de Pagaruyung (Minangkabau)
Colônia_do_Sacramento -57.75 -34.42|1200 Charruas, chanás e guaranis;1212 Charruas, chanás e guaranis;1224 Charruas, chanás e guaranis
Bratislava_44 17.11 48.15|1200 Reino da Hungria;1212 Reino da Hungria;1224 Reino da Hungria
Neuchâtel 6.93 47.0|1200 Condado de Neuchâtel;1212 Condado de Neuchâtel;1224 Condado de Neuchâtel
Caracas -66.9 10.48|1200 Povos indígenas;1212 Povos indígenas;1224 Povos indígenas
Rosário -60.65 -32.95|1200 Puelmapu (mapuches, ranqueles e tehuelch;1212 Puelmapu (mapuches, ranqueles e tehuelch;1224 Puelmapu (mapuches, ranqueles e tehuelch
Brod 18.0 45.1|1200 Reino da Hungria;1212 Reino da Hungria;1224 Reino da Hungria
Thane 72.97 19.2|1200 Sultanato de Guzerate;1212 Sultanato de Guzerate;1224 Sultanato de Guzerate
Bassein 72.83 19.37|1200 Sultanato de Guzerate;1212 Sultanato de Guzerate;1224 Sultanato de Guzerate
Santo_Ângelo -54.26 -28.3|1200 Charruas, chanás e guaranis;1212 Charruas, chanás e guaranis;1224 Charruas, chanás e guaranis
Rivera -55.55 -30.9|1200 Charruas, chanás e guaranis;1212 Charruas, chanás e guaranis;1224 Charruas, chanás e guaranis
Masoller -55.19 -31.16|1200 Charruas, chanás e guaranis;1212 Charruas, chanás e guaranis;1224 Charruas, chanás e guaranis
Encarnação -55.87 -27.3|1200 Mbya;1212 Mbya;1224 Mbya
Gondar 37.46 12.6|1200 Abissínia;1212 Abissínia;1224 Abissínia
Quelimane 36.89 -17.88|1200 Povos bantos;1212 Povos bantos;1224 Povos bantos
Antananarivo 47.52 -18.91|1200 Chefias merinas;1212 Chefias merinas;1224 Chefias merinas
La_Paz -68.15 -16.5|1200 Império Inca;1212 Império Inca;1224 Império Inca
Cēsis 25.27 57.31|1200 Livônia (Ordem;1212 Livônia (Ordem;1224 Livônia (Ordem
Jelgava 23.72 56.65|1200 Livônia (Ordem;1212 Livônia (Ordem;1224 Livônia (Ordem
Kazan 49.12 55.79|1200 Canato de Caz;1212 Canato de Caz;1224 Canato de Caz
Ufa 55.97 54.74|1200 Bashk;1212 Bashk;1224 Bashk
Dithmarschen_Heide 9.1 54.2|1200 República de Dith;1212 República de Dith;1224 República de Dith
Kassel 9.48 51.31|1200 Landgraviato de Hesse;1212 Landgraviato de Hesse;1224 Landgraviato de Hesse
Jever 7.9 53.57|1200 Senhorio de Jever;1212 Senhorio de Jever;1224 Senhorio de Jever
Metz 6.18 49.12|1200 Bispados de Metz;1212 Bispados de Metz;1224 Bispados de Metz
Montalcino 11.49 43.06|1200 República de Siena;1212 República de Siena;1224 República de Siena
Quios 26.1 38.37|1200 Quios;1212 Quios;1224 Quios
Ulcinj 19.21 41.93|1200 República de Ven;1212 República de Ven;1224 República de Ven
Colombo 79.86 6.93|1200 Reino de Kotte/Ceilão;1212 Reino de Kotte/Ceilão;1224 Reino de Kotte/Ceilão
Kotte 79.9 6.89|1200 Reino de Kotte;1212 Reino de Kotte;1224 Reino de Kotte
Mrauk-U 93.19 20.59|1200 Reino de Mrauk;1212 Reino de Mrauk;1224 Reino de Mrauk
Chiang_Mai 98.98 18.79|1200 Reino de Lan Na;1212 Reino de Lan Na;1224 Reino de Lan Na
Ayutthaya 100.57 14.35|1200 Reino de Ayutthaya (Sião);1212 Reino de Ayutthaya (Sião);1224 Reino de Ayutthaya (Sião)
Vientiane 102.6 17.97|1200 Reino de Lan Xang;1212 Reino de Lan Xang;1224 Reino de Lan Xang
Mombaça 39.60 -3.95|1200 Sultanato de Mom;1212 Sultanato de Mom;1224 Sultanato de Mom
Gao -0.04 16.27|1200 Império Songai;1212 Império Songai;1224 Império Songai
Temuco -72.6 -38.74|1200 Wallmapu;1212 Wallmapu;1224 Wallmapu
Ehrenbreitstein 7.615 50.365|1200 Eleitorado de Tré;1212 Eleitorado de Tré;1224 Eleitorado de Tré
Reval 24.75 59.44|1200 Livônia (Ordem Teutônica);1212 Livônia (Ordem Teutônica);1224 Livônia (Ordem Teutônica)
Põltsamaa 25.97 58.65|1200 Livônia (Ordem Teutônica);1212 Livônia (Ordem Teutônica);1224 Livônia (Ordem Teutônica)
Udaipur 73.71 24.58|1200 Reinos rajputes (Mewar, Marwar, Amber e ;1212 Reinos rajputes (Mewar, Marwar, Amber e ;1224 Reinos rajputes (Mewar, Marwar, Amber e 
Angol -72.7 -37.8|1200 Wallmapu (mapuches independentes);1212 Wallmapu (mapuches independentes);1224 Wallmapu (mapuches independentes)
Pärnu 24.5 58.39|1200 Bispado de Ösel-Wiek;1212 Bispado de Ösel-Wiek;1224 Bispado de Ösel-Wiek
Amboina 128.18 -3.7|1200 Molucas (Ternate, Tidore e outros);1212 Molucas (Ternate, Tidore e outros);1224 Molucas (Ternate, Tidore e outros)
Mergui 98.6 12.44|1200 Reino de Ayutthaya (Sião);1212 Reino de Ayutthaya (Sião);1224 Reino de Ayutthaya (Sião)
Osorno -73.14 -40.57|1200 Wallmapu (mapuches independentes);1212 Wallmapu (mapuches independentes);1224 Wallmapu (mapuches independentes)
Mirandola 11.07 44.89|1200 Condado de Mirandola;1212 Condado de Mirandola;1224 Condado de Mirandola
Savanur 75.33 14.97|1200 Império de Vijayanagara;1212 Império de Vijayanagara;1224 Império de Vijayanagara
Lassa 91.1 29.65|1200 Tibete (Rinpungpa);1212 Tibete (Rinpungpa);1224 Tibete (Rinpungpa)
Gingee 79.42 12.25|1200 Império de Vijayanagara;1212 Império de Vijayanagara;1224 Império de Vijayanagara
Vellore 79.13 12.92|1200 Império de Vijayanagara;1212 Império de Vijayanagara;1224 Império de Vijayanagara
Vinnytsia 28.47 49.23|1200 Grão-Ducado da Lituânia;1212 Grão-Ducado da Lituânia;1224 Grão-Ducado da Lituânia
Kolar 78.13 13.14|1200 Império de Vijayanagara;1212 Império de Vijayanagara;1224 Império de Vijayanagara
Chyhyryn 32.66 49.08|1200 Grão-Ducado da Lituânia;1212 Grão-Ducado da Lituânia;1224 Grão-Ducado da Lituânia
Bratslav 28.94 48.82|1200 Grão-Ducado da Lituânia;1212 Grão-Ducado da Lituânia;1224 Grão-Ducado da Lituânia
Bila_Tserkva 30.11 49.8|1200 Grão-Ducado da Lituânia;1212 Grão-Ducado da Lituânia;1224 Grão-Ducado da Lituânia
Kyiv 30.52 50.45|1200 Grão-Ducado da Lituânia;1212 Grão-Ducado da Lituânia;1224 Grão-Ducado da Lituânia
Poltava 34.55 49.59|1200 Grão-Ducado da Lituânia;1212 Grão-Ducado da Lituânia;1224 Grão-Ducado da Lituânia
Madras 80.27 13.08|1200 Império de Vijayanagara;1212 Império de Vijayanagara;1224 Império de Vijayanagara
Gurramkonda 78.58 13.78|1200 Império de Vijayanagara;1212 Império de Vijayanagara;1224 Império de Vijayanagara
Kadapa 78.82 14.47|1200 Império de Vijayanagara;1212 Império de Vijayanagara;1224 Império de Vijayanagara
Arcot 79.33 12.9|1200 Império de Vijayanagara;1212 Império de Vijayanagara;1224 Império de Vijayanagara
Mangalore 74.86 12.88|1200 Império de Vijayanagara;1212 Império de Vijayanagara;1224 Império de Vijayanagara
Minsk 27.57 53.9|1200 Grão-Ducado da Lituânia;1212 Grão-Ducado da Lituânia;1224 Grão-Ducado da Lituânia
Hofuf 49.58 25.38|1200 Tribos árabes;1212 Tribos árabes;1224 Tribos árabes
Ramanathapuram 78.83 9.37|1200 Império de Vijayanagara;1212 Império de Vijayanagara;1224 Império de Vijayanagara
Nikopol 34.4 47.57|1200 Campos Selvagens (estepe);1212 Campos Selvagens (estepe);1224 Campos Selvagens (estepe)
Surat 72.83 21.2|1200 Sultanato de Guzerate;1212 Sultanato de Guzerate;1224 Sultanato de Guzerate
Bharuch 72.99 21.7|1200 Sultanato de Guzerate;1212 Sultanato de Guzerate;1224 Sultanato de Guzerate
Savannah -81.09 32.08|1200 Chefias mississipianas (Coosa e outras);1212 Chefias mississipianas (Coosa e outras);1224 Chefias mississipianas (Coosa e outras)
Pensacola -87.2 30.42|1200 None;1212 None;1224 None
Rajpipla 73.5 21.87|1200 Sultanato de Guzerate;1212 Sultanato de Guzerate;1224 Sultanato de Guzerate
Jaipur 75.79 26.91|1200 Reinos rajputes (Mewar, Marwar, Amber e ;1212 Reinos rajputes (Mewar, Marwar, Amber e ;1224 Reinos rajputes (Mewar, Marwar, Amber e 
Tiruchirappalli 78.7 10.8|1200 Império de Vijayanagara;1212 Império de Vijayanagara;1224 Império de Vijayanagara
Karikal 79.83 10.92|1200 Império de Vijayanagara;1212 Império de Vijayanagara;1224 Império de Vijayanagara
Mysore 76.64 12.3|1200 Império de Vijayanagara;1212 Império de Vijayanagara;1224 Império de Vijayanagara
Bednur 75.03 13.82|1200 Império de Vijayanagara;1212 Império de Vijayanagara;1224 Império de Vijayanagara
Gorkha 84.63 28.0|1200 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1212 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1224 Reinos Chaubisi (Lamjung, Tanahun, Palpa
Chitradurga 76.4 14.23|1200 Império de Vijayanagara;1212 Império de Vijayanagara;1224 Império de Vijayanagara
Montgomery -86.3 32.38|1200 Chefias mississipianas (Coosa e outras);1212 Chefias mississipianas (Coosa e outras);1224 Chefias mississipianas (Coosa e outras)
Mendoza -68.84 -32.89|1200 Puelmapu (mapuches, ranqueles e tehuelch;1212 Puelmapu (mapuches, ranqueles e tehuelch;1224 Puelmapu (mapuches, ranqueles e tehuelch
Akhaltsikhe 42.98 41.64|1200 Atabegado;1212 Atabegado;1224 Atabegado
Burhanpur 76.23 21.31|1200 Sultanato de Kha;1212 Sultanato de Kha;1224 Sultanato de Kha
Luanda 13.24 -8.84|1200 Reino do Congo;1212 Reino do Congo;1224 Reino do Congo
San_Luis_Potosí -100.98 22.15|1200 Grande Chich;1212 Grande Chich;1224 Grande Chich
Aquisgrano_Rheinberg 6.6 51.55|1200 Eleitorado de Col;1212 Eleitorado de Col;1224 Eleitorado de Col
Göttingen 9.93 51.53|1200 Principado de Cal;1212 Principado de Cal;1224 Principado de Cal
Osterode 10.25 51.73|1200 Principado de Gru;1212 Principado de Gru;1224 Principado de Gru
Rheinberg 6.6 51.55|1200 Eleitorado de Colônia;1212 Eleitorado de Colônia;1224 Eleitorado de Colônia
Hetu_Ala 124.87 41.7|1200 Tribos jurchéns;1212 Tribos jurchéns;1224 Tribos jurchéns
Hanôver 9.73 52.37|1200 Principado de Calenberg-Göttingen;1212 Principado de Calenberg-Göttingen;1224 Principado de Calenberg-Göttingen
Bogor 106.8 -6.6|1200 Reino da Sunda (Pajajaran);1212 Reino da Sunda (Pajajaran);1224 Reino da Sunda (Pajajaran)
Olivença -7.1 38.68|1200 Reino de Portugal;1212 Reino de Portugal;1224 Reino de Portugal
Fort-Dauphin 46.98 -25.0|1200 Povos e chefias de Madagascar;1212 Povos e chefias de Madagascar;1224 Povos e chefias de Madagascar
Santa_Fé -105.94 35.69|1200 Pewa;1212 Pewa;1224 Pewa
Québec -71.21 46.81|1200 Caçadores-coletores da floresta subártic;1212 Caçadores-coletores da floresta subártic;1224 Caçadores-coletores da floresta subártic
Kumasi -1.62 6.69|1200 Estados acãs do interior;1212 Estados acãs do interior;1224 Estados acãs do interior
El_Fasher 25.35 13.63|1200 Reino Tunjur (Darfur);1212 Reino Tunjur (Darfur);1224 Reino Tunjur (Darfur)
Abomei 1.99 7.19|1200 Chefias do planalto de Abomé;1212 Chefias do planalto de Abomé;1224 Chefias do planalto de Abomé
Vercelli 8.42 45.32|1200 Ducado de Sab;1212 Ducado de Sab;1224 Ducado de Sab
Donauwörth 10.78 48.72|1200 Cidade Livre de Don;1212 Cidade Livre de Don;1224 Cidade Livre de Don
Asirgarh 76.29 21.47|1200 Sultanato de Kha;1212 Sultanato de Kha;1224 Sultanato de Kha
Agartala 91.28 23.83|1200 Reino de Trip;1212 Reino de Trip;1224 Reino de Trip
Shigatse 88.88 29.27|1200 Tibete;1212 Tibete;1224 Tibete
Shenyang 123.43 41.8|1200 Dinastia Ming;1212 Dinastia Ming;1224 Dinastia Ming
Tainan 120.2 23.0|1200 Povos indígenas de T/Povos aborígenes;1212 Povos indígenas de T/Povos aborígenes;1224 Povos indígenas de T/Povos aborígenes
Benguela 13.4 -12.58|1200 Povos bantos;1212 Povos bantos;1224 Povos bantos
Arguim -16.45 20.6|1200 Arguim (P;1212 Arguim (P;1224 Arguim (P
Yeniseysk 92.17 58.45|1200 Povos da Sibéria (evenques, iacutos, sam;1212 Povos da Sibéria (evenques, iacutos, sam;1224 Povos da Sibéria (evenques, iacutos, sam
Annapolis_Royal -65.4 44.75|1200 Mi'kma'ki (mi'kmaq);1212 Mi'kma'ki (mi'kmaq);1224 Mi'kma'ki (mi'kmaq)
Port_Royal_Acádia -65.5 44.75|1200 Mi'kma'ki (mi'kmaq);1212 Mi'kma'ki (mi'kmaq);1224 Mi'kma'ki (mi'kmaq)
Port_Royal -65.5 44.75|1200 Mi'kma'ki (mi'kmaq);1212 Mi'kma'ki (mi'kmaq);1224 Mi'kma'ki (mi'kmaq)
Georgetown -58.16 6.81|1200 Povos indígenas;1212 Povos indígenas;1224 Povos indígenas
Fushun 123.92 41.87|1200 Dinastia Ming;1212 Dinastia Ming;1224 Dinastia Ming
Bone 120.25 -4.54|1200 Reino de Bone;1212 Reino de Bone;1224 Reino de Bone
Frankenthal 8.35 49.53|1200 Eleitorado do Pal;1212 Eleitorado do Pal;1224 Eleitorado do Pal
Amberg 11.86 49.44|1200 Eleitorado do Palatinado;1212 Eleitorado do Palatinado;1224 Eleitorado do Palatinado
Mogúncia 8.27 50.0|1200 Eleitorado de Mog;1212 Eleitorado de Mog;1224 Eleitorado de Mog
Würzburg 9.93 49.79|1200 Principado-Bispado de W;1212 Principado-Bispado de W;1224 Principado-Bispado de W
Magdeburgo 11.63 52.13|1200 Arcebispado de Mag;1212 Arcebispado de Mag;1224 Arcebispado de Mag
Wismar 11.46 53.89|1200 Ducado de Meck;1212 Ducado de Meck;1224 Ducado de Meck
Güstrow 12.18 53.8|1200 Ducado de Meck;1212 Ducado de Meck;1224 Ducado de Meck
Bremervörde 9.14 53.48|1200 Príncipe-Arc;1212 Príncipe-Arc;1224 Príncipe-Arc
Aarhus 10.15 56.16|1200 Dinamarca-N;1212 Dinamarca-N;1224 Dinamarca-N
Tsaparang 79.67 31.48|1200 Reino de Guge;1212 Reino de Guge;1224 Reino de Guge
Kaiyuan 124.04 42.54|1200 Dinastia Ming;1212 Dinastia Ming;1224 Dinastia Ming
Jinzhou 121.13 41.1|1200 Dinastia Ming;1212 Dinastia Ming;1224 Dinastia Ming
Keelung 121.74 25.13|1200 Povos indígenas de T/Povos aborígenes;1212 Povos indígenas de T/Povos aborígenes;1224 Povos indígenas de T/Povos aborígenes
Ilha_de_Moçambique 40.72 -15.03|1200 *;1212 *;1224 *
Plymouth_MA -70.67 41.96|1200 Povos algonquinos do litoral (powhatans,;1212 Povos algonquinos do litoral (powhatans,;1224 Povos algonquinos do litoral (powhatans,
Boston -71.06 42.36|1200 Povos algonquinos do litoral (powhatans,;1212 Povos algonquinos do litoral (powhatans,;1224 Povos algonquinos do litoral (powhatans,
Nova_Amsterdã -73.98 40.75|1200 Lenapes;1212 Lenapes;1224 Lenapes
Yakutsk 129.73 62.03|1200 Povos da Sibéria (evenques, iacutos, sam;1212 Povos da Sibéria (evenques, iacutos, sam;1224 Povos da Sibéria (evenques, iacutos, sam
Landau 8.12 49.2|1200 Cidade Livre de Land;1212 Cidade Livre de Land;1224 Cidade Livre de Land
Quilengues 14.08 -14.08|1200 Povos bantos;1212 Povos bantos;1224 Povos bantos
Caconda 15.06 -13.74|1200 Povos bantos;1212 Povos bantos;1224 Povos bantos
Colmar 7.36 48.08|1200 Alsácia (bispado de Estrasburgo, Décapol;1212 Alsácia (bispado de Estrasburgo, Décapol;1224 Alsácia (bispado de Estrasburgo, Décapol
Philippsburg 8.45 49.23|1200 Principado-Bispado de Esp;1212 Principado-Bispado de Esp;1224 Principado-Bispado de Esp
Tobago -60.7 11.23|1200 Tobago (caribes);1212 Tobago (caribes);1224 Tobago (caribes)
Erfurt 11.03 50.98|1200 Cidade de E;1212 Cidade de E;1224 Cidade de E
Mannheim 8.47 49.49|1200 Eleitorado do Palatinado;1212 Eleitorado do Palatinado;1224 Eleitorado do Palatinado
Saarbrücken 7.0 49.24|1200 Condados de Nassau;1212 Condados de Nassau;1224 Condados de Nassau
Nova_York -73.95 40.72|1200 Lenapes;1212 Lenapes;1224 Lenapes
Braunau 13.04 48.26|1200 Ducado da Baviera;1212 Ducado da Baviera;1224 Ducado da Baviera
Montreal_ -73.6 45.5|1200 Caçadores-coletores da floresta subártic;1212 Caçadores-coletores da floresta subártic;1224 Caçadores-coletores da floresta subártic
Frankfurt 8.68 50.11|1200 Cidade Livre;1212 Cidade Livre;1224 Cidade Livre
Urumqi 87.6 43.8|1200 Oirates (dörbetes, torgutes, khoshut e z;1212 Oirates (dörbetes, torgutes, khoshut e z;1224 Oirates (dörbetes, torgutes, khoshut e z
Montreal -73.57 45.5|1200 Caçadores-coletores da floresta subártic;1212 Caçadores-coletores da floresta subártic;1224 Caçadores-coletores da floresta subártic
Pointe-à-Pitre -61.53 16.24|1200 Caribes;1212 Caribes;1224 Caribes
Kinmen 118.37 24.45|1200 Dinastia Ming;1212 Dinastia Ming;1224 Dinastia Ming
Hong_Kong 114.15 22.35|1200 Dinastia Ming;1212 Dinastia Ming;1224 Dinastia Ming
Palembang 104.75 -2.98|1200 Reino de Palembang;1212 Reino de Palembang;1224 Reino de Palembang
Guastalla 10.65 44.92|1200 Condado de Gua;1212 Condado de Gua;1224 Condado de Gua
Halberstadt 11.05 51.9|1200 Principado-Bispado de Halb;1212 Principado-Bispado de Halb;1224 Principado-Bispado de Halb
Dege 98.58 31.81|1200 Kham;1212 Kham;1224 Kham
Guiyang 106.7 26.6|1200 Dinastia Ming;1212 Dinastia Ming;1224 Dinastia Ming
Guilin 110.28 25.28|1200 Dinastia Ming;1212 Dinastia Ming;1224 Dinastia Ming
Zhoushan 122.1 30.05|1200 Dinastia Ming;1212 Dinastia Ming;1224 Dinastia Ming
Xiamen_45 118.1 24.5|1200 Dinastia Ming;1212 Dinastia Ming;1224 Dinastia Ming
Santa_Cruz_45 -64.75 17.73|1200 None;1212 None;1224 None
Xiamen 118.1 24.47|1200 Dinastia Ming;1212 Dinastia Ming;1224 Dinastia Ming
Santa_Cruz -64.75 17.73|1200 None;1212 None;1224 None
Bremen_Stade 9.47 53.6|1200 Príncipe-Arcebispado d;1212 Príncipe-Arcebispado d;1224 Príncipe-Arcebispado d
Nizhnekolymsk 160.9 68.5|1200 Povos da Sibéria (even;1212 Povos da Sibéria (even;1224 Povos da Sibéria (even
Xining 101.77 36.62|1200 Dinastia Ming;1212 Dinastia Ming;1224 Dinastia Ming
Castries -60.99 14.01|1200 Caribes;1212 Caribes;1224 Caribes
Richmond -77.44 37.54|1200 Povos algonquinos do l;1212 Povos algonquinos do l;1224 Povos algonquinos do l
Aberdeen -2.15 57.15|1200 Reino da Esc;1212 Reino da Esc;1224 Reino da Esc
Orange 4.81 44.14|1200 Principado de Or;1212 Principado de Or;1224 Principado de Or
Copenhague_45 12.53 55.67|1200 Dinamarca-N;1212 Dinamarca-N;1224 Dinamarca-N
Trondheim 10.4 63.4|1200 Dinamarca-N;1212 Dinamarca-N;1224 Dinamarca-N
Chita 113.5 52.05|1200 Transba;1212 Transba;1224 Transba
Ha_Tinh 105.88 18.34|1200 Đại Việt (d;1212 Đại Việt (d;1224 Đại Việt (d
Cidade_do_Cabo 18.45 -33.95|1200 Povos cois;1212 Povos cois;1224 Povos cois
Paramaribo -55.2 5.82|1200 Povos da Gui;1212 Povos da Gui;1224 Povos da Gui
Erie_PA -80.08 42.1|1200 Eries;1212 Eries;1224 Eries
Nerchinsk 116.55 51.98|1200 Transbai;1212 Transbai;1224 Transbai
Caiena -52.33 4.92|1200 Povos da Gui;1212 Povos da Gui;1224 Povos da Gui
Saint-Louis -16.5 16.03|1200 Povos e che;1212 Povos e che;1224 Povos e che
Dinant 4.92 50.255|1200 Principado-Bispado de L;1212 Principado-Bispado de L;1224 Principado-Bispado de L
Estrasburgo 7.75 48.58|1200 Cidade Livre;1212 Cidade Livre;1224 Cidade Livre
Zweibrücken 7.36 49.25|1200 Ducado do Pal;1212 Ducado do Pal;1224 Ducado do Pal
Halle 11.97 51.48|1200 Arcebispado;1212 Arcebispado;1224 Arcebispado
Brunsvique 10.52 52.27|1200 Cidade de B;1212 Cidade de B;1224 Cidade de B
Oldenburg 8.21 53.14|1200 Condado de Old;1212 Condado de Old;1224 Condado de Old
Khotyn 26.49 48.51|1200 Principado da Mol;1212 Principado da Mol;1224 Principado da Mol
Hualien 121.55 23.98|1200 Povos indígenas de T;1212 Povos indígenas de T;1224 Povos indígenas de T
Guam 144.79 13.45|1200 Guam (c;1212 Guam (c;1224 Guam (c
Filadélfia -75.17 39.98|1200 Lenapes;1212 Lenapes;1224 Lenapes
Cafayate -65.98 -26.07|1200 Vales;1212 Vales;1224 Vales
Ayawaso -0.28 5.68|1200 Reino de Acra;1212 Reino de Acra;1224 Reino de Acra
Bulawayo 28.58 -20.15|1200 Reino de Butua;1212 Reino de Butua;1224 Reino de Butua
Dubrovnik 18.1 42.65|1200 República de Rag;1212 República de Rag;1224 República de Rag
Iași 27.59 47.16|1200 Principado da Mol;1212 Principado da Mol;1224 Principado da Mol
Abakan 91.4 53.7|1200 Quirguizes;1212 Quirguizes;1224 Quirguizes
Saigon 106.7 10.78|1200 Reino do Camb;1212 Reino do Camb;1224 Reino do Camb
Havana -82.38 23.13|1200 Cuba/Capitania;1212 Cuba/Capitania;1224 Cuba/Capitania
Hotin 26.49 48.51|1200 Principado da Moldávia;1212 Principado da Moldávia;1224 Principado da Moldávia
Petropavlovsk-Kamchatski 158.65 53.02|1200 Itelmenes;1212 Itelmenes;1224 Itelmenes
Bencoolen 102.26 -3.8|1200 Sumatra;1212 Sumatra;1224 Sumatra
Lexington -84.5 38.04|1200 Vale do Ohio;1212 Vale do Ohio;1224 Vale do Ohio
Columbus -83.0 39.96|1200 Vale do Ohio;1212 Vale do Ohio;1224 Vale do Ohio
Barcelonnette 6.65 44.39|1200 Ducado de Sab;1212 Ducado de Sab;1224 Ducado de Sab
Liège 5.57 50.64|1200 Principado-Bispado de Liège;1212 Principado-Bispado de Liège;1224 Principado-Bispado de Liège
Celle 10.08 52.62|1200 Principado de Lun;1212 Principado de Lun;1224 Principado de Lun
Quedlinburg 11.15 51.79|1200 Estados men;1212 Estados men;1224 Estados men
Nordhausen 10.79 51.5|1200 Estados men;1212 Estados men;1224 Estados men
Paramushir 155.8 50.35|1200 Ainus;1212 Ainus;1224 Ainus
Simushir 152.0 47.0|1200 Ainus;1212 Ainus;1224 Ainus
Kunashir 145.9 44.15|1200 Ainus;1212 Ainus;1224 Ainus
Kythira 23.0 36.2|1200 República de Ven;1212 República de Ven;1224 República de Ven
Nassau -77.35 25.06|1200 Bahamas;1212 Bahamas;1224 Bahamas
Ha_Tien 104.49 10.38|1200 Reino do Cam;1212 Reino do Cam;1224 Reino do Cam
Champasak 105.87 14.89|1200 Reino de Lan;1212 Reino de Lan;1224 Reino de Lan
Anadyr 177.0 64.8|1200 Chukotka;1212 Chukotka;1224 Chukotka
Barnaul 83.77 53.35|1200 Altai;1212 Altai;1224 Altai
Iqaluit -68.52 63.75|1200 Inuítes;1212 Inuítes;1224 Inuítes
Kuujjuaq -68.4 58.1|1200 Innus;1212 Innus;1224 Innus
Hanau 8.92 50.13|1200 Condado de Han;1212 Condado de Han;1224 Condado de Han
Craiova 23.8 44.32|1200 Principado da Val;1212 Principado da Val;1224 Principado da Val
Trivandrum 76.94 8.52|1200 Reino de Ven;1212 Reino de Ven;1224 Reino de Ven
Bhawanipatna 83.16 19.91|1200 Reino de Kal;1212 Reino de Kal;1224 Reino de Kal
Vĩnh_Long 105.97 10.25|1200 Reino do Cam;1212 Reino do Cam;1224 Reino do Cam
Cần_Thơ 105.78 10.04|1200 Reino do Cam;1212 Reino do Cam;1224 Reino do Cam
Allada 2.15 6.66|1200 Reino de All;1212 Reino de All;1224 Reino de All
Labé -12.28 11.32|1200 Povos;1212 Povos;1224 Povos
Riad 46.72 24.63|1200 Tribos;1212 Tribos;1224 Tribos
Natchez -91.4 31.56|1200 Natchez;1212 Natchez;1224 Natchez
Vila_Boa_de_Goiás -50.14 -15.93|1200 Povos;1212 Povos;1224 Povos
Nuuk -51.74 64.18|1200 Groenlândia (in;1212 Groenlândia (in;1224 Groenlândia (in
Swellendam 20.44 -34.02|1200 Povos coi;1212 Povos coi;1224 Povos coi
Bakhchysarai 33.86 44.75|1200 Canato da Crim;1212 Canato da Crim;1224 Canato da Crim
Kottayam 76.52 9.59|1200 Principados do c;1212 Principados do c;1224 Principados do c
Ras_al-Khaimah 55.96 25.78|1200 Xeicados;1212 Xeicados;1224 Xeicados
Kyebi -0.55 6.17|1200 Estados ak;1212 Estados ak;1224 Estados ak
Rio_Grande -52.1 -32.03|1200 Povos/Charrua/Minuano;1212 Povos/Charrua/Minuano;1224 Povos/Charrua/Minuano
Nioro -9.59 15.23|1200 Povos/Tribos;1212 Povos/Tribos;1224 Povos/Tribos
Porto_Alegre -51.23 -30.03|1200 Povos;1212 Povos;1224 Povos
Syracuse -76.15 43.05|1200 Confederação Haud;1212 Confederação Haud;1224 Confederação Haud
Echota -84.2 35.5|1200 Nação Cher;1212 Nação Cher;1224 Nação Cher
Victoria_SC 55.45 -4.62|1200 */-;1212 */-;1224 */-
Port_Stanley -59.79 -51.52|1200 */-/Ilhas Mal;1212 */-/Ilhas Mal;1224 */-/Ilhas Mal
Veneza 12.33 45.44|1200 República de Ven;1212 República de Ven;1224 República de Ven
Roma 12.48 41.89|1200 Estados Papais;1212 Estados Papais;1224 Estados Papais
Salzburgo 13.04 47.8|1200 Principado-Arce;1212 Principado-Arce;1224 Principado-Arce
Nuremberg 11.08 49.45|1200 Cidade Livre Imperial de Nur;1212 Cidade Livre Imperial de Nur;1224 Cidade Livre Imperial de Nur
Hamburgo 10.0 53.55|1200 Cidade Livre;1212 Cidade Livre;1224 Cidade Livre
Melitopol 35.37 46.85|1200 Canato da Cri;1212 Canato da Cri;1224 Canato da Cri
Leh 77.58 34.16|1200 Reino de Lad;1212 Reino de Lad;1224 Reino de Lad
Bhuj 69.67 23.25|1200 Reino de Kut;1212 Reino de Kut;1224 Reino de Kut
Ranchi 85.33 23.36|1200 Chefias;1212 Chefias;1224 Chefias
Jabalpur 79.95 23.17|1200 Reino de Gar;1212 Reino de Gar;1224 Reino de Gar
Jagdalpur 82.02 19.08|1200 Reino de Bas;1212 Reino de Bas;1224 Reino de Bas
Jumla 82.18 29.27|1200 Reinos Bai;1212 Reinos Bai;1224 Reinos Bai
Almora 79.66 29.6|1200 Reino de Kum;1212 Reino de Kum;1224 Reino de Kum
Imphal 93.94 24.81|1200 Reino de Man;1212 Reino de Man;1224 Reino de Man
Bangcoc 100.5 13.75|1200 Reino de Ayu;1212 Reino de Ayu;1224 Reino de Ayu
Patani 101.27 6.87|1200 Reino de Ayu/Sultanato de Pat;1212 Reino de Ayu/Sultanato de Pat;1224 Reino de Ayu/Sultanato de Pat
Phnom_Penh 104.92 11.56|1200 Reino do Cam;1212 Reino do Cam;1224 Reino do Cam
Penang 100.33 5.41|1200 Kedah;1212 Kedah;1224 Kedah
Banyuwangi 114.37 -8.22|1200 Reino de Bla;1212 Reino de Bla;1224 Reino de Bla
Naha 127.68 26.21|1200 Reino de Ry/Reino das Ry/Ryukyu;1212 Reino de Ry/Reino das Ry/Ryukyu;1224 Reino de Ry/Reino das Ry/Ryukyu
Murzuq 13.92 25.92|1200 Fezzan;1212 Fezzan;1224 Fezzan
Kilwa 39.51 -8.96|1200 Sultanato de Kil;1212 Sultanato de Kil;1224 Sultanato de Kil
Oió 3.93 7.85|1200 Império de Oió;1212 Império de Oió;1224 Império de Oió
Kano 8.52 12.0|1200 Estados hau;1212 Estados hau;1224 Estados hau
Graaff-Reinet 24.53 -32.25|1200 Povos/Khoi/San;1212 Povos/Khoi/San;1224 Povos/Khoi/San
Chattanooga -85.31 35.05|1200 Reserva/Nação Che;1212 Reserva/Nação Che;1224 Reserva/Nação Che
San_Francisco -122.42 37.77|1200 */-;1212 */-;1224 */-
San_Diego -117.16 32.72|1200 */-;1212 */-;1224 */-
Kingston -76.79 17.97|1200 Jamaica/Índias Ocid;1212 Jamaica/Índias Ocid;1224 Jamaica/Índias Ocid
Sydney 151.21 -33.87|1200 Povos;1212 Povos;1224 Povos
Alice_Springs 133.88 -23.7|1200 Arrernte;1212 Arrernte;1224 Arrernte
Auckland 174.76 -36.85|1200 Nova Zel;1212 Nova Zel;1224 Nova Zel
Honolulu -157.86 21.31|1200 Reino/Reinos/Ilhas Hav;1212 Reino/Reinos/Ilhas Hav;1224 Reino/Reinos/Ilhas Hav
Papeete -149.57 -17.54|1200 Taiti/Reino/Povos;1212 Taiti/Reino/Povos;1224 Taiti/Reino/Povos'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in re.split(r';(?! )',r):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q in('-','*None') if x in('*','-') else q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
