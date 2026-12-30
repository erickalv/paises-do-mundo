"""Prova do bloco 1700-1714: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades42.py [b42-formas.json]"""
import json,re,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b42-formas.json')); S=[s for s in S if s['y0']<=1885]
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
T='''Milão 9.19 45.46|1700 Espanha;1705 Espanha;1706 Monarquia;1714 Monarquia
Pavia 9.16 45.19|1705 Espanha;1706 Monarquia
Alessandria 8.61 44.91|1700 Espanha;1705 Espanha;1706 Monarquia;1707 Ducado de Sab;1713 Reino da Sic
Casale 8.45 45.13|1700 Ducado de Mân;1705 Ducado de Mân;1708 Ducado de Sab;1713 Reino da Sic
Mântua 10.79 45.16|1700 Ducado de Mân;1706 Ducado de Mân;1707 Monarquia;1714 Monarquia
Mirandola 11.07 44.89|1700 Ducado de Mir;1710 Ducado de Mir;1711 Ducado de Mód
Módena 10.93 44.65|1701 Ducado de Mód;1702 Módena (oc;1705 Módena (oc;1706 Ducado de Mód;1714 Ducado de Mód
Turim 7.69 45.07|1700 Ducado de Sab;1706 Ducado de Sab;1712 Ducado de Sab;1713 Reino da Sic
Ivrea 7.87 45.47|1703 Ducado de Sab;1704 Piemonte (oc;1705 Piemonte (oc;1707 Ducado de Sab
Chambéry 5.92 45.57|1702 Ducado de Sab;1703 Ducado de Saboia (oc;1712 Ducado de Saboia (oc;1713 Reino da Sic
Nice 7.26 43.7|1704 Ducado de Sab;1706 Condado de Nice;1712 Condado de Nice;1713 Reino da Sic
Barcelonnette 6.65 44.39|1700 Ducado de Sab;1713 Reino da Fran
Fenestrelle 7.05 45.04|1700 Reino da Fran;1713 Reino da Sic
Finale 8.34 44.17|1700 Espanha;1706 Espanha;1707 Monarquia;1712 Monarquia;1713 República de Gên
Cagliari 9.11 39.22|1700 Espanha;1707 Espanha;1708 Monarquia;1714 Monarquia
Nápoles 14.27 40.85|1700 Espanha;1706 Espanha;1707 Monarquia;1714 Monarquia
Palermo 13.36 38.12|1700 Espanha;1712 Espanha;1713 Reino da Sic;1714 Reino da Sic
Porto_Longone 10.4 42.77|1700 Espanha;1714 Espanha;1715 Espanha;1734 Espanha;1735 Estado dos Pres
Merano 11.16 46.67|1700 Monarquia;1705 Monarquia;1714 Monarquia
Orange 4.81 44.14|1700 Principado de Orange;1701 Principado de Orange;1703 Reino da Fran;1714 Reino da Fran
Landau 8.12 49.2|1700 Reino da Fran;1702 Landau (oc;1703 Reino da Fran;1704 Landau (oc;1712 Landau (oc;1713 Reino da Fran;1720 Reino da Fran;1780 Reino da Fran
Breisach 7.6 48.03|1702 Monarquia;1703 Alto Reno (oc;1713 Alto Reno (oc;1714 Monarquia
Freiburg 7.85 48.0|1712 Monarquia;1713 Alto Reno (oc;1714 Monarquia
Kehl 7.82 48.57|1703 Alto Reno (oc;1713 Alto Reno (oc
Bruxelas 4.35 50.85|1700 Países Baixos Espanhóis (Fil;1705 Países Baixos Espanhóis (Fil;1706 Países Baixos Espanhóis (con;1712 Países Baixos Espanhóis (con;1713 Países Baixos do Sul
Antuérpia 4.4 51.22|1705 Países Baixos Espanhóis (Fil;1706 Países Baixos Espanhóis (con;1714 Países Baixos do Sul
Namur 4.87 50.47|1700 Países Baixos Espanhóis (Fil;1711 Países Baixos Espanhóis (Fil;1712 Luxemburgo e Namur;1714 Luxemburgo e Namur
Luxemburgo 6.13 49.61|1700 Países Baixos Espanhóis (Fil;1711 Países Baixos Espanhóis (Fil;1712 Luxemburgo e Namur;1714 Luxemburgo e Namur
Mons 3.95 50.45|1700 Países Baixos Espanhóis (Fil;1708 Países Baixos Espanhóis (Fil;1709 Países Baixos Espanhóis (con;1713 Países Baixos do Sul
Lille 3.06 50.63|1700 Reino da Fran;1707 Reino da Fran;1708 Flandres francesa;1712 Flandres francesa;1713 Reino da Fran
Tournai 3.39 50.61|1700 Reino da Fran;1708 Reino da Fran;1709 Países Baixos Espanhóis (con/Flandres;1713 Países Baixos do Sul
Ypres 2.89 50.85|1700 Reino da Fran;1712 Reino da Fran;1713 Países Baixos do Sul;1714 Países Baixos do Sul
Dunquerque 2.38 51.03|1700 Reino da Fran;1711 Reino da Fran;1714 Reino da Fran
Limburgo_vila 5.94 50.61|1702 Países Baixos Espanhóis (Fil;1703 Países Baixos Espanhóis (oc;1706 Países Baixos Espanhóis (con;1714 Países Baixos do Sul
Roermond 5.99 51.19|1701 Países Baixos Espanhóis (Fil;1702 Países Baixos Espanhóis (oc;1712 Países Baixos Espanhóis (con;1714 Países Baixos do Sul;1720 Monarquia;1780 Monarquia
Venlo 6.17 51.37|1701 Países Baixos Espanhóis (Fil;1702 República das Sete;1714 República das Sete;1720 República das Sete;1780 República das Sete
Geldern 6.32 51.52|1702 Países Baixos Espanhóis (Fil;1703 Reino da Prús;1714 Reino da Prús
Liège 5.57 50.64|1700 Principado-Bispado de Liège;1702 Principado-Bispado de Liège (oc;1714 Principado-Bispado de Liège (oc
Bonn 7.1 50.73|1702 Eleitorado de Col;1703 Eleitorado de Colônia (oc;1714 Eleitorado de Colônia (oc
Munique 11.58 48.14|1700 Eleitorado da Bav;1703 Eleitorado da Bav;1704 Baviera (oc;1713 Baviera (oc;1714 Baviera (oc
Amberg 11.86 49.45|1704 Baviera (oc;1707 Baviera (oc;1708 Alto Palatinado;1713 Alto Palatinado
Ulm_cidade 9.99 48.4|1701 Cidade Livre Imperial de Ulm;1702 Ulm (oc;1703 Ulm (oc;1704 Cidade Livre Imperial de Ulm
Berlim 13.4 52.52|1700 Brandemburgo-Pr;1701 Reino da Prús;1714 Reino da Prús
Königsberg 20.51 54.71|1700 Brandemburgo-Pr;1701 Reino da Prús;1714 Reino da Prús
Lingen_vila 7.32 52.52|1701 Condado de Lin;1702 Reino da Prús
Moers_vila 6.63 51.45|1701 Condado de Moe;1702 Reino da Prús
Celle 10.08 52.62|1700 Principado de Lun;1704 Principado de Lun;1705 Eleitorado de Han
Hanôver 9.73 52.37|1700 Eleitorado de Han;1714 Eleitorado de Han
Bremen_Stade 9.47 53.6|1700 Bremen-Verden (Su;1711 Bremen-Verden (Su;1712 Bremen-Verden (oc;1714 Bremen-Verden (oc
Verden 9.23 52.92|1711 Bremen-Verden (Su;1712 Verden (oc;1714 Verden (oc
Leipzig 12.37 51.34|1700 Eleitorado da Sax;1705 Eleitorado da Sax;1706 Eleitorado da Saxônia (oc;1707 Eleitorado da Sax
Güstrow 12.17 53.79|1700 Mecklemburgo-Güs;1701 Ducado de Meck;1714 Ducado de Meck
Szczecin 14.55 53.43|1700 Pomerânia Su;1712 Pomerânia Su;1713 Pomerânia (oc;1714 Pomerânia (oc
Stralsund 13.08 54.31|1700 Pomerânia Su;1714 Pomerânia Su
Wismar 11.46 53.89|1700 Wismar (Su;1714 Wismar (Su
Kiel 10.13 54.32|1700 Ducado de Hol;1712 Ducado de Hol;1713 Holstein-Gott;1714 Holstein-Gott
Quedlinburg 11.15 51.79|1700 Estados men;1714 Estados men;1720 Estados men;1780 Estados men
Nordhausen 10.79 51.5|1700 Estados men;1720 Estados men;1780 Estados men
Neuchâtel 6.93 47.0|1700 Principado de Neu;1706 Principado de Neu;1707 Principado de Neuchâtel (Pr;1714 Principado de Neuchâtel (Pr
Londres -0.12 51.5|1700 Reino da Ing;1706 Reino da Ing;1707 Reino da Grã;1714 Reino da Grã
Edimburgo -3.2 55.94|1700 Reino da Esc;1706 Reino da Esc;1707 Reino da Grã;1714 Reino da Grã
Dublin -6.27 53.34|1700 Reino da Irl;1714 Reino da Irl
Madri -3.7 40.42|1700 Espanha;1706 Espanha;1710 Espanha;1714 Espanha
Barcelona 2.17 41.39|1700 Espanha;1704 Espanha;1705 Espanha aus;1712 Espanha aus;1713 Catalunha;1714 Espanha
Valência -0.38 39.47|1704 Espanha;1705 Espanha aus;1706 Espanha aus;1707 Espanha;1714 Espanha
Saragoça -0.88 41.65|1705 Espanha;1706 Espanha aus;1707 Espanha;1714 Espanha
Tarragona 1.25 41.12|1705 Espanha aus;1712 Espanha aus;1713 Espanha
Palma 2.66 39.57|1705 Espanha;1706 Espanha aus;1712 Espanha aus;1713 Reino de Mai;1714 Reino de Mai
Mahón 4.26 39.88|1700 Espanha;1707 Espanha;1708 Minorca (oc;1712 Minorca (oc;1713 Minorca (br
Ciudad_Rodrigo -6.53 40.6|1705 Espanha;1706 Ciudad Rod;1707 Espanha
Lisboa -9.14 38.72|1700 Reino de Port;1714 Reino de Port
Olivença -7.1 38.68|1700 Reino de Port;1714 Reino de Port
Orã -0.63 35.69|1700 Orã;1707 Orã;1708 Regência de Arg;1714 Regência de Arg
Trípoli 13.18 32.88|1700 Tripolitânia ot;1710 Tripolitânia ot
Narva 28.17 59.37|1700 Suécia;1703 Suécia;1704 Estônia e Liv;1714 Estônia e Liv
Tartu 26.72 58.37|1703 Suécia;1704 Estônia e Liv;1714 Estônia e Liv
Riga 24.1 56.95|1700 Suécia;1709 Suécia;1710 Estônia e Liv;1714 Estônia e Liv
Tallinn 24.75 59.43|1700 Suécia;1709 Suécia;1710 Estônia e Liv
São_Petersburgo 30.35 59.93|1700 Suécia;1702 Suécia;1703 Íngria (oc;1714 Íngria (oc
Shlisselburg 31.03 59.95|1701 Suécia;1702 Íngria (oc;1714 Íngria (oc
Jelgava 23.72 56.65|1700 Ducado da Cur;1701 Ducado da Curlândia (oc;1705 Ducado da Curlândia (ocupação ru;1706 Ducado da Curlândia (ocupação su;1709 Ducado da Curlândia (ocupação ru;1710 Ducado da Cur
Vyborg 28.73 60.71|1700 Suécia;1709 Suécia;1710 Finlândia (oc;1714 Finlândia (oc
Turku 22.27 60.45|1700 Suécia;1712 Suécia;1713 Finlândia (oc;1714 Finlândia (oc
Helsingborg 12.7 56.05|1708 Suécia;1709 Escânia (oc;1710 Suécia
Estocolmo 18.07 59.33|1700 Suécia;1714 Suécia
Varsóvia 21.01 52.23|1700 República das Duas;1714 República das Duas
Kiev 30.52 50.45|1700 Czarado;1709 Czarado;1714 Czarado
Baturyn 32.88 51.34|1700 Hetmanato;1714 Hetmanato
Bila_Tserkva 30.12 49.8|1700 República das Duas;1702 Cossacos;1703 Cossacos;1704 Hetmanato;1714 República das Duas/Hetmanato
Azov_vila 39.42 47.11|1700 Czarado;1711 Czarado;1712 Azov;1714 Azov
Astracã 48.04 46.35|1704 Czarado;1705 Astracã (rev;1706 Czarado
Moscou 37.62 55.75|1700 Czarado;1714 Czarado
Buda 19.04 47.5|1700 Monarquia;1703 Monarquia;1710 Monarquia;1714 Monarquia
Košice 21.26 48.72|1702 Monarquia;1704 Hungria (conf;1710 Hungria (conf;1711 Monarquia
Munkács 22.72 48.44|1703 Hungria (conf;1710 Hungria (conf;1711 Monarquia
Debrecen 21.63 47.53|1704 Hungria (conf;1708 Hungria (conf;1711 Monarquia
Nafplio 22.8 37.57|1700 Moreia/República de Ven;1714 Moreia/República de Ven
Belgrado 20.46 44.82|1700 Império Oto;1714 Império Oto
Baçorá 47.82 30.5|1700 Baçorá (oc;1701 Império Oto;1714 Império Oto
Kandahar 65.7 31.61|1700 Pérsia;1708 Pérsia;1709 Kandahar (din;1714 Kandahar (din
Jodhpur 73.02 26.29|1700 Império Mog;1706 Império Mog;1707 Reinos raj/Marwar/Reino de Mar
Kumasi -1.62 6.69|1700 Estados ax;1701 Império Ax/Reino Ax/Confederação Ax;1714 Império Ax/Reino Ax/Confederação Ax
Luang_Prabang 102.14 19.89|1700 Reino de Lan;1706 Reino de Lan;1707 Reino de Lua;1714 Reino de Lua
Vientiane 102.61 17.96|1700 Reino de Lan;1706 Reino de Lan;1707 Reino de Vie;1714 Reino de Vie
Pasuruan 112.91 -7.64|1700 Domínio de Sur;1706 Domínio de Sur;1708 Sultanato de Mat;1714 Sultanato de Mat
Port_Royal -65.51 44.74|1700 Acádia (Fr;1709 Acádia (Fr;1710 Acádia (oc;1712 Acádia (oc
Louisbourg -60.0 45.92|1700 Acádia (Fr;1712 Acádia (Fr;1714 Île-Royale
Placentia -53.96 47.25|1700 Plaisance;1713 Plaisance;1714 Terra Nova
York_Factory -92.3 57.0|1700 Fort Bour;1713 Fort Bour;1714 Terra de Rup
Boston -71.08 42.35|1700 Colônias ing;1706 Colônias ing;1707 Treze Col/Colônias bri
Nova_York -73.97 40.75|1700 Colônias ing;1714 Treze Col/Colônias bri
Quebec -71.25 46.82|1700 Nova Fran;1714 Nova Fran
Sacramento -57.84 -34.47|1700 Colônia do Sac;1704 Colônia do Sac;1705 Vice-Reino;1714 Vice-Reino
Georgetown -58.16 6.81|1700 Essequibo;1714 Essequibo;1730 Essequibo;1744 Essequibo;1746 Demerara
Paramushir 155.8 50.35|1700 Ainus;1711 Czarado;1715 Czarado;1730 Império Rus;1780 Império Rus
Simushir 152.0 47.0|1700 Ainus;1715 Ainus;1760 Ainus;1775 Império Rus
Kunashir 145.9 44.15|1700 Ainus;1715 Ainus;1760 Ainus
Novara 8.62 45.45|1700 Espanha;1705 Espanha;1706 Monarquia;1714 Monarquia
Vigevano 8.86 45.32|1700 Espanha;1705 Espanha;1706 Monarquia;1714 Monarquia
Mortara 8.74 45.25|1700 Espanha;1705 Espanha;1706 Monarquia;1707 Ducado de Sab;1713 Reino da Sic
Sassari 8.56 40.73|1700 Espanha;1707 Espanha;1708 Monarquia;1714 Monarquia
Messina 15.55 38.19|1700 Espanha;1712 Espanha;1713 Reino da Sic
Bari 16.87 41.1|1700 Espanha;1706 Espanha;1707 Monarquia
Orbetello 11.21 42.46|1700 Espanha;1707 Espanha;1708 Monarquia;1714 Monarquia
Gante 3.72 51.05|1700 Países Baixos Espanhóis (Fil;1705 Países Baixos Espanhóis (Fil;1706 Países Baixos Espanhóis (con;1713 Países Baixos do Sul
Helsinque 24.94 60.17|1700 Suécia;1712 Suécia;1713 Finlândia (oc;1714 Finlândia (oc
Savonlinna 28.88 61.87|1700 Suécia;1712 Suécia;1714 Finlândia (oc
Lêucade 20.7 38.83|1700 República de Ven;1714 República de Ven
Kythira 23.0 36.2|1700 República de Ven;1714 República de Ven
Perth -3.43 56.4|1700 Reino da Esc;1706 Reino da Esc;1707 Reino da Grã;1714 Reino da Grã
Inverness -4.22 57.48|1700 Reino da Esc;1706 Reino da Esc;1707 Reino da Grã;1714 Reino da Grã
Pune 73.86 18.52|1700 Decão oc;1706 Decão oc;1707 Confederação Mar;1714 Confederação Mar
Ramanathapuram 78.83 9.37|1700 Reino de Mad;1702 Reino de Ram;1714 Reino de Ram
Malang 112.63 -7.98|1700 Domínio de Sur;1708 Sultanato de Mat;1714 Sultanato de Mat
Nassau -77.35 25.06|1700 Bahamas;1707 Bahamas (sem;1714 Bahamas (sem
Gurramkonda 78.58 13.78|1700 Império Mog;1707 Império Mog;1714 Nababado de Cud
Kadapa 78.82 14.47|1700 Império Mog;1707 Império Mog;1714 Nababado de Cud
Arcot 79.33 12.9|1700 Império Mog;1709 Império Mog;1710 Nababado do Carn;1714 Nababado do Carn
Gingee 79.4 12.25|1700 Império Mog;1714 Nababado do Carn
Farrukhabad 79.58 27.40|1700 Império Mog;1712 Império Mog;1714 Nababado de Far
Halifax -63.57 44.65|1700 Acádia (Fr;1709 Acádia (Fr;1710 Acádia (oc;1713 Nova Esc;1714 Nova Esc
Ha_Tien 104.49 10.38|1700 Reino do Cam;1707 Reino do Cam;1708 Principado de Hà;1714 Principado de Hà
Charlottetown -63.13 46.24|1700 Acádia (Fr;1712 Acádia (Fr;1713 Ilha de São João (Fr;1714 Ilha de São João (Fr
Braunau 13.04 48.26|1700 Eleitorado da Bav;1703 Eleitorado da Bav;1704 Baviera (oc;1714 Baviera (oc
Spišská 20.44 49.0|1700 República das Duas/Monarquia de Hab;1707 República das Duas/Hungria (conf;1714 República das Duas/Monarquia de Hab
Champasak 105.87 14.89|1700 Reino de Lan;1706 Reino de Lan;1707 Reino de Vie;1712 Reino de Vie;1713 Reino de Cham;1714 Reino de Cham
Anadyr 177.0 64.8|1700 Chukotka;1714 Chukotka;1720 Chukotka;1777 Chukotka;1779 Império Rus
Nizhnekolymsk 160.9 68.5|1700 Czarado;1714 Czarado;1760 Império Rus
Barnaul 83.77 53.35|1700 Altai;1716 Altai;1720 Czarado;1760 Império Rus
Fort_Albany -81.68 52.21|1700 Terra de Rupert;1750 Terra de Rupert;1800 Terra de Rupert
Cumberland_House -102.27 53.96|1705 Crees;1770 Crees;1780 Terra de Rupert
Iqaluit -68.52 63.75|1700 Inuítes;1790 Inuítes;1850 Inuítes;1879 Inuítes;1885 Canadá
Kuujjuaq -68.4 58.1|1700 Innus;1790 Innus;1825 Innus;1840 Terra de Rupert
Toronto -79.38 43.65|1705 Ojíbuas;1780 Ojíbuas;1793 Alto Canadá
Thunder_Bay -89.25 48.38|1705 Ojíbuas;1800 Ojíbuas;1845 Ojíbuas;1851 Província do Canadá
Montreal_ -73.6 45.5|1700 Nova França;1750 Nova França;1770 Província de Quebec
Dubuque -90.75 42.5|1705 Illinois;1750 Sauks;1820 Sauks;1834 Estados Unidos
Springfield_MO -93.29 37.2|1705 Osages;1780 Osages;1805 Osages;1835 Estados Unidos
Iowa_City -91.53 41.66|1750 Iowa/Sauks;1810 Iowa/Sauks;1840 Estados Unidos
Salt_Lake_City -111.89 40.76|1750 Shoshones;1840 Shoshones;1848 Estados Unidos/Deseret;1860 Estados Unidos
Denver -104.99 39.74|1800 Utes/Arapaho/Cheyennes;1859 Estados Unidos
Natchitoches -93.09 31.76|1705 Caddo/Luisiana/Povos;1716 Luisiana;1750 Luisiana;1780 Luisiana;1810 Estados Unidos
St_Louis -90.2 38.63|1764 Luisiana;1780 Luisiana;1805 Estados Unidos
Campo_Grande_MS -54.62 -20.45|1705 Ofaié/Tekohá/Boe/Povos;1750 Ofaié/Tekohá/Boe/Povos;1780 Ofaié/Tekohá/Boe/Povos
Porto_Velho -63.9 -8.76|1705 Povos/Jupaú;1750 Povos/Jupaú/Estado do Mar
Boa_Vista_RR -60.67 2.82|1705 Pemón/Macuxi/Povos;1750 Pemón/Macuxi/Povos
Sydney_ 151.1 -33.85|1787 Povos ab/Dharu/Eora/Kurin;1788 Nova Gales;1830 Nova Gales
Melbourne_ 144.96 -37.75|1830 Wurund/Povos ab/Bun;1836 Nova Gales;1855 Vitória
Bourke_ 145.94 -30.09|1810 Wong/Barundji/Bar/Mura/Povos;1850 Bar/Mura/Povos/Ngemba/Wongai;1862 Nova Gales
Kalgoorlie 121.47 -30.75|1820 Wang/Kala/Povos;1860 Wang/Kala/Povos;1880 Austrália Oc
Perth_ 115.86 -31.95|1820 Wajuk/Whad/Povos/Yuat/Pinj;1835 Austrália Oc
Parma 10.33 44.8|1700 Ducado de Parma (Far;1707 Ducado de Parma (Far;1714 Ducado de Parma (Far
Guastalla 10.65 44.92|1700 Ducado de Gua;1707 Ducado de Gua;1714 Ducado de Gua
Gênova 8.93 44.41|1700 República de Gên;1707 República de Gên;1714 República de Gên
Bastia 9.45 42.7|1700 República de Gên;1707 República de Gên;1714 República de Gên
Corte 9.15 42.31|1700 República de Gên;1707 República de Gên;1714 República de Gên
Nancy 6.18 48.69|1700 Ducado da Lor;1707 Ducado da Lor;1714 Ducado da Lor
Montbéliard 6.8 47.51|1700 Principado de Mont;1707 Principado de Mont;1714 Principado de Mont
Maastricht 5.69 50.85|1700 República das Sete;1707 República das Sete;1714 República das Sete
Bergen_op_Zoom 4.29 51.49|1700 República das Sete;1707 República das Sete;1714 República das Sete
Hanau 8.92 50.13|1700 Condado de Han;1707 Condado de Han;1714 Condado de Han
Weimar 11.33 50.98|1700 Ducado de Saxe-Weimar;1707 Ducado de Saxe-Weimar;1714 Ducado de Saxe-Weimar
Eisenach 10.32 50.98|1700 Ducado de Saxe-Eis;1707 Ducado de Saxe-Eis;1714 Ducado de Saxe-Eis
Philippsburg 8.45 49.23|1700 Principado-Bispado de Esp;1707 Principado-Bispado de Esp;1714 Principado-Bispado de Esp
Friburgo 7.85 47.99|1700 Monarquia;1707 Monarquia;1714 Monarquia
Kazan 49.12 55.79|1700 Czarado;1707 Czarado;1714 Czarado
Tobolsk 68.25 58.2|1700 Czarado;1707 Czarado;1714 Czarado
Timișoara 21.23 45.75|1700 Império Oto;1707 Império Oto;1714 Império Oto
Kragujevac 20.92 44.02|1700 Império Oto;1707 Império Oto;1714 Império Oto
Craiova 23.8 44.32|1700 Principado da Val;1707 Principado da Val;1714 Principado da Val
Bucareste 26.1 44.43|1700 Principado da Val;1707 Principado da Val;1714 Principado da Val
Iași 27.59 47.16|1700 Principado da Mol;1707 Principado da Mol;1714 Principado da Mol
Corfu 19.92 39.62|1700 República de Ven;1707 República de Ven;1714 República de Ven
Imotski 17.21 43.45|1700 Império Oto;1707 Império Oto;1714 Império Oto
San_Sebastián -1.98 43.32|1700 Reino da Esp/Espanha;1707 Reino da Esp/Espanha;1714 Reino da Esp/Espanha
Nikopol 34.4 47.57|1700 Sich;1707 Sich;1714 Sich
Tbilisi 44.79 41.72|1700 Reinos de Kartli e Kakheti (vassalos da P;1707 Reinos de Kartli e Kakheti (vassalos da P;1714 Reinos de Kartli e Kakheti (vassalos da P
Yerevan 44.51 40.18|1700 Pérsia;1707 Pérsia;1714 Pérsia
Ganja 46.36 40.68|1700 Pérsia;1707 Pérsia;1714 Pérsia
Kapan 46.41 39.2|1700 Pérsia;1707 Pérsia;1714 Pérsia
Şamaxı 48.64 40.63|1700 Pérsia;1707 Pérsia;1714 Pérsia
Derbent 48.29 42.06|1700 Pérsia;1707 Pérsia;1714 Pérsia
Baku 49.87 40.41|1700 Pérsia;1707 Pérsia;1714 Pérsia
Rasht 49.58 37.28|1700 Pérsia;1707 Pérsia;1714 Pérsia
Tabriz 46.29 38.08|1700 Pérsia;1707 Pérsia;1714 Pérsia
Isfahan 51.67 32.65|1700 Pérsia;1707 Pérsia;1714 Pérsia
Shiraz 52.54 29.6|1700 Pérsia;1707 Pérsia;1714 Pérsia
Teerã 51.40 35.69|1700 Pérsia;1707 Pérsia;1714 Pérsia
Kerman 57.08 30.28|1700 Pérsia;1707 Pérsia;1714 Pérsia
Gorgan 54.44 36.84|1700 Pérsia;1707 Pérsia;1714 Pérsia
Mashhad 59.6 36.3|1700 Pérsia;1707 Pérsia;1714 Pérsia
Herat 62.2 34.35|1700 Pérsia;1707 Pérsia;1714 Pérsia
Cabul 69.17 34.53|1700 Império Mog;1707 Império Mog;1714 Império Mog
Hyderabad 78.47 17.38|1700 Império Mog;1707 Império Mog;1714 Império Mog
Machilipatnam 81.14 16.19|1700 Império Mog;1707 Império Mog;1714 Império Mog
Murshidabad 88.27 24.18|1700 Império Mog;1707 Império Mog;1714 Império Mog
Cuttack 85.88 20.46|1700 Império Mog;1707 Império Mog;1714 Império Mog
Patna 85.14 25.6|1700 Império Mog;1707 Império Mog;1714 Império Mog
Lucknow 80.95 26.85|1700 Império Mog;1707 Império Mog;1714 Império Mog
Benares 82.97 25.32|1700 Império Mog;1707 Império Mog;1714 Império Mog
Bharatpur 77.49 27.22|1700 Império Mog;1707 Império Mog;1714 Império Mog
Nashik 73.79 20.0|1700 Império Mog;1707 Império Mog;1714 Império Mog
Surat 72.83 21.2|1700 Império Mog;1707 Império Mog;1714 Império Mog
Bharuch 72.99 21.7|1700 Império Mog;1707 Império Mog;1714 Império Mog
Trivandrum 76.94 8.52|1700 Reino de Ven;1707 Reino de Ven;1714 Reino de Ven
Sambalpur 83.97 21.47|1700 Reino de Sam;1707 Reino de Sam;1714 Reino de Sam
Balangir 83.49 20.72|1700 Reino de Sam;1707 Reino de Sam;1714 Reino de Sam
Bhawanipatna 83.16 19.91|1700 Reino de Kal;1707 Reino de Kal;1714 Reino de Kal
Lhasa 91.1 29.65|1700 Canato Kho;1707 Canato Kho;1714 Canato Kho
Xining 101.77 36.62|1700 Império Qing;1707 Império Qing;1714 Império Qing
Golmud 94.9 36.4|1700 Canato Kho;1707 Canato Kho;1714 Canato Kho
Yining 81.33 43.92|1700 Canato Zun;1707 Canato Zun;1714 Canato Zun
Tashkent 69.25 41.3|1700 Canato Caz;1707 Canato Caz;1714 Canato Caz
Petropavl 69.15 54.0|1700 Canato Caz/Czar;1707 Canato Caz/Czar;1714 Canato Caz/Czar
Aktobe 57.2 50.28|1700 Canato Caz;1707 Canato Caz;1714 Canato Caz
Chiang_Mai 98.99 18.79|1700 Lan Na (vas;1707 Lan Na (vas;1714 Lan Na (vas
Siak 102.05 0.8|1700 Sultanato de Joh;1707 Sultanato de Joh;1714 Sultanato de Joh
Surabaia 112.7 -7.3|1700 Sultanato de Mat;1707 Sultanato de Mat;1714 Sultanato de Mat
Surakarta 110.83 -7.57|1700 Sultanato de Mat;1707 Sultanato de Mat;1714 Sultanato de Mat
Vĩnh_Long 105.97 10.25|1700 Reino do Cam;1707 Reino do Cam;1714 Reino do Cam
Cần_Thơ 105.78 10.04|1700 Reino do Cam;1707 Reino do Cam;1714 Reino do Cam
Ouidah 2.09 6.4|1700 Reino de Uid;1707 Reino de Uid;1714 Reino de Uid
Allada 2.15 6.66|1700 Reino de All;1707 Reino de All;1714 Reino de All
Nsawam -0.35 5.81|1700 Reino de Akw;1707 Reino de Akw;1714 Reino de Akw
Labé -12.28 11.32|1700 Povos;1707 Povos;1714 Povos
Mombaça 39.67 -4.05|1700 Mascate;1707 Mascate;1714 Mascate
Hofuf 49.59 25.38|1700 Emirado de Bani;1707 Emirado de Bani;1714 Emirado de Bani
Aden 45.03 12.79|1700 Imamato;1707 Imamato;1714 Imamato
Tiberíades 35.53 32.79|1700 Império Oto;1707 Império Oto;1714 Império Oto
Riad 46.72 24.63|1700 Tribos;1707 Tribos;1714 Tribos
Savannah -81.09 32.08|1700 Nação Creek;1707 Nação Creek;1714 Nação Creek
Charleston -79.93 32.78|1700 Colônias;1707 Colônias;1714 Colônias
Natchez -91.4 31.56|1700 Natchez;1707 Natchez;1714 Natchez
Pensacola -87.2 30.42|1700 Fl/Vice-Reino da Nova;1707 Fl/Vice-Reino da Nova;1714 Fl/Vice-Reino da Nova
Christiansted -64.7 17.74|1700 Santa Cruz (Fr;1707 Santa Cruz (Fr;1714 Santa Cruz (Fr
Bogotá -74.08 4.61|1700 Vice-Reino do Peru;1707 Vice-Reino do Peru;1714 Vice-Reino do Peru
Caracas -66.9 10.48|1700 Províncias da V;1707 Províncias da V;1714 Províncias da V
Assunção -57.6 -25.3|1700 Vice-Reino do Peru;1707 Vice-Reino do Peru;1714 Vice-Reino do Peru
Rosário -60.65 -32.95|1700 Vice-Reino do Peru;1707 Vice-Reino do Peru;1714 Vice-Reino do Peru
Vila_Boa_de_Goiás -50.14 -15.93|1700 Povos;1707 Povos;1714 Povos
Nuuk -51.74 64.18|1700 Groenlândia (in;1707 Groenlândia (in;1714 Groenlândia (in
Rajpipla 73.5 21.87|1700 Império Mog;1707 Império Mog;1714 Império Mog
Brod 18.0 45.1|1700 Império Oto/Monarquia;1707 Império Oto/Monarquia;1714 Império Oto/Monarquia
Gooty 77.65 15.12|1700 Império Mog;1707 Império Mog;1714 Império Mog
Kyiv 30.52 50.45|1700 Czarado;1707 Czarado;1714 Czarado
Kharkiv 36.23 49.99|1700 Czarado;1707 Czarado;1714 Czarado
Orenburg 55.1 51.77|1700 Czarado;1707 Czarado;1714 Czarado
Midnapore 87.32 22.42|1700 Império Mog;1707 Império Mog;1714 Império Mog
Filadélfia -75.16 39.95|1700 Colônias;1707 Colônias;1714 Colônias
Swellendam 20.44 -34.02|1700 Povos coi;1707 Povos coi;1714 Povos coi
San_Antonio -98.49 29.42|1700 Lipan;1707 Lipan;1714 Lipan
Áden 45.0 12.79|1700 Imamato;1707 Imamato;1714 Imamato
Varanasi 83.0 25.32|1700 Império Mog;1707 Império Mog;1714 Império Mog
Hyderabad_Decão 78.47 17.38|1700 Império Mog;1707 Império Mog;1714 Império Mog
Beaufort -80.67 32.43|1700 Colônias/Nação Creek;1707 Colônias/Nação Creek;1714 Colônias/Nação Creek
Georgetown_SC -79.29 33.38|1700 Colônias;1707 Colônias;1714 Colônias
Emden 7.21 53.37|1700 Principado da Frís;1707 Principado da Frís;1714 Principado da Frís
Frankfurt 8.68 50.11|1700 Cidade Livre;1707 Cidade Livre;1714 Cidade Livre
Breslávia 17.03 51.11|1700 Monarquia;1707 Monarquia;1714 Monarquia
Praga 14.42 50.09|1700 Monarquia;1707 Monarquia;1714 Monarquia
Dresden 13.74 51.05|1700 Eleitorado da Sax;1707 Eleitorado da Sax;1714 Eleitorado da Sax
Niš 21.9 43.32|1700 Império Oto;1707 Império Oto;1714 Império Oto
Sarajevo 18.41 43.86|1700 Império Oto;1707 Império Oto;1714 Império Oto
Bakhchysarai 33.86 44.75|1700 Canato da Crim;1707 Canato da Crim;1714 Canato da Crim
Petropavlovsk-Kamchatski 158.65 53.02|1700 Kamchatka;1707 Kamchatka;1714 Kamchatka
Merv 61.83 37.6|1700 Pérsia/Tribos;1707 Pérsia/Tribos;1714 Pérsia/Tribos
Lahore 74.34 31.55|1700 Império Mog;1707 Império Mog;1714 Império Mog
Multan 71.47 30.2|1700 Império Mog;1707 Império Mog;1714 Império Mog
Bahawalpur 71.68 29.4|1700 Império Mog;1707 Império Mog;1714 Império Mog
Srinagar 74.8 34.08|1700 Império Mog;1707 Império Mog;1714 Império Mog
Delhi 77.21 28.65|1700 Império Mog;1707 Império Mog;1714 Império Mog
Agra 78.02 27.18|1700 Império Mog;1707 Império Mog;1714 Império Mog
Jaipur 75.79 26.91|1700 Reinos rajputes (vas;1707 Reinos rajputes (vas;1714 Reinos rajputes (vas
Udaipur 73.68 24.58|1700 Reinos rajputes (vas;1707 Reinos rajputes (vas;1714 Reinos rajputes (vas
Ahmedabad 72.57 23.02|1700 Império Mog;1707 Império Mog;1714 Império Mog
Ujjain 75.77 23.18|1700 Império Mog/Confederação Mar;1707 Império Mog/Confederação Mar;1714 Império Mog/Confederação Mar
Thane 72.97 19.2|1700 Província do N;1707 Província do N;1714 Província do N
Bassein 72.83 19.37|1700 Província do N;1707 Província do N;1714 Província do N
Nagpur 79.09 21.15|1700 Reino de Deo;1707 Reino de Deo;1714 Reino de Deo
Madurai 78.12 9.92|1700 Reino de Mad;1707 Reino de Mad;1714 Reino de Mad
Kottayam 76.52 9.59|1700 Principados do c;1707 Principados do c;1714 Principados do c
Madras 80.28 13.08|1700 Índia (Comp;1707 Índia (Comp;1714 Índia (Comp
Pondicherry 79.8 11.93|1700 Índia Francesa;1707 Índia Francesa;1714 Índia Francesa
Tiruchirappalli 78.7 10.8|1700 Reino de Mad;1707 Reino de Mad;1714 Reino de Mad
Calcutá 88.36 22.57|1700 Índia (Comp;1707 Índia (Comp;1714 Índia (Comp
Bareilly 79.42 28.36|1700 Império Mog;1707 Império Mog;1714 Império Mog
Karikal 79.83 10.92|1700 Reino de Than;1707 Reino de Than;1714 Reino de Than
Katmandu 85.32 27.71|1700 Reinos Malla;1707 Reinos Malla;1714 Reinos Malla
Kirkuk 44.39 35.47|1700 Império Oto;1707 Império Oto;1714 Império Oto
Bagdá 44.37 33.31|1700 Império Oto;1707 Império Oto;1714 Império Oto
Ras_al-Khaimah 55.96 25.78|1700 Xeicados;1707 Xeicados;1714 Xeicados
Mascate 58.4 23.6|1700 Mascate e;1707 Mascate e;1714 Mascate e
Kuwait 47.98 29.37|1700 Emirado de Bani;1707 Emirado de Bani;1714 Emirado de Bani
Acre 35.08 32.93|1700 Império Oto;1707 Império Oto;1714 Império Oto
Haifa 34.99 32.82|1700 Império Oto;1707 Império Oto;1714 Império Oto
Cairo 31.24 30.04|1700 Egito/Império Oto;1707 Egito/Império Oto;1714 Egito/Império Oto
Girga 31.89 26.34|1700 Egito/Império Oto;1707 Egito/Império Oto;1714 Egito/Império Oto
Khiva 60.36 41.38|1700 Canato de Khiva;1707 Canato de Khiva;1714 Canato de Khiva
Bucara 64.42 39.77|1700 Canato de Buk;1707 Canato de Buk;1714 Canato de Buk
Kyzylorda 65.5 44.85|1700 Baixo Syr;1707 Baixo Syr;1714 Baixo Syr
Urumqi 87.6 43.8|1700 Canato Zun;1707 Canato Zun;1714 Canato Zun
Ava 95.98 21.86|1700 Reino de Toun;1707 Reino de Toun;1714 Reino de Toun
Pegu 96.48 17.34|1700 Reino de Toun;1707 Reino de Toun;1714 Reino de Toun
Yangon 96.15 16.8|1700 Reino de Toun;1707 Reino de Toun;1714 Reino de Toun
Prome 95.22 18.82|1700 Reino de Toun;1707 Reino de Toun;1714 Reino de Toun
Kuala_Selangor 101.28 3.33|1700 Sultanato de Joh;1707 Sultanato de Joh;1714 Sultanato de Joh
Yogyakarta 110.36 -7.8|1700 Sultanato de Mat;1707 Sultanato de Mat;1714 Sultanato de Mat
Serang 106.15 -6.15|1700 Sultanato de Ban;1707 Sultanato de Ban;1714 Sultanato de Ban
Hue 107.59 16.46|1700 Cochinchina;1707 Cochinchina;1714 Cochinchina
Kyebi -0.55 6.17|1700 Estados ak;1707 Estados ak;1714 Estados ak
Rio_Grande -52.1 -32.03|1700 Povos/Charrua/Minuano;1707 Povos/Charrua/Minuano;1714 Povos/Charrua/Minuano
Belém -48.5 -1.45|1700 Estado do Mar;1707 Estado do Mar;1714 Estado do Mar
Santo_Ângelo -54.26 -28.3|1700 Vice-Reino do Peru/Missões;1707 Vice-Reino do Peru/Missões;1714 Vice-Reino do Peru/Missões
Roatán -86.53 16.33|1700 Capitania-Geral da Gua;1707 Capitania-Geral da Gua;1714 Capitania-Geral da Gua
Castries -60.99 14.01|1700 Santa Lúcia (neu;1707 Santa Lúcia (neu;1714 Santa Lúcia (neu
Nioro -9.59 15.23|1700 Povos/Tribos;1707 Povos/Tribos;1714 Povos/Tribos
Porto_Alegre -51.23 -30.03|1700 Povos;1707 Povos;1714 Povos
Rampur 79.03 28.81|1700 Império Mog;1707 Império Mog;1714 Império Mog
Chicago -87.63 41.87|1700 Potawatomis;1707 Potawatomis;1714 Potawatomis
Baikonur 63.38 45.98|1700 Baixo Syr;1707 Baixo Syr;1714 Baixo Syr
Rivera -55.55 -30.9|1700 Vice-Reino do Peru/Povos;1707 Vice-Reino do Peru/Povos;1714 Vice-Reino do Peru/Povos
Masoller -55.19 -31.16|1700 Vice-Reino do Peru;1707 Vice-Reino do Peru;1714 Vice-Reino do Peru
Encarnação -55.87 -27.3|1700 Vice-Reino do Peru;1707 Vice-Reino do Peru;1714 Vice-Reino do Peru
Poltava 34.55 49.59|1700 Hetmanato;1707 Hetmanato;1714 Hetmanato
Patiala 76.39 30.34|1700 Império Mog;1707 Império Mog;1714 Império Mog
Mysore 76.64 12.3|1700 Reino de Mys;1707 Reino de Mys;1714 Reino de Mys
Bednur 75.03 13.82|1700 Reino de Kel;1707 Reino de Kel;1714 Reino de Kel
Hetauda 85.03 27.43|1700 Reino de Makw;1707 Reino de Makw;1714 Reino de Makw
Gorkha 84.63 28.0|1700 Reino de Gor;1707 Reino de Gor;1714 Reino de Gor
Mrauk-U 93.2 20.59|1700 Reino de Mrauk;1707 Reino de Mrauk;1714 Reino de Mrauk
Mergui 98.6 12.44|1700 Reino de Ayu;1707 Reino de Ayu;1714 Reino de Ayu
Ayutthaya 100.57 14.35|1700 Reino de Ayu;1707 Reino de Ayu;1714 Reino de Ayu
Saigon 106.7 10.78|1700 Cochinchina;1707 Cochinchina;1714 Cochinchina
Kashgar 75.99 39.47|1700 Altishahr (cojas, sob suserania z;1707 Altishahr (cojas, sob suserania z;1714 Altishahr (cojas, sob suserania z
Yarkand 77.24 38.42|1700 Altishahr;1707 Altishahr;1714 Altishahr
Hami 93.51 42.82|1700 Império Qing;1707 Império Qing;1714 Império Qing
Pequim 116.4 39.9|1700 Império Qing;1707 Império Qing;1714 Império Qing
Montreal -73.57 45.5|1700 Nova França;1707 Nova França;1714 Nova França
Saint_John -66.06 45.27|1700 Acádia;1707 Acádia;1714 Acádia
St_Johns -52.71 47.56|1700 Terra Nova;1707 Terra Nova;1714 Terra Nova
Pittsburgh -80.0 40.44|1700 Treze/Luisiana/Wyandots;1707 Treze/Luisiana/Wyandots;1714 Treze/Luisiana/Wyandots
Syracuse -76.15 43.05|1700 Confederação Haud;1707 Confederação Haud;1714 Confederação Haud
Echota -84.2 35.5|1700 Nação Cher;1707 Nação Cher;1714 Nação Cher
St_Augustine -81.31 29.89|1700 Flórida (Esp;1707 Flórida (Esp;1714 Flórida (Esp
Mobile -88.04 30.69|1700 Luisiana (Fr;1707 Luisiana (Fr;1714 Luisiana (Fr
Nova_Orleans -90.07 29.95|1700 Luisiana (Fr;1707 Luisiana (Fr;1714 Luisiana (Fr
Saint-Louis -16.5 16.03|1700 Senegal (Fr;1707 Senegal (Fr;1714 Senegal (Fr
Victoria_SC 55.45 -4.62|1700 */-;1707 */-;1714 */-
Port_Stanley -59.79 -51.52|1700 */-/Ilhas Mal;1707 */-/Ilhas Mal;1714 */-/Ilhas Mal
Paris 2.35 48.86|1700 Reino da França;1707 Reino da França;1714 Reino da França
Estrasburgo 7.75 48.58|1700 Reino da França;1707 Reino da França;1714 Reino da França
Mulhouse 7.34 47.75|1700 República de Mulhouse;1707 República de Mulhouse;1714 República de Mulhouse
Veneza 12.33 45.44|1700 República de Ven;1707 República de Ven;1714 República de Ven
Florença 11.25 43.77|1700 Grão-Ducado da Toscana;1707 Grão-Ducado da Toscana;1714 Grão-Ducado da Toscana
Lucca 10.5 43.84|1700 República de Luc;1707 República de Luc;1714 República de Luc
Roma 12.48 41.89|1700 Estados Papais;1707 Estados Papais;1714 Estados Papais
La_Valletta 14.51 35.9|1700 Malta;1707 Malta;1714 Malta
Berna 7.45 46.95|1700 Antiga Conf;1707 Antiga Conf;1714 Antiga Conf
Genebra 6.14 46.2|1700 República de Gen;1707 República de Gen;1714 República de Gen
Viena 16.37 48.21|1700 Monarquia de Hab;1707 Monarquia de Hab;1714 Monarquia de Hab
Salzburgo 13.04 47.8|1700 Principado-Arce;1707 Principado-Arce;1714 Principado-Arce
Budapeste 19.05 47.5|1700 Monarquia de Hab;1707 Monarquia de Hab;1714 Monarquia de Hab
Suceava 26.25 47.65|1700 Principado da Mol;1707 Principado da Mol;1714 Principado da Mol
Lviv 24.03 49.84|1700 República das Duas;1707 República das Duas;1714 República das Duas
Cracóvia 19.94 50.06|1700 República das Duas;1707 República das Duas;1714 República das Duas
Gdańsk 18.65 54.35|1700 República das Duas;1707 República das Duas;1714 República das Duas
Vilnius 25.28 54.69|1700 República das Duas;1707 República das Duas;1714 República das Duas
Colônia 6.96 50.94|1700 Cidade Livre Imperial de Col;1707 Cidade Livre Imperial de Col;1714 Cidade Livre Imperial de Col
Trier 6.64 49.76|1700 Eleitorado de Tré;1707 Eleitorado de Tré;1714 Eleitorado de Tré
Mainz 8.27 50.0|1700 Eleitorado de Mog;1707 Eleitorado de Mog;1714 Eleitorado de Mog
Münster 7.63 51.96|1700 Principado-Bispado de Mün;1707 Principado-Bispado de Mün;1714 Principado-Bispado de Mün
Oldemburgo 8.21 53.14|1700 Condados de Old;1707 Condados de Old;1714 Condados de Old
Düsseldorf 6.78 51.22|1700 Ducado de Berg;1707 Ducado de Berg;1714 Ducado de Berg
Jülich 6.36 50.92|1700 Ducado de Jül;1707 Ducado de Jül;1714 Ducado de Jül
Mannheim 8.47 49.49|1700 Eleitorado do Pal;1707 Eleitorado do Pal;1714 Eleitorado do Pal
Karlsruhe 8.4 49.01|1700 Margraviato de Baden-Dur;1707 Margraviato de Baden-Dur;1714 Margraviato de Baden-Dur
Rastatt 8.2 48.86|1700 Margraviato de Baden-Baden;1707 Margraviato de Baden-Baden;1714 Margraviato de Baden-Baden
Stuttgart 9.18 48.78|1700 Ducado de Würt;1707 Ducado de Würt;1714 Ducado de Würt
Bayreuth 11.58 49.94|1700 Margraviato de Brandemburgo-B;1707 Margraviato de Brandemburgo-B;1714 Margraviato de Brandemburgo-B
Nuremberg 11.08 49.45|1700 Cidade Livre Imperial de Nur;1707 Cidade Livre Imperial de Nur;1714 Cidade Livre Imperial de Nur
Hamburgo 10.0 53.55|1700 Cidade Livre;1707 Cidade Livre;1714 Cidade Livre
Schwerin 11.41 53.63|1700 Ducado de Meck;1707 Ducado de Meck;1714 Ducado de Meck
Amsterdã 4.9 52.37|1700 República das Sete;1707 República das Sete;1714 República das Sete
Copenhague 12.57 55.68|1700 Dinamarca-Nor;1707 Dinamarca-Nor;1714 Dinamarca-Nor
Douglas -4.48 54.15|1700 Senhorio de Man;1707 Senhorio de Man;1714 Senhorio de Man
Turbat 63.05 26.0|1700 Canato de Kal;1707 Canato de Kal;1714 Canato de Kal
Atenas 23.73 37.98|1700 Império Oto;1707 Império Oto;1714 Império Oto
Cetinje 18.92 42.39|1700 Príncipe-Bispado de Mon;1707 Príncipe-Bispado de Mon;1714 Príncipe-Bispado de Mon
Kherson 32.61 46.64|1700 Canato da Cri/Sich/Império Oto;1707 Canato da Cri/Sich/Império Oto;1714 Canato da Cri/Sich/Império Oto
Istambul 28.98 41.01|1700 Império Oto;1707 Império Oto;1714 Império Oto
Melitopol 35.37 46.85|1700 Canato da Cri;1707 Canato da Cri;1714 Canato da Cri
Hlukhiv 33.91 51.68|1700 Hetmanato;1707 Hetmanato;1714 Hetmanato
Elista 44.27 46.31|1700 Canato Cal;1707 Canato Cal;1714 Canato Cal
Kutaisi 42.7 42.25|1700 Reino de Ime;1707 Reino de Ime;1714 Reino de Ime
Damasco 36.29 33.51|1700 Império Oto;1707 Império Oto;1714 Império Oto
Jerusalém 35.23 31.78|1700 Império Oto;1707 Império Oto;1714 Império Oto
Meca 39.82 21.42|1700 Xerifado de Meca;1707 Xerifado de Meca;1714 Xerifado de Meca
Saná 44.21 15.35|1700 Imamato;1707 Imamato;1714 Imamato
Gwadar 62.33 25.12|1700 Canato de Kal;1707 Canato de Kal;1714 Canato de Kal
Leh 77.58 34.16|1700 Reino de Lad;1707 Reino de Lad;1714 Reino de Lad
Hyderabad-Sind 68.37 25.39|1700 Reino Kal/Sind/Kalhora/Reino dos Kal;1707 Reino Kal/Sind/Kalhora/Reino dos Kal;1714 Reino Kal/Sind/Kalhora/Reino dos Kal
Bhuj 69.67 23.25|1700 Reino de Kut;1707 Reino de Kut;1714 Reino de Kut
Mumbai 72.85 19.05|1700 Índia;1707 Índia;1714 Índia
Ranchi 85.33 23.36|1700 Chefias;1707 Chefias;1714 Chefias
Jabalpur 79.95 23.17|1700 Reino de Gar;1707 Reino de Gar;1714 Reino de Gar
Jagdalpur 82.02 19.08|1700 Reino de Bas;1707 Reino de Bas;1714 Reino de Bas
Chitradurga 76.4 14.23|1700 Chitra;1707 Chitra;1714 Chitra
Savanur 75.33 14.97|1700 Nababado de Sav;1707 Nababado de Sav;1714 Nababado de Sav
Cochim 76.28 9.97|1700 Reino de Coc/Cochim;1707 Reino de Coc/Cochim;1714 Reino de Coc/Cochim
Thanjavur 79.14 10.79|1700 Reino de Tha;1707 Reino de Tha;1714 Reino de Tha
Goa 73.9 15.5|1700 Goa;1707 Goa;1714 Goa
Colombo 79.86 6.93|1700 Ceilão Hol;1707 Ceilão Hol;1714 Ceilão Hol
Kandy 80.64 7.29|1700 Reino de Kandy;1707 Reino de Kandy;1714 Reino de Kandy
Galle 80.22 6.03|1700 Ceilão Hol;1707 Ceilão Hol;1714 Ceilão Hol
Jumla 82.18 29.27|1700 Reinos Bai;1707 Reinos Bai;1714 Reinos Bai
Almora 79.66 29.6|1700 Reino de Kum;1707 Reino de Kum;1714 Reino de Kum
Guwahati 91.75 26.18|1700 Reino Ahom;1707 Reino Ahom;1714 Reino Ahom
Imphal 93.94 24.81|1700 Reino de Man;1707 Reino de Man;1714 Reino de Man
Bangcoc 100.5 13.75|1700 Reino de Ayu;1707 Reino de Ayu;1714 Reino de Ayu
Patani 101.27 6.87|1700 Reino de Ayu/Sultanato de Pat;1707 Reino de Ayu/Sultanato de Pat;1714 Reino de Ayu/Sultanato de Pat
Phnom_Penh 104.92 11.56|1700 Reino do Cam;1707 Reino do Cam;1714 Reino do Cam
Hanói 105.85 21.03|1700 Đại Việt (dinastia Lê, senhores;1707 Đại Việt (dinastia Lê, senhores;1714 Đại Việt (dinastia Lê, senhores
Phan_Rang 108.99 11.57|1700 Panduranga/Champa/Principado de Cham/Cochinchina;1707 Panduranga/Champa/Principado de Cham/Cochinchina;1714 Panduranga/Champa/Principado de Cham/Cochinchina
Penang 100.33 5.41|1700 Kedah;1707 Kedah;1714 Kedah
Malaca 102.25 2.2|1700 Malaca;1707 Malaca;1714 Malaca
Jacarta 106.85 -6.2|1700 Índias Orientais Hol;1707 Índias Orientais Hol;1714 Índias Orientais Hol
Banyuwangi 114.37 -8.22|1700 Reino de Bla;1707 Reino de Bla;1714 Reino de Bla
Padang 100.35 -0.95|1700 Índias Orientais Hol;1707 Índias Orientais Hol;1714 Índias Orientais Hol
Bencoolen 102.26 -3.8|1700 Bencoolen;1707 Bencoolen;1714 Bencoolen
Ambon 128.18 -3.7|1700 Índias Orientais Hol;1707 Índias Orientais Hol;1714 Índias Orientais Hol
Cebu 123.89 10.3|1700 Filipinas;1707 Filipinas;1714 Filipinas
Jolo 121.0 6.05|1700 Sultanato de Sulu;1707 Sultanato de Sulu;1714 Sultanato de Sulu
Macau 113.55 22.2|1700 Macau;1707 Macau;1714 Macau
Tainan 120.2 23.0|1700 Império Qing;1707 Império Qing;1714 Império Qing
Tóquio 139.69 35.69|1700 Japão;1707 Japão;1714 Japão
Naha 127.68 26.21|1700 Reino de Ry/Reino das Ry/Ryukyu;1707 Reino de Ry/Reino das Ry/Ryukyu;1714 Reino de Ry/Reino das Ry/Ryukyu
Seul 126.98 37.57|1700 Reino de Jos;1707 Reino de Jos;1714 Reino de Jos
Argel 3.06 36.75|1700 Regência;1707 Regência;1714 Regência
Fez -5.0 34.03|1700 Marrocos;1707 Marrocos;1714 Marrocos
El_Jadida -8.5 33.25|1700 Mazagão;1707 Mazagão;1714 Mazagão
Túnis 10.17 36.8|1700 Tunísia otomana;1707 Beilhique;1714 Beilhique
Murzuq 13.92 25.92|1700 Fezzan;1707 Fezzan;1714 Fezzan
Sennar 33.57 13.55|1700 Sultanato Funje;1707 Sultanato Funje;1714 Sultanato Funje
El_Obeid 30.22 13.18|1700 Sultanato Fun;1707 Sultanato Fun;1714 Sultanato Fun
El_Fasher 25.35 13.63|1700 Sultanato de Dar;1707 Sultanato de Dar;1714 Sultanato de Dar
Gondar 37.46 12.6|1700 Abissínia;1707 Abissínia;1714 Abissínia
Kilwa 39.51 -8.96|1700 Sultanato de Kil;1707 Sultanato de Kil;1714 Sultanato de Kil
Zanzibar 39.19 -6.16|1700 Mascate/Zanzibar;1707 Mascate/Zanzibar;1714 Mascate/Zanzibar
Quelimane 36.89 -17.88|1700 Moçambique/África Oriental Port;1707 Moçambique/África Oriental Port;1714 Moçambique/África Oriental Port
Luanda 13.23 -8.84|1700 Angola;1707 Angola;1714 Angola
Abomei 1.99 7.19|1700 Reino do Dao;1707 Reino do Dao;1714 Reino do Dao
Oió 3.93 7.85|1700 Império de Oió;1707 Império de Oió;1714 Império de Oió
Kano 8.52 12.0|1700 Estados hau;1707 Estados hau;1714 Estados hau
Cidade_do_Cabo 18.42 -33.92|1700 Colônia do Cabo (Hol;1707 Colônia do Cabo (Hol;1714 Colônia do Cabo (Hol
Graaff-Reinet 24.53 -32.25|1700 Povos/Khoi/San;1707 Povos/Khoi/San;1714 Povos/Khoi/San
Antananarivo 47.52 -18.91|1700 Reino/Reinos de Ime;1707 Reino/Reinos de Ime;1714 Reino/Reinos de Ime
Port_Louis 57.5 -20.16|1700 Ilha de França/Maurício/Isle;1707 Ilha de França/Maurício/Isle;1714 Ilha de França/Maurício/Isle
Richmond -77.44 37.54|1700 Treze/Província/Colônia;1707 Treze/Província/Colônia;1714 Treze/Província/Colônia
Lexington -84.5 38.04|1700 Reserva/Wyandots/Vale do Ohio;1707 Reserva/Wyandots/Vale do Ohio;1714 Reserva/Wyandots/Vale do Ohio
Columbus -83.0 39.96|1700 Wyandots/Vale do Ohio;1707 Wyandots/Vale do Ohio;1714 Wyandots/Vale do Ohio
Chattanooga -85.31 35.05|1700 Reserva/Nação Che;1707 Reserva/Nação Che;1714 Reserva/Nação Che
Montgomery -86.3 32.38|1700 Reserva/Nação Creek;1707 Reserva/Nação Creek;1714 Reserva/Nação Creek
Santa_Fé -105.94 35.69|1700 Vice-Reino da N;1707 Vice-Reino da N;1714 Vice-Reino da N
San_Francisco -122.42 37.77|1700 */-;1707 */-;1714 */-
San_Diego -117.16 32.72|1700 */-;1707 */-;1714 */-
Saint-Pierre -56.18 46.78|1700 São Pedro/Saint-P;1707 São Pedro/Saint-P;1714 São Pedro/Saint-P
Cidade_do_México -99.13 19.43|1700 Vice-Reino da N;1707 Vice-Reino da N;1714 Vice-Reino da N
Guatemala -90.51 14.63|1700 Capitania-Geral da Gua;1707 Capitania-Geral da Gua;1714 Capitania-Geral da Gua
Belize -88.2 17.5|1700 Assentamento;1707 Assentamento;1714 Assentamento
Kingston -76.79 17.97|1700 Jamaica/Índias Ocid;1707 Jamaica/Índias Ocid;1714 Jamaica/Índias Ocid
Santo_Domingo -69.9 18.48|1700 Santo Domingo (E;1707 Santo Domingo (E;1714 Santo Domingo (E
Porto_Príncipe -72.34 18.54|1700 Saint-Domingue;1707 Saint-Domingue;1714 Saint-Domingue
Pointe-à-Pitre -61.53 16.24|1700 Guadalupe;1707 Guadalupe;1714 Guadalupe
Basseterre-KN -62.72 17.3|1700 São Crist;1707 São Crist;1714 São Crist
Port_of_Spain -61.51 10.65|1700 Trinidad (E;1707 Trinidad (E;1714 Trinidad (E
Lima -77.04 -12.05|1700 Vice-Reino do Peru;1707 Vice-Reino do Peru;1714 Vice-Reino do Peru
Cusco -71.98 -13.52|1700 Vice-Reino do Peru;1707 Vice-Reino do Peru;1714 Vice-Reino do Peru
La_Paz -68.15 -16.5|1700 Vice-Reino do Peru;1707 Vice-Reino do Peru;1714 Vice-Reino do Peru
Potosí -65.75 -19.58|1700 Vice-Reino do Peru;1707 Vice-Reino do Peru;1714 Vice-Reino do Peru
Santiago -70.65 -33.46|1700 Capitania-Geral do Ch;1707 Capitania-Geral do Ch;1714 Capitania-Geral do Ch
Mendoza -68.84 -32.89|1700 Capitania-Geral do Ch;1707 Capitania-Geral do Ch;1714 Capitania-Geral do Ch
Temuco -72.6 -38.74|1700 Wallmapu;1707 Wallmapu;1714 Wallmapu
Buenos_Aires -58.38 -34.6|1700 Vice-Reino do Peru/Governorado do Rio;1707 Vice-Reino do Peru/Governorado do Rio;1714 Vice-Reino do Peru/Governorado do Rio
Rio_de_Janeiro -43.2 -22.9|1700 Estado do Bra;1707 Estado do Bra;1714 Estado do Bra
Caiena -52.33 4.92|1700 Guiana Fr;1707 Guiana Fr;1714 Guiana Fr
Paramaribo -55.17 5.85|1700 Suriname;1707 Suriname;1714 Suriname
Sydney 151.21 -33.87|1700 Povos;1707 Povos;1714 Povos
Alice_Springs 133.88 -23.7|1700 Arrernte;1707 Arrernte;1714 Arrernte
Auckland 174.76 -36.85|1700 Nova Zel;1707 Nova Zel;1714 Nova Zel
Honolulu -157.86 21.31|1700 Reino/Reinos/Ilhas Hav;1707 Reino/Reinos/Ilhas Hav;1714 Reino/Reinos/Ilhas Hav
Papeete -149.57 -17.54|1700 Taiti/Reino/Povos;1707 Taiti/Reino/Povos;1714 Taiti/Reino/Povos'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in re.split(r';(?! )',r):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q in('-','*None') if x in('*','-') else q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
