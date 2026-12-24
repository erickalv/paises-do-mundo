"""Prova do bloco 1275-1299: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades61.py [b61-formas.json]"""
import json,re,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b61-formas.json')); S=[s for s in S if s['y0']<=1885]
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
T='''Paris 2.35 48.86|1275 Reino da Fra;1299 Reino da Fra
Bordeaux -.58 44.84|1275 Guiena (Ing;1293 Guiena (Ing;1294 Guiena (ocup
Agen .62 44.2|1278 Reino da Fra;1279 Guiena (Ing
Dijon 5.04 47.32|1275 Ducado da Borgonha (Rob;1299 Ducado da Borgonha (Rob
Besançon 6.02 47.24|1278 Franco-Condado (Ade;1279 Franco-Condado (Otão;1294 Franco-Condado (Otão;1295 Franco-Condado (adm
Bruges 3.22 51.21|1277 Condado de Flandres (Mar;1278 Condado de Flandres (Gui;1299 Condado de Flandres (Gui
Caernarfon -4.27 53.14|1281 Principado de Gales (Lly;1282 Principado de Gales (Daf;1283 Reino da Ing
Welshpool -3.15 52.66|1276 Principado de Gales (Lly;1277 Reino da Ing
Edimburgo -3.2 55.93|1295 Reino da Esc;1296 Escócia (adm;1297 Reino da Esc;1298 Sul da Esc
Perth -3.43 56.4|1296 Escócia (adm;1297 Reino da Esc;1299 Reino da Esc
Berwick -2.0 55.77|1295 Reino da Esc;1296 Escócia (adm
Estocolmo 18.07 59.33|1275 Reino da Suécia (Mag;1290 Reino da Suécia (Bir
Vyborg 28.75 60.71|1292 República de Nov;1293 Reino da Suécia (Bir
Viena 16.37 48.21|1275 Áustria, Est;1276 Terras dos Habsburgo (Rod;1282 Terras dos Habsburgo (Alb
Klagenfurt 14.31 46.62|1275 Áustria, Est;1276 Terras dos Habsburgo (Rod;1286 Tirol, Car
Innsbruck 11.4 47.27|1275 Tirol (Mei;1286 Tirol, Car
Praga 14.42 50.09|1277 Reino da Boêmia (Ota;1278 Reino da Boêmia (Ven
Landshut 12.15 48.54|1289 Baixa Baviera (Hen;1290 Baixa Baviera (Otão
Gdańsk 18.65 54.35|1275 Pomerélia;1294 Grande Pol;1295 Reino da Polônia (Prz;1296 Grande Polônia (Vla
Poznań 16.93 52.41|1294 Grande Polônia (Prz;1295 Reino da Polônia (Prz;1296 Grande Polônia (Vla
Cracóvia 19.94 50.06|1278 Cracóvia e Sandomierz (Bol;1279 Cracóvia e Sandomierz (Les;1288 Cracóvia (Hen;1290 Cracóvia (Prz;1291 Cracóvia e Sandomierz (Ven
Ełk 22.36 53.83|1282 Sudóvios;1283 Estado da Ordem
Dobele 23.28 56.62|1279 Semigália;1289 Semigália;1290 Estado da Ordem
Lviv 24.03 49.84|1275 Galícia e Volínia (Leão;1299 Galícia e Volínia (Leão
Belgrado 20.47 44.8|1283 Reino da Hun;1284 Reino da Sír
Užice 19.85 43.86|1281 Reino da Sér;1282 Reino da Sír
Knin 16.2 44.04|1292 Reino da Hun;1293 Croácia e Bós
Sarajevo 18.41 43.86|1298 Banato da Bós;1299 Croácia e Bós
Skopje 21.43 42.0|1281 Império Biz;1282 Reino da Sér
Tarnovo 25.62 43.08|1277 Império Búlgaro (Con;1278 Império Búlgaro (Iva;1280 Império Búlgaro (Jor;1292 Império Búlgaro (Smi
Durrës 19.45 41.32|1287 Reino da Alb;1288 Império Biz;1296 Reino da Sér
Atenas 23.73 37.98|1275 Ducado de Atenas (De;1299 Ducado de Atenas (De
Constantinopla 28.95 41.02|1275 Império Biz;1299 Império Biz
Konya 32.48 37.87|1275 Sultanato de Rum;1299 Sultanato de Rum
Kütahya 29.98 39.42|1282 Sultanato de Rum;1283 Beilhique de Ger
Muğla 28.37 37.22|1281 Império Biz;1282 Beilhique de Men
Milão 9.19 45.46|1276 Senhorio de Milão (Del;1277 Senhorio de Milão (Vis
Palermo 13.36 38.12|1281 Reino da Sicília (Car;1282 Reino da Sicília (Ped;1296 Reino da Sicília (Fre
Nápoles 14.25 40.85|1281 Reino da Sicília (Car;1282 Reino de Nápoles (Carlos I ;1285 Reino de Nápoles (Carlos II
Palma 2.65 39.57|1275 Coroa de Ara;1276 Reino de Mai;1284 Reino de Mai;1285 Coroa de Ara;1297 Coroa de Ara
Maó 4.26 39.89|1286 Menorca;1287 Coroa de Ara
Múrcia -1.13 37.99|1295 Coroa de Cas;1296 Coroa de Ara
Tarifa -5.6 36.02|1291 Sultanato Mer;1292 Coroa de Cas
Acre 35.08 32.92|1290 Reino de Jer;1291 Sultanato Mam
Tiro 35.2 33.27|1290 Reino de Jer;1291 Sultanato Mam
Trípoli_do_Líbano 35.83 34.44|1288 Condado de Tri;1289 Sultanato Mam
Latakia 35.79 35.52|1286 Latakia;1287 Sultanato Mam
Jerusalém 35.23 31.78|1275 Sultanato Mam
Hangzhou 120.16 30.27|1275 Dinastia Song;1276 Império Yuan
Fuzhou 119.3 26.08|1275 Dinastia Song;1277 Dinastia Song;1278 Império Yuan
Cantão 113.26 23.13|1278 Dinastia Song;1279 Império Yuan
Pequim 116.4 39.9|1275 Império Yuan
Délhi 77.2 28.6|1289 Sultanato de Délhi (dinastia mam;1290 Sultanato de Délhi (dinastia Kha
Malda 88.14 25.0|1286 Sultanato de Délhi (dinastia mam;1287 Sultanato de Lak
Thanjavur 79.13 10.79|1278 Império Chola;1279 Reino Pan
Warangal 79.6 17.97|1275 Reino Kak;1299 Reino Kak
Daulatabad 75.21 19.94|1275 Reino Yad;1299 Reino Yad
Bagan 94.87 21.17|1296 Reino de Pag;1297 Reino de Myi
Mottama 97.6 16.53|1286 Reino de Pag;1287 Reino de Han
Bago 96.48 17.33|1286 Reino de Pag;1287 Pegu;1296 Reino de Han
Lamphun 99.01 18.57|1291 Hariphunchai;1292 Reino de Lan
Trowulan 112.38 -7.56|1291 Reino de Sin;1292 Reino de Ked;1293 Majapahit
Bagdá 44.39 33.34|1275 Ilcanato;1299 Ilcanato
Bugia 5.08 36.75|1284 Reino Haf;1285 Haféssidas de Bug
Tlemcen -1.32 34.88|1275 Reino Zian;1299 Reino Zian
Cairo 31.24 30.04|1275 Sultanato Mam
Treviso 12.24 45.67|1282 Comuna de Tre;1283 Senhorio de Tre
Meissen 13.47 51.16|1287 Turíngia e Meissen (Hen;1288 Turíngia e Meissen (Alb
Dublin -6.26 53.35|1275 Reino da Ing;1287 Reino da Ing;1299 Reino da Ing
Trenčín 18.04 48.89|1275 Reino da Hun;1287 Reino da Hun;1299 Reino da Hun
Cluj 23.6 46.77|1275 Reino da Hun;1287 Reino da Hun;1299 Reino da Hun
Oristano 8.6 39.9|1275 Juizado de Arb;1287 Juizado de Arb;1299 Juizado de Arb
Madurai 78.12 9.92|1275 Reino Pan;1287 Reino Pan;1299 Reino Pan
Samarcanda 66.97 39.65|1275 Canato de Cha;1287 Canato de Cha;1299 Canato de Cha
Calais 1.86 50.95|1275 Reino da Fra;1287 Reino da Fra;1299 Reino da Fra
Abbeville 1.83 50.1|1275 Ponthieu;1287 Ponthieu;1299 Ponthieu
Perpignan 2.9 42.7|1275 Reino de Maiorca;1287 Reino de Maiorca;1299 Reino de Maiorca
Mostar 17.81 43.34|1275 Reino da Sér;1287 Reino da Sér;1299 Reino da Sér
Bursa 29.06 40.18|1275 Império Biz;1287 Império Biz;1299 Império Biz
Płock 19.7 52.55|1275 Ducado da Mas;1287 Ducado da Mas;1299 Ducado da Mas
Lausana_Moudon 6.8 46.67|1275 Baronia de Vaud;1287 Baronia de Vaud;1299 Baronia de Vaud
Bruxelas 4.35 50.85|1275 Ducado de Brabante (Jo;1287 Ducado de Brabante (Jo;1299 Ducado de Brabante (Jo
Świdnica 16.49 50.84|1275 Ducado de Świd;1287 Ducado de Świd;1299 Ducado de Świd
Freiburg 7.85 48.0|1275 Condado de Fre;1287 Condado de Fre;1299 Condado de Fre
Zurique 8.65 47.4|1275 Cidade Livre;1287 Cidade Livre;1299 Cidade Livre
Lüneburg 10.41 53.25|1275 Principado de Lün;1287 Principado de Lün;1299 Principado de Lün
Schwerin 11.41 53.63|1275 Condado de Schw;1287 Condado de Schw;1299 Condado de Schw
Arnsberg 8.08 51.4|1275 Condado de Arn;1287 Condado de Arn;1299 Condado de Arn
Bergen 5.33 60.39|1275 Reino da Noruega (Mag;1287 Reino da Noruega (Mag;1299 Reino da Noruega (Mag
Visby 18.3 57.63|1275 Reino da Suécia;1287 Reino da Suécia;1299 Reino da Suécia
Gênova 8.93 44.41|1275 República de Gên;1287 República de Gên;1299 República de Gên
Pavia 9.16 45.19|1275 Pavia;1287 Pavia;1299 Pavia
Forlì 12.04 44.22|1275 Forlì;1287 Forlì;1299 Forlì
Viterbo 12.11 42.42|1275 Viterbo e;1287 Viterbo e;1299 Viterbo e
Volterra 10.86 43.4|1275 Comuna de Vol;1287 Comuna de Vol;1299 Comuna de Vol
Trieste 13.77 45.65|1275 Comuna de Tri;1287 Comuna de Tri;1299 Comuna de Tri
Barcelona 2.17 41.39|1275 Coroa de Ara;1287 Coroa de Ara;1299 Coroa de Ara
Sevilha -5.98 37.39|1275 Coroa de Cas;1287 Coroa de Cas;1299 Coroa de Cas
Ronda -5.17 36.74|1275 Sultanato Mer;1287 Sultanato Mer;1299 Sultanato Mer
Vidin 22.87 43.99|1275 Império Búl;1287 Império Búl;1299 Império Búl
Belgrado_Kragujevac 20.92 44.01|1275 Império Sér;1287 Império Sér;1299 Império Sér
Vlorë 19.49 40.47|1275 Império Sér;1287 Império Sér;1299 Império Sér
Edirne 26.55 41.68|1275 Império Biz;1287 Império Biz;1299 Império Biz
Bucareste 26.1 44.43|1275 Principado da Val;1287 Principado da Val;1299 Principado da Val
Suceava 26.25 47.65|1275 Moldávia (mar;1287 Moldávia (mar;1299 Moldávia (mar
Kiev 30.52 50.45|1275 Principado de Kie;1287 Principado de Kie;1299 Principado de Kie
Chernihiv 31.29 51.5|1275 Chernigov;1287 Chernigov;1299 Chernigov
Briansk 34.36 53.24|1275 Principado de Bri;1287 Principado de Bri;1299 Principado de Bri
Moscou 37.62 55.75|1275 Grão-Principado de Mos;1287 Grão-Principado de Mos;1299 Grão-Principado de Mos
Sarai 47.0 47.2|1275 Horda de Ouro;1287 Horda de Ouro;1299 Horda de Ouro
Azov 39.42 47.11|1275 Horda de Ouro;1287 Horda de Ouro;1299 Horda de Ouro
Urgench 59.14 42.33|1275 Horda de Ouro;1287 Horda de Ouro;1299 Horda de Ouro
Ancara 32.86 39.93|1275 Sultanato de Ere;1287 Sultanato de Ere;1299 Sultanato de Ere
Sis_Kozan 35.81 37.45|1275 Reino Armênio;1287 Reino Armênio;1299 Reino Armênio
Kerman 57.08 30.28|1275 Yazd e;1287 Yazd e;1299 Yazd e
Gorgan 54.43 36.84|1275 Khorasan;1287 Khorasan;1299 Khorasan
Sonargaon_Daca 90.4 23.75|1275 Bengala ori;1287 Bengala ori;1299 Bengala ori
Pandua_Gaur 88.13 24.95|1275 Bengala oci;1287 Bengala oci;1299 Bengala oci
Kanchipuram 79.7 12.83|1275 Tondaim;1287 Tondaim;1299 Tondaim
Thatta 67.92 24.75|1275 Sind (din;1287 Sind (din;1299 Sind (din
Ayutthaya_Suphan 100.12 14.47|1275 Reino de Sup;1287 Reino de Sup;1299 Reino de Sup
Lopburi 100.65 14.8|1275 Reino de Lav;1287 Reino de Lav;1299 Reino de Lav
Pinya_Ava 96.0 21.75|1275 Reino de Pin;1287 Reino de Pin;1299 Reino de Pin
Monywa 95.14 22.11|1275 Reino de Sag;1287 Reino de Sag;1299 Reino de Sag
Xian 108.94 34.27|1275 Império Yuan;1287 Império Yuan;1299 Império Yuan
Lhasa 91.1 29.65|1275 Tibete (Sak;1287 Tibete (Sak;1299 Tibete (Sak
Kaesong 126.55 37.97|1275 Reino de Goryeo;1287 Reino de Goryeo;1299 Reino de Goryeo
Hamhung 127.54 39.92|1275 Império Yuan;1287 Império Yuan;1299 Império Yuan
Fez -5.0 34.03|1275 Sultanato Mer;1287 Sultanato Mer;1299 Sultanato Mer
Trípoli 13.18 32.85|1275 Trípoli (Banu Th;1287 Trípoli (Banu Th;1299 Trípoli (Banu Th
Dongola 30.48 19.17|1275 Makúria;1287 Makúria;1299 Makúria
Timbuctu -3.0 16.77|1275 Império do Mali;1287 Império do Mali;1299 Império do Mali
Tenochtitlan -99.13 19.43|1275 *;1287 *;1299 *
Kunming 102.71 25.04|1275 Império Yuan;1287 Império Yuan;1299 Império Yuan
Brest -4.49 48.39|1275 Brest (Ing;1287 Brest (Ing;1299 Brest (Ing
Besançon_Dole 5.49 47.1|1275 Artois e;1287 Artois e;1299 Artois e
Arnhem 5.91 51.98|1275 Ducado de Gueldres;1287 Ducado de Gueldres;1299 Ducado de Gueldres
Jülich 6.36 50.92|1275 Ducado de Jül;1287 Ducado de Jül;1299 Ducado de Jül
Brno 16.61 49.2|1275 Margraviato da Mor;1287 Margraviato da Mor;1299 Margraviato da Mor
Graz 15.44 47.07|1275 Terras dos Hab;1287 Terras dos Hab;1299 Terras dos Hab
Erfurt_Gota 10.71 50.95|1275 Turíngia e;1287 Turíngia e;1299 Turíngia e
Malmö 13.0 55.6|1275 Castelos;1287 Castelos;1299 Castelos
Lochmaben -3.44 55.13|1275 Reino da Ing;1287 Reino da Ing;1299 Reino da Ing
Verona 11.0 45.44|1275 Senhorio de Ver;1287 Senhorio de Ver;1299 Senhorio de Ver
Belluno 12.21 46.14|1275 Terras dos Hab;1287 Terras dos Hab;1299 Terras dos Hab
Pisa 10.4 43.72|1275 República de Pisa;1287 República de Pisa;1299 República de Pisa
Siena 11.33 43.32|1275 República de Siena;1287 República de Siena;1299 República de Siena
Perugia 12.39 43.11|1275 Comuna de Per;1287 Comuna de Per;1299 Comuna de Per
Corte 9.15 42.31|1275 Córsega;1287 Córsega;1299 Córsega
Nice 7.27 43.7|1275 Condado da Prov;1287 Condado da Prov;1299 Condado da Prov
Varna 27.91 43.21|1275 Despotado da Dob;1287 Despotado da Dob;1299 Despotado da Dob
Sófia 23.32 42.7|1275 Czarado da Bul;1287 Czarado da Bul;1299 Czarado da Bul
Prilep 21.55 41.35|1275 Reino de Pri;1287 Reino de Pri;1299 Reino de Pri
Pristina 21.17 42.67|1275 Terras dos Bra;1287 Terras dos Bra;1299 Terras dos Bra
Kruševac 21.33 43.58|1275 Principado da Sérvia (Laz;1287 Principado da Sérvia (Laz;1299 Principado da Sérvia (Laz
Tessalônica 22.95 40.64|1275 Império Biz;1287 Império Biz;1299 Império Biz
Corfu 19.88 39.6|1275 Reino de Nápoles;1287 Reino de Nápoles;1299 Reino de Nápoles
Kayseri 35.48 38.72|1275 Sultanato de Ere;1287 Sultanato de Ere;1299 Sultanato de Ere
Smolensk 32.05 54.78|1275 Principado de Smo;1287 Principado de Smo;1299 Principado de Smo
Nizhny_Novgorod 44.0 56.32|1275 Principado de Niz;1287 Principado de Niz;1299 Principado de Niz
Astracã_Sarai 47.0 47.2|1275 Horda;1287 Horda;1299 Horda
Herat 62.2 34.35|1275 Herat (din;1287 Herat (din;1299 Herat (din
Sabzevar 57.68 36.21|1275 Sarbad;1287 Sarbad;1299 Sarbad
Goa 73.9 15.4|1275 Sultanato Bah;1287 Sultanato Bah;1299 Sultanato Bah
Yoshino 135.86 34.36|1275 Corte do Sul;1287 Corte do Sul;1299 Corte do Sul
Hanói 105.85 21.03|1275 Đại Việt (dinastia Tr;1287 Đại Việt (dinastia Tr;1299 Đại Việt (dinastia Tr
Singapura 103.85 1.29|1275 Reino de Sin;1287 Reino de Sin;1299 Reino de Sin
Marraquexe -8.0 31.63|1275 Marraquexe (Abd;1287 Marraquexe (Abd;1299 Marraquexe (Abd
Rouen 1.1 49.44|1275 Reino da Fra;1287 Reino da Fra;1299 Reino da Fra
Orléans 1.9 47.9|1275 Reino da Fra;1287 Reino da Fra;1299 Reino da Fra
Haia 4.31 52.08|1275 Holanda, Zelândia e Hainaut (W;1287 Holanda, Zelândia e Hainaut (W;1299 Holanda, Zelândia e Hainaut (W
Harlech -4.11 52.86|1275 Reino da Ing;1287 Reino da Ing;1299 Reino da Ing
Wittenberg 12.65 51.87|1275 Eleitorado da Sax;1287 Eleitorado da Sax;1299 Eleitorado da Sax
Dresden 13.74 51.05|1275 Margraviato de Mei;1287 Margraviato de Mei;1299 Margraviato de Mei
Kaunas 23.9 54.9|1275 Grão-Ducado da Lit;1287 Grão-Ducado da Lit;1299 Grão-Ducado da Lit
Udine 13.24 46.06|1275 Patriarcado de Aqu;1287 Patriarcado de Aqu;1299 Patriarcado de Aqu
Salônica 22.95 40.63|1275 Império Oto;1287 Império Oto;1299 Império Oto
Alepo 37.16 36.2|1275 Síria (camp;1287 Síria (camp;1299 Síria (camp
Malaca 102.25 2.2|1275 Chefias mal;1287 Chefias mal;1299 Chefias mal
Sukhothai 99.8 17.0|1275 Reino de Suk;1287 Reino de Suk;1299 Reino de Suk
Texcoco -98.88 19.51|1275 Acolhuacan;1287 Acolhuacan;1299 Acolhuacan
Sassari 8.56 40.73|1275 Julgado;1287 Julgado;1299 Julgado
Alghero 8.32 40.56|1275 Coroa de Ara;1287 Coroa de Ara;1299 Coroa de Ara
Reims 4.03 49.25|1275 França (Hen;1287 França (Hen;1299 França (Hen
Le_Mans .2 48.0|1275 França (Hen;1287 França (Hen;1299 França (Hen
Amiens 2.3 49.89|1275 França (Hen;1287 França (Hen;1299 França (Hen
Ingolstadt 11.42 48.76|1275 Ducado da Baviera-Ing;1287 Ducado da Baviera-Ing;1299 Ducado da Baviera-Ing
Ravena 12.2 44.42|1275 Senhorio de Rav;1287 Senhorio de Rav;1299 Senhorio de Rav
Mistra 22.37 37.07|1275 Despotado da Mor;1287 Despotado da Mor;1299 Despotado da Mor
Krujë 19.79 41.51|1275 Império Oto;1287 Império Oto;1299 Império Oto
İzmir 27.14 38.42|1275 Beilhique de Ayd;1287 Beilhique de Ayd;1299 Beilhique de Ayd
Cazã 49.1 55.79|1275 Horda de;1287 Horda de;1299 Horda de
Baçorá 47.8 30.48|1275 Jalaíridas;1287 Jalaíridas;1299 Jalaíridas
Multan 71.45 30.2|1275 Sultanato de Délhi (din;1287 Sultanato de Délhi (din;1299 Sultanato de Délhi (din
Cuttack 85.88 20.46|1275 Reino dos Gan;1287 Reino dos Gan;1299 Reino dos Gan
Jaffna 80.02 9.67|1275 Reino de Jaf;1287 Reino de Jaf;1299 Reino de Jaf
Mayapan -89.46 20.63|1275 Liga de May;1287 Liga de May;1299 Liga de May
Cusco -71.97 -13.52|1275 Reino de Cus;1287 Reino de Cus;1299 Reino de Cus
Calcídia 23.6 38.46|1275 República de Ven;1287 República de Ven;1299 República de Ven
Mitilene 26.55 39.1|1275 Senhorio de Les;1287 Senhorio de Les;1299 Senhorio de Les
Trebizonda 39.72 41.0|1275 Império de Tre;1287 Império de Tre;1299 Império de Tre
Sinope 35.08 41.97|1275 Beilhique de Can;1287 Beilhique de Can;1299 Beilhique de Can
Alanya 32.0 36.55|1275 Beilhique de Ala;1287 Beilhique de Ala;1299 Beilhique de Ala
Jajce 17.27 44.34|1275 Reino da Bós;1287 Reino da Bós;1299 Reino da Bós
Caffa 35.38 45.03|1275 Gazária;1287 Gazária;1299 Gazária
Mangup 33.81 44.6|1275 Principado de The;1287 Principado de The;1299 Principado de The
Kilia 29.26 45.45|1275 Principado da Val;1287 Principado da Val;1299 Principado da Val
Yaroslavl 39.89 57.63|1275 Principado de Yar;1287 Principado de Yar;1299 Principado de Yar
Rostov 39.41 57.19|1275 Principado de Ros;1287 Principado de Ros;1299 Principado de Ros
Novgorod 31.27 58.52|1275 República de Nov;1287 República de Nov;1299 República de Nov
Chojnice 17.56 53.7|1275 Estado da Ord;1287 Estado da Ord;1299 Estado da Ord
Malbork 19.03 54.04|1275 Estado da Ord;1287 Estado da Ord;1299 Estado da Ord
Königsberg 20.51 54.71|1275 Estado da Ord;1287 Estado da Ord;1299 Estado da Ord
Celje 15.27 46.23|1275 Condado de Cil;1287 Condado de Cil;1299 Condado de Cil
Kiel 10.13 54.32|1275 Schleswig;1287 Schleswig;1299 Schleswig
Kirkwall -2.96 58.98|1275 Dinamarca;1287 Dinamarca;1299 Dinamarca
Bayonne -1.47 43.49|1275 Guiena;1287 Guiena;1299 Guiena
Auch .58 43.65|1275 Condado de Arm;1287 Condado de Arm;1299 Condado de Arm
Perpinhã 2.9 42.7|1275 Coroa de Ara;1287 Coroa de Ara;1299 Coroa de Ara
Tânger -5.81 35.77|1275 Sultanato Mer;1287 Sultanato Mer;1299 Sultanato Mer
Cesena 12.24 44.14|1275 Senhorio de Ces;1287 Senhorio de Ces;1299 Senhorio de Ces
Famagusta 33.94 35.12|1275 Famagusta;1287 Famagusta;1299 Famagusta
Tbilisi 44.8 41.72|1275 Reino da Geó;1287 Reino da Geó;1299 Reino da Geó
Junagadh 70.46 21.52|1275 Junagadh;1287 Junagadh;1299 Junagadh
Quy Nhơn 109.0 13.85|1275 Champa;1287 Champa;1299 Champa
Taizz 44.02 13.58|1275 Sultanato Ras;1287 Sultanato Ras;1299 Sultanato Ras
Tombuctu -3.0 16.77|1275 Tuaregues;1287 Tuaregues;1299 Tuaregues
Djenné -4.55 13.9|1275 Reino de Dje;1287 Reino de Dje;1299 Reino de Dje
Tlaxcala -98.24 19.32|1275 Tlax;1287 Tlax;1299 Tlax
Breslávia 17.03 51.11|1275 Reino da Boêmia;1287 Reino da Boêmia;1299 Reino da Boêmia
Nancy 6.18 48.69|1275 Ducado da Lorena;1287 Ducado da Lorena;1299 Ducado da Lorena
Toro -5.39 41.52|1275 Coroa de Castela;1287 Coroa de Castela;1299 Coroa de Castela
Nicósia 33.36 35.17|1275 *Reino de Chipre (Lusignan);1287 *Reino de Chipre (Lusignan);1299 *Reino de Chipre (Lusignan)
Vijaya 109.05 13.9|1275 Champa;1287 Champa;1299 Champa
Taraz 71.4 42.9|1275 Mogulistão;1287 Mogulistão;1299 Mogulistão
Oujda -1.9 34.68|1275 Sultanato Merínida;1287 Sultanato Merínida;1299 Sultanato Merínida
Zaqatala 46.65 41.62|1275 Reino da Geórgia;1287 Reino da Geórgia;1299 Reino da Geórgia
Cherdyn 56.48 60.4|1275 Grande Perm;1287 Grande Perm;1299 Grande Perm
Sudak 34.97 44.85|1275 Gazária (colônias genovesas);1287 Gazária (colônias genovesas);1299 Gazária (colônias genovesas)
Balaklava 33.6 44.52|1275 Gazária (colônias genovesas);1287 Gazária (colônias genovesas);1299 Gazária (colônias genovesas)
Kerch 36.47 45.35|1275 Gazária (colônias genovesas);1287 Gazária (colônias genovesas);1299 Gazária (colônias genovesas)
Merv 62.0 37.66|1275 Sultanato Tim;1287 Sultanato Tim;1299 Sultanato Tim
Veliky_Ustyug 46.3 60.76|1275 Ustyug (Dmitri Shemyaka);1287 Ustyug (Dmitri Shemyaka);1299 Ustyug (Dmitri Shemyaka)
Kandahar 65.71 31.61|1275 Sultanato Timúrida de Herat;1287 Sultanato Timúrida de Herat;1299 Sultanato Timúrida de Herat
Bukhara 64.42 39.77|1275 Samarcanda (timúrida Abdullah);1287 Samarcanda (timúrida Abdullah);1299 Samarcanda (timúrida Abdullah)
Tasquente 69.28 41.31|1275 Samarcanda (timúrida Abdullah);1287 Samarcanda (timúrida Abdullah);1299 Samarcanda (timúrida Abdullah)
Hami 93.51 42.83|1275 Mogulistão;1287 Mogulistão;1299 Mogulistão
Tashkent 69.25 41.3|1275 Samarcanda (timúrida Abdullah);1287 Samarcanda (timúrida Abdullah);1299 Samarcanda (timúrida Abdullah)
Bucara 64.42 39.77|1275 Samarcanda (timúrida Abdullah);1287 Samarcanda (timúrida Abdullah);1299 Samarcanda (timúrida Abdullah)
Yverdon 6.64 46.78|1275 Ducado de Saboia;1287 Ducado de Saboia;1299 Ducado de Saboia
Venlo 6.17 51.37|1275 Estado Borgonhês (Filipe, o Bom);1287 Estado Borgonhês (Filipe, o Bom);1299 Estado Borgonhês (Filipe, o Bom)
Bautzen 14.42 51.18|1275 Reino da Boêmia;1287 Reino da Boêmia;1299 Reino da Boêmia
Demak 110.64 -6.89|1275 Império Majapahit;1287 Império Majapahit;1299 Império Majapahit
Antuérpia 4.4 51.22|1275 Estado Borgonhês (Filipe, o Bom);1287 Estado Borgonhês (Filipe, o Bom);1299 Estado Borgonhês (Filipe, o Bom)
Cambrai 3.24 50.18|1275 Estado Borgonhês (Filipe, o Bom);1287 Estado Borgonhês (Filipe, o Bom);1299 Estado Borgonhês (Filipe, o Bom)
Breda_NL 4.78 51.59|1275 Estado Borgonhês (Filipe, o Bom);1287 Estado Borgonhês (Filipe, o Bom);1299 Estado Borgonhês (Filipe, o Bom)
Amsterdã 4.9 52.37|1275 Estado Borgonhês (Filipe, o Bom);1287 Estado Borgonhês (Filipe, o Bom);1299 Estado Borgonhês (Filipe, o Bom)
Semarang 110.42 -7.1|1275 Império Majapahit;1287 Império Majapahit;1299 Império Majapahit
Bergen_op_Zoom 4.29 51.49|1275 Estado Borgonhês (Filipe, o Bom);1287 Estado Borgonhês (Filipe, o Bom);1299 Estado Borgonhês (Filipe, o Bom)
Yogyakarta 110.36 -7.8|1275 Império Majapahit;1287 Império Majapahit;1299 Império Majapahit
Bois-le-Duc 5.3 51.69|1275 Estado Borgonhês (Filipe, o Bom);1287 Estado Borgonhês (Filipe, o Bom);1299 Estado Borgonhês (Filipe, o Bom)
Montmédy 5.37 49.52|1275 Estado Borgonhês (Filipe, o Bom);1287 Estado Borgonhês (Filipe, o Bom);1299 Estado Borgonhês (Filipe, o Bom)
Ypres 2.88 50.85|1275 Estado Borgonhês (Filipe, o Bom);1287 Estado Borgonhês (Filipe, o Bom);1299 Estado Borgonhês (Filipe, o Bom)
Odawara 139.15 35.26|1275 *Japão (xogunato Ashikaga);1287 *Japão (xogunato Ashikaga);1299 *Japão (xogunato Ashikaga)
Van 43.38 38.5|1275 Qara Qoyunlu (Ovelha Negra);1287 Qara Qoyunlu (Ovelha Negra);1299 Qara Qoyunlu (Ovelha Negra)
Mashhad 59.6 36.3|1275 Sultanato Tim;1287 Sultanato Tim;1299 Sultanato Tim
Erevan 44.51 40.18|1275 Qara Qoyunlu (Ovelha Negra);1287 Qara Qoyunlu (Ovelha Negra);1299 Qara Qoyunlu (Ovelha Negra)
Cabul 69.17 34.53|1275 Sultanato Timúrida de Herat;1287 Sultanato Timúrida de Herat;1299 Sultanato Timúrida de Herat
Balkh 66.9 36.76|1275 Sultanato Tim;1287 Sultanato Tim;1299 Sultanato Tim
Samarkand 66.96 39.65|1275 Samarcanda;1287 Samarcanda;1299 Samarcanda
Andijan 72.34 40.78|1275 Samarcanda (timúrida Abdullah);1287 Samarcanda (timúrida Abdullah);1299 Samarcanda (timúrida Abdullah)
Áden 45.03 12.79|1275 Sultanato Rassúlida do Iêmen;1287 Sultanato Rassúlida do Iêmen;1299 Sultanato Rassúlida do Iêmen
Zabid 43.32 14.2|1275 Sultanato Rassúlida do Iêmen;1287 Sultanato Rassúlida do Iêmen;1299 Sultanato Rassúlida do Iêmen
Aden 45.03 12.79|1275 Sultanato Rassúlida do Iêmen;1287 Sultanato Rassúlida do Iêmen;1299 Sultanato Rassúlida do Iêmen
Moca 43.25 13.32|1275 Sultanato Rassúlida do Iêmen;1287 Sultanato Rassúlida do Iêmen;1299 Sultanato Rassúlida do Iêmen
Kirkuk 44.39 35.47|1275 Qara Qoyunlu (Ovelha Negra);1287 Qara Qoyunlu (Ovelha Negra);1299 Qara Qoyunlu (Ovelha Negra)
Erivã 44.51 40.18|1275 Qara Qoyunlu (Ovelha Negra);1287 Qara Qoyunlu (Ovelha Negra);1299 Qara Qoyunlu (Ovelha Negra)
Kapan 46.41 39.2|1275 Qara Qoyunlu (Ovelha Negra);1287 Qara Qoyunlu (Ovelha Negra);1299 Qara Qoyunlu (Ovelha Negra)
Tóquio 139.69 35.69|1275 *Japão (xogunato Ashikaga);1287 *Japão (xogunato Ashikaga);1299 *Japão (xogunato Ashikaga)
Ardabil 48.29 38.25|1275 Qara Qoyunlu (Ovelha Negra);1287 Qara Qoyunlu (Ovelha Negra);1299 Qara Qoyunlu (Ovelha Negra)
Klaipėda 21.13 55.71|1275 Estado da Ordem Teutônica;1287 Estado da Ordem Teutônica;1299 Estado da Ordem Teutônica
Teerã 51.40 35.69|1275 Pérsia central (timúrida Muhammad);1287 Pérsia central (timúrida Muhammad);1299 Pérsia central (timúrida Muhammad)
Hetauda 85.03 27.43|1275 Chefias do Terai central (Nepal);1287 Chefias do Terai central (Nepal);1299 Chefias do Terai central (Nepal)
Saluzzo 7.49 44.65|1275 Marquesado de Sal;1287 Marquesado de Sal;1299 Marquesado de Sal
Shaki 47.17 41.2|1275 Shaki (senhores locais);1287 Shaki (senhores locais);1299 Shaki (senhores locais)
Kediri 112.01 -7.82|1275 Império Majapahit;1287 Império Majapahit;1299 Império Majapahit
Arzila -6.03 35.46|1275 Sultanato Merínida;1287 Sultanato Merínida;1299 Sultanato Merínida
Gifu 136.76 35.42|1275 *Japão (xogunato Ashikaga);1287 *Japão (xogunato Ashikaga);1299 *Japão (xogunato Ashikaga)
Bharatpur 77.49 27.22|1275 Sultanato de Délhi (dinastia Sayyid);1287 Sultanato de Délhi (dinastia Sayyid);1299 Sultanato de Délhi (dinastia Sayyid)
Delhi 77.21 28.65|1275 Sultanato de Délhi (dinastia Sayyid);1287 Sultanato de Délhi (dinastia Sayyid);1299 Sultanato de Délhi (dinastia Sayyid)
Agra 78.02 27.18|1275 Sultanato de Délhi (dinastia Sayyid);1287 Sultanato de Délhi (dinastia Sayyid);1299 Sultanato de Délhi (dinastia Sayyid)
Bareilly 79.42 28.36|1275 Sultanato de Délhi (dinastia Sayyid);1287 Sultanato de Délhi (dinastia Sayyid);1299 Sultanato de Délhi (dinastia Sayyid)
Rampur 79.03 28.81|1275 Sultanato de Délhi (dinastia Sayyid);1287 Sultanato de Délhi (dinastia Sayyid);1299 Sultanato de Délhi (dinastia Sayyid)
Patiala 76.39 30.34|1275 Punjab (Bahlul Lodi);1287 Punjab (Bahlul Lodi);1299 Punjab (Bahlul Lodi)
Surabaya 112.74 -7.26|1275 Império Majapahit;1287 Império Majapahit;1299 Império Majapahit
Pilsen 13.38 49.75|1275 Reino da Boêmia;1287 Reino da Boêmia;1299 Reino da Boêmia
Salé -6.8 34.04|1275 Sultanato Merínida;1287 Sultanato Merínida;1299 Sultanato Merínida
Tétouan -5.4 35.55|1275 Sultanato Merínida;1287 Sultanato Merínida;1299 Sultanato Merínida
Rabat -6.83 34.0|1275 Sultanato Merínida;1287 Sultanato Merínida;1299 Sultanato Merínida
Mehdia -6.65 34.26|1275 Sultanato Merínida;1287 Sultanato Merínida;1299 Sultanato Merínida
Malang 112.63 -7.98|1275 Império Majapahit;1287 Império Majapahit;1299 Império Majapahit
Surabaia 112.7 -7.3|1275 Império Majapahit;1287 Império Majapahit;1299 Império Majapahit
Kulmbach 11.45 50.11|1275 Margraviato de Brandemburgo-Kulm;1287 Margraviato de Brandemburgo-Kulm;1299 Margraviato de Brandemburgo-Kulm
Kyoto 135.77 35.01|1275 *Japão (xogunato Ashikaga);1287 *Japão (xogunato Ashikaga);1299 *Japão (xogunato Ashikaga)
Yamaguchi 131.47 34.18|1275 *Japão (xogunato Ashikaga);1287 *Japão (xogunato Ashikaga);1299 *Japão (xogunato Ashikaga)
Nagoya 136.9 35.18|1275 *Japão (xogunato Ashikaga);1287 *Japão (xogunato Ashikaga);1299 *Japão (xogunato Ashikaga)
Fukui 136.22 36.06|1275 *Japão (xogunato Ashikaga);1287 *Japão (xogunato Ashikaga);1299 *Japão (xogunato Ashikaga)
Shizuoka 138.38 34.98|1275 *Japão (xogunato Ashikaga);1287 *Japão (xogunato Ashikaga);1299 *Japão (xogunato Ashikaga)
Matsue 133.05 35.47|1275 *Japão (xogunato Ashikaga);1287 *Japão (xogunato Ashikaga);1299 *Japão (xogunato Ashikaga)
Moers 6.63 51.45|1275 Condado de Moers;1287 Condado de Moers;1299 Condado de Moers
Bayreuth 11.58 49.95|1275 Margraviato de Brandemburgo-Kulmbach;1287 Margraviato de Brandemburgo-Kulmbach;1299 Margraviato de Brandemburgo-Kulmbach
Elbląg 19.4 54.15|1275 Estado da Ordem Teutônica;1287 Estado da Ordem Teutônica;1299 Estado da Ordem Teutônica
Tobolsk 68.25 58.2|1275 Canato de Tiumen (Abu'l-Khayr);1287 Canato de Tiumen (Abu'l-Khayr);1299 Canato de Tiumen (Abu'l-Khayr)
Kagoshima 130.56 31.6|1275 *Japão (xogunato Ashikaga);1287 *Japão (xogunato Ashikaga);1299 *Japão (xogunato Ashikaga)
Emden 7.21 53.37|1275 Frísia Oriental (casa Cirksena);1287 Frísia Oriental (casa Cirksena);1299 Frísia Oriental (casa Cirksena)
Inverness -4.25 57.47|1275 Senhorio das Ilhas (MacDonald);1287 Senhorio das Ilhas (MacDonald);1299 Senhorio das Ilhas (MacDonald)
Nha_Trang 109.17 12.25|1275 Champa;1287 Champa;1299 Champa
Chittagong 91.83 22.35|1275 Sultanato de Bengala (dinastia Ilyas Sha;1287 Sultanato de Bengala (dinastia Ilyas Sha;1299 Sultanato de Bengala (dinastia Ilyas Sha
Podgorica 19.26 42.44|1275 Despotado da Sérvia;1287 Despotado da Sérvia;1299 Despotado da Sérvia
Turku 22.27 60.45|1275 Reino da Suécia (Carlos Knutsson);1287 Reino da Suécia (Carlos Knutsson);1299 Reino da Suécia (Carlos Knutsson)
Helsinque 24.94 60.17|1275 Reino da Suécia (Carlos Knutsson);1287 Reino da Suécia (Carlos Knutsson);1299 Reino da Suécia (Carlos Knutsson)
Savonlinna 28.88 61.87|1275 Reino da Suécia (Carlos Knutsson);1287 Reino da Suécia (Carlos Knutsson);1299 Reino da Suécia (Carlos Knutsson)
Kragujevac 20.92 44.02|1275 Despotado da Sérvia;1287 Despotado da Sérvia;1299 Despotado da Sérvia
Petropavl 69.15 54.0|1275 Canato Uzbeque (Abu'l-Khayr);1287 Canato Uzbeque (Abu'l-Khayr);1299 Canato Uzbeque (Abu'l-Khayr)
Aktobe 57.2 50.28|1275 Canato Uzbeque (Abu'l-Khayr);1287 Canato Uzbeque (Abu'l-Khayr);1299 Canato Uzbeque (Abu'l-Khayr)
Kyzylorda 65.5 44.85|1275 Canato Uzbeque (Abu'l-Khayr);1287 Canato Uzbeque (Abu'l-Khayr);1299 Canato Uzbeque (Abu'l-Khayr)
Baikonur 63.38 45.98|1275 Canato Uzbeque (Abu'l-Khayr);1287 Canato Uzbeque (Abu'l-Khayr);1299 Canato Uzbeque (Abu'l-Khayr)
Istambul 28.98 41.01|1275 Império Bizantino;1287 Império Bizantino;1299 Império Bizantino
Kutaisi 42.7 42.25|1275 Reino da Geórgia;1287 Reino da Geórgia;1299 Reino da Geórgia
Jolo 121.0 6.05|1275 *Reinos e sultanatos locais;1287 *Reinos e sultanatos locais;1299 *Reinos e sultanatos locais
Tver 35.9 56.86|1275 Grão-Principado de Tve;1287 Grão-Principado de Tve;1299 Grão-Principado de Tve
Vyatka 49.66 58.6|1275 Terra de Vya;1287 Terra de Vya;1299 Terra de Vya
Pskov 28.33 57.82|1275 República de Psk;1287 República de Psk;1299 República de Psk
Riazã 39.72 54.62|1275 Grão-Principado de Ria;1287 Grão-Principado de Ria;1299 Grão-Principado de Ria
Akkerman 30.35 46.2|1275 Principado da Mol;1287 Principado da Mol;1299 Principado da Mol
Lienz 12.77 46.83|1275 Condado de Gor;1287 Condado de Gor;1299 Condado de Gor
Buda 19.04 47.5|1275 Reino da Hun;1287 Reino da Hun;1299 Reino da Hun
Stuttgart 9.18 48.78|1275 Condado de Wür;1287 Condado de Wür;1299 Condado de Wür
Islay -6.2 55.75|1275 Senhorio das;1287 Senhorio das;1299 Senhorio das
Aix 5.45 43.53|1275 Condado da Pro;1287 Condado da Pro;1299 Condado da Pro
Burgos -3.7 42.34|1275 Coroa de Cas;1287 Coroa de Cas;1299 Coroa de Cas
Saragoça -0.88 41.65|1275 Coroa de Ara;1287 Coroa de Ara;1299 Coroa de Ara
Granada -3.6 37.18|1275 Emirado de Gra;1287 Emirado de Gra;1299 Emirado de Gra
Málaga -4.42 36.72|1275 Emirado de Gra;1287 Emirado de Gra;1299 Emirado de Gra
Las Palmas -15.45 28.1|1275 Canárias (gua;1287 Canárias (gua;1299 Canárias (gua
Tenerife -16.55 28.35|1275 Canárias (gua;1287 Canárias (gua;1299 Canárias (gua
Cremona 10.02 45.13|1275 Ducado de Milão (Sfo;1287 Ducado de Milão (Sfo;1299 Ducado de Milão (Sfo
Rovigo 11.79 45.07|1275 Ducado de;1287 Ducado de;1299 Ducado de
Rimini 12.57 44.06|1275 Senhorio de Rim;1287 Senhorio de Rim;1299 Senhorio de Rim
Otranto 18.49 40.15|1275 Reino de Náp;1287 Reino de Náp;1299 Reino de Náp
Lepanto 21.83 38.39|1275 República de Ven;1287 República de Ven;1299 República de Ven
Modon 21.7 36.85|1275 República de Ven;1287 República de Ven;1299 República de Ven
Cefalônia 20.55 38.2|1275 Condado Pal;1287 Condado Pal;1299 Condado Pal
Shkodër 19.51 42.07|1275 República de Ven;1287 República de Ven;1299 República de Ven
Cetinje 18.92 42.39|1275 Principado da Zet;1287 Principado da Zet;1299 Principado da Zet
Damasco 36.29 33.51|1275 Sultanato Mam;1287 Sultanato Mam;1299 Sultanato Mam
Kashgar 75.99 39.47|1275 Mogul;1287 Mogul;1299 Mogul
Jaunpur 82.68 25.75|1275 Sultanato de Jau;1287 Sultanato de Jau;1299 Sultanato de Jau
Bidar 77.52 17.91|1275 Sultanato Bah;1287 Sultanato Bah;1299 Sultanato Bah
Champaner 73.53 22.48|1275 Reino de Cham;1287 Reino de Cham;1299 Reino de Cham
Catmandu 85.32 27.71|1275 Reino Mal;1287 Reino Mal;1299 Reino Mal
Songhai 0.04 16.27|1275 Império Son;1287 Império Son;1299 Império Son
Tenochtitlán -99.13 19.43|1275 Império Ast;1287 Império Ast;1299 Império Ast
Bishkek 74.6 42.87|1275 Mogulistão;1287 Mogulistão;1299 Mogulistão
Yining 81.3 43.9|1275 Mogulistão;1287 Mogulistão;1299 Mogulistão
Derbent 48.29 42.06|1275 Xirvan;1287 Xirvan;1299 Xirvan
Leeuwarden 5.8 53.2|1275 Frísia (com;1287 Frísia (com;1299 Frísia (com
Cetinje 18.92 42.39|1275 Principado da Zeta;1287 Principado da Zeta;1299 Principado da Zeta
Samarinda 117.1 -0.5|1275 Reino de Kutai;1287 Reino de Kutai;1299 Reino de Kutai
Vladikavkaz 44.68 43.02|1275 Ossétia;1287 Ossétia;1299 Ossétia
Makhachkala 47.4 42.98|1275 Chechênia e Dag;1287 Chechênia e Dag;1299 Chechênia e Dag
Chania 24.02 35.5|1275 República de Veneza;1287 República de Veneza;1299 República de Veneza
Heraklion 25.14 35.33|1275 República de Veneza;1287 República de Veneza;1299 República de Veneza
Marib 45.32 15.46|1275 Tribos árabes;1287 Tribos árabes;1299 Tribos árabes
Voznesensk 31.33 47.57|1275 Campos Selvagens;1287 Campos Selvagens;1299 Campos Selvagens
Artvin 41.82 41.18|1275 Atabegado de Samtskhe;1287 Atabegado de Samtskhe;1299 Atabegado de Samtskhe
Batumi 41.68 41.62|1275 Principado da Gúria;1287 Principado da Gúria;1299 Principado da Gúria
Perm 56.25 58.0|1275 Bashkíria;1287 Bashkíria;1299 Bashkíria
Taghaza -5.0 23.6|1275 Tribos mouras;1287 Tribos mouras;1299 Tribos mouras
Finale 8.34 44.17|1275 Marquesado de Finale;1287 Marquesado de Finale;1299 Marquesado de Finale
Stavropol 42.0 45.05|1275 Grande Horda;1287 Grande Horda;1299 Grande Horda
Bela 66.3 26.23|1275 Chefias brahuis;1287 Chefias brahuis;1299 Chefias brahuis
Messina 15.55 38.19|1275 Coroa de Ara;1287 Coroa de Ara;1299 Coroa de Ara
Trapani 12.55 38.0|1275 Coroa de Ara;1287 Coroa de Ara;1299 Coroa de Ara
Bakhchisarai 33.86 44.75|1275 Canato da Cri;1287 Canato da Cri;1299 Canato da Cri
Budva 18.86 42.3|1275 República de Ven;1287 República de Ven;1299 República de Ven
Pau -0.37 43.3|1275 Béarn;1287 Béarn;1299 Béarn
Saint-Jean-Pied-de-Port -1.24 43.16|1275 Reino de Navarra;1287 Reino de Navarra;1299 Reino de Navarra
Brindisi 17.94 40.63|1275 Reino de Nápoles (dinastia de Aragão);1287 Reino de Nápoles (dinastia de Aragão);1299 Reino de Nápoles (dinastia de Aragão)
Patna 85.14 25.59|1275 Sultanato de Jaunpur (Sharqi);1287 Sultanato de Jaunpur (Sharqi);1299 Sultanato de Jaunpur (Sharqi)
Guwahati 91.74 26.14|1275 Reino de Kamata (Khen);1287 Reino de Kamata (Khen);1299 Reino de Kamata (Khen)
Kharkiv 36.23 49.99|1275 Grão-Ducado da Lituânia;1287 Grão-Ducado da Lituânia;1299 Grão-Ducado da Lituânia
Mortara 8.74 45.25|1275 Ducado de Milão (Sforza);1287 Ducado de Milão (Sforza);1299 Ducado de Milão (Sforza)
Alessandria 8.61 44.91|1275 Ducado de Milão (Sforza);1287 Ducado de Milão (Sforza);1299 Ducado de Milão (Sforza)
Novara 8.62 45.45|1275 Ducado de Milão (Sforza);1287 Ducado de Milão (Sforza);1299 Ducado de Milão (Sforza)
Vigevano 8.86 45.32|1275 Ducado de Milão (Sforza);1287 Ducado de Milão (Sforza);1299 Ducado de Milão (Sforza)
Cooch_Behar 89.45 26.32|1275 Reino de Kamata (Khen);1287 Reino de Kamata (Khen);1299 Reino de Kamata (Khen)
Sondrio 9.87 46.17|1275 Ducado de Milão (Sforza);1287 Ducado de Milão (Sforza);1299 Ducado de Milão (Sforza)
Hyderabad 78.47 17.38|1275 Sultanato Bahmânida;1287 Sultanato Bahmânida;1299 Sultanato Bahmânida
Hyderabad_Decão 78.47 17.38|1275 Sultanato Bahmânida;1287 Sultanato Bahmânida;1299 Sultanato Bahmânida
Bari 16.87 41.1|1275 Reino de Nápoles (dinastia de Aragão);1287 Reino de Nápoles (dinastia de Aragão);1299 Reino de Nápoles (dinastia de Aragão)
La_Valletta 14.43 35.89|1275 Coroa de Aragão;1287 Coroa de Aragão;1299 Coroa de Aragão
Weimar 11.33 50.98|1275 Landgraviato da Turíngia (Guilherme III);1287 Landgraviato da Turíngia (Guilherme III);1299 Landgraviato da Turíngia (Guilherme III)
Dhaka 90.41 23.81|1275 Sultanato de Bengala (dinastia Ilyas Sha;1287 Sultanato de Bengala (dinastia Ilyas Sha;1299 Sultanato de Bengala (dinastia Ilyas Sha
Dhaka_Gaur 88.14 25.0|1275 Sultanato de Bengala (dinastia Ilyas Sha;1287 Sultanato de Bengala (dinastia Ilyas Sha;1299 Sultanato de Bengala (dinastia Ilyas Sha
Daca 90.41 23.81|1275 Sultanato de Bengala (dinastia Ilyas Sha;1287 Sultanato de Bengala (dinastia Ilyas Sha;1299 Sultanato de Bengala (dinastia Ilyas Sha
Hooghly 88.39 22.9|1275 Sultanato de Bengala (dinastia Ilyas Sha;1287 Sultanato de Bengala (dinastia Ilyas Sha;1299 Sultanato de Bengala (dinastia Ilyas Sha
Prome 95.22 18.82|1275 Reino de Ava;1287 Reino de Ava;1299 Reino de Ava
Murshidabad 88.27 24.18|1275 Sultanato de Bengala (dinastia Ilyas Sha;1287 Sultanato de Bengala (dinastia Ilyas Sha;1299 Sultanato de Bengala (dinastia Ilyas Sha
Midnapore 87.32 22.42|1275 Sultanato de Bengala (dinastia Ilyas Sha;1287 Sultanato de Bengala (dinastia Ilyas Sha;1299 Sultanato de Bengala (dinastia Ilyas Sha
Altenburg 12.43 50.99|1275 Landgraviato da Turíngia (Guilherme III);1287 Landgraviato da Turíngia (Guilherme III);1299 Landgraviato da Turíngia (Guilherme III)
Gota 10.7 50.95|1275 Landgraviato da Turíngia (Guilherme III);1287 Landgraviato da Turíngia (Guilherme III);1299 Landgraviato da Turíngia (Guilherme III)
Farrukhabad 79.58 27.40|1275 Sultanato de Jaunpur (Sharqi);1287 Sultanato de Jaunpur (Sharqi);1299 Sultanato de Jaunpur (Sharqi)
Lucknow 80.95 26.85|1275 Sultanato de Jaunpur (Sharqi);1287 Sultanato de Jaunpur (Sharqi);1299 Sultanato de Jaunpur (Sharqi)
Benares 82.97 25.32|1275 Sultanato de Jaunpur (Sharqi);1287 Sultanato de Jaunpur (Sharqi);1299 Sultanato de Jaunpur (Sharqi)
Varanasi 83.0 25.32|1275 Sultanato de Jaunpur (Sharqi);1287 Sultanato de Jaunpur (Sharqi);1299 Sultanato de Jaunpur (Sharqi)
Dorogobuzh 33.3 54.91|1275 Grão-Ducado da Lituânia;1287 Grão-Ducado da Lituânia;1299 Grão-Ducado da Lituânia
Starodub 32.77 52.59|1275 Grão-Ducado da Lituânia;1287 Grão-Ducado da Lituânia;1299 Grão-Ducado da Lituânia
Baturyn 32.88 51.34|1275 Grão-Ducado da Lituânia;1287 Grão-Ducado da Lituânia;1299 Grão-Ducado da Lituânia
Hlukhiv 33.91 51.68|1275 Grão-Ducado da Lituânia;1287 Grão-Ducado da Lituânia;1299 Grão-Ducado da Lituânia
São_Petersburgo 30.35 59.93|1275 República de Novgorod;1287 República de Novgorod;1299 República de Novgorod
Merano 11.16 46.67|1275 Tirol e Áustria Anterior (Sigismundo);1287 Tirol e Áustria Anterior (Sigismundo);1299 Tirol e Áustria Anterior (Sigismundo)
Ahmadnagar 74.74 19.1|1275 Sultanato Bahmânida;1287 Sultanato Bahmânida;1299 Sultanato Bahmânida
Kuwait 47.98 29.37|1275 Costa do Cuaite (tribos árabes);1287 Costa do Cuaite (tribos árabes);1299 Costa do Cuaite (tribos árabes)
Port_of_Spain -61.51 10.65|1275 Povos indígenas;1287 Povos indígenas;1299 Povos indígenas
Cirebon 108.56 -6.71|1275 Reino da Sunda (Pajajaran);1287 Reino da Sunda (Pajajaran);1299 Reino da Sunda (Pajajaran)
Port-de-Paix -72.83 19.92|1275 Hispaniola (cacicados taínos);1287 Hispaniola (cacicados taínos);1299 Hispaniola (cacicados taínos)
Cap-Haïtien -72.2 19.76|1275 Hispaniola (cacicados taínos);1287 Hispaniola (cacicados taínos);1299 Hispaniola (cacicados taínos)
Porto_Príncipe -72.34 18.54|1275 Hispaniola (cacicados taínos);1287 Hispaniola (cacicados taínos);1299 Hispaniola (cacicados taínos)
Pune 73.86 18.52|1275 Sultanato Bahmânida;1287 Sultanato Bahmânida;1299 Sultanato Bahmânida
Nashik 73.79 20.0|1275 Sultanato Bahmânida;1287 Sultanato Bahmânida;1299 Sultanato Bahmânida
Raigad 73.44 18.23|1275 Sultanato Bahmânida;1287 Sultanato Bahmânida;1299 Sultanato Bahmânida
Porto_Longone 10.4 42.77|1275 Coroa de Aragão;1287 Coroa de Aragão;1299 Coroa de Aragão
Golmud 94.9 36.4|1275 Kokonor (tibetanos e mongóis locais);1287 Kokonor (tibetanos e mongóis locais);1299 Kokonor (tibetanos e mongóis locais)
Lefkada 20.7 38.75|1275 Condado Palatino de Cefalônia e Zacinto ;1287 Condado Palatino de Cefalônia e Zacinto ;1299 Condado Palatino de Cefalônia e Zacinto 
Urga 106.9 47.92|1275 Yuan do Norte (mongóis do norte);1287 Yuan do Norte (mongóis do norte);1299 Yuan do Norte (mongóis do norte)
Madri -3.7 40.42|1275 Coroa de Castela;1287 Coroa de Castela;1299 Coroa de Castela
Lêucade 20.7 38.83|1275 Condado Palatino de Cefalônia e Zacinto ;1287 Condado Palatino de Cefalônia e Zacinto ;1299 Condado Palatino de Cefalônia e Zacinto 
Mahón 4.26 39.88|1275 Coroa de Aragão;1287 Coroa de Aragão;1299 Coroa de Aragão
Orbetello 11.21 42.46|1275 Coroa de Aragão;1287 Coroa de Aragão;1299 Coroa de Aragão
Imotski 17.21 43.45|1275 Reino da Hungria;1287 Reino da Hungria;1299 Reino da Hungria
San_Sebastián -1.98 43.32|1275 Coroa de Castela;1287 Coroa de Castela;1299 Coroa de Castela
Sambalpur 83.97 21.47|1275 Reino de Patna (chauhans);1287 Reino de Patna (chauhans);1299 Reino de Patna (chauhans)
Balangir 83.49 20.72|1275 Reino de Patna (chauhans);1287 Reino de Patna (chauhans);1299 Reino de Patna (chauhans)
Nsawam -0.35 5.81|1275 Acãs de Akwamu (chefias);1287 Acãs de Akwamu (chefias);1299 Acãs de Akwamu (chefias)
Nagpur 79.09 21.15|1275 Chefias gonds de Deogarh;1287 Chefias gonds de Deogarh;1299 Chefias gonds de Deogarh
Katmandu 85.32 27.71|1275 Reino Malla (Yaksha Malla);1287 Reino Malla (Yaksha Malla);1299 Reino Malla (Yaksha Malla)
Kherson 32.61 46.64|1275 Campos Selvagens (estepe);1287 Campos Selvagens (estepe);1299 Campos Selvagens (estepe)
Santo_Domingo -69.9 18.48|1275 Hispaniola (cacicados taínos);1287 Hispaniola (cacicados taínos);1299 Hispaniola (cacicados taínos)
Varsóvia 21.01 52.23|1275 Ducado da Mas;1287 Ducado da Mas;1299 Ducado da Mas
Durazzo 19.46 41.33|1275 República de Ven;1287 República de Ven;1299 República de Ven
Faenza 11.88 44.29|1275 Faenza;1287 Faenza;1299 Faenza
Módena 10.93 44.65|1275 Ducado de;1287 Ducado de;1299 Ducado de
Pamplona -1.64 42.81|1275 Reino de Nav;1287 Reino de Nav;1299 Reino de Nav
Tournai 3.39 50.61|1275 Reino da França;1287 Reino da França;1299 Reino da França
Groninga 6.57 53.22|1275 Groninga e;1287 Groninga e;1299 Groninga e
Utrecht 5.12 52.09|1275 Principado-Bispado de Utr;1287 Principado-Bispado de Utr;1299 Principado-Bispado de Utr
Basileia 7.59 47.55|1275 Cidade Livre;1287 Cidade Livre;1299 Cidade Livre
Lugano 8.95 46.01|1275 Ducado de Milão;1287 Ducado de Milão;1299 Ducado de Milão
Kufstein 12.17 47.58|1275 Ducado da Baviera-Lan;1287 Ducado da Baviera-Lan;1299 Ducado da Baviera-Lan
Cleves 6.14 51.79|1275 Ducado de Cle;1287 Ducado de Cle;1299 Ducado de Cle
Düsseldorf 6.78 51.23|1275 Ducados de Jülich e;1287 Ducados de Jülich e;1299 Ducados de Jülich e
Marrakech -7.99 31.63|1275 Emirado de Mar;1287 Emirado de Mar;1299 Emirado de Mar
Orã -0.64 35.7|1275 Reino Zia;1287 Reino Zia;1299 Reino Zia
Constantina 6.61 36.36|1275 Reino Haf;1287 Reino Haf;1299 Reino Haf
Meca 39.83 21.42|1275 Xerifado de Meca (vas;1287 Xerifado de Meca (vas;1299 Xerifado de Meca (vas
Maraş 36.93 37.58|1275 Beilhique de Dul;1287 Beilhique de Dul;1299 Beilhique de Dul
Adana 35.32 37.0|1275 Beilhique de Ram;1287 Beilhique de Ram;1299 Beilhique de Ram
Diyarbakır 40.24 37.91|1275 Confederação Aq;1287 Confederação Aq;1299 Confederação Aq
Sari 53.06 36.57|1275 Principados do Cás;1287 Principados do Cás;1299 Principados do Cás
Turfan 89.18 42.95|1275 Mogulistão;1287 Mogulistão;1299 Mogulistão
Astracã 48.03 46.35|1275 Grande Horda;1287 Grande Horda;1299 Grande Horda
Gwalior 78.18 26.22|1275 Reino de Gwa;1287 Reino de Gwa;1299 Reino de Gwa
Chanderi 78.14 24.71|1275 Sultanato de Mal;1287 Sultanato de Mal;1299 Sultanato de Mal
Mandu 75.4 22.36|1275 Sultanato de Mal;1287 Sultanato de Mal;1299 Sultanato de Mal
Golconda 78.4 17.38|1275 Sultanato Bah;1287 Sultanato Bah;1299 Sultanato Bah
Sadiya 95.67 27.83|1275 Reino Chu;1287 Reino Chu;1299 Reino Chu
Kalutara 79.96 6.58|1275 Reino de Kotte;1287 Reino de Kotte;1299 Reino de Kotte
Ratnapura 80.4 6.68|1275 Reino de Kotte;1287 Reino de Kotte;1299 Reino de Kotte
Toungoo 96.43 18.94|1275 Reino de Ava;1287 Reino de Ava;1299 Reino de Ava
Pegu 96.48 17.34|1275 Reino de Han;1287 Reino de Han;1299 Reino de Han
Johor Bahru 103.74 1.5|1275 Sultanato de Mal;1287 Sultanato de Mal;1299 Sultanato de Mal
Pasai 97.15 5.1|1275 Reinos do nor;1287 Reinos do nor;1299 Reinos do nor
Muscat 58.55 23.55|1275 Reino de Orm;1287 Reino de Orm;1299 Reino de Orm
Manama 50.55 26.15|1275 Bahrein (Sul;1287 Bahrein (Sul;1299 Bahrein (Sul
Saná 44.2 15.35|1275 Imamato;1287 Imamato;1299 Imamato
Soba 32.68 15.52|1275 Reino de Aló;1287 Reino de Aló;1299 Reino de Aló
Tzintzuntzan -101.58 19.63|1275 Reino Pur;1287 Reino Pur;1299 Reino Pur
Mérida (T'hó) -89.62 20.97|1275 Chakán;1287 Chakán;1299 Chakán
Chichén -88.57 20.68|1275 Cupul;1287 Cupul;1299 Cupul
Chetumal -88.3 18.5|1275 Chetumal;1287 Chetumal;1299 Chetumal
Quito -78.51 -0.22|1275 Império Inca;1287 Império Inca;1299 Império Inca
Lima -77.03 -12.05|1275 Império Inca;1287 Império Inca;1299 Império Inca
Camerino 13.07 43.14|1275 Senhorio de Camerino;1287 Senhorio de Camerino;1299 Senhorio de Camerino
Raigama 80.1 6.7|1275 Reino de Kotte;1287 Reino de Kotte;1299 Reino de Kotte
Cidade_do_México -99.13 19.43|1275 Império Asteca;1287 Império Asteca;1299 Império Asteca
Guatemala -90.73 14.56|1275 América Central (estados maias e outros ;1287 América Central (estados maias e outros ;1299 América Central (estados maias e outros 
Santa_Marta -74.2 11.23|1275 Kogui/Kaggabba;1287 Kogui/Kaggabba;1299 Kogui/Kaggabba
Panamá -79.52 8.98|1275 Povos indígenas;1287 Povos indígenas;1299 Povos indígenas
Taungu 96.43 18.94|1275 Reino de Ava;1287 Reino de Ava;1299 Reino de Ava
Agadir -9.55 30.42|1275 Chefias do Sus;1287 Chefias do Sus;1299 Chefias do Sus
Sana 44.21 15.35|1275 Imamato zaidita do Iêmen;1287 Imamato zaidita do Iêmen;1299 Imamato zaidita do Iêmen
Providência -81.37 13.35|1275 Muíscas e outros povos indígenas;1287 Muíscas e outros povos indígenas;1299 Muíscas e outros povos indígenas
Siak 102.05 0.8|1275 Sultanato de Malaca;1287 Sultanato de Malaca;1299 Sultanato de Malaca
Orenburg 55.1 51.77|1275 Grande Horda Nogai;1287 Grande Horda Nogai;1299 Grande Horda Nogai
Kuala_Selangor 101.28 3.33|1275 Sultanato de Malaca;1287 Sultanato de Malaca;1299 Sultanato de Malaca
Roatán -86.53 16.33|1275 América Central (estados maias e outros ;1287 América Central (estados maias e outros ;1299 América Central (estados maias e outros 
Bejaia 5.07 36.75|1275 Reino Haféssida de Túnis;1287 Reino Haféssida de Túnis;1299 Reino Haféssida de Túnis
Galle 80.22 6.06|1275 Reino de Kotte;1287 Reino de Kotte;1299 Reino de Kotte
Hyderabad-Sind 68.37 25.39|1275 Sind (dinastia Samma);1287 Sind (dinastia Samma);1299 Sind (dinastia Samma)
Ormuz 56.46 27.09|1275 Reino de Ormuz;1287 Reino de Ormuz;1299 Reino de Ormuz
Mossuril 40.6 -14.95|1275 Povos bantos;1287 Povos bantos;1299 Povos bantos
Marraquexe_45 -7.99 31.63|1275 Emirado de Marraquexe (Hintata);1287 Emirado de Marraquexe (Hintata);1299 Emirado de Marraquexe (Hintata)
Sulzbach 11.75 49.5|1275 Ducado da Baviera-Landshut;1287 Ducado da Baviera-Landshut;1299 Ducado da Baviera-Landshut
Elista 44.27 46.31|1275 Grande Horda;1287 Grande Horda;1299 Grande Horda
Mascate 58.55 23.6|1275 Reino de Ormuz;1287 Reino de Ormuz;1299 Reino de Ormuz
Kingston_Jamaica -76.8 18.02|1275 Jamaica (taínos);1287 Jamaica (taínos);1299 Jamaica (taínos)
Skradin 15.93 43.82|1275 Reino da Hungria;1287 Reino da Hungria;1299 Reino da Hungria
Neuburg 11.18 48.73|1275 Ducado da Baviera-Landshut;1287 Ducado da Baviera-Landshut;1299 Ducado da Baviera-Landshut
Cochim 76.26 9.95|1275 Reino de Cochim;1287 Reino de Cochim;1299 Reino de Cochim
Quilon 76.6 8.9|1275 Principados do centro do Kerala (Kayamku;1287 Principados do centro do Kerala (Kayamku;1299 Principados do centro do Kerala (Kayamku
Pungo_Andongo 15.58 -9.67|1275 Povos bantos;1287 Povos bantos;1299 Povos bantos
São_Tomé_de_Meliapor 80.25 13.02|1275 Império de Vijayanagara;1287 Império de Vijayanagara;1299 Império de Vijayanagara
Nojpetén -89.89 16.93|1275 América Central (estados maias e outros ;1287 América Central (estados maias e outros ;1299 América Central (estados maias e outros 
Machilipatnam 81.14 16.19|1275 Reino de Orissa (Gajapati);1287 Reino de Orissa (Gajapati);1299 Reino de Orissa (Gajapati)
Rasht 49.58 37.28|1275 Principados do Cáspio (Gilan e Mazandara;1287 Principados do Cáspio (Gilan e Mazandara;1299 Principados do Cáspio (Gilan e Mazandara
Ouidah 2.09 6.4|1275 Chefias huedás (Savi);1287 Chefias huedás (Savi);1299 Chefias huedás (Savi)
Tiberíades 35.53 32.79|1275 Sultanato Mameluco;1287 Sultanato Mameluco;1299 Sultanato Mameluco
Haifa 34.99 32.82|1275 Sultanato Mameluco;1287 Sultanato Mameluco;1299 Sultanato Mameluco
Girga 31.89 26.34|1275 Sultanato Mameluco;1287 Sultanato Mameluco;1299 Sultanato Mameluco
Mulhouse 7.34 47.75|1275 Cidade Livre Imperial de Mulhouse;1287 Cidade Livre Imperial de Mulhouse;1299 Cidade Livre Imperial de Mulhouse
El_Jadida -8.5 33.25|1275 Emirado de Marraquexe (Hintata);1287 Emirado de Marraquexe (Hintata);1299 Emirado de Marraquexe (Hintata)
Sennar 33.57 13.55|1275 Reino de Alódia (Soba);1287 Reino de Alódia (Soba);1299 Reino de Alódia (Soba)
El_Obeid 30.22 13.18|1275 Reino de Alódia (Soba);1287 Reino de Alódia (Soba);1299 Reino de Alódia (Soba)
Bratislava 17.11 48.15|1275 Reino da Hun;1287 Reino da Hun;1299 Reino da Hun
Zagreb 15.98 45.81|1275 Reino da Hun;1287 Reino da Hun;1299 Reino da Hun
Bender 29.48 46.83|1275 Principado da Mol;1287 Principado da Mol;1299 Principado da Mol
Náuplia 22.8 37.57|1275 República de Ven;1287 República de Ven;1299 República de Ven
Naxos 25.45 37.07|1275 Ducado de Naxos;1287 Ducado de Naxos;1299 Ducado de Naxos
Florença 11.26 43.77|1275 República de Flo;1287 República de Flo;1299 República de Flo
Casale 8.45 45.13|1275 Marquesado de Mon;1287 Marquesado de Mon;1299 Marquesado de Mon
Mântua 10.79 45.16|1275 Marquesado de Mân;1287 Marquesado de Mân;1299 Marquesado de Mân
Chambéry 5.92 45.57|1275 Ducado de Sab;1287 Ducado de Sab;1299 Ducado de Sab
Lausanne 6.63 46.52|1275 Principado-Bispado de Lau;1287 Principado-Bispado de Lau;1299 Principado-Bispado de Lau
Genebra 6.14 46.2|1275 Principado-Bispado de Gen;1287 Principado-Bispado de Gen;1299 Principado-Bispado de Gen
Nantes -1.55 47.22|1275 Ducado da Bre;1287 Ducado da Bre;1299 Ducado da Bre
Constança 9.18 47.685|1275 Cidade Livre Imperial de Con;1287 Cidade Livre Imperial de Con;1299 Cidade Livre Imperial de Con
Shamakhi 48.64 40.63|1275 Xirvan;1287 Xirvan;1299 Xirvan
Gaur 88.13 24.87|1275 Sultanato de Bengala;1287 Sultanato de Bengala;1299 Sultanato de Bengala
Hampi 76.46 15.34|1275 Império de Vij;1287 Império de Vij;1299 Império de Vij
Ava 95.98 21.86|1275 Reino de Ava;1287 Reino de Ava;1299 Reino de Ava
Montevidéu -56.1 -34.7|1275 Charruas;1287 Charruas;1299 Charruas
Corrientes -58.7 -27.6|1275 Charruas;1287 Charruas;1299 Charruas
Salto -57.5 -31.4|1275 Charruas;1287 Charruas;1299 Charruas
Pinerolo 7.33 44.88|1275 Ducado de Saboia;1287 Ducado de Saboia;1299 Ducado de Saboia
Gex 6.06 46.33|1275 Ducado de Saboia;1287 Ducado de Saboia;1299 Ducado de Saboia
Thonon 6.48 46.37|1275 Ducado de Saboia;1287 Ducado de Saboia;1299 Ducado de Saboia
Szigetvár 17.8 46.05|1275 Reino da Hungria;1287 Reino da Hungria;1299 Reino da Hungria
La_Goleta 10.305 36.818|1275 Reino Haféssida de Túnis;1287 Reino Haféssida de Túnis;1299 Reino Haféssida de Túnis
Vilcabamba -73.2 -12.9|1275 Império Inca;1287 Império Inca;1299 Império Inca
Salvador -38.5 -12.97|1275 Povos indígenas;1287 Povos indígenas;1299 Povos indígenas
Bourg 5.23 46.2|1275 Ducado de Saboia;1287 Ducado de Saboia;1299 Ducado de Saboia
Fiľakovo 19.82 48.27|1275 Reino da Hungria;1287 Reino da Hungria;1299 Reino da Hungria
Bourg-en-Bresse 5.23 46.2|1275 Ducado de Saboia;1287 Ducado de Saboia;1299 Ducado de Saboia
Brașov 25.6 45.65|1275 Reino da Hungria;1287 Reino da Hungria;1299 Reino da Hungria
Yangon 96.15 16.8|1275 Reino de Hanthawaddy (Pegu);1287 Reino de Hanthawaddy (Pegu);1299 Reino de Hanthawaddy (Pegu)
Lučenec_Sul 19.66 48.2|1275 Reino da Hungria;1287 Reino da Hungria;1299 Reino da Hungria
Košice 21.26 48.72|1275 Reino da Hungria;1287 Reino da Hungria;1299 Reino da Hungria
Palmares -36.05 -9.17|1275 Povos indígenas;1287 Povos indígenas;1299 Povos indígenas
Jacarta 106.83 -6.18|1275 Reino da Sunda (Pajajaran);1287 Reino da Sunda (Pajajaran);1299 Reino da Sunda (Pajajaran)
Karlsruhe 8.4 49.01|1275 Margraviato de Baden;1287 Margraviato de Baden;1299 Margraviato de Baden
Kassa_Košice 21.26 48.72|1275 Reino da Hungria;1287 Reino da Hungria;1299 Reino da Hungria
Satu_Mare 22.88 47.79|1275 Reino da Hungria;1287 Reino da Hungria;1299 Reino da Hungria
Fenestrelle 7.05 45.04|1275 Ducado de Saboia;1287 Ducado de Saboia;1299 Ducado de Saboia
Lugoj 21.9 45.69|1275 Reino da Hungria;1287 Reino da Hungria;1299 Reino da Hungria
Debrecen 21.63 47.53|1275 Reino da Hungria;1287 Reino da Hungria;1299 Reino da Hungria
Bahawalpur 71.68 29.4|1275 Sultanato de Multan (Langah);1287 Sultanato de Multan (Langah);1299 Sultanato de Multan (Langah)
Serang 106.15 -6.15|1275 Reino da Sunda (Pajajaran);1287 Reino da Sunda (Pajajaran);1299 Reino da Sunda (Pajajaran)
Nagykanizsa 16.99 46.45|1275 Reino da Hungria;1287 Reino da Hungria;1299 Reino da Hungria
Vác 19.13 47.78|1275 Reino da Hungria;1287 Reino da Hungria;1299 Reino da Hungria
Şamaxı 48.64 40.63|1275 Xirvan (xirvanxás);1287 Xirvan (xirvanxás);1299 Xirvan (xirvanxás)
Rastatt 8.2 48.86|1275 Margraviato de Baden;1287 Margraviato de Baden;1299 Margraviato de Baden
Cao_Bằng 106.26 22.67|1275 Đại Việt (dinastia Lê);1287 Đại Việt (dinastia Lê);1299 Đại Việt (dinastia Lê)
Hue 107.59 16.46|1275 Đại Việt (dinastia Lê);1287 Đại Việt (dinastia Lê);1299 Đại Việt (dinastia Lê)
Kinsale -8.52 51.71|1275 Senhorio da Irlanda (Inglaterra);1287 Senhorio da Irlanda (Inglaterra);1299 Senhorio da Irlanda (Inglaterra)
Nijni_Novgorod 44.0 56.33|1275 Grão-Principado de Moscou;1287 Grão-Principado de Moscou;1299 Grão-Principado de Moscou
Budapeste_46 19.04 47.5|1275 Reino da Hungria;1287 Reino da Hungria;1299 Reino da Hungria
Székesfehérvár 18.41 47.19|1275 Reino da Hungria;1287 Reino da Hungria;1299 Reino da Hungria
Recife -34.93 -8.06|1275 Povos indígenas;1287 Povos indígenas;1299 Povos indígenas
Stralsund 13.08 54.31|1275 Ducado da Pomerânia;1287 Ducado da Pomerânia;1299 Ducado da Pomerânia
Szczecin 14.55 53.43|1275 Ducado da Pomerânia;1287 Ducado da Pomerânia;1299 Ducado da Pomerânia
Kołobrzeg 15.6 54.15|1275 Ducado da Pomerânia;1287 Ducado da Pomerânia;1299 Ducado da Pomerânia
Lębork 17.75 54.54|1275 Ducado da Pomerânia;1287 Ducado da Pomerânia;1299 Ducado da Pomerânia
Gryfino_leste 14.6 53.25|1275 Ducado da Pomerânia;1287 Ducado da Pomerânia;1299 Ducado da Pomerânia
Sedan 4.94 49.7|1275 Senhorio de Sedan;1287 Senhorio de Sedan;1299 Senhorio de Sedan
Limerick -8.6 52.65|1275 Senhorio da Irlanda (Inglaterra);1287 Senhorio da Irlanda (Inglaterra);1299 Senhorio da Irlanda (Inglaterra)
Galway -8.95 53.3|1275 Senhorio da Irlanda (Inglaterra);1287 Senhorio da Irlanda (Inglaterra);1299 Senhorio da Irlanda (Inglaterra)
Belize -88.2 17.5|1275 Dzuluinicob (província maia);1287 Dzuluinicob (província maia);1299 Dzuluinicob (província maia)
Budapeste_45 19.04 47.5|1275 Reino da Hungria;1287 Reino da Hungria;1299 Reino da Hungria
Bratislava_45 17.11 48.17|1275 Reino da Hungria;1287 Reino da Hungria;1299 Reino da Hungria
Nagapattinam 79.83 10.77|1275 Império de Vijayanagara;1287 Império de Vijayanagara;1299 Império de Vijayanagara
Philippeville 4.54 50.2|1275 Principado-Bispado de Liège;1287 Principado-Bispado de Liège;1299 Principado-Bispado de Liège
Mariembourg 4.52 50.1|1275 Principado-Bispado de Liège;1287 Principado-Bispado de Liège;1299 Principado-Bispado de Liège
Budapeste 19.04 47.5|1275 Reino da Hungria;1287 Reino da Hungria;1299 Reino da Hungria
Komárno 18.13 47.76|1275 Reino da Hungria;1287 Reino da Hungria;1299 Reino da Hungria
Mumbai 72.88 19.07|1275 Sultanato de Guzerate;1287 Sultanato de Guzerate;1299 Sultanato de Guzerate
Padang 100.4 -0.93|1275 Reino de Pagaruyung (Minangkabau);1287 Reino de Pagaruyung (Minangkabau);1299 Reino de Pagaruyung (Minangkabau)
Colônia_do_Sacramento -57.75 -34.42|1275 Charruas, chanás e guaranis;1287 Charruas, chanás e guaranis;1299 Charruas, chanás e guaranis
Bratislava_44 17.11 48.15|1275 Reino da Hungria;1287 Reino da Hungria;1299 Reino da Hungria
Neuchâtel 6.93 47.0|1275 Condado de Neuchâtel;1287 Condado de Neuchâtel;1299 Condado de Neuchâtel
Caracas -66.9 10.48|1275 Povos indígenas;1287 Povos indígenas;1299 Povos indígenas
Rosário -60.65 -32.95|1275 Puelmapu (mapuches, ranqueles e tehuelch;1287 Puelmapu (mapuches, ranqueles e tehuelch;1299 Puelmapu (mapuches, ranqueles e tehuelch
Brod 18.0 45.1|1275 Reino da Hungria;1287 Reino da Hungria;1299 Reino da Hungria
Thane 72.97 19.2|1275 Sultanato de Guzerate;1287 Sultanato de Guzerate;1299 Sultanato de Guzerate
Bassein 72.83 19.37|1275 Sultanato de Guzerate;1287 Sultanato de Guzerate;1299 Sultanato de Guzerate
Santo_Ângelo -54.26 -28.3|1275 Charruas, chanás e guaranis;1287 Charruas, chanás e guaranis;1299 Charruas, chanás e guaranis
Rivera -55.55 -30.9|1275 Charruas, chanás e guaranis;1287 Charruas, chanás e guaranis;1299 Charruas, chanás e guaranis
Masoller -55.19 -31.16|1275 Charruas, chanás e guaranis;1287 Charruas, chanás e guaranis;1299 Charruas, chanás e guaranis
Encarnação -55.87 -27.3|1275 Mbya;1287 Mbya;1299 Mbya
Gondar 37.46 12.6|1275 Abissínia;1287 Abissínia;1299 Abissínia
Quelimane 36.89 -17.88|1275 Povos bantos;1287 Povos bantos;1299 Povos bantos
Antananarivo 47.52 -18.91|1275 Chefias merinas;1287 Chefias merinas;1299 Chefias merinas
La_Paz -68.15 -16.5|1275 Império Inca;1287 Império Inca;1299 Império Inca
Tartu 26.72 58.38|1275 Bispado de Dor;1287 Bispado de Dor;1299 Bispado de Dor
Cēsis 25.27 57.31|1275 Livônia (Ordem;1287 Livônia (Ordem;1299 Livônia (Ordem
Riga 24.11 56.95|1275 Livônia (Ordem/Arcebispado de Riga;1287 Livônia (Ordem/Arcebispado de Riga;1299 Livônia (Ordem/Arcebispado de Riga
Kuressaare 22.49 58.25|1275 Bispado de Ösel;1287 Bispado de Ösel;1299 Bispado de Ösel
Jelgava 23.72 56.65|1275 Livônia (Ordem;1287 Livônia (Ordem;1299 Livônia (Ordem
Vilnius 25.28 54.69|1275 Grão-Ducado da Lit;1287 Grão-Ducado da Lit;1299 Grão-Ducado da Lit
Kazan 49.12 55.79|1275 Canato de Caz;1287 Canato de Caz;1299 Canato de Caz
Ufa 55.97 54.74|1275 Bashk;1287 Bashk;1299 Bashk
Dithmarschen_Heide 9.1 54.2|1275 República de Dith;1287 República de Dith;1299 República de Dith
Kassel 9.48 51.31|1275 Landgraviato de Hesse;1287 Landgraviato de Hesse;1299 Landgraviato de Hesse
Jever 7.9 53.57|1275 Senhorio de Jever;1287 Senhorio de Jever;1299 Senhorio de Jever
Metz 6.18 49.12|1275 Bispados de Metz;1287 Bispados de Metz;1299 Bispados de Metz
Montalcino 11.49 43.06|1275 República de Siena;1287 República de Siena;1299 República de Siena
Quios 26.1 38.37|1275 Quios;1287 Quios;1299 Quios
Ulcinj 19.21 41.93|1275 República de Ven;1287 República de Ven;1299 República de Ven
Lisboa -9.14 38.71|1275 Reino de Portugal;1287 Reino de Portugal;1299 Reino de Portugal
Ahmedabad 72.58 23.02|1275 Sultanato de Guz;1287 Sultanato de Guz;1299 Sultanato de Guz
Colombo 79.86 6.93|1275 Reino de Kotte/Ceilão;1287 Reino de Kotte/Ceilão;1299 Reino de Kotte/Ceilão
Kotte 79.9 6.89|1275 Reino de Kotte;1287 Reino de Kotte;1299 Reino de Kotte
Mrauk-U 93.19 20.59|1275 Reino de Mrauk;1287 Reino de Mrauk;1299 Reino de Mrauk
Chiang_Mai 98.98 18.79|1275 Reino de Lan Na;1287 Reino de Lan Na;1299 Reino de Lan Na
Ayutthaya 100.57 14.35|1275 Reino de Ayutthaya (Sião);1287 Reino de Ayutthaya (Sião);1299 Reino de Ayutthaya (Sião)
Vientiane 102.6 17.97|1275 Reino de Lan Xang;1287 Reino de Lan Xang;1299 Reino de Lan Xang
Mombaça 39.60 -3.95|1275 Sultanato de Mom;1287 Sultanato de Mom;1299 Sultanato de Mom
Gao -0.04 16.27|1275 Império Songai;1287 Império Songai;1299 Império Songai
Temuco -72.6 -38.74|1275 Wallmapu;1287 Wallmapu;1299 Wallmapu
Ehrenbreitstein 7.615 50.365|1275 Eleitorado de Tré;1287 Eleitorado de Tré;1299 Eleitorado de Tré
Reval 24.75 59.44|1275 Livônia (Ordem Teutônica);1287 Livônia (Ordem Teutônica);1299 Livônia (Ordem Teutônica)
Põltsamaa 25.97 58.65|1275 Livônia (Ordem Teutônica);1287 Livônia (Ordem Teutônica);1299 Livônia (Ordem Teutônica)
Udaipur 73.71 24.58|1275 Reinos rajputes (Mewar, Marwar, Amber e ;1287 Reinos rajputes (Mewar, Marwar, Amber e ;1299 Reinos rajputes (Mewar, Marwar, Amber e 
Angol -72.7 -37.8|1275 Wallmapu (mapuches independentes);1287 Wallmapu (mapuches independentes);1299 Wallmapu (mapuches independentes)
Viljandi 25.6 58.36|1275 Livônia (Ordem Teutônica);1287 Livônia (Ordem Teutônica);1299 Livônia (Ordem Teutônica)
Pärnu 24.5 58.39|1275 Bispado de Ösel-Wiek;1287 Bispado de Ösel-Wiek;1299 Bispado de Ösel-Wiek
Amboina 128.18 -3.7|1275 Molucas (Ternate, Tidore e outros);1287 Molucas (Ternate, Tidore e outros);1299 Molucas (Ternate, Tidore e outros)
Mergui 98.6 12.44|1275 Reino de Ayutthaya (Sião);1287 Reino de Ayutthaya (Sião);1299 Reino de Ayutthaya (Sião)
Osorno -73.14 -40.57|1275 Wallmapu (mapuches independentes);1287 Wallmapu (mapuches independentes);1299 Wallmapu (mapuches independentes)
Mirandola 11.07 44.89|1275 Condado de Mirandola;1287 Condado de Mirandola;1299 Condado de Mirandola
Savanur 75.33 14.97|1275 Império de Vijayanagara;1287 Império de Vijayanagara;1299 Império de Vijayanagara
Lassa 91.1 29.65|1275 Tibete (Rinpungpa);1287 Tibete (Rinpungpa);1299 Tibete (Rinpungpa)
Gingee 79.42 12.25|1275 Império de Vijayanagara;1287 Império de Vijayanagara;1299 Império de Vijayanagara
Vellore 79.13 12.92|1275 Império de Vijayanagara;1287 Império de Vijayanagara;1299 Império de Vijayanagara
Vinnytsia 28.47 49.23|1275 Grão-Ducado da Lituânia;1287 Grão-Ducado da Lituânia;1299 Grão-Ducado da Lituânia
Kolar 78.13 13.14|1275 Império de Vijayanagara;1287 Império de Vijayanagara;1299 Império de Vijayanagara
Pereiaslav 31.45 50.07|1275 Grão-Ducado da Lituânia;1287 Grão-Ducado da Lituânia;1299 Grão-Ducado da Lituânia
Chyhyryn 32.66 49.08|1275 Grão-Ducado da Lituânia;1287 Grão-Ducado da Lituânia;1299 Grão-Ducado da Lituânia
Bratslav 28.94 48.82|1275 Grão-Ducado da Lituânia;1287 Grão-Ducado da Lituânia;1299 Grão-Ducado da Lituânia
Bila_Tserkva 30.11 49.8|1275 Grão-Ducado da Lituânia;1287 Grão-Ducado da Lituânia;1299 Grão-Ducado da Lituânia
Kyiv 30.52 50.45|1275 Grão-Ducado da Lituânia;1287 Grão-Ducado da Lituânia;1299 Grão-Ducado da Lituânia
Poltava 34.55 49.59|1275 Grão-Ducado da Lituânia;1287 Grão-Ducado da Lituânia;1299 Grão-Ducado da Lituânia
Madras 80.27 13.08|1275 Império de Vijayanagara;1287 Império de Vijayanagara;1299 Império de Vijayanagara
Gurramkonda 78.58 13.78|1275 Império de Vijayanagara;1287 Império de Vijayanagara;1299 Império de Vijayanagara
Kadapa 78.82 14.47|1275 Império de Vijayanagara;1287 Império de Vijayanagara;1299 Império de Vijayanagara
Arcot 79.33 12.9|1275 Império de Vijayanagara;1287 Império de Vijayanagara;1299 Império de Vijayanagara
Mangalore 74.86 12.88|1275 Império de Vijayanagara;1287 Império de Vijayanagara;1299 Império de Vijayanagara
Minsk 27.57 53.9|1275 Grão-Ducado da Lituânia;1287 Grão-Ducado da Lituânia;1299 Grão-Ducado da Lituânia
Hofuf 49.58 25.38|1275 Tribos árabes;1287 Tribos árabes;1299 Tribos árabes
Ramanathapuram 78.83 9.37|1275 Império de Vijayanagara;1287 Império de Vijayanagara;1299 Império de Vijayanagara
Nikopol 34.4 47.57|1275 Campos Selvagens (estepe);1287 Campos Selvagens (estepe);1299 Campos Selvagens (estepe)
Surat 72.83 21.2|1275 Sultanato de Guzerate;1287 Sultanato de Guzerate;1299 Sultanato de Guzerate
Bharuch 72.99 21.7|1275 Sultanato de Guzerate;1287 Sultanato de Guzerate;1299 Sultanato de Guzerate
Savannah -81.09 32.08|1275 Chefias mississipianas (Coosa e outras);1287 Chefias mississipianas (Coosa e outras);1299 Chefias mississipianas (Coosa e outras)
Pensacola -87.2 30.42|1275 None;1287 None;1299 None
Rajpipla 73.5 21.87|1275 Sultanato de Guzerate;1287 Sultanato de Guzerate;1299 Sultanato de Guzerate
Jaipur 75.79 26.91|1275 Reinos rajputes (Mewar, Marwar, Amber e ;1287 Reinos rajputes (Mewar, Marwar, Amber e ;1299 Reinos rajputes (Mewar, Marwar, Amber e 
Tiruchirappalli 78.7 10.8|1275 Império de Vijayanagara;1287 Império de Vijayanagara;1299 Império de Vijayanagara
Karikal 79.83 10.92|1275 Império de Vijayanagara;1287 Império de Vijayanagara;1299 Império de Vijayanagara
Mysore 76.64 12.3|1275 Império de Vijayanagara;1287 Império de Vijayanagara;1299 Império de Vijayanagara
Bednur 75.03 13.82|1275 Império de Vijayanagara;1287 Império de Vijayanagara;1299 Império de Vijayanagara
Gorkha 84.63 28.0|1275 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1287 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1299 Reinos Chaubisi (Lamjung, Tanahun, Palpa
Chitradurga 76.4 14.23|1275 Império de Vijayanagara;1287 Império de Vijayanagara;1299 Império de Vijayanagara
Montgomery -86.3 32.38|1275 Chefias mississipianas (Coosa e outras);1287 Chefias mississipianas (Coosa e outras);1299 Chefias mississipianas (Coosa e outras)
Mendoza -68.84 -32.89|1275 Puelmapu (mapuches, ranqueles e tehuelch;1287 Puelmapu (mapuches, ranqueles e tehuelch;1299 Puelmapu (mapuches, ranqueles e tehuelch
Akhaltsikhe 42.98 41.64|1275 Atabegado;1287 Atabegado;1299 Atabegado
Burhanpur 76.23 21.31|1275 Sultanato de Kha;1287 Sultanato de Kha;1299 Sultanato de Kha
Luanda 13.24 -8.84|1275 Reino do Congo;1287 Reino do Congo;1299 Reino do Congo
San_Luis_Potosí -100.98 22.15|1275 Grande Chich;1287 Grande Chich;1299 Grande Chich
Aquisgrano_Rheinberg 6.6 51.55|1275 Eleitorado de Col;1287 Eleitorado de Col;1299 Eleitorado de Col
Göttingen 9.93 51.53|1275 Principado de Cal;1287 Principado de Cal;1299 Principado de Cal
Osterode 10.25 51.73|1275 Principado de Gru;1287 Principado de Gru;1299 Principado de Gru
Rheinberg 6.6 51.55|1275 Eleitorado de Colônia;1287 Eleitorado de Colônia;1299 Eleitorado de Colônia
Hetu_Ala 124.87 41.7|1275 Tribos jurchéns;1287 Tribos jurchéns;1299 Tribos jurchéns
Hanôver 9.73 52.37|1275 Principado de Calenberg-Göttingen;1287 Principado de Calenberg-Göttingen;1299 Principado de Calenberg-Göttingen
Bogor 106.8 -6.6|1275 Reino da Sunda (Pajajaran);1287 Reino da Sunda (Pajajaran);1299 Reino da Sunda (Pajajaran)
Olivença -7.1 38.68|1275 Reino de Portugal;1287 Reino de Portugal;1299 Reino de Portugal
Fort-Dauphin 46.98 -25.0|1275 Povos e chefias de Madagascar;1287 Povos e chefias de Madagascar;1299 Povos e chefias de Madagascar
Santa_Fé -105.94 35.69|1275 Pewa;1287 Pewa;1299 Pewa
Québec -71.21 46.81|1275 Caçadores-coletores da floresta subártic;1287 Caçadores-coletores da floresta subártic;1299 Caçadores-coletores da floresta subártic
Kumasi -1.62 6.69|1275 Estados acãs do interior;1287 Estados acãs do interior;1299 Estados acãs do interior
El_Fasher 25.35 13.63|1275 Reino Tunjur (Darfur);1287 Reino Tunjur (Darfur);1299 Reino Tunjur (Darfur)
Abomei 1.99 7.19|1275 Chefias do planalto de Abomé;1287 Chefias do planalto de Abomé;1299 Chefias do planalto de Abomé
Londres -0.13 51.5|1275 Reino da Ing;1287 Reino da Ing;1299 Reino da Ing
Vercelli 8.42 45.32|1275 Ducado de Sab;1287 Ducado de Sab;1299 Ducado de Sab
Donauwörth 10.78 48.72|1275 Cidade Livre de Don;1287 Cidade Livre de Don;1299 Cidade Livre de Don
Asirgarh 76.29 21.47|1275 Sultanato de Kha;1287 Sultanato de Kha;1299 Sultanato de Kha
Agartala 91.28 23.83|1275 Reino de Trip;1287 Reino de Trip;1299 Reino de Trip
Shigatse 88.88 29.27|1275 Tibete;1287 Tibete;1299 Tibete
Shenyang 123.43 41.8|1275 Dinastia Ming;1287 Dinastia Ming;1299 Dinastia Ming
Tainan 120.2 23.0|1275 Povos indígenas de T/Povos aborígenes;1287 Povos indígenas de T/Povos aborígenes;1299 Povos indígenas de T/Povos aborígenes
Benguela 13.4 -12.58|1275 Povos bantos;1287 Povos bantos;1299 Povos bantos
Arguim -16.45 20.6|1275 Arguim (P;1287 Arguim (P;1299 Arguim (P
Yeniseysk 92.17 58.45|1275 Povos da Sibéria (evenques, iacutos, sam;1287 Povos da Sibéria (evenques, iacutos, sam;1299 Povos da Sibéria (evenques, iacutos, sam
Annapolis_Royal -65.4 44.75|1275 Mi'kma'ki (mi'kmaq);1287 Mi'kma'ki (mi'kmaq);1299 Mi'kma'ki (mi'kmaq)
Port_Royal_Acádia -65.5 44.75|1275 Mi'kma'ki (mi'kmaq);1287 Mi'kma'ki (mi'kmaq);1299 Mi'kma'ki (mi'kmaq)
Port_Royal -65.5 44.75|1275 Mi'kma'ki (mi'kmaq);1287 Mi'kma'ki (mi'kmaq);1299 Mi'kma'ki (mi'kmaq)
Georgetown -58.16 6.81|1275 Povos indígenas;1287 Povos indígenas;1299 Povos indígenas
Fushun 123.92 41.87|1275 Dinastia Ming;1287 Dinastia Ming;1299 Dinastia Ming
Bone 120.25 -4.54|1275 Reino de Bone;1287 Reino de Bone;1299 Reino de Bone
Frankenthal 8.35 49.53|1275 Eleitorado do Pal;1287 Eleitorado do Pal;1299 Eleitorado do Pal
Amberg 11.86 49.44|1275 Eleitorado do Palatinado;1287 Eleitorado do Palatinado;1299 Eleitorado do Palatinado
Mogúncia 8.27 50.0|1275 Eleitorado de Mog;1287 Eleitorado de Mog;1299 Eleitorado de Mog
Würzburg 9.93 49.79|1275 Principado-Bispado de W;1287 Principado-Bispado de W;1299 Principado-Bispado de W
Magdeburgo 11.63 52.13|1275 Arcebispado de Mag;1287 Arcebispado de Mag;1299 Arcebispado de Mag
Wismar 11.46 53.89|1275 Ducado de Meck;1287 Ducado de Meck;1299 Ducado de Meck
Güstrow 12.18 53.8|1275 Ducado de Meck;1287 Ducado de Meck;1299 Ducado de Meck
Bremervörde 9.14 53.48|1275 Príncipe-Arc;1287 Príncipe-Arc;1299 Príncipe-Arc
Aarhus 10.15 56.16|1275 Dinamarca-N;1287 Dinamarca-N;1299 Dinamarca-N
La_Rochelle -1.15 46.16|1275 Reino da França;1287 Reino da França;1299 Reino da França
Tsaparang 79.67 31.48|1275 Reino de Guge;1287 Reino de Guge;1299 Reino de Guge
Kaiyuan 124.04 42.54|1275 Dinastia Ming;1287 Dinastia Ming;1299 Dinastia Ming
Jinzhou 121.13 41.1|1275 Dinastia Ming;1287 Dinastia Ming;1299 Dinastia Ming
Keelung 121.74 25.13|1275 Povos indígenas de T/Povos aborígenes;1287 Povos indígenas de T/Povos aborígenes;1299 Povos indígenas de T/Povos aborígenes
Ilha_de_Moçambique 40.72 -15.03|1275 *;1287 *;1299 *
Plymouth_MA -70.67 41.96|1275 Povos algonquinos do litoral (powhatans,;1287 Povos algonquinos do litoral (powhatans,;1299 Povos algonquinos do litoral (powhatans,
Boston -71.06 42.36|1275 Povos algonquinos do litoral (powhatans,;1287 Povos algonquinos do litoral (powhatans,;1299 Povos algonquinos do litoral (powhatans,
Nova_Amsterdã -73.98 40.75|1275 Lenapes;1287 Lenapes;1299 Lenapes
Yakutsk 129.73 62.03|1275 Povos da Sibéria (evenques, iacutos, sam;1287 Povos da Sibéria (evenques, iacutos, sam;1299 Povos da Sibéria (evenques, iacutos, sam
Landau 8.12 49.2|1275 Cidade Livre de Land;1287 Cidade Livre de Land;1299 Cidade Livre de Land
Quilengues 14.08 -14.08|1275 Povos bantos;1287 Povos bantos;1299 Povos bantos
Caconda 15.06 -13.74|1275 Povos bantos;1287 Povos bantos;1299 Povos bantos
Colmar 7.36 48.08|1275 Alsácia (bispado de Estrasburgo, Décapol;1287 Alsácia (bispado de Estrasburgo, Décapol;1299 Alsácia (bispado de Estrasburgo, Décapol
Philippsburg 8.45 49.23|1275 Principado-Bispado de Esp;1287 Principado-Bispado de Esp;1299 Principado-Bispado de Esp
Tobago -60.7 11.23|1275 Tobago (caribes);1287 Tobago (caribes);1299 Tobago (caribes)
Erfurt 11.03 50.98|1275 Cidade de E;1287 Cidade de E;1299 Cidade de E
Mannheim 8.47 49.49|1275 Eleitorado do Palatinado;1287 Eleitorado do Palatinado;1299 Eleitorado do Palatinado
Saarbrücken 7.0 49.24|1275 Condados de Nassau;1287 Condados de Nassau;1299 Condados de Nassau
Nova_York -73.95 40.72|1275 Lenapes;1287 Lenapes;1299 Lenapes
Braunau 13.04 48.26|1275 Ducado da Baviera;1287 Ducado da Baviera;1299 Ducado da Baviera
Montreal_ -73.6 45.5|1275 Caçadores-coletores da floresta subártic;1287 Caçadores-coletores da floresta subártic;1299 Caçadores-coletores da floresta subártic
Frankfurt 8.68 50.11|1275 Cidade Livre;1287 Cidade Livre;1299 Cidade Livre
Urumqi 87.6 43.8|1275 Oirates (dörbetes, torgutes, khoshut e z;1287 Oirates (dörbetes, torgutes, khoshut e z;1299 Oirates (dörbetes, torgutes, khoshut e z
Montreal -73.57 45.5|1275 Caçadores-coletores da floresta subártic;1287 Caçadores-coletores da floresta subártic;1299 Caçadores-coletores da floresta subártic
Pointe-à-Pitre -61.53 16.24|1275 Caribes;1287 Caribes;1299 Caribes
Kinmen 118.37 24.45|1275 Dinastia Ming;1287 Dinastia Ming;1299 Dinastia Ming
Hong_Kong 114.15 22.35|1275 Dinastia Ming;1287 Dinastia Ming;1299 Dinastia Ming
Palembang 104.75 -2.98|1275 Reino de Palembang;1287 Reino de Palembang;1299 Reino de Palembang
Guastalla 10.65 44.92|1275 Condado de Gua;1287 Condado de Gua;1299 Condado de Gua
Halberstadt 11.05 51.9|1275 Principado-Bispado de Halb;1287 Principado-Bispado de Halb;1299 Principado-Bispado de Halb
Dege 98.58 31.81|1275 Kham;1287 Kham;1299 Kham
Guiyang 106.7 26.6|1275 Dinastia Ming;1287 Dinastia Ming;1299 Dinastia Ming
Guilin 110.28 25.28|1275 Dinastia Ming;1287 Dinastia Ming;1299 Dinastia Ming
Zhoushan 122.1 30.05|1275 Dinastia Ming;1287 Dinastia Ming;1299 Dinastia Ming
Xiamen_45 118.1 24.5|1275 Dinastia Ming;1287 Dinastia Ming;1299 Dinastia Ming
Santa_Cruz_45 -64.75 17.73|1275 None;1287 None;1299 None
Xiamen 118.1 24.47|1275 Dinastia Ming;1287 Dinastia Ming;1299 Dinastia Ming
Santa_Cruz -64.75 17.73|1275 None;1287 None;1299 None
Bremen_Stade 9.47 53.6|1275 Príncipe-Arcebispado d;1287 Príncipe-Arcebispado d;1299 Príncipe-Arcebispado d
Nizhnekolymsk 160.9 68.5|1275 Povos da Sibéria (even;1287 Povos da Sibéria (even;1299 Povos da Sibéria (even
Xining 101.77 36.62|1275 Dinastia Ming;1287 Dinastia Ming;1299 Dinastia Ming
Castries -60.99 14.01|1275 Caribes;1287 Caribes;1299 Caribes
Richmond -77.44 37.54|1275 Povos algonquinos do l;1287 Povos algonquinos do l;1299 Povos algonquinos do l
Aberdeen -2.15 57.15|1275 Reino da Esc;1287 Reino da Esc;1299 Reino da Esc
Orange 4.81 44.14|1275 Principado de Or;1287 Principado de Or;1299 Principado de Or
Copenhague_45 12.53 55.67|1275 Dinamarca-N;1287 Dinamarca-N;1299 Dinamarca-N
Trondheim 10.4 63.4|1275 Dinamarca-N;1287 Dinamarca-N;1299 Dinamarca-N
Chita 113.5 52.05|1275 Transba;1287 Transba;1299 Transba
Ha_Tinh 105.88 18.34|1275 Đại Việt (d;1287 Đại Việt (d;1299 Đại Việt (d
Cidade_do_Cabo 18.45 -33.95|1275 Povos cois;1287 Povos cois;1299 Povos cois
Paramaribo -55.2 5.82|1275 Povos da Gui;1287 Povos da Gui;1299 Povos da Gui
Erie_PA -80.08 42.1|1275 Eries;1287 Eries;1299 Eries
Nerchinsk 116.55 51.98|1275 Transbai;1287 Transbai;1299 Transbai
Caiena -52.33 4.92|1275 Povos da Gui;1287 Povos da Gui;1299 Povos da Gui
Saint-Louis -16.5 16.03|1275 Povos e che;1287 Povos e che;1299 Povos e che
Heraclião 25.13 35.33|1275 República de V;1287 República de V;1299 República de V
Dinant 4.92 50.255|1275 Principado-Bispado de L;1287 Principado-Bispado de L;1299 Principado-Bispado de L
Estrasburgo 7.75 48.58|1275 Cidade Livre;1287 Cidade Livre;1299 Cidade Livre
Zweibrücken 7.36 49.25|1275 Ducado do Pal;1287 Ducado do Pal;1299 Ducado do Pal
Halle 11.97 51.48|1275 Arcebispado;1287 Arcebispado;1299 Arcebispado
Brunsvique 10.52 52.27|1275 Cidade de B;1287 Cidade de B;1299 Cidade de B
Oldenburg 8.21 53.14|1275 Condado de Old;1287 Condado de Old;1299 Condado de Old
Khotyn 26.49 48.51|1275 Principado da Mol;1287 Principado da Mol;1299 Principado da Mol
Hualien 121.55 23.98|1275 Povos indígenas de T;1287 Povos indígenas de T;1299 Povos indígenas de T
Guam 144.79 13.45|1275 Guam (c;1287 Guam (c;1299 Guam (c
Filadélfia -75.17 39.98|1275 Lenapes;1287 Lenapes;1299 Lenapes
Cafayate -65.98 -26.07|1275 Vales;1287 Vales;1299 Vales
Ayawaso -0.28 5.68|1275 Reino de Acra;1287 Reino de Acra;1299 Reino de Acra
Bulawayo 28.58 -20.15|1275 Reino de Butua;1287 Reino de Butua;1299 Reino de Butua
Dubrovnik 18.1 42.65|1275 República de Rag;1287 República de Rag;1299 República de Rag
Iași 27.59 47.16|1275 Principado da Mol;1287 Principado da Mol;1299 Principado da Mol
Abakan 91.4 53.7|1275 Quirguizes;1287 Quirguizes;1299 Quirguizes
Saigon 106.7 10.78|1275 Reino do Camb;1287 Reino do Camb;1299 Reino do Camb
Havana -82.38 23.13|1275 Cuba/Capitania;1287 Cuba/Capitania;1299 Cuba/Capitania
Hotin 26.49 48.51|1275 Principado da Moldávia;1287 Principado da Moldávia;1299 Principado da Moldávia
Petropavlovsk-Kamchatski 158.65 53.02|1275 Itelmenes;1287 Itelmenes;1299 Itelmenes
Bencoolen 102.26 -3.8|1275 Sumatra;1287 Sumatra;1299 Sumatra
Lexington -84.5 38.04|1275 Vale do Ohio;1287 Vale do Ohio;1299 Vale do Ohio
Columbus -83.0 39.96|1275 Vale do Ohio;1287 Vale do Ohio;1299 Vale do Ohio
Barcelonnette 6.65 44.39|1275 Ducado de Sab;1287 Ducado de Sab;1299 Ducado de Sab
Liège 5.57 50.64|1275 Principado-Bispado de Liège;1287 Principado-Bispado de Liège;1299 Principado-Bispado de Liège
Celle 10.08 52.62|1275 Principado de Lun;1287 Principado de Lun;1299 Principado de Lun
Quedlinburg 11.15 51.79|1275 Estados men;1287 Estados men;1299 Estados men
Nordhausen 10.79 51.5|1275 Estados men;1287 Estados men;1299 Estados men
Paramushir 155.8 50.35|1275 Ainus;1287 Ainus;1299 Ainus
Simushir 152.0 47.0|1275 Ainus;1287 Ainus;1299 Ainus
Kunashir 145.9 44.15|1275 Ainus;1287 Ainus;1299 Ainus
Kythira 23.0 36.2|1275 República de Ven;1287 República de Ven;1299 República de Ven
Nassau -77.35 25.06|1275 Bahamas;1287 Bahamas;1299 Bahamas
Ha_Tien 104.49 10.38|1275 Reino do Cam;1287 Reino do Cam;1299 Reino do Cam
Champasak 105.87 14.89|1275 Reino de Lan;1287 Reino de Lan;1299 Reino de Lan
Anadyr 177.0 64.8|1275 Chukotka;1287 Chukotka;1299 Chukotka
Barnaul 83.77 53.35|1275 Altai;1287 Altai;1299 Altai
Iqaluit -68.52 63.75|1275 Inuítes;1287 Inuítes;1299 Inuítes
Kuujjuaq -68.4 58.1|1275 Innus;1287 Innus;1299 Innus
Hanau 8.92 50.13|1275 Condado de Han;1287 Condado de Han;1299 Condado de Han
Craiova 23.8 44.32|1275 Principado da Val;1287 Principado da Val;1299 Principado da Val
Trivandrum 76.94 8.52|1275 Reino de Ven;1287 Reino de Ven;1299 Reino de Ven
Bhawanipatna 83.16 19.91|1275 Reino de Kal;1287 Reino de Kal;1299 Reino de Kal
Vĩnh_Long 105.97 10.25|1275 Reino do Cam;1287 Reino do Cam;1299 Reino do Cam
Cần_Thơ 105.78 10.04|1275 Reino do Cam;1287 Reino do Cam;1299 Reino do Cam
Allada 2.15 6.66|1275 Reino de All;1287 Reino de All;1299 Reino de All
Labé -12.28 11.32|1275 Povos;1287 Povos;1299 Povos
Riad 46.72 24.63|1275 Tribos;1287 Tribos;1299 Tribos
Natchez -91.4 31.56|1275 Natchez;1287 Natchez;1299 Natchez
Vila_Boa_de_Goiás -50.14 -15.93|1275 Povos;1287 Povos;1299 Povos
Nuuk -51.74 64.18|1275 Groenlândia (in;1287 Groenlândia (in;1299 Groenlândia (in
Swellendam 20.44 -34.02|1275 Povos coi;1287 Povos coi;1299 Povos coi
Bakhchysarai 33.86 44.75|1275 Canato da Crim;1287 Canato da Crim;1299 Canato da Crim
Kottayam 76.52 9.59|1275 Principados do c;1287 Principados do c;1299 Principados do c
Ras_al-Khaimah 55.96 25.78|1275 Xeicados;1287 Xeicados;1299 Xeicados
Kyebi -0.55 6.17|1275 Estados ak;1287 Estados ak;1299 Estados ak
Rio_Grande -52.1 -32.03|1275 Povos/Charrua/Minuano;1287 Povos/Charrua/Minuano;1299 Povos/Charrua/Minuano
Nioro -9.59 15.23|1275 Povos/Tribos;1287 Povos/Tribos;1299 Povos/Tribos
Porto_Alegre -51.23 -30.03|1275 Povos;1287 Povos;1299 Povos
Syracuse -76.15 43.05|1275 Confederação Haud;1287 Confederação Haud;1299 Confederação Haud
Echota -84.2 35.5|1275 Nação Cher;1287 Nação Cher;1299 Nação Cher
Victoria_SC 55.45 -4.62|1275 */-;1287 */-;1299 */-
Port_Stanley -59.79 -51.52|1275 */-/Ilhas Mal;1287 */-/Ilhas Mal;1299 */-/Ilhas Mal
Veneza 12.33 45.44|1275 República de Ven;1287 República de Ven;1299 República de Ven
Roma 12.48 41.89|1275 Estados Papais;1287 Estados Papais;1299 Estados Papais
Salzburgo 13.04 47.8|1275 Principado-Arce;1287 Principado-Arce;1299 Principado-Arce
Nuremberg 11.08 49.45|1275 Cidade Livre Imperial de Nur;1287 Cidade Livre Imperial de Nur;1299 Cidade Livre Imperial de Nur
Hamburgo 10.0 53.55|1275 Cidade Livre;1287 Cidade Livre;1299 Cidade Livre
Douglas -4.48 54.15|1275 Senhorio de Man;1287 Senhorio de Man;1299 Senhorio de Man
Melitopol 35.37 46.85|1275 Canato da Cri;1287 Canato da Cri;1299 Canato da Cri
Leh 77.58 34.16|1275 Reino de Lad;1287 Reino de Lad;1299 Reino de Lad
Bhuj 69.67 23.25|1275 Reino de Kut;1287 Reino de Kut;1299 Reino de Kut
Ranchi 85.33 23.36|1275 Chefias;1287 Chefias;1299 Chefias
Jabalpur 79.95 23.17|1275 Reino de Gar;1287 Reino de Gar;1299 Reino de Gar
Jagdalpur 82.02 19.08|1275 Reino de Bas;1287 Reino de Bas;1299 Reino de Bas
Jumla 82.18 29.27|1275 Reinos Bai;1287 Reinos Bai;1299 Reinos Bai
Almora 79.66 29.6|1275 Reino de Kum;1287 Reino de Kum;1299 Reino de Kum
Imphal 93.94 24.81|1275 Reino de Man;1287 Reino de Man;1299 Reino de Man
Bangcoc 100.5 13.75|1275 Reino de Ayu;1287 Reino de Ayu;1299 Reino de Ayu
Patani 101.27 6.87|1275 Reino de Ayu/Sultanato de Pat;1287 Reino de Ayu/Sultanato de Pat;1299 Reino de Ayu/Sultanato de Pat
Phnom_Penh 104.92 11.56|1275 Reino do Cam;1287 Reino do Cam;1299 Reino do Cam
Penang 100.33 5.41|1275 Kedah;1287 Kedah;1299 Kedah
Banyuwangi 114.37 -8.22|1275 Reino de Bla;1287 Reino de Bla;1299 Reino de Bla
Naha 127.68 26.21|1275 Reino de Ry/Reino das Ry/Ryukyu;1287 Reino de Ry/Reino das Ry/Ryukyu;1299 Reino de Ry/Reino das Ry/Ryukyu
Murzuq 13.92 25.92|1275 Fezzan;1287 Fezzan;1299 Fezzan
Kilwa 39.51 -8.96|1275 Sultanato de Kil;1287 Sultanato de Kil;1299 Sultanato de Kil
Oió 3.93 7.85|1275 Império de Oió;1287 Império de Oió;1299 Império de Oió
Kano 8.52 12.0|1275 Estados hau;1287 Estados hau;1299 Estados hau
Graaff-Reinet 24.53 -32.25|1275 Povos/Khoi/San;1287 Povos/Khoi/San;1299 Povos/Khoi/San
Chattanooga -85.31 35.05|1275 Reserva/Nação Che;1287 Reserva/Nação Che;1299 Reserva/Nação Che
San_Francisco -122.42 37.77|1275 */-;1287 */-;1299 */-
San_Diego -117.16 32.72|1275 */-;1287 */-;1299 */-
Kingston -76.79 17.97|1275 Jamaica/Índias Ocid;1287 Jamaica/Índias Ocid;1299 Jamaica/Índias Ocid
Sydney 151.21 -33.87|1275 Povos;1287 Povos;1299 Povos
Alice_Springs 133.88 -23.7|1275 Arrernte;1287 Arrernte;1299 Arrernte
Auckland 174.76 -36.85|1275 Nova Zel;1287 Nova Zel;1299 Nova Zel
Honolulu -157.86 21.31|1275 Reino/Reinos/Ilhas Hav;1287 Reino/Reinos/Ilhas Hav;1299 Reino/Reinos/Ilhas Hav
Papeete -149.57 -17.54|1275 Taiti/Reino/Povos;1287 Taiti/Reino/Povos;1299 Taiti/Reino/Povos'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in re.split(r';(?! )',r):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q in('-','*None') if x in('*','-') else q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
