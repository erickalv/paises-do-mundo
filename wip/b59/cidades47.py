"""Prova do bloco 1618-1634: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades47.py [b47-formas.json]"""
import json,re,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b47-formas.json')); S=[s for s in S if s['y0']<=1885]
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
T='''Praga 14.44 50.09|1618 Boêmia (rev;1619 Confederação Bo;1620 Monarquia;1631 Praga e nor;1632 Monarquia
Pilsen 13.38 49.75|1618 Boêmia (rev;1619 Confederação Bo;1621 Monarquia;1631 Monarquia
Brno 16.61 49.2|1618 Monarquia;1619 Confederação Bo;1620 Monarquia
Breslávia 17.03 51.11|1618 Monarquia de Habsburgo;1619 Confederação Bo;1621 Monarquia
Bautzen 14.42 51.18|1618 Monarquia de Habsburgo;1619 Confederação Bo;1620 Lusácias;1634 Lusácias
Linz 14.29 48.31|1618 Monarquia;1619 Monarquia de Habsburgo;1620 Alta Áustria (pen;1627 Alta Áustria (pen;1628 Monarquia
Heidelberg 8.69 49.41|1618 Eleitorado do Pal;1621 Eleitorado do Pal;1622 Palatinado Renano (ocupação b;1632 Palatinado Renano (ocupação bávara);1633 Palatinado Renano (ocupação s
Frankenthal 8.35 49.53|1618 Eleitorado do Pal;1620 Eleitorado do Palatinado
Amberg 11.86 49.44|1618 Eleitorado do Palatinado;1620 Eleitorado do Palatinado;1621 Alto Palatinado (oc;1627 Alto Palatinado (oc;1628 Eleitorado da Baviera
Munique 11.58 48.14|1618 Ducado da Baviera;1622 Ducado da Baviera;1623 Eleitorado da Baviera;1634 Eleitorado da Baviera
Mogúncia 8.27 50.0|1618 Eleitorado de Mog;1630 Eleitorado de Mog;1631 Mogúncia (ocupação s;1634 Mogúncia (ocupação s
Würzburg 9.93 49.79|1618 Principado-Bispado de W;1630 Principado-Bispado de W;1631 Francônia (ocupação s;1633 Francônia (ocupação s;1634 Principado-Bispado de W
Magdeburgo 11.63 52.13|1618 Arcebispado de Mag;1625 Arcebispado de Magdeburgo;1634 Arcebispado de Magdeburgo (ocupação suec
Wismar 11.46 53.89|1618 Ducado de Meck;1626 Ducado de Mecklemburgo-Schwerin;1627 Ducado de Mecklemburgo (ocupação imperia;1631 Wismar (guarnição imp;1632 Wismar (ocupação s
Güstrow 12.18 53.8|1618 Ducado de Meck;1628 Ducado de Mecklemburgo (W;1630 Ducado de Mecklemburgo (W;1631 Ducado de Mecklemburgo-G
Stralsund 13.08 54.31|1618 Ducado da Pomerânia-Wolgast;1625 Ducado da Pomerânia;1627 Ducado da Pomerânia (ocupação imperial);1628 Stralsund;1630 Pomerânia (ocupação s
Szczecin 14.55 53.43|1618 Ducado da Pomerânia-Stettin;1625 Ducado da Pomerânia;1627 Ducado da Pomerânia (oc;1629 Ducado da Pomerânia (oc;1630 Pomerânia (ocupação s
Bremervörde 9.14 53.48|1618 Príncipe-Arc;1626 Príncipe-Arc;1627 Bremen e Verden (oc;1631 Bremen e Verden (oc;1632 Príncipe-Arc
Aarhus 10.15 56.16|1618 Dinamarca-N;1626 Dinamarca-N;1627 Jutlândia e Hol;1628 Jutlândia e Hol;1629 Dinamarca-N
Copenhague 12.57 55.68|1618 Dinamarca-N;1627 Dinamarca-N;1634 Dinamarca-N
Gotemburgo 11.97 57.7|1618 Dinamarca-Noruega;1619 Suécia;1634 Suécia
Visby 18.3 57.63|1618 Dinamarca-N;1634 Dinamarca-N
Wesel 6.62 51.66|1618 Wesel;1628 Wesel;1629 Praças do Baixo;1634 Praças do Baixo
Jülich 6.36 50.92|1618 Jülich (guarnição h;1621 Jülich (guarnição h;1622 Ducado de Jülich (Palatinado-Neuburgo)
Bois-le-Duc 5.3 51.69|1618 Países Baixos Esp;1628 Países Baixos Esp;1629 República das Sete;1634 República das Sete
Maastricht 5.69 50.85|1618 Países Baixos Espanhóis;1631 Países Baixos Espanhóis;1632 República das Sete;1634 República das Sete
Breda_NL 4.78 51.59|1618 República das Sete;1624 República das Sete;1625 Países Baixos Esp;1634 Países Baixos Esp
Venlo 6.17 51.37|1618 Países Baixos Esp;1631 Países Baixos Esp;1632 República das Sete;1634 República das Sete
Nancy 6.18 48.69|1618 Ducado da Lorena;1632 Ducado da Lorena;1633 Ducado da Lorena (oc;1634 Ducado da Lorena (oc
La_Rochelle -1.15 46.16|1618 Reino da França;1621 Praças hug;1627 Praças hug;1628 Reino da França
Montauban 1.35 44.02|1620 Reino da França;1621 Praças hug;1622 Reino da França;1628 Praças hug;1629 Reino da França
Mântua 10.79 45.16|1618 Ducado de M;1629 Ducado de Mântua;1630 Mântua (oc;1631 Ducado de M
Pinerolo 7.33 44.88|1618 Ducado de Sab;1629 Ducado de Sab;1631 Reino da França
Urbino 12.64 43.73|1618 Ducado de Urb;1630 Ducado de Urb;1631 Estados Papais
Sondrio 9.87 46.17|1618 República das Três Ligas (Grisões);1620 Valtelina (oc;1622 Valtelina (oc;1623 Valtelina (guarnições p;1625 Valtelina (ocupação francesa);1634 Valtelina (gov
Viena 16.37 48.21|1618 Monarquia;1619 Monarquia;1634 Monarquia
Bratislava 17.11 48.15|1618 Monarquia;1619 Hungria de Gab;1620 Hungria de Gab;1621 Monarquia
Košice 21.26 48.72|1618 Monarquia;1619 Hungria de Gab;1621 Principado da Tran;1628 Principado da Tran;1629 Monarquia;1634 Monarquia
Budapeste_46 19.04 47.5|1618 Império Oto;1634 Império Oto
Riga 24.11 56.95|1618 República das Du;1620 República das Du;1621 Suécia;1634 Suécia
Tartu 26.72 58.38|1618 República das Du;1624 República das Du;1625 Suécia
Tallinn 24.75 59.44|1618 Suécia;1634 Suécia
Elbląg 19.4 54.15|1618 República das Du;1625 República das Du;1626 Prússia (oc;1634 Prússia (oc
Malbork 19.03 54.04|1625 República das Du;1626 Prússia (oc;1628 Prússia (oc;1629 Prússia Real (adm;1634 Prússia Real (adm
Klaipėda 21.13 55.71|1618 Ducado da Prússia;1628 Ducado da Prússia;1629 Prússia (oc;1634 Prússia (oc
Gdańsk 18.65 54.35|1618 República das Du;1626 República das Du;1634 República das Du
Königsberg 20.6 54.7|1618 Ducado da Prússia;1634 Ducado da Prússia
Smolensk 32.05 54.78|1618 República das Du;1632 República das Du;1634 República das Du
Dorogobuzh 33.3 54.91|1618 República das Du;1631 República das Du;1632 Czarado;1634 República das Duas Nações
Starodub 32.77 52.59|1618 República das Du;1631 República das Du;1632 Czarado;1633 Czarado;1634 República das Du
Moscou 37.62 55.75|1618 Czarado;1634 Czarado
Kiev 30.52 50.45|1618 República das Du;1634 República das Du
Bagdá 44.37 33.31|1618 Império Otomano;1623 Império Otomano;1624 Pérsia;1634 Pérsia
Mossul 43.13 36.34|1618 Império Oto;1623 Império Otomano;1624 Pérsia;1625 Império Oto
Erivã 44.51 40.18|1618 Pérsia;1634 Pérsia
Ormuz 56.46 27.09|1618 Ormuz (P;1621 Ormuz (P;1622 Pérsia
Sana 44.21 15.35|1618 Império Otomano;1628 Império Otomano;1629 Imamato do Iêmen;1634 Imamato do Iêmen
Kandahar 65.71 31.62|1618 Império Mog;1621 Império Mog;1622 Pérsia;1634 Pérsia
Daulatabad 75.21 19.94|1618 Sultanato de Ahm;1632 Sultanato de Ahm;1633 Império Mog
Pune 73.86 18.52|1618 Sultanato de Ahm;1631 Sultanato de Ahm;1632 Sultanato de Bijapur
Bidar 77.52 17.91|1618 Sultanato de Bidar;1619 Sultanato de Bij;1634 Sultanato de Bij
Hooghly 88.39 22.9|1618 Hooghly;1631 Hooghly;1632 Império Mog
Jaffna 80.02 9.7|1618 Reino de Jaf;1619 Ceilão P;1634 Ceilão P
Galle 80.22 6.06|1618 Ceilão P;1634 Ceilão P
Tsaparang 79.67 31.48|1618 Reino de Guge;1629 Reino de Guge;1630 Reino de Ladakh (dinastia Namgyal)
Shigatse 88.88 29.27|1618 Tibete;1634 Tibete
Shenyang 123.43 41.8|1618 Dinastia Ming;1620 Dinastia Ming;1621 Jin Posterior;1634 Jin Posterior
Fushun 123.9 41.88|1618 Jin Posterior;1634 Jin Posterior
Kaiyuan 124.04 42.54|1618 Dinastia Ming;1619 Jin Posterior
Jinzhou 121.13 41.1|1618 Dinastia Ming;1634 Dinastia Ming
Pequim 116.4 39.9|1618 Dinastia Ming;1634 Dinastia Ming
Tainan 120.2 23.0|1618 Povos indígenas de T/Povos aborígenes;1623 Povos indígenas de T/Povos aborígenes;1624 Formosa Hol;1634 Formosa Hol
Keelung 121.74 25.13|1618 Povos indígenas de T/Povos aborígenes;1625 Povos indígenas de T/Povos aborígenes;1626 Formosa Esp;1634 Formosa Esp
Surabaya 112.74 -7.26|1618 Ducado de Sur;1624 Ducado de Sur;1625 Sultanato de Mat
Jacarta 106.83 -6.18|1618 Sultanato de Banten;1619 Índias Orientais Holandesas;1634 Índias Orientais Holandesas
Malaca 102.25 2.19|1618 Malaca (P;1634 Malaca (P
Luanda 13.25 -8.82|1618 Angola (Portugal);1634 Angola (Portugal)
Mombaça 39.68 -4.05|1618 Mombaça (Portugal);1631 Mombaça;1632 Mombaça (Portugal)
Ilha_de_Moçambique 40.72 -15.03|1618 *;1634 *
Arguim -16.45 20.6|1618 Arguim (P;1632 Arguim (P;1633 Arguim (H
Fez -4.99 34.05|1618 Reino de Fez;1626 Reino de Fez
Marraquexe -7.99 31.63|1618 Marrocos (d;1634 Marrocos (d
Salvador -38.5 -12.97|1618 Estado do Brasil (Portugal);1623 Estado do Bra;1624 Bahia (oc;1625 Estado do Bra;1634 Estado do Bra
Recife -34.93 -8.06|1629 Estado do Bra;1630 Brasil Hol;1634 Brasil Hol
Natal -35.21 -5.79|1632 Estado do Bra;1633 Brasil Hol;1634 Brasil Hol
João_Pessoa -34.86 -7.12|1633 Estado do Bra;1634 Brasil Hol
São_Luís -44.28 -2.53|1618 Estado do Brasil (Portugal);1620 Estado do Brasil (Portugal);1621 Estado do Mar;1634 Estado do Mar
Quebec -71.21 46.81|1618 Nova França (Canadá);1628 Nova França;1629 Nova França (oc;1631 Nova França (oc;1632 Nova França
Plymouth_MA -70.67 41.96|1618 Povos algonquinos do litoral (powhatans,;1620 Colônias ing;1634 Colônias ing
Jamestown -76.78 37.21|1618 Colônias ing;1634 Colônias ing
Boston -71.06 42.36|1618 Povos algonquinos do litoral (powhatans,;1629 Povos algonquinos do litoral (powhatans,;1630 Colônias ing;1634 Colônias ing
Nova_Amsterdã -73.98 40.75|1618 Lenapes;1625 Lenapes;1626 Novos Países B;1634 Novos Países B
Fort_Orange -73.75 42.65|1623 Povos algonquinos do litoral (powhatans,;1624 Novos Países B;1634 Novos Países B
Tobolsk 68.26 58.2|1618 Czarado;1634 Czarado
Yeniseysk 92.17 58.45|1618 Povos da Sibéria (evenques, iacutos, sam;1619 Czarado;1634 Czarado
Yakutsk 129.73 62.03|1618 Povos da Sibéria (evenques, iacutos, sam;1631 Povos da Sibéria (evenques, iacutos, sam;1632 Czarado;1634 Czarado
Barcelona 2.15 41.4|1618 Espanha;1634 Espanha
Lisboa -9.14 38.72|1618 Portugal (União;1634 Portugal (União
Londres -0.13 51.5|1618 Reino da Ing;1634 Reino da Ing
Edimburgo -3.19 55.95|1618 Reino da Esc;1634 Reino da Esc
Dublin -6.3 53.34|1618 Reino da Irl;1634 Reino da Irl
Azov 39.42 47.11|1618 Azov (fort;1634 Azov (fort
Fiľakovo 19.82 48.27|1618 Monarquia;1625 Monarquia;1634 Monarquia
Szécsény 19.52 48.08|1625 Monarquia;1634 Monarquia
Landau 8.12 49.2|1618 Cidade Livre de Land;1634 Cidade Livre de Land
Agartala 91.28 23.83|1618 Império Mog;1625 Império Mog;1626 Reino de Trip;1634 Reino de Trip
Osorno -73.14 -40.57|1618 Wallmapu;1634 Wallmapu
Quilengues 14.08 -14.08|1618 Povos bantos;1634 Povos bantos;1635 Povos bantos;1700 Povos bantos;1767 Povos bantos;1769 Angola (P
Caconda 15.06 -13.74|1618 Povos bantos;1681 Povos bantos;1683 Angola (P
Kołobrzeg 15.6 54.15|1618 Ducado da Pomerânia-Stettin;1626 Ducado da Pomerânia;1634 Pomerânia (oc
Colmar 7.36 48.08|1618 Alsácia (bispado de Estrasburgo, Décapol;1626 Alsácia (bispado de Estrasburgo, Décapol;1634 Alsácia (oc
Providência -81.37 13.35|1618 Vice-Reino do Peru (Espanha);1626 Vice-Reino do Peru (Espanha);1634 Ilha Prov
Philippsburg 8.45 49.23|1618 Principado-Bispado de Esp;1626 Principado-Bispado de Esp;1634 Philippsburg (ocupação francesa)
Lębork 17.75 54.54|1618 Ducado da Pomerânia-Stettin;1626 Ducado da Pomerânia;1634 Pomerânia (ocupação su
Tobago -60.7 11.23|1618 Tobago (caribes);1626 Tobago (caribes);1634 Tobago (Holanda)
Erfurt 11.03 50.98|1618 Cidade de E;1626 Cidade de E;1634 Erfurt (guarnição sueca)
Gryfino_leste 14.6 53.25|1618 Ducado da Pomerânia-Stettin;1626 Ducado da Pomerânia;1634 Pomerânia (ocupação su
Karlsruhe 8.4 49.01|1618 Margraviato de Baden-Durlach;1626 Margraviato de Baden-Durlach;1634 Baden-Durlach (dado a
Yerevan 44.51 40.18|1618 Pérsia;1626 Pérsia;1634 Pérsia
Mannheim 8.47 49.49|1618 Eleitorado do Palatinado;1626 Palatinado Renano (ocu;1634 Palatinado Renano (ocu
Casale 8.45 45.13|1618 Ducado de Mântua;1626 Ducado de Mântua;1634 Casale
Jelgava 23.72 56.65|1618 Ducado da Cur;1626 Curlândia (guarnições suecas);1634 Ducado da Cur
Kassa_Košice 21.26 48.72|1618 Monarquia;1626 Principado da Transilvânia (vassalo otom;1634 Monarquia
Satu_Mare 22.88 47.79|1618 Monarquia;1626 Principado da Transilvânia (vassalo otom;1634 Monarquia
Saarbrücken 7.0 49.24|1618 Condados de Nassau;1626 Condados de Nassau;1634 Condados de Nassau
Nova_York -73.95 40.72|1618 Lenapes;1626 Novos P;1634 Novos P
Hanôver 9.73 52.37|1618 Principado de Brunsvique-Wolfenbüttel;1626 Principado de Brunsvique-Wolfenbüttel;1634 Principado de Brunsvique-Wolfenbüttel
Belém -48.5 -1.45|1618 Estado do Brasil (Portugal);1626 Estado do Mar;1634 Estado do Mar
Fenestrelle 7.05 45.04|1618 Ducado de Saboia;1626 Ducado de Saboia;1634 Reino da Fran
Braunau 13.04 48.26|1618 Ducado da Baviera;1626 Eleitorado da Bav;1634 Eleitorado da Bav
Montreal_ -73.6 45.5|1618 Caçadores-coletores da floresta subártic;1626 Caçadores-coletores da floresta subártic;1634 Caçadores-coletores da floresta subártic
Yining 81.33 43.92|1618 Oirates (dörbetes, torgutes, khoshut e z;1626 Oirates (dörbetes, torgutes, khoshut e z;1634 Canato Zun
Surabaia 112.7 -7.3|1618 Ducado de Surabaya e aliados (Madura, Tu;1626 Sultanato de Mat;1634 Sultanato de Mat
Aden 45.03 12.79|1618 Império Otomano;1626 Império Otomano;1634 Imamato
Áden 45.0 12.79|1618 Império Otomano;1626 Império Otomano;1634 Imamato
Emden 7.21 53.37|1618 Condado da Frísia Oriental;1626 Condado da Frísia Oriental;1634 Condado da Frísia Oriental
Frankfurt 8.68 50.11|1618 Cidade Livre;1626 Cidade Livre;1634 Frankfurt (guarnição sueca)
Urumqi 87.6 43.8|1618 Oirates (dörbetes, torgutes, khoshut e z;1626 Oirates (dörbetes, torgutes, khoshut e z;1634 Canato Zun
Montreal -73.57 45.5|1618 Caçadores-coletores da floresta subártic;1626 Caçadores-coletores da floresta subártic;1634 Caçadores-coletores da floresta subártic
Rastatt 8.2 48.86|1618 Margraviato de Baden-Durlach;1626 Margraviato de Baden-Baden;1634 Margraviato de Baden-Baden
Elista 44.27 46.31|1618 Grande Horda Nogai;1626 Grande Horda Nogai;1634 Canato Cal
Saná 44.21 15.35|1618 Império Otomano;1626 Império Otomano;1634 Imamato
Savanur 75.33 14.97|1618 Savanur (senhorio sob Bijapur);1626 Savanur (senhorio sob Bijapur);1634 Savanur (senhorio sob Bijapur)
Pointe-à-Pitre -61.53 16.24|1618 Caribes;1626 Caribes;1634 Caribes
Basseterre-KN -62.72 17.3|1626 São Crist;1634 São Crist
Kinmen 118.37 24.45|1618 Dinastia Ming;1634 Dinastia Ming;1645 Ming do Sul;1650 Regime dos Zheng
Penghu 119.58 23.56|1621 Dinastia Ming;1634 Dinastia Ming
Hong_Kong 114.15 22.35|1618 Dinastia Ming;1634 Dinastia Ming;1644 Ming do Sul;1700 Império Qing
Bogor 106.8 -6.6|1618 Sultanato de Banten;1634 Sultanato de Banten;1676 Sultanato de Banten;1677 Índias Orientais Hol
Lučenec_Sul 19.66 48.2|1618 Monarquia de Hab;1634 Monarquia de Hab;1640 Monarquia de Hab;1700 Monarquia de Hab
Palembang 104.75 -2.98|1618 Reino de Palembang;1658 Reino de Palembang;1659 Sultanato de Palembang
Harar 42.12 9.31|1618 Imamato de Aussa;1646 Imamato de Aussa;1647 Emirado de Harar
Guastalla 10.65 44.92|1618 Condado de Gua;1621 Ducado de Gua;1634 Ducado de Gua
Turim 7.68 45.07|1618 Ducado de Sab;1626 Ducado de Sab;1634 Ducado de Sab
Halberstadt 11.05 51.9|1618 Principado-Bispado de Halb;1626 Principado-Bispado de Halb;1634 Principado-Bispado de Halb
Oradea 21.93 47.06|1618 Principado da Tran;1626 Principado da Tran;1634 Principado da Tran
Moca 43.25 13.32|1618 Império Oto;1626 Império Oto;1634 Império Oto
Mascate 58.55 23.6|1618 Mascate e pra;1626 Mascate e pra;1634 Mascate e pra
Lassa 91.1 29.65|1618 Tibete (d;1626 Tibete (d;1634 Tibete (d
Nashik 73.79 20.0|1618 Sultanato de Ahm;1626 Sultanato de Ahm;1634 Sultanato de Ahm
Hyderabad 78.47 17.38|1618 Sultanato de Gol;1626 Sultanato de Gol;1634 Sultanato de Gol
Gingee 79.42 12.25|1618 Naiaques;1626 Naiaques;1634 Naiaques
Vellore 79.13 12.92|1618 Vijayanagara;1626 Vijayanagara;1634 Vijayanagara
Granada -61.68 12.12|1618 Granada (car;1626 Granada (car;1634 Granada (car
Salé -6.8 34.04|1618 Norte de Mar;1626 Norte de Mar;1634 Norte de Mar
Sedan 4.94 49.7|1618 Principado de Sed;1626 Principado de Sed;1634 Principado de Sed
Timbuctu -3.0 16.75|1618 Paxalato;1626 Paxalato;1634 Paxalato
Ceuta -5.32 35.888|1618 Ceuta (P;1626 Ceuta (P;1634 Ceuta (P
Lhasa 91.1 29.65|1618 Tibete (d;1626 Tibete (d;1634 Tibete (d
Dege 98.58 31.81|1618 Kham;1626 Kham;1634 Kham
Limerick -8.6 52.65|1618 Reino da Irlanda;1626 Reino da Irlanda;1634 Reino da Irlanda
Galway -8.95 53.3|1618 Reino da Irlanda;1626 Reino da Irlanda;1634 Reino da Irlanda
Olivença -7.1 38.68|1618 Espanha;1626 Espanha;1634 Espanha
Chernihiv 31.29 51.49|1618 República das Duas Naç;1626 República das Duas Naç;1634 República das Duas Naç
Vinnytsia 28.47 49.23|1618 República das Duas Naç;1626 República das Duas Naç;1634 República das Duas Naç
Kunming 102.71 25.05|1618 Dinastia Ming;1626 Dinastia Ming;1634 Dinastia Ming
Guiyang 106.7 26.6|1618 Dinastia Ming;1626 Dinastia Ming;1634 Dinastia Ming
Guilin 110.28 25.28|1618 Dinastia Ming;1626 Dinastia Ming;1634 Dinastia Ming
Zhoushan 122.1 30.05|1618 Dinastia Ming;1626 Dinastia Ming;1634 Dinastia Ming
Xiamen_45 118.1 24.5|1618 Dinastia Ming;1626 Dinastia Ming;1634 Dinastia Ming
Santa_Cruz_45 -64.75 17.73|1618 None;1626 None;1634 None
Kolar 78.13 13.14|1618 Vijayanagara (dinastia;1626 Vijayanagara (dinastia;1634 Vijayanagara (dinastia
Pereiaslav 31.45 50.07|1618 República das Duas Naç;1626 República das Duas Naç;1634 República das Duas Naç
Chyhyryn 32.66 49.08|1618 República das Duas Naç;1626 República das Duas Naç;1634 República das Duas Naç
Bratslav 28.94 48.82|1618 República das Duas Naç;1626 República das Duas Naç;1634 República das Duas Naç
Bila_Tserkva 30.11 49.8|1618 República das Duas Naç;1626 República das Duas Naç;1634 República das Duas Naç
Kyiv 30.52 50.45|1618 República das Duas Naç;1626 República das Duas Naç;1634 República das Duas Naç
Xiamen 118.1 24.47|1618 Dinastia Ming;1626 Dinastia Ming;1634 Dinastia Ming
Raigad 73.44 18.23|1618 Sultanato de Ahmadnaga;1626 Sultanato de Ahmadnaga;1634 Sultanato de Ahmadnaga
Santa_Cruz -64.75 17.73|1618 None;1626 None;1634 None
Tétouan -5.4 35.55|1618 Norte de Marrocos (al-;1626 Norte de Marrocos (al-;1634 Norte de Marrocos (al-
Rabat -6.83 34.0|1618 Norte de Marrocos (al-;1626 Norte de Marrocos (al-;1634 Norte de Marrocos (al-
Freiburg 7.85 48.0|1618 Monarquia;1626 Monarquia;1634 Monarquia
Tânger -5.81 35.78|1618 Tânger (Port;1626 Tânger (Port;1634 Tânger (Port
Gota 10.7 50.95|1618 Ducado de Saxe-Weimar;1626 Ducado de Saxe-Weimar;1634 Ducado de Saxe-Weimar
Fort-Dauphin 46.98 -25.0|1618 Betsimisarakas, betsil;1626 Betsimisarakas, betsil;1634 Betsimisarakas, betsil
Poltava 34.55 49.59|1618 República das Duas Naç;1626 República das Duas Naç;1634 República das Duas Naç
Madras 80.27 13.08|1618 Vijayanagara (dinastia;1626 Vijayanagara (dinastia;1634 Vijayanagara (dinastia
Gurramkonda 78.58 13.78|1618 Vijayanagara (dinastia;1626 Vijayanagara (dinastia;1634 Vijayanagara (dinastia
Kadapa 78.82 14.47|1618 Vijayanagara (dinastia;1626 Vijayanagara (dinastia;1634 Vijayanagara (dinastia
Arcot 79.33 12.9|1618 Vijayanagara (dinastia;1626 Vijayanagara (dinastia;1634 Vijayanagara (dinastia
Porto_Longone 10.4 42.77|1618 Espanha;1626 Espanha;1634 Espanha
Bremen_Stade 9.47 53.6|1618 Príncipe-Arcebispado d;1626 Príncipe-Arcebispado d;1634 Príncipe-Arcebispado d
Baturyn 32.88 51.34|1618 República das Duas Naç;1626 República das Duas Naç;1634 República das Duas Naç
Nizhnekolymsk 160.9 68.5|1618 Povos da Sibéria (even;1626 Povos da Sibéria (even;1634 Povos da Sibéria (even
Xining 101.77 36.62|1618 Dinastia Ming;1626 Dinastia Ming;1634 Dinastia Ming
Golmud 94.9 36.4|1618 Kokonor (mongóis);1626 Kokonor (mongóis);1634 Kokonor (mongóis)
Castries -60.99 14.01|1618 Caribes;1626 Caribes;1634 Caribes
Hlukhiv 33.91 51.68|1618 República das Duas Naç;1626 República das Duas Naç;1634 República das Duas Naç
Richmond -77.44 37.54|1618 Povos algonquinos do l;1626 Povos algonquinos do l;1634 Povos algonquinos do l
Belize -88.2 17.5|1618 Vice-Reino da Nova Esp;1626 Vice-Reino da Nova Esp;1634 Vice-Reino da Nova Esp
Aberdeen -2.15 57.15|1618 Reino da Esc;1626 Reino da Esc;1634 Reino da Esc
Inverness -4.25 57.47|1618 Reino da Esc;1626 Reino da Esc;1634 Reino da Esc
Montmédy 5.37 49.52|1618 Países Baixos Esp;1626 Países Baixos Esp;1634 Países Baixos Esp
Lille 3.06 50.63|1618 Países Baixos Esp;1626 Países Baixos Esp;1634 Países Baixos Esp
Ypres 2.88 50.85|1618 Países Baixos Esp;1626 Países Baixos Esp;1634 Países Baixos Esp
Orange 4.81 44.14|1618 Principado de Or;1626 Principado de Or;1634 Principado de Or
Varsóvia 21.01 52.23|1618 República das Du;1626 República das Du;1634 República das Du
Lviv 24.03 49.84|1618 República das Du;1626 República das Du;1634 República das Du
Vilnius 25.28 54.69|1618 República das Du;1626 República das Du;1634 República das Du
Kharkiv 36.23 49.99|1618 Czarado;1626 Czarado;1634 Czarado
Copenhague_45 12.53 55.67|1618 Dinamarca-N;1626 Dinamarca-N;1634 Dinamarca-N
Malmö 13.05 55.58|1618 Dinamarca-N;1626 Dinamarca-N;1634 Dinamarca-N
Trondheim 10.4 63.4|1618 Dinamarca-N;1626 Dinamarca-N;1634 Dinamarca-N
Lugoj 21.9 45.69|1618 Principado da Tran;1626 Principado da Tran;1634 Principado da Tran
Budapeste_45 19.04 47.5|1618 Império Oto;1626 Império Oto;1634 Império Oto
Bratislava_45 17.11 48.17|1618 Monarquia;1626 Monarquia;1634 Monarquia
Chita 113.5 52.05|1618 Transba;1626 Transba;1634 Transba
Colombo 79.88 6.93|1618 Ceilão P;1626 Ceilão P;1634 Ceilão P
Kandy 80.63 7.29|1618 Reino de Kandy;1626 Reino de Kandy;1634 Reino de Kandy
Mangalore 74.86 12.88|1618 Praças portuguesas do Can;1626 Praças portuguesas do Can;1634 Praças portuguesas do Can
Nagapattinam 79.83 10.77|1618 Nagapattinam;1626 Nagapattinam;1634 Nagapattinam
Ha_Tinh 105.88 18.34|1618 Đại Việt (d;1626 Đại Việt (d;1634 Đại Việt (d
Nha_Trang 109.17 12.25|1618 Champa (K;1626 Champa (K;1634 Champa (K
Cidade_do_Cabo 18.45 -33.95|1618 Povos cois;1626 Povos cois;1634 Povos cois
Marraquexe_45 -7.99 31.63|1618 Marrocos (d;1626 Marrocos (d;1634 Marrocos (d
Annapolis_Royal -65.4 44.75|1618 Acádia (Fr;1626 Acádia (Fr;1634 Acádia (Fr
Kingston_Jamaica -76.8 18.02|1618 Jamaica (Es;1626 Jamaica (Es;1634 Jamaica (Es
Port-de-Paix -72.83 19.92|1618 Hispaniola;1626 Hispaniola;1634 Hispaniola
Paramaribo -55.2 5.82|1618 Povos da Gui;1626 Povos da Gui;1634 Povos da Gui
Erie_PA -80.08 42.1|1618 Eries;1626 Eries;1634 Eries
Melilla -2.945 35.285|1618 Espanha;1626 Espanha;1634 Espanha
Philippeville 4.54 50.2|1618 Países Baixos Esp;1626 Países Baixos Esp;1634 Países Baixos Esp
Mariembourg 4.52 50.1|1618 Países Baixos Esp;1626 Países Baixos Esp;1634 Países Baixos Esp
Minsk 27.57 53.9|1618 República das D;1626 República das D;1634 República das D
Nerchinsk 116.55 51.98|1618 Transbai;1626 Transbai;1634 Transbai
Port_Royal_Acádia -65.5 44.75|1618 Acádia (F;1626 Acádia (F;1634 Acádia (F
Port_Royal -65.5 44.75|1618 Acádia (F;1626 Acádia (F;1634 Acádia (F
Caiena -52.33 4.92|1618 Povos da Gui;1626 Povos da Gui;1634 Povos da Gui
Marrakech -7.99 31.63|1618 Marrocos (dinastia saad;1626 Marrocos (dinastia saad;1634 Marrocos (dinastia saad
Cap-Haïtien -72.2 19.76|1618 Hispaniola oc;1626 Hispaniola oc;1634 Hispaniola oc
Porto_Príncipe -72.34 18.54|1618 Hispaniola oc;1626 Hispaniola oc;1634 Hispaniola oc
Mortara 8.74 45.25|1618 Espanha;1626 Espanha;1634 Espanha
Perth -3.43 56.4|1618 Reino da Esc;1626 Reino da Esc;1634 Reino da Esc
Saint-Louis -16.5 16.03|1618 Povos e che;1626 Povos e che;1634 Povos e che
Budapeste 19.04 47.5|1618 Império Oto;1626 Império Oto;1634 Império Oto
Esztergom 18.74 47.78|1618 Império Oto;1626 Império Oto;1634 Império Oto
Cluj 23.59 46.77|1618 Principado da Trans;1626 Principado da Trans;1634 Principado da Trans
Debrecen 21.63 47.53|1618 Principado da Trans;1626 Principado da Trans;1634 Principado da Trans
Eger 20.37 47.9|1618 Império Oto;1626 Império Oto;1634 Império Oto
Komárno 18.13 47.76|1618 Monarquia;1626 Monarquia;1634 Monarquia
Belgrado 20.46 44.8|1618 Império Oto;1626 Império Oto;1634 Império Oto
Skradin 15.93 43.82|1618 Império Oto;1626 Império Oto;1634 Império Oto
Zadar 15.23 44.12|1618 República de V;1626 República de V;1634 República de V
Heraclião 25.13 35.33|1618 República de V;1626 República de V;1634 República de V
Chania 24.02 35.5|1618 Império Oto;1626 Império Oto;1634 Império Oto
Bruxelas 4.35 50.85|1618 Países Baixos Esp;1626 Países Baixos Esp;1634 Países Baixos Esp
Cambrai 3.24 50.18|1618 Países Baixos Esp;1626 Países Baixos Esp;1634 Países Baixos Esp
Dinant 4.92 50.255|1618 Principado-Bispado de L;1626 Principado-Bispado de L;1634 Principado-Bispado de L
Besançon 6.02 47.24|1618 Franco-Condado (Esp;1626 Franco-Condado (Esp;1634 Franco-Condado (Esp
Estrasburgo 7.75 48.58|1618 Cidade Livre;1626 Cidade Livre;1634 Cidade Livre
Zweibrücken 7.36 49.25|1618 Ducado do Pal;1626 Ducado do Pal;1634 Ducado do Pal
Amsterdã 4.9 52.37|1618 República das Sete;1626 República das Sete;1634 República das Sete
Halle 11.97 51.48|1618 Arcebispado;1626 Arcebispado;1634 Arcebispado
Brunsvique 10.52 52.27|1618 Cidade de B;1626 Cidade de B;1634 Cidade de B
Oldenburg 8.21 53.14|1618 Condado de Old;1626 Condado de Old;1634 Condado de Old
Altenburg 12.43 50.99|1618 Ducado de Saxe-Alt;1626 Ducado de Saxe-Alt;1634 Ducado de Saxe-Alt
Weimar 11.33 50.98|1618 Ducado de Saxe-Wei;1626 Ducado de Saxe-Wei;1634 Ducado de Saxe-Wei
Neuburg 11.18 48.73|1618 Ducado do Palatinado-Neu;1626 Ducado do Palatinado-Neu;1634 Ducado do Palatinado-Neu
Sulzbach 11.75 49.5|1618 Ducado do Palatinado-Sul;1626 Ducado do Palatinado-Sul;1634 Ducado do Palatinado-Sul
Velikiye_Luki 30.54 56.34|1618 Czarado;1626 Czarado;1634 Czarado
Khotyn 26.49 48.51|1618 Principado da Mol;1626 Principado da Mol;1634 Principado da Mol
Hualien 121.55 23.98|1618 Povos indígenas de T;1626 Povos indígenas de T;1634 Povos indígenas de T
Kashgar 75.99 39.47|1618 Canato de Y;1626 Canato de Y;1634 Canato de Y
Hami 93.5 42.8|1618 Canato de Y;1626 Canato de Y;1634 Canato de Y
Chittagong 91.83 22.35|1618 Reino de Mrauk;1626 Reino de Mrauk;1634 Reino de Mrauk
Daca 90.41 23.71|1618 Império Mogol;1626 Império Mogol;1634 Império Mogol
Cooch_Behar 89.45 26.32|1618 Reino de Cooch;1626 Reino de Cooch;1634 Reino de Cooch
Mumbai 72.88 19.07|1618 Província do Norte;1626 Província do Norte;1634 Província do Norte
Cochim 76.26 9.95|1618 Praças port;1626 Praças port;1634 Praças port
Quilon 76.6 8.9|1618 Praças port;1626 Praças port;1634 Praças port
Thanjavur 79.13 10.79|1618 Reino de Thanjavur (nai;1626 Reino de Thanjavur (nai;1634 Reino de Thanjavur (nai
Baçorá 47.78 30.5|1618 Eialete;1626 Eialete;1634 Eialete
Hofuf 49.58 25.38|1618 Império Oto;1626 Império Oto;1634 Império Oto
Cao_Bằng 106.26 22.67|1618 Cao;1626 Cao;1634 Cao
Hanói 105.85 21.03|1618 Đại;1626 Đại;1634 Đại
Semarang 110.42 -7.1|1618 Sultanato de Mat;1626 Sultanato de Mat;1634 Sultanato de Mat
Banten 106.15 -6.12|1618 Sultanato de Ban;1626 Sultanato de Ban;1634 Sultanato de Ban
Bone 120.25 -4.54|1618 Sultanato de Gowa;1626 Sultanato de Gowa;1634 Sultanato de Gowa
Padang 100.4 -0.93|1618 Sultanato de Ac;1626 Sultanato de Ac;1634 Sultanato de Ac
Guam 144.79 13.45|1618 Guam (c;1626 Guam (c;1634 Guam (c
Filadélfia -75.17 39.98|1618 Lenapes;1626 Lenapes;1634 Lenapes
Santa_Fé -105.94 35.69|1618 Vice-Reino da N;1626 Vice-Reino da N;1634 Vice-Reino da N
Colônia_do_Sacramento -57.75 -34.42|1618 Vice-Reino do P;1626 Vice-Reino do P;1634 Vice-Reino do P
Cafayate -65.98 -26.07|1618 Vales;1626 Vales;1634 Vales
Agadir -9.55 30.42|1618 Principado de Taz;1626 Principado de Taz;1634 Principado de Taz
Mehdia -6.65 34.26|1618 La Mamora;1626 La Mamora;1634 La Mamora
Ayawaso -0.28 5.68|1618 Reino de Acra;1626 Reino de Acra;1634 Reino de Acra
Pungo_Andongo 15.58 -9.67|1618 Reino do Nd;1626 Reino do Nd;1634 Reino do Nd
Bulawayo 28.58 -20.15|1618 Reino de Butua;1626 Reino de Butua;1634 Reino de Butua
Pristina 21.17 42.66|1618 Império Otomano;1626 Império Otomano;1634 Império Otomano
Podgorica 19.26 42.44|1618 Império Otomano;1626 Império Otomano;1634 Império Otomano
Bratislava_44 17.11 48.15|1618 Monarquia;1626 Monarquia;1634 Monarquia
São_Tomé_de_Meliapor 80.25 13.02|1618 São Tomé de Meliapor (Portugal;1626 São Tomé de Meliapor (Portugal;1634 São Tomé de Meliapor (Portugal
Louisbourg -60.9 45.65|1618 Acádia (Fr;1626 Acádia (Fr;1634 Acádia (Fr
Charlottetown -63.1 46.25|1618 Acádia (Fr;1626 Acádia (Fr;1634 Acádia (Fr
Vác 19.13 47.78|1618 Império Oto;1626 Império Oto;1634 Império Oto
Timișoara 21.23 45.75|1618 Império Oto;1626 Império Oto;1634 Império Oto
Sarajevo 18.41 43.86|1618 Império Oto;1626 Império Oto;1634 Império Oto
Brașov 25.6 45.65|1618 Principado da Transilvânia (vassalo;1626 Principado da Transilvânia (vassalo;1634 Principado da Transilvânia (vassalo
Zagreb 15.98 45.81|1618 Monarquia;1626 Monarquia;1634 Monarquia
Mostar 17.81 43.34|1618 Império Oto;1626 Império Oto;1634 Império Oto
Split 16.45 43.52|1618 República de Ven;1626 República de Ven;1634 República de Ven
Dubrovnik 18.1 42.65|1618 República de Rag;1626 República de Rag;1634 República de Rag
Lefkada 20.7 38.75|1618 Império Oto;1626 Império Oto;1634 Império Oto
Corfu 19.9 39.6|1618 República de Ven;1626 República de Ven;1634 República de Ven
Tessalônica 22.95 40.65|1618 Império Oto;1626 Império Oto;1634 Império Oto
Iași 27.59 47.16|1618 Principado da Mol;1626 Principado da Mol;1634 Principado da Mol
Bucareste 26.1 44.43|1618 Principado da Val;1626 Principado da Val;1634 Principado da Val
Abakan 91.4 53.7|1618 Quirguizes;1626 Quirguizes;1634 Quirguizes
Urga 106.9 47.92|1618 Mongóis;1626 Mongóis;1634 Mongóis
Luxemburgo 6.13 49.61|1618 Países Baixos Esp;1626 Países Baixos Esp;1634 Países Baixos Esp
Milão 9.19 45.46|1618 Espanha;1626 Espanha;1634 Espanha
Gênova 8.93 44.41|1618 República de Gên;1626 República de Gên;1634 República de Gên
Madri -3.7 40.42|1618 Espanha;1626 Espanha;1634 Espanha
Orã -0.64 35.7|1618 Orã;1626 Orã;1634 Orã
Isfahan 51.67 32.65|1618 Pérsia;1626 Pérsia;1634 Pérsia
Délhi 77.2 28.65|1618 Império Mog;1626 Império Mog;1634 Império Mog
Goa 73.9 15.5|1618 Goa;1626 Goa;1634 Goa
Saigon 106.7 10.78|1618 Reino do Camb;1626 Reino do Camb;1634 Reino do Camb
Manila 120.98 14.6|1618 Filipinas;1626 Filipinas;1634 Filipinas
Québec -71.21 46.81|1618 Nova Fran;1626 Nova Fran;1634 Nova Fran
Nojpetén -89.89 16.93|1618 Reino Itzá;1626 Reino Itzá;1634 Reino Itzá
Cidade_do_México -99.13 19.43|1618 Vice-Reino da Nova;1626 Vice-Reino da Nova;1634 Vice-Reino da Nova
Havana -82.38 23.13|1618 Cuba/Capitania;1626 Cuba/Capitania;1634 Cuba/Capitania
Palmares -36.05 -9.17|1618 Quilombo;1626 Quilombo;1634 Quilombo
Lima -77.03 -12.05|1618 Vice-Reino do Pe;1626 Vice-Reino do Pe;1634 Vice-Reino do Pe
Santiago -70.65 -33.45|1618 Capitania-Geral do Ch;1626 Capitania-Geral do Ch;1634 Capitania-Geral do Ch
Hotin 26.49 48.51|1618 Principado da Moldávia;1626 Principado da Moldávia;1634 Principado da Moldávia
Thatta 67.92 24.75|1618 Império Mogol;1626 Império Mogol;1634 Império Mogol
Buda 19.04 47.5|1618 Império Oto;1626 Império Oto;1634 Império Oto
Gante 3.72 51.05|1618 Países Baixos Espanhóis;1626 Países Baixos Espanhóis;1634 Países Baixos Espanhóis
Lêucade 20.7 38.83|1618 Império Oto;1626 Império Oto;1634 Império Oto
Malang 112.63 -7.98|1618 Sultanato de Mat;1626 Sultanato de Mat;1634 Sultanato de Mat
Machilipatnam 81.14 16.19|1618 Sultanato de Gol;1626 Sultanato de Gol;1634 Sultanato de Gol
Hyderabad_Decão 78.47 17.38|1618 Sultanato de Gol;1626 Sultanato de Gol;1634 Sultanato de Gol
Petropavlovsk-Kamchatski 158.65 53.02|1618 Itelmenes;1626 Itelmenes;1634 Itelmenes
Hyderabad-Sind 68.37 25.39|1618 Império Mog;1626 Império Mog;1634 Império Mog
Bencoolen 102.26 -3.8|1618 Sumatra;1626 Sumatra;1634 Sumatra
Lexington -84.5 38.04|1618 Vale do Ohio;1626 Vale do Ohio;1634 Vale do Ohio
Columbus -83.0 39.96|1618 Vale do Ohio;1626 Vale do Ohio;1634 Vale do Ohio
Alessandria 8.61 44.91|1618 Espanha;1626 Espanha;1634 Espanha
Mirandola 11.07 44.89|1618 Ducado de Mir;1626 Ducado de Mir;1634 Ducado de Mir
Barcelonnette 6.65 44.39|1618 Ducado de Sab;1626 Ducado de Sab;1634 Ducado de Sab
Finale 8.34 44.17|1618 Espanha;1626 Espanha;1634 Espanha
Cagliari 9.11 39.22|1618 Espanha;1626 Espanha;1634 Espanha
Palermo 13.36 38.12|1618 Espanha;1626 Espanha;1634 Espanha
Merano 11.16 46.67|1618 Monarquia;1626 Monarquia;1634 Monarquia
Liège 5.57 50.64|1618 Principado-Bispado de Liège;1626 Principado-Bispado de Liège;1634 Principado-Bispado de Liège
Berlim 13.4 52.52|1618 Brandemburgo-Pr;1626 Brandemburgo-Pr;1634 Brandemburgo-Pr
Celle 10.08 52.62|1618 Principado de Lun;1626 Principado de Lun;1634 Principado de Lun
Kiel 10.13 54.32|1618 Ducado de Hol;1626 Ducado de Hol;1634 Ducado de Hol
Quedlinburg 11.15 51.79|1618 Estados men;1626 Estados men;1634 Estados men
Nordhausen 10.79 51.5|1618 Estados men;1626 Estados men;1634 Estados men
Neuchâtel 6.93 47.0|1618 Principado de Neu;1626 Principado de Neu;1634 Principado de Neu
Mahón 4.26 39.88|1618 Espanha;1626 Espanha;1634 Espanha
Trípoli 13.18 32.88|1618 Tripolitânia ot;1626 Tripolitânia ot;1634 Tripolitânia ot
Narva 28.17 59.37|1618 Suécia;1626 Suécia;1634 Suécia
São_Petersburgo 30.35 59.93|1618 Suécia;1626 Suécia;1634 Suécia
Vyborg 28.73 60.71|1618 Suécia;1626 Suécia;1634 Suécia
Turku 22.27 60.45|1618 Suécia;1626 Suécia;1634 Suécia
Estocolmo 18.07 59.33|1618 Suécia;1626 Suécia;1634 Suécia
Jodhpur 73.02 26.29|1618 Império Mog;1626 Império Mog;1634 Império Mog
Kumasi -1.62 6.69|1618 Estados ax;1626 Estados ax;1634 Estados ax
Luang_Prabang 102.14 19.89|1618 Reino de Lan;1626 Reino de Lan;1634 Reino de Lan
Vientiane 102.61 17.96|1618 Reino de Lan;1626 Reino de Lan;1634 Reino de Lan
Georgetown -58.16 6.81|1618 Essequibo;1626 Essequibo;1634 Essequibo
Paramushir 155.8 50.35|1618 Ainus;1626 Ainus;1634 Ainus
Simushir 152.0 47.0|1618 Ainus;1626 Ainus;1634 Ainus
Kunashir 145.9 44.15|1618 Ainus;1626 Ainus;1634 Ainus
Novara 8.62 45.45|1618 Espanha;1626 Espanha;1634 Espanha
Vigevano 8.86 45.32|1618 Espanha;1626 Espanha;1634 Espanha
Sassari 8.56 40.73|1618 Espanha;1626 Espanha;1634 Espanha
Bari 16.87 41.1|1618 Espanha;1626 Espanha;1634 Espanha
Orbetello 11.21 42.46|1618 Espanha;1626 Espanha;1634 Espanha
Helsinque 24.94 60.17|1618 Suécia;1626 Suécia;1634 Suécia
Savonlinna 28.88 61.87|1618 Suécia;1626 Suécia;1634 Suécia
Kythira 23.0 36.2|1618 República de Ven;1626 República de Ven;1634 República de Ven
Ramanathapuram 78.83 9.37|1618 Reino de Mad;1626 Reino de Mad;1634 Reino de Mad
Nassau -77.35 25.06|1618 Bahamas;1626 Bahamas;1634 Bahamas
Farrukhabad 79.58 27.40|1618 Império Mog;1626 Império Mog;1634 Império Mog
Ha_Tien 104.49 10.38|1618 Reino do Cam;1626 Reino do Cam;1634 Reino do Cam
Champasak 105.87 14.89|1618 Reino de Lan;1626 Reino de Lan;1634 Reino de Lan
Anadyr 177.0 64.8|1618 Chukotka;1626 Chukotka;1634 Chukotka
Barnaul 83.77 53.35|1618 Altai;1626 Altai;1634 Altai
Iqaluit -68.52 63.75|1618 Inuítes;1626 Inuítes;1634 Inuítes
Kuujjuaq -68.4 58.1|1618 Innus;1626 Innus;1634 Innus
Parma 10.33 44.8|1618 Ducado de Parma (Far;1626 Ducado de Parma (Far;1634 Ducado de Parma (Far
Bastia 9.45 42.7|1618 República de Gên;1626 República de Gên;1634 República de Gên
Corte 9.15 42.31|1618 República de Gên;1626 República de Gên;1634 República de Gên
Bergen_op_Zoom 4.29 51.49|1618 República das Sete;1626 República das Sete;1634 República das Sete
Hanau 8.92 50.13|1618 Condado de Han;1626 Condado de Han;1634 Condado de Han
Kazan 49.12 55.79|1618 Czarado;1626 Czarado;1634 Czarado
Kragujevac 20.92 44.02|1618 Império Oto;1626 Império Oto;1634 Império Oto
Craiova 23.8 44.32|1618 Principado da Val;1626 Principado da Val;1634 Principado da Val
Imotski 17.21 43.45|1618 Império Oto;1626 Império Oto;1634 Império Oto
San_Sebastián -1.98 43.32|1618 Reino da Esp/Espanha;1626 Reino da Esp/Espanha;1634 Reino da Esp/Espanha
Nikopol 34.4 47.57|1618 Sich;1626 Sich;1634 Sich
Tbilisi 44.79 41.72|1618 Reinos de Kartli e Kakheti (vassalos da P;1626 Reinos de Kartli e Kakheti (vassalos da P;1634 Reinos de Kartli e Kakheti (vassalos da P
Ganja 46.36 40.68|1618 Pérsia;1626 Pérsia;1634 Pérsia
Kapan 46.41 39.2|1618 Pérsia;1626 Pérsia;1634 Pérsia
Şamaxı 48.64 40.63|1618 Pérsia;1626 Pérsia;1634 Pérsia
Derbent 48.29 42.06|1618 Pérsia;1626 Pérsia;1634 Pérsia
Baku 49.87 40.41|1618 Pérsia;1626 Pérsia;1634 Pérsia
Rasht 49.58 37.28|1618 Pérsia;1626 Pérsia;1634 Pérsia
Tabriz 46.29 38.08|1618 Pérsia;1626 Pérsia;1634 Pérsia
Shiraz 52.54 29.6|1618 Pérsia;1626 Pérsia;1634 Pérsia
Teerã 51.40 35.69|1618 Pérsia;1626 Pérsia;1634 Pérsia
Kerman 57.08 30.28|1618 Pérsia;1626 Pérsia;1634 Pérsia
Gorgan 54.44 36.84|1618 Pérsia;1626 Pérsia;1634 Pérsia
Mashhad 59.6 36.3|1618 Pérsia;1626 Pérsia;1634 Pérsia
Herat 62.2 34.35|1618 Pérsia;1626 Pérsia;1634 Pérsia
Cabul 69.17 34.53|1618 Império Mog;1626 Império Mog;1634 Império Mog
Murshidabad 88.27 24.18|1618 Império Mog;1626 Império Mog;1634 Império Mog
Cuttack 85.88 20.46|1618 Império Mog;1626 Império Mog;1634 Império Mog
Patna 85.14 25.6|1618 Império Mog;1626 Império Mog;1634 Império Mog
Lucknow 80.95 26.85|1618 Império Mog;1626 Império Mog;1634 Império Mog
Benares 82.97 25.32|1618 Império Mog;1626 Império Mog;1634 Império Mog
Bharatpur 77.49 27.22|1618 Império Mog;1626 Império Mog;1634 Império Mog
Surat 72.83 21.2|1618 Império Mog;1626 Império Mog;1634 Império Mog
Bharuch 72.99 21.7|1618 Império Mog;1626 Império Mog;1634 Império Mog
Trivandrum 76.94 8.52|1618 Reino de Ven;1626 Reino de Ven;1634 Reino de Ven
Sambalpur 83.97 21.47|1618 Reino de Sam;1626 Reino de Sam;1634 Reino de Sam
Balangir 83.49 20.72|1618 Reino de Sam;1626 Reino de Sam;1634 Reino de Sam
Bhawanipatna 83.16 19.91|1618 Reino de Kal;1626 Reino de Kal;1634 Reino de Kal
Tashkent 69.25 41.3|1618 Canato Caz;1626 Canato Caz;1634 Canato Caz
Petropavl 69.15 54.0|1618 Canato Caz/Czar;1626 Canato Caz/Czar;1634 Canato Caz/Czar
Aktobe 57.2 50.28|1618 Canato Caz;1626 Canato Caz;1634 Canato Caz
Siak 102.05 0.8|1618 Sultanato de Joh;1626 Sultanato de Joh;1634 Sultanato de Joh
Surakarta 110.83 -7.57|1618 Sultanato de Mat;1626 Sultanato de Mat;1634 Sultanato de Mat
Vĩnh_Long 105.97 10.25|1618 Reino do Cam;1626 Reino do Cam;1634 Reino do Cam
Cần_Thơ 105.78 10.04|1618 Reino do Cam;1626 Reino do Cam;1634 Reino do Cam
Ouidah 2.09 6.4|1618 Reino de Uid;1626 Reino de Uid;1634 Reino de Uid
Allada 2.15 6.66|1618 Reino de All;1626 Reino de All;1634 Reino de All
Nsawam -0.35 5.81|1618 Reino de Akw;1626 Reino de Akw;1634 Reino de Akw
Labé -12.28 11.32|1618 Povos;1626 Povos;1634 Povos
Tiberíades 35.53 32.79|1618 Império Oto;1626 Império Oto;1634 Império Oto
Riad 46.72 24.63|1618 Tribos;1626 Tribos;1634 Tribos
Savannah -81.09 32.08|1618 Nação Creek;1626 Nação Creek;1634 Nação Creek
Natchez -91.4 31.56|1618 Natchez;1626 Natchez;1634 Natchez
Pensacola -87.2 30.42|1618 Fl/Vice-Reino da Nova;1626 Fl/Vice-Reino da Nova;1634 Fl/Vice-Reino da Nova
Bogotá -74.08 4.61|1618 Vice-Reino do Peru;1626 Vice-Reino do Peru;1634 Vice-Reino do Peru
Caracas -66.9 10.48|1618 Províncias da V;1626 Províncias da V;1634 Províncias da V
Assunção -57.6 -25.3|1618 Vice-Reino do Peru;1626 Vice-Reino do Peru;1634 Vice-Reino do Peru
Rosário -60.65 -32.95|1618 Vice-Reino do Peru;1626 Vice-Reino do Peru;1634 Vice-Reino do Peru
Vila_Boa_de_Goiás -50.14 -15.93|1618 Povos;1626 Povos;1634 Povos
Nuuk -51.74 64.18|1618 Groenlândia (in;1626 Groenlândia (in;1634 Groenlândia (in
Rajpipla 73.5 21.87|1618 Império Mog;1626 Império Mog;1634 Império Mog
Brod 18.0 45.1|1618 Império Oto/Monarquia;1626 Império Oto/Monarquia;1634 Império Oto/Monarquia
Orenburg 55.1 51.77|1618 Czarado;1626 Czarado;1634 Czarado
Midnapore 87.32 22.42|1618 Império Mog;1626 Império Mog;1634 Império Mog
Swellendam 20.44 -34.02|1618 Povos coi;1626 Povos coi;1634 Povos coi
Varanasi 83.0 25.32|1618 Império Mog;1626 Império Mog;1634 Império Mog
Dresden 13.74 51.05|1618 Eleitorado da Sax;1626 Eleitorado da Sax;1634 Eleitorado da Sax
Bakhchysarai 33.86 44.75|1618 Canato da Crim;1626 Canato da Crim;1634 Canato da Crim
Merv 61.83 37.6|1618 Pérsia/Tribos;1626 Pérsia/Tribos;1634 Pérsia/Tribos
Lahore 74.34 31.55|1618 Império Mog;1626 Império Mog;1634 Império Mog
Multan 71.47 30.2|1618 Império Mog;1626 Império Mog;1634 Império Mog
Bahawalpur 71.68 29.4|1618 Império Mog;1626 Império Mog;1634 Império Mog
Srinagar 74.8 34.08|1618 Império Mog;1626 Império Mog;1634 Império Mog
Delhi 77.21 28.65|1618 Império Mog;1626 Império Mog;1634 Império Mog
Agra 78.02 27.18|1618 Império Mog;1626 Império Mog;1634 Império Mog
Jaipur 75.79 26.91|1618 Reinos rajputes (vas;1626 Reinos rajputes (vas;1634 Reinos rajputes (vas
Udaipur 73.68 24.58|1618 Reinos rajputes (vas;1626 Reinos rajputes (vas;1634 Reinos rajputes (vas
Ahmedabad 72.57 23.02|1618 Império Mog;1626 Império Mog;1634 Império Mog
Ujjain 75.77 23.18|1618 Império Mog/Confederação Mar;1626 Império Mog/Confederação Mar;1634 Império Mog/Confederação Mar
Thane 72.97 19.2|1618 Província do N;1626 Província do N;1634 Província do N
Bassein 72.83 19.37|1618 Província do N;1626 Província do N;1634 Província do N
Nagpur 79.09 21.15|1618 Reino de Deo;1626 Reino de Deo;1634 Reino de Deo
Madurai 78.12 9.92|1618 Reino de Mad;1626 Reino de Mad;1634 Reino de Mad
Kottayam 76.52 9.59|1618 Principados do c;1626 Principados do c;1634 Principados do c
Tiruchirappalli 78.7 10.8|1618 Reino de Mad;1626 Reino de Mad;1634 Reino de Mad
Bareilly 79.42 28.36|1618 Império Mog;1626 Império Mog;1634 Império Mog
Karikal 79.83 10.92|1618 Reino de Than;1626 Reino de Than;1634 Reino de Than
Katmandu 85.32 27.71|1618 Reinos Malla;1626 Reinos Malla;1634 Reinos Malla
Kirkuk 44.39 35.47|1618 Império Oto;1626 Império Oto;1634 Império Oto
Ras_al-Khaimah 55.96 25.78|1618 Xeicados;1626 Xeicados;1634 Xeicados
Kuwait 47.98 29.37|1618 Emirado de Bani;1626 Emirado de Bani;1634 Emirado de Bani
Acre 35.08 32.93|1618 Império Oto;1626 Império Oto;1634 Império Oto
Haifa 34.99 32.82|1618 Império Oto;1626 Império Oto;1634 Império Oto
Cairo 31.24 30.04|1618 Egito/Império Oto;1626 Egito/Império Oto;1634 Egito/Império Oto
Girga 31.89 26.34|1618 Egito/Império Oto;1626 Egito/Império Oto;1634 Egito/Império Oto
Khiva 60.36 41.38|1618 Canato de Khiva;1626 Canato de Khiva;1634 Canato de Khiva
Bucara 64.42 39.77|1618 Canato de Buk;1626 Canato de Buk;1634 Canato de Buk
Kyzylorda 65.5 44.85|1618 Baixo Syr;1626 Baixo Syr;1634 Baixo Syr
Ava 95.98 21.86|1618 Reino de Toun;1626 Reino de Toun;1634 Reino de Toun
Pegu 96.48 17.34|1618 Reino de Toun;1626 Reino de Toun;1634 Reino de Toun
Yangon 96.15 16.8|1618 Reino de Toun;1626 Reino de Toun;1634 Reino de Toun
Prome 95.22 18.82|1618 Reino de Toun;1626 Reino de Toun;1634 Reino de Toun
Kuala_Selangor 101.28 3.33|1618 Sultanato de Joh;1626 Sultanato de Joh;1634 Sultanato de Joh
Yogyakarta 110.36 -7.8|1618 Sultanato de Mat;1626 Sultanato de Mat;1634 Sultanato de Mat
Serang 106.15 -6.15|1618 Sultanato de Ban;1626 Sultanato de Ban;1634 Sultanato de Ban
Hue 107.59 16.46|1618 Cochinchina;1626 Cochinchina;1634 Cochinchina
Kyebi -0.55 6.17|1618 Estados ak;1626 Estados ak;1634 Estados ak
Rio_Grande -52.1 -32.03|1618 Povos/Charrua/Minuano;1626 Povos/Charrua/Minuano;1634 Povos/Charrua/Minuano
Santo_Ângelo -54.26 -28.3|1618 Vice-Reino do Peru/Missões;1626 Vice-Reino do Peru/Missões;1634 Vice-Reino do Peru/Missões
Roatán -86.53 16.33|1618 Capitania-Geral da Gua;1626 Capitania-Geral da Gua;1634 Capitania-Geral da Gua
Nioro -9.59 15.23|1618 Povos/Tribos;1626 Povos/Tribos;1634 Povos/Tribos
Porto_Alegre -51.23 -30.03|1618 Povos;1626 Povos;1634 Povos
Rampur 79.03 28.81|1618 Império Mog;1626 Império Mog;1634 Império Mog
Baikonur 63.38 45.98|1618 Baixo Syr;1626 Baixo Syr;1634 Baixo Syr
Rivera -55.55 -30.9|1618 Vice-Reino do Peru/Povos;1626 Vice-Reino do Peru/Povos;1634 Vice-Reino do Peru/Povos
Masoller -55.19 -31.16|1618 Vice-Reino do Peru;1626 Vice-Reino do Peru;1634 Vice-Reino do Peru
Encarnação -55.87 -27.3|1618 Vice-Reino do Peru;1626 Vice-Reino do Peru;1634 Vice-Reino do Peru
Patiala 76.39 30.34|1618 Império Mog;1626 Império Mog;1634 Império Mog
Mysore 76.64 12.3|1618 Reino de Mys;1626 Reino de Mys;1634 Reino de Mys
Bednur 75.03 13.82|1618 Reino de Kel;1626 Reino de Kel;1634 Reino de Kel
Hetauda 85.03 27.43|1618 Reino de Makw;1626 Reino de Makw;1634 Reino de Makw
Gorkha 84.63 28.0|1618 Reino de Gor;1626 Reino de Gor;1634 Reino de Gor
Mrauk-U 93.2 20.59|1618 Reino de Mrauk;1626 Reino de Mrauk;1634 Reino de Mrauk
Mergui 98.6 12.44|1618 Reino de Ayu;1626 Reino de Ayu;1634 Reino de Ayu
Ayutthaya 100.57 14.35|1618 Reino de Ayu;1626 Reino de Ayu;1634 Reino de Ayu
Saint_John -66.06 45.27|1618 Acádia;1626 Acádia;1634 Acádia
Syracuse -76.15 43.05|1618 Confederação Haud;1626 Confederação Haud;1634 Confederação Haud
Echota -84.2 35.5|1618 Nação Cher;1626 Nação Cher;1634 Nação Cher
St_Augustine -81.31 29.89|1618 Flórida (Esp;1626 Flórida (Esp;1634 Flórida (Esp
Victoria_SC 55.45 -4.62|1618 */-;1626 */-;1634 */-
Port_Stanley -59.79 -51.52|1618 */-/Ilhas Mal;1626 */-/Ilhas Mal;1634 */-/Ilhas Mal
Paris 2.35 48.86|1618 Reino da França;1626 Reino da França;1634 Reino da França
Mulhouse 7.34 47.75|1618 República de Mulhouse;1626 República de Mulhouse;1634 República de Mulhouse
Veneza 12.33 45.44|1618 República de Ven;1626 República de Ven;1634 República de Ven
Florença 11.25 43.77|1618 Grão-Ducado da Toscana;1626 Grão-Ducado da Toscana;1634 Grão-Ducado da Toscana
Lucca 10.5 43.84|1618 República de Luc;1626 República de Luc;1634 República de Luc
Roma 12.48 41.89|1618 Estados Papais;1626 Estados Papais;1634 Estados Papais
La_Valletta 14.51 35.9|1618 Malta;1626 Malta;1634 Malta
Berna 7.45 46.95|1618 Antiga Conf;1626 Antiga Conf;1634 Antiga Conf
Genebra 6.14 46.2|1618 República de Gen;1626 República de Gen;1634 República de Gen
Salzburgo 13.04 47.8|1618 Principado-Arce;1626 Principado-Arce;1634 Principado-Arce
Münster 7.63 51.96|1618 Principado-Bispado de Mün;1626 Principado-Bispado de Mün;1634 Principado-Bispado de Mün
Düsseldorf 6.78 51.22|1618 Ducado de Berg;1626 Ducado de Berg;1634 Ducado de Berg
Stuttgart 9.18 48.78|1618 Ducado de Würt;1626 Ducado de Würt;1634 Ducado de Würt
Bayreuth 11.58 49.94|1618 Margraviato de Brandemburgo-B;1626 Margraviato de Brandemburgo-B;1634 Margraviato de Brandemburgo-B
Nuremberg 11.08 49.45|1618 Cidade Livre Imperial de Nur;1626 Cidade Livre Imperial de Nur;1634 Cidade Livre Imperial de Nur
Hamburgo 10.0 53.55|1618 Cidade Livre;1626 Cidade Livre;1634 Cidade Livre
Schwerin 11.41 53.63|1618 Ducado de Meck;1626 Ducado de Meck;1634 Ducado de Meck
Douglas -4.48 54.15|1618 Senhorio de Man;1626 Senhorio de Man;1634 Senhorio de Man
Cetinje 18.92 42.39|1618 Príncipe-Bispado de Mon;1626 Príncipe-Bispado de Mon;1634 Príncipe-Bispado de Mon
Kherson 32.61 46.64|1618 Canato da Cri/Sich/Império Oto;1626 Canato da Cri/Sich/Império Oto;1634 Canato da Cri/Sich/Império Oto
Istambul 28.98 41.01|1618 Império Oto;1626 Império Oto;1634 Império Oto
Melitopol 35.37 46.85|1618 Canato da Cri;1626 Canato da Cri;1634 Canato da Cri
Kutaisi 42.7 42.25|1618 Reino de Ime;1626 Reino de Ime;1634 Reino de Ime
Damasco 36.29 33.51|1618 Império Oto;1626 Império Oto;1634 Império Oto
Jerusalém 35.23 31.78|1618 Império Oto;1626 Império Oto;1634 Império Oto
Meca 39.82 21.42|1618 Xerifado de Meca;1626 Xerifado de Meca;1634 Xerifado de Meca
Leh 77.58 34.16|1618 Reino de Lad;1626 Reino de Lad;1634 Reino de Lad
Bhuj 69.67 23.25|1618 Reino de Kut;1626 Reino de Kut;1634 Reino de Kut
Ranchi 85.33 23.36|1618 Chefias;1626 Chefias;1634 Chefias
Jabalpur 79.95 23.17|1618 Reino de Gar;1626 Reino de Gar;1634 Reino de Gar
Jagdalpur 82.02 19.08|1618 Reino de Bas;1626 Reino de Bas;1634 Reino de Bas
Chitradurga 76.4 14.23|1618 Chitra;1626 Chitra;1634 Chitra
Jumla 82.18 29.27|1618 Reinos Bai;1626 Reinos Bai;1634 Reinos Bai
Almora 79.66 29.6|1618 Reino de Kum;1626 Reino de Kum;1634 Reino de Kum
Imphal 93.94 24.81|1618 Reino de Man;1626 Reino de Man;1634 Reino de Man
Bangcoc 100.5 13.75|1618 Reino de Ayu;1626 Reino de Ayu;1634 Reino de Ayu
Patani 101.27 6.87|1618 Reino de Ayu/Sultanato de Pat;1626 Reino de Ayu/Sultanato de Pat;1634 Reino de Ayu/Sultanato de Pat
Phnom_Penh 104.92 11.56|1618 Reino do Cam;1626 Reino do Cam;1634 Reino do Cam
Penang 100.33 5.41|1618 Kedah;1626 Kedah;1634 Kedah
Banyuwangi 114.37 -8.22|1618 Reino de Bla;1626 Reino de Bla;1634 Reino de Bla
Ambon 128.18 -3.7|1618 Índias Orientais Hol;1626 Índias Orientais Hol;1634 Índias Orientais Hol
Cebu 123.89 10.3|1618 Filipinas;1626 Filipinas;1634 Filipinas
Jolo 121.0 6.05|1618 Sultanato de Sulu;1626 Sultanato de Sulu;1634 Sultanato de Sulu
Macau 113.55 22.2|1618 Macau;1626 Macau;1634 Macau
Tóquio 139.69 35.69|1618 Japão;1626 Japão;1634 Japão
Naha 127.68 26.21|1618 Reino de Ry/Reino das Ry/Ryukyu;1626 Reino de Ry/Reino das Ry/Ryukyu;1634 Reino de Ry/Reino das Ry/Ryukyu
Seul 126.98 37.57|1618 Reino de Jos;1626 Reino de Jos;1634 Reino de Jos
Argel 3.06 36.75|1618 Regência;1626 Regência;1634 Regência
El_Jadida -8.5 33.25|1618 Mazagão;1626 Mazagão;1634 Mazagão
Túnis 10.17 36.8|1618 Beilhique;1626 Beilhique;1634 Beilhique
Murzuq 13.92 25.92|1618 Fezzan;1626 Fezzan;1634 Fezzan
Sennar 33.57 13.55|1618 Sultanato Funje;1626 Sultanato Funje;1634 Sultanato Funje
El_Obeid 30.22 13.18|1618 Sultanato Fun;1626 Sultanato Fun;1634 Sultanato Fun
El_Fasher 25.35 13.63|1618 Sultanato de Dar;1626 Sultanato de Dar;1634 Sultanato de Dar
Gondar 37.46 12.6|1618 Abissínia;1626 Abissínia;1634 Abissínia
Kilwa 39.51 -8.96|1618 Sultanato de Kil;1626 Sultanato de Kil;1634 Sultanato de Kil
Quelimane 36.89 -17.88|1618 Moçambique/África Oriental Port;1626 Moçambique/África Oriental Port;1634 Moçambique/África Oriental Port
Abomei 1.99 7.19|1618 Reino do Dao;1626 Reino do Dao;1634 Reino do Dao
Oió 3.93 7.85|1618 Império de Oió;1626 Império de Oió;1634 Império de Oió
Kano 8.52 12.0|1618 Estados hau;1626 Estados hau;1634 Estados hau
Graaff-Reinet 24.53 -32.25|1618 Povos/Khoi/San;1626 Povos/Khoi/San;1634 Povos/Khoi/San
Antananarivo 47.52 -18.91|1618 Reino/Reinos de Ime;1626 Reino/Reinos de Ime;1634 Reino/Reinos de Ime
Chattanooga -85.31 35.05|1618 Reserva/Nação Che;1626 Reserva/Nação Che;1634 Reserva/Nação Che
Montgomery -86.3 32.38|1618 Reserva/Nação Creek;1626 Reserva/Nação Creek;1634 Reserva/Nação Creek
San_Francisco -122.42 37.77|1618 */-;1626 */-;1634 */-
San_Diego -117.16 32.72|1618 */-;1626 */-;1634 */-
Guatemala -90.51 14.63|1618 Capitania-Geral da Gua;1626 Capitania-Geral da Gua;1634 Capitania-Geral da Gua
Kingston -76.79 17.97|1618 Jamaica/Índias Ocid;1626 Jamaica/Índias Ocid;1634 Jamaica/Índias Ocid
Santo_Domingo -69.9 18.48|1618 Santo Domingo (E;1626 Santo Domingo (E;1634 Santo Domingo (E
Port_of_Spain -61.51 10.65|1618 Trinidad (E;1626 Trinidad (E;1634 Trinidad (E
Cusco -71.98 -13.52|1618 Vice-Reino do Peru;1626 Vice-Reino do Peru;1634 Vice-Reino do Peru
La_Paz -68.15 -16.5|1618 Vice-Reino do Peru;1626 Vice-Reino do Peru;1634 Vice-Reino do Peru
Potosí -65.75 -19.58|1618 Vice-Reino do Peru;1626 Vice-Reino do Peru;1634 Vice-Reino do Peru
Mendoza -68.84 -32.89|1618 Capitania-Geral do Ch;1626 Capitania-Geral do Ch;1634 Capitania-Geral do Ch
Temuco -72.6 -38.74|1618 Wallmapu;1626 Wallmapu;1634 Wallmapu
Buenos_Aires -58.38 -34.6|1618 Vice-Reino do Peru/Governorado do Rio;1626 Vice-Reino do Peru/Governorado do Rio;1634 Vice-Reino do Peru/Governorado do Rio
Rio_de_Janeiro -43.2 -22.9|1618 Estado do Bra;1626 Estado do Bra;1634 Estado do Bra
Sydney 151.21 -33.87|1618 Povos;1626 Povos;1634 Povos
Alice_Springs 133.88 -23.7|1618 Arrernte;1626 Arrernte;1634 Arrernte
Auckland 174.76 -36.85|1618 Nova Zel;1626 Nova Zel;1634 Nova Zel
Honolulu -157.86 21.31|1618 Reino/Reinos/Ilhas Hav;1626 Reino/Reinos/Ilhas Hav;1634 Reino/Reinos/Ilhas Hav
Papeete -149.57 -17.54|1618 Taiti/Reino/Povos;1626 Taiti/Reino/Povos;1634 Taiti/Reino/Povos'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in re.split(r';(?! )',r):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q in('-','*None') if x in('*','-') else q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
