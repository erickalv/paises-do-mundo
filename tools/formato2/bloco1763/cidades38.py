"""Prova do bloco 1763-1788: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades38.py [b38-formas.json]"""
import json,re,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b38-formas.json')); S=[s for s in S if s['y0']<=1788]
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
T='''Paris 2.35 48.86|1763 Reino da França;1775 Reino da França;1788 Reino da França
Nancy 6.18 48.69|1763 Ducado da Lor/Ducados da Lor/Lorena/Reino da França;1765 Ducado da Lor/Ducados da Lor/Lorena;1766 Reino da França;1788 Reino da França
Estrasburgo 7.75 48.58|1763 Reino da França;1788 Reino da França
Avignon 4.81 43.95|1767 Avinhão;1768 Avinhão e Condado Venaissino (ocup;1773 Avinhão e Condado Venaissino (ocup;1774 Avinhão;1788 Avinhão
Mulhouse 7.34 47.75|1763 República de Mulhouse;1788 República de Mulhouse
Montbéliard 6.8 47.51|1763 Condado de Mont;1788 Condado de Mont
Bastia 9.45 42.7|1763 República de Gên;1764 Córsega (ocup/República de Gên;1768 Córsega (ocup/Reino da França;1769 Reino da França;1788 Reino da França
Corte 9.15 42.31|1763 República Corsa/República da Cór/Reino da Cór/Córsega;1768 República Corsa/República da Cór/Reino da Cór/Córsega;1769 Reino da França;1780 Reino da França
Turim 7.68 45.07|1763 Reino da Sardenha;1788 Reino da Sardenha
Nice 7.26 43.7|1763 Reino da Sardenha;1788 Reino da Sardenha
Gênova 8.93 44.41|1763 República de Gên;1788 República de Gên
Milão 9.19 45.46|1763 Monarquia de Hab;1788 Monarquia de Hab
Módena 10.93 44.65|1763 Ducado de Mód;1788 Ducado de Mód
Parma 10.33 44.8|1763 Ducado de Parma;1788 Ducado de Parma
Veneza 12.33 45.44|1763 República de Ven;1788 República de Ven
Florença 11.25 43.77|1763 Grão-Ducado da Toscana;1788 Grão-Ducado da Toscana
Lucca 10.5 43.84|1763 República de Luc;1788 República de Luc
Roma 12.48 41.89|1763 Estados Papais;1788 Estados Papais
Benevento 14.78 41.13|1767 Estados Papais;1768 Benevento e Pon;1773 Benevento e Pon;1774 Estados Papais
Nápoles 14.27 40.85|1763 Reino de Náp;1788 Reino de Náp
Palermo 13.36 38.12|1763 Reino da Sic;1788 Reino da Sic
La_Valletta 14.51 35.9|1763 Malta;1788 Malta
Berna 7.45 46.95|1763 Antiga Conf;1788 Antiga Conf
Genebra 6.14 46.2|1763 República de Gen;1788 República de Gen
Neuchâtel 6.93 46.99|1763 Principado de Neu;1788 Principado de Neu
Viena 16.37 48.21|1763 Monarquia de Hab;1788 Monarquia de Hab
Salzburgo 13.04 47.8|1763 Principado-Arce;1788 Principado-Arce
Braunau 13.04 48.26|1763 Eleitorado da Bav;1777 Eleitorado da Bav;1779 Monarquia de Hab;1788 Monarquia de Hab
Ried 13.49 48.21|1770 Eleitorado da Bav;1780 Monarquia de Hab
Praga 14.42 50.09|1763 Monarquia de Hab;1788 Monarquia de Hab
Breslávia 17.03 51.11|1763 Reino da Prús;1788 Reino da Prús
Klodzko 16.66 50.43|1763 Reino da Prús;1788 Reino da Prús
Opava 17.9 49.94|1763 Monarquia de Hab;1788 Monarquia de Hab
Budapeste 19.05 47.5|1763 Monarquia de Hab;1788 Monarquia de Hab
Belgrado 20.46 44.81|1763 Império Oto;1788 Império Oto
Timișoara 21.23 45.75|1763 Monarquia de Hab;1788 Monarquia de Hab
Suceava 26.25 47.65|1763 Principado da Mol;1768 Principado da Mol;1774 Principado da Mol/Monarquia de Hab/Bucovina;1775 Monarquia de Hab;1788 Monarquia de Hab
Chernivtsi 25.94 48.29|1768 Principado da Mol;1775 Monarquia de Hab
Lviv 24.03 49.84|1763 República das Duas;1771 República das Duas;1772 Monarquia de Hab;1788 Monarquia de Hab
Cracóvia 19.94 50.06|1763 República das Duas;1773 República das Duas;1788 República das Duas
Spišská 20.44 49.0|1763 República das Duas/Monarquia de Hab;1770 Spiš/Monarquia de Hab;1772 Monarquia de Hab
Varsóvia 21.01 52.23|1763 República das Duas;1788 República das Duas
Bydgoszcz 18.0 53.12|1771 República das Duas;1772 Reino da Prús;1788 Reino da Prús
Gdańsk 18.65 54.35|1763 República das Duas;1772 República das Duas;1788 República das Duas
Toruń 18.6 53.01|1772 República das Duas;1788 República das Duas
Malbork 19.03 54.04|1771 República das Duas;1772 Reino da Prús
Olsztyn 20.48 53.78|1771 República das Duas;1772 Reino da Prús
Königsberg 20.51 54.71|1763 Reino da Prús;1788 Reino da Prús
Vitebsk 30.2 55.19|1771 República das Duas;1772 Império Russo;1788 Império Russo
Mogilev 30.34 53.91|1771 República das Duas;1772 Império Russo
Daugavpils 26.53 55.87|1771 República das Duas;1772 Império Russo
Minsk 27.56 53.9|1772 República das Duas;1788 República das Duas
Vilnius 25.28 54.69|1763 República das Duas;1788 República das Duas
Jelgava 23.72 56.65|1763 Ducado da Cur;1788 Ducado da Cur
Riga 24.11 56.95|1763 Império Russo;1788 Império Russo
Berlim 13.4 52.52|1763 Reino da Prús;1788 Reino da Prús
Colônia 6.96 50.94|1763 Cidade Livre Imperial de Col;1788 Cidade Livre Imperial de Col
Bonn 7.1 50.74|1763 Eleitorado de Col;1788 Eleitorado de Col
Trier 6.64 49.76|1763 Eleitorado de Tré;1788 Eleitorado de Tré
Mainz 8.27 50.0|1763 Eleitorado de Mog;1788 Eleitorado de Mog
Hanôver 9.73 52.37|1763 Eleitorado de Han;1788 Eleitorado de Han
Münster 7.63 51.96|1763 Principado-Bispado de Mün;1788 Principado-Bispado de Mün
Oldemburgo 8.21 53.14|1763 Condados de Old;1772 Condados de Old;1775 Ducado de Old;1788 Ducado de Old
Kiel 10.13 54.32|1763 Ducado de Holstein-G;1772 Ducado de Holstein-G;1773 Ducado de Hol;1788 Ducado de Holstein
Düsseldorf 6.78 51.22|1763 Ducado de Berg;1788 Ducado de Berg
Jülich 6.36 50.92|1763 Ducado de Jül;1788 Ducado de Jül
Mannheim 8.47 49.49|1763 Eleitorado do Pal;1776 Eleitorado do Pal;1777 Eleitorado da Bav;1788 Eleitorado da Bav
Munique 11.58 48.14|1763 Eleitorado da Bav;1777 Eleitorado da Bav;1788 Eleitorado da Bav
Karlsruhe 8.4 49.01|1763 Margraviato de Baden-Dur;1770 Margraviato de Baden-Dur;1771 Margraviato de Baden;1788 Margraviato de Baden
Rastatt 8.2 48.86|1763 Margraviato de Baden-Baden;1770 Margraviato de Baden-Baden;1771 Margraviato de Baden;1788 Margraviato de Baden
Stuttgart 9.18 48.78|1763 Ducado de Würt;1788 Ducado de Würt
Bayreuth 11.58 49.94|1763 Margraviato de Brandemburgo-B;1769 Margraviato de Brandemburgo-B;1788 Margraviato de Brandemburgo-B
Nuremberg 11.08 49.45|1763 Cidade Livre Imperial de Nur;1788 Cidade Livre Imperial de Nur
Dresden 13.74 51.05|1763 Eleitorado da Sax;1788 Eleitorado da Sax
Emden 7.21 53.37|1763 Reino da Prús;1788 Reino da Prús
Hamburgo 10.0 53.55|1763 Cidade Livre;1788 Cidade Livre
Schwerin 11.41 53.63|1763 Ducado de Meck;1788 Ducado de Meck
Stralsund 13.09 54.31|1763 Pomerânia Su;1788 Pomerânia Su
Bruxelas 4.35 50.85|1763 Monarquia de Hab;1788 Monarquia de Hab
Liège 5.57 50.63|1763 Principado-Bispado de Liè;1788 Principado-Bispado de Liè
Luxemburgo 6.13 49.61|1763 Monarquia de Hab;1788 Monarquia de Hab
Amsterdã 4.9 52.37|1763 República das Sete;1788 República das Sete
Maastricht 5.69 50.85|1763 República das Sete;1788 República das Sete
Copenhague 12.57 55.68|1763 Dinamarca-Nor;1788 Dinamarca-Nor
Estocolmo 18.07 59.33|1763 Suécia;1788 Suécia
Helsinque 24.94 60.17|1763 Suécia;1788 Suécia
Vyborg 28.75 60.71|1763 Império Russo;1788 Império Russo
Londres -0.12 51.5|1763 Reino da Grã;1788 Reino da Grã
Douglas -4.48 54.15|1763 Senhorio de Man;1770 Ilha de Man
Dublin -6.26 53.35|1763 Reino da Irl;1788 Reino da Irl
Madri -3.7 40.42|1763 Espanha;1788 Espanha
Turbat 63.05 26.0|1763 Canato de Kal;1788 Canato de Kal
Monterey -121.89 36.6|1768 */-;1770 Vice-Reino da N;1788 Vice-Reino da N
Sivaganga 78.48 9.85|1771 Reinos mar;1773 Nababado do Car;1779 Nababado do Car;1781 Reinos mar;1788 Reinos mar
Olivença -7.1 38.68|1763 Reino de Port;1788 Reino de Port
Maó 4.26 39.89|1763 Minorca/Reino da Grã;1781 Minorca/Reino da Grã;1782 Espanha;1788 Espanha
Ciutadella 3.84 40.0|1780 Minorca/Reino da Grã;1781 Espanha/Minorca (sítio;1783 Espanha
Lisboa -9.14 38.72|1763 Reino de Port;1788 Reino de Port
Corfu 19.85 39.62|1763 República de Ven;1788 República de Ven
Atenas 23.73 37.98|1763 Império Oto;1788 Império Oto
Naxos 25.38 37.1|1769 Império Oto;1771 Cíclades;1773 Cíclades;1775 Império Oto
Cetinje 18.92 42.39|1763 Príncipe-Bispado de Mon;1788 Príncipe-Bispado de Mon
Bucareste 26.1 44.43|1763 Principado da Valáquia;1769 Principado da Valáquia (ocup;1773 Principado da Valáquia (ocup;1774 Principado da Val;1788 Principado da Valáquia
Craiova 23.8 44.32|1763 Principado da Valáquia;1788 Principado da Valáquia
Iași 27.59 47.16|1768 Principado da Moldávia;1769 Principado da Moldávia (ocup;1773 Principado da Moldávia (ocup;1774 Principado da Mol;1787 Principado da Moldávia;1788 Principado da Moldávia
Khotyn 26.49 48.51|1768 Império Oto;1769 Khotyn;1773 Khotyn;1775 Império Oto;1787 Império Oto;1788 Khotyn
Bender 29.48 46.83|1769 Império Oto/Canato da Cri/Budjak/Yedisan;1770 Budjak;1773 Budjak;1775 Império Oto;1788 Império Oto
Ochakov 31.54 46.62|1775 Império Oto;1787 Império Oto;1788 Yedisan
Kherson 32.61 46.64|1763 Canato da Cri/Sich/Império Oto;1775 Império Russo;1788 Império Russo
Istambul 28.98 41.01|1763 Império Oto;1788 Império Oto
Azov 39.42 47.11|1775 Império Russo;1788 Império Russo
Kerch 36.47 45.35|1770 Canato da Cri;1771 Canato da Cri/Império Russo;1775 Império Russo;1788 Império Russo
Bakhchysarai 33.86 44.75|1763 Canato da Cri;1770 Canato da Cri;1772 Canato da Cri;1782 Canato da Cri;1783 Império Russo;1788 Império Russo
Melitopol 35.37 46.85|1763 Canato da Cri;1782 Canato da Cri;1783 Império Russo
Nikopol 34.39 47.57|1763 Sich de Zap;1774 Sich de Zap;1775 Império Russo;1788 Império Russo
Poltava 34.55 49.59|1763 Hetmanato;1764 Império Russo/Hetmanato;1770 Império Russo;1788 Império Russo
Hlukhiv 33.91 51.68|1763 Hetmanato;1765 Império Russo
Kharkiv 36.25 49.99|1763 Império Russo;1788 Império Russo
Kiev 30.52 50.45|1763 Império Russo;1788 Império Russo
Bila_Tserkva 30.11 49.8|1763 República das Duas;1788 República das Duas
Moscou 37.62 55.75|1763 Império Russo;1788 Império Russo
Orenburg 55.1 51.77|1763 Império Russo;1773 Império Russo;1788 Império Russo
Ufa 55.97 54.74|1773 Império Russo;1774 Império Russo
Iaik 51.37 51.23|1772 Império Russo;1773 Revolta de Pug/Império Russo;1774 Império Russo
Elista 44.27 46.31|1763 Canato Cal;1770 Canato Cal;1772 Império Russo;1788 Império Russo
Tbilisi 44.8 41.72|1763 Reino de Kart;1788 Reino de Kart
Kutaisi 42.7 42.25|1763 Reino de Ime;1788 Reino de Ime
Baku 49.87 40.41|1763 Canatos do Az;1788 Canatos do Az
Tabriz 46.29 38.08|1763 Império Zan/Canatos do Az;1788 Canatos do Az
Teerã 51.42 35.69|1763 Império Zan;1778 Império Zan;1788 Pérsia
Isfahan 51.67 32.65|1763 Império Zan;1778 Império Zan;1788 Pérsia/Império Zan
Xiraz 52.54 29.6|1763 Império Zan;1778 Império Zan;1780 Império Zan;1788 Império Zan
Kerman 57.08 30.28|1770 Império Zan;1778 Império Zan
Mashhad 59.6 36.3|1763 Mashhad;1778 Mashhad;1788 Mashhad
Bagdá 44.37 33.31|1763 Iraque;1788 Iraque
Baçorá 47.8 30.5|1775 Iraque/Império Oto;1776 Baçorá (ocup;1778 Baçorá (ocup;1779 Iraque;1788 Iraque
Damasco 36.29 33.51|1763 Império Oto;1788 Império Oto
Acre 35.08 32.93|1763 Galileia;1774 Galileia;1776 Império Oto;1788 Império Oto
Tiberíades 35.53 32.79|1763 Galileia;1774 Galileia;1776 Império Oto
Beirute 35.5 33.89|1772 Império Oto/Emirado do Mon;1773 Beirute (ocup;1775 Império Oto/Emirado do Mon
Jerusalém 35.23 31.78|1763 Império Oto;1788 Império Oto
Meca 39.82 21.42|1763 Xerifado de Meca;1788 Xerifado de Meca
Diriyah 46.57 24.74|1763 Emirado de Dir;1788 Emirado de Dir
Riade 46.71 24.65|1763 Riade;1772 Riade;1773 Emirado de Dir;1788 Emirado de Dir
Hofuf 49.59 25.38|1763 Emirado de Bani;1788 Emirado de Bani
Saná 44.21 15.35|1763 Imamato;1788 Imamato
Áden 45.03 12.8|1763 Sultanatos do Sul;1788 Sultanatos do Sul
Mascate 58.4 23.6|1763 Mascate;1788 Mascate
Gwadar 62.33 25.12|1763 Canato de Kal;1782 Canato de Kal;1783 Mascate/Gwadar;1788 Mascate/Gwadar
Cairo 31.24 30.04|1763 Egito (beis;1768 Egito (beis;1769 Egito (Ali;1771 Egito (Ali;1774 Egito (beis;1788 Egito (beis/Império Oto
Girga 31.89 26.34|1763 Alto Egito (Haw;1768 Alto Egito (Haw;1770 Egito (Ali;1774 Egito (beis
Cabul 69.17 34.53|1763 Império Durr;1788 Império Durr
Herat 62.2 34.35|1763 Império Durr;1788 Império Durr
Srinagar 74.8 34.08|1763 Império Durr;1788 Império Durr
Leh 77.58 34.16|1763 Reino de Lad;1788 Reino de Lad
Lahore 74.34 31.55|1763 Império Durr/Punjab;1765 Confederação Sikh;1770 Confederação Sikh;1788 Confederação Sikh
Amritsar 74.87 31.63|1765 Confederação Sikh;1788 Confederação Sikh
Multan 71.47 30.2|1763 Império Durr/Nababado de Mul;1771 Império Durr/Nababado de Mul;1773 Confederação Sikh;1779 Confederação Sikh;1781 Império Durr/Nababado de Mul;1788 Império Durr/Nababado de Mul
Hyderabad-Sind 68.37 25.39|1763 Reino Kal/Sind/Kalhora/Reino dos Kal;1782 Reino Kal/Sind/Kalhora/Reino dos Kal;1784 Amirados;1788 Amirados
Bhuj 69.67 23.25|1763 Reino de Kut;1788 Reino de Kut
Patiala 76.39 30.34|1766 Estados sikhs;1788 Estados sikhs
Délhi 77.23 28.65|1763 Império Mog;1770 Império Mog;1780 Império Mog;1788 Império Mog/Confederação Mar
Agra 78.01 27.18|1763 Reino de Bha;1770 Reino de Bha;1775 Império Mog;1788 Confederação Mar/Império Mog
Bharatpur 77.49 27.22|1763 Reino de Bha;1784 Reino de Bha
Bareilly 79.42 28.36|1763 Rohil;1773 Rohil;1774 Awadh;1788 Awadh
Rampur 79.03 28.81|1763 Rohil;1773 Rohil;1775 Rampur/Estado de Ram/Awadh
Farrukhabad 79.58 27.39|1763 Nababado de Far;1788 Nababado de Far/Awadh
Lucknow 80.95 26.85|1763 Awadh;1788 Awadh
Varanasi 83.0 25.32|1763 Awadh;1770 Awadh;1774 Awadh;1775 Índia;1788 Índia
Jaipur 75.79 26.91|1763 Reinos raj;1788 Reinos raj
Udaipur 73.68 24.58|1763 Reinos raj;1788 Reinos raj
Pune 73.86 18.52|1763 Confederação Mar;1788 Confederação Mar
Nagpur 79.09 21.15|1763 Confederação Mar;1788 Confederação Mar
Ahmadabad 72.58 23.03|1763 Confederação Mar;1779 Confederação Mar;1780 Índia/Confederação Mar;1783 Confederação Mar;1788 Confederação Mar
Bharuch 72.99 21.7|1763 Nababado de Bha;1771 Nababado de Bha;1772 Índia;1782 Índia;1783 Confederação Mar
Mumbai 72.85 19.05|1763 Índia;1788 Índia
Surat 72.83 21.19|1763 Índia/Surat/Nababado de Sur;1788 Índia/Surat/Nababado de Sur
Vasai 72.82 19.35|1773 Confederação Mar;1780 Índia;1781 Índia;1783 Confederação Mar
Cuttack 85.88 20.46|1763 Confederação Mar;1788 Confederação Mar
Patna 85.14 25.6|1763 Nababado de Ben/Índia;1765 Índia;1788 Índia
Calcutá 88.36 22.57|1763 Índia;1788 Índia
Murshidabad 88.27 24.18|1763 Nababado de Ben;1765 Índia;1788 Índia
Daca 90.41 23.72|1763 Nababado de Ben;1765 Índia;1788 Índia
Ranchi 85.33 23.36|1763 Chefias;1770 Chefias;1771 Índia;1788 Índia
Cooch_Behar 89.45 26.32|1770 Reino de Coo;1773 Reino de Coo/Índia;1788 Índia/Reino de Coo
Jabalpur 79.95 23.17|1763 Reino de Gar;1780 Reino de Gar;1782 Confederação Mar;1788 Confederação Mar
Jagdalpur 82.02 19.08|1763 Reino de Bas;1788 Reino de Bas/Confederação Mar
Hyderabad_Decão 78.47 17.38|1763 Estado de Hyd;1788 Estado de Hyd
Vizag 83.3 17.69|1763 Índia/Estado de Hyd;1766 Índia;1788 Índia
Guntur 80.44 16.3|1770 Estado de Hyd;1787 Estado de Hyd;1788 Índia
Kadapa 78.82 14.47|1763 Nababado de Cud;1778 Nababado de Cud;1780 Reino de Mys;1788 Reino de Mys
Chitradurga 76.4 14.23|1763 Chitra;1778 Chitra;1780 Reino de Mys
Savanur 75.33 14.97|1763 Nababado de Sav;1785 Nababado de Sav
Gooty 77.65 15.12|1763 Gooty;1774 Gooty;1777 Reino de Mys;1788 Reino de Mys
Mysore 76.64 12.3|1763 Reino de Mys;1788 Reino de Mys
Bednur 75.02 13.82|1763 Reino de Mys;1782 Reino de Mys;1784 Reino de Mys
Mangalore 74.84 12.87|1763 Reino de Mys;1767 Reino de Mys;1783 Índia/Reino de Mys;1784 Reino de Mys;1788 Reino de Mys
Calicute 75.78 11.25|1765 Reinos do Mal;1767 Reino de Mys;1770 Reinos do Mal;1775 Reino de Mys;1782 Índia/Reino de Mys;1788 Reino de Mys
Cochim 76.28 9.97|1763 Reino de Coc/Cochim;1788 Reino de Coc/Cochim
Trivandrum 76.94 8.52|1763 Reino de Tra;1788 Reino de Tra
Thanjavur 79.14 10.79|1763 Reino de Tha;1772 Reino de Tha;1773 Nababado do Car;1775 Nababado do Car;1776 Reino de Tha;1788 Reino de Tha
Arcot 79.33 12.9|1763 Nababado do Car;1779 Nababado do Car;1780 Reino de Mys;1781 Reino de Mys;1788 Nababado do Car
Madurai 78.12 9.92|1763 Madurai;1765 Nababado do Car;1788 Nababado do Car
Ramanathapuram 78.83 9.37|1763 Reinos mar;1771 Reinos mar;1773 Nababado do Car;1779 Nababado do Car;1782 Reinos mar;1788 Reinos mar
Madras 80.27 13.08|1763 Índia;1788 Índia
Pondicherry 79.83 11.93|1763 Índia Francesa (ocup;1765 Índia Fr;1777 Índia Fr;1778 Índia Francesa (ocup;1784 Índia Francesa (ocup;1785 Índia Fr;1788 Índia Fr
Goa 73.9 15.5|1763 Goa;1788 Goa
Colombo 79.86 6.93|1763 Ceilão Hol;1788 Ceilão Hol
Kandy 80.64 7.29|1763 Reino de Kandy;1788 Reino de Kandy
Galle 80.22 6.03|1763 Ceilão Hol;1788 Ceilão Hol
Gorkha 84.63 28.0|1763 Reino de Gor;1767 Reino de Gor;1768 Reino de Gor/Nepal;1770 Nepal
Katmandu 85.32 27.71|1763 Reinos Mal;1767 Reinos Mal;1768 Reino de Gor/Nepal;1769 Nepal;1788 Nepal
Bhaktapur 85.43 27.67|1768 Reinos Mal;1769 Nepal
Pokhara 83.99 28.21|1770 Reinos Chau;1788 Nepal/Reinos Chau
Dhankuta 87.34 26.98|1772 Reinos kir;1775 Nepal;1788 Nepal
Jumla 82.18 29.27|1763 Reinos Bai;1788 Reinos Bai
Almora 79.66 29.6|1763 Reino de Kum;1788 Reino de Kum
Guwahati 91.75 26.18|1763 Reino Ahom;1788 Reino Ahom
Imphal 93.94 24.81|1763 Reino de Man;1788 Reino de Man
Mrauk-U 93.19 20.6|1763 Reino de Arr/Reino de Mra/Reino do Arr;1783 Reino de Arr/Reino de Mra/Reino do Arr;1785 Reino da Bir;1788 Reino da Bir
Rangum 96.16 16.8|1763 Reino da Bir;1788 Reino da Bir
Chiang_Mai 98.99 18.79|1763 Lan Na (v;1773 Lan Na (v;1774 Reino de Thon;1776 Sião/Lan Na/Reino de Thon/Reino de Lan;1788 Sião/Lan Na/Reino de Lan
Ayutthaya 100.57 14.35|1763 Reino de Ayu;1766 Reino de Ayu/Reino da Bir;1768 Reino de Thon;1781 Reino de Thon;1782 Sião/Reino de Rat;1788 Sião
Bangcoc 100.5 13.75|1763 Reino de Ayu;1768 Reino de Thon;1782 Sião/Reino de Rat;1788 Sião
Phitsanulok 100.26 16.82|1766 Reino de Ayu;1768 Phits;1771 Reino de Thon
Phimai 102.5 15.22|1767 Phimai;1769 Reino de Thon
Nakhon_Si_Thammarat 99.96 8.43|1767 Nakhon;1768 Nakhon;1770 Reino de Thon;1788 Sião
Patani 101.27 6.87|1763 Reino de Ayu/Sultanato de Pat;1770 Sultanato de Pat;1784 Sultanato de Pat;1786 Sião;1788 Sião
Vientiane 102.6 17.97|1763 Reino de Vien;1777 Reino de Vien;1779 Reino de Vientiane (ocup;1788 Reino de Vien
Luang_Prabang 102.13 19.89|1763 Reino de Lua;1777 Reino de Lua;1788 Sião/Reino de Lua
Champasak 105.87 14.89|1763 Reino de Cham;1777 Reino de Cham;1779 Reino de Champasak (ocup/Reino de Thon;1788 Sião/Reino de Cham
Phnom_Penh 104.92 11.56|1763 Reino do Cam;1771 Camboja (ocup/Reino do Cam;1788 Reino do Cam
Hanói 105.85 21.03|1763 Đại Việt (dinastia Lê, senhores;1785 Đại Việt (dinastia Lê, senhores;1786 Đại Việt/Tây Sơn/Vietnã (din;1788 Đại Việt (dinastia Lê, ocup
Hue 107.59 16.46|1763 Cochinchina/Senhores Ng/Đàng;1773 Cochinchina/Senhores Ng/Đàng;1775 Đại Việt (dinastia Lê, senhores;1785 Đại Việt (dinastia Lê, senhores;1786 Tây Sơn/Vietnã (din;1788 Tây Sơn/Vietnã (din
Quy_Nhon 109.22 13.78|1772 Cochinchina/Senhores Ng;1773 Tây Sơn;1788 Tây Sơn/Vietnã (din
Saigon 106.7 10.78|1763 Cochinchina/Senhores Ng;1775 Cochinchina/Senhores Ng;1778 Cochinchina/Senhores Ng;1784 Tây Sơn/Vietnã;1786 Tây Sơn/Vietnã;1788 Cochinchina/Senhores Ng
Hà_Tiên 104.49 10.38|1763 Principado de Hà;1770 Principado de Hà;1772 Hà Tiên (ocup
Phan_Rang 108.99 11.57|1763 Panduranga/Champa/Principado de Cham/Cochinchina;1788 Panduranga/Champa/Principado de Cham/Cochinchina/Tây Sơn/Vietnã
Penang 100.33 5.41|1763 Kedah;1785 Kedah;1786 Penang;1788 Penang
Malaca 102.25 2.2|1763 Malaca;1788 Malaca
Kuala_Selangor 101.25 3.34|1770 Sultanato de Sel;1783 Sultanato de Sel;1784 Selangor;1786 Sultanato de Sel
Jacarta 106.85 -6.2|1763 Índias Orientais Hol;1788 Índias Orientais Hol
Yogyakarta 110.37 -7.8|1763 Índias Orientais Hol;1788 Índias Orientais Hol
Banyuwangi 114.37 -8.22|1763 Reino de Bla;1766 Reino de Bla;1775 Índias Orientais Hol
Padang 100.35 -0.95|1763 Índias Orientais Hol;1780 Índias Orientais Hol;1782 Índias Orientais Hol/Padang;1788 Índias Orientais Hol
Bencoolen 102.26 -3.8|1763 Bencoolen;1788 Bencoolen
Ambon 128.18 -3.7|1763 Índias Orientais Hol;1788 Índias Orientais Hol
Manila 120.98 14.6|1763 Manila (ocup;1764 Filipinas;1788 Filipinas
Cebu 123.89 10.3|1763 Filipinas;1788 Filipinas
Jolo 121.0 6.05|1763 Sultanato de Sulu;1788 Sultanato de Sulu
Pequim 116.4 39.9|1763 Império Qing;1788 Império Qing
Macau 113.55 22.2|1763 Macau;1788 Macau
Tainan 120.2 23.0|1763 Império Qing;1788 Império Qing
Lhasa 91.1 29.65|1763 Império Qing;1788 Império Qing
Kashgar 75.99 39.47|1763 Império Qing;1788 Império Qing
Bucara 64.42 39.77|1763 Canato de Buk/Emirado de Buk;1784 Canato de Buk/Emirado de Buk;1788 Emirado de Buk
Khiva 60.36 41.38|1763 Canato de Khi;1788 Canato de Khi
Tóquio 139.69 35.69|1763 Japão;1788 Japão
Naha 127.68 26.21|1763 Reino de Ry/Reino das Ry/Ryukyu;1788 Reino de Ry/Reino das Ry/Ryukyu
Seul 126.98 37.57|1763 Reino de Jos;1788 Reino de Jos
Argel 3.06 36.75|1763 Regência;1775 Regência;1788 Regência
Orã -0.64 35.7|1763 Orã;1788 Orã
Fez -5.0 34.03|1763 Marrocos;1788 Marrocos
El_Jadida -8.5 33.25|1763 Mazagão;1768 Mazagão;1769 Marrocos;1788 Marrocos
Túnis 10.17 36.8|1763 Beilhique;1788 Beilhique
Trípoli-LY 13.19 32.89|1763 Paxalato de Trí;1788 Paxalato de Trí
Murzuq 13.92 25.92|1763 Fezzan;1788 Fezzan
Sennar 33.57 13.55|1763 Sultanato Funje;1788 Sultanato Funje
El_Obeid 30.22 13.18|1763 Sultanato Fun;1774 Sultanato Fun;1777 Cordofão;1783 Sultanato Fun;1786 Sultanato de Dar;1788 Sultanato de Dar
El_Fasher 25.35 13.63|1763 Sultanato de Dar;1788 Sultanato de Dar
Gondar 37.46 12.6|1763 Abissínia;1788 Abissínia
Mombaça 39.67 -4.05|1763 Mombaça;1788 Mombaça
Kilwa 39.51 -8.96|1763 Sultanato de Kil;1780 Sultanato de Kil;1785 Mascate/Zanzibar;1788 Mascate/Zanzibar
Zanzibar 39.19 -6.16|1763 Mascate/Zanzibar;1788 Mascate/Zanzibar
Quelimane 36.89 -17.88|1763 Moçambique/África Oriental Port;1788 Moçambique/África Oriental Port
Maputo 32.57 -25.97|1776 Reino de Tem/Tembe/Tsongas/Povos/Chefias/Reinos;1778 Baía de Del;1780 Baía de Del;1782 Moçambique/África Oriental Port/Povos/Chefias/Reinos/Tsongas/Reino de Tem/Tembe
Luanda 13.23 -8.84|1763 Angola;1788 Angola
Abomei 1.99 7.19|1763 Reino do Dao;1788 Reino do Dao
Oió 3.93 7.85|1763 Império de Oió;1788 Império de Oió
Kano 8.52 12.0|1763 Estados hau;1788 Estados hau
Kumasi -1.62 6.69|1763 Império Ax;1788 Império Ax
Podor -14.96 16.65|1770 Futa Toro/Imamato de Futa T/Senegâmbia;1780 Imamato do Futa T/Futa Toro (im/Senegâmbia/Futa Toro/Imamato de Futa T
Saint-Louis-SN -16.5 16.02|1763 Senegâmbia/Senegal;1778 Senegâmbia/Senegal;1779 Senegal;1788 Senegal
Freetown -13.23 8.48|1786 Povos/Reinos/Chefias/Temn/Reino/Litoral;1787 Serra Leoa;1788 Serra Leoa
Cidade_do_Cabo 18.42 -33.92|1763 Colônia do Cabo (Hol;1788 Colônia do Cabo (Hol
Graaff-Reinet 24.53 -32.25|1763 Povos/Khoi/San;1770 Povos/Colônia do Cabo;1786 Colônia do Cabo;1788 Colônia do Cabo
Swellendam 20.44 -34.02|1763 Colônia do Cabo;1788 Colônia do Cabo
Antananarivo 47.52 -18.91|1763 Reino/Reinos de Ime;1788 Reino/Reinos de Ime
Port_Louis 57.5 -20.16|1763 Ilha de França/Maurício/Isle;1788 Maurício/Ilha de França
Boston -71.06 42.36|1763 Treze/Província/Baía/Colônia;1774 Treze/Província/Baía/Colônia;1775 Zonas sob;1776 Estados Unidos;1788 Estados Unidos
Nova_York -74.0 40.71|1763 Treze/Província/Colônia;1775 Treze/Estados/Província/Colônias;1776 Zonas sob;1779 Zonas sob;1782 Zonas sob;1783 Estados Unidos;1788 Estados Unidos
Filadélfia -75.16 39.95|1774 Treze/Província/Colônia;1776 Estados Unidos;1777 Zonas sob;1778 Estados Unidos;1788 Estados Unidos
Newport -71.31 41.49|1776 Zonas sob;1778 Zonas sob;1779 Estados Unidos
Savannah -81.1 32.08|1777 Estados Unidos;1778 Zonas sob;1781 Zonas sob;1782 Estados Unidos
Charleston -79.93 32.78|1779 Estados Unidos;1780 Zonas sob;1781 Zonas sob;1782 Estados Unidos
Richmond -77.44 37.54|1763 Treze/Província/Colônia;1776 Estados Unidos;1788 Estados Unidos
Greeneville -82.83 36.16|1783 Estados Unidos;1785 Estado de Fra;1787 Estado de Fra;1788 Estados Unidos
Burlington -73.21 44.48|1776 Estados Unidos/República de Ver;1778 República de Ver;1788 República de Ver
Syracuse -76.15 43.05|1763 Confederação Hau;1775 Confederação Hau;1788 Confederação Hau/Senecas/Estados Unidos
Pittsburgh -80.0 40.44|1770 Treze/Província/Colônia;1776 Estados Unidos;1788 Estados Unidos
Lexington -84.5 38.04|1763 Reserva/Wyandots;1776 Estados Unidos/Reserva;1788 Estados Unidos
Columbus -83.0 39.96|1763 Wyandots;1770 Wyandots;1774 Wyandots;1788 Wyandots
Detroit -83.05 42.33|1763 Reserva/Província de Que;1775 Província de Que;1784 Postos brit;1788 Postos brit
Chicago -87.63 41.88|1763 Reserva;1775 Província de Que;1788 Estados/Confed/Povos/Wyandots/Potaw/Miam/Nações/Território
Chattanooga -85.31 35.05|1763 Reserva/Nação Che;1788 Nação Che
Montgomery -86.3 32.38|1763 Reserva/Nação Creek;1788 Nação Creek
Pensacola -87.22 30.42|1763 Flórida Ocidental (brit;1780 Flórida Ocidental (brit;1781 Flórida Ocidental (ocup;1783 Flórida;1788 Flórida
Mobile -88.04 30.69|1779 Flórida Ocidental (brit;1780 Flórida Ocidental (ocup;1788 Flórida
Natchez -91.4 31.56|1770 Flórida Ocidental (brit;1779 Flórida Ocidental (ocup;1788 Flórida
Baton_Rouge -91.15 30.45|1770 Flórida Ocidental (brit;1779 Flórida Ocidental (ocup;1788 Flórida/Luisiana
St_Augustine -81.31 29.89|1763 Flórida Oriental (brit/Flórida Oriental;1775 Flórida Oriental;1783 Flórida;1788 Flórida
Nova_Orleans -90.07 29.95|1763 Luisiana (F/Luisiana;1775 Luisiana;1788 Luisiana
St_Louis -90.2 38.63|1775 Luisiana;1788 Luisiana
San_Antonio -98.49 29.42|1763 Vice-Reino da N;1788 Vice-Reino da N
Santa_Fé -105.94 35.69|1763 Vice-Reino da N;1788 Vice-Reino da N
San_Francisco -122.42 37.77|1763 */-;1770 Povos ind;1776 Vice-Reino da N;1788 Vice-Reino da N
San_Diego -117.16 32.72|1763 */-;1769 Vice-Reino da N;1788 Vice-Reino da N
Montreal -73.57 45.5|1763 Província de Que;1774 Província de Que;1775 Montreal;1776 Província de Que;1788 Província de Que
Quebec -71.21 46.81|1763 Província de Que;1775 Província de Que;1788 Província de Que
Halifax -63.57 44.65|1763 Nova Esc;1788 Nova Esc
Saint_John -66.06 45.27|1763 Nova Esc;1783 Nova Esc;1784 Nova Bru/Novo Bru;1788 Nova Bru/Novo Bru
Charlottetown -63.13 46.24|1763 Ilha de São João;1770 Ilha de São João/Ilha do Pr;1788 Ilha de São João/Ilha do Pr
St_Johns -52.71 47.56|1763 Terra Nova;1788 Terra Nova
Saint-Pierre -56.18 46.78|1763 São Pedro/Saint-P;1777 São Pedro/Saint-P;1779 Terra Nova/São Pedro/Saint-P;1784 São Pedro/Saint-P
Cidade_do_México -99.13 19.43|1763 Vice-Reino da N;1788 Vice-Reino da N
Guatemala -90.51 14.63|1763 Capitania-Geral da Gua;1788 Capitania-Geral da Gua
Belize -88.2 17.5|1763 Assentamento;1780 Belize (assentamento britânico ab;1788 Assentamento
Roatán -86.53 16.32|1779 Ilhas da B;1781 Ilhas da B;1782 Capitania-Geral da Gua;1788 Capitania-Geral da Gua
Havana -82.37 23.13|1763 Cuba;1788 Cuba
Kingston -76.79 17.97|1763 Jamaica/Índias Ocid;1788 Jamaica/Índias Ocid
Santo_Domingo -69.9 18.48|1763 Santo Domingo (E;1788 Santo Domingo (E
Porto_Príncipe -72.34 18.54|1763 Saint-Domingue;1788 Saint-Domingue
Nassau -77.35 25.06|1763 Índias Ocid;1781 Índias Ocid;1782 Bahamas (ocup;1783 Índias Ocid;1788 Índias Ocid
Pointe-à-Pitre -61.53 16.24|1763 Guadalupe;1788 Guadalupe
Fort-de-France -61.07 14.6|1763 Martinica;1788 Martinica
Castries -60.99 14.01|1763 Santa Lúcia (F;1777 Santa Lúcia (F;1779 Santa Lúcia (ocup;1782 Santa Lúcia (ocup;1784 Santa Lúcia (F
Roseau -61.39 15.3|1763 Dominica;1777 Dominica;1779 Dominica (ocup;1782 Dominica (ocup;1784 Dominica
Saint_George -61.75 12.05|1763 Índias Ocid;1778 Índias Ocid;1779 Granada (ocup;1782 Granada (ocup;1784 Índias Ocid
Basseterre-KN -62.72 17.3|1763 São Crist;1781 São Crist;1782 São Crist;1784 São Crist
Scarborough-TT -60.74 11.18|1763 Índias Ocid;1780 Índias Ocid;1782 Tobago (ocup/Tobago (F;1784 Tobago (F;1788 Tobago (F
Port_of_Spain -61.51 10.65|1763 Trinidad (E;1788 Trinidad (E
Caracas -66.9 10.49|1763 Vice-Reino de Nova/Província/Capitania-Geral da Ven;1776 Vice-Reino de Nova/Província;1777 Capitania-Geral da Ven;1788 Capitania-Geral da Ven
Bogotá -74.08 4.61|1763 Vice-Reino de Nova;1781 Vice-Reino de Nova;1788 Vice-Reino de Nova
Quito -78.51 -0.21|1763 Vice-Reino de Nova;1788 Vice-Reino de Nova
Lima -77.04 -12.05|1763 Vice-Reino do Peru;1788 Vice-Reino do Peru
Cusco -71.98 -13.52|1763 Vice-Reino do Peru;1780 Vice-Reino do Peru;1788 Vice-Reino do Peru
Tinta -71.41 -14.14|1779 Vice-Reino do Peru;1780 Rebelião;1782 Vice-Reino do Peru
La_Paz -68.15 -16.5|1763 Vice-Reino do Peru;1775 Vice-Reino do Peru;1776 Vice-Reino do Rio;1788 Vice-Reino do Rio
Potosí -65.75 -19.58|1763 Vice-Reino do Peru;1776 Vice-Reino do Rio;1788 Vice-Reino do Rio
Santiago -70.65 -33.46|1763 Capitania-Geral do Ch;1788 Capitania-Geral do Ch
Mendoza -68.84 -32.89|1763 Capitania-Geral do Ch;1775 Capitania-Geral do Ch;1776 Vice-Reino do Rio;1788 Vice-Reino do Rio
Temuco -72.6 -38.74|1763 Wallmapu;1788 Wallmapu
Buenos_Aires -58.38 -34.6|1763 Vice-Reino do Peru/Governorado do Rio;1775 Vice-Reino do Peru/Governorado do Rio;1776 Vice-Reino do Rio;1788 Vice-Reino do Rio
Assunção -57.63 -25.28|1763 Vice-Reino do Peru/Governorado do Par;1776 Vice-Reino do Rio;1788 Vice-Reino do Rio
Montevidéu -56.16 -34.9|1763 Vice-Reino do Peru/Governorado;1776 Vice-Reino do Rio;1788 Vice-Reino do Rio
Colônia_do_Sacramento -57.84 -34.47|1763 Colônia do Sac;1776 Colônia do Sac;1777 Vice-Reino do Rio;1788 Vice-Reino do Rio
Rio_Grande -52.1 -32.03|1763 Rio Grande;1775 Rio Grande;1776 Estado do Bra;1788 Estado do Bra
Porto_Alegre -51.23 -30.03|1763 Estado do Bra;1788 Estado do Bra
Florianópolis -48.55 -27.6|1776 Estado do Bra;1777 Ilha de Santa C;1778 Estado do Bra;1788 Estado do Bra
Santo_Ângelo -54.26 -28.3|1763 Vice-Reino do Peru/Missões;1776 Vice-Reino do Rio;1788 Vice-Reino do Rio
Rio_de_Janeiro -43.2 -22.9|1763 Estado do Bra;1788 Estado do Bra
Cuiabá -56.1 -15.6|1763 Estado do Bra;1788 Estado do Bra
Belém -48.5 -1.45|1763 Estado do Gr;1770 Estado do Gr;1773 Estados do Gr;1776 Estado do Bra/Estado do Gr;1788 Estado do Bra/Estado do Gr
Caiena -52.33 4.92|1763 Guiana Fr;1788 Guiana Fr
Georgetown -58.16 6.8|1763 Demerara;1780 Demerara;1781 Demerara;1784 Demerara;1788 Demerara
Paramaribo -55.17 5.85|1763 Suriname;1788 Suriname
Port_Stanley -59.79 -51.52|1763 */-;1765 Ilhas Mal;1770 Ilhas Mal;1788 Ilhas Mal
Sydney 151.21 -33.87|1763 Povos;1787 Povos;1788 Nova Gales
Alice_Springs 133.88 -23.7|1763 Arrernte;1788 Arrernte
Auckland 174.76 -36.85|1763 Nova Zel;1788 Nova Zel
Honolulu -157.86 21.31|1763 Reino/Reinos/Ilhas Hav;1788 Reino/Reinos/Ilhas Hav
Papeete -149.57 -17.54|1763 Taiti/Reino/Povos;1788 Taiti/Reino/Povos'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in re.split(r';(?! )',r):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q in('-','*None') if x in('*','-') else q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
