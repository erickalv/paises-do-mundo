"""Prova do bloco 1660-1682: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades44.py [b46-formas.json]"""
import json,re,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b46-formas.json')); S=[s for s in S if s['y0']<=1885]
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
T='''Budapeste 19.04 47.5|1660 Império Oto;1682 Império Oto
Esztergom 18.74 47.78|1660 Império Oto;1682 Império Oto
Nové_Zámky 18.16 47.98|1662 Monarquia;1663 Império Oto;1682 Império Oto
Nitra 18.09 48.31|1662 Monarquia;1663 Império Oto;1664 Monarquia
Oradea 21.93 47.06|1660 Império Oto;1682 Império Oto
Kassa_Košice 21.26 48.72|1660 Monarquia;1681 Monarquia;1682 Principado da Alta
Cluj 23.59 46.77|1660 Principado da Trans;1682 Principado da Trans
Debrecen 21.63 47.53|1660 Principado da Trans;1682 Principado da Trans
Satu_Mare 22.88 47.79|1660 Monarquia;1682 Monarquia
Eger 20.37 47.9|1660 Império Oto;1682 Império Oto
Komárno 18.13 47.76|1660 Monarquia;1682 Monarquia
Belgrado 20.46 44.8|1660 Império Oto;1682 Império Oto
Skradin 15.93 43.82|1660 Império Oto;1682 Império Oto
Zadar 15.23 44.12|1660 República de V;1682 República de V
Heraclião 25.13 35.33|1660 República de V;1668 República de V;1669 Império Oto
Chania 24.02 35.5|1660 Império Oto;1682 Império Oto
Lille 3.06 50.63|1660 Países Baixos Esp;1666 Países Baixos Esp;1667 Países Baixos Espanhóis (oc;1668 Reino da F
Douai 3.08 50.37|1666 Países Baixos Esp;1668 Reino da F
Tournai 3.39 50.61|1666 Países Baixos Esp;1667 Países Baixos Espanhóis (oc;1668 Reino da F;1682 Reino da F
Oudenaarde 3.6 50.85|1666 Países Baixos Esp;1668 Reino da F;1677 Reino da F;1678 Países Baixos Esp
Charleroi 4.44 50.41|1666 Países Baixos Esp;1668 Reino da F;1677 Reino da F;1678 Países Baixos Esp
Bruxelas 4.35 50.85|1660 Países Baixos Esp;1682 Países Baixos Esp
Arras 2.78 50.29|1660 Reino da F;1682 Reino da F
Dunquerque 2.37 51.03|1660 Dunquerque;1661 Dunquerque;1662 Reino da F
Cambrai 3.24 50.18|1660 Países Baixos Esp;1676 Países Baixos Esp;1677 Países Baixos Espanhóis (oc;1678 Reino da F
Saint-Omer 2.25 50.75|1676 Países Baixos Esp;1678 Reino da F
Ypres 2.88 50.85|1677 Países Baixos Esp;1678 Reino da F
Philippeville 4.54 50.2|1660 Reino da F;1682 Reino da F
Dinant 4.92 50.255|1660 Principado-Bispado de L;1674 Principado-Bispado de L;1675 Dinant
Bouillon 5.07 49.79|1675 Principado-Bispado de L;1676 Ducado de Bouillon (o;1678 Ducado de Bouillon
Besançon 6.02 47.24|1660 Franco-Condado (Esp;1673 Franco-Condado (Esp;1674 Franco-Condado (oc;1678 Reino da F
Nancy 6.18 48.69|1660 Ducado da Lorena (oc;1661 Ducado da L;1669 Ducado da L;1670 Ducado da Lorena (oc
Estrasburgo 7.75 48.58|1660 Cidade Livre;1680 Cidade Livre;1681 Reino da F
Colmar 7.36 48.08|1660 Reino da F;1682 Reino da F
Freiburg 7.85 48.0|1660 Monarquia;1676 Monarquia;1677 Reino da F
Philippsburg 8.45 49.23|1660 Philippsburg;1675 Philippsburg;1676 Principado-Bispado de Esp
Orange 4.81 44.14|1660 Principado de Orange (oc;1665 Principado de Orange;1672 Principado de Orange (oc;1678 Principado de Orange;1682 Principado de Orange (oc
Avinhão 4.81 43.95|1662 Avinhão e Condado Venaissino (Est;1663 Avinhão e Condado Venaissino (oc;1664 Avinhão e Condado Venaissino (Est
Montbéliard 6.8 47.51|1675 Principado de Montb;1676 Principado de Montbéliard (oc
Zweibrücken 7.36 49.25|1660 Ducado do Pal;1679 Ducado do Pal;1680 Ducado do Palatinado-Zweibrücken (an
Saarbrücken 7.0 49.24|1660 Principados de N;1679 Principados de N;1680 Condado de Saar
Tréveris 6.64 49.75|1672 Eleitorado de T;1673 Tréveris;1674 Tréveris;1675 Eleitorado de T
Maastricht 5.69 50.85|1672 República das Sete;1673 Países Baixos (oc;1677 Países Baixos (oc;1678 República das Sete
Utrecht 5.12 52.09|1671 República das Sete;1672 Países Baixos (oc;1673 República das Sete
Nijmegen 5.86 51.84|1672 Países Baixos (oc;1673 Países Baixos (oc;1674 República das Sete
Amsterdã 4.9 52.37|1660 República das Sete;1672 República das Sete;1682 República das Sete
Groningen 6.57 53.22|1672 República das Sete;1682 República das Sete
Guastalla 10.65 44.92|1660 Ducado de Gua;1677 Ducado de Gua;1678 Ducado de Mân
Messina 15.55 38.19|1673 Espanha;1674 Messina;1677 Messina;1678 Espanha
Olivença -7.1 38.68|1660 Olivença;1667 Olivença;1668 Reino de Por
Valencia_de_Alcántara -7.24 39.41|1663 Espanha;1664 Valência;1667 Valência;1668 Espanha
Tânger -5.81 35.78|1660 Tânger (Port;1661 Tânger (Port;1662 Tânger (Ingl;1682 Tânger (Ingl
Magdeburgo 11.63 52.13|1660 Arcebispado;1679 Arcebispado;1680 Brandemburgo
Halle 11.97 51.48|1660 Arcebispado;1679 Arcebispado;1680 Brandemburgo
Erfurt 11.03 50.98|1660 Cidade de E;1663 Cidade de E;1664 Eleitorado de M
Brunsvique 10.52 52.27|1660 Cidade de B;1670 Cidade de B;1671 Principado de Brun
Oldenburg 8.21 53.14|1660 Condado de Old;1666 Condado de Old;1667 Condados de Old
Altenburg 12.43 50.99|1660 Ducado de Saxe-Alt;1671 Ducado de Saxe-Alt;1672 Ducado de Saxe-Gota-A;1682 Ducado de Saxe-Gota-A
Gota 10.7 50.95|1660 Ducado de Saxe-Gota;1672 Ducado de Saxe-Gota-A;1682 Ducado de Saxe-Gota-A
Coburgo 10.96 50.26|1671 Ducado de Saxe-Alt;1672 Ducado de Saxe-Gota-A;1679 Ducado de Saxe-Gota-A;1680 Ducado de Saxe-Cob
Eisenach 10.32 50.98|1661 Ducado de Saxe-Wei;1662 Ducado de Saxe-Eise
Jena 11.59 50.93|1671 Ducado de Saxe-Wei;1672 Ducado de Saxe-Jena
Weimar 11.33 50.98|1660 Ducado de Saxe-Wei;1682 Ducado de Saxe-Wei
Neuburg 11.18 48.73|1660 Ducado do Palatinado-Neu;1682 Ducado do Palatinado-Neu
Sulzbach 11.75 49.5|1660 Ducado do Palatinado-Sul;1682 Ducado do Palatinado-Sul
Heidelberg 8.69 49.41|1660 Eleitorado do Pal;1682 Eleitorado do Pal
Stade 9.47 53.6|1675 Bremen-Verden (Su;1676 Bremen-Verden (oc;1678 Bremen-Verden (oc;1679 Bremen-Verden (Su
Wismar 11.46 53.89|1674 Wismar (Su;1675 Wismar (oc;1679 Wismar (oc;1680 Wismar (Su
Schleswig 9.56 54.52|1674 Ducado de Holstein-G;1675 Ducado de Schl;1678 Ducado de Schl;1679 Ducado de Holstein-G
Szczecin 14.55 53.43|1660 Pomerânia Su;1676 Pomerânia Su;1677 Pomerânia Sueca (ocupação b;1679 Pomerânia Su
Stralsund 13.09 54.31|1677 Pomerânia Su;1678 Pomerânia Sueca (ocupação b;1679 Pomerânia Su
Rügen 13.43 54.42|1676 Pomerânia Su;1677 Pomerânia Sueca (ocupação d;1679 Pomerânia Su
Gryfino_leste 14.6 53.25|1660 Pomerânia Su;1674 Pomerânia Su;1682 Brandemburgo
Visby 18.3 57.64|1675 Suécia;1676 Gotl;1678 Gotl;1679 Suécia
Kristianstad 14.16 56.03|1675 Suécia;1676 Escânia;1677 Escânia;1678 Suécia
Malmö 13.0 55.6|1660 Suécia;1677 Suécia;1682 Suécia
Vilnius 25.28 54.69|1660 Lituânia or;1661 República das D;1682 República das D
Polotsk 28.79 55.49|1660 Lituânia or;1666 Lituânia or;1667 República das D
Minsk 27.57 53.9|1660 República das D;1682 República das D
Smolensk 32.05 54.78|1660 Czarado;1682 Czarado
Nevel 29.93 56.02|1677 Czarado;1678 República das D;1682 República das D
Velikiye_Luki 30.54 56.34|1660 Czarado;1682 Czarado
Kiev 30.52 50.45|1660 Czarado;1682 Czarado
Pereiaslav 31.45 50.07|1660 Hetmanato Cossaco (sob suserania r;1682 Hetmanato Cossaco (sob suserania r
Kamianets 26.58 48.68|1671 República das D;1672 Império Oto;1682 Império Oto
Lviv 24.03 49.84|1660 República das D;1682 República das D
Chyhyryn 32.66 49.08|1660 Hetmanato Cossaco da M;1669 Hetmanato Cossaco da M;1676 Czarado;1678 Hetmanato Cossaco da M
Bratslav 28.94 48.82|1660 Hetmanato Cossaco da M;1682 Hetmanato Cossaco da M
Bila_Tserkva 30.11 49.8|1660 República das D;1682 República das D
Khotyn 26.49 48.51|1660 Principado da Mol;1682 Principado da Mol
Astracã 48.04 46.35|1669 Czarado;1670 Baixo Volga;1671 Czarado
Albazin 124.1 53.4|1664 Povos do Amur;1665 Czarado;1682 Czarado
Nerchinsk 116.55 51.98|1660 Czarado;1682 Czarado
Kunming 102.83 24.88|1672 Império Qing;1673 Três F;1680 Três F;1681 Império Qing
Changsha 112.94 28.23|1673 Império Qing;1674 Três F;1676 Três F;1679 Império Qing
Hengyang 112.6 26.9|1674 Três F;1678 Três F;1679 Império Qing
Chengdu 104.07 30.67|1673 Império Qing;1674 Três F;1679 Três F;1680 Império Qing
Fuzhou 119.3 26.08|1674 Três F;1675 Três F;1676 Império Qing
Cantão 113.26 23.13|1675 Império Qing;1676 Três F;1677 Império Qing
Tainan 120.25 23.0|1660 Formosa;1661 Reino de Tung;1662 Reino de Tung;1682 Reino de Tung
Hualien 121.55 23.98|1660 Povos indígenas de T;1682 Povos indígenas de T
Xiamen 118.1 24.47|1660 Reino de Tung;1662 Reino de Tung;1663 Império Qing;1674 Reino de Tung;1679 Reino de Tung;1680 Império Qing
Kashgar 75.99 39.47|1660 Canato de Y;1679 Canato de Y;1680 Altishahr
Hami 93.5 42.8|1660 Canato de Y;1678 Canato de Y;1679 Canato Zun
Tsaparang 79.67 31.48|1660 Reino de Lad;1678 Reino de Lad;1679 Canato Khoshut
Lhasa 91.11 29.65|1660 Canato Khoshut;1682 Canato Khoshut
Chittagong 91.83 22.35|1660 Reino de Mrauk;1665 Reino de Mrauk;1666 Império Mogol
Daca 90.41 23.71|1660 Império Mogol;1682 Império Mogol
Guwahati 91.75 26.18|1661 Reino Ahom;1662 Império Mogol;1666 Império Mogol;1667 Reino Ahom;1678 Reino Ahom;1679 Império Mogol;1682 Reino Ahom
Garhgaon 94.75 26.93|1661 Reino Ahom;1662 Assam;1663 Reino Ahom
Cooch_Behar 89.45 26.32|1660 Reino de Cooch;1661 Império Mogol;1662 Império Mogol;1663 Reino de Cooch;1682 Reino de Cooch
Pune 73.86 18.52|1662 Império Mogol;1664 Reino Maratha;1666 Império Mogol;1670 Reino Maratha
Raigad 73.44 18.23|1660 Reino Maratha;1682 Reino Maratha
Satara 74.0 17.68|1672 Sultanato de Bij;1673 Reino Maratha
Gingee 79.42 12.25|1676 Sultanato de Bij;1677 Reino Maratha
Mumbai 72.88 19.07|1660 Província do Norte;1664 Província do Norte;1665 Índia (Comp
Pondicherry 79.83 11.93|1673 Sultanato de Bij;1674 Índia Francesa;1682 Índia Francesa
Cochim 76.26 9.95|1660 Praças port;1662 Praças port;1663 Reino de Cochim
Quilon 76.6 8.9|1660 Praças port;1661 Principados do c/Reino de V
Thanjavur 79.13 10.79|1660 Reino de Thanjavur (nai;1672 Reino de Thanjavur (nai;1673 Reino de Thanj
Baçorá 47.78 30.5|1660 Eialete;1667 Eialete;1668 Império Oto
Hofuf 49.58 25.38|1660 Império Oto;1669 Império Oto;1670 Emirado de Bani
Cao_Bằng 106.26 22.67|1660 Cao;1676 Cao;1677 Đại
Hanói 105.85 21.03|1660 Đại;1682 Đại
Chiang_Mai 98.98 18.79|1661 Lan Na (vas;1662 Lan Na (oc;1663 Lan Na (oc;1664 Lan Na (vas
Semarang 110.42 -7.1|1660 Sultanato de Mat;1677 Sultanato de Mat;1678 Índias Or
Kediri 112.02 -7.82|1676 Sultanato de Mat;1677 Java or;1678 Sultanato de Mat
Banten 106.15 -6.12|1660 Sultanato de Ban;1682 Sultanato de Ban
Bone 120.25 -4.54|1660 Sultanato de Gowa;1666 Sultanato de Gowa;1667 Reino de Bone
Padang 100.4 -0.93|1660 Sultanato de Ac;1662 Sultanato de Ac;1663 Índias Or/Reino de Pag
Guam 144.79 13.45|1660 Guam (c;1667 Guam (c;1668 Guam (E
Nova_York -73.95 40.72|1660 Novos P;1663 Novos P;1664 Colônias ing;1673 Novos P;1674 Colônias ing
Albany -73.75 42.65|1663 Novos P;1664 Colônias ing;1673 Novos P;1682 Colônias ing
Filadélfia -75.17 39.98|1660 Lenapes;1681 Lenapes;1682 Colônias ing
Charles_Town -79.95 32.8|1669 Povos das C;1670 Colônias ing;1682 Colônias ing
Boston -71.06 42.36|1660 Colônias ing;1682 Colônias ing
Port_Royal_Acádia -65.5 44.75|1660 Acádia (oc;1669 Acádia (oc;1670 Acádia (F
Quebec -71.21 46.81|1660 Nova França;1682 Nova França
Santa_Fé -105.94 35.69|1660 Vice-Reino da N;1679 Vice-Reino da N;1680 Novo México
Moose_Factory -80.6 51.26|1669 Povos ind;1670 Terra de Rup;1682 Terra de Rup
Santa_Cruz -64.75 17.73|1660 Santa Cruz (O;1664 Santa Cruz (O;1665 Santa Cruz (F
Tobago -60.74 11.24|1660 Tobago (H;1665 Tobago (H;1668 Tobago (H;1676 Tobago (H
Paramaribo -55.2 5.82|1660 Suriname (I;1666 Suriname (I;1667 Suriname (H
Caiena -52.33 4.92|1660 Caiena;1663 Caiena;1664 Guiana F
Colônia_do_Sacramento -57.75 -34.42|1660 Vice-Reino do P;1682 Vice-Reino do P
Cafayate -65.98 -26.07|1660 Vales;1664 Vales;1665 Vice-Reino do P
Fez -5.0 34.03|1660 Zauia;1665 Zauia;1666 Marrocos
Marrakech -7.99 31.63|1660 Marraquexe;1667 Marraquexe;1668 Marrocos
Tétouan -5.4 35.55|1660 Norte de M;1665 Norte de M;1666 Marrocos
Agadir -9.55 30.42|1660 Principado de Taz;1669 Principado de Taz;1670 Marrocos
Rabat -6.83 34.0|1660 República de S;1667 República de S;1668 Marrocos
Mehdia -6.65 34.26|1660 La Mamora;1680 La Mamora;1681 Marrocos
Ayawaso -0.28 5.68|1660 Reino de Acra;1676 Reino de Acra;1677 Reino de Akw
Pungo_Andongo 15.58 -9.67|1660 Reino do Nd;1670 Reino do Nd;1671 Angola (P
Bulawayo 28.58 -20.15|1660 Reino de Butua;1679 Reino de Butua;1680 Império Roz
Mombaça 39.64 -4.03|1660 Mombaça;1682 Mombaça
Fort-Dauphin 46.98 -25.0|1660 Fort-D;1673 Fort-D;1674 Betsi
Cidade_do_Cabo 18.45 -33.93|1660 Colônia do C;1682 Colônia do C
Vác 19.13 47.78|1660 Império Oto;1671 Império Oto;1682 Império Oto
Timișoara 21.23 45.75|1660 Império Oto;1671 Império Oto;1682 Império Oto
Sarajevo 18.41 43.86|1660 Império Oto;1671 Império Oto;1682 Império Oto
Brașov 25.6 45.65|1660 Principado da Transilvânia (vassalo;1671 Principado da Transilvânia (vassalo;1682 Principado da Transilvânia (vassalo
Bratislava 17.11 48.15|1660 Monarquia;1671 Monarquia;1682 Monarquia
Viena 16.37 48.21|1660 Monarquia;1671 Monarquia;1682 Monarquia
Zagreb 15.98 45.81|1660 Monarquia;1671 Monarquia;1682 Monarquia
Mostar 17.81 43.34|1660 Império Oto;1671 Império Oto;1682 Império Oto
Split 16.45 43.52|1660 República de Ven;1671 República de Ven;1682 República de Ven
Dubrovnik 18.1 42.65|1660 República de Rag;1671 República de Rag;1682 República de Rag
Lefkada 20.7 38.75|1660 Império Oto;1671 Império Oto;1682 Império Oto
Corfu 19.9 39.6|1660 República de Ven;1671 República de Ven;1682 República de Ven
Tessalônica 22.95 40.65|1660 Império Oto;1671 Império Oto;1682 Império Oto
Bar 27.68 49.08|1660 Podólia;1671 Podólia;1682 Podólia
Iași 27.59 47.16|1660 Principado da Mol;1671 Principado da Mol;1682 Principado da Mol
Bucareste 26.1 44.43|1660 Principado da Val;1671 Principado da Val;1682 Principado da Val
Kyiv 30.52 50.45|1660 Czarado;1671 Czarado;1682 Czarado
Poltava 34.55 49.59|1660 Hetmanato;1671 Hetmanato;1682 Hetmanato
Abakan 91.4 53.7|1660 Quirguizes;1671 Quirguizes;1682 Quirguizes
Urga 106.9 47.92|1660 Mongóis;1671 Mongóis;1682 Mongóis
Luxemburgo 6.13 49.61|1660 Países Baixos Esp;1671 Países Baixos Esp;1682 Países Baixos Esp
Kortrijk 3.26 50.83|1660 Países Baixos Espanhóis (ocup;1671 Países Baixos Espanhóis (ocup;1682 Países Baixos Espanhóis (ocup
Ieper 2.88 50.85|1660 Reino da França;1671 Reino da França;1682 Reino da França
Colônia 6.96 50.94|1660 Cidade Livre Imperial de Col;1671 Cidade Livre Imperial de Col;1682 Cidade Livre Imperial de Col
Pinerolo 7.33 44.88|1660 Reino da França;1671 Reino da França;1682 Reino da França
Turim 7.68 45.07|1660 Ducado de Sab;1671 Ducado de Sab;1682 Ducado de Sab
Milão 9.19 45.46|1660 Espanha;1671 Espanha;1682 Espanha
Nápoles 14.25 40.85|1660 Espanha;1671 Espanha;1682 Espanha
Gênova 8.93 44.41|1660 República de Gên;1671 República de Gên;1682 República de Gên
Madri -3.7 40.42|1660 Espanha;1671 Espanha;1682 Espanha
Lisboa -9.14 38.72|1660 Reino de Port;1671 Reino de Port;1682 Reino de Port
Londres -0.12 51.5|1660 Reino da Ing;1671 Reino da Ing;1682 Reino da Ing
Edimburgo -3.19 55.95|1660 Reino da Esc;1671 Reino da Esc;1682 Reino da Esc
Hanôver 9.73 52.37|1660 Principado de Cal;1671 Principado de Cal;1682 Principado de Cal
Güstrow 12.18 53.79|1660 Ducado de Mecklemburgo-G;1671 Ducado de Mecklemburgo-G;1682 Ducado de Mecklemburgo-G
Riga 24.1 56.95|1660 Suécia;1671 Suécia;1682 Suécia
Orã -0.64 35.7|1660 Orã;1671 Orã;1682 Orã
Bagdá 44.4 33.3|1660 Império Oto;1671 Império Oto;1682 Império Oto
Isfahan 51.67 32.65|1660 Pérsia;1671 Pérsia;1682 Pérsia
Madras 80.27 13.08|1660 Índia (Comp;1671 Índia (Comp;1682 Índia (Comp
Délhi 77.2 28.65|1660 Império Mog;1671 Império Mog;1682 Império Mog
Goa 73.9 15.5|1660 Goa;1671 Goa;1682 Goa
Saigon 106.7 10.78|1660 Reino do Camb;1671 Reino do Camb;1682 Reino do Camb
Jacarta 106.85 -6.2|1660 Índias Orientais Hol;1671 Índias Orientais Hol;1682 Índias Orientais Hol
Manila 120.98 14.6|1660 Filipinas;1671 Filipinas;1682 Filipinas
Québec -71.21 46.81|1660 Nova Fran;1671 Nova Fran;1682 Nova Fran
York_Factory -92.3 57.0|1660 Fort Bou;1671 Fort Bou;1682 Fort Bou
Nojpetén -89.89 16.93|1660 Reino Itzá;1671 Reino Itzá;1682 Reino Itzá
Cidade_do_México -99.13 19.43|1660 Vice-Reino da Nova;1671 Vice-Reino da Nova;1682 Vice-Reino da Nova
Cap-Haïtien -72.2 19.76|1660 Saint-Dom;1671 Saint-Dom;1682 Saint-Dom
Havana -82.38 23.13|1660 Cuba/Capitania;1671 Cuba/Capitania;1682 Cuba/Capitania
Palmares -36.05 -9.17|1660 Quilombo;1671 Quilombo;1682 Quilombo
Recife -34.88 -8.05|1660 Estado do Bra;1671 Estado do Bra;1682 Estado do Bra
Salvador -38.5 -12.97|1660 Estado do Bra;1671 Estado do Bra;1682 Estado do Bra
Belém -48.5 -1.45|1660 Estado do Mar;1671 Estado do Mar;1682 Estado do Mar
Lima -77.03 -12.05|1660 Vice-Reino do Pe;1671 Vice-Reino do Pe;1682 Vice-Reino do Pe
Colônia -57.84 -34.46|1660 Colônia do Sac;1671 Colônia do Sac;1682 Colônia do Sac
Santiago -70.65 -33.45|1660 Capitania-Geral do Ch;1671 Capitania-Geral do Ch;1682 Capitania-Geral do Ch
Hotin 26.49 48.51|1660 Principado da Moldávia;1671 Principado da Moldávia;1682 Principado da Moldávia
Thatta 67.92 24.75|1660 Império Mogol;1671 Império Mogol;1682 Império Mogol
Buda 19.04 47.5|1660 Império Oto;1671 Império Oto;1682 Império Oto
Gante 3.72 51.05|1660 Países Baixos Espanhóis;1671 Países Baixos Espanhóis;1682 Países Baixos Espanhóis
Lêucade 20.7 38.83|1660 Império Oto;1671 Império Oto;1682 Império Oto
Malang 112.63 -7.98|1660 Sultanato de Mat;1671 Sultanato de Mat;1682 Sultanato de Mat
Gurramkonda 78.58 13.78|1660 Sultanato de Gol;1671 Sultanato de Gol;1682 Sultanato de Gol
Kadapa 78.82 14.47|1660 Sultanato de Gol;1671 Sultanato de Gol;1682 Sultanato de Gol
Arcot 79.33 12.9|1660 Sultanato de Gol;1671 Sultanato de Gol;1682 Sultanato de Gol
Machilipatnam 81.14 16.19|1660 Sultanato de Gol;1671 Sultanato de Gol;1682 Sultanato de Gol
Gooty 77.65 15.12|1660 Carnataca de Bij;1671 Carnataca de Bij;1682 Carnataca de Bij
Hyderabad_Decão 78.47 17.38|1660 Sultanato de Gol;1671 Sultanato de Gol;1682 Sultanato de Gol
Friburgo 7.85 47.99|1660 Reino da Fr;1671 Reino da Fr;1682 Reino da Fr
Petropavlovsk-Kamchatski 158.65 53.02|1660 Itelmenes;1671 Itelmenes;1682 Itelmenes
Mobile -88.04 30.69|1660 Luisiana (reiv;1671 Luisiana (reiv;1682 Luisiana (reiv
Nova_Orleans -90.07 29.95|1660 Luisiana (reiv;1671 Luisiana (reiv;1682 Luisiana (reiv
Karlsruhe 8.4 49.01|1660 Margraviato de Baden-Dur;1671 Margraviato de Baden-Dur;1682 Margraviato de Baden-Dur
Hyderabad-Sind 68.37 25.39|1660 Império Mog;1671 Império Mog;1682 Império Mog
Bencoolen 102.26 -3.8|1660 Sumatra;1671 Sumatra;1682 Sumatra
Lexington -84.5 38.04|1660 Vale do Ohio;1671 Vale do Ohio;1682 Vale do Ohio
Columbus -83.0 39.96|1660 Vale do Ohio;1671 Vale do Ohio;1682 Vale do Ohio
Chicago -87.63 41.87|1660 Miamis;1671 Miamis;1682 Miamis
Fort_Albany -81.68 52.21|1660 Terra de Rup;1671 Terra de Rup;1682 Terra de Rup
Spišská 20.44 49.0|1660 Principado da Alta/República das Duas;1671 Principado da Alta/República das Duas;1682 Principado da Alta/República das Duas
Alessandria 8.61 44.91|1660 Espanha;1671 Espanha;1682 Espanha
Casale 8.45 45.13|1660 Ducado de Mân;1671 Ducado de Mân;1682 Ducado de Mân
Mântua 10.79 45.16|1660 Ducado de Mân;1671 Ducado de Mân;1682 Ducado de Mân
Mirandola 11.07 44.89|1660 Ducado de Mir;1671 Ducado de Mir;1682 Ducado de Mir
Barcelonnette 6.65 44.39|1660 Ducado de Sab;1671 Ducado de Sab;1682 Ducado de Sab
Fenestrelle 7.05 45.04|1660 Reino da Fran;1671 Reino da Fran;1682 Reino da Fran
Finale 8.34 44.17|1660 Espanha;1671 Espanha;1682 Espanha
Cagliari 9.11 39.22|1660 Espanha;1671 Espanha;1682 Espanha
Palermo 13.36 38.12|1660 Espanha;1671 Espanha;1682 Espanha
Porto_Longone 10.4 42.77|1660 Espanha;1671 Espanha;1682 Espanha
Merano 11.16 46.67|1660 Monarquia;1671 Monarquia;1682 Monarquia
Landau 8.12 49.2|1660 Reino da Fran;1671 Reino da Fran;1682 Reino da Fran
Liège 5.57 50.64|1660 Principado-Bispado de Liège;1671 Principado-Bispado de Liège;1682 Principado-Bispado de Liège
Munique 11.58 48.14|1660 Eleitorado da Bav;1671 Eleitorado da Bav;1682 Eleitorado da Bav
Berlim 13.4 52.52|1660 Brandemburgo-Pr;1671 Brandemburgo-Pr;1682 Brandemburgo-Pr
Königsberg 20.51 54.71|1660 Brandemburgo-Pr;1671 Brandemburgo-Pr;1682 Brandemburgo-Pr
Celle 10.08 52.62|1660 Principado de Lun;1671 Principado de Lun;1682 Principado de Lun
Bremen_Stade 9.47 53.6|1660 Bremen-Verden (Su;1671 Bremen-Verden (Su;1682 Bremen-Verden (Su
Leipzig 12.37 51.34|1660 Eleitorado da Sax;1671 Eleitorado da Sax;1682 Eleitorado da Sax
Kiel 10.13 54.32|1660 Ducado de Hol;1671 Ducado de Hol;1682 Ducado de Hol
Quedlinburg 11.15 51.79|1660 Estados men;1671 Estados men;1682 Estados men
Nordhausen 10.79 51.5|1660 Estados men;1671 Estados men;1682 Estados men
Neuchâtel 6.93 47.0|1660 Principado de Neu;1671 Principado de Neu;1682 Principado de Neu
Mahón 4.26 39.88|1660 Espanha;1671 Espanha;1682 Espanha
Trípoli 13.18 32.88|1660 Tripolitânia ot;1671 Tripolitânia ot;1682 Tripolitânia ot
Narva 28.17 59.37|1660 Suécia;1671 Suécia;1682 Suécia
Tallinn 24.75 59.43|1660 Suécia;1671 Suécia;1682 Suécia
São_Petersburgo 30.35 59.93|1660 Suécia;1671 Suécia;1682 Suécia
Jelgava 23.72 56.65|1660 Ducado da Cur;1671 Ducado da Cur;1682 Ducado da Cur
Vyborg 28.73 60.71|1660 Suécia;1671 Suécia;1682 Suécia
Turku 22.27 60.45|1660 Suécia;1671 Suécia;1682 Suécia
Estocolmo 18.07 59.33|1660 Suécia;1671 Suécia;1682 Suécia
Varsóvia 21.01 52.23|1660 República das Duas;1671 República das Duas;1682 República das Duas
Baturyn 32.88 51.34|1660 Hetmanato;1671 Hetmanato;1682 Hetmanato
Moscou 37.62 55.75|1660 Czarado;1671 Czarado;1682 Czarado
Kandahar 65.7 31.61|1660 Pérsia;1671 Pérsia;1682 Pérsia
Jodhpur 73.02 26.29|1660 Império Mog;1671 Império Mog;1682 Império Mog
Kumasi -1.62 6.69|1660 Estados ax;1671 Estados ax;1682 Estados ax
Luang_Prabang 102.14 19.89|1660 Reino de Lan;1671 Reino de Lan;1682 Reino de Lan
Vientiane 102.61 17.96|1660 Reino de Lan;1671 Reino de Lan;1682 Reino de Lan
Louisbourg -60.0 45.92|1660 Acádia (Fr;1671 Acádia (Fr;1682 Acádia (Fr
Placentia -53.96 47.25|1660 Plaisance;1671 Plaisance;1682 Plaisance
Sacramento -57.84 -34.47|1660 Colônia do Sac;1671 Colônia do Sac;1682 Colônia do Sac
Georgetown -58.16 6.81|1660 Essequibo;1671 Essequibo;1682 Essequibo
Paramushir 155.8 50.35|1660 Ainus;1671 Ainus;1682 Ainus
Simushir 152.0 47.0|1660 Ainus;1671 Ainus;1682 Ainus
Kunashir 145.9 44.15|1660 Ainus;1671 Ainus;1682 Ainus
Novara 8.62 45.45|1660 Espanha;1671 Espanha;1682 Espanha
Vigevano 8.86 45.32|1660 Espanha;1671 Espanha;1682 Espanha
Mortara 8.74 45.25|1660 Espanha;1671 Espanha;1682 Espanha
Sassari 8.56 40.73|1660 Espanha;1671 Espanha;1682 Espanha
Bari 16.87 41.1|1660 Espanha;1671 Espanha;1682 Espanha
Orbetello 11.21 42.46|1660 Espanha;1671 Espanha;1682 Espanha
Helsinque 24.94 60.17|1660 Suécia;1671 Suécia;1682 Suécia
Savonlinna 28.88 61.87|1660 Suécia;1671 Suécia;1682 Suécia
Kythira 23.0 36.2|1660 República de Ven;1671 República de Ven;1682 República de Ven
Perth -3.43 56.4|1660 Reino da Esc;1671 Reino da Esc;1682 Reino da Esc
Inverness -4.22 57.48|1660 Reino da Esc;1671 Reino da Esc;1682 Reino da Esc
Ramanathapuram 78.83 9.37|1660 Reino de Mad;1671 Reino de Mad;1682 Reino de Mad
Nassau -77.35 25.06|1660 Bahamas;1671 Bahamas;1682 Bahamas
Farrukhabad 79.58 27.40|1660 Império Mog;1671 Império Mog;1682 Império Mog
Halifax -63.57 44.65|1660 Acádia (Fr;1671 Acádia (Fr;1682 Acádia (Fr
Ha_Tien 104.49 10.38|1660 Reino do Cam;1671 Reino do Cam;1682 Reino do Cam
Charlottetown -63.13 46.24|1660 Acádia (Fr;1671 Acádia (Fr;1682 Acádia (Fr
Braunau 13.04 48.26|1660 Eleitorado da Bav;1671 Eleitorado da Bav;1682 Eleitorado da Bav
Champasak 105.87 14.89|1660 Reino de Lan;1671 Reino de Lan;1682 Reino de Lan
Anadyr 177.0 64.8|1660 Chukotka;1671 Chukotka;1682 Chukotka
Nizhnekolymsk 160.9 68.5|1660 Czarado;1671 Czarado;1682 Czarado
Barnaul 83.77 53.35|1660 Altai;1671 Altai;1682 Altai
Iqaluit -68.52 63.75|1660 Inuítes;1671 Inuítes;1682 Inuítes
Kuujjuaq -68.4 58.1|1660 Innus;1671 Innus;1682 Innus
Montreal_ -73.6 45.5|1660 Nova França;1671 Nova França;1682 Nova França
Parma 10.33 44.8|1660 Ducado de Parma (Far;1671 Ducado de Parma (Far;1682 Ducado de Parma (Far
Bastia 9.45 42.7|1660 República de Gên;1671 República de Gên;1682 República de Gên
Corte 9.15 42.31|1660 República de Gên;1671 República de Gên;1682 República de Gên
Bergen_op_Zoom 4.29 51.49|1660 República das Sete;1671 República das Sete;1682 República das Sete
Hanau 8.92 50.13|1660 Condado de Han;1671 Condado de Han;1682 Condado de Han
Kazan 49.12 55.79|1660 Czarado;1671 Czarado;1682 Czarado
Tobolsk 68.25 58.2|1660 Czarado;1671 Czarado;1682 Czarado
Kragujevac 20.92 44.02|1660 Império Oto;1671 Império Oto;1682 Império Oto
Craiova 23.8 44.32|1660 Principado da Val;1671 Principado da Val;1682 Principado da Val
Imotski 17.21 43.45|1660 Império Oto;1671 Império Oto;1682 Império Oto
San_Sebastián -1.98 43.32|1660 Reino da Esp/Espanha;1671 Reino da Esp/Espanha;1682 Reino da Esp/Espanha
Nikopol 34.4 47.57|1660 Sich;1671 Sich;1682 Sich
Tbilisi 44.79 41.72|1660 Reinos de Kartli e Kakheti (vassalos da P;1671 Reinos de Kartli e Kakheti (vassalos da P;1682 Reinos de Kartli e Kakheti (vassalos da P
Yerevan 44.51 40.18|1660 Pérsia;1671 Pérsia;1682 Pérsia
Ganja 46.36 40.68|1660 Pérsia;1671 Pérsia;1682 Pérsia
Kapan 46.41 39.2|1660 Pérsia;1671 Pérsia;1682 Pérsia
Şamaxı 48.64 40.63|1660 Pérsia;1671 Pérsia;1682 Pérsia
Derbent 48.29 42.06|1660 Pérsia;1671 Pérsia;1682 Pérsia
Baku 49.87 40.41|1660 Pérsia;1671 Pérsia;1682 Pérsia
Rasht 49.58 37.28|1660 Pérsia;1671 Pérsia;1682 Pérsia
Tabriz 46.29 38.08|1660 Pérsia;1671 Pérsia;1682 Pérsia
Shiraz 52.54 29.6|1660 Pérsia;1671 Pérsia;1682 Pérsia
Teerã 51.40 35.69|1660 Pérsia;1671 Pérsia;1682 Pérsia
Kerman 57.08 30.28|1660 Pérsia;1671 Pérsia;1682 Pérsia
Gorgan 54.44 36.84|1660 Pérsia;1671 Pérsia;1682 Pérsia
Mashhad 59.6 36.3|1660 Pérsia;1671 Pérsia;1682 Pérsia
Herat 62.2 34.35|1660 Pérsia;1671 Pérsia;1682 Pérsia
Cabul 69.17 34.53|1660 Império Mog;1671 Império Mog;1682 Império Mog
Murshidabad 88.27 24.18|1660 Império Mog;1671 Império Mog;1682 Império Mog
Cuttack 85.88 20.46|1660 Império Mog;1671 Império Mog;1682 Império Mog
Patna 85.14 25.6|1660 Império Mog;1671 Império Mog;1682 Império Mog
Lucknow 80.95 26.85|1660 Império Mog;1671 Império Mog;1682 Império Mog
Benares 82.97 25.32|1660 Império Mog;1671 Império Mog;1682 Império Mog
Bharatpur 77.49 27.22|1660 Império Mog;1671 Império Mog;1682 Império Mog
Nashik 73.79 20.0|1660 Império Mog;1671 Império Mog;1682 Império Mog
Surat 72.83 21.2|1660 Império Mog;1671 Império Mog;1682 Império Mog
Bharuch 72.99 21.7|1660 Império Mog;1671 Império Mog;1682 Império Mog
Trivandrum 76.94 8.52|1660 Reino de Ven;1671 Reino de Ven;1682 Reino de Ven
Sambalpur 83.97 21.47|1660 Reino de Sam;1671 Reino de Sam;1682 Reino de Sam
Balangir 83.49 20.72|1660 Reino de Sam;1671 Reino de Sam;1682 Reino de Sam
Bhawanipatna 83.16 19.91|1660 Reino de Kal;1671 Reino de Kal;1682 Reino de Kal
Xining 101.77 36.62|1660 Império Qing;1671 Império Qing;1682 Império Qing
Golmud 94.9 36.4|1660 Canato Kho;1671 Canato Kho;1682 Canato Kho
Yining 81.33 43.92|1660 Canato Zun;1671 Canato Zun;1682 Canato Zun
Tashkent 69.25 41.3|1660 Canato Caz;1671 Canato Caz;1682 Canato Caz
Petropavl 69.15 54.0|1660 Canato Caz/Czar;1671 Canato Caz/Czar;1682 Canato Caz/Czar
Aktobe 57.2 50.28|1660 Canato Caz;1671 Canato Caz;1682 Canato Caz
Siak 102.05 0.8|1660 Sultanato de Joh;1671 Sultanato de Joh;1682 Sultanato de Joh
Surabaia 112.7 -7.3|1660 Sultanato de Mat;1671 Sultanato de Mat;1682 Sultanato de Mat
Surakarta 110.83 -7.57|1660 Sultanato de Mat;1671 Sultanato de Mat;1682 Sultanato de Mat
Vĩnh_Long 105.97 10.25|1660 Reino do Cam;1671 Reino do Cam;1682 Reino do Cam
Cần_Thơ 105.78 10.04|1660 Reino do Cam;1671 Reino do Cam;1682 Reino do Cam
Ouidah 2.09 6.4|1660 Reino de Uid;1671 Reino de Uid;1682 Reino de Uid
Allada 2.15 6.66|1660 Reino de All;1671 Reino de All;1682 Reino de All
Nsawam -0.35 5.81|1660 Reino de Akw;1671 Reino de Akw;1682 Reino de Akw
Labé -12.28 11.32|1660 Povos;1671 Povos;1682 Povos
Aden 45.03 12.79|1660 Imamato;1671 Imamato;1682 Imamato
Tiberíades 35.53 32.79|1660 Império Oto;1671 Império Oto;1682 Império Oto
Riad 46.72 24.63|1660 Tribos;1671 Tribos;1682 Tribos
Savannah -81.09 32.08|1660 Nação Creek;1671 Nação Creek;1682 Nação Creek
Charleston -79.93 32.78|1660 Colônias;1671 Colônias;1682 Colônias
Natchez -91.4 31.56|1660 Natchez;1671 Natchez;1682 Natchez
Pensacola -87.2 30.42|1660 Fl/Vice-Reino da Nova;1671 Fl/Vice-Reino da Nova;1682 Fl/Vice-Reino da Nova
Christiansted -64.7 17.74|1660 Santa Cruz (Fr;1671 Santa Cruz (Fr;1682 Santa Cruz (Fr
Bogotá -74.08 4.61|1660 Vice-Reino do Peru;1671 Vice-Reino do Peru;1682 Vice-Reino do Peru
Caracas -66.9 10.48|1660 Províncias da V;1671 Províncias da V;1682 Províncias da V
Assunção -57.6 -25.3|1660 Vice-Reino do Peru;1671 Vice-Reino do Peru;1682 Vice-Reino do Peru
Rosário -60.65 -32.95|1660 Vice-Reino do Peru;1671 Vice-Reino do Peru;1682 Vice-Reino do Peru
Vila_Boa_de_Goiás -50.14 -15.93|1660 Povos;1671 Povos;1682 Povos
Nuuk -51.74 64.18|1660 Groenlândia (in;1671 Groenlândia (in;1682 Groenlândia (in
Rajpipla 73.5 21.87|1660 Império Mog;1671 Império Mog;1682 Império Mog
Brod 18.0 45.1|1660 Império Oto/Monarquia;1671 Império Oto/Monarquia;1682 Império Oto/Monarquia
Kharkiv 36.23 49.99|1660 Czarado;1671 Czarado;1682 Czarado
Orenburg 55.1 51.77|1660 Czarado;1671 Czarado;1682 Czarado
Midnapore 87.32 22.42|1660 Império Mog;1671 Império Mog;1682 Império Mog
Swellendam 20.44 -34.02|1660 Povos coi;1671 Povos coi;1682 Povos coi
Áden 45.0 12.79|1660 Imamato;1671 Imamato;1682 Imamato
Varanasi 83.0 25.32|1660 Império Mog;1671 Império Mog;1682 Império Mog
Beaufort -80.67 32.43|1660 Colônias/Nação Creek;1671 Colônias/Nação Creek;1682 Colônias/Nação Creek
Georgetown_SC -79.29 33.38|1660 Colônias;1671 Colônias;1682 Colônias
Emden 7.21 53.37|1660 Principado da Frís;1671 Principado da Frís;1682 Principado da Frís
Frankfurt 8.68 50.11|1660 Cidade Livre;1671 Cidade Livre;1682 Cidade Livre
Breslávia 17.03 51.11|1660 Monarquia;1671 Monarquia;1682 Monarquia
Praga 14.42 50.09|1660 Monarquia;1671 Monarquia;1682 Monarquia
Dresden 13.74 51.05|1660 Eleitorado da Sax;1671 Eleitorado da Sax;1682 Eleitorado da Sax
Bakhchysarai 33.86 44.75|1660 Canato da Crim;1671 Canato da Crim;1682 Canato da Crim
Merv 61.83 37.6|1660 Pérsia/Tribos;1671 Pérsia/Tribos;1682 Pérsia/Tribos
Lahore 74.34 31.55|1660 Império Mog;1671 Império Mog;1682 Império Mog
Multan 71.47 30.2|1660 Império Mog;1671 Império Mog;1682 Império Mog
Bahawalpur 71.68 29.4|1660 Império Mog;1671 Império Mog;1682 Império Mog
Srinagar 74.8 34.08|1660 Império Mog;1671 Império Mog;1682 Império Mog
Delhi 77.21 28.65|1660 Império Mog;1671 Império Mog;1682 Império Mog
Agra 78.02 27.18|1660 Império Mog;1671 Império Mog;1682 Império Mog
Jaipur 75.79 26.91|1660 Reinos rajputes (vas;1671 Reinos rajputes (vas;1682 Reinos rajputes (vas
Udaipur 73.68 24.58|1660 Reinos rajputes (vas;1671 Reinos rajputes (vas;1682 Reinos rajputes (vas
Ahmedabad 72.57 23.02|1660 Império Mog;1671 Império Mog;1682 Império Mog
Ujjain 75.77 23.18|1660 Império Mog/Confederação Mar;1671 Império Mog/Confederação Mar;1682 Império Mog/Confederação Mar
Thane 72.97 19.2|1660 Província do N;1671 Província do N;1682 Província do N
Bassein 72.83 19.37|1660 Província do N;1671 Província do N;1682 Província do N
Nagpur 79.09 21.15|1660 Reino de Deo;1671 Reino de Deo;1682 Reino de Deo
Madurai 78.12 9.92|1660 Reino de Mad;1671 Reino de Mad;1682 Reino de Mad
Kottayam 76.52 9.59|1660 Principados do c;1671 Principados do c;1682 Principados do c
Tiruchirappalli 78.7 10.8|1660 Reino de Mad;1671 Reino de Mad;1682 Reino de Mad
Bareilly 79.42 28.36|1660 Império Mog;1671 Império Mog;1682 Império Mog
Karikal 79.83 10.92|1660 Reino de Than;1671 Reino de Than;1682 Reino de Than
Katmandu 85.32 27.71|1660 Reinos Malla;1671 Reinos Malla;1682 Reinos Malla
Kirkuk 44.39 35.47|1660 Império Oto;1671 Império Oto;1682 Império Oto
Ras_al-Khaimah 55.96 25.78|1660 Xeicados;1671 Xeicados;1682 Xeicados
Mascate 58.4 23.6|1660 Mascate e;1671 Mascate e;1682 Mascate e
Kuwait 47.98 29.37|1660 Emirado de Bani;1671 Emirado de Bani;1682 Emirado de Bani
Acre 35.08 32.93|1660 Império Oto;1671 Império Oto;1682 Império Oto
Haifa 34.99 32.82|1660 Império Oto;1671 Império Oto;1682 Império Oto
Cairo 31.24 30.04|1660 Egito/Império Oto;1671 Egito/Império Oto;1682 Egito/Império Oto
Girga 31.89 26.34|1660 Egito/Império Oto;1671 Egito/Império Oto;1682 Egito/Império Oto
Khiva 60.36 41.38|1660 Canato de Khiva;1671 Canato de Khiva;1682 Canato de Khiva
Bucara 64.42 39.77|1660 Canato de Buk;1671 Canato de Buk;1682 Canato de Buk
Kyzylorda 65.5 44.85|1660 Baixo Syr;1671 Baixo Syr;1682 Baixo Syr
Urumqi 87.6 43.8|1660 Canato Zun;1671 Canato Zun;1682 Canato Zun
Ava 95.98 21.86|1660 Reino de Toun;1671 Reino de Toun;1682 Reino de Toun
Pegu 96.48 17.34|1660 Reino de Toun;1671 Reino de Toun;1682 Reino de Toun
Yangon 96.15 16.8|1660 Reino de Toun;1671 Reino de Toun;1682 Reino de Toun
Prome 95.22 18.82|1660 Reino de Toun;1671 Reino de Toun;1682 Reino de Toun
Kuala_Selangor 101.28 3.33|1660 Sultanato de Joh;1671 Sultanato de Joh;1682 Sultanato de Joh
Yogyakarta 110.36 -7.8|1660 Sultanato de Mat;1671 Sultanato de Mat;1682 Sultanato de Mat
Serang 106.15 -6.15|1660 Sultanato de Ban;1671 Sultanato de Ban;1682 Sultanato de Ban
Hue 107.59 16.46|1660 Cochinchina;1671 Cochinchina;1682 Cochinchina
Kyebi -0.55 6.17|1660 Estados ak;1671 Estados ak;1682 Estados ak
Rio_Grande -52.1 -32.03|1660 Povos/Charrua/Minuano;1671 Povos/Charrua/Minuano;1682 Povos/Charrua/Minuano
Santo_Ângelo -54.26 -28.3|1660 Vice-Reino do Peru/Missões;1671 Vice-Reino do Peru/Missões;1682 Vice-Reino do Peru/Missões
Roatán -86.53 16.33|1660 Capitania-Geral da Gua;1671 Capitania-Geral da Gua;1682 Capitania-Geral da Gua
Castries -60.99 14.01|1660 Santa Lúcia (neu;1671 Santa Lúcia (neu;1682 Santa Lúcia (neu
Nioro -9.59 15.23|1660 Povos/Tribos;1671 Povos/Tribos;1682 Povos/Tribos
Porto_Alegre -51.23 -30.03|1660 Povos;1671 Povos;1682 Povos
Rampur 79.03 28.81|1660 Império Mog;1671 Império Mog;1682 Império Mog
Baikonur 63.38 45.98|1660 Baixo Syr;1671 Baixo Syr;1682 Baixo Syr
Rivera -55.55 -30.9|1660 Vice-Reino do Peru/Povos;1671 Vice-Reino do Peru/Povos;1682 Vice-Reino do Peru/Povos
Masoller -55.19 -31.16|1660 Vice-Reino do Peru;1671 Vice-Reino do Peru;1682 Vice-Reino do Peru
Encarnação -55.87 -27.3|1660 Vice-Reino do Peru;1671 Vice-Reino do Peru;1682 Vice-Reino do Peru
Patiala 76.39 30.34|1660 Império Mog;1671 Império Mog;1682 Império Mog
Mysore 76.64 12.3|1660 Reino de Mys;1671 Reino de Mys;1682 Reino de Mys
Bednur 75.03 13.82|1660 Reino de Kel;1671 Reino de Kel;1682 Reino de Kel
Hetauda 85.03 27.43|1660 Reino de Makw;1671 Reino de Makw;1682 Reino de Makw
Gorkha 84.63 28.0|1660 Reino de Gor;1671 Reino de Gor;1682 Reino de Gor
Mrauk-U 93.2 20.59|1660 Reino de Mrauk;1671 Reino de Mrauk;1682 Reino de Mrauk
Mergui 98.6 12.44|1660 Reino de Ayu;1671 Reino de Ayu;1682 Reino de Ayu
Ayutthaya 100.57 14.35|1660 Reino de Ayu;1671 Reino de Ayu;1682 Reino de Ayu
Yarkand 77.24 38.42|1660 Altishahr;1671 Altishahr;1682 Altishahr
Pequim 116.4 39.9|1660 Império Qing;1671 Império Qing;1682 Império Qing
Montreal -73.57 45.5|1660 Nova França;1671 Nova França;1682 Nova França
Saint_John -66.06 45.27|1660 Acádia;1671 Acádia;1682 Acádia
Pittsburgh -80.0 40.44|1660 Treze/Luisiana/Wyandots;1671 Treze/Luisiana/Wyandots;1682 Treze/Luisiana/Wyandots
Syracuse -76.15 43.05|1660 Confederação Haud;1671 Confederação Haud;1682 Confederação Haud
Echota -84.2 35.5|1660 Nação Cher;1671 Nação Cher;1682 Nação Cher
St_Augustine -81.31 29.89|1660 Flórida (Esp;1671 Flórida (Esp;1682 Flórida (Esp
Saint-Louis -16.5 16.03|1660 Senegal (Fr;1671 Senegal (Fr;1682 Senegal (Fr
Victoria_SC 55.45 -4.62|1660 */-;1671 */-;1682 */-
Port_Stanley -59.79 -51.52|1660 */-/Ilhas Mal;1671 */-/Ilhas Mal;1682 */-/Ilhas Mal
Paris 2.35 48.86|1660 Reino da França;1671 Reino da França;1682 Reino da França
Mulhouse 7.34 47.75|1660 República de Mulhouse;1671 República de Mulhouse;1682 República de Mulhouse
Veneza 12.33 45.44|1660 República de Ven;1671 República de Ven;1682 República de Ven
Florença 11.25 43.77|1660 Grão-Ducado da Toscana;1671 Grão-Ducado da Toscana;1682 Grão-Ducado da Toscana
Lucca 10.5 43.84|1660 República de Luc;1671 República de Luc;1682 República de Luc
Roma 12.48 41.89|1660 Estados Papais;1671 Estados Papais;1682 Estados Papais
La_Valletta 14.51 35.9|1660 Malta;1671 Malta;1682 Malta
Berna 7.45 46.95|1660 Antiga Conf;1671 Antiga Conf;1682 Antiga Conf
Genebra 6.14 46.2|1660 República de Gen;1671 República de Gen;1682 República de Gen
Salzburgo 13.04 47.8|1660 Principado-Arce;1671 Principado-Arce;1682 Principado-Arce
Cracóvia 19.94 50.06|1660 República das Duas;1671 República das Duas;1682 República das Duas
Gdańsk 18.65 54.35|1660 República das Duas;1671 República das Duas;1682 República das Duas
Münster 7.63 51.96|1660 Principado-Bispado de Mün;1671 Principado-Bispado de Mün;1682 Principado-Bispado de Mün
Oldemburgo 8.21 53.14|1660 Condados de Old;1671 Condados de Old;1682 Condados de Old
Düsseldorf 6.78 51.22|1660 Ducado de Berg;1671 Ducado de Berg;1682 Ducado de Berg
Jülich 6.36 50.92|1660 Ducado de Jül;1671 Ducado de Jül;1682 Ducado de Jül
Mannheim 8.47 49.49|1660 Eleitorado do Pal;1671 Eleitorado do Pal;1682 Eleitorado do Pal
Rastatt 8.2 48.86|1660 Margraviato de Baden-Baden;1671 Margraviato de Baden-Baden;1682 Margraviato de Baden-Baden
Stuttgart 9.18 48.78|1660 Ducado de Würt;1671 Ducado de Würt;1682 Ducado de Würt
Bayreuth 11.58 49.94|1660 Margraviato de Brandemburgo-B;1671 Margraviato de Brandemburgo-B;1682 Margraviato de Brandemburgo-B
Nuremberg 11.08 49.45|1660 Cidade Livre Imperial de Nur;1671 Cidade Livre Imperial de Nur;1682 Cidade Livre Imperial de Nur
Hamburgo 10.0 53.55|1660 Cidade Livre;1671 Cidade Livre;1682 Cidade Livre
Schwerin 11.41 53.63|1660 Ducado de Meck;1671 Ducado de Meck;1682 Ducado de Meck
Copenhague 12.57 55.68|1660 Dinamarca-Nor;1671 Dinamarca-Nor;1682 Dinamarca-Nor
Douglas -4.48 54.15|1660 Senhorio de Man;1671 Senhorio de Man;1682 Senhorio de Man
Turbat 63.05 26.0|1660 Canato de Kal;1671 Canato de Kal;1682 Canato de Kal
Cetinje 18.92 42.39|1660 Príncipe-Bispado de Mon;1671 Príncipe-Bispado de Mon;1682 Príncipe-Bispado de Mon
Kherson 32.61 46.64|1660 Canato da Cri/Sich/Império Oto;1671 Canato da Cri/Sich/Império Oto;1682 Canato da Cri/Sich/Império Oto
Istambul 28.98 41.01|1660 Império Oto;1671 Império Oto;1682 Império Oto
Melitopol 35.37 46.85|1660 Canato da Cri;1671 Canato da Cri;1682 Canato da Cri
Hlukhiv 33.91 51.68|1660 Hetmanato;1671 Hetmanato;1682 Hetmanato
Elista 44.27 46.31|1660 Canato Cal;1671 Canato Cal;1682 Canato Cal
Kutaisi 42.7 42.25|1660 Reino de Ime;1671 Reino de Ime;1682 Reino de Ime
Damasco 36.29 33.51|1660 Império Oto;1671 Império Oto;1682 Império Oto
Jerusalém 35.23 31.78|1660 Império Oto;1671 Império Oto;1682 Império Oto
Meca 39.82 21.42|1660 Xerifado de Meca;1671 Xerifado de Meca;1682 Xerifado de Meca
Saná 44.21 15.35|1660 Imamato;1671 Imamato;1682 Imamato
Gwadar 62.33 25.12|1660 Canato de Kal;1671 Canato de Kal;1682 Canato de Kal
Leh 77.58 34.16|1660 Reino de Lad;1671 Reino de Lad;1682 Reino de Lad
Bhuj 69.67 23.25|1660 Reino de Kut;1671 Reino de Kut;1682 Reino de Kut
Ranchi 85.33 23.36|1660 Chefias;1671 Chefias;1682 Chefias
Jabalpur 79.95 23.17|1660 Reino de Gar;1671 Reino de Gar;1682 Reino de Gar
Jagdalpur 82.02 19.08|1660 Reino de Bas;1671 Reino de Bas;1682 Reino de Bas
Chitradurga 76.4 14.23|1660 Chitra;1671 Chitra;1682 Chitra
Savanur 75.33 14.97|1660 Nababado de Sav;1671 Nababado de Sav;1682 Nababado de Sav
Colombo 79.86 6.93|1660 Ceilão Hol;1671 Ceilão Hol;1682 Ceilão Hol
Kandy 80.64 7.29|1660 Reino de Kandy;1671 Reino de Kandy;1682 Reino de Kandy
Galle 80.22 6.03|1660 Ceilão Hol;1671 Ceilão Hol;1682 Ceilão Hol
Jumla 82.18 29.27|1660 Reinos Bai;1671 Reinos Bai;1682 Reinos Bai
Almora 79.66 29.6|1660 Reino de Kum;1671 Reino de Kum;1682 Reino de Kum
Imphal 93.94 24.81|1660 Reino de Man;1671 Reino de Man;1682 Reino de Man
Bangcoc 100.5 13.75|1660 Reino de Ayu;1671 Reino de Ayu;1682 Reino de Ayu
Patani 101.27 6.87|1660 Reino de Ayu/Sultanato de Pat;1671 Reino de Ayu/Sultanato de Pat;1682 Reino de Ayu/Sultanato de Pat
Phnom_Penh 104.92 11.56|1660 Reino do Cam;1671 Reino do Cam;1682 Reino do Cam
Penang 100.33 5.41|1660 Kedah;1671 Kedah;1682 Kedah
Malaca 102.25 2.2|1660 Malaca;1671 Malaca;1682 Malaca
Banyuwangi 114.37 -8.22|1660 Reino de Bla;1671 Reino de Bla;1682 Reino de Bla
Ambon 128.18 -3.7|1660 Índias Orientais Hol;1671 Índias Orientais Hol;1682 Índias Orientais Hol
Cebu 123.89 10.3|1660 Filipinas;1671 Filipinas;1682 Filipinas
Jolo 121.0 6.05|1660 Sultanato de Sulu;1671 Sultanato de Sulu;1682 Sultanato de Sulu
Macau 113.55 22.2|1660 Macau;1671 Macau;1682 Macau
Tóquio 139.69 35.69|1660 Japão;1671 Japão;1682 Japão
Naha 127.68 26.21|1660 Reino de Ry/Reino das Ry/Ryukyu;1671 Reino de Ry/Reino das Ry/Ryukyu;1682 Reino de Ry/Reino das Ry/Ryukyu
Seul 126.98 37.57|1660 Reino de Jos;1671 Reino de Jos;1682 Reino de Jos
Argel 3.06 36.75|1660 Regência;1671 Regência;1682 Regência
El_Jadida -8.5 33.25|1660 Mazagão;1671 Mazagão;1682 Mazagão
Túnis 10.17 36.8|1660 Beilhique;1671 Beilhique;1682 Beilhique
Murzuq 13.92 25.92|1660 Fezzan;1671 Fezzan;1682 Fezzan
Sennar 33.57 13.55|1660 Sultanato Funje;1671 Sultanato Funje;1682 Sultanato Funje
El_Obeid 30.22 13.18|1660 Sultanato Fun;1671 Sultanato Fun;1682 Sultanato Fun
El_Fasher 25.35 13.63|1660 Sultanato de Dar;1671 Sultanato de Dar;1682 Sultanato de Dar
Gondar 37.46 12.6|1660 Abissínia;1671 Abissínia;1682 Abissínia
Kilwa 39.51 -8.96|1660 Sultanato de Kil;1671 Sultanato de Kil;1682 Sultanato de Kil
Quelimane 36.89 -17.88|1660 Moçambique/África Oriental Port;1671 Moçambique/África Oriental Port;1682 Moçambique/África Oriental Port
Luanda 13.23 -8.84|1660 Angola;1671 Angola;1682 Angola
Abomei 1.99 7.19|1660 Reino do Dao;1671 Reino do Dao;1682 Reino do Dao
Oió 3.93 7.85|1660 Império de Oió;1671 Império de Oió;1682 Império de Oió
Kano 8.52 12.0|1660 Estados hau;1671 Estados hau;1682 Estados hau
Graaff-Reinet 24.53 -32.25|1660 Povos/Khoi/San;1671 Povos/Khoi/San;1682 Povos/Khoi/San
Antananarivo 47.52 -18.91|1660 Reino/Reinos de Ime;1671 Reino/Reinos de Ime;1682 Reino/Reinos de Ime
Port_Louis 57.5 -20.16|1660 Ilha de França/Maurício/Isle;1671 Ilha de França/Maurício/Isle;1682 Ilha de França/Maurício/Isle
Richmond -77.44 37.54|1660 Treze/Província/Colônia;1671 Treze/Província/Colônia;1682 Treze/Província/Colônia
Chattanooga -85.31 35.05|1660 Reserva/Nação Che;1671 Reserva/Nação Che;1682 Reserva/Nação Che
Montgomery -86.3 32.38|1660 Reserva/Nação Creek;1671 Reserva/Nação Creek;1682 Reserva/Nação Creek
San_Francisco -122.42 37.77|1660 */-;1671 */-;1682 */-
San_Diego -117.16 32.72|1660 */-;1671 */-;1682 */-
Saint-Pierre -56.18 46.78|1660 São Pedro/Saint-P;1671 São Pedro/Saint-P;1682 São Pedro/Saint-P
Guatemala -90.51 14.63|1660 Capitania-Geral da Gua;1671 Capitania-Geral da Gua;1682 Capitania-Geral da Gua
Belize -88.2 17.5|1660 Assentamento;1671 Assentamento;1682 Assentamento
Kingston -76.79 17.97|1660 Jamaica/Índias Ocid;1671 Jamaica/Índias Ocid;1682 Jamaica/Índias Ocid
Santo_Domingo -69.9 18.48|1660 Santo Domingo (E;1671 Santo Domingo (E;1682 Santo Domingo (E
Porto_Príncipe -72.34 18.54|1660 Saint-Domingue;1671 Saint-Domingue;1682 Saint-Domingue
Pointe-à-Pitre -61.53 16.24|1660 Guadalupe;1671 Guadalupe;1682 Guadalupe
Basseterre-KN -62.72 17.3|1660 São Crist;1671 São Crist;1682 São Crist
Port_of_Spain -61.51 10.65|1660 Trinidad (E;1671 Trinidad (E;1682 Trinidad (E
Cusco -71.98 -13.52|1660 Vice-Reino do Peru;1671 Vice-Reino do Peru;1682 Vice-Reino do Peru
La_Paz -68.15 -16.5|1660 Vice-Reino do Peru;1671 Vice-Reino do Peru;1682 Vice-Reino do Peru
Potosí -65.75 -19.58|1660 Vice-Reino do Peru;1671 Vice-Reino do Peru;1682 Vice-Reino do Peru
Mendoza -68.84 -32.89|1660 Capitania-Geral do Ch;1671 Capitania-Geral do Ch;1682 Capitania-Geral do Ch
Temuco -72.6 -38.74|1660 Wallmapu;1671 Wallmapu;1682 Wallmapu
Buenos_Aires -58.38 -34.6|1660 Vice-Reino do Peru/Governorado do Rio;1671 Vice-Reino do Peru/Governorado do Rio;1682 Vice-Reino do Peru/Governorado do Rio
Rio_de_Janeiro -43.2 -22.9|1660 Estado do Bra;1671 Estado do Bra;1682 Estado do Bra
Sydney 151.21 -33.87|1660 Povos;1671 Povos;1682 Povos
Alice_Springs 133.88 -23.7|1660 Arrernte;1671 Arrernte;1682 Arrernte
Auckland 174.76 -36.85|1660 Nova Zel;1671 Nova Zel;1682 Nova Zel
Honolulu -157.86 21.31|1660 Reino/Reinos/Ilhas Hav;1671 Reino/Reinos/Ilhas Hav;1682 Reino/Reinos/Ilhas Hav
Papeete -149.57 -17.54|1660 Taiti/Reino/Povos;1671 Taiti/Reino/Povos;1682 Taiti/Reino/Povos'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in re.split(r';(?! )',r):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q in('-','*None') if x in('*','-') else q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
