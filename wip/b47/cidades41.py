"""Prova do bloco 1715-1732: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades41.py [b41-formas.json]"""
import json,re,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b41-formas.json')); S=[s for s in S if s['y0']<=1785]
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
T='''Milão 9.19 45.46|1715 Monarquia;1724 Monarquia;1732 Monarquia
Pavia 9.16 45.19|1715 Monarquia;1732 Monarquia
Novara 8.62 45.45|1715 Monarquia;1732 Monarquia
Mortara 8.74 45.25|1715 Reino da Sic;1719 Reino da Sic;1720 Reino da Sard;1732 Reino da Sard
Alessandria 8.61 44.91|1715 Reino da Sic;1719 Reino da Sic;1720 Reino da Sard;1732 Reino da Sard
Vigevano 8.86 45.32|1715 Monarquia;1732 Monarquia
Turim 7.69 45.07|1715 Reino da Sic;1719 Reino da Sic;1720 Reino da Sard;1732 Reino da Sard
Chambéry 5.92 45.57|1715 Reino da Sic;1719 Reino da Sic;1720 Reino da Sard;1732 Reino da Sard
Nice 7.26 43.7|1715 Reino da Sic;1719 Reino da Sic;1720 Reino da Sard;1732 Reino da Sard
Cagliari 9.11 39.22|1715 Monarquia;1716 Monarquia;1717 Sardenha (oc;1719 Sardenha (oc;1720 Reino da Sard;1732 Reino da Sard
Sassari 8.56 40.73|1715 Monarquia;1717 Sardenha (oc;1719 Sardenha (oc;1720 Reino da Sard
Palermo 13.36 38.12|1715 Reino da Sic;1717 Reino da Sic;1718 Sicília (oc;1719 Sicília (oc;1720 Monarquia;1732 Monarquia
Messina 15.55 38.19|1715 Reino da Sic;1717 Reino da Sic;1718 Sicília (ocupação esp;1719 Sicília (ocupação aus;1720 Monarquia
Siracusa 15.28 37.08|1717 Reino da Sic;1718 Reino da Sic;1719 Sicília (ocupação aus;1732 Monarquia
Nápoles 14.27 40.85|1715 Monarquia;1732 Monarquia
Bari 16.87 41.1|1715 Monarquia;1732 Monarquia
Parma 10.33 44.8|1715 Ducado de Parma (Far;1730 Ducado de Parma (Far;1731 Ducado de Parma (Car;1732 Ducado de Parma (Car
Módena 10.93 44.65|1715 Ducado de Mód;1732 Ducado de Mód
Guastalla 10.65 44.92|1715 Ducado de Gua;1732 Ducado de Gua
Mântua 10.79 45.16|1715 Monarquia;1732 Monarquia
Gênova 8.93 44.41|1715 República de Gên;1732 República de Gên
Bastia 9.45 42.7|1715 República de Gên;1732 República de Gên
Corte 9.15 42.31|1715 República de Gên;1729 República de Gên;1730 Córsega (rev;1731 Córsega (rev;1732 República de Gên
Orbetello 11.21 42.46|1715 Monarquia;1732 Monarquia
Nancy 6.18 48.69|1715 Ducado da Lor;1732 Ducado da Lor
Montbéliard 6.8 47.51|1715 Principado de Mont;1722 Principado de Mont;1723 Condado de Mont;1732 Condado de Mont
Bruxelas 4.35 50.85|1715 Países Baixos do Sul;1716 Monarquia;1732 Monarquia
Gante 3.72 51.05|1715 Países Baixos do Sul;1716 Monarquia
Ypres 2.89 50.85|1715 Países Baixos do Sul;1716 Monarquia
Namur 4.87 50.47|1715 Países Baixos do Sul;1716 Monarquia
Luxemburgo 6.13 49.61|1715 Países Baixos do Sul/Monarquia;1716 Monarquia;1732 Monarquia
Maastricht 5.69 50.85|1715 República das Sete;1732 República das Sete
Bergen_op_Zoom 4.29 51.49|1715 República das Sete;1732 República das Sete
Stralsund 13.08 54.31|1715 Pomerânia Sueca (oc;1720 Pomerânia Sueca (oc;1721 Pomerânia Sueca;1732 Pomerânia Sueca
Szczecin 14.55 53.43|1715 Pomerânia (oc;1719 Pomerânia (oc;1720 Reino da Prús;1732 Reino da Prús
Wismar 11.46 53.89|1715 Wismar (Su;1716 Wismar (oc;1720 Wismar (oc;1721 Wismar (Su;1732 Wismar (Su
Kiel 10.13 54.32|1715 Holstein-Gott;1719 Holstein-Gott;1720 Ducado de Hol;1732 Ducado de Hol
Bremen_Stade 9.47 53.6|1715 Eleitorado de Han;1732 Eleitorado de Han
Hanau 8.92 50.13|1715 Condado de Han;1732 Condado de Han
Weimar 11.33 50.98|1715 Ducado de Saxe-Weimar;1732 Ducado de Saxe-Weimar
Eisenach 10.32 50.98|1715 Ducado de Saxe-Eis;1732 Ducado de Saxe-Eis
Philippsburg 8.45 49.23|1715 Principado-Bispado de Esp;1732 Principado-Bispado de Esp
Kehl 7.81 48.57|1715 Margraviato de Baden;1732 Margraviato de Baden
Friburgo 7.85 47.99|1715 Monarquia;1732 Monarquia
São_Petersburgo 30.31 59.94|1715 Íngria (oc;1720 Íngria (oc;1721 Império Russo;1732 Império Russo
Moscou 37.62 55.75|1715 Czarado;1720 Czarado;1721 Império Russo;1732 Império Russo
Kazan 49.12 55.79|1715 Czarado;1721 Império Russo
Tobolsk 68.25 58.2|1715 Czarado;1721 Império Russo
Riga 24.1 56.95|1715 Estônia e Liv;1720 Estônia e Liv;1721 Império Russo;1732 Império Russo
Tallinn 24.75 59.44|1715 Estônia e Liv;1721 Império Russo
Helsinque 24.94 60.17|1715 Finlândia (oc;1720 Finlândia (oc;1721 Suécia;1732 Suécia
Turku 22.27 60.45|1715 Finlândia (oc;1721 Suécia
Vyborg 28.75 60.71|1715 Finlândia (oc;1720 Finlândia (oc;1721 Império Russo;1732 Império Russo
Savonlinna 28.88 61.87|1715 Finlândia (oc;1721 Suécia;1732 Suécia
Hamina 27.2 60.57|1721 Suécia;1732 Suécia
Belgrado 20.46 44.81|1715 Império Oto;1716 Império Oto;1717 Belgrado;1718 Monarquia;1732 Monarquia
Timișoara 21.23 45.75|1715 Império Oto;1716 Banato;1717 Banato;1718 Monarquia;1732 Monarquia
Kragujevac 20.92 44.02|1715 Império Oto;1716 Império Oto;1718 Monarquia;1732 Monarquia
Craiova 23.8 44.32|1715 Principado da Val;1717 Principado da Val;1718 Monarquia;1732 Monarquia
Bucareste 26.1 44.43|1715 Principado da Val;1732 Principado da Val
Iași 27.59 47.16|1715 Principado da Mol;1732 Principado da Mol
Nafplio 22.8 37.57|1715 Império Oto;1732 Império Oto
Corfu 19.92 39.62|1715 República de Ven;1732 República de Ven
Lêucade 20.7 38.83|1715 Império Oto;1716 República de Ven;1732 República de Ven
Preveza 20.75 38.96|1716 Império Oto;1717 República de Ven;1732 República de Ven
Kythira 23.0 36.2|1715 Império Oto;1717 Império Oto;1718 República de Ven;1732 República de Ven
Imotski 17.21 43.45|1715 Império Oto;1716 Império Oto;1717 República de Ven;1732 República de Ven
Perth -3.43 56.4|1715 Escócia (lev;1716 Reino da Grã;1732 Reino da Grã
Edimburgo -3.2 55.94|1715 Reino da Grã;1732 Reino da Grã
Inverness -4.22 57.48|1715 Reino da Grã;1732 Reino da Grã
San_Sebastián -1.98 43.32|1715 Reino da Esp/Espanha;1718 Reino da Esp/Espanha;1719 Guipúscoa;1720 Reino da Esp/Espanha
Barcelona 2.17 41.39|1715 Reino da Esp/Espanha;1732 Reino da Esp/Espanha
Maó 4.27 39.89|1715 Minorca (brit;1732 Minorca (brit
Nikopol 34.4 47.57|1715 Sich;1732 Sich
Azov 39.42 47.11|1715 Azov (fort;1732 Azov (fort
Tbilisi 44.79 41.72|1715 Reinos de Kartli e Kakheti (vassalos da P;1722 Reinos de Kartli e Kakheti (vassalos da P;1723 Reinos de Kartli e Kakheti (vassalos oto;1732 Reinos de Kartli e Kakheti (vassalos oto
Yerevan 44.51 40.18|1715 Pérsia;1723 Pérsia;1724 Leste do Cáu;1732 Leste do Cáu
Ganja 46.36 40.68|1715 Pérsia;1724 Pérsia;1725 Leste do Cáu;1732 Leste do Cáu
Kapan 46.41 39.2|1715 Pérsia;1722 Siunique;1729 Siunique;1730 Leste do Cáu
Şamaxı 48.64 40.63|1715 Pérsia;1720 Pérsia;1721 Shirvan;1722 Shirvan;1723 Leste do Cáu;1732 Leste do Cáu
Derbent 48.29 42.06|1715 Pérsia;1721 Pérsia;1722 Costa do Cás;1732 Costa do Cás
Baku 49.87 40.41|1715 Pérsia;1722 Pérsia;1723 Costa do Cás;1732 Costa do Cás
Rasht 49.58 37.28|1715 Pérsia;1721 Pérsia;1722 Guil/Costa;1731 Guil/Costa;1732 Pérsia
Tabriz 46.29 38.08|1715 Pérsia;1724 Pérsia;1725 Oeste da P;1729 Oeste da P;1730 Pérsia;1731 Oeste da P;1732 Pérsia
Hamadã 48.51 34.8|1723 Pérsia;1724 Oeste da P;1729 Oeste da P;1730 Pérsia;1731 Oeste da P;1732 Pérsia
Isfahan 51.67 32.65|1715 Pérsia;1721 Pérsia;1722 Império Hot;1728 Império Hot;1729 Pérsia;1732 Pérsia
Shiraz 52.54 29.6|1715 Pérsia;1723 Pérsia;1724 Império Hot;1729 Império Hot;1730 Pérsia
Teerã 51.40 35.69|1715 Pérsia;1724 Pérsia;1725 Império Hot;1728 Império Hot;1729 Pérsia
Kerman 57.08 30.28|1715 Pérsia;1721 Pérsia;1732 Pérsia
Gorgan 54.44 36.84|1715 Pérsia;1732 Pérsia
Mashhad 59.6 36.3|1715 Pérsia;1721 Pérsia;1722 Mashhad;1725 Mashhad;1726 Pérsia;1732 Pérsia
Herat 62.2 34.35|1715 Pérsia;1716 Sultanato Sad;1728 Sultanato Sad;1729 Pérsia;1730 Sultanato Sad;1731 Sultanato Sad;1732 Pérsia
Kandahar 65.7 31.62|1715 Kandahar;1721 Kandahar;1722 Império Hot;1724 Império Hot;1725 Kandahar;1732 Kandahar
Cabul 69.17 34.53|1715 Império Mog;1732 Império Mog
Hyderabad 78.47 17.38|1715 Império Mog;1723 Império Mog;1724 Estado de Hyd;1732 Estado de Hyd
Machilipatnam 81.14 16.19|1715 Império Mog;1723 Império Mog;1724 Estado de Hyd
Murshidabad 88.27 24.18|1715 Império Mog;1716 Império Mog;1717 Nababado de Ben;1732 Nababado de Ben
Cuttack 85.88 20.46|1715 Império Mog;1717 Nababado de Ben;1732 Nababado de Ben
Patna 85.14 25.6|1715 Império Mog;1732 Nababado de Ben/Império Mog
Lucknow 80.95 26.85|1715 Império Mog;1721 Império Mog;1722 Awadh;1732 Awadh
Benares 82.97 25.32|1715 Império Mog;1727 Império Mog;1728 Awadh;1732 Awadh
Bharatpur 77.49 27.22|1715 Império Mog;1721 Império Mog;1722 Reino de Bha;1732 Reino de Bha
Pune 73.86 18.52|1715 Confederação Mar;1732 Confederação Mar
Nashik 73.79 20.0|1715 Império Mog;1718 Império Mog;1719 Confederação Mar;1732 Confederação Mar
Surat 72.83 21.2|1715 Império Mog;1732 Império Mog
Bharuch 72.99 21.7|1715 Império Mog;1732 Império Mog
Trivandrum 76.94 8.52|1715 Reino de Ven;1728 Reino de Ven;1729 Reino de Tra;1732 Reino de Tra
Ramanathapuram 78.83 9.37|1715 Reino de Ram;1729 Reino de Ram;1730 Reinos mar;1732 Reinos mar
Sambalpur 83.97 21.47|1715 Reino de Sam;1732 Reino de Sam;1770 Reino de Sam
Balangir 83.49 20.72|1715 Reino de Sam;1732 Reino de Sam;1745 Reino de Sam;1770 Reino de Sam
Bhawanipatna 83.16 19.91|1715 Reino de Kal;1732 Reino de Kal;1750 Reino de Kal;1755 Confederação Mar
Lhasa 91.1 29.65|1715 Canato Kho;1716 Canato Kho;1717 Tibete;1719 Tibete;1720 Império Qing;1732 Império Qing
Xining 101.77 36.62|1715 Império Qing;1732 Império Qing
Golmud 94.9 36.4|1715 Canato Kho;1717 Kokonor;1723 Kokonor;1724 Império Qing;1732 Império Qing
Yining 81.33 43.92|1715 Canato Zun;1732 Canato Zun
Tashkent 69.25 41.3|1715 Canato Caz;1717 Canato Caz;1718 Zhuz Sên;1722 Zhuz Sên;1723 Tashkent;1732 Tashkent
Petropavl 69.15 54.0|1715 Canato Caz/Czar;1718 Zhuz Médio caz/Czar;1732 Zhuz Médio caz
Aktobe 57.2 50.28|1715 Canato Caz;1718 Zhuz Júnior cazaque;1730 Zhuz Júnior cazaque;1731 Zhuz Júnior cazaque (sob;1732 Zhuz Júnior cazaque (sob
Chiang_Mai 98.99 18.79|1715 Lan Na (vas;1726 Lan Na (vas;1727 Lan Na (Ch;1732 Lan Na (Ch
Siak 102.05 0.8|1715 Sultanato de Joh;1722 Sultanato de Joh;1723 Sultanato de Sia;1732 Sultanato de Sia
Surabaia 112.7 -7.3|1715 Sultanato de Mat;1717 Leste de J;1718 Leste de J;1719 Sultanato de Mat;1732 Sultanato de Mat
Malang 112.63 -7.98|1715 Sultanato de Mat;1717 Leste de J;1722 Leste de J;1723 Sultanato de Mat;1732 Sultanato de Mat
Surakarta 110.83 -7.57|1715 Sultanato de Mat;1732 Sultanato de Mat
Vĩnh_Long 105.97 10.25|1715 Reino do Cam;1731 Reino do Cam;1732 Cochinchina;1749 Cochinchina
Cần_Thơ 105.78 10.04|1715 Reino do Cam;1732 Reino do Cam;1738 Reino do Cam;1739 Cochinchina;1749 Cochinchina
Ouidah 2.09 6.4|1715 Reino de Uid;1726 Reino de Uid;1727 Reino do Dao;1732 Reino do Dao
Allada 2.15 6.66|1715 Reino de All;1723 Reino de All;1724 Reino do Dao;1732 Reino do Dao
Nsawam -0.35 5.81|1715 Reino de Akw;1729 Reino de Akw;1730 Estados ak;1732 Estados ak
Labé -12.28 11.32|1715 Povos;1724 Povos;1725 Imamato/Fut;1732 Imamato/Fut
Mombaça 39.67 -4.05|1715 Mascate;1727 Mascate;1728 Mombaça (Por;1729 Mascate;1732 Mascate
Maputo 32.57 -25.96|1721 Baía de Lou;1729 Baía de Lou
Orã -0.64 35.7|1715 Regência de Arg;1731 Regência de Arg;1732 Orã
Hofuf 49.59 25.38|1715 Emirado de Bani;1732 Emirado de Bani;1749 Emirado de Bani
Aden 45.03 12.79|1715 Imamato;1727 Imamato;1728 Sultanatos;1732 Sultanatos
Tiberíades 35.53 32.79|1715 Império Oto;1729 Império Oto;1730 Galileia;1732 Galileia
Riad 46.72 24.63|1715 Tribos;1732 Tribos
Savannah -81.09 32.08|1715 Nação Creek;1732 Nação Creek
Charleston -79.93 32.78|1715 Colônias;1731 Colônias;1732 Treze
Boston -71.06 42.36|1715 Colônias;1731 Colônias;1732 Treze
Natchez -91.4 31.56|1715 Natchez;1730 Natchez;1731 Luisiana;1732 Luisiana
Pensacola -87.2 30.42|1715 Fl/Vice-Reino da Nova;1718 Fl/Vice-Reino da Nova;1719 Pensacola;1721 Pensacola;1722 Fl/Vice-Reino da Nova
Nassau -77.35 25.06|1715 Bahamas (sem;1717 Bahamas (sem;1718 Índias Ocidentais Brit;1732 Índias Ocidentais Brit
Christiansted -64.7 17.74|1715 Santa Cruz (Fr;1732 Santa Cruz (Fr
Bogotá -74.08 4.61|1715 Vice-Reino do Peru;1717 Vice-Reino do Peru;1718 Vice-Reino de Nova Gr;1723 Vice-Reino de Nova Gr;1724 Vice-Reino do Peru;1732 Vice-Reino do Peru
Quito -78.5 -0.2|1717 Vice-Reino do Peru;1718 Vice-Reino de Nova Gr;1723 Vice-Reino de Nova Gr;1724 Vice-Reino do Peru
Caracas -66.9 10.48|1715 Províncias da V;1718 Vice-Reino de Nova Gr;1723 Vice-Reino de Nova Gr;1724 Províncias da V;1732 Províncias da V
Montevidéu -56.2 -34.88|1723 Montevidéu;1724 Vice-Reino do Peru;1732 Vice-Reino do Peru
Colônia_do_Sacramento -57.84 -34.47|1715 Vice-Reino do Peru;1716 Colônia do Sac;1732 Colônia do Sac
Assunção -57.6 -25.3|1715 Vice-Reino do Peru;1721 Vice-Reino do Peru;1722 Paraguai (rev;1724 Paraguai (rev;1725 Vice-Reino do Peru;1729 Vice-Reino do Peru;1730 Paraguai (rev;1732 Paraguai (rev
Rosário -60.65 -32.95|1715 Vice-Reino do Peru;1732 Vice-Reino do Peru;1749 Vice-Reino do Peru
Cuiabá -56.1 -15.6|1719 Estado do Bra;1732 Estado do Bra
Vila_Boa_de_Goiás -50.14 -15.93|1715 Povos;1725 Povos;1726 Estado do Bra;1732 Estado do Bra
Nuuk -51.74 64.18|1715 Groenlândia (in;1721 Groenlândia;1732 Groenlândia
Rajpipla 73.5 21.87|1715 Império Mog;1718 Império Mog;1719 Confederação Mar;1732 Confederação Mar
Gurramkonda 78.58 13.78|1715 Nababado de Cud;1732 Nababado de Cud;1745 Nababado de Cud
Brod 18.0 45.1|1715 Império Oto/Monarquia;1717 Império Oto/Monarquia;1718 Monarquia;1732 Monarquia
Gooty 77.65 15.12|1715 Império Mog;1723 Império Mog;1724 Nababado de Cud/Nababado de Sira/Estado de Hyd/Nababado do Carn;1732 Nababado de Cud/Nababado de Sira/Estado de Hyd/Nababado do Carn
Kyiv 30.52 50.45|1715 Czarado;1721 Império Russo;1732 Império Russo
Kharkiv 36.23 49.99|1715 Czarado;1721 Império Russo;1732 Império Russo
Orenburg 55.1 51.77|1715 Czarado;1721 Império Russo;1732 Império Russo
Midnapore 87.32 22.42|1715 Império Mog;1717 Nababado de Ben;1732 Nababado de Ben
Filadélfia -75.16 39.95|1715 Colônias;1731 Colônias;1732 Treze
Swellendam 20.44 -34.02|1715 Povos coi;1724 Povos coi;1725 Colônia do Cabo;1732 Colônia do Cabo
San_Antonio -98.49 29.42|1715 Lipan;1716 Vice-Reino da Nova;1732 Vice-Reino da Nova
Áden 45.0 12.79|1715 Imamato;1727 Imamato;1728 Sultanatos;1732 Sultanatos
Varanasi 83.0 25.32|1715 Império Mog;1727 Império Mog;1728 Awadh
Hyderabad_Decão 78.47 17.38|1715 Império Mog;1723 Império Mog;1724 Estado de Hyd
Beaufort -80.67 32.43|1715 Colônias/Nação Creek;1732 Treze/Nação Creek
Georgetown_SC -79.29 33.38|1715 Colônias;1732 Treze
Emden 7.21 53.37|1715 Principado da Frís;1723 Principado da Frís;1732 Principado da Frís
Munique 11.58 48.14|1715 Eleitorado da Bav;1723 Eleitorado da Bav;1732 Eleitorado da Bav
Frankfurt 8.68 50.11|1715 Cidade Livre;1723 Cidade Livre;1732 Cidade Livre
Breslávia 17.03 51.11|1715 Monarquia;1723 Monarquia;1732 Monarquia
Praga 14.42 50.09|1715 Monarquia;1723 Monarquia;1732 Monarquia
Dresden 13.74 51.05|1715 Eleitorado da Sax;1723 Eleitorado da Sax;1732 Eleitorado da Sax
Niš 21.9 43.32|1715 Império Oto;1723 Império Oto;1732 Império Oto
Sarajevo 18.41 43.86|1715 Império Oto;1723 Império Oto;1732 Império Oto
Bakhchysarai 33.86 44.75|1715 Canato da Crim;1723 Canato da Crim;1732 Canato da Crim
Petropavlovsk-Kamchatski 158.65 53.02|1715 Kamchatka;1723 Kamchatka;1732 Kamchatka
Merv 61.83 37.6|1715 Pérsia/Tribos;1723 Pérsia/Tribos;1732 Pérsia/Tribos
Lahore 74.34 31.55|1715 Império Mog;1723 Império Mog;1732 Império Mog
Multan 71.47 30.2|1715 Império Mog;1723 Império Mog;1732 Império Mog
Bahawalpur 71.68 29.4|1715 Império Mog;1723 Império Mog;1732 Império Mog
Srinagar 74.8 34.08|1715 Império Mog;1723 Império Mog;1732 Império Mog
Delhi 77.21 28.65|1715 Império Mog;1723 Império Mog;1732 Império Mog
Agra 78.02 27.18|1715 Império Mog;1723 Império Mog;1732 Império Mog
Jaipur 75.79 26.91|1715 Reinos rajputes (vas;1723 Reinos rajputes (vas;1732 Reinos rajputes (vas
Udaipur 73.68 24.58|1715 Reinos rajputes (vas;1723 Reinos rajputes (vas;1732 Reinos rajputes (vas
Ahmedabad 72.57 23.02|1715 Império Mog;1723 Império Mog;1732 Império Mog
Ujjain 75.77 23.18|1715 Império Mog/Confederação Mar;1723 Império Mog/Confederação Mar;1732 Império Mog/Confederação Mar
Thane 72.97 19.2|1715 Província do N;1723 Província do N;1732 Província do N
Bassein 72.83 19.37|1715 Província do N;1723 Província do N;1732 Província do N
Nagpur 79.09 21.15|1715 Reino de Deo;1723 Reino de Deo;1732 Reino de Deo
Madurai 78.12 9.92|1715 Reino de Mad;1723 Reino de Mad;1732 Reino de Mad
Kottayam 76.52 9.59|1715 Principados do c;1723 Principados do c;1732 Principados do c
Madras 80.28 13.08|1715 Índia (Comp;1723 Índia (Comp;1732 Índia (Comp
Pondicherry 79.8 11.93|1715 Índia Francesa;1723 Índia Francesa;1732 Índia Francesa
Arcot 79.33 12.9|1715 Nababado do Carn;1723 Nababado do Carn;1732 Nababado do Carn
Gingee 79.4 12.25|1715 Nababado do Carn;1723 Nababado do Carn;1732 Nababado do Carn
Tiruchirappalli 78.7 10.8|1715 Reino de Mad;1723 Reino de Mad;1732 Reino de Mad
Calcutá 88.36 22.57|1715 Índia (Comp;1723 Índia (Comp;1732 Índia (Comp
Bareilly 79.42 28.36|1715 Império Mog;1723 Império Mog;1732 Império Mog
Farrukhabad 79.58 27.40|1715 Nababado de Far;1723 Nababado de Far;1732 Nababado de Far
Karikal 79.83 10.92|1715 Reino de Than;1723 Reino de Than;1732 Reino de Than
Katmandu 85.32 27.71|1715 Reinos Malla;1723 Reinos Malla;1732 Reinos Malla
Kirkuk 44.39 35.47|1715 Império Oto;1723 Império Oto;1732 Império Oto
Bagdá 44.37 33.31|1715 Império Oto;1723 Império Oto;1732 Império Oto
Basra 47.8 30.5|1715 Império Oto;1723 Império Oto;1732 Império Oto
Ras_al-Khaimah 55.96 25.78|1715 Xeicados;1723 Xeicados;1732 Xeicados
Mascate 58.4 23.6|1715 Mascate e;1723 Mascate e;1732 Mascate e
Kuwait 47.98 29.37|1715 Emirado de Bani;1723 Emirado de Bani;1732 Emirado de Bani
Acre 35.08 32.93|1715 Império Oto;1723 Império Oto;1732 Império Oto
Haifa 34.99 32.82|1715 Império Oto;1723 Império Oto;1732 Império Oto
Cairo 31.24 30.04|1715 Egito/Império Oto;1723 Egito/Império Oto;1732 Egito/Império Oto
Girga 31.89 26.34|1715 Egito/Império Oto;1723 Egito/Império Oto;1732 Egito/Império Oto
Khiva 60.36 41.38|1715 Canato de Khiva;1723 Canato de Khiva;1732 Canato de Khiva
Bucara 64.42 39.77|1715 Canato de Buk;1723 Canato de Buk;1732 Canato de Buk
Kyzylorda 65.5 44.85|1715 Baixo Syr;1723 Baixo Syr;1732 Baixo Syr
Urumqi 87.6 43.8|1715 Canato Zun;1723 Canato Zun;1732 Canato Zun
Ava 95.98 21.86|1715 Reino de Toun;1723 Reino de Toun;1732 Reino de Toun
Pegu 96.48 17.34|1715 Reino de Toun;1723 Reino de Toun;1732 Reino de Toun
Yangon 96.15 16.8|1715 Reino de Toun;1723 Reino de Toun;1732 Reino de Toun
Prome 95.22 18.82|1715 Reino de Toun;1723 Reino de Toun;1732 Reino de Toun
Kuala_Selangor 101.28 3.33|1715 Sultanato de Joh;1723 Sultanato de Joh;1732 Sultanato de Joh
Yogyakarta 110.36 -7.8|1715 Sultanato de Mat;1723 Sultanato de Mat;1732 Sultanato de Mat
Serang 106.15 -6.15|1715 Sultanato de Ban;1723 Sultanato de Ban;1732 Sultanato de Ban
Hue 107.59 16.46|1715 Cochinchina;1723 Cochinchina;1732 Cochinchina
Kyebi -0.55 6.17|1715 Estados ak;1723 Estados ak;1732 Estados ak
Louisbourg -59.97 45.92|1715 Île-Royale (Fr;1723 Île-Royale (Fr;1732 Île-Royale (Fr
Halifax -63.57 44.65|1715 Nova Esc;1723 Nova Esc;1732 Nova Esc
Rio_Grande -52.1 -32.03|1715 Povos/Charrua/Minuano;1723 Povos/Charrua/Minuano;1732 Povos/Charrua/Minuano
Belém -48.5 -1.45|1715 Estado do Mar;1723 Estado do Mar;1732 Estado do Mar
Santo_Ângelo -54.26 -28.3|1715 Vice-Reino do Peru/Missões;1723 Vice-Reino do Peru/Missões;1732 Vice-Reino do Peru/Missões
Roatán -86.53 16.33|1715 Capitania-Geral da Gua;1723 Capitania-Geral da Gua;1732 Capitania-Geral da Gua
Castries -60.99 14.01|1715 Santa Lúcia (neu;1723 Santa Lúcia (neu;1732 Santa Lúcia (neu
Nioro -9.59 15.23|1715 Povos/Tribos;1723 Povos/Tribos;1732 Povos/Tribos
Porto_Alegre -51.23 -30.03|1715 Povos;1723 Povos;1732 Povos
Rampur 79.03 28.81|1715 Império Mog;1723 Império Mog;1732 Império Mog
Chicago -87.63 41.87|1715 Potawatomis;1723 Potawatomis;1732 Potawatomis
Baikonur 63.38 45.98|1715 Baixo Syr;1723 Baixo Syr;1732 Baixo Syr
Rivera -55.55 -30.9|1715 Vice-Reino do Peru/Povos;1723 Vice-Reino do Peru/Povos;1732 Vice-Reino do Peru/Povos
Masoller -55.19 -31.16|1715 Vice-Reino do Peru;1723 Vice-Reino do Peru;1732 Vice-Reino do Peru
Encarnação -55.87 -27.3|1715 Vice-Reino do Peru;1723 Vice-Reino do Peru;1732 Vice-Reino do Peru
Berlim 13.4 52.52|1715 Reino da Prús;1723 Reino da Prús;1732 Reino da Prús
Olivença -7.1 38.68|1715 Reino de Port;1723 Reino de Port;1732 Reino de Port
Poltava 34.55 49.59|1715 Hetmanato;1723 Hetmanato;1732 Hetmanato
Patiala 76.39 30.34|1715 Império Mog;1723 Império Mog;1732 Império Mog
Mysore 76.64 12.3|1715 Reino de Mys;1723 Reino de Mys;1732 Reino de Mys
Bednur 75.03 13.82|1715 Reino de Kel;1723 Reino de Kel;1732 Reino de Kel
Hetauda 85.03 27.43|1715 Reino de Makw;1723 Reino de Makw;1732 Reino de Makw
Gorkha 84.63 28.0|1715 Reino de Gor;1723 Reino de Gor;1732 Reino de Gor
Mrauk-U 93.2 20.59|1715 Reino de Mrauk;1723 Reino de Mrauk;1732 Reino de Mrauk
Mergui 98.6 12.44|1715 Reino de Ayu;1723 Reino de Ayu;1732 Reino de Ayu
Ayutthaya 100.57 14.35|1715 Reino de Ayu;1723 Reino de Ayu;1732 Reino de Ayu
Vientiane 102.6 17.97|1715 Reino de Vien;1723 Reino de Vien;1732 Reino de Vien
Saigon 106.7 10.78|1715 Cochinchina;1723 Cochinchina;1732 Cochinchina
Ha_Tien 104.49 10.38|1715 Principado de Hà;1723 Principado de Hà;1732 Principado de Hà
Kashgar 75.99 39.47|1715 Altishahr (cojas, sob suserania z;1723 Altishahr (cojas, sob suserania z;1732 Altishahr (cojas, sob suserania z
Yarkand 77.24 38.42|1715 Altishahr;1723 Altishahr;1732 Altishahr
Hami 93.51 42.82|1715 Império Qing;1723 Império Qing;1732 Império Qing
Pequim 116.4 39.9|1715 Império Qing;1723 Império Qing;1732 Império Qing
Quebec -71.21 46.81|1715 Nova França;1723 Nova França;1732 Nova França
Montreal -73.57 45.5|1715 Nova França;1723 Nova França;1732 Nova França
Charlottetown -63.13 46.24|1715 Ilha de São João (Fr;1723 Ilha de São João (Fr;1732 Ilha de São João (Fr
Saint_John -66.06 45.27|1715 Acádia;1723 Acádia;1732 Acádia
St_Johns -52.71 47.56|1715 Terra Nova;1723 Terra Nova;1732 Terra Nova
Pittsburgh -80.0 40.44|1715 Treze/Luisiana/Wyandots;1723 Treze/Luisiana/Wyandots;1732 Treze/Luisiana/Wyandots
Syracuse -76.15 43.05|1715 Confederação Haud;1723 Confederação Haud;1732 Confederação Haud
Echota -84.2 35.5|1715 Nação Cher;1723 Nação Cher;1732 Nação Cher
St_Augustine -81.31 29.89|1715 Flórida (Esp;1723 Flórida (Esp;1732 Flórida (Esp
Mobile -88.04 30.69|1715 Luisiana (Fr;1723 Luisiana (Fr;1732 Luisiana (Fr
Nova_Orleans -90.07 29.95|1715 Luisiana (Fr;1723 Luisiana (Fr;1732 Luisiana (Fr
Saint-Louis -16.5 16.03|1715 Senegal (Fr;1723 Senegal (Fr;1732 Senegal (Fr
Victoria_SC 55.45 -4.62|1715 */-;1723 */-;1732 */-
Port_Stanley -59.79 -51.52|1715 */-/Ilhas Mal;1723 */-/Ilhas Mal;1732 */-/Ilhas Mal
Paris 2.35 48.86|1715 Reino da França;1723 Reino da França;1732 Reino da França
Estrasburgo 7.75 48.58|1715 Reino da França;1723 Reino da França;1732 Reino da França
Mulhouse 7.34 47.75|1715 República de Mulhouse;1723 República de Mulhouse;1732 República de Mulhouse
Veneza 12.33 45.44|1715 República de Ven;1723 República de Ven;1732 República de Ven
Florença 11.25 43.77|1715 Grão-Ducado da Toscana;1723 Grão-Ducado da Toscana;1732 Grão-Ducado da Toscana
Lucca 10.5 43.84|1715 República de Luc;1723 República de Luc;1732 República de Luc
Roma 12.48 41.89|1715 Estados Papais;1723 Estados Papais;1732 Estados Papais
La_Valletta 14.51 35.9|1715 Malta;1723 Malta;1732 Malta
Berna 7.45 46.95|1715 Antiga Conf;1723 Antiga Conf;1732 Antiga Conf
Genebra 6.14 46.2|1715 República de Gen;1723 República de Gen;1732 República de Gen
Neuchâtel 6.93 46.99|1715 Principado de Neu;1723 Principado de Neu;1732 Principado de Neu
Viena 16.37 48.21|1715 Monarquia de Hab;1723 Monarquia de Hab;1732 Monarquia de Hab
Salzburgo 13.04 47.8|1715 Principado-Arce;1723 Principado-Arce;1732 Principado-Arce
Braunau 13.04 48.26|1715 Eleitorado da Bav;1723 Eleitorado da Bav;1732 Eleitorado da Bav
Budapeste 19.05 47.5|1715 Monarquia de Hab;1723 Monarquia de Hab;1732 Monarquia de Hab
Suceava 26.25 47.65|1715 Principado da Mol;1723 Principado da Mol;1732 Principado da Mol
Lviv 24.03 49.84|1715 República das Duas;1723 República das Duas;1732 República das Duas
Cracóvia 19.94 50.06|1715 República das Duas;1723 República das Duas;1732 República das Duas
Spišská 20.44 49.0|1715 República das Duas/Monarquia de Hab;1723 República das Duas/Monarquia de Hab;1732 República das Duas/Monarquia de Hab
Varsóvia 21.01 52.23|1715 República das Duas;1723 República das Duas;1732 República das Duas
Gdańsk 18.65 54.35|1715 República das Duas;1723 República das Duas;1732 República das Duas
Vilnius 25.28 54.69|1715 República das Duas;1723 República das Duas;1732 República das Duas
Jelgava 23.72 56.65|1715 Ducado da Cur;1723 Ducado da Cur;1732 Ducado da Cur
Colônia 6.96 50.94|1715 Cidade Livre Imperial de Col;1723 Cidade Livre Imperial de Col;1732 Cidade Livre Imperial de Col
Bonn 7.1 50.74|1715 Eleitorado de Col;1723 Eleitorado de Col;1732 Eleitorado de Col
Trier 6.64 49.76|1715 Eleitorado de Tré;1723 Eleitorado de Tré;1732 Eleitorado de Tré
Mainz 8.27 50.0|1715 Eleitorado de Mog;1723 Eleitorado de Mog;1732 Eleitorado de Mog
Münster 7.63 51.96|1715 Principado-Bispado de Mün;1723 Principado-Bispado de Mün;1732 Principado-Bispado de Mün
Oldemburgo 8.21 53.14|1715 Condados de Old;1723 Condados de Old;1732 Condados de Old
Düsseldorf 6.78 51.22|1715 Ducado de Berg;1723 Ducado de Berg;1732 Ducado de Berg
Jülich 6.36 50.92|1715 Ducado de Jül;1723 Ducado de Jül;1732 Ducado de Jül
Mannheim 8.47 49.49|1715 Eleitorado do Pal;1723 Eleitorado do Pal;1732 Eleitorado do Pal
Karlsruhe 8.4 49.01|1715 Margraviato de Baden-Dur;1723 Margraviato de Baden-Dur;1732 Margraviato de Baden-Dur
Rastatt 8.2 48.86|1715 Margraviato de Baden-Baden;1723 Margraviato de Baden-Baden;1732 Margraviato de Baden-Baden
Stuttgart 9.18 48.78|1715 Ducado de Würt;1723 Ducado de Würt;1732 Ducado de Würt
Bayreuth 11.58 49.94|1715 Margraviato de Brandemburgo-B;1723 Margraviato de Brandemburgo-B;1732 Margraviato de Brandemburgo-B
Nuremberg 11.08 49.45|1715 Cidade Livre Imperial de Nur;1723 Cidade Livre Imperial de Nur;1732 Cidade Livre Imperial de Nur
Hamburgo 10.0 53.55|1715 Cidade Livre;1723 Cidade Livre;1732 Cidade Livre
Schwerin 11.41 53.63|1715 Ducado de Meck;1723 Ducado de Meck;1732 Ducado de Meck
Liège 5.57 50.63|1715 Principado-Bispado de Liè;1723 Principado-Bispado de Liè;1732 Principado-Bispado de Liè
Amsterdã 4.9 52.37|1715 República das Sete;1723 República das Sete;1732 República das Sete
Copenhague 12.57 55.68|1715 Dinamarca-Nor;1723 Dinamarca-Nor;1732 Dinamarca-Nor
Estocolmo 18.07 59.33|1715 Suécia;1723 Suécia;1732 Suécia
Londres -0.12 51.5|1715 Reino da Grã;1723 Reino da Grã;1732 Reino da Grã
Douglas -4.48 54.15|1715 Senhorio de Man;1723 Senhorio de Man;1732 Senhorio de Man
Dublin -6.26 53.35|1715 Reino da Irl;1723 Reino da Irl;1732 Reino da Irl
Madri -3.7 40.42|1715 Espanha;1723 Espanha;1732 Espanha
Turbat 63.05 26.0|1715 Canato de Kal;1723 Canato de Kal;1732 Canato de Kal
Atenas 23.73 37.98|1715 Império Oto;1723 Império Oto;1732 Império Oto
Cetinje 18.92 42.39|1715 Príncipe-Bispado de Mon;1723 Príncipe-Bispado de Mon;1732 Príncipe-Bispado de Mon
Kherson 32.61 46.64|1715 Canato da Cri/Sich/Império Oto;1723 Canato da Cri/Sich/Império Oto;1732 Canato da Cri/Sich/Império Oto
Istambul 28.98 41.01|1715 Império Oto;1723 Império Oto;1732 Império Oto
Melitopol 35.37 46.85|1715 Canato da Cri;1723 Canato da Cri;1732 Canato da Cri
Hlukhiv 33.91 51.68|1715 Hetmanato;1723 Hetmanato;1732 Hetmanato
Bila_Tserkva 30.11 49.8|1715 República das Duas;1723 República das Duas;1732 República das Duas
Elista 44.27 46.31|1715 Canato Cal;1723 Canato Cal;1732 Canato Cal
Kutaisi 42.7 42.25|1715 Reino de Ime;1723 Reino de Ime;1732 Reino de Ime
Damasco 36.29 33.51|1715 Império Oto;1723 Império Oto;1732 Império Oto
Jerusalém 35.23 31.78|1715 Império Oto;1723 Império Oto;1732 Império Oto
Meca 39.82 21.42|1715 Xerifado de Meca;1723 Xerifado de Meca;1732 Xerifado de Meca
Saná 44.21 15.35|1715 Imamato;1723 Imamato;1732 Imamato
Gwadar 62.33 25.12|1715 Canato de Kal;1723 Canato de Kal;1732 Canato de Kal
Leh 77.58 34.16|1715 Reino de Lad;1723 Reino de Lad;1732 Reino de Lad
Hyderabad-Sind 68.37 25.39|1715 Reino Kal/Sind/Kalhora/Reino dos Kal;1723 Reino Kal/Sind/Kalhora/Reino dos Kal;1732 Reino Kal/Sind/Kalhora/Reino dos Kal
Bhuj 69.67 23.25|1715 Reino de Kut;1723 Reino de Kut;1732 Reino de Kut
Mumbai 72.85 19.05|1715 Índia;1723 Índia;1732 Índia
Ranchi 85.33 23.36|1715 Chefias;1723 Chefias;1732 Chefias
Jabalpur 79.95 23.17|1715 Reino de Gar;1723 Reino de Gar;1732 Reino de Gar
Jagdalpur 82.02 19.08|1715 Reino de Bas;1723 Reino de Bas;1732 Reino de Bas
Kadapa 78.82 14.47|1715 Nababado de Cud;1723 Nababado de Cud;1732 Nababado de Cud
Chitradurga 76.4 14.23|1715 Chitra;1723 Chitra;1732 Chitra
Savanur 75.33 14.97|1715 Nababado de Sav;1723 Nababado de Sav;1732 Nababado de Sav
Cochim 76.28 9.97|1715 Reino de Coc/Cochim;1723 Reino de Coc/Cochim;1732 Reino de Coc/Cochim
Thanjavur 79.14 10.79|1715 Reino de Tha;1723 Reino de Tha;1732 Reino de Tha
Goa 73.9 15.5|1715 Goa;1723 Goa;1732 Goa
Colombo 79.86 6.93|1715 Ceilão Hol;1723 Ceilão Hol;1732 Ceilão Hol
Kandy 80.64 7.29|1715 Reino de Kandy;1723 Reino de Kandy;1732 Reino de Kandy
Galle 80.22 6.03|1715 Ceilão Hol;1723 Ceilão Hol;1732 Ceilão Hol
Jumla 82.18 29.27|1715 Reinos Bai;1723 Reinos Bai;1732 Reinos Bai
Almora 79.66 29.6|1715 Reino de Kum;1723 Reino de Kum;1732 Reino de Kum
Guwahati 91.75 26.18|1715 Reino Ahom;1723 Reino Ahom;1732 Reino Ahom
Imphal 93.94 24.81|1715 Reino de Man;1723 Reino de Man;1732 Reino de Man
Bangcoc 100.5 13.75|1715 Reino de Ayu;1723 Reino de Ayu;1732 Reino de Ayu
Patani 101.27 6.87|1715 Reino de Ayu/Sultanato de Pat;1723 Reino de Ayu/Sultanato de Pat;1732 Reino de Ayu/Sultanato de Pat
Luang_Prabang 102.13 19.89|1715 Reino de Lua;1723 Reino de Lua;1732 Reino de Lua
Champasak 105.87 14.89|1715 Reino de Cham;1723 Reino de Cham;1732 Reino de Cham
Phnom_Penh 104.92 11.56|1715 Reino do Cam;1723 Reino do Cam;1732 Reino do Cam
Hanói 105.85 21.03|1715 Đại Việt (dinastia Lê, senhores;1723 Đại Việt (dinastia Lê, senhores;1732 Đại Việt (dinastia Lê, senhores
Phan_Rang 108.99 11.57|1715 Panduranga/Champa/Principado de Cham/Cochinchina;1723 Panduranga/Champa/Principado de Cham/Cochinchina;1732 Panduranga/Champa/Principado de Cham/Cochinchina
Penang 100.33 5.41|1715 Kedah;1723 Kedah;1732 Kedah
Malaca 102.25 2.2|1715 Malaca;1723 Malaca;1732 Malaca
Jacarta 106.85 -6.2|1715 Índias Orientais Hol;1723 Índias Orientais Hol;1732 Índias Orientais Hol
Banyuwangi 114.37 -8.22|1715 Reino de Bla;1723 Reino de Bla;1732 Reino de Bla
Padang 100.35 -0.95|1715 Índias Orientais Hol;1723 Índias Orientais Hol;1732 Índias Orientais Hol
Bencoolen 102.26 -3.8|1715 Bencoolen;1723 Bencoolen;1732 Bencoolen
Ambon 128.18 -3.7|1715 Índias Orientais Hol;1723 Índias Orientais Hol;1732 Índias Orientais Hol
Cebu 123.89 10.3|1715 Filipinas;1723 Filipinas;1732 Filipinas
Jolo 121.0 6.05|1715 Sultanato de Sulu;1723 Sultanato de Sulu;1732 Sultanato de Sulu
Macau 113.55 22.2|1715 Macau;1723 Macau;1732 Macau
Tainan 120.2 23.0|1715 Império Qing;1723 Império Qing;1732 Império Qing
Tóquio 139.69 35.69|1715 Japão;1723 Japão;1732 Japão
Naha 127.68 26.21|1715 Reino de Ry/Reino das Ry/Ryukyu;1723 Reino de Ry/Reino das Ry/Ryukyu;1732 Reino de Ry/Reino das Ry/Ryukyu
Seul 126.98 37.57|1715 Reino de Jos;1723 Reino de Jos;1732 Reino de Jos
Argel 3.06 36.75|1715 Regência;1723 Regência;1732 Regência
Fez -5.0 34.03|1715 Marrocos;1723 Marrocos;1732 Marrocos
El_Jadida -8.5 33.25|1715 Mazagão;1723 Mazagão;1732 Mazagão
Túnis 10.17 36.8|1715 Beilhique;1723 Beilhique;1732 Beilhique
Trípoli-LY 13.19 32.89|1715 Paxalato de Trí;1723 Paxalato de Trí;1732 Paxalato de Trí
Murzuq 13.92 25.92|1715 Fezzan;1723 Fezzan;1732 Fezzan
Sennar 33.57 13.55|1715 Sultanato Funje;1723 Sultanato Funje;1732 Sultanato Funje
El_Obeid 30.22 13.18|1715 Sultanato Fun;1723 Sultanato Fun;1732 Sultanato Fun
El_Fasher 25.35 13.63|1715 Sultanato de Dar;1723 Sultanato de Dar;1732 Sultanato de Dar
Gondar 37.46 12.6|1715 Abissínia;1723 Abissínia;1732 Abissínia
Kilwa 39.51 -8.96|1715 Sultanato de Kil;1723 Sultanato de Kil;1732 Sultanato de Kil
Zanzibar 39.19 -6.16|1715 Mascate/Zanzibar;1723 Mascate/Zanzibar;1732 Mascate/Zanzibar
Quelimane 36.89 -17.88|1715 Moçambique/África Oriental Port;1723 Moçambique/África Oriental Port;1732 Moçambique/África Oriental Port
Luanda 13.23 -8.84|1715 Angola;1723 Angola;1732 Angola
Abomei 1.99 7.19|1715 Reino do Dao;1723 Reino do Dao;1732 Reino do Dao
Oió 3.93 7.85|1715 Império de Oió;1723 Império de Oió;1732 Império de Oió
Kano 8.52 12.0|1715 Estados hau;1723 Estados hau;1732 Estados hau
Kumasi -1.62 6.69|1715 Império Ax;1723 Império Ax;1732 Império Ax
Cidade_do_Cabo 18.42 -33.92|1715 Colônia do Cabo (Hol;1723 Colônia do Cabo (Hol;1732 Colônia do Cabo (Hol
Graaff-Reinet 24.53 -32.25|1715 Povos/Khoi/San;1723 Povos/Khoi/San;1732 Povos/Khoi/San
Antananarivo 47.52 -18.91|1715 Reino/Reinos de Ime;1723 Reino/Reinos de Ime;1732 Reino/Reinos de Ime
Port_Louis 57.5 -20.16|1715 Ilha de França/Maurício/Isle;1723 Ilha de França/Maurício/Isle;1732 Ilha de França/Maurício/Isle
Nova_York -74.0 40.71|1715 Treze/Província/Colônia;1723 Treze/Província/Colônia;1732 Treze/Província/Colônia
Richmond -77.44 37.54|1715 Treze/Província/Colônia;1723 Treze/Província/Colônia;1732 Treze/Província/Colônia
Lexington -84.5 38.04|1715 Reserva/Wyandots/Vale do Ohio;1723 Reserva/Wyandots;1732 Reserva/Wyandots
Columbus -83.0 39.96|1715 Wyandots/Vale do Ohio;1723 Wyandots;1732 Wyandots
Chattanooga -85.31 35.05|1715 Reserva/Nação Che;1723 Reserva/Nação Che;1732 Reserva/Nação Che
Montgomery -86.3 32.38|1715 Reserva/Nação Creek;1723 Reserva/Nação Creek;1732 Reserva/Nação Creek
Santa_Fé -105.94 35.69|1715 Vice-Reino da N;1723 Vice-Reino da N;1732 Vice-Reino da N
San_Francisco -122.42 37.77|1715 */-;1723 */-;1732 */-
San_Diego -117.16 32.72|1715 */-;1723 */-;1732 */-
Saint-Pierre -56.18 46.78|1715 São Pedro/Saint-P;1723 São Pedro/Saint-P;1732 São Pedro/Saint-P
Cidade_do_México -99.13 19.43|1715 Vice-Reino da N;1723 Vice-Reino da N;1732 Vice-Reino da N
Guatemala -90.51 14.63|1715 Capitania-Geral da Gua;1723 Capitania-Geral da Gua;1732 Capitania-Geral da Gua
Belize -88.2 17.5|1715 Assentamento;1723 Assentamento;1732 Assentamento
Kingston -76.79 17.97|1715 Jamaica/Índias Ocid;1723 Jamaica/Índias Ocid;1732 Jamaica/Índias Ocid
Santo_Domingo -69.9 18.48|1715 Santo Domingo (E;1723 Santo Domingo (E;1732 Santo Domingo (E
Porto_Príncipe -72.34 18.54|1715 Saint-Domingue;1723 Saint-Domingue;1732 Saint-Domingue
Pointe-à-Pitre -61.53 16.24|1715 Guadalupe;1723 Guadalupe;1732 Guadalupe
Basseterre-KN -62.72 17.3|1715 São Crist;1723 São Crist;1732 São Crist
Port_of_Spain -61.51 10.65|1715 Trinidad (E;1723 Trinidad (E;1732 Trinidad (E
Lima -77.04 -12.05|1715 Vice-Reino do Peru;1723 Vice-Reino do Peru;1732 Vice-Reino do Peru
Cusco -71.98 -13.52|1715 Vice-Reino do Peru;1723 Vice-Reino do Peru;1732 Vice-Reino do Peru
La_Paz -68.15 -16.5|1715 Vice-Reino do Peru;1723 Vice-Reino do Peru;1732 Vice-Reino do Peru
Potosí -65.75 -19.58|1715 Vice-Reino do Peru;1723 Vice-Reino do Peru;1732 Vice-Reino do Peru
Santiago -70.65 -33.46|1715 Capitania-Geral do Ch;1723 Capitania-Geral do Ch;1732 Capitania-Geral do Ch
Mendoza -68.84 -32.89|1715 Capitania-Geral do Ch;1723 Capitania-Geral do Ch;1732 Capitania-Geral do Ch
Temuco -72.6 -38.74|1715 Wallmapu;1723 Wallmapu;1732 Wallmapu
Buenos_Aires -58.38 -34.6|1715 Vice-Reino do Peru/Governorado do Rio;1723 Vice-Reino do Peru/Governorado do Rio;1732 Vice-Reino do Peru/Governorado do Rio
Rio_de_Janeiro -43.2 -22.9|1715 Estado do Bra;1723 Estado do Bra;1732 Estado do Bra
Caiena -52.33 4.92|1715 Guiana Fr;1723 Guiana Fr;1732 Guiana Fr
Georgetown -58.16 6.8|1715 Essequibo;1723 Essequibo;1732 Essequibo
Paramaribo -55.17 5.85|1715 Suriname;1723 Suriname;1732 Suriname
Sydney 151.21 -33.87|1715 Povos;1723 Povos;1732 Povos
Alice_Springs 133.88 -23.7|1715 Arrernte;1723 Arrernte;1732 Arrernte
Auckland 174.76 -36.85|1715 Nova Zel;1723 Nova Zel;1732 Nova Zel
Honolulu -157.86 21.31|1715 Reino/Reinos/Ilhas Hav;1723 Reino/Reinos/Ilhas Hav;1732 Reino/Reinos/Ilhas Hav
Papeete -149.57 -17.54|1715 Taiti/Reino/Povos;1723 Taiti/Reino/Povos;1732 Taiti/Reino/Povos'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in re.split(r';(?! )',r):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q in('-','*None') if x in('*','-') else q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
