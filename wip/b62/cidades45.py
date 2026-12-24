"""Prova do bloco 1650-1659: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades45.py [b45-formas.json]"""
import json,re,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b45-formas.json')); S=[s for s in S if s['y0']<=1885]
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
T='''Edimburgo -3.19 55.95|1650 Escócia (ocup;1652 Escócia (ocup;1653 Commonwealth da Inglaterra, E;1659 Commonwealth da Inglaterra, E
Aberdeen -2.15 57.15|1650 Reino da Esc;1651 Escócia (ocup;1653 Commonwealth da Inglaterra, E
Inverness -4.25 57.47|1650 Reino da Esc;1651 Reino da Esc;1652 Escócia (ocup;1653 Commonwealth
Londres -0.13 51.5|1650 Commonwealth da Inglaterra;1659 Commonwealth da Inglaterra, E
Dublin -6.3 53.34|1650 Irlanda (ocup;1652 Irlanda (ocup;1653 Commonwealth da Inglaterra, E
Limerick -8.6 52.65|1650 Irlanda (confed;1651 Irlanda (ocup;1653 Commonwealth
Galway -8.95 53.3|1650 Irlanda (confed;1651 Irlanda (confed;1652 Irlanda (ocup;1653 Commonwealth
Barcelona 2.15 41.4|1650 Catalunha;1651 Catalunha;1652 Espanha;1659 Espanha
Lleida 0.62 41.62|1650 Espanha;1659 Espanha
Perpinhã 2.89 42.69|1650 Rossilhão;1658 Rossilhão;1659 Reino da França
Montmédy 5.37 49.52|1650 Países Baixos Esp;1656 Países Baixos Esp;1657 Reino da França
Lille 3.06 50.63|1650 Países Baixos Esp;1659 Países Baixos Esp
Arras 2.78 50.29|1650 Países Baixos Espanhóis (oc;1658 Países Baixos Espanhóis (oc;1659 Reino da França
Dunquerque 2.4 51.02|1650 Países Baixos Espanhóis (oc;1652 Países Baixos Espanhóis;1658 Dunquerque;1659 Dunquerque
Ypres 2.88 50.85|1650 Países Baixos Esp;1657 Países Baixos Esp;1658 Países Baixos Espanhóis (oc
Orange 4.81 44.14|1650 Principado de Or;1659 Principado de Or
Olivença -7.1 38.68|1650 Reino de Port;1656 Reino de Port;1657 Olivença
Casale 8.45 45.13|1650 Casale;1651 Casale;1652 Ducado de M
Vercelli 8.42 45.33|1650 Vercelli;1659 Vercelli
Königsberg 20.6 54.7|1650 Ducado da Prússia (Brandemburgo, f;1655 Ducado da Prússia (Brandemburgo, f;1656 Ducado da Prússia (Brandemburgo);1657 Brandemburgo-Pr
Lębork 17.75 54.54|1650 República das Du;1656 República das Du;1657 Brandemburgo-Pr
Kołobrzeg 15.6 54.15|1650 Pomerânia Or;1652 Pomerânia Or;1653 Brandemburgo-Pr
Varsóvia 21.01 52.23|1650 República das Du;1655 Polônia-Lituânia (oc;1656 República das Du;1659 República das Du
Cracóvia 19.94 50.06|1654 República das Du;1655 Polônia-Lituânia (oc;1656 Polônia-Lituânia (oc;1657 República das Du
Toruń 18.6 53.01|1654 República das Du;1655 Polônia-Lituânia (oc;1657 Polônia-Lituânia (oc;1658 República das Du
Elbląg 19.4 54.14|1654 República das Du;1655 Polônia-Lituânia (oc;1659 Polônia-Lituânia (oc
Gdańsk 18.6 54.35|1650 República das Du;1659 República das Du
Poznań 16.93 52.41|1655 Polônia-Lituânia (oc;1656 Polônia (ocup;1657 República das Du
Lviv 24.03 49.84|1650 República das Du;1659 República das Du
Vilnius 25.28 54.69|1650 República das Du;1654 República das Du;1655 Lituânia or;1659 Lituânia or
Smolensk 32.05 54.78|1650 República das Du;1653 República das Du;1654 Czarado;1659 Czarado
Polotsk 28.79 55.49|1653 República das Du;1654 Lituânia or;1659 Lituânia or
Kiev 30.52 50.45|1650 Hetmanato Cossaco;1654 Hetmanato Cossaco (sob suserania r;1658 Hetmanato Cossaco (sob suserania p;1659 Hetmanato Cossaco (sob suserania r
Chernihiv 31.29 51.49|1650 Hetmanato Cossaco;1657 Hetmanato Cossaco (sob suserania r
Vinnytsia 28.47 49.23|1650 Hetmanato;1651 República das Du;1652 Hetmanato
Kharkiv 36.23 49.99|1650 Czarado;1659 Czarado
Tartu 26.72 58.38|1650 Suécia;1655 Suécia;1656 Livônia (oc;1659 Livônia (oc
Riga 24.11 56.95|1650 Suécia;1659 Suécia
Jelgava 23.72 56.65|1650 Ducado da Cur;1657 Ducado da Cur;1658 Curlândia (oc;1659 Ducado da Cur
Copenhague_45 12.53 55.67|1650 Dinamarca-N;1659 Dinamarca-N
Aarhus 10.15 56.16|1656 Dinamarca-N;1657 Dinamarca (oc;1658 Dinamarca-N
Odense 10.39 55.4|1657 Dinamarca-N;1658 Dinamarca (oc;1659 Dinamarca-N
Malmö 13.05 55.58|1650 Dinamarca-N;1657 Dinamarca-N;1658 Suécia;1659 Suécia
Halmstad 12.88 56.68|1650 Suécia;1659 Suécia
Trondheim 10.4 63.4|1650 Dinamarca-N;1659 Dinamarca-N
Oradea 21.93 47.06|1650 Principado da Tran;1659 Principado da Tran
Lugoj 21.9 45.69|1650 Principado da Tran;1657 Principado da Tran;1658 Império Oto
Budapeste_45 19.04 47.5|1650 Império Oto;1659 Império Oto
Bratislava_45 17.11 48.17|1650 Monarquia;1659 Monarquia
Lemnos 25.2 39.92|1655 Império Oto;1656 República de V;1657 Império Oto
Cantão 113.25 23.15|1650 Império Q;1659 Império Q
Kunming 102.71 25.05|1650 Ming do S;1658 Ming do S;1659 Império Q
Guiyang 106.7 26.6|1650 Ming do S;1657 Ming do S;1658 Império Q
Guilin 110.28 25.28|1650 Império Q;1651 Império Q;1652 Ming do S;1653 Império Q
Zhoushan 122.1 30.05|1650 Zhoushan;1651 Império Q;1655 Regime dos Z;1656 Império Q
Xiamen_45 118.1 24.5|1650 Regime dos Z;1659 Regime dos Z
Tainan 120.25 23.05|1650 Formosa H;1659 Formosa H
Chita 113.5 52.05|1650 Transba;1652 Transba;1653 Czarado
Colombo 79.88 6.93|1650 Ceilão P;1655 Ceilão P;1656 Ceilão H
Jaffna 80.02 9.7|1650 Ceilão P;1657 Ceilão P;1658 Ceilão H
Galle 80.22 6.06|1650 Ceilão H;1659 Ceilão H
Kandy 80.63 7.29|1650 Reino de Kandy;1659 Reino de Kandy
Mangalore 74.86 12.88|1650 Praças portuguesas do Can;1653 Praças portuguesas do Can;1654 Reino de Kel
Vellore 79.13 12.92|1650 Vijayanagara;1653 Vijayanagara
Nagapattinam 79.83 10.77|1650 Nagapattinam;1657 Nagapattinam
Bidar 77.52 17.91|1650 Sultanato de Bij;1656 Sultanato de Bij;1657 Império Mo
Ha_Tinh 105.88 18.34|1650 Đại Việt (d;1654 Đại Việt (d;1655 Cochinchina;1659 Cochinchina
Nha_Trang 109.17 12.25|1650 Champa (K;1652 Champa (K;1653 Cochinchina
Cidade_do_Cabo 18.45 -33.95|1650 Povos cois;1651 Povos cois;1652 Colônia do Cabo;1659 Colônia do Cabo
Marraquexe_45 -7.99 31.63|1650 Marrocos (d;1658 Marrocos (d;1659 Marraquexe
Nova_Amsterdã -73.98 40.75|1650 Novos Países B;1659 Novos Países B
Fort_Christina -75.57 39.74|1650 Nova Suécia;1654 Nova Suécia;1655 Novos Países B
Annapolis_Royal -65.4 44.75|1650 Acádia (Fr;1653 Acádia (Fr;1654 Acádia (oc
Kingston_Jamaica -76.8 18.02|1650 Jamaica (Es;1654 Jamaica (Es;1655 Jamaica (oc;1659 Jamaica (oc
Recife -34.93 -8.06|1650 Brasil Hol;1653 Brasil Hol;1654 Estado do Brasil
Natal -35.22 -5.8|1650 Brasil Hol;1653 Brasil Hol;1654 Estado do Brasil
Tobago -60.7 11.23|1650 Tobago (car;1653 Tobago (car;1654 Tobago (col
Santa_Cruz_45 -64.75 17.73|1650 Santa Cruz (F;1651 Santa Cruz (O
Port-de-Paix -72.83 19.92|1650 Hispaniola;1658 Hispaniola;1659 Saint-Dom
Paramaribo -55.2 5.82|1650 Povos da Gui;1651 Suriname
Erie_PA -80.08 42.1|1650 Eries;1656 Eries;1657 Confederação
Ceuta -5.32 35.888|1650 Espanha;1720 Espanha;1850 Espanha;1899 Espanha
Melilla -2.945 35.285|1650 Espanha;1720 Espanha;1850 Espanha;1899 Espanha
Kolar 78.13 13.14|1650 Sultanato de Bij;1670 Sultanato de Bij;1680 Reino Mar;1690 Império Mog
Philippeville 4.54 50.2|1650 Países Baixos Esp;1655 Países Baixos Esp;1659 Países Baixos Esp
Mariembourg 4.52 50.1|1650 Países Baixos Esp;1655 Países Baixos Esp;1659 Países Baixos Esp
Minsk 27.57 53.9|1650 República das D;1654 República das D;1655 Lituânia oriental (oc;1659 Lituânia oriental (oc
Pereiaslav 31.45 50.07|1650 Hetmanato Coss;1655 Hetmanato Cossaco (sob s;1659 Hetmanato Cossaco (sob s
Chyhyryn 32.66 49.08|1650 Hetmanato Coss;1655 Hetmanato Cossaco (sob s;1659 Hetmanato Cossaco (sob s
Bratslav 28.94 48.82|1650 Hetmanato Coss;1655 Hetmanato Cossaco (sob s;1659 Hetmanato Cossaco (sob s
Bila_Tserkva 30.11 49.8|1650 Hetmanato Coss;1655 Hetmanato Cossaco (sob s;1659 Hetmanato Cossaco (sob s
Kyiv 30.52 50.45|1650 Hetmanato Coss;1655 Hetmanato Cossaco (sob s;1659 Hetmanato Cossaco (sob s
Nerchinsk 116.55 51.98|1650 Transbai;1655 Czarado;1659 Czarado
Xiamen 118.1 24.47|1650 Regime dos Zheng;1655 Regime dos Zheng;1659 Regime dos Zheng
Raigad 73.44 18.23|1650 Sultanato de Bij;1655 Sultanato de Bij;1656 Marathas de Sh/Reino Mar;1659 Marathas de Sh/Reino Mar
Port_Royal_Acádia -65.5 44.75|1650 Acádia (F;1655 Acádia (oc;1659 Acádia (oc
Port_Royal -65.5 44.75|1650 Acádia (F;1655 Acádia (oc;1659 Acádia (oc
Santa_Cruz -64.75 17.73|1650 Santa Cruz (F;1655 Santa Cruz (O;1659 Santa Cruz (O
Caiena -52.33 4.92|1650 Povos da Gui;1655 Povos da Gui;1659 Caiena
Marrakech -7.99 31.63|1650 Marrocos (dinastia saad;1655 Marrocos (dinastia saad;1659 Marraquexe
Tétouan -5.4 35.55|1650 Zauia;1655 Norte de M;1659 Norte de M
Rabat -6.83 34.0|1650 Zauia;1655 Zauia;1659 Zauia
Cap-Haïtien -72.2 19.76|1650 Hispaniola oc;1655 Hispaniola oc;1659 Saint-Dom
Porto_Príncipe -72.34 18.54|1650 Hispaniola oc;1655 Hispaniola oc;1659 Saint-Dom
Mortara 8.74 45.25|1650 Espanha;1655 Espanha;1658 Ducado de Milão;1659 Ducado de Milão
Perth -3.43 56.4|1650 Reino da Esc;1655 Commonwealth;1659 Commonwealth
Saint-Louis -16.5 16.03|1650 Povos e che;1655 Povos e che;1659 Senegal (Fr
Budapeste 19.04 47.5|1650 Império Oto;1655 Império Oto;1659 Império Oto
Esztergom 18.74 47.78|1650 Império Oto;1655 Império Oto;1659 Império Oto
Kassa_Košice 21.26 48.72|1650 Monarquia;1655 Monarquia;1659 Monarquia
Cluj 23.59 46.77|1650 Principado da Trans;1655 Principado da Trans;1659 Principado da Trans
Debrecen 21.63 47.53|1650 Principado da Trans;1655 Principado da Trans;1659 Principado da Trans
Satu_Mare 22.88 47.79|1650 Monarquia;1655 Monarquia;1659 Monarquia
Eger 20.37 47.9|1650 Império Oto;1655 Império Oto;1659 Império Oto
Komárno 18.13 47.76|1650 Monarquia;1655 Monarquia;1659 Monarquia
Belgrado 20.46 44.8|1650 Império Oto;1655 Império Oto;1659 Império Oto
Skradin 15.93 43.82|1650 Império Oto;1655 Império Oto;1659 Império Oto
Zadar 15.23 44.12|1650 República de V;1655 República de V;1659 República de V
Heraclião 25.13 35.33|1650 República de V;1655 República de V;1659 República de V
Chania 24.02 35.5|1650 Império Oto;1655 Império Oto;1659 Império Oto
Bruxelas 4.35 50.85|1650 Países Baixos Esp;1655 Países Baixos Esp;1659 Países Baixos Esp
Cambrai 3.24 50.18|1650 Países Baixos Esp;1655 Países Baixos Esp;1659 Países Baixos Esp
Dinant 4.92 50.255|1650 Principado-Bispado de L;1655 Principado-Bispado de L;1659 Principado-Bispado de L
Besançon 6.02 47.24|1650 Franco-Condado (Esp;1655 Franco-Condado (Esp;1659 Franco-Condado (Esp
Nancy 6.18 48.69|1650 Ducado da Lorena (oc;1655 Ducado da Lorena (oc;1659 Ducado da Lorena (oc
Estrasburgo 7.75 48.58|1650 Cidade Livre;1655 Cidade Livre;1659 Cidade Livre
Colmar 7.36 48.08|1650 Reino da F;1655 Reino da F;1659 Reino da F
Freiburg 7.85 48.0|1650 Monarquia;1655 Monarquia;1659 Monarquia
Philippsburg 8.45 49.23|1650 Philippsburg;1655 Philippsburg;1659 Philippsburg
Zweibrücken 7.36 49.25|1650 Ducado do Pal;1655 Ducado do Pal;1659 Ducado do Pal
Saarbrücken 7.0 49.24|1650 Principados de N;1655 Principados de N;1659 Principados de N
Amsterdã 4.9 52.37|1650 República das Sete;1655 República das Sete;1659 República das Sete
Guastalla 10.65 44.92|1650 Ducado de Gua;1655 Ducado de Gua;1659 Ducado de Gua
Tânger -5.81 35.78|1650 Tânger (Port;1655 Tânger (Port;1659 Tânger (Port
Magdeburgo 11.63 52.13|1650 Arcebispado;1655 Arcebispado;1659 Arcebispado
Halle 11.97 51.48|1650 Arcebispado;1655 Arcebispado;1659 Arcebispado
Erfurt 11.03 50.98|1650 Cidade de E;1655 Cidade de E;1659 Cidade de E
Brunsvique 10.52 52.27|1650 Cidade de B;1655 Cidade de B;1659 Cidade de B
Oldenburg 8.21 53.14|1650 Condado de Old;1655 Condado de Old;1659 Condado de Old
Altenburg 12.43 50.99|1650 Ducado de Saxe-Alt;1655 Ducado de Saxe-Alt;1659 Ducado de Saxe-Alt
Gota 10.7 50.95|1650 Ducado de Saxe-Gota;1655 Ducado de Saxe-Gota;1659 Ducado de Saxe-Gota
Weimar 11.33 50.98|1650 Ducado de Saxe-Wei;1655 Ducado de Saxe-Wei;1659 Ducado de Saxe-Wei
Neuburg 11.18 48.73|1650 Ducado do Palatinado-Neu;1655 Ducado do Palatinado-Neu;1659 Ducado do Palatinado-Neu
Sulzbach 11.75 49.5|1650 Ducado do Palatinado-Sul;1655 Ducado do Palatinado-Sul;1659 Ducado do Palatinado-Sul
Heidelberg 8.69 49.41|1650 Eleitorado do Pal;1655 Eleitorado do Pal;1659 Eleitorado do Pal
Szczecin 14.55 53.43|1650 Pomerânia Su;1655 Pomerânia Su;1659 Pomerânia Su
Gryfino_leste 14.6 53.25|1650 Pomerânia Su;1655 Pomerânia Su;1659 Pomerânia Su
Velikiye_Luki 30.54 56.34|1650 Czarado;1655 Czarado;1659 Czarado
Khotyn 26.49 48.51|1650 Principado da Mol;1655 Principado da Mol;1659 Principado da Mol
Hualien 121.55 23.98|1650 Povos indígenas de T;1655 Povos indígenas de T;1659 Povos indígenas de T
Kashgar 75.99 39.47|1650 Canato de Y;1655 Canato de Y;1659 Canato de Y
Hami 93.5 42.8|1650 Canato de Y;1655 Canato de Y;1659 Canato de Y
Tsaparang 79.67 31.48|1650 Reino de Lad;1655 Reino de Lad;1659 Reino de Lad
Lhasa 91.11 29.65|1650 Canato Khoshut;1655 Canato Khoshut;1659 Canato Khoshut
Chittagong 91.83 22.35|1650 Reino de Mrauk;1655 Reino de Mrauk;1659 Reino de Mrauk
Daca 90.41 23.71|1650 Império Mogol;1655 Império Mogol;1659 Império Mogol
Cooch_Behar 89.45 26.32|1650 Reino de Cooch;1655 Reino de Cooch;1659 Reino de Cooch
Mumbai 72.88 19.07|1650 Província do Norte;1655 Província do Norte;1659 Província do Norte
Cochim 76.26 9.95|1650 Praças port;1655 Praças port;1659 Praças port
Quilon 76.6 8.9|1650 Praças port;1655 Praças port;1659 Praças port
Thanjavur 79.13 10.79|1650 Reino de Thanjavur (nai;1655 Reino de Thanjavur (nai;1659 Reino de Thanjavur (nai
Baçorá 47.78 30.5|1650 Eialete;1655 Eialete;1659 Eialete
Hofuf 49.58 25.38|1650 Império Oto;1655 Império Oto;1659 Império Oto
Cao_Bằng 106.26 22.67|1650 Cao;1655 Cao;1659 Cao
Hanói 105.85 21.03|1650 Đại;1655 Đại;1659 Đại
Semarang 110.42 -7.1|1650 Sultanato de Mat;1655 Sultanato de Mat;1659 Sultanato de Mat
Banten 106.15 -6.12|1650 Sultanato de Ban;1655 Sultanato de Ban;1659 Sultanato de Ban
Bone 120.25 -4.54|1650 Sultanato de Gowa;1655 Sultanato de Gowa;1659 Sultanato de Gowa
Padang 100.4 -0.93|1650 Sultanato de Ac;1655 Sultanato de Ac;1659 Sultanato de Ac
Guam 144.79 13.45|1650 Guam (c;1655 Guam (c;1659 Guam (c
Nova_York -73.95 40.72|1650 Novos P;1655 Novos P;1659 Novos P
Filadélfia -75.17 39.98|1650 Lenapes;1655 Lenapes;1659 Lenapes
Boston -71.06 42.36|1650 Colônias ing;1655 Colônias ing;1659 Colônias ing
Quebec -71.21 46.81|1650 Nova França;1655 Nova França;1659 Nova França
Santa_Fé -105.94 35.69|1650 Vice-Reino da N;1655 Vice-Reino da N;1659 Vice-Reino da N
Colônia_do_Sacramento -57.75 -34.42|1650 Vice-Reino do P;1655 Vice-Reino do P;1659 Vice-Reino do P
Cafayate -65.98 -26.07|1650 Vales;1655 Vales;1659 Vales
Fez -5.0 34.03|1650 Zauia;1655 Zauia;1659 Zauia
Agadir -9.55 30.42|1650 Principado de Taz;1655 Principado de Taz;1659 Principado de Taz
Mehdia -6.65 34.26|1650 La Mamora;1655 La Mamora;1659 La Mamora
Ayawaso -0.28 5.68|1650 Reino de Acra;1655 Reino de Acra;1659 Reino de Acra
Pungo_Andongo 15.58 -9.67|1650 Reino do Nd;1655 Reino do Nd;1659 Reino do Nd
Bulawayo 28.58 -20.15|1650 Reino de Butua;1655 Reino de Butua;1659 Reino de Butua
Mombaça 39.64 -4.03|1650 Mombaça;1655 Mombaça;1659 Mombaça
Fort-Dauphin 46.98 -25.0|1650 Fort-D;1655 Fort-D;1659 Fort-D
Pristina 21.17 42.66|1650 Império Otomano;1655 Império Otomano;1659 Império Otomano
Podgorica 19.26 42.44|1650 Império Otomano;1655 Império Otomano;1659 Império Otomano
Bratislava_44 17.11 48.15|1650 Monarquia;1655 Monarquia;1659 Monarquia
São_Tomé_de_Meliapor 80.25 13.02|1650 São Tomé de Meliapor (Portugal;1655 São Tomé de Meliapor (Portugal;1659 São Tomé de Meliapor (Portugal
Louisbourg -60.9 45.65|1650 Acádia (Fr;1655 Acádia (Fr;1659 Acádia (Fr
Charlottetown -63.1 46.25|1650 Acádia (Fr;1655 Acádia (Fr;1659 Acádia (Fr
Bagdá 44.37 33.31|1650 Império Oto;1655 Império Oto;1659 Império Oto
Vác 19.13 47.78|1650 Império Oto;1655 Império Oto;1659 Império Oto
Timișoara 21.23 45.75|1650 Império Oto;1655 Império Oto;1659 Império Oto
Sarajevo 18.41 43.86|1650 Império Oto;1655 Império Oto;1659 Império Oto
Brașov 25.6 45.65|1650 Principado da Transilvânia (vassalo;1655 Principado da Transilvânia (vassalo;1659 Principado da Transilvânia (vassalo
Bratislava 17.11 48.15|1650 Monarquia;1655 Monarquia;1659 Monarquia
Viena 16.37 48.21|1650 Monarquia;1655 Monarquia;1659 Monarquia
Zagreb 15.98 45.81|1650 Monarquia;1655 Monarquia;1659 Monarquia
Mostar 17.81 43.34|1650 Império Oto;1655 Império Oto;1659 Império Oto
Split 16.45 43.52|1650 República de Ven;1655 República de Ven;1659 República de Ven
Dubrovnik 18.1 42.65|1650 República de Rag;1655 República de Rag;1659 República de Rag
Lefkada 20.7 38.75|1650 Império Oto;1655 Império Oto;1659 Império Oto
Corfu 19.9 39.6|1650 República de Ven;1655 República de Ven;1659 República de Ven
Tessalônica 22.95 40.65|1650 Império Oto;1655 Império Oto;1659 Império Oto
Iași 27.59 47.16|1650 Principado da Mol;1655 Principado da Mol;1659 Principado da Mol
Bucareste 26.1 44.43|1650 Principado da Val;1655 Principado da Val;1659 Principado da Val
Poltava 34.55 49.59|1650 Hetmanato;1655 Hetmanato;1659 Hetmanato
Abakan 91.4 53.7|1650 Quirguizes;1655 Quirguizes;1659 Quirguizes
Urga 106.9 47.92|1650 Mongóis;1655 Mongóis;1659 Mongóis
Luxemburgo 6.13 49.61|1650 Países Baixos Esp;1655 Países Baixos Esp;1659 Países Baixos Esp
Pinerolo 7.33 44.88|1650 Reino da França;1655 Reino da França;1659 Reino da França
Turim 7.68 45.07|1650 Ducado de Sab;1655 Ducado de Sab;1659 Ducado de Sab
Milão 9.19 45.46|1650 Espanha;1655 Espanha;1659 Espanha
Nápoles 14.25 40.85|1650 Espanha;1655 Espanha;1659 Espanha
Gênova 8.93 44.41|1650 República de Gên;1655 República de Gên;1659 República de Gên
Madri -3.7 40.42|1650 Espanha;1655 Espanha;1659 Espanha
Lisboa -9.14 38.72|1650 Reino de Port;1655 Reino de Port;1659 Reino de Port
Hanôver 9.73 52.37|1650 Principado de Cal;1655 Principado de Cal;1659 Principado de Cal
Güstrow 12.18 53.79|1650 Ducado de Mecklemburgo-G;1655 Ducado de Mecklemburgo-G;1659 Ducado de Mecklemburgo-G
Orã -0.64 35.7|1650 Orã;1655 Orã;1659 Orã
Isfahan 51.67 32.65|1650 Pérsia;1655 Pérsia;1659 Pérsia
Madras 80.27 13.08|1650 Índia (Comp;1655 Índia (Comp;1659 Índia (Comp
Délhi 77.2 28.65|1650 Império Mog;1655 Império Mog;1659 Império Mog
Goa 73.9 15.5|1650 Goa;1655 Goa;1659 Goa
Saigon 106.7 10.78|1650 Reino do Camb;1655 Reino do Camb;1659 Reino do Camb
Jacarta 106.85 -6.2|1650 Índias Orientais Hol;1655 Índias Orientais Hol;1659 Índias Orientais Hol
Manila 120.98 14.6|1650 Filipinas;1655 Filipinas;1659 Filipinas
Québec -71.21 46.81|1650 Nova Fran;1655 Nova Fran;1659 Nova Fran
Nojpetén -89.89 16.93|1650 Reino Itzá;1655 Reino Itzá;1659 Reino Itzá
Cidade_do_México -99.13 19.43|1650 Vice-Reino da Nova;1655 Vice-Reino da Nova;1659 Vice-Reino da Nova
Havana -82.38 23.13|1650 Cuba/Capitania;1655 Cuba/Capitania;1659 Cuba/Capitania
Palmares -36.05 -9.17|1650 Quilombo;1655 Quilombo;1659 Quilombo
Salvador -38.5 -12.97|1650 Estado do Bra;1655 Estado do Bra;1659 Estado do Bra
Belém -48.5 -1.45|1650 Estado do Mar;1655 Estado do Mar;1659 Estado do Mar
Lima -77.03 -12.05|1650 Vice-Reino do Pe;1655 Vice-Reino do Pe;1659 Vice-Reino do Pe
Santiago -70.65 -33.45|1650 Capitania-Geral do Ch;1655 Capitania-Geral do Ch;1659 Capitania-Geral do Ch
Hotin 26.49 48.51|1650 Principado da Moldávia;1655 Principado da Moldávia;1659 Principado da Moldávia
Thatta 67.92 24.75|1650 Império Mogol;1655 Império Mogol;1659 Império Mogol
Buda 19.04 47.5|1650 Império Oto;1655 Império Oto;1659 Império Oto
Gante 3.72 51.05|1650 Países Baixos Espanhóis;1655 Países Baixos Espanhóis;1659 Países Baixos Espanhóis
Lêucade 20.7 38.83|1650 Império Oto;1655 Império Oto;1659 Império Oto
Malang 112.63 -7.98|1650 Sultanato de Mat;1655 Sultanato de Mat;1659 Sultanato de Mat
Gurramkonda 78.58 13.78|1650 Sultanato de Gol;1655 Sultanato de Gol;1659 Sultanato de Gol
Kadapa 78.82 14.47|1650 Sultanato de Gol;1655 Sultanato de Gol;1659 Sultanato de Gol
Arcot 79.33 12.9|1650 Sultanato de Gol;1655 Sultanato de Gol;1659 Sultanato de Gol
Machilipatnam 81.14 16.19|1650 Sultanato de Gol;1655 Sultanato de Gol;1659 Sultanato de Gol
Hyderabad_Decão 78.47 17.38|1650 Sultanato de Gol;1655 Sultanato de Gol;1659 Sultanato de Gol
Petropavlovsk-Kamchatski 158.65 53.02|1650 Itelmenes;1655 Itelmenes;1659 Itelmenes
Karlsruhe 8.4 49.01|1650 Margraviato de Baden-Dur;1655 Margraviato de Baden-Dur;1659 Margraviato de Baden-Dur
Hyderabad-Sind 68.37 25.39|1650 Império Mog;1655 Império Mog;1659 Império Mog
Bencoolen 102.26 -3.8|1650 Sumatra;1655 Sumatra;1659 Sumatra
Lexington -84.5 38.04|1650 Vale do Ohio;1655 Vale do Ohio;1659 Vale do Ohio
Columbus -83.0 39.96|1650 Vale do Ohio;1655 Vale do Ohio;1659 Vale do Ohio
Alessandria 8.61 44.91|1650 Espanha;1655 Espanha;1659 Espanha
Mântua 10.79 45.16|1650 Ducado de Mân;1655 Ducado de Mân;1659 Ducado de Mân
Mirandola 11.07 44.89|1650 Ducado de Mir;1655 Ducado de Mir;1659 Ducado de Mir
Barcelonnette 6.65 44.39|1650 Ducado de Sab;1655 Ducado de Sab;1659 Ducado de Sab
Fenestrelle 7.05 45.04|1650 Reino da Fran;1655 Reino da Fran;1659 Reino da Fran
Finale 8.34 44.17|1650 Espanha;1655 Espanha;1659 Espanha
Cagliari 9.11 39.22|1650 Espanha;1655 Espanha;1659 Espanha
Palermo 13.36 38.12|1650 Espanha;1655 Espanha;1659 Espanha
Porto_Longone 10.4 42.77|1650 Espanha;1655 Espanha;1659 Espanha
Merano 11.16 46.67|1650 Monarquia;1655 Monarquia;1659 Monarquia
Landau 8.12 49.2|1650 Reino da Fran;1655 Reino da Fran;1659 Reino da Fran
Liège 5.57 50.64|1650 Principado-Bispado de Liège;1655 Principado-Bispado de Liège;1659 Principado-Bispado de Liège
Munique 11.58 48.14|1650 Eleitorado da Bav;1655 Eleitorado da Bav;1659 Eleitorado da Bav
Berlim 13.4 52.52|1650 Brandemburgo-Pr;1655 Brandemburgo-Pr;1659 Brandemburgo-Pr
Celle 10.08 52.62|1650 Principado de Lun;1655 Principado de Lun;1659 Principado de Lun
Bremen_Stade 9.47 53.6|1650 Bremen-Verden (Su;1655 Bremen-Verden (Su;1659 Bremen-Verden (Su
Leipzig 12.37 51.34|1650 Eleitorado da Sax;1655 Eleitorado da Sax;1659 Eleitorado da Sax
Kiel 10.13 54.32|1650 Ducado de Hol;1655 Ducado de Hol;1659 Ducado de Hol
Quedlinburg 11.15 51.79|1650 Estados men;1655 Estados men;1659 Estados men
Nordhausen 10.79 51.5|1650 Estados men;1655 Estados men;1659 Estados men
Neuchâtel 6.93 47.0|1650 Principado de Neu;1655 Principado de Neu;1659 Principado de Neu
Mahón 4.26 39.88|1650 Espanha;1655 Espanha;1659 Espanha
Trípoli 13.18 32.88|1650 Tripolitânia ot;1655 Tripolitânia ot;1659 Tripolitânia ot
Narva 28.17 59.37|1650 Suécia;1655 Suécia;1659 Suécia
Tallinn 24.75 59.43|1650 Suécia;1655 Suécia;1659 Suécia
São_Petersburgo 30.35 59.93|1650 Suécia;1655 Suécia;1659 Suécia
Vyborg 28.73 60.71|1650 Suécia;1655 Suécia;1659 Suécia
Turku 22.27 60.45|1650 Suécia;1655 Suécia;1659 Suécia
Estocolmo 18.07 59.33|1650 Suécia;1655 Suécia;1659 Suécia
Baturyn 32.88 51.34|1650 Hetmanato;1655 Hetmanato;1659 Hetmanato
Moscou 37.62 55.75|1650 Czarado;1655 Czarado;1659 Czarado
Kandahar 65.7 31.61|1650 Pérsia;1655 Pérsia;1659 Pérsia
Jodhpur 73.02 26.29|1650 Império Mog;1655 Império Mog;1659 Império Mog
Kumasi -1.62 6.69|1650 Estados ax;1655 Estados ax;1659 Estados ax
Luang_Prabang 102.14 19.89|1650 Reino de Lan;1655 Reino de Lan;1659 Reino de Lan
Vientiane 102.61 17.96|1650 Reino de Lan;1655 Reino de Lan;1659 Reino de Lan
Georgetown -58.16 6.81|1650 Essequibo;1655 Essequibo;1659 Essequibo
Paramushir 155.8 50.35|1650 Ainus;1655 Ainus;1659 Ainus
Simushir 152.0 47.0|1650 Ainus;1655 Ainus;1659 Ainus
Kunashir 145.9 44.15|1650 Ainus;1655 Ainus;1659 Ainus
Novara 8.62 45.45|1650 Espanha;1655 Espanha;1659 Espanha
Vigevano 8.86 45.32|1650 Espanha;1655 Espanha;1659 Espanha
Sassari 8.56 40.73|1650 Espanha;1655 Espanha;1659 Espanha
Bari 16.87 41.1|1650 Espanha;1655 Espanha;1659 Espanha
Orbetello 11.21 42.46|1650 Espanha;1655 Espanha;1659 Espanha
Helsinque 24.94 60.17|1650 Suécia;1655 Suécia;1659 Suécia
Savonlinna 28.88 61.87|1650 Suécia;1655 Suécia;1659 Suécia
Kythira 23.0 36.2|1650 República de Ven;1655 República de Ven;1659 República de Ven
Ramanathapuram 78.83 9.37|1650 Reino de Mad;1655 Reino de Mad;1659 Reino de Mad
Nassau -77.35 25.06|1650 Bahamas;1655 Bahamas;1659 Bahamas
Farrukhabad 79.58 27.40|1650 Império Mog;1655 Império Mog;1659 Império Mog
Ha_Tien 104.49 10.38|1650 Reino do Cam;1655 Reino do Cam;1659 Reino do Cam
Braunau 13.04 48.26|1650 Eleitorado da Bav;1655 Eleitorado da Bav;1659 Eleitorado da Bav
Champasak 105.87 14.89|1650 Reino de Lan;1655 Reino de Lan;1659 Reino de Lan
Anadyr 177.0 64.8|1650 Chukotka;1655 Chukotka;1659 Chukotka
Nizhnekolymsk 160.9 68.5|1650 Czarado;1655 Czarado;1659 Czarado
Barnaul 83.77 53.35|1650 Altai;1655 Altai;1659 Altai
Iqaluit -68.52 63.75|1650 Inuítes;1655 Inuítes;1659 Inuítes
Kuujjuaq -68.4 58.1|1650 Innus;1655 Innus;1659 Innus
Montreal_ -73.6 45.5|1650 Nova França;1655 Nova França;1659 Nova França
Parma 10.33 44.8|1650 Ducado de Parma (Far;1655 Ducado de Parma (Far;1659 Ducado de Parma (Far
Bastia 9.45 42.7|1650 República de Gên;1655 República de Gên;1659 República de Gên
Corte 9.15 42.31|1650 República de Gên;1655 República de Gên;1659 República de Gên
Bergen_op_Zoom 4.29 51.49|1650 República das Sete;1655 República das Sete;1659 República das Sete
Hanau 8.92 50.13|1650 Condado de Han;1655 Condado de Han;1659 Condado de Han
Kazan 49.12 55.79|1650 Czarado;1655 Czarado;1659 Czarado
Tobolsk 68.25 58.2|1650 Czarado;1655 Czarado;1659 Czarado
Kragujevac 20.92 44.02|1650 Império Oto;1655 Império Oto;1659 Império Oto
Craiova 23.8 44.32|1650 Principado da Val;1655 Principado da Val;1659 Principado da Val
Imotski 17.21 43.45|1650 Império Oto;1655 Império Oto;1659 Império Oto
San_Sebastián -1.98 43.32|1650 Reino da Esp/Espanha;1655 Reino da Esp/Espanha;1659 Reino da Esp/Espanha
Nikopol 34.4 47.57|1650 Sich;1655 Sich;1659 Sich
Tbilisi 44.79 41.72|1650 Reinos de Kartli e Kakheti (vassalos da P;1655 Reinos de Kartli e Kakheti (vassalos da P;1659 Reinos de Kartli e Kakheti (vassalos da P
Yerevan 44.51 40.18|1650 Pérsia;1655 Pérsia;1659 Pérsia
Ganja 46.36 40.68|1650 Pérsia;1655 Pérsia;1659 Pérsia
Kapan 46.41 39.2|1650 Pérsia;1655 Pérsia;1659 Pérsia
Şamaxı 48.64 40.63|1650 Pérsia;1655 Pérsia;1659 Pérsia
Derbent 48.29 42.06|1650 Pérsia;1655 Pérsia;1659 Pérsia
Baku 49.87 40.41|1650 Pérsia;1655 Pérsia;1659 Pérsia
Rasht 49.58 37.28|1650 Pérsia;1655 Pérsia;1659 Pérsia
Tabriz 46.29 38.08|1650 Pérsia;1655 Pérsia;1659 Pérsia
Shiraz 52.54 29.6|1650 Pérsia;1655 Pérsia;1659 Pérsia
Teerã 51.40 35.69|1650 Pérsia;1655 Pérsia;1659 Pérsia
Kerman 57.08 30.28|1650 Pérsia;1655 Pérsia;1659 Pérsia
Gorgan 54.44 36.84|1650 Pérsia;1655 Pérsia;1659 Pérsia
Mashhad 59.6 36.3|1650 Pérsia;1655 Pérsia;1659 Pérsia
Herat 62.2 34.35|1650 Pérsia;1655 Pérsia;1659 Pérsia
Cabul 69.17 34.53|1650 Império Mog;1655 Império Mog;1659 Império Mog
Murshidabad 88.27 24.18|1650 Império Mog;1655 Império Mog;1659 Império Mog
Cuttack 85.88 20.46|1650 Império Mog;1655 Império Mog;1659 Império Mog
Patna 85.14 25.6|1650 Império Mog;1655 Império Mog;1659 Império Mog
Lucknow 80.95 26.85|1650 Império Mog;1655 Império Mog;1659 Império Mog
Benares 82.97 25.32|1650 Império Mog;1655 Império Mog;1659 Império Mog
Bharatpur 77.49 27.22|1650 Império Mog;1655 Império Mog;1659 Império Mog
Nashik 73.79 20.0|1650 Império Mog;1655 Império Mog;1659 Império Mog
Surat 72.83 21.2|1650 Império Mog;1655 Império Mog;1659 Império Mog
Bharuch 72.99 21.7|1650 Império Mog;1655 Império Mog;1659 Império Mog
Trivandrum 76.94 8.52|1650 Reino de Ven;1655 Reino de Ven;1659 Reino de Ven
Sambalpur 83.97 21.47|1650 Reino de Sam;1655 Reino de Sam;1659 Reino de Sam
Balangir 83.49 20.72|1650 Reino de Sam;1655 Reino de Sam;1659 Reino de Sam
Bhawanipatna 83.16 19.91|1650 Reino de Kal;1655 Reino de Kal;1659 Reino de Kal
Xining 101.77 36.62|1650 Império Qing;1655 Império Qing;1659 Império Qing
Golmud 94.9 36.4|1650 Canato Kho;1655 Canato Kho;1659 Canato Kho
Yining 81.33 43.92|1650 Canato Zun;1655 Canato Zun;1659 Canato Zun
Tashkent 69.25 41.3|1650 Canato Caz;1655 Canato Caz;1659 Canato Caz
Petropavl 69.15 54.0|1650 Canato Caz/Czar;1655 Canato Caz/Czar;1659 Canato Caz/Czar
Aktobe 57.2 50.28|1650 Canato Caz;1655 Canato Caz;1659 Canato Caz
Siak 102.05 0.8|1650 Sultanato de Joh;1655 Sultanato de Joh;1659 Sultanato de Joh
Surabaia 112.7 -7.3|1650 Sultanato de Mat;1655 Sultanato de Mat;1659 Sultanato de Mat
Surakarta 110.83 -7.57|1650 Sultanato de Mat;1655 Sultanato de Mat;1659 Sultanato de Mat
Vĩnh_Long 105.97 10.25|1650 Reino do Cam;1655 Reino do Cam;1659 Reino do Cam
Cần_Thơ 105.78 10.04|1650 Reino do Cam;1655 Reino do Cam;1659 Reino do Cam
Ouidah 2.09 6.4|1650 Reino de Uid;1655 Reino de Uid;1659 Reino de Uid
Allada 2.15 6.66|1650 Reino de All;1655 Reino de All;1659 Reino de All
Nsawam -0.35 5.81|1650 Reino de Akw;1655 Reino de Akw;1659 Reino de Akw
Labé -12.28 11.32|1650 Povos;1655 Povos;1659 Povos
Aden 45.03 12.79|1650 Imamato;1655 Imamato;1659 Imamato
Tiberíades 35.53 32.79|1650 Império Oto;1655 Império Oto;1659 Império Oto
Riad 46.72 24.63|1650 Tribos;1655 Tribos;1659 Tribos
Savannah -81.09 32.08|1650 Nação Creek;1655 Nação Creek;1659 Nação Creek
Natchez -91.4 31.56|1650 Natchez;1655 Natchez;1659 Natchez
Pensacola -87.2 30.42|1650 Fl/Vice-Reino da Nova;1655 Fl/Vice-Reino da Nova;1659 Fl/Vice-Reino da Nova
Bogotá -74.08 4.61|1650 Vice-Reino do Peru;1655 Vice-Reino do Peru;1659 Vice-Reino do Peru
Caracas -66.9 10.48|1650 Províncias da V;1655 Províncias da V;1659 Províncias da V
Assunção -57.6 -25.3|1650 Vice-Reino do Peru;1655 Vice-Reino do Peru;1659 Vice-Reino do Peru
Rosário -60.65 -32.95|1650 Vice-Reino do Peru;1655 Vice-Reino do Peru;1659 Vice-Reino do Peru
Vila_Boa_de_Goiás -50.14 -15.93|1650 Povos;1655 Povos;1659 Povos
Nuuk -51.74 64.18|1650 Groenlândia (in;1655 Groenlândia (in;1659 Groenlândia (in
Rajpipla 73.5 21.87|1650 Império Mog;1655 Império Mog;1659 Império Mog
Brod 18.0 45.1|1650 Império Oto/Monarquia;1655 Império Oto/Monarquia;1659 Império Oto/Monarquia
Orenburg 55.1 51.77|1650 Czarado;1655 Czarado;1659 Czarado
Midnapore 87.32 22.42|1650 Império Mog;1655 Império Mog;1659 Império Mog
Swellendam 20.44 -34.02|1650 Povos coi;1655 Povos coi;1659 Povos coi
Áden 45.0 12.79|1650 Imamato;1655 Imamato;1659 Imamato
Varanasi 83.0 25.32|1650 Império Mog;1655 Império Mog;1659 Império Mog
Emden 7.21 53.37|1650 Principado da Frís;1655 Principado da Frís;1659 Principado da Frís
Frankfurt 8.68 50.11|1650 Cidade Livre;1655 Cidade Livre;1659 Cidade Livre
Breslávia 17.03 51.11|1650 Monarquia;1655 Monarquia;1659 Monarquia
Praga 14.42 50.09|1650 Monarquia;1655 Monarquia;1659 Monarquia
Dresden 13.74 51.05|1650 Eleitorado da Sax;1655 Eleitorado da Sax;1659 Eleitorado da Sax
Bakhchysarai 33.86 44.75|1650 Canato da Crim;1655 Canato da Crim;1659 Canato da Crim
Merv 61.83 37.6|1650 Pérsia/Tribos;1655 Pérsia/Tribos;1659 Pérsia/Tribos
Lahore 74.34 31.55|1650 Império Mog;1655 Império Mog;1659 Império Mog
Multan 71.47 30.2|1650 Império Mog;1655 Império Mog;1659 Império Mog
Bahawalpur 71.68 29.4|1650 Império Mog;1655 Império Mog;1659 Império Mog
Srinagar 74.8 34.08|1650 Império Mog;1655 Império Mog;1659 Império Mog
Delhi 77.21 28.65|1650 Império Mog;1655 Império Mog;1659 Império Mog
Agra 78.02 27.18|1650 Império Mog;1655 Império Mog;1659 Império Mog
Jaipur 75.79 26.91|1650 Reinos rajputes (vas;1655 Reinos rajputes (vas;1659 Reinos rajputes (vas
Udaipur 73.68 24.58|1650 Reinos rajputes (vas;1655 Reinos rajputes (vas;1659 Reinos rajputes (vas
Ahmedabad 72.57 23.02|1650 Império Mog;1655 Império Mog;1659 Império Mog
Ujjain 75.77 23.18|1650 Império Mog/Confederação Mar;1655 Império Mog/Confederação Mar;1659 Império Mog/Confederação Mar
Thane 72.97 19.2|1650 Província do N;1655 Província do N;1659 Província do N
Bassein 72.83 19.37|1650 Província do N;1655 Província do N;1659 Província do N
Nagpur 79.09 21.15|1650 Reino de Deo;1655 Reino de Deo;1659 Reino de Deo
Madurai 78.12 9.92|1650 Reino de Mad;1655 Reino de Mad;1659 Reino de Mad
Kottayam 76.52 9.59|1650 Principados do c;1655 Principados do c;1659 Principados do c
Tiruchirappalli 78.7 10.8|1650 Reino de Mad;1655 Reino de Mad;1659 Reino de Mad
Bareilly 79.42 28.36|1650 Império Mog;1655 Império Mog;1659 Império Mog
Karikal 79.83 10.92|1650 Reino de Than;1655 Reino de Than;1659 Reino de Than
Katmandu 85.32 27.71|1650 Reinos Malla;1655 Reinos Malla;1659 Reinos Malla
Kirkuk 44.39 35.47|1650 Império Oto;1655 Império Oto;1659 Império Oto
Ras_al-Khaimah 55.96 25.78|1650 Xeicados;1655 Xeicados;1659 Xeicados
Mascate 58.4 23.6|1650 Mascate e;1655 Mascate e;1659 Mascate e
Kuwait 47.98 29.37|1650 Emirado de Bani;1655 Emirado de Bani;1659 Emirado de Bani
Acre 35.08 32.93|1650 Império Oto;1655 Império Oto;1659 Império Oto
Haifa 34.99 32.82|1650 Império Oto;1655 Império Oto;1659 Império Oto
Cairo 31.24 30.04|1650 Egito/Império Oto;1655 Egito/Império Oto;1659 Egito/Império Oto
Girga 31.89 26.34|1650 Egito/Império Oto;1655 Egito/Império Oto;1659 Egito/Império Oto
Khiva 60.36 41.38|1650 Canato de Khiva;1655 Canato de Khiva;1659 Canato de Khiva
Bucara 64.42 39.77|1650 Canato de Buk;1655 Canato de Buk;1659 Canato de Buk
Kyzylorda 65.5 44.85|1650 Baixo Syr;1655 Baixo Syr;1659 Baixo Syr
Urumqi 87.6 43.8|1650 Canato Zun;1655 Canato Zun;1659 Canato Zun
Ava 95.98 21.86|1650 Reino de Toun;1655 Reino de Toun;1659 Reino de Toun
Pegu 96.48 17.34|1650 Reino de Toun;1655 Reino de Toun;1659 Reino de Toun
Yangon 96.15 16.8|1650 Reino de Toun;1655 Reino de Toun;1659 Reino de Toun
Prome 95.22 18.82|1650 Reino de Toun;1655 Reino de Toun;1659 Reino de Toun
Kuala_Selangor 101.28 3.33|1650 Sultanato de Joh;1655 Sultanato de Joh;1659 Sultanato de Joh
Yogyakarta 110.36 -7.8|1650 Sultanato de Mat;1655 Sultanato de Mat;1659 Sultanato de Mat
Serang 106.15 -6.15|1650 Sultanato de Ban;1655 Sultanato de Ban;1659 Sultanato de Ban
Hue 107.59 16.46|1650 Cochinchina;1655 Cochinchina;1659 Cochinchina
Kyebi -0.55 6.17|1650 Estados ak;1655 Estados ak;1659 Estados ak
Rio_Grande -52.1 -32.03|1650 Povos/Charrua/Minuano;1655 Povos/Charrua/Minuano;1659 Povos/Charrua/Minuano
Santo_Ângelo -54.26 -28.3|1650 Vice-Reino do Peru/Missões;1655 Vice-Reino do Peru/Missões;1659 Vice-Reino do Peru/Missões
Roatán -86.53 16.33|1650 Capitania-Geral da Gua;1655 Capitania-Geral da Gua;1659 Capitania-Geral da Gua
Castries -60.99 14.01|1650 Santa Lúcia (neu;1655 Santa Lúcia (neu;1659 Santa Lúcia (neu
Nioro -9.59 15.23|1650 Povos/Tribos;1655 Povos/Tribos;1659 Povos/Tribos
Porto_Alegre -51.23 -30.03|1650 Povos;1655 Povos;1659 Povos
Rampur 79.03 28.81|1650 Império Mog;1655 Império Mog;1659 Império Mog
Baikonur 63.38 45.98|1650 Baixo Syr;1655 Baixo Syr;1659 Baixo Syr
Rivera -55.55 -30.9|1650 Vice-Reino do Peru/Povos;1655 Vice-Reino do Peru/Povos;1659 Vice-Reino do Peru/Povos
Masoller -55.19 -31.16|1650 Vice-Reino do Peru;1655 Vice-Reino do Peru;1659 Vice-Reino do Peru
Encarnação -55.87 -27.3|1650 Vice-Reino do Peru;1655 Vice-Reino do Peru;1659 Vice-Reino do Peru
Patiala 76.39 30.34|1650 Império Mog;1655 Império Mog;1659 Império Mog
Mysore 76.64 12.3|1650 Reino de Mys;1655 Reino de Mys;1659 Reino de Mys
Bednur 75.03 13.82|1650 Reino de Kel;1655 Reino de Kel;1659 Reino de Kel
Hetauda 85.03 27.43|1650 Reino de Makw;1655 Reino de Makw;1659 Reino de Makw
Gorkha 84.63 28.0|1650 Reino de Gor;1655 Reino de Gor;1659 Reino de Gor
Mrauk-U 93.2 20.59|1650 Reino de Mrauk;1655 Reino de Mrauk;1659 Reino de Mrauk
Mergui 98.6 12.44|1650 Reino de Ayu;1655 Reino de Ayu;1659 Reino de Ayu
Ayutthaya 100.57 14.35|1650 Reino de Ayu;1655 Reino de Ayu;1659 Reino de Ayu
Pequim 116.4 39.9|1650 Império Qing;1655 Império Qing;1659 Império Qing
Montreal -73.57 45.5|1650 Nova França;1655 Nova França;1659 Nova França
Saint_John -66.06 45.27|1650 Acádia;1655 Acádia;1659 Acádia
Syracuse -76.15 43.05|1650 Confederação Haud;1655 Confederação Haud;1659 Confederação Haud
Echota -84.2 35.5|1650 Nação Cher;1655 Nação Cher;1659 Nação Cher
St_Augustine -81.31 29.89|1650 Flórida (Esp;1655 Flórida (Esp;1659 Flórida (Esp
Victoria_SC 55.45 -4.62|1650 */-;1655 */-;1659 */-
Port_Stanley -59.79 -51.52|1650 */-/Ilhas Mal;1655 */-/Ilhas Mal;1659 */-/Ilhas Mal
Paris 2.35 48.86|1650 Reino da França;1655 Reino da França;1659 Reino da França
Mulhouse 7.34 47.75|1650 República de Mulhouse;1655 República de Mulhouse;1659 República de Mulhouse
Veneza 12.33 45.44|1650 República de Ven;1655 República de Ven;1659 República de Ven
Florença 11.25 43.77|1650 Grão-Ducado da Toscana;1655 Grão-Ducado da Toscana;1659 Grão-Ducado da Toscana
Lucca 10.5 43.84|1650 República de Luc;1655 República de Luc;1659 República de Luc
Roma 12.48 41.89|1650 Estados Papais;1655 Estados Papais;1659 Estados Papais
La_Valletta 14.51 35.9|1650 Malta;1655 Malta;1659 Malta
Berna 7.45 46.95|1650 Antiga Conf;1655 Antiga Conf;1659 Antiga Conf
Genebra 6.14 46.2|1650 República de Gen;1655 República de Gen;1659 República de Gen
Salzburgo 13.04 47.8|1650 Principado-Arce;1655 Principado-Arce;1659 Principado-Arce
Münster 7.63 51.96|1650 Principado-Bispado de Mün;1655 Principado-Bispado de Mün;1659 Principado-Bispado de Mün
Düsseldorf 6.78 51.22|1650 Ducado de Berg;1655 Ducado de Berg;1659 Ducado de Berg
Jülich 6.36 50.92|1650 Ducado de Jül;1655 Ducado de Jül;1659 Ducado de Jül
Mannheim 8.47 49.49|1650 Eleitorado do Pal;1655 Eleitorado do Pal;1659 Eleitorado do Pal
Rastatt 8.2 48.86|1650 Margraviato de Baden-Baden;1655 Margraviato de Baden-Baden;1659 Margraviato de Baden-Baden
Stuttgart 9.18 48.78|1650 Ducado de Würt;1655 Ducado de Würt;1659 Ducado de Würt
Bayreuth 11.58 49.94|1650 Margraviato de Brandemburgo-B;1655 Margraviato de Brandemburgo-B;1659 Margraviato de Brandemburgo-B
Nuremberg 11.08 49.45|1650 Cidade Livre Imperial de Nur;1655 Cidade Livre Imperial de Nur;1659 Cidade Livre Imperial de Nur
Hamburgo 10.0 53.55|1650 Cidade Livre;1655 Cidade Livre;1659 Cidade Livre
Schwerin 11.41 53.63|1650 Ducado de Meck;1655 Ducado de Meck;1659 Ducado de Meck
Copenhague 12.57 55.68|1650 Dinamarca-Nor;1655 Dinamarca-Nor;1659 Dinamarca-Nor
Douglas -4.48 54.15|1650 Senhorio de Man;1655 Senhorio de Man;1659 Senhorio de Man
Cetinje 18.92 42.39|1650 Príncipe-Bispado de Mon;1655 Príncipe-Bispado de Mon;1659 Príncipe-Bispado de Mon
Kherson 32.61 46.64|1650 Canato da Cri/Sich/Império Oto;1655 Canato da Cri/Sich/Império Oto;1659 Canato da Cri/Sich/Império Oto
Istambul 28.98 41.01|1650 Império Oto;1655 Império Oto;1659 Império Oto
Melitopol 35.37 46.85|1650 Canato da Cri;1655 Canato da Cri;1659 Canato da Cri
Hlukhiv 33.91 51.68|1650 Hetmanato;1655 Hetmanato;1659 Hetmanato
Elista 44.27 46.31|1650 Canato Cal;1655 Canato Cal;1659 Canato Cal
Kutaisi 42.7 42.25|1650 Reino de Ime;1655 Reino de Ime;1659 Reino de Ime
Damasco 36.29 33.51|1650 Império Oto;1655 Império Oto;1659 Império Oto
Jerusalém 35.23 31.78|1650 Império Oto;1655 Império Oto;1659 Império Oto
Meca 39.82 21.42|1650 Xerifado de Meca;1655 Xerifado de Meca;1659 Xerifado de Meca
Saná 44.21 15.35|1650 Imamato;1655 Imamato;1659 Imamato
Leh 77.58 34.16|1650 Reino de Lad;1655 Reino de Lad;1659 Reino de Lad
Bhuj 69.67 23.25|1650 Reino de Kut;1655 Reino de Kut;1659 Reino de Kut
Ranchi 85.33 23.36|1650 Chefias;1655 Chefias;1659 Chefias
Jabalpur 79.95 23.17|1650 Reino de Gar;1655 Reino de Gar;1659 Reino de Gar
Jagdalpur 82.02 19.08|1650 Reino de Bas;1655 Reino de Bas;1659 Reino de Bas
Chitradurga 76.4 14.23|1650 Chitra;1655 Chitra;1659 Chitra
Savanur 75.33 14.97|1650 Nababado de Sav;1655 Nababado de Sav;1659 Nababado de Sav
Jumla 82.18 29.27|1650 Reinos Bai;1655 Reinos Bai;1659 Reinos Bai
Almora 79.66 29.6|1650 Reino de Kum;1655 Reino de Kum;1659 Reino de Kum
Imphal 93.94 24.81|1650 Reino de Man;1655 Reino de Man;1659 Reino de Man
Bangcoc 100.5 13.75|1650 Reino de Ayu;1655 Reino de Ayu;1659 Reino de Ayu
Patani 101.27 6.87|1650 Reino de Ayu/Sultanato de Pat;1655 Reino de Ayu/Sultanato de Pat;1659 Reino de Ayu/Sultanato de Pat
Phnom_Penh 104.92 11.56|1650 Reino do Cam;1655 Reino do Cam;1659 Reino do Cam
Penang 100.33 5.41|1650 Kedah;1655 Kedah;1659 Kedah
Malaca 102.25 2.2|1650 Malaca;1655 Malaca;1659 Malaca
Banyuwangi 114.37 -8.22|1650 Reino de Bla;1655 Reino de Bla;1659 Reino de Bla
Ambon 128.18 -3.7|1650 Índias Orientais Hol;1655 Índias Orientais Hol;1659 Índias Orientais Hol
Cebu 123.89 10.3|1650 Filipinas;1655 Filipinas;1659 Filipinas
Jolo 121.0 6.05|1650 Sultanato de Sulu;1655 Sultanato de Sulu;1659 Sultanato de Sulu
Macau 113.55 22.2|1650 Macau;1655 Macau;1659 Macau
Tóquio 139.69 35.69|1650 Japão;1655 Japão;1659 Japão
Naha 127.68 26.21|1650 Reino de Ry/Reino das Ry/Ryukyu;1655 Reino de Ry/Reino das Ry/Ryukyu;1659 Reino de Ry/Reino das Ry/Ryukyu
Seul 126.98 37.57|1650 Reino de Jos;1655 Reino de Jos;1659 Reino de Jos
Argel 3.06 36.75|1650 Regência;1655 Regência;1659 Regência
El_Jadida -8.5 33.25|1650 Mazagão;1655 Mazagão;1659 Mazagão
Túnis 10.17 36.8|1650 Beilhique;1655 Beilhique;1659 Beilhique
Murzuq 13.92 25.92|1650 Fezzan;1655 Fezzan;1659 Fezzan
Sennar 33.57 13.55|1650 Sultanato Funje;1655 Sultanato Funje;1659 Sultanato Funje
El_Obeid 30.22 13.18|1650 Sultanato Fun;1655 Sultanato Fun;1659 Sultanato Fun
El_Fasher 25.35 13.63|1650 Sultanato de Dar;1655 Sultanato de Dar;1659 Sultanato de Dar
Gondar 37.46 12.6|1650 Abissínia;1655 Abissínia;1659 Abissínia
Kilwa 39.51 -8.96|1650 Sultanato de Kil;1655 Sultanato de Kil;1659 Sultanato de Kil
Quelimane 36.89 -17.88|1650 Moçambique/África Oriental Port;1655 Moçambique/África Oriental Port;1659 Moçambique/África Oriental Port
Luanda 13.23 -8.84|1650 Angola;1655 Angola;1659 Angola
Abomei 1.99 7.19|1650 Reino do Dao;1655 Reino do Dao;1659 Reino do Dao
Oió 3.93 7.85|1650 Império de Oió;1655 Império de Oió;1659 Império de Oió
Kano 8.52 12.0|1650 Estados hau;1655 Estados hau;1659 Estados hau
Graaff-Reinet 24.53 -32.25|1650 Povos/Khoi/San;1655 Povos/Khoi/San;1659 Povos/Khoi/San
Antananarivo 47.52 -18.91|1650 Reino/Reinos de Ime;1655 Reino/Reinos de Ime;1659 Reino/Reinos de Ime
Richmond -77.44 37.54|1650 Treze/Província/Colônia;1655 Treze/Província/Colônia;1659 Treze/Província/Colônia
Chattanooga -85.31 35.05|1650 Reserva/Nação Che;1655 Reserva/Nação Che;1659 Reserva/Nação Che
Montgomery -86.3 32.38|1650 Reserva/Nação Creek;1655 Reserva/Nação Creek;1659 Reserva/Nação Creek
San_Francisco -122.42 37.77|1650 */-;1655 */-;1659 */-
San_Diego -117.16 32.72|1650 */-;1655 */-;1659 */-
Guatemala -90.51 14.63|1650 Capitania-Geral da Gua;1655 Capitania-Geral da Gua;1659 Capitania-Geral da Gua
Belize -88.2 17.5|1650 Assentamento;1655 Assentamento;1659 Assentamento
Kingston -76.79 17.97|1650 Jamaica/Índias Ocid;1655 Jamaica/Índias Ocid;1659 Jamaica/Índias Ocid
Santo_Domingo -69.9 18.48|1650 Santo Domingo (E;1655 Santo Domingo (E;1659 Santo Domingo (E
Pointe-à-Pitre -61.53 16.24|1650 Guadalupe;1655 Guadalupe;1659 Guadalupe
Basseterre-KN -62.72 17.3|1650 São Crist;1655 São Crist;1659 São Crist
Port_of_Spain -61.51 10.65|1650 Trinidad (E;1655 Trinidad (E;1659 Trinidad (E
Cusco -71.98 -13.52|1650 Vice-Reino do Peru;1655 Vice-Reino do Peru;1659 Vice-Reino do Peru
La_Paz -68.15 -16.5|1650 Vice-Reino do Peru;1655 Vice-Reino do Peru;1659 Vice-Reino do Peru
Potosí -65.75 -19.58|1650 Vice-Reino do Peru;1655 Vice-Reino do Peru;1659 Vice-Reino do Peru
Mendoza -68.84 -32.89|1650 Capitania-Geral do Ch;1655 Capitania-Geral do Ch;1659 Capitania-Geral do Ch
Temuco -72.6 -38.74|1650 Wallmapu;1655 Wallmapu;1659 Wallmapu
Buenos_Aires -58.38 -34.6|1650 Vice-Reino do Peru/Governorado do Rio;1655 Vice-Reino do Peru/Governorado do Rio;1659 Vice-Reino do Peru/Governorado do Rio
Rio_de_Janeiro -43.2 -22.9|1650 Estado do Bra;1655 Estado do Bra;1659 Estado do Bra
Sydney 151.21 -33.87|1650 Povos;1655 Povos;1659 Povos
Alice_Springs 133.88 -23.7|1650 Arrernte;1655 Arrernte;1659 Arrernte
Auckland 174.76 -36.85|1650 Nova Zel;1655 Nova Zel;1659 Nova Zel
Honolulu -157.86 21.31|1650 Reino/Reinos/Ilhas Hav;1655 Reino/Reinos/Ilhas Hav;1659 Reino/Reinos/Ilhas Hav
Papeete -149.57 -17.54|1650 Taiti/Reino/Povos;1655 Taiti/Reino/Povos;1659 Taiti/Reino/Povos'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in re.split(r';(?! )',r):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q in('-','*None') if x in('*','-') else q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
