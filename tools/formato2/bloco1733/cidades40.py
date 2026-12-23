"""Prova do bloco 1733-1749: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades40.py [b40-formas.json]"""
import json,re,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b40-formas.json')); S=[s for s in S if s['y0']<=1785]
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
T='''Milão 9.19 45.46|1733 Ducado de Milão (oc;1735 Ducado de Milão (oc;1736 Monarquia;1744 Monarquia;1745 Milão, P;1746 Monarquia;1749 Monarquia
Pavia 9.16 45.19|1733 Ducado de Milão (oc;1736 Monarquia;1744 Monarquia;1746 Monarquia
Novara 8.62 45.45|1733 Ducado de Milão (oc;1736 Reino da Sard;1744 Reino da Sard;1749 Reino da Sard
Alessandria 8.61 44.91|1733 Reino da Sard;1744 Reino da Sard;1746 Reino da Sard
Vigevano 8.86 45.32|1736 Monarquia;1742 Monarquia;1743 Reino da Sard/Monarquia;1746 Reino da Sard;1749 Reino da Sard
Mântua 10.79 45.16|1733 Monarquia;1735 Monarquia;1745 Monarquia;1749 Monarquia
Parma 10.33 44.8|1733 Ducado de Parma;1735 Ducado de Parma;1736 Monarquia;1744 Monarquia;1745 Milão, P;1746 Monarquia;1748 Monarquia;1749 Ducado de Parma
Guastalla 10.65 44.92|1733 Ducado de Gua;1744 Ducado de Gua;1746 Monarquia;1749 Ducado de Parma
Módena 10.93 44.65|1733 Ducado de Mód;1741 Ducado de Mód;1742 Ducado de Módena (oc;1748 Ducado de Módena (oc;1749 Ducado de Mód
Nápoles 14.27 40.85|1733 Monarquia;1734 Reino de Náp;1749 Reino de Náp
Bari 16.87 41.1|1733 Monarquia;1734 Reino de Náp;1749 Reino de Náp
Palermo 13.36 38.12|1733 Monarquia;1734 Reino da Sic;1749 Reino da Sic
Orbetello 11.21 42.46|1733 Monarquia;1734 Monarquia;1735 Estado dos Pres;1749 Estado dos Pres;1765 Estado dos Pres
Nancy 6.18 48.69|1733 Ducado da Lorena (oc/Lorena;1737 Ducado da Lor;1749 Ducado da Lor
Chambéry 5.92 45.57|1733 Reino da Sard;1741 Reino da Sard;1742 Saboia (oc;1748 Saboia (oc;1749 Reino da Sard
Nice 7.26 43.7|1733 Reino da Sard;1743 Reino da Sard;1744 Nice (oc;1745 Nice (oc;1746 Reino da Sard;1747 Nice (oc;1748 Nice (oc;1749 Reino da Sard
Cannes 7.01 43.56|1745 Reino da França;1746 Provença or;1747 Reino da França
Savona 8.47 44.31|1745 República de Gên;1746 Riviera;1748 Riviera;1749 República de Gên
Gênova 8.93 44.41|1733 República de Gên;1746 República de Gên;1749 República de Gên
Bastia 9.45 42.7|1733 República de Gên;1739 República de Gên;1749 República de Gên
Corte 9.15 42.31|1733 Córsega (rev;1738 Córsega (rev;1739 República de Gên;1740 República de Gên;1745 Córsega (rev;1749 Córsega (rev
Emden 7.21 53.37|1733 Principado da Frís;1743 Principado da Frís;1744 Reino da Prús;1749 Reino da Prús
Hanau 8.92 50.13|1733 Condado de Han;1735 Condado de Han;1736 Landgraviato de Hesse-K;1749 Landgraviato de Hesse-K
Eisenach 10.32 50.98|1733 Ducado de Saxe-Eis;1740 Ducado de Saxe-Eis;1741 Ducado de Saxe-Weimar-Eis;1749 Ducado de Saxe-Weimar-Eis
Weimar 11.33 50.98|1733 Ducado de Saxe-Weimar;1740 Ducado de Saxe-Weimar;1741 Ducado de Saxe-Weimar-Eis
Munique 11.58 48.14|1733 Eleitorado da Bav;1741 Eleitorado da Bav;1742 Eleitorado da Bav;1743 Baviera (oc;1744 Eleitorado da Bav;1749 Eleitorado da Bav
Friburgo 7.85 47.99|1733 Monarquia;1743 Monarquia;1744 Brisgóvia (oc;1745 Monarquia
Kehl 7.81 48.57|1733 Kehl (oc;1735 Kehl (oc;1740 Margraviato de Baden;1749 Margraviato de Baden;1765 Margraviato de Baden;1775 Margraviato de Baden
Philippsburg 8.45 49.23|1733 Principado-Bispado de Esp/Principado-Bispado de Spe;1734 Philippsburg (oc;1735 Philippsburg (oc;1740 Principado-Bispado de Esp/Principado-Bispado de Spe
Frankfurt 8.68 50.11|1733 Cidade Livre;1749 Cidade Livre
Breslávia 17.03 51.11|1733 Monarquia;1740 Monarquia;1741 Silésia (oc;1742 Reino da Prús;1749 Reino da Prús
Legnica 16.16 51.21|1739 Monarquia;1740 Silésia (oc;1741 Silésia (oc;1742 Reino da Prús
Klodzko 16.66 50.43|1740 Monarquia;1741 Monarquia;1742 Reino da Prús;1749 Reino da Prús
Opava 17.9 49.94|1740 Monarquia;1741 Morávia;1742 Monarquia;1749 Monarquia
Cieszyn 18.63 49.75|1740 Monarquia;1742 Monarquia;1749 Monarquia
Olomouc 17.25 49.59|1740 Monarquia;1741 Morávia;1742 Monarquia
Brno 16.61 49.19|1741 Monarquia;1749 Monarquia
Praga 14.42 50.09|1733 Monarquia;1740 Monarquia;1741 Boêmia (oc;1742 Monarquia;1744 Monarquia;1749 Monarquia
Turnov 15.16 50.59|1740 Monarquia;1742 Monarquia
České_Budějovice 14.47 48.97|1740 Monarquia;1742 Monarquia
Linz 14.29 48.3|1740 Monarquia;1741 Alta Áustria (oc;1742 Monarquia
Dresden 13.74 51.05|1733 Eleitorado da Sax;1744 Eleitorado da Sax;1749 Eleitorado da Sax
Belgrado 20.46 44.81|1733 Monarquia;1738 Monarquia;1739 Império Oto;1749 Império Oto
Kragujevac 20.92 44.02|1733 Monarquia;1739 Império Oto;1749 Império Oto
Brod 18.0 45.1|1733 Monarquia;1738 Monarquia;1739 Império Oto/Monarquia
Niš 21.9 43.32|1733 Império Oto;1737 Império Oto;1749 Império Oto
Sarajevo 18.41 43.86|1733 Império Oto;1749 Império Oto
Craiova 23.8 44.32|1733 Monarquia;1736 Monarquia;1738 Principado da Val;1749 Principado da Val
Bruxelas 4.35 50.85|1733 Monarquia;1745 Monarquia;1746 Países Baixos A;1748 Países Baixos A;1749 Monarquia
Gante 3.72 51.05|1744 Monarquia;1745 Países Baixos A;1748 Países Baixos A;1749 Monarquia
Ypres 2.89 50.85|1743 Monarquia;1744 Países Baixos A;1748 Países Baixos A;1749 Monarquia
Namur 4.87 50.47|1745 Monarquia;1746 Países Baixos A;1749 Monarquia
Luxemburgo 6.13 49.61|1733 Monarquia;1746 Monarquia;1748 Monarquia;1749 Monarquia
Maastricht 5.69 50.85|1733 República das Sete;1747 República das Sete;1748 Maastricht (oc;1749 República das Sete
Bergen_op_Zoom 4.29 51.49|1746 República das Sete;1747 Bergen;1748 Bergen;1749 República das Sete
Helsinque 24.94 60.17|1733 Suécia;1741 Suécia;1742 Finlândia (oc;1743 Suécia;1749 Suécia
Turku 22.27 60.45|1741 Suécia;1742 Finlândia (oc;1743 Suécia
Savonlinna 28.88 61.87|1733 Suécia;1741 Suécia;1742 Finlândia (oc;1743 Império Russo;1749 Império Russo;1765 Império Russo
Hamina 27.2 60.57|1741 Suécia;1743 Império Russo
Perth -3.43 56.4|1744 Reino da Grã;1745 Escócia (lev;1746 Reino da Grã
Edimburgo -3.2 55.94|1744 Reino da Grã;1745 Reino da Grã;1746 Reino da Grã
Inverness -4.22 57.48|1745 Reino da Grã;1746 Reino da Grã
Maó 4.27 39.89|1733 Minorca (brit;1749 Minorca (brit
Nikopol 34.4 47.57|1733 Sich;1734 Sich de Zaporíjia (prot;1749 Sich de Zaporíjia (prot
Azov 39.42 47.11|1733 Azov (fort;1735 Azov (fort;1736 Azov (oc;1738 Azov (oc
Ochakov 31.55 46.61|1736 Império Oto;1737 Ochakov;1738 Império Oto
Bakhchysarai 33.86 44.75|1733 Canato da Crim;1736 Canato da Crim;1749 Canato da Crim
Petropavlovsk-Kamchatski 158.65 53.02|1733 Kamchatka;1749 Kamchatka
Tbilisi 44.79 41.72|1733 Reinos de Kartli e Kakheti (vassalos oto;1734 Reinos de Kartli e Kakheti (vassalos oto;1735 Reinos de Kartli e Kakheti (vassalos da P;1743 Reinos de Kartli e Kakheti (vassalos da P;1744 Reino de Kartli;1749 Reino de Kartli
Telavi 45.47 41.92|1734 Reinos de Kartli e Kakheti (vassalos oto;1735 Reinos de Kartli e Kakheti (vassalos da P;1744 Reino de Kakheti;1749 Reino de Kakheti
Yerevan 44.51 40.18|1733 Leste do Cáu;1734 Leste do Cáu;1735 Pérsia;1746 Pérsia;1747 Canato
Iğdır 44.04 39.92|1734 Leste do Cáu;1735 Pérsia;1746 Pérsia
Ganja 46.36 40.68|1734 Leste do Cáu;1735 Pérsia;1746 Pérsia;1747 Canato
Baku 49.87 40.41|1733 Costa do Cás;1734 Costa do Cás;1735 Pérsia;1746 Pérsia;1747 Canato
Derbent 48.29 42.06|1733 Costa do Cás;1734 Costa do Cás;1735 Pérsia;1746 Pérsia
Şamaxı 48.64 40.63|1733 Leste do Cáu;1734 Pérsia;1735 Pérsia;1746 Pérsia
Rasht 49.58 37.28|1733 Pérsia;1749 Pérsia
Tabriz 46.29 38.08|1733 Pérsia;1740 Pérsia;1749 Pérsia
Isfahan 51.67 32.65|1733 Pérsia;1741 Pérsia;1749 Pérsia
Shiraz 52.54 29.6|1733 Pérsia;1741 Pérsia;1749 Pérsia
Teerã 51.40 35.69|1733 Pérsia;1741 Pérsia;1749 Pérsia
Kerman 57.08 30.28|1733 Pérsia;1741 Pérsia;1749 Pérsia
Gorgan 54.44 36.84|1733 Pérsia;1741 Pérsia
Mashhad 59.6 36.3|1733 Pérsia;1746 Pérsia
Merv 61.83 37.6|1733 Pérsia/Tribos;1746 Pérsia/Tribos
Herat 62.2 34.35|1733 Pérsia;1746 Pérsia
Kandahar 65.7 31.62|1733 Kandahar;1737 Kandahar;1738 Pérsia;1746 Pérsia;1747 Império Dur;1749 Império Dur
Cabul 69.17 34.53|1733 Império Mog;1737 Império Mog;1738 Pérsia;1746 Pérsia;1747 Império Dur;1749 Império Dur
Peshawar 71.55 34.0|1737 Império Mog;1738 Pérsia;1746 Pérsia
Lahore 74.34 31.55|1733 Império Mog;1738 Império Mog;1746 Império Mog;1749 Império Mog
Multan 71.47 30.2|1733 Império Mog;1746 Império Mog;1749 Império Mog
Bahawalpur 71.68 29.4|1733 Império Mog;1747 Império Mog;1748 Nababado de Bah/Bahaw;1749 Nababado de Bah/Bahaw
Srinagar 74.8 34.08|1733 Império Mog;1749 Império Mog
Delhi 77.21 28.65|1733 Império Mog;1739 Império Mog;1749 Império Mog
Agra 78.02 27.18|1733 Império Mog;1749 Império Mog
Jaipur 75.79 26.91|1733 Reinos rajputes (vas;1735 Reinos rajputes (vas;1736 Reinos rajputes (tri;1749 Reinos rajputes (tri
Udaipur 73.68 24.58|1733 Reinos rajputes (vas;1736 Reinos rajputes (tri;1749 Reinos rajputes (tri
Ahmedabad 72.57 23.02|1733 Império Mog;1749 Império Mog
Ujjain 75.77 23.18|1733 Império Mog/Confederação Mar;1741 Confederação Mar;1749 Confederação Mar
Thane 72.97 19.2|1733 Província do N;1736 Província do N;1737 Confederação Mar;1749 Confederação Mar
Bassein 72.83 19.37|1733 Província do N;1738 Província do N;1739 Confederação Mar;1749 Confederação Mar
Nagpur 79.09 21.15|1733 Reino de Deo;1742 Reino de Deo;1743 Confederação Mar;1749 Confederação Mar
Madurai 78.12 9.92|1733 Reino de Mad;1735 Reino de Mad;1736 Nababado do Carn;1749 Madurai/Nababado do Carn
Kottayam 76.52 9.59|1733 Principados do c;1746 Principados do c;1749 Principados do c/Reino de Tra
Madras 80.28 13.08|1733 Índia (Comp;1745 Índia (Comp;1746 Índia Francesa;1748 Índia Francesa;1749 Índia (Comp
Pondicherry 79.8 11.93|1733 Índia Francesa;1749 Índia Francesa
Arcot 79.33 12.9|1733 Nababado do Carn;1749 Nababado do Carn
Gingee 79.4 12.25|1733 Nababado do Carn;1746 Nababado do Carn
Tiruchirappalli 78.7 10.8|1733 Reino de Mad;1737 Nababado do Carn;1749 Nababado do Carn
Machilipatnam 81.14 16.19|1733 Estado de Hyd;1748 Estado de Hyd
Cuttack 85.88 20.46|1733 Nababado de Ben;1740 Nababado de Ben;1745 Orissa;1749 Orissa
Calcutá 88.36 22.57|1733 Índia (Comp;1749 Índia (Comp
Patna 85.14 25.6|1733 Nababado de Ben;1749 Nababado de Ben
Bareilly 79.42 28.36|1733 Império Mog;1749 Rohil
Farrukhabad 79.58 27.40|1733 Nababado de Far;1749 Nababado de Far/Awadh
Bharuch 72.99 21.7|1733 Império Mog;1735 Império Mog;1736 Nababado de Bha;1749 Nababado de Bha
Karikal 79.83 10.92|1733 Reino de Than;1738 Reino de Than;1739 Índia Fr;1749 Índia Fr
Gooty 77.65 15.12|1733 Nababado de Cud/Nababado de Sira/Estado de Hyd/Nababado do Carn;1749 Gooty
Katmandu 85.32 27.71|1733 Reinos Malla;1749 Reinos Malla
Kirkuk 44.39 35.47|1733 Império Oto;1742 Império Oto;1743 Kirkuk;1745 Kirkuk;1746 Império Oto;1749 Império Oto/Iraque
Bagdá 44.37 33.31|1733 Império Oto;1748 Império Oto;1749 Iraque
Basra 47.8 30.5|1733 Império Oto;1748 Império Oto;1749 Iraque
Ras_al-Khaimah 55.96 25.78|1733 Xeicados;1736 Xeicados;1737 Julfar;1746 Julfar;1748 Xeicados
Mascate 58.4 23.6|1733 Mascate e;1742 Mascate e;1743 Mascate (oc;1749 Mascate e
Riad 46.72 24.63|1733 Tribos/Riade;1749 Riade
Kuwait 47.98 29.37|1733 Emirado de Bani;1749 Emirado de Bani
Tiberíades 35.53 32.79|1733 Galileia;1741 Galileia;1749 Galileia
Acre 35.08 32.93|1733 Império Oto;1745 Império Oto;1746 Galileia;1749 Galileia
Haifa 34.99 32.82|1733 Império Oto;1749 Império Oto
Cairo 31.24 30.04|1733 Egito/Império Oto;1749 Egito
Girga 31.89 26.34|1733 Egito/Império Oto;1741 Alto Egito;1749 Alto Egito
Khiva 60.36 41.38|1733 Canato de Khiva;1739 Canato de Khiva;1740 Canato de Khiva (vas;1746 Canato de Khiva (vas;1747 Canato de Khiva;1749 Canato de Khiva
Bucara 64.42 39.77|1733 Canato de Buk;1740 Canato de Bukhara (vas;1746 Canato de Bukhara (vas;1747 Canato de Buk;1749 Canato de Buk/Emirado de Buk
Tashkent 69.25 41.3|1733 Tashkent;1749 Tashkent
Kyzylorda 65.5 44.85|1733 Baixo Syr;1749 Baixo Syr
Petropavl 69.15 54.0|1733 Zhuz Médio caz;1739 Zhuz Médio caz;1741 Zhuz Médio;1749 Zhuz Médio
Yining 81.33 43.92|1733 Canato Zun;1749 Canato Zun
Urumqi 87.6 43.8|1733 Canato Zun;1749 Canato Zun
Ava 95.98 21.86|1733 Reino de Toun;1749 Reino de Toun
Pegu 96.48 17.34|1733 Reino de Toun;1739 Reino de Toun;1740 Reino de Hant;1749 Reino de Hant
Yangon 96.15 16.8|1733 Reino de Toun;1740 Reino de Hant;1749 Reino de Hant
Toungoo 96.43 18.94|1739 Reino de Toun;1749 Reino de Hant
Prome 95.22 18.82|1733 Reino de Toun;1749 Reino de Hant/Reino de Toun
Kuala_Selangor 101.28 3.33|1733 Sultanato de Joh;1741 Sultanato de Joh;1742 Sultanato de Sel;1749 Sultanato de Sel
Surakarta 110.83 -7.57|1733 Sultanato de Mat;1748 Sultanato de Mat;1749 Índias Or
Yogyakarta 110.36 -7.8|1733 Sultanato de Mat;1745 Sultanato de Mat;1749 Mataram (reb
Surabaia 112.7 -7.3|1733 Sultanato de Mat;1742 Sultanato de Mat;1743 Índias Or;1749 Índias Or
Serang 106.15 -6.15|1733 Sultanato de Ban;1749 Sultanato de Ban
Hue 107.59 16.46|1733 Cochinchina;1749 Cochinchina
Mombaça 39.67 -4.05|1733 Mascate;1745 Mascate;1746 Mombaça;1749 Mombaça
Kyebi -0.55 6.17|1733 Estados ak;1741 Estados ak;1742 Império Ax;1749 Império Ax
Ouidah 2.09 6.4|1733 Reino do Dao;1749 Reino do Dao
Orã -0.64 35.7|1733 Orã;1749 Orã
Louisbourg -59.97 45.92|1733 Île-Royale (Fr;1744 Île-Royale (Fr;1745 Île-Royale (oc;1748 Île-Royale (oc;1749 Île-Royale (Fr
Halifax -63.57 44.65|1733 Nova Esc;1749 Nova Esc
Savannah -81.09 32.08|1733 Treze;1749 Treze
Caracas -66.9 10.48|1733 Províncias da V;1738 Províncias da V;1739 Vice-Reino de Nova Gr;1749 Vice-Reino de Nova Gr
Bogotá -74.08 4.61|1733 Vice-Reino do Peru;1738 Vice-Reino do Peru;1739 Vice-Reino de Nova Gr;1749 Vice-Reino de Nova Gr
Quito -78.5 -0.2|1733 Vice-Reino do Peru;1739 Vice-Reino de Nova Gr;1749 Vice-Reino de Nova Gr
Rio_Grande -52.1 -32.03|1733 Povos/Charrua/Minuano;1736 Povos/Charrua/Minuano;1737 Estado do Bra;1749 Estado do Bra
Colônia_do_Sacramento -57.84 -34.47|1733 Colônia do Sac;1749 Colônia do Sac
Belém -48.5 -1.45|1733 Estado do Mar;1749 Estado do Mar
Santo_Ângelo -54.26 -28.3|1733 Vice-Reino do Peru/Missões;1749 Vice-Reino do Peru/Missões
Roatán -86.53 16.33|1733 Capitania-Geral da Gua;1741 Capitania-Geral da Gua;1742 Ilhas da Ba;1748 Ilhas da Ba;1749 Capitania-Geral da Gua;1755 Capitania-Geral da Gua;1770 Capitania-Geral da Gua;1778 Capitania-Geral da Gua;1779 Ilhas da Ba;1781 Ilhas da Ba;1782 Capitania-Geral da Gua
Castries -60.99 14.01|1733 Santa Lúcia (neu;1749 Santa Lúcia (neu
Nioro -9.59 15.23|1733 Povos/Tribos;1749 Povos/Tribos
Mortara 8.74 45.25|1733 Reino da Sard;1735 Reino da Sard;1749 Reino da Sard
Porto_Alegre -51.23 -30.03|1733 Povos;1749 Estado do Bra
Rampur 79.03 28.81|1733 Império Mog;1742 Rohil;1749 Rohil
Chicago -87.63 41.87|1733 Potawatomis;1749 Potawatomis;1765 Potawatomis;1785 Potawatomis
Baikonur 63.38 45.98|1733 Baixo Syr;1749 Baixo Syr;1775 Baixo Syr
Rivera -55.55 -30.9|1733 Vice-Reino do Peru/Povos;1749 Vice-Reino do Peru/Povos;1770 Vice-Reino do Peru/Povos
Masoller -55.19 -31.16|1733 Vice-Reino do Peru;1749 Vice-Reino do Peru;1770 Vice-Reino do Peru;1780 Vice-Reino do Rio
Assunção -57.6 -25.3|1733 Paraguai (rev;1734 Paraguai (rev;1735 Vice-Reino do Peru;1749 Vice-Reino do Peru
Encarnação -55.87 -27.3|1733 Vice-Reino do Peru;1749 Vice-Reino do Peru
Berlim 13.4 52.52|1733 Reino da Prús;1741 Reino da Prús;1749 Reino da Prús
Olivença -7.1 38.68|1733 Reino de Port;1741 Reino de Port;1749 Reino de Port
Kyiv 30.52 50.45|1733 Império Russo;1741 Império Russo;1749 Império Russo
Poltava 34.55 49.59|1733 Hetmanato;1741 Hetmanato;1749 Hetmanato
Patiala 76.39 30.34|1733 Império Mog;1741 Império Mog;1749 Império Mog
Lucknow 80.95 26.85|1733 Awadh;1741 Awadh;1749 Awadh
Midnapore 87.32 22.42|1733 Nababado de Beng;1741 Nababado de Beng;1749 Nababado de Beng
Surat 72.83 21.19|1733 Nababado de Sur;1741 Nababado de Sur;1749 Nababado de Sur
Pune 73.86 18.52|1733 Confederação Mar;1741 Confederação Mar;1749 Confederação Mar
Mysore 76.64 12.3|1733 Reino de Mys;1741 Reino de Mys;1749 Reino de Mys
Bednur 75.03 13.82|1733 Reino de Kel;1741 Reino de Kel;1749 Reino de Kel
Hetauda 85.03 27.43|1733 Reino de Makw;1741 Reino de Makw;1749 Reino de Makw
Gorkha 84.63 28.0|1733 Reino de Gor;1741 Reino de Gor;1749 Reino de Gor
Mrauk-U 93.2 20.59|1733 Reino de Mrauk;1741 Reino de Mrauk;1749 Reino de Mrauk
Mergui 98.6 12.44|1733 Reino de Ayu;1741 Reino de Ayu;1749 Reino de Ayu
Chiang_Mai 98.98 18.79|1733 Lan Na (Ch;1741 Lan Na (Ch;1749 Lan Na (Ch
Ayutthaya 100.57 14.35|1733 Reino de Ayu;1741 Reino de Ayu;1749 Reino de Ayu
Vientiane 102.6 17.97|1733 Reino de Vien;1741 Reino de Vien;1749 Reino de Vien
Saigon 106.7 10.78|1733 Cochinchina;1741 Cochinchina;1749 Cochinchina
Ha_Tien 104.49 10.38|1733 Principado de Hà;1741 Principado de Hà;1749 Principado de Hà
Kashgar 75.99 39.47|1733 Altishahr (cojas, sob suserania z;1741 Altishahr (cojas, sob suserania z;1749 Altishahr (cojas, sob suserania z
Yarkand 77.24 38.42|1733 Altishahr;1741 Altishahr;1749 Altishahr
Hami 93.51 42.82|1733 Império Qing;1741 Império Qing;1749 Império Qing
Pequim 116.4 39.9|1733 Império Qing;1741 Império Qing;1749 Império Qing
Lhasa 91.1 29.65|1733 Império Qing/Tibete;1741 Império Qing/Tibete;1749 Império Qing/Tibete
Quebec -71.21 46.81|1733 Nova França;1741 Nova França;1749 Nova França
Montreal -73.57 45.5|1733 Nova França;1741 Nova França;1749 Nova França
Charlottetown -63.13 46.24|1733 Ilha de São João (Fr;1741 Ilha de São João (Fr;1749 Ilha de São João (Fr
Saint_John -66.06 45.27|1733 Acádia;1741 Acádia;1749 Acádia
St_Johns -52.71 47.56|1733 Terra Nova;1741 Terra Nova;1749 Terra Nova
Pittsburgh -80.0 40.44|1733 Treze/Luisiana/Wyandots;1741 Treze/Luisiana/Wyandots;1749 Treze/Luisiana/Wyandots
Boston -71.06 42.36|1733 Treze;1741 Treze;1749 Treze
Filadélfia -75.17 39.95|1733 Treze;1741 Treze;1749 Treze
Syracuse -76.15 43.05|1733 Confederação Haud;1741 Confederação Haud;1749 Confederação Haud
Echota -84.2 35.5|1733 Nação Cher;1741 Nação Cher;1749 Nação Cher
St_Augustine -81.31 29.89|1733 Flórida (Esp;1741 Flórida (Esp;1749 Flórida (Esp
Pensacola -87.2 30.42|1733 Flórida (Esp;1741 Flórida (Esp;1749 Flórida (Esp
Mobile -88.04 30.69|1733 Luisiana (Fr;1741 Luisiana (Fr;1749 Luisiana (Fr
Nova_Orleans -90.07 29.95|1733 Luisiana (Fr;1741 Luisiana (Fr;1749 Luisiana (Fr
Saint-Louis -16.5 16.03|1733 Senegal (Fr;1741 Senegal (Fr;1749 Senegal (Fr
Victoria_SC 55.45 -4.62|1733 */-;1741 */-;1749 */-
Port_Stanley -59.79 -51.52|1733 */-/Ilhas Mal;1741 */-/Ilhas Mal;1749 */-/Ilhas Mal
Paris 2.35 48.86|1733 Reino da França;1741 Reino da França;1749 Reino da França
Estrasburgo 7.75 48.58|1733 Reino da França;1741 Reino da França;1749 Reino da França
Mulhouse 7.34 47.75|1733 República de Mulhouse;1741 República de Mulhouse;1749 República de Mulhouse
Montbéliard 6.8 47.51|1733 Condado de Mont;1741 Condado de Mont;1749 Condado de Mont
Turim 7.68 45.07|1733 Reino da Sardenha;1741 Reino da Sardenha;1749 Reino da Sardenha
Veneza 12.33 45.44|1733 República de Ven;1741 República de Ven;1749 República de Ven
Florença 11.25 43.77|1733 Grão-Ducado da Toscana;1741 Grão-Ducado da Toscana;1749 Grão-Ducado da Toscana
Lucca 10.5 43.84|1733 República de Luc;1741 República de Luc;1749 República de Luc
Roma 12.48 41.89|1733 Estados Papais;1741 Estados Papais;1749 Estados Papais
La_Valletta 14.51 35.9|1733 Malta;1741 Malta;1749 Malta
Berna 7.45 46.95|1733 Antiga Conf;1741 Antiga Conf;1749 Antiga Conf
Genebra 6.14 46.2|1733 República de Gen;1741 República de Gen;1749 República de Gen
Neuchâtel 6.93 46.99|1733 Principado de Neu;1741 Principado de Neu;1749 Principado de Neu
Viena 16.37 48.21|1733 Monarquia de Hab;1741 Monarquia de Hab;1749 Monarquia de Hab
Salzburgo 13.04 47.8|1733 Principado-Arce;1741 Principado-Arce;1749 Principado-Arce
Braunau 13.04 48.26|1733 Eleitorado da Bav;1741 Eleitorado da Bav;1749 Eleitorado da Bav
Budapeste 19.05 47.5|1733 Monarquia de Hab;1741 Monarquia de Hab;1749 Monarquia de Hab
Timișoara 21.23 45.75|1733 Monarquia de Hab;1741 Monarquia de Hab;1749 Monarquia de Hab
Suceava 26.25 47.65|1733 Principado da Mol;1741 Principado da Mol;1749 Principado da Mol
Lviv 24.03 49.84|1733 República das Duas;1741 República das Duas;1749 República das Duas
Cracóvia 19.94 50.06|1733 República das Duas;1741 República das Duas;1749 República das Duas
Spišská 20.44 49.0|1733 República das Duas/Monarquia de Hab;1741 República das Duas/Monarquia de Hab;1749 República das Duas/Monarquia de Hab
Varsóvia 21.01 52.23|1733 República das Duas;1741 República das Duas;1749 República das Duas
Gdańsk 18.65 54.35|1733 República das Duas;1741 República das Duas;1749 República das Duas
Vilnius 25.28 54.69|1733 República das Duas;1741 República das Duas;1749 República das Duas
Jelgava 23.72 56.65|1733 Ducado da Cur;1741 Ducado da Cur;1749 Ducado da Cur
Riga 24.11 56.95|1733 Império Russo;1741 Império Russo;1749 Império Russo
Colônia 6.96 50.94|1733 Cidade Livre Imperial de Col;1741 Cidade Livre Imperial de Col;1749 Cidade Livre Imperial de Col
Bonn 7.1 50.74|1733 Eleitorado de Col;1741 Eleitorado de Col;1749 Eleitorado de Col
Trier 6.64 49.76|1733 Eleitorado de Tré;1741 Eleitorado de Tré;1749 Eleitorado de Tré
Mainz 8.27 50.0|1733 Eleitorado de Mog;1741 Eleitorado de Mog;1749 Eleitorado de Mog
Münster 7.63 51.96|1733 Principado-Bispado de Mün;1741 Principado-Bispado de Mün;1749 Principado-Bispado de Mün
Oldemburgo 8.21 53.14|1733 Condados de Old;1741 Condados de Old;1749 Condados de Old
Kiel 10.13 54.32|1733 Ducado de Holstein-G;1741 Ducado de Holstein-G;1749 Ducado de Holstein-G
Düsseldorf 6.78 51.22|1733 Ducado de Berg;1741 Ducado de Berg;1749 Ducado de Berg
Jülich 6.36 50.92|1733 Ducado de Jül;1741 Ducado de Jül;1749 Ducado de Jül
Mannheim 8.47 49.49|1733 Eleitorado do Pal;1741 Eleitorado do Pal;1749 Eleitorado do Pal
Karlsruhe 8.4 49.01|1733 Margraviato de Baden-Dur;1741 Margraviato de Baden-Dur;1749 Margraviato de Baden-Dur
Rastatt 8.2 48.86|1733 Margraviato de Baden-Baden;1741 Margraviato de Baden-Baden;1749 Margraviato de Baden-Baden
Stuttgart 9.18 48.78|1733 Ducado de Würt;1741 Ducado de Würt;1749 Ducado de Würt
Bayreuth 11.58 49.94|1733 Margraviato de Brandemburgo-B;1741 Margraviato de Brandemburgo-B;1749 Margraviato de Brandemburgo-B
Nuremberg 11.08 49.45|1733 Cidade Livre Imperial de Nur;1741 Cidade Livre Imperial de Nur;1749 Cidade Livre Imperial de Nur
Hamburgo 10.0 53.55|1733 Cidade Livre;1741 Cidade Livre;1749 Cidade Livre
Schwerin 11.41 53.63|1733 Ducado de Meck;1741 Ducado de Meck;1749 Ducado de Meck
Liège 5.57 50.63|1733 Principado-Bispado de Liè;1741 Principado-Bispado de Liè;1749 Principado-Bispado de Liè
Amsterdã 4.9 52.37|1733 República das Sete;1741 República das Sete;1749 República das Sete
Copenhague 12.57 55.68|1733 Dinamarca-Nor;1741 Dinamarca-Nor;1749 Dinamarca-Nor
Estocolmo 18.07 59.33|1733 Suécia;1741 Suécia;1749 Suécia
Vyborg 28.75 60.71|1733 Império Russo;1741 Império Russo;1749 Império Russo
Londres -0.12 51.5|1733 Reino da Grã;1741 Reino da Grã;1749 Reino da Grã
Douglas -4.48 54.15|1733 Senhorio de Man;1741 Senhorio de Man;1749 Senhorio de Man
Dublin -6.26 53.35|1733 Reino da Irl;1741 Reino da Irl;1749 Reino da Irl
Madri -3.7 40.42|1733 Espanha;1741 Espanha;1749 Espanha
Turbat 63.05 26.0|1733 Canato de Kal;1741 Canato de Kal;1749 Canato de Kal
Corfu 19.85 39.62|1733 República de Ven;1741 República de Ven;1749 República de Ven
Atenas 23.73 37.98|1733 Império Oto;1741 Império Oto;1749 Império Oto
Cetinje 18.92 42.39|1733 Príncipe-Bispado de Mon;1741 Príncipe-Bispado de Mon;1749 Príncipe-Bispado de Mon
Bucareste 26.1 44.43|1733 Principado da Valáquia;1741 Principado da Valáquia;1749 Principado da Valáquia
Kherson 32.61 46.64|1733 Canato da Cri/Sich/Império Oto;1741 Canato da Cri/Sich/Império Oto;1749 Canato da Cri/Sich/Império Oto
Istambul 28.98 41.01|1733 Império Oto;1741 Império Oto;1749 Império Oto
Melitopol 35.37 46.85|1733 Canato da Cri;1741 Canato da Cri;1749 Canato da Cri
Hlukhiv 33.91 51.68|1733 Hetmanato;1741 Hetmanato;1749 Hetmanato
Kharkiv 36.25 49.99|1733 Império Russo;1741 Império Russo;1749 Império Russo
Bila_Tserkva 30.11 49.8|1733 República das Duas;1741 República das Duas;1749 República das Duas
Moscou 37.62 55.75|1733 Império Russo;1741 Império Russo;1749 Império Russo
Orenburg 55.1 51.77|1733 Império Russo;1741 Império Russo;1749 Império Russo
Elista 44.27 46.31|1733 Canato Cal;1741 Canato Cal;1749 Canato Cal
Kutaisi 42.7 42.25|1733 Reino de Ime;1741 Reino de Ime;1749 Reino de Ime
Damasco 36.29 33.51|1733 Império Oto;1741 Império Oto;1749 Império Oto
Jerusalém 35.23 31.78|1733 Império Oto;1741 Império Oto;1749 Império Oto
Meca 39.82 21.42|1733 Xerifado de Meca;1741 Xerifado de Meca;1749 Xerifado de Meca
Hofuf 49.59 25.38|1733 Emirado de Bani;1741 Emirado de Bani;1749 Emirado de Bani
Saná 44.21 15.35|1733 Imamato;1741 Imamato;1749 Imamato
Áden 45.03 12.8|1733 Sultanatos do Sul;1741 Sultanatos do Sul;1749 Sultanatos do Sul
Gwadar 62.33 25.12|1733 Canato de Kal;1741 Canato de Kal;1749 Canato de Kal
Leh 77.58 34.16|1733 Reino de Lad;1741 Reino de Lad;1749 Reino de Lad
Hyderabad-Sind 68.37 25.39|1733 Reino Kal/Sind/Kalhora/Reino dos Kal;1741 Reino Kal/Sind/Kalhora/Reino dos Kal;1749 Reino Kal/Sind/Kalhora/Reino dos Kal
Bhuj 69.67 23.25|1733 Reino de Kut;1741 Reino de Kut;1749 Reino de Kut
Bharatpur 77.49 27.22|1733 Reino de Bha;1741 Reino de Bha;1749 Reino de Bha
Varanasi 83.0 25.32|1733 Awadh;1741 Awadh;1749 Awadh
Mumbai 72.85 19.05|1733 Índia;1741 Índia;1749 Índia
Murshidabad 88.27 24.18|1733 Nababado de Ben;1741 Nababado de Ben;1749 Nababado de Ben
Ranchi 85.33 23.36|1733 Chefias;1741 Chefias;1749 Chefias
Jabalpur 79.95 23.17|1733 Reino de Gar;1741 Reino de Gar;1749 Reino de Gar
Jagdalpur 82.02 19.08|1733 Reino de Bas;1741 Reino de Bas;1749 Reino de Bas
Hyderabad_Decão 78.47 17.38|1733 Estado de Hyd;1741 Estado de Hyd;1749 Estado de Hyd
Kadapa 78.82 14.47|1733 Nababado de Cud;1741 Nababado de Cud;1749 Nababado de Cud
Chitradurga 76.4 14.23|1733 Chitra;1741 Chitra;1749 Chitra
Savanur 75.33 14.97|1733 Nababado de Sav;1741 Nababado de Sav;1749 Nababado de Sav
Cochim 76.28 9.97|1733 Reino de Coc/Cochim;1741 Reino de Coc/Cochim;1749 Reino de Coc/Cochim
Trivandrum 76.94 8.52|1733 Reino de Tra;1741 Reino de Tra;1749 Reino de Tra
Thanjavur 79.14 10.79|1733 Reino de Tha;1741 Reino de Tha;1749 Reino de Tha
Ramanathapuram 78.83 9.37|1733 Reinos mar;1741 Reinos mar;1749 Reinos mar
Goa 73.9 15.5|1733 Goa;1741 Goa;1749 Goa
Colombo 79.86 6.93|1733 Ceilão Hol;1741 Ceilão Hol;1749 Ceilão Hol
Kandy 80.64 7.29|1733 Reino de Kandy;1741 Reino de Kandy;1749 Reino de Kandy
Galle 80.22 6.03|1733 Ceilão Hol;1741 Ceilão Hol;1749 Ceilão Hol
Jumla 82.18 29.27|1733 Reinos Bai;1741 Reinos Bai;1749 Reinos Bai
Almora 79.66 29.6|1733 Reino de Kum;1741 Reino de Kum;1749 Reino de Kum
Guwahati 91.75 26.18|1733 Reino Ahom;1741 Reino Ahom;1749 Reino Ahom
Imphal 93.94 24.81|1733 Reino de Man;1741 Reino de Man;1749 Reino de Man
Bangcoc 100.5 13.75|1733 Reino de Ayu;1741 Reino de Ayu;1749 Reino de Ayu
Patani 101.27 6.87|1733 Reino de Ayu/Sultanato de Pat;1741 Reino de Ayu/Sultanato de Pat;1749 Reino de Ayu/Sultanato de Pat
Luang_Prabang 102.13 19.89|1733 Reino de Lua;1741 Reino de Lua;1749 Reino de Lua
Champasak 105.87 14.89|1733 Reino de Cham;1741 Reino de Cham;1749 Reino de Cham
Phnom_Penh 104.92 11.56|1733 Reino do Cam;1741 Reino do Cam;1749 Reino do Cam
Hanói 105.85 21.03|1733 Đại Việt (dinastia Lê, senhores;1741 Đại Việt (dinastia Lê, senhores;1749 Đại Việt (dinastia Lê, senhores
Phan_Rang 108.99 11.57|1733 Panduranga/Champa/Principado de Cham/Cochinchina;1741 Panduranga/Champa/Principado de Cham/Cochinchina;1749 Panduranga/Champa/Principado de Cham/Cochinchina
Penang 100.33 5.41|1733 Kedah;1741 Kedah;1749 Kedah
Malaca 102.25 2.2|1733 Malaca;1741 Malaca;1749 Malaca
Jacarta 106.85 -6.2|1733 Índias Orientais Hol;1741 Índias Orientais Hol;1749 Índias Orientais Hol
Banyuwangi 114.37 -8.22|1733 Reino de Bla;1741 Reino de Bla;1749 Reino de Bla
Padang 100.35 -0.95|1733 Índias Orientais Hol;1741 Índias Orientais Hol;1749 Índias Orientais Hol
Bencoolen 102.26 -3.8|1733 Bencoolen;1741 Bencoolen;1749 Bencoolen
Ambon 128.18 -3.7|1733 Índias Orientais Hol;1741 Índias Orientais Hol;1749 Índias Orientais Hol
Cebu 123.89 10.3|1733 Filipinas;1741 Filipinas;1749 Filipinas
Jolo 121.0 6.05|1733 Sultanato de Sulu;1741 Sultanato de Sulu;1749 Sultanato de Sulu
Macau 113.55 22.2|1733 Macau;1741 Macau;1749 Macau
Tainan 120.2 23.0|1733 Império Qing;1741 Império Qing;1749 Império Qing
Tóquio 139.69 35.69|1733 Japão;1741 Japão;1749 Japão
Naha 127.68 26.21|1733 Reino de Ry/Reino das Ry/Ryukyu;1741 Reino de Ry/Reino das Ry/Ryukyu;1749 Reino de Ry/Reino das Ry/Ryukyu
Seul 126.98 37.57|1733 Reino de Jos;1741 Reino de Jos;1749 Reino de Jos
Argel 3.06 36.75|1733 Regência;1741 Regência;1749 Regência
Fez -5.0 34.03|1733 Marrocos;1741 Marrocos;1749 Marrocos
El_Jadida -8.5 33.25|1733 Mazagão;1741 Mazagão;1749 Mazagão
Túnis 10.17 36.8|1733 Beilhique;1741 Beilhique;1749 Beilhique
Trípoli-LY 13.19 32.89|1733 Paxalato de Trí;1741 Paxalato de Trí;1749 Paxalato de Trí
Murzuq 13.92 25.92|1733 Fezzan;1741 Fezzan;1749 Fezzan
Sennar 33.57 13.55|1733 Sultanato Funje;1741 Sultanato Funje;1749 Sultanato Funje
El_Obeid 30.22 13.18|1733 Sultanato Fun;1741 Sultanato Fun;1749 Sultanato Fun
El_Fasher 25.35 13.63|1733 Sultanato de Dar;1741 Sultanato de Dar;1749 Sultanato de Dar
Gondar 37.46 12.6|1733 Abissínia;1741 Abissínia;1749 Abissínia
Kilwa 39.51 -8.96|1733 Sultanato de Kil;1741 Sultanato de Kil;1749 Sultanato de Kil
Zanzibar 39.19 -6.16|1733 Mascate/Zanzibar;1741 Mascate/Zanzibar;1749 Mascate/Zanzibar
Quelimane 36.89 -17.88|1733 Moçambique/África Oriental Port;1741 Moçambique/África Oriental Port;1749 Moçambique/África Oriental Port
Luanda 13.23 -8.84|1733 Angola;1741 Angola;1749 Angola
Abomei 1.99 7.19|1733 Reino do Dao;1741 Reino do Dao;1749 Reino do Dao
Oió 3.93 7.85|1733 Império de Oió;1741 Império de Oió;1749 Império de Oió
Kano 8.52 12.0|1733 Estados hau;1741 Estados hau;1749 Estados hau
Kumasi -1.62 6.69|1733 Império Ax;1741 Império Ax;1749 Império Ax
Cidade_do_Cabo 18.42 -33.92|1733 Colônia do Cabo (Hol;1741 Colônia do Cabo (Hol;1749 Colônia do Cabo (Hol
Graaff-Reinet 24.53 -32.25|1733 Povos/Khoi/San;1741 Povos/Khoi/San;1749 Povos/Khoi/San
Swellendam 20.44 -34.02|1733 Colônia do Cabo;1741 Colônia do Cabo;1749 Colônia do Cabo
Antananarivo 47.52 -18.91|1733 Reino/Reinos de Ime;1741 Reino/Reinos de Ime;1749 Reino/Reinos de Ime
Port_Louis 57.5 -20.16|1733 Ilha de França/Maurício/Isle;1741 Ilha de França/Maurício/Isle;1749 Ilha de França/Maurício/Isle
Nova_York -74.0 40.71|1733 Treze/Província/Colônia;1741 Treze/Província/Colônia;1749 Treze/Província/Colônia
Richmond -77.44 37.54|1733 Treze/Província/Colônia;1741 Treze/Província/Colônia;1749 Treze/Província/Colônia
Lexington -84.5 38.04|1733 Reserva/Wyandots;1741 Reserva/Wyandots;1749 Reserva/Wyandots
Columbus -83.0 39.96|1733 Wyandots;1741 Wyandots;1749 Wyandots
Chattanooga -85.31 35.05|1733 Reserva/Nação Che;1741 Reserva/Nação Che;1749 Reserva/Nação Che
Montgomery -86.3 32.38|1733 Reserva/Nação Creek;1741 Reserva/Nação Creek;1749 Reserva/Nação Creek
San_Antonio -98.49 29.42|1733 Vice-Reino da N;1741 Vice-Reino da N;1749 Vice-Reino da N
Santa_Fé -105.94 35.69|1733 Vice-Reino da N;1741 Vice-Reino da N;1749 Vice-Reino da N
San_Francisco -122.42 37.77|1733 */-;1741 */-;1749 */-
San_Diego -117.16 32.72|1733 */-;1741 */-;1749 */-
Saint-Pierre -56.18 46.78|1733 São Pedro/Saint-P;1741 São Pedro/Saint-P;1749 São Pedro/Saint-P
Cidade_do_México -99.13 19.43|1733 Vice-Reino da N;1741 Vice-Reino da N;1749 Vice-Reino da N
Guatemala -90.51 14.63|1733 Capitania-Geral da Gua;1741 Capitania-Geral da Gua;1749 Capitania-Geral da Gua
Belize -88.2 17.5|1733 Assentamento;1741 Assentamento;1749 Assentamento
Kingston -76.79 17.97|1733 Jamaica/Índias Ocid;1741 Jamaica/Índias Ocid;1749 Jamaica/Índias Ocid
Santo_Domingo -69.9 18.48|1733 Santo Domingo (E;1741 Santo Domingo (E;1749 Santo Domingo (E
Porto_Príncipe -72.34 18.54|1733 Saint-Domingue;1741 Saint-Domingue;1749 Saint-Domingue
Nassau -77.35 25.06|1733 Índias Ocid;1741 Índias Ocid;1749 Índias Ocid
Pointe-à-Pitre -61.53 16.24|1733 Guadalupe;1741 Guadalupe;1749 Guadalupe
Basseterre-KN -62.72 17.3|1733 São Crist;1741 São Crist;1749 São Crist
Port_of_Spain -61.51 10.65|1733 Trinidad (E;1741 Trinidad (E;1749 Trinidad (E
Lima -77.04 -12.05|1733 Vice-Reino do Peru;1741 Vice-Reino do Peru;1749 Vice-Reino do Peru
Cusco -71.98 -13.52|1733 Vice-Reino do Peru;1741 Vice-Reino do Peru;1749 Vice-Reino do Peru
La_Paz -68.15 -16.5|1733 Vice-Reino do Peru;1741 Vice-Reino do Peru;1749 Vice-Reino do Peru
Potosí -65.75 -19.58|1733 Vice-Reino do Peru;1741 Vice-Reino do Peru;1749 Vice-Reino do Peru
Santiago -70.65 -33.46|1733 Capitania-Geral do Ch;1741 Capitania-Geral do Ch;1749 Capitania-Geral do Ch
Mendoza -68.84 -32.89|1733 Capitania-Geral do Ch;1741 Capitania-Geral do Ch;1749 Capitania-Geral do Ch
Temuco -72.6 -38.74|1733 Wallmapu;1741 Wallmapu;1749 Wallmapu
Buenos_Aires -58.38 -34.6|1733 Vice-Reino do Peru/Governorado do Rio;1741 Vice-Reino do Peru/Governorado do Rio;1749 Vice-Reino do Peru/Governorado do Rio
Montevidéu -56.16 -34.9|1733 Vice-Reino do Peru/Governorado;1741 Vice-Reino do Peru/Governorado;1749 Vice-Reino do Peru/Governorado
Rio_de_Janeiro -43.2 -22.9|1733 Estado do Bra;1741 Estado do Bra;1749 Estado do Bra
Cuiabá -56.1 -15.6|1733 Estado do Bra;1741 Estado do Bra;1749 Estado do Bra
Caiena -52.33 4.92|1733 Guiana Fr;1741 Guiana Fr;1749 Guiana Fr
Georgetown -58.16 6.8|1733 Essequibo;1741 Essequibo;1749 Demerara
Paramaribo -55.17 5.85|1733 Suriname;1741 Suriname;1749 Suriname
Sydney 151.21 -33.87|1733 Povos;1741 Povos;1749 Povos
Alice_Springs 133.88 -23.7|1733 Arrernte;1741 Arrernte;1749 Arrernte
Auckland 174.76 -36.85|1733 Nova Zel;1741 Nova Zel;1749 Nova Zel
Honolulu -157.86 21.31|1733 Reino/Reinos/Ilhas Hav;1741 Reino/Reinos/Ilhas Hav;1749 Reino/Reinos/Ilhas Hav
Papeete -149.57 -17.54|1733 Taiti/Reino/Povos;1741 Taiti/Reino/Povos;1749 Taiti/Reino/Povos'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in re.split(r';(?! )',r):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q in('-','*None') if x in('*','-') else q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
