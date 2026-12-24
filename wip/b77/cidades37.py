"""Prova do bloco 1789-1799: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades37.py [b37-formas.json]"""
import json,re,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b37-formas.json')); S=[s for s in S if s['y0']<=1800]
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
T='''Paris 2.35 48.86|1789 Reino da França;1791 Reino da França;1792 República Francesa (Conv;1794 República Francesa (Conv;1795 República Francesa (Dir;1798 República Francesa (Dir;1799 República Francesa (Cons
Lyon 4.84 45.76|1789 Reino da França;1793 República Francesa;1799 República Francesa
Estrasburgo 7.75 48.58|1789 Reino da França;1793 República Francesa
Cholet -0.88 47.06|1792 República Francesa;1793 República Francesa;1794 República Francesa;1795 República Francesa
Legé -1.6 46.89|1792 República Francesa;1793 Vendeia;1794 Vendeia;1795 República Francesa
Nantes -1.55 47.22|1793 República Francesa;1794 República Francesa
Avignon 4.81 43.95|1789 Avinhão;1790 Avinhão;1791 Reino da França;1793 República Francesa
Mulhouse 7.34 47.75|1789 República de Mulhouse;1797 República de Mulhouse;1798 República Francesa
Montbéliard 6.8 47.51|1789 Condado de Mont;1792 Condado de Mont;1793 República Francesa
Senones 6.98 48.39|1789 Principado de Salm-Salm;1792 Principado de Salm-Salm;1793 República Francesa
Bouillon 5.07 49.79|1789 Ducado de Bou;1793 Ducado de Bou;1794 República de Bou;1795 República Francesa
Valenciennes 3.52 50.36|1792 República Francesa;1793 Valenciennes;1794 República Francesa
Céret 2.75 42.49|1792 República Francesa;1793 Rossilhão;1794 República Francesa
Perpignan 2.9 42.7|1793 República Francesa
Bastia 9.45 42.7|1789 Reino da França;1793 República Francesa;1794 Reino Anglo-Corso;1795 Reino Anglo-Corso;1796 República Francesa
Nice 7.26 43.7|1789 Reino da Sardenha;1791 Reino da Sardenha;1792 Nice (ocup;1793 República Francesa;1799 República Francesa
Chambéry 5.92 45.57|1791 Reino da Sardenha;1792 República Francesa;1799 República Francesa
Mônaco 7.42 43.74|1789 Mônaco/Principado de Môn;1792 Mônaco/Principado de Môn;1793 República Francesa
Turim 7.68 45.07|1789 Reino da Sardenha;1797 Reino da Sardenha;1798 República Piemontesa;1799 Piemonte (ocup
Novara 8.62 45.45|1789 Reino da Sardenha;1797 Reino da Sardenha;1798 República Piemontesa;1799 Piemonte (ocup;1800 República Cisalpina
Bobbio 9.39 44.77|1789 Reino da Sardenha;1797 Reino da Sardenha;1799 Piemonte (ocup;1800 República Subalpina
Gênova 8.93 44.41|1789 República de Gên;1796 República de Gên;1797 República Líg;1799 República Líg
Milão 9.19 45.46|1789 Monarquia de Hab;1795 Monarquia de Hab;1796 Lombardia (ocup;1797 República Cisalpina;1798 República Cisalpina;1799 República Cisalpina (ocup
Mântua 10.79 45.16|1795 Monarquia de Hab;1796 Monarquia de Hab;1797 República Cisalpina;1799 República Cisalpina (ocup
Módena 10.93 44.65|1789 Ducado de Mód;1795 Ducado de Mód;1796 República Cispadana;1797 República Cisalpina
Massa 10.14 44.04|1789 Ducado de Massa;1795 Ducado de Massa;1796 República Cispadana;1797 República Cisalpina
Bolonha 11.34 44.49|1789 Estados Papais;1795 Estados Papais;1796 República Cispadana;1797 República Cisalpina;1799 República Cisalpina (ocup
Ravena 12.2 44.42|1796 Estados Papais;1797 República Cisalpina
Sondrio 9.87 46.17|1789 República das Três Ligas;1796 República das Três Ligas;1797 República Cisalpina
Veneza 12.33 45.44|1789 República de Ven;1796 República de Ven;1797 Veneza (ocup;1798 Monarquia de Hab;1799 Monarquia de Hab
Bérgamo 9.67 45.69|1789 República de Ven;1796 República de Ven;1797 República Cisalpina
Florença 11.25 43.77|1789 Grão-Ducado da Toscana;1798 Grão-Ducado da Toscana;1799 Grão-Ducado da Toscana (ocupação aust
Piombino 10.55 42.93|1789 Principado de Piom;1799 Principado de Piom
Lucca 10.5 43.84|1789 República de Luc;1798 República de Luc;1799 Lucca (ocup
Parma 10.33 44.8|1789 Ducado de Parma;1799 Ducado de Parma
Ancona 13.51 43.61|1789 Estados Papais;1796 Estados Papais;1797 República Anc;1798 República Romana;1799 Marcas
Perúgia 12.39 43.11|1797 Estados Papais;1798 República Romana;1799 Marcas
Roma 12.48 41.89|1789 Estados Papais;1797 Estados Papais;1798 República Romana;1799 Estados Papais (ocup
Nápoles 14.27 40.85|1789 Reino de Náp;1798 Reino de Náp;1799 Reino de Náp
Palermo 13.36 38.12|1789 Reino da Sic;1799 Reino da Sic
Cagliari 9.11 39.22|1789 Reino da Sardenha;1799 Reino da Sardenha
La_Valletta 14.51 35.9|1789 Malta;1797 Malta;1798 Malta;1799 Malta
Berna 7.45 46.95|1789 Antiga Conf;1797 Antiga Conf;1798 República Helv;1799 República Helv
Genebra 6.14 46.2|1789 República de Gen;1797 República de Gen;1798 República Francesa
Sion 7.36 46.23|1789 República do Val;1797 República do Val;1798 República Helv
Coira 9.53 46.85|1789 República das Três Ligas (G;1797 República das Três Ligas (G;1798 República das Três Ligas (ocup;1799 Grisões
Lugano 8.95 46.0|1797 Antiga Conf;1798 República Helv;1799 Grisões
Neuchâtel 6.93 46.99|1789 Principado de Neu;1799 Principado de Neu
Porrentruy 7.08 47.42|1789 Principado-Bispado da Bas;1791 Principado-Bispado da Bas;1792 República Raur;1793 República Francesa
Bienne 7.25 47.14|1796 Principado-Bispado da Bas/Antiga Conf;1797 República Francesa/Antiga Conf;1798 República Francesa
Viena 16.37 48.21|1789 Monarquia de Hab;1799 Monarquia de Hab
Salzburgo 13.04 47.8|1789 Principado-Arce;1799 Principado-Arce
Innsbruck 11.4 47.27|1789 Monarquia de Hab;1799 Monarquia de Hab
Trento 11.12 46.07|1789 Príncipe-Bispado de Trento;1799 Príncipe-Bispado de Trento
Trieste 13.77 45.65|1789 Monarquia de Hab;1799 Monarquia de Hab
Liubliana 14.5 46.05|1789 Monarquia de Hab;1799 Monarquia de Hab
Zadar 15.23 44.12|1789 República de Ven;1796 República de Ven;1797 Monarquia de Hab
Pula 13.85 44.87|1789 República de Ven;1797 Monarquia de Hab
Dubrovnik 18.09 42.65|1789 República de Rag;1799 República de Rag
Kotor 18.77 42.42|1789 República de Ven;1796 República de Ven;1797 Monarquia de Hab
Praga 14.42 50.09|1789 Monarquia de Hab;1799 Monarquia de Hab
Budapeste 19.05 47.5|1789 Monarquia de Hab;1799 Monarquia de Hab
Cracóvia 19.94 50.06|1789 República das Duas;1793 República das Duas;1794 República das Duas Nações (ocup;1796 Monarquia de Hab;1799 Monarquia de Hab
Lviv 24.03 49.84|1789 Monarquia de Hab;1799 Monarquia de Hab
Lublin 22.57 51.25|1789 República das Duas;1795 Monarquia de Hab
Varsóvia 21.01 52.23|1789 República das Duas;1793 República das Duas;1794 República das Duas;1796 Reino da Prús
Poznań 16.93 52.41|1789 República das Duas;1792 República das Duas;1793 Reino da Prús
Gdańsk 18.65 54.35|1789 República das Duas;1792 República das Duas;1793 Reino da Prús
Białystok 23.16 53.13|1794 República das Duas;1795 Reino da Prús
Vilnius 25.28 54.69|1789 República das Duas;1794 República das Duas;1795 Império Russo
Minsk 27.56 53.9|1789 República das Duas;1792 República das Duas;1793 Império Russo
Vinnytsia 28.47 49.23|1792 República das Duas;1793 Império Russo
Jelgava 23.72 56.65|1789 Ducado da Cur;1794 Ducado da Cur;1795 Império Russo
Königsberg 20.51 54.71|1789 Reino da Prús;1799 Reino da Prús
Berlim 13.4 52.52|1789 Reino da Prús;1799 Reino da Prús
Colônia 6.96 50.94|1789 Cidade Livre Imperial de Col;1793 Cidade Livre Imperial de Col;1794 Renânia;1796 Renânia;1797 República Francesa
Aachen 6.08 50.78|1789 Cidade Livre Imperial de Aac;1793 Cidade Livre Imperial de Aac;1794 Renânia;1797 República Francesa
Bonn 7.1 50.74|1789 Eleitorado de Col;1794 Renânia;1797 República Francesa
Trier 6.64 49.76|1789 Eleitorado de Tré;1793 Eleitorado de Tré;1794 Renânia;1797 República Francesa
Mainz 8.27 50.0|1789 Eleitorado de Mog;1792 Renânia;1793 Eleitorado de Mog;1794 Eleitorado de Mog;1796 Eleitorado de Mog;1797 República Francesa
Koblenz 7.59 50.36|1793 Eleitorado de Tré;1794 Renânia;1797 República Francesa
Saarbrücken 6.99 49.23|1789 Principados de Nassau/Estados menores;1793 Renânia;1797 República Francesa
Hanôver 9.73 52.37|1789 Eleitorado de Han;1799 Eleitorado de Han
Osnabrück 8.05 52.28|1789 Principado-Bispado de Osn;1799 Principado-Bispado de Osn
Münster 7.63 51.96|1789 Principado-Bispado de Mün;1799 Principado-Bispado de Mün
Düsseldorf 6.78 51.22|1789 Ducado de Berg;1794 Ducado de Berg;1795 Renânia;1796 Renânia;1797 Ducado de Berg/Renânia
Brunsvique 10.52 52.27|1789 Principado de Bruns;1799 Principado de Bruns
Kassel 9.48 51.32|1789 Landgraviato de Hesse-Kas;1799 Landgraviato de Hesse-Kas
Erfurt 11.03 50.98|1789 Eleitorado de Mog;1799 Eleitorado de Mog
Würzburg 9.93 49.79|1789 Principado-Bispado de Würz;1799 Principado-Bispado de Würz
Bayreuth 11.58 49.94|1789 Margraviato de Brandemburgo-B;1790 Margraviato de Brandemburgo-B;1792 Reino da Prús
Ansbach 10.57 49.3|1789 Margraviato de Brandemburgo-A;1792 Reino da Prús
Nuremberg 11.08 49.45|1789 Cidade Livre Imperial de Nur;1799 Cidade Livre Imperial de Nur
Munique 11.58 48.14|1789 Eleitorado da Bav;1799 Eleitorado da Bav
Mannheim 8.47 49.49|1789 Eleitorado da Bav
Stuttgart 9.18 48.78|1789 Ducado de Würt;1799 Ducado de Würt
Karlsruhe 8.4 49.01|1789 Margraviato de Baden;1799 Margraviato de Baden
Friburgo 7.85 47.99|1789 Monarquia de Hab;1799 Monarquia de Hab
Dresden 13.74 51.05|1789 Eleitorado da Sax;1799 Eleitorado da Sax
Weimar 11.33 50.98|1789 Ducado de Saxe-Weimar;1799 Ducado de Saxe-Weimar
Zerbst 12.09 51.97|1789 Principado de Anhalt-Zer;1796 Principado de Anhalt-Zer;1798 Principado de Anhalt-Des
Hamburgo 10.0 53.55|1789 Cidade Livre;1799 Cidade Livre
Jever 7.9 53.57|1789 Principado de Anhalt-Zer;1792 Principado de Anhalt-Zer;1793 Jever;1799 Jever
Schwerin 11.41 53.63|1789 Ducado de Meck;1799 Ducado de Meck
Wismar 11.46 53.89|1789 Wismar;1799 Wismar
Stralsund 13.09 54.31|1789 Pomerânia Su;1799 Pomerânia Su
Kiel 10.13 54.32|1789 Ducado de Hol;1799 Ducado de Hol
Copenhague 12.57 55.68|1789 Dinamarca-Nor;1799 Dinamarca-Nor
Oslo 10.75 59.91|1789 Dinamarca-Nor;1799 Dinamarca-Nor
Reykjavik -21.9 64.13|1789 Islândia;1799 Islândia
Estocolmo 18.07 59.33|1789 Suécia;1799 Suécia
Helsinque 24.94 60.17|1789 Suécia;1799 Suécia
Amsterdã 4.9 52.37|1789 República das Sete;1794 República das Sete;1795 República Bat;1799 República Bat
Den_Bosch 5.31 51.69|1793 República das Sete;1794 Sul da Holanda;1795 República Bat
Maastricht 5.69 50.85|1789 República das Sete;1793 República das Sete;1794 Sul da Holanda/Países Baixos;1795 República Francesa
Bruxelas 4.35 50.85|1789 Estados Belgas;1790 Monarquia de Hab;1791 Monarquia de Hab;1792 Países Baixos Aust;1793 Monarquia de Hab;1794 Países Baixos Aust;1795 República Francesa
Liège 5.57 50.63|1789 República de Liè;1790 República de Liè;1791 Principado-Bispado de Liè;1792 Liège (ocup;1793 Principado-Bispado de Liè;1794 Liège (ocup;1795 República Francesa
Stavelot 5.93 50.39|1789 Abadia Principesca de Sta;1793 Abadia Principesca de Sta;1795 República Francesa
Luxemburgo 6.13 49.61|1789 Monarquia de Hab;1793 Monarquia de Hab;1794 Monarquia de Hab;1795 República Francesa
Londres -0.12 51.5|1789 Reino da Grã;1799 Reino da Grã
Dublin -6.26 53.35|1789 Reino da Irl;1799 Reino da Irl
Madri -3.7 40.42|1789 Espanha;1799 Espanha
San_Sebastián -1.98 43.31|1793 Espanha;1794 Norte da Esp;1795 Espanha
Figueres 2.96 42.27|1793 Espanha;1794 Norte da Esp;1795 Espanha
Girona 2.82 41.98|1794 Espanha
Maó 4.26 39.89|1789 Espanha;1797 Espanha;1798 Minorca;1799 Minorca
Lisboa -9.14 38.72|1789 Reino de Port;1799 Reino de Port
Corfu 19.85 39.62|1789 República de Ven;1796 República de Ven;1797 República Francesa/Ilhas Jôn;1799 República Sep/Ilhas Jôn
Preveza 20.75 38.96|1789 República de Ven;1797 República Francesa/Ilhas Jôn;1798 Paxalato de Jan/Império Oto
Atenas 23.73 37.98|1789 Império Oto;1799 Império Oto
Janina 20.85 39.66|1789 Paxalato de Jan;1799 Paxalato de Jan
Belgrado 20.46 44.81|1789 Sérvia (ocup;1790 Sérvia (ocup;1791 Império Oto;1799 Império Oto
Sarajevo 18.41 43.86|1789 Império Oto;1799 Império Oto
Vidin 22.87 43.99|1789 Império Oto;1793 Império Oto;1795 Vidin;1799 Vidin
Cetinje 18.92 42.39|1789 Príncipe-Bispado de Mon;1799 Príncipe-Bispado de Mon
Danilovgrad 19.1 42.55|1789 Império Oto;1796 Príncipe-Bispado de Mon
Bucareste 26.1 44.43|1789 Principado da Valáquia (ocup;1790 Principado da Valáquia (ocup;1791 Principado da Val;1799 Principado da Val
Iași 27.59 47.16|1789 Principado da Moldávia (ocup;1791 Principado da Moldávia (ocup;1792 Principado da Mol
Khotyn 26.49 48.51|1789 Khotyn;1791 Khotyn;1792 Império Oto
Bender 29.48 46.83|1789 Budjak;1791 Budjak;1792 Império Oto
Chișinău 28.86 47.01|1789 Principado da Moldávia (ocup;1792 Principado da Mol
Odessa 30.73 46.48|1789 Yedisan/Império Russo;1791 Yedisan/Império Russo;1792 Império Russo
Istambul 28.98 41.01|1789 Império Oto;1799 Império Oto
Moscou 37.62 55.75|1789 Império Russo;1799 Império Russo
Kiev 30.52 50.45|1789 Império Russo;1799 Império Russo
Simferopol 34.1 44.95|1789 Império Russo;1799 Império Russo
Tbilisi 44.8 41.72|1789 Reino de Kart;1799 Reino de Kart
Kutaisi 42.7 42.25|1789 Reino de Ime;1799 Reino de Ime
Zugdidi 41.87 42.51|1789 Principado da Min;1799 Principado da Min
Ganja 46.36 40.68|1789 Canatos do Az;1799 Canatos do Az
Baku 49.87 40.41|1789 Canatos do Az;1799 Canatos do Az
Erivã 44.51 40.18|1789 Canatos;1796 Canatos de Er
Tabriz 46.29 38.08|1789 Canatos do Az;1790 Canatos do Az;1791 Pérsia;1799 Pérsia
Teerã 51.42 35.69|1789 Pérsia;1799 Pérsia
Isfahan 51.67 32.65|1789 Pérsia;1799 Pérsia
Xiraz 52.54 29.6|1789 Império Zande;1790 Império Zande;1791 Pérsia
Mashhad 59.6 36.3|1789 Mashhad;1795 Mashhad;1796 Pérsia;1797 Mashhad
Bagdá 44.37 33.31|1789 Iraque;1799 Iraque
Damasco 36.29 33.51|1789 Império Oto;1799 Império Oto
Jerusalém 35.23 31.78|1789 Império Oto;1799 Império Oto
Meca 39.82 21.42|1789 Xerifado de Meca;1799 Xerifado de Meca
Riade 46.71 24.65|1789 Emirado de Dir;1799 Emirado de Dir
Hofuf 49.59 25.38|1789 Emirado de Bani;1792 Emirado de Bani;1793 Emirado de Dir;1799 Emirado de Dir
Saná 44.21 15.35|1789 Imamato;1799 Imamato
Áden 45.03 12.8|1789 Sultanatos do Sul;1799 Sultanatos do Sul
Mascate 58.4 23.6|1789 Mascate;1799 Mascate
Gwadar 62.33 25.12|1789 Mascate/Gwadar;1799 Mascate/Gwadar
Cairo 31.24 30.04|1789 Egito (beis;1797 Egito (beis;1798 Egito (ocup;1799 Egito (ocup
Assuã 32.9 24.09|1789 Alto Egito (mam;1798 Alto Egito;1799 Egito (ocup
Luxor 32.64 25.69|1797 Egito (beis;1798 Alto Egito;1799 Egito (ocup
Cabul 69.17 34.53|1789 Império Durr;1799 Império Durr
Herat 62.2 34.35|1789 Império Durr;1799 Império Durr/Emirado de Her
Srinagar 74.8 34.08|1789 Império Durr;1799 Império Durr
Leh 77.58 34.16|1789 Reino de Lad;1799 Reino de Lad
Lahore 74.34 31.55|1789 Confederação Sikh;1797 Confederação Sikh;1798 Império Durr/Confederação Sikh;1799 Império Sikh
Amritsar 74.87 31.63|1789 Confederação Sikh;1799 Confederação Sikh
Multan 71.47 30.2|1789 Nababado de Mul;1799 Nababado de Mul
Karachi 67.01 24.86|1789 Canato de Kal;1794 Canato de Kal;1795 Amirados;1799 Amirados
Hyderabad-Sind 68.37 25.39|1789 Amirados;1799 Amirados
Patiala 76.39 30.34|1789 Estados sikhs;1799 Estados sikhs
Hansi 75.96 29.1|1797 Confederação Mar;1798 Hansi;1799 Hansi
Délhi 77.23 28.65|1789 Império Mog/Confederação Mar;1799 Império Mog/Confederação Mar
Jaipur 75.79 26.91|1789 Reinos raj;1799 Reinos raj
Pune 73.86 18.52|1789 Confederação Mar;1799 Confederação Mar
Nagpur 79.09 21.15|1789 Confederação Mar;1799 Confederação Mar
Mumbai 72.85 19.05|1789 Índia;1799 Índia
Panna 80.19 24.72|1789 Reinos bun;1790 Reinos bun;1791 Confederação Mar
Sambalpur 83.97 21.47|1789 Reino de Sam;1799 Reino de Sam;1800 Confederação Mar
Lucknow 80.95 26.85|1789 Awadh;1799 Awadh
Varanasi 83.0 25.32|1789 Índia/Awadh;1799 Índia
Almora 79.66 29.6|1789 Reino de Kum;1791 Nepal;1799 Nepal
Dipayal 80.94 29.26|1789 Reino de Dot;1791 Nepal;1799 Nepal
Katmandu 85.32 27.71|1789 Nepal;1799 Nepal
Calcutá 88.36 22.57|1789 Índia;1799 Índia
Hyderabad_Decão 78.47 17.38|1789 Estado de Hyd;1797 Estado de Hyd;1798 Índia
Mysore 76.64 12.3|1789 Reino de Mys;1792 Reino de Mys;1798 Reino de Mys;1799 Índia
Bangalore 77.59 12.97|1790 Reino de Mys;1791 Índia;1792 Reino de Mys;1799 Índia
Calicute 75.78 11.25|1789 Reino de Mys;1791 Índia;1799 Índia
Salem 78.15 11.66|1791 Reino de Mys;1792 Índia
Mangalore 74.84 12.87|1792 Reino de Mys;1798 Reino de Mys;1799 Índia
Cochim 76.28 9.97|1789 Reino de Coc;1792 Índia
Trivandrum 76.94 8.52|1789 Reino de Tra;1794 Reino de Tra;1795 Índia;1800 Índia
Thanjavur 79.14 10.79|1789 Reino de Tha;1798 Reino de Tha;1799 Índia;1800 Índia
Arcot 79.33 12.9|1789 Nababado do Car;1799 Nababado do Car
Madras 80.27 13.08|1789 Índia;1799 Índia
Pondicherry 79.83 11.93|1789 Índia Fr;1792 Índia Fr;1793 Índia (Comp;1799 Índia (Comp
Goa 73.9 15.5|1789 Goa;1799 Goa
Colombo 79.86 6.93|1789 Ceilão Hol;1794 Ceilão Hol;1796 Ceilão
Trincomalee 81.23 8.57|1794 Ceilão Hol;1795 Ceilão;1799 Ceilão
Kandy 80.64 7.29|1789 Reino de Kandy;1799 Reino de Kandy
Guwahati 91.75 26.18|1789 Reino Ahom;1799 Reino Ahom
Mrauk-U 93.19 20.6|1789 Reino da Bir;1799 Reino da Bir
Rangum 96.16 16.8|1789 Reino da Bir;1799 Reino da Bir
Bangcoc 100.5 13.75|1789 Sião;1799 Sião
Vientiane 102.6 17.97|1789 Reino de Vien;1799 Reino de Vien
Phnom_Penh 104.92 11.56|1789 Reino do Cam;1799 Reino do Cam
Siem_Reap 103.86 13.36|1794 Reino do Cam;1795 Sião;1799 Sião
Hanói 105.85 21.03|1789 Vietnã (din;1799 Vietnã (din
Saigon 106.7 10.78|1789 Cochinchina;1799 Cochinchina
Nha_Trang 109.19 12.24|1792 Vietnã (din;1793 Cochinchina;1799 Cochinchina
Quy_Nhon 109.22 13.78|1798 Vietnã (din;1799 Cochinchina
Penang 100.33 5.41|1789 Penang;1799 Penang
Malaca 102.25 2.2|1789 Malaca;1794 Malaca;1795 Malaca (ocup;1799 Malaca (ocup
Jacarta 106.85 -6.2|1789 Índias Orientais Hol;1799 Índias Orientais Hol
Ambon 128.18 -3.7|1794 Índias Orientais Holandesas;1796 Índias Orientais Holandesas (ocup;1799 Índias Orientais Holandesas (ocup
Manila 120.98 14.6|1789 Filipinas;1799 Filipinas
Pequim 116.4 39.9|1789 Império Qing;1799 Império Qing
Macau 113.55 22.2|1789 Macau;1799 Macau
Lhasa 91.1 29.65|1789 Império Qing;1799 Império Qing
Kashgar 75.99 39.47|1789 Império Qing;1799 Império Qing
Bucara 64.42 39.77|1789 Emirado de Buk/Canato de Buk;1799 Emirado de Buk
Khiva 60.36 41.38|1789 Canato de Khi;1799 Canato de Khi
Tóquio 139.69 35.69|1789 Japão;1799 Japão
Seul 126.98 37.57|1789 Reino de Jos;1799 Reino de Jos
Argel 3.06 36.75|1789 Regência;1799 Regência
Orã -0.64 35.7|1789 Orã;1791 Orã;1792 Regência
Fez -5.0 34.03|1789 Marrocos;1799 Marrocos
Túnis 10.17 36.8|1789 Beilhique;1799 Beilhique
Trípoli-LY 13.19 32.89|1789 Paxalato de Trí;1793 Trípoli;1795 Paxalato de Trí
Murzuq 13.92 25.92|1789 Fezzan;1799 Fezzan
Sennar 33.57 13.55|1789 Sultanato Funje;1799 Sultanato Funje
Gondar 37.46 12.6|1789 Abissínia;1799 Abissínia
Mombaça 39.67 -4.05|1789 Mombaça;1799 Mombaça
Luanda 13.23 -8.84|1789 Angola;1799 Angola
Kano 8.52 12.0|1789 Estados hau;1799 Estados hau
Oió 3.93 7.85|1789 Império de Oió;1799 Império de Oió/Reinos ior
Kumasi -1.62 6.69|1789 Império Ax;1799 Império Ax
Freetown -13.23 8.48|1792 Serra Leoa;1799 Serra Leoa
Cidade_do_Cabo 18.42 -33.92|1789 Colônia do Cabo (Hol;1794 Colônia do Cabo (Hol;1795 Colônia do Cabo (ocup;1799 Colônia do Cabo (ocup
Graaff-Reinet 24.53 -32.25|1794 Colônia do Cabo;1795 República de Gra;1796 Colônia do Cabo (ocup
Antananarivo 47.52 -18.91|1789 Reinos de Ime;1794 Reino Mer/Reinos de Ime;1799 Reino Mer
Port_Louis 57.5 -20.16|1789 Maurício;1799 Maurício
Nova_York -74.0 40.71|1789 Estados Unidos;1799 Estados Unidos
Burlington -73.21 44.48|1789 República de Ver;1790 República de Ver;1791 Estados Unidos
Rochester -77.6 43.15|1789 Senecas/Estados Unidos;1797 Estados Unidos
Cincinnati -84.51 39.1|1789 Estados Unidos;1799 Estados Unidos
Columbus -83.0 39.96|1789 Wyandots;1794 Wyandots;1795 Estados Unidos
Cleveland -81.6 41.45|1790 Wyandots;1794 Wyandots;1796 Estados Unidos
Marietta -81.45 39.42|1789 Estados Unidos;1794 Estados Unidos
Detroit -83.05 42.33|1789 Postos brit;1795 Postos brit;1796 Estados Unidos
Chattanooga -85.31 35.05|1789 Nação Che;1799 Nação Che
Montgomery -86.3 32.38|1789 Nação Creek;1799 Nação Creek
Tupelo -88.7 34.26|1789 Nação Chickasaw;1799 Nação Chickasaw
Natchez -91.4 31.56|1789 Flórida;1797 Flórida;1798 Estados Unidos
St_Augustine -81.31 29.89|1789 Flórida;1799 Flórida
Nova_Orleans -90.07 29.95|1789 Luisiana;1799 Luisiana
San_Antonio -98.49 29.42|1789 Vice-Reino da N;1799 Vice-Reino da N
San_Francisco -122.42 37.77|1789 Vice-Reino da N;1799 Vice-Reino da N
Montreal -73.57 45.5|1789 Província de Que;1790 Província de Que;1791 Baixo Canadá;1799 Baixo Canadá
Kingston-ON -76.48 44.23|1789 Província de Que;1791 Alto Canadá
Halifax -63.57 44.65|1789 Nova Esc;1799 Nova Esc
St_Johns -52.71 47.56|1789 Terra Nova;1799 Terra Nova
Cidade_do_México -99.13 19.43|1789 Vice-Reino da N;1799 Vice-Reino da N
Belize -88.2 17.5|1789 Assentamento;1799 Assentamento
Havana -82.37 23.13|1789 Cuba;1799 Cuba
Kingston -76.79 17.97|1789 Jamaica/Índias Ocid;1799 Jamaica/Índias Ocid
Santo_Domingo -69.9 18.48|1789 Santo Domingo (E;1799 Santo Domingo (E
Porto_Príncipe -72.34 18.54|1789 Saint-Domingue;1794 Saint-Domingue (ocupação b;1797 Saint-Domingue (ocupação b;1799 Saint-Domingue (gov
Cabo_Haitiano -72.2 19.76|1789 Saint-Domingue;1794 Saint-Domingue;1799 Saint-Domingue (gov
Jérémie -74.12 18.65|1792 Saint-Domingue;1793 Saint-Domingue (ocupação b;1799 Sul de Saint
Les_Cayes -73.75 18.19|1793 Saint-Domingue;1799 Sul de Saint
Gonaïves -72.69 19.45|1793 Saint-Domingue (ocupação e;1794 Saint-Domingue
Pointe-à-Pitre -61.53 16.24|1789 Guadalupe;1799 Guadalupe
Castries -60.99 14.01|1789 Santa Lúcia (F;1794 Santa Lúcia (ocup;1795 Santa Lúcia (F;1796 Santa Lúcia (ocup
Fort-de-France -61.07 14.6|1789 Martinica;1793 Martinica;1794 Martinica (ocup;1799 Martinica (ocup
Port_of_Spain -61.51 10.65|1789 Trinidad (E;1796 Trinidad (E;1797 Trinidad/Índias Ocidentais Brit
Caracas -66.9 10.49|1789 Capitania-Geral da Ven;1799 Capitania-Geral da Ven
Bogotá -74.08 4.61|1789 Vice-Reino de Nova;1799 Vice-Reino de Nova
Lima -77.04 -12.05|1789 Vice-Reino do Peru;1799 Vice-Reino do Peru
Puno -70.02 -15.84|1789 Vice-Reino do Rio;1795 Vice-Reino do Rio;1796 Vice-Reino do Peru
La_Paz -68.15 -16.5|1789 Vice-Reino do Rio;1799 Vice-Reino do Rio
Santiago -70.65 -33.46|1789 Capitania-Geral do Ch;1799 Capitania-Geral do Ch
Temuco -72.6 -38.74|1789 Wallmapu;1799 Wallmapu
Buenos_Aires -58.38 -34.6|1789 Vice-Reino do Rio;1799 Vice-Reino do Rio
Rosário -60.65 -32.95|1789 Vice-Reino do Rio;1799 Vice-Reino do Rio
São_Borja -56.0 -28.66|1789 Vice-Reino do Rio;1799 Vice-Reino do Rio
Rio_de_Janeiro -43.2 -22.9|1789 Estado do Bra;1799 Estado do Bra
Belém -48.5 -1.45|1789 Estado do Bra/Estado do Gr;1799 Estado do Bra/Estado do Gr
Caiena -52.33 4.92|1789 Guiana Fr;1799 Guiana Fr
Georgetown -58.16 6.8|1789 Demerara-Essequibo e Berbice (H;1795 Demerara-Essequibo e Berbice (Rep;1796 Demerara-Essequibo e Berbice (ocup
Paramaribo -55.17 5.85|1789 Suriname (H;1798 Suriname (Rep;1799 Suriname (ocup
Sydney 151.21 -33.87|1789 Nova Gales;1799 Nova Gales
Honolulu -157.86 21.31|1789 Reino/Reinos/Ilhas Hav;1795 Reino do Hav;1799 Reino do Hav
Lihue -159.37 21.98|1795 Reino de Kauai;1799 Reino de Kauai
Papeete -149.57 -17.54|1789 Taiti/Reino/Povos;1799 Reino do Tai'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in re.split(r';(?! )',r):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
