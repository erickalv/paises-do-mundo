"""Prova do bloco 1600-1617: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades48.py [b48-formas.json]"""
import json,re,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b48-formas.json')); S=[s for s in S if s['y0']<=1885]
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
T='''Edimburgo -3.19 55.95|1600 Reino da Esc;1617 Reino da Esc
Londres -0.13 51.5|1600 Reino da Ing;1617 Reino da Ing
Dublin -6.3 53.34|1600 Reino da Irl;1617 Reino da Irl
Dungannon -6.77 54.5|1600 Irlanda (conf;1602 Reino da Irlanda;1603 Reino da Irl
Kinsale -8.52 51.71|1600 Reino da Irl;1601 Kinsale (g;1602 Reino da Irl
Chambéry 5.92 45.57|1600 Saboia (oc;1601 Ducado de Sab;1617 Ducado de Sab
Bourg-en-Bresse 5.23 46.2|1600 Saboia (ocupação francesa);1601 Reino da França;1617 Reino da França
Saluzzo 7.49 44.64|1600 Ducado de Saboia;1601 Ducado de Sab;1617 Ducado de Sab
Vercelli 8.42 45.32|1600 Ducado de Sab;1616 Ducado de Sab;1617 Vercelli (oc
Urbino 12.64 43.73|1600 Ducado de Urb;1617 Ducado de Urb
Mântua 10.79 45.16|1600 Ducado de M;1617 Ducado de M
Lisboa -9.14 38.72|1600 Portugal (União;1617 Portugal (União
Barcelona 2.15 41.4|1600 Espanha;1617 Espanha
Kalmar 16.36 56.66|1610 Suécia;1611 Dinamarca-Noruega;1612 Dinamarca-Noruega;1613 Suécia
Gotemburgo 11.97 57.7|1611 Suécia;1612 Dinamarca-Noruega;1617 Dinamarca-Noruega
Östersund 14.64 63.18|1610 Dinamarca-N;1611 Jämtland;1612 Dinamarca-Noruega;1613 Dinamarca-N
Visby 18.3 57.63|1600 Dinamarca-N;1617 Dinamarca-N
Praga 14.44 50.09|1600 Monarquia;1617 Monarquia
Brno 16.61 49.2|1600 Monarquia;1617 Monarquia
Viena 16.37 48.21|1600 Monarquia;1617 Monarquia
Heidelberg 8.69 49.41|1600 Eleitorado do Pal;1617 Eleitorado do Pal
Munique 11.58 48.14|1600 Ducado da Bav;1617 Ducado da Bav
Donauwörth 10.78 48.72|1600 Cidade Livre de Don;1606 Cidade Livre de Don;1607 Ducado da Bav
Düsseldorf 6.78 51.23|1600 Ducados de J;1608 Ducados de J;1609 Jülich-Cleves;1613 Jülich-Cleves;1614 Ducado de Berg (Palatinado-Neuburgo)
Cleves 6.14 51.79|1600 Ducados de J;1609 Jülich-Cleves;1613 Jülich-Cleves;1614 Cleves, Mark;1617 Cleves, Mark
Jülich 6.36 50.92|1608 Ducados de J;1609 Jülich (guarnição i;1610 Jülich (guarnição h;1617 Jülich (guarnição h
Wesel 6.62 51.66|1613 Jülich-Cleves;1614 Wesel (g;1617 Wesel (g
Rheinberg 6.6 51.55|1600 Rheinberg (guarnição espanhola);1601 Rheinberg (guarnição h;1605 Rheinberg (guarnição h;1606 Rheinberg (guarnição e;1617 Rheinberg (guarnição e
Marburgo 8.77 50.8|1600 Landgraviato de Hesse-M;1603 Landgraviato de Hesse-M;1604 Landgraviato de Hesse-Kassel
Bayreuth 11.58 49.95|1600 Margraviato de Brandemburgo-Ansbach (com;1602 Margraviato de Brandemburgo-Ansbach (com;1603 Margraviato de Brandemburgo-B
Ostende 2.92 51.22|1600 República das Sete;1603 República das Sete;1604 Países Baixos Esp;1617 Países Baixos Esp
Sluis 3.39 51.31|1603 Países Baixos Esp;1604 República das Sete;1617 República das Sete
Grave 5.74 51.76|1601 Países Baixos Esp;1602 República das Sete
Oldenzaal 6.93 52.31|1604 República das Sete;1605 Países Baixos Esp;1617 Países Baixos Esp
Bois-le-Duc 5.3 51.69|1600 Países Baixos Esp;1617 Países Baixos Esp
Königsberg 20.6 54.7|1600 Ducado da Prússia (feudo;1617 Ducado da Prússia (feudo
Gdańsk 18.65 54.35|1600 República das Du;1617 República das Du
Riga 24.11 56.95|1600 República das Du;1617 República das Du
Tallinn 24.75 59.44|1600 Suécia;1617 Suécia
Tartu 26.72 58.38|1600 República das Du;1601 Suécia;1602 Suécia;1603 República das Du;1617 República das Du
Viljandi 25.6 58.36|1600 Suécia;1601 Suécia;1602 República das Du
Pärnu 24.5 58.39|1600 Suécia;1608 Suécia;1609 República das Du;1616 República das Du;1617 Suécia
Paide 25.56 58.89|1601 Suécia;1602 República das Du;1607 República das Du;1608 Suécia
Moscou 37.62 55.75|1600 Czarado;1605 Czarado;1609 Czarado;1610 Moscou (g;1611 Moscou (g;1612 Czarado;1617 Czarado
Putivl 33.87 51.34|1603 Czarado;1604 Falso Dmitri I (;1605 Czarado;1606 Revolta de B;1607 Falso Dmitri II;1608 Falso Dmitri II (;1610 Czarado;1617 Czarado
Kaluga 36.26 54.51|1605 Czarado;1606 Revolta de B;1607 Falso Dmitri II;1609 Falso Dmitri II (;1610 Czarado
Pskov 28.33 57.82|1607 Czarado;1608 Falso Dmitri II (;1609 Falso Dmitri II (;1610 Czarado
Yaroslavl 39.87 57.63|1607 Czarado;1608 Falso Dmitri II (;1609 Czarado
Nijni_Novgorod 44.0 56.33|1600 Czarado;1608 Czarado;1617 Czarado
Novgorod 31.27 58.52|1610 Czarado;1611 Novgorod (oc;1616 Novgorod (oc;1617 Czarado
Priozersk 30.14 61.03|1610 Czarado;1611 Korela (oc;1616 Korela (oc;1617 Suécia
Ivangorod 28.22 59.37|1611 Czarado;1612 Íngria (oc;1616 Íngria (oc;1617 Suécia
Astracã 48.04 46.35|1612 Czarado;1613 Astracã (I;1614 Czarado
Smolensk 32.05 54.78|1600 Czarado;1610 Czarado;1611 República das Du;1617 República das Du
Chernihiv 31.29 51.49|1603 Czarado;1604 Falso Dmitri I (;1605 Czarado;1612 Czarado;1617 Czarado
Kiev 30.52 50.45|1600 República das Du;1617 República das Du
Bratislava 17.11 48.15|1600 Monarquia;1605 Monarquia;1617 Monarquia
Košice 21.26 48.72|1600 Monarquia;1603 Monarquia;1604 Hungria de Est;1605 Hungria de Est;1606 Monarquia;1617 Monarquia
Nitra 18.09 48.31|1604 Monarquia;1605 Hungria de Est;1606 Monarquia
Budapeste_46 19.04 47.5|1600 Império Oto;1617 Império Oto
Esztergom 18.74 47.79|1600 Monarquia;1604 Monarquia;1605 Império Oto;1617 Império Oto
Székesfehérvár 18.41 47.19|1600 Império Oto;1601 Monarquia;1602 Império Oto
Oradea 21.92 47.06|1600 Monarquia;1605 Monarquia;1606 Principado da Tran;1617 Principado da Tran
Lipova 21.69 46.09|1602 Principado da Tran;1615 Principado da Tran;1616 Império Oto
Cluj 23.6 46.77|1600 Principado da Transilvânia (gov;1601 Principado da Transilvânia (vas;1602 Principado da Transilvânia (gov;1605 Principado da Transilvânia (rev;1606 Principado da Transilvânia (vas;1617 Principado da Transilvânia (vas
Bagdá 44.37 33.31|1600 Império Oto;1617 Império Oto
Alepo 37.16 36.2|1605 Império Oto;1606 Alepo;1607 Império Oto
Tabriz 46.29 38.08|1600 Império Oto;1602 Império Oto;1603 Pérsia;1617 Pérsia
Erivã 44.51 40.18|1600 Império Oto;1603 Império Oto;1604 Pérsia;1617 Pérsia
Ganja 46.36 40.68|1605 Império Oto;1606 Pérsia
Baku 49.87 40.38|1600 Império Oto;1606 Império Oto;1607 Pérsia;1617 Pérsia
Ardabil 48.29 38.25|1600 Pérsia;1617 Pérsia
Ormuz 56.46 27.09|1600 Ormuz (P;1617 Ormuz (P
Kandahar 65.71 31.62|1600 Império Mog;1617 Império Mog
Herat 62.2 34.34|1600 Pérsia;1617 Pérsia
Asirgarh 76.29 21.47|1600 Sultanato de Kha;1601 Império Mog
Udaipur 73.69 24.58|1600 Reino de Mewar;1614 Reino de Mewar;1615 Reinos rajp
Ahmadnagar 74.74 19.1|1600 Império Mog;1609 Império Mog;1610 Sultanato de Ahm;1615 Sultanato de Ahm;1616 Império Mog
Daulatabad 75.21 19.94|1600 Sultanato de Ahm;1617 Sultanato de Ahm
Bidar 77.52 17.91|1600 Sultanato de Bidar;1617 Sultanato de Bidar
Daca 90.41 23.81|1600 Bengala (B;1609 Bengala (B;1610 Império Mog
Sylhet 91.87 24.9|1611 Bengala (B;1612 Império Mog
Guwahati 91.74 26.14|1600 Koch Hajo;1612 Koch Hajo;1613 Império Mog
Agartala 91.28 23.83|1600 Reino de Trip;1617 Reino de Trip
Hooghly 88.39 22.9|1600 Hooghly;1617 Hooghly
Jaffna 80.02 9.7|1600 Reino de Jaf;1617 Reino de Jaf
Galle 80.22 6.06|1600 Ceilão P;1617 Ceilão P
Shigatse 88.88 29.27|1600 Tibete;1617 Tibete
Ava 95.98 21.86|1600 Reino de Ava;1609 Reino de Ava;1610 Reino de Toun
Prome 95.22 18.82|1600 Reino de Pro;1607 Reino de Pro;1608 Reino de Ava;1610 Reino de Toun
Taungu 96.43 18.94|1600 Reino de Tau;1609 Reino de Tau;1610 Reino de Toun
Sirião 96.25 16.77|1602 Reino de Mrauk;1603 Sirião;1612 Sirião;1613 Reino de Toun
Martaban 97.6 16.53|1612 Reino de Ayut;1613 Reino de Toun
Shenyang 123.43 41.8|1600 Dinastia Ming;1617 Dinastia Ming
Hetu_Ala 124.87 41.7|1600 Jurchéns de J;1615 Jurchéns de J;1616 Jin Posterior
Pequim 116.4 39.9|1600 Dinastia Ming;1617 Dinastia Ming
Manila 120.98 14.6|1600 Filipinas (Espanha);1617 Filipinas (Espanha)
Tainan 120.2 23.0|1600 Povos indígenas de T/Povos aborígenes;1617 Povos indígenas de T/Povos aborígenes
Surabaya 112.74 -7.26|1600 Ducado de Sur;1617 Ducado de Sur
Bandung 107.61 -6.91|1600 Reino de Sum;1617 Reino de Sum
Cirebon 108.56 -6.71|1600 Sultanato de Cir;1616 Sultanato de Cir;1617 Sultanato de Mat
Amboina 128.18 -3.7|1600 Amboina e Tidore (Portugal);1604 Amboina e Tidore (Portugal);1605 Índias Orientais Holandesas
Malaca 102.25 2.19|1600 Malaca;1617 Malaca
Fez -4.99 34.05|1600 Sultanato Saadiano (Marrocos);1603 Reino de Fez;1617 Reino de Fez
Marraquexe -7.99 31.63|1600 Sultanato Saadiano (Marrocos);1603 Marrocos (d;1611 Marrocos (d;1612 Domínio de Abu;1613 Marrocos (d
Larache -6.15 35.19|1602 Sultanato Saadiano (Marrocos);1610 Larache;1617 Larache
Luanda 13.25 -8.82|1600 Angola (Portugal);1617 Angola (Portugal)
Benguela 13.4 -12.58|1600 Povos bantos;1616 Povos bantos;1617 Angola (Portugal)
Mossuril 40.6 -14.95|1600 Moçambique;1617 Moçambique
Arguim -16.45 20.6|1600 Arguim (P;1617 Arguim (P
Salvador -38.5 -12.97|1600 Estado do Bra;1617 Estado do Bra
Recife -34.93 -8.06|1600 Estado do Bra;1617 Estado do Bra
São_Luís -44.28 -2.53|1611 Povos indígenas;1612 França Equ;1614 França Equ;1615 Estado do Bra
Belém -48.49 -1.45|1615 Povos indígenas;1616 Estado do Bra
Osorno -73.14 -40.57|1600 Capitania-Geral;1602 Capitania-Geral;1603 Wallmapu;1617 Wallmapu
Villarrica -72.23 -39.28|1601 Capitania-Geral;1602 Wallmapu
Quebec -71.21 46.81|1607 Nova França (posto de Tadoussac);1608 Nova França;1617 Nova França
Jamestown -76.78 37.21|1606 Povos algonquinos;1607 Colônias ing;1617 Colônias ing
Tobolsk 68.26 58.2|1600 Czarado;1617 Czarado
Tomsk 84.97 56.5|1603 Povos da Sibéria (evenques, iacutos, sam;1604 Czarado;1617 Czarado
Yeniseysk 92.17 58.45|1600 Povos da Sibéria (evenques, iacutos, sam;1617 Povos da Sibéria (evenques, iacutos, sam
Pilsen 13.38 49.75|1600 Monarquia de Habsburgo;1608 Monarquia de Habsburgo;1617 Monarquia de Habsburgo
Dorogobuzh 33.3 54.91|1600 Czarado da Rússia;1608 Falso Dmitri II (acampamento de Tushino);1617 República das Du
Starodub 32.77 52.59|1600 Czarado da Rússia;1608 Falso Dmitri II (acampamento de Tushino);1617 República das Du
Yerevan 44.51 40.18|1600 Império Otomano;1608 Pérsia;1617 Pérsia
Salé -6.8 34.04|1600 Sultanato Saadiano (Marrocos);1608 Reino de Fez (saadianos rivais);1617 Norte de Mar
Tétouan -5.4 35.55|1600 Sultanato Saadiano (Marrocos);1608 Reino de Fez (saadianos rivais);1617 Norte de Marrocos (al-
Rabat -6.83 34.0|1600 Sultanato Saadiano (Marrocos);1608 Reino de Fez (saadianos rivais);1617 Norte de Marrocos (al-
Baturyn 32.88 51.34|1600 Czarado da Rússia;1608 Falso Dmitri II (acampamento de Tushino);1617 Czarado da Rússia
Hlukhiv 33.91 51.68|1600 Czarado da Rússia;1608 Falso Dmitri II (acampamento de Tushino);1617 Czarado da Rússia
Marraquexe_45 -7.99 31.63|1600 Sultanato Saadiano (Marrocos);1608 Marrocos (d;1617 Marrocos (d
Annapolis_Royal -65.4 44.75|1600 Mi'kma'ki (mi'kmaq);1608 Acádia (micmacs; reivindicada pela Fran;1617 Acádia (Fr
Port-de-Paix -72.83 19.92|1600 Santo Domingo (Espanha);1608 Hispaniola;1617 Hispaniola
Port_Royal_Acádia -65.5 44.75|1600 Mi'kma'ki (mi'kmaq);1608 Acádia (micmacs; reivindicada pela Fran;1617 Acádia (F
Port_Royal -65.5 44.75|1600 Mi'kma'ki (mi'kmaq);1608 Acádia (micmacs; reivindicada pela Fran;1617 Acádia (F
Marrakech -7.99 31.63|1600 Sultanato Saadiano (Marrocos);1608 Marrocos (dinastia saad;1617 Marrocos (dinastia saad
Cap-Haïtien -72.2 19.76|1600 Santo Domingo (Espanha);1608 Hispaniola oc;1617 Hispaniola oc
Porto_Príncipe -72.34 18.54|1600 Santo Domingo (Espanha);1608 Hispaniola oc;1617 Hispaniola oc
Altenburg 12.43 50.99|1600 Ducado de Saxe-Weimar;1608 Ducado de Saxe-Alt;1617 Ducado de Saxe-Alt
Sulzbach 11.75 49.5|1600 Ducado do Palatinado-Neuburgo;1608 Ducado do Palatinado-Neuburgo;1617 Ducado do Palatinado-Sul
Velikiye_Luki 30.54 56.34|1600 Czarado;1608 Falso Dmitri II (acampamento de Tushino);1617 Czarado
Agadir -9.55 30.42|1600 Sultanato Saadiano (Marrocos);1608 Marrocos (dinastia saadiana);1617 Principado de Taz
Mehdia -6.65 34.26|1600 Sultanato Saadiano (Marrocos);1608 Reino de Fez (saadianos rivais);1617 La Mamora
Louisbourg -60.9 45.65|1608 Ilha do Cabo Bretão (Acádia francesa);1617 Acádia (Fr
Charlottetown -63.1 46.25|1608 Acádia (micmacs; reivindicada pela Fran;1617 Acádia (Fr
Vác 19.13 47.78|1600 Monarquia de Habsburgo;1608 Monarquia de Habsburgo;1617 Monarquia de Habsburgo
Brașov 25.6 45.65|1600 Principado da Transilvânia (governo impe;1608 Principado da Transilvânia (vassalo;1617 Principado da Transilvânia (vassalo
Palmares -36.05 -9.17|1600 Estado do Brasil (Portugal);1608 Quilombo;1617 Quilombo
Malang 112.63 -7.98|1600 Ducado de Surabaya e aliados (Madura, Tu;1608 Ducado de Surabaya e aliados (Madura, Tu;1617 Sultanato de Mat
Mirandola 11.07 44.89|1600 Principado de Mirandola;1608 Principado de Mirandola;1617 Ducado de Mir
Berlim 13.4 52.52|1600 Eleitorado de Brandemburgo;1608 Eleitorado de Brandemburgo;1617 Eleitorado de Brandemburgo
São_Petersburgo 30.35 59.93|1600 Czarado da Rússia;1608 Czarado da Rússia;1617 Suécia
Georgetown -58.16 6.81|1600 Povos indígenas;1608 Povos indígenas;1617 Essequibo
Tbilisi 44.79 41.72|1600 Reinos de Kartli e Kakheti (vassalos oto;1608 Reinos de Kartli e Kakheti (vassalos da ;1617 Reinos de Kartli e Kakheti (vassalos da 
Kapan 46.41 39.2|1600 Império Otomano;1608 Pérsia;1617 Pérsia
Şamaxı 48.64 40.63|1600 Império Otomano;1608 Pérsia;1617 Pérsia
Derbent 48.29 42.06|1600 Império Otomano;1608 Pérsia;1617 Pérsia
Pegu 96.48 17.34|1600 Reino de Taungu;1608 Sirião (Filipe de Brito);1617 Reino de Toun
Yangon 96.15 16.8|1600 Reino de Mrauk-U (Arracão);1608 Sirião (Filipe de Brito);1617 Reino de Toun
Saint_John -66.06 45.27|1608 Acádia;1617 Acádia
Ambon 128.18 -3.7|1600 Amboina e Tidore (Portugal);1608 Índias Orientais Hol;1617 Índias Orientais Hol
Fushun 123.92 41.87|1600 Dinastia Ming;1617 Dinastia Ming;1618 Jin Posterior
Bone 120.25 -4.54|1600 Reino de Bone;1610 Reino de Bone;1611 Sultanato de Gowa;1617 Sultanato de Gowa
Breslávia 17.03 51.11|1600 Monarquia de Habsburgo;1608 Monarquia de Habsburgo;1617 Monarquia de Habsburgo
Bautzen 14.42 51.18|1600 Monarquia de Habsburgo;1608 Monarquia de Habsburgo;1617 Monarquia de Habsburgo
Linz 14.29 48.31|1600 Monarquia;1608 Monarquia;1617 Monarquia
Frankenthal 8.35 49.53|1600 Eleitorado do Pal;1608 Eleitorado do Pal;1617 Eleitorado do Pal
Amberg 11.86 49.44|1600 Eleitorado do Palatinado;1608 Eleitorado do Palatinado;1617 Eleitorado do Palatinado
Mogúncia 8.27 50.0|1600 Eleitorado de Mog;1608 Eleitorado de Mog;1617 Eleitorado de Mog
Würzburg 9.93 49.79|1600 Principado-Bispado de W;1608 Principado-Bispado de W;1617 Principado-Bispado de W
Magdeburgo 11.63 52.13|1600 Arcebispado de Mag;1608 Arcebispado de Mag;1617 Arcebispado de Mag
Wismar 11.46 53.89|1600 Ducado de Meck;1608 Ducado de Meck;1617 Ducado de Meck
Güstrow 12.18 53.8|1600 Ducado de Meck;1608 Ducado de Meck;1617 Ducado de Meck
Stralsund 13.08 54.31|1600 Ducado da Pomerânia-Wolgast;1608 Ducado da Pomerânia-Wolgast;1617 Ducado da Pomerânia-Wolgast
Szczecin 14.55 53.43|1600 Ducado da Pomerânia-Stettin;1608 Ducado da Pomerânia-Stettin;1617 Ducado da Pomerânia-Stettin
Bremervörde 9.14 53.48|1600 Príncipe-Arc;1608 Príncipe-Arc;1617 Príncipe-Arc
Aarhus 10.15 56.16|1600 Dinamarca-N;1608 Dinamarca-N;1617 Dinamarca-N
Copenhague 12.57 55.68|1600 Dinamarca-N;1608 Dinamarca-N;1617 Dinamarca-N
Maastricht 5.69 50.85|1600 Países Baixos Espanhóis;1608 Países Baixos Espanhóis;1617 Países Baixos Espanhóis
Breda_NL 4.78 51.59|1600 República das Sete;1608 República das Sete;1617 República das Sete
Venlo 6.17 51.37|1600 Países Baixos Esp;1608 Países Baixos Esp;1617 Países Baixos Esp
Nancy 6.18 48.69|1600 Ducado da Lorena;1608 Ducado da Lorena;1617 Ducado da Lorena
La_Rochelle -1.15 46.16|1600 Reino da França;1608 Reino da França;1617 Reino da França
Pinerolo 7.33 44.88|1600 Ducado de Sab;1608 Ducado de Sab;1617 Ducado de Sab
Sondrio 9.87 46.17|1600 República das Três Ligas (Grisões);1608 República das Três Ligas (Grisões);1617 República das Três Ligas (Grisões)
Elbląg 19.4 54.15|1600 República das Du;1608 República das Du;1617 República das Du
Klaipėda 21.13 55.71|1600 Ducado da Prússia;1608 Ducado da Prússia;1617 Ducado da Prússia
Mossul 43.13 36.34|1600 Império Oto;1608 Império Oto;1617 Império Oto
Sana 44.21 15.35|1600 Império Otomano;1608 Império Otomano;1617 Império Otomano
Pune 73.86 18.52|1600 Sultanato de Ahm;1608 Sultanato de Ahm;1617 Sultanato de Ahm
Tsaparang 79.67 31.48|1600 Reino de Guge;1608 Reino de Guge;1617 Reino de Guge
Kaiyuan 124.04 42.54|1600 Dinastia Ming;1608 Dinastia Ming;1617 Dinastia Ming
Jinzhou 121.13 41.1|1600 Dinastia Ming;1608 Dinastia Ming;1617 Dinastia Ming
Keelung 121.74 25.13|1600 Povos indígenas de T/Povos aborígenes;1608 Povos indígenas de T/Povos aborígenes;1617 Povos indígenas de T/Povos aborígenes
Jacarta 106.83 -6.18|1600 Sultanato de Banten;1608 Sultanato de Banten;1617 Sultanato de Banten
Mombaça 39.68 -4.05|1600 Mombaça (Portugal);1608 Mombaça (Portugal);1617 Mombaça (Portugal)
Ilha_de_Moçambique 40.72 -15.03|1600 *;1608 *;1617 *
Plymouth_MA -70.67 41.96|1600 Povos algonquinos do litoral (powhatans,;1608 Povos algonquinos do litoral (powhatans,;1617 Povos algonquinos do litoral (powhatans,
Boston -71.06 42.36|1600 Povos algonquinos do litoral (powhatans,;1608 Povos algonquinos do litoral (powhatans,;1617 Povos algonquinos do litoral (powhatans,
Nova_Amsterdã -73.98 40.75|1600 Lenapes;1608 Lenapes;1617 Lenapes
Yakutsk 129.73 62.03|1600 Povos da Sibéria (evenques, iacutos, sam;1608 Povos da Sibéria (evenques, iacutos, sam;1617 Povos da Sibéria (evenques, iacutos, sam
Azov 39.42 47.11|1600 Azov (fort;1608 Azov (fort;1617 Azov (fort
Fiľakovo 19.82 48.27|1600 Monarquia;1608 Monarquia;1617 Monarquia
Landau 8.12 49.2|1600 Cidade Livre de Land;1608 Cidade Livre de Land;1617 Cidade Livre de Land
Quilengues 14.08 -14.08|1600 Povos bantos;1608 Povos bantos;1617 Povos bantos
Caconda 15.06 -13.74|1600 Povos bantos;1608 Povos bantos;1617 Povos bantos
Kołobrzeg 15.6 54.15|1600 Ducado da Pomerânia-Stettin;1608 Ducado da Pomerânia-Stettin;1617 Ducado da Pomerânia-Stettin
Colmar 7.36 48.08|1600 Alsácia (bispado de Estrasburgo, Décapol;1608 Alsácia (bispado de Estrasburgo, Décapol;1617 Alsácia (bispado de Estrasburgo, Décapol
Providência -81.37 13.35|1600 Vice-Reino do Peru (Espanha);1608 Vice-Reino do Peru (Espanha);1617 Vice-Reino do Peru (Espanha)
Philippsburg 8.45 49.23|1600 Principado-Bispado de Esp;1608 Principado-Bispado de Esp;1617 Principado-Bispado de Esp
Lębork 17.75 54.54|1600 Ducado da Pomerânia-Stettin;1608 Ducado da Pomerânia-Stettin;1617 Ducado da Pomerânia-Stettin
Tobago -60.7 11.23|1600 Tobago (caribes);1608 Tobago (caribes);1617 Tobago (caribes)
Erfurt 11.03 50.98|1600 Cidade de E;1608 Cidade de E;1617 Cidade de E
Gryfino_leste 14.6 53.25|1600 Ducado da Pomerânia-Stettin;1608 Ducado da Pomerânia-Stettin;1617 Ducado da Pomerânia-Stettin
Karlsruhe 8.4 49.01|1600 Margraviato de Baden-Durlach;1608 Margraviato de Baden-Durlach;1617 Margraviato de Baden-Durlach
Mannheim 8.47 49.49|1600 Eleitorado do Palatinado;1608 Eleitorado do Palatinado;1617 Eleitorado do Palatinado
Casale 8.45 45.13|1600 Ducado de Mântua;1608 Ducado de Mântua;1617 Ducado de Mântua
Jelgava 23.72 56.65|1600 Ducado da Cur;1608 Ducado da Cur;1617 Ducado da Cur
Kassa_Košice 21.26 48.72|1600 Monarquia;1608 Monarquia;1617 Monarquia
Satu_Mare 22.88 47.79|1600 Monarquia;1608 Monarquia;1617 Monarquia
Saarbrücken 7.0 49.24|1600 Condados de Nassau;1608 Condados de Nassau;1617 Condados de Nassau
Nova_York -73.95 40.72|1600 Lenapes;1608 Lenapes;1617 Lenapes
Hanôver 9.73 52.37|1600 Principado de Brunsvique-Wolfenbüttel;1608 Principado de Brunsvique-Wolfenbüttel;1617 Principado de Brunsvique-Wolfenbüttel
Fenestrelle 7.05 45.04|1600 Ducado de Saboia;1608 Ducado de Saboia;1617 Ducado de Saboia
Braunau 13.04 48.26|1600 Ducado da Baviera;1608 Ducado da Baviera;1617 Ducado da Baviera
Montreal_ -73.6 45.5|1600 Caçadores-coletores da floresta subártic;1608 Caçadores-coletores da floresta subártic;1617 Caçadores-coletores da floresta subártic
Yining 81.33 43.92|1600 Oirates (dörbetes, torgutes, khoshut e z;1608 Oirates (dörbetes, torgutes, khoshut e z;1617 Oirates (dörbetes, torgutes, khoshut e z
Surabaia 112.7 -7.3|1600 Ducado de Surabaya e aliados (Madura, Tu;1608 Ducado de Surabaya e aliados (Madura, Tu;1617 Ducado de Surabaya e aliados (Madura, Tu
Aden 45.03 12.79|1600 Império Otomano;1608 Império Otomano;1617 Império Otomano
Áden 45.0 12.79|1600 Império Otomano;1608 Império Otomano;1617 Império Otomano
Emden 7.21 53.37|1600 Condado da Frísia Oriental;1608 Condado da Frísia Oriental;1617 Condado da Frísia Oriental
Frankfurt 8.68 50.11|1600 Cidade Livre;1608 Cidade Livre;1617 Cidade Livre
Urumqi 87.6 43.8|1600 Oirates (dörbetes, torgutes, khoshut e z;1608 Oirates (dörbetes, torgutes, khoshut e z;1617 Oirates (dörbetes, torgutes, khoshut e z
Montreal -73.57 45.5|1600 Caçadores-coletores da floresta subártic;1608 Caçadores-coletores da floresta subártic;1617 Caçadores-coletores da floresta subártic
Rastatt 8.2 48.86|1600 Margraviato de Baden-Durlach;1608 Margraviato de Baden-Durlach;1617 Margraviato de Baden-Durlach
Elista 44.27 46.31|1600 Grande Horda Nogai;1608 Grande Horda Nogai;1617 Grande Horda Nogai
Saná 44.21 15.35|1600 Império Otomano;1608 Império Otomano;1617 Império Otomano
Savanur 75.33 14.97|1600 Savanur (senhorio sob Bijapur);1608 Savanur (senhorio sob Bijapur);1617 Savanur (senhorio sob Bijapur)
Pointe-à-Pitre -61.53 16.24|1600 Caribes;1608 Caribes;1617 Caribes
Kinmen 118.37 24.45|1600 Dinastia Ming;1608 Dinastia Ming;1617 Dinastia Ming
Hong_Kong 114.15 22.35|1600 Dinastia Ming;1608 Dinastia Ming;1617 Dinastia Ming
Bogor 106.8 -6.6|1600 Sultanato de Banten;1608 Sultanato de Banten;1617 Sultanato de Banten
Lučenec_Sul 19.66 48.2|1600 Monarquia de Hab;1608 Monarquia de Hab;1617 Monarquia de Hab
Palembang 104.75 -2.98|1600 Reino de Palembang;1608 Reino de Palembang;1617 Reino de Palembang
Harar 42.12 9.31|1600 Imamato de Aussa;1608 Imamato de Aussa;1617 Imamato de Aussa
Guastalla 10.65 44.92|1600 Condado de Gua;1608 Condado de Gua;1617 Condado de Gua
Turim 7.68 45.07|1600 Ducado de Sab;1608 Ducado de Sab;1617 Ducado de Sab
Halberstadt 11.05 51.9|1600 Principado-Bispado de Halb;1608 Principado-Bispado de Halb;1617 Principado-Bispado de Halb
Moca 43.25 13.32|1600 Império Oto;1608 Império Oto;1617 Império Oto
Mascate 58.55 23.6|1600 Mascate e pra;1608 Mascate e pra;1617 Mascate e pra
Lassa 91.1 29.65|1600 Tibete (d;1608 Tibete (d;1617 Tibete (d
Nashik 73.79 20.0|1600 Sultanato de Ahm;1608 Sultanato de Ahm;1617 Sultanato de Ahm
Hyderabad 78.47 17.38|1600 Sultanato de Gol;1608 Sultanato de Gol;1617 Sultanato de Gol
Gingee 79.42 12.25|1600 Naiaques;1608 Naiaques;1617 Naiaques
Vellore 79.13 12.92|1600 Vijayanagara;1608 Vijayanagara;1617 Vijayanagara
Granada -61.68 12.12|1600 Granada (car;1608 Granada (car;1617 Granada (car
Sedan 4.94 49.7|1600 Principado de Sed;1608 Principado de Sed;1617 Principado de Sed
Timbuctu -3.0 16.75|1600 Paxalato;1608 Paxalato;1617 Paxalato
Ceuta -5.32 35.888|1600 Ceuta (P;1608 Ceuta (P;1617 Ceuta (P
Lhasa 91.1 29.65|1600 Tibete (d;1608 Tibete (d;1617 Tibete (d
Dege 98.58 31.81|1600 Kham;1608 Kham;1617 Kham
Limerick -8.6 52.65|1600 Reino da Irlanda;1608 Reino da Irlanda;1617 Reino da Irlanda
Galway -8.95 53.3|1600 Reino da Irlanda;1608 Reino da Irlanda;1617 Reino da Irlanda
Olivença -7.1 38.68|1600 Espanha;1608 Espanha;1617 Espanha
Vinnytsia 28.47 49.23|1600 República das Duas Naç;1608 República das Duas Naç;1617 República das Duas Naç
Kunming 102.71 25.05|1600 Dinastia Ming;1608 Dinastia Ming;1617 Dinastia Ming
Guiyang 106.7 26.6|1600 Dinastia Ming;1608 Dinastia Ming;1617 Dinastia Ming
Guilin 110.28 25.28|1600 Dinastia Ming;1608 Dinastia Ming;1617 Dinastia Ming
Zhoushan 122.1 30.05|1600 Dinastia Ming;1608 Dinastia Ming;1617 Dinastia Ming
Xiamen_45 118.1 24.5|1600 Dinastia Ming;1608 Dinastia Ming;1617 Dinastia Ming
Santa_Cruz_45 -64.75 17.73|1600 None;1608 None;1617 None
Kolar 78.13 13.14|1600 Vijayanagara (dinastia;1608 Vijayanagara (dinastia;1617 Vijayanagara (dinastia
Pereiaslav 31.45 50.07|1600 República das Duas Naç;1608 República das Duas Naç;1617 República das Duas Naç
Chyhyryn 32.66 49.08|1600 República das Duas Naç;1608 República das Duas Naç;1617 República das Duas Naç
Bratslav 28.94 48.82|1600 República das Duas Naç;1608 República das Duas Naç;1617 República das Duas Naç
Bila_Tserkva 30.11 49.8|1600 República das Duas Naç;1608 República das Duas Naç;1617 República das Duas Naç
Kyiv 30.52 50.45|1600 República das Duas Naç;1608 República das Duas Naç;1617 República das Duas Naç
Xiamen 118.1 24.47|1600 Dinastia Ming;1608 Dinastia Ming;1617 Dinastia Ming
Raigad 73.44 18.23|1600 Sultanato de Ahmadnaga;1608 Sultanato de Ahmadnaga;1617 Sultanato de Ahmadnaga
Santa_Cruz -64.75 17.73|1600 None;1608 None;1617 None
Freiburg 7.85 48.0|1600 Monarquia;1608 Monarquia;1617 Monarquia
Tânger -5.81 35.78|1600 Tânger (Port;1608 Tânger (Port;1617 Tânger (Port
Gota 10.7 50.95|1600 Ducado de Saxe-Weimar;1608 Ducado de Saxe-Weimar;1617 Ducado de Saxe-Weimar
Fort-Dauphin 46.98 -25.0|1600 Betsimisarakas, betsil;1608 Betsimisarakas, betsil;1617 Betsimisarakas, betsil
Poltava 34.55 49.59|1600 República das Duas Naç;1608 República das Duas Naç;1617 República das Duas Naç
Madras 80.27 13.08|1600 Vijayanagara (dinastia;1608 Vijayanagara (dinastia;1617 Vijayanagara (dinastia
Gurramkonda 78.58 13.78|1600 Vijayanagara (dinastia;1608 Vijayanagara (dinastia;1617 Vijayanagara (dinastia
Kadapa 78.82 14.47|1600 Vijayanagara (dinastia;1608 Vijayanagara (dinastia;1617 Vijayanagara (dinastia
Arcot 79.33 12.9|1600 Vijayanagara (dinastia;1608 Vijayanagara (dinastia;1617 Vijayanagara (dinastia
Porto_Longone 10.4 42.77|1600 Espanha;1608 Espanha;1617 Espanha
Bremen_Stade 9.47 53.6|1600 Príncipe-Arcebispado d;1608 Príncipe-Arcebispado d;1617 Príncipe-Arcebispado d
Nizhnekolymsk 160.9 68.5|1600 Povos da Sibéria (even;1608 Povos da Sibéria (even;1617 Povos da Sibéria (even
Xining 101.77 36.62|1600 Dinastia Ming;1608 Dinastia Ming;1617 Dinastia Ming
Golmud 94.9 36.4|1600 Kokonor (mongóis);1608 Kokonor (mongóis);1617 Kokonor (mongóis)
Castries -60.99 14.01|1600 Caribes;1608 Caribes;1617 Caribes
Richmond -77.44 37.54|1600 Povos algonquinos do l;1608 Povos algonquinos do l;1617 Povos algonquinos do l
Belize -88.2 17.5|1600 Vice-Reino da Nova Esp;1608 Vice-Reino da Nova Esp;1617 Vice-Reino da Nova Esp
Aberdeen -2.15 57.15|1600 Reino da Esc;1608 Reino da Esc;1617 Reino da Esc
Inverness -4.25 57.47|1600 Reino da Esc;1608 Reino da Esc;1617 Reino da Esc
Montmédy 5.37 49.52|1600 Países Baixos Esp;1608 Países Baixos Esp;1617 Países Baixos Esp
Lille 3.06 50.63|1600 Países Baixos Esp;1608 Países Baixos Esp;1617 Países Baixos Esp
Ypres 2.88 50.85|1600 Países Baixos Esp;1608 Países Baixos Esp;1617 Países Baixos Esp
Orange 4.81 44.14|1600 Principado de Or;1608 Principado de Or;1617 Principado de Or
Varsóvia 21.01 52.23|1600 República das Du;1608 República das Du;1617 República das Du
Lviv 24.03 49.84|1600 República das Du;1608 República das Du;1617 República das Du
Vilnius 25.28 54.69|1600 República das Du;1608 República das Du;1617 República das Du
Kharkiv 36.23 49.99|1600 Czarado;1608 Czarado;1617 Czarado
Copenhague_45 12.53 55.67|1600 Dinamarca-N;1608 Dinamarca-N;1617 Dinamarca-N
Malmö 13.05 55.58|1600 Dinamarca-N;1608 Dinamarca-N;1617 Dinamarca-N
Trondheim 10.4 63.4|1600 Dinamarca-N;1608 Dinamarca-N;1617 Dinamarca-N
Lugoj 21.9 45.69|1600 Principado da Tran;1608 Principado da Tran;1617 Principado da Tran
Budapeste_45 19.04 47.5|1600 Império Oto;1608 Império Oto;1617 Império Oto
Bratislava_45 17.11 48.17|1600 Monarquia;1608 Monarquia;1617 Monarquia
Chita 113.5 52.05|1600 Transba;1608 Transba;1617 Transba
Colombo 79.88 6.93|1600 Ceilão P;1608 Ceilão P;1617 Ceilão P
Kandy 80.63 7.29|1600 Reino de Kandy;1608 Reino de Kandy;1617 Reino de Kandy
Mangalore 74.86 12.88|1600 Praças portuguesas do Can;1608 Praças portuguesas do Can;1617 Praças portuguesas do Can
Nagapattinam 79.83 10.77|1600 Nagapattinam;1608 Nagapattinam;1617 Nagapattinam
Ha_Tinh 105.88 18.34|1600 Đại Việt (d;1608 Đại Việt (d;1617 Đại Việt (d
Nha_Trang 109.17 12.25|1600 Champa (K;1608 Champa (K;1617 Champa (K
Cidade_do_Cabo 18.45 -33.95|1600 Povos cois;1608 Povos cois;1617 Povos cois
Kingston_Jamaica -76.8 18.02|1600 Jamaica (Es;1608 Jamaica (Es;1617 Jamaica (Es
Paramaribo -55.2 5.82|1600 Povos da Gui;1608 Povos da Gui;1617 Povos da Gui
Erie_PA -80.08 42.1|1600 Eries;1608 Eries;1617 Eries
Melilla -2.945 35.285|1600 Espanha;1608 Espanha;1617 Espanha
Philippeville 4.54 50.2|1600 Países Baixos Esp;1608 Países Baixos Esp;1617 Países Baixos Esp
Mariembourg 4.52 50.1|1600 Países Baixos Esp;1608 Países Baixos Esp;1617 Países Baixos Esp
Minsk 27.57 53.9|1600 República das D;1608 República das D;1617 República das D
Nerchinsk 116.55 51.98|1600 Transbai;1608 Transbai;1617 Transbai
Caiena -52.33 4.92|1600 Povos da Gui;1608 Povos da Gui;1617 Povos da Gui
Mortara 8.74 45.25|1600 Espanha;1608 Espanha;1617 Espanha
Perth -3.43 56.4|1600 Reino da Esc;1608 Reino da Esc;1617 Reino da Esc
Saint-Louis -16.5 16.03|1600 Povos e che;1608 Povos e che;1617 Povos e che
Budapeste 19.04 47.5|1600 Império Oto;1608 Império Oto;1617 Império Oto
Debrecen 21.63 47.53|1600 Principado da Trans;1608 Principado da Trans;1617 Principado da Trans
Eger 20.37 47.9|1600 Império Oto;1608 Império Oto;1617 Império Oto
Komárno 18.13 47.76|1600 Monarquia;1608 Monarquia;1617 Monarquia
Belgrado 20.46 44.8|1600 Império Oto;1608 Império Oto;1617 Império Oto
Skradin 15.93 43.82|1600 Império Oto;1608 Império Oto;1617 Império Oto
Zadar 15.23 44.12|1600 República de V;1608 República de V;1617 República de V
Heraclião 25.13 35.33|1600 República de V;1608 República de V;1617 República de V
Chania 24.02 35.5|1600 Império Oto;1608 Império Oto;1617 Império Oto
Bruxelas 4.35 50.85|1600 Países Baixos Esp;1608 Países Baixos Esp;1617 Países Baixos Esp
Cambrai 3.24 50.18|1600 Países Baixos Esp;1608 Países Baixos Esp;1617 Países Baixos Esp
Dinant 4.92 50.255|1600 Principado-Bispado de L;1608 Principado-Bispado de L;1617 Principado-Bispado de L
Besançon 6.02 47.24|1600 Franco-Condado (Esp;1608 Franco-Condado (Esp;1617 Franco-Condado (Esp
Estrasburgo 7.75 48.58|1600 Cidade Livre;1608 Cidade Livre;1617 Cidade Livre
Zweibrücken 7.36 49.25|1600 Ducado do Pal;1608 Ducado do Pal;1617 Ducado do Pal
Amsterdã 4.9 52.37|1600 República das Sete;1608 República das Sete;1617 República das Sete
Halle 11.97 51.48|1600 Arcebispado;1608 Arcebispado;1617 Arcebispado
Brunsvique 10.52 52.27|1600 Cidade de B;1608 Cidade de B;1617 Cidade de B
Oldenburg 8.21 53.14|1600 Condado de Old;1608 Condado de Old;1617 Condado de Old
Weimar 11.33 50.98|1600 Ducado de Saxe-Wei;1608 Ducado de Saxe-Wei;1617 Ducado de Saxe-Wei
Neuburg 11.18 48.73|1600 Ducado do Palatinado-Neu;1608 Ducado do Palatinado-Neu;1617 Ducado do Palatinado-Neu
Khotyn 26.49 48.51|1600 Principado da Mol;1608 Principado da Mol;1617 Principado da Mol
Hualien 121.55 23.98|1600 Povos indígenas de T;1608 Povos indígenas de T;1617 Povos indígenas de T
Kashgar 75.99 39.47|1600 Canato de Y;1608 Canato de Y;1617 Canato de Y
Hami 93.5 42.8|1600 Canato de Y;1608 Canato de Y;1617 Canato de Y
Chittagong 91.83 22.35|1600 Reino de Mrauk;1608 Reino de Mrauk;1617 Reino de Mrauk
Cooch_Behar 89.45 26.32|1600 Reino de Cooch;1608 Reino de Cooch;1617 Reino de Cooch
Mumbai 72.88 19.07|1600 Província do Norte;1608 Província do Norte;1617 Província do Norte
Cochim 76.26 9.95|1600 Praças port;1608 Praças port;1617 Praças port
Quilon 76.6 8.9|1600 Praças port;1608 Praças port;1617 Praças port
Thanjavur 79.13 10.79|1600 Reino de Thanjavur (nai;1608 Reino de Thanjavur (nai;1617 Reino de Thanjavur (nai
Baçorá 47.78 30.5|1600 Eialete;1608 Eialete;1617 Eialete
Hofuf 49.58 25.38|1600 Império Oto;1608 Império Oto;1617 Império Oto
Cao_Bằng 106.26 22.67|1600 Cao;1608 Cao;1617 Cao
Hanói 105.85 21.03|1600 Đại;1608 Đại;1617 Đại
Semarang 110.42 -7.1|1600 Sultanato de Mat;1608 Sultanato de Mat;1617 Sultanato de Mat
Banten 106.15 -6.12|1600 Sultanato de Ban;1608 Sultanato de Ban;1617 Sultanato de Ban
Padang 100.4 -0.93|1600 Sultanato de Ac;1608 Sultanato de Ac;1617 Sultanato de Ac
Guam 144.79 13.45|1600 Guam (c;1608 Guam (c;1617 Guam (c
Filadélfia -75.17 39.98|1600 Lenapes;1608 Lenapes;1617 Lenapes
Santa_Fé -105.94 35.69|1600 Vice-Reino da N;1608 Vice-Reino da N;1617 Vice-Reino da N
Colônia_do_Sacramento -57.75 -34.42|1600 Vice-Reino do P;1608 Vice-Reino do P;1617 Vice-Reino do P
Cafayate -65.98 -26.07|1600 Vales;1608 Vales;1617 Vales
Ayawaso -0.28 5.68|1600 Reino de Acra;1608 Reino de Acra;1617 Reino de Acra
Pungo_Andongo 15.58 -9.67|1600 Reino do Nd;1608 Reino do Nd;1617 Reino do Nd
Bulawayo 28.58 -20.15|1600 Reino de Butua;1608 Reino de Butua;1617 Reino de Butua
Pristina 21.17 42.66|1600 Império Otomano;1608 Império Otomano;1617 Império Otomano
Podgorica 19.26 42.44|1600 Império Otomano;1608 Império Otomano;1617 Império Otomano
Bratislava_44 17.11 48.15|1600 Monarquia;1608 Monarquia;1617 Monarquia
São_Tomé_de_Meliapor 80.25 13.02|1600 São Tomé de Meliapor (Portugal;1608 São Tomé de Meliapor (Portugal;1617 São Tomé de Meliapor (Portugal
Timișoara 21.23 45.75|1600 Império Oto;1608 Império Oto;1617 Império Oto
Sarajevo 18.41 43.86|1600 Império Oto;1608 Império Oto;1617 Império Oto
Zagreb 15.98 45.81|1600 Monarquia;1608 Monarquia;1617 Monarquia
Mostar 17.81 43.34|1600 Império Oto;1608 Império Oto;1617 Império Oto
Split 16.45 43.52|1600 República de Ven;1608 República de Ven;1617 República de Ven
Dubrovnik 18.1 42.65|1600 República de Rag;1608 República de Rag;1617 República de Rag
Lefkada 20.7 38.75|1600 Império Oto;1608 Império Oto;1617 Império Oto
Corfu 19.9 39.6|1600 República de Ven;1608 República de Ven;1617 República de Ven
Tessalônica 22.95 40.65|1600 Império Oto;1608 Império Oto;1617 Império Oto
Iași 27.59 47.16|1600 Principado da Mol;1608 Principado da Mol;1617 Principado da Mol
Bucareste 26.1 44.43|1600 Principado da Val;1608 Principado da Val;1617 Principado da Val
Abakan 91.4 53.7|1600 Quirguizes;1608 Quirguizes;1617 Quirguizes
Urga 106.9 47.92|1600 Mongóis;1608 Mongóis;1617 Mongóis
Luxemburgo 6.13 49.61|1600 Países Baixos Esp;1608 Países Baixos Esp;1617 Países Baixos Esp
Milão 9.19 45.46|1600 Espanha;1608 Espanha;1617 Espanha
Gênova 8.93 44.41|1600 República de Gên;1608 República de Gên;1617 República de Gên
Madri -3.7 40.42|1600 Espanha;1608 Espanha;1617 Espanha
Orã -0.64 35.7|1600 Orã;1608 Orã;1617 Orã
Isfahan 51.67 32.65|1600 Pérsia;1608 Pérsia;1617 Pérsia
Délhi 77.2 28.65|1600 Império Mog;1608 Império Mog;1617 Império Mog
Goa 73.9 15.5|1600 Goa;1608 Goa;1617 Goa
Saigon 106.7 10.78|1600 Reino do Camb;1608 Reino do Camb;1617 Reino do Camb
Québec -71.21 46.81|1600 Nova Fran;1608 Nova Fran;1617 Nova Fran
Nojpetén -89.89 16.93|1600 Reino Itzá;1608 Reino Itzá;1617 Reino Itzá
Cidade_do_México -99.13 19.43|1600 Vice-Reino da Nova;1608 Vice-Reino da Nova;1617 Vice-Reino da Nova
Havana -82.38 23.13|1600 Cuba/Capitania;1608 Cuba/Capitania;1617 Cuba/Capitania
Lima -77.03 -12.05|1600 Vice-Reino do Pe;1608 Vice-Reino do Pe;1617 Vice-Reino do Pe
Santiago -70.65 -33.45|1600 Capitania-Geral do Ch;1608 Capitania-Geral do Ch;1617 Capitania-Geral do Ch
Hotin 26.49 48.51|1600 Principado da Moldávia;1608 Principado da Moldávia;1617 Principado da Moldávia
Thatta 67.92 24.75|1600 Império Mogol;1608 Império Mogol;1617 Império Mogol
Buda 19.04 47.5|1600 Império Oto;1608 Império Oto;1617 Império Oto
Gante 3.72 51.05|1600 Países Baixos Espanhóis;1608 Países Baixos Espanhóis;1617 Países Baixos Espanhóis
Lêucade 20.7 38.83|1600 Império Oto;1608 Império Oto;1617 Império Oto
Machilipatnam 81.14 16.19|1600 Sultanato de Gol;1608 Sultanato de Gol;1617 Sultanato de Gol
Hyderabad_Decão 78.47 17.38|1600 Sultanato de Gol;1608 Sultanato de Gol;1617 Sultanato de Gol
Petropavlovsk-Kamchatski 158.65 53.02|1600 Itelmenes;1608 Itelmenes;1617 Itelmenes
Hyderabad-Sind 68.37 25.39|1600 Império Mog;1608 Império Mog;1617 Império Mog
Bencoolen 102.26 -3.8|1600 Sumatra;1608 Sumatra;1617 Sumatra
Lexington -84.5 38.04|1600 Vale do Ohio;1608 Vale do Ohio;1617 Vale do Ohio
Columbus -83.0 39.96|1600 Vale do Ohio;1608 Vale do Ohio;1617 Vale do Ohio
Alessandria 8.61 44.91|1600 Espanha;1608 Espanha;1617 Espanha
Barcelonnette 6.65 44.39|1600 Ducado de Sab;1608 Ducado de Sab;1617 Ducado de Sab
Finale 8.34 44.17|1600 Espanha;1608 Espanha;1617 Espanha
Cagliari 9.11 39.22|1600 Espanha;1608 Espanha;1617 Espanha
Palermo 13.36 38.12|1600 Espanha;1608 Espanha;1617 Espanha
Merano 11.16 46.67|1600 Monarquia;1608 Monarquia;1617 Monarquia
Liège 5.57 50.64|1600 Principado-Bispado de Liège;1608 Principado-Bispado de Liège;1617 Principado-Bispado de Liège
Celle 10.08 52.62|1600 Principado de Lun;1608 Principado de Lun;1617 Principado de Lun
Kiel 10.13 54.32|1600 Ducado de Hol;1608 Ducado de Hol;1617 Ducado de Hol
Quedlinburg 11.15 51.79|1600 Estados men;1608 Estados men;1617 Estados men
Nordhausen 10.79 51.5|1600 Estados men;1608 Estados men;1617 Estados men
Neuchâtel 6.93 47.0|1600 Principado de Neu;1608 Principado de Neu;1617 Principado de Neu
Mahón 4.26 39.88|1600 Espanha;1608 Espanha;1617 Espanha
Trípoli 13.18 32.88|1600 Tripolitânia ot;1608 Tripolitânia ot;1617 Tripolitânia ot
Narva 28.17 59.37|1600 Suécia;1608 Suécia;1617 Suécia
Vyborg 28.73 60.71|1600 Suécia;1608 Suécia;1617 Suécia
Turku 22.27 60.45|1600 Suécia;1608 Suécia;1617 Suécia
Estocolmo 18.07 59.33|1600 Suécia;1608 Suécia;1617 Suécia
Jodhpur 73.02 26.29|1600 Império Mog;1608 Império Mog;1617 Império Mog
Kumasi -1.62 6.69|1600 Estados ax;1608 Estados ax;1617 Estados ax
Luang_Prabang 102.14 19.89|1600 Reino de Lan;1608 Reino de Lan;1617 Reino de Lan
Vientiane 102.61 17.96|1600 Reino de Lan;1608 Reino de Lan;1617 Reino de Lan
Paramushir 155.8 50.35|1600 Ainus;1608 Ainus;1617 Ainus
Simushir 152.0 47.0|1600 Ainus;1608 Ainus;1617 Ainus
Kunashir 145.9 44.15|1600 Ainus;1608 Ainus;1617 Ainus
Novara 8.62 45.45|1600 Espanha;1608 Espanha;1617 Espanha
Vigevano 8.86 45.32|1600 Espanha;1608 Espanha;1617 Espanha
Sassari 8.56 40.73|1600 Espanha;1608 Espanha;1617 Espanha
Bari 16.87 41.1|1600 Espanha;1608 Espanha;1617 Espanha
Orbetello 11.21 42.46|1600 Espanha;1608 Espanha;1617 Espanha
Helsinque 24.94 60.17|1600 Suécia;1608 Suécia;1617 Suécia
Savonlinna 28.88 61.87|1600 Suécia;1608 Suécia;1617 Suécia
Kythira 23.0 36.2|1600 República de Ven;1608 República de Ven;1617 República de Ven
Ramanathapuram 78.83 9.37|1600 Reino de Mad;1608 Reino de Mad;1617 Reino de Mad
Nassau -77.35 25.06|1600 Bahamas;1608 Bahamas;1617 Bahamas
Farrukhabad 79.58 27.40|1600 Império Mog;1608 Império Mog;1617 Império Mog
Ha_Tien 104.49 10.38|1600 Reino do Cam;1608 Reino do Cam;1617 Reino do Cam
Champasak 105.87 14.89|1600 Reino de Lan;1608 Reino de Lan;1617 Reino de Lan
Anadyr 177.0 64.8|1600 Chukotka;1608 Chukotka;1617 Chukotka
Barnaul 83.77 53.35|1600 Altai;1608 Altai;1617 Altai
Iqaluit -68.52 63.75|1600 Inuítes;1608 Inuítes;1617 Inuítes
Kuujjuaq -68.4 58.1|1600 Innus;1608 Innus;1617 Innus
Parma 10.33 44.8|1600 Ducado de Parma (Far;1608 Ducado de Parma (Far;1617 Ducado de Parma (Far
Bastia 9.45 42.7|1600 República de Gên;1608 República de Gên;1617 República de Gên
Corte 9.15 42.31|1600 República de Gên;1608 República de Gên;1617 República de Gên
Bergen_op_Zoom 4.29 51.49|1600 República das Sete;1608 República das Sete;1617 República das Sete
Hanau 8.92 50.13|1600 Condado de Han;1608 Condado de Han;1617 Condado de Han
Kazan 49.12 55.79|1600 Czarado;1608 Czarado;1617 Czarado
Kragujevac 20.92 44.02|1600 Império Oto;1608 Império Oto;1617 Império Oto
Craiova 23.8 44.32|1600 Principado da Val;1608 Principado da Val;1617 Principado da Val
Imotski 17.21 43.45|1600 Império Oto;1608 Império Oto;1617 Império Oto
San_Sebastián -1.98 43.32|1600 Reino da Esp/Espanha;1608 Reino da Esp/Espanha;1617 Reino da Esp/Espanha
Nikopol 34.4 47.57|1600 Sich;1608 Sich;1617 Sich
Rasht 49.58 37.28|1600 Pérsia;1608 Pérsia;1617 Pérsia
Shiraz 52.54 29.6|1600 Pérsia;1608 Pérsia;1617 Pérsia
Teerã 51.40 35.69|1600 Pérsia;1608 Pérsia;1617 Pérsia
Kerman 57.08 30.28|1600 Pérsia;1608 Pérsia;1617 Pérsia
Gorgan 54.44 36.84|1600 Pérsia;1608 Pérsia;1617 Pérsia
Mashhad 59.6 36.3|1600 Pérsia;1608 Pérsia;1617 Pérsia
Cabul 69.17 34.53|1600 Império Mog;1608 Império Mog;1617 Império Mog
Murshidabad 88.27 24.18|1600 Império Mog;1608 Império Mog;1617 Império Mog
Cuttack 85.88 20.46|1600 Império Mog;1608 Império Mog;1617 Império Mog
Patna 85.14 25.6|1600 Império Mog;1608 Império Mog;1617 Império Mog
Lucknow 80.95 26.85|1600 Império Mog;1608 Império Mog;1617 Império Mog
Benares 82.97 25.32|1600 Império Mog;1608 Império Mog;1617 Império Mog
Bharatpur 77.49 27.22|1600 Império Mog;1608 Império Mog;1617 Império Mog
Surat 72.83 21.2|1600 Império Mog;1608 Império Mog;1617 Império Mog
Bharuch 72.99 21.7|1600 Império Mog;1608 Império Mog;1617 Império Mog
Trivandrum 76.94 8.52|1600 Reino de Ven;1608 Reino de Ven;1617 Reino de Ven
Sambalpur 83.97 21.47|1600 Reino de Sam;1608 Reino de Sam;1617 Reino de Sam
Balangir 83.49 20.72|1600 Reino de Sam;1608 Reino de Sam;1617 Reino de Sam
Bhawanipatna 83.16 19.91|1600 Reino de Kal;1608 Reino de Kal;1617 Reino de Kal
Tashkent 69.25 41.3|1600 Canato Caz;1608 Canato Caz;1617 Canato Caz
Petropavl 69.15 54.0|1600 Canato Caz/Czar;1608 Canato Caz/Czar;1617 Canato Caz/Czar
Aktobe 57.2 50.28|1600 Canato Caz;1608 Canato Caz;1617 Canato Caz
Siak 102.05 0.8|1600 Sultanato de Joh;1608 Sultanato de Joh;1617 Sultanato de Joh
Surakarta 110.83 -7.57|1600 Sultanato de Mat;1608 Sultanato de Mat;1617 Sultanato de Mat
Vĩnh_Long 105.97 10.25|1600 Reino do Cam;1608 Reino do Cam;1617 Reino do Cam
Cần_Thơ 105.78 10.04|1600 Reino do Cam;1608 Reino do Cam;1617 Reino do Cam
Ouidah 2.09 6.4|1600 Reino de Uid;1608 Reino de Uid;1617 Reino de Uid
Allada 2.15 6.66|1600 Reino de All;1608 Reino de All;1617 Reino de All
Nsawam -0.35 5.81|1600 Reino de Akw;1608 Reino de Akw;1617 Reino de Akw
Labé -12.28 11.32|1600 Povos;1608 Povos;1617 Povos
Tiberíades 35.53 32.79|1600 Império Oto;1608 Império Oto;1617 Império Oto
Riad 46.72 24.63|1600 Tribos;1608 Tribos;1617 Tribos
Savannah -81.09 32.08|1600 Nação Creek;1608 Nação Creek;1617 Nação Creek
Natchez -91.4 31.56|1600 Natchez;1608 Natchez;1617 Natchez
Pensacola -87.2 30.42|1600 Fl/Vice-Reino da Nova;1608 Fl/Vice-Reino da Nova;1617 Fl/Vice-Reino da Nova
Bogotá -74.08 4.61|1600 Vice-Reino do Peru;1608 Vice-Reino do Peru;1617 Vice-Reino do Peru
Caracas -66.9 10.48|1600 Províncias da V;1608 Províncias da V;1617 Províncias da V
Assunção -57.6 -25.3|1600 Vice-Reino do Peru;1608 Vice-Reino do Peru;1617 Vice-Reino do Peru
Rosário -60.65 -32.95|1600 Vice-Reino do Peru;1608 Vice-Reino do Peru;1617 Vice-Reino do Peru
Vila_Boa_de_Goiás -50.14 -15.93|1600 Povos;1608 Povos;1617 Povos
Nuuk -51.74 64.18|1600 Groenlândia (in;1608 Groenlândia (in;1617 Groenlândia (in
Rajpipla 73.5 21.87|1600 Império Mog;1608 Império Mog;1617 Império Mog
Brod 18.0 45.1|1600 Império Oto/Monarquia;1608 Império Oto/Monarquia;1617 Império Oto/Monarquia
Orenburg 55.1 51.77|1600 Czarado;1608 Czarado;1617 Czarado
Midnapore 87.32 22.42|1600 Império Mog;1608 Império Mog;1617 Império Mog
Swellendam 20.44 -34.02|1600 Povos coi;1608 Povos coi;1617 Povos coi
Varanasi 83.0 25.32|1600 Império Mog;1608 Império Mog;1617 Império Mog
Dresden 13.74 51.05|1600 Eleitorado da Sax;1608 Eleitorado da Sax;1617 Eleitorado da Sax
Bakhchysarai 33.86 44.75|1600 Canato da Crim;1608 Canato da Crim;1617 Canato da Crim
Merv 61.83 37.6|1600 Pérsia/Tribos;1608 Pérsia/Tribos;1617 Pérsia/Tribos
Lahore 74.34 31.55|1600 Império Mog;1608 Império Mog;1617 Império Mog
Multan 71.47 30.2|1600 Império Mog;1608 Império Mog;1617 Império Mog
Bahawalpur 71.68 29.4|1600 Império Mog;1608 Império Mog;1617 Império Mog
Srinagar 74.8 34.08|1600 Império Mog;1608 Império Mog;1617 Império Mog
Delhi 77.21 28.65|1600 Império Mog;1608 Império Mog;1617 Império Mog
Agra 78.02 27.18|1600 Império Mog;1608 Império Mog;1617 Império Mog
Jaipur 75.79 26.91|1600 Reinos rajputes (vas;1608 Reinos rajputes (vas;1617 Reinos rajputes (vas
Ahmedabad 72.57 23.02|1600 Império Mog;1608 Império Mog;1617 Império Mog
Ujjain 75.77 23.18|1600 Império Mog/Confederação Mar;1608 Império Mog/Confederação Mar;1617 Império Mog/Confederação Mar
Thane 72.97 19.2|1600 Província do N;1608 Província do N;1617 Província do N
Bassein 72.83 19.37|1600 Província do N;1608 Província do N;1617 Província do N
Nagpur 79.09 21.15|1600 Reino de Deo;1608 Reino de Deo;1617 Reino de Deo
Madurai 78.12 9.92|1600 Reino de Mad;1608 Reino de Mad;1617 Reino de Mad
Kottayam 76.52 9.59|1600 Principados do c;1608 Principados do c;1617 Principados do c
Tiruchirappalli 78.7 10.8|1600 Reino de Mad;1608 Reino de Mad;1617 Reino de Mad
Bareilly 79.42 28.36|1600 Império Mog;1608 Império Mog;1617 Império Mog
Karikal 79.83 10.92|1600 Reino de Than;1608 Reino de Than;1617 Reino de Than
Katmandu 85.32 27.71|1600 Reinos Malla;1608 Reinos Malla;1617 Reinos Malla
Kirkuk 44.39 35.47|1600 Império Oto;1608 Império Oto;1617 Império Oto
Ras_al-Khaimah 55.96 25.78|1600 Xeicados;1608 Xeicados;1617 Xeicados
Kuwait 47.98 29.37|1600 Emirado de Bani;1608 Emirado de Bani;1617 Emirado de Bani
Acre 35.08 32.93|1600 Império Oto;1608 Império Oto;1617 Império Oto
Haifa 34.99 32.82|1600 Império Oto;1608 Império Oto;1617 Império Oto
Cairo 31.24 30.04|1600 Egito/Império Oto;1608 Egito/Império Oto;1617 Egito/Império Oto
Girga 31.89 26.34|1600 Egito/Império Oto;1608 Egito/Império Oto;1617 Egito/Império Oto
Khiva 60.36 41.38|1600 Canato de Khiva;1608 Canato de Khiva;1617 Canato de Khiva
Bucara 64.42 39.77|1600 Canato de Buk;1608 Canato de Buk;1617 Canato de Buk
Kyzylorda 65.5 44.85|1600 Baixo Syr;1608 Baixo Syr;1617 Baixo Syr
Kuala_Selangor 101.28 3.33|1600 Sultanato de Joh;1608 Sultanato de Joh;1617 Sultanato de Joh
Yogyakarta 110.36 -7.8|1600 Sultanato de Mat;1608 Sultanato de Mat;1617 Sultanato de Mat
Serang 106.15 -6.15|1600 Sultanato de Ban;1608 Sultanato de Ban;1617 Sultanato de Ban
Hue 107.59 16.46|1600 Cochinchina;1608 Cochinchina;1617 Cochinchina
Kyebi -0.55 6.17|1600 Estados ak;1608 Estados ak;1617 Estados ak
Rio_Grande -52.1 -32.03|1600 Povos/Charrua/Minuano;1608 Povos/Charrua/Minuano;1617 Povos/Charrua/Minuano
Santo_Ângelo -54.26 -28.3|1600 Vice-Reino do Peru/Missões;1608 Vice-Reino do Peru/Missões;1617 Vice-Reino do Peru/Missões
Roatán -86.53 16.33|1600 Capitania-Geral da Gua;1608 Capitania-Geral da Gua;1617 Capitania-Geral da Gua
Nioro -9.59 15.23|1600 Povos/Tribos;1608 Povos/Tribos;1617 Povos/Tribos
Porto_Alegre -51.23 -30.03|1600 Povos;1608 Povos;1617 Povos
Rampur 79.03 28.81|1600 Império Mog;1608 Império Mog;1617 Império Mog
Baikonur 63.38 45.98|1600 Baixo Syr;1608 Baixo Syr;1617 Baixo Syr
Rivera -55.55 -30.9|1600 Vice-Reino do Peru/Povos;1608 Vice-Reino do Peru/Povos;1617 Vice-Reino do Peru/Povos
Masoller -55.19 -31.16|1600 Vice-Reino do Peru;1608 Vice-Reino do Peru;1617 Vice-Reino do Peru
Encarnação -55.87 -27.3|1600 Vice-Reino do Peru;1608 Vice-Reino do Peru;1617 Vice-Reino do Peru
Patiala 76.39 30.34|1600 Império Mog;1608 Império Mog;1617 Império Mog
Mysore 76.64 12.3|1600 Reino de Mys;1608 Reino de Mys;1617 Reino de Mys
Bednur 75.03 13.82|1600 Reino de Kel;1608 Reino de Kel;1617 Reino de Kel
Hetauda 85.03 27.43|1600 Reino de Makw;1608 Reino de Makw;1617 Reino de Makw
Gorkha 84.63 28.0|1600 Reino de Gor;1608 Reino de Gor;1617 Reino de Gor
Mrauk-U 93.2 20.59|1600 Reino de Mrauk;1608 Reino de Mrauk;1617 Reino de Mrauk
Mergui 98.6 12.44|1600 Reino de Ayu;1608 Reino de Ayu;1617 Reino de Ayu
Ayutthaya 100.57 14.35|1600 Reino de Ayu;1608 Reino de Ayu;1617 Reino de Ayu
Syracuse -76.15 43.05|1600 Confederação Haud;1608 Confederação Haud;1617 Confederação Haud
Echota -84.2 35.5|1600 Nação Cher;1608 Nação Cher;1617 Nação Cher
St_Augustine -81.31 29.89|1600 Flórida (Esp;1608 Flórida (Esp;1617 Flórida (Esp
Victoria_SC 55.45 -4.62|1600 */-;1608 */-;1617 */-
Port_Stanley -59.79 -51.52|1600 */-/Ilhas Mal;1608 */-/Ilhas Mal;1617 */-/Ilhas Mal
Paris 2.35 48.86|1600 Reino da França;1608 Reino da França;1617 Reino da França
Mulhouse 7.34 47.75|1600 República de Mulhouse;1608 República de Mulhouse;1617 República de Mulhouse
Veneza 12.33 45.44|1600 República de Ven;1608 República de Ven;1617 República de Ven
Florença 11.25 43.77|1600 Grão-Ducado da Toscana;1608 Grão-Ducado da Toscana;1617 Grão-Ducado da Toscana
Lucca 10.5 43.84|1600 República de Luc;1608 República de Luc;1617 República de Luc
Roma 12.48 41.89|1600 Estados Papais;1608 Estados Papais;1617 Estados Papais
La_Valletta 14.51 35.9|1600 Malta;1608 Malta;1617 Malta
Berna 7.45 46.95|1600 Antiga Conf;1608 Antiga Conf;1617 Antiga Conf
Genebra 6.14 46.2|1600 República de Gen;1608 República de Gen;1617 República de Gen
Salzburgo 13.04 47.8|1600 Principado-Arce;1608 Principado-Arce;1617 Principado-Arce
Münster 7.63 51.96|1600 Principado-Bispado de Mün;1608 Principado-Bispado de Mün;1617 Principado-Bispado de Mün
Stuttgart 9.18 48.78|1600 Ducado de Würt;1608 Ducado de Würt;1617 Ducado de Würt
Nuremberg 11.08 49.45|1600 Cidade Livre Imperial de Nur;1608 Cidade Livre Imperial de Nur;1617 Cidade Livre Imperial de Nur
Hamburgo 10.0 53.55|1600 Cidade Livre;1608 Cidade Livre;1617 Cidade Livre
Schwerin 11.41 53.63|1600 Ducado de Meck;1608 Ducado de Meck;1617 Ducado de Meck
Douglas -4.48 54.15|1600 Senhorio de Man;1608 Senhorio de Man;1617 Senhorio de Man
Cetinje 18.92 42.39|1600 Príncipe-Bispado de Mon;1608 Príncipe-Bispado de Mon;1617 Príncipe-Bispado de Mon
Kherson 32.61 46.64|1600 Canato da Cri/Sich/Império Oto;1608 Canato da Cri/Sich/Império Oto;1617 Canato da Cri/Sich/Império Oto
Istambul 28.98 41.01|1600 Império Oto;1608 Império Oto;1617 Império Oto
Melitopol 35.37 46.85|1600 Canato da Cri;1608 Canato da Cri;1617 Canato da Cri
Kutaisi 42.7 42.25|1600 Reino de Ime;1608 Reino de Ime;1617 Reino de Ime
Damasco 36.29 33.51|1600 Império Oto;1608 Império Oto;1617 Império Oto
Jerusalém 35.23 31.78|1600 Império Oto;1608 Império Oto;1617 Império Oto
Meca 39.82 21.42|1600 Xerifado de Meca;1608 Xerifado de Meca;1617 Xerifado de Meca
Leh 77.58 34.16|1600 Reino de Lad;1608 Reino de Lad;1617 Reino de Lad
Bhuj 69.67 23.25|1600 Reino de Kut;1608 Reino de Kut;1617 Reino de Kut
Ranchi 85.33 23.36|1600 Chefias;1608 Chefias;1617 Chefias
Jabalpur 79.95 23.17|1600 Reino de Gar;1608 Reino de Gar;1617 Reino de Gar
Jagdalpur 82.02 19.08|1600 Reino de Bas;1608 Reino de Bas;1617 Reino de Bas
Chitradurga 76.4 14.23|1600 Chitra;1608 Chitra;1617 Chitra
Jumla 82.18 29.27|1600 Reinos Bai;1608 Reinos Bai;1617 Reinos Bai
Almora 79.66 29.6|1600 Reino de Kum;1608 Reino de Kum;1617 Reino de Kum
Imphal 93.94 24.81|1600 Reino de Man;1608 Reino de Man;1617 Reino de Man
Bangcoc 100.5 13.75|1600 Reino de Ayu;1608 Reino de Ayu;1617 Reino de Ayu
Patani 101.27 6.87|1600 Reino de Ayu/Sultanato de Pat;1608 Reino de Ayu/Sultanato de Pat;1617 Reino de Ayu/Sultanato de Pat
Phnom_Penh 104.92 11.56|1600 Reino do Cam;1608 Reino do Cam;1617 Reino do Cam
Penang 100.33 5.41|1600 Kedah;1608 Kedah;1617 Kedah
Banyuwangi 114.37 -8.22|1600 Reino de Bla;1608 Reino de Bla;1617 Reino de Bla
Cebu 123.89 10.3|1600 Filipinas;1608 Filipinas;1617 Filipinas
Jolo 121.0 6.05|1600 Sultanato de Sulu;1608 Sultanato de Sulu;1617 Sultanato de Sulu
Macau 113.55 22.2|1600 Macau;1608 Macau;1617 Macau
Tóquio 139.69 35.69|1600 Japão;1608 Japão;1617 Japão
Naha 127.68 26.21|1600 Reino de Ry/Reino das Ry/Ryukyu;1608 Reino de Ry/Reino das Ry/Ryukyu;1617 Reino de Ry/Reino das Ry/Ryukyu
Seul 126.98 37.57|1600 Reino de Jos;1608 Reino de Jos;1617 Reino de Jos
Argel 3.06 36.75|1600 Regência;1608 Regência;1617 Regência
El_Jadida -8.5 33.25|1600 Mazagão;1608 Mazagão;1617 Mazagão
Túnis 10.17 36.8|1600 Beilhique;1608 Beilhique;1617 Beilhique
Murzuq 13.92 25.92|1600 Fezzan;1608 Fezzan;1617 Fezzan
Sennar 33.57 13.55|1600 Sultanato Funje;1608 Sultanato Funje;1617 Sultanato Funje
El_Obeid 30.22 13.18|1600 Sultanato Fun;1608 Sultanato Fun;1617 Sultanato Fun
El_Fasher 25.35 13.63|1600 Sultanato de Dar;1608 Sultanato de Dar;1617 Sultanato de Dar
Gondar 37.46 12.6|1600 Abissínia;1608 Abissínia;1617 Abissínia
Kilwa 39.51 -8.96|1600 Sultanato de Kil;1608 Sultanato de Kil;1617 Sultanato de Kil
Quelimane 36.89 -17.88|1600 Moçambique/África Oriental Port;1608 Moçambique/África Oriental Port;1617 Moçambique/África Oriental Port
Abomei 1.99 7.19|1600 Reino do Dao;1608 Reino do Dao;1617 Reino do Dao
Oió 3.93 7.85|1600 Império de Oió;1608 Império de Oió;1617 Império de Oió
Kano 8.52 12.0|1600 Estados hau;1608 Estados hau;1617 Estados hau
Graaff-Reinet 24.53 -32.25|1600 Povos/Khoi/San;1608 Povos/Khoi/San;1617 Povos/Khoi/San
Antananarivo 47.52 -18.91|1600 Reino/Reinos de Ime;1608 Reino/Reinos de Ime;1617 Reino/Reinos de Ime
Chattanooga -85.31 35.05|1600 Reserva/Nação Che;1608 Reserva/Nação Che;1617 Reserva/Nação Che
Montgomery -86.3 32.38|1600 Reserva/Nação Creek;1608 Reserva/Nação Creek;1617 Reserva/Nação Creek
San_Francisco -122.42 37.77|1600 */-;1608 */-;1617 */-
San_Diego -117.16 32.72|1600 */-;1608 */-;1617 */-
Guatemala -90.51 14.63|1600 Capitania-Geral da Gua;1608 Capitania-Geral da Gua;1617 Capitania-Geral da Gua
Kingston -76.79 17.97|1600 Jamaica/Índias Ocid;1608 Jamaica/Índias Ocid;1617 Jamaica/Índias Ocid
Santo_Domingo -69.9 18.48|1600 Santo Domingo (E;1608 Santo Domingo (E;1617 Santo Domingo (E
Port_of_Spain -61.51 10.65|1600 Trinidad (E;1608 Trinidad (E;1617 Trinidad (E
Cusco -71.98 -13.52|1600 Vice-Reino do Peru;1608 Vice-Reino do Peru;1617 Vice-Reino do Peru
La_Paz -68.15 -16.5|1600 Vice-Reino do Peru;1608 Vice-Reino do Peru;1617 Vice-Reino do Peru
Potosí -65.75 -19.58|1600 Vice-Reino do Peru;1608 Vice-Reino do Peru;1617 Vice-Reino do Peru
Mendoza -68.84 -32.89|1600 Capitania-Geral do Ch;1608 Capitania-Geral do Ch;1617 Capitania-Geral do Ch
Temuco -72.6 -38.74|1600 Wallmapu;1608 Wallmapu;1617 Wallmapu
Buenos_Aires -58.38 -34.6|1600 Vice-Reino do Peru/Governorado do Rio;1608 Vice-Reino do Peru/Governorado do Rio;1617 Vice-Reino do Peru/Governorado do Rio
Rio_de_Janeiro -43.2 -22.9|1600 Estado do Bra;1608 Estado do Bra;1617 Estado do Bra
Sydney 151.21 -33.87|1600 Povos;1608 Povos;1617 Povos
Alice_Springs 133.88 -23.7|1600 Arrernte;1608 Arrernte;1617 Arrernte
Auckland 174.76 -36.85|1600 Nova Zel;1608 Nova Zel;1617 Nova Zel
Honolulu -157.86 21.31|1600 Reino/Reinos/Ilhas Hav;1608 Reino/Reinos/Ilhas Hav;1617 Reino/Reinos/Ilhas Hav
Papeete -149.57 -17.54|1600 Taiti/Reino/Povos;1608 Taiti/Reino/Povos;1617 Taiti/Reino/Povos'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in re.split(r';(?! )',r):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q in('-','*None') if x in('*','-') else q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
