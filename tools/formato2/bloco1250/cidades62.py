"""Prova do bloco 1250-1274: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades62.py [b62-formas.json]"""
import json,re,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b62-formas.json')); S=[s for s in S if s['y0']<=1885]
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
T='''Paris 2.35 48.86|1250 Reino da Fra;1274 Reino da Fra
Toulouse 1.44 43.6|1250 Condado de Toulouse (Afo;1270 Condado de Toulouse (Afo;1271 Reino da Fra
Albi 2.15 43.93|1270 Condado de Toulouse (Afo;1271 Reino da Fra
Bordeaux -.58 44.84|1250 Guiena (Ing;1274 Guiena (Ing
Dijon 5.04 47.32|1271 Ducado da Borgonha (Hug;1272 Ducado da Borgonha (Rob
Caernarfon -4.27 53.14|1250 Gwynedd;1257 Gwynedd;1258 Principado de Gales (Lly;1274 Principado de Gales (Lly
Denbigh -3.42 53.18|1255 Reino da Ing;1256 Gwynedd;1258 Principado de Gales (Lly
Welshpool -3.15 52.66|1256 Reino da Ing;1257 Gwynedd;1274 Principado de Gales (Lly
Brecon -3.39 51.95|1261 Reino da Ing;1262 Principado de Gales (Lly
Edimburgo -3.2 55.93|1250 Reino da Esc;1274 Reino da Esc
Stornoway -6.38 58.2|1265 Reino de Man;1266 Reino da Esc
Douglas -4.48 54.15|1265 Reino de Man;1266 Reino da Esc
Reykjavik -21.6 64.1|1261 Comunidade Livre;1262 Reino da Nor
Estocolmo 18.07 59.33|1250 Reino da Sué;1274 Reino da Sué
Viena 16.37 48.21|1250 Ducado da Áustria (dis;1251 Áustria (Ota;1260 Áustria e Estíria (Ota;1269 Áustria, Est
Graz 15.44 47.07|1253 Áustria (Ota;1254 Estíria (sob;1259 Estíria (sob;1260 Áustria e Estíria (Ota
Klagenfurt 14.31 46.62|1250 Caríntia e Car;1268 Caríntia e Car;1269 Áustria, Est
Praga 14.42 50.09|1252 Reino da Boêmia (Ven;1253 Reino da Boêmia (Ota
Munique 11.58 48.14|1252 Ducado da Baviera (Otão;1253 Ducado da Baviera (Luí;1254 Ducado da Baviera (Luí;1255 Alta Bav
Landshut 12.15 48.54|1254 Ducado da Baviera (Luí;1255 Baixa Bav
Kaliningrad 20.51 54.71|1254 Sambianos;1255 Estado da Ordem;1274 Estado da Ordem
Bartoszyce 20.81 54.25|1259 Estado da Ordem;1260 Prussianos;1273 Prussianos;1274 Estado da Ordem
Gdańsk 18.65 54.35|1265 Pomerélia;1271 Gdańsk (ocup;1272 Pomerélia
Dobele 23.28 56.62|1253 Semigália;1254 Estado da Ordem;1259 Semigália;1272 Estado da Ordem
Navahrudak 25.82 53.6|1254 Reino da Galícia;1257 Reino da Galícia
Vilnius 25.28 54.69|1252 Grão-Ducado da Lit;1253 Reino da Lit;1262 Reino da Lit;1263 Grão-Ducado da Lit
Lviv 24.03 49.84|1253 Reino da Galícia;1263 Reino da Galícia;1264 Galícia e Vol
Budapeste 19.04 47.5|1250 Reino da Hun;1274 Reino da Hun
Cluj 23.6 46.77|1261 Reino da Hun;1262 Hungria oriental;1269 Hungria oriental;1270 Reino da Hun
Tarnovo 25.62 43.08|1255 Império Búlgaro (Mig;1256 Império Búlgaro (Mit;1257 Império Búlgaro (Con
Constantinopla 28.95 41.02|1260 Império Lat;1261 Império Biz
Niceia 29.72 40.43|1260 Império de Nic;1261 Império Biz
Salônica 22.94 40.64|1250 Império de Nic;1260 Império de Nic;1261 Império Biz
Durrës 19.45 41.32|1255 Despotado do Épi;1256 Império de Nic;1258 Reino da Sicília (Man;1265 Reino da Sicília (Man;1266 Despotado do Épi;1272 Reino da Alb
Ioannina 20.85 39.66|1250 Despotado do Épi;1274 Despotado do Épi
Mistra 22.37 37.07|1261 Principado da Aca;1262 Império Biz
Atenas 23.73 37.98|1262 Senhorio de Ate;1263 Ducado de Ate
Milão 9.19 45.46|1258 Comuna de Mil;1259 Senhorio de Milão (Del
Verona 10.99 45.44|1258 Senhorio de Ezz;1259 Comuna de Ver;1261 Comuna de Ver
Pádua 11.88 45.41|1255 Senhorio de Ezz;1256 Comuna de Pád
Palermo 13.36 38.12|1253 Reino da Sicília (Conrad;1254 Reino da Sicília (Conradi;1258 Reino da Sicília (Man;1265 Reino da Sicília (Man;1266 Reino da Sicília (Car
Cagliari 9.11 39.22|1257 Juizado de Cag
Múrcia -1.13 37.99|1250 Reino de Múrcia;1265 Reino de Múrcia;1266 Coroa de Cas
Huelva -6.95 37.26|1261 Taifa de Nie;1262 Coroa de Cas
Ceuta -5.32 35.89|1250 Ceuta e Tân;1272 Ceuta e Tân
Marraquexe -7.99 31.63|1268 Califado Alm;1269 Sultanato Mer
Fez -5.0 34.03|1250 Sultanato Mer;1274 Sultanato Mer
Tunes 10.17 36.8|1250 Reino Haf;1274 Reino Haf
Cairo 31.24 30.04|1250 Sultanato Mam;1274 Sultanato Mam
Damasco 36.3 33.51|1259 Aiúbidas;1260 Sultanato Mam
Alepo 37.16 36.2|1259 Aiúbidas;1260 Sultanato Mam
Kerak 35.7 31.18|1262 Emirado de Ker;1263 Sultanato Mam
Jerusalém 35.23 31.78|1259 Aiúbidas;1260 Sultanato Mam
Acre 35.08 32.92|1250 Reino de Jer;1274 Reino de Jer
Antioquia 36.16 36.2|1267 Principado de Ant;1268 Sultanato Mam
Bagdá 44.39 33.34|1257 Califado Abá;1258 Ilcanato
Mosul 43.13 36.34|1261 Mosul (Badr;1262 Ilcanato
Tabriz 46.29 38.08|1255 Império Mon;1256 Ilcanato
Alamut 50.59 36.44|1255 Estado niz;1256 Ilcanato
Tbilisi 44.79 41.72|1250 Reino da Geó;1274 Reino da Geó
Konya 32.48 37.87|1250 Sultanato de Rum;1274 Sultanato de Rum
Sinop 35.15 42.02|1253 Sultanato de Rum;1254 Império de Tre;1264 Império de Tre
Samarcanda 66.97 39.65|1260 Império Mon;1261 Canato de Cha
Pequim 116.4 39.9|1250 Império Mon;1270 Império Mon;1271 Império Yuan
Dali 100.2 25.6|1252 Reino de Dal;1253 Império Mon;1271 Império Yuan
Hangzhou 120.16 30.27|1250 Dinastia Song;1274 Dinastia Song
Xiangyang 112.14 32.02|1272 Dinastia Song;1273 Império Yuan
Seul 126.98 37.57|1250 Goryeo;1274 Goryeo
Jeju 126.53 33.5|1269 Goryeo;1270 Jeju;1272 Jeju
Délhi 77.2 28.6|1250 Sultanato de Délhi (dinastia mam;1274 Sultanato de Délhi (dinastia mam
Malda 88.14 25.0|1254 Sultanato de Délhi;1255 Lakhnauti;1257 Sultanato de Délhi
Dambadeniya 80.15 7.37|1250 Reino de Dam;1271 Reino de Dam
Bagan 94.87 21.17|1250 Reino de Pag;1274 Reino de Pag
Lalibela 39.05 12.03|1269 Reino Zag;1270 Império Et
Novgorod 31.27 58.52|1250 República de Nov;1274 República de Nov
Divriği 38.12 39.37|1250 Mengujek;1251 Mengujek;1252 Sultanato de Rum
Innsbruck 11.4 47.27|1250 Tirol (Mei;1262 Tirol (Mei;1274 Tirol (Mei
Palma 2.65 39.57|1250 Coroa de Ara;1262 Coroa de Ara;1274 Coroa de Ara
Fuzhou 119.3 26.08|1250 Dinastia Song;1262 Dinastia Song;1274 Dinastia Song
Warangal 79.6 17.97|1250 Reino Kak;1262 Reino Kak;1274 Reino Kak
Daulatabad 75.21 19.94|1250 Reino Yad;1262 Reino Yad;1274 Reino Yad
Tlemcen -1.32 34.88|1250 Reino Zian;1262 Reino Zian;1274 Reino Zian
Dublin -6.26 53.35|1250 Reino da Ing;1262 Reino da Ing;1274 Reino da Ing
Trenčín 18.04 48.89|1250 Reino da Hun;1262 Reino da Hun;1274 Reino da Hun
Oristano 8.6 39.9|1250 Juizado de Arb;1262 Juizado de Arb;1274 Juizado de Arb
Madurai 78.12 9.92|1250 Reino Pan;1262 Reino Pan;1274 Reino Pan
Calais 1.86 50.95|1250 Reino da Fra;1262 Reino da Fra;1274 Reino da Fra
Abbeville 1.83 50.1|1250 Ponthieu;1262 Ponthieu;1274 Ponthieu
Perpignan 2.9 42.7|1250 Reino de Maiorca;1262 Reino de Maiorca;1274 Reino de Maiorca
Mostar 17.81 43.34|1250 Reino da Sér;1262 Reino da Sér;1274 Reino da Sér
Bursa 29.06 40.18|1250 Império Biz;1262 Império Biz;1274 Império Biz
Płock 19.7 52.55|1250 Ducado da Mas;1262 Ducado da Mas;1274 Ducado da Mas
Lausana_Moudon 6.8 46.67|1250 Baronia de Vaud;1262 Baronia de Vaud;1274 Baronia de Vaud
Bruxelas 4.35 50.85|1250 Ducado de Brabante (Jo;1262 Ducado de Brabante (Jo;1274 Ducado de Brabante (Jo
Świdnica 16.49 50.84|1250 Ducado de Świd;1262 Ducado de Świd;1274 Ducado de Świd
Freiburg 7.85 48.0|1250 Condado de Fre;1262 Condado de Fre;1274 Condado de Fre
Zurique 8.65 47.4|1250 Cidade Livre;1262 Cidade Livre;1274 Cidade Livre
Lüneburg 10.41 53.25|1250 Principado de Lün;1262 Principado de Lün;1274 Principado de Lün
Schwerin 11.41 53.63|1250 Condado de Schw;1262 Condado de Schw;1274 Condado de Schw
Arnsberg 8.08 51.4|1250 Condado de Arn;1262 Condado de Arn;1274 Condado de Arn
Bergen 5.33 60.39|1250 Reino da Noruega (Mag;1262 Reino da Noruega (Mag;1274 Reino da Noruega (Mag
Visby 18.3 57.63|1250 Reino da Suécia;1262 Reino da Suécia;1274 Reino da Suécia
Gênova 8.93 44.41|1250 República de Gên;1262 República de Gên;1274 República de Gên
Pavia 9.16 45.19|1250 Pavia;1262 Pavia;1274 Pavia
Forlì 12.04 44.22|1250 Forlì;1262 Forlì;1274 Forlì
Viterbo 12.11 42.42|1250 Viterbo e;1262 Viterbo e;1274 Viterbo e
Volterra 10.86 43.4|1250 Comuna de Vol;1262 Comuna de Vol;1274 Comuna de Vol
Trieste 13.77 45.65|1250 Comuna de Tri;1262 Comuna de Tri;1274 Comuna de Tri
Barcelona 2.17 41.39|1250 Coroa de Ara;1262 Coroa de Ara;1274 Coroa de Ara
Sevilha -5.98 37.39|1250 Coroa de Cas;1262 Coroa de Cas;1274 Coroa de Cas
Ronda -5.17 36.74|1250 Sultanato Mer;1262 Sultanato Mer;1274 Sultanato Mer
Vidin 22.87 43.99|1250 Império Búl;1262 Império Búl;1274 Império Búl
Belgrado_Kragujevac 20.92 44.01|1250 Império Sér;1262 Império Sér;1274 Império Sér
Vlorë 19.49 40.47|1250 Império Sér;1262 Império Sér;1274 Império Sér
Edirne 26.55 41.68|1250 Império Biz;1262 Império Biz;1274 Império Biz
Bucareste 26.1 44.43|1250 Principado da Val;1262 Principado da Val;1274 Principado da Val
Suceava 26.25 47.65|1250 Moldávia (mar;1262 Moldávia (mar;1274 Moldávia (mar
Kiev 30.52 50.45|1250 Principado de Kie;1262 Principado de Kie;1274 Principado de Kie
Chernihiv 31.29 51.5|1250 Chernigov;1262 Chernigov;1274 Chernigov
Briansk 34.36 53.24|1250 Principado de Bri;1262 Principado de Bri;1274 Principado de Bri
Moscou 37.62 55.75|1250 Grão-Principado de Mos;1262 Grão-Principado de Mos;1274 Grão-Principado de Mos
Sarai 47.0 47.2|1250 Horda de Ouro;1262 Horda de Ouro;1274 Horda de Ouro
Azov 39.42 47.11|1250 Horda de Ouro;1262 Horda de Ouro;1274 Horda de Ouro
Urgench 59.14 42.33|1250 Horda de Ouro;1262 Horda de Ouro;1274 Horda de Ouro
Ancara 32.86 39.93|1250 Sultanato de Ere;1262 Sultanato de Ere;1274 Sultanato de Ere
Sis_Kozan 35.81 37.45|1250 Reino Armênio;1262 Reino Armênio;1274 Reino Armênio
Kerman 57.08 30.28|1250 Yazd e;1262 Yazd e;1274 Yazd e
Gorgan 54.43 36.84|1250 Khorasan;1262 Khorasan;1274 Khorasan
Sonargaon_Daca 90.4 23.75|1250 Bengala ori;1262 Bengala ori;1274 Bengala ori
Pandua_Gaur 88.13 24.95|1250 Bengala oci;1262 Bengala oci;1274 Bengala oci
Kanchipuram 79.7 12.83|1250 Tondaim;1262 Tondaim;1274 Tondaim
Thatta 67.92 24.75|1250 Sind (din;1262 Sind (din;1274 Sind (din
Ayutthaya_Suphan 100.12 14.47|1250 Reino de Sup;1262 Reino de Sup;1274 Reino de Sup
Lopburi 100.65 14.8|1250 Reino de Lav;1262 Reino de Lav;1274 Reino de Lav
Pinya_Ava 96.0 21.75|1250 Reino de Pin;1262 Reino de Pin;1274 Reino de Pin
Monywa 95.14 22.11|1250 Reino de Sag;1262 Reino de Sag;1274 Reino de Sag
Xian 108.94 34.27|1250 Império Yuan;1262 Império Yuan;1274 Império Yuan
Lhasa 91.1 29.65|1250 Tibete (Sak;1262 Tibete (Sak;1274 Tibete (Sak
Kaesong 126.55 37.97|1250 Reino de Goryeo;1262 Reino de Goryeo;1274 Reino de Goryeo
Hamhung 127.54 39.92|1250 Império Yuan;1262 Império Yuan;1274 Império Yuan
Trípoli 13.18 32.85|1250 Trípoli (Banu Th;1262 Trípoli (Banu Th;1274 Trípoli (Banu Th
Dongola 30.48 19.17|1250 Makúria;1262 Makúria;1274 Makúria
Timbuctu -3.0 16.77|1250 Império do Mali;1262 Império do Mali;1274 Império do Mali
Tenochtitlan -99.13 19.43|1250 *;1262 *;1274 *
Kunming 102.71 25.04|1250 Império Yuan;1262 Império Yuan;1274 Império Yuan
Brest -4.49 48.39|1250 Brest (Ing;1262 Brest (Ing;1274 Brest (Ing
Besançon_Dole 5.49 47.1|1250 Artois e;1262 Artois e;1274 Artois e
Arnhem 5.91 51.98|1250 Ducado de Gueldres;1262 Ducado de Gueldres;1274 Ducado de Gueldres
Jülich 6.36 50.92|1250 Ducado de Jül;1262 Ducado de Jül;1274 Ducado de Jül
Brno 16.61 49.2|1250 Margraviato da Mor;1262 Margraviato da Mor;1274 Margraviato da Mor
Erfurt_Gota 10.71 50.95|1250 Turíngia e;1262 Turíngia e;1274 Turíngia e
Malmö 13.0 55.6|1250 Castelos;1262 Castelos;1274 Castelos
Lochmaben -3.44 55.13|1250 Reino da Ing;1262 Reino da Ing;1274 Reino da Ing
Belluno 12.21 46.14|1250 Terras dos Hab;1262 Terras dos Hab;1274 Terras dos Hab
Pisa 10.4 43.72|1250 República de Pisa;1262 República de Pisa;1274 República de Pisa
Siena 11.33 43.32|1250 República de Siena;1262 República de Siena;1274 República de Siena
Perugia 12.39 43.11|1250 Comuna de Per;1262 Comuna de Per;1274 Comuna de Per
Corte 9.15 42.31|1250 Córsega;1262 Córsega;1274 Córsega
Nice 7.27 43.7|1250 Condado da Prov;1262 Condado da Prov;1274 Condado da Prov
Varna 27.91 43.21|1250 Despotado da Dob;1262 Despotado da Dob;1274 Despotado da Dob
Sófia 23.32 42.7|1250 Czarado da Bul;1262 Czarado da Bul;1274 Czarado da Bul
Prilep 21.55 41.35|1250 Reino de Pri;1262 Reino de Pri;1274 Reino de Pri
Pristina 21.17 42.67|1250 Terras dos Bra;1262 Terras dos Bra;1274 Terras dos Bra
Kruševac 21.33 43.58|1250 Principado da Sérvia (Laz;1262 Principado da Sérvia (Laz;1274 Principado da Sérvia (Laz
Tessalônica 22.95 40.64|1250 Império Biz;1262 Império Biz;1274 Império Biz
Corfu 19.88 39.6|1250 Reino de Nápoles;1262 Reino de Nápoles;1274 Reino de Nápoles
Kayseri 35.48 38.72|1250 Sultanato de Ere;1262 Sultanato de Ere;1274 Sultanato de Ere
Smolensk 32.05 54.78|1250 Principado de Smo;1262 Principado de Smo;1274 Principado de Smo
Nizhny_Novgorod 44.0 56.32|1250 Principado de Niz;1262 Principado de Niz;1274 Principado de Niz
Astracã_Sarai 47.0 47.2|1250 Horda;1262 Horda;1274 Horda
Herat 62.2 34.35|1250 Herat (din;1262 Herat (din;1274 Herat (din
Sabzevar 57.68 36.21|1250 Sarbad;1262 Sarbad;1274 Sarbad
Goa 73.9 15.4|1250 Sultanato Bah;1262 Sultanato Bah;1274 Sultanato Bah
Yoshino 135.86 34.36|1250 Corte do Sul;1262 Corte do Sul;1274 Corte do Sul
Hanói 105.85 21.03|1250 Đại Việt (dinastia Tr;1262 Đại Việt (dinastia Tr;1274 Đại Việt (dinastia Tr
Singapura 103.85 1.29|1250 Reino de Sin;1262 Reino de Sin;1274 Reino de Sin
Rouen 1.1 49.44|1250 Reino da Fra;1262 Reino da Fra;1274 Reino da Fra
Orléans 1.9 47.9|1250 Reino da Fra;1262 Reino da Fra;1274 Reino da Fra
Haia 4.31 52.08|1250 Holanda, Zelândia e Hainaut (W;1262 Holanda, Zelândia e Hainaut (W;1274 Holanda, Zelândia e Hainaut (W
Harlech -4.11 52.86|1250 Reino da Ing;1262 Reino da Ing;1274 Reino da Ing
Wittenberg 12.65 51.87|1250 Eleitorado da Sax;1262 Eleitorado da Sax;1274 Eleitorado da Sax
Dresden 13.74 51.05|1250 Margraviato de Mei;1262 Margraviato de Mei;1274 Margraviato de Mei
Kaunas 23.9 54.9|1250 Grão-Ducado da Lit;1262 Grão-Ducado da Lit;1274 Grão-Ducado da Lit
Udine 13.24 46.06|1250 Patriarcado de Aqu;1262 Patriarcado de Aqu;1274 Patriarcado de Aqu
Malaca 102.25 2.2|1250 Chefias mal;1262 Chefias mal;1274 Chefias mal
Sukhothai 99.8 17.0|1250 Reino de Suk;1262 Reino de Suk;1274 Reino de Suk
Texcoco -98.88 19.51|1250 Acolhuacan;1262 Acolhuacan;1274 Acolhuacan
Sassari 8.56 40.73|1250 Julgado;1262 Julgado;1274 Julgado
Alghero 8.32 40.56|1250 Coroa de Ara;1262 Coroa de Ara;1274 Coroa de Ara
Reims 4.03 49.25|1250 França (Hen;1262 França (Hen;1274 França (Hen
Le_Mans .2 48.0|1250 França (Hen;1262 França (Hen;1274 França (Hen
Amiens 2.3 49.89|1250 França (Hen;1262 França (Hen;1274 França (Hen
Ingolstadt 11.42 48.76|1250 Ducado da Baviera-Ing;1262 Ducado da Baviera-Ing;1274 Ducado da Baviera-Ing
Ravena 12.2 44.42|1250 Senhorio de Rav;1262 Senhorio de Rav;1274 Senhorio de Rav
Krujë 19.79 41.51|1250 Império Oto;1262 Império Oto;1274 Império Oto
İzmir 27.14 38.42|1250 Beilhique de Ayd;1262 Beilhique de Ayd;1274 Beilhique de Ayd
Cazã 49.1 55.79|1250 Horda de;1262 Horda de;1274 Horda de
Baçorá 47.8 30.48|1250 Jalaíridas;1262 Jalaíridas;1274 Jalaíridas
Multan 71.45 30.2|1250 Sultanato de Délhi (din;1262 Sultanato de Délhi (din;1274 Sultanato de Délhi (din
Cuttack 85.88 20.46|1250 Reino dos Gan;1262 Reino dos Gan;1274 Reino dos Gan
Jaffna 80.02 9.67|1250 Reino de Jaf;1262 Reino de Jaf;1274 Reino de Jaf
Mayapan -89.46 20.63|1250 Liga de May;1262 Liga de May;1274 Liga de May
Cusco -71.97 -13.52|1250 Reino de Cus;1262 Reino de Cus;1274 Reino de Cus
Calcídia 23.6 38.46|1250 República de Ven;1262 República de Ven;1274 República de Ven
Mitilene 26.55 39.1|1250 Senhorio de Les;1262 Senhorio de Les;1274 Senhorio de Les
Trebizonda 39.72 41.0|1250 Império de Tre;1262 Império de Tre;1274 Império de Tre
Sinope 35.08 41.97|1250 Beilhique de Can;1262 Beilhique de Can;1274 Beilhique de Can
Alanya 32.0 36.55|1250 Beilhique de Ala;1262 Beilhique de Ala;1274 Beilhique de Ala
Jajce 17.27 44.34|1250 Reino da Bós;1262 Reino da Bós;1274 Reino da Bós
Caffa 35.38 45.03|1250 Gazária;1262 Gazária;1274 Gazária
Mangup 33.81 44.6|1250 Principado de The;1262 Principado de The;1274 Principado de The
Kilia 29.26 45.45|1250 Principado da Val;1262 Principado da Val;1274 Principado da Val
Yaroslavl 39.89 57.63|1250 Principado de Yar;1262 Principado de Yar;1274 Principado de Yar
Rostov 39.41 57.19|1250 Principado de Ros;1262 Principado de Ros;1274 Principado de Ros
Chojnice 17.56 53.7|1250 Estado da Ord;1262 Estado da Ord;1274 Estado da Ord
Malbork 19.03 54.04|1250 Estado da Ord;1262 Estado da Ord;1274 Estado da Ord
Königsberg 20.51 54.71|1250 Estado da Ord;1262 Estado da Ord;1274 Estado da Ord
Celje 15.27 46.23|1250 Condado de Cil;1262 Condado de Cil;1274 Condado de Cil
Kiel 10.13 54.32|1250 Schleswig;1262 Schleswig;1274 Schleswig
Kirkwall -2.96 58.98|1250 Dinamarca;1262 Dinamarca;1274 Dinamarca
Bayonne -1.47 43.49|1250 Guiena;1262 Guiena;1274 Guiena
Auch .58 43.65|1250 Condado de Arm;1262 Condado de Arm;1274 Condado de Arm
Perpinhã 2.9 42.7|1250 Coroa de Ara;1262 Coroa de Ara;1274 Coroa de Ara
Tânger -5.81 35.77|1250 Sultanato Mer;1262 Sultanato Mer;1274 Sultanato Mer
Cesena 12.24 44.14|1250 Senhorio de Ces;1262 Senhorio de Ces;1274 Senhorio de Ces
Famagusta 33.94 35.12|1250 Famagusta;1262 Famagusta;1274 Famagusta
Junagadh 70.46 21.52|1250 Junagadh;1262 Junagadh;1274 Junagadh
Quy Nhơn 109.0 13.85|1250 Champa;1262 Champa;1274 Champa
Taizz 44.02 13.58|1250 Sultanato Ras;1262 Sultanato Ras;1274 Sultanato Ras
Tombuctu -3.0 16.77|1250 Tuaregues;1262 Tuaregues;1274 Tuaregues
Djenné -4.55 13.9|1250 Reino de Dje;1262 Reino de Dje;1274 Reino de Dje
Tlaxcala -98.24 19.32|1250 Tlax;1262 Tlax;1274 Tlax
Breslávia 17.03 51.11|1250 Reino da Boêmia;1262 Reino da Boêmia;1274 Reino da Boêmia
Nancy 6.18 48.69|1250 Ducado da Lorena;1262 Ducado da Lorena;1274 Ducado da Lorena
Toro -5.39 41.52|1250 Coroa de Castela;1262 Coroa de Castela;1274 Coroa de Castela
Nicósia 33.36 35.17|1250 *Reino de Chipre (Lusignan);1262 *Reino de Chipre (Lusignan);1274 *Reino de Chipre (Lusignan)
Vijaya 109.05 13.9|1250 Champa;1262 Champa;1274 Champa
Taraz 71.4 42.9|1250 Mogulistão;1262 Mogulistão;1274 Mogulistão
Oujda -1.9 34.68|1250 Sultanato Merínida;1262 Sultanato Merínida;1274 Sultanato Merínida
Zaqatala 46.65 41.62|1250 Reino da Geórgia;1262 Reino da Geórgia;1274 Reino da Geórgia
Cherdyn 56.48 60.4|1250 Grande Perm;1262 Grande Perm;1274 Grande Perm
Sudak 34.97 44.85|1250 Gazária (colônias genovesas);1262 Gazária (colônias genovesas);1274 Gazária (colônias genovesas)
Balaklava 33.6 44.52|1250 Gazária (colônias genovesas);1262 Gazária (colônias genovesas);1274 Gazária (colônias genovesas)
Kerch 36.47 45.35|1250 Gazária (colônias genovesas);1262 Gazária (colônias genovesas);1274 Gazária (colônias genovesas)
Merv 62.0 37.66|1250 Sultanato Tim;1262 Sultanato Tim;1274 Sultanato Tim
Veliky_Ustyug 46.3 60.76|1250 Ustyug (Dmitri Shemyaka);1262 Ustyug (Dmitri Shemyaka);1274 Ustyug (Dmitri Shemyaka)
Kandahar 65.71 31.61|1250 Sultanato Timúrida de Herat;1262 Sultanato Timúrida de Herat;1274 Sultanato Timúrida de Herat
Bukhara 64.42 39.77|1250 Samarcanda (timúrida Abdullah);1262 Samarcanda (timúrida Abdullah);1274 Samarcanda (timúrida Abdullah)
Tasquente 69.28 41.31|1250 Samarcanda (timúrida Abdullah);1262 Samarcanda (timúrida Abdullah);1274 Samarcanda (timúrida Abdullah)
Hami 93.51 42.83|1250 Mogulistão;1262 Mogulistão;1274 Mogulistão
Tashkent 69.25 41.3|1250 Samarcanda (timúrida Abdullah);1262 Samarcanda (timúrida Abdullah);1274 Samarcanda (timúrida Abdullah)
Bucara 64.42 39.77|1250 Samarcanda (timúrida Abdullah);1262 Samarcanda (timúrida Abdullah);1274 Samarcanda (timúrida Abdullah)
Yverdon 6.64 46.78|1250 Ducado de Saboia;1262 Ducado de Saboia;1274 Ducado de Saboia
Venlo 6.17 51.37|1250 Estado Borgonhês (Filipe, o Bom);1262 Estado Borgonhês (Filipe, o Bom);1274 Estado Borgonhês (Filipe, o Bom)
Bautzen 14.42 51.18|1250 Reino da Boêmia;1262 Reino da Boêmia;1274 Reino da Boêmia
Demak 110.64 -6.89|1250 Império Majapahit;1262 Império Majapahit;1274 Império Majapahit
Antuérpia 4.4 51.22|1250 Estado Borgonhês (Filipe, o Bom);1262 Estado Borgonhês (Filipe, o Bom);1274 Estado Borgonhês (Filipe, o Bom)
Cambrai 3.24 50.18|1250 Estado Borgonhês (Filipe, o Bom);1262 Estado Borgonhês (Filipe, o Bom);1274 Estado Borgonhês (Filipe, o Bom)
Breda_NL 4.78 51.59|1250 Estado Borgonhês (Filipe, o Bom);1262 Estado Borgonhês (Filipe, o Bom);1274 Estado Borgonhês (Filipe, o Bom)
Amsterdã 4.9 52.37|1250 Estado Borgonhês (Filipe, o Bom);1262 Estado Borgonhês (Filipe, o Bom);1274 Estado Borgonhês (Filipe, o Bom)
Semarang 110.42 -7.1|1250 Império Majapahit;1262 Império Majapahit;1274 Império Majapahit
Bergen_op_Zoom 4.29 51.49|1250 Estado Borgonhês (Filipe, o Bom);1262 Estado Borgonhês (Filipe, o Bom);1274 Estado Borgonhês (Filipe, o Bom)
Yogyakarta 110.36 -7.8|1250 Império Majapahit;1262 Império Majapahit;1274 Império Majapahit
Bois-le-Duc 5.3 51.69|1250 Estado Borgonhês (Filipe, o Bom);1262 Estado Borgonhês (Filipe, o Bom);1274 Estado Borgonhês (Filipe, o Bom)
Montmédy 5.37 49.52|1250 Estado Borgonhês (Filipe, o Bom);1262 Estado Borgonhês (Filipe, o Bom);1274 Estado Borgonhês (Filipe, o Bom)
Ypres 2.88 50.85|1250 Estado Borgonhês (Filipe, o Bom);1262 Estado Borgonhês (Filipe, o Bom);1274 Estado Borgonhês (Filipe, o Bom)
Odawara 139.15 35.26|1250 *Japão (xogunato Ashikaga);1262 *Japão (xogunato Ashikaga);1274 *Japão (xogunato Ashikaga)
Van 43.38 38.5|1250 Qara Qoyunlu (Ovelha Negra);1262 Qara Qoyunlu (Ovelha Negra);1274 Qara Qoyunlu (Ovelha Negra)
Mashhad 59.6 36.3|1250 Sultanato Tim;1262 Sultanato Tim;1274 Sultanato Tim
Erevan 44.51 40.18|1250 Qara Qoyunlu (Ovelha Negra);1262 Qara Qoyunlu (Ovelha Negra);1274 Qara Qoyunlu (Ovelha Negra)
Cabul 69.17 34.53|1250 Sultanato Timúrida de Herat;1262 Sultanato Timúrida de Herat;1274 Sultanato Timúrida de Herat
Balkh 66.9 36.76|1250 Sultanato Tim;1262 Sultanato Tim;1274 Sultanato Tim
Samarkand 66.96 39.65|1250 Samarcanda;1262 Samarcanda;1274 Samarcanda
Andijan 72.34 40.78|1250 Samarcanda (timúrida Abdullah);1262 Samarcanda (timúrida Abdullah);1274 Samarcanda (timúrida Abdullah)
Áden 45.03 12.79|1250 Sultanato Rassúlida do Iêmen;1262 Sultanato Rassúlida do Iêmen;1274 Sultanato Rassúlida do Iêmen
Zabid 43.32 14.2|1250 Sultanato Rassúlida do Iêmen;1262 Sultanato Rassúlida do Iêmen;1274 Sultanato Rassúlida do Iêmen
Aden 45.03 12.79|1250 Sultanato Rassúlida do Iêmen;1262 Sultanato Rassúlida do Iêmen;1274 Sultanato Rassúlida do Iêmen
Moca 43.25 13.32|1250 Sultanato Rassúlida do Iêmen;1262 Sultanato Rassúlida do Iêmen;1274 Sultanato Rassúlida do Iêmen
Kirkuk 44.39 35.47|1250 Qara Qoyunlu (Ovelha Negra);1262 Qara Qoyunlu (Ovelha Negra);1274 Qara Qoyunlu (Ovelha Negra)
Erivã 44.51 40.18|1250 Qara Qoyunlu (Ovelha Negra);1262 Qara Qoyunlu (Ovelha Negra);1274 Qara Qoyunlu (Ovelha Negra)
Kapan 46.41 39.2|1250 Qara Qoyunlu (Ovelha Negra);1262 Qara Qoyunlu (Ovelha Negra);1274 Qara Qoyunlu (Ovelha Negra)
Tóquio 139.69 35.69|1250 *Japão (xogunato Ashikaga);1262 *Japão (xogunato Ashikaga);1274 *Japão (xogunato Ashikaga)
Ardabil 48.29 38.25|1250 Qara Qoyunlu (Ovelha Negra);1262 Qara Qoyunlu (Ovelha Negra);1274 Qara Qoyunlu (Ovelha Negra)
Klaipėda 21.13 55.71|1250 Estado da Ordem Teutônica;1262 Estado da Ordem Teutônica;1274 Estado da Ordem Teutônica
Teerã 51.40 35.69|1250 Pérsia central (timúrida Muhammad);1262 Pérsia central (timúrida Muhammad);1274 Pérsia central (timúrida Muhammad)
Hetauda 85.03 27.43|1250 Chefias do Terai central (Nepal);1262 Chefias do Terai central (Nepal);1274 Chefias do Terai central (Nepal)
Saluzzo 7.49 44.65|1250 Marquesado de Sal;1262 Marquesado de Sal;1274 Marquesado de Sal
Shaki 47.17 41.2|1250 Shaki (senhores locais);1262 Shaki (senhores locais);1274 Shaki (senhores locais)
Kediri 112.01 -7.82|1250 Império Majapahit;1262 Império Majapahit;1274 Império Majapahit
Arzila -6.03 35.46|1250 Sultanato Merínida;1262 Sultanato Merínida;1274 Sultanato Merínida
Gifu 136.76 35.42|1250 *Japão (xogunato Ashikaga);1262 *Japão (xogunato Ashikaga);1274 *Japão (xogunato Ashikaga)
Bharatpur 77.49 27.22|1250 Sultanato de Délhi (dinastia Sayyid);1262 Sultanato de Délhi (dinastia Sayyid);1274 Sultanato de Délhi (dinastia Sayyid)
Delhi 77.21 28.65|1250 Sultanato de Délhi (dinastia Sayyid);1262 Sultanato de Délhi (dinastia Sayyid);1274 Sultanato de Délhi (dinastia Sayyid)
Agra 78.02 27.18|1250 Sultanato de Délhi (dinastia Sayyid);1262 Sultanato de Délhi (dinastia Sayyid);1274 Sultanato de Délhi (dinastia Sayyid)
Bareilly 79.42 28.36|1250 Sultanato de Délhi (dinastia Sayyid);1262 Sultanato de Délhi (dinastia Sayyid);1274 Sultanato de Délhi (dinastia Sayyid)
Rampur 79.03 28.81|1250 Sultanato de Délhi (dinastia Sayyid);1262 Sultanato de Délhi (dinastia Sayyid);1274 Sultanato de Délhi (dinastia Sayyid)
Patiala 76.39 30.34|1250 Punjab (Bahlul Lodi);1262 Punjab (Bahlul Lodi);1274 Punjab (Bahlul Lodi)
Surabaya 112.74 -7.26|1250 Império Majapahit;1262 Império Majapahit;1274 Império Majapahit
Pilsen 13.38 49.75|1250 Reino da Boêmia;1262 Reino da Boêmia;1274 Reino da Boêmia
Salé -6.8 34.04|1250 Sultanato Merínida;1262 Sultanato Merínida;1274 Sultanato Merínida
Tétouan -5.4 35.55|1250 Sultanato Merínida;1262 Sultanato Merínida;1274 Sultanato Merínida
Rabat -6.83 34.0|1250 Sultanato Merínida;1262 Sultanato Merínida;1274 Sultanato Merínida
Mehdia -6.65 34.26|1250 Sultanato Merínida;1262 Sultanato Merínida;1274 Sultanato Merínida
Malang 112.63 -7.98|1250 Império Majapahit;1262 Império Majapahit;1274 Império Majapahit
Surabaia 112.7 -7.3|1250 Império Majapahit;1262 Império Majapahit;1274 Império Majapahit
Kulmbach 11.45 50.11|1250 Margraviato de Brandemburgo-Kulm;1262 Margraviato de Brandemburgo-Kulm;1274 Margraviato de Brandemburgo-Kulm
Kyoto 135.77 35.01|1250 *Japão (xogunato Ashikaga);1262 *Japão (xogunato Ashikaga);1274 *Japão (xogunato Ashikaga)
Yamaguchi 131.47 34.18|1250 *Japão (xogunato Ashikaga);1262 *Japão (xogunato Ashikaga);1274 *Japão (xogunato Ashikaga)
Nagoya 136.9 35.18|1250 *Japão (xogunato Ashikaga);1262 *Japão (xogunato Ashikaga);1274 *Japão (xogunato Ashikaga)
Fukui 136.22 36.06|1250 *Japão (xogunato Ashikaga);1262 *Japão (xogunato Ashikaga);1274 *Japão (xogunato Ashikaga)
Shizuoka 138.38 34.98|1250 *Japão (xogunato Ashikaga);1262 *Japão (xogunato Ashikaga);1274 *Japão (xogunato Ashikaga)
Matsue 133.05 35.47|1250 *Japão (xogunato Ashikaga);1262 *Japão (xogunato Ashikaga);1274 *Japão (xogunato Ashikaga)
Moers 6.63 51.45|1250 Condado de Moers;1262 Condado de Moers;1274 Condado de Moers
Bayreuth 11.58 49.95|1250 Margraviato de Brandemburgo-Kulmbach;1262 Margraviato de Brandemburgo-Kulmbach;1274 Margraviato de Brandemburgo-Kulmbach
Elbląg 19.4 54.15|1250 Estado da Ordem Teutônica;1262 Estado da Ordem Teutônica;1274 Estado da Ordem Teutônica
Tobolsk 68.25 58.2|1250 Canato de Tiumen (Abu'l-Khayr);1262 Canato de Tiumen (Abu'l-Khayr);1274 Canato de Tiumen (Abu'l-Khayr)
Kagoshima 130.56 31.6|1250 *Japão (xogunato Ashikaga);1262 *Japão (xogunato Ashikaga);1274 *Japão (xogunato Ashikaga)
Emden 7.21 53.37|1250 Frísia Oriental (casa Cirksena);1262 Frísia Oriental (casa Cirksena);1274 Frísia Oriental (casa Cirksena)
Inverness -4.25 57.47|1250 Senhorio das Ilhas (MacDonald);1262 Senhorio das Ilhas (MacDonald);1274 Senhorio das Ilhas (MacDonald)
Nha_Trang 109.17 12.25|1250 Champa;1262 Champa;1274 Champa
Chittagong 91.83 22.35|1250 Sultanato de Bengala (dinastia Ilyas Sha;1262 Sultanato de Bengala (dinastia Ilyas Sha;1274 Sultanato de Bengala (dinastia Ilyas Sha
Podgorica 19.26 42.44|1250 Despotado da Sérvia;1262 Despotado da Sérvia;1274 Despotado da Sérvia
Turku 22.27 60.45|1250 Reino da Suécia (Carlos Knutsson);1262 Reino da Suécia (Carlos Knutsson);1274 Reino da Suécia (Carlos Knutsson)
Helsinque 24.94 60.17|1250 Reino da Suécia (Carlos Knutsson);1262 Reino da Suécia (Carlos Knutsson);1274 Reino da Suécia (Carlos Knutsson)
Savonlinna 28.88 61.87|1250 Reino da Suécia (Carlos Knutsson);1262 Reino da Suécia (Carlos Knutsson);1274 Reino da Suécia (Carlos Knutsson)
Kragujevac 20.92 44.02|1250 Despotado da Sérvia;1262 Despotado da Sérvia;1274 Despotado da Sérvia
Petropavl 69.15 54.0|1250 Canato Uzbeque (Abu'l-Khayr);1262 Canato Uzbeque (Abu'l-Khayr);1274 Canato Uzbeque (Abu'l-Khayr)
Aktobe 57.2 50.28|1250 Canato Uzbeque (Abu'l-Khayr);1262 Canato Uzbeque (Abu'l-Khayr);1274 Canato Uzbeque (Abu'l-Khayr)
Kyzylorda 65.5 44.85|1250 Canato Uzbeque (Abu'l-Khayr);1262 Canato Uzbeque (Abu'l-Khayr);1274 Canato Uzbeque (Abu'l-Khayr)
Baikonur 63.38 45.98|1250 Canato Uzbeque (Abu'l-Khayr);1262 Canato Uzbeque (Abu'l-Khayr);1274 Canato Uzbeque (Abu'l-Khayr)
Istambul 28.98 41.01|1250 Império Bizantino;1262 Império Bizantino;1274 Império Bizantino
Kutaisi 42.7 42.25|1250 Reino da Geórgia;1262 Reino da Geórgia;1274 Reino da Geórgia
Jolo 121.0 6.05|1250 *Reinos e sultanatos locais;1262 *Reinos e sultanatos locais;1274 *Reinos e sultanatos locais
Tver 35.9 56.86|1250 Grão-Principado de Tve;1262 Grão-Principado de Tve;1274 Grão-Principado de Tve
Vyatka 49.66 58.6|1250 Terra de Vya;1262 Terra de Vya;1274 Terra de Vya
Pskov 28.33 57.82|1250 República de Psk;1262 República de Psk;1274 República de Psk
Riazã 39.72 54.62|1250 Grão-Principado de Ria;1262 Grão-Principado de Ria;1274 Grão-Principado de Ria
Akkerman 30.35 46.2|1250 Principado da Mol;1262 Principado da Mol;1274 Principado da Mol
Lienz 12.77 46.83|1250 Condado de Gor;1262 Condado de Gor;1274 Condado de Gor
Buda 19.04 47.5|1250 Reino da Hun;1262 Reino da Hun;1274 Reino da Hun
Stuttgart 9.18 48.78|1250 Condado de Wür;1262 Condado de Wür;1274 Condado de Wür
Islay -6.2 55.75|1250 Senhorio das;1262 Senhorio das;1274 Senhorio das
Aix 5.45 43.53|1250 Condado da Pro;1262 Condado da Pro;1274 Condado da Pro
Burgos -3.7 42.34|1250 Coroa de Cas;1262 Coroa de Cas;1274 Coroa de Cas
Saragoça -0.88 41.65|1250 Coroa de Ara;1262 Coroa de Ara;1274 Coroa de Ara
Granada -3.6 37.18|1250 Emirado de Gra;1262 Emirado de Gra;1274 Emirado de Gra
Málaga -4.42 36.72|1250 Emirado de Gra;1262 Emirado de Gra;1274 Emirado de Gra
Las Palmas -15.45 28.1|1250 Canárias (gua;1262 Canárias (gua;1274 Canárias (gua
Tenerife -16.55 28.35|1250 Canárias (gua;1262 Canárias (gua;1274 Canárias (gua
Cremona 10.02 45.13|1250 Ducado de Milão (Sfo;1262 Ducado de Milão (Sfo;1274 Ducado de Milão (Sfo
Rovigo 11.79 45.07|1250 Ducado de;1262 Ducado de;1274 Ducado de
Rimini 12.57 44.06|1250 Senhorio de Rim;1262 Senhorio de Rim;1274 Senhorio de Rim
Otranto 18.49 40.15|1250 Reino de Náp;1262 Reino de Náp;1274 Reino de Náp
Lepanto 21.83 38.39|1250 República de Ven;1262 República de Ven;1274 República de Ven
Modon 21.7 36.85|1250 República de Ven;1262 República de Ven;1274 República de Ven
Cefalônia 20.55 38.2|1250 Condado Pal;1262 Condado Pal;1274 Condado Pal
Shkodër 19.51 42.07|1250 República de Ven;1262 República de Ven;1274 República de Ven
Cetinje 18.92 42.39|1250 Principado da Zet;1262 Principado da Zet;1274 Principado da Zet
Kashgar 75.99 39.47|1250 Mogul;1262 Mogul;1274 Mogul
Jaunpur 82.68 25.75|1250 Sultanato de Jau;1262 Sultanato de Jau;1274 Sultanato de Jau
Bidar 77.52 17.91|1250 Sultanato Bah;1262 Sultanato Bah;1274 Sultanato Bah
Champaner 73.53 22.48|1250 Reino de Cham;1262 Reino de Cham;1274 Reino de Cham
Catmandu 85.32 27.71|1250 Reino Mal;1262 Reino Mal;1274 Reino Mal
Songhai 0.04 16.27|1250 Império Son;1262 Império Son;1274 Império Son
Tenochtitlán -99.13 19.43|1250 Império Ast;1262 Império Ast;1274 Império Ast
Bishkek 74.6 42.87|1250 Mogulistão;1262 Mogulistão;1274 Mogulistão
Yining 81.3 43.9|1250 Mogulistão;1262 Mogulistão;1274 Mogulistão
Derbent 48.29 42.06|1250 Xirvan;1262 Xirvan;1274 Xirvan
Leeuwarden 5.8 53.2|1250 Frísia (com;1262 Frísia (com;1274 Frísia (com
Cetinje 18.92 42.39|1250 Principado da Zeta;1262 Principado da Zeta;1274 Principado da Zeta
Samarinda 117.1 -0.5|1250 Reino de Kutai;1262 Reino de Kutai;1274 Reino de Kutai
Vladikavkaz 44.68 43.02|1250 Ossétia;1262 Ossétia;1274 Ossétia
Makhachkala 47.4 42.98|1250 Chechênia e Dag;1262 Chechênia e Dag;1274 Chechênia e Dag
Chania 24.02 35.5|1250 República de Veneza;1262 República de Veneza;1274 República de Veneza
Heraklion 25.14 35.33|1250 República de Veneza;1262 República de Veneza;1274 República de Veneza
Marib 45.32 15.46|1250 Tribos árabes;1262 Tribos árabes;1274 Tribos árabes
Voznesensk 31.33 47.57|1250 Campos Selvagens;1262 Campos Selvagens;1274 Campos Selvagens
Artvin 41.82 41.18|1250 Atabegado de Samtskhe;1262 Atabegado de Samtskhe;1274 Atabegado de Samtskhe
Batumi 41.68 41.62|1250 Principado da Gúria;1262 Principado da Gúria;1274 Principado da Gúria
Perm 56.25 58.0|1250 Bashkíria;1262 Bashkíria;1274 Bashkíria
Taghaza -5.0 23.6|1250 Tribos mouras;1262 Tribos mouras;1274 Tribos mouras
Finale 8.34 44.17|1250 Marquesado de Finale;1262 Marquesado de Finale;1274 Marquesado de Finale
Stavropol 42.0 45.05|1250 Grande Horda;1262 Grande Horda;1274 Grande Horda
Bela 66.3 26.23|1250 Chefias brahuis;1262 Chefias brahuis;1274 Chefias brahuis
Messina 15.55 38.19|1250 Coroa de Ara;1262 Coroa de Ara;1274 Coroa de Ara
Trapani 12.55 38.0|1250 Coroa de Ara;1262 Coroa de Ara;1274 Coroa de Ara
Bakhchisarai 33.86 44.75|1250 Canato da Cri;1262 Canato da Cri;1274 Canato da Cri
Budva 18.86 42.3|1250 República de Ven;1262 República de Ven;1274 República de Ven
Pau -0.37 43.3|1250 Béarn;1262 Béarn;1274 Béarn
Saint-Jean-Pied-de-Port -1.24 43.16|1250 Reino de Navarra;1262 Reino de Navarra;1274 Reino de Navarra
Brindisi 17.94 40.63|1250 Reino de Nápoles (dinastia de Aragão);1262 Reino de Nápoles (dinastia de Aragão);1274 Reino de Nápoles (dinastia de Aragão)
Patna 85.14 25.59|1250 Sultanato de Jaunpur (Sharqi);1262 Sultanato de Jaunpur (Sharqi);1274 Sultanato de Jaunpur (Sharqi)
Guwahati 91.74 26.14|1250 Reino de Kamata (Khen);1262 Reino de Kamata (Khen);1274 Reino de Kamata (Khen)
Kharkiv 36.23 49.99|1250 Grão-Ducado da Lituânia;1262 Grão-Ducado da Lituânia;1274 Grão-Ducado da Lituânia
Mortara 8.74 45.25|1250 Ducado de Milão (Sforza);1262 Ducado de Milão (Sforza);1274 Ducado de Milão (Sforza)
Alessandria 8.61 44.91|1250 Ducado de Milão (Sforza);1262 Ducado de Milão (Sforza);1274 Ducado de Milão (Sforza)
Novara 8.62 45.45|1250 Ducado de Milão (Sforza);1262 Ducado de Milão (Sforza);1274 Ducado de Milão (Sforza)
Vigevano 8.86 45.32|1250 Ducado de Milão (Sforza);1262 Ducado de Milão (Sforza);1274 Ducado de Milão (Sforza)
Cooch_Behar 89.45 26.32|1250 Reino de Kamata (Khen);1262 Reino de Kamata (Khen);1274 Reino de Kamata (Khen)
Sondrio 9.87 46.17|1250 Ducado de Milão (Sforza);1262 Ducado de Milão (Sforza);1274 Ducado de Milão (Sforza)
Hyderabad 78.47 17.38|1250 Sultanato Bahmânida;1262 Sultanato Bahmânida;1274 Sultanato Bahmânida
Hyderabad_Decão 78.47 17.38|1250 Sultanato Bahmânida;1262 Sultanato Bahmânida;1274 Sultanato Bahmânida
Bari 16.87 41.1|1250 Reino de Nápoles (dinastia de Aragão);1262 Reino de Nápoles (dinastia de Aragão);1274 Reino de Nápoles (dinastia de Aragão)
La_Valletta 14.43 35.89|1250 Coroa de Aragão;1262 Coroa de Aragão;1274 Coroa de Aragão
Weimar 11.33 50.98|1250 Landgraviato da Turíngia (Guilherme III);1262 Landgraviato da Turíngia (Guilherme III);1274 Landgraviato da Turíngia (Guilherme III)
Dhaka 90.41 23.81|1250 Sultanato de Bengala (dinastia Ilyas Sha;1262 Sultanato de Bengala (dinastia Ilyas Sha;1274 Sultanato de Bengala (dinastia Ilyas Sha
Dhaka_Gaur 88.14 25.0|1250 Sultanato de Bengala (dinastia Ilyas Sha;1262 Sultanato de Bengala (dinastia Ilyas Sha;1274 Sultanato de Bengala (dinastia Ilyas Sha
Daca 90.41 23.81|1250 Sultanato de Bengala (dinastia Ilyas Sha;1262 Sultanato de Bengala (dinastia Ilyas Sha;1274 Sultanato de Bengala (dinastia Ilyas Sha
Hooghly 88.39 22.9|1250 Sultanato de Bengala (dinastia Ilyas Sha;1262 Sultanato de Bengala (dinastia Ilyas Sha;1274 Sultanato de Bengala (dinastia Ilyas Sha
Prome 95.22 18.82|1250 Reino de Ava;1262 Reino de Ava;1274 Reino de Ava
Murshidabad 88.27 24.18|1250 Sultanato de Bengala (dinastia Ilyas Sha;1262 Sultanato de Bengala (dinastia Ilyas Sha;1274 Sultanato de Bengala (dinastia Ilyas Sha
Midnapore 87.32 22.42|1250 Sultanato de Bengala (dinastia Ilyas Sha;1262 Sultanato de Bengala (dinastia Ilyas Sha;1274 Sultanato de Bengala (dinastia Ilyas Sha
Altenburg 12.43 50.99|1250 Landgraviato da Turíngia (Guilherme III);1262 Landgraviato da Turíngia (Guilherme III);1274 Landgraviato da Turíngia (Guilherme III)
Gota 10.7 50.95|1250 Landgraviato da Turíngia (Guilherme III);1262 Landgraviato da Turíngia (Guilherme III);1274 Landgraviato da Turíngia (Guilherme III)
Farrukhabad 79.58 27.40|1250 Sultanato de Jaunpur (Sharqi);1262 Sultanato de Jaunpur (Sharqi);1274 Sultanato de Jaunpur (Sharqi)
Lucknow 80.95 26.85|1250 Sultanato de Jaunpur (Sharqi);1262 Sultanato de Jaunpur (Sharqi);1274 Sultanato de Jaunpur (Sharqi)
Benares 82.97 25.32|1250 Sultanato de Jaunpur (Sharqi);1262 Sultanato de Jaunpur (Sharqi);1274 Sultanato de Jaunpur (Sharqi)
Varanasi 83.0 25.32|1250 Sultanato de Jaunpur (Sharqi);1262 Sultanato de Jaunpur (Sharqi);1274 Sultanato de Jaunpur (Sharqi)
Dorogobuzh 33.3 54.91|1250 Grão-Ducado da Lituânia;1262 Grão-Ducado da Lituânia;1274 Grão-Ducado da Lituânia
Starodub 32.77 52.59|1250 Grão-Ducado da Lituânia;1262 Grão-Ducado da Lituânia;1274 Grão-Ducado da Lituânia
Baturyn 32.88 51.34|1250 Grão-Ducado da Lituânia;1262 Grão-Ducado da Lituânia;1274 Grão-Ducado da Lituânia
Hlukhiv 33.91 51.68|1250 Grão-Ducado da Lituânia;1262 Grão-Ducado da Lituânia;1274 Grão-Ducado da Lituânia
São_Petersburgo 30.35 59.93|1250 República de Novgorod;1262 República de Novgorod;1274 República de Novgorod
Merano 11.16 46.67|1250 Tirol e Áustria Anterior (Sigismundo);1262 Tirol e Áustria Anterior (Sigismundo);1274 Tirol e Áustria Anterior (Sigismundo)
Ahmadnagar 74.74 19.1|1250 Sultanato Bahmânida;1262 Sultanato Bahmânida;1274 Sultanato Bahmânida
Kuwait 47.98 29.37|1250 Costa do Cuaite (tribos árabes);1262 Costa do Cuaite (tribos árabes);1274 Costa do Cuaite (tribos árabes)
Port_of_Spain -61.51 10.65|1250 Povos indígenas;1262 Povos indígenas;1274 Povos indígenas
Cirebon 108.56 -6.71|1250 Reino da Sunda (Pajajaran);1262 Reino da Sunda (Pajajaran);1274 Reino da Sunda (Pajajaran)
Port-de-Paix -72.83 19.92|1250 Hispaniola (cacicados taínos);1262 Hispaniola (cacicados taínos);1274 Hispaniola (cacicados taínos)
Cap-Haïtien -72.2 19.76|1250 Hispaniola (cacicados taínos);1262 Hispaniola (cacicados taínos);1274 Hispaniola (cacicados taínos)
Porto_Príncipe -72.34 18.54|1250 Hispaniola (cacicados taínos);1262 Hispaniola (cacicados taínos);1274 Hispaniola (cacicados taínos)
Pune 73.86 18.52|1250 Sultanato Bahmânida;1262 Sultanato Bahmânida;1274 Sultanato Bahmânida
Nashik 73.79 20.0|1250 Sultanato Bahmânida;1262 Sultanato Bahmânida;1274 Sultanato Bahmânida
Raigad 73.44 18.23|1250 Sultanato Bahmânida;1262 Sultanato Bahmânida;1274 Sultanato Bahmânida
Porto_Longone 10.4 42.77|1250 Coroa de Aragão;1262 Coroa de Aragão;1274 Coroa de Aragão
Golmud 94.9 36.4|1250 Kokonor (tibetanos e mongóis locais);1262 Kokonor (tibetanos e mongóis locais);1274 Kokonor (tibetanos e mongóis locais)
Lefkada 20.7 38.75|1250 Condado Palatino de Cefalônia e Zacinto ;1262 Condado Palatino de Cefalônia e Zacinto ;1274 Condado Palatino de Cefalônia e Zacinto 
Urga 106.9 47.92|1250 Yuan do Norte (mongóis do norte);1262 Yuan do Norte (mongóis do norte);1274 Yuan do Norte (mongóis do norte)
Madri -3.7 40.42|1250 Coroa de Castela;1262 Coroa de Castela;1274 Coroa de Castela
Lêucade 20.7 38.83|1250 Condado Palatino de Cefalônia e Zacinto ;1262 Condado Palatino de Cefalônia e Zacinto ;1274 Condado Palatino de Cefalônia e Zacinto 
Mahón 4.26 39.88|1250 Coroa de Aragão;1262 Coroa de Aragão;1274 Coroa de Aragão
Orbetello 11.21 42.46|1250 Coroa de Aragão;1262 Coroa de Aragão;1274 Coroa de Aragão
Imotski 17.21 43.45|1250 Reino da Hungria;1262 Reino da Hungria;1274 Reino da Hungria
San_Sebastián -1.98 43.32|1250 Coroa de Castela;1262 Coroa de Castela;1274 Coroa de Castela
Sambalpur 83.97 21.47|1250 Reino de Patna (chauhans);1262 Reino de Patna (chauhans);1274 Reino de Patna (chauhans)
Balangir 83.49 20.72|1250 Reino de Patna (chauhans);1262 Reino de Patna (chauhans);1274 Reino de Patna (chauhans)
Nsawam -0.35 5.81|1250 Acãs de Akwamu (chefias);1262 Acãs de Akwamu (chefias);1274 Acãs de Akwamu (chefias)
Nagpur 79.09 21.15|1250 Chefias gonds de Deogarh;1262 Chefias gonds de Deogarh;1274 Chefias gonds de Deogarh
Katmandu 85.32 27.71|1250 Reino Malla (Yaksha Malla);1262 Reino Malla (Yaksha Malla);1274 Reino Malla (Yaksha Malla)
Kherson 32.61 46.64|1250 Campos Selvagens (estepe);1262 Campos Selvagens (estepe);1274 Campos Selvagens (estepe)
Santo_Domingo -69.9 18.48|1250 Hispaniola (cacicados taínos);1262 Hispaniola (cacicados taínos);1274 Hispaniola (cacicados taínos)
Varsóvia 21.01 52.23|1250 Ducado da Mas;1262 Ducado da Mas;1274 Ducado da Mas
Durazzo 19.46 41.33|1250 República de Ven;1262 República de Ven;1274 República de Ven
Faenza 11.88 44.29|1250 Faenza;1262 Faenza;1274 Faenza
Módena 10.93 44.65|1250 Ducado de;1262 Ducado de;1274 Ducado de
Pamplona -1.64 42.81|1250 Reino de Nav;1262 Reino de Nav;1274 Reino de Nav
Tournai 3.39 50.61|1250 Reino da França;1262 Reino da França;1274 Reino da França
Groninga 6.57 53.22|1250 Groninga e;1262 Groninga e;1274 Groninga e
Utrecht 5.12 52.09|1250 Principado-Bispado de Utr;1262 Principado-Bispado de Utr;1274 Principado-Bispado de Utr
Basileia 7.59 47.55|1250 Cidade Livre;1262 Cidade Livre;1274 Cidade Livre
Lugano 8.95 46.01|1250 Ducado de Milão;1262 Ducado de Milão;1274 Ducado de Milão
Kufstein 12.17 47.58|1250 Ducado da Baviera-Lan;1262 Ducado da Baviera-Lan;1274 Ducado da Baviera-Lan
Cleves 6.14 51.79|1250 Ducado de Cle;1262 Ducado de Cle;1274 Ducado de Cle
Düsseldorf 6.78 51.23|1250 Ducados de Jülich e;1262 Ducados de Jülich e;1274 Ducados de Jülich e
Marrakech -7.99 31.63|1250 Emirado de Mar;1262 Emirado de Mar;1274 Emirado de Mar
Orã -0.64 35.7|1250 Reino Zia;1262 Reino Zia;1274 Reino Zia
Constantina 6.61 36.36|1250 Reino Haf;1262 Reino Haf;1274 Reino Haf
Meca 39.83 21.42|1250 Xerifado de Meca (vas;1262 Xerifado de Meca (vas;1274 Xerifado de Meca (vas
Maraş 36.93 37.58|1250 Beilhique de Dul;1262 Beilhique de Dul;1274 Beilhique de Dul
Adana 35.32 37.0|1250 Beilhique de Ram;1262 Beilhique de Ram;1274 Beilhique de Ram
Diyarbakır 40.24 37.91|1250 Confederação Aq;1262 Confederação Aq;1274 Confederação Aq
Sari 53.06 36.57|1250 Principados do Cás;1262 Principados do Cás;1274 Principados do Cás
Turfan 89.18 42.95|1250 Mogulistão;1262 Mogulistão;1274 Mogulistão
Astracã 48.03 46.35|1250 Grande Horda;1262 Grande Horda;1274 Grande Horda
Gwalior 78.18 26.22|1250 Reino de Gwa;1262 Reino de Gwa;1274 Reino de Gwa
Chanderi 78.14 24.71|1250 Sultanato de Mal;1262 Sultanato de Mal;1274 Sultanato de Mal
Mandu 75.4 22.36|1250 Sultanato de Mal;1262 Sultanato de Mal;1274 Sultanato de Mal
Golconda 78.4 17.38|1250 Sultanato Bah;1262 Sultanato Bah;1274 Sultanato Bah
Sadiya 95.67 27.83|1250 Reino Chu;1262 Reino Chu;1274 Reino Chu
Kalutara 79.96 6.58|1250 Reino de Kotte;1262 Reino de Kotte;1274 Reino de Kotte
Ratnapura 80.4 6.68|1250 Reino de Kotte;1262 Reino de Kotte;1274 Reino de Kotte
Toungoo 96.43 18.94|1250 Reino de Ava;1262 Reino de Ava;1274 Reino de Ava
Pegu 96.48 17.34|1250 Reino de Han;1262 Reino de Han;1274 Reino de Han
Johor Bahru 103.74 1.5|1250 Sultanato de Mal;1262 Sultanato de Mal;1274 Sultanato de Mal
Pasai 97.15 5.1|1250 Reinos do nor;1262 Reinos do nor;1274 Reinos do nor
Muscat 58.55 23.55|1250 Reino de Orm;1262 Reino de Orm;1274 Reino de Orm
Manama 50.55 26.15|1250 Bahrein (Sul;1262 Bahrein (Sul;1274 Bahrein (Sul
Saná 44.2 15.35|1250 Imamato;1262 Imamato;1274 Imamato
Soba 32.68 15.52|1250 Reino de Aló;1262 Reino de Aló;1274 Reino de Aló
Tzintzuntzan -101.58 19.63|1250 Reino Pur;1262 Reino Pur;1274 Reino Pur
Mérida (T'hó) -89.62 20.97|1250 Chakán;1262 Chakán;1274 Chakán
Chichén -88.57 20.68|1250 Cupul;1262 Cupul;1274 Cupul
Chetumal -88.3 18.5|1250 Chetumal;1262 Chetumal;1274 Chetumal
Quito -78.51 -0.22|1250 Império Inca;1262 Império Inca;1274 Império Inca
Lima -77.03 -12.05|1250 Império Inca;1262 Império Inca;1274 Império Inca
Camerino 13.07 43.14|1250 Senhorio de Camerino;1262 Senhorio de Camerino;1274 Senhorio de Camerino
Raigama 80.1 6.7|1250 Reino de Kotte;1262 Reino de Kotte;1274 Reino de Kotte
Cidade_do_México -99.13 19.43|1250 Império Asteca;1262 Império Asteca;1274 Império Asteca
Guatemala -90.73 14.56|1250 América Central (estados maias e outros ;1262 América Central (estados maias e outros ;1274 América Central (estados maias e outros 
Santa_Marta -74.2 11.23|1250 Kogui/Kaggabba;1262 Kogui/Kaggabba;1274 Kogui/Kaggabba
Panamá -79.52 8.98|1250 Povos indígenas;1262 Povos indígenas;1274 Povos indígenas
Taungu 96.43 18.94|1250 Reino de Ava;1262 Reino de Ava;1274 Reino de Ava
Agadir -9.55 30.42|1250 Chefias do Sus;1262 Chefias do Sus;1274 Chefias do Sus
Sana 44.21 15.35|1250 Imamato zaidita do Iêmen;1262 Imamato zaidita do Iêmen;1274 Imamato zaidita do Iêmen
Providência -81.37 13.35|1250 Muíscas e outros povos indígenas;1262 Muíscas e outros povos indígenas;1274 Muíscas e outros povos indígenas
Siak 102.05 0.8|1250 Sultanato de Malaca;1262 Sultanato de Malaca;1274 Sultanato de Malaca
Orenburg 55.1 51.77|1250 Grande Horda Nogai;1262 Grande Horda Nogai;1274 Grande Horda Nogai
Kuala_Selangor 101.28 3.33|1250 Sultanato de Malaca;1262 Sultanato de Malaca;1274 Sultanato de Malaca
Roatán -86.53 16.33|1250 América Central (estados maias e outros ;1262 América Central (estados maias e outros ;1274 América Central (estados maias e outros 
Bejaia 5.07 36.75|1250 Reino Haféssida de Túnis;1262 Reino Haféssida de Túnis;1274 Reino Haféssida de Túnis
Galle 80.22 6.06|1250 Reino de Kotte;1262 Reino de Kotte;1274 Reino de Kotte
Hyderabad-Sind 68.37 25.39|1250 Sind (dinastia Samma);1262 Sind (dinastia Samma);1274 Sind (dinastia Samma)
Ormuz 56.46 27.09|1250 Reino de Ormuz;1262 Reino de Ormuz;1274 Reino de Ormuz
Mossuril 40.6 -14.95|1250 Povos bantos;1262 Povos bantos;1274 Povos bantos
Marraquexe_45 -7.99 31.63|1250 Emirado de Marraquexe (Hintata);1262 Emirado de Marraquexe (Hintata);1274 Emirado de Marraquexe (Hintata)
Sulzbach 11.75 49.5|1250 Ducado da Baviera-Landshut;1262 Ducado da Baviera-Landshut;1274 Ducado da Baviera-Landshut
Elista 44.27 46.31|1250 Grande Horda;1262 Grande Horda;1274 Grande Horda
Mascate 58.55 23.6|1250 Reino de Ormuz;1262 Reino de Ormuz;1274 Reino de Ormuz
Kingston_Jamaica -76.8 18.02|1250 Jamaica (taínos);1262 Jamaica (taínos);1274 Jamaica (taínos)
Skradin 15.93 43.82|1250 Reino da Hungria;1262 Reino da Hungria;1274 Reino da Hungria
Neuburg 11.18 48.73|1250 Ducado da Baviera-Landshut;1262 Ducado da Baviera-Landshut;1274 Ducado da Baviera-Landshut
Cochim 76.26 9.95|1250 Reino de Cochim;1262 Reino de Cochim;1274 Reino de Cochim
Quilon 76.6 8.9|1250 Principados do centro do Kerala (Kayamku;1262 Principados do centro do Kerala (Kayamku;1274 Principados do centro do Kerala (Kayamku
Pungo_Andongo 15.58 -9.67|1250 Povos bantos;1262 Povos bantos;1274 Povos bantos
São_Tomé_de_Meliapor 80.25 13.02|1250 Império de Vijayanagara;1262 Império de Vijayanagara;1274 Império de Vijayanagara
Nojpetén -89.89 16.93|1250 América Central (estados maias e outros ;1262 América Central (estados maias e outros ;1274 América Central (estados maias e outros 
Machilipatnam 81.14 16.19|1250 Reino de Orissa (Gajapati);1262 Reino de Orissa (Gajapati);1274 Reino de Orissa (Gajapati)
Rasht 49.58 37.28|1250 Principados do Cáspio (Gilan e Mazandara;1262 Principados do Cáspio (Gilan e Mazandara;1274 Principados do Cáspio (Gilan e Mazandara
Ouidah 2.09 6.4|1250 Chefias huedás (Savi);1262 Chefias huedás (Savi);1274 Chefias huedás (Savi)
Tiberíades 35.53 32.79|1250 Sultanato Mameluco;1262 Sultanato Mameluco;1274 Sultanato Mameluco
Haifa 34.99 32.82|1250 Sultanato Mameluco;1262 Sultanato Mameluco;1274 Sultanato Mameluco
Girga 31.89 26.34|1250 Sultanato Mameluco;1262 Sultanato Mameluco;1274 Sultanato Mameluco
Mulhouse 7.34 47.75|1250 Cidade Livre Imperial de Mulhouse;1262 Cidade Livre Imperial de Mulhouse;1274 Cidade Livre Imperial de Mulhouse
El_Jadida -8.5 33.25|1250 Emirado de Marraquexe (Hintata);1262 Emirado de Marraquexe (Hintata);1274 Emirado de Marraquexe (Hintata)
Sennar 33.57 13.55|1250 Reino de Alódia (Soba);1262 Reino de Alódia (Soba);1274 Reino de Alódia (Soba)
El_Obeid 30.22 13.18|1250 Reino de Alódia (Soba);1262 Reino de Alódia (Soba);1274 Reino de Alódia (Soba)
Bratislava 17.11 48.15|1250 Reino da Hun;1262 Reino da Hun;1274 Reino da Hun
Zagreb 15.98 45.81|1250 Reino da Hun;1262 Reino da Hun;1274 Reino da Hun
Bender 29.48 46.83|1250 Principado da Mol;1262 Principado da Mol;1274 Principado da Mol
Náuplia 22.8 37.57|1250 República de Ven;1262 República de Ven;1274 República de Ven
Naxos 25.45 37.07|1250 Ducado de Naxos;1262 Ducado de Naxos;1274 Ducado de Naxos
Florença 11.26 43.77|1250 República de Flo;1262 República de Flo;1274 República de Flo
Casale 8.45 45.13|1250 Marquesado de Mon;1262 Marquesado de Mon;1274 Marquesado de Mon
Mântua 10.79 45.16|1250 Marquesado de Mân;1262 Marquesado de Mân;1274 Marquesado de Mân
Chambéry 5.92 45.57|1250 Ducado de Sab;1262 Ducado de Sab;1274 Ducado de Sab
Lausanne 6.63 46.52|1250 Principado-Bispado de Lau;1262 Principado-Bispado de Lau;1274 Principado-Bispado de Lau
Genebra 6.14 46.2|1250 Principado-Bispado de Gen;1262 Principado-Bispado de Gen;1274 Principado-Bispado de Gen
Nantes -1.55 47.22|1250 Ducado da Bre;1262 Ducado da Bre;1274 Ducado da Bre
Constança 9.18 47.685|1250 Cidade Livre Imperial de Con;1262 Cidade Livre Imperial de Con;1274 Cidade Livre Imperial de Con
Shamakhi 48.64 40.63|1250 Xirvan;1262 Xirvan;1274 Xirvan
Gaur 88.13 24.87|1250 Sultanato de Bengala;1262 Sultanato de Bengala;1274 Sultanato de Bengala
Hampi 76.46 15.34|1250 Império de Vij;1262 Império de Vij;1274 Império de Vij
Ava 95.98 21.86|1250 Reino de Ava;1262 Reino de Ava;1274 Reino de Ava
Montevidéu -56.1 -34.7|1250 Charruas;1262 Charruas;1274 Charruas
Corrientes -58.7 -27.6|1250 Charruas;1262 Charruas;1274 Charruas
Salto -57.5 -31.4|1250 Charruas;1262 Charruas;1274 Charruas
Pinerolo 7.33 44.88|1250 Ducado de Saboia;1262 Ducado de Saboia;1274 Ducado de Saboia
Gex 6.06 46.33|1250 Ducado de Saboia;1262 Ducado de Saboia;1274 Ducado de Saboia
Thonon 6.48 46.37|1250 Ducado de Saboia;1262 Ducado de Saboia;1274 Ducado de Saboia
Szigetvár 17.8 46.05|1250 Reino da Hungria;1262 Reino da Hungria;1274 Reino da Hungria
La_Goleta 10.305 36.818|1250 Reino Haféssida de Túnis;1262 Reino Haféssida de Túnis;1274 Reino Haféssida de Túnis
Vilcabamba -73.2 -12.9|1250 Império Inca;1262 Império Inca;1274 Império Inca
Salvador -38.5 -12.97|1250 Povos indígenas;1262 Povos indígenas;1274 Povos indígenas
Bourg 5.23 46.2|1250 Ducado de Saboia;1262 Ducado de Saboia;1274 Ducado de Saboia
Fiľakovo 19.82 48.27|1250 Reino da Hungria;1262 Reino da Hungria;1274 Reino da Hungria
Bourg-en-Bresse 5.23 46.2|1250 Ducado de Saboia;1262 Ducado de Saboia;1274 Ducado de Saboia
Brașov 25.6 45.65|1250 Reino da Hungria;1262 Reino da Hungria;1274 Reino da Hungria
Yangon 96.15 16.8|1250 Reino de Hanthawaddy (Pegu);1262 Reino de Hanthawaddy (Pegu);1274 Reino de Hanthawaddy (Pegu)
Lučenec_Sul 19.66 48.2|1250 Reino da Hungria;1262 Reino da Hungria;1274 Reino da Hungria
Košice 21.26 48.72|1250 Reino da Hungria;1262 Reino da Hungria;1274 Reino da Hungria
Palmares -36.05 -9.17|1250 Povos indígenas;1262 Povos indígenas;1274 Povos indígenas
Jacarta 106.83 -6.18|1250 Reino da Sunda (Pajajaran);1262 Reino da Sunda (Pajajaran);1274 Reino da Sunda (Pajajaran)
Karlsruhe 8.4 49.01|1250 Margraviato de Baden;1262 Margraviato de Baden;1274 Margraviato de Baden
Kassa_Košice 21.26 48.72|1250 Reino da Hungria;1262 Reino da Hungria;1274 Reino da Hungria
Satu_Mare 22.88 47.79|1250 Reino da Hungria;1262 Reino da Hungria;1274 Reino da Hungria
Fenestrelle 7.05 45.04|1250 Ducado de Saboia;1262 Ducado de Saboia;1274 Ducado de Saboia
Lugoj 21.9 45.69|1250 Reino da Hungria;1262 Reino da Hungria;1274 Reino da Hungria
Debrecen 21.63 47.53|1250 Reino da Hungria;1262 Reino da Hungria;1274 Reino da Hungria
Bahawalpur 71.68 29.4|1250 Sultanato de Multan (Langah);1262 Sultanato de Multan (Langah);1274 Sultanato de Multan (Langah)
Serang 106.15 -6.15|1250 Reino da Sunda (Pajajaran);1262 Reino da Sunda (Pajajaran);1274 Reino da Sunda (Pajajaran)
Nagykanizsa 16.99 46.45|1250 Reino da Hungria;1262 Reino da Hungria;1274 Reino da Hungria
Vác 19.13 47.78|1250 Reino da Hungria;1262 Reino da Hungria;1274 Reino da Hungria
Şamaxı 48.64 40.63|1250 Xirvan (xirvanxás);1262 Xirvan (xirvanxás);1274 Xirvan (xirvanxás)
Rastatt 8.2 48.86|1250 Margraviato de Baden;1262 Margraviato de Baden;1274 Margraviato de Baden
Cao_Bằng 106.26 22.67|1250 Đại Việt (dinastia Lê);1262 Đại Việt (dinastia Lê);1274 Đại Việt (dinastia Lê)
Hue 107.59 16.46|1250 Đại Việt (dinastia Lê);1262 Đại Việt (dinastia Lê);1274 Đại Việt (dinastia Lê)
Kinsale -8.52 51.71|1250 Senhorio da Irlanda (Inglaterra);1262 Senhorio da Irlanda (Inglaterra);1274 Senhorio da Irlanda (Inglaterra)
Nijni_Novgorod 44.0 56.33|1250 Grão-Principado de Moscou;1262 Grão-Principado de Moscou;1274 Grão-Principado de Moscou
Budapeste_46 19.04 47.5|1250 Reino da Hungria;1262 Reino da Hungria;1274 Reino da Hungria
Székesfehérvár 18.41 47.19|1250 Reino da Hungria;1262 Reino da Hungria;1274 Reino da Hungria
Recife -34.93 -8.06|1250 Povos indígenas;1262 Povos indígenas;1274 Povos indígenas
Stralsund 13.08 54.31|1250 Ducado da Pomerânia;1262 Ducado da Pomerânia;1274 Ducado da Pomerânia
Szczecin 14.55 53.43|1250 Ducado da Pomerânia;1262 Ducado da Pomerânia;1274 Ducado da Pomerânia
Kołobrzeg 15.6 54.15|1250 Ducado da Pomerânia;1262 Ducado da Pomerânia;1274 Ducado da Pomerânia
Lębork 17.75 54.54|1250 Ducado da Pomerânia;1262 Ducado da Pomerânia;1274 Ducado da Pomerânia
Gryfino_leste 14.6 53.25|1250 Ducado da Pomerânia;1262 Ducado da Pomerânia;1274 Ducado da Pomerânia
Sedan 4.94 49.7|1250 Senhorio de Sedan;1262 Senhorio de Sedan;1274 Senhorio de Sedan
Limerick -8.6 52.65|1250 Senhorio da Irlanda (Inglaterra);1262 Senhorio da Irlanda (Inglaterra);1274 Senhorio da Irlanda (Inglaterra)
Galway -8.95 53.3|1250 Senhorio da Irlanda (Inglaterra);1262 Senhorio da Irlanda (Inglaterra);1274 Senhorio da Irlanda (Inglaterra)
Belize -88.2 17.5|1250 Dzuluinicob (província maia);1262 Dzuluinicob (província maia);1274 Dzuluinicob (província maia)
Budapeste_45 19.04 47.5|1250 Reino da Hungria;1262 Reino da Hungria;1274 Reino da Hungria
Bratislava_45 17.11 48.17|1250 Reino da Hungria;1262 Reino da Hungria;1274 Reino da Hungria
Nagapattinam 79.83 10.77|1250 Império de Vijayanagara;1262 Império de Vijayanagara;1274 Império de Vijayanagara
Philippeville 4.54 50.2|1250 Principado-Bispado de Liège;1262 Principado-Bispado de Liège;1274 Principado-Bispado de Liège
Mariembourg 4.52 50.1|1250 Principado-Bispado de Liège;1262 Principado-Bispado de Liège;1274 Principado-Bispado de Liège
Komárno 18.13 47.76|1250 Reino da Hungria;1262 Reino da Hungria;1274 Reino da Hungria
Mumbai 72.88 19.07|1250 Sultanato de Guzerate;1262 Sultanato de Guzerate;1274 Sultanato de Guzerate
Padang 100.4 -0.93|1250 Reino de Pagaruyung (Minangkabau);1262 Reino de Pagaruyung (Minangkabau);1274 Reino de Pagaruyung (Minangkabau)
Colônia_do_Sacramento -57.75 -34.42|1250 Charruas, chanás e guaranis;1262 Charruas, chanás e guaranis;1274 Charruas, chanás e guaranis
Bratislava_44 17.11 48.15|1250 Reino da Hungria;1262 Reino da Hungria;1274 Reino da Hungria
Neuchâtel 6.93 47.0|1250 Condado de Neuchâtel;1262 Condado de Neuchâtel;1274 Condado de Neuchâtel
Caracas -66.9 10.48|1250 Povos indígenas;1262 Povos indígenas;1274 Povos indígenas
Rosário -60.65 -32.95|1250 Puelmapu (mapuches, ranqueles e tehuelch;1262 Puelmapu (mapuches, ranqueles e tehuelch;1274 Puelmapu (mapuches, ranqueles e tehuelch
Brod 18.0 45.1|1250 Reino da Hungria;1262 Reino da Hungria;1274 Reino da Hungria
Thane 72.97 19.2|1250 Sultanato de Guzerate;1262 Sultanato de Guzerate;1274 Sultanato de Guzerate
Bassein 72.83 19.37|1250 Sultanato de Guzerate;1262 Sultanato de Guzerate;1274 Sultanato de Guzerate
Santo_Ângelo -54.26 -28.3|1250 Charruas, chanás e guaranis;1262 Charruas, chanás e guaranis;1274 Charruas, chanás e guaranis
Rivera -55.55 -30.9|1250 Charruas, chanás e guaranis;1262 Charruas, chanás e guaranis;1274 Charruas, chanás e guaranis
Masoller -55.19 -31.16|1250 Charruas, chanás e guaranis;1262 Charruas, chanás e guaranis;1274 Charruas, chanás e guaranis
Encarnação -55.87 -27.3|1250 Mbya;1262 Mbya;1274 Mbya
Gondar 37.46 12.6|1250 Abissínia;1262 Abissínia;1274 Abissínia
Quelimane 36.89 -17.88|1250 Povos bantos;1262 Povos bantos;1274 Povos bantos
Antananarivo 47.52 -18.91|1250 Chefias merinas;1262 Chefias merinas;1274 Chefias merinas
La_Paz -68.15 -16.5|1250 Império Inca;1262 Império Inca;1274 Império Inca
Tartu 26.72 58.38|1250 Bispado de Dor;1262 Bispado de Dor;1274 Bispado de Dor
Cēsis 25.27 57.31|1250 Livônia (Ordem;1262 Livônia (Ordem;1274 Livônia (Ordem
Riga 24.11 56.95|1250 Livônia (Ordem/Arcebispado de Riga;1262 Livônia (Ordem/Arcebispado de Riga;1274 Livônia (Ordem/Arcebispado de Riga
Kuressaare 22.49 58.25|1250 Bispado de Ösel;1262 Bispado de Ösel;1274 Bispado de Ösel
Jelgava 23.72 56.65|1250 Livônia (Ordem;1262 Livônia (Ordem;1274 Livônia (Ordem
Kazan 49.12 55.79|1250 Canato de Caz;1262 Canato de Caz;1274 Canato de Caz
Ufa 55.97 54.74|1250 Bashk;1262 Bashk;1274 Bashk
Dithmarschen_Heide 9.1 54.2|1250 República de Dith;1262 República de Dith;1274 República de Dith
Kassel 9.48 51.31|1250 Landgraviato de Hesse;1262 Landgraviato de Hesse;1274 Landgraviato de Hesse
Jever 7.9 53.57|1250 Senhorio de Jever;1262 Senhorio de Jever;1274 Senhorio de Jever
Metz 6.18 49.12|1250 Bispados de Metz;1262 Bispados de Metz;1274 Bispados de Metz
Montalcino 11.49 43.06|1250 República de Siena;1262 República de Siena;1274 República de Siena
Quios 26.1 38.37|1250 Quios;1262 Quios;1274 Quios
Ulcinj 19.21 41.93|1250 República de Ven;1262 República de Ven;1274 República de Ven
Lisboa -9.14 38.71|1250 Reino de Portugal;1262 Reino de Portugal;1274 Reino de Portugal
Ahmedabad 72.58 23.02|1250 Sultanato de Guz;1262 Sultanato de Guz;1274 Sultanato de Guz
Colombo 79.86 6.93|1250 Reino de Kotte/Ceilão;1262 Reino de Kotte/Ceilão;1274 Reino de Kotte/Ceilão
Kotte 79.9 6.89|1250 Reino de Kotte;1262 Reino de Kotte;1274 Reino de Kotte
Mrauk-U 93.19 20.59|1250 Reino de Mrauk;1262 Reino de Mrauk;1274 Reino de Mrauk
Chiang_Mai 98.98 18.79|1250 Reino de Lan Na;1262 Reino de Lan Na;1274 Reino de Lan Na
Ayutthaya 100.57 14.35|1250 Reino de Ayutthaya (Sião);1262 Reino de Ayutthaya (Sião);1274 Reino de Ayutthaya (Sião)
Vientiane 102.6 17.97|1250 Reino de Lan Xang;1262 Reino de Lan Xang;1274 Reino de Lan Xang
Mombaça 39.60 -3.95|1250 Sultanato de Mom;1262 Sultanato de Mom;1274 Sultanato de Mom
Gao -0.04 16.27|1250 Império Songai;1262 Império Songai;1274 Império Songai
Temuco -72.6 -38.74|1250 Wallmapu;1262 Wallmapu;1274 Wallmapu
Ehrenbreitstein 7.615 50.365|1250 Eleitorado de Tré;1262 Eleitorado de Tré;1274 Eleitorado de Tré
Reval 24.75 59.44|1250 Livônia (Ordem Teutônica);1262 Livônia (Ordem Teutônica);1274 Livônia (Ordem Teutônica)
Põltsamaa 25.97 58.65|1250 Livônia (Ordem Teutônica);1262 Livônia (Ordem Teutônica);1274 Livônia (Ordem Teutônica)
Udaipur 73.71 24.58|1250 Reinos rajputes (Mewar, Marwar, Amber e ;1262 Reinos rajputes (Mewar, Marwar, Amber e ;1274 Reinos rajputes (Mewar, Marwar, Amber e 
Angol -72.7 -37.8|1250 Wallmapu (mapuches independentes);1262 Wallmapu (mapuches independentes);1274 Wallmapu (mapuches independentes)
Viljandi 25.6 58.36|1250 Livônia (Ordem Teutônica);1262 Livônia (Ordem Teutônica);1274 Livônia (Ordem Teutônica)
Pärnu 24.5 58.39|1250 Bispado de Ösel-Wiek;1262 Bispado de Ösel-Wiek;1274 Bispado de Ösel-Wiek
Amboina 128.18 -3.7|1250 Molucas (Ternate, Tidore e outros);1262 Molucas (Ternate, Tidore e outros);1274 Molucas (Ternate, Tidore e outros)
Mergui 98.6 12.44|1250 Reino de Ayutthaya (Sião);1262 Reino de Ayutthaya (Sião);1274 Reino de Ayutthaya (Sião)
Osorno -73.14 -40.57|1250 Wallmapu (mapuches independentes);1262 Wallmapu (mapuches independentes);1274 Wallmapu (mapuches independentes)
Mirandola 11.07 44.89|1250 Condado de Mirandola;1262 Condado de Mirandola;1274 Condado de Mirandola
Savanur 75.33 14.97|1250 Império de Vijayanagara;1262 Império de Vijayanagara;1274 Império de Vijayanagara
Lassa 91.1 29.65|1250 Tibete (Rinpungpa);1262 Tibete (Rinpungpa);1274 Tibete (Rinpungpa)
Gingee 79.42 12.25|1250 Império de Vijayanagara;1262 Império de Vijayanagara;1274 Império de Vijayanagara
Vellore 79.13 12.92|1250 Império de Vijayanagara;1262 Império de Vijayanagara;1274 Império de Vijayanagara
Vinnytsia 28.47 49.23|1250 Grão-Ducado da Lituânia;1262 Grão-Ducado da Lituânia;1274 Grão-Ducado da Lituânia
Kolar 78.13 13.14|1250 Império de Vijayanagara;1262 Império de Vijayanagara;1274 Império de Vijayanagara
Pereiaslav 31.45 50.07|1250 Grão-Ducado da Lituânia;1262 Grão-Ducado da Lituânia;1274 Grão-Ducado da Lituânia
Chyhyryn 32.66 49.08|1250 Grão-Ducado da Lituânia;1262 Grão-Ducado da Lituânia;1274 Grão-Ducado da Lituânia
Bratslav 28.94 48.82|1250 Grão-Ducado da Lituânia;1262 Grão-Ducado da Lituânia;1274 Grão-Ducado da Lituânia
Bila_Tserkva 30.11 49.8|1250 Grão-Ducado da Lituânia;1262 Grão-Ducado da Lituânia;1274 Grão-Ducado da Lituânia
Kyiv 30.52 50.45|1250 Grão-Ducado da Lituânia;1262 Grão-Ducado da Lituânia;1274 Grão-Ducado da Lituânia
Poltava 34.55 49.59|1250 Grão-Ducado da Lituânia;1262 Grão-Ducado da Lituânia;1274 Grão-Ducado da Lituânia
Madras 80.27 13.08|1250 Império de Vijayanagara;1262 Império de Vijayanagara;1274 Império de Vijayanagara
Gurramkonda 78.58 13.78|1250 Império de Vijayanagara;1262 Império de Vijayanagara;1274 Império de Vijayanagara
Kadapa 78.82 14.47|1250 Império de Vijayanagara;1262 Império de Vijayanagara;1274 Império de Vijayanagara
Arcot 79.33 12.9|1250 Império de Vijayanagara;1262 Império de Vijayanagara;1274 Império de Vijayanagara
Mangalore 74.86 12.88|1250 Império de Vijayanagara;1262 Império de Vijayanagara;1274 Império de Vijayanagara
Minsk 27.57 53.9|1250 Grão-Ducado da Lituânia;1262 Grão-Ducado da Lituânia;1274 Grão-Ducado da Lituânia
Hofuf 49.58 25.38|1250 Tribos árabes;1262 Tribos árabes;1274 Tribos árabes
Ramanathapuram 78.83 9.37|1250 Império de Vijayanagara;1262 Império de Vijayanagara;1274 Império de Vijayanagara
Nikopol 34.4 47.57|1250 Campos Selvagens (estepe);1262 Campos Selvagens (estepe);1274 Campos Selvagens (estepe)
Surat 72.83 21.2|1250 Sultanato de Guzerate;1262 Sultanato de Guzerate;1274 Sultanato de Guzerate
Bharuch 72.99 21.7|1250 Sultanato de Guzerate;1262 Sultanato de Guzerate;1274 Sultanato de Guzerate
Savannah -81.09 32.08|1250 Chefias mississipianas (Coosa e outras);1262 Chefias mississipianas (Coosa e outras);1274 Chefias mississipianas (Coosa e outras)
Pensacola -87.2 30.42|1250 None;1262 None;1274 None
Rajpipla 73.5 21.87|1250 Sultanato de Guzerate;1262 Sultanato de Guzerate;1274 Sultanato de Guzerate
Jaipur 75.79 26.91|1250 Reinos rajputes (Mewar, Marwar, Amber e ;1262 Reinos rajputes (Mewar, Marwar, Amber e ;1274 Reinos rajputes (Mewar, Marwar, Amber e 
Tiruchirappalli 78.7 10.8|1250 Império de Vijayanagara;1262 Império de Vijayanagara;1274 Império de Vijayanagara
Karikal 79.83 10.92|1250 Império de Vijayanagara;1262 Império de Vijayanagara;1274 Império de Vijayanagara
Mysore 76.64 12.3|1250 Império de Vijayanagara;1262 Império de Vijayanagara;1274 Império de Vijayanagara
Bednur 75.03 13.82|1250 Império de Vijayanagara;1262 Império de Vijayanagara;1274 Império de Vijayanagara
Gorkha 84.63 28.0|1250 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1262 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1274 Reinos Chaubisi (Lamjung, Tanahun, Palpa
Chitradurga 76.4 14.23|1250 Império de Vijayanagara;1262 Império de Vijayanagara;1274 Império de Vijayanagara
Montgomery -86.3 32.38|1250 Chefias mississipianas (Coosa e outras);1262 Chefias mississipianas (Coosa e outras);1274 Chefias mississipianas (Coosa e outras)
Mendoza -68.84 -32.89|1250 Puelmapu (mapuches, ranqueles e tehuelch;1262 Puelmapu (mapuches, ranqueles e tehuelch;1274 Puelmapu (mapuches, ranqueles e tehuelch
Akhaltsikhe 42.98 41.64|1250 Atabegado;1262 Atabegado;1274 Atabegado
Burhanpur 76.23 21.31|1250 Sultanato de Kha;1262 Sultanato de Kha;1274 Sultanato de Kha
Luanda 13.24 -8.84|1250 Reino do Congo;1262 Reino do Congo;1274 Reino do Congo
San_Luis_Potosí -100.98 22.15|1250 Grande Chich;1262 Grande Chich;1274 Grande Chich
Aquisgrano_Rheinberg 6.6 51.55|1250 Eleitorado de Col;1262 Eleitorado de Col;1274 Eleitorado de Col
Göttingen 9.93 51.53|1250 Principado de Cal;1262 Principado de Cal;1274 Principado de Cal
Osterode 10.25 51.73|1250 Principado de Gru;1262 Principado de Gru;1274 Principado de Gru
Rheinberg 6.6 51.55|1250 Eleitorado de Colônia;1262 Eleitorado de Colônia;1274 Eleitorado de Colônia
Hetu_Ala 124.87 41.7|1250 Tribos jurchéns;1262 Tribos jurchéns;1274 Tribos jurchéns
Hanôver 9.73 52.37|1250 Principado de Calenberg-Göttingen;1262 Principado de Calenberg-Göttingen;1274 Principado de Calenberg-Göttingen
Bogor 106.8 -6.6|1250 Reino da Sunda (Pajajaran);1262 Reino da Sunda (Pajajaran);1274 Reino da Sunda (Pajajaran)
Olivença -7.1 38.68|1250 Reino de Portugal;1262 Reino de Portugal;1274 Reino de Portugal
Fort-Dauphin 46.98 -25.0|1250 Povos e chefias de Madagascar;1262 Povos e chefias de Madagascar;1274 Povos e chefias de Madagascar
Santa_Fé -105.94 35.69|1250 Pewa;1262 Pewa;1274 Pewa
Québec -71.21 46.81|1250 Caçadores-coletores da floresta subártic;1262 Caçadores-coletores da floresta subártic;1274 Caçadores-coletores da floresta subártic
Kumasi -1.62 6.69|1250 Estados acãs do interior;1262 Estados acãs do interior;1274 Estados acãs do interior
El_Fasher 25.35 13.63|1250 Reino Tunjur (Darfur);1262 Reino Tunjur (Darfur);1274 Reino Tunjur (Darfur)
Abomei 1.99 7.19|1250 Chefias do planalto de Abomé;1262 Chefias do planalto de Abomé;1274 Chefias do planalto de Abomé
Londres -0.13 51.5|1250 Reino da Ing;1262 Reino da Ing;1274 Reino da Ing
Vercelli 8.42 45.32|1250 Ducado de Sab;1262 Ducado de Sab;1274 Ducado de Sab
Donauwörth 10.78 48.72|1250 Cidade Livre de Don;1262 Cidade Livre de Don;1274 Cidade Livre de Don
Asirgarh 76.29 21.47|1250 Sultanato de Kha;1262 Sultanato de Kha;1274 Sultanato de Kha
Agartala 91.28 23.83|1250 Reino de Trip;1262 Reino de Trip;1274 Reino de Trip
Shigatse 88.88 29.27|1250 Tibete;1262 Tibete;1274 Tibete
Shenyang 123.43 41.8|1250 Dinastia Ming;1262 Dinastia Ming;1274 Dinastia Ming
Tainan 120.2 23.0|1250 Povos indígenas de T/Povos aborígenes;1262 Povos indígenas de T/Povos aborígenes;1274 Povos indígenas de T/Povos aborígenes
Benguela 13.4 -12.58|1250 Povos bantos;1262 Povos bantos;1274 Povos bantos
Arguim -16.45 20.6|1250 Arguim (P;1262 Arguim (P;1274 Arguim (P
Yeniseysk 92.17 58.45|1250 Povos da Sibéria (evenques, iacutos, sam;1262 Povos da Sibéria (evenques, iacutos, sam;1274 Povos da Sibéria (evenques, iacutos, sam
Annapolis_Royal -65.4 44.75|1250 Mi'kma'ki (mi'kmaq);1262 Mi'kma'ki (mi'kmaq);1274 Mi'kma'ki (mi'kmaq)
Port_Royal_Acádia -65.5 44.75|1250 Mi'kma'ki (mi'kmaq);1262 Mi'kma'ki (mi'kmaq);1274 Mi'kma'ki (mi'kmaq)
Port_Royal -65.5 44.75|1250 Mi'kma'ki (mi'kmaq);1262 Mi'kma'ki (mi'kmaq);1274 Mi'kma'ki (mi'kmaq)
Georgetown -58.16 6.81|1250 Povos indígenas;1262 Povos indígenas;1274 Povos indígenas
Fushun 123.92 41.87|1250 Dinastia Ming;1262 Dinastia Ming;1274 Dinastia Ming
Bone 120.25 -4.54|1250 Reino de Bone;1262 Reino de Bone;1274 Reino de Bone
Frankenthal 8.35 49.53|1250 Eleitorado do Pal;1262 Eleitorado do Pal;1274 Eleitorado do Pal
Amberg 11.86 49.44|1250 Eleitorado do Palatinado;1262 Eleitorado do Palatinado;1274 Eleitorado do Palatinado
Mogúncia 8.27 50.0|1250 Eleitorado de Mog;1262 Eleitorado de Mog;1274 Eleitorado de Mog
Würzburg 9.93 49.79|1250 Principado-Bispado de W;1262 Principado-Bispado de W;1274 Principado-Bispado de W
Magdeburgo 11.63 52.13|1250 Arcebispado de Mag;1262 Arcebispado de Mag;1274 Arcebispado de Mag
Wismar 11.46 53.89|1250 Ducado de Meck;1262 Ducado de Meck;1274 Ducado de Meck
Güstrow 12.18 53.8|1250 Ducado de Meck;1262 Ducado de Meck;1274 Ducado de Meck
Bremervörde 9.14 53.48|1250 Príncipe-Arc;1262 Príncipe-Arc;1274 Príncipe-Arc
Aarhus 10.15 56.16|1250 Dinamarca-N;1262 Dinamarca-N;1274 Dinamarca-N
La_Rochelle -1.15 46.16|1250 Reino da França;1262 Reino da França;1274 Reino da França
Tsaparang 79.67 31.48|1250 Reino de Guge;1262 Reino de Guge;1274 Reino de Guge
Kaiyuan 124.04 42.54|1250 Dinastia Ming;1262 Dinastia Ming;1274 Dinastia Ming
Jinzhou 121.13 41.1|1250 Dinastia Ming;1262 Dinastia Ming;1274 Dinastia Ming
Keelung 121.74 25.13|1250 Povos indígenas de T/Povos aborígenes;1262 Povos indígenas de T/Povos aborígenes;1274 Povos indígenas de T/Povos aborígenes
Ilha_de_Moçambique 40.72 -15.03|1250 *;1262 *;1274 *
Plymouth_MA -70.67 41.96|1250 Povos algonquinos do litoral (powhatans,;1262 Povos algonquinos do litoral (powhatans,;1274 Povos algonquinos do litoral (powhatans,
Boston -71.06 42.36|1250 Povos algonquinos do litoral (powhatans,;1262 Povos algonquinos do litoral (powhatans,;1274 Povos algonquinos do litoral (powhatans,
Nova_Amsterdã -73.98 40.75|1250 Lenapes;1262 Lenapes;1274 Lenapes
Yakutsk 129.73 62.03|1250 Povos da Sibéria (evenques, iacutos, sam;1262 Povos da Sibéria (evenques, iacutos, sam;1274 Povos da Sibéria (evenques, iacutos, sam
Landau 8.12 49.2|1250 Cidade Livre de Land;1262 Cidade Livre de Land;1274 Cidade Livre de Land
Quilengues 14.08 -14.08|1250 Povos bantos;1262 Povos bantos;1274 Povos bantos
Caconda 15.06 -13.74|1250 Povos bantos;1262 Povos bantos;1274 Povos bantos
Colmar 7.36 48.08|1250 Alsácia (bispado de Estrasburgo, Décapol;1262 Alsácia (bispado de Estrasburgo, Décapol;1274 Alsácia (bispado de Estrasburgo, Décapol
Philippsburg 8.45 49.23|1250 Principado-Bispado de Esp;1262 Principado-Bispado de Esp;1274 Principado-Bispado de Esp
Tobago -60.7 11.23|1250 Tobago (caribes);1262 Tobago (caribes);1274 Tobago (caribes)
Erfurt 11.03 50.98|1250 Cidade de E;1262 Cidade de E;1274 Cidade de E
Mannheim 8.47 49.49|1250 Eleitorado do Palatinado;1262 Eleitorado do Palatinado;1274 Eleitorado do Palatinado
Saarbrücken 7.0 49.24|1250 Condados de Nassau;1262 Condados de Nassau;1274 Condados de Nassau
Nova_York -73.95 40.72|1250 Lenapes;1262 Lenapes;1274 Lenapes
Braunau 13.04 48.26|1250 Ducado da Baviera;1262 Ducado da Baviera;1274 Ducado da Baviera
Montreal_ -73.6 45.5|1250 Caçadores-coletores da floresta subártic;1262 Caçadores-coletores da floresta subártic;1274 Caçadores-coletores da floresta subártic
Frankfurt 8.68 50.11|1250 Cidade Livre;1262 Cidade Livre;1274 Cidade Livre
Urumqi 87.6 43.8|1250 Oirates (dörbetes, torgutes, khoshut e z;1262 Oirates (dörbetes, torgutes, khoshut e z;1274 Oirates (dörbetes, torgutes, khoshut e z
Montreal -73.57 45.5|1250 Caçadores-coletores da floresta subártic;1262 Caçadores-coletores da floresta subártic;1274 Caçadores-coletores da floresta subártic
Pointe-à-Pitre -61.53 16.24|1250 Caribes;1262 Caribes;1274 Caribes
Kinmen 118.37 24.45|1250 Dinastia Ming;1262 Dinastia Ming;1274 Dinastia Ming
Hong_Kong 114.15 22.35|1250 Dinastia Ming;1262 Dinastia Ming;1274 Dinastia Ming
Palembang 104.75 -2.98|1250 Reino de Palembang;1262 Reino de Palembang;1274 Reino de Palembang
Guastalla 10.65 44.92|1250 Condado de Gua;1262 Condado de Gua;1274 Condado de Gua
Halberstadt 11.05 51.9|1250 Principado-Bispado de Halb;1262 Principado-Bispado de Halb;1274 Principado-Bispado de Halb
Dege 98.58 31.81|1250 Kham;1262 Kham;1274 Kham
Guiyang 106.7 26.6|1250 Dinastia Ming;1262 Dinastia Ming;1274 Dinastia Ming
Guilin 110.28 25.28|1250 Dinastia Ming;1262 Dinastia Ming;1274 Dinastia Ming
Zhoushan 122.1 30.05|1250 Dinastia Ming;1262 Dinastia Ming;1274 Dinastia Ming
Xiamen_45 118.1 24.5|1250 Dinastia Ming;1262 Dinastia Ming;1274 Dinastia Ming
Santa_Cruz_45 -64.75 17.73|1250 None;1262 None;1274 None
Xiamen 118.1 24.47|1250 Dinastia Ming;1262 Dinastia Ming;1274 Dinastia Ming
Santa_Cruz -64.75 17.73|1250 None;1262 None;1274 None
Bremen_Stade 9.47 53.6|1250 Príncipe-Arcebispado d;1262 Príncipe-Arcebispado d;1274 Príncipe-Arcebispado d
Nizhnekolymsk 160.9 68.5|1250 Povos da Sibéria (even;1262 Povos da Sibéria (even;1274 Povos da Sibéria (even
Xining 101.77 36.62|1250 Dinastia Ming;1262 Dinastia Ming;1274 Dinastia Ming
Castries -60.99 14.01|1250 Caribes;1262 Caribes;1274 Caribes
Richmond -77.44 37.54|1250 Povos algonquinos do l;1262 Povos algonquinos do l;1274 Povos algonquinos do l
Aberdeen -2.15 57.15|1250 Reino da Esc;1262 Reino da Esc;1274 Reino da Esc
Orange 4.81 44.14|1250 Principado de Or;1262 Principado de Or;1274 Principado de Or
Copenhague_45 12.53 55.67|1250 Dinamarca-N;1262 Dinamarca-N;1274 Dinamarca-N
Trondheim 10.4 63.4|1250 Dinamarca-N;1262 Dinamarca-N;1274 Dinamarca-N
Chita 113.5 52.05|1250 Transba;1262 Transba;1274 Transba
Ha_Tinh 105.88 18.34|1250 Đại Việt (d;1262 Đại Việt (d;1274 Đại Việt (d
Cidade_do_Cabo 18.45 -33.95|1250 Povos cois;1262 Povos cois;1274 Povos cois
Paramaribo -55.2 5.82|1250 Povos da Gui;1262 Povos da Gui;1274 Povos da Gui
Erie_PA -80.08 42.1|1250 Eries;1262 Eries;1274 Eries
Nerchinsk 116.55 51.98|1250 Transbai;1262 Transbai;1274 Transbai
Caiena -52.33 4.92|1250 Povos da Gui;1262 Povos da Gui;1274 Povos da Gui
Saint-Louis -16.5 16.03|1250 Povos e che;1262 Povos e che;1274 Povos e che
Heraclião 25.13 35.33|1250 República de V;1262 República de V;1274 República de V
Dinant 4.92 50.255|1250 Principado-Bispado de L;1262 Principado-Bispado de L;1274 Principado-Bispado de L
Estrasburgo 7.75 48.58|1250 Cidade Livre;1262 Cidade Livre;1274 Cidade Livre
Zweibrücken 7.36 49.25|1250 Ducado do Pal;1262 Ducado do Pal;1274 Ducado do Pal
Halle 11.97 51.48|1250 Arcebispado;1262 Arcebispado;1274 Arcebispado
Brunsvique 10.52 52.27|1250 Cidade de B;1262 Cidade de B;1274 Cidade de B
Oldenburg 8.21 53.14|1250 Condado de Old;1262 Condado de Old;1274 Condado de Old
Khotyn 26.49 48.51|1250 Principado da Mol;1262 Principado da Mol;1274 Principado da Mol
Hualien 121.55 23.98|1250 Povos indígenas de T;1262 Povos indígenas de T;1274 Povos indígenas de T
Guam 144.79 13.45|1250 Guam (c;1262 Guam (c;1274 Guam (c
Filadélfia -75.17 39.98|1250 Lenapes;1262 Lenapes;1274 Lenapes
Cafayate -65.98 -26.07|1250 Vales;1262 Vales;1274 Vales
Ayawaso -0.28 5.68|1250 Reino de Acra;1262 Reino de Acra;1274 Reino de Acra
Bulawayo 28.58 -20.15|1250 Reino de Butua;1262 Reino de Butua;1274 Reino de Butua
Dubrovnik 18.1 42.65|1250 República de Rag;1262 República de Rag;1274 República de Rag
Iași 27.59 47.16|1250 Principado da Mol;1262 Principado da Mol;1274 Principado da Mol
Abakan 91.4 53.7|1250 Quirguizes;1262 Quirguizes;1274 Quirguizes
Saigon 106.7 10.78|1250 Reino do Camb;1262 Reino do Camb;1274 Reino do Camb
Havana -82.38 23.13|1250 Cuba/Capitania;1262 Cuba/Capitania;1274 Cuba/Capitania
Hotin 26.49 48.51|1250 Principado da Moldávia;1262 Principado da Moldávia;1274 Principado da Moldávia
Petropavlovsk-Kamchatski 158.65 53.02|1250 Itelmenes;1262 Itelmenes;1274 Itelmenes
Bencoolen 102.26 -3.8|1250 Sumatra;1262 Sumatra;1274 Sumatra
Lexington -84.5 38.04|1250 Vale do Ohio;1262 Vale do Ohio;1274 Vale do Ohio
Columbus -83.0 39.96|1250 Vale do Ohio;1262 Vale do Ohio;1274 Vale do Ohio
Barcelonnette 6.65 44.39|1250 Ducado de Sab;1262 Ducado de Sab;1274 Ducado de Sab
Liège 5.57 50.64|1250 Principado-Bispado de Liège;1262 Principado-Bispado de Liège;1274 Principado-Bispado de Liège
Celle 10.08 52.62|1250 Principado de Lun;1262 Principado de Lun;1274 Principado de Lun
Quedlinburg 11.15 51.79|1250 Estados men;1262 Estados men;1274 Estados men
Nordhausen 10.79 51.5|1250 Estados men;1262 Estados men;1274 Estados men
Paramushir 155.8 50.35|1250 Ainus;1262 Ainus;1274 Ainus
Simushir 152.0 47.0|1250 Ainus;1262 Ainus;1274 Ainus
Kunashir 145.9 44.15|1250 Ainus;1262 Ainus;1274 Ainus
Kythira 23.0 36.2|1250 República de Ven;1262 República de Ven;1274 República de Ven
Nassau -77.35 25.06|1250 Bahamas;1262 Bahamas;1274 Bahamas
Ha_Tien 104.49 10.38|1250 Reino do Cam;1262 Reino do Cam;1274 Reino do Cam
Champasak 105.87 14.89|1250 Reino de Lan;1262 Reino de Lan;1274 Reino de Lan
Anadyr 177.0 64.8|1250 Chukotka;1262 Chukotka;1274 Chukotka
Barnaul 83.77 53.35|1250 Altai;1262 Altai;1274 Altai
Iqaluit -68.52 63.75|1250 Inuítes;1262 Inuítes;1274 Inuítes
Kuujjuaq -68.4 58.1|1250 Innus;1262 Innus;1274 Innus
Hanau 8.92 50.13|1250 Condado de Han;1262 Condado de Han;1274 Condado de Han
Craiova 23.8 44.32|1250 Principado da Val;1262 Principado da Val;1274 Principado da Val
Trivandrum 76.94 8.52|1250 Reino de Ven;1262 Reino de Ven;1274 Reino de Ven
Bhawanipatna 83.16 19.91|1250 Reino de Kal;1262 Reino de Kal;1274 Reino de Kal
Vĩnh_Long 105.97 10.25|1250 Reino do Cam;1262 Reino do Cam;1274 Reino do Cam
Cần_Thơ 105.78 10.04|1250 Reino do Cam;1262 Reino do Cam;1274 Reino do Cam
Allada 2.15 6.66|1250 Reino de All;1262 Reino de All;1274 Reino de All
Labé -12.28 11.32|1250 Povos;1262 Povos;1274 Povos
Riad 46.72 24.63|1250 Tribos;1262 Tribos;1274 Tribos
Natchez -91.4 31.56|1250 Natchez;1262 Natchez;1274 Natchez
Vila_Boa_de_Goiás -50.14 -15.93|1250 Povos;1262 Povos;1274 Povos
Nuuk -51.74 64.18|1250 Groenlândia (in;1262 Groenlândia (in;1274 Groenlândia (in
Swellendam 20.44 -34.02|1250 Povos coi;1262 Povos coi;1274 Povos coi
Bakhchysarai 33.86 44.75|1250 Canato da Crim;1262 Canato da Crim;1274 Canato da Crim
Kottayam 76.52 9.59|1250 Principados do c;1262 Principados do c;1274 Principados do c
Ras_al-Khaimah 55.96 25.78|1250 Xeicados;1262 Xeicados;1274 Xeicados
Kyebi -0.55 6.17|1250 Estados ak;1262 Estados ak;1274 Estados ak
Rio_Grande -52.1 -32.03|1250 Povos/Charrua/Minuano;1262 Povos/Charrua/Minuano;1274 Povos/Charrua/Minuano
Nioro -9.59 15.23|1250 Povos/Tribos;1262 Povos/Tribos;1274 Povos/Tribos
Porto_Alegre -51.23 -30.03|1250 Povos;1262 Povos;1274 Povos
Syracuse -76.15 43.05|1250 Confederação Haud;1262 Confederação Haud;1274 Confederação Haud
Echota -84.2 35.5|1250 Nação Cher;1262 Nação Cher;1274 Nação Cher
Victoria_SC 55.45 -4.62|1250 */-;1262 */-;1274 */-
Port_Stanley -59.79 -51.52|1250 */-/Ilhas Mal;1262 */-/Ilhas Mal;1274 */-/Ilhas Mal
Veneza 12.33 45.44|1250 República de Ven;1262 República de Ven;1274 República de Ven
Roma 12.48 41.89|1250 Estados Papais;1262 Estados Papais;1274 Estados Papais
Salzburgo 13.04 47.8|1250 Principado-Arce;1262 Principado-Arce;1274 Principado-Arce
Nuremberg 11.08 49.45|1250 Cidade Livre Imperial de Nur;1262 Cidade Livre Imperial de Nur;1274 Cidade Livre Imperial de Nur
Hamburgo 10.0 53.55|1250 Cidade Livre;1262 Cidade Livre;1274 Cidade Livre
Melitopol 35.37 46.85|1250 Canato da Cri;1262 Canato da Cri;1274 Canato da Cri
Leh 77.58 34.16|1250 Reino de Lad;1262 Reino de Lad;1274 Reino de Lad
Bhuj 69.67 23.25|1250 Reino de Kut;1262 Reino de Kut;1274 Reino de Kut
Ranchi 85.33 23.36|1250 Chefias;1262 Chefias;1274 Chefias
Jabalpur 79.95 23.17|1250 Reino de Gar;1262 Reino de Gar;1274 Reino de Gar
Jagdalpur 82.02 19.08|1250 Reino de Bas;1262 Reino de Bas;1274 Reino de Bas
Jumla 82.18 29.27|1250 Reinos Bai;1262 Reinos Bai;1274 Reinos Bai
Almora 79.66 29.6|1250 Reino de Kum;1262 Reino de Kum;1274 Reino de Kum
Imphal 93.94 24.81|1250 Reino de Man;1262 Reino de Man;1274 Reino de Man
Bangcoc 100.5 13.75|1250 Reino de Ayu;1262 Reino de Ayu;1274 Reino de Ayu
Patani 101.27 6.87|1250 Reino de Ayu/Sultanato de Pat;1262 Reino de Ayu/Sultanato de Pat;1274 Reino de Ayu/Sultanato de Pat
Phnom_Penh 104.92 11.56|1250 Reino do Cam;1262 Reino do Cam;1274 Reino do Cam
Penang 100.33 5.41|1250 Kedah;1262 Kedah;1274 Kedah
Banyuwangi 114.37 -8.22|1250 Reino de Bla;1262 Reino de Bla;1274 Reino de Bla
Naha 127.68 26.21|1250 Reino de Ry/Reino das Ry/Ryukyu;1262 Reino de Ry/Reino das Ry/Ryukyu;1274 Reino de Ry/Reino das Ry/Ryukyu
Murzuq 13.92 25.92|1250 Fezzan;1262 Fezzan;1274 Fezzan
Kilwa 39.51 -8.96|1250 Sultanato de Kil;1262 Sultanato de Kil;1274 Sultanato de Kil
Oió 3.93 7.85|1250 Império de Oió;1262 Império de Oió;1274 Império de Oió
Kano 8.52 12.0|1250 Estados hau;1262 Estados hau;1274 Estados hau
Graaff-Reinet 24.53 -32.25|1250 Povos/Khoi/San;1262 Povos/Khoi/San;1274 Povos/Khoi/San
Chattanooga -85.31 35.05|1250 Reserva/Nação Che;1262 Reserva/Nação Che;1274 Reserva/Nação Che
San_Francisco -122.42 37.77|1250 */-;1262 */-;1274 */-
San_Diego -117.16 32.72|1250 */-;1262 */-;1274 */-
Kingston -76.79 17.97|1250 Jamaica/Índias Ocid;1262 Jamaica/Índias Ocid;1274 Jamaica/Índias Ocid
Sydney 151.21 -33.87|1250 Povos;1262 Povos;1274 Povos
Alice_Springs 133.88 -23.7|1250 Arrernte;1262 Arrernte;1274 Arrernte
Auckland 174.76 -36.85|1250 Nova Zel;1262 Nova Zel;1274 Nova Zel
Honolulu -157.86 21.31|1250 Reino/Reinos/Ilhas Hav;1262 Reino/Reinos/Ilhas Hav;1274 Reino/Reinos/Ilhas Hav
Papeete -149.57 -17.54|1250 Taiti/Reino/Povos;1262 Taiti/Reino/Povos;1274 Taiti/Reino/Povos'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in re.split(r';(?! )',r):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q in('-','*None') if x in('*','-') else q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
