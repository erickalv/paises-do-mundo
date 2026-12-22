"""Prova do bloco 1840-1869: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades34.py [b34-formas.json]"""
import json,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b34-formas.json')); S=[s for s in S if s['y0']<=1869]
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
T='''Paris 2.35 48.86|1840 França;1848 França;1869 França
Nice 7.26 43.7|1840 Reino da Sardenha;1859 Reino da Sardenha;1860 França
Chambéry 5.92 45.57|1859 Reino da Sardenha;1860 França
Estrasburgo 7.75 48.58|1840 França;1869 França
Turim 7.68 45.07|1840 Reino da Sardenha;1860 Reino da Sardenha/Reino da Itália;1861 Reino da Itália
Milão 9.19 45.46|1840 Império Austríaco;1848 Império Austríaco;1859 Reino da Sardenha
Veneza 12.33 45.44|1840 Império Austríaco;1848 República de San Marco;1849 Império Austríaco;1865 Império Austríaco;1866 Reino da Itália
Verona 10.99 45.44|1848 Império Austríaco;1865 Império Austríaco;1866 Reino da Itália
Florença 11.25 43.77|1840 Grão-Ducado da Toscana;1858 Grão-Ducado da Toscana;1860 Reino da Sardenha/Reino da Itália;1861 Reino da Itália
Módena 10.93 44.65|1840 Ducado de Módena;1861 Reino da Itália
Parma 10.33 44.8|1840 Ducado de Parma;1861 Reino da Itália
Lucca 10.5 43.84|1840 Ducado de Lucca;1846 Ducado de Lucca;1847 Grão-Ducado da Toscana
Bolonha 11.34 44.49|1840 Estados Papais;1860 Reino da Sardenha/Reino da Itália;1861 Reino da Itália
Ancona 13.5 43.6|1859 Estados Papais;1861 Reino da Itália
Roma 12.48 41.89|1840 Estados Papais;1848 Estados Papais;1861 Estados Papais;1869 Estados Papais
Viterbo 12.1 42.42|1861 Estados Papais;1869 Estados Papais
Nápoles 14.27 40.85|1840 Reino das Duas;1859 Reino das Duas;1861 Reino da Itália
Palermo 13.36 38.12|1847 Reino das Duas;1848 Reino da Sicília;1849 Reino das Duas;1861 Reino da Itália
Messina 15.55 38.19|1848 Reino das Duas;1849 Reino das Duas
Catânia 15.09 37.5|1848 Reino da Sicília
Viena 16.37 48.21|1840 Império Austríaco;1848 Império Austríaco;1866 Império Austríaco;1867 Áustria-Hungria
Budapeste 19.05 47.5|1840 Império Austríaco;1848 Hungria;1849 Império Austríaco;1867 Áustria-Hungria
Debrecen 21.63 47.53|1848 Hungria;1849 Império Austríaco
Bratislava 17.11 48.15|1848 Império Austríaco
Zagreb 15.98 45.81|1848 Império Austríaco;1869 Áustria-Hungria
Cluj 23.59 46.77|1848 Hungria;1847 Império Austríaco
Sibiu 24.15 45.8|1848 Império Austríaco
Praga 14.42 50.09|1840 Império Austríaco;1869 Áustria-Hungria
Cracóvia 19.94 50.06|1840 Cidade Livre de Crac;1845 Cidade Livre de Crac;1846 Império Austríaco
Lviv 24.03 49.84|1840 Império Austríaco
Varsóvia 21.01 52.23|1840 Império Russo;1863 Império Russo
Poznań 16.93 52.41|1840 Reino da Prússia;1866 Reino da Prússia;1867 Confederação da Alemanha
Berlim 13.4 52.52|1840 Reino da Prússia;1866 Reino da Prússia;1867 Confederação da Alemanha
Hanôver 9.73 52.37|1840 Reino de Hanôver;1865 Reino de Hanôver;1866 Reino da Prússia
Kassel 9.48 51.32|1840 Eleitorado de Hesse;1866 Reino da Prússia
Frankfurt 8.68 50.11|1840 Cidade Livre de Frankfurt;1865 Cidade Livre de Frankfurt;1866 Reino da Prússia
Wiesbaden 8.24 50.08|1840 Ducado de Nassau;1866 Reino da Prússia
Dresden 13.74 51.05|1840 Reino da Saxônia;1866 Reino da Saxônia;1867 Confederação da Alemanha
Leipzig 12.37 51.34|1850 Reino da Saxônia
Munique 11.58 48.14|1840 Reino da Baviera;1869 Reino da Baviera
Stuttgart 9.18 48.78|1840 Reino de Württ;1869 Reino de Württ
Karlsruhe 8.4 49.01|1840 Grão-Ducado de Baden;1869 Grão-Ducado de Baden
Darmstadt 8.65 49.87|1840 Grão-Ducado de Hesse
Brunsvique 10.52 52.27|1840 Ducado de Brunsvique
Oldemburgo 8.21 53.14|1850 Grão-Ducado de Oldemburgo
Schwerin 11.41 53.63|1840 Grão-Ducado de Mecklemburgo-Schwerin
Weimar 11.33 50.98|1840 Grão-Ducado de Saxe-Weimar
Meiningen 10.42 50.57|1840 Ducado de Saxe-Meiningen
Coburgo 10.96 50.26|1840 Ducado de Saxe-Coburgo
Gera 12.08 50.88|1850 Principado de Reuss
Dessau 12.24 51.83|1840 Ducado de Anhalt;1865 Anhalt/Ducado de Anhalt
Detmold 8.88 51.94|1840 Principado de Lippe
Sigmaringen 9.22 48.09|1840 Principado de Hohenzollern;1851 Reino da Prússia
Hamburgo 10.0 53.55|1840 Cidade Livre de Hamburgo;1866 Cidade Livre de Hamburgo
Bremen 8.81 53.08|1840 Cidade Livre de Bremen
Lübeck 10.69 53.87|1840 Cidade Livre de Lübeck
Kiel 10.13 54.32|1840 Ducado de Holstein;1848 Holstein;1851 Ducado de Holstein;1863 Holstein e Lau;1864 Schleswig-Holstein;1865 Holstein (admin;1866 Reino da Prússia
Schleswig 9.56 54.52|1840 Ducado de Schleswig;1864 Schleswig-Holstein;1865 Schleswig (admin;1866 Reino da Prússia
Haderslev 9.49 55.25|1862 Ducado de Schleswig;1866 Reino da Prússia
Altona 9.94 53.56|1850 Holstein/Cidade Livre
Copenhague 12.57 55.68|1840 Dinamarca;1864 Dinamarca
Aarhus 10.2 56.16|1840 Dinamarca;1864 Dinamarca
Luxemburgo 6.13 49.61|1840 Luxemburgo;1867 Luxemburgo
Maastricht 5.69 50.85|1840 Países Baixos/Reino dos Países
Bruxelas 4.35 50.85|1840 Bélgica
Atenas 23.73 37.98|1840 Grécia/Reino da Grécia
Corfu 19.85 39.62|1840 Estados Unidos das Ilhas;1863 Estados Unidos das Ilhas;1864 Grécia/Reino da Grécia
Volos 22.94 39.36|1850 Império Otomano
Belgrado 20.46 44.81|1840 Sérvia
Niš 21.9 43.32|1840 Império Otomano;1869 Império Otomano
Sarajevo 18.41 43.86|1840 Império Otomano
Cetinje 18.92 42.39|1840 Príncipe-Bispado;1851 Príncipe-Bispado;1852 Principado de Montenegro
Sófia 23.32 42.7|1840 Império Otomano;1869 Império Otomano
Bucareste 26.1 44.43|1840 Principado da Valáquia;1849 Principado da Valáquia (ocupação;1853 Principado da Valáquia (ocupação russa);1855 Principado da Valáquia (ocupação aus;1858 Principado da Valáquia;1859 Principados Unidos;1862 Principados Unidos;1866 Romênia
Iași 27.59 47.16|1840 Principado da Moldávia;1853 Principado da Moldávia (ocupação russa);1859 Principados Unidos;1869 Romênia
Constanța 28.63 44.17|1840 Império Otomano;1869 Império Otomano
Ismail 28.84 45.35|1840 Império Russo;1855 Império Russo;1857 Principado da Mold;1860 Principados Unidos;1869 Romênia
Chişinău 28.86 47.01|1840 Império Russo;1869 Império Russo
Odessa 30.73 46.48|1840 Império Russo;1855 Império Russo
Sebastopol 33.5 44.58|1840 Império Russo;1854 Império Russo/Crimeia;1855 Crimeia;1856 Império Russo
Balaclava 33.6 44.5|1854 Crimeia;1855 Crimeia
Simferopol 34.1 44.95|1855 Império Russo
Helsinque 24.94 60.17|1840 Grão-Ducado da Finl
Tbilisi 44.8 41.72|1840 Império Russo
Kars 43.1 40.6|1840 Império Otomano;1855 Kars;1856 Império Otomano
Vedeno 46.1 42.97|1850 Imamato do C;1859 Império Russo
Sochi 39.72 43.6|1850 Circássia;1864 Império Russo
Sukhumi 41.02 43.0|1850 Principado da Abec;1864 Império Russo
Istambul 28.98 41.01|1840 Império Otomano
Bagdá 44.37 33.31|1840 Império Otomano
Damasco 36.29 33.51|1840 Império Otomano;1869 Império Otomano
Jerusalém 35.22 31.78|1841 Império Otomano
Meca 39.83 21.42|1841 Império Otomano
Riad 46.72 24.69|1841 Emirado de N;1865 Emirado de N
Hail 41.69 27.52|1850 Emirado de Jabal
Sanaa 44.21 15.35|1850 Imamato do I;1840 Imamato do I
Hodeida 42.95 14.8|1845 Tihama;1849 Império Otomano
Áden 45.03 12.8|1840 Áden
Mascate 58.4 23.6|1840 Mascate e O;1869 Mascate e O
Teerã 51.42 35.69|1840 Pérsia
Cabul 69.17 34.53|1840 Afeganistão (Prim;1842 Afeganistão;1869 Afeganistão
Kandahar 65.7 31.61|1840 Afeganistão (Prim;1850 Principado de Can;1855 Afeganistão
Herat 62.2 34.35|1840 Emirado de Herat;1856 Herat (ocupação persa);1857 Emirado de Herat;1863 Afeganistão
Balkh 66.9 36.76|1845 Canatos uzbeques;1850 Afeganistão
Peshawar 71.56 34.01|1840 Império Sikh;1849 Índia (Comp;1858 Índia Britânica
Lahore 74.34 31.55|1840 Império Sikh;1848 Império Sikh;1849 Índia (Comp
Srinagar 74.8 34.08|1840 Império Sikh;1846 Índia (Comp
Jalandhar 75.58 31.33|1845 Império Sikh;1846 Índia (Comp
Karachi 67.01 24.86|1842 Amirados/Índia;1843 Índia (Comp;1858 Índia Britânica
Hyderabad_Sind 68.37 25.39|1842 Amirados;1843 Índia (Comp
Délhi 77.23 28.65|1840 Índia (Comp;1857 Índia (Comp;1858 Índia Britânica
Lucknow 80.95 26.85|1840 Reino de Awadh;1855 Reino de Awadh;1856 Índia (Comp;1857 Norte da Índia;1858 Índia Britânica
Jhansi 78.57 25.45|1857 Norte da Índia;1858 Índia Britânica
Calcutá 88.36 22.57|1857 Índia (Comp;1858 Índia Britânica
Bombaim 72.88 19.08|1840 Índia (Comp
Colombo 79.86 6.93|1840 Ceilão
Katmandu 85.32 27.71|1840 Nepal
Rangum 96.16 16.8|1840 Reino da Birm;1851 Reino da Birm;1852 Pegu;1853 Índia (Comp;1869 Índia Britânica
Mandalay 96.08 21.97|1860 Reino da Birm
Sittwe 92.9 20.15|1840 Índia (Comp
Moulmein 97.63 16.49|1840 Índia (Comp
Bangcoc 100.5 13.75|1840 Sião
Phnom_Penh 104.92 11.56|1840 Camboja (prov;1845 Camboja (vass;1863 Camboja (prot
Siem_Reap 103.86 13.36|1850 Sião
Huế 107.58 16.46|1840 Đại Nam
Saigon 106.69 10.77|1850 Đại Nam;1859 Cochinchina (oc;1862 Cochinchina;1869 Cochinchina
Can_Tho 105.78 10.03|1862 Đại Nam;1867 Cochinchina
Da_Nang 108.21 16.07|1857 Đại Nam;1858 Tourane;1859 Tourane;1860 Đại Nam
Singapura 103.85 1.29|1840 Estabelecimentos;1867 Colônia dos E
Kuching 110.34 1.55|1840 Brunei;1841 Raj;1869 Raj
Jacarta 106.85 -6.2|1840 Índias Orientais
Banda_Aceh 95.32 5.55|1840 Sultanato de Aceh
Singaraja 115.09 -8.11|1845 Reinos de Bali;1850 Índias Orientais
Manila 120.98 14.6|1840 Filipinas
Pequim 116.4 39.9|1840 Império Qing;1860 Império Qing
Nanjing 118.78 32.05|1852 Império Qing;1853 Reino Celestial;1863 Reino Celestial;1864 Império Qing
Suzhou 120.6 31.3|1859 Império Qing;1860 Reino Celestial;1862 Reino Celestial;1863 Império Qing
Hangzhou 120.16 30.27|1860 Império Qing;1861 Reino Celestial;1863 Reino Celestial;1864 Império Qing
Anqing 117.05 30.51|1853 Reino Celestial;1860 Reino Celestial;1861 Império Qing
Xangai 121.47 31.22|1850 Império Qing;1853 Xangai;1855 Império Qing;1862 Império Qing
Wuhan 114.3 30.55|1854 Império Qing;1855 Reino Celestial;1856 Império Qing
Ningbo 121.55 29.88|1841 Ningbo;1842 Império Qing;1861 Reino Celestial;1862 Império Qing
Cantão 113.26 23.13|1840 Império Qing;1857 Cantão;1860 Cantão;1861 Império Qing
Zhoushan 122.1 30.02|1840 Zhoushan;1842 Zhoushan;1846 Império Qing
Hong_Kong 114.16 22.28|1840 Império Qing;1841 Hong Kong;1842 Hong Kong;1869 Hong Kong
Dali 100.21 25.58|1855 Império Qing;1856 Sultanato de Ping;1869 Sultanato de Ping
Kunming 102.72 25.04|1856 Império Qing;1869 Império Qing
Lanzhou 103.83 36.06|1869 Império Qing
Wuzhong 106.2 37.99|1861 Império Qing;1863 Dunganes;1869 Dunganes
Kashgar 75.99 39.47|1863 Império Qing;1865 Yettishar;1869 Yettishar
Ürümqi 87.6 43.8|1863 Império Qing;1864 Dunganes;1869 Dunganes
Khotan 79.93 37.11|1864 Khotan;1867 Yettishar
Ghulja 81.32 43.91|1863 Império Qing;1864 Sultanato de Ili;1869 Sultanato de Ili
Lhasa 91.1 29.65|1850 Império Qing
Blagoveshchensk 127.5 50.28|1857 Império Qing;1858 Império Russo
Vladivostok 131.89 43.12|1857 Império Qing;1858 Região do Uss;1860 Império Russo
Khabarovsk 135.07 48.48|1857 Império Qing;1858 Região do Ussuri
Tashkent 69.24 41.3|1840 Canato de Kokand;1864 Canato de Kokand;1865 Império Russo
Samarcanda 66.96 39.65|1840 Emirado de Bukhara;1867 Emirado de Bukhara;1868 Império Russo
Bucara 64.42 39.77|1840 Emirado de Bukhara;1869 Emirado de Bukhara
Khiva 60.36 41.38|1840 Canato de Khiva;1869 Canato de Khiva
Kokand 70.94 40.53|1840 Canato de Kokand;1869 Canato de Kokand
Almaty 76.95 43.25|1840 Zhuz;1854 Império Russo
Merv 61.83 37.6|1850 Tribos turcomanas;1869 Tribos turcomanas
Tóquio 139.69 35.69|1840 Japão (xog;1868 Império do Japão
Hakodate 140.73 41.77|1850 Ezo;1855 Japão (xog;1868 Ezo (forças;1869 Império do Japão
Naha 127.68 26.21|1850 Reino de Ryukyu
Seul 126.98 37.57|1840 Reino de Joseon
Yuzhno-Sakhalinsk 142.73 46.96|1850 Ainus;1860 Sacalina
Argel 3.06 36.75|1840 Argélia (França);1869 Argélia (França)
Constantina 6.61 36.37|1840 Argélia (França)
Tlemcen -1.31 34.88|1840 Emirado de Abd;1842 Argélia (França)
Mascara 0.14 35.4|1840 Emirado de Abd;1841 Argélia (França)
Tizi_Ouzou 4.05 36.71|1850 Cabília;1857 Argélia (França)
Laghouat 2.88 33.81|1851 Tribos do int;1852 Argélia (França)
Touggourt 6.06 33.1|1853 Tribos do int;1854 Argélia (França)
Tetuão -5.37 35.57|1859 Marrocos;1860 Tetuão;1862 Marrocos
Fez -5.0 34.03|1840 Marrocos
Túnis 10.17 36.8|1840 Beilhique
Trípoli 13.19 32.89|1840 Império Otomano
Murzuq 13.92 25.92|1840 Fezzan;1842 Império Otomano
Cairo 31.24 30.04|1840 Egito (eialete;1867 Quedivato
Cartum 32.53 15.55|1840 Sudão Egípcio
El_Fasher 25.35 13.63|1840 Sultanato de Darfur
Suakin 37.33 19.1|1850 Império Otomano;1866 Sudão Egípcio
Massawa 39.45 15.61|1850 Império Otomano;1866 Massawa
Gondar 37.46 12.6|1840 Abissínia;1869 Abissínia
Ankober 39.73 9.59|1840 Reino de Xoa;1854 Reino de Xoa;1855 Abissínia
Harar 42.12 9.31|1840 Emirado de Harar
Mombaça 39.67 -4.05|1840 Mascate;1856 Sultanato de Z
Zanzibar 39.2 -6.16|1840 Mascate;1856 Sultanato de Z
Kampala 32.58 0.32|1840 Reino de Buganda
Lealui 23.02 -15.23|1850 Reino dos makololos;1864 Reino Lozi
Bulawayo 28.58 -20.15|1841 Reino Ndebele
Luanda 13.23 -8.84|1840 Angola
Lagos 3.39 6.45|1850 Reino de Lagos;1861 Colônia de Lagos
Abomey 1.99 7.18|1850 Reino do Daom
Kumasi -1.62 6.69|1850 Império Axanti
Ségou -6.26 13.43|1840 Império de Ségou;1861 Império Tuculor
Mopti -4.2 14.48|1840 Império de Massina;1862 Império Tuculor
Nioro -9.59 15.23|1850 Reino de Kaarta;1855 Império Tuculor
Saint-Louis -16.45 15.98|1840 Senegal;1869 Senegal
Dakar -17.44 14.69|1850 Reino de Cayor;1857 Senegal
Gabú -14.22 12.28|1850 Reino de Kaabu
Monróvia -10.8 6.31|1840 Commonwealth;1847 Libéria
Harper -7.72 4.4|1845 Maryland;1855 República de Maryland;1857 Libéria
Libreville 9.45 0.39|1842 Povos;1843 Gabão
Cidade_do_Cabo 18.42 -33.92|1840 Colônia do Cabo;1869 Colônia do Cabo
Durban 31.02 -29.86|1840 República de Nat;1843 Colônia de Natal
Pietermaritzburg 30.38 -29.6|1841 República de Nat;1845 Colônia de Natal
Bloemfontein 26.21 -29.12|1845 Transor;1848 Soberania;1854 Estado Livre
Pretória 28.19 -25.75|1845 Transvaal;1860 Transvaal (Rep
Lydenburg 30.45 -25.1|1856 República de Lyd;1860 Transvaal (Rep
Ladybrand 27.46 -29.19|1850 Reino Basoto;1869 Estado Livre
Maseru 27.48 -29.31|1840 Reino Basoto;1868 Basutol
King_Williams_Town 27.39 -32.88|1840 Xhosas;1848 Cafraria;1866 Colônia do Cabo
Ulundi 31.42 -28.33|1840 Reino Zulu;1869 Reino Zulu
Kimberley 24.77 -28.73|1860 Griqual
Antananarivo 47.52 -18.91|1840 Reino Merina
Washington -77.04 38.9|1840 Estados Unidos;1861 Estados Unidos;1864 Estados Unidos
Richmond -77.44 37.54|1860 Estados Unidos;1861 Estados Confed;1864 Estados Confed;1865 Estados Unidos
Nashville -86.78 36.16|1861 Estados Confed;1862 Estados Unidos
Nova_Orleans -90.07 29.95|1861 Estados Confed;1862 Estados Unidos
Vicksburg -90.88 32.35|1862 Estados Confed;1863 Estados Unidos
Atlanta -84.39 33.75|1861 Estados Confed;1864 Estados Confed
Savannah -81.09 32.08|1863 Estados Confed;1864 Estados Unidos
Houston -95.37 29.76|1840 República do Texas;1844 República do Texas;1845 Estados Unidos;1861 Estados Confed;1865 Estados Unidos
San_Antonio -98.49 29.42|1840 República do Texas;1846 Estados Unidos
Corpus_Christi -97.4 27.8|1842 Faixa do N
Santa_Fe -105.94 35.69|1840 México;1846 Novo M;1848 Estados Unidos
San_Francisco -122.42 37.77|1840 México;1846 Alta Calif;1848 Estados Unidos
Los_Angeles -118.24 34.05|1845 México;1848 Estados Unidos
Tucson -110.97 32.22|1850 México;1854 Estados Unidos
Portland -122.68 45.52|1844 Oregon;1846 Estados Unidos
Sitka -135.33 57.05|1840 América Russa;1866 América Russa;1867 Estados Unidos
Victoria_BC -123.37 48.43|1849 Colônia da Ilha;1865 Colônia da Ilha;1866 Colônia da Col
Montreal -73.57 45.5|1840 Alto e Baixo;1841 Província do Can;1867 Canadá
Toronto -79.38 43.65|1841 Província do Can;1867 Canadá
Halifax -63.57 44.65|1840 Nova Esc;1866 Nova Esc;1867 Canadá
Saint_John -66.06 45.27|1866 Nova Bruns;1867 Canadá
St_Johns -52.71 47.56|1840 Terra Nova
Winnipeg -97.14 49.9|1845 Colônia do Rio Verm;1869 Governo Prov
Cidade_do_México -99.13 19.43|1840 México;1847 México (ocup;1848 México;1858 México (governo cons;1860 México;1862 México;1863 México (Reg;1864 Segundo Imp;1867 México
Veracruz -96.13 19.18|1858 México (governo lib;1861 Veracruz;1862 México (ocup;1864 Segundo Imp;1867 México
Monterrey -100.31 25.67|1845 México;1846 México (ocup;1864 Segundo Imp;1866 México (Rep
Chihuahua -106.09 28.64|1864 México (Rep;1865 Segundo Imp;1866 México (Rep
Mérida -89.62 20.97|1840 Yucat;1842 República de Yuc;1848 México;1865 Segundo Imp
Guatemala -90.51 14.63|1840 Guatemala
Quetzaltenango -91.52 14.83|1848 Estado de Los;1850 Guatemala
Belize -88.2 17.5|1840 Assentamento;1862 Honduras Brit
Bluefields -83.76 12.01|1850 Costa dos Mosq;1865 Reserva Mosq
Roatán -86.53 16.33|1851 Honduras/Costa/Ilhas;1855 Ilhas da Ba;1861 Honduras
Rivas -85.83 11.44|1855 Nicar;1856 Rivas;1857 Nicar
Panamá -79.52 8.98|1840 Estado do Istmo;1841 República de Nova;1858 Confederação Gran;1863 Estados Unidos da Col
Bogotá -74.08 4.61|1840 República de Nova;1858 Confederação Gran;1861 Estados Unidos da Col
Caracas -66.9 10.49|1840 Venezuela
Quito -78.52 -0.23|1840 Equador;1859 Equador
Guayaquil -79.89 -2.19|1858 Equador;1859 Guayaquil;1860 Equador
Lima -77.04 -12.05|1840 Peru
Tacna -70.25 -18.01|1840 Peru;1841 Sul do Peru;1842 Peru
La_Paz -68.15 -16.5|1840 Bolívia
Antofagasta -70.4 -23.65|1866 Bolívia/Chile
Santo_Domingo -69.9 18.48|1840 Haiti;1844 República Dom;1861 São Domingos;1864 São Domingos;1865 República Dom
Santiago_RD -70.7 19.45|1862 São Domingos;1863 República Dom;1865 República Dom
Porto_Príncipe -72.34 18.54|1840 Haiti
Rio_de_Janeiro -43.2 -22.9|1840 Império do Brasil
Porto_Alegre -51.23 -30.03|1840 Império do Brasil;1844 Império do Brasil
Bagé -54.1 -31.33|1840 República Rio;1844 República Rio;1845 Império do Brasil
Corumbá -57.65 -19.01|1864 Império do Brasil;1865 Sul de Mato;1867 Sul de Mato;1868 Império do Brasil
Montevidéu -56.17 -34.9|1840 Uruguai;1845 Uruguai (governo da Def;1852 Uruguai
Durazno -56.5 -33.41|1845 Uruguai (governo do Cer;1852 Uruguai
Buenos_Aires -58.38 -34.6|1840 Confederação Arg;1855 Estado de Buenos;1862 Argentina
Corrientes -58.83 -27.47|1840 Corrientes;1842 Confederação Arg;1845 Corrientes
Assunção -57.65 -25.29|1840 Paraguai;1868 Paraguai;1869 Paraguai (governo prov
Humaitá -58.5 -27.07|1867 Paraguai (Guerra;1868 Sul do Paraguai
Santiago -70.65 -33.46|1840 Chile
Temuco -72.6 -38.74|1840 Wallmapu;1869 Wallmapu
Punta_Arenas -70.92 -53.16|1840 Povos fueg;1849 Chile
Sydney 151.21 -33.87|1840 Nova Gales
Melbourne 144.96 -37.81|1840 Nova Gales;1851 Vit/Vict/Colônia de Vit
Brisbane 153.03 -27.47|1850 Nova Gales;1859 Queensland
Adelaide 138.6 -34.93|1840 Austrália Mer
Perth 115.86 -31.95|1840 Austrália Oc
Hobart 147.33 -42.88|1840 Terra de Van/Van/Tasm;1856 Tasm
Auckland 174.76 -36.85|1840 Nova Zel;1869 Nova Zel
Te_Kuiti 175.17 -38.33|1857 Nova Zel;1865 Terra do Rei
Noumea 166.45 -22.27|1850 None;1853 Nova Cal
Honolulu -157.86 21.31|1840 Reino do Hava'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in r.split(';'):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
