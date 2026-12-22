"""Prova do bloco 1750-1762: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades39.py [b39-formas.json]"""
import json,re,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b39-formas.json')); S=[s for s in S if s['y0']<=1762]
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
T='''Bastia 9.45 42.7|1750 República de Gên;1755 República de Gên;1762 República de Gên
Corte 9.15 42.31|1750 Córsega (rev;1754 Córsega (rev;1755 República Corsa;1762 República Corsa
Maó 4.27 39.89|1750 Minorca (brit;1755 Minorca (brit;1756 Minorca (ocupação fr;1762 Minorca (ocupação fr
Dresden 13.74 51.05|1755 Eleitorado da Sax;1756 Eleitorado da Saxônia (ocupação p;1758 Eleitorado da Saxônia (ocupação p;1759 Eleitorado da Saxônia (ocupação a;1762 Eleitorado da Saxônia (ocupação a
Leipzig 12.37 51.34|1755 Eleitorado da Sax;1757 Eleitorado da Saxônia (ocupação p;1760 Eleitorado da Saxônia (ocupação p;1762 Eleitorado da Saxônia (ocupação p
Freiberg 13.34 50.91|1759 Eleitorado da Saxônia (ocupação p;1761 Eleitorado da Saxônia (ocupação a;1762 Eleitorado da Saxônia (ocupação p
Swidnica 16.49 50.84|1756 Reino da Prús;1757 Silésia (oc;1758 Reino da Prús;1760 Reino da Prús;1761 Silésia (oc;1762 Reino da Prús
Klodzko 16.66 50.43|1750 Reino da Prús;1759 Reino da Prús;1760 Silésia (oc;1762 Silésia (oc
Kolobrzeg 15.58 54.18|1758 Reino da Prús;1760 Reino da Prús;1761 Kolberg;1762 Reino da Prús
Kaliningrado 20.51 54.71|1757 Reino da Prús;1758 Prússia Oriental (oc;1761 Prússia Oriental (oc;1762 Reino da Prús
Klaipeda 21.14 55.71|1756 Reino da Prús;1758 Prússia Oriental (oc;1762 Reino da Prús
Olsztyn 20.48 53.78|1755 República das D;1760 República das D
Hanôver 9.73 52.37|1756 Eleitorado de Han;1757 Hanôver (oc;1758 Eleitorado de Han;1762 Eleitorado de Han
Göttingen 9.93 51.53|1757 Hanôver (oc;1758 Eleitorado de Han;1760 Hanôver (oc;1761 Hanôver (oc;1762 Eleitorado de Han
Stade 9.48 53.6|1757 Eleitorado de Han;1760 Eleitorado de Han
Kassel 9.5 51.31|1756 Landgraviato de Hesse-K;1757 Hesse-Kassel (oc;1759 Landgraviato de Hesse-K;1760 Hesse-Kassel (oc;1761 Hesse-Kassel (oc;1762 Landgraviato de Hesse-K
Hanau 8.92 50.13|1758 Landgraviato de Hesse-K;1759 Hanau (oc;1762 Hanau (oc
Frankfurt 8.68 50.11|1758 Cidade Livre de Fr;1759 Frankfurt (oc;1762 Frankfurt (oc
Braunschweig 10.53 52.26|1756 Principado de Bruns;1757 Brunsvique-W;1758 Principado de Bruns
Minden 8.92 52.29|1756 Reino da Prús;1757 Minden;1758 Reino da Prús;1759 Reino da Prús
Wesel 6.62 51.66|1756 Reino da Prús;1757 Cleves;1762 Cleves
Emden 7.21 53.37|1756 Reino da Prús;1757 Frísia Or;1758 Reino da Prús
Greifswald 13.38 54.09|1756 Pomerânia Sueca;1757 Pomerânia Sueca (oc;1758 Pomerânia Sueca
Stralsund 13.09 54.31|1757 Pomerânia Sueca;1762 Pomerânia Sueca
Berlim 13.4 52.52|1750 Reino da Prús;1757 Reino da Prús;1760 Reino da Prús;1762 Reino da Prús
Almeida -6.91 40.73|1761 Reino de Port;1762 Almeida
Bragança -6.76 41.81|1761 Reino de Port;1762 Reino de Port
Lisboa -9.14 38.72|1755 Reino de Port;1762 Reino de Port
Olivença -7.1 38.68|1750 Reino de Port;1762 Reino de Port
Kyiv 30.52 50.45|1750 Império Russo;1762 Império Russo
Poltava 34.55 49.59|1750 Hetmanato;1762 Hetmanato
Bakhchysarai 33.86 44.75|1750 Canato da Crim;1762 Canato da Crim
Petropavlovsk-Kamchatski 158.65 53.02|1750 Kamchatka;1755 Kamchatka;1756 Império Russo;1762 Império Russo
Tbilisi 44.79 41.72|1750 Reino de Kartli;1761 Reino de Kartli;1762 Reino de Kartli-K
Telavi 45.47 41.92|1750 Reino de Kakheti;1761 Reino de Kakheti;1762 Reino de Kartli-K
Yerevan 44.51 40.18|1750 Canato;1762 Canato
Isfahan 51.67 32.65|1750 Isfahan;1751 Império Zande;1753 Domínio de Azad;1755 Império Zande;1756 Domínio dos Qajar;1757 Domínio dos Qajar;1758 Império Zande;1762 Império Zande
Shiraz 52.54 29.6|1750 Pérsia;1754 Império Zande;1758 Império Zande;1762 Império Zande
Tabriz 46.29 38.08|1750 Pérsia;1753 Domínio de Azad;1757 Domínio dos Qajar;1760 Azerbaijão;1762 Império Zande
Urmia 45.08 37.55|1752 Domínio de Azad;1757 Domínio dos Qajar;1762 Azerbaijão
Gorgan 54.44 36.84|1750 Domínio dos Qajar;1758 Domínio dos Qajar;1759 Império Zande
Teerã 51.39 35.69|1752 Império Zande;1756 Domínio dos Qajar;1759 Império Zande
Kerman 57.08 30.28|1755 Pérsia;1762 Império Zande
Mashhad 59.6 36.3|1750 Mashhad;1762 Mashhad
Herat 62.2 34.35|1750 Império Dur;1762 Império Dur
Kuwait 47.98 29.37|1750 Emirado de Bani;1752 Kuwait;1762 Kuwait
Riad 46.72 24.63|1750 Riade;1762 Riade
Acre 35.08 32.93|1750 Galileia;1762 Galileia
Haifa 34.99 32.82|1755 Império Oto;1762 Galileia
Lahore 74.34 31.55|1750 Império Mog;1751 Império Mog;1752 Império Dur;1757 Império Dur;1758 Confederação Mar;1759 Império Dur;1761 Punjab (disp;1762 Punjab (disp
Patiala 76.39 30.34|1750 Império Mog;1756 Império Mog;1757 Império Dur;1758 Confederação Mar;1760 Império Dur;1762 Punjab (disp
Multan 71.47 30.2|1751 Império Mog;1753 Império Dur;1758 Confederação Mar;1762 Império Dur
Srinagar 74.8 34.08|1751 Império Mog;1752 Império Dur;1762 Império Dur
Delhi 77.21 28.65|1750 Império Mog;1757 Império Mog;1760 Confederação Mar;1761 Império Mog
Panipat 76.97 29.39|1759 Império Mog;1760 Confederação Mar;1761 Império Mog
Agra 78.02 27.18|1755 Império Mog;1761 Reino de Bharat;1762 Reino de Bharat
Najibabad 78.33 29.61|1752 Rohilkhand;1755 Rohillas;1762 Rohillas
Lucknow 80.95 26.85|1750 Awadh;1762 Awadh
Patna 85.14 25.6|1750 Nababado de Bengala;1756 Nababado de Bengala;1757 Nababado de Bengala (tut;1762 Nababado de Bengala (tut
Calcutá 88.36 22.57|1755 Índia (Comp;1756 Nababado de Beng;1757 Índia (Comp;1762 Índia (Comp
Chandannagar 88.37 22.87|1755 Nababado de Beng/Índia Fr;1757 Índia Francesa (oc;1762 Índia Francesa (oc
Midnapore 87.32 22.42|1750 Nababado de Beng;1759 Nababado de Beng;1760 Índia (Comp
Chittagong 91.83 22.34|1759 Nababado de Beng;1760 Índia (Comp;1762 Índia (Comp
Daca 90.41 23.71|1755 Nababado de Bengala;1760 Nababado de Bengala (tut
Cuttack 85.88 20.46|1750 Orissa;1751 Confederação Mar;1762 Confederação Mar
Visakhapatnam 83.3 17.69|1752 Estado de Hyd;1753 Índia Francesa;1758 Índia Francesa;1759 Estado de Hyd
Machilipatnam 81.14 16.19|1750 Índia Francesa;1758 Índia Francesa;1759 Índia (Comp
Madras 80.28 13.08|1750 Índia (Comp;1758 Índia (Comp;1762 Índia (Comp
Pondicherry 79.8 11.93|1750 Índia Francesa;1760 Índia Francesa;1761 Índia Francesa (oc;1762 Índia Francesa (oc
Arcot 79.33 12.9|1757 Nababado do Carn;1758 Índia Francesa;1759 Índia Francesa;1760 Nababado do Carn
Gingee 79.4 12.25|1750 Índia Francesa;1760 Índia Francesa;1761 Nababado do Carn
Tiruchirappalli 78.7 10.8|1752 Nababado do Carn;1762 Nababado do Carn
Surat 72.83 21.19|1750 Nababado de Sur;1758 Nababado de Sur;1759 Índia (Comp
Ahmedabad 72.57 23.02|1752 Império Mog;1754 Confederação Mar;1756 Império Mog;1758 Confederação Mar
Pune 73.86 18.52|1750 Confederação Mar;1762 Confederação Mar
Bijapur 75.71 16.83|1759 Estado de Hyd;1760 Confederação Mar
Sira 76.9 13.74|1756 Nababado de Sira;1758 Confederação Mar;1761 Reino de Mys
Mysore 76.64 12.3|1750 Reino de Mys;1762 Reino de Mys
Bednur 75.03 13.82|1750 Reino de Kel;1762 Reino de Kel
Mangalore 74.84 12.87|1755 Reino de Kel;1762 Reino de Kel
Katmandu 85.32 27.71|1750 Reinos Malla;1762 Reinos Malla
Hetauda 85.03 27.43|1750 Reino de Makw;1761 Reino de Makw;1762 Reino de Gor
Gorkha 84.63 28.0|1750 Reino de Gor;1762 Reino de Gor
Ava 95.98 21.86|1750 Reino de Toun;1751 Reino de Toun;1752 Reino de Hant;1753 Reino de Hant;1754 Reino de Konb;1757 Reino da Birm;1762 Reino da Birm
Shwebo 95.7 22.57|1751 Reino de Toun;1752 Reino de Konb;1757 Reino da Birm
Yangon 96.15 16.8|1750 Reino de Hant;1754 Reino de Hant;1755 Reino de Konb;1757 Reino da Birm
Pegu 96.48 17.34|1750 Reino de Hant;1756 Reino de Hant;1757 Reino da Birm
Prome 95.22 18.82|1750 Reino de Hant;1754 Reino de Konb;1757 Reino da Birm
Mrauk-U 93.2 20.59|1750 Reino de Mrauk;1762 Reino de Mrauk
Mergui 98.6 12.44|1750 Reino de Ayu;1762 Reino de Ayu
Chiang_Mai 98.98 18.79|1750 Lan Na (Ch;1762 Lan Na (Ch
Ayutthaya 100.57 14.35|1750 Reino de Ayu;1762 Reino de Ayu
Vientiane 102.6 17.97|1750 Reino de Vien;1762 Reino de Vien
Saigon 106.7 10.78|1750 Cochinchina;1762 Cochinchina
Soc_Trang 105.97 9.6|1755 Reino do Camb;1756 Reino do Camb;1757 Cochinchina;1762 Cochinchina
Ha_Tien 104.49 10.38|1750 Principado de Hà;1762 Principado de Hà
Yogyakarta 110.36 -7.8|1750 Mataram;1754 Mataram;1755 Índias Or;1762 Índias Or
Surakarta 110.83 -7.57|1750 Índias Or;1762 Índias Or
Manila 120.98 14.6|1755 Filipinas;1761 Filipinas;1762 Manila (oc
Yining 81.33 43.92|1750 Canato Zun;1754 Canato Zun;1755 Zungária;1756 Zungária;1757 Império Qing;1762 Império Qing
Urumqi 87.6 43.8|1750 Canato Zun;1755 Zungária;1757 Império Qing;1762 Império Qing
Kashgar 75.99 39.47|1750 Altishahr (cojas, sob suserania z;1754 Altishahr (cojas, sob suserania z;1755 Altishahr (cojas, sob suserania Q;1757 Altishahr (rev;1758 Altishahr (rev;1759 Império Qing;1762 Império Qing
Yarkand 77.24 38.42|1750 Altishahr;1758 Altishahr;1759 Império Qing
Hami 93.51 42.82|1750 Império Qing;1762 Império Qing
Pequim 116.4 39.9|1750 Império Qing;1762 Império Qing
Lhasa 91.1 29.65|1750 Império Qing/Tibete;1762 Império Qing/Tibete
Quebec -71.21 46.81|1750 Nova França;1758 Nova França;1759 Canadá (oc;1760 Canadá (oc;1762 Canadá (oc
Montreal -73.57 45.5|1750 Nova França;1759 Nova França;1760 Canadá (oc;1762 Canadá (oc
Detroit -83.05 42.33|1755 Nova França/Luisiana/Wyandots/Ojíbuas/Potawatomis;1762 Canadá (oc/Luisiana/Wyandots/Ojíbuas/Potawatomis
Louisbourg -59.97 45.92|1750 Île-Royale (Fr;1757 Île-Royale (Fr;1758 Île-Royale (oc;1762 Île-Royale (oc
Charlottetown -63.13 46.24|1750 Ilha de São João (Fr;1757 Ilha de São João (Fr;1758 Ilha de São João (br;1762 Ilha de São João (br
Halifax -63.57 44.65|1750 Nova Esc;1762 Nova Esc
Saint_John -66.06 45.27|1750 Acádia;1754 Acádia;1755 Nova Esc;1762 Nova Esc
St_Johns -52.71 47.56|1750 Terra Nova;1762 Terra Nova/Terra Nova (
Pittsburgh -80.0 40.44|1750 Treze/Luisiana/Wyandots;1754 Vale do Ohio;1757 Vale do Ohio;1758 Treze/Luisiana/Wyandots;1762 Treze/Luisiana/Wyandots
Erie -80.09 42.13|1753 Vale do Ohio;1758 Vale do Ohio;1762 Treze/Confederação Haud/Luisiana
Fort_Niagara -79.05 43.26|1755 Confederação Haud;1758 Confederação Haud;1762 Confederação Haud
Ticonderoga -73.42 43.85|1755 Nova França;1758 Nova França;1759 Treze;1762 Treze/Canadá (oc
Boston -71.06 42.36|1750 Treze;1762 Treze
Filadélfia -75.17 39.95|1750 Treze;1762 Treze
Savannah -81.09 32.08|1750 Treze;1762 Treze
Syracuse -76.15 43.05|1750 Confederação Haud;1762 Confederação Haud
Echota -84.2 35.5|1750 Nação Cher;1762 Nação Cher
St_Augustine -81.31 29.89|1750 Flórida (Esp;1762 Flórida (Esp
Pensacola -87.2 30.42|1750 Flórida (Esp;1762 Flórida (Esp
Mobile -88.04 30.69|1750 Luisiana (Fr;1762 Luisiana (Fr
Nova_Orleans -90.07 29.95|1750 Luisiana (Fr;1762 Luisiana (Fr
Havana -82.37 23.13|1761 Cuba (Esp;1762 Havana
Santiago_de_Cuba -75.82 20.02|1761 Cuba (Esp;1762 Cuba (Esp
Castries -60.99 14.01|1750 Santa Lúcia (neu;1757 Santa Lúcia (Fr;1762 Santa Lúcia (oc
Roseau -61.39 15.3|1755 Dominica (Fr;1761 Dominica (oc;1762 Dominica (oc
Saint_Georges -61.75 12.05|1755 Granada (Fr;1762 Granada (oc
Kingstown -61.22 13.16|1755 São Vicente (car;1762 São Vicente (oc
Basse-Terre -61.73 16.0|1758 Guadalupe;1759 Guadalupe (oc;1762 Guadalupe (oc
Fort-de-France -61.07 14.6|1761 Martinica;1762 Martinica (oc
Scarborough -60.74 11.18|1755 Tobago (neu;1762 Tobago (neu
Colônia_do_Sacramento -57.84 -34.47|1750 Colônia do Sac;1761 Colônia do Sac;1762 Vice-Reino do Peru
Rio_Grande -52.1 -32.03|1750 Estado do Bra;1762 Estado do Bra
Santo_Ângelo -54.26 -28.3|1750 Vice-Reino do Peru/Missões;1754 Sete Povos das Missões (res;1755 Sete Povos das Missões (res;1756 Sete Povos das Missões (oc;1760 Sete Povos das Missões (oc;1761 Vice-Reino do Peru/Missões
Belém -48.5 -1.45|1750 Estado do Mar;1751 Estado do Gr;1762 Estado do Gr
Saint-Louis -16.5 16.03|1750 Senegal (Fr;1757 Senegal (Fr;1758 Senegâmbia;1762 Senegâmbia
Victoria_SC 55.45 -4.62|1750 */-;1756 Seicheles;1762 Seicheles
Port_Stanley -59.79 -51.52|1750 */-/Ilhas Mal;1762 */-/Ilhas Mal
Nioro -9.59 15.23|1751 Povos/Tribos;1755 Reino de Kaa;1762 Reino de Kaa
Paris 2.35 48.86|1750 Reino da França;1756 Reino da França;1762 Reino da França
Nancy 6.18 48.69|1750 Ducado da Lor/Ducados da Lor/Lorena/Reino da França;1756 Ducado da Lor/Ducados da Lor/Lorena/Reino da França;1762 Ducado da Lor/Ducados da Lor/Lorena/Reino da França
Estrasburgo 7.75 48.58|1750 Reino da França;1756 Reino da França;1762 Reino da França
Mulhouse 7.34 47.75|1750 República de Mulhouse;1756 República de Mulhouse;1762 República de Mulhouse
Montbéliard 6.8 47.51|1750 Condado de Mont;1756 Condado de Mont;1762 Condado de Mont
Turim 7.68 45.07|1750 Reino da Sardenha;1756 Reino da Sardenha;1762 Reino da Sardenha
Nice 7.26 43.7|1750 Reino da Sardenha;1756 Reino da Sardenha;1762 Reino da Sardenha
Gênova 8.93 44.41|1750 República de Gên;1756 República de Gên;1762 República de Gên
Milão 9.19 45.46|1750 Monarquia de Hab;1756 Monarquia de Hab;1762 Monarquia de Hab
Módena 10.93 44.65|1750 Ducado de Mód;1756 Ducado de Mód;1762 Ducado de Mód
Parma 10.33 44.8|1750 Ducado de Parma;1756 Ducado de Parma;1762 Ducado de Parma
Veneza 12.33 45.44|1750 República de Ven;1756 República de Ven;1762 República de Ven
Florença 11.25 43.77|1750 Grão-Ducado da Toscana;1756 Grão-Ducado da Toscana;1762 Grão-Ducado da Toscana
Lucca 10.5 43.84|1750 República de Luc;1756 República de Luc;1762 República de Luc
Roma 12.48 41.89|1750 Estados Papais;1756 Estados Papais;1762 Estados Papais
Nápoles 14.27 40.85|1750 Reino de Náp;1756 Reino de Náp;1762 Reino de Náp
Palermo 13.36 38.12|1750 Reino da Sic;1756 Reino da Sic;1762 Reino da Sic
La_Valletta 14.51 35.9|1750 Malta;1756 Malta;1762 Malta
Berna 7.45 46.95|1750 Antiga Conf;1756 Antiga Conf;1762 Antiga Conf
Genebra 6.14 46.2|1750 República de Gen;1756 República de Gen;1762 República de Gen
Neuchâtel 6.93 46.99|1750 Principado de Neu;1756 Principado de Neu;1762 Principado de Neu
Viena 16.37 48.21|1750 Monarquia de Hab;1756 Monarquia de Hab;1762 Monarquia de Hab
Salzburgo 13.04 47.8|1750 Principado-Arce;1756 Principado-Arce;1762 Principado-Arce
Braunau 13.04 48.26|1750 Eleitorado da Bav;1756 Eleitorado da Bav;1762 Eleitorado da Bav
Praga 14.42 50.09|1750 Monarquia de Hab;1756 Monarquia de Hab;1762 Monarquia de Hab
Breslávia 17.03 51.11|1750 Reino da Prús;1756 Reino da Prús;1762 Reino da Prús
Opava 17.9 49.94|1750 Monarquia de Hab;1756 Monarquia de Hab;1762 Monarquia de Hab
Budapeste 19.05 47.5|1750 Monarquia de Hab;1756 Monarquia de Hab;1762 Monarquia de Hab
Belgrado 20.46 44.81|1750 Império Oto;1756 Império Oto;1762 Império Oto
Timișoara 21.23 45.75|1750 Monarquia de Hab;1756 Monarquia de Hab;1762 Monarquia de Hab
Suceava 26.25 47.65|1750 Principado da Mol;1756 Principado da Mol;1762 Principado da Mol
Lviv 24.03 49.84|1750 República das Duas;1756 República das Duas;1762 República das Duas
Cracóvia 19.94 50.06|1750 República das Duas;1756 República das Duas;1762 República das Duas
Spišská 20.44 49.0|1750 República das Duas/Monarquia de Hab;1756 República das Duas/Monarquia de Hab;1762 República das Duas/Monarquia de Hab
Varsóvia 21.01 52.23|1750 República das Duas;1756 República das Duas;1762 República das Duas
Gdańsk 18.65 54.35|1750 República das Duas;1756 República das Duas;1762 República das Duas
Vilnius 25.28 54.69|1750 República das Duas;1756 República das Duas;1762 República das Duas
Jelgava 23.72 56.65|1750 Ducado da Cur;1756 Ducado da Cur;1762 Ducado da Cur
Riga 24.11 56.95|1750 Império Russo;1756 Império Russo;1762 Império Russo
Colônia 6.96 50.94|1750 Cidade Livre Imperial de Col;1756 Cidade Livre Imperial de Col;1762 Cidade Livre Imperial de Col
Bonn 7.1 50.74|1750 Eleitorado de Col;1756 Eleitorado de Col;1762 Eleitorado de Col
Trier 6.64 49.76|1750 Eleitorado de Tré;1756 Eleitorado de Tré;1762 Eleitorado de Tré
Mainz 8.27 50.0|1750 Eleitorado de Mog;1756 Eleitorado de Mog;1762 Eleitorado de Mog
Münster 7.63 51.96|1750 Principado-Bispado de Mün;1756 Principado-Bispado de Mün;1762 Principado-Bispado de Mün
Oldemburgo 8.21 53.14|1750 Condados de Old;1756 Condados de Old;1762 Condados de Old
Kiel 10.13 54.32|1750 Ducado de Holstein-G;1756 Ducado de Holstein-G;1762 Ducado de Holstein-G
Düsseldorf 6.78 51.22|1750 Ducado de Berg;1756 Ducado de Berg;1762 Ducado de Berg
Jülich 6.36 50.92|1750 Ducado de Jül;1756 Ducado de Jül;1762 Ducado de Jül
Mannheim 8.47 49.49|1750 Eleitorado do Pal;1756 Eleitorado do Pal;1762 Eleitorado do Pal
Munique 11.58 48.14|1750 Eleitorado da Bav;1756 Eleitorado da Bav;1762 Eleitorado da Bav
Karlsruhe 8.4 49.01|1750 Margraviato de Baden-Dur;1756 Margraviato de Baden-Dur;1762 Margraviato de Baden-Dur
Rastatt 8.2 48.86|1750 Margraviato de Baden-Baden;1756 Margraviato de Baden-Baden;1762 Margraviato de Baden-Baden
Stuttgart 9.18 48.78|1750 Ducado de Würt;1756 Ducado de Würt;1762 Ducado de Würt
Bayreuth 11.58 49.94|1750 Margraviato de Brandemburgo-B;1756 Margraviato de Brandemburgo-B;1762 Margraviato de Brandemburgo-B
Nuremberg 11.08 49.45|1750 Cidade Livre Imperial de Nur;1756 Cidade Livre Imperial de Nur;1762 Cidade Livre Imperial de Nur
Hamburgo 10.0 53.55|1750 Cidade Livre;1756 Cidade Livre;1762 Cidade Livre
Schwerin 11.41 53.63|1750 Ducado de Meck;1756 Ducado de Meck;1762 Ducado de Meck
Bruxelas 4.35 50.85|1750 Monarquia de Hab;1756 Monarquia de Hab;1762 Monarquia de Hab
Liège 5.57 50.63|1750 Principado-Bispado de Liè;1756 Principado-Bispado de Liè;1762 Principado-Bispado de Liè
Luxemburgo 6.13 49.61|1750 Monarquia de Hab;1756 Monarquia de Hab;1762 Monarquia de Hab
Amsterdã 4.9 52.37|1750 República das Sete;1756 República das Sete;1762 República das Sete
Maastricht 5.69 50.85|1750 República das Sete;1756 República das Sete;1762 República das Sete
Copenhague 12.57 55.68|1750 Dinamarca-Nor;1756 Dinamarca-Nor;1762 Dinamarca-Nor
Estocolmo 18.07 59.33|1750 Suécia;1756 Suécia;1762 Suécia
Helsinque 24.94 60.17|1750 Suécia;1756 Suécia;1762 Suécia
Vyborg 28.75 60.71|1750 Império Russo;1756 Império Russo;1762 Império Russo
Londres -0.12 51.5|1750 Reino da Grã;1756 Reino da Grã;1762 Reino da Grã
Douglas -4.48 54.15|1750 Senhorio de Man;1756 Senhorio de Man;1762 Senhorio de Man
Dublin -6.26 53.35|1750 Reino da Irl;1756 Reino da Irl;1762 Reino da Irl
Madri -3.7 40.42|1750 Espanha;1756 Espanha;1762 Espanha
Turbat 63.05 26.0|1750 Canato de Kal;1756 Canato de Kal;1762 Canato de Kal
Corfu 19.85 39.62|1750 República de Ven;1756 República de Ven;1762 República de Ven
Atenas 23.73 37.98|1750 Império Oto;1756 Império Oto;1762 Império Oto
Cetinje 18.92 42.39|1750 Príncipe-Bispado de Mon;1756 Príncipe-Bispado de Mon;1762 Príncipe-Bispado de Mon
Bucareste 26.1 44.43|1750 Principado da Valáquia;1756 Principado da Valáquia;1762 Principado da Valáquia
Craiova 23.8 44.32|1750 Principado da Valáquia;1756 Principado da Valáquia;1762 Principado da Valáquia
Kherson 32.61 46.64|1750 Canato da Cri/Sich/Império Oto;1756 Canato da Cri/Sich/Império Oto;1762 Canato da Cri/Sich/Império Oto
Istambul 28.98 41.01|1750 Império Oto;1756 Império Oto;1762 Império Oto
Melitopol 35.37 46.85|1750 Canato da Cri;1756 Canato da Cri;1762 Canato da Cri
Nikopol 34.39 47.57|1750 Sich de Zap;1756 Sich de Zap;1762 Sich de Zap
Hlukhiv 33.91 51.68|1750 Hetmanato;1756 Hetmanato;1762 Hetmanato
Kharkiv 36.25 49.99|1750 Império Russo;1756 Império Russo;1762 Império Russo
Bila_Tserkva 30.11 49.8|1750 República das Duas;1756 República das Duas;1762 República das Duas
Moscou 37.62 55.75|1750 Império Russo;1756 Império Russo;1762 Império Russo
Orenburg 55.1 51.77|1750 Império Russo;1756 Império Russo;1762 Império Russo
Elista 44.27 46.31|1750 Canato Cal;1756 Canato Cal;1762 Canato Cal
Kutaisi 42.7 42.25|1750 Reino de Ime;1756 Reino de Ime;1762 Reino de Ime
Baku 49.87 40.41|1750 Canatos do Az;1756 Canatos do Az;1762 Canatos do Az
Bagdá 44.37 33.31|1750 Iraque;1756 Iraque;1762 Iraque
Damasco 36.29 33.51|1750 Império Oto;1756 Império Oto;1762 Império Oto
Tiberíades 35.53 32.79|1750 Galileia;1756 Galileia;1762 Galileia
Jerusalém 35.23 31.78|1750 Império Oto;1756 Império Oto;1762 Império Oto
Meca 39.82 21.42|1750 Xerifado de Meca;1756 Xerifado de Meca;1762 Xerifado de Meca
Hofuf 49.59 25.38|1750 Emirado de Bani;1756 Emirado de Bani;1762 Emirado de Bani
Saná 44.21 15.35|1750 Imamato;1756 Imamato;1762 Imamato
Áden 45.03 12.8|1750 Sultanatos do Sul;1756 Sultanatos do Sul;1762 Sultanatos do Sul
Mascate 58.4 23.6|1750 Mascate;1756 Mascate;1762 Mascate
Gwadar 62.33 25.12|1750 Canato de Kal;1756 Canato de Kal;1762 Canato de Kal
Cairo 31.24 30.04|1750 Egito (beis;1756 Egito (beis;1762 Egito (beis
Girga 31.89 26.34|1750 Alto Egito (Haw;1756 Alto Egito (Haw;1762 Alto Egito (Haw
Cabul 69.17 34.53|1750 Império Durr;1756 Império Durr;1762 Império Durr
Leh 77.58 34.16|1750 Reino de Lad;1756 Reino de Lad;1762 Reino de Lad
Hyderabad-Sind 68.37 25.39|1750 Reino Kal/Sind/Kalhora/Reino dos Kal;1756 Reino Kal/Sind/Kalhora/Reino dos Kal;1762 Reino Kal/Sind/Kalhora/Reino dos Kal
Bhuj 69.67 23.25|1750 Reino de Kut;1756 Reino de Kut;1762 Reino de Kut
Bharatpur 77.49 27.22|1750 Reino de Bha;1756 Reino de Bha;1762 Reino de Bha
Bareilly 79.42 28.36|1750 Rohil;1756 Rohil;1762 Rohil
Rampur 79.03 28.81|1750 Rohil;1756 Rohil;1762 Rohil
Farrukhabad 79.58 27.39|1750 Nababado de Far;1756 Nababado de Far;1762 Nababado de Far
Varanasi 83.0 25.32|1750 Awadh;1756 Awadh;1762 Awadh
Jaipur 75.79 26.91|1750 Reinos raj;1756 Reinos raj;1762 Reinos raj
Udaipur 73.68 24.58|1750 Reinos raj;1756 Reinos raj;1762 Reinos raj
Nagpur 79.09 21.15|1750 Confederação Mar;1756 Confederação Mar;1762 Confederação Mar
Bharuch 72.99 21.7|1750 Nababado de Bha;1756 Nababado de Bha;1762 Nababado de Bha
Mumbai 72.85 19.05|1750 Índia;1756 Índia;1762 Índia
Murshidabad 88.27 24.18|1750 Nababado de Ben;1756 Nababado de Ben;1762 Nababado de Ben
Ranchi 85.33 23.36|1750 Chefias;1756 Chefias;1762 Chefias
Jabalpur 79.95 23.17|1750 Reino de Gar;1756 Reino de Gar;1762 Reino de Gar
Jagdalpur 82.02 19.08|1750 Reino de Bas;1756 Reino de Bas;1762 Reino de Bas
Hyderabad_Decão 78.47 17.38|1750 Estado de Hyd;1756 Estado de Hyd;1762 Estado de Hyd
Kadapa 78.82 14.47|1750 Nababado de Cud;1756 Nababado de Cud;1762 Nababado de Cud
Chitradurga 76.4 14.23|1750 Chitra;1756 Chitra;1762 Chitra
Savanur 75.33 14.97|1750 Nababado de Sav;1756 Nababado de Sav;1762 Nababado de Sav
Gooty 77.65 15.12|1750 Gooty;1756 Gooty;1762 Gooty
Cochim 76.28 9.97|1750 Reino de Coc/Cochim;1756 Reino de Coc/Cochim;1762 Reino de Coc/Cochim
Trivandrum 76.94 8.52|1750 Reino de Tra;1756 Reino de Tra;1762 Reino de Tra
Thanjavur 79.14 10.79|1750 Reino de Tha;1756 Reino de Tha;1762 Reino de Tha
Madurai 78.12 9.92|1750 Nababado do Carn;1756 Nababado do Carn;1762 Nababado do Carn
Ramanathapuram 78.83 9.37|1750 Reinos mar;1756 Reinos mar;1762 Reinos mar
Goa 73.9 15.5|1750 Goa;1756 Goa;1762 Goa
Colombo 79.86 6.93|1750 Ceilão Hol;1756 Ceilão Hol;1762 Ceilão Hol
Kandy 80.64 7.29|1750 Reino de Kandy;1756 Reino de Kandy;1762 Reino de Kandy
Galle 80.22 6.03|1750 Ceilão Hol;1756 Ceilão Hol;1762 Ceilão Hol
Jumla 82.18 29.27|1750 Reinos Bai;1756 Reinos Bai;1762 Reinos Bai
Almora 79.66 29.6|1750 Reino de Kum;1756 Reino de Kum;1762 Reino de Kum
Guwahati 91.75 26.18|1750 Reino Ahom;1756 Reino Ahom;1762 Reino Ahom
Imphal 93.94 24.81|1750 Reino de Man;1756 Reino de Man;1762 Reino de Man
Bangcoc 100.5 13.75|1750 Reino de Ayu;1756 Reino de Ayu;1762 Reino de Ayu
Patani 101.27 6.87|1750 Reino de Ayu/Sultanato de Pat;1756 Reino de Ayu/Sultanato de Pat;1762 Reino de Ayu/Sultanato de Pat
Luang_Prabang 102.13 19.89|1750 Reino de Lua;1756 Reino de Lua;1762 Reino de Lua
Champasak 105.87 14.89|1750 Reino de Cham;1756 Reino de Cham;1762 Reino de Cham
Phnom_Penh 104.92 11.56|1750 Reino do Cam;1756 Reino do Cam;1762 Reino do Cam
Hanói 105.85 21.03|1750 Đại Việt (dinastia Lê, senhores;1756 Đại Việt (dinastia Lê, senhores;1762 Đại Việt (dinastia Lê, senhores
Hue 107.59 16.46|1750 Cochinchina/Senhores Ng/Đàng;1756 Cochinchina/Senhores Ng/Đàng;1762 Cochinchina/Senhores Ng/Đàng
Phan_Rang 108.99 11.57|1750 Panduranga/Champa/Principado de Cham/Cochinchina;1756 Panduranga/Champa/Principado de Cham/Cochinchina;1762 Panduranga/Champa/Principado de Cham/Cochinchina
Penang 100.33 5.41|1750 Kedah;1756 Kedah;1762 Kedah
Malaca 102.25 2.2|1750 Malaca;1756 Malaca;1762 Malaca
Jacarta 106.85 -6.2|1750 Índias Orientais Hol;1756 Índias Orientais Hol;1762 Índias Orientais Hol
Banyuwangi 114.37 -8.22|1750 Reino de Bla;1756 Reino de Bla;1762 Reino de Bla
Padang 100.35 -0.95|1750 Índias Orientais Hol;1756 Índias Orientais Hol;1762 Índias Orientais Hol
Bencoolen 102.26 -3.8|1750 Bencoolen;1756 Bencoolen;1762 Bencoolen
Ambon 128.18 -3.7|1750 Índias Orientais Hol;1756 Índias Orientais Hol;1762 Índias Orientais Hol
Cebu 123.89 10.3|1750 Filipinas;1756 Filipinas;1762 Filipinas
Jolo 121.0 6.05|1750 Sultanato de Sulu;1756 Sultanato de Sulu;1762 Sultanato de Sulu
Macau 113.55 22.2|1750 Macau;1756 Macau;1762 Macau
Tainan 120.2 23.0|1750 Império Qing;1756 Império Qing;1762 Império Qing
Bucara 64.42 39.77|1750 Canato de Buk/Emirado de Buk;1756 Canato de Buk/Emirado de Buk;1762 Canato de Buk/Emirado de Buk
Khiva 60.36 41.38|1750 Canato de Khi;1756 Canato de Khi;1762 Canato de Khi
Tóquio 139.69 35.69|1750 Japão;1756 Japão;1762 Japão
Naha 127.68 26.21|1750 Reino de Ry/Reino das Ry/Ryukyu;1756 Reino de Ry/Reino das Ry/Ryukyu;1762 Reino de Ry/Reino das Ry/Ryukyu
Seul 126.98 37.57|1750 Reino de Jos;1756 Reino de Jos;1762 Reino de Jos
Argel 3.06 36.75|1750 Regência;1756 Regência;1762 Regência
Orã -0.64 35.7|1750 Orã;1756 Orã;1762 Orã
Fez -5.0 34.03|1750 Marrocos;1756 Marrocos;1762 Marrocos
El_Jadida -8.5 33.25|1750 Mazagão;1756 Mazagão;1762 Mazagão
Túnis 10.17 36.8|1750 Beilhique;1756 Beilhique;1762 Beilhique
Trípoli-LY 13.19 32.89|1750 Paxalato de Trí;1756 Paxalato de Trí;1762 Paxalato de Trí
Murzuq 13.92 25.92|1750 Fezzan;1756 Fezzan;1762 Fezzan
Sennar 33.57 13.55|1750 Sultanato Funje;1756 Sultanato Funje;1762 Sultanato Funje
El_Obeid 30.22 13.18|1750 Sultanato Fun;1756 Sultanato Fun;1762 Sultanato Fun
El_Fasher 25.35 13.63|1750 Sultanato de Dar;1756 Sultanato de Dar;1762 Sultanato de Dar
Gondar 37.46 12.6|1750 Abissínia;1756 Abissínia;1762 Abissínia
Mombaça 39.67 -4.05|1750 Mombaça;1756 Mombaça;1762 Mombaça
Kilwa 39.51 -8.96|1750 Sultanato de Kil;1756 Sultanato de Kil;1762 Sultanato de Kil
Zanzibar 39.19 -6.16|1750 Mascate/Zanzibar;1756 Mascate/Zanzibar;1762 Mascate/Zanzibar
Quelimane 36.89 -17.88|1750 Moçambique/África Oriental Port;1756 Moçambique/África Oriental Port;1762 Moçambique/África Oriental Port
Luanda 13.23 -8.84|1750 Angola;1756 Angola;1762 Angola
Abomei 1.99 7.19|1750 Reino do Dao;1756 Reino do Dao;1762 Reino do Dao
Oió 3.93 7.85|1750 Império de Oió;1756 Império de Oió;1762 Império de Oió
Kano 8.52 12.0|1750 Estados hau;1756 Estados hau;1762 Estados hau
Kumasi -1.62 6.69|1750 Império Ax;1756 Império Ax;1762 Império Ax
Cidade_do_Cabo 18.42 -33.92|1750 Colônia do Cabo (Hol;1756 Colônia do Cabo (Hol;1762 Colônia do Cabo (Hol
Graaff-Reinet 24.53 -32.25|1750 Povos/Khoi/San;1756 Povos/Khoi/San;1762 Povos/Khoi/San
Swellendam 20.44 -34.02|1750 Colônia do Cabo;1756 Colônia do Cabo;1762 Colônia do Cabo
Antananarivo 47.52 -18.91|1750 Reino/Reinos de Ime;1756 Reino/Reinos de Ime;1762 Reino/Reinos de Ime
Port_Louis 57.5 -20.16|1750 Ilha de França/Maurício/Isle;1756 Ilha de França/Maurício/Isle;1762 Ilha de França/Maurício/Isle
Nova_York -74.0 40.71|1750 Treze/Província/Colônia;1756 Treze/Província/Colônia;1762 Treze/Província/Colônia
Richmond -77.44 37.54|1750 Treze/Província/Colônia;1756 Treze/Província/Colônia;1762 Treze/Província/Colônia
Lexington -84.5 38.04|1750 Reserva/Wyandots;1756 Reserva/Wyandots;1762 Reserva/Wyandots
Columbus -83.0 39.96|1750 Wyandots;1756 Wyandots;1762 Wyandots
Chicago -87.63 41.88|1750 Luisiana;1756 Luisiana;1762 Luisiana
Chattanooga -85.31 35.05|1750 Reserva/Nação Che;1756 Reserva/Nação Che;1762 Reserva/Nação Che
Montgomery -86.3 32.38|1750 Reserva/Nação Creek;1756 Reserva/Nação Creek;1762 Reserva/Nação Creek
San_Antonio -98.49 29.42|1750 Vice-Reino da N;1756 Vice-Reino da N;1762 Vice-Reino da N
Santa_Fé -105.94 35.69|1750 Vice-Reino da N;1756 Vice-Reino da N;1762 Vice-Reino da N
San_Francisco -122.42 37.77|1750 */-;1756 */-;1762 */-
San_Diego -117.16 32.72|1750 */-;1756 */-;1762 */-
Saint-Pierre -56.18 46.78|1750 São Pedro/Saint-P;1756 São Pedro/Saint-P;1762 São Pedro/Saint-P
Cidade_do_México -99.13 19.43|1750 Vice-Reino da N;1756 Vice-Reino da N;1762 Vice-Reino da N
Guatemala -90.51 14.63|1750 Capitania-Geral da Gua;1756 Capitania-Geral da Gua;1762 Capitania-Geral da Gua
Belize -88.2 17.5|1750 Assentamento;1756 Assentamento;1762 Assentamento
Kingston -76.79 17.97|1750 Jamaica/Índias Ocid;1756 Jamaica/Índias Ocid;1762 Jamaica/Índias Ocid
Santo_Domingo -69.9 18.48|1750 Santo Domingo (E;1756 Santo Domingo (E;1762 Santo Domingo (E
Porto_Príncipe -72.34 18.54|1750 Saint-Domingue;1756 Saint-Domingue;1762 Saint-Domingue
Nassau -77.35 25.06|1750 Índias Ocid;1756 Índias Ocid;1762 Índias Ocid
Pointe-à-Pitre -61.53 16.24|1750 Guadalupe;1756 Guadalupe;1762 Guadalupe
Basseterre-KN -62.72 17.3|1750 São Crist;1756 São Crist;1762 São Crist
Port_of_Spain -61.51 10.65|1750 Trinidad (E;1756 Trinidad (E;1762 Trinidad (E
Caracas -66.9 10.49|1750 Vice-Reino de Nova/Província/Capitania-Geral da Ven;1756 Vice-Reino de Nova/Província/Capitania-Geral da Ven;1762 Vice-Reino de Nova/Província/Capitania-Geral da Ven
Bogotá -74.08 4.61|1750 Vice-Reino de Nova;1756 Vice-Reino de Nova;1762 Vice-Reino de Nova
Quito -78.51 -0.21|1750 Vice-Reino de Nova;1756 Vice-Reino de Nova;1762 Vice-Reino de Nova
Lima -77.04 -12.05|1750 Vice-Reino do Peru;1756 Vice-Reino do Peru;1762 Vice-Reino do Peru
Cusco -71.98 -13.52|1750 Vice-Reino do Peru;1756 Vice-Reino do Peru;1762 Vice-Reino do Peru
La_Paz -68.15 -16.5|1750 Vice-Reino do Peru;1756 Vice-Reino do Peru;1762 Vice-Reino do Peru
Potosí -65.75 -19.58|1750 Vice-Reino do Peru;1756 Vice-Reino do Peru;1762 Vice-Reino do Peru
Santiago -70.65 -33.46|1750 Capitania-Geral do Ch;1756 Capitania-Geral do Ch;1762 Capitania-Geral do Ch
Mendoza -68.84 -32.89|1750 Capitania-Geral do Ch;1756 Capitania-Geral do Ch;1762 Capitania-Geral do Ch
Temuco -72.6 -38.74|1750 Wallmapu;1756 Wallmapu;1762 Wallmapu
Buenos_Aires -58.38 -34.6|1750 Vice-Reino do Peru/Governorado do Rio;1756 Vice-Reino do Peru/Governorado do Rio;1762 Vice-Reino do Peru/Governorado do Rio
Assunção -57.63 -25.28|1750 Vice-Reino do Peru/Governorado do Par;1756 Vice-Reino do Peru/Governorado do Par;1762 Vice-Reino do Peru/Governorado do Par
Montevidéu -56.16 -34.9|1750 Vice-Reino do Peru/Governorado;1756 Vice-Reino do Peru/Governorado;1762 Vice-Reino do Peru/Governorado
Porto_Alegre -51.23 -30.03|1750 Estado do Bra;1756 Estado do Bra;1762 Estado do Bra
Rio_de_Janeiro -43.2 -22.9|1750 Estado do Bra;1756 Estado do Bra;1762 Estado do Bra
Cuiabá -56.1 -15.6|1750 Estado do Bra;1756 Estado do Bra;1762 Estado do Bra
Caiena -52.33 4.92|1750 Guiana Fr;1756 Guiana Fr;1762 Guiana Fr
Georgetown -58.16 6.8|1750 Demerara;1756 Demerara;1762 Demerara
Paramaribo -55.17 5.85|1750 Suriname;1756 Suriname;1762 Suriname
Sydney 151.21 -33.87|1750 Povos;1756 Povos;1762 Povos
Alice_Springs 133.88 -23.7|1750 Arrernte;1756 Arrernte;1762 Arrernte
Auckland 174.76 -36.85|1750 Nova Zel;1756 Nova Zel;1762 Nova Zel
Honolulu -157.86 21.31|1750 Reino/Reinos/Ilhas Hav;1756 Reino/Reinos/Ilhas Hav;1762 Reino/Reinos/Ilhas Hav
Papeete -149.57 -17.54|1750 Taiti/Reino/Povos;1756 Taiti/Reino/Povos;1762 Taiti/Reino/Povos'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in re.split(r';(?! )',r):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q in('-','*None') if x in('*','-') else q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
