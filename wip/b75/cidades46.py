"""Prova do bloco 1635-1649: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades46.py [b46-formas.json]"""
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
T='''Edimburgo -3.19 55.95|1635 Reino da Esc;1640 Reino da Esc;1649 Reino da Esc
Newcastle -1.61 54.97|1639 Reino da Ing;1640 Norte da Ing;1641 Reino da Ing
Oxford -1.26 51.75|1641 Reino da Ing;1642 Inglaterra (á;1645 Inglaterra (á;1646 Reino da Ing
Londres -0.13 51.5|1635 Reino da Ing;1648 Reino da Ing;1649 Commonwealth da Inglaterra
York -1.08 53.96|1642 Inglaterra (á;1643 Inglaterra (á;1644 Reino da Ing
Dublin -6.3 53.34|1635 Reino da Irl;1646 Reino da Irl;1649 Irlanda (ocup
Kilkenny -7.25 52.65|1640 Reino da Irl;1642 Irlanda Conf;1648 Irlanda Conf;1649 Irlanda (confed
Barcelona 2.15 41.4|1639 Espanha;1640 Catalunha (rev;1641 Catalunha (sob;1649 Catalunha (sob
Lleida 0.62 41.62|1641 Catalunha;1642 Catalunha;1643 Catalunha;1644 Espanha
Perpinhã 2.89 42.69|1641 Espanha;1642 Rossilhão;1649 Rossilhão
Lisboa -9.14 38.72|1635 Portugal (União;1639 Portugal (União;1640 Reino de Port;1649 Reino de Port
Arras 2.78 50.29|1639 Países Baixos Esp;1640 Países Baixos Espanhóis (oc
Dunquerque 2.4 51.02|1645 Países Baixos Esp;1646 Países Baixos Espanhóis (oc;1649 Países Baixos Espanhóis (oc
Thionville 6.17 49.36|1642 Países Baixos Esp;1643 Reino da França
Breda_NL 4.78 51.59|1636 Países Baixos Esp;1637 República das Sete
Hulst 4.05 51.28|1644 Países Baixos Esp;1645 República das Sete
Venlo 6.17 51.37|1636 República das Sete;1637 Países Baixos Esp
Turim 7.68 45.07|1635 Ducado de Sab;1639 Ducado de Sab;1640 Ducado de Sab;1649 Ducado de Sab
Vercelli 8.42 45.33|1637 Ducado de Sab;1638 Vercelli
Castro_Lácio 11.65 42.53|1640 Ducado de Par;1641 Estados Papais;1644 Ducado de Par
Nápoles 14.25 40.85|1646 Espanha;1647 Nápoles;1648 Espanha
Stralsund 13.08 54.31|1635 Pomerânia (oc;1647 Pomerânia (oc;1648 Pomerânia S
Kołobrzeg 15.6 54.15|1635 Pomerânia (oc;1647 Pomerânia (oc;1648 Pomerânia Or
Bremervörde 9.14 53.48|1644 Príncipe-Arc;1645 Bremen-Verden (oc;1648 Bremen-Verden (S
Halberstadt 11.05 51.9|1635 Principado-Bispado de Halb;1648 Brandemburgo
Heidelberg 8.69 49.41|1635 Palatinado Renano (ocupação b;1648 Palatinado Renano (ocupação b;1649 Eleitorado do Pal
Breisach 7.61 48.03|1637 Monarquia;1638 Breisach (B;1639 Breisach (oc;1648 Reino da França
Colmar 7.36 48.08|1635 Alsácia (oc;1647 Alsácia (oc;1648 Reino da França
Marburgo 8.77 50.81|1644 Landgraviato de Hesse-D;1645 Landgraviato de Hesse-K
Leipzig 12.38 51.34|1641 Eleitorado da Sax;1642 Leipzig;1649 Leipzig
Olomouc 17.25 49.6|1641 Monarquia;1642 Olomouc;1649 Olomouc
Praga 14.44 50.09|1635 Monarquia;1649 Monarquia
Kiev 30.52 50.45|1635 República das Du;1647 República das Du;1648 Hetmanato;1649 Hetmanato
Smolensk 32.05 54.78|1635 República das Du;1649 República das Du
Riga 24.11 56.95|1635 Suécia;1649 Suécia
Königsberg 20.6 54.7|1635 Ducado da Prússia;1649 Ducado da Prússia
Aarhus 10.15 56.16|1643 Dinamarca-Noruega;1644 Dinamarca (oc;1645 Dinamarca-N
Helsingborg 12.7 56.05|1643 Dinamarca-N;1644 Escânia;1645 Dinamarca-N
Halmstad 12.88 56.68|1643 Dinamarca-N;1644 Escânia;1645 Suécia
Visby 18.3 57.63|1644 Dinamarca-N;1645 Suécia
Östersund 14.64 63.18|1644 Dinamarca-Noruega;1645 Suécia
Oradea 21.93 47.06|1635 Principado da Tran;1649 Principado da Tran
Košice 21.26 48.72|1635 Monarquia de Habsb;1644 Principado da Tran;1645 Principado da Tran;1647 Principado da Tran
Budapeste_46 19.04 47.5|1635 Império Oto;1649 Império Oto
Azov 39.42 47.11|1636 Azov (fort;1637 Azov (coss;1641 Azov (coss;1642 Azov (fort
Erivã 44.51 40.18|1635 Erivã;1636 Pérsia;1649 Pérsia
Bagdá 44.37 33.31|1635 Pérsia;1637 Pérsia;1638 Império Oto
Mossul 43.13 36.34|1635 Império Oto;1649 Império Oto
Moca 43.25 13.32|1635 Império Oto;1636 Imamato
Mascate 58.55 23.6|1635 Mascate e pra;1649 Mascate e pra
Balkh 66.9 36.76|1645 Canatos uzbeques e;1646 Balkh (oc;1647 Canatos uzbeques e
Pequim 116.4 39.9|1635 Dinastia Ming;1643 Dinastia Ming;1644 Império Qing
Xian 108.94 34.27|1642 Dinastia Ming;1643 Dinastia Shun;1644 Dinastia Shun;1645 Império Qing
Nanquim 118.78 32.05|1643 Dinastia Ming;1644 Ming do Sul (H;1645 Império Qing
Fuzhou 119.3 26.07|1644 Ming do Sul (H;1645 Ming do Sul (L;1646 Império Qing
Chengdu 104.07 30.67|1643 Dinastia Ming;1644 Grande Xi;1646 Grande Xi;1647 Ming do Sul (Yongl
Cantão 113.25 23.15|1645 Ming do Sul (L;1646 Ming do Sul (Y;1647 Império Q;1648 Ming do Sul (Y;1649 Ming do Sul (Y
Shenyang 123.43 41.8|1635 Jin Posterior;1636 Império Qing
Jinzhou 121.13 41.1|1641 Dinastia Ming;1642 Império Qing
Lassa 91.1 29.65|1635 Tibete (d;1641 Tibete (d;1642 Canato Khoshut
Keelung 121.74 25.13|1635 Formosa Esp;1641 Formosa Esp;1642 Formosa Hol
Yakutsk 129.73 62.03|1635 Czarado;1649 Czarado
Pune 73.86 18.52|1635 Sultanato de Bijap;1636 Sultanato de Bij
Nashik 73.79 20.0|1635 Sultanato de Ahm;1636 Império Mog
Hyderabad 78.47 17.38|1635 Sultanato de Gol;1649 Sultanato de Gol
Salher 73.94 20.72|1637 Reino de Bag;1638 Império Mog
Bengaluru 77.59 12.97|1637 Vijayanagara (dina;1638 Sultanato de Bij
Gingee 79.42 12.25|1635 Naiaques;1648 Naiaques;1649 Sultanato de Bij
Vellore 79.13 12.92|1635 Vijayanagara;1649 Vijayanagara
Galle 80.22 6.06|1639 Ceilão P;1640 Ceilão H
Batticaloa 81.7 7.71|1637 Ceilão Português;1638 Reino de Kandy;1649 Reino de Kandy
Malaca 102.25 2.19|1640 Malaca (P;1641 Malaca (H
Luanda 13.25 -8.82|1640 Angola (P;1641 Angola (oc;1647 Angola (oc;1648 Angola (P
São_Tomé 6.73 0.34|1640 São Tomé e P;1641 São Tomé (oc;1648 São Tomé e P
Recife -34.93 -8.06|1635 Brasil Hol;1644 Brasil Hol;1649 Brasil Hol
Salvador -38.5 -12.97|1635 Estado do Bra;1649 Estado do Bra
São_Luís -44.28 -2.53|1640 Estado do Mar;1641 Brasil Holandês;1642 Brasil Holandês;1644 Estado do Mar
Nova_Amsterdã -73.98 40.75|1635 Novos Países B;1649 Novos Países B
Fort_Christina -75.57 39.74|1637 Lenapes;1638 Nova Suécia;1649 Nova Suécia
Boston -71.06 42.36|1635 Colônias ing;1649 Colônias ing
Providência -81.37 13.35|1635 Ilha Prov;1640 Ilha Prov;1641 Vice-Reino do Peru
Granada -61.68 12.12|1635 Granada (car;1648 Granada (car;1649 Granada (Fr
Marraquexe -7.99 31.63|1635 Marrocos (d;1649 Marrocos (d
Salé -6.8 34.04|1635 Norte de Mar;1640 Norte de Mar;1641 Zauia de Dila
Philippsburg 8.45 49.23|1635 Principado-Bispado de Esp;1643 Principado-Bispado de Esp
Sedan 4.94 49.7|1635 Principado de Sed;1641 Principado de Sed
Timbuctu -3.0 16.75|1635 Paxalato;1649 Paxalato;1700 Paxalato;1736 Paxalato
Gao -0.04 16.27|1640 Paxalato;1711 Paxalato
Arguim -16.4 20.58|1635 Arguim (H;1649 Arguim (H;1677 Arguim (H
Ceuta -5.32 35.888|1635 Ceuta (P;1640 Espanha;1649 Espanha
Mahad 73.42 18.08|1640 Sultanato de Bij;1649 Sultanato de Bij
Lhasa 91.1 29.65|1635 Tibete (d;1641 Tibete (d;1642 Canato Kho
Dege 98.58 31.81|1635 Kham;1641 Kokonor (Kho
Chongqing 106.55 29.56|1645 Ming do Sul (L;1647 Ming do Sul (Y
Limerick -8.6 52.65|1635 Reino da Irlanda;1642 Irlanda Confederada (K;1649 Irlanda (confed
Galway -8.95 53.3|1635 Reino da Irlanda;1642 Irlanda Confederada (K;1649 Irlanda (confed
Olivença -7.1 38.68|1635 Espanha;1642 Reino de Port;1649 Reino de Port
Lębork 17.75 54.54|1635 Pomerânia (ocupação su;1642 República das Du;1649 República das Du
Chernihiv 31.29 51.49|1635 República das Duas Naç;1642 República das Duas Naç;1649 Hetmanato Cossaco
Vinnytsia 28.47 49.23|1635 República das Duas Naç;1642 República das Duas Naç;1649 Hetmanato
Kunming 102.71 25.05|1635 Dinastia Ming;1642 Dinastia Ming;1649 Ming do S
Guiyang 106.7 26.6|1635 Dinastia Ming;1642 Dinastia Ming;1649 Ming do S
Guilin 110.28 25.28|1635 Dinastia Ming;1642 Dinastia Ming;1649 Ming do Sul (Yongli)
Zhoushan 122.1 30.05|1635 Dinastia Ming;1642 Dinastia Ming;1649 Zhoushan
Xiamen_45 118.1 24.5|1635 Dinastia Ming;1642 Dinastia Ming;1649 Regime dos Z
Tobago -60.7 11.23|1635 Tobago (Holanda);1642 Tobago (car;1649 Tobago (car
Santa_Cruz_45 -64.75 17.73|1635 None;1642 Santa Cruz (Holanda e;1649 Santa Cruz (Inglaterra
Kolar 78.13 13.14|1635 Vijayanagara (dinastia;1642 Sultanato de Bij;1649 Sultanato de Bij
Pereiaslav 31.45 50.07|1635 República das Duas Naç;1642 República das Duas Naç;1649 Hetmanato Coss
Chyhyryn 32.66 49.08|1635 República das Duas Naç;1642 República das Duas Naç;1649 Hetmanato Coss
Bratslav 28.94 48.82|1635 República das Duas Naç;1642 República das Duas Naç;1649 Hetmanato Coss
Bila_Tserkva 30.11 49.8|1635 República das Duas Naç;1642 República das Duas Naç;1649 Hetmanato Coss
Kyiv 30.52 50.45|1635 República das Duas Naç;1642 República das Duas Naç;1649 Hetmanato Coss
Xiamen 118.1 24.47|1635 Dinastia Ming;1642 Dinastia Ming;1649 Regime dos Zheng
Raigad 73.44 18.23|1635 Sultanato de Ahmadnaga;1642 Sultanato de Bij;1649 Sultanato de Bij
Santa_Cruz -64.75 17.73|1635 None;1642 Santa Cruz (Holanda e;1649 Santa Cruz (Inglaterra
Tétouan -5.4 35.55|1635 Norte de Marrocos (al-;1642 Zauia;1649 Zauia
Rabat -6.83 34.0|1635 Norte de Marrocos (al-;1642 Zauia;1649 Zauia
Freiburg 7.85 48.0|1635 Monarquia;1642 Brisgóvia (ocupação fr;1649 Monarquia
Tânger -5.81 35.78|1635 Tânger (Port;1642 Tânger (Espanha);1649 Tânger (Port
Erfurt 11.03 50.98|1635 Cidade de E;1642 Erfurt (guarnição suec;1649 Erfurt (guarnição suec
Gota 10.7 50.95|1635 Ducado de Saxe-Weimar;1642 Ducado de Saxe-Gota;1649 Ducado de Saxe-Gota
Szczecin 14.55 53.43|1635 Pomerânia (ocupação su;1642 Pomerânia (ocupação su;1649 Pomerânia Su
Gryfino_leste 14.6 53.25|1635 Pomerânia (ocupação su;1642 Pomerânia (ocupação su;1649 Pomerânia Su
Fez -5.0 34.03|1635 Fez (facções locais);1642 Zauia;1649 Zauia
Fort-Dauphin 46.98 -25.0|1635 Betsimisarakas, betsil;1642 Betsimisarakas, betsil;1649 Fort-D
Poltava 34.55 49.59|1635 República das Duas Naç;1642 República das Duas Naç;1649 Hetmanato
Madras 80.27 13.08|1635 Vijayanagara (dinastia;1642 Índia (Comp;1649 Índia (Comp
Gurramkonda 78.58 13.78|1635 Vijayanagara (dinastia;1642 Vijayanagara (dinastia;1649 Vijayanagara (dinastia
Kadapa 78.82 14.47|1635 Vijayanagara (dinastia;1642 Vijayanagara (dinastia;1649 Vijayanagara (dinastia
Arcot 79.33 12.9|1635 Vijayanagara (dinastia;1642 Vijayanagara (dinastia;1649 Sultanato de Gol
Karlsruhe 8.4 49.01|1635 Baden-Durlach (dado a;1642 Baden-Durlach (dado a;1649 Margraviato de Baden-Dur
Porto_Longone 10.4 42.77|1635 Espanha;1642 Espanha;1649 Piombino e Porto Longo
Bremen_Stade 9.47 53.6|1635 Príncipe-Arcebispado d;1642 Príncipe-Arcebispado d;1649 Bremen-Verden (Su
Baturyn 32.88 51.34|1635 República das Duas Naç;1642 República das Duas Naç;1649 Hetmanato
Kandahar 65.7 31.61|1635 Pérsia;1642 Império Mogol;1649 Pérsia
Nizhnekolymsk 160.9 68.5|1635 Povos da Sibéria (even;1642 Povos da Sibéria (even;1649 Czarado
Yerevan 44.51 40.18|1635 Erivã (ocupação otoman;1642 Pérsia;1649 Pérsia
Xining 101.77 36.62|1635 Dinastia Ming;1642 Dinastia Ming;1649 Império Qing
Golmud 94.9 36.4|1635 Kokonor (mongóis);1642 Canato Kho;1649 Canato Kho
Castries -60.99 14.01|1635 Caribes;1642 Caribes;1649 Caribes
Mannheim 8.47 49.49|1635 Palatinado Renano (ocu;1642 Palatinado Renano (ocu;1649 Eleitorado do Pal
Hlukhiv 33.91 51.68|1635 República das Duas Naç;1642 República das Duas Naç;1649 Hetmanato
Richmond -77.44 37.54|1635 Povos algonquinos do l;1642 Povos algonquinos do l;1649 Povos algonquinos do l
Belize -88.2 17.5|1635 Vice-Reino da Nova Esp;1642 Assentamento;1649 Assentamento
Fiľakovo 19.82 48.27|1635 Monarquia;1649 Monarquia
Szécsény 19.52 48.08|1635 Monarquia;1649 Monarquia
Landau 8.12 49.2|1635 Cidade Livre de Land;1642 Cidade Livre de Land;1644 Médio Reno;1649 Médio Reno
Agartala 91.28 23.83|1635 Reino de Trip;1649 Reino de Trip;1650 Reino de Trip;1760 Reino de Trip;1761 Nababado de Beng
Osorno -73.14 -40.57|1635 Wallmapu;1649 Wallmapu;1650 Wallmapu;1700 Wallmapu;1792 Wallmapu;1793 Capitania-Geral do Chile
Valdivia -73.24 -39.81|1649 Capitania-Geral do Chile;1650 Capitania-Geral do Chile
Benguela 13.4 -12.58|1649 Angola (P;1650 Angola (P
Aberdeen -2.15 57.15|1635 Reino da Esc;1642 Reino da Esc;1649 Reino da Esc
Inverness -4.25 57.47|1635 Reino da Esc;1642 Reino da Esc;1649 Reino da Esc
Montmédy 5.37 49.52|1635 Países Baixos Esp;1642 Países Baixos Esp;1649 Países Baixos Esp
Lille 3.06 50.63|1635 Países Baixos Esp;1642 Países Baixos Esp;1649 Países Baixos Esp
Ypres 2.88 50.85|1635 Países Baixos Esp;1642 Países Baixos Esp;1649 Países Baixos Esp
Orange 4.81 44.14|1635 Principado de Or;1642 Principado de Or;1649 Principado de Or
Casale 8.45 45.13|1635 Casale;1642 Casale;1649 Casale
Varsóvia 21.01 52.23|1635 República das Du;1642 República das Du;1649 República das Du
Gdańsk 18.6 54.35|1635 República das Du;1642 República das Du;1649 República das Du
Lviv 24.03 49.84|1635 República das Du;1642 República das Du;1649 República das Du
Vilnius 25.28 54.69|1635 República das Du;1642 República das Du;1649 República das Du
Kharkiv 36.23 49.99|1635 Czarado;1642 Czarado;1649 Czarado
Tartu 26.72 58.38|1635 Suécia;1642 Suécia;1649 Suécia
Jelgava 23.72 56.65|1635 Ducado da Cur;1642 Ducado da Cur;1649 Ducado da Cur
Copenhague_45 12.53 55.67|1635 Dinamarca-N;1642 Dinamarca-N;1649 Dinamarca-N
Malmö 13.05 55.58|1635 Dinamarca-N;1642 Dinamarca-N;1649 Dinamarca-N
Trondheim 10.4 63.4|1635 Dinamarca-N;1642 Dinamarca-N;1649 Dinamarca-N
Lugoj 21.9 45.69|1635 Principado da Tran;1642 Principado da Tran;1649 Principado da Tran
Budapeste_45 19.04 47.5|1635 Império Oto;1642 Império Oto;1649 Império Oto
Bratislava_45 17.11 48.17|1635 Monarquia;1642 Monarquia;1649 Monarquia
Tainan 120.25 23.05|1635 Formosa H;1642 Formosa H;1649 Formosa H
Chita 113.5 52.05|1635 Transba;1642 Transba;1649 Transba
Colombo 79.88 6.93|1635 Ceilão P;1642 Ceilão P;1649 Ceilão P
Jaffna 80.02 9.7|1635 Ceilão P;1642 Ceilão P;1649 Ceilão P
Kandy 80.63 7.29|1635 Reino de Kandy;1642 Reino de Kandy;1649 Reino de Kandy
Mangalore 74.86 12.88|1635 Praças portuguesas do Can;1642 Praças portuguesas do Can;1649 Praças portuguesas do Can
Nagapattinam 79.83 10.77|1635 Nagapattinam;1642 Nagapattinam;1649 Nagapattinam
Bidar 77.52 17.91|1635 Sultanato de Bij;1642 Sultanato de Bij;1649 Sultanato de Bij
Ha_Tinh 105.88 18.34|1635 Đại Việt (d;1642 Đại Việt (d;1649 Đại Việt (d
Nha_Trang 109.17 12.25|1635 Champa (K;1642 Champa (K;1649 Champa (K
Cidade_do_Cabo 18.45 -33.95|1635 Povos cois;1642 Povos cois;1649 Povos cois
Marraquexe_45 -7.99 31.63|1635 Marrocos (d;1642 Marrocos (d;1649 Marrocos (d
Annapolis_Royal -65.4 44.75|1635 Acádia (Fr;1642 Acádia (Fr;1649 Acádia (Fr
Kingston_Jamaica -76.8 18.02|1635 Jamaica (Es;1642 Jamaica (Es;1649 Jamaica (Es
Natal -35.22 -5.8|1635 Brasil Hol;1642 Brasil Hol;1649 Brasil Hol
Port-de-Paix -72.83 19.92|1635 Hispaniola;1642 Hispaniola;1649 Hispaniola
Paramaribo -55.2 5.82|1635 Povos da Gui;1642 Povos da Gui;1649 Povos da Gui
Erie_PA -80.08 42.1|1635 Eries;1642 Eries;1649 Eries
Melilla -2.945 35.285|1635 Espanha;1642 Espanha;1649 Espanha
Philippeville 4.54 50.2|1635 Países Baixos Esp;1642 Países Baixos Esp;1649 Países Baixos Esp
Mariembourg 4.52 50.1|1635 Países Baixos Esp;1642 Países Baixos Esp;1649 Países Baixos Esp
Minsk 27.57 53.9|1635 República das D;1642 República das D;1649 República das D
Nerchinsk 116.55 51.98|1635 Transbai;1642 Transbai;1649 Transbai
Port_Royal_Acádia -65.5 44.75|1635 Acádia (F;1642 Acádia (F;1649 Acádia (F
Port_Royal -65.5 44.75|1635 Acádia (F;1642 Acádia (F;1649 Acádia (F
Caiena -52.33 4.92|1635 Povos da Gui;1642 Povos da Gui;1649 Povos da Gui
Marrakech -7.99 31.63|1635 Marrocos (dinastia saad;1642 Marrocos (dinastia saad;1649 Marrocos (dinastia saad
Cap-Haïtien -72.2 19.76|1635 Hispaniola oc;1642 Hispaniola oc;1649 Hispaniola oc
Porto_Príncipe -72.34 18.54|1635 Hispaniola oc;1642 Hispaniola oc;1649 Hispaniola oc
Mortara 8.74 45.25|1635 Espanha;1642 Espanha;1649 Espanha
Perth -3.43 56.4|1635 Reino da Esc;1642 Reino da Esc;1649 Reino da Esc
Saint-Louis -16.5 16.03|1635 Povos e che;1642 Povos e che;1649 Povos e che
Budapeste 19.04 47.5|1635 Império Oto;1642 Império Oto;1649 Império Oto
Esztergom 18.74 47.78|1635 Império Oto;1642 Império Oto;1649 Império Oto
Kassa_Košice 21.26 48.72|1635 Monarquia;1642 Monarquia;1649 Monarquia
Cluj 23.59 46.77|1635 Principado da Trans;1642 Principado da Trans;1649 Principado da Trans
Debrecen 21.63 47.53|1635 Principado da Trans;1642 Principado da Trans;1649 Principado da Trans
Satu_Mare 22.88 47.79|1635 Monarquia;1642 Monarquia;1649 Monarquia
Eger 20.37 47.9|1635 Império Oto;1642 Império Oto;1649 Império Oto
Komárno 18.13 47.76|1635 Monarquia;1642 Monarquia;1649 Monarquia
Belgrado 20.46 44.8|1635 Império Oto;1642 Império Oto;1649 Império Oto
Skradin 15.93 43.82|1635 Império Oto;1642 Império Oto;1649 Império Oto
Zadar 15.23 44.12|1635 República de V;1642 República de V;1649 República de V
Heraclião 25.13 35.33|1635 República de V;1642 República de V;1649 República de V
Chania 24.02 35.5|1635 Império Oto;1642 Império Oto;1649 Império Oto
Bruxelas 4.35 50.85|1635 Países Baixos Esp;1642 Países Baixos Esp;1649 Países Baixos Esp
Cambrai 3.24 50.18|1635 Países Baixos Esp;1642 Países Baixos Esp;1649 Países Baixos Esp
Dinant 4.92 50.255|1635 Principado-Bispado de L;1642 Principado-Bispado de L;1649 Principado-Bispado de L
Besançon 6.02 47.24|1635 Franco-Condado (Esp;1642 Franco-Condado (Esp;1649 Franco-Condado (Esp
Nancy 6.18 48.69|1635 Ducado da Lorena (oc;1642 Ducado da Lorena (oc;1649 Ducado da Lorena (oc
Estrasburgo 7.75 48.58|1635 Cidade Livre;1642 Cidade Livre;1649 Cidade Livre
Zweibrücken 7.36 49.25|1635 Ducado do Pal;1642 Ducado do Pal;1649 Ducado do Pal
Saarbrücken 7.0 49.24|1635 Principados de N;1642 Principados de N;1649 Principados de N
Amsterdã 4.9 52.37|1635 República das Sete;1642 República das Sete;1649 República das Sete
Guastalla 10.65 44.92|1635 Ducado de Gua;1642 Ducado de Gua;1649 Ducado de Gua
Magdeburgo 11.63 52.13|1635 Arcebispado;1642 Arcebispado;1649 Arcebispado
Halle 11.97 51.48|1635 Arcebispado;1642 Arcebispado;1649 Arcebispado
Brunsvique 10.52 52.27|1635 Cidade de B;1642 Cidade de B;1649 Cidade de B
Oldenburg 8.21 53.14|1635 Condado de Old;1642 Condado de Old;1649 Condado de Old
Altenburg 12.43 50.99|1635 Ducado de Saxe-Alt;1642 Ducado de Saxe-Alt;1649 Ducado de Saxe-Alt
Weimar 11.33 50.98|1635 Ducado de Saxe-Wei;1642 Ducado de Saxe-Wei;1649 Ducado de Saxe-Wei
Neuburg 11.18 48.73|1635 Ducado do Palatinado-Neu;1642 Ducado do Palatinado-Neu;1649 Ducado do Palatinado-Neu
Sulzbach 11.75 49.5|1635 Ducado do Palatinado-Sul;1642 Ducado do Palatinado-Sul;1649 Ducado do Palatinado-Sul
Velikiye_Luki 30.54 56.34|1635 Czarado;1642 Czarado;1649 Czarado
Khotyn 26.49 48.51|1635 Principado da Mol;1642 Principado da Mol;1649 Principado da Mol
Hualien 121.55 23.98|1635 Povos indígenas de T;1642 Povos indígenas de T;1649 Povos indígenas de T
Kashgar 75.99 39.47|1635 Canato de Y;1642 Canato de Y;1649 Canato de Y
Hami 93.5 42.8|1635 Canato de Y;1642 Canato de Y;1649 Canato de Y
Tsaparang 79.67 31.48|1635 Reino de Lad;1642 Reino de Lad;1649 Reino de Lad
Chittagong 91.83 22.35|1635 Reino de Mrauk;1642 Reino de Mrauk;1649 Reino de Mrauk
Daca 90.41 23.71|1635 Império Mogol;1642 Império Mogol;1649 Império Mogol
Cooch_Behar 89.45 26.32|1635 Reino de Cooch;1642 Reino de Cooch;1649 Reino de Cooch
Mumbai 72.88 19.07|1635 Província do Norte;1642 Província do Norte;1649 Província do Norte
Cochim 76.26 9.95|1635 Praças port;1642 Praças port;1649 Praças port
Quilon 76.6 8.9|1635 Praças port;1642 Praças port;1649 Praças port
Thanjavur 79.13 10.79|1635 Reino de Thanjavur (nai;1642 Reino de Thanjavur (nai;1649 Reino de Thanjavur (nai
Baçorá 47.78 30.5|1635 Eialete;1642 Eialete;1649 Eialete
Hofuf 49.58 25.38|1635 Império Oto;1642 Império Oto;1649 Império Oto
Cao_Bằng 106.26 22.67|1635 Cao;1642 Cao;1649 Cao
Hanói 105.85 21.03|1635 Đại;1642 Đại;1649 Đại
Semarang 110.42 -7.1|1635 Sultanato de Mat;1642 Sultanato de Mat;1649 Sultanato de Mat
Banten 106.15 -6.12|1635 Sultanato de Ban;1642 Sultanato de Ban;1649 Sultanato de Ban
Bone 120.25 -4.54|1635 Sultanato de Gowa;1642 Sultanato de Gowa;1649 Sultanato de Gowa
Padang 100.4 -0.93|1635 Sultanato de Ac;1642 Sultanato de Ac;1649 Sultanato de Ac
Guam 144.79 13.45|1635 Guam (c;1642 Guam (c;1649 Guam (c
Nova_York -73.95 40.72|1635 Novos P;1642 Novos P;1649 Novos P
Filadélfia -75.17 39.98|1635 Lenapes;1642 Lenapes;1649 Lenapes
Quebec -71.21 46.81|1635 Nova França;1642 Nova França;1649 Nova França
Santa_Fé -105.94 35.69|1635 Vice-Reino da N;1642 Vice-Reino da N;1649 Vice-Reino da N
Colônia_do_Sacramento -57.75 -34.42|1635 Vice-Reino do P;1642 Vice-Reino do P;1649 Vice-Reino do P
Cafayate -65.98 -26.07|1635 Vales;1642 Vales;1649 Vales
Agadir -9.55 30.42|1635 Principado de Taz;1642 Principado de Taz;1649 Principado de Taz
Mehdia -6.65 34.26|1635 La Mamora;1642 La Mamora;1649 La Mamora
Ayawaso -0.28 5.68|1635 Reino de Acra;1642 Reino de Acra;1649 Reino de Acra
Pungo_Andongo 15.58 -9.67|1635 Reino do Nd;1642 Reino do Nd;1649 Reino do Nd
Bulawayo 28.58 -20.15|1635 Reino de Butua;1642 Reino de Butua;1649 Reino de Butua
Mombaça 39.64 -4.03|1635 Mombaça;1642 Mombaça;1649 Mombaça
Pristina 21.17 42.66|1635 Império Otomano;1642 Império Otomano;1649 Império Otomano
Podgorica 19.26 42.44|1635 Império Otomano;1642 Império Otomano;1649 Império Otomano
Bratislava_44 17.11 48.15|1635 Monarquia;1642 Monarquia;1649 Monarquia
São_Tomé_de_Meliapor 80.25 13.02|1635 São Tomé de Meliapor (Portugal;1642 São Tomé de Meliapor (Portugal;1649 São Tomé de Meliapor (Portugal
Louisbourg -60.9 45.65|1635 Acádia (Fr;1642 Acádia (Fr;1649 Acádia (Fr
Charlottetown -63.1 46.25|1635 Acádia (Fr;1642 Acádia (Fr;1649 Acádia (Fr
Vác 19.13 47.78|1635 Império Oto;1642 Império Oto;1649 Império Oto
Timișoara 21.23 45.75|1635 Império Oto;1642 Império Oto;1649 Império Oto
Sarajevo 18.41 43.86|1635 Império Oto;1642 Império Oto;1649 Império Oto
Brașov 25.6 45.65|1635 Principado da Transilvânia (vassalo;1642 Principado da Transilvânia (vassalo;1649 Principado da Transilvânia (vassalo
Bratislava 17.11 48.15|1635 Monarquia;1642 Monarquia;1649 Monarquia
Viena 16.37 48.21|1635 Monarquia;1642 Monarquia;1649 Monarquia
Zagreb 15.98 45.81|1635 Monarquia;1642 Monarquia;1649 Monarquia
Mostar 17.81 43.34|1635 Império Oto;1642 Império Oto;1649 Império Oto
Split 16.45 43.52|1635 República de Ven;1642 República de Ven;1649 República de Ven
Dubrovnik 18.1 42.65|1635 República de Rag;1642 República de Rag;1649 República de Rag
Lefkada 20.7 38.75|1635 Império Oto;1642 Império Oto;1649 Império Oto
Corfu 19.9 39.6|1635 República de Ven;1642 República de Ven;1649 República de Ven
Tessalônica 22.95 40.65|1635 Império Oto;1642 Império Oto;1649 Império Oto
Iași 27.59 47.16|1635 Principado da Mol;1642 Principado da Mol;1649 Principado da Mol
Bucareste 26.1 44.43|1635 Principado da Val;1642 Principado da Val;1649 Principado da Val
Abakan 91.4 53.7|1635 Quirguizes;1642 Quirguizes;1649 Quirguizes
Urga 106.9 47.92|1635 Mongóis;1642 Mongóis;1649 Mongóis
Luxemburgo 6.13 49.61|1635 Países Baixos Esp;1642 Países Baixos Esp;1649 Países Baixos Esp
Pinerolo 7.33 44.88|1635 Reino da França;1642 Reino da França;1649 Reino da França
Milão 9.19 45.46|1635 Espanha;1642 Espanha;1649 Espanha
Gênova 8.93 44.41|1635 República de Gên;1642 República de Gên;1649 República de Gên
Madri -3.7 40.42|1635 Espanha;1642 Espanha;1649 Espanha
Hanôver 9.73 52.37|1635 Principado de Cal;1642 Principado de Cal;1649 Principado de Cal
Güstrow 12.18 53.79|1635 Ducado de Mecklemburgo-G;1642 Ducado de Mecklemburgo-G;1649 Ducado de Mecklemburgo-G
Orã -0.64 35.7|1635 Orã;1642 Orã;1649 Orã
Isfahan 51.67 32.65|1635 Pérsia;1642 Pérsia;1649 Pérsia
Délhi 77.2 28.65|1635 Império Mog;1642 Império Mog;1649 Império Mog
Goa 73.9 15.5|1635 Goa;1642 Goa;1649 Goa
Saigon 106.7 10.78|1635 Reino do Camb;1642 Reino do Camb;1649 Reino do Camb
Jacarta 106.85 -6.2|1635 Índias Orientais Hol;1642 Índias Orientais Hol;1649 Índias Orientais Hol
Manila 120.98 14.6|1635 Filipinas;1642 Filipinas;1649 Filipinas
Québec -71.21 46.81|1635 Nova Fran;1642 Nova Fran;1649 Nova Fran
Nojpetén -89.89 16.93|1635 Reino Itzá;1642 Reino Itzá;1649 Reino Itzá
Cidade_do_México -99.13 19.43|1635 Vice-Reino da Nova;1642 Vice-Reino da Nova;1649 Vice-Reino da Nova
Havana -82.38 23.13|1635 Cuba/Capitania;1642 Cuba/Capitania;1649 Cuba/Capitania
Palmares -36.05 -9.17|1635 Quilombo;1642 Quilombo;1649 Quilombo
Belém -48.5 -1.45|1635 Estado do Mar;1642 Estado do Mar;1649 Estado do Mar
Lima -77.03 -12.05|1635 Vice-Reino do Pe;1642 Vice-Reino do Pe;1649 Vice-Reino do Pe
Santiago -70.65 -33.45|1635 Capitania-Geral do Ch;1642 Capitania-Geral do Ch;1649 Capitania-Geral do Ch
Hotin 26.49 48.51|1635 Principado da Moldávia;1642 Principado da Moldávia;1649 Principado da Moldávia
Thatta 67.92 24.75|1635 Império Mogol;1642 Império Mogol;1649 Império Mogol
Buda 19.04 47.5|1635 Império Oto;1642 Império Oto;1649 Império Oto
Gante 3.72 51.05|1635 Países Baixos Espanhóis;1642 Países Baixos Espanhóis;1649 Países Baixos Espanhóis
Lêucade 20.7 38.83|1635 Império Oto;1642 Império Oto;1649 Império Oto
Malang 112.63 -7.98|1635 Sultanato de Mat;1642 Sultanato de Mat;1649 Sultanato de Mat
Machilipatnam 81.14 16.19|1635 Sultanato de Gol;1642 Sultanato de Gol;1649 Sultanato de Gol
Hyderabad_Decão 78.47 17.38|1635 Sultanato de Gol;1642 Sultanato de Gol;1649 Sultanato de Gol
Petropavlovsk-Kamchatski 158.65 53.02|1635 Itelmenes;1642 Itelmenes;1649 Itelmenes
Hyderabad-Sind 68.37 25.39|1635 Império Mog;1642 Império Mog;1649 Império Mog
Bencoolen 102.26 -3.8|1635 Sumatra;1642 Sumatra;1649 Sumatra
Lexington -84.5 38.04|1635 Vale do Ohio;1642 Vale do Ohio;1649 Vale do Ohio
Columbus -83.0 39.96|1635 Vale do Ohio;1642 Vale do Ohio;1649 Vale do Ohio
Alessandria 8.61 44.91|1635 Espanha;1642 Espanha;1649 Espanha
Mântua 10.79 45.16|1635 Ducado de Mân;1642 Ducado de Mân;1649 Ducado de Mân
Mirandola 11.07 44.89|1635 Ducado de Mir;1642 Ducado de Mir;1649 Ducado de Mir
Barcelonnette 6.65 44.39|1635 Ducado de Sab;1642 Ducado de Sab;1649 Ducado de Sab
Fenestrelle 7.05 45.04|1635 Reino da Fran;1642 Reino da Fran;1649 Reino da Fran
Finale 8.34 44.17|1635 Espanha;1642 Espanha;1649 Espanha
Cagliari 9.11 39.22|1635 Espanha;1642 Espanha;1649 Espanha
Palermo 13.36 38.12|1635 Espanha;1642 Espanha;1649 Espanha
Merano 11.16 46.67|1635 Monarquia;1642 Monarquia;1649 Monarquia
Liège 5.57 50.64|1635 Principado-Bispado de Liège;1642 Principado-Bispado de Liège;1649 Principado-Bispado de Liège
Munique 11.58 48.14|1635 Eleitorado da Bav;1642 Eleitorado da Bav;1649 Eleitorado da Bav
Berlim 13.4 52.52|1635 Brandemburgo-Pr;1642 Brandemburgo-Pr;1649 Brandemburgo-Pr
Celle 10.08 52.62|1635 Principado de Lun;1642 Principado de Lun;1649 Principado de Lun
Kiel 10.13 54.32|1635 Ducado de Hol;1642 Ducado de Hol;1649 Ducado de Hol
Quedlinburg 11.15 51.79|1635 Estados men;1642 Estados men;1649 Estados men
Nordhausen 10.79 51.5|1635 Estados men;1642 Estados men;1649 Estados men
Neuchâtel 6.93 47.0|1635 Principado de Neu;1642 Principado de Neu;1649 Principado de Neu
Mahón 4.26 39.88|1635 Espanha;1642 Espanha;1649 Espanha
Trípoli 13.18 32.88|1635 Tripolitânia ot;1642 Tripolitânia ot;1649 Tripolitânia ot
Narva 28.17 59.37|1635 Suécia;1642 Suécia;1649 Suécia
Tallinn 24.75 59.43|1635 Suécia;1642 Suécia;1649 Suécia
São_Petersburgo 30.35 59.93|1635 Suécia;1642 Suécia;1649 Suécia
Vyborg 28.73 60.71|1635 Suécia;1642 Suécia;1649 Suécia
Turku 22.27 60.45|1635 Suécia;1642 Suécia;1649 Suécia
Estocolmo 18.07 59.33|1635 Suécia;1642 Suécia;1649 Suécia
Moscou 37.62 55.75|1635 Czarado;1642 Czarado;1649 Czarado
Jodhpur 73.02 26.29|1635 Império Mog;1642 Império Mog;1649 Império Mog
Kumasi -1.62 6.69|1635 Estados ax;1642 Estados ax;1649 Estados ax
Luang_Prabang 102.14 19.89|1635 Reino de Lan;1642 Reino de Lan;1649 Reino de Lan
Vientiane 102.61 17.96|1635 Reino de Lan;1642 Reino de Lan;1649 Reino de Lan
Georgetown -58.16 6.81|1635 Essequibo;1642 Essequibo;1649 Essequibo
Paramushir 155.8 50.35|1635 Ainus;1642 Ainus;1649 Ainus
Simushir 152.0 47.0|1635 Ainus;1642 Ainus;1649 Ainus
Kunashir 145.9 44.15|1635 Ainus;1642 Ainus;1649 Ainus
Novara 8.62 45.45|1635 Espanha;1642 Espanha;1649 Espanha
Vigevano 8.86 45.32|1635 Espanha;1642 Espanha;1649 Espanha
Sassari 8.56 40.73|1635 Espanha;1642 Espanha;1649 Espanha
Bari 16.87 41.1|1635 Espanha;1642 Espanha;1649 Espanha
Orbetello 11.21 42.46|1635 Espanha;1642 Espanha;1649 Espanha
Helsinque 24.94 60.17|1635 Suécia;1642 Suécia;1649 Suécia
Savonlinna 28.88 61.87|1635 Suécia;1642 Suécia;1649 Suécia
Kythira 23.0 36.2|1635 República de Ven;1642 República de Ven;1649 República de Ven
Ramanathapuram 78.83 9.37|1635 Reino de Mad;1642 Reino de Mad;1649 Reino de Mad
Nassau -77.35 25.06|1635 Bahamas;1642 Bahamas;1649 Bahamas
Farrukhabad 79.58 27.40|1635 Império Mog;1642 Império Mog;1649 Império Mog
Ha_Tien 104.49 10.38|1635 Reino do Cam;1642 Reino do Cam;1649 Reino do Cam
Braunau 13.04 48.26|1635 Eleitorado da Bav;1642 Eleitorado da Bav;1649 Eleitorado da Bav
Champasak 105.87 14.89|1635 Reino de Lan;1642 Reino de Lan;1649 Reino de Lan
Anadyr 177.0 64.8|1635 Chukotka;1642 Chukotka;1649 Chukotka
Barnaul 83.77 53.35|1635 Altai;1642 Altai;1649 Altai
Iqaluit -68.52 63.75|1635 Inuítes;1642 Inuítes;1649 Inuítes
Kuujjuaq -68.4 58.1|1635 Innus;1642 Innus;1649 Innus
Montreal_ -73.6 45.5|1635 Nova França;1642 Nova França;1649 Nova França
Parma 10.33 44.8|1635 Ducado de Parma (Far;1642 Ducado de Parma (Far;1649 Ducado de Parma (Far
Bastia 9.45 42.7|1635 República de Gên;1642 República de Gên;1649 República de Gên
Corte 9.15 42.31|1635 República de Gên;1642 República de Gên;1649 República de Gên
Bergen_op_Zoom 4.29 51.49|1635 República das Sete;1642 República das Sete;1649 República das Sete
Hanau 8.92 50.13|1635 Condado de Han;1642 Condado de Han;1649 Condado de Han
Kazan 49.12 55.79|1635 Czarado;1642 Czarado;1649 Czarado
Tobolsk 68.25 58.2|1635 Czarado;1642 Czarado;1649 Czarado
Kragujevac 20.92 44.02|1635 Império Oto;1642 Império Oto;1649 Império Oto
Craiova 23.8 44.32|1635 Principado da Val;1642 Principado da Val;1649 Principado da Val
Imotski 17.21 43.45|1635 Império Oto;1642 Império Oto;1649 Império Oto
San_Sebastián -1.98 43.32|1635 Reino da Esp/Espanha;1642 Reino da Esp/Espanha;1649 Reino da Esp/Espanha
Nikopol 34.4 47.57|1635 Sich;1642 Sich;1649 Sich
Tbilisi 44.79 41.72|1635 Reinos de Kartli e Kakheti (vassalos da P;1642 Reinos de Kartli e Kakheti (vassalos da P;1649 Reinos de Kartli e Kakheti (vassalos da P
Ganja 46.36 40.68|1635 Pérsia;1642 Pérsia;1649 Pérsia
Kapan 46.41 39.2|1635 Pérsia;1642 Pérsia;1649 Pérsia
Şamaxı 48.64 40.63|1635 Pérsia;1642 Pérsia;1649 Pérsia
Derbent 48.29 42.06|1635 Pérsia;1642 Pérsia;1649 Pérsia
Baku 49.87 40.41|1635 Pérsia;1642 Pérsia;1649 Pérsia
Rasht 49.58 37.28|1635 Pérsia;1642 Pérsia;1649 Pérsia
Tabriz 46.29 38.08|1635 Pérsia;1642 Pérsia;1649 Pérsia
Shiraz 52.54 29.6|1635 Pérsia;1642 Pérsia;1649 Pérsia
Teerã 51.40 35.69|1635 Pérsia;1642 Pérsia;1649 Pérsia
Kerman 57.08 30.28|1635 Pérsia;1642 Pérsia;1649 Pérsia
Gorgan 54.44 36.84|1635 Pérsia;1642 Pérsia;1649 Pérsia
Mashhad 59.6 36.3|1635 Pérsia;1642 Pérsia;1649 Pérsia
Herat 62.2 34.35|1635 Pérsia;1642 Pérsia;1649 Pérsia
Cabul 69.17 34.53|1635 Império Mog;1642 Império Mog;1649 Império Mog
Murshidabad 88.27 24.18|1635 Império Mog;1642 Império Mog;1649 Império Mog
Cuttack 85.88 20.46|1635 Império Mog;1642 Império Mog;1649 Império Mog
Patna 85.14 25.6|1635 Império Mog;1642 Império Mog;1649 Império Mog
Lucknow 80.95 26.85|1635 Império Mog;1642 Império Mog;1649 Império Mog
Benares 82.97 25.32|1635 Império Mog;1642 Império Mog;1649 Império Mog
Bharatpur 77.49 27.22|1635 Império Mog;1642 Império Mog;1649 Império Mog
Surat 72.83 21.2|1635 Império Mog;1642 Império Mog;1649 Império Mog
Bharuch 72.99 21.7|1635 Império Mog;1642 Império Mog;1649 Império Mog
Trivandrum 76.94 8.52|1635 Reino de Ven;1642 Reino de Ven;1649 Reino de Ven
Sambalpur 83.97 21.47|1635 Reino de Sam;1642 Reino de Sam;1649 Reino de Sam
Balangir 83.49 20.72|1635 Reino de Sam;1642 Reino de Sam;1649 Reino de Sam
Bhawanipatna 83.16 19.91|1635 Reino de Kal;1642 Reino de Kal;1649 Reino de Kal
Yining 81.33 43.92|1635 Canato Zun;1642 Canato Zun;1649 Canato Zun
Tashkent 69.25 41.3|1635 Canato Caz;1642 Canato Caz;1649 Canato Caz
Petropavl 69.15 54.0|1635 Canato Caz/Czar;1642 Canato Caz/Czar;1649 Canato Caz/Czar
Aktobe 57.2 50.28|1635 Canato Caz;1642 Canato Caz;1649 Canato Caz
Siak 102.05 0.8|1635 Sultanato de Joh;1642 Sultanato de Joh;1649 Sultanato de Joh
Surabaia 112.7 -7.3|1635 Sultanato de Mat;1642 Sultanato de Mat;1649 Sultanato de Mat
Surakarta 110.83 -7.57|1635 Sultanato de Mat;1642 Sultanato de Mat;1649 Sultanato de Mat
Vĩnh_Long 105.97 10.25|1635 Reino do Cam;1642 Reino do Cam;1649 Reino do Cam
Cần_Thơ 105.78 10.04|1635 Reino do Cam;1642 Reino do Cam;1649 Reino do Cam
Ouidah 2.09 6.4|1635 Reino de Uid;1642 Reino de Uid;1649 Reino de Uid
Allada 2.15 6.66|1635 Reino de All;1642 Reino de All;1649 Reino de All
Nsawam -0.35 5.81|1635 Reino de Akw;1642 Reino de Akw;1649 Reino de Akw
Labé -12.28 11.32|1635 Povos;1642 Povos;1649 Povos
Aden 45.03 12.79|1635 Imamato;1642 Imamato;1649 Imamato
Tiberíades 35.53 32.79|1635 Império Oto;1642 Império Oto;1649 Império Oto
Riad 46.72 24.63|1635 Tribos;1642 Tribos;1649 Tribos
Savannah -81.09 32.08|1635 Nação Creek;1642 Nação Creek;1649 Nação Creek
Natchez -91.4 31.56|1635 Natchez;1642 Natchez;1649 Natchez
Pensacola -87.2 30.42|1635 Fl/Vice-Reino da Nova;1642 Fl/Vice-Reino da Nova;1649 Fl/Vice-Reino da Nova
Bogotá -74.08 4.61|1635 Vice-Reino do Peru;1642 Vice-Reino do Peru;1649 Vice-Reino do Peru
Caracas -66.9 10.48|1635 Províncias da V;1642 Províncias da V;1649 Províncias da V
Assunção -57.6 -25.3|1635 Vice-Reino do Peru;1642 Vice-Reino do Peru;1649 Vice-Reino do Peru
Rosário -60.65 -32.95|1635 Vice-Reino do Peru;1642 Vice-Reino do Peru;1649 Vice-Reino do Peru
Vila_Boa_de_Goiás -50.14 -15.93|1635 Povos;1642 Povos;1649 Povos
Nuuk -51.74 64.18|1635 Groenlândia (in;1642 Groenlândia (in;1649 Groenlândia (in
Rajpipla 73.5 21.87|1635 Império Mog;1642 Império Mog;1649 Império Mog
Brod 18.0 45.1|1635 Império Oto/Monarquia;1642 Império Oto/Monarquia;1649 Império Oto/Monarquia
Orenburg 55.1 51.77|1635 Czarado;1642 Czarado;1649 Czarado
Midnapore 87.32 22.42|1635 Império Mog;1642 Império Mog;1649 Império Mog
Swellendam 20.44 -34.02|1635 Povos coi;1642 Povos coi;1649 Povos coi
Áden 45.0 12.79|1635 Imamato;1642 Imamato;1649 Imamato
Varanasi 83.0 25.32|1635 Império Mog;1642 Império Mog;1649 Império Mog
Emden 7.21 53.37|1635 Principado da Frís;1642 Principado da Frís;1649 Principado da Frís
Frankfurt 8.68 50.11|1635 Cidade Livre;1642 Cidade Livre;1649 Cidade Livre
Breslávia 17.03 51.11|1635 Monarquia;1642 Monarquia;1649 Monarquia
Dresden 13.74 51.05|1635 Eleitorado da Sax;1642 Eleitorado da Sax;1649 Eleitorado da Sax
Bakhchysarai 33.86 44.75|1635 Canato da Crim;1642 Canato da Crim;1649 Canato da Crim
Merv 61.83 37.6|1635 Pérsia/Tribos;1642 Pérsia/Tribos;1649 Pérsia/Tribos
Lahore 74.34 31.55|1635 Império Mog;1642 Império Mog;1649 Império Mog
Multan 71.47 30.2|1635 Império Mog;1642 Império Mog;1649 Império Mog
Bahawalpur 71.68 29.4|1635 Império Mog;1642 Império Mog;1649 Império Mog
Srinagar 74.8 34.08|1635 Império Mog;1642 Império Mog;1649 Império Mog
Delhi 77.21 28.65|1635 Império Mog;1642 Império Mog;1649 Império Mog
Agra 78.02 27.18|1635 Império Mog;1642 Império Mog;1649 Império Mog
Jaipur 75.79 26.91|1635 Reinos rajputes (vas;1642 Reinos rajputes (vas;1649 Reinos rajputes (vas
Udaipur 73.68 24.58|1635 Reinos rajputes (vas;1642 Reinos rajputes (vas;1649 Reinos rajputes (vas
Ahmedabad 72.57 23.02|1635 Império Mog;1642 Império Mog;1649 Império Mog
Ujjain 75.77 23.18|1635 Império Mog/Confederação Mar;1642 Império Mog/Confederação Mar;1649 Império Mog/Confederação Mar
Thane 72.97 19.2|1635 Província do N;1642 Província do N;1649 Província do N
Bassein 72.83 19.37|1635 Província do N;1642 Província do N;1649 Província do N
Nagpur 79.09 21.15|1635 Reino de Deo;1642 Reino de Deo;1649 Reino de Deo
Madurai 78.12 9.92|1635 Reino de Mad;1642 Reino de Mad;1649 Reino de Mad
Kottayam 76.52 9.59|1635 Principados do c;1642 Principados do c;1649 Principados do c
Tiruchirappalli 78.7 10.8|1635 Reino de Mad;1642 Reino de Mad;1649 Reino de Mad
Bareilly 79.42 28.36|1635 Império Mog;1642 Império Mog;1649 Império Mog
Karikal 79.83 10.92|1635 Reino de Than;1642 Reino de Than;1649 Reino de Than
Katmandu 85.32 27.71|1635 Reinos Malla;1642 Reinos Malla;1649 Reinos Malla
Kirkuk 44.39 35.47|1635 Império Oto;1642 Império Oto;1649 Império Oto
Ras_al-Khaimah 55.96 25.78|1635 Xeicados;1642 Xeicados;1649 Xeicados
Kuwait 47.98 29.37|1635 Emirado de Bani;1642 Emirado de Bani;1649 Emirado de Bani
Acre 35.08 32.93|1635 Império Oto;1642 Império Oto;1649 Império Oto
Haifa 34.99 32.82|1635 Império Oto;1642 Império Oto;1649 Império Oto
Cairo 31.24 30.04|1635 Egito/Império Oto;1642 Egito/Império Oto;1649 Egito/Império Oto
Girga 31.89 26.34|1635 Egito/Império Oto;1642 Egito/Império Oto;1649 Egito/Império Oto
Khiva 60.36 41.38|1635 Canato de Khiva;1642 Canato de Khiva;1649 Canato de Khiva
Bucara 64.42 39.77|1635 Canato de Buk;1642 Canato de Buk;1649 Canato de Buk
Kyzylorda 65.5 44.85|1635 Baixo Syr;1642 Baixo Syr;1649 Baixo Syr
Urumqi 87.6 43.8|1635 Canato Zun;1642 Canato Zun;1649 Canato Zun
Ava 95.98 21.86|1635 Reino de Toun;1642 Reino de Toun;1649 Reino de Toun
Pegu 96.48 17.34|1635 Reino de Toun;1642 Reino de Toun;1649 Reino de Toun
Yangon 96.15 16.8|1635 Reino de Toun;1642 Reino de Toun;1649 Reino de Toun
Prome 95.22 18.82|1635 Reino de Toun;1642 Reino de Toun;1649 Reino de Toun
Kuala_Selangor 101.28 3.33|1635 Sultanato de Joh;1642 Sultanato de Joh;1649 Sultanato de Joh
Yogyakarta 110.36 -7.8|1635 Sultanato de Mat;1642 Sultanato de Mat;1649 Sultanato de Mat
Serang 106.15 -6.15|1635 Sultanato de Ban;1642 Sultanato de Ban;1649 Sultanato de Ban
Hue 107.59 16.46|1635 Cochinchina;1642 Cochinchina;1649 Cochinchina
Kyebi -0.55 6.17|1635 Estados ak;1642 Estados ak;1649 Estados ak
Rio_Grande -52.1 -32.03|1635 Povos/Charrua/Minuano;1642 Povos/Charrua/Minuano;1649 Povos/Charrua/Minuano
Santo_Ângelo -54.26 -28.3|1635 Vice-Reino do Peru/Missões;1642 Vice-Reino do Peru/Missões;1649 Vice-Reino do Peru/Missões
Roatán -86.53 16.33|1635 Capitania-Geral da Gua;1642 Capitania-Geral da Gua;1649 Capitania-Geral da Gua
Nioro -9.59 15.23|1635 Povos/Tribos;1642 Povos/Tribos;1649 Povos/Tribos
Porto_Alegre -51.23 -30.03|1635 Povos;1642 Povos;1649 Povos
Rampur 79.03 28.81|1635 Império Mog;1642 Império Mog;1649 Império Mog
Baikonur 63.38 45.98|1635 Baixo Syr;1642 Baixo Syr;1649 Baixo Syr
Rivera -55.55 -30.9|1635 Vice-Reino do Peru/Povos;1642 Vice-Reino do Peru/Povos;1649 Vice-Reino do Peru/Povos
Masoller -55.19 -31.16|1635 Vice-Reino do Peru;1642 Vice-Reino do Peru;1649 Vice-Reino do Peru
Encarnação -55.87 -27.3|1635 Vice-Reino do Peru;1642 Vice-Reino do Peru;1649 Vice-Reino do Peru
Patiala 76.39 30.34|1635 Império Mog;1642 Império Mog;1649 Império Mog
Mysore 76.64 12.3|1635 Reino de Mys;1642 Reino de Mys;1649 Reino de Mys
Bednur 75.03 13.82|1635 Reino de Kel;1642 Reino de Kel;1649 Reino de Kel
Hetauda 85.03 27.43|1635 Reino de Makw;1642 Reino de Makw;1649 Reino de Makw
Gorkha 84.63 28.0|1635 Reino de Gor;1642 Reino de Gor;1649 Reino de Gor
Mrauk-U 93.2 20.59|1635 Reino de Mrauk;1642 Reino de Mrauk;1649 Reino de Mrauk
Mergui 98.6 12.44|1635 Reino de Ayu;1642 Reino de Ayu;1649 Reino de Ayu
Ayutthaya 100.57 14.35|1635 Reino de Ayu;1642 Reino de Ayu;1649 Reino de Ayu
Montreal -73.57 45.5|1635 Nova França;1642 Nova França;1649 Nova França
Saint_John -66.06 45.27|1635 Acádia;1642 Acádia;1649 Acádia
Syracuse -76.15 43.05|1635 Confederação Haud;1642 Confederação Haud;1649 Confederação Haud
Echota -84.2 35.5|1635 Nação Cher;1642 Nação Cher;1649 Nação Cher
St_Augustine -81.31 29.89|1635 Flórida (Esp;1642 Flórida (Esp;1649 Flórida (Esp
Victoria_SC 55.45 -4.62|1635 */-;1642 */-;1649 */-
Port_Stanley -59.79 -51.52|1635 */-/Ilhas Mal;1642 */-/Ilhas Mal;1649 */-/Ilhas Mal
Paris 2.35 48.86|1635 Reino da França;1642 Reino da França;1649 Reino da França
Mulhouse 7.34 47.75|1635 República de Mulhouse;1642 República de Mulhouse;1649 República de Mulhouse
Veneza 12.33 45.44|1635 República de Ven;1642 República de Ven;1649 República de Ven
Florença 11.25 43.77|1635 Grão-Ducado da Toscana;1642 Grão-Ducado da Toscana;1649 Grão-Ducado da Toscana
Lucca 10.5 43.84|1635 República de Luc;1642 República de Luc;1649 República de Luc
Roma 12.48 41.89|1635 Estados Papais;1642 Estados Papais;1649 Estados Papais
La_Valletta 14.51 35.9|1635 Malta;1642 Malta;1649 Malta
Berna 7.45 46.95|1635 Antiga Conf;1642 Antiga Conf;1649 Antiga Conf
Genebra 6.14 46.2|1635 República de Gen;1642 República de Gen;1649 República de Gen
Salzburgo 13.04 47.8|1635 Principado-Arce;1642 Principado-Arce;1649 Principado-Arce
Münster 7.63 51.96|1635 Principado-Bispado de Mün;1642 Principado-Bispado de Mün;1649 Principado-Bispado de Mün
Düsseldorf 6.78 51.22|1635 Ducado de Berg;1642 Ducado de Berg;1649 Ducado de Berg
Jülich 6.36 50.92|1635 Ducado de Jül;1642 Ducado de Jül;1649 Ducado de Jül
Rastatt 8.2 48.86|1635 Margraviato de Baden-Baden;1642 Margraviato de Baden-Baden;1649 Margraviato de Baden-Baden
Stuttgart 9.18 48.78|1635 Ducado de Würt;1642 Ducado de Würt;1649 Ducado de Würt
Bayreuth 11.58 49.94|1635 Margraviato de Brandemburgo-B;1642 Margraviato de Brandemburgo-B;1649 Margraviato de Brandemburgo-B
Nuremberg 11.08 49.45|1635 Cidade Livre Imperial de Nur;1642 Cidade Livre Imperial de Nur;1649 Cidade Livre Imperial de Nur
Hamburgo 10.0 53.55|1635 Cidade Livre;1642 Cidade Livre;1649 Cidade Livre
Schwerin 11.41 53.63|1635 Ducado de Meck;1642 Ducado de Meck;1649 Ducado de Meck
Copenhague 12.57 55.68|1635 Dinamarca-Nor;1642 Dinamarca-Nor;1649 Dinamarca-Nor
Douglas -4.48 54.15|1635 Senhorio de Man;1642 Senhorio de Man;1649 Senhorio de Man
Cetinje 18.92 42.39|1635 Príncipe-Bispado de Mon;1642 Príncipe-Bispado de Mon;1649 Príncipe-Bispado de Mon
Kherson 32.61 46.64|1635 Canato da Cri/Sich/Império Oto;1642 Canato da Cri/Sich/Império Oto;1649 Canato da Cri/Sich/Império Oto
Istambul 28.98 41.01|1635 Império Oto;1642 Império Oto;1649 Império Oto
Melitopol 35.37 46.85|1635 Canato da Cri;1642 Canato da Cri;1649 Canato da Cri
Elista 44.27 46.31|1635 Canato Cal;1642 Canato Cal;1649 Canato Cal
Kutaisi 42.7 42.25|1635 Reino de Ime;1642 Reino de Ime;1649 Reino de Ime
Damasco 36.29 33.51|1635 Império Oto;1642 Império Oto;1649 Império Oto
Jerusalém 35.23 31.78|1635 Império Oto;1642 Império Oto;1649 Império Oto
Meca 39.82 21.42|1635 Xerifado de Meca;1642 Xerifado de Meca;1649 Xerifado de Meca
Saná 44.21 15.35|1635 Imamato;1642 Imamato;1649 Imamato
Leh 77.58 34.16|1635 Reino de Lad;1642 Reino de Lad;1649 Reino de Lad
Bhuj 69.67 23.25|1635 Reino de Kut;1642 Reino de Kut;1649 Reino de Kut
Ranchi 85.33 23.36|1635 Chefias;1642 Chefias;1649 Chefias
Jabalpur 79.95 23.17|1635 Reino de Gar;1642 Reino de Gar;1649 Reino de Gar
Jagdalpur 82.02 19.08|1635 Reino de Bas;1642 Reino de Bas;1649 Reino de Bas
Chitradurga 76.4 14.23|1635 Chitra;1642 Chitra;1649 Chitra
Savanur 75.33 14.97|1635 Nababado de Sav;1642 Nababado de Sav;1649 Nababado de Sav
Jumla 82.18 29.27|1635 Reinos Bai;1642 Reinos Bai;1649 Reinos Bai
Almora 79.66 29.6|1635 Reino de Kum;1642 Reino de Kum;1649 Reino de Kum
Imphal 93.94 24.81|1635 Reino de Man;1642 Reino de Man;1649 Reino de Man
Bangcoc 100.5 13.75|1635 Reino de Ayu;1642 Reino de Ayu;1649 Reino de Ayu
Patani 101.27 6.87|1635 Reino de Ayu/Sultanato de Pat;1642 Reino de Ayu/Sultanato de Pat;1649 Reino de Ayu/Sultanato de Pat
Phnom_Penh 104.92 11.56|1635 Reino do Cam;1642 Reino do Cam;1649 Reino do Cam
Penang 100.33 5.41|1635 Kedah;1642 Kedah;1649 Kedah
Banyuwangi 114.37 -8.22|1635 Reino de Bla;1642 Reino de Bla;1649 Reino de Bla
Ambon 128.18 -3.7|1635 Índias Orientais Hol;1642 Índias Orientais Hol;1649 Índias Orientais Hol
Cebu 123.89 10.3|1635 Filipinas;1642 Filipinas;1649 Filipinas
Jolo 121.0 6.05|1635 Sultanato de Sulu;1642 Sultanato de Sulu;1649 Sultanato de Sulu
Macau 113.55 22.2|1635 Macau;1642 Macau;1649 Macau
Tóquio 139.69 35.69|1635 Japão;1642 Japão;1649 Japão
Naha 127.68 26.21|1635 Reino de Ry/Reino das Ry/Ryukyu;1642 Reino de Ry/Reino das Ry/Ryukyu;1649 Reino de Ry/Reino das Ry/Ryukyu
Seul 126.98 37.57|1635 Reino de Jos;1642 Reino de Jos;1649 Reino de Jos
Argel 3.06 36.75|1635 Regência;1642 Regência;1649 Regência
El_Jadida -8.5 33.25|1635 Mazagão;1642 Mazagão;1649 Mazagão
Túnis 10.17 36.8|1635 Beilhique;1642 Beilhique;1649 Beilhique
Murzuq 13.92 25.92|1635 Fezzan;1642 Fezzan;1649 Fezzan
Sennar 33.57 13.55|1635 Sultanato Funje;1642 Sultanato Funje;1649 Sultanato Funje
El_Obeid 30.22 13.18|1635 Sultanato Fun;1642 Sultanato Fun;1649 Sultanato Fun
El_Fasher 25.35 13.63|1635 Sultanato de Dar;1642 Sultanato de Dar;1649 Sultanato de Dar
Gondar 37.46 12.6|1635 Abissínia;1642 Abissínia;1649 Abissínia
Kilwa 39.51 -8.96|1635 Sultanato de Kil;1642 Sultanato de Kil;1649 Sultanato de Kil
Quelimane 36.89 -17.88|1635 Moçambique/África Oriental Port;1642 Moçambique/África Oriental Port;1649 Moçambique/África Oriental Port
Abomei 1.99 7.19|1635 Reino do Dao;1642 Reino do Dao;1649 Reino do Dao
Oió 3.93 7.85|1635 Império de Oió;1642 Império de Oió;1649 Império de Oió
Kano 8.52 12.0|1635 Estados hau;1642 Estados hau;1649 Estados hau
Graaff-Reinet 24.53 -32.25|1635 Povos/Khoi/San;1642 Povos/Khoi/San;1649 Povos/Khoi/San
Antananarivo 47.52 -18.91|1635 Reino/Reinos de Ime;1642 Reino/Reinos de Ime;1649 Reino/Reinos de Ime
Chattanooga -85.31 35.05|1635 Reserva/Nação Che;1642 Reserva/Nação Che;1649 Reserva/Nação Che
Montgomery -86.3 32.38|1635 Reserva/Nação Creek;1642 Reserva/Nação Creek;1649 Reserva/Nação Creek
San_Francisco -122.42 37.77|1635 */-;1642 */-;1649 */-
San_Diego -117.16 32.72|1635 */-;1642 */-;1649 */-
Guatemala -90.51 14.63|1635 Capitania-Geral da Gua;1642 Capitania-Geral da Gua;1649 Capitania-Geral da Gua
Kingston -76.79 17.97|1635 Jamaica/Índias Ocid;1642 Jamaica/Índias Ocid;1649 Jamaica/Índias Ocid
Santo_Domingo -69.9 18.48|1635 Santo Domingo (E;1642 Santo Domingo (E;1649 Santo Domingo (E
Pointe-à-Pitre -61.53 16.24|1635 Guadalupe;1642 Guadalupe;1649 Guadalupe
Basseterre-KN -62.72 17.3|1635 São Crist;1642 São Crist;1649 São Crist
Port_of_Spain -61.51 10.65|1635 Trinidad (E;1642 Trinidad (E;1649 Trinidad (E
Cusco -71.98 -13.52|1635 Vice-Reino do Peru;1642 Vice-Reino do Peru;1649 Vice-Reino do Peru
La_Paz -68.15 -16.5|1635 Vice-Reino do Peru;1642 Vice-Reino do Peru;1649 Vice-Reino do Peru
Potosí -65.75 -19.58|1635 Vice-Reino do Peru;1642 Vice-Reino do Peru;1649 Vice-Reino do Peru
Mendoza -68.84 -32.89|1635 Capitania-Geral do Ch;1642 Capitania-Geral do Ch;1649 Capitania-Geral do Ch
Temuco -72.6 -38.74|1635 Wallmapu;1642 Wallmapu;1649 Wallmapu
Buenos_Aires -58.38 -34.6|1635 Vice-Reino do Peru/Governorado do Rio;1642 Vice-Reino do Peru/Governorado do Rio;1649 Vice-Reino do Peru/Governorado do Rio
Rio_de_Janeiro -43.2 -22.9|1635 Estado do Bra;1642 Estado do Bra;1649 Estado do Bra
Sydney 151.21 -33.87|1635 Povos;1642 Povos;1649 Povos
Alice_Springs 133.88 -23.7|1635 Arrernte;1642 Arrernte;1649 Arrernte
Auckland 174.76 -36.85|1635 Nova Zel;1642 Nova Zel;1649 Nova Zel
Honolulu -157.86 21.31|1635 Reino/Reinos/Ilhas Hav;1642 Reino/Reinos/Ilhas Hav;1649 Reino/Reinos/Ilhas Hav
Papeete -149.57 -17.54|1635 Taiti/Reino/Povos;1642 Taiti/Reino/Povos;1649 Taiti/Reino/Povos'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in re.split(r';(?! )',r):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q in('-','*None') if x in('*','-') else q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
