"""Prova do bloco 1300-1324: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades60.py [b60-formas.json]"""
import json,re,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b60-formas.json')); S=[s for s in S if s['y0']<=1885]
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
T='''Paris 2.35 48.86|1300 Reino da Fra;1324 Reino da Fra
Bordeaux -.58 44.84|1300 Guiena (ocup;1302 Guiena (ocup;1303 Guiena (Ing;1324 Guiena (Ing
Lyon 4.84 45.76|1311 Arcebispado;1312 Reino da Fra
Dijon 5.04 47.32|1305 Ducado da Borgonha (Rob;1306 Ducado da Borgonha (Hugo;1315 Ducado da Borgonha (Eudes
Bruges 3.22 51.21|1301 Flandres (ocup;1302 Condado de Fla;1305 Condado de Flandres (Rob
Lille 3.06 50.63|1301 Flandres (ocup;1304 Reino da Fra
Edimburgo -3.2 55.93|1303 Sul da Esc;1304 Escócia (adm;1307 Sul da Esc;1314 Reino da Esc
Berwick -2.0 55.77|1317 Reino da Ing;1318 Reino da Esc
Dublin -6.26 53.35|1300 Reino da Ing;1324 Reino da Ing
Belfast -5.93 54.6|1314 Reino da Ing;1315 Ulster;1317 Ulster;1318 Reino da Ing
Estocolmo 18.07 59.33|1309 Reino da Suécia (Bir;1310 Reino da Suécia (par;1318 Reino da Suécia (Bir;1319 Reino da Suécia (Mag
Viena 16.37 48.21|1307 Terras dos Habsburgo (Alb;1308 Terras dos Habsburgo (Fre
Praga 14.42 50.09|1305 Reino da Boêmia (Ven;1306 Reino da Boêmia (Rod;1307 Reino da Boêmia (Hen;1310 Reino da Boêmia
Berlim 13.4 52.52|1319 Marca de Brandemburgo (din;1320 Marca de Brandemburgo (int;1323 Marca de Brandemburgo
Gdańsk 18.65 54.35|1305 Polônia (Ven;1306 Polônia (Vla;1307 Polônia (Vla;1308 Estado da Ordem
Poznań 16.93 52.41|1305 Polônia (Ven;1306 Grande Pol;1313 Grande Pol;1314 Polônia (Vla
Cracóvia 19.94 50.06|1305 Polônia (Ven;1306 Polônia (Vla;1319 Polônia (Vla;1320 Reino da Pol
Lviv 24.03 49.84|1300 Galícia e Volínia (Leão;1301 Galícia e Volínia (Yuri I;1308 Galícia e Volínia (And;1323 Galícia e Volínia (Yuri II
Polotsk 28.78 55.49|1306 Principado de Pol;1307 Grão-Ducado da Lit
Vitebsk 30.2 55.19|1319 Principado de Vit;1320 Grão-Ducado da Lit
Trenčín 18.04 48.89|1300 Reino da Hun;1301 Terras de Mát;1320 Terras de Mát;1321 Reino da Hun
Cluj 23.6 46.77|1300 Reino da Hun;1301 Transilvânia (Lad;1314 Transilvânia (Lad;1315 Reino da Hun
Belgrado 20.47 44.8|1300 Reino da Sír;1315 Reino da Sír;1316 Reino da Hun
Knin 16.2 44.04|1300 Croácia e Bós;1321 Croácia e Bós;1322 Croácia interior
Sarajevo 18.41 43.86|1300 Croácia e Bós;1322 Banato da Bós
Durrës 19.45 41.32|1303 Reino da Sér;1304 Durazzo
Atenas 23.73 37.98|1307 Ducado de Atenas (De;1308 Ducado de Atenas (Gua;1311 Ducado de Atenas
Rodes 28.22 36.44|1309 Império Biz
Constantinopla 28.95 41.02|1300 Império Biz;1324 Império Biz
Konya 32.48 37.87|1300 Sultanato de Rum;1307 Sultanato de Rum;1308 Beilhique de Kar
Kastamonu 33.78 41.38|1308 Sultanato de Rum;1309 Beilhique de Can
Sinop 35.08 41.97|1321 Sinop;1322 Beilhique de Can
Manisa 27.43 38.61|1312 Império Biz;1313 Beilhique de Sar
Milão 9.19 45.46|1301 Senhorio de Milão (Vis;1302 Senhorio de Milão (Del;1311 Senhorio de Milão (Vis
Pádua 11.88 45.41|1317 Comuna de Pád;1318 Senhorio de Pád
Vicenza 11.55 45.55|1310 Comuna de Pád;1311 Senhorio de Ver
Ferrara 11.62 44.84|1309 Ferrara (Est;1316 Ferrara (Est
Lucca 10.5 43.84|1313 Comuna de Luc;1314 Lucca e Pisa;1316 Senhorio de Lucca
Cagliari 9.12 39.23|1323 República de Pisa;1324 República de Pisa
Oristano 8.6 39.9|1300 Juizado de Arb
Nápoles 14.25 40.85|1308 Reino de Nápoles (Car;1309 Reino de Nápoles (Rob
Múrcia -1.13 37.99|1303 Coroa de Ara
Gibraltar -5.35 36.14|1308 Reino de Gra;1309 Coroa de Cas
Ceuta -5.31 35.89|1305 Sultanato Mer;1306 Reino de Gra;1308 Reino de Gra;1309 Sultanato Mer
Tlemcen -1.32 34.88|1300 Reino Zian;1307 Reino Zian
Argel 3.06 36.75|1306 Sultanato Mer;1307 Reino Zian
Bugia 5.08 36.75|1308 Haféssidas de Bug;1309 Reino Haf;1311 Haféssidas de Bug;1317 Haféssidas de Bug;1318 Reino Haf
Délhi 77.2 28.6|1300 Sultanato de Délhi (dinastia Kha;1319 Sultanato de Délhi (dinastia Kha;1320 Sultanato de Délhi (dinastia Tug
Daulatabad 75.21 19.94|1307 Reino Yad;1308 Reino Yadava de Devagiri (vas;1318 Sultanato de Dél
Warangal 79.6 17.97|1309 Reino Kak;1322 Reino Kak;1323 Sultanato de Dél
Madurai 78.12 9.92|1300 Reino Pan;1322 Reino Pan;1323 Sultanato de Dél
Ahmadabad 72.58 23.03|1303 Reino Vag;1304 Sultanato de Dél
Ujjain 75.78 23.18|1304 Reino Par;1305 Sultanato de Dél
Malda 88.14 25.0|1300 Sultanato de Lak;1323 Sultanato de Lak;1324 Sultanato de Dél
Darbhanga 85.9 26.15|1323 Reino de Mit;1324 Sultanato de Dél
Huế 107.6 16.46|1305 Champa;1306 Đại Việt
Pequim 116.4 39.9|1300 Império Yuan;1324 Império Yuan
Bagdá 44.39 33.34|1300 Ilcanato;1324 Ilcanato
Samarcanda 66.97 39.65|1300 Canato de Cha;1324 Canato de Cha
Almaty 76.9 43.25|1305 Ulus de Ög;1306 Canato de Cha
Cairo 31.24 30.04|1300 Sultanato Mam;1324 Sultanato Mam
Calais 1.86 50.95|1300 Reino da Fra;1312 Reino da Fra;1324 Reino da Fra
Abbeville 1.83 50.1|1300 Ponthieu;1312 Ponthieu;1324 Ponthieu
Perpignan 2.9 42.7|1300 Reino de Maiorca;1312 Reino de Maiorca;1324 Reino de Maiorca
Mostar 17.81 43.34|1300 Reino da Sér;1312 Reino da Sér;1324 Reino da Sér
Bursa 29.06 40.18|1300 Império Biz;1312 Império Biz;1324 Império Biz
Płock 19.7 52.55|1300 Ducado da Mas;1312 Ducado da Mas;1324 Ducado da Mas
Lausana_Moudon 6.8 46.67|1300 Baronia de Vaud;1312 Baronia de Vaud;1324 Baronia de Vaud
Bruxelas 4.35 50.85|1300 Ducado de Brabante (Jo;1312 Ducado de Brabante (Jo;1324 Ducado de Brabante (Jo
Świdnica 16.49 50.84|1300 Ducado de Świd;1312 Ducado de Świd;1324 Ducado de Świd
Freiburg 7.85 48.0|1300 Condado de Fre;1312 Condado de Fre;1324 Condado de Fre
Zurique 8.65 47.4|1300 Cidade Livre;1312 Cidade Livre;1324 Cidade Livre
Lüneburg 10.41 53.25|1300 Principado de Lün;1312 Principado de Lün;1324 Principado de Lün
Schwerin 11.41 53.63|1300 Condado de Schw;1312 Condado de Schw;1324 Condado de Schw
Arnsberg 8.08 51.4|1300 Condado de Arn;1312 Condado de Arn;1324 Condado de Arn
Bergen 5.33 60.39|1300 Reino da Noruega (Mag;1312 Reino da Noruega (Mag;1324 Reino da Noruega (Mag
Visby 18.3 57.63|1300 Reino da Suécia;1312 Reino da Suécia;1324 Reino da Suécia
Gênova 8.93 44.41|1300 República de Gên;1312 República de Gên;1324 República de Gên
Pavia 9.16 45.19|1300 Pavia;1312 Pavia;1324 Pavia
Forlì 12.04 44.22|1300 Forlì;1312 Forlì;1324 Forlì
Viterbo 12.11 42.42|1300 Viterbo e;1312 Viterbo e;1324 Viterbo e
Volterra 10.86 43.4|1300 Comuna de Vol;1312 Comuna de Vol;1324 Comuna de Vol
Trieste 13.77 45.65|1300 Comuna de Tri;1312 Comuna de Tri;1324 Comuna de Tri
Barcelona 2.17 41.39|1300 Coroa de Ara;1312 Coroa de Ara;1324 Coroa de Ara
Sevilha -5.98 37.39|1300 Coroa de Cas;1312 Coroa de Cas;1324 Coroa de Cas
Ronda -5.17 36.74|1300 Sultanato Mer;1312 Sultanato Mer;1324 Sultanato Mer
Vidin 22.87 43.99|1300 Império Búl;1312 Império Búl;1324 Império Búl
Belgrado_Kragujevac 20.92 44.01|1300 Império Sér;1312 Império Sér;1324 Império Sér
Vlorë 19.49 40.47|1300 Império Sér;1312 Império Sér;1324 Império Sér
Edirne 26.55 41.68|1300 Império Biz;1312 Império Biz;1324 Império Biz
Bucareste 26.1 44.43|1300 Principado da Val;1312 Principado da Val;1324 Principado da Val
Suceava 26.25 47.65|1300 Moldávia (mar;1312 Moldávia (mar;1324 Moldávia (mar
Kiev 30.52 50.45|1300 Principado de Kie;1312 Principado de Kie;1324 Principado de Kie
Chernihiv 31.29 51.5|1300 Chernigov;1312 Chernigov;1324 Chernigov
Briansk 34.36 53.24|1300 Principado de Bri;1312 Principado de Bri;1324 Principado de Bri
Moscou 37.62 55.75|1300 Grão-Principado de Mos;1312 Grão-Principado de Mos;1324 Grão-Principado de Mos
Sarai 47.0 47.2|1300 Horda de Ouro;1312 Horda de Ouro;1324 Horda de Ouro
Azov 39.42 47.11|1300 Horda de Ouro;1312 Horda de Ouro;1324 Horda de Ouro
Urgench 59.14 42.33|1300 Horda de Ouro;1312 Horda de Ouro;1324 Horda de Ouro
Ancara 32.86 39.93|1300 Sultanato de Ere;1312 Sultanato de Ere;1324 Sultanato de Ere
Sis_Kozan 35.81 37.45|1300 Reino Armênio;1312 Reino Armênio;1324 Reino Armênio
Kerman 57.08 30.28|1300 Yazd e;1312 Yazd e;1324 Yazd e
Gorgan 54.43 36.84|1300 Khorasan;1312 Khorasan;1324 Khorasan
Sonargaon_Daca 90.4 23.75|1300 Bengala ori;1312 Bengala ori;1324 Bengala ori
Pandua_Gaur 88.13 24.95|1300 Bengala oci;1312 Bengala oci;1324 Bengala oci
Kanchipuram 79.7 12.83|1300 Tondaim;1312 Tondaim;1324 Tondaim
Thatta 67.92 24.75|1300 Sind (din;1312 Sind (din;1324 Sind (din
Ayutthaya_Suphan 100.12 14.47|1300 Reino de Sup;1312 Reino de Sup;1324 Reino de Sup
Lopburi 100.65 14.8|1300 Reino de Lav;1312 Reino de Lav;1324 Reino de Lav
Pinya_Ava 96.0 21.75|1300 Reino de Pin;1312 Reino de Pin;1324 Reino de Pin
Monywa 95.14 22.11|1300 Reino de Sag;1312 Reino de Sag;1324 Reino de Sag
Xian 108.94 34.27|1300 Império Yuan;1312 Império Yuan;1324 Império Yuan
Lhasa 91.1 29.65|1300 Tibete (Sak;1312 Tibete (Sak;1324 Tibete (Sak
Kaesong 126.55 37.97|1300 Reino de Goryeo;1312 Reino de Goryeo;1324 Reino de Goryeo
Hamhung 127.54 39.92|1300 Império Yuan;1312 Império Yuan;1324 Império Yuan
Fez -5.0 34.03|1300 Sultanato Mer;1312 Sultanato Mer;1324 Sultanato Mer
Trípoli 13.18 32.85|1300 Trípoli (Banu Th;1312 Trípoli (Banu Th;1324 Trípoli (Banu Th
Dongola 30.48 19.17|1300 Makúria;1312 Makúria;1324 Makúria
Timbuctu -3.0 16.77|1300 Império do Mali;1312 Império do Mali;1324 Império do Mali
Tenochtitlan -99.13 19.43|1300 *;1312 *;1324 *
Kunming 102.71 25.04|1300 Império Yuan;1312 Império Yuan;1324 Império Yuan
Brest -4.49 48.39|1300 Brest (Ing;1312 Brest (Ing;1324 Brest (Ing
Besançon_Dole 5.49 47.1|1300 Artois e;1312 Artois e;1324 Artois e
Arnhem 5.91 51.98|1300 Ducado de Gueldres;1312 Ducado de Gueldres;1324 Ducado de Gueldres
Jülich 6.36 50.92|1300 Ducado de Jül;1312 Ducado de Jül;1324 Ducado de Jül
Brno 16.61 49.2|1300 Margraviato da Mor;1312 Margraviato da Mor;1324 Margraviato da Mor
Graz 15.44 47.07|1300 Terras dos Hab;1312 Terras dos Hab;1324 Terras dos Hab
Erfurt_Gota 10.71 50.95|1300 Turíngia e;1312 Turíngia e;1324 Turíngia e
Meissen 13.47 51.16|1300 Turíngia e;1312 Turíngia e;1324 Turíngia e
Malmö 13.0 55.6|1300 Castelos;1312 Castelos;1324 Castelos
Lochmaben -3.44 55.13|1300 Reino da Ing;1312 Reino da Ing;1324 Reino da Ing
Verona 11.0 45.44|1300 Senhorio de Ver;1312 Senhorio de Ver;1324 Senhorio de Ver
Belluno 12.21 46.14|1300 Terras dos Hab;1312 Terras dos Hab;1324 Terras dos Hab
Pisa 10.4 43.72|1300 República de Pisa;1312 República de Pisa;1324 República de Pisa
Siena 11.33 43.32|1300 República de Siena;1312 República de Siena;1324 República de Siena
Perugia 12.39 43.11|1300 Comuna de Per;1312 Comuna de Per;1324 Comuna de Per
Corte 9.15 42.31|1300 Córsega;1312 Córsega;1324 Córsega
Nice 7.27 43.7|1300 Condado da Prov;1312 Condado da Prov;1324 Condado da Prov
Varna 27.91 43.21|1300 Despotado da Dob;1312 Despotado da Dob;1324 Despotado da Dob
Sófia 23.32 42.7|1300 Czarado da Bul;1312 Czarado da Bul;1324 Czarado da Bul
Prilep 21.55 41.35|1300 Reino de Pri;1312 Reino de Pri;1324 Reino de Pri
Pristina 21.17 42.67|1300 Terras dos Bra;1312 Terras dos Bra;1324 Terras dos Bra
Kruševac 21.33 43.58|1300 Principado da Sérvia (Laz;1312 Principado da Sérvia (Laz;1324 Principado da Sérvia (Laz
Tessalônica 22.95 40.64|1300 Império Biz;1312 Império Biz;1324 Império Biz
Corfu 19.88 39.6|1300 Reino de Nápoles;1312 Reino de Nápoles;1324 Reino de Nápoles
Kütahya 29.98 39.42|1300 Beilhique de Ger;1312 Beilhique de Ger;1324 Beilhique de Ger
Kayseri 35.48 38.72|1300 Sultanato de Ere;1312 Sultanato de Ere;1324 Sultanato de Ere
Smolensk 32.05 54.78|1300 Principado de Smo;1312 Principado de Smo;1324 Principado de Smo
Nizhny_Novgorod 44.0 56.32|1300 Principado de Niz;1312 Principado de Niz;1324 Principado de Niz
Astracã_Sarai 47.0 47.2|1300 Horda;1312 Horda;1324 Horda
Herat 62.2 34.35|1300 Herat (din;1312 Herat (din;1324 Herat (din
Sabzevar 57.68 36.21|1300 Sarbad;1312 Sarbad;1324 Sarbad
Goa 73.9 15.4|1300 Sultanato Bah;1312 Sultanato Bah;1324 Sultanato Bah
Yoshino 135.86 34.36|1300 Corte do Sul;1312 Corte do Sul;1324 Corte do Sul
Hanói 105.85 21.03|1300 Đại Việt (dinastia Tr;1312 Đại Việt (dinastia Tr;1324 Đại Việt (dinastia Tr
Singapura 103.85 1.29|1300 Reino de Sin;1312 Reino de Sin;1324 Reino de Sin
Marraquexe -8.0 31.63|1300 Marraquexe (Abd;1312 Marraquexe (Abd;1324 Marraquexe (Abd
Rouen 1.1 49.44|1300 Reino da Fra;1312 Reino da Fra;1324 Reino da Fra
Orléans 1.9 47.9|1300 Reino da Fra;1312 Reino da Fra;1324 Reino da Fra
Haia 4.31 52.08|1300 Holanda, Zelândia e Hainaut (W;1312 Holanda, Zelândia e Hainaut (W;1324 Holanda, Zelândia e Hainaut (W
Harlech -4.11 52.86|1300 Reino da Ing;1312 Reino da Ing;1324 Reino da Ing
Caernarfon -4.27 53.14|1300 Reino da Ing;1312 Reino da Ing;1324 Reino da Ing
Wittenberg 12.65 51.87|1300 Eleitorado da Sax;1312 Eleitorado da Sax;1324 Eleitorado da Sax
Dresden 13.74 51.05|1300 Margraviato de Mei;1312 Margraviato de Mei;1324 Margraviato de Mei
Kaunas 23.9 54.9|1300 Grão-Ducado da Lit;1312 Grão-Ducado da Lit;1324 Grão-Ducado da Lit
Udine 13.24 46.06|1300 Patriarcado de Aqu;1312 Patriarcado de Aqu;1324 Patriarcado de Aqu
Salônica 22.95 40.63|1300 Império Oto;1312 Império Oto;1324 Império Oto
Alepo 37.16 36.2|1300 Síria (camp;1312 Síria (camp;1324 Síria (camp
Malaca 102.25 2.2|1300 Chefias mal;1312 Chefias mal;1324 Chefias mal
Sukhothai 99.8 17.0|1300 Reino de Suk;1312 Reino de Suk;1324 Reino de Suk
Texcoco -98.88 19.51|1300 Acolhuacan;1312 Acolhuacan;1324 Acolhuacan
Sassari 8.56 40.73|1300 Julgado;1312 Julgado;1324 Julgado
Alghero 8.32 40.56|1300 Coroa de Ara;1312 Coroa de Ara;1324 Coroa de Ara
Reims 4.03 49.25|1300 França (Hen;1312 França (Hen;1324 França (Hen
Le_Mans .2 48.0|1300 França (Hen;1312 França (Hen;1324 França (Hen
Amiens 2.3 49.89|1300 França (Hen;1312 França (Hen;1324 França (Hen
Ingolstadt 11.42 48.76|1300 Ducado da Baviera-Ing;1312 Ducado da Baviera-Ing;1324 Ducado da Baviera-Ing
Ravena 12.2 44.42|1300 Senhorio de Rav;1312 Senhorio de Rav;1324 Senhorio de Rav
Mistra 22.37 37.07|1300 Despotado da Mor;1312 Despotado da Mor;1324 Despotado da Mor
Krujë 19.79 41.51|1300 Império Oto;1312 Império Oto;1324 Império Oto
İzmir 27.14 38.42|1300 Beilhique de Ayd;1312 Beilhique de Ayd;1324 Beilhique de Ayd
Cazã 49.1 55.79|1300 Horda de;1312 Horda de;1324 Horda de
Baçorá 47.8 30.48|1300 Jalaíridas;1312 Jalaíridas;1324 Jalaíridas
Multan 71.45 30.2|1300 Sultanato de Délhi (din;1312 Sultanato de Délhi (din;1324 Sultanato de Délhi (din
Cuttack 85.88 20.46|1300 Reino dos Gan;1312 Reino dos Gan;1324 Reino dos Gan
Jaffna 80.02 9.67|1300 Reino de Jaf;1312 Reino de Jaf;1324 Reino de Jaf
Mayapan -89.46 20.63|1300 Liga de May;1312 Liga de May;1324 Liga de May
Cusco -71.97 -13.52|1300 Reino de Cus;1312 Reino de Cus;1324 Reino de Cus
Calcídia 23.6 38.46|1300 República de Ven;1312 República de Ven;1324 República de Ven
Mitilene 26.55 39.1|1300 Senhorio de Les;1312 Senhorio de Les;1324 Senhorio de Les
Trebizonda 39.72 41.0|1300 Império de Tre;1312 Império de Tre;1324 Império de Tre
Sinope 35.08 41.97|1300 Beilhique de Can;1312 Beilhique de Can;1324 Beilhique de Can
Alanya 32.0 36.55|1300 Beilhique de Ala;1312 Beilhique de Ala;1324 Beilhique de Ala
Jajce 17.27 44.34|1300 Reino da Bós;1312 Reino da Bós;1324 Reino da Bós
Caffa 35.38 45.03|1300 Gazária;1312 Gazária;1324 Gazária
Mangup 33.81 44.6|1300 Principado de The;1312 Principado de The;1324 Principado de The
Kilia 29.26 45.45|1300 Principado da Val;1312 Principado da Val;1324 Principado da Val
Yaroslavl 39.89 57.63|1300 Principado de Yar;1312 Principado de Yar;1324 Principado de Yar
Rostov 39.41 57.19|1300 Principado de Ros;1312 Principado de Ros;1324 Principado de Ros
Novgorod 31.27 58.52|1300 República de Nov;1312 República de Nov;1324 República de Nov
Chojnice 17.56 53.7|1300 Estado da Ord;1312 Estado da Ord;1324 Estado da Ord
Malbork 19.03 54.04|1300 Estado da Ord;1312 Estado da Ord;1324 Estado da Ord
Königsberg 20.51 54.71|1300 Estado da Ord;1312 Estado da Ord;1324 Estado da Ord
Celje 15.27 46.23|1300 Condado de Cil;1312 Condado de Cil;1324 Condado de Cil
Kiel 10.13 54.32|1300 Schleswig;1312 Schleswig;1324 Schleswig
Kirkwall -2.96 58.98|1300 Dinamarca;1312 Dinamarca;1324 Dinamarca
Bayonne -1.47 43.49|1300 Guiena;1312 Guiena;1324 Guiena
Auch .58 43.65|1300 Condado de Arm;1312 Condado de Arm;1324 Condado de Arm
Perpinhã 2.9 42.7|1300 Coroa de Ara;1312 Coroa de Ara;1324 Coroa de Ara
Tânger -5.81 35.77|1300 Sultanato Mer;1312 Sultanato Mer;1324 Sultanato Mer
Cesena 12.24 44.14|1300 Senhorio de Ces;1312 Senhorio de Ces;1324 Senhorio de Ces
Famagusta 33.94 35.12|1300 Famagusta;1312 Famagusta;1324 Famagusta
Tbilisi 44.8 41.72|1300 Reino da Geó;1312 Reino da Geó;1324 Reino da Geó
Junagadh 70.46 21.52|1300 Junagadh;1312 Junagadh;1324 Junagadh
Quy Nhơn 109.0 13.85|1300 Champa;1312 Champa;1324 Champa
Taizz 44.02 13.58|1300 Sultanato Ras;1312 Sultanato Ras;1324 Sultanato Ras
Tombuctu -3.0 16.77|1300 Tuaregues;1312 Tuaregues;1324 Tuaregues
Djenné -4.55 13.9|1300 Reino de Dje;1312 Reino de Dje;1324 Reino de Dje
Tlaxcala -98.24 19.32|1300 Tlax;1312 Tlax;1324 Tlax
Breslávia 17.03 51.11|1300 Reino da Boêmia;1312 Reino da Boêmia;1324 Reino da Boêmia
Nancy 6.18 48.69|1300 Ducado da Lorena;1312 Ducado da Lorena;1324 Ducado da Lorena
Toro -5.39 41.52|1300 Coroa de Castela;1312 Coroa de Castela;1324 Coroa de Castela
Nicósia 33.36 35.17|1300 *Reino de Chipre (Lusignan);1312 *Reino de Chipre (Lusignan);1324 *Reino de Chipre (Lusignan)
Vijaya 109.05 13.9|1300 Champa;1312 Champa;1324 Champa
Taraz 71.4 42.9|1300 Mogulistão;1312 Mogulistão;1324 Mogulistão
Oujda -1.9 34.68|1300 Sultanato Merínida;1312 Sultanato Merínida;1324 Sultanato Merínida
Zaqatala 46.65 41.62|1300 Reino da Geórgia;1312 Reino da Geórgia;1324 Reino da Geórgia
Cherdyn 56.48 60.4|1300 Grande Perm;1312 Grande Perm;1324 Grande Perm
Sudak 34.97 44.85|1300 Gazária (colônias genovesas);1312 Gazária (colônias genovesas);1324 Gazária (colônias genovesas)
Balaklava 33.6 44.52|1300 Gazária (colônias genovesas);1312 Gazária (colônias genovesas);1324 Gazária (colônias genovesas)
Kerch 36.47 45.35|1300 Gazária (colônias genovesas);1312 Gazária (colônias genovesas);1324 Gazária (colônias genovesas)
Merv 62.0 37.66|1300 Sultanato Tim;1312 Sultanato Tim;1324 Sultanato Tim
Veliky_Ustyug 46.3 60.76|1300 Ustyug (Dmitri Shemyaka);1312 Ustyug (Dmitri Shemyaka);1324 Ustyug (Dmitri Shemyaka)
Kandahar 65.71 31.61|1300 Sultanato Timúrida de Herat;1312 Sultanato Timúrida de Herat;1324 Sultanato Timúrida de Herat
Bukhara 64.42 39.77|1300 Samarcanda (timúrida Abdullah);1312 Samarcanda (timúrida Abdullah);1324 Samarcanda (timúrida Abdullah)
Tasquente 69.28 41.31|1300 Samarcanda (timúrida Abdullah);1312 Samarcanda (timúrida Abdullah);1324 Samarcanda (timúrida Abdullah)
Hami 93.51 42.83|1300 Mogulistão;1312 Mogulistão;1324 Mogulistão
Tashkent 69.25 41.3|1300 Samarcanda (timúrida Abdullah);1312 Samarcanda (timúrida Abdullah);1324 Samarcanda (timúrida Abdullah)
Bucara 64.42 39.77|1300 Samarcanda (timúrida Abdullah);1312 Samarcanda (timúrida Abdullah);1324 Samarcanda (timúrida Abdullah)
Yverdon 6.64 46.78|1300 Ducado de Saboia;1312 Ducado de Saboia;1324 Ducado de Saboia
Venlo 6.17 51.37|1300 Estado Borgonhês (Filipe, o Bom);1312 Estado Borgonhês (Filipe, o Bom);1324 Estado Borgonhês (Filipe, o Bom)
Bautzen 14.42 51.18|1300 Reino da Boêmia;1312 Reino da Boêmia;1324 Reino da Boêmia
Demak 110.64 -6.89|1300 Império Majapahit;1312 Império Majapahit;1324 Império Majapahit
Antuérpia 4.4 51.22|1300 Estado Borgonhês (Filipe, o Bom);1312 Estado Borgonhês (Filipe, o Bom);1324 Estado Borgonhês (Filipe, o Bom)
Cambrai 3.24 50.18|1300 Estado Borgonhês (Filipe, o Bom);1312 Estado Borgonhês (Filipe, o Bom);1324 Estado Borgonhês (Filipe, o Bom)
Breda_NL 4.78 51.59|1300 Estado Borgonhês (Filipe, o Bom);1312 Estado Borgonhês (Filipe, o Bom);1324 Estado Borgonhês (Filipe, o Bom)
Amsterdã 4.9 52.37|1300 Estado Borgonhês (Filipe, o Bom);1312 Estado Borgonhês (Filipe, o Bom);1324 Estado Borgonhês (Filipe, o Bom)
Semarang 110.42 -7.1|1300 Império Majapahit;1312 Império Majapahit;1324 Império Majapahit
Bergen_op_Zoom 4.29 51.49|1300 Estado Borgonhês (Filipe, o Bom);1312 Estado Borgonhês (Filipe, o Bom);1324 Estado Borgonhês (Filipe, o Bom)
Yogyakarta 110.36 -7.8|1300 Império Majapahit;1312 Império Majapahit;1324 Império Majapahit
Bois-le-Duc 5.3 51.69|1300 Estado Borgonhês (Filipe, o Bom);1312 Estado Borgonhês (Filipe, o Bom);1324 Estado Borgonhês (Filipe, o Bom)
Montmédy 5.37 49.52|1300 Estado Borgonhês (Filipe, o Bom);1312 Estado Borgonhês (Filipe, o Bom);1324 Estado Borgonhês (Filipe, o Bom)
Ypres 2.88 50.85|1300 Estado Borgonhês (Filipe, o Bom);1312 Estado Borgonhês (Filipe, o Bom);1324 Estado Borgonhês (Filipe, o Bom)
Odawara 139.15 35.26|1300 *Japão (xogunato Ashikaga);1312 *Japão (xogunato Ashikaga);1324 *Japão (xogunato Ashikaga)
Van 43.38 38.5|1300 Qara Qoyunlu (Ovelha Negra);1312 Qara Qoyunlu (Ovelha Negra);1324 Qara Qoyunlu (Ovelha Negra)
Mashhad 59.6 36.3|1300 Sultanato Tim;1312 Sultanato Tim;1324 Sultanato Tim
Erevan 44.51 40.18|1300 Qara Qoyunlu (Ovelha Negra);1312 Qara Qoyunlu (Ovelha Negra);1324 Qara Qoyunlu (Ovelha Negra)
Cabul 69.17 34.53|1300 Sultanato Timúrida de Herat;1312 Sultanato Timúrida de Herat;1324 Sultanato Timúrida de Herat
Balkh 66.9 36.76|1300 Sultanato Tim;1312 Sultanato Tim;1324 Sultanato Tim
Samarkand 66.96 39.65|1300 Samarcanda;1312 Samarcanda;1324 Samarcanda
Andijan 72.34 40.78|1300 Samarcanda (timúrida Abdullah);1312 Samarcanda (timúrida Abdullah);1324 Samarcanda (timúrida Abdullah)
Áden 45.03 12.79|1300 Sultanato Rassúlida do Iêmen;1312 Sultanato Rassúlida do Iêmen;1324 Sultanato Rassúlida do Iêmen
Zabid 43.32 14.2|1300 Sultanato Rassúlida do Iêmen;1312 Sultanato Rassúlida do Iêmen;1324 Sultanato Rassúlida do Iêmen
Aden 45.03 12.79|1300 Sultanato Rassúlida do Iêmen;1312 Sultanato Rassúlida do Iêmen;1324 Sultanato Rassúlida do Iêmen
Moca 43.25 13.32|1300 Sultanato Rassúlida do Iêmen;1312 Sultanato Rassúlida do Iêmen;1324 Sultanato Rassúlida do Iêmen
Kirkuk 44.39 35.47|1300 Qara Qoyunlu (Ovelha Negra);1312 Qara Qoyunlu (Ovelha Negra);1324 Qara Qoyunlu (Ovelha Negra)
Erivã 44.51 40.18|1300 Qara Qoyunlu (Ovelha Negra);1312 Qara Qoyunlu (Ovelha Negra);1324 Qara Qoyunlu (Ovelha Negra)
Kapan 46.41 39.2|1300 Qara Qoyunlu (Ovelha Negra);1312 Qara Qoyunlu (Ovelha Negra);1324 Qara Qoyunlu (Ovelha Negra)
Tóquio 139.69 35.69|1300 *Japão (xogunato Ashikaga);1312 *Japão (xogunato Ashikaga);1324 *Japão (xogunato Ashikaga)
Ardabil 48.29 38.25|1300 Qara Qoyunlu (Ovelha Negra);1312 Qara Qoyunlu (Ovelha Negra);1324 Qara Qoyunlu (Ovelha Negra)
Klaipėda 21.13 55.71|1300 Estado da Ordem Teutônica;1312 Estado da Ordem Teutônica;1324 Estado da Ordem Teutônica
Teerã 51.40 35.69|1300 Pérsia central (timúrida Muhammad);1312 Pérsia central (timúrida Muhammad);1324 Pérsia central (timúrida Muhammad)
Hetauda 85.03 27.43|1300 Chefias do Terai central (Nepal);1312 Chefias do Terai central (Nepal);1324 Chefias do Terai central (Nepal)
Saluzzo 7.49 44.65|1300 Marquesado de Sal;1312 Marquesado de Sal;1324 Marquesado de Sal
Shaki 47.17 41.2|1300 Shaki (senhores locais);1312 Shaki (senhores locais);1324 Shaki (senhores locais)
Kediri 112.01 -7.82|1300 Império Majapahit;1312 Império Majapahit;1324 Império Majapahit
Arzila -6.03 35.46|1300 Sultanato Merínida;1312 Sultanato Merínida;1324 Sultanato Merínida
Gifu 136.76 35.42|1300 *Japão (xogunato Ashikaga);1312 *Japão (xogunato Ashikaga);1324 *Japão (xogunato Ashikaga)
Bharatpur 77.49 27.22|1300 Sultanato de Délhi (dinastia Sayyid);1312 Sultanato de Délhi (dinastia Sayyid);1324 Sultanato de Délhi (dinastia Sayyid)
Delhi 77.21 28.65|1300 Sultanato de Délhi (dinastia Sayyid);1312 Sultanato de Délhi (dinastia Sayyid);1324 Sultanato de Délhi (dinastia Sayyid)
Agra 78.02 27.18|1300 Sultanato de Délhi (dinastia Sayyid);1312 Sultanato de Délhi (dinastia Sayyid);1324 Sultanato de Délhi (dinastia Sayyid)
Bareilly 79.42 28.36|1300 Sultanato de Délhi (dinastia Sayyid);1312 Sultanato de Délhi (dinastia Sayyid);1324 Sultanato de Délhi (dinastia Sayyid)
Rampur 79.03 28.81|1300 Sultanato de Délhi (dinastia Sayyid);1312 Sultanato de Délhi (dinastia Sayyid);1324 Sultanato de Délhi (dinastia Sayyid)
Patiala 76.39 30.34|1300 Punjab (Bahlul Lodi);1312 Punjab (Bahlul Lodi);1324 Punjab (Bahlul Lodi)
Surabaya 112.74 -7.26|1300 Império Majapahit;1312 Império Majapahit;1324 Império Majapahit
Pilsen 13.38 49.75|1300 Reino da Boêmia;1312 Reino da Boêmia;1324 Reino da Boêmia
Salé -6.8 34.04|1300 Sultanato Merínida;1312 Sultanato Merínida;1324 Sultanato Merínida
Tétouan -5.4 35.55|1300 Sultanato Merínida;1312 Sultanato Merínida;1324 Sultanato Merínida
Rabat -6.83 34.0|1300 Sultanato Merínida;1312 Sultanato Merínida;1324 Sultanato Merínida
Mehdia -6.65 34.26|1300 Sultanato Merínida;1312 Sultanato Merínida;1324 Sultanato Merínida
Malang 112.63 -7.98|1300 Império Majapahit;1312 Império Majapahit;1324 Império Majapahit
Surabaia 112.7 -7.3|1300 Império Majapahit;1312 Império Majapahit;1324 Império Majapahit
Kulmbach 11.45 50.11|1300 Margraviato de Brandemburgo-Kulm;1312 Margraviato de Brandemburgo-Kulm;1324 Margraviato de Brandemburgo-Kulm
Kyoto 135.77 35.01|1300 *Japão (xogunato Ashikaga);1312 *Japão (xogunato Ashikaga);1324 *Japão (xogunato Ashikaga)
Yamaguchi 131.47 34.18|1300 *Japão (xogunato Ashikaga);1312 *Japão (xogunato Ashikaga);1324 *Japão (xogunato Ashikaga)
Nagoya 136.9 35.18|1300 *Japão (xogunato Ashikaga);1312 *Japão (xogunato Ashikaga);1324 *Japão (xogunato Ashikaga)
Fukui 136.22 36.06|1300 *Japão (xogunato Ashikaga);1312 *Japão (xogunato Ashikaga);1324 *Japão (xogunato Ashikaga)
Shizuoka 138.38 34.98|1300 *Japão (xogunato Ashikaga);1312 *Japão (xogunato Ashikaga);1324 *Japão (xogunato Ashikaga)
Matsue 133.05 35.47|1300 *Japão (xogunato Ashikaga);1312 *Japão (xogunato Ashikaga);1324 *Japão (xogunato Ashikaga)
Moers 6.63 51.45|1300 Condado de Moers;1312 Condado de Moers;1324 Condado de Moers
Bayreuth 11.58 49.95|1300 Margraviato de Brandemburgo-Kulmbach;1312 Margraviato de Brandemburgo-Kulmbach;1324 Margraviato de Brandemburgo-Kulmbach
Elbląg 19.4 54.15|1300 Estado da Ordem Teutônica;1312 Estado da Ordem Teutônica;1324 Estado da Ordem Teutônica
Tobolsk 68.25 58.2|1300 Canato de Tiumen (Abu'l-Khayr);1312 Canato de Tiumen (Abu'l-Khayr);1324 Canato de Tiumen (Abu'l-Khayr)
Kagoshima 130.56 31.6|1300 *Japão (xogunato Ashikaga);1312 *Japão (xogunato Ashikaga);1324 *Japão (xogunato Ashikaga)
Emden 7.21 53.37|1300 Frísia Oriental (casa Cirksena);1312 Frísia Oriental (casa Cirksena);1324 Frísia Oriental (casa Cirksena)
Inverness -4.25 57.47|1300 Senhorio das Ilhas (MacDonald);1312 Senhorio das Ilhas (MacDonald);1324 Senhorio das Ilhas (MacDonald)
Nha_Trang 109.17 12.25|1300 Champa;1312 Champa;1324 Champa
Chittagong 91.83 22.35|1300 Sultanato de Bengala (dinastia Ilyas Sha;1312 Sultanato de Bengala (dinastia Ilyas Sha;1324 Sultanato de Bengala (dinastia Ilyas Sha
Podgorica 19.26 42.44|1300 Despotado da Sérvia;1312 Despotado da Sérvia;1324 Despotado da Sérvia
Vyborg 28.73 60.71|1300 Reino da Suécia (Carlos Knutsson);1312 Reino da Suécia (Carlos Knutsson);1324 Reino da Suécia (Carlos Knutsson)
Turku 22.27 60.45|1300 Reino da Suécia (Carlos Knutsson);1312 Reino da Suécia (Carlos Knutsson);1324 Reino da Suécia (Carlos Knutsson)
Helsinque 24.94 60.17|1300 Reino da Suécia (Carlos Knutsson);1312 Reino da Suécia (Carlos Knutsson);1324 Reino da Suécia (Carlos Knutsson)
Savonlinna 28.88 61.87|1300 Reino da Suécia (Carlos Knutsson);1312 Reino da Suécia (Carlos Knutsson);1324 Reino da Suécia (Carlos Knutsson)
Kragujevac 20.92 44.02|1300 Despotado da Sérvia;1312 Despotado da Sérvia;1324 Despotado da Sérvia
Petropavl 69.15 54.0|1300 Canato Uzbeque (Abu'l-Khayr);1312 Canato Uzbeque (Abu'l-Khayr);1324 Canato Uzbeque (Abu'l-Khayr)
Aktobe 57.2 50.28|1300 Canato Uzbeque (Abu'l-Khayr);1312 Canato Uzbeque (Abu'l-Khayr);1324 Canato Uzbeque (Abu'l-Khayr)
Kyzylorda 65.5 44.85|1300 Canato Uzbeque (Abu'l-Khayr);1312 Canato Uzbeque (Abu'l-Khayr);1324 Canato Uzbeque (Abu'l-Khayr)
Baikonur 63.38 45.98|1300 Canato Uzbeque (Abu'l-Khayr);1312 Canato Uzbeque (Abu'l-Khayr);1324 Canato Uzbeque (Abu'l-Khayr)
Istambul 28.98 41.01|1300 Império Bizantino;1312 Império Bizantino;1324 Império Bizantino
Kutaisi 42.7 42.25|1300 Reino da Geórgia;1312 Reino da Geórgia;1324 Reino da Geórgia
Jolo 121.0 6.05|1300 *Reinos e sultanatos locais;1312 *Reinos e sultanatos locais;1324 *Reinos e sultanatos locais
Tver 35.9 56.86|1300 Grão-Principado de Tve;1312 Grão-Principado de Tve;1324 Grão-Principado de Tve
Vyatka 49.66 58.6|1300 Terra de Vya;1312 Terra de Vya;1324 Terra de Vya
Pskov 28.33 57.82|1300 República de Psk;1312 República de Psk;1324 República de Psk
Riazã 39.72 54.62|1300 Grão-Principado de Ria;1312 Grão-Principado de Ria;1324 Grão-Principado de Ria
Akkerman 30.35 46.2|1300 Principado da Mol;1312 Principado da Mol;1324 Principado da Mol
Lienz 12.77 46.83|1300 Condado de Gor;1312 Condado de Gor;1324 Condado de Gor
Buda 19.04 47.5|1300 Reino da Hun;1312 Reino da Hun;1324 Reino da Hun
Stuttgart 9.18 48.78|1300 Condado de Wür;1312 Condado de Wür;1324 Condado de Wür
Islay -6.2 55.75|1300 Senhorio das;1312 Senhorio das;1324 Senhorio das
Besançon 6.2 47.0|1300 Estado Bor;1312 Estado Bor;1324 Estado Bor
Aix 5.45 43.53|1300 Condado da Pro;1312 Condado da Pro;1324 Condado da Pro
Burgos -3.7 42.34|1300 Coroa de Cas;1312 Coroa de Cas;1324 Coroa de Cas
Saragoça -0.88 41.65|1300 Coroa de Ara;1312 Coroa de Ara;1324 Coroa de Ara
Granada -3.6 37.18|1300 Emirado de Gra;1312 Emirado de Gra;1324 Emirado de Gra
Málaga -4.42 36.72|1300 Emirado de Gra;1312 Emirado de Gra;1324 Emirado de Gra
Las Palmas -15.45 28.1|1300 Canárias (gua;1312 Canárias (gua;1324 Canárias (gua
Tenerife -16.55 28.35|1300 Canárias (gua;1312 Canárias (gua;1324 Canárias (gua
Cremona 10.02 45.13|1300 Ducado de Milão (Sfo;1312 Ducado de Milão (Sfo;1324 Ducado de Milão (Sfo
Rovigo 11.79 45.07|1300 Ducado de;1312 Ducado de;1324 Ducado de
Rimini 12.57 44.06|1300 Senhorio de Rim;1312 Senhorio de Rim;1324 Senhorio de Rim
Otranto 18.49 40.15|1300 Reino de Náp;1312 Reino de Náp;1324 Reino de Náp
Lepanto 21.83 38.39|1300 República de Ven;1312 República de Ven;1324 República de Ven
Modon 21.7 36.85|1300 República de Ven;1312 República de Ven;1324 República de Ven
Cefalônia 20.55 38.2|1300 Condado Pal;1312 Condado Pal;1324 Condado Pal
Shkodër 19.51 42.07|1300 República de Ven;1312 República de Ven;1324 República de Ven
Cetinje 18.92 42.39|1300 Principado da Zet;1312 Principado da Zet;1324 Principado da Zet
Damasco 36.29 33.51|1300 Sultanato Mam;1312 Sultanato Mam;1324 Sultanato Mam
Kashgar 75.99 39.47|1300 Mogul;1312 Mogul;1324 Mogul
Jaunpur 82.68 25.75|1300 Sultanato de Jau;1312 Sultanato de Jau;1324 Sultanato de Jau
Bidar 77.52 17.91|1300 Sultanato Bah;1312 Sultanato Bah;1324 Sultanato Bah
Champaner 73.53 22.48|1300 Reino de Cham;1312 Reino de Cham;1324 Reino de Cham
Catmandu 85.32 27.71|1300 Reino Mal;1312 Reino Mal;1324 Reino Mal
Songhai 0.04 16.27|1300 Império Son;1312 Império Son;1324 Império Son
Tenochtitlán -99.13 19.43|1300 Império Ast;1312 Império Ast;1324 Império Ast
Bishkek 74.6 42.87|1300 Mogulistão;1312 Mogulistão;1324 Mogulistão
Yining 81.3 43.9|1300 Mogulistão;1312 Mogulistão;1324 Mogulistão
Derbent 48.29 42.06|1300 Xirvan;1312 Xirvan;1324 Xirvan
Leeuwarden 5.8 53.2|1300 Frísia (com;1312 Frísia (com;1324 Frísia (com
Cetinje 18.92 42.39|1300 Principado da Zeta;1312 Principado da Zeta;1324 Principado da Zeta
Samarinda 117.1 -0.5|1300 Reino de Kutai;1312 Reino de Kutai;1324 Reino de Kutai
Vladikavkaz 44.68 43.02|1300 Ossétia;1312 Ossétia;1324 Ossétia
Makhachkala 47.4 42.98|1300 Chechênia e Dag;1312 Chechênia e Dag;1324 Chechênia e Dag
Chania 24.02 35.5|1300 República de Veneza;1312 República de Veneza;1324 República de Veneza
Heraklion 25.14 35.33|1300 República de Veneza;1312 República de Veneza;1324 República de Veneza
Marib 45.32 15.46|1300 Tribos árabes;1312 Tribos árabes;1324 Tribos árabes
Voznesensk 31.33 47.57|1300 Campos Selvagens;1312 Campos Selvagens;1324 Campos Selvagens
Artvin 41.82 41.18|1300 Atabegado de Samtskhe;1312 Atabegado de Samtskhe;1324 Atabegado de Samtskhe
Batumi 41.68 41.62|1300 Principado da Gúria;1312 Principado da Gúria;1324 Principado da Gúria
Perm 56.25 58.0|1300 Bashkíria;1312 Bashkíria;1324 Bashkíria
Taghaza -5.0 23.6|1300 Tribos mouras;1312 Tribos mouras;1324 Tribos mouras
Finale 8.34 44.17|1300 Marquesado de Finale;1312 Marquesado de Finale;1324 Marquesado de Finale
Stavropol 42.0 45.05|1300 Grande Horda;1312 Grande Horda;1324 Grande Horda
Bela 66.3 26.23|1300 Chefias brahuis;1312 Chefias brahuis;1324 Chefias brahuis
Messina 15.55 38.19|1300 Coroa de Ara;1312 Coroa de Ara;1324 Coroa de Ara
Trapani 12.55 38.0|1300 Coroa de Ara;1312 Coroa de Ara;1324 Coroa de Ara
Bakhchisarai 33.86 44.75|1300 Canato da Cri;1312 Canato da Cri;1324 Canato da Cri
Budva 18.86 42.3|1300 República de Ven;1312 República de Ven;1324 República de Ven
Pau -0.37 43.3|1300 Béarn;1312 Béarn;1324 Béarn
Saint-Jean-Pied-de-Port -1.24 43.16|1300 Reino de Navarra;1312 Reino de Navarra;1324 Reino de Navarra
Brindisi 17.94 40.63|1300 Reino de Nápoles (dinastia de Aragão);1312 Reino de Nápoles (dinastia de Aragão);1324 Reino de Nápoles (dinastia de Aragão)
Patna 85.14 25.59|1300 Sultanato de Jaunpur (Sharqi);1312 Sultanato de Jaunpur (Sharqi);1324 Sultanato de Jaunpur (Sharqi)
Guwahati 91.74 26.14|1300 Reino de Kamata (Khen);1312 Reino de Kamata (Khen);1324 Reino de Kamata (Khen)
Kharkiv 36.23 49.99|1300 Grão-Ducado da Lituânia;1312 Grão-Ducado da Lituânia;1324 Grão-Ducado da Lituânia
Mortara 8.74 45.25|1300 Ducado de Milão (Sforza);1312 Ducado de Milão (Sforza);1324 Ducado de Milão (Sforza)
Alessandria 8.61 44.91|1300 Ducado de Milão (Sforza);1312 Ducado de Milão (Sforza);1324 Ducado de Milão (Sforza)
Novara 8.62 45.45|1300 Ducado de Milão (Sforza);1312 Ducado de Milão (Sforza);1324 Ducado de Milão (Sforza)
Vigevano 8.86 45.32|1300 Ducado de Milão (Sforza);1312 Ducado de Milão (Sforza);1324 Ducado de Milão (Sforza)
Cooch_Behar 89.45 26.32|1300 Reino de Kamata (Khen);1312 Reino de Kamata (Khen);1324 Reino de Kamata (Khen)
Sondrio 9.87 46.17|1300 Ducado de Milão (Sforza);1312 Ducado de Milão (Sforza);1324 Ducado de Milão (Sforza)
Hyderabad 78.47 17.38|1300 Sultanato Bahmânida;1312 Sultanato Bahmânida;1324 Sultanato Bahmânida
Hyderabad_Decão 78.47 17.38|1300 Sultanato Bahmânida;1312 Sultanato Bahmânida;1324 Sultanato Bahmânida
Bari 16.87 41.1|1300 Reino de Nápoles (dinastia de Aragão);1312 Reino de Nápoles (dinastia de Aragão);1324 Reino de Nápoles (dinastia de Aragão)
La_Valletta 14.43 35.89|1300 Coroa de Aragão;1312 Coroa de Aragão;1324 Coroa de Aragão
Weimar 11.33 50.98|1300 Landgraviato da Turíngia (Guilherme III);1312 Landgraviato da Turíngia (Guilherme III);1324 Landgraviato da Turíngia (Guilherme III)
Dhaka 90.41 23.81|1300 Sultanato de Bengala (dinastia Ilyas Sha;1312 Sultanato de Bengala (dinastia Ilyas Sha;1324 Sultanato de Bengala (dinastia Ilyas Sha
Dhaka_Gaur 88.14 25.0|1300 Sultanato de Bengala (dinastia Ilyas Sha;1312 Sultanato de Bengala (dinastia Ilyas Sha;1324 Sultanato de Bengala (dinastia Ilyas Sha
Daca 90.41 23.81|1300 Sultanato de Bengala (dinastia Ilyas Sha;1312 Sultanato de Bengala (dinastia Ilyas Sha;1324 Sultanato de Bengala (dinastia Ilyas Sha
Hooghly 88.39 22.9|1300 Sultanato de Bengala (dinastia Ilyas Sha;1312 Sultanato de Bengala (dinastia Ilyas Sha;1324 Sultanato de Bengala (dinastia Ilyas Sha
Prome 95.22 18.82|1300 Reino de Ava;1312 Reino de Ava;1324 Reino de Ava
Murshidabad 88.27 24.18|1300 Sultanato de Bengala (dinastia Ilyas Sha;1312 Sultanato de Bengala (dinastia Ilyas Sha;1324 Sultanato de Bengala (dinastia Ilyas Sha
Midnapore 87.32 22.42|1300 Sultanato de Bengala (dinastia Ilyas Sha;1312 Sultanato de Bengala (dinastia Ilyas Sha;1324 Sultanato de Bengala (dinastia Ilyas Sha
Altenburg 12.43 50.99|1300 Landgraviato da Turíngia (Guilherme III);1312 Landgraviato da Turíngia (Guilherme III);1324 Landgraviato da Turíngia (Guilherme III)
Gota 10.7 50.95|1300 Landgraviato da Turíngia (Guilherme III);1312 Landgraviato da Turíngia (Guilherme III);1324 Landgraviato da Turíngia (Guilherme III)
Farrukhabad 79.58 27.40|1300 Sultanato de Jaunpur (Sharqi);1312 Sultanato de Jaunpur (Sharqi);1324 Sultanato de Jaunpur (Sharqi)
Lucknow 80.95 26.85|1300 Sultanato de Jaunpur (Sharqi);1312 Sultanato de Jaunpur (Sharqi);1324 Sultanato de Jaunpur (Sharqi)
Benares 82.97 25.32|1300 Sultanato de Jaunpur (Sharqi);1312 Sultanato de Jaunpur (Sharqi);1324 Sultanato de Jaunpur (Sharqi)
Varanasi 83.0 25.32|1300 Sultanato de Jaunpur (Sharqi);1312 Sultanato de Jaunpur (Sharqi);1324 Sultanato de Jaunpur (Sharqi)
Dorogobuzh 33.3 54.91|1300 Grão-Ducado da Lituânia;1312 Grão-Ducado da Lituânia;1324 Grão-Ducado da Lituânia
Starodub 32.77 52.59|1300 Grão-Ducado da Lituânia;1312 Grão-Ducado da Lituânia;1324 Grão-Ducado da Lituânia
Baturyn 32.88 51.34|1300 Grão-Ducado da Lituânia;1312 Grão-Ducado da Lituânia;1324 Grão-Ducado da Lituânia
Hlukhiv 33.91 51.68|1300 Grão-Ducado da Lituânia;1312 Grão-Ducado da Lituânia;1324 Grão-Ducado da Lituânia
São_Petersburgo 30.35 59.93|1300 República de Novgorod;1312 República de Novgorod;1324 República de Novgorod
Merano 11.16 46.67|1300 Tirol e Áustria Anterior (Sigismundo);1312 Tirol e Áustria Anterior (Sigismundo);1324 Tirol e Áustria Anterior (Sigismundo)
Ahmadnagar 74.74 19.1|1300 Sultanato Bahmânida;1312 Sultanato Bahmânida;1324 Sultanato Bahmânida
Kuwait 47.98 29.37|1300 Costa do Cuaite (tribos árabes);1312 Costa do Cuaite (tribos árabes);1324 Costa do Cuaite (tribos árabes)
Port_of_Spain -61.51 10.65|1300 Povos indígenas;1312 Povos indígenas;1324 Povos indígenas
Cirebon 108.56 -6.71|1300 Reino da Sunda (Pajajaran);1312 Reino da Sunda (Pajajaran);1324 Reino da Sunda (Pajajaran)
Port-de-Paix -72.83 19.92|1300 Hispaniola (cacicados taínos);1312 Hispaniola (cacicados taínos);1324 Hispaniola (cacicados taínos)
Cap-Haïtien -72.2 19.76|1300 Hispaniola (cacicados taínos);1312 Hispaniola (cacicados taínos);1324 Hispaniola (cacicados taínos)
Porto_Príncipe -72.34 18.54|1300 Hispaniola (cacicados taínos);1312 Hispaniola (cacicados taínos);1324 Hispaniola (cacicados taínos)
Pune 73.86 18.52|1300 Sultanato Bahmânida;1312 Sultanato Bahmânida;1324 Sultanato Bahmânida
Nashik 73.79 20.0|1300 Sultanato Bahmânida;1312 Sultanato Bahmânida;1324 Sultanato Bahmânida
Raigad 73.44 18.23|1300 Sultanato Bahmânida;1312 Sultanato Bahmânida;1324 Sultanato Bahmânida
Porto_Longone 10.4 42.77|1300 Coroa de Aragão;1312 Coroa de Aragão;1324 Coroa de Aragão
Golmud 94.9 36.4|1300 Kokonor (tibetanos e mongóis locais);1312 Kokonor (tibetanos e mongóis locais);1324 Kokonor (tibetanos e mongóis locais)
Lefkada 20.7 38.75|1300 Condado Palatino de Cefalônia e Zacinto ;1312 Condado Palatino de Cefalônia e Zacinto ;1324 Condado Palatino de Cefalônia e Zacinto 
Urga 106.9 47.92|1300 Yuan do Norte (mongóis do norte);1312 Yuan do Norte (mongóis do norte);1324 Yuan do Norte (mongóis do norte)
Madri -3.7 40.42|1300 Coroa de Castela;1312 Coroa de Castela;1324 Coroa de Castela
Lêucade 20.7 38.83|1300 Condado Palatino de Cefalônia e Zacinto ;1312 Condado Palatino de Cefalônia e Zacinto ;1324 Condado Palatino de Cefalônia e Zacinto 
Mahón 4.26 39.88|1300 Coroa de Aragão;1312 Coroa de Aragão;1324 Coroa de Aragão
Orbetello 11.21 42.46|1300 Coroa de Aragão;1312 Coroa de Aragão;1324 Coroa de Aragão
Imotski 17.21 43.45|1300 Reino da Hungria;1312 Reino da Hungria;1324 Reino da Hungria
San_Sebastián -1.98 43.32|1300 Coroa de Castela;1312 Coroa de Castela;1324 Coroa de Castela
Sambalpur 83.97 21.47|1300 Reino de Patna (chauhans);1312 Reino de Patna (chauhans);1324 Reino de Patna (chauhans)
Balangir 83.49 20.72|1300 Reino de Patna (chauhans);1312 Reino de Patna (chauhans);1324 Reino de Patna (chauhans)
Nsawam -0.35 5.81|1300 Acãs de Akwamu (chefias);1312 Acãs de Akwamu (chefias);1324 Acãs de Akwamu (chefias)
Nagpur 79.09 21.15|1300 Chefias gonds de Deogarh;1312 Chefias gonds de Deogarh;1324 Chefias gonds de Deogarh
Katmandu 85.32 27.71|1300 Reino Malla (Yaksha Malla);1312 Reino Malla (Yaksha Malla);1324 Reino Malla (Yaksha Malla)
Kherson 32.61 46.64|1300 Campos Selvagens (estepe);1312 Campos Selvagens (estepe);1324 Campos Selvagens (estepe)
Santo_Domingo -69.9 18.48|1300 Hispaniola (cacicados taínos);1312 Hispaniola (cacicados taínos);1324 Hispaniola (cacicados taínos)
Varsóvia 21.01 52.23|1300 Ducado da Mas;1312 Ducado da Mas;1324 Ducado da Mas
Durazzo 19.46 41.33|1300 República de Ven;1312 República de Ven;1324 República de Ven
Faenza 11.88 44.29|1300 Faenza;1312 Faenza;1324 Faenza
Módena 10.93 44.65|1300 Ducado de;1312 Ducado de;1324 Ducado de
Pamplona -1.64 42.81|1300 Reino de Nav;1312 Reino de Nav;1324 Reino de Nav
Tournai 3.39 50.61|1300 Reino da França;1312 Reino da França;1324 Reino da França
Groninga 6.57 53.22|1300 Groninga e;1312 Groninga e;1324 Groninga e
Utrecht 5.12 52.09|1300 Principado-Bispado de Utr;1312 Principado-Bispado de Utr;1324 Principado-Bispado de Utr
Basileia 7.59 47.55|1300 Cidade Livre;1312 Cidade Livre;1324 Cidade Livre
Lugano 8.95 46.01|1300 Ducado de Milão;1312 Ducado de Milão;1324 Ducado de Milão
Kufstein 12.17 47.58|1300 Ducado da Baviera-Lan;1312 Ducado da Baviera-Lan;1324 Ducado da Baviera-Lan
Cleves 6.14 51.79|1300 Ducado de Cle;1312 Ducado de Cle;1324 Ducado de Cle
Düsseldorf 6.78 51.23|1300 Ducados de Jülich e;1312 Ducados de Jülich e;1324 Ducados de Jülich e
Marrakech -7.99 31.63|1300 Emirado de Mar;1312 Emirado de Mar;1324 Emirado de Mar
Orã -0.64 35.7|1300 Reino Zia;1312 Reino Zia;1324 Reino Zia
Constantina 6.61 36.36|1300 Reino Haf;1312 Reino Haf;1324 Reino Haf
Meca 39.83 21.42|1300 Xerifado de Meca (vas;1312 Xerifado de Meca (vas;1324 Xerifado de Meca (vas
Maraş 36.93 37.58|1300 Beilhique de Dul;1312 Beilhique de Dul;1324 Beilhique de Dul
Adana 35.32 37.0|1300 Beilhique de Ram;1312 Beilhique de Ram;1324 Beilhique de Ram
Diyarbakır 40.24 37.91|1300 Confederação Aq;1312 Confederação Aq;1324 Confederação Aq
Sari 53.06 36.57|1300 Principados do Cás;1312 Principados do Cás;1324 Principados do Cás
Turfan 89.18 42.95|1300 Mogulistão;1312 Mogulistão;1324 Mogulistão
Astracã 48.03 46.35|1300 Grande Horda;1312 Grande Horda;1324 Grande Horda
Gwalior 78.18 26.22|1300 Reino de Gwa;1312 Reino de Gwa;1324 Reino de Gwa
Chanderi 78.14 24.71|1300 Sultanato de Mal;1312 Sultanato de Mal;1324 Sultanato de Mal
Mandu 75.4 22.36|1300 Sultanato de Mal;1312 Sultanato de Mal;1324 Sultanato de Mal
Golconda 78.4 17.38|1300 Sultanato Bah;1312 Sultanato Bah;1324 Sultanato Bah
Sadiya 95.67 27.83|1300 Reino Chu;1312 Reino Chu;1324 Reino Chu
Kalutara 79.96 6.58|1300 Reino de Kotte;1312 Reino de Kotte;1324 Reino de Kotte
Ratnapura 80.4 6.68|1300 Reino de Kotte;1312 Reino de Kotte;1324 Reino de Kotte
Toungoo 96.43 18.94|1300 Reino de Ava;1312 Reino de Ava;1324 Reino de Ava
Pegu 96.48 17.34|1300 Reino de Han;1312 Reino de Han;1324 Reino de Han
Johor Bahru 103.74 1.5|1300 Sultanato de Mal;1312 Sultanato de Mal;1324 Sultanato de Mal
Pasai 97.15 5.1|1300 Reinos do nor;1312 Reinos do nor;1324 Reinos do nor
Muscat 58.55 23.55|1300 Reino de Orm;1312 Reino de Orm;1324 Reino de Orm
Manama 50.55 26.15|1300 Bahrein (Sul;1312 Bahrein (Sul;1324 Bahrein (Sul
Saná 44.2 15.35|1300 Imamato;1312 Imamato;1324 Imamato
Soba 32.68 15.52|1300 Reino de Aló;1312 Reino de Aló;1324 Reino de Aló
Tzintzuntzan -101.58 19.63|1300 Reino Pur;1312 Reino Pur;1324 Reino Pur
Mérida (T'hó) -89.62 20.97|1300 Chakán;1312 Chakán;1324 Chakán
Chichén -88.57 20.68|1300 Cupul;1312 Cupul;1324 Cupul
Chetumal -88.3 18.5|1300 Chetumal;1312 Chetumal;1324 Chetumal
Quito -78.51 -0.22|1300 Império Inca;1312 Império Inca;1324 Império Inca
Lima -77.03 -12.05|1300 Império Inca;1312 Império Inca;1324 Império Inca
Camerino 13.07 43.14|1300 Senhorio de Camerino;1312 Senhorio de Camerino;1324 Senhorio de Camerino
Raigama 80.1 6.7|1300 Reino de Kotte;1312 Reino de Kotte;1324 Reino de Kotte
Cidade_do_México -99.13 19.43|1300 Império Asteca;1312 Império Asteca;1324 Império Asteca
Guatemala -90.73 14.56|1300 América Central (estados maias e outros ;1312 América Central (estados maias e outros ;1324 América Central (estados maias e outros 
Santa_Marta -74.2 11.23|1300 Kogui/Kaggabba;1312 Kogui/Kaggabba;1324 Kogui/Kaggabba
Panamá -79.52 8.98|1300 Povos indígenas;1312 Povos indígenas;1324 Povos indígenas
Taungu 96.43 18.94|1300 Reino de Ava;1312 Reino de Ava;1324 Reino de Ava
Agadir -9.55 30.42|1300 Chefias do Sus;1312 Chefias do Sus;1324 Chefias do Sus
Sana 44.21 15.35|1300 Imamato zaidita do Iêmen;1312 Imamato zaidita do Iêmen;1324 Imamato zaidita do Iêmen
Providência -81.37 13.35|1300 Muíscas e outros povos indígenas;1312 Muíscas e outros povos indígenas;1324 Muíscas e outros povos indígenas
Siak 102.05 0.8|1300 Sultanato de Malaca;1312 Sultanato de Malaca;1324 Sultanato de Malaca
Orenburg 55.1 51.77|1300 Grande Horda Nogai;1312 Grande Horda Nogai;1324 Grande Horda Nogai
Kuala_Selangor 101.28 3.33|1300 Sultanato de Malaca;1312 Sultanato de Malaca;1324 Sultanato de Malaca
Roatán -86.53 16.33|1300 América Central (estados maias e outros ;1312 América Central (estados maias e outros ;1324 América Central (estados maias e outros 
Bejaia 5.07 36.75|1300 Reino Haféssida de Túnis;1312 Reino Haféssida de Túnis;1324 Reino Haféssida de Túnis
Galle 80.22 6.06|1300 Reino de Kotte;1312 Reino de Kotte;1324 Reino de Kotte
Hyderabad-Sind 68.37 25.39|1300 Sind (dinastia Samma);1312 Sind (dinastia Samma);1324 Sind (dinastia Samma)
Ormuz 56.46 27.09|1300 Reino de Ormuz;1312 Reino de Ormuz;1324 Reino de Ormuz
Mossuril 40.6 -14.95|1300 Povos bantos;1312 Povos bantos;1324 Povos bantos
Marraquexe_45 -7.99 31.63|1300 Emirado de Marraquexe (Hintata);1312 Emirado de Marraquexe (Hintata);1324 Emirado de Marraquexe (Hintata)
Sulzbach 11.75 49.5|1300 Ducado da Baviera-Landshut;1312 Ducado da Baviera-Landshut;1324 Ducado da Baviera-Landshut
Elista 44.27 46.31|1300 Grande Horda;1312 Grande Horda;1324 Grande Horda
Mascate 58.55 23.6|1300 Reino de Ormuz;1312 Reino de Ormuz;1324 Reino de Ormuz
Kingston_Jamaica -76.8 18.02|1300 Jamaica (taínos);1312 Jamaica (taínos);1324 Jamaica (taínos)
Skradin 15.93 43.82|1300 Reino da Hungria;1312 Reino da Hungria;1324 Reino da Hungria
Neuburg 11.18 48.73|1300 Ducado da Baviera-Landshut;1312 Ducado da Baviera-Landshut;1324 Ducado da Baviera-Landshut
Cochim 76.26 9.95|1300 Reino de Cochim;1312 Reino de Cochim;1324 Reino de Cochim
Quilon 76.6 8.9|1300 Principados do centro do Kerala (Kayamku;1312 Principados do centro do Kerala (Kayamku;1324 Principados do centro do Kerala (Kayamku
Pungo_Andongo 15.58 -9.67|1300 Povos bantos;1312 Povos bantos;1324 Povos bantos
São_Tomé_de_Meliapor 80.25 13.02|1300 Império de Vijayanagara;1312 Império de Vijayanagara;1324 Império de Vijayanagara
Nojpetén -89.89 16.93|1300 América Central (estados maias e outros ;1312 América Central (estados maias e outros ;1324 América Central (estados maias e outros 
Machilipatnam 81.14 16.19|1300 Reino de Orissa (Gajapati);1312 Reino de Orissa (Gajapati);1324 Reino de Orissa (Gajapati)
Rasht 49.58 37.28|1300 Principados do Cáspio (Gilan e Mazandara;1312 Principados do Cáspio (Gilan e Mazandara;1324 Principados do Cáspio (Gilan e Mazandara
Ouidah 2.09 6.4|1300 Chefias huedás (Savi);1312 Chefias huedás (Savi);1324 Chefias huedás (Savi)
Tiberíades 35.53 32.79|1300 Sultanato Mameluco;1312 Sultanato Mameluco;1324 Sultanato Mameluco
Acre 35.08 32.93|1300 Sultanato Mameluco;1312 Sultanato Mameluco;1324 Sultanato Mameluco
Haifa 34.99 32.82|1300 Sultanato Mameluco;1312 Sultanato Mameluco;1324 Sultanato Mameluco
Girga 31.89 26.34|1300 Sultanato Mameluco;1312 Sultanato Mameluco;1324 Sultanato Mameluco
Mulhouse 7.34 47.75|1300 Cidade Livre Imperial de Mulhouse;1312 Cidade Livre Imperial de Mulhouse;1324 Cidade Livre Imperial de Mulhouse
El_Jadida -8.5 33.25|1300 Emirado de Marraquexe (Hintata);1312 Emirado de Marraquexe (Hintata);1324 Emirado de Marraquexe (Hintata)
Sennar 33.57 13.55|1300 Reino de Alódia (Soba);1312 Reino de Alódia (Soba);1324 Reino de Alódia (Soba)
El_Obeid 30.22 13.18|1300 Reino de Alódia (Soba);1312 Reino de Alódia (Soba);1324 Reino de Alódia (Soba)
Bratislava 17.11 48.15|1300 Reino da Hun;1312 Reino da Hun;1324 Reino da Hun
Zagreb 15.98 45.81|1300 Reino da Hun;1312 Reino da Hun;1324 Reino da Hun
Bender 29.48 46.83|1300 Principado da Mol;1312 Principado da Mol;1324 Principado da Mol
Náuplia 22.8 37.57|1300 República de Ven;1312 República de Ven;1324 República de Ven
Naxos 25.45 37.07|1300 Ducado de Naxos;1312 Ducado de Naxos;1324 Ducado de Naxos
Florença 11.26 43.77|1300 República de Flo;1312 República de Flo;1324 República de Flo
Casale 8.45 45.13|1300 Marquesado de Mon;1312 Marquesado de Mon;1324 Marquesado de Mon
Mântua 10.79 45.16|1300 Marquesado de Mân;1312 Marquesado de Mân;1324 Marquesado de Mân
Chambéry 5.92 45.57|1300 Ducado de Sab;1312 Ducado de Sab;1324 Ducado de Sab
Lausanne 6.63 46.52|1300 Principado-Bispado de Lau;1312 Principado-Bispado de Lau;1324 Principado-Bispado de Lau
Genebra 6.14 46.2|1300 Principado-Bispado de Gen;1312 Principado-Bispado de Gen;1324 Principado-Bispado de Gen
Nantes -1.55 47.22|1300 Ducado da Bre;1312 Ducado da Bre;1324 Ducado da Bre
Constança 9.18 47.685|1300 Cidade Livre Imperial de Con;1312 Cidade Livre Imperial de Con;1324 Cidade Livre Imperial de Con
Shamakhi 48.64 40.63|1300 Xirvan;1312 Xirvan;1324 Xirvan
Gaur 88.13 24.87|1300 Sultanato de Bengala;1312 Sultanato de Bengala;1324 Sultanato de Bengala
Hampi 76.46 15.34|1300 Império de Vij;1312 Império de Vij;1324 Império de Vij
Ava 95.98 21.86|1300 Reino de Ava;1312 Reino de Ava;1324 Reino de Ava
Montevidéu -56.1 -34.7|1300 Charruas;1312 Charruas;1324 Charruas
Corrientes -58.7 -27.6|1300 Charruas;1312 Charruas;1324 Charruas
Salto -57.5 -31.4|1300 Charruas;1312 Charruas;1324 Charruas
Pinerolo 7.33 44.88|1300 Ducado de Saboia;1312 Ducado de Saboia;1324 Ducado de Saboia
Gex 6.06 46.33|1300 Ducado de Saboia;1312 Ducado de Saboia;1324 Ducado de Saboia
Thonon 6.48 46.37|1300 Ducado de Saboia;1312 Ducado de Saboia;1324 Ducado de Saboia
Szigetvár 17.8 46.05|1300 Reino da Hungria;1312 Reino da Hungria;1324 Reino da Hungria
Bago 96.48 17.34|1300 Reino de Hanthawaddy (Pegu);1312 Reino de Hanthawaddy (Pegu);1324 Reino de Hanthawaddy (Pegu)
La_Goleta 10.305 36.818|1300 Reino Haféssida de Túnis;1312 Reino Haféssida de Túnis;1324 Reino Haféssida de Túnis
Vilcabamba -73.2 -12.9|1300 Império Inca;1312 Império Inca;1324 Império Inca
Salvador -38.5 -12.97|1300 Povos indígenas;1312 Povos indígenas;1324 Povos indígenas
Bourg 5.23 46.2|1300 Ducado de Saboia;1312 Ducado de Saboia;1324 Ducado de Saboia
Fiľakovo 19.82 48.27|1300 Reino da Hungria;1312 Reino da Hungria;1324 Reino da Hungria
Bourg-en-Bresse 5.23 46.2|1300 Ducado de Saboia;1312 Ducado de Saboia;1324 Ducado de Saboia
Brașov 25.6 45.65|1300 Reino da Hungria;1312 Reino da Hungria;1324 Reino da Hungria
Yangon 96.15 16.8|1300 Reino de Hanthawaddy (Pegu);1312 Reino de Hanthawaddy (Pegu);1324 Reino de Hanthawaddy (Pegu)
Lučenec_Sul 19.66 48.2|1300 Reino da Hungria;1312 Reino da Hungria;1324 Reino da Hungria
Košice 21.26 48.72|1300 Reino da Hungria;1312 Reino da Hungria;1324 Reino da Hungria
Palmares -36.05 -9.17|1300 Povos indígenas;1312 Povos indígenas;1324 Povos indígenas
Jacarta 106.83 -6.18|1300 Reino da Sunda (Pajajaran);1312 Reino da Sunda (Pajajaran);1324 Reino da Sunda (Pajajaran)
Karlsruhe 8.4 49.01|1300 Margraviato de Baden;1312 Margraviato de Baden;1324 Margraviato de Baden
Kassa_Košice 21.26 48.72|1300 Reino da Hungria;1312 Reino da Hungria;1324 Reino da Hungria
Satu_Mare 22.88 47.79|1300 Reino da Hungria;1312 Reino da Hungria;1324 Reino da Hungria
Fenestrelle 7.05 45.04|1300 Ducado de Saboia;1312 Ducado de Saboia;1324 Ducado de Saboia
Lugoj 21.9 45.69|1300 Reino da Hungria;1312 Reino da Hungria;1324 Reino da Hungria
Debrecen 21.63 47.53|1300 Reino da Hungria;1312 Reino da Hungria;1324 Reino da Hungria
Bahawalpur 71.68 29.4|1300 Sultanato de Multan (Langah);1312 Sultanato de Multan (Langah);1324 Sultanato de Multan (Langah)
Serang 106.15 -6.15|1300 Reino da Sunda (Pajajaran);1312 Reino da Sunda (Pajajaran);1324 Reino da Sunda (Pajajaran)
Nagykanizsa 16.99 46.45|1300 Reino da Hungria;1312 Reino da Hungria;1324 Reino da Hungria
Vác 19.13 47.78|1300 Reino da Hungria;1312 Reino da Hungria;1324 Reino da Hungria
Şamaxı 48.64 40.63|1300 Xirvan (xirvanxás);1312 Xirvan (xirvanxás);1324 Xirvan (xirvanxás)
Rastatt 8.2 48.86|1300 Margraviato de Baden;1312 Margraviato de Baden;1324 Margraviato de Baden
Cao_Bằng 106.26 22.67|1300 Đại Việt (dinastia Lê);1312 Đại Việt (dinastia Lê);1324 Đại Việt (dinastia Lê)
Hue 107.59 16.46|1300 Đại Việt (dinastia Lê);1312 Đại Việt (dinastia Lê);1324 Đại Việt (dinastia Lê)
Kinsale -8.52 51.71|1300 Senhorio da Irlanda (Inglaterra);1312 Senhorio da Irlanda (Inglaterra);1324 Senhorio da Irlanda (Inglaterra)
Nijni_Novgorod 44.0 56.33|1300 Grão-Principado de Moscou;1312 Grão-Principado de Moscou;1324 Grão-Principado de Moscou
Budapeste_46 19.04 47.5|1300 Reino da Hungria;1312 Reino da Hungria;1324 Reino da Hungria
Székesfehérvár 18.41 47.19|1300 Reino da Hungria;1312 Reino da Hungria;1324 Reino da Hungria
Recife -34.93 -8.06|1300 Povos indígenas;1312 Povos indígenas;1324 Povos indígenas
Stralsund 13.08 54.31|1300 Ducado da Pomerânia;1312 Ducado da Pomerânia;1324 Ducado da Pomerânia
Szczecin 14.55 53.43|1300 Ducado da Pomerânia;1312 Ducado da Pomerânia;1324 Ducado da Pomerânia
Kołobrzeg 15.6 54.15|1300 Ducado da Pomerânia;1312 Ducado da Pomerânia;1324 Ducado da Pomerânia
Lębork 17.75 54.54|1300 Ducado da Pomerânia;1312 Ducado da Pomerânia;1324 Ducado da Pomerânia
Gryfino_leste 14.6 53.25|1300 Ducado da Pomerânia;1312 Ducado da Pomerânia;1324 Ducado da Pomerânia
Sedan 4.94 49.7|1300 Senhorio de Sedan;1312 Senhorio de Sedan;1324 Senhorio de Sedan
Limerick -8.6 52.65|1300 Senhorio da Irlanda (Inglaterra);1312 Senhorio da Irlanda (Inglaterra);1324 Senhorio da Irlanda (Inglaterra)
Galway -8.95 53.3|1300 Senhorio da Irlanda (Inglaterra);1312 Senhorio da Irlanda (Inglaterra);1324 Senhorio da Irlanda (Inglaterra)
Belize -88.2 17.5|1300 Dzuluinicob (província maia);1312 Dzuluinicob (província maia);1324 Dzuluinicob (província maia)
Budapeste_45 19.04 47.5|1300 Reino da Hungria;1312 Reino da Hungria;1324 Reino da Hungria
Bratislava_45 17.11 48.17|1300 Reino da Hungria;1312 Reino da Hungria;1324 Reino da Hungria
Nagapattinam 79.83 10.77|1300 Império de Vijayanagara;1312 Império de Vijayanagara;1324 Império de Vijayanagara
Philippeville 4.54 50.2|1300 Principado-Bispado de Liège;1312 Principado-Bispado de Liège;1324 Principado-Bispado de Liège
Mariembourg 4.52 50.1|1300 Principado-Bispado de Liège;1312 Principado-Bispado de Liège;1324 Principado-Bispado de Liège
Budapeste 19.04 47.5|1300 Reino da Hungria;1312 Reino da Hungria;1324 Reino da Hungria
Komárno 18.13 47.76|1300 Reino da Hungria;1312 Reino da Hungria;1324 Reino da Hungria
Mumbai 72.88 19.07|1300 Sultanato de Guzerate;1312 Sultanato de Guzerate;1324 Sultanato de Guzerate
Padang 100.4 -0.93|1300 Reino de Pagaruyung (Minangkabau);1312 Reino de Pagaruyung (Minangkabau);1324 Reino de Pagaruyung (Minangkabau)
Colônia_do_Sacramento -57.75 -34.42|1300 Charruas, chanás e guaranis;1312 Charruas, chanás e guaranis;1324 Charruas, chanás e guaranis
Bratislava_44 17.11 48.15|1300 Reino da Hungria;1312 Reino da Hungria;1324 Reino da Hungria
Neuchâtel 6.93 47.0|1300 Condado de Neuchâtel;1312 Condado de Neuchâtel;1324 Condado de Neuchâtel
Caracas -66.9 10.48|1300 Povos indígenas;1312 Povos indígenas;1324 Povos indígenas
Rosário -60.65 -32.95|1300 Puelmapu (mapuches, ranqueles e tehuelch;1312 Puelmapu (mapuches, ranqueles e tehuelch;1324 Puelmapu (mapuches, ranqueles e tehuelch
Brod 18.0 45.1|1300 Reino da Hungria;1312 Reino da Hungria;1324 Reino da Hungria
Thane 72.97 19.2|1300 Sultanato de Guzerate;1312 Sultanato de Guzerate;1324 Sultanato de Guzerate
Bassein 72.83 19.37|1300 Sultanato de Guzerate;1312 Sultanato de Guzerate;1324 Sultanato de Guzerate
Santo_Ângelo -54.26 -28.3|1300 Charruas, chanás e guaranis;1312 Charruas, chanás e guaranis;1324 Charruas, chanás e guaranis
Rivera -55.55 -30.9|1300 Charruas, chanás e guaranis;1312 Charruas, chanás e guaranis;1324 Charruas, chanás e guaranis
Masoller -55.19 -31.16|1300 Charruas, chanás e guaranis;1312 Charruas, chanás e guaranis;1324 Charruas, chanás e guaranis
Encarnação -55.87 -27.3|1300 Mbya;1312 Mbya;1324 Mbya
Gondar 37.46 12.6|1300 Abissínia;1312 Abissínia;1324 Abissínia
Quelimane 36.89 -17.88|1300 Povos bantos;1312 Povos bantos;1324 Povos bantos
Antananarivo 47.52 -18.91|1300 Chefias merinas;1312 Chefias merinas;1324 Chefias merinas
La_Paz -68.15 -16.5|1300 Império Inca;1312 Império Inca;1324 Império Inca
Tartu 26.72 58.38|1300 Bispado de Dor;1312 Bispado de Dor;1324 Bispado de Dor
Cēsis 25.27 57.31|1300 Livônia (Ordem;1312 Livônia (Ordem;1324 Livônia (Ordem
Riga 24.11 56.95|1300 Livônia (Ordem/Arcebispado de Riga;1312 Livônia (Ordem/Arcebispado de Riga;1324 Livônia (Ordem/Arcebispado de Riga
Kuressaare 22.49 58.25|1300 Bispado de Ösel;1312 Bispado de Ösel;1324 Bispado de Ösel
Jelgava 23.72 56.65|1300 Livônia (Ordem;1312 Livônia (Ordem;1324 Livônia (Ordem
Vilnius 25.28 54.69|1300 Grão-Ducado da Lit;1312 Grão-Ducado da Lit;1324 Grão-Ducado da Lit
Kazan 49.12 55.79|1300 Canato de Caz;1312 Canato de Caz;1324 Canato de Caz
Ufa 55.97 54.74|1300 Bashk;1312 Bashk;1324 Bashk
Dithmarschen_Heide 9.1 54.2|1300 República de Dith;1312 República de Dith;1324 República de Dith
Kassel 9.48 51.31|1300 Landgraviato de Hesse;1312 Landgraviato de Hesse;1324 Landgraviato de Hesse
Jever 7.9 53.57|1300 Senhorio de Jever;1312 Senhorio de Jever;1324 Senhorio de Jever
Metz 6.18 49.12|1300 Bispados de Metz;1312 Bispados de Metz;1324 Bispados de Metz
Montalcino 11.49 43.06|1300 República de Siena;1312 República de Siena;1324 República de Siena
Quios 26.1 38.37|1300 Quios;1312 Quios;1324 Quios
Ulcinj 19.21 41.93|1300 República de Ven;1312 República de Ven;1324 República de Ven
Lisboa -9.14 38.71|1300 Reino de Portugal;1312 Reino de Portugal;1324 Reino de Portugal
Ahmedabad 72.58 23.02|1300 Sultanato de Guz;1312 Sultanato de Guz;1324 Sultanato de Guz
Colombo 79.86 6.93|1300 Reino de Kotte/Ceilão;1312 Reino de Kotte/Ceilão;1324 Reino de Kotte/Ceilão
Kotte 79.9 6.89|1300 Reino de Kotte;1312 Reino de Kotte;1324 Reino de Kotte
Mrauk-U 93.19 20.59|1300 Reino de Mrauk;1312 Reino de Mrauk;1324 Reino de Mrauk
Chiang_Mai 98.98 18.79|1300 Reino de Lan Na;1312 Reino de Lan Na;1324 Reino de Lan Na
Ayutthaya 100.57 14.35|1300 Reino de Ayutthaya (Sião);1312 Reino de Ayutthaya (Sião);1324 Reino de Ayutthaya (Sião)
Vientiane 102.6 17.97|1300 Reino de Lan Xang;1312 Reino de Lan Xang;1324 Reino de Lan Xang
Mombaça 39.60 -3.95|1300 Sultanato de Mom;1312 Sultanato de Mom;1324 Sultanato de Mom
Gao -0.04 16.27|1300 Império Songai;1312 Império Songai;1324 Império Songai
Temuco -72.6 -38.74|1300 Wallmapu;1312 Wallmapu;1324 Wallmapu
Ehrenbreitstein 7.615 50.365|1300 Eleitorado de Tré;1312 Eleitorado de Tré;1324 Eleitorado de Tré
Reval 24.75 59.44|1300 Livônia (Ordem Teutônica);1312 Livônia (Ordem Teutônica);1324 Livônia (Ordem Teutônica)
Põltsamaa 25.97 58.65|1300 Livônia (Ordem Teutônica);1312 Livônia (Ordem Teutônica);1324 Livônia (Ordem Teutônica)
Udaipur 73.71 24.58|1300 Reinos rajputes (Mewar, Marwar, Amber e ;1312 Reinos rajputes (Mewar, Marwar, Amber e ;1324 Reinos rajputes (Mewar, Marwar, Amber e 
Angol -72.7 -37.8|1300 Wallmapu (mapuches independentes);1312 Wallmapu (mapuches independentes);1324 Wallmapu (mapuches independentes)
Viljandi 25.6 58.36|1300 Livônia (Ordem Teutônica);1312 Livônia (Ordem Teutônica);1324 Livônia (Ordem Teutônica)
Pärnu 24.5 58.39|1300 Bispado de Ösel-Wiek;1312 Bispado de Ösel-Wiek;1324 Bispado de Ösel-Wiek
Amboina 128.18 -3.7|1300 Molucas (Ternate, Tidore e outros);1312 Molucas (Ternate, Tidore e outros);1324 Molucas (Ternate, Tidore e outros)
Mergui 98.6 12.44|1300 Reino de Ayutthaya (Sião);1312 Reino de Ayutthaya (Sião);1324 Reino de Ayutthaya (Sião)
Osorno -73.14 -40.57|1300 Wallmapu (mapuches independentes);1312 Wallmapu (mapuches independentes);1324 Wallmapu (mapuches independentes)
Mirandola 11.07 44.89|1300 Condado de Mirandola;1312 Condado de Mirandola;1324 Condado de Mirandola
Savanur 75.33 14.97|1300 Império de Vijayanagara;1312 Império de Vijayanagara;1324 Império de Vijayanagara
Lassa 91.1 29.65|1300 Tibete (Rinpungpa);1312 Tibete (Rinpungpa);1324 Tibete (Rinpungpa)
Gingee 79.42 12.25|1300 Império de Vijayanagara;1312 Império de Vijayanagara;1324 Império de Vijayanagara
Vellore 79.13 12.92|1300 Império de Vijayanagara;1312 Império de Vijayanagara;1324 Império de Vijayanagara
Vinnytsia 28.47 49.23|1300 Grão-Ducado da Lituânia;1312 Grão-Ducado da Lituânia;1324 Grão-Ducado da Lituânia
Kolar 78.13 13.14|1300 Império de Vijayanagara;1312 Império de Vijayanagara;1324 Império de Vijayanagara
Pereiaslav 31.45 50.07|1300 Grão-Ducado da Lituânia;1312 Grão-Ducado da Lituânia;1324 Grão-Ducado da Lituânia
Chyhyryn 32.66 49.08|1300 Grão-Ducado da Lituânia;1312 Grão-Ducado da Lituânia;1324 Grão-Ducado da Lituânia
Bratslav 28.94 48.82|1300 Grão-Ducado da Lituânia;1312 Grão-Ducado da Lituânia;1324 Grão-Ducado da Lituânia
Bila_Tserkva 30.11 49.8|1300 Grão-Ducado da Lituânia;1312 Grão-Ducado da Lituânia;1324 Grão-Ducado da Lituânia
Kyiv 30.52 50.45|1300 Grão-Ducado da Lituânia;1312 Grão-Ducado da Lituânia;1324 Grão-Ducado da Lituânia
Poltava 34.55 49.59|1300 Grão-Ducado da Lituânia;1312 Grão-Ducado da Lituânia;1324 Grão-Ducado da Lituânia
Madras 80.27 13.08|1300 Império de Vijayanagara;1312 Império de Vijayanagara;1324 Império de Vijayanagara
Gurramkonda 78.58 13.78|1300 Império de Vijayanagara;1312 Império de Vijayanagara;1324 Império de Vijayanagara
Kadapa 78.82 14.47|1300 Império de Vijayanagara;1312 Império de Vijayanagara;1324 Império de Vijayanagara
Arcot 79.33 12.9|1300 Império de Vijayanagara;1312 Império de Vijayanagara;1324 Império de Vijayanagara
Mangalore 74.86 12.88|1300 Império de Vijayanagara;1312 Império de Vijayanagara;1324 Império de Vijayanagara
Minsk 27.57 53.9|1300 Grão-Ducado da Lituânia;1312 Grão-Ducado da Lituânia;1324 Grão-Ducado da Lituânia
Thanjavur 79.13 10.79|1300 Império de Vijayanagara;1312 Império de Vijayanagara;1324 Império de Vijayanagara
Hofuf 49.58 25.38|1300 Tribos árabes;1312 Tribos árabes;1324 Tribos árabes
Ramanathapuram 78.83 9.37|1300 Império de Vijayanagara;1312 Império de Vijayanagara;1324 Império de Vijayanagara
Nikopol 34.4 47.57|1300 Campos Selvagens (estepe);1312 Campos Selvagens (estepe);1324 Campos Selvagens (estepe)
Surat 72.83 21.2|1300 Sultanato de Guzerate;1312 Sultanato de Guzerate;1324 Sultanato de Guzerate
Bharuch 72.99 21.7|1300 Sultanato de Guzerate;1312 Sultanato de Guzerate;1324 Sultanato de Guzerate
Savannah -81.09 32.08|1300 Chefias mississipianas (Coosa e outras);1312 Chefias mississipianas (Coosa e outras);1324 Chefias mississipianas (Coosa e outras)
Pensacola -87.2 30.42|1300 None;1312 None;1324 None
Rajpipla 73.5 21.87|1300 Sultanato de Guzerate;1312 Sultanato de Guzerate;1324 Sultanato de Guzerate
Jaipur 75.79 26.91|1300 Reinos rajputes (Mewar, Marwar, Amber e ;1312 Reinos rajputes (Mewar, Marwar, Amber e ;1324 Reinos rajputes (Mewar, Marwar, Amber e 
Tiruchirappalli 78.7 10.8|1300 Império de Vijayanagara;1312 Império de Vijayanagara;1324 Império de Vijayanagara
Karikal 79.83 10.92|1300 Império de Vijayanagara;1312 Império de Vijayanagara;1324 Império de Vijayanagara
Mysore 76.64 12.3|1300 Império de Vijayanagara;1312 Império de Vijayanagara;1324 Império de Vijayanagara
Bednur 75.03 13.82|1300 Império de Vijayanagara;1312 Império de Vijayanagara;1324 Império de Vijayanagara
Gorkha 84.63 28.0|1300 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1312 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1324 Reinos Chaubisi (Lamjung, Tanahun, Palpa
Chitradurga 76.4 14.23|1300 Império de Vijayanagara;1312 Império de Vijayanagara;1324 Império de Vijayanagara
Montgomery -86.3 32.38|1300 Chefias mississipianas (Coosa e outras);1312 Chefias mississipianas (Coosa e outras);1324 Chefias mississipianas (Coosa e outras)
Mendoza -68.84 -32.89|1300 Puelmapu (mapuches, ranqueles e tehuelch;1312 Puelmapu (mapuches, ranqueles e tehuelch;1324 Puelmapu (mapuches, ranqueles e tehuelch
Akhaltsikhe 42.98 41.64|1300 Atabegado;1312 Atabegado;1324 Atabegado
Burhanpur 76.23 21.31|1300 Sultanato de Kha;1312 Sultanato de Kha;1324 Sultanato de Kha
Luanda 13.24 -8.84|1300 Reino do Congo;1312 Reino do Congo;1324 Reino do Congo
San_Luis_Potosí -100.98 22.15|1300 Grande Chich;1312 Grande Chich;1324 Grande Chich
Aquisgrano_Rheinberg 6.6 51.55|1300 Eleitorado de Col;1312 Eleitorado de Col;1324 Eleitorado de Col
Göttingen 9.93 51.53|1300 Principado de Cal;1312 Principado de Cal;1324 Principado de Cal
Osterode 10.25 51.73|1300 Principado de Gru;1312 Principado de Gru;1324 Principado de Gru
Rheinberg 6.6 51.55|1300 Eleitorado de Colônia;1312 Eleitorado de Colônia;1324 Eleitorado de Colônia
Hetu_Ala 124.87 41.7|1300 Tribos jurchéns;1312 Tribos jurchéns;1324 Tribos jurchéns
Hanôver 9.73 52.37|1300 Principado de Calenberg-Göttingen;1312 Principado de Calenberg-Göttingen;1324 Principado de Calenberg-Göttingen
Bogor 106.8 -6.6|1300 Reino da Sunda (Pajajaran);1312 Reino da Sunda (Pajajaran);1324 Reino da Sunda (Pajajaran)
Olivença -7.1 38.68|1300 Reino de Portugal;1312 Reino de Portugal;1324 Reino de Portugal
Fort-Dauphin 46.98 -25.0|1300 Povos e chefias de Madagascar;1312 Povos e chefias de Madagascar;1324 Povos e chefias de Madagascar
Santa_Fé -105.94 35.69|1300 Pewa;1312 Pewa;1324 Pewa
Québec -71.21 46.81|1300 Caçadores-coletores da floresta subártic;1312 Caçadores-coletores da floresta subártic;1324 Caçadores-coletores da floresta subártic
Kumasi -1.62 6.69|1300 Estados acãs do interior;1312 Estados acãs do interior;1324 Estados acãs do interior
El_Fasher 25.35 13.63|1300 Reino Tunjur (Darfur);1312 Reino Tunjur (Darfur);1324 Reino Tunjur (Darfur)
Abomei 1.99 7.19|1300 Chefias do planalto de Abomé;1312 Chefias do planalto de Abomé;1324 Chefias do planalto de Abomé
Londres -0.13 51.5|1300 Reino da Ing;1312 Reino da Ing;1324 Reino da Ing
Vercelli 8.42 45.32|1300 Ducado de Sab;1312 Ducado de Sab;1324 Ducado de Sab
Donauwörth 10.78 48.72|1300 Cidade Livre de Don;1312 Cidade Livre de Don;1324 Cidade Livre de Don
Asirgarh 76.29 21.47|1300 Sultanato de Kha;1312 Sultanato de Kha;1324 Sultanato de Kha
Agartala 91.28 23.83|1300 Reino de Trip;1312 Reino de Trip;1324 Reino de Trip
Shigatse 88.88 29.27|1300 Tibete;1312 Tibete;1324 Tibete
Shenyang 123.43 41.8|1300 Dinastia Ming;1312 Dinastia Ming;1324 Dinastia Ming
Tainan 120.2 23.0|1300 Povos indígenas de T/Povos aborígenes;1312 Povos indígenas de T/Povos aborígenes;1324 Povos indígenas de T/Povos aborígenes
Benguela 13.4 -12.58|1300 Povos bantos;1312 Povos bantos;1324 Povos bantos
Arguim -16.45 20.6|1300 Arguim (P;1312 Arguim (P;1324 Arguim (P
Yeniseysk 92.17 58.45|1300 Povos da Sibéria (evenques, iacutos, sam;1312 Povos da Sibéria (evenques, iacutos, sam;1324 Povos da Sibéria (evenques, iacutos, sam
Annapolis_Royal -65.4 44.75|1300 Mi'kma'ki (mi'kmaq);1312 Mi'kma'ki (mi'kmaq);1324 Mi'kma'ki (mi'kmaq)
Port_Royal_Acádia -65.5 44.75|1300 Mi'kma'ki (mi'kmaq);1312 Mi'kma'ki (mi'kmaq);1324 Mi'kma'ki (mi'kmaq)
Port_Royal -65.5 44.75|1300 Mi'kma'ki (mi'kmaq);1312 Mi'kma'ki (mi'kmaq);1324 Mi'kma'ki (mi'kmaq)
Georgetown -58.16 6.81|1300 Povos indígenas;1312 Povos indígenas;1324 Povos indígenas
Fushun 123.92 41.87|1300 Dinastia Ming;1312 Dinastia Ming;1324 Dinastia Ming
Bone 120.25 -4.54|1300 Reino de Bone;1312 Reino de Bone;1324 Reino de Bone
Frankenthal 8.35 49.53|1300 Eleitorado do Pal;1312 Eleitorado do Pal;1324 Eleitorado do Pal
Amberg 11.86 49.44|1300 Eleitorado do Palatinado;1312 Eleitorado do Palatinado;1324 Eleitorado do Palatinado
Mogúncia 8.27 50.0|1300 Eleitorado de Mog;1312 Eleitorado de Mog;1324 Eleitorado de Mog
Würzburg 9.93 49.79|1300 Principado-Bispado de W;1312 Principado-Bispado de W;1324 Principado-Bispado de W
Magdeburgo 11.63 52.13|1300 Arcebispado de Mag;1312 Arcebispado de Mag;1324 Arcebispado de Mag
Wismar 11.46 53.89|1300 Ducado de Meck;1312 Ducado de Meck;1324 Ducado de Meck
Güstrow 12.18 53.8|1300 Ducado de Meck;1312 Ducado de Meck;1324 Ducado de Meck
Bremervörde 9.14 53.48|1300 Príncipe-Arc;1312 Príncipe-Arc;1324 Príncipe-Arc
Aarhus 10.15 56.16|1300 Dinamarca-N;1312 Dinamarca-N;1324 Dinamarca-N
La_Rochelle -1.15 46.16|1300 Reino da França;1312 Reino da França;1324 Reino da França
Tsaparang 79.67 31.48|1300 Reino de Guge;1312 Reino de Guge;1324 Reino de Guge
Kaiyuan 124.04 42.54|1300 Dinastia Ming;1312 Dinastia Ming;1324 Dinastia Ming
Jinzhou 121.13 41.1|1300 Dinastia Ming;1312 Dinastia Ming;1324 Dinastia Ming
Keelung 121.74 25.13|1300 Povos indígenas de T/Povos aborígenes;1312 Povos indígenas de T/Povos aborígenes;1324 Povos indígenas de T/Povos aborígenes
Ilha_de_Moçambique 40.72 -15.03|1300 *;1312 *;1324 *
Plymouth_MA -70.67 41.96|1300 Povos algonquinos do litoral (powhatans,;1312 Povos algonquinos do litoral (powhatans,;1324 Povos algonquinos do litoral (powhatans,
Boston -71.06 42.36|1300 Povos algonquinos do litoral (powhatans,;1312 Povos algonquinos do litoral (powhatans,;1324 Povos algonquinos do litoral (powhatans,
Nova_Amsterdã -73.98 40.75|1300 Lenapes;1312 Lenapes;1324 Lenapes
Yakutsk 129.73 62.03|1300 Povos da Sibéria (evenques, iacutos, sam;1312 Povos da Sibéria (evenques, iacutos, sam;1324 Povos da Sibéria (evenques, iacutos, sam
Landau 8.12 49.2|1300 Cidade Livre de Land;1312 Cidade Livre de Land;1324 Cidade Livre de Land
Quilengues 14.08 -14.08|1300 Povos bantos;1312 Povos bantos;1324 Povos bantos
Caconda 15.06 -13.74|1300 Povos bantos;1312 Povos bantos;1324 Povos bantos
Colmar 7.36 48.08|1300 Alsácia (bispado de Estrasburgo, Décapol;1312 Alsácia (bispado de Estrasburgo, Décapol;1324 Alsácia (bispado de Estrasburgo, Décapol
Philippsburg 8.45 49.23|1300 Principado-Bispado de Esp;1312 Principado-Bispado de Esp;1324 Principado-Bispado de Esp
Tobago -60.7 11.23|1300 Tobago (caribes);1312 Tobago (caribes);1324 Tobago (caribes)
Erfurt 11.03 50.98|1300 Cidade de E;1312 Cidade de E;1324 Cidade de E
Mannheim 8.47 49.49|1300 Eleitorado do Palatinado;1312 Eleitorado do Palatinado;1324 Eleitorado do Palatinado
Saarbrücken 7.0 49.24|1300 Condados de Nassau;1312 Condados de Nassau;1324 Condados de Nassau
Nova_York -73.95 40.72|1300 Lenapes;1312 Lenapes;1324 Lenapes
Braunau 13.04 48.26|1300 Ducado da Baviera;1312 Ducado da Baviera;1324 Ducado da Baviera
Montreal_ -73.6 45.5|1300 Caçadores-coletores da floresta subártic;1312 Caçadores-coletores da floresta subártic;1324 Caçadores-coletores da floresta subártic
Frankfurt 8.68 50.11|1300 Cidade Livre;1312 Cidade Livre;1324 Cidade Livre
Urumqi 87.6 43.8|1300 Oirates (dörbetes, torgutes, khoshut e z;1312 Oirates (dörbetes, torgutes, khoshut e z;1324 Oirates (dörbetes, torgutes, khoshut e z
Montreal -73.57 45.5|1300 Caçadores-coletores da floresta subártic;1312 Caçadores-coletores da floresta subártic;1324 Caçadores-coletores da floresta subártic
Pointe-à-Pitre -61.53 16.24|1300 Caribes;1312 Caribes;1324 Caribes
Kinmen 118.37 24.45|1300 Dinastia Ming;1312 Dinastia Ming;1324 Dinastia Ming
Hong_Kong 114.15 22.35|1300 Dinastia Ming;1312 Dinastia Ming;1324 Dinastia Ming
Palembang 104.75 -2.98|1300 Reino de Palembang;1312 Reino de Palembang;1324 Reino de Palembang
Guastalla 10.65 44.92|1300 Condado de Gua;1312 Condado de Gua;1324 Condado de Gua
Halberstadt 11.05 51.9|1300 Principado-Bispado de Halb;1312 Principado-Bispado de Halb;1324 Principado-Bispado de Halb
Dege 98.58 31.81|1300 Kham;1312 Kham;1324 Kham
Guiyang 106.7 26.6|1300 Dinastia Ming;1312 Dinastia Ming;1324 Dinastia Ming
Guilin 110.28 25.28|1300 Dinastia Ming;1312 Dinastia Ming;1324 Dinastia Ming
Zhoushan 122.1 30.05|1300 Dinastia Ming;1312 Dinastia Ming;1324 Dinastia Ming
Xiamen_45 118.1 24.5|1300 Dinastia Ming;1312 Dinastia Ming;1324 Dinastia Ming
Santa_Cruz_45 -64.75 17.73|1300 None;1312 None;1324 None
Xiamen 118.1 24.47|1300 Dinastia Ming;1312 Dinastia Ming;1324 Dinastia Ming
Santa_Cruz -64.75 17.73|1300 None;1312 None;1324 None
Bremen_Stade 9.47 53.6|1300 Príncipe-Arcebispado d;1312 Príncipe-Arcebispado d;1324 Príncipe-Arcebispado d
Nizhnekolymsk 160.9 68.5|1300 Povos da Sibéria (even;1312 Povos da Sibéria (even;1324 Povos da Sibéria (even
Xining 101.77 36.62|1300 Dinastia Ming;1312 Dinastia Ming;1324 Dinastia Ming
Castries -60.99 14.01|1300 Caribes;1312 Caribes;1324 Caribes
Richmond -77.44 37.54|1300 Povos algonquinos do l;1312 Povos algonquinos do l;1324 Povos algonquinos do l
Aberdeen -2.15 57.15|1300 Reino da Esc;1312 Reino da Esc;1324 Reino da Esc
Orange 4.81 44.14|1300 Principado de Or;1312 Principado de Or;1324 Principado de Or
Copenhague_45 12.53 55.67|1300 Dinamarca-N;1312 Dinamarca-N;1324 Dinamarca-N
Trondheim 10.4 63.4|1300 Dinamarca-N;1312 Dinamarca-N;1324 Dinamarca-N
Chita 113.5 52.05|1300 Transba;1312 Transba;1324 Transba
Ha_Tinh 105.88 18.34|1300 Đại Việt (d;1312 Đại Việt (d;1324 Đại Việt (d
Cidade_do_Cabo 18.45 -33.95|1300 Povos cois;1312 Povos cois;1324 Povos cois
Paramaribo -55.2 5.82|1300 Povos da Gui;1312 Povos da Gui;1324 Povos da Gui
Erie_PA -80.08 42.1|1300 Eries;1312 Eries;1324 Eries
Nerchinsk 116.55 51.98|1300 Transbai;1312 Transbai;1324 Transbai
Caiena -52.33 4.92|1300 Povos da Gui;1312 Povos da Gui;1324 Povos da Gui
Perth -3.43 56.4|1300 Reino da Esc;1312 Reino da Esc;1324 Reino da Esc
Saint-Louis -16.5 16.03|1300 Povos e che;1312 Povos e che;1324 Povos e che
Heraclião 25.13 35.33|1300 República de V;1312 República de V;1324 República de V
Dinant 4.92 50.255|1300 Principado-Bispado de L;1312 Principado-Bispado de L;1324 Principado-Bispado de L
Estrasburgo 7.75 48.58|1300 Cidade Livre;1312 Cidade Livre;1324 Cidade Livre
Zweibrücken 7.36 49.25|1300 Ducado do Pal;1312 Ducado do Pal;1324 Ducado do Pal
Halle 11.97 51.48|1300 Arcebispado;1312 Arcebispado;1324 Arcebispado
Brunsvique 10.52 52.27|1300 Cidade de B;1312 Cidade de B;1324 Cidade de B
Oldenburg 8.21 53.14|1300 Condado de Old;1312 Condado de Old;1324 Condado de Old
Khotyn 26.49 48.51|1300 Principado da Mol;1312 Principado da Mol;1324 Principado da Mol
Hualien 121.55 23.98|1300 Povos indígenas de T;1312 Povos indígenas de T;1324 Povos indígenas de T
Guam 144.79 13.45|1300 Guam (c;1312 Guam (c;1324 Guam (c
Filadélfia -75.17 39.98|1300 Lenapes;1312 Lenapes;1324 Lenapes
Cafayate -65.98 -26.07|1300 Vales;1312 Vales;1324 Vales
Ayawaso -0.28 5.68|1300 Reino de Acra;1312 Reino de Acra;1324 Reino de Acra
Bulawayo 28.58 -20.15|1300 Reino de Butua;1312 Reino de Butua;1324 Reino de Butua
Dubrovnik 18.1 42.65|1300 República de Rag;1312 República de Rag;1324 República de Rag
Iași 27.59 47.16|1300 Principado da Mol;1312 Principado da Mol;1324 Principado da Mol
Abakan 91.4 53.7|1300 Quirguizes;1312 Quirguizes;1324 Quirguizes
Saigon 106.7 10.78|1300 Reino do Camb;1312 Reino do Camb;1324 Reino do Camb
Havana -82.38 23.13|1300 Cuba/Capitania;1312 Cuba/Capitania;1324 Cuba/Capitania
Hotin 26.49 48.51|1300 Principado da Moldávia;1312 Principado da Moldávia;1324 Principado da Moldávia
Petropavlovsk-Kamchatski 158.65 53.02|1300 Itelmenes;1312 Itelmenes;1324 Itelmenes
Bencoolen 102.26 -3.8|1300 Sumatra;1312 Sumatra;1324 Sumatra
Lexington -84.5 38.04|1300 Vale do Ohio;1312 Vale do Ohio;1324 Vale do Ohio
Columbus -83.0 39.96|1300 Vale do Ohio;1312 Vale do Ohio;1324 Vale do Ohio
Barcelonnette 6.65 44.39|1300 Ducado de Sab;1312 Ducado de Sab;1324 Ducado de Sab
Liège 5.57 50.64|1300 Principado-Bispado de Liège;1312 Principado-Bispado de Liège;1324 Principado-Bispado de Liège
Celle 10.08 52.62|1300 Principado de Lun;1312 Principado de Lun;1324 Principado de Lun
Quedlinburg 11.15 51.79|1300 Estados men;1312 Estados men;1324 Estados men
Nordhausen 10.79 51.5|1300 Estados men;1312 Estados men;1324 Estados men
Paramushir 155.8 50.35|1300 Ainus;1312 Ainus;1324 Ainus
Simushir 152.0 47.0|1300 Ainus;1312 Ainus;1324 Ainus
Kunashir 145.9 44.15|1300 Ainus;1312 Ainus;1324 Ainus
Kythira 23.0 36.2|1300 República de Ven;1312 República de Ven;1324 República de Ven
Nassau -77.35 25.06|1300 Bahamas;1312 Bahamas;1324 Bahamas
Ha_Tien 104.49 10.38|1300 Reino do Cam;1312 Reino do Cam;1324 Reino do Cam
Champasak 105.87 14.89|1300 Reino de Lan;1312 Reino de Lan;1324 Reino de Lan
Anadyr 177.0 64.8|1300 Chukotka;1312 Chukotka;1324 Chukotka
Barnaul 83.77 53.35|1300 Altai;1312 Altai;1324 Altai
Iqaluit -68.52 63.75|1300 Inuítes;1312 Inuítes;1324 Inuítes
Kuujjuaq -68.4 58.1|1300 Innus;1312 Innus;1324 Innus
Hanau 8.92 50.13|1300 Condado de Han;1312 Condado de Han;1324 Condado de Han
Craiova 23.8 44.32|1300 Principado da Val;1312 Principado da Val;1324 Principado da Val
Trivandrum 76.94 8.52|1300 Reino de Ven;1312 Reino de Ven;1324 Reino de Ven
Bhawanipatna 83.16 19.91|1300 Reino de Kal;1312 Reino de Kal;1324 Reino de Kal
Vĩnh_Long 105.97 10.25|1300 Reino do Cam;1312 Reino do Cam;1324 Reino do Cam
Cần_Thơ 105.78 10.04|1300 Reino do Cam;1312 Reino do Cam;1324 Reino do Cam
Allada 2.15 6.66|1300 Reino de All;1312 Reino de All;1324 Reino de All
Labé -12.28 11.32|1300 Povos;1312 Povos;1324 Povos
Riad 46.72 24.63|1300 Tribos;1312 Tribos;1324 Tribos
Natchez -91.4 31.56|1300 Natchez;1312 Natchez;1324 Natchez
Vila_Boa_de_Goiás -50.14 -15.93|1300 Povos;1312 Povos;1324 Povos
Nuuk -51.74 64.18|1300 Groenlândia (in;1312 Groenlândia (in;1324 Groenlândia (in
Swellendam 20.44 -34.02|1300 Povos coi;1312 Povos coi;1324 Povos coi
Bakhchysarai 33.86 44.75|1300 Canato da Crim;1312 Canato da Crim;1324 Canato da Crim
Kottayam 76.52 9.59|1300 Principados do c;1312 Principados do c;1324 Principados do c
Ras_al-Khaimah 55.96 25.78|1300 Xeicados;1312 Xeicados;1324 Xeicados
Kyebi -0.55 6.17|1300 Estados ak;1312 Estados ak;1324 Estados ak
Rio_Grande -52.1 -32.03|1300 Povos/Charrua/Minuano;1312 Povos/Charrua/Minuano;1324 Povos/Charrua/Minuano
Nioro -9.59 15.23|1300 Povos/Tribos;1312 Povos/Tribos;1324 Povos/Tribos
Porto_Alegre -51.23 -30.03|1300 Povos;1312 Povos;1324 Povos
Syracuse -76.15 43.05|1300 Confederação Haud;1312 Confederação Haud;1324 Confederação Haud
Echota -84.2 35.5|1300 Nação Cher;1312 Nação Cher;1324 Nação Cher
Victoria_SC 55.45 -4.62|1300 */-;1312 */-;1324 */-
Port_Stanley -59.79 -51.52|1300 */-/Ilhas Mal;1312 */-/Ilhas Mal;1324 */-/Ilhas Mal
Veneza 12.33 45.44|1300 República de Ven;1312 República de Ven;1324 República de Ven
Roma 12.48 41.89|1300 Estados Papais;1312 Estados Papais;1324 Estados Papais
Salzburgo 13.04 47.8|1300 Principado-Arce;1312 Principado-Arce;1324 Principado-Arce
Nuremberg 11.08 49.45|1300 Cidade Livre Imperial de Nur;1312 Cidade Livre Imperial de Nur;1324 Cidade Livre Imperial de Nur
Hamburgo 10.0 53.55|1300 Cidade Livre;1312 Cidade Livre;1324 Cidade Livre
Douglas -4.48 54.15|1300 Senhorio de Man;1312 Senhorio de Man;1324 Senhorio de Man
Melitopol 35.37 46.85|1300 Canato da Cri;1312 Canato da Cri;1324 Canato da Cri
Leh 77.58 34.16|1300 Reino de Lad;1312 Reino de Lad;1324 Reino de Lad
Bhuj 69.67 23.25|1300 Reino de Kut;1312 Reino de Kut;1324 Reino de Kut
Ranchi 85.33 23.36|1300 Chefias;1312 Chefias;1324 Chefias
Jabalpur 79.95 23.17|1300 Reino de Gar;1312 Reino de Gar;1324 Reino de Gar
Jagdalpur 82.02 19.08|1300 Reino de Bas;1312 Reino de Bas;1324 Reino de Bas
Jumla 82.18 29.27|1300 Reinos Bai;1312 Reinos Bai;1324 Reinos Bai
Almora 79.66 29.6|1300 Reino de Kum;1312 Reino de Kum;1324 Reino de Kum
Imphal 93.94 24.81|1300 Reino de Man;1312 Reino de Man;1324 Reino de Man
Bangcoc 100.5 13.75|1300 Reino de Ayu;1312 Reino de Ayu;1324 Reino de Ayu
Patani 101.27 6.87|1300 Reino de Ayu/Sultanato de Pat;1312 Reino de Ayu/Sultanato de Pat;1324 Reino de Ayu/Sultanato de Pat
Phnom_Penh 104.92 11.56|1300 Reino do Cam;1312 Reino do Cam;1324 Reino do Cam
Penang 100.33 5.41|1300 Kedah;1312 Kedah;1324 Kedah
Banyuwangi 114.37 -8.22|1300 Reino de Bla;1312 Reino de Bla;1324 Reino de Bla
Naha 127.68 26.21|1300 Reino de Ry/Reino das Ry/Ryukyu;1312 Reino de Ry/Reino das Ry/Ryukyu;1324 Reino de Ry/Reino das Ry/Ryukyu
Murzuq 13.92 25.92|1300 Fezzan;1312 Fezzan;1324 Fezzan
Kilwa 39.51 -8.96|1300 Sultanato de Kil;1312 Sultanato de Kil;1324 Sultanato de Kil
Oió 3.93 7.85|1300 Império de Oió;1312 Império de Oió;1324 Império de Oió
Kano 8.52 12.0|1300 Estados hau;1312 Estados hau;1324 Estados hau
Graaff-Reinet 24.53 -32.25|1300 Povos/Khoi/San;1312 Povos/Khoi/San;1324 Povos/Khoi/San
Chattanooga -85.31 35.05|1300 Reserva/Nação Che;1312 Reserva/Nação Che;1324 Reserva/Nação Che
San_Francisco -122.42 37.77|1300 */-;1312 */-;1324 */-
San_Diego -117.16 32.72|1300 */-;1312 */-;1324 */-
Kingston -76.79 17.97|1300 Jamaica/Índias Ocid;1312 Jamaica/Índias Ocid;1324 Jamaica/Índias Ocid
Sydney 151.21 -33.87|1300 Povos;1312 Povos;1324 Povos
Alice_Springs 133.88 -23.7|1300 Arrernte;1312 Arrernte;1324 Arrernte
Auckland 174.76 -36.85|1300 Nova Zel;1312 Nova Zel;1324 Nova Zel
Honolulu -157.86 21.31|1300 Reino/Reinos/Ilhas Hav;1312 Reino/Reinos/Ilhas Hav;1324 Reino/Reinos/Ilhas Hav
Papeete -149.57 -17.54|1300 Taiti/Reino/Povos;1312 Taiti/Reino/Povos;1324 Taiti/Reino/Povos'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in re.split(r';(?! )',r):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q in('-','*None') if x in('*','-') else q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
