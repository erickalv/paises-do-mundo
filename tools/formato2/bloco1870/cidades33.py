"""Prova do bloco 1870-1899: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades33.py [b33-formas.json]"""
import json,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b33-formas.json')); S=[s for s in S if s['y0']<=1899]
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
T='''Paris 2.35 48.86|1870 França;1871 França;1899 França
Versalhes 2.13 48.8|1870 Norte e leste;1871 França
Orléans 1.9 47.9|1870 Norte e leste;1871 França
Lyon 4.84 45.76|1870 França;1899 França
Bordéus -0.58 44.84|1870 França
Lille 3.06 50.63|1870 França;1899 França
Estrasburgo 7.75 48.58|1870 Norte e leste/Alsácia/Império;1871 Império Alemão;1899 Império Alemão
Metz 6.18 49.12|1870 Norte e leste/Alsácia;1871 Império Alemão
Nice 7.26 43.7|1870 França
Roma 12.48 41.89|1870 Reino da Itália;1899 Reino da Itália
Trieste 13.77 45.65|1870 Áustria-Hungria;1899 Áustria-Hungria
Trento 11.12 46.07|1870 Áustria-Hungria
Berlim 13.4 52.52|1870 Confederação;1871 Império Alemão;1899 Império Alemão
Munique 11.58 48.14|1870 Reino da Baviera;1871 Império Alemão
Stuttgart 9.18 48.78|1870 Reino de Württ;1871 Império Alemão
Karlsruhe 8.4 49.01|1870 Grão-Ducado de Baden;1871 Império Alemão
Darmstadt 8.65 49.87|1870 Grão-Ducado de Hesse/Confederação;1871 Império Alemão
Königsberg 20.5 54.7|1870 Confederação;1871 Império Alemão
Poznań 16.93 52.41|1870 Confederação;1899 Império Alemão
Bruxelas 4.35 50.85|1870 Bélgica
Luxemburgo 6.13 49.61|1870 Luxemburgo;1899 Luxemburgo
Amsterdã 4.9 52.37|1870 Países Baixos
Aabenraa 9.42 55.04|1870 Confederação;1899 Império Alemão
Copenhague 12.57 55.68|1870 Dinamarca
Oslo 10.75 59.91|1870 Noruega;1899 Noruega
Estocolmo 18.07 59.33|1870 Suécia
Helsinque 24.94 60.17|1870 Grão-Ducado da Finlândia;1899 Grão-Ducado da Finlândia
Viborg 28.75 60.71|1880 Grão-Ducado da Finlândia
Varsóvia 21.01 52.23|1870 Império Russo;1899 Império Russo
Cracóvia 19.94 50.06|1870 Áustria-Hungria
Lviv 24.03 49.84|1880 Áustria-Hungria
Praga 14.42 50.08|1870 Áustria-Hungria
Budapeste 19.04 47.5|1870 Áustria-Hungria
Zagreb 15.98 45.81|1885 Áustria-Hungria
Madri -3.7 40.42|1870 Espanha;1873 Espanha;1899 Espanha
Estella -2.03 42.67|1872 Espanha;1874 País Basco;1876 Espanha
Bilbau -2.93 43.26|1874 Espanha;1875 Espanha
Pamplona -1.64 42.82|1874 Espanha
Cartagena -0.98 37.61|1872 Espanha;1873 Cantão;1874 Espanha
Lisboa -9.14 38.72|1870 Reino de Portugal
Sarajevo 18.41 43.86|1870 Império Otomano;1877 Império Otomano;1878 Bósnia;1899 Bósnia
Belgrado 20.46 44.82|1870 Sérvia;1899 Sérvia
Niš 21.9 43.32|1876 Império Otomano;1877 Império Otomano;1878 Sérvia
Pirot 22.59 43.15|1870 Império Otomano;1877 Niš;1878 Sérvia
Vranje 21.9 42.55|1877 Império Otomano;1878 Sérvia
Pristina 21.17 42.67|1870 Império Otomano;1899 Império Otomano
Podgorica 19.26 42.44|1870 Império Otomano;1878 Império Otomano/Principado de Montenegro;1880 Principado de Montenegro
Ulcinj 19.22 41.93|1870 Império Otomano;1881 Principado de Montenegro
Cetinje 18.92 42.39|1870 Principado de Montenegro
Sófia 23.32 42.7|1870 Império Otomano;1877 Império Otomano;1878 Principado da Bulgária;1899 Principado da Bulgária
Plovdiv 24.75 42.14|1877 Império Otomano;1878 Rumélia;1884 Rumélia;1885 Principado da Bulgária
Sliven 26.33 42.68|1880 Rumélia
Gabrovo 25.32 42.87|1880 Principado da Bulgária
Shumen 26.94 43.27|1880 Principado da Bulgária
Burgas 27.47 42.5|1880 Rumélia;1886 Principado da Bulgária
Varna 27.91 43.21|1877 Império Otomano;1878 Principado da Bulgária
Pleven 24.62 43.42|1876 Império Otomano;1877 Bulgária (G;1878 Principado da Bulgária
Salônica 22.94 40.64|1870 Império Otomano;1899 Império Otomano
Atenas 23.73 37.98|1870 Grécia;1897 Grécia
Larissa 22.42 39.64|1870 Império Otomano;1880 Império Otomano;1881 Grécia;1897 Tessália;1898 Grécia
Volos 22.94 39.36|1881 Grécia;1897 Tessália;1899 Grécia
Ioannina 20.85 39.66|1885 Império Otomano
Arta 20.99 39.16|1880 Império Otomano;1881 Grécia
Heraclião 25.14 35.33|1870 Império Otomano;1896 Império Otomano;1898 Estado de Creta
Corfu 19.92 39.62|1870 Grécia
Bucareste 26.1 44.43|1870 Romênia;1899 Romênia
Constança 28.63 44.18|1870 Império Otomano;1878 Romênia
Izmail 28.84 45.35|1870 Romênia;1877 Romênia;1878 Império Russo
Tirana 19.82 41.33|1870 Império Otomano;1899 Império Otomano
Constantinopla 28.97 41.01|1870 Império Otomano;1899 Império Otomano
Kars 43.1 40.6|1870 Império Otomano;1877 Kars;1878 Império Russo;1899 Império Russo
Batumi 41.64 41.64|1870 Império Otomano;1877 Império Otomano;1878 Império Russo
Erzurum 41.27 39.9|1870 Império Otomano;1878 Império Otomano
Nicósia 33.36 35.17|1877 Império Otomano;1878 Chipre
Moscou 37.62 55.75|1870 Império Russo
Tbilisi 44.79 41.72|1870 Império Russo
Tashkent 69.28 41.31|1870 Império Russo
Samarcanda 66.97 39.65|1870 Império Russo;1880 Império Russo
Bukhara 64.42 39.77|1870 Emirado de Bukhara;1880 Emirado de Bukhara (protetorado
Khiva 60.36 41.38|1870 Canato de Khiva;1873 Canato de Khiva (protetorado
Kokand 70.94 40.53|1870 Canato de Kokand;1875 Canato de Kokand;1876 Império Russo
Osh 72.8 40.52|1870 Canato de Kokand;1876 Império Russo
Merv 61.83 37.66|1870 Tribos turc;1883 Tribos turc;1884 Império Russo
Ashgabat 58.38 37.96|1870 Tribos turc;1880 Tribos turc;1881 Império Russo
Krasnovodsk 52.97 40.02|1870 Império Russo
Khorugh 71.55 37.49|1880 Shughnan;1890 Afeganistão;1896 Emirado de Bukhara/Império Russo
Murghab 73.97 38.17|1880 Pamir Oriental;1894 Pamir Oriental;1896 Império Russo
Cabul 69.17 34.53|1870 Afeganistão;1879 Afeganistão (ocup;1881 Afeganistão
Candaar 65.71 31.61|1878 Afeganistão;1879 Afeganistão (ocup;1880 Afeganistão (ocup;1881 Afeganistão
Herat 62.2 34.34|1879 Afeganistão;1890 Afeganistão
Quetta 67.0 30.18|1870 Canato de Kalat;1880 Índia Britânica
Peshawar 71.52 34.01|1870 Índia Britânica
Chitral 71.79 35.85|1880 Áreas tribais;1896 Índia Britânica
Délhi 77.21 28.61|1870 Índia Britânica
Panaji 73.83 15.49|1870 Goa;1899 Goa
Katmandu 85.32 27.72|1870 Nepal
Thimphu 89.64 27.47|1880 Butão
Mandalay 96.08 21.97|1870 Reino da Birmânia;1884 Reino da Birmânia;1885 Birmânia (ocup;1886 Índia Britânica
Rangum 96.16 16.8|1870 Índia Britânica
Taunggyi 97.04 20.79|1880 Estados Shan;1890 Índia Britânica
Teerã 51.39 35.69|1870 Pérsia
Bagdá 44.37 33.31|1870 Império Otomano
Jerusalém 35.22 31.78|1870 Império Otomano
Meca 39.83 21.42|1880 Império Otomano
Riad 46.71 24.63|1870 Emirado de Négede;1880 Emirado de Négede;1892 Emirado de Jabal
Hail 41.69 27.52|1870 Emirado de Jabal;1899 Emirado de Jabal
Hofuf 49.59 25.38|1870 Emirado de Négede;1871 Império Otomano;1899 Império Otomano
Saná 44.21 15.35|1870 Imamato do Iêmen;1872 Império Otomano
Áden 45.03 12.79|1870 Áden;1890 Áden
Abha 42.5 18.22|1870 Emirado de Asir;1871 Império Otomano
Mascate 58.4 23.6|1870 Mascate;1899 Mascate
Pequim 116.4 39.9|1870 Império Qing;1899 Império Qing
Kashgar 75.99 39.47|1870 Yettishar;1876 Yettishar;1877 Império Qing/Yettishar;1878 Império Qing
Ürümqi 87.6 43.8|1872 Yettishar;1876 Império Qing
Kulja 81.3 43.92|1870 Sultanato de Ili;1871 Kulja;1880 Kulja;1882 Império Qing
Dali 100.21 25.58|1870 Sultanato de Ping;1873 Império Qing
Kunming 102.83 24.88|1870 Império Qing
Lhasa 91.1 29.65|1880 Império Qing/Tibete
Ulã Bator 106.9 47.92|1880 Império Qing
Port Arthur 121.24 38.81|1893 Império Qing;1894 Liaodong;1896 Império Qing;1898 Port Arthur
Qingdao 120.33 36.07|1896 Império Qing;1897 Baía;1899 Baía
Weihai 122.12 37.5|1894 Império Qing;1895 Weihaiwei (oc;1898 Weihaiwei (arr
Hong Kong 114.17 22.28|1870 Hong Kong
Taipei 121.56 25.04|1870 Império Qing;1894 Império Qing;1895 Taiwan
Seul 126.98 37.57|1870 Reino de Joseon;1897 Império Coreano
Tóquio 139.69 35.69|1870 Império do Japão
Naha 127.68 26.21|1870 Reino de Ryukyu;1875 Domínio;1879 Império do Japão
Iujno-Sakhalinsk 142.74 46.96|1870 Sacalina;1874 Sacalina;1875 Império Russo
Petropavlovsk 158.65 53.02|1870 Império Russo
Vladivostok 131.9 43.1|1870 Império Russo
Hanói 105.84 21.03|1870 Đại Nam;1883 Delta;1885 Tonquim
Lạng Sơn 106.76 21.85|1884 Alto Tonquim;1886 Tonquim
Hué 107.58 16.46|1880 Đại Nam;1885 Aname
Saigon 106.7 10.78|1870 Cochinchina;1899 Cochinchina
Phnom Penh 104.92 11.56|1870 Camboja
Siem Reap 103.85 13.36|1870 Sião;1899 Sião
Vientiane 102.61 17.97|1870 Sião;1892 Sião;1893 Laos
Luang Prabang 102.14 19.89|1892 Sião;1893 Laos
Bangkok 100.5 13.75|1870 Sião
Pleiku 108.0 13.98|1880 Jarais;1895 Aname
Penang 100.33 5.41|1870 Colônia dos Estreitos
Singapura 103.85 1.29|1870 Colônia dos Estreitos/Singapura
Kuala Lumpur 101.69 3.14|1870 Sultanato de Selangor;1880 Selangor;1896 Estados Malaios
Ipoh 101.08 4.6|1870 Sultanato de Perak;1880 Perak
Kuching 110.34 1.56|1870 Raj;1890 Sarawak
Sandakan 118.12 5.84|1870 Sultanato de Sulu;1880 Bornéu do Norte;1890 Bornéu do Norte
Jacarta 106.85 -6.2|1870 Índias Orientais
Banda Aceh 95.32 5.55|1870 Sultanato de Aceh;1880 Índias Orientais
Takengon 96.85 4.63|1880 Aceh
Denpasar 115.22 -8.65|1880 Reinos de Bali
Mataram 116.12 -8.58|1880 Reino de Lombok;1895 Índias Orientais
Díli 125.57 -8.56|1870 Timor
Manila 120.98 14.6|1870 Filipinas (E;1898 Manila;1899 Filipinas (EUA
Jolo 121.0 6.05|1870 Sultanato de Sulu;1880 Filipinas
Cotabato 124.25 7.22|1880 Maguindanao/Filipinas
Port Moresby 147.18 -9.44|1880 Povos papuas;1885 Nova Guiné Brit
Rabaul 152.17 -4.2|1885 Nova Guiné Alemã
Sydney 151.21 -33.87|1870 Nova Gales
Auckland 174.76 -36.85|1870 Nova Zelândia
Argel 3.06 36.75|1870 Argélia
Laghouat 2.88 33.8|1880 Argélia
Ghardaïa 3.67 32.49|1870 Tuaregues/Argélia/Tuat;1890 Argélia
In Salah 2.47 27.2|1880 Tuat;1899 Tuat/Argélia
Tamanrasset 5.52 22.79|1880 Tuaregues;1899 Tuaregues
Túnis 10.18 36.81|1870 Beilhique;1881 Tunísia
Trípoli 13.19 32.89|1870 Império Otomano;1899 Império Otomano
Cairo 31.24 30.04|1870 Quedivato;1899 Quedivato
Fez -5.0 34.03|1870 Marrocos;1899 Marrocos
Marrakech -7.99 31.63|1885 Marrocos
Smara -11.67 26.74|1890 Tribos saarauis
Dakhla -15.93 23.72|1880 Tribos saarauis;1890 Rio de Oro
Dakar -17.44 14.69|1870 Senegal;1894 Senegal;1899 África Oc
Saint-Louis (leste) -16.38 15.98|1870 Senegal;1896 África Oc
Bamako -8.0 12.65|1883 Sudão Francês;1896 África Oc
Ségou -6.26 13.43|1880 Império Tuculor;1890 Sudão Francês
Timbuktu -3.01 16.77|1880 Tuaregues/Império Tuculor;1894 Sudão Francês
Sikasso -5.67 11.32|1890 Reino de Kén;1898 África Oc
Timbo -11.83 10.63|1880 Imamato do Futa Jallon;1897 África Oc
Conakry -13.71 9.51|1890 Rios do Sul
Bissandougou -8.8 9.95|1885 Império de Samori
Freetown -13.23 8.48|1870 Serra Leoa;1899 Serra Leoa
Bo -11.74 7.96|1880 Povos e chef;1896 Serra Leoa
Monróvia -10.8 6.3|1870 Libéria
Banjul -16.58 13.45|1870 Gâmbia
Bissau -15.6 11.86|1870 Guiné Portuguesa;1899 Guiné Portuguesa
Kumasi -1.62 6.69|1870 Império Axanti;1895 Império Axanti;1896 Axanti
Acra -0.2 5.56|1870 Costa do Ouro;1899 Costa do Ouro
Lomé 1.22 6.13|1880 Povos e chef/Reino;1884 Togolândia
Abomé 1.99 7.18|1870 Reino do Daomé;1893 Daomé;1896 África Oc
Lagos 3.39 6.45|1870 Colônia de Lagos;1899 Colônia de Lagos
Ibadan 3.9 7.38|1880 Reinos ior;1895 Protetorado de Lagos
Cidade do Benim 5.63 6.34|1880 Reino do Benim;1896 Reino do Benim;1897 Protetorado da Costa
Sokoto 5.24 13.06|1870 Califado;1899 Califado
Kano 8.52 12.0|1870 Califado;1899 Califado
Kukawa 13.57 12.93|1880 Império de Kanem;1895 Bornu
Zinder 8.99 13.8|1880 Sultanato de Dam;1899 África Oc
Uagadugu -1.52 12.37|1880 Reinos mossis;1897 África Oc
Agadez 7.99 16.97|1890 Tuaregues
Douala 9.7 4.05|1880 Povos e chef;1884 Camarões
Libreville 9.45 0.39|1870 Gabão;1890 Congo Francês
Brazzaville 15.28 -4.26|1870 Reino Tio;1885 Congo Francês
Kinshasa 15.31 -4.33|1870 Povos bantos/Reino Tio;1884 Associação;1885 Estado Livre
Kisangani 25.2 0.52|1890 Estado de Tippu/Estado Livre;1894 Estado Livre
Kasongo 26.67 -4.43|1880 Estado de Tippu;1895 Estado Livre
Bunkeya 26.97 -10.4|1885 Reino Yeke;1892 Estado Livre
Luanda 13.23 -8.84|1870 Angola;1899 Angola
Huambo 15.74 -12.78|1880 Reinos ovi;1895 Angola
Abéché 20.83 13.83|1870 Sultanato de Wadai;1899 Sultanato de Wadai
Cartum 32.53 15.55|1870 Sudão Egípcio;1884 Sudão Egípcio;1885 Estado Mahdista;1897 Estado Mahdista;1898 Sudão (oc;1899 Sudão Anglo
El Obeid 30.22 13.18|1882 Sudão Egípcio;1883 Estado Mahdista
El Fasher 25.35 13.63|1870 Sultanato de Darfur;1875 Sudão Egípcio;1885 Estado Mahdista;1899 Sultanato de Darfur
Suakin 37.33 19.1|1880 Sudão Egípcio;1890 Suakin
Dongola 30.48 19.17|1890 Estado Mahdista;1896 Sudão (oc
Kassala 36.4 15.45|1890 Estado Mahdista;1895 Kassala;1898 Sudão (oc
Gondokoro 31.66 4.9|1880 Sudão Egípcio;1886 Equatória
Massawa 39.45 15.61|1870 Massawa;1884 Massawa;1885 Possessões;1890 Eritreia
Asmara 38.93 15.33|1870 Abissínia;1888 Abissínia;1890 Eritreia
Adis Abeba 38.75 9.03|1870 Oromos;1890 Abissínia
Harar 42.12 9.31|1870 Emirado de Harar;1880 Harar;1886 Emirado de Harar;1887 Abissínia
Jimma 36.83 7.67|1870 Oromos;1890 Abissínia
Bonga 36.23 7.27|1890 Reino de Kaffa;1897 Abissínia
Djibuti 43.15 11.59|1890 Somalilândia Fr
Berbera 45.02 10.44|1870 Berbera;1880 Harar;1890 Somalilândia Brit
Mogadíscio 45.34 2.04|1880 Costa do Ben;1895 Somália It
Mombaça 39.67 -4.05|1880 Sultanato de Zanzibar;1890 África Oriental Brit;1899 África Oriental Brit
Nairóbi 36.82 -1.29|1880 Povos e chef;1896 África Oriental Brit
Kampala 32.58 0.32|1880 Reino de Buganda;1895 Uganda
Zanzibar 39.2 -6.16|1880 Sultanato de Zanzibar;1890 Zanzibar
Dar es Salaam 39.27 -6.8|1880 Sultanato de Zanzibar;1890 África Oriental Alemã
Iringa 35.69 -7.77|1880 Reino Hehe;1895 África Oriental Alemã
Kigali 30.06 -1.95|1880 Reino de Ruanda;1899 África Oriental Alemã
Bujumbura 29.36 -3.38|1880 Reino do Burundi
Blantyre 35.0 -15.79|1880 Povos bantos;1892 África Central
Mongu 23.13 -15.25|1880 Reino Lozi;1899 Rodésia do Noroeste
Bulawayo 28.58 -20.15|1880 Reino Ndebele;1892 Reino Ndebele;1893 Territórios;1896 Rodésia;1899 Rodésia do Sul
Harare 31.05 -17.83|1880 Chefaturas;1890 Territórios;1896 Rodésia
Maputo 32.58 -25.97|1870 Moçambique;1899 Moçambique
Xai-Xai 33.64 -25.05|1880 Império de Gaza;1896 Moçambique
Windhoek 17.08 -22.56|1880 Namas/Hereros;1890 Sudoeste
Walvis Bay 14.51 -22.96|1880 Walvis;1890 Colônia do Cabo
Serowe 26.71 -22.39|1880 Reinos tswanas;1890 Bechuanalândia
Cidade do Cabo 18.42 -33.92|1870 Colônia do Cabo;1899 Colônia do Cabo
Kimberley 24.77 -28.74|1870 Griqualândia Oc;1875 Griqualândia Oc;1881 Colônia do Cabo;1899 Colônia do Cabo
Mafeking 25.64 -25.85|1880 Povos tswanas;1890 Bechuanalândia Br;1896 Colônia do Cabo
Pretória 28.19 -25.75|1870 Transvaal;1878 Transvaal (anex;1882 Transvaal
Bloemfontein 26.21 -29.12|1870 Estado Livre de Or;1899 Estado Livre de Or
Maseru 27.48 -29.31|1870 Basuto;1899 Basuto
Ulundi 31.42 -28.33|1870 Reino Zulu;1880 Zulul;1890 Zulul;1898 Colônia de Natal
Durban 31.02 -29.86|1870 Colônia de Natal;1899 Colônia de Natal
Dundee 30.23 -28.17|1898 Colônia de Natal;1899 Norte do Natal
Vryheid 30.79 -27.77|1880 Zulul;1885 Nova Rep;1890 Transvaal;1899 Transvaal
Lusikisiki 29.57 -31.37|1880 Reino Pondo;1895 Colônia do Cabo
Antananarivo 47.51 -18.91|1870 Reino Merina;1896 Madagascar (p;1899 Madagascar (F
Tulear 43.67 -23.35|1890 Sacalavas;1898 Madagascar
Ottawa -75.7 45.42|1870 Canadá
Victoria -123.37 48.43|1870 Colônia da Col;1871 Canadá
Charlottetown -63.13 46.24|1870 Ilha do Pr;1873 Canadá
St John's -52.71 47.56|1880 Terra Nova
Iqaluit -68.52 63.75|1875 Territórios Ár;1885 Canadá
Washington -77.04 38.9|1870 Estados Unidos
Sitka -135.33 57.05|1870 Estados Unidos
Cidade do México -99.13 19.43|1870 México
Felipe Carrillo Puerto -88.05 19.58|1880 Chan Santa Cruz
Havana -82.37 23.11|1880 Cuba;1899 Cuba
Cidade da Guatemala -90.51 14.63|1870 Guatemala
Bluefields -83.76 12.01|1880 Reserva Mosq;1895 Nicarágua
Panamá -79.52 8.98|1880 Estados Unidos da Col;1890 Colômbia
Bogotá -74.07 4.71|1870 Estados Unidos da Col;1890 Colômbia
Quito -78.47 -0.18|1880 Equador
Iquitos -73.25 -3.75|1880 Peru/Maynas
Lima -77.04 -12.05|1880 Peru;1881 Lima;1883 Peru
Cusco -71.97 -13.52|1882 Peru
Tacna -70.25 -18.01|1878 Peru;1880 Tacna;1890 Tacna
Iquique -70.14 -20.21|1878 Peru;1879 Tarapacá;1885 Chile
Antofagasta -70.4 -23.65|1878 Bolívia;1879 Litoral;1890 Litoral
La Paz -68.15 -16.5|1870 Bolívia
Rio Branco -67.81 -9.97|1890 Bolívia;1899 República do Acre
Assunção -57.5 -25.3|1870 Paraguai
Villa Hayes -57.52 -25.1|1875 Villa Occ/Chaco;1880 Chaco/Paraguai
Santiago -70.65 -33.45|1870 Chile
Temuco -72.6 -38.74|1870 Wallmapu;1881 Chile
Villarrica -72.23 -39.28|1882 Wallmapu;1883 Chile
Punta Arenas -70.91 -53.16|1870 Chile
Buenos Aires -58.38 -34.6|1870 Argentina
Santa Rosa -64.29 -36.62|1870 Puelmapu;1880 Argentina
Bariloche -71.31 -41.13|1880 Puelmapu;1886 Argentina
Trelew -65.31 -43.25|1880 Argentina
Ushuaia -68.3 -54.8|1875 Povos fueg;1890 Argentina
Rio de Janeiro -43.2 -22.9|1870 Império do Brasil;1888 Império do Brasil;1889 Brasil
Florianópolis -48.55 -27.6|1892 Brasil;1893 Desterro;1894 Brasil
Macapá -51.07 0.03|1880 Império do Brasil/Brasil
Calçoene -50.95 2.5|1890 Contestado
Caiena -52.33 4.92|1880 Guiana Fr
Port Stanley -57.85 -51.7|1880 Ilhas Malvinas
Ankober 39.73 9.59|1870 Reino de Xoa;1877 Reino de Xoa;1878 Abiss;1889 Abiss
Te Kuiti 175.17 -38.33|1870 Terra do Rei;1880 Terra do Rei;1881 Nova Zel
Kharan 65.42 28.58|1870 Kharan;1883 Kharan;1884 Índia Brit'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in r.split(';'):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
