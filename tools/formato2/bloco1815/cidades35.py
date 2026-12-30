"""Prova do bloco 1815-1839: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades35.py [b35-formas.json]"""
import json,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b35-formas.json')); S=[s for s in S if s['y0']<=1839]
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
T='''Paris 2.35 48.86|1815 França;1830 França;1839 França
Nice 7.26 43.7|1815 Reino da Sardenha;1839 Reino da Sardenha
Chambéry 5.92 45.57|1815 Reino da Sardenha/França
Gênova 8.93 44.41|1815 Reino da Sardenha;1839 Reino da Sardenha
Turim 7.68 45.07|1815 Reino da Sardenha
Milão 9.19 45.46|1815 Império Austríaco;1839 Império Austríaco
Veneza 12.33 45.44|1815 Império Austríaco
Florença 11.25 43.77|1815 Grão-Ducado da Toscana;1839 Grão-Ducado da Toscana
Lucca 10.5 43.84|1815 Ducado de Lucca (adm;1816 Ducado de Lucca (adm;1817 Ducado de Lucca;1839 Ducado de Lucca
Massa 10.14 44.04|1815 Ducado de Massa;1828 Ducado de Massa;1829 Ducado de Módena
Parma 10.33 44.8|1815 Ducado de Parma
Bolonha 11.34 44.49|1815 Estados Papais;1839 Estados Papais
Ancona 13.51 43.61|1831 Estados Papais;1832 Ancona;1837 Ancona;1838 Estados Papais
Roma 12.48 41.89|1815 Estados Papais
Nápoles 14.27 40.85|1815 Reino de Nápoles;1816 Reino das Duas;1839 Reino das Duas
Palermo 13.36 38.12|1815 Reino da Sicília;1816 Reino das Duas
Viena 16.37 48.21|1815 Império Austríaco;1839 Império Austríaco
Salzburgo 13.04 47.8|1815 Reino da Baviera;1816 Império Austríaco
Innsbruck 11.4 47.27|1815 Império Austríaco
Praga 14.42 50.09|1815 Império Austríaco
Budapeste 19.05 47.5|1815 Império Austríaco
Cracóvia 19.94 50.06|1815 Cidade Livre de Crac;1839 Cidade Livre de Crac
Lviv 24.03 49.84|1815 Império Austríaco
Ternopil 25.59 49.55|1815 Império Austríaco
Varsóvia 21.01 52.23|1815 Reino da Polônia (unido;1829 Reino da Polônia (unido;1830 Reino da Polônia (Rev;1831 Império Russo;1839 Império Russo
Lublin 22.57 51.25|1820 Reino da Polônia (unido;1830 Reino da Polônia (Rev;1832 Império Russo
Poznań 16.93 52.41|1815 Reino da Prússia;1839 Reino da Prússia
Gdańsk 18.65 54.35|1815 Reino da Prússia
Berlim 13.4 52.52|1815 Reino da Prússia
Colônia 6.96 50.94|1815 Reino da Prússia
Mainz 8.27 50.0|1815 Palatinado;1816 Grão-Ducado de Hesse
Espira 8.43 49.32|1815 Palatinado;1816 Reino da Baviera
Hanôver 9.73 52.37|1815 Reino de Hanôver;1839 Reino de Hanôver
Osnabrück 8.05 52.28|1815 Reino de Hanôver
Kassel 9.48 51.32|1815 Eleitorado de Hesse
Frankfurt 8.68 50.11|1815 Cidade Livre de Frankfurt
Dresden 13.74 51.05|1815 Reino da Saxônia
Wittenberg 12.65 51.87|1815 Reino da Prússia
Munique 11.58 48.14|1815 Reino da Baviera
Würzburg 9.93 49.79|1815 Reino da Baviera
Stuttgart 9.18 48.78|1815 Reino de Württ
Karlsruhe 8.4 49.01|1815 Grão-Ducado de Baden
Gota 10.7 50.95|1815 Ducado de Saxe-Gota;1825 Ducado de Saxe-Gota;1826 Ducado de Saxe-Coburgo-Gota
Coburgo 10.96 50.26|1825 Ducado de Saxe-Coburgo-Saalfeld;1826 Ducado de Saxe-Coburgo-Gota
Hildburghausen 10.73 50.43|1825 Ducado de Saxe-Hild;1826 Ducado de Saxe-Meiningen
Altemburgo 12.43 50.99|1825 Ducado de Saxe-Gota;1826 Ducado de Saxe-Altemburgo
Weimar 11.33 50.98|1815 Grão-Ducado de Saxe-Weimar
Bernburg 11.74 51.8|1815 Ducado de Anhalt-Bernburg
Dessau 12.24 51.83|1815 Ducado de Anhalt-Dessau
Oldemburgo 8.21 53.14|1829 Ducado de Oldem/Grão-Ducado de Oldem
Hamburgo 10.0 53.55|1815 Cidade Livre de Hamburgo
Ratzeburg 10.77 53.7|1820 Ducado de Lauemb
Kiel 10.13 54.32|1815 Ducado de Holstein
Schleswig 9.56 54.52|1815 Ducado de Schleswig
Copenhague 12.57 55.68|1815 Dinamarca
Stralsund 13.09 54.31|1815 Reino da Prússia
Oslo 10.75 59.91|1815 Noruega;1839 Noruega
Estocolmo 18.07 59.33|1815 Suécia
Helsinque 24.94 60.17|1815 Grão-Ducado da Finl
Vadsø 29.75 70.07|1815 Noruega;1839 Noruega
Kirkenes 30.05 69.72|1820 Distrito comum;1826 Noruega
Amsterdã 4.9 52.37|1815 Reino Unido dos Países;1829 Reino Unido dos Países;1830 Países Baixos;1839 Países Baixos/Reino dos Países
Bruxelas 4.35 50.85|1815 Reino Unido dos Países;1830 Bélgica (Rev;1831 Bélgica;1839 Bélgica
Maastricht 5.69 50.85|1829 Reino Unido dos Países;1832 Países Baixos;1839 Países Baixos/Reino dos Países
Arlon 5.81 49.68|1832 Bélgica;1839 Bélgica
Londres -0.12 51.5|1815 Reino Unido
Dublin -6.26 53.35|1815 Reino Unido
Madri -3.7 40.42|1815 Espanha;1839 Espanha
Tolosa 2.0 43.13|1815 França
Estella -2.03 42.67|1832 Espanha;1836 Espanha (carl;1838 Espanha (carl;1839 Espanha
Morella -0.1 40.62|1837 Espanha/Espanha (carl;1838 Espanha (carl;1839 Espanha (carl
Bilbau -2.93 43.26|1836 Espanha
Lisboa -9.14 38.72|1815 Reino Unido de Portugal;1827 Reino de Portugal;1828 Portugal (reinado;1832 Portugal (reinado;1833 Portugal (governo lib;1834 Reino de Portugal
Porto -8.61 41.15|1831 Portugal (reinado;1832 Portugal (governo lib;1834 Reino de Portugal
Angra -27.22 38.66|1830 Portugal (governo lib;1835 Reino de Portugal
Corfu 19.85 39.62|1815 Estados Unidos das Ilhas;1839 Estados Unidos das Ilhas
Atenas 23.73 37.98|1820 Império Otomano;1822 Grécia (Guerra;1827 Império Otomano;1832 Império Otomano/Grécia;1833 Grécia
Náuplia 22.8 37.57|1821 Império Otomano/Grécia (Guerra;1822 Grécia (Guerra;1829 Estado Hel;1832 Grécia
Trípoli-GR 22.37 37.51|1820 Império Otomano;1821 Grécia (Guerra;1825 Império Otomano;1829 Estado Hel
Lamia 22.43 38.9|1829 Império Otomano;1833 Grécia
Heraclião 25.13 35.34|1822 Império Otomano;1828 Império Otomano
Samos 26.97 37.75|1820 Império Otomano;1822 Samos;1830 Samos;1834 Principado de Samos
Janina 20.85 39.66|1815 Paxalato de Janina;1821 Paxalato de Janina;1822 Império Otomano
Salônica 22.94 40.64|1822 Império Otomano
Belgrado 20.46 44.81|1816 Sérvia;1839 Sérvia
Kruševac 21.33 43.58|1832 Império Otomano;1833 Sérvia
Niš 21.9 43.32|1833 Império Otomano
Sarajevo 18.41 43.86|1815 Império Otomano;1839 Império Otomano
Cetinje 18.92 42.39|1815 Príncipe-Bispado
Dubrovnik 18.09 42.65|1815 Império Austríaco
Varna 27.92 43.21|1827 Império Otomano;1828 Dobruja;1829 Dobruja/Império Otomano;1830 Império Otomano
Silistra 27.26 44.11|1829 Dobruja/Silistra;1830 Silistra;1835 Silistra;1836 Império Otomano
Sófia 23.32 42.7|1815 Império Otomano
Bucareste 26.1 44.43|1815 Principado da Valáquia;1821 Principado da Valáquia (ocupação oto;1822 Principado da Valáquia;1828 Principado da Valáquia (ocupação rus;1833 Principado da Valáquia (ocupação rus;1834 Principado da Valáquia
Iași 27.59 47.16|1820 Principado da Moldávia;1821 Principado da Moldávia (ocupação oto;1829 Principado da Moldávia (ocupação rus;1835 Principado da Moldávia
Chişinău 28.86 47.01|1815 Império Russo
Sulina 29.65 45.16|1828 Império Russo/Dobruja;1830 Império Russo
Istambul 28.98 41.01|1815 Império Otomano
Moscou 37.62 55.75|1815 Império Russo
Tbilisi 44.8 41.72|1815 Império Russo
Zugdidi 41.87 42.51|1815 Principado da Ming
Ozurgeti 42.0 41.92|1815 Principado da Gúria;1828 Principado da Gúria;1829 Império Russo
Akhaltsikhe 42.98 41.64|1827 Império Otomano;1829 Império Russo
Poti 41.67 42.14|1827 Império Otomano/Principado da Ming;1829 Império Russo/Principado da Ming
Anapa 37.32 44.89|1827 Império Otomano/Circ;1830 Império Russo/Circ
Kars 43.1 40.6|1827 Império Otomano;1828 Kars;1829 Leste da Anat;1830 Império Otomano
Erzurum 41.27 39.9|1828 Império Otomano;1829 Leste da Anat;1830 Império Otomano
Erivã 44.51 40.18|1815 Canatos de Eri;1826 Canatos de Eri;1827 Canatos de Eri;1828 Império Russo
Baku 49.87 40.41|1815 Império Russo;1839 Império Russo
Tabriz 46.29 38.08|1826 Pérsia;1827 Azerb;1828 Pérsia
Teerã 51.42 35.69|1815 Pérsia;1839 Pérsia
Akhulgo-Gimry 46.84 42.76|1828 Chech;1830 Imamato;1836 Imamato
Oremburgo 55.1 51.77|1815 Império Russo
Bagdá 44.37 33.31|1815 Iraque;1830 Iraque;1831 Império Otomano
Baçorá 47.78 30.5|1820 Iraque;1832 Império Otomano
Mossul 43.13 36.34|1815 Império Otomano
Damasco 36.29 33.51|1831 Império Otomano;1832 Egito;1839 Egito
Jerusalém 35.23 31.78|1830 Império Otomano;1831 Império Otomano/Egito;1833 Egito
Adana 35.33 37.0|1831 Império Otomano;1833 Egito
Meca 39.82 21.42|1815 Egito;1839 Egito
Riade 46.71 24.65|1815 Emirado de Dir;1818 Négede (ocup;1824 Emirado de Nég;1836 Emirado de Nég;1838 Négede (ocup
Diriyah 46.57 24.73|1817 Emirado de Dir;1819 Négede
Hofuf 49.59 25.38|1817 Emirado de Dir;1820 Al-Hasa;1829 Al-Hasa;1831 Emirado de Nég;1838 Négede
Hail 41.69 27.52|1817 Emirado de Dir;1836 Emirado de Jabal
Saná 44.21 15.35|1815 Imamato do I;1839 Imamato do I
Áden 45.03 12.8|1838 Sult;1839 Áden
Abha 42.5 18.22|1825 Emirado de Asir/Asir
Mascate 58.4 23.6|1815 Mascate
Gwadar 62.33 25.12|1820 Gwadar
Cabul 69.17 34.53|1815 Império Durr;1822 Império Durr;1824 Afeganistão;1839 Afeganistão (Pr
Kandahar 65.7 31.61|1817 Império Durr;1825 Principado de Cand;1839 Afeganistão (Pr
Herat 62.2 34.35|1817 Império Durr;1820 Emirado de Herat
Peshawar 71.56 34.01|1817 Império Durr;1825 Peshawar;1833 Peshawar;1834 Império Sikh
Lahore 74.34 31.55|1815 Império Sikh
Multan 71.47 30.2|1817 Nababado de Mul;1818 Império Sikh
Srinagar 74.8 34.08|1818 Império Durr;1819 Império Sikh
Leh 77.58 34.16|1833 Reino de Lad;1834 Reino de Lad;1835 Império Sikh
Skardu 75.63 35.3|1830 Baltist;1839 Baltist
Bahawalpur 71.68 29.4|1820 Nababado;1832 Nababado;1833 Índia (Comp
Hyderabad-Sind 68.37 25.39|1815 Amirados;1838 Amirados;1839 Amirados
Délhi 77.23 28.65|1815 Índia (Comp
Jaipur 75.79 26.91|1816 Reinos raj;1818 Índia (Comp
Pune 73.86 18.52|1816 Confederação Mar;1817 Confederação Mar/Índia (Comp;1818 Índia (Comp
Nagpur 79.09 21.15|1816 Confederação Mar;1818 Índia (Comp
Lucknow 80.95 26.85|1815 Awadh;1820 Reino de Awadh;1839 Reino de Awadh
Nepalgunj 81.62 28.05|1815 Nepal;1817 Awadh/Reino de Awadh;1839 Reino de Awadh
Almora 79.66 29.6|1815 Nepal/Índia (Comp;1816 Índia (Comp
Katmandu 85.32 27.71|1815 Nepal;1839 Nepal
Gangtok 88.61 27.33|1815 Reino de Siq;1816 Reino de Siq;1820 Índia (Comp/Reino de Siq
Calcutá 88.36 22.57|1815 Índia (Comp
Colombo 79.86 6.93|1815 Ceil
Kandy 80.64 7.29|1815 Ceil
Pondicherry 79.83 11.93|1815 Índia (Comp;1817 Índia Fr
Panaji 73.83 15.49|1815 Goa
Guwahati 91.75 26.18|1820 Reino Ahom;1822 Assam;1826 Índia (Comp
Jorhat 94.2 26.75|1820 Reino Ahom;1823 Assam;1830 Índia (Comp;1835 Reino Ahom (prot;1838 Índia (Comp
Silchar 92.8 24.82|1820 Reino de Cachar;1831 Reino de Cachar;1833 Índia (Comp
Imphal 93.94 24.81|1818 Reino de Man;1820 Manipur (ocup;1825 Reino de Man
Sittwe 92.9 20.15|1823 Reino da Birm;1825 Arrac;1826 Índia (Comp
Moulmein 97.63 16.49|1823 Reino da Birm;1826 Índia (Comp
Rangum 96.16 16.8|1823 Reino da Birm;1824 Baixa Birm;1825 Baixa Birm;1826 Reino da Birm
Mandalay 96.08 21.97|1825 Reino da Birm;1839 Reino da Birm
Bangcoc 100.5 13.75|1815 Sião;1839 Sião
Vientiane 102.6 17.97|1826 Reino de Vien;1828 Sião
Luang_Prabang 102.13 19.89|1820 Sião
Phonsavan 103.2 19.45|1826 Reino de Vien/Sião;1832 Muang;1839 Muang
Phnom_Penh 104.92 11.56|1815 Reino do Camb;1833 Reino do Camb;1834 Camboja (prov;1839 Camboja (prov
Huế 107.58 16.46|1815 Vietnã;1838 Vietnã;1839 Đại Nam
Saigon 106.7 10.78|1832 Vietnã;1833 Saigon;1834 Saigon;1835 Vietnã
Phan_Ri 108.57 11.18|1831 Principado de Thu;1832 Vietnã
Alor_Setar 100.37 6.12|1820 Kedah, Kel;1821 Kedah (ocup;1839 Kedah (ocup
Penang 100.33 5.41|1815 Penang;1826 Estabelecimentos;1839 Estabelecimentos
Malaca 102.25 2.2|1815 Malaca (ocup;1818 Malaca (Hol;1825 Malaca (Reino;1826 Estabelecimentos
Singapura 103.85 1.29|1818 Sultanato de Johor-Riau;1819 Singapura;1826 Estabelecimentos
Jacarta 106.85 -6.2|1815 Índias Orientais Holandesas (ocup;1816 Índias Orientais Hol;1839 Índias Orientais Hol
Magelang 110.22 -7.48|1824 Índias Orientais;1830 Índias Orientais
Palembang 104.75 -2.98|1820 Sultanato de Pal;1821 Índias Orientais
Bengkulu 102.26 -3.8|1824 Bencoolen;1825 Índias Orientais
Padang 100.35 -0.95|1817 Índias Orientais Holandesas (ocup;1820 Índias Orientais
Bonjol 100.22 0.0|1830 Minang;1836 Minang;1837 Índias Orientais
Banda_Aceh 95.32 5.55|1815 Sultanato de Aceh;1839 Sultanato de Aceh
Banjarmasin 114.59 -3.32|1820 Sultanato de Banj;1839 Índias Orientais/Sultanato de Banj
Kuching 110.34 1.55|1820 Brunei;1839 Brunei
Manila 120.98 14.6|1815 Filipinas
Díli 125.57 -8.56|1820 Timor
Pequim 116.4 39.9|1815 Império Qing;1839 Império Qing
Kashgar 75.99 39.47|1825 Império Qing;1826 Kashgar;1827 Império Qing
Lhasa 91.1 29.65|1820 Império Qing
Hong_Kong 114.16 22.28|1839 Império Qing
Ulan_Bator 106.92 47.92|1820 Império Qing
Tashkent 69.24 41.3|1815 Canato de Kok;1839 Canato de Kok
Bucara 64.42 39.77|1815 Emirado de Bukh
Khiva 60.36 41.38|1815 Canato de Khiva
Petropavl 69.14 54.88|1820 Império Russo
Uralsk 51.37 51.23|1820 Império Russo
Astana 71.43 51.17|1820 Zhuz Médio
Tóquio 139.69 35.69|1815 Japão (xog
Hakodate 140.74 41.77|1815 Japão/Ezo;1839 Japão/Ezo
Seul 126.98 37.57|1815 Reino de Joseon
Naha 127.68 26.21|1815 Reino de Ryu
Argel 3.06 36.75|1815 Regência;1829 Regência;1830 Argélia (F;1839 Argélia (F
Orã -0.64 35.7|1829 Regência;1832 Argélia (F
Constantina 6.61 36.37|1829 Regência;1830 Beilhique de Const;1836 Beilhique de Const;1837 Argélia (F
Tlemcen -1.31 34.88|1829 Regência;1838 Emirado de Abd
Mascara 0.14 35.4|1832 Emirado de Abd;1838 Emirado de Abd
Fez -5.0 34.03|1815 Marrocos
Túnis 10.17 36.8|1815 Beilhique de T
Trípoli-LY 13.19 32.89|1834 Paxalato de Tr;1835 Império Otomano
Murzuq 13.92 25.92|1820 Paxalato de Tr;1832 Fezzan
Cairo 31.24 30.04|1815 Egito;1839 Egito
Dongola 30.48 19.17|1819 Dongola;1820 Sudão Eg
Sennar 33.57 13.55|1820 Sultanato Fun;1821 Sudão Eg
El_Obeid 30.22 13.18|1820 Sultanato de Dar;1821 Sudão Eg
El_Fasher 25.35 13.63|1815 Sultanato de Dar;1839 Sultanato de Dar
Gondar 37.46 12.6|1815 Abiss
Ankober 39.73 9.59|1815 Reino de Xoa
Harar 42.12 9.31|1815 Emirado de Har
Mombaça 39.67 -4.05|1820 Mombaça;1836 Mombaça;1837 Mascate
Zanzibar 39.2 -6.16|1815 Mascate
Kampala 32.58 0.32|1815 Reino de Bug
Luanda 13.23 -8.84|1815 Angola
Ilha_de_Moçambique 40.7 -15.03|1815 Moçambique
Ségou -6.26 13.43|1815 Império de Ség
Hamdallahi -4.1 14.35|1822 Império de Mass
Sokoto 5.24 13.06|1815 Califado
Kukawa 13.57 12.92|1820 Império de Kan
Kumasi -1.62 6.69|1815 Império Ax;1839 Império Ax
Abomé 1.99 7.18|1815 Reino do Dao
Oyo_Ile 4.35 8.98|1830 Império de Oi;1836 Califado/Reinos ior/Estados de Borgu
Saint-Louis -16.45 15.98|1815 Senegal (br;1816 Senegal (br;1817 Senegal (F
Freetown -13.23 8.48|1815 Serra Leoa
Monróvia -10.8 6.31|1822 Libéria;1838 Libéria;1839 Commonwealth
Malabo 8.78 3.75|1828 Fernando;1833 Fernando
Cidade_do_Cabo 18.42 -33.92|1815 Colônia do Cabo
Port_Elizabeth 25.6 -33.96|1820 Colônia do Cabo
King_Williams_Town 27.39 -32.88|1834 Xhosas;1835 Província da Rai;1836 Xhosas
Durban 31.02 -29.86|1820 Reino Zulu;1838 Reino Zulu/Transv/República de Nat;1839 República de Nat
Ulundi 31.42 -28.33|1815 Chef;1825 Reino Zulu
Maseru 27.48 -29.31|1825 Reino Bas
Pretória 28.19 -25.75|1828 Reino Ndebele (Mz;1839 Transvaal
Bulawayo 28.58 -20.15|1820 Império Roz;1839 Reino Ndebele
Antananarivo 47.52 -18.91|1815 Reino Mer
Toamasina 49.4 -18.15|1816 Betsi;1830 Reino Mer
Washington -77.04 38.9|1815 Estados Unidos
Nova_Orleans -90.07 29.95|1815 Estados Unidos
St_Augustine -81.31 29.89|1815 Flórida/Vice-Reino/Cuba;1820 Flórida/Vice-Reino/Cuba;1821 Estados Unidos
Chattanooga -85.31 35.05|1820 Nação Che;1837 Nação Che;1838 Estados Unidos
Tuscaloosa -87.57 33.21|1820 Estados Unidos
Jackson -90.18 32.3|1819 Nação Choc;1821 Estados Unidos
Montgomery -86.3 32.38|1815 Estados Unidos
Tupelo -88.7 34.26|1830 Nação Chic;1832 Estados Unidos
Chicago -87.63 41.88|1820 Potaw/Estados Unidos;1833 Estados Unidos
Tulsa -95.99 36.15|1835 Território Ind
Natchitoches -93.09 31.76|1815 Estados Unidos/Terra n
Houston -95.37 29.76|1835 Texas;1836 República do Tex;1839 República do Tex
Nacogdoches -94.66 31.6|1825 México;1826 República de Fred;1827 México
San_Antonio -98.49 29.42|1820 Vice-Reino da Nova Esp;1822 Império Mex;1830 México;1837 República do Tex
Santa_Fe -105.94 35.69|1820 Vice-Reino da Nova Esp;1823 México;1839 México
San_Francisco -122.42 37.77|1820 Vice-Reino da Nova Esp;1825 México
Fort_Ross -123.24 38.51|1815 Fort Ross;1839 Fort Ross
Astoria -123.83 46.19|1817 Povos indígenas;1839 Povos indígenas
Sitka -135.33 57.05|1815 América Russa
Winnipeg -97.14 49.9|1816 Colônia do Rio
Montreal -73.57 45.5|1815 Baixo Can;1839 Baixo Can
Toronto -79.38 43.65|1815 Alto Can;1839 Alto Can
Halifax -63.57 44.65|1815 Nova Esc
Sydney_NS -60.19 46.14|1819 Cabo Bret;1820 Nova Esc
St_Johns -52.71 47.56|1815 Terra Nova
Cidade_do_México -99.13 19.43|1820 Vice-Reino da Nova Esp;1821 Império Mex;1822 Império Mex;1823 México
Chilpancingo -99.5 17.55|1820 México (ins/Vice-Reino da Nova Esp;1823 México
Mérida -89.62 20.97|1821 Império Mex;1825 México
San_Cristóbal -92.64 16.74|1820 Capitania-Geral da Gua;1822 Império Mex;1823 Chiapas;1824 México
Tapachula -92.26 14.9|1823 Chiapas/Soco;1830 Soco
Guatemala -90.51 14.63|1820 Capitania-Geral da Gua;1821 Am;1822 Império Mex;1823 República Fed;1837 República Fed;1839 Guatemala
San_Salvador -89.19 13.69|1822 El Salv;1825 República Fed;1839 El Salv
Quetzaltenango -91.52 14.83|1837 República Fed;1838 Estado de Los;1839 Estado de Los
San_José -84.08 9.93|1825 República Fed;1838 República Fed/Costa Rica;1839 Costa Rica
Belize -88.2 17.5|1815 Assentamento
Havana -82.37 23.13|1815 Cuba
San_Juan -66.1 18.45|1815 Porto Rico
Santo_Domingo -69.9 18.48|1815 Santo Dom;1820 Santo Dom;1822 Haiti
Porto_Príncipe -72.34 18.54|1815 República do H;1820 Haiti;1839 Haiti
Cabo_Haitiano -72.2 19.76|1815 Reino do Haiti;1819 Reino do Haiti;1820 Haiti
Pointe-à-Pitre -61.53 16.24|1815 Guadalupe (ocup;1816 Guadalupe
Bogotá -74.08 4.61|1815 Províncias Unidas de Nova Gr;1816 Vice-Reino de Nova Gr;1818 Vice-Reino de Nova Gr;1819 República da Col;1825 Grã-Col;1830 Col;1831 República de Nova Gr
Cartagena -75.51 10.4|1820 Vice-Reino de Nova Gr;1821 Grã-Col
Yopal -72.4 5.34|1817 Casan;1819 República da Col
Caracas -66.9 10.49|1816 Capitania-Geral da Ven;1820 Capitania-Geral da Ven;1821 Grã-Col;1830 Venezuela
Angostura -63.55 8.12|1816 Capitania-Geral da Ven;1818 Venezuela;1821 Grã-Col
Puerto_Cabello -68.01 10.47|1822 Capitania-Geral da Ven;1823 Grã-Col
Panamá -79.52 8.98|1820 Vice-Reino de Nova Gr;1821 Grã-Col;1835 República de Nova Gr
Quito -78.52 -0.23|1816 Vice-Reino;1820 Real Aud;1822 Grã-Col;1830 Equador
Guayaquil -79.9 -2.19|1819 Real Aud/Vice-Reino;1820 Província Livre;1821 Província Livre;1822 Grã-Col;1830 Equador
Lima -77.04 -12.05|1819 Vice-Reino do Peru;1822 Peru (G;1825 Peru;1837 Confederação Peru;1839 Peru
Callao -77.14 -12.06|1822 Peru (G;1824 Callao;1825 Callao;1826 Peru
Cusco -71.97 -13.53|1823 Vice-Reino do Peru;1825 Peru
La_Paz -68.15 -16.5|1815 Alto Peru;1824 Alto Peru;1826 Bolívia;1837 Confederação Peru;1839 Bolívia
Tarija -64.73 -21.53|1826 Bolívia
Antofagasta-Cobija -70.26 -22.55|1830 Bolívia
Assunção -57.65 -25.29|1815 Paraguai;1839 Paraguai
Santiago -70.65 -33.46|1815 Capitania-Geral do Ch;1816 Capitania-Geral do Ch;1817 Chile (gov;1818 Chile;1839 Chile
Valdivia -73.25 -39.81|1819 Capitania-Geral do Ch;1820 Chile
Ancud -73.83 -41.87|1825 Capitania-Geral do Ch;1826 Chile
Temuco -72.6 -38.74|1815 Wallmapu;1839 Wallmapu
Buenos_Aires -58.38 -34.6|1815 Províncias Unidas do Rio;1820 Províncias Unidas do Rio;1828 Províncias Unidas do Rio;1831 Confederação Arg;1839 Confederação Arg
Tucumán -65.22 -26.82|1819 Províncias Unidas do Rio;1820 República de Tuc;1822 Províncias Unidas do Rio;1830 Liga do Int;1832 Confederação Arg
Córdoba -64.18 -31.42|1829 Províncias Unidas do Rio;1830 Liga do Int;1831 Confederação Arg
Paraná -60.52 -31.73|1816 Liga Fed;1820 República de Entre;1822 Províncias Unidas do Rio
Corrientes -58.83 -27.47|1820 República de Entre;1839 Corrientes
Montevidéu -56.17 -34.9|1815 Liga Fed;1817 Banda Or;1822 Montevidéu (g;1824 Império do Brasil;1826 Montevidéu e Col;1828 Estado Or;1830 Uruguai
Durazno -56.52 -33.38|1816 Banda Or;1823 Império do Brasil;1826 Banda Or;1829 Estado Or
Malvinas -58.6 -51.8|1829 Ilhas Malv;1831 Ilhas Malv;1833 Ilhas Malv
Rio_de_Janeiro -43.2 -22.9|1815 Reino do Bra;1821 Reino do Bra;1822 Império do Bra;1839 Império do Bra
Salvador -38.5 -12.97|1822 Brasil (prov;1823 Império do Bra;1837 Salvador;1838 Império do Bra
Belém -48.5 -1.45|1822 Brasil (prov;1834 Império do Bra;1835 Belém;1836 Império do Bra
Porto_Alegre -51.23 -30.03|1834 Império do Bra;1835 Rio Grande;1836 Império do Bra;1839 Império do Bra
Piratini -53.1 -31.45|1835 Rio Grande;1836 República Rio;1839 República Rio
Caiena -52.33 4.92|1815 Guiana Fr;1816 Guiana Fr;1817 Guiana Fr
Georgetown -58.16 6.8|1815 Demer;1830 Demer;1831 Guiana Br
Paramaribo -55.17 5.85|1815 Suri;1816 Guiana Hol
Punta_Arenas -70.92 -53.16|1839 Povos fueg
Sydney 151.21 -33.87|1815 Nova Gales
Brisbane 153.03 -27.47|1820 Waka/Dyun/Bund/Povos ab/Nova Gales;1825 Nova Gales
Adelaide 138.6 -34.93|1830 Kaur;1836 Austrália Mer
Perth 115.86 -31.95|1825 Wajuk;1829 Colônia do Rio Swan;1832 Austrália Oc
Hobart 147.33 -42.88|1815 Terra de Van/Van/Nova Gales
Honolulu -157.86 21.31|1815 Reino do Hav
Papeete -149.57 -17.54|1820 Reino do Tai/Taiti'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in r.split(';'):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
