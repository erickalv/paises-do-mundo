"""Prova do bloco 1919-1945: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades31.py [b31-formas.json]"""
import json,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b31-formas.json')); S=[s for s in S if s['y0']<=1945]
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
T='''Paris 2.35 48.86|1919 França;1940 França (norte;1943 França de Vichy (ocupada pela Alemanha);1944 França (Gov
Vichy 3.43 46.13|1940 França de Vichy;1943 França (norte/França de Vichy
Lyon 4.84 45.76|1941 França de Vichy;1944 França (Gov
Nice 7.26 43.7|1941 França de Vichy;1942 França (ocupação italiana;1943 França de Vichy/França (norte;1944 França (Gov
Menton 7.5 43.78|1940 França (ocupação italiana;1942 França (ocupação italiana
Lille 3.06 50.63|1939 França;1940 Nord e;1943 Nord e;1944 França (Gov
Estrasburgo 7.75 48.58|1919 França;1939 França;1941 Alsácia;1944 França (Gov
Colmar 7.36 48.08|1941 Alsácia;1944 Bolsões/Alemanha
Metz 6.18 49.12|1919 França;1942 Alsácia;1944 França (Gov
Saint-Nazaire -2.21 47.28|1944 Bolsões
Brest-FR -4.49 48.39|1944 França (Gov
Bruxelas 4.35 50.85|1941 Bélgica (ocup;1944 Bélgica
Eupen 6.03 50.63|1919 Bélgica;1920 Bélgica;1941 Alemanha
Luxemburgo 6.13 49.61|1939 Luxemburgo;1942 Alemanha/Luxemburgo
Bastogne 5.72 50.0|1944 Bélgica
Amsterdã 4.9 52.37|1939 Países Baixos;1944 Países Baixos (ocup
Eindhoven 5.48 51.44|1943 Países Baixos (ocup;1944 Sul dos
Aachen 6.08 50.78|1943 Alemanha;1944 Aachen
Colônia 6.96 50.94|1944 Alemanha;1945 Alemanha (zona britânica
Saarbrücken 7.0 49.23|1919 Alemanha/Território da Bacia/Sarre;1925 Sarre/Território;1934 Sarre/Território;1935 Alemanha;1945 Alemanha (zona francesa
Flensburg 9.44 54.78|1919 Alemanha;1920 Alemanha
Aabenraa 9.42 55.04|1919 Alemanha;1920 Dinamarca;1942 Dinamarca
Danzig 18.65 54.35|1919 Alemanha;1920 Cidade Livre;1938 Cidade Livre;1939 Alemanha;1945 Polônia
Memel 21.14 55.71|1919 Alemanha;1920 Território de Memel;1923 Lituânia;1938 Lituânia;1939 Alemanha;1945 União
Königsberg 20.5 54.71|1930 Alemanha;1944 Alemanha;1945 União
Poznań 16.93 52.41|1919 Polônia;1938 Polônia;1939 Terras/Alemanha;1944 Terras/Alemanha;1945 Polônia
Katowice 19.02 50.26|1919 Alemanha;1920 Alta;1921 Alta;1922 Polônia;1939 Terras/Alemanha
Breslau 17.03 51.11|1938 Alemanha;1944 Alemanha;1945 Polônia
Stettin 14.55 53.43|1944 Alemanha;1945 Polônia
Varsóvia 21.01 52.23|1919 Polônia;1939 Governo;1943 Governo;1944 Governo;1945 Polônia
Lublin 22.57 51.25|1919 Polônia;1941 Governo;1944 Polônia (Gov
Lwów 24.03 49.84|1919 Polônia;1938 Polônia;1939 União;1941 Governo;1944 União
Wilno 25.28 54.69|1920 Lituânia Central;1922 Polônia;1938 Polônia;1939 Lituânia;1940 União;1942 Lituânia (ocup;1944 União
Brest-Litovsk 23.7 52.1|1921 Polônia;1938 Polônia;1939 União;1944 União
Białystok 23.16 53.13|1938 Polônia;1939 União;1942 Distrito;1944 Polônia;1945 Polônia
Kaunas 23.9 54.9|1919 Lituânia;1939 Lituânia;1940 União;1941 Lituânia (ocup;1944 União
Riga 24.11 56.95|1919 Letônia;1940 União;1943 Letônia (ocup;1944 União
Daugavpils 26.52 55.87|1919 Letgália;1920 Letônia
Liepāja 21.01 56.51|1944 Bolsão;1945 União
Tallinn 24.75 59.44|1919 Estônia;1940 União;1943 Estônia (ocup;1944 União
Narva 28.19 59.38|1920 Estônia;1944 União
Petseri 27.61 57.81|1921 Estônia;1938 Estônia;1945 União
Leningrado 30.31 59.94|1930 União;1942 União;1943 União
Viborg 28.75 60.71|1919 Finlândia;1939 Finlândia;1940 União;1942 Finlândia;1944 União
Petrozavodsk 34.35 61.79|1940 União;1941 Carélia Oriental;1943 Carélia Oriental;1944 União
Petsamo 31.17 69.55|1919 Norte da R;1920 Finlândia;1943 Finlândia;1944 União
Hanko 22.97 59.82|1939 Finlândia
Helsinque 24.94 60.17|1919 Finlândia;1945 Finlândia
Minsk 27.56 53.9|1919 Polônia (terras;1920 Bielorrússia;1930 União;1942 Bielorrússia soviética (ocup;1944 União
Smolensk 32.05 54.78|1919 Rússia;1941 Rússia soviética (ocup;1942 Rússia soviética (ocup;1943 União
Kiev 30.52 50.45|1919 Ucrânia/Rússia;1921 Ucrânia soviética;1941 Ucrânia soviética (ocup;1942 Ucrânia soviética (ocup;1943 União
Carcóvia 36.25 50.0|1941 Ucrânia soviética (ocup;1942 Ucrânia soviética (ocup;1943 União
Odessa 30.73 46.48|1919 Sul da R;1941 Transnístria;1943 Transnístria;1944 União
Sebastopol 33.52 44.6|1919 Sul da R;1920 Rússia/Ucrânia;1941 União;1942 Rússia/Ucrânia soviética (ocup;1943 Rússia/Ucrânia soviética (ocup;1944 União
Moscou 37.62 55.76|1919 Rússia S;1922 União;1941 União
Rostov 39.71 47.24|1919 Sul da R;1920 Rússia S;1941 União;1942 Rússia soviética (ocup;1943 União
Stalingrado 44.5 48.7|1942 União/Rússia
Krasnodar 38.98 45.04|1919 Sul da R;1942 Rússia soviética (ocup;1943 União
Arcangel 40.52 64.54|1919 Norte da R;1920 Rússia S
Omsk 73.37 54.99|1919 Rússia S;1922 União
Vladivostok 131.89 43.12|1919 Sibéria;1920 República do Ext/Rússia;1921 Governo Prov;1922 União
Chita 113.5 52.03|1920 República do Ext;1921 República do Ext;1922 União
Alexandrovsk-Sac 142.16 50.9|1920 Sacalina;1924 Sacalina;1925 União
Toyohara 142.73 46.96|1930 Império do Japão;1944 Império do Japão;1945 União
Kyzyl 94.45 51.72|1922 Tuva/República Popular;1943 Tuva/República Popular;1944 União
Tiflis 44.79 41.72|1919 Geórgia;1920 Geórgia;1921 Geórgia/Rússia;1922 União
Baku 49.87 40.41|1919 Azerbaijão;1920 Azerbaijão soviético;1922 União
Erevã 44.51 40.18|1919 Armênia;1920 Armênia;1922 União
Kars 43.09 40.6|1919 Armênia;1920 Turquia;1938 Turquia
Batumi 41.64 41.65|1920 Geórgia;1922 União
Bukhara 64.42 39.77|1919 Emirado;1920 República Popular Soviética de Bukhara;1924 União
Khiva 60.36 41.38|1919 Canato;1920 República Popular Soviética de Cor;1924 União
Bucareste 26.1 44.43|1919 Romênia;1944 Romênia
Chișinău 28.86 47.01|1919 Romênia;1940 União;1942 Romênia;1944 União
Cernăuți 25.94 48.29|1919 Romênia;1940 União;1943 Romênia;1944 União
Cluj 23.59 46.77|1919 Romênia;1939 Romênia;1940 Hungria;1943 Hungria;1944 Transilvânia;1945 Romênia
Silistra 27.26 44.12|1919 Romênia/Bulgária;1939 Romênia;1940 Bulgária;1945 Bulgária
Budapeste 19.04 47.5|1919 Hungria;1944 Hungria
Pécs 18.23 46.08|1919 Baranya;1920 Baranya;1921 Hungria
Debrecen 21.63 47.53|1919 Leste da H;1920 Hungria;1944 Hungria (ocup
Sopron 16.6 47.68|1919 Hungria;1921 Hungria;1938 Hungria
Eisenstadt 16.52 47.85|1919 Hungria;1920 Hungria;1921 Áustria;1939 Alemanha
Viena 16.37 48.21|1919 Áustria;1937 Áustria;1938 Alemanha;1945 Viena
Innsbruck 11.39 47.27|1930 Áustria;1943 Alemanha;1945 Áustria (zona francesa
Bolzano 11.35 46.5|1919 Trentino;1920 Reino;1943 Zona de Operações dos Pré;1945 Itália
Praga 14.42 50.08|1919 Tchecoslováquia;1938 Tchecoslováquia;1939 Protetorado;1944 Protetorado;1945 Tchecoslováquia
Karlsbad 12.87 50.23|1937 Tchecoslováquia;1938 Alemanha;1944 Alemanha;1945 Tchecoslováquia
Bratislava 17.11 48.15|1919 Tchecoslováquia;1938 Tchecoslováquia;1939 Eslováquia;1944 Eslováquia;1945 Tchecoslováquia
Košice 21.26 48.72|1937 Tchecoslováquia;1938 Hungria;1943 Hungria;1945 Tchecoslováquia
Užhorod 22.3 48.62|1919 Tchecoslováquia;1938 Hungria;1939 Hungria;1944 Transcarpátia;1945 União
Těšín 18.63 49.75|1938 Polônia;1939 Terras/Alemanha
Belgrado 20.46 44.82|1919 Reino dos;1930 Iugoslávia;1941 Sérvia;1944 Iugoslávia
Zagreb 15.98 45.81|1919 Reino dos;1940 Iugoslávia;1941 Estado Ind;1944 Estado Ind;1945 Iugoslávia
Liubliana 14.51 46.06|1940 Iugoslávia;1941 Província;1943 Zona de Operações do Lit;1945 Iugoslávia
Maribor 15.65 46.56|1941 Eslovênia (ocup;1944 Eslovênia (ocup
Skopje 21.43 42.0|1941 Macedônia;1943 Macedônia;1944 Iugoslávia
Podgorica 19.26 42.44|1919 Reino dos/Montenegro;1941 Montenegro (ocupação ital;1943 Montenegro (ocupação al;1944 Iugoslávia
Pristina 21.17 42.66|1940 Iugoslávia;1941 Albânia (ocupada pela It;1943 Albânia (ocupada pela Al;1944 Iugoslávia
Novi-Sad 19.84 45.26|1941 Hungria;1943 Hungria;1944 Iugoslávia
Split 16.44 43.51|1940 Iugoslávia;1941 Itália/Reino da It/Dalmácia/Governatorato/Província/Estado Ind
Fiume 14.44 45.33|1919 Fiume;1920 Estado Livre;1923 Estado Livre;1924 Reino da;1944 Zona de Operações do Lit
Trieste 13.77 45.65|1919 Trentino;1920 Reino da;1943 Zona de Operações do Lit;1945 Marca/Itália/Trieste
Roma 12.55 41.87|1925 Reino da;1943 República Social;1944 Reino da
Milão 9.19 45.46|1942 Reino da;1943 República Social;1944 República Social;1945 Itália
Nápoles 14.27 40.85|1942 Reino da;1943 Itália (adm
Bari 16.87 41.12|1943 Reino da
Palermo 13.36 38.12|1942 Reino da;1943 Itália (adm
Tirana 19.82 41.33|1920 Albânia;1938 Albânia;1939 Albânia (ocupada pela It;1943 Albânia (ocupada pela Al;1944 Albânia
Atenas 23.73 37.98|1920 Grécia;1940 Grécia;1941 Grécia (ocup;1944 Grécia
Chania 24.02 35.51|1944 Creta
Rodes 28.22 36.43|1920 Dodecaneso;1930 Dodecaneso;1943 Dodecaneso;1945 Dodecaneso (adm
Komotini 25.4 41.12|1919 Trácia Ocidental;1920 Grécia;1941 Trácia Ocidental (ocup;1944 Grécia
Sófia 23.32 42.7|1919 Bulgária;1944 Bulgária
Istambul 28.97 41.01|1919 Constantinopla;1922 Constantinopla;1923 Turquia
Esmirna 27.14 38.42|1919 Esmirna;1921 Esmirna;1922 Turquia
Edirne 26.56 41.68|1919 Império;1920 Esmirna e;1922 Turquia
Ancara 32.85 39.93|1920 Turquia (gov;1923 Turquia
Antália 30.71 36.89|1919 Sudoeste;1920 Sudoeste;1922 Turquia
Adana 35.33 37.0|1919 Cilícia;1921 Cilícia;1922 Turquia
Antakya 36.16 36.2|1930 Síria;1938 Estado de Hatay;1939 Turquia
Alepo 37.16 36.2|1919 Síria (gov;1920 Estado de Al;1922 Síria (mand;1945 Síria
Damasco 36.29 33.51|1919 Síria (gov;1921 Estado de Dam;1930 Síria (mand
Suweida 36.57 32.71|1922 Estado do Jabal;1935 Estado do Jabal;1937 Síria
Lataquia 35.78 35.52|1921 Estado dos A;1935 Estado dos A;1938 Síria/Estado dos
Beirute 35.5 33.89|1920 Líbano;1943 Líbano;1945 Líbano
Jerusalém 35.21 31.77|1919 Palestina;1922 Palestina;1945 Palestina
Amã 35.93 31.95|1919 Síria (gov;1922 Transj;1945 Transj
Aqaba 35.0 29.53|1922 Reino de Hejaz;1926 Transj
Bagdá 44.37 33.31|1919 Mesop;1922 Reino do Iraque;1940 Reino do Iraque
Mossul 43.13 36.34|1919 Mesop;1930 Reino do Iraque
Riade 46.72 24.63|1919 Emirado de N;1922 Sultanato;1930 Reino de Hejaz e;1933 Arábia Saudita
Meca 39.82 21.42|1919 Reino de Hejaz;1923 Reino de Hejaz;1926 Reino de Hejaz e;1940 Arábia Saudita
Hail 41.69 27.52|1919 Emirado de Jabal;1920 Emirado de Jabal;1922 Sultanato
Abha 42.5 18.22|1919 Emirado;1930 Reino de Hejaz e;1938 Arábia Saudita
Jizan 42.55 16.89|1920 Emirado Id;1929 Emirado Id/Reino de Hejaz e;1933 Arábia Saudita
Saná 44.21 15.35|1919 Reino M;1930 Reino M;1945 Reino M
Áden 45.03 12.8|1919 Áden;1936 Áden;1945 Áden
Mukalla 49.12 14.53|1930 Áden
Mascate 58.4 23.6|1919 Mascate;1945 Mascate
Nizwa 57.53 22.93|1921 Imamato;1945 Imamato
Kuwait 47.98 29.37|1930 Kuwait
Teerã 51.39 35.69|1919 Pérsia;1936 Irã
Rasht 49.58 37.28|1919 Pérsia;1920 República Soviética do Gui;1921 Pérsia
Tabriz 46.29 38.08|1944 Irã;1945 Governo Popular do A
Mahabad 45.72 36.76|1945 Mahabad
Cabul 69.17 34.53|1919 Afeganistão;1945 Afeganistão
Cairo 31.24 30.04|1919 Sultanato;1922 Reino do Egito;1945 Reino do Egito
Trípoli-LY 13.19 32.89|1919 Tripolitânia It;1933 Tripolitânia It;1934 Líbia It;1942 Líbia It;1943 Tripolitânia (adm
Bengasi 20.07 32.12|1925 Cirenaica It;1935 Líbia It;1941 Cirenaica (ocup;1942 Cirenaica (ocup;1943 Cirenaica (adm
Tobruk 23.96 32.08|1940 Líbia It;1941 Cirenaica (ocup
Kufra 23.3 24.18|1925 Interior;1935 Líbia It
Sabha 14.43 27.04|1925 Interior;1930 Interior/Tripolitânia;1943 Fezzan
Tunes 10.18 36.81|1930 Tunísia;1942 Tunísia (ocup;1943 Tunísia (prot
Argel 3.06 36.75|1930 Argélia;1942 Argélia
Rabat -6.84 34.02|1919 Marrocos (protetorado fr;1945 Marrocos (protetorado fr
Tetuão -5.37 35.57|1919 Marrocos (protetorado esp;1945 Marrocos (protetorado esp
Ajdir -3.92 35.2|1922 República do Rif;1926 Marrocos (protetorado esp
Tânger -5.8 35.77|1925 Zona Int;1941 Tânger (ocup;1945 Zona Int
Ifni -10.17 29.38|1930 Marrocos/Ifni;1934 Ifni
Adis-Abeba 38.75 9.03|1919 Abissínia/Etiópia/Império;1935 Abissínia/Etiópia/Império;1936 Etiópia (ocup/África;1940 Etiópia (ocup/África;1941 Etiópia/Império
Aksum 38.72 14.13|1935 Etiópia (ocup
Asmara 38.93 15.33|1930 Eritreia;1941 Eritreia (adm
Mogadíscio 45.34 2.05|1930 Somália It;1941 Somália (adm
Kismayo 42.54 -.36|1919 África Or;1924 Quênia;1925 Somália It
Berbera 45.01 10.44|1930 Somalilândia Br;1940 Somalilândia Br;1942 Somalilândia Br
Hobyo 48.53 5.35|1920 Sultanato de Hob;1926 Somália It
Eil 49.82 7.98|1922 Sultanato dos;1930 Somália It
Nairóbi 36.82 -1.29|1919 África Or;1925 Quênia
Dodoma 35.74 -6.17|1919 África Oriental Al;1925 Tanganica
Kigali 30.06 -1.95|1925 Ruanda
Duala 9.7 4.05|1919 Camarões (ocup;1930 Camarões Fr
Buea 9.24 4.15|1930 Camarões Br
Lomé 1.22 6.13|1919 Togo;1930 Togo
Ho 0.47 6.6|1930 Togo Br
Uagadugu -1.53 12.37|1930 África Ocidental/Alto;1945 Costa do Marfim
Windhoek 17.08 -22.57|1919 Sudoeste;1935 Sudoeste
Harare 31.05 -17.83|1919 Rodésia;1930 Rodésia
Pequim 116.4 39.9|1919 República da China;1925 República da China (gov;1930 República da China;1937 China ocup;1941 China ocup;1945 República da China
Nanquim 118.8 32.06|1936 República da China;1937 China ocup;1944 China ocup;1945 República da China
Cantão 113.26 23.13|1919 China (gov;1921 China (gov;1924 China (gov;1926 China (Gov;1930 República da China;1938 China ocup;1945 República da China
Chongqing 106.55 29.56|1938 República da China;1944 República da China
Wuhan 114.3 30.59|1937 República da China;1938 China ocup;1945 República da China
Yanan 109.49 36.6|1936 China (Partido;1940 China (Partido;1945 China (Partido
Ruijin 116.03 25.89|1931 República Soviética da C;1933 República Soviética da C;1935 República da China
Qingdao 120.38 36.07|1919 Baía;1922 República da China;1938 China ocup
Weihai 122.12 37.51|1920 Weih;1929 Weih;1930 República da China
Dalian 121.61 38.91|1919 Kwan;1944 Kwan;1945 Porto
Mukden 123.43 41.8|1930 República da China;1931 Manchúria (ocup;1932 Manchuk;1944 Manchuk;1945 Manchúria (ocup
Harbin 126.65 45.75|1931 República da China/Manchúria;1933 Manchuk
Chengde 117.96 40.95|1932 República da China;1933 Manchuk
Tongzhou 116.65 39.9|1935 Leste de H
Hohhot 111.75 40.84|1936 República da China;1938 Mengj;1944 Mengj
Zhanjiang 110.4 21.2|1930 Guang;1945 República da China
Hong-Kong 114.17 22.32|1930 Hong Kong;1942 Hong Kong
Taipé 121.56 25.04|1930 Taiwan/Formosa/Império;1945 República da China/Taiwan
Seul 126.98 37.57|1930 Coreia (Jap;1945 Coreia (ocupação am
Pyongyang 125.75 39.03|1945 Coreia (ocupação sov
Ürümqi 87.6 43.8|1930 Xinj;1944 Xinj/República da China;1945 Xinj/República da China
Kashgar 75.99 39.47|1933 República Isl
Ghulja 81.32 43.92|1944 República do T;1945 República do T
Lhasa 91.1 29.65|1925 Tibete;1945 Tibete
Ulan-Bator 106.9 47.92|1919 Mongólia (ocup;1922 Mongólia/República Popular;1945 República Popular
Naha 127.68 26.21|1930 Império do Japão;1945 Ilhas Ryu
Tóquio 139.7 35.68|1930 Império do Japão;1945 Japão (ocup
Saipan 145.75 15.19|1930 Ilhas/Mandato/Micron
Manila 120.98 14.6|1930 Filip;1941 Filip;1942 Filipinas (ocupação;1944 Segunda R
Tacloban 125.0 11.24|1944 Filipinas (reto
Singapura 103.82 1.35|1930 Colônia dos E/Singapura;1942 Malásia/Singapura;1945 Malaia (adm/Singapura
Kuala-Lumpur 101.69 3.14|1930 Estados Mal;1941 Estados Mal;1942 Malásia;1945 Malaia (adm
Penang-Butterworth 100.38 5.4|1930 Colônia dos E;1941 Malaia (ocup
Kota-Bharu 102.24 6.13|1930 Kelantan;1941 Malaia (ocup;1944 Tail
Kuching 110.34 1.56|1930 Sarawak;1941 Sarawak (ocup;1945 Bornéu Br
Sandakan 118.12 5.84|1930 Bornéu do N;1943 Malásia
Bangkok 100.5 13.76|1930 Sião;1940 Tail;1945 Sião
Rangum 96.16 16.8|1930 Índia;1938 Birm;1942 Birmânia (ocup;1943 Estado da B;1944 Estado da B;1945 Birmânia (br
Myitkyina 97.4 25.38|1943 Estado da B/Birmânia (ocup;1944 Birmânia (reto
Kengtung 99.6 21.3|1943 Tail
Battambang 103.2 13.1|1940 Indochina/Camboja;1941 Tail;1945 Tail/Sião
Hanói 105.85 21.03|1919 Tonquim;1930 Tonquim;1942 Tonquim;1945 Vietnã
Saigon 106.7 10.78|1919 Cochin;1930 Cochin;1945 Cochin
Huế 107.55 16.45|1919 Aname;1938 Aname;1945 Vietnã
Phnom-Penh 104.92 11.56|1919 Camboja;1941 Camboja;1945 Camboja
Vientiane 102.63 17.97|1919 Laos;1943 Laos;1945 Laos
Zadar-velha 15.24 44.11|1919 Dalmácia;1925 Reino da;1943 República Soc;1945 Iugoslávia
Šibenik 15.9 43.74|1919 Dalmácia;1921 Reino dos
Cagliari 9.12 39.23|1943 Reino da
Reggio 15.65 38.11|1943 Itália (adm
Potenza 15.8 40.64|1943 Itália (adm
Jacarta 106.85 -6.2|1930 Índias;1942 Índias Orientais Holandesas (ocup;1945 Índias
Yogyakarta 110.37 -7.8|1945 República da Ind
Díli 125.57 -8.56|1930 Timor;1945 Timor
Port-Moresby 147.18 -9.44|1930 Papua;1942 Papua
Lae 146.99 -6.73|1919 Nova Guiné Al;1930 Nova Guiné (mand;1942 Nova Guiné (ocup;1943 Nova Guiné (mand
Rabaul 152.17 -4.2|1919 Nova Guiné Al;1930 Nova Guiné (mand;1942 Nova Guiné (ocup;1944 Nova Guiné (ocup
Hollandia 140.7 -2.55|1930 Índias;1943 Índias Orientais Holandesas (ocup;1944 Nova Guiné Hol
Merauke 140.4 -8.5|1943 Nova Guiné Hol
Tarawa 173.0 1.4|1942 Ilhas Gil;1943 Ilhas Gil/Kiribati
Calcutá 88.36 22.57|1930 Índia
Pondicherry 79.83 11.93|1930 Índia Fr
Panjim 73.83 15.49|1930 Goa;1945 Goa
Daman 72.85 20.41|1930 Damão
Karachi 67.0 24.86|1930 Índia
Colombo 79.86 6.93|1930 Ceil/Sri
Asunción -57.6 -25.3|1930 Parag
Filadelfia-Chaco -60.03 -22.35|1928 Chaco;1935 Chaco;1938 Parag
Letícia -69.94 -4.21|1919 Peru;1925 Peru;1931 Col;1932 Letícia (ocup;1933 Letícia (adm;1934 Col
Iquitos -73.25 -3.75|1919 Maynas/Peru;1945 Peru
Quito -78.5 -.22|1930 Equador
Tacna -70.25 -18.01|1919 Tacna;1928 Tacna;1929 Peru
Arica -70.31 -18.48|1919 Tacna;1928 Tacna;1929 Chile
Balboa -79.57 8.95|1919 Zona do C;1945 Zona do C
Panamá -79.52 8.98|1930 Panamá
Madri -3.7 40.42|1930 Espanha;1936 República Esp;1938 República Esp;1939 Espanha
Burgos -3.7 42.34|1936 Espanha nac;1938 Espanha nac
Bilbau -2.93 43.26|1936 República Esp;1937 Espanha nac
Barcelona 2.17 41.39|1937 República Esp;1938 República Esp
Málaga -4.42 36.72|1936 República Esp;1937 Espanha nac
Sevilha -5.98 37.39|1936 Espanha nac
Badajoz -6.97 38.88|1936 Espanha nac
Dublin -6.26 53.35|1919 Reino Unido;1922 Estado L/Irl
Belfast -5.93 54.6|1925 Reino Unido
Reykjavík -21.9 64.14|1930 Reino da Isl
Oslo 10.75 59.91|1930 Noruega;1942 Noruega (ocup;1945 Noruega
Kirkenes 30.05 69.73|1943 Noruega (ocup;1944 Finnmark
Copenhague 12.57 55.68|1942 Dinamarca'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.split()
        for t in r.split(';'):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
