"""Prova do bloco 1225-1249: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades63.py [b63-formas.json]"""
import json,re,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b63-formas.json')); S=[s for s in S if s['y0']<=1885]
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
T='''Paris 2.35 48.86|1225 Reino da Fra;1249 Reino da Fra
Toulouse 1.44 43.6|1225 Condado de Toulouse (Rai;1248 Condado de Toulouse (Rai;1249 Condado de Toulouse (Afo
Carpentras 5.05 44.05|1228 Condado de Toulouse (Rai;1229 Condado Venai;1233 Condado Venai;1234 Condado de Toulouse (Rai
Carcassonne 2.35 43.21|1225 Carcassonne e B;1226 Reino da Fra
Rennes -1.68 48.11|1236 Ducado da Bretanha (Ped;1237 Ducado da Bretanha (Joã
Arras 2.77 50.29|1236 Reino da Fra;1237 Artois
Bordeaux -.58 44.84|1225 Guiena (Ing;1249 Guiena (Ing
Caernarfon -4.27 53.14|1225 Gwynedd (Lly;1239 Gwynedd (Lly;1240 Gwynedd (Daf;1246 Gwynedd (Owa
Aberystwyth -4.08 52.41|1239 Gwynedd (Lly;1240 Reino da Ing
Denbigh -3.42 53.18|1246 Gwynedd (Owa;1247 Reino da Ing
Edimburgo -3.2 55.93|1225 Reino da Esc;1249 Reino da Esc
Viena 16.37 48.21|1229 Áustria e Estíria (Leo;1230 Áustria e Estíria (Fre;1245 Áustria e Estíria (Fre;1246 Ducado da Áustria (dis
Praga 14.42 50.09|1229 Reino da Boêmia (Ota;1230 Reino da Boêmia (Ven
Munique 11.58 48.14|1230 Ducado da Baviera (Luí;1231 Ducado da Baviera (Otã
Erfurt_arredores 10.9 51.1|1246 Landgraviato da Tur;1247 Turíngia e Meissen
Meissen 13.47 51.16|1246 Marca de Meissen;1247 Turíngia e Meissen
Verona 10.99 45.44|1235 Comuna de Verona;1236 Senhorio de Ezz
Pádua 11.88 45.41|1236 Comuna de Pádua;1237 Senhorio de Ezz
Treviso 12.24 45.67|1238 Comuna de Treviso;1239 Treviso (Alb
Palermo 13.36 38.12|1225 Reino da Sicília (Fred;1249 Reino da Sicília (Fred
Leão -5.57 42.6|1229 Reino de Leão;1230 Coroa de Castela
Burgos -3.7 42.34|1229 Reino de Castela;1230 Coroa de Castela
Badajoz -6.97 38.88|1227 Califado Alm;1229 Taifa de Múrcia (Ibn;1230 Coroa de Castela
Córdoba -4.78 37.89|1227 Califado Alm;1228 Taifa de Múrcia (Ibn;1235 Taifa de Múrcia (Ibn;1236 Coroa de Castela
Sevilha -5.99 37.39|1227 Califado Alm;1237 Taifa de Múrcia (Ibn;1238 Sevilha (gov;1247 Sevilha (gov;1248 Coroa de Castela
Jaén -3.79 37.77|1231 Taifa de Múrcia (Ibn;1232 Emirado de Gra;1245 Emirado de Gra;1246 Coroa de Castela
Granada -3.6 37.18|1227 Califado Alm;1237 Taifa de Múrcia (Ibn;1238 Emirado de Gra
Múrcia -1.13 37.99|1237 Taifa de Múrcia (Ibn;1238 Taifa de Múrcia;1242 Taifa de Múrcia;1243 Reino de Múrcia (vas
Valência -.38 39.47|1228 Califado Alm;1229 Taifa de Val;1237 Taifa de Val;1238 Coroa de Aragão
Palma 2.65 39.57|1228 Califado Alm;1229 Coroa de Aragão
Ibiza 1.43 38.91|1234 Califado Alm;1235 Coroa de Aragão
Faro -7.93 37.02|1225 Califado Alm;1248 Taifa de Nie;1249 Reino de Portugal
Beja -7.86 38.01|1227 Califado Alm;1237 Taifa de Nie;1238 Reino de Portugal
Riga 24.11 56.95|1236 Irmãos Liv;1237 Livônia
Tallinn 24.75 59.44|1226 Estônia;1227 Irmãos Liv;1237 Irmãos Liv;1238 Estônia
Hämeenlinna 24.46 61.0|1248 Häme (tav;1249 Reino da Sué
Toruń 18.6 53.01|1230 Mazóvia e Cuj;1231 Estado da Ordem
Bartoszyce 20.81 54.25|1240 Prussianos (clãs;1241 Estado da Ordem;1242 Prussianos (em;1248 Prussianos (em;1249 Estado da Ordem
Kaliningrad 20.51 54.71|1225 Sambianos;1249 Sambianos
Cracóvia 19.94 50.06|1226 Cracóvia e San;1228 Cracóvia (Lad;1231 Cracóvia (Con;1232 Cracóvia (Henrique, o;1238 Cracóvia (Henrique II;1242 Cracóvia (Con;1243 Cracóvia e San
Poznań 16.93 52.41|1228 Grande Polônia (Ladislau I;1229 Grande Polônia (Ladislau O;1239 Grande Polônia (duq;1241 Grande Polônia (Prz
Vilnius 25.28 54.69|1235 Lituânia (duq;1236 Grão-Ducado da Lit
Kiev 30.52 50.45|1225 Principado de Kiev;1239 Principado de Kiev;1240 Principado de Kiev (vas
Pereiaslav 31.45 50.07|1238 Principado de Per;1239 Principado de Kiev
Halych 24.7 49.0|1226 Galícia (Mst;1227 Galícia (And;1230 Galícia e Vol;1231 Galícia (And;1235 Galícia (prí;1238 Galícia e Vol
Vladimir 40.41 56.13|1225 Grão-Principado de Mos;1249 Grão-Principado de Mos
Tver 35.91 56.86|1245 Grão-Principado de Mos;1246 Grão-Principado de Tv
Bolgar 49.05 54.97|1235 Bulgária do Vol;1236 Império Mongol;1241 Império Mongol;1242 Horda de Ouro
Sarai 47.5 47.2|1236 Cumânia;1237 Império Mongol;1241 Império Mongol;1242 Horda de Ouro
Kharkiv 36.23 49.99|1238 Cumânia;1239 Império Mongol;1242 Horda de Ouro
Kecskemét 19.69 46.9|1240 Reino da Hun;1241 Hungria (ocu;1242 Reino da Hun
Cluj 23.6 46.77|1240 Reino da Hun;1241 Hungria (ocu;1242 Reino da Hun
Székesfehérvár 18.41 47.19|1241 Reino da Hun
Tarnovo 25.62 43.08|1240 Império Búlgaro (João;1241 Império Búlgaro (Cal;1246 Império Búlgaro (Mig
Tessalônica 22.94 40.64|1229 Império de Tessalônica (T;1230 Império de Tes;1245 Império de Tes;1246 Império de Nic
Adrianópolis 26.55 41.68|1229 Império de Tessalônica (T;1230 Império Búlgaro (João;1245 Império Búlgaro (Cal;1246 Império de Nic
Skopje 21.43 42.0|1229 Império de Tessalônica (T;1230 Império Búlgaro (João;1246 Império de Nic
Arta 20.99 39.16|1229 Império de Tessalônica (T;1230 Despotado do Épiro
Constantinopla 28.95 41.01|1225 Império Latino;1249 Império Latino (Con
Niceia 29.72 40.43|1225 Império de Nic;1249 Império de Nic
Monemvasia 23.04 36.69|1247 Monemvasia;1248 Principado da Acaia (Guil
Konya 32.48 37.87|1225 Sultanato de Rum;1242 Sultanato de Rum;1243 Sultanato de Rum (vas
Erzincan 39.49 39.75|1227 Mengujekidas;1228 Sultanato de Rum
Erzurum 41.28 39.9|1229 Erzurum (ramo;1230 Sultanato de Rum
Ahlat 42.45 38.75|1229 Aiúbidas da Jaz;1232 Sultanato de Rum;1243 Império Mongol
Hasankeyf 41.41 37.71|1231 Artúquidas de Has;1232 Aiúbidas de Has
Tbilisi 44.79 41.71|1225 Reino da Geó;1226 Império Cor;1229 Império Cor;1230 Reino da Geó
Alepo 37.16 36.2|1225 Aiúbidas de Ale;1249 Aiúbidas de Ale
Damasco 36.3 33.51|1225 Aiúbidas de Dam;1244 Aiúbidas de Dam;1245 Sultanato Aiú
Jerusalém 35.22 31.78|1228 Aiúbidas de Dam;1229 Reino de Jer;1238 Reino de Jer;1239 Emirado de Ker;1241 Reino de Jer;1244 Emirado de Ker
Kerak 35.7 31.18|1228 Aiúbidas de Dam;1229 Emirado de Ker;1249 Sultanato Aiú
Cairo 31.24 30.04|1225 Sultanato Aiú;1249 Sultanato Aiú
Damieta 31.81 31.42|1248 Sultanato Aiú;1249 Damieta
Bagdá 44.37 33.31|1225 Califado Abá;1249 Califado Abá
Erbil 44.01 36.19|1232 Erbil;1233 Califado Abá
Mosul 43.13 36.34|1233 Mosul (zên;1234 Mosul (Badr
Tabriz 46.29 38.08|1225 Império Cor;1230 Império Cor;1231 Império Mongol
Alamut 50.59 36.44|1225 Estado niz;1249 Estado niz
Ghazni 68.42 33.55|1238 Ghazni e Bam;1239 Império Mongol
Herat 62.2 34.35|1244 Império Mongol;1245 Herat
Multan 71.52 30.2|1227 Multan e Uch;1228 Sultanato de Délhi
Délhi 77.2 28.6|1225 Sultanato de Délhi;1249 Sultanato de Délhi
Gwalior 78.17 26.22|1231 Gwalior;1232 Sultanato de Délhi
Ahmedabad 72.58 23.03|1243 Reino Solanki;1244 Reino Vaghela
Polonnaruwa 81.0 7.94|1235 Reino de Pol;1236 Reino de Dam
Hanói 105.83 21.03|1225 Đại Việt (dinastia L;1226 Đại Việt (dinastia T
Sukhothai 99.82 17.01|1237 Império Khm;1238 Reino de Suk
Kaifeng 114.3 34.8|1232 Dinastia Jin;1233 Império Mongol
Xian 108.94 34.26|1230 Dinastia Jin;1231 Império Mongol
Yinchuan 106.27 38.47|1226 Xia Oci;1227 Império Mongol
Hangzhou 120.16 30.25|1225 Dinastia Song;1249 Dinastia Song
Dali 100.23 25.6|1225 Reino de Dali;1249 Reino de Dali
Pyongyang 125.75 39.02|1225 Reino de Gor;1249 Reino de Gor
Fez -5.0 34.03|1247 Califado Alm;1248 Sultanato Mer
Meknès -5.55 33.89|1244 Califado Alm;1245 Sultanato Mer
Marraquexe -7.99 31.63|1225 Califado Alm;1249 Califado Alm
Tlemcen -1.32 34.88|1235 Califado Alm;1236 Reino Zia
Túnis 10.17 36.81|1228 Califado Alm;1229 Reino Haf
Sanaa 44.2 15.35|1228 Iêmen aiú;1229 Sultanato Ras;1248 Sultanato Ras;1249 Imamato
Bamako -8.0 12.64|1234 Império Sos;1235 Império do Mali
Lalibela 39.04 12.03|1225 Reino Zag;1249 Reino Zag
Melnik 23.39 41.52|1227 Ródope;1230 Império Búlgaro (João
Plovdiv 24.75 42.15|1229 Ducado de Fil;1230 Império Búlgaro (João
Divriği 38.12 39.37|1225 Mengujek;1249 Mengujek
Estocolmo 18.07 59.33|1225 Reino da Sué;1237 Reino da Sué;1249 Reino da Sué
Klagenfurt 14.31 46.62|1225 Caríntia e Car;1237 Caríntia e Car;1249 Caríntia e Car
Budapeste 19.04 47.5|1225 Reino da Hun;1237 Reino da Hun;1249 Reino da Hun
Salônica 22.94 40.64|1225 Império de Nic;1237 Império de Nic;1249 Império de Nic
Ioannina 20.85 39.66|1225 Despotado do Épi;1237 Despotado do Épi;1249 Despotado do Épi
Ceuta -5.32 35.89|1225 Ceuta e Tân;1237 Ceuta e Tân;1249 Ceuta e Tân
Tunes 10.17 36.8|1225 Reino Haf;1237 Reino Haf;1249 Reino Haf
Acre 35.08 32.92|1225 Reino de Jer;1237 Reino de Jer;1249 Reino de Jer
Pequim 116.4 39.9|1225 Império Mon;1237 Império Mon;1249 Império Mon
Seul 126.98 37.57|1225 Goryeo;1237 Goryeo;1249 Goryeo
Dambadeniya 80.15 7.37|1225 Reino de Dam;1237 Reino de Dam;1249 Reino de Dam
Bagan 94.87 21.17|1225 Reino de Pag;1237 Reino de Pag;1249 Reino de Pag
Novgorod 31.27 58.52|1225 República de Nov;1237 República de Nov;1249 República de Nov
Innsbruck 11.4 47.27|1225 Tirol (Mei;1237 Tirol (Mei;1249 Tirol (Mei
Fuzhou 119.3 26.08|1225 Dinastia Song;1237 Dinastia Song;1249 Dinastia Song
Warangal 79.6 17.97|1225 Reino Kak;1237 Reino Kak;1249 Reino Kak
Daulatabad 75.21 19.94|1225 Reino Yad;1237 Reino Yad;1249 Reino Yad
Dublin -6.26 53.35|1225 Reino da Ing;1237 Reino da Ing;1249 Reino da Ing
Trenčín 18.04 48.89|1225 Reino da Hun;1237 Reino da Hun;1249 Reino da Hun
Oristano 8.6 39.9|1225 Juizado de Arb;1237 Juizado de Arb;1249 Juizado de Arb
Madurai 78.12 9.92|1225 Reino Pan;1237 Reino Pan;1249 Reino Pan
Calais 1.86 50.95|1225 Reino da Fra;1237 Reino da Fra;1249 Reino da Fra
Abbeville 1.83 50.1|1225 Ponthieu;1237 Ponthieu;1249 Ponthieu
Perpignan 2.9 42.7|1225 Reino de Maiorca;1237 Reino de Maiorca;1249 Reino de Maiorca
Mostar 17.81 43.34|1225 Reino da Sér;1237 Reino da Sér;1249 Reino da Sér
Bursa 29.06 40.18|1225 Império Biz;1237 Império Biz;1249 Império Biz
Płock 19.7 52.55|1225 Ducado da Mas;1237 Ducado da Mas;1249 Ducado da Mas
Lausana_Moudon 6.8 46.67|1225 Baronia de Vaud;1237 Baronia de Vaud;1249 Baronia de Vaud
Bruxelas 4.35 50.85|1225 Ducado de Brabante (Jo;1237 Ducado de Brabante (Jo;1249 Ducado de Brabante (Jo
Świdnica 16.49 50.84|1225 Ducado de Świd;1237 Ducado de Świd;1249 Ducado de Świd
Freiburg 7.85 48.0|1225 Condado de Fre;1237 Condado de Fre;1249 Condado de Fre
Zurique 8.65 47.4|1225 Cidade Livre;1237 Cidade Livre;1249 Cidade Livre
Lüneburg 10.41 53.25|1225 Principado de Lün;1237 Principado de Lün;1249 Principado de Lün
Schwerin 11.41 53.63|1225 Condado de Schw;1237 Condado de Schw;1249 Condado de Schw
Arnsberg 8.08 51.4|1225 Condado de Arn;1237 Condado de Arn;1249 Condado de Arn
Bergen 5.33 60.39|1225 Reino da Noruega (Mag;1237 Reino da Noruega (Mag;1249 Reino da Noruega (Mag
Visby 18.3 57.63|1225 Reino da Suécia;1237 Reino da Suécia;1249 Reino da Suécia
Gênova 8.93 44.41|1225 República de Gên;1237 República de Gên;1249 República de Gên
Pavia 9.16 45.19|1225 Pavia;1237 Pavia;1249 Pavia
Forlì 12.04 44.22|1225 Forlì;1237 Forlì;1249 Forlì
Viterbo 12.11 42.42|1225 Viterbo e;1237 Viterbo e;1249 Viterbo e
Volterra 10.86 43.4|1225 Comuna de Vol;1237 Comuna de Vol;1249 Comuna de Vol
Trieste 13.77 45.65|1225 Comuna de Tri;1237 Comuna de Tri;1249 Comuna de Tri
Barcelona 2.17 41.39|1225 Coroa de Ara;1237 Coroa de Ara;1249 Coroa de Ara
Ronda -5.17 36.74|1225 Sultanato Mer;1237 Sultanato Mer;1249 Sultanato Mer
Vidin 22.87 43.99|1225 Império Búl;1237 Império Búl;1249 Império Búl
Belgrado_Kragujevac 20.92 44.01|1225 Império Sér;1237 Império Sér;1249 Império Sér
Vlorë 19.49 40.47|1225 Império Sér;1237 Império Sér;1249 Império Sér
Edirne 26.55 41.68|1225 Império Biz;1237 Império Biz;1249 Império Biz
Bucareste 26.1 44.43|1225 Principado da Val;1237 Principado da Val;1249 Principado da Val
Suceava 26.25 47.65|1225 Moldávia (mar;1237 Moldávia (mar;1249 Moldávia (mar
Chernihiv 31.29 51.5|1225 Chernigov;1237 Chernigov;1249 Chernigov
Briansk 34.36 53.24|1225 Principado de Bri;1237 Principado de Bri;1249 Principado de Bri
Moscou 37.62 55.75|1225 Grão-Principado de Mos;1237 Grão-Principado de Mos;1249 Grão-Principado de Mos
Azov 39.42 47.11|1225 Horda de Ouro;1237 Horda de Ouro;1249 Horda de Ouro
Urgench 59.14 42.33|1225 Horda de Ouro;1237 Horda de Ouro;1249 Horda de Ouro
Ancara 32.86 39.93|1225 Sultanato de Ere;1237 Sultanato de Ere;1249 Sultanato de Ere
Sis_Kozan 35.81 37.45|1225 Reino Armênio;1237 Reino Armênio;1249 Reino Armênio
Kerman 57.08 30.28|1225 Yazd e;1237 Yazd e;1249 Yazd e
Gorgan 54.43 36.84|1225 Khorasan;1237 Khorasan;1249 Khorasan
Sonargaon_Daca 90.4 23.75|1225 Bengala ori;1237 Bengala ori;1249 Bengala ori
Pandua_Gaur 88.13 24.95|1225 Bengala oci;1237 Bengala oci;1249 Bengala oci
Kanchipuram 79.7 12.83|1225 Tondaim;1237 Tondaim;1249 Tondaim
Thatta 67.92 24.75|1225 Sind (din;1237 Sind (din;1249 Sind (din
Ayutthaya_Suphan 100.12 14.47|1225 Reino de Sup;1237 Reino de Sup;1249 Reino de Sup
Lopburi 100.65 14.8|1225 Reino de Lav;1237 Reino de Lav;1249 Reino de Lav
Pinya_Ava 96.0 21.75|1225 Reino de Pin;1237 Reino de Pin;1249 Reino de Pin
Monywa 95.14 22.11|1225 Reino de Sag;1237 Reino de Sag;1249 Reino de Sag
Lhasa 91.1 29.65|1225 Tibete (Sak;1237 Tibete (Sak;1249 Tibete (Sak
Kaesong 126.55 37.97|1225 Reino de Goryeo;1237 Reino de Goryeo;1249 Reino de Goryeo
Hamhung 127.54 39.92|1225 Império Yuan;1237 Império Yuan;1249 Império Yuan
Trípoli 13.18 32.85|1225 Trípoli (Banu Th;1237 Trípoli (Banu Th;1249 Trípoli (Banu Th
Dongola 30.48 19.17|1225 Makúria;1237 Makúria;1249 Makúria
Timbuctu -3.0 16.77|1225 Império do Mali;1237 Império do Mali;1249 Império do Mali
Tenochtitlan -99.13 19.43|1225 *;1237 *;1249 *
Kunming 102.71 25.04|1225 Império Yuan;1237 Império Yuan;1249 Império Yuan
Brest -4.49 48.39|1225 Brest (Ing;1237 Brest (Ing;1249 Brest (Ing
Besançon_Dole 5.49 47.1|1225 Artois e;1237 Artois e;1249 Artois e
Arnhem 5.91 51.98|1225 Ducado de Gueldres;1237 Ducado de Gueldres;1249 Ducado de Gueldres
Jülich 6.36 50.92|1225 Ducado de Jül;1237 Ducado de Jül;1249 Ducado de Jül
Brno 16.61 49.2|1225 Margraviato da Mor;1237 Margraviato da Mor;1249 Margraviato da Mor
Erfurt_Gota 10.71 50.95|1225 Turíngia e;1237 Turíngia e;1249 Turíngia e
Malmö 13.0 55.6|1225 Castelos;1237 Castelos;1249 Castelos
Lochmaben -3.44 55.13|1225 Reino da Ing;1237 Reino da Ing;1249 Reino da Ing
Belluno 12.21 46.14|1225 Terras dos Hab;1237 Terras dos Hab;1249 Terras dos Hab
Pisa 10.4 43.72|1225 República de Pisa;1237 República de Pisa;1249 República de Pisa
Siena 11.33 43.32|1225 República de Siena;1237 República de Siena;1249 República de Siena
Perugia 12.39 43.11|1225 Comuna de Per;1237 Comuna de Per;1249 Comuna de Per
Corte 9.15 42.31|1225 Córsega;1237 Córsega;1249 Córsega
Nice 7.27 43.7|1225 Condado da Prov;1237 Condado da Prov;1249 Condado da Prov
Varna 27.91 43.21|1225 Despotado da Dob;1237 Despotado da Dob;1249 Despotado da Dob
Sófia 23.32 42.7|1225 Czarado da Bul;1237 Czarado da Bul;1249 Czarado da Bul
Prilep 21.55 41.35|1225 Reino de Pri;1237 Reino de Pri;1249 Reino de Pri
Pristina 21.17 42.67|1225 Terras dos Bra;1237 Terras dos Bra;1249 Terras dos Bra
Kruševac 21.33 43.58|1225 Principado da Sérvia (Laz;1237 Principado da Sérvia (Laz;1249 Principado da Sérvia (Laz
Corfu 19.88 39.6|1225 Reino de Nápoles;1237 Reino de Nápoles;1249 Reino de Nápoles
Kayseri 35.48 38.72|1225 Sultanato de Ere;1237 Sultanato de Ere;1249 Sultanato de Ere
Smolensk 32.05 54.78|1225 Principado de Smo;1237 Principado de Smo;1249 Principado de Smo
Nizhny_Novgorod 44.0 56.32|1225 Principado de Niz;1237 Principado de Niz;1249 Principado de Niz
Astracã_Sarai 47.0 47.2|1225 Horda;1237 Horda;1249 Horda
Sabzevar 57.68 36.21|1225 Sarbad;1237 Sarbad;1249 Sarbad
Goa 73.9 15.4|1225 Sultanato Bah;1237 Sultanato Bah;1249 Sultanato Bah
Yoshino 135.86 34.36|1225 Corte do Sul;1237 Corte do Sul;1249 Corte do Sul
Singapura 103.85 1.29|1225 Reino de Sin;1237 Reino de Sin;1249 Reino de Sin
Rouen 1.1 49.44|1225 Reino da Fra;1237 Reino da Fra;1249 Reino da Fra
Orléans 1.9 47.9|1225 Reino da Fra;1237 Reino da Fra;1249 Reino da Fra
Haia 4.31 52.08|1225 Holanda, Zelândia e Hainaut (W;1237 Holanda, Zelândia e Hainaut (W;1249 Holanda, Zelândia e Hainaut (W
Harlech -4.11 52.86|1225 Reino da Ing;1237 Reino da Ing;1249 Reino da Ing
Wittenberg 12.65 51.87|1225 Eleitorado da Sax;1237 Eleitorado da Sax;1249 Eleitorado da Sax
Dresden 13.74 51.05|1225 Margraviato de Mei;1237 Margraviato de Mei;1249 Margraviato de Mei
Kaunas 23.9 54.9|1225 Grão-Ducado da Lit;1237 Grão-Ducado da Lit;1249 Grão-Ducado da Lit
Udine 13.24 46.06|1225 Patriarcado de Aqu;1237 Patriarcado de Aqu;1249 Patriarcado de Aqu
Malaca 102.25 2.2|1225 Chefias mal;1237 Chefias mal;1249 Chefias mal
Texcoco -98.88 19.51|1225 Acolhuacan;1237 Acolhuacan;1249 Acolhuacan
Sassari 8.56 40.73|1225 Julgado;1237 Julgado;1249 Julgado
Alghero 8.32 40.56|1225 Coroa de Ara;1237 Coroa de Ara;1249 Coroa de Ara
Reims 4.03 49.25|1225 França (Hen;1237 França (Hen;1249 França (Hen
Le_Mans .2 48.0|1225 França (Hen;1237 França (Hen;1249 França (Hen
Amiens 2.3 49.89|1225 França (Hen;1237 França (Hen;1249 França (Hen
Ingolstadt 11.42 48.76|1225 Ducado da Baviera-Ing;1237 Ducado da Baviera-Ing;1249 Ducado da Baviera-Ing
Ravena 12.2 44.42|1225 Senhorio de Rav;1237 Senhorio de Rav;1249 Senhorio de Rav
Krujë 19.79 41.51|1225 Império Oto;1237 Império Oto;1249 Império Oto
İzmir 27.14 38.42|1225 Beilhique de Ayd;1237 Beilhique de Ayd;1249 Beilhique de Ayd
Cazã 49.1 55.79|1225 Horda de;1237 Horda de;1249 Horda de
Baçorá 47.8 30.48|1225 Jalaíridas;1237 Jalaíridas;1249 Jalaíridas
Cuttack 85.88 20.46|1225 Reino dos Gan;1237 Reino dos Gan;1249 Reino dos Gan
Jaffna 80.02 9.67|1225 Reino de Jaf;1237 Reino de Jaf;1249 Reino de Jaf
Mayapan -89.46 20.63|1225 Liga de May;1237 Liga de May;1249 Liga de May
Cusco -71.97 -13.52|1225 Reino de Cus;1237 Reino de Cus;1249 Reino de Cus
Calcídia 23.6 38.46|1225 República de Ven;1237 República de Ven;1249 República de Ven
Mitilene 26.55 39.1|1225 Senhorio de Les;1237 Senhorio de Les;1249 Senhorio de Les
Trebizonda 39.72 41.0|1225 Império de Tre;1237 Império de Tre;1249 Império de Tre
Sinope 35.08 41.97|1225 Beilhique de Can;1237 Beilhique de Can;1249 Beilhique de Can
Alanya 32.0 36.55|1225 Beilhique de Ala;1237 Beilhique de Ala;1249 Beilhique de Ala
Jajce 17.27 44.34|1225 Reino da Bós;1237 Reino da Bós;1249 Reino da Bós
Caffa 35.38 45.03|1225 Gazária;1237 Gazária;1249 Gazária
Mangup 33.81 44.6|1225 Principado de The;1237 Principado de The;1249 Principado de The
Kilia 29.26 45.45|1225 Principado da Val;1237 Principado da Val;1249 Principado da Val
Yaroslavl 39.89 57.63|1225 Principado de Yar;1237 Principado de Yar;1249 Principado de Yar
Rostov 39.41 57.19|1225 Principado de Ros;1237 Principado de Ros;1249 Principado de Ros
Chojnice 17.56 53.7|1225 Estado da Ord;1237 Estado da Ord;1249 Estado da Ord
Malbork 19.03 54.04|1225 Estado da Ord;1237 Estado da Ord;1249 Estado da Ord
Königsberg 20.51 54.71|1225 Estado da Ord;1237 Estado da Ord;1249 Estado da Ord
Celje 15.27 46.23|1225 Condado de Cil;1237 Condado de Cil;1249 Condado de Cil
Kiel 10.13 54.32|1225 Schleswig;1237 Schleswig;1249 Schleswig
Kirkwall -2.96 58.98|1225 Dinamarca;1237 Dinamarca;1249 Dinamarca
Bayonne -1.47 43.49|1225 Guiena;1237 Guiena;1249 Guiena
Auch .58 43.65|1225 Condado de Arm;1237 Condado de Arm;1249 Condado de Arm
Perpinhã 2.9 42.7|1225 Coroa de Ara;1237 Coroa de Ara;1249 Coroa de Ara
Tânger -5.81 35.77|1225 Sultanato Mer;1237 Sultanato Mer;1249 Sultanato Mer
Cesena 12.24 44.14|1225 Senhorio de Ces;1237 Senhorio de Ces;1249 Senhorio de Ces
Famagusta 33.94 35.12|1225 Famagusta;1237 Famagusta;1249 Famagusta
Junagadh 70.46 21.52|1225 Junagadh;1237 Junagadh;1249 Junagadh
Quy Nhơn 109.0 13.85|1225 Champa;1237 Champa;1249 Champa
Taizz 44.02 13.58|1225 Sultanato Ras;1237 Sultanato Ras;1249 Sultanato Ras
Tombuctu -3.0 16.77|1225 Tuaregues;1237 Tuaregues;1249 Tuaregues
Djenné -4.55 13.9|1225 Reino de Dje;1237 Reino de Dje;1249 Reino de Dje
Tlaxcala -98.24 19.32|1225 Tlax;1237 Tlax;1249 Tlax
Breslávia 17.03 51.11|1225 Reino da Boêmia;1237 Reino da Boêmia;1249 Reino da Boêmia
Nancy 6.18 48.69|1225 Ducado da Lorena;1237 Ducado da Lorena;1249 Ducado da Lorena
Toro -5.39 41.52|1225 Coroa de Castela;1237 Coroa de Castela;1249 Coroa de Castela
Nicósia 33.36 35.17|1225 *Reino de Chipre (Lusignan);1237 *Reino de Chipre (Lusignan);1249 *Reino de Chipre (Lusignan)
Vijaya 109.05 13.9|1225 Champa;1237 Champa;1249 Champa
Taraz 71.4 42.9|1225 Mogulistão;1237 Mogulistão;1249 Mogulistão
Oujda -1.9 34.68|1225 Sultanato Merínida;1237 Sultanato Merínida;1249 Sultanato Merínida
Zaqatala 46.65 41.62|1225 Reino da Geórgia;1237 Reino da Geórgia;1249 Reino da Geórgia
Cherdyn 56.48 60.4|1225 Grande Perm;1237 Grande Perm;1249 Grande Perm
Sudak 34.97 44.85|1225 Gazária (colônias genovesas);1237 Gazária (colônias genovesas);1249 Gazária (colônias genovesas)
Balaklava 33.6 44.52|1225 Gazária (colônias genovesas);1237 Gazária (colônias genovesas);1249 Gazária (colônias genovesas)
Kerch 36.47 45.35|1225 Gazária (colônias genovesas);1237 Gazária (colônias genovesas);1249 Gazária (colônias genovesas)
Merv 62.0 37.66|1225 Sultanato Tim;1237 Sultanato Tim;1249 Sultanato Tim
Veliky_Ustyug 46.3 60.76|1225 Ustyug (Dmitri Shemyaka);1237 Ustyug (Dmitri Shemyaka);1249 Ustyug (Dmitri Shemyaka)
Kandahar 65.71 31.61|1225 Sultanato Timúrida de Herat;1237 Sultanato Timúrida de Herat;1249 Sultanato Timúrida de Herat
Bukhara 64.42 39.77|1225 Samarcanda (timúrida Abdullah);1237 Samarcanda (timúrida Abdullah);1249 Samarcanda (timúrida Abdullah)
Tasquente 69.28 41.31|1225 Samarcanda (timúrida Abdullah);1237 Samarcanda (timúrida Abdullah);1249 Samarcanda (timúrida Abdullah)
Hami 93.51 42.83|1225 Mogulistão;1237 Mogulistão;1249 Mogulistão
Tashkent 69.25 41.3|1225 Samarcanda (timúrida Abdullah);1237 Samarcanda (timúrida Abdullah);1249 Samarcanda (timúrida Abdullah)
Bucara 64.42 39.77|1225 Samarcanda (timúrida Abdullah);1237 Samarcanda (timúrida Abdullah);1249 Samarcanda (timúrida Abdullah)
Yverdon 6.64 46.78|1225 Ducado de Saboia;1237 Ducado de Saboia;1249 Ducado de Saboia
Venlo 6.17 51.37|1225 Estado Borgonhês (Filipe, o Bom);1237 Estado Borgonhês (Filipe, o Bom);1249 Estado Borgonhês (Filipe, o Bom)
Bautzen 14.42 51.18|1225 Reino da Boêmia;1237 Reino da Boêmia;1249 Reino da Boêmia
Demak 110.64 -6.89|1225 Império Majapahit;1237 Império Majapahit;1249 Império Majapahit
Antuérpia 4.4 51.22|1225 Estado Borgonhês (Filipe, o Bom);1237 Estado Borgonhês (Filipe, o Bom);1249 Estado Borgonhês (Filipe, o Bom)
Cambrai 3.24 50.18|1225 Estado Borgonhês (Filipe, o Bom);1237 Estado Borgonhês (Filipe, o Bom);1249 Estado Borgonhês (Filipe, o Bom)
Breda_NL 4.78 51.59|1225 Estado Borgonhês (Filipe, o Bom);1237 Estado Borgonhês (Filipe, o Bom);1249 Estado Borgonhês (Filipe, o Bom)
Amsterdã 4.9 52.37|1225 Estado Borgonhês (Filipe, o Bom);1237 Estado Borgonhês (Filipe, o Bom);1249 Estado Borgonhês (Filipe, o Bom)
Semarang 110.42 -7.1|1225 Império Majapahit;1237 Império Majapahit;1249 Império Majapahit
Bergen_op_Zoom 4.29 51.49|1225 Estado Borgonhês (Filipe, o Bom);1237 Estado Borgonhês (Filipe, o Bom);1249 Estado Borgonhês (Filipe, o Bom)
Yogyakarta 110.36 -7.8|1225 Império Majapahit;1237 Império Majapahit;1249 Império Majapahit
Bois-le-Duc 5.3 51.69|1225 Estado Borgonhês (Filipe, o Bom);1237 Estado Borgonhês (Filipe, o Bom);1249 Estado Borgonhês (Filipe, o Bom)
Montmédy 5.37 49.52|1225 Estado Borgonhês (Filipe, o Bom);1237 Estado Borgonhês (Filipe, o Bom);1249 Estado Borgonhês (Filipe, o Bom)
Ypres 2.88 50.85|1225 Estado Borgonhês (Filipe, o Bom);1237 Estado Borgonhês (Filipe, o Bom);1249 Estado Borgonhês (Filipe, o Bom)
Odawara 139.15 35.26|1225 *Japão (xogunato Ashikaga);1237 *Japão (xogunato Ashikaga);1249 *Japão (xogunato Ashikaga)
Van 43.38 38.5|1225 Qara Qoyunlu (Ovelha Negra);1237 Qara Qoyunlu (Ovelha Negra);1249 Qara Qoyunlu (Ovelha Negra)
Mashhad 59.6 36.3|1225 Sultanato Tim;1237 Sultanato Tim;1249 Sultanato Tim
Erevan 44.51 40.18|1225 Qara Qoyunlu (Ovelha Negra);1237 Qara Qoyunlu (Ovelha Negra);1249 Qara Qoyunlu (Ovelha Negra)
Cabul 69.17 34.53|1225 Sultanato Timúrida de Herat;1237 Sultanato Timúrida de Herat;1249 Sultanato Timúrida de Herat
Balkh 66.9 36.76|1225 Sultanato Tim;1237 Sultanato Tim;1249 Sultanato Tim
Samarkand 66.96 39.65|1225 Samarcanda;1237 Samarcanda;1249 Samarcanda
Andijan 72.34 40.78|1225 Samarcanda (timúrida Abdullah);1237 Samarcanda (timúrida Abdullah);1249 Samarcanda (timúrida Abdullah)
Áden 45.03 12.79|1225 Sultanato Rassúlida do Iêmen;1237 Sultanato Rassúlida do Iêmen;1249 Sultanato Rassúlida do Iêmen
Zabid 43.32 14.2|1225 Sultanato Rassúlida do Iêmen;1237 Sultanato Rassúlida do Iêmen;1249 Sultanato Rassúlida do Iêmen
Aden 45.03 12.79|1225 Sultanato Rassúlida do Iêmen;1237 Sultanato Rassúlida do Iêmen;1249 Sultanato Rassúlida do Iêmen
Moca 43.25 13.32|1225 Sultanato Rassúlida do Iêmen;1237 Sultanato Rassúlida do Iêmen;1249 Sultanato Rassúlida do Iêmen
Kirkuk 44.39 35.47|1225 Qara Qoyunlu (Ovelha Negra);1237 Qara Qoyunlu (Ovelha Negra);1249 Qara Qoyunlu (Ovelha Negra)
Erivã 44.51 40.18|1225 Qara Qoyunlu (Ovelha Negra);1237 Qara Qoyunlu (Ovelha Negra);1249 Qara Qoyunlu (Ovelha Negra)
Kapan 46.41 39.2|1225 Qara Qoyunlu (Ovelha Negra);1237 Qara Qoyunlu (Ovelha Negra);1249 Qara Qoyunlu (Ovelha Negra)
Tóquio 139.69 35.69|1225 *Japão (xogunato Ashikaga);1237 *Japão (xogunato Ashikaga);1249 *Japão (xogunato Ashikaga)
Ardabil 48.29 38.25|1225 Qara Qoyunlu (Ovelha Negra);1237 Qara Qoyunlu (Ovelha Negra);1249 Qara Qoyunlu (Ovelha Negra)
Klaipėda 21.13 55.71|1225 Estado da Ordem Teutônica;1237 Estado da Ordem Teutônica;1249 Estado da Ordem Teutônica
Teerã 51.40 35.69|1225 Pérsia central (timúrida Muhammad);1237 Pérsia central (timúrida Muhammad);1249 Pérsia central (timúrida Muhammad)
Hetauda 85.03 27.43|1225 Chefias do Terai central (Nepal);1237 Chefias do Terai central (Nepal);1249 Chefias do Terai central (Nepal)
Saluzzo 7.49 44.65|1225 Marquesado de Sal;1237 Marquesado de Sal;1249 Marquesado de Sal
Shaki 47.17 41.2|1225 Shaki (senhores locais);1237 Shaki (senhores locais);1249 Shaki (senhores locais)
Kediri 112.01 -7.82|1225 Império Majapahit;1237 Império Majapahit;1249 Império Majapahit
Arzila -6.03 35.46|1225 Sultanato Merínida;1237 Sultanato Merínida;1249 Sultanato Merínida
Gifu 136.76 35.42|1225 *Japão (xogunato Ashikaga);1237 *Japão (xogunato Ashikaga);1249 *Japão (xogunato Ashikaga)
Bharatpur 77.49 27.22|1225 Sultanato de Délhi (dinastia Sayyid);1237 Sultanato de Délhi (dinastia Sayyid);1249 Sultanato de Délhi (dinastia Sayyid)
Delhi 77.21 28.65|1225 Sultanato de Délhi (dinastia Sayyid);1237 Sultanato de Délhi (dinastia Sayyid);1249 Sultanato de Délhi (dinastia Sayyid)
Agra 78.02 27.18|1225 Sultanato de Délhi (dinastia Sayyid);1237 Sultanato de Délhi (dinastia Sayyid);1249 Sultanato de Délhi (dinastia Sayyid)
Bareilly 79.42 28.36|1225 Sultanato de Délhi (dinastia Sayyid);1237 Sultanato de Délhi (dinastia Sayyid);1249 Sultanato de Délhi (dinastia Sayyid)
Rampur 79.03 28.81|1225 Sultanato de Délhi (dinastia Sayyid);1237 Sultanato de Délhi (dinastia Sayyid);1249 Sultanato de Délhi (dinastia Sayyid)
Patiala 76.39 30.34|1225 Punjab (Bahlul Lodi);1237 Punjab (Bahlul Lodi);1249 Punjab (Bahlul Lodi)
Surabaya 112.74 -7.26|1225 Império Majapahit;1237 Império Majapahit;1249 Império Majapahit
Pilsen 13.38 49.75|1225 Reino da Boêmia;1237 Reino da Boêmia;1249 Reino da Boêmia
Salé -6.8 34.04|1225 Sultanato Merínida;1237 Sultanato Merínida;1249 Sultanato Merínida
Tétouan -5.4 35.55|1225 Sultanato Merínida;1237 Sultanato Merínida;1249 Sultanato Merínida
Rabat -6.83 34.0|1225 Sultanato Merínida;1237 Sultanato Merínida;1249 Sultanato Merínida
Mehdia -6.65 34.26|1225 Sultanato Merínida;1237 Sultanato Merínida;1249 Sultanato Merínida
Malang 112.63 -7.98|1225 Império Majapahit;1237 Império Majapahit;1249 Império Majapahit
Surabaia 112.7 -7.3|1225 Império Majapahit;1237 Império Majapahit;1249 Império Majapahit
Kulmbach 11.45 50.11|1225 Margraviato de Brandemburgo-Kulm;1237 Margraviato de Brandemburgo-Kulm;1249 Margraviato de Brandemburgo-Kulm
Kyoto 135.77 35.01|1225 *Japão (xogunato Ashikaga);1237 *Japão (xogunato Ashikaga);1249 *Japão (xogunato Ashikaga)
Yamaguchi 131.47 34.18|1225 *Japão (xogunato Ashikaga);1237 *Japão (xogunato Ashikaga);1249 *Japão (xogunato Ashikaga)
Nagoya 136.9 35.18|1225 *Japão (xogunato Ashikaga);1237 *Japão (xogunato Ashikaga);1249 *Japão (xogunato Ashikaga)
Fukui 136.22 36.06|1225 *Japão (xogunato Ashikaga);1237 *Japão (xogunato Ashikaga);1249 *Japão (xogunato Ashikaga)
Shizuoka 138.38 34.98|1225 *Japão (xogunato Ashikaga);1237 *Japão (xogunato Ashikaga);1249 *Japão (xogunato Ashikaga)
Matsue 133.05 35.47|1225 *Japão (xogunato Ashikaga);1237 *Japão (xogunato Ashikaga);1249 *Japão (xogunato Ashikaga)
Moers 6.63 51.45|1225 Condado de Moers;1237 Condado de Moers;1249 Condado de Moers
Bayreuth 11.58 49.95|1225 Margraviato de Brandemburgo-Kulmbach;1237 Margraviato de Brandemburgo-Kulmbach;1249 Margraviato de Brandemburgo-Kulmbach
Elbląg 19.4 54.15|1225 Estado da Ordem Teutônica;1237 Estado da Ordem Teutônica;1249 Estado da Ordem Teutônica
Tobolsk 68.25 58.2|1225 Canato de Tiumen (Abu'l-Khayr);1237 Canato de Tiumen (Abu'l-Khayr);1249 Canato de Tiumen (Abu'l-Khayr)
Kagoshima 130.56 31.6|1225 *Japão (xogunato Ashikaga);1237 *Japão (xogunato Ashikaga);1249 *Japão (xogunato Ashikaga)
Emden 7.21 53.37|1225 Frísia Oriental (casa Cirksena);1237 Frísia Oriental (casa Cirksena);1249 Frísia Oriental (casa Cirksena)
Inverness -4.25 57.47|1225 Senhorio das Ilhas (MacDonald);1237 Senhorio das Ilhas (MacDonald);1249 Senhorio das Ilhas (MacDonald)
Nha_Trang 109.17 12.25|1225 Champa;1237 Champa;1249 Champa
Chittagong 91.83 22.35|1225 Sultanato de Bengala (dinastia Ilyas Sha;1237 Sultanato de Bengala (dinastia Ilyas Sha;1249 Sultanato de Bengala (dinastia Ilyas Sha
Podgorica 19.26 42.44|1225 Despotado da Sérvia;1237 Despotado da Sérvia;1249 Despotado da Sérvia
Turku 22.27 60.45|1225 Reino da Suécia (Carlos Knutsson);1237 Reino da Suécia (Carlos Knutsson);1249 Reino da Suécia (Carlos Knutsson)
Helsinque 24.94 60.17|1225 Reino da Suécia (Carlos Knutsson);1237 Reino da Suécia (Carlos Knutsson);1249 Reino da Suécia (Carlos Knutsson)
Savonlinna 28.88 61.87|1225 Reino da Suécia (Carlos Knutsson);1237 Reino da Suécia (Carlos Knutsson);1249 Reino da Suécia (Carlos Knutsson)
Kragujevac 20.92 44.02|1225 Despotado da Sérvia;1237 Despotado da Sérvia;1249 Despotado da Sérvia
Petropavl 69.15 54.0|1225 Canato Uzbeque (Abu'l-Khayr);1237 Canato Uzbeque (Abu'l-Khayr);1249 Canato Uzbeque (Abu'l-Khayr)
Aktobe 57.2 50.28|1225 Canato Uzbeque (Abu'l-Khayr);1237 Canato Uzbeque (Abu'l-Khayr);1249 Canato Uzbeque (Abu'l-Khayr)
Kyzylorda 65.5 44.85|1225 Canato Uzbeque (Abu'l-Khayr);1237 Canato Uzbeque (Abu'l-Khayr);1249 Canato Uzbeque (Abu'l-Khayr)
Baikonur 63.38 45.98|1225 Canato Uzbeque (Abu'l-Khayr);1237 Canato Uzbeque (Abu'l-Khayr);1249 Canato Uzbeque (Abu'l-Khayr)
Istambul 28.98 41.01|1225 Império Bizantino;1237 Império Bizantino;1249 Império Bizantino
Kutaisi 42.7 42.25|1225 Reino da Geórgia;1237 Reino da Geórgia;1249 Reino da Geórgia
Jolo 121.0 6.05|1225 *Reinos e sultanatos locais;1237 *Reinos e sultanatos locais;1249 *Reinos e sultanatos locais
Vyatka 49.66 58.6|1225 Terra de Vya;1237 Terra de Vya;1249 Terra de Vya
Pskov 28.33 57.82|1225 República de Psk;1237 República de Psk;1249 República de Psk
Riazã 39.72 54.62|1225 Grão-Principado de Ria;1237 Grão-Principado de Ria;1249 Grão-Principado de Ria
Akkerman 30.35 46.2|1225 Principado da Mol;1237 Principado da Mol;1249 Principado da Mol
Lienz 12.77 46.83|1225 Condado de Gor;1237 Condado de Gor;1249 Condado de Gor
Buda 19.04 47.5|1225 Reino da Hun;1237 Reino da Hun;1249 Reino da Hun
Stuttgart 9.18 48.78|1225 Condado de Wür;1237 Condado de Wür;1249 Condado de Wür
Islay -6.2 55.75|1225 Senhorio das;1237 Senhorio das;1249 Senhorio das
Aix 5.45 43.53|1225 Condado da Pro;1237 Condado da Pro;1249 Condado da Pro
Saragoça -0.88 41.65|1225 Coroa de Ara;1237 Coroa de Ara;1249 Coroa de Ara
Málaga -4.42 36.72|1225 Emirado de Gra;1237 Emirado de Gra;1249 Emirado de Gra
Las Palmas -15.45 28.1|1225 Canárias (gua;1237 Canárias (gua;1249 Canárias (gua
Tenerife -16.55 28.35|1225 Canárias (gua;1237 Canárias (gua;1249 Canárias (gua
Cremona 10.02 45.13|1225 Ducado de Milão (Sfo;1237 Ducado de Milão (Sfo;1249 Ducado de Milão (Sfo
Rovigo 11.79 45.07|1225 Ducado de;1237 Ducado de;1249 Ducado de
Rimini 12.57 44.06|1225 Senhorio de Rim;1237 Senhorio de Rim;1249 Senhorio de Rim
Otranto 18.49 40.15|1225 Reino de Náp;1237 Reino de Náp;1249 Reino de Náp
Lepanto 21.83 38.39|1225 República de Ven;1237 República de Ven;1249 República de Ven
Modon 21.7 36.85|1225 República de Ven;1237 República de Ven;1249 República de Ven
Cefalônia 20.55 38.2|1225 Condado Pal;1237 Condado Pal;1249 Condado Pal
Shkodër 19.51 42.07|1225 República de Ven;1237 República de Ven;1249 República de Ven
Cetinje 18.92 42.39|1225 Principado da Zet;1237 Principado da Zet;1249 Principado da Zet
Kashgar 75.99 39.47|1225 Mogul;1237 Mogul;1249 Mogul
Jaunpur 82.68 25.75|1225 Sultanato de Jau;1237 Sultanato de Jau;1249 Sultanato de Jau
Bidar 77.52 17.91|1225 Sultanato Bah;1237 Sultanato Bah;1249 Sultanato Bah
Champaner 73.53 22.48|1225 Reino de Cham;1237 Reino de Cham;1249 Reino de Cham
Catmandu 85.32 27.71|1225 Reino Mal;1237 Reino Mal;1249 Reino Mal
Songhai 0.04 16.27|1225 Império Son;1237 Império Son;1249 Império Son
Tenochtitlán -99.13 19.43|1225 Império Ast;1237 Império Ast;1249 Império Ast
Bishkek 74.6 42.87|1225 Mogulistão;1237 Mogulistão;1249 Mogulistão
Yining 81.3 43.9|1225 Mogulistão;1237 Mogulistão;1249 Mogulistão
Derbent 48.29 42.06|1225 Xirvan;1237 Xirvan;1249 Xirvan
Leeuwarden 5.8 53.2|1225 Frísia (com;1237 Frísia (com;1249 Frísia (com
Cetinje 18.92 42.39|1225 Principado da Zeta;1237 Principado da Zeta;1249 Principado da Zeta
Samarinda 117.1 -0.5|1225 Reino de Kutai;1237 Reino de Kutai;1249 Reino de Kutai
Vladikavkaz 44.68 43.02|1225 Ossétia;1237 Ossétia;1249 Ossétia
Makhachkala 47.4 42.98|1225 Chechênia e Dag;1237 Chechênia e Dag;1249 Chechênia e Dag
Chania 24.02 35.5|1225 República de Veneza;1237 República de Veneza;1249 República de Veneza
Heraklion 25.14 35.33|1225 República de Veneza;1237 República de Veneza;1249 República de Veneza
Marib 45.32 15.46|1225 Tribos árabes;1237 Tribos árabes;1249 Tribos árabes
Voznesensk 31.33 47.57|1225 Campos Selvagens;1237 Campos Selvagens;1249 Campos Selvagens
Artvin 41.82 41.18|1225 Atabegado de Samtskhe;1237 Atabegado de Samtskhe;1249 Atabegado de Samtskhe
Batumi 41.68 41.62|1225 Principado da Gúria;1237 Principado da Gúria;1249 Principado da Gúria
Perm 56.25 58.0|1225 Bashkíria;1237 Bashkíria;1249 Bashkíria
Taghaza -5.0 23.6|1225 Tribos mouras;1237 Tribos mouras;1249 Tribos mouras
Finale 8.34 44.17|1225 Marquesado de Finale;1237 Marquesado de Finale;1249 Marquesado de Finale
Stavropol 42.0 45.05|1225 Grande Horda;1237 Grande Horda;1249 Grande Horda
Bela 66.3 26.23|1225 Chefias brahuis;1237 Chefias brahuis;1249 Chefias brahuis
Messina 15.55 38.19|1225 Coroa de Ara;1237 Coroa de Ara;1249 Coroa de Ara
Trapani 12.55 38.0|1225 Coroa de Ara;1237 Coroa de Ara;1249 Coroa de Ara
Bakhchisarai 33.86 44.75|1225 Canato da Cri;1237 Canato da Cri;1249 Canato da Cri
Budva 18.86 42.3|1225 República de Ven;1237 República de Ven;1249 República de Ven
Pau -0.37 43.3|1225 Béarn;1237 Béarn;1249 Béarn
Saint-Jean-Pied-de-Port -1.24 43.16|1225 Reino de Navarra;1237 Reino de Navarra;1249 Reino de Navarra
Brindisi 17.94 40.63|1225 Reino de Nápoles (dinastia de Aragão);1237 Reino de Nápoles (dinastia de Aragão);1249 Reino de Nápoles (dinastia de Aragão)
Patna 85.14 25.59|1225 Sultanato de Jaunpur (Sharqi);1237 Sultanato de Jaunpur (Sharqi);1249 Sultanato de Jaunpur (Sharqi)
Guwahati 91.74 26.14|1225 Reino de Kamata (Khen);1237 Reino de Kamata (Khen);1249 Reino de Kamata (Khen)
Mortara 8.74 45.25|1225 Ducado de Milão (Sforza);1237 Ducado de Milão (Sforza);1249 Ducado de Milão (Sforza)
Alessandria 8.61 44.91|1225 Ducado de Milão (Sforza);1237 Ducado de Milão (Sforza);1249 Ducado de Milão (Sforza)
Novara 8.62 45.45|1225 Ducado de Milão (Sforza);1237 Ducado de Milão (Sforza);1249 Ducado de Milão (Sforza)
Vigevano 8.86 45.32|1225 Ducado de Milão (Sforza);1237 Ducado de Milão (Sforza);1249 Ducado de Milão (Sforza)
Cooch_Behar 89.45 26.32|1225 Reino de Kamata (Khen);1237 Reino de Kamata (Khen);1249 Reino de Kamata (Khen)
Sondrio 9.87 46.17|1225 Ducado de Milão (Sforza);1237 Ducado de Milão (Sforza);1249 Ducado de Milão (Sforza)
Hyderabad 78.47 17.38|1225 Sultanato Bahmânida;1237 Sultanato Bahmânida;1249 Sultanato Bahmânida
Hyderabad_Decão 78.47 17.38|1225 Sultanato Bahmânida;1237 Sultanato Bahmânida;1249 Sultanato Bahmânida
Bari 16.87 41.1|1225 Reino de Nápoles (dinastia de Aragão);1237 Reino de Nápoles (dinastia de Aragão);1249 Reino de Nápoles (dinastia de Aragão)
La_Valletta 14.43 35.89|1225 Coroa de Aragão;1237 Coroa de Aragão;1249 Coroa de Aragão
Weimar 11.33 50.98|1225 Landgraviato da Turíngia (Guilherme III);1237 Landgraviato da Turíngia (Guilherme III);1249 Landgraviato da Turíngia (Guilherme III)
Dhaka 90.41 23.81|1225 Sultanato de Bengala (dinastia Ilyas Sha;1237 Sultanato de Bengala (dinastia Ilyas Sha;1249 Sultanato de Bengala (dinastia Ilyas Sha
Dhaka_Gaur 88.14 25.0|1225 Sultanato de Bengala (dinastia Ilyas Sha;1237 Sultanato de Bengala (dinastia Ilyas Sha;1249 Sultanato de Bengala (dinastia Ilyas Sha
Daca 90.41 23.81|1225 Sultanato de Bengala (dinastia Ilyas Sha;1237 Sultanato de Bengala (dinastia Ilyas Sha;1249 Sultanato de Bengala (dinastia Ilyas Sha
Hooghly 88.39 22.9|1225 Sultanato de Bengala (dinastia Ilyas Sha;1237 Sultanato de Bengala (dinastia Ilyas Sha;1249 Sultanato de Bengala (dinastia Ilyas Sha
Prome 95.22 18.82|1225 Reino de Ava;1237 Reino de Ava;1249 Reino de Ava
Murshidabad 88.27 24.18|1225 Sultanato de Bengala (dinastia Ilyas Sha;1237 Sultanato de Bengala (dinastia Ilyas Sha;1249 Sultanato de Bengala (dinastia Ilyas Sha
Midnapore 87.32 22.42|1225 Sultanato de Bengala (dinastia Ilyas Sha;1237 Sultanato de Bengala (dinastia Ilyas Sha;1249 Sultanato de Bengala (dinastia Ilyas Sha
Altenburg 12.43 50.99|1225 Landgraviato da Turíngia (Guilherme III);1237 Landgraviato da Turíngia (Guilherme III);1249 Landgraviato da Turíngia (Guilherme III)
Gota 10.7 50.95|1225 Landgraviato da Turíngia (Guilherme III);1237 Landgraviato da Turíngia (Guilherme III);1249 Landgraviato da Turíngia (Guilherme III)
Farrukhabad 79.58 27.40|1225 Sultanato de Jaunpur (Sharqi);1237 Sultanato de Jaunpur (Sharqi);1249 Sultanato de Jaunpur (Sharqi)
Lucknow 80.95 26.85|1225 Sultanato de Jaunpur (Sharqi);1237 Sultanato de Jaunpur (Sharqi);1249 Sultanato de Jaunpur (Sharqi)
Benares 82.97 25.32|1225 Sultanato de Jaunpur (Sharqi);1237 Sultanato de Jaunpur (Sharqi);1249 Sultanato de Jaunpur (Sharqi)
Varanasi 83.0 25.32|1225 Sultanato de Jaunpur (Sharqi);1237 Sultanato de Jaunpur (Sharqi);1249 Sultanato de Jaunpur (Sharqi)
Dorogobuzh 33.3 54.91|1225 Grão-Ducado da Lituânia;1237 Grão-Ducado da Lituânia;1249 Grão-Ducado da Lituânia
Starodub 32.77 52.59|1225 Grão-Ducado da Lituânia;1237 Grão-Ducado da Lituânia;1249 Grão-Ducado da Lituânia
Baturyn 32.88 51.34|1225 Grão-Ducado da Lituânia;1237 Grão-Ducado da Lituânia;1249 Grão-Ducado da Lituânia
Hlukhiv 33.91 51.68|1225 Grão-Ducado da Lituânia;1237 Grão-Ducado da Lituânia;1249 Grão-Ducado da Lituânia
São_Petersburgo 30.35 59.93|1225 República de Novgorod;1237 República de Novgorod;1249 República de Novgorod
Merano 11.16 46.67|1225 Tirol e Áustria Anterior (Sigismundo);1237 Tirol e Áustria Anterior (Sigismundo);1249 Tirol e Áustria Anterior (Sigismundo)
Ahmadnagar 74.74 19.1|1225 Sultanato Bahmânida;1237 Sultanato Bahmânida;1249 Sultanato Bahmânida
Kuwait 47.98 29.37|1225 Costa do Cuaite (tribos árabes);1237 Costa do Cuaite (tribos árabes);1249 Costa do Cuaite (tribos árabes)
Port_of_Spain -61.51 10.65|1225 Povos indígenas;1237 Povos indígenas;1249 Povos indígenas
Cirebon 108.56 -6.71|1225 Reino da Sunda (Pajajaran);1237 Reino da Sunda (Pajajaran);1249 Reino da Sunda (Pajajaran)
Port-de-Paix -72.83 19.92|1225 Hispaniola (cacicados taínos);1237 Hispaniola (cacicados taínos);1249 Hispaniola (cacicados taínos)
Cap-Haïtien -72.2 19.76|1225 Hispaniola (cacicados taínos);1237 Hispaniola (cacicados taínos);1249 Hispaniola (cacicados taínos)
Porto_Príncipe -72.34 18.54|1225 Hispaniola (cacicados taínos);1237 Hispaniola (cacicados taínos);1249 Hispaniola (cacicados taínos)
Pune 73.86 18.52|1225 Sultanato Bahmânida;1237 Sultanato Bahmânida;1249 Sultanato Bahmânida
Nashik 73.79 20.0|1225 Sultanato Bahmânida;1237 Sultanato Bahmânida;1249 Sultanato Bahmânida
Raigad 73.44 18.23|1225 Sultanato Bahmânida;1237 Sultanato Bahmânida;1249 Sultanato Bahmânida
Porto_Longone 10.4 42.77|1225 Coroa de Aragão;1237 Coroa de Aragão;1249 Coroa de Aragão
Golmud 94.9 36.4|1225 Kokonor (tibetanos e mongóis locais);1237 Kokonor (tibetanos e mongóis locais);1249 Kokonor (tibetanos e mongóis locais)
Lefkada 20.7 38.75|1225 Condado Palatino de Cefalônia e Zacinto ;1237 Condado Palatino de Cefalônia e Zacinto ;1249 Condado Palatino de Cefalônia e Zacinto 
Urga 106.9 47.92|1225 Yuan do Norte (mongóis do norte);1237 Yuan do Norte (mongóis do norte);1249 Yuan do Norte (mongóis do norte)
Madri -3.7 40.42|1225 Coroa de Castela;1237 Coroa de Castela;1249 Coroa de Castela
Lêucade 20.7 38.83|1225 Condado Palatino de Cefalônia e Zacinto ;1237 Condado Palatino de Cefalônia e Zacinto ;1249 Condado Palatino de Cefalônia e Zacinto 
Mahón 4.26 39.88|1225 Coroa de Aragão;1237 Coroa de Aragão;1249 Coroa de Aragão
Orbetello 11.21 42.46|1225 Coroa de Aragão;1237 Coroa de Aragão;1249 Coroa de Aragão
Imotski 17.21 43.45|1225 Reino da Hungria;1237 Reino da Hungria;1249 Reino da Hungria
San_Sebastián -1.98 43.32|1225 Coroa de Castela;1237 Coroa de Castela;1249 Coroa de Castela
Sambalpur 83.97 21.47|1225 Reino de Patna (chauhans);1237 Reino de Patna (chauhans);1249 Reino de Patna (chauhans)
Balangir 83.49 20.72|1225 Reino de Patna (chauhans);1237 Reino de Patna (chauhans);1249 Reino de Patna (chauhans)
Nsawam -0.35 5.81|1225 Acãs de Akwamu (chefias);1237 Acãs de Akwamu (chefias);1249 Acãs de Akwamu (chefias)
Nagpur 79.09 21.15|1225 Chefias gonds de Deogarh;1237 Chefias gonds de Deogarh;1249 Chefias gonds de Deogarh
Katmandu 85.32 27.71|1225 Reino Malla (Yaksha Malla);1237 Reino Malla (Yaksha Malla);1249 Reino Malla (Yaksha Malla)
Kherson 32.61 46.64|1225 Campos Selvagens (estepe);1237 Campos Selvagens (estepe);1249 Campos Selvagens (estepe)
Santo_Domingo -69.9 18.48|1225 Hispaniola (cacicados taínos);1237 Hispaniola (cacicados taínos);1249 Hispaniola (cacicados taínos)
Varsóvia 21.01 52.23|1225 Ducado da Mas;1237 Ducado da Mas;1249 Ducado da Mas
Durazzo 19.46 41.33|1225 República de Ven;1237 República de Ven;1249 República de Ven
Faenza 11.88 44.29|1225 Faenza;1237 Faenza;1249 Faenza
Módena 10.93 44.65|1225 Ducado de;1237 Ducado de;1249 Ducado de
Pamplona -1.64 42.81|1225 Reino de Nav;1237 Reino de Nav;1249 Reino de Nav
Tournai 3.39 50.61|1225 Reino da França;1237 Reino da França;1249 Reino da França
Groninga 6.57 53.22|1225 Groninga e;1237 Groninga e;1249 Groninga e
Utrecht 5.12 52.09|1225 Principado-Bispado de Utr;1237 Principado-Bispado de Utr;1249 Principado-Bispado de Utr
Basileia 7.59 47.55|1225 Cidade Livre;1237 Cidade Livre;1249 Cidade Livre
Lugano 8.95 46.01|1225 Ducado de Milão;1237 Ducado de Milão;1249 Ducado de Milão
Kufstein 12.17 47.58|1225 Ducado da Baviera-Lan;1237 Ducado da Baviera-Lan;1249 Ducado da Baviera-Lan
Cleves 6.14 51.79|1225 Ducado de Cle;1237 Ducado de Cle;1249 Ducado de Cle
Düsseldorf 6.78 51.23|1225 Ducados de Jülich e;1237 Ducados de Jülich e;1249 Ducados de Jülich e
Marrakech -7.99 31.63|1225 Emirado de Mar;1237 Emirado de Mar;1249 Emirado de Mar
Orã -0.64 35.7|1225 Reino Zia;1237 Reino Zia;1249 Reino Zia
Constantina 6.61 36.36|1225 Reino Haf;1237 Reino Haf;1249 Reino Haf
Meca 39.83 21.42|1225 Xerifado de Meca (vas;1237 Xerifado de Meca (vas;1249 Xerifado de Meca (vas
Maraş 36.93 37.58|1225 Beilhique de Dul;1237 Beilhique de Dul;1249 Beilhique de Dul
Adana 35.32 37.0|1225 Beilhique de Ram;1237 Beilhique de Ram;1249 Beilhique de Ram
Diyarbakır 40.24 37.91|1225 Confederação Aq;1237 Confederação Aq;1249 Confederação Aq
Sari 53.06 36.57|1225 Principados do Cás;1237 Principados do Cás;1249 Principados do Cás
Turfan 89.18 42.95|1225 Mogulistão;1237 Mogulistão;1249 Mogulistão
Astracã 48.03 46.35|1225 Grande Horda;1237 Grande Horda;1249 Grande Horda
Chanderi 78.14 24.71|1225 Sultanato de Mal;1237 Sultanato de Mal;1249 Sultanato de Mal
Mandu 75.4 22.36|1225 Sultanato de Mal;1237 Sultanato de Mal;1249 Sultanato de Mal
Golconda 78.4 17.38|1225 Sultanato Bah;1237 Sultanato Bah;1249 Sultanato Bah
Sadiya 95.67 27.83|1225 Reino Chu;1237 Reino Chu;1249 Reino Chu
Kalutara 79.96 6.58|1225 Reino de Kotte;1237 Reino de Kotte;1249 Reino de Kotte
Ratnapura 80.4 6.68|1225 Reino de Kotte;1237 Reino de Kotte;1249 Reino de Kotte
Toungoo 96.43 18.94|1225 Reino de Ava;1237 Reino de Ava;1249 Reino de Ava
Pegu 96.48 17.34|1225 Reino de Han;1237 Reino de Han;1249 Reino de Han
Johor Bahru 103.74 1.5|1225 Sultanato de Mal;1237 Sultanato de Mal;1249 Sultanato de Mal
Pasai 97.15 5.1|1225 Reinos do nor;1237 Reinos do nor;1249 Reinos do nor
Muscat 58.55 23.55|1225 Reino de Orm;1237 Reino de Orm;1249 Reino de Orm
Manama 50.55 26.15|1225 Bahrein (Sul;1237 Bahrein (Sul;1249 Bahrein (Sul
Saná 44.2 15.35|1225 Imamato;1237 Imamato;1249 Imamato
Soba 32.68 15.52|1225 Reino de Aló;1237 Reino de Aló;1249 Reino de Aló
Tzintzuntzan -101.58 19.63|1225 Reino Pur;1237 Reino Pur;1249 Reino Pur
Mérida (T'hó) -89.62 20.97|1225 Chakán;1237 Chakán;1249 Chakán
Chichén -88.57 20.68|1225 Cupul;1237 Cupul;1249 Cupul
Chetumal -88.3 18.5|1225 Chetumal;1237 Chetumal;1249 Chetumal
Quito -78.51 -0.22|1225 Império Inca;1237 Império Inca;1249 Império Inca
Lima -77.03 -12.05|1225 Império Inca;1237 Império Inca;1249 Império Inca
Camerino 13.07 43.14|1225 Senhorio de Camerino;1237 Senhorio de Camerino;1249 Senhorio de Camerino
Raigama 80.1 6.7|1225 Reino de Kotte;1237 Reino de Kotte;1249 Reino de Kotte
Cidade_do_México -99.13 19.43|1225 Império Asteca;1237 Império Asteca;1249 Império Asteca
Guatemala -90.73 14.56|1225 América Central (estados maias e outros ;1237 América Central (estados maias e outros ;1249 América Central (estados maias e outros 
Santa_Marta -74.2 11.23|1225 Kogui/Kaggabba;1237 Kogui/Kaggabba;1249 Kogui/Kaggabba
Panamá -79.52 8.98|1225 Povos indígenas;1237 Povos indígenas;1249 Povos indígenas
Taungu 96.43 18.94|1225 Reino de Ava;1237 Reino de Ava;1249 Reino de Ava
Agadir -9.55 30.42|1225 Chefias do Sus;1237 Chefias do Sus;1249 Chefias do Sus
Sana 44.21 15.35|1225 Imamato zaidita do Iêmen;1237 Imamato zaidita do Iêmen;1249 Imamato zaidita do Iêmen
Providência -81.37 13.35|1225 Muíscas e outros povos indígenas;1237 Muíscas e outros povos indígenas;1249 Muíscas e outros povos indígenas
Siak 102.05 0.8|1225 Sultanato de Malaca;1237 Sultanato de Malaca;1249 Sultanato de Malaca
Orenburg 55.1 51.77|1225 Grande Horda Nogai;1237 Grande Horda Nogai;1249 Grande Horda Nogai
Kuala_Selangor 101.28 3.33|1225 Sultanato de Malaca;1237 Sultanato de Malaca;1249 Sultanato de Malaca
Roatán -86.53 16.33|1225 América Central (estados maias e outros ;1237 América Central (estados maias e outros ;1249 América Central (estados maias e outros 
Bejaia 5.07 36.75|1225 Reino Haféssida de Túnis;1237 Reino Haféssida de Túnis;1249 Reino Haféssida de Túnis
Galle 80.22 6.06|1225 Reino de Kotte;1237 Reino de Kotte;1249 Reino de Kotte
Hyderabad-Sind 68.37 25.39|1225 Sind (dinastia Samma);1237 Sind (dinastia Samma);1249 Sind (dinastia Samma)
Ormuz 56.46 27.09|1225 Reino de Ormuz;1237 Reino de Ormuz;1249 Reino de Ormuz
Mossuril 40.6 -14.95|1225 Povos bantos;1237 Povos bantos;1249 Povos bantos
Marraquexe_45 -7.99 31.63|1225 Emirado de Marraquexe (Hintata);1237 Emirado de Marraquexe (Hintata);1249 Emirado de Marraquexe (Hintata)
Sulzbach 11.75 49.5|1225 Ducado da Baviera-Landshut;1237 Ducado da Baviera-Landshut;1249 Ducado da Baviera-Landshut
Elista 44.27 46.31|1225 Grande Horda;1237 Grande Horda;1249 Grande Horda
Mascate 58.55 23.6|1225 Reino de Ormuz;1237 Reino de Ormuz;1249 Reino de Ormuz
Kingston_Jamaica -76.8 18.02|1225 Jamaica (taínos);1237 Jamaica (taínos);1249 Jamaica (taínos)
Skradin 15.93 43.82|1225 Reino da Hungria;1237 Reino da Hungria;1249 Reino da Hungria
Neuburg 11.18 48.73|1225 Ducado da Baviera-Landshut;1237 Ducado da Baviera-Landshut;1249 Ducado da Baviera-Landshut
Cochim 76.26 9.95|1225 Reino de Cochim;1237 Reino de Cochim;1249 Reino de Cochim
Quilon 76.6 8.9|1225 Principados do centro do Kerala (Kayamku;1237 Principados do centro do Kerala (Kayamku;1249 Principados do centro do Kerala (Kayamku
Pungo_Andongo 15.58 -9.67|1225 Povos bantos;1237 Povos bantos;1249 Povos bantos
São_Tomé_de_Meliapor 80.25 13.02|1225 Império de Vijayanagara;1237 Império de Vijayanagara;1249 Império de Vijayanagara
Nojpetén -89.89 16.93|1225 América Central (estados maias e outros ;1237 América Central (estados maias e outros ;1249 América Central (estados maias e outros 
Machilipatnam 81.14 16.19|1225 Reino de Orissa (Gajapati);1237 Reino de Orissa (Gajapati);1249 Reino de Orissa (Gajapati)
Rasht 49.58 37.28|1225 Principados do Cáspio (Gilan e Mazandara;1237 Principados do Cáspio (Gilan e Mazandara;1249 Principados do Cáspio (Gilan e Mazandara
Ouidah 2.09 6.4|1225 Chefias huedás (Savi);1237 Chefias huedás (Savi);1249 Chefias huedás (Savi)
Tiberíades 35.53 32.79|1225 Sultanato Mameluco;1237 Sultanato Mameluco;1249 Sultanato Mameluco
Haifa 34.99 32.82|1225 Sultanato Mameluco;1237 Sultanato Mameluco;1249 Sultanato Mameluco
Girga 31.89 26.34|1225 Sultanato Mameluco;1237 Sultanato Mameluco;1249 Sultanato Mameluco
Mulhouse 7.34 47.75|1225 Cidade Livre Imperial de Mulhouse;1237 Cidade Livre Imperial de Mulhouse;1249 Cidade Livre Imperial de Mulhouse
El_Jadida -8.5 33.25|1225 Emirado de Marraquexe (Hintata);1237 Emirado de Marraquexe (Hintata);1249 Emirado de Marraquexe (Hintata)
Sennar 33.57 13.55|1225 Reino de Alódia (Soba);1237 Reino de Alódia (Soba);1249 Reino de Alódia (Soba)
El_Obeid 30.22 13.18|1225 Reino de Alódia (Soba);1237 Reino de Alódia (Soba);1249 Reino de Alódia (Soba)
Bratislava 17.11 48.15|1225 Reino da Hun;1237 Reino da Hun;1249 Reino da Hun
Zagreb 15.98 45.81|1225 Reino da Hun;1237 Reino da Hun;1249 Reino da Hun
Bender 29.48 46.83|1225 Principado da Mol;1237 Principado da Mol;1249 Principado da Mol
Náuplia 22.8 37.57|1225 República de Ven;1237 República de Ven;1249 República de Ven
Naxos 25.45 37.07|1225 Ducado de Naxos;1237 Ducado de Naxos;1249 Ducado de Naxos
Florença 11.26 43.77|1225 República de Flo;1237 República de Flo;1249 República de Flo
Casale 8.45 45.13|1225 Marquesado de Mon;1237 Marquesado de Mon;1249 Marquesado de Mon
Mântua 10.79 45.16|1225 Marquesado de Mân;1237 Marquesado de Mân;1249 Marquesado de Mân
Chambéry 5.92 45.57|1225 Ducado de Sab;1237 Ducado de Sab;1249 Ducado de Sab
Lausanne 6.63 46.52|1225 Principado-Bispado de Lau;1237 Principado-Bispado de Lau;1249 Principado-Bispado de Lau
Genebra 6.14 46.2|1225 Principado-Bispado de Gen;1237 Principado-Bispado de Gen;1249 Principado-Bispado de Gen
Nantes -1.55 47.22|1225 Ducado da Bre;1237 Ducado da Bre;1249 Ducado da Bre
Constança 9.18 47.685|1225 Cidade Livre Imperial de Con;1237 Cidade Livre Imperial de Con;1249 Cidade Livre Imperial de Con
Shamakhi 48.64 40.63|1225 Xirvan;1237 Xirvan;1249 Xirvan
Gaur 88.13 24.87|1225 Sultanato de Bengala;1237 Sultanato de Bengala;1249 Sultanato de Bengala
Hampi 76.46 15.34|1225 Império de Vij;1237 Império de Vij;1249 Império de Vij
Ava 95.98 21.86|1225 Reino de Ava;1237 Reino de Ava;1249 Reino de Ava
Montevidéu -56.1 -34.7|1225 Charruas;1237 Charruas;1249 Charruas
Corrientes -58.7 -27.6|1225 Charruas;1237 Charruas;1249 Charruas
Salto -57.5 -31.4|1225 Charruas;1237 Charruas;1249 Charruas
Pinerolo 7.33 44.88|1225 Ducado de Saboia;1237 Ducado de Saboia;1249 Ducado de Saboia
Gex 6.06 46.33|1225 Ducado de Saboia;1237 Ducado de Saboia;1249 Ducado de Saboia
Thonon 6.48 46.37|1225 Ducado de Saboia;1237 Ducado de Saboia;1249 Ducado de Saboia
Szigetvár 17.8 46.05|1225 Reino da Hungria;1237 Reino da Hungria;1249 Reino da Hungria
La_Goleta 10.305 36.818|1225 Reino Haféssida de Túnis;1237 Reino Haféssida de Túnis;1249 Reino Haféssida de Túnis
Vilcabamba -73.2 -12.9|1225 Império Inca;1237 Império Inca;1249 Império Inca
Salvador -38.5 -12.97|1225 Povos indígenas;1237 Povos indígenas;1249 Povos indígenas
Bourg 5.23 46.2|1225 Ducado de Saboia;1237 Ducado de Saboia;1249 Ducado de Saboia
Fiľakovo 19.82 48.27|1225 Reino da Hungria;1237 Reino da Hungria;1249 Reino da Hungria
Bourg-en-Bresse 5.23 46.2|1225 Ducado de Saboia;1237 Ducado de Saboia;1249 Ducado de Saboia
Brașov 25.6 45.65|1225 Reino da Hungria;1237 Reino da Hungria;1249 Reino da Hungria
Yangon 96.15 16.8|1225 Reino de Hanthawaddy (Pegu);1237 Reino de Hanthawaddy (Pegu);1249 Reino de Hanthawaddy (Pegu)
Lučenec_Sul 19.66 48.2|1225 Reino da Hungria;1237 Reino da Hungria;1249 Reino da Hungria
Košice 21.26 48.72|1225 Reino da Hungria;1237 Reino da Hungria;1249 Reino da Hungria
Palmares -36.05 -9.17|1225 Povos indígenas;1237 Povos indígenas;1249 Povos indígenas
Jacarta 106.83 -6.18|1225 Reino da Sunda (Pajajaran);1237 Reino da Sunda (Pajajaran);1249 Reino da Sunda (Pajajaran)
Karlsruhe 8.4 49.01|1225 Margraviato de Baden;1237 Margraviato de Baden;1249 Margraviato de Baden
Kassa_Košice 21.26 48.72|1225 Reino da Hungria;1237 Reino da Hungria;1249 Reino da Hungria
Satu_Mare 22.88 47.79|1225 Reino da Hungria;1237 Reino da Hungria;1249 Reino da Hungria
Fenestrelle 7.05 45.04|1225 Ducado de Saboia;1237 Ducado de Saboia;1249 Ducado de Saboia
Lugoj 21.9 45.69|1225 Reino da Hungria;1237 Reino da Hungria;1249 Reino da Hungria
Debrecen 21.63 47.53|1225 Reino da Hungria;1237 Reino da Hungria;1249 Reino da Hungria
Bahawalpur 71.68 29.4|1225 Sultanato de Multan (Langah);1237 Sultanato de Multan (Langah);1249 Sultanato de Multan (Langah)
Serang 106.15 -6.15|1225 Reino da Sunda (Pajajaran);1237 Reino da Sunda (Pajajaran);1249 Reino da Sunda (Pajajaran)
Nagykanizsa 16.99 46.45|1225 Reino da Hungria;1237 Reino da Hungria;1249 Reino da Hungria
Vác 19.13 47.78|1225 Reino da Hungria;1237 Reino da Hungria;1249 Reino da Hungria
Şamaxı 48.64 40.63|1225 Xirvan (xirvanxás);1237 Xirvan (xirvanxás);1249 Xirvan (xirvanxás)
Rastatt 8.2 48.86|1225 Margraviato de Baden;1237 Margraviato de Baden;1249 Margraviato de Baden
Cao_Bằng 106.26 22.67|1225 Đại Việt (dinastia Lê);1237 Đại Việt (dinastia Lê);1249 Đại Việt (dinastia Lê)
Hue 107.59 16.46|1225 Đại Việt (dinastia Lê);1237 Đại Việt (dinastia Lê);1249 Đại Việt (dinastia Lê)
Kinsale -8.52 51.71|1225 Senhorio da Irlanda (Inglaterra);1237 Senhorio da Irlanda (Inglaterra);1249 Senhorio da Irlanda (Inglaterra)
Nijni_Novgorod 44.0 56.33|1225 Grão-Principado de Moscou;1237 Grão-Principado de Moscou;1249 Grão-Principado de Moscou
Budapeste_46 19.04 47.5|1225 Reino da Hungria;1237 Reino da Hungria;1249 Reino da Hungria
Recife -34.93 -8.06|1225 Povos indígenas;1237 Povos indígenas;1249 Povos indígenas
Stralsund 13.08 54.31|1225 Ducado da Pomerânia;1237 Ducado da Pomerânia;1249 Ducado da Pomerânia
Szczecin 14.55 53.43|1225 Ducado da Pomerânia;1237 Ducado da Pomerânia;1249 Ducado da Pomerânia
Kołobrzeg 15.6 54.15|1225 Ducado da Pomerânia;1237 Ducado da Pomerânia;1249 Ducado da Pomerânia
Lębork 17.75 54.54|1225 Ducado da Pomerânia;1237 Ducado da Pomerânia;1249 Ducado da Pomerânia
Gryfino_leste 14.6 53.25|1225 Ducado da Pomerânia;1237 Ducado da Pomerânia;1249 Ducado da Pomerânia
Sedan 4.94 49.7|1225 Senhorio de Sedan;1237 Senhorio de Sedan;1249 Senhorio de Sedan
Limerick -8.6 52.65|1225 Senhorio da Irlanda (Inglaterra);1237 Senhorio da Irlanda (Inglaterra);1249 Senhorio da Irlanda (Inglaterra)
Galway -8.95 53.3|1225 Senhorio da Irlanda (Inglaterra);1237 Senhorio da Irlanda (Inglaterra);1249 Senhorio da Irlanda (Inglaterra)
Belize -88.2 17.5|1225 Dzuluinicob (província maia);1237 Dzuluinicob (província maia);1249 Dzuluinicob (província maia)
Budapeste_45 19.04 47.5|1225 Reino da Hungria;1237 Reino da Hungria;1249 Reino da Hungria
Bratislava_45 17.11 48.17|1225 Reino da Hungria;1237 Reino da Hungria;1249 Reino da Hungria
Nagapattinam 79.83 10.77|1225 Império de Vijayanagara;1237 Império de Vijayanagara;1249 Império de Vijayanagara
Philippeville 4.54 50.2|1225 Principado-Bispado de Liège;1237 Principado-Bispado de Liège;1249 Principado-Bispado de Liège
Mariembourg 4.52 50.1|1225 Principado-Bispado de Liège;1237 Principado-Bispado de Liège;1249 Principado-Bispado de Liège
Komárno 18.13 47.76|1225 Reino da Hungria;1237 Reino da Hungria;1249 Reino da Hungria
Mumbai 72.88 19.07|1225 Sultanato de Guzerate;1237 Sultanato de Guzerate;1249 Sultanato de Guzerate
Padang 100.4 -0.93|1225 Reino de Pagaruyung (Minangkabau);1237 Reino de Pagaruyung (Minangkabau);1249 Reino de Pagaruyung (Minangkabau)
Colônia_do_Sacramento -57.75 -34.42|1225 Charruas, chanás e guaranis;1237 Charruas, chanás e guaranis;1249 Charruas, chanás e guaranis
Bratislava_44 17.11 48.15|1225 Reino da Hungria;1237 Reino da Hungria;1249 Reino da Hungria
Neuchâtel 6.93 47.0|1225 Condado de Neuchâtel;1237 Condado de Neuchâtel;1249 Condado de Neuchâtel
Caracas -66.9 10.48|1225 Povos indígenas;1237 Povos indígenas;1249 Povos indígenas
Rosário -60.65 -32.95|1225 Puelmapu (mapuches, ranqueles e tehuelch;1237 Puelmapu (mapuches, ranqueles e tehuelch;1249 Puelmapu (mapuches, ranqueles e tehuelch
Brod 18.0 45.1|1225 Reino da Hungria;1237 Reino da Hungria;1249 Reino da Hungria
Thane 72.97 19.2|1225 Sultanato de Guzerate;1237 Sultanato de Guzerate;1249 Sultanato de Guzerate
Bassein 72.83 19.37|1225 Sultanato de Guzerate;1237 Sultanato de Guzerate;1249 Sultanato de Guzerate
Santo_Ângelo -54.26 -28.3|1225 Charruas, chanás e guaranis;1237 Charruas, chanás e guaranis;1249 Charruas, chanás e guaranis
Rivera -55.55 -30.9|1225 Charruas, chanás e guaranis;1237 Charruas, chanás e guaranis;1249 Charruas, chanás e guaranis
Masoller -55.19 -31.16|1225 Charruas, chanás e guaranis;1237 Charruas, chanás e guaranis;1249 Charruas, chanás e guaranis
Encarnação -55.87 -27.3|1225 Mbya;1237 Mbya;1249 Mbya
Gondar 37.46 12.6|1225 Abissínia;1237 Abissínia;1249 Abissínia
Quelimane 36.89 -17.88|1225 Povos bantos;1237 Povos bantos;1249 Povos bantos
Antananarivo 47.52 -18.91|1225 Chefias merinas;1237 Chefias merinas;1249 Chefias merinas
La_Paz -68.15 -16.5|1225 Império Inca;1237 Império Inca;1249 Império Inca
Tartu 26.72 58.38|1225 Bispado de Dor;1237 Bispado de Dor;1249 Bispado de Dor
Cēsis 25.27 57.31|1225 Livônia (Ordem;1237 Livônia (Ordem;1249 Livônia (Ordem
Kuressaare 22.49 58.25|1225 Bispado de Ösel;1237 Bispado de Ösel;1249 Bispado de Ösel
Jelgava 23.72 56.65|1225 Livônia (Ordem;1237 Livônia (Ordem;1249 Livônia (Ordem
Kazan 49.12 55.79|1225 Canato de Caz;1237 Canato de Caz;1249 Canato de Caz
Ufa 55.97 54.74|1225 Bashk;1237 Bashk;1249 Bashk
Dithmarschen_Heide 9.1 54.2|1225 República de Dith;1237 República de Dith;1249 República de Dith
Kassel 9.48 51.31|1225 Landgraviato de Hesse;1237 Landgraviato de Hesse;1249 Landgraviato de Hesse
Jever 7.9 53.57|1225 Senhorio de Jever;1237 Senhorio de Jever;1249 Senhorio de Jever
Metz 6.18 49.12|1225 Bispados de Metz;1237 Bispados de Metz;1249 Bispados de Metz
Montalcino 11.49 43.06|1225 República de Siena;1237 República de Siena;1249 República de Siena
Quios 26.1 38.37|1225 Quios;1237 Quios;1249 Quios
Ulcinj 19.21 41.93|1225 República de Ven;1237 República de Ven;1249 República de Ven
Lisboa -9.14 38.71|1225 Reino de Portugal;1237 Reino de Portugal;1249 Reino de Portugal
Colombo 79.86 6.93|1225 Reino de Kotte/Ceilão;1237 Reino de Kotte/Ceilão;1249 Reino de Kotte/Ceilão
Kotte 79.9 6.89|1225 Reino de Kotte;1237 Reino de Kotte;1249 Reino de Kotte
Mrauk-U 93.19 20.59|1225 Reino de Mrauk;1237 Reino de Mrauk;1249 Reino de Mrauk
Chiang_Mai 98.98 18.79|1225 Reino de Lan Na;1237 Reino de Lan Na;1249 Reino de Lan Na
Ayutthaya 100.57 14.35|1225 Reino de Ayutthaya (Sião);1237 Reino de Ayutthaya (Sião);1249 Reino de Ayutthaya (Sião)
Vientiane 102.6 17.97|1225 Reino de Lan Xang;1237 Reino de Lan Xang;1249 Reino de Lan Xang
Mombaça 39.60 -3.95|1225 Sultanato de Mom;1237 Sultanato de Mom;1249 Sultanato de Mom
Gao -0.04 16.27|1225 Império Songai;1237 Império Songai;1249 Império Songai
Temuco -72.6 -38.74|1225 Wallmapu;1237 Wallmapu;1249 Wallmapu
Ehrenbreitstein 7.615 50.365|1225 Eleitorado de Tré;1237 Eleitorado de Tré;1249 Eleitorado de Tré
Reval 24.75 59.44|1225 Livônia (Ordem Teutônica);1237 Livônia (Ordem Teutônica);1249 Livônia (Ordem Teutônica)
Põltsamaa 25.97 58.65|1225 Livônia (Ordem Teutônica);1237 Livônia (Ordem Teutônica);1249 Livônia (Ordem Teutônica)
Udaipur 73.71 24.58|1225 Reinos rajputes (Mewar, Marwar, Amber e ;1237 Reinos rajputes (Mewar, Marwar, Amber e ;1249 Reinos rajputes (Mewar, Marwar, Amber e 
Angol -72.7 -37.8|1225 Wallmapu (mapuches independentes);1237 Wallmapu (mapuches independentes);1249 Wallmapu (mapuches independentes)
Viljandi 25.6 58.36|1225 Livônia (Ordem Teutônica);1237 Livônia (Ordem Teutônica);1249 Livônia (Ordem Teutônica)
Pärnu 24.5 58.39|1225 Bispado de Ösel-Wiek;1237 Bispado de Ösel-Wiek;1249 Bispado de Ösel-Wiek
Amboina 128.18 -3.7|1225 Molucas (Ternate, Tidore e outros);1237 Molucas (Ternate, Tidore e outros);1249 Molucas (Ternate, Tidore e outros)
Mergui 98.6 12.44|1225 Reino de Ayutthaya (Sião);1237 Reino de Ayutthaya (Sião);1249 Reino de Ayutthaya (Sião)
Osorno -73.14 -40.57|1225 Wallmapu (mapuches independentes);1237 Wallmapu (mapuches independentes);1249 Wallmapu (mapuches independentes)
Mirandola 11.07 44.89|1225 Condado de Mirandola;1237 Condado de Mirandola;1249 Condado de Mirandola
Savanur 75.33 14.97|1225 Império de Vijayanagara;1237 Império de Vijayanagara;1249 Império de Vijayanagara
Lassa 91.1 29.65|1225 Tibete (Rinpungpa);1237 Tibete (Rinpungpa);1249 Tibete (Rinpungpa)
Gingee 79.42 12.25|1225 Império de Vijayanagara;1237 Império de Vijayanagara;1249 Império de Vijayanagara
Vellore 79.13 12.92|1225 Império de Vijayanagara;1237 Império de Vijayanagara;1249 Império de Vijayanagara
Vinnytsia 28.47 49.23|1225 Grão-Ducado da Lituânia;1237 Grão-Ducado da Lituânia;1249 Grão-Ducado da Lituânia
Kolar 78.13 13.14|1225 Império de Vijayanagara;1237 Império de Vijayanagara;1249 Império de Vijayanagara
Chyhyryn 32.66 49.08|1225 Grão-Ducado da Lituânia;1237 Grão-Ducado da Lituânia;1249 Grão-Ducado da Lituânia
Bratslav 28.94 48.82|1225 Grão-Ducado da Lituânia;1237 Grão-Ducado da Lituânia;1249 Grão-Ducado da Lituânia
Bila_Tserkva 30.11 49.8|1225 Grão-Ducado da Lituânia;1237 Grão-Ducado da Lituânia;1249 Grão-Ducado da Lituânia
Kyiv 30.52 50.45|1225 Grão-Ducado da Lituânia;1237 Grão-Ducado da Lituânia;1249 Grão-Ducado da Lituânia
Poltava 34.55 49.59|1225 Grão-Ducado da Lituânia;1237 Grão-Ducado da Lituânia;1249 Grão-Ducado da Lituânia
Madras 80.27 13.08|1225 Império de Vijayanagara;1237 Império de Vijayanagara;1249 Império de Vijayanagara
Gurramkonda 78.58 13.78|1225 Império de Vijayanagara;1237 Império de Vijayanagara;1249 Império de Vijayanagara
Kadapa 78.82 14.47|1225 Império de Vijayanagara;1237 Império de Vijayanagara;1249 Império de Vijayanagara
Arcot 79.33 12.9|1225 Império de Vijayanagara;1237 Império de Vijayanagara;1249 Império de Vijayanagara
Mangalore 74.86 12.88|1225 Império de Vijayanagara;1237 Império de Vijayanagara;1249 Império de Vijayanagara
Minsk 27.57 53.9|1225 Grão-Ducado da Lituânia;1237 Grão-Ducado da Lituânia;1249 Grão-Ducado da Lituânia
Hofuf 49.58 25.38|1225 Tribos árabes;1237 Tribos árabes;1249 Tribos árabes
Ramanathapuram 78.83 9.37|1225 Império de Vijayanagara;1237 Império de Vijayanagara;1249 Império de Vijayanagara
Nikopol 34.4 47.57|1225 Campos Selvagens (estepe);1237 Campos Selvagens (estepe);1249 Campos Selvagens (estepe)
Surat 72.83 21.2|1225 Sultanato de Guzerate;1237 Sultanato de Guzerate;1249 Sultanato de Guzerate
Bharuch 72.99 21.7|1225 Sultanato de Guzerate;1237 Sultanato de Guzerate;1249 Sultanato de Guzerate
Savannah -81.09 32.08|1225 Chefias mississipianas (Coosa e outras);1237 Chefias mississipianas (Coosa e outras);1249 Chefias mississipianas (Coosa e outras)
Pensacola -87.2 30.42|1225 None;1237 None;1249 None
Rajpipla 73.5 21.87|1225 Sultanato de Guzerate;1237 Sultanato de Guzerate;1249 Sultanato de Guzerate
Jaipur 75.79 26.91|1225 Reinos rajputes (Mewar, Marwar, Amber e ;1237 Reinos rajputes (Mewar, Marwar, Amber e ;1249 Reinos rajputes (Mewar, Marwar, Amber e 
Tiruchirappalli 78.7 10.8|1225 Império de Vijayanagara;1237 Império de Vijayanagara;1249 Império de Vijayanagara
Karikal 79.83 10.92|1225 Império de Vijayanagara;1237 Império de Vijayanagara;1249 Império de Vijayanagara
Mysore 76.64 12.3|1225 Império de Vijayanagara;1237 Império de Vijayanagara;1249 Império de Vijayanagara
Bednur 75.03 13.82|1225 Império de Vijayanagara;1237 Império de Vijayanagara;1249 Império de Vijayanagara
Gorkha 84.63 28.0|1225 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1237 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1249 Reinos Chaubisi (Lamjung, Tanahun, Palpa
Chitradurga 76.4 14.23|1225 Império de Vijayanagara;1237 Império de Vijayanagara;1249 Império de Vijayanagara
Montgomery -86.3 32.38|1225 Chefias mississipianas (Coosa e outras);1237 Chefias mississipianas (Coosa e outras);1249 Chefias mississipianas (Coosa e outras)
Mendoza -68.84 -32.89|1225 Puelmapu (mapuches, ranqueles e tehuelch;1237 Puelmapu (mapuches, ranqueles e tehuelch;1249 Puelmapu (mapuches, ranqueles e tehuelch
Akhaltsikhe 42.98 41.64|1225 Atabegado;1237 Atabegado;1249 Atabegado
Burhanpur 76.23 21.31|1225 Sultanato de Kha;1237 Sultanato de Kha;1249 Sultanato de Kha
Luanda 13.24 -8.84|1225 Reino do Congo;1237 Reino do Congo;1249 Reino do Congo
San_Luis_Potosí -100.98 22.15|1225 Grande Chich;1237 Grande Chich;1249 Grande Chich
Aquisgrano_Rheinberg 6.6 51.55|1225 Eleitorado de Col;1237 Eleitorado de Col;1249 Eleitorado de Col
Göttingen 9.93 51.53|1225 Principado de Cal;1237 Principado de Cal;1249 Principado de Cal
Osterode 10.25 51.73|1225 Principado de Gru;1237 Principado de Gru;1249 Principado de Gru
Rheinberg 6.6 51.55|1225 Eleitorado de Colônia;1237 Eleitorado de Colônia;1249 Eleitorado de Colônia
Hetu_Ala 124.87 41.7|1225 Tribos jurchéns;1237 Tribos jurchéns;1249 Tribos jurchéns
Hanôver 9.73 52.37|1225 Principado de Calenberg-Göttingen;1237 Principado de Calenberg-Göttingen;1249 Principado de Calenberg-Göttingen
Bogor 106.8 -6.6|1225 Reino da Sunda (Pajajaran);1237 Reino da Sunda (Pajajaran);1249 Reino da Sunda (Pajajaran)
Olivença -7.1 38.68|1225 Reino de Portugal;1237 Reino de Portugal;1249 Reino de Portugal
Fort-Dauphin 46.98 -25.0|1225 Povos e chefias de Madagascar;1237 Povos e chefias de Madagascar;1249 Povos e chefias de Madagascar
Santa_Fé -105.94 35.69|1225 Pewa;1237 Pewa;1249 Pewa
Québec -71.21 46.81|1225 Caçadores-coletores da floresta subártic;1237 Caçadores-coletores da floresta subártic;1249 Caçadores-coletores da floresta subártic
Kumasi -1.62 6.69|1225 Estados acãs do interior;1237 Estados acãs do interior;1249 Estados acãs do interior
El_Fasher 25.35 13.63|1225 Reino Tunjur (Darfur);1237 Reino Tunjur (Darfur);1249 Reino Tunjur (Darfur)
Abomei 1.99 7.19|1225 Chefias do planalto de Abomé;1237 Chefias do planalto de Abomé;1249 Chefias do planalto de Abomé
Londres -0.13 51.5|1225 Reino da Ing;1237 Reino da Ing;1249 Reino da Ing
Vercelli 8.42 45.32|1225 Ducado de Sab;1237 Ducado de Sab;1249 Ducado de Sab
Donauwörth 10.78 48.72|1225 Cidade Livre de Don;1237 Cidade Livre de Don;1249 Cidade Livre de Don
Asirgarh 76.29 21.47|1225 Sultanato de Kha;1237 Sultanato de Kha;1249 Sultanato de Kha
Agartala 91.28 23.83|1225 Reino de Trip;1237 Reino de Trip;1249 Reino de Trip
Shigatse 88.88 29.27|1225 Tibete;1237 Tibete;1249 Tibete
Shenyang 123.43 41.8|1225 Dinastia Ming;1237 Dinastia Ming;1249 Dinastia Ming
Tainan 120.2 23.0|1225 Povos indígenas de T/Povos aborígenes;1237 Povos indígenas de T/Povos aborígenes;1249 Povos indígenas de T/Povos aborígenes
Benguela 13.4 -12.58|1225 Povos bantos;1237 Povos bantos;1249 Povos bantos
Arguim -16.45 20.6|1225 Arguim (P;1237 Arguim (P;1249 Arguim (P
Yeniseysk 92.17 58.45|1225 Povos da Sibéria (evenques, iacutos, sam;1237 Povos da Sibéria (evenques, iacutos, sam;1249 Povos da Sibéria (evenques, iacutos, sam
Annapolis_Royal -65.4 44.75|1225 Mi'kma'ki (mi'kmaq);1237 Mi'kma'ki (mi'kmaq);1249 Mi'kma'ki (mi'kmaq)
Port_Royal_Acádia -65.5 44.75|1225 Mi'kma'ki (mi'kmaq);1237 Mi'kma'ki (mi'kmaq);1249 Mi'kma'ki (mi'kmaq)
Port_Royal -65.5 44.75|1225 Mi'kma'ki (mi'kmaq);1237 Mi'kma'ki (mi'kmaq);1249 Mi'kma'ki (mi'kmaq)
Georgetown -58.16 6.81|1225 Povos indígenas;1237 Povos indígenas;1249 Povos indígenas
Fushun 123.92 41.87|1225 Dinastia Ming;1237 Dinastia Ming;1249 Dinastia Ming
Bone 120.25 -4.54|1225 Reino de Bone;1237 Reino de Bone;1249 Reino de Bone
Frankenthal 8.35 49.53|1225 Eleitorado do Pal;1237 Eleitorado do Pal;1249 Eleitorado do Pal
Amberg 11.86 49.44|1225 Eleitorado do Palatinado;1237 Eleitorado do Palatinado;1249 Eleitorado do Palatinado
Mogúncia 8.27 50.0|1225 Eleitorado de Mog;1237 Eleitorado de Mog;1249 Eleitorado de Mog
Würzburg 9.93 49.79|1225 Principado-Bispado de W;1237 Principado-Bispado de W;1249 Principado-Bispado de W
Magdeburgo 11.63 52.13|1225 Arcebispado de Mag;1237 Arcebispado de Mag;1249 Arcebispado de Mag
Wismar 11.46 53.89|1225 Ducado de Meck;1237 Ducado de Meck;1249 Ducado de Meck
Güstrow 12.18 53.8|1225 Ducado de Meck;1237 Ducado de Meck;1249 Ducado de Meck
Bremervörde 9.14 53.48|1225 Príncipe-Arc;1237 Príncipe-Arc;1249 Príncipe-Arc
Aarhus 10.15 56.16|1225 Dinamarca-N;1237 Dinamarca-N;1249 Dinamarca-N
La_Rochelle -1.15 46.16|1225 Reino da França;1237 Reino da França;1249 Reino da França
Tsaparang 79.67 31.48|1225 Reino de Guge;1237 Reino de Guge;1249 Reino de Guge
Kaiyuan 124.04 42.54|1225 Dinastia Ming;1237 Dinastia Ming;1249 Dinastia Ming
Jinzhou 121.13 41.1|1225 Dinastia Ming;1237 Dinastia Ming;1249 Dinastia Ming
Keelung 121.74 25.13|1225 Povos indígenas de T/Povos aborígenes;1237 Povos indígenas de T/Povos aborígenes;1249 Povos indígenas de T/Povos aborígenes
Ilha_de_Moçambique 40.72 -15.03|1225 *;1237 *;1249 *
Plymouth_MA -70.67 41.96|1225 Povos algonquinos do litoral (powhatans,;1237 Povos algonquinos do litoral (powhatans,;1249 Povos algonquinos do litoral (powhatans,
Boston -71.06 42.36|1225 Povos algonquinos do litoral (powhatans,;1237 Povos algonquinos do litoral (powhatans,;1249 Povos algonquinos do litoral (powhatans,
Nova_Amsterdã -73.98 40.75|1225 Lenapes;1237 Lenapes;1249 Lenapes
Yakutsk 129.73 62.03|1225 Povos da Sibéria (evenques, iacutos, sam;1237 Povos da Sibéria (evenques, iacutos, sam;1249 Povos da Sibéria (evenques, iacutos, sam
Landau 8.12 49.2|1225 Cidade Livre de Land;1237 Cidade Livre de Land;1249 Cidade Livre de Land
Quilengues 14.08 -14.08|1225 Povos bantos;1237 Povos bantos;1249 Povos bantos
Caconda 15.06 -13.74|1225 Povos bantos;1237 Povos bantos;1249 Povos bantos
Colmar 7.36 48.08|1225 Alsácia (bispado de Estrasburgo, Décapol;1237 Alsácia (bispado de Estrasburgo, Décapol;1249 Alsácia (bispado de Estrasburgo, Décapol
Philippsburg 8.45 49.23|1225 Principado-Bispado de Esp;1237 Principado-Bispado de Esp;1249 Principado-Bispado de Esp
Tobago -60.7 11.23|1225 Tobago (caribes);1237 Tobago (caribes);1249 Tobago (caribes)
Erfurt 11.03 50.98|1225 Cidade de E;1237 Cidade de E;1249 Cidade de E
Mannheim 8.47 49.49|1225 Eleitorado do Palatinado;1237 Eleitorado do Palatinado;1249 Eleitorado do Palatinado
Saarbrücken 7.0 49.24|1225 Condados de Nassau;1237 Condados de Nassau;1249 Condados de Nassau
Nova_York -73.95 40.72|1225 Lenapes;1237 Lenapes;1249 Lenapes
Braunau 13.04 48.26|1225 Ducado da Baviera;1237 Ducado da Baviera;1249 Ducado da Baviera
Montreal_ -73.6 45.5|1225 Caçadores-coletores da floresta subártic;1237 Caçadores-coletores da floresta subártic;1249 Caçadores-coletores da floresta subártic
Frankfurt 8.68 50.11|1225 Cidade Livre;1237 Cidade Livre;1249 Cidade Livre
Urumqi 87.6 43.8|1225 Oirates (dörbetes, torgutes, khoshut e z;1237 Oirates (dörbetes, torgutes, khoshut e z;1249 Oirates (dörbetes, torgutes, khoshut e z
Montreal -73.57 45.5|1225 Caçadores-coletores da floresta subártic;1237 Caçadores-coletores da floresta subártic;1249 Caçadores-coletores da floresta subártic
Pointe-à-Pitre -61.53 16.24|1225 Caribes;1237 Caribes;1249 Caribes
Kinmen 118.37 24.45|1225 Dinastia Ming;1237 Dinastia Ming;1249 Dinastia Ming
Hong_Kong 114.15 22.35|1225 Dinastia Ming;1237 Dinastia Ming;1249 Dinastia Ming
Palembang 104.75 -2.98|1225 Reino de Palembang;1237 Reino de Palembang;1249 Reino de Palembang
Guastalla 10.65 44.92|1225 Condado de Gua;1237 Condado de Gua;1249 Condado de Gua
Halberstadt 11.05 51.9|1225 Principado-Bispado de Halb;1237 Principado-Bispado de Halb;1249 Principado-Bispado de Halb
Dege 98.58 31.81|1225 Kham;1237 Kham;1249 Kham
Guiyang 106.7 26.6|1225 Dinastia Ming;1237 Dinastia Ming;1249 Dinastia Ming
Guilin 110.28 25.28|1225 Dinastia Ming;1237 Dinastia Ming;1249 Dinastia Ming
Zhoushan 122.1 30.05|1225 Dinastia Ming;1237 Dinastia Ming;1249 Dinastia Ming
Xiamen_45 118.1 24.5|1225 Dinastia Ming;1237 Dinastia Ming;1249 Dinastia Ming
Santa_Cruz_45 -64.75 17.73|1225 None;1237 None;1249 None
Xiamen 118.1 24.47|1225 Dinastia Ming;1237 Dinastia Ming;1249 Dinastia Ming
Santa_Cruz -64.75 17.73|1225 None;1237 None;1249 None
Bremen_Stade 9.47 53.6|1225 Príncipe-Arcebispado d;1237 Príncipe-Arcebispado d;1249 Príncipe-Arcebispado d
Nizhnekolymsk 160.9 68.5|1225 Povos da Sibéria (even;1237 Povos da Sibéria (even;1249 Povos da Sibéria (even
Xining 101.77 36.62|1225 Dinastia Ming;1237 Dinastia Ming;1249 Dinastia Ming
Castries -60.99 14.01|1225 Caribes;1237 Caribes;1249 Caribes
Richmond -77.44 37.54|1225 Povos algonquinos do l;1237 Povos algonquinos do l;1249 Povos algonquinos do l
Aberdeen -2.15 57.15|1225 Reino da Esc;1237 Reino da Esc;1249 Reino da Esc
Orange 4.81 44.14|1225 Principado de Or;1237 Principado de Or;1249 Principado de Or
Copenhague_45 12.53 55.67|1225 Dinamarca-N;1237 Dinamarca-N;1249 Dinamarca-N
Trondheim 10.4 63.4|1225 Dinamarca-N;1237 Dinamarca-N;1249 Dinamarca-N
Chita 113.5 52.05|1225 Transba;1237 Transba;1249 Transba
Ha_Tinh 105.88 18.34|1225 Đại Việt (d;1237 Đại Việt (d;1249 Đại Việt (d
Cidade_do_Cabo 18.45 -33.95|1225 Povos cois;1237 Povos cois;1249 Povos cois
Paramaribo -55.2 5.82|1225 Povos da Gui;1237 Povos da Gui;1249 Povos da Gui
Erie_PA -80.08 42.1|1225 Eries;1237 Eries;1249 Eries
Nerchinsk 116.55 51.98|1225 Transbai;1237 Transbai;1249 Transbai
Caiena -52.33 4.92|1225 Povos da Gui;1237 Povos da Gui;1249 Povos da Gui
Saint-Louis -16.5 16.03|1225 Povos e che;1237 Povos e che;1249 Povos e che
Heraclião 25.13 35.33|1225 República de V;1237 República de V;1249 República de V
Dinant 4.92 50.255|1225 Principado-Bispado de L;1237 Principado-Bispado de L;1249 Principado-Bispado de L
Estrasburgo 7.75 48.58|1225 Cidade Livre;1237 Cidade Livre;1249 Cidade Livre
Zweibrücken 7.36 49.25|1225 Ducado do Pal;1237 Ducado do Pal;1249 Ducado do Pal
Halle 11.97 51.48|1225 Arcebispado;1237 Arcebispado;1249 Arcebispado
Brunsvique 10.52 52.27|1225 Cidade de B;1237 Cidade de B;1249 Cidade de B
Oldenburg 8.21 53.14|1225 Condado de Old;1237 Condado de Old;1249 Condado de Old
Khotyn 26.49 48.51|1225 Principado da Mol;1237 Principado da Mol;1249 Principado da Mol
Hualien 121.55 23.98|1225 Povos indígenas de T;1237 Povos indígenas de T;1249 Povos indígenas de T
Guam 144.79 13.45|1225 Guam (c;1237 Guam (c;1249 Guam (c
Filadélfia -75.17 39.98|1225 Lenapes;1237 Lenapes;1249 Lenapes
Cafayate -65.98 -26.07|1225 Vales;1237 Vales;1249 Vales
Ayawaso -0.28 5.68|1225 Reino de Acra;1237 Reino de Acra;1249 Reino de Acra
Bulawayo 28.58 -20.15|1225 Reino de Butua;1237 Reino de Butua;1249 Reino de Butua
Dubrovnik 18.1 42.65|1225 República de Rag;1237 República de Rag;1249 República de Rag
Iași 27.59 47.16|1225 Principado da Mol;1237 Principado da Mol;1249 Principado da Mol
Abakan 91.4 53.7|1225 Quirguizes;1237 Quirguizes;1249 Quirguizes
Saigon 106.7 10.78|1225 Reino do Camb;1237 Reino do Camb;1249 Reino do Camb
Havana -82.38 23.13|1225 Cuba/Capitania;1237 Cuba/Capitania;1249 Cuba/Capitania
Hotin 26.49 48.51|1225 Principado da Moldávia;1237 Principado da Moldávia;1249 Principado da Moldávia
Petropavlovsk-Kamchatski 158.65 53.02|1225 Itelmenes;1237 Itelmenes;1249 Itelmenes
Bencoolen 102.26 -3.8|1225 Sumatra;1237 Sumatra;1249 Sumatra
Lexington -84.5 38.04|1225 Vale do Ohio;1237 Vale do Ohio;1249 Vale do Ohio
Columbus -83.0 39.96|1225 Vale do Ohio;1237 Vale do Ohio;1249 Vale do Ohio
Barcelonnette 6.65 44.39|1225 Ducado de Sab;1237 Ducado de Sab;1249 Ducado de Sab
Liège 5.57 50.64|1225 Principado-Bispado de Liège;1237 Principado-Bispado de Liège;1249 Principado-Bispado de Liège
Celle 10.08 52.62|1225 Principado de Lun;1237 Principado de Lun;1249 Principado de Lun
Quedlinburg 11.15 51.79|1225 Estados men;1237 Estados men;1249 Estados men
Nordhausen 10.79 51.5|1225 Estados men;1237 Estados men;1249 Estados men
Paramushir 155.8 50.35|1225 Ainus;1237 Ainus;1249 Ainus
Simushir 152.0 47.0|1225 Ainus;1237 Ainus;1249 Ainus
Kunashir 145.9 44.15|1225 Ainus;1237 Ainus;1249 Ainus
Kythira 23.0 36.2|1225 República de Ven;1237 República de Ven;1249 República de Ven
Nassau -77.35 25.06|1225 Bahamas;1237 Bahamas;1249 Bahamas
Ha_Tien 104.49 10.38|1225 Reino do Cam;1237 Reino do Cam;1249 Reino do Cam
Champasak 105.87 14.89|1225 Reino de Lan;1237 Reino de Lan;1249 Reino de Lan
Anadyr 177.0 64.8|1225 Chukotka;1237 Chukotka;1249 Chukotka
Barnaul 83.77 53.35|1225 Altai;1237 Altai;1249 Altai
Iqaluit -68.52 63.75|1225 Inuítes;1237 Inuítes;1249 Inuítes
Kuujjuaq -68.4 58.1|1225 Innus;1237 Innus;1249 Innus
Hanau 8.92 50.13|1225 Condado de Han;1237 Condado de Han;1249 Condado de Han
Craiova 23.8 44.32|1225 Principado da Val;1237 Principado da Val;1249 Principado da Val
Trivandrum 76.94 8.52|1225 Reino de Ven;1237 Reino de Ven;1249 Reino de Ven
Bhawanipatna 83.16 19.91|1225 Reino de Kal;1237 Reino de Kal;1249 Reino de Kal
Vĩnh_Long 105.97 10.25|1225 Reino do Cam;1237 Reino do Cam;1249 Reino do Cam
Cần_Thơ 105.78 10.04|1225 Reino do Cam;1237 Reino do Cam;1249 Reino do Cam
Allada 2.15 6.66|1225 Reino de All;1237 Reino de All;1249 Reino de All
Labé -12.28 11.32|1225 Povos;1237 Povos;1249 Povos
Riad 46.72 24.63|1225 Tribos;1237 Tribos;1249 Tribos
Natchez -91.4 31.56|1225 Natchez;1237 Natchez;1249 Natchez
Vila_Boa_de_Goiás -50.14 -15.93|1225 Povos;1237 Povos;1249 Povos
Nuuk -51.74 64.18|1225 Groenlândia (in;1237 Groenlândia (in;1249 Groenlândia (in
Swellendam 20.44 -34.02|1225 Povos coi;1237 Povos coi;1249 Povos coi
Bakhchysarai 33.86 44.75|1225 Canato da Crim;1237 Canato da Crim;1249 Canato da Crim
Kottayam 76.52 9.59|1225 Principados do c;1237 Principados do c;1249 Principados do c
Ras_al-Khaimah 55.96 25.78|1225 Xeicados;1237 Xeicados;1249 Xeicados
Kyebi -0.55 6.17|1225 Estados ak;1237 Estados ak;1249 Estados ak
Rio_Grande -52.1 -32.03|1225 Povos/Charrua/Minuano;1237 Povos/Charrua/Minuano;1249 Povos/Charrua/Minuano
Nioro -9.59 15.23|1225 Povos/Tribos;1237 Povos/Tribos;1249 Povos/Tribos
Porto_Alegre -51.23 -30.03|1225 Povos;1237 Povos;1249 Povos
Syracuse -76.15 43.05|1225 Confederação Haud;1237 Confederação Haud;1249 Confederação Haud
Echota -84.2 35.5|1225 Nação Cher;1237 Nação Cher;1249 Nação Cher
Victoria_SC 55.45 -4.62|1225 */-;1237 */-;1249 */-
Port_Stanley -59.79 -51.52|1225 */-/Ilhas Mal;1237 */-/Ilhas Mal;1249 */-/Ilhas Mal
Veneza 12.33 45.44|1225 República de Ven;1237 República de Ven;1249 República de Ven
Roma 12.48 41.89|1225 Estados Papais;1237 Estados Papais;1249 Estados Papais
Salzburgo 13.04 47.8|1225 Principado-Arce;1237 Principado-Arce;1249 Principado-Arce
Nuremberg 11.08 49.45|1225 Cidade Livre Imperial de Nur;1237 Cidade Livre Imperial de Nur;1249 Cidade Livre Imperial de Nur
Hamburgo 10.0 53.55|1225 Cidade Livre;1237 Cidade Livre;1249 Cidade Livre
Melitopol 35.37 46.85|1225 Canato da Cri;1237 Canato da Cri;1249 Canato da Cri
Leh 77.58 34.16|1225 Reino de Lad;1237 Reino de Lad;1249 Reino de Lad
Bhuj 69.67 23.25|1225 Reino de Kut;1237 Reino de Kut;1249 Reino de Kut
Ranchi 85.33 23.36|1225 Chefias;1237 Chefias;1249 Chefias
Jabalpur 79.95 23.17|1225 Reino de Gar;1237 Reino de Gar;1249 Reino de Gar
Jagdalpur 82.02 19.08|1225 Reino de Bas;1237 Reino de Bas;1249 Reino de Bas
Jumla 82.18 29.27|1225 Reinos Bai;1237 Reinos Bai;1249 Reinos Bai
Almora 79.66 29.6|1225 Reino de Kum;1237 Reino de Kum;1249 Reino de Kum
Imphal 93.94 24.81|1225 Reino de Man;1237 Reino de Man;1249 Reino de Man
Bangcoc 100.5 13.75|1225 Reino de Ayu;1237 Reino de Ayu;1249 Reino de Ayu
Patani 101.27 6.87|1225 Reino de Ayu/Sultanato de Pat;1237 Reino de Ayu/Sultanato de Pat;1249 Reino de Ayu/Sultanato de Pat
Phnom_Penh 104.92 11.56|1225 Reino do Cam;1237 Reino do Cam;1249 Reino do Cam
Penang 100.33 5.41|1225 Kedah;1237 Kedah;1249 Kedah
Banyuwangi 114.37 -8.22|1225 Reino de Bla;1237 Reino de Bla;1249 Reino de Bla
Naha 127.68 26.21|1225 Reino de Ry/Reino das Ry/Ryukyu;1237 Reino de Ry/Reino das Ry/Ryukyu;1249 Reino de Ry/Reino das Ry/Ryukyu
Murzuq 13.92 25.92|1225 Fezzan;1237 Fezzan;1249 Fezzan
Kilwa 39.51 -8.96|1225 Sultanato de Kil;1237 Sultanato de Kil;1249 Sultanato de Kil
Oió 3.93 7.85|1225 Império de Oió;1237 Império de Oió;1249 Império de Oió
Kano 8.52 12.0|1225 Estados hau;1237 Estados hau;1249 Estados hau
Graaff-Reinet 24.53 -32.25|1225 Povos/Khoi/San;1237 Povos/Khoi/San;1249 Povos/Khoi/San
Chattanooga -85.31 35.05|1225 Reserva/Nação Che;1237 Reserva/Nação Che;1249 Reserva/Nação Che
San_Francisco -122.42 37.77|1225 */-;1237 */-;1249 */-
San_Diego -117.16 32.72|1225 */-;1237 */-;1249 */-
Kingston -76.79 17.97|1225 Jamaica/Índias Ocid;1237 Jamaica/Índias Ocid;1249 Jamaica/Índias Ocid
Sydney 151.21 -33.87|1225 Povos;1237 Povos;1249 Povos
Alice_Springs 133.88 -23.7|1225 Arrernte;1237 Arrernte;1249 Arrernte
Auckland 174.76 -36.85|1225 Nova Zel;1237 Nova Zel;1249 Nova Zel
Honolulu -157.86 21.31|1225 Reino/Reinos/Ilhas Hav;1237 Reino/Reinos/Ilhas Hav;1249 Reino/Reinos/Ilhas Hav
Papeete -149.57 -17.54|1225 Taiti/Reino/Povos;1237 Taiti/Reino/Povos;1249 Taiti/Reino/Povos'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in re.split(r';(?! )',r):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q in('-','*None') if x in('*','-') else q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
