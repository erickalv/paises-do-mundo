"""Prova do bloco 1683-1699: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades43.py [b43-formas.json]"""
import json,re,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b43-formas.json')); S=[s for s in S if s['y0']<=1885]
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
T='''Budapeste 19.04 47.5|1683 Império Oto;1685 Império Oto;1686 Monarquia;1699 Monarquia
Esztergom 18.74 47.78|1683 Monarquia;1699 Monarquia
Vác 19.13 47.78|1683 Império Oto;1684 Monarquia
Nové_Zámky 18.16 47.98|1684 Império Oto;1685 Monarquia
Szolnok 20.2 47.18|1684 Império Oto;1685 Monarquia
Szeged 20.15 46.25|1685 Império Oto;1686 Monarquia
Pécs 18.23 46.07|1685 Império Oto;1686 Monarquia
Osijek 18.69 45.55|1686 Império Oto;1687 Monarquia
Eger 20.37 47.9|1686 Império Oto;1687 Monarquia
Székesfehérvár 18.41 47.19|1687 Império Oto;1688 Monarquia
Szigetvár 17.81 46.05|1688 Império Oto;1689 Monarquia
Nagykanizsa 16.99 46.45|1689 Império Oto;1690 Monarquia
Oradea 21.93 47.06|1691 Império Oto;1692 Monarquia;1699 Monarquia
Gyula 21.28 46.64|1694 Império Oto;1695 Monarquia
Timișoara 21.23 45.75|1683 Império Oto;1689 Império Oto;1695 Império Oto;1699 Império Oto
Lugoj 21.9 45.69|1687 Império Oto;1688 Monarquia;1690 Império Oto;1693 Monarquia;1695 Império Oto
Belgrado 20.46 44.8|1687 Império Oto;1688 Sérvia;1689 Sérvia;1690 Império Oto;1699 Império Oto
Niš 21.9 43.32|1688 Império Oto;1689 Sérvia;1690 Império Oto
Sarajevo 18.41 43.86|1683 Império Oto;1697 Império Oto
Kassa_Košice 21.26 48.72|1683 Principado da Alta;1684 Principado da Alta;1685 Monarquia;1699 Monarquia
Mukachevo 22.72 48.44|1684 Principado da Alta;1686 Munkács;1687 Munkács;1688 Monarquia
Cluj 23.59 46.77|1683 Principado da Transilvânia (vassalo;1685 Principado da Transilvânia (vassalo;1686 Principado da Transilvânia;1689 Principado da Transilvânia;1690 Monarquia
Brașov 25.6 45.65|1683 Principado da Transilvânia (vassalo;1688 Principado da Transilvânia;1691 Monarquia
Bratislava 17.11 48.15|1683 Monarquia;1699 Monarquia
Viena 16.37 48.21|1683 Monarquia
Zagreb 15.98 45.81|1683 Monarquia;1699 Monarquia
Gospić 15.37 44.55|1688 Império Oto;1689 Monarquia
Sinj 16.64 43.7|1685 Império Oto;1686 República de Ven;1699 República de Ven
Knin 16.2 44.04|1687 Império Oto;1688 República de Ven
Herceg_Novi 18.53 42.46|1686 Império Oto;1687 República de Ven
Metković 17.65 43.05|1693 Império Oto;1694 República de Ven
Mostar 17.81 43.34|1683 Império Oto;1699 Império Oto
Split 16.45 43.52|1683 República de Ven;1699 República de Ven
Dubrovnik 18.1 42.65|1683 República de Rag;1699 República de Rag
Lefkada 20.7 38.75|1683 Império Oto;1684 República de Ven;1699 República de Ven
Corfu 19.9 39.6|1683 República de Ven
Koroni 21.95 36.8|1684 Império Oto;1685 República de Ven
Nafplio 22.8 37.57|1685 Império Oto;1686 República de Ven;1699 República de Ven
Patras 21.75 38.23|1686 Império Oto;1687 República de Ven
Corinto 22.9 37.92|1686 Império Oto;1687 República de Ven
Monemvasia 23.04 36.69|1689 Império Oto;1690 República de Ven
Atenas 23.73 37.98|1686 Império Oto;1687 República de Ven;1688 Império Oto;1699 Império Oto
Quios 26.1 38.35|1693 Império Oto;1694 República de Ven;1695 Império Oto
Vlorë 19.49 40.46|1689 Império Oto;1690 República de Ven;1691 Império Oto
Tessalônica 22.95 40.65|1683 Império Oto;1699 Império Oto
Kamianets 26.58 48.68|1683 Podólia;1690 Podólia;1698 Podólia;1699 República das Duas
Bar 27.68 49.08|1683 Podólia;1684 República das Duas
Lviv 24.03 49.84|1683 República das Duas
Suceava 26.26 47.65|1690 Principado da Mol;1691 Moldávia;1698 Moldávia;1699 Principado da Mol
Iași 27.59 47.16|1683 Principado da Mol;1695 Principado da Mol
Bucareste 26.1 44.43|1683 Principado da Val;1699 Principado da Val
Azov 39.42 47.1|1695 Azov (fort;1696 Czarado;1699 Czarado
Beryslav 33.43 46.84|1694 Canato da Cri/Império Oto;1695 Kazikermen;1699 Kazikermen
Kyiv 30.52 50.45|1683 Czarado;1699 Czarado
Poltava 34.55 49.59|1683 Hetmanato;1699 Hetmanato
Albazin 124.1 53.4|1683 Czarado;1688 Czarado;1689 Império Qing
Nerchinsk 116.55 51.98|1683 Czarado;1699 Czarado
Abakan 91.4 53.7|1683 Quirguizes;1699 Quirguizes
Petropavlovsk 158.65 53.02|1690 Itelmenes;1698 Kamchatka
Urga 106.9 47.92|1683 Mongóis;1687 Mongóis;1689 Khalkha;1691 Império Qing;1699 Império Qing
Khovd 91.64 48.0|1690 Canato Zung;1696 Canato Zung;1697 Império Qing
Hami 93.5 42.83|1690 Canato Zung;1697 Império Qing
Kashgar 75.99 39.47|1683 Altishahr;1699 Altishahr
Lhasa 91.1 29.65|1683 Canato Khoshut;1699 Canato Khoshut
Tainan 120.2 23.0|1683 Império Qing;1699 Império Qing
Luxemburgo 6.13 49.61|1683 Países Baixos Esp;1684 Luxemburgo;1697 Luxemburgo;1698 Países Baixos Esp
Mons 3.95 50.45|1690 Países Baixos Espanhóis;1691 Países Baixos Espanhóis (ocup;1697 Países Baixos Espanhóis (ocup;1698 Países Baixos Espanhóis
Namur 4.87 50.47|1691 Países Baixos Espanhóis;1692 Países Baixos Espanhóis (ocup;1694 Países Baixos Espanhóis (ocup;1695 Países Baixos Espanhóis
Charleroi 4.44 50.41|1692 Países Baixos Espanhóis;1693 Países Baixos Espanhóis (ocup;1698 Países Baixos Espanhóis
Kortrijk 3.26 50.83|1683 Países Baixos Espanhóis (ocup;1685 Países Baixos Espanhóis;1690 Países Baixos Espanhóis (ocup;1698 Países Baixos Espanhóis
Bruxelas 4.35 50.85|1683 Países Baixos Espanhóis;1695 Países Baixos Espanhóis;1699 Países Baixos Espanhóis
Ieper 2.88 50.85|1683 Reino da França;1699 Reino da França
Dinant 4.91 50.26|1683 Dinant;1697 Dinant;1698 Principado-Bispado de Li
Huy 5.24 50.52|1692 Principado-Bispado de Li;1693 Huy;1694 Principado-Bispado de Li
Lille 3.06 50.63|1683 Reino da França;1699 Reino da França
Estrasburgo 7.75 48.58|1683 Reino da França;1699 Reino da França
Freiburg 7.85 48.0|1683 Reino da França;1697 Reino da França;1698 Monarquia
Nancy 6.18 48.69|1683 Ducado da Lorena (ocup;1697 Ducado da Lorena (ocup;1698 Ducado da Lorena
Orange 4.81 44.14|1683 Principado de Orange (ocup;1698 Principado de Orange
Zweibrücken 7.36 49.25|1683 Ducado do Palatinado-Z;1697 Ducado do Palatinado-Zweibrücken (anex;1698 Ducado do Palatinado-Z
Philippsburg 8.45 49.23|1687 Principado-Bispado de Esp/Monarquia;1688 Philippsburg;1697 Philippsburg
Mainz 8.27 50.0|1687 Eleitorado de Mog;1688 Renânia;1689 Eleitorado de Mog;1699 Eleitorado de Mog
Heidelberg 8.7 49.41|1687 Eleitorado do Pal;1688 Renânia;1689 Eleitorado do Pal
Trier 6.64 49.76|1687 Eleitorado de Tré;1688 Renânia;1697 Renânia;1698 Eleitorado de Tré
Bonn 7.1 50.73|1687 Eleitorado de Col;1688 Renânia;1689 Eleitorado de Col
Colônia 6.96 50.94|1683 Cidade Livre Imperial de Col;1688 Cidade Livre Imperial de Col
Kaiserslautern 7.77 49.44|1688 Renânia;1696 Renânia;1698 Eleitorado do Pal
Pinerolo 7.33 44.88|1683 Reino da França;1695 Reino da França;1696 Ducado de Sab
Chambéry 5.92 45.57|1689 Ducado de Sab;1690 Ducado de Saboia (ocup;1695 Ducado de Saboia (ocup;1696 Ducado de Sab
Nice 7.27 43.7|1690 Ducado de Sab;1691 Condado de Nice;1695 Condado de Nice;1696 Ducado de Sab
Turim 7.68 45.07|1683 Ducado de Sab;1695 Ducado de Sab
Milão 9.19 45.46|1683 Espanha;1699 Espanha
Nápoles 14.25 40.85|1683 Espanha;1699 Espanha
Gênova 8.93 44.41|1683 República de Gên;1699 República de Gên
Guastalla 10.65 44.92|1683 Ducado de Mân;1691 Ducado de Mân;1692 Ducado de Gua
Barcelona 2.17 41.39|1696 Espanha;1697 Catalunha;1698 Espanha
Girona 2.82 41.98|1693 Espanha;1694 Catalunha;1697 Catalunha;1698 Espanha
Roses 3.17 42.27|1692 Espanha;1693 Catalunha;1698 Espanha
Madri -3.7 40.42|1683 Espanha;1699 Espanha
Lisboa -9.14 38.72|1683 Reino de Port;1699 Reino de Port
Dublin -6.26 53.35|1688 Reino da Irl;1689 Irlanda jac;1690 Reino da Irl
Limerick -8.62 52.66|1689 Irlanda jac;1690 Irlanda jac;1691 Reino da Irl
Derry -7.31 55.0|1689 Reino da Irl
Londres -0.12 51.5|1683 Reino da Ing;1699 Reino da Ing
Edimburgo -3.19 55.95|1683 Reino da Esc;1699 Reino da Esc
Hanôver 9.73 52.37|1683 Principado de Cal;1691 Principado de Cal;1692 Eleitorado de Han
Schleswig 9.55 54.52|1683 Ducado de Holstein-G;1685 Ducado de Sch;1689 Ducado de Holstein-G
Güstrow 12.18 53.79|1683 Ducado de Mecklemburgo-G;1694 Ducado de Mecklemburgo-G;1695 Mecklemburgo-G
Ratzeburg 10.77 53.7|1688 Ducado de Saxe-L;1689 Principado de Lun
Riga 24.1 56.95|1683 Suécia;1699 Suécia
Tânger -5.81 35.78|1683 Tânger;1684 Marrocos;1699 Marrocos
Larache -6.15 35.19|1688 Larache;1689 Marrocos
Arzila -6.03 35.46|1690 Arzila;1692 Marrocos
Orã -0.64 35.7|1683 Orã;1699 Orã
Arguim -16.42 20.6|1684 Emirados/Tribos;1685 Arguim;1699 Arguim;1710 Arguim;1720 Arguim
Mombaça 39.64 -4.03|1683 Mombaça;1697 Mombaça;1698 Mascate;1699 Mascate
Malindi 40.1 -3.2|1690 Cidades-Estado sua;1698 Mascate
Zanzibar 39.2 -6.16|1690 Zanzibar;1698 Mascate
Bulawayo 28.58 -20.15|1683 Império Roz;1699 Império Roz
Mount_Darwin 31.58 -16.77|1685 Reino de Mutapa (v;1695 Reino de Mutapa;1720 Reino de Mutapa
Baçorá 47.8 30.5|1690 Império Oto;1695 Baçorá (x;1697 Baçorá (o;1699 Baçorá (o
Bagdá 44.4 33.3|1683 Império Oto;1699 Império Oto
Isfahan 51.67 32.65|1683 Pérsia;1699 Pérsia
Bijapur 75.72 16.83|1685 Sultanato de Bij;1686 Império Mog
Hyderabad 78.47 17.38|1686 Sultanato de Gol;1687 Império Mog;1699 Império Mog
Adoni 77.27 15.63|1687 Carnataca;1688 Império Mog
Raigad 73.44 18.23|1683 Reino Mar;1688 Reino Mar;1689 Decão
Satara 74.0 17.68|1685 Reino Mar;1690 Decão;1699 Decão
Gingee 79.42 12.25|1685 Reino Mar;1697 Reino Mar;1698 Império Mog
Bangalore 77.59 12.97|1686 Reino Mar;1687 Reino de Mys;1699 Reino de Mys
Madras 80.27 13.08|1683 Índia (Comp;1699 Índia (Comp
Mumbai 72.85 19.0|1683 Índia (Comp;1699 Índia (Comp
Calcutá 88.36 22.57|1689 Império Mog;1690 Índia (Comp;1699 Índia (Comp
Pondicherry 79.8 11.93|1683 Índia Fran;1692 Índia Fran;1693 Pondicherry;1698 Pondicherry;1699 Índia Fran
Délhi 77.2 28.65|1683 Império Mog;1699 Império Mog
Goa 73.9 15.5|1683 Goa;1699 Goa
Saigon 106.7 10.78|1683 Reino do Camb;1697 Reino do Camb;1698 Cochinchina;1699 Cochinchina
Phan_Rang 108.9 11.58|1690 Champa;1693 Cochinchina;1695 Principado de Thu/Cochinchina
Tuyên_Quang 105.21 21.82|1690 Senhores Bầu;1699 Đại Việt
Pasuruan 112.9 -7.65|1685 Sultanato de Mat;1686 Domínio;1699 Domínio
Bengkulu 102.27 -3.8|1685 Bencoolen;1699 Bencoolen
Jacarta 106.85 -6.2|1683 Índias Orientais Hol;1699 Índias Orientais Hol
Manila 120.98 14.6|1683 Filipinas;1699 Filipinas
Saipan 145.75 15.2|1690 Marianas;1695 Carolinas
Québec -71.21 46.81|1683 Nova Fran;1699 Nova Fran
Boston -71.06 42.36|1683 Colônias ing;1699 Colônias ing
Port_Royal -65.52 44.74|1689 Acádia (F;1690 Acádia (d;1691 Acádia (F
York_Factory -92.3 57.0|1683 Fort Bou;1685 Terra de Rup;1694 Fort Bou;1696 Terra de Rup;1697 Fort Bou
Moose_Factory -80.72 51.2|1685 Terra de Rup;1686 Baía de James;1692 Baía de James
St_Johns -52.71 47.56|1695 Terra Nova;1696 Península de Av;1697 Terra Nova
Santa_Fé -105.94 35.69|1683 Novo México;1692 Novo México;1693 Vice-Reino da Nova
Loreto -111.34 26.01|1696 Povos da Baixa;1697 Vice-Reino da Nova
Matagorda -96.6 28.8|1685 Fort Saint;1687 Fort Saint
Peoria -89.59 40.69|1685 Illinois;1720 Illinois;1764 Illinois
Columbus_OH -83.0 39.96|1690 Vale do Ohio;1719 Vale do Ohio;1720 Wyandots
Biloxi -88.9 30.4|1699 Luisiana (F
Nojpetén -89.89 16.93|1683 Reino Itzá;1696 Reino Itzá;1697 Capitania-Geral da Gua
Cidade_do_México -99.13 19.43|1683 Vice-Reino da Nova;1699 Vice-Reino da Nova
Cap-Haïtien -72.2 19.76|1683 Saint-Dom;1697 Saint-Dom
Darién -77.75 8.83|1697 Vice-Reino do P;1698 Caledônia;1699 Caledônia
Havana -82.38 23.13|1683 Cuba/Capitania
Palmares -36.05 -9.17|1683 Quilombo;1693 Quilombo;1694 Estado do Bra
Recife -34.88 -8.05|1683 Estado do Bra;1699 Estado do Bra
Salvador -38.5 -12.97|1683 Estado do Bra;1699 Estado do Bra
Belém -48.5 -1.45|1683 Estado do Mar;1699 Estado do Mar
Lima -77.03 -12.05|1683 Vice-Reino do Pe;1699 Vice-Reino do Pe
Colônia -57.84 -34.46|1683 Colônia do Sac;1699 Colônia do Sac
Santiago -70.65 -33.45|1683 Capitania-Geral do Ch;1699 Capitania-Geral do Ch
Waldeck 9.05 51.2|1690 Condado de Wal;1711 Condado de Wal;1712 Principado de Wal
Rudolstadt 11.33 50.72|1690 Condado de Sch;1711 Principado de Sch
Öhringen 9.5 49.2|1700 Condados de Hoh;1744 Principado de Hoh
Hotin 26.49 48.51|1683 Principado da Moldávia;1688 Principado da Moldávia;1699 Principado da Moldávia
Thatta 67.92 24.75|1683 Império Mogol;1699 Império Mogol
Buda 19.04 47.5|1683 Império Oto;1691 Monarquia;1699 Monarquia
Gante 3.72 51.05|1683 Países Baixos Espanhóis;1691 Países Baixos Espanhóis;1699 Países Baixos Espanhóis
Lêucade 20.7 38.83|1683 Império Oto;1691 República de Ven;1698 República de Ven
Pune 73.86 18.52|1683 Reino Mar;1691 Decão oc;1699 Decão oc
Malang 112.63 -7.98|1683 Sultanato de Mat;1691 Domínio de Sur;1699 Domínio de Sur
Gurramkonda 78.58 13.78|1683 Sultanato de Gol;1691 Império Mog;1699 Império Mog
Kadapa 78.82 14.47|1683 Sultanato de Gol;1691 Império Mog;1699 Império Mog
Arcot 79.33 12.9|1683 Sultanato de Gol;1691 Império Mog;1699 Império Mog
Machilipatnam 81.14 16.19|1683 Sultanato de Gol;1691 Império Mog;1699 Império Mog
Gooty 77.65 15.12|1683 Carnataca de Bij;1691 Império Mog;1699 Império Mog
Hyderabad_Decão 78.47 17.38|1683 Sultanato de Gol;1691 Império Mog;1699 Império Mog
Friburgo 7.85 47.99|1683 Reino da Fr;1691 Reino da Fr;1699 Monarquia
Petropavlovsk-Kamchatski 158.65 53.02|1683 Itelmenes;1691 Itelmenes;1699 Kamchatka
Mobile -88.04 30.69|1683 Luisiana (reiv;1691 Luisiana (reiv;1699 Luisiana (Fr
Nova_Orleans -90.07 29.95|1683 Luisiana (reiv;1691 Luisiana (reiv;1699 Luisiana (Fr
Karlsruhe 8.4 49.01|1683 Margraviato de Baden-Dur;1691 Margraviato de Baden-Dur;1699 Margraviato de Baden-Dur
Hyderabad-Sind 68.37 25.39|1683 Império Mog;1691 Império Mog;1699 Império Mog
Bencoolen 102.26 -3.8|1683 Sumatra;1691 Bencoolen;1699 Bencoolen
Lexington -84.5 38.04|1683 Vale do Ohio;1691 Vale do Ohio;1699 Vale do Ohio
Columbus -83.0 39.96|1683 Vale do Ohio;1691 Vale do Ohio;1699 Vale do Ohio
Chicago -87.63 41.87|1683 Miamis;1691 Miamis;1694 Miamis
Fort_Albany -81.68 52.21|1683 Terra de Rup;1691 Baía de James;1699 Terra de Rup
Spišská 20.44 49.0|1683 Principado da Alta/República das Duas;1691 República das Duas/Monarquia;1699 República das Duas/Monarquia
Alessandria 8.61 44.91|1683 Espanha;1691 Espanha;1699 Espanha
Casale 8.45 45.13|1683 Ducado de Mân;1691 Ducado de Mân;1699 Ducado de Mân
Mântua 10.79 45.16|1683 Ducado de Mân;1691 Ducado de Mân;1699 Ducado de Mân
Mirandola 11.07 44.89|1683 Ducado de Mir;1691 Ducado de Mir;1699 Ducado de Mir
Barcelonnette 6.65 44.39|1683 Ducado de Sab;1691 Ducado de Sab;1699 Ducado de Sab
Fenestrelle 7.05 45.04|1683 Reino da Fran;1691 Reino da Fran;1699 Reino da Fran
Finale 8.34 44.17|1683 Espanha;1691 Espanha;1699 Espanha
Cagliari 9.11 39.22|1683 Espanha;1691 Espanha;1699 Espanha
Palermo 13.36 38.12|1683 Espanha;1691 Espanha;1699 Espanha
Porto_Longone 10.4 42.77|1683 Espanha;1691 Espanha;1699 Espanha
Merano 11.16 46.67|1683 Monarquia;1691 Monarquia;1699 Monarquia
Landau 8.12 49.2|1683 Reino da Fran;1691 Reino da Fran;1699 Reino da Fran
Tournai 3.39 50.61|1683 Reino da Fran;1691 Reino da Fran;1699 Reino da Fran
Ypres 2.89 50.85|1683 Reino da Fran;1691 Reino da Fran;1699 Reino da Fran
Dunquerque 2.38 51.03|1683 Reino da Fran;1691 Reino da Fran;1699 Reino da Fran
Liège 5.57 50.64|1683 Principado-Bispado de Liège;1691 Principado-Bispado de Liège;1699 Principado-Bispado de Liège
Munique 11.58 48.14|1683 Eleitorado da Bav;1691 Eleitorado da Bav;1699 Eleitorado da Bav
Berlim 13.4 52.52|1683 Brandemburgo-Pr;1691 Brandemburgo-Pr;1699 Brandemburgo-Pr
Königsberg 20.51 54.71|1683 Brandemburgo-Pr;1691 Brandemburgo-Pr;1699 Brandemburgo-Pr
Celle 10.08 52.62|1683 Principado de Lun;1691 Principado de Lun;1699 Principado de Lun
Bremen_Stade 9.47 53.6|1683 Bremen-Verden (Su;1691 Bremen-Verden (Su;1699 Bremen-Verden (Su
Leipzig 12.37 51.34|1683 Eleitorado da Sax;1691 Eleitorado da Sax;1699 Eleitorado da Sax
Szczecin 14.55 53.43|1683 Pomerânia Su;1691 Pomerânia Su;1699 Pomerânia Su
Stralsund 13.08 54.31|1683 Pomerânia Su;1691 Pomerânia Su;1699 Pomerânia Su
Wismar 11.46 53.89|1683 Wismar (Su;1691 Wismar (Su;1699 Wismar (Su
Kiel 10.13 54.32|1683 Ducado de Hol;1691 Ducado de Hol;1699 Ducado de Hol
Quedlinburg 11.15 51.79|1683 Estados men;1691 Estados men;1699 Estados men
Nordhausen 10.79 51.5|1683 Estados men;1691 Estados men;1699 Estados men
Neuchâtel 6.93 47.0|1683 Principado de Neu;1691 Principado de Neu;1699 Principado de Neu
Mahón 4.26 39.88|1683 Espanha;1691 Espanha;1699 Espanha
Olivença -7.1 38.68|1683 Reino de Port;1691 Reino de Port;1699 Reino de Port
Trípoli 13.18 32.88|1683 Tripolitânia ot;1691 Tripolitânia ot;1699 Tripolitânia ot
Narva 28.17 59.37|1683 Suécia;1691 Suécia;1699 Suécia
Tallinn 24.75 59.43|1683 Suécia;1691 Suécia;1699 Suécia
São_Petersburgo 30.35 59.93|1683 Suécia;1691 Suécia;1699 Suécia
Jelgava 23.72 56.65|1683 Ducado da Cur;1691 Ducado da Cur;1699 Ducado da Cur
Vyborg 28.73 60.71|1683 Suécia;1691 Suécia;1699 Suécia
Turku 22.27 60.45|1683 Suécia;1691 Suécia;1699 Suécia
Estocolmo 18.07 59.33|1683 Suécia;1691 Suécia;1699 Suécia
Varsóvia 21.01 52.23|1683 República das Duas;1691 República das Duas;1699 República das Duas
Kiev 30.52 50.45|1683 Czarado;1691 Czarado;1699 Czarado
Baturyn 32.88 51.34|1683 Hetmanato;1691 Hetmanato;1699 Hetmanato
Bila_Tserkva 30.12 49.8|1683 República das Duas;1691 República das Duas;1699 República das Duas
Moscou 37.62 55.75|1683 Czarado;1691 Czarado;1699 Czarado
Kandahar 65.7 31.61|1683 Pérsia;1691 Pérsia;1699 Pérsia
Jodhpur 73.02 26.29|1683 Império Mog;1691 Império Mog;1699 Império Mog
Kumasi -1.62 6.69|1683 Estados ax;1691 Estados ax;1699 Estados ax
Luang_Prabang 102.14 19.89|1683 Reino de Lan;1691 Reino de Lan;1699 Reino de Lan
Vientiane 102.61 17.96|1683 Reino de Lan;1691 Reino de Lan;1699 Reino de Lan
Louisbourg -60.0 45.92|1683 Acádia (Fr;1691 Acádia (Fr;1699 Acádia (Fr
Placentia -53.96 47.25|1683 Plaisance;1691 Plaisance;1699 Plaisance
Nova_York -73.97 40.75|1683 Colônias ing;1691 Colônias ing;1699 Colônias ing
Quebec -71.25 46.82|1683 Nova Fran;1691 Nova Fran;1699 Nova Fran
Sacramento -57.84 -34.47|1683 Colônia do Sac;1691 Colônia do Sac;1699 Colônia do Sac
Georgetown -58.16 6.81|1683 Essequibo;1691 Essequibo;1699 Essequibo
Paramushir 155.8 50.35|1683 Ainus;1691 Ainus;1699 Ainus
Simushir 152.0 47.0|1683 Ainus;1691 Ainus;1699 Ainus
Kunashir 145.9 44.15|1683 Ainus;1691 Ainus;1699 Ainus
Novara 8.62 45.45|1683 Espanha;1691 Espanha;1699 Espanha
Vigevano 8.86 45.32|1683 Espanha;1691 Espanha;1699 Espanha
Mortara 8.74 45.25|1683 Espanha;1691 Espanha;1699 Espanha
Sassari 8.56 40.73|1683 Espanha;1691 Espanha;1699 Espanha
Messina 15.55 38.19|1683 Espanha;1691 Espanha;1699 Espanha
Bari 16.87 41.1|1683 Espanha;1691 Espanha;1699 Espanha
Orbetello 11.21 42.46|1683 Espanha;1691 Espanha;1699 Espanha
Helsinque 24.94 60.17|1683 Suécia;1691 Suécia;1699 Suécia
Savonlinna 28.88 61.87|1683 Suécia;1691 Suécia;1699 Suécia
Kythira 23.0 36.2|1683 República de Ven;1691 República de Ven;1699 República de Ven
Perth -3.43 56.4|1683 Reino da Esc;1691 Reino da Esc;1699 Reino da Esc
Inverness -4.22 57.48|1683 Reino da Esc;1691 Reino da Esc;1699 Reino da Esc
Ramanathapuram 78.83 9.37|1683 Reino de Mad;1691 Reino de Mad;1699 Reino de Mad
Nassau -77.35 25.06|1683 Bahamas;1691 Bahamas;1699 Bahamas
Farrukhabad 79.58 27.40|1683 Império Mog;1691 Império Mog;1699 Império Mog
Halifax -63.57 44.65|1683 Acádia (Fr;1691 Acádia (Fr;1699 Acádia (Fr
Ha_Tien 104.49 10.38|1683 Reino do Cam;1691 Reino do Cam;1699 Reino do Cam
Charlottetown -63.13 46.24|1683 Acádia (Fr;1691 Acádia (Fr;1699 Acádia (Fr
Braunau 13.04 48.26|1683 Eleitorado da Bav;1691 Eleitorado da Bav;1699 Eleitorado da Bav
Champasak 105.87 14.89|1683 Reino de Lan;1691 Reino de Lan;1699 Reino de Lan
Anadyr 177.0 64.8|1683 Chukotka;1691 Chukotka;1699 Chukotka
Nizhnekolymsk 160.9 68.5|1683 Czarado;1691 Czarado;1699 Czarado
Barnaul 83.77 53.35|1683 Altai;1691 Altai;1699 Altai
Iqaluit -68.52 63.75|1683 Inuítes;1691 Inuítes;1699 Inuítes
Kuujjuaq -68.4 58.1|1683 Innus;1691 Innus;1699 Innus
Montreal_ -73.6 45.5|1683 Nova França;1691 Nova França;1699 Nova França
Parma 10.33 44.8|1683 Ducado de Parma (Far;1691 Ducado de Parma (Far;1699 Ducado de Parma (Far
Bastia 9.45 42.7|1683 República de Gên;1691 República de Gên;1699 República de Gên
Corte 9.15 42.31|1683 República de Gên;1691 República de Gên;1699 República de Gên
Montbéliard 6.8 47.51|1683 Principado de Mont;1691 Principado de Mont;1699 Principado de Mont
Maastricht 5.69 50.85|1683 República das Sete;1691 República das Sete;1699 República das Sete
Bergen_op_Zoom 4.29 51.49|1683 República das Sete;1691 República das Sete;1699 República das Sete
Hanau 8.92 50.13|1683 Condado de Han;1691 Condado de Han;1699 Condado de Han
Weimar 11.33 50.98|1683 Ducado de Saxe-Weimar;1691 Ducado de Saxe-Weimar;1699 Ducado de Saxe-Weimar
Eisenach 10.32 50.98|1683 Ducado de Saxe-Eis;1691 Ducado de Saxe-Eis;1699 Ducado de Saxe-Eis
Kazan 49.12 55.79|1683 Czarado;1691 Czarado;1699 Czarado
Tobolsk 68.25 58.2|1683 Czarado;1691 Czarado;1699 Czarado
Kragujevac 20.92 44.02|1683 Império Oto;1691 Império Oto;1699 Império Oto
Craiova 23.8 44.32|1683 Principado da Val;1691 Principado da Val;1699 Principado da Val
Imotski 17.21 43.45|1683 Império Oto;1691 Império Oto;1699 Império Oto
San_Sebastián -1.98 43.32|1683 Reino da Esp/Espanha;1691 Reino da Esp/Espanha;1699 Reino da Esp/Espanha
Nikopol 34.4 47.57|1683 Sich;1691 Sich;1699 Sich
Tbilisi 44.79 41.72|1683 Reinos de Kartli e Kakheti (vassalos da P;1691 Reinos de Kartli e Kakheti (vassalos da P;1699 Reinos de Kartli e Kakheti (vassalos da P
Yerevan 44.51 40.18|1683 Pérsia;1691 Pérsia;1699 Pérsia
Ganja 46.36 40.68|1683 Pérsia;1691 Pérsia;1699 Pérsia
Kapan 46.41 39.2|1683 Pérsia;1691 Pérsia;1699 Pérsia
Şamaxı 48.64 40.63|1683 Pérsia;1691 Pérsia;1699 Pérsia
Derbent 48.29 42.06|1683 Pérsia;1691 Pérsia;1699 Pérsia
Baku 49.87 40.41|1683 Pérsia;1691 Pérsia;1699 Pérsia
Rasht 49.58 37.28|1683 Pérsia;1691 Pérsia;1699 Pérsia
Tabriz 46.29 38.08|1683 Pérsia;1691 Pérsia;1699 Pérsia
Shiraz 52.54 29.6|1683 Pérsia;1691 Pérsia;1699 Pérsia
Teerã 51.40 35.69|1683 Pérsia;1691 Pérsia;1699 Pérsia
Kerman 57.08 30.28|1683 Pérsia;1691 Pérsia;1699 Pérsia
Gorgan 54.44 36.84|1683 Pérsia;1691 Pérsia;1699 Pérsia
Mashhad 59.6 36.3|1683 Pérsia;1691 Pérsia;1699 Pérsia
Herat 62.2 34.35|1683 Pérsia;1691 Pérsia;1699 Pérsia
Cabul 69.17 34.53|1683 Império Mog;1691 Império Mog;1699 Império Mog
Murshidabad 88.27 24.18|1683 Império Mog;1691 Império Mog;1699 Império Mog
Cuttack 85.88 20.46|1683 Império Mog;1691 Império Mog;1699 Império Mog
Patna 85.14 25.6|1683 Império Mog;1691 Império Mog;1699 Império Mog
Lucknow 80.95 26.85|1683 Império Mog;1691 Império Mog;1699 Império Mog
Benares 82.97 25.32|1683 Império Mog;1691 Império Mog;1699 Império Mog
Bharatpur 77.49 27.22|1683 Império Mog;1691 Império Mog;1699 Império Mog
Nashik 73.79 20.0|1683 Império Mog;1691 Império Mog;1699 Império Mog
Surat 72.83 21.2|1683 Império Mog;1691 Império Mog;1699 Império Mog
Bharuch 72.99 21.7|1683 Império Mog;1691 Império Mog;1699 Império Mog
Trivandrum 76.94 8.52|1683 Reino de Ven;1691 Reino de Ven;1699 Reino de Ven
Sambalpur 83.97 21.47|1683 Reino de Sam;1691 Reino de Sam;1699 Reino de Sam
Balangir 83.49 20.72|1683 Reino de Sam;1691 Reino de Sam;1699 Reino de Sam
Bhawanipatna 83.16 19.91|1683 Reino de Kal;1691 Reino de Kal;1699 Reino de Kal
Xining 101.77 36.62|1683 Império Qing;1691 Império Qing;1699 Império Qing
Golmud 94.9 36.4|1683 Canato Kho;1691 Canato Kho;1699 Canato Kho
Yining 81.33 43.92|1683 Canato Zun;1691 Canato Zun;1699 Canato Zun
Tashkent 69.25 41.3|1683 Canato Caz;1691 Canato Caz;1699 Canato Caz
Petropavl 69.15 54.0|1683 Canato Caz/Czar;1691 Canato Caz/Czar;1699 Canato Caz/Czar
Aktobe 57.2 50.28|1683 Canato Caz;1691 Canato Caz;1699 Canato Caz
Chiang_Mai 98.99 18.79|1683 Lan Na (vas;1691 Lan Na (vas;1699 Lan Na (vas
Siak 102.05 0.8|1683 Sultanato de Joh;1691 Sultanato de Joh;1699 Sultanato de Joh
Surabaia 112.7 -7.3|1683 Sultanato de Mat;1691 Sultanato de Mat;1699 Sultanato de Mat
Surakarta 110.83 -7.57|1683 Sultanato de Mat;1691 Sultanato de Mat;1699 Sultanato de Mat
Vĩnh_Long 105.97 10.25|1683 Reino do Cam;1691 Reino do Cam;1699 Reino do Cam
Cần_Thơ 105.78 10.04|1683 Reino do Cam;1691 Reino do Cam;1699 Reino do Cam
Ouidah 2.09 6.4|1683 Reino de Uid;1691 Reino de Uid;1699 Reino de Uid
Allada 2.15 6.66|1683 Reino de All;1691 Reino de All;1699 Reino de All
Nsawam -0.35 5.81|1683 Reino de Akw;1691 Reino de Akw;1699 Reino de Akw
Labé -12.28 11.32|1683 Povos;1691 Povos;1699 Povos
Hofuf 49.59 25.38|1683 Emirado de Bani;1691 Emirado de Bani;1699 Emirado de Bani
Aden 45.03 12.79|1683 Imamato;1691 Imamato;1699 Imamato
Tiberíades 35.53 32.79|1683 Império Oto;1691 Império Oto;1699 Império Oto
Riad 46.72 24.63|1683 Tribos;1691 Tribos;1699 Tribos
Savannah -81.09 32.08|1683 Nação Creek;1691 Nação Creek;1699 Nação Creek
Charleston -79.93 32.78|1683 Colônias;1691 Colônias;1699 Colônias
Natchez -91.4 31.56|1683 Natchez;1691 Natchez;1699 Natchez
Pensacola -87.2 30.42|1683 Fl/Vice-Reino da Nova;1691 Fl/Vice-Reino da Nova;1699 Fl/Vice-Reino da Nova
Christiansted -64.7 17.74|1683 Santa Cruz (Fr;1691 Santa Cruz (Fr;1699 Santa Cruz (Fr
Bogotá -74.08 4.61|1683 Vice-Reino do Peru;1691 Vice-Reino do Peru;1699 Vice-Reino do Peru
Caracas -66.9 10.48|1683 Províncias da V;1691 Províncias da V;1699 Províncias da V
Assunção -57.6 -25.3|1683 Vice-Reino do Peru;1691 Vice-Reino do Peru;1699 Vice-Reino do Peru
Rosário -60.65 -32.95|1683 Vice-Reino do Peru;1691 Vice-Reino do Peru;1699 Vice-Reino do Peru
Vila_Boa_de_Goiás -50.14 -15.93|1683 Povos;1691 Povos;1699 Povos
Nuuk -51.74 64.18|1683 Groenlândia (in;1691 Groenlândia (in;1699 Groenlândia (in
Rajpipla 73.5 21.87|1683 Império Mog;1691 Império Mog;1699 Império Mog
Brod 18.0 45.1|1683 Império Oto/Monarquia;1691 Império Oto/Monarquia;1699 Império Oto/Monarquia
Kharkiv 36.23 49.99|1683 Czarado;1691 Czarado;1699 Czarado
Orenburg 55.1 51.77|1683 Czarado;1691 Czarado;1699 Czarado
Midnapore 87.32 22.42|1683 Império Mog;1691 Império Mog;1699 Império Mog
Filadélfia -75.16 39.95|1683 Colônias;1691 Colônias;1699 Colônias
Swellendam 20.44 -34.02|1683 Povos coi;1691 Povos coi;1699 Povos coi
Áden 45.0 12.79|1683 Imamato;1691 Imamato;1699 Imamato
Varanasi 83.0 25.32|1683 Império Mog;1691 Império Mog;1699 Império Mog
Beaufort -80.67 32.43|1683 Colônias/Nação Creek;1691 Colônias/Nação Creek;1699 Colônias/Nação Creek
Georgetown_SC -79.29 33.38|1683 Colônias;1691 Colônias;1699 Colônias
Emden 7.21 53.37|1683 Principado da Frís;1691 Principado da Frís;1699 Principado da Frís
Frankfurt 8.68 50.11|1683 Cidade Livre;1691 Cidade Livre;1699 Cidade Livre
Breslávia 17.03 51.11|1683 Monarquia;1691 Monarquia;1699 Monarquia
Praga 14.42 50.09|1683 Monarquia;1691 Monarquia;1699 Monarquia
Dresden 13.74 51.05|1683 Eleitorado da Sax;1691 Eleitorado da Sax;1699 Eleitorado da Sax
Bakhchysarai 33.86 44.75|1683 Canato da Crim;1691 Canato da Crim;1699 Canato da Crim
Merv 61.83 37.6|1683 Pérsia/Tribos;1691 Pérsia/Tribos;1699 Pérsia/Tribos
Lahore 74.34 31.55|1683 Império Mog;1691 Império Mog;1699 Império Mog
Multan 71.47 30.2|1683 Império Mog;1691 Império Mog;1699 Império Mog
Bahawalpur 71.68 29.4|1683 Império Mog;1691 Império Mog;1699 Império Mog
Srinagar 74.8 34.08|1683 Império Mog;1691 Império Mog;1699 Império Mog
Delhi 77.21 28.65|1683 Império Mog;1691 Império Mog;1699 Império Mog
Agra 78.02 27.18|1683 Império Mog;1691 Império Mog;1699 Império Mog
Jaipur 75.79 26.91|1683 Reinos rajputes (vas;1691 Reinos rajputes (vas;1699 Reinos rajputes (vas
Udaipur 73.68 24.58|1683 Reinos rajputes (vas;1691 Reinos rajputes (vas;1699 Reinos rajputes (vas
Ahmedabad 72.57 23.02|1683 Império Mog;1691 Império Mog;1699 Império Mog
Ujjain 75.77 23.18|1683 Império Mog/Confederação Mar;1691 Império Mog/Confederação Mar;1699 Império Mog/Confederação Mar
Thane 72.97 19.2|1683 Província do N;1691 Província do N;1699 Província do N
Bassein 72.83 19.37|1683 Província do N;1691 Província do N;1699 Província do N
Nagpur 79.09 21.15|1683 Reino de Deo;1691 Reino de Deo;1699 Reino de Deo
Madurai 78.12 9.92|1683 Reino de Mad;1691 Reino de Mad;1699 Reino de Mad
Kottayam 76.52 9.59|1683 Principados do c;1691 Principados do c;1699 Principados do c
Tiruchirappalli 78.7 10.8|1683 Reino de Mad;1691 Reino de Mad;1699 Reino de Mad
Bareilly 79.42 28.36|1683 Império Mog;1691 Império Mog;1699 Império Mog
Karikal 79.83 10.92|1683 Reino de Than;1691 Reino de Than;1699 Reino de Than
Katmandu 85.32 27.71|1683 Reinos Malla;1691 Reinos Malla;1699 Reinos Malla
Kirkuk 44.39 35.47|1683 Império Oto;1691 Império Oto;1699 Império Oto
Ras_al-Khaimah 55.96 25.78|1683 Xeicados;1691 Xeicados;1699 Xeicados
Mascate 58.4 23.6|1683 Mascate e;1691 Mascate e;1699 Mascate e
Kuwait 47.98 29.37|1683 Emirado de Bani;1691 Emirado de Bani;1699 Emirado de Bani
Acre 35.08 32.93|1683 Império Oto;1691 Império Oto;1699 Império Oto
Haifa 34.99 32.82|1683 Império Oto;1691 Império Oto;1699 Império Oto
Cairo 31.24 30.04|1683 Egito/Império Oto;1691 Egito/Império Oto;1699 Egito/Império Oto
Girga 31.89 26.34|1683 Egito/Império Oto;1691 Egito/Império Oto;1699 Egito/Império Oto
Khiva 60.36 41.38|1683 Canato de Khiva;1691 Canato de Khiva;1699 Canato de Khiva
Bucara 64.42 39.77|1683 Canato de Buk;1691 Canato de Buk;1699 Canato de Buk
Kyzylorda 65.5 44.85|1683 Baixo Syr;1691 Baixo Syr;1699 Baixo Syr
Urumqi 87.6 43.8|1683 Canato Zun;1691 Canato Zun;1699 Canato Zun
Ava 95.98 21.86|1683 Reino de Toun;1691 Reino de Toun;1699 Reino de Toun
Pegu 96.48 17.34|1683 Reino de Toun;1691 Reino de Toun;1699 Reino de Toun
Yangon 96.15 16.8|1683 Reino de Toun;1691 Reino de Toun;1699 Reino de Toun
Prome 95.22 18.82|1683 Reino de Toun;1691 Reino de Toun;1699 Reino de Toun
Kuala_Selangor 101.28 3.33|1683 Sultanato de Joh;1691 Sultanato de Joh;1699 Sultanato de Joh
Yogyakarta 110.36 -7.8|1683 Sultanato de Mat;1691 Sultanato de Mat;1699 Sultanato de Mat
Serang 106.15 -6.15|1683 Sultanato de Ban;1691 Sultanato de Ban;1699 Sultanato de Ban
Hue 107.59 16.46|1683 Cochinchina;1691 Cochinchina;1699 Cochinchina
Kyebi -0.55 6.17|1683 Estados ak;1691 Estados ak;1699 Estados ak
Rio_Grande -52.1 -32.03|1683 Povos/Charrua/Minuano;1691 Povos/Charrua/Minuano;1699 Povos/Charrua/Minuano
Santo_Ângelo -54.26 -28.3|1683 Vice-Reino do Peru/Missões;1691 Vice-Reino do Peru/Missões;1699 Vice-Reino do Peru/Missões
Roatán -86.53 16.33|1683 Capitania-Geral da Gua;1691 Capitania-Geral da Gua;1699 Capitania-Geral da Gua
Castries -60.99 14.01|1683 Santa Lúcia (neu;1691 Santa Lúcia (neu;1699 Santa Lúcia (neu
Nioro -9.59 15.23|1683 Povos/Tribos;1691 Povos/Tribos;1699 Povos/Tribos
Porto_Alegre -51.23 -30.03|1683 Povos;1691 Povos;1699 Povos
Rampur 79.03 28.81|1683 Império Mog;1691 Império Mog;1699 Império Mog
Baikonur 63.38 45.98|1683 Baixo Syr;1691 Baixo Syr;1699 Baixo Syr
Rivera -55.55 -30.9|1683 Vice-Reino do Peru/Povos;1691 Vice-Reino do Peru/Povos;1699 Vice-Reino do Peru/Povos
Masoller -55.19 -31.16|1683 Vice-Reino do Peru;1691 Vice-Reino do Peru;1699 Vice-Reino do Peru
Encarnação -55.87 -27.3|1683 Vice-Reino do Peru;1691 Vice-Reino do Peru;1699 Vice-Reino do Peru
Patiala 76.39 30.34|1683 Império Mog;1691 Império Mog;1699 Império Mog
Mysore 76.64 12.3|1683 Reino de Mys;1691 Reino de Mys;1699 Reino de Mys
Bednur 75.03 13.82|1683 Reino de Kel;1691 Reino de Kel;1699 Reino de Kel
Hetauda 85.03 27.43|1683 Reino de Makw;1691 Reino de Makw;1699 Reino de Makw
Gorkha 84.63 28.0|1683 Reino de Gor;1691 Reino de Gor;1699 Reino de Gor
Mrauk-U 93.2 20.59|1683 Reino de Mrauk;1691 Reino de Mrauk;1699 Reino de Mrauk
Mergui 98.6 12.44|1683 Reino de Ayu;1691 Reino de Ayu;1699 Reino de Ayu
Ayutthaya 100.57 14.35|1683 Reino de Ayu;1691 Reino de Ayu;1699 Reino de Ayu
Yarkand 77.24 38.42|1683 Altishahr;1691 Altishahr;1699 Altishahr
Pequim 116.4 39.9|1683 Império Qing;1691 Império Qing;1699 Império Qing
Montreal -73.57 45.5|1683 Nova França;1691 Nova França;1699 Nova França
Saint_John -66.06 45.27|1683 Acádia;1691 Acádia;1699 Acádia
Pittsburgh -80.0 40.44|1683 Treze/Luisiana/Wyandots;1691 Treze/Luisiana/Wyandots;1699 Treze/Luisiana/Wyandots
Syracuse -76.15 43.05|1683 Confederação Haud;1691 Confederação Haud;1699 Confederação Haud
Echota -84.2 35.5|1683 Nação Cher;1691 Nação Cher;1699 Nação Cher
St_Augustine -81.31 29.89|1683 Flórida (Esp;1691 Flórida (Esp;1699 Flórida (Esp
Saint-Louis -16.5 16.03|1683 Senegal (Fr;1691 Senegal (Fr;1699 Senegal (Fr
Victoria_SC 55.45 -4.62|1683 */-;1691 */-;1699 */-
Port_Stanley -59.79 -51.52|1683 */-/Ilhas Mal;1691 */-/Ilhas Mal;1699 */-/Ilhas Mal
Paris 2.35 48.86|1683 Reino da França;1691 Reino da França;1699 Reino da França
Mulhouse 7.34 47.75|1683 República de Mulhouse;1691 República de Mulhouse;1699 República de Mulhouse
Veneza 12.33 45.44|1683 República de Ven;1691 República de Ven;1699 República de Ven
Florença 11.25 43.77|1683 Grão-Ducado da Toscana;1691 Grão-Ducado da Toscana;1699 Grão-Ducado da Toscana
Lucca 10.5 43.84|1683 República de Luc;1691 República de Luc;1699 República de Luc
Roma 12.48 41.89|1683 Estados Papais;1691 Estados Papais;1699 Estados Papais
La_Valletta 14.51 35.9|1683 Malta;1691 Malta;1699 Malta
Berna 7.45 46.95|1683 Antiga Conf;1691 Antiga Conf;1699 Antiga Conf
Genebra 6.14 46.2|1683 República de Gen;1691 República de Gen;1699 República de Gen
Salzburgo 13.04 47.8|1683 Principado-Arce;1691 Principado-Arce;1699 Principado-Arce
Cracóvia 19.94 50.06|1683 República das Duas;1691 República das Duas;1699 República das Duas
Gdańsk 18.65 54.35|1683 República das Duas;1691 República das Duas;1699 República das Duas
Vilnius 25.28 54.69|1683 República das Duas;1691 República das Duas;1699 República das Duas
Münster 7.63 51.96|1683 Principado-Bispado de Mün;1691 Principado-Bispado de Mün;1699 Principado-Bispado de Mün
Oldemburgo 8.21 53.14|1683 Condados de Old;1691 Condados de Old;1699 Condados de Old
Düsseldorf 6.78 51.22|1683 Ducado de Berg;1691 Ducado de Berg;1699 Ducado de Berg
Jülich 6.36 50.92|1683 Ducado de Jül;1691 Ducado de Jül;1699 Ducado de Jül
Mannheim 8.47 49.49|1683 Eleitorado do Pal;1691 Eleitorado do Pal;1699 Eleitorado do Pal
Rastatt 8.2 48.86|1683 Margraviato de Baden-Baden;1691 Margraviato de Baden-Baden;1699 Margraviato de Baden-Baden
Stuttgart 9.18 48.78|1683 Ducado de Würt;1691 Ducado de Würt;1699 Ducado de Würt
Bayreuth 11.58 49.94|1683 Margraviato de Brandemburgo-B;1691 Margraviato de Brandemburgo-B;1699 Margraviato de Brandemburgo-B
Nuremberg 11.08 49.45|1683 Cidade Livre Imperial de Nur;1691 Cidade Livre Imperial de Nur;1699 Cidade Livre Imperial de Nur
Hamburgo 10.0 53.55|1683 Cidade Livre;1691 Cidade Livre;1699 Cidade Livre
Schwerin 11.41 53.63|1683 Ducado de Meck;1691 Ducado de Meck;1699 Ducado de Meck
Amsterdã 4.9 52.37|1683 República das Sete;1691 República das Sete;1699 República das Sete
Copenhague 12.57 55.68|1683 Dinamarca-Nor;1691 Dinamarca-Nor;1699 Dinamarca-Nor
Douglas -4.48 54.15|1683 Senhorio de Man;1691 Senhorio de Man;1699 Senhorio de Man
Turbat 63.05 26.0|1683 Canato de Kal;1691 Canato de Kal;1699 Canato de Kal
Cetinje 18.92 42.39|1683 Príncipe-Bispado de Mon;1691 Príncipe-Bispado de Mon;1699 Príncipe-Bispado de Mon
Kherson 32.61 46.64|1683 Canato da Cri/Sich/Império Oto;1691 Canato da Cri/Sich/Império Oto;1699 Canato da Cri/Sich/Império Oto
Istambul 28.98 41.01|1683 Império Oto;1691 Império Oto;1699 Império Oto
Melitopol 35.37 46.85|1683 Canato da Cri;1691 Canato da Cri;1699 Canato da Cri
Hlukhiv 33.91 51.68|1683 Hetmanato;1691 Hetmanato;1699 Hetmanato
Elista 44.27 46.31|1683 Canato Cal;1691 Canato Cal;1699 Canato Cal
Kutaisi 42.7 42.25|1683 Reino de Ime;1691 Reino de Ime;1699 Reino de Ime
Damasco 36.29 33.51|1683 Império Oto;1691 Império Oto;1699 Império Oto
Jerusalém 35.23 31.78|1683 Império Oto;1691 Império Oto;1699 Império Oto
Meca 39.82 21.42|1683 Xerifado de Meca;1691 Xerifado de Meca;1699 Xerifado de Meca
Saná 44.21 15.35|1683 Imamato;1691 Imamato;1699 Imamato
Gwadar 62.33 25.12|1683 Canato de Kal;1691 Canato de Kal;1699 Canato de Kal
Leh 77.58 34.16|1683 Reino de Lad;1691 Reino de Lad;1699 Reino de Lad
Bhuj 69.67 23.25|1683 Reino de Kut;1691 Reino de Kut;1699 Reino de Kut
Ranchi 85.33 23.36|1683 Chefias;1691 Chefias;1699 Chefias
Jabalpur 79.95 23.17|1683 Reino de Gar;1691 Reino de Gar;1699 Reino de Gar
Jagdalpur 82.02 19.08|1683 Reino de Bas;1691 Reino de Bas;1699 Reino de Bas
Chitradurga 76.4 14.23|1683 Chitra;1691 Chitra;1699 Chitra
Savanur 75.33 14.97|1683 Nababado de Sav;1691 Nababado de Sav;1699 Nababado de Sav
Cochim 76.28 9.97|1683 Reino de Coc/Cochim;1691 Reino de Coc/Cochim;1699 Reino de Coc/Cochim
Thanjavur 79.14 10.79|1683 Reino de Tha;1691 Reino de Tha;1699 Reino de Tha
Colombo 79.86 6.93|1683 Ceilão Hol;1691 Ceilão Hol;1699 Ceilão Hol
Kandy 80.64 7.29|1683 Reino de Kandy;1691 Reino de Kandy;1699 Reino de Kandy
Galle 80.22 6.03|1683 Ceilão Hol;1691 Ceilão Hol;1699 Ceilão Hol
Jumla 82.18 29.27|1683 Reinos Bai;1691 Reinos Bai;1699 Reinos Bai
Almora 79.66 29.6|1683 Reino de Kum;1691 Reino de Kum;1699 Reino de Kum
Guwahati 91.75 26.18|1683 Reino Ahom;1691 Reino Ahom;1699 Reino Ahom
Imphal 93.94 24.81|1683 Reino de Man;1691 Reino de Man;1699 Reino de Man
Bangcoc 100.5 13.75|1683 Reino de Ayu;1691 Reino de Ayu;1699 Reino de Ayu
Patani 101.27 6.87|1683 Reino de Ayu/Sultanato de Pat;1691 Reino de Ayu/Sultanato de Pat;1699 Reino de Ayu/Sultanato de Pat
Phnom_Penh 104.92 11.56|1683 Reino do Cam;1691 Reino do Cam;1699 Reino do Cam
Hanói 105.85 21.03|1683 Đại Việt (dinastia Lê, senhores;1691 Đại Việt (dinastia Lê, senhores;1699 Đại Việt (dinastia Lê, senhores
Penang 100.33 5.41|1683 Kedah;1691 Kedah;1699 Kedah
Malaca 102.25 2.2|1683 Malaca;1691 Malaca;1699 Malaca
Banyuwangi 114.37 -8.22|1683 Reino de Bla;1691 Reino de Bla;1699 Reino de Bla
Padang 100.35 -0.95|1683 Índias Orientais Hol;1691 Índias Orientais Hol;1699 Índias Orientais Hol
Ambon 128.18 -3.7|1683 Índias Orientais Hol;1691 Índias Orientais Hol;1699 Índias Orientais Hol
Cebu 123.89 10.3|1683 Filipinas;1691 Filipinas;1699 Filipinas
Jolo 121.0 6.05|1683 Sultanato de Sulu;1691 Sultanato de Sulu;1699 Sultanato de Sulu
Macau 113.55 22.2|1683 Macau;1691 Macau;1699 Macau
Tóquio 139.69 35.69|1683 Japão;1691 Japão;1699 Japão
Naha 127.68 26.21|1683 Reino de Ry/Reino das Ry/Ryukyu;1691 Reino de Ry/Reino das Ry/Ryukyu;1699 Reino de Ry/Reino das Ry/Ryukyu
Seul 126.98 37.57|1683 Reino de Jos;1691 Reino de Jos;1699 Reino de Jos
Argel 3.06 36.75|1683 Regência;1691 Regência;1699 Regência
Fez -5.0 34.03|1683 Marrocos;1691 Marrocos;1699 Marrocos
El_Jadida -8.5 33.25|1683 Mazagão;1691 Mazagão;1699 Mazagão
Túnis 10.17 36.8|1683 Tunísia otomana;1691 Tunísia otomana;1699 Tunísia otomana
Murzuq 13.92 25.92|1683 Fezzan;1691 Fezzan;1699 Fezzan
Sennar 33.57 13.55|1683 Sultanato Funje;1691 Sultanato Funje;1699 Sultanato Funje
El_Obeid 30.22 13.18|1683 Sultanato Fun;1691 Sultanato Fun;1699 Sultanato Fun
El_Fasher 25.35 13.63|1683 Sultanato de Dar;1691 Sultanato de Dar;1699 Sultanato de Dar
Gondar 37.46 12.6|1683 Abissínia;1691 Abissínia;1699 Abissínia
Kilwa 39.51 -8.96|1683 Sultanato de Kil;1691 Sultanato de Kil;1699 Sultanato de Kil
Quelimane 36.89 -17.88|1683 Moçambique/África Oriental Port;1691 Moçambique/África Oriental Port;1699 Moçambique/África Oriental Port
Luanda 13.23 -8.84|1683 Angola;1691 Angola;1699 Angola
Abomei 1.99 7.19|1683 Reino do Dao;1691 Reino do Dao;1699 Reino do Dao
Oió 3.93 7.85|1683 Império de Oió;1691 Império de Oió;1699 Império de Oió
Kano 8.52 12.0|1683 Estados hau;1691 Estados hau;1699 Estados hau
Cidade_do_Cabo 18.42 -33.92|1683 Colônia do Cabo (Hol;1691 Colônia do Cabo (Hol;1699 Colônia do Cabo (Hol
Graaff-Reinet 24.53 -32.25|1683 Povos/Khoi/San;1691 Povos/Khoi/San;1699 Povos/Khoi/San
Antananarivo 47.52 -18.91|1683 Reino/Reinos de Ime;1691 Reino/Reinos de Ime;1699 Reino/Reinos de Ime
Port_Louis 57.5 -20.16|1683 Ilha de França/Maurício/Isle;1691 Ilha de França/Maurício/Isle;1699 Ilha de França/Maurício/Isle
Richmond -77.44 37.54|1683 Treze/Província/Colônia;1691 Treze/Província/Colônia;1699 Treze/Província/Colônia
Chattanooga -85.31 35.05|1683 Reserva/Nação Che;1691 Reserva/Nação Che;1699 Reserva/Nação Che
Montgomery -86.3 32.38|1683 Reserva/Nação Creek;1691 Reserva/Nação Creek;1699 Reserva/Nação Creek
San_Francisco -122.42 37.77|1683 */-;1691 */-;1699 */-
San_Diego -117.16 32.72|1683 */-;1691 */-;1699 */-
Saint-Pierre -56.18 46.78|1683 São Pedro/Saint-P;1691 São Pedro/Saint-P;1699 São Pedro/Saint-P
Guatemala -90.51 14.63|1683 Capitania-Geral da Gua;1691 Capitania-Geral da Gua;1699 Capitania-Geral da Gua
Belize -88.2 17.5|1683 Assentamento;1691 Assentamento;1699 Assentamento
Kingston -76.79 17.97|1683 Jamaica/Índias Ocid;1691 Jamaica/Índias Ocid;1699 Jamaica/Índias Ocid
Santo_Domingo -69.9 18.48|1683 Santo Domingo (E;1691 Santo Domingo (E;1699 Santo Domingo (E
Porto_Príncipe -72.34 18.54|1683 Saint-Domingue;1691 Saint-Domingue;1699 Saint-Domingue
Pointe-à-Pitre -61.53 16.24|1683 Guadalupe;1691 Guadalupe;1699 Guadalupe
Basseterre-KN -62.72 17.3|1683 São Crist;1691 São Crist;1699 São Crist
Port_of_Spain -61.51 10.65|1683 Trinidad (E;1691 Trinidad (E;1699 Trinidad (E
Cusco -71.98 -13.52|1683 Vice-Reino do Peru;1691 Vice-Reino do Peru;1699 Vice-Reino do Peru
La_Paz -68.15 -16.5|1683 Vice-Reino do Peru;1691 Vice-Reino do Peru;1699 Vice-Reino do Peru
Potosí -65.75 -19.58|1683 Vice-Reino do Peru;1691 Vice-Reino do Peru;1699 Vice-Reino do Peru
Mendoza -68.84 -32.89|1683 Capitania-Geral do Ch;1691 Capitania-Geral do Ch;1699 Capitania-Geral do Ch
Temuco -72.6 -38.74|1683 Wallmapu;1691 Wallmapu;1699 Wallmapu
Buenos_Aires -58.38 -34.6|1683 Vice-Reino do Peru/Governorado do Rio;1691 Vice-Reino do Peru/Governorado do Rio;1699 Vice-Reino do Peru/Governorado do Rio
Rio_de_Janeiro -43.2 -22.9|1683 Estado do Bra;1691 Estado do Bra;1699 Estado do Bra
Caiena -52.33 4.92|1683 Guiana Fr;1691 Guiana Fr;1699 Guiana Fr
Paramaribo -55.17 5.85|1683 Suriname;1691 Suriname;1699 Suriname
Sydney 151.21 -33.87|1683 Povos;1691 Povos;1699 Povos
Alice_Springs 133.88 -23.7|1683 Arrernte;1691 Arrernte;1699 Arrernte
Auckland 174.76 -36.85|1683 Nova Zel;1691 Nova Zel;1699 Nova Zel
Honolulu -157.86 21.31|1683 Reino/Reinos/Ilhas Hav;1691 Reino/Reinos/Ilhas Hav;1699 Reino/Reinos/Ilhas Hav
Papeete -149.57 -17.54|1683 Taiti/Reino/Povos;1691 Taiti/Reino/Povos;1699 Taiti/Reino/Povos'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in re.split(r';(?! )',r):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q in('-','*None') if x in('*','-') else q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
