"""Prova do bloco 1900-1918: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades32.py [b32-formas.json]"""
import json,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b32-formas.json')); S=[s for s in S if s['y0']<=1918]
for s in S: s['b']=[(min(q[0] for q in p[0])-20,min(q[1] for q in p[0])-20,max(q[0] for q in p[0])+20,max(q[1] for q in p[0])+20) for p in s['p']]
import pickle; E=pickle.load(open('bloco.pkl','rb'))[1]; V={}
def nome(s,y): return next(n for a,b,n in E[s['e']]['nomes'] if a<=y<=b)
def quem(lo,la,y):
    r=None; x,z=lo*100,la*100
    for s in S:
        if s['y0']<=y<=s['y1'] and any(b[0]<x<b[2] and b[1]<z<b[3] and shape({'type':'Polygon','coordinates':p}).buffer(0).distance(Point(x,z))<1.5 for p,b in zip(s['p'],s['b'])): r=nome(s,y)
    if r: return r
    if y not in V: V[y]=comp.atual(y)
    A,u=V[y]; i=int((90-la)*10); j=int((lo+180)*10)
    for d in((0,0),(0,1),(1,0),(0,-1),(-1,0),(1,1),(-1,-1),(1,-1),(-1,1)):
        k=A[i+d[0],j+d[1]]
        if k: return '*'+str(u[k-1][0])
    return '-'
# cidade lon lat | ano: começo do nome esperado (várias possibilidades com /)
T='''Arta 20.99 39.16|1900 Grécia;1911 Grécia;1913 Grécia
Murghab 73.97 38.17|1900 Império Russo;1916 Império Russo
Vryheid 30.79 -27.77|1902 Colônia do Transvaal;1903 Colônia de Natal
Paris 2.35 48.86|1900 França;1914 França;1918 França
Lille 3.06 50.63|1913 França;1914 Norte da França;1917 Norte da França;1918 França
Reims 4.03 49.25|1914 França;1917 França
Estrasburgo 7.75 48.58|1900 Império Alemão;1917 Império Alemão;1918 França
Metz 6.18 49.12|1913 Império Alemão;1918 França
Thann 7.1 47.81|1913 Império Alemão;1914 França;1917 França
Bruxelas 4.35 50.85|1913 Bélgica;1914 Bélgica (ocup;1917 Bélgica (ocup;1918 Bélgica
Veurne 2.66 51.07|1915 Bélgica
Luxemburgo 6.13 49.61|1900 Luxemburgo;1916 Luxemburgo
Berlim 13.4 52.52|1900 Império Alemão;1917 Império Alemão;1918 Alemanha
Aabenraa 9.42 55.04|1900 Império Alemão;1918 Alemanha
Copenhague 12.57 55.68|1900 Dinamarca
Reykjavik -21.9 64.13|1900 Islândia/Dinamarca;1918 Islândia/Reino da Islândia
Oslo 10.75 59.91|1904 Noruega;1905 Noruega
Danzig 18.65 54.35|1900 Império Alemão;1918 Alemanha
Poznań 16.93 52.41|1900 Império Alemão;1917 Império Alemão;1918 Polônia
Breslau 17.03 51.11|1918 Alemanha
Varsóvia 21.01 52.23|1900 Império Russo;1914 Império Russo;1915 Polônia russa;1916 Polônia russa/Reino da Polônia;1918 Polônia
Łódź 19.46 51.76|1913 Império Russo;1914 Polônia russa;1918 Polônia
Lublin 22.57 51.25|1914 Império Russo;1915 Polônia russa
Cracóvia 19.94 50.06|1900 Áustria-Hungria;1914 Áustria-Hungria;1918 Polônia
Lviv 24.03 49.84|1900 Áustria-Hungria;1914 Galícia;1915 Áustria-Hungria;1917 Áustria-Hungria;1918 Polônia
Ternopil 25.6 49.55|1914 Galícia;1915 Galícia;1916 Galícia;1917 Áustria-Hungria;1918 República Popular da Ucrânia Oc
Czernowitz 25.94 48.29|1900 Áustria-Hungria;1914 Galícia;1916 Galícia;1917 Áustria-Hungria;1918 Romênia
Praga 14.42 50.08|1900 Áustria-Hungria;1918 Tchecoslováquia
Bratislava 17.11 48.15|1917 Áustria-Hungria;1918 Hungria
Budapeste 19.04 47.5|1900 Áustria-Hungria;1918 Hungria
Viena 16.37 48.21|1900 Áustria-Hungria;1918 Áustria Alemã
Zagreb 15.98 45.81|1900 Áustria-Hungria;1918 Reino dos S
Sarajevo 18.41 43.86|1900 Bósnia;1907 Bósnia;1909 Áustria-Hungria;1918 Reino dos S
Trieste 13.77 45.65|1900 Áustria-Hungria;1917 Áustria-Hungria;1918 Trentino
Trento 11.12 46.07|1917 Áustria-Hungria;1918 Trentino
Gorizia 13.62 45.94|1914 Áustria-Hungria;1916 Áreas;1917 Áustria-Hungria;1918 Trentino
Udine 13.23 46.06|1914 Reino da Itália;1917 Friul;1918 Reino da Itália
Veneza 12.33 45.44|1917 Reino da Itália
Zadar 15.23 44.12|1917 Áustria-Hungria;1918 Dalmácia
Fiume 14.44 45.33|1900 Áustria-Hungria;1918 Fiume
Timișoara 21.23 45.75|1917 Áustria-Hungria;1918 Banato
Cluj 23.59 46.77|1900 Áustria-Hungria;1918 Romênia
Sibiu 24.15 45.8|1918 Romênia
Oradea 21.93 47.05|1918 Hungria
Košice 21.26 48.72|1917 Áustria-Hungria;1918 Tchecoslováquia/Hungria
Pécs 18.23 46.07|1917 Áustria-Hungria;1918 Baranya
Bucareste 26.1 44.43|1900 Romênia;1916 Romênia (ocup;1917 Romênia (ocup;1918 Romênia
Iași 27.59 47.16|1916 Romênia;1917 Romênia
Constança 28.65 44.18|1915 Romênia;1916 Romênia (ocup;1918 Romênia
Silistra 27.25 43.95|1900 Bulgária/Principado;1912 Bulgária;1913 Romênia;1915 Romênia;1916 Dobruja do Sul;1918 Romênia/Dobruja
Chișinău 28.86 47.01|1900 Império Russo;1916 Império Russo;1917 República Democrática da Mold/República Popular da Mold/Moldá/Rússia/Rep;1918 Romênia
Sófia 23.32 42.7|1900 Principado da Bulgária/Bulgária;1908 Bulgária;1918 Bulgária
Plovdiv 24.75 42.14|1908 Bulgária
Belgrado 20.46 44.82|1900 Sérvia;1914 Sérvia;1915 Sérvia (ocup;1918 Reino dos S
Niš 21.9 43.32|1914 Sérvia;1915 Sérvia e Mac;1917 Sérvia e Mac
Skopje 21.43 42.0|1900 Império Otomano;1911 Império Otomano;1912 Sérvia;1915 Sérvia e Mac
Bitola 21.33 41.03|1912 Sérvia;1915 Sérvia e Mac;1916 Monastir;1918 Reino dos S
Cetinje 18.92 42.39|1900 Montenegro/Principado de Mont;1914 Reino de Mont/Montenegro;1916 Montenegro (ocup;1918 Reino dos S
Tessalônica 22.94 40.64|1900 Império Otomano;1911 Império Otomano;1912 Grécia;1916 Grécia (Gov;1918 Grécia
Kavala 24.4 40.94|1911 Império Otomano;1912 Bulgária;1913 Grécia;1916 Macedônia Or;1918 Grécia
Alexandroupoli 25.87 40.85|1911 Império Otomano;1912 Bulgária;1913 Bulgária;1918 Bulgária
Janina 20.85 39.66|1912 Império Otomano;1913 Grécia
Atenas 23.73 37.98|1900 Grécia;1916 Grécia
Heraclião 25.13 35.34|1900 Estado de Creta;1911 Estado de Creta;1912 Grécia/Estado;1913 Grécia
Samos 26.8 37.75|1900 Principado de Samos;1911 Principado de Samos;1913 Grécia
Lesbos 26.4 39.1|1911 Império Otomano;1912 Grécia
Rodes 28.2 36.4|1911 Império Otomano;1912 Dodecaneso;1918 Dodecaneso
Tirana 19.82 41.33|1911 Império Otomano;1912 Albânia (ocup;1913 Albânia;1914 Principado;1916 Albânia (ocupação austro;1918 Albânia (ocupação it
Vlorë 19.49 40.47|1912 Albânia;1914 Albânia (ocupação it;1917 Albânia (ocupação it
Gjirokastër 20.14 40.08|1914 Epiro;1915 Epiro;1916 Albânia (ocupação it
Korçë 20.78 40.62|1912 Epiro;1914 Epiro;1916 Korçë;1918 Korçë
Shkodër 19.51 42.07|1912 Império Otomano;1913 Albânia;1916 Albânia (ocupação aus
Edirne 26.56 41.68|1911 Império Otomano;1912 Império Otomano;1913 Império Otomano;1918 Império Otomano
Kırklareli 27.22 41.73|1912 Trácia Or;1913 Império Otomano
Istambul 28.98 41.02|1900 Império Otomano;1912 Império Otomano;1917 Império Otomano;1918 Constantinopla
Ancara 32.86 39.93|1900 Império Otomano;1918 Império Otomano
Adana 35.32 37.0|1917 Império Otomano;1918 Cilícia
Erzurum 41.27 39.9|1915 Império Otomano;1916 Anatólia Or;1917 Anatólia Or;1918 Império Otomano
Trebizonda 39.73 41.0|1915 Império Otomano;1916 Anatólia Or;1917 Anatólia Or;1918 Império Otomano
Van 43.38 38.49|1914 Império Otomano;1916 Anatólia Or;1918 Império Otomano
Kars 43.1 40.6|1900 Império Russo;1914 Império Russo;1918 Império Otomano/República
Batumi 41.64 41.65|1900 Império Russo;1916 Império Russo;1918 Batum
Tbilisi 44.79 41.72|1900 Império Russo;1917 Transcaucásia;1918 Geórgia
Erevan 44.51 40.18|1917 Transcaucásia;1918 Armênia
Baku 49.87 40.38|1900 Império Russo;1917 Transcaucásia/Rússia;1918 Azerbaijão
Damasco 36.3 33.51|1900 Império Otomano;1917 Império Otomano;1918 Síria
Beirute 35.5 33.89|1917 Império Otomano;1918 Líbano
Jerusalém 35.22 31.78|1900 Império Otomano;1916 Império Otomano;1917 Palestina;1918 Palestina
Nablus 35.26 32.22|1917 Império Otomano;1918 Palestina
Bagdá 44.36 33.31|1916 Império Otomano;1917 Mesopotâmia;1918 Mesopotâmia
Basra 47.78 30.51|1900 Império Otomano;1913 Império Otomano;1914 Mesopotâmia;1918 Mesopotâmia
Mossul 43.12 36.34|1917 Império Otomano;1918 Mesopotâmia
Meca 39.83 21.42|1900 Império Otomano;1915 Império Otomano;1916 Reino de Hejaz;1918 Reino de Hejaz
Medina 39.61 24.47|1916 Império Otomano;1917 Império Otomano;1918 Império Otomano
Riad 46.72 24.63|1900 Emirado de Jabal;1901 Emirado de Jabal;1902 Emirado de Riad;1912 Emirado de Riad;1913 Emirado de Nég
Hail 41.69 27.52|1900 Emirado de Jabal;1918 Emirado de Jabal
Buraidah 43.97 26.33|1905 Emirado de Jabal/Império Otomano/Emirado de Riad;1907 Emirado de Jabal/Emirado de Riad;1910 Emirado de Riad
Hofuf 49.58 25.36|1900 Império Otomano;1912 Império Otomano;1913 Emirado de Nég
Kuwait 47.98 29.37|1900 Kuwait;1914 Kuwait
Doha 51.53 25.29|1900 Catar;1916 Catar (prot
Sanaa 44.21 15.35|1900 Império Otomano;1917 Império Otomano;1918 Reino Mut/Iêmen/Império
Jizan 42.55 16.89|1905 Império Otomano;1914 Emirado Idr
Áden 45.03 12.79|1900 Áden
Mascate 58.4 23.6|1900 Mascate
Nizwa 57.53 22.93|1912 Mascate;1913 Imamato;1918 Imamato
Teerã 51.42 35.7|1900 Pérsia;1918 Pérsia
Cabul 69.17 34.53|1900 Afeganistão
São Petersburgo 30.32 59.94|1900 Império Russo;1916 Império Russo;1917 Rússia Sov;1918 Rússia Sov
Moscou 37.62 55.76|1900 Império Russo;1917 Rússia Sov;1918 Rússia Sov
Helsinque 24.94 60.17|1900 Grão;1916 Grão;1917 Finlândia;1918 Finlândia
Riga 24.11 56.95|1916 Império Russo;1917 Letônia (ocup;1918 Letônia/Ober
Liepāja 21.01 56.51|1914 Império Russo;1915 Letônia (ocup;1918 Letônia/Ober
Tallinn 24.75 59.44|1916 Império Russo;1917 Estônia/Rússia/República;1918 Estônia
Kuressaare 22.5 58.25|1916 Império Russo;1917 Ilhas;1918 Estônia
Vilnius 25.28 54.69|1914 Império Russo;1915 Lituânia (ocup;1917 Lituânia (ocup;1918 Ober/Lituânia
Kaunas 23.9 54.9|1914 Império Russo;1915 Lituânia (ocup
Minsk 27.56 53.9|1916 Império Russo;1917 Rússia Sov/Bielo;1918 Rússia Sov/Rep/Bielo
Brest 23.7 52.1|1914 Império Russo;1915 Bielorrússia oc;1917 Bielorrússia oc
Lutsk 25.33 50.75|1914 Império Russo;1915 Volínia;1916 Império Russo
Kiev 30.52 50.45|1900 Império Russo;1916 Império Russo;1917 República Popular;1918 Ucrânia/República Popular
Kharkiv 36.23 49.99|1916 Império Russo;1917 República/Rússia;1918 Ucrânia/Rep/Rússia
Odessa 30.73 46.48|1916 Império Russo;1918 Odessa
Simferopol 34.1 44.95|1916 Império Russo;1917 Crimeia (Rep;1918 Crimeia (Gov
Rostov 39.7 47.23|1916 Império Russo;1917 Don;1918 Sul
Ekaterinodar 38.98 45.04|1916 Império Russo;1917 Kuban;1918 Sul
Orenburg 55.1 51.77|1916 Império Russo;1917 Orenburg;1918 Sib/Rússia
Omsk 73.37 54.99|1916 Império Russo;1917 Rússia Sov;1918 Sibéria
Vladivostok 131.89 43.12|1900 Império Russo;1917 Rússia Sov;1918 Sibéria
Arkhangelsk 40.54 64.54|1917 Rússia Sov;1918 Norte
Perm 56.25 58.01|1918 Sibéria
Ufa 55.97 54.74|1918 Rússia Sov
Samara 50.15 53.2|1918 Rússia Sov
Tashkent 69.24 41.3|1900 Império Russo;1917 Rússia;1918 Rússia/Rep
Asgabate 58.38 37.95|1900 Império Russo;1918 Transcáspia
Bukhara 64.42 39.77|1900 Emirado de Bukhara;1918 Emirado de Bukhara
Khiva 60.36 41.38|1900 Canato;1918 Canato
Merv 61.83 37.6|1900 Império Russo;1918 Transcáspia
Turtkul 61.0 41.55|1900 Império Russo
Krasnovodsk 53.0 40.02|1900 Império Russo;1918 Transcáspia
Peja 20.29 42.66|1911 Império Otomano;1912 Reino de Mont;1915 Reino de Mont;1916 Montenegro (ocup;1918 Reino dos S
Trat 102.5 12.24|1903 Sião;1905 Camboja;1907 Sião
Yei 30.68 4.09|1905 Estado Livre;1909 Congo;1910 Sudão
Muş 41.49 38.73|1915 Império Oto;1916 Anatólia;1917 Império Oto
Pequim 116.4 39.9|1900 Zhili;1901 Império Qing;1911 Império Qing;1912 República da China;1918 República da China
Tianjin 117.2 39.12|1900 Zhili;1901 Tianjin;1902 Império Qing
Xangai 121.47 31.23|1900 Império Qing;1910 Império Qing;1911 China (prov;1912 República da China
Nanquim 118.8 32.06|1911 China (prov;1912 República
Wuhan 114.3 30.59|1911 China (prov/Império Qing
Cantão 113.26 23.13|1910 Império Qing;1911 China (prov;1916 República;1917 China (gov;1918 China (gov
Kunming 102.7 25.04|1911 China (prov;1914 República;1915 Yunnan;1916 República;1917 China (gov
Chengdu 104.07 30.57|1911 China (prov
Jinan 117.0 36.65|1911 Império Qing;1917 República
Qingdao 120.38 36.07|1900 Baía de Jiaozhou (arr;1913 Baía de Jiaozhou (arr;1914 Baía de Jiaozhou (ocup;1918 Baía de Jiaozhou (ocup
Weihai 122.12 37.51|1900 Weihaiwei
Zhanjiang 110.4 21.2|1900 Guangzhouwan
Dalian 121.6 38.92|1900 Port Arthur;1903 Port Arthur;1905 Kwantung;1918 Kwantung
Harbin 126.63 45.75|1900 Manchúria (ocupação r;1903 Manchúria (ocupação r;1905 Manchúria (ocupação r;1907 Império Qing;1912 República
Shenyang 123.43 41.8|1900 Manchúria (ocupação r;1904 Manchúria (ocupação r;1905 Manchúria (ocupação j;1907 Império Qing
Dandong 124.38 40.13|1903 Manchúria (ocupação r;1904 Manchúria (ocupação j
Hong Kong 114.16 22.28|1900 Hong Kong
Taipei 121.56 25.03|1900 Taiwan
Seul 126.98 37.57|1900 Império Coreano;1904 Império Coreano;1909 Império Coreano;1910 Coreia (Jap
Tóquio 139.69 35.69|1900 Império do Japão
Yuzhno-Sakhalinsk 142.74 46.96|1900 Império Russo;1904 Império Russo;1905 Império do Japão/Karafuto;1918 Império do Japão/Karafuto
Ulan Bator 106.9 47.92|1900 Império Qing;1910 Império Qing;1911 Mongólia;1918 Mongólia
Kyzyl 94.45 51.72|1911 Império Qing/Uriankhai/Rep;1914 Uriankhai;1917 Uriankhai/Rep
Lhasa 91.13 29.65|1900 Tibete/Império Qing;1911 Império Qing/Tibete;1912 Tibete;1918 Tibete
Chamdo 97.17 31.14|1917 República da China;1918 Tibete/República
Ürümqi 87.62 43.83|1900 Império Qing;1913 Xinjiang
Hanói 105.85 21.03|1900 Tonquim;1918 Tonquim
Hue 107.59 16.46|1900 Aname
Saigon 106.7 10.78|1900 Cochinchina
Phnom Penh 104.92 11.56|1900 Camboja
Siem Reap 103.86 13.36|1900 Sião;1906 Sião;1907 Camboja
Battambang 103.2 13.1|1906 Sião;1907 Camboja
Luang Prabang 102.14 19.89|1900 Laos/Sião
Champasak 105.88 14.9|1900 Sião;1904 Laos
Bangkok 100.5 13.76|1900 Sião
Alor Setar 100.37 6.12|1900 Sião/Kedah, Perlis;1908 Sião/Kedah, Perlis;1909 Kedah
Kota Bharu 102.24 6.13|1908 Sião/Kedah, Perlis;1909 Kelantan
Kuala Terengganu 103.14 5.33|1908 Sião/Kedah, Perlis;1909 Terengganu
Kuala Lumpur 101.69 3.14|1900 Estados Malaios
Singapura 103.82 1.35|1900 Colônia dos E
Johor Bahru 103.75 1.52|1900 Johor
Kuching 110.34 1.55|1900 Sarawak
Kota Kinabalu 116.08 5.97|1900 Bornéu do Norte
Jacarta 106.85 -6.2|1900 Índias Orientais
Denpasar 115.22 -8.65|1900 Reinos de Bali;1905 Reinos de Bali;1906 Índias Orientais
Singaraja 115.09 -8.11|1900 Índias Orientais
Díli 125.57 -8.56|1900 Timor
Manila 120.98 14.6|1900 Filipinas
Yangon 96.16 16.8|1900 Índia Brit
Délhi 77.21 28.61|1900 Índia Brit
Karachi 67.01 24.86|1900 Índia Brit
Quetta 67.0 30.2|1900 Índia Brit
Goa 73.83 15.5|1900 Goa
Pondicherry 79.82 11.93|1900 Índia Francesa
Katmandu 85.32 27.7|1900 Nepal
Gangtok 88.61 27.33|1900 Índia Brit/Sikkim
Colombo 79.86 6.93|1900 Ceilão
Port Moresby 147.18 -9.44|1900 Nova Guiné Brit;1905 Nova Guiné Brit;1906 Papua
Lae 146.98 -6.72|1900 Nova Guiné Alemã;1913 Nova Guiné Alemã;1914 Nova Guiné Alemã (ocup
Rabaul 152.17 -4.2|1913 Nova Guiné Alemã;1914 Nova Guiné Alemã (ocup
Buka 154.65 -5.3|1900 Nova Guiné Alemã
Apia -171.75 -13.83|1900 Samoa Alemã;1914 Samoa (ocup
Sydney 151.2 -33.87|1900 Nova Gales;1901 Austrália
Perth 115.86 -31.95|1900 Austrália Oc;1901 Austrália
Auckland 174.76 -36.85|1900 Nova Zel;1907 Domínio da Nova
Cairo 31.24 30.04|1900 Quedivato;1913 Quedivato;1914 Sultanato do Egito
El Arish 33.8 31.13|1913 Quedivato;1914 Sinai;1915 Sinai;1916 Sultanato do Egito
Cartum 32.53 15.5|1900 Sudão
El Fasher 25.35 13.63|1900 Sultanato de Darfur;1915 Sultanato de Darfur;1916 Sudão
Lado 31.6 5.0|1909 Estado Livre/Congo;1910 Sudão
Trípoli 13.19 32.89|1910 Império Otomano;1911 Costa;1912 Tripolitânia;1918 Tripolitânia
Bengasi 20.07 32.12|1910 Império Otomano;1911 Costa;1912 Cirenaica
Sabha 14.43 27.04|1911 Império Otomano;1913 Interior;1914 Tripolitânia/Interior;1916 Interior
Tunis 10.18 36.8|1900 Tunísia
Argel 3.06 36.75|1900 Argélia
Fez -5.0 34.03|1900 Marrocos;1910 Marrocos;1912 Marrocos (prot
Casablanca -7.6 33.57|1906 Marrocos;1907 Marrocos (ocupação fr;1912 Marrocos (prot
Oujda -1.91 34.68|1906 Marrocos;1907 Marrocos (ocupação fr
Tetuão -5.37 35.57|1911 Marrocos;1913 Marrocos (protetorado es
Tânger -5.8 35.77|1911 Marrocos;1913 Marrocos/Tânger/Zona
Tarfaya -12.92 27.94|1911 Marrocos;1916 Cabo Juby
Dakhla -15.93 23.7|1900 Rio de Oro
Atar -13.05 20.52|1900 Emirado de Adrar;1908 Emirado de Adrar;1909 África Oc
Dacar -17.45 14.69|1900 África Oc
Agadez 7.99 16.97|1900 Tuaregues;1904 África Oc
Accra -0.2 5.56|1900 Costa do Ouro
Kumasi -1.62 6.69|1900 Axanti/Costa;1902 Costa do Ouro
Lomé 1.21 6.13|1900 Togolândia;1914 Togolândia (ocup
Lagos 3.39 6.45|1900 Colônia de Lagos;1905 Colônia de Lagos;1906 Nigéria do Sul;1913 Nigéria do Sul;1914 Nigéria
Sokoto 5.24 13.06|1900 Califado;1902 Califado;1903 Nigéria do Norte;1914 Nigéria
Kano 8.52 12.0|1900 Califado;1902 Califado;1903 Nigéria do Norte
Maiduguri 13.15 11.83|1900 Império;1902 Nigéria do Norte
Calabar 8.32 4.95|1900 Nigéria do Sul
Ikom 8.71 5.96|1902 Nigéria do Sul
Douala 9.7 4.05|1900 Camarões Al;1914 Camarões (ocup;1918 Camarões (ocup
Yaundé 11.52 3.87|1914 Camarões Al;1915 Camarões Al;1916 Camarões (ocup
Brazzaville 15.28 -4.27|1900 Congo Fr;1910 África Eq
Abéché 20.83 13.83|1900 Sultanato de Wadai;1908 Sultanato de Wadai;1909 Congo Fr
Faya 19.1 17.93|1900 Toubou;1912 Toubou;1913 África Eq
Kinshasa 15.31 -4.32|1900 Estado Livre;1907 Estado Livre;1908 Congo Belga
Luanda 13.23 -8.84|1900 Angola
Windhoek 17.08 -22.56|1900 Sudoeste Africano Al;1914 Sudoeste Africano Al;1915 Sudoeste Africano (ocup
Pretória 28.19 -25.75|1900 Transvaal (G;1902 Colônia do Tr;1910 União
Bloemfontein 26.21 -29.12|1900 Estado Livre de Or;1902 Colônia do Rio;1910 União
Cidade do Cabo 18.42 -33.92|1900 Colônia do Cabo;1910 União
Durban 31.02 -29.86|1900 Colônia de Natal;1910 União
Maseru 27.48 -29.31|1900 Basutolândia
Harare 31.05 -17.83|1900 Rodésia do Sul;1918 Rodésia do Sul
Livingstone 25.86 -17.85|1900 Rodésia do Nor;1911 Rodésia do Norte
Kasama 31.18 -10.21|1900 Rodésia do Nordeste;1911 Rodésia do Norte
Lealui 23.0 -15.2|1900 Rodésia do Noroeste
Kalabo 22.5 -15.0|1900 Barotseland/Rodésia do Noroeste;1905 Rodésia
Blantyre 35.0 -15.79|1900 África Central;1907 Niassa
Maputo 32.57 -25.97|1900 Moçambique
Quionga 40.4 -10.6|1900 África Oriental Al;1916 Moçambique;1918 Moçambique
Dar es Salaam 39.28 -6.8|1900 África Oriental Al;1915 África Oriental Al;1916 África Oriental Alemã (ocup;1917 África Oriental Alemã (ocup
Tabora 32.8 -5.02|1915 África Oriental Al;1916 Tabora;1917 África Oriental Alemã (ocup
Mahenge 36.7 -8.68|1916 África Oriental Al
Kigali 30.06 -1.95|1900 África Oriental Al;1916 Ruanda
Nairóbi 36.82 -1.29|1900 África Oriental Brit
Kisumu 34.75 -0.1|1900 Uganda;1902 África Oriental Brit
Kampala 32.58 0.32|1900 Uganda
Kismayo 42.55 -0.36|1900 África Oriental Brit
Mogadíscio 45.34 2.05|1900 Somália It
Hobyo 48.53 5.35|1900 Sultanato de Hobyo
Bosaso 49.18 11.28|1900 Sultanato dos Maj
Eyl 49.85 7.98|1904 Sultanato dos Maj;1905 Estado Dervixe;1908 Estado Dervixe
Taleh 48.42 9.15|1908 Somalilândia;1912 Estado Dervixe;1918 Estado Dervixe
Berbera 45.02 10.44|1900 Somalilândia Brit;1918 Somalilândia Brit
Adis Abeba 38.75 9.03|1900 Abissínia
Asmara 38.93 15.33|1900 Eritreia
Antananarivo 47.52 -18.91|1900 Madagascar
Washington -77.04 38.9|1900 Estados Unidos
Ottawa -75.7 45.42|1900 Canadá
St. John's -52.71 47.56|1900 Terra Nova;1907 Domínio da Terra
Cidade do México -99.13 19.43|1900 México;1913 México;1914 México (Conv;1915 México
Veracruz -96.13 19.17|1913 México;1914 México (const
Monterrey -100.31 25.67|1913 México;1914 México (const
Cuernavaca -99.23 18.92|1914 México (Conv;1915 Morelos;1916 Morelos
Felipe Carrillo Puerto -88.05 19.58|1900 Chan;1901 México
Havana -82.37 23.11|1900 Cuba (ocup;1902 Cuba;1906 Cuba (ocup;1909 Cuba
Porto Príncipe -72.34 18.55|1914 Haiti;1915 Haiti (ocup
Santo Domingo -69.9 18.49|1915 República Dom;1916 República Dom
Cidade do Panamá -79.52 8.98|1902 Colômbia;1903 Panamá
Balboa -79.57 8.96|1904 Zona do Canal
Bogotá -74.07 4.71|1900 Colômbia
La Chorrera -73.02 -0.75|1905 Colômbia/kòr;1910 Putumayo
Leticia -69.94 -4.2|1900 Peru;1918 Peru
Iquitos -73.25 -3.75|1900 Peru/Maynas
Caracas -66.9 10.49|1900 Venezuela
Rio Branco -67.81 -9.97|1900 Acre;1902 Acre (rev;1903 Brasil
Lima -77.04 -12.05|1900 Peru
Arica -70.32 -18.48|1900 Tacna;1918 Tacna
Antofagasta -70.4 -23.65|1900 Litoral;1903 Litoral;1904 Chile
La Paz -68.15 -16.5|1900 Bolívia
Assunção -57.5 -25.3|1900 Paraguai
Mariscal Estigarribia -60.6 -22.03|1900 Chaco
Rio de Janeiro -43.2 -22.9|1900 Brasil
Buenos Aires -58.38 -34.6|1900 Argentina
Ushuaia -68.3 -54.8|1900 Argentina
Punta Arenas -70.91 -53.16|1900 Chile
Caiena -52.33 4.92|1900 Guiana Fr
Macapá -51.07 0.03|1900 Brasil
Boa Vista -60.67 2.82|1900 Brasil'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in r.split(';'):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
